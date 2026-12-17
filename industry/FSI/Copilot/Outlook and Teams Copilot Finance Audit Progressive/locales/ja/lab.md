**言語：** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · [繁體中文](../zh-TW/lab.md) · **日本語** · [한국어](../ko/lab.md)

[概要](./README.md) · **ラボガイド** · [プロンプトパック](./prompt-pack.md) · [講師ガイド](./instructor-guide.md) · [データプレビュー](./data-preview.md)

# 段階的な Outlook & Teams Copilot 与信・財務・監査ラボ

| ラボ項目 | 内容 |
| --- | --- |
| 所要時間 | メイン手順 **52 分** |
| メインアプリケーション | New Outlook または Outlook on the web、Microsoft Teams、同じ M365 テナント内の SharePoint |
| 対象 | Outlook および Teams での与信、財務、監査デモを進行する MTT |
| 研修ライセンス | 架空のデモデータ。研修用途のみ |

> [!WARNING]
> このラボの組織、人、証跡要求、融資枠の判断はすべて架空のものです。この演習は、ソースに基づくレビューを示すものであり、実際の与信、監査または法務判断ではありません。

## 準備

**6分 · ワークスペース、Copilot アクセス権、7-part prompt formula**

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

**10分 · 18 Dec Credit Committee Alignment メールスレッド**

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

> [!NOTE]
> Teams はタイムスタンプをローカルタイムゾーンに変換するため、約1週間以内の投稿では、`Saturday 11:00 AM` のように曜日と時刻のみが表示される場合があります。完全な日付はタイムスタンプにカーソルを合わせて確認してください。本文内の日付（例：`11 Dec 2026 at 23:48`）は仕訳の記帳日であり、各スレッドは投稿者、冒頭文、第4件（最新）で特定してください。

### A. `Audit-and-Exceptions`

`Audit-and-Exceptions` の第4件（最新）である、**Lee Gu**（Credit Lead）が投稿したディスカッションを開きます。冒頭は `"Lidia Holloway and Grady Archie — please reconcile all five exception groups..."`、投稿日時は `12 Dec 2026, 11:00 SGT`です。返信を確認します。

- `Lidia Holloway`（Financial Controller）—11:45 SGT。
- `Adele Vance`（Operations Risk Lead）—12:25 SGT。
- `Grady Archie`（Data Analytics Lead）—13:05 SGT。

```text
Lee Guが開始した5つの例外グループに関するこのAudit-and-Exceptionsの照合ディスカッションについて要約してください。5つの例外グループ、正確な合計SGD 2,074,750、担当者、ステータス、期限を特定してください。すべての引用をクリックし、ER-04とER-05をUnassignedとマークしてください。下書きや口頭の主張からクローズを推定しないでください。
```

### B. `Collateral-and-IT-Controls`

`Collateral-and-IT-Controls` の第4件（最新）である、**Diego Siciliani**（IT Controls Lead）が投稿したディスカッションを開きます。冒頭は `"Joni Sherman and Patti Fernandez — we need to close the FIN_POST_SG02 chronology..."`、投稿日時は `13 Dec 2026, 09:30 SGT`です。担保計算は第3件の `Alex Wilber` にあります。返信を確認します。

- `Joni Sherman`（Security Audit Lead）—10:15 SGT。
- `Patti Fernandez`（Credit Chair）—10:55 SGT。

