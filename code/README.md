# Campaign budget allocation agent

For each client request in `dataset/marketing_requests.csv`, an agent built on Claude decides which ad variants to fund, in which eligible scopes and for how much. It writes one row per request to `output.csv`.

- The tools read each case's data as it stood at the request's `as_of` cutoff, and do the arithmetic.
- Claude reads the question and the evidence, and makes the judgment calls.
- A validator checks every plan against the hard rules before it is written.

See [docs/architecture.md](docs/architecture.md) for the design and [docs/data_dictionary.md](docs/data_dictionary.md) for the data.

## Setup

Requires Python 3.11 or later. Tested on 3.14.

```bash
cd code
pip install -r requirements.txt          # anthropic, imageio-ffmpeg (bundled ffmpeg for video frames), python-dotenv
cp .env.example ../.env                  # then put your key in ../.env
```

`.env` lives at the **repository root**, one level above `code/`, and holds one line: `ANTHROPIC_API_KEY=...`. If `ANTHROPIC_API_KEY` is already set in the environment, that value is used instead. `.env` is git-ignored, and `package_submission.py` never copies it into `code.zip`. The dataset is read from `../dataset/`; set `CAMPAIGN_DATASET_DIR` to use another location.

## Reproduce output.csv

From `code/`:

```bash
python main.py
```

This one command runs all 500 scored requests and writes `../output.csv` at the repository root. It also writes `runs/<run_id>/traces/<case_id>.jsonl` (one agent trace per case) and `runs/<run_id>/summary.json` (status, turns, tokens and cost per case and per model).

Settings are in [agent/config.py](agent/config.py):

- Model `claude-sonnet-5-5`, adaptive thinking, effort `medium`.
- At most 25 turns per case, 12 cases in parallel; one case runs alone first to warm the prompt cache.

