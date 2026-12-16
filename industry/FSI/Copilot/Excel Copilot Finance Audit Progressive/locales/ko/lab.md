**언어:** [English (Primary)](../../lab.md) · [简体中文](../zh-CN/lab.md) · [繁體中文](../zh-TW/lab.md) · [日本語](../ja/lab.md) · **한국어**

[개요](./README.md) · **실습 가이드** · [프롬프트 팩](./prompt-pack.md) · [강사 가이드](./instructor-guide.md)

# 단계별 Excel Copilot 재무·감사 실습

| 실습 정보 | 값 |
| --- | --- |
| 소요 시간 | 핵심 경로 **60분** |
| 주 통합 문서 | [04_Audit_Analytics.xlsx 다운로드](../../data-files/04_Audit_Analytics.xlsx) — 1~6단계에서 이 **통합 문서 하나만** 사용 |
| 대상 | 실무형 재무·감사 데모를 진행하는 MTT |
| 교육 라이선스 | 가상 데모 데이터로, 교육용으로만 사용 |

> [!WARNING]
> 이 실습의 모든 조직, 인물, 거래 및 결론은 가상입니다. 실제 감사, 세무 또는 재무 의사 결정을 내리는 데 사용하지 말고 추론 과정을 시연하는 데 사용하세요.

## 준비

1. [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx)를 다운로드하여 **OneDrive**에 업로드하고, **편집 허용(Allow editing)**과 **AutoSave**를 켠 뒤 웹용 Excel에서 엽니다.
2. **6단계까지 `Trainer_Answer_Key`를 닫아 둡니다.** 핵심 경로는 모두 이 통합 문서 안에서 진행됩니다.
3. **7개 요소 프롬프트 공식**을 사용합니다. `[역할]로 행동하세요. /[file]을 사용해 [작업]을 수행하세요. [중요한 사항]에 집중하세요. [형식]으로 제공하세요. [길이/어조/대상]을 유지하세요. 각 항목이 어디에서 도출되었는지 보여 주세요.`
4. **세 가지 습관**을 계속 적용합니다. **워크시트 확인 · 모든 주장을 출처와 연결 · 발표 전에 검증**.

> [!NOTE]
> [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx)는 **선택 확장 B가 될 때까지 필요하지 않습니다.** 핵심 경로 중에는 열지 마세요.

## 1단계 — 통합 문서 이해

**데모/워밍업 · `General_Ledger`**

```text
신입 감사 팀원을 위해 General_Ledger 테이블을 5개 항목으로 요약해 주세요. 날짜 범위, 전체 행 수, Source 및 Entity별 분석, 음수 금액이나 텍스트 형식 타임스탬프와 같은 데이터 특이 사항을 포함해 주세요.
```

**후속 질문**

```text
이 테이블에서 비정상적인 수동 분개를 식별하는 데 도움이 되는 열과 이 통합 문서에서 참조 데이터를 담고 있는 다른 워크시트는 무엇인가요? Trainer_Answer_Key은 열거나 읽지 마세요.
```

<details>
<summary><strong>정답 예시 확인 — 1단계 기준 데이터(기본 프롬프트 및 후속 질문)</strong></summary>

**기본 프롬프트**

- **날짜 범위 및 행 수:** **2026-01-01**부터 **2026-12-31**까지의 시간순 행 **3,600**개.
- **Source:** `POS` **1,510**; `E-commerce` **1,000**; `ERP` **770**; `Manual` **320**.
- **Entity:** `SG` **1,607** (`SGD`); `MY` **1,133** (`MYR`); `TH` **860** (`THB`).
- **금액 및 타임스탬프:** `Local Amount`는 이미 `SGD`로 변환되어 있으며, 양수 **2,256**행과 음수 **1,344**행이 있고 범위는 **-1,250,000–450,000**입니다. `Posting Time`은 텍스트로 저장되며 범위는 **08:00–23:48**입니다.
- **데이터 특이 사항:** **2,345**행의 `Vendor ID`가 비어 있고, **427**행의 `Document Date`가 `Posting Date`보다 이전이며, **1**행은 `Reversal = Yes`(`JRN-003600`)입니다.

