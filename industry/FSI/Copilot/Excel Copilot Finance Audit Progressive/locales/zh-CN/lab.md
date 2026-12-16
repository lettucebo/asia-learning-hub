**语言：** [English (Primary)](../../lab.md) · **简体中文** · [繁體中文](../zh-TW/lab.md) · [日本語](../ja/lab.md) · [한국어](../ko/lab.md)

[概览](./README.md) · **实验指南** · [提示词包](./prompt-pack.md) · [讲师指南](./instructor-guide.md)

# 渐进式 Excel Copilot 财务审计实验

| 实验项 | 内容 |
| --- | --- |
| 时长 | 主线 **60 分钟** |
| 主工作簿 | [下载 04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) — 阶段 1–6 全程使用**同一份工作簿** |
| 受众 | 引导实际财务与审计演示的 MTT |
| 训练许可 | 虚构演示数据；仅供训练使用 |

> [!WARNING]
> 本实验中的所有组织、人员、交易和结论均为虚构内容。这些文件仅用于演示推理过程，不得作为真实审计、税务或财务决策的依据。

## 准备

1. 下载 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx)，上传至 **OneDrive**，然后在 Excel 网页版中打开，并开启 **Allow editing** 和 **AutoSave**。
2. 在**阶段 6 之前保持 `Trainer_Answer_Key` 关闭**。主线全程在此工作簿内完成。
3. 使用 **7 部分提示词公式**：`Act as [role]. [Task] using /[file]. Focus on [what matters]. Give me [format]. Keep it [length / tone / audience]. Show where each point comes from.`
4. 将**三项习惯**融入每一步：**检查工作表 · 将每项判断追溯到来源 · 呈现前先核实**。

> [!NOTE]
> **直到可选延伸 B 才需要** [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx)。主线期间请勿打开。

## 阶段 1 — 理解工作簿

**演示/热身 · `General_Ledger`**

```text
用 5 个要点为一名新的审计团队成员总结 General_Ledger 表：日期范围、总行数、按 Source 和 Entity 分类，以及负数金额或文本时间戳等数据异常。
```

**跟进**

```text
在 General_Ledger 中，哪些列可帮助我们识别异常的 Manual 日记账？此工作簿中的哪些其他工作表包含参考数据？请勿打开或读取 Trainer_Answer_Key。
```

<details>
<summary><strong>核对示例 — 阶段 1 标准结果（主提示词与跟进）</strong></summary>

**主提示词**

- **日期范围与行数：** 按时间顺序排列的 **3,600** 行，范围为 **2026-01-01** 至 **2026-12-31**。
- **Source：** `POS` **1,510**；`E-commerce` **1,000**；`ERP` **770**；`Manual` **320**。
- **Entity：** `SG` **1,607**（`SGD`）；`MY` **1,133**（`MYR`）；`TH` **860**（`THB`）。
- **金额与时间戳：** `Local Amount` 已换算为 `SGD`，包含 **2,256 个正数**和 **1,344 个负数**，范围为 **-1,250,000 至 450,000**；`Posting Time` 以文本形式存储，范围为 **08:00 至 23:48**。
- **数据异常：** **2,345** 行的 `Vendor ID` 为空；**427** 行的 `Document Date` 早于 `Posting Date`；**1** 行的 `Reversal = Yes`（`JRN-003600`）。

**跟进**

- **识别异常 Manual 日记账的列：** `Source`（筛选 `Manual`）、`Local Amount`（大额、负数、整数或略低于阈值的值）、`Prepared By` 和 `Approved By`（自我批准）、`Posting Time`（延迟过账）、`Posting Date` 和 `Document Date`（年末集中或倒签）、`Vendor ID`（与 `Vendors` 交叉核对）、`Currency` 和 `FX Rate`（FX 异常值）、`Reversal`（贷项冲回）以及 `Description`（上下文）。
- **参考工作表（不包括 `Trainer_Answer_Key`）：** `Chart_of_Accounts`（**15**）、`Vendors`（**25**）、`Employees`（**16**）、`Expenses`（**450**）和 `Budget_vs_Actual`（**12 个月**）；`Audit_Findings` 是参与者的空白输出工作表（并非参考数据工作表）。

