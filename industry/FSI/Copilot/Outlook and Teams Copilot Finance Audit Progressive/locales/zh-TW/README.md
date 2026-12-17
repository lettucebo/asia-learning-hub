**語言：** [English (Primary)](../../README.md) · [简体中文](../zh-CN/README.md) · **繁體中文** · [日本語](../ja/README.md) · [한국어](../ko/README.md)

[概覽](./README.md) · [實驗手冊](./lab.md) · [提示語包](./prompt-pack.md) · [講師指南](./instructor-guide.md) · [資料預覽](./data-preview.md)

# Microsoft 365 Copilot 在 Outlook 與 Teams 的漸進式授信、財務與稽核示範

> [!WARNING]
> 本套件使用 Meridian Retail Group Pte. Ltd. 的虛構訓練資料。Copilot 提出建議，團隊負責驗證。本內容不是授信、稽核或法律建議。

## 情境

這是一場**獨立型關帳前授信額度審查**，涵蓋 **2026-12-08 至 2026-12-15**。資料採用 11M 加上 12 月初的即時年初至今資料，並供 **18 Dec 2026 Pre-Close Credit Committee** 評估 **SGD 25.0M Revolving Working Capital Facility**。

此獨立套件是 `Excel Copilot Finance Audit Progressive` 的獨立姊妹套件；後者採用完整 FY2026 實際營收 **SGD 151.8M**、**20 Feb 2027** 董事會期限及 `JRN-*` 日記帳識別碼。本套件另有自行一致的 11 月加上 12 月即時基準：營收 **SGD 144.6M (+19.4%)**、PBT **SGD 5.1M (-27.8%)**、存貨 **SGD 28.9M (+41.2%)**、應收帳款 **SGD 13.5M (+64.3%)**。例外項目母體是 **2026-11-28 至 2026-12-11** 已過帳的 `PCJ-2612-01` 至 `PCJ-2612-05C`。

Meridian Retail Group Pte. Ltd. 是虛構的區域零售集團，在新加坡、馬來西亞及泰國共有 18 間門市、一個電子商務平台及三個配送中心。12 月 18 日的決策必須統合債務保障比率、日記帳佐證、供應商與付款控制、ERP 存取、存貨抵押品及額度容量。

跨應用程式的委員會 Ground Truth 是前 5 大風險曝險合計 **SGD 2,074,750**；ICR **3.2x → 2.4x**（相對於 **2.75x**）、流動比率 **1.31x → 1.19x**（相對於 **1.25x**）、DSO **58 → 63 days**（相對於 **60 days**）。ER-01 的郵件期限為 **17 Dec 2026, 17:00 SGT**，但 SharePoint Tracker 的期限為 **18 Dec 2026, 12:00 SGT**；在完成調和前，兩者都應保持可見。

## 痛點

- 信貸與財務佐證分散於 Outlook 討論串、Teams 討論、SharePoint 文件、工作簿及清單。
- 高額日記帳、債務保障比率調整及控制例外難以統整成一份以佐證為核心的委員會立場。
- 複核者可能將口頭升級、未完成的佐證要求或未指派負責人誤認為已確認結論。
- 授信條款用語可能誇大建議：條件式過橋融資不是完整續約核准，也不代表可立即釋出保留容量。

## 效益

- 摘要並分流 Outlook 討論串，同時保留來源參照及未完成的期限。
- 草擬委員會與升級溝通文件並提供專業建議，同時不繞過人工複核。
- 使用 Teams Catch Up 與引用檢查，區分已確認事實、未驗證的口頭內容及缺失的負責人。
- 將四條 Outlook 討論串、三個 Teams 頻道及提供的 SharePoint 資產統整成可追溯的預讀資料與行動矩陣。

## 示範步驟

**準備 6 分鐘** → **階段 1 Outlook 摘要與分流 8 分鐘** → **階段 2 Outlook 草稿與 Copilot 教練 10 分鐘** → **階段 3 使用 Copilot 安排會議 6 分鐘** → **階段 4 Teams Catch-Up 與引用稽核 10 分鐘** → **階段 5 Teams 重寫與升級貼文 8 分鐘** → **階段 6 跨應用程式統整與最終複核 12 分鐘**

### 60 分鐘主線

操作步驟請參閱[實驗手冊](./lab.md)，可直接複製的提示語請參閱[提示語包](./prompt-pack.md)。

