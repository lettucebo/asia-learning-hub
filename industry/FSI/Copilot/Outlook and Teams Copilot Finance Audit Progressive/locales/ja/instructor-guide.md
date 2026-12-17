**言語：** [English (Primary)](../../instructor-guide.md) · [简体中文](../zh-CN/instructor-guide.md) · [繁體中文](../zh-TW/instructor-guide.md) · **日本語** · [한국어](../ko/instructor-guide.md)

[概要](./README.md) · [ラボガイド](./lab.md) · [プロンプトパック](./prompt-pack.md) · **講師ガイド** · [データプレビュー](./data-preview.md)

# 講師ガイド

## セッション前

- 各受講者に M365 Copilot ライセンスが付与されていることを確認します。
- New Outlook または Outlook on the web と Teams を利用でき、発表者が Meridian Credit & Audit Workspaceを開けることを確認します。
- 2つのSharePoint DOCX資産、提供された3つのブック、`Evidence Request Tracker`、`Credit Committee Decision Log`を確認します。
- 4つのOutlookスレッドに18件のメールがあり、売上高反転スレッドに想定通りの `Summary by Copilot` 引用が表示されることを確認します。
- セッション前に[プロンプトパック](./prompt-pack.md)からプロンプトを1つ実行し、正常なCopilot結果をフォールバック用に開いたままにします。
- ER-01の期限不一致、5つの例外グループ、完全更新とブリッジ融資の表現をリハーサルします。
- メインの60分手順では、すべての送信、投稿、会議招待アクションを無効のままにします。

## 推奨する60分の進行表

| 時間 | 所要時間 | フェーズ | 重点 |
| --- | --- | --- | --- |
| 0～6分 | 6分 | 準備 | 歓迎、Meridian決算前ストーリー、Outlook／Teams／SharePointアクセス確認、7要素のプロンプト構成。 |
| 6～14分 | 8分 | Stage 1 | 売上高反転のSummary by Copilot、18通のメールトリアージ、Top 5／ER-01正解データ。 |
| 14～24分 | 10分 | Stage 2 | `/`参照エグゼクティブブリーフィング下書きと、強い表現の草稿に対するCoaching by Copilot。 |
| 24～30分 | 6分 | Stage 3 | Schedule with Copilot。30分の下書きを保存し、ER-01～06を手動で確認する。 |
| 30～40分 | 10分 | Stage 4 | `Audit-and-Exceptions`と`Collateral-and-IT-Controls`で選択したCatch-Upディスカッション、引用監査。 |
| 40～48分 | 8分 | Stage 5 | `General`で雑然としたメモを書き換えて調整し、未送信の基準を維持する。 |
| 48～60分 | 12分 | Stage 6 | Teams M365クロスアプリ統合、12月18日事前資料・アクションマトリックス、最終レビュー。 |

任意 A と B は余剰時間または持ち帰り課題として使用します。60分のコア手順を延長しないでください。

## Meridian の決算前ストーリー — 1分の台本

> Meridian Retail Group Pte. Ltd. は架空の地域小売企業で、シンガポール、マレーシア、タイに18店舗、電子商取引プラットフォーム1件、物流センター3か所を展開しています。18 Dec 2026委員会向けに、単独の決算前与信レビューを準備しています。
>
> 12月初旬のフラッシュYTDでは、売上高 SGD 144.6M（+19.4%）、税引前利益 SGD 5.1M（-27.8%）、在庫 SGD 28.9M（+41.2%）、売掛債権 SGD 13.5M（+64.3%）です。PCJ-2612-01によりICRは3.2xから2.4xへ低下し、ソフトトリガーである2.75xを下回っています。Current Ratioは1.25xを下回る1.19x、DSOは60日を超える63日です。
>
> 5つの例外グループの合計はSGD 2,074,750です。調整後適格借入ベースはSGD 17.8Mで、完全なSGD 25.0M融資枠は承認済みではありません。準備姿勢は、条件付き60日SGD 18.0Mブリッジ融資であり、SGD 7.0Mを保留します。ブリッジ融資上限は調整後ベースをSGD 0.2M上回っています。今日は融資枠を承認するためではなく、Copilotを使用して証跡を表面化し、引用し、分離します。

## 教える用語

- **Pre-close** — 年末決算の確定値がロックされる前のレビュー期間。
- **Cut-off** — 売上高または費用項目をどの期間に帰属させるかを決定する期間境界。
- **ICR** — Interest Coverage Ratio。ベースラインと調整後感応度を常に表示する比率。
- **Adjusted eligible borrowing base** — 除外項目とアドバンスレート処理を適用した後の担保価値。
- **Evidence gate** — 融資枠または統制判断を変更する前に、完了かつ受入済みである必要がある項目。
- **Status label** — ソースに基づく分類：Confirmed、Inferred、Assumed、Conflicting、Unresolved。
- **Shared posting profile** — 名義オペレーター帰属が必要になる可能性がある取引で使用される資格情報。
- **Held tranche** — 別の委員会判断と証跡完了まで解放されない融資枠。

## Stage別の進行方法

### 準備

