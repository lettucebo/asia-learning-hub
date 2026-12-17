**語言：** [English (Primary)](../../instructor-guide.md) · [简体中文](../zh-CN/instructor-guide.md) · **繁體中文** · [日本語](../ja/instructor-guide.md) · [한국어](../ko/instructor-guide.md)

[概覽](./README.md) · [實驗手冊](./lab.md) · [提示語包](./prompt-pack.md) · **講師指南** · [資料預覽](./data-preview.md)

# 講師指南

## 課前準備

- 確認每位學員都具有 M365 Copilot 授權。
- 確認 New Outlook 或 Outlook on the web 與 Teams 可正常使用，且簡報者可以開啟 Meridian Credit & Audit Workspace。
- 驗證兩份 SharePoint DOCX 資產、三份提供的工作簿、`Evidence Request Tracker` 與 `Credit Committee Decision Log`。
- 確認四條 Outlook 討論串共有 18封郵件，且營收沖銷討論串顯示預期的 `Summary by Copilot` 引用。
- 課前先執行[提示語包](./prompt-pack.md)中的一個提示語，並保留一份成功的 Copilot 結果作為備援。
- 演練 ER-01 期限衝突、五組例外及完整續約與過橋融資的用語。
- 在 60 分鐘主線中保持所有寄送、發佈及會議邀請動作停用。多位參與者的郵件回覆及會議邀請（階段 2、3A、3B 及 3C 時段搜尋）僅可 Save draft / preview，絕不寄送給共用示範帳戶。
- 個人 0-attendee 行事曆區塊（3C Focus Time 與 3D Auto-Reschedule 測試）僅儲存於簡報者自己的主要行事曆，不寄送邀請；課後可視情況刪除測試區塊。
- Calendar Instructions（3D）停在 Copilot confirmation card — 絕不按 Approve；Settings 唯讀檢視。授課前確認租用戶已推出此功能。
- 選修 A 與選修 C：課前預檢私人、已排程 Teams 示範會議及即將到來的已排程會議，確認 organizer 與所有 attendees 僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。
- 選修 C：課前驗證 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**，並準備一場已排程、已完成前置檢查、簡報者可存取的即將到來 1:1 或內容豐富的示範會議。

## 建議的 60 分鐘流程

| 時間 | 時長 | 階段 | 重點 |
| --- | --- | --- | --- |
| 0–5 min | 5 min | 準備 | 歡迎學員、說明 Meridian 關帳前情境、檢查 Outlook／Teams／SharePoint 存取權，以及 7-part prompt formula。 |
| 5–13 min | 8 min | 階段 1 | 營收沖銷的 Summary by Copilot、18 封郵件分流及 Top 5／ER-01 Ground Truth。 |
| 13–22 min | 9 min | 階段 2 | 以 `/` 參照執行長簡報草稿，以及針對生硬草稿使用 Coaching by Copilot。 |
| 22–32 min | 10 min | 階段 3 | 3A 會議草稿，加上選定的 3B–3D 行事曆議程、Focus Time、時段及自動化重點。 |
| 32–42 min | 10 min | 階段 4 | 在 `Audit-and-Exceptions` 與 `Collateral-and-IT-Controls` 中選定 Catch-Up 討論；執行引用稽核。 |
| 42–49 min | 7 min | 階段 5 | 在 `General` 中重寫並調整零散備註；保留未寄出的基準。 |
| 49–60 min | 11 min | 階段 6 | Teams M365 跨應用程式統整、18 Dec 預讀與行動矩陣及最終複核。 |

選修 A、B 與 C 是核心 60 分鐘路徑之外的預留時間／課後延伸；不要讓它們超出核心流程。

## Meridian 關帳前情境 — 1 分鐘腳本

