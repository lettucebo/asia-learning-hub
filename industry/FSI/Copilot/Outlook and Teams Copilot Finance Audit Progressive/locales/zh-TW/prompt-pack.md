**語言：** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · **繁體中文** · [日本語](../ja/prompt-pack.md) · [한국어](../ko/prompt-pack.md)

[概覽](./README.md) · [實驗手冊](./lab.md) · **提示語包** · [講師指南](./instructor-guide.md) · [資料預覽](./data-preview.md)

# Outlook 與 Teams Copilot 漸進式授信、財務與稽核提示語包

搭配 [README](./README.md)、[實驗手冊](./lab.md) 與[講師指南](./instructor-guide.md) 使用。

## 1. 階段 1 — 討論串摘要

- **位置：** Outlook
- **來源／討論串：** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **狀態：** **僅摘要 — 點擊編號引用；不要寄送或修改郵件。**

```text
扮演授信分析師。為 18 Dec 2026 Pre-Close Credit Committee 摘要 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 郵件討論串。依編號引用郵件，並保留精確金額、比率、日期及負責人。區分已確認事實與未解決的佐證。不要將 ER-01 的期限衝突或文件要求視為已完成的結果。
```

## 2. 階段 1 — 跨討論串收件匣分流

- **位置：** Copilot Chat in Outlook
- **來源／討論串：**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`（營收沖銷，5 筆）
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`（供應商／付款例外，5 筆）
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`（抵押品與 ERP 存取，4 筆）
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`（委員會對齊，4 筆）
- **狀態：** **僅分析聊天 — 不變更信箱。**

```text
跨越所有近期的 Meridian Retail Pre-Close Review 郵件，涵蓋營收沖銷、供應商例外、抵押品與 ERP 存取，以及 18 Dec 2026 Credit Committee，為委員會建立 Top 5 Pre-Close Exposure 表格。納入 PCJ-2612-01 至 PCJ-2612-05C、精確 SGD 金額、三項調整後的債務保障比率、ER-01 的郵件與清單期限衝突，以及缺失的負責人。使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 與 … Unresolved。引用每項來源。
```

## 3. 階段 1 — 精確 Ground Truth 追問

- **位置：** Copilot Chat in Outlook
- **來源／討論串：** 四條 Outlook 討論串加上 SharePoint 債務保障比率及例外工作簿
- **狀態：** **僅回答問題 — 驗證引用。**

```text
獨立依據四條 Outlook 討論串及連結的 SharePoint 債務保障比率與例外工作簿，計算並列出精確的 Top 5 關帳前曝險合計、三項調整後債務保障比率（ICR、Current Ratio、DSO）及 ER-01 的兩個到期時間戳記。回傳精簡表格供學員對照實驗手冊的 `<details>` Ground Truth，並引用每項計算結果，不要用行事曆摘要取代來源引用。
```

## 4. 階段 2 — 使用執行長簡報的 Copilot 草稿

- **位置：** Outlook
- **來源／討論串：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **來源／SharePoint：** `/Meridian_PreClose_Executive_Briefing.docx`
- **狀態：** **儲存為草稿 — 不要寄送。**

```text
使用 /Meridian_PreClose_Executive_Briefing.docx 為此授信委員會討論串草擬一份專業回覆。說明依目前事實不支持完整續約 SGD 25.0M，僅建議委員會考慮有條件的 60-day SGD 18.0M bridge，保留 SGD 7.0M，且 ER-01 至 ER-06 仍未解決。引用債務保障比率及調整後的借款基礎。不要承諾核准或完整額度。
```

## 5. 階段 2 — 草稿追問

- **位置：** Outlook 草稿撰寫器
- **來源／討論串：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **來源／SharePoint：** 執行長簡報與抵押品工作簿
- **狀態：** **儲存為草稿 — 不要寄送。**

