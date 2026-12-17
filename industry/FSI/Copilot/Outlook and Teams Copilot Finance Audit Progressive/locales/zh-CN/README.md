**语言：** [English (Primary)](../../README.md) · **简体中文** · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)

[概览](./README.md) · [实验指南](./lab.md) · [提示词包](./prompt-pack.md) · [讲师指南](./instructor-guide.md) · [数据预览](./data-preview.md)

# Microsoft 365 Copilot 在 Outlook 与 Teams 中的渐进式信贷、财务与审计演示

> [!WARNING]
> 本套材料使用 Meridian Retail Group Pte. Ltd. 的虚构训练数据。Copilot 提出建议，团队负责核实。本材料不构成信贷、审计或法律建议。

## 情境

这是一个针对 **2026-12-08 至 2026-12-15** 的 **独立收盘前信贷贷款审阅**。它使用截至 11 个月的年初至今（YTD）数据及 12 月初闪报数据，供 **2026 年 12 月 18 日收盘前信用委员会**评估一笔 **SGD 25.0M 循环营运资金贷款**。

该独立套件是 `Excel Copilot Finance Audit Progressive` 的独立姊妹套件；后者使用 2026 财年全年的实际收入 **SGD 151.8M**、**2027 年 2 月 20 日**董事会截止日期及 `JRN-*` 日记账编号。此套件自身的截至 11 个月加 12 月闪报基线相互独立且内部一致：收入 **SGD 144.6M（+19.4%）**、PBT **SGD 5.1M（-27.8%）**、库存 **SGD 28.9M（+41.2%）**、贸易应收款 **SGD 13.5M（+64.3%）**。异常项目集合为在 **2026-11-28 至 2026-12-11** 期间已过账的 `PCJ-2612-01` 至 `PCJ-2612-05C`。

Meridian Retail Group Pte. Ltd. 是虚构的区域性企业：在新加坡、马来西亚和泰国经营 18 家门店、一个电子商务平台及三个配送中心。12 月 18 日的决策必须统一核对契约比率、日记账证据、供应商与付款控制、ERP 访问权限、库存抵押品及贷款容量。

跨应用的委员会 Ground Truth 是一项合计为 **SGD 2,074,750** 的前五大风险敞口；ICR 为 **3.2x → 2.4x**，对照 **2.75x**；流动比率（Current Ratio）为 **1.31x → 1.19x**，对照 **1.25x**；DSO 为 **58 → 63 天**，对照 **60 天**。ER-01 的邮件截止时间为 **17 Dec 2026, 17:00 SGT**，但 SharePoint 跟踪清单中的截止时间为 **18 Dec 2026, 12:00 SGT**；在完成核对前，两者都必须持续可见。

## 痛点

- 信贷与财务证据分散在 Outlook 邮件串、Teams讨论、SharePoint 文档、工作簿和清单中。
- 高价值日记账、契约调整及控制异常难以整合成一份有证据支撑的委员会立场。
- 审阅人员可能把口头升级、未关闭的证据请求或无主责的事项，误认为已经确认的结论。
- 贷款措辞可能夸大建议：附条件过渡桥是不等于全面续贷批准或立即释放已保留容量。

## 效益

- 在保留来源引用与未解决截止时间的同时，总结并分流 Outlook 邮件串。
- 草拟并指导专业的委员会通信及升级沟通，但不绕过人工复核。
- 展示仅保存草稿的日历草拟、个人 Focus Time、时间槽预览及日历自动化，不发送邀请或批准操作指令。
- 使用 Teams Catch Up 和引用检查，区分已确认事实、未经核实的发言及缺失的责任归属。
- 将四条 Outlook 邮件串、三个 Teams 频道及提供的 SharePoint 资产综合为可追溯的预读材料与行动矩阵。

## 演示步骤

**准备 5 分钟** → **阶段 1 Outlook 摘要与分流 8 分钟** → **阶段 2 Outlook 草拟与 Copilot 教练 9 分钟** → **阶段 3 — 使用 Copilot 安排 Outlook 日历与会议：10 分钟** → **阶段 4 Teams Catch-Up 与引用审计 10 分钟** → **阶段 5 Teams 重写与升级帖子 7 分钟** → **阶段 6 跨应用综合与最终复核 11 分钟**

### 60 分钟主线

操作步骤请参阅[实验指南](./lab.md)，可直接复制的提示词请参阅[提示词包](./prompt-pack.md)。