```text
Diego Sicilianiが開始したこのCollateral-and-IT-ControlsのFIN_POST_SG02 ERPアクセス年表ディスカッションについて要約してください。FIN_POST_SG02を4 Dec、7 Dec、11 Decにまたがって追跡し、PCJ-2612-03A/B、PCJ-2612-04、PCJ-2612-01と関連付け、統制ゲートを財務エクスポージャーとは別に保持してください。11 Dec 23:48の反転とER-06のPartial状態を引用してください。名義オペレーターと是正範囲が確認されるまで、アクセスログを完了済みとして扱わないでください。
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
- 2026年12月13日の `Collateral-and-IT-Controls` 第4件（最新、Diego Siciliani）の `FIN_POST_SG02` ERPアクセス年表では、`FIN_POST_SG02`を12月4日、7日、11日にまたがって追跡しています。担保計算は第3件のAlex Wilberにあります。ER-06は**Partial**で、6週間の失効追跡と共有プロファイルログを求めています。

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

**8分 · `General`チャンネル**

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

## 任意拡張 A — 3フェーズ Teams Meeting Copilot、Facilitator & Intelligent Recap（15～20分）

### 前提条件とプラットフォームルール

- **別のスケジュール済み Teams 会議**を作成します。送信していない Stage 3 の Outlook 下書きを送信または転用しないでください。Stage 3 の下書きは保存したまま変更しません。
- 承認済みの社内 Presenter/Partner/demo test accounts のみを使用します。事前処理済みの Recap と生成済みの Word 議事録と同じテナントで会議をスケジュールします。
- FacilitatorとLive Transcriptionでは、会議で実際に話される**spoken languageと完全に一致する言語**を選択する必要があります。選択が一致しないと、AI notesは生成されません。Route 1またはツール不要のRoute 2 solo read-aloud fallbackで日本語ダイアログを話す場合は **日本語（実際に話す言語）** を選択し、English scriptまたは同梱のEnglish `optional-a-audio`トラック（`recap-5m30s` / `live-90s`）を使用する場合は **English** を選択します。Teams transcription/recording、Facilitator、Loop experiences、Microsoft 365 Copilot が有効であることを確認します。`[Public Preview]`項目をデモする場合のみ Teams Public Preview を有効にします。
- Recording/Live Transcription、共有 Loop Notes、meeting Q&A、timers、absent-participant mentions、Word generation は `[GA]`です。Planner task sync と PowerPoint generation は `[Public Preview]`です。テナント依存項目を説明する前に、テナントポリシーを確認します。
- Facilitator はスケジュール済み会議専用で、1:1/group chat calls、channel meetings、external meetings、`Meet now`では使用できません。
- Facilitator では会議ごとに1つの spoken language が必要です。アジェンダの自動抽出には、オーガナイザー以外の参加者が少なくとも1名必要で、invite/notes の sensitivity label が暗号化されていてはなりません。Solo modeでは、アジェンダを会議チャットにシードします。
- Graph meeting recording/transcript resources は読み取り専用のcallRecording/callTranscriptデータであり、アップロードまたはCDX-seeding interfaceではありません。
- Live AI notes は Purview eDiscovery に自動取得されず、copy/paste block または watermark 設定も継承しません。

### Phase 1 — 会議前（3～5分）

**スケジュールと準備**

1. **Teams Calendar → New → Teams meeting** を使用し、会議名を `Meridian 18 Dec Pre-Close Credit Alignment — Facilitator Demo` にします。
2. **Route 1 — Live rehearsal：** 承認済みの Presenter と Partner のテストアカウントを招待します。承認済みの absent test account を任意で招待し、`Meridian_PreClose_Executive_Briefing.docx` と `Meridian_IT_Access_and_Collateral_Review_Notes.docx` を共有してから **Send** します。
   **Route 2 — Solo：** オーガナイザーのみの会議を保存し、external または未承認の recipient を含めません。
3. 専用会議の **Meeting Options → Copilot and other AI** を開きます。

   - **Allow Copilot and Facilitator** を **During and after the meeting** に設定します。
   - **Facilitator** を **On** に設定します。
   - **Apply** を選択し、Live Route の招待は **Save/Send**、オーガナイザーのみのイベントは **Save** します。

**6分アジェンダの下書き**

New Outlook または Outlook on the webで、専用会議の title と承認済み参加者を入力し、meeting description の Copilot を開いて **Auto draft an agenda** を選択し、Context IQ `/` を使用して `/Meridian_PreClose_Executive_Briefing.docx` と `/Meridian_IT_Access_and_Collateral_Review_Notes.docx` を **Prompt 21** とともに参照します。

または、次の4トピック、6分のアジェンダを Teams Calendar または共同編集の Meeting Notes に直接貼り付けます。

| Topic | Time |
| --- | --- |
| 1. Covenant impact & ER-01 deadline conflict | 1.5 min |
| 2. Top 5 exceptions & ER-02 / ER-03 / ER-05 evidence gaps | 1.5 min |
| 3. ER-04 collateral haircuts & ER-06 `FIN_POST_SG02` control gate | 1.5 min |
| 4. Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions | 1.5 min |

Facilitator は、オーガナイザー以外の参加者が少なくとも1名参加し、招待／Notes に暗号化された sensitivity label がない場合に、アジェンダを自動抽出します。Route 2はオーガナイザーのみのため、参加後に上記4トピックを含む `@Facilitator, here's the agenda: ...` を送信します。