> Meridian Retail Group Pte. Ltd. 是一家虛構的區域零售商，在新加坡、馬來西亞及泰國共有 18 間門市、一個電子商務平台及三個配送中心。我們正在為 18 Dec 2026 委員會準備獨立的關帳前授信審查。
>
> 12 月初即時年初至今資料顯示營收 SGD 144.6M (+19.4%)、PBT SGD 5.1M (-27.8%)、存貨 SGD 28.9M (+41.2%)、應收帳款 SGD 13.5M (+64.3%)。PCJ-2612-01 已使 ICR 從 3.2x 降至 2.4x，低於 2.75x 的軟性觸發門檻；Current Ratio 為 1.19x，低於 1.25x；DSO 為 63 天，高於 60 天。
>
> 五組例外合計 SGD 2,074,750。調整後合格借款基礎為 SGD 17.8M，完整 SGD 25.0M 授信額度尚未放行。我們準備採取的立場，是一筆有條件的 60-day SGD 18.0M bridge，保留 SGD 7.0M；過橋融資上限比調整後借款基礎高出 SGD 0.2M。今天我們要使用 Copilot 揭示、引用並區分佐證，而不是核准授信額度。

## 應教授的用語

- **Pre-close** — 在最終年終關帳數據鎖定前進行的複核期間。
- **Cut-off** — 決定營收或費用項目屬於哪個期間的時間界線。
- **ICR** — Interest Coverage Ratio；基準與調整後的敏感度必須保持可見。
- **Adjusted eligible borrowing base** — 排除特定項目並套用預付率處理後的抵押品價值。
- **Evidence gate** — 在授信額度或控制結論可變更前，必須完成並獲接受的項目。
- **Status label** — 以來源為依據的分類：Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。
- **Shared posting profile** — 用於交易且可能需要具名操作員歸屬的憑證。
- **Held tranche** — 經單獨委員會決策及佐證結案前保留且未釋出的容量。

## 分階段交付

### 準備

- **說：**這是獨立的關帳前複核，不是完整年度 Excel workbook。Source of truth 是 `scenario.json`；簡報者的角色是將 Copilot 輸出與精確的郵件、Teams 回覆及 SharePoint 項目比較。
- **問：**「每位學員都能開啟 New Outlook 或 Outlook on the web、Teams 及 Meridian Credit & Audit Workspace 嗎？」
- **注意：**確認簡報者沒有意外修改既有帳戶。保持 Send／Post 停用，並在不變更租用戶基準的情況下測試 Copilot 結果。

### 階段 1 — Outlook 討論串摘要與收件匣分流

- **說：**開啟主旨為 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** 的郵件討論串，並使用 **Summary by Copilot**。第一次複核應找到 `PCJ-2612-01`，而不是泛泛的關帳摘要。接著交叉追蹤四個實際主旨群組中的全部 18 封郵件：`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`、`Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`、`Meridian Retail Collateral Haircut & ERP Privileged Access Findings` 及 `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`。
- **問：**「哪些佐證已確認，郵件與追蹤清單意見不一時，哪個 ER 項目仍未解決？」
- **注意：**學員必須點擊編號引用。Ground Truth 是 SGD 2,074,750、ICR 3.2x→2.4x 低於 2.75x、Current Ratio 1.31x→1.19x 低於 1.25x、DSO 58→63 高於 60，以及 ER-01 在 17 Dec 17:00 與 18 Dec 12:00 的衝突。

### 階段 2 — Outlook 草稿與 Copilot 教練

- **說：**在 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 郵件討論串中，使用 `/` 參照 `/Meridian_PreClose_Executive_Briefing.docx`。草稿只能建議條件式考慮 SGD 18.0M bridge，不可承諾完整的 SGD 25.0M capacity。
- **問：**「你會如何重寫指責性的備註，使其要求取得佐證並保留決策邊界？」
- **注意：**刻意生硬的草稿只用於示範 Tone、Reader Sentiment 與 Clarity。保持 Save-draft 狀態，並確認教練後的重寫包含 SGD 0.2M 借款基礎缺口。

### 階段 3 — Outlook 行事曆與 Schedule with Copilot

