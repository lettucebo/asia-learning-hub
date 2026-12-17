**语言：** [English (Primary)](../../instructor-guide.md) · **简体中文** · [繁體中文](../zh-TW/instructor-guide.md) · [日本語](../ja/instructor-guide.md) · [한국어](../ko/instructor-guide.md)

[概览](./README.md) · [实验指南](./lab.md) · [提示词包](./prompt-pack.md) · **讲师指南** · [数据预览](./data-preview.md)

# 讲师指南

## 课程前

- 确信每位学员拥有 M365 Copilot 许可证。
- 确信 New Outlook 或 Outlook 网页版及 Teams 均可使用，并确认主讲人能够打开 Meridian Credit & Audit Workspace。
- 核实两份 SharePoint DOCX 资产、三份提供的工作簿、`Evidence Request Tracker` 和 `Credit Committee Decision Log`。
- 确信四条 Outlook 邮件串包含 18 封邮件，并确认收入冲回邮件串显示预期的 `Summary by Copilot` 引用。
- 课程前运行[提示词包](./prompt-pack.md)中的一条提示词，并保留成功的 Copilot 结果作为备用。
- 排练 ER-01 截止时间冲突、五个异常组及全额续贷与过渡桥的措辞。
- 在主 52 分钟流程中保持所有发送、发布及会议邀请操作禁用。多位参与者的邮件回复及会议邀请（阶段 2、3A、3B 和 3C 时间槽搜索）仅限 Save draft / preview；切勿发送给共享演示账号。
- 个人 0-attendee 日历区块（3C Focus Time 和 3D Auto-Reschedule 测试）仅保存到 Presenter 自己的主要日历，不发送邀请；课程后可删除测试区块。
- Calendar Instructions（3D）停在 Copilot 确认卡；切勿点击 Approve；Settings 仅读。授课前请确认租户已开放该功能。
- 对于可选 A 和可选 C，请预检私人、已安排的 Teams 演示会议及即将举行的会议，仅使用经授权的 non-shared demo identities（Organizer 和 Attendees）；切勿重新使用包含共享演示账号的会议。
- 对于可选 C，请核实 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings，并准备一场已安排且已预检的即将举行的 1:1 或内容丰富的演示会议。

## 建议的 52 分钟演示流程

| 时间 | 时长 | 阶段 | 重点 |
| --- | --- | --- | --- |
| 0–6 分钟 | 6 分钟 | 准备 | 欢迎、Meridian 收盘前故事、Outlook/Teams/SharePoint 访问检查及 7 部分提示公式。 |
| 6–14 分钟 | 8 分钟 | 阶段 1 | 收入冲回的 Summary by Copilot、18 封邮件分流及前五大/ER-01 Ground Truth。 |
| 14–24 分钟 | 10 分钟 | 阶段 2 | 使用 `/` 引用执行简报草拟回复，并使用 Coaching by Copilot 教练刻意生硬的草稿。 |
| 24–34 分钟 | 10 分钟 | 阶段 3 | 3A meeting draft 加所选的 3B–3D 日历议程、Focus Time、时间槽及自动化亮点。 |
| 34–44 分钟 | 10 分钟 | 阶段 4 | 在 `Audit-and-Exceptions` 和 `Collateral-and-IT-Controls` 中选择 Catch-Up 讨论；引用审计。 |
| 44–52 分钟 | 8 分钟 | 阶段 5 | 在 `General` 中重写并调整杂乱说明；保留未发送基线。 |

可选 A、B 和 C 位于 52 分钟核心流程外。不要让它们超出核心流程。
可选 A 是独立的 15–20 分钟 3 阶段模块（会议前/会议中/会议后）；课程前应预处理一份同租户 Recap，并预先生成 Word minutes。

## Meridian 收盘前故事 — 1 分钟脚本

