**언어:** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · **한국어**

[개요](./README.md) · [실습 가이드](./lab.md) · **프롬프트 팩** · [강사 가이드](./instructor-guide.md) · [데이터 미리보기](./data-preview.md)

# Outlook & Teams Copilot 단계별 신용·재무·감사 프롬프트 팩

[README](./README.md), [실습 가이드](./lab.md), [강사 가이드](./instructor-guide.md)와 함께 사용하세요.

## 1. Stage 1 — Thread summary

- **위치:** Outlook
- **출처 / 스레드:** `Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact`
- **상태:** **요약만 수행 — 번호가 매겨진 인용을 클릭하고 이메일을 발송하거나 수정하지 않습니다.**

```text
신용 애널리스트로서 행동하세요. 2026년 12월 18일 마감 전 신용위원회를 위해 Meridian Retail Pre-Close Review: SGD 1.25M Revenue Reversal & ICR Covenant Impact 이메일 스레드를 요약하세요. 이메일 번호를 인용하고 정확한 금액, 비율, 날짜 및 담당자를 유지하세요. 확인된 사실과 미해결 증빙을 구분하세요. ER-01의 마감일 충돌 또는 파일 요청을 완료된 결과로 바꾸지 마세요.
```

## 2. Stage 1 — Cross-thread inbox triage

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

## 3. Stage 1 — Follow-up for exact ground truth

- **위치:** Copilot Chat in Outlook
- **출처 / 스레드:** 네 개의 Outlook 스레드와 SharePoint 약정 및 예외 통합 문서
- **상태:** **질문 답변만 수행 — 인용을 검증합니다.**

```text
네 개의 Outlook 스레드와 연결된 SharePoint 약정 및 예외 통합 문서를 기준으로 정확한 상위 5개 마감 전 노출 합계, 조정된 약정 비율 세 가지(ICR, Current Ratio, DSO) 및 ER-01 마감 타임스탬프 두 개를 독립적으로 계산해 나열하세요. 학습자가 실습 가이드의 `<details>` Ground Truth와 대조할 수 있도록 간결한 표로 반환하고 모든 결과를 인용하며, 캘린더 요약을 출처 인용으로 대체하지 마세요.
```

## 4. Stage 2 — Draft with Copilot using the executive briefing

- **위치:** Outlook
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **출처 / SharePoint:** `/Meridian_PreClose_Executive_Briefing.docx`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
/Meridian_PreClose_Executive_Briefing.docx를 사용하여 이 신용위원회 스레드에 전문적인 회신 초안을 작성하세요. 현재 사실만으로는 SGD 25.0M 전면 갱신이 뒷받침되지 않으며, SGD 7.0M을 보유하고 ER-01부터 ER-06이 미해결인 조건부 60일 SGD 18.0M 브리지만 위원회가 검토하도록 권고한다고 설명하세요. 약정 비율과 조정 차입 기반을 인용하세요. 승인 또는 전면 한도 확보를 약속하지 마세요.
```

## 5. Stage 2 — Draft follow-up

- **위치:** Outlook 초안 작성기
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **출처 / SharePoint:** 임원 브리핑 및 담보 통합 문서
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
초안을 간결하고 위원회에 적합하게 작성하세요. SGD 18.0M 브리지 한도와 SGD 17.8M 조정 적격 차입 기반 간의 SGD 0.2M 차이를 명시하는 문장을 하나 추가하세요. 2026년 12월 18일 위원회 전에 증빙 담당자가 ER 상태를 확인하도록 요청하는 문장으로 마무리하세요.
```

## 6. Stage 2 — Coaching by Copilot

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

## 7. Stage 2 — Coached rewrite follow-up