**準備**

- **Prepare for this meeting** を開き、brief と suggested prompts を確認します。
- Teams **Meet** アプリを開き、事前資料、RSVP、会議チャットを確認します。
- `Prepare for this meeting`またはM365 Copilot Chatで**Prompt 20**を実行し、2つのMeridian DOCX事前資料ファイルをソースとして使用します。meeting-chat Copilotは会議チャットのテキストのみを参照します。会議チャットでDOCXを共有または添付しても、DOCXの内容はMeeting CopilotやRecap Copilotから読み取れません。会議の文字起こし開始後、会議前24時間までのmeeting chat messageが含まれます。スタンドアロンのOutlookカレンダー proactive Insights の操作手順については、任意 C を参照してください。

### Phase 2 — 会議中（8～10分）

| Surface | Facilitator — Shared AI Teammate | Meeting Copilot — Private Pane |
| --- | --- | --- |
| Visibility | 共有 Chat と Loop `Notes`。社内ビューアは回答と live notes を読めます。ライセンスを持つユーザーだけが initiate/prompt できます。 | あなたにだけ表示されます。Teamsデスクトップアプリでは**Open private Copilot in new window**を使ってポップアウトします。プライベートなgap/contradiction work 用です。 |
| Strength | Real-time agenda、共有Q&A、live co-authored notes、tasks、生成ドキュメント | デスクトップTeamsのポップアウト、またはRoute 2AでTeams web/Edgeの会議ウィンドウにある場合は会議ウィンドウ右側の**インラインCopilot pane**。5分超のLate-join catch-up、Open in Word（1,300文字超）または Open in Excel（tables） |
| Boundary | 共有証跡と public actions。プライベートな advisory paneではありません。 | ライブ文字起こしと会議チャットのみ（文字起こし開始後は会議前24時間のチャットを含む）。共有DOCXやSharePointファイルへ直接アクセスできません |

**配信ルート選択**

#### Route 1 — 2名／複数名 Live Rehearsal（5.5～6分）

Facilitator のアジェンダ追跡と実際の話者マーカーを確認する推奨ルートです。Presenter と Partner は以下の読み上げ可能な4ブロックの対話を使用します。自動 absent-person `@mention` をデモするため、承認済みの招待済み不在アカウントを任意で1つ追加できます。
開始前に、Facilitator／Live TranscriptionでPresenterとPartnerが実際に話す言語と完全に一致する言語を選択してください。日本語で話す場合は **日本語（実際に話す言語）**、English scriptの場合は **English** を選択します。選択が一致しないと、AI notesは生成されません。

