**言語：** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · **日本語** · [한국어](../ko/prompt-pack.md)

[概要](./README.md) · [ラボガイド](./lab.md) · **プロンプトパック** · [講師ガイド](./instructor-guide.md) · [データプレビュー](./data-preview.md)

# Outlook & Teams Copilot 段階的与信・財務・監査プロンプトパック

[README](./README.md)、[ラボガイド](./lab.md)、[講師ガイド](./instructor-guide.md)と併せて使用します。

## 1. Stage 1 — スレッド要約

- **場所：** Outlook
- **ソース／スレッド：** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **状態：** **要約のみ — 番号付き引用をクリックし、メールを送信または変更しないでください。**

```text
与信アナリストとして行動してください。18 Dec 2026 Pre-Close Credit Committee向けに、Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impactメールスレッドを要約してください。メールを番号で引用し、正確な金額、比率、日付、担当者を保持してください。確認済み事実と未解決証跡を分離してください。ER-01の期限不一致やファイル要求を完了結果として扱わないでください。
```

## 2. Stage 1 — クロススレッド受信トレイトリアージ

- **場所：** Outlook の Copilot Chat
- **ソース／スレッド：** 売上高反転（5件）、ベンダー／支払例外（5件）、担保およびERPアクセス（4件）、12月18日委員会調整（4件）
- **状態：** **チャット分析のみ — メールボックスを変更しないでください。**

**実在する4つのメール件名：**

- `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
- `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
- `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`

```text
売上高反転、ベンダー例外、担保およびERPアクセス、18 Dec 2026 Credit Committeeを扱う最近の Meridian Retail Pre-Close Reviewメール全体から、委員会向けのTop 5 Pre-Close Exposure表を作成してください。PCJ-2612-01からPCJ-2612-05C、正確なSGD金額、調整後コベナンツ指標3件、ER-01のメール対リスト期限不一致、担当者不在を含めてください。✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting、… Unresolvedを使用してください。各ソースを引用してください。
```

## 3. Stage 1 — 正確な正解データへのフォローアップ

- **場所：** Outlook の Copilot Chat
- **ソース／スレッド：** 4つのOutlookスレッドすべてと、SharePointコベナンツおよび例外ブック
- **状態：** **質問への回答のみ — 引用を確認してください。**

```text
4つのOutlookスレッドとリンクされたSharePointコベナンツ／例外ブックから、正確なTop 5決算前エクスポージャー合計、調整後コベナンツ比率3件（ICR、Current Ratio、DSO）、ER-01の期限タイムスタンプ2件を独立して計算し、一覧にしてください。ラボガイドの`<details>` Ground Truthと比較できる簡潔な表で返し、各結果を引用し、カレンダー要約をソース引用の代わりに使用しないでください。
```

## 4. Stage 2 — エグゼクティブブリーフィングを使用したCopilotによる下書き作成

- **場所：** Outlook
- **ソース／スレッド：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **ソース／SharePoint：** `/Meridian_PreClose_Executive_Briefing.docx`
- **状態：** **下書きとして保存 — 送信しないでください。**

```text
/Meridian_PreClose_Executive_Briefing.docxを使用して、この与信委員会スレッドへの専門的な返信を下書きしてください。現在の事実ではSGD 25.0Mの完全更新は裏付けられないことを説明し、委員会に検討してもらうのは条件付き60日SGD 18.0Mブリッジ融資のみであると提案してください。SGD 7.0Mを保留し、ER-01からER-06までを未解決のままにします。コベナンツ比率と調整後借入ベースを引用してください。承認や完全な融資枠を約束しないでください。
```

## 5. Stage 2 — 下書きフォローアップ

- **場所：** Outlook 下書き作成画面
- **ソース／スレッド：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **ソース／SharePoint：** エグゼクティブブリーフィングと担保ブック
- **状態：** **下書きとして保存 — 送信しないでください。**

```text
下書きを簡潔で委員会向けにしてください。SGD 18.0Mブリッジ融資上限とSGD 17.8M調整後適格借入ベースとの差額であるSGD 0.2Mについて、明示的な文を1つ追加してください。18 Dec 2026委員会の前に、証跡担当者が各ERステータスを確認するよう依頼する文で締めてください。
```

## 6. Stage 2 — Copilotによる表現指導

