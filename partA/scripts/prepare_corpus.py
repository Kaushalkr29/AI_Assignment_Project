import argparse
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "partA" / "corpus" / "processed"
META = ROOT / "partA" / "corpus" / "corpus_metadata.md"

# FLORES-200 language columns in the consolidated Parquet dataset.
LANG_CONFIGS = {
    "eng": "eng_Latn",
    "hin": "hin_Deva",
    "kan": "kan_Knda",
    "tam": "tam_Taml",
}

# Public, non-gated, standard Parquet mirror of FLORES-200. Loading the
# consolidated dataset once also preserves sentence-level parallel alignment.
FLORES_DATASET = "yash9439/flores200"


def clean(line):
    return unicodedata.normalize("NFC", str(line).strip())


def write_lines(lang, lines):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{lang}_eval.txt"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def from_local(inputs, n):
    result = {}
    for spec in inputs:
        if "=" not in spec:
            raise SystemExit(f"Invalid --input value: {spec!r}. Use LANG=PATH.")
        lang, path = spec.split("=", 1)
        if lang not in LANG_CONFIGS:
            raise SystemExit(f"Unsupported language code {lang!r}. Use one of {sorted(LANG_CONFIGS)}")
        file_path = Path(path)
        if not file_path.exists():
            raise SystemExit(f"Input file not found: {file_path}")

        lines = []
        for raw in file_path.read_text(encoding="utf-8").splitlines():
            x = clean(raw)
            if x:
                lines.append(x)
        result[lang] = lines[:n] if n else lines

    missing = set(LANG_CONFIGS) - set(result)
    if missing:
        raise SystemExit(f"Missing languages: {sorted(missing)}")

    # Local mode cannot prove sentence-level parallelism unless the user supplies
    # aligned files. We preserve order and document this limitation in metadata.
    min_count = min(len(v) for v in result.values())
    if n:
        min_count = min(min_count, n)
    if min_count == 0:
        raise SystemExit("At least one local language file contains no usable lines.")
    return {lang: lines[:min_count] for lang, lines in result.items()}


def load_flores_parallel(n):
    """Load a public Parquet FLORES-200 mirror without trust_remote_code.

    Each row contains all requested language columns, so selecting rows once
    keeps English/Hindi/Kannada/Tamil sentence alignment intact.
    """
    from datasets import load_dataset

    try:
        ds = load_dataset(FLORES_DATASET, split="dev")
    except Exception as e:
        raise RuntimeError(
            f"Could not load {FLORES_DATASET}. This project uses a public "
            "Parquet-formatted FLORES-200 mirror so no trust_remote_code or "
            "HF authentication should be required.\nOriginal error: {e}"
        ) from e

    missing_columns = [column for column in LANG_CONFIGS.values() if column not in ds.column_names]
    if missing_columns:
        raise RuntimeError(
            f"Dataset loaded, but required language columns are missing: {missing_columns}. "
            f"Available columns include: {ds.column_names[:20]} ..."
        )

    corpora = {lang: [] for lang in LANG_CONFIGS}
    skipped = 0

    # Keep only rows where all four translations are non-empty. This guarantees
    # that the written files remain line-by-line parallel after preprocessing.
    for row in ds:
        cleaned = {lang: clean(row[column]) for lang, column in LANG_CONFIGS.items()}
        if not all(cleaned.values()):
            skipped += 1
            continue

        for lang in LANG_CONFIGS:
            corpora[lang].append(cleaned[lang])

        if n and len(corpora["eng"]) >= n:
            break

    if n and len(corpora["eng"]) < n:
        raise RuntimeError(
            f"Requested {n} aligned examples, but only {len(corpora['eng'])} usable rows were found."
        )

    return corpora, skipped


def main():
    ap = argparse.ArgumentParser(
        description="Prepare a 4-language evaluation corpus for the tokenizer audit."
    )
    ap.add_argument("--source", choices=["local", "flores200"], required=True)
    ap.add_argument("--input", action="append", default=[], help="LANG=PATH for local source")
    ap.add_argument("--samples-per-language", type=int, default=500)
    args = ap.parse_args()

    if args.samples_per_language < 1:
        raise SystemExit("--samples-per-language must be at least 1")

    if args.source == "local":
        corpora = from_local(args.input, args.samples_per_language)
        source_note = (
            "Local files supplied by the user. File order is preserved and all languages are truncated "
            "to the same minimum length, but upstream parallel alignment must be independently documented."
        )
        skipped = 0
    else:
        corpora, skipped = load_flores_parallel(args.samples_per_language)
        source_note = (
            f"FLORES-200 dev split loaded from the public Parquet mirror `{FLORES_DATASET}`. "
            "All four language columns were read from the same rows, preserving line-by-line parallel alignment."
        )

    paths = {}
    for lang, lines in corpora.items():
        paths[lang] = write_lines(lang, lines)

    counts = {k: len(v) for k, v in corpora.items()}
    META.write_text(
        "# Corpus metadata\n\n"
        "## Source\n" + source_note + "\n\n"
        "## Languages\nEnglish (`eng`), Hindi (`hin`), Kannada (`kan`), Tamil (`tam`).\n\n"
        "## Size\n" + "\n".join(f"- {k}: {v} non-empty sentences" for k, v in counts.items()) + "\n\n"
        "## Parallel alignment\nThe processed files contain the same number of lines. In FLORES mode, each "
        "line position comes from the same source row across all four language columns.\n\n"
        "## Domain\nFLORES is a multilingual benchmark/evaluation corpus. It should be treated as "
        "an evaluation slice rather than a complete representation of production assistant traffic.\n\n"
        "## Preprocessing\nEach line is stripped, empty rows are removed, and Unicode NFC normalization is applied. "
        "No transliteration or lowercasing is performed in the corrected analysis unless an experiment explicitly tests it.\n\n"
        "## What this corpus cannot tell us\nEven 500 aligned sentences per language cannot establish production-wide "
        "cost ratios across domains, code-switching, named entities, user typos, or all regional writing styles. "
        "Parallel/translated benchmark text can also contain translationese effects. Results should therefore be used "
        "to compare tokenizer behavior under this documented sample and then validated against production distributions.\n"
        + (f"\n## Rows skipped\n{skipped} incomplete rows were skipped before sampling.\n" if args.source == "flores200" else ""),
        encoding="utf-8",
    )

    print("Prepared corpus:")
    for lang, path in paths.items():
        print(f"{lang}: {counts[lang]} lines -> {path}")
    if args.source == "flores200":
        print(f"Source: {FLORES_DATASET} (public Parquet mirror; no trust_remote_code)")
    print(f"Metadata: {META}")


if __name__ == "__main__":
    main()