```text
使草稿簡潔且適合委員會使用。明確加入一句，說明 SGD 18.0M bridge cap 與 SGD 17.8M adjusted eligible borrowing base 相差 SGD 0.2M。結尾請佐證負責人在 18 Dec 2026 committee 前確認各自的 ER 狀態。
```

## 6. 階段 2 — Copilot 教練

- **位置：** Outlook
- **來源／討論串：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **狀態：** **僅教練 — 不要寄送或變更來源郵件。**
- **介面操作：** 先清空 To/Cc，將粗略文字貼到乾淨的郵件回覆草稿並反白選取，於浮動 Copilot 選單點 **Get coaching**（或工具列 Copilot 圖示 → **Coaching by Copilot**）檢視 Tone、Reader Sentiment 與 Clarity 建議，再執行下方提示語。

先貼上以下粗略文字：

```text
財務團隊至今沒有證明任何事情，也一直浪費時間。Meridian 的藉口無法接受。我們現在需要推動完整的 25.0M，不要躲在未完成的佐證後面。若委員會不通過，就是在阻礙這段客戶關係。
```

然後執行：

```text
針對 Tone、Reader Sentiment 與 Clarity 教練此草稿。找出指責性措辭，並建議以中性、專業的方式重寫，同時保留委員會事實且絕不承諾核准。不要寄送或變更來源郵件。
```

## 7. 階段 2 — 教練重寫追問

- **位置：** Outlook 草稿撰寫器
- **來源／討論串：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **狀態：** **儲存為草稿 — 不要寄送。**

```text
將粗略草稿重寫為冷靜且能清楚承擔責任的委員會回覆。保留精確的授信額度、金額、條款、債務保障比率限制、待補佐證，以及建議、有條件核准與釋出額度之間的區別。
```

## 8. 階段 3 — 使用 Copilot 安排會議

- **位置：** **New Outlook 或 Outlook on the web**，從 18 Dec 委員會對齊討論串啟動
- **來源／討論串：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **狀態：** **儲存草稿 — 不要寄送會議邀請。**
- **介面操作：**先點 **Schedule with Copilot** 開啟會議視窗，再將議程優化提示語貼到該會議視窗內的 Copilot 議程輔助欄位。使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。

```text
從此授信委員會討論串草擬一場 30-minute pre-close alignment meeting，參與者為 credit chair、credit lead、financial controller、credit analyst 與 relationship lead。建立涵蓋 covenant reconciliation、five exception groups、ER-01 through ER-06、ERP and collateral gates，以及 conditional SGD 18.0M bridge versus held SGD 7.0M 的議程。不要核准會議，也不要承諾委員會已放行。
```

## 9. 階段 3 — 安排會議追問

- **位置：** New Outlook 或 Outlook on the web 的會議草稿
- **來源／SharePoint：** `Evidence Request Tracker`
- **狀態：** **儲存草稿 — 不要寄送。**

```text
僅使用委員會討論串與 SharePoint Evidence Request Tracker 決定參與者、期限及負責人。標示 ER-01 期限衝突，將 ER-04 與 ER-05 註記為 Unassigned，並納入 ER-06 shared-profile control gate。將委員會紀錄與授信額度核准分開處理。
```

## 10. 階段 3B — Calendar Event Form 議程草稿

- **位置：** New Outlook 或 Outlook on the web → **Calendar → New event**
- **來源／資產：** `/Meridian_PreClose_Executive_Briefing.docx`
- **狀態：** **Save draft 或 Discard — 絕不寄送。**
- **介面操作：**先輸入會議標題及示範參與者。在事件描述中開啟 Copilot（**Alt+I** 或 Copilot 圖示），選取 **Auto draft an agenda**，輸入 `/` 並選擇 `/Meridian_PreClose_Executive_Briefing.docx`，再調整議程。接著示範 **Adjust the tone or length** 與 `< Previous` / `Next >`；選取 **Keep it** 將選定的議程版本插入事件描述，或選取 **Discard**。若要儲存會議草稿，使用 **Send 下拉箭頭 → Save as draft**；絕不按 **Send**。

