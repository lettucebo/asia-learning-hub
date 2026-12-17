**語言：** [English (Primary)](../../README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [日本語](../ja/README.md) · [한국어](../ko/README.md)

[概覽](./README.md) · [實驗手冊](./lab.md) · [提示語包](./prompt-pack.md) · [講師指南](./instructor-guide.md) · [資料預覽](./data-preview.md)

# Microsoft 365 Copilot 在 Outlook 與 Teams 的漸進式授信、財務與稽核示範

> [!WARNING]
> 本套件使用 Meridian Retail Group Pte. Ltd. 的虛構訓練資料。Copilot 提出建議，團隊負責驗證。本內容不是授信、稽核或法律建議。

## 情境

這是一場 **獨立型關帳前授信額度審查**，涵蓋 **2026-12-08 至 2026-12-15**。資料採用 11M 加上 12 月初的即時年初至今資料，並供 **18 Dec 2026 Pre-Close Credit Committee** 評估 **SGD 25.0M Revolving Working Capital Facility**。

此獨立套件是 `Excel Copilot Finance Audit Progressive` 的獨立姊妹套件；後者採用完整 FY2026 實際營收 **SGD 151.8M**、**20 Feb 2027** 董事會期限及 `JRN-*` 日記帳識別碼。本套件另有自行一致的 11M 加上 12 月即時基準：營收 **SGD 144.6M (+19.4%)**、PBT **SGD 5.1M (-27.8%)**、存貨 **SGD 28.9M (+41.2%)**、應收帳款 **SGD 13.5M (+64.3%)**。例外項目母體是 **2026-11-28 至 2026-12-11** 的已過帳集合 `PCJ-2612-01` 至 `PCJ-2612-05C`。

Meridian Retail Group Pte. Ltd. 是虛構的區域企業：在新加坡、馬來西亞及泰國共有 18 間門市、一個電子商務平台及三個配送中心。12 月 18 日的決策必須調和債務保障比率、日記帳佐證、供應商與付款控制、ERP 存取、存貨抵押品及授信額度容量。

跨應用程式的委員會 Ground Truth 是前 5 大曝險合計 **SGD 2,074,750**；ICR **3.2x → 2.4x**（相對於 **2.75x**）、Current Ratio **1.31x → 1.19x**（相對於 **1.25x**），以及 DSO **58 → 63 days**（相對於 **60 days**）。ER-01 的郵件期限為 **17 Dec 2026, 17:00 SGT**，但 SharePoint Tracker 的期限為 **18 Dec 2026, 12:00 SGT**；調和前兩者都應保持可見。

## 痛點

- 信貸與財務佐證分散於 Outlook 討論串、Teams 討論、SharePoint 文件、工作簿及清單。
- 高額日記帳、債務保障比率調整及控制例外難以統整成一份以佐證為核心的委員會立場。
- 複核者可能將口頭升級、未完成的佐證要求或未指派負責人誤認為已確認結論。
- 授信措辭可能誇大建議：條件式過橋融資不是完整續約核准，也不代表可立即釋出保留容量。

## 效益

- 摘要並分流 Outlook 討論串，同時保留來源參照及未解決的期限。
- 草擬並教練專業的委員會與升級溝通，但不繞過人工複核。
- 示範僅儲存的行事曆草稿、個人 Focus Time、時段預覽及行事曆自動化，不寄送邀請或核准指示。
- 使用 Teams Catch Up 與引用檢查，區分已確認事實、未驗證的口頭內容及缺失的負責人。
- 將四條 Outlook 討論串、三個 Teams 頻道及提供的 SharePoint 資產統整成可追溯的預讀資料與行動矩陣。

## 示範步驟

**準備 5 min** → **階段 1 Outlook 摘要與分流 8 min** → **階段 2 Outlook 草稿與教練 9 min** → **階段 3 — Outlook 行事曆與 Schedule with Copilot：10 min** → **階段 4 Teams Catch-Up 與引用稽核 10 min** → **階段 5 Teams 重寫與升級貼文 7 min** → **階段 6 跨應用程式統整與複核 11 min**

### 60 分鐘主線

操作步驟請參閱[實驗手冊](./lab.md)，可直接複製的提示語請參閱[提示語包](./prompt-pack.md)。

| 階段 | 時間 | 示範重點 |
| --- | ---: | --- |
| 準備 | 5 min | 開啟 New Outlook 或 Outlook on the web，以及 Teams；確認存取權、提供的來源及 7-part prompt formula。 |
| 階段 1 — Outlook 討論串摘要與收件匣分流 | 8 min | 摘要營收沖銷郵件討論串，再交叉追蹤四條 Outlook 討論串中的所有近期 Meridian Pre-Close Review 郵件。 |
| 階段 2 — Outlook 草稿與 Copilot 教練 | 9 min | 使用 `/` 參照執行長簡報，草擬委員會回覆並教練刻意寫得生硬的草稿。 |
| 階段 3 — Outlook 行事曆與 Schedule with Copilot | 10 min | 使用 3A–3D 重點草擬僅儲存的 30 分鐘對齊會議、議程或個人行事曆動作、時段預覽及選用的自動化。 |
| 階段 4 — Teams 頻道 Catch-Up 與引用稽核 | 10 min | 開啟兩個 Teams 頻道中選定的多回覆討論，並驗證引用，而非摘要整個工作區。 |
| 階段 5 — Teams Compose 重寫與升級貼文 | 7 min | 在 Teams compose box 中重寫零散的升級備註，並維持基準內容不變。 |
| 階段 6 — 跨應用程式統整與最終複核 | 11 min | 將四條 Outlook 討論串、三個 Teams 頻道及提供的 SharePoint 資產統整成委員會預讀資料與行動矩陣。 |
| **總計** | **60 min** | **5 + 8 + 9 + 10 + 10 + 7 + 11 = 60 分鐘。** |

**階段 3 子部分：** **3A** Email → Meeting Draft；**3B** Calendar Event Form 議程搭配 Context IQ；**3C** 個人 Focus Time 與僅預覽的時段搜尋；**3D** Auto-Reschedule 與僅到 confirmation card 的 Calendar Instructions。

## 選修延伸

### 選修 A — 即時 Teams Meeting Copilot 與 Intelligent Recap

使用一場**獨立的私人、已排程 Teams 示範會議**，並啟用 Live Transcription。課前預檢 organizer 與所有 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。不得使用階段 3 的未寄會議草稿、Teams 頻道會議或 ad-hoc call。

會議必須持續**至少 5 分鐘**，才符合 Teams AI summary/Recap 門檻。會議期間，執行 60 秒雙人腳本，使用即時 **Meeting Copilot** 找出決策、未完成閘門、負責人及下一步行動；不得在即時會議中驗證 Recap。只在會議結束後驗證 Recap。

會議結束且 recap 產物準備就緒後，驗證 **Teams Intelligent Recap**。課前啟用 **Recording（錄影）**，並確認共用檔案簡報者可存取。接著在 Outlook 行事曆（New Outlook 或 Outlook on the web）開啟同一場過去會議，檢視 **Meeting Recap in Outlook Calendar**，包含會議摘要、逐字稿、錄影及共用檔案連結。正式排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。

授課前確認租用戶允許 Teams meeting transcription 與 Meeting Copilot。

### 選修 B — 選用的自助租用戶資料建立（`M365DataGenerator`）

這是選用項目。若不建立示範租用戶，可使用[資料預覽](./data-preview.md)直接檢視 GitHub 上的所有 Outlook 討論串、Teams 討論、SharePoint 清單、工作簿及 Word 簡報。預設實驗支援既有示範租用戶；只有講師打算建立自有 M365 示範租用戶時，才使用 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)。