| Block | Ready-to-read dialogue |
| --- | --- |
| 1 — Covenants & ER-01（1.5分） | **Presenter:** 「Meridian Retail Group Pte. Ltd.は18 Dec 2026 pre-close credit committeeに参加しています。Flash YTD revenueはSGD 144.6M、+19.4%；PBTはSGD 5.1M、-27.8%；inventoryはSGD 28.9M、+41.2%；trade receivablesはSGD 13.5M、+64.3%です。ICRはsoft triggerの2.75xに対して3.2xから2.4xへ、current ratioは1.25xに対して1.31xから1.19xへ、DSOは60日に対して58から63日へ変化しました。」 **Partner:** 「ER-01はLidia Holloway配下でOpenです。Emailでは17 Dec 2026, 17:00 SGT、SharePoint trackerでは18 Dec 2026, 12:00 SGTです。Lee Guが調停し、両方の期限を表示したままにします。」 |
| 2 — Top 5 & ER-02/03/05（1.5分） | **Presenter:** 「正確なTop 5 pre-close exposureはSGD 2,074,750です：PCJ-2612-01 SGD 1,250,000；PCJ-2612-02 V0006 OldTech SGD 450,000；PCJ-2612-03A/B V0007 Harbour Legal SGD 200,000；PCJ-2612-04 SGD 99,900；PCJ-2612-05A-C V0001 Pacific Freight SGD 74,850。」 **Partner:** 「ER-02はIsaiah Langer配下でPartialで、期限は17 Dec 2026, 15:00 SGTです。口頭保証は未検証で、GRN/procurement chainは不足しています。ER-03はLidia Holloway配下でOpenで、期限は17 Dec 2026, 17:00 SGTです。board disclosureとrate benchmarkが必要です。ER-05はOpen、Unassigned、期限TBDです。正式なHarbour Legal invoices、service-period mapping、scope、approvalsが不足しています。」 |
| 3 — ER-04 & ER-06（1.5分） | **Presenter:** 「ER-04はBlocked、Unassigned、期限は18 Dec 2026, 09:00 SGTです。SGD 6.4Mのinventory haircutsと、ageing、署名済みMY/TH count sheetsを対象にします。」 **Partner:** 「ER-06はDiego Siciliani配下でPartialで、期限は17 Dec 2026, 12:00 SGTです。`FIN_POST_SG02`は4/7/11 Decのnight batchesで確認済みですが、named-operator attributionとremediation boundaryは未解決です。」 |
| 4 — Facility boundary（1.5分） | **Presenter:** 「調整後eligible borrowing baseはSGD 17.8Mです。提案する60-day bridgeはconditional SGD 18.0Mで、baseをわずかSGD 0.2M上回ります。ER-01からER-06までの完了と別の判断まで、SGD 7.0Mは引き続きheldです。」 **Partner:** 「完全なSGD 25.0M revolving working-capital renewalはclearedまたはapprovedではありません。bridgeはreadyではなく、held SGD 7.0Mはreleasedではありません。」 |

ペーシング：Recording と Live Transcription を少なくとも5.5～6分間継続します。各1.5分のブロックでPresenter/Partnerの交互発言に加え、15～20秒のFacilitator timer/checkmark pauseと、次のevidence gateを簡潔に再述するPartnerの発言を使用します。不在アカウントを任意で使用する場合は、承認済みTeams表示名を文字起こしで2～3回正確に読み上げ、任意でチャットにも再掲します。これによりFacilitatorは一致する文字起こしテキストから、自動 absent-person `@mention` を作成できます。

Recording と Live Transcription を開始し、Facilitatorにアジェンダの抽出、各トピックのチェック、live Loop Notesの共同作成を行わせます。

#### Route 2 — Solo Presenter Route

[任意A audio README](../../data-files/optional-a-audio/README.md)に従います。

- Edgeで `Start-TeamsAudioWindow.ps1` とともに `recap-5m30s.wav`を使用し、camera OFFにするか、電話／第2端末／任意のVB-Cableで `recap-5m30s.mp3`を再生します。
- Teams Noise suppressionをLow/Offに設定し、新しいオーガナイザーのみのスケジュール済み会議に参加し、RecordingとLive Transcriptionを有効にし、会議チャットで`@Facilitator`を使って4トピックのアジェンダをシードします。English scriptまたは同梱のEnglishトラック（`recap-5m30s` / `live-90s`）を使用する場合は **English**、ツール不要のsolo read-aloud fallbackでRoute 1の日本語ダイアログを読み上げる場合は **日本語（実際に話す言語）** を選択します。
- Live Transcriptionで**Meeting opening cue**、続いて**Meeting closing cue**がこの順序で表示されることを確認します。
- Intelligent Recap AI summary（AI notesとfollow-up tasks）には、実際の録画会議を少なくとも5分間文字起こしを継続します。`recap-5m30s.wav`にはEdge起動用の30秒の無音lead-inがあり、**Meeting opening cue**の前にRecordingとLive Transcriptionを開始できます。`recap-5m30s`は1本のマイクで合成されるため、Teamsには単一話者として表示されます。名前とrole cueがNotesを支配し、スピーキング対話は複数名のreal timeline markersを再現できません。Route 1はtrue markersを示します。
- `live-90s.mp3/.wav`は、quick 1分間の`Meet now` private Meeting Copilot fallbackにのみ使用します。`Meet now`はFacilitatorをサポートせず、`live-90s`はIntelligent Recap AI summaryに必要な5分最小要件を下回ります。これは、`Meet now`が文字起こしベースのIntelligent Recapを一切サポートしないという意味ではありません。90秒のデモpayload自体がAI summaryには短すぎます。
- **ツール不要のフル長solo read-aloud fallback：** TTSまたはEdge scriptを使用せず、Facilitator、Recording、Live Transcriptionを有効にしたオーガナイザーのみのスケジュール済みTeams会議を開き、Route 1 scriptの4ブロックをすべて**5.5～6分**かけて読み上げます。ダイアログの前に各話者名とroleを述べ、日本語ダイアログを読み上げる場合は **日本語（実際に話す言語）**、English scriptを読み上げる場合は **English** を選択します。このread-aloud会議は、フル5分AI-summary体験をサポートできます。

