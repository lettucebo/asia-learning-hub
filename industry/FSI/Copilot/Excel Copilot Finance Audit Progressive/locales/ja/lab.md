**言語：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · [繁體中文](../zh-TW/lab.md) · **日本語** · [한국어](../ko/lab.md)

[概要](./README.md) · **ラボガイド** · [プロンプトパック](./prompt-pack.md) · [講師ガイド](./instructor-guide.md)

# 段階的な Excel Copilot 財務監査ラボ

| ラボ項目 | 内容 |
| --- | --- |
| 所要時間 | メイン手順 **60 分** |
| メインブック | [04_Audit_Analytics.xlsx をダウンロード](../../data-files/04_Audit_Analytics.xlsx) — Stage 1 ～ 6 では、この **1 つのブック**を使用 |
| 対象 | 実践的な財務・監査デモを進行する MTT |
| 研修ライセンス | 架空のデモデータ。研修用途に限定 |

> [!WARNING]
> このラボに登場するすべての組織、人、取引、結論は架空のものです。実際の監査、税務、財務上の判断ではなく、思考プロセスのデモに使用してください。

## 準備

1. [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) をダウンロードして **OneDrive** にアップロードし、Excel for the web で開きます。**Allow editing** と **AutoSave** をオンにしてください。
2. **`Trainer_Answer_Key` は Stage 6 まで閉じたままにします**。メイン手順はすべてこのブック内で完結します。
3. **7 要素のプロンプト構成**を使用します：`[役割] として振る舞ってください。/[ファイル] を使って [タスク] を行ってください。[重要事項] に重点を置いてください。[形式] で回答してください。[長さ／トーン／対象読者] を保ってください。各ポイントの出所を示してください。`
4. **3 つの習慣**を各段階に組み込みます：**ワークシートを確認する · すべての主張を出所までたどる · 発表前に検証する**。

> [!NOTE]
> [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx) は、**任意演習 B まで不要です**。メイン手順では開かないでください。

## Stage 1 — ブックを理解する

**デモ／ウォームアップ · `General_Ledger`**

```text
General_Ledger テーブルについて、新任の監査チームメンバー向けに、日付範囲、合計行数、Source と Entity の内訳、負の金額やテキスト形式のタイムスタンプなどのデータ上の注意点を、5 つの箇条書きで要約してください。
```

**フォローアップ**

```text
このテーブルのどの列を確認すれば、通常とは異なる Manual 仕訳を特定できますか。また、このブック内のどのワークシートに参照データがありますか。Trainer_Answer_Key は開いたり参照したりしないでください。
```

<details>
<summary><strong>確認例 — Stage 1 の正解データ（メインプロンプトとフォローアップ）</strong></summary>

**メインプロンプト**

- **期間と行数：** 時系列順の **3,600** 行（**2026-01-01** ～ **2026-12-31**）。
- **Source：** `POS` **1,510** 件、`E-commerce` **1,000** 件、`ERP` **770** 件、`Manual` **320** 件。
- **Entity：** `SG` **1,607** 件（`SGD`）、`MY` **1,133** 件（`MYR`）、`TH` **860** 件（`THB`）。
- **金額と時刻：** `Local Amount` はすでに `SGD` に換算されており、正の値 **2,256** 行、負の値 **1,344** 行。範囲は **-1,250,000 ～ 450,000**。`Posting Time` はテキスト形式で保存され、範囲は **08:00 ～ 23:48**。
- **データ上の注意点：** **2,345** 行で `Vendor ID` が空欄、**427** 行で `Document Date` が `Posting Date` より前、**1** 行で `Reversal = Yes`（`JRN-003600`）。

**フォローアップ**

- **異常な Manual 仕訳を特定するのに役立つ列：** `Source`（`Manual` をフィルター）、`Local Amount`（高額、負の値、丸め金額、しきい値直下の値）、`Prepared By` と `Approved By`（自己承認）、`Posting Time`（深夜の転記）、`Posting Date` と `Document Date`（年度末の集中やさかのぼり転記）、`Vendor ID`（`Vendors` と照合）、`Currency` と `FX Rate`（為替レートの外れ値）、`Reversal`（クレジットの逆仕訳）、`Description`（文脈）。
- **参照ワークシート（`Trainer_Answer_Key` を除く）：** `Chart_of_Accounts`（**15**）、`Vendors`（**25**）、`Employees`（**16**）、`Expenses`（**450**）、`Budget_vs_Actual`（**12 months**）。`Audit_Findings` は参加者が使用する空の出力シートであり、参照データシートではありません。