- **説明：** これは完全なFYのExcelブックではなく、単独の決算前レビューです。正解ソースは `scenario.json`で、発表者はCopilot出力を正確なメール、Teams返信、SharePoint項目と比較します。
- **質問：** 「全員が New Outlook または Outlook on the web、Teams、Meridian Credit & Audit Workspaceを開けますか。」
- **注意：** 発表者が既存アカウントを誤って変更していないことを確認します。Send／Postを無効にしたまま、テナント基準を変更せずにCopilot結果をテストします。

### Stage 1 — Outlook スレッド要約・受信トレイトリアージ

- **説明：** 件名 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** のメールスレッドを開き、**Summary by Copilot** を使用します。最初のレビューでは一般的な決算前要約ではなく、`PCJ-2612-01` を見つける必要があります。その後、4つの実在する件名グループにわたる18通のメールを相互照合します。
- **質問：** 「どの証跡が確認済みで、メールとトラッカーが一致しないためどのER項目が未解決のままですか。」
- **注意：** 受講者は番号付き引用をクリックする必要があります。正解データはSGD 2,074,750、ICR 3.2x → 2.4x（対2.75x未達）、Current Ratio 1.31x → 1.19x（対1.25x未達）、DSO 58 → 63（対60超過）、ER-01の17 Dec 17:00対18 Dec 12:00の不一致です。

### Stage 2 — CopilotによるOutlook下書き作成・表現指導

- **説明：** **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** メールスレッドで `/` を使用し、`/Meridian_PreClose_Executive_Briefing.docx` を参照します。下書きでは完全なSGD 25.0M融資枠を約束せず、条件付きSGD 18.0Mブリッジ融資の検討を推奨します。
- **質問：** 「非難的なメモを、証跡を求めつつ判断境界を保持する表現へどう書き換えますか。」
- **注意：** 意図的に強い草稿は、Tone、Reader Sentiment、Clarityを示すためだけに使用します。下書き保存状態を維持し、指導後の書き換えにSGD 0.2Mの借入ベース差を含めて確認します。

### Stage 3 — Copilotで予定作成

- **説明：** New Outlook または Outlook on the web を使用します。12月18日の委員会調整メールスレッドから開始し、Schedule with Copilotで既存の件名と参加者を使用して30分の下書きを作成します。
- **質問：** 「正確なアジェンダは何で、ER-01～06のうちどれがOpen、Partial、Blocked、Unassignedですか。」
- **注意：** 下書き保存のみ行います。会議オーナーを示す前に、ER-01の競合する期限タイムスタンプを照合します。共有デモアカウントから招待を送信しないでください。

### Stage 4 — Teams チャンネルCatch-Up・引用監査

- **説明：** 12 Dec 2026, 11:00 SGTに投稿された `Audit-and-Exceptions` の調整ディスカッションと、13 Dec 2026, 09:30 SGTに投稿された `Collateral-and-IT-Controls` の担保／アクセスタイムラインを開きます。チーム全体ではなく、これらの返信を要約します。
- **質問：** 「何が確認済みで、どれが未検証の口頭主張で、どれに担当者がいませんか。」
- **注意：** V0006 OldTech（`PCJ-2612-02`、SGD 450,000、ER-02 Partial）は再有効化申請と口頭保証しかなく、完全なGRN／調達チェーンがないため、口頭保証でエクスポージャーを減額しません。V0007 Harbour Legal（`PCJ-2612-03A/B`、SGD 200,000、ER-05 Open & Unassigned、Due TBD）は正式請求書識別子2件、サービス期間対応、委任範囲、承認記録が不足しているため、クローズしません。V0001 Pacific Freight（`PCJ-2612-05A-C`、SGD 74,850）はPO／受領証跡と二重承認閾値回避の確認が必要ですが、データだけで動機を推定しません。共有アカウント `FIN_POST_SG02` は12月4日、7日、11日の夜間バッチで使用されたことを確認しますが、名義オペレーター帰属と是正範囲は未解決です。ER-04とER-05には担当者がありません。

### Stage 5 — Teams 作成ボックスによる書き換え・エスカレーション投稿

- **説明：** 雑然としたメモを `General` チャンネルの作成ボックスに貼り付けます。Copilot Rewrite と Adjust → Concise／Professional を使用しますが、投稿して基準を置換しません。
- **質問：** 「どの書き換えがすべての金額とステータスラベルを保持しつつ、PartialまたはBlockedの証跡ゲートを準備完了に変換しないでしょうか。」
- **注意：** 書き換えには正確なER担当者、期限、条件付きSGD 18.0Mブリッジ融資を含めます。準備完了の約束や完全更新の発表にはしません。

### Stage 6 — クロスアプリ統合・最終レビュー

- **説明：** Teams M365 Copilotチャットを使用し、4つのOutlookスレッド、3つのTeamsチャンネル、SharePoint文書、ブック、リスト全体を統合します。1つの12月18日事前資料・アクションマトリックスを作成します。
- **質問：** 「委員会判断を変える不一致はどれで、ゲートを完了させる妨げとなる担当者不在はどれですか。」
- **注意：** SGD 25.0MとSGD 18.0Mの区別、SGD 17.8MベースとSGD 0.2M差、正確なPCJ合計、両方のER-01タイムスタンプを保持します。未解決の各行に担当者、期限、次のアクションを要求します。