**후속 질문**

- **비정상 Manual 분개 식별에 도움이 되는 열:** `Source` (`Manual` 필터), `Local Amount` (대규모, 음수, 정수배 또는 임계값 직하 값), `Prepared By`와 `Approved By` (자가 승인), `Posting Time` (야간 전기), `Posting Date`와 `Document Date` (연말 집중 또는 소급 전기), `Vendor ID` (`Vendors`와 교차 확인), `Currency`와 `FX Rate` (환율 이상치), `Reversal` (대변 취소), `Description` (거래 맥락).
- **참조 워크시트(`Trainer_Answer_Key` 제외):** `Chart_of_Accounts` (**15**), `Vendors` (**25**), `Employees` (**16**), `Expenses` (**450**), `Budget_vs_Actual` (**12개월**); `Audit_Findings`는 참가자 출력용 빈 워크시트이며 참조 데이터 워크시트가 아닙니다.

</details>

## 2단계 — 기본 편집: 강조, 필터 및 정렬

**데모/워밍업 · `General_Ledger`**

```text
Local Amount에서 10,000보다 크거나 -10,000보다 작은 셀을 연한 빨간색 채우기와 진한 빨간색 글꼴로 강조해 주세요.
```

**후속 질문**

```text
테이블에 Source = Manual인 행만 표시하도록 필터를 적용하고 Local Amount 기준으로 내림차순 정렬해 주세요. 그런 다음 양수 Manual 항목 상위 3개와 금액이 가장 낮은 Manual 항목을 나열해 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 2단계 기준 데이터(기본 프롬프트 및 후속 질문)</strong></summary>

**기본 프롬프트**

- **강조된 행:** 규칙은 **총 230행: 양수 214행 + 음수 16행**을 강조합니다. **N열의 기존 Data Bars는 그대로 유지**됩니다.
- **정상적인 고액 예:** `JRN-003060`(**SGD 112,640.50**, 인테리어 공사), `JRN-001799`(**SGD 94,320.85**, 재고 입고), `JRN-002963`(**-84,250.30**, 11.11 매출), `JRN-003158`(**-68,420.55**, Black Friday)이 있습니다.
- **주요 이상 항목:** `JRN-003574`(**450,000**), 각각 **100,000**인 `JRN-003364`와 `JRN-003365`, `JRN-003514`(**99,900**), `JRN-002551`(**86,100**), `JRN-003600`(**-1,250,000**)입니다.
- **음수 분기 확인:** **-10,000 미만** 조건을 유지해야 합니다. 그렇지 않으면 규칙에서 `JRN-003600`을 놓칩니다.

**후속 질문**

- **필터링 및 정렬된 Manual 항목:** `Source = Manual`은 **320행**을 반환합니다. 내림차순 정렬 시 양수 상위 3개는 `JRN-003574`(**450,000**), `JRN-003364`(**100,000**), `JRN-003365`(**100,000**)이며, 금액이 가장 낮은 항목은 `JRN-003600`(**-1,250,000**)입니다.

</details>

> [!IMPORTANT]
> 2단계를 마칠 때 **모든 필터 지우기**를 선택하고 3단계 전에 `Journal ID`를 **A→Z**로 복원하세요.

## 3단계 — 수식 플래그 및 수식 설명

**실습 · `General_Ledger`**

```text
Prepared By가 Approved By와 같으면 Yes를 표시하는 Self_Approved 열과 Posting Time이 20:00 이후이면 Yes를 표시하는 Late_Posting 열을 추가해 주세요.
```

**후속 질문 1**

```text
Self_Approved가 Yes이고 Late_Posting이 Yes인 Manual 분개는 몇 개인가요? Journal ID, Description, Local Amount와 함께 나열해 주세요.
```

**후속 질문 2**

```text
GeneralLedgerTable의 활성 필터를 모두 지우고, 테이블 끝에 수식 열 2개를 다음 순서대로 추가해 주세요. (1) Account_Category 열을 추가하고, XLOOKUP을 사용해 각 행의 Account를 Chart_of_Accounts의 AccountsTable[Account]와 일치시켜 AccountsTable[Category]를 반환하세요(일치 항목이 없으면 "Unknown"). (2) Review_Tier 열을 추가하고, IFS, AND, OR, ABS, WEEKDAY를 사용해 각 행을 분류하세요. Self_Approved = Yes이거나, (Source = Manual이고 Account_Category = Revenue)이거나, (Source = Manual이고 Late_Posting = Yes이며 ABS(Local Amount) >= 50,000)이면 "High"; 나머지 행 중 Source = Manual AND (ABS(Local Amount) >= 50,000 OR (ABS(Local Amount) >= 10,000 AND (Late_Posting = Yes OR WEEKDAY(Posting Date, 2) >= 6))) 조건을 충족하면 "Medium"; 그 외에는 "Low"로 지정하세요. PivotTable은 만들지 말고 채팅에 각 Review_Tier의 전체 테이블 행 수를 보고해 주세요.
```

**후속 질문 3**

```text
Late_Posting, Account_Category, Review_Tier의 수식을 단계별로 설명해 주세요. XLOOKUP, IFS의 첫 번째 일치 순서, 중첩된 AND/OR 그룹화, ABS, WEEKDAY 및 Posting Time 비교가 함께 작동하는 방식도 포함해 주세요. 그런 다음 Posting Time이 20:00과 같은 텍스트인 경우(예: JRN-001658) 어떤 결과가 반환되는지 추적하고 검증하세요. JRN-003600, JRN-002551, JRN-000266, JRN-003060의 정확한 출력도 추적해 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 3단계 기준 데이터(기본 프롬프트 및 후속 질문)</strong></summary>

