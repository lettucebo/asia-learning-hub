**언어:** [English (Primary)](../../instructor-guide.md) · [简体中文](../zh-CN/instructor-guide.md) · [繁體中文](../zh-TW/instructor-guide.md) · [日本語](../ja/instructor-guide.md) · **한국어**

[개요](./README.md) · [실습 가이드](./lab.md) · [프롬프트 팩](./prompt-pack.md) · **강사 가이드** · [데이터 미리보기](./data-preview.md)

# 강사 가이드

## 세션 전 준비

- 모든 학습자에게 M365 Copilot 라이선스가 있는지 확인합니다.
- New Outlook 또는 Outlook on the web와 Teams를 사용할 수 있으며 발표자가 `Meridian Credit & Audit Workspace`를 열 수 있는지 확인합니다.
- SharePoint DOCX 자산 두 개, 제공된 통합 문서 세 개, `Evidence Request Tracker` 및 `Credit Committee Decision Log`를 확인합니다.
- 네 개의 Outlook 스레드에 18개 이메일이 있고 매출 취소 스레드에 예상된 `Summary by Copilot` 인용이 표시되는지 확인합니다.
- 세션 전에 [프롬프트 팩](./prompt-pack.md)에서 프롬프트 하나를 실행하고 성공한 Copilot 결과를 예비 화면으로 열어 둡니다.
- ER-01 마감일 충돌, 다섯 개 예외 그룹 및 전면 갱신 대 브리지 문구를 리허설합니다.
- 핵심 52분 경로에서는 모든 Send, Post 및 meeting invite 작업을 비활성화된 상태로 둡니다. 다중 참석자 이메일 회신과 미팅 초대(Stage 2, 3A, 3B 및 3C 슬롯 검색)는 공유 데모 계정에 초안 저장 / 미리보기만 사용하고 절대 발송하지 않습니다.
- 개인 0-attendee 캘린더 블록(3C Focus Time 및 3D Auto-Reschedule 테스트)은 발표자 본인의 주 캘린더에만 저장합니다. 초대를 보내지 않으며 수업 후 원하면 테스트 블록을 삭제합니다.
- Calendar Instructions(3D)는 Copilot confirmation card에서 멈추고 **Approve를 절대 클릭하지 않습니다**. Settings는 읽기 전용으로 확인합니다. 수업 전에 테넌트 롤아웃 가용성을 확인합니다.
- Optional A와 Optional C 모두 주최자와 참석자를 권한이 부여된 비공유 데모 신원으로 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다.
- Optional C에서는 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**를 확인하고 Presenter가 액세스할 수 있는 이미 예약된 사전 점검 완료 예정 1:1 또는 콘텐츠가 풍부한 데모 미팅을 준비합니다.

## 권장 52분 진행표

| 시각 | 소요 시간 | 단계 | 초점 |
| --- | --- | --- | --- |
| 0–6분 | 6분 | 준비 | 환영 인사, Meridian 마감 전 스토리, Outlook/Teams/SharePoint 접근 확인 및 7개 요소 프롬프트 공식. |
| 6–14분 | 8분 | Stage 1 | 매출 취소 Summary by Copilot, 18개 이메일 분류 및 상위 5개/ER-01 기준 데이터. |
| 14–24분 | 10분 | Stage 2 | `/`로 참조한 임원 브리핑 초안과 직설적인 초안에 대한 Coaching by Copilot. |
| 24–34분 | 10분 | Stage 3 | 3A 미팅 초안과 선택한 3B–3D 캘린더 의제, Focus Time, 슬롯 및 자동화 하이라이트. |
| 34–44분 | 10분 | Stage 4 | `Audit-and-Exceptions` 및 `Collateral-and-IT-Controls`의 선별된 Catch-Up 대화와 인용 감사. |
| 44–52분 | 8분 | Stage 5 | `General`에서 지저분한 메모 재작성 및 조정; 미발송 기준 상태 유지. |

Optional A, B 및 C는 52분 핵심 경로 밖의 여유 시간/과제형 확장입니다. 핵심 경로를 초과하게 하지 마세요.
Optional A는 별도의 15–20분 3단계 모듈(미팅 전/미팅 중/미팅 후)입니다. 세션 전에 동일 테넌트의 Recap 1건을 사전 처리하고 Word minutes를 미리 생성해 두세요.

## Meridian 마감 전 스토리 — 1분 스크립트

