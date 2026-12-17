**語言：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · **繁體中文** · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概覽](./README.md) · **實驗手冊** · [提示語包](./prompt-pack.md) · [講師指南](./instructor-guide.md) · [資料預覽](./data-preview.md)

# Outlook 與 Teams Copilot 漸進式財務、授信與稽核實驗

| 實驗資訊 | 內容 |
| --- | --- |
| 時長 | 主線 **52 分鐘** |
| 主要應用程式 | New Outlook 或 Outlook on the web；Microsoft Teams；同一 M365 租用戶中的 SharePoint |
| 對象 | 引導 Outlook 與 Teams 授信、財務與稽核示範的 MTT |
| 訓練授權 | 虛構示範資料；僅供訓練使用 |

> [!WARNING]
> 本實驗中的所有組織、人員、佐證要求及授信額度立場均為虛構。本演練示範以來源為依據的複核，而非任何實際授信、稽核或法律決策。

## 準備

**6 分鐘 · 工作區、Copilot 存取權與 7-part prompt formula**

1. 確認簡報者與學員在 **New Outlook 或 Outlook on the web** 和 **Microsoft Teams** 中都能使用 M365 Copilot。
2. 開啟提供的 Meridian Credit & Audit Workspace。確認可存取 SharePoint 檔案、`Evidence Request Tracker`、`Credit Committee Decision Log` 及三份資料工作簿。
3. 在實驗旁邊開啟[提示語包](./prompt-pack.md)。使用 7-part Prompt Formula：`扮演 [角色]。使用 [來源／討論串／頻道] 執行 [任務]。聚焦於 [重要事項]。提供 [格式]。保持 [長度／語氣／對象]。顯示引用。`
4. 全程持續套用三項習慣：**檢查精確來源 · 保留狀態標籤 · 呈現前先驗證**。

> [!IMPORTANT]
> 本實驗刻意採用未寄出的草稿及未發佈的摘要。
>
> - 多位參與者的郵件回覆及會議邀請（階段 2、3A、3B 及 3C 時段搜尋）僅 **Save draft / preview only — 絕不寄送**給共用示範帳戶。
> - 個人 0-attendee 行事曆區塊（3C Focus Time 與 3D Auto-Reschedule 測試）僅儲存於簡報者自己的主要行事曆，不寄送邀請；課後可視情況刪除測試區塊。
> - Calendar Instructions（3D）停在 Copilot confirmation card — **絕不按 Approve**。檢視 Settings 時僅可讀取。

## 階段 1 — Outlook 討論串摘要與收件匣分流

**8 分鐘 · 營收沖銷郵件討論串 → 收件匣交叉追蹤**

1. 在 Outlook 中開啟 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** 郵件討論串。
2. 確認完整主旨：**`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`**。
3. 點擊 **Summary by Copilot**。將編號摘要與五封實際郵件比較，並點擊引用，而不是逐字複製。

**主要提示語**

```text
扮演授信分析師。為 18 Dec 2026 Pre-Close Credit Committee 摘要 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 郵件討論串。依編號引用郵件，並保留精確金額、比率、日期及負責人。區分已確認事實與未解決的佐證。不要將 ER-01 的期限衝突或文件要求視為已完成的結果。
```

**追問 — Outlook 中的 Copilot Chat**

使用 **Copilot Chat in Outlook**，並明確要求它交叉分析四條 Outlook 討論串，而不是只看一個信箱檢視。

```text
跨越所有近期的 Meridian Retail Pre-Close Review 郵件，涵蓋營收沖銷、供應商例外、抵押品與 ERP 存取，以及 18 Dec 2026 Credit Committee，為委員會建立 Top 5 Pre-Close Exposure 表格。納入 PCJ-2612-01 至 PCJ-2612-05C、精確 SGD 金額、三項調整後的債務保障比率、ER-01 的郵件與清單期限衝突，以及缺失負責人的備註。使用狀態標籤：Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。引用每項來源。
```

**狀態／安全性**

- 將摘要視為起點；點擊並驗證每個編號來源。
- 在 Lee Gu 記錄控制期限前，ER-01 仍為衝突或未解決。
- 不要推論任何債務保障比率改善或授信容量已可使用。

<details>
<summary><strong>檢查範例 — 階段 1 Ground Truth</strong></summary>

- **討論串主旨：** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`。
- **跨討論串母體：** 18 則訊息 — 五則關於營收截止、五則關於供應商／付款例外、四則關於抵押品與 ERP 存取，以及四則關於委員會對齊。
- **四條原始郵件主旨：**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **Top 5 關帳前曝險：** **SGD 2,074,750**：
  - `PCJ-2612-01` — **SGD 1,250,000** — 營收截止沖銷。
  - `PCJ-2612-02` — **SGD 450,000** — `V0006 OldTech Supplies` 休眠供應商。
  - `PCJ-2612-03A` / `PCJ-2612-03B` — **SGD 200,000** — `V0007 Harbour Legal` 重複法律費用。
  - `PCJ-2612-04` — **SGD 99,900** — `V0005 Meridian Executive Logistics` 關係人／自行核准日記帳。
  - `PCJ-2612-05A` / `PCJ-2612-05B` / `PCJ-2612-05C` — **SGD 74,850** — `V0001 Pacific Freight Solutions` 拆分付款測試。
- **調整後債務保障比率情境：** ICR **3.2x → 2.4x**（相對於 **2.75x**）；Current Ratio **1.31x → 1.19x**（相對於 **1.25x**）；DSO **58 → 63 days**（相對於 **60 days**）。
- **ER-01 日期衝突：**稽核郵件要求在 **17 Dec 2026, 17:00 SGT** 前提供佐證；SharePoint `Evidence Request Tracker` 記錄的期限為 **18 Dec 2026, 12:00 SGT**。保留兩個時間戳記，不要覆寫其中任何一個。
- **授信額度邊界：**完整的 SGD 25.0M 續約尚未放行；準備採取的 60 天過橋融資選項為 SGD 18.0M，並保留 SGD 7.0M。

</details>

## 階段 2 — Outlook 草稿與 Copilot 教練

**10 分鐘 · 18 Dec Credit Committee Alignment 郵件討論串**

### A. 使用 SharePoint 簡報搭配 Copilot 草稿

1. 開啟 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 郵件討論串。
2. 確認完整主旨：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`**。
3. 選取 **Draft with Copilot**，並在提示語中使用 `/` 參照 **`/Meridian_PreClose_Executive_Briefing.docx`**。

```text
使用 /Meridian_PreClose_Executive_Briefing.docx 為此授信委員會討論串草擬一份專業回覆。說明依目前事實不支持完整續約 SGD 25.0M，且僅建議委員會考慮有條件的 60-day SGD 18.0M bridge，保留 SGD 7.0M，並將剩餘佐證閘門列為未解決。引用簡報、債務保障比率限制及 ER-01 至 ER-06。不要承諾核准或完整額度。
```

