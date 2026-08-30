# B2 — Long-context throughput anomaly

## Observation

For prompt length 3584, `reported_tok_s` rises from:

- batch 4: 565.4 tok/s
- batch 8: 902.6 tok/s
- batch 16: 1311.4 tok/s
- batch 24: 1607.4 tok/s

but then **falls**:

- batch 32: 1384.0 tok/s
- batch 48: 1298.5 tok/s

This contradicts naive linear scaling with batch.

## Mechanism

The same rows show KV-cache pressure:

- batch 24: `kv_cache_util = 0.93`, `preempted_seqs = 0`
- batch 32: `kv_cache_util = 0.97`, `preempted_seqs = 7`
- batch 48: `kv_cache_util = 0.97`, `preempted_seqs = 23`

At the same time TTFT rises from 500.5 ms at batch 24 to 636.9 ms and 955.4 ms, while end-to-end
latency worsens sharply. The most direct explanation is that the system has crossed a KV-cache
capacity boundary and scheduler preemption/recomputation/queueing overhead is offsetting the
benefit of additional batching.

## Proposed change

Cap this long-context deployment near **batch 24** (or reduce maximum resident sequence length /
increase KV capacity on a larger GPU).

## Predicted quantitative effect

Relative to the observed batch-48 configuration, capping at batch 24 predicts:

```text
reported throughput: 1607.4 vs 1298.5 tok/s  (+23.8%)
preemptions:          0 vs 23             (eliminated in this log)
TTFT p50:           500.5 vs 955.4 ms      (~47.6% lower)
```

This is a prediction from the observed operating points, not a claim that every workload has the
same optimum.