### 任意 A — Live Teams Meeting Copilot & Recap

- **説明：** Stage 3で作成した会議下書きを開き、Live Transcriptionを開始します。60秒の2名スクリプトを実行し、Meeting CopilotとRecapを証跡に基づく形に保ちます。カレンダーまたは会議チャット取り込みを待ちません。
- **注意：** セッション前に、テナントでTeams会議文字起こしとMeeting Copilotが許可されていることを確認します。
- **質問：** 「モデルが現在確認できることは何で、フォローアップに回すべきことは何ですか。」
- **注意：** Recapは融資枠を承認したり、証跡を検証したりしません。推奨案、条件付き承認、保留SGD 7.0Mの解放を区別する必要があります。

## 既存テナントに関する注記

提供された `personas.json`は `accountSource: Existing` を使用します。発表者と受講者のIDはテナントに既にバインドされています。このパッケージはこれらのアカウントを作成または置換しません。

- People Cardの役職名はシナリオ上の役割と異なる場合があります。テナント上の現在の役職ではなく、シナリオ上の役割責任と、提供された表示名／エイリアスのヒントを正解データとして使用します。
- シナリオの役割対応：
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
- **発表者の役割：** 発表者はデモの**Engagement Coordinator**として行動します。この役割はソースとテナントアクションを調整し、People Card上の架空の役職には属しません。
- 既存の `profile` または `managerRef`フィールドを変更しないでください。既存アカウントはテナントバインディングを維持し、発表者はパックの役割対応に従います。

## 任意テナントシードチェックリスト

講師が所有する M365 デモテナントでのみ、このチェックリストを使用します。

1. [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator) を使用します。検証ブランチは `fix/clean-visible-seed-markers`、ローカルで検証済みのコミットは **`9ef4c8d`**（完全 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）です。リモートへプッシュする前に、このブランチ／SHA を基準にしてください。
2. ジェネレーターをクローンし、`.venv`を作成し、公開ランタイムロックを同期します。

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. `config.json.example`を`config.json`にコピーします。`M365_DEMO_CLIENT_SECRET`はプロセス環境にのみ設定します。秘密情報をコミットしたり、JSONに書き込んだりしないでください。
   ローカルの `config.json` では `presenterUpn`、このパッケージの `personas.json` を指す `personas.packPath`、および 11 個の personaId を既存 UPN に重複なく、かつ Presenter を含めずマッピングする `personas.accountMappings` を設定します。ディスク上に既存の `bindingPath` または `.journal.json` がないことも確認してください。詳細な設定と前提条件（PowerShell 7.5+、Python 3.11+、uv、seeding app）は generator の `docs/getting-started.md` を参照してください。
4. このパッケージの[`scenario.json`](../../data-files/m365-seed/scenario.json)と[`personas.json`](../../data-files/m365-seed/personas.json)を使用します。必要に応じて`scenario.title`（例：`20261218-MS4018`）と`sharepoint.sites[0].alias`を変更し、別デモを意図的に作成しない限り、残りのシード値は変更しません。
5. 既存のbindingを使用します。`profile`と`managerRef`を省略し、既存テナントアカウントを変更しないでください。`personas.json`の正確な表示名／エイリアス対応を保持します。
6. 実行します。

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   `RunAll` は対話的に実行するか、文書化された非対話呼び出しには `-ConfirmTarget "<tenantId>/<runId>"` を使用します。カスタム persona pack で既存アカウントの `profile` または `managerRef` を変更する場合、または `Managed` モードを使用する場合のみ `InitializePersonas` を実行します。

7. 検証後、Presenter UIで実際のOutlookスレッド、Teamsチャンネル、SharePointサイトを開きます。講義前に実際の再読込とCopilot引用を確認します。シードの成功は、Copilot UIまたは会議Recapの準備完了を証明しません。

## 6つのレビュー質問とまとめ

### 6つのレビュー質問

1. **Source:** この点を裏付ける正確なメール、Teams投稿／返信、SharePoint行はどれか。
2. **Evidence:** どの仕訳、比率、期限、統制記録が検証または異議を示すか。
3. **Status:** Confirmed、Inferred、Assumed、Conflicting、Unresolvedのどれか。
4. **Audience:** 委員会には結論見出し、条件、担当者と期限のどれが必要か。
5. **Action:** 次に求める証跡または判断は何で、誰が担当するか。
6. **Professional boundary:** 推奨案、条件付き承認の立場、裏付けのない融資枠主張のどれか。

### まとめ

1. Copilot要約をコピーする前に、ソース全体を確認する。
2. 正確な比率、仕訳ID、期限、融資額を保持する。
3. 財務エクスポージャーと統制・担保ゲートを分離する。
4. 口頭説明、PartialなER状態、担当者不在をConfirmedと呼ばない。
5. SGD 25.0Mの更新を、条件付きSGD 18.0Mブリッジ融資と分ける。
6. 担当者と次のアクションで締め、完了と別の判断まで残りのSGD 7.0Mトランシェを保留する。