- **위치:** Outlook 초안 작성기
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
거친 초안을 차분하고 책임 있는 위원회 회신으로 재작성하세요. 정확한 시설 금액과 조건, 약정 한도, 미해결 증빙 및 권고, 조건부 승인과 한도 해제의 차이를 유지하세요.
```

## 8. Stage 3A — Schedule with Copilot

- **위치:** **New Outlook 또는 Outlook on the web**, 2026년 12월 18일 위원회 조율 스레드에서 시작
- **출처 / 스레드:** `18 Dec Credit Committee Alignment: Meridian SGD 25.0M Facility Renewal vs SGD 18.0M Bridge`
- **상태:** **초안으로 저장 — 미팅 초대를 발송하지 않습니다.**
- **UI 작업:** 먼저 **Schedule with Copilot**을 클릭해 미팅 창을 열고, 해당 미팅 창의 Copilot 의제 지원 필드에 의제 최적화 프롬프트를 붙여 넣습니다. 초안을 유지하려면 **Send 드롭다운 화살표 → Save as draft**를 사용하고 **Send**를 누르지 않습니다.

```text
이 신용위원회 스레드에서 신용위원장, 신용팀 리드, 재무 컨트롤러, 신용 애널리스트 및 관계 리드를 위한 30분 마감 전 조율 미팅 초안을 작성하세요. 약정 조정, 다섯 개 예외 그룹, ER-01부터 ER-06, ERP 및 담보 게이트, 보유된 SGD 7.0M과 조건부 SGD 18.0M 브리지를 다루는 의제를 구성하세요. 미팅을 승인하거나 위원회 승인 가능성을 약속하지 마세요.
```

## 9. Stage 3A — Schedule follow-up

- **위치:** New Outlook 또는 Outlook on the web의 미팅 초안
- **출처 / SharePoint:** `Evidence Request Tracker`
- **상태:** **초안으로 저장 — 발송하지 않습니다.**

```text
참석자, 마감일 및 담당자를 위해 위원회 스레드와 SharePoint Evidence Request Tracker만 사용하세요. ER-01 마감일 충돌과 ER-04 및 ER-05는 Unassigned로 표시하고 ER-06 공유 프로필 통제 게이트를 표시하세요. 위원회 기록과 시설 승인을 구분하세요.
```

## 10. Stage 3B — Calendar Event Form agenda draft

- **위치:** New Outlook 또는 Outlook on the web → **Calendar → New event**
- **출처 / Asset:** `/Meridian_PreClose_Executive_Briefing.docx`
- **상태:** **초안으로 저장 또는 폐기 — 절대 발송하지 않습니다.**
- **UI 작업:** 먼저 미팅 제목과 데모 참석자를 입력합니다. 이벤트 설명에서 Copilot(**Alt+I** 또는 Copilot 아이콘)을 열고 **Auto draft an agenda**를 선택한 다음 `/`로 `/Meridian_PreClose_Executive_Briefing.docx`를 선택하고 의제를 다듬습니다. **Adjust the tone or length**와 `< Previous` / `Next >`를 시연하고, 선택한 의제 버전을 이벤트 설명에 삽입하려면 **Keep it**을 선택하거나 폐기하려면 **Discard**를 선택합니다. 초안을 유지하려면 **Send 드롭다운 화살표 → Save as draft**를 사용하고 **Send**를 누르지 않습니다.

```text
/Meridian_PreClose_Executive_Briefing.docx를 사용하여 Meridian 신용, 재무 및 감사 팀을 위한 간결한 마감 전 미팅 의제를 작성하세요. 약정 조정, 상위 5개 예외 그룹, ER-01부터 ER-06, ERP 및 담보 게이트, 보유된 SGD 7.0M과 조건부 SGD 18.0M 브리지를 다루세요. 위원회에 적합한 문구를 사용하고 전면 SGD 25.0M 갱신 또는 보유 한도를 승인된 것으로 표현하지 마세요.
```

## 11. Stage 3C — Block personal Focus Time in Outlook Calendar Copilot Chat

- **위치:** Outlook Calendar의 Copilot Chat
- **Calendar scope:** 발표자 본인의 주 캘린더만
- **상태:** **personal 0-attendee block을 저장 — 초대는 발송되지 않습니다.**
- **Safety:** 45-minute 블록은 Meridian ER-01~06 검토용입니다. 원하면 수업 후 테스트 블록을 삭제합니다.

```text
Meridian ER-01부터 ER-06을 검토하기 위해 내 주 캘린더에 personal 45-minute Focus Time 이벤트를 차단하세요. 0-attendee, no-invite personal focus time만 생성하세요. 초대를 보내거나 누구도 이벤트에 추가하지 마세요.
```

## 12. Stage 3C — Chat-Assisted Scheduling slot check

- **위치:** Outlook Calendar의 Copilot Chat
- **Calendar scope:** Lee Gu 및 Lidia Holloway, 최대 2명의 참석자
- **상태:** **권장 슬롯만 미리보기 — 절대 발송하지 않습니다.**

```text
Lee Gu 및 Lidia Holloway와의 30-minute slot을 free/busy에서 확인하고 ER-01 마감일 충돌을 조정할 시간을 권장하세요. 참석자는 최대 2명만 사용하세요. 권장 슬롯을 미리보기로 확인하고 발송, 예약 또는 미팅 보류를 하지 마세요.
```

## 13. Stage 3D — Calendar Instructions natural-language rule

- **위치:** Outlook Calendar의 Copilot Chat
- **상태:** **Copilot confirmation card에서 멈추고 — 절대 Approve를 클릭하지 않습니다.**
- **Settings check:** **Settings → Copilot → Calendar instructions**를 읽기 전용으로 확인하고 수업 전에 테넌트 롤아웃 가용성을 확인합니다.

```text
내가 자유일 때 Patti Fernandez의 Credit Committee 초대를 자동 수락하세요.
```

confirmation card에서 멈추고 규칙을 승인하지 마세요. 나중에 삭제해도 이미 트리거된 작업은 되돌릴 수 없습니다.
## 14. Stage 4 — Teams Catch-Up in `Audit-and-Exceptions`

- **위치:** Microsoft Teams
- **출처 / 채널:** `Audit-and-Exceptions`
- **출처 / 스레드:** 4번째 게시물(최신), Lee Gu가 작성. 시작 문구는 `"Lidia Holloway and Grady Archie — please reconcile all five exception groups..."`, 2026년 12월 12일 11:00 SGT(Teams는 약 7일 이내 게시물을 로컬 시간대/요일로 표시). 답글: `Lidia Holloway`(11:45), `Adele Vance`(12:25), `Grady Archie`(13:05 SGT).
- **상태:** **Catch-Up 읽기만 수행 — Teams 게시물 없음.**

```text
Lee Gu가 시작한 다섯 개 예외 그룹에 관한 이 Audit-and-Exceptions 조정 대화 내용을 요약하세요. 다섯 개 예외 그룹, 정확한 합계 SGD 2,074,750, 담당자, 상태 및 마감일을 식별하세요. 모든 인용을 클릭하고 ER-04와 ER-05를 Unassigned로 표시하세요. 초안이나 구두 주장에서 종결을 추론하지 마세요.
```

## 15. Stage 4 — Audit citation check

- **위치:** Microsoft Teams
- **출처 / 채널:** `Audit-and-Exceptions`
- **출처 / SharePoint:** `Exception Exposure Schedule` 및 `Evidence Request Tracker`
- **상태:** **인용 감사만 수행 — Teams 게시물 없음.**

```text
PCJ-2612-01부터 PCJ-2612-05C의 확인된 분개 사실과 미해결 증빙을 구분하세요. 공급업체 매핑을 유지하세요. PCJ-2612-02는 V0006, PCJ-2612-03A/B는 V0007, PCJ-2612-04는 V0005, PCJ-2612-05A-C는 V0001입니다. 모든 금액 뒤의 정확한 게시물/답글 또는 SharePoint 행을 인용하세요. V0006 OldTech(SGD 450,000, ER-02 Partial)는 재활성화 신청과 구두 보증만 있고 완전한 GRN/조달 체인이 없으므로 구두 보증을 근거로 노출액을 줄이지 마세요. V0007 Harbour Legal(SGD 200,000, ER-05 Open/Unassigned, 마감일 TBD)은 공식 인보이스 식별자 두 개, 서비스 기간 대응, 위임 범위 및 승인 기록이 필요하므로 종결하지 마세요. V0001 Pacific Freight(SGD 74,850)는 PO/검수 증빙과 이중 서명 한도 회피 테스트가 필요하며 데이터만으로 동기를 추론하지 마세요. ER-03 Open과 FIN_POST_SG02 ER-06 Partial을 유지하세요.
```

## 16. Stage 4 — Teams Catch-Up in `Collateral-and-IT-Controls`

- **위치:** Microsoft Teams
- **출처 / 채널:** `Collateral-and-IT-Controls`
- **출처 / 스레드:** 4번째 게시물(최신), Diego Siciliani가 작성. `FIN_POST_SG02` ERP 접근 타임라인의 시작 문구는 `"Joni Sherman and Patti Fernandez — we need to close the FIN_POST_SG02 chronology..."`, 2026년 12월 13일 09:30 SGT. 담보 계산은 3번째 게시물의 Alex Wilber에 있습니다. 답글: `Joni Sherman`(10:15), `Patti Fernandez`(10:55 SGT).
- **상태:** **Catch-Up 읽기만 수행 — Teams 게시물 없음.**

```text
Diego Siciliani가 시작한 이 Collateral-and-IT-Controls FIN_POST_SG02 ERP 접근 타임라인 대화 내용을 요약하세요. FIN_POST_SG02를 4 Dec, 7 Dec 및 11 Dec에 걸쳐 추적하고 PCJ-2612-03A/B, PCJ-2612-04 및 PCJ-2612-01과 연결하며 통제 게이트를 재무 노출과 별도로 유지하세요. 11 Dec 23:48 취소와 ER-06 Partial 상태를 인용하세요. 이름 있는 운영자와 개선 경계가 확인되지 않았다면 접근 로그를 완료된 것으로 처리하지 마세요.
```

## 17. Stage 4 — Verified facts versus unverified speech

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

## 18. Stage 5 — Rewrite messy escalation notes

- **위치:** Teams `General` 채널 compose box
- **출처 / 채널:** `General`
- **상태:** **재작성만 수행 — 게시하거나 발송하지 않습니다.**

[실습 가이드](./lab.md)의 원본 메모를 붙여 넣은 다음 실행합니다.

```text
이 내용을 Teams compose box 내에서만 재작성하세요. 모든 정확한 금액, 2026년 12월 18일 위원회 일정 및 ER-01부터 ER-06 상태를 유지하세요. ✓ 확인됨, ≈ 추론됨, ? 가정됨, ⇄ 상충됨 및 … 미해결을 사용하세요. ER-04와 ER-05를 Unassigned로 이름 표시하세요. 미해결 항목마다 담당자와 다음 조치로 마무리하세요. 승인 언어를 추가하거나 브리지가 준비되었다고 말하지 마세요.
```

## 19. Stage 5 — Concise professional adjustment

- **위치:** Teams `General` 채널 compose box
- **출처 / 채널:** `General`
- **상태:** **조정만 수행 — 게시하거나 발송하지 않습니다.**

```text
재작성안을 Concise로 조정한 다음 Professional로 조정하세요. 신용, 재무 및 감사 대상자를 위한 개괄 위원회 요약을 작성하세요. 정확한 ER 담당자, 마감일 및 상태 레이블을 유지하고 SGD 25.0M 갱신과 조건부 SGD 18.0M 60일 브리지 및 보유 SGD 7.0M tranche를 구분하세요.
```

## 20. Optional A (Phase 1 — Before Meeting) — Pre-Meeting Context & Briefing

- **위치:** `Prepare for this meeting`(Outlook/Teams Calendar event form의 Copilot Chat) 또는 M365 Copilot Chat
- **출처 / 미팅:** 전용 Meridian 미팅, 사전검토 DOCX 파일 2개 및 meeting chat
- **상태:** **Briefing만 수행 — 미팅, 초대 또는 승인 조치 없음.**
- **참고:** meeting-chat Copilot은 meeting chat text만 읽습니다. meeting chat에서 DOCX를 공유하거나 첨부해도 Meeting Copilot 또는 Recap Copilot이 DOCX 내용을 읽을 수 없습니다. 두 Meridian DOCX 파일은 `Prepare for this meeting` 또는 M365 Copilot Chat의 source로 유지합니다.
- **언어:** 한국어 Route 1을 진행할 때는 Facilitator/Live Transcription에서 **한국어 (실제 발화 언어)**를 선택하고, English script 또는 번들 English track을 사용할 때는 **English**를 선택합니다. 선택한 언어와 실제 발화 언어가 일치하지 않으면 AI notes가 생성되지 않습니다.

```text
Prepare a concise 1-minute Meridian pre-close credit briefing for the 18 Dec 2026 committee. Use the Meridian Pre-Close Executive Briefing and Meridian IT/Collateral Notes. State the flash YTD numbers (SGD 144.6M revenue +19.4%; SGD 5.1M PBT -27.8%; SGD 28.9M inventory +41.2%; SGD 13.5M trade receivables +64.3%), adjusted covenants (ICR 3.2x to 2.4x vs 2.75x; current ratio 1.31x to 1.19x vs 1.25x; DSO 58 to 63 days vs 60), and facility boundary (SGD 17.8M base; conditional 60-day SGD 18.0M bridge; SGD 7.0M held; SGD 25.0M renewal not cleared). Ask three pointed questions and list open ER-01–ER-06 gates with owner, status, due date and next evidence. Separate confirmed data from unverified speech.
```

## 21. Optional A (Phase 1 — Before Meeting) — Draft 6-Minute Timed Agenda for Facilitator

- **위치:** New Outlook 또는 Outlook on the web의 Copilot meeting description
- **출처 / 미팅:** `/Meridian_PreClose_Executive_Briefing.docx` 및 `/Meridian_IT_Access_and_Collateral_Review_Notes.docx`
- **상태:** **초안 의제만 작성 — 참석자 및 초대 변경은 수동으로 유지.**

```text
Auto draft a 6-minute timed agenda for Meridian 18 Dec Pre-Close Credit Alignment. Use exactly 1.5 minutes for each of: (1) covenant impact and the ER-01 deadline conflict, (2) Top 5 exceptions and ER-02/ER-03/ER-05 evidence gaps, (3) ER-04 collateral haircuts and ER-06 FIN_POST_SG02 control gate, and (4) conditional 60-day SGD 18.0M bridge versus held SGD 7.0M boundary and next actions. Cite the referenced executive briefing and IT/collateral notes. Preserve all conflicting dates and mark Unassigned/TBD items as unresolved. Do not approve or release a facility.
```

## 22. Optional A (Phase 2 — During Meeting) — @Facilitator Agenda, Timer & Live Meeting Q&A

- **위치:** `@Facilitator`가 있는 shared meeting chat, Recording/Live Transcription 활성화
- **출처 / 미팅:** agenda, live transcript, shared files 및 live Loop Notes
- **상태:** `[GA]` **shared answer — private advisory 또는 승인 조치 없음.**

**Agenda seed (solo/organizer-only route):**

```text
@Facilitator, here's the agenda: 1) Covenant impact & ER-01 (1.5 min); 2) Top 5 exceptions & ER-02/03/05 (1.5 min); 3) ER-04 collateral haircuts & ER-06 FIN_POST_SG02 control gate (1.5 min); 4) Conditional SGD 18.0M bridge vs held SGD 7.0M boundary & next actions (1.5 min).
```

Teams 채팅 mention menu에서 `@Facilitator`를 선택한 뒤 agenda seed를 붙여 넣으세요. live agent mention 없이 plain-text copy를 보내지 마세요.

**Timer and live Q&A:**

```text
@Facilitator, add a timer for 2 minutes.
```

```text
@Facilitator, in the shared meeting chat, synthesize the live discussion and shared Meridian files: list decisions, open evidence gates, exact owners and due dates, and separately mark unverified speech. Include ER-01's 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict, ER-04/ER-05 Unassigned and ER-06 FIN_POST_SG02. Cite meeting evidence and any files shared in this meeting; do not fabricate citations from unshared SharePoint lists—verify manually against the SharePoint Evidence Request Tracker. Keep the full SGD 25.0M renewal separate from the conditional SGD 18.0M 60-day bridge.
```

## 23. Optional A (Phase 2 — During Meeting) — @Facilitator Web-Grounded Benchmark Q&A

- **위치:** shared `@Facilitator` meeting chat
- **출처 / 미팅:** web benchmark content와 명확히 분리된 Meridian meeting facts
- **상태:** `[GA]` **benchmark context만 제공 — 신용 자문 또는 승인 액션이 아닙니다.**
- **사용:** `@Facilitator`를 입력하고 Teams mention menu에서 agent를 선택한 뒤 prompt body를 붙여 넣으세요. plain text는 live mention이 아닙니다.

```text
@Facilitator, search trusted, public web sources for a high-level credit-committee condition-precedent benchmark: covenant reporting, independent inventory evidence, control remediation and formal collateral/legal documentation. Separate each external benchmark from Meridian's exact facts. Do not apply an external recommendation to Meridian as an approval. Cite the benchmark source, and retain Meridian's source/owner/due-date ground truth: ER-01–ER-06, ER-01's conflicting 17/18 Dec dates, ER-04/ER-05 Unassigned, and FIN_POST_SG02. Finish with a “Held until” checklist for the SGD 7.0M tranche and an explicit no-approval statement.
```

## 24. Optional A (Phase 2 — During Meeting) — @Facilitator Planner Task Sync [Public Preview] & In-Meeting Word / PowerPoint Draft

### 24a — Planner task capture `[Public Preview]`

- **위치:** shared meeting chat 및 Facilitator Notes
- **출처 / 미팅:** live decisions, owners 및 due dates
- **상태:** `[Public Preview]` **task 생성/배정/조회만 수행; Notes의 Accept to sync를 표시합니다.**
- **사용:** Teams에서 live `@Facilitator` mention을 선택한 다음 아래 prompt body 중 하나를 붙여 넣으세요.

```text
@Facilitator, from the live Meridian discussion create an owner-mapped follow-up task matrix in the meeting's Planner plan. Include ER-01 (owner Lidia Holloway; Lee Gu arbitrates the conflicting 17 Dec 2026, 17:00 SGT and 18 Dec 2026, 12:00 SGT deadlines), ER-02 (Isaiah Langer, 17 Dec 2026, 15:00 SGT), ER-03 (Lidia Holloway, 17 Dec 2026, 17:00 SGT), ER-04 (Unassigned, 18 Dec 2026, 09:00 SGT), ER-05 (Unassigned, due TBD) and ER-06 (Diego Siciliani, 17 Dec 2026, 12:00 SGT). For each, include status, exact evidence needed, due date and next action. Do not mark any task complete until SharePoint Evidence Request Tracker status is manually verified.
```

### 24b-1 — In-meeting Word `[GA]` draft

- **위치:** `@Facilitator` shared meeting chat
- **출처 / 미팅:** transcript, live Loop Notes 및 공유된 사전검토 파일
- **상태:** **문서 초안만 작성; 생성에 수 분이 걸릴 수 있습니다.**
- **참고:** `@Facilitator`를 통한 Loop file generation은 2026년 7월 31일에 종료되었으며 live Loop Notes는 `[GA]`로 유지됩니다.

```text
@Facilitator, create a formal Word document named Meridian 18 Dec Pre-Close Credit Committee Minutes. Use the transcript and live notes, include covenant impact, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, the SGD 17.8M adjusted base, conditional 60-day SGD 18.0M bridge, SGD 0.2M gap and held SGD 7.0M. If asked, clarify “Use the transcript for discussion and the SharePoint Evidence Request Tracker for ground-truth status; do not approve or release any tranche.” No live `@Facilitator` Loop .loop file is requested.
```

### 24b-2 — Optional in-meeting PowerPoint `[Public Preview]` draft

- **위치:** `@Facilitator` shared meeting chat
- **상태:** `[Public Preview]` **테넌트 toggle이 활성화된 경우에만 사용하며 deck은 초안입니다.**

```text
@Facilitator, create a five-slide executive deck titled Meridian 18 Dec Bridge Boundary. Use Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 owner/status/due-date matrix, FIN_POST_SG02 and the conditional/held capacity boundary. Mark the deck as a draft and require manual SharePoint Evidence Request Tracker verification before sharing.
```

## 25. Optional A (Phase 2 — During Meeting) — Private Meeting Copilot Gap Check & Boundary Verification

- **위치:** Private Meeting Copilot pane(Teams web/Edge에서는 inline; Teams desktop app에서는 desktop pop-out 사용 가능)
- **출처 / 미팅:** live meeting transcript 및 meeting chat(전사 후 최대 24h pre-meeting chat 포함)
- **상태:** `[GA]` **private analysis만 수행 — shared post 또는 승인 없음.**

```text
As a private gap check for me, build this output from the live meeting transcript and meeting chat only. Do not reconcile against the Meridian executive briefing or IT/collateral notes inside Meeting Copilot, and do not assume direct access to shared DOCX or SharePoint files. Show only: (1) confirmed versus unverified facts, (2) ER-01–ER-06 owner/status/deadline exceptions, (3) the exact Top 5 total and PCJ IDs, (4) ICR/current ratio/DSO breaches, and (5) the SGD 17.8M base, SGD 0.2M gap, conditional SGD 18.0M 60-day bridge and SGD 7.0M held. Explicitly verify that the SGD 25.0M full renewal is neither cleared nor approved and that the bridge is not ready. Cite only transcript and meeting-chat evidence, and keep the ER-01 17 Dec 2026, 17:00 SGT versus 18 Dec 2026, 12:00 SGT conflict visible. The presenter must manually compare this output against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`; do not present those pre-reads or tracker items as if Meeting Copilot retrieved them.
```