**追問**

```text
使草稿簡潔且適合委員會使用。明確加入一句，說明 SGD 18.0M bridge cap 與 SGD 17.8M 調整後合格借款基礎之間相差 SGD 0.2M。結尾請佐證負責人在 18 Dec 2026 委員會前確認其 ER 狀態。
```

### B. Copilot 教練

先清空 **To/Cc**，刻意將以下粗略草稿貼到乾淨的 **Outlook 郵件回覆草稿**並反白選取文字：

```text
財務團隊至今沒有證明任何事情，也一直浪費時間。Meridian 的藉口無法接受。我們現在需要推動完整的 25.0M，不要躲在未完成的佐證後面。若委員會不通過，就是在阻礙這段客戶關係。
```

從浮動 Copilot 選單點 **Get coaching**（或工具列 Copilot 圖示 → **Coaching by Copilot**）檢視 Tone、Reader Sentiment 與 Clarity 建議，再詢問 Copilot：

```text
針對 Tone、Reader Sentiment 與 Clarity 教練此草稿。找出指責性措辭，並建議保持委員會事實、語氣中性且專業的重寫，絕不要承諾核准。不要寄送或變更來源郵件。
```

**狀態／安全性**

- **儲存草稿 — 不要寄送。**
- 每次草稿或教練操作前，若已填入請清空 **To/Cc**，避免誤寄至真實租用戶帳戶。
- 重寫必須說明過橋融資是有條件的，以及 SGD 7.0M 保持保留。
- 不得將未解決的佐證轉換成就緒聲明。

<details>
<summary><strong>檢查範例 — 階段 2 Ground Truth</strong></summary>

- SharePoint 參照必須解析為 `/Meridian_PreClose_Executive_Briefing.docx`。
- **委員會基準立場：**完整的 SGD 25.0M 續約尚未放行；僅作為參考授信架構。
- **準備採取的過橋立場：**有條件的 **60 天 SGD 18.0M**，待 ER-01 至 ER-06 結案後保留 **SGD 7.0M**。
- **抵押品注意事項：**調整後合格借款基礎為 **SGD 17.8M**，因此 bridge cap 比調整後基礎高出 **SGD 0.2M**，需要明確的應變處理。
- **教練結果：**減少責備與急迫措辭；保留來源導向的不確定性；要求佐證、負責人與決策，而不是無條件的授信額度要求。
- `Draft with Copilot` 與 `Coaching by Copilot` 都只會產生**草稿**，不會寄出郵件。

</details>

## 階段 3 — Outlook 行事曆與 Schedule with Copilot

**10 分鐘 · 3A 及選定的 3B–3D 行事曆工作流程重點**

預設 10 分鐘交付方式為 **3A 加 1–2 個選定的 3B–3D 重點**。僅在完整序列已演練且穩定時，才執行完整的 3A–3D。
若選擇 3D，請先完成 3C，或預先建立並驗證簡報者自己主要行事曆上的 0-attendee 個人 Focus Time 區塊。Calendar Instructions 可以獨立執行。

### 3A。Email → Meeting Draft（`Schedule with Copilot`）

3A 從 **18 Dec Credit Committee Alignment** 郵件討論串啟動，以帶入主旨、參與者及附件脈絡。3B 直接從 Outlook Calendar 啟動。

1. 開啟 **New Outlook 或 Outlook on the web**。
2. 開啟 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 郵件討論串。
3. 使用 **Schedule with Copilot**。先點擊開啟會議視窗，再將議程提示語貼到該視窗內的 Copilot 議程輔助欄位。

**主要提示語**

```text
從此授信委員會討論串草擬一場 30-minute pre-close alignment meeting，參與者為 credit chair、credit lead、financial controller、credit analyst 與 relationship lead。建立涵蓋 covenant reconciliation、five exception groups、ER-01 through ER-06、ERP and collateral gates，以及 conditional SGD 18.0M bridge versus held SGD 7.0M 的議程。不要核准會議，也不要承諾委員會已放行。
```

**追問**

```text
僅使用委員會討論串與 SharePoint Evidence Request Tracker 決定參與者、期限及負責人。標示 ER-01 期限衝突，將 ER-04 與 ER-05 註記為 Unassigned，並納入 ER-06 shared-profile control gate。將委員會紀錄與授信額度核准分開處理。
```

人工驗證主旨、參與者、時間及 ER-01–06 佐證閘門：

- ER-01：追蹤清單為 18 Dec 2026, 12:00 SGT；郵件衝突時間為 17 Dec 2026, 17:00 SGT。
- ER-02：17 Dec 2026, 15:00 SGT — Partial。
- ER-03：17 Dec 2026, 17:00 SGT — Open。
- ER-04：18 Dec 2026, 09:00 SGT — Blocked，Unassigned。
- ER-05：TBD — Open，Unassigned。
- ER-06：17 Dec 2026, 12:00 SGT — Partial。

**儲存草稿 — 不要寄送。** 不要將會議邀請寄給共用示範帳戶，也不要預留不存在的決策會議室。
在 3A 中使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。

### 3B。Calendar Event Form（`Auto draft an agenda` + `/` Context IQ 與 Tone/Length）

不需要建立種子行事曆事件。使用既有的 SharePoint 資產 `/Meridian_PreClose_Executive_Briefing.docx`。

1. 在 New Outlook 或 Outlook on the web 中開啟 **Calendar → New event**。
2. 先輸入會議標題及示範參與者；這是讓 **Auto draft an agenda** 顯示的必要步驟。
3. 在事件描述中使用 **Alt+I** 或 Copilot 圖示開啟 Copilot。
4. 選取 **Auto draft an agenda**、輸入 `/`，並選擇 `/Meridian_PreClose_Executive_Briefing.docx`。
5. 調整議程，示範 **Adjust the tone or length**：**Make it shorter**、**Make it longer** 或 **Change Tone**。
6. 使用 `< Previous` 與 `Next >` 檢視結果，然後選取 **Keep it**，將選定的議程版本插入事件描述；若不需要則選取 **Discard**。
7. 要保留會議草稿，使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。

任何多位參與者的邀請都保持 preview/draft 狀態；絕不寄送給共用示範帳戶。

### 3C。Copilot Chat in Calendar（`Chat-Assisted Scheduling` 與 Focus Time）

在 Outlook 行事曆中開啟 **Copilot Chat**。