</details>

## 阶段 2 — 基础编辑：突出显示、筛选与排序

**演示/热身 · `General_Ledger`**

```text
在 General_Ledger 中，将 Local Amount 大于 10,000 或小于 -10,000 的单元格突出显示，使用浅红色填充和深红色文字。
```

**跟进**

```text
筛选 General_Ledger，仅显示 Source = Manual，并按 Local Amount 从大到小排序。然后列出金额最大的 3 条正数 Manual 条目以及金额最小（负数绝对值最大）的 Manual 条目。
```

<details>
<summary><strong>核对示例 — 阶段 2 标准结果（主提示词与跟进）</strong></summary>

**主提示词**

- **突出显示的行：** 该规则共突出显示 **230 行：214 个正数 + 16 个负数**。原有 **N 列上的 Data Bars 保持不变**。
- **合理的大额示例：** `JRN-003060`（**SGD 112,640.50**，装修）、`JRN-001799`（**SGD 94,320.85**，库存收货）、`JRN-002963`（**-84,250.30**，11.11 销售）和 `JRN-003158`（**-68,420.55**，Black Friday）。
- **主要异常：** `JRN-003574`（**450,000**）、`JRN-003364` 和 `JRN-003365`（各 **100,000**）、`JRN-003514`（**99,900**）、`JRN-002551`（**86,100**）和 `JRN-003600`（**-1,250,000**）。
- **负数分支检查：** 必须保留**小于 -10,000**这一分支，否则规则会漏掉 `JRN-003600`。

**跟进**

- **筛选并排序后的 Manual 条目：** `Source = Manual` 返回 **320 行**。按降序排列时，前三个正数条目为 `JRN-003574`（**450,000**）、`JRN-003364`（**100,000**）和 `JRN-003365`（**100,000**）；负数绝对值最大的是 `JRN-003600`（**-1,250,000**）。

</details>

> [!IMPORTANT]
> 结束阶段 2 时选择 **Clear all filters**，并将 `Journal ID` 恢复为 **A→Z**，然后再进入阶段 3。

## 阶段 3 — 公式标记与公式说明

**实操 · `General_Ledger`**

```text
在 General_Ledger 中添加一个名为 Self_Approved 的列，当 Prepared By 等于 Approved By 时显示 Yes；再添加一个名为 Late_Posting 的列，当 Posting Time 晚于 20:00 时显示 Yes。
```

**跟进 1**

```text
General_Ledger 中有多少笔 Manual 日记账同时满足 Self_Approved = Yes 和 Late_Posting = Yes？请列出它们的 Journal ID、Description 和 Local Amount。
```

**跟进 2**

```text
清除 GeneralLedgerTable 上的所有活动筛选，然后按顺序在表末尾添加两个公式列：（1）添加 Account_Category 列，使用 XLOOKUP 将本行 Account 与 Chart_of_Accounts 工作表中 AccountsTable[Account] 匹配，并返回 AccountsTable[Category]（未匹配时默认返回 "Unknown"）；（2）添加 Review_Tier 列，使用 IFS、AND、OR、ABS 和 WEEKDAY 对每行分类：若满足 Self_Approved = Yes，或（Source = Manual 且 Account_Category = Revenue），或（Source = Manual 且 Late_Posting = Yes 且 ABS(Local Amount) >= 50,000），则标记为 "High"；其余行若满足 Source = Manual AND (ABS(Local Amount) >= 50,000 OR (ABS(Local Amount) >= 10,000 AND (Late_Posting = Yes OR WEEKDAY(Posting Date, 2) >= 6)))，则标记为 "Medium"；其他情况标记为 "Low"。然后在聊天中报告每个 Review_Tier 的完整表格行数（不要创建数据透视表）。
```

**跟进 3**

