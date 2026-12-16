**语言：** [English (Primary)](../../prompt-pack.md) · **简体中文** · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · [한국어](../ko/prompt-pack.md)

# Excel Copilot 财务审计渐进式提示词包

[English（`../../prompt-pack.md`）](../../prompt-pack.md) 是主要权威版本；本文件为其简体中文翻译。

与 [README](./README.md)、[实验指南](./lab.md)和[讲师指南](./instructor-guide.md)配合使用。

## 1. 阶段 1 — 理解工作簿（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
用 5 个要点为一名新的审计团队成员总结 General_Ledger 表：日期范围、总行数、按 Source 和 Entity 分类，以及负数金额或文本时间戳等数据异常。
```

## 2. 阶段 1 — 理解工作簿（跟进）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中，哪些列可帮助我们识别异常的 Manual 日记账？此工作簿中的哪些其他工作表包含参考数据？请勿打开或读取 Trainer_Answer_Key。
```

## 3. 阶段 2 — 基础编辑：突出显示、筛选与排序（提示词）

- **位置：**`General_Ledger` — `Local Amount`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中，将 Local Amount 大于 10,000 或小于 -10,000 的单元格突出显示，使用浅红色填充和深红色文字。
```

## 4. 阶段 2 — 基础编辑：突出显示、筛选与排序（跟进）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
筛选 General_Ledger，仅显示 Source = Manual，并按 Local Amount 从大到小排序。然后列出金额最大的 3 条正数 Manual 条目以及金额最小（负数绝对值最大）的 Manual 条目。
```

- **状态：**在阶段 3 前清除筛选，并将 `Journal ID` 排序恢复为 A→Z。

## 5. 阶段 3 — 公式标记与公式说明（提示词）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 General_Ledger 中添加一个名为 Self_Approved 的列，当 Prepared By 等于 Approved By 时显示 Yes；再添加一个名为 Late_Posting 的列，当 Posting Time 晚于 20:00 时显示 Yes。
```

## 6. 阶段 3 — 公式标记与公式说明（跟进 1）

- **位置：**`General_Ledger`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
General_Ledger 中有多少笔 Manual 日记账同时满足 Self_Approved = Yes 和 Late_Posting = Yes？请列出它们的 Journal ID、Description 和 Local Amount。
```

## 7. 阶段 3 — 公式标记与公式说明（跟进 2）

- **位置：**`General_Ledger` 和 `Chart_of_Accounts`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
清除 GeneralLedgerTable 上的所有活动筛选，然后按顺序在表末尾添加两个公式列：（1）添加 Account_Category 列，使用 XLOOKUP 将本行 Account 与 Chart_of_Accounts 工作表中 AccountsTable[Account] 匹配，并返回 AccountsTable[Category]（未匹配时默认返回 "Unknown"）；（2）添加 Review_Tier 列，使用 IFS、AND、OR、ABS 和 WEEKDAY 对每行分类：若满足 Self_Approved = Yes，或（Source = Manual 且 Account_Category = Revenue），或（Source = Manual 且 Late_Posting = Yes 且 ABS(Local Amount) >= 50,000），则标记为 "High"；其余行若满足 Source = Manual AND (ABS(Local Amount) >= 50,000 OR (ABS(Local Amount) >= 10,000 AND (Late_Posting = Yes OR WEEKDAY(Posting Date, 2) >= 6)))，则标记为 "Medium"；其他情况标记为 "Low"。然后在聊天中报告每个 Review_Tier 的完整表格行数（不要创建数据透视表）。
```

## 8. 阶段 3 — 公式标记与公式说明（跟进 3）

- **位置：**`General_Ledger` — `Late_Posting`、`Account_Category` 和 `Review_Tier`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
逐步解释 Late_Posting、Account_Category 和 Review_Tier 中的公式，包括 XLOOKUP、IFS 的首次匹配顺序、嵌套的 AND/OR 分组、ABS、WEEKDAY 与 Posting Time 比较如何协同工作。然后追溯并核实 Posting Time 为等于 20:00 的文本（例如 JRN-001658）时它们返回什么，并追溯 JRN-003600、JRN-002551、JRN-000266 和 JRN-003060 的精确输出。
```

- **状态：**阶段 3 后清除筛选。

## 9. 阶段 4 — 可视化模式：数据透视表与图表（提示词）

