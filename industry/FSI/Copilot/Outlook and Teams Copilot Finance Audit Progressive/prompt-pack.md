**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/prompt-pack.md) · [繁體中文](./locales/zh-TW/prompt-pack.md) · [日本語](./locales/ja/prompt-pack.md) · [한국어](./locales/ko/prompt-pack.md)

[Overview](./README.md) · [Lab guide](./lab.md) · **Prompt pack** · [Instructor guide](./instructor-guide.md) · [Data preview](./data-preview.md)

# Outlook & Teams Copilot progressive credit-finance-audit prompt pack

Use with the [README](./README.md), [Lab guide](./lab.md), and [Instructor guide](./instructor-guide.md).

## 1. Stage 1 — Thread summary

- **Where:** Outlook
- **Source / Thread:** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **State:** **Summary only — click numbered citations; do not send or modify an email.**

```text
Act as a credit analyst. Summarise the Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact email thread for the 18 Dec 2026 Pre-Close Credit Committee. Cite the emails by number and preserve exact amounts, ratios, dates and owners. Separate confirmed facts from unresolved evidence. Do not turn ER-01's deadline conflict or a file request into a completed result.
```

## 2. Stage 1 — Cross-thread inbox triage

- **Where:** Copilot Chat in Outlook
- **Source / Threads:** Revenue-reversal (5), vendor/disbursement exceptions (5), collateral and ERP access (4), and 18 Dec committee alignment (4)
- **State:** **Chat analysis only — no mailbox changes.**

**Four real email subject lines**

- `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
- `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
- `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`

```text
Across all recent Meridian Retail Pre-Close Review emails covering revenue reversal, vendor exceptions, collateral and ERP access, and the 18 Dec 2026 Credit Committee, build a Top 5 Pre-Close Exposure table for the committee. Include PCJ-2612-01 to PCJ-2612-05C, exact SGD amounts, the three adjusted covenant metrics, the ER-01 email-versus-list deadline conflict, and missing owners. Use ✓ Confirmed, ≈ Inferred, ? Assumed, ⇄ Conflicting and … Unresolved. Cite each source.
```

## 3. Stage 1 — Follow-up for exact ground truth

- **Where:** Copilot Chat in Outlook
- **Source / Threads:** All four Outlook threads plus SharePoint covenant and exception workbooks
- **State:** **Question answer only — verify citations.**

```text
Independently calculate and list the exact Top 5 Pre-Close Exposure total, the three adjusted covenant ratios (ICR, Current Ratio and DSO), and both ER-01 due timestamps from the four Outlook threads and the linked SharePoint covenant and exception workbooks. Return a compact table for learners to compare with the `<details>` Ground Truth, and cite every result rather than substituting a calendar summary.
```

## 4. Stage 2 — Draft with Copilot using the executive briefing

- **Where:** Outlook
- **Source / Thread:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **Source / SharePoint:** `/Meridian_PreClose_Executive_Briefing.docx`
- **State:** **Save as draft — do not send.**

```text
Draft a professional reply to this credit committee thread using /Meridian_PreClose_Executive_Briefing.docx. Explain that the SGD 25.0M full renewal is not supported on the current facts and recommend only that the committee consider a conditional 60-day SGD 18.0M bridge, with SGD 7.0M held and ER-01 through ER-06 unresolved. Cite the covenant ratios and the adjusted borrowing base. Do not promise approval or full capacity.
```

## 5. Stage 2 — Draft follow-up

- **Where:** Outlook draft composer
- **Source / Thread:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **Source / SharePoint:** Executive briefing and collateral workbook
- **State:** **Save as draft — do not send.**

```text
Make the draft concise and committee-ready. Add one explicit sentence for the SGD 0.2M difference between the SGD 18.0M bridge cap and the SGD 17.8M adjusted eligible borrowing base. End with a request for evidence owners to confirm their ER status before the 18 Dec 2026 committee.
```

## 6. Stage 2 — Coaching by Copilot

- **Where:** Outlook
- **Source / Thread:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **State:** **Coach only — do not send or alter the source email.**
- **UI action:** Clear To/Cc, paste the rough text into a clean email reply draft, select it, and click **Get coaching** in the inline Copilot menu (or toolbar Copilot icon → **Coaching by Copilot**) to review Tone, Reader Sentiment and Clarity; then run the prompt below.