1. 在簡報者自己的主要行事曆上封鎖個人 **45 分鐘 Focus Time** 事件，以複核 Meridian ER-01–06。此區塊有 **0 attendees**，且不寄送邀請。
2. 請 Copilot 檢查 free/busy，並建議 Lee Gu 與 Lidia Holloway 的 30 分鐘時段，以調和 ER-01 期限衝突。只預覽建議時段；絕不寄送。

只在簡報者自己的主要行事曆使用 0-attendee 區塊；不要加入共用帳戶參與者。

### 3D。Calendar Automation（`Automatically Reschedule` 與 `Calendar Instructions`）

**Automatically Reschedule Events**

此重點需先完成 3C，或預先建立並驗證簡報者自己主要行事曆上的 0-attendee 個人 Focus Time 區塊。Calendar Instructions 可以獨立執行。

1. 在主要行事曆中開啟 3C 儲存的個人 0-attendee Focus Time 區塊，或開啟一個已預先建立並驗證、位於簡報者自己主要行事曆上的 0-attendee 個人 Focus Time 區塊。確認事件時長 ≤ 5 小時。
2. 開啟 **If conflicts arise, let Copilot reschedule this event**。
3. 設定可接受的日期／時間，同時保留一個開放的 fallback slot，並先完成儲存。
4. 建立一個衝突的 **Busy** 個人事件，例如 `Urgent 18 Dec Pre-Close Prep`，安排在相同時間。
5. 觀察 Copilot 自動移動 Focus Time 區塊，並在 **Outlook Notifications pane** 查看移動紀錄。

官方範圍僅限個人或 1:1 事件，僅處理 Busy/OOF 衝突，而非 Tentative。課後可視情況刪除個人測試區塊。

**Calendar Instructions**

1. 在 Copilot Chat 中輸入一個自然語言規則，例如「free 時自動接受 Patti Fernandez 的 Credit Committee 邀請」，或「處理主旨為 `Weekly Status` 的後續會議」。
2. 停在 Copilot confirmation card — **絕不按 Approve**。
3. 在 **Settings → Copilot → Calendar instructions** 中唯讀檢視。

日後刪除規則不會撤銷已觸發的動作。授課前確認租用戶已推出此功能。

<details>
<summary><strong>檢查範例 — 階段 3 Ground Truth</strong></summary>

- **來源討論串：**主旨為 `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`。
- **3A 會議長度：**30 分鐘。
- **主要參與者：**Patti Fernandez（Credit Chair）、Lee Gu（Credit Lead）、Lidia Holloway（Financial Controller）、Pradeep Gupta（Credit Analyst）及 Megan Bowen（Relationship Lead）。簡報者仍為 Engagement Coordinator。
- **議程：**債務保障比率重新計算；前 5 大例外；ER 負責人與期限調和；ERP／共用設定檔閘門；抵押品折讓與借款基礎；過橋融資條件及保留分額。
- **無寄送結果：**一份參與者與佐證閘門均已人工確認的會議草稿。
- **3B 結果：**僅儲存或捨棄的行事曆議程，來源為 `/Meridian_PreClose_Executive_Briefing.docx`；不寄送會議邀請。
- **3C 結果：**個人 45 分鐘 0-attendee Focus Time 區塊，以及 Lee Gu 與 Lidia Holloway 的僅預覽時段建議。
- **3D 結果：**選用的個人區塊重新排程及僅到 confirmation card 的 Calendar Instruction，未按核准。
- **不核准主張：**委員會只考慮有條件的 60-day SGD 18.0M bridge，不核准 SGD 25.0M 續約。

</details>
## 階段 4 — Teams 頻道 Catch-Up 與引用稽核

**10 分鐘 · 僅選定的 Teams 討論**

開啟每個頻道並選取特定的多回覆討論。不要要求 Copilot 一鍵摘要整個 Team 或 Workspace。

> [!NOTE]
> Teams 會將時間戳換算為本機時區；貼文未滿約一週時可能只顯示星期與時間（例如 `Saturday 11:00 AM`），將游標停留在時間戳可查看完整日期。貼文內文中的日期（例如 `11 Dec 2026 at 23:48`）是分錄過帳日；請依作者、開頭及貼文位置（第 4 篇／最新）定位每個討論串。

### A. `Audit-and-Exceptions`

開啟第 4 篇（最新）於 `Audit-and-Exceptions`，由 **Lee Gu（Credit Lead）** 發佈，開頭為 `"Lidia Holloway and Grady Archie — please reconcile all five exception groups..."`，發佈於 `12 Dec 2026, 11:00 SGT`，並檢視回覆：

- `Lidia Holloway`（Financial Controller）— 11:45 SGT。
- `Adele Vance`（Operations Risk Lead）— 12:25 SGT。
- `Grady Archie`（Data Analytics Lead）— 13:05 SGT。

```text
為我摘要由 Lee Gu 發起的 Audit-and-Exceptions 調和討論中的五個例外群組。找出五個例外群組、精確總額 SGD 2,074,750、負責人、狀態及截止日期。點擊每項引用，並將 ER-04 與 ER-05 註記為 Unassigned。不要因草稿或口頭主張推論已結案。
```

### B. `Collateral-and-IT-Controls`

開啟第 4 篇（最新）於 `Collateral-and-IT-Controls`，由 **Diego Siciliani（IT Controls Lead）** 發佈，開頭為 `"Joni Sherman and Patti Fernandez — we need to close the FIN_POST_SG02 chronology..."`，發佈於 `13 Dec 2026, 09:30 SGT`；抵押品計算位於第 3 篇，由 `Alex Wilber` 發佈。檢視回覆：

- `Joni Sherman`（Security Audit Lead）— 10:15 SGT。
- `Patti Fernandez`（Credit Chair）— 10:55 SGT。

```text
為我摘要由 Diego Siciliani 發起的 Collateral-and-IT-Controls FIN_POST_SG02 ERP 存取年表討論。追蹤 FIN_POST_SG02 在 4 Dec、7 Dec 與 11 Dec 的活動；將它連結至 PCJ-2612-03A/B、PCJ-2612-04 與 PCJ-2612-01；並將控制閘門與財務曝險分開處理。引用 11 Dec 23:48 的沖銷與 ER-06 Partial 狀態。除非已確認具名操作員與補救邊界，否則不要將存取日誌視為完整。
```

**追問 — 引用稽核**