```text
Using /Meridian_PreClose_Executive_Briefing.docx, draft a concise pre-close meeting agenda for the Meridian credit, finance and audit team. Cover covenant reconciliation, the Top 5 exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Keep the language committee-ready and do not represent the full SGD 25.0M renewal or the held capacity as approved.
```

## 11. 階段 3C — 在 Outlook 行事曆 Copilot Chat 中封鎖個人 Focus Time

- **位置：** Copilot Chat in Outlook Calendar
- **行事曆範圍：**僅限簡報者自己的主要行事曆
- **狀態：** **儲存個人 0-attendee 區塊 — 不寄送邀請。**
- **安全性：**45 分鐘區塊用於複核 ER-01–06；課後可視情況刪除測試區塊。

```text
Block a personal 45-minute Focus Time event on my primary calendar to review Meridian ER-01 through ER-06. Create 0-attendee, no-invite personal focus time only. Do not send an invitation or add anyone to the event.
```

## 12. 階段 3C — Chat-Assisted Scheduling 時段檄查

- **位置：** Copilot Chat in Outlook Calendar
- **行事曆範圍：**Lee Gu 與 Lidia Holloway，最多 2 位參與者
- **狀態：** **只預覽建議時段 — 絕不寄送。**

```text
Check free/busy and recommend a 30-minute slot with Lee Gu and Lidia Holloway to reconcile the ER-01 deadline conflict. Use up to 2 attendees only. Preview the suggested slots; do not send, schedule or reserve the meeting.
```

## 13. 階段 3D — Calendar Instructions 自然語言規則

- **位置：** Copilot Chat in Outlook Calendar
- **狀態：** **停在 Copilot confirmation card — 絕不按 Approve。**
- **Settings 檢查：**唯讀檢視 **Settings → Copilot → Calendar instructions**；授課前確認租用戶已推出此功能。

```text
Auto-accept Credit Committee invites from Patti Fernandez when I am free.
```

停在 confirmation card，不核准此規則。日後刪除規則不會撤銷已觸發的動作。

## 14. 階段 4 — `Audit-and-Exceptions` 中的 Teams Catch-Up

- **位置：** Microsoft Teams
- **來源／頻道：** `Audit-and-Exceptions`
- **來源／討論串：** 第 4 篇（最新），由 **Lee Gu（Credit Lead）** 發佈，開頭為 `"please reconcile all five exception groups..."`，`12 Dec 2026, 11:00 SGT`（Teams 可能依本機時區顯示約七日內的星期＋時間）；回覆由 Lidia Holloway（11:45）、Adele Vance（12:25）及 Grady Archie（13:05 SGT）發佈。
- **狀態：** **僅閱讀 Catch-Up — 不要發佈 Teams 貼文。**

```text
為我摘要由 Lee Gu 發起的 Audit-and-Exceptions 調和討論中的五個例外群組。找出五個例外群組、精確總額 SGD 2,074,750、負責人、狀態及截止日期。點擊每項引用，並將 ER-04 與 ER-05 註記為 Unassigned。不要因草稿或口頭主張推論已結案。
```

## 15. 階段 4 — 引用稽核

- **位置：** Microsoft Teams
- **來源／頻道：** `Audit-and-Exceptions`
- **來源／SharePoint：** `Exception Exposure Schedule` 與 `Evidence Request Tracker`
- **狀態：** **僅引用稽核 — 不要發佈 Teams 貼文。**