Paste the following rough text first:

```text
The finance team has not proved anything and keeps wasting time. Meridian's excuses are not acceptable. We need to push through the full 25.0M now instead of hiding behind unfinished evidence. If the committee says no, they are blocking the relationship.
```

Then run:

```text
Coach this draft for Tone, Reader Sentiment and Clarity. Identify accusatory wording and recommend a neutral, professional rewrite that preserves the committee facts and never promises approval. Do not send or change the source email.
```

## 7. Stage 2 — Coached rewrite follow-up

- **Where:** Outlook draft composer
- **Source / Thread:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **State:** **Save as draft — do not send.**

```text
Rewrite the rough draft as a calm, accountable committee response. Preserve the exact facility amounts and terms, the covenant limits, the pending evidence and the distinction between recommendation, conditional approval and release of capacity.
```

## 8. Stage 3A — Schedule with Copilot

- **Where:** **New Outlook or Outlook on the web**, started from the 18 Dec committee alignment thread
- **Source / Thread:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **State:** **Save draft — do not send the meeting invitation.**
- **UI action:** Click **Schedule with Copilot** first to open the meeting window, then paste the agenda-optimization prompt into the Copilot agenda-assistance field in that window. Use the **Send dropdown arrow → Save as draft**; never press **Send**.

```text
From this credit committee thread, draft a 30-minute pre-close alignment meeting for the credit chair, credit lead, financial controller, credit analyst and relationship lead. Build an agenda that covers covenant reconciliation, the five exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Do not approve the meeting or promise committee clearance.
```

## 9. Stage 3A — Schedule follow-up

- **Where:** Meeting draft in New Outlook or Outlook on the web
- **Source / SharePoint:** `Evidence Request Tracker`
- **State:** **Save draft — do not send.**

```text
Use only the committee thread and the SharePoint Evidence Request Tracker for attendees, due dates and owners. Flag the ER-01 deadline conflict, ER-04 and ER-05 as Unassigned, and the ER-06 shared-profile control gate. Keep the committee record separate from facility approval.
```

## 10. Stage 3B — Calendar Event Form agenda draft

- **Where:** New Outlook or Outlook on the web → **Calendar → New event**
- **Source / Asset:** `/Meridian_PreClose_Executive_Briefing.docx`
- **State:** **Save draft or Discard — never send.**
- **UI action:** Enter the meeting title and demo attendees first. In the event description, open Copilot (**Alt+I** or the Copilot icon), select **Auto draft an agenda**, type `/` to select `/Meridian_PreClose_Executive_Briefing.docx`, and refine the agenda. Demonstrate **Adjust the tone or length** and `< Previous` / `Next >`; select **Keep it** to insert the chosen agenda version, or **Discard**. To save the meeting draft, use the **Send dropdown arrow → Save as draft**; never press **Send**.

```text
Using /Meridian_PreClose_Executive_Briefing.docx, draft a concise pre-close meeting agenda for the Meridian credit, finance and audit team. Cover covenant reconciliation, the Top 5 exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Keep the language committee-ready and do not represent the full SGD 25.0M renewal or the held capacity as approved.
```

## 11. Stage 3C — Block personal Focus Time in Outlook Calendar Copilot Chat

- **Where:** Copilot Chat in Outlook Calendar
- **Calendar scope:** Presenter's own primary calendar only
- **State:** **Save a personal 0-attendee block — no invite is sent.**
- **Safety:** The 45-minute block is for reviewing ER-01–06; delete test blocks after class if desired.

```text
Block a personal 45-minute Focus Time event on my primary calendar to review Meridian ER-01 through ER-06. Create 0-attendee, no-invite personal focus time only. Do not send an invitation or add anyone to the event.
```

## 12. Stage 3C — Chat-Assisted Scheduling slot check

- **Where:** Copilot Chat in Outlook Calendar
- **Calendar scope:** Lee Gu and Lidia Holloway, up to 2 attendees
- **State:** **Preview suggested slots only — never send.**

```text
Check free/busy and recommend a 30-minute slot with Lee Gu and Lidia Holloway to reconcile the ER-01 deadline conflict. Use up to 2 attendees only. Preview the suggested slots; do not send, schedule or reserve the meeting.
```