```text
僅列出：
1. 選定討論串及連結來源直接支援的已確認事實；
2. 尚不完整的佐證缺口：V0006 OldTech Supplies（PCJ-2612-02，SGD 450,000，ER-02 Partial）僅有重新啟用申請與口頭保證，缺少完整 GRN 與採購鏈佐證，因此不得據口頭保證調降曝險；V0007 Harbour Legal（PCJ-2612-03A/B，SGD 200,000，ER-05 Open & Unassigned，Due TBD）僅有重複摘要描述，缺少兩張正式發票識別碼、服務期間對應、委任範圍與核准紀錄，因此不得逕行結案；V0001 Pacific Freight（PCJ-2612-05A-C，SGD 74,850）需查核 PO／驗收佐證及是否規避 SGD 25,000 雙簽門檻，但不得僅以資料推論主觀動機；
3. 已確認的共用帳戶事實，以及 FIN_POST_SG02 尚未解決的具名操作員歸屬；
4. 缺少負責人的項目，尤其 ER-04 與 ER-05。
使用 Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。引用每一列。
```

**狀態／安全性**

- 已確認事實必須有精確貼文／回覆或附加來源的已點擊引用。
- 將控制閘門與曝險金額分開處理。
- 不要將口頭說明轉換成核准、完成或無不當動機的結論。

<details>
<summary><strong>檢查範例 — 階段 4 Ground Truth</strong></summary>

**提供的討論中已確認項目**

- 2026 年 12 月 12 日發佈於 `Audit-and-Exceptions` 的調和討論，將 `PCJ-2612-01` 至 `PCJ-2612-05C` 精確調和為 **SGD 2,074,750**。
- `PCJ-2612-01` 於 2026 年 12 月 11 日 23:48 過帳，金額為 **SGD 1,250,000**。
- `PCJ-2612-02` 是 `V0006 OldTech Supplies` 的 SGD 450,000 休眠供應商項目；ER-02 為 **Partial**。
- `PCJ-2612-03A/B` 是 `V0007 Harbour Legal` 的 SGD 200,000 配對；ER-05 為 **Open、Unassigned、due TBD**。
- `PCJ-2612-04` 是 `V0005 Meridian Executive Logistics` 的 SGD 99,900 關係人／自行核准項目；ER-03 為 **Open**。
- `PCJ-2612-05A-C` 是 `V0001 Pacific Freight Solutions` 的三筆 SGD 24,950 付款，合計 **SGD 74,850**。
- 2026 年 12 月 13 日由 Diego Siciliani 發佈於 `Collateral-and-IT-Controls` 的 `FIN_POST_SG02` ERP 存取年表，確認 `FIN_POST_SG02` 在 12 月 4、7 與 11 日夜間批次使用。ER-06 為 **Partial**，要求提供六週撤銷紀錄與共用設定檔日誌，但尚未確認具名操作人員歸屬與補救邊界。

**需要分類，而非自動確認**

- **V0006 OldTech Supplies（`PCJ-2612-02`，SGD 450,000）：**ER-02 為 **Partial**。紀錄僅有重新啟用申請與口頭保證，仍缺完整驗收單（GRN）及採購鏈佐證，不得據口頭保證調降曝險。
- **V0007 Harbour Legal（`PCJ-2612-03A/B`，SGD 200,000）：**ER-05 為 **Open & Unassigned，Due TBD**。重複摘要描述不足以結案；缺少兩張正式發票識別碼、服務期間對應、委任範圍與核准紀錄，不得逕行結案。
- **V0001 Pacific Freight（`PCJ-2612-05A-C`，SGD 74,850）：**不得僅以單筆說明視為獨立佐證；須查核 PO／驗收及是否規避 SGD 25,000 雙簽門檻。資料本身不能直接推論主觀動機。
- **`FIN_POST_SG02`（ER-06 Partial）：**已確認於 12 月 4、7、11 日夜間批次使用，但具名操作人員歸屬與補救邊界尚未確認。

**缺少負責人**

- ER-04 為 **Blocked**，Unassigned，期限為 18 Dec 2026, 09:00 SGT。
- ER-05 為 **Open**，Unassigned，期限為 TBD。

</details>

## 階段 5 — Teams Compose 重寫與升級貼文

**8 分鐘 · `General` 頻道**

將這組刻意零散的備註貼入 Teams Compose 框：

```text
Meridian 18 Dec；完整續約 SGD 25.0M 可能可行，但比率不佳：2.4 vs 2.75，current 1.19 vs 1.25，DSO 63 vs 60。PCJ 清單：SGD 1,250,000 cutoff；SGD 450,000 OldTech；2 筆各 SGD 100,000 Harbour Legal；SGD 99,900 related party；3 筆各 SGD 24,950。合計 SGD 2,074,750。

ER-01 deadline 衝突：email 17 Dec 17:00 vs list 18 Dec noon。ER-02 Partial，OldTech GRN 缺失。ER-03 Open；ER-04 SGD 6.4M collateral blocked，無負責人；ER-05 Harbour Legal Open，無負責人；ER-06 access Partial。

存貨 SGD 28.9M，減去 SGD 2.3M unsigned in transit 與 SGD 4.1M slow moving，eligible gross 為 SGD 22.5M，70% 為 SGD 15.75M，加上 SGD 2.05M receivables cushion 得出 SGD 17.8M。Bridge SGD 18.0M 比 base 高 SGD 0.2M，hold SGD 7.0M。沒有 readiness promise。`FIN_POST_SG02` 在 4、7、11 Dec 使用，6-week revocation gap。
```

1. 不要選擇目標收件人或新增最終升級收件人。
2. 使用 **Copilot Rewrite**。
3. 選擇 **Adjust → Concise**，然後檢視 **Adjust → Professional**。
4. 要求高層次摘要包含每個狀態標籤、負責人及下一步行動。

**追問**

```text
僅在 Teams compose box 內重寫此內容。保留所有精確金額、18 Dec 委員會時間及 ER-01 至 ER-06 狀態。使用 Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。將 ER-04 與 ER-05 命名為 Unassigned。對每個未解決項目結尾列出負責人及下一步行動。不要加入核准措辭，也不要稱過橋融資已就緒。
```

**狀態／安全性**

- **僅重寫 — 不要發佈或寄送。**
- 保持原始備註不變，以供下一場課程重複演練。
- 貼文不得聲稱 60-day bridge 已核准，或完整續約已就緒。

<details>
<summary><strong>檢查範例 — 階段 5 Ground Truth</strong></summary>

簡潔專業的重寫應包含：

