**언어:** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · **한국어**

[개요](./README.md) · [실습 가이드](./lab.md) · **프롬프트 팩** · [강사 가이드](./instructor-guide.md) · [데이터 미리보기](./data-preview.md)

# Outlook & Teams Copilot 단계별 신용·재무·감사 프롬프트 팩

[README](./README.md), [실습 가이드](./lab.md), [강사 가이드](./instructor-guide.md)와 함께 사용하세요.

## 1. Stage 1 — 스레드 요약

- **위치:** Outlook
- **출처 / 스레드:** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **상태:** **요약만 수행 — 번호가 매겨진 인용을 클릭하고 이메일을 발송하거나 수정하지 않습니다.**

```text
신용 애널리스트로서 행동하세요. 2026년 12월 18일 마감 전 신용위원회를 위해 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 이메일 스레드를 요약하세요. 이메일 번호를 인용하고 정확한 금액, 비율, 날짜 및 담당자를 유지하세요. 확인된 사실과 미해결 증빙을 구분하세요. ER-01의 마감일 충돌 또는 파일 요청을 완료된 결과로 바꾸지 마세요.
```

## 2. Stage 1 — 간스레드 받은 편지함 분류

- **위치:** Copilot Chat in Outlook
- **출처 / 스레드:** 매출 취소(5개), 공급업체/지급 예외(5개), 담보 및 ERP 접근(4개), 2026년 12월 18일 위원회 조율(4개)
- **스레드 주제:**
  - `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
  - `Meridian Retail Pre-Close Exceptions: Dormant Vendor, Related-Party & Split Disbursements`
  - `Meridian Retail Collateral Haircut & ERP Privileged Access Findings`
  - `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **채팅 분석만 수행 — 받은 편지함 변경 없음.**

```text
매출 취소, 공급업체 예외, 담보 및 ERP 접근, 2026년 12월 18일 신용위원회를 다루는 최근 모든 Meridian Retail Pre-Close Review 이메일을 종합하여 위원회를 위한 상위 5개 마감 전 노출 테이블을 작성하세요. PCJ-2612-01부터 PCJ-2612-05C, 정확한 SGD 금액, 조정된 약정 지표 세 가지, ER-01의 이메일 대 목록 마감일 충돌 및 누락된 담당자를 포함하세요. ✓ 확인됨, ≈ 추론됨, ? 가정됨, ⇄ 상충됨 및 … 미해결을 사용하세요. 각 출처를 인용하세요.
```

## 3. Stage 1 — 정확한 기준 데이터 후속 질문

- **위치:** Copilot Chat in Outlook
- **출처 / 스레드:** 네 개의 Outlook 스레드와 SharePoint 약정 및 예외 통합 문서
- **상태:** **질문 답변만 수행 — 인용을 검증합니다.**

```text
네 개의 Outlook 스레드와 연결된 SharePoint 약정 및 예외 통합 문서를 기준으로 정확한 상위 5개 마감 전 노출 합계, 조정된 약정 비율 세 가지(ICR, Current Ratio, DSO) 및 ER-01 마감 타임스탬프 두 개를 독립적으로 계산해 나열하세요. 학습자가 실습 가이드의 `<details>` Ground Truth와 대조할 수 있도록 간결한 표로 반환하고 모든 결과를 인용하며, 캘린더 요약을 출처 인용으로 대체하지 마세요.
```

## 4. Stage 2 — 임원 브리핑을 사용하는 Copilot 초안 작성

- **위치:** Outlook
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **출처 / SharePoint:** `/Meridian_PreClose_Executive_Briefing.docx`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
/Meridian_PreClose_Executive_Briefing.docx를 사용하여 이 신용위원회 스레드에 전문적인 회신 초안을 작성하세요. 현재 사실만으로는 SGD 25.0M 전면 갱신이 뒷받침되지 않으며, SGD 7.0M을 보유하고 ER-01부터 ER-06이 미해결인 조건부 60일 SGD 18.0M 브리지만 위원회가 검토하도록 권고한다고 설명하세요. 약정 비율과 조정 차입 기반을 인용하세요. 승인 또는 전면 한도 확보를 약속하지 마세요.
```

## 5. Stage 2 — 초안 후속 질문

- **위치:** Outlook 초안 작성기
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **출처 / SharePoint:** 임원 브리핑 및 담보 통합 문서
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
초안을 간결하고 위원회에 적합하게 작성하세요. SGD 18.0M 브리지 한도와 SGD 17.8M 조정 적격 차입 기반 간의 SGD 0.2M 차이를 명시하는 문장을 하나 추가하세요. 2026년 12월 18일 위원회 전에 증빙 담당자가 ER 상태를 확인하도록 요청하는 문장으로 마무리하세요.
```

