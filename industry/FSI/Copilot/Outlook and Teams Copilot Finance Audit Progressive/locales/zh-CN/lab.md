**语言：** [English (Primary)](../../lab.md) · **简体中文** · [繁體中文](../zh-TW/lab.md) · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概览](./README.md) · **实验指南** · [提示词包](./prompt-pack.md) · [讲师指南](./instructor-guide.md) · [数据预览](./data-preview.md)

# 渐进式 Outlook 与 Teams Copilot 信贷—财务—审计实验

| 实验详情 | 值 |
| --- | --- |
| 时长 | 主线 **52 分钟** |
| 主要应用 | New Outlook 或 Outlook 网页版；Microsoft Teams；同一 M365 租户中的 SharePoint |
| 受众 | 引导 Outlook 与 Teams 信贷、财务与审计演示的 MTT |
| 训练许可证 | 虚构演示数据；仅供培训使用 |

> [!WARNING]
> 本实验中的所有组织、人员、证据请求及贷款立场均为虚构。此练习展示的是基于来源的复核，而非真实的信贷、审计或法律决策。

## 准备工作

**6 分钟 · 工作区、Copilot 访问权限与 7-part prompt formula**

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

**10 分钟 · 18 Dec Credit Committee Alignment 邮件串**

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

> [!NOTE]
> Teams 会将时间戳转换为本地时区；帖子在约一周内时可能只显示星期和时间（例如 `Saturday 11:00 AM`），悬停在时间戳上可查看完整日期。帖子正文中的日期（例如 `11 Dec 2026 at 23:48`）是分录过账日；请按作者、开头和帖子位置（第 4 条／最新）定位每个讨论串。

### A. `Audit-and-Exceptions`

打开第 4 条（最新）于 `Audit-and-Exceptions`，由 **Lee Gu（Credit Lead）** 发布，开头为 `"Lidia Holloway and Grady Archie — please reconcile all five exception groups..."`，发布于 `12 Dec 2026, 11:00 SGT`，并复核回复：

- `Lidia Holloway`（Financial Controller）— 11:45 SGT。
- `Adele Vance`（Operations Risk Lead）— 12:25 SGT。
- `Grady Archie`（Data Analytics Lead）— 13:05 SGT。

```text
为我总结由 Lee Gu 发起的 Audit-and-Exceptions 对账讨论中的五个异常组。指出五个异常组、确切合计 SGD 2,074,750、责任人、状态和截止日期。点击每个引用，并将 ER-04 和 ER-05 标记为 Unassigned。不要根据草稿或口头声明推断事项已关闭。
```

### B. `Collateral-and-IT-Controls`

打开第 4 条（最新）于 `Collateral-and-IT-Controls`，由 **Diego Siciliani（IT Controls Lead）** 发布，开头为 `"Joni Sherman and Patti Fernandez — we need to close the FIN_POST_SG02 chronology..."`，发布于 `13 Dec 2026, 09:30 SGT`；抵押品计算位于第 3 条，由 `Alex Wilber` 发布。复核回复：

- `Joni Sherman`（Security Audit Lead）— 10:15 SGT。
- `Patti Fernandez`（Credit Chair）— 10:55 SGT。

```text
为我总结由 Diego Siciliani 发起的 Collateral-and-IT-Controls FIN_POST_SG02 ERP 访问年表讨论。追踪 FIN_POST_SG02 在 4 Dec、7 Dec 和 11 Dec 的情况；将其与 PCJ-2612-03A/B、PCJ-2612-04 和 PCJ-2612-01 联系起来；并将控制闸门与财务风险敞口分开。引用 11 Dec 23:48 的冲回及 ER-06 Partial 状态。除非具名操作员及补救边界均已确认，否则不要将访问日志视为完整。
```

**后续提示 — 引用审计**

