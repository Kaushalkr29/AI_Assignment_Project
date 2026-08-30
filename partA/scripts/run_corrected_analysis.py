import argparse
import csv
from pathlib import Path
from common import get_corpora, load_encoder, grapheme_count, utf8_bytes, whitespace_words

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "partA" / "results" / "corrected_results.csv"

def analyze(lines, encode):
    joined = "\n".join(lines)
    total_tokens = sum(len(encode(line)) for line in lines)
    words = sum(whitespace_words(line) for line in lines)
    graphemes = sum(grapheme_count(line) for line in lines)
    bytes_ = sum(utf8_bytes(line) for line in lines)
    sentences = len(lines)
    return {
        "sentence_count": sentences,
        "total_tokens": total_tokens,
        "whitespace_words": words,
        "grapheme_clusters": graphemes,
        "utf8_bytes": bytes_,
        "tokens_per_word": total_tokens / words,
        "tokens_per_grapheme": total_tokens / graphemes,
        "tokens_per_utf8_byte": total_tokens / bytes_,
        "tokens_per_sentence": total_tokens / sentences,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokenizer-a", default="tiktoken:gpt2")
    ap.add_argument("--tokenizer-b", default="hf:xlm-roberta-base")
    args = ap.parse_args()

    corpora = get_corpora()
    rows = []
    for spec in [args.tokenizer_a, args.tokenizer_b]:
        encode = load_encoder(spec)
        for lang, lines in corpora.items():
            row = {"tokenizer":spec, "language":lang}
            row.update(analyze(lines, encode))
            rows.append(row)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    print("Wrote", OUT)

if __name__ == "__main__":
    main()