**기본 프롬프트**

- **`Self_Approved = Yes`:** **2행** — `JRN-003005`(`E007`, **SGD 18,420**, `10:05`) 및 `JRN-003514`(`E001`, **SGD 99,900**, `22:55`).
- **`Late_Posting = Yes` (`> 20:00`):** 전체 Source 기준 **165행**, 이 중 **Manual 51행**.
- **대체 수식:** 텍스트 시간 비교가 제대로 작동하지 않으면 테이블에서 다음 대체 수식을 사용하세요. `=IF(TIMEVALUE([@[Posting Time]])>TIME(20,0,0),"Yes","No")`

**후속 질문 1**

- **Manual + 자가 승인 + 야간 전기:** **1행** — `JRN-003514`, `Expedited year-end cross-border distribution charter - Inv MEL-261231`, **SGD 99,900**.

**후속 질문 2**

- **`Account_Category` (`XLOOKUP`):** 6개 범주에서 전체 **3,600행**을 일치시킵니다(`Unknown = 0`이며 `Asset 1,360`, `Revenue 1,159`, `Operating expense 709`, `Liability 188`, `COGS 134`, `Non-cash expense 50`).
- **`Review_Tier` 전체 테이블 행 수:** **High = 6**, **Medium = 24**, **Low = 3,570**입니다(이 데이터셋에서는 `>`와 `>=`의 건수가 같습니다).
- **`High` 6행:** `JRN-003005`, `JRN-003364`, `JRN-003365`, `JRN-003514`, `JRN-003574`, `JRN-003600`.
- **분류 범위 안내:** `Review_Tier`는 **초기 분류 플래그이지 최종 6단계 상위 5개 순위가 아닙니다**. 예를 들어 `JRN-003005`는 자가 승인으로 `High`이지만 상위 5개에는 포함되지 않으며, `JRN-003533`–`JRN-003535`는 5단계에서 합계 SGD 74,850의 분할 지급 패턴으로 묶이기 전까지 개별적으로는 `Medium`입니다.
- **검증된 대체 수식 2개:**
  - **`Account_Category`:** `=XLOOKUP([@Account],AccountsTable[Account],AccountsTable[Category],"Unknown")`
  - **`Review_Tier`:** `=IFS(OR([@Self_Approved]="Yes",AND([@Source]="Manual",[@Account_Category]="Revenue"),AND([@Source]="Manual",[@Late_Posting]="Yes",ABS([@[Local Amount]])>=50000)),"High",AND([@Source]="Manual",OR(ABS([@[Local Amount]])>=50000,AND(ABS([@[Local Amount]])>=10000,OR([@Late_Posting]="Yes",WEEKDAY([@[Posting Date]],2)>=6)))),"Medium",TRUE,"Low")`

