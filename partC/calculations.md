# Back-of-the-envelope arithmetic

## Compute window

```text
1 A100 × 14 days × 24 hours
= 336 GPU-hours
```

This is the absolute available window; practical training time must leave time for data generation,
evaluation, debugging, and reruns.

## Reviewer capacity

```text
10 h/week × 2 weeks
= 20 reviewer-hours during the compute window
```

If one comparative style judgment takes approximately 30 seconds:

```text
120 judgments/hour × 20 hours
= 2,400 judgments
```

This is an assumption, not a measured fact; the actual pilot should measure reviewer throughput.

## Pilot data volume

A 10,000-example synthetic pilot with an assumed average of 200 source+target tokens:

```text
10,000 × 200
= 2,000,000 tokens
```

This is small enough to iterate quickly, but quality—not raw volume—is the binding risk.

## Serving cost comparison

Prompt-only adds approximately no second-model inference pass.

A rewriter adds approximately one additional model generation per assistant response, increasing
latency and GPU work. The exact cost depends on response length and model throughput, so it should
be measured rather than asserted from parameter count alone.

## Decision implication

Under a three-week deadline and limited human review, a prompt-only baseline has the lowest
irreversible cost. It should be the Day-1 experiment and the control against which SFT or a rewriter
must demonstrate a sufficiently large improvement.