> Meridian Retail Group Pte. Ltd. 是一家虚构的区域零售商，在新加坡、马来西亚和泰国拥有 18 家门店、一个电子商务平台及三个配送中心。我们正在为 12 月 18 日委员会准备独立的收盘前信贷审阅。
>
> 12 月初闪报 YTD 显示收入 SGD 144.6M（+19.4%）、PBT SGD 5.1M（-27.8%）、库存 SGD 28.9M（+41.2%）及贸易应收款 SGD 13.5M（+64.3%）。PCJ-2612-01 已将 ICR 从 3.2x 降至低于 2.75x 软触发点的 2.4x；流动比率为低于 1.25x 的 1.19x，DSO 为高于 60 的 63 天。
>
> 五个异常组合计 SGD 2,074,750。调整后合格借款基数为 SGD 17.8M，SGD 25.0M 全额贷款尚未获批。我们准备的立场是附条件的 60 天 SGD 18.0M 过渡桥，并保留 SGD 7.0M 暂不释放；过渡桥上限比调整后基数高 SGD 0.2M。今天我们将使用 Copilot 揭示、引用并区分证据——而不是批准贷款。

## 需讲解的词汇

- **Pre-close** — 在最终年终收盘数据锁定之前的审阅期。
- **Cut-off** — 决定收入或费用项目应归属于哪个期间的时间边界。
- **ICR** — Interest Coverage Ratio；基线与调整敏感度必须保持可见。
- **Adjusted eligible borrowing base** — 扣除排除项及提前比例处理后的抵押品价值。
- **Evidence gate** — 在贷款或控制结论发生变化之前，必须完成并获得认可的项目。
- **Status label** — 基于来源的分类：Confirmed、Inferred、Assumed、Conflicting 或 Unresolved。
- **Shared posting profile** — 用于过账且可能需要具名操作员归属的凭据。
- **Held tranche** — 保留不释放的容量；需等待另行委员会决策及证据关闭。

## 分阶段交付

### 准备

- **说：**这是独立收盘前审阅，不是全年的 Excel 工作簿。事实来源是 `scenario.json`；Presenter 的职责是将 Copilot 输出与确切邮件、Teams 回复及 SharePoint 项目逐一比较。
- **问：**“每个人都能打开 New Outlook 或 Outlook 网页版、Teams 及 Meridian Credit & Audit Workspace 吗？”
- **留意：**确认 presenter 没有意外修改现有账号。保持 Send/Post 禁用，并在不改变租户基线的情况下测试 Copilot 结果。

### 阶段 1 — Outlook 邮件串摘要与收件箱分流

- **说：**打开主题为 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** 的邮件串，并使用 **Summary by Copilot**。首次复核应找到 `PCJ-2612-01`，而不是泛泛的收盘摘要。然后交叉追踪四个真实主题组中的全部 18 封邮件。
- **问：**“哪些证据已确认，哪些 ER 项目仍未解决，因为邮件与跟踪清单不一致？”
- **留意：**学员必须点击编号引用。Ground Truth 为 SGD 2,074,750；ICR 3.2x→2.4x，低于 2.75x；流动比率 1.31x→1.19x，低于 1.25x；DSO 58→63，高于 60；以及 ER-01 在 17 Dec 17:00 与 18 Dec 12:00 之间的冲突。

### 阶段 2 — Outlook 草拟及 Copilot 教练

- **说：**在 **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 邮件串中使用 `/` 引用 `/Meridian_PreClose_Executive_Briefing.docx`。草稿应建议附条件考虑 SGD 18.0M 过渡桥，而不是承诺全额 SGD 25.0M 容量。
- **问：**“你要如何重写指责性说明，使它提出证据请求并保留决策边界？”
- **留意：**刻意生硬的草稿只用于演示 Tone、Reader Sentiment 和 Clarity。保留 Save-draft 状态，并核实教练后的重写包含 SGD 0.2M 借款基数差额。

### 阶段 3 — Outlook 日历与使用 Copilot 安排会议

