from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "starter_kit"))
from fertility import read_lines, analyze, load_tokenizer

OUT = ROOT / "partA" / "results" / "original_reproduction.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

def main():
    # Exact original implementation on the starter samples.
    encode = load_tokenizer("gpt2")
    rows = []
    for lang, name in [("eng","eng_sample.txt"),("hin","hin_sample.txt")]:
        lines = read_lines(str(ROOT / "starter_kit" / "corpus_sample" / name))
        fert, tpc = analyze(lines, encode)
        rows.append({"language":lang,"fertility_tok_per_word":fert,"tok_per_char":tpc,"n_lines":len(lines)})
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    print(OUT)
    for r in rows: print(r)

if __name__ == "__main__":
    main()