| 項目 | 必要狀態 |
| --- | --- |
| 債務保障比率 | `⇄ Conflicting` / `✓ Confirmed` 輸入：ICR 2.4x vs 2.75x、Current Ratio 1.19x vs 1.25x、DSO 63 vs 60。 |
| 前 5 大 | `✓ Confirmed` 總計 **SGD 2,074,750**；保留精確的 PCJ-2612 識別碼與金額。 |
| ER-01 | `⇄ Conflicting`；Lidia Holloway；郵件 17 Dec 2026, 17:00 SGT vs 追蹤清單 18 Dec 2026, 12:00 SGT。 |
| ER-02 | `… Unresolved` / `Partial`；Isaiah Langer；17 Dec 2026, 15:00 SGT；GRN 與重新啟用佐證不完整。 |
| ER-03 | `… Unresolved` / `Open`；Lidia Holloway；17 Dec 2026, 17:00 SGT。 |
| ER-04 | `… Unresolved` / `Blocked`；Unassigned；18 Dec 2026, 09:00 SGT；SGD 6.4M combined exposure。 |
| ER-05 | `… Unresolved` / `Open`；Unassigned；due TBD。 |
| ER-06 | `… Unresolved` / `Partial`；Diego Siciliani；17 Dec 2026, 12:00 SGT。 |
| 授信額度 | `✓ Confirmed` 基準：完整 SGD 25.0M 未放行；建議有條件的 SGD 18.0M 60-day bridge；保留 SGD 7.0M。 |

</details>

## 選修延伸 A — 三階段 Teams Meeting Copilot、Facilitator 與 Intelligent Recap（15–20 分鐘）

### 前置條件與平台規則

- 建立一場**獨立的排定 Teams meeting**；不要寄送或改用階段 3 未寄出的 Outlook 草稿。維持階段 3 草稿為已儲存且未變更。
- 僅使用核准的內部 Presenter／Partner／demo test 帳戶。排定會議時，使用與預先處理 Recap及產生的 Word 會議紀錄相同的租用戶。
- Facilitator 與 Live Transcription 必須選取與會議實際口說完全相符的**口說語言**；選取語言不符會阻止 AI notes 產生。路線 1 即時示範時，請選取 Presenter／Partner 實際口說的語言；英文腳本請選取 **English**，朗讀繁體中文路線 1 對話時請選取 **繁體中文（實際口說語言）**。路線 2 只在使用英文腳本或組合的英文 `optional-a-audio` 軌道（`recap-5m30s`／`live-90s`）時選取 **English**；零工具單人朗讀備援若朗讀繁體中文路線 1 對話，則選取 **繁體中文（實際口說語言）**，讓 Facilitator 產生即時 Notes。確認已啟用 Teams transcription／recording、Facilitator、Loop experiences 與 Microsoft 365 Copilot；僅在示範 `[Public Preview]` 項目時啟用 Teams Public Preview。
- Recording／Live Transcription、共用 Loop Notes、meeting Q&A、timers、缺席參與者提及及 Word generation 為 `[GA]`。Planner task sync 與 PowerPoint generation 為 `[Public Preview]`。描述租用戶相依項目前，請先驗證 tenant policy。
- Facilitator僅適用於排定的會議，不適用於 1:1／群組聊天通話、頻道會議、外部會議或 `Meet now`。
- Facilitator每場會議僅支援一種 spoken language。議程自動擷取需要至少一位非 organizer參與者，以及未加密的 invite／Notes sensitivity label。Solo mode在 meeting chat中種子議程。
- Graph 會議 recording／transcript 資源是唯讀的 callRecording／callTranscript資料，不是上傳或 CDX-seeding介面。
- Live AI notes不會自動由 Purview eDiscovery 收集，也不繼承 copy／paste block或 watermark設定。

### 階段 1 — 會議前（3–5 分鐘）

**排定與準備**

1. 使用 **Teams Calendar → New → Teams meeting**，名稱設為 `Meridian 18 Dec Pre-Close Credit Alignment — Facilitator Demo`。
2. **路線 1 — Live rehearsal：**邀請核准的 Presenter 與 Partner 測試帳戶；可選擇邀請核准的缺席測試帳戶、分享 `Meridian_PreClose_Executive_Briefing.docx` 與 `Meridian_IT_Access_and_Collateral_Review_Notes.docx`，然後選取 **Send**。
   **路線 2 — Solo：**儲存僅限 organizer 的會議，不加外部或未核准收件者。
3. 開啟專用會議的 **Meeting Options → Copilot and other AI**：

   - 將 **Allow Copilot and Facilitator** 設為 **During and after the meeting**。
   - 將 **Facilitator** 設為 **On**。
   - 選取 **Apply**；即時路線選取 **Save/Send** 邀請，或選取 **Save** 儲存僅限 organizer 的活動。

**草擬 6 分鐘議程**

在 New Outlook 或 Outlook on the web 中輸入專用會議標題與核准參與者，在 meeting description 中開啟 Copilot，選取 **Auto draft an agenda**，並使用 Context IQ `/` 透過 **提示語 21**參照 `/Meridian_PreClose_Executive_Briefing.docx` 與 `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`。

或者直接將下列 4 主題、6 分鐘議程貼到 Teams Calendar 或協作式 Meeting Notes：

| 主題 | 時間 |
| --- | --- |
| 1. Covenant impact & ER-01 deadline conflict | 1.5 min |
| 2. Top 5 exceptions & ER-02 / ER-03 / ER-05 evidence gaps | 1.5 min |
| 3. ER-04 collateral haircuts & ER-06 `FIN_POST_SG02` control gate | 1.5 min |
| 4. Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions | 1.5 min |

至少一位非 organizer 加入且 invite／Notes 未帶加密的 sensitivity label 時，Facilitator會自動擷取議程一次。路線 2僅有 organizer，因此加入後請使用四個主題傳送 `@Facilitator, here's the agenda: ...`。

**準備**

- 開啟 **Prepare for this meeting** 並檢查簡報與建議提示語。
- 開啟 Teams **Meet** app，複核會前閱讀、RSVP 與 meeting chat。
- 在 `Prepare for this meeting` 或 M365 Copilot Chat 中執行**提示語 20**，並以兩份 Meridian DOCX 會前閱讀檔案為來源。meeting-chat Copilot 僅讀取會議聊天文字；在 meeting chat 中分享或附加 DOCX 不會讓 Meeting Copilot 或 Recap Copilot 讀取其內容。Meeting transcription 開始後，會納入會議前最多 24 小時的 meeting chat 訊息。

### 階段 2 — 會議中（8–10 分鐘）

| Surface | Facilitator — 共用 AI Teammate | Meeting Copilot — 私人窗格 |
| --- | --- | --- |
| 可見性 | 共用 Chat 與 Loop `Notes`；內部檢視者可讀取回覆與即時 Notes；僅授權使用者可起始／提示 | 僅你可見；在 Teams desktop app 中透過 **Open private Copilot in new window** 彈出；私人缺口／矛盾檢查 |
| 優勢 | 即時議程、共用 Q&A、即時共同編寫 Notes、tasks 與產生的文件 | 桌面版 Teams 可彈出；路線 2A 在 Teams web／Edge 會議視窗中使用右側的**內嵌 Copilot 窗格**；晚加入 catch-up（>5 min）；Open in Word（>1,300 chars）或 Excel（tables） |
| 邊界 | 共用佐證與公開動作；不是私人建議窗格 | 僅使用即時逐字稿與 meeting chat（transcription 開始後包含最多 24 小時會前聊天）；不直接存取共用 DOCX 或 SharePoint 檔案 |