- **说：**默认在 10 分钟内交付 3A 加 1–2 项所选的 3B–3D 亮点；只有流程已排练且稳定时，才运行完整的 3A–3D。如果选择 3D，先完成 3C，或预先创建并核实一个位于 Presenter 自己主要日历上的 0-attendee 个人 Focus Time 区块；Calendar Instructions 可以独立演示。
- **3A — Email → Meeting Draft：**从 18 Dec Credit Committee Alignment 邮件串发起。Schedule with Copilot 根据主题、参会者及邮件串内容创建 30 分钟草稿。人工核对 ER-01–06。使用 **Send 下拉箭头 → Save as draft**；切勿按 **Send**。
- **3B — Calendar Event Form：**直接在 Calendar → New event 中开始。先输入会议标题和演示参会者，因为这项信息是 Auto draft an agenda 出现的前提。打开描述中的 Copilot，选择 Auto draft an agenda，输入 `/` 选择 `/Meridian_PreClose_Executive_Briefing.docx`，细化议程并展示 tone/length 控件。选择 **Keep it** 将所选议程版本插入事件描述，或选择 **Discard**。要保留草稿，请使用 **Send 下拉箭头 → Save as draft**；切勿按 **Send**。
- **3C — Calendar 中的 Copilot Chat：**在 Presenter 自己的主要日历上预留个人 45 分钟、0-attendee 的 Focus Time，用于复核 ER-01–06。再预览 Lee Gu 与 Lidia Holloway 的 30 分钟时间槽，用于协调 ER-01 冲突；切勿发送。
- **3D — Calendar Automation：**Automatically Reschedule Events 要求先完成 3C，或预先创建并核实一个位于 Presenter 自己主要日历上的 0-attendee 个人 Focus Time 区块。在该区块上启用 Automatically Reschedule Events，并对 personal 或 1:1 范围使用 Busy/OOF 冲突处理；设置可接受日期/时间并保留 open fallback slot，先 Save，再与冲突的个人 Busy 事件对照演示移动。核实移动及 **Outlook Notifications pane** 中的记录。Calendar Instructions 可以独立演示；停在确认卡且绝不 Approve；只读检查 Settings。
- **问：**“哪些 3A–3D 操作保持在 draft/preview 状态，哪些个人日历操作仍位于 Presenter 自己的主要日历上？”
- **留意：**在声明会议责任人之前先核对 ER-01 冲突的截止时间戳。不要发送共享账号邀请，也不要为 3C/3D 个人区块添加参会者。官方 Auto-Reschedule 范围不包括 Tentative，且仅限 personal/1:1；Busy/OOF 是支持的冲突类型。

### 阶段 4 — Teams 频道 Catch-Up 与引用审计

- **说：**打开 `Audit-and-Exceptions` 第 4 条（最新），由 Lee Gu 发布（开头为 `"please reconcile all five exception groups..."`，`12 Dec 2026, 11:00 SGT`），以及 `Collateral-and-IT-Controls` 第 4 条（最新），由 Diego Siciliani 发布（`FIN_POST_SG02` ERP 访问年表，`13 Dec 2026, 09:30 SGT`；抵押品计算位于第 3 条，由 Alex Wilber 发布）。只 Catch Up 这些回复，不总结整个团队。
- **问：**“哪些已确认，哪些仍是未经核实的口头主张，哪些没有责任人？”
- **留意：**V0006 OldTech（`PCJ-2612-02`，SGD 450,000，ER-02 Partial）只有口头保证和重新启用申请，缺少完整 GRN/采购链佐证，不得据口头保证调低风险敞口。V0007 Harbour Legal（`PCJ-2612-03A/B`，SGD 200,000，ER-05 Open & Unassigned，Due TBD）缺少两张正式发票识别码、服务期间对应、委任范围及审批记录，不得结案。V0001 Pacific Freight（`PCJ-2612-05A-C`，SGD 74,850）须核查 PO/验收及是否规避双签门槛，不得仅据数据推断动机。确认共享账号 `FIN_POST_SG02` 已在 12 月 4、7、11 日夜间批次使用，但具名操作员归属及补救边界仍未解决。ER-04 和 ER-05 没有责任人。提醒学员，Teams 会将时间戳转换为本地时区，近期帖子可能只显示星期和时间（悬停在时间戳可查看完整日期），而 Outlook 显示预置时间；定位 Teams 帖子请按作者/开头，定位 Outlook 邮件请按精确主题。