**후속 질문 3**

- **정확히 `20:00` 경계 확인:** 엄격한 `>` 비교(`TIME(20,0,0)`와 `TIMEVALUE`로 텍스트 타임스탬프를 구문 분석)에서는 정확히 `20:00`이면 반드시 **No**를 반환합니다. `JRN-001658`(Manual), `JRN-000974`(POS) 및 `JRN-002152`(E-commerce).
- **5개 대표 행 추적 검증:**
  - `JRN-001658`(`Manual`, 화요일 `20:00`, 계정 `2200`, `-4,825.45`) → `Late_Posting = No`, `Account_Category = Liability`, `Review_Tier = Low`(`> 20:00`의 엄격한 경계).
  - `JRN-003600`(`Manual`, 목요일 `23:48`, 계정 `4010`, `-1,250,000`) → `Account_Category = Revenue`, `Review_Tier = High`(워크시트 간 `XLOOKUP`으로 `4010`을 `Revenue`와 일치시키며, IFS의 첫 번째 `TRUE` 분기에서 `Manual + Revenue`와 `Manual + Late_Posting + ABS >= 50,000`을 통해 `High`와 일치).
  - `JRN-002551`(`Manual`, 수요일 `18:20`, 계정 `1300`, `86,100`) → `Account_Category = Asset`, `Review_Tier = Medium`(자가 승인도 아니고 `Revenue`도 아니며 야간 전기도 아니므로 `High`를 건너뛰고, `50,000` 이상인 대형 `Manual` 항목의 `Medium` 조건과 일치).
  - `JRN-000266`(`Manual`, 토요일 `2026-01-31` `17:29`, `Document Date` 목요일 `2026-01-29`, 계정 `2200`, `-11,267.51`) → `Late_Posting = No`, `Account_Category = Liability`, `Review_Tier = Medium`(음수 금액에 `ABS()`를 적용하고 `Posting Date`를 기준으로 `WEEKDAY([@[Posting Date]],2)=6`을 계산함을 검증하며, `ABS()`를 생략하거나 `Document Date`를 사용하면 `Low`로 오분류).
  - `JRN-003060`(`ERP`, 금요일 `16:12`, 계정 `6500`, `112,640.50`) → `Account_Category = Operating expense`, `Review_Tier = Low`(`Source = Manual` 범위 지정으로 일상적인 고액 `ERP` 행은 제외됨을 검증).

</details>

> [!IMPORTANT]
> 각 확인 사이와 4단계로 넘어가기 전에 **모든 필터를 지우세요.**

## 4단계 — 패턴 시각화: 피벗 테이블 및 차트

**실습 · `General_Ledger` → 새 워크시트**

```text
GeneralLedgerTable에서 새 워크시트에 피벗 테이블을 만들고, 행에는 Posting Date를 Month별로 그룹화하고 열에는 Source를 배치하며, 값에는 Count of Journal ID와 Sum of Local Amount를 모두 표시해 주세요.
```

**후속 질문**