```text
區分 PCJ-2612-01 至 PCJ-2612-05C 的已確認日記帳事實與未解決佐證。保留供應商對應：PCJ-2612-02 對應 V0006 OldTech Supplies，PCJ-2612-03A/B 對應 V0007 Harbour Legal，PCJ-2612-04 對應 V0005 Meridian Executive Logistics，PCJ-2612-05A-C 對應 V0001 Pacific Freight Solutions。引用每筆金額所對應的精確貼文／回覆或 SharePoint 列。V0006 OldTech（SGD 450,000，ER-02 Partial）僅有重新啟用申請與口頭保證，缺完整 GRN／採購鏈佐證，不得據口頭保證調降曝險；V0007 Harbour Legal（SGD 200,000，ER-05 Open/Unassigned，due TBD）缺兩張正式發票識別碼、服務期間對應、委任範圍與核准紀錄，不得結案；V0001 Pacific Freight（SGD 74,850）須查核 PO／驗收及是否規避 SGD 25,000 雙簽門檻，不得據資料推論動機。保留 ER-03 Open 與 FIN_POST_SG02 ER-06 Partial。
```

## 16. 階段 4 — `Collateral-and-IT-Controls` 中的 Teams Catch-Up

- **位置：** Microsoft Teams
- **來源／頻道：** `Collateral-and-IT-Controls`
- **來源／討論串：** 第 4 篇（最新），由 **Diego Siciliani（IT Controls Lead）** 發佈，以 `"close the FIN_POST_SG02 chronology..."` 開啟 `FIN_POST_SG02` ERP 存取年表，`13 Dec 2026, 09:30 SGT`；抵押品計算位於第 3 篇，由 Alex Wilber 發佈。回覆由 Joni Sherman（10:15）、Patti Fernandez（10:55 SGT）發佈。
- **狀態：** **僅閱讀 Catch-Up — 不要發佈 Teams 貼文。**

```text
為我摘要由 Diego Siciliani 發起的 Collateral-and-IT-Controls FIN_POST_SG02 ERP 存取年表討論。追蹤 FIN_POST_SG02 在 4 Dec、7 Dec 與 11 Dec 的活動；將它連結至 PCJ-2612-03A/B、PCJ-2612-04 與 PCJ-2612-01；並將控制閘門與財務曝險分開處理。引用 11 Dec 23:48 的沖銷與 ER-06 Partial 狀態。除非已確認具名操作員與補救邊界，否則不要將存取日誌視為完整。
```

## 17. 階段 4 — 已驗證事實與未驗證口頭內容

- **位置：** Microsoft Teams
- **來源／頻道：** `Audit-and-Exceptions` 與 `Collateral-and-IT-Controls`
- **狀態：** **僅分類 — 不要發佈 Teams 貼文。**

```text
僅列出：
1. 選定貼文／回覆或 SharePoint 來源直接支援的 confirmed facts；
2. 不完整佐證缺口：V0006 OldTech（僅有重新啟用申請與口頭保證，缺完整 GRN／採購鏈佐證，不得據口頭保證調降曝險）、V0007 Harbour Legal（僅有重複摘要描述，缺兩張正式發票識別碼、服務期間對應、委任範圍與核准紀錄）、V0001 Pacific Freight（須查核 PO／驗收及是否規避 SGD 25,000 雙簽門檻，不得據資料推論主觀動機）；
3. 已確認的 shared-account facts，以及 FIN_POST_SG02 尚未解決的具名操作員歸屬；
4. 缺少負責人的項目，尤其 ER-04 與 ER-05。
使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 與 … Unresolved。引用每一列。
```

## 18. 階段 5 — 重寫零散的升級備註

- **位置：** Teams `General` 頻道撰寫框
- **來源／頻道：** `General`
- **狀態：** **僅重寫 — 不要發佈或寄送。**

從[實驗手冊](./lab.md)貼上原始備註，然後執行：

```text
僅在 Teams compose box 內重寫此內容。保留所有精確金額、18 Dec 委員會時間及 ER-01 至 ER-06 狀態。使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 與 … Unresolved。將 ER-04 與 ER-05 命名為 Unassigned。對每個未解決項目結尾列出負責人及下一步行動。不要加入核准措辭，也不要稱過橋融資已就緒。
```

## 19. 階段 5 — 簡潔專業調整

- **位置：** Teams `General` 頻道撰寫框
- **來源／頻道：** `General`
- **狀態：** **僅調整 — 不要發佈或寄送。**

