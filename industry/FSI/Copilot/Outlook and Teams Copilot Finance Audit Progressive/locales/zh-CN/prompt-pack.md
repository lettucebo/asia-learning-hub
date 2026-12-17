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
- **来源 / 邮件串：**于 12 Dec 2026, 11:00 SGT 发布的对账讨论，包括 11:45、12:25 和 13:05 的回复
- **状态：****仅 Catch-Up 阅读 — 不发布 Teams 帖子。**

```text
为我总结这条于 12 Dec 2026 发布的 Audit-and-Exceptions讨论。指出五个异常组、确切合计 SGD 2,074,750、责任人、状态及截止日期。点击每个引用，并将 ER-04 和 ER-05 标记为 Unassigned。不要根据草稿或口头声明推断事项已关闭。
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
- **来源 / 邮件串：**于 13 Dec 2026, 09:30 SGT 发布的抵押品与 ERP 时序讨论，包括 10:15 和 10:55 的回复
- **状态：****仅 Catch-Up 阅读 — 不发布 Teams 帖子。**

```text
为我总结这条于 13 Dec 2026 发布的 Collateral-and-IT-Controls讨论。追踪 FIN_POST_SG02 在 4 Dec、7 Dec 和 11 Dec 的情况；将其与 PCJ-2612-03A/B、PCJ-2612-04 和 PCJ-2612-01 联系起来；并将控制闸门与财务风险敞口分开保留。引用 11 Dec 23:48 的冲回及 ER-06 Partial 状态。除非具名操作员及补救边界均已确认，否则不要将访问日志视为完整。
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

## 20. 阶段 6 — M365 Copilot 跨应用综合

- **位置：**Teams — M365 Copilot 跨应用聊天
- **来源 / Outlook：**四组邮件串：收入冲回复核、供应商/付款异常、抵押品及 ERP 访问权限，以及 18 Dec 委员会对齐
- **来源 / Teams：**`General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`
- **来源 / SharePoint：**执行简报、IT/抵押品说明、契约工作簿、异常工作簿、抵押品工作簿、Evidence Request Tracker、Credit Committee Decision Log
- **状态：****仅聊天结果 — 不执行会议、邮件或帖子操作。**

```text
请扮演信用委员会秘书。跨越四条 Outlook 邮件串、三个 Teams 频道以及所列 SharePoint 简报、工作簿和清单，指出每项跨频道矛盾及每个未解决项目。制作一页式 18 Dec Credit Committee Pre-Read & Action Matrix。每一行显示 Status Label、确切来源引用、风险敞口或比率、责任人、截止日期、下一步行动及委员会影响。将 SGD 25.0M 全额续贷与附条件的 SGD 18.0M 60 天过渡桥分开保留。不要将过渡桥表述为已批准或已就绪。
```

## 21. 阶段 6 — Pre-Read 后续提示

- **位置：**Teams — M365 Copilot 跨应用聊天
- **来源 / 全部：**四条 Outlook 邮件串、三个 Teams 频道及 SharePoint 证据
- **状态：****仅复核输出 — 不发送/发布/安排会议。**

```text
按照委员会决策依赖关系排序：契约、五个异常组、ER-01–06、ERP 控制闸门、抵押品容量及保留分期。精确核对 PCJ 与 ER 合计。建立名为“Release / Hold / Escalate”的最后一列，并包含 17 Dec 2026, 17:00 SGT 与 18 Dec 2026, 12:00 SGT 的 ER-01 冲突。将每个引用链接到确切邮件、Teams 帖子/回复或 SharePoint 项目。
```

## 22. 可选 A — 会议中的 Meeting Copilot

- **位置：**已启用 Meeting Copilot 的实时 Teams 会议
- **来源 / 会议：**日历、转录及会议聊天
- **状态：****仅实时摘要 — 不执行邀请或会议操作。**

```text
列出迄今讨论过的决策、未关闭证据闸门、责任人及截止日期。区分已确认事实与未经核实的发言，并将 ER-04 和 ER-05 标记为 Unassigned。引用会议证据及 SharePoint ER 跟踪清单。
```

## 23. 可选 A — 会议后续提示

- **位置：**实时 Teams 会议
- **来源 / 会议：**会议聊天及支持性的 SharePoint 来源
- **状态：****仅实时会议复核 — 不批准。**

```text
总结委员会边界：SGD 25.0M 尚未获清；附条件过渡桥为 60 天 SGD 18.0M；SGD 7.0M 仍保留不释放。确认其与 SGD 17.8M 调整后借款基数之间的 SGD 0.2M 差额，并列出下一步行动。
```

## 24. 可选 A — 会议后 Intelligent Recap / Outlook Calendar Recap

- **位置：**会议后的 Teams Intelligent Recap，然后在 Outlook Calendar 中打开同一场过去事件
- **来源 / 会议：**出席情况、转录、会议聊天及链接的 SharePoint 证据
- **预检：**使用私人、已安排的 Teams 演示会议，并启用 Live Transcription；仅预检 Organizer 和 Attendees 为经授权的 non-shared demo identities，切勿使用包含共享演示账号的会议。会议时长必须至少 5 分钟，才可满足 Teams AI summary/Recap 阈值；预检 Recording 已启用且共享文件可供 Presenter 访问。
- **状态：****仅会议后 Recap 复核 — 不批准会议或贷款。**
- **Outlook check：**在 New Outlook 或 Outlook 网页版中打开同一场过去事件，查看 Meeting Recap 的会议摘要、转录、Recording 和共享文件链接；官方排除范围包括 non-Teams meetings、ad-hoc calls、Teams channel meetings 和 M365 Group calendars。

```text
创建一份以证据为依据的摘要，包含：决策、责任人、截止日期、状态、来源引用及委员会影响。不要将附条件过渡桥或未解决的 ER 闸门转换为批准。保留全额续贷与过渡桥之间的区别。
```

## 25. 可选 C — Prepare for your meeting Copilot Chat 回退方案

- **位置：**在 New Outlook 或 Outlook 网页版中，直接于已安排会议事件打开 Copilot Chat
- **前置条件：**使用 Presenter 可访问的已预检即将举行的 1:1 或内容丰富的演示会议。预检 Organizer 和 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。切勿向共享演示账号发送邀请；未发送的草稿不会触发 Insights。授课前请核实 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings。
- **状态：****仅回退方案 — 当主动 Insights 不可用或未建立索引时使用；这不能证明 Calendar Insights 卡片可以正常工作。**

```text
Prepare me for this scheduled meeting using the meeting details and available related emails, documents and meeting context. Give me an overview, open tasks and actions, relevant topics and any available recap context. Cite sources and clearly flag information that is missing or unindexed. Do not send an invitation or make a meeting change.
```

Copilot 提出建议；团队负责核实。仅供训练的演示，不构成信贷、审计或法律建议。
