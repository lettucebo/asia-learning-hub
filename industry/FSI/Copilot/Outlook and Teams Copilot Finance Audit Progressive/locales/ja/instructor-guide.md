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
- メインの52分手順では、すべての送信、投稿、会議招待アクションを無効のままにします。
- 複数参加者のメール返信と会議招待（Stage 2、3A、3B、3Cスロット検索）は、**Save draft／プレビューのみ**で、共有デモアカウントには送信しません。
- 個人の0-attendeeカレンダーブロック（3C Focus Timeと3D Auto-Rescheduleテスト）は、発表者自身のプライマリカレンダーにのみ保存し、招待は送信しません。必要に応じて授業後にテストブロックを削除します。
- Calendar Instructions（3D）はCopilot確認カードで停止し、**Approveをクリックしません**。Settingsは読み取り専用で確認し、授業前にテナントのロールアウト状況を確認します。
- 任意Aと任意Cでは、プライベートなスケジュール済みTeamsデモ会議と、すでにスケジュール済みの今後の会議のいずれも、主催者と参加者に承認済みの非共有デモIDのみを使用するよう事前確認します。共有デモアカウントを含む会議は再利用しません。
- 任意Cでは、Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settingsを確認し、予定済みで事前確認済みの今後の1対1または内容の多いデモ会議を用意します。

## 推奨する52分の進行表

| 時間 | 所要時間 | フェーズ | 重点 |
| --- | --- | --- | --- |
| 0～6分 | 6分 | 準備 | 歓迎、Meridian決算前ストーリー、Outlook／Teams／SharePointアクセス確認、7要素のプロンプト構成。 |
| 6～14分 | 8分 | Stage 1 | 売上高反転のSummary by Copilot、18通のメールトリアージ、Top 5／ER-01正解データ。 |
| 14～24分 | 10分 | Stage 2 | `/`参照エグゼクティブブリーフィング下書きと、強い表現の草稿に対するCoaching by Copilot。 |
| 24～34分 | 10分 | Stage 3 | 3A meeting draftと、選択した3B～3Dカレンダーアジェンダ、Focus Time、スロット、自動化ハイライト。 |
| 34～44分 | 10分 | Stage 4 | `Audit-and-Exceptions`と`Collateral-and-IT-Controls`で選択したCatch-Upディスカッション、引用監査。 |
| 44～52分 | 8分 | Stage 5 | `General`で雑然としたメモを書き換えて調整し、未送信の基準を維持する。 |

任意 A、B、C は余剰時間または持ち帰り課題として52分コア手順の外で使用します。コア手順を超過させないでください。
任意 A は独立した15～20分の3フェーズモジュール（セッション前／セッション中／セッション後）です。セッション前に同一テナントのRecapを1件事前処理し、Word議事録を事前生成してください。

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
- **注意：** 共有アカウントの返信と招待は下書き／プレビュー状態に保ちます。

### Stage 1 — Outlook スレッド要約・受信トレイトリアージ

- **説明：** 件名 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact** のメールスレッドを開き、**Summary by Copilot** を使用します。最初のレビューでは一般的な決算前要約ではなく、`PCJ-2612-01` を見つける必要があります。その後、4つの実在する件名グループにわたる18通のメールを相互照合します。
- **質問：** 「どの証跡が確認済みで、メールとトラッカーが一致しないためどのER項目が未解決のままですか。」
- **注意：** 受講者は番号付き引用をクリックする必要があります。正解データはSGD 2,074,750、ICR 3.2x → 2.4x（対2.75x未達）、Current Ratio 1.31x → 1.19x（対1.25x未達）、DSO 58 → 63（対60超過）、ER-01の17 Dec 17:00対18 Dec 12:00の不一致です。

### Stage 2 — CopilotによるOutlook下書き作成・表現指導

- **説明：** **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** メールスレッドで `/` を使用し、`/Meridian_PreClose_Executive_Briefing.docx` を参照します。下書きでは完全なSGD 25.0M融資枠を約束せず、条件付きSGD 18.0Mブリッジ融資の検討を推奨します。
- **質問：** 「非難的なメモを、証跡を求めつつ判断境界を保持する表現へどう書き換えますか。」
- **注意：** 意図的に強い草稿は、Tone、Reader Sentiment、Clarityを示すためだけに使用します。下書き保存状態を維持し、指導後の書き換えにSGD 0.2Mの借入ベース差を含めて確認します。