The submitted `output.csv` came from run `full2`, whose traces and summary are in `runs/full2/`. Model output varies between runs, so a rerun produces a similar file, not an identical one (see [Reproducibility](#reproducibility)).

Other entry points:

```bash
python main.py --set sample             # the 37 worked samples -> runs/<run_id>/output.csv
python main.py --cases case_01,case_06  # chosen cases -> runs/<run_id>/output.csv
python tests/test_acceptance.py         # offline checks of the data tools, calculator and validator (no API key needed)
```

## Evaluate

```bash
python -m evaluation.main --run runs/<run_id> --judge
```

This writes `evaluation/evaluation.md` (one verdict per case), `evaluation/usage_report.md`, `evaluation/evaluation_results.json` and `evaluation/judge_usage.json`. Drop `--judge` to skip the LLM judge, which is off by default.

To rebuild the submitted report from the saved judge verdicts, without any API calls:

```bash
python -m evaluation.main --run runs/full2 --output ../output.csv --reuse-judge
```

Add `--set sample` to evaluate a sample run against `dataset/sample_output.csv`.

## How the agent uses completed comparisons and proposes tests

**Completed comparisons.** `get_ab_tests` returns, for each recorded test, its arms with the assignment method, the changed element and what was held fixed. It also gives each arm delivery's spend, its latest qualifying-outcome snapshot and its secondary metric, all as of the cutoff. The system prompt tells the agent:

- Credit a single creative element only when it is the only change and audience, placement and offer were held fixed.
- Pool an arm's deliveries only when the assignment supports it. A refill from outside the assignment roster, as in case_52, breaks pooling.
- For language tests, check both the language of the ad copy and the audience's language setting.

An analyzed comparison is written to `comparisons_json` with:

- the recorded `comparison_id` and arm IDs;
- what varied and what was held fixed;
- a `finding` that gives each arm's primary and secondary results, with spend and outcomes, and says which results are pending and which deliveries were pooled.

**Proposed tests.** A proposed test changes one element and keeps the audience, placement, offer and CTA fixed. Its `decision_rule` covers both the primary metric and the secondary limit. Video segment metrics suggest what to test: creative references cite the segment window as mm:ss–mm:ss with its `segment_report_id`. Qualifying outcomes decide what gets funded.

When the request gives prices and dates:

- `calculate` computes the cost as arms × price per arm plus one-time fees.
- It computes the result date as day zero (the start), plus full delivery days, plus full review days.
- The cost is compared with the money left after the rollout: `available_for_test_usd` equals `unallocated_budget_usd`, which counts the rollout only.
- The validator rejects a plan whose `available_for_test_usd` or `fits_budget` contradicts those numbers.

## How the evaluator reviews evidence, reasoning and decision

The evaluator doesn't use the agent's data layer or tools. It recomputes everything from the raw SQLite files with its own SQL ([evaluation/recompute.py](evaluation/recompute.py)) and reads each agent trace ([evaluation/trace_audit.py](evaluation/trace_audit.py)). Each case in `evaluation.md` gets one line for each of these three areas, built by [evaluation/checks.py](evaluation/checks.py):

- **Evidence**
  - Which tools the agent called, in how many turns, and whether it viewed the creative.
  - How many records it cited, whether each one appeared in a tool result, whether any was published after the cutoff, and whether any belongs to another case.
  - Gaps, such as a creative-inspection question answered without `view_creative`.
- **Reasoning**
  - How many single-delivery metric rows were recomputed from the latest snapshots, and whether their statuses and values match.
  - Whether each analyzed comparison is a real test of this case.
  - Each proposed test's arms, decision rule, cost against the money left, and result date.
  - Whether creative segment references match the cited segment windows.
- **Decision**
  - Eligible scopes and client ads, allocations within the binding cap (min of scope cap and ad limit in force), and scope totals.
  - That the budget reconciles, and that every funded option has a confirmed, passing secondary metric.
  - The shared caps stated in the question (template T14) and the minimum-evidence rule (template T10), parsed independently from the question text.

Errors (a broken rule, a wrong status, a citation after the cutoff, or a failed run) give `fail`. Warnings alone give `pass_with_warnings`. Results are also broken down by objective and by question family.

The optional LLM judge ([evaluation/judge.py](evaluation/judge.py)) reads only the prose: creative claims, comparisons and test designs, and the rationale. It checks them against the cited records and the delivery rows behind them. It can't see images, so frame claims are marked not verifiable. An `unsupported` part adds a warning.

## Costs

| Item | Model | Calls | Cost (USD) |
|---|---|---|---|
| Agent, final run `full2` (500 requests) | claude-sonnet-5-5 | 1,338 | $19.78 ($0.040 per request, about 40k tokens per request, mostly cached input) |
| Evaluator LLM judge (500 cases) | claude-sonnet-5-5, effort low | 500 | $4.40 |

Token counts and prices are in [evaluation/usage_report.md](evaluation/usage_report.md). Development runs (samples, pilots and full run #1) aren't included.

## Reproducibility

Two full runs used the same data and nearly the same code; run #2 is the submitted one.

- **Run #1** had 28 failure rows, all from one format bug: the plan was sent as a malformed JSON string. That was fixed before run #2.
- **Run #2 against run #1:** of the 472 cases run #1 answered, only 2 got a different allocation in run #2.
  - **case_36** became a failure row in run #2. This is the **known failure**, described below.
  - **case_595** is a judgment call. The placement approval requires Panchvati, Nashik storefront creative, but ad_71's image footer shows a Sambhajinagar address. Run #1 held the $150 for that reason. Run #2 noticed the same address but funded ad_71 and recommended fixing the address.

**The known failure, case_36.** The agent declared a redundant scope-cap constraint and quoted the tool's own note instead of the question. The quote check rejected it on both submissions, and the repair step can't fix a quote, so the harness wrote the failure row: nothing funded, the full $125 unallocated, and a rationale stating the reason.

A fix exists: revalidate the repaired plan only against constraints whose quotes are verified. It was written after run #2 started and then deliberately reverted, so this code is exactly the code that produced `output.csv`. The proof is that the SHA-256 of `agent/harness/prompts/system.md` (first 12 hex characters `4320304108ab`) equals `system_prompt_sha` in every `runs/full2` trace. Run #2 also had 5 cases with evidence warnings (`pass_with_warnings`).

The data tools, the validator, the CSV writer and the evaluator's rule checks are deterministic. The model's output is not, and sampling parameters can't be fixed on this model.

## Notes

- **Never hand-edit `output.csv`.** Fix the code and rerun.
- **Packaging.** `python package_submission.py --include-run runs/full2` builds `../code.zip` from a clean `../submission-stage/`.
  - It includes that run's traces and summary, and no other run.
  - It leaves out every `.env` file, caches and logs.
  - It aborts if any staged file contains the API key or something shaped like one.