```text
월별 Manual 분개 건수를 보여 주는 차트를 만들고 피벗 테이블에서 가장 두드러지는 달이 어느 달인지 설명해 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 4단계 기준 데이터(기본 프롬프트 및 후속 질문)</strong></summary>

**기본 프롬프트**

피벗 테이블은 **3,600행**과 순 `Sum of Local Amount` **SGD 5,706,104.51**을 포함합니다.

| Source | Net Local Amount (SGD) |
| --- | ---: |
| ERP | 4,556,828.47 |
| Manual | 632,797.87 |
| POS | 402,629.61 |
| E-commerce | 113,848.56 |

**후속 질문**

**12월이 뚜렷하게 두드러집니다.**

- **거래량 급증:** 전체 분개 **410**건 중 **Manual 분개 58**건으로, 1월–11월의 월별 **22–25건**보다 2배 이상 많습니다.
- **음수 Manual 순액:** 12월은 **유일하게 Manual 순액이 음수인 달**이며, **-211,052.53**으로 1월–11월의 **+14,050.83–+205,729.04**와 대조됩니다.
- **전체 Source 영향:** 이로 인해 전체 Source의 12월 순액이 연중 최저인 **+239,890.55**가 됩니다.
- **감사 팁:** 연간 Manual 순액 **SGD 632,797.87**에는 총 절대 금액 **SGD 4,064,780.99**(순액의 6배 이상)가 숨겨져 있습니다. 이는 `-1,250,000`이 대규모 차변 금액을 상계하기 때문입니다.
- **선택 비교:** `Budget_vs_Actual` 워크시트에는 FY2026 실제 매출 **SGD 151.8M**, 실제 Opex **SGD 39.6M**, 미리 작성된 월별 **Revenue Budget vs Actual** 차트가 있습니다.

</details>

## 5단계 — 예외 항목을 찾고 공급업체 확인

**실습 · `General_Ledger` → `Unusual_Journal_Review` + `Vendors`**

1. **`General_Ledger`**로 돌아가 **`GeneralLedgerTable`** 내부를 클릭합니다.

```text
GeneralLedgerTable에서 다음 비정상 패턴 중 하나 이상에 해당하는 분개 항목을 찾아 주세요: 같은 Posting Date에 동일한 Vendor ID로 동일한 Local Amount가 전기된 항목, Local Amount가 SGD 24,000 이상 SGD 25,000 미만인 항목, 또는 12월의 SGD 1,000 정수배(음수 포함) Manual 항목. Unusual_Journal_Review라는 새 워크시트를 만들고(General_Ledger는 수정하지 마세요), 일치하는 Journal ID당 한 행씩 Journal ID, Posting Date, Vendor ID, Source, Local Amount, Description과 비정상인 이유를 정리해 주세요.
```

**후속 질문**

```text
Unusual_Journal_Review 워크시트를 업데이트해 주세요(General_Ledger는 수정하지 마세요): Vendors 워크시트의 VendorsTable과 GeneralLedgerTable을 대조해 Status = Dormant이거나 Related Party = Yes인 공급업체와 연결된 나머지 분개 항목 중 아직 목록에 없는 항목을 Unusual_Journal_Review에 추가해 주세요(Journal ID 중복 금지). 그런 다음 Unusual_Journal_Review에 라이브 수식 열을 추가해 주세요: Vendor ID로 VendorsTable을 조회하는 XLOOKUP으로 Vendor_Status와 Related_Party를 만들고(Vendor ID가 비어 있거나 일치하지 않으면 "" 반환), IF와 OR를 사용해 Vendor_Status = "Dormant" 또는 Related_Party = "Yes"이면 "Yes", 그렇지 않으면 "No"를 반환하는 Vendor_Flag 열을 추가해 주세요. 마지막으로 플래그가 지정된 Vendor ID별 총 행 수를 채팅으로 보고해 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 5단계 기준 데이터(기본 프롬프트 및 후속 질문)</strong></summary>

**기본 프롬프트**

