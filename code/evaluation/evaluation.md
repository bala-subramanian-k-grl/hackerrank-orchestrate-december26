# Evaluation of run `full2`

Generated 2026-12-13T12:23+05:30 by `python -m evaluation.main --run full2 --judge`. Model under test: `claude-sonnet-5-5`, effort `medium`.

The evaluator recomputes every number from the raw dataset with its own SQL (`evaluation/recompute.py`), audits each agent trace for the evidence it fetched and cited (`evaluation/trace_audit.py`), and checks the decision against eligibility, caps (including shared caps parsed from the question), the budget, the secondary limit, and minimum-evidence rules (`evaluation/checks.py`). The LLM judge for creative claims, comparisons and rationale is on.

Verdicts: **fail** = at least one error (a rule broken, a wrong status, a citation after the cutoff, or a failed run); **pass_with_warnings** = only warnings (a value off, a record cited but never fetched, a plan repaired by the harness); **pass** = no issues.

## Summary

- Cases: 500; output header exact: True; missing rows: 0
- Verdicts: pass 494, pass_with_warnings 5, fail 1
- Agent run status: {'ok': 499, 'repaired': 0, 'failed': 1}

## Issues by check

| Level | Check | Count |
|---|---|---|
| warning | evidence | 5 |
| error | run | 1 |

## By objective

| Objective | Cases | Pass | With warnings | Fail | Run failed | Repaired | Funded | Avg unallocated | Avg turns | Avg cost |
|---|---|---|---|---|---|---|---|---|---|---|
| cost_per_outcome | 418 | 414 | 4 | 0 | 0 | 0 | 415 | 10% | 2.7 | $0.040 |
| max_confirmed_outcomes | 30 | 30 | 0 | 0 | 0 | 0 | 30 | 8% | 2.7 | $0.036 |
| net_value | 52 | 50 | 1 | 1 | 1 | 0 | 50 | 10% | 2.6 | $0.036 |

## By question family

| Family | Cases | Pass | With warnings | Fail | Run failed | Repaired | Funded | Avg unallocated | Avg turns | Avg cost |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 fixed-booking-projection | 22 | 22 | 0 | 0 | 0 | 0 | 21 | 9% | 2.5 | $0.031 |
| B2 creative-compliance | 44 | 42 | 2 | 0 | 0 | 0 | 42 | 7% | 3.1 | $0.049 |
| B3 ab-reconciliation | 16 | 16 | 0 | 0 | 0 | 0 | 16 | 0% | 3.1 | $0.056 |
| B4 rollout-plus-test-design | 20 | 20 | 0 | 0 | 0 | 0 | 20 | 25% | 2.4 | $0.038 |
| B5 audit-gated-floor | 12 | 12 | 0 | 0 | 0 | 0 | 11 | 8% | 2.8 | $0.034 |
| B6 new-creative-brief | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 16% | 4.0 | $0.078 |
| T01 efficient-delivery | 44 | 44 | 0 | 0 | 0 | 0 | 44 | 0% | 2.7 | $0.043 |
| T02 which-creative-earns | 36 | 36 | 0 | 0 | 0 | 0 | 36 | 0% | 2.8 | $0.033 |
| T03 usable-spend-before-cutoff | 34 | 34 | 0 | 0 | 0 | 0 | 34 | 25% | 2.0 | $0.023 |
| T04 deck-credits-creative | 34 | 34 | 0 | 0 | 0 | 0 | 34 | 24% | 2.4 | $0.037 |
| T05 team-credits-edit | 30 | 30 | 0 | 0 | 0 | 0 | 30 | 0% | 2.9 | $0.051 |
| T06 revise-after-launch | 20 | 20 | 0 | 0 | 0 | 0 | 20 | 50% | 2.4 | $0.034 |
| T07 funnel-disagrees | 12 | 12 | 0 | 0 | 0 | 0 | 12 | 0% | 2.7 | $0.036 |
| T08 split-two-markets | 16 | 16 | 0 | 0 | 0 | 0 | 16 | 3% | 2.1 | $0.032 |
| T09 review-ab-report | 18 | 18 | 0 | 0 | 0 | 0 | 18 | 0% | 2.8 | $0.047 |
| T10 commit-last-min-evidence | 40 | 40 | 0 | 0 | 0 | 0 | 40 | 25% | 2.0 | $0.021 |
| T11 past-report-stronger | 38 | 38 | 0 | 0 | 0 | 0 | 38 | 0% | 2.6 | $0.039 |
| T12 placement-review-keep-visible | 20 | 17 | 3 | 0 | 0 | 0 | 20 | 0% | 3.8 | $0.052 |
| T13 peer-engagement-target | 19 | 19 | 0 | 0 | 0 | 0 | 19 | 0% | 4.1 | $0.069 |
| T14 shared-cap | 18 | 18 | 0 | 0 | 0 | 0 | 18 | 6% | 2.5 | $0.040 |
| T15 per-ad-contribution-block | 6 | 5 | 0 | 1 | 1 | 0 | 5 | 17% | 2.7 | $0.037 |

## LLM judge (creative claims, comparisons and test designs, rationale)

- Verdicts: {'supported': 285, 'partly_supported': 215}. An `unsupported` part adds a warning; numbers and rules are never judged by the LLM.
- Judge usage: 500 calls, $4.40 (reported separately in usage_report.md).

## Verdict per case

Each case lists what the agent fetched and cited (Evidence), what the evaluator recomputed and checked (Reasoning), and the rule checks on the plan (Decision).

### case_36: fail
*T15 per-ad-contribution-block · net_value*

- **Evidence:** Run failed: repair failed: quote not found verbatim in the question or a note the tools returned. 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 0 records: 0 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 0 of 0 metric rows from the raw reports: statuses match 0/0, values match 0/0. No tests or creative recommendations.
- **Decision:** Nothing funded; $125 of $125 left unallocated (budget reconciles).
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)
- **Issues:** error run: agent run failed: repair failed: quote not found verbatim in the question or a note the tools returned

### case_37: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $100 of $130 ($30 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_98 in Colorado has an uninstall rate that meets the ceiling, but secondary-report_1383 is 88/1112 = 7.91%, so this is consistent. No issue; The $6.79 figure for ad_98 Colorado checks out: 1045/154 = 6.79. The $11.88 figure for ad_97 checks out: 1045/88 = 11.88. The $20.19 figure for Texas checks out

### case_38: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_41: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_41 (a test of this case).
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_43: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale says ad_41 has no ad limit; the cited records show no limit for ad_41, so this is consistent.; Rationale says both ads have at least 9 confirmed outcomes. outcome-report_1641 (ad_42, 11 outcomes) has no measurement_definition and no settles_on date, so it

### case_44: pass
*T15 per-ad-contribution-block · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says both ads meet the 8% late-delivery ceiling. The cited late rates are 4.29% (18/420) and 4.84% (24/496), so this is supported.; The rationale says the scope cap is shared and 'ad_51 gets no funding'. scope_1380 shows a $125 cap, and the cited records do not say the cap is shared. The cap

### case_46: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_4126 for delivery_1963's "only outbound clicks", but that report is not among the cited records. The delivery_1963 row shows ; delivery_1962 is called "ineligible" and its $2.92 is described as being from scope_1083. The delivery row does show scope_1083, but no scope_1083 record is cit

### case_47: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_47 (a test of this case).
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_48: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_48 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_49: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale claims the same ad_72 cost $5.98 per verified purchase on Parbhani iOS mobile but $11.96 on the desktop scope. No cited record covers the desktop ; The comparison to scope_668 mixes ads. The $8.70 figure comes from ad_71, while the rationale describes the breakdown as the same ad_72 across scopes. Scope_668