**Hands-on desktop Facilitator walkthrough**

1. **Enable and verify `[GA]`:** Facilitatorを有効にし、in-meeting Facilitator language promptまたはtranscription settingsで、実際のspoken languageと完全に一致する言語を確認／選択し（Route 1またはツール不要のRoute 2 solo read-aloud fallbackで日本語ダイアログを話す場合は **日本語（実際に話す言語）**、English scriptまたは同梱のEnglishトラック（`recap-5m30s` / `live-90s`）では **English**）、RecordingとLive Transcriptionを開始します。**Notes**アイコンがAI生成Notesアイコンに切り替わることを確認します。spoken languageの選択が一致しないと、AI notesは生成されません。
2. **Agenda detection、stage timer、topic checkmarks、reminders `[GA]`:** Facilitatorが4トピックを検出し、stageに1.5分のブロックとtopic checkmarksを表示することを確認します。midway、wrap-up、overrun remindersを示します。`@Facilitator, add a timer for 2 minutes`を実行し、必要に応じてpause/reset/stopし、standalone countdownを表示します。
3. **Live co-authored Loop Notes `[GA]`:** **Notes**タブで、decisions、open questions、insights、follow-up tasksが追加されることを示します。1つのnoteを編集し、live `.loop`ファイルがinitiatorのOneDrive `Meetings`フォルダーに保存されることを説明します。
4. **Shared `@Facilitator` Q&A `[GA]`:** meeting/shared-file synthesisには**Prompt 22**、Meridian factsと分離したweb-grounded benchmarkには**Prompt 23**を実行します。
5. **Absent participant `@mention` `[GA]`:** Route 1では、不在の承認済みアカウントを複数回メンションします。Facilitatorは招待済みユーザーを自動的に`@mention`できます。Route 2ではこの動作を説明しますが、実際のabsent-person markerは作成できません。
6. **Planner task capture `[Public Preview]`:** Notesのtasksを表示し、**Accept to sync**でPlannerに同期します。meeting Planner planでtasksをcreate、assign、queryするには**Prompt 24a**を使用します。
7. **Document/deck generation:** Word documentには**Prompt 24b-1** `[GA]`を実行します。document作成には数分かかり、**Ask Facilitator**でclarificationを求められる場合があります。任意のPowerPoint deckには**Prompt 24b-2**のみを使用します `[Public Preview]`。Phase 2でWord生成を開始し、Phase 3で事前生成済みの同一テナントcopyを確認または使用します。
8. **Loop file deprecation:** `@Facilitator`によるLoop **file** generationは2026年7月31日に終了したことを明示します。Live Loop **Notes**は `[GA]`のまま変更ありません。
9. **Private Meeting Copilot pane `[GA]`:** Teamsデスクトップアプリではpaneを開き、**Open private Copilot in new window**を使用してポップアウトし、そこで**Prompt 25**を実行します。Route 2Aでは、会議がTeams web/Edgeで開いている場合（たとえば`Start-TeamsAudioWindow.ps1`経由）は、代わりに会議ウィンドウ右側の**インラインCopilot pane**を使用します。そのpaneにはデスクトップポップアウト操作はありません。private gap checkingとshared Facilitator answersを対比し、Meeting Copilotの出力を2つのDOCX事前資料とSharePoint trackerと手動で照合します。Late-join catch-upは5分超で表示されます。1,300文字超にはOpen in Word、tablesにはOpen in Excelを使用します。

**Extended Facilitator Capabilities & Governance Reference Table（2026年12月）**

