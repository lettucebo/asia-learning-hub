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
- **來源／討論串：** 2026 年 12 月 12 日 11:00 SGT 發佈的調和討論，回覆時間為 11:45、12:25 與 13:05
- **狀態：** **僅閱讀 Catch-Up — 不要發佈 Teams 貼文。**

```text
為我摘要此 2026 年 12 月 12 日的 Audit-and-Exceptions 討論。找出 five exception groups、精確總額 SGD 2,074,750、負責人、狀態及期限。點擊每項引用，並將 ER-04 與 ER-05 註記為 Unassigned。不要因草稿或口頭主張推論已結案。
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
- **來源／討論串：** 2026 年 12 月 13 日 09:30 SGT 發佈的抵押品與 ERP 年表，回覆時間為 10:15 與 10:55
- **狀態：** **僅閱讀 Catch-Up — 不要發佈 Teams 貼文。**

```text
為我摘要此 2026 年 12 月 13 日的 Collateral-and-IT-Controls 討論。追蹤 FIN_POST_SG02 在 4 Dec、7 Dec 與 11 Dec 的活動；將它連結至 PCJ-2612-03A/B、PCJ-2612-04 與 PCJ-2612-01；並將 control gate 與財務曝險分開處理。引用 11 Dec 23:48 reversal 與 ER-06 Partial 狀態。除非已確認具名操作員及 remediation boundary，否則不要將存取日誌視為完整。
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

## 20. 階段 6 — M365 Copilot 跨應用程式統整

- **位置：** Teams — M365 Copilot cross-app chat
- **來源／Outlook：** 四組討論串：營收沖銷複核、供應商／付款例外、抵押品與 ERP 存取，以及 18 Dec 委員會對齊
- **來源／Teams：** `General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`
- **來源／SharePoint：** 執行長簡報、IT／抵押品備註、債務保障比率工作簿、例外工作簿、抵押品工作簿、`Evidence Request Tracker`、`Credit Committee Decision Log`
- **狀態：** **僅聊天結果 — 不執行會議、郵件或貼文動作。**

```text
扮演授信委員會秘書。跨越四條 Outlook 討論串、三個 Teams 頻道，以及所列的 SharePoint 簡報、工作簿與清單，找出每項跨頻道矛盾及每個未解決項目。製作一頁式 18 Dec Credit Committee Pre-Read & Action Matrix。每一列顯示 Status Label、精確來源引用、曝險或比率、負責人、期限、下一步行動及委員會影響。將完整的 SGD 25.0M renewal 與 conditional SGD 18.0M 60-day bridge 分開處理。不要將過橋融資呈現為已核准或已就緒。
```

## 21. 階段 6 — 預讀資料追問

- **位置：** Teams — M365 Copilot cross-app chat
- **來源／全部：** 四條 Outlook 討論串、三個 Teams 頻道及 SharePoint 佐證
- **狀態：** **僅複核輸出 — 不執行寄送／發佈／排程動作。**

```text
依委員會決策相依性排列此頁：covenant、five exception groups、ER-01–06、ERP control gate、collateral capacity 與 held tranche。精確調和 PCJ 與 ER 總額。建立最終欄位“Release / Hold / Escalate”，並納入 17 Dec 2026, 17:00 SGT 與 18 Dec 2026, 12:00 SGT 的 ER-01 衝突。將每項引用連結至精確的郵件、Teams post/reply 或 SharePoint item。
```

## 22. 選修 A — 會議期間使用 Meeting Copilot

- **位置：** 已啟用 Meeting Copilot 的即時 Teams meeting
- **來源／會議：** 行事曆、逐字稿及會議聊天
- **狀態：** **僅即時摘要 — 不執行邀請或會議動作。**

```text
列出目前討論過的決策、未完成的佐證閘門、負責人及期限。區分已確認事實與未驗證口頭內容，並將 ER-04 與 ER-05 註記為 Unassigned。引用會議佐證及 SharePoint ER tracker。
```

## 23. 選修 A — 會議追問

- **位置：** 即時 Teams meeting
- **來源／會議：** 會議聊天及支援用 SharePoint 來源
- **狀態：** **僅即時會議複核 — 不核准。**（Live meeting review only — no approval.）

```text
摘要委員會邊界：SGD 25.0M 尚未放行，有條件過橋融資為 60 天的 SGD 18.0M，且 SGD 7.0M 保持保留。確認 SGD 0.2M 缺口：SGD 18.0M 過橋上限減去 SGD 17.8M 調整後合格借款基礎，差距為 SGD 0.2M。列出下一步行動。
```

## 24. 選修 A — 會後 Intelligent Recap / Outlook Calendar Recap

- **位置：** 會後 Teams Intelligent Recap，接著於 Outlook Calendar 開啟同一場過去會議
- **來源／會議：** 出席者、逐字稿、會議聊天及連結的 SharePoint 佐證
- **前置檢查：**使用啟用 Live Transcription 的私人、已排程 Teams 示範會議；課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分，絕對不要使用包含共用示範帳戶的會議。會議必須持續至少 5 分鐘，才符合 Teams AI summary/Recap 門檻；課前預檢 Recording（錄影）已啟用，且共用檔案簡報者可存取。
- **狀態：** **僅會後複核 recap — 不核准會議或授信額度。**
- **Outlook check:** 在 New Outlook 或 Outlook on the web 中開啟同一場過去會議並檢視 Meeting Recap；包含摘要、逐字稿、錄影及共用檔案連結。正式排除範圍包括非 Teams 會議、ad-hoc call、Teams 頻道會議及 M365 Group 行事曆。

```text
建立以佐證為核心的 recap，欄位包含 decision、owner、due date、status、source citation 與 committee impact。不要將 conditional bridge 或 unresolved ER gate 換成核准。保留 full renewal 與 bridge 的區別。
```

## 25. 選修 C — Prepare for your meeting Copilot Chat fallback

- **位置：**在 New Outlook 或 Outlook on the web 中，直接於已排程會議事件開啟 Copilot Chat
- **前置條件：**使用簡報者可存取且已完成前置檢查的即將到來 1:1 或內容豐富的示範會議。課前預檢 organizer 與 attendees，確認僅使用經授權且非共用的示範身分；絕對不要重複使用包含共用示範帳戶的會議。絕對不要寄送邀請給共用示範帳戶；未寄出的草稿不會觸發 Insights。課前驗證 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。
- **狀態：** **僅 fallback — 在主動式 Insights 無法使用或未建立索引時使用；此方式不證明 Calendar Insights 卡片可正常運作。**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```


Copilot 提出建議；團隊負責驗證。僅供訓練演練，並非授信、稽核或法律建議。