| 阶段 | 时间 | 展示内容 |
| --- | ---: | --- |
| 准备 | 5 分钟 | 打开 New Outlook 或 Outlook 网页版及 Teams；确认访问权限、提供的来源及 7 部分提示公式。 |
| 阶段 1 — Outlook 邮件串摘要与收件箱分流 | 8 分钟 | 总结收入冲回邮件串，然后在四条 Outlook 邮件串中交叉追踪近期所有 Meridian 收盘前复核邮件。 |
| 阶段 2 — Outlook 草拟与 Copilot 教练 | 9 分钟 | 使用 `/` 引用执行简报，草拟委员会回复，并对刻意写得生硬的草稿进行教练。 |
| 阶段 3 — 使用 Copilot 安排 Outlook 日历与会议 | 10 分钟 | 使用 3A–3D 亮点草拟仅保存的 30 分钟对齐会议、议程或个人日历操作、时间槽预览及可选自动化。 |
| 阶段 4 — Teams 频道 Catch-Up 与引用审计 | 10 分钟 | 打开两个 Teams 频道中选定的多回复讨论，并核实引用，而不是总结整个工作区。 |
| 阶段 5 — Teams Compose 重写与升级帖子 | 7 分钟 | 在 Teams Compose 框中重写杂乱的升级说明，并保持基线不变。 |
| 阶段 6 — 跨应用综合与最终复核 | 11 分钟 | 将四条 Outlook 邮件串、三个 Teams 频道及提供的 SharePoint 资产综合为委员会预读材料与行动矩阵。 |
| **合计** | **60 分钟** | **5 + 8 + 9 + 10 + 10 + 7 + 11 = 60 分钟。** |

**阶段 3 子部分：****3A** Email → Meeting Draft；**3B** Calendar Event Form 议程与 Context IQ；**3C** 个人 Focus Time 与仅预览时间槽搜索；**3D** Auto-Reschedule 与仅确认卡的 Calendar Instructions。

## 可选扩展

### 可选 A — 实时 Teams Meeting Copilot 与 Intelligent Recap

使用启用了 Live Transcription 的**另一场私人、已安排的 Teams 演示会议**。预检会议 Organizer 和所有 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。不得使用阶段 3 未发送的草稿、Teams 频道会议或临时通话。

会议时长必须**至少 5 分钟**，才可满足 Teams AI summary/Recap 阈值。

会议期间，运行 60 秒双人脚本，使用实时 **Meeting Copilot** 展示决策、未关闭闸门、责任人及下一步行动——不要在实时会议中核实 Recap。只在会议结束后核实 Recap。

会议结束且 Recap 产物已就绪后，核实 **Teams Intelligent Recap**。授课前启用 **Recording（录制）**，并确认共享文件均可供 Presenter 访问。随后在 New Outlook 或 Outlook 网页版中打开 Outlook Calendar 中的**同一场过去事件**，查看 **Meeting Recap in Outlook Calendar**，包括会议摘要、转录、Recording 和共享文件链接。官方排除范围包括非 Teams 会议、临时通话、Teams 频道会议及 M365 Group 日历。

授课前请确认租户允许 Teams 会议转录及 Meeting Copilot。

### 可选 B — 可选的自助租户预置（`M365DataGenerator`）

此为可选项。默认实验支持现有演示租户；仅当讲师打算为自有 M365 演示租户预置数据时，才使用 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)。如果不预置演示租户，可直接查看[数据预览](./data-preview.md)。

1. Clone 仓库并切换到分支 `fix/clean-visible-seed-markers`。本机已验证提交为 **`9ef4c8d`**（完整 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）。推送至远端前，以此分支/SHA 为准。
2. 准备本地虚拟环境：

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. 将 `config.json.example` 复制为本地 `config.json`。在进程环境中设置 `M365_DEMO_CLIENT_SECRET`；切勿将密钥写入 `config.json`、源代码管理或场景/Persona 包。
   本地 `config.json` 须设置 `presenterUpn`、`personas.packPath`（指向本套件的 `personas.json`）及 `personas.accountMappings`（将 11 个 personaId 一一映射到现有 UPN，不重复且不映射 Presenter）；磁盘上不得已有 `bindingPath` 或 `.journal.json`。详细设置与前置条件（PowerShell 7.5+、Python 3.11+、uv、seeding app）见 generator 的 `docs/getting-started.md`。
4. 在本套件的 `data-files/m365-seed/scenario.json` 中，可选择性重命名 `scenario.title`（例如 `20261218-MS4018`）及 `sharepoint.sites[0].alias`。除非讲师有意创建另一个独立场景，否则应保留所有提供的数据值及资产引用。
5. 按以下顺序运行离线/在线流程：

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   `RunAll` 应以交互方式运行；仅在文档化要求需要非交互调用时才添加 `-ConfirmTarget "<tenantId>/<runId>"`；仅在自定义 persona pack 需要修改现有账号的 `profile` 或 `managerRef`，或采用 `Managed` 模式时才运行 `InitializePersonas`。

   使用 Existing binding。不要向 Persona 条目添加 `profile` 或 `managerRef`，也不要修改或替换现有租户账号。运行成功后，在 Presenter UI 中核实实际邮件、Teams、SharePoint、工作簿及清单的回读；仅有预置结果不足以证明 Copilot UI 已可使用。