**交付路線選擇器**

#### 路線 1 — 雙人／多人 Live Rehearsal（5.5–6 分鐘）

建議用於 Facilitator議程追蹤與真實發言者標記。Presenter 與 Partner使用下列可直接朗讀的 4 段對話；可再加入一個核准的邀請但缺席帳戶，以示範自動缺席者 `@mention`。
開始前，請在 Facilitator／Live Transcription 中選取 Presenter 與 Partner 實際口說的語言。英文腳本請選取 **English**；朗讀繁體中文對話時請選取 **繁體中文（實際口說語言）**；選取語言不符會阻止 AI notes 產生。

| 區塊 | 可直接朗讀的對話 |
| --- | --- |
| 1 — Covenants 與 ER-01（1.5 min） | **Presenter：**「Meridian Retail Group Pte. Ltd. 正在參加 18 Dec 2026 pre-close credit committee。Flash YTD revenue 為 SGD 144.6M，上升 19.4%；PBT 為 SGD 5.1M，下降 27.8%；inventory 為 SGD 28.9M，上升 41.2%；trade receivables 為 SGD 13.5M，上升 64.3%。ICR 從 3.2x 移至 2.4x，對應 2.75x soft trigger；current ratio 從 1.31x 移至 1.19x，對應 1.25x；DSO 從 58 移至 63 days，對應 60。」 **Partner：**「ER-01 在 Lidia Holloway 名下為 Open。Email 設定期限為 17 Dec 2026, 17:00 SGT；SharePoint tracker 設定期限為 18 Dec 2026, 12:00 SGT。Lee Gu 必須仲裁，我會保留兩個期限可見。」 |
| 2 — Top 5 與 ER-02/03/05（1.5 min） | **Presenter：**「精確的 Top 5 pre-close exposure 合計為 SGD 2,074,750：PCJ-2612-01 SGD 1,250,000；PCJ-2612-02 V0006 OldTech SGD 450,000；PCJ-2612-03A/B V0007 Harbour Legal SGD 200,000；PCJ-2612-04 SGD 99,900；以及 PCJ-2612-05A-C V0001 Pacific Freight SGD 74,850。」 **Partner：**「ER-02 在 Isaiah Langer 名下為 Partial，期限為 17 Dec 2026, 15:00 SGT；口頭保證未經驗證，且缺少 GRN／採購鏈。ER-03 在 Lidia Holloway 名下為 Open，期限為 17 Dec 2026, 17:00 SGT，需要董事會揭露及利率基準。ER-05 為 Open、Unassigned，due TBD：仍缺少 Harbour Legal 正式發票、服務期間對應、scope 與核准紀錄。」 |
| 3 — ER-04 與 ER-06（1.5 min） | **Presenter：**「ER-04 為 Blocked、Unassigned，期限為 18 Dec 2026, 09:00 SGT。其涵蓋 SGD 6.4M inventory haircuts，另需帳齡及已簽署的 MY／TH count sheets。」 **Partner：**「ER-06 在 Diego Siciliani 名下為 Partial，期限為 17 Dec 2026, 12:00 SGT。`FIN_POST_SG02` 已確認用於 4/7/11 Dec 夜間批次，但具名操作員歸屬及 remediation boundary仍未解決。」 |
| 4 — Facility boundary（1.5 min） | **Presenter：**「調整後合格借款基礎為 SGD 17.8M。建議中的 60-day bridge 為有條件的 SGD 18.0M，僅比基礎高 SGD 0.2M。待 ER-01 至 ER-06 結案及另行決策前，SGD 7.0M 維持 held。」 **Partner：**「完整的 SGD 25.0M revolving working-capital renewal 尚未 cleared 或 approved。Bridge 尚未 ready，held 的 SGD 7.0M 亦未釋出。」 |

節奏：Recording 與 Live Transcription 至少保持啟用 5.5–6 分鐘。每個 1.5 分鐘區塊以 Presenter／Partner 交換，搭配 15–20 秒 Facilitator 計時器／checkmark 暫停，以及 Partner簡要重述下一個 evidence gate。若使用可選的缺席帳戶，請在逐字稿中朗讀其核准的確切 Teams 顯示名稱 2–3 次，必要時再在聊天中重述；這可讓 Facilitator取得足夠的逐字稿文字，以建立自動缺席者 `@mention`。

啟動 Recording 與 Live Transcription；讓 Facilitator擷取議程、檢查每個主題，並共同編寫即時 Loop Notes。

#### 路線 2 — Solo Presenter Route

請依照 [`optional-a-audio README`](../../data-files/optional-a-audio/README.md)：

- 使用 `recap-5m30s.wav` 搭配 Edge 中的 `Start-TeamsAudioWindow.ps1`，將 camera 設為 OFF；或透過手機／第二裝置或可選擇的 VB-Cable 撥放 `recap-5m30s.mp3`。
- 將 Teams Noise suppression 設為 Low／Off，加入全新僅限 organizer 的排定會議，啟用 Recording 與 Live Transcription，並使用 `@Facilitator` 在聊天中種子化 4 主題議程。選取與實際口說完全相符的語言；使用英文腳本或組合的英文軌道 `recap-5m30s`／`live-90s` 時請選取 **English**；零工具單人朗讀備援若朗讀繁體中文路線 1 對話，請選取 **繁體中文（實際口說語言）**。
- 驗證 **Meeting opening cue** 與 **Meeting closing cue**依序出現在 Live Transcription 中。
- 實際錄製會議至少需五分鐘才能產生 Intelligent Recap AI summary（AI notes 與 follow-up tasks）；`recap-5m30s.wav` 包含 30 秒靜默 lead-in，方便在開場提示前於 Edge 啟動並開始 Recording／Live Transcription。`recap-5m30s` 透過單一麥克風合成，因此 Teams只顯示一位發言者；姓名與角色提示驅動 Notes，而口說對話無法重現多人多時間軸標記。路線 1 示範真實標記。
- `live-90s.mp3/.wav`僅作為快速 1 分鐘 `Meet now` 私人 Meeting Copilot 備援。`Meet now`不支援 Facilitator；`live-90s` 短於 Intelligent Recap AI summary 所需的 5 分鐘下限。這不代表 `Meet now`絕不能支援以逐字稿為基礎的 Intelligent Recap；此 90 秒示範內容本身不符合 AI summary 的時長要求。
- **零工具完整朗讀備援：**沒有 TTS 或 Edge 腳本時，請舉行僅限 organizer 的排定 Teams meeting，啟用 Facilitator、Recording 與 Live Transcription，並朗讀路線 1 腳本的全部 4 個區塊，持續 **5.5–6 分鐘**。在每段對話前說出 speaker 姓名與角色前綴；此備援朗讀繁體中文路線 1 腳本時請選取 **繁體中文（實際口說語言）**，只有朗讀英文腳本時才選取 **English**。此朗讀會議可支援完整的 5 分鐘 AI summary 體驗，不需要合成音訊。