```text
逐步解释 Late_Posting、Account_Category 和 Review_Tier 中的公式，包括 XLOOKUP、IFS 的首次匹配顺序、嵌套的 AND/OR 分组、ABS、WEEKDAY 与 Posting Time 比较如何协同工作。然后追溯并核实 Posting Time 为等于 20:00 的文本（例如 JRN-001658）时它们返回什么，并追溯 JRN-003600、JRN-002551、JRN-000266 和 JRN-003060 的精确输出。
```

<details>
<summary><strong>核对示例 — 阶段 3 标准结果（主提示词与跟进）</strong></summary>

**主提示词**

- **`Self_Approved = Yes`：** **2 行** — `JRN-003005`（`E007`，**SGD 18,420**，`10:05`）和 `JRN-003514`（`E001`，**SGD 99,900**，`22:55`）。
- **`Late_Posting = Yes`（`> 20:00`）：** 所有来源合计 **165 行**，其中包含 **51 行 Manual**。
- **备用公式：** 如果文本时间比较异常，请在表中使用此备用公式：`=IF(TIMEVALUE([@[Posting Time]])>TIME(20,0,0),"Yes","No")`。

**跟进 1**

- **Manual + 自我批准 + 延迟过账：** **1 行** — `JRN-003514`、`Expedited year-end cross-border distribution charter - Inv MEL-261231`、**SGD 99,900**。

**跟进 2**

- **`Account_Category`（`XLOOKUP`）：** 匹配全部 **3,600 行**（`Unknown = 0`），分为 6 个类别（`Asset` 1,360；`Revenue` 1,159；`Operating expense` 709；`Liability` 188；`COGS` 134；`Non-cash expense` 50）。
- **`Review_Tier` 全表行数：** **High = 6**、**Medium = 24**、**Low = 3,570**（此数据集中 `>` 与 `>=` 得到相同计数）。**6 个 High 行**为 `JRN-003005`、`JRN-003364`、`JRN-003365`、`JRN-003514`、`JRN-003574` 和 `JRN-003600`。
- **初筛范围说明（非阶段 6 前 5 名排序）：** `Review_Tier` 是**初始分诊标记，而不是阶段 6 最终的前 5 项排序**——例如，`JRN-003005` 因自我批准而为 `High`，但不在前 5 项中；而 `JRN-003533`–`JRN-003535` 单独为 `Medium`，直到阶段 5 将它们组合为合计 SGD 74,850 的拆分付款模式。
- **已核实的备用公式：**
  - **`Account_Category`：** `=XLOOKUP([@Account],AccountsTable[Account],AccountsTable[Category],"Unknown")`
  - **`Review_Tier`：** `=IFS(OR([@Self_Approved]="Yes",AND([@Source]="Manual",[@Account_Category]="Revenue"),AND([@Source]="Manual",[@Late_Posting]="Yes",ABS([@[Local Amount]])>=50000)),"High",AND([@Source]="Manual",OR(ABS([@[Local Amount]])>=50000,AND(ABS([@[Local Amount]])>=10000,OR([@Late_Posting]="Yes",WEEKDAY([@[Posting Date]],2)>=6)))),"Medium",TRUE,"Low")`

**跟进 3**

