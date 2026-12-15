**언어:** [English (Primary)](../../prompt-pack.md) · [简体中文](../zh-CN/prompt-pack.md) · [繁體中文](../zh-TW/prompt-pack.md) · [日本語](../ja/prompt-pack.md) · **한국어**

# Excel Copilot 재무·감사 단계별 프롬프트 팩

영어 원본 [`../../prompt-pack.md`](../../prompt-pack.md)이 주요 기준 버전(primary version)입니다.

[README](./README.md), [실습](./lab.md), [강사 가이드](./instructor-guide.md)와 함께 사용하세요.

## 1. 1단계 — 통합 문서 이해(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
신입 감사 팀원을 위해 General_Ledger 테이블을 5개 항목으로 요약해 주세요. 날짜 범위, 전체 행 수, Source 및 Entity별 분석, 음수 금액이나 텍스트 형식 타임스탬프와 같은 데이터 특이 사항을 포함해 주세요.
```

## 2. 1단계 — 통합 문서 이해(후속 질문)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
이 테이블에서 비정상적인 수동 분개를 식별하는 데 도움이 되는 열과 이 통합 문서에서 참조 데이터를 담고 있는 다른 워크시트는 무엇인가요? Trainer_Answer_Key은 열거나 읽지 마세요.
```

## 3. 2단계 — 기본 편집: 강조, 필터 및 정렬(프롬프트)

- **위치:** `General_Ledger` — `Local Amount`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Local Amount에서 10,000보다 크거나 -10,000보다 작은 셀을 연한 빨간색 채우기와 진한 빨간색 글꼴로 강조해 주세요.
```

## 4. 2단계 — 기본 편집: 강조, 필터 및 정렬(후속 질문)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
테이블에 Source = Manual인 행만 표시하도록 필터를 적용하고 Local Amount 기준으로 내림차순 정렬해 주세요. 그런 다음 양수 Manual 항목 상위 3개와 금액이 가장 낮은 Manual 항목을 나열해 주세요.
```

- **상태:** 3단계 전에 필터를 지우고 `Journal ID` 정렬을 A→Z로 복원하세요.

## 5. 3단계 — 수식 플래그 및 수식 설명(프롬프트)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Prepared By가 Approved By와 같으면 Yes를 표시하는 Self_Approved 열과 Posting Time이 20:00 이후이면 Yes를 표시하는 Late_Posting 열을 추가해 주세요.
```

## 6. 3단계 — 수식 플래그 및 수식 설명(후속 질문 1)

- **위치:** `General_Ledger`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Self_Approved가 Yes이고 Late_Posting이 Yes인 Manual 분개는 몇 개인가요? Journal ID, Description, Local Amount와 함께 나열해 주세요.
```

## 7. 3단계 — 수식 플래그 및 수식 설명(후속 질문 2)

- **위치:** `General_Ledger` 및 `Chart_of_Accounts`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
GeneralLedgerTable의 활성 필터를 모두 지우고, 테이블 끝에 수식 열 2개를 다음 순서대로 추가해 주세요. (1) Account_Category 열을 추가하고, XLOOKUP을 사용해 각 행의 Account를 Chart_of_Accounts의 AccountsTable[Account]와 일치시켜 AccountsTable[Category]를 반환하세요(일치 항목이 없으면 "Unknown"). (2) Review_Tier 열을 추가하고, IFS, AND, OR, ABS, WEEKDAY를 사용해 각 행을 분류하세요. Self_Approved = Yes이거나, (Source = Manual이고 Account_Category = Revenue)이거나, (Source = Manual이고 Late_Posting = Yes이며 ABS(Local Amount) >= 50,000)이면 "High"; 나머지 행 중 Source = Manual AND (ABS(Local Amount) >= 50,000 OR (ABS(Local Amount) >= 10,000 AND (Late_Posting = Yes OR WEEKDAY(Posting Date, 2) >= 6))) 조건을 충족하면 "Medium"; 그 외에는 "Low"로 지정하세요. PivotTable은 만들지 말고 채팅에 각 Review_Tier의 전체 테이블 행 수를 보고해 주세요.
```

## 8. 3단계 — 수식 플래그 및 수식 설명(후속 질문 3)

- **위치:** `General_Ledger` — `Late_Posting`, `Account_Category`, `Review_Tier`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Late_Posting, Account_Category, Review_Tier의 수식을 단계별로 설명해 주세요. XLOOKUP, IFS의 첫 번째 일치 순서, 중첩된 AND/OR 그룹화, ABS, WEEKDAY 및 Posting Time 비교가 함께 작동하는 방식도 포함해 주세요. 그런 다음 Posting Time이 20:00과 같은 텍스트인 경우(예: JRN-001658) 어떤 결과가 반환되는지 추적하고 검증하세요. JRN-003600, JRN-002551, JRN-000266, JRN-003060의 정확한 출력도 추적해 주세요.
```

- **상태:** 3단계 후 필터를 지우세요.

## 9. 4단계 — 패턴 시각화: 피벗 테이블 및 차트(프롬프트)

