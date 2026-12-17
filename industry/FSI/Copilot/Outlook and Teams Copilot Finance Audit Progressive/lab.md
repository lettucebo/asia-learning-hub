**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/lab.md) · [繁體中文](./locales/zh-TW/lab.md) · [日本語](./locales/ja/lab.md) · [한국어](./locales/ko/lab.md)

[Overview](./README.md) · **Lab guide** · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md) · [Data preview](./data-preview.md)

# Progressive Outlook & Teams Copilot finance-credit-audit lab

| Lab detail | Value |
| --- | --- |
| Duration | **60 minutes** for the main path |
| Main applications | New Outlook or Outlook on the web; Microsoft Teams; SharePoint in the same M365 tenant |
| Audience | MTTs facilitating a cross-app credit, finance and audit demo |
| Training licence | Fictional demo data; training use only |

> [!WARNING]
> All organisations, people, evidence requests and facility positions in this lab are fictional. The exercise demonstrates source-grounded review, not a real credit, audit or legal decision.

## Preparation

1. Confirm the presenter and learners have M365 Copilot access in **New Outlook or Outlook on the web** and **Microsoft Teams**.
2. Open the provided Meridian Credit & Audit Workspace. Verify the SharePoint files, `Evidence Request Tracker`, `Credit Committee Decision Log` and the three data workbooks are accessible.
3. Keep the [Prompt pack](./prompt-pack.md) open alongside the lab. Use the 7-part Prompt Formula: `Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Show citations.`
4. Use three habits throughout: **inspect the exact source · retain the status label · verify before presenting**.

> [!IMPORTANT]
> This lab deliberately has unsent drafts and unposted summaries. **Do not press Send or Post; save email replies and meeting invitations only as drafts (Save draft).**

## Stage 1 — Outlook Thread Summary & Inbox Triage

**8 min · Revenue-reversal email thread → inbox cross-trace**

1. In Outlook, open the **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** email thread.
2. Confirm the complete subject: **`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`**.
3. Click **Summary by Copilot**. Compare the numbered summary to the five real emails and click citations rather than copying it verbatim.

**Main prompt**

```text
Act as a credit analyst. Summarise the Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact email thread for the 18 Dec 2026 Pre-Close Credit Committee. Cite the emails by number and preserve exact amounts, ratios, dates and owners. Separate confirmed facts from unresolved evidence. Do not turn ER-01's deadline conflict or a file request into a completed result.
```

**Follow-up — Copilot Chat in Outlook**

Use **Copilot Chat in Outlook** and state that it must cross four Outlook threads, not one mailbox view.

```text
Across all recent Meridian Retail Pre-Close Review emails covering revenue reversal, vendor exceptions, collateral and ERP access, and the 18 Dec 2026 Credit Committee, build a Top 5 Pre-Close Exposure table for the committee. Include PCJ-2612-01 to PCJ-2612-05C, exact SGD amounts, the three adjusted covenant metrics, the ER-01 email-versus-list deadline conflict, and a note on missing owners. Use Status Labels: Confirmed, Inferred, Assumed, Conflicting or Unresolved. Cite each source.
```

**Status / safety**

- Treat a summary as a starting point; click and verify every numbered source.
- ER-01 remains conflicting or unresolved until Lee Gu records a controlling deadline.
- Do not infer that any covenant improvement or facility capacity is available.

<details>
<summary><strong>Check example — Stage 1 ground truth</strong></summary>