- **恰好为 `20:00` 的边界检查：** 严格的 `>` 比较（通过 `TIMEVALUE` 解析文本时间戳并与 `TIME(20,0,0)` 比较）意味着恰好为 `20:00` 时返回 **No** — `JRN-001658`（Manual）、`JRN-000974`（POS）和 `JRN-002152`（E-commerce）。
- **5 个代表行追溯验证：**
  - `JRN-001658`（`Manual`，周二 `20:00`，`Account 2200`，`-4,825.45`）→ `Late_Posting = No`，`Account_Category = Liability`，`Review_Tier = Low`（严格的 `> 20:00` 边界）。
  - `JRN-003600`（`Manual`，周四 `23:48`，`Account 4010`，`-1,250,000`）→ `Account_Category = Revenue`，`Review_Tier = High`（跨工作表 `XLOOKUP` 将 `4010` → `Revenue`；`IFS` 的第一个 `TRUE` 分支通过 `Manual + Revenue` 与 `Manual + Late + ABS >= 50,000` 同时匹配到 `High`）。
  - `JRN-002551`（`Manual`，周三 `18:20`，`Account 1300`，`86,100`）→ `Account_Category = Asset`，`Review_Tier = Medium`（因未满足自我批准、非 `Revenue` 且未延迟过账而跳过 `High`；符合 `Medium` 中 `Manual` 且大额 `>= 50,000` 的条件）。
  - `JRN-000266`（`Manual`，周六 `2026-01-31` `17:29`，`Document Date` 周四 `2026-01-29`，`Account 2200`，`-11,267.51`）→ `Late_Posting = No`，`Account_Category = Liability`，`Review_Tier = Medium`（验证负数金额的 `ABS()` 和在 `Posting Date` 上使用 `WEEKDAY([@[Posting Date]],2)=6`；省略 `ABS()` 或使用 `Document Date` 会将其误分类为 `Low`）。
  - `JRN-003060`（`ERP`，周五 `16:12`，`Account 6500`，`112,640.50`）→ `Account_Category = Operating expense`，`Review_Tier = Low`（验证限定 `Source = Manual` 可排除例行的高额 `ERP` 行）。

</details>

> [!IMPORTANT]
> 每次检查之间及进入阶段 4 前，请执行 **Clear all filters**。

## 阶段 4 — 可视化模式：数据透视表与图表

**实操 · `General_Ledger` → 新工作表**

```text
基于 General_Ledger 的 GeneralLedgerTable，在新工作表上创建一个 PivotTable，将 Posting Date 按 Month 分组作为行，将 Source 作为列，并将 Count of Journal ID 和 Sum of Local Amount 作为值。
```

**跟进**

```text
创建一个图表，按月显示 Manual 日记账的 Count，并说明数据透视表中哪一个月最为突出。
```

<details>
<summary><strong>核对示例 — 阶段 4 标准结果（主提示词与跟进）</strong></summary>

**主提示词**

该数据透视表覆盖 **3,600 行**，`Sum of Local Amount` 净额为 **SGD 5,706,104.51**。

| Source | Net Local Amount (SGD) |
| --- | ---: |
| ERP | 4,556,828.47 |
| Manual | 632,797.87 |
| POS | 402,629.61 |
| E-commerce | 113,848.56 |

**跟进**

**12 月表现尤为突出：**

- **数量激增：** 合计 **410** 笔日记账，其中 **58 笔 Manual 日记账** — 是 1 月至 11 月每月 **22–25 笔 Manual 日记账**的两倍以上。
- **负数 Manual 净额：** 12 月是**唯一 Manual 净额为负的月份**，为 **-211,052.53**；1 月至 11 月为 **+14,050.83 至 +205,729.04**。
- **全来源影响：** 这使所有来源的 12 月净额降至全年最低，为 **+239,890.55**。
- **审计提示：** 全年 Manual 净额 **SGD 632,797.87** 掩盖了 **SGD 4,064,780.99** 的总绝对额（超过净额的 6 倍），因为 `-1,250,000` 抵销了大额借方。
- **可选比较：** `Budget_vs_Actual` 工作表显示 FY2026 实际收入 **SGD 151.8M** 和实际 opex **SGD 39.6M**，并包含预建的每月 **Revenue Budget vs Actual** 图表。

</details>

## 阶段 5 — 查找异常项并核对供应商

**实操 · `General_Ledger` → `Unusual_Journal_Review` + `Vendors`**

1. 切换回 **`General_Ledger`**，并在 **`GeneralLedgerTable`** 中单击。

```text
在 GeneralLedgerTable 中找出符合任一异常模式的日记账：在同一 Posting Date 向同一 Vendor ID 过入相同 Local Amount、Local Amount 从 SGD 24,000（含）起且低于 SGD 25,000，或 12 月金额为 SGD 1,000 整数倍（含负数）的 Manual 日记账。请创建一个名为 Unusual_Journal_Review 的新工作表（不要修改 General_Ledger），每个匹配的 Journal ID 占一行，列出 Journal ID、Posting Date、Vendor ID、Source、Local Amount、Description 及异常原因。
```