</details>

## Stage 2 — 基本編集：強調表示、フィルター、並べ替え

**デモ／ウォームアップ · `General_Ledger`**

```text
Local Amount のセルのうち、10,000 を超える値、または -10,000 未満の値を、薄い赤の塗りつぶしと濃い赤の文字色で強調表示してください。
```

**フォローアップ**

```text
Source = Manual のみが表示されるようにテーブルをフィルターし、Local Amount を降順（大きい順）に並べ替えてください。その後、正の値で上位 3 件の Manual 仕訳と、符号付き最小の Local Amount（最も小さい負の値）の Manual 仕訳を一覧にしてください。
```

<details>
<summary><strong>確認例 — Stage 2 の正解データ（メインプロンプトとフォローアップ）</strong></summary>

**メインプロンプト**

- **強調表示された行：** 条件に該当するのは合計 **230 行**（正の値 **214** 行 + 負の値 **16** 行）。既存の **列 N の Data Bars は維持**。
- **説明できる高額例：** 通常業務で説明できる高額例には、`JRN-003060`（**SGD 112,640.50**、改修工事）、`JRN-001799`（**SGD 94,320.85**、在庫入荷）、`JRN-002963`（**-84,250.30**、11.11 セール）、`JRN-003158`（**-68,420.55**、Black Friday）がある。
- **主な異常：** `JRN-003574`（**450,000**）、`JRN-003364` と `JRN-003365`（各 **100,000**）、`JRN-003514`（**99,900**）、`JRN-002551`（**86,100**）、`JRN-003600`（**-1,250,000**）。
- **負の分岐チェック：** **-10,000 未満**の条件も残すことが重要。残さないと `JRN-003600` を見落とす。

**フォローアップ**

- **フィルターと並べ替え後の Manual 仕訳：** `Source = Manual` では **320 行**を抽出。降順に並べると、正の値の上位 3 件は `JRN-003574`（**450,000**）、`JRN-003364`（**100,000**）、`JRN-003365`（**100,000**）。符号付き最小の Local Amount（最も小さい負の値）は `JRN-003600`（**-1,250,000**）。

</details>

> [!IMPORTANT]
> Stage 2 の終了時に **すべてのフィルターをクリア**し、Stage 3 の前に `Journal ID` の並べ替えを **A→Z** に戻してください。

## Stage 3 — 数式フラグと数式の説明

**ハンズオン · `General_Ledger`**

```text
Prepared By と Approved By が一致する場合に Yes と表示する Self_Approved 列と、Posting Time が 20:00 より後の場合に Yes と表示する Late_Posting 列を追加してください。
```

**フォローアップ 1**

```text
Self_Approved と Late_Posting の両方が Yes となる Manual 仕訳は何件ありますか。Journal ID、Description、Local Amount とともに一覧にしてください。
```

**フォローアップ 2**

```text
GeneralLedgerTable のアクティブなフィルターをすべてクリアし、テーブルの末尾に 2 列の数式列を次の順序で追加してください：(1) Account_Category 列を追加し、XLOOKUP を使って各行の Account を Chart_of_Accounts の AccountsTable[Account] と照合して AccountsTable[Category] を返します（一致しない場合は "Unknown"）。(2) Review_Tier 列を追加し、IFS、AND、OR、ABS、WEEKDAY を使って各行を分類します。Self_Approved = Yes、または (Source = Manual かつ Account_Category = Revenue)、または (Source = Manual かつ Late_Posting = Yes かつ ABS(Local Amount) >= 50,000) の場合は "High"；それ以外の行で Source = Manual AND (ABS(Local Amount) >= 50,000 OR (ABS(Local Amount) >= 10,000 AND (Late_Posting = Yes OR WEEKDAY(Posting Date, 2) >= 6))) を満たす場合は "Medium"；それ以外は "Low" とします。次に、Review_Tier ごとの全テーブルの行数をチャットに報告してください（ピボットテーブルは作成しません）。
```

