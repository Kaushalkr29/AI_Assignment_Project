from pathlib import Path
import unicodedata
import regex
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
STARTER = ROOT / "starter_kit"
PROCESSED = ROOT / "partA" / "corpus" / "processed"
RESULTS = ROOT / "partA" / "results"

LANGS = ["eng", "hin", "kan", "tam"]

def read_lines(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = unicodedata.normalize("NFC", raw.strip())
            if line:
                out.append(line)
    return out

def grapheme_count(s):
    return len(regex.findall(r"\X", s))

def utf8_bytes(s):
    return len(s.encode("utf-8"))

def whitespace_words(s):
    return len(s.split())

def get_corpora():
    corpora = {}
    for lang in LANGS:
        p = PROCESSED / f"{lang}_eval.txt"
        if not p.exists():
            raise FileNotFoundError(f"Missing {p}. Run prepare_corpus.py first.")
        corpora[lang] = read_lines(p)
    return corpora

def load_encoder(spec):
    if spec.startswith("tiktoken:"):
        import tiktoken
        enc = tiktoken.get_encoding(spec.split(":",1)[1])
        return lambda s: enc.encode(s)
    if spec.startswith("hf:"):
        from transformers import AutoTokenizer
        name = spec.split(":",1)[1]
        tok = AutoTokenizer.from_pretrained(name)
        return lambda s: tok.encode(s, add_special_tokens=False)
    raise ValueError("Tokenizer spec must start with tiktoken: or hf:")