| Surface / control | Reference behavior | Badge |
| --- | --- | --- |
| Teams Mobile（iOS/Android） | 対面ディスカッション／action itemsを取得し、speaker attribution付きで文字起こしします。iOSの**Mic Mode = Standard**を設定します。 | `[GA]` |
| Teams Rooms | Front-of-room chat、live notes、timers。Teams Rooms Proはone-tap in-person notes、voice invocation、room readiness checksを追加します。 | Chat/notes/timers `[GA]`；in-person `[Public Preview]`、Rooms Pro |
| Verbal Phishing Protection | external-meeting monitoringと、social-engineering/share restrictionsのalerts。 | `[Public Preview]` |
| MCP tool/agent extensibility | Facilitatorをexternal apps/agentsおよびcross-app actionsに接続します。 | `[Expanding]` |
| Governance/platform limits | スケジュール済み会議のみ、1つのspoken language、暗号化されたsensitivity labelsはauto-agendaをブロック、live notesはPurview eDiscoveryに自動取得されず、copy/paste blockまたはwatermark設定を継承しません。 | Platform limit |

### Phase 3 — 会議後（4～5分）

**事前処理済み Recap と Word議事録の準備**

5分以上の文字起こし済み会議と `@Facilitator` Word document generationのクラウド処理には数分かかる場合があります。このデモではビデオ再生、Speakers timeline bars、Topics & Chapters、Video recap（録画・文字起こし済み10分以上が必要）を含む完全なRecap体験のため、**Recording + Live Transcription**を同時に有効にします。会議後のIntelligent Recap AI summary（AI notesとfollow-up tasks）には、サポートされる言語で文字起こしを行った、5分以上の会議が必要です。15～20分のライブ実行前に、同一テナントの会議を事前録画し、処理済み Recap と事前生成済み Word議事録をPhase 3に備えておきます。クラウド処理を待って、タイムドデモをブロックしないでください。

1. **Recap & Meeting Recaps `[GA]`:** meeting chat/calendarまたはTeamsサイドバーに固定された **Meeting Recaps**（過去30日）から**Recap**を開きます。**Speakers**、**Topics & Chapters**、`@` mentions、join/leave、screen shareのpersonalized timeline markersを確認します。
   - Route 1：real multi-person recordingsでは、distinct speaker barsとpersonalized markersを示します。
   - Route 2：single-mic synthetic playbackは1人の話者として表示されるため、spoken names/rolesを使用してnotesとtasksを説明します。
   - personalized name-mention（`@`）markerは、文字起こしで話された名前が参加者のTeams表示名と一致し、録画または文字起こしが有効な場合にのみ機能します。**Speakers** barsは、1つの合成されたvoiceから推測するrole labelではなく、実際に別々のTeams参加者を識別します。

2. **AI summary、Live Notes & Custom summary `[GA]`:** 会議後のAI summary（文字起こし5分以上）と、Facilitatorのlive co-authored Loop Notesを比較します。`Recap` → `Custom summary` → `Create template`で、**Prompt 26**を使用し、Decision Boundary、Covenant Impact、Top 5 Exceptions、ER-01–06 Owner Matrix、Held Tranche Conditionsを含む `FSI Credit Committee Minutes`を作成してから、**Preview** → **Save and Apply**します。

3. **Recap Copilot、証跡照合とエクスポート `[GA]`:** **Prompt 27**をRecap/Meeting Chat Copilotで実行します。録画済み会議の文字起こしと会議チャット（文字起こし後は会議前24時間までのチャットを含む）を参照できます。共有されたMeridian DOCX事前資料やSharePoint evidenceへ直接アクセスできないため、担当者、ステータス、日付を2つのDOCX事前資料とSharePoint `Evidence Request Tracker`と手動で照合し、1,300文字超には**Open in Word**、tablesには**Open in Excel**を示します。

4. **Formal minutes、deck、Planner sync & email:** Phase 2のWord議事録を確認するか、会議後の`@Facilitator`で**Prompt 28**を実行し、formal Word Meeting Minutes `[GA]`またはexecutive PowerPoint deck `[Public Preview]`を作成します。Notes task syncをPlanner `[Public Preview]`へ承認します。`Recap` → `Share` → `Share to email` `[GA]`で、Outlook recap email draftをデモし、**Save draft only — do not send**を選択します。

会議終了後、Recap成果物が利用可能になったら、