- **동일 공급업체, 동일 일자, 동일 금액:** `JRN-003364`와 `JRN-003365`는 **2026-12-15**에 각각 **SGD 100,000**이 `V0007 Harbour Legal`로 전기되었으며, 합계는 **200,000**, 시간은 `23:01`과 `23:03`입니다. **2026-12-28**에 `V0001`로 각각 **SGD 24,950**인 `JRN-003533`–`JRN-003535`도 확인하세요.
- **SGD 25,000 바로 아래:** `JRN-003533`–`JRN-003535`는 **2026-12-28**에 `V0001 Pacific Freight Solutions`로 전기된 3건의 야간 항목으로, 각각 **24,950**, 합계는 **SGD 74,850**, 전기 시간은 `21:10`–`21:14`입니다. 정상적인 일회성 ERP 송장인 `JRN-001198`(**2026-05-14**, `V0019`, **SGD 24,485.60**)과 비교하세요. 기준값 바로 아래의 단일 금액만으로는 분할 지급 패턴이라고 볼 수 없습니다.
- **12월의 SGD 1,000 정수배(음수 포함) Manual 항목:** **58건 중 4건** — `JRN-003364` **100,000**, `JRN-003365` **100,000**, `JRN-003574` **450,000**, `JRN-003600` **-1,250,000**.
- **중복 없는 8개 데이터 행**이 `Unusual_Journal_Review`에 출력되고 `Journal ID`당 1행입니다: `JRN-001198`, `JRN-003364`, `JRN-003365`, `JRN-003533`–`JRN-003535`, `JRN-003574`, `JRN-003600`이며 `General_Ledger`는 변경되지 않습니다.

**후속 질문**

- **관련 당사자 공급업체 (`V0005`):** `V0005 Meridian Executive Logistics`는 `Related Party = Yes`이며 **11행**이 있습니다. 10건은 **25K** 미만의 일상적인 ERP 송장이고, **1건**은 **25K** 초과 이상 항목인 `JRN-003514`(**SGD 99,900**)입니다.
- **휴면 공급업체 (`V0006`):** `V0006 OldTech Supplies`는 `Status = Dormant`이며 **3행**이 있습니다. 2건은 1월/2월의 **3.5K** 미만 소액 기존 정리 항목이고, **1건**은 **25K** 초과 이상 항목인 `JRN-003574`(**SGD 450,000**)입니다.
- 후속 질문이 누락된 **13개** 공급업체 행을 `JRN-003574` 중복 없이 추가하여 `Unusual_Journal_Review`는 총 **21개 고유 데이터 행**(`Vendor_Flag = "Yes"` **14행**, `"No"` **7행**)이 되며, 라이브 `XLOOKUP`(`Vendor_Status`, `Related_Party`)과 `IF`/`OR`(`Vendor_Flag`) 수식이 포함되고, `Vendor ID`가 비어 있는 `JRN-003600`은 `#N/A` 없이 `"No"`로 유지되며, `General_Ledger`는 변경되지 않습니다.

> Copilot이 `General_Ledger`를 수정한 경우 실행 취소하세요. 누락된 행이 있으면 `GeneralLedgerTable`과 `VendorsTable`을 다시 대조해 `Status = Dormant` 또는 `Related Party = Yes` 행(`V0005` 11행, `V0006` 3행) 중 빠진 `Journal ID`를 중복 없이 `Unusual_Journal_Review`에 추가한 뒤, 빈 값/미일치 시 `""`를 반환하는 `XLOOKUP`으로 `Vendor_Status`와 `Related_Party`를, `IF(OR(...),"Yes","No")`로 `Vendor_Flag`를 확인하세요.

</details>

## 6단계 — 상위 5개 우선순위 지정 및 검토

**실습 · `Unusual_Journal_Review` / `General_Ledger` → `Audit_Findings` → `Trainer_Answer_Key`**

```text
Journal ID, 금액, 비정상인 이유와 요청해야 할 증빙을 포함해 우선순위별 상위 5개 예외 항목을 요약해 주세요. 중복 또는 분할 지급처럼 관련 항목을 묶어 집계하는 등 4~5단계에서 검증된 예외 항목 증빙을 기준으로 순위를 매기고, Review_Tier만으로 순위를 매기지 마세요.
```

검증한 상위 5개를 `Audit_Findings`에 복사한 다음, `Trainer_Answer_Key`를 열어 비교하고 차이점을 설명하세요.

<details>
<summary><strong>상위 5개 정답 키</strong></summary>

