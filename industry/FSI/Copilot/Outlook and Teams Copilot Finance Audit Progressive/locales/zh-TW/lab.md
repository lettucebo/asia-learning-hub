**語言：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · **繁體中文** · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概覽](./README.md) · **實驗手冊** · [提示語包](./prompt-pack.md) · [講師指南](./instructor-guide.md) · [資料預覽](./data-preview.md)

# Outlook 與 Teams Copilot 漸進式財務、授信與稽核實驗

| 實驗資訊 | 內容 |
| --- | --- |
| 時長 | 主線 **60 分鐘** |
| 主要應用程式 | New Outlook 或 Outlook on the web；Microsoft Teams；同一 M365 租用戶中的 SharePoint |
| 對象 | 引導跨應用程式授信、財務與稽核示範的 MTT |
| 訓練授權 | 虛構示範資料；僅供訓練使用 |

> [!WARNING]
> 本實驗中的所有組織、人員、佐證要求及授信額度立場均為虛構。本演練示範以來源為依據的複核，而非任何實際授信、稽核或法律決策。

## 準備

**5 分鐘 · 工作區、Copilot 存取權與 7-part prompt formula**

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

**9 分鐘 · 18 Dec Credit Committee Alignment 郵件討論串**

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

### A. `Audit-and-Exceptions`

開啟 2026 年 12 月 12 日 11:00 SGT 發佈於 `Audit-and-Exceptions` 的調和討論，並檢視其回覆：

- Financial Controller，11:45 SGT。
- Operations Risk Lead，12:25 SGT。
- Data Analytics Lead，13:05 SGT。

```text
為我摘要此 2026 年 12 月 12 日的 Audit-and-Exceptions 討論。找出 five exception groups、精確總額 SGD 2,074,750、負責人、狀態及期限。點擊每項引用，並將 ER-04 與 ER-05 註記為 Unassigned。不要因草稿或口頭主張推論已結案。
```

### B. `Collateral-and-IT-Controls`

開啟 2026 年 12 月 13 日 09:30 SGT 發佈於 `Collateral-and-IT-Controls` 的抵押品與 ERP 年表討論，並檢視其回覆：

- Security Audit Lead，10:15 SGT。
- Credit Chair，10:55 SGT。