**フォローアップ 3**

```text
Late_Posting、Account_Category、Review_Tier の数式をステップごとに説明してください。XLOOKUP、IFS の最初に一致した条件の優先、ネストされた AND/OR のグループ化、ABS、WEEKDAY、Posting Time の比較がどのように連携するかを含めます。次に、Posting Time が 20:00 のテキストの場合（例：JRN-001658）の返り値をたどって検証し、JRN-003600、JRN-002551、JRN-000266、JRN-003060 の正確な結果も確認してください。
```

<details>
<summary><strong>確認例 — Stage 3 の正解データ（メインプロンプトとフォローアップ）</strong></summary>

**メインプロンプト**

- **`Self_Approved = Yes`：** **2 行** — `JRN-003005`（`E007`、**SGD 18,420**、`10:05`）と `JRN-003514`（`E001`、**SGD 99,900**、`22:55`）。
- **`Late_Posting = Yes`（`> 20:00`）：** 全 Source 合計 **165 行**（うち **51 Manual** 行）。
- **代替数式：** テキスト形式の時刻比較で問題が発生する場合は、テーブルで次の代替数式を使用します：`=IF(TIMEVALUE([@[Posting Time]])>TIME(20,0,0),"Yes","No")`。

**フォローアップ 1**

- **Manual + 自己承認 + 遅い時間の転記：** **1 行** — `JRN-003514`、`Expedited year-end cross-border distribution charter - Inv MEL-261231`、**SGD 99,900**。

**フォローアップ 2**

- **`Account_Category`（`XLOOKUP`）：** 全 **3,600 行**に一致し（`Unknown = 0`）、6 カテゴリに分類される（`Asset` 1,360、`Revenue` 1,159、`Operating expense` 709、`Liability` 188、`COGS` 134、`Non-cash expense` 50）。
- **`Review_Tier` の全テーブル件数：** **High = 6**、**Medium = 24**、**Low = 3,570**（このデータセットでは `>` と `>=` の件数は同じ）。**High の 6 行**は `JRN-003005`、`JRN-003364`、`JRN-003365`、`JRN-003514`、`JRN-003574`、`JRN-003600`。
- **トリアージ範囲（Stage 6 Top 5 ランキングではない）：** `Review_Tier` は **最終的な Stage 6 Top 5 ランキングではなく、初期トリアージフラグ**です。たとえば `JRN-003005` は自己承認のため `High` ですが Top 5 に含まれません。一方、`JRN-003533` ～ `JRN-003535` は個別に `Medium` ですが、Stage 5 では合わせて SGD 74,850 の分割支払パターンとしてグループ化します。
- **検証済み代替数式：**
  - **`Account_Category`：** `=XLOOKUP([@Account],AccountsTable[Account],AccountsTable[Category],"Unknown")`
  - **`Review_Tier`：** `=IFS(OR([@Self_Approved]="Yes",AND([@Source]="Manual",[@Account_Category]="Revenue"),AND([@Source]="Manual",[@Late_Posting]="Yes",ABS([@[Local Amount]])>=50000)),"High",AND([@Source]="Manual",OR(ABS([@[Local Amount]])>=50000,AND(ABS([@[Local Amount]])>=10000,OR([@Late_Posting]="Yes",WEEKDAY([@[Posting Date]],2)>=6)))),"Medium",TRUE,"Low")`

**フォローアップ 3**