```text
將重寫內容調整為 Concise，然後調整為 Professional。為授信、財務及稽核受眾製作高層次委員會摘要。保留精確的 ER 負責人、期限與狀態標籤；將 SGD 25.0M renewal 與 conditional SGD 18.0M 60-day bridge 及 held SGD 7.0M tranche 分開處理。
```

## 20. 選修 A（階段 1 — 會議前）— 會議前情境與簡報

- **位置：** Prepare for this meeting（Outlook／Teams Calendar 活動表單中的 Copilot Chat）或 M365 Copilot Chat
- **來源／會議：** 專用 Meridian 會議、兩份會前閱讀檔案及 meeting chat
- **狀態：** **僅簡報 — 不執行會議、邀請或核准動作。**
- **注意：**meeting-chat Copilot 僅讀取會議聊天文字；在 meeting chat 中分享或附加 DOCX 不會讓 Meeting Copilot 或 Recap Copilot 讀取 DOCX 內容。請以兩份 Meridian DOCX 為 `Prepare for this meeting` 或 M365 Copilot Chat 的來源。

```text
Prepare a concise 1-minute Meridian pre-close credit briefing for the 18 Dec 2026 committee. Use the Meridian Pre-Close Executive Briefing and Meridian IT/Collateral Notes. State the flash YTD numbers (SGD 144.6M revenue +19.4%; SGD 5.1M PBT -27.8%; SGD 28.9M inventory +41.2%; SGD 13.5M trade receivables +64.3%), adjusted covenants (ICR 3.2x to 2.4x vs 2.75x; current ratio 1.31x to 1.19x vs 1.25x; DSO 58 to 63 days vs 60), and facility boundary (SGD 17.8M base; conditional 60-day SGD 18.0M bridge; SGD 7.0M held; SGD 25.0M renewal not cleared). Ask three pointed questions and list open ER-01–ER-06 gates with owner, status, due date and next evidence. Separate confirmed data from unverified speech.
```

## 21. 選修 A（階段 1 — 會議前）— 為 Facilitator 草擬 6 分鐘計時議程

- **位置：** New Outlook 或 Outlook on the web；meeting description 中的 Copilot
- **來源／會議：** `/Meridian_PreClose_Executive_Briefing.docx` 與 `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`
- **狀態：** **僅草擬議程 — 參與者及邀請變更仍須人工處理。**

```text
Auto draft a 6-minute timed agenda for Meridian 18 Dec Pre-Close Credit Alignment. Use exactly 1.5 minutes for each of: (1) covenant impact and the ER-01 deadline conflict, (2) Top 5 exceptions and ER-02/ER-03/ER-05 evidence gaps, (3) ER-04 collateral haircuts and ER-06 FIN_POST_SG02 control gate, and (4) conditional 60-day SGD 18.0M bridge versus held SGD 7.0M boundary and next actions. Cite the referenced executive briefing and IT/collateral notes. Preserve all conflicting dates and mark Unassigned/TBD items as unresolved. Do not approve or release a facility.
```

## 22. 選修 A（階段 2 — 會議中）— @Facilitator 議程、計時器與即時會議問答

- **位置：** 使用 `@Facilitator` 的共用 meeting chat；Recording／Live Transcription 已啟用
- **來源／會議：** 議程、live transcript、shared files 與 live Loop Notes
- **狀態：** `[GA]` **共用答案 — 不執行私人建議或核准動作。**

**議程種子（solo/organizer-only route）：**

```text
@Facilitator, here's the agenda: 1) Covenant impact & ER-01 (1.5 min); 2) Top 5 exceptions & ER-02/03/05 (1.5 min); 3) ER-04 collateral haircuts & ER-06 FIN_POST_SG02 control gate (1.5 min); 4) Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions (1.5 min).
```

貼上議程種子前，請在 Teams chat mention menu 中選取 `@Facilitator`。不要在沒有 live agent mention 的情況下只送出純文字複本。

**計時器與即時問答：**