1. **Teams Intelligent Recap**を確認します。
2. New OutlookまたはOutlook on the webで、**Outlookカレンダーの同じ過去のイベント**を開きます。
3. カレンダーから会議要約、文字起こし、録画、共有ファイルリンクを含む**Outlook Calendar Meeting Recap**を表示します。
4. 録画を表示する場合は、この会議の録画を開始するか自動録画を有効にし、結果の録画がPresenterとして開いて再生できることを確認します。録画を表示しない場合はデモから録画を省略し、共有ファイルがPresenterからアクセス可能であることを確認します。この確認は、このTeams会議にのみ使用します。公式な対象外は、Teams以外の会議、アドホック通話、Teamsチャンネル会議、M365グループカレンダーです。

**Reference-only Recap variants**

- **Audio recap `[Public Preview]`:** 最大8つのスケジュール済み会議を対象にしたpodcast-style summary。OneDriveに60日間保存します。
- **Video recap `[GA]`:** 10分以上の録画と文字起こし済み会議が必要です。
- **文字起こしを保存しないIntelligent recap：** reference-onlyです。保存録画／文字起こしなしで**Allow Copilot and Facilitator = Only during the meeting**を使用します。これはデモの**During and after the meeting**設定とは異なります。
- **Meeting memory `[Preview / TAP]`:** reference-onlyです。言及前にテナントアクセスを確認します。

<details>
<summary><strong>確認例 — 任意 A の正解データ</strong></summary>

**Meridian & facility**

- Meridian Retail Group Pte. Ltd.；Standalone Pre-Close Credit Facility Review、2026-12-08 ～ 2026-12-15；18 Dec 2026 Pre-Close Credit Committee。
- Revolving Working Capital Facility：完全なSGD 25.0M。clearedまたはapprovedではありません。
- 調整後eligible borrowing base SGD 17.8M；conditional 60-day bridge SGD 18.0M（baseをSGD 0.2M上回る）；SGD 7.0M held；bridgeはapproved/readyではなく、held releaseは別判断です。

**Flash YTD & covenants**

- Revenue SGD 144.6M（+19.4%）、PBT SGD 5.1M（-27.8%）、Inventory SGD 28.9M（+41.2%）、Trade Receivables SGD 13.5M（+64.3%）。
- ICR `3.2x → 2.4x` vs `2.75x` soft trigger。
- Current Ratio `1.31x → 1.19x` vs `1.25x` minimum。
- DSO `58 → 63 days` vs `60-day` maximum。

**Top 5 & ER matrix**

- Exact Top 5 exposure：SGD 2,074,750：
  - PCJ-2612-01：SGD 1,250,000
  - PCJ-2612-02 V0006 OldTech：SGD 450,000
  - PCJ-2612-03A/B V0007 Harbour Legal：SGD 200,000
  - PCJ-2612-04：SGD 99,900
  - PCJ-2612-05A-C V0001 Pacific Freight：SGD 74,850
- ER-01：Open — Lidia Holloway — email deadline `17 Dec 2026, 17:00 SGT`とSharePoint tracker `18 Dec 2026, 12:00 SGT`がconflicting；Lee Guがarbitrates。
- ER-02：Partial — Isaiah Langer — `17 Dec 2026, 15:00 SGT`；verbal assuranceはunverified、GRN/procurement chainはmissing。
- ER-03：Open — Lidia Holloway — `17 Dec 2026, 17:00 SGT`；board disclosureとrate benchmark。
- ER-04：Blocked — Unassigned — `18 Dec 2026, 09:00 SGT`；SGD 6.4M inventory haircutsにはageingと署名済みMY/TH count sheetsが必要。
- ER-05：Open — Unassigned — due TBD；Harbour Legalのformal invoices、service-period mapping、scope、approvals。
- ER-06：Partial — Diego Siciliani — `17 Dec 2026, 12:00 SGT`；`FIN_POST_SG02`は4/7/11 Decのnight batchesで確認済み；named-operator attributionとremediation boundaryは未解決。

すべての会議またはCopilot出力をSharePoint `Evidence Request Tracker`と手動で照合してください。conditional bridgeまたはunresolved gateをapprovalまたはheld-tranche releaseに変換しないでください。

</details>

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

proactive Insightsが利用できない、またはインデックス未取得の場合、イベントで直接**Copilot Chat prep**を使用します。フォールバックにはPrompt #29のみを使用します。Chatフォールバックは、proactive Calendar Insightsカードが動作する証拠ではありません。
