# AI Team Intern Assignment — The Audit

This repository is a reproducible implementation of the assignment using the supplied starter kit.

## Repository layout

- `starter_kit/` — original files preserved unchanged.
- `partA/` — corpus preparation, script/metric audit, corrected tokenizer analysis, generated memo.
- `partB/` — capacity calculations and benchmark reconciliation.
- `partC/` — decision memo and explicit assumptions/arithmetic.
- `NOTEBOOK.md` — chronological experiment log.
- `AI_USAGE.md` — honest AI usage disclosure.

## Setup

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, either change the execution policy for the current process or invoke the venv Python directly.

## Run Part B immediately

Part B uses only the supplied starter-kit files:

```bash
python partB/analyze_bench.py
```

This writes:

- `partB/results/derived_metrics.csv`
- `partB/results/plots/throughput_vs_batch.png`
- `partB/results/plots/long_context_latency.png`

## Prepare a real Part A corpus

The assignment requires a real multilingual evaluation corpus; the ten-line starter samples are explicitly only smoke tests.

The corpus script supports two modes:

### Recommended: FLORES-style Hugging Face dataset

```bash
python partA/scripts/prepare_corpus.py --source flores200 --samples-per-language 500
```

The script tries common FLORES dataset configurations. If a dataset identifier changes, use `--source local` with files downloaded from your chosen documented source.

### Local files

```bash
python partA/scripts/prepare_corpus.py --source local \
  --input eng=/path/to/english.txt \
  --input hin=/path/to/hindi.txt \
  --input kan=/path/to/kannada.txt \
  --input tam=/path/to/tamil.txt \
  --samples-per-language 500
```

The four files must have one sentence per line. For parallel corpora, use the same source and aligned row selection.

## Run Part A

```bash
python partA/scripts/run_original.py
python partA/scripts/run_audit_experiments.py
python partA/scripts/run_corrected_analysis.py \
  --tokenizer-a tiktoken:gpt2 \
  --tokenizer-b hf:xlm-roberta-base
python partA/scripts/build_reports.py
```

The second tokenizer is multilingual. You may replace it with another open Indic-aware tokenizer, but record the exact model and revision in `partA/corpus/corpus_metadata.md`.

## Run the complete reproducible workflow

After preparing the corpus:

```bash
python run_all.py
```

## Important evidence rule

Do not edit numeric findings by hand. Part A scripts write CSV evidence, and `build_reports.py` generates the report from those files. This is deliberate: the assignment requires every flaw claim to be backed by a minimal experiment, command, before/after values, and an interpretation.

## Live defense checklist

Be able to:
1. Explain every denominator.
2. Re-run each experiment.
3. Re-derive KV-cache bytes/token.
4. Re-derive batch-24 long-prompt goodput in two ways.
5. Explain why batch 32/48 long-context behavior changes.
6. Change an experiment parameter live and predict the direction of change.