## 13. Stage 3D — Calendar Instructions natural-language rule

- **Where:** Copilot Chat in Outlook Calendar
- **State:** **Stop at the Copilot confirmation card — never click Approve.**
- **Settings check:** Inspect **Settings → Copilot → Calendar instructions** read-only; confirm tenant rollout availability before class.

```text
Auto-accept Credit Committee invites from Patti Fernandez when I am free.
```

Stop at the confirmation card. Do not approve the rule. Deleting it later does not undo actions already triggered.

## 14. Stage 4 — Teams Catch-Up in `Audit-and-Exceptions`

- **Where:** Microsoft Teams
- **Source / Channel:** `Audit-and-Exceptions`
- **Source / Thread:** Post 4 (latest) by Lee Gu, opening with `"please reconcile all five exception groups..."`, 12 Dec 2026, 11:00 SGT (Teams shows local time zone / weekday within ~7 days); replies by Lidia Holloway (11:45), Adele Vance (12:25), and Grady Archie (13:05 SGT).
- **State:** **Catch-Up read only — no Teams post.**

```text
Catch me up on this Audit-and-Exceptions reconciliation discussion started by Lee Gu on the five exception groups. Identify the five exception groups, the exact total SGD 2,074,750, owners, status and due dates. Click every citation and mark ER-04 and ER-05 as Unassigned. Do not infer closure from a draft or from a verbal claim.
```

## 15. Stage 4 — Audit citation check

- **Where:** Microsoft Teams
- **Source / Channel:** `Audit-and-Exceptions`
- **Source / SharePoint:** `Exception Exposure Schedule` and `Evidence Request Tracker`
- **State:** **Citation audit only — no Teams post.**

```text
Separate confirmed journal facts from unresolved evidence for PCJ-2612-01 through PCJ-2612-05C. Cite the exact post/reply or SharePoint row behind every amount. V0006 OldTech (PCJ-2612-02, SGD 450,000, ER-02 Partial) has only a reactivation request and verbal assurance, not a complete GRN/procurement chain; do not reduce the exposure on verbal assurance. V0007 Harbour Legal (PCJ-2612-03A/B, SGD 200,000, ER-05 Open/Unassigned, due TBD) needs two formal invoice IDs, service-period mapping, engagement scope and approval records; do not close it. V0001 Pacific Freight (PCJ-2612-05A-C, SGD 74,850) requires PO/receiving support and a near-threshold test; do not infer motive from the data alone. Preserve ER-03 Open and FIN_POST_SG02 ER-06 Partial.
```

## 16. Stage 4 — Teams Catch-Up in `Collateral-and-IT-Controls`

- **Where:** Microsoft Teams
- **Source / Channel:** `Collateral-and-IT-Controls`
- **Source / Thread:** Post 4 (latest) by Diego Siciliani, opening the `FIN_POST_SG02` ERP access chronology with `"close the FIN_POST_SG02 chronology..."`, 13 Dec 2026, 09:30 SGT; collateral calculation is in Post 3 by Alex Wilber. Replies: Joni Sherman (10:15), Patti Fernandez (10:55 SGT).
- **State:** **Catch-Up read only — no Teams post.**

```text
Catch me up on this Collateral-and-IT-Controls FIN_POST_SG02 ERP access chronology discussion started by Diego Siciliani. Trace FIN_POST_SG02 across 4 Dec, 7 Dec and 11 Dec; link it to PCJ-2612-03A/B, PCJ-2612-04 and PCJ-2612-01; and preserve the control gate separately from financial exposure. Cite the 11 Dec 23:48 reversal and the ER-06 Partial state. Do not treat an access log as complete unless a named operator and remediation boundary are confirmed.
```

## 17. Stage 4 — Verified facts versus unverified speech

- **Where:** Microsoft Teams
- **Source / Channels:** `Audit-and-Exceptions` and `Collateral-and-IT-Controls`
- **State:** **Classification only — no Teams post.**

