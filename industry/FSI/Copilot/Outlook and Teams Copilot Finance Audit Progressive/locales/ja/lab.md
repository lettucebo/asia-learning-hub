**言語：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · [繁體中文](../zh-TW/lab.md) · **日本語** · [한국어](../ko/lab.md)

[概要](./README.md) · **ラボガイド** · [プロンプトパック](./prompt-pack.md) · [講師ガイド](./instructor-guide.md) · [データプレビュー](./data-preview.md)

# 段階的な Outlook & Teams Copilot 与信・財務・監査ラボ

| ラボ項目 | 内容 |
| --- | --- |
| 所要時間 | メイン手順 **60 分** |
| メインアプリケーション | New Outlook または Outlook on the web、Microsoft Teams、同じ M365 テナント内の SharePoint |
| 対象 | クロスアプリの与信、財務、監査デモを進行する MTT |
| 研修ライセンス | 架空のデモデータ。研修用途のみ |

> [!WARNING]
> このラボの組織、人、証跡要求、融資枠の判断はすべて架空のものです。この演習は、ソースに基づくレビューを示すものであり、実際の与信、監査または法務判断ではありません。

## 準備

**5分 · ワークスペース、Copilot アクセス権、7-part prompt formula**

1. 発表者と受講者が、**New Outlook または Outlook on the web** と **Microsoft Teams** で M365 Copilot にアクセスできることを確認します。
2. 提供された Meridian Credit & Audit Workspace を開きます。SharePoint ファイル、`Evidence Request Tracker`、`Credit Committee Decision Log`、3つのデータブックにアクセスできることを確認します。
3. ラボと並べて[プロンプトパック](./prompt-pack.md)を開きます。7要素のプロンプト構成を使用します：`[役割]として振る舞ってください。[ソース／スレッド／チャンネル]を使用して[タスク]を実行してください。[重要事項]に重点を置いてください。[形式]で回答してください。[長さ／トーン／対象読者]を維持してください。引用を示してください。`
4. 全体を通して3つの習慣を使用します：**正確なソースを確認する · ステータスラベルを保持する · 発表前に検証する**。

> [!IMPORTANT]
> このラボでは、意図的に未送信の下書きと未投稿の要約を使用します。
>
> - 複数参加者のメール返信と会議招待（Stage 2、3A、3B、3Cスロット検索）は、**Save draft / プレビューのみ**で、共有デモアカウントには送信しません。
> - 個人の0-attendeeカレンダーブロック（3C Focus Timeと3D Auto-Rescheduleテスト）は、発表者自身のプライマリカレンダーにのみ保存します。招待は送信せず、必要に応じて授業後にテストブロックを削除します。
> - Calendar Instructions（3D）はCopilot確認カードで停止し、**Approveをクリックしません**。Settingsは読み取り専用で確認します。

## Stage 1 — Outlook スレッド要約・受信トレイトリアージ

**8分 · 売上高反転メールスレッド → 受信トレイのクロストレース**

1. Outlookで、**Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** メールスレッドを開きます。
2. 件名が完全に一致することを確認します：**`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`**。
3. **Summary by Copilot** をクリックします。番号付き要約を実際の5通のメールと照合し、そのままコピーせず引用をクリックして確認します。

**メインプロンプト**

```text
与信アナリストとして行動してください。18 Dec 2026 Pre-Close Credit Committee向けに、Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impactメールスレッドを要約してください。メールを番号で引用し、正確な金額、比率、日付、担当者を保持してください。確認済み事実と未解決証跡を分離してください。ER-01の期限不一致やファイル要求を完了結果として扱わないでください。
```

**フォローアップ — Outlook の Copilot Chat**

**Copilot Chat in Outlook** を使用し、1つの受信トレイ表示ではなく、4つの Outlook スレッドを相互照合するよう明示します。

```text
売上高反転、ベンダー例外、担保およびERPアクセス、18 Dec 2026 Credit Committeeを扱う最近の Meridian Retail Pre-Close Reviewメール全体について、委員会向けの Top 5 Pre-Close Exposure表を作成してください。PCJ-2612-01からPCJ-2612-05C、正確なSGD金額、調整後コベナンツ指標3件、ER-01のメール対リスト期限不一致、担当者不在の注記を含めてください。ステータスラベルには Confirmed、Inferred、Assumed、Conflicting、Unresolved を使用してください。各ソースを引用してください。
```

**状態／安全確認**

- 要約は開始点として扱い、番号付きソースをすべてクリックして確認します。
- Lee Gu が統制期限を記録するまで、ER-01は Conflicting または Unresolved のままです。
- コベナンツ改善や融資枠の利用可能性を推定しないでください。

<details>
<summary><strong>確認例 — Stage 1 の正解データ</strong></summary>

