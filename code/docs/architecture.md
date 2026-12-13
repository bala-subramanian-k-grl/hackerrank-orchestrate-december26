# Architecture

Status: approved on 2026-12-12 and built on 2026-12-13; changes made during the build are marked *Update*. The code is in `code/agent/` (agent), `code/evaluation/` (evaluator) and `code/tests/`. Facts about the data come from [data_dictionary.md](data_dictionary.md).

## The decision

Claude runs as an agent in a loop with tools, one conversation per request, and decides what to fetch and how deep to go. There is no fixed pipeline per question type, because the questions carry their own rules, free-text inputs and judgment calls.

**In one sentence: the tools fetch each case's data as it stood at the cutoff and do the arithmetic, Claude reads the question and the evidence and makes the judgment calls, and a validator checks every plan against the hard rules before it is written.**

- **Harness:** our own Python loop on the Messages API, not the Batch API. Every model call, tool call and token count is logged. The saved traces are the scored agent traces and feed `evaluation/usage_report.md`.
- **Model:** `claude-sonnet-5-5` with adaptive thinking, at `medium` effort to start. The effort is measured on the 37 samples in step 4.
- **Concurrency:** cases run in parallel, with retries on rate limits.

## Changes to the draft design

None of the rules or acceptance checks in the draft are wrong: all 8 acceptance checks hold against the raw data (see [Acceptance checks](#acceptance-checks-for-the-data-tools)). These are the gaps found while checking them, and what this design does about each.

1. **The validator can't see constraints that exist only in text.** case_82's shared $110 cap for ad_135 and ad_136 is stated only in the question. case_59's "use at most one" reservation is also only in the question, and the indivisible bookings appear only in `ad_limits.reason`. A validator that reads only tables can't enforce any of these. So `check_plan` takes `declared_constraints`: each one gives a kind, the numbers and a verbatim quote. The validator checks that the quote appears in the question or in a note the tools returned, then enforces the constraint. The agent could still leave a constraint out, so the evaluator parses the 18 shared-cap questions (template T14) itself.
2. **A missing ad limit means no ad-level cap.** In 53 of the 59 sample allocations, no ad limit was known by `as_of`, and the samples spent up to the scope cap. 18 eligible scored scopes have neither a scope cap nor an ad limit, so only the budget bounds them. The tools return `null` for these caps and say what it means.
3. **`ad_limits.max_spend_usd` can be a block price rather than a ceiling** (case_59, case_63). `get_limits` flags notes that read as an indivisible booking. The agent declares the booking as an `all_or_nothing` constraint, and the validator then accepts only exactly that amount or nothing.
4. **"Passes the secondary limit" means confirmed and passing.** All 59 sample allocations have secondary status `confirmed` and `meets_limit: true`. So a pending, unavailable or partial-window secondary blocks funding.
5. **A strict `submit_plan` schema has to list every field up front.** Strict tool schemas need `additionalProperties: false` on every object. The samples use fields the field guide doesn't show: `spend_usd`, `qualifying_outcomes`, `numerator`, `denominator`, `reason`, `source_id`, `estimated_cost_usd`, `available_for_test_usd` and `fits_budget`. The contract also allows forecast and feasibility fields "when the request calls for them". The schema therefore declares all of these as optional fields. Strict schemas also drop `minimum` and `maxLength`, so the validator checks ranges.
   *Update after the build:* the API rejected the strict schema as too large to compile (HTTP 400 "compiled grammar is too large"), so strict mode is off and `check_plan` validates the contract. Without strict mode the model sometimes sent the plan as one malformed JSON string. That caused 28 failures in full run #1. So `submit_plan` now takes the plan's fields as top-level arguments, and the harness merges split fields and recovers a string with trailing text.
6. **The request, the brief and the scopes go in the first message.** Every case needs all three, so making the agent fetch them would cost 2 to 3 extra round trips per case, about 1,000 to 1,500 model calls per full run. The agent still decides everything else it fetches. The trace logs this prefetched evidence like any other tool result.
7. **Parallel requests can't share a cache that is still being written.** A cache entry becomes readable only once the first response starts streaming. So the harness runs one case first to warm the cached system prompt and tools, then starts the rest. The system prompt and tool list stay byte-identical across cases, with no case data or dates in them.
8. **Line endings are our choice.** The problem statement doesn't fix them, and `sample_output.csv` uses CRLF. We write LF as you asked. Python's `csv` module writes CRLF unless told otherwise, so the writer sets `lineterminator="\n"`.
9. **The classifier labels cases but doesn't route them.** It is used for reports, picking the pilot cases and the evaluator's template checks. It is never shown to the agent, which keeps the "no pipeline per type" decision.

## How one case runs

```text
main.py ─ cases in parallel (semaphore), after one warm-up case
  │
  ├─ first user message: request row + brief + scopes (from CaseView)
  │
  ├─ loop until submit_plan is accepted (turn cap, e.g. 40)
  │     Claude ──tool_use──► tool registry, bound to this case_id
  │                              └─► CaseView: as_of filter, latest snapshot, status, caps
  │            ◄─tool_result─  (JSON text, or images from view_creative)
  │
  ├─ submit_plan(plan, declared_constraints)
  │     └─ check_plan: errors go back once as the tool result; Claude resubmits
  │
  └─ row → output writer;  trace + usage → runs/<run_id>/traces/<case_id>.jsonl

after all cases: output.csv at the repo root (500 rows), usage summary
```

## Module layout

```text
code/
  main.py                    run cases → output.csv at the repo root, traces, usage
  requirements.txt           anthropic, imageio-ffmpeg (install needs your approval)
  README.md                  setup, run, design summary, known nondeterminism
  docs/                      data_dictionary.md, architecture.md
  agent/
    config.py                model, effort, max_tokens, concurrency, prices, paths
    question_types.py        template classifier (moved in step 1)
    data/
      store.py               read-only SQLite + CSV + brief loading
      case_view.py           CaseView(case_id): as_of filter, latest snapshot, status, limit in force, caps
    tools/
      registry.py            tool schemas, dispatch, is_error results
      data_tools.py          the get_* tools
      creative.py            view_creative: images, video frames, crop
      calculate.py           exact Decimal arithmetic
      check_plan.py          validator
      submit.py              submit_plan schema and acceptance
    harness/
      client.py              Anthropic client, retries, refusal handling, usage capture
      loop.py                per-case loop, turn cap, submit nudge, failure row
      trace.py               JSONL trace and usage records
      prompts/system.md      role, the rules and traps, output contract summary
    output/
      contract.py            header, field rules, failure row
      csv_writer.py          compact JSON, LF, coverage checks
  evaluation/
    main.py                  evaluator CLI
    recompute.py             its own SQL; imports nothing from agent/ except contract.py and question_types.py
    trace_audit.py           evidence retrieved, cutoff violations
    judge.py                 LLM judge for creative claims, comparisons, rationale
    report.py                writes evaluation.md and usage_report.md
    traces/                  scored agent traces from the final run
  tests/
    test_acceptance.py       the 8 data-tool checks below
```

## Tools

Rules that apply to every tool:

- **One case per tool set.** The harness binds every tool to one case, and no tool takes a `case_id`, so the agent can't read another case.
- **Nothing after the cutoff.** Rows published on the `as_of` date are returned, and rows published after it are not. That covers outcome and secondary reports, ad limits and peer reports (by `reported_on`), deliveries (by `delivery_date`), A/B designs and video segments. Pending rows show `settles_on`.
- **Source IDs on every row.** Each row carries the ID to cite in `evidence_refs_json`: `report_id`, `limit_id`, `delivery_id`, `scope_id`, `ad_id`, `comparison_id`, `segment_report_id` or `case_id`.
- **Compact output.** Results are compact JSON. Every filter is optional and defaults to everything in the case. A bad input returns an `is_error` result that names the expected input.

| Tool | Input | Output |
|---|---|---|
| `get_request` | none | `case_id`, `campaign_id`, `as_of`, `decision_deadline`, `budget_usd`, `objective`, `success_event`, `outcome_value_usd`, `incentive_cost_usd`, `secondary {metric, operator, limit_pct}`, `question`. Also in the first message. |
| `get_brief` | none | `campaign_id`, `brand`, the brief's Markdown text. Also in the first message. |
| `get_scopes` | `include_ineligible` (default true) | Per scope: `scope_id`, country, region, audience, platform, channel, device, os, language, `age_band` (raw and dash-normalized), `eligible`, `scope_cap_usd` (`null` means no scope cap), `cap_note`. Also in the first message. |
| `get_deliveries` | `scope_ids`, `ad_ids` | Per delivery: `delivery_id`, `scope_id`, `ad_id`, `delivery_date`, impressions, clicks, interactions, `video_starts`, `spend_usd`. |
| `get_ads` | `ad_ids` | Per client ad in this case: `ad_id`, `ad_copy`, `cta`, `media` (list of `{path, kind: image\|video}`; empty means a text ad, and carousels list several), `brand`. |
| `get_outcomes` | `delivery_ids`, `events`, `include_history` | Per delivery and event: `ad_id`, `scope_id`, `event`, `stage`, `is_success_event`, and the latest known snapshot as `{report_id, count, status: confirmed\|pending, reported_on, settles_on, measurement_definition}`. With `include_history`, the earlier snapshots too, marked superseded. |
| `get_secondary` | `delivery_ids`, `metric` (default: the request's), `all_metrics` | Per delivery: the latest snapshot `{report_id, metric, numerator, denominator, value_pct (2 dp), window_days, status, settles_on, reported_on}` and `meets_limit` against the request's operator and limit (`null` if pending). A delivery with no report comes back as `status: unavailable`, `meets_limit: null`. |
| `get_limits` | `scope_ids`, `ad_ids` | Per scope and ad: `in_force` (latest row with `reported_on ≤ as_of` and `effective_on ≤ as_of`, or `null` for no ad limit), `binding_cap_usd` = min(scope cap, ad limit) ignoring `null`s, `superseded` rows, `future` rows labelled `takes_effect: after_deadline` or `before_deadline`, and a `block_booking_hint` taken from the note's wording. Every row keeps its `reason`. |
| `get_ab_tests` | `comparison_ids` | Per test: `comparison_id`, `reported_on`, and per arm the `arm_id`, deliveries, scopes, ads, `assignment_method`, `changed_element` and `held_fixed`, plus each delivery's spend and latest success-event and secondary snapshot, so one call covers a test. |
| `get_video_segments` | `delivery_ids` | Per video delivery: `ad_id`, `media_path`, `played_window_ms` [first start, last end], and segments `{segment_report_id, start_ms, end_ms, mm:ss range, playbacks_at_start, playbacks_at_end, dropoff_pct, cta_clicks}`. |
| `get_peers` | none | Peer ads linked to this campaign: copy, CTA, media, each delivery's scope description, spend and clicks, the latest outcome snapshots with `measurement_definition`, and the latest secondary snapshots, all cut at this case's `as_of`. Marked `fundable: false`. |
| `view_creative` | `ad_id`, `timestamps_ms` (max 6), `crop` (optional box, as fractions of width and height) | A text block (copy, CTA, media path, kind, video duration), then images: every image of an image or carousel ad, or video frames at the requested times on the original file's clock, each labelled "ad_200 @ 00:01.250". With no timestamps, 4 evenly spaced frames. Images are downscaled before they are sent, and the trace stores the path and timestamp, not the image bytes. Peer ads are allowed. |
| `calculate` | `op` and its arguments | Exact Decimal results, each with the formula that produced it. Ops: `cost_per_outcome` (pooled: total spend ÷ total outcomes), `rate_pct`, `net_value`, `project_outcomes` (with `rounding: floor`), `test_cost` (arms × price + one-time fees), `result_date` (day zero + delivery days + review days), `add_days`, and `expr`, a safe arithmetic expression with floor, ceil, round, min and max. |
| `check_plan` | the plan fields as top-level arguments, plus `declared_constraints` | `{ok, errors[], warnings[]}`, each with a code, a path into the plan and a message. See below. |
| `submit_plan` | the plan fields as top-level arguments, plus `declared_constraints` | Runs `check_plan`. Accepted: `{accepted: true}` and the loop ends. Rejected the first time: the errors come back as the tool result for one resubmission. |

The `plan` is the output row without `case_id`, written as JSON objects rather than strings: `allocations`, `unallocated_budget_usd`, `decision_metrics`, `creative_recommendations`, `comparisons`, `evidence_refs` and `rationale`. The writer serializes it.

`declared_constraints` items have one of these kinds: `shared_cap {ad_ids or scope_ids, limit_usd}`, `at_most_one {options}`, `all_or_nothing {ad_id, scope_id, amount_usd}`. Each item also carries a `quote`.

## check_plan

**Errors** (the plan is rejected):

- The budget doesn't reconcile: the allocations plus `unallocated_budget_usd` must equal `budget_usd` to the cent. Test costs are not subtracted (samples case_636 and case_637). Amounts must be greater than 0 and have at most 2 decimals.
- A funded scope isn't one of this case's scopes with `eligible = 1`, or a funded ad isn't a client ad of this campaign.
- An allocation is over its `binding_cap_usd`, or a scope's total is over its scope cap.
- A declared constraint is broken, or its quote isn't found in the question or in a note the tools returned.
- A funded ad and scope has no `decision_metrics` row, or that row's secondary isn't `confirmed` with `meets_limit: true`. Or a row's operator or limit differs from the request, or its `meets_limit` contradicts its own value.
- A cited `source_id` doesn't exist, belongs to another case, was published after `as_of`, or never came back in a tool result during this conversation.
- A contract error: a wrong type, an unknown status or unit, a value where the data has `null` (or the reverse), an analyzed comparison without a real `comparison_id` or `finding`, a proposed comparison without a `decision_rule`, an `available_for_test_usd` that differs from `unallocated_budget_usd`, or a `fits_budget` that contradicts the cost.

**Warnings** (returned, but the plan is still accepted):

- A reported single-delivery metric differs from the value the data layer computes. This is a warning, not an error, because pooled values are legitimate.
- An ad is funded in a scope where it has no confirmed qualifying outcome.
- Money is left unallocated while a passing, confirmed option still has room.

## Harness

- **Request settings:** `model="claude-sonnet-5-5"`, `output_config.effort` set explicitly (the API default for this model is `high`), adaptive thinking, and `max_tokens` sized for thinking plus the plan (start at 32k). In step 4 we also measure `thinking: {type: "between_tools"}`, which turns thinking off; it is the cheapest setting and allows effort `high` or below.
- **No forced tool choice** (`any` and `tool` return a 400 on this model). The system prompt says to finish with `submit_plan`. If a turn ends without the call, the harness appends one reminder. If the turn still ends without it, the case gets a failure row.
- **History is append-only.** Each assistant turn goes back unchanged, thinking blocks included, and validator errors go in as the `submit_plan` tool result. Nothing earlier in the conversation is edited, which keeps the cache and the model's preserved thinking valid.
- **Caching:** automatic caching (top-level `cache_control`) moves the breakpoint forward every turn. The system prompt and tools form one stable prefix shared across cases, and the minimum cacheable length is 512 tokens. `cache_read_input_tokens` is checked on the warm-up case.
- **Refusals:** check `stop_reason` before reading content. Server-side fallback (`fallbacks: "default"`) retries only `cyber` and `frontier_llm` declines, on `claude-sonnet-5`. If it fires, the usage report breaks tokens down by model, as the problem statement requires. A refusal that isn't rescued gets a failure row.
- **Rate limits:** the SDK retries 429 and 5xx responses with `retry-after` (`max_retries` raised). A semaphore caps the number of cases in flight, and each case has a turn cap and a wall-clock timeout.
- **Traces:** one JSONL file per case. Each record has the request settings and system-prompt hash, each assistant turn (text, tool calls, thinking blocks as returned), each tool result (images stored as references), each `check_plan` result, the final row, and per-call usage (input, cache write, cache read, output) with the model that served it.
- **Failure row:** empty allocations, the full budget unallocated, `[]` for the other JSON columns, and a rationale that says what failed.

## Where each rule is enforced

| # | Rule (from the walkthroughs) | Data tools | calculate | check_plan | Prompt | Evaluator |
|---|---|---|---|---|---|---|
| 1 | Only what was published by `as_of` | ✔ tables | | ✔ citations | ✔ dates inside the text | ✔ |
| 2 | Latest snapshot by `reported_on` | ✔ | | | | ✔ |
| 3 | NULL means pending, 0 is measured; settles after the deadline | ✔ status, `settles_on` | | ✔ null vs 0 | ✔ | ✔ |
| 4 | Only `success_event` with stage `outcome` counts | ✔ labels | | | ✔ | ✔ |
| 5 | Exact secondary metric, operator direction, at the limit passes, missing means unavailable | ✔ | ✔ | ✔ | | ✔ |
| 6 | No ineligible scopes or their history | ✔ labels | | ✔ funding | ✔ history | ✔ |
| 7 | Binding cap, limit in force, future limits, shared caps | ✔ | | ✔ incl. declared | ✔ | ✔ incl. T14 parse |
| 8 | Formula inputs in notes; decoys | ✔ hides late rows | | ✔ quotes | ✔ | judge |
| 9 | Identical questions can have different answers | ✔ per-case data | | | ✔ | ✔ twin report |
| 10 | Request overrides the brief | | | | ✔ | ✔ |
| 11 | Match claimed numbers to delivery records | ✔ | | warning | ✔ | ✔ |
| 12 | Peers only as comparable benchmarks, never funded | ✔ `fundable: false` | | ✔ | ✔ | judge |
| 13 | Single-change credit; pooling only with valid assignment; language checks | ✔ test prose | ✔ pooled | | ✔ | judge |
| 14 | Test design, cost, timing; unallocated counts the rollout only | | ✔ | ✔ | ✔ | ✔ |
| 15 | Creative evidence by timestamp, detail or copy line | ✔ frames, windows | | ✔ refs exist | ✔ | judge |
| 16 | Leaving money unallocated is often right | | | warning | ✔ | ✔ |
| 17 | Follow the question's formula and rounding | | ✔ | | ✔ | ✔ B1/T15 recompute |
| 18 | Data quirks (dashes, carousels, text ads, metric names) | ✔ | | | | |

## Acceptance checks for the data tools

Each check was run against the raw data on 2026-12-12. In step 2 they become [`tests/test_acceptance.py`](../tests/test_acceptance.py), run against the tools.

| Case | What the tools must return | Raw data confirms |
|---|---|---|
| case_01 | Seattle text (ad_12, delivery_04) uninstall rate pending, settling 2026-06-08; the 0/28 report of 06-08 hidden. Boston text limit in force $55. | ✔ secondary-report_04 pending; secondary-report_05 dated after `as_of`; ad-limit_01 |
| case_59 | ad-limit_738 ($11.45) and outcome-report_1669 (120) hidden; ad-limit_737 and ad-limit_739 returned. | ✔ both hidden rows are dated 2026-07-25, after `as_of` 07-24 |
| case_62 | Northeast ad_135 limit in force $0; ad-limit_139 flagged as taking effect after the deadline. | ✔ ad-limit_138 $0; ad-limit_139 effective 10-11, deadline 10-10 |
| case_43 / case_139 | ad_41 has 20 confirmed orders in case_43; in case_139 it is pending until 03-28. | ✔ outcome-report_1643 dated 03-24; outcome-report_1832 pending, settling 03-28 |
| case_209 | ad_54 target-company share 93/120 = 77.50%, not 101/120 = 84.17%. | ✔ secondary-report_2506 (newer, lower ID) beats secondary-report_2507 |
| case_50 | New York ad_01 limit in force $47. | ✔ ad-limit_10; ad-limit_11 ($42) dated after `as_of` |
| case_37 | The planning-deck row comes back as stage `funnel`. | ✔ outcome-report_2773 `planning_deck_credited_outcomes`, stage funnel |
| case_71 | Played windows 400–4400 ms and 31700–35800 ms. | ✔ delivery_1978 and delivery_1979, same video file |

## Evaluator

Separate code that recomputes numbers from the raw data with its own SQL, not through the agent's tools. For each scored case it gives one verdict (`pass`, `pass_with_warnings` or `fail`) with reasons, written to `evaluation/evaluation.md`.

- **Evidence:** the trace shows the brief, the funded scopes and the cited records being fetched. No cited record was published after `as_of`, and every cited record belongs to this case or to its campaign's peers.
- **Reasoning:** decision metrics are recomputed from the latest snapshots: primary value, secondary value, status and `meets_limit`. Formula cases (B1 and T15) are recomputed from the question's own formula. Test cost and dates are recomputed.
- **Decision:** eligibility, ad and scope caps, the shared caps parsed from T14 questions, T10's minimum-evidence rule, the budget, and a passing secondary for every funded option. Twins with identical requests are reported side by side.
- **LLM judge** (`--judge`, off by default): used only for whether creative claims, comparisons and test designs, and the rationale follow from the cited records. It also sees the delivery rows behind those records. It can't see frames, so claims about what a frame shows are marked not verifiable. An `unsupported` part adds a warning, and the judge never changes a rule check. It stops at a set spend limit ($15 by default), and its tokens are reported separately from the scored run.
- **Per-case report:** each case gets an Evidence line (what was fetched and cited, and anything after the cutoff), a Reasoning line (recomputed metric rows matched, test cost and timing, segment references) and a Decision line (eligibility, caps, budget, secondary limit, shared caps and minimum evidence).
- **Samples:** the 37 samples run through the same agent and are compared with `sample_output.csv` on allocations, unallocated budget and metric statuses. The evaluator doesn't rely on them alone, because 28 of the 37 match no scored template.

## Output

- `output.csv` at the repo root. The header is exact, there are 500 rows in `marketing_requests.csv` order, and every `case_id` appears once (asserted before writing).
- JSON cells are single-line and compact (`separators=(",", ":")`, `ensure_ascii=False`), as in the samples. `null` means pending or not reportable, and `0` means a measured zero. Money is rounded to cents through Decimal.
- UTF-8 with LF line endings. A failed case still gets its row. The CSV is never edited by hand: fixes go into the code, and the run is repeated.

## Dependencies

- Python 3.14.7 is installed. `anthropic` and `imageio-ffmpeg` are not, and nothing will be installed without your approval.
- **Video frames:** `imageio-ffmpeg` is the simplest option on Windows. `pip install imageio-ffmpeg` brings a bundled ffmpeg binary with no PATH change and no admin rights, and `imageio_ffmpeg.get_ffmpeg_exe()` returns its path. The same binary also resizes and crops images, so Pillow isn't needed. The alternatives are worse here: `winget install Gyan.FFmpeg` is a system install that needs a PATH change, and `opencv-python` seeks less precisely on some codecs.
- Media: 148 JPG references and 92 MP4 references (28 video files), all present, the largest 3.8 MB.

## Open question

After the one resubmission, if `check_plan` still reports errors, what should the harness write? My recommendation:

- **Contract errors:** write the failure row.
- **Rule errors:** repair the plan deterministically. Drop allocations that are ineligible or fail the secondary limit, clip the rest to their caps, recompute the unallocated budget, and append a note to the rationale. The evaluator flags the case as repaired.

The alternative is a failure row in both cases.

## Build steps

1. This document and the classifier. ← here
2. Data layer and data tools; run the acceptance checks.
3. `calculate`, `check_plan`, the harness and the CSV writer; run case_01, case_06 and case_59 and compare.
4. Run the 37 samples; measure tokens and cost; choose the effort level and decide whether any question type needs a stronger model.
5. Run all 500 as a baseline, then build the evaluator.
