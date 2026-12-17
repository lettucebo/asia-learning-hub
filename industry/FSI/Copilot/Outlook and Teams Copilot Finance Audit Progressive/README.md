**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/README.md) · [繁體中文](./locales/zh-TW/README.md) · [日本語](./locales/ja/README.md) · [한국어](./locales/ko/README.md)

[Overview](./README.md) · [Lab guide](./lab.md) · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md) · [Data preview](./data-preview.md)

# Microsoft 365 Copilot in Outlook & Teams — Progressive Credit, Finance & Audit Demo

> [!WARNING]
> This package uses fictional training data for Meridian Retail Group Pte. Ltd. Copilot proposes; the team verifies. It is not credit, audit or legal advice.

## Scenario

This is a **Standalone Pre-Close Credit Facility Review** for **2026-12-08 to 2026-12-15**. It uses the 11M plus early December flash YTD data and is prepared for the **18 Dec 2026 Pre-Close Credit Committee** assessing a **SGD 25.0M Revolving Working Capital Facility**.

The standalone package is an independent sister kit to `Excel Copilot Finance Audit Progressive`, which uses full-year FY2026 actual Revenue of **SGD 151.8M**, a **20 Feb 2027** board deadline and `JRN-*` journal IDs. Its own 11M plus December flash baseline is separate and internally consistent: Revenue **SGD 144.6M (+19.4%)**, PBT **SGD 5.1M (-27.8%)**, Inventory **SGD 28.9M (+41.2%)** and Trade Receivables **SGD 13.5M (+64.3%)**. The exception population is the posted set `PCJ-2612-01` through `PCJ-2612-05C` for **2026-11-28 to 2026-12-11**.

Meridian Retail Group Pte. Ltd. is fictional and regional: 18 stores across Singapore, Malaysia and Thailand, one e-commerce platform and three distribution centres. The 18 December decision must reconcile covenant ratios, journal evidence, vendor and disbursement controls, ERP access, inventory collateral and facility capacity.

The committee ground truth is a Top 5 exposure of **SGD 2,074,750**; ICR **3.2x → 2.4x** against **2.75x**, Current Ratio **1.31x → 1.19x** against **1.25x**, and DSO **58 → 63 days** against **60 days**. ER-01 has an email deadline of **17 Dec 2026, 17:00 SGT** but a SharePoint tracker deadline of **18 Dec 2026, 12:00 SGT**; both remain visible until reconciled.

## Pain points

- Credit and finance evidence is fragmented across Outlook threads, Teams discussions, SharePoint documents, workbooks and Lists.
- High-value journals, covenant adjustments and control exceptions are difficult to reconcile into one evidence-led committee position.
- A reviewer can confuse a verbal escalation, an open evidence request or an unresolved owner with a confirmed conclusion.
- Facility wording can overstate a recommendation: a conditional bridge is not a full-renewal approval or an immediate release of held capacity.

## Benefits

- Summarises and triages Outlook threads while preserving source references and unresolved deadlines.
- Drafts and coaches professional committee and escalation communications without bypassing human review.
- Demonstrates saved-only calendar drafting, personal Focus Time, slot previews and calendar automation without sending invitations or approving instructions.
- Uses Teams Catch Up and citation checks to separate confirmed facts from unverified speech and missing ownership.

## Demo steps

**Preparation 6 min** → **Stage 1 Outlook Summary & Triage 8 min** → **Stage 2 Outlook Draft & Coaching 10 min** → **Stage 3 — Outlook Calendar & Schedule with Copilot: 10 min** → **Stage 4 Teams Catch-Up & Citations 10 min** → **Stage 5 Teams Rewrite & Escalation 8 min**

### 52-minute main path

Use the [Lab guide](./lab.md) for operations and the [Prompt pack](./prompt-pack.md) for copy-ready prompts.