- **`20:00` の境界値チェック：** 条件は厳密な `>` 比較（`TIME(20,0,0)` と `TIMEVALUE` によるテキスト時刻の解析）であるため、ちょうど `20:00` は **No** を返す必要があります — `JRN-001658`（Manual）、`JRN-000974`（POS）、`JRN-002152`（E-commerce）。
- **代表 5 行のトレース検証：**
  - `JRN-001658`（`Manual`、Tue `20:00`、`Account 2200`、`-4,825.45`）→ `Late_Posting = No`、`Account_Category = Liability`、`Review_Tier = Low`（厳密な `> 20:00` 境界）。
  - `JRN-003600`（`Manual`、Thu `23:48`、`Account 4010`、`-1,250,000`）→ `Account_Category = Revenue`、`Review_Tier = High`（ワークシートをまたぐ `XLOOKUP` により `4010` → `Revenue`。`Manual + Revenue` と `Manual + Late_Posting = Yes + ABS >= 50,000` の両方で一致し、`IFS` の最初の `TRUE` 分岐が `High`）。
  - `JRN-002551`（`Manual`、Wed `18:20`、`Account 1300`、`86,100`）→ `Account_Category = Asset`、`Review_Tier = Medium`（自己承認でもなく、`Revenue`でもなく、`Late_Posting = No`であるため `High` をスキップし、Manual の大口 `>= 50,000` に該当して `Medium`）。
  - `JRN-000266`（`Manual`、Sat `2026-01-31` `17:29`、`Document Date` Thu `2026-01-29`、`Account 2200`、`-11,267.51`）→ `Late_Posting = No`、`Account_Category = Liability`、`Review_Tier = Medium`（負の金額に対する `ABS()` と、`Posting Date` に対する `WEEKDAY([@[Posting Date]],2)=6` を証明。`ABS()` を省略するか `Document Date` を使用すると、誤って `Low` に分類される）。
  - `JRN-003060`（`ERP`、Fri `16:12`、`Account 6500`、`112,640.50`）→ `Account_Category = Operating expense`、`Review_Tier = Low`（`Source = Manual` に限定することで、通常の高額 `ERP` 仕訳が除外されることを証明）。

</details>

> [!IMPORTANT]
> 各確認の合間と Stage 4 に進む前に、**すべてのフィルターをクリア**してください。

## Stage 4 — パターンを可視化：ピボットテーブルとグラフ

**ハンズオン · `General_Ledger` → 新規ワークシート**

```text
GeneralLedgerTable から新しいワークシート上にピボットテーブルを作成し、Posting Date を Month 単位でグループ化して行に配置し、Source を列に配置し、値として Count of Journal ID と Sum of Local Amount の両方を表示してください。
```

**フォローアップ**

```text
Manual 仕訳の月別 Count を示すグラフを作成し、ピボットテーブルで最も際立つ月を説明してください。
```

<details>
<summary><strong>確認例 — Stage 4 の正解データ（メインプロンプトとフォローアップ）</strong></summary>

**メインプロンプト**

ピボットテーブルは **3,600 行**を対象とし、`Sum of Local Amount` の正味額は **SGD 5,706,104.51**。

| Source | Net Local Amount (SGD) |
| --- | ---: |
| ERP | 4,556,828.47 |
| Manual | 632,797.87 |
| POS | 402,629.61 |
| E-commerce | 113,848.56 |

**フォローアップ**

**12 月が明確に突出：**

- **仕訳件数の急増：** 仕訳は合計 **410** 件。うち **58 件が Manual 仕訳**で、1 月～ 11 月の各月 **22 ～ 25 件**の 2 倍以上。
- **Manual のマイナス正味額：** 12 月は **Manual の正味額がマイナスとなる唯一の月**であり、1 月～ 11 月の **+14,050.83 ～ +205,729.04** に対して **-211,052.53**。
- **全 Source への影響：** この影響により、全 Source の 12 月の正味額は年間で最も低い **+239,890.55** となる。
- **監査上のポイント：** `-1,250,000` が大きな借方と相殺されるため、通期の Manual 正味額 **SGD 632,797.87** は、総絶対額 **SGD 4,064,780.99**（正味額の 6 倍超）を隠している。
- **任意の比較：** `Budget_vs_Actual` ワークシートには、FY2026 の実績売上高 **SGD 151.8M**、実績営業費用 **SGD 39.6M**、作成済みの月次 **Revenue Budget vs Actual** グラフがある。

</details>

## Stage 5 — 例外を探索し、ベンダーを確認する

**ハンズオン · `General_Ledger` → `Unusual_Journal_Review` + `Vendors`**

1. **`General_Ledger`** に戻り、**`GeneralLedgerTable`** 内をクリックします。

