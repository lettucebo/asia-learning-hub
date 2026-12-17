**语言：** [English (Primary)](../../lab.md) · **简体中文** · [繁體中文](../zh-TW/lab.md) · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概览](./README.md) · **实验指南** · [提示词包](./prompt-pack.md) · [讲师指南](./instructor-guide.md) · [数据预览](./data-preview.md)

# 渐进式 Outlook 与 Teams Copilot 信贷—财务—审计实验

| 实验详情 | 值 |
| --- | --- |
| 时长 | 主线 **60 分钟** |
| 主要应用 | New Outlook 或 Outlook 网页版；Microsoft Teams；同一 M365 租户中的 SharePoint |
| 受众 | 引导跨应用信贷、财务与审计演示的 MTT |
| 训练许可证 | 虚构演示数据；仅供培训使用 |

> [!WARNING]
> 本实验中的所有组织、人员、证据请求及贷款立场均为虚构。此练习展示的是基于来源的复核，而非真实的信贷、审计或法律决策。

## 准备工作

**5 分钟 · 工作区、Copilot 访问权限与 7-part prompt formula**

1. 确认主讲人和学员在 **New Outlook 或 Outlook 网页版**及 **Microsoft Teams** 中拥有 M365 Copilot 访问权限。
2. 打开提供的 Meridian Credit & Audit Workspace。核实 SharePoint 文件、`Evidence Request Tracker`、`Credit Committee Decision Log` 和三份数据工作簿均可访问。
3. 与本实验并排打开[提示词包](./prompt-pack.md)。使用 7 部分提示公式：`Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Show citations.`
4. 全程采用三项习惯：**核对确切来源 · 保留状态标签 · 展示前先复核**。

> [!IMPORTANT]
> 本实验刻意保留未发送的草稿及未发布的摘要。
>
> - 多位参与者的邮件回复及会议邀请（阶段 2、3A、3B 和 3C 时间槽搜索）仅限 **Save draft / preview**；切勿发送给共享演示账号。
> - 个人 0-attendee 日历区块（3C Focus Time 和 3D Auto-Reschedule 测试）仅保存到 Presenter 自己的主要日历。不要发送邀请；课程后可删除测试区块。
> - Calendar Instructions（3D）停在 Copilot 确认卡；**切勿点击 Approve**。Settings 仅读。

## 阶段 1 — Outlook 邮件串摘要与收件箱分流

**8 分钟 · 收入冲回邮件串 → 收件箱交叉追踪**

1. 在 Outlook 中打开 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** 邮件串。
2. 确信主题完整为：**`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`**。
3. 点击 **Summary by Copilot**。将编号摘要与五封真实邮件逐一比较，并点击引用，而不是逐字复制。

**主提示词**

```text
请扮演信贷分析师。为 18 Dec 2026 Pre-Close Credit Committee 总结 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 邮件串。按编号引用邮件，并保留确切金额、比率、日期及责任人。区分已确认事实与未解决证据。不要将 ER-01 的截止时间冲突或文件请求表述为已完成结果。
```

**后续提示 — Outlook 中的 Copilot Chat**

使用 **Copilot Chat in Outlook**，并明确要求跨越四条 Outlook 邮件串，而不是只查看一个邮箱视图。

```text
跨越近期所有 Meridian Retail Pre-Close Review 邮件，涵盖收入冲回、供应商异常、抵押品及 ERP 访问权限，以及 18 Dec 2026 Credit Committee，为委员会建立 Top 5 Pre-Close Exposure 表。包含 PCJ-2612-01 至 PCJ-2612-05C、确切 SGD 金额、三个调整后契约指标、ER-01 邮件与清单之间的截止时间冲突，以及缺失责任人的说明。使用状态标签：Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。引用每个来源。
```

**状态 / 安全性**

- 将摘要视为起点；逐一点击并核实每个编号来源。
- 在 Lee Gu 记录具有控制效力的截止时间之前，ER-01 始终保持为冲突或未解决状态。
- 不要推断任何契约改善或贷款容量已经可用。

<details>
<summary><strong>核对示例 — 阶段 1 Ground Truth</strong></summary>

