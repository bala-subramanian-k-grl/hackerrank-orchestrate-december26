# Data dictionary

This file covers what each input table holds, how the tables connect, and which dates must be checked against a request's `as_of` cutoff. All counts come from queries run on the kickoff dataset on 2026-12-12. Rules that come from the data but are not shown in a worked sample are marked **inferred**.

Columns marked ⚠ are easy to misread. The notes under each table explain why.

## Inputs at a glance

Each `.sqlite` file holds exactly one table with the same name as the file, so there are 8 tables in total.

| Source | One row means | Rows | Key |
|---|---|---|---|
| `marketing_requests.csv` | One scored client decision | 500 | `case_id` |
| `sample_marketing_requests.csv` | One practice decision, answered in `sample_output.csv` | 37 | `case_id` |
| `campaign_briefs/*.md` | One campaign's goal, audience, outcome definition and total budget | 30 files | `Campaign ID` line |
| `case_scopes` | One market, audience and placement that a request may or may not fund | 1,239 | `scope_id` |
| `ads` | One ad variant (copy, CTA and media) | 221 | `ad_id` |
| `delivery_report` | One run of one ad in one scope on one date | 2,155 | `delivery_id` |
| `outcome_reports` | One funnel-step count for one delivery, as published on one date | 4,571 | `report_id` |
| `secondary_reports` | One limit-metric count for one delivery, as published on one date | 2,193 | `report_id` |
| `ad_limits` | One operations update on how much more one ad may spend in one scope | 792 | `limit_id` |
| `ab_tests` | One delivery assigned to one arm of a completed comparison | 210 | `comparison_id` + `delivery_id` |
| `video_segment_metrics` | Viewing counts for one time window of one video delivery | 594 | `segment_report_id` |

## How the tables join

```text
marketing_requests.csv
│  case_id, campaign_id, as_of, decision_deadline, budget_usd, ...
│
├── campaign_id ──► campaign_briefs/<brand>.md   (match the "Campaign ID" line, not the file name)
│
├── case_id ──► case_scopes.case_id               (one request has several scopes)
│                 │
│                 ├── scope_id ──► delivery_report.scope_id   (one scope has 1 to 5 deliveries)
│                 │                  │
│                 │                  ├── ad_id ──► ads.ad_id
│                 │                  └── delivery_id ──► outcome_reports
│                 │                                      secondary_reports
│                 │                                      ab_tests
│                 │                                      video_segment_metrics
│                 │
│                 └── scope_id + ad_id ──► ad_limits
│
└── campaign_id ──► ads.campaign_id where ad_source = 'peer'
                      └── ad_id ──► delivery_report ──► peer scopes (case_scopes rows with no case_id)
```

These facts were checked against the data:

- **Every scope belongs to exactly one request.** `scope_id` is unique in `case_scopes`, so each request has its own set of scopes, deliveries and reports. The same `ad_id` appears in many requests, but each request has its own `delivery_id`s for it.
- **Client and peer evidence are reached by different paths.** Client ads (`ad_source = 'campaign'`) run only on scopes that have a `case_id`. The 14 peer ads run only on the 45 scopes with no `case_id`. To find peer evidence for a request, start from `ads.campaign_id = <request campaign_id> AND ad_source = 'peer'`, not from `case_scopes`.
- **No links are broken.** Every `ad_id`, `scope_id` and `delivery_id` reference resolves, and every request has scopes.
- **Every client delivery's ad belongs to the request's campaign.**
- **Names match exactly.** For every request, its `success_event` appears as an `outcome_reports.event` with `stage = 'outcome'` on at least one of its deliveries, and its `secondary_metric` appears in `secondary_reports.metric`. No fuzzy matching is needed.

## Dates to compare with `as_of`

**General rule:** a record is known if its publication date is on or before `as_of`, inclusive. Sample case_01 confirms the boundary: it applies `ad-limit_01`, which was reported on case_01's `as_of` date (2026-06-05).

Sort snapshots by date, never by report ID. In 4 pairs of secondary reports, the report with the higher ID is the older one.