**桌面 Facilitator 實作 walkthrough**

1. **啟用並驗證 `[GA]`：**開啟 Facilitator，在 in-meeting Facilitator language prompt 或 transcription settings中確認／選取與實際口說完全相符的語言（英文腳本或組合英文軌道 `recap-5m30s`／`live-90s` 請選取 **English**；零工具朗讀繁體中文路線 1 對話請選取 **繁體中文（實際口說語言）**），然後啟動 Recording 與 Live Transcription。確認 **Notes** 圖示已切換為 AI-generated notes 圖示；語言選取不符會阻止 AI notes 產生。
2. **議程偵測、階段計時器、主題 checkmarks 與提醒 `[GA]`：**確認 Facilitator偵測 4 個主題，並在 stage上顯示 1.5 分鐘區塊與主題 checkmarks。指出 midway、wrap-up 與 overrun reminders。執行 `@Facilitator, add a timer for 2 minutes`；依需求 pause／reset／stop，並示範獨立倒數。
3. **即時共同編寫 Loop Notes `[GA]`：**使用 **Notes** tab 示範 decisions、open questions、insights 與 follow-up tasks填入。編輯一則 Note；說明即時 `.loop` file 儲存在 initiator 的 OneDrive `Meetings` 資料夾。
4. **共用 `@Facilitator` Q&A `[GA]`：**執行**提示語 22**進行會議／共用檔案統整，執行**提示語 23**取得與 Meridian facts分離的 web-grounded benchmark。
5. **缺席參與者 `@mention` `[GA]`：**路線 1 多次提及核准的缺席帳戶；Facilitator可自動 `@mention`受邀者。路線 2僅說明此行為，無法建立真實缺席者標記。
6. **Planner task capture `[Public Preview]`：**在 Notes中示範 tasks，並使用 **Accept to sync** 同步至 Planner。執行**提示語 24a**，在 meeting Planner plan中建立、指派或查詢 tasks。
7. **文件／deck產生：**執行**提示語 24b-1**產生 Word document `[GA]`；文件產生可能需要數分鐘，並可能在 **Ask Facilitator**中要求澄清。僅在需要時使用**提示語 24b-2**產生可選 PowerPoint deck `[Public Preview]`。在階段 2觸發 Word產生，並在階段 3檢查或使用預先產生的同租用戶複本。
8. **Loop file deprecation：**說明透過 `@Facilitator`產生 Loop **file** 已於 2026 年 7 月 31 日停用。即時 Loop **Notes**仍為 `[GA]`且不受影響。
9. **私人 Meeting Copilot窗格 `[GA]`：**在 Teams desktop app 中開啟窗格並使用 **Open private Copilot in new window** 彈出，然後執行**提示語 25**。路線 2A 若透過 Teams web／Edge（例如 `Start-TeamsAudioWindow.ps1`）開啟會議，請改用會議視窗右側的**內嵌 Copilot 窗格**；該窗格沒有桌面彈出控制項。對比私人缺口檢查與共用 Facilitator答案，並將 Meeting Copilot 輸出與兩份 DOCX 會前閱讀及 SharePoint tracker 手動比對。晚加入 catch-up會在超過 5 分鐘後出現。超過 1,300 characters時使用 Open in Word，表格使用 Open in Excel。

**Facilitator 擴充能力與治理參考表（2026 年 12 月）**

| Surface / control | Reference behavior | Badge |
| --- | --- | --- |
| Teams Mobile（iOS／Android） | 擷取實體討論／行動項目並以發言者歸屬轉錄。設定 iOS **Mic Mode = Standard**。 | `[GA]` |
| Teams Rooms | 提供前方聊天、即時 Notes 與計時器。Teams Rooms Pro可增加一鍵實體 Notes、語音呼叫與房間 readiness checks。 | Chat／Notes／timers `[GA]`；in-person `[Public Preview]`，Rooms Pro |
| Verbal Phishing Protection | 在外部會議中監控並提示 social-engineering／分享限制。 | `[Public Preview]` |
| MCP tool／agent extensibility | 將 Facilitator連接至外部 apps／agents及跨應用程式動作。 | `[Expanding]` |
| Governance／platform limits | 僅限排定會議；單一 spoken language；加密 sensitivity labels會阻止自動議程；即時 Notes不會自動收集至 Purview eDiscovery，也不繼承 copy／paste block 或 watermark設定。 | Platform limit |

### 階段 3 — 會議後（4–5 分鐘）

**預先處理的 Recap 與 Word 會議紀錄就緒**

至少 5 分鐘轉錄會議的 Recap 與 `@Facilitator` Word document generation 通常需要數分鐘雲端處理。示範持續啟用 **Recording + Live Transcription**，以支援完整 Recap 體驗：video playback、Speakers timeline bars、Topics & Chapters，以及錄製／轉錄至少 10 分鐘的 Video recap。會議後 Intelligent Recap AI summary（AI notes 與 follow-up tasks）要求以受支援語言進行且轉錄長度至少 5 分鐘。進行 15–20 分鐘即時示範前，請預先錄製同租用戶會議，並保留一份已處理的 Recap 與預先產生的 Word 會議紀錄，以備階段 3 使用。不要因等待雲端處理而阻塞計時示範。

1. **Recap 與 Meeting Recaps `[GA]`：**在 meeting chat／calendar 開啟 **Recap**，或固定 Teams sidebar中的 **Meeting Recaps**（近 30 天）。複核 **Speakers**、**Topics & Chapters**，以及針對 `@` mentions、join／leave 與螢幕分享的個人化時間軸標記。
   - 路線 1：真實多人錄製會呈現不同的發言者列與個人化標記。
   - 路線 2：單麥克風合成播放只會顯示一位發言者；請使用口說姓名／角色說明 Notes 與 tasks。
   - 個人化姓名提及（`@`）標記要求逐字稿中的口說姓名與參與者的 Teams display name 相符，且已啟用錄製或轉錄。**Speakers** bar 區分實際不同的 Teams participants，而不是從單一合成聲音推斷角色標籤。