```text
仅列出：
1. 有选定讨论串及链接来源直接支持的已确认事实；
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
- 13 Dec 2026 在 `Collateral-and-IT-Controls` 中由 Diego Siciliani 发起的 `FIN_POST_SG02` ERP 访问年表追踪了 4、7 和 11 December 的 `FIN_POST_SG02`。ER-06 为 **Partial**，并要求提供六周撤销轨迹及共享档案日志。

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

**8 分钟 · `General` 频道**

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

## 可选扩展 A — 3 阶段 Teams Meeting Copilot、Facilitator 与 Intelligent Recap（15–20 分钟）

### 前置条件与平台规则

- 建立一个**排定的独立 Teams 会议**；不要发送或改用未发送的 Stage 3 Outlook 草稿。保持 Stage 3 草稿已保存且不变。
- 仅使用获批准的内部 Presenter/Partner/demo test accounts。在同一租户中安排会议，使其与预处理的 Recap 和生成的 Word minutes 一致。
- Facilitator 与 Live Transcription 都要求选择与会议实际口语完全匹配的语言；所选语言不匹配会阻止 AI notes 生成。路由 1 现场交付须选择 Presenter/Partner 实际使用的语言；英文脚本选择 **English**，朗读简体中文路由 1 对话时选择 **简体中文（实际口语）**。路由 2 只在使用英文脚本或随附英文 `optional-a-audio` 轨道（`recap-5m30s`/`live-90s`）时选择 **English**；零工具单人朗读后备方案若朗读简体中文路由 1 对话，则选择 **简体中文（实际口语）**，让 Facilitator 生成实时 Notes。确认 Teams transcription/recording、Facilitator、Loop experiences 与 Microsoft 365 Copilot 均已启用；仅在演示 `[Public Preview]` 项目时启用 Teams Public Preview。
- Recording/Live Transcription、shared Loop Notes、meeting Q&A、timers、absent-participant mentions 与 Word generation 均为 `[GA]`。Planner task sync 与 PowerPoint generation 为 `[Public Preview]`。描述租户相关项目前，请先核实租户政策。
- Facilitator 仅适用于排定的会议，不适用于 1:1/group chat calls、channel meetings、external meetings 或 `Meet now`。
- Facilitator 每场会议仅支持一种 spoken language。议程自动提取至少需要一位非组织者参会者，且 invite/notes sensitivity label 不得加密。Solo mode 会在会议聊天中播种议程。
- Microsoft Graph 会议 recording/transcript resources 是只读的 callRecording/callTranscript 数据，不是上传或 CDX-seeding interface。
- 实时 AI notes不会自动收集到 Purview eDiscovery，也不会继承 copy/paste block 或 watermark settings。

### 阶段 1 — 会议前（3–5 分钟）

**安排并准备**

1. 使用 **Teams Calendar → New → Teams meeting**，将会议命名为 `Meridian 18 Dec Pre-Close Credit Alignment — Facilitator Demo`。
2. **路由 1 — 实时排练：**邀请获批准的 Presenter 和 Partner test account；可选择邀请获批准的缺席测试账号，分享 `Meridian_PreClose_Executive_Briefing.docx` 与 `Meridian_IT_Access_and_Collateral_Review_Notes.docx`，然后 **Send**。
   **路由 2 — Solo：**保存仅组织者可见的会议，不包含外部或未获批准收件人。
3. 打开专用会议的 **Meeting Options → Copilot and other AI**：

   - 将 **Allow Copilot and Facilitator** 设为 **During and after the meeting**。
   - 将 **Facilitator** 设为 **On**。
   - 选择 **Apply**；随后对实时路由邀请选择 **Save/Send**，或对仅组织者会议选择 **Save**。

**草拟 6 分钟议程**

在 New Outlook 或 Outlook on the web 中输入专用会议标题和获批准参会者，在会议描述中打开 Copilot，选择 **Auto draft an agenda**，并使用 Context IQ `/` 引用 `/Meridian_PreClose_Executive_Briefing.docx` 与 `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`，以及 **Prompt 21**。

或者将以下 4-topic、6-minute 议程直接粘贴到 Teams Calendar 或协作式 Meeting Notes：

| Topic | Time |
| --- | --- |
| 1. Covenant impact & ER-01 deadline conflict | 1.5 min |
| 2. Top 5 exceptions & ER-02 / ER-03 / ER-05 evidence gaps | 1.5 min |
| 3. ER-04 collateral haircuts & ER-06 `FIN_POST_SG02` control gate | 1.5 min |
| 4. Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions | 1.5 min |

至少一位非组织者加入且 invite/notes 不带加密 sensitivity label 时，Facilitator 会自动提取议程一次。路由 2 为仅组织者模式，因此加入会议后，请在聊天中发送 `@Facilitator, here's the agenda: ...`，并包含上述四个主题。