> Meridian Retail Group Pte. Ltd.는 싱가포르, 말레이시아, 태국에 18개 매장, 하나의 이커머스 플랫폼 및 세 개의 유통 센터를 운영하는 가상의 지역 소매업체입니다. 2026년 12월 18일 위원회를 위한 독립형 마감 전 신용 검토를 준비하고 있습니다.
>
> 12월 초 flash YTD는 매출 SGD 144.6M(+19.4%), PBT SGD 5.1M(-27.8%), 재고 SGD 28.9M(+41.2%), 매출채권 SGD 13.5M(+64.3%)을 보여 줍니다. PCJ-2612-01은 ICR을 소프트 트리거 기준인 2.75x 아래로 3.2x에서 2.4x로 낮췄습니다. Current Ratio는 1.25x 아래인 1.19x이고 DSO는 60일을 초과한 63일입니다.
>
> 다섯 개 예외 그룹의 합계는 SGD 2,074,750입니다. 조정 적격 차입 기반은 SGD 17.8M이며 전면 SGD 25.0M 시설은 승인되지 않았습니다. 준비된 입장은 조건부 60일 SGD 18.0M 브리지이며 SGD 7.0M을 보유합니다. 브리지 한도는 조정 기준보다 SGD 0.2M 높습니다. 오늘은 Copilot을 사용하여 시설을 승인하지 않고 증빙을 드러내고 인용하며 분리하겠습니다.

## 교육할 용어

- **Pre-close** — 최종 연말 마감 수치가 확정되기 전의 검토 기간.
- **Cut-off** — 매출 또는 비용 항목이 어느 기간에 속하는지를 결정하는 기간 경계.
- **ICR** — Interest Coverage Ratio; 기준선과 조정 민감도는 계속 표시되어야 합니다.
- **Adjusted eligible borrowing base** — 제외 항목과 advance-rate 처리 후의 담보 가치.
- **Evidence gate** — 시설 또는 통제 결론을 변경하기 전에 완료되고 수용되어야 하는 항목.
- **Status label** — 출처에 근거한 분류: Confirmed, Inferred, Assumed, Conflicting 또는 Unresolved.
- **Shared posting profile** — 이름 있는 운영자 귀속이 필요할 수 있는 거래에 사용하는 자격 증명.
- **Held tranche** — 별도의 위원회 의사결정과 증빙 종료 전까지 보유되는 한도.

## 단계별 진행

### 준비

- **말하기:** 이는 전체 연도 Excel 통합 문서가 아니라 독립형 마감 전 검토입니다. 출처의 기준은 `scenario.json`이며 발표자의 역할은 Copilot 출력을 정확한 이메일, Teams 답글 및 SharePoint 항목과 비교하는 것입니다.
- **질문:** “모든 사람이 New Outlook 또는 Outlook on the web, Teams 및 `Meridian Credit & Audit Workspace`를 열 수 있습니까?”
- **유의 사항:** 발표자가 기존 계정을 실수로 변경하지 않았는지 확인합니다. Send/Post를 비활성화하고 테넌트 기준선을 변경하지 않고 Copilot 결과를 테스트합니다. 공유 계정 회신과 초대는 초안/미리보기 상태로 유지합니다.

### Stage 1 — Outlook 스레드 요약 및 받은 편지함 분류

- **말하기:** 제목이 **Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact**인 이메일 스레드를 열고 **Summary by Copilot**을 사용합니다. 첫 검토에서 일반적인 마감 요약이 아니라 `PCJ-2612-01`을 찾아야 합니다. 그런 다음 네 개의 실제 주제 그룹에 걸쳐 18개 이메일을 모두 교차 추적합니다.
- **질문:** “어떤 증빙이 확인되었으며 이메일과 트래커가 불일치하여 어떤 ER 항목이 미해결로 남아 있습니까?”
- **유의 사항:** 학습자는 번호가 매겨진 인용을 클릭해야 합니다. 기준 데이터는 SGD 2,074,750, ICR 3.2x→2.4x가 2.75x 아래, Current Ratio 1.31x→1.19x가 1.25x 아래, DSO 58→63이 60 초과이며 ER-01은 17 Dec 17:00 대 18 Dec 12:00 충돌입니다.

### Stage 2 — Copilot을 이용한 Outlook 초안 작성 및 코칭