| Phase | Time | What it showcases |
| --- | ---: | --- |
| Preparation | 6 min | Open New Outlook or Outlook on the web and Teams; confirm access, the provided sources and the 7-part prompt formula. |
| Stage 1 — Outlook Thread Summary & Inbox Triage | 8 min | Summarise the revenue-reversal email thread, then cross-trace all recent Meridian Pre-Close Review emails across four Outlook threads. |
| Stage 2 — Outlook Draft & Coaching by Copilot | 10 min | Use `/` to reference the executive briefing, draft a committee reply and coach an intentionally blunt draft. |
| Stage 3 — Outlook Calendar & Schedule with Copilot | 10 min | Use 3A–3D highlights to draft a saved-only 30-minute alignment, agenda or personal calendar action, slot preview and optional automation. |
| Stage 4 — Teams Channel Catch-Up & Citation Audit | 10 min | Open selected multi-reply discussions in two Teams channels and verify citations rather than summarising the whole workspace. |
| Stage 5 — Teams Compose Rewrite & Escalation Post | 8 min | Rewrite messy escalation notes in the Teams compose box and keep the baseline unchanged. |
| **Total** | **52 min** | **6 + 8 + 10 + 10 + 10 + 8 = 52 minutes.** |

**Stage 3 sub-parts:** **3A** Email → Meeting Draft; **3B** Calendar Event Form agenda with Context IQ; **3C** personal Focus Time and preview-only slot search; **3D** Auto-Reschedule and confirmation-card-only Calendar Instructions.

## Optional Extensions

### Optional A — 3-Phase Teams Meeting Copilot, Facilitator & Intelligent Recap (15–20 min)

Use a separate, dedicated scheduled Teams meeting: keep Stage 3's Outlook draft saved and unsent. In Meeting Options, allow Copilot and Facilitator **During and after the meeting**, turn Facilitator **On**, and use approved internal demo/test accounts only.
Before delivery, select the **exact spoken language** in Facilitator and Live Transcription. A mismatch between the selected language and the language actually spoken prevents AI notes from generating. Route 1 and the Route 2 zero-tool solo read-aloud fallback must select the exact language actually spoken in the meeting; when using the English script or bundled English `optional-a-audio` tracks (`recap-5m30s` / `live-90s`), select **English**.

- **Phase 1 — Before (3–5 min):** Route 1 sends a separate demo invite to approved Presenter/Partner accounts and shares the two pre-reads; Route 2 saves an organizer-only meeting. Draft a 4-topic, 6-minute agenda (1.5 min each) in New Outlook/Outlook on the web with Copilot **Auto draft an agenda** and Context IQ `/` references, or paste it into Teams Calendar/Loop Meeting Notes. Use **Prepare for this meeting** and the **Meet** app. The two Meridian DOCX files can be pre-read sources for Prepare for this meeting/M365 Copilot Chat, but sharing or attaching a DOCX in meeting chat does not make its contents readable by Meeting Copilot or Recap Copilot. Meeting Copilot and Recap Copilot read the meeting transcript/chat scope instead. Automatic agenda extraction needs at least one non-organizer attendee and no encrypted sensitivity label; Route 2 seeds the agenda with `@Facilitator` in chat. For the standalone Outlook Calendar proactive Insights walkthrough, see Optional C.
- **Phase 2 — During (8–10 min):** Facilitator is a shared AI teammate in meeting chat/Loop Notes; private Meeting Copilot remains private to the presenter. In the Teams desktop app, use **Open private Copilot in new window** for the pop-out. In Route 2A, where `Start-TeamsAudioWindow.ps1` opens the meeting in Teams web/Edge, use the **inline Copilot pane on the right side** because the desktop-only pop-out control is unavailable. Meeting Copilot uses the live transcript and meeting chat, not direct shared DOCX/SharePoint file access. Route 1 uses an approved 5.5–6 minute two-person/multi-person Meridian dialogue for real speaker attribution; Route 2 plays [`recap-5m30s`](./data-files/optional-a-audio/README.md) via [Start-TeamsAudioWindow.ps1](./data-files/optional-a-audio/Start-TeamsAudioWindow.ps1) or a phone/second device/VB-Cable, then verifies the opening and closing cues. `live-90s` is only a 1-minute private-Copilot `Meet now` fallback and is under the 5-minute AI-summary minimum; `Meet now` does not support Facilitator. This is not a claim that `Meet now` can never support transcript-based Intelligent Recap. As a zero-tool alternative, read all 4 Route 1 script blocks aloud over 5.5–6 minutes in an organizer-only scheduled meeting, stating each speaker name and role. Select **English** for the English script; for localized Route 1 dialogue, select the exact language actually spoken. Facilitator and `@Facilitator` require a scheduled Teams meeting. Personalized name-mention (`@`) markers require the spoken name in the transcript to match an attendee's Teams display name and require recording or transcription; **Speakers** bars distinguish actual separate Teams participants. Single-mic Route 2 audio appears under one speaker, while Route 1 multi-person accounts show distinct speaker bars and display-name `@` markers.
- **Phase 3 — After (4–5 min):** Pre-process and retain one same-tenant Recap and Word minutes because cloud processing can take several minutes. Open the **Recap**/30-day **Meeting Recaps** app, compare the post-meeting AI summary and Facilitator Loop Notes, apply a **Custom summary**, use Recap/Meeting chat Copilot with the recorded meeting transcript and meeting chat (including up to 24 hours of pre-meeting chat), and manually cross-check the DOCX pre-reads and SharePoint Evidence Request Tracker rather than assuming direct file access. Before class, enable **Recording** and confirm shared files are accessible to the Presenter. After the Teams recap artifacts are ready, open the same **past event in Outlook Calendar** (New Outlook or Outlook on the web) to view **Meeting Recap in Outlook Calendar**, including the meeting summary, transcript, recording and shared file links directly from Calendar. Official exclusions include non-Teams meetings, ad-hoc calls, Teams channel meetings and M365 Group calendars. The Intelligent Recap AI summary (AI notes and follow-up tasks) requires a transcribed meeting of at least 5 minutes in a supported language. This demo keeps Recording + Live Transcription enabled for video playback, Speakers bars, Topics & Chapters, and Video recap (≥10 minutes recorded/transcribed); export to Word/Excel, accept Planner sync, and show Share → **Share to email** with **Save draft only — do not send**.

