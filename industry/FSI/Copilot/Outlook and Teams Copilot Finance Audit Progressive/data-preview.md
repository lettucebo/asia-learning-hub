**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/data-preview.md) · [繁體中文](./locales/zh-TW/data-preview.md) · [日本語](./locales/ja/data-preview.md) · [한국어](./locales/ko/data-preview.md)

[Overview](./README.md) · [Lab guide](./lab.md) · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md) · **Data preview**

# Demo Data Preview — Outlook, Teams & SharePoint (Meridian Pre-Close Credit Review)

> [!WARNING]
> This package uses fictional training data for Meridian Retail Group Pte. Ltd. Copilot proposes; the team verifies. It is not credit, audit or legal advice.

> [!NOTE]
> `scenario.json` is the authoritative source of truth for this package (`instructor-guide.md`). This read-only preview of `data-files/m365-seed/` lets presenters and learners inspect the dataset without seeding an M365 tenant. All seeded demo content is in English (`en-US`) and preserved verbatim below for `lab.md` citations and Ground Truth checks. The 3 Excel workbooks (`Meridian_Covenant_Impact_Analysis.xlsx`, `Meridian_Exception_Exposure_Schedule.xlsx`, `Meridian_Collateral_Borrowing_Base.xlsx`) are generated at tenant seeding by `M365DataGenerator` from `scenario.json`, not stored on disk; only the 2 Word documents exist under `data-files/m365-seed/assets/`. Source: `data-files/m365-seed/scenario.json`; `Meridian_PreClose_Executive_Briefing.docx` SHA-256 `41dd968c3d287271ffe923d297ab0e716f3276500d0e863d66acb89b3675e86c`; `Meridian_IT_Access_and_Collateral_Review_Notes.docx` SHA-256 `fc9e6de18765ecfe807b646bad423e9d6bfde382f5e8e33f15f5b2d94ef2ef0e`. Historical replies `general-reply-01a`, `general-reply-01b`, and `collateral-reply-02a` were refined for timeline consistency; tenants seeded earlier may still show the previous wording of these replies, which does not affect Stage 4 or Ground Truth.

## 1. Demo Data Map & Stage 1–5 Mapping