- **スレッド件名：** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`。
- **クロススレッド母集団：** 18件のメッセージ。売上高カットオフ5件、ベンダー／支払例外5件、担保およびERPアクセス4件、委員会調整4件。
- **実在する4つのメール件名：**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **Top 5 決算前エクスポージャー：** **SGD 2,074,750**：
  - `PCJ-2612-01` — **SGD 1,250,000** — 売上高カットオフ反転。
  - `PCJ-2612-02` — **SGD 450,000** — 休眠ベンダー。
  - `PCJ-2612-03A` / `PCJ-2612-03B` — **SGD 200,000** — 重複した法務費用。
  - `PCJ-2612-04` — **SGD 99,900** — 関連当事者／自己承認仕訳。
  - `PCJ-2612-05A` / `PCJ-2612-05B` / `PCJ-2612-05C` — **SGD 74,850** — 分割支払テスト。
- **調整後コベナンツケース：** ICR **3.2x → 2.4x**（対 **2.75x**）；Current Ratio **1.31x → 1.19x**（対 **1.25x**）；DSO **58 → 63 days**（対 **60 days**）。
- **ER-01 の日付不一致：** 監査メールでは **17 Dec 2026, 17:00 SGT** までの支援を依頼し、SharePoint `Evidence Request Tracker`では **18 Dec 2026, 12:00 SGT** と記録されています。両方のタイムスタンプを表示したままにし、一方で上書きしないでください。
- **融資枠の境界：** SGD 25.0M の完全更新は承認済みではありません。準備済みの60日ブリッジ融資案は SGD 18.0M、保留額は SGD 7.0Mです。

</details>

## Stage 2 — CopilotによるOutlook下書き作成・表現指導

**9分 · 18 Dec Credit Committee Alignment メールスレッド**

### A. SharePointブリーフィングを使用したCopilotによる下書き作成

1. **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** メールスレッドを開きます。
2. 件名が完全に一致することを確認します：**`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`**。
3. **Draft with Copilot** を選択し、プロンプト内の `/` を使用して **`/Meridian_PreClose_Executive_Briefing.docx`** を参照します。

```text
/Meridian_PreClose_Executive_Briefing.docxを使用して、この与信委員会スレッドへの専門的な返信を下書きしてください。現在の事実ではSGD 25.0Mの完全更新は裏付けられないことを説明し、委員会に検討してもらうのは条件付き60日SGD 18.0Mブリッジ融資のみであると提案してください。SGD 7.0Mを保留し、残りの証跡ゲートは未解決です。ブリーフィング、コベナンツ上限、ER-01からER-06までを引用してください。承認や完全な融資枠を約束しないでください。
```

**フォローアップ**

```text
下書きを簡潔で委員会向けにしてください。SGD 18.0Mブリッジ融資上限とSGD 17.8M調整後適格借入ベースとの差額であるSGD 0.2Mについて、明示的な文を1つ追加してください。18 Dec 2026委員会の前に、証跡担当者が各ERステータスを確認するよう依頼する文で締めてください。
```

### B. Copilotによる表現指導

**To/Cc** をクリアし、次の荒い草稿を新しい **Outlook 返信下書き**に意図的に貼り付けてテキストを選択します。

```text
財務チームは何も証明できておらず、時間を無駄にし続けています。Meridianの言い訳は容認できません。未完了の証跡を盾にせず、今すぐSGD 25.0Mの完全更新を進める必要があります。委員会が却下した場合、リレーションシップを妨害していることになります。
```

インラインの Copilot メニューで **Get coaching**（またはツールバーの Copilot アイコン → **Coaching by Copilot**）をクリックして Tone、Reader Sentiment、Clarity の提案を確認し、続いて Copilot に依頼します。

```text
この草稿について、Tone、Reader Sentiment、Clarityの観点で指導してください。非難的な表現を特定し、委員会の事実を保持しながら承認を約束しない、中立的で専門的な書き換え案を提案してください。送信したり、元メールを変更したりしないでください。
```

**状態／安全確認**

- **下書きを保存 — 送信しないでください。**
- 下書き作成または表現指導を行う前に、To/Cc が入力済みならクリアし、実在テナントアカウントへ誤送信しないようにしてください。
- 書き換えでは、ブリッジ融資が条件付きであり、SGD 7.0Mが引き続き保留されていることを明記します。
- 未解決の証跡を準備完了の表現に変換しないでください。

<details>
<summary><strong>確認例 — Stage 2 の正解データ</strong></summary>

- SharePoint参照は `/Meridian_PreClose_Executive_Briefing.docx` に解決される必要があります。
- **委員会判断の基準立場：** SGD 25.0Mの完全更新は承認済みではなく、参照構成にすぎません。
- **準備済みブリッジ融資の立場：** 60日間の条件付き **SGD 18.0M**、ER-01からER-06までの証跡完了まで**SGD 7.0M**を保留。
- **担保上の注意：** 調整後適格借入ベースは **SGD 17.8M**であるため、ブリッジ融資上限は調整後ベースを**SGD 0.2M上回って**おり、明示的なコンティンジェンシー対応が必要です。
- **表現指導の結果：** 非難や緊急性の表現を弱め、ソースに基づく不確実性を保持し、無条件の融資枠要求ではなく、証跡、担当者、判断を求めます。
- `Draft with Copilot` と `Coaching by Copilot` のどちらも、送信済みメールではなく**下書き**のままにします。

</details>

## Stage 3 — Outlook カレンダー & Schedule with Copilot

**10分 · 3A Email → 3B～3Dカレンダーワークフローのハイライト**

既定の10分進行では、**3Aと、選択した3B～3Dのハイライト1～2件**を実行します。十分にリハーサル済みの場合のみ、完全な3A～3Dシーケンスを実行します。3Dを選択する場合は、まず3Cを完了するか、発表者自身のプライマリカレンダーに事前作成して検証済みの0-attendee個人Focus Timeブロックを用意します。Calendar Instructionsは単独で実行できます。

### 3A. Email → Meeting Draft（`Schedule with Copilot`）

3Aは **18 Dec Credit Committee Alignment** メールスレッドから開始し、件名、参加者、添付コンテキストを取り込みます。3BはOutlookカレンダーから直接開始します。

1. **New Outlook または Outlook on the web** を開きます。
2. **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** メールスレッドを開きます。
3. **Schedule with Copilot** を使用します。最初にクリックして会議ウィンドウを開き、会議ウィンドウ内のCopilotアジェンダ支援フィールドにアジェンダプロンプトを貼り付けます。

**メインプロンプト**

```text
18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridgeから、与信委員会長、与信責任者、財務統制責任者、与信アナリスト、リレーションシップ責任者向けの30分の決算前事前調整会議を下書きしてください。コベナンツ調整、5つの例外グループ、ER-01からER-06まで、ERPおよび担保ゲート、保留するSGD 7.0Mに対する条件付きSGD 18.0Mブリッジ融資をアジェンダに含めてください。会議を承認したり、委員会の承認を約束したりしないでください。
```

**フォローアップ**

```text
参加者、期限、担当者には委員会スレッドとSharePoint Evidence Request Trackerのみを使用してください。ER-01の期限不一致、ER-04とER-05はUnassigned、ER-06は共有プロファイルの統制ゲートとして表示してください。委員会記録を融資枠承認と分離してください。
```

件名、参加者、時刻、ER-01～06の証跡ゲートを手動で確認します。

- ER-01：トラッカーでは 18 Dec 2026, 12:00 SGT、メール上の競合は 17 Dec 2026, 17:00 SGT。
- ER-02：17 Dec 2026, 15:00 SGT — Partial。
- ER-03：17 Dec 2026, 17:00 SGT — Open。
- ER-04：18 Dec 2026, 09:00 SGT — Blocked、Unassigned。
- ER-05：TBD — Open、Unassigned。
- ER-06：17 Dec 2026, 12:00 SGT — Partial。

**下書きを保存 — 送信しないでください。** 共有デモアカウントへ会議招待を送ったり、誤った判断部屋を予約したりしないでください。3Aでは、**Send のドロップダウン矢印 → Save as draft**を使用し、**Send**は押しません。

### 3B. Calendar Event Form（`Auto draft an agenda` + `/` Context IQ & Tone/Length）

シード済みカレンダーイベントは不要です。既存のSharePointアセット `/Meridian_PreClose_Executive_Briefing.docx` を使用します。

1. New OutlookまたはOutlook on the webで **Calendar → New event** を開きます。
2. 最初に会議タイトルとデモ参加者を入力します。これは**Auto draft an agenda**を表示するために必要です。
3. イベント説明欄で、**Alt+I**またはCopilotアイコンを使用してCopilotを開きます。
4. **Auto draft an agenda**を選択し、`/`を入力して `/Meridian_PreClose_Executive_Briefing.docx` を選択します。
5. アジェンダを調整し、**Adjust the tone or length**を実演します：**Make it shorter**、**Make it longer**、**Change Tone**。
6. 結果を `< Previous` と `Next >` で確認し、選択したアジェンダをイベント説明欄に挿入するには **Keep it** を選択します。挿入しない場合は **Discard** を選択します。
7. 会議下書きを保持するには、**Send のドロップダウン矢印 → Save as draft**を使用します。**Send**は押しません。

複数参加者の招待はプレビュー／下書き状態に保ち、共有デモアカウントには送信しません。

### 3C. Copilot Chat in Calendar（`Chat-Assisted Scheduling` & Focus Time）

Outlookカレンダーで**Copilot Chat**を開きます。

1. 発表者自身のプライマリカレンダーに、Meridian ER-01～06を確認するための**個人45分Focus Time**イベントを設定します。このブロックは**0 attendees**で、招待は送信しません。
2. Copilotにfree/busyを確認させ、ER-01の期限不一致を調整するために**Lee GuとLidia Holloway**の30分スロットを最大2名まで提案させます。提案スロットはプレビューのみで、送信しません。

0-attendeeブロックは発表者自身のプライマリカレンダーでのみ使用し、共有アカウントの参加者を追加しません。

### 3D. Calendar Automation（`Automatically Reschedule` & `Calendar Instructions`）

**Automatically Reschedule Events**

このハイライトには、まず3Cを完了するか、発表者自身のプライマリカレンダーに事前作成して検証済みの0-attendee個人Focus Timeブロックを用意する必要があります。Calendar Instructionsは単独で実行できます。

1. 発表者自身のプライマリカレンダーで、3Cで保存した個人の0-attendee Focus Timeブロック、または事前作成して検証済みの0-attendee個人Focus Timeブロックを開き、イベント時間が5時間以下であることを確認します。
2. **If conflicts arise, let Copilot reschedule this event**を有効にします。
3. 許容可能な曜日／時刻を設定し、open fallback slotを残したまま、**最初に保存**します。
4. たとえば `Urgent 18 Dec Pre-Close Prep` という競合する個人**Busy**イベントを同じ時刻に設定します。
5. CopilotがFocus Timeブロックを自動移動し、**Outlook Notifications pane**に移動ログを記録することを確認します。

公式な対象範囲は個人または1対1のイベントのみで、Busy/OOF競合のみです。Tentative競合は対象外です。必要に応じて授業後に個人テストブロックを削除します。

**Calendar Instructions**

1. Copilot Chatで自然言語ルールを1つ入力します。たとえば、空いているときにPatti FernandezからのCredit Committee招待を自動承認するルールや、件名が `Weekly Status` のフォロー会議に適用するルールです。
2. Copilot確認カードで停止し、**Approveをクリックしません**。
3. **Settings → Copilot → Calendar instructions**を読み取り専用で確認します。

ルールを後で削除しても、すでにトリガーされたアクションは取り消されません。授業前にテナントのロールアウト状況を確認します。

<details>
<summary><strong>確認例 — Stage 3 の正解データ</strong></summary>

- **ソーススレッド：** 件名 `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`。
- **3Aの会議時間：** 30分。
- **主な参加者：** Patti Fernandez（Credit Chair）、Lee Gu（Credit Lead）、Lidia Holloway（Financial Controller）、Pradeep Gupta（Credit Analyst）、Megan Bowen（Relationship Lead）。発表者は Engagement Coordinator を務めます。
- **アジェンダ：** コベナンツ再計算、Top 5例外、ERの担当者と期限調整、ERP／共有プロファイルゲート、担保ヘアカットと借入ベース、ブリッジ融資条件と保留トランシェ。
- **未送信の結果：** 参加者と証跡ゲートを手動で確認した会議下書き。
- **3Bの結果：** `/Meridian_PreClose_Executive_Briefing.docx`に基づく、保存のみまたは破棄したカレンダーアジェンダ。会議招待は送信しません。
- **3Cの結果：** 個人の45分0-attendee Focus Timeブロックと、Lee GuおよびLidia Holloway向けのプレビューのみのスロット提案。
- **3Dの結果：** 任意の個人ブロック再スケジュールと、承認クリックなしの確認カードのみのCalendar Instructions。
- **承認主張なし：** 委員会が検討するのは条件付き60日SGD 18.0Mブリッジ融資であり、SGD 25.0Mの更新を承認しません。

</details>

## Stage 4 — Teams チャンネルCatch-Up・引用監査

**10分 · 選択したTeamsディスカッションのみ**

各チャンネルを開き、特定の複数返信ディスカッションを選択します。チーム全体またはワークスペース全体をワンクリックで要約するようCopilotに依頼しないでください。

### A. `Audit-and-Exceptions`

2026年12月12日11:00 SGTに投稿された `Audit-and-Exceptions` の調整ディスカッションを開き、返信を確認します。

- Financial Controller：11:45 SGT。
- Operations Risk Lead：12:25 SGT。
- Data Analytics Lead：13:05 SGT。

```text
この2026年12月12日のAudit-and-Exceptionsディスカッションを要約してください。5つの例外グループ、正確な合計SGD 2,074,750、担当者、ステータス、期限を特定してください。すべての引用をクリックし、ER-04とER-05はUnassignedとマークしてください。下書きや口頭の主張から完了を推定しないでください。
```

### B. `Collateral-and-IT-Controls`

2026年12月13日09:30 SGTに投稿された `Collateral-and-IT-Controls` の担保およびERPタイムラインディスカッションを開き、返信を確認します。

- Security Audit Lead：10:15 SGT。
- Credit Chair：10:55 SGT。

```text
この2026年12月13日のCollateral-and-IT-Controlsディスカッションを要約してください。FIN_POST_SG02を4 Dec、7 Dec、11 Decにまたがって追跡し、PCJ-2612-03A/B、PCJ-2612-04、PCJ-2612-01と関連付け、統制ゲートを財務エクスポージャーとは別に保持してください。11 Dec 23:48の反転とER-06のPartial状態を引用してください。名義オペレーターと是正範囲が確認されるまで、アクセスログを完了済みとして扱わないでください。
```

**フォローアップ — 引用監査**

```text
次の項目のみを一覧にしてください。
1. 選択したスレッドとリンクされたソースに直接裏付けられた確認済み事実。
2. 不完全な証跡ギャップ。V0006 OldTech Supplies（PCJ-2612-02、SGD 450,000、ER-02 Partial）には再有効化申請と口頭保証のみがあり、完全なGRNと調達チェーンがないため、口頭保証を根拠にエクスポージャーを減額しないでください。V0007 Harbour Legal（PCJ-2612-03A/B、SGD 200,000、ER-05 Open & Unassigned、Due TBD）には重複した要約説明しかなく、正式請求書の識別子2件、サービス期間の対応、委任範囲、承認記録がないため、クローズしないでください。V0001 Pacific Freight（PCJ-2612-05A-C、SGD 74,850）にはPO／受領証跡と、SGD 25,000の二重承認閾値回避のテストが必要ですが、データだけで主観的動機を推定しないでください。
3. FIN_POST_SG02について確認済みの共有アカウント事実と未解決の名義ユーザー帰属。
4. 担当者がいない項目。特にER-04とER-05。
Confirmed、Inferred、Assumed、Conflicting、Unresolvedを使用してください。すべての行を引用してください。
```

**状態／安全確認**

- 確認済み事実には、正確な投稿／返信または添付ソースへのクリック可能な引用が必要です。
- 統制ゲートをエクスポージャー金額と分離して保持します。
- 口頭説明を承認済み、完了、または動機なしの結論に変換しないでください。

<details>
<summary><strong>確認例 — Stage 4 の正解データ</strong></summary>

**提供されたディスカッションで確認済み**

- 2026年12月12日の `Audit-and-Exceptions` 調整ディスカッションでは、`PCJ-2612-01` から `PCJ-2612-05C` を正確に合計 **SGD 2,074,750** としています。
- `PCJ-2612-01` は2026年12月11日23:48に、**SGD 1,250,000** として記帳されています。
- `PCJ-2612-02` は SGD 450,000 の OldTech 休眠ベンダー項目で、ER-02は**Partial**です。
- `PCJ-2612-03A/B` は SGD 200,000 の Harbour Legal ペアで、ER-05は**Open、Unassigned、期限 TBD**です。
- `PCJ-2612-04` は SGD 99,900 の関連当事者／自己承認項目で、ER-03は**Open**です。
- `PCJ-2612-05A-C` は3件の SGD 24,950 支払いで、合計**SGD 74,850**です。
- 2026年12月13日の `Collateral-and-IT-Controls` 担保およびERPタイムラインでは、`FIN_POST_SG02`を12月4日、7日、11日にまたがって追跡しています。ER-06は**Partial**で、6週間の失効追跡と共有プロファイルログを求めています。

**自動確認ではなく分類が必要**

- **V0006 OldTech Supplies（`PCJ-2612-02`、SGD 450,000）：** ER-02は**Partial**です。再有効化申請と口頭保証しかなく、完全な入荷受領証（GRN）と調達チェーンが不足しています。口頭保証を根拠にエクスポージャーを減額しないでください。
- **V0007 Harbour Legal（`PCJ-2612-03A/B`、SGD 200,000）：** ER-05は**Open & Unassigned、Due TBD**です。重複要約だけではクローズできず、正式請求書識別子2件、サービス期間の対応、委任範囲、承認記録が不足しています。
- **V0001 Pacific Freight（`PCJ-2612-05A-C`、SGD 74,850）：** 単一の説明だけを独立した裏付けとしないでください。PO／受領証跡を確認し、3件がSGD 25,000の二重承認ルートを回避したかをテストしてください。データだけで主観的動機を推定しません。
- **`FIN_POST_SG02`（ER-06 Partial）：** 12月4日、7日、11日の夜間バッチでの使用は確認済みですが、名義オペレーター帰属と是正範囲は未確認です。

**担当者不在**

- ER-04は**Blocked**、Unassigned、期限は 18 Dec 2026, 09:00 SGTです。
- ER-05は**Open**、Unassigned、期限は TBDです。

</details>

## Stage 5 — Teams 作成ボックスによる書き換え・エスカレーション投稿

**7分 · `General`チャンネル**

次の意図的に雑然としたメモをTeams作成ボックスに貼り付けます。

```text
Meridian 18 Dec；完全な25は未確定だが比率悪化 2.4対2.75、流動比率1.19対1.25、DSO63対60。PCJ一覧：1250000カットオフ；450k oldtech；2件x100k harbour；99900関連；3件x24950。合計2074750。

