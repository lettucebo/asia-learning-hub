**언어:** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · [繁體中文](../zh-TW/lab.md) · [日本語](../ja/lab.md) · **한국어**

[개요](./README.md) · **실습 가이드** · [프롬프트 팩](./prompt-pack.md) · [강사 가이드](./instructor-guide.md) · [데이터 미리보기](./data-preview.md)

# 단계별 Outlook & Teams Copilot 재무·신용·감사 실습

| 실습 정보 | 값 |
| --- | --- |
| 소요 시간 | 핵심 경로 **60분** |
| 주요 애플리케이션 | New Outlook 또는 Outlook on the web; Microsoft Teams; 동일 M365 테넌트의 SharePoint |
| 대상 | 간앱 신용, 재무 및 감사 데모를 진행하는 MTT |
| 교육 라이선스 | 가상 데모 데이터로, 교육용으로만 사용 |

> [!WARNING]
> 이 실습에 등장하는 모든 조직, 인물, 증빙 요청 및 시설 입장은 가상입니다. 이 연습은 출처에 근거한 검토를 시연할 뿐 실제 신용, 감사 또는 법률 의사결정을 위한 것이 아닙니다.

## 준비

**5분 · 워크스페이스, Copilot 액세스 및 7-part prompt formula**

1. 발표자와 학습자가 **New Outlook 또는 Outlook on the web**와 **Microsoft Teams**에서 M365 Copilot에 접근할 수 있는지 확인합니다.
2. 제공된 `Meridian Credit & Audit Workspace`를 엽니다. SharePoint 파일, `Evidence Request Tracker`, `Credit Committee Decision Log` 및 세 개의 데이터 통합 문서가 접근 가능한지 확인합니다.
3. 실습과 함께 [프롬프트 팩](./prompt-pack.md)을 열어 둡니다. 7개 요소 프롬프트 공식은 `Act as [role]. [Task] using [source/thread/channel]. Focus on [what matters]. Give me [format]. Keep it [length/tone/audience]. Show citations.`를 사용합니다.
4. 세 가지 습관을 계속 적용합니다. **정확한 출처 검사 · 상태 레이블 유지 · 발표 전 검증**.

> [!IMPORTANT]
> 이 실습은 의도적으로 미발송 초안과 미게시 요약을 사용합니다.
>
> - 다중 참석자 이메일 회신과 미팅 초대(Stage 2, 3A, 3B 및 3C 슬롯 검색)는 공유 데모 계정에 **초안 저장 / 미리보기만 사용하고 절대 발송하지 않습니다**.
> - 개인 0-attendee 캘린더 블록(3C Focus Time 및 3D Auto-Reschedule 테스트)은 발표자 본인의 주 캘린더에만 저장합니다. 초대를 보내지 않으며 수업 후 원하면 테스트 블록을 삭제합니다.
> - Calendar Instructions(3D)는 Copilot confirmation card에서 멈추고 **Approve를 절대 클릭하지 않습니다**. Settings는 읽기 전용으로 확인합니다.

## Stage 1 — Outlook 스레드 요약 및 받은 편지함 분류

**8분 · 매출 취소 이메일 스레드 → 받은 편지함 교차 추적**

1. Outlook에서 **`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`** 이메일 스레드를 엽니다.
2. 전체 주제가 **`Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`**인지 확인합니다.
3. **Summary by Copilot**를 클릭합니다. 번호가 매겨진 요약을 다섯 개의 실제 이메일과 비교하고 그대로 복사하지 말고 인용을 하나씩 클릭합니다.

**주요 프롬프트**

```text
신용 애널리스트로서 행동하세요. 2026년 12월 18일 마감 전 신용위원회를 위해 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 이메일 스레드를 요약하세요. 이메일 번호를 인용하고 정확한 금액, 비율, 날짜 및 담당자를 유지하세요. 확인된 사실과 미해결 증빙을 구분하세요. ER-01의 마감일 충돌 또는 파일 요청을 완료된 결과로 바꾸지 마세요.
```

**후속 질문 — Outlook의 Copilot Chat**

**Copilot Chat in Outlook**을 사용하고 네 개의 Outlook 스레드 전체를 확인해야지 단일 받은 편지함 보기만 보지 않도록 명시합니다.

```text
매출 취소, 공급업체 예외, 담보 및 ERP 접근, 2026년 12월 18일 신용위원회를 다루는 최근 모든 Meridian Retail Pre-Close Review 이메일을 종합하여 위원회를 위한 상위 5개 마감 전 노출 테이블을 작성하세요. PCJ-2612-01부터 PCJ-2612-05C, 정확한 SGD 금액, 조정된 약정 지표 세 가지, ER-01의 이메일 대 목록 마감일 충돌 및 누락된 담당자를 포함하세요. 상태 레이블은 Confirmed, Inferred, Assumed, Conflicting 또는 Unresolved를 사용하세요. 각 출처를 인용하세요.
```

네 개의 원본 이메일 스레드 주제는 다음과 같습니다.

- `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
- `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
- `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`

**상태 / 안전**

- 요약은 시작점으로 취급하고 번호가 매겨진 모든 출처를 클릭하여 검증합니다.
- Lee Gu가 통제 마감일을 기록할 때까지 ER-01은 상충되거나 미해결 상태로 유지합니다.
- 약정 개선 또는 시설 한도가 확보된 것으로 추론하지 않습니다.

<details>
<summary><strong>확인 예시 — Stage 1 기준 데이터</strong></summary>

