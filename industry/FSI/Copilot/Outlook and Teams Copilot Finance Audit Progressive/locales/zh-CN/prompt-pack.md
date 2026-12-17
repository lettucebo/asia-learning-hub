**语言：** [English (Primary)](../../prompt-pack.md) · **简体中文** · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · [한국어](../ko/prompt-pack.md)

[概览](./README.md) · [实验指南](./lab.md) · **提示词包** · [讲师指南](./instructor-guide.md) · [数据预览](./data-preview.md)

# Outlook 与 Teams Copilot 渐进式信贷—财务—审计提示词包

请与 [README](./README.md)、[实验指南](./lab.md) 和 [讲师指南](./instructor-guide.md) 一起使用。

## 1. 阶段 1 — 邮件串摘要

- **位置：**Outlook
- **来源 / 邮件串：**`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **状态：****仅摘要 — 点击编号引用；不要发送或修改邮件。**

```text
请扮演信贷分析师。为 18 Dec 2026 Pre-Close Credit Committee 总结 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 邮件串。按编号引用邮件，并保留确切金额、比率、日期及责任人。区分已确认事实与未解决证据。不要将 ER-01 的截止时间冲突或文件请求表述为已完成结果。
```

## 2. 阶段 1 — 跨邮件串收件箱分流

- **位置：**Outlook 中的 Copilot Chat
- **来源 / 邮件串：**收入冲回（5 条）、供应商/付款异常（5 条）、抵押品及 ERP 访问权限（4 条），以及 18 Dec 委员会对齐（4 条）
- **状态：****仅聊天分析 — 不更改邮箱。**

四条原始邮件串主题：

- `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
- `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
- `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`

```text
跨越所有近期 Meridian Retail Pre-Close Review 邮件，涵盖收入冲回、供应商异常、抵押品及 ERP 访问权限，以及 18 Dec 2026 Credit Committee，为委员会建立前五大收盘前风险敞口（Top 5 Pre-Close Exposure）表。包含 PCJ-2612-01 至 PCJ-2612-05C、确切 SGD 金额、三个调整后契约指标、ER-01 邮件与清单之间的截止时间冲突，以及缺失责任人的说明。使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 和 … Unresolved。引用每个来源。
```

## 3. 阶段 1 — 确信 Ground Truth 的后续提示

- **位置：**Outlook 中的 Copilot Chat
- **来源 / 邮件串：**全部四条 Outlook 邮件串，以及 SharePoint 契约与异常工作簿
- **状态：****仅回答问题 — 核实引用。**

```text
请独立依据全部四条 Outlook 邮件串及已链接的 SharePoint 契约与异常工作簿，计算并列出确切的前五大收盘前风险敞口合计、三个调整后契约比率（ICR、Current Ratio、DSO）及 ER-01 的两个截止时间戳。以精简表格返回，供学员与实验指南中的 `<details>` Ground Truth 对照，并引用每项结果，不要用日历摘要替代来源引用。
```

## 4. 阶段 2 — 使用执行简报通过 Copilot 草拟回复

- **位置：**Outlook
- **来源 / 邮件串：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **来源 / SharePoint：**`/Meridian_PreClose_Executive_Briefing.docx`
- **状态：****另存为草稿 — 不要发送。**

```text
使用 /Meridian_PreClose_Executive_Briefing.docx 草拟一份面向此信贷委员会邮件串的专业回复。说明在目前事实下不支持 SGD 25.0M 全额续贷，并只建议委员会考虑附条件的 60 天 SGD 18.0M 过渡桥，同时保留 SGD 7.0M 暂不释放，且 ER-01 至 ER-06 仍未解决。引用契约比率及调整后借款基数。不要承诺批准或全额容量。
```

## 5. 阶段 2 — 草稿后续提示

- **位置：**Outlook 草稿撰写器
- **来源 / 邮件串：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **来源 / SharePoint：**执行简报及抵押品工作簿
- **状态：****另存为草稿 — 不要发送。**

```text
使草稿简洁并适合委员会阅读。明确添加一句说明 SGD 18.0M 过渡桥上限与 SGD 17.8M 调整后合格借款基数之间的 SGD 0.2M 差额。结尾请求证据责任人在 18 Dec 2026 委员会之前确认其 ER 状态。
```

## 6. 阶段 2 — 由 Copilot 进行教练

- **位置：**Outlook
- **来源 / 邮件串：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状态：****仅教练 — 不发送或更改源邮件。**
- **界面操作：** 先清空 To/Cc，将生硬文本粘贴到干净的邮件回复草稿并选中，在浮动 Copilot 菜单点击 **Get coaching**（或工具栏 Copilot 图标 → **Coaching by Copilot**）查看 Tone、Reader Sentiment 和 Clarity 建议，再运行下方提示词。

首先粘贴以下生硬文本：

```text
财务团队什么都没有证明，只是在浪费时间。Meridian 的解释不可接受。我们现在就需要推动全额 25.0M 的方案，不能躲在未完成的证据背后。如果委员会说不，他们是在阻碍客户关系。
```

然后运行：

```text
针对 Tone、Reader Sentiment 和 Clarity 教练此草稿。指出指责性措辞，并建议采用中性、专业的重写，保留委员会事实且绝不承诺批准。不要发送或更改源邮件。
```

## 7. 阶段 2 — 教练重写后续提示

- **位置：**Outlook 草稿撰写器
- **来源 / 邮件串：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状态：****另存为草稿 — 不要发送。**

```text
将生硬草稿重写为冷静、负责任的委员会回复。保留确切贷款金额及条款、契约限制、待处理证据，以及建议、附条件批准和释放容量之间的区别。
```

## 8. 阶段 3A — 使用 Copilot 安排会议

- **位置：****New Outlook 或 Outlook 网页版**，从 18 Dec 委员会对齐邮件串发起
- **来源 / 邮件串：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状态：****另存草稿 — 不发送会议邀请。**
- **界面操作：**先点击 **Schedule with Copilot** 打开会议窗口，再将议程优化提示词粘贴到该会议窗口内的 Copilot议程辅助字段。使用 **Send 下拉箭头 → Save as draft**；切勿按 **Send**。

```text
从此信贷委员会邮件串草拟一场 30 分钟的收盘前对齐会议，参会对象为 credit chair、credit lead、financial controller、credit analyst 和 relationship lead。建立议程，涵盖契约核对、五个异常组、ER-01 至 ER-06、ERP 与抵押品闸门，以及附条件的 SGD 18.0M 过渡桥与保留的 SGD 7.0M 的区别。不要批准会议或承诺委员会已获清。
```

## 9. 阶段 3A — 安排会议后续提示

- **位置：**New Outlook 或 Outlook 网页版中的会议草稿
- **来源 / SharePoint：**`Evidence Request Tracker`
- **状态：****另存草稿 — 不要发送。**

```text
仅使用委员会邮件串及 SharePoint Evidence Request Tracker 确信参会者、截止日期及责任人。将 ER-01 截止时间冲突标记为冲突，并将 ER-04 和 ER-05 标记为 Unassigned，同时标记 ER-06 shared-profile 控制闸门。将委员会记录与贷款批准分开。
```

## 10. 阶段 3B — Calendar Event Form 议程草稿

- **位置：**New Outlook 或 Outlook 网页版 → **Calendar → New event**
- **来源 / Asset：**`/Meridian_PreClose_Executive_Briefing.docx`
- **状态：****Save draft 或 Discard — never send。**
- **界面操作：**先输入会议标题和演示参会者。在事件描述中，打开 Copilot（**Alt+I** 或 Copilot icon），选择 **Auto draft an agenda**，输入 `/` 选择 `/Meridian_PreClose_Executive_Briefing.docx`，然后细化议程。演示 **Adjust the tone or length** 与 `< Previous` / `Next >`；选择 **Keep it** 将所选议程版本插入事件描述，或选择 **Discard**。要保存会议草稿，请使用 **Send 下拉箭头 → Save as draft**；切勿按 **Send**。

```text
Using /Meridian_PreClose_Executive_Briefing.docx, draft a concise pre-close meeting agenda for the Meridian credit, finance and audit team. Cover covenant reconciliation, the Top 5 exception groups, ER-01 through ER-06, ERP and collateral gates, and the conditional SGD 18.0M bridge versus the held SGD 7.0M. Keep the language committee-ready and do not represent the full SGD 25.0M renewal or the held capacity as approved.
```

## 11. 阶段 3C — 在 Outlook Calendar Copilot Chat 中预留个人 Focus Time

- **位置：**Copilot Chat in Outlook Calendar
- **Calendar scope：**Presenter 自己的 primary calendar only
- **状态：****保存个人 0-attendee 区块 — 不发送邀请。**
- **安全：**45 分钟区块用于复核 ER-01–06；课程后可删除测试区块。

```text
Block a personal 45-minute Focus Time event on my primary calendar to review Meridian ER-01 through ER-06. Create 0-attendee, no-invite personal focus time only. Do not send an invitation or add anyone to the event.
```

## 12. 阶段 3C — Chat-Assisted Scheduling 时间槽检查

- **位置：**Copilot Chat in Outlook Calendar
- **Calendar scope：**Lee Gu 和 Lidia Holloway，最多 2 attendees
- **状态：****仅预览建议时间槽 — never send。**

```text
Check free/busy and recommend a 30-minute slot with Lee Gu and Lidia Holloway to reconcile the ER-01 deadline conflict. Use up to 2 attendees only. Preview the suggested slots; do not send, schedule or reserve the meeting.
```

## 13. 阶段 3D — Calendar Instructions 自然语言规则

- **位置：**Copilot Chat in Outlook Calendar
- **状态：****停在 Copilot 确认卡；切勿点击 Approve。**
- **Settings check：**只读检查 **Settings → Copilot → Calendar instructions**；授课前确认 tenant rollout availability。

```text
Auto-accept Credit Committee invites from Patti Fernandez when I am free.
```

停在确认卡。不要批准该规则。稍后删除规则不会撤销已触发的操作。

## 14. 阶段 4 — `Audit-and-Exceptions` 中的 Teams Catch-Up

- **位置：**Microsoft Teams
- **来源 / 频道：**`Audit-and-Exceptions`
- **来源 / 讨论串：**第 4 条（最新），由 **Lee Gu（Credit Lead）** 发布，开头为 `"please reconcile all five exception groups..."`，`12 Dec 2026, 11:00 SGT`（Teams 可能按本地时区显示约七天内的星期和时间）；回复由 Lidia Holloway（11:45）、Adele Vance（12:25）和 Grady Archie（13:05 SGT）发布。
- **状态：****仅 Catch-Up 阅读 — 不发布 Teams 帖子。**

```text
为我总结由 Lee Gu 发起的 Audit-and-Exceptions 对账讨论中的五个异常组。指出五个异常组、确切合计 SGD 2,074,750、责任人、状态和截止日期。点击每个引用，并将 ER-04 和 ER-05 标记为 Unassigned。不要根据草稿或口头声明推断事项已关闭。
```

## 15. 阶段 4 — 审计引用检查

- **位置：**Microsoft Teams
- **来源 / 频道：**`Audit-and-Exceptions`
- **来源 / SharePoint：**`Exception Exposure Schedule` 和 `Evidence Request Tracker`
- **状态：****仅引用审计 — 不发布 Teams 帖子。**

```text
将 PCJ-2612-01 至 PCJ-2612-05C 的已确认日记账事实与未解决证据分开。保留供应商映射：PCJ-2612-02 对应 V0006 OldTech Supplies，PCJ-2612-03A/B 对应 V0007 Harbour Legal，PCJ-2612-04 对应 V0005 Meridian Executive Logistics，PCJ-2612-05A-C 对应 V0001 Pacific Freight Solutions。为每笔金额引用确切的帖子/回复或 SharePoint 行。V0006 OldTech（SGD 450,000，ER-02 Partial）只有口头保证及重新启用申请，缺完整 GRN/采购链佐证，不得据口头保证调低风险敞口；V0007 Harbour Legal（SGD 200,000，ER-05 Open/Unassigned，due TBD）缺两张正式发票识别码、服务期间对应、委任范围及审批记录，不得结案；V0001 Pacific Freight（SGD 74,850）须核查 PO/验收及是否规避 SGD 25,000 双签门槛，不得据数据推断动机。保留 ER-03 Open 与 FIN_POST_SG02 ER-06 Partial。
```

## 16. 阶段 4 — `Collateral-and-IT-Controls` 中的 Teams Catch-Up

- **位置：**Microsoft Teams
- **来源 / 频道：**`Collateral-and-IT-Controls`
- **来源 / 讨论串：**第 4 条（最新），由 **Diego Siciliani（IT Controls Lead）** 发布，以 `"close the FIN_POST_SG02 chronology..."` 开启 `FIN_POST_SG02` ERP 访问年表，`13 Dec 2026, 09:30 SGT`；抵押品计算位于第 3 条，由 Alex Wilber 发布。回复由 Joni Sherman（10:15）、Patti Fernandez（10:55 SGT）发布。
- **状态：****仅 Catch-Up 阅读 — 不发布 Teams 帖子。**

```text
为我总结由 Diego Siciliani 发起的 Collateral-and-IT-Controls FIN_POST_SG02 ERP 访问年表讨论。追踪 FIN_POST_SG02 在 4 Dec、7 Dec 和 11 Dec 的情况；将其与 PCJ-2612-03A/B、PCJ-2612-04 和 PCJ-2612-01 联系起来；并将控制闸门与财务风险敞口分开。引用 11 Dec 23:48 的冲回及 ER-06 Partial 状态。除非具名操作员及补救边界均已确认，否则不要将访问日志视为完整。
```

## 17. 阶段 4 — 已核实事实与未经核实发言

- **位置：**Microsoft Teams
- **来源 / 频道：**`Audit-and-Exceptions` 和 `Collateral-and-IT-Controls`
- **状态：****仅分类 — 不发布 Teams 帖子。**

```text
仅列出：
1. 有选定帖子/回复或 SharePoint 来源直接支持的已确认事实；
2. 不完整证据缺口：V0006 OldTech（只有口头保证及重新启用申请，缺完整 GRN/采购链佐证，不得据口头保证调低风险敞口）、V0007 Harbour Legal（只有重复摘要描述，缺两张正式发票识别码、服务期间对应、委任范围及审批记录）、V0001 Pacific Freight（须核查 PO/验收及是否规避 SGD 25,000 双签门槛，不得据数据推断主观动机）；
3. 已确认的共享账号事实，以及 FIN_POST_SG02 尚未解决的具名操作员归属；
4. 缺失责任人的项目，尤其是 ER-04 和 ER-05。
使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 和 … Unresolved。引用每一行。
```

## 18. 阶段 5 — 重写杂乱的升级说明

- **位置：**Teams `General` 频道 Compose 框
- **来源 / 频道：**`General`
- **状态：****仅重写 — 不要 Post 或发送。**

先粘贴来自[实验指南](./lab.md)的原始说明，然后运行：

```text
仅在 Teams Compose 框内重写此内容。保留所有确切金额、18 Dec 委员会时间及 ER-01 至 ER-06 状态。使用 ✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting 和 … Unresolved。将 ER-04 和 ER-05 命名为 Unassigned。为每个未解决项目以责任人及下一步行动结尾。不要添加批准措辞，也不要将过渡桥称为已就绪。
```

## 19. 阶段 5 — 简洁专业调整

- **位置：**Teams `General` 频道 Compose 框
- **来源 / 频道：**`General`
- **状态：****仅调整 — 不要 Post 或发送。**

```text
先调整为 Concise，再调整为 Professional。为信贷、财务和审计受众制作一份高层委员会摘要。保留确切的 ER 责任人、截止日期和状态标签；将 SGD 25.0M 全额续贷与附条件的 SGD 18.0M 60 天过渡桥及保留的 SGD 7.0M 分期分开。
```

## 20. 可选 A（阶段 1 — 会议前）—会议前上下文与简报

- **位置：**Prepare for this meeting（Outlook/Teams Calendar event form 中的 Copilot Chat）或 M365 Copilot Chat
- **来源 / 会议：**专用 Meridian 会议、两份预读文件及会议聊天
- **状态：****仅简报 — 不执行会议、邀请或批准操作。**
- **说明：**会议聊天 Copilot 只读取会议聊天文本；在会议聊天中分享或附加 DOCX，并不会让 Meeting Copilot 或 Recap Copilot 读取 DOCX 内容。请把两份 Meridian DOCX 保留为 `Prepare for this meeting` 或 M365 Copilot Chat 的来源。

```text
为 18 Dec 2026 委员会准备一份简洁的 1 分钟 Meridian 收盘前信贷简报。使用 Meridian Pre-Close Executive Briefing 和 Meridian IT/Collateral Notes。说明 flash YTD 数字（Revenue SGD 144.6M +19.4%；PBT SGD 5.1M -27.8%；Inventory SGD 28.9M +41.2%；Trade Receivables SGD 13.5M +64.3%），调整后 covenants（ICR 3.2x to 2.4x vs 2.75x；current ratio 1.31x to 1.19x vs 1.25x；DSO 58 to 63 days vs 60），以及贷款边界（SGD 17.8M base；附条件 60-day SGD 18.0M bridge；SGD 7.0M held；SGD 25.0M renewal not cleared）。提出三个有针对性的问题，并列出 Open ER-01–ER-06 gates 的 owner、status、due date 和下一项证据。区分 confirmed data 与 unverified speech。
```

## 21. 可选 A（阶段 1 — 会议前）—草拟 Facilitator 的 6 分钟定时议程

- **位置：**New Outlook 或 Outlook on the web；会议描述中的 Copilot
- **来源 / 会议：**`/Meridian_PreClose_Executive_Briefing.docx` 与 `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`
- **状态：****仅草拟议程 — 参会者与邀请更改仍须人工操作。**

```text
为 Meridian 18 Dec Pre-Close Credit Alignment 自动草拟一份 6 分钟定时议程。每个主题严格采用 1.5 分钟：（1）covenant impact 与 ER-01 deadline conflict；（2）Top 5 exceptions 与 ER-02/ER-03/ER-05 evidence gaps；（3）ER-04 collateral haircuts 与 ER-06 FIN_POST_SG02 control gate；（4）附条件 60-day SGD 18.0M bridge 与 held SGD 7.0M boundary 和 next actions。引用执行简报及 IT/collateral notes。保留所有冲突日期，并将 Unassigned/TBD 项目标记为 unresolved。不要批准或释放任何贷款。
```

## 22. 可选 A（阶段 2 — 会议中）—@Facilitator Agenda、Timer 与 Live Meeting Q&A

- **位置：**启用 `@Facilitator` 的共享会议聊天；已启用 Recording/Live Transcription
- **来源 / 会议：**议程、实时转录、共享文件及实时 Loop Notes
- **状态：**`[GA]` **共享回答 — 不执行私有咨询或批准操作。**

**议程播种（solo/organizer-only route）：**

```text
@Facilitator, here's the agenda: 1) Covenant impact & ER-01 (1.5 min); 2) Top 5 exceptions & ER-02/03/05 (1.5 min); 3) ER-04 collateral haircuts & ER-06 FIN_POST_SG02 control gate (1.5 min); 4) Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions (1.5 min).
```

在粘贴议程播种前，请在 Teams 聊天 mention menu 中选择 `@Facilitator`。不要在没有实时 agent mention 的情况下发送纯文本副本。

**Timer 与 live Q&A：**

```text
@Facilitator, add a timer for 2 minutes.
```

```text
@Facilitator, 在 shared meeting chat 中综合实时讨论与共享 Meridian 文件：列出 decisions、open evidence gates、确切 owners 与 due dates，并单独标记 unverified speech。包含 ER-01 的 17 Dec 2026, 17:00 SGT 与 18 Dec 2026, 12:00 SGT 冲突、ER-04/ER-05 Unassigned 和 ER-06 FIN_POST_SG02。引用会议证据及本次会议中共享的文件；不要根据未共享的 SharePoint 清单虚构引用——人工与 SharePoint Evidence Request Tracker 核对。将 full SGD 25.0M renewal 与附条件 SGD 18.0M 60-day bridge 分开保留。
```

## 23. 可选 A（阶段 2 — 会议中）—@Facilitator Web-Grounded Benchmark Q&A

- **位置：**共享 `@Facilitator` 会议聊天
- **来源 / 会议：**web benchmark content 与明确分开的 Meridian 会议事实
- **状态：**`[GA]` **仅 benchmark context — 不构成 credit advice 或批准。**
- **使用方式：**先输入 `@Facilitator` 并在 Teams mention menu 中选择 agent，再粘贴提示词正文；纯文本不是 live mention。

```text
@Facilitator, 从可信、公开的 web sources 搜索高层 credit-committee condition-precedent benchmark：covenant reporting、independent inventory evidence、control remediation 和 formal collateral/legal documentation。将每项 external benchmark 与 Meridian 的确切事实分开。不要将 external recommendation 作为 Meridian 的批准依据。引用 benchmark source，并保留 Meridian 的 source/owner/due-date ground truth：ER-01–ER-06、ER-01 冲突的 17/18 Dec 日期、ER-04/ER-05 Unassigned 与 FIN_POST_SG02。最后为 SGD 7.0M tranche 提供一个 “Held until” checklist，并明确说明 no-approval。
```

## 24. 可选 A（阶段 2 — 会议中）—@Facilitator Planner Task Sync [Public Preview] 与会议内 Word / PowerPoint 草稿

### 24a — Planner task capture `[Public Preview]`

- **位置：**共享会议聊天与 Facilitator Notes
- **来源 / 会议：**实时 decisions、owners 与 due dates
- **状态：**`[Public Preview]` **仅创建/指派/查询 tasks；在 Notes 中显示 Accept to sync。**
- **使用方式：**在 Teams 中选择 live `@Facilitator` mention，然后粘贴下方任一提示词正文。

```text
@Facilitator, 根据实时 Meridian discussion 在会议的 Planner plan 中创建 owner-mapped follow-up task matrix。包含 ER-01（owner Lidia Holloway；Lee Gu 仲裁冲突的 17 Dec 2026, 17:00 SGT 与 18 Dec 2026, 12:00 SGT deadlines）、ER-02（Isaiah Langer，17 Dec 2026, 15:00 SGT）、ER-03（Lidia Holloway，17 Dec 2026, 17:00 SGT）、ER-04（Unassigned，18 Dec 2026, 09:00 SGT）、ER-05（Unassigned，due TBD）与 ER-06（Diego Siciliani，17 Dec 2026, 12:00 SGT）。每项均包含 status、exact evidence needed、due date 与 next action。人工核实 SharePoint Evidence Request Tracker 状态前，不得将任何 task 标记为完成。
```

### 24b-1 — 会议内 Word `[GA]` 草稿

- **位置：**`@Facilitator` 共享会议聊天
- **来源 / 会议：**转录、实时 Loop Notes 与共享预读文件
- **状态：****仅文档草稿；生成可能需要几分钟。**
- **说明：**通过 `@Facilitator` 生成 Loop file 的功能已于 2026 年 7 月 31 日停用；实时 Loop Notes 仍为 `[GA]`。

```text
@Facilitator, 创建名为 Meridian 18 Dec Pre-Close Credit Committee Minutes 的正式 Word document。使用 transcript 与 live notes，包含 covenant impact、exact Top 5 exposure、ER-01–ER-06 owner/status/due-date matrix、SGD 17.8M adjusted base、附条件 60-day SGD 18.0M bridge、SGD 0.2M gap 与 held SGD 7.0M。若被询问，请澄清：“Use the transcript for discussion and the SharePoint Evidence Request Tracker for ground-truth status; do not approve or release any tranche.” 不请求任何 live `@Facilitator` Loop .loop file。
```

### 24b-2 — 可选的会议内 PowerPoint `[Public Preview]` 草稿

- **位置：**`@Facilitator` 共享会议聊天
- **状态：**`[Public Preview]` **仅在启用 tenant toggle 后使用；deck 为草稿。**

```text
@Facilitator, 创建一份名为 Meridian 18 Dec Bridge Boundary 的 5-slide executive deck。使用 Decision Boundary、covenant impacts、exact Top 5 exposure、ER-01–ER-06 owner/status/due-date matrix、FIN_POST_SG02 与 conditional/held capacity boundary。将 deck 标记为 draft，并要求在共享前人工核实 SharePoint Evidence Request Tracker。
```

## 25. 可选 A（阶段 2 — 会议中）—私有 Meeting Copilot 缺口检查与边界核实

- **位置：**私有 Meeting Copilot 面板（Teams 网页版/Edge 为内嵌面板；Teams 桌面应用可弹出）
- **来源 / 会议：**实时会议转录与会议聊天（转录开始后亦包含最多 24 小时的会议前聊天）
- **状态：**`[GA]` **仅私有分析 — 不发布共享帖子或批准。**

```text
作为我的私有缺口检查，请严格依据实时会议转录与会议聊天建立此输出。不要在 Meeting Copilot 内与 Meridian executive briefing 或 IT/collateral notes 核对，也不要假设可直接访问共享 DOCX 或 SharePoint 文件。仅显示：（1）confirmed 与 unverified facts；（2）ER-01–ER-06 owner/status/deadline exceptions；（3）exact Top 5 total 与 PCJ IDs；（4）ICR/current ratio/DSO breaches；以及（5）SGD 17.8M base、SGD 0.2M gap、附条件 SGD 18.0M 60-day bridge 与 held SGD 7.0M。明确核实 SGD 25.0M full renewal 既未 cleared 也未 approved，且 bridge 尚未 ready。仅引用转录与会议聊天证据，并保留 ER-01 17 Dec 2026, 17:00 SGT 与 18 Dec 2026, 12:00 SGT 的冲突可见。Presenter 须人工将此输出与两份 Meridian DOCX 预读文件及 SharePoint `Evidence Request Tracker`核对；不得将这些预读或清单项目呈现为 Meeting Copilot 已检索到的内容。
```

## 26. 可选 A（阶段 3 — 会议后）—Custom Summary 模板提示词（Recap → Custom summary）

- **位置：**Recap → Custom summary → Create template
- **来源 / 会议：**转录、参会者、录制及最多 24 小时会议前聊天
- **状态：**`[GA]` **仅保存 summary template；应用前先 Preview。**

```text
创建并预览“FSI Credit Committee Minutes”模板，包含以下章节：Decision Boundary；Covenant Impact；Top 5 Exceptions；ER-01–ER-06 Owner Matrix；Held Tranche Conditions；Open Questions；Next Actions。为每个 ER 行包含确切 owner、status、due date、source 和 committee impact。保留 ER-01 的冲突截止时间，将 ER-04/ER-05 标记为 Unassigned，并保留 FIN_POST_SG02 attribution/remediation status。将 base、gap、conditional bridge 与 held SGD 7.0M 分开说明，并且不得将 conditional bridge 或 unresolved gates 转换为 approval。仅在 Preview 后，才将其 Save and Apply 到会议系列。
```

## 27. 可选 A（阶段 3 — 会议后）—Recap Copilot 证据导向委员会矩阵

- **位置：**Recap Copilot 或 Meeting Chat Copilot；随后在 Outlook Calendar 中打开同一场过去事件
- **来源 / 会议：**录制会议的转录与会议聊天（含最多 24 小时会议前聊天）
- **状态：**`[GA]` **仅复核矩阵 — 须人工交叉核对 Evidence Request Tracker。**
- **预检：**使用 Live Transcription 的私人、已安排 Teams 演示会议；仅将 Organizer 和 Attendees 预检为经授权的 non-shared demo identities，切勿使用包含共享演示账号的会议。会议必须至少持续 5 分钟，才可满足 Teams AI summary/Recap 阈值；预检 Recording 已启用且共享文件可供 Presenter 访问。
- **Outlook check：**在 New Outlook 或 Outlook 网页版中打开同一场过去事件，查看 **Meeting Recap in Outlook Calendar**，包括会议摘要、转录、Recording 和共享文件链接直接来自 Calendar；官方排除范围包括非 Teams 会议、临时通话、Teams 频道会议及 M365 Group 日历。

```text
严格依据录制会议的转录与会议聊天，创建证据导向的 18 Dec Meridian Credit Committee Matrix，列包括：Decision；Confirmed/Unconfirmed；Owner；Due Date；Source Citation；Committee Impact；以及 Hold/Escalate/Release。包含 flash YTD、全部三个 covenant results、确切 Top 5/PCJ exposure、ER-01–ER-06 statuses 与 owners、ER-01 冲突截止时间、ER-06 FIN_POST_SG02，以及仅在会议转录或会议聊天支持时才纳入的 SGD 17.8M base、SGD 0.2M gap、附条件 60-day SGD 18.0M bridge 与 held SGD 7.0M；不得假设可访问共享 DOCX 或 SharePoint 文件，也不得从未共享的 SharePoint 清单虚构引用。将 external benchmark 与 Meridian evidence 分开。不得将 bridge 表述为 approved 或 ready，将 full SGD 25.0M renewal 表述为 cleared，也不得将 held-tranche release 表述为已作决策。Presenter 须人工将每个 owner/status/date 行及贷款边界与两份 Meridian DOCX 预读文件及 SharePoint `Evidence Request Tracker`交叉核对。
```

## 28. 可选 A（阶段 3 — 会议后）—@Facilitator 会后 Formal Word Minutes [GA] 与 Executive Deck [Public Preview]

- **位置：**会议后通过会议聊天使用 `@Facilitator`
- **来源 / 会议：**recap、转录、live notes 与共享预读文件
- **状态：****OneDrive 中的草稿输出；共享前先复核并交叉核对。**
- **使用方式：**粘贴下方任一提示词前，请先在 Teams 中选择 live `@Facilitator` mention。

**Word Meeting Minutes `[GA]`：**

```text
@Facilitator, 为 18 Dec 2026 Meridian Pre-Close Credit Committee 创建 formal Word Meeting Minutes。包含出席情况与讨论摘要、Decision Boundary、确切 covenant impacts、Top 5/PCJ exposure、ER-01–ER-06 owner/status/due-date matrix 与 unresolved evidence items。将 ER-01 编码为 Open，owner Lidia Holloway，Lee Gu 为 arbitrator，email 17 Dec 2026, 17:00 SGT 与 tracker 18 Dec 2026, 12:00 SGT；ER-02 为 Partial，Isaiah Langer，17 Dec 2026, 15:00 SGT；ER-03 为 Open，Lidia Holloway，17 Dec 2026, 17:00 SGT；ER-04 为 Blocked，Unassigned，18 Dec 2026, 09:00 SGT；ER-05 为 Open，Unassigned，due TBD；ER-06 为 Partial，Diego Siciliani，17 Dec 2026, 12:00 SGT。包含附条件 60-day SGD 18.0M bridge、SGD 17.8M base、SGD 0.2M gap 与 held SGD 7.0M。仅将 SharePoint Evidence Request Tracker 用于人工 ground-truth cross-check；不要说明 bridge 或 full SGD 25.0M renewal 已获批准。
```

**Executive deck `[Public Preview]`：**

```text
@Facilitator, 创建一份 executive PowerPoint deck，仅呈现 Decision Boundary、covenant impacts、确切 Top 5 exposure、ER-01–ER-06 action matrix、FIN_POST_SG02 control gate 与 held/conditional capacity boundary。为 open evidence 使用一张幻灯片，为 bridge/held-tranche conditions 使用一张幻灯片，最后一张幻灯片说明 full SGD 25.0M renewal 尚未 cleared 或 approved。将 deck 标记为 draft，并要求共享前人工核实来源。
```

## 29. 可选 C — Prepare for your meeting Copilot Chat 回退方案

- **位置：**在 New Outlook 或 Outlook 网页版中，直接于已安排会议事件打开 Copilot Chat
- **前置条件：**使用 Presenter 可访问的已预检即将举行的 1:1 或内容丰富的演示会议。预检 Organizer 和 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。切勿向共享演示账号发送邀请；未发送的草稿不会触发 Insights。授课前请核实 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings。
- **状态：****仅回退方案 — 当主动 Insights 不可用或未建立索引时使用；这不能证明 Calendar Insights 卡片可以正常工作。**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```

Copilot 提出建议；团队负责核实。仅供训练的演示，不构成信贷、审计或法律建议。