| Column | Rule | Rows that break it if skipped |
|---|---|---|
| `marketing_requests.as_of` | The cutoff. Nothing published after it may be used. | — |
| `marketing_requests.decision_deadline` | The date the plan will be used. Check proposed-test timing and future-dated limits against it. | — |
| `delivery_report.delivery_date` | Always on or before `as_of` for a request's own deliveries. Keep the check anyway; it costs nothing. | 0 |
| `outcome_reports.reported_on` | Keep rows with `reported_on ≤ as_of`. For each delivery and event, use the latest one. | 54 |
| `outcome_reports.settles_on` | Filled only on pending rows. If the latest known row is pending, report status `pending`, with the value expected on `settles_on`. | — |
| `secondary_reports.reported_on` and `settles_on` | Same rules as the outcome reports. | 71 |
| `ad_limits.reported_on` | Ignore rows with `reported_on > as_of`. | 116 |
| `ad_limits.effective_on` | Of the known rows, the limit in force is the latest one with `effective_on ≤ as_of`. | 68 known rows take effect after the deadline (see [ad_limits](#ad_limits)) |
| `ab_tests.reported_on` | When the test design was published. Always on or before `as_of` within a request. The arms' results come from the outcome and secondary reports, so those date rules still apply. | 0 |
| `video_segment_metrics.reported_on` | Always on or before `as_of` within a request. Keep the check. | 0 |
| Peer reports | Peer scopes have no request, so joining through a request doesn't filter them. Compare their `reported_on` with the requesting case's `as_of` directly. | — |
| Dates inside `question` | Some questions carry their own dates, such as "contribution terms published and effective on 2026-12-15". Compare these with `as_of` too. | — |

## Tables

### marketing_requests.csv and sample_marketing_requests.csv

Both files have the same 13 columns. The 37 sample answers are in `sample_output.csv`, matched by `case_id`.

| Column | Meaning |
|---|---|
| `case_id` | Request ID. Joins to `case_scopes.case_id` and to `output.csv`. |
| `campaign_id` | Joins to the brief and to `ads.campaign_id`. There are 30 campaigns, about 17 requests each. |
| `question` ⚠ | Free text that often carries rules found in no other column. |
| `as_of` | Evidence cutoff, from 2026-01-13 to 2026-12-20. |
| `decision_deadline` | The date the plan will be used. |
| `budget_usd` ⚠ | Money to allocate in this request: $120 to $215. |
| `objective` | `cost_per_outcome` (418 rows): minimize spend ÷ qualifying outcomes. `net_value` (52): maximize dollar value. `max_confirmed_outcomes` (30): maximize the count. |
| `success_event` | The qualifying outcome. Equals an `outcome_reports.event`. |
| `outcome_value_usd` ⚠ | Dollar value of one qualifying outcome. Filled on 36 of the 52 `net_value` rows only. |
| `incentive_cost_usd` ⚠ | Filled on 10 `net_value` rows only. Not defined anywhere. |
| `secondary_metric` | Equals a `secondary_reports.metric`. |
| `secondary_operator` | `<=` (490 rows) is a ceiling on something bad. `>=` (10 rows) is a floor on something good. |
| `secondary_limit_pct` | The limit in percent: `6` means 6%. A value exactly at the limit passes. Sample case_25 treats 94.0 against a floor of 94 as meeting the limit. |

Notes:

- `question` can add the exact counting rule ("paid and fulfilled, with returns deducted"), a minimum amount of evidence ("require at least 9 confirmed outcomes"), per-ad dollar values with their own dates, test prices and deadlines, and claims to check ("the latest performance deck credits one creative…").
- `budget_usd` is the money for this request. The total budget in the brief covers the whole campaign.
- `outcome_value_usd`: in the samples, net value = qualifying outcomes × `outcome_value_usd` − spend. This holds for all 16 metric rows in case_12 and case_27. The other 16 `net_value` requests give per-ad values in the question text instead, for example "$22 per qualifying unit for ad_09 and $25 for ad_11".
- `incentive_cost_usd` looks like a per-outcome incentive cost to subtract (example value: 0.55). No sample uses it. Confirm how to apply it from the question text before relying on it.
- **Ceiling or floor:** all 10 scored floors are "share of" metrics, such as `target_company_share_of_booked_demos`. The 4 sample floors are named differently: `ai_factory_guide_delivery_success_rate`, `two_channel_publish_success_rate`, `published_workflow_verification_rate` and `sandbox_publish_verification_rate`. Take the direction from `secondary_operator`, never from the metric name.

### campaign_briefs/*.md

There are 30 Markdown files, named by brand (`target.md`), not by campaign ID. Each has a `**Campaign ID** \`campaign_NN\`` line, which is the join key. Sections:

- **What the campaign is about:** markets and products.
- **Success criteria:** primary metric and qualifying outcome.
- **Budget:** total budget, testing allowance and decision deadline.

⚠ The total budget and testing allowance cover the whole campaign, not one request.

### case_scopes

One row is one combination of market, audience and placement listed for one request. Client scopes carry eligibility and spend caps; peer scopes carry neither.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `scope_id` | text | 0 | Key. Unique across the table, so each scope belongs to one request. |
| `case_id` | text | 45 NULL | The request. NULL means a peer scope, where a competitor ad ran. |
| `country` | text | 0 | 2-letter country code (20 values). |
| `region` ⚠ | text | 0 | A city, state, whole country or description, such as "nonparticipating parlour catchment" (63 values). |
| `audience` | text | 0 | Free-text audience description (225 values). |
| `platform` | text | 0 | Facebook, Instagram, LinkedIn, YouTube, Google Ads or Fanout. |
| `channel` ⚠ | text | 0 | The placement within the platform, such as `facebook_feed`, `instagram_reels`, `youtube_in_feed`, `workspace_prompt` or `app_acquisition` (16 values). |
| `device` | text | 0 | mobile, desktop or tablet. |
| `os` | text | 0 | iOS, Android, web, Windows, iPadOS, macOS, Linux or ChromeOS. |
| `language` ⚠ | text | 2 NULL | The audience's language setting, as a locale such as `en-US`, `ko-KR` or `vi`. |
| `age_band` ⚠ | text | 0 | "18+", "55+" or a range. The same range can be written with a hyphen or an en dash. |
| `eligible` ⚠ | int | 45 NULL | 1 means this request may fund the scope (726 rows). 0 means it is listed but must not be funded (468). NULL means a peer scope. |
| `max_spend_usd` ⚠ | real | 593 NULL | The most this request may spend in the scope. |

Notes:

- `language` is the audience setting, not the language of the ad. For a language comparison, the problem statement asks you to check both this column and the language of `ads.ad_copy`.
- `age_band`: "18-24" (120 rows) and "18–24" (8 rows) are the same band, and the same happens for "25-44" and "25–44". Normalize the dash before comparing.
- `max_spend_usd` is NULL on every ineligible scope and every peer scope. On 80 eligible scopes NULL means there is no scope-level cap; 62 of those have `ad_limits` rows instead. `0` on 29 eligible scopes means the cap is used up. Sample case_29 says "New York has reached its cap."
- Ineligible scopes are not empty: 465 of the 468 have deliveries and reports. Their numbers can look attractive, but the money can't go there. Sample case_29: "Mexico City is out of scope even with 27 verified publishes."

### ads

One row is one ad variant. The output's `ad_variant_id` is this `ad_id`.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `ad_id` | text | 0 | Key (221 variants). |
| `campaign_id` ⚠ | text | 0 | For a client ad, its campaign. For a peer ad, the client campaign it is relevant to. |
| `ad_copy` | text | 3 NULL | The ad text. It can span several lines, be written in other languages (for example Vietnamese or Korean) and contain emoji. |
| `cta` ⚠ | text | 18 NULL | The button label. |
| `media_path` ⚠ | text | 8 empty | Path to the image or video, relative to `dataset/`. |
| `ad_source` | text | 0 | `campaign` (207 rows, the client's own ads) or `peer` (14, competitors' ads). Peer ads are never funded. |
| `brand` | text | 0 | 30 client brands and 10 peer brands. |

Notes:

- `cta` capitalization varies: "Shop Now" (51) and "Shop now" (14), "Learn More" (51) and "Learn more" (15). Decide on purpose whether a capitalization difference counts as a creative change.
- `media_path`: empty means a text-only ad (7 Fanout ads and Starbucks `ad_12`). Three carousel ads list several image paths separated by newlines, so split the field before opening files. Up to 9 variants share one media file, so variants often differ only in copy or CTA.

### delivery_report

One row is one run of one ad in one scope on one date, with its spend.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `delivery_id` | text | 0 | Key. Joins to every report table. |
| `scope_id` | text | 0 | Where it ran. Each scope has 1 to 5 deliveries. |
| `delivery_date` | text | 0 | Run date, from 2025-02-18 to 2026-12-09. 211 runs are in 2025. |
| `impressions` | int | 0 | Times the ad was shown. |
| `clicks` | int | 0 | Clicks on the ad. |
| `interactions` ⚠ | int | 0 | Always at least `clicks`. Not defined in the docs. |
| `video_starts` ⚠ | int | 1,252 NULL | Video plays. NULL for every image and text ad and filled for every video ad, so NULL here means "not applicable", not "pending". |
| `spend_usd` | real | 0 | Money spent on this run. |
| `ad_id` | text | 0 | Which ad ran. |

Notes:

- `interactions` probably adds other engagement, such as reactions, to clicks. Don't use it as a click count.
- Cost per outcome = `spend_usd` ÷ qualifying outcomes. To pool several deliveries, add up the spend and the outcomes separately, then divide. Sample case_06: ($51 + $54) ÷ (18 + 19) = $105 ÷ 37 = $2.84.
- Past runs average about $513 of spend for client ads, much more than a request budget. Past spend is evidence; the money to allocate is `budget_usd`.

### outcome_reports

One row is the count for one funnel step of one delivery, as published on one date. A delivery can have several snapshots of the same step.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `report_id` | text | 0 | Key. Cite it in `evidence_refs_json`. |
| `delivery_id` | text | 0 | The delivery. Every delivery has at least one row. |
| `event` | text | 0 | Step name (82 values), such as `guide_form_submitted` or `unique_confirmed_intended_guide_download`. |
| `stage` ⚠ | text | 0 | `funnel` means an intermediate step. `outcome` means a possible qualifying outcome. |
| `count` ⚠ | int | 62 NULL | Number of events. NULL means pending; 0 means a measured zero (40 rows). |
| `reported_on` | text | 0 | Publication date. Compare it with `as_of`. |
| `settles_on` ⚠ | text | 4,509 NULL | Filled only when `count` is NULL: the date the value is expected, 2 to 8 days after `reported_on`. |
| `measurement_definition` ⚠ | text | 4,049 NULL | How the count was measured. Present on every peer row and on 432 client rows. |

Notes:

- `stage` and `event`: 2,019 of 2,155 deliveries have one funnel event and one outcome event, and 114 have three events. Use the event that equals the request's `success_event`. Funnel counts are larger and make an ad look better. In sample case_06, `delivery_86` has 30 form submissions but only 18 confirmed downloads: $1.70 versus $2.83 per result.
- `count` is NULL exactly when `settles_on` is filled. Every pending row is later followed by a row with a value; whether that value is known depends on `as_of`.
- **Snapshots:** 167 delivery-and-event pairs have 2 or 3 snapshots, and counts can be revised sharply. `delivery_1000` went from 140 (2026-08-20) to 70 (2026-08-28). Use the latest snapshot known by `as_of`.
- `measurement_definition` on client rows flags data-quality problems, for example "Provisional browser-session completions. Previews and migrated drafts may appear more than once." or "The final day is a partial export." **Inferred:** treat these as reasons to mark a value `partial_window` or to leave it out. On peer rows, use the definition to judge whether the benchmark is comparable. Best Buy's peer outcome is "One paid Garmin unit fulfilled before the promised date", while Target's brief counts units net of cancellations and returns.

### secondary_reports

One row is the limit metric for one delivery, as published on one date.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `report_id` | text | 0 | Key. Cite it. |
| `delivery_id` | text | 0 | The delivery. 2,096 of 2,155 deliveries have at least one row. |
| `metric` | text | 0 | Metric name (61 values). Filter on the request's `secondary_metric`. |
| `numerator` ⚠ | int | 77 NULL | Count of what the metric measures. NULL means pending; 0 means a measured zero (95 rows). |
| `denominator` | int | 0 | The base the count is measured against (6 to 2,227). |
| `window_days` ⚠ | int | 0 | Length of the review window in days, mostly 3 or 7. |
| `reported_on` | text | 0 | Publication date. |
| `settles_on` ⚠ | text | 2,116 NULL | Filled only when `numerator` is NULL: the date the value is expected. |

Notes:

- Value in percent = `numerator` ÷ `denominator` × 100. The samples round it to 2 decimals: 1 of 19 gives 5.26.
- `numerator` counts what the metric name describes. For a ceiling it counts the bad thing, such as failed deliveries. For a floor it counts the good thing, such as 93 target-company demos out of 120 booked.
- 20 deliveries report two metrics, for example `qualified_demo_no_show_rate` and `target_company_share_of_booked_demos`. Only the one named in the request is the limit.
- 59 deliveries have no secondary report at all. Their status is `unavailable` and `meets_limit` is `null`.
- **Snapshots can flip pass and fail.** `delivery_961`'s target-company share was 101/120 = 84.2% on 2026-01-11, then revised to 93/120 = 77.5% on 2026-01-14. With `as_of` 2026-01-15, the latest value fails case_209's 80% floor but passes case_389's 75% floor.
- `window_days`: only one report was published before its window ended, and that one is pending. In practice, the window length belongs in the evidence note; the samples write "1 of 19 over 3 days".
- Metric names differ between request sets. Scored requests use `failed_guide_delivery_rate`, while sample case_06 uses `guide_delivery_failure_rate`. Both exist in this table, so match the exact name.

### ad_limits

One row is an operations update on how much more one ad may spend in one scope. The same pair can have several updates.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `limit_id` | text | 0 | Key. Cite it. |
| `scope_id` | text | 0 | The scope (324 scopes have limits). |
| `ad_id` | text | 0 | The ad. The limit applies only to this ad in this scope. |
| `max_spend_usd` ⚠ | real | 0 | Usually the additional dollars this ad may spend in this scope, from 0 to 160 (0 means nothing more). In fixed-booking cases it is instead the price of one indivisible block; `reason` says which. |
| `remaining_capacity` ⚠ | int | 774 NULL | Units left to fulfil, such as stock or worker slots. Set on only 18 rows: 17 are 0 (all with `max_spend_usd` 0) and one is 12. The unit is not stated. |
| `effective_on` ⚠ | text | 0 | When the limit takes effect. |
| `reported_on` | text | 0 | When it was announced. Never later than `effective_on`. |
| `reason` ⚠ | text | 0 | Why the limit exists. It can block one specific ad. |

Notes:

- **The binding cap** for an ad in a scope is the lower of the scope's `max_spend_usd` (if set) and the limit in force. All 59 sample allocations stay within it. Where both exist, the sample spends exactly the lower one (case_01: scope cap $70, ad limit $55, allocation $55).
- **Histories:** 194 scope-and-ad pairs have 2 or 3 rows, usually "provisional allocation", then "updated operations approval", then "next release". Use the latest row with `reported_on ≤ as_of` and `effective_on ≤ as_of`.
- **Future-dated limits (inferred; no sample covers them):** 68 rows are announced by `as_of` but take effect after `decision_deadline`. In case_62, the limit in force is $0 (`ad-limit_138`, effective 2026-10-06). A $125 "next release" (`ad-limit_139`) takes effect on 2026-10-11, the day after the 2026-10-10 deadline. Taking the newest row would wrongly fund the ad. Treat such a row as something that would change the plan later, not as money available now.
- **`reason` can hold the numbers a question's formula needs.** In case_59, the $9.20 contribution per order exists only in `ad-limit_737`'s reason ("Signed account finance terms for this full $135 booking…"). Beside it, `ad-limit_738` offers $11.45 but says "Not approved for the current booking" and is reported after `as_of`. In case_63, `ad-limit_707` is a "Signed indivisible booking… $131 total… No partial placement", which supersedes an earlier provisional quote of $137.
- `reason` examples: "The available stock supports only $30 of additional spend for this version in the scope.", "The creative names the other market's parlour." (a creative that doesn't match the market, with a $0 cap), and "Use the silent graphic cut. … A live performer opening is outside this booking." (`ad-limit_674`: the $135 applies only if that cut runs, so a creative detail decides whether the money can be spent).

### ab_tests

One row is one delivery assigned to one arm of a completed comparison. This table holds no results: they come from the outcome and secondary reports of each arm's deliveries.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `comparison_id` | text | 0 | The test (98 tests). Cite it. |
| `arm_id` ⚠ | text | 0 | `arm_01` or `arm_02`. Every test has exactly 2 arms. |
| `delivery_id` | text | 0 | A delivery in this arm. Each delivery is in at most one test. |
| `assignment_method` ⚠ | text | 0 | Prose describing how this arm's audience was chosen. |
| `changed_element` ⚠ | text | 0 | Prose describing what differs between the arms, quoting the copy and CTA. |
| `held_fixed` ⚠ | text | 0 | Prose describing what stayed the same, such as audience, placement, offer and spend. |
| `reported_on` | text | 0 | When the test design was published. |

Notes:

- `arm_01` is usually the control ("Arm A drew its control group…"), but read `changed_element` to confirm which arm has the change.
- `assignment_method` decides whether a result can be trusted and whether an arm's deliveries can be pooled. 14 arms have 2 deliveries:
  - In `ab-test_412`, an independent roster check found disjoint subjects across the arms, so pooling looks safe.
  - In `ab-test_219`, audience expansion refilled the treatment from the general Seattle pool, and "the late delivery never used the first-install assignment roster". Don't pool that delivery.
  - 174 of the 210 rows mention random assignment. Read the other 36 closely.
- Credit one specific element (such as the opening scene) only when `changed_element` names a single change and `held_fixed` covers audience, placement and offer. Otherwise the test compares the whole ads.

### video_segment_metrics

One row is viewing counts for one time window of one video delivery. Use it to choose what to test; use qualifying outcomes to decide what to fund.

| Column | Type | Empty | Meaning |
|---|---|---|---|
| `segment_report_id` | text | 0 | Key. Cite it. |
| `delivery_id` | text | 0 | A video delivery (270 deliveries, all `.mp4` ads). |
| `segment_start_ms` ⚠ | int | 0 | Window start, in milliseconds from the start of the original linked video. |
| `segment_end_ms` ⚠ | int | 0 | Window end, on the same clock. |
| `playbacks_at_start` | int | 0 | Viewers still watching when the window starts. |
| `playbacks_at_end` | int | 0 | Viewers still watching when the window ends. Never higher than at the start. |
| `cta_clicks` | int | 0 | Button clicks during the window. |
| `reported_on` | text | 0 | Publication date. |

Notes:

- Timestamps use the original video's clock even when a shorter cut played, so they line up with the file in `media/`. Convert them to mm:ss for citations; the field guide writes "00:03–00:04".
- Windows are uneven (0–3,000 ms, 3,000–4,000 ms, 4,000–7,800 ms…), never overlap, and number 2 to 4 per delivery. Drop-off within a window = 1 − `playbacks_at_end` ÷ `playbacks_at_start`.