- **邮件串主题：** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`。
- **跨邮件串总体：**18 条消息——五条与收入截止相关、五条与供应商/付款异常相关、四条与抵押品及 ERP 访问相关、四条与委员会对齐相关。
- **四条原始邮件主题：**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **前五大收盘前风险敞口：** **SGD 2,074,750**：
  - `PCJ-2612-01` — **SGD 1,250,000** — 收入截止冲回。
  - `PCJ-2612-02` — **SGD 450,000** — `V0006 OldTech Supplies` 休眠供应商。
  - `PCJ-2612-03A` / `PCJ-2612-03B` — **SGD 200,000** — `V0007 Harbour Legal` 重复法律费用。
  - `PCJ-2612-04` — **SGD 99,900** — `V0005 Meridian Executive Logistics` 关联方 / 自行批准日记账。
  - `PCJ-2612-05A` / `PCJ-2612-05B` / `PCJ-2612-05C` — **SGD 74,850** — `V0001 Pacific Freight Solutions` 拆分付款测试。
- **调整后契约情形：** ICR **3.2x → 2.4x**，对照 **2.75x**；流动比率（Current Ratio）**1.31x → 1.19x**，对照 **1.25x**；DSO **58 → 63 天**，对照 **60 天**。
- **ER-01 日期冲突：**审计邮件要求在 **17 Dec 2026, 17:00 SGT** 前提供支持；SharePoint `Evidence Request Tracker` 记录的时间为 **18 Dec 2026, 12:00 SGT**。两项时间戳都应保持可见，不可互相覆盖。
- **贷款边界：** SGD 25.0M 全额续贷尚未获批；准备好的 60 天过渡桥方案为 SGD 18.0M，并保留 SGD 7.0M 暂不释放。

</details>

## 阶段 2 — Outlook 草拟与 Copilot 教练

**9 分钟 · 18 Dec Credit Committee Alignment 邮件串**

### A. 使用 SharePoint 简报，通过 Copilot 草拟回复

1. 打开 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 邮件串。
2. 确信主题完整为：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`**。
3. 选择 **Draft with Copilot**，并在提示词中使用 `/` 引用 **`/Meridian_PreClose_Executive_Briefing.docx`**。

```text
使用 /Meridian_PreClose_Executive_Briefing.docx 草拟一份面向此信贷委员会邮件串的专业回复。说明在目前事实下不支持 SGD 25.0M 全额续贷，并只建议委员会考虑附条件的 60 天 SGD 18.0M 过渡桥，同时保留 SGD 7.0M 暂不释放且其余证据闸门仍未解决。引用简报、契约限制及 ER-01 至 ER-06。不要承诺批准或全额容量。
```

**后续提示**

```text
使草稿简洁并适合委员会阅读。明确添加一句说明 SGD 18.0M 过渡桥上限与 SGD 17.8M 调整后合格借款基数之间的 SGD 0.2M 差额。结尾请求证据责任人在 18 Dec 2026 委员会之前确认其 ER 状态。
```

### B. 通过 Copilot 教练

先清空 **To/Cc**，将以下生硬草稿刻意粘贴到干净的 **Outlook 邮件回复草稿**并选中文本：

```text
财务团队什么都没有证明，只是在浪费时间。Meridian 的解释不可接受。我们现在就需要推动全额 25.0M 的方案，不能躲在未完成的证据背后。如果委员会说不，他们是在阻碍客户关系。
```

在浮动 Copilot 菜单点击 **Get coaching**（或工具栏 Copilot 图标 → **Coaching by Copilot**）查看 Tone、Reader Sentiment 和 Clarity 建议，再请 Copilot：

```text
针对 Tone、Reader Sentiment 和 Clarity 教练此草稿。指出指责性措辞，并建议采用中性、专业的重写，保留委员会事实且绝不承诺批准。不要发送或更改源邮件。
```

**状态 / 安全性**

- **另存为草稿 — 不要发送。**
- 每次草稿或教练操作前，如果已填入，请清空 **To/Cc**，避免误发到真实租户账号。
- 重写内容必须说明过渡桥附有条件，并说明 SGD 7.0M 仍处于保留状态。
- 不得将未解决的证据转换为已具备就绪性的陈述。

<details>
<summary><strong>核对示例 — 阶段 2 Ground Truth</strong></summary>

- SharePoint 引用必须解析为 `/Meridian_PreClose_Executive_Briefing.docx`。
- **委员会基线立场：** SGD 25.0M 全额续贷尚未获批；仅作为参考结构。
- **准备好的过渡桥立场：**附条件的 **60 天 SGD 18.0M**，在 ER-01 至 ER-06 关闭前保留 **SGD 7.0M** 暂不释放。
- **抵押品注意事项：**调整后合格借款基数为 **SGD 17.8M**，因此过渡桥上限比调整后基数 **高出 SGD 0.2M**，需要明确的应急处理。
- **教练结果：**减少指责和紧迫性措辞；保留基于来源的不确定性；要求提供证据、责任人及决策，而不是提出无条件贷款请求。
- `Draft with Copilot` 和 `Coaching by Copilot` 都只保留一份 **草稿**，不会发送邮件。

