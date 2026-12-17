**Language:** **English (Primary)** · [简体中文](./locales/zh-CN/README.md) · [繁體中文](./locales/zh-TW/README.md) · [日本語](./locales/ja/README.md) · [한국어](./locales/ko/README.md)

[Overview](./README.md) · [Lab guide](./lab.md) · [Prompt pack](./prompt-pack.md) · [Instructor guide](./instructor-guide.md) · [Data preview](./data-preview.md)

# Microsoft 365 Copilot in Outlook & Teams — Progressive Credit, Finance & Audit Demo

> [!WARNING]
> This package uses fictional training data for Meridian Retail Group Pte. Ltd. Copilot proposes; the team verifies. It is not credit, audit or legal advice.

## Scenario

This is a **Standalone Pre-Close Credit Facility Review** for **2026-12-08 to 2026-12-15**. It uses the 11M plus early December flash YTD data and is prepared for the **18 Dec 2026 Pre-Close Credit Committee** assessing a **SGD 25.0M Revolving Working Capital Facility**.

The standalone package is an independent sister kit to `Excel Copilot Finance Audit Progressive`, which uses full-year FY2026 actual Revenue of **SGD 151.8M**, a **20 Feb 2027** board deadline and `JRN-*` journal IDs. Its own 11M plus December flash baseline is separate and internally consistent: Revenue **SGD 144.6M (+19.4%)**, PBT **SGD 5.1M (-27.8%)**, Inventory **SGD 28.9M (+41.2%)** and Trade Receivables **SGD 13.5M (+64.3%)**. The exception population is the posted set `PCJ-2612-01` through `PCJ-2612-05C` for **2026-11-28 to 2026-12-11**.

Meridian Retail Group Pte. Ltd. is fictional and regional: 18 stores across Singapore, Malaysia and Thailand, one e-commerce platform and three distribution centres. The 18 December decision must reconcile covenant ratios, journal evidence, vendor and disbursement controls, ERP access, inventory collateral and facility capacity.

The committee cross-app ground truth is a Top 5 exposure of **SGD 2,074,750**; ICR **3.2x → 2.4x** against **2.75x**, Current Ratio **1.31x → 1.19x** against **1.25x**, and DSO **58 → 63 days** against **60 days**. ER-01 has an email deadline of **17 Dec 2026, 17:00 SGT** but a SharePoint tracker deadline of **18 Dec 2026, 12:00 SGT**; both remain visible until reconciled.

## Pain points

- Credit and finance evidence is fragmented across Outlook threads, Teams discussions, SharePoint documents, workbooks and Lists.
- High-value journals, covenant adjustments and control exceptions are difficult to reconcile into one evidence-led committee position.
- A reviewer can confuse a verbal escalation, an open evidence request or an unresolved owner with a confirmed conclusion.
- Facility wording can overstate a recommendation: a conditional bridge is not a full-renewal approval or an immediate release of held capacity.

## Benefits

- Summarises and triages Outlook threads while preserving source references and unresolved deadlines.
- Drafts and coaches professional committee and escalation communications without bypassing human review.
- Uses Teams Catch Up and citation checks to separate confirmed facts from unverified speech and missing ownership.
- Synthesises four Outlook threads, three Teams channels and provided SharePoint assets into a traceable pre-read and action matrix.

## Demo steps

**Preparation 6 min** → **Stage 1 Outlook Summary & Triage 8 min** → **Stage 2 Outlook Draft & Coaching 10 min** → **Stage 3 Schedule with Copilot 6 min** → **Stage 4 Teams Catch-Up & Citations 10 min** → **Stage 5 Teams Rewrite & Escalation 8 min** → **Stage 6 Cross-App Synthesis & Review 12 min**

### 60-minute main path

Use the [Lab guide](./lab.md) for operations and the [Prompt pack](./prompt-pack.md) for copy-ready prompts.

| Phase | Time | What it showcases |
| --- | ---: | --- |
| Preparation | 6 min | Open New Outlook or Outlook on the web and Teams; confirm access, the provided sources and the 7-part prompt formula. |
| Stage 1 — Outlook Thread Summary & Inbox Triage | 8 min | Summarise the revenue-reversal email thread, then cross-trace all recent Meridian Pre-Close Review emails across four Outlook threads. |
| Stage 2 — Outlook Draft & Coaching by Copilot | 10 min | Use `/` to reference the executive briefing, draft a committee reply and coach an intentionally blunt draft. |
| Stage 3 — Schedule with Copilot | 6 min | Save a 30-minute pre-alignment meeting draft from the credit committee thread; verify participants and evidence gates manually. |
| Stage 4 — Teams Channel Catch-Up & Citation Audit | 10 min | Open selected multi-reply discussions in two Teams channels and verify citations rather than summarising the whole workspace. |
| Stage 5 — Teams Compose Rewrite & Escalation Post | 8 min | Rewrite messy escalation notes in the Teams compose box and keep the baseline unchanged. |
| Stage 6 — Cross-App Synthesis & Final Review | 12 min | Synthesize four Outlook threads, three Teams channels and provided SharePoint assets into a committee pre-read and action matrix. |
| **Total** | **60 min** | **6 + 8 + 10 + 6 + 10 + 8 + 12 = 60 minutes.** |

## Optional Extensions

### Optional A — Live Teams Meeting Copilot & Intelligent Recap

Pair Stage 3's meeting with a 60-second two-person script:

1. **Presenter:** ask Meeting Copilot to show decisions, open gates and owners discussed so far.
2. **Partner:** answer a follow-up such as “What is confirmed, what is unverified and what has no owner?”
3. **Both:** close on the bridge boundary: recommend a conditional SGD 18.0M 60-day bridge, keep SGD 7.0M held, and do not represent the SGD 25.0M renewal as approved.

Open the meeting created in Stage 3, enable Live Transcription, and run the 60-second double-person rehearsal. This does not wait for calendar or meeting-chat import. Confirm the tenant allows Teams meeting transcription and Meeting Copilot before teaching it.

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

## Demo outcome

By the end, the presenter/team produces:

- A cited Outlook inbox/Thread summary with the Top 5 pre-close exceptions, exact covenant comparisons and the ER-01 deadline conflict.
- A coached, unsent committee reply that preserves a conditional SGD 18.0M bridge and holds the remaining SGD 7.0M.
- A saved-only meeting draft with attendees, subject and evidence gates manually checked.
- A citation-audited Teams catch-up that separates confirmed facts, unverified speech and missing owners.
- A rewritten, unsent Teams escalation summary with status labels and named next actions.
- A one-page 18 Dec Credit Committee Pre-Read & Action Matrix grounded in the provided Outlook, Teams and SharePoint sources.

## Prerequisites

- A Microsoft 365 Copilot licence.
- New Outlook or Outlook on the web.
- Microsoft Teams with access to the provided team and channels.
- SharePoint access to the Meridian Credit & Audit Workspace.
- Presenter permission to view, draft and schedule in the demo tenant; never use a shared account as a send target or meeting owner.

## Files in this package

| File | Purpose / real path |
| --- | --- |
| [`./README.md`](./README.md) | English-primary package overview and 60-minute main path. |
| [`./lab.md`](./lab.md) | Step-by-step six-stage lab with answer checks. |
| [`./prompt-pack.md`](./prompt-pack.md) | Ready-to-copy prompts and explicit draft/post states. |
| [`./instructor-guide.md`](./instructor-guide.md) | Facilitation, run of show and tenant-seeding guidance. |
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
