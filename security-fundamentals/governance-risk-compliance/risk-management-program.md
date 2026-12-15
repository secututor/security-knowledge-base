# Risk Management Program

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 보고서, ISO/IEC=국제표준화기구/국제전기기술위원회, COSO=미국 트레드웨이위원회 후원조직위원회, IIA=국제내부감사인협회

## 1. 개요 (What)

위험 관리 프로그램(Risk Management Program)은 개별 위험의 평가·처리를 **조직 전체에서 같은 기준으로, 계속 굴러가게 만드는 체계**다.
위험 하나를 평가하는 방법은 [Risk Assessment](../threat-modeling/risk-assessment.md)와 [Risk Treatment](../threat-modeling/risk-treatment.md)에 있다. 이 문서는 그 방법을 누가, 어떤 기준으로, 어떤 주기로 운영하고, 결과를 어떻게 경영 의사결정에 올리는지를 다룬다.

| 구분 | 위험 평가·처리 (방법) | 위험 관리 프로그램 (체계) |
|------|---------------------|--------------------------|
| 단위 | 위협·시스템 하나 | 조직 전체 |
| 질문 | 이 위험은 얼마나 크고 어떻게 처리할까? | 조직은 어떤 위험을 얼마나 감수하고, 누가 결정하고, 어떻게 보고하는가? |
| 산출물 | 위험 등급, 처리 계획, 수용 기록 | 위험 성향(Risk Appetite)·허용 수준, 위험 관리 정책·기준, 역할, 통합 위험 등록부(Risk Register), 보고 체계 |
| 주기 | 변경·사고·점검 시 | 상시 운영, 정기 검토 |