- **말하기:** **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 이메일 스레드에서 `/`를 사용하여 `/Meridian_PreClose_Executive_Briefing.docx`를 참조합니다. 초안은 전면 SGD 25.0M 한도를 약속하지 않고 SGD 18.0M 브리지의 조건부 검토를 권고해야 합니다.
- **질문:** “비난조 메모를 증빙을 요청하고 의사결정 경계를 유지하는 내용으로 어떻게 재작성하겠습니까?”
- **유의 사항:** 의도적으로 직설적인 초안은 Tone, Reader Sentiment 및 Clarity를 시연하는 데만 사용합니다. 초안 저장 상태를 유지하고 코칭된 재작성안에 SGD 0.2M 차입 기반 차이가 포함되었는지 확인합니다.

### Stage 3 — Outlook 캘린더 및 Copilot으로 일정 예약

- **말하기:** 기본 10분 진행은 3A와 1~2개의 선택한 3B–3D 하이라이트로 구성합니다. 전체 3A–3D 순서는 한 번 리허설했으며 순서가 안정적인 경우에만 실행합니다. 3D를 선택할 경우 3C를 먼저 완료하거나 발표자 본인의 주 캘린더에 미리 생성하고 확인된 0-attendee 개인 Focus Time 블록을 사용하고, Calendar Instructions는 단독으로 실행할 수 있습니다.
- **3A — Email → Meeting Draft:** 2026년 12월 18일 신용위원회 조율 이메일 스레드에서 시작합니다. Schedule with Copilot이 제목, 참석자 및 스레드 컨텍스트로 30분 초안을 작성합니다. ER-01~06을 수동으로 조정하고 **Send 드롭다운 화살표 → Save as draft**를 사용하며 **Send**를 누르지 않습니다.
- **3B — Calendar Event Form:** Calendar → New event에서 직접 시작합니다. Auto draft an agenda가 나타나려면 먼저 미팅 제목과 데모 참석자를 입력합니다. 이벤트 설명 Copilot을 열고 Auto draft an agenda를 선택한 다음 `/`로 `/Meridian_PreClose_Executive_Briefing.docx`를 선택하고 다듬은 뒤 tone/length 조정을 시연합니다. 선택한 의제 버전을 이벤트 설명에 삽입하려면 **Keep it**을 선택하고, 폐기하려면 **Discard**를 선택합니다. 초안을 유지하려면 **Send 드롭다운 화살표 → Save as draft**를 사용하고 **Send**를 누르지 않습니다.
- **3C — Copilot Chat in Calendar:** 발표자 본인의 주 캘린더에 0-attendee 개인 45-minute Focus Time을 차단하여 ER-01~06을 검토합니다. 이후 Lee Gu 및 Lidia Holloway와의 ER-01 충돌 조정용 30분 슬롯을 미리보기로 확인하고 절대 발송하지 않습니다.
- **3D — Calendar Automation:** Automatically Reschedule Events를 사용하려면 3C를 먼저 완료하거나 발표자 본인의 주 캘린더에 미리 생성하고 확인된 0-attendee 개인 Focus Time 블록을 사용합니다. 해당 블록에서 Automatically Reschedule Events와 개인 또는 1:1 범위의 Busy/OOF 충돌 처리를 활성화하고 열린 fallback 슬롯이 있도록 허용 요일/시간을 설정한 뒤 먼저 저장하고 개인 Busy 충돌 이벤트에 대한 이동을 시연합니다. 이동과 로그를 **Outlook Notifications pane**에서 확인합니다. Calendar Instructions는 단독으로 실행할 수 있으며 confirmation card에서 멈추고 Approve를 클릭하지 않으며 Settings를 읽기 전용으로 확인합니다.
- **질문:** “어떤 3A–3D 작업이 초안/미리보기 상태로 유지되었고 어떤 개인 캘린더 작업이 발표자 본인의 주 캘린더에만 남았습니까?”
- **유의 사항:** 미팅 담당자를 확정하기 전에 ER-01의 충돌 마감 타임스탬프를 조정합니다. 공유 계정 초대를 발송하거나 3C/3D 개인 블록에 참석자를 추가하지 않습니다. 공식 Auto-Reschedule 범위에는 Tentative 충돌이 포함되지 않으며 개인/1:1에만 적용됩니다. Busy/OOF 충돌이 지원 사례입니다.

### Stage 4 — Teams 채널 Catch-Up 및 인용 감사