- **위치:** `General_Ledger`; 새 워크시트에 피벗 테이블 생성
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
GeneralLedgerTable에서 새 워크시트에 피벗 테이블을 만들고, 행에는 Posting Date를 Month별로 그룹화하고 열에는 Source를 배치하며, 값에는 Count of Journal ID와 Sum of Local Amount를 모두 표시해 주세요.
```

## 10. 4단계 — 패턴 시각화: 피벗 테이블 및 차트(후속 질문)

- **위치:** 새 피벗 테이블 워크시트
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
월별 Manual 분개 건수를 보여 주는 차트를 만들고 피벗 테이블에서 가장 두드러지는 달이 어느 달인지 설명해 주세요.
```

## 11. 5단계 — 예외 항목 및 공급업체 확인(프롬프트)

- **위치:** `General_Ledger`; `Unusual_Journal_Review` 생성
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)
- **상태:** 5단계 전에 `General_Ledger`로 돌아가세요.

```text
GeneralLedgerTable에서 다음 비정상 패턴 중 하나 이상에 해당하는 분개 항목을 찾아 주세요: 같은 Posting Date에 동일한 Vendor ID로 동일한 Local Amount가 전기된 항목, Local Amount가 SGD 24,000 이상 SGD 25,000 미만인 항목, 또는 12월의 SGD 1,000 정수배(음수 포함) Manual 항목. Unusual_Journal_Review라는 새 워크시트를 만들고(General_Ledger는 수정하지 마세요), 일치하는 Journal ID당 한 행씩 Journal ID, Posting Date, Vendor ID, Source, Local Amount, Description과 비정상인 이유를 정리해 주세요.
```

## 12. 5단계 — 예외 항목 및 공급업체 확인(후속 질문)

- **위치:** `Unusual_Journal_Review`(`General_Ledger` 및 `Vendors` 참조; `General_Ledger` 수정 금지)
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Unusual_Journal_Review 워크시트를 업데이트해 주세요(General_Ledger는 수정하지 마세요): Vendors 워크시트의 VendorsTable과 GeneralLedgerTable을 대조해 Status = Dormant이거나 Related Party = Yes인 공급업체와 연결된 나머지 분개 항목 중 아직 목록에 없는 항목을 Unusual_Journal_Review에 추가해 주세요(Journal ID 중복 금지). 그런 다음 Unusual_Journal_Review에 라이브 수식 열을 추가해 주세요: Vendor ID로 VendorsTable을 조회하는 XLOOKUP으로 Vendor_Status와 Related_Party를 만들고(Vendor ID가 비어 있거나 일치하지 않으면 "" 반환), IF와 OR를 사용해 Vendor_Status = "Dormant" 또는 Related_Party = "Yes"이면 "Yes", 그렇지 않으면 "No"를 반환하는 Vendor_Flag 열을 추가해 주세요. 마지막으로 플래그가 지정된 Vendor ID별 총 행 수를 채팅으로 보고해 주세요.
```

## 13. 6단계 — 상위 5개 우선순위 지정 및 검토(프롬프트)

- **위치:** `Unusual_Journal_Review`, `General_Ledger` 및 `Audit_Findings`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
Journal ID, 금액, 비정상인 이유와 요청해야 할 증빙을 포함해 우선순위별 상위 5개 예외 항목을 요약해 주세요. 중복 또는 분할 지급처럼 관련 항목을 묶어 집계하는 등 4~5단계에서 검증된 예외 항목 증빙을 기준으로 순위를 매기고, Review_Tier만으로 순위를 매기지 마세요.
```

- **상태:** `Trainer_Answer_Key`를 열기 전에 상위 5개를 수동으로 `Audit_Findings`에 복사하세요.

## 14. 선택 확장 A — Expenses 중복(프롬프트)

- **위치:** `Expenses` — `ExpensesTable`
- **파일:** [`04_Audit_Analytics.xlsx`](../../data-files/04_Audit_Analytics.xlsx)

```text
ExpensesTable에서 중복 경비 청구와 Approver가 Employee ID와 같은 청구(자가 승인 플래그)를 찾아 주세요.
```

## 15. 선택 확장 B — 법인세 검토: Tax_Adjustments(프롬프트)

- **위치:** `Tax_Adjustments`
- **파일:** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)
- **상태:** `05_Corporate_Tax_Computation.xlsx`는 선택 B에서만 여세요.

```text
감사 시니어 역할을 수행해 주세요. Tax_Adjustments 워크시트에서 Evidence Status가 Provided가 아닌 항목을 찾아, 아직 필요한 증빙과 해당 행을 나열해 주세요. 이는 세무 자문이 아니라 교육용 가정이라고 명시해 주세요.
```

## 16. 선택 확장 B — 법인세 검토: Review_Summary(프롬프트)

- **위치:** `Review_Summary`
- **파일:** [`05_Corporate_Tax_Computation.xlsx`](../../data-files/05_Corporate_Tax_Computation.xlsx)

```text
감사 시니어 역할을 수행해 주세요. Review_Summary에서 각 영역의 결론과 후속 조치를 작성하고 아직 필요한 증빙을 명시해 주세요. 세무 의견을 제시하지 마세요. 이는 교육용 가정입니다.
```

- **상태:** `Tax_Computation`은 Copilot 프롬프트 없이 수동으로 추적합니다.

Copilot은 제안을 제공하고 팀이 검증합니다. 이는 감사 또는 세무 자문이 아닌 교육용 실습입니다.