Plan for facilitator limits and badges before rehearsal: Recording/Live Transcription, agenda/timers/Loop Notes/Q&A/absent mentions/Word generation are `[GA]`; Planner task sync and PowerPoint deck creation are `[Public Preview]`; Teams Rooms/Protection reference items and MCP may be tenant/feature conditional. Loop-file generation via `@Facilitator` ended on July 31, 2026; live Loop Notes remain `[GA]`. Facilitator notes use one spoken language, are not captured automatically by Purview eDiscovery, and do not inherit copy/paste block or watermark settings. Microsoft Graph exposes meeting recordings/transcripts only as read-only callRecording/callTranscript resources; it is not an upload/CDX-seeding interface. Use the [Meridian ground-truth check in the lab](./lab.md) and manually reconcile outputs with the SharePoint `Evidence Request Tracker`.

### Optional B — Optional Self-Service Tenant Seeding (`M365DataGenerator`)

This is optional. If you do not plan to seed a demo tenant, use the [Data preview](./data-preview.md) page to inspect all Outlook threads, Teams discussions, SharePoint lists, workbooks and Word briefings directly on GitHub. The default lab supports an existing demo tenant; use [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator) only when the instructor intends to seed an owned M365 demo tenant.

1. Clone the generator and switch to branch `fix/clean-visible-seed-markers`. The locally verified commit is **`9ef4c8d`** (full SHA: `9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`). Before pushing to the remote, use this branch and SHA as the reference.
2. Prepare a local virtual environment:

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. Copy `config.json.example` to local `config.json`. Set `M365_DEMO_CLIENT_SECRET` in the process environment; never write the secret into `config.json`, source control or the scenario/Persona packs.
   Local `config.json` must set `presenterUpn`, `personas.packPath` to this package's `personas.json`, and `personas.accountMappings` for all 11 persona IDs to existing UPNs with no duplicates and no Presenter mapping; ensure there is no existing `bindingPath` or `.journal.json` on disk. Detailed setup and prerequisites (PowerShell 7.5+, Python 3.11+, uv, and the seeding app) are in the generator's `docs/getting-started.md`.
4. In this package's `data-files/m365-seed/scenario.json`, optionally rename `scenario.title` (for example, `20261218-MS4018`) and `sharepoint.sites[0].alias`. Keep every supplied data value and asset reference unless the instructor intentionally creates a separate scenario.
5. Run the offline/live sequence in the following order:

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   Run `RunAll` interactively, or add `-ConfirmTarget "<tenantId>/<runId>"` only for a documented non-interactive invocation; run `InitializePersonas` only if a custom persona pack needs to modify existing account `profile` or `managerRef`, or when using `Managed` mode.

   Use an Existing binding. Do not add `profile` or `managerRef` to the Persona entries and do not modify or replace existing tenant accounts. After a successful run, verify actual mail, Teams, SharePoint, workbook and List read-back in the Presenter UI; the seeding result is not sufficient evidence for Copilot UI readiness.

### Optional C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