- **말하기:** `Audit-and-Exceptions` 4번째 게시물(최신) Lee Gu(`"please reconcile all five exception groups..."`, `12 Dec 2026, 11:00 SGT`)와 `Collateral-and-IT-Controls` 4번째 게시물(최신) Diego Siciliani(`FIN_POST_SG02` ERP 접근 타임라인, `13 Dec 2026, 09:30 SGT`; 담보 계산은 Alex Wilber가 작성한 3번째 게시물)를 엽니다. 전체 Team이 아니라 해당 답글을 요약합니다.
- **질문:** “무엇이 확인되었고, 무엇이 검증되지 않은 구두 주장이며, 무엇에 담당자가 없습니까?”
- **유의 사항:** V0006 OldTech(`PCJ-2612-02`, SGD 450,000, ER-02 Partial)는 재활성화 신청과 구두 보증만 있고 완전한 GRN/조달 체인이 없으므로 구두 보증을 근거로 노출액을 줄이지 않습니다. V0007 Harbour Legal(`PCJ-2612-03A/B`, SGD 200,000, ER-05 Open & Unassigned, Due TBD)은 공식 인보이스 식별자 두 개, 서비스 기간 대응, 위임 범위 및 승인 기록이 없으므로 종결하지 않습니다. V0001 Pacific Freight(`PCJ-2612-05A-C`, SGD 74,850)는 PO/검수 증빙과 한도 회피 테스트가 필요하지만 데이터만으로 동기를 추론하지 않습니다. 공유 계정 `FIN_POST_SG02`는 12월 4, 7, 11일 야간 배치에서 사용된 것으로 확인되지만 명명된 운영자 귀속과 보정 범위는 미해결입니다. ER-04와 ER-05에는 담당자가 없습니다. Teams는 타임스탬프를 로컬 시간대로 변환하며 최근 게시물은 요일과 시간만 표시될 수 있습니다(전체 날짜는 마우스를 올려 확인). Outlook은 시딩 시각을 표시하므로 Teams는 작성자/시작 문구, Outlook은 정확한 제목으로 찾아야 합니다.

### Stage 5 — Teams Compose 재작성 및 에스컬레이션 게시

- **말하기:** 지저분한 메모만 `General` 채널 compose box에 붙여 넣습니다. Copilot Rewrite와 Adjust → Concise/Professional을 사용하되 게시하여 기준을 바꾸지 마세요.
- **질문:** “어떤 재작성안은 모든 금액과 상태 레이블을 유지하면서 Partial 또는 Blocked 증빙 게이트를 준비 완료로 바꾸지 않습니까?”
- **유의 사항:** 재작성안에는 정확한 ER 담당자/마감일과 조건부 SGD 18.0M 브리지가 포함되어야 합니다. 준비 완료 약속이나 전면 갱신 발표를 사용하지 않아야 합니다.

### Optional A — 3-Phase Teams Meeting Copilot, Facilitator 및 Intelligent Recap (15–20 min)