```text
List only:
1. confirmed facts directly supported by selected posts/replies or SharePoint sources;
2. incomplete evidence gaps: V0006 OldTech (reactivation request and verbal assurance only; no complete GRN/procurement chain, and no amount reduction on verbal assurance), V0007 Harbour Legal (duplicate-summary descriptions only; missing two formal invoice IDs, service-period mapping, engagement scope and approval records), and V0001 Pacific Freight (PO/receiving support and whether it avoided the SGD 25,000 dual-approval threshold need testing; no subjective motive from the data alone);
3. confirmed shared-account facts and unresolved named-operator attribution for FIN_POST_SG02;
4. missing-owner items, especially ER-04 and ER-05.
Use ✓ Confirmed, ≈ Inferred, ? Assumed, ⇄ Conflicting and … Unresolved. Cite every row.
```

## 18. Stage 5 — Rewrite messy escalation notes

- **Where:** Teams `General` channel compose box
- **Source / Channel:** `General`
- **State:** **Rewrite only — do not Post or send.**

Paste the raw notes from the [Lab guide](./lab.md), then run:

```text
Rewrite this only inside the Teams compose box. Preserve all exact amounts, 18 Dec committee timing and ER-01 to ER-06 statuses. Use ✓ Confirmed, ≈ Inferred, ? Assumed, ⇄ Conflicting and … Unresolved. Name ER-04 and ER-05 as Unassigned. End with an owner and next action for each unresolved item. Do not add approval language or call the bridge ready.
```

## 19. Stage 5 — Concise professional adjustment

- **Where:** Teams `General` channel compose box
- **Source / Channel:** `General`
- **State:** **Adjust only — do not Post or send.**

```text
Adjust the rewrite to Concise and then Professional. Make a high-level committee summary for a credit, finance and audit audience. Preserve the exact ER owners, due dates and status labels; keep the SGD 25.0M renewal separate from the conditional SGD 18.0M 60-day bridge and held SGD 7.0M tranche.
```

## 20. Optional A (Phase 1 — Before Meeting) — Pre-Meeting Context & Briefing

- **Where:** Prepare for this meeting (Copilot Chat from Outlook/Teams Calendar event form) or M365 Copilot Chat
- **Source / Meeting:** dedicated Meridian meeting, two pre-read files and meeting chat
- **State:** **Briefing only — no meeting, invite or approval action.**
- **Note:** Meeting-chat Copilot reads meeting chat text only; sharing or attaching a DOCX in meeting chat does not make the DOCX contents readable by Meeting Copilot or Recap Copilot. Keep the two Meridian DOCX files as sources for `Prepare for this meeting` or M365 Copilot Chat.

```text
Prepare a concise 1-minute Meridian pre-close credit briefing for the 18 Dec 2026 committee. Use the Meridian Pre-Close Executive Briefing and Meridian IT/Collateral Notes. State the flash YTD numbers (SGD 144.6M revenue +19.4%; SGD 5.1M PBT -27.8%; SGD 28.9M inventory +41.2%; SGD 13.5M trade receivables +64.3%), adjusted covenants (ICR 3.2x to 2.4x vs 2.75x; current ratio 1.31x to 1.19x vs 1.25x; DSO 58 to 63 days vs 60), and facility boundary (SGD 17.8M base; conditional 60-day SGD 18.0M bridge; SGD 7.0M held; SGD 25.0M renewal not cleared). Ask three pointed questions and list open ER-01–ER-06 gates with owner, status, due date and next evidence. Separate confirmed data from unverified speech.
```

## 21. Optional A (Phase 1 — Before Meeting) — Draft 6-Minute Timed Agenda for Facilitator

- **Where:** New Outlook or Outlook on the web; Copilot in meeting description
- **Source / Meeting:** `/Meridian_PreClose_Executive_Briefing.docx` and `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`
- **State:** **Draft agenda only — attendee and invite changes remain manual.**

```text
Auto draft a 6-minute timed agenda for Meridian 18 Dec Pre-Close Credit Alignment. Use exactly 1.5 minutes for each of: (1) covenant impact and the ER-01 deadline conflict, (2) Top 5 exceptions and ER-02/ER-03/ER-05 evidence gaps, (3) ER-04 collateral haircuts and ER-06 FIN_POST_SG02 control gate, and (4) conditional 60-day SGD 18.0M bridge versus held SGD 7.0M boundary and next actions. Cite the referenced executive briefing and IT/collateral notes. Preserve all conflicting dates and mark Unassigned/TBD items as unresolved. Do not approve or release a facility.
```

