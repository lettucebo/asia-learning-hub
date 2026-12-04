# Credit Delinquency Root-Cause Agent Data Dictionary

This demo uses 4,000 loan-level rows, two 16-row monthly CSVs, and two past risk-review records. All names, balances, dates, labels, controls, and incidents are fictitious training data.

## Metric and scope

The target is Contoso Bank's **Digital Unsecured Personal Loan** portfolio. Each of the four monthly origination vintages contains exactly 1,000 booked loans:

| Vintage | Delinquent | Booked | Early delinquency |
|---|---:|---:|---:|
| 2026-01 | 20 | 1,000 | 2.00% |
| 2026-02 | 25 | 1,000 | 2.50% |
| 2026-03 | 48 | 1,000 | 4.80% |
| 2026-04 | 21 | 1,000 | 2.10% |

`ever_30dpd_within_90d` is a loan-count binary flag. It is `1` when a booked loan reached at least 30 days past due at any point within 90 calendar days of `origination_date`; otherwise it is `0`. The observation cut-off is `2026-08-05`, after all four vintages matured past 90 calendar days.

This is approximately a first-payment-default-style `FPD30` teaching metric. It is **not** a day-90 status snapshot, a charge-off flag, or a 90+ DPD non-performing-loan flag. Equal 1,000-loan monthly cohorts are an intentional synthetic teaching convention, not a statement about Contoso Bank's real application volume.

## Public magnitude reference