- **말하기:** 완전한 예약 미팅 흐름을 시연합니다. Phase 1에서는 전용 미팅과 6분 agenda를 준비하고, Phase 2에서는 shared Facilitator와 private Meeting Copilot을 비교하며, Phase 3에서는 사전 처리된 Recap, Custom Summary, formal Word minutes, Planner sync 및 email draft를 검토합니다. Stage 3의 Outlook 초안은 저장된 상태로 발송하지 않은 채 유지합니다.
- **Pre-session & Fresh-CDX prep:**
  - Live Route 1과 Route 2 미팅을 별도로 유지하거나 전용 미팅을 초기화하여 새 리허설을 진행합니다. Loop, Teams recording/transcription, Facilitator 및 해당 Microsoft 365 Copilot 라이선스를 확인하고, Planner/PowerPoint 시연에만 Teams Public Preview를 활성화합니다.
  - Route 1: 승인된 Presenter/Partner test account만 초대하고 선택적으로 invited-but-absent 승인 account를 초대합니다. 초대를 **Send**하고 두 개의 사전검토 DOCX 파일을 공유하며 agenda auto-extraction이 실행되도록 최소 한 명의 비-organizer가 참여하는지 확인합니다. Presenter/Partner가 실제로 말할 언어와 정확히 일치하는 언어를 선택합니다. English script를 사용할 때는 **English**를, 한국어 dialogue를 말할 때는 **한국어 (실제 발화 언어)**를 선택합니다. 5.5–6분의 timed exchange 동안 Recording/Live Transcription을 활성 상태로 유지하고, matching transcript/`@` 증빙을 위해 absent account의 정확한 Teams display name을 2–3회 말합니다.
  - Route 2: organizer-only scheduled meeting을 저장하고 English script 또는 번들 English `optional-a-audio` track(`recap-5m30s`/`live-90s`)을 사용할 때만 **English**를 선택하며, zero-tool solo read-aloud fallback에서 한국어 Route 1 dialogue를 읽을 때는 **한국어 (실제 발화 언어)**를 선택합니다. Allow Copilot and Facilitator = During and after the meeting, Facilitator = On, Recording/Live Transcription = on, Edge playback에서는 camera off로 설정한 다음 4-topic agenda를 `@Facilitator`로 시드합니다. 언어가 실제 발화와 일치하지 않으면 AI notes가 생성되지 않습니다. 선택적으로 zero-tool fallback을 사용할 수 있습니다. Route 1 script의 4개 블록을 모두 5.5–6분 동안 소리 내어 읽고 각 화자 이름과 역할을 접두사로 말합니다.
  - `recap-5m30s.wav/mp3`를 생성하고 [`optional-a-audio/README.md`](../../data-files/optional-a-audio/README.md)와 `Start-TeamsAudioWindow.ps1`을 사용합니다. Live Transcription에서 **Meeting opening cue**가 먼저, **Meeting closing cue**가 다음으로 나타나는지 확인합니다. AI summary와 Word output에 수 분이 걸릴 수 있으므로 수업 전에 동일 테넌트 Recap을 사전 처리하고 Word minutes를 사전 생성합니다.
- **질문:** “shared teammate는 어떤 작업을 모두를 위해 수행해야 하고 private pane은 어디에서 비공개로 유지해야 합니까?” “어떤 speaker 및 timeline marker가 실제이고 어떤 것이 synthetic single-mic attribution입니까?” “어떤 결과가 Recap/model claim이고 어떤 owner/status/date가 SharePoint tracker의 Ground Truth입니까?”
- **Watch-for coaching:**
  - **Facilitator vs Copilot:** Facilitator는 Chat/Loop Notes에 shared이며 public agenda/Q&A/tasks를 시작할 수 있고, Meeting Copilot은 private이며 catch-up 중심이며 Word/Excel로 내보낼 수 있습니다. Teams desktop app에서만 **Open private Copilot in new window**으로 desktop pop-out을 사용할 수 있습니다. Route 2A의 Teams web/Edge에서는 pop-out 대신 meeting window 오른쪽의 inline pane을 사용합니다. Prompt 20는 두 Meridian DOCX 사전검토 자료에 대해 `Prepare for this meeting` 또는 M365 Copilot Chat을 사용하고, meeting-chat Copilot은 chat text만 읽습니다. Prompt 25의 Meeting Copilot과 Prompt 27의 Recap/Meeting Chat Copilot은 transcript/chat 범위를 사용하며 공유된 DOCX/SharePoint 파일을 직접 읽지 않습니다. 사전검토 DOCX와 Evidence Request Tracker는 반드시 수동으로 대조합니다. meeting chat에서 파일을 공유해도 그 내용을 두 pane에 추가하지 않습니다.
  - **Route markers:** Route 1의 다인 account는 실제로 서로 다른 Speaker bar와 personalized `@` marker를 생성합니다. Route 2는 single synthetic microphone speaker이므로 speaker identity가 아니라 spoken name/role cue가 solo notes를 구동해야 합니다. Personalized `@` marker는 recording 또는 transcription이 활성화된 상태에서 **대화 기록(전사본)에서 언급된 이름**이 참석자의 Teams display name과 일치해야 합니다. **Speakers** bars는 서로 다른 실제 Teams 참가자를 구분합니다.
  - **Recap limits:** `Meet now`는 Facilitator를 지원하지 않습니다. `live-90s`는 1분짜리 private-Copilot fallback이며 5분 AI-summary minimum보다 짧습니다. Intelligent Recap AI summary(AI notes와 follow-up tasks)는 지원되는 언어로 전사된 미팅이 최소 5분 이상이어야 합니다. 이 데모는 Recording + Live Transcription을 함께 활성화하여 전체 Recap에서 video playback, Speakers bars, Topics & Chapters 및 10분 이상 recorded/transcribed meeting에서만 제공되는 Video recap을 포함할 수 있습니다. Meet now가 transcript 기반 Intelligent Recap을 절대 지원하지 않는다고 주장하지 마세요.
  - **Outlook Calendar Recap:** 수업 전에 **Recording(녹화)**을 활성화하고 공유 파일을 Presenter가 액세스할 수 있는지 확인합니다. 미팅이 종료되고 recap 아티팩트가 준비되면 같은 과거 이벤트를 Outlook Calendar(New Outlook 또는 Outlook on the web)에서 열어 **Meeting Recap in Outlook Calendar**의 요약, 트랜스크립트, 녹화 및 공유 파일 링크를 확인합니다. 공식 제외 대상은 Teams가 아닌 미팅, 임시 통화, Teams 채널 미팅 및 M365 그룹 캘린더입니다.
  - **GA vs Preview:** recording/transcription, agenda/timers, Live Loop Notes, shared Q&A, absent mentions 및 Word에는 `[GA]`를 명시합니다. Planner task sync와 PowerPoint에는 `[Public Preview]`를 명시합니다. Teams Mobile/Rooms, Verbal Phishing Protection, MCP 및 tenant toggle은 참조 항목으로 정확히 제시합니다.
  - **Deprecation:** `@Facilitator` Loop **file** generation은 2026년 7월 31일에 종료되었다고 명시합니다. live Loop **Notes**는 GA로 유지되어 영향을 받지 않습니다.
  - **Evidence boundary:** 비-organizer attendance가 없거나 encrypted sensitivity label이 있으면 Facilitator가 agenda를 자동 추출할 수 없습니다. Recap은 증빙을 오분류하거나 누락할 수 있으므로 ER-01–ER-06, PCJ totals, covenant values 및 facility boundaries를 tracker와 수동 대조합니다. 조건부 SGD 18.0M bridge를 ready/approved로 호출하거나 SGD 7.0M을 release하지 말고, 전체 SGD 25.0M renewal은 미승인 상태로 유지합니다.