Prerequisites: use an **already scheduled, preflighted upcoming 1:1 or content-rich demo meeting** that the Presenter can access. Preflight the organizer and attendees as authorized, non-shared demo identities only; never reuse a meeting that includes shared demo accounts. Never send invitations to shared demo accounts; unsent drafts do not trigger Insights. Before class, verify **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**.

Open the scheduled meeting event in New Outlook or Outlook on the web. Inspect the **Prepare for this meeting** Insights card at the top—Overview, Tasks, Actions, Recap, Topics and related emails/docs. Click **Show more** to expand the rest of the card, or select a **suggested prompt** to continue preparing with Copilot in chat.

Fallback: direct Copilot Chat prep from the event (Prompt #29) is clearly a **fallback** when proactive Insights are unavailable or unindexed. The Chat fallback is not evidence that the proactive Calendar Insights card works.

## Demo outcome

By the end, the presenter/team produces:

- A cited Outlook inbox/Thread summary with the Top 5 pre-close exceptions, exact covenant comparisons and the ER-01 deadline conflict.
- A coached, unsent committee reply that preserves a conditional SGD 18.0M bridge and holds the remaining SGD 7.0M.
- A saved-only meeting or calendar draft with attendees, subject and evidence gates manually checked, plus a personal 0-attendee Focus Time block, a preview-only slot check and optional auto-reschedule / confirmation-card-only Calendar Instructions.
- A citation-audited Teams catch-up that separates confirmed facts, unverified speech and missing owners.
- A rewritten, unsent Teams escalation summary with status labels and named next actions.

## Prerequisites

- A Microsoft 365 Copilot licence.
- New Outlook or Outlook on the web.
- Microsoft Teams with access to the provided team and channels.
- SharePoint access to the Meridian Credit & Audit Workspace.
- Presenter permission to view, draft and schedule in the demo tenant; never use a shared account as a send target or meeting owner.

## Files in this package

| File | Purpose / real path |
| --- | --- |
| [`./README.md`](./README.md) | English-primary package overview and 52-minute main path. |
| [`./lab.md`](./lab.md) | Step-by-step five-stage lab with answer checks. |
| [`./prompt-pack.md`](./prompt-pack.md) | Ready-to-copy prompts and explicit draft/post states. |
| [`./instructor-guide.md`](./instructor-guide.md) | Facilitation, run of show and tenant-seeding guidance. |
| [`./data-files/optional-a-audio/README.md`](./data-files/optional-a-audio/README.md) | Optional A scheduled-meeting audio routes, pre-processing, cue checks and Graph/platform limits. |
| [`./data-preview.md`](./data-preview.md) | Read-only preview of all seeded Outlook, Teams, SharePoint list, workbook and DOCX demo data (no tenant seeding required). |
| [`./data-files/m365-seed/scenario.json`](./data-files/m365-seed/scenario.json) | **119.5 KB**; authoritative Outlook threads, Teams messages, SharePoint lists/assets and exception data. |
| [`./data-files/m365-seed/personas.json`](./data-files/m365-seed/personas.json) | **2.5 KB**; Existing persona bindings and display-name/alias hints. |
| [`./data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](./data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**; executive briefing and ER tracker source. |
| [`./data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](./data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**; ERP access, inventory and collateral evidence notes. |
| Localised docs (`./locales/`) | English (root) is the primary version. Translations: [简体中文](./locales/zh-CN/README.md) · [繁體中文](./locales/zh-TW/README.md) · [日本語](./locales/ja/README.md) · [한국어](./locales/ko/README.md). |

## Quick reference

### 7-part Prompt Formula

`Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Separate confirmed, inferred and unresolved points. Show every source citation.`

### Status Labels

- `✓ Confirmed` — directly supported by a checked source.
- `≈ Inferred` — reasoned from available evidence.
- `? Assumed` — dependent on an explicit assumption.
- `⇄ Conflicting` — sources point in different directions.
- `… Unresolved` — an owner, due date or evidence item remains open.

### Six Review Questions

1. **Source** — Which Outlook, Teams or SharePoint item supports the point?
2. **Evidence** — What exact journal, ratio, document or timestamp verifies it?
3. **Status** — Is it confirmed, inferred, assumed, conflicting or unresolved?
4. **Audience** — Who must use it: committee, finance, audit, operations or the relationship team?
5. **Action** — What is requested next, from which owner and by which due date?
6. **Professional boundary** — Is this a recommendation, a conditional position or an unsupported approval claim?