## 22. Optional A (Phase 2 — During Meeting) — @Facilitator Agenda, Timer & Live Meeting Q&A

- **Where:** shared meeting chat with `@Facilitator`; Recording/Live Transcription enabled
- **Source / Meeting:** agenda, live transcript, shared files and live Loop Notes
- **State:** `[GA]` **shared answer — no private advisory or approval action.**

**Agenda seed (solo/organizer-only route):**

```text
@Facilitator, here's the agenda: 1) Covenant impact & ER-01 (1.5 min); 2) Top 5 exceptions & ER-02/03/05 (1.5 min); 3) ER-04 collateral haircuts & ER-06 FIN_POST_SG02 control gate (1.5 min); 4) Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions (1.5 min).
```

Select `@Facilitator` in the Teams chat mention menu before pasting the agenda seed. Do not send a plain-text copy without the live agent mention.

**Timer and live Q&A:**

```text
@Facilitator, add a timer for 2 minutes.
```

```text
@Facilitator, in the shared meeting chat, synthesize the live discussion and shared Meridian files: list decisions, open evidence gates, exact owners and due dates, and separately mark unverified speech. Include ER-01's 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict, ER-04/ER-05 Unassigned and ER-06 FIN_POST_SG02. Cite meeting evidence and any files shared in this meeting; do not fabricate citations from unshared SharePoint lists—verify manually against the SharePoint Evidence Request Tracker. Keep the full SGD 25.0M renewal separate from the conditional SGD 18.0M 60-day bridge.
```

## 23. Optional A (Phase 2 — During Meeting) — @Facilitator Web-Grounded Benchmark Q&A

- **Where:** shared `@Facilitator` meeting chat
- **Source / Meeting:** web benchmark content + clearly separated Meridian meeting facts
- **State:** `[GA]` **benchmark context only — not credit advice or an approval.**
- **Use:** Type `@Facilitator` and select the agent from the Teams mention menu before pasting the prompt body; plain text is not a live mention.

```text
@Facilitator, search trusted, public web sources for a high-level credit-committee condition-precedent benchmark: covenant reporting, independent inventory evidence, control remediation and formal collateral/legal documentation. Separate each external benchmark from Meridian's exact facts. Do not apply an external recommendation to Meridian as an approval. Cite the benchmark source, and retain Meridian's source/owner/due-date ground truth: ER-01–ER-06, ER-01's conflicting 17/18 Dec dates, ER-04/ER-05 Unassigned, and FIN_POST_SG02. Finish with a “Held until” checklist for the SGD 7.0M tranche and an explicit no-approval statement.
```

## 24. Optional A (Phase 2 — During Meeting) — @Facilitator Planner Task Sync [Public Preview] & In-Meeting Word / PowerPoint Draft

### 24a — Planner task capture `[Public Preview]`

- **Where:** shared meeting chat and Facilitator Notes
- **Source / Meeting:** live decisions, owners and due dates
- **State:** `[Public Preview]` **create/assign/query tasks only; show Accept to sync in Notes.**
- **Use:** Select the live `@Facilitator` mention in Teams, then paste one prompt body below.

```text
@Facilitator, from the live Meridian discussion create an owner-mapped follow-up task matrix in the meeting's Planner plan. Include ER-01 (owner Lidia Holloway; Lee Gu arbitrates the conflicting 17 Dec 2026, 17:00 SGT and 18 Dec 2026, 12:00 SGT deadlines), ER-02 (Isaiah Langer, 17 Dec 2026, 15:00 SGT), ER-03 (Lidia Holloway, 17 Dec 2026, 17:00 SGT), ER-04 (Unassigned, 18 Dec 2026, 09:00 SGT), ER-05 (Unassigned, due TBD) and ER-06 (Diego Siciliani, 17 Dec 2026, 12:00 SGT). For each, include status, exact evidence needed, due date and next action. Do not mark any task complete until SharePoint Evidence Request Tracker status is manually verified.
```

### 24b-1 — In-meeting Word `[GA]` draft

