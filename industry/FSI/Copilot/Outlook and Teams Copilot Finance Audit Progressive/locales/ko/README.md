**언어:** [English (Primary)](../../README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · **한국어**

[개요](./README.md) · [실습 가이드](./lab.md) · [프롬프트 팩](./prompt-pack.md) · [강사 가이드](./instructor-guide.md) · [데이터 미리보기](./data-preview.md)

# Outlook 및 Teams용 Microsoft 365 Copilot — 단계별 신용·재무·감사 데모

> [!WARNING]
> 이 패키지는 Meridian Retail Group Pte. Ltd.를 위한 가상 교육 데이터를 사용합니다. Copilot은 제안을 제공하며 팀이 검증합니다. 본 자료는 신용, 감사 또는 법률 자문이 아닙니다.

## 시나리오

본 데모는 **2026-12-08부터 2026-12-15까지의 독립형 마감 전 신용 한도 검토**입니다. 11M과 12월 초 flash YTD 데이터를 사용하며, **SGD 25.0M 운전자본 회전 한도 시설**을 검토하는 **2026년 12월 18일 마감 전 신용위원회**를 위해 준비되었습니다.

이 독립형 패키지는 전체 연도 FY2026 실제 매출이 **SGD 151.8M**, 이사회 마감일이 **2027년 2월 20일**, 분개 ID가 `JRN-*`인 `Excel Copilot Finance Audit Progressive`와 구분되는 독립형 자매 키트입니다. 자체 11M 및 12월 초 flash 기준선은 별개이며 내부적으로 일관됩니다. 매출은 **SGD 144.6M (+19.4%)**, PBT는 **SGD 5.1M (-27.8%)**, 재고는 **SGD 28.9M (+41.2%)**, 매출채권은 **SGD 13.5M (+64.3%)**입니다. 예외 집합은 **2026-11-28부터 2026-12-11까지**의 게시 분개 세트 `PCJ-2612-01`부터 `PCJ-2612-05C`입니다.

Meridian Retail Group Pte. Ltd.는 싱가포르, 말레이시아, 태국에 18개 매장, 하나의 이커머스 플랫폼, 세 개의 유통 센터를 운영하는 가상의 지역 소매업체입니다. 12월 18일 의사결정은 약정 비율, 분개 증빙, 공급업체 및 지급 통제, ERP 접근, 재고 담보 및 시설 한도를 함께 조정해야 합니다.

위원회 간 앱 기준 데이터는 상위 5개 노출액 **SGD 2,074,750**이며, ICR은 **3.2x → 2.4x**로 소프트 트리거 기준 **2.75x**를 초과 위반하고, Current Ratio는 **1.31x → 1.19x**로 기준 **1.25x**를 하회하며, DSO는 **58 → 63일**로 최대 기준 **60일**을 초과합니다. ER-01은 이메일 마감일이 **17 Dec 2026, 17:00 SGT**이지만 SharePoint 트래커 마감일은 **18 Dec 2026, 12:00 SGT**이며, 조정될 때까지 두 일정이 모두 유지됩니다.

## 주요 문제점

- 신용 및 재무 증빙이 Outlook 스레드, Teams 대화, SharePoint 문서, 통합 문서 및 List에 분산되어 있습니다.
- 고액 분개, 약정 조정 및 통제 예외를 증빙 중심의 단일 위원회 입장으로 조정하기 어렵습니다.
- 검토자는 구두 에스컬레이션, 미해결 증빙 요청 또는 미확정 담당자를 확인된 결론과 혼동할 수 있습니다.
- 시설 문구가 권고를 과장할 수 있습니다. 조건부 브리지는 전면 갱신 승인이나 보유 한도의 즉시 해제를 의미하지 않습니다.

## 장점

- 출처 참조와 미해결 마감일을 유지하면서 Outlook 스레드를 요약하고 우선순위를 분류합니다.
- 인적 검토를 우회하지 않고 전문적인 위원회 및 에스컬레이션 커뮤니케이션을 초안 작성하고 코칭합니다.
- 초대장을 보내거나 지침을 승인하지 않고 저장 전용 캘린더 초안 작성, 개인 Focus Time, 슬롯 미리보기 및 캘린더 자동화를 시연합니다.
- Teams Catch Up과 인용 검사를 사용하여 확인된 사실과 검증되지 않은 발언 및 누락된 소유를 구분합니다.
- 네 개의 Outlook 스레드, 세 개의 Teams 채널 및 제공된 SharePoint 자산을 추적 가능한 사전검토 자료와 조치 매트릭스로 종합합니다.

## 데모 진행

**준비 5분** → **Stage 1 Outlook 요약 및 분류 8분** → **Stage 2 Outlook 초안 작성 및 코칭 9분** → **Stage 3 — Outlook Calendar & Schedule with Copilot 10분** → **Stage 4 Teams Catch-Up 및 인용 감사 10분** → **Stage 5 Teams 문구 재작성 및 에스컬레이션 7분** → **Stage 6 간앱 종합 및 최종 검토 11분**

### 60분 핵심 경로

운영 절차는 [실습 가이드](./lab.md)를 참고하고, 바로 복사해 사용할 수 있는 프롬프트는 [프롬프트 팩](./prompt-pack.md)을 참고하세요.

| 단계 | 시간 | 시연 내용 |
| --- | ---: | --- |
| 준비 | 5분 | New Outlook 또는 Outlook on the web와 Teams를 열고 접근 권한, 제공된 출처 및 7개 요소 프롬프트 공식를 확인합니다. |
| Stage 1 — Outlook 스레드 요약 및 받은 편지함 분류 | 8분 | 매출 취소 이메일 스레드를 요약한 뒤, 네 개의 Outlook 스레드에 걸쳐 최근 Meridian 마감 전 검토 이메일을 교차 추적합니다. |
| Stage 2 — Copilot을 이용한 Outlook 초안 작성 및 코칭 | 9분 | `/`를 사용하여 임원 브리핑을 참조하고, 위원회 회신 초안을 작성하며 의도적으로 직설적인 초안을 코칭합니다. |
| Stage 3 — Outlook Calendar & Schedule with Copilot | 10분 | 3A–3D 주요 흐름을 사용하여 저장 전용 30분 조율 미팅 또는 의제 초안, 개인 일정 작업, 슬롯 미리보기 및 선택적 자동화를 진행합니다. |
| Stage 4 — Teams 채널 Catch-Up 및 인용 감사 | 10분 | 두 Teams 채널에서 답글이 여러 달린 선별된 대화를 열고 전체 작업공간을 요약하는 대신 인용을 확인합니다. |
| Stage 5 — Teams Compose 재작성 및 에스컬레이션 게시 | 7분 | Teams compose box에서 지저분한 에스컬레이션 메모를 재작성하고 기준 상태를 변경하지 않습니다. |
| Stage 6 — 간앱 종합 및 최종 검토 | 11분 | 네 개의 Outlook 스레드, 세 개의 Teams 채널 및 제공된 SharePoint 자산을 위원회 사전검토 자료와 조치 매트릭스로 종합합니다. |
| **합계** | **60분** | **5 + 8 + 9 + 10 + 10 + 7 + 11 = 60분.** |

**Stage 3 하위 단계:** **3A** Email → Meeting Draft; **3B** Calendar Event Form 의제와 Context IQ; **3C** 개인 Focus Time 및 미리보기 전용 슬롯 검색; **3D** Auto-Reschedule 및 확인 카드에서만 가능한 Calendar Instructions.

## 선택 확장

### 선택 A — Live Teams Meeting Copilot 및 Intelligent Recap

Live Transcription을 활성화한 **별도의 비공개 예약 Teams 데모 미팅**을 사용합니다. 주최자와 모든 참석자를 권한이 부여된 비공유 데모 신원으로 사전 점검하고, 공유 데모 계정이 포함된 미팅을 재사용하지 않습니다. 이 미팅은 Stage 3의 미발송 초안, Teams 채널 미팅 또는 임시 통화가 아니어야 합니다.

Teams AI 요약/Recap 임계값을 충족하려면 미팅을 **최소 5분 이상** 진행합니다. 미팅 중에는 라이브 **Meeting Copilot**을 사용하여 결정, 미해결 게이트, 담당자 및 다음 조치를 표시하는 60초 2인 스크립트를 실행하고 라이브 중에는 Recap을 확인하지 않습니다. Recap 확인은 미팅 종료 후로 엄격히 제한합니다.

미팅이 종료되고 recap 아티팩트가 준비되면 **Teams Intelligent Recap**을 확인합니다. 수업 전에 **Recording(녹화)**을 활성화하고 공유 파일을 Presenter가 액세스할 수 있는지 확인합니다. 그런 다음 Outlook Calendar(New Outlook 또는 Outlook on the web)에서 같은 과거 이벤트를 열어 Meeting Recap의 미팅 요약, 트랜스크립트, 녹화 및 공유 파일 링크를 확인합니다. 공식 제외 대상은 Teams가 아닌 미팅, 임시 통화, Teams 채널 미팅 및 M365 그룹 캘린더입니다.

교육 전에 테넌트에서 Teams 미팅 전사 및 Meeting Copilot 사용을 허용하는지 확인합니다.

### 선택 B — 선택적 셀프서비스 테넌트 시딩 (`M365DataGenerator`)

이 기능은 선택 사항입니다. 기본 실습은 기존 데모 테넌트를 지원하며, 강사가 소유한 M365 데모 테넌트를 시딩할 때만 [`lettucebo/M365DataGenerator`](https://github.com/lettucebo/M365DataGenerator)를 사용합니다.
데모 테넌트를 시딩하지 않는 경우 [데이터 미리보기](./data-preview.md)를 확인할 수 있습니다.

1. 생성기를 복제하고 브랜치 `fix/clean-visible-seed-markers`로 전환합니다. 로컬에서 검증된 commit은 **`9ef4c8d`**(전체 SHA: `9ef4c8d53fb06c10f6dbcccbbf7c2730ba459bb3`)입니다. 원격에 push하기 전에 이 브랜치/SHA를 기준으로 사용합니다.
2. 로컬 가상 환경을 준비합니다.

   ```powershell
   uv venv .venv
   uv pip sync --python .\.venv\Scripts\python.exe .\requirements.lock --require-hashes
   ```

3. `config.json.example`을 로컬 `config.json`으로 복사합니다. 프로세스 환경에 `M365_DEMO_CLIENT_SECRET`을 설정하고, 비밀 값을 `config.json`, 소스 제어 또는 시나리오/Persona 팩에 기록하지 않습니다.
   로컬 `config.json`에는 `presenterUpn`, 이 패키지의 `personas.json`을 가리키는 `personas.packPath`, 그리고 11개 personaId를 기존 UPN에 중복 없이 매핑하고 Presenter는 포함하지 않는 `personas.accountMappings`를 설정해야 합니다. 디스크에 기존 `bindingPath` 또는 `.journal.json`이 없어야 합니다. 자세한 설정과 사전 요구 사항(PowerShell 7.5+, Python 3.11+, uv, seeding app)은 generator의 `docs/getting-started.md`를 확인하세요.
4. 이 패키지의 `data-files/m365-seed/scenario.json`에서 필요 시 `scenario.title`(예: `20261218-MS4018`)과 `sharepoint.sites[0].alias`를 변경할 수 있습니다. 강사가 의도적으로 별도 시나리오를 만들지 않는 한 제공된 모든 데이터 값과 자산 참조를 유지합니다.
5. 다음 순서로 오프라인/라이브 시퀀스를 실행합니다.

   ```powershell
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Validate -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Preflight -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode RunAll -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json>
   pwsh -NoProfile -File .\Invoke-M365Demo.ps1 -Mode Verify -ConfigPath .\config.json -PackPath <scenario.json> -PersonaPackPath <personas.json> -NonInteractive
   ```

   `RunAll`은 대화형으로 실행하거나, 문서화된 비대화형 호출이 필요할 때만 `-ConfirmTarget "<tenantId>/<runId>"`를 추가합니다. 커스텀 persona pack으로 기존 계정의 `profile` 또는 `managerRef`를 변경하거나 `Managed` 모드를 사용할 때만 `InitializePersonas`를 실행합니다.

   Existing 바인딩을 사용합니다. Persona 항목에 `profile` 또는 `managerRef`를 추가하지 않고 기존 테넌트 계정을 수정하거나 교체하지 않습니다. 실행에 성공한 후 Presenter UI에서 실제 mail, Teams, SharePoint, 통합 문서 및 List read-back을 확인합니다. 시딩 결과만으로 Copilot UI 준비가 완료되었다고 판단할 수 없습니다.

### 선택 C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

사전 요구 사항: Presenter가 액세스할 수 있는 **이미 예약되어 사전 점검된 예정 1:1 또는 콘텐츠가 풍부한 데모 미팅**을 사용합니다. 주최자와 참석자를 권한이 부여된 비공유 데모 신원으로만 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다. 공유 데모 계정에는 초대를 보내지 않으며, 미발송 초안은 Insights를 트리거하지 않습니다. 수업 전에 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**를 확인합니다.

New Outlook 또는 Outlook on the web에서 예약된 미팅 이벤트를 엽니다. 상단의 **Prepare for this meeting** Insights 카드에서 Overview, Tasks, Actions, Recap, Topics 및 관련 이메일/문서를 확인합니다. 카드 나머지 내용을 펼치려면 **Show more**를 클릭하고, Copilot과 채팅에서 계속 준비하려면 **suggested prompt(추천 프롬프트)**를 선택합니다.

Fallback: 사전 준비형 Insights를 사용할 수 없거나 인덱싱되지 않은 경우 이벤트에서 직접 Copilot Chat으로 준비하는 방법은 명확한 **fallback**입니다(Prompt #25). 채팅 fallback은 사전 준비형 Calendar Insights 카드가 작동한다는 증거가 아닙니다.

## 데모 결과

종료 시 발표자와 팀은 다음 산출물을 확보합니다.

- 상위 5개 마감 전 예외 항목, 정확한 약정 비교 및 ER-01 마감일 충돌이 인용된 Outlook 받은 편지함/스레드 요약.
- 조건부 SGD 18.0M 브리지를 유지하고 나머지 SGD 7.0M을 보유하는 코칭된 미발송 위원회 회신.
- 참석자, 제목 및 증빙 게이트가 수동으로 확인된 저장 전용 미팅 또는 캘린더 초안과 개인 0-attendee Focus Time 블록, 미리보기 전용 슬롯 확인 및 선택적 자동 일정 변경/확인 카드 전용 Calendar Instructions.
- 확인된 사실, 검증되지 않은 발언 및 누락된 담당자를 구분하는 인용 감사 완료 Teams Catch-Up.
- 상태 레이블과 명명된 다음 조치가 포함된 재작성된 미발송 Teams 에스컬레이션 요약.
- 제공된 Outlook, Teams 및 SharePoint 출처에 근거한 1페이지 2026년 12월 18일 신용위원회 사전검토 자료 및 조치 매트릭스.

## 사전 준비

- Microsoft 365 Copilot 라이선스.
- New Outlook 또는 Outlook on the web.
- 제공된 팀과 채널에 접근할 수 있는 Microsoft Teams.
- `Meridian Credit & Audit Workspace`에 대한 SharePoint 접근 권한.
- 데모 테넌트에서 보기, 초안 작성 및 일정 예약 권한이 있는 Presenter 권한. 공유 계정을 발송 대상 또는 미팅 소유자로 사용하지 않습니다.

## 패키지 파일

| 파일 | 목적 / 실제 경로 |
| --- | --- |
| [`../../README.md`](../../README.md) | 영어 원본 패키지 개요 및 60분 핵심 경로. |
| [`./lab.md`](./lab.md) | 정답 확인을 포함한 단계별 6단계 실습. |
| [`./prompt-pack.md`](./prompt-pack.md) | 바로 사용할 수 있는 프롬프트와 명시적인 초안/게시 상태. |
| [`./instructor-guide.md`](./instructor-guide.md) | 진행 요령, 진행표 및 테넌트 시딩 지침. |
| [`./data-preview.md`](./data-preview.md) | 테넌트 시딩 없이 확인할 수 있는 데모 데이터 미리보기와 Stage별 출처 내용. |
| [`../../data-files/m365-seed/scenario.json`](../../data-files/m365-seed/scenario.json) | **119.5 KB**; 권위 있는 Outlook 스레드, Teams 메시지, SharePoint 목록/자산 및 예외 데이터. |
| [`../../data-files/m365-seed/personas.json`](../../data-files/m365-seed/personas.json) | **2.5 KB**; Existing Persona 바인딩 및 표시 이름/별칭 힌트. |
| [`../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx`](../../data-files/m365-seed/assets/Meridian_PreClose_Executive_Briefing.docx) | **40.5 KB**; 임원 브리핑 및 ER 트래커 출처. |
| [`../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx`](../../data-files/m365-seed/assets/Meridian_IT_Access_and_Collateral_Review_Notes.docx) | **38.9 KB**; ERP 접근, 재고 및 담보 증빙 메모. |
| 현지화 문서 (`../`) | 영어 원본(루트)이 주요 버전입니다. 번역본: [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [日本語](../ja/README.md) · [한국어](./README.md). |

## 빠른 참조

### 7개 요소 프롬프트 공식

`[역할]로 행동하세요. [출처/스레드/채널]을 사용하여 [작업]을 수행하세요. [중요한 사항]에 집중하세요. [형식]으로 제공하세요. [길이/어조/대상]을 유지하세요. 확인된 내용과 추론된 내용 및 미해결 사항을 구분하세요. 모든 출처 인용을 표시하세요.`

### 상태 레이블

- `✓ 확인됨` — 검증된 출처가 직접 뒷받침합니다.
- `≈ 추론됨` — 사용 가능한 증빙을 근거로 논리적으로 판단한 결과입니다.
- `? 가정됨` — 명시적 가정에 의존합니다.
- `⇄ 상충됨` — 출처가 서로 다른 방향을 가리킵니다.
- `… 미해결` — 담당자, 마감일 또는 증빙 항목이 아직 남아 있습니다.

### 6가지 검토 질문

1. **출처** — 어떤 Outlook, Teams 또는 SharePoint 항목이 해당 내용을 뒷받침합니까?
2. **증빙** — 어떤 분개, 비율, 문서 또는 타임스탬프가 이를 검증합니까?
3. **상태** — 확인됨, 추론됨, 가정됨, 상충됨 또는 미해결 중 어느 것입니까?
4. **대상** — 위원회, 재무, 감사, 운영 또는 관계팀 중 누가 사용해야 합니까?
5. **조치** — 어떤 담당자가 어떤 마감일까지 다음 증빙 또는 결정을 요청해야 합니까?
6. **전문적 경계** — 권고입니까, 조건부 입장입니까, 아니면 근거 없는 승인 주장입니까?