- **場所：** Outlook
- **ソース／スレッド：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状態：** **指導のみ — 元メールを送信または変更しないでください。**
- **画面操作：** To/Cc をクリアして荒い文章を新しいメール返信下書きに貼り付けて選択し、インラインの Copilot メニューで **Get coaching**（またはツールバーの Copilot アイコン → **Coaching by Copilot**）をクリックして Tone、Reader Sentiment、Clarity を確認したうえで、下のプロンプトを実行します。

まず次の荒い文章を貼り付けます。

```text
財務チームは何も証明できておらず、時間を無駄にし続けています。Meridianの言い訳は容認できません。未完了の証跡を盾にせず、今すぐSGD 25.0Mの完全更新を進める必要があります。委員会が却下した場合、リレーションシップを妨害していることになります。
```

続いて実行します。

```text
この草稿について、Tone、Reader Sentiment、Clarityの観点で指導してください。非難的な表現を特定し、委員会の事実を保持しながら承認を約束しない、中立的で専門的な書き換え案を提案してください。送信したり、元メールを変更したりしないでください。
```

## 7. Stage 2 — 指導後の書き換えフォローアップ

- **場所：** Outlook 下書き作成画面
- **ソース／スレッド：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状態：** **下書きとして保存 — 送信しないでください。**

```text
荒い草稿を、冷静で説明責任を果たす委員会向け回答へ書き換えてください。正確な融資額と条件、コベナンツ上限、保留中の証跡、推奨案、条件付き承認、融資枠解放の区別を保持してください。
```

## 8. Stage 3A — Schedule with Copilot

- **場所：** 12月18日の委員会調整スレッドから開始する **New Outlook または Outlook on the web**
- **ソース／スレッド：** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **状態：** **下書きを保存 — 会議招待を送信しないでください。**
- **画面操作：** 最初に **Schedule with Copilot** をクリックして会議ウィンドウを開き、その会議ウィンドウ内の Copilot アジェンダ支援フィールドにアジェンダ最適化プロンプトを貼り付けます。会議下書きを保存するには、**Send のドロップダウン矢印 → Save as draft**を使用し、**Send**は押しません。

```text
この与信委員会スレッドから、与信委員会長、与信責任者、財務統制責任者、与信アナリスト、リレーションシップ責任者向けの30分の決算前事前調整会議を下書きしてください。コベナンツ調整、5つの例外グループ、ER-01からER-06まで、ERPおよび担保ゲート、保留するSGD 7.0Mに対する条件付きSGD 18.0Mブリッジ融資をアジェンダに含めてください。会議を承認したり、委員会承認を約束したりしないでください。
```

## 9. Stage 3A — Schedule follow-up

- **場所：** New Outlook または Outlook on the web の会議下書き
- **ソース／SharePoint：** `Evidence Request Tracker`
- **状態：** **下書きを保存 — 送信しないでください。**

```text
参加者、期限、担当者には委員会スレッドとSharePoint Evidence Request Trackerのみを使用してください。ER-01の期限不一致、ER-04とER-05はUnassigned、ER-06は共有プロファイルの統制ゲートとして表示してください。委員会記録を融資枠承認と分離してください。
```

## 10. Stage 3B — Calendar Event Form agenda draft

- **場所：** New OutlookまたはOutlook on the web → **Calendar → New event**
- **ソース／アセット：** `/Meridian_PreClose_Executive_Briefing.docx`
- **状態：** **下書きとして保存またはDiscard — 絶対に送信しないでください。**
- **画面操作：** 最初に会議タイトルとデモ参加者を入力します。イベント説明欄でCopilotを開き（**Alt+I**またはCopilotアイコン）、**Auto draft an agenda**を選択し、`/`を入力して `/Meridian_PreClose_Executive_Briefing.docx` を選択し、アジェンダを調整します。その後、**Adjust the tone or length**と `< Previous` / `Next >` を実演します。選択したアジェンダをイベント説明欄に挿入するには **Keep it** を選択し、挿入しない場合は **Discard** を選択します。下書きを保存するには、**Send のドロップダウン矢印 → Save as draft**を使用し、**Send**は押しません。

```text
/Meridian_PreClose_Executive_Briefing.docxを使用して、Meridianの与信・財務・監査チーム向けの簡潔な決算前会議アジェンダを下書きしてください。コベナンツ調整、Top 5例外グループ、ER-01からER-06まで、ERPおよび担保ゲート、条件付きSGD 18.0Mブリッジ融資と保留するSGD 7.0Mを含めてください。委員会向けの表現を保ち、完全なSGD 25.0M更新または保留中の融資枠を承認済みとして表現しないでください。
```