ER1期限不一致メール17 Dec 17:00対リスト18 Dec noon。ER2 Partial oldtech GRN。ER3 open；ER4 6.4m担保blocked担当者なし；ER5 harbour open担当者なし；ER6 access partial。

在庫28.9、未署名の輸送中在庫2.3と低速在庫4.1を差し引くと適格総額22.5、70%で15.75、売掛債権クッション2.05を加えて17.8。ブリッジ18はベースより0.2上回り、7を保留。準備完了の約束なし。共有fin_post_sg02は4、7、11の日付を使用し、失効まで6週のギャップ。
```

1. 対象受信者を選択したり、最終エスカレーション先を追加したりしないでください。
2. **Copilot Rewrite** を使用します。
3. **Adjust → Concise** を選択し、続いて **Adjust → Professional** を確認します。
4. 各ステータスラベル、担当者、次のアクションを含むハイレベル要約を要求します。

**フォローアップ**

```text
Teams作成ボックス内だけで書き直してください。すべての正確な金額、18 Dec委員会のタイミング、ER-01からER-06までのステータスを保持してください。Confirmed、Inferred、Assumed、Conflicting、Unresolvedを使用してください。ER-04とER-05はUnassignedとしてください。未解決の各項目について、担当者と次のアクションを末尾に示してください。承認表現を追加したり、ブリッジ融資をreadyと呼んだりしないでください。
```

**状態／安全確認**

- **書き換えのみ — Postまたは送信しないでください。**
- 次回セッションの再実施に備えて、元のメモを変更しないでください。
- 投稿で60日ブリッジ融資が承認済みまたは完全更新が準備完了であると主張しないでください。

<details>
<summary><strong>確認例 — Stage 5 の正解データ</strong></summary>

簡潔で専門的な書き換えには、次を含める必要があります。

| 項目 | 必須状態 |
| --- | --- |
| Covenant | `⇄ Conflicting` / `✓ Confirmed` の入力：ICR 2.4x対2.75x、Current Ratio 1.19x対1.25x、DSO 63対60。 |
| Top 5 | `✓ Confirmed` 合計**SGD 2,074,750**。正確なPCJ-2612 IDと金額を保持。 |
| ER-01 | `⇄ Conflicting`。Lidia Holloway。メール 17 Dec 2026, 17:00 SGT対トラッカー 18 Dec 2026, 12:00 SGT。 |
| ER-02 | `… Unresolved` / `Partial`。Isaiah Langer。17 Dec 2026, 15:00 SGT。GRNおよび再有効化証跡が不完全。 |
| ER-03 | `… Unresolved` / `Open`。Lidia Holloway。17 Dec 2026, 17:00 SGT。 |
| ER-04 | `… Unresolved` / `Blocked`。Unassigned。18 Dec 2026, 09:00 SGT。**SGD 6.4M**の複合エクスポージャー。 |
| ER-05 | `… Unresolved` / `Open`。Unassigned。期限TBD。 |
| ER-06 | `… Unresolved` / `Partial`。Diego Siciliani。17 Dec 2026, 12:00 SGT。 |
| Facility | `✓ Confirmed`基準：完全なSGD 25.0Mは承認済みでない。条件付きSGD 18.0M、60日ブリッジ融資を推奨案とする。SGD 7.0Mを保留。 |

</details>

## Stage 6 — クロスアプリ統合・最終レビュー

**11分 · M365クロスアプリチャットでのTeams Copilot**

Teamsで、M365向けの**Copilot**を開き、クロスアプリ統合プロンプトを1つ実行します。次を対象にします。

- 4つのOutlookスレッド：売上高反転レビュー、ベンダー／支払例外、担保およびERPアクセス、18 Dec委員会調整。
- 3つのTeamsチャンネル：`General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`。
- SharePoint：`Meridian_PreClose_Executive_Briefing.docx`、`Meridian_IT_Access_and_Collateral_Review_Notes.docx`、`Meridian_Covenant_Impact_Analysis.xlsx`、`Meridian_Exception_Exposure_Schedule.xlsx`、`Meridian_Collateral_Borrowing_Base.xlsx`、`Evidence Request Tracker`、`Credit Committee Decision Log`。

**メインプロンプト**

```text
与信委員会の書記として行動してください。4つのOutlookスレッド、3つのTeamsチャンネル、記載されたSharePointブリーフィング、ブック、リスト全体を通して、クロスチャンネルの不一致と未解決項目をすべて特定してください。1ページの18 Dec Credit Committee Pre-Read & Action Matrixを作成してください。各行にStatus Label、正確なソース引用、エクスポージャーまたは比率、担当者、期限、次のアクション、委員会への影響を示してください。完全なSGD 25.0M更新を、条件付きSGD 18.0Mの60日ブリッジ融資とは分けてください。ブリッジ融資を承認済みまたは準備完了として提示しないでください。
```

**フォローアップ**

```text
ページを委員会判断の依存関係順に並べてください：コベナンツ、5つの例外グループ、ER-01～06、ERP統制ゲート、担保枠、保留トランシェ。PCJとERの合計を正確に照合してください。最終列を「Release / Hold / Escalate」とし、ER-01の不一致である17 Dec 2026, 17:00 SGT対18 Dec 2026, 12:00 SGTを含めてください。各引用を正確なメール、Teams投稿／返信、SharePoint項目にリンクしてください。
```

**状態／安全確認**

- 結果は事前資料とアクションマトリックスであり、融資枠承認ではありません。
- `⇄ Conflicting`には、競合する両方のタイムスタンプまたは判断を含める必要があります。
- `… Unresolved`には担当者と期限を含める必要があります。`TBD`は担当者ではありません。
- 最終結果は、以下の回答キーと照合して確認します。

<details>
<summary><strong>確認例 — Stage 6 の正解データ</strong></summary>

**委員会の結論見出し**

- **条件：** 12月18日の事実に基づき、完全なSGD 25.0M更新は承認されていません。
- **推奨する統制された姿勢：** ER-01からER-06までの完了を条件に、**60日SGD 18.0Mブリッジ融資**を検討し、**SGD 7.0Mを保留**します。
- **担保：** 調整後適格借入ベースは**SGD 17.8M**で、ブリッジ融資上限はそれを SGD 0.2M 上回っています。
- **Top 5：** 合計**SGD 2,074,750**。個別グループを相殺、丸め、置換しないでください。

| 委員会依存項目 | 状態 | 正解データ | 次のアクション |
| --- | --- | --- | --- |
| ICR | `⇄ Conflicting` / `✓ Confirmed` 指標 | 3.2x baseline → 2.4x adjusted；2.75x soft trigger | Lidia Holloway + Pradeep GuptaがER-01を検証し、確定前に再計算する。 |
| Current Ratio | `⇄ Conflicting` / `✓ Confirmed` 指標 | 1.31x baseline → 1.19x adjusted；1.25x minimum | Lidia Hollowayが委員会前に運転資本を照合する。 |
| DSO | `⇄ Conflicting` / `✓ Confirmed` 指標 | 58 → 63 days；60-day maximum | Lidia Hollowayが売掛債権と延滞処理を検証する。 |
| PCJ-2612-01 | `… Unresolved` | SGD 1,250,000；11 Dec 2026, 23:48；ER-01 Open | 反転支援証跡を取得し、期限不一致を照合する。 |
| PCJ-2612-02 | `… Unresolved` | SGD 450,000；9 Dec 2026, 19:40；ER-02 Partial | Isaiah Langerが再有効化とGRN証跡を完了する。 |
| PCJ-2612-03A/B | `… Unresolved` | SGD 200,000；4 Dec 2026, 23:01/23:03；ER-05 Open、Unassigned | 担当者を割り当て、請求書とスコープ確認を取得する。 |
| PCJ-2612-04 | `… Unresolved` | SGD 99,900；7 Dec 2026, 22:55；ER-03 Open | Lidia Hollowayが取締役会開示とレートベンチマークを取得する。 |
| PCJ-2612-05A-C | `… Unresolved` | SGD 74,850；10 Dec 2026, 21:10/21:12/21:14 | 統制担当者がリンクされた指示と二重承認ルートをテストする。 |
| ER-04 | `… Unresolved` / `Blocked` | SGD 6.4M inventory haircuts；Unassigned；期限 18 Dec 2026, 09:00 SGT | 担当者を割り当て、エイジングと署名済みMY／TH棚卸表を取得する。 |
| ERP / ER-06 | `… Unresolved` / `Partial` | 失効遅延と`FIN_POST_SG02`；Diego Siciliani；期限 17 Dec 2026, 12:00 SGT | 認証、記帳、名義オペレーターの証跡を取得し、統制ゲートを保持する。 |

**ERステータス要約**

- ER-01：Open — Lidia Holloway — トラッカーでは 18 Dec 2026, 12:00 SGT。メール不一致は 17 Dec 2026, 17:00 SGT。
- ER-02：Partial — Isaiah Langer — 17 Dec 2026, 15:00 SGT。
- ER-03：Open — Lidia Holloway — 17 Dec 2026, 17:00 SGT。
- ER-04：Blocked — Unassigned — 18 Dec 2026, 09:00 SGT。
- ER-05：Open — Unassigned — 期限TBD。
- ER-06：Partial — Diego Siciliani — 17 Dec 2026, 12:00 SGT。

**委員会出力**

ページには、推奨案、条件付き承認境界、保留SGD 7.0Mトランシェの個別の解放判断を含める必要があります。ブリッジ融資が準備完了であるとか、完全な融資枠が承認済みであるとは述べないでください。

</details>

## 任意拡張 A — 60秒 Live Teams Meeting Copilot & Recap

Live Transcriptionを有効にした**別のプライベートでスケジュール済みのTeamsデモ会議**を使用します。主催者と全参加者を事前確認し、承認済みの非共有デモIDのみを使用します。共有デモアカウントを含む会議は再利用しません。これは、Stage 3の未送信下書き、Teamsチャンネル会議、またはアドホック通話ではありません。

この会議は、Teams AI summary/Recapの閾値を満たすため、**最低5分以上**にします。会議中は、live **Meeting Copilot**を使用した60秒の2名スクリプトを実行し、判断、未完了ゲート、担当者、次のアクションを明らかにします。Recapの確認は厳密に会議終了後に行います。セッション前に、テナントでTeams文字起こしとMeeting Copilotが許可されていることを確認します。

### 60秒の2名スクリプト

| 秒 | 発表者 | パートナー |
| --- | --- | --- |
| 0～15 | 「Meeting Copilotに、この会議での判断と未完了証跡ゲートを表示して」と依頼する。 | 「出力をそのまま受け入れず、各項目をERトラッカーと照合する。」 |
| 15～30 | 「ER-01の期限不一致と、ER-04およびER-05の担当者を尋ねる。」 | 「Unassigned／TBDは統制済みではなく未解決であると指摘する。」 |
| 30～45 | 「担保結果とブリッジ／保留トランシェの区別を尋ねる。」 | 「正確な境界を繰り返す：SGD 18.0Mは条件付き、SGD 7.0Mは保留。」 |
| 45～60 | 「live Meeting Copilotに担当者とnext-action項目のみを尋ねる。」 | 「ライブでRecapを確認せず、承認主張と完全更新の約束なしで締める。」 |

### Meeting Copilot／Recapプロンプト

**1. 会議中**

```text
これまでに議論された判断、未完了証跡ゲート、担当者、期限を一覧にしてください。確認済み事実と未検証の発言を分離し、ER-04とER-05はUnassignedとマークしてください。会議証跡とSharePoint ERトラッカーを引用してください。
```

**2. 会議中のフォローアップ**

```text
委員会の境界を要約してください。SGD 25.0Mは承認済みではなく、条件付きブリッジ融資は60日間のSGD 18.0Mであり、SGD 7.0Mは引き続き保留されています。調整後借入ベースSGD 17.8Mとの差額であるSGD 0.2Mを確認し、次のアクションを一覧にしてください。
```

**3. 会議後 — Intelligent Recap / Outlook Calendar Recap**

```text
判断、担当者、期限、ステータス、ソース引用、委員会への影響を含む、証跡に基づく要約を作成してください。条件付きブリッジ融資または未解決のERゲートを承認に変換しないでください。完全更新とブリッジ融資の区別を保持してください。
```

会議終了後、Recap成果物が利用可能になったら、

1. **Teams Intelligent Recap**を確認します。
2. New OutlookまたはOutlook on the webで、**Outlookカレンダーの同じ過去のイベント**を開きます。
3. カレンダーから会議要約、文字起こし、録画、共有ファイルリンクを含む**Outlook Calendar Meeting Recap**を表示します。
4. 録画を表示する場合は、この会議の録画を開始するか自動録画を有効にし、結果の録画がPresenterとして開いて再生できることを確認します。録画を表示しない場合はデモから録画を省略し、共有ファイルがPresenterからアクセス可能であることを確認します。この確認は、このTeams会議にのみ使用します。公式な対象外は、Teams以外の会議、アドホック通話、Teamsチャンネル会議、M365グループカレンダーです。

## 任意拡張 C — Outlook カレンダー Meeting Prep（`Prepare for your meeting with Copilot`）

**前提**

- 発表者がアクセスできる、**すでに予定済みで事前確認済みの今後の1対1または内容の多いデモ会議**を使用します。
- 主催者と参加者を事前確認し、承認済みの非共有デモIDのみを使用します。共有デモアカウントを含む会議は再利用しません。
- 共有デモアカウントへの招待は送信しません。未送信の下書きではInsightsはトリガーされません。
- クラス前に、**Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**を確認します。

**操作手順**

1. New OutlookまたはOutlook on the webで予定済みの会議イベントを開きます。
2. 上部の**Prepare for this meeting** Insightsカードを確認します。
3. Overview、Tasks、Actions、Recap、Topics、関連するメール／文書を確認します。
4. カードの残りを展開するには**Show more**をクリックし、Copilot Chatで準備を続けるには**suggested prompt（提案プロンプト）**を選択します。

**フォールバック**

proactive Insightsが利用できない、またはインデックス未取得の場合、イベントで直接**Copilot Chat prep**を使用します。フォールバックにはPrompt #25のみを使用します。Chatフォールバックは、proactive Calendar Insightsカードが動作する証拠ではありません。