| 우선순위 | Journal ID | 노출액(SGD) | 우선 검토 대상인 이유 | 우선 요청할 증빙 |
| ---: | --- | ---: | --- | --- |
| 1 | `JRN-003600` | 1,250,000 | 가장 큰 대변 취소(`Local Amount` `-1,250,000`) | 취소 근거, 승인 이력 및 원본 전기 |
| 2 | `JRN-003574` | 450,000 | 휴면 공급업체(`V0006`)와 연결된 대규모 Manual 항목 | 계약서, 송장, 지급 확인, 승인 및 공급업체 재활성화 기록 |
| 3 | `JRN-003364 / JRN-003365` | 200,000 | 동일 일자에 `V0007`로 전기된 중복 의심 항목 쌍 | 송장 2건, 용역 증빙, 지급 상태 및 중복 확인 |
| 4 | `JRN-003514` | 99,900 | Related Party(`V0005`)와 연결된 자가 승인 야간 Manual 분개 | 특수관계자 승인, 계약서, 가격 근거 및 지급 증빙 |
| 5 | `JRN-003533 to JRN-003535` | 74,850 | SGD 25,000 바로 아래에서 동일 공급업체로 전기된 Manual 항목 3건 | 구매 주문서, 송장, 결합 승인 및 지급 확인 |

_참고: `Exposure (SGD)`는 절대 노출액(`Trainer_Answer_Key`과 동일)을 나타내지만, `General_Ledger!N3604`에는 `JRN-003600`이 `-1,250,000`인 부호 있는 대변으로 저장되어 있습니다._

`Trainer_Answer_Key`에는 `JRN-002551`(`General_Ledger`의 `THB` `FX Rate` 이상치: `0.041` 대 `0.039`, `SGD 4,200` 차이)과 **선택 확장 A: Expenses**로 확인하는 `EXP-00383 / EXP-00384`도 나열되어 있습니다.

</details>

### 6가지 검토 질문

| 관점 | 발표 전에 확인할 질문 |
| --- | --- |
| **Source** | 이 내용을 뒷받침하는 통합 문서, 워크시트, 테이블 또는 행은 무엇인가요? |
| **증빙** | 어떤 독립 증빙으로 이를 확인하거나 반박할 수 있나요? |
| **상태** | 검증됨, 작업 중인 예외 항목, 아니면 아직 미검증 상태인가요? |
| **대상** | 이 결과가 누구에게 필요하며 어느 수준까지 설명해야 하나요? |
| **조치** | 다음에 누구에게 무엇을 언제까지 요청해야 하나요? |
| **전문적 경계** | 결론이 데이터 범위 내에 있으며 자격이 없는 의견을 암시하지 않나요? |

### 오늘 배운 내용

| 단계 | 실무 결과 |
| --- | --- |
| 1 | 통합 문서를 요약하고 원본 워크시트를 파악합니다. |
| 2 | 기존 서식을 손상하지 않고 강조, 필터 및 정렬을 적용합니다. |
| 3 | 단순 및 복합 수식 플래그(`XLOOKUP`, `IFS`, `AND`/`OR`, `ABS`, `WEEKDAY`)를 추가하고, 경계 사례를 테스트한 뒤 수식 로직을 설명합니다. |
| 4 | 피벗 테이블과 차트로 월별 패턴을 시각화합니다. |
| 5 | 예외 패턴을 분석하고 공급업체 상태를 결합합니다. |
| 6 | 결과의 우선순위를 정하고 필요한 증빙을 기록하며 차이점을 검토합니다. |

---

> [!NOTE]
> **선택 확장 — 시간이 부족하면 건너뛰세요.** 각 확장은 독립적으로 진행합니다.

## 선택 확장 A — Expenses 중복

동일한 [04_Audit_Analytics.xlsx](../../data-files/04_Audit_Analytics.xlsx) 통합 문서, `Expenses` 워크시트 및 `ExpensesTable`을 사용합니다.