**跟进**

```text
更新 Unusual_Journal_Review 工作表（不要修改 General_Ledger）：对照 Vendors 工作表中的 VendorsTable 检查 GeneralLedgerTable，找出尚未列入且与 Status = Dormant 或 Related Party = Yes 供应商相关的其余日记账，并将其追加到 Unusual_Journal_Review（避免重复 Journal ID）。然后在 Unusual_Journal_Review 上添加实时公式列：使用 XLOOKUP 按 Vendor ID 查询 VendorsTable 生成 Vendor_Status 和 Related_Party（当 Vendor ID 为空或未找到时返回 ""），并使用 IF 和 OR 生成 Vendor_Flag，当 Vendor_Status = "Dormant" 或 Related_Party = "Yes" 时返回 "Yes"，否则返回 "No"。最后在聊天中按 Vendor ID 报告已标记的总行数。
```

<details>
<summary><strong>核对示例 — 阶段 5 标准结果（主提示词与跟进）</strong></summary>

**主提示词**

- **同一供应商、同一天、相同金额：** `JRN-003364` 和 `JRN-003365` 各为 **SGD 100,000**，于 **2026-12-15** 过给 `V0007 Harbour Legal`（合计 **200,000**），时间分别为 `23:01` 和 `23:03`。还要检查 **2026-12-28** 过给 `V0001` 的 `JRN-003533`–`JRN-003535`，金额各为 **SGD 24,950**。
- **略低于 SGD 25,000：** `JRN-003533` 至 `JRN-003535` 是 **2026-12-28** 过给 `V0001 Pacific Freight Solutions` 的三笔延迟条目，每笔 **24,950**，在 `21:10` 至 `21:14` 之间合计 **SGD 74,850**。将其与一次性的、合理且例行的 ERP 发票 `JRN-001198` 比较：后者于 **2026-05-14** 过给 `V0019`，金额为 **SGD 24,485.60**；仅一个低于阈值的孤立数值，本身并不构成拆单付款模式。
- **12 月金额为 SGD 1,000 整数倍（含负数）的 Manual 条目：** 58 笔中的 4 笔 — `JRN-003364` **100,000**、`JRN-003365` **100,000**、`JRN-003574` **450,000** 和 `JRN-003600` **-1,250,000**。
- **输出工作表：** 确认已在新 `Unusual_Journal_Review` 工作表中写入（**8 行不重复数据**，每个 `Journal ID` 一行：`JRN-001198`、`JRN-003364`、`JRN-003365`、`JRN-003533`–`JRN-003535`、`JRN-003574`、`JRN-003600`），且 `General_Ledger` 保持未修改。

**跟进**

- **关联方供应商（`V0005`）：** `V0005 Meridian Executive Logistics` 的 `Related Party = Yes`，共有 **11 行**：10 笔金额低于 **25K** 的例行 ERP 发票，另有 **1 笔高于 25K 的异常项**，即 `JRN-003514`，金额 **SGD 99,900**。
- **休眠供应商（`V0006`）：** `V0006 OldTech Supplies` 的 `Status = Dormant`，共有 **3 行**：1 月/2 月有 2 笔低于 **3.5K** 的小额历史清理项目，另有 **1 笔高于 25K 的异常项**，即 `JRN-003574`，金额 **SGD 450,000**。
- **工作表状态：** 跟进操作会追加其余 **13 行**供应商条目且不重复 `JRN-003574`，使 `Unusual_Journal_Review` 共计 **21 行不重复数据**（**14 行** `Vendor_Flag = "Yes"`，**7 行** `Vendor_Flag = "No"`），并包含实时 `XLOOKUP`（`Vendor_Status`、`Related_Party`）和 `IF`/`OR`（`Vendor_Flag`）公式；`Vendor ID` 为空的 `JRN-003600` 保持未标记（`"No"` 且无 `#N/A`），且 `General_Ledger` 未被修改。