- **說：**預設在 10 分鐘內完成 3A 加 1–2 個選定的 3B–3D 重點；只有序列穩定且已演練時，才執行完整的 3A–3D。若選擇 3D，需先完成 3C，或預先建立並驗證簡報者自己主要行事曆上的 0-attendee 個人 Focus Time 區塊；Calendar Instructions 可以獨立執行。
- **3A — Email → Meeting Draft：**從 18 Dec Credit Committee Alignment 郵件討論串啟動。Schedule with Copilot 會根據主旨、參與者及討論串脈絡建立 30 分鐘草稿。人工調和 ER-01–06。使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。
- **3B — Calendar Event Form：**直接從 Calendar → New event 啟動。先輸入會議標題及示範參與者，因為這是讓 Auto draft an agenda 顯示的必要步驟。在描述欄位開啟 Copilot、選取 Auto draft an agenda、輸入 `/` 以選擇 `/Meridian_PreClose_Executive_Briefing.docx`、調整議程並示範 tone/length 控制。選取 **Keep it**，將選定的議程版本插入事件描述；若不需要則選取 **Discard**。要保留草稿，使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。
- **3C — Copilot Chat in Calendar：**在簡報者自己的主要行事曆封鎖個人 45 分鐘、0-attendee Focus Time，複核 ER-01–06。接著僅預覽 Lee Gu 與 Lidia Holloway 的 30 分鐘時段，以處理 ER-01 衝突；絕不寄送。
- **3D — Calendar Automation：**Automatically Reschedule Events 需先完成 3C，或預先建立並驗證簡報者自己主要行事曆上的 0-attendee 個人 Focus Time 區塊。於該區塊啟用 Automatically Reschedule Events，並針對個人或 1:1 範圍處理 Busy/OOF 衝突。設定可接受的日期／時間、保留一個開放的 fallback slot，先完成儲存，再針對衝突的個人 Busy 事件示範移動。到 **Outlook Notifications pane** 驗證移動與紀錄。Calendar Instructions 可以獨立執行；停在 confirmation card 且絕不按 Approve；Settings 唯讀檢視。
- **問：**「哪些 3A–3D 動作停留在 draft/preview，哪些個人行事曆動作停留在簡報者自己的主要行事曆？」
- **注意：**聲明會議負責人前，先調和 ER-01 衝突的截止時間。不要寄送共用帳戶邀請，也不要在 3C/3D 個人區塊中加入參與者。官方 Auto-Reschedule 範圍不包含 Tentative 衝突，只適用個人/1:1；支援案例為 Busy/OOF 衝突。
### 階段 4 — Teams 頻道 Catch-Up 與引用稽核

- **說：**開啟 2026 年 12 月 12 日 11:00 SGT 發佈於 `Audit-and-Exceptions` 的調和討論，以及 2026 年 12 月 13 日 09:30 SGT 發佈於 `Collateral-and-IT-Controls` 的抵押品／存取年表。只 Catch Up 選定的回覆，不要摘要整個 Team。
- **問：**「哪些已確認、哪些仍是未驗證口頭主張、哪些沒有負責人？」
- **注意：**V0006 OldTech（`PCJ-2612-02`，SGD 450,000，ER-02 Partial）僅有重新啟用申請與口頭保證，缺少完整 GRN／採購鏈佐證，不得據口頭保證調降曝險。V0007 Harbour Legal（`PCJ-2612-03A/B`，SGD 200,000，ER-05 Open & Unassigned，Due TBD）缺少兩張正式發票識別碼、服務期間對應、委任範圍與核准紀錄，不得結案。V0001 Pacific Freight（`PCJ-2612-05A-C`，SGD 74,850）須查核 PO／驗收及雙簽門檻規避情形，不得據資料推論動機。確認共用帳號 `FIN_POST_SG02` 已於 12 月 4、7、11 日夜間批次使用，但具名操作員歸屬與補救邊界仍未解決。ER-04 與 ER-05 沒有負責人。