| 階段 | 時間 | 示範重點 |
| --- | ---: | --- |
| 準備 | 6 分鐘 | 開啟 New Outlook 或 Outlook on the web，以及 Teams；確認存取權、提供的來源及 7-part prompt formula。 |
| 階段 1 — Outlook 討論串摘要與收件匣分流 | 8 分鐘 | 摘要營收沖銷郵件討論串，再交叉追蹤四條 Outlook 討論串中所有近期的 Meridian Pre-Close Review 郵件。 |
| 階段 2 — Copilot 草擬與教練 | 10 分鐘 | 使用 `/` 參照執行長簡報，草擬委員會回覆並教練刻意寫得生硬的草稿。 |
| 階段 3 — 使用 Copilot 安排會議 | 6 分鐘 | 從授信委員會討論串儲存一份 30 分鐘的會前對齊會議草稿；由人工手動驗證參與者與佐證閘門。 |
| 階段 4 — Teams 頻道 Catch-Up 與引用稽核 | 10 分鐘 | 開啟兩個 Teams 頻道中選定的多回覆討論，並驗證引用，而非摘要整個工作區。 |
| 階段 5 — Teams Compose 重寫與升級貼文 | 8 分鐘 | 在 Teams Compose 框中重寫零散的升級備註，並維持基準內容不變。 |
| 階段 6 — 跨應用程式統整與最終複核 | 12 分鐘 | 將四條 Outlook 討論串、三個 Teams 頻道及提供的 SharePoint 資產統整成委員會預讀資料與行動矩陣。 |
| **總計** | **60 分鐘** | **6 + 8 + 10 + 6 + 10 + 8 + 12 = 60 分鐘。** |

## 選修延伸

### 選修 A — 即時 Teams Meeting Copilot 與 Intelligent Recap

將階段 3 的會議搭配一段 60 秒、兩人輪替腳本：

1. **簡報者：**請 Meeting Copilot 顯示目前討論過的決策、未完成閘門及負責人。
2. **合作夥伴：**回答追問，例如：「哪些是已確認項目、哪些尚未驗證、哪些沒有負責人？」
3. **兩人：**以過橋融資邊界收尾：建議一筆有條件的 SGD 18.0M 60-day bridge，保留 SGD 7.0M，且不要表示 SGD 25.0M 續約已核准。

開啟階段 3 建立的會議，啟用 Live Transcription，並執行 60 秒雙人演練。本項不會等待行事曆或會議聊天匯入。授課前請確認租用戶允許 Teams meeting transcription 與 Meeting Copilot。

### 選修 B — 選用的自助租用戶資料建立（`M365DataGenerator`）

這是選用項目。預設實驗支援既有示範租用戶；只有講師打算建立自有的 M365 示範租用戶時，才使用 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)。未建立示範租用戶的使用者可直接檢視 [資料預覽](./data-preview.md)。

1. Clone 此產生器並切換至分支 `fix/clean-visible-seed-markers`。本機已驗證提交為 **`9ef4c8d`**（完整 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）。推送至遠端前，以此分支／SHA 為準。
2. 準備本機虛擬環境：

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. 將 `config.json.example` 複製為本機 `config.json`。在 Process environment 設定 `M365_DEMO_CLIENT_SECRET`；絕對不要將 secret 寫入 `config.json`、原始碼控制或情境／Persona 套件。
   本機 `config.json` 需設定 `presenterUpn`、`personas.packPath`（指向本套件的 `personas.json`）及 `personas.accountMappings`（將 11 個 personaId 一一對應既有 UPN，且不得重複或包含 Presenter）；磁碟上不得已有 `bindingPath` 或 `.journal.json`。詳細設定與前置條件（PowerShell 7.5+、Python 3.11+、uv、seeding app）見 generator 的 `docs/getting-started.md`。
4. 在本套件的 `data-files/m365-seed/scenario.json` 中，可選擇重新命名 `scenario.title`（例如 `20261218-MS4018`）及 `sharepoint.sites[0].alias`。除非講師刻意建立另一個情境，否則保留所有提供的資料值與資產參照。
5. 請依下列順序執行離線／線上序列：

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   執行 `RunAll` 採互動模式；只有在記錄了必要的非互動呼叫方式時，才加上 `-ConfirmTarget "<tenantId>/<runId>"`；僅在自訂 persona pack 需修改既有帳戶的 `profile` 或 `managerRef`，或採用 `Managed` 模式時才執行 `InitializePersonas`。

   使用 `Existing` binding。不要在 Persona 項目中加入 `profile` 或 `managerRef`，也不要修改或取代既有租用戶帳戶。成功執行後，在 Presenter UI 中實際讀回並驗證郵件、Teams、SharePoint、工作簿及清單；建立資料的結果不足以證明 Copilot UI 已可用。