## 6. Stage 2 — Copilot 코칭

- **위치:** Outlook
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **코칭만 수행 — 원본 이메일을 발송하거나 변경하지 않습니다.**
- **UI 작업:** To/Cc를 비우고 거친 문장을 새 이메일 회신 초안에 붙여 넣어 선택한 뒤 인라인 Copilot 메뉴에서 **Get coaching**(또는 도구 모음 Copilot 아이콘 → **Coaching by Copilot**)을 클릭해 Tone, Reader Sentiment 및 Clarity를 확인하고 아래 프롬프트를 실행합니다.

먼저 다음 거친 문장을 붙여 넣습니다.

```text
재무팀은 아무것도 입증하지 못했고 계속 시간을 낭비하고 있습니다. Meridian의 변명은 용납할 수 없습니다. 미완료 증빙 뒤에 숨지 말고 전체 25.0M을 지금 추진해야 합니다. 위원회가 반대하면 관계를 방해하는 것입니다.
```

그 다음 다음 프롬프트를 실행합니다.

```text
이 초안의 Tone, Reader Sentiment 및 Clarity를 코칭하세요. 비난조 표현을 식별하고 위원회 사실을 유지하며 승인을 약속하지 않는 중립적이고 전문적인 재작성안을 제안하세요. 원본 이메일을 발송하거나 변경하지 마세요.
```

## 7. Stage 2 — 코칭된 재작성 후속 질문

- **위치:** Outlook 초안 작성기
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
거친 초안을 차분하고 책임 있는 위원회 회신으로 재작성하세요. 정확한 시설 금액과 조건, 약정 한도, 미해결 증빙 및 권고, 조건부 승인과 한도 해제의 차이를 유지하세요.
```

## 8. Stage 3 — Copilot 일정 예약

- **위치:** **New Outlook 또는 Outlook on the web**, 2026년 12월 18일 위원회 조율 스레드에서 시작
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **초안으로 저장 — 미팅 초대를 발송하지 않습니다.**
- **UI 작업:** 먼저 **Schedule with Copilot**을 클릭해 미팅 창을 열고, 해당 미팅 창의 Copilot 의제 지원 필드에 의제 최적화 프롬프트를 붙여 넣습니다.

```text
이 신용위원회 스레드에서 신용위원장, 신용팀 리드, 재무 컨트롤러, 신용 애널리스트 및 관계 리드를 위한 30분 마감 전 조율 미팅 초안을 작성하세요. 약정 조정, 다섯 개 예외 그룹, ER-01부터 ER-06, ERP 및 담보 게이트, 보유된 SGD 7.0M과 조건부 SGD 18.0M 브리지를 다루는 의제를 구성하세요. 미팅을 승인하거나 위원회 승인 가능성을 약속하지 마세요.
```

## 9. Stage 3 — 일정 예약 후속 질문

- **위치:** New Outlook 또는 Outlook on the web의 미팅 초안
- **출처 / SharePoint:** `Evidence Request Tracker`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
참석자, 마감일 및 담당자를 위해 위원회 스레드와 SharePoint Evidence Request Tracker만 사용하세요. ER-01 마감일 충돌과 ER-04 및 ER-05는 Unassigned로 표시하고 ER-06 공유 프로필 통제 게이트를 표시하세요. 위원회 기록과 시설 승인을 구분하세요.
```

## 10. Stage 4 — `Audit-and-Exceptions`의 Teams Catch-Up

- **위치:** Microsoft Teams
- **출처 / 채널:** `Audit-and-Exceptions`
- **출처 / 스레드:** 2026년 12월 12일 11:00 SGT에 게시된 조정 대화로, 답글은 11:45, 12:25 및 13:05에 게시됨
- **상태:** **Catch-Up 읽기만 수행 — Teams 게시물 없음.**

```text
이 2026년 12월 12일 Audit-and-Exceptions 대화 내용을 요약하세요. 다섯 개 예외 그룹, 정확한 합계 SGD 2,074,750, 담당자, 상태 및 마감일을 식별하세요. 모든 인용을 클릭하고 ER-04와 ER-05를 Unassigned로 표시하세요. 초안이나 구두 주장에서 종료 상태를 추론하지 마세요.
```

## 11. Stage 4 — 감사 인용 확인

- **위치:** Microsoft Teams
- **출처 / 채널:** `Audit-and-Exceptions`
- **출처 / SharePoint:** `Exception Exposure Schedule` 및 `Evidence Request Tracker`
- **상태:** **인용 감사만 수행 — Teams 게시물 없음.**