> 如果 Copilot 误改了 `General_Ledger`，请先撤销；如果漏掉行，请重新对照 `VendorsTable` 检查 `GeneralLedgerTable`（`Status = Dormant` 或 `Related Party = Yes`：`V0005` 11 行、`V0006` 3 行），将缺失的 `Journal ID` 去重追加到 `Unusual_Journal_Review`，再使用兼容空值的 `XLOOKUP`（为空或未找到时返回 `""`）核对 `Vendor_Status` 和 `Related_Party`，并用 `IF(OR(...),"Yes","No")` 核对 `Vendor_Flag`。

</details>

## 阶段 6 — 对前 5 项排序并复核

**实操 · `Unusual_Journal_Review` / `General_Ledger` → `Audit_Findings` → `Trainer_Answer_Key`**

```text
按优先级总结 Unusual_Journal_Review 中我的前 5 个异常（必要时核对 General_Ledger 来源行），并列出 Journal ID、Local Amount、异常原因以及应要求补充的证据，供记录到 Audit_Findings。按已核实的阶段 4–5 异常证据排序（将重复项或拆分付款等相关条目分组），而不是仅依据 Review_Tier。
```

将已核实的前 5 项复制到 `Audit_Findings`，然后打开 `Trainer_Answer_Key` 进行比较并解释差异。

<details>
<summary><strong>前 5 项答案</strong></summary>

| 优先级 | Journal ID(s) | Exposure (SGD) | 为何排在首位 | 首先要求补充的证据 |
| ---: | --- | ---: | --- | --- |
| 1 | `JRN-003600` | 1,250,000 | 金额最大的负数贷项冲回（`Local Amount` 为 `-1,250,000`） | 冲回依据、审批轨迹和来源过账 |
| 2 | `JRN-003574` | 450,000 | 与休眠供应商（`V0006`）相关的大额 Manual 条目 | 合同、发票、付款确认、审批及供应商重新启用记录 |
| 3 | `JRN-003364 / JRN-003365` | 200,000 | 同一天过给 `V0007`、疑似重复的一对条目 | 两张发票、服务证据、付款状态和重复项检查 |
| 4 | `JRN-003514` | 99,900 | 与关联方（`V0005`）相关、延迟过账且自我批准的 Manual 日记账 | 关联方审批、合同、定价支持和付款证明 |
| 5 | `JRN-003533 to JRN-003535` | 74,850 | 三笔同一供应商的 Manual 条目，各自略低于 SGD 25,000 | 采购订单、发票、合并审批和付款确认 |

_注：`Exposure (SGD)` 显示绝对风险敞口（与 `Trainer_Answer_Key` 一致），而 `General_Ledger!N3604` 将 `JRN-003600` 存储为带符号贷项 `-1,250,000`。_

`Trainer_Answer_Key` 还列出了 `JRN-002551`（`General_Ledger` 中 `THB` 的 `FX Rate` 异常值：`0.041` 对比 `0.039`，差异 `SGD 4,200`），以及在**可选延伸 A：Expenses** 中发现的 `EXP-00383 / EXP-00384`。

</details>

### 六项复核问题

| 视角 | 呈现前需回答的问题 |
| --- | --- |
| **来源** | 哪份工作簿、工作表、表格或行支持这一点？ |
| **证据** | 哪项独立证据能够确认或质询该点？ |
| **状态** | 该项是已核实、待处理异常，还是尚未测试？ |
| **受众** | 谁需要这项发现，他们需要多详细的信息？ |
| **行动** | 下一步应向谁要求什么，并于何时完成？ |
| **专业边界** | 结论是否局限于数据，还是暗示了我们不具备资质给出的意见？ |

### 今日所学

| 阶段 | 实际成果 |
| --- | --- |
| 1 | 汇总工作簿并识别其来源工作表。 |
| 2 | 在不破坏现有格式的前提下突出显示、筛选和排序。 |
| 3 | 添加简单与多函数公式标记（`XLOOKUP`、`IFS`、`AND`/`OR`、`ABS`、`WEEKDAY`），测试边界情形并说明公式逻辑。 |
| 4 | 使用数据透视表和图表可视化每月模式。 |
| 5 | 分析异常模式并补充供应商状态。 |
| 6 | 对发现排序、记录证据需求并复核差异。 |

