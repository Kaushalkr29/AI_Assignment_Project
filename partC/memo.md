# Part C — Decision memo

## Recommendation: start with prompt engineering, with a gated SFT fallback

### Assumptions

I assume the current model can already produce colloquial language when strongly instructed, that
synthetic examples can be generated locally, and that the reviewer should be used to validate style
and semantic preservation rather than to label a large corpus. Reviewer coverage is only Hindi and
Kannada, so those languages are the primary quality gate; the other four languages require automated
checks plus explicit launch-risk caveats.

### Back-of-the-envelope arithmetic

The A100 window is:

```text
14 × 24 = 336 GPU-hours
```

The reviewer provides:

```text
10 h/week × 2 weeks = 20 hours
```

At an assumed 30 seconds per pairwise judgment, that is about 2,400 judgments, though the Day-1
pilot must measure the real rate. A 10,000-example synthetic SFT pilot at an assumed 200
source+target tokens/example is roughly 2 million tokens—feasible as a pilot, but data quality is
the dominant risk.

### Why prompt engineering first

Prompt-only changes are immediate, cheap, reversible, and add no second inference pass. A ≤1B
rewriter adds serving latency and another model failure mode to every response. SFT may ultimately
produce the best style control, but committing before measuring a prompt baseline would spend scarce
time and reviewer capacity without evidence that training is necessary.

### Success metric

For Hindi and Kannada, the casual prompt must achieve **≥70% blinded pairwise preference** for
conversational style while keeping **material semantic errors below 5%**.

### Kill criterion

By the first **200 blinded comparisons**, abandon prompt-only as the launch solution if either
reviewer-covered language remains below 70% preference or semantic errors exceed 5%. Immediately
switch to a small SFT pilot using the prompt baseline as control.

### Day-1 experiment

Create 100–200 representative responses across all six languages, generate baseline and casual-prompt
versions, blind Hindi/Kannada pairs for review, and measure both style preference and reviewer
throughput. This gives a real baseline before committing the A100 window.

### Caveat

Passing Hindi and Kannada does not prove quality in Tamil, Telugu, Bengali, or Marathi. Launch should
therefore retain language-level monitoring and a rollback path.