- **Where:** `@Facilitator` shared meeting chat
- **Source / Meeting:** transcript, live Loop Notes and shared pre-read files
- **State:** **document draft only; generation may take several minutes.**
- **Note:** Loop file generation via `@Facilitator` was discontinued July 31, 2026; live Loop Notes remain `[GA]`.

```text
@Facilitator, create a formal Word document named Meridian 18 Dec Pre-Close Credit Committee Minutes. Use the transcript and live notes, include covenant impact, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, the SGD 17.8M adjusted base, conditional 60-day SGD 18.0M bridge, SGD 0.2M gap and held SGD 7.0M. If asked, clarify “Use the transcript for discussion and the SharePoint Evidence Request Tracker for ground-truth status; do not approve or release any tranche.” No live `@Facilitator` Loop .loop file is requested.
```

### 24b-2 — Optional in-meeting PowerPoint `[Public Preview]` draft

- **Where:** `@Facilitator` shared meeting chat
- **State:** `[Public Preview]` **use only after the tenant toggle is enabled; deck is a draft.**

```text
@Facilitator, create a five-slide executive deck titled Meridian 18 Dec Bridge Boundary. Use Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, FIN_POST_SG02 and the conditional/held capacity boundary. Mark the deck as a draft and require manual SharePoint Evidence Request Tracker verification before sharing.
```

## 25. Optional A (Phase 2 — During Meeting) — Private Meeting Copilot Gap Check & Boundary Verification

- **Where:** Private Meeting Copilot pane (inline in Teams web/Edge; desktop pop-out available in Teams desktop app)
- **Source / Meeting:** live meeting transcript and meeting chat (including up to 24h pre-meeting chat once transcribed)
- **State:** `[GA]` **private analysis only — no shared post or approval.**