1. Clone 此產生器並切換至分支 `fix/clean-visible-seed-markers`。本機已驗證提交為 **`9ef4c8d`**（完整 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）。推送至遠端前，以此分支與 SHA 為參考。
2. 準備本機虛擬環境：

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. 將 `config.json.example` 複製為本機 `config.json`。在 Process environment 設定 `M365_DEMO_CLIENT_SECRET`；絕對不要將 secret 寫入 `config.json`、原始碼控制或情境／Persona 套件。
   本機 `config.json` 必須設定 `presenterUpn`、將 `personas.packPath` 指向本套件的 `personas.json`，並將 `personas.accountMappings` 一一對應所有 11 個 persona ID 到既有 UPN，不得重複或對應 Presenter；磁碟上不得已有 `bindingPath` 或 `.journal.json`。詳細設定與前置條件（PowerShell 7.5+、Python 3.11+、uv 與 seeding app）見產生器的 `docs/getting-started.md`。
4. 在本套件的 `data-files/m365-seed/scenario.json` 中，可選擇重新命名 `scenario.title`（例如 `20261218-MS4018`）及 `sharepoint.sites[0].alias`。除非講師刻意建立另一個情境，否則保留所有提供的資料值與資產參照。
5. 依下列順序執行離線／線上序列：

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   執行 `RunAll` 採互動模式；只有已記錄的非互動呼叫方式，才加上 `-ConfirmTarget "<tenantId>/<runId>"`；只有自訂 persona pack 需要修改既有帳戶的 `profile` 或 `managerRef`，或使用 `Managed` 模式時，才執行 `InitializePersonas`。

   使用 Existing binding。不要在 Persona 項目中加入 `profile` 或 `managerRef`，也不要修改或取代既有租用戶帳戶。成功執行後，在 Presenter UI 中實際驗證郵件、Teams、SharePoint、工作簿及清單讀回；資料建立結果不足以證明 Copilot UI 已可使用。

### 選修 C — Outlook 行事曆會議準備（`Prepare for your meeting with Copilot`）

