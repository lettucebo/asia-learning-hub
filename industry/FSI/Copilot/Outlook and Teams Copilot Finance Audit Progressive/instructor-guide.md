**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/instructor-guide.md) · [繁體中文](./locales/zh-TW/instructor-guide.md) · [日本語](./locales/ja/instructor-guide.md) · [한국어](./locales/ko/instructor-guide.md)

[Overview](./README.md) · [Lab guide](./lab.md) · [Prompt pack](./prompt-pack.md) · **Instructor guide** · [Data preview](./data-preview.md)

# Instructor guide

## Before the session

- Confirm every learner has an M365 Copilot licence.
- Confirm New Outlook or Outlook on the web and Teams are available, and that the presenter can open the Meridian Credit & Audit Workspace.
- Verify the two SharePoint DOCX assets, three provided workbooks, `Evidence Request Tracker` and `Credit Committee Decision Log`.
- Confirm the four Outlook threads contain 18 emails and that the revenue-reversal thread displays the expected `Summary by Copilot` citations.
- Run one prompt from the [Prompt pack](./prompt-pack.md) before the session and keep a successful Copilot result open as fallback.
- Rehearse the ER-01 deadline conflict, the five exception groups and the full-renewal versus bridge wording.
- Leave all send, post and meeting invite actions disabled in the main 52-minute path. Multi-attendee email replies and meeting invitations (Stages 2, 3A, 3B and 3C slot search) are Save draft / preview only — never send to shared demo accounts.
- Personal 0-attendee calendar blocks (3C Focus Time and 3D Auto-Reschedule test) are saved only on the Presenter's own primary calendar, with no invites sent; delete test blocks after class if desired.
- Calendar Instructions (3D) stop at the Copilot confirmation card — never click Approve — and Settings is read-only. Confirm tenant rollout availability before class.
- For Optional A and Optional C, preflight that both the private scheduled Teams demo meeting and the already-scheduled upcoming meeting use only authorized, non-shared demo identities for organizer and attendees; never reuse a meeting that includes shared demo accounts.
- For Optional C, verify Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings and have an already scheduled, preflighted upcoming 1:1 or content-rich demo meeting available.

## Suggested 52-minute run of show

| Time | Duration | Phase | Focus |
| --- | --- | --- | --- |
| 0–6 min | 6 min | Preparation | Welcome, Meridian pre-close story, Outlook/Teams/SharePoint access check and 7-part prompt formula. |
| 6–14 min | 8 min | Stage 1 | Revenue-reversal Summary by Copilot, 18-email triage and Top 5/ER-01 ground truth. |
| 14–24 min | 10 min | Stage 2 | `/`-referenced executive briefing draft and Coaching by Copilot for a blunt draft. |
| 24–34 min | 10 min | Stage 3 | 3A meeting draft plus selected 3B–3D calendar agenda, Focus Time, slot and automation highlights. |
| 34–44 min | 10 min | Stage 4 | Selected Catch-Up discussions in `Audit-and-Exceptions` and `Collateral-and-IT-Controls`; citation audit. |
| 44–52 min | 8 min | Stage 5 | Rewrite and adjust messy notes in `General`; retain the unsent baseline. |

Optional A, B and C are spare-time/take-home extensions outside the 52-minute core path. Do not let them overrun the core path.
Optional A is a separate 15–20-minute 3-phase module (Before/During/After); pre-process one same-tenant Recap and pre-generate Word minutes before the session.

## The Meridian pre-close story — 1-minute script

> Meridian Retail Group Pte. Ltd. is a fictional regional retailer with 18 stores across Singapore, Malaysia and Thailand, one e-commerce platform and three distribution centres. We are preparing a standalone pre-close credit review for the 18 Dec 2026 committee.
>
> The early December flash YTD shows Revenue of SGD 144.6M (+19.4%), PBT of SGD 5.1M (-27.8%), Inventory of SGD 28.9M (+41.2%) and Trade Receivables of SGD 13.5M (+64.3%). PCJ-2612-01 has reduced ICR from 3.2x to 2.4x below the 2.75x soft trigger; Current Ratio is 1.19x below 1.25x and DSO is 63 days above 60.
>
> The five exception groups total SGD 2,074,750. The adjusted eligible borrowing base is SGD 17.8M, and the full SGD 25.0M facility is not cleared. Our prepared posture is a conditional 60-day SGD 18.0M bridge with SGD 7.0M held; the bridge cap is SGD 0.2M above the adjusted base. Today we will use Copilot to surface, cite and separate the evidence—not to approve the facility.