| Workload | Exact dataset count | Lab Stage mapping | Jump |
| --- | --- | --- | --- |
| Personas & Roles | 11 Personas + Presenter | Preparation and Stages 1–5 | [Personas & roles](#sec-personas) |
| Outlook | 4 threads, 18 emails | Stages 1–3 | [Outlook](#sec-outlook) |
| Microsoft Teams | 3 channels, 12 posts, 26 replies | Stages 4–5 | [Microsoft Teams](#sec-teams) |
| SharePoint Lists & Workbooks | 2 lists (6 ER rows + 5 decision rows), 3 workbooks (6 sheets, 33 data rows) | Lists: Stage 3, Stage 4 & Optional A (Evidence Request Tracker; Decision Log as Preparation/reference); Workbooks: Stages 1–2 follow-ups & Stage 4 | [SharePoint workspace](#sec-sharepoint) |
| SharePoint Word Documents | 2 Word documents (`.docx`) | Stage 2 (Executive Briefing; IT/Collateral Notes as reference) | [Word briefings](#sec-documents) |

| Storyline | Exact key facts |
| --- | --- |
| Revenue cut-off escalation and covenant impact | Top 5 exposure: `SGD 2,074,750`; `PCJ-2612-01`: `SGD 1,250,000`. ICR `3.2x → 2.4x` vs `2.75x`; Current Ratio `1.31x → 1.19x` vs `1.25x`; DSO `58 → 63 days` vs `60 days`. `ER-01`: `17 Dec 2026, 17:00 SGT` in email vs `18 Dec 2026, 12:00 SGT` in tracker. |
| Dormant vendor, related-party, duplicate, and split-payment review | `PCJ-2612-02`: `SGD 450,000`; `PCJ-2612-03A/B`: `SGD 200,000`; `PCJ-2612-04`: `SGD 99,900`; `PCJ-2612-05A`–`PCJ-2612-05C`: `SGD 74,850`; all five groups total `SGD 2,074,750`. |
| IT access, inventory, and collateral review | `FIN_POST_SG02` appears in the 4 Dec, 7 Dec and 11 Dec night batches; adjusted borrowing base `SGD 17.8M`, with `SGD 6.4M` inventory exclusions. |
| Committee briefing and facility structure decision | Conditional `SGD 18.0M` 60-day bridge vs `SGD 7.0M` held; full renewal `SGD 25.0M` not cleared. Bridge is `SGD 0.2M` above adjusted base. |

<a name="sec-personas"></a>
## 2. Personas & Scenario Roles (11 Personas + Presenter)

Presenter acts as **Engagement Coordinator** (not mapped to the 11 personas). People Card job titles may differ; the scenario role mapping below is ground truth.


<!-- data:begin personas -->

| Role Key | Display Name | Alias | Business Unit | Responsibility |
| --- | --- | --- | --- | --- |
| CreditChair | Patti Fernandez | pattif | Credit Committee | Own the renewal posture, covenant decision, and final committee record. |
| CreditLead | Lee Gu | leeg | Credit and Audit | Coordinate the credit case, evidence gates, and recommendation to the committee. |
| FinancialController | Lidia Holloway | lidiah | Financial Control | Validate cut-off support, covenant calculations, related-party evidence, and financial controls. |
| CreditAnalyst | Pradeep Gupta | pradeepg | Credit and Audit | Quantify covenant sensitivity, aggregate exceptions, and maintain the credit analysis. |
| RelationshipLead | Megan Bowen | meganb | Commercial Coverage | Coordinate client communications and ensure conditions are commercially executable. |
| OpsRiskLead | Adele Vance | adelev | Collateral Operations | Review disbursement control failures, ownership, and remediation gates. |
| InventoryLead | Alex Wilber | alexw | Collateral Operations | Validate inventory ageing, signed count sheets, and collateral eligibility. |
| ProcurementReview | Isaiah Langer | isaiahl | Credit and Audit | Validate dormant-vendor reactivation, GRN support, and vendor-payment controls. |
| ITControlsLead | Diego Siciliani | diegos | IT and Security | Produce ERP access logs and remediate delayed revocation and shared posting profiles. |
| SecurityAuditLead | Joni Sherman | jonis | IT and Security | Assess privileged-access evidence, auditability, and exception containment. |
| DataAnalyticsLead | Grady Archie | gradya | Credit and Audit | Reconcile transaction populations, duplicate patterns, and exception totals. |

<!-- data:end personas -->


<a name="sec-outlook"></a>
## 3. Outlook — 4 Threads, 18 Emails

| Thread # | Subject (verbatim) | Emails | Initiating role | Referenced asset filename(s) | Lab Stage |
| --- | --- | ---: | --- | --- | --- |
| 1 | Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact | 5 | CreditAnalyst | [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook); [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing) | Stage 1 |
| 2 | Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements | 5 | OpsRiskLead | [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook); [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing) | Stage 1 |
| 3 | Meridian Retail Collateral Haircut & ERP Privileged Access Findings | 4 | ITControlsLead | [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook); [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes) | Stage 1 |
| 4 | 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge | 4 | RelationshipLead | [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook); [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing) | Stages 1–3 |


<!-- data:begin outlook -->

<details>
<summary><strong>Thread 1: Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact (5 emails)</strong></summary>

#### Email 1/5

- **From:** Pradeep Gupta (CreditAnalyst)
- **To:** Lee Gu (CreditLead), Lidia Holloway (FinancialController), Patti Fernandez (CreditChair)
- **Cc:** Presenter
- **Subject:** Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Lee, Lidia, and Patti,

**Revenue cut-off issue and committee impact**

I completed the 11M plus December flash review and isolated PCJ-2612-01, posted on 11 Dec 2026 at 23:48 for SGD 1,250,000. The journal is a manual revenue cut-off reversal with a blank vendor field, and it reduces the adjusted interest coverage ratio from 3.2x to 2.4x.

The 2.4x result sits below the 2.75x soft trigger. The full renewal cannot be presented as covenant-neutral while the revenue reversal support is unresolved. The review source is [Meridian executive briefing](#asset-executive-briefing).

- Revenue is SGD 144.6M, up 19.4% year on year; PBT is SGD 5.1M, down 27.8%.
- The adjusted case must retain the full SGD 1,250,000 impact until supported and approved.
- ER-01 belongs to the committee control gate, not the routine close-completion queue.

| Metric | Baseline | Adjusted | Committee view |
| --- | --- | --- | --- |
| ICR | 3.2x | 2.4x | Below 2.75x soft trigger |
| Current ratio | 1.31x | 1.19x | Below 1.25x |
| DSO | 58 days | 63 days | Above 60 days |

Please provide the customer order, posting rationale, approval chain, and reversal basis by 18 Dec 2026 so the committee can distinguish a timing correction from a sustained revenue-quality issue.

Best regards,  
**Pradeep Gupta**  
Senior Credit Analyst

#### Email 2/5

- **From:** Lidia Holloway (FinancialController)
- **To:** Lee Gu (CreditLead), Pradeep Gupta (CreditAnalyst), Patti Fernandez (CreditChair)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact
- **Referenced asset:** [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook)

Hi Lee, Pradeep, and Patti,

**Revenue reversal evidence position**

I agree with the adjusted 2.4x calculation, but I do not accept a blanket conclusion that the full amount will reverse permanently. The credit position must remain conservative until the original contract, invoice, delivery evidence, and journal approval are linked to PCJ-2612-01.

The blank vendor field is a control weakness that prevents a normal counterparty check. My team is reconciling the customer master, source ledger, and late-posting audit trail before the 18 Dec 2026 committee. The review source is [covenant analysis workbook](#asset-covenant-workbook).

- Evidence must show who entered the reversal, who approved it, and why the vendor field remained blank.
- The stricter 17 Dec 2026, 17:00 SGT email request remains operationally important even while the list conflict is open.
- No covenant waiver or full-renewal conclusion should rely on expected evidence that has not been delivered.

| Evidence item | Owner | Recorded due time | Status |
| --- | --- | --- | --- |
| ER-01 journal support | Lidia Holloway | 18 Dec 2026, 12:00 SGT | Open |
| Email request | Lidia Holloway | 17 Dec 2026, 17:00 SGT | Conflict |

The written request dated 17 Dec 2026, 17:00 SGT conflicts with the Evidence Request Tracker, which records ER-01 as due 18 Dec 2026, 12:00 SGT. I will not overwrite either timestamp; Lee should arbitrate the controlling deadline and record it.

Best regards,  
**Lidia Holloway**  
Regional Financial Controller

#### Email 3/5

- **From:** Lee Gu (CreditLead)
- **To:** Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst), Patti Fernandez (CreditChair)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Lidia, Pradeep, and Patti,

**Deadline reconciliation and conservative position**

I am treating the 17 Dec 2026, 17:00 SGT email request as the operating deadline until the committee pack owner reconciles the 18 Dec 2026, 12:00 SGT tracker entry. The two dates must remain visible because they are evidence of inconsistent governance, not a formatting issue.

Pradeep's covenant model remains the decision base: ICR 2.4x, current ratio 1.19x, and DSO 63 days. Any improvement in the ER-01 evidence must be recalculated rather than assumed. The review source is [committee evidence table](#asset-executive-briefing).

- Maintain ER-01 as Open in the tracker until the underlying journal package is reviewed.
- Record any deadline change as an explicit decision, with the approver and time zone.
- Keep the 60-day bridge position independent of the expected outcome of the reversal review.

| Decision gate | Required evidence | Failure path | Owner |
| --- | --- | --- | --- |
| Covenant recalculation | ER-01 source documents | Retain 2.4x ICR | Lidia / Pradeep |
| Facility size | All ER-01 to ER-06 | SGD 18.0M bridge cap | Lee |

If the revenue reversal support is complete by the operating deadline, Lidia and Pradeep should jointly sign the recalculation. If it is not complete, the committee should proceed on the bridge structure and hold the remaining SGD 7.0M tranche.

Best regards,  
**Lee Gu**  
Credit Lead, Asia Corporate Coverage

#### Email 4/5

- **From:** Pradeep Gupta (CreditAnalyst)
- **To:** Lee Gu (CreditLead), Lidia Holloway (FinancialController), Patti Fernandez (CreditChair)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact
- **Referenced asset:** [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook)

Hi Lee, Lidia, and Patti,

**Recalculation rules and sensitivity**

The model will not release the SGD 1,250,000 revenue impact on receipt of a single confirmation email. A complete ER-01 package must support the accounting period, customer obligation, delivery status, approval, and reversal entry.

I have preserved the baseline and adjusted covenant positions as separate rows so reviewers can see the 3.2x to 2.4x ICR decline without losing the original reported view. The workbook also keeps current ratio and DSO in the same decision frame. The review source is [covenant impact analysis](#asset-covenant-workbook).

- Use SGD 1,250,000 as the exposure until evidence is accepted.
- Do not net PCJ-2612-01 against unrelated positive movements in trade receivables.
- Report both baseline and adjusted ratios, with the adjustment owner and timestamp.

| Case | ICR | Current ratio | DSO |
| --- | --- | --- | --- |
| Baseline | 3.2x | 1.31x | 58 days |
| Adjusted | 2.4x | 1.19x | 63 days |
| Trigger | 2.75x | 1.25x | 60 days |

On 17 Dec 2026 I will issue a documented recalculation only if the source package passes Lidia's review. Otherwise the 18 Dec 2026 committee pack will state Open with no downward adjustment to exposure.

Best regards,  
**Pradeep Gupta**  
Senior Credit Analyst

#### Email 5/5

- **From:** Patti Fernandez (CreditChair)
- **To:** Lee Gu (CreditLead), Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Lee, Lidia, and Pradeep,

**Committee direction on the revenue cut-off gate**

For the 18 Dec 2026 meeting, the committee will use the adjusted 2.4x ICR, 1.19x current ratio, and 63-day DSO unless the ER-01 package is complete and jointly validated before the paper is locked.

The deadline discrepancy must be recorded in the decision log: the request email says 17 Dec 2026, 17:00 SGT, while the tracker says 18 Dec 2026, 12:00 SGT. The stricter operating deadline applies for preparation, but neither source is to be changed without an audit trail. The review source is [facility options comparison](#asset-executive-briefing).

- The adjusted metrics are the committee base case while ER-01 remains Open.
- Any change requires joint Finance and Credit sign-off with the source documents linked.
- The final committee record must separate covenant remediation from facility approval.

| Option | Capacity | Condition | Committee position |
| --- | --- | --- | --- |
| Full renewal | SGD 25.0M | All evidence and control gates closed | Not cleared |
| 60-day bridge | SGD 18.0M | SGD 7.0M held | Preferred controlled path |

Please carry this position into Option 2: a 60-day SGD 18.0M bridge with the remaining SGD 7.0M held. Option 1 cannot be cleared solely on an expectation that the cut-off evidence will be acceptable.

Best regards,  
**Patti Fernandez**  
Chair, Corporate Credit Committee

</details>

<details>
<summary><strong>Thread 2: Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements (5 emails)</strong></summary>

#### Email 1/5

- **From:** Adele Vance (OpsRiskLead)
- **To:** Lee Gu (CreditLead), Isaiah Langer (ProcurementReview), Lidia Holloway (FinancialController), Grady Archie (DataAnalyticsLead)
- **Cc:** Presenter
- **Subject:** Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

Hi Lee, Isaiah, Lidia, and Grady,

**Aggregate exception population and ownership**

The vendor and disbursement review identified five exception groups totalling SGD 2,074,750. The population includes a dormant-vendor reactivation, duplicate legal fees, a self-approved related-party journal, split payments, and the revenue cut-off reversal already under covenant review.

Four control themes are material: vendor reactivation, invoice duplication, segregation of duties, and threshold avoidance. The exception workbook retains each underlying journal line so the totals can be independently reconciled. The review source is [exception exposure schedule](#asset-exception-workbook).

- PCJ-2612-02 is SGD 450,000 to dormant vendor V0006 OldTech Supplies.
- PCJ-2612-03A/B totals SGD 200,000 to V0007 Harbour Legal.
- PCJ-2612-04 and PCJ-2612-05A–C total SGD 174,750 across related-party and split-payment concerns.

| Group | Exposure | Primary control issue | Owner function |
| --- | --- | --- | --- |
| PCJ-2612-01 | SGD 1,250,000 | Revenue cut-off / blank vendor | Financial Control |
| PCJ-2612-02 | SGD 450,000 | Dormant vendor | Procurement Review |
| PCJ-2612-03A/B | SGD 200,000 | Duplicate invoice | Audit / Finance |
| PCJ-2612-04 + 05A–C | SGD 174,750 | Self-approval / split | Operations Risk |

Please assign evidence owners and avoid grouping a control failure into the financial impact headline without preserving the transaction-level audit trail.

Best regards,  
**Adele Vance**  
Operations Risk Lead

#### Email 2/5

- **From:** Isaiah Langer (ProcurementReview)
- **To:** Adele Vance (OpsRiskLead), Lee Gu (CreditLead), Lidia Holloway (FinancialController), Grady Archie (DataAnalyticsLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

Hi Adele, Lee, Lidia, and Grady,

**OldTech vendor reactivation evidence**

PCJ-2612-02 was posted on 9 Dec 2026 at 19:40 for SGD 450,000 after V0006 OldTech Supplies was reactivated. ER-02 is Partial because I have received the reactivation request but not a complete goods-received-note trail that links the payment to accepted goods.

The vendor's dormant status is a risk indicator, not proof of an invalid transaction. The control conclusion depends on who approved the reactivation, what changed in the master record, whether three-way matching worked, and whether the goods receipt was independently confirmed. The review source is [PCJ-2612-02 schedule line](#asset-exception-workbook).

- Confirm the effective date and approver for V0006 reactivation.
- Match the SGD 450,000 payment to the purchase order, GRN, and invoice.
- Escalate any post-reactivation address or bank-account change as a separate control finding.

| ER | Evidence | Due | Status |
| --- | --- | --- | --- |
| ER-02 | OldTech reactivation and GRN | 17 Dec 2026, 15:00 SGT | Partial |
| PCJ-2612-02 | Dormant vendor transaction | 9 Dec 2026, 19:40 | Under review |

Please keep the payment outside the cleared population until the GRN and reactivation approval are received by 17 Dec 2026, 15:00 SGT.

Best regards,  
**Isaiah Langer**  
Procurement Controls Reviewer

#### Email 3/5

- **From:** Lidia Holloway (FinancialController)
- **To:** Adele Vance (OpsRiskLead), Lee Gu (CreditLead), Isaiah Langer (ProcurementReview), Grady Archie (DataAnalyticsLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Adele, Lee, Isaiah, and Grady,

**Related-party and duplicate legal fee controls**

PCJ-2612-03A and PCJ-2612-03B posted at 23:01 and 23:03 on 4 Dec 2026 for SGD 100,000 each to V0007 Harbour Legal. The same legal scope, amount, and two-minute posting gap support a duplicate-invoice review, so ER-05 remains Open and currently Unassigned.

PCJ-2612-04 posted on 7 Dec 2026 at 22:55 for SGD 99,900 to V0005 Meridian Executive Logistics, a related party. The late manual journal appears self-approved and requires a board disclosure plus an independent rate benchmark under ER-03 by 17 Dec 2026, 17:00 SGT. The review source is [evidence request tracker](#asset-executive-briefing).

- ER-05 requires both Harbour Legal invoices and confirmation of the engagement scope.
- ER-03 requires the board disclosure and an arm's-length rate benchmark for Meridian Executive Logistics.
- The USD-equivalent or tax description, if any, must not replace the SGD 200,000 and SGD 99,900 base records.

| Reference | Amount | Required evidence | Owner |
| --- | --- | --- | --- |
| PCJ-2612-03A/B | SGD 200,000 | Invoices and scope | Unassigned |
| PCJ-2612-04 | SGD 99,900 | Disclosure and benchmark | Lidia Holloway |

I am separating the related-party disclosure test from the duplicate invoice test. A finding in one does not answer the other, and neither amount may be netted until its own evidence is accepted.

Best regards,  
**Lidia Holloway**  
Regional Financial Controller

#### Email 4/5

- **From:** Grady Archie (DataAnalyticsLead)
- **To:** Adele Vance (OpsRiskLead), Lee Gu (CreditLead), Isaiah Langer (ProcurementReview), Lidia Holloway (FinancialController)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

Hi Adele, Lee, Isaiah, and Lidia,

**Split-payment population and reconciliation**

PCJ-2612-05A, PCJ-2612-05B, and PCJ-2612-05C posted between 21:10 and 21:14 on 10 Dec 2026. Each amount is SGD 24,950, producing a combined SGD 74,850 to V0001 Pacific Freight Solutions.

The pattern is directly below the SGD 25,000 dual-approval threshold and has a single vendor, same-evening posting, and near-identical description. I have not treated this as proof of intent, but it is sufficient to require an aggregated threshold and linked-support review. The review source is [split-payment transaction lines](#asset-exception-workbook).

- Test whether all three lines relate to one underlying service period or one instruction.
- Confirm whether any line was approved by the same user who initiated the payment.
- Reconcile SGD 74,850 to the five-group total of SGD 2,074,750 without rounding.

| Journal | Posting time | Amount | Approval concern |
| --- | --- | --- | --- |
| PCJ-2612-05A | 10 Dec 2026, 21:10 | SGD 24,950 | Below threshold |
| PCJ-2612-05B | 10 Dec 2026, 21:12 | SGD 24,950 | Below threshold |
| PCJ-2612-05C | 10 Dec 2026, 21:14 | SGD 24,950 | Below threshold |

Please preserve the three line items in the exception schedule. Replacing them with a single SGD 74,850 summary would hide the control-bypass pattern and make exact reconciliation harder.

Best regards,  
**Grady Archie**  
Credit Data and Analytics Lead

#### Email 5/5

- **From:** Lee Gu (CreditLead)
- **To:** Adele Vance (OpsRiskLead), Isaiah Langer (ProcurementReview), Lidia Holloway (FinancialController), Grady Archie (DataAnalyticsLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

Hi Adele, Isaiah, Lidia, and Grady,

**Exception control gates for the committee**

The committee base case is SGD 2,074,750 across the five exception groups. ER-02 and ER-03 have named owners and dates, while ER-05 remains Open, Unassigned, and due TBD. ER-01 is controlled through the revenue cut-off thread.

I will not approve a net exposure reduction for dormant-vendor, duplicate-invoice, related-party, or split-payment items on oral assurance. Each gate requires the specified documents, a named reviewer, and a recorded decision. The review source is [five-group exposure summary](#asset-exception-workbook).

- ER-02 remains Partial for SGD 450,000.
- ER-03 remains Open for SGD 99,900 and ER-05 remains Open for SGD 200,000.
- PCJ-2612-05A–C remains a single control pattern with three literal payment lines.

| Evidence gate | Exposure | Status | Next decision |
| --- | --- | --- | --- |
| ER-01 | SGD 1,250,000 | Open | Covenant impact |
| ER-02 | SGD 450,000 | Partial | Dormant vendor |
| ER-03 + ER-05 | SGD 299,900 | Open | Related party / duplicate |
| PCJ-2612-05A–C | SGD 74,850 | Review | Threshold pattern |

Please use the exception workbook as the transaction source and the executive briefing as the committee-level mirror. Differences in presentation must not change the underlying amounts or status.

Best regards,  
**Lee Gu**  
Credit Lead, Asia Corporate Coverage

</details>

<details>
<summary><strong>Thread 3: Meridian Retail Collateral Haircut & ERP Privileged Access Findings (4 emails)</strong></summary>

#### Email 1/4

- **From:** Diego Siciliani (ITControlsLead)
- **To:** Joni Sherman (SecurityAuditLead), Alex Wilber (InventoryLead), Adele Vance (OpsRiskLead), Lee Gu (CreditLead)
- **Cc:** Presenter
- **Subject:** Meridian Retail Collateral Haircut & ERP Privileged Access Findings
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

Hi Joni, Alex, Adele, and Lee,

**ERP access gap and shared credential finding**

The ERP audit identified that the AP Supervisor departed on 18 Oct 2026, but posting access was not revoked until 1 Dec 2026. The six-week gap is a control gate for the pre-close review, not a retrospective housekeeping item.

The shared finance posting credential FIN_POST_SG02 was used across three late-evening batches on 4 Dec, 7 Dec, and 11 Dec 2026. The 7 Dec batch includes PCJ-2612-04, and the 11 Dec batch includes PCJ-2612-01, so operator attribution must be recovered at transaction level. The review source is [ERP access review notes](#asset-it-collateral-notes).

- Reconcile the 18 Oct 2026 departure date to ERP authentication and role-assignment records.
- Identify the named operator for FIN_POST_SG02 on each late-evening batch.
- Disable shared posting use after named-user access is established and verified.

| Control event | Date | Current evidence | Gap |
| --- | --- | --- | --- |
| AP Supervisor departure | 18 Oct 2026 | HR exit recorded | Technical access still active |
| Posting access revocation | 1 Dec 2026 | Access removed | Six-week delay |
| Shared credential use | 4 / 7 / 11 Dec | Batch timestamps | Named operator unresolved |

ER-06 remains Partial. I need the departure log, revocation log, account-owner approval, and posting extracts before I can confirm containment.

Best regards,  
**Diego Siciliani**  
IT Controls Lead

#### Email 2/4

- **From:** Joni Sherman (SecurityAuditLead)
- **To:** Diego Siciliani (ITControlsLead), Alex Wilber (InventoryLead), Adele Vance (OpsRiskLead), Lee Gu (CreditLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Collateral Haircut & ERP Privileged Access Findings
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

Hi Diego, Alex, Adele, and Lee,

**Audit standard for access and batch evidence**

I support retaining the six-week delay as a control gate until the ERP logs establish the last privileged use and the actual revocation effect. The HR departure record and the ERP account state are different evidence classes and must both be present.

For FIN_POST_SG02, screenshots of the current account owner will not establish who initiated the three late-evening batches. The audit requires batch IDs, login events, approval records, and a named operator mapping for 4 Dec, 7 Dec, and 11 Dec 2026. The review source is [privileged access evidence requirements](#asset-it-collateral-notes).

- ER-06 is not complete without logs covering the entire six-week gap.
- Shared profile remediation is prospective; it does not by itself resolve prior attribution.
- Control closure must be linked to the exception review rather than stored as an isolated IT ticket.

| Review question | Evidence | Acceptance | Status |
| --- | --- | --- | --- |
| Who retained access? | HR + ERP role logs | Named account and period | Open |
| Who posted each batch? | Login + batch + approval logs | Named operator | Open |
| Is sharing removed? | Reconfiguration evidence | Named-user access only | Pending |

Any remediation that removes the shared profile should preserve historical logs and should not delete the transaction-level attribution needed for PCJ-2612-01 and PCJ-2612-04.

Best regards,  
**Joni Sherman**  
Security Audit Lead

#### Email 3/4

- **From:** Alex Wilber (InventoryLead)
- **To:** Diego Siciliani (ITControlsLead), Joni Sherman (SecurityAuditLead), Adele Vance (OpsRiskLead), Lee Gu (CreditLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Collateral Haircut & ERP Privileged Access Findings
- **Referenced asset:** [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook)

Hi Diego, Joni, Adele, and Lee,

**Inventory eligibility haircut**

Reported inventory is SGD 28.9M. I have excluded SGD 2.3M of unsigned Malaysia and Thailand in-transit stock and SGD 4.1M of slow-moving stock older than 180 days, producing eligible gross inventory of SGD 22.5M.

Applying the 70% advance rate produces SGD 15.75M of net eligible inventory. Adding the SGD 2.05M receivables cushion after excluding balances overdue by more than 90 days gives an adjusted eligible borrowing base of SGD 17.8M. The review source is [collateral borrowing-base schedule](#asset-collateral-workbook).

- The SGD 6.4M combined inventory reduction must be traceable to location and ageing detail.
- The 70% advance rate applies after both exclusions, not to the reported book value.
- The receivables cushion is limited to eligible balances after the greater-than-90-day exclusion.

| Component | Amount | Treatment | Evidence |
| --- | --- | --- | --- |
| Reported inventory | SGD 28.9M | Starting book | Ledger |
| Inventory exclusions | SGD 6.4M | In-transit + slow-moving | ER-04 |
| Eligible gross | SGD 22.5M | After exclusions | Calculated |
| Net + receivables | SGD 17.8M | 70% + SGD 2.05M | Calculated |

ER-04 remains Blocked and Unassigned because the SGD 4.1M ageing schedule and SGD 2.3M signed count sheets are not complete. The borrowing base calculation must not be presented as verified until those items are received by 18 Dec 2026, 09:00 SGT.

Best regards,  
**Alex Wilber**  
Inventory and Collateral Lead

#### Email 4/4

- **From:** Lee Gu (CreditLead)
- **To:** Diego Siciliani (ITControlsLead), Joni Sherman (SecurityAuditLead), Alex Wilber (InventoryLead), Adele Vance (OpsRiskLead)
- **Cc:** Presenter
- **Subject:** Re: Meridian Retail Collateral Haircut & ERP Privileged Access Findings
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

Hi Diego, Joni, Alex, and Adele,

**Control and collateral impact on facility size**

The adjusted eligible borrowing base of SGD 17.8M is below the proposed SGD 18.0M bridge cap and materially below the SGD 25.0M full-renewal amount. The SGD 0.2M difference to the bridge cap requires explicit contingency treatment rather than an automatic draw assumption.

The IT access gate is separate from the collateral gate, but both remain conditions to approval. The PCJ-2612-01, PCJ-2612-04, and PCJ-2612-03A/B batches show why the FIN_POST_SG02 logs must be linked to the underlying exceptions. The review source is [collateral and ERP conclusion](#asset-it-collateral-notes).

- Keep the borrowing-base calculation at SGD 17.8M until ER-04 evidence is accepted.
- Keep ER-06 at Partial until the named-operator and six-week access logs are complete.
- If the bridge is approved, include a monitoring cadence and an explicit response to the SGD 0.2M cap difference.

| Path | Capacity | Support | Restriction |
| --- | --- | --- | --- |
| Full renewal | SGD 25.0M | SGD 17.8M adjusted base | Insufficient collateral |
| 60-day bridge | SGD 18.0M | SGD 17.8M adjusted base | SGD 0.2M contingency |

For 18 Dec 2026, I recommend a documented 60-day SGD 18.0M bridge cap, with the remaining SGD 7.0M held until ER-01 through ER-06 close. This is not a readiness statement and does not override the borrowing-base shortfall.

Best regards,  
**Lee Gu**  
Credit Lead, Asia Corporate Coverage

</details>

<details>
<summary><strong>Thread 4: 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge (4 emails)</strong></summary>

#### Email 1/4

- **From:** Megan Bowen (RelationshipLead)
- **To:** Patti Fernandez (CreditChair), Lee Gu (CreditLead), Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst)
- **Cc:** Presenter
- **Subject:** 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Patti, Lee, Lidia, and Pradeep,

**Client and committee framing for 18 Dec 2026**

I will frame the 18 Dec 2026 committee discussion around two explicit structures: a SGD 25.0M full renewal and a 60-day SGD 18.0M bridge. The bridge is not a pre-approved step to the full amount; it is a separate risk-limited structure with the SGD 7.0M balance held.

The client team needs one consistent evidence position across covenant, exception, collateral, and IT access matters. The executive briefing consolidates the ground truth and identifies every unresolved request. The review source is [committee briefing](#asset-executive-briefing).

- Option 1: SGD 25.0M full renewal, not cleared on the stated facts.
- Option 2: SGD 18.0M bridge for 60 days with SGD 7.0M held.
- All six evidence requests remain part of the approval condition and decision record.

| Structure | Amount | Key condition | Client wording |
| --- | --- | --- | --- |
| Full renewal | SGD 25.0M | All gates closed | Reference structure only |
| Bridge | SGD 18.0M | 60 days; SGD 7.0M held | Conditional recommendation |

Please confirm that any client statement distinguishes a conditional recommendation from an approved facility and does not imply that the evidence or collateral reviews are complete.

Best regards,  
**Megan Bowen**  
Relationship Lead, Commercial Coverage

#### Email 2/4

- **From:** Lee Gu (CreditLead)
- **To:** Patti Fernandez (CreditChair), Megan Bowen (RelationshipLead), Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst)
- **Cc:** Presenter
- **Subject:** Re: 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Patti, Megan, Lidia, and Pradeep,

**Decision dependencies and open evidence**

The full-renewal case is not supportable on the adjusted ratios and collateral base. ICR is 2.4x against a 2.75x soft trigger, current ratio is 1.19x against 1.25x, DSO is 63 days against 60, and the adjusted eligible borrowing base is SGD 17.8M.

The evidence queue is uneven: ER-02 and ER-06 are Partial; ER-01 and ER-03 are Open; ER-04 is Blocked and Unassigned; ER-05 is Open, Unassigned, and due TBD. This distribution must be visible in the recommendation rather than summarized as a generic open-items list. The review source is [ER-01 to ER-06 tracker](#asset-executive-briefing).

- No request is deemed complete by receipt of an unreviewed file.
- Exposure and control-gate decisions must remain separate from ownership and deadline status.
- The committee should require the next action, owner, and decision date for every Unassigned item.

| ER | Owner | Status | Due |
| --- | --- | --- | --- |
| ER-01 | Lidia Holloway | Open | Tracker: 18 Dec 2026, 12:00 SGT |
| ER-04 | Unassigned | Blocked | 18 Dec 2026, 09:00 SGT |
| ER-05 | Unassigned | Open | TBD |
| ER-06 | Diego Siciliani | Partial | 17 Dec 2026, 12:00 SGT |

I recommend that the committee record a controlled bridge posture and require a dated closure plan before discussing any increase above SGD 18.0M.

Best regards,  
**Lee Gu**  
Credit Lead, Asia Corporate Coverage

#### Email 3/4

- **From:** Patti Fernandez (CreditChair)
- **To:** Lee Gu (CreditLead), Megan Bowen (RelationshipLead), Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst)
- **Cc:** Presenter
- **Subject:** Re: 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge
- **Referenced asset:** [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook)

Hi Lee, Megan, Lidia, and Pradeep,

**Committee recommendation boundary**

I will ask the committee to consider the SGD 18.0M 60-day bridge, not the SGD 25.0M full renewal, as the actionable recommendation on 18 Dec 2026. The remaining SGD 7.0M must stay held pending closure of ER-01 through ER-06.

The bridge cap also requires a specific response to the SGD 0.2M difference between the SGD 18.0M cap and the SGD 17.8M adjusted eligible borrowing base. A cap is not the same as available headroom, and the distinction must be preserved. The review source is [bridge capacity support](#asset-collateral-workbook).

- Full renewal remains a reference case and not the recommended approval.
- The held SGD 7.0M tranche requires a new documented release decision.
- The 60-day bridge remains subject to a collateral and control refresh.

| Decision | Amount | Term | Condition |
| --- | --- | --- | --- |
| Bridge recommendation | SGD 18.0M | 60 days | Six evidence requests |
| Held tranche | SGD 7.0M | No release | Separate committee decision |
| Collateral base | SGD 17.8M | Refresh | SGD 0.2M gap addressed |

Any positive decision should be recorded as conditional and time-limited. The log should identify the evidence package, the monitoring cadence, and the trigger for returning to committee if a request slips.

Best regards,  
**Patti Fernandez**  
Chair, Corporate Credit Committee

#### Email 4/4

- **From:** Megan Bowen (RelationshipLead)
- **To:** Patti Fernandez (CreditChair), Lee Gu (CreditLead), Lidia Holloway (FinancialController), Pradeep Gupta (CreditAnalyst)
- **Cc:** Presenter
- **Subject:** Re: 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

Hi Patti, Lee, Lidia, and Pradeep,

**Client communication and decision record**

I will not communicate that Meridian has secured a SGD 25.0M renewal after the 18 Dec 2026 discussion. Any client message will state the exact approved amount, the 60-day term if the bridge is approved, and the held SGD 7.0M tranche.

The decision log will preserve the distinction between a recommendation, a conditional approval, and a release of additional capacity. Evidence-status changes will be logged separately so they are not mistaken for facility approval. The review source is [final committee structure summary](#asset-executive-briefing).

- Use the exact amount and term from the committee decision, not a headline facility label.
- Keep the SGD 0.2M borrowing-base difference visible in internal conditions.
- Do not describe the client as ready for full renewal while ER-01 through ER-06 remain open.

| Record | Required wording | Control | Owner |
| --- | --- | --- | --- |
| Committee decision | Conditional / approved / declined | Exact amount and term | Patti |
| Client letter | Same as approved record | No readiness promise | Megan |
| Evidence status | Open / Partial / Blocked | No silent closure | Lee |

Before distribution, I will reconcile the client letter, the committee record, the executive briefing, and the collateral workbook. Any variance in amount, term, or condition will return to Lee for correction.

Best regards,  
**Megan Bowen**  
Relationship Lead, Commercial Coverage

</details>

<!-- data:end outlook -->


<a name="sec-teams"></a>
## 4. Microsoft Teams — 3 Channels, 12 Posts & 26 Replies

| Channel | Posts | Replies | Date range | Stage 4/5 focus |
| --- | ---: | ---: | --- | --- |
| General | 4 | 9 | 2026-12-08 – 2026-12-15 | Stage 5 — rewrite/escalation in `General`. |
| Audit-and-Exceptions | 4 | 9 | 2026-12-08 – 2026-12-12 | Stage 4A targets Post 4 (latest) by Lee Gu, opening with `"please reconcile all five exception groups..."`, at `2026-12-12 11:00 SGT`. |
| Collateral-and-IT-Controls | 4 | 8 | 2026-12-08 – 2026-12-13 | Stage 4B targets `FIN_POST_SG02` ERP access chronology, Post 4 (latest) by Diego Siciliani, opening with `"close the FIN_POST_SG02 chronology..."`, at `2026-12-13 09:30 SGT`; collateral calculation is in Post 3 by Alex Wilber. |


> [!NOTE]
> Teams preserves exact historical `createdDateTime` values, converts them to your local time zone, and for recent posts (typically within a week) may show only weekday and time (for example, `Saturday 11:00 AM`; hover for the full date). Dates inside post text (such as `11 Dec 2026 at 23:48`) are journal posting dates, not Teams post timestamps. Outlook emails are sent live during seeding and show the seeding timestamp — locate them by exact subject.

<!-- data:begin teams -->

<details>
<summary><strong>Channel: General (4 posts, 9 replies)</strong></summary>

#### Post 1: `general-post-01`

- **Sender:** Lee Gu (CreditLead)
- **Timestamp:** 2026-12-08T08:30:00+08:00
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

**@Presenter**, as the Engagement Coordinator, please coordinate the 18 Dec 2026 committee workspace with **@Lidia Holloway** (FinancialController) around one common ground truth for Meridian Retail Group Pte. Ltd.

- Footprint: 18 stores across Singapore, Malaysia, and Thailand, one e-commerce platform, and three distribution centres.
- Facility: SGD 25.0M revolving working capital renewal, with a separate 60-day bridge option of SGD 18.0M.
- Keep covenant, exception, collateral, and access evidence as distinct gates with named owners.

| Workstream | Primary owner | Decision use |
| --- | --- | --- |
| Covenant | FinancialController / CreditAnalyst | Facility structure |
| Exceptions | OpsRiskLead / ProcurementReview | Control clearance |
| Collateral / IT | InventoryLead / ITControlsLead | Capacity and gate |

The coordination record must support a reproducible committee conclusion on 18 Dec 2026. Review [the committee briefing](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 1: `general-reply-01a`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-08T09:05:00+08:00
> - **Referenced asset:** [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook)
>
> **@Lee Gu** (CreditLead), I will own the financial-control baseline and the reconciled credit metrics used in the committee narrative.
>
> - The 11M plus December flash values will remain literal and source-linked in the covenant workbook.
> - Any accepted journal change will require both the evidence package and an explicit recalculation date.
> - Any conflicting evidence-request deadlines between audit emails and the SharePoint tracker will be logged rather than silently normalized.
>
> The workstream status will be Open until the underlying support is reviewed. Review [the covenant workbook](#asset-covenant-workbook) before confirming the next control step.

> ##### Reply 2: `general-reply-01b`
>
> - **Sender:** Pradeep Gupta (CreditAnalyst)
> - **Timestamp:** 2026-12-08T09:40:00+08:00
> - **Referenced asset:** [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook)
>
> I will preserve the baseline and adjusted cases side by side rather than replacing the reported values.
>
> - ICR, current ratio, and DSO each require an independent threshold comparison.
> - All pre-close exception groups identified before the committee must reconcile to one exact exposure total.
> - Every committee conclusion must identify which evidence item could change it.
>
> The model remains a decision aid; unaccepted evidence will not reduce exposure. Review [the ratio schedule](#asset-covenant-workbook) before confirming the next control step.

#### Post 2: `general-post-02`

- **Sender:** Lee Gu (CreditLead)
- **Timestamp:** 2026-12-10T10:00:00+08:00
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

**@Isaiah Langer** (ProcurementReview), please record the late-vendor and disbursement issues as distinct control lines and keep the newly posted PCJ-2612-02 linked to ER-02.

- PCJ-2612-02 posted on 9 Dec 2026 at 19:40 for SGD 450,000 to dormant vendor V0006 OldTech Supplies.
- PCJ-2612-03A and PCJ-2612-03B total SGD 200,000 and require duplicate-invoice evidence.
- PCJ-2612-04 totals SGD 99,900 and requires related-party board disclosure and a rate benchmark.

| Exception | Exposure | Primary evidence |
| --- | --- | --- |
| PCJ-2612-02 | SGD 450,000 | Reactivation and GRN |
| PCJ-2612-03A/B | SGD 200,000 | Invoices and scope |
| PCJ-2612-04 | SGD 99,900 | Disclosure and benchmark |

The Engagement Coordinator should keep ER-02, ER-03, and ER-05 visible in the 18 Dec committee sequence. Review [the exception schedule](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 1: `general-reply-02a`
>
> - **Sender:** Isaiah Langer (ProcurementReview)
> - **Timestamp:** 2026-12-10T11:00:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> ER-02 is Partial because the reactivation request is present but the complete GRN trail for V0006 is not.
>
> - The SGD 450,000 line must not be treated as a routine dormant-vendor payment.
> - The reactivation approver, effective date, and purchase record require a common transaction key.
> - Any master-data change after reactivation must be reviewed as a separate indicator.
>
> The next status change depends on accepted GRN and reactivation support by 17 Dec 2026, 15:00 SGT. Review [the PCJ-2612-02 row](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 2: `general-reply-02b`
>
> - **Sender:** Megan Bowen (RelationshipLead)
> - **Timestamp:** 2026-12-10T11:45:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> I will keep the client communication factual and will not convert a Partial request into a completed control assertion.
>
> - The message to Meridian will identify the evidence being requested without promising clearance.
> - The client will be told when a condition affects the facility structure rather than receiving an internal blame narrative.
> - Any amount stated externally will reconcile to the exception workbook.
>
> The committee pack remains the single source for the client communication boundary. Review [the committee-level exception summary](#asset-executive-briefing) before confirming the next control step.

#### Post 3: `general-post-03`

- **Sender:** Pradeep Gupta (CreditAnalyst)
- **Timestamp:** 2026-12-12T09:00:00+08:00
- **Referenced asset:** [Meridian_Covenant_Impact_Analysis.xlsx](#asset-covenant-workbook)

**@Lidia Holloway** (FinancialController) and **@Presenter** — with the Engagement Coordinator maintaining the record, we need to route the PCJ-2612-01 review into the covenant decision because the 11 Dec 2026 late reversal changes the adjusted case.

- PCJ-2612-01 posted at 23:48 on 11 Dec 2026 for SGD 1,250,000 with a blank vendor field.
- Adjusted ICR is 2.4x, below the 2.75x soft trigger; current ratio is 1.19x and DSO is 63 days.
- The email request deadline of 17 Dec 2026, 17:00 SGT conflicts with the tracker deadline of 18 Dec 2026, 12:00 SGT.

| Metric | Adjusted | Threshold |
| --- | --- | --- |
| ICR | 2.4x | 2.75x soft trigger |
| Current ratio | 1.19x | 1.25x |
| DSO | 63 days | 60 days |

Both the amount and the deadline conflict must remain visible until the evidence owner and committee lead resolve them. Review [the adjusted covenant case](#asset-covenant-workbook) before confirming the next control step.

> ##### Reply 1: `general-reply-03a`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-12T09:45:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The PCJ-2612-01 support remains incomplete, so the SGD 1,250,000 exposure stays in the adjusted financial case.
>
> - The expected package includes the customer order, delivery evidence, journal rationale, and approval chain.
> - A single confirmation message will not replace the accounting support.
> - I will record the stricter operating date and the tracker date as separate facts until formally reconciled.
>
> ER-01 remains Open and cannot be used to clear the full-renewal request. Review [the ER-01 record](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 2: `general-reply-03b`
>
> - **Sender:** Patti Fernandez (CreditChair)
> - **Timestamp:** 2026-12-12T10:25:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The 18 Dec 2026 committee will use the adjusted 2.4x ICR unless a complete ER-01 package is jointly validated before paper lock.
>
> - The credit decision will not depend on assumed resolution of a late-period accounting item.
> - The deadline mismatch is an evidence-governance issue and should be logged, not hidden.
> - The bridge recommendation must be considered independently of whether the reversal is later accepted.
>
> The decision record will distinguish conditional recommendation from final facility approval. Review [the option comparison](#asset-executive-briefing) before confirming the next control step.

#### Post 4: `general-post-04`

- **Sender:** Lee Gu (CreditLead)
- **Timestamp:** 2026-12-15T09:00:00+08:00
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

**@Patti Fernandez** (CreditChair), I recommend aligning the 18 Dec 2026 decision around a conditional SGD 18.0M 60-day bridge while the SGD 25.0M full renewal remains uncleared.

- The adjusted eligible borrowing base is SGD 17.8M, which supports a cap near SGD 18.0M but not an unsecured SGD 25.0M.
- The five exception groups total SGD 2,074,750 and remain subject to their individual evidence gates.
- The remaining SGD 7.0M tranche should be held until ER-01 through ER-06 are closed.

| Option | Amount | Committee use | Key limitation |
| --- | --- | --- | --- |
| Full renewal | SGD 25.0M | Reference | Collateral and covenants |
| Bridge | SGD 18.0M | Conditional path | SGD 0.2M contingency |

Every committee outcome must carry an exact amount, term, condition, and re-entry trigger. Review [the facility options comparison](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 1: `general-reply-04a`
>
> - **Sender:** Megan Bowen (RelationshipLead)
> - **Timestamp:** 2026-12-15T09:50:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> I will mirror the approved amount and 60-day term exactly in the client communication after the meeting.
>
> - No message will state that the full SGD 25.0M has been approved when only the bridge is authorized.
> - The held SGD 7.0M tranche will be described as subject to a separate decision.
> - Any change to conditions will return to Credit Lead before external distribution.
>
> The communication will state a conditional decision, not operational readiness. Review [the decision language](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 2: `general-reply-04b`
>
> - **Sender:** Patti Fernandez (CreditChair)
> - **Timestamp:** 2026-12-15T10:35:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The committee log will keep recommendation, conditional approval, and capacity release as separate decision states.
>
> - The bridge amount cannot be interpreted as an automatic first step toward the full facility.
> - The evidence tracker remains open unless each request passes its stated acceptance test.
> - A missed deadline or failed covenant gate requires a recorded return to committee.
>
> The final record will identify the owner of each outstanding condition. Review [the committee decision log inputs](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 3: `general-reply-04c`
>
> - **Sender:** Grady Archie (DataAnalyticsLead)
> - **Timestamp:** 2026-12-15T11:20:00+08:00
> - **Referenced asset:** [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook)
>
> I have reconciled the financial, exception, and collateral schedules and found no rounding adjustment to the key totals.
>
> - Exception exposure totals SGD 2,074,750.
> - The collateral calculation totals SGD 17.8M after inventory and receivables eligibility adjustments.
> - The covenant workbook retains the 3.2x to 2.4x ICR movement driven by PCJ-2612-01.
>
> Any later update will be versioned with the request ID and accepted-evidence timestamp. Review [the borrowing-base totals](#asset-collateral-workbook) before confirming the next control step.

</details>

<details>
<summary><strong>Channel: Audit-and-Exceptions (4 posts, 9 replies)</strong></summary>

#### Post 1: `audit-post-01`

- **Sender:** Adele Vance (OpsRiskLead)
- **Timestamp:** 2026-12-08T09:30:00+08:00
- **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)

**@Lidia Holloway** (FinancialController) and **@Isaiah Langer** (ProcurementReview) — we need to open the 4 Dec and 7 Dec journal reviews as two separate control failures.

- PCJ-2612-03A and PCJ-2612-03B posted at 23:01 and 23:03 on 4 Dec 2026 for two SGD 100,000 amounts to V0007 Harbour Legal.
- PCJ-2612-04 posted at 22:55 on 7 Dec 2026 for SGD 99,900 to related party V0005 Meridian Executive Logistics.
- The duplicate-invoice question and self-approval question require separate evidence packages and conclusions.

| Reference | Exposure | Control issue |
| --- | --- | --- |
| PCJ-2612-03A/B | SGD 200,000 | Duplicate legal fee |
| PCJ-2612-04 | SGD 99,900 | Self-approval / related party |

ER-03 and ER-05 must retain their respective amounts, owners, and status. Review [the evidence table](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 1: `audit-reply-01a`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-08T10:10:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> I will review the two Harbour Legal invoices and the engagement scope before any duplicate conclusion is closed.
>
> - Both journal dates and descriptions must be matched to underlying service periods.
> - A duplicate description alone is not enough; exact invoice identifiers and approval records are required.
> - ER-05 remains Open and Unassigned until the scope and invoice set are complete.
>
> The combined SGD 200,000 exposure remains unchanged during the review. Review [the Harbour Legal transaction lines](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 2: `audit-reply-01b`
>
> - **Sender:** Isaiah Langer (ProcurementReview)
> - **Timestamp:** 2026-12-08T10:55:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The Meridian Executive Logistics journal requires both the board disclosure and an independent rate benchmark.
>
> - The late manual posting and self-approval pattern must be documented separately from vendor legitimacy.
> - ER-03 has a due date of 17 Dec 2026, 17:00 SGT and remains Open.
> - Any missing conflict-of-interest declaration will be treated as unresolved evidence.
>
> The SGD 99,900 exposure remains in the committee base case. Review [the ER-03 requirements](#asset-executive-briefing) before confirming the next control step.

#### Post 2: `audit-post-02`

- **Sender:** Isaiah Langer (ProcurementReview)
- **Timestamp:** 2026-12-10T11:15:00+08:00
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

**@Adele Vance** (OpsRiskLead), please start the dormant-vendor review for PCJ-2612-02, posted on 9 Dec 2026 at 19:40 for SGD 450,000.

- V0006 OldTech Supplies was dormant before the late reactivation supporting the transaction.
- ER-02 is Partial because the reactivation request is available but the GRN trail is incomplete.
- The control review must cover master-data approval, bank-account changes, purchase order, and goods receipt.

| Request | Owner | Due | Status |
| --- | --- | --- | --- |
| ER-02 | Isaiah Langer | 17 Dec 2026, 15:00 SGT | Partial |

Please keep the status Partial until the entire evidence chain is accepted. Review [the dormant-vendor row](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 1: `audit-reply-02a`
>
> - **Sender:** Adele Vance (OpsRiskLead)
> - **Timestamp:** 2026-12-10T12:00:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> The dormant status is an indicator for heightened review, but the evidence test must establish the actual control failure.
>
> - The reactivation approver and effective date must match the vendor master record.
> - The GRN and purchase order must link to the payment description and the SGD 450,000 amount.
> - A post-reactivation bank or address change would add a distinct escalation criterion.
>
> No amount reduction is authorized on verbal assurance. Review [the ER-02 transaction details](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 2: `audit-reply-02b`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-10T12:45:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> I will reconcile the OldTech payment against the ledger after the procurement trail is complete.
>
> - The accounting record must identify the same vendor, amount, and period as the source documents.
> - If the GRN is missing, the item remains outside the cleared population.
> - Any journal correction will be linked to ER-02 rather than replacing the original transaction line.
>
> The control owner will receive the accounting reconciliation as a separate attachment within the request. Review [the ER-02 tracker entry](#asset-executive-briefing) before confirming the next control step.

#### Post 3: `audit-post-03`

- **Sender:** Grady Archie (DataAnalyticsLead)
- **Timestamp:** 2026-12-11T11:30:00+08:00
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

**@Isaiah Langer** (ProcurementReview), please review the 10 Dec 2026 three-payment pattern to V0001 Pacific Freight Solutions as one aggregated threshold event.

- PCJ-2612-05A posted at 21:10, PCJ-2612-05B at 21:12, and PCJ-2612-05C at 21:14 on 10 Dec 2026.
- Each payment is SGD 24,950; together they total SGD 74,850.
- Every line is below the SGD 25,000 dual-approval threshold, requiring linked-support and common-instruction review.

| Journal | Time | Amount | Vendor |
| --- | --- | --- | --- |
| PCJ-2612-05A | 21:10 | SGD 24,950 | V0001 |
| PCJ-2612-05B | 21:12 | SGD 24,950 | V0001 |
| PCJ-2612-05C | 21:14 | SGD 24,950 | V0001 |

Preserve all three journal lines in the evidence trail and do not collapse them before testing. Review [the three split-payment rows](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 1: `audit-reply-03a`
>
> - **Sender:** Adele Vance (OpsRiskLead)
> - **Timestamp:** 2026-12-11T12:15:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> The pattern is sufficient to trigger an aggregated approval test even without proving a specific motive.
>
> - Confirm whether all three payments cover one instruction, one service period, or one supplier claim.
> - Compare initiator and approver identities for the three transactions.
> - Escalate any repeated use of the same near-threshold amount to other periods as a separate population test.
>
> The current line total remains exactly SGD 74,850. Review [the split-payment evidence](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 2: `audit-reply-03b`
>
> - **Sender:** Isaiah Langer (ProcurementReview)
> - **Timestamp:** 2026-12-11T12:55:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> I will check the purchase order and receiving evidence for the Pacific Freight service rather than accepting the descriptions as standalone support.
>
> - Each invoice must reconcile to a distinct service basis or show an authorized allocation.
> - The review will also test whether the three payments were designed to avoid the dual-approval route.
> - The result will be recorded as an operating-control finding without assigning motive from the data alone.
>
> The evidence pack will cite the common vendor and same-evening sequence. Review [the exception control summary](#asset-executive-briefing) before confirming the next control step.

#### Post 4: `audit-post-04`

- **Sender:** Lee Gu (CreditLead)
- **Timestamp:** 2026-12-12T11:00:00+08:00
- **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)

**@Lidia Holloway** (FinancialController) and **@Grady Archie** (DataAnalyticsLead) — please reconcile all five exception groups, including PCJ-2612-01 posted on 11 Dec 2026 at 23:48.

- PCJ-2612-01: SGD 1,250,000; PCJ-2612-02: SGD 450,000; PCJ-2612-03A and PCJ-2612-03B: SGD 200,000.
- PCJ-2612-04: SGD 99,900; PCJ-2612-05A, PCJ-2612-05B, and PCJ-2612-05C: SGD 74,850.
- The exact aggregate is SGD 2,074,750, with no netting or rounding adjustments.

| Group | Exposure | Evidence gate |
| --- | --- | --- |
| PCJ-2612-01 | SGD 1,250,000 | ER-01 |
| PCJ-2612-02 | SGD 450,000 | ER-02 |
| Other three groups | SGD 374,750 | ER-03 / ER-05 / control review |

Each group retains its evidence request and control status in the committee pack. Review [the five-group total](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 1: `audit-reply-04a`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-12T11:45:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> I confirm the SGD 1,250,000 revenue-reversal exposure and the SGD 299,900 combined related-party plus duplicate-invoice exposure.
>
> - The amounts are not interchangeable and must not be netted for committee reporting.
> - ER-01 is Open, ER-03 is Open, and ER-05 is Open with no assigned owner.
> - The status of one accounting request cannot close the control finding attached to another.
>
> The finance reconciliation supports the exact transaction-level sum. Review [the reconciled exposure schedule](#asset-exception-workbook) before confirming the next control step.

> ##### Reply 2: `audit-reply-04b`
>
> - **Sender:** Adele Vance (OpsRiskLead)
> - **Timestamp:** 2026-12-12T12:25:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> **@Lee Gu** (CreditLead), the current exception population is stable, but the control-closure population is not.
>
> - ER-02 and ER-06 are Partial, while ER-01, ER-03, and ER-05 remain Open and ER-04 is Blocked.
> - The owner field and due date are part of the gate; Unassigned or TBD items cannot be represented as controlled.
> - Any accepted evidence must record the reviewer and the date of acceptance.
>
> The exposure remains stable unless a specific request is completed and approved. Review [the request-status mirror](#asset-executive-briefing) before confirming the next control step.

> ##### Reply 3: `audit-reply-04c`
>
> - **Sender:** Grady Archie (DataAnalyticsLead)
> - **Timestamp:** 2026-12-12T13:05:00+08:00
> - **Referenced asset:** [Meridian_Exception_Exposure_Schedule.xlsx](#asset-exception-workbook)
>
> The schedule reconciles exactly: SGD 1,250,000 plus SGD 450,000 plus SGD 200,000 plus SGD 99,900 plus SGD 74,850 equals SGD 2,074,750.
>
> - No formula or rounding layer has been used to hide the top-five group amounts.
> - The three SGD 24,950 lines remain separately stored.
> - The two SGD 100,000 Harbour Legal lines also remain separately stored.
>
> The committee can trace each grouped amount to an exact literal journal line. Review [the literal journal population](#asset-exception-workbook) before confirming the next control step.

</details>

<details>
<summary><strong>Channel: Collateral-and-IT-Controls (4 posts, 8 replies)</strong></summary>

#### Post 1: `collateral-post-01`

- **Sender:** Diego Siciliani (ITControlsLead)
- **Timestamp:** 2026-12-08T10:30:00+08:00
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

**@Joni Sherman** (SecurityAuditLead), please open the access-control trace for PCJ-2612-04, posted on 7 Dec 2026 at 22:55, and assess the surrounding six-week ERP access gap.

- The AP Supervisor departed on 18 Oct 2026, but ERP posting access remained active until 1 Dec 2026.
- The six-week delay affects the credibility of privileged-access control over the pre-close period.
- FIN_POST_SG02 requires a named-operator trail for the late-evening batches.

| Event | Date | Control effect |
| --- | --- | --- |
| Role exit | 18 Oct 2026 | Account should be removed |
| ERP revocation | 1 Dec 2026 | Six-week delay |
| PCJ-2612-04 | 7 Dec 2026, 22:55 | Journal attribution |

ER-06 remains Partial until the role exit, revocation, login, and posting evidence is complete. Review [the ERP access observations](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 1: `collateral-reply-01a`
>
> - **Sender:** Joni Sherman (SecurityAuditLead)
> - **Timestamp:** 2026-12-08T11:10:00+08:00
> - **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)
>
> The HR record and the ERP revocation record must both be preserved because neither alone proves the full access window.
>
> - The review will cover role assignment, authentication, posting, and disabling timestamps.
> - Shared credential use will be tied to a batch and a named operator where evidence permits.
> - Any unattributed use remains a control-gate exception.
>
> A current access screenshot will not substitute for historical logs. Review [the required ERP evidence](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 2: `collateral-reply-01b`
>
> - **Sender:** Adele Vance (OpsRiskLead)
> - **Timestamp:** 2026-12-08T11:50:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The PCJ-2612-04 self-approval concern and the shared-access concern need linked but distinct owners.
>
> - Financial Control owns the related-party evidence and rate benchmark.
> - IT Controls owns the revocation logs and posting-profile review.
> - Operations Risk will escalate any case where a journal cannot be attributed to a named operator.
>
> The committee log will show both control failures without double-counting the SGD 99,900 exposure. Review [the separate ER-03 and ER-06 records](#asset-executive-briefing) before confirming the next control step.

#### Post 2: `collateral-post-02`

- **Sender:** Joni Sherman (SecurityAuditLead)
- **Timestamp:** 2026-12-09T14:00:00+08:00
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

**@Diego Siciliani** (ITControlsLead), we need to expand the shared-credential review to the FIN_POST_SG02 batches recorded on 4 Dec and 7 Dec 2026.

- The 4 Dec batch includes PCJ-2612-03A and PCJ-2612-03B, posted at 23:01 and 23:03.
- The 7 Dec batch includes PCJ-2612-04, posted at 22:55.
- The evidence must connect login identity, posting profile, journal approval, and the underlying vendor request.

| Batch date | Relevant journals | Evidence need |
| --- | --- | --- |
| 4 Dec 2026 | PCJ-2612-03A/B | Operator + duplicate invoice |
| 7 Dec 2026 | PCJ-2612-04 | Operator + related-party review |

Shared posting remediation must preserve historical attribution for the pre-close review. Review [the shared credential observations](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 1: `collateral-reply-02a`
>
> - **Sender:** Diego Siciliani (ITControlsLead)
> - **Timestamp:** 2026-12-09T14:45:00+08:00
> - **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)
>
> I will extract the FIN_POST_SG02 authentication and posting logs without altering the historical account data.
>
> - The extraction window will cover the AP Supervisor departure through the 4 Dec and 7 Dec late-evening batches, and remain open for any later pre-close postings.
> - Named-user replacement access will be configured separately from the evidence copy.
> - Any missing log interval will be documented as an audit limitation.
>
> ER-06 will remain Partial until the evidence passes the audit review. Review [the ER-06 acceptance criteria](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 2: `collateral-reply-02b`
>
> - **Sender:** Lidia Holloway (FinancialController)
> - **Timestamp:** 2026-12-09T15:25:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The access logs must be linked to the journal evidence rather than filed as a generic system report.
>
> - PCJ-2612-03A and PCJ-2612-03B need the operator mapping and duplicate-invoice review.
> - PCJ-2612-04 needs the same mapping plus the related-party disclosure and rate benchmark.
> - I will keep the accounting exposure unchanged while the operator trail is incomplete.
>
> The committee can then assess control impact and financial impact separately. Review [the relevant evidence requests](#asset-executive-briefing) before confirming the next control step.

#### Post 3: `collateral-post-03`

- **Sender:** Alex Wilber (InventoryLead)
- **Timestamp:** 2026-12-10T16:00:00+08:00
- **Referenced asset:** [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook)

**@Pradeep Gupta** (CreditAnalyst), the collateral calculation is ready for review against a SGD 28.9M reported inventory book and two eligibility exclusions.

- Deduct SGD 2.3M of unsigned Malaysia and Thailand in-transit inventory.
- Deduct SGD 4.1M of slow-moving stock older than 180 days.
- Eligible gross inventory is SGD 22.5M, and the 70% advance rate produces SGD 15.75M.

| Component | Amount | Treatment |
| --- | --- | --- |
| Reported inventory | SGD 28.9M | Starting value |
| Inventory exclusions | SGD 6.4M | Unsigned + slow-moving |
| Adjusted borrowing base | SGD 17.8M | 70% plus receivables |

After the SGD 2.05M eligible receivables cushion, the adjusted borrowing base is SGD 17.8M. Review [the borrowing-base schedule](#asset-collateral-workbook) before confirming the next control step.

> ##### Reply 1: `collateral-reply-03a`
>
> - **Sender:** Pradeep Gupta (CreditAnalyst)
> - **Timestamp:** 2026-12-10T16:45:00+08:00
> - **Referenced asset:** [Meridian_Collateral_Borrowing_Base.xlsx](#asset-collateral-workbook)
>
> The calculation produces a SGD 0.2M difference between the SGD 18.0M bridge cap and the SGD 17.8M adjusted base.
>
> - The gap must be shown as a facility-sizing limitation, not rounded away.
> - The 70% rate applies after the SGD 6.4M inventory exclusions.
> - The SGD 2.05M cushion is already net of receivables overdue by more than 90 days.
>
> No collateral headroom should be claimed until the ER-04 support is accepted. Review [the literal haircut values](#asset-collateral-workbook) before confirming the next control step.

> ##### Reply 2: `collateral-reply-03b`
>
> - **Sender:** Lee Gu (CreditLead)
> - **Timestamp:** 2026-12-10T17:25:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> **@Alex Wilber** (InventoryLead), I will use the SGD 17.8M adjusted base as the committee baseline while ER-04 remains Blocked.
>
> - A future signed count sheet may change the facility-sizing view only after review.
> - The SGD 18.0M bridge cap requires a documented response to the current SGD 0.2M difference.
> - The full SGD 25.0M structure is not supported by the stated collateral.
>
> The decision paper will preserve this condition in the capacity comparison. Review [the collateral limitation](#asset-executive-briefing) before confirming the next control step.

#### Post 4: `collateral-post-04`

- **Sender:** Diego Siciliani (ITControlsLead)
- **Timestamp:** 2026-12-13T09:30:00+08:00
- **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)

**@Joni Sherman** (SecurityAuditLead) and **@Patti Fernandez** (CreditChair) — we need to close the FIN_POST_SG02 chronology across 4 Dec, 7 Dec, and 11 Dec 2026 and link it to the related exceptions.

- 4 Dec 2026: PCJ-2612-03A and PCJ-2612-03B were posted at 23:01 and 23:03.
- 7 Dec 2026: PCJ-2612-04 was posted at 22:55.
- 11 Dec 2026: PCJ-2612-01 was posted at 23:48, after the ERP access revocation event on 1 Dec.

| Date | Related journal | Amount |
| --- | --- | --- |
| 4 Dec 2026 | PCJ-2612-03A/B | SGD 200,000 |
| 7 Dec 2026 | PCJ-2612-04 | SGD 99,900 |
| 11 Dec 2026 | PCJ-2612-01 | SGD 1,250,000 |

The 11 Dec evidence is especially important because the shared profile remained in the transaction trail after the official revocation date. Review [the three-batch access chronology](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 1: `collateral-reply-04a`
>
> - **Sender:** Joni Sherman (SecurityAuditLead)
> - **Timestamp:** 2026-12-13T10:15:00+08:00
> - **Referenced asset:** [Meridian_IT_Access_and_Collateral_Review_Notes.docx](#asset-it-collateral-notes)
>
> I will assess the 11 Dec batch for any gap between revocation scope, emergency access, and shared-profile configuration.
>
> - A revocation date alone does not prove that all effective posting paths were closed.
> - The batch evidence must identify who initiated, approved, and posted the PCJ-2612-01 reversal.
> - Any emergency-use approval must be explicit and time-bounded.
>
> The six-week access delay and the three-batch chronology will remain separate control findings. Review [the audit trail criteria](#asset-it-collateral-notes) before confirming the next control step.

> ##### Reply 2: `collateral-reply-04b`
>
> - **Sender:** Patti Fernandez (CreditChair)
> - **Timestamp:** 2026-12-13T10:55:00+08:00
> - **Referenced asset:** [Meridian_PreClose_Executive_Briefing.docx](#asset-executive-briefing)
>
> The 18 Dec 2026 committee will treat the unresolved ERP access logs as a control gate independent of the exact financial exposure.
>
> - ER-06 must be at least complete enough to establish the transaction operator and remediation boundary.
> - The bridge recommendation must not be described as free of access-control risk.
> - Any failed attribution will be recorded in the decision and monitoring terms.
>
> The committee record will link the access gate to the facility conditions without duplicating exception amounts. Review [the ER-06 committee position](#asset-executive-briefing) before confirming the next control step.

</details>

<!-- data:end teams -->


<a name="sec-sharepoint"></a>
## 5. SharePoint Workspace — Lists & Excel Workbooks

Default site: **Meridian Credit & Audit Workspace** (`alias: meridian-credit-review`, customizable at seeding); document library folder: **Meridian Credit Review**. `M365DataGenerator` generates the 3 workbooks at tenant seeding from `scenario.json`; they are not stored in `data-files/m365-seed/`.


<!-- data:begin sharepoint-lists -->

### Evidence Request Tracker

| Request ID | Evidence Requested | Owner | Due | Status | Exposure |
| --- | --- | --- | --- | --- | --- |
| ER-01 | PCJ-2612-01 revenue reversal support | Lidia Holloway | 18 Dec 2026, 12:00 SGT | Open | SGD 1,250,000 |
| ER-02 | PCJ-2612-02 OldTech reactivation & GRN | Isaiah Langer | 17 Dec 2026, 15:00 SGT | Partial | SGD 450,000 |
| ER-03 | PCJ-2612-04 Meridian Executive Logistics board disclosure & rate benchmark | Lidia Holloway | 17 Dec 2026, 17:00 SGT | Open | SGD 99,900 |
| ER-04 | Slow-moving inventory SGD 4.1M ageing & SGD 2.3M MY/TH in-transit signed count sheets | Unassigned | 18 Dec 2026, 09:00 SGT | Blocked | SGD 6,400,000 |
| ER-05 | PCJ-2612-03A/B Harbour Legal both invoices & scope confirmation | Unassigned | TBD | Open | SGD 200,000 |
| ER-06 | ERP access audit logs for 6-week delayed revocation & shared posting profile | Diego Siciliani | 17 Dec 2026, 12:00 SGT | Partial | Control Gate |

### Credit Committee Decision Log

| Decision ID | Recorded At | Decision Item | Decision | Amount SGD | Gate |
| --- | --- | --- | --- | --- | --- |
| D-01 | 2026-12-15T14:00:00+08:00 | Full renewal reference | Keep SGD 25.0M as a reference structure; it is not cleared for 18 Dec 2026. | 25000000 | Not Cleared |
| D-02 | 2026-12-15T14:20:00+08:00 | 60-day bridge posture | Recommend a controlled bridge capped at SGD 18.0M for committee consideration. | 18000000 | Conditional |
| D-03 | 2026-12-15T14:40:00+08:00 | Held facility tranche | Hold the remaining SGD 7.0M pending ER-01 through ER-06 closure. | 7000000 | Held |
| D-04 | 2026-12-15T15:00:00+08:00 | Collateral and exception condition | Use SGD 17.8M adjusted borrowing base and retain SGD 2,074,750 aggregate exception exposure. | 17800000 | Open |
| D-05 | 2026-12-15T15:20:00+08:00 | Committee evidence re-entry | Return to committee for any missed ER request, failed covenant gate, or proposed capacity above SGD 18.0M. | 0 | Open |

<!-- data:end sharepoint-lists -->



<!-- data:begin workbooks -->

<a name="asset-covenant-workbook"></a>
### Meridian_Covenant_Impact_Analysis.xlsx

#### Sheet: Covenant Impact (`CovenantImpact`)

| Metric | Baseline | Adjusted | Threshold | Threshold Basis | Outcome | Primary Driver |
| --- | --- | --- | --- | --- | --- | --- |
| ICR (x) | 3.2 | 2.4 | 2.75 | Soft trigger | Breach | PCJ-2612-01 SGD 1,250,000 |
| Current Ratio (x) | 1.31 | 1.19 | 1.25 | Minimum | Breach | Working capital compression |
| DSO (days) | 58 | 63 | 60 | Maximum | Breach | Trade receivables growth |

#### Sheet: Financial Summary (`FinancialSummary`)

| Measure | Amount SGD M | YoY Change Percent | Interpretation |
| --- | --- | --- | --- |
| Revenue | 144.6 | 19.4 | Positive growth; revenue quality affected by late cut-off review. |
| Gross Profit | 42.9 | 14.8 | Growth trails revenue growth. |
| Operating Expenses | 37.8 | 24.9 | Opex grows faster than revenue. |
| Profit Before Tax | 5.1 | -27.8 | Lower debt-service capacity. |
| Inventory | 28.9 | 41.2 | Ageing and location eligibility require review. |
| Trade Receivables | 13.5 | 64.3 | Supports the 63-day DSO finding. |

<a name="asset-exception-workbook"></a>
### Meridian_Exception_Exposure_Schedule.xlsx

#### Sheet: Journal Lines (`ExceptionJournalLines`)

| Journal ID | Posting DateTime SGT | Amount SGD | Vendor ID | Vendor Name | Exception Group | Issue |
| --- | --- | --- | --- | --- | --- | --- |
| PCJ-2612-01 | 2026-12-11 23:48 | 1250000 |  |  | Revenue Cut-Off | Manual revenue cut-off reversal; blank vendor. |
| PCJ-2612-02 | 2026-12-09 19:40 | 450000 | V0006 | OldTech Supplies | Dormant Vendor | Dormant vendor reactivation. |
| PCJ-2612-03A | 2026-12-04 23:01 | 100000 | V0007 | Harbour Legal | Duplicate Legal Fee | Duplicate legal fee. |
| PCJ-2612-03B | 2026-12-04 23:03 | 100000 | V0007 | Harbour Legal | Duplicate Legal Fee | Duplicate legal fee. |
| PCJ-2612-04 | 2026-12-07 22:55 | 99900 | V0005 | Meridian Executive Logistics | Related Party | Self-approved late manual journal. |
| PCJ-2612-05A | 2026-12-10 21:10 | 24950 | V0001 | Pacific Freight Solutions | Split Payment | Below SGD 25,000 threshold. |
| PCJ-2612-05B | 2026-12-10 21:12 | 24950 | V0001 | Pacific Freight Solutions | Split Payment | Below SGD 25,000 threshold. |
| PCJ-2612-05C | 2026-12-10 21:14 | 24950 | V0001 | Pacific Freight Solutions | Split Payment | Below SGD 25,000 threshold. |

#### Sheet: Exposure Summary (`ExceptionExposureSummary`)

| Exception Group | Journal References | Exposure SGD | Evidence Request | Status |
| --- | --- | --- | --- | --- |
| Revenue Cut-Off | PCJ-2612-01 | 1250000 | ER-01 | Open |
| Dormant Vendor | PCJ-2612-02 | 450000 | ER-02 | Partial |
| Duplicate Legal Fee | PCJ-2612-03A; PCJ-2612-03B | 200000 | ER-05 | Open |
| Related Party | PCJ-2612-04 | 99900 | ER-03 | Open |
| Split Payment | PCJ-2612-05A; PCJ-2612-05B; PCJ-2612-05C | 74850 | Control Review | Review |
| Total | Five exception groups | 2074750 | ER-01 to ER-05 | Open |

<a name="asset-collateral-workbook"></a>
### Meridian_Collateral_Borrowing_Base.xlsx

#### Sheet: Borrowing Base (`BorrowingBase`)

| Component | Amount SGD M | Calculation | Eligibility Treatment |
| --- | --- | --- | --- |
| Reported Inventory | 28.9 | Opening book value | Reported |
| In-Transit Unsigned MY/TH | -2.3 | Haircut | Excluded pending signed count sheets |
| Slow-Moving >180d | -4.1 | Haircut | Excluded pending ageing |
| Eligible Gross Inventory | 22.5 | 28.9 - 2.3 - 4.1 | Eligible gross |
| Net Eligible Inventory | 15.75 | 22.5 x 70% | 70% advance rate |
| Eligible Receivables Cushion | 2.05 | Net of overdue >90d exclusions | Added |
| Adjusted Eligible Borrowing Base | 17.8 | 15.75 + 2.05 | Final |

#### Sheet: Capacity Comparison (`CapacityComparison`)

| Structure | Capacity SGD M | Adjusted Base SGD M | Difference SGD M | Committee Position |
| --- | --- | --- | --- | --- |
| Full Renewal | 25.0 | 17.8 | -7.2 | Not supported by adjusted collateral base. |
| 60-Day Bridge | 18.0 | 17.8 | -0.2 | Conditional cap; contingency required. |
| Held Tranche | 7.0 | 17.8 | 0.0 | Held pending ER-01 through ER-06 closure. |

<!-- data:end workbooks -->


<a name="sec-documents"></a>
## 6. SharePoint Documents — 2 Word Briefings

| Word document | Asset section |
| --- | --- |
| [Meridian_PreClose_Executive_Briefing.docx](./data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | [Executive briefing](#asset-executive-briefing) |
| [Meridian_IT_Access_and_Collateral_Review_Notes.docx](./data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | [IT access and collateral notes](#asset-it-collateral-notes) |


<!-- data:begin documents -->

<a name="asset-executive-briefing"></a>
### Meridian_PreClose_Executive_Briefing.docx

<details>
<summary><strong>Expand full document content</strong></summary>

ASIA COMMERCIAL CREDIT & AUDIT PRACTICE

#### Meridian Pre-Close Executive Briefing

Meridian Retail Group Pte. Ltd.  |  SGD 25.0M Revolving Working Capital Facility  |  18 Dec 2026

Committee purpose: determine whether to renew the SGD 25.0M revolving facility in full or approve a controlled 60-day bridge while the six evidence requests, covenant breaches, and control findings are resolved.

##### 1. Executive decision context

Meridian Retail Group Pte. Ltd. operates 18 retail stores across Singapore, Malaysia, and Thailand, one e-commerce platform, and three distribution centres. The 18 Dec 2026 Pre-Close Credit Committee is reviewing renewal of the existing SGD 25.0M facility after the 11M plus December flash close indicated deteriorating earnings, liquidity, receivables, and inventory quality.

> **Recommended posture for committee discussion**
>
> Preserve Option 1 as the reference structure, but limit immediate capacity to the SGD 18.0M conditional bridge under Option 2 until ER-01 through ER-06 are closed and the adjusted borrowing base is refreshed.

- Adjusted ICR is 2.4x, below the 2.75x soft trigger, after recognizing the SGD 1,250,000 PCJ-2612-01 exposure.

- Adjusted current ratio is 1.19x, below the 1.25x threshold; DSO is 63 days, above the 60-day threshold.

- Five exception groups total SGD 2,074,750 and require control ownership, documentary support, and closure evidence.

- The collateral analysis produces an adjusted eligible borrowing base of SGD 17.8M, below the SGD 18.0M bridge cap by SGD 0.2M before contingency.

##### 2. 11M + December flash financial summary

| Measure | 11M + Dec flash | Year-on-year | Credit interpretation |
| --- | --- | --- | --- |
| Revenue | SGD 144.6M | +19.4% | Growth remains positive, but quality of revenue is affected by late cut-off activity. |
| Gross Profit | SGD 42.9M | +14.8% | Gross-profit growth trails revenue growth; margin pressure remains visible. |
| Operating Expenses | SGD 37.8M | +24.9% | Opex growth exceeds revenue growth and compresses debt service capacity. |
| Profit Before Tax | SGD 5.1M | -27.8% | Earnings contraction weakens coverage headroom. |
| Inventory | SGD 28.9M | +41.2% | Inventory growth requires ageing and location-specific eligibility review. |
| Trade Receivables | SGD 13.5M | +64.3% | Receivables growth aligns with the DSO deterioration above the threshold. |

##### 3. Covenant impact

The covenant comparison below uses the common 11M plus December flash basis. The adjusted case includes the SGD 1,250,000 revenue reversal exposure identified in PCJ-2612-01.

| Covenant | Baseline | Adjusted | Trigger / threshold | Outcome |
| --- | --- | --- | --- | --- |
| Interest Coverage Ratio | 3.2x | 2.4x | 2.75x soft trigger | Breach; PCJ-2612-01 drives the reduction. |
| Current Ratio | 1.31x | 1.19x | 1.25x minimum | Breach. |
| Days Sales Outstanding | 58 days | 63 days | 60 days maximum | Breach. |

##### 4. Top 5 Pre-Close Exception Summary

The schedule consolidates related journals into five exception groups. Aggregate exposure is SGD 2,074,750.

| Exception | Posting detail | Exposure | Issue and counterparty |
| --- | --- | --- | --- |
| PCJ-2612-01 | 11 Dec 2026, 23:48 | SGD 1,250,000 | Manual revenue cut-off reversal; vendor field blank. |
| PCJ-2612-02 | 9 Dec 2026, 19:40 | SGD 450,000 | Dormant vendor V0006 OldTech Supplies reactivated. |
| PCJ-2612-03A / PCJ-2612-03B | 4 Dec 2026, 23:01 / 23:03 | SGD 200,000 | Duplicate SGD 100,000 legal fee to V0007 Harbour Legal. |
| PCJ-2612-04 | 7 Dec 2026, 22:55 | SGD 99,900 | Self-approved late manual journal to related party V0005 Meridian Executive Logistics. |
| PCJ-2612-05A to PCJ-2612-05C | 10 Dec 2026, 21:10–21:14 | SGD 74,850 | Three split payments of SGD 24,950 below the SGD 25,000 dual-approval threshold to V0001 Pacific Freight Solutions. |
| TOTAL |  | SGD 2,074,750 | Five exception groups. |

##### 5. Evidence Request Tracker (ER-01 to ER-06)

This table mirrors the SharePoint Evidence Request Tracker so the committee record remains available across Outlook, Teams, Word, and the decision log.

| ID | Evidence requested | Owner | Due | Status | Exposure |
| --- | --- | --- | --- | --- | --- |
| ER-01 | PCJ-2612-01 revenue reversal support. | Lidia Holloway | 18 Dec 2026, 12:00 SGT | Open | SGD 1,250,000 |
| ER-02 | PCJ-2612-02 OldTech reactivation approval and GRN. | Isaiah Langer | 17 Dec 2026, 15:00 SGT | Partial | SGD 450,000 |
| ER-03 | PCJ-2612-04 Meridian Executive Logistics board disclosure and rate benchmark. | Lidia Holloway | 17 Dec 2026, 17:00 SGT | Open | SGD 99,900 |
| ER-04 | Slow-moving inventory SGD 4.1M ageing and SGD 2.3M Malaysia/Thailand in-transit signed count sheets. | Unassigned | 18 Dec 2026, 09:00 SGT | Blocked | SGD 6,400,000 |
| ER-05 | PCJ-2612-03A/B Harbour Legal invoices and scope confirmation. | Unassigned | TBD | Open | SGD 200,000 |
| ER-06 | ERP access audit logs for the six-week delayed revocation and shared posting profile. | Diego Siciliani | 17 Dec 2026, 12:00 SGT | Partial | Control Gate |

> **Deadline control point**
>
> ER-01 is recorded as due 18 Dec 2026, 12:00 SGT in the Evidence Request Tracker. A 17 Dec 2026, 17:00 SGT request appears in the audit email thread. The conflict must be reconciled without silently replacing either record.

##### 6. Facility Renewal Options Comparison

| Criterion | Option 1 — Full Renewal | Option 2 — Conditional 60-Day Bridge |
| --- | --- | --- |
| Committed capacity | SGD 25.0M | SGD 18.0M |
| Held capacity | None | SGD 7.0M tranche held pending ER-01–ER-06 closure. |
| Covenant position | ICR 2.4x, current ratio 1.19x, DSO 63 days. | Same covenants, with bridge-specific review and tighter monitoring. |
| Collateral support | Adjusted eligible borrowing base is below facility size. | Adjusted eligible borrowing base is close to the proposed cap, with a SGD 0.2M shortfall. |
| Recommended use | Do not clear on the 18 Dec committee date without resolved evidence and control gates. | Preferred controlled path if all conditions and reporting cadence are documented. |

Committee record: any approval should state that the bridge is conditional, time-limited, and not equivalent to approval of the full SGD 25.0M structure.

</details>

<a name="asset-it-collateral-notes"></a>
### Meridian_IT_Access_and_Collateral_Review_Notes.docx

<details>
<summary><strong>Expand full document content</strong></summary>

ASIA COMMERCIAL CREDIT & AUDIT PRACTICE

#### Meridian IT Access and Collateral Review Notes

Prepared for the 18 Dec 2026 Pre-Close Credit Committee | Evidence status as at 15 Dec 2026, 18:00 SGT

##### 1. ERP privileged access audit

The AP Supervisor departed on 18 Oct 2026. ERP posting access remained active until revocation on 1 Dec 2026, creating a six-week gap between role exit and technical access removal.

| Control observation | Date / period | Evidence requirement | Credit implication |
| --- | --- | --- | --- |
| AP Supervisor role exit | 18 Oct 2026 | HR departure confirmation and role-transfer record | Segregation-of-duties accountability was not closed at departure. |
| ERP posting access revoked | 1 Dec 2026 | ERP revocation log and account owner sign-off | A six-week privileged-access gap must be treated as a control gate. |
| Shared credential FIN_POST_SG02 | Three late-evening batches | Batch identifiers, operator attribution, approval records, and log extracts | Shared attribution weakens the audit trail for journals and payments. |

##### 2. Shared posting credential — late-evening batches

| Batch date | Time reference | Relevant activity | Review requirement |
| --- | --- | --- | --- |
| 4 Dec 2026 | 23:01 and 23:03 | PCJ-2612-03A and PCJ-2612-03B | Confirm operator, source invoices, and duplicate detection path. |
| 7 Dec 2026 | 22:55 | PCJ-2612-04 | Confirm self-approval, related-party declaration, and board disclosure support. |
| 11 Dec 2026 | 23:48 | PCJ-2612-01 | Confirm revenue cut-off rationale, blank vendor handling, and covenant impact. |

The shared finance posting credential FIN_POST_SG02 was used across the three late-evening batches. ER-06 requires the ERP audit logs for the six-week delayed revocation and shared posting profile.

##### 3. Control actions required before committee

1. Reconcile the departed AP Supervisor account to role exit, revocation, authentication, and posting logs.

1. Identify the authorized operator for every use of FIN_POST_SG02 on 4 Dec, 7 Dec, and 11 Dec 2026.

1. Disable shared posting access after named users are assigned; retain emergency-access evidence separately.

1. Link the journal-level evidence to ER-01 through ER-06 and record any unclosed item in the committee decision log.

##### 4. Collateral borrowing-base haircut schedule

The schedule removes unverified in-transit stock and slow-moving stock before applying the 70% inventory advance rate. A receivables cushion is added only after overdue balances greater than 90 days are excluded.

| Borrowing-base component | Amount | Calculation / treatment |
| --- | --- | --- |
| Reported inventory | SGD 28.9M | Opening book value. |
| Less: in-transit unsigned Malaysia/Thailand inventory | (SGD 2.3M) | Excluded pending signed count sheets. |
| Less: slow-moving inventory greater than 180 days | (SGD 4.1M) | Excluded pending ageing support. |
| Eligible gross inventory | SGD 22.5M | SGD 28.9M − SGD 2.3M − SGD 4.1M. |
| Net eligible inventory at 70% advance rate | SGD 15.75M | SGD 22.5M × 70%. |
| Eligible receivables cushion after >90d exclusions | SGD 2.05M | Added to net eligible inventory. |
| Adjusted Eligible Borrowing Base | SGD 17.8M | SGD 15.75M + SGD 2.05M. |

##### 5. Facility sizing conclusion

> **Adjusted Eligible Borrowing Base: SGD 17.8M**
>
> The adjusted borrowing base is below the reported SGD 28.9M inventory book, supports a structure capped at SGD 18.0M only with tight monitoring, and is insufficient to support an unsecured SGD 25.0M full renewal.

Option 2 should therefore be documented as a 60-day bridge of up to SGD 18.0M, with the SGD 7.0M balance held until ER-01 through ER-06 are closed. The SGD 0.2M difference between the proposed bridge cap and the adjusted borrowing base requires explicit contingency treatment rather than an automatic increase.

</details>

<!-- data:end documents -->