### Stage 3 — Outlook カレンダー & Schedule with Copilot

- **説明：** 既定では10分で3Aと選択した3B～3Dハイライト1～2件を実行します。シーケンスが安定している場合のみ、リハーサル済みの完全な3A～3Dを実行します。3Dを選択する場合は、まず3Cを完了するか、発表者自身のプライマリカレンダーに事前作成して検証済みの0-attendee個人Focus Timeブロックを用意します。Calendar Instructionsは単独で実行できます。
- **3A — Email → Meeting Draft：** 18 Dec Credit Committee Alignmentメールスレッドから開始します。Schedule with Copilotが件名、参加者、スレッドコンテキストから30分の下書きを作成します。ER-01～06を手動で照合し、下書きとして保存するだけにします。**Send のドロップダウン矢印 → Save as draft**を使用し、**Send**は押しません。
- **3B — Calendar Event Form：** Calendar → New eventから直接開始します。最初に会議タイトルとデモ参加者を入力します。これはAuto draft an agendaを表示するために必要です。説明欄のCopilotを開き、Auto draft an agendaを選択し、`/`で `/Meridian_PreClose_Executive_Briefing.docx` を選択して調整します。tone/lengthコントロールを表示します。選択したアジェンダをイベント説明欄に挿入するには **Keep it** を選択し、挿入しない場合は **Discard** を選択します。下書きを保持するには、**Send のドロップダウン矢印 → Save as draft**を使用し、**Send**は押しません。
- **3C — Copilot Chat in Calendar：** 発表者自身のプライマリカレンダーで、ER-01～06を確認するための45分0-attendee個人Focus Timeイベントを設定します。続いてER-01の競合を調整するLee GuとLidia Hollowayの30分スロットをプレビューします。送信しません。
- **3D — Calendar Automation：** Automatically Reschedule Eventsには、まず3Cを完了するか、発表者自身のプライマリカレンダーに事前作成して検証済みの0-attendee個人Focus Timeブロックが必要です。発表者自身のプライマリカレンダーで、3Cで保存したブロック、または事前作成して検証済みの0-attendee個人Focus Timeブロックを開き、Automatically Reschedule EventsとBusy/OOF競合処理を個人または1対1の範囲で有効にし、許容曜日／時刻とopen fallback slotを設定し、保存してから競合する個人Busyイベントに対して移動を実演します。移動とログを**Outlook Notifications pane**で確認します。Calendar Instructionsは単独で実行でき、確認カードで停止し、Approveをクリックしません。Settingsは読み取り専用で確認します。
- **質問：** 「どの3A～3Dアクションが下書き／プレビューのまま、どの個人カレンダーアクションが発表者のプライマリカレンダーに留まりましたか。」
- **注意：** 会議オーナーを示す前に、ER-01の競合する期限タイムスタンプを照合します。共有アカウント招待を送信したり、3C/3Dの個人ブロックに招待を追加したりしません。公式なAuto-Reschedule対象にTentative競合は含まれず、個人/1対1のみです。Busy/OOF競合が対象です。

### Stage 4 — Teams チャンネルCatch-Up・引用監査

- **説明：** `Audit-and-Exceptions` の第4件（最新）Lee Gu（`"please reconcile all five exception groups..."`、`12 Dec 2026, 11:00 SGT`）と、`Collateral-and-IT-Controls` の第4件（最新）Diego Siciliani（`FIN_POST_SG02` ERP アクセス時系列、`13 Dec 2026, 09:30 SGT`。担保計算はAlex Wilberによる第3件）を開きます。チーム全体ではなく、これらの返信を要約します。
- **質問：** 「何が確認済みで、どれが未検証の口頭主張で、どれに担当者がいませんか。」
- **注意：** V0006 OldTech（`PCJ-2612-02`、SGD 450,000、ER-02 Partial）は再有効化申請と口頭保証しかなく、完全なGRN／調達チェーンがないため、口頭保証でエクスポージャーを減額しません。V0007 Harbour Legal（`PCJ-2612-03A/B`、SGD 200,000、ER-05 Open & Unassigned、Due TBD）は正式請求書識別子2件、サービス期間対応、委任範囲、承認記録が不足しているため、クローズしません。V0001 Pacific Freight（`PCJ-2612-05A-C`、SGD 74,850）はPO／受領証跡と閾値回避テストが必要ですが、データだけで動機を推定しません。共有アカウント `FIN_POST_SG02` は12月4日、7日、11日の夜間バッチで使用されたことを確認しますが、名義オペレーター帰属と是正範囲は未解決です。ER-04とER-05には担当者がありません。Teams はタイムスタンプをローカルタイムゾーンに変換し、最近の投稿では曜日と時刻のみが表示される場合があります（完全な日付はカーソルを合わせて確認）。Outlook はシード時刻を表示するため、Teams は投稿者／冒頭文、Outlook は正確な件名で特定してください。

