# B1 — KV-cache capacity reconciliation

## (a) KV-cache bytes per token

From `model_spec.md`:

- layers = 28
- KV heads = 8
- head dimension = 128
- K and V = 2 tensors
- fp16 = 2 bytes/element

Arithmetic:

```text
2 × 28 × 8 × 128 × 2 bytes
= 114,688 bytes/token
= 112 KiB/token
```

## (b) One 4096-token sequence

```text
114,688 × 4096
= 469,762,048 bytes
= 0.4375 GiB
```

## Approximate available KV memory

Model weights are approximately:

```text
4.2 billion parameters × 2 bytes
= 8.4 GB decimal
≈ 7.823 GiB
```

Usable configured GPU memory:

```text
24 GiB × 0.92 = 22.08 GiB
```

Subtract model weights and 1.6 GiB non-KV overhead:

```text
22.08 - 7.823 - 1.6
≈ 12.657 GiB available for KV
```

Maximum 4096-token sequences:

```text
12.657 / 0.4375
≈ 28.9
```

So the simple capacity estimate is **about 29 concurrent full 4096-token sequences**.

## Check against the log

The long-context batch-24 row has no preemptions and 0.93 KV utilization. Batch 32 has
7 preempted sequences and 0.97 utilization. That transition is consistent with an approximate
capacity boundary around the high-20s, while real block allocation and runtime overhead prevent
the arithmetic estimate from being an exact scheduler limit.