## 26. Optional A (Phase 3 — After Meeting) — Custom Summary Template Prompt (Recap → Custom summary)

- **위치:** Recap → Custom summary → Create template
- **출처 / 미팅:** transcript, attendees, recording 및 최대 24시간 pre-meeting chat
- **상태:** `[GA]` **saved summary template만 생성 — 적용 전 Preview.**

```text
Create and preview the “FSI Credit Committee Minutes” template with these sections: Decision Boundary; Covenant Impact; Top 5 Exceptions; ER-01–ER-06 Owner Matrix; Held Tranche Conditions; Open Questions; and Next Actions. Include exact owner, status, due date, source and committee impact for each ER row. Preserve the ER-01 conflicting deadlines, mark ER-04/ER-05 Unassigned and preserve FIN_POST_SG02 attribution/remediation status. State the base, gap, conditional bridge and held SGD 7.0M separately, and never convert the conditional bridge or unresolved gates into approval. Save and Apply to the meeting series only after Preview.
```

## 27. Optional A (Phase 3 — After Meeting) — Recap Copilot Evidence-Led Committee Matrix

- **위치:** Recap Copilot 또는 Meeting Chat Copilot; 이후 Outlook Calendar의 같은 과거 이벤트
- **출처 / 미팅:** recorded meeting transcript 및 meeting chat(최대 24시간 pre-meeting chat 포함)
- **상태:** `[GA]` **matrix 검토만 수행 — SharePoint Evidence Request Tracker 수동 대조 필수.**
- **사전 점검:** Live Transcription을 사용하는 별도의 비공개 예약 Teams 데모 미팅을 사용하고 주최자와 모든 참석자를 권한이 부여된 비공유 데모 신원으로만 사전 점검합니다. 공유 데모 계정이 포함된 미팅은 사용하지 않습니다. Teams AI 요약/Recap 임계값을 충족하려면 미팅을 최소 5분 이상 진행합니다. 수업 전에 Recording(녹화)을 활성화하고 공유 파일을 Presenter가 액세스할 수 있는지 확인합니다.
- **Outlook 확인:** New Outlook 또는 Outlook on the web에서 같은 과거 이벤트를 열고 Meeting Recap에서 요약, 트랜스크립트, 녹화 및 공유 파일 링크를 확인합니다. 공식 제외 대상은 Teams가 아닌 미팅, 임시 통화, Teams 채널 미팅 및 M365 그룹 캘린더입니다.