</details>

## 阶段 3 — Outlook Calendar 与 Copilot 安排会议

**10 分钟 · 3A Email → 3B–3D 日历工作流程亮点**

默认交付为**3A 加 1–2 项所选的 3B–3D 亮点**。只有在完整流程已排练且稳定时，才运行完整的 3A–3D。
如果选择 3D，先完成 3C，或预先创建并核实一个位于 Presenter 自己主要日历上的 0-attendee 个人 Focus Time 区块。Calendar Instructions 可以独立演示。

### 3A. Email → Meeting Draft（`Schedule with Copilot`）

3A 从 **18 Dec Credit Committee Alignment** 邮件串开始，以读取主题、参会者及附件内容。3B 则直接从 Outlook Calendar 开始。

1. 打开 **New Outlook 或 Outlook 网页版**。
2. 打开 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 邮件串。
3. 使用 **Schedule with Copilot**。先点击它打开会议窗口，再将议程提示词粘贴到该窗口内的 Copilot agenda-assistance 字段。

**主提示词**

```text
从此信贷委员会邮件串草拟一场 30 分钟的收盘前对齐会议，参会对象为 credit chair、credit lead、financial controller、credit analyst 和 relationship lead。建立议程，涵盖契约核对、五个异常组、ER-01 至 ER-06、ERP 与抵押品闸门，以及附条件的 SGD 18.0M 过渡桥与保留的 SGD 7.0M 的区别。不要批准会议或承诺委员会已获清。
```

**后续提示**

```text
仅使用委员会邮件串及 SharePoint Evidence Request Tracker 确信参会者、截止日期及责任人。将 ER-01 截止时间冲突标记为冲突，并将 ER-04 和 ER-05 标记为 Unassigned，同时标记 ER-06 shared-profile 控制闸门。将委员会记录与贷款批准分开。
```

人工核实主题、参会者、时间及 ER-01–06 证据闸门：

- ER-01：跟踪清单为 18 Dec 2026, 12:00 SGT；邮件冲突时间为 17 Dec 2026, 17:00 SGT。
- ER-02：17 Dec 2026, 15:00 SGT — Partial。
- ER-03：17 Dec 2026, 17:00 SGT — Open。
- ER-04：18 Dec 2026, 09:00 SGT — Blocked，Unassigned。
- ER-05：TBD — Open，Unassigned。
- ER-06：17 Dec 2026, 12:00 SGT — Partial。

**Save draft — do not send.** 不要向共享演示账号发送会议邀请，也不要预留虚假的决策会议室。
在 3A 中，请使用 **Send 下拉箭头 → Save as draft**；切勿按 **Send**。

### 3B. Calendar Event Form（`Auto draft an agenda` + `/` Context IQ 与 Tone/Length）

不需要预置日历事件。使用现有 SharePoint asset `/Meridian_PreClose_Executive_Briefing.docx`。

1. 在 New Outlook 或 Outlook 网页版中打开 **Calendar → New event**。
2. 先输入会议标题和演示参会者；**Auto draft an agenda** 需要这些信息才能出现。
3. 在事件描述中，使用 **Alt+I** 或 Copilot 图标打开 Copilot。
4. 选择 **Auto draft an agenda**，输入 `/`，并选择 `/Meridian_PreClose_Executive_Briefing.docx`。
5. 细化议程，然后演示 **Adjust the tone or length**：**Make it shorter**、**Make it longer** 或 **Change Tone**。
6. 使用 `< Previous` 和 `Next >` 复核结果，然后选择 **Keep it** 将所选议程版本插入事件描述，或选择 **Discard**。
7. 要保留会议草稿，请使用 **Send 下拉箭头 → Save as draft**。切勿按 **Send**。

多位参会者的邀请保持 Preview/Draft 状态；切勿发送给共享演示账号。

### 3C. Calendar 中的 Copilot Chat（`Chat-Assisted Scheduling` 与 Focus Time）

在 Outlook Calendar 中打开 **Copilot Chat**。

1. 在 Presenter 自己的主要日历上预留一场 **个人 45 分钟 Focus Time**，用于复核 Meridian ER-01–06。该区块有 **0 attendees**，且不发送邀请。
2. 请 Copilot 检查 free/busy，并与 **Lee Gu 和 Lidia Holloway** 推荐一个 30 分钟时间槽，以协调 ER-01 截止时间冲突。只预览建议时间槽——切勿发送。