### 可选 C — Outlook Calendar Meeting Prep（`Prepare for your meeting with Copilot`）

前置条件：使用 Presenter 可访问的**已安排且已预检的即将举行的 1:1 或内容丰富的演示会议**。预检 Organizer 和 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。切勿向共享演示账号发送邀请；未发送的草稿不会触发 Insights。授课前，请核实 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**。

在 New Outlook 或 Outlook 网页版中打开已安排的会议事件。检查顶部的 **Prepare for this meeting** Insights 卡片，包括 Overview、Tasks、Actions、Recap、Topics 及相关邮件/文档。点击 **Show more** 可展开其余 Insights 卡片内容；选择 **suggested prompt（建议提示）** 可继续在聊天中通过 Copilot 准备会议。

回退方案：当主动 Insights 不可用或未建立索引时，可直接使用活动事件中的 Copilot Chat 准备会议（提示词 #25）。请明确标记其为**回退方案**；Chat 回退不能证明主动 Calendar Insights 卡片可以正常工作。

## 演示成果

结束时，主讲人/团队应产出：

- 带引用的 Outlook 收件箱/邮件串摘要，包含前五大收盘前异常、准确的契约比率比较及 ER-01 截止时间冲突。
- 一份未发送、经过教练的委员会回复草稿，保留附条件的 SGD 18.0M 过渡桥，并保留其余 SGD 7.0M 暂不释放。
- 一份仅保存草稿的会议或日历草稿，并人工核实参会者、主题及证据闸门；另包含个人 0-attendee Focus Time 区块、仅预览的时间槽检查，以及可选的自动重新安排或仅确认卡的 Calendar Instructions。
- 一份经过引用审计的 Teams Catch-Up，区分已确认事实、未经核实的发言及缺失责任人。
- 一份已重写但未发送的 Teams 升级摘要，包含状态标签及具名后续行动。
- 一份基于提供的 Outlook、Teams 和 SharePoint 来源的一页式 12 月 18 日信用委员会预读及行动矩阵。

## 前置条件

- Microsoft 365 Copilot 许可证。
- New Outlook 或 Outlook 网页版。
- 可访问提供的团队与频道的 Microsoft Teams。
- 可访问 Meridian Credit & Audit Workspace 的 SharePoint 权限。
- Presenter 需具备在演示租户中查看、草拟及安排会议的权限；切勿将共享账号用作发送目标或会议负责人。

## 本套件文件

| 文件 | 用途/实际路径 |
| --- | --- |
| [`./README.md`](./README.md) | 英文主版套件概览及 60 分钟主线。 |
| [`./lab.md`](./lab.md) | 分步式六阶段实验指南及答案检查。 |
| [`./prompt-pack.md`](./prompt-pack.md) | 可直接复制的提示词及明确的草稿/帖子状态。 |
| [`./instructor-guide.md`](./instructor-guide.md) | 引导、演示流程及租户预置指南。 |
| [`./data-preview.md`](./data-preview.md) | 不预置演示租户时可直接查看的只读示范数据。 |
| [`../../data-files/m365-seed/scenario.json`](../../data-files/m365-seed/scenario.json) | **119.5 KB**；权威 Outlook 邮件串、Teams 消息、SharePoint 清单/资产及异常数据。 |
| [`../../data-files/m365-seed/personas.json`](../../data-files/m365-seed/personas.json) | **2.5 KB**；Existing Persona 绑定及显示名称/别名提示。 |
| [`../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**；执行简报及 ER 跟踪来源。 |
| [`../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**；ERP 访问权限、库存及抵押品证据说明。 |
| 本地化文档（`./locales/`） | 英文（根目录）为主要版本。翻译版本：[简体中文](./README.md) · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md)。 |

## 快速参考

### 7 部分提示公式

`Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Separate confirmed, inferred and unresolved points. Show every source citation.`

### 状态标签

- `✓ Confirmed` — 由经核对来源直接支持。
- `≈ Inferred` — 根据现有证据推断得出。
- `? Assumed` — 依赖明确假设。
- `⇄ Conflicting` — 来源指向不同结论。
- `… Unresolved` — 责任人、截止日期或证据项目仍有待处理。

### 六项复核问题

1. **Source** — 哪项 Outlook、Teams 或 SharePoint 项目支持该结论？
2. **Evidence** — 哪份确切日记账、比率、文档或时间戳予以验证？
3. **Status** — 该结论是 Confirmed、Inferred、Assumed、Conflicting 还是 Unresolved？
4. **Audience** — 它将由谁使用：委员会、财务、审计、运营还是客户关系团队？
5. **Action** — 下一步要求做什么、由哪位责任人负责、截止时间为何？
6. **Professional boundary** — 这是建议、附条件立场，还是未经支持的批准声明？