```text
Create an evidence-led 18 Dec Meridian Credit Committee Matrix strictly from the recorded meeting transcript and meeting chat. Include columns: Decision; Confirmed/Unconfirmed; Owner; Due Date; Source Citation; Committee Impact; and Hold/Escalate/Release. Include flash YTD, all three covenant results, exact Top 5/PCJ exposure, ER-01–ER-06 statuses and owners, ER-01's conflicting deadlines, ER-06 FIN_POST_SG02, the SGD 17.8M base, SGD 0.2M gap, conditional 60-day SGD 18.0M bridge and held SGD 7.0M only when those facts are supported by the meeting transcript or meeting chat; do not assume access to shared DOCX or SharePoint files and do not fabricate citations from unshared SharePoint lists. Separate an external benchmark from Meridian evidence. Do not present the bridge as approved or ready, the full SGD 25.0M renewal as cleared, or held-tranche release as a decision. The presenter must manually cross-check every owner/status/date row and the facility boundary against the two Meridian DOCX pre-reads and the SharePoint `Evidence Request Tracker`.
```

## 28. Optional A (Phase 3 — After Meeting) — @Facilitator Post-Meeting Formal Word Minutes [GA] & Executive Deck [Public Preview]

- **위치:** post-meeting의 meeting chat through `@Facilitator`
- **출처 / 미팅:** recap, transcript, live notes 및 공유된 사전검토 파일
- **상태:** **OneDrive의 초안 출력 — 공유 전 검토 및 교차 확인 필요.**
- **사용:** Teams에서 live `@Facilitator` mention을 선택한 다음 아래 프롬프트 중 하나를 붙여 넣으세요.