### Stage 5 — Teams 作成ボックスによる書き換え・エスカレーション投稿

- **説明：** 雑然としたメモを `General` チャンネルの作成ボックスに貼り付けます。Copilot Rewrite と Adjust → Concise／Professional を使用しますが、投稿して基準を置換しません。
- **質問：** 「どの書き換えがすべての金額とステータスラベルを保持しつつ、PartialまたはBlockedの証跡ゲートを準備完了に変換しないでしょうか。」
- **注意：** 書き換えには正確なER担当者、期限、条件付きSGD 18.0Mブリッジ融資を含めます。準備完了の約束や完全更新の発表にはしません。

### 任意 A — 3フェーズ Teams Meeting Copilot、Facilitator & Intelligent Recap（15～20分）

- **説明：** 完全なスケジュール会議フローをデモします。フェーズ1で専用会議と6分アジェンダを準備し、フェーズ2で共有FacilitatorとプライベートMeeting Copilotを対比し、フェーズ3で事前処理済みのRecap、Custom Summary、正式なWord議事録、Planner sync、email draftを確認します。Stage 3のOutlook下書きは保存したまま送信しません。スタンドアロンのOutlookカレンダー proactive Insights の操作手順については、任意 C を参照してください。
- **事前準備とFresh-CDX準備：**
  - Live Route 1とRoute 2の会議を別に用意するか、専用会議をリセットして新しいリハーサルを行います。Loop、Teams recording/transcription、Facilitator、該当するMicrosoft 365 Copilotライセンスを確認し、Planner/PowerPointデモのみTeams Public Previewを有効にします。
  - Route 1：承認済みのPresenter/Partnerテストアカウントと、任意で招待済み不在の承認済みアカウントのみを招待します。招待を**Send**し、事前資料DOCXファイル2つを共有し、オーガナイザー以外の参加者が少なくとも1名参加してアジェンダ自動抽出が実行できることを確認します。Presenter/Partnerが実際に話す正確な言語を選択します。日本語で話す場合は **日本語（実際に話す言語）**、English scriptの場合は **English** を選択します。タイムド交互発言ではRecording/Live Transcriptionを少なくとも5.5～6分間有効にし、不在アカウントの正確なTeams表示名を文字起こし／`@` evidenceに一致させるため2～3回読み上げます。
  - Route 2：オーガナイザーのみのスケジュール会議を保存し、English scriptまたは同梱のEnglish `optional-a-audio`トラック（`recap-5m30s` / `live-90s`）を使用する場合は **English** を選択し、ツール不要のsolo read-aloud fallbackでRoute 1の日本語ダイアログを読み上げる場合は **日本語（実際に話す言語）** を選択します。Allow Copilot and Facilitator = During and after the meeting、Facilitator = On、Recording/Live Transcription = on、Edge再生時はcamera offとし、4トピックのアジェンダを`@Facilitator`でシードします。言語が一致しないとAI notesは生成されません。必要に応じてツール不要のfallbackを使用し、Route 1の4ブロックをすべて話者名とrole prefixを付けて5.5～6分かけて読み上げます。
  - `recap-5m30s.wav/mp3`を生成し、[`任意A audio README`](../../data-files/optional-a-audio/README.md)と`Start-TeamsAudioWindow.ps1`を使用します。Live Transcriptionで**Meeting opening cue**、続いて**Meeting closing cue**を確認します。授業前に同一テナントのRecapを事前処理し、Word議事録を事前生成します。AI summaryとWord出力には数分かかる場合があります。