- **位置：**`General_Ledger`；在新工作表上创建 PivotTable
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
基于 General_Ledger 的 GeneralLedgerTable，在新工作表上创建一个 PivotTable，将 Posting Date 按 Month 分组作为行，将 Source 作为列，并将 Count of Journal ID 和 Sum of Local Amount 作为值。
```

## 10. 阶段 4 — 可视化模式：数据透视表与图表（跟进）

- **位置：**新数据透视表工作表
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
创建一个图表，按月显示 Manual 日记账的 Count，并说明数据透视表中哪一个月最为突出。
```

## 11. 阶段 5 — 查找异常项并核对供应商（提示词）

- **位置：**`General_Ledger`；创建 `Unusual_Journal_Review`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **状态：**阶段 5 前切换回 `General_Ledger`。

```text
在 GeneralLedgerTable 中找出符合任一异常模式的日记账：在同一 Posting Date 向同一 Vendor ID 过入相同 Local Amount、Local Amount 从 SGD 24,000（含）起且低于 SGD 25,000，或 12 月金额为 SGD 1,000 整数倍（含负数）的 Manual 日记账。请创建一个名为 Unusual_Journal_Review 的新工作表（不要修改 General_Ledger），每个匹配的 Journal ID 占一行，列出 Journal ID、Posting Date、Vendor ID、Source、Local Amount、Description 及异常原因。
```

## 12. 阶段 5 — 查找异常项并核对供应商（跟进）

- **位置：**`Unusual_Journal_Review`（读取 `General_Ledger` 和 `Vendors`；不要修改 `General_Ledger`）
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
更新 Unusual_Journal_Review 工作表（不要修改 General_Ledger）：对照 Vendors 工作表中的 VendorsTable 检查 GeneralLedgerTable，找出尚未列入且与 Status = Dormant 或 Related Party = Yes 供应商相关的其余日记账，并将其追加到 Unusual_Journal_Review（避免重复 Journal ID）。然后在 Unusual_Journal_Review 上添加实时公式列：使用 XLOOKUP 按 Vendor ID 查询 VendorsTable 生成 Vendor_Status 和 Related_Party（当 Vendor ID 为空或未找到时返回 ""），并使用 IF 和 OR 生成 Vendor_Flag，当 Vendor_Status = "Dormant" 或 Related_Party = "Yes" 时返回 "Yes"，否则返回 "No"。最后在聊天中按 Vendor ID 报告已标记的总行数。
```

## 13. 阶段 6 — 对前 5 项排序并复核（提示词）

- **位置：**`Unusual_Journal_Review`、`General_Ledger` 和 `Audit_Findings`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
按优先级总结 Unusual_Journal_Review 中我的前 5 个异常（必要时核对 General_Ledger 来源行），并列出 Journal ID、Local Amount、异常原因以及应要求补充的证据，供记录到 Audit_Findings。按已核实的阶段 4–5 异常证据排序（将重复项或拆分付款等相关条目分组），而不是仅依据 Review_Tier。
```

- **状态：**打开 `Trainer_Answer_Key` 前，手动将前 5 项复制到 `Audit_Findings`。

## 14. 可选延伸 A — Expenses 重复项（提示词）

- **位置：**`Expenses`
- **文件：**[`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
在 Expenses 的 ExpensesTable 中查找重复报销单，以及 Approver 等于 Employee ID（自我批准标记）的报销单。
```

## 15. 可选延伸 B — 企业所得税复核：Tax_Adjustments（提示词）

- **位置：**`Tax_Adjustments`
- **文件：**[`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **状态：**仅在可选 B 时打开 `05_Corporate_Tax_Computation.xlsx`。

```text
以高级审计员的身份，在 Tax_Adjustments 工作表中列出 Evidence Status 不是 Provided 的项目，并注明仍需补充的证据和对应行。说明这些是培训假设，而不是税务建议。
```

## 16. 可选延伸 B — 企业所得税复核：Review_Summary（提示词）

- **位置：**`Review_Summary`
- **文件：**[`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
以高级审计员的身份，在 Review_Summary 中为每个领域起草结论和后续行动，并明确仍需补充的证据。不提供税务意见：这些均为培训假设。
```

- **状态：**`Tax_Computation` 需手动追溯，不提供 Copilot 提示词。

Copilot 提出建议，团队负责核实。仅用于训练，不构成审计或税务建议。