---

> [!NOTE]
> **可选延伸 — 时间不足时可跳过。**各延伸内容彼此独立。

## 可选延伸 A — Expenses 重复项

使用同一份 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) 工作簿和 `Expenses` 工作表。

```text
在 Expenses 的 ExpensesTable 中查找重复报销单，以及 Approver 等于 Employee ID（自我批准标记）的报销单。
```

<details>
<summary><strong>核对示例 — 可选延伸 A 标准结果</strong></summary>

- **450** 笔多币种报销：`SGD` **285**、`THB` **88** 和 `MYR` **77**。
- 状态：`Paid` **344**、`Approved` **67** 和 `Submitted` **39**。
- **28** 笔没有收据；**18** 笔触发自我批准标记（`Approver = Employee ID`；其中 **3** 笔 — 包括 `EXP-00383` — 仍为 `Submitted`，尚未完成批准）。
- **1 对重复项：**`EXP-00383`（`Receipt = No`，自我批准标记 `E007`，`Submitted`）和 `EXP-00384`（`Receipt = Yes`，由 `E001` 批准，`Approved`）。两者日期均为 **2026-11-15**，员工 `E007`，供应商 `V0008`，金额 **SGD 18,420**，对应与 `JRN-003005` 相同的酒店活动。

> [!IMPORTANT]
> 将这对费用报销及 `JRN-003005` 视为同一项关联的酒店活动；在前五项合计中不要重复计算。

</details>

## 可选延伸 B — 企业所得税复核（第二份工作簿）

主线 `04_Audit_Analytics.xlsx` 已完成。将 [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx) 上传至 **OneDrive** 并打开，同时启用 **Allow editing** 和 **AutoSave**。

> [!WARNING]
> 此工作簿使用虚构、简化的训练假设。它**不构成税务建议**，不得将任何结论表述为税务意见。

### 提示词 1 — `Tax_Adjustments`

```text
以高级审计员的身份，在 Tax_Adjustments 工作表中列出 Evidence Status 不是 Provided 的项目，并注明仍需补充的证据和对应行。说明这些是培训假设，而不是税务建议。
```

<details>
<summary><strong>核对示例 — 缺少证据的项目</strong></summary>

**10 项调整中有 5 项**缺少 `Provided` 证据。保留 Copilot 返回的工作表行号引用：

- `CA`：`Draft only`，**-980,000**。
- `ENT`：`Incomplete`，**+155,000**。
- `RPF`：`Missing`，调整额为 **0**，会计金额为 **640,000**。
- `PROV`：`Incomplete`，**+440,000**。
- `RD`：`Incomplete`，**-300,000**。

</details>

### 手动追溯 — `Tax_Computation`（无提示词）

手动追溯工作簿计算：

`5,500,000` PBT + `-145,000` 净调整 = `5,355,000` × `17%` = `910,350` − `75,000` 训练税收抵免 = **`835,350`**（实际税率 **`15.19%`**）。

> [!NOTE]
> 此训练工作簿的 `Assumptions` 中所示的 `2.5` 捐赠倍数和 `20%` CA 税率**未应用于公式**。

### 提示词 2 — `Review_Summary`

```text
以高级审计员的身份，在 Review_Summary 中为每个领域起草结论和后续行动，并明确仍需补充的证据。不提供税务意见：这些均为培训假设。
```

<details>
<summary><strong>核对示例 — 复核结论</strong></summary>

- `Review_Summary` 有 **4 个预建领域**；为每个领域给出结论、后续行动以及仍需补充的具体证据。
- 结论应基于事实并遵循虚构工作簿的假设。
- 此工作簿中的 **640,000 关联方费用**与 `04_Audit_Analytics.xlsx` 中的 **99,900** 金额不同；请勿合并或相互替换。

</details>