```text
As a private gap check for me, build this output from the live meeting transcript and meeting chat only. Do not reconcile against the Meridian executive briefing or IT/collateral notes inside Meeting Copilot, and do not assume direct access to shared DOCX or SharePoint files. Show only: (1) confirmed versus unverified facts, (2) ER-01–ER-06 owner/status/deadline exceptions, (3) the exact Top 5 total and PCJ IDs, (4) ICR/current ratio/DSO breaches, and (5) the SGD 17.8M base, SGD 0.2M gap, conditional SGD 18.0M 60-day bridge and SGD 7.0M held. Explicitly verify that the SGD 25.0M full renewal is neither cleared nor approved and that the bridge is not ready. Cite only transcript and meeting-chat evidence, and keep the ER-01 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict visible. The presenter must manually compare this output against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`; do not present those pre-reads or tracker items as if Meeting Copilot retrieved them.
```

## 26. Optional A (Phase 3 — After Meeting) — Custom Summary Template Prompt (Recap → Custom summary)

- **Where:** Recap → Custom summary → Create template
- **Source / Meeting:** transcript, attendees, recording and up to 24h pre-meeting chat
- **State:** `[GA]` **saved summary template only; Preview before applying.**

```text
Create and preview the “FSI Credit Committee Minutes” template with these sections: Decision Boundary; Covenant Impact; Top 5 Exceptions; ER-01–ER-06 Owner Matrix; Held Tranche Conditions; Open Questions; and Next Actions. Include exact owner, status, due date, source and committee impact for each ER row. Preserve the ER-01 conflicting deadlines, mark ER-04/ER-05 Unassigned and preserve FIN_POST_SG02 attribution/remediation status. State the base, gap, conditional bridge and held SGD 7.0M separately, and never convert the conditional bridge or unresolved gates into approval. Save and Apply to the meeting series only after Preview.
```

## 27. Optional A (Phase 3 — After Meeting) — Recap Copilot Evidence-Led Committee Matrix

- **Where:** Recap Copilot or Meeting Chat Copilot; then the same past event in Outlook Calendar
- **Source / Meeting:** recorded meeting transcript and meeting chat (including up to 24h pre-meeting chat)
- **State:** `[GA]` **review matrix only — manual Evidence Request Tracker cross-check required.**
- **Preflight:** Use a private scheduled Teams demo meeting with Live Transcription, organizer and attendees preflighted as authorized, non-shared demo identities only—never a meeting containing shared demo accounts. The meeting must last at least 5 minutes for the Teams AI summary/Recap threshold; preflight Recording enabled and shared files accessible to the Presenter.
- **Outlook check:** In New Outlook or Outlook on the web, open the same past event and view Meeting Recap for summary, transcript, recording and shared file links directly from Calendar; official exclusions include non-Teams meetings, ad-hoc calls, Teams channel meetings and M365 Group calendars.

```text
Create an evidence-led 18 Dec Meridian Credit Committee Matrix strictly from the recorded meeting transcript and meeting chat. Include columns: Decision; Confirmed/Unconfirmed; Owner; Due Date; Source Citation; Committee Impact; and Hold/Escalate/Release. Include flash YTD, all three covenant results, exact Top 5/PCJ exposure, ER-01–ER-06 statuses and owners, ER-01's conflicting deadlines, ER-06 FIN_POST_SG02, the SGD 17.8M base, SGD 0.2M gap, conditional 60-day SGD 18.0M bridge and held SGD 7.0M only when those facts are supported by the meeting transcript or meeting chat; do not assume access to shared DOCX or SharePoint files and do not fabricate citations from unshared SharePoint lists. Separate an external benchmark from Meridian evidence. Do not present the bridge as approved or ready, the full SGD 25.0M renewal as cleared, or held-tranche release as a decision. The presenter must manually cross-check every owner/status/date row and the facility boundary against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`.
```

## 28. Optional A (Phase 3 — After Meeting) — @Facilitator Post-Meeting Formal Word Minutes [GA] & Executive Deck [Public Preview]

- **Where:** meeting chat via `@Facilitator` post-meeting
- **Source / Meeting:** recap, transcript, live notes and shared pre-read files
- **State:** **draft output in OneDrive; review and cross-check before sharing.**
- **Use:** Select the live `@Facilitator` mention in Teams before pasting either prompt below.

**Word Meeting Minutes `[GA]`:**

```text
@Facilitator, create formal Word Meeting Minutes for the 18 Dec 2026 Meridian Pre-Close Credit Committee. Include attendance and discussion summary, Decision Boundary, exact covenant impacts, Top 5/PCJ exposure, ER-01–ER-06 owner/status/due-date matrix and unresolved evidence items. Encode ER-01 as Open, owner Lidia Holloway, Lee Gu as arbitrator, email 17 Dec 2026, 17:00 SGT versus tracker 18 Dec 2026, 12:00 SGT; ER-02 as Partial, Isaiah Langer, 17 Dec 2026, 15:00 SGT; ER-03 as Open, Lidia Holloway, 17 Dec 2026, 17:00 SGT; ER-04 as Blocked, Unassigned, 18 Dec 2026, 09:00 SGT; ER-05 as Open, Unassigned, due TBD; ER-06 as Partial, Diego Siciliani, 17 Dec 2026, 12:00 SGT. Include conditional 60-day SGD 18.0M bridge, SGD 17.8M base, SGD 0.2M gap and held SGD 7.0M. Use the SharePoint Evidence Request Tracker only for manual ground-truth cross-check; do not state that the bridge or full SGD 25.0M renewal is approved.
```

**Executive deck `[Public Preview]`:**

```text
@Facilitator, create an executive PowerPoint deck that presents only the Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 action matrix, FIN_POST_SG02 control gate and held/conditional capacity boundary. Use one slide for open evidence, one slide for bridge/held-tranche conditions and one final slide stating that the full SGD 25.0M renewal is not cleared or approved. Mark the deck as a draft and require manual source verification before sharing.
```

## 29. Optional C — Prepare for your meeting Copilot Chat fallback

- **Where:** Copilot Chat opened directly on an already scheduled meeting event in New Outlook or Outlook on the web
- **Prerequisites:** Use a preflighted upcoming 1:1 or content-rich demo meeting that the Presenter can access. Preflight the organizer and attendees as authorized, non-shared demo identities only; never reuse a meeting that includes shared demo accounts. Never send invites to shared demo accounts; unsent drafts do not trigger Insights. Verify Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings before class.
- **State:** **Fallback only — use when proactive Insights are unavailable or unindexed; this does not prove that the Calendar Insights card works.**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```

Copilot proposes; the team verifies. Training exercise only, not credit, audit or legal advice.
