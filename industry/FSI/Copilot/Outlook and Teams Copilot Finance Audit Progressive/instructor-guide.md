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
- Leave all send, post and meeting invite actions disabled in the main 60-minute path.

## Suggested 60-minute run of show

| Time | Duration | Phase | Focus |
| --- | --- | --- | --- |
| 0–6 min | 6 min | Preparation | Welcome, Meridian pre-close story, Outlook/Teams/SharePoint access check and 7-part prompt formula. |
| 6–14 min | 8 min | Stage 1 | Revenue-reversal Summary by Copilot, 18-email triage and Top 5/ER-01 ground truth. |
| 14–24 min | 10 min | Stage 2 | `/`-referenced executive briefing draft and Coaching by Copilot for a blunt draft. |
| 24–30 min | 6 min | Stage 3 | Schedule with Copilot; save a 30-minute draft and manually verify ER-01–06. |
| 30–40 min | 10 min | Stage 4 | Selected Catch-Up discussions in `Audit-and-Exceptions` and `Collateral-and-IT-Controls`; citation audit. |
| 40–48 min | 8 min | Stage 5 | Rewrite and adjust messy notes in `General`; retain the unsent baseline. |
| 48–60 min | 12 min | Stage 6 | Teams M365 cross-app synthesis, 18 Dec Pre-Read & Action Matrix and final review. |

Optional A and B are spare-time or take-home extensions. Do not let them overrun the 60-minute core path.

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
- **Watch for:** Confirm the presenter has not accidentally modified existing accounts. Keep Send/Post disabled and test a Copilot result without changing the tenant baseline.

### Stage 1 — Outlook Thread Summary & Inbox Triage

- **Say:** Open the email thread titled **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** and use **Summary by Copilot**. The first review should find `PCJ-2612-01`, not a generic close summary. Then cross-trace all 18 emails across the four real subject groups.
- **Ask:** “Which evidence is confirmed, and which ER item remains unresolved because the email and tracker disagree?”
- **Watch for:** Learners must click the numbered citations. The ground truth is SGD 2,074,750, ICR 3.2x→2.4x below 2.75x, Current Ratio 1.31x→1.19x below 1.25x, DSO 58→63 above 60, and the ER-01 17 Dec 17:00 vs 18 Dec 12:00 conflict.

### Stage 2 — Outlook Draft & Coaching by Copilot

- **Say:** In the **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** email thread, use `/` to reference `/Meridian_PreClose_Executive_Briefing.docx`. The draft must recommend conditional consideration of a SGD 18.0M bridge, not promise full SGD 25.0M capacity.
- **Ask:** “How would you rewrite an accusatory note so it asks for evidence and preserves the decision boundary?”
- **Watch for:** The intentionally blunt draft must be used only to demonstrate Tone, Reader Sentiment and Clarity. Keep a Save-draft state and verify the coached rewrite includes the SGD 0.2M borrowing-base gap.

### Stage 3 — Schedule with Copilot

- **Say:** Use New Outlook or Outlook on the web. Start from the 18 Dec Credit Committee Alignment email thread and let Schedule with Copilot create a 30-minute draft from the existing subject and participants.
- **Ask:** “What is the exact agenda, and which ER-01–06 items are Open, Partial, Blocked or Unassigned?”
- **Watch for:** Save draft only. Reconcile ER-01's conflicting due timestamp before stating a meeting owner. Do not send an invitation from a shared demo account.

### Stage 4 — Teams Channel Catch-Up & Citation Audit

- **Say:** Open the reconciliation discussion in `Audit-and-Exceptions` posted 12 Dec 2026 at 11:00 SGT and the collateral/access chronology in `Collateral-and-IT-Controls` posted 13 Dec 2026 at 09:30 SGT. Catch up on those replies, not the entire Team.
- **Ask:** “What is confirmed, what is still an unverified oral claim, and what has no owner?”
- **Watch for:** V0006 OldTech (`PCJ-2612-02`, SGD 450,000, ER-02 Partial) has a reactivation request and verbal assurance but no complete GRN/procurement chain; no exposure reduction is authorized from verbal assurance. V0007 Harbour Legal (`PCJ-2612-03A/B`, SGD 200,000, ER-05 Open & Unassigned, due TBD) lacks two formal invoice IDs, service-period mapping, engagement scope and approval records; do not close it. V0001 Pacific Freight (`PCJ-2612-05A-C`, SGD 74,850) requires PO/receipt and threshold-evasion testing without inferred motive. Confirm shared `FIN_POST_SG02` use in the 4 Dec, 7 Dec and 11 Dec night batches, but keep named operator and remediation boundary unresolved. ER-04 and ER-05 have no owner.

### Stage 5 — Teams Compose Rewrite & Escalation Post

- **Say:** Paste the messy notes only into the `General` channel compose box. Use Copilot Rewrite and Adjust → Concise/Professional, but do not replace the baseline by posting.
- **Ask:** “Which rewrite keeps every amount and status label but avoids turning a Partial or Blocked evidence gate into readiness?”
- **Watch for:** The rewrite must include exact ER owners/due dates and the conditional SGD 18.0M bridge. It must not use a readiness promise or a full-renewal announcement.

### Stage 6 — Cross-App Synthesis & Final Review

- **Say:** Use Teams M365 Copilot chat across four Outlook threads, three Teams channels and the SharePoint documents, workbooks and Lists. Produce one 18 Dec Pre-Read & Action Matrix.
- **Ask:** “Which contradiction changes a committee decision, and which missing owner prevents a gate from closing?”
- **Watch for:** Preserve the SGD 25.0M versus SGD 18.0M distinction, the SGD 17.8M base and SGD 0.2M gap, exact PCJ totals and both ER-01 timestamps. Require owner, due date and next action on every unresolved row.

### Optional A — Live Teams Meeting Copilot & Recap

- **Say:** Open the meeting draft created in Stage 3 and start Live Transcription. Run a 60-second two-person script and keep Meeting Copilot and Recap evidence-led. This does not wait for calendar or meeting-chat import.
- **Watch for:** Confirm the tenant allows Teams meeting transcription and Meeting Copilot before the session.
- **Ask:** “What can the model confirm now, and what should it hold for follow-up?”
- **Watch for:** A Recap does not approve a facility or verify evidence. It must distinguish a recommendation, a conditional approval and release of the held SGD 7.0M.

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
