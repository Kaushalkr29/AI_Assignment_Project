# AI Usage

## Tools used

AI assistance was used to help scaffold repository structure, explain assignment requirements,
review code organization, and draft non-evidentiary prose.

## Verification policy

No numeric finding is treated as established merely because an AI suggested it. Part A claims are
generated from executable experiments and saved CSV outputs. Part B arithmetic is derived directly
from the supplied `model_spec.md` and `bench_log.csv`.

## Where AI can mislead

AI can confidently label suspicious code as a bug without testing it. This repository therefore
includes a `suspicious_but_correct` control experiment and uses a `supported`/`not supported`
verdict based on measured output.

## My responsibility

Before submission, I will personally understand and be able to reproduce every claim, number,
formula, and recommendation included in the final repository.