## Words to teach

- **Pre-close** — a review period before final year-end close figures are locked.
- **Cut-off** — the timing boundary that determines which period a revenue or expense item belongs to.
- **ICR** — Interest Coverage Ratio; baseline versus adjusted sensitivity must remain visible.
- **Adjusted eligible borrowing base** — collateral value after exclusions and advance-rate treatment.
- **Evidence gate** — an item that must be complete and accepted before a facility or control conclusion can change.
- **Status label** — a source-grounded classification: Confirmed, Inferred, Assumed, Conflicting or Unresolved.
- **Shared posting profile** — a credential used for transactions that may need named-operator attribution.
- **Held tranche** — capacity retained and not released until a separate committee decision and evidence closure.

## Stage-by-stage delivery

### Preparation

- **Say:** This is a standalone pre-close review, not the full-year Excel workbook. The source of truth is `scenario.json`; the Presenter's role is to compare Copilot output with exact emails, Teams replies and SharePoint items.
- **Ask:** “Can everyone open New Outlook or Outlook on the web, Teams and the Meridian Credit & Audit Workspace?”
- **Watch for:** Confirm the presenter has not accidentally modified existing accounts. Keep Send/Post disabled and test a Copilot result without changing the tenant baseline. Keep shared-account replies and invitations in draft/preview state.

### Stage 1 — Outlook Thread Summary & Inbox Triage

- **Say:** Open the email thread titled **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** and use **Summary by Copilot**. The first review should find `PCJ-2612-01`, not a generic close summary. Then cross-trace all 18 emails across the four real subject groups.
- **Ask:** “Which evidence is confirmed, and which ER item remains unresolved because the email and tracker disagree?”
- **Watch for:** Learners must click the numbered citations. The ground truth is SGD 2,074,750, ICR 3.2x→2.4x below 2.75x, Current Ratio 1.31x→1.19x below 1.25x, DSO 58→63 above 60, and the ER-01 17 Dec 17:00 vs 18 Dec 12:00 conflict.

### Stage 2 — Outlook Draft & Coaching by Copilot

- **Say:** In the **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** email thread, use `/` to reference `/Meridian_PreClose_Executive_Briefing.docx`. The draft must recommend conditional consideration of a SGD 18.0M bridge, not promise full SGD 25.0M capacity.
- **Ask:** “How would you rewrite an accusatory note so it asks for evidence and preserves the decision boundary?”
- **Watch for:** The intentionally blunt draft must be used only to demonstrate Tone, Reader Sentiment and Clarity. Keep a Save-draft state and verify the coached rewrite includes the SGD 0.2M borrowing-base gap.

### Stage 3 — Outlook Calendar & Schedule with Copilot

- **Say:** Default to 3A plus 1–2 selected 3B–3D highlights in 10 minutes; run all 3A–3D once rehearsed only if the sequence is stable. If selecting 3D, require 3C first or a pre-created, verified 0-attendee personal Focus Time block on the Presenter's own primary calendar; Calendar Instructions can stand alone.
- **3A — Email → Meeting Draft:** Start from the 18 Dec Credit Committee Alignment email thread. Schedule with Copilot creates the 30-minute draft from the subject, attendees and thread context. Manually reconcile ER-01–06. Use the **Send dropdown arrow → Save as draft**; never press **Send**.
- **3B — Calendar Event Form:** Start directly in Calendar → New event. Enter the meeting title and demo attendees first, because that is required for Auto draft an agenda to appear. Open the description Copilot, select Auto draft an agenda, type `/` to select `/Meridian_PreClose_Executive_Briefing.docx`, refine it and show tone/length controls. Select **Keep it** to insert the chosen agenda version into the event description, or **Discard**. To preserve the draft, use the **Send dropdown arrow → Save as draft**; never press **Send**.
- **3C — Copilot Chat in Calendar:** Block a 45-minute personal Focus Time event with 0 attendees on the Presenter's own primary calendar to review ER-01–06. Then preview a 30-minute slot with Lee Gu and Lidia Holloway for the ER-01 conflict; never send.
- **3D — Calendar Automation:** Automatically Reschedule Events requires completing 3C first or pre-creating and verifying a 0-attendee personal Focus Time block on the Presenter's own primary calendar. On that block, enable Automatically Reschedule Events and Busy/OOF conflict handling for personal or 1:1 scope, set acceptable days/times with an open fallback slot, save first and demonstrate the move against a conflicting personal Busy event. Verify the move and its log in the **Outlook Notifications pane**. Calendar Instructions can stand alone; stop at the confirmation card and never Approve; inspect Settings read-only.
- **Ask:** “Which 3A–3D actions stayed draft/preview, and which personal-calendar action stayed on the Presenter's primary calendar?”
- **Watch for:** Reconcile ER-01's conflicting due timestamp before stating a meeting owner. Do not send a shared-account invitation or add invites to 3C/3D personal blocks. Official Auto-Reschedule scope does not include Tentative conflicts and is personal/1:1 only; Busy/OOF conflicts are the supported cases.