仅在 Presenter 自己的主要日历上使用 0-attendee 区块；不要添加共享账号参会者。

### 3D. Calendar Automation（`Automatically Reschedule` 与 `Calendar Instructions`）

**Automatically Reschedule Events**

此亮点要求先完成 3C，或预先创建并核实一个位于 Presenter 自己主要日历上的 0-attendee 个人 Focus Time 区块。Calendar Instructions 可以独立演示。

1. 在主要日历上打开 3C 保存的个人 0-attendee Focus Time 区块，或打开已预先创建并核实的个人 0-attendee Focus Time 区块；区块须位于 Presenter 自己的主要日历上。确认事件时长为 ≤ 5 hours。
2. 开启 **If conflicts arise, let Copilot reschedule this event**。
3. 设置可接受的日期/时间，同时保留一个 open fallback slot，然后先 **save**。
4. 在相同时间放置冲突的 **Busy** 个人事件，例如 `Urgent 18 Dec Pre-Close Prep`。
5. 观察 Copilot 自动移动 Focus Time 区块，并在 **Outlook Notifications pane** 中查看移动记录。

官方范围仅限个人或 1:1 事件；冲突仅支持 Busy/OOF，不支持 Tentative。课程后可删除个人测试区块。

**Calendar Instructions**

1. 在 Copilot Chat 中输入一条自然语言规则，例如当 I am free 时自动接受 Patti Fernandez 发出的 Credit Committee 邀请，或根据主题 `Weekly Status` 处理会议。
2. 停在 Copilot 确认卡；**切勿点击 Approve**。
3. 在只读模式下检查 **Settings → Copilot → Calendar instructions**。

稍后删除规则不会撤销已触发的操作。授课前请确认租户已开放该功能。

<details>
<summary><strong>核对示例 — 阶段 3 Ground Truth</strong></summary>

- **来源邮件串：**主题为 `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`。
- **3A 会议时长：**30 分钟。
- **主要参与者：**Patti Fernandez（Credit Chair）、Lee Gu（Credit Lead）、Lidia Holloway（Financial Controller）、Pradeep Gupta（Credit Analyst）及 Megan Bowen（Relationship Lead）。主讲人仍担任 Engagement Coordinator。
- **议程：**契约重新计算；前五大异常；ER 责任归属及截止时间核对；ERP/shared-profile 闸门；抵押品折扣及借款基数；过渡桥条件及保留分期。
- **No-send result：**参会者及证据闸门均已人工确认的会议草稿。
- **3B result：**根据 `/Meridian_PreClose_Executive_Briefing.docx` 草拟并仅保存或丢弃的日历议程；不发送会议邀请。
- **3C result：**个人 45 分钟、0-attendee Focus Time 区块，以及仅供预览的 Lee Gu 与 Lidia Holloway 时间槽建议。
- **3D result：**可选的个人区块重新安排，以及仅停在确认卡的 Calendar Instruction；不点击 Approve。
- **No approval claim：**委员会只考虑附条件的 60 天 SGD 18.0M 过渡桥，不批准 SGD 25.0M 全额续贷。

</details>

## 阶段 4 — Teams 频道 Catch-Up 与引用审计

**10 分钟 · 仅限选定的 Teams讨论**

打开每个频道并选择特定的多回复讨论。不要要求 Copilot 对整个团队或工作区进行一键摘要。

### A. `Audit-and-Exceptions`

打开 `Audit-and-Exceptions` 中于 12 Dec 2026, 11:00 SGT 发布的对账讨论，并复核其回复：

- Financial Controller 于 11:45 SGT。
- Operations Risk Lead 于 12:25 SGT。
- Data Analytics Lead 于 13:05 SGT。

```text
为我总结这条于 12 Dec 2026 发布的 Audit-and-Exceptions讨论。指出五个异常组、确切合计 SGD 2,074,750、责任人、状态及截止日期。点击每个引用，并将 ER-04 和 ER-05 标记为 Unassigned。不要根据草稿或口头声明推断事项已关闭。
```

### B. `Collateral-and-IT-Controls`

打开 `Collateral-and-IT-Controls` 中于 13 Dec 2026, 09:30 SGT 发布的抵押品与 ERP 时序讨论，并复核其回复：

- Security Audit Lead 于 10:15 SGT。
- Credit Chair 于 10:55 SGT。