```text
PCJ-2612-01부터 PCJ-2612-05C의 확인된 분개 사실과 미해결 증빙을 구분하세요. 공급업체 매핑을 유지하세요. PCJ-2612-02는 V0006, PCJ-2612-03A/B는 V0007, PCJ-2612-04는 V0005, PCJ-2612-05A-C는 V0001입니다. 모든 금액 뒤의 정확한 게시물/답글 또는 SharePoint 행을 인용하세요. V0006 OldTech(SGD 450,000, ER-02 Partial)는 재활성화 신청과 구두 보증만 있고 완전한 GRN/조달 체인이 없으므로 구두 보증을 근거로 노출액을 줄이지 마세요. V0007 Harbour Legal(SGD 200,000, ER-05 Open/Unassigned, 마감일 TBD)은 공식 인보이스 식별자 두 개, 서비스 기간 대응, 위임 범위 및 승인 기록이 필요하므로 종결하지 마세요. V0001 Pacific Freight(SGD 74,850)는 PO/검수 증빙과 이중 서명 한도 회피 테스트가 필요하며 데이터만으로 동기를 추론하지 마세요. ER-03 Open과 FIN_POST_SG02 ER-06 Partial을 유지하세요.
```

## 12. Stage 4 — `Collateral-and-IT-Controls`의 Teams Catch-Up

- **위치:** Microsoft Teams
- **출처 / 채널:** `Collateral-and-IT-Controls`
- **출처 / 스레드:** 2026년 12월 13일 09:30 SGT에 게시된 담보 및 ERP 연표로, 답글은 10:15 및 10:55에 게시됨
- **상태:** **Catch-Up 읽기만 수행 — Teams 게시물 없음.**

```text
이 2026년 12월 13일 Collateral-and-IT-Controls 대화 내용을 요약하세요. FIN_POST_SG02를 4 Dec, 7 Dec 및 11 Dec에 걸쳐 추적하고 PCJ-2612-03A/B, PCJ-2612-04 및 PCJ-2612-01과 연결하며 통제 게이트를 재무 노출과 별도로 유지하세요. 11 Dec 23:48 취소와 ER-06 Partial 상태를 인용하세요. 이름 있는 운영자와 개선 경계가 확인되지 않았다면 접근 로그를 완료된 것으로 처리하지 마세요.
```

## 13. Stage 4 — 검증된 사실 대 검증되지 않은 발언

- **위치:** Microsoft Teams
- **출처 / 채널:** `Audit-and-Exceptions` 및 `Collateral-and-IT-Controls`
- **상태:** **분류만 수행 — Teams 게시물 없음.**

```text
다음 항목만 나열하세요.
1. 선택한 게시물/답글 또는 SharePoint 출처가 직접 뒷받침하는 확인된 사실;
2. 불완전한 증빙 격차: V0006 OldTech(재활성화 신청과 구두 보증만 있으며 완전한 GRN/조달 체인이 없으므로 노출액을 줄이지 마세요), V0007 Harbour Legal(중복 요약만 있으며 공식 인보이스 식별자 두 개, 서비스 기간 대응, 위임 범위 및 승인 기록이 부족), V0001 Pacific Freight(PO/검수 증빙과 SGD 25,000 이중 서명 한도 회피 테스트가 필요하며 주관적 동기를 데이터만으로 추론하지 마세요);
3. 확인된 공유 계정 사실과 FIN_POST_SG02의 미해결 명명 사용자 귀속;
4. 누락된 담당자 항목, 특히 ER-04와 ER-05.
✓ 확인됨, ≈ 추론됨, ? 가정됨, ⇄ 상충됨 및 … 미해결을 사용하세요. 모든 행을 인용하세요.
```

## 14. Stage 5 — 지저분한 에스컬레이션 메모 재작성

- **위치:** Teams `General` 채널 compose box
- **출처 / 채널:** `General`
- **상태:** **재작성만 수행 — 게시하거나 발송하지 않습니다.**

[실습 가이드](./lab.md)의 원본 메모를 붙여 넣은 다음 실행합니다.

```text
이 내용을 Teams compose box 내에서만 재작성하세요. 모든 정확한 금액, 2026년 12월 18일 위원회 일정 및 ER-01부터 ER-06 상태를 유지하세요. ✓ 확인됨, ≈ 추론됨, ? 가정됨, ⇄ 상충됨 및 … 미해결을 사용하세요. ER-04와 ER-05를 Unassigned로 이름 표시하세요. 미해결 항목마다 담당자와 다음 조치로 마무리하세요. 승인 언어를 추가하거나 브리지가 준비되었다고 말하지 마세요.
```

## 15. Stage 5 — 간결한 전문적 조정

- **위치:** Teams `General` 채널 compose box
- **출처 / 채널:** `General`
- **상태:** **조정만 수행 — 게시하거나 발송하지 않습니다.**