### Stage 4 — Teams Channel Catch-Up & Citation Audit

- **Say:** Open `Audit-and-Exceptions` Post 4 by Lee Gu (`"please reconcile all five exception groups..."`, `12 Dec 2026, 11:00 SGT`) and `Collateral-and-IT-Controls` Post 4 by Diego Siciliani (`FIN_POST_SG02` ERP access chronology, `13 Dec 2026, 09:30 SGT`; collateral calculation is in Post 3 by Alex Wilber). Catch up on those replies, not the entire Team.
- **Ask:** “What is confirmed, what is still an unverified oral claim, and what has no owner?”
- **Watch for:** V0006 OldTech (`PCJ-2612-02`, SGD 450,000, ER-02 Partial) has a reactivation request and verbal assurance but no complete GRN/procurement chain; no exposure reduction is authorized from verbal assurance. V0007 Harbour Legal (`PCJ-2612-03A/B`, SGD 200,000, ER-05 Open & Unassigned, due TBD) lacks two formal invoice IDs, service-period mapping, engagement scope and approval records; do not close it. V0001 Pacific Freight (`PCJ-2612-05A-C`, SGD 74,850) requires PO/receipt and threshold-evasion testing without inferred motive. Confirm shared `FIN_POST_SG02` use in the 4 Dec, 7 Dec and 11 Dec night batches, but keep named operator and remediation boundary unresolved. ER-04 and ER-05 have no owner. Remind learners that Teams converts timestamps to local time zone and may show only weekday + time for recent posts (hover for full date), while Outlook shows the seeding time — guide by author/opening line (Teams) and exact subject (Outlook).

### Stage 5 — Teams Compose Rewrite & Escalation Post

- **Say:** Paste the messy notes only into the `General` channel compose box. Use Copilot Rewrite and Adjust → Concise/Professional, but do not replace the baseline by posting.
- **Ask:** “Which rewrite keeps every amount and status label but avoids turning a Partial or Blocked evidence gate into readiness?”
- **Watch for:** The rewrite must include exact ER owners/due dates and the conditional SGD 18.0M bridge. It must not use a readiness promise or a full-renewal announcement.

### Optional A — 3-Phase Teams Meeting Copilot, Facilitator & Intelligent Recap (15–20 min)

- **Say:** Demonstrate a complete scheduled-meeting flow: Phase 1 prepares a dedicated meeting and 6-minute agenda, Phase 2 contrasts shared Facilitator with private Meeting Copilot, and Phase 3 reviews a pre-processed Recap, Custom Summary, formal Word minutes, Planner sync and email draft. Keep Stage 3's Outlook draft saved and unsent. For the standalone Outlook Calendar proactive Insights walkthrough, see Optional C.
- **Pre-session & Fresh-CDX prep:**
  - Keep separate live Route 1 and Route 2 meetings or reset the dedicated meeting for a fresh rehearsal. Confirm Loop, Teams recording/transcription, Facilitator and the applicable Microsoft 365 Copilot licenses; enable Teams Public Preview only for Planner/PowerPoint demonstrations.
  - Route 1: invite only approved Presenter/Partner test accounts and optionally an invited-but-absent approved account. **Send** the invite, share both pre-read DOCX files and verify at least one non-organizer joins so agenda auto-extraction can run. Select the exact language the Presenter/Partner will speak; use **English** for the English script, or the exact language actually spoken for localized dialogue. Keep Recording/Live Transcription active for at least 5.5–6 minutes with timed exchanges; say the absent account's exact Teams display name aloud 2–3 times for matching transcript/`@` evidence.
  - Route 2: save an organizer-only scheduled meeting, selecting **English** only for the English script or bundled English `optional-a-audio` tracks (`recap-5m30s` / `live-90s`) and selecting the exact language actually spoken for the zero-tool solo read-aloud fallback in another language. Set Allow Copilot and Facilitator = During and after the meeting, Facilitator = On, Recording/Live Transcription = on, camera off for Edge playback and seed `@Facilitator` with the 4-topic agenda. A language mismatch prevents AI notes. Optionally use the zero-tool fallback: read all 4 Route 1 script blocks aloud over 5.5–6 minutes, prefixing each speaker name and role.
  - Generate `recap-5m30s.wav/mp3` and use [`optional-a-audio/README.md`](./data-files/optional-a-audio/README.md) and `Start-TeamsAudioWindow.ps1`; verify **Meeting opening cue** then **Meeting closing cue** in Live Transcription. Pre-process one same-tenant Recap and pre-generate Word minutes before class because AI summary and Word output can take several minutes.