As a broad scale check only, the Federal Reserve series [Delinquency Rate on Consumer Loans, All Commercial Banks (`DRCLACBS`)](https://fred.stlouisfed.org/series/DRCLACBS) reported `2.63%` for Q4 2025. The federal series is aggregate consumer-loan data and is not a direct benchmark for a first-90-day origination-vintage metric. The demo uses it only to show that low-single-digit percentages are a plausible order of magnitude; the 2.5% target and 10% fallback guardrail below are fictional teaching references.

`stated_fallback` is also a synthetic control-path example, not a recommended underwriting practice. Real availability and required verification steps vary by market, product, lender, and law.

## Plain-language glossary

| Plain-language label | Field / technical term | Meaning in this demo |
|---|---|---|
| Early delinquency | `ever_30dpd_within_90d` | A loan reached 30+ DPD within its first 90 calendar days |
| Vintage month | `vintage_month` | Month in which the loan was booked |
| Verified income | `verified_payroll` or `verified_bank` | Income supported by the modeled payroll or bank path |
| Income-verification fallback | `stated_fallback` | Synthetic stated-income exception after the modeled verification path could not complete |
| Straight-through handling | `AUTO` | No manual exception/pre-funding pod was assigned |
| Review pod | `TEAM-A` through `TEAM-D` | Post-decision exception or pre-funding review routing |
| Campaign-level review | `prelaunch_risk_review` | One repeated label per campaign, not an independent review on every loan |
| Lower-prime band | `660-699` | The lower credit-score band used in this synthetic cohort |
| Rate-mix decomposition | Kitagawa-style decomposition | Separates composition change from within-group rate change |

## `loan_originations.csv`

**Shape:** 4,000 rows and 13 columns. Every row is one booked Digital Unsecured Personal Loan. `loan_id` and the composite scenario scope are complete; dates are synthetic ISO `YYYY-MM-DD` values on business days.

| Column | Type / unit | Meaning and allowed values |
|---|---|---|
| `loan_id` | Text | Unique key, `CB-PL-2026-00001` through `CB-PL-2026-04000` |
| `vintage_month` | Text | `2026-01`, `2026-02`, `2026-03`, or `2026-04` |
| `origination_date` | Date | Business day matching `vintage_month`; `2026-01-01` and weekends excluded |
| `product` | Text | Exactly `Unsecured Personal Loan` |
| `channel` | Text | Exactly `Digital` |
| `loan_amount_usd` | Integer USD | Positive $500 multiple from $2,000 to $40,000 |
| `credit_score_band` | Text | `660-699`, `700-739`, `740-779`, or `780+` |
| `dti_pct` | Number, percent | 8.0-43.0% synthetic stated or calculated debt-to-income value |
| `income_verification_method` | Text | `verified_payroll`, `verified_bank`, or `stated_fallback` |
| `campaign_code` | Text | `CAMP-STD` or `CAMP-SPRING` |
| `prelaunch_risk_review` | Text | `approved` for `CAMP-STD`; `conditional` for `CAMP-SPRING` |
| `review_team` | Text | `AUTO` or `TEAM-A` through `TEAM-D` |
| `ever_30dpd_within_90d` | Integer 0/1 | Primary outcome described above |

`CAMP-STD` is active in all four months. `CAMP-SPRING` first appears on `2026-03-02` and occupies 40% of March and April originations. `TEAM-D` first appears on `2026-03-11` and handles standard verified-income pre-funding queues only during onboarding.

The `CAMP-SPRING` conditional review is one campaign-level teaching label with two fictional conditions: monitor that the `660-699` share stays at or below 30% and `stated_fallback` stays at or below 10%. Repeating the label on every loan does not create 400 independent reviews.

### Loan amount and DTI design

Loan amount and DTI are synthetic descriptive fields, not root-cause labels. Loan sizes span $2,000-$40,000, with a monthly median near $11,000 and no protected personal attributes. The fictional fallback ticket cap is $15,000. Among `stated_fallback` loans, the exact count above $15,000 is `0/60` in `2026-01`, `20/110` in `2026-02` (all 20 in H2), `152/380` in `2026-03` (76 in each half-month), and `5/70` in `2026-04` (all 5 in H1). These exact larger-ticket shares make a fail-open or cap-bypass check plausible.

`dti_pct` is weakly associated with the synthetic outcome and is derived from the income path's modeled income. `credit_score_band` is used to show campaign mix, but no band-level outcome gradient is encoded or claimed. The tool does not use DTI or score-band rates as a root-cause shortcut.

## `portfolio_monthly_summary.csv`

**Shape:** 16 rows (four products times four months). The target rows are the four `Unsecured Personal Loan` / `Digital` rows; the other products are context-only comparison rows and are not reconciled to `loan_originations.csv`.

| Column | Unit | Meaning |
|---|---|---|
| `vintage_month` | Month | Reporting vintage |
| `product` | Text | Product name |
| `channel` | Text | Acquisition/booking channel |
| `loans_booked` | Count | Loans in the vintage cohort |
| `booked_principal_usd` | USD | Sum of booked principal |
| `avg_loan_amount_usd` | USD | `booked_principal_usd / loans_booked` |
| `avg_apr_pct` | Percent | Synthetic average annual percentage rate |
| `approval_rate` | Ratio | Synthetic approval rate |
| `early_dq_actual_90d` | Ratio | `ever_30dpd_within_90d` cohort rate |

For the four target rows, `loans_booked`, `booked_principal_usd`, and `early_dq_actual_90d` are derived from `loan_originations.csv`.

## `risk_monitoring_metrics.csv`

**Shape:** 16 rows with the same unique key and comparison products.

| Column | Meaning |
|---|---|
| `early_dq_target_90d` | Product-specific fictional teaching target |
| `early_dq_actual_90d` | Same vintage rate as the portfolio summary |
| `customer_complaints` | Synthetic complaint count |
| `verification_vendor` | Fictional vendor label |
| `verification_service` | Verification service description |
| `risk_rating` | Teaching status label |

The Digital Personal Loan target is `0.0250` (2.5%). Product-specific targets for the comparison rows differ; they are not one universal lending rule.

`risk_rating` is a synthetic teaching label. Only the four target-product rows are validated and used by the investigation; comparison-product labels provide context and are not treated as a real portfolio rating methodology.

## Frozen count tables

### Verification path by vintage

| Vintage | Verified loans | Verified delinquent | `stated_fallback` loans | Fallback delinquent |
|---|---:|---:|---:|---:|
| 2026-01 | 940 | 15 (1.60%) | 60 | 5 (8.33%) |
| 2026-02 | 890 | 15 (1.69%) | 110 | 10 (9.09%) |
| 2026-03 | 620 | 10 (1.61%) | 380 | 38 (10.00%) |
| 2026-04 | 930 | 15 (1.61%) | 70 | 6 (8.57%) |

`verified` in evidence means `verified_payroll` plus `verified_bank`. The tool intentionally avoids an un-frozen payroll-versus-bank rate split.

### Half-month trend

| Period | Loans | Delinquent | Early DQ | Fallback share |
|---|---:|---:|---:|---:|
| 2026-01 H1 | 500 | 10 | 2.00% | 6.0% |
| 2026-01 H2 | 500 | 10 | 2.00% | 6.0% |
| 2026-02 H1 | 500 | 10 | 2.00% | 6.0% |
| 2026-02 H2 | 500 | 15 | 3.00% | 16.0% |
| 2026-03 H1 | 500 | 24 | 4.80% | 38.0% |
| 2026-03 H2 | 500 | 24 | 4.80% | 38.0% |
| 2026-04 H1 | 500 | 11 | 2.20% | 9.0% |
| 2026-04 H2 | 500 | 10 | 2.00% | 5.0% |

The half-month groups use a fixed 500-loan denominator. They replace noisy day-level flags and cross-month ISO-week comparisons.

### Campaign and verification path

| Vintage | Campaign | Verified: delinq/loans | Fallback: delinq/loans |
|---|---|---:|---:|
| 2026-01 | CAMP-STD | 15/940 | 5/60 |
| 2026-02 | CAMP-STD | 15/890 | 10/110 |
| 2026-03 | CAMP-STD | 6/380 | 20/220 |
| 2026-03 | CAMP-SPRING | 4/240 | 18/160 |
| 2026-04 | CAMP-STD | 9/560 | 3/40 |
| 2026-04 | CAMP-SPRING | 6/370 | 3/30 |

### Campaign score-band mix

| Campaign | 660-699 | 700-739 | 740-779 | 780+ | Total |
|---|---:|---:|---:|---:|---:|
| CAMP-STD | 768 (24.00%) | 1,152 (36.00%) | 864 (27.00%) | 416 (13.00%) | 3,200 |
| CAMP-SPRING | 232 (29.00%) | 280 (35.00%) | 200 (25.00%) | 88 (11.00%) | 800 |

### Review-team routing

`AUTO` is straight-through processing. `TEAM-A`, `TEAM-B`, and `TEAM-C` are experienced exception/pre-funding pods. `TEAM-D` is a newly onboarded pod that handles only verified-income queues under a documented onboarding rule.

| Vintage | Team | Loans | Delinquent | Verified: delinq/loans | Fallback loans |
|---|---|---:|---:|---:|---:|
| 2026-01 | AUTO | 480 | 7 | 7/480 | 0 |
| 2026-01 | TEAM-A | 180 | 4 | 2/160 | 20 |
| 2026-01 | TEAM-B | 170 | 5 | 3/150 | 20 |
| 2026-01 | TEAM-C | 170 | 4 | 3/150 | 20 |
| 2026-02 | AUTO | 450 | 7 | 7/450 | 0 |
| 2026-02 | TEAM-A | 187 | 6 | 2/150 | 37 |
| 2026-02 | TEAM-B | 182 | 6 | 3/145 | 37 |
| 2026-02 | TEAM-C | 181 | 6 | 3/145 | 36 |
| 2026-03 | AUTO | 300 | 5 | 5/300 | 0 |
| 2026-03 | TEAM-A | 197 | 14 | 1/70 | 127 |
| 2026-03 | TEAM-B | 192 | 14 | 1/65 | 127 |
| 2026-03 | TEAM-C | 191 | 13 | 1/65 | 126 |
| 2026-03 | TEAM-D | 120 | 2 | 2/120 | 0 |
| 2026-04 | AUTO | 460 | 7 | 7/460 | 0 |
| 2026-04 | TEAM-A | 129 | 4 | 2/105 | 24 |
| 2026-04 | TEAM-B | 128 | 4 | 2/105 | 23 |
| 2026-04 | TEAM-C | 123 | 3 | 1/100 | 23 |
| 2026-04 | TEAM-D | 160 | 3 | 3/160 | 0 |

The queue assignments are observational and not randomized. Do not compare a team with 100% fallback exposure to a team with 0% fallback exposure as though the groups were balanced. The evidence does not blame or clear any team.

## Validation performed by `analyze_portfolio_data`

The tool fails before the billable Foundry request if it finds:

- the wrong row/column shape or any null;
- duplicate `loan_id` or duplicate `(vintage_month, product, channel)` keys;
- a row outside Digital Unsecured Personal Loan or outside the four months;
- a date that does not match the vintage or is a weekend / `2026-01-01`;
- an unexpected enum, non-positive loan amount, non-$500 loan amount, DTI outside 8.0-43.0, or outcome not 0/1;
- a changed headline, half-month, campaign, score-band, above-$15,000 fallback count, or team count;
- a `CAMP-SPRING` record on the wrong review label or before `2026-03-02`;
- a `TEAM-D` record before `2026-03-11`;
- a target monthly summary or risk row that does not match the exact loan count, principal, or early-delinquency rate.

The tool sends only compact aggregates to `DataAnalysisAgent`. It does not send 4,000 raw loan rows.

## Evidence boundaries

The synthetic data supports comparing hypotheses, not confirming a root cause. The missing decision-engine tickets, vendor timeout/fail-open logs, sampled income evidence, default reason codes, device/contact linkages, and matched-condition QA trials prevent a final operational or policy conclusion.

The 3.0% early-delinquency rate in `2026-02 H2` precedes `CAMP-SPRING` and `TEAM-D`, which makes the fallback path the leading current-data hypothesis. That timing does not identify the upstream system change. The April recovery while `CAMP-SPRING` remains active argues against campaign alone, but it does not rule out an interaction with the fallback path.

The 2025 and 2024 Markdown files are historical teaching cases. Their `Root cause` sections apply only to the files' own closed incidents. A similar historical mechanism cannot replace current evidence.

## Knowledge documents

| Document | Fictional scope | Evidence role |
|---|---|---|
| [review_2025_income_verification_fallback.md](knowledge/review_2025_income_verification_fallback.md) | 2025 Digital Unsecured Personal Loan; decision-engine timeout and fail-open path | Relevant investigation checklist, not proof of the 2026-03 cause |
| [review_2024_cobrand_card_synthetic_id_ring.md](knowledge/review_2024_cobrand_card_synthetic_id_ring.md) | 2024 Digital Co-brand Credit Card; synthetic-identity ring | Contrasting mechanism and a reminder to check default-reason and device-linkage evidence |