```text
GeneralLedgerTable で次のいずれかの異常パターンに該当する仕訳を見つけてください：同じ Posting Date に同じ Vendor ID へ計上された同じ Local Amount、Local Amount が SGD 24,000 以上 SGD 25,000 未満の仕訳、または 12 月の SGD 1,000 の整数倍（負の金額を含む）の Manual 仕訳。Unusual_Journal_Review という新しいワークシートを作成し（General_Ledger は変更しないでください）、該当する Journal ID ごとに 1 行で、Journal ID、Posting Date、Vendor ID、Source、Local Amount、Description、異常と考えられる理由を一覧表示してください。
```

**フォローアップ**

```text
Unusual_Journal_Review ワークシートを更新してください（General_Ledger は変更しないでください）。Vendors ワークシートの VendorsTable と GeneralLedgerTable を照合し、Status = Dormant または Related Party = Yes のベンダーに関連付けられた未記載の仕訳があれば Unusual_Journal_Review に追記してください（Journal ID が重複しないようにしてください）。次に Unusual_Journal_Review で、Vendor ID に対して VendorsTable を参照する XLOOKUP のライブ数式で Vendor_Status と Related_Party を追加し（Vendor ID が空白または一致しない場合は "" を返す）、さらに IF と OR を使って Vendor_Status = "Dormant" または Related_Party = "Yes" の場合に "Yes"、それ以外は "No" を返す Vendor_Flag 列を追加してください。最後に、フラグが付いた Vendor ID ごとの合計行数をチャットで報告してください。
```

<details>
<summary><strong>確認例 — Stage 5 の正解データ（メインプロンプトとフォローアップ）</strong></summary>

**メインプロンプト**

- **同じベンダー、同日、同額：** `JRN-003364` と `JRN-003365` は、どちらも **2026-12-15** の **SGD 100,000** で `V0007 Harbour Legal` 向け（合計 **200,000**）、時刻はそれぞれ `23:01` と `23:03`。さらに、**2026-12-28** の `V0001` 向け `JRN-003533` ～ `JRN-003535`（各 **SGD 24,950**）も確認する。
- **SGD 25,000 をわずかに下回る金額：** `JRN-003533` ～ `JRN-003535` は、`V0001 Pacific Freight Solutions` に対する **3 件**の遅い時間帯の仕訳で、**2026-12-28**、各 **24,950**、合計 **SGD 74,850**、`21:10` ～ `21:14`。一方、**2026-05-14** の `V0019` 向け **SGD 24,485.60** の単発で問題のない通常 ERP 請求書 `JRN-001198` と比較する。しきい値直下の単独金額だけでは、分割支払パターンとはいえない。
- **12 月の丸め金額の Manual 仕訳：** **58 件中 4 件** — `JRN-003364` **100,000**、`JRN-003365` **100,000**、`JRN-003574` **450,000**、`JRN-003600` **-1,250,000**。
- **出力シート：** `Unusual_Journal_Review` に重複なしの **8 データ行**を出力し（`Journal ID` ごとに 1 行：`JRN-001198`、`JRN-003364`、`JRN-003365`、`JRN-003533` ～ `JRN-003535`、`JRN-003574`、`JRN-003600`）、`General_Ledger` は変更しないままにする。

**フォローアップ**

- **関連当事者ベンダー（`V0005`）：** `V0005 Meridian Executive Logistics` は `Related Party = Yes` で **11 行**。その内訳は、**25K 未満**の通常 ERP 請求書 10 件に加え、**25K 超**の異常 1 件として `JRN-003514`（**SGD 99,900**）。
- **休眠ベンダー（`V0006`）：** `V0006 OldTech Supplies` は `Status = Dormant` で **3 行**。1 月／2 月の旧取引精算を示す **3.5K 未満**の小額 2 件に加え、**25K 超**の異常 1 件として `JRN-003574`（**SGD 450,000**）。
- **シート状態：** フォローアップで不足していた **13 行**のベンダー行が `JRN-003574` を重複させずに追記され、`Unusual_Journal_Review` は合計 **21 データ行（重複なし）**（`Vendor_Flag = "Yes"` が **14 行**、`"No"` が **7 行**）になる。`Vendor_Status`・`Related_Party`（`XLOOKUP`）と `Vendor_Flag`（`IF`／`OR`）がライブ数式で入り、`Vendor ID` が空白の `JRN-003600` は `#N/A` なしで `"No"`、`General_Ledger` は変更されていない。