前置條件：使用一場**已排程、已完成前置檢查、簡報者可存取的即將到來 1:1 或內容豐富的示範會議**。課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。絕對不要寄送邀請給共用示範帳戶；未寄出的草稿不會觸發 Insights。課前請驗證 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。

在 New Outlook 或 Outlook on the web 中開啟已排程的會議事件。檢視頂端的 **Prepare for this meeting** Insights 卡片，包括 Overview、Tasks、Actions、Recap、Topics 及相關郵件／文件。點擊 **Show more** 展開卡片其餘內容，或選取 **suggested prompt（建議提示語）**，在聊天中繼續準備。

Fallback：如果主動式 Insights 無法使用或未建立索引，直接從會議事件使用 Copilot Chat 準備（提示語 #25）會是**備援方式**。Chat 備援不代表主動式行事曆 Insights 卡片可正常運作。

## 示範成果

課程結束時，簡報者／團隊將產出：

- 附引用的 Outlook 收件匣／討論串摘要，涵蓋前 5 大關帳前例外、精確的債務保障比率比較及 ER-01 期限衝突。
- 一份已教練、未寄出的委員會回覆，保留有條件的 SGD 18.0M 過橋融資並保留剩餘 SGD 7.0M。
- 一份僅儲存的會議或行事曆草稿，包含參與者、主旨及人工手動檢查的佐證閘門；另含個人 0-attendee Focus Time 區塊、僅預覽的時段檢查，以及選用的自動重新排程／僅到 confirmation card 的 Calendar Instructions。
- 經引用稽核的 Teams Catch-Up，區分已確認事實、未驗證口頭內容及缺失負責人。
- 一份已重寫、未發佈的 Teams 升級摘要，包含狀態標籤與具名的後續行動。
- 一份以提供的 Outlook、Teams 與 SharePoint 來源為依據的單頁 18 Dec Credit Committee Pre-Read & Action Matrix。

## 先決條件

- Microsoft 365 Copilot 授權。
- New Outlook 或 Outlook on the web。
- 可存取提供的 Team 與頻道的 Microsoft Teams。
- 可存取 Meridian Credit & Audit Workspace 的 SharePoint 權限。
- 簡報者具備在示範租用戶中檢視、草擬及排程的權限；絕對不要將共用帳戶當作寄件目標或會議擁有者。

## 本套件檔案

| 檔案 | 用途／實際路徑 |
| --- | --- |
| [`./README.md`](./README.md) | English-primary 套件概覽與 60 分鐘主線。 |
| [`./lab.md`](./lab.md) | 包含答案檢查的逐步六階段實驗手冊。 |
| [`./prompt-pack.md`](./prompt-pack.md) | 可直接複製的提示語與明確的草稿／貼文狀態。 |
| [`./instructor-guide.md`](./instructor-guide.md) | 引導、流程與租用戶資料建立指引。 |
| [`./data-preview.md`](./data-preview.md) | 所有已建立 Outlook、Teams、SharePoint 清單、工作簿及 DOCX 示範資料的唯讀預覽（不需建立租用戶資料）。 |
| [`../../data-files/m365-seed/scenario.json`](../../data-files/m365-seed/scenario.json) | **119.5 KB**；權威的 Outlook 討論串、Teams 訊息、SharePoint 清單／資產及例外資料。 |
| [`../../data-files/m365-seed/personas.json`](../../data-files/m365-seed/personas.json) | **2.5 KB**；Existing persona bindings 與顯示名稱／別名提示。 |
| [`../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**；執行長簡報與 ER tracker來源。 |
| [`../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**；ERP 存取、存貨及抵押品佐證備註。 |
| 在地化文件（`./locales/`） | English（根目錄）為主要版本。翻譯：[简体中文](../zh-CN/README.md) · [繁體中文](./README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)。 |

## 快速參考

### 7-part Prompt Formula

`扮演 [role]。使用 [source/thread/channel] 執行 [task]。聚焦於 [what matters]。提供 [format]。保持 [length/tone/audience]。區分已確認、推論及未解決的內容。顯示每項來源引用。`

### Status Labels

- `✓ Confirmed` — 由經檢查的來源直接佐證。
- `≈ Inferred` — 根據現有佐證推論得出。
- `? Assumed` — 取決於明確的假設。
- `⇄ Conflicting` — 不同來源指向相反方向。
- `… Unresolved` — 負責人、期限或佐證項目仍待處理。

### 六個複核問題

1. **Source** — 哪個 Outlook、Teams 或 SharePoint 項目支援此觀點？
2. **Evidence** — 哪筆日記帳、比率、文件或時間戳記予以驗證？
3. **Status** — 是 Confirmed、Inferred、Assumed、Conflicting 還是 Unresolved？
4. **Audience** — 誰必須使用此資訊：委員會、財務、稽核、營運或客戶團隊？
5. **Action** — 接下來向哪位負責人請求哪些佐證或決策，期限為何？
6. **Professional boundary** — 這是建議、有條件立場還是不受支持的核准主張？
