# Corpus metadata

## Source
FLORES-200 dev split loaded from the public Parquet mirror `yash9439/flores200`. All four language columns were read from the same rows, preserving line-by-line parallel alignment.

## Languages
English (`eng`), Hindi (`hin`), Kannada (`kan`), Tamil (`tam`).

## Size
- eng: 500 non-empty sentences
- hin: 500 non-empty sentences
- kan: 500 non-empty sentences
- tam: 500 non-empty sentences

## Parallel alignment
The processed files contain the same number of lines. In FLORES mode, each line position comes from the same source row across all four language columns.

## Domain
FLORES is a multilingual benchmark/evaluation corpus. It should be treated as an evaluation slice rather than a complete representation of production assistant traffic.

## Preprocessing
Each line is stripped, empty rows are removed, and Unicode NFC normalization is applied. No transliteration or lowercasing is performed in the corrected analysis unless an experiment explicitly tests it.

## What this corpus cannot tell us
Even 500 aligned sentences per language cannot establish production-wide cost ratios across domains, code-switching, named entities, user typos, or all regional writing styles. Parallel/translated benchmark text can also contain translationese effects. Results should therefore be used to compare tokenizer behavior under this documented sample and then validated against production distributions.

## Rows skipped
0 incomplete rows were skipped before sampling.