### 阶段 5 — Teams Compose 重写与升级帖子

- **说：**只在 `General` 频道 Compose 框中粘贴杂乱说明。使用 Copilot Rewrite 和 Adjust → Concise/Professional，但不要发布来替换基线。
- **问：**“哪份重写保留了每笔金额和状态标签，同时避免将 Partial 或 Blocked 证据闸门转换为就绪状态？”
- **留意：**重写必须包含确切的 ER 责任人/截止日期及附条件 SGD 18.0M 过渡桥。不得使用就绪承诺或全额续贷公告。

### 可选 A — 3 阶段 Teams Meeting Copilot、Facilitator 与 Intelligent Recap（15–20 分钟）

- **说：**演示完整的排定会议流程：阶段 1 准备专用会议与 6 分钟议程，阶段 2 对比共享 Facilitator 与私有 Meeting Copilot，阶段 3 复核预处理的 Recap、Custom Summary、正式 Word minutes、Planner sync 与 email draft。保持 Stage 3 的 Outlook 草稿已保存且未发送。有关独立的 Outlook Calendar proactive Insights 演示，请参阅可选 C。
- **课程前与 Fresh-CDX 准备：**
  - 保留独立的实时路由 1 与路由 2 会议，或重置专用会议以进行全新排练。确认 Loop、Teams recording/transcription、Facilitator 与适用的 Microsoft 365 Copilot license；仅在 Planner/PowerPoint 演示时启用 Teams Public Preview。
  - 路由 1：仅邀请获批准的 Presenter/Partner test accounts，以及可选的获批准但受邀缺席账号。**Send** 邀请，分享两份预读 DOCX 文件，并确认至少一位非组织者加入，以便议程可自动提取。选择 Presenter/Partner 实际使用的语言；朗读英文脚本时选择 **English**，朗读简体中文对话时选择 **简体中文（实际口语）**。Recording/Live Transcription 至少保持启用 5.5–6 分钟，并配合计时对话；在转录中大声说出缺席账号的确切 Teams display name 2–3 次，以获得匹配的 transcript/`@` evidence。
  - 路由 2：保存仅组织者可见的排定会议；仅在使用英文脚本或随附英文 `optional-a-audio` 轨道（`recap-5m30s`/`live-90s`）时选择 **English**；零工具单人朗读后备方案若朗读简体中文路由 1 对话，则选择 **简体中文（实际口语）**。将 Allow Copilot and Facilitator = During and after the meeting、Facilitator = On、Recording/Live Transcription = on，Edge 播放时 camera off，并使用 `@Facilitator` 播种 4-topic agenda。语言不匹配会阻止 AI notes 生成。可选使用零工具后备方案：朗读路由 1 的全部 4 个脚本块，朗读时长 5.5–6 分钟，并在每段前说明讲者姓名与角色。
  - 生成 `recap-5m30s.wav/mp3`，使用 [`optional-a-audio/README.md`](../../data-files/optional-a-audio/README.md) 和 [`Start-TeamsAudioWindow.ps1`](../../data-files/optional-a-audio/Start-TeamsAudioWindow.ps1)；在 Live Transcription 中核实 **Meeting opening cue** 后出现 **Meeting closing cue**。课程前预处理一份同租户 Recap，并预生成 Word minutes，因为 AI summary 与 Word output 可能需要几分钟。