**Word Meeting Minutes `[GA]`:**

```text
@Facilitator, create formal Word Meeting Minutes for the 18 Dec 2026 Meridian Pre-Close Credit Committee. Include attendance and discussion summary, Decision Boundary, exact covenant impacts, Top 5/PCJ exposure, ER-01–ER-06 owner/status/due-date matrix and unresolved evidence items. Encode ER-01 as Open, owner Lidia Holloway, Lee Gu as arbitrator, email 17 Dec 2026, 17:00 SGT versus tracker 18 Dec 2026, 12:00 SGT; ER-02 as Partial, Isaiah Langer, 17 Dec 2026, 15:00 SGT; ER-03 as Open, Lidia Holloway, 17 Dec 2026, 17:00 SGT; ER-04 as Blocked, Unassigned, 18 Dec 2026, 09:00 SGT; ER-05 as Open, Unassigned, due TBD; ER-06 as Partial, Diego Siciliani, 17 Dec 2026, 12:00 SGT. Include conditional 60-day SGD 18.0M bridge, SGD 17.8M base, SGD 0.2M gap and held SGD 7.0M. Use the SharePoint Evidence Request Tracker only for manual ground-truth cross-check; do not state that the bridge or full SGD 25.0M renewal is approved.
```

**Executive deck `[Public Preview]`:**