- **스레드 주제:** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`.
- **간스레드 집합:** 18개 메시지 — 매출 마감 오류 관련 5개, 공급업체/지급 예외 관련 5개, 담보 및 ERP 접근 관련 4개, 위원회 조율 관련 4개.
- **상위 5개 마감 전 노출:** **SGD 2,074,750**:
  - `PCJ-2612-01` — **SGD 1,250,000** — 매출 마감 오류 취소.
  - `PCJ-2612-02` — `V0006` — **SGD 450,000** — 휴면 공급업체.
  - `PCJ-2612-03A` / `PCJ-2612-03B` — `V0007` — **SGD 200,000** — 중복 법률 비용.
  - `PCJ-2612-04` — `V0005` — **SGD 99,900** — 특수관계자 / 자가 승인 분개.
  - `PCJ-2612-05A` / `PCJ-2612-05B` / `PCJ-2612-05C` — `V0001` — **SGD 74,850** — 분할 지급 테스트.
- **조정 약정 케이스:** ICR **3.2x → 2.4x**, 기준 **2.75x**; Current Ratio **1.31x → 1.19x**, 기준 **1.25x**; DSO **58 → 63일**, 기준 **60일**.
- **ER-01 날짜 충돌:** 감사 이메일은 **17 Dec 2026, 17:00 SGT**까지 지원 자료를 요청하고, SharePoint `Evidence Request Tracker`에는 **18 Dec 2026, 12:00 SGT**가 기록되어 있습니다. 두 타임스탬프를 모두 표시하고 한쪽을 덮어쓰지 않습니다.
- **시설 경계:** SGD 25.0M 전면 갱신은 승인되지 않았으며, 준비된 60일 브리지 옵션은 SGD 18.0M이고 SGD 7.0M을 보유합니다.

</details>

## Stage 2 — Copilot을 이용한 Outlook 초안 작성 및 코칭

**9분 · 2026년 12월 18일 신용위원회 조율 이메일 스레드**

### A. SharePoint 브리핑을 사용하는 Copilot 초안 작성

1. **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 이메일 스레드를 엽니다.
2. 전체 주제가 **`18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`**인지 확인합니다.
3. **Draft with Copilot**를 선택하고 프롬프트에서 `/`를 사용하여 **`/Meridian_PreClose_Executive_Briefing.docx`**를 참조합니다.

```text
/Meridian_PreClose_Executive_Briefing.docx를 사용하여 이 신용위원회 스레드에 전문적인 회신 초안을 작성하세요. 현재 사실만으로는 SGD 25.0M 전면 갱신이 뒷받침되지 않으며, SGD 7.0M을 보유하고 나머지 증빙 게이트가 미해결인 조건부 60일 SGD 18.0M 브리지만 위원회가 검토하도록 권고한다고 설명하세요. 브리핑, 약정 한도 및 ER-01부터 ER-06을 인용하세요. 승인 또는 전면 한도 확보를 약속하지 마세요.
```

**후속 질문**

```text
초안을 간결하고 위원회에 적합하게 작성하세요. SGD 18.0M 브리지 한도와 SGD 17.8M 조정 적격 차입 기반 간의 SGD 0.2M 차이를 명시하는 문장을 하나 추가하세요. 2026년 12월 18일 위원회 전에 증빙 담당자가 ER 상태를 확인하도록 요청하는 문장으로 마무리하세요.
```

### B. Copilot 코칭

**To/Cc**를 비운 뒤 다음 거친 초안을 새 **Outlook 회신 초안**에 의도적으로 붙여 넣고 텍스트를 선택합니다.

```text
재무팀은 아무것도 입증하지 못했고 계속 시간을 낭비하고 있습니다. Meridian의 변명은 용납할 수 없습니다. 미완료 증빙 뒤에 숨지 말고 지금 전체 25.0M을 추진해야 합니다. 위원회가 반대하면 관계를 방해하는 것입니다.
```

인라인 Copilot 메뉴에서 **Get coaching**(또는 도구 모음 Copilot 아이콘 → **Coaching by Copilot**)을 클릭해 Tone, Reader Sentiment 및 Clarity 제안을 확인한 뒤 Copilot에게 다음과 같이 요청합니다.

```text
이 초안의 Tone, Reader Sentiment 및 Clarity를 코칭하세요. 비난조 표현을 식별하고 위원회 사실을 유지하며 승인을 약속하지 않는 중립적이고 전문적인 재작성안을 제안하세요. 원본 이메일을 발송하거나 변경하지 마세요.
```

**상태 / 안전**

- **초안 저장 — 발송하지 않습니다.**
- 초안 작성 또는 코칭 전에 To/Cc가 채워져 있으면 지우고, 실제 테넌트 계정에 실수로 발송하지 않도록 합니다.
- 재작성안은 브리지가 조건부이며 SGD 7.0M을 계속 보유해야 한다고 명시해야 합니다.
- 미해결 증빙을 준비 완료 상태로 바꾸지 않습니다.

<details>
<summary><strong>확인 예시 — Stage 2 기준 데이터</strong></summary>

- SharePoint 참조는 `/Meridian_PreClose_Executive_Briefing.docx`로 해석되어야 합니다.
- **기준 위원회 입장:** 전면 SGD 25.0M 갱신은 승인되지 않았으며 참조 구조로만 제시됩니다.
- **준비된 브리지 입장:** 조건부 **60일 SGD 18.0M**, **SGD 7.0M**은 ER-01부터 ER-06의 종료를 기다려 보유합니다.
- **담보 주의 사항:** 조정 적격 차입 기반은 **SGD 17.8M**이므로 브리지 한도는 **조정 기준보다 SGD 0.2M 높으며** 명시적인 비상 처리 방안이 필요합니다.
- **코칭 결과:** 책임과 긴급성 표현을 줄이고 출처에 근거한 불확실성을 유지하며 무조건적 시설 요청보다 증빙, 담당자 및 의사결정을 요청합니다.
- `Draft with Copilot`과 `Coaching by Copilot` 모두 발송된 이메일이 아니라 **초안**을 남깁니다.

</details>

## Stage 3 — Outlook Calendar & Schedule with Copilot

**10분 · 3A Email → 3B–3D 캘린더 워크플로 주요 흐름**

기본 10분 진행은 **3A와 3B–3D에서 선택한 1~2개 하이라이트**로 구성합니다. 전체 3A–3D 순서는 한 번 리허설한 경우에만 실행합니다.
3D를 선택할 경우 3C를 먼저 완료하거나 발표자 본인의 주 캘린더에 미리 생성하고 확인된 0-attendee 개인 Focus Time 블록을 사용합니다. Calendar Instructions는 단독으로 실행할 수 있습니다.

### 3A. Email → Meeting Draft (`Schedule with Copilot`)

3A는 **18 Dec Credit Committee Alignment** 이메일 스레드에서 시작하여 제목, 참석자 및 첨부 컨텍스트를 가져옵니다. 3B는 Outlook Calendar에서 직접 시작합니다.

1. **New Outlook 또는 Outlook on the web**를 엽니다.
2. **18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge** 이메일 스레드를 엽니다.
3. **Schedule with Copilot**을 사용합니다. 먼저 클릭하여 미팅 창을 열고 해당 창의 Copilot 의제 지원 필드에 의제 프롬프트를 붙여 넣습니다.

**주요 프롬프트**

```text
18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge 스레드에서 신용위원장, 신용팀 리드, 재무 컨트롤러, 신용 애널리스트 및 관계 리드를 위한 30분 마감 전 조율 미팅 초안을 작성하세요. 약정 조정, 다섯 개 예외 그룹, ER-01부터 ER-06, ERP 및 담보 게이트, 보유된 SGD 7.0M과 조건부 SGD 18.0M 브리지를 다루는 의제를 구성하세요. 미팅을 승인하거나 위원회 승인을 약속하지 마세요.
```

**후속 질문**

```text
참석자, 마감일 및 담당자를 위해 위원회 스레드와 SharePoint Evidence Request Tracker만 사용하세요. ER-01 마감일 충돌과 ER-04 및 ER-05는 Unassigned로 표시하고 ER-06 공유 프로필 통제 게이트를 표시하세요. 위원회 기록과 시설 승인을 구분하세요.
```

제목, 참석자, 시간 및 ER-01~06 증빙 게이트를 수동으로 확인합니다.

- ER-01: 트래커에는 18 Dec 2026, 12:00 SGT, 이메일 충돌은 17 Dec 2026, 17:00 SGT.
- ER-02: 17 Dec 2026, 15:00 SGT — Partial.
- ER-03: 17 Dec 2026, 17:00 SGT — Open.
- ER-04: 18 Dec 2026, 09:00 SGT — Blocked, Unassigned.
- ER-05: TBD — Open, Unassigned.
- ER-06: 17 Dec 2026, 12:00 SGT — Partial.

**초안으로 저장 — 발송하지 않습니다.** 공유 데모 계정에 미팅 초대를 보내거나 가상의 의사결정 공간을 예약하지 않습니다.
3A에서는 **Send 드롭다운 화살표 → Save as draft**를 사용하고 **Send**를 누르지 않습니다.

### 3B. Calendar Event Form (`Auto draft an agenda` + `/` Context IQ & Tone/Length)

시드된 캘린더 이벤트는 필요 없습니다. 기존 SharePoint 자산 `/Meridian_PreClose_Executive_Briefing.docx`를 사용합니다.

1. New Outlook 또는 Outlook on the web에서 **Calendar → New event**를 엽니다.
2. 먼저 미팅 제목과 데모 참석자를 입력합니다. **Auto draft an agenda**가 나타나려면 이 작업이 필요합니다.
3. 이벤트 설명에서 **Alt+I** 또는 Copilot 아이콘으로 Copilot을 엽니다.
4. **Auto draft an agenda**를 선택하고 `/`를 입력한 다음 `/Meridian_PreClose_Executive_Briefing.docx`를 선택합니다.
5. 의제를 다듬고 **Adjust the tone or length**를 시연합니다. **Make it shorter**, **Make it longer** 또는 **Change Tone**을 사용할 수 있습니다.
6. `< Previous` 및 `Next >`로 결과를 검토합니다. 선택한 의제 버전을 이벤트 설명에 삽입하려면 **Keep it**을 선택하고, 삽입하지 않으려면 **Discard**를 선택합니다.
7. 초안을 유지하려면 **Send 드롭다운 화살표 → Save as draft**를 사용하고 **Send**를 누르지 않습니다. 폐기해도 됩니다.

다중 참석자 초대는 항상 미리보기/초안 상태로 유지하고 공유 데모 계정에는 발송하지 않습니다.

### 3C. Calendar의 Copilot Chat (`Chat-Assisted Scheduling` 및 Focus Time)

Outlook Calendar에서 **Copilot Chat**을 엽니다.

1. Meridian ER-01~06 검토용으로 발표자 본인의 주 캘린더에 **personal 45-minute Focus Time** 이벤트를 차단합니다. 이 블록에는 **0 attendees**가 있으며 초대는 발송되지 않습니다.
2. Copilot으로 Lee Gu 및 Lidia Holloway와의 30분 슬롯을 무료/바쁨 상태에서 확인하고 ER-01 마감일 충돌을 조정합니다. 권장 슬롯은 미리보기만 사용하고 절대 발송하지 않습니다.

0-attendee 블록은 발표자 본인의 주 캘린더에만 사용하고 공유 계정 참석자를 추가하지 않습니다.

### 3D. Calendar Automation (`Automatically Reschedule` 및 `Calendar Instructions`)

**Automatically Reschedule Events**

Automatically Reschedule Events를 사용하려면 3C를 먼저 완료하거나 발표자 본인의 주 캘린더에 미리 생성하고 확인된 0-attendee 개인 Focus Time 블록을 사용합니다.

1. 3C에서 저장한 개인 0-attendee Focus Time 블록 또는 발표자 본인의 주 캘린더에 사전 생성하고 확인된 0-attendee 개인 Focus Time 블록을 엽니다. 이벤트 시간은 5시간 이하인지 확인합니다.
2. **If conflicts arise, let Copilot reschedule this event**를 켭니다.
3. 열린 fallback 슬롯을 남긴 채 허용 요일/시간을 설정하고 **먼저 저장**합니다.
4. 같은 시간에 예를 들어 `Urgent 18 Dec Pre-Close Prep` 같은 개인 **Busy** 이벤트를 추가합니다.
5. Copilot이 Focus Time 블록을 자동으로 이동하고 해당 이동을 **Outlook Notifications pane**에 기록하는지 확인합니다.

공식 범위는 개인 또는 1:1 이벤트이며 Busy/OOF 충돌만 지원하고 Tentative 충돌은 지원하지 않습니다. 원하면 수업 후 테스트 개인 블록을 삭제합니다.

**Calendar Instructions**

Calendar Instructions는 단독으로 실행할 수 있습니다.

1. Copilot Chat에서 자연어 규칙을 입력합니다. 예: 자유일 때 Patti Fernandez의 Credit Committee 초대를 자동 수락하거나 제목이 `Weekly Status`인 미팅을 따릅니다.
2. Copilot confirmation card에서 멈추고 **Approve를 절대 클릭하지 않습니다**.
3. **Settings → Copilot → Calendar instructions**를 읽기 전용으로 확인합니다.

규칙을 나중에 삭제해도 이미 트리거된 작업은 되돌릴 수 없습니다. 수업 전에 테넌트 롤아웃 가용성을 확인합니다.

<details>
<summary><strong>확인 예시 — Stage 3 기준 데이터</strong></summary>

- **출처 스레드:** 주제 `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`.
- **3A 미팅 시간:** 30분.
- **주요 참가자:** Patti Fernandez (Credit Chair), Lee Gu (Credit Lead), Lidia Holloway (Financial Controller), Pradeep Gupta (Credit Analyst) 및 Megan Bowen (Relationship Lead). 발표자는 Engagement Coordinator로 유지합니다.
- **의제:** 약정 재계산, 상위 5개 예외 항목, ER 소유권 및 마감일 조정, ERP/공유 프로필 게이트, 담보 haircut 및 차입 기반, 브리지 조건 및 보유 tranche.
- **미발송 결과:** 참가자와 증빙 게이트가 수동으로 확인된 미팅 초안.
- **3B 결과:** `/Meridian_PreClose_Executive_Briefing.docx`를 기반으로 저장 전용 또는 폐기 가능한 캘린더 의제이며 미팅 초대는 발송되지 않습니다.
- **3C 결과:** 개인 45-minute 0-attendee Focus Time 블록과 Lee Gu 및 Lidia Holloway용 미리보기 전용 슬롯 권장.
- **3D 결과:** 선택적 일정 변경 개인 블록과 confirmation-card-only Calendar Instructions이며 Approve 클릭은 없습니다.
- **승인 주장 금지:** 위원회는 SGD 25.0M 갱신을 승인하는 것이 아니라 조건부 60일 SGD 18.0M 브리지를 검토합니다.

</details>
## Stage 4 — Teams 채널 Catch-Up 및 인용 감사

**10분 · 선별된 Teams 대화만**

각 채널을 열고 특정 답글이 여러 달린 대화를 선택합니다. Copilot에 전체 Team 또는 Workspace를 원클릭으로 요약하도록 요청하지 않습니다.

### A. `Audit-and-Exceptions`

2026년 12월 12일 11:00 SGT에 게시된 `Audit-and-Exceptions`의 조정 대화를 열고 다음 답글을 검토합니다.

- Financial Controller의 11:45 SGT 답글.
- Operations Risk Lead의 12:25 SGT 답글.
- Data Analytics Lead의 13:05 SGT 답글.

```text
이 2026년 12월 12일 Audit-and-Exceptions 대화 내용을 요약하세요. 다섯 개 예외 그룹, 정확한 합계 SGD 2,074,750, 담당자, 상태 및 마감일을 식별하세요. 모든 인용을 클릭하고 ER-04와 ER-05를 Unassigned로 표시하세요. 초안이나 구두 주장에서 종료 상태를 추론하지 마세요.
```

### B. `Collateral-and-IT-Controls`

2026년 12월 13일 09:30 SGT에 게시된 `Collateral-and-IT-Controls`의 담보 및 ERP 연표 대화를 열고 다음 답글을 검토합니다.

- Security Audit Lead의 10:15 SGT 답글.
- Credit Chair의 10:55 SGT 답글.

```text
이 2026년 12월 13일 Collateral-and-IT-Controls 대화 내용을 요약하세요. FIN_POST_SG02를 4 Dec, 7 Dec 및 11 Dec에 걸쳐 추적하고 PCJ-2612-03A/B, PCJ-2612-04 및 PCJ-2612-01과 연결하며 통제 게이트를 재무 노출과 별도로 유지하세요. 11 Dec 23:48 취소와 ER-06 Partial 상태를 인용하세요. 이름 있는 운영자와 개선 경계가 확인되지 않았다면 접근 로그를 완료된 것으로 처리하지 마세요.
```

**후속 질문 — 인용 감사**

```text
다음 항목만 나열하세요.
1. 선택한 스레드와 연결된 출처가 직접 뒷받침하는 확인된 사실;
2. 불완전한 증빙 격차: V0006 OldTech Supplies(PCJ-2612-02, SGD 450,000, ER-02 Partial)는 재활성화 신청과 구두 보증만 있으며 완전한 GRN과 조달 체인이 없으므로 구두 보증을 근거로 노출액을 줄이지 마세요. V0007 Harbour Legal(PCJ-2612-03A/B, SGD 200,000, ER-05 Open & Unassigned, Due TBD)은 중복 요약 설명만 있으며 두 장의 공식 인보이스 식별자, 서비스 기간 대응, 위임 범위 및 승인 기록이 없으므로 종결하지 마세요. V0001 Pacific Freight(PCJ-2612-05A-C, SGD 74,850)는 PO/검수 증빙과 SGD 25,000 이중 서명 한도를 회피했는지 테스트해야 하지만 데이터만으로 주관적 동기를 추론하지 마세요;
3. 확인된 공유 계정 사실과 FIN_POST_SG02의 미해결 명명 사용자 귀속;
4. 담당자가 없는 항목, 특히 ER-04와 ER-05.
Confirmed, Inferred, Assumed, Conflicting 또는 Unresolved를 사용하세요. 모든 행을 인용하세요.
```

**상태 / 안전**

- 확인된 사실에는 정확한 게시물/답글 또는 첨부 출처에 대한 클릭 인용이 필요합니다.
- 통제 게이트를 노출 금액과 분리해서 유지합니다.
- 구두 설명을 승인, 완료 또는 동기 없음이라는 결론으로 바꾸지 않습니다.

<details>
<summary><strong>확인 예시 — Stage 4 기준 데이터</strong></summary>

**제공된 대화에서 확인된 사항**

- 2026년 12월 12일 `Audit-and-Exceptions`의 조정 대화는 `PCJ-2612-01`부터 `PCJ-2612-05C`를 정확히 **SGD 2,074,750**로 조정합니다.
- `PCJ-2612-01`은 2026년 12월 11일 23:48에 게시되어 **SGD 1,250,000**입니다.
- `PCJ-2612-02`는 SGD 450,000 OldTech 휴면 공급업체 항목이며 ER-02는 **Partial**입니다.
- `PCJ-2612-03A/B`는 SGD 200,000 Harbour Legal 쌍이며 ER-05는 **Open, Unassigned, due TBD**입니다.
- `PCJ-2612-04`는 SGD 99,900 특수관계자/자가 승인 항목이며 ER-03는 **Open**입니다.
- `PCJ-2612-05A-C`는 각각 SGD 24,950인 세 건으로 합계 **SGD 74,850**입니다.
- 2026년 12월 13일 `Collateral-and-IT-Controls`의 담보 및 ERP 연표는 `FIN_POST_SG02`를 4 Dec, 7 Dec 및 11 Dec에 걸쳐 추적합니다. ER-06은 **Partial**이며 6주 권한 철회 추적과 공유 프로필 로그를 요청합니다.

**자동 확인이 아닌 분류가 필요한 사항**

- **V0006 OldTech Supplies(`PCJ-2612-02`, SGD 450,000):** ER-02는 **Partial**입니다. 재활성화 신청과 구두 보증만 있으며 완전한 입고 검수서(GRN) 및 조달 체인이 부족하므로 구두 보증을 근거로 노출액을 줄이지 마세요.
- **V0007 Harbour Legal(`PCJ-2612-03A/B`, SGD 200,000):** ER-05는 **Open & Unassigned, Due TBD**입니다. 중복 요약만으로는 종결할 수 없으며 두 장의 공식 인보이스 식별자, 서비스 기간 대응, 위임 범위 및 승인 기록이 없습니다.
- **V0001 Pacific Freight(`PCJ-2612-05A-C`, SGD 74,850):** 단일 설명만을 독립 증빙으로 간주하지 마세요. PO/검수 증빙을 확인하고 세 건이 SGD 25,000 이중 서명 한도를 회피했는지 테스트하세요. 데이터만으로 주관적 동기는 추론하지 않습니다.
- **`FIN_POST_SG02`(ER-06 Partial):** 12월 4, 7, 11일 야간 배치 사용은 확인되었지만 명명된 운영자 귀속과 보정 범위는 미확인입니다.

**누락된 소유권**

- ER-04는 **Blocked**, Unassigned이며 마감일은 18 Dec 2026, 09:00 SGT입니다.
- ER-05는 **Open**, Unassigned이며 마감일은 TBD입니다.

</details>

## Stage 5 — Teams Compose 재작성 및 에스컬레이션 게시

**7분 · `General` 채널**

다음 의도적으로 지저분한 메모 세트를 Teams compose box에 붙여 넣습니다.

```text
Meridian 18 Dec; 전면 25는 미확정이며 비율은 좋지 않습니다. 2.4 vs 2.75, current 1.19 vs 1.25, DSO 63 vs60. PCJ 목록: 1250000 마감 오류; 450k oldtech; 2x100k harbour; 99900 related; 3x24950. 합계 2074750.