## 11. Stage 3C — Block personal Focus Time in Outlook Calendar Copilot Chat

- **場所：** OutlookカレンダーのCopilot Chat
- **カレンダー範囲：** 発表者自身のプライマリカレンダーのみ
- **状態：** **個人の0-attendeeブロックを保存 — 招待は送信しません。**
- **安全確認：** 45分ブロックはER-01～06の確認用です。必要に応じて授業後にテストブロックを削除します。

```text
Meridian ER-01からER-06を確認するため、マイプライマリカレンダーに個人の45分Focus Timeイベントをブロックしてください。0-attendeeの招待なしの個人Focus Timeのみを作成します。招待を送信したり、イベントに参加者を追加したりしないでください。
```

## 12. Stage 3C — Chat-Assisted Scheduling slot check

- **場所：** OutlookカレンダーのCopilot Chat
- **カレンダー範囲：** Lee GuとLidia Holloway、最大2名
- **状態：** **提案スロットのみプレビュー — 絶対に送信しないでください。**

```text
ER-01の期限不一致を調整するため、Lee GuとLidia Hollowayの30分スロットをfree/busyから確認し、提案してください。参加者は最大2名のみ使用してください。提案スロットをプレビューし、送信、予定、予約を行わないでください。
```

## 13. Stage 3D — Calendar Instructions natural-language rule

- **場所：** OutlookカレンダーのCopilot Chat
- **状態：** **Copilot確認カードで停止 — Approveを絶対にクリックしないでください。**
- **Settings確認：** **Settings → Copilot → Calendar instructions**を読み取り専用で確認し、授業前にテナントのロールアウト状況を確認します。

```text
空いているときにPatti FernandezからのCredit Committee招待を自動承認してください。
```

確認カードで停止します。ルールを承認しないでください。ルールを後で削除しても、すでにトリガーされたアクションは取り消されません。

## 14. Stage 4 — Teams Catch-Up in `Audit-and-Exceptions`

- **場所：** Microsoft Teams
- **ソース／チャンネル：** `Audit-and-Exceptions`
- **ソース／スレッド：** 12 Dec 2026, 11:00 SGTに投稿された調整ディスカッション。11:45、12:25、13:05の返信を含む
- **状態：** **Catch-Upの閲覧のみ — Teamsに投稿しないでください。**

```text
この12 Dec 2026 Audit-and-Exceptionsディスカッションを要約してください。5つの例外グループ、正確な合計SGD 2,074,750、担当者、ステータス、期限を特定してください。すべての引用をクリックし、ER-04とER-05はUnassignedとマークしてください。下書きや口頭の主張から完了を推定しないでください。
```

## 15. Stage 4 — Audit citation check

- **場所：** Microsoft Teams
- **ソース／チャンネル：** `Audit-and-Exceptions`
- **ソース／SharePoint：** `Exception Exposure Schedule` と `Evidence Request Tracker`
- **状態：** **引用監査のみ — Teamsに投稿しないでください。**

```text
PCJ-2612-01からPCJ-2612-05Cについて、確認済みの仕訳事実と未解決証跡を分離してください。各金額の裏付けとなる正確な投稿／返信またはSharePoint行を引用してください。V0006 OldTech（SGD 450,000、ER-02 Partial）は再有効化申請と口頭保証しかなく、完全なGRN／調達チェーンがないため、口頭保証を根拠にエクスポージャーを減額しないでください。V0007 Harbour Legal（SGD 200,000、ER-05 Open/Unassigned、期限TBD）には正式請求書識別子2件、サービス期間対応、委任範囲、承認記録が必要なので、クローズしないでください。V0001 Pacific Freight（SGD 74,850）にはPO／受領証跡と閾値回避テストが必要で、データだけで動機を推定しないでください。ER-03 OpenとFIN_POST_SG02 ER-06 Partialを保持してください。
```

## 16. Stage 4 — Teams Catch-Up in `Collateral-and-IT-Controls`

- **場所：** Microsoft Teams
- **ソース／チャンネル：** `Collateral-and-IT-Controls`
- **ソース／スレッド：** 13 Dec 2026, 09:30 SGTに投稿された担保およびERPタイムライン。10:15と10:55の返信を含む
- **状態：** **Catch-Upの閲覧のみ — Teamsに投稿しないでください。**