> Copilot が誤って `General_Ledger` を編集した場合は元に戻す。行が漏れている場合は、`GeneralLedgerTable` と `VendorsTable` を再照合して `Status = Dormant` または `Related Party = Yes` の行（`V0005` 11 行、`V0006` 3 行）から未記載の `Journal ID` を重複なく `Unusual_Journal_Review` に追記し、空白・不一致時に `""` を返す `XLOOKUP` で `Vendor_Status`・`Related_Party` を、`IF(OR(...),"Yes","No")` で `Vendor_Flag` を検証してください。

</details>

## Stage 6 — 上位 5 件を優先順位付けし、レビューする

**ハンズオン · `Unusual_Journal_Review` / `General_Ledger` → `Audit_Findings` → `Trainer_Answer_Key`**

```text
優先度順に上位 5 件の例外を要約し、Journal ID、金額、異常と考えられる理由、取得すべき証跡を示してください。検証済みの Stage 4 ～ 5 の例外証跡に基づいて順位付けし（重複や分割支払などの関連する仕訳をグループ化）、Review_Tier だけで順位付けしないでください。
```

検証した上位 5 件を `Audit_Findings` にコピーしてから、`Trainer_Answer_Key` を開き、差異を比較して説明してください。

<details>
<summary><strong>上位 5 件の回答キー</strong></summary>

| 優先度 | Journal ID(s) | Exposure (SGD) | キューの先頭になる理由 | 最初に取得すべき証跡 |
| ---: | --- | ---: | --- | --- |
| 1 | `JRN-003600` | 1,250,000 | 最も大きな貸方取消（`Local Amount` `-1,250,000`） | 取消の根拠、承認履歴、元の転記 |
| 2 | `JRN-003574` | 450,000 | 休眠ベンダー（`V0006`）に関連する大口の Manual 仕訳 | 契約書、請求書、支払確認、承認、ベンダー再開の記録 |
| 3 | `JRN-003364 / JRN-003365` | 200,000 | 同一日に `V0007` へ計上された重複の可能性があるペア | 両方の請求書、サービス提供証跡、支払ステータス、重複チェック |
| 4 | `JRN-003514` | 99,900 | 夜間（22:55）に記帳され、作成者と承認者が同一（自己承認）の関連当事者（`V0005`）向け Manual 仕訳 | 関連当事者取引の承認、契約書、価格根拠、支払証跡 |
| 5 | `JRN-003533 to JRN-003535` | 74,850 | SGD 25,000 をわずかに下回る同一ベンダーの Manual 仕訳 3 件 | 発注書、請求書、合算承認、支払確認 |

_注：`Exposure (SGD)` は `Trainer_Answer_Key` と一致させるため絶対額で表示しています。一方、`General_Ledger!N3604` では `JRN-003600` を符号付き貸方 `-1,250,000` として保持しています。_

`Trainer_Answer_Key` には、`JRN-002551`（`General_Ledger` 上の `THB` `FX Rate` 外れ値：`0.041` 対 `0.039`、差額 `SGD 4,200`）と、**任意演習 A：Expenses** で抽出される `EXP-00383 / EXP-00384` も記載されています。

</details>

### 6 つのレビュー質問

| 観点 | 発表前に確認する質問 |
| --- | --- |
| **Source** | どのブック、ワークシート、テーブル、行がこの主張を裏付けるか。 |
| **Evidence** | 何という独立した証跡がこの主張を確認または反証できるか。 |
| **Status** | 検証済みか、作業中の例外か、まだ未検証か。 |
| **Audience** | 誰がこの所見を必要とし、どの程度の詳細が必要か。 |
| **Action** | 次に、誰から、いつまでに何を取得すべきか。 |
| **Professional boundary** | 結論がデータの範囲内にとどまり、資格のない意見を示唆していないか。 |

### 本日の学習内容

| Stage | 実務上の成果 |
| --- | --- |
| 1 | ブックを要約し、出所となるワークシートを把握する。 |
| 2 | 既存の書式を失わずに強調表示、フィルター、並べ替えを行う。 |
| 3 | 簡易および複数関数の数式フラグ（`XLOOKUP`、`IFS`、`AND`/`OR`、`ABS`、`WEEKDAY`）を追加し、境界ケースをテストして数式ロジックを説明する。 |
| 4 | ピボットテーブルとグラフで月次パターンを可視化する。 |
| 5 | 例外パターンを分析し、ベンダーステータスを付加する。 |
| 6 | 所見を優先順位付けし、必要な証跡を記録し、差異をレビューする。 |