```text
재작성안을 Concise로 조정한 다음 Professional로 조정하세요. 신용, 재무 및 감사 대상자를 위한 개괄 위원회 요약을 작성하세요. 정확한 ER 담당자, 마감일 및 상태 레이블을 유지하고 SGD 25.0M 갱신과 조건부 SGD 18.0M 60일 브리지 및 보유 SGD 7.0M tranche를 구분하세요.
```

## 16. Stage 6 — M365 Copilot 간앱 종합

- **위치:** Teams — M365 Copilot 간앱 채팅
- **출처 / Outlook:** 매출 취소 검토, 공급업체/지급 예외, 담보 및 ERP 접근, 2026년 12월 18일 위원회 조율의 네 스레드 그룹
- **출처 / Teams:** `General`, `Audit-and-Exceptions`, `Collateral-and-IT-Controls`
- **출처 / SharePoint:** 임원 브리핑, IT/담보 메모, 약정 통합 문서, 예외 통합 문서, 담보 통합 문서, Evidence Request Tracker, Credit Committee Decision Log
- **상태:** **채팅 결과만 수행 — 미팅, 이메일 또는 게시 조치 없음.**

```text
신용위원회 서기로서 행동하세요. 네 개의 Outlook 스레드, 세 개의 Teams 채널 및 나열된 SharePoint 브리핑, 통합 문서와 목록 전체에서 모든 간채널 모순과 미해결 항목을 식별하세요. 1페이지 분량의 18 Dec Credit Committee Pre-Read & Action Matrix를 작성하세요. 각 행에 상태 레이블, 정확한 출처 인용, 노출액 또는 비율, 담당자, 마감일, 다음 조치 및 위원회 영향을 표시하세요. 전면 SGD 25.0M 갱신과 조건부 SGD 18.0M 60일 브리지를 구분하세요. 브리지가 승인되거나 준비되었다고 표현하지 마세요.
```

## 17. Stage 6 — 사전검토 후속 질문

- **위치:** Teams — M365 Copilot 간앱 채팅
- **출처 / 전체:** 네 개의 Outlook 스레드, 세 개의 Teams 채널 및 SharePoint 증빙
- **상태:** **출력 검토만 수행 — 발송/게시/예약 조치 없음.**

```text
위원회 의사결정 종속성 순서대로 페이지를 구성하세요. 약정, 다섯 개 예외 그룹, ER-01~06, ERP 통제 게이트, 담보 한도 및 보유 tranche 순입니다. PCJ와 ER 합계를 정확히 조정하세요. 마지막 열을 “Release / Hold / Escalate”로 만들고 17 Dec 2026, 17:00 SGT 대 18 Dec 2026, 12:00 SGT의 ER-01 충돌을 포함하세요. 각 인용을 정확한 이메일, Teams 게시물/답글 또는 SharePoint 항목으로 연결하세요.
```

## 18. Optional A — 미팅 중 Meeting Copilot

- **위치:** Meeting Copilot이 활성화된 라이브 Teams 미팅
- **출처 / 미팅:** 캘린더, 트랜스크립트 및 미팅 채팅
- **상태:** **라이브 요약만 수행 — 초대 또는 미팅 조치 없음.**

```text
지금까지 논의된 결정, 미해결 증빙 게이트, 담당자 및 마감일을 나열하세요. 확인된 사실과 검증되지 않은 발언을 구분하고 ER-04와 ER-05를 Unassigned로 표시하세요. 미팅 증빙과 SharePoint ER 트래커를 인용하세요.
```

## 19. Optional A — 미팅 후속 질문

- **위치:** 라이브 Teams 미팅
- **출처 / 미팅:** 미팅 채팅 및 지원 SharePoint 출처
- **상태:** **미팅 요약 검토만 수행 — 승인 없음.**

```text
위원회 경계를 요약하세요. SGD 25.0M은 승인되지 않았고 조건부 브리지는 60일간 SGD 18.0M이며 SGD 7.0M은 계속 보유합니다. SGD 17.8M 조정 차입 기반 대비 SGD 0.2M 차이를 확인하고 다음 조치를 나열하세요.
```

## 20. Optional A — Intelligent Recap

- **위치:** Teams Intelligent Recap
- **출처 / 미팅:** 참석자, 트랜스크립트, 미팅 채팅 및 연결된 SharePoint 증빙
- **상태:** **요약 검토만 수행 — 미팅 또는 시설 승인 없음.**

```text
다음 항목을 포함한 증빙 중심 요약을 작성하세요. 결정, 담당자, 마감일, 상태, 출처 인용 및 위원회 영향. 조건부 브리지 또는 미해결 ER 게이트를 승인으로 바꾸지 마세요. 전면 갱신과 브리지의 차이를 유지하세요.
```

Copilot은 제안을 제공하며 팀이 검증합니다. 교육용 연습이며 신용, 감사 또는 법률 자문이 아닙니다.