### Optional C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

- **사전 요구 사항:** Presenter가 액세스할 수 있는 이미 예약되어 사전 점검된 예정 1:1 또는 콘텐츠가 풍부한 데모 미팅을 사용합니다. 주최자와 참석자를 권한이 부여된 비공유 데모 신원으로만 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다. 공유 데모 계정에는 초대를 보내지 않습니다. 미발송 초안은 Insights를 트리거하지 않습니다. 수업 전에 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings를 확인합니다.
- **말하기:** New Outlook 또는 Outlook on the web에서 예약된 미팅 이벤트를 열고 상단의 **Prepare for this meeting** Insights 카드를 확인합니다.
- **유의 사항:** Overview, Tasks, Actions, Recap, Topics 및 관련 이메일/문서를 확인합니다. 카드 나머지 내용을 펼치려면 **Show more**를 사용하고, Copilot과 채팅에서 계속 준비하려면 **suggested prompt(추천 프롬프트)**를 선택합니다.
- **Fallback:** 사전 준비형 Insights를 사용할 수 없거나 인덱싱되지 않은 경우 이벤트에서 직접 Copilot Chat으로 준비하는 방법(Prompt #29)은 fallback입니다. 채팅 fallback은 사전 준비형 Calendar Insights 카드가 작동한다는 증거가 아니라고 명확히 설명합니다.

## 기존 테넌트 참고 사항

제공된 `personas.json`은 `accountSource: Existing`을 사용합니다. 발표자와 학습자 ID는 이미 테넌트에 바인딩되어 있으며, 이 패키지는 해당 계정을 만들거나 교체하지 않습니다.

- People Card 직함은 시나리오 역할과 다를 수 있습니다. 테넌트 사용자의 현재 직함이 아니라 시나리오 역할 책임과 제공된 표시 이름/별칭 힌트를 기준 데이터로 사용합니다.
- 시나리오 역할 매핑:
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
- **Presenter 역할:** 발표자는 데모의 **Engagement Coordinator**로 활동합니다. 이 역할은 출처와 테넌트 작업을 조정하며 People Card의 가상 직함에 속하지 않습니다.
- 기존 `profile` 또는 `managerRef` 필드를 수정하지 않습니다. 기존 계정은 테넌트 바인딩을 유지하며 발표자는 팩의 역할 매핑을 따릅니다.

## 선택 테넌트 시딩 체크리스트

강사 소유의 M365 데모 테넌트에만 이 체크리스트를 사용합니다.

1. [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)를 사용합니다. 검증 브랜치는 `fix/clean-visible-seed-markers`이며, 로컬에서 검증된 commit은 **`9ef4c8d`**(전체 SHA: `9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`)입니다. 원격에 push하기 전에 이 브랜치/SHA를 기준으로 사용합니다.
2. 생성기를 복제하고 `.venv`를 만든 뒤 공개 런타임 lock을 동기화합니다.

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. `config.json.example`을 `config.json`으로 복사합니다. `M365_DEMO_CLIENT_SECRET`은 프로세스 환경에만 설정합니다. 비밀을 commit하거나 JSON에 넣지 않습니다.
   로컬 `config.json`에는 `presenterUpn`, 이 패키지의 `personas.json`을 가리키는 `personas.packPath`, 그리고 11개 personaId를 기존 UPN에 중복 없이 매핑하고 Presenter는 포함하지 않는 `personas.accountMappings`를 설정해야 합니다. 디스크에 기존 `bindingPath` 또는 `.journal.json`이 없어야 합니다. 자세한 설정과 사전 요구 사항(PowerShell 7.5+, Python 3.11+, uv, seeding app)은 generator의 `docs/getting-started.md`를 확인하세요.
4. 이 패키지의 [`scenario.json`](../../data-files/m365-seed/scenario.json) 및 [`personas.json`](../../data-files/m365-seed/personas.json)를 사용합니다. 필요하면 `scenario.title`(예: `20261218-MS4018`)과 `sharepoint.sites[0].alias`를 변경하고, 별도 데모를 의도하지 않는 한 나머지 시드 값을 변경하지 않습니다.
5. Existing 바인딩을 사용합니다. `profile`과 `managerRef`를 생략하고 기존 테넌트 계정을 변경하지 않습니다. `personas.json`의 정확한 표시 이름/별칭 매핑을 유지합니다.
6. 다음 명령을 실행합니다.

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   `RunAll`은 대화형으로 실행하거나 문서화된 비대화형 호출에는 `-ConfirmTarget "<tenantId>/<runId>"`를 사용합니다. 커스텀 persona pack으로 기존 계정의 `profile` 또는 `managerRef`를 변경하거나 `Managed` 모드를 사용할 때만 `InitializePersonas`를 실행합니다.

7. 검증 후 Presenter UI에서 실제 Outlook 스레드, Teams 채널 및 SharePoint 사이트를 엽니다. 교육 전에 실제 read-back과 Copilot 인용을 확인합니다. 시딩 일지가 성공했다고 Copilot UI 또는 미팅 Recap이 준비된 것은 아닙니다.

## 6가지 검토 질문 및 핵심 요약

### 6가지 검토 질문

1. **출처:** 어떤 정확한 이메일, Teams 게시물/답글 또는 SharePoint 행이 해당 내용을 뒷받침합니까?
2. **증빙:** 어떤 분개, 비율, 마감일 또는 통제 기록이 이를 검증하거나 이의를 제기합니까?
3. **상태:** 확인됨, 추론됨, 가정됨, 상충됨 또는 미해결 중 어느 것입니까?
4. **대상:** 위원회에 핵심 수치, 조건 또는 조치 담당자와 마감일이 필요합니까?
5. **조치:** 다음으로 필요한 증빙 또는 의사결정은 무엇이며 누가 소유합니까?
6. **전문적 경계:** 권고입니까, 조건부 승인 입장입니까, 아니면 근거 없는 시설 주장입니까?

### 핵심 요약

1. Copilot 요약을 복사하기 전에 전체 출처를 검사합니다.
2. 정확한 비율, 분개 ID, 마감일 및 시설 금액을 유지합니다.
3. 재무 노출과 통제 및 담보 게이트를 분리합니다.
4. 구두 설명, Partial ER 상태 또는 Unassigned 항목을 확인된 것으로 부르지 않습니다.
5. SGD 25.0M 갱신과 조건부 SGD 18.0M 브리지를 구분합니다.
6. 담당자와 다음 조치로 마무리하고 종료와 별도 의사결정 전까지 나머지 SGD 7.0M tranche를 보유합니다.