- 프로그램이 없으면 팀마다 척도와 수용 기준(Risk Acceptance Criteria)이 달라 위험을 비교할 수 없고, 경영진은 보안 위험을 다른 경영 위험과 나란히 놓고 판단할 수 없다.
- 거버넌스(누가 방향을 정하는가)는 [Security Governance Fundamentals](security-governance-fundamentals.md), 위험을 줄이는 통제의 틀은 [Control Frameworks](control-frameworks.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 프로그램이 필요한가

| 프로그램이 없을 때 | 결과 |
|-------------------|------|
| 부서마다 다른 척도·수용 기준 | 같은 위험이 부서에 따라 "낮음"도 되고 "높음"도 됨 |
| 누가 수용할 수 있는지 불명확 | 위험이 방치되거나 권한 없는 사람이 수용 |
| 보안 위험을 기술 용어로만 보고 | 경영진이 다른 경영 위험과 비교하지 못함 |
| 평가 결과가 한곳에 모이지 않음 | 조직 전체의 상위 위험을 아무도 모름 |
| 한 번 평가하고 끝 | 위협·사업 변화가 반영되지 않음 |

### 2.2 위험 관리의 네 구성요소와 세 계층

*NIST SP 800-39*는 조직의 정보보안 위험 관리를 네 구성요소와 세 계층(Three Tiers)으로 설명한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    F["Frame<br>위험 프레이밍"] --> A["Assess<br>평가"]
    F --> R["Respond<br>대응"]
    F --> M["Monitor<br>모니터링"]
    A --> R
    R --> M
    M --> A
```

텍스트 설명: 위험 프레이밍(Frame)은 조직의 위험 관리 전략을 수립해 평가(Assess)·대응(Respond)·모니터링(Monitor) 활동의 기준과 방향을 준다.
평가 결과로 대응을 정하고, 대응 결과와 위험 변화를 모니터링하며, 모니터링 결과가 다시 평가로 이어진다. 네 구성요소는 정해진 순서로 한 번 지나가는 단계가 아니라 서로 정보를 주고받으며 계속 수행된다.

| 계층 | 다루는 위험 | 주된 결정 |
|------|------------|----------|
| 조직 (Organization) | 조직 전체의 전략·재무·평판에 걸린 위험 | 위험 관리 전략·정책, 위험 허용 수준(Risk Tolerance), 조직 차원의 우선순위와 자원 배분 |
| 임무/업무 프로세스 (Mission/Business Process) | 핵심 업무 흐름에 걸린 위험 | 업무 목표와 보호 요구, 업무 간 위험 우선순위, 정보·시스템 의존성 |
| 정보 시스템 (Information System) | 개별 시스템에 걸린 위험 | 통제 선택·구현·평가, 시스템 위험 정보 제공. 운영 위험의 최종 수용은 권한을 위임받은 승인권자가 결정 |

- 위 계층의 전략과 기준이 아래 계층의 판단에 영향을 주고, 아래 계층의 위험 정보가 위 계층의 의사결정에 반영된다. 표의 결정 항목은 이해를 돕는 요약이며 계층별 역할을 고정하는 목록이 아니다.
- 계층별 위험 평가의 쓰임은 [Risk Assessment 3.6 위험 평가의 범위 수준](../threat-modeling/risk-assessment.md#36-위험-평가의-범위-수준)에 있다.

## 3. 상세 (Details)

### 3.1 주요 참조 문서와 역할

위험 관리 문서는 서로 경쟁하는 것이 아니라 **다루는 높이와 범위가 다르다.** 조직은 보통 하나를 뼈대로 고르고 나머지를 보완으로 쓴다.

| 문서 | 범위 | 이 문서에서의 쓰임 |
|------|------|-------------------|
| *ISO 31000* | 분야를 가리지 않는 일반 위험 관리 지침(원칙·프레임워크·절차) | 조직 전체의 위험 관리 체계 뼈대 |
| COSO ERM | 전략·성과와 통합한 경영 위험 관리(ERM:Enterprise Risk Management) 프레임워크 | 경영 위험 관리와의 연결 |
| *NIST SP 800-39* | 조직의 정보보안 위험 관리 구조(네 구성요소, 세 계층) | 보안 위험 관리 프로그램의 구조 |
| *NIST SP 800-37 Rev. 2* | 정보 시스템과 조직의 RMF(Risk Management Framework) 수명주기 절차 | 시스템 계층의 통제 선택·평가·승인 절차 |
| *NIST IR 8286* 시리즈 | 사이버보안 위험 관리와 ERM의 통합 | 보안 위험 등록부를 경영 위험으로 올리는 방법 |
| *ISO/IEC 27005* | 정보보안 위험 관리 지침 | 정보보안 위험의 식별·분석·평가·처리. *ISO/IEC 27001* 관리체계의 위험 평가·처리를 돕지만 그 밖의 정보보안 위험 관리에도 쓰인다 |

- *ISO 31000*과 COSO ERM은 보안 전용이 아니다. 보안 위험은 이 체계 안에서 재무·운영·법률 위험과 같은 언어로 다뤄질 때 경영진에게 전달된다.
- RMF의 단계별 흐름과 위험 평가의 위치는 [Risk Assessment 5.6 위험 관리 체계와의 연결](../threat-modeling/risk-assessment.md#56-위험-관리-체계와의-연결)에 있다.

### 3.2 위험 프레이밍: 위험 성향과 허용 수준

위험 프레이밍은 "어떤 위험을 얼마나 감수할 것인가"를 미리 정하는 일이다. 이 결정이 없으면 개별 평가의 수용 기준도 정할 수 없다.

| 개념 | 의미 (요약) | 예 |
|------|------------|-----|
| 위험 성향 (Risk Appetite) | 조직이 가치를 추구하면서 넓은 수준에서 받아들일 의향이 있는 위험의 종류와 양 | "고객 데이터 유출 위험은 최소화한다. 신규 서비스 출시 일정 위험은 어느 정도 감수한다" |
| 위험 허용 수준 (Risk Tolerance) | 목표와 성과를 달성하는 과정에서 허용할 수 있는 구체적인 변동 범위. COSO ERM은 성과의 허용 가능한 변동(acceptable variation in performance)으로 설명한다 | 가용성(Availability) 목표에 대해 "핵심 서비스 연간 중단 4시간 이내", 처리 성능 목표에 대해 "결제 처리 지연이 목표 대비 5% 이내" |
| 위험 수용(Risk Acceptance) 능력 (Risk Capacity) | 조직이 재무·운영·법적 한계 안에서 감당할 수 있는 최대 위험 수준 | 감당 가능한 손실 한도, 견딜 수 있는 사업 중단 기간, 규제상 허용되지 않는 위험의 경계 |

- 정의와 경계는 자료마다 조금씩 다르다(특히 수용 능력). 공통된 방향은 **성향은 넓고 전략적인 선언, 허용 수준은 목표·성과에 연결된 구체적이고 측정 가능한 기준**이라는 것이다.
- 위험 성향은 조직이 추구하는 가치와 목표, 위험 수용 능력, 법·규제 제약을 함께 고려해 정한다. 보통 수용 능력을 넘지 않도록 관리하지만, 둘을 단순한 숫자의 크기 관계로만 보지 않는다.
- 위험 성향은 이사회·최고경영진이 정하고, 허용 수준은 그 범위 안에서 업무·위험 범주별로 구체화한다 → [Security Governance Fundamentals 3.2 역할과 책임](security-governance-fundamentals.md#32-역할과-책임)
- 이를 바탕으로 개별 평가의 **위험 수용 기준**, **수용 권한과 승인 한계**, 핵심 위험 지표(KRI:Key Risk Indicator)의 임계값을 설계할 수 있다. 개별 위험의 수용은 성향·허용 수준과 함께 법·규제·계약 의무와 처리 후 잔여 위험(Residual Risk)도 고려한다 → [Risk Assessment 3.1 시작 전에 정할 것: 위험 기준](../threat-modeling/risk-assessment.md#31-시작-전에-정할-것-위험-기준)

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    C["위험 수용 능력<br>견딜 수 있는 최대치"] --> A["위험 성향<br>이사회·경영진 선언"]
    A --> T["위험 허용 수준<br>목표·성과별 변동 범위"]
    T --> K["수용 기준·승인 권한<br>개별 평가에 적용"]
    T --> I["핵심 위험 지표<br>임계값"]
```

텍스트 설명: 조직이 견딜 수 있는 최대치(수용 능력) 안에서 이사회·경영진이 위험 성향을 선언한다. 성향은 위험 범주별로 측정 가능한 허용 수준으로 구체화되고, 허용 수준을 바탕으로 개별 위험 평가의 수용 기준과 승인 권한, 핵심 위험 지표의 임계값을 설계한다. 이 계단은 실무 설명 모델이며 NIST나 COSO가 정한 고정 절차가 아니다. 실제 권한과 절차는 조직의 거버넌스 체계가 정하고, KRI 임계값이 허용 수준과 일대일로 대응하지도 않는다.

좋은 위험 성향 선언의 조건:

| 조건 | 나쁜 예 | 좋은 예 |
|------|--------|--------|
| 위험 범주·목표별로 다름 | "우리는 위험을 최소화한다" | 고객 데이터는 낮게, 신기술 실험은 중간까지 |
| 측정 기준으로 내려갈 수 있음 | "보안을 중시한다" | 허용 수준·KRI(Key Risk Indicator) 임계값과 연결 |
| 결정에 쓰임 | 연례 보고서에만 있음 | 투자·출시·예외 승인 때 근거로 인용 |
| 주기적으로 검토 | 한 번 정하고 방치 | 사업 전략·규제·위협이 바뀔 때 재검토 |

### 3.3 프로그램의 역할 구조

역할 전반은 [Security Governance Fundamentals 3.2 역할과 책임](security-governance-fundamentals.md#32-역할과-책임)에 있다. 여기서는 위험 관리에 특화된 부분만 정리한다.

| 역할 | 위험 관리에서 하는 일 |
|------|---------------------|
| 이사회·최고경영진 | 위험 성향 승인, 상위 위험과 성향 초과 여부 감독 |
| 위험 위원회 (Risk Committee) | 조직 전체 위험의 통합 검토, 범주 간 우선순위 조정. 보안 위원회와 별도로 두거나 합칠 수 있다 |
| 위험 관리 조직 (예: CRO(Chief Risk Officer) 산하) | 위험 관리 정책·방법·척도 제정, 통합 위험 등록부 관리, 보고 |
| CISO(Chief Information Security Officer)·보안 조직 | 보안 위험의 식별·평가 지원, 통제 권고, 보안 위험을 경영 언어로 번역 |
| 위험 소유자(Risk Owner) | 맡은 위험의 처리 결정과 관리, 위임 범위 안의 수용 |
| 내부 감사(Internal Audit) | 위험 관리 체계가 설계·운영되는지 독립적으로 확인 |

- IIA의 Three Lines Model은 이를 **업무 관리(1선), 위험 관리·컴플라이언스 같은 전문 지원과 감독(2선), 독립적 보증(Independent Assurance)을 하는 내부 감사(3선)** 의 역할로 설명하고, 이사회 같은 지배 기구(Governing Body)가 전체를 감독한다고 본다. 1선과 2선은 모두 경영진(Management)의 역할이며, 2선은 전문 지원과 모니터링·이의 제기(challenge)를 하지만 3선 내부 감사 같은 독립적 보증 기능은 아니다. 선은 조직도가 아니라 역할의 구분이며, 조직마다 배치가 다르다.
- 보안 조직이 1선(통제 운영)과 2선(감독) 역할을 동시에 맡는 경우가 많다. 같은 부서가 둘 다 할 수는 있지만, 자기가 설계·운영한 통제를 스스로 독립 평가했다고 보지 않는다. 운영 책임과 감독 책임을 명시하고, 가능하면 담당자를 나누며, 어려우면 상위 책임자나 별도 검토자를 지정한다. 부서를 반드시 조직적으로 분리해야 한다는 뜻은 아니다.

### 3.4 경영 위험 관리(ERM)와의 연결

보안 위험은 결국 재무·운영·법률·평판 위험과 같은 자리에서 판단된다. *NIST IR 8286* 시리즈는 하위 조직·시스템 단위의 사이버보안 위험 등록부와 위험 프로파일을 기업 차원에서 정규화·집계(Normalization and Aggregation)해 경영 위험 등록부(ERR:Enterprise Risk Register)에 통합하고, 이를 바탕으로 경영 위험 프로파일(ERP:Enterprise Risk Profile)을 구성하는 구조를 설명한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart BT
    S1["시스템 A<br>위험 등록부"] --> B["업무 단위<br>보안 위험 등록부"]
    S2["시스템 B<br>위험 등록부"] --> B
    B --> E["경영 위험 등록부<br>보안·재무·운영·법률"]
    E --> P["경영 위험 프로파일<br>상위 위험·성향 대비"]
    P --- D(["경영진 판단<br>성향·우선순위·자원"]) --> B
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class D aux
```

텍스트 설명: 시스템별 위험 등록부가 업무 단위의 보안 위험 등록부로 모이고, 이것이 재무·운영·법률 위험과 함께 경영 위험 등록부에 합쳐진다. 경영진은 경영 위험 등록부를 바탕으로 구성한 위험 프로파일로 보안 위험을 다른 유형의 경영 위험과 비교하고 성향·우선순위·자원을 결정하며, 그 결정이 다시 아래 단위의 위험 처리 기준이 된다. 그림은 개념도이며, 실제로는 등록부와 프로파일이 위험 변화에 따라 서로 정보를 주고받으며 반복 갱신된다.

| 연결 요소 | 하는 일 |
|-----------|--------|
| 공통 척도 | 보안 위험의 영향을 금전·업무 중단·법적 제재·평판 같은 경영 척도로 표현 |
| 공통 범주 | 보안 위험을 경영 위험 범주(운영 위험 등)에 대응시킴 |
| 집계 규칙 | 여러 시스템의 같은 위험(예: 공통 인증 시스템 장애)을 하나로 묶을지, 따로 둘지 정함 |
| 상향 기준 | 어떤 등급·조건의 위험을 경영 등록부로 올릴지 정함 |
| 하향 전달 | 경영진의 성향·우선순위 결정을 아래 계층의 수용 기준으로 전달 |

- 보안 위험만 따로 "빨강·노랑·초록"으로 올리면 경영진은 다른 위험과 비교할 수 없다. 같은 척도로 번역하는 것이 연결의 핵심이다.
- 위험 등록부의 항목 구성은 [Risk Treatment 3.6 위험 등록부](../threat-modeling/risk-treatment.md#36-위험-등록부)에 있다.

### 3.5 위험 보고

| 대상 | 보고 내용 | 형식 |
|------|----------|------|
| 이사회 | 상위 위험, 위험 성향 초과 여부, 주요 변화와 결정 요청 | 요약 프로파일, 추세 |
| 최고경영진·위험 위원회 | 범주별 상위 위험, 처리 진척, 수용·예외 현황, KRI 초과 | 대시보드, 결정 안건 |
| 업무 책임자·위험 소유자 | 맡은 위험의 상태와 기한, 필요한 결정 | 등록부 보기, 작업 목록 |
| 보안·운영 조직 | 기술 위험, 통제 결함, 조치 상태 | 상세 등록부, 이슈 추적 |

- 보고는 **결정을 이끌어내기 위한 것**이다. 각 보고에 "무엇을 결정해 달라는가"를 적는다.
- 위험 지도(Heat Map)는 가능성과 영향 등급을 조합해 위험 수준을 시각화하며, 같은 기준과 척도로 평가했다면 상대적 우선순위를 보는 데 유용하다. 다만 등급이 순서형 척도(Ordinal Scale)라면 등급 간 간격이 같다고 가정하거나 점수를 단순 합산하면 안 된다. 정량적 비교·집계가 필요하면 척도의 의미와 측정 방법을 정의하고 정량 분석을 함께 쓴다 → [Risk Assessment 3.4 위험 수준 정하기: 정성·반정량·정량](../threat-modeling/risk-assessment.md#34-위험-수준-정하기-정성반정량정량)
- 앞선 신호는 핵심 위험 지표(KRI)로 본다 → [Risk Treatment 5.4 핵심 위험 지표](../threat-modeling/risk-treatment.md#54-핵심-위험-지표)
- 보고 주기는 조직이 정한다. 정기 보고와 함께 성향을 넘는 위험, 중대 사고 같은 **즉시 보고 조건**을 정해 둔다.

### 3.6 성숙도와 개선

위험 관리 프로그램도 평가하고 개선한다.

| 보는 것 | 질문 | 예시 지표 |
|---------|------|----------|
| 범위 | 모든 업무·시스템이 같은 체계로 평가되는가? | 위험 평가가 수행된 핵심 시스템 비율 |
| 일관성 | 같은 위험이 평가자와 무관하게 비슷한 결과를 내는가? | 재평가 시 등급 변동, 척도 기준 문장 유무 |
| 적시성 | 위험이 제때 평가·처리되는가? | 기한 초과 처리 계획 비율, 만료된 수용 건수 |
| 의사결정 연결 | 보고가 실제 결정으로 이어지는가? | 보고 후 결정된 안건 수, 성향 초과 위험의 처리 결과 |
| 학습 | 사고·감사 결과가 체계에 반영되는가? | 사고 후 위험 등록부 갱신 여부 |

- NIST CSF 2.0의 Tier는 조직의 위험 거버넌스와 위험 관리 관행이 얼마나 엄격한지를 설명하는 틀이다. 개선 진행 상황을 검토하는 데 쓸 수는 있지만, 성숙도 점수로 직접 해석하도록 설계된 것은 아니다 → [Control Frameworks 3.2 NIST CSF 2.0](control-frameworks.md#32-nist-csf-20)
- 성숙도 모델(공개 모델 또는 조직 자체 모델)을 쓰면 단계 정의를 문서로 정하고, 단계를 올리는 것 자체를 목표로 삼지 않는다. 목표는 위험 성향에 맞는 결정이다.

### 3.7 어디에 쓰이는가

| 영역 | 위험 관리 프로그램 적용 |
|------|----------------------|
| Web·개발 | 출시 승인 기준을 허용 수준에서 끌어오고, 남은 발견사항을 등록부로 추적 → [Secure Development Fundamentals](../secure-development/secure-development-fundamentals.md) |
| Cloud | 공동 책임 모델(Shared Responsibility Model)의 고객 몫 위험과 사업자 의존 위험을 등록부에 함께 관리 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 망 장애·보안 위험을 통신 서비스 연속성과 규제 의무 관점의 경영 위험으로 연결 → [5G Security](../../5g-security/README.md) |
| AI | AI 위험(오작동·편향·오남용)을 기존 위험 관리 체계와 같은 성향·보고 구조에 통합 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 위험 성향을 정하지 않거나 "최소화" 한 줄로 끝냄 | 수용 기준을 정할 근거가 없어 개별 판단이 제각각 | 범주별 성향과 측정 가능한 허용 수준 |
| 부서마다 다른 척도 | 위험을 비교·집계할 수 없음 | 조직 공통 척도와 판단 기준 문장 |
| 보안 위험을 기술 용어로만 보고 | 경영진이 우선순위를 판단하지 못함 | 금전·업무·법·평판 척도로 번역 |
| 보안 위험 등록부가 경영 위험과 분리 | 상위 보안 위험이 경영 판단에서 빠짐 | 상향 기준과 경영 등록부 연결 |
| 수용 권한 단계가 없음 | 권한 없는 사람이 큰 위험을 수용 | 허용 수준과 연결된 승인 권한 단계 |
| 위험 지도의 칸을 합산·평균 | 위험 크기를 잘못 비교 | 우선순위 분류로만 사용, 필요하면 정량 분석 |
| 같은 사람이 통제 운영과 감독을 함께 함 | 결함이 보고되지 않음 | 1선·2선 역할 분리, 독립적 내부 감사 |
| 프로그램을 한 번 만들고 방치 | 사업·위협 변화가 반영되지 않음 | 성향·척도·등록부의 정기 검토와 변경 계기 |
| 성숙도 단계 상승 자체를 목표로 삼음 | 서류만 늘고 결정은 그대로 | 결정 연결·적시성 같은 결과 지표 |

점검 시 확인할 것: 위험 관리 정책과 승인 기록, 위험 성향 선언과 범주별 허용 수준, 허용 수준과 수용 기준·승인 권한의 연결, 조직 공통 척도, 통합 위험 등록부와 경영 등록부로의 상향 기준, 보고 대상·주기·즉시 보고 조건, 위험 위원회 회의록과 결정 이행, 1선·2선·3선 역할의 분리, 프로그램 검토 기록.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST SP 800-39의 위험 프레이밍 산출물

*NIST SP 800-39*에서 위험 프레이밍은 평가·대응·모니터링이 쓸 위험 관리 전략을 만든다. 전략에는 다음 요소가 담긴다.

| 요소 | 내용 |
|------|------|
| 위험 가정 (Risk Assumptions) | 위험 관리 전략을 세울 때 전제로 두는 조건. 위협 행위자(Threat Actor)의 능력·의도, 위협 사건(Threat Event), 취약점(Vulnerability), 보호 대상, 잠재적 영향 등. 가능성과 영향은 이 전제를 바탕으로 위험 평가에서 분석한다 |
| 위험 제약 (Risk Constraints) | 법·규제, 예산, 일정, 기술, 계약 의무 같은 위험 관리 의사결정의 제약 |
| 위험 허용 수준 (Risk Tolerance) | 조직이 받아들일 수 있는 위험의 수준 |
| 우선순위와 상충 관계 (Priorities and Trade-offs) | 임무·업무 기능 간 우선순위, 위험 유형 간 상충 관계, 보안 수준과 비용·편의성, 단기·장기 목표의 균형 |

- *NIST SP 800-39*는 위험 허용 수준을 프레이밍의 한 요소로 직접 다룬다. 위험 성향을 다루지 않는다는 뜻은 아니지만, 성향과 허용 수준을 기업의 전략·목표·성과와 연결해 구분하는 방식은 ERM 계열 자료(COSO ERM, *NIST IR 8286* 시리즈)에서 더 분명하다.

### 5.2 ISO 31000의 구조

*ISO 31000*은 위험 관리를 원칙·프레임워크·절차 세 부분으로 설명한다.

| 부분 | 내용 (요약) |
|------|------------|
| 원칙 (Principles) | 통합, 구조적·포괄적, 맞춤화(Customized), 포용(이해관계자 참여), 동적, 이용 가능한 최선의 정보(Best Available Information), 인적·문화적 요인(Human and Cultural Factors), 지속적 개선. 이 원칙들이 가치 창출과 보호(Creation and Protection of Value)라는 목적을 뒷받침한다 |
| 프레임워크 (Framework) | 리더십과 의지(Leadership and commitment)를 기반으로 위험 관리를 조직의 거버넌스와 의사결정에 통합(Integration)하고, 프레임워크를 설계(Design)·실행(Implementation)·평가(Evaluation)·개선(Improvement)한다 |
| 절차 (Process) | 의사소통·협의(Communication and Consultation), 범위·상황·기준 설정(Scope, Context and Criteria), 위험 평가(식별·분석·평가), 위험 처리, 모니터링·검토(Monitoring and Review), 기록·보고(Recording and Reporting) |

- 프레임워크는 위험 관리를 조직의 운영 체계에 넣는 방법이고, 절차는 위험을 다루는 활동이다. 이 문서의 "프로그램"은 주로 프레임워크에, [Risk Assessment](../threat-modeling/risk-assessment.md)와 [Risk Treatment](../threat-modeling/risk-treatment.md)는 주로 절차에 해당한다.
- 유료 표준이라 원문을 옮기지 않는다.

### 5.3 NIST IR 8286 시리즈의 구성

| 문서 | 다루는 것 (요약) |
|------|-----------------|
| *NIST IR 8286* (본편) | 사이버보안 위험 관리와 ERM 통합의 전체 구조, 사이버보안 위험 등록부(CSRR:Cybersecurity Risk Register)와 경영 위험 등록부의 관계 |
| *NIST IR 8286A* | 위험 식별, 위험 시나리오(Risk Scenario) 작성, 가능성·영향 추정 |
| *NIST IR 8286B* | 위험 우선순위 결정, 대응 선택과 등록부 기록 |
| *NIST IR 8286C* | 사이버보안 위험 정보를 기업 차원에서 통합·정규화·집계해 경영 위험 등록부·프로파일을 구성하고 거버넌스 감독에 쓰는 방법 |
| *NIST IR 8286D* | 업무 영향 분석(BIA:Business Impact Analysis)으로 업무·자산의 중요도와 손실 영향을 분석해 위험 우선순위와 대응을 지원 |

- 핵심 개념은 하위 조직·시스템 단위의 CSRR과 위험 프로파일을 정규화·집계해 경영 위험 등록부(ERR:Enterprise Risk Register)를 만들고, ERR을 바탕으로 경영 위험 프로파일(ERP:Enterprise Risk Profile)을 구성해 다른 경영 위험과 비교·우선순위화하는 흐름이다. CSRR은 단일 시스템만이 아니라 조직의 여러 단위에서 작성할 수 있고, ERR과 ERP는 서로 다른 산출물이다.
- 모니터링·보고·소통은 시리즈 전체에 걸친 활동이다.

### 5.4 RMF와 프로그램의 관계

*NIST SP 800-37 Rev. 2* RMF는 Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor 7단계로 구성된다.

| RMF 요소 | 프로그램과의 관계 |
|----------|------------------|
| Prepare (조직·임무/업무 프로세스 수준) | 위험 관리 역할 지정, 위험 관리 전략과 위험 허용 수준 수립, 조직 차원의 위험 평가, 조직 맞춤 통제 기준선(Baseline)·CSF Profile(선택), 공통 통제 식별, 지속적 모니터링(Continuous Monitoring) 전략 등. 프로그램의 프레이밍과 직접 겹친다 |
| Prepare (정보 시스템 수준) ~ Monitor | 시스템 계층에서 조직의 전략을 적용해 통제를 고르고 평가·승인·모니터링 |
| Authorize | 권한을 위임받은 승인권자(AO:Authorizing Official)가 임무·업무 목적, 평가 결과, 통제 효과, 잔여 위험을 조직의 허용 수준에 비추어 시스템 운영이나 공통 통제 사용을 승인할지 결정 → [Risk Treatment 5.3 NIST RMF의 위험 수용](../threat-modeling/risk-treatment.md#53-nist-rmf의-위험-수용) |

### 5.5 점검 증거

| 영역 | 요청할 증거 | 부족한 신호 |
|------|------------|-------------|
| 정책 | 위험 관리 정책, 방법론 문서, 승인 기록 | 정책은 있으나 척도·기준이 없음 |
| 성향 | 위험 성향 선언, 범주별 허용 수준, 승인·검토 기록 | "위험 최소화" 한 문장 |
| 연결 | 허용 수준 → 수용 기준 → 승인 권한 표 | 승인 권한이 직급 관행에 의존 |
| 등록부 | 통합 위험 등록부, 경영 등록부 상향 기준·기록 | 부서별 엑셀이 따로 존재 |
| 보고 | 이사회·위원회 보고 자료, 회의록, 결정 이행 추적 | 보고만 있고 결정 기록 없음 |
| 역할 | 1선·2선·3선 역할 정의, 내부 감사 보고 | 통제 운영자가 자기 통제를 감독 |
| 개선 | 프로그램 검토 기록, 사고·감사 결과 반영 | 수년간 변경 없음 |

## 관련 문서

- 이전: [Control Frameworks](control-frameworks.md)
- 다음: [Legal, Regulatory & Investigations](legal-regulatory-investigations.md)
- 역할과 위험 성향 결정 주체: [Security Governance Fundamentals](security-governance-fundamentals.md)
- 개별 위험의 평가·점수·처리: [Risk Assessment](../threat-modeling/risk-assessment.md), [Risk Scoring](../threat-modeling/risk-scoring.md), [Risk Treatment](../threat-modeling/risk-treatment.md)
- 로드맵: [Governance, Risk & Compliance](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-39* | 네 구성요소, 세 계층, 위험 프레이밍 요소 |
| *NIST SP 800-37 Rev. 2* | RMF 7단계, 조직 수준 Prepare, 승인 |
| *NIST IR 8286*, *NIST IR 8286A*~*NIST IR 8286D* | 사이버보안 위험과 ERM 통합, 위험 등록부 집계, 문서별 역할 |
| *ISO 31000* | 원칙·프레임워크·절차 |
| *ISO/IEC 27005* | 정보보안 위험 관리 지침의 위치 |
| COSO ERM | 경영 위험 관리, 위험 성향·허용 수준·수용 능력 |
| IIA Three Lines Model | 역할 구분 |
| NIST CSF 2.0 | Tier의 성격 |

- 위험 성향 계단, 보고 대상 표, 성숙도 질문은 위 자료를 재구성한 해설이다.