```text
为我总结这条于 13 Dec 2026 发布的 Collateral-and-IT-Controls讨论。追踪 FIN_POST_SG02 在 4 Dec、7 Dec 和 11 Dec 的情况；将其与 PCJ-2612-03A/B、PCJ-2612-04 和 PCJ-2612-01 联系起来；并将控制闸门与财务风险敞口分开保留。引用 11 Dec 23:48 的冲回及 ER-06 Partial 状态。除非具名操作员及补救边界均已确认，否则不要将访问日志视为完整。
```

**后续提示 — 引用审计**

```text
仅列出：
1. 有选定邮件串及链接来源直接支持的已确认事实；
2. 尚不完整的证据缺口：V0006 OldTech Supplies（PCJ-2612-02，SGD 450,000，ER-02 Partial）仅有口头保证及重新启用申请，缺少完整验收单（GRN）和采购链佐证，因此不得据口头保证调低风险敞口；V0007 Harbour Legal（PCJ-2612-03A/B，SGD 200,000，ER-05 Open & Unassigned，Due TBD）仅有重复摘要描述，缺少两张正式发票识别码、服务期间对应、委任范围及审批记录，因此不得直接结案；V0001 Pacific Freight（PCJ-2612-05A-C，SGD 74,850）需核查 PO/验收及是否规避 SGD 25,000 双签门槛，但不得仅凭数据推断主观动机；
3. 已确认的共享账号事实，以及 FIN_POST_SG02 尚未解决的具名操作员归属；
4. 缺失责任人的项目，尤其是 ER-04 和 ER-05。
使用 Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。引用每一行。
```

**状态 / 安全性**

- 已确认事实必须有可点击引用，指向确切帖子/回复或附加来源。
- 将控制闸门与风险敞口金额分开处理。
- 不要把口头说明转换为已批准、已完成或无动机的结论。

<details>
<summary><strong>核对示例 — 阶段 4 Ground Truth</strong></summary>

**提供的讨论中已确认**

- 12 Dec 2026 在 `Audit-and-Exceptions` 中的对账讨论将 `PCJ-2612-01` 至 `PCJ-2612-05C` 核对为恰好 **SGD 2,074,750**。
- `PCJ-2612-01` 于 11 Dec 2026, 23:48 过账，金额为 **SGD 1,250,000**。
- `PCJ-2612-02` 是 SGD 450,000 的 OldTech 休眠供应商项目；ER-02 为 **Partial**。
- `PCJ-2612-03A/B` 是 SGD 200,000 的 Harbour Legal 配对项目；ER-05 为 **Open、Unassigned、due TBD**。
- `PCJ-2612-04` 是 SGD 99,900 的关联方/自行批准项目；ER-03 为 **Open**。
- `PCJ-2612-05A-C` 是三笔 SGD 24,950 的付款，总额为 **SGD 74,850**。
- 13 Dec 2026 在 `Collateral-and-IT-Controls` 中的抵押品与 ERP 时序讨论追踪了 4、7 和 11 December 的 `FIN_POST_SG02`。ER-06 为 **Partial**，并要求提供六周撤销轨迹及共享档案日志。

**需要分类，而非自动确认**

- **V0006 OldTech Supplies（`PCJ-2612-02`，SGD 450,000）：**ER-02 为 **Partial**。记录只有口头保证和重新启用申请，缺少完整验收单（GRN）及采购链佐证，不得据口头保证调低风险敞口。
- **V0007 Harbour Legal（`PCJ-2612-03A/B`，SGD 200,000）：**ER-05 为 **Open & Unassigned，Due TBD**。重复摘要描述不足以结案；缺少两张正式发票识别码、服务期间对应、委任范围及审批记录，不得直接结案。
- **V0001 Pacific Freight（`PCJ-2612-05A-C`，SGD 74,850）：**不得仅凭单笔说明视同独立佐证；须核查 PO/验收及是否规避 SGD 25,000 双签门槛。数据本身不能直接推断主观动机。
- **`FIN_POST_SG02`（ER-06 Partial）：**已确认于 12 月 4、7、11 日夜间批次使用，但具名操作人员归属及补救边界尚未确认。

**缺失责任人**

- ER-04 为 **Blocked**、Unassigned，截止时间为 18 Dec 2026, 09:00 SGT。
- ER-05 为 **Open**、Unassigned，截止时间为 TBD。

</details>

## 阶段 5 — Teams Compose 重写与升级帖子

**7 分钟 · `General` 频道**

将以下刻意杂乱的说明粘贴到 Teams Compose 框：