**准备**

- 打开 **Prepare for this meeting**，检查简报和建议提示词。
- 打开 Teams **Meet** app，复核预读资料、RSVP 和会议聊天。
- 在 `Prepare for this meeting` 或 M365 Copilot Chat 中运行 **Prompt 20**，并使用两份 Meridian DOCX 预读文件作为来源。会议聊天 Copilot 只读取会议聊天文本：在会议聊天中分享或附加 DOCX，并不会让 Meeting Copilot 或 Recap Copilot 读取 DOCX 内容。会议转录开始后，会纳入会议开始前最多 24 小时的会议聊天消息。有关独立的 Outlook Calendar proactive Insights 演示，请参阅可选 C。

### 阶段 2 — 会议中（8–10 分钟）

| Surface | Facilitator — Shared AI Teammate | Meeting Copilot — Private Pane |
| --- | --- | --- |
| Visibility | Shared Chat 和 Loop `Notes`；内部查看者可读取回答与实时 notes；只有获得许可的用户可发起/提示 | 仅对您可见；Teams 桌面应用可通过 **Open private Copilot in new window** 弹出；私下检查缺口/矛盾 |
| Strength | 实时议程、shared Q&A、live co-authored notes、tasks 与生成的文档 | Teams 桌面弹出窗口，或路由 2A 在 Teams 网页版/Edge 会议窗口中使用右侧**内嵌 Copilot 窗格**；加入超过 5 分钟后的晚加入 catch-up；Open in Word（超过 1,300 chars）或 Excel（表格） |
| Boundary | 共享证据与公开行动；不是私有咨询窗口 | 仅实时转录与会议聊天（转录开始后亦包含最多 24 小时的会议前聊天）；不能直接访问共享 DOCX 或 SharePoint 文件 |

**交付路由选择器**

#### 路由 1 — 双人/多人实时排练（5.5–6 分钟）

推荐用于 Facilitator 议程追踪和真实 speaker markers。Presenter 和 Partner 使用下方可直接朗读的 4-block dialogue；可增加一个获批准且受邀但缺席的账号，以演示自动 absent-person `@mention`。
开始前，请在 Facilitator/Live Transcription 中选择 Presenter 与 Partner 实际使用的口语语言。英文脚本选择 **English**；朗读简体中文对话时选择 **简体中文（实际口语）**。语言不匹配会阻止 AI notes 生成。