2. **AI summary、Live Notes 與 Custom summary `[GA]`：**將會議後 AI summary（至少 5 分鐘轉錄）與 Facilitator 即時共同編寫的 Loop Notes 進行比較。在 `Recap` → `Custom summary` → `Create template` 中，使用**提示語 26**建立 `FSI Credit Committee Minutes`，包含 Decision Boundary、Covenant Impact、Top 5 Exceptions、ER-01–06 Owner Matrix 與 Held Tranche Conditions，然後選取 **Preview** → **Save and Apply**。

3. **Recap Copilot、佐證調和與匯出 `[GA]`：**在 Recap／Meeting Chat Copilot中執行**提示語 27**。它可讀取錄製會議的逐字稿及 meeting chat（包含 transcription 後最多 24 小時的會前聊天），但不會直接讀取共用的 Meridian DOCX 會前閱讀或 SharePoint evidence。請針對兩份 Meridian DOCX 會前閱讀與 SharePoint `Evidence Request Tracker`，手動交叉檢查 owners、statuses 與 dates；超過 1,300 characters時示範 **Open in Word**，表格示範 **Open in Excel**。

4. **正式會議紀錄、deck、Planner sync 與電子郵件：**檢查階段 2 的 Word 會議紀錄，或會議後透過 `@Facilitator`執行**提示語 28**，產生正式 Word Meeting Minutes `[GA]` 或 executive PowerPoint deck `[Public Preview]`。接受 Notes task sync 至 Planner `[Public Preview]`。在 `Recap` → `Share` → `Share to email` `[GA]` 中示範 Outlook recap email草稿，然後 **Save draft only — do not send**。


**Outlook 行事曆 Meeting Recap（保留階段 3 的 Outlook 規則）**

會議結束且 recap 產物準備就緒後：

1. 驗證 **Teams Intelligent Recap**。
2. 在 New Outlook 或 Outlook on the web 中，於 Outlook 行事曆開啟同一場過去會議。
3. 在 **Meeting Recap in Outlook Calendar** 查看會議摘要、逐字稿、錄影及共用檔案連結。
4. 若要示範錄影，請開始錄製（或啟用 automatic recording），並以簡報者身分驗證產生的錄影可開啟且可播放；否則不在示範中包含錄影。無論如何，都要確認共用檔案簡報者可存取。只針對這場 Teams 會議使用此驗證。正式排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。

**僅供參考的 Recap 變體**

- **Audio recap `[Public Preview]`：**針對最多 8 場排定會議的 Podcast-style summary，儲存在 OneDrive 60 天。
- **Video recap `[GA]`：**需要至少 10 分鐘錄製且已轉錄的會議。
- **未儲存逐字稿的 Intelligent recap：**僅供參考；使用 **Allow Copilot and Facilitator = Only during the meeting**，不儲存錄影／逐字稿。此設定與本示範的 **During and after the meeting**設定不同。
- **Meeting memory `[Preview / TAP]`：**僅供參考；提及前請先驗證租用戶存取權。

<details>
<summary><strong>檢查範例 — 選修 A Ground Truth</strong></summary>

**Meridian 與 facility**

- Meridian Retail Group Pte. Ltd.；Standalone Pre-Close Credit Facility Review，2026-12-08 至 2026-12-15；18 Dec 2026 Pre-Close Credit Committee。
- Revolving Working Capital Facility：完整 SGD 25.0M，尚未 cleared 或 approved。
- 調整後合格借款基礎 SGD 17.8M；有條件的 60-day bridge SGD 18.0M（比基礎高 SGD 0.2M）；保留 SGD 7.0M；bridge 尚未 approved／ready，held release 為另一項決策。

**Flash YTD 與 covenants**

- Revenue SGD 144.6M（+19.4%）、PBT SGD 5.1M（-27.8%）、Inventory SGD 28.9M（+41.2%）、Trade Receivables SGD 13.5M（+64.3%）。
- ICR `3.2x → 2.4x`，對 `2.75x` soft trigger。
- Current Ratio `1.31x → 1.19x`，對 `1.25x` minimum。
- DSO `58 → 63 days`，對 `60-day` maximum。

**Top 5 與 ER 總表**

- 精確 Top 5 exposure：SGD 2,074,750：
  - PCJ-2612-01：SGD 1,250,000
  - PCJ-2612-02 V0006 OldTech：SGD 450,000
  - PCJ-2612-03A/B V0007 Harbour Legal：SGD 200,000
  - PCJ-2612-04：SGD 99,900
  - PCJ-2612-05A-C V0001 Pacific Freight：SGD 74,850
- ER-01：Open — Lidia Holloway — email deadline 發生衝突：`17 Dec 2026, 17:00 SGT` 與 SharePoint tracker `18 Dec 2026, 12:00 SGT`；Lee Gu仲裁。
- ER-02：Partial — Isaiah Langer — `17 Dec 2026, 15:00 SGT`；口頭保證未驗證，缺少 GRN／採購鏈。
- ER-03：Open — Lidia Holloway — `17 Dec 2026, 17:00 SGT`；董事會揭露與利率基準。
- ER-04：Blocked — Unassigned — `18 Dec 2026, 09:00 SGT`；SGD 6.4M inventory haircuts，需要帳齡及已簽署的 MY／TH count sheets。
- ER-05：Open — Unassigned — due TBD；Harbour Legal正式發票、服務期間對應、scope 與核准紀錄。
- ER-06：Partial — Diego Siciliani — `17 Dec 2026, 12:00 SGT`；`FIN_POST_SG02`已確認用於 4/7/11 Dec夜間批次；具名操作員歸屬及 remediation boundary仍未解決。

請針對 SharePoint `Evidence Request Tracker`手動調和每項會議或 Copilot輸出。不要將有條件 bridge 或 unresolved gate轉為核准或 held-tranche release。

</details>

## 選修延伸 C — Outlook 行事曆會議準備（`Prepare for your meeting with Copilot`）

**前置條件**

- 使用一場**已排程、已完成前置檢查、簡報者可存取的即將到來 1:1 或內容豐富的示範會議**。
- 課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。
- 絕對不要寄送邀請給共用示範帳戶。未寄出的草稿不會觸發 Insights。
- 課前驗證 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。

**操作流程**

1. 在 New Outlook 或 Outlook on the web 中開啟已排程的會議事件。
2. 檢視頂端的 **Prepare for this meeting** Insights 卡片。
3. 檢閱 Overview、Tasks、Actions、Recap、Topics 及相關郵件／文件。
4. 點擊 **Show more** 展開卡片其餘內容，或選取 **suggested prompt（建議提示語）**，在聊天中繼續準備。

**Fallback**

當主動式 Insights 無法使用或未建立索引時，可直接在會議事件開啟 **Copilot Chat prep** 作為 **fallback**。只在此備援情境使用 Prompt #29。Chat fallback 不代表主動式 Calendar Insights 卡片可正常運作。