```text
為我摘要此 2026 年 12 月 13 日的 Collateral-and-IT-Controls 討論。追蹤 FIN_POST_SG02 在 4 Dec、7 Dec 與 11 Dec 的活動；將它連結至 PCJ-2612-03A/B、PCJ-2612-04 與 PCJ-2612-01；並將 control gate 與財務曝險分開處理。引用 11 Dec 23:48 reversal 與 ER-06 Partial 狀態。除非已確認具名操作員及 remediation boundary，否則不要將存取日誌視為完整。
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
- 2026 年 12 月 13 日發佈於 `Collateral-and-IT-Controls` 的抵押品與 ERP 年表，確認 `FIN_POST_SG02` 在 12 月 4、7 與 11 日夜間批次使用。ER-06 為 **Partial**，要求提供六週撤銷紀錄與共用設定檔日誌，但尚未確認具名操作人員歸屬與補救邊界。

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

**7 分鐘 · `General` 頻道**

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

## 階段 6 — 跨應用程式統整與最終複核

**11 分鐘 · Teams Copilot M365 跨應用程式聊天**

在 Teams 中開啟 **Copilot for M365**，並詢問一個跨應用程式統整提示語。提示語必須涵蓋：

- 四條 Outlook 討論串：營收沖銷複核、供應商／付款例外、抵押品與 ERP 存取，以及 18 Dec 委員會對齊。
- 三個 Teams 頻道：`General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`。
- SharePoint：`Meridian_PreClose_Executive_Briefing.docx`、`Meridian_IT_Access_and_Collateral_Review_Notes.docx`、`Meridian_Covenant_Impact_Analysis.xlsx`、`Meridian_Exception_Exposure_Schedule.xlsx`、`Meridian_Collateral_Borrowing_Base.xlsx`、`Evidence Request Tracker` 與 `Credit Committee Decision Log`。

**主要提示語**

```text
扮演授信委員會秘書。跨越四條 Outlook 討論串、三個 Teams 頻道，以及所列的 SharePoint 簡報、工作簿與清單，找出每項跨頻道矛盾及每個未解決項目。製作一頁式 18 Dec Credit Committee Pre-Read & Action Matrix。每一列顯示 Status Label、精確來源引用、曝險或比率、負責人、期限、下一步行動及委員會影響。將完整 SGD 25.0M renewal 與 conditional SGD 18.0M 60-day bridge 分開處理。不要將過橋融資呈現為已核准或已就緒。
```

**追問**

```text
依委員會決策相依性排列此頁：covenant、five exception groups、ER-01–06、ERP control gate、collateral capacity 與 held tranche。精確調和 PCJ 與 ER 總額。建立最終欄位為 “Release / Hold / Escalate”，並納入 17 Dec 2026, 17:00 SGT 與 18 Dec 2026, 12:00 SGT 的 ER-01 衝突。將每項引用連結回精確的郵件、Teams post/reply 或 SharePoint item。
```

**狀態／安全性**

- 此結果是預讀資料與行動矩陣，不是授信額度核准。
- `⇄ Conflicting` 必須納入兩個衝突的時間戳記或立場。
- `… Unresolved` 必須包含負責人與期限；「TBD」不是負責人。
- 最終輸出應依照下列答案鍵複核。

<details>
<summary><strong>檢查範例 — 階段 6 Ground Truth</strong></summary>

**委員會摘要**

- **條件：**依 18 December 的事實，完整 SGD 25.0M 續約不予放行。
- **首選的受控立場：**考慮 **60 天的 SGD 18.0M bridge**，待 ER-01 至 ER-06 結案後保留 **SGD 7.0M**。
- **抵押品：**調整後合格借款基礎為 **SGD 17.8M**；bridge cap 比此金額高出 SGD 0.2M。
- **前 5 大：**合計 **SGD 2,074,750**；不要淨額化、取整或用個別分組替代合計。

| 委員會相依項目 | 狀態 | Ground Truth | 下一步行動 |
| --- | --- | --- | --- |
| ICR | `⇄ Conflicting` / `✓ Confirmed` 指標 | 3.2x 基準 → 2.4x 調整後；2.75x 軟性觸發門檻 | Lidia Holloway + Pradeep Gupta 在鎖定前驗證 ER-01 並重新計算。 |
| Current Ratio | `⇄ Conflicting` / `✓ Confirmed` 指標 | 1.31x 基準 → 1.19x 調整後；1.25x 最低值 | Lidia Holloway 在委員會前調和營運資金。 |
| DSO | `⇄ Conflicting` / `✓ Confirmed` 指標 | 58 → 63 days；60-day 最大值 | Lidia Holloway 驗證應收帳款與逾期處理。 |
| PCJ-2612-01 | `… Unresolved` | SGD 1,250,000；2026 年 12 月 11 日 23:48；ER-01 Open |取得沖銷佐證並調和期限衝突。 |
| PCJ-2612-02 | `… Unresolved` | SGD 450,000；2026 年 12 月 9 日 19:40；ER-02 Partial | Isaiah Langer 完成重新啟用及 GRN 佐證。 |
| PCJ-2612-03A/B | `… Unresolved` | SGD 200,000；2026 年 12 月 4 日 23:01/23:03；ER-05 Open，Unassigned | 指派負責人並取得發票及範圍確認。 |
| PCJ-2612-04 | `… Unresolved` | SGD 99,900；2026 年 12 月 7 日 22:55；ER-03 Open | Lidia Holloway取得董事會揭露及利率基準。 |
| PCJ-2612-05A-C | `… Unresolved` | SGD 74,850；2026 年 12 月 10 日 21:10/21:12/21:14 | 控制負責人測試連結指示與雙重核准路徑。 |
| ER-04 | `… Unresolved` / `Blocked` | SGD 6.4M inventory haircuts；Unassigned；期限 18 Dec 2026, 09:00 SGT | 指派負責人並取得帳齡及已簽署的 MY/TH 點算表。 |
| ERP / ER-06 | `… Unresolved` / `Partial` | delayed revocation 與 `FIN_POST_SG02`；Diego Siciliani；期限 17 Dec 2026, 12:00 SGT |取得驗證、過帳及具名操作員佐證；保留控制閘門。 |

**ER 狀態摘要**

- ER-01：Open — Lidia Holloway — 追蹤清單記錄為 18 Dec 2026, 12:00 SGT；郵件衝突時間為 17 Dec 2026, 17:00 SGT。
- ER-02：Partial — Isaiah Langer — 17 Dec 2026, 15:00 SGT。
- ER-03：Open — Lidia Holloway — 17 Dec 2026, 17:00 SGT。
- ER-04：Blocked — Unassigned — 18 Dec 2026, 09:00 SGT。
- ER-05：Open — Unassigned — due TBD。
- ER-06：Partial — Diego Siciliani — 17 Dec 2026, 12:00 SGT。

**委員會輸出**

此頁應包含建議、有條件核准邊界，以及保留的 SGD 7.0M tranche 的獨立釋出決策。不得聲稱過橋融資已就緒，或完整授信額度已核准。

</details>

## 選修延伸 A — 即時 Teams Meeting Copilot 與 Intelligent Recap

使用一場**獨立的私人、已排程 Teams 示範會議**，並啟用 Live Transcription。課前預檢 organizer 與所有 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。不得使用階段 3 的未寄會議草稿、Teams 頻道會議或 ad-hoc call。

會議必須持續**至少 5 分鐘**，才符合 Teams AI summary/Recap 門檻。會議期間，執行 60 秒雙人腳本，使用即時 **Meeting Copilot** 找出決策、未完成閘門、負責人及下一步行動；不得在即時會議中驗證 Recap。只在會議結束後驗證 Recap。授課前確認租用戶允許 Teams meeting transcription 與 Meeting Copilot。

### 60 秒雙人腳本

| 秒數 | 簡報者 | 合作夥伴 |
| --- | --- | --- |
| 0–15 | 「請 Meeting Copilot 顯示本次會議中的決策及未完成佐證閘門。」 | 「不要接受其輸出；逐項與 ER 追蹤清單核對。」 |
| 15–30 | 「提示 ER-01 期限衝突及 ER-04 與 ER-05 的負責人。」 | 「指出 Unassigned／TBD 代表未解決，不代表已受控。」 |
| 30–45 | 「詢問抵押品結果及過橋融資／保留分額的區別。」 | 「重申精確邊界：SGD 18.0M 有條件，SGD 7.0M 保留。」 |
| 45–60 | 「請即時 Meeting Copilot 僅提供負責人及下一步行動欄位。」 | 「不要即時驗證 Recap；收尾時不提出核准主張，也不承諾完整續約。」 |

### Meeting Copilot／Recap 提示語

**1. 會議期間**

```text
List the decisions, open evidence gates, owners and due dates discussed so far. Separate confirmed facts from unverified speech and mark ER-04 and ER-05 as Unassigned. Cite meeting evidence and the SharePoint ER tracker.
```

**2. 會議期間追問**

```text
Summarise the committee boundary: SGD 25.0M is not cleared, the conditional bridge is SGD 18.0M for 60 days, and SGD 7.0M remains held. Confirm the SGD 0.2M gap to the SGD 17.8M adjusted borrowing base and list next actions.
```

**3. 會議後 — Intelligent Recap / Outlook 行事曆 Meeting Recap**

```text
Create an evidence-led recap with: decision, owner, due date, status, source citation and committee impact. Do not convert a conditional bridge or unresolved ER gate into an approval. Preserve the full renewal versus bridge distinction.
```

會議結束且 recap 產物準備就緒後：

1. 驗證 **Teams Intelligent Recap**。
2. 在 New Outlook 或 Outlook on the web 中，於 Outlook 行事曆開啟同一場過去會議。
3. 在 **Meeting Recap in Outlook Calendar** 查看會議摘要、逐字稿、錄影及共用檔案連結。
4. 若要示範錄影，請開始錄製（或啟用 automatic recording），並以簡報者身分驗證產生的錄影可開啟且可播放；否則不在示範中包含錄影。無論如何，都要確認共用檔案簡報者可存取。只針對這場 Teams 會議使用此驗證。正式排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。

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

當主動式 Insights 無法使用或未建立索引時，可直接在會議事件開啟 **Copilot Chat prep** 作為 **fallback**。只在此備援情境使用 Prompt #25。Chat fallback 不代表主動式 Calendar Insights 卡片可正常運作。