# Token usage and cost: run `full2`

This is the full-dataset run that produced the submitted `output.csv`. Requests in the run: 500. Provider: Anthropic (Messages API).

| Model | Calls | Input (uncached) | Cache write | Cache read | Input total | Output | Est. cost (USD) |
|---|---|---|---|---|---|---|---|
| claude-sonnet-5-5 | 1338 | 3,676 | 2,518,092 | 16,311,291 | 18,833,059 | 1,184,957 | $19.78 |
| **Total** | 1338 | 3,676 | 2,518,092 | 16,311,291 | 18,833,059 | 1,184,957 | $19.78 |

- Total tokens (input incl. cache + output): 20,018,016
- Average tokens per request: 40,036 (input 37,666, output 2,370)
- Model calls per request: 2.68
- Estimated total cost: $19.78; per request: $0.0396

Prices used (USD per million tokens, Anthropic list prices): claude-sonnet-5-5 input $2.00, 5-minute cache write $2.50, cache read $0.10, output $10.00. Thinking tokens are billed as output and are included in the output counts. Counts come from the API's `usage` field on every call, logged in the traces.

## Evaluator LLM judge (separate from the scored run)

The judge reviews creative claims, comparisons and test designs, and the rationale in `evaluation.md`. It did not produce any part of `output.csv`.

| Model | Calls | Input | Output | Est. cost (USD) |
|---|---|---|---|---|
| claude-sonnet-5-5 (effort low) | 500 | 1,492,383 | 141,695 | $4.40 |

- Cases not judged because the $15 judge budget was reached: 0

## All model usage (run plus evaluation)

- Agent run: $19.78; evaluator judge: $4.40; total $24.18.