```text
この13 Dec 2026 Collateral-and-IT-Controlsディスカッションを要約してください。FIN_POST_SG02を4 Dec、7 Dec、11 Decにまたがって追跡し、PCJ-2612-03A/B、PCJ-2612-04、PCJ-2612-01と関連付け、統制ゲートを財務エクスポージャーとは別に保持してください。11 Dec 23:48の反転とER-06のPartial状態を引用してください。名義オペレーターと是正範囲が確認されるまで、アクセスログを完了済みとして扱わないでください。
```

## 17. Stage 4 — Verified facts versus unverified speech

- **場所：** Microsoft Teams
- **ソース／チャンネル：** `Audit-and-Exceptions` と `Collateral-and-IT-Controls`
- **状態：** **分類のみ — Teamsに投稿しないでください。**

```text
次の項目のみを一覧にしてください。
1. 選択した投稿／返信またはSharePointソースに直接裏付けられた確認済み事実。
2. 不完全な証跡ギャップ。V0006 OldTech（再有効化申請と口頭保証のみ。完全なGRN／調達チェーンがなく、口頭保証を根拠にエクスポージャーを減額しない）、V0007 Harbour Legal（重複要約のみ。正式請求書識別子2件、サービス期間対応、委任範囲、承認記録が不足）、V0001 Pacific Freight（PO／受領証跡とSGD 25,000二重承認閾値回避のテストが必要。データだけで主観的動機を推定しない）。
3. FIN_POST_SG02について確認済みの共有アカウント事実と未解決の名義ユーザー帰属。
4. 担当者がいない項目。特にER-04とER-05。
✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting、… Unresolvedを使用してください。各行を引用してください。
```

## 18. Stage 5 — Rewrite messy escalation notes

- **場所：** Teams `General`チャンネル作成ボックス
- **ソース／チャンネル：** `General`
- **状態：** **書き換えのみ — Postまたは送信しないでください。**

[ラボガイド](./lab.md)から元のメモを貼り付けてから、次を実行します。

```text
Teams作成ボックス内だけで書き直してください。すべての正確な金額、12月18日の委員会タイミング、ER-01からER-06までのステータスを保持してください。✓ Confirmed、≈ Inferred、? Assumed、⇄ Conflicting、… Unresolvedを使用してください。ER-04とER-05はUnassignedとしてください。未解決の各項目について、担当者と次のアクションを末尾に示してください。承認表現を追加したり、ブリッジ融資を準備完了と呼んだりしないでください。
```

## 19. Stage 5 — Concise professional adjustment

- **場所：** Teams `General`チャンネル作成ボックス
- **ソース／チャンネル：** `General`
- **状態：** **調整のみ — Postまたは送信しないでください。**

```text
書き換えをConciseに調整し、続いてProfessionalに調整してください。与信、財務、監査の対象読者向けのハイレベル委員会要約を作成してください。正確なER担当者、期限、ステータスラベルを保持し、SGD 25.0Mの更新を条件付きSGD 18.0Mの60日ブリッジ融資および保留するSGD 7.0Mトランシェとは分けてください。
```

## 20. Stage 6 — M365 Copilot cross-app synthesis

- **場所：** Teams — M365 Copilotクロスアプリチャット
- **ソース／Outlook：** 売上高反転レビュー、ベンダー／支払例外、担保およびERPアクセス、12月18日委員会調整の4スレッドグループ
- **ソース／Teams：** `General`、`Audit-and-Exceptions`、`Collateral-and-IT-Controls`
- **ソース／SharePoint：** エグゼクティブブリーフィング、IT／担保メモ、コベナンツブック、例外ブック、担保ブック、Evidence Request Tracker、Credit Committee Decision Log
- **状態：** **チャット結果のみ — 会議、メール、投稿アクションを実行しないでください。**

```text
与信委員会の書記として行動してください。4つのOutlookスレッド、3つのTeamsチャンネル、記載されたSharePointブリーフィング、ブック、リスト全体を通して、クロスチャンネルの不一致と未解決項目をすべて特定してください。1ページの18 Dec Credit Committee Pre-Read & Action Matrixを作成してください。各行にStatus Label、正確なソース引用、エクスポージャーまたは比率、担当者、期限、次のアクション、委員会への影響を示してください。完全なSGD 25.0M更新を、条件付きSGD 18.0Mの60日ブリッジ融資とは分けてください。ブリッジ融資を承認済みまたは準備完了として提示しないでください。
```

## 21. Stage 6 — Pre-Read follow-up

