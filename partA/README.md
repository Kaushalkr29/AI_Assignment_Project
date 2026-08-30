# Part A — Tokenizer Audit

## A1
Run `scripts/prepare_corpus.py` with a documented real corpus.

## A2
Run:

```bash
python scripts/run_original.py
python scripts/run_audit_experiments.py
```

The audit includes:
- a code-level whitespace denominator experiment,
- a conceptual aggregation experiment,
- an NFC normalization control experiment.

A claim is marked supported only if the generated before/after values differ in the tested setup.

## A3
Run two tokenizers and multiple denominators:

```bash
python scripts/run_corrected_analysis.py --tokenizer-a tiktoken:gpt2 --tokenizer-b hf:xlm-roberta-base
```

## A4
Generate markdown reports:

```bash
python scripts/build_reports.py
```
