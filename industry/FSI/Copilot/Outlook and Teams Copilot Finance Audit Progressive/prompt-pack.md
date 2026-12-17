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
- **Source / Thread:** The reconciliation discussion posted 12 Dec 2026 at 11:00 SGT, including replies at 11:45, 12:25 and 13:05
- **State:** **Catch-Up read only — no Teams post.**

```text
Catch me up on this 12 Dec 2026 Audit-and-Exceptions discussion. Identify the five exception groups, the exact total SGD 2,074,750, owners, status and due dates. Click every citation and mark ER-04 and ER-05 as Unassigned. Do not infer closure from a draft or from a verbal claim.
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
- **Source / Thread:** The collateral and ERP chronology posted 13 Dec 2026 at 09:30 SGT, including replies at 10:15 and 10:55
- **State:** **Catch-Up read only — no Teams post.**

```text
Catch me up on this 13 Dec 2026 Collateral-and-IT-Controls discussion. Trace FIN_POST_SG02 across 4 Dec, 7 Dec and 11 Dec; link it to PCJ-2612-03A/B, PCJ-2612-04 and PCJ-2612-01; and preserve the control gate separately from financial exposure. Cite the 11 Dec 23:48 reversal and ER-06 Partial state. Do not treat an access log as complete unless a named operator and remediation boundary are confirmed.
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

## 20. Stage 6 — M365 Copilot cross-app synthesis

- **Where:** Teams — M365 Copilot cross-app chat
- **Source / Outlook:** Four thread groups: revenue-reversal review, vendor/disbursement exceptions, collateral and ERP access, and 18 Dec committee alignment
- **Source / Teams:** `General`, `Audit-and-Exceptions`, `Collateral-and-IT-Controls`
- **Source / SharePoint:** Executive briefing, IT/collateral notes, covenant workbook, exception workbook, collateral workbook, Evidence Request Tracker, Credit Committee Decision Log
- **State:** **Chat result only — no meeting, email or post action.**

```text
Act as a credit committee secretary. Across the four Outlook threads, three Teams channels and the listed SharePoint briefing, workbooks and Lists, identify every cross-channel contradiction and every unresolved item. Produce a one-page 18 Dec Credit Committee Pre-Read & Action Matrix. For each row show Status Label, exact source citation, exposure or ratio, owner, due date, next action and committee impact. Keep the full SGD 25.0M renewal separate from a conditional SGD 18.0M 60-day bridge. Do not present the bridge as approved or ready.
```

## 21. Stage 6 — Pre-Read follow-up

- **Where:** Teams — M365 Copilot cross-app chat
- **Source / All:** Four Outlook threads, three Teams channels and SharePoint evidence
- **State:** **Review output only — no send/post/schedule action.**

```text
Order the page by committee decision dependency: covenant, five exception groups, ER-01–06, ERP control gate, collateral capacity and held tranche. Reconcile the PCJ and ER totals exactly. Make a final column for “Release / Hold / Escalate” and include the 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT ER-01 conflict. Link each citation to an exact email, Teams post/reply or SharePoint item.
```

## 22. Optional A — Meeting Copilot during the meeting

- **Where:** Live Teams meeting with Meeting Copilot enabled
- **Source / Meeting:** calendar, transcript and meeting chat
- **State:** **Live summary only — no invitation or meeting action.**

```text
List the decisions, open evidence gates, owners and due dates discussed so far. Separate confirmed facts from unverified speech and mark ER-04 and ER-05 as Unassigned. Cite meeting evidence and the SharePoint ER tracker.
```

## 23. Optional A — Meeting follow-up

- **Where:** Live Teams meeting
- **Source / Meeting:** meeting chat and supporting SharePoint sources
- **State:** **Live meeting review only — no approval.**

```text
Summarise the committee boundary: SGD 25.0M is not cleared, the conditional bridge is SGD 18.0M for 60 days, and SGD 7.0M remains held. Confirm the SGD 0.2M gap to the SGD 17.8M adjusted borrowing base and list next actions.
```

## 24. Optional A — Post-meeting Intelligent Recap / Outlook Calendar Recap

- **Where:** Post-meeting Teams Intelligent Recap, then the same past event in Outlook Calendar
- **Source / Meeting:** attendance, transcript, meeting chat and linked SharePoint evidence
- **Preflight:** Use a private scheduled Teams demo meeting with Live Transcription, organizer and attendees preflighted as authorized, non-shared demo identities only—never a meeting containing shared demo accounts. The meeting must last at least 5 minutes for the Teams AI summary/Recap threshold; preflight Recording enabled and shared files accessible to the Presenter.
- **State:** **Post-meeting recap review only — no meeting or facility approval.**
- **Outlook check:** In New Outlook or Outlook on the web, open the same past event and view Meeting Recap for summary, transcript, recording and shared file links; official exclusions include non-Teams meetings, ad-hoc calls, Teams channel meetings and M365 Group calendars.

```text
Create an evidence-led recap with: decision, owner, due date, status, source citation and committee impact. Do not convert a conditional bridge or unresolved ER gate into an approval. Preserve the full renewal versus bridge distinction.
```

## 25. Optional C — Prepare for your meeting Copilot Chat fallback

- **Where:** Copilot Chat opened directly on an already scheduled meeting event in New Outlook or Outlook on the web
- **Prerequisites:** Use a preflighted upcoming 1:1 or content-rich demo meeting that the Presenter can access. Preflight the organizer and attendees as authorized, non-shared demo identities only; never reuse a meeting that includes shared demo accounts. Never send invites to shared demo accounts; unsent drafts do not trigger Insights. Verify Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings before class.
- **State:** **Fallback only — use when proactive Insights are unavailable or unindexed; this does not prove that the Calendar Insights card works.**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```

Copilot proposes; the team verifies. Training exercise only, not credit, audit or legal advice.