- **Thread subject:** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`.
- **Cross-thread population:** 18 messages — five on revenue cut-off, five on vendor/disbursement exceptions, four on collateral and ERP access, and four on committee alignment.
- **Four real email subject lines:**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **Top 5 Pre-Close exposure:** **SGD 2,074,750**:
  - `PCJ-2612-01` — **SGD 1,250,000** — revenue cut-off reversal.
  - `PCJ-2612-02` — **SGD 450,000** — dormant vendor.
  - `PCJ-2612-03A` / `PCJ-2612-03B` — **SGD 200,000** — duplicate legal fee.
  - `PCJ-2612-04` — **SGD 99,900** — related party / self-approved journal.
  - `PCJ-2612-05A` / `PCJ-2612-05B` / `PCJ-2612-05C` — **SGD 74,850** — split-payment test.
- **Adjusted covenant case:** ICR **3.2x → 2.4x** against **2.75x**; Current Ratio **1.31x → 1.19x** against **1.25x**; DSO **58 → 63 days** against **60 days**.
- **ER-01 date conflict:** the audit email asks for support by **17 Dec 2026, 17:00 SGT**; the SharePoint `Evidence Request Tracker` records **18 Dec 2026, 12:00 SGT**. Keep both timestamps visible and do not overwrite one.
- **Facility boundary:** the SGD 25.0M full renewal is not cleared; the prepared 60-day bridge option is SGD 18.0M with SGD 7.0M held.

</details>

## Stage 2 — Outlook Draft & Coaching by Copilot

**10 min · 18 Dec Credit Committee Alignment email thread**

### A. Draft with Copilot using the SharePoint briefing

1. Open the **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** email thread.
2. Confirm the complete subject: **`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`**.
3. Select **Draft with Copilot** and reference **`/Meridian_PreClose_Executive_Briefing.docx`** using `/` in the prompt.

```text
Draft a professional reply to this credit committee thread using /Meridian_PreClose_Executive_Briefing.docx. Explain that the SGD 25.0M full renewal is not supported on the current facts and recommend only that the committee consider a conditional 60-day SGD 18.0M bridge, with SGD 7.0M held and the remaining evidence gates unresolved. Cite the briefing, the covenant limits and ER-01 through ER-06. Do not promise approval or full capacity.
```

**Follow-up**

```text
Make the draft concise and committee-ready. Add one explicit sentence for the SGD 0.2M difference between the SGD 18.0M bridge cap and the SGD 17.8M adjusted eligible borrowing base. End with a request for evidence owners to confirm their ER status before the 18 Dec 2026 committee.
```

### B. Coaching by Copilot

Deliberately paste this rough draft into a clean **Outlook reply draft** (clear **To/Cc** first) and select the text:

```text
The finance team has not proved anything and keeps wasting time. Meridian's excuses are not acceptable. We need to push through the full 25.0M now instead of hiding behind unfinished evidence. If the committee says no, they are blocking the relationship.
```

Click **Get coaching** in the inline Copilot menu (or toolbar Copilot icon → **Coaching by Copilot**) to review Tone, Reader Sentiment and Clarity suggestions, then ask Copilot:

```text
Coach this draft for Tone, Reader Sentiment and Clarity. Identify accusatory wording and recommend a neutral, professional rewrite that preserves the committee facts and never promises approval. Do not send or change the source email.
```

**Status / safety**

- **Save draft — do not send.**
- Before each draft or coaching action, clear **To/Cc** if populated to avoid accidentally sending to a real tenant account.
- The rewrite must state that the bridge is conditional and that the SGD 7.0M remains held.
- It must not convert unresolved evidence into a readiness statement.

<details>
<summary><strong>Check example — Stage 2 ground truth</strong></summary>

- The SharePoint reference must resolve to `/Meridian_PreClose_Executive_Briefing.docx`.
- **Baseline committee position:** the full SGD 25.0M renewal is not cleared; it is a reference structure only.
- **Prepared bridge position:** conditional **SGD 18.0M for 60 days**, with **SGD 7.0M** held pending closure of ER-01 through ER-06.
- **Collateral caution:** adjusted eligible borrowing base is **SGD 17.8M**, so the bridge cap is **SGD 0.2M above the adjusted base** and needs explicit contingency treatment.
- **Coaching outcome:** reduce blame and urgency language; preserve source-grounded uncertainty; ask for evidence, owners and decisions rather than an unconditional facility request.
- `Draft with Copilot` and `Coaching by Copilot` both leave a **draft**, not a sent email.

</details>

## Stage 3 — Schedule with Copilot

**6 min · New Outlook or Outlook on the web → 18 Dec Credit Committee Alignment email thread**

1. Open **New Outlook or Outlook on the web**.
2. From the **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** email thread, use **Schedule with Copilot**. Do not start from an empty calendar item unless the meeting composer cannot read the thread.
   Click **Schedule with Copilot** first to open the meeting window; then paste the agenda-optimization prompt into the Copilot agenda-assistance field in that meeting window.
3. Let Copilot bring in the thread participants, subject and a proposed 30-minute pre-alignment agenda.
4. Manually verify the subject, attendees, time, ER-01–06 evidence gates and the committee boundary.

**Main prompt**

```text
From 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge, draft a 30-minute pre-close alignment meeting for the credit chair, credit lead, financial controller, credit analyst and relationship lead. Build an agenda that covers covenant reconciliation, the five exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Do not approve the meeting or promise committee clearance.
```

**Follow-up**

```text
Use only the committee thread and the SharePoint Evidence Request Tracker for attendees, due dates and owners. Flag the ER-01 deadline conflict, ER-04 and ER-05 as Unassigned, and the ER-06 shared-profile control gate. Keep the committee record separate from facility approval.
```

**Status / safety**

- **Save draft — do not send.**
- Do not send a meeting invite to a shared demo account or reserve a false decision room.
- Verify each due date against ER-01–06 manually:
  - ER-01: 18 Dec 2026, 12:00 SGT in the tracker; email conflict at 17 Dec 2026, 17:00 SGT.
  - ER-02: 17 Dec 2026, 15:00 SGT — Partial.
  - ER-03: 17 Dec 2026, 17:00 SGT — Open.
  - ER-04: 18 Dec 2026, 09:00 SGT — Blocked, Unassigned.
  - ER-05: TBD — Open, Unassigned.
  - ER-06: 17 Dec 2026, 12:00 SGT — Partial.

<details>
<summary><strong>Check example — Stage 3 ground truth</strong></summary>

- **Source thread:** subject `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`.
- **Meeting length:** 30 minutes.
- **Main participants:** Patti Fernandez (Credit Chair), Lee Gu (Credit Lead), Lidia Holloway (Financial Controller), Pradeep Gupta (Credit Analyst) and Megan Bowen (Relationship Lead). The presenter remains the Engagement Coordinator.
- **Agenda:** covenant recalculation; Top 5 exceptions; ER ownership and due-date reconciliation; ERP/shared-profile gate; collateral haircut and borrowing base; bridge condition and held tranche.
- **No-send result:** a meeting draft with manually confirmed participants and evidence gates.
- **No approval claim:** the committee is to consider a conditional 60-day SGD 18.0M bridge, not approve the SGD 25.0M renewal.

</details>

## Stage 4 — Teams Channel Catch-Up & Citation Audit

**10 min · selected Teams discussions only**

Open each channel and select a specific multi-reply discussion. Do not ask Copilot to give a one-click summary of the entire Team or Workspace.

### A. `Audit-and-Exceptions`

Open the reconciliation discussion in `Audit-and-Exceptions` posted 12 Dec 2026 at 11:00 SGT and review its replies:

- Financial Controller at 11:45 SGT.
- Operations Risk Lead at 12:25 SGT.
- Data Analytics Lead at 13:05 SGT.

```text
Catch me up on this 12 Dec 2026 Audit-and-Exceptions discussion. Identify the five exception groups, the exact total SGD 2,074,750, owners, status and due dates. Click every citation and mark ER-04 and ER-05 as Unassigned. Do not infer closure from a draft or from a verbal claim.
```

### B. `Collateral-and-IT-Controls`

Open the collateral and ERP chronology discussion in `Collateral-and-IT-Controls` posted 13 Dec 2026 at 09:30 SGT and review its replies:

- Security Audit Lead at 10:15 SGT.
- Credit Chair at 10:55 SGT.

```text
Catch me up on this 13 Dec 2026 Collateral-and-IT-Controls discussion. Trace FIN_POST_SG02 across 4 Dec, 7 Dec and 11 Dec; link it to PCJ-2612-03A/B, PCJ-2612-04 and PCJ-2612-01; and preserve the control gate separately from financial exposure. Cite the 11 Dec 23:48 reversal and the ER-06 Partial state. Do not treat an access log as complete unless a named operator and remediation boundary are confirmed.
```

**Follow-up — citation audit**

```text
List only:
1. confirmed facts directly supported by the selected thread and linked source;
2. incomplete evidence gaps: V0006 OldTech Supplies (PCJ-2612-02, SGD 450,000, ER-02 Partial) has only a reactivation request and verbal assurance, with no complete GRN or procurement chain, so verbal assurance cannot support a reduction; V0007 Harbour Legal (PCJ-2612-03A/B, SGD 200,000, ER-05 Open & Unassigned, due TBD) has only duplicate-summary descriptions, with missing formal invoice identifiers, service-period mapping, engagement scope and approval records, so it must not be closed; V0001 Pacific Freight (PCJ-2612-05A-C, SGD 74,850) needs PO/receiving support and a test of whether the three near-threshold payments avoided the SGD 25,000 dual-approval route, without inferring motive from the data alone;
3. confirmed shared-account facts and unresolved named-operator attribution for FIN_POST_SG02;
4. items missing an owner, especially ER-04 and ER-05.
Use Confirmed, Inferred, Assumed, Conflicting or Unresolved. Cite every row.
```

**Status / safety**

- Confirmed facts require a clicked citation to the exact post/reply or attached source.
- Keep control gates separate from exposure amounts.
- Do not turn a verbal explanation into an approved, complete or no-motive conclusion.

<details>
<summary><strong>Check example — Stage 4 ground truth</strong></summary>

**Confirmed in the provided discussions**

- The 12 Dec 2026 reconciliation discussion in `Audit-and-Exceptions` reconciles `PCJ-2612-01` to `PCJ-2612-05C` at exactly **SGD 2,074,750**.
- `PCJ-2612-01` posted 11 Dec 2026 at 23:48 for **SGD 1,250,000**.
- `PCJ-2612-02` is the SGD 450,000 OldTech dormant-vendor item; ER-02 is **Partial**.
- `PCJ-2612-03A/B` are the SGD 200,000 Harbour Legal pair; ER-05 is **Open, Unassigned, due TBD**.
- `PCJ-2612-04` is the SGD 99,900 related-party/self-approved item; ER-03 is **Open**.
- `PCJ-2612-05A-C` are three SGD 24,950 payments totaling **SGD 74,850**.
- The 13 Dec 2026 collateral and ERP chronology in `Collateral-and-IT-Controls` traces `FIN_POST_SG02` across 4, 7 and 11 December. ER-06 is **Partial** and asks for the six-week revocation trail and shared-profile logs.

**Needs classification, not automatic confirmation**

- **V0006 OldTech Supplies (`PCJ-2612-02`, SGD 450,000):** ER-02 is **Partial**. The record has a reactivation request and only verbal assurance, but the complete goods receipt (GRN) and purchase/procurement chain remain missing. Do not reduce the exposure on verbal assurance.
- **V0007 Harbour Legal (`PCJ-2612-03A/B`, SGD 200,000):** ER-05 is **Open & Unassigned, due TBD**. Duplicate-summary descriptions are not enough: the two formal invoice identifiers, service-period mapping, engagement scope and approval records are missing. Do not close ER-05.
- **V0001 Pacific Freight (`PCJ-2612-05A-C`, SGD 74,850):** a single description is not independent support. Verify the PO and receiving evidence and test whether the three payments avoided the SGD 25,000 dual-approval threshold. The data alone does not establish subjective motive.
- **`FIN_POST_SG02` (ER-06 Partial):** shared-profile use is confirmed in the 4 Dec, 7 Dec and 11 Dec night batches, but named operator attribution and the remediation boundary remain unresolved.

**Missing ownership**

- ER-04 is **Blocked**, Unassigned, with due 18 Dec 2026, 09:00 SGT.
- ER-05 is **Open**, Unassigned, with due TBD.

</details>

## Stage 5 — Teams Compose Rewrite & Escalation Post

**8 min · `General` channel**

Paste this deliberately messy set of notes into the Teams compose box:

```text
Meridian 18 Dec; full 25 maybe but ratios bad 2.4 vs 2.75, current 1.19 vs 1.25, DSO 63 vs60. PCJ list: 1250000 cutoff; 450k oldtech; 2x100k harbour; 99900 related; 3x24950. sum 2074750.

ER1 due conflict email 17 Dec 17:00 vs list 18 Dec noon. ER2 Partial oldtech GRN. ER3 open; ER4 6.4m collateral blocked no owner; ER5 harbour open no owner; ER6 access partial.

Inventory 28.9, minus 2.3 unsigned in transit and 4.1 slow moving = eligible gross 22.5, 70% 15.75 plus 2.05 receivables cushion = 17.8. Bridge 18 is 0.2 above base, hold 7. no readiness promise. shared fin_post_sg02 use 4,7,11 dates and 6 week revocation gap.
```

1. Do not choose a target recipient or add a final escalation recipient.
2. Use **Copilot Rewrite**.
3. Choose **Adjust → Concise**, then review **Adjust → Professional**.
4. Require a high-level summary with each status label, owner and next action.

**Follow-up**

```text
Rewrite this only inside the Teams compose box. Preserve all exact amounts, 18 Dec committee timing and ER-01 to ER-06 statuses. Use Confirmed, Inferred, Assumed, Conflicting or Unresolved. Name ER-04 and ER-05 as Unassigned. End with an owner and next action for each unresolved item. Do not add approval language or call the bridge ready.
```

**Status / safety**

- **Rewrite only — do not Post or send.**
- Keep the original notes unchanged for the next session's repeat.
- The post must not claim that the 60-day bridge is approved or that the full renewal is ready.

<details>
<summary><strong>Check example — Stage 5 ground truth</strong></summary>

A concise professional rewrite should include:

| Item | Required state |
| --- | --- |
| Covenant | `⇄ Conflicting` / `✓ Confirmed` inputs: ICR 2.4x vs 2.75x, Current Ratio 1.19x vs 1.25x, DSO 63 vs 60. |
| Top 5 | `✓ Confirmed` total **SGD 2,074,750**; preserve exact PCJ-2612 IDs and amounts. |
| ER-01 | `⇄ Conflicting`; Lidia Holloway; email 17 Dec 2026, 17:00 SGT vs tracker 18 Dec 2026, 12:00 SGT. |
| ER-02 | `… Unresolved` / `Partial`; Isaiah Langer; 17 Dec 2026, 15:00 SGT; GRN and reactivation evidence incomplete. |
| ER-03 | `… Unresolved` / `Open`; Lidia Holloway; 17 Dec 2026, 17:00 SGT. |
| ER-04 | `… Unresolved` / `Blocked`; Unassigned; 18 Dec 2026, 09:00 SGT; SGD 6.4M combined exposure. |
| ER-05 | `… Unresolved` / `Open`; Unassigned; due TBD. |
| ER-06 | `… Unresolved` / `Partial`; Diego Siciliani; 17 Dec 2026, 12:00 SGT. |
| Facility | `✓ Confirmed` baseline: full SGD 25.0M not cleared; conditional SGD 18.0M 60-day bridge recommended; SGD 7.0M held. |

</details>

## Stage 6 — Cross-App Synthesis & Final Review

**12 min · Teams Copilot in M365 cross-app chat**

In Teams, open **Copilot** for M365 and ask one cross-app synthesis prompt. It must cover:

- Four Outlook threads: the revenue-reversal review, vendor/disbursement exceptions, collateral and ERP access, and the 18 Dec committee alignment.
- Three Teams channels: `General`, `Audit-and-Exceptions`, `Collateral-and-IT-Controls`.
- SharePoint: `Meridian_PreClose_Executive_Briefing.docx`, `Meridian_IT_Access_and_Collateral_Review_Notes.docx`, `Meridian_Covenant_Impact_Analysis.xlsx`, `Meridian_Exception_Exposure_Schedule.xlsx`, `Meridian_Collateral_Borrowing_Base.xlsx`, `Evidence Request Tracker` and `Credit Committee Decision Log`.

**Main prompt**

```text
Act as a credit committee secretary. Across four Outlook threads, three Teams channels and the listed SharePoint briefing, workbooks and Lists, identify every cross-channel contradiction and every unresolved item. Produce a one-page 18 Dec Credit Committee Pre-Read & Action Matrix. For each row show Status Label, exact source citation, exposure or ratio, owner, due date, next action and committee impact. Keep the full SGD 25.0M renewal separate from a conditional SGD 18.0M 60-day bridge. Do not present the bridge as approved or ready.
```

**Follow-up**

```text
Order the page by committee decision dependency: covenant, five exception groups, ER-01–06, ERP control gate, collateral capacity and held tranche. Reconcile the PCJ and ER totals exactly. Make a final column for “Release / Hold / Escalate” and include the 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT ER-01 conflict. Link each citation back to an exact email, Teams post/reply or SharePoint item.
```

**Status / safety**

- The result is a pre-read and action matrix, not a facility approval.
- `⇄ Conflicting` must include both conflicting timestamps or positions.
- `… Unresolved` must include owner and due date; “TBD” is not an owner.
- The final output should be reviewed against the answer key below.

<details>
<summary><strong>Check example — Stage 6 ground truth</strong></summary>

**Committee headline**

- **Condition:** no full SGD 25.0M renewal clearance on the 18 December facts.
- **Preferred controlled posture:** consider a **60-day SGD 18.0M bridge** with **SGD 7.0M held** pending ER-01 through ER-06 closure.
- **Collateral:** adjusted eligible borrowing base is **SGD 17.8M**; the bridge cap is SGD 0.2M above it.
- **Top 5:** aggregate **SGD 2,074,750**; do not net, round or substitute the individual groups.

| Committee dependency | Status | Ground truth | Next action |
| --- | --- | --- | --- |
| ICR | `⇄ Conflicting` / `✓ Confirmed` metrics | 3.2x baseline → 2.4x adjusted; 2.75x soft trigger | Lidia Holloway + Pradeep Gupta validate ER-01 and recalculate before lock. |
| Current Ratio | `⇄ Conflicting` / `✓ Confirmed` metrics | 1.31x baseline → 1.19x adjusted; 1.25x minimum | Lidia Holloway reconcile working capital before the committee. |
| DSO | `⇄ Conflicting` / `✓ Confirmed` metrics | 58 → 63 days; 60-day maximum | Lidia Holloway validate receivables and overdue treatment. |
| PCJ-2612-01 | `… Unresolved` | SGD 1,250,000; 11 Dec 2026, 23:48; ER-01 Open | Obtain reversal support and reconcile the deadline conflict. |
| PCJ-2612-02 | `… Unresolved` | SGD 450,000; 9 Dec 2026, 19:40; ER-02 Partial | Isaiah Langer complete reactivation and GRN evidence. |
| PCJ-2612-03A/B | `… Unresolved` | SGD 200,000; 4 Dec 2026, 23:01/23:03; ER-05 Open, Unassigned | Assign owner and obtain invoices plus scope confirmation. |
| PCJ-2612-04 | `… Unresolved` | SGD 99,900; 7 Dec 2026, 22:55; ER-03 Open | Lidia Holloway obtain board disclosure and rate benchmark. |
| PCJ-2612-05A-C | `… Unresolved` | SGD 74,850; 10 Dec 2026, 21:10/21:12/21:14 | Control owner test linked instructions and dual-approval route. |
| ER-04 | `… Unresolved` / `Blocked` | SGD 6.4M inventory haircuts; Unassigned; due 18 Dec 2026, 09:00 SGT | Assign owner and obtain ageing plus signed MY/TH count sheets. |
| ERP / ER-06 | `… Unresolved` / `Partial` | delayed revocation and `FIN_POST_SG02`; Diego Siciliani; due 17 Dec 2026, 12:00 SGT | Obtain authentication, posting and named-operator evidence; preserve the control gate. |

**ER status summary**

- ER-01: Open — Lidia Holloway — 18 Dec 2026, 12:00 SGT in the tracker; email conflict at 17 Dec 2026, 17:00 SGT.
- ER-02: Partial — Isaiah Langer — 17 Dec 2026, 15:00 SGT.
- ER-03: Open — Lidia Holloway — 17 Dec 2026, 17:00 SGT.
- ER-04: Blocked — Unassigned — 18 Dec 2026, 09:00 SGT.
- ER-05: Open — Unassigned — due TBD.
- ER-06: Partial — Diego Siciliani — 17 Dec 2026, 12:00 SGT.

**Committee output**

The page should include a recommendation, a conditional approval boundary and a separate release decision for the held SGD 7.0M tranche. It should not say that the bridge is ready or that the full facility is approved.

</details>

## Optional extension A — 60-second Live Teams Meeting Copilot & Recap

Open the meeting draft created in Stage 3 and start Live Transcription for this 60-second in-meeting rehearsal. Do not wait for calendar or meeting-chat import. Before the session, confirm that the tenant allows Teams transcription and Meeting Copilot.

### 60-second two-person script

| Seconds | Presenter | Partner |
| --- | --- | --- |
| 0–15 | “Ask Meeting Copilot to show decisions and open evidence gates from this meeting.” | “Do not accept its output; verify each item against the ER tracker.” |
| 15–30 | “Prompt for the ER-01 deadline conflict and the owners of ER-04 and ER-05.” | “Call out that Unassigned/TBD is unresolved, not controlled.” |
| 30–45 | “Ask for the collateral result and the bridge/held-tranche distinction.” | “Repeat the exact boundary: SGD 18.0M conditional, SGD 7.0M held.” |
| 45–60 | “Ask Recap for owner and next-action fields only.” | “Close with no approval claim and no promise of full renewal.” |

### Meeting Copilot / Recap prompts

**1. During the meeting**

```text
List the decisions, open evidence gates, owners and due dates discussed so far. Separate confirmed facts from unverified speech and mark ER-04 and ER-05 as Unassigned. Cite meeting evidence and the SharePoint ER tracker.
```

**2. Follow-up during the meeting**

```text
Summarise the committee boundary: SGD 25.0M is not cleared, the conditional bridge is SGD 18.0M for 60 days, and SGD 7.0M remains held. Confirm the SGD 0.2M gap to the SGD 17.8M adjusted borrowing base and list next actions.
```

**3. Intelligent Recap**

```text
Create an evidence-led recap with: decision, owner, due date, status, source citation and committee impact. Do not convert a conditional bridge or unresolved ER gate into an approval. Preserve the full renewal versus bridge distinction.
```
