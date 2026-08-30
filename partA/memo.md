# A4 — Recommendation memo

## Corrected headline numbers

| tokenizer           | language   |   sentence_count |   total_tokens |   whitespace_words |   grapheme_clusters |   utf8_bytes |   tokens_per_word |   tokens_per_grapheme |   tokens_per_utf8_byte |   tokens_per_sentence |
|:--------------------|:-----------|-----------------:|---------------:|-------------------:|--------------------:|-------------:|------------------:|----------------------:|-----------------------:|----------------------:|
| tiktoken:gpt2       | eng        |              500 |          13015 |              10467 |               62303 |        62363 |           1.24343 |              0.208898 |               0.208697 |                26.03  |
| tiktoken:gpt2       | hin        |              500 |          94017 |              12084 |               40576 |       158437 |           7.78029 |              2.31706  |               0.593403 |               188.034 |
| tiktoken:gpt2       | kan        |              500 |         171926 |               7708 |               42518 |       175915 |          22.3049  |              4.04361  |               0.977324 |               343.852 |
| tiktoken:gpt2       | tam        |              500 |         193205 |               7872 |               46232 |       194336 |          24.5433  |              4.17903  |               0.99418  |               386.41  |
| hf:xlm-roberta-base | eng        |              500 |          14737 |              10467 |               62303 |        62363 |           1.40795 |              0.236538 |               0.23631  |                29.474 |
| hf:xlm-roberta-base | hin        |              500 |          18308 |              12084 |               40576 |       158437 |           1.51506 |              0.451203 |               0.115554 |                36.616 |
| hf:xlm-roberta-base | kan        |              500 |          20069 |               7708 |               42518 |       175915 |           2.60366 |              0.472012 |               0.114084 |                40.138 |
| hf:xlm-roberta-base | tam        |              500 |          19610 |               7872 |               46232 |       194336 |           2.49111 |              0.424165 |               0.100908 |                39.22  |

## Routing recommendation

Do not adopt a fixed multiplier such as “Hindi costs 6× English” from the toy corpus. Use the corrected tokens-per-request distribution on production-like traffic, compare the candidate tokenizers/models, and route only when the measured end-to-end cost/quality trade-off justifies it.

## Biggest caveat

The evaluation corpus may not match production domains, code-switching, named entities, or user-generated noise.

## Production metric

Monitor **tokens processed per successful request (p50/p95) by language and route**, alongside quality/error metrics. A sustained divergence from offline expectations is evidence that the offline corpus was not representative.