## 示範成果

課程結束時，簡報者／團隊將產出：

- 附引用的 Outlook 收件匣／討論串摘要，涵蓋前 5 大關帳前例外、精確的債務保障比率比較及 ER-01 期限衝突。
- 一份已教練、未寄出的委員會回覆，保留有條件的 SGD 18.0M 過橋融資，並保留剩餘的 SGD 7.0M。
- 一份僅儲存的會議草稿，包含參與者、主旨及人工手動檢查的佐證閘門。
- 經引用稽核的 Teams Catch-Up，區分已確認事實、未驗證的口頭內容及缺失的負責人。
- 一份已重寫、未發佈的 Teams 升級摘要，包含狀態標籤與具名的後續行動。
- 一份以提供的 Outlook、Teams 與 SharePoint 來源為依據的單頁 18 Dec Credit Committee Pre-Read & Action Matrix。

## 先決條件

- Microsoft 365 Copilot 授權。
- New Outlook 或 Outlook on the web。
- 可存取提供的 Team 與頻道的 Microsoft Teams。
- 可存取 Meridian Credit & Audit Workspace 的 SharePoint 權限。
- 簡報者具備在示範租用戶中檢視、草擬及安排會議的權限；絕對不要將共用帳戶當作寄件目標或會議擁有者。

## 本套件檔案

| 檔案 | 用途／實際路徑 |
| --- | --- |
| [`./README.md`](./README.md) | 英文主要套件概覽與 60 分鐘主線。 |
| [`./lab.md`](./lab.md) | 包含答案檢查的六階段逐步實驗手冊。 |
| [`./prompt-pack.md`](./prompt-pack.md) | 可直接複製的提示語，以及明確的草稿／貼文狀態。 |
| [`./instructor-guide.md`](./instructor-guide.md) | 引導、流程與租用戶資料建立指引。 |
| [`./data-preview.md`](./data-preview.md) | 未建立示範租用戶時可直接檢視的完整示範資料預覽。 |
| [`../../data-files/m365-seed/scenario.json`](../../data-files/m365-seed/scenario.json) | **119.5 KB**；權威的 Outlook 討論串、Teams 訊息、SharePoint 清單／資產及例外資料。 |
| [`../../data-files/m365-seed/personas.json`](../../data-files/m365-seed/personas.json) | **2.5 KB**；Existing Persona bindings 與顯示名稱／別名提示。 |
| [`../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**；執行長簡報及 ER 追蹤來源。 |
| [`../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**；ERP 存取、存貨及抵押品佐證備註。 |
| 在地化文件（`./locales/`） | English（根目錄）為主要版本。翻譯：[简体中文](../zh-CN/README.md) · [繁體中文](./README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)。 |

## 快速參考

### 7-part Prompt Formula

`扮演 [角色]。使用 [來源／討論串／頻道] 執行 [任務]。聚焦於 [重要事項]。提供 [格式]。保持 [長度／語氣／對象]。區分已確認、推論及未解決的內容。顯示每一項來源引用。`

### Status Labels

- `✓ Confirmed` — 已由經檢查的來源直接佐證。
- `≈ Inferred` — 根據現有佐證推論得出。
- `? Assumed` — 取決於明確的假設。
- `⇄ Conflicting` — 不同來源指向相反方向。
- `… Unresolved` — 負責人、期限或佐證項目仍待處理。

### 六個複核問題

1. **Source** — 哪個 Outlook、Teams 或 SharePoint 項目支援此觀點？
2. **Evidence** — 哪筆日記帳、比率、文件或時間戳記予以驗證？
3. **Status** — 是 Confirmed、Inferred、Assumed、Conflicting 還是 Unresolved？
4. **Audience** — 誰必須使用此資訊：委員會、財務、稽核、營運或客戶團隊？
5. **Action** — 團隊接下來應驗證或採取什麼行動，負責人是誰，期限為何？
6. **Professional boundary** — 這是建議、有條件立場還是不受支持的核准主張？