```text
ExpensesTable에서 중복 경비 청구와 Approver가 Employee ID와 같은 청구(자가 승인 플래그)를 찾아 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 선택 확장 A 기준 데이터</strong></summary>

- 다중 통화 청구 **450**건: `SGD` **285**, `THB` **88**, `MYR` **77**.
- 상태: `Paid` **344**, `Approved` **67**, `Submitted` **39**.
- **28건**에는 영수증이 없고, **18건**은 자가 승인 플래그(`Approver = Employee ID`)가 발생합니다. 이 중 **3건**(`EXP-00383` 포함)은 완료 승인 상태가 아니라 `Submitted` 상태입니다.
- **중복 쌍 1건:** `EXP-00383`(`Receipt = No`, 자가 승인 플래그 `E007`, `Submitted`) 및 `EXP-00384`(`Receipt = Yes`, 승인자 `E001`, `Approved`). 두 항목 모두 **2026-11-15**, 직원 `E007`, 공급업체 `V0008`, **SGD 18,420**이며 `JRN-003005`와 같은 호텔 행사와 관련됩니다.

> [!IMPORTANT]
> 경비 항목 쌍과 `JRN-003005`는 하나의 연계된 호텔 행사로 취급하고, 상위 5개 합계에 이 문제를 중복 계산하지 마세요.

</details>

## 선택 확장 B — 법인세 검토(두 번째 통합 문서)

`04_Audit_Analytics.xlsx` 핵심 경로를 모두 마쳤습니다. [05_Corporate_Tax_Computation.xlsx](../../data-files/05_Corporate_Tax_Computation.xlsx)를 **OneDrive**에 업로드하고 **편집 허용(Allow editing)**과 **AutoSave**를 켠 뒤 엽니다.

> [!WARNING]
> 이 통합 문서는 가상의 단순화된 교육용 가정을 사용합니다. 이는 **세무 자문이 아니며**, 어떠한 결론도 세무 의견으로 제시해서는 안 됩니다.

### 프롬프트 1 — `Tax_Adjustments`

```text
감사 시니어 역할을 수행해 주세요. Tax_Adjustments 워크시트에서 Evidence Status가 Provided가 아닌 항목을 찾아, 아직 필요한 증빙과 해당 행을 나열해 주세요. 이는 세무 자문이 아니라 교육용 가정이라고 명시해 주세요.
```

<details>
<summary><strong>정답 예시 확인 — 증빙 누락 항목</strong></summary>

**조정 10건 중 5건**에 `Provided` 증빙이 없습니다. Copilot이 반환한 워크시트 행 참조를 유지하세요.

- `CA`: `Draft only`, **-980,000**.
- `ENT`: `Incomplete`, **+155,000**.
- `RPF`: `Missing`, 조정액 **0**, 회계 금액 **640,000**.
- `PROV`: `Incomplete`, **+440,000**.
- `RD`: `Incomplete`, **-300,000**.

</details>

### 수동 추적 — `Tax_Computation`(프롬프트 없음)

통합 문서 계산을 수동으로 추적합니다.

PBT `5,500,000` + 순 조정액 `-145,000` = `5,355,000` × `17%` = `910,350` − 교육용 세액공제 `75,000` = **`835,350`**(**유효세율 `15.19%`**).

> [!NOTE]
> 이 교육용 통합 문서의 `Assumptions`에 표시된 기부금 배수 `2.5`와 CA 세율 `20%`는 수식에 **적용되지 않습니다.**

### 프롬프트 2 — `Review_Summary`

```text
감사 시니어 역할을 수행해 주세요. Review_Summary에서 각 영역의 결론과 후속 조치를 작성하고 아직 필요한 증빙을 명시해 주세요. 세무 의견을 제시하지 마세요. 이는 교육용 가정입니다.
```

<details>
<summary><strong>정답 예시 확인 — 검토 결론</strong></summary>

- `Review_Summary`에는 **미리 구성된 영역 4개**가 있습니다. 각 영역에 결론, 후속 조치, 필요한 증빙명을 작성하세요.
- 결론은 사실에 근거하고 가상 통합 문서의 가정 범위를 벗어나지 않아야 합니다.
- 이 통합 문서의 **640,000 특수관계자 수수료**는 `04_Audit_Analytics.xlsx`의 **99,900**과 별개이며, 합치거나 서로 대체하지 마세요.

</details>
