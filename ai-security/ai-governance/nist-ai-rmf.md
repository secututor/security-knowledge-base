# NIST AI Risk Management Framework

> 약어: NIST=미국 국립표준기술연구소, AI=Artificial Intelligence, RMF=Risk Management Framework, ISO=국제표준화기구, IEC=국제전기기술위원회, LLM=Large Language Model, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems

*NIST AI RMF 1.0*(*NIST AI 100-1*)이 **무엇을 정하고 무엇을 정하지 않는지**, 네 가지 핵심 기능을 조직의 AI 위험 관리에 어떻게 쓰는지를 설명하는 문서다. 틀의 역할 구분은 [AI Governance & Risk 1.2 틀의 역할 구분](README.md#12-틀의-역할-구분)에 있고, 이 문서는 그중 *NIST AI RMF*와 생성형 AI(Generative AI) 프로파일을 자세히 다룬다. 사용 사례 목록·역할 같은 기초는 [AI Governance Fundamentals](ai-governance-fundamentals.md)에 있다.

## 1. 개요 (What)

*NIST AI RMF 1.0*은 AI 시스템을 설계·개발·배포·사용하는 조직이 **AI 위험을 관리하고 신뢰할 수 있는 AI(Trustworthy AI)를 만들도록 돕는 자발적(voluntary) 프레임워크**다. 특정 기술이나 산업에 한정되지 않고(용도 중립(Use-case Agnostic)), 법적 의무나 인증 기준이 아니다. 이 문서 자체가 적합성 인증 제도나 인증 요구사항을 규정하지는 않는다. 조직은 이를 바탕으로 내부 위험 관리 체계나 평가 기준을 설계해 쓴다.

비유하면 **건물 안전 관리**다. 건물 관리 규정과 책임자를 정하고(Govern), 건물의 용도와 사용자를 파악해 어디가 위험한지 찾고(Map), 점검하고 측정하고(Measure), 우선순위에 따라 조치하고 기록한다(Manage). 이를 한 번이 아니라 계속 되풀이한다.

| 질문 | 절 |
|------|:---:|
| 이 프레임워크는 무엇을 정하고 무엇을 정하지 않는가? | [2.1](#21-성격과-범위) |
| AI 위험은 일반 IT 위험과 무엇이 다른가? | [2.2](#22-ai-위험의-특성) |
| 네 가지 기능은 무엇을 하는가? | [3.1](#31-네-가지-핵심-기능) |
| 신뢰할 수 있는 AI의 특성은 무엇인가? | [3.2](#32-신뢰할-수-있는-ai의-특성) |
| 생성형 AI 프로파일은 무엇인가? | [3.3](#33-프로파일과-생성형-ai-프로파일) |
| 조직에서 어떻게 적용하는가? | [3.4](#34-조직에서의-적용) |
| 한계와 흔한 오해는? | [4](#4-보안-관점-security-relevance) |

## 2. 배경 / 원리 (Why & How)

### 2.1 성격과 범위

| 구분 | 내용 |
|------|------|
| 성격 | 자발적 위험 관리 프레임워크. 법적 의무가 아니며, 자체 적합성 인증 제도가 없음 |
| 대상 | AI 시스템의 설계·개발·배포·사용에 관여하는 모든 조직과 행위자 |
| 용도 중립 | 산업·기술·규모에 관계없이 적용할 수 있게 쓰임 |
| 특성 간 관계 | 신뢰성 특성(Trustworthiness Characteristics)에서 Valid and Reliable은 다른 특성의 기반(필요조건)으로, Accountable and Transparent는 다른 특성 전반과 관련된 것으로 제시됨 |
| 정하지 않는 것 | 위험 허용 수준(Risk Tolerance, 감수할 수 있는 위험의 한계). 법·규제, 조직 정책, 사용 맥락, 이해관계자에 따라 조직이 정함 |
| 안내하는 것 | 식별·평가된 위험을 영향·발생 가능성(Likelihood)·가용 자원 등을 고려해 우선순위화하고 처리(완화·이전·회피·수용)하며 처리 후 남는 위험(잔여 위험(Residual Risk))을 기록·관리하도록 안내 |
| 구성 | 위험의 틀을 잡는 부분(AI 위험·신뢰성 특성)과 핵심(Core: 네 기능), 그리고 프로파일 |
| 보조 자료 | 생성형 AI 프로파일(*NIST AI 600-1*), 핵심의 결과를 달성하기 위한 제안 행동(Suggested Actions)을 담은 Playbook(자발적 자료이며 체크리스트나 모든 단계를 따라야 하는 절차가 아님) |

- **인증 제도가 없다는 말**은 NIST 문서 자체에 대한 설명이다. 제3자가 이를 활용한 평가나 서비스를 만드는 것을 막는다는 뜻이 아니다.
- 이 프레임워크는 **위험 관리 활동을 정하는 틀**이지 개별 보안 통제(Security Control) 목록이 아니다. 어떤 시험·통제를 쓸지는 [AI Security Assessment](../ai-security-assessment/README.md)와 [LLM Security](../llm-security/README.md)·[ML Security](../ml-security/README.md)가 채운다.

### 2.2 AI 위험의 특성

*NIST AI RMF 1.0*은 위험을 **사건이 일어날 가능성과 그 결과의 크기를 함께 고려하는 복합 개념**으로 설명한다(단순한 곱셈 공식으로 고정하지 않는다). AI 시스템의 영향은 긍정적일 수도 부정적일 수도 있고, 부정적 위험을 평가할 때는 피해의 발생 가능성과 규모를 함께 본다. AI 위험의 특징은 다음과 같이 정리된다.

| 특성 | 설명 |
|------|------|
| 사회기술적(Socio-technical) | 기술 요소만이 아니라 사회적 맥락과 사람의 행동이 결합해 위험이 만들어짐 |
| 피해의 범위 | 개인, 조직, 생태계(사회·환경 포함)에 미치는 피해를 모두 고려 |
| 데이터·모델의 변화 | 학습 데이터(Training Data), 모델 변경, 드리프트(Drift)로 시간이 지나며 위험이 바뀜 |
| 불투명성과 재현성 | 내부 동작을 설명하기 어렵거나 결과를 재현하기 어려운 시스템이 있음 |
| 사용 맥락 의존 | 같은 모델도 쓰는 곳에 따라 위험이 다름 |

- 위의 특성이 모든 AI 시스템에 같은 정도로 나타나지는 않는다. 위험은 **사용 사례 단위로** 판단한다 → [AI Risk & Impact Assessment](ai-risk-impact-assessment.md).
- AI 위험 관리는 조직의 **전사적 위험 관리(Enterprise Risk Management)** 에 통합해 운영하도록 권고된다. 별도의 AI 위험 체계를 따로 세우기보다 기존 체계를 확장한다 → [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md).

## 3. 상세 (Details)

### 3.1 네 가지 핵심 기능

핵심(Core)은 **Govern, Map, Measure, Manage** 네 기능으로 이루어진다. Govern은 나머지 세 기능 전체에 걸쳐 작동한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    G["Govern<br>문화·정책·책임"] -.-> A
    G -.-> B
    G -.-> C
    A["Map<br>맥락·위험 식별"] --> B["Measure<br>분석·평가·추적"]
    B --> C["Manage<br>우선순위·처리"]
    C --> A
```

텍스트 설명: Govern이 Map, Measure, Manage 전체에 걸쳐 작동한다(점선). Map에서 맥락을 파악하고 위험을 식별하고, Measure에서 분석·평가하고, Manage에서 우선순위를 정해 처리한 뒤 다시 Map으로 돌아가 순환한다. 이 순환은 AI 시스템의 수명주기 내내 반복된다.

| 기능 | 하는 일 | 산출물 예 | 연결 문서 |
|------|--------|---------|---------|
| Govern(거버넌스) | 위험 관리의 문화·정책·프로세스·책임 구조를 세우고 유지. 법·규제 요구의 이해·문서화, 사람과 AI의 역할·책임 정의, 제3자 위험(Third-Party Risk) 정책 포함. 나머지 기능 모두에 걸쳐 작동 | 정책, 역할 정의, 위험 수용(Risk Acceptance) 기준, 교육 계획, 제3자 관리 절차 | [AI Governance Fundamentals](ai-governance-fundamentals.md) |
| Map(식별) | AI 시스템의 사용 맥락(목적·사용자·영향 대상·법적 환경)을 이해·문서화하고 위험을 식별·범주화. 해당 시스템의 사용 맥락에서 사람의 감독 절차를 구체화(역할·책임의 정의는 Govern). 단순한 위협 목록 작성보다 시스템·맥락·영향의 이해에 초점 | 사용 사례 기술서, 이해관계자 목록, 위험 목록 | [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md) |
| Measure(측정) | 식별된 위험을 정량·정성·혼합 방법으로 분석·평가·벤치마킹·추적. 신뢰성 특성에 대한 시험, 개발 일선 밖 내부 전문가나 독립 평가자의 참여, 운영 중 기능·행동의 모니터링(운영 후 모니터링은 Manage와 Govern에도 걸친 지속 활동) | 시험 결과, 평가 보고서, 지표, 모니터링 기록 | [AI Security Testing](../ai-security-assessment/ai-security-testing.md), [AI Red Teaming](../ai-security-assessment/ai-red-teaming.md) |
| Manage(관리) | 측정 결과를 바탕으로 영향·발생 가능성·가용 자원 등을 고려해 위험의 우선순위를 정하고 처리(완화·이전·회피·수용)하며, 사고 대응(Incident Response)·복구와 지속적 재검토·개선 | 위험 처리(Risk Treatment) 계획, 사고 대응 기록, 개선 이력 | [AI Assessment Report 3.7 완화 우선순위와 검증](../ai-security-assessment/ai-assessment-report.md#37-완화-우선순위와-검증) |

- **Govern을 먼저 또는 동시에** 세운다. 책임과 정책이 없으면 Map·Measure·Manage의 결과가 조치로 이어지지 않는다.
- 네 기능은 **순서대로 한 번 하고 끝나는 단계가 아니다.** 모델 변경, 데이터 변경, 사용 맥락 변경, 새 위협이 나오면 Map부터 다시 돈다.
- 기능 아래의 범주·하위 범주(Subcategories) 목록은 원문에 있다. 이 지식베이스는 원문을 옮기지 않고 기능의 역할과 조직 적용 방법을 해설한다.

### 3.2 신뢰할 수 있는 AI의 특성

*NIST AI RMF 1.0*은 위험 관리의 목표를 **신뢰할 수 있는 AI(Trustworthy AI)** 로 두고 다음 특성을 든다. 특성들은 서로 맞바꿔야 하는(trade-off) 경우가 있고, 사용 맥락에 따라 우선순위가 달라진다.

| 특성 | 뜻 | 보안·평가와의 연결 |
|------|----|----------------|
| 타당하고 신뢰할 수 있음(Valid and Reliable) | 의도한 용도에서 정확하고 안정적으로 동작. 다른 특성의 기반이 되는 필요조건 | 성능·견고성(Robustness) 평가 → [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |
| 안전함(Safe) | 사람의 생명·건강·재산·환경에 해를 주지 않음 | 안전 평가, 사람 감독 → [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md) |
| 보안성과 회복탄력성(Secure and Resilient) | 공격과 장애에 견디고 복구 | 적대적 공격(Adversarial Attack) 방어, 인프라 통제 → [ML Security](../ml-security/README.md), [LLM Security](../llm-security/README.md) |
| 책임성과 투명성(Accountable and Transparent) | 책임 소재가 분명하고 정보가 공개·전달됨. 다른 특성 전반과 관련됨 | 문서화, 감사 → [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) |
| 설명 가능성(Explainability)과 해석 가능성(Explainable and Interpretable) | 동작과 결과를 이해할 수 있음 | → [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) |
| 프라이버시 강화(Privacy-Enhanced) | 개인정보를 보호하는 설계 | → [AI Data, Privacy & IP Governance](ai-data-privacy-ip-governance.md) |
| 공정하며 유해한 편향이 관리됨(Fair with Harmful Bias Managed) | 형평성 증진, 유해한 편향 관리 | → [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) |

- 특성을 각각 충족했다고 신뢰성이 자동으로 확보되는 것은 아니며, 설명 가능성과 프라이버시, 예측 정확성과 설명 가능성처럼 서로 상충하는 경우가 있어 사용 맥락별 중요도를 정한다.
- 이 특성 목록은 [AI Security vs Safety 3.2 Responsible AI 원칙](../fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙)과 겹치지만 **같은 목록이 아니다.** 원칙 목록의 이름과 범위는 기관·기업마다 다르다.
- "보안성과 회복탄력성"은 신뢰할 수 있는 AI의 한 특성일 뿐, AI 보안 통제 목록을 대신하지 않는다.

### 3.3 프로파일과 생성형 AI 프로파일

**프로파일(Profile)** 은 프레임워크의 기능·범주·하위 범주를 특정 산업·사용 사례·기술 맥락에 적용해 구체화한 자료다. 크게 두 가지로 이해할 수 있다. **사용 사례 프로파일(Use-case Profile)** 은 특정 맥락에 프레임워크를 적용한 것이고, **시점 프로파일(Temporal Profile)** 은 위험 관리 활동의 현재 상태(Current Profile)와 목표 상태(Target Profile)를 기술한다. 현재와 목표를 비교해 격차를 찾는 것은 시점 프로파일의 활용 방식이며 모든 프로파일의 정의가 아니다.

- ***NIST AI 600-1***은 *NIST AI RMF 1.0*의 **생성형 AI 프로파일**이다. 생성형 AI에서 새로 생기거나 특히 두드러지는 위험을 정리하고, 이 위험을 네 기능 아래의 조치와 연결한다. *NIST AI RMF 1.0*을 대체하는 독립 프레임워크가 아니라 **보완 자료**다.
- 위험 범주의 이름과 목록은 원문을 확인한다. 이 지식베이스는 목록을 옮기지 않고, 생성형 AI의 구체적 위협은 [LLM Security](../llm-security/README.md)에서 다룬다.
- 프로파일은 NIST 외에도 조직이 직접 만들 수 있다. 예를 들어 "금융 서비스의 신용 평가 AI 프로파일"처럼 사용 사례 단위의 프로파일을 만들어 위험 등급과 요구 통제를 문서화한다.

### 3.4 조직에서의 적용

| 단계 | 할 일 | 비고 |
|------|------|------|
| 1. 거버넌스 기반 | 정책, 역할, 위험 수용 기준, 사용 사례 목록 | [AI Governance Fundamentals](ai-governance-fundamentals.md) |
| 2. 범위·맥락 파악(Map) | 사용 사례별 목적·사용자·데이터·영향 대상·법적 환경 정리 | 목록의 항목을 채움 |
| 3. 위험 식별 | 위협 모델링, 영향 평가(Impact Assessment) | [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md) |
| 4. 측정(Measure) | 시험·레드팀·지표 정의, 독립 평가 | 시험 결과는 조건과 한계를 함께 기록 |
| 5. 처리(Manage) | 위험 등급별 완화·수용 결정, 사고 대응 계획 | 수용은 권한 있는 위험 소유자(Risk Owner)가 결정 |
| 6. 순환 | 모델·데이터·용도 변경 시 재평가, 정기 검토 | 재평가 계기를 미리 정함 |
| 7. 기존 체계와 통합 | 전사적 위험 관리, 정보보안 관리체계(Information Security Management System)와 연결 | 별도 체계를 만들지 않음 |

- **위험 허용 수준은 NIST가 정해 주지 않는다.** 조직이 사업·법적 환경에 맞게 정해야 하며, 이 지식베이스도 임계값을 제시하지 않는다. 다만 *NIST AI RMF*는 식별된 위험을 영향·발생 가능성·가용 자원 등으로 우선순위화하고 처리하도록 안내한다.
- 이 절의 7단계는 *NIST AI RMF*의 기능을 조직에 적용하는 순서를 이 지식베이스가 풀어 쓴 운영 모델이다. NIST가 정한 절차나 인증 요구가 아니다.
- *NIST AI RMF 1.0*은 이 지식베이스의 기준판이다. NIST 공식 페이지는 개정이 진행 중임을 안내하고 있으므로 개정 여부와 내용은 공식 출처에서 확인한다.
- *NIST AI RMF*를 적용했다는 사실이 법적 의무의 충족을 뜻하지 않는다 → [AI Governance & Risk 1.2 틀의 역할 구분](README.md#12-틀의-역할-구분).

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| *NIST AI RMF*를 체크리스트나 인증 기준으로 오해 | 항목을 채우는 데 그치고 위험 판단이 없음 | 위험 관리 활동의 틀로 쓰고 조직의 위험 허용 수준을 따로 정함 |
| 특정 기능(예: Measure의 시험)만 수행 | 책임·정책 없이 결과가 조치로 이어지지 않음 | Govern을 먼저 또는 동시에 세움 |
| 한 번 수행하고 끝냄 | 모델·데이터 변경 후 위험이 방치됨 | 변경·재평가 계기를 정의하고 순환 |
| AI 위험 체계를 기존 위험 관리와 따로 운영 | 중복과 단절 | 전사적 위험 관리·보안 관리체계에 통합 |
| 신뢰성 특성을 모두 최대화하려 함 | 특성 간 절충을 무시해 비현실적 요구 | 사용 맥락별 우선순위와 절충을 명시 |
| "보안성과 회복탄력성"만 보안 팀의 일로 봄 | 책임성·프라이버시·공정성의 보안 연관을 놓침 | 신뢰성 특성별 담당과 보안 접점을 매핑 |
| 생성형 AI 프로파일만 보면 충분하다고 봄 | 기본 프레임워크의 거버넌스 부재 | *NIST AI 600-1*은 *NIST AI RMF 1.0*의 보완으로 사용 |
| *NIST AI RMF*와 표준 인증을 혼동 | 인증받은 것으로 오인 | 인증 가능한 관리체계는 *ISO/IEC 42001* 등 별도 체계 → [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md) |

**어디에 쓰이는가**

- 조직 AI 위험 관리: 사용 사례별 위험 평가(Risk Assessment)·처리의 공통 언어 → [AI Risk & Impact Assessment](ai-risk-impact-assessment.md).
- 보안 점검 설계: Measure의 시험·레드팀 항목을 채움 → [AI Security Assessment](../ai-security-assessment/README.md).
- 공격 분류의 연결: NIST의 적대적 머신러닝(Adversarial Machine Learning) 분류(*NIST AI 100-2 E2025*)는 *NIST AI RMF*의 구성요소가 아니라 별도의 분류·용어·완화 자료이며, *NIST AI RMF*가 적용을 의무화하거나 공식 1:1 매핑을 제공하지 않는다. 이 지식베이스는 공격 유형과 공격자 능력을 Map의 위협 식별에, Measure의 보안 시험 시나리오와 평가 항목 구성에 참고하는 보조 자료로 연결한다 → [Adversarial ML Fundamentals](../ml-security/adversarial-ml-fundamentals.md).
- Security Operations·Governance: 전사적 위험 관리와 통합 → [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 *NIST AI RMF*, *ISO/IEC 23894*, *ISO/IEC 42001*의 비교

세 자료는 서로 대체하지 않는다. 역할이 다르다. *ISO/IEC* 표준은 유료이므로 명칭과 역할만 비교한다.

| 구분 | *NIST AI RMF 1.0* | *ISO/IEC 23894* | *ISO/IEC 42001* |
|------|------------------|----------------|----------------|
| 성격 | 자발적 위험 관리 프레임워크 | 국제표준(AI 위험 관리 지침) | 국제표준(AI 관리체계 요구사항, 인증 가능) |
| 초점 | AI 위험 관리 활동(Govern·Map·Measure·Manage)과 신뢰성 특성 | AI 위험 관리 방법과 프로세스 | 조직이 AI 관리체계를 수립·운영·개선하는 요구사항 |
| 인증 | 자체 인증 제도 없음 | 인증 기준이 아님 | 독립된 인증기관(Certification Body)을 통한 인증 가능(의무 아님) |
| 쓰임 | 위험 관리 활동 설계, 프로파일, 자체 평가 | 위험 관리 프로세스 설계 참고 | 관리체계 구축·인증 |
| 공개 여부 | 공개 문서 | 유료 | 유료 |

- 한 조직이 *NIST AI RMF*로 위험 관리 활동을 설계하고 *ISO/IEC 42001*로 관리체계를 운영하는 식으로 **함께** 쓸 수 있다. 용어와 구조가 다르므로 상호 대응표를 만들어 두면 중복을 줄인다.

### 5.2 기능별 증거 예(가상)

| 기능 | 점검자가 확인할 증거 |
|------|------------------|
| Govern | 승인된 AI 정책, 역할·위험 수용 권한 문서, 사용 사례 목록, 교육 기록 |
| Map | 사용 사례별 맥락 기술서, 이해관계자·영향 대상 정리, 위협 모델 |
| Measure | 시험 계획과 결과, 독립 평가 기록, 지표와 추적 기록, 한계 기록 |
| Manage | 위험 처리 결정과 수용 승인, 사고 대응·중지 기록, 재평가 기록 |

### 5.3 점검 질문

| 영역 | 질문 |
|------|------|
| 성격 | 조직 문서가 *NIST AI RMF*를 인증 기준이나 법적 의무처럼 표현하지 않는가? |
| Govern | 정책·역할·위험 수용 기준이 있고 사용 사례 목록과 연결되어 있는가? |
| Map | 사용 사례별 맥락과 영향 대상이 기록되어 위험 식별로 이어지는가? |
| Measure | 시험·평가 방법과 한계가 기록되고 독립 검토가 있는가? |
| Manage | 위험 처리 결정과 수용 승인이 권한 있는 주체에 의해 기록되는가? |
| 순환 | 모델·데이터·용도 변경 시 재평가가 실제로 이루어지는가? |
| 통합 | 전사적 위험 관리와 보안 관리체계와 연결되어 있는가? |
| 프로파일 | 생성형 AI 사용 사례에 *NIST AI 600-1*을 보완 자료로 쓰되 거버넌스를 따로 세웠는가? |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | 이 문서의 주된 근거 |
| *NIST AI 600-1* | 생성형 AI 프로파일 |
| *NIST AI 100-2 E2025* | 적대적 머신러닝 공격 분류(Map·Measure에서의 위협 식별) |
| *ISO/IEC 23894*, *ISO/IEC 42001* | 비교 대상(명칭·역할만 인용) |
| OWASP AISVS 1.01, MITRE ATLAS | 기술 통제 검증, 공격 기법 — Measure의 시험 설계에 쓰이는 자료 |

## 관련 문서

- 상위: [AI Governance & Risk](README.md)
- 이전: [AI Governance Fundamentals](ai-governance-fundamentals.md)
- 다음: [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md)
- 위협·시험: [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), [AI Security Testing](../ai-security-assessment/ai-security-testing.md)
- 일반 위험 관리: [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md)
- Responsible AI 원칙: [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | 성격·범위, 사회기술적 위험, 네 기능, 신뢰성 특성, 프로파일, 전사적 위험 관리 통합 |
| *NIST AI 600-1* | 생성형 AI 프로파일의 역할 |
| *NIST AI 100-2 E2025* | 적대적 머신러닝 분류와의 연결 |
| *ISO/IEC 23894*, *ISO/IEC 42001* | 비교(유료 표준은 명칭·역할만) |

- 기능별 하는 일·산출물 표, 조직 적용 단계 표, 비교 표, 증거 예, 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 범주·하위 범주 원문은 옮기지 않았다.
