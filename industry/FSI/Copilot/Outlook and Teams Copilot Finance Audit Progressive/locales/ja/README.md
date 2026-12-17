**言語：** [English (Primary)](../../README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **日本語** · [한국어](../ko/README.md)

[概要](./README.md) · [ラボガイド](./lab.md) · [プロンプトパック](./prompt-pack.md) · [講師ガイド](./instructor-guide.md) · [データプレビュー](./data-preview.md)

# Microsoft 365 Copilot を活用した Outlook & Teams — 段階的な与信・財務・監査デモ

> [!WARNING]
> このパッケージには、Meridian Retail Group Pte. Ltd. の架空の研修データを使用しています。Copilot が提案し、チームが検証します。与信、監査または法務に関する助言ではありません。

## シナリオ

これは、**2026-12-08 ～ 2026-12-15** を対象とする**単独の決算前（Pre-Close）与信枠レビュー**です。11月末までの実績に加え、2026年12月初旬のフラッシュ YTD データを使用し、**18 Dec 2026 Pre-Close Credit Committee** に提示して、**SGD 25.0M Revolving Working Capital Facility** を評価します。

この単独パッケージは、FY2026 通期の実績売上高 **SGD 151.8M**、取締役会期限 **20 Feb 2027**、仕訳 ID `JRN-*` を使用する `Excel Copilot Finance Audit Progressive` の独立した姉妹キットです。独自の 11月末までの実績と12月初旬フラッシュの基準線は、別データでありかつ内部整合性があります：売上高 **SGD 144.6M（+19.4%）**、税引前利益 **SGD 5.1M（-27.8%）**、在庫 **SGD 28.9M（+41.2%）**、売掛債権 **SGD 13.5M（+64.3%）**。例外母集団は、**2026-11-28 ～ 2026-12-11** に記帳された `PCJ-2612-01` ～ `PCJ-2612-05C` のセットです。

Meridian Retail Group Pte. Ltd. は架空の地域展開企業で、シンガポール、マレーシア、タイに18店舗、電子商取引プラットフォーム1件、物流センター3か所を展開しています。12月18日の判断では、コベナンツ比率、仕訳証跡、ベンダーおよび支払管理、ERPアクセス、在庫担保、融資枠を整合させる必要があります。

委員会向けのクロスアプリ正解データは、上位 5 件のエクスポージャー合計 **SGD 2,074,750**、ICR（インタレストカバレッジ比率）**3.2x → 2.4x**（対 **2.75x**）、Current Ratio（流動比率）**1.31x → 1.19x**（対 **1.25x**）、DSO（売掛金回転日数）**58 → 63 days**（対 **60 days**）です。ER-01 はメール上の期限が **17 Dec 2026, 17:00 SGT**、SharePoint トラッカー上の期限が **18 Dec 2026, 12:00 SGT** であり、整合が取れるまで両方を表示したままにします。

## 課題

- 与信・財務証跡が Outlook のスレッド、Teams のディスカッション、SharePoint 文書、ブック、リストに分散している。
- 高額仕訳、コベナンツ調整、統制上の例外を、証跡に基づく単一の委員会判断へ統合することが難しい。
- レビュー担当者が口頭によるエスカレーション、未完了の証跡要求、未解決の担当者を、確認済みの結論と取り違える可能性がある。
- 融資枠の表現が過度に推奨案を示す場合がある。条件付きブリッジ融資は、完全更新承認でも保留中の枠の即時解放でもない。

## メリット

- 出所と未解決期限を保持したまま、Outlook スレッドを要約・トリアージできる。
- 人によるレビューを経ることを前提に、委員会・エスカレーション向けの専門的な連絡文案を作成し、表現を指導できる。
- Teams Catch Up と引用チェックを使用し、確認済み事実、未確認の発言、担当者不在を分離できる。
- 4 つの Outlook スレッド、3 つの Teams チャンネル、提供された SharePoint 資産を、追跡可能な事前資料とアクションマトリックスへ統合できる。

## デモ手順

**準備 6分** → **Stage 1 Outlook 要約・トリアージ 8分** → **Stage 2 Outlook 下書き・Copilotによる表現指導 10分** → **Stage 3 Copilotで予定作成 6分** → **Stage 4 Teams Catch-Up・引用監査 10分** → **Stage 5 Teams 書き換え・エスカレーション投稿 8分** → **Stage 6 クロスアプリ統合・最終レビュー 12分**

### 60 分のメイン手順

操作手順は[ラボガイド](./lab.md)、コピー可能なプロンプトは[プロンプトパック](./prompt-pack.md)を参照してください。

| フェーズ | 時間 | 実演内容 |
| --- | ---: | --- |
| 準備 | 6分 | New Outlook または Outlook on the web と Teams を開き、アクセス権、提供されたソース、7要素のプロンプト構成を確認する。 |
| Stage 1 — Outlook スレッド要約・受信トレイトリアージ | 8分 | 売上高反転メールスレッドを要約し、4つのOutlookスレッドにまたがる最近の Meridian 決算前レビューメールを相互照合する。 |
| Stage 2 — CopilotによるOutlook下書き作成・表現指導 | 10分 | `/` を使ってエグゼクティブブリーフィングを参照し、委員会返信を下書きし、意図的に強い表現の草稿を指導する。 |
| Stage 3 — Copilotで予定作成 | 6分 | 与信委員会スレッドから30分の事前調整会議の下書きを保存し、参加者と証跡ゲートを手動で確認する。 |
| Stage 4 — Teams チャンネル Catch-Up・引用監査 | 10分 | 2つのTeamsチャンネルで選択した複数返信のディスカッションを開き、ワークスペース全体を要約するのではなく引用を確認する。 |
| Stage 5 — Teams 作成ボックスでの書き換え・エスカレーション投稿 | 8分 | Teams 作成ボックスで雑然としたエスカレーションメモを書き直し、基準データを変更しない。 |
| Stage 6 — クロスアプリ統合・最終レビュー | 12分 | 4つのOutlookスレッド、3つのTeamsチャンネル、提供されたSharePoint資産を統合し、委員会向け事前資料とアクションマトリックスを作成する。 |
| **合計** | **60分** | **6 + 8 + 10 + 6 + 10 + 8 + 12 = 60分。** |

## 任意拡張

### 任意 A — Teams Live Meeting Copilot & Intelligent Recap

Stage 3 の会議に、次の60秒の2名ロールスクリプトを組み合わせます。

1. **発表者：** Meeting Copilot に、これまでに議論された判断、未完了ゲート、担当者を表示するよう依頼する。
2. **パートナー：** 「確認済みの情報、未検証の情報、担当者がいない項目は何か」といったフォローアップ質問に回答する。
3. **双方：** ブリッジ融資の境界を確認する。条件付き SGD 18.0M の60日ブリッジ融資を推奨案とし、SGD 7.0M を保留し、SGD 25.0M の更新を承認済みとして表現しない。

Stage 3で作成した会議を開き、Live Transcriptionを有効にして、60秒の2名リハーサルを実施します。カレンダーまたは会議チャットの取り込みを待ちません。講師が説明する前に、テナントで Teams 会議の文字起こしと Meeting Copilot が許可されていることを確認します。

### 任意 B — 任意のセルフサービス テナントシード（`M365DataGenerator`）

これは任意です。既定のラボは既存のデモテナントを前提とします。講師が所有する M365 デモテナントをシードする場合に限り、[`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator) を使用してください。デモテナントにデータをシードしない場合は、[データプレビュー](./data-preview.md)をご利用ください。

1. ジェネレーターをクローンし、ブランチ `fix/clean-visible-seed-markers` に切り替えます。本機で検証済みのコミットは **`9ef4c8d`**（完全 SHA：`9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`）です。リモートへプッシュする前に、このブランチ／SHA を基準にしてください。
2. ローカルの仮想環境を準備します。

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. `config.json.example` をローカルの `config.json` にコピーします。プロセス環境に `M365_DEMO_CLIENT_SECRET` を設定し、秘密情報を `config.json`、ソース管理、シナリオまたは Persona パックに書き込まないでください。
   ローカルの `config.json` では `presenterUpn`、このパッケージの `personas.json` を指す `personas.packPath`、および 11 個の personaId を既存 UPN に重複なく、かつ Presenter を含めずマッピングする `personas.accountMappings` を設定します。ディスク上に既存の `bindingPath` または `.journal.json` がないことも確認してください。詳細な設定と前提条件（PowerShell 7.5+、Python 3.11+、uv、seeding app）は generator の `docs/getting-started.md` を参照してください。
4. このパッケージの `data-files/m365-seed/scenario.json` で、必要に応じて `scenario.title`（例：`20261218-MS4018`）と `sharepoint.sites[0].alias` を変更できます。講師が意図的に別シナリオを作成しない限り、提供されたすべてのデータ値とアセット参照を維持してください。
5. オフライン／ライブシーケンスを次の順序で実行します。

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   `RunAll` は対話的に実行するか、文書化された非対話呼び出しが必要な場合のみ `-ConfirmTarget "<tenantId>/<runId>"` を追加します。カスタム persona pack で既存アカウントの `profile` または `managerRef` を変更する場合、または `Managed` モードを使用する場合のみ `InitializePersonas` を実行します。

   既存の binding を使用します。Persona エントリに `profile` または `managerRef` を追加せず、既存テナントアカウントを変更または置換しないでください。実行に成功した後、Presenter UI で実際のメール、Teams、SharePoint、ブック、リストの再読込を確認します。シード結果だけでは Copilot UI の準備完了を証明できません。

## デモの成果

終了時に、発表者／チームは次を作成します。

- 上位5件の決算前例外、正確なコベナンツ比較、ER-01期限の不一致を示す引用付きOutlook受信トレイ／スレッド要約。
- 条件付き SGD 18.0M ブリッジ融資を維持し、残り SGD 7.0M を保留する、未送信の委員会返信。
- 参加者、件名、証跡ゲートを手動で確認した、保存のみの会議下書き。
- 確認済み事実、未検証の発言、担当者不在を分離する、引用監査済みのTeams Catch-Up。
- ステータスラベルと名前付き次のアクションを含む、未送信のTeamsエスカレーション要約。
- 提供されたOutlook、Teams、SharePointソースに基づく、1ページの 18 Dec Credit Committee Pre-Read & Action Matrix。

## 前提条件

- Microsoft 365 Copilot ライセンス。
- New Outlook または Outlook on the web。
- 提供されたチームとチャンネルにアクセスできる Microsoft Teams。
- Meridian Credit & Audit WorkspaceへのSharePointアクセス。
- デモテナントで表示、下書き作成、予定作成を行う発表者権限。共有アカウントを送信先または会議オーナーとして使用しないでください。

## パッケージ内のファイル

| ファイル | 用途／実際のパス |
| --- | --- |
| [`./README.md`](./README.md) | 英語版を基準とするパッケージ概要と60分メイン手順。 |
| [`./lab.md`](./lab.md) | 回答確認を含む、ステップバイステップの6段階ラボ。 |
| [`./prompt-pack.md`](./prompt-pack.md) | コピー可能なプロンプトと、明示的な下書き／投稿状態。 |
| [`./instructor-guide.md`](./instructor-guide.md) | ファシリテーション、進行表、テナントシードガイド。 |
| [`./data-preview.md`](./data-preview.md) | テナントをシードせずにデモデータと Stage 1–6 のソース資料を確認する読み取り専用プレビュー。 |
| [`../../data-files/m365-seed/scenario.json`](../../data-files/m365-seed/scenario.json) | **119.5 KB**。Outlookスレッド、Teamsメッセージ、SharePointリスト／資産、例外データの権威ソース。 |
| [`../../data-files/m365-seed/personas.json`](../../data-files/m365-seed/personas.json) | **2.5 KB**。既存Personaバインディングと表示名／エイリアスのヒント。 |
| [`../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**。エグゼクティブブリーフィングとERトラッカーソース。 |
| [`../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**。ERPアクセス、在庫、担保証跡メモ。 |
| ローカライズ済み文書（`../`） | 英語版（ルート）が主要かつ正式な権威版です。翻訳：[简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · **日本語** · [한국어](../ko/README.md)。 |

## クイックリファレンス

### 7要素のプロンプト構成

`[役割]として振る舞ってください。[ソース／スレッド／チャンネル]を使用して[タスク]を実行してください。[重要事項]に重点を置いてください。[形式]で回答してください。[長さ／トーン／対象読者]を維持してください。確認済み、推定、未解決の内容を分離してください。すべてのソース引用を示してください。`

### ステータスラベル

- `✓ Confirmed` — 確認済みのソースに直接裏付けられている。
- `≈ Inferred` — 利用可能な証跡から論理的に導き出した。
- `? Assumed` — 明示的な前提に依存している。
- `⇄ Conflicting` — ソース間で異なる方向を示している。
- `… Unresolved` — 担当者、期限または証跡項目が未完了。

### 6つのレビュー質問

1. **Source** — この点を裏付けるOutlook、Teams、SharePointの項目はどれか。
2. **Evidence** — どの仕訳、比率、文書、タイムスタンプがそれを検証するか。
3. **Status** — Confirmed、Inferred、Assumed、Conflicting、Unresolved のどれか。
4. **Audience** — 委員会、財務、監査、運営、またはリレーションシップチームのどの利用者向けか。どの程度の詳細が必要か。
5. **Action** — 次に依頼する内容、担当者、期限は何か。
6. **Professional boundary** — 推奨案、条件付きの立場、裏付けのない承認主張のどれか。