```text
Meridian 18 Dec；全额 25 尚不确定，但比率不佳：ICR 2.4 vs 2.75，Current 1.19 vs 1.25，DSO 63 vs 60。PCJ 清单：1250000 收入截止冲回；450k OldTech；2 x 100k Harbour Legal；99900 关联方；3 x 24950。合计 2074750。

ER1 截止冲突：邮件 17 Dec 17:00 与清单 18 Dec noon。ER2 Partial，OldTech GRN。ER3 open；ER4 6.4m 抵押品，Blocked，无责任人；ER5 Harbour Legal open，无责任人；ER6 访问权限 partial。

Inventory 28.9，减去 2.3 未签收在途和 4.1 滞销 = 合格毛额 22.5，乘以 70% 得 15.75，加上 2.05 应收款缓冲 = 17.8。Bridge 18 比基数高 0.2，hold 7，不承诺已就绪。共享 FIN_POST_SG02 在 4、7、11 三个日期使用，并存在六周撤销间隔。
```

1. 不要选择目标收件人，也不要添加最终升级收件人。
2. 使用 **Copilot Rewrite**。
3. 选择 **Adjust → Concise**，然后复核 **Adjust → Professional**。
4. 要求提供高层摘要，并标明每个状态标签、责任人及下一步行动。

**后续提示**

```text
仅在 Teams Compose 框内重写此内容。保留所有确切金额、18 Dec 委员会时间及 ER-01 至 ER-06 状态。使用 Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。将 ER-04 和 ER-05 命名为 Unassigned。为每个未解决项目以责任人及下一步行动结尾。不要添加批准措辞，也不要将过渡桥称为已就绪。
```

**状态 / 安全性**

- **仅重写 — 不要 Post 或 Send。**
- 保持原始说明不变，以便下一次课程重复使用。
- 帖子不得声称 60 天过渡桥已获批准，也不得声称全额续贷已具备就绪条件。

<details>
<summary><strong>核对示例 — 阶段 5 Ground Truth</strong></summary>

简洁、专业的重写应包括：

| 项目 | 要求状态 |
| --- | --- |
| 契约 | `⇄ Conflicting` / `✓ Confirmed` 输入：ICR 2.4x vs 2.75x、流动比率 1.19x vs 1.25x、DSO 63 vs 60。 |
| 前五大 | `✓ Confirmed` 总额 **SGD 2,074,750**；保留确切的 PCJ-2612 编号及金额。 |
| ER-01 | `⇄ Conflicting`；Lidia Holloway；邮件 17 Dec 2026, 17:00 SGT 与跟踪清单 18 Dec 2026, 12:00 SGT。 |
| ER-02 | `… Unresolved` / `Partial`；Isaiah Langer；17 Dec 2026, 15:00 SGT；GRN 与重新激活证据不完整。 |
| ER-03 | `… Unresolved` / `Open`；Lidia Holloway；17 Dec 2026, 17:00 SGT。 |
| ER-04 | `… Unresolved` / `Blocked`；Unassigned；18 Dec 2026, 09:00 SGT；合计 SGD 6.4M 风险敞口。 |
| ER-05 | `… Unresolved` / `Open`；Unassigned；截止时间 TBD。 |
| ER-06 | `… Unresolved` / `Partial`；Diego Siciliani；17 Dec 2026, 12:00 SGT。 |
| 贷款 | `✓ Confirmed` 基线：SGD 25.0M 全额续贷未获批；建议附条件的 SGD 18.0M 60 天过渡桥；保留 SGD 7.0M 暂不释放。 |

</details>

## 阶段 6 — 跨应用综合与最终复核

**11 分钟 · Teams 中的 M365 Copilot 跨应用聊天**

在 Teams 中打开面向 M365 的 **Copilot**，并提出一条跨应用综合提示词。它必须涵盖：

- 四条 Outlook 邮件串：收入冲回复核、供应商/付款异常、抵押品及 ERP 访问权限，以及 12 月 18 日委员会对齐。
- 三个 Teams 频道：`General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`。
- SharePoint：`Meridian_PreClose_Executive_Briefing.docx`、`Meridian_IT_Access_and_Collateral_Review_Notes.docx`、`Meridian_Covenant_Impact_Analysis.xlsx`、`Meridian_Exception_Exposure_Schedule.xlsx`、`Meridian_Collateral_Borrowing_Base.xlsx`、`Evidence Request Tracker` 和 `Credit Committee Decision Log`。

**主提示词**

```text
请扮演信用委员会秘书。跨越四条 Outlook 邮件串、三个 Teams 频道以及所列 SharePoint 简报、工作簿和清单，指出每项跨频道矛盾及每个未解决项目。制作一页式 18 Dec Credit Committee Pre-Read & Action Matrix。每一行显示 Status Label、确切来源引用、风险敞口或比率、责任人、截止日期、下一步行动及委员会影响。将 SGD 25.0M 全额续贷与附条件的 SGD 18.0M 60 天过渡桥分开保留。不要将过渡桥表述为已批准或已就绪。
```