```text
@Facilitator, add a timer for 2 minutes.
```

```text
@Facilitator, in the shared meeting chat, synthesize the live discussion and shared Meridian files: list decisions, open evidence gates, exact owners and due dates, and separately mark unverified speech. Include ER-01's 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict, ER-04/ER-05 Unassigned and ER-06 FIN_POST_SG02. Cite meeting evidence and any files shared in this meeting; do not fabricate citations from unshared SharePoint lists—verify manually against the SharePoint Evidence Request Tracker. Keep the full SGD 25.0M renewal separate from the conditional SGD 18.0M 60-day bridge.
```

## 23. 選修 A（階段 2 — 會議中）— @Facilitator 網路佐證基準問答

- **位置：** 共用的 `@Facilitator` meeting chat
- **來源／會議：** web benchmark content + 清楚區隔的 Meridian meeting facts
- **狀態：** `[GA]` **僅 benchmark context — 不構成授信建議或核准。**
- **使用方式：** 在貼上提示本文前，輸入 `@Facilitator` 並在 Teams mention menu 中選取 agent；純文字不是 live mention。

```text
@Facilitator, search trusted, public web sources for a high-level credit-committee condition-precedent benchmark: covenant reporting, independent inventory evidence, control remediation and formal collateral/legal documentation. Separate each external benchmark from Meridian's exact facts. Do not apply an external recommendation to Meridian as an approval. Cite the benchmark source, and retain Meridian's source/owner/due-date ground truth: ER-01–ER-06, ER-01's conflicting 17/18 Dec dates, ER-04/ER-05 Unassigned, and FIN_POST_SG02. Finish with a “Held until” checklist for the SGD 7.0M tranche and an explicit no-approval statement.
```

## 24. 選修 A（階段 2 — 會議中）— @Facilitator Planner Task Sync [Public Preview] 與會議中 Word／PowerPoint 草稿

### 24a — Planner task capture `[Public Preview]`

- **位置：** 共用 meeting chat 與 Facilitator Notes
- **來源／會議：** live decisions、owners 與 due dates
- **狀態：** `[Public Preview]` **僅建立／指派／查詢 tasks；在 Notes 中顯示 Accept to sync。**
- **使用方式：** 在 Teams 中選取 live `@Facilitator` mention，再貼上下列提示本文之一。

```text
@Facilitator, from the live Meridian discussion create an owner-mapped follow-up task matrix in the meeting's Planner plan. Include ER-01 (owner Lidia Holloway; Lee Gu arbitrates the conflicting 17 Dec 2026, 17:00 SGT and 18 Dec 2026, 12:00 SGT deadlines), ER-02 (Isaiah Langer, 17 Dec 2026, 15:00 SGT), ER-03 (Lidia Holloway, 17 Dec 2026, 17:00 SGT), ER-04 (Unassigned, 18 Dec 2026, 09:00 SGT), ER-05 (Unassigned, due TBD) and ER-06 (Diego Siciliani, 17 Dec 2026, 12:00 SGT). For each, include status, exact evidence needed, due date and next action. Do not mark any task complete until SharePoint Evidence Request Tracker status is manually verified.
```

### 24b-1 — 會議中 Word `[GA]` 草稿

- **位置：** `@Facilitator` 共用 meeting chat
- **來源／會議：** transcript、live Loop Notes 與共用的會前閱讀檔案
- **狀態：** **僅文件草稿；產生可能需要數分鐘。**
- **注意：**透過 `@Facilitator`產生 Loop file 已於 2026 年 7 月 31 日停用；live Loop Notes 仍為 `[GA]`。

```text
@Facilitator, create a formal Word document named Meridian 18 Dec Pre-Close Credit Committee Minutes. Use the transcript and live notes, include covenant impact, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, the SGD 17.8M adjusted base, conditional 60-day SGD 18.0M bridge, SGD 0.2M gap and held SGD 7.0M. If asked, clarify “Use the transcript for discussion and the SharePoint Evidence Request Tracker for ground-truth status; do not approve or release any tranche.” No live `@Facilitator` Loop .loop file is requested.
```