- **Ask:** “Where should a shared teammate act for everyone, and where should the private pane remain private?” “Which speaker and timeline markers are genuine, and which are synthetic single-mic attribution?” “Which result is a Recap/model claim and which owner/status/date is Ground Truth in the SharePoint tracker?”
- **Watch-for coaching:**
  - **Facilitator vs Copilot:** Facilitator is shared in Chat/Loop Notes and can initiate public agenda/Q&A/tasks; Meeting Copilot is private and catch-up-oriented and can export to Word/Excel. It has a desktop pop-out only in the Teams desktop app. Route 2A in Teams web/Edge uses the inline pane on the right, not the pop-out. Meeting and Recap Copilot use the transcript/chat scope; they do not directly read shared DOCX/SharePoint files. Sharing a file in meeting chat does not add its contents to these panes.
  - **Route markers:** Route 1 multi-person accounts create real distinct Speaker bars and personalized `@` markers; Route 2 has one synthetic microphone speaker, so spoken name/role cues—not speaker identity—must drive the solo notes. Personalized `@` markers require the spoken name to match an attendee's Teams display name and recording or transcription.
  - **Recap limits:** `Meet now` does not support Facilitator. `live-90s` is a 1-minute private-Copilot fallback under the 5-minute AI-summary minimum. The Intelligent Recap AI summary (AI notes and follow-up tasks) requires a transcribed meeting lasting at least 5 minutes in a supported language. The demo keeps Recording + Live Transcription enabled so the full Recap can include video playback, Speakers bars, Topics & Chapters and, for ≥10-minute recorded/transcribed meetings, Video recap. Do not claim that Meet now can never support transcript-based Intelligent Recap.
  - **Outlook Calendar Recap:** Before class, enable Recording and confirm shared files are accessible to the Presenter. After the meeting ends and recap artifacts are ready, open the same **past event in Outlook Calendar** (New Outlook or Outlook on the web) to view **Meeting Recap in Outlook Calendar**, including the meeting summary, transcript, recording and shared file links directly from Calendar. Official exclusions include non-Teams meetings, ad-hoc calls, Teams channel meetings and M365 Group calendars.
  - **GA vs Preview:** call out `[GA]` for recording/transcription, agenda/timers, Live Loop Notes, shared Q&A, absent mentions and Word; `[Public Preview]` for Planner task sync and PowerPoint; reference Teams Mobile/Rooms, Verbal Phishing Protection, MCP and tenant toggles exactly as reference items.
  - **Deprecation:** explicitly say `@Facilitator` Loop **file** generation was discontinued July 31, 2026; live Loop **Notes** remain GA and unaffected.
  - **Evidence boundary:** Facilitator cannot auto-extract an agenda with organizer-only attendance or an encrypted sensitivity label. Recap can misclassify or omit evidence; manually reconcile ER-01–ER-06, PCJ totals, covenant values and facility boundaries against the tracker. Never call the conditional SGD 18.0M bridge ready/approved or release the SGD 7.0M; keep the full SGD 25.0M renewal un-cleared.

### Optional C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