---

> [!NOTE]
> **任意演習 — 時間がない場合は省略してください。** 各演習は独立しています。

## 任意演習 A — Expenses の重複

同じ [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) ブックの `Expenses` ワークシートと `ExpensesTable` を使用します。

```text
ExpensesTable で重複する請求と、Approver が Employee ID と一致する請求（自己承認フラグ）を検出してください。
```

<details>
<summary><strong>確認例 — 任意演習 A の正解データ</strong></summary>

- **450** 件の多通貨請求：`SGD` **285** 件、`THB` **88** 件、`MYR` **77** 件。
- Status：`Paid` **344** 件、`Approved` **67** 件、`Submitted` **39** 件。
- **28** 件は領収書がなく、**18** 件が自己承認フラグ（`Approver = Employee ID`）に該当（そのうち **3** 件 — `EXP-00383` を含む — は、完了した承認ではなく `Submitted` のまま）。
- **1 組の重複：** `EXP-00383`（`Receipt = No`、自己承認フラグ `E007`、`Submitted`）と `EXP-00384`（`Receipt = Yes`、承認者 `E001`、`Approved`）。どちらも **2026-11-15**、従業員 `E007`、ベンダー `V0008`、**SGD 18,420** で、`JRN-003005` と同じホテルイベント。

> [!IMPORTANT]
> 経費のペアと `JRN-003005` は、同じ 1 つのホテルイベントとして扱い、上位 5 件の合計で二重計上しないでください。

</details>

## 任意演習 B — 法人税レビュー（2 つ目のブック）

`04_Audit_Analytics.xlsx` のメイン手順は完了です。[05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx) を **OneDrive** にアップロードし、**Allow editing** と **AutoSave** をオンにして開きます。

> [!WARNING]
> このブックは、架空の簡略化された研修上の前提を使用しています。これは**税務助言ではなく**、いかなる結論も税務上の意見として示してはいけません。

### Prompt 1 — `Tax_Adjustments`

```text
監査シニアとして回答してください。Tax_Adjustments ワークシートで、Evidence Status が Provided ではない項目を一覧にし、まだ必要な証跡と、各項目が記載されている行を示してください。これらは研修用の前提であり、税務助言ではないと明記してください。
```

<details>
<summary><strong>確認例 — 証跡不足項目</strong></summary>

**10 件の調整のうち 5 件**に `Provided` の証跡がありません。Copilot が返したワークシートの行参照を保持してください。

- `CA`：`Draft only`、**-980,000**。
- `ENT`：`Incomplete`、**+155,000**。
- `RPF`：`Missing`、調整額 **0**、会計上の金額 **640,000**。
- `PROV`：`Incomplete`、**+440,000**。
- `RD`：`Incomplete`、**-300,000**。

</details>

### 手動トレース — `Tax_Computation`（プロンプトなし）

ブックの計算を手動でたどります。

`5,500,000` PBT + `-145,000` の純調整額 = `5,355,000` × `17%` = `910,350` − `75,000` の研修用税額控除 = **`835,350`**（**`15.19%` 実効税率**）。

> [!NOTE]
> `Assumptions` に示す寄附金の `2.5` 倍上限と `20%` の CA 率は、この研修ブックの数式では**適用されません**。

### Prompt 2 — `Review_Summary`

```text
監査シニアとして回答してください。Review_Summary で各領域について結論と次のアクションの案を作成し、まだ必要な証跡を特定してください。税務上の意見は示さず、これらは研修用の前提であることを明記してください。
```

<details>
<summary><strong>確認例 — レビュー結論</strong></summary>

- `Review_Summary` には、あらかじめ設定された **4 つの領域**がある。各領域について、結論、次のアクション、まだ必要な証跡を具体的に示す。
- 結論は事実に基づき、架空ブックの前提の範囲内にとどめる。
- このブックの **640,000 の関連当事者手数料**は、`04_Audit_Analytics.xlsx` の **99,900** とは別の項目。合算または置き換えをしない。

</details>
