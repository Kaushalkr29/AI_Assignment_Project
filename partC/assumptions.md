# Assumptions

## Given constraints

- One A100-80GB is available for two weeks.
- One native-speaker reviewer covers Hindi and Kannada only, 10 hours/week.
- Launch review is in three weeks.
- No external API budget is available.
- The target languages are Hindi, Kannada, Tamil, Telugu, Bengali, and Marathi.

## Working assumptions

- Synthetic data can be generated locally by the existing model/tooling.
- Reviewer feedback is scarce and should be used for evaluation/calibration rather than attempting
  exhaustive annotation of every training example.
- A prompt-only baseline can be tested immediately and is reversible.
- A full SFT pass carries more data-quality and regression risk than prompt-only changes.
- An inference-time rewriter adds latency and an additional failure mode to every request.