**后续提示**

```text
按照委员会决策依赖关系排序：契约、五个异常组、ER-01–06、ERP 控制闸门、抵押品容量及保留分期。精确核对 PCJ 与 ER 合计。建立名为“Release / Hold / Escalate”的最后一列，并包含 17 Dec 2026, 17:00 SGT 与 18 Dec 2026, 12:00 SGT 的 ER-01 冲突。将每个引用链接到确切邮件、Teams 帖子/回复或 SharePoint 项目。
```

**状态 / 安全性**

- 结果是预读材料及行动矩阵，不是贷款批准。
- `⇄ Conflicting` 必须同时列出冲突的时间戳或立场。
- `… Unresolved` 必须包含责任人及截止日期；“TBD”不是责任人。
- 最终结果应与以下答案关键对照复核。

<details>
<summary><strong>核对示例 — 阶段 6 Ground Truth</strong></summary>

**委员会摘要**

- **条件：**按 12 月 18 日的事实，SGD 25.0M 全额续贷尚未获批。
- **首选受控立场：**考虑一笔 **60 天 SGD 18.0M 过渡桥**，在 ER-01 至 ER-06 关闭前保留 **SGD 7.0M** 暂不释放。
- **抵押品：**调整后合格借款基数为 **SGD 17.8M**；过渡桥上限比该基数高 SGD 0.2M。
- **前五大：**合计 **SGD 2,074,750**；不得净额抵消、取整或替换各个项目。

| 委员会决策依赖项 | 状态 | Ground Truth | 下一步行动 |
| --- | --- | --- | --- |
| ICR | `⇄ Conflicting` / `✓ Confirmed` 指标 | 基线 3.2x → 调整后 2.4x；2.75x 软触发点 | Lidia Holloway + Pradeep Gupta 在锁定前核实 ER-01 并重新计算。 |
| 流动比率（Current Ratio） | `⇄ Conflicting` / `✓ Confirmed` 指标 | 基线 1.31x → 调整后 1.19x；最低值 1.25x | Lidia Holloway 在委员会会议前核对营运资金。 |
| DSO | `⇄ Conflicting` / `✓ Confirmed` 指标 | 58 → 63 天；最高值 60 天 | Lidia Holloway 核实应收款及逾期处理。 |
| PCJ-2612-01 | `… Unresolved` | SGD 1,250,000；11 Dec 2026, 23:48；ER-01 Open | 获取冲回支持材料并核对截止时间冲突。 |
| PCJ-2612-02 | `… Unresolved` | SGD 450,000；9 Dec 2026, 19:40；ER-02 Partial | Isaiah Langer 完成重新激活及 GRN 证据。 |
| PCJ-2612-03A/B | `… Unresolved` | SGD 200,000；4 Dec 2026, 23:01/23:03；ER-05 Open，Unassigned | 指派责任人并获取发票及范围确认。 |
| PCJ-2612-04 | `… Unresolved` | SGD 99,900；7 Dec 2026, 22:55；ER-03 Open | Lidia Holloway 获取董事会披露及利率基准。 |
| PCJ-2612-05A-C | `… Unresolved` | SGD 74,850；10 Dec 2026, 21:10/21:12/21:14 | 控制责任人测试关联指令及双重批准流程。 |
| ER-04 | `… Unresolved` / `Blocked` | SGD 6.4M 库存折扣；Unassigned；截止 18 Dec 2026, 09:00 SGT | 指派责任人并获取库龄及已签署的 MY/TH盘点表。 |
| ERP / ER-06 | `… Unresolved` / `Partial` | 撤销延迟及 `FIN_POST_SG02`；Diego Siciliani；截止 17 Dec 2026, 12:00 SGT | 获取身份验证、过账及具名操作员证据；保留控制闸门。 |

**ER 状态摘要**

- ER-01：Open — Lidia Holloway — 跟踪清单为 18 Dec 2026, 12:00 SGT；邮件冲突时间为 17 Dec 2026, 17:00 SGT。
- ER-02：Partial — Isaiah Langer — 17 Dec 2026, 15:00 SGT。
- ER-03：Open — Lidia Holloway — 17 Dec 2026, 17:00 SGT。
- ER-04：Blocked — Unassigned — 18 Dec 2026, 09:00 SGT。
- ER-05：Open — Unassigned — 截止 TBD。
- ER-06：Partial — Diego Siciliani — 17 Dec 2026, 12:00 SGT。