- **質問：** 「共有チームメイトはどこで全員向けに動作し、プライベートpaneはどこでプライベートのままにするべきですか。」「どの話者／タイムラインマーカーが実在し、どれがsynthetic single-mic attributionですか。」「どの結果がRecap/model claimで、どのowner/status/dateがSharePoint trackerのGround Truthですか。」
- **Watch-for coaching：**
  - **Facilitator vs Copilot：** FacilitatorはChat/Loop Notesで共有され、public agenda/Q&A/tasksを開始できます。Meeting Copilotはプライベートでcatch-up向けで、Word/Excelへエクスポートできます。Teamsデスクトップアプリではdesktop pop-outを利用できます。Route 2AのTeams web/Edgeではdesktop pop-outではなく右側のインラインpaneを使用します。Meeting CopilotとRecap Copilotは文字起こし／チャット範囲を参照し、共有DOCX／SharePointファイルを直接読み取りません。会議チャットでファイルを共有しても、内容はこれらのpaneに追加されません。
  - **Route markers：** Route 1の複数人アカウントは、real distinct Speaker barsとpersonalized `@` markersを作成します。Route 2はsingle synthetic microphone speakerのため、speaker identityではなくspoken name/role cuesがsolo notesを支配します。personalized `@` markersは、話された名前が参加者のTeams表示名と一致し、録画または文字起こしが有効な場合にのみ機能します。
  - **Recap limits：** `Meet now`はFacilitatorをサポートしません。`live-90s`は、5分AI-summary最小要件を下回る1分間のprivate-Copilot fallbackです。Intelligent Recap AI summary（AI notesとfollow-up tasks）には、サポートされる言語で文字起こしを行った、少なくとも5分間の会議が必要です。このデモではRecording + Live Transcriptionを有効にして、ビデオ再生、Speakers bars、Topics & Chapters、および録画・文字起こし済み10分以上の会議で利用できるVideo recapを含む完全なRecapを示します。Meet nowが文字起こしベースのIntelligent Recapを一切サポートしないとは主張しないでください。
  - **GA vs Preview：** Recording/transcription、agenda/timers、Live Loop Notes、shared Q&A、absent mentions、Wordは`[GA]`、Planner task syncとPowerPointは`[Public Preview]`と明示し、Teams Mobile/Rooms、Verbal Phishing Protection、MCP、tenant togglesはreference itemsとして正確に示します。
  - **会議後：** 会議終了後、Recap成果物が利用可能になったらTeams Intelligent Recapを確認します。録画または共有ファイルリンクを表示する場合は、授業前に**Recording（録画）**を有効にし、共有ファイルがPresenterからアクセス可能であることを確認します。続いて、New OutlookまたはOutlook on the webで、同じ過去のイベントをOutlookカレンダーに開き、会議要約、文字起こし、録画、共有ファイルリンクを含むMeeting Recapを表示します。対象外は、Teams以外の会議、アドホック通話、Teamsチャンネル会議、M365グループカレンダーです。
- **Deprecation：** `@Facilitator`によるLoop **file** generationは2026年7月31日に終了したことを明示します。live Loop **Notes**はGAのまま影響を受けません。
  - **Evidence boundary：** Facilitatorはorganizer-only attendanceまたは暗号化されたsensitivity labelではアジェンダを自動抽出できません。Recapは証跡を誤分類または省略する場合があります。ER-01～ER-06、PCJ totals、covenant values、facility boundariesをtrackerと手動で照合します。conditional SGD 18.0M bridgeをready/approvedと呼ばず、SGD 7.0Mをreleaseせず、完全なSGD 25.0M renewalはun-clearedのままにします。
### 任意 C — Outlook カレンダー Meeting Prep（`Prepare for your meeting with Copilot`）

- **前提：** 発表者がアクセスできる、すでに予定済みで事前確認済みの今後の1対1または内容の多いデモ会議を使用します。主催者と参加者を事前確認し、承認済みの非共有デモIDのみを使用します。共有デモアカウントを含む会議は再利用しません。共有デモアカウントへの招待送信は行わず、未送信の下書きではInsightsはトリガーされません。授業前に、Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settingsを確認します。
- **説明：** New OutlookまたはOutlook on the webで予定済みの会議イベントを開き、上部の**Prepare for this meeting** Insightsカードを確認します。
- **注意：** Overview、Tasks、Actions、Recap、Topics、関連するメール／文書を確認します。カードの残りを展開するには**Show more**を使用し、Copilot Chatで準備を続けるには**suggested prompt（提案プロンプト）**を選択します。
- **フォールバック：** proactive Insightsが利用できない、またはインデックス未取得の場合、イベントから直接Copilot Chatで準備します（Prompt #29）。Chatフォールバックは、proactive Calendar Insightsカードが動作する証拠ではないことを明確にします。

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
