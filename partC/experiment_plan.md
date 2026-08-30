# Day-1 experiment

## Objective

Measure whether prompt engineering alone can materially improve perceived conversational/casual style
without unacceptable semantic drift.

## Design

Create a small balanced evaluation set across:

- Hindi
- Kannada
- Tamil
- Telugu
- Bengali
- Marathi

For each source response, compare:

1. current production-style prompt
2. casual-conversation prompt

Blind the reviewer to condition where possible.

## Success metric

For Hindi and Kannada, at least **70% of blinded pairwise judgments** should prefer the casual prompt
for natural conversational style, while fewer than **5%** of responses show material semantic errors.

## Kill criterion

If the prompt-only variant fails to reach 70% preference in either reviewer-covered language after
the first 200 blinded comparisons, or semantic-error rate exceeds 5%, stop treating prompt-only as
the launch solution and immediately test a small SFT pilot.

## First action on Day 1

Generate the first 100–200 paired examples, run both prompts, and collect a time-measured reviewer
pilot to validate the assumed reviewer throughput before scaling data generation.