### 24b-2 — 可選擇的會議中 PowerPoint `[Public Preview]` 草稿

- **位置：** `@Facilitator` 共用 meeting chat
- **狀態：** `[Public Preview]` **僅在租用戶切換已啟用時使用；deck 為草稿。**

```text
@Facilitator, create a five-slide executive deck titled Meridian 18 Dec Bridge Boundary. Use Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, FIN_POST_SG02 and the conditional/held capacity boundary. Mark the deck as a draft and require manual SharePoint Evidence Request Tracker verification before sharing.
```

## 25. 選修 A（階段 2 — 會議中）— 私人 Meeting Copilot 缺口檢查與邊界驗證

- **位置：** 私人 Meeting Copilot 窗格（Teams web／Edge 使用內嵌窗格；Teams desktop app 可彈出）
- **來源／會議：** 即時 meeting transcript 與 meeting chat（transcription 開始後包含最多 24 小時會前聊天）
- **狀態：** `[GA]` **僅私人分析 — 不執行共用貼文或核准。**

```text
As a private gap check for me, build this output from the live meeting transcript and meeting chat only. Do not reconcile against the Meridian executive briefing or IT/collateral notes inside Meeting Copilot, and do not assume direct access to shared DOCX or SharePoint files. Show only: (1) confirmed versus unverified facts, (2) ER-01–ER-06 owner/status/deadline exceptions, (3) the exact Top 5 total and PCJ IDs, (4) ICR/current ratio/DSO breaches, and (5) the SGD 17.8M base, SGD 0.2M gap, conditional SGD 18.0M 60-day bridge and SGD 7.0M held. Explicitly verify that the SGD 25.0M full renewal is neither cleared nor approved and that the bridge is not ready. Cite only transcript and meeting-chat evidence, and keep the ER-01 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict visible. The presenter must manually compare this output against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`; do not present those pre-reads or tracker items as if Meeting Copilot retrieved them.
```

## 26. 選修 A（階段 3 — 會議後）— 自訂摘要範本提示語（Recap → Custom summary）

- **位置：** Recap → Custom summary → Create template
- **來源／會議：** transcript、attendees、recording 與最多 24 小時的會前聊天
- **狀態：** `[GA]` **僅儲存摘要範本；套用前 Preview。**

```text
Create and preview the “FSI Credit Committee Minutes” template with these sections: Decision Boundary; Covenant Impact; Top 5 Exceptions; ER-01–ER-06 Owner Matrix; Held Tranche Conditions; Open Questions; and Next Actions. Include exact owner, status, due date, source and committee impact for each ER row. Preserve the ER-01 conflicting deadlines, mark ER-04/ER-05 Unassigned and preserve FIN_POST_SG02 attribution/remediation status. State the base, gap, conditional bridge and held SGD 7.0M separately, and never convert the conditional bridge or unresolved gates into approval. Save and Apply to the meeting series only after Preview.
```

## 27. 選修 A（階段 3 — 會議後）— Recap Copilot 佐證導向委員會矩陣

- **位置：** Recap Copilot 或 Meeting Chat Copilot
- **來源／會議：** 錄製會議的 transcript 與 meeting chat（包含最多 24 小時的會前聊天）
- **狀態：** `[GA]` **僅複核矩陣 — 必須手動交叉檢查 Evidence Request Tracker。**
- **前置檢查：**使用啟用 Live Transcription 的私人、已排程 Teams 示範會議；課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分，絕對不要使用包含共用示範帳戶的會議。會議必須持續至少 5 分鐘，才符合 Teams AI summary/Recap 門檻；課前預檢 Recording（錄影）已啟用，且共用檔案簡報者可存取。
- **Outlook check:** 在 New Outlook 或 Outlook on the web 中開啟同一場過去會議並檢視 Meeting Recap；包含摘要、逐字稿、錄影及共用檔案連結。正式排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。

```text
Create an evidence-led 18 Dec Meridian Credit Committee Matrix strictly from the recorded meeting transcript and meeting chat. Include columns: Decision; Confirmed/Unconfirmed; Owner; Due Date; Source Citation; Committee Impact; and Hold/Escalate/Release. Include flash YTD, all three covenant results, exact Top 5/PCJ exposure, ER-01–ER-06 statuses and owners, ER-01's conflicting deadlines, ER-06 FIN_POST_SG02, the SGD 17.8M base, SGD 0.2M gap, conditional 60-day SGD 18.0M bridge and held SGD 7.0M only when those facts are supported by the meeting transcript or meeting chat; do not assume access to shared DOCX or SharePoint files and do not fabricate citations from unshared SharePoint lists. Separate an external benchmark from Meridian evidence. Do not present the bridge as approved or ready, the full SGD 25.0M renewal as cleared, or held-tranche release as a decision. The presenter must manually cross-check every owner/status/date row and the facility boundary against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`.
```

## 28. 選修 A（階段 3 — 會議後）— @Facilitator 會議後正式 Word Minutes [GA] 與 Executive Deck [Public Preview]

- **位置：** post-meeting meeting chat（透過 `@Facilitator`）
- **來源／會議：** recap、transcript、live notes 與共用的會前閱讀檔案
- **狀態：** **草稿輸出至 OneDrive；分享前須複核及交叉檢查。**
- **使用方式：** 貼上任一提示本文前，請在 Teams 中選取 live `@Facilitator` mention。

**Word Meeting Minutes `[GA]`：**

```text
@Facilitator, create formal Word Meeting Minutes for the 18 Dec 2026 Meridian Pre-Close Credit Committee. Include attendance and discussion summary, Decision Boundary, exact covenant impacts, Top 5/PCJ exposure, ER-01–ER-06 owner/status/due-date matrix and unresolved evidence items. Encode ER-01 as Open, owner Lidia Holloway, Lee Gu as arbitrator, email 17 Dec 2026, 17:00 SGT versus tracker 18 Dec 2026, 12:00 SGT; ER-02 as Partial, Isaiah Langer, 17 Dec 2026, 15:00 SGT; ER-03 as Open, Lidia Holloway, 17 Dec 2026, 17:00 SGT; ER-04 as Blocked, Unassigned, 18 Dec 2026, 09:00 SGT; ER-05 as Open, Unassigned, due TBD; ER-06 as Partial, Diego Siciliani, 17 Dec 2026, 12:00 SGT. Include conditional 60-day SGD 18.0M bridge, SGD 17.8M base, SGD 0.2M gap and held SGD 7.0M. Use the SharePoint Evidence Request Tracker only for manual ground-truth cross-check; do not state that the bridge or full SGD 25.0M renewal is approved.
```

**Executive deck `[Public Preview]`：**

```text
@Facilitator, create an executive PowerPoint deck that presents only the Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 action matrix, FIN_POST_SG02 control gate and held/conditional capacity boundary. Use one slide for open evidence, one slide for bridge/held-tranche conditions and one final slide stating that the full SGD 25.0M renewal is not cleared or approved. Mark the deck as a draft and require manual source verification before sharing.
```

## 29. 選修 C — Prepare for your meeting Copilot Chat fallback

- **位置：**在 New Outlook 或 Outlook on the web 中，直接於已排程會議事件開啟 Copilot Chat
- **前置條件：**使用簡報者可存取且已完成前置檢查的即將到來 1:1 或內容豐富的示範會議。課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。絕對不要寄送邀請給共用示範帳戶；未寄出的草稿不會觸發 Insights。課前驗證 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。
- **狀態：** **僅 fallback — 在主動式 Insights 無法使用或未建立索引時使用；此方式不證明 Calendar Insights 卡片可正常運作。**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```

Copilot 提出建議；團隊負責驗證。僅供訓練演練，並非授信、稽核或法律建議。