**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/lab.md) · [繁體中文](./locales/zh-TW/lab.md) · [日本語](./locales/ja/lab.md) · [한국어](./locales/ko/lab.md)

[Overview](./README.md) · **Lab guide** · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md) · [Data preview](./data-preview.md)

# Progressive Outlook & Teams Copilot finance-credit-audit lab

| Lab detail | Value |
| --- | --- |
| Duration | **52 minutes** for the main path |
| Main applications | New Outlook or Outlook on the web; Microsoft Teams; SharePoint in the same M365 tenant |
| Audience | MTTs facilitating an Outlook & Teams credit, finance and audit demo |
| Training licence | Fictional demo data; training use only |

> [!WARNING]
> All organisations, people, evidence requests and facility positions in this lab are fictional. The exercise demonstrates source-grounded review, not a real credit, audit or legal decision.

## Preparation

**6 min · Workspace, Copilot access & 7-part prompt formula**

1. Confirm the presenter and learners have M365 Copilot access in **New Outlook or Outlook on the web** and **Microsoft Teams**.
2. Open the provided Meridian Credit & Audit Workspace. Verify the SharePoint files, `Evidence Request Tracker`, `Credit Committee Decision Log` and the three data workbooks are accessible.
3. Keep the [Prompt pack](./prompt-pack.md) open alongside the lab. Use the 7-part Prompt Formula: `Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Show citations.`
4. Use three habits throughout: **inspect the exact source · retain the status label · verify before presenting**.

> [!IMPORTANT]
> This lab deliberately has unsent drafts and unposted summaries.
>
> - Multi-attendee email replies and meeting invitations (Stages 2, 3A, 3B and 3C slot search) are **Save draft / preview only — never send** to shared demo accounts.
> - Personal 0-attendee calendar blocks (3C Focus Time and 3D Auto-Reschedule test) are saved only on the Presenter's own primary calendar. Do not send invites; delete test blocks after class if desired.
> - Calendar Instructions (3D) stop at the Copilot confirmation card — **never click Approve**. Inspect Settings read-only.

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

## Stage 3 — Outlook Calendar & Schedule with Copilot

**10 min · 3A Email → 3B–3D calendar workflow highlights**

Use the default 10-minute delivery for **3A plus 1–2 selected 3B–3D highlights**. Run the complete 3A–3D sequence once rehearsed.
If selecting 3D, complete 3C first or pre-create and verify a 0-attendee personal Focus Time block on the Presenter's own primary calendar. Calendar Instructions can stand alone.

### 3A. Email → Meeting Draft (`Schedule with Copilot`)

3A starts from the **18 Dec Credit Committee Alignment** email thread to pull the subject, attendees and attachment context. 3B starts directly from Outlook Calendar.

1. Open **New Outlook or Outlook on the web**.
2. Open the **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** email thread.
3. Use **Schedule with Copilot**. Click it first to open the meeting window; paste the agenda prompt into the Copilot agenda-assistance field in that window.

**Main prompt**

```text
From 18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge, draft a 30-minute pre-close alignment meeting for the credit chair, credit lead, financial controller, credit analyst and relationship lead. Build an agenda that covers covenant reconciliation, the five exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Do not approve the meeting or promise committee clearance.
```

**Follow-up**

```text
Use only the committee thread and the SharePoint Evidence Request Tracker for attendees, due dates and owners. Flag the ER-01 deadline conflict, ER-04 and ER-05 as Unassigned, and the ER-06 shared-profile control gate. Keep the committee record separate from facility approval.
```

Manually verify the subject, attendees, time, and ER-01–06 evidence gates:

- ER-01: 18 Dec 2026, 12:00 SGT in the tracker; email conflict at 17 Dec 2026, 17:00 SGT.
- ER-02: 17 Dec 2026, 15:00 SGT — Partial.
- ER-03: 17 Dec 2026, 17:00 SGT — Open.
- ER-04: 18 Dec 2026, 09:00 SGT — Blocked, Unassigned.
- ER-05: TBD — Open, Unassigned.
- ER-06: 17 Dec 2026, 12:00 SGT — Partial.

**Save draft — do not send.** Do not send a meeting invite to a shared demo account or reserve a false decision room.
In 3A, use the **Send dropdown arrow → Save as draft**; never press **Send**.

### 3B. Calendar Event Form (`Auto draft an agenda` + `/` Context IQ & Tone/Length)

No seeded calendar events are required. Use the existing SharePoint asset `/Meridian_PreClose_Executive_Briefing.docx`.

1. Open **Calendar → New event** in New Outlook or Outlook on the web.
2. Enter a meeting title and demo attendees first; this is required for **Auto draft an agenda** to appear.
3. In the event description, open Copilot with **Alt+I** or the Copilot icon.
4. Select **Auto draft an agenda**, type `/`, and choose `/Meridian_PreClose_Executive_Briefing.docx`.
5. Refine the agenda, then demonstrate **Adjust the tone or length**: **Make it shorter**, **Make it longer** or **Change Tone**.
6. Review the result with `< Previous` and `Next >`, then select **Keep it** to insert the chosen agenda version into the event description, or **Discard**.
7. To preserve the meeting draft, use the **Send dropdown arrow → Save as draft**. Do not press **Send**.

Keep any multi-attendee invitation in preview/draft state; never send to shared demo accounts.

### 3C. Copilot Chat in Calendar (`Chat-Assisted Scheduling` & Focus Time)

Open **Copilot Chat** in Outlook Calendar.

1. Block a **personal 45-minute Focus Time** event on the Presenter's own primary calendar to review Meridian ER-01–06. The block has **0 attendees**, and no invite is sent.
2. Ask Copilot to check free/busy and recommend a 30-minute slot with **Lee Gu and Lidia Holloway** to reconcile the ER-01 deadline conflict. Preview suggested slots only—never send.

Use the 0-attendee block only on the Presenter's own primary calendar; do not add shared-account attendees.

### 3D. Calendar Automation (`Automatically Reschedule` & `Calendar Instructions`)

**Automatically Reschedule Events**

This highlight requires completing 3C first or pre-creating and verifying a 0-attendee personal Focus Time block on the Presenter's own primary calendar. Calendar Instructions can stand alone.

1. Open either the personal 0-attendee Focus Time block saved in 3C or a verified pre-created 0-attendee personal Focus Time block on the Presenter's own primary calendar. Confirm the event duration is ≤ 5 hours.
2. Turn on **If conflicts arise, let Copilot reschedule this event**.
3. Set acceptable days/times, while leaving an open fallback slot, and **save first**.
4. Place a conflicting **Busy** personal event, for example `Urgent 18 Dec Pre-Close Prep`, at the same time.
5. Observe Copilot automatically shift the Focus Time block and log the move in the **Outlook Notifications pane**.

Official scope is personal or 1:1 events only, with Busy/OOF conflicts only—not Tentative. Delete test personal blocks after class if desired.

**Calendar Instructions**

1. In Copilot Chat, enter one natural-language rule, such as auto-accepting Credit Committee invites from Patti Fernandez when free or following meetings with subject `Weekly Status`.
2. Stop at the Copilot confirmation card — **never click Approve**.
3. Inspect **Settings → Copilot → Calendar instructions** read-only.

Deleting a rule later does not undo actions already triggered. Confirm tenant rollout availability before class.

<details>
<summary><strong>Check example — Stage 3 ground truth</strong></summary>

- **Source thread:** subject `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`.
- **3A meeting length:** 30 minutes.
- **Main participants:** Patti Fernandez (Credit Chair), Lee Gu (Credit Lead), Lidia Holloway (Financial Controller), Pradeep Gupta (Credit Analyst) and Megan Bowen (Relationship Lead). The presenter remains the Engagement Coordinator.
- **Agenda:** covenant recalculation; Top 5 exceptions; ER ownership and due-date reconciliation; ERP/shared-profile gate; collateral haircut and borrowing base; bridge condition and held tranche.
- **No-send result:** a meeting draft with manually confirmed participants and evidence gates.
- **3B result:** a saved-only or discarded calendar agenda based on `/Meridian_PreClose_Executive_Briefing.docx`; no meeting invite is sent.
- **3C result:** a personal 45-minute 0-attendee Focus Time block and a preview-only slot recommendation for Lee Gu and Lidia Holloway.
- **3D result:** an optional rescheduled personal block and a confirmation-card-only Calendar Instruction, with no approval click.
- **No approval claim:** the committee is to consider a conditional 60-day SGD 18.0M bridge, not approve the SGD 25.0M renewal.

</details>

## Stage 4 — Teams Channel Catch-Up & Citation Audit

**10 min · selected Teams discussions only**

Open each channel and select a specific multi-reply discussion. Do not ask Copilot to give a one-click summary of the entire Team or Workspace.

> [!NOTE]
> Teams converts timestamps to your local time zone and may show only weekday and time (such as `Saturday 11:00 AM`) for posts within about a week — hover over the timestamp for the full date. Dates inside message text (such as `11 Dec 2026 at 23:48`) are journal posting dates; locate each thread by author, opening line, and post position (Post 4 / latest).

### A. `Audit-and-Exceptions`

Open Post 4 (latest) in `Audit-and-Exceptions` by **Lee Gu (Credit Lead)**, opening with `"Lidia Holloway and Grady Archie — please reconcile all five exception groups..."`, posted at `12 Dec 2026, 11:00 SGT`, and review the replies:

- `Lidia Holloway` (Financial Controller) — 11:45 SGT.
- `Adele Vance` (Operations Risk Lead) — 12:25 SGT.
- `Grady Archie` (Data Analytics Lead) — 13:05 SGT.

```text
Catch me up on this Audit-and-Exceptions reconciliation discussion started by Lee Gu on the five exception groups. Identify the five exception groups, the exact total SGD 2,074,750, owners, status and due dates. Click every citation and mark ER-04 and ER-05 as Unassigned. Do not infer closure from a draft or from a verbal claim.
```

### B. `Collateral-and-IT-Controls`

Open Post 4 (latest) in `Collateral-and-IT-Controls` by **Diego Siciliani (IT Controls Lead)**, opening with `"Joni Sherman and Patti Fernandez — we need to close the FIN_POST_SG02 chronology..."`, posted at `13 Dec 2026, 09:30 SGT`; note that the collateral haircut calculation is in Post 3 by `Alex Wilber`. Review the replies:

- `Joni Sherman` (Security Audit Lead) — 10:15 SGT.
- `Patti Fernandez` (Credit Chair) — 10:55 SGT.

```text
Catch me up on this Collateral-and-IT-Controls FIN_POST_SG02 ERP access chronology discussion started by Diego Siciliani. Trace FIN_POST_SG02 across 4 Dec, 7 Dec and 11 Dec; link it to PCJ-2612-03A/B, PCJ-2612-04 and PCJ-2612-01; and preserve the control gate separately from financial exposure. Cite the 11 Dec 23:48 reversal and the ER-06 Partial state. Do not treat an access log as complete unless a named operator and remediation boundary are confirmed.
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

- The 12 Dec 2026 reconciliation discussion in `Audit-and-Exceptions` by Lee Gu reconciles `PCJ-2612-01` to `PCJ-2612-05C` at exactly **SGD 2,074,750**.
- `PCJ-2612-01` posted 11 Dec 2026 at 23:48 for **SGD 1,250,000**.
- `PCJ-2612-02` is the SGD 450,000 OldTech dormant-vendor item; ER-02 is **Partial**.
- `PCJ-2612-03A/B` are the SGD 200,000 Harbour Legal pair; ER-05 is **Open, Unassigned, due TBD**.
- `PCJ-2612-04` is the SGD 99,900 related-party/self-approved item; ER-03 is **Open**.
- `PCJ-2612-05A-C` are three SGD 24,950 payments totaling **SGD 74,850**.
- The 13 Dec 2026 `FIN_POST_SG02` ERP access chronology in `Collateral-and-IT-Controls` (by Diego Siciliani) traces `FIN_POST_SG02` across 4, 7 and 11 December. ER-06 is **Partial** and asks for the six-week revocation trail and shared-profile logs.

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

## Optional extension A — 3-Phase Teams Meeting Copilot, Facilitator & Intelligent Recap (15–20 min)

### Prerequisites & platform rules

- Create a **separate scheduled Teams meeting**; do not send or repurpose the unsent Stage 3 Outlook draft. Keep the Stage 3 draft saved and untouched.
- Use only approved internal Presenter/Partner/demo test accounts. Schedule the meeting in the same tenant as the pre-processed Recap and generated Word minutes.
- Facilitator and Live Transcription require the **exact spoken language** used in the meeting to be selected. A mismatch prevents AI notes from generating. Route 1 live delivery and the Route 2 zero-tool solo read-aloud fallback must select the exact language actually spoken; only use **English** for the English script or bundled English `optional-a-audio` tracks (`recap-5m30s` / `live-90s`). Confirm Teams transcription/recording, Facilitator, Loop experiences and Microsoft 365 Copilot are enabled; enable Teams Public Preview only when demonstrating `[Public Preview]` items.
- Recording/Live Transcription, shared Loop Notes, meeting Q&A, timers, absent-participant mentions and Word generation are `[GA]`. Planner task sync and PowerPoint generation are `[Public Preview]`. Verify tenant policy before describing tenant-dependent items.
- Facilitator is for scheduled meetings only, not 1:1/group chat calls, channel meetings, external meetings or `Meet now`.
- Facilitator requires one spoken language per meeting. Agenda auto-extraction needs at least one non-organizer attendee and an invite/notes sensitivity label that is not encrypted. Solo mode seeds the agenda in meeting chat.
- Graph meeting recording/transcript resources are read-only callRecording/callTranscript data, not an upload or CDX-seeding interface.
- Live AI notes are not automatically collected in Purview eDiscovery and do not inherit copy/paste block or watermark settings.

### Phase 1 — Before the Meeting (3–5 min)

**Schedule and prepare**

1. Use **Teams Calendar → New → Teams meeting** and name it `Meridian 18 Dec Pre-Close Credit Alignment — Facilitator Demo`.
2. **Route 1 — Live rehearsal:** invite the approved Presenter and Partner test account; optionally invite an approved absent test account, share `Meridian_PreClose_Executive_Briefing.docx` and `Meridian_IT_Access_and_Collateral_Review_Notes.docx`, then **Send**.
   **Route 2 — Solo:** save an organizer-only meeting with no external or unapproved recipient.
3. Open the dedicated meeting's **Meeting Options → Copilot and other AI**:

   - Set **Allow Copilot and Facilitator** to **During and after the meeting**.
   - Set **Facilitator** to **On**.
   - Select **Apply**; then **Save/Send** the live-route invite or **Save** the organizer-only event.

**Draft the 6-minute agenda**

In New Outlook or Outlook on the web, enter the dedicated meeting title and approved attendees, open Copilot in the meeting description, choose **Auto draft an agenda**, and use Context IQ `/` to reference `/Meridian_PreClose_Executive_Briefing.docx` and `/Meridian_IT_Access_and_Collateral_Review_Notes.docx` with **Prompt 21**.

Or paste this 4-topic, 6-minute agenda directly into Teams Calendar or collaborative Meeting Notes:

| Topic | Time |
| --- | --- |
| 1. Covenant impact & ER-01 deadline conflict | 1.5 min |
| 2. Top 5 exceptions & ER-02 / ER-03 / ER-05 evidence gaps | 1.5 min |
| 3. ER-04 collateral haircuts & ER-06 `FIN_POST_SG02` control gate | 1.5 min |
| 4. Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions | 1.5 min |

Facilitator auto-extracts the agenda once at least one non-organizer joins and the invite/notes do not carry an encrypted sensitivity label. Route 2 is organizer-only, so after joining send `@Facilitator, here's the agenda: ...` with the four topics above.

**Prepare**

- Open **Prepare for this meeting** and inspect the brief and suggested prompts.
- Open the Teams **Meet** app to review pre-reads, RSVPs and meeting chat.
- Run **Prompt 20** in `Prepare for this meeting` or M365 Copilot Chat, using the two Meridian DOCX pre-read files as sources. Meeting-chat Copilot reads meeting chat text only: sharing or attaching a DOCX in meeting chat does not make the DOCX contents readable by Meeting Copilot or Recap Copilot. Meeting chat messages from up to 24 hours before the meeting are included once meeting transcription starts. For the standalone Outlook Calendar proactive Insights walkthrough, see Optional C.

### Phase 2 — During the Meeting (8–10 min)

| Surface | Facilitator — Shared AI Teammate | Meeting Copilot — Private Pane |
| --- | --- | --- |
| Visibility | Shared Chat and Loop `Notes`; internal viewers can read responses and live notes; only licensed users initiate/prompt | Visible only to you; Teams desktop app pop-out via **Open private Copilot in new window**; private gap/contradiction work |
| Strength | Real-time agenda, shared Q&A, live co-authored notes, tasks and generated documents | Desktop Teams pop-out or, for Route 2A in a Teams web/Edge meeting window, the **inline Copilot pane on the right**; late-join catch-up after >5 min; Open in Word (>1,300 chars) or Excel (tables) |
| Boundary | Shared evidence and public actions; not a private advisory pane | Live transcript and meeting chat only (including up to 24h pre-meeting chat once transcribed); no direct access to shared DOCX or SharePoint files |

**Delivery Route Selector**

#### Route 1 — Two-Person / Multi-Person Live Rehearsal (5.5–6 min)

Recommended for Facilitator agenda tracking and true speaker markers. Presenter and Partner use the ready-to-read 4-block dialogue below; add one optional approved invited-but-absent account to demonstrate automatic absent-person `@mention`.
Before starting, select in Facilitator/Live Transcription the exact language actually spoken by the Presenter and Partner. When using the English script, select **English**; if delivering localized dialogue in another language, select that exact spoken language. A mismatch prevents AI notes from generating.

| Block | Ready-to-read dialogue |
| --- | --- |
| 1 — Covenants & ER-01 (1.5 min) | **Presenter:** “Meridian Retail Group Pte. Ltd. is at the 18 Dec 2026 pre-close credit committee. Flash YTD revenue is SGD 144.6M, up 19.4%; PBT is SGD 5.1M, down 27.8%; inventory is SGD 28.9M, up 41.2%; and trade receivables are SGD 13.5M, up 64.3%. ICR moved 3.2x to 2.4x against a 2.75x soft trigger, current ratio 1.31x to 1.19x against 1.25x, and DSO 58 to 63 days against 60.” **Partner:** “ER-01 is Open under Lidia Holloway. Email sets 17 Dec 2026, 17:00 SGT; the SharePoint tracker sets 18 Dec 2026, 12:00 SGT. Lee Gu must arbitrate, and I will keep both deadlines visible.” |
| 2 — Top 5 & ER-02/03/05 (1.5 min) | **Presenter:** “The exact Top 5 pre-close exposure is SGD 2,074,750: PCJ-2612-01 SGD 1,250,000; PCJ-2612-02 V0006 OldTech SGD 450,000; PCJ-2612-03A/B V0007 Harbour Legal SGD 200,000; PCJ-2612-04 SGD 99,900; and PCJ-2612-05A-C V0001 Pacific Freight SGD 74,850.” **Partner:** “ER-02 is Partial under Isaiah Langer by 17 Dec 2026, 15:00 SGT; the verbal assurance is unverified and the GRN/procurement chain is missing. ER-03 is Open under Lidia Holloway by 17 Dec 2026, 17:00 SGT for board disclosure and rate benchmark. ER-05 is Open, Unassigned, and due TBD: formal Harbour Legal invoices, service-period mapping, scope and approvals are still missing.” |
| 3 — ER-04 & ER-06 (1.5 min) | **Presenter:** “ER-04 is Blocked, Unassigned, due 18 Dec 2026, 09:00 SGT. It covers SGD 6.4M of inventory haircuts plus ageing and signed MY/TH count sheets.” **Partner:** “ER-06 is Partial under Diego Siciliani by 17 Dec 2026, 12:00 SGT. `FIN_POST_SG02` is confirmed on the 4/7/11 Dec night batches, but named-operator attribution and the remediation boundary remain unresolved.” |
| 4 — Facility boundary (1.5 min) | **Presenter:** “The adjusted eligible borrowing base is SGD 17.8M. The proposed 60-day bridge is a conditional SGD 18.0M, only SGD 0.2M above base. SGD 7.0M remains held pending closure of ER-01 through ER-06 and a separate decision.” **Partner:** “The full SGD 25.0M revolving working-capital renewal is not cleared or approved. The bridge is not ready and the held SGD 7.0M is not released.” |

Pacing: keep Recording and Live Transcription active for at least 5.5–6 minutes. Use each 1.5-minute block for the presenter/partner exchange plus a 15–20 second Facilitator timer/checkmark pause and a concise partner restatement of the next evidence gate. For the optional absent account, say its exact approved Teams display name aloud 2–3 times in the transcript and optionally echo it in chat; this gives Facilitator enough matching transcript text to create the automatic absent-person `@mention`.

Start Recording and Live Transcription; let Facilitator extract the agenda, check each topic and co-author live Loop Notes.

#### Route 2 — Solo Presenter Route

Follow [the optional-a-audio README](./data-files/optional-a-audio/README.md):

- Use `recap-5m30s.wav` with `Start-TeamsAudioWindow.ps1` in Edge, camera OFF, or `recap-5m30s.mp3` by phone/second device or optional VB-Cable.
- Set Teams Noise suppression to Low/Off, join a fresh organizer-only scheduled meeting, enable Recording and Live Transcription, and seed 4-topic agenda using `@Facilitator` in chat. Select the exact language actually spoken: use **English** for the English script or bundled English `optional-a-audio` tracks (`recap-5m30s` / `live-90s`); for the zero-tool solo read-aloud fallback in another language, select that exact spoken language.
- Verify **Meeting opening cue** and **Meeting closing cue** appear in that order in Live Transcription.
- Keep the actual recorded meeting at least five minutes for the Intelligent Recap AI summary (AI notes and follow-up tasks); `recap-5m30s.wav` includes a 30-second silent lead-in for Edge startup so you can start Recording and Live Transcription before the opening cue. `recap-5m30s` is synthesized through one microphone, so Teams shows one speaker; name and role cues drive the notes and the spoken dialogue cannot reproduce real multi-person timeline markers. Route 1 demonstrates true markers.
- `live-90s.mp3/.wav` is only a quick 1-minute `Meet now` private Meeting Copilot fallback. `Meet now` does not support Facilitator, and `live-90s` is under the 5-minute minimum required for an Intelligent Recap AI summary. This is not a claim that `Meet now` can never have transcript-based Intelligent Recap; the 90-second demo payload itself is too short for the AI summary.
- **Zero-tool full-length solo read-aloud fallback:** with no TTS or Edge scripts, hold an organizer-only scheduled Teams meeting with Facilitator, Recording and Live Transcription enabled, and read all 4 blocks of the Route 1 script aloud over **5.5–6 minutes**. State each speaker name and role prefix before the dialogue. Select **English** for the English script; for localized Route 1 dialogue in another language, select the exact language actually spoken. This read-aloud meeting can support the full 5-minute AI-summary experience without synthetic audio.

**Hands-on desktop Facilitator walkthrough**

1. **Enable and verify `[GA]`:** Turn on Facilitator, confirm/select the exact spoken language in the in-meeting Facilitator language prompt or transcription settings (for Route 1 or the zero-tool Route 2 solo read-aloud fallback in another language, select that exact spoken language; use **English** for the English script or bundled English tracks `recap-5m30s` / `live-90s`), then start Recording and Live Transcription. Confirm the **Notes** icon switches to the AI-generated notes icon. A mismatched language selection prevents AI notes from generating.
2. **Agenda detection, stage timer, topic checkmarks and reminders `[GA]`:** Verify Facilitator detects the 4 topics and shows 1.5-minute blocks with topic checkmarks on stage. Point out midway, wrap-up and overrun reminders. Run `@Facilitator, add a timer for 2 minutes`; pause/reset/stop as needed and show the standalone countdown.
3. **Live co-authored Loop Notes `[GA]`:** Use the **Notes** tab to show decisions, open questions, insights and follow-up tasks populate. Edit one note; explain that the live `.loop` file is stored in the initiator's OneDrive `Meetings` folder.
4. **Shared `@Facilitator` Q&A `[GA]`:** Run **Prompt 22** for meeting/shared-file synthesis and **Prompt 23** for a web-grounded benchmark separated from Meridian facts.
5. **Absent participant `@mention` `[GA]`:** Route 1 mentions the absent approved account multiple times; Facilitator can automatically `@mention` the invited person. Route 2 explains this behavior but cannot create a real absent-person marker.
6. **Planner task capture `[Public Preview]`:** Show tasks in Notes and use **Accept to sync** to Planner. Run **Prompt 24a** to create, assign or query tasks in the meeting Planner plan.
7. **Document/deck generation:** Run **Prompt 24b-1** for a Word document `[GA]`; document creation can take several minutes and may ask for clarification in **Ask Facilitator**. Use **Prompt 24b-2** only for the optional PowerPoint deck `[Public Preview]`. Trigger Word generation in Phase 2 and inspect or use a pre-generated same-tenant copy in Phase 3.
8. **Loop file deprecation:** State that Loop **file** generation via `@Facilitator` was discontinued July 31, 2026. Live Loop **Notes** remain `[GA]` and unaffected.
9. **Private Meeting Copilot pane `[GA]`:** In the Teams desktop app, open the pane and use **Open private Copilot in new window** to pop it out. Run **Prompt 25** there. In Route 2A, when the meeting is opened in Teams web/Edge (for example via `Start-TeamsAudioWindow.ps1`), use the **inline Copilot pane on the right side** of the meeting window instead; that pane has no desktop pop-out control. Contrast private gap checking with shared Facilitator answers, and manually compare Meeting Copilot output with the two DOCX pre-reads and SharePoint tracker. Late-join catch-up appears after more than 5 minutes. Use Open in Word for more than 1,300 characters or Open in Excel for tables.

**Extended Facilitator Capabilities & Governance Reference Table (Dec 2026)**

| Surface / control | Reference behavior | Badge |
| --- | --- | --- |
| Teams Mobile (iOS/Android) | Capture in-person discussions/action items and transcribe with speaker attribution. Set iOS **Mic Mode = Standard**. | `[GA]` |
| Teams Rooms | Front-of-room chat, live notes and timers. Teams Rooms Pro adds one-tap in-person notes, voice invocation and room readiness checks. | Chat/notes/timers `[GA]`; in-person `[Public Preview]`, Rooms Pro |
| Verbal Phishing Protection | External-meeting monitoring and alerts for social-engineering/share restrictions. | `[Public Preview]` |
| MCP tool/agent extensibility | Connect Facilitator to external apps/agents and cross-app actions. | `[Expanding]` |
| Governance/platform limits | Scheduled meetings only; one spoken language; encrypted sensitivity labels block auto-agenda; live notes not auto-collected in Purview eDiscovery and do not inherit copy/paste block or watermark settings. | Platform limit |

### Phase 3 — After the Meeting (4–5 min)

**Pre-processed Recap & Word-minutes readiness**

Cloud processing for a ≥5-minute transcribed meeting and `@Facilitator` Word document generation can take several minutes. The demo keeps **Recording + Live Transcription** enabled together for the full Recap experience: video playback, Speakers timeline bars, Topics & Chapters, and Video recap (which requires ≥10 minutes recorded and transcribed). The post-meeting Intelligent Recap AI summary (AI notes and follow-up tasks) requires a transcribed meeting lasting 5 minutes or longer in a supported language. Before a live 15–20-minute run, pre-record a same-tenant meeting and keep one already-processed Recap and pre-generated Word minutes ready for Phase 3. Do not block a timed demo while waiting for cloud processing.

1. **Recap & Meeting Recaps `[GA]`:** Open **Recap** from meeting chat/calendar or pinned **Meeting Recaps** in the Teams sidebar (last 30 days). Review **Speakers**, **Topics & Chapters**, and personalized timeline markers for `@` mentions, join/leave and screen share.
   - Route 1: real multi-person recordings demonstrate distinct speaker bars and personalized markers.
   - Route 2: single-mic synthetic playback appears as one speaker; use spoken names/roles to explain notes and tasks.
   - Personalized name-mention (`@`) markers require the spoken name in the transcript to match an attendee's Teams display name and require recording or transcription. **Speakers** bars distinguish actual separate Teams participants, not role labels inferred from one synthetic voice.

2. **AI summary, Live Notes & Custom summary `[GA]`:** Compare the post-meeting AI summary (≥5 transcribed minutes) with Facilitator's live co-authored Loop Notes. In `Recap` → `Custom summary` → `Create template`, use **Prompt 26** to build `FSI Credit Committee Minutes` with Decision Boundary, Covenant Impact, Top 5 Exceptions, ER-01–06 Owner Matrix and Held Tranche Conditions, then **Preview** → **Save and Apply**.

3. **Recap Copilot, evidence reconciliation & exports `[GA]`:** Run **Prompt 27** in Recap/Meeting Chat Copilot. It can read the recorded meeting transcript and meeting chat, including up to 24 hours of pre-meeting chat after transcription. It does not directly read the shared Meridian DOCX pre-reads or SharePoint evidence; manually cross-check owners, statuses and dates against the two DOCX pre-reads and SharePoint `Evidence Request Tracker`; show **Open in Word** (>1,300 chars) or **Open in Excel** (tables). If showing a recording, start recording or enable automatic recording for that meeting and verify the resulting recording opens and plays as the Presenter; otherwise omit the recording from the demo. Verify shared files are accessible to the Presenter. After the Teams recap artifacts are ready, open the same **past event in Outlook Calendar** (New Outlook or Outlook on the web) to view **Meeting Recap in Outlook Calendar**, including the meeting summary, transcript, recording and shared file links directly from Calendar. Official exclusions include non-Teams meetings, ad-hoc calls, Teams channel meetings and M365 Group calendars.

4. **Formal minutes, deck, Planner sync & email:** Inspect the Phase 2 Word minutes or run **Prompt 28** with `@Facilitator` post-meeting for formal Word Meeting Minutes `[GA]` or an executive PowerPoint deck `[Public Preview]`. Accept the Notes task sync to Planner `[Public Preview]`. In `Recap` → `Share` → `Share to email` `[GA]`, demonstrate an Outlook recap email draft, then **Save draft only — do not send**.

**Reference-only Recap variants**

- **Audio recap `[Public Preview]`:** podcast-style summary for up to 8 scheduled meetings, stored 60 days in OneDrive.
- **Video recap `[GA]`:** requires a ≥10-minute recorded and transcribed meeting.
- **Intelligent recap without saving a transcript:** reference-only; use **Allow Copilot and Facilitator = Only during the meeting** with no saved recording/transcript. This differs from this demo's **During and after the meeting** setting.
- **Meeting memory `[Preview / TAP]`:** reference-only; verify tenant access before mentioning.

<details>
<summary><strong>Check example — Optional A ground truth</strong></summary>

**Meridian & facility**

- Meridian Retail Group Pte. Ltd.; Standalone Pre-Close Credit Facility Review, 2026-12-08 to 2026-12-15; 18 Dec 2026 Pre-Close Credit Committee.
- Revolving Working Capital Facility: full SGD 25.0M, not cleared or approved.
- Adjusted eligible borrowing base SGD 17.8M; conditional 60-day bridge SGD 18.0M (SGD 0.2M above base); SGD 7.0M held; bridge is not approved/ready and held release is separate.

**Flash YTD & covenants**

- Revenue SGD 144.6M (+19.4%), PBT SGD 5.1M (-27.8%), Inventory SGD 28.9M (+41.2%), Trade Receivables SGD 13.5M (+64.3%).
- ICR `3.2x → 2.4x` vs `2.75x` soft trigger.
- Current Ratio `1.31x → 1.19x` vs `1.25x` minimum.
- DSO `58 → 63 days` vs `60-day` maximum.

**Top 5 & ER matrix**

- Exact Top 5 exposure: SGD 2,074,750:
  - PCJ-2612-01: SGD 1,250,000
  - PCJ-2612-02 V0006 OldTech: SGD 450,000
  - PCJ-2612-03A/B V0007 Harbour Legal: SGD 200,000
  - PCJ-2612-04: SGD 99,900
  - PCJ-2612-05A-C V0001 Pacific Freight: SGD 74,850
- ER-01: Open — Lidia Holloway — conflicting email deadline `17 Dec 2026, 17:00 SGT` vs SharePoint tracker `18 Dec 2026, 12:00 SGT`; Lee Gu arbitrates.
- ER-02: Partial — Isaiah Langer — `17 Dec 2026, 15:00 SGT`; verbal assurance unverified, GRN/procurement chain missing.
- ER-03: Open — Lidia Holloway — `17 Dec 2026, 17:00 SGT`; board disclosure and rate benchmark.
- ER-04: Blocked — Unassigned — `18 Dec 2026, 09:00 SGT`; SGD 6.4M inventory haircuts require ageing plus signed MY/TH count sheets.
- ER-05: Open — Unassigned — due TBD; Harbour Legal formal invoices, service-period mapping, scope and approvals.
- ER-06: Partial — Diego Siciliani — `17 Dec 2026, 12:00 SGT`; `FIN_POST_SG02` confirmed on 4/7/11 Dec night batches; named-operator attribution and remediation boundary unresolved.

Manually reconcile every meeting or Copilot output against SharePoint `Evidence Request Tracker`. Do not convert a conditional bridge or unresolved gate into approval or held-tranche release.

</details>

## Optional extension C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

**Prerequisites**

- Use an **already scheduled, preflighted upcoming 1:1 or content-rich demo meeting** that the Presenter can access.
- Preflight the organizer and attendees as authorized, non-shared demo identities only; never reuse a meeting that includes shared demo accounts.
- Never send invitations to shared demo accounts. Unsent drafts do not trigger Insights.
- Before class, verify **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**.

**Walkthrough**

1. Open the scheduled meeting event in New Outlook or Outlook on the web.
2. Inspect the **Prepare for this meeting** Insights card at the top.
3. Review Overview, Tasks, Actions, Recap, Topics and related emails/docs.
4. Click **Show more** to expand the rest of the Insights card, or select a **suggested prompt** to continue preparing with Copilot in chat.

**Fallback**

Direct **Copilot Chat prep** on the event is a **fallback** when proactive Insights are unavailable or unindexed. Use Prompt #29 only for this fallback. The Chat fallback is not evidence that the proactive Calendar Insights card works.
