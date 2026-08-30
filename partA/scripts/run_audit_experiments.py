from pathlib import Path
import csv
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "starter_kit"))
from fertility import read_lines, analyze, load_tokenizer

OUT = ROOT / "partA" / "results" / "audit_results.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

def aggregate(lines, encode, word_fn):
    total_t = total_d = 0
    for line in lines:
        tokens = encode(line.lower())
        total_t += len(tokens)
        total_d += word_fn(line.lower())
    return total_t / total_d

def line_mean(lines, encode, word_fn):
    vals = []
    for line in lines:
        tokens = encode(line.lower())
        vals.append(len(tokens) / word_fn(line.lower()))
    return sum(vals) / len(vals)

def main():
    encode = load_tokenizer("gpt2")
    rows = []

    for lang, name in [("eng","eng_sample.txt"),("hin","hin_sample.txt")]:
        path = ROOT/"starter_kit"/"corpus_sample"/name
        lines = read_lines(str(path))

        # E01 actual implementation issue: split(" ") counts empty fields for repeated spaces.
        before = line_mean(lines, encode, lambda s: len(s.split(" ")))
        after = line_mean(lines, encode, lambda s: len(s.split()))
        rows.append({
            "experiment":"E01_whitespace_word_count",
            "language":lang,
            "before":before,
            "after":after,
            "delta":after-before,
            "delta_pct":(after-before)/before*100,
            "verdict":"supported" if abs(after-before)>1e-12 else "not_supported"
        })

        # E02 conceptual aggregation issue: mean of per-line ratios differs from corpus total ratio.
        before2 = line_mean(lines, encode, lambda s: len(s.split()))
        after2 = aggregate(lines, encode, lambda s: len(s.split()))
        rows.append({
            "experiment":"E02_mean_of_ratios_vs_ratio_of_totals",
            "language":lang,
            "before":before2,
            "after":after2,
            "delta":after2-before2,
            "delta_pct":(after2-before2)/before2*100,
            "verdict":"supported" if abs(after2-before2)>1e-12 else "not_supported"
        })

        # E03 suspicious normalization control: read_lines already applies NFC. Applying NFC again should be idempotent.
        once = [unicodedata.normalize("NFC", x) for x in lines]
        twice = [unicodedata.normalize("NFC", x) for x in once]
        b = aggregate(once, encode, lambda s: len(s.split()))
        a = aggregate(twice, encode, lambda s: len(s.split()))
        rows.append({
            "experiment":"E03_NFC_normalization_control",
            "language":lang,
            "before":b,
            "after":a,
            "delta":a-b,
            "delta_pct":0.0 if b==0 else (a-b)/b*100,
            "verdict":"harmless_control" if once==twice and abs(a-b)<1e-12 else "investigate"
        })

    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)

    print("Wrote", OUT)
    for r in rows: print(r)

if __name__ == "__main__":
    main()