ER1 마감일 충돌은 이메일 17 Dec 17:00 대 목록 18 Dec noon입니다. ER2는 Partial이며 oldtech GRN 관련 증빙입니다. ER3는 open; ER4는 6.4m collateral blocked이며 담당자 없음; ER5는 harbour이며 open이고 담당자 없음; ER6는 access partial입니다.

Inventory 28.9에서 unsigned in transit 2.3과 slow moving 4.1을 차감하면 eligible gross는 22.5이고, 70%는 15.75이며 2.05 receivables cushion을 더하면 17.8입니다. Bridge 18은 기준보다 0.2 높으며 7을 보유합니다. 준비 완료 약속은 없습니다. shared FIN_POST_SG02는 4,7,11 날짜에 사용되었으며 권한 철회 지연은 6주입니다.
```

1. 대상 수신자를 선택하거나 최종 에스컬레이션 수신자를 추가하지 않습니다.
2. **Copilot Rewrite**를 사용합니다.
3. **Adjust → Concise**를 선택한 후 **Adjust → Professional**을 검토합니다.
4. 각 상태 레이블, 담당자 및 다음 조치가 포함된 개괄 요약을 요구합니다.

**후속 질문**

```text
이 내용을 Teams compose box 내에서만 재작성하세요. 모든 정확한 금액, 18 Dec 위원회 일정 및 ER-01부터 ER-06 상태를 유지하세요. Confirmed, Inferred, Assumed, Conflicting 또는 Unresolved를 사용하세요. ER-04와 ER-05를 Unassigned로 이름 표시하세요. 미해결 항목마다 담당자와 다음 조치로 마무리하세요. 승인 언어를 추가하거나 브리지가 준비되었다고 말하지 마세요.
```

**상태 / 안전**

- **재작성만 수행 — 게시하거나 발송하지 않습니다.**
- 다음 세션의 반복을 위해 원본 메모를 변경하지 않고 유지합니다.
- 게시물은 60일 브리지가 승인되었거나 전면 갱신이 준비되었다고 주장하지 않습니다.

<details>
<summary><strong>확인 예시 — Stage 5 기준 데이터</strong></summary>

간결하고 전문적인 재작성안에는 다음이 포함되어야 합니다.

| 항목 | 필요한 상태 |
| --- | --- |
| 약정 | `⇄ 상충됨` / `✓ 확인됨` 입력: ICR 2.4x 대 2.75x, Current Ratio 1.19x 대 1.25x, DSO 63 대 60. |
| 상위 5개 | `✓ 확인됨` 합계 **SGD 2,074,750**; 정확한 PCJ-2612 ID와 금액을 유지합니다. |
| ER-01 | `⇄ 상충됨`; Lidia Holloway; 이메일 17 Dec 2026, 17:00 SGT 대 트래커 18 Dec 2026, 12:00 SGT. |
| ER-02 | `… 미해결` / `Partial`; Isaiah Langer; 17 Dec 2026, 15:00 SGT; GRN 및 재활성화 증빙이 불완전합니다. |
| ER-03 | `… 미해결` / `Open`; Lidia Holloway; 17 Dec 2026, 17:00 SGT. |
| ER-04 | `… 미해결` / `Blocked`; Unassigned; 18 Dec 2026, 09:00 SGT; SGD 6.4M 통합 노출액. |
| ER-05 | `… 미해결` / `Open`; Unassigned; 마감일 TBD. |
| ER-06 | `… 미해결` / `Partial`; Diego Siciliani; 17 Dec 2026, 12:00 SGT. |
| 시설 | `✓ 확인됨` 기준선: 전면 SGD 25.0M은 승인되지 않았습니다. 조건부 SGD 18.0M 60일 브리지를 권고하며 SGD 7.0M을 보유합니다. |

</details>

## Stage 6 — 간앱 종합 및 최종 검토

**11분 · Teams의 M365 간앱 채팅에서 Copilot**

Teams에서 M365용 **Copilot**을 열고 하나의 간앱 종합 프롬프트를 실행합니다. 다음을 모두 포함해야 합니다.

- 네 개의 Outlook 스레드: 매출 취소 검토, 공급업체/지급 예외, 담보 및 ERP 접근, 2026년 12월 18일 위원회 조율.
- 세 개의 Teams 채널: `General`, `Audit-and-Exceptions`, `Collateral-and-IT-Controls`.
- SharePoint: `Meridian_PreClose_Executive_Briefing.docx`, `Meridian_IT_Access_and_Collateral_Review_Notes.docx`, `Meridian_Covenant_Impact_Analysis.xlsx`, `Meridian_Exception_Exposure_Schedule.xlsx`, `Meridian_Collateral_Borrowing_Base.xlsx`, `Evidence Request Tracker`, `Credit Committee Decision Log`.

**주요 프롬프트**

```text
신용위원회 서기로서 행동하세요. 네 개의 Outlook 스레드, 세 개의 Teams 채널 및 나열된 SharePoint 브리핑, 통합 문서와 목록 전체에서 모든 간채널 모순과 미해결 항목을 식별하세요. 1페이지 분량의 18 Dec Credit Committee Pre-Read & Action Matrix를 작성하세요. 각 행에 상태 레이블, 정확한 출처 인용, 노출액 또는 비율, 담당자, 마감일, 다음 조치 및 위원회 영향을 표시하세요. 전면 SGD 25.0M 갱신과 조건부 SGD 18.0M 60일 브리지를 구분하세요. 브리지가 승인되거나 준비되었다고 표현하지 마세요.
```

**후속 질문**

```text
위원회 의사결정 종속성 순서대로 페이지를 구성하세요. 약정, 다섯 개 예외 그룹, ER-01~06, ERP 통제 게이트, 담보 한도 및 보유 tranche 순입니다. PCJ와 ER 합계를 정확히 조정하세요. 마지막 열을 “Release / Hold / Escalate”로 만들고 17 Dec 2026, 17:00 SGT 대 18 Dec 2026, 12:00 SGT의 ER-01 충돌을 포함하세요. 각 인용을 정확한 이메일, Teams 게시물/답글 또는 SharePoint 항목으로 연결하세요.
```

**상태 / 안전**

- 결과는 시설 승인서가 아니라 사전검토 자료 및 조치 매트릭스입니다.
- `⇄ 상충됨`에는 충돌하는 두 타임스탬프 또는 입장 모두 포함해야 합니다.
- `… 미해결`에는 담당자와 마감일을 포함해야 하며 “TBD”는 담당자가 아닙니다.
- 최종 출력은 아래 정답과 대조하여 검토해야 합니다.

<details>
<summary><strong>확인 예시 — Stage 6 기준 데이터</strong></summary>

**위원회 핵심**

- **조건:** 2026년 12월 18일 사실만으로는 전면 SGD 25.0M 갱신이 승인되지 않았습니다.
- **권장 통제 자세:** ER-01부터 ER-06 종료를 기다려 **60일 SGD 18.0M 브리지**를 검토하고 **SGD 7.0M을 보유**합니다.
- **담보:** 조정 적격 차입 기반은 **SGD 17.8M**이며 브리지 한도는 이를 SGD 0.2M 초과합니다.
- **상위 5개:** 합계 **SGD 2,074,750**입니다. 개별 그룹을 상계, 반올림 또는 대체하지 않습니다.

| 위원회 종속 항목 | 상태 | 기준 데이터 | 다음 조치 |
| --- | --- | --- | --- |
| ICR | `⇄ 상충됨` / `✓ 확인됨` 지표 | 기준 3.2x → 조정 2.4x; 소프트 트리거 2.75x | Lidia Holloway와 Pradeep Gupta가 ER-01을 검증하고 lock 전에 재계산합니다. |
| Current Ratio | `⇄ 상충됨` / `✓ 확인됨` 지표 | 기준 1.31x → 조정 1.19x; 최소 기준 1.25x | Lidia Holloway가 위원회 전에 운전자본을 조정합니다. |
| DSO | `⇄ 상충됨` / `✓ 확인됨` 지표 | 58 → 63일; 최대 60일 | Lidia Holloway가 매출채권과 연체 처리를 검증합니다. |
| PCJ-2612-01 | `… 미해결` | SGD 1,250,000; 2026년 12월 11일 23:48; ER-01 Open | 취소 지원 자료를 확보하고 마감일 충돌을 조정합니다. |
| PCJ-2612-02 | `… 미해결` | SGD 450,000; 2026년 12월 9일 19:40; ER-02 Partial | Isaiah Langer가 재활성화 및 GRN 증빙을 완료합니다. |
| PCJ-2612-03A/B | `… 미해결` | SGD 200,000; 2026년 12월 4일 23:01/23:03; ER-05 Open, Unassigned | 담당자를 지정하고 인보이스와 범위 확인 자료를 확보합니다. |
| PCJ-2612-04 | `… 미해결` | SGD 99,900; 2026년 12월 7일 22:55; ER-03 Open | Lidia Holloway가 이사회 공개 자료와 금리 벤치마크를 확보합니다. |
| PCJ-2612-05A-C | `… 미해결` | SGD 74,850; 2026년 12월 10일 21:10/21:12/21:14 | 통제 담당자가 연계 지침과 이중 승인 경로를 테스트합니다. |
| ER-04 | `… 미해결` / `Blocked` | SGD 6.4M 재고 haircut; Unassigned; 마감 2026년 12월 18일 09:00 SGT | 담당자를 지정하고 aging 및 서명된 MY/TH 재고 실사표를 확보합니다. |
| ERP / ER-06 | `… 미해결` / `Partial` | 지연된 권한 철회 및 `FIN_POST_SG02`; Diego Siciliani; 마감 2026년 12월 17일 12:00 SGT | 인증, 게시 및 이름 있는 운영자 증빙을 확보하고 통제 게이트를 유지합니다. |

**ER 상태 요약**

- ER-01: Open — Lidia Holloway — 트래커 마감 2026년 12월 18일 12:00 SGT; 이메일 충돌은 2026년 12월 17일 17:00 SGT.
- ER-02: Partial — Isaiah Langer — 2026년 12월 17일 15:00 SGT.
- ER-03: Open — Lidia Holloway — 2026년 12월 17일 17:00 SGT.
- ER-04: Blocked — Unassigned — 2026년 12월 18일 09:00 SGT.
- ER-05: Open — Unassigned — 마감 TBD.
- ER-06: Partial — Diego Siciliani — 2026년 12월 17일 12:00 SGT.

**위원회 산출물**

페이지에는 권고, 조건부 승인 경계 및 보유 SGD 7.0M tranche에 대한 별도 해제 의사결정이 포함되어야 합니다. 브리지가 준비되었다거나 전면 시설이 승인되었다고 말하지 않습니다.

</details>

## 선택 확장 A — 60초 Live Teams Meeting Copilot & Recap

Live Transcription을 활성화한 **별도의 비공개 예약 Teams 데모 미팅**을 사용합니다. 주최자와 모든 참석자를 권한이 부여된 비공유 데모 신원으로 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다. 이 미팅은 Stage 3의 미발송 초안, Teams 채널 미팅 또는 임시 통화가 아니어야 합니다.

Teams AI 요약/Recap 임계값을 충족하려면 미팅을 **최소 5분 이상** 진행합니다. 미팅 중에는 라이브 **Meeting Copilot**을 사용하여 결정, 미해결 게이트, 담당자 및 다음 조치를 표시하는 60초 2인 스크립트를 실행합니다. Recap 확인은 미팅 종료 후로 엄격히 제한합니다. 세션 전에 테넌트에서 Teams 전사 및 Meeting Copilot을 허용하는지 확인합니다.

### 60초 2인 스크립트

| 초 | 발표자 | 파트너 |
| --- | --- | --- |
| 0–15 | “이 미팅에서 논의된 결정과 미해결 증빙 게이트를 Meeting Copilot에 표시하도록 요청하세요.” | “출력을 그대로 수용하지 말고 ER 트래커와 대조하여 각 항목을 검증하세요.” |
| 15–30 | “ER-01 마감일 충돌과 ER-04 및 ER-05 담당자를 확인하도록 요청하세요.” | “Unassigned/TBD는 통제된 것이 아니라 미해결이라고 지적하세요.” |
| 30–45 | “담보 결과와 브리지/보유 tranche 구분을 요청하세요.” | “정확한 경계를 반복하세요: SGD 18.0M 조건부, SGD 7.0M 보유.” |
| 45–60 | “라이브 Meeting Copilot에 담당자와 다음 조치 필드만 요청하세요.” | “라이브 중에는 Recap을 검증하지 않고 승인 주장과 전면 갱신 약속 없이 마무리하세요.” |

### Meeting Copilot / Recap 프롬프트

**1. 미팅 중**

```text
지금까지 논의된 결정, 미해결 증빙 게이트, 담당자 및 마감일을 나열하세요. 확인된 사실과 검증되지 않은 발언을 구분하고 ER-04와 ER-05를 Unassigned로 표시하세요. 미팅 증빙과 SharePoint ER 트래커를 인용하세요.
```

**2. 미팅 중 후속 질문**

```text
위원회 경계를 요약하세요. SGD 25.0M은 승인되지 않았고 조건부 브리지는 60일간 SGD 18.0M이며 SGD 7.0M은 계속 보유합니다. SGD 17.8M 조정 차입 기반 대비 SGD 0.2M 차이를 확인하고 다음 조치를 나열하세요.
```

**3. 미팅 후 — Intelligent Recap / Outlook Calendar Recap**

```text
다음 항목을 포함한 증빙 중심의 요약을 작성하세요. 결정, 담당자, 마감일, 상태, 출처 인용 및 위원회 영향. 조건부 브리지 또는 미해결 ER 게이트를 승인으로 바꾸지 마세요. 전면 갱신과 브리지의 차이를 유지하세요.
```

미팅이 종료되고 recap 아티팩트가 준비되면 다음을 실행합니다.

1. **Teams Intelligent Recap**을 확인합니다.
2. New Outlook 또는 Outlook on the web에서 Outlook Calendar의 같은 과거 이벤트를 엽니다.
3. Calendar에서 직접 미팅 요약, 트랜스크립트, 녹화 및 공유 파일 링크를 포함한 **Meeting Recap in Outlook Calendar**를 확인합니다.
4. 녹화를 표시할 경우 해당 미팅에서 녹화를 시작하거나 자동 녹화를 활성화하고, 결과 녹화가 Presenter로 열리고 재생되는지 확인하세요. 그렇지 않으면 데모에서 녹화를 생략합니다. 공유 파일 링크를 표시할 경우 해당 공유 파일이 Presenter가 별도로 액세스할 수 있는지 확인합니다.
5. 검증 범위는 이 Teams 미팅으로만 제한합니다. 공식 제외 대상은 Teams가 아닌 미팅, 임시 통화, Teams 채널 미팅 및 M365 그룹 캘린더입니다.

## 선택 확장 C — Outlook Calendar Meeting Prep (`Prepare for your meeting with Copilot`)

**사전 요구 사항**

- Presenter가 액세스할 수 있는 **이미 예약되어 사전 점검된 예정 1:1 또는 콘텐츠가 풍부한 데모 미팅**을 사용합니다.
- 주최자와 참석자를 권한이 부여된 비공유 데모 신원으로만 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다.
- 공유 데모 계정에는 초대를 보내지 않습니다. 미발송 초안은 Insights를 트리거하지 않습니다.
- 수업 전에 **Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings**를 확인합니다.

**워크스루**

1. New Outlook 또는 Outlook on the web에서 예약된 미팅 이벤트를 엽니다.
2. 상단의 **Prepare for this meeting** Insights 카드를 확인합니다.
3. Overview, Tasks, Actions, Recap, Topics 및 관련 이메일/문서를 검토합니다.
4. 카드 나머지 내용을 펼치려면 **Show more**를 클릭하고, Copilot과 채팅에서 계속 준비하려면 **suggested prompt(추천 프롬프트)**를 선택합니다.

**Fallback**

사전 준비형 Insights를 사용할 수 없거나 인덱싱되지 않은 경우 이벤트에서 직접 **Copilot Chat prep**을 사용하는 방법은 **fallback**입니다. 이 fallback에만 Prompt #25를 사용합니다. 채팅 fallback은 사전 준비형 Calendar Insights 카드가 작동한다는 증거가 아닙니다.