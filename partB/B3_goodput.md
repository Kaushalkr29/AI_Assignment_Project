# B3 — Reported throughput versus honest generation goodput

## Misread column

`reported_tok_s` is the harness's built-in throughput counter. For the batch-24 long-prompt row,
it is approximately the rate of **all prompt + generated tokens processed**, not the rate of
generated response tokens alone.

The row has:

```text
batch_size = 24
prompt_len = 3584
gen_len = 512
num_requests = 24
wall_clock_s = 61.16
reported_tok_s = 1607.4
```

## Method 1 — direct generation goodput

```text
generated tokens = 24 × 512 = 12,288
goodput = 12,288 / 61.16
        = 200.92 generated tok/s
```

## Method 2 — derive from reported throughput

Only this fraction of processed tokens is generated output:

```text
512 / (3584 + 512)
= 512 / 4096
= 0.125
```

Therefore:

```text
1607.4 × 0.125
= 200.925 generated tok/s
```

The two independent calculations agree up to rounding.

## What the report should have said

Longer prompts inflate the all-token throughput counter because more prompt tokens are included in
the denominator/numerator accounting. That does **not** mean the system generates assistant output
faster. For user-visible response capacity, the batch-24 long-prompt row delivers about
**201 generated tok/s**, and the observed batch-48 point is not evidence for linear scaling to
3200 tok/s; in fact, the measured reported throughput falls after batch 24 while preemptions begin.