| Block | 可直接朗读的 dialogue |
| --- | --- |
| 1 — Covenants & ER-01 (1.5 min) | **Presenter:** “Meridian Retail Group Pte. Ltd. 正参与 18 Dec 2026 pre-close credit committee。Flash YTD revenue 为 SGD 144.6M，上升 19.4%；PBT 为 SGD 5.1M，下降 27.8%；inventory 为 SGD 28.9M，上升 41.2%；trade receivables 为 SGD 13.5M，上升 64.3%。ICR 由 3.2x 移至 2.4x，对照 2.75x soft trigger，current ratio 由 1.31x 移至 1.19x，对照 1.25x，DSO 由 58 移至 63 days，对照 60。” **Partner:** “ER-01 在 Lidia Holloway 名下为 Open。Email 设定 17 Dec 2026, 17:00 SGT；SharePoint tracker 设定 18 Dec 2026, 12:00 SGT。Lee Gu 须仲裁，并且我会保留两个截止时间的可见性。” |
| 2 — Top 5 & ER-02/03/05 (1.5 min) | **Presenter:** “确切的 Top 5 pre-close exposure 为 SGD 2,074,750：PCJ-2612-01 SGD 1,250,000；PCJ-2612-02 V0006 OldTech SGD 450,000；PCJ-2612-03A/B V0007 Harbour Legal SGD 200,000；PCJ-2612-04 SGD 99,900；以及 PCJ-2612-05A-C V0001 Pacific Freight SGD 74,850。” **Partner:** “ER-02 在 Isaiah Langer 名下为 Partial，截止 17 Dec 2026, 15:00 SGT；口头保证未经核实，且缺少 GRN/procurement chain。ER-03 在 Lidia Holloway 名下为 Open，截止 17 Dec 2026, 17:00 SGT，需提供 board disclosure 与 rate benchmark。ER-05 为 Open、Unassigned，due TBD：正式 Harbour Legal 发票、service-period mapping、scope 与 approvals 仍然缺失。” |
| 3 — ER-04 & ER-06 (1.5 min) | **Presenter:** “ER-04 为 Blocked、Unassigned，截止 18 Dec 2026, 09:00 SGT。其涵盖 SGD 6.4M inventory haircuts，以及 ageing 与已签署的 MY/TH count sheets。” **Partner:** “ER-06 在 Diego Siciliani 名下为 Partial，截止 17 Dec 2026, 12:00 SGT。`FIN_POST_SG02` 已确认出现在 4/7/11 Dec night batches，但 named-operator attribution 与 remediation boundary 仍未解决。” |
| 4 — Facility boundary (1.5 min) | **Presenter:** “调整后合格借款基数为 SGD 17.8M。建议的 60-day bridge 为附条件 SGD 18.0M，仅比 base 高 SGD 0.2M。在 ER-01 至 ER-06 关闭并作出单独决策前，SGD 7.0M 仍保持 held。” **Partner:** “SGD 25.0M revolving working-capital renewal 尚未 cleared 或 approved。Bridge 尚未 ready，held SGD 7.0M 尚未 released。” |

节奏：Recording 与 Live Transcription 至少保持启用 5.5–6 分钟。每个 1.5 分钟 block 用于 Presenter/Partner 交换，再加 15–20 秒 Facilitator timer/checkmark pause，以及由 Partner 简要重述下一个 evidence gate。对于可选的缺席账号，请在转录中大声说出其获批准的确切 Teams display name 2–3 次，并可在聊天中回显；这会给 Facilitator 足够的匹配转录文本，以创建自动 absent-person `@mention`。

开始 Recording 与 Live Transcription；让 Facilitator 提取议程、检查每个主题并共同撰写实时 Loop Notes。

#### 路由 2 — Solo Presenter 路由

请遵循 [optional-a-audio README](../../data-files/optional-a-audio/README.md)：

- 在 Edge 中使用 `recap-5m30s.wav` 与 `Start-TeamsAudioWindow.ps1`，关闭 camera；或通过 phone/second device 或可选 VB-Cable 播放 `recap-5m30s.mp3`。
- 将 Teams Noise suppression 设为 Low/Off，加入新建的仅组织者排定会议，启用 Recording 与 Live Transcription，并在聊天中使用 `@Facilitator` 播种 4-topic agenda。使用英文脚本或随附英文轨道（`recap-5m30s`/`live-90s`）时选择 **English**；零工具单人朗读后备方案若朗读简体中文路由 1 对话，则选择 **简体中文（实际口语）**。
- 核实 **Meeting opening cue** 与 **Meeting closing cue** 按此顺序出现在 Live Transcription 中。
- Intelligent Recap AI summary（AI notes 与后续任务）的实际录制/转录会议至少保持五分钟；`recap-5m30s.wav` 包含 30 秒 silent lead-in，供 Edge 启动使用，因此您可在 opening cue 前开始 Recording 与 Live Transcription。`recap-5m30s` 通过单麦克风合成，因此 Teams 会显示一个 speaker；name 与 role cues 驱动 notes，spoken dialogue 无法复现真实多人 timeline markers。路由 1 展示真实 markers。
- `live-90s.mp3/.wav` 仅是持续 1 分钟的快速 `Meet now` 私有 Meeting Copilot 后备方案。`Meet now` 不支持 Facilitator，且 `live-90s` 不足以达到 Intelligent Recap AI summary 所需的 5 分钟下限。这并不表示 `Meet now` 永远无法拥有基于转录的 Intelligent Recap；此 90 秒演示内容本身太短，无法产生 AI summary。
- **零工具完整朗读后备方案：**若不使用 TTS 或 Edge 脚本，请在仅组织者的排定 Teams 会议中启用 Facilitator、Recording 与 Live Transcription，然后朗读路由 1 的全部 4 个脚本块，朗读时长保持 **5.5–6 分钟**。朗读每段 dialogue 前先说出讲者姓名与角色；若朗读简体中文路由 1 脚本，则选择 **简体中文（实际口语）**，只有朗读英文脚本时才选择 **English**。此朗读会议无需合成音频，仍可支持完整的 5 分钟 AI summary 体验。

**桌面 Facilitator 实操演示**

1. **启用并核实 `[GA]`：**开启 Facilitator，在会议内 Facilitator language prompt 或 transcription settings 中确认/选择与实际口语完全匹配的语言（实际以简体中文口语交付或朗读时选择 **简体中文**，使用英文脚本或随附英文音轨 `recap-5m30s`/`live-90s` 时选择 **English**），然后开始 Recording 与 Live Transcription。确认 **Notes** 图标切换为 AI-generated notes icon。语言选择不匹配会阻止 AI notes 生成。
2. **议程检测、stage timer、topic checkmarks 与 reminders `[GA]`：**核实 Facilitator 检测到 4 个主题，并在 stage 上显示每项 1.5 分钟的区块及 topic checkmarks。指出 midway、wrap-up 与 overrun reminders。运行 `@Facilitator, add a timer for 2 minutes`；按需 pause/reset/stop，并展示 standalone countdown。
3. **实时共同撰写 Loop Notes `[GA]`：**使用 **Notes** 标签页展示 decisions、open questions、insights 与 follow-up tasks 的填充过程。编辑一条 note；说明实时 `.loop` file 存储于发起人的 OneDrive `Meetings` 文件夹。
4. **共享 `@Facilitator` Q&A `[GA]`：**运行 **Prompt 22** 进行会议/共享文件综合，并运行 **Prompt 23**，将 web-grounded benchmark 与 Meridian facts 分开。
5. **缺席 participant `@mention` `[GA]`：**路由 1 多次提及获批准的缺席账号；Facilitator 可自动 `@mention` 被邀请人员。路由 2 可解释此行为，但无法创建真实 absent-person marker。
6. **Planner task capture `[Public Preview]`：**在 Notes 中显示 tasks，并使用 **Accept to sync** 同步到 Planner。运行 **Prompt 24a**，在会议的 Planner plan 中创建、指派或查询 tasks。
7. **Document/deck generation：**运行 **Prompt 24b-1** 创建 Word document `[GA]`；文档创建可能需要几分钟，并可能在 **Ask Facilitator** 中要求澄清。仅在可选 PowerPoint deck `[Public Preview]` 时使用 **Prompt 24b-2**。在阶段 2 触发 Word generation，并在阶段 3 检查或使用预生成的同租户副本。
8. **Loop file deprecation：**明确说明通过 `@Facilitator` 生成 Loop **file** 的功能已于 July 31, 2026 停用。实时 Loop **Notes** 保持 `[GA]` 且不受影响。
9. **Private Meeting Copilot pane `[GA]`：**在 Teams 桌面应用中打开面板，并使用 **Open private Copilot in new window** 弹出。随后运行 **Prompt 25**。路由 2A 若通过 `Start-TeamsAudioWindow.ps1` 等方式在 Teams 网页版/Edge 中打开会议，请改用会议窗口右侧的**内嵌 Copilot 窗格**；该窗格没有桌面弹出控制项。将私下 gap checking 与共享 Facilitator answers 对比，并人工将 Meeting Copilot 输出与两份 DOCX 预读文件及 SharePoint tracker 核对。超过 5 分钟后会显示 late-join catch-up。超过 1,300 chars 使用 Open in Word，表格使用 Open in Excel。

**扩展 Facilitator 功能与治理参考表（2026 年 12 月）**

| Surface / control | Reference behavior | Badge |
| --- | --- | --- |
| Teams Mobile (iOS/Android) | Capture in-person discussions/action items，并通过 speaker attribution 转录。将 iOS **Mic Mode** 设为 **Standard**。 | `[GA]` |
| Teams Rooms | 前置屏幕 chat、live notes 与 timers。Teams Rooms Pro 增加一键 in-person notes、voice invocation 与 room readiness checks。 | Chat/notes/timers `[GA]`；in-person `[Public Preview]`，Rooms Pro |
| Verbal Phishing Protection | 对 external-meeting 进行监控并针对 social-engineering/share restrictions 发出提醒。 | `[Public Preview]` |
| MCP tool/agent extensibility | 将 Facilitator 连接到 external apps/agents 与 cross-app actions。 | `[Expanding]` |
| Governance/platform limits | 仅排定会议；一种 spoken language；加密 sensitivity labels 会阻止 auto-agenda；live notes 不会自动收集到 Purview eDiscovery，也不会继承 copy/paste block 或 watermark settings。 | Platform limit |

### 阶段 3 — 会议后（4–5 分钟）

**预处理 Recap 与 Word-minutes 就绪**

至少 5 分钟的已转录会议及 `@Facilitator` Word document generation 的云端处理可能需要几分钟。本演示同时启用 **Recording + Live Transcription**，以支持完整 Recap：视频播放、Speakers timeline bars、Topics & Chapters，以及至少 10 分钟录制/转录会议可用的 Video recap。会议后的 Intelligent Recap AI summary（AI notes 与后续任务）要求转录会议时长至少 5 分钟且使用受支持语言。在现场 15–20 分钟演示前，请预先录制同租户会议，并保留一份已处理的 Recap 和预生成的 Word minutes，以备阶段 3 使用。不要因等待云端处理而阻断计时演示。

1. **Recap & Meeting Recaps `[GA]`：**从会议聊天/日历打开 **Recap**，或固定 Teams sidebar 中的 **Meeting Recaps**（最近 30 天）。复核 **Speakers**、**Topics & Chapters**，以及针对 `@` mentions、join/leave 与 screen share 的 personalized timeline markers。
   - 路由 1：真实多人录制会展示不同的 speaker bars 与 personalized markers。
   - 路由 2：单麦克风合成播放会显示为一位 speaker；使用 spoken names/roles 解释 notes 与 tasks。
   - 个性化姓名提及（`@`）标记要求转录中的口语姓名与参会者的 Teams display name 匹配，并需要录制或转录。**Speakers** bars 区分实际不同的 Teams 参会者，而不是由合成单一声音推断出的角色标签。

2. **AI summary、Live Notes 与 Custom summary `[GA]`：**将会议后的 AI summary（至少 5 分钟转录）与 Facilitator 实时共同撰写的 Loop Notes 进行比较。在 `Recap` → `Custom summary` → `Create template` 中，使用 **Prompt 26** 创建 `FSI Credit Committee Minutes`，并包含 Decision Boundary、Covenant Impact、Top 5 Exceptions、ER-01–06 Owner Matrix 与 Held Tranche Conditions，然后选择 **Preview** → **Save and Apply**。

3. **Recap Copilot、证据核对与导出 `[GA]`：**在 Recap/Meeting Chat Copilot 中运行 **Prompt 27**。它可读取录制会议的转录及会议聊天，包括转录开始后最多 24 小时的会议前聊天，但不会直接读取 Meridian DOCX 预读文件或 SharePoint evidence。人工将 owners、statuses 与 dates 与两份 DOCX 预读文件及 SharePoint `Evidence Request Tracker`交叉核对；超过 1,300 chars 使用 **Open in Word**，表格使用 **Open in Excel**。
若要展示录制，请在该会议中手动开启 Recording（录制）或启用 automatic recording，并核实录制作为 Presenter 可正常打开且播放；否则在演示中省略录制，并确认共享文件均可供 Presenter 访问。会议结束且 recap artifacts 已就绪后，在 New Outlook 或 Outlook 网页版中打开 Outlook Calendar 中的**同一场过去事件**，查看 **Meeting Recap in Outlook Calendar**，确认会议摘要、转录、录制及共享文件链接。官方排除范围包括 non-Teams meetings、ad-hoc calls、Teams channel meetings 和 M365 Group calendars。

4. **Formal minutes、deck、Planner sync 与 email：**检查阶段 2 的 Word minutes，或在会议后使用 `@Facilitator` 运行 **Prompt 28**，生成 formal Word Meeting Minutes `[GA]` 或 executive PowerPoint deck `[Public Preview]`。接受 Notes task sync 到 Planner `[Public Preview]`。在 `Recap` → `Share` → `Share to email` `[GA]` 中演示 Outlook recap email draft，然后 **Save draft only — do not send**。

**仅供参考的 Recap variants**

- **Audio recap `[Public Preview]`：**面向最多 8 场排定会议的播客式摘要，存储于 OneDrive 60 天。
- **Video recap `[GA]`：**需要至少 10 分钟且已录制并已转录的会议。
- **不保存转录的 Intelligent recap：**仅供参考；使用 **Allow Copilot and Facilitator = Only during the meeting**，且不保存 recording/transcript。此设置不同于本演示的 **During and after the meeting** 设置。
- **Meeting memory `[Preview / TAP]`：**仅供参考；提及前请先核实租户访问权限。

<details>
<summary><strong>核对示例 — 可选 A Ground Truth</strong></summary>

**Meridian 与贷款**

- Meridian Retail Group Pte. Ltd.；独立收盘前信贷贷款审阅，2026-12-08 至 2026-12-15；18 Dec 2026 Pre-Close Credit Committee。
- Revolving Working Capital Facility：全额 SGD 25.0M，尚未 cleared 或 approved。
- Adjusted eligible borrowing base 为 SGD 17.8M；附条件的 60 天 bridge 为 SGD 18.0M（比 base 高 SGD 0.2M）；SGD 7.0M held；bridge 未 approved/ready，held release 属于另行决策。

**Flash YTD 与 covenants**

- Revenue SGD 144.6M（+19.4%）、PBT SGD 5.1M（-27.8%）、Inventory SGD 28.9M（+41.2%）、Trade Receivables SGD 13.5M（+64.3%）。
- ICR `3.2x → 2.4x` 对照 `2.75x` soft trigger。
- Current Ratio `1.31x → 1.19x` 对照 `1.25x` minimum。
- DSO `58 → 63 days` 对照 `60-day` maximum。

**Top 5 与 ER matrix**

- Exact Top 5 exposure：SGD 2,074,750：
  - PCJ-2612-01：SGD 1,250,000
  - PCJ-2612-02 V0006 OldTech：SGD 450,000
  - PCJ-2612-03A/B V0007 Harbour Legal：SGD 200,000
  - PCJ-2612-04：SGD 99,900
  - PCJ-2612-05A-C V0001 Pacific Freight：SGD 74,850
- ER-01：Open — Lidia Holloway — email deadline `17 Dec 2026, 17:00 SGT` 与 SharePoint tracker `18 Dec 2026, 12:00 SGT` 冲突；由 Lee Gu 仲裁。
- ER-02：Partial — Isaiah Langer — `17 Dec 2026, 15:00 SGT`；口头保证未经核实，缺少 GRN/procurement chain。
- ER-03：Open — Lidia Holloway — `17 Dec 2026, 17:00 SGT`；需提供 board disclosure 与 rate benchmark。
- ER-04：Blocked — Unassigned — `18 Dec 2026, 09:00 SGT`；SGD 6.4M inventory haircuts 需要 ageing 与已签署的 MY/TH count sheets。
- ER-05：Open — Unassigned — due TBD；Harbour Legal 正式发票、service-period mapping、scope 与 approvals。
- ER-06：Partial — Diego Siciliani — `17 Dec 2026, 12:00 SGT`；`FIN_POST_SG02` 已确认出现在 4/7/11 Dec night batches；named-operator attribution 与 remediation boundary 尚未解决。

请将每项会议或 Copilot 输出与 SharePoint `Evidence Request Tracker` 人工逐项核对。不得将 conditional bridge 或 unresolved gate 转换为 approval 或 held-tranche release。

</details>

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

当主动 Insights 不可用或未建立索引时，直接在事件上使用 **Copilot Chat prep** 作为**回退方案**。仅对该回退方案使用提示词 #29。Chat 回退不能证明主动 Calendar Insights 卡片可以正常工作。
