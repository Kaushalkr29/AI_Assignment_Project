# B4 — Single serving metric to confirm the mechanism

I would pull the serving stack's **KV-cache eviction/preemption counter per request** (or the
closest scheduler metric that records preemptions). For the mechanism in B2, I expect the value to
be approximately zero at the batch-24 operating point and non-zero once the workload crosses the
capacity boundary, matching the log's `preempted_seqs = 7` at batch 32 and `23` at batch 48. A
simultaneous rise in this counter with saturated `kv_cache_util` would directly support the claim
that KV pressure and scheduler preemption, rather than ordinary compute saturation alone, explain
the throughput reversal.