- **Prerequisites:** Use an already scheduled, preflighted upcoming 1:1 or content-rich demo meeting that the Presenter can access. Preflight the organizer and attendees as authorized, non-shared demo identities only; never reuse a meeting that includes shared demo accounts. Never send invitations to shared demo accounts; unsent drafts do not trigger Insights. Verify Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings before class.
- **Say:** Open the scheduled meeting event in New Outlook or Outlook on the web and inspect the top **Prepare for this meeting** Insights card.
- **Watch for:** Cover Overview, Tasks, Actions, Recap, Topics and related emails/docs. **Show more** expands the rest of the card; a **suggested prompt** continues preparing with Copilot in chat.
- **Fallback:** If proactive Insights are unavailable or unindexed, direct Copilot Chat prep from the event (Prompt #29) is a fallback. Clearly state that the Chat fallback is not evidence that the proactive Calendar Insights card works.

## Existing Tenant Note

The supplied `personas.json` uses `accountSource: Existing`. The presenter and learner identities are already bound to a tenant; this package does not create or replace those accounts.

- People Card job titles may differ from the scenario role. Use the scenario role responsibilities and the provided display-name/alias hints as the ground truth, not a tenant person's current job title.
- Scenario role mapping:
  - Credit Chair — Patti Fernandez
  - Credit Lead — Lee Gu
  - Financial Controller — Lidia Holloway
  - Credit Analyst — Pradeep Gupta
  - Relationship Lead — Megan Bowen
  - Operations Risk Lead — Adele Vance
  - Inventory Lead — Alex Wilber
  - Procurement Review — Isaiah Langer
  - IT Controls Lead — Diego Siciliani
  - Security Audit Lead — Joni Sherman
  - Data Analytics Lead — Grady Archie
- **Presenter role:** The presenter acts as the **Engagement Coordinator** for the demo. This role coordinates sources and tenant actions; it does not belong to a fabricated title in the People Card.
- Do not modify existing `profile` or `managerRef` fields. Existing accounts retain their tenant binding, while the Presenter follows the pack's role mapping.

## Optional Tenant Seeding Checklist

Use this checklist only for an instructor-owned M365 demo tenant.

1. Use [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator). The verification branch is `fix/clean-visible-seed-markers`; the locally verified commit is **`9ef4c8d`** (full SHA: `9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`). Before pushing to the remote, use this branch and SHA as the reference.
2. Clone the generator, create `.venv` and sync the public runtime lock:

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. Copy `config.json.example` to `config.json`. Set `M365_DEMO_CLIENT_SECRET` in the process environment only. Never commit a secret or put it in JSON.
   Local `config.json` must set `presenterUpn`, `personas.packPath` to this package's `personas.json`, and `personas.accountMappings` for all 11 persona IDs to existing UPNs with no duplicates and no Presenter mapping; ensure there is no existing `bindingPath` or `.journal.json` on disk. Detailed setup and prerequisites (PowerShell 7.5+, Python 3.11+, uv, and the seeding app) are in the generator's `docs/getting-started.md`.
4. Use this package's [`scenario.json`](./data-files/m365-seed/scenario.json) and [`personas.json`](./data-files/m365-seed/personas.json). If needed, change `scenario.title` (for example, `20261218-MS4018`) and `sharepoint.sites[0].alias`; keep the rest of the seed values unchanged unless intentionally creating another demo.
5. Use an Existing binding. Omit `profile` and `managerRef`, and make no changes to existing tenant accounts. Preserve the exact display-name/alias mapping in `personas.json`.
6. Execute:

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   Run `RunAll` interactively, or use `-ConfirmTarget "<tenantId>/<runId>"` for a documented non-interactive invocation; run `InitializePersonas` only if a custom persona pack needs to modify existing account `profile` or `managerRef`, or when using `Managed` mode.

7. After verification, open the actual Outlook threads, Teams channels and SharePoint site in the Presenter UI. Check real read-back and Copilot citations before teaching. A successful seeding journal is not proof that Copilot UI or a meeting Recap is ready.

## Six review questions & Takeaways

### Six review questions

1. **Source:** Which exact email, Teams post/reply or SharePoint row supports this point?
2. **Evidence:** What journal, ratio, due date or control record verifies or challenges it?
3. **Status:** Is it Confirmed, Inferred, Assumed, Conflicting or Unresolved?
4. **Audience:** Does the committee need a headline, a condition or an action owner and due date?
5. **Action:** What evidence or decision is requested next, and who owns it?
6. **Professional boundary:** Is this a recommendation, a conditional approval position or an unsupported facility claim?

### Takeaways

1. Inspect the full source before copying a Copilot summary.
2. Preserve exact ratios, journal IDs, due dates and facility amounts.
3. Separate financial exposure from control and collateral gates.
4. Do not call a verbal narrative, partial ER state or Unassigned item confirmed.
5. Keep the SGD 25.0M renewal separate from a conditional SGD 18.0M bridge.
6. End with owners and next actions; hold the remaining SGD 7.0M tranche until closure and a separate decision.