- **場所：** Teams — M365 Copilotクロスアプリチャット
- **ソース／全体：** 4つのOutlookスレッド、3つのTeamsチャンネル、SharePoint証跡
- **状態：** **出力の確認のみ — 送信／投稿／予定作成アクションを実行しないでください。**

```text
ページを委員会判断の依存関係順に並べてください：コベナンツ、5つの例外グループ、ER-01～06、ERP統制ゲート、担保枠、保留トランシェ。PCJとERの合計を正確に照合してください。最終列を「Release / Hold / Escalate」とし、ER-01の不一致である17 Dec 2026, 17:00 SGT対18 Dec 2026, 12:00 SGTを含めてください。各引用を正確なメール、Teams投稿／返信、SharePoint項目にリンクしてください。
```

## 22. Optional A — Meeting Copilot during the meeting

- **場所：** Meeting Copilotが有効なLive Teams会議
- **ソース／会議：** カレンダー、文字起こし、会議チャット
- **状態：** **ライブ要約のみ — 招待または会議アクションを実行しないでください。**

```text
これまでに議論された判断、未完了証跡ゲート、担当者、期限を一覧にしてください。確認済み事実と未検証の発言を分離し、ER-04とER-05はUnassignedとマークしてください。会議証跡とSharePoint ERトラッカーを引用してください。
```

## 23. Optional A — Meeting follow-up

- **場所：** Live Teams会議
- **ソース／会議：** 会議チャットと関連SharePointソース
- **状態：** **ライブ会議のレビューのみ — 承認しないでください。**

```text
委員会の境界を要約してください。SGD 25.0Mは承認済みではなく、条件付きブリッジ融資は60日間のSGD 18.0Mであり、SGD 7.0Mは引き続き保留されています。調整後借入ベースSGD 17.8Mとの差額であるSGD 0.2Mを確認し、次のアクションを一覧にしてください。
```

## 24. Optional A — Post-meeting Intelligent Recap / Outlook Calendar Recap

- **場所：** 会議後のTeams Intelligent Recap、その後、同じ過去のイベントをOutlookカレンダーで開く
- **ソース／会議：** 出席者、文字起こし、会議チャット、リンクされたSharePoint証跡
- **事前確認：** Live Transcriptionを有効にしたプライベートなスケジュール済みTeamsデモ会議を使用し、主催者と全参加者が承認済みの非共有デモIDであることを確認します。共有デモアカウントを含む会議は再利用しません。Teams AI summary/Recapの閾値を満たすため、会議は最低5分以上にします。授業前に **Recording（録画）** を有効にし、共有ファイルがPresenterからアクセス可能であることを確認します。
- **状態：** **会議後のRecap確認のみ — 会議または融資枠を承認しないでください。**
- **Outlook確認：** New OutlookまたはOutlook on the webで、同じ過去のイベントを開き、会議要約、文字起こし、録画、共有ファイルリンクを含むMeeting Recapを表示します。公式な対象外は、Teams以外の会議、アドホック通話、Teamsチャンネル会議、M365グループカレンダーです。

```text
判断、担当者、期限、ステータス、ソース引用、委員会への影響を含む、証跡に基づく要約を作成してください。条件付きブリッジ融資または未解決のERゲートを承認に変換しないでください。完全更新とブリッジ融資の区別を保持してください。
```

## 25. Optional C — Prepare for your meeting Copilot Chat fallback

- **場所：** New OutlookまたはOutlook on the webで、すでに予定済みの会議イベントから直接開くCopilot Chat
- **前提：** 発表者がアクセスできる、事前確認済みの今後の1対1または内容の多いデモ会議を使用します。主催者と参加者を事前確認し、承認済みの非共有デモIDのみを使用します。共有デモアカウントを含む会議は再利用しません。共有デモアカウントに招待を送信しないでください。未送信の下書きではInsightsはトリガーされません。授業前にMicrosoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settingsを確認します。
- **状態：** **フォールバックのみ — proactive Insightsが利用できない、またはインデックス未取得の場合に使用してください。これはCalendar Insightsカードが動作する証拠ではありません。**

```text
会議の詳細と、利用可能な関連メール、文書、会議コンテキストを使用して、この予定済みの会議に備えてください。概要、未完了のタスクとアクション、関連トピック、利用可能なRecapコンテキストを示してください。ソースを引用し、不足またはインデックス未取得の情報を明確に示してください。招待を送信したり、会議を変更したりしないでください。
```

Copilotが提案し、チームが検証します。研修演習専用であり、与信、監査または法務の助言ではありません。