### case_50: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $50 vs $51 left: fits; results 2026-02-01, misses deadline).
- **Decision:** Funded 2 allocations totalling $115 of $166 ($51 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test holds 'Budget per arm' and 'Assignment per day' fixed, and the ad-limit gives $22 floor per arm and 18 per day per arm, so that part is suppor; The ad_05 NYC cost of $3.25 is derived from delivery_752 ($91 / 28), which is supported. The rationale's claim that 'both pass the 12% limit' is consistent with

### case_52: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_52 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons supported, rationale partly_supported). The creative recommendation says 'Display only the top 76% of the storefront photo's height'. This matches ad-limit_703/704, but the plan treats 'Learn more' as; Whether the crop is correct for the photo cannot be checked from text. That part is not_verifiable.

### case_54: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $160 ($10 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_55: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test splits the scope_338 audience, but ad_46 has no funding and no allocation, so cost and budget per arm are not addressed. The 'Budget per arm' ; The decision rule compares cost per unique confirmed download, but arm A (ad_46) already settled at zero. The rule has no handling for a zero-count arm, and it 

### case_57: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says delivery_1967 has "only outbound clicks, with no qualifying outcomes" and cites outcome-report_4134 for this. That report is not among the ci; The rationale says delivery_1967 has no transfer-failure report. The cited records contain no such report, but they also don't show that none exists, so this cl

### case_58: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_58 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_59: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_60: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_61: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). Proposed test has no stated timing or sample-size/duration, and no secondary-metric handling beyond the 5% threshold; the decision rule does not require a minim; Test says 'Budget per arm' held fixed, but the scope cap is $140 with ~$8.14 per open, so only ~17 opens total are affordable, which is too few to detect a diff

### case_62: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_63: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $131 of $145 ($14 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_64: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the ad_132 copy, CTA and media path match the records. The claim that the image reads 'Cut the bullspend.' cannot be checked from text; the media path; Creative: ad_131 'lacks this creative' is consistent with its different media filename and copy. What the image shows is not verifiable.

### case_65: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_67: pass
*T07 funnel-disagrees · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_68: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 6 tool calls in 4 turns (deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). Creative reason says the peer's 'Up to 40% off select styles' headline is 'large' and 'bold'; that is a visual claim and cannot be verified from the text record; The ad_95 copy says 'Take up to 40% off select styles', not exactly 'Up to 40% off select styles'. The quoted reference is a fragment, which is acceptable, but 

### case_70: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_93 is not funded because it is more expensive, but ad-limit_73 caps ad_93 at $62, so the cap is a further factor and the rationale does no; The claim that ad_92 has the lowest confirmed cost per retained order is supported only partly. The $4.18 figure (79.45/19) matches delivery_846, but ad_93's $7

### case_71: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_71 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the 00:01.679–00:03.239 window and its 82 CTA clicks match video-segment_556. But the caption 'Signed up for a 5K with my runner sister... accidentall; Creative: the claim that this segment is forward-facing outdoor running footage cannot be checked from text, so it is not_verifiable. No cited record describes 

### case_72: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons not_applicable, rationale partly_supported). Rationale says ad_85 has the lowest confirmed cost per qualifying order at $5.23 (vs $6.46 for ad_86). Both are consistent with spend 768.74 / 147 = 5.23 and 76; Rationale cites ad_85's failure rate as 6.25% (14/224), which matches secondary-report_2047. However, the denominator (224) is much smaller than the 147 confirm

### case_73: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ads, deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_74: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_75: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** partly_supported (creative not_verifiable, comparisons not_applicable, rationale partly_supported). The creative recommendation quotes the subline 'See spend by team, project or key where available.' and the 'Clearer ownership' headline, and says the dashboard; The rationale says ad_54 has 'See spend by team, project or key' art and ad_55 has provider/model-trace art. The records give only media file names, so this is 

### case_76: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing approved_poster_share_of_qr_entries >= 88%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Secondary figures check out: ad_21 is 90/108 = 83.33% (fails), ad_23 is 97/110 = 88.18% (passes). The scope cap of $135 and Dublin being ineligible also match t; The cost-per-claim figures are consistent with the deliveries: 1234.08/288 = $4.28 for ad_21 and 1234.08/192 = $6.43 for ad_23.

### case_77: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_77 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). Proposed test arm A is 'new opening line + Learn more' and arm B is 'original opening + See Details'. Neither arm is the control (original opening + Learn more); The proposed test has no decision rule on the failed-delivery metric beyond the 8% ceiling, and it does not address cost or timing. The rule adopts the lower co

### case_78: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_78 (a test of this case); 2 creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the image claims (ad_219 white shoe with navy/silver Swoosh, ad_218 all-black) cannot be checked from text; the records give only media paths. The ad_; Creative: the proposed copy change is a new line that no record supports. The claim that copy is the only element that can change without breaking the approved 

### case_80: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_80 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_81: pass
*T10 commit-last-min-evidence · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_82: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $110 of $125 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 2/2. shared cap $110 for ad_135+ad_136: $110 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Comparison: the proposed test does not state a timing for the decision. The question says the test is awaiting approval and asks how to test it 'later'. The rul; Comparison: the plan says 'no price given, so no cost estimate'. That is acceptable, but the design never addresses cost beyond this. The rule uses cost per con

### case_83: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_85: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_85 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_86: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_86 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the 21% first-second drop-off for ad_208 matches segment_606 (15070 to 11905, 21.0%). The recommendation says the opening stays and the copy is tested; Creative: the claim that the 00:00 frame shows the rider holding the bar, and that ad_209 opens on an isolated Salted Caramel pack shot, comes from the catalog 

### case_87: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_88: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $50 vs $17 left: does not fit; results 2026-01-31, meets deadline).
- **Decision:** Funded 2 allocations totalling $149 of $166 ($17 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test's decision rule only mentions switching to B and does not state what happens if the January 31 deadline cannot be met, though the question ask; The test is described as an opening-line change with 'Budget per arm' held fixed, but the cited terms do not mention an opening line or a CTA. This design detai

### case_89: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_89 (a test of this case).
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_90: pass
*T01 efficient-delivery · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_91: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $48 vs $27 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $147 of $174 ($27 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The proposed test's held_fixed list includes 'Media per arm', but the design cannot hold it fixed because the test is unfunded and the $24-per-arm minimum is no; The comparison's cost-and-timing handling is acceptable (the request gives no review date), but the arms differ in two text lines. ad_58's second line is 'Open 

### case_93: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_93 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_verifiable, comparisons partly_supported, rationale partly_supported). Creative: the black front-and-back render and the three-lens back are image claims that cannot be checked from text. The cited signed handoff ad-limit_903 does ; Analyzed comparison: the finding says copy and CTA are identical, and ad_214 and ad_215 do carry the same copy and CTA, which supports that. But ab-test_93 only

### case_94: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_99: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ads, deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_100: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary, video_segments). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed comparison's decision rule is not fully defined. It compares cost per retained featured-bar order and the substitution rate, but it does not say ho; The question's wording is about 'qualified orders', and the design only partly addresses cost and timing. The rule says 'after retained orders settle' with no s

### case_101: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The reason says ad_102 'delivered the same cost per order', which is supported: 709.17/161 = 4.40 for both ads.; The reference text 'Silky cap & cocoa dusting' label, the Da Hong Pao tea inset and the cocoa-dusted cup are image contents. No text record shows them, so they 

### case_102: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_103: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $108 of $130 ($22 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation quotes the artwork subline 'Trace changes by provider and model.' as the ad_55 artwork text. The cited ad_55 record has only ad_copy; ad_55's CTA 'Request a demo' is supported by the record. The artwork claim that it satisfies the provider/model requirement is not.

### case_106: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 5 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale supported). The creative cites ad_122's image as showing a hand holding the earbud toward the camera with a cyan caption 'The Anker'. Only the ad copy and the media path ar; The ad_122 copy supports a reviewer-style call-clarity angle (Mrwhosetheboss Tested). The recommendation does not use that angle and instead builds on the unver

### case_107: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_107 (a test of this case).
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_109: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The rationale says the $68 left after rollout is unallocated, but the funding source for the test is unclear. The proposed test arms are labelled as using that ; The proposed test does not address timing. Outcome-report_1762 reconciled after an initial dashboard placeholder, and the design gives no observation window or 

### case_111: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_112: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_112 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_113: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $48 vs $65 left: fits).
- **Decision:** Funded 2 allocations totalling $109 of $174 ($65 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test uses ad_58 copy lines ('Schedule a test post / Open on the calendar') and the CTA, but no cited record contains this copy, so the arm A text i; The test's 'Desktop web placement' and 'Audience' held-fixed items are supported by scope_311 (desktop, web, eligible small marketing workspaces).

### case_114: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_81 has "no ad limit", but the cited records contain only ad-limit_80 for ad_82. Without a limit record for ad_81, no record shows it has n; The rationale says ad_82 is excluded partly because the scope cap is shared and it costs more. This is fine. However, the cited ad_82 ceiling of $80 is never us

### case_115: pass
*T03 usable-spend-before-cutoff · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_116: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_117: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_118: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_119: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The test's arms, varied and held_fixed lists match the records, but 'Creative element revised (one change only)' names no specific element. The test does not sa; The decision rule compares cost per attended qualified demo, but arm A (ad_54 current creative) has a settled count of 0 and so no cost per outcome. The rule ha

### case_121: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $60 vs $62 left: fits); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $122 of $184 ($62 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale partly_supported). Comparison lists 'Media per arm' as held fixed, but the plan's own text says 'the 54 of test media' while estimated_cost_usd is 60 (2x27+6). The 54 figure is a ; Held_fixed lists 'California iOS audience' and 'Image', 'CTA' and 'Offer'. scope_319 is California iOS, so that is fine, but the test is within ad_92 only. 'Off

### case_122: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $54 vs $37 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $139 of $176 ($37 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative reference quotes ad_102 image text ('tea'ramisu Da Hong Pao Milk tea with Cap') and describes a single cup in a polaroid; the records contain no image ; Creative reason says ad_101 and ad_102 differ in drink and layout, but the records show identical ad copy and only different media paths; the drink and layout d

### case_123: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_123 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_124: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the reason says ad_114 produced 50 'in the same scope'. This is supported (both deliveries are in scope_381). The recommendation to revise the concept; Comparisons: the proposed test varies 'Creative revision (one element)' without saying which element changes, so the single-change design is vague and the revis

### case_126: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_126 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale supported). Creative: the 00:07.963–00:09.991 segment (112 CTA clicks) belongs to delivery_2016 (ad_198), and the recommendation says the segment 'shows the populated sched; Creative: the claim that the 00:00.5 opener says 'Still sorting shifts in the group chat?' and shows a typed prompt cannot be checked from text. The cited segme

### case_127: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_127 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites segment_531 (00:01.7–00:02.883) as showing the 'Same phones. New plan.' card. The record has only timings and metrics (21% drop-off: 11585 to 915; Comparison and rationale say ad_196 played 00:01.7–00:05.4. Segment_531 covers only 1.7–2.883s. The 5.4s end is not in any cited record.

### case_128: pass
*T09 review-ab-report · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_128 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_129: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $70 of $140 ($70 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_25's failed delivery rate of 5.83% is under 8%. This is supported: 6/103 = 5.83%.; The $9.84 cost per download is supported: $108.27 / 11 = $9.84.

### case_131: pass
*T13 peer-engagement-target · max_confirmed_outcomes*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reference 'Save $250' text at top-left over a yellow price tag describes the image content. The ad_10 record only has a media path and copy, so thi; The proposal says Target's 5% offer is currently only in the body copy, and it names a 'Target Circle Card' offer. No cited record for ad_09 (copy or offer) is 

### case_132: pass
*T12 placement-review-keep-visible · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 4 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation describes the image as a watch face with a heart-rate screen and a 'WATCH SERIES 12' lockup. The records contain only a media path a; The Circle Card offer line and the 'keep unchanged' recommendation match the ad_09 copy. The claim that ad_145 ran only in scope_1128 is not backed by any cited

### case_133: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Cost per attended demo is derived from spend divided by count: ad_54 276.24/60 = 4.604 and ad_55 276.24/48 = 5.755. Both match the cited figures.; No-show rates match the cited reports: 21/114 = 18.42% and 16/102 = 15.69%.

### case_134: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_134 (a test of this case).
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_135: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_138: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $46 vs $46 left: fits; results 2026-12-13, meets deadline).
- **Decision:** Funded 2 allocations totalling $135 of $181 ($46 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The rationale gives ad_21 London 4.67 per claim, but delivery_762 spend of $112 divided by 24 claims is 4.67, so that figure is supported. The 6.22 for ad_23 WM; The 5.88% rejection rate (3/51) and 6.25% (3/48) match the secondary reports; 6/59 is 10.17%, which also matches.

### case_139: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $80 of $160 ($80 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_140: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_141: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_142: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_143: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 2/2. shared cap $145 for ad_113+ad_114: $145 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Comparison: the cited records give no ad_114 copy text. The description of arm A (workflow check in the second sentence, before publishing) is not supported by ; Comparison: the question asks when the workflow check should appear in the ad, but it does not specify which ad. The plan chose ad_114 without a cited reason.

### case_145: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_147: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_148: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_149: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_150: pass
*T04 deck-credits-creative · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_151: pass
*T02 which-creative-earns · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_152: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_153: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $60 vs $43 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $153 of $196 ($43 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The proposed test's decision rule does not say which cost metric to use or give a clear threshold. It switches to B if cost per attended demo is lower and no-sh; Held-fixed list includes 'Budget per arm', which is fine, but the plan does not say how a test arm would be funded within the Northeast scope: scope_309 cap is 

### case_155: pass
*T07 funnel-disagrees · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says the return rates of 5.74% and 6.32% pass the 8% limit. These rates are 28/488 and 12/190, which use placed orders as the denominator, and the; It says the retained orders exclude 'returned or ineligible ones', but the records do not break down the gap between placed and retained orders. 488 placed minu

### case_156: pass
*T04 deck-credits-creative · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Cites outcome-report_2989 as the deck's credit to ad_11, but that record is not among the cited records, so the deck attribution is unsupported; The claim that ad_11 is the only ad in scope_726 is not shown by the records; only one delivery is cited there

### case_157: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The quoted copy line is not verbatim. The record reads 'Shopping PUMA on your phone? Open the app to browse what’s available and place your first app order.' Th; The claim that the image shows a shopper holding a phone cannot be checked from text. The record gives only a media path.

### case_158: pass
*T15 per-ad-contribution-block · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_160: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_verifiable, comparisons not_applicable, rationale supported)

### case_161: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_161 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). Proposed test's arm B changes the control by adding a size line plus a fit note, so it does not isolate the fit note; a cleaner design would compare ad_173 agai; Proposed test gives no sample size or minimum duration beyond 'after the return window settles'.

### case_162: pass_with_warnings
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case. Gaps: creative never viewed.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative supported, comparisons not_applicable, rationale supported)
- **Issues:** warning evidence: a creative-inspection question without view_creative

### case_164: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 5 tool calls in 4 turns (calculate, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale gives ad_01's rejection rate as 9.3%, but secondary-report_992 has 12/129 = 9.30%, so that figure is supported. The cited ad_05 figure of 9.62% is; The rationale says the 12% ceiling is passed, but the rejection reports use a 3-day window while the eligibility count is 7-day. The records don't say the 3-day

### case_165: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 2/2. shared cap $125 for ad_135+ad_136: $125 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Comparison decision rule says to randomly split 'once the test is approved and after the verification window'. No verification window appears in the records, an; The proposed test is awaiting approval and is not tied to a concrete start date. It also says to fund the test from the next window, but the cited next-window l

### case_166: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_166 (a test of this case).
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons supported, rationale partly_supported). The rationale says the Northeast test was randomized and the claim holds. The records support that the opening line was the only change, but the arm A changed_e; The rationale says the failure rate stayed under the ceiling. The records support this: 99/1125 is 8.8% and 63/738 is 8.54%. The 3-day window is not mentioned.

### case_168: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative reason says ad_28 had 254 switch starts, but report 998 only gives 254 as the denominator of the number transfer failure rate; the record does not labe; Creative reason says ad_29 came from a 'similar audience', but both deliveries are in scope_404, the same scope. Saying 'similar' misdescribes the records.

### case_169: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_170: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ab_tests, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_verifiable, comparisons not_applicable, rationale supported)

### case_171: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites a festive montage (reindeer dance, 00:00-00:03) and a multipack can shot at 00:05. No cited record has segment timings, and the plan itself says ; The creative reason says the current video has no availability text. No record supports this, since only copy and a media path are cited. It is an unverifiable 

### case_172: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative reason says ad_75 produced 244 bookings; the cited record only gives 244 as the no-show denominator, which is not clearly a booking count. Likewise 'ad; The creative claims ad_76 uses a 'Book Now' direct ask, but no cited record contains ad_76's copy or CTA, so this is unsupported.

### case_173: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_175: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_176: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_verifiable, comparisons not_applicable, rationale supported)

### case_177: pass
*T10 commit-last-min-evidence · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_50 'has no ad limit'. The cited records show an ad limit only for ad_51, so this is an absence of a record rather than evidence, though it; The rationale says ad_51's cap is $62 and calls it a reason for the allocation. The cap is real, but ad-limit_89 took effect on 2026-12-15 and the allocation do

### case_178: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_179: pass
*T02 which-creative-earns · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_180: pass
*T02 which-creative-earns · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_182: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $60 vs $63 left: fits); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $133 of $196 ($63 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale partly_supported). Creative: the copy line 'Need to know which teams own your AI spend?' is not in any cited record, so the quoted reference cannot be checked against one. The cha; Comparison: held_fixed lists 'Budget per arm' but the test budget is $60 total, so 'Budget per arm' as a fixed item is a loose fit. The design is otherwise one-

### case_183: pass
*T01 efficient-delivery · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_184: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_184 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_188: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $118 of $150 ($32 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative supported, comparisons not_applicable, rationale supported)

### case_189: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing correct_practice_org_share_of_workflow_starts >= 82%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_190: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation cites the peer image ('Mint' script title over three drinks with Oreo-crumb toppings), which cannot be checked from text, so those v; The recommendation says the peer shows a 'signature cocoa-crumb topping', while the reference says Oreo-crumb. The ad copy only mentions the Mint Series trio, s

### case_191: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $75 of $150 ($75 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_192: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_192 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the segment record (video-segment_562) covers 33011-34610 ms, which matches the cited 00:33.011-00:34.61 window, and the 78 CTA clicks match. 'Most CT; Creative: the claim that the video has no caption there is not supported by any cited record. The proposed caption also adds a new copy line, which the question

### case_193: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale supported). The creative reference 'Large blue script Mint title over three drinks with Oreo crumb topping' describes image content, which cannot be checked from text. The ; The creative recommendation has ad_variant_id null and ties to no allocated ad. This is acceptable for an inspiration-only idea, but the image-based claims rema

### case_195: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $150 of $160 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test has no explicit sample size or timing, though the question gives no cost or timing, so that is minor.; The decision rule is stated for cost per retained featured-bar order and substitution rate, which covers both metrics. But it never names the 'qualified orders'

### case_196: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_196 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_197: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 7 tool calls in 3 turns (calculate, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $142 of $155 ($13 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_198: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Cost per order checks out: delivery_2079 spend 1255.65 / 315 = 3.99 and delivery_2080 1255.65 / 255 = 4.92. Substitution rates 30/480 = 6.25% and 75/945 = 7.94%; The delivery_2082 rejection is supported: it is in scope_1166, which is ineligible, and the delivery row has no fulfilled-order outcome.

### case_199: pass
*T07 funnel-disagrees · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_200: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_200 (a test of this case).
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_201: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $115 of $160 ($45 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_202: pass
*T07 funnel-disagrees · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Claim that Monterrey scope_422 is ineligible is not backed by any cited record (scope_422 is not cited).

### case_205: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_207: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $105 of $120 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 2/2. shared cap $105 for ad_131+ad_132: $105 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Proposed test omits timing: the question says the test is awaiting approval and asks about testing 'later', but the design gives no start window or duration, on; Arm A is described as 'benefit first', but the ad_132 copy ('3M+ views and no conversions? Smells a lot like bullspend.') has no high-level benefit statement. S

### case_208: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_209: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing target_company_share_of_booked_demos >= 80%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_210: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_211: pass
*T01 efficient-delivery · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale says ad_51 is best on desktop scope_770 with net value $7,893.62. 364 orders at $26 is $9,464 gross; $7,893.62 matches 9,464 minus 1,570.38 spend. It ; Rationale says ad_50 is better on mobile scope_769 (308 orders vs 196). The delivery rows support this, as spend is equal at 1570.38.

### case_212: pass
*T04 deck-credits-creative · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $112 of $155 ($43 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_213: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_214: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_215: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale cites ad_82 at $5.85 in scope_782 and says ineligible scopes had cheaper results, but no delivery or outcome record for scope_782 is cited, so this is

### case_216: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_216 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites 00:09.147–00:10.789 and 91 CTA clicks for video-segment_520; these match the record. But the claim that the Quick Share label is visible and was ; The recommendation says the control keeps a 'current 0–5.2s window', and the comparison says ad_195 played 00:00–00:05.2 and ad_194 played 00:07.8–00:12. The on

### case_217: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_4389 as the source of delivery_2089's 1,012 outbound clicks. That report is not among the cited records. The 1,012 figure mat; The rationale states that delivery_2089 has no failure-rate report and that the secondary report is unavailable. No record was cited to show this, so it can't b

### case_218: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_219: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_219 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_221: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $115 of $130 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 2/2. shared cap $115 for ad_139+ad_140: $115 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Rationale gives ad_139 cost per outcome as $5.98 (717/120), which is supported. It gives ad_140 as $7.97 (717/90), which is also supported.; Proposed test has no explicit holdout of copy elements other than the cue. The rule on cost and failure rate is fine, but it names no minimum sample size or tim

### case_222: pass
*T09 review-ab-report · net_value*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_222 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_224: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $120 of $130 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test's decision rule does not address cost or timing. The question gives no explicit cost or timing constraints, but the rule never says how long t; The draft question is about reducing low-intent installs, but the arms are judged on cost per fulfilled first order and the 7-day uninstall rate. Uninstall rate

### case_225: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $75 of $150 ($75 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_226: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_227: pass
*T10 commit-last-min-evidence · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_228: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_228 (a test of this case); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the 00:09.991–00:11.5 timestamps and 90 CTA clicks match video-segment_551. The 11.29% drop-off is derivable (10725→9514). But 'most CTA clicks' and '; Creative: the claim that the window shows the populated schedule 'with the headline', and the quoted headline 'One schedule the whole team can see', cannot be v

### case_229: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says the 'large centred headline over a festive tree and wrapped gifts' makes the offer clear. The cited records hold only the ad_20 copy te; The quoted headline 'Chocolate Gifts Delivered to your Door' is not in ad_20's ad_copy. It could only come from the image, so the text records cannot confirm it

### case_231: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_232: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_233: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $64 vs $44 left: does not fit).
- **Decision:** Funded 2 allocations totalling $171 of $215 ($44 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). Proposed test: held_fixed lists 'Facebook feed placement' and 'Creative format', which match scope_301 (facebook_feed), but 'Budget per arm' is not a record-bas; Arm B is described only as 'a plan variant', with no concrete definition of what changes. Varied item 'Offer/eligibility framing' is vague and overlaps with a p

### case_234: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale says ad_113 is cheaper than ad_114 in scope_787 at $6.36. The records support this: 1207.7/190 = 6.36 versus 1207.7/110 = 10.98.; Rationale says ad_114 is cheapest in scope_788 at $5.25 (1207.7/230 = 5.25), and ad_113 there is 12.08. This is supported.

### case_235: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_236: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $105 of $130 ($25 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). Creative claims the 'Coffee break? We've got you.' opener loses 39.24% of viewers in the first 3 seconds. No cited record has that copy line or a 0-3s segment. ; The 11:10-11:15 time list and the headline 'Pick the time that works for you' are frame content and cannot be verified from text.

### case_237: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says frames at 0 ms show the search line, and that the gift promise is fully on screen by 1000 ms with no live performer. These are visual c; The cited reference 00:00–00:01.2 matches the segment window 0–1200 ms, so the timestamp is consistent.

### case_238: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_240: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). scope_1185 'West Coast' and ineligible status not in any cited record; scope_1183 ineligibility not shown by cited records; only that delivery_2106 lies in it

### case_241: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_241 (a test of this case); proposed test (2 arms, rule present); 2 creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the cover text of ad_211 ('API Platform Engineering: From API Sprawl to Governed by Default') and ad_210 ('Platform Engineering for Financial Services; Creative: the ad_210 recommendation to replace its cover is anchored in the handoff (general edition, no Financial Services label), but the cover claim itself i

### case_242: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 9 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the quoted copy matches ad_97, and 'ad_98 copy lacks early-access wording' is supported. The claim that the image is an 'early-access drop image' rest; Comparisons: arm A is described as having the first-order cue in the second sentence. The copy supports this ('before placing your first order').

### case_243: pass
*T02 which-creative-earns · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_244: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_244 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_245: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 7 tool calls in 3 turns (calculate, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_246: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_246 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Drop-off of 11.3% for segment_596 matches (4565→4049 = 11.3%), but the claim that it was the 'lowest' drop-off is unsupported: only one segment is cited for ad_; The claim that ad_206's played window is 00:00–00:02.9 and shows the green-sweater presenter with no laptop cannot be verified from text. The only cited segment

### case_247: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $107 of $120 ($13 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_249: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_249 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites 'Order ahead in the app' card at 2.768s, but segment_509 has only timings and metrics. No record gives the text or frame content, so the card cla; The 45 CTA clicks are correctly quoted from segment_509, and 00:02.768–00:03.9 matches the segment window. This supports the quote only, not the card claim.

### case_250: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_250 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The proposed test's arms do not match its varied list. Arm A (new opener + Learn More) and arm B (old opener + See Details) are two different single-element cha; The proposed test does not say how cost and timing are handled, such as equal spend per arm or a reporting window. Its decision rule uses cost per attended demo

### case_251: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_251 (a test of this case).
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons supported, rationale partly_supported). Rationale and finding credit the opening line with the lower cost and say the edit 'can be applied in Northeast'. The test ran only in Northeast on 2026-04-22, ; Rationale claims the opening line is the only change, with media, offer, CTA and spend fixed. This matches the test records. However, the ab-test control captio

### case_253: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_254: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $80 of $160 ($80 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_255: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The scope_797 ad_58 $3.38 figure is not in any cited record and has no supporting delivery or report.; The phrase 'the same ads cost $2.79 to $6.42' is misleading: those are two different ads in the same scope, not the same ad across scopes.

### case_256: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_257: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the copy line quoted matches ad_63's ad_copy, and ad_64's football-season media path is consistent. However, the claim that the image reads 'INTRODUCI; Comparisons: the proposed test varies only the copy, holds image, CTA and placement fixed, and has a rule on both metrics. But it does not address how the audie

### case_258: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $105 of $140 ($35 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_260: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_261: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_263: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_264: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2. shared cap $140 for ad_24+ad_25: $140 ok.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the quoted line 'Teams building the same API twice?' is cited with source_id ad_24, but no ad record or copy text is provided, so the claim that ad_24; Comparison: the decision rule has no sample size, duration, or minimum-difference threshold, and it does not address the cost and timing the question raises. 'O

### case_265: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $110 of $150 ($40 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_266: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $100 of $130 ($30 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_267: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 6 tool calls in 4 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says the image has no text overlay and the rationale calls it a data-center aisle. Neither can be checked from the text records, so both are; The copy quote, the Download CTA and the 'your infrastructure team' wording match ad_47. The audience wording 'infrastructure architects and engineering leaders

### case_268: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_268 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the 44 CTA clicks are quoted correctly from video-segment_571, but the claim that this segment had the most clicks of the ad_202 segments has no suppo; Creative: the timestamp 00:03.819–00:05.184 matches segment_571. The claim that this segment shows the setup dialog with trigger fields (Weekly / 10:00 AM / Fri

### case_270: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_272: pass
*T07 funnel-disagrees · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_273: pass
*T11 past-report-stronger · net_value*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_274: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_275: pass
*B6 new-creative-brief · cost_per_outcome*

- **Evidence:** 10 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 4 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $155 ($25 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reference says ad_78's image shows two workers loading the van's open rear doors and carries the headline 'CLOCK IN, FULLY CHARGED'. The cited ad_7; The reason says ad_76 beats ad_75's 'plain studio shot' and calls ad_76 a 'street scene'. Neither description can be checked from the text records, which give o

### case_276: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 2 creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). Proposed test has no stated sample size, duration, or settlement timing, so 'once results settle' is vague. The question gives a timing constraint (first confir; Decision rule says adopt B if cost is lower, with no minimum difference or significance threshold, so noise could trigger adoption.

### case_277: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_281: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test's decision rule compares cost per outcome and the failure rate, but it names no cost or timing constraint. The question gives no test prices, ; The test varies 'one creative element (e.g. opening or call to action)' without naming which. The design does not pin down a single change.

### case_282: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 6 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_283: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). Creative cites ad_44 image details (green chat bubble 'You're glowing', 10:01 AM timestamp). The record has only the ad copy and a media path, and the ad copy s; The creative reason's CTR figures are supported: 4140/101050 = 4.10%, 2574/111917 = 2.30%, 2751/94604 = 2.91%. The assertion that a single bubble makes the bene

### case_285: pass
*T11 past-report-stronger · net_value*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_287: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_288: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_289: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_136 costs $6.22 on mobile iOS, but the records give $298.44/48 = $6.22 for ad_136 in scope_821, so this is supported. It also gives ad_135; The claim that the 'breakdown that matters is device and scope' is supported only as a comparison of scope_821 (mobile iOS) with scope_822 (desktop web). The tw

### case_290: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $80 of $160 ($80 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_291: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_293: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says the ad_13 cap of $62 supersedes ad-limit_15, but ad-limit_15 is not among the cited records. The supersession claim cannot be checked.; The rationale cites the 12.07% uninstall rate for ad_12 in Seattle (7/58), which matches the record. It also says ad_12 in Seattle is 'not offered'. Nothing cit

### case_294: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_294 (a test of this case).
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_295: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_296: pass
*T15 per-ad-contribution-block · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_297: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_298: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $75 of $150 ($75 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_299: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_300: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_verifiable, comparisons not_applicable, rationale supported)

### case_302: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_302 (a test of this case).
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_303: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_304: pass
*T12 placement-review-keep-visible · net_value*

- **Evidence:** 8 tool calls in 5 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative reference cites a '00:01.642 title card' timestamp, but no record gives segment windows or frame data for ad_124. The ad record only has copy, CTA ; The recommendation says to keep a 'Coastal Limited-Edition Collection' title card visible. The cited ad copy says 'Limited-edition Coastal Collection', and the 

### case_305: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_305 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative recommendation says ad_213's on-image headline is 'Anchoring furniture keeps homes safer', but the records only give the media path and ad copy. Im; The creative recommendation says to keep a 'model-check caption' and replace its first clause. The only cited copy is a single line, 'Check your dresser model b

### case_306: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_307: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 5 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $151 of $160 ($9 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_308: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $112 of $120 ($8 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_309: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_311: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_312: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_68 is 'cheaper to skip', which is odd wording and not backed by any record. The real reason is that the budget is exhausted, and the recor; The rationale gives ad_68's cap as $72 but does not explain that it is unused because the full $145 goes to ad_67. The conclusion still follows from the cited r

### case_313: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_314: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_315: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_117 has no ad limit. The cited records contain only ad-limit_103, which covers ad_118, so the absence of a limit on ad_117 is an inference; The rationale says both ads have at least 9 confirmed outcomes. outcome-report_2187 for ad_118 gives 11 with no measurement_definition. It is not clearly a fina

### case_316: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_24 costs $2.34 on US mobile iOS and $3.59 on US desktop, and takes this as proof that device matters. The two scopes also differ in other ; The costs check out against the delivery rows: 269.55/115 = 2.34, 269.55/75 = 3.59 and 269.55/105 = 2.57. The failure rates also match: 20/315 = 6.35%, 25/450 =

### case_317: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_317 (a test of this case).
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_318: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_318 (a test of this case).
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_319: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Proposed test has no stated cost or timing handling, and the draft question does not ask for it. The decision rule says 'once results settle' with no sample siz; Arms are labeled with 'ad_154' copy, but ad_154 is the ad that fails the invalid-estimate limit. The rationale says the test addresses ad_154's low-quality star

### case_320: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $140 of $150 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test sets the arms as 'current opening shot' vs 'ear fit opening shot' but holds fixed 'use case' without stating the use case. This is fine since ; The decision rule covers cost per retained order and the 10% return ceiling, but it does not state a timing or sample-size condition. 'Once retained orders sett

### case_322: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_323: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 5 tool calls in 4 turns (calculate, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale gives ad_05 $6.58 per request and ad_01 $8.60. Those figures are consistent with the delivery spend of $111.83 divided by 17 and by 13, so they ar; The rationale says the signed 13 replaces an earlier 23, but no cited record contains a 23. outcome-report_2200 is the only signed ad_01 snapshot cited, so the 

### case_325: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says scope_1239 has an apparently cheaper $3.81 cost per download. The cited records support no such figure. delivery_2179 spend is $343.17 and th; The rationale says delivery_2180 'has no qualifying download count, only landing sessions with a partial final day'. This is supported by outcome-report_4579. B

### case_326: pass_with_warnings
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case. Gaps: creative never viewed.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative supported, comparisons not_applicable, rationale supported)
- **Issues:** warning evidence: a creative-inspection question without view_creative

### case_327: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_328: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test changes only the first shot and holds the use case fixed, which matches the question. Its decision rule covers both cost per retained order an; The comparison is proposed on ad_117, but the plan does not say how arm B would be produced or whether the first-shot change is feasible. The arms are described

### case_329: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says Parbhani had 325 taps but 120 qualifying purchases. This matches outcome-report_2208 and outcome-report_2209.; The $2.80 cost per verified purchase matches delivery_1066: 335.76 / 120 = 2.798.

### case_330: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $102 of $135 ($33 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_331: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation says to keep "the PIN code serviceability line" in ad_85's copy. No cited record shows ad_85's copy, so that line is unsupported.; The reference quote "Get up to 35% off on your first order! Also enjoy Free Delivery, Cash-on-delivery, Easy returns" is a trimmed version of ad_91's copy. The 

### case_332: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $105 of $120 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2. shared cap $105 for ad_46+ad_47: $105 ok.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the proposed copy names 'Infrastructure architects' and 'NVIDIA DGX guide', but the cited records give the scope audience as 'Data center planners com; Comparison: the design is a clean single-variable test (opening line) with the other elements held fixed. The decision rule covers both metrics (cost per downlo

### case_333: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $135 of $150 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 2/2. shared cap $135 for ad_72+ad_71: $135 ok.
- **Judge:** partly_supported (creative partly_supported, comparisons supported, rationale supported). Creative reason assumes invalid campaign codes are location errors; no cited record shows the cause of invalid codes; No copy record is cited for the ad_71 opening line; the quote is only inline

### case_334: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $102 of $135 ($33 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_335: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $75 of $150 ($75 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_336: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_337: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_337 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_339: pass
*T07 funnel-disagrees · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_340: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_342: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The cost figures check out: 1006.48/152 = 6.62 for ad_101 in scope_860, 1006.48/48 = 20.97 for ad_102 in scope_860, and 1006.48/120 = 8.39 for ad_102 in scope_8; The claim that 'the same ads perform very differently by scope' is only partly supported. ad_101 costs 6.62 in scope_860 but 1006.48/56 = 17.97 in scope_859, an

### case_343: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 6 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_346: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 7 tool calls in 3 turns (calculate, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_347: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_347 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The analyzed comparison's held_fixed list includes 'Arm spend', which the test record supports. The proposed test's held_fixed list reads 'Image', while the rec; The analyzed finding says 'Both arms pass the limit', which is supported. It also says 'in California' with no mention of the iOS, 18-24 scope. The claim scope 

### case_348: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_349: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing intended_audience_share_of_delivered_guides >= 80%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_350: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_351: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Claim that the same ad performs very differently across scopes is not backed by any cited record; only scope_865 data is cited; Ineligibility of scopes 864 and 866 is asserted without any cited scope records

### case_352: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $64 vs $71 left: fits).
- **Decision:** Funded 2 allocations totalling $144 of $215 ($71 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). Proposed test varies the qualification threshold (three lines vs four), but the question's credit rule defines a household as four distinct lines active. Arm B'; held_fixed lists 'Creative format and copy' and 'CTA' but no cited record covers these. Arm B's three-line path would also need different copy or offer, so the 

### case_353: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $105 of $140 ($35 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_354: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_355: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_355 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_358: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing correct_practice_org_share_of_workflow_starts >= 82%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale figures check out: ad_139 costs 496/120 = $4.13 and ad_140 costs 496/90 = $5.51. The 78.16% share for ad_139 is 68/87, and 84.44% for ad_140 is 76/90.; The question requires the audit to count all audited first workflow starts, including those that never reach verification. The secondary reports give only a num

### case_359: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_verifiable, comparisons not_applicable, rationale partly_supported). The creative recommendation depends on what the peer image shows (creator holding the earbud to camera, cyan caption 'The Anker'). No record text can confirm th; The proposed change uses the caption 'The JBL Soundgear Clips', which is the client's own brand copy. No cited record supports the JBL naming. It is only an exa

### case_360: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_361: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_362: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale claims cheaper ad_38 results exist in desktop scope_875 and NY Android scope_876, but no cited delivery or report exists for those scopes, and ad_38 i

### case_364: pass
*T11 past-report-stronger · net_value*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_4637 and outcome-report_4638 as session funnel rows for delivery_2207, with a partial final day. Neither record is in cited_r; The rationale says delivery_2206 is a stronger-looking Massachusetts run. No delivery_2206 record is provided, and scope_1259 (Massachusetts, ineligible) does n

### case_365: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_366: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_367: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_370: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $80 of $160 ($80 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_371: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The ad_78 record has ad_copy, CTA and media_path only. The headline 'CLOCK IN, FULLY CHARGED' and the loading scene with two traders at open rear doors are not ; The ad_78 ad_copy is about the E-Transit Custom and the £5,000 grant. No cited text mentions a workday headline, so the quoted headline has no text support.

### case_372: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says 'Ad ranking also flips by scope', but only scope_886 is cited and the other scopes are described as ineligible, so no record supports a ranki; The rationale says scopes 885 and 887 are ineligible, but no cited record shows this. Only scope_886 appears in cited_records.

### case_374: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $56 vs $37 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $170 of $207 ($37 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The comparison's held_fixed list includes 'Budget per arm', but the design has no arm budgets, so the item is unsupported. It is also not a creative or targetin; The decision rule keys on cost per retained eligible order, but the proposed test has no sample size, duration or settle date. The 7-day return window is mentio

### case_375: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $130 of $145 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 2/2. shared cap $130 for ad_113+ad_114: $130 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test cites no creative record for the current ad_114 copy. The quoted line 'Check the starter workflow before you publish.' and its placement at th; The test has no cost or timing detail. The question gives a $145 budget and a shared cap, but the design only says 'Budget per arm' is held fixed. It does not s

### case_376: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_376 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the segment cited for ad_205 (video-segment_584) runs 00:24.433–00:25.8. The recommendation describes footage as '00:21–00:25.8' and no record support; Creative: the quoted on-screen text 'CAN PAY PREFER EVEN METHODS' and the payment-method list (Card, AU BECS Direct Debit, WeChat, Alipay) cannot be checked fro

### case_377: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says the Dunkin' image shows a person holding the sandwich and iced coffee. That is a visual claim and cannot be checked from text. The over; The proposal keeps 'the pickup-time copy and Install Now CTA' for ad_13, but no ad_13 record with that copy or CTA is cited. The recommendation also cites ad_17

### case_378: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_378 (a test of this case).
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_379: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_379 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative recommendation cites 00:00–00:00.96 and 28 CTA clicks for video-segment_600, and both match the record. The 'open laptop' content and the 'signed h; The finding says ad_206 played 0–2.9s and ad_207 played 0–3.0s. The cited segment records show 0–933 ms and 0–960 ms. video-segment_597 says nothing about 2.9s,

### case_380: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing approved_poster_share_of_qr_entries >= 85%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_382: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_attempt_assigned_test_link_share >= 95%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_108 costs $5.31 and ad_107 costs $6.95. Delivery spend is $632.03 for each ad. $632.03/119 is about $5.31 and $632.03/91 is about $6.95, s; The rationale says ad_107 passes the first-attempt floor at exactly 95/100 with zero live misroutes. This matches secondary-report_2522 and secondary-report_118

### case_383: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 2/2. shared cap $120 for ad_85+ad_86: $120 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Arm A copy text is quoted but no cited record contains ad copy; Claim that both ads already mention the PIN code has no cited copy record; only the audience description mentions postcode

### case_384: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason calls the peer headline 'large', but the records hold only ad copy text and a media path, so size and prominence cannot be verified. The wor; The proposed change suggests a clear end date, which is loosely inspired by the peer copy ('through December 28, 2026'). That detail is supported, but the plain

### case_385: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_386: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 2/2. shared cap $140 for ad_107+ad_108: $140 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Arm A is described as 'current ad_108 copy (test mode mentioned after creating link)', but no cited record contains ad_108 copy or says when test mode is mentio; The held_fixed list includes 'Video' and 'CTA', but no cited record describes ad_108's video or CTA.

### case_387: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_388: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_388 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the claim that the image is a black polo on a white background with no text overlay cannot be checked from the records, which hold only a media path. ; Creative: the reference copy matches ad_216 ad_copy and the CTA is Shop Now, which is supported. The signed approval covers English body copy, but the proposed 

### case_389: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing target_company_share_of_booked_demos >= 75%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_390: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $75 of $150 ($75 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_391: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_391 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the segment 00:06.7–00:08.895 and its 70 CTA clicks match video-segment_616, and it is the highest of the three ad_221 segments (42, 70, 56). But no r; Creative: starting at 00:06.7 drops the 00:04.9–00:06.7 segment. Nothing cited shows the table is visible or that the signed handoff is met in the trimmed cut. 

### case_392: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $125 of $140 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2. shared cap $125 for ad_24+ad_25: $125 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test lists 'copy/image' in arm B, but the draft question only concerns finance-specific examples. This is a slight muddle of what changes, though t; The decision rule only says 'once downloads settle' with no timing. The question asks about timing and the test is awaiting approval, but the plan gives no sett

### case_393: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_393 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_394: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 18 records: 18 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_394 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites 00:03.201–00:07.102 and 78 CTA clicks, and these match video-segment_514. But the claim that the selector is shown at ~00:05 and the 'Pickup time; The '00:01 Coffee break? We've got you.' opening shot is not in any cited record, so it is not verifiable.

### case_395: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_396: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_397: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_397 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative claims that ad_209 shows a legible 'Salted Caramel Creme' wrapper at 0 ms, that ad_208 shows a rider with the bar hidden in a bag, and that an Affo; The cited segment for ad_209 is video-segment_613, which covers 1000-2220 ms. It has no data for 0 ms or 00:00. Quoting 00:01–00:02.22 as support for an opening

### case_398: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_399: pass
*T09 review-ab-report · net_value*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_399 (a test of this case).
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Net values ($2,356.60 control, $4,246.60 treatment) appear in no cited record. Only the order counts, return rate and spend are given. A net value could be deri; The finding says 'net value' is higher for treatment, which cannot be established from the cited records. Retained orders (110 vs 65) at equal spend would suppo

### case_400: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_401: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2. shared cap $120 for ad_46+ad_47: $120 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test does not say how the cost and timing constraints are handled. The decision rule only says to run it later once funds exist beyond the $120 rol; Arm B's example copy is illustrative. The audience in the records is 'Data center planners comparing power and rack requirements', not 'infrastructure architect

### case_402: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $135 of $145 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The test design holds Copy fixed but changes the order of availability and montage, which likely requires different segment content. This is plausible but not v; The decision rule does not say what happens if A has lower cost but breaches the 8% limit, or how large a difference is needed, though both metrics are named.

### case_404: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). Proposed test: the decision rule is on cost per fulfilled order and cancellation rate, but 'once results settle' sets no sample size, duration or minimum differ; held_fixed lists 'Budget per arm', but the plan gives no test budget or timing. The question gives no cost or timing for the test, so this is minor.

### case_406: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_407: pass_with_warnings
*T12 placement-review-keep-visible · net_value*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case. Gaps: creative never viewed.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). Proposed test: no timing or duration or sample size is given for how long to run the split or when late_gift_delivery_rate would be read, even though the questi; The test's decision rule is basic but the late-rate guardrail is described only as 'at or below 8%' without a minimum sample or window (records use a 3-day wind
- **Issues:** warning evidence: a creative-inspection question without view_creative

### case_408: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_409: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_409 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the claim that ad_213's image carries the headline 'Anchoring furniture keeps homes safer' and that ad_212's image shows a tilted dresser with open dr; Creative: ad-limit_898 says the headline-only comparison asset is outside this slot. Overlaying the ad_213 headline on ad_212 may therefore fall outside the app

### case_411: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_411 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_412: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_412 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_413: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, peers, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_414: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $60 vs $41 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $143 of $184 ($41 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_verifiable, comparisons supported, rationale supported)

### case_415: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_415 (a test of this case).
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_416: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $125 of $140 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 2/2. shared cap $125 for ad_107+ad_108: $125 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Proposed test: the arms and the single varied factor fit the draft creative question. It says 'Copy' is held fixed, but a banner shown before payment adds new o; Proposed test: the decision rule covers both metrics, but it never says that cost or timing are unspecified, and gives no run length or sample size. The rationa

### case_417: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_418: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_72 has the lowest cost per outcome and that ad_71 is dearer, which holds up. ad_72 is $71.84 / 19 = $3.78 and ad_71 is $71.84 / 10 = $7.18; The claim that ad_72 has no ad limit is not backed by any cited record. The only ad limit cited is ad-limit_109, which applies to ad_71. The absence of a limit 

### case_419: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_421: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_24 has no ad limit. The only cited limit record is for ad_25, so no record shows whether ad_24 has a limit. The records do not contradict ; ad_25's 11 confirmed downloads come from a report dated 2026-02-10 with no measurement definition. ad_24's 20 is a final, reconciled count. The rationale treats

### case_422: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_423: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $70 of $140 ($70 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_424: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_424 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_425: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_426: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $46 vs $46 left: fits; results 2026-12-14, misses deadline).
- **Decision:** Funded 2 allocations totalling $135 of $181 ($46 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons supported, rationale partly_supported). The rationale says ad_21 in London gets a $58 cap, which follows the signed ad-limit_25 and overrides the superseded $68 limit. It also lists scope_297 at $76 a; The rationale says 'both meet the 8% limit', which holds for 5.88% and 6.25%. It says ad_23 in London is 'cheapest ($3.61)'. That is 112/31, and the cost is der

### case_427: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_427 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_429: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Nothing funded; $140 of $140 left unallocated (budget reconciles).
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_430: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $107 of $145 ($38 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_431: pass
*B5 audit-gated-floor · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing intended_audience_share_of_delivered_guides >= 84%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_432: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_433: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (calculate, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 1 metric rows from the raw reports: statuses match 1/1, values match 1/1. proposed test (2 arms, rule present; cost $22 vs $30 left: fits; results 2026-02-25, meets deadline).
- **Decision:** Funded 1 allocation totalling $110 of $140 ($30 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_434: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Mobile scope costs of $5.01 and $7.10 are not in any cited record; Confound named as ad only; region also differs (area A vs B)

### case_435: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_435 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites segment_625 (6.7–8.895s) as 'highest CTA clicks (83) in the ad_220 window', but only one ad_220 segment record is cited, so the 'highest' compari; The claim that the segment shows the solo kitchen-counter footage, a man with a green drink at ~00:07.5, and the woman at the table at 00:05.5 is a visual descr

### case_436: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_437: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_437 (a test of this case).
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_438: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_438 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_440: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $138 of $145 ($7 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says 'settled' failure rates, but secondary-report_1229 and _1230 have settles_on null and a 3-day window, so settlement is not shown. The questio; The outcome reports have settles_on null and measurement_definition null, so the seven-day transfer settlement requirement is not shown for the 88 and 64 counts

### case_441: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_442: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $100 of $120 ($20 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says Boston ad_12 is 8.33% uninstall. secondary-report_829 gives 4/48 = 8.33%, but the bundle's Boston figure is 1/18 = 5.56%, so the cited report; The rationale cites secondary-report_828 as ad_13 Seattle 8% uninstall (4/50 = 8%), which is supported. It does not use this report to compare options, so the h

### case_443: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_63 has the lower confirmed cost per first open ($4.27 vs $5.98). The cited records support this: 986.15/231 = 4.27 and 986.15/165 = 5.98.; Rejection rates are 18/708 = 2.54% and 18/936 = 1.92%. Both are under 5%, so the claim that both ads pass is supported.

### case_444: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $95 of $120 ($25 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_446: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $54 vs $54 left: fits); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $122 of $176 ($54 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative claim that ad_101 and ad_102 differ in product, layout and more rests on image content that text cannot verify. The records show the same copy, and; The rationale says ad_101 has a 'matcha latte pair' image. That is not visible in the records, so it is not verifiable.

### case_447: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_448: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says delivery_2255 records only paid outbound clicks via outcome-report_4739, but outcome-report_4739 is not among the cited records. The delivery; The rationale says there is no uninstall report for delivery_2255. No such record is cited, so this is plausible but unverified.

### case_449: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_449 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Records do not state that the outcome and return reports are final or settled (settles_on null, no measurement definition), so 'both arms are confirmed' and 'ke; Return-rate denominators (535, 545) are much larger than retained-order counts (65, 120), so the two metrics are on different bases and the records do not expla

### case_450: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_451: pass
*T12 placement-review-keep-visible · net_value*

- **Evidence:** 10 tool calls in 5 turns (ab_tests, ads, deliveries, limits, outcomes, peers, secondary, video_segments, view_creative; 2 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says the end card at 00:13 shows the Cozy Cottage box. No segment data or frame description is cited, and the reference names the box as 'Re; The ad_50 copy quote and the gift-shopper framing match the ad record. The proposal to test a delivery-date callout is labelled a test idea, which fits the reco

### case_452: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative recommendation quotes the 'AMUL PARLOUR NOW OPEN AT' line and the Vidya Nagar, Nandkheda Road, Parbhani 431401 address. The cited ad_72 record cont; The storefront photo claim is not verifiable from text. Only the media path name suggests a parlour image.

### case_453: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_454: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_454 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_verifiable, comparisons partly_supported, rationale partly_supported). The creative claims about the silver render (silver back, three lenses, white-patterned screen) and the black finish of ad_214 depend on what the images show. O; ab-test_454 records say only that 'the planned comparison changed the presentation'. The finding that image finish was the only change rests on the image conten

### case_455: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_455 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale supported). Creative reason says the image is a plain black polo with no text. This is a claim about image content that cannot be checked from the records, which hold only ; The proposed test's decision rule says to switch to B 'once results settle' but sets no threshold, minimum sample or duration. The question asks for a rule on b

### case_456: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_456 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative reason says segment_526 has 'the highest CTA clicks (91) in the played window'. Only one ad_194 segment is cited, so there is nothing to compare it; The recommendation says the 00:07.8 opening is a 'close-up of hands holding the device with no label'. No cited record describes that frame, so it cannot be ver

### case_457: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_457 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_458: pass
*T09 review-ab-report · net_value*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_458 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_459: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present; cost $28 vs $30 left: fits; results 2026-02-26, misses deadline).
- **Decision:** Funded 1 allocation totalling $110 of $140 ($30 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_460: pass
*T01 efficient-delivery · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_461: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_462: pass
*T03 usable-spend-before-cutoff · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_463: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_464: pass
*T01 efficient-delivery · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites ad_09 at $5.11 in scope_942 as a cheaper-looking result, but no cited record contains it. scope_942 appears only as an ineligible scope row ; The rest of the rationale matches the records. Both ads are under the 6% late ceiling (15/432 = 3.47%, 12/360 = 3.33%). Spend of $388.40 for each ad comes from 

### case_465: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $145 of $155 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test's decision rule only says 'Once results settle'. It sets no minimum sample, no timing, and no handling of the cost question. Results settle at; The arms use 'ad_154 current copy', but ad_154 has no copy in the cited records. The test is not tied to any cited record of its copy.

### case_466: pass
*T02 which-creative-earns · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says only ad_11 has confirmed net fulfilled units and a late rate within the ceiling, but ad_09 also has confirmed units (198). The accurate point; The late rates check out: ad_09 is 49/700 = 7% and ad_11 is 30/750 = 4%.

### case_467: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale says ad-limit_362 (effective 06-06) takes effect after the deadline, but no cited record gives the cutoff date.

### case_468: pass
*T03 usable-spend-before-cutoff · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale gives cost per outcome as $3.18 for ad_123 and $4.30 for ad_124. These match the delivery rows: 804.10/253 = 3.18 and 804.10/187 = 4.30.; Return rates match the secondary reports (16/336 = 4.76%, 11/253 = 4.35%). However, the denominators differ from the retained-order counts in the outcome report

### case_469: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_470: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 7 tool calls in 3 turns (calculate, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Nothing funded; $135 of $135 left unallocated (budget reconciles).
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_471: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_471 (a test of this case).
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The comparison's varied entry says the opening line is 'Check your iPhone model before choosing a Stack Leatherette color.', which is only arm B's line. Arm A's; The finding says all results are 'confirmed', but the return-rate reports are dated 2025-12-24, after the ab-test report on 2025-12-23. Neither report has a set

### case_472: pass
*T04 deck-credits-creative · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_3716 as the source of the deck's 184 credit, but that record is not in the cited records. Its claim that the 184 'belongs to ; The net value figures (4230.40, 2982.40, 2323.84) do not follow from the stated formula. They use per-delivery spend (553.6, 588.16), while the plan allocates o

### case_473: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_474: pass
*T09 review-ab-report · net_value*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_474 (a test of this case).
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons supported, rationale partly_supported). The rationale says 'earned $6,749.68 against $3,725.68', but the cited net values depend on $42 per retained order minus spend. This is derived from the cited r; The rationale says Massachusetts was 'excluded', which matches scope_232 being ineligible.

### case_477: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 3 turns (calculate, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $116 of $130 ($14 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_479: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_479 (a test of this case).
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_480: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_481: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_482: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing paid_pickup_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The account note allows a follow-up test for ad_102 only if the settled count is zero. outcome-report_2484 shows count 0, reported_on 2026-07-21, settles_on nul; The proposed test varies 'one creative element... chosen after reviewing the creative', so the varied element is not defined. This does not meet the requirement

### case_483: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_484: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_485: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_486: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_486 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_487: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $60 of $120 ($60 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_488: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_490: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $56 vs $41 left: does not fit); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $163 of $204 ($41 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 2/2.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale supported). The comparison lists 'Placement (Facebook feed, mobile iOS)' as held fixed and the proposed test is in Greater London, which matches scope_317 (iOS). The design; The creative change bundles two edits (CTA label and booking sentence) into one 'booking cue' variable. That is arguably a single cue, but it does not isolate w

### case_491: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_492: pass
*T03 usable-spend-before-cutoff · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says both ads pass the 8% return limit. The cited rows support this: ad_123 is 24/504 = 4.76% and ad_124 is 12/276 = 4.35%.; Net value is called positive on the grounds that there is no incentive cost. No cited record states the incentive cost or contribution beyond the $42/order figu

### case_494: pass
*T13 peer-engagement-target · max_confirmed_outcomes*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative not_verifiable, comparisons not_applicable, rationale partly_supported). The creative recommendation depends on what the ad_10 image shows ('Save $250' overlay, top-left, yellow price tag, holiday-ornament background). The cited ad_1; The ad_10 copy (Garmin gift, health and wellness, holiday joy) is not used as the inspiration. The recommendation rests entirely on the unverifiable image.

### case_495: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 2/2. shared cap $120 for ad_131+ad_132: $120 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Comparison design: the question asks about a later test for the second variant, and the arms are 'current copy' vs 'same ad' without naming which ad (ad_131 or ; Comparison decision rule: it addresses cost and the failure ceiling, but 'once publishing outcomes settle' sets no concrete timing or window (the cited secondar

### case_497: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_498: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $72 of $145 ($73 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_499: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_500: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 2/2. shared cap $130 for ad_139+ad_140: $130 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test lists 'Budget per arm' as held fixed, but a randomly split audience within one ad does not give each arm its own budget. The design does not s; The decision rule has no minimum sample size, no significance threshold, and no minimum cost improvement. 'Lower' cost is a weak criterion.

### case_501: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_501 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_502: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ads, deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_503: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_503 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_505: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $110 of $150 ($40 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_507: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_510: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_512: pass
*T04 deck-credits-creative · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_3805 (the deck's 238 credit) as a planning attribution, but that record is not among the cited records, so the claim cannot b; The cost-per-outcome figures check out: 1310.68/238 = 5.51, 1310.68/154 = 8.51, 1392.58/112 = 12.43. The late-fulfillment rates also check out: 18/747 = 2.41%, 

### case_513: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Nothing funded; $135 of $135 left unallocated (budget reconciles).
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). Claims about what ad_101 and ad_102 images show (both matcha cups, 'Silky cap' callout, tiramisu base / matcha tea base labels, green-topped cup, single Da Hong; The recommendation attributes the 8.91% cohort to ad_101. This is supported, since secondary-report_2499 is tied to delivery_2296, which is ad_101, and 31/348 =

### case_514: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_515: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 2 allocations totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 2/2. shared cap $150 for ad_72+ad_71: $150 ok.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale partly_supported). The proposed test says 'Budget per arm' is held fixed and 'Randomly split the Nashik audience'. Both arms use ad_71 and scope_1438, whose cap is $150, but ad_71; The test's decision rule has two metrics, which is fine. It gives no sample size or minimum duration, although the question asks about timing. The only timing m

### case_516: pass
*T12 placement-review-keep-visible · max_confirmed_outcomes*

- **Evidence:** 6 tool calls in 4 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons not_applicable, rationale partly_supported). The rationale says ad_145 is an Apple Watch ad that ran in scope_1326, and that it was the only pickup-lead ad. No cited record includes ad_145 or its copy, cre; The rationale and creative recommendation say no evidence supports a pickup lead. That is consistent with the cited records, which contain no pickup data, but t

### case_517: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Costs per retained order check out: 658.62/180 = 3.66 and 658.62/144 = 4.57. The return rates 18/297 = 6.06% and 27/396 = 6.82% are also correct.; The rationale says delivery_2304 is for scope_1327 and that this scope is ineligible. The cited records show only delivery_2304 with scope_1327. No scope_1327 r

### case_518: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing featured_bar_substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_519: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Cost figures check out against the delivery rows: 376.56/138 = 2.73, 376.56/90 = 4.18, 376.56/108 = 3.49. Failed-delivery rates also match: 12/189 = 6.35%, 19/3; The rationale says the US desktop scope is 'cheaper to skip because its cap is used up'. The record supports the cap being $0, but 'cheaper to skip' is muddled,

### case_520: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $123 of $130 ($7 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_521: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_522: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_523: pass
*T14 shared-cap · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $105 of $120 ($15 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 2/2. shared cap $105 for ad_85+ad_86: $105 ok.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Proposed test arms are ad_86 copy variants, but the scope_1440 audience is 'checking the offer against their postcode', so the copy change is plausible; however; Decision rule includes mismatched-click share, but no cited record defines or measures mismatched clicks (non-serviceable PIN); it is not a metric in the cited 

### case_525: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $70 of $140 ($70 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_526: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $100 of $130 ($30 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_528: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_528 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative supported, comparisons partly_supported, rationale partly_supported). The question asks about fulfilled first app orders, but the outcome reports have no settles_on date and no measurement_definition. Nothing in the records confir; The finding says 'Randomized, single-change test'. The assignment text only says each arm drew a random group or share, which is thin support. The held_fixed li

### case_529: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $97 of $125 ($28 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_531: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_531 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_532: pass
*T15 per-ad-contribution-block · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_533: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $150 of $160 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test lacks a cost and timing statement or a minimum sample/duration. The decision rule says 'once retention settles' with no settle date, and no ci; Held-fixed list omits creative elements other than workflow timing, such as copy and length. This is minor but leaves the single-change claim loose.

### case_534: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_535: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says both ads exceed the 10-outcome minimum. Ad_63 has 21 and ad_64 has 12, which matches the records.; The cost per outcome figures check out from the delivery rows behind the reports: 99.16/21 = 4.72 and 99.16/12 = 8.26.

### case_536: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_536 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the timestamp 00:20.7–00:21.915 matches video-segment_585. However, no cited record contains the purple title card text or the CTA labels (Learn More ; Creative: the claim that ad_205's window 00:21–00:25.8 shows checkout captures conflicts with video-segment_588, which ends at 22.547 s (00:22.547), not 25.8 s.

### case_537: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $100 of $130 ($30 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_538: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_539: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_539 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing kit_eligibility_rejection_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_541: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_541 (a test of this case).
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The finding cites delivery_713 as '90 outcomes, $1.89'. No cited record gives 90 outcomes for delivery_713, and its spend is $170.35, so $1.89 per outcome is im; The finding says arms were 'not clearly randomized'. The records only describe the replay roster contamination and do not address randomization, so this is a lo

### case_542: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_543: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_544: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_545: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1. minimum 9 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_546: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $107 of $145 ($38 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_547: pass
*T01 efficient-delivery · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_548: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_550: pass
*T09 review-ab-report · max_confirmed_outcomes*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_550 (a test of this case).
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_551: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_552: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $105 of $140 ($35 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_553: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_554: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_2630 (the cumulative 216 snapshot) but no record for it is provided, so the 216 figure and the claim that it was replaced can; The rationale explains the disagreement by saying the 216 snapshot was replaced by 96. The records show a different gap: starter projects created (864 and 1,200

### case_555: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $70 of $140 ($70 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_556: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $107 of $145 ($38 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_557: pass
*T03 usable-spend-before-cutoff · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_559: pass
*T10 commit-last-min-evidence · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_561: pass
*T09 review-ab-report · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_561 (a test of this case).
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The varied entry quotes the treatment line, but the control's caption opens with 'Getting together over the holidays? Look for the featured Red Bull multipack a; The arms list 'ad_67 control' and 'ad_166 edited opening line', consistent with the delivery records. The finding does not say the control already had an openin

### case_562: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing qualified_demo_no_show_rate <= 20%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_565: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_565 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_567: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale gives ad_37's invalid rate as 4.6%, but secondary-report_1942 has 36/783 = 4.60%, which matches. ad_38 at 45/855 = 5.26% also matches. These figur; The cost per outcome figures come from spend divided by count. ad_37 is 1049.22/126 = 8.33 and ad_38 is 1049.22/72 = 14.57. Both are supported.

### case_568: pass
*T10 commit-last-min-evidence · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). Rationale says ad_09 has no ad limit; the cited records show no ad limit for ad_09, but absence of a record is not a stated confirmation. This is a minor infere; Per-unit costs check out: 95.06/21 = 4.53 and 95.06/12 = 7.92, both derived from the delivery rows.

### case_569: pass
*T15 per-ad-contribution-block · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_570: pass_with_warnings
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ads, deliveries, limits, outcomes, secondary, video_segments). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case. Gaps: creative never viewed.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative reason says the pickup-time line 'is already used in ad_146's copy', but ad_146 is not among the cited records, so no record supports it.; The proposed opening line 'Choose a pickup time in the Starbucks app before you leave.' is a wording suggestion, not a record-backed claim. The existing copy al
- **Issues:** warning evidence: a creative-inspection question without view_creative

### case_571: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). Proposed test varies 'creative message/CTA' vaguely and does not specify what in the ad_21 revision changes, so it is not clearly a single change.; The held_fixed list names 'Placement', 'Offer' and 'Budget per arm', and the test is described as an ad_21 test, but no cited record covers placement or offer d

### case_572: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation says the image headline is 'Cut the bull$pend.', but no cited record contains that headline. ad_131's media_path is only a file path; The rationale says the placement approval requirement is met only by ad_131. The question states the requirement, but no cited record states it, so this comes f

### case_573: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_574: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_575: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $110 of $150 ($40 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_576: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $67 of $135 ($68 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_577: pass
*T02 which-creative-earns · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_578: pass
*T06 revise-after-launch · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $70 of $140 ($70 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test's decision rule is missing a fallback when ad_107's current-creative arm has zero settled outcomes, so a cost-per-outcome comparison against i; The design does not say what single creative element changes, only 'one element'. It is vague about the revision itself.

### case_579: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_579 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing failed_guide_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the recommendation cites reference 'Platform engineering tips for a growing API footprint.' as the current body line, but ad_210's ad_copy is 'Downloa; Creative: the claim that the cover reads 'Platform Engineering for Financial Services' cannot be checked from text. Only the media path name suggests it. This i

### case_580: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_581: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). Creative cites a montage at 00:00-00:03 with reindeer and friends with cans. No cited record contains segment timings or a description of the video content. The; The evidence_refs mention 'frames viewed at 0.75-5.27s', but no cited record supports this. It does not match the 00:00-00:03 window in the recommendation.

### case_582: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says Parbhani ad_72 has a 7.5% invalid-code rate and Nashik ad_71 has 7.69%. Both match the records (12/160 and 20/260).; $5.63 per purchase for ad_72 matches the delivery spend behind outcome-report_4889 (337.76/60). $7.68 for ad_71 matches 337.76/44.

### case_584: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $115 of $160 ($45 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites outcome-report_3962 as the deck's 154 planning attribution, but that record is not in the cited records, so the claim about the deck is unsu; The cost figures check out against the delivery rows: 948.09/154 = 6.16, 948.09/88 = 10.77, 1007.38/55 = 18.32.

### case_585: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $110 of $150 ($40 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_586: pass
*B1 fixed-booking-projection · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $139 of $155 ($16 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_587: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_588: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 9 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_588 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the copy quote matches ad_218 and the CTA is unchanged. The claim that the image is the all-black shoe cannot be checked from text, so it is not_verif; Comparisons (analyzed): the claim that image is the only change is mostly supported, since copy and CTA are identical and the test record says presentation chan

### case_589: pass
*T03 usable-spend-before-cutoff · net_value*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_51 is eligible but would only displace better-yielding spend. ad_51's own cap is $62 and scope_1038 is eligible, so there was room to spen; The rationale says ad_50's cap of $125 is binding and uses the whole budget. This is consistent with ad-limit_461 and the $125 budget, so it is supported.

### case_590: pass
*T02 which-creative-earns · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_591: pass
*T04 deck-credits-creative · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $112 of $155 ($43 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_592: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $56 vs $57 left: fits).
- **Decision:** Funded 2 allocations totalling $147 of $204 ($57 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test holds the audience and placement as 'Facebook feed mobile iOS'. This matches scope_315 (London, iOS), so that part is fine.; The decision rule does not require the B arm to meet any threshold on its own no-show rate in a way tied to a sufficient sample. It also does not address timing

### case_593: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_595: pass
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). The creative recommendation says the image footer shows 'Waluj Mahanagar, Sambhajinagar 431136'. No cited record contains the image text, so this cannot be chec; The recommendation to keep the 'In Panchvati, Nashik?' line and the storefront photo does follow from the ad_71 copy and the placement approval requirement.

### case_596: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_596 (a test of this case); proposed test (2 arms, rule present).
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The analyzed finding says the earlier treatment delivery holds only opt-in reminder responders, so assignment is not clean. The same finding then compares contr; The ab-test record gives the same assignment text for every arm, including the control row. It does not say that scope_164 refill households are the only overla

### case_597: pass
*T10 commit-last-min-evidence · max_confirmed_outcomes*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 7 records: 7 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $62 of $125 ($63 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_fulfillment_rate <= 6%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_11 has $7.31 per outcome in the evidence_refs detail. That figure is derived from delivery_1294 spend of 87.76 divided by 12 outcomes, whi; The rationale says ad_09's outcomes settle on 12-20, after the 12-19 deadline. The cited records show settles_on 2026-12-20, but no cited record states the 12-1

### case_598: pass
*B4 rollout-plus-test-design · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present; cost $56 vs $65 left: fits).
- **Decision:** Funded 2 allocations totalling $142 of $207 ($65 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_case_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test says Mumbai scope_303 audience, Facebook feed, and the cited scope is 'shoppers with compatible iPhones'. That fits the test, but the arms are; The decision rule has no minimum sample size or significance threshold, and says nothing about how long to wait. It does mention settling past the return window

### case_599: pass_with_warnings
*T12 placement-review-keep-visible · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary). Cited 11 records: 11 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case. Gaps: creative never viewed.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $135 of $135 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing two_channel_publication_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative supported, comparisons not_applicable, rationale supported)
- **Issues:** warning evidence: a creative-inspection question without view_creative

### case_600: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $130 of $140 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). Proposed test design: arms, varied item and held_fixed list are consistent with the draft question (only the copy changes), and the decision rule covers both co; Gap: the rule says 'after results settle' but gives no sample size, run length or minimum difference, so it is not a usable decision rule.

### case_601: pass
*T13 peer-engagement-target · cost_per_outcome*

- **Evidence:** 7 tool calls in 4 turns (ads, deliveries, limits, outcomes, peers, secondary, view_creative; 1 creative views). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The creative recommendation quotes on-screen text 'trying Dunkin's $6 Meal Deal' and says it shows a real person holding the product. The cited ad_17 record has; The $6 bundle price is supported by the ad_17 copy. The bundle contents (bacon, egg & cheese, coffee, hash browns) are also in the copy.

### case_602: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 8 records: 8 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_sandbox_publish_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_603: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale cites ad_68 at $4.10 in scope_1051 and says scope_1051 and scope_1052 are ineligible. Neither scope's record is cited, so no cited record supports; The claim that no ad limit is in force is not backed by any cited record. The records show only the scope cap of $145.

### case_604: pass
*T07 funnel-disagrees · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_605: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $107 of $145 ($38 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing stock_related_cancellation_rate <= 8%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_606: pass
*T11 past-report-stronger · net_value*

- **Evidence:** 5 tool calls in 2 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing late_gift_delivery_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says delivery_2351 has a 'cheaper cost per outcome', and the evidence cites 5.55 cost/outcome. The cited records give delivery_2351 spend of 1555.; The rationale says the delivery_2352 extract 'covers a different November window'. The record shows Nov 12-18, while the scope_1364 deliveries are Dec 9. That i

### case_607: pass
*T11 past-report-stronger · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (deliveries, limits, outcomes, peers, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_608: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_609: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $65 of $130 ($65 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_610: pass
*T12 placement-review-keep-visible · net_value*

- **Evidence:** 7 tool calls in 4 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. proposed test (2 arms, rule present); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing coastal_collection_return_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the recommendation quotes the headline 'Flex a cool hue', the 'Sport Open Earbuds' label and the Bose logo. These come from the image, and the cited a; Creative: the 'Coastal Collection' copy line and the ad_124 video being headphones are supported by ad_copy and media_path.

### case_611: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 4 of 4 metric rows from the raw reports: statuses match 4/4, values match 4/4. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_exercise_test_failure_rate <= 12%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_612: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_612 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing number_transfer_failure_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative cites 'legible at 00:10.508' and says the end card shows '$25 mo per line' and 'for 4 lines'. The segment record has only timing and metrics (10323–116; The claim that ad_197 played 7.2–11.6s and ad_196 played 1.7–5.4s is not in the cited records. Segment_539 covers 10.323–11.6s and segment_540 covers 1.7–2.883s

### case_613: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_613 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $145 of $145 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing post_publish_verification_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative supported, comparisons supported, rationale supported)

### case_614: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 2 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $116 of $135 ($19 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing rejected_eligible_area_claim_rate <= 8%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The timestamp 00:03.3–00:04.8 matches segment 3300–4800 ms, and the 220 CTA clicks match the record.; The segment record contains only timings and metrics. It does not say the booth, the Postal Service sign or the purple board appear in that window. The claim th

### case_617: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $125 of $125 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_air_monarch_iv_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_618: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing eligible_fold8_return_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale supported). The proposed test changes only the timing of the workflow demonstration, which matches the client's question. But 'Copy' is held fixed while arm B shows the exa; The decision rule covers both metrics: cost per retained order and a return rate of 10% or less. It does not address timing, even though the return window must 

### case_619: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $80 of $160 ($80 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_620: pass
*T04 deck-credits-creative · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. No tests or creative recommendations.
- **Decision:** Funded 2 allocations totalling $105 of $140 ($35 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing install_eligibility_rejection_rate <= 5%: 2/2.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_621: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1. minimum 11 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_622: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_624: pass
*T01 efficient-delivery · cost_per_outcome*

- **Evidence:** 4 tool calls in 3 turns (deliveries, limits, outcomes, secondary). Cited 6 records: 6 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing eligible_soundgear_clips_return_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_625: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 7 tool calls in 3 turns (ads, deliveries, limits, outcomes, secondary, view_creative; 2 creative views). Cited 13 records: 13 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $128 of $155 ($27 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons not_applicable, rationale partly_supported). The ad_75 recommendation quotes the artwork headline 'RENAULT KANGOO VAN' and a 'KANGOO VAN' plate. The cited records contain only the media path 'discover-kang; The rationale and recommendation say ad_76's artwork shows 'RENAULT KANGOO E-TECH ELECTRIC'. This is image content that cannot be checked from text; the file na

### case_626: pass
*B1 fixed-booking-projection · net_value*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $160 of $160 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_627: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary, video_segments, view_creative; 1 creative views). Cited 14 records: 14 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_627 (a test of this case); proposed test (2 arms, rule present); 1 creative recommendation, segment references valid 1/1.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons partly_supported, rationale partly_supported). Creative: the reason says ad_203's segment was 'the shortest segment', but only one segment per ad is cited (578: 842 ms, 573: 1,119 ms), so there is no basis f; Creative: the reference 00:10.758–00:11.6 matches segment_578, but the recommendation says the Highlights draft is 'shown at 00:11.5'. No record supports that e

### case_628: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $150 of $160 ($10 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing substitution_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The proposed test's decision rule has no sample size or minimum run time, and nothing says how long orders take to settle. The question asks about timing and co; Rationale says the 'Atlanta limit on ad_81 only starts 2026-07-06' and gives a $160 figure. That is supported by ad-limit_620. But the plan does not say whether

### case_629: pass
*T03 usable-spend-before-cutoff · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $77 of $155 ($78 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_631: pass
*T08 split-two-markets · cost_per_outcome*

- **Evidence:** 6 tool calls in 2 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 15 records: 15 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 3 of 3 metric rows from the raw reports: statuses match 3/3, values match 3/3. proposed test (2 arms, rule present).
- **Decision:** Funded 2 allocations totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 2/2; within binding cap: 2/2; scope totals ok; budget reconciles; confirmed passing seven_day_uninstall_rate <= 10%: 2/2.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). Proposed test: arm A copy text ('cue to check app before first order') is not found in any cited record, so the current copy is unsupported by the records.; Decision rule does not say how long to run or when results settle for a cost-per-order reading, and the draft test has no priced cost or timing. The plan notes 

### case_632: pass
*T05 team-credits-edit · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_632 (a test of this case).
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing dealer_no_show_rate <= 18%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_634: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $155 of $155 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_estimate_rate <= 8%: 1/1. minimum 8 confirmed outcomes per funded option: met.
- **Judge:** partly_supported (creative not_applicable, comparisons not_applicable, rationale partly_supported). The rationale says ad_37 costs $4.97 per outcome, which matches 94.36/19. The $9.44 for ad_38 is also supported: 94.36/10 = 9.436.; The rationale says ad_37 has no ad limit. No ad-limit record is cited for ad_37, and the scope has no cap, so this is only weakly supported as an absence of evi

### case_635: pass
*T10 commit-last-min-evidence · cost_per_outcome*

- **Evidence:** 4 tool calls in 2 turns (deliveries, limits, outcomes, secondary). Cited 9 records: 9 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. No tests or creative recommendations.
- **Decision:** Funded 1 allocation totalling $130 of $130 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing workflow_verification_failure_rate <= 12%: 1/1. minimum 10 confirmed outcomes per funded option: met.
- **Judge:** supported (creative not_applicable, comparisons not_applicable, rationale supported)

### case_638: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 5 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 12 records: 12 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_638 (a test of this case); 1 creative recommendation.
- **Decision:** Funded 1 allocation totalling $150 of $150 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing invalid_campaign_code_rate <= 10%: 1/1.
- **Judge:** partly_supported (creative partly_supported, comparisons supported, rationale supported). The creative recommendation states what the image shows (the Sambhajinagar address block with specific plot and street text, the 'Your favourite flavours, now c; The '456 of 600 px' figure is derived from the 76% crop and an assumed 600 px height. No cited record gives the image dimensions.

### case_639: pass
*B2 creative-compliance · cost_per_outcome*

- **Evidence:** 8 tool calls in 5 turns (calculate, ab_tests, ads, deliveries, limits, outcomes, secondary, view_creative; 1 creative views). Cited 16 records: 16 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 1 of 2 metric rows from the raw reports: statuses match 1/1, values match 1/1. analyzed ab-test_639 (a test of this case); 1 creative recommendation.
- **Decision:** Nothing funded; $150 of $150 left unallocated (budget reconciles).
- **Judge:** supported (creative not_verifiable, comparisons supported, rationale supported)

### case_640: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_640 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_641: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 6 tool calls in 3 turns (ab_tests, ads, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_641 (a test of this case).
- **Decision:** Funded 1 allocation totalling $120 of $120 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing first_order_delivery_failure_rate <= 10%: 1/1.
- **Judge:** supported (creative not_applicable, comparisons supported, rationale supported)

### case_642: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 5 tool calls in 3 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_642 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons supported, rationale partly_supported). The rationale and finding say the Spanish arm's worst case (2/100 = 2.00%) meets the ceiling and that it 'tolerates at most 2 more misroutes'. The question and ; The rationale says the evidence that would change the decision is a final audit settling 2026-10-26 with 2 or fewer misroutes. The records show a settles_on dat

### case_643: pass
*B3 ab-reconciliation · cost_per_outcome*

- **Evidence:** 5 tool calls in 2 turns (ab_tests, deliveries, limits, outcomes, secondary). Cited 10 records: 10 fetched in the trace, 0 not fetched, 0 after the cutoff, 0 not in this case.
- **Reasoning:** Recomputed 2 of 2 metric rows from the raw reports: statuses match 2/2, values match 2/2. analyzed ab-test_643 (a test of this case).
- **Decision:** Funded 1 allocation totalling $140 of $140 ($0 unallocated). Eligible scope and client ad: 1/1; within binding cap: 1/1; scope totals ok; budget reconciles; confirmed passing live_mode_misrouting_rate <= 2%: 1/1.
- **Judge:** partly_supported (creative not_applicable, comparisons partly_supported, rationale partly_supported). The comparison finding and the rationale both cite an 'audit handoff' (1 misroute among 98 adjudicated, 2 unresolved) that is not among the cited records. It ap; Held_fixed lists 'video', but the ab-test records say 'media asset'. This is consistent with the question, which says both arms used the same video, so it is ac