- **问：**“共享 teammate 应在何处为所有人行动，私有 pane 又应保留在哪个位置？”“哪些 speaker 与 timeline markers 是真实的，哪些是 synthetic single-mic attribution？”“哪些结果属于 Recap/model claim，哪些 owner/status/date 是 SharePoint tracker 中的 Ground Truth？”
- **Watch-for coaching：**
  - **Facilitator vs Copilot：**Facilitator 在 Chat/Loop Notes 中共享，可发起公开 agenda/Q&A/tasks；Meeting Copilot 为私有、以 catch-up 为导向，并可导出到 Word/Excel。仅 Teams 桌面应用提供弹出窗口；路由 2A 在 Teams 网页版/Edge 中使用右侧内嵌面板，不使用弹出窗口。Meeting 与 Recap Copilot 使用转录/聊天范围，不直接读取共享 DOCX/SharePoint 文件；在会议聊天中分享文件不会把其内容加入这些面板。
  - **Route markers：**路由 1 的多人账号会创建真实且彼此不同的 Speakers bars 与 personalized `@` markers；路由 2只有一个 synthetic microphone speaker，因此 notes 须以 spoken name/role cues（而非 speaker identity）驱动。个性化 `@` marker 要求转录中的口语姓名与参会者的 Teams display name 匹配，并需要录制或转录。
  - **Recap limits：**`Meet now` 不支持 Facilitator；`live-90s` 是持续 1 分钟的私有-Copilot 后备方案，低于 5 分钟 AI-summary 下限。Intelligent Recap 的 AI summary（AI notes 与后续任务）要求会议在受支持语言中转录至少 5 分钟。本演示同时启用 Recording + Live Transcription，以便完整 Recap 包含视频播放、Speakers bars、Topics & Chapters，以及录制/转录至少 10 分钟会议可用的 Video recap。不得声称 `Meet now` 永远无法支持基于转录的 Intelligent Recap。
  - **Outlook Calendar Recap：**授课前启用 Recording（录制），并确认共享文件均可供 Presenter 访问。会议结束且 recap artifacts 已就绪后，在 New Outlook 或 Outlook 网页版中打开 Outlook Calendar 中的**同一场过去事件**，查看 **Meeting Recap in Outlook Calendar**，包括会议摘要、转录、录制及共享文件链接。官方排除范围包括非 Teams 会议、临时通话、Teams 频道会议及 M365 Group 日历。
  - **GA vs Preview：**明确指出 `[GA]` 包含 recording/transcription、agenda/timers、Live Loop Notes、shared Q&A、absent mentions 与 Word；`[Public Preview]` 包含 Planner task sync 与 PowerPoint；Teams Mobile/Rooms、Verbal Phishing Protection、MCP 与租户开关均保持为 reference items。
  - **Deprecation：**明确说明通过 `@Facilitator` 生成 Loop **file** 的功能已于 July 31, 2026 停用；实时 Loop **Notes** 保持 GA 且不受影响。
  - **Evidence boundary：**Facilitator 无法在仅组织者参会或加密 sensitivity label 下自动提取议程。Recap 可能会误分类或遗漏证据；必须依据 tracker 人工核对 ER-01–ER-06、PCJ totals、covenant values 与 facility boundaries。不要称附条件 SGD 18.0M bridge 为 ready/approved，也不要释放 SGD 7.0M；full SGD 25.0M renewal 保持 un-cleared。
### 可选 C — Outlook Calendar Meeting Prep（`Prepare for your meeting with Copilot`）

- **前置条件：**使用 Presenter 可访问的已安排且已预检的即将举行的 1:1 或内容丰富的演示会议。预检 Organizer 和 Attendees，确保仅使用经授权的 non-shared demo identities；切勿重新使用包含共享演示账号的会议。切勿向共享演示账号发送邀请；未发送的草稿不会触发 Insights。授课前，请核实 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings。
- **说：**在 New Outlook 或 Outlook 网页版中打开已安排的会议事件，并检查顶部的 **Prepare for this meeting** Insights 卡片。
- **留意：**覆盖 Overview、Tasks、Actions、Recap、Topics 及相关邮件/文档。**Show more** 可展开卡片其余内容；**suggested prompt（建议提示）** 可继续在聊天中通过 Copilot 准备会议。
- **回退方案：**如果主动 Insights 不可用或未建立索引，活动事件中的直接 Copilot Chat prep（提示词 #29）是回退方案。明确说明 Chat 回退不能证明主动 Calendar Insights 卡片可以正常工作。

