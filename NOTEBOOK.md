# Chronological Lab Notebook

> Update this file while running the assignment. Do not rewrite it after the fact.

## Day 1 — Reproduce and inspect

### Initial observation
`fertility.py` lowercases text, tokenizes line by line, counts words using `split(" ")`,
and averages ratios across lines.

### Hypothesis A
Repeated spaces may be counted as empty words because `split(" ")` preserves empty fields.

### Experiment
Run `partA/scripts/run_audit_experiments.py`.

### Revision
Record the measured delta generated in `partA/results/audit_results.csv`.

---

## Day 2 — Corpus construction

### Decision
Use a documented multilingual corpus with English, Hindi, Kannada, and Tamil.

### Questions to check
- Is the source genuinely multilingual?
- Are the four subsets comparable?
- How many rows are retained after cleaning?
- Does the preprocessing change row alignment?

### Caveat
The final corpus still cannot represent all domains or all production traffic.

---

## Day 3 — Corrected tokenizer analysis

### Hypothesis
A denominator that does not hold comparable linguistic content constant across languages can
mislead routing/cost conclusions.

### Experiment
Compare at least:
- tokens per whitespace word
- tokens per UTF-8 byte
- tokens per grapheme cluster
- tokens per sentence

with GPT-2 and a multilingual tokenizer.

### Revision
Choose the production routing metric only after inspecting the generated table.

---

## Day 4 — Capacity reconciliation

### Hypothesis
The long-context throughput collapse at larger batches is associated with KV-cache pressure and
scheduler preemption.

### Evidence
Derive KV capacity from the model spec, then compare with `preempted_seqs` and
`kv_cache_util` in the long-context rows.

---

## Day 5 — Decision memo

### Candidate paths
1. SFT on synthetic casualized pairs.
2. Small inference-time rewriter.
3. Prompt engineering only.

### Decision criteria
- Three-week launch deadline.
- One A100-80GB for two weeks.
- Reviewer coverage only for Hindi and Kannada.
- No external API budget.
- Reversibility and operational risk.

### Final revision
Update the memo after deciding the first Day-1 experiment and kill criterion.