### 階段 5 — Teams Compose 重寫與升級貼文

- **說：**只在 `General` 頻道撰寫框貼上零散備註。使用 Copilot Rewrite 與 Adjust → Concise／Professional，不要透過發佈取代基準。
- **問：**「哪份重寫保留每個金額與狀態標籤，同時不把 Partial 或 Blocked 佐證閘門說成已就緒？」
- **注意：**重寫必須包含精確的 ER 負責人／期限及有條件的 SGD 18.0M bridge。不得使用就緒承諾或完整續約公告。

### 階段 6 — 跨應用程式統整與最終複核

- **說：**使用 Teams M365 Copilot chat，跨越四條 Outlook 討論串、三個 Teams 頻道，以及 SharePoint 文件、工作簿與清單。產出一份 18 Dec 預讀與行動矩陣。
- **問：**「哪項矛盾會改變委員會決策，哪個缺失負責人會讓閘門無法關閉？」
- **注意：**保留 SGD 25.0M 與 SGD 18.0M 的區別、SGD 17.8M 基礎及 SGD 0.2M 缺口、精確的 PCJ 總額及 ER-01 的兩個時間戳記。每個未解決列都必須包含負責人、期限及下一步行動。

### 選修 A — 即時 Teams Meeting Copilot 與 Intelligent Recap

- **說：**使用獨立的私人、已排程 Teams 示範會議，並啟用 Live Transcription，會議持續至少 5 分鐘以符合 Teams AI summary/Recap 門檻。課前預檢 organizer 與所有 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。不得使用階段 3 的未寄草稿、Teams 頻道會議或 ad-hoc call。執行 60 秒雙人腳本，使用即時 Meeting Copilot 找出決策、未完成閘門、負責人及下一步行動，並嚴格在會議後驗證 Recap。
- **注意：**課前確認租用戶允許 Teams meeting transcription 與 Meeting Copilot。不要把 Recap 驗證當成即時會議動作。
- **問：**「Meeting Copilot 可以從即時佐證確認哪些負責人或下一步行動欄位，哪些仍未解決？」
- **會議後：**會議結束且 recap 產物準備就緒後，驗證 Teams Intelligent Recap。課前啟用 Recording（錄影），並確認共用檔案簡報者可存取，才示範錄影或共用檔案連結。接著在 Outlook 行事曆（New Outlook 或 Outlook on the web）開啟同一場過去會議，檢視 Meeting Recap in Outlook Calendar 的摘要、逐字稿、錄影及共用檔案連結。排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。
- **注意：**Recap 不核准授信額度，也不驗證佐證。它必須區分建議、有條件核准及釋出保留的 SGD 7.0M。

### 選修 C — Outlook 行事曆會議準備（`Prepare for your meeting with Copilot`）

- **前置條件：**使用一場已排程、已完成前置檢查、簡報者可存取的即將到來 1:1 或內容豐富的示範會議。課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。絕對不要寄送邀請給共用示範帳戶；未寄出的草稿不會觸發 Insights。課前驗證 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings。
- **說：**在 New Outlook 或 Outlook on the web 中開啟已排程會議事件，並檢視頂端的 **Prepare for this meeting** Insights 卡片。
- **注意：**涵蓋 Overview、Tasks、Actions、Recap、Topics 及相關郵件／文件；點擊 **Show more** 展開卡片其餘內容，或選取 **suggested prompt（建議提示語）**，在聊天中繼續準備。
- **Fallback：**若主動式 Insights 無法使用或未建立索引，直接從會議事件使用 Copilot Chat 準備（Prompt #25）作為 fallback。清楚說明 Chat fallback 不代表主動式行事曆 Insights 卡片可正常運作。
## 現有租用戶備註

提供的 `personas.json` 使用 `accountSource: Existing`。簡報者與學員身分已綁定租用戶；本套件不建立或取代這些帳戶。

