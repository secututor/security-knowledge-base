# AI Risk & Impact Assessment

> 약어: AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, RMF=Risk Management Framework, ISO=국제표준화기구, IEC=국제전기기술위원회, EU=유럽연합, GDPR=General Data Protection Regulation, DPIA=Data Protection Impact Assessment, FRIA=Fundamental Rights Impact Assessment, LLM=Large Language Model

AI 사용 사례마다 **어떤 위험이 있고, 누구에게 어떤 영향이 가며, 그 위험을 어떤 수준의 통제로 다룰지**를 정하는 방법을 설명하는 문서다. 위험 평가의 일반 방법은 [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md)와 [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)에 있고, 위협의 분류는 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)에 있다. 이 문서는 그 위에서 **사용 사례 단위의 등급 판단, 영향 평가(Impact Assessment), 처리와 재평가**를 이어 준다. 개요 지도는 [AI Governance & Risk](README.md)에 있다.

## 1. 개요 (What)

AI 위험 평가는 같은 모델이라도 **어디에 쓰느냐에 따라 위험이 다르다**는 점에서 출발한다. 사내 문서 요약 도우미와 대출 심사 보조 시스템은 같은 LLM(Large Language Model)을 써도 잘못됐을 때의 결과가 전혀 다르다. 그래서 위험은 모델이 아니라 **사용 사례(Use Case)** 단위로 평가한다.

비유하면 **약의 허가와 처방**이다. 같은 성분이라도 누가 어떤 용량으로 어떤 병에 쓰는지에 따라 위험이 달라지므로, 사용 목적·대상·부작용의 크기를 따져 관리 수준을 정한다.