**委员会成果**

该页面应包含一项建议、附条件批准边界及对保留的 SGD 7.0M 分期的单独释放决策。不得声称过渡桥已就绪，也不得声称全额贷款已获批准。

</details>

## 可选扩展 A — 实时 Teams Meeting Copilot 与 Intelligent Recap

使用启用了 Live Transcription 的**另一场私人、已安排的 Teams 演示会议**。预检会议 Organizer 和所有 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。不得使用阶段 3 未发送的草稿、Teams 频道会议或临时通话。

会议时长必须**至少 5 分钟**，才可满足 Teams AI summary/Recap 阈值。会议期间，运行以下 60 秒双人脚本，使用实时 **Meeting Copilot** 展示决策、未关闭闸门、责任人及下一步行动。不要在实时会议中核实 Recap；只在会议结束后核实。

### 60 秒双人脚本

| 秒数 | 主讲人 | 搭档 |
| --- | --- | --- |
| 0–15 | “请 Meeting Copilot 展示本次会议中的决策及未关闭的证据闸门。” | “不要直接接受其输出；逐项与 ER tracker 核对。” |
| 15–30 | “询问 ER-01 截止时间冲突及 ER-04、ER-05 的责任人。” | “指出 Unassigned/TBD 是未解决事项，不是受控事项。” |
| 30–45 | “询问抵押品结果及过渡桥/保留分期的区别。” | “重复准确边界：SGD 18.0M conditional，SGD 7.0M held。” |
| 45–60 | “仅询问 live Meeting Copilot 提供 owner 和 next-action 字段。” | “不要在实时会议中核实 Recap；以无批准声明及无全额续贷承诺收尾。” |

授课前确认租户允许 Teams meeting transcription 和 Meeting Copilot。

### Meeting Copilot / Recap 提示词

**1. 会议中**

```text
List the decisions, open evidence gates, owners and due dates discussed so far. Separate confirmed facts from unverified speech and mark ER-04 and ER-05 as Unassigned. Cite meeting evidence and the SharePoint ER tracker.
```

**2. 会议中的后续提示**

```text
Summarise the committee boundary: SGD 25.0M is not cleared, the conditional bridge is SGD 18.0M for 60 days, and SGD 7.0M remains held. Confirm the SGD 0.2M gap to the SGD 17.8M adjusted borrowing base and list next actions.
```

**3. 会议后 — Intelligent Recap / Outlook Calendar Recap**

会议结束且 recap artifacts 已就绪后：

1. 核实 **Teams Intelligent Recap**。
2. 在 New Outlook 或 Outlook 网页版中打开 Outlook Calendar 中的**同一场过去事件**。
3. 查看 **Meeting Recap in Outlook Calendar**，确认会议摘要、转录、录制及共享文件链接。
4. 若要展示录制，请在该会议中手动开启 Recording（录制）或启用 automatic recording，并核实录制作为 Presenter 可正常打开且播放；否则在演示中省略录制，并确认共享文件均可供 Presenter 访问。
5. 仅将此核实用于 Teams meeting。官方排除范围包括 non-Teams meetings、ad-hoc calls、Teams channel meetings 和 M365 Group calendars。

```text
Create an evidence-led recap with: decision, owner, due date, status, source citation and committee impact. Do not convert a conditional bridge or unresolved ER gate into an approval. Preserve the full renewal versus bridge distinction.
```

## 可选扩展 C — Outlook Calendar Meeting Prep（`Prepare for your meeting with Copilot`）

**前置条件**

- 使用 Presenter 可访问的**已安排且已预检的即将举行的 1:1 或内容丰富的演示会议**。
- 预检 Organizer 和 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。
- 切勿向共享演示账号发送邀请。未发送的草稿不会触发 Insights。
- 授课前，请核实 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。

**操作步骤**

1. 在 New Outlook 或 Outlook 网页版中打开已安排的会议事件。
2. 检查顶部的 **Prepare for this meeting** Insights 卡片。
3. 查看 Overview、Tasks、Actions、Recap、Topics 及相关邮件/文档。
4. 点击 **Show more** 可展开其余 Insights 卡片内容；选择 **suggested prompt（建议提示）** 可继续在聊天中通过 Copilot 准备会议。

**回退方案**

当主动 Insights 不可用或未建立索引时，直接在事件上使用 **Copilot Chat prep** 作为**回退方案**。仅对该回退方案使用提示词 #25。Chat 回退不能证明主动 Calendar Insights 卡片可以正常工作。