- People Card 的職稱可能與情境角色不同。請使用情境中的角色職責，以及提供的顯示名稱／別名提示作為 Ground Truth，而不是租用戶中某人的現行職稱。
- 情境角色對應：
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
- **簡報者角色：**簡報者在示範中擔任 **Engagement Coordinator**。此角色負責協調來源與租用戶動作；它不是 People Card 中的虛構職稱。
- 不要修改既有的 `profile` 或 `managerRef` 欄位。既有帳戶保留租用戶綁定，簡報者則遵循套件中的角色對應。

## 選用租用戶資料建立檢查清單

僅供講師擁有的 M365 示範租用戶使用此檢查清單。

1. 使用 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)。驗證分支為 `fix/clean-visible-seed-markers`；本機已驗證提交為 **`9ef4c8d`**（完整 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）。推送至遠端前，以此分支／SHA 為準。
2. Clone 此產生器、建立 `.venv` 並同步公開 runtime lock：

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. 將 `config.json.example` 複製為 `config.json`。僅在 Process environment 設定 `M365_DEMO_CLIENT_SECRET`。絕對不要提交 secret 或將其放入 JSON。
   本機 `config.json` 需設定 `presenterUpn`、`personas.packPath`（指向本套件的 `personas.json`）及 `personas.accountMappings`（將 11 個 personaId 一一對應既有 UPN，且不得重複或包含 Presenter）；磁碟上不得已有 `bindingPath` 或 `.journal.json`。詳細設定與前置條件（PowerShell 7.5+、Python 3.11+、uv、seeding app）見 generator 的 `docs/getting-started.md`。
4. 使用本套件的 [`scenario.json`](../../data-files/m365-seed/scenario.json) 與 [`personas.json`](../../data-files/m365-seed/personas.json)。必要時可變更 `scenario.title`（例如 `20261218-MS4018`）及 `sharepoint.sites[0].alias`；除非刻意建立另一個示範，否則維持其餘種子值不變。
5. 使用 `Existing` binding。省略 `profile` 與 `managerRef`，並對既有租用戶帳戶不做任何變更。保留 `personas.json` 中精確的顯示名稱／別名對應。
6. 執行：

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   以互動方式執行 `RunAll`，或在需要記錄的非互動呼叫方式中使用 `-ConfirmTarget "<tenantId>/<runId>"`；僅在自訂 persona pack 需修改既有帳戶的 `profile` 或 `managerRef`，或採用 `Managed` 模式時才執行 `InitializePersonas`。

7. 驗證後，在 Presenter UI 開啟實際的 Outlook 討論串、Teams 頻道與 SharePoint site。授課前檢查實際讀回結果及 Copilot 引用。成功建立資料不代表 Copilot UI 或會議 Recap 已準備就緒。

## 六個複核問題與重點整理

### 六個複核問題

1. **Source：**哪封精確的郵件、Teams 貼文／回覆或 SharePoint 列支援此觀點？
2. **Evidence：**哪份日記帳、比率、期限或控制紀錄予以驗證或提出質疑？
3. **Status：**它是 Confirmed、Inferred、Assumed、Conflicting 還是 Unresolved？
4. **Audience：**委員會需要摘要、條件，還是行動負責人與期限？
5. **Action：**接下來要求取得哪些佐證或決策，負責人是誰？
6. **Professional boundary：**這是建議、有條件核准立場還是不受支持的授信額度主張？

### 重點整理

1. 在複製 Copilot 摘要前，檢查完整來源。
2. 保留精確比率、日記帳識別碼、期限及授信額度。
3. 區分財務曝險與控制及抵押品閘門。
4. 不要將口頭敘述、Partial ER 狀態或 Unassigned 項目稱為已確認。
5. 將 SGD 25.0M 續約與有條件的 SGD 18.0M bridge 分開處理。
6. 結尾列出負責人與下一步行動；結案與另行決策完成前，保留剩餘的 SGD 7.0M tranche。