| 질문 | 절 |
|------|:---:|
| 위험 평가와 영향 평가는 무엇이 다른가? | [2.1](#21-위험-평가와-영향-평가) |
| 평가는 어떤 순서로 하는가? | [2.2](#22-평가-흐름) |
| 사용 사례의 위험 등급은 어떻게 정하는가? | [3.1](#31-사용-사례-위험-등급) |
| AI 위험은 어떻게 식별하고 점수화하는가? | [3.2](#32-위험-식별과-분석) |
| 영향 평가 제도들은 어떻게 다른가? | [3.3](#33-영향-평가-제도의-구분) |
| 위험은 어떻게 처리하고 누가 수용하는가? | [3.4](#34-위험-처리와-수용) |
| 언제 다시 평가하는가? | [3.5](#35-재평가-계기) |
| 등급은 통제와 어떻게 연결되는가? | [3.6](#36-등급과-통제의-연결) |

## 2. 배경 / 원리 (Why & How)

### 2.1 위험 평가와 영향 평가

두 활동은 서로 관련되지만 **바라보는 대상이 다르다.**

| 구분 | 위험 평가(Risk Assessment) | 영향 평가(Impact Assessment) |
|------|--------------------------|----------------------------|
| 중심 질문 | 조직의 목표에 불확실한 사건이 어떤 가능성과 크기로 영향을 주는가 | AI 시스템이 개인·집단·사회에 어떤 영향을 주는가 |
| 바라보는 쪽 | 주로 조직(사업·법·보안·운영) | 주로 영향받는 사람과 사회 |
| 산출물 | 위험 등록부(Risk Register), 처리 계획 | 영향 평가 보고서, 완화 조치 |
| 예 | 모델 유출, 서비스 중단, 규제 위반 | 차별적 결과, 기본권 침해, 접근 배제 |

- 조직 위험은 낮아도 **영향받는 사람의 피해는 클 수 있다.** 예를 들어 오류율이 낮은 시스템도 소수 집단에 오류가 몰리면 영향 평가에서 문제가 된다. 반대로 두 평가를 하나로 합쳐 한쪽 관점만 남기면 이 차이를 놓친다.
- *NIST AI RMF 1.0*은 위험을 영향의 크기와 가능성을 함께 고려하는 복합 개념으로 보고, 개인·조직·생태계에 대한 피해를 모두 고려하도록 한다 → [NIST AI Risk Management Framework 2.2 AI 위험의 특성](nist-ai-rmf.md#22-ai-위험의-특성).
- *ISO/IEC 42001*은 AI 위험의 평가·처리와 구분되는 AI 시스템 영향 평가 프로세스를 관리체계의 요구에 두되, 두 활동을 서로 연계한다(영향 평가 결과를 위험 평가에 반영하고, 영향 평가는 계획된 주기나 중대한 변경 때 수행). 영향 평가의 수행 방법과 문서화는 *ISO/IEC 42005*가 지침으로 안내한다 → [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md).

### 2.2 평가 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["사용 사례<br>등록"] --> B["맥락·등급<br>1차 분류"]
    B --> C["위험 식별<br>분석"]
    B --> D["영향 평가<br>해당 시"]
    C --> E["처리<br>결정"]
    D --> E
    E --> F["수용<br>승인"]
    F --> G["모니터링<br>재평가"]
    G --> B
```

텍스트 설명: 사용 사례를 목록에 등록하고, 맥락을 바탕으로 1차 등급을 분류한다. 등급에 따라 위험 식별·분석과 영향 평가(해당하는 경우)를 수행하고, 결과를 모아 처리 방법을 정한다. 잔여 위험(Residual Risk)은 권한 있는 주체가 수용을 승인하고, 운영 중 모니터링과 재평가 계기에 따라 다시 분류로 돌아간다. 이 흐름은 이 지식베이스가 설명용으로 정리한 **개념 모델**이며 특정 표준이나 법이 정한 고정 단계가 아니다.

## 3. 상세 (Details)

### 3.1 사용 사례 위험 등급

사용 사례 위험 등급(Use-case Risk Tier)은 **같은 정책 안에서 사용 사례마다 통제의 강도를 다르게 하기 위한 분류**다. 모든 AI에 가장 강한 통제를 적용하면 현실적이지 않고, 모두에 약한 통제를 적용하면 위험이 방치된다.

| 고려 요소 | 묻는 내용 | 등급을 높이는 방향 |
|----------|----------|-----------------|
| 영향 대상 | 누가 영향을 받는가(내부 직원, 고객, 일반 대중, 취약한 사람들) | 외부·다수·취약 집단 |
| 결정의 성격 | 사람의 법적·경제적·건강상 권리에 영향을 주는가(채용, 신용, 의료, 공공 서비스) | 중대한 결정에 직접 사용 |
| 자율성 | 사람이 검토하는가, 자동으로 실행되는가 | 자동 실행, 사람 개입(HITL:Human-in-the-Loop) 약함 |
| 되돌릴 수 있는가 | 잘못된 결과를 정정·취소할 수 있는가 | 정정 어렵거나 피해가 빠르게 확산 |
| 데이터 | 개인정보·민감 정보·기밀을 다루는가 | 민감도 높음, 대량 |
| 규모 | 몇 명·몇 건에 적용되는가 | 대규모 |
| 기술 복잡도 | 설명·시험이 어려운 모델인가, 외부 모델에 의존하는가 | 불투명·외부 의존 큼 |
| 법적 환경 | 특정 법이 고위험 또는 금지로 분류하는 용도인가 | 법이 별도 의무를 부과 |

- 위 표는 **이 지식베이스가 정리한 판단 요소**이며 표준이 정한 목록이 아니다. 요소마다 가중치(Weight)와 등급 경계값은 조직의 위험 허용 수준(Risk Tolerance)에 따라 정한다. 이 문서는 임계값을 제시하지 않는다.
- 등급 이름과 수는 조직이 정한다. 설명을 위해 낮음·중간·높음·금지(사용 불가) 네 단계를 쓰는 조직이 많지만, 이는 예시일 뿐이다.
- **내부 등급과 법의 분류는 다르다.** EU AI Act의 고위험 분류처럼 법이 정한 분류는 법적 의무를 만들고, 조직의 내부 등급은 통제 강도를 정하는 도구다. 법이 특정 용도를 고위험·고영향으로 분류하면 내부 등급과 관계없이 그 법의 적용 요건과 의무를 검토해야 하며, 내부 위험 평가가 법정 분류를 대체하거나 의무를 면제하지 않는다. 반대로 내부 등급이 높아도 법적 분류와 같다는 뜻은 아니다. 다만 법의 적용 범위·역할·예외·시행 시점 같은 다른 요건은 따로 충족되어야 의무가 생긴다 → [AI Regulation Landscape](ai-regulation-landscape.md).
- 등급은 한 번 정하고 끝나지 않는다. 용도·사용자·데이터·모델이 바뀌면 다시 분류한다([3.5](#35-재평가-계기)).

### 3.2 위험 식별과 분석

AI 위험은 기존 IT 위험에 **AI 특유의 위험 원천(Risk Sources)**이 더해진 형태다. 아래는 식별을 돕는 이 지식베이스의 분류이며 공식 목록이 아니다.

| 원천 | 예 | 자세한 설명 |
|------|----|-----------|
| 보안 위협 | 프롬프트 인젝션(Prompt Injection), 데이터 포이즈닝(Data Poisoning), 모델 추출(Model Extraction), 공급망(Supply Chain) 오염 | [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md) |
| 신뢰성·성능 | 오답·환각(Hallucination), 입력 분포 변화(Distribution Shift)에 따른 성능 저하, 비결정적 출력 | [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |
| 편향·공정성 | 집단별 오류율 차이, 대표성 부족 | [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) |
| 개인정보·지식재산 | 학습 데이터(Training Data)의 개인정보, 출력의 저작권·기밀 노출 | [AI Data, Privacy & IP Governance](ai-data-privacy-ip-governance.md) |
| 자율성·오남용 | 과도한 권한을 가진 에이전트, 사용자의 AI 출력 과신, 의도하지 않은 용도 사용 | [Agentic AI Systems](../fundamentals/agentic-ai-systems.md), [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) |
| 외부 의존 | 외부 모델·API의 변경·중단, 공급자 사고 | [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md) |
| 법·평판 | 규제 위반, 설명 요구 불응, 사회적 비판 | [AI Regulation Landscape](ai-regulation-landscape.md) |

**분석 방법**

| 방법 | 설명 | 한계 |
|------|------|------|
| 정성 평가 | 영향·가능성을 등급(높음·중간·낮음)으로 판단하고 근거를 서술 | 평가자 간 편차, 근거 기록이 중요 |
| 반정량 점수화 | 등급을 점수로 바꾸어 순위화([Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)) | 점수가 정밀한 확률처럼 오인되기 쉬움 |
| 정량 평가 | 손실 사건의 빈도와 규모를 수치로 추정 | AI는 사건 빈도 자료가 부족해 추정 불확실성이 큼 |
| 시험 기반 평가 | 레드팀(Red Teaming)·보안 시험·성능 평가로 실제 약점 확인([AI Security Testing](../ai-security-assessment/ai-security-testing.md)) | 시험 조건 밖의 동작은 알 수 없음, 결과는 조건과 함께 기록 |

- AI는 사고 이력 자료가 적고 모델·데이터·사용 맥락이 빠르게 바뀌므로, 정량 수치는 **불확실성의 범위와 가정**을 함께 적어야 한다. 점수 하나로 위험이 해결된 것처럼 보고하지 않는다.
- 시험에서 문제가 안 나왔다는 사실은 위험이 없다는 증거가 아니다. 시험한 입력·조건·모델 버전 안에서의 결과다.
- 보안 위협의 평가는 [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md)을, 점검 결과의 우선순위는 [AI Assessment Report 3.7 완화 우선순위와 검증](../ai-security-assessment/ai-assessment-report.md#37-완화-우선순위와-검증)을 쓴다.
- 위험 항목을 정리한 **위험 등록부**에는 사용 사례, 위험 설명, 원인과 영향, 영향 대상, 현재 통제, 가능성·영향 평가, 처리 결정, 위험 소유자(Risk Owner), 재평가 기한을 둔다([5.1](#51-위험-등록부-항목-예)).

### 3.3 영향 평가 제도의 구분

이름이 비슷한 세 제도가 자주 혼동된다. **법적 의무인지, 누가 의무를 지는지, 무엇을 평가하는지**가 서로 다르다.

| 구분 | *ISO/IEC 42005* | EU AI Act의 기본권 영향 평가(FRIA) | GDPR의 개인정보 영향 평가(DPIA) |
|------|----------------|-----------------------------------|-------------------------------|
| 성격 | 국제표준(AI 시스템 영향 평가 지침). 표준 자체는 자발적 적용 | EU 법의 의무. 적용 대상이 한정됨 | EU 법의 의무. 적용 조건이 있음 |
| 평가 대상 | AI 시스템이 개인·집단·사회에 미치는 영향 | 고위험 AI 시스템(High-risk AI System) 사용이 기본권에 미치는 영향 | 개인정보 처리가 정보주체(Data Subject)의 권리·자유에 미치는 위험 |
| 의무 주체 | 없음(자발적 적용) | 일정한 고위험 AI 시스템을 쓰는 특정 배포자(공법상 기관(Bodies Governed by Public Law), 공공서비스를 제공하는 민간 기관, 그리고 자연인의 신용도 평가(Creditworthiness Evaluation)·신용점수 산정(금융사기 탐지 목적 제외)이나 생명·건강보험의 위험 평가·가격 산정에 쓰는 시스템의 배포자. 핵심 인프라(Critical Infrastructure) 영역의 고위험 AI 시스템은 이 의무에서 제외)이며 모든 고위험 AI 배포자에게 일률적으로 적용되지는 않음 | 개인정보 처리의 목적과 수단을 정하는 컨트롤러 |
| 시점 | 수명주기 전반(조직이 정함) | 해당 시스템을 사용하기 전 | 높은 위험이 예상되는 처리를 시작하기 전 |
| 관계 | 법적 의무를 대체하지 않음 | 이미 수행한 DPIA의 관련 내용을 교차 참조할 수 있게 해 중복을 줄임 | AI 사용에 개인정보 처리가 포함될 때 별도로 필요할 수 있음 |

- 세 제도는 **서로 대체하지 않는다.** *ISO/IEC 42005*에 따라 영향 평가를 했다고 FRIA나 DPIA의 법적 의무가 충족된다고 단정할 수 없으며, 법이 요구하는 평가의 범위·형식·제출 요건은 해당 법을 따로 확인한다.
- 대한민국 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」은 고영향 인공지능 사업자에게 사람의 기본권에 미치는 영향을 평가하도록 **노력**하는 책무를 두는 구조이며, EU의 FRIA와 의무 수준·적용 대상이 같다고 보지 않는다. 한국 개인정보 보호법의 개인정보 영향평가는 공공기관이 일정 기준의 개인정보파일을 운용할 때 지정 평가기관에 의뢰해 수행하고 결과를 개인정보 보호 감독기관에 제출하는 별도 제도로, 적용 대상과 절차가 GDPR의 DPIA와 달라 같은 제도로 일반화하지 않는다 → [AI Regulation Landscape](ai-regulation-landscape.md).
- *ISO/IEC 42005*의 자발성은 표준 자체의 성격이다. 계약·조달 요건이나 별도 법령이 준수를 요구하면 해당 조직에는 사실상 또는 법적 의무가 될 수 있다.
- 영향 평가의 구성 예는 [5.2](#52-영향-평가-보고서-구성-예)에 둔다.
- 자격 있는 평가자, 영향받는 사람의 의견 수렴 방법, 결과의 공개 범위는 조직과 관할에 따라 다르다. 영향 평가는 개발팀만의 산출물이 아니라 **영향받는 사람의 관점을 반영하는 활동**이어야 한다.

### 3.4 위험 처리와 수용

| 처리 방법 | 뜻 | AI에서의 예 | 유의점 |
|----------|----|-----------|--------|
| 완화(Mitigate) | 가능성이나 영향을 줄이는 통제 추가 | 사람 검토 추가, 입력·출력 필터, 접근 통제(Access Control), 시험 강화 | 통제의 한계와 잔여 위험을 기록 |
| 회피(Avoid) | 위험한 용도를 쓰지 않음 | 법이 금지하는 용도, 감당 못 할 위험의 사용 사례 중단 | 대안과 사업 영향 검토 |
| 전가(Transfer) | 위험의 책임이나 경제적 부담을 계약·보험으로 다른 주체와 나누거나 넘김 | 계약상 책임 분담, 보험 | 계약·보험은 당사자 간 경제적 부담을 나누거나 보전할 수 있으나, 법령이 직접 부과한 의무와 규제기관·정보주체 등 제3자에 대한 법적 책임을 계약만으로 이전·소멸시킬 수 없음. 법령이 허용하는 범위의 업무 분담·구상은 가능([AI Regulation Landscape 3.7 의무와 업무의 구분](ai-regulation-landscape.md#37-의무와-업무의-구분)) |
| 수용(Accept) | 남은 위험을 알고 감수 | 낮은 잔여 위험을 승인 | 권한 있는 위험 소유자가 기록으로 승인 |

- 처리 후에도 **잔여 위험(Residual Risk)** 이 남는다. 잔여 위험의 수용은 사용 사례 담당자가 임의로 하지 않고, 정책이 정한 권한자(위험 소유자)가 근거와 함께 승인한다. 높은 등급일수록 더 높은 직급이나 별도 위원회의 승인을 요구하는 구조가 일반적이다 → [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md).
- **수용할 수 없는 위험**이 있어야 한다. 위험 허용 수준을 넘는 사용 사례는 통제를 더하거나 중단한다. 어떤 위험도 수용할 수 있는 절차는 거버넌스가 아니다.
- 처리 결정은 완화 조치의 **담당자·기한·검증 방법**과 함께 기록한다. 검증하지 않은 완화는 효과를 가정한 것일 뿐이다.
- 법이 요구하는 조치(예: 금지된 용도의 중단)는 위험 허용 수준과 무관하게 적용된다.

### 3.5 재평가 계기

AI 시스템은 같은 코드라도 모델·데이터·사용 방식이 바뀌면 위험이 달라진다. 정기 검토 외에 **변경 계기를 미리 정해 두고** 그 계기가 발생하면 재평가한다.

| 계기 | 예 | 확인할 것 |
|------|----|---------|
| 모델 변경 | 모델 교체·버전 변경·미세 조정(Fine-tuning), 외부 모델의 갱신 | 성능·보안·편향 시험 재실행, 등급 재분류 |
| 데이터 변경 | 학습·참조 데이터의 출처·범위 변경 | 개인정보·지식재산·품질 |
| 용도·사용자 변경 | 새 업무·새 고객군·새 지역에 사용 | 법적 분류·영향 대상·등급 |
| 자율성·권한 변경 | 사람 승인 단계 축소, 도구·API 권한 확대 | 영향 범위와 감독 수준 |
| 성능·행동 이상 | 드리프트(Drift), 오류율 증가, 이상 출력 | 원인 분석, 임시 제한 |
| 사고·민원 | 보안 사고(Security Incident), 차별 민원, 규제기관 문의 | 위험 목록 갱신, 재발 방지 |
| 법·표준 변경 | 새 규제, 지침 개정 | 요구와 통제의 차이 분석 |
| 외부 공급자 변경 | 공급자 정책·약관·서비스 종료 | 대체와 계약 검토 |

- 계기가 발생했을 때 **누가 감지하고 누가 재평가를 시작하는지**를 정한다. 사용 사례 목록의 담당자와 변경 관리(Change Management) 절차에 연결하지 않으면 계기가 있어도 재평가가 일어나지 않는다.
- 외부 모델은 공급자가 알리지 않고 바꿀 수 있어 변경 감지가 어렵다. 이는 계약의 변경 통지 조항과 지속적 모니터링(Continuous Monitoring)으로 보완한다 → [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md).

### 3.6 등급과 통제의 연결

등급은 그 자체로는 결과가 없다. **등급이 요구하는 통제와 승인 수준이 정책에 연결**되어야 한다. 아래는 설명용 예다.

| 요구 | 낮은 등급 | 중간 등급 | 높은 등급 |
|------|----------|----------|----------|
| 사용 승인 | 담당 부서 승인 | 보안·법무 검토 후 승인 | 위원회 승인, 경영진 보고 |
| 위험 평가 | 간이 점검 | 사용 사례별 평가 | 상세 평가 + 독립 검토 |
| 영향 평가 | 보통 불필요 | 필요 여부 판단 | 수행 및 이해관계자 의견 반영 |
| 시험 | 기본 기능 점검 | 보안·성능 시험 | 레드팀 포함, 시험 결과 기록 |
| 사람의 감독 | 사후 확인 | 중요 결정에 사람 검토 | 사람 승인 필수, 중지 권한 |
| 재평가 | 정기 | 정기 + 변경 시 | 정기 단축 + 모든 변경 시 |

- 위 표는 **예시이며 조직마다 다르다.** 통제의 구체적 내용은 [AI Security Assessment](../ai-security-assessment/README.md), [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md)에서 채운다.
- 사람의 감독 수준 설계는 [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md)에서 다룬다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 모델 단위로만 평가 | 같은 모델의 고위험 용도가 낮은 위험으로 분류됨 | 사용 사례 단위로 평가하고 용도 변경 시 재평가 |
| 위험 평가만 하고 영향 평가는 하지 않음 | 조직 위험은 낮아도 영향받는 사람의 피해를 놓침 | 영향 대상을 식별하고 해당 시 영향 평가 수행 |
| 영향 평가 제도를 같은 것으로 취급 | 법적 의무 충족을 잘못 판단 | 제도별 의무 주체·대상·시점을 구분하고 법은 원문 확인 |
| 내부 등급을 법적 분류와 같게 취급 | 낮은 내부 등급인데 법이 별도 의무를 부과 | 법적 분류를 별도 열로 기록 |
| 점수를 정밀한 확률처럼 보고 | 불확실성이 가려져 잘못된 우선순위 | 가정·범위·시험 조건을 함께 기록 |
| 시험 통과를 위험 없음으로 해석 | 시험 밖의 입력·모델 버전에서 사고 | 시험 범위와 한계를 보고서에 명시 |
| 잔여 위험을 담당자가 임의로 수용 | 책임 없는 위험 수용(Risk Acceptance) | 등급별 수용 권한과 기록 |
| 재평가 계기를 정하지 않음 | 모델·데이터 변경 후 평가가 낡음 | 변경 관리와 연결, 외부 모델 변경 통지·모니터링 |
| 외부 모델에 대한 계약 책임 이전을 위험 해소로 봄 | 사고 시 법적·대외 책임은 남음 | 이전은 일부 위험의 분담일 뿐임을 문서화 |

**어디에 쓰이는가**

- 사용 사례 승인: 등급에 따라 승인 경로와 필요한 통제가 정해진다 → [AI Governance Fundamentals 3.2 AI 사용 사례 목록](ai-governance-fundamentals.md#32-ai-사용-사례-목록).
- 법 대응: 법적 분류와 영향 평가 의무 판단의 입력이 된다 → [AI Regulation Landscape](ai-regulation-landscape.md).
- 점검 계획: 등급에 따라 시험 범위·깊이를 정한다 → [AI Security Assessment](../ai-security-assessment/README.md).
- 일반 위험 관리와 통합: 위험 등록부를 전사 위험 관리에 연결한다 → [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 위험 등록부 항목 예

| 항목 | 내용 예(가상) |
|------|------------|
| 사용 사례 | 고객 문의 분류·답변 초안 생성 도우미 |
| 위험 설명 | 상담 이력이 외부 모델 서비스에 전달되어 개인정보가 노출될 수 있음 |
| 원인·영향 | 입력 필터 없음, 외부 서비스의 보존 정책 불명확 / 개인정보 유출, 규제 대응 |
| 영향 대상 | 고객 |
| 현재 통제 | 접근 통제, 계약상 비학습 조항(실제 이행은 미확인) |
| 평가 | 가능성·영향 등급과 근거, 시험 조건 |
| 처리 결정 | 완화: 입력 마스킹 도입, 보존 설정 확인 / 담당·기한 |
| 잔여 위험 | 마스킹 누락 가능성, 승인자·승인 기록 |
| 재평가 계기 | 공급자 약관 변경, 모델 교체 |

### 5.2 영향 평가 보고서 구성 예

| 구성 | 내용 |
|------|------|
| 시스템 기술 | 목적, 입력·출력, 모델·데이터 개요, 사용 맥락 |
| 영향 대상 식별 | 직접 사용자, 영향받는 사람, 취약한 집단 |
| 영향 식별 | 긍정·부정 영향, 가능성, 심각도, 되돌릴 수 있는지 |
| 완화 조치 | 설계·운영 통제, 사람 감독, 이의 제기·구제 경로 |
| 잔여 영향과 승인 | 남은 영향, 수용 승인자 |
| 모니터링 | 지표, 재평가 계기, 담당 |

- 위 구성은 이 지식베이스가 정리한 예이며 *ISO/IEC 42005*나 법이 정한 서식이 아니다. 법이 요구하는 평가는 해당 법이 정한 항목을 따른다.

### 5.3 점검 질문

| 영역 | 질문 |
|------|------|
| 단위 | 평가가 모델이 아니라 사용 사례 단위로 이루어지는가? |
| 등급 | 등급 기준(고려 요소·경계)이 문서화되어 있고, 법적 분류가 따로 기록되는가? |
| 위험 | 위험 등록부에 원인·영향·영향 대상·통제·소유자가 있는가? |
| 불확실성 | 점수나 정량 추정에 가정과 시험 조건이 함께 적혀 있는가? |
| 영향 | 영향 평가 대상 여부를 판단한 기록이 있고, 영향받는 사람의 관점이 반영되는가? |
| 제도 구분 | FRIA·DPIA·*ISO/IEC 42005* 기반 평가를 서로 대체하는 것으로 기록하지 않았는가? |
| 처리 | 완화 조치의 담당·기한·검증이 있는가? |
| 수용 | 잔여 위험 수용이 정책이 정한 권한자의 승인으로 기록되는가? |
| 재평가 | 계기가 정의되고 변경 관리와 연결되어 있으며 외부 모델 변경 감지 방법이 있는가? |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI RMF 1.0* | 위험의 정의, Map·Measure·Manage의 활동 |
| *ISO/IEC 23894* | AI 위험 관리 지침(명칭·역할만 인용) |
| *ISO/IEC 42001* | 위험 평가·처리와 영향 평가를 관리체계에 포함(명칭·역할만 인용) |
| *ISO/IEC 42005* | AI 시스템 영향 평가 지침(명칭·역할만 인용) |
| EU AI Act, GDPR | FRIA·DPIA의 법적 근거(조항 번호는 원문 확인) |

## 관련 문서

- 상위: [AI Governance & Risk](README.md)
- 이전: [AI Regulation Landscape](ai-regulation-landscape.md)
- 다음: [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md)
- 일반 위험 관리: [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md), [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md)
- 위협·점검: [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md), [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md)
- 사용 사례 목록: [AI Governance Fundamentals](ai-governance-fundamentals.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | 위험의 정의, 사회기술적(Socio-technical) 위험, Map·Measure·Manage |
| *ISO/IEC 23894*, *ISO/IEC 42001*, *ISO/IEC 42005* | AI 위험 관리·관리체계·영향 평가 지침의 역할(유료 표준은 명칭·역할만) |
| Regulation (EU) 2024/1689 (EU AI Act) | 기본권 영향 평가의 적용 대상 구조 |
| Regulation (EU) 2016/679 (GDPR) | 개인정보 영향 평가의 의무 주체와 조건 |
| 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」 | 고영향 인공지능 영향 평가 노력 책무의 구조 |

- 고려 요소 표, 평가 흐름, 분석 방법 표, 처리·재평가 표, 등급과 통제 예, 위험 등록부·영향 평가 보고서 구성 예는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 법 조항 번호와 표준 조항은 옮기지 않았다.