```text
@Facilitator, create an executive PowerPoint deck that presents only the Decision Boundary, covenant impacts, exact Top 5 exposure, ER-01–ER-06 action matrix, FIN_POST_SG02 control gate and held/conditional capacity boundary. Use one slide for open evidence, one slide for bridge/held-tranche conditions and one final slide stating that the full SGD 25.0M renewal is not cleared or approved. Mark the deck as a draft and require manual source verification before sharing.
```

## 29. Optional C — Prepare for your meeting Copilot Chat fallback

- **Where:** 이미 예약된 미팅 이벤트에서 New Outlook 또는 Outlook on the web의 Copilot Chat을 직접 엽니다.
- **Prerequisites:** Presenter가 액세스할 수 있는 사전 점검된 예정 1:1 또는 콘텐츠가 풍부한 데모 미팅을 사용합니다. 주최자와 참석자를 권한이 부여된 비공유 데모 신원으로만 사전 점검하고, 공유 데모 계정이 포함된 미팅은 재사용하지 않습니다. 공유 데모 계정에는 초대를 보내지 않으며 미발송 초안은 Insights를 트리거하지 않습니다. 수업 전에 Microsoft 365 admin center → Search & Intelligence → Configurations → Manage Meeting Insights settings를 확인합니다.
- **State:** **Fallback only — 사전 준비형 Insights를 사용할 수 없거나 인덱싱되지 않은 경우에만 사용합니다. 이것은 Calendar Insights 카드가 작동한다는 증거가 아닙니다.**

```text
이 예약된 미팅을 미팅 상세 정보와 이용 가능한 관련 이메일, 문서 및 미팅 컨텍스트를 사용하여 준비하세요. 개요, 열린 작업과 조치, 관련 주제 및 이용 가능한 recap 컨텍스트를 제공하세요. 출처를 인용하고 누락되거나 인덱싱되지 않은 정보를 명확히 표시하세요. 초대를 보내거나 미팅을 변경하지 마세요.
```

Copilot은 제안을 제공하며 팀이 검증합니다. 교육용 연습이며 신용, 감사 또는 법률 자문이 아닙니다.