## Existing Tenant Note

提供的 `personas.json` 使用 `accountSource: Existing`。主讲人与学员身份已经绑定到租户；本套件不会创建或替换这些账号。

- People Card 职务可能与场景角色不同。应将场景角色职责及提供的显示名称/别名提示作为 Ground Truth，而不是租户人员当前的职务。
- 场景角色映射：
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
- **Presenter 角色：**Presenter 在演示中担任 **Engagement Coordinator**。该角色负责协调来源及租户操作；People Card 中没有此虚构职务。
- 不要修改现有的 `profile` 或 `managerRef` 字段。现有账号保留其租户绑定，而 Presenter 遵循本套件的角色映射。

## 可选租户预置清单

仅对讲师拥有的 M365 演示租户使用此清单。

1. 使用 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)。验证分支为 `fix/clean-visible-seed-markers`；本机已验证提交为 **`9ef4c8d`**（完整 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）。推送至远端前，以此分支/SHA 为准。
2. Clone 生成器，创建 `.venv` 并同步公开运行时锁定文件：

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. 将 `config.json.example` 复制为 `config.json`。仅在进程环境中设置 `M365_DEMO_CLIENT_SECRET`。切勿提交密钥或将密钥放入 JSON。
   本地 `config.json` 须设置 `presenterUpn`、`personas.packPath`（指向本套件的 `personas.json`）及 `personas.accountMappings`（将 11 个 personaId 一一映射到现有 UPN，不重复且不映射 Presenter）；磁盘上不得已有 `bindingPath` 或 `.journal.json`。详细设置与前置条件（PowerShell 7.5+、Python 3.11+、uv、seeding app）见 generator 的 `docs/getting-started.md`。
4. 使用本套件的 [`scenario.json`](../../data-files/m365-seed/scenario.json) 和 [`personas.json`](../../data-files/m365-seed/personas.json)。如有需要，可更改 `scenario.title`（例如 `20261218-MS4018`）及 `sharepoint.sites[0].alias`；除非有意创建另一个演示，否则保留其余预置值不变。
5. 使用 Existing binding。省略 `profile` 和 `managerRef`，不得对现有租户账号进行任何更改。保留 `personas.json` 中准确的显示名称/别名映射。
6. 执行：

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   交互运行 `RunAll`；对于文档化要求的非交互调用，使用 `-ConfirmTarget "<tenantId>/<runId>"`；仅在自定义 persona pack 需要修改现有账号的 `profile` 或 `managerRef`，或采用 `Managed` 模式时才运行 `InitializePersonas`。

7. 核实后，在 Presenter UI 中打开实际 Outlook 邮件串、Teams 频道及 SharePoint 站点。授课前检查真实回读及 Copilot 引用。成功的预置日志不能证明 Copilot UI 或会议 Recap 已就绪。

## 六项复核问题与核心收获

### 六项复核问题

1. **Source：**哪些确切邮件、Teams 帖子/回复或 SharePoint 行支持此观点？
2. **Evidence：**哪份日记账、比率、截止日期或控制记录予以验证或质疑？
3. **Status：**它是 Confirmed、Inferred、Assumed、Conflicting 还是 Unresolved？
4. **Audience：**委员会需要摘要、条件，还是责任人及截止日期？
5. **Action：**下一步要求提供证据或作出何种决策，由谁负责？
6. **Professional boundary：**这是建议、附条件批准立场，还是未经支持的贷款声明？

### 核心收获

1. 复制 Copilot 摘要前，先核查完整来源。
2. 保留确切比率、日记账编号、截止日期及贷款金额。
3. 将财务风险敞口与控制闸门及抵押品闸门分开。
4. 不要将口头叙述、Partial ER 状态或 Unassigned 项目称为已确认。
5. 将 SGD 25.0M 全额续贷与附条件 SGD 18.0M 过渡桥分开。
6. 以责任人及下一步行动收尾；在关闭证据并作出另行决策前，保留剩余 SGD 7.0M 分期暂不释放。
