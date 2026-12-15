# AI Security Fundamentals (AI 보안 기초)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, RMF=Risk Management Framework

AI(Artificial Intelligence) 시스템이 **무엇으로 이뤄지고, 어떻게 만들어져 운영되며, 어디가 공격받을 수 있고, 보안과 안전을 어떻게 구분하는가**를 다루는 하위 영역이다.
AI 보안의 나머지 하위 영역(LLM·ML·인프라·거버넌스·점검)은 모두 이 기초 위에 선다. 모델이 데이터로 학습한 확률적 동작을 하고, 생성형 모델(Generative Model)은 지시와 데이터를 같은 입력으로 받으며, 에이전트는 도구를 직접 실행하기 때문에, 같은 보안 원칙이라도 **무엇을 보호 대상과 경계로 보는가**가 달라진다.
중심 질문은 **AI 시스템의 구성 요소는 무엇이고, 각 요소에서 무엇이 잘못될 수 있으며, 그 가운데 보안으로 다룰 것은 무엇인가**다.

> 위협 모델링(Threat Modeling)·제로 트러스트(Zero Trust)·접근 통제(Access Control)·데이터 분류(Data Classification) 같은 일반 보안 개념은 [Security Fundamentals](../../security-fundamentals/README.md)에 있다. 이 하위 영역은 그 개념이 **AI 시스템에 어떻게 적용되고 어디서 달라지는가**를 다룬다. 개별 공격과 방어의 상세는 [LLM Security](../llm-security/README.md)와 [ML Security](../ml-security/README.md)로 넘긴다.

---

## 1. AI 보안 기초 지도

### 1.1 구성하고 → 운영하고 → 평가하고 → 위협을 본다

| 활동 | 질문 | 대표 주제 | 문서 |
|------|------|-----------|:---:|
| 개념 (Concepts) | AI·ML(Machine Learning)·딥러닝(Deep Learning)은 무엇이 다르고 어떻게 학습하는가? | AI 유형, 학습 방식, 신경망(Neural Network), 학습과 추론(Inference)의 구분 | [01](ai-ml-fundamentals.md) |
| 생성형 모델 (GenAI & LLM) | 언어 모델(Language Model)은 어떻게 입력을 받아 출력을 만드는가? | 토큰, 임베딩, 컨텍스트 윈도우, 프롬프트, RAG(Retrieval-Augmented Generation), 벡터 데이터베이스(Vector Database), 미세 조정(Fine-tuning) | [02](generative-ai-llm-fundamentals.md) |
| 에이전트 (Agents) | 모델이 도구를 쓰고 스스로 행동하면 무엇이 달라지는가? | 도구 호출(Tool Calling), 메모리, 세션, 에이전트 간 협력, 자율성 수준 | [03](agentic-ai-systems.md) |
| 시스템과 수명주기 (System & Lifecycle) | 데이터에서 서비스까지 어떤 단계를 거치는가? | 데이터 수명주기(Data Lifecycle), 학습·배포·운영, 드리프트(Drift), AI 하드웨어 | [04](ai-system-architecture-lifecycle.md) |
| 신뢰성과 평가 (Reliability & Evaluation) | 모델 출력을 얼마나 믿을 수 있고 어떻게 재는가? | 환각(Hallucination), 비결정성(Non-determinism), 불확실성(Uncertainty), 지표·벤치마크, 사람 개입(HITL:Human-in-the-Loop) | [05](ai-reliability-evaluation.md) |
| 위협 (Threats) | 어디가 공격 표면(Attack Surface)이고 어떤 틀로 위협을 정리하는가? | 공격 표면, 위협 모델, 적대적 위협 분류, 위협 프레임워크, 제로 트러스트 | [06](ai-attack-surface-threat-model.md) |
| 보안과 안전 (Security & Safety) | 보안과 안전은 무엇이 다르고 통제는 어떻게 나뉘는가? | Responsible AI 원칙, 가드레일(Guardrail), 모델 검증, 환경 격리 | [07](ai-security-vs-safety.md) |

- 일곱 활동은 이 지식베이스가 문서 배치를 위해 나눈 관점이며 특정 표준의 공식 단계가 아니다. 개념(01~03)이 구성 요소를 정하고, 시스템과 수명주기(04)가 그 구성 요소의 위치를 정하며, 신뢰성(05)과 위협(06)·보안과 안전(07)이 "무엇이 잘못될 수 있는가"를 나눠 본다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["데이터<br>수집·정제·레이블"] --> T["학습<br>모델 만들기"]
    T --> M["모델<br>가중치·설정"]
    M --> S["서빙<br>추론 API"]
    S --> A["애플리케이션<br>RAG·에이전트"]
    A --> U["사용자·외부 시스템"]
    K["지식 저장소<br>벡터 DB·문서"] --> A
    A --> X["도구<br>API·코드 실행"]
```

텍스트 설명: 데이터로 모델을 학습하고, 만들어진 모델(가중치(Weight)와 설정)을 서빙 계층의 추론 API(Application Programming Interface)로 제공한다. 애플리케이션은 모델 호출에 지식 저장소(RAG)와 외부 도구(에이전트)를 덧붙여 사용자와 외부 시스템에 서비스한다. 이 그림은 설명용 모델이며 모든 AI 시스템이 이 구성을 모두 갖는 것은 아니다. 각 칸이 보호 대상이자 공격 표면이 된다.

### 1.2 AI에서 달라지는 것

아래 비교는 일반적인 경향이며, 모델 종류와 구성에 따라 달라진다.

| 일반 소프트웨어 | AI 시스템에서 | 보안에 미치는 영향 |
|---------------|-------------|------------------|
| 동작이 코드로 정해지고 같은 입력에 같은 출력 | 동작이 학습 데이터(Training Data)에서 나오고, 생성형 모델은 샘플링 온도(Sampling Temperature) 같은 생성 설정에 따라 같은 입력에도 출력이 달라질 수 있음(재현성(Reproducibility)은 모델·디코딩 설정·실행 환경에 따라 다름) | 시험·재현·회귀 확인(Regression Testing)이 어렵고, "한 번 통과"가 안전을 뜻하지 않음 → [05](#2-문서-목록) |
| 코드와 데이터의 구분이 명확 | 언어 모델은 지시와 처리 대상 데이터를 같은 토큰 문맥에서 처리함(입력 형식에 역할 구분이 있어도 마찬가지) | 신뢰할 수 없는 입력에 포함된 지시가 동작에 영향을 줄 수 있음(프롬프트 인젝션(Prompt Injection)의 배경) → [LLM Security](../llm-security/README.md) |
| 공급망(Supply Chain)은 라이브러리·패키지 | 데이터셋, 사전 학습 모델(Pre-trained Model), 가중치 파일, 플러그인·도구가 추가 공급망 | 출처와 무결성(Integrity) 확인 범위가 넓어짐 → [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 결함은 패치로 고침 | 모델 동작의 결함은 데이터 관리·모델 평가·재학습(Retraining)·가드레일·입력·출력 검증·도구 권한 제한 같은 여러 층을 조합해 줄이며, 개별 기법이 모든 위험을 제거하지 않고 재학습이 모든 문제의 해결책도 아님 | 방어를 한 층에 의존하지 않음 |
| 성능 저하는 장애나 버그의 결과 | 입력 데이터의 분포가 바뀌거나(데이터 드리프트(Data Drift)) 입력과 정답의 관계가 바뀌면(개념 드리프트(Concept Drift)) 공격이 없어도 성능이 떨어질 수 있음(모든 변화가 저하를 일으키는 것은 아님) | 운영 감시에 품질 지표를 포함 → [04](#2-문서-목록) |
| 오류는 예외나 실패로 드러남 | 그럴듯하지만 틀린 출력(환각)이 정상 응답처럼 보임 | 출력을 사실·안전·권한 면에서 따로 검증 |
| 행동은 사람이 호출한 기능 범위 | 에이전트는 모델이 고른 도구를 직접 실행 | 권한·승인·격리를 도구 단위로 설계 → [03](#2-문서-목록) |

### 1.3 보안(Security)과 안전(Safety)

두 말은 겹치지만 **누구의 어떤 위험을 다루는가**가 다르다. 아래 구분은 이 지식베이스의 설명 모델이며 자료마다 경계를 다르게 그을 수 있다.

| 구분 | 주로 다루는 질문 | 예 |
|------|---------------|----|
| 보안 | 악의적인 행위자가 시스템·데이터·모델을 침해·악용하는가? | 입력 조작, 데이터·모델 훼손, 모델·데이터 유출 |
| 안전 | 악의가 없어도 시스템이 해로운 결과를 내는가? | 유해한 조언, 편향된 판단, 위험한 자율 행동 |
| 겹치는 곳 | 공격이 안전 문제를 일으키거나, 보안 침해가 안전 사고로 이어지거나, 안전 통제가 보안 통제(Security Control) 역할을 함 | 유해 출력을 유도하는 우회 입력, 오염된 데이터로 만들어진 위험한 판단 모델, 출력 필터 |

- 두 영역은 서로 배타적이지 않고 중첩될 수 있다. 악의적 공격 없이도 부정확한 판단이나 부적절한 자동화로 안전 문제가 생길 수 있고, 악의적 공격이 안전 사고로 이어질 수도 있다. 표준과 프레임워크마다 범위와 용어가 다르다.
- 같은 통제(출력 필터, 가드레일)가 두 목적에 모두 쓰일 수 있다. 어느 목적의 통제인지, 어떤 위협에 대한 효과인지를 구분해 쓴다 → [07](#2-문서-목록)
- *NIST AI RMF 1.0*은 안전(Safe)과 보안·복원력(Secure and Resilient)을 서로 구분되는 신뢰성 특성(Trustworthiness Characteristics)으로 제시한다. 한 쪽의 통제가 다른 쪽을 자동으로 만족시키지 않는다.

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 위협 모델링 | [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) | AI 구성 요소별 자산·신뢰 경계(Trust Boundary)·위협 분류 |
| 제로 트러스트 | [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md) | 모델·에이전트·도구 호출에 대한 신뢰 최소화 |
| 데이터 분류·수명주기 | [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md) | 학습 데이터의 수집·정제·레이블·출처와 개인정보 보호 기법 |
| 접근 통제 | [Access Control](../../security-fundamentals/access-control/README.md) | 모델·데이터·도구·벡터 저장소(Vector Store)에 대한 권한 |
| 보안 개발 | [Secure Development](../../security-fundamentals/secure-development/README.md) | 모델·프롬프트·파이프라인의 개발 보안 |
| 격리·분리 | [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md) | AI 실행 환경의 격리 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 AI 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [LLM Security](../llm-security/README.md) | 02·03의 구조 위에서 LLM 애플리케이션의 위협 카탈로그와 방어 |
| [ML Security](../ml-security/README.md) | 01·04의 학습·수명주기 위에서 포이즈닝·회피·모델 추출(Model Extraction) 같은 ML 고유 공격 |
| [AI Infrastructure Security](../ai-infrastructure-security/README.md) | 04의 하드웨어·서빙 구성 요소의 보안 |
| [AI Governance & Risk](../ai-governance/README.md) | 07의 Responsible AI 원칙과 위험 관리(Risk Management) 체계 |
| [AI Security Assessment](../ai-security-assessment/README.md) | 06의 위협 모델과 프레임워크를 점검 항목으로 사용 |
| [Telecom AI Security](../telecom-ai-security/README.md) | 통신망에서의 AI 적용 사례 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [AI & ML Fundamentals](ai-ml-fundamentals.md) | AI 유형·발전 과정·생태계, 머신러닝 학습 방식(지도·비지도·강화(Supervised·Unsupervised·Reinforcement)), 딥러닝과 진화적 계산(Evolutionary Computation), 신경망(CNN:Convolutional Neural Network·RNN:Recurrent Neural Network·트랜스포머)의 개념, 학습과 추론의 구분, 보안 관점의 시사점 | 핵심 |
| 02 | [Generative AI & LLM Fundamentals](generative-ai-llm-fundamentals.md) | 생성형 모델·언어 모델(LLM:Large Language Model)·멀티모달 모델, 자연어 처리(NLP:Natural Language Processing) 구성 요소, 토큰과 토큰 관리, 임베딩과 컨텍스트 윈도우, 프롬프트 설계(Prompt Engineering) 개념, RAG와 벡터 데이터베이스, 미세 조정 기법(LoRA:Low-Rank Adaptation·PEFT:Parameter-Efficient Fine-Tuning), 구조에서 오는 보안 경계 | 핵심 |
| 03 | [Agentic AI Systems](agentic-ai-systems.md) | 자율 시스템(Autonomous System)과 에이전트, 도구 호출, 메모리·세션 지속, 에이전트 간 통신, 자율성 수준과 사람 개입, 권한·격리 설계의 출발점 | 확장 |
| 04 | [AI System Architecture & Lifecycle](ai-system-architecture-lifecycle.md) | AI 시스템 아키텍처, 데이터 유형·수명주기·품질·출처, 학습·배포·운영 단계, 드리프트, AI 하드웨어 인프라(GPU:Graphics Processing Unit·TPU:Tensor Processing Unit·메모리, 그리고 CPU·NPU·스토리지·가속기(Accelerator) 간 연결), 단계별 보안 고려 | 핵심 |
| 05 | [AI Reliability & Evaluation](ai-reliability-evaluation.md) | 신뢰성 한계(환각·비결정성·불확실성), 수명주기 성능 저하(드리프트·모델 붕괴(Model Collapse)), 평가 지표와 벤치마크, 사람 개입(HITL)과 자동 실행, 평가의 한계 | 확장 |
| 06 | [AI Attack Surface & Threat Model](ai-attack-surface-threat-model.md) | AI 공격 표면, 구성 요소별 위협 모델, 적대적 위협 개관(프롬프트 인젝션·정책 우회(Jailbreak)·회피·데이터 유출·모델 반전(Model Inversion)·데이터 포이즈닝(Data Poisoning)을 공격 목표와 보안 속성별로 구분), 위협 프레임워크(OWASP·NIST·MITRE ATLAS)의 역할 구분, AI에서의 제로 트러스트 | 핵심 |
| 07 | [AI Security vs Safety](ai-security-vs-safety.md) | 보안과 안전의 구분, Responsible AI 원칙(투명성(Transparency)·설명 가능성(Explainability)·공정성(Fairness)·편향 인식), LLM 가드레일 개념, 모델 검증 기법, AI 환경 격리 개관, 통제 목적별 정리 | 핵심 |

- **핵심 과정(01·02·04·06·07)**: 구성 요소를 알고(01·02), 시스템과 수명주기에서의 위치를 보고(04), 위협과 통제의 틀을 갖춘다(06·07).
- **확장 과정(03·05)**: 에이전트를 쓰는 조직은 03을, 모델 출력의 품질과 평가를 책임지는 조직은 05를 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 프롬프트 인젝션·RAG·에이전트 위협 | 02·03은 구조와 경계, 위협의 상세와 방어는 [LLM Security](../llm-security/README.md) |
| 포이즈닝·회피·모델 추출 | 06은 개관과 분류, 공격 원리와 방어는 [ML Security](../ml-security/README.md) |
| 개인정보 보호 기법 | 04는 학습 데이터 맥락의 위치와 한계, 기법 자체는 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md) |
| GPU·서빙·공급망 | 04는 구성 요소 소개, 보안 통제는 [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 위협 모델링 방법 | 06은 AI 대상 적용, 방법론은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) |
| Responsible AI·규제 | 07은 원칙과 구분, 위험 관리 체계·규제는 [AI Governance & Risk](../ai-governance/README.md) |
| 평가와 점검 | 05는 모델 성능·신뢰성 평가, 보안 점검·레드팀(Red Teaming)은 [AI Security Assessment](../ai-security-assessment/README.md) |

### 주제별 주 문서

여러 문서에 걸치기 쉬운 주제는 아래 주 문서에서 설명하고, 다른 문서는 해당 문서 관점에서 필요한 범위만 쓴다.

| 주제 | 주 문서 | 다른 문서에서 다룰 범위 |
|------|:---:|-----------------------|
| 학습·추론·모델 기본 개념 | [01](ai-ml-fundamentals.md) | 02는 생성형 모델 고유 특성만 |
| 트랜스포머·LLM·토큰 | [02](generative-ai-llm-fundamentals.md) | 03은 에이전트에서의 활용만 |
| 도구 호출·메모리·계획 | [03](agentic-ai-systems.md) | 06은 공격 경로로만 |
| 데이터·모델·인프라 수명주기 | [04](ai-system-architecture-lifecycle.md) | 06은 공격 대상 자산으로만 |
| 정확성·평가·드리프트 | [05](ai-reliability-evaluation.md) | 04는 운영 단계 관리 절차로만 |
| 프롬프트 인젝션·포이즈닝·모델 반전의 분류 | [06](ai-attack-surface-threat-model.md) | 02는 작동 원리만, 상세 방어는 LLM·ML Security |
| 보안과 안전의 개념 경계 | [07](ai-security-vs-safety.md) | 01·06은 개요 수준으로만 |

- 데이터 보안(수집·정제·레이블·분리·계보), 모델 공급망(사전 학습 모델·가중치·어댑터·토크나이저·직렬화 형식(Serialization Format)), AI 프라이버시(학습 데이터 노출·모델 반전·멤버십 추론(Membership Inference)), AI 인프라(가속기·분산 학습(Distributed Training)·모델 저장소(Model Registry))는 별도 문서를 만들지 않고 04와 06에 핵심을 두고 이후 [ML Security](../ml-security/README.md)·[AI Infrastructure Security](../ai-infrastructure-security/README.md)에서 깊게 다룬다.

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>AI·ML"] --> B["02<br>생성형·LLM"]
    B --> C["03<br>에이전트"]
    A --> D["04<br>시스템·수명주기"]
    B --> D
    D --> E["05<br>신뢰성·평가"]
    D --> F["06<br>공격 표면·위협 모델"]
    C --> F
    E --> G["07<br>보안과 안전"]
    F --> G
```

텍스트 설명: 01에서 02로 개념이 이어지고, 02에서 03(에이전트)로 확장된다. 01·02는 04의 시스템·수명주기 설명의 바탕이 된다. 04에서 05(신뢰성·평가)와 06(공격 표면·위협 모델)으로 나뉘고, 03도 06의 위협 모델에 들어간다. 05와 06의 결과가 07(보안과 안전의 구분과 통제)로 모인다.

### 권장 학습 우선순위

1. **무엇으로 이뤄지는가** — AI·ML과 생성형·LLM 개념 (01·02)
2. **어디에 놓이는가** — 시스템 아키텍처와 수명주기 (04)
3. **어디가 위험한가** — 공격 표면과 위협 모델 (06)
4. **무엇이 보안이고 안전인가** — 구분과 통제 (07)
5. **필요에 따라** — 에이전트(03), 신뢰성·평가(05)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| AI 위험 관리 | 지침 | *NIST AI RMF 1.0* — AI 위험 관리 프레임워크(Artificial Intelligence Risk Management Framework). 신뢰할 수 있는 AI(Trustworthy AI)의 특성을 정의하며 안전(Safe)과 보안·복원력(Secure and Resilient)을 구분해 제시 | [04](ai-system-architecture-lifecycle.md), [07](ai-security-vs-safety.md) |
| 생성형 AI 위험 | 지침 | *NIST AI 600-1* — 생성형 AI 프로파일(AI RMF의 생성형 AI 적용) | [02](generative-ai-llm-fundamentals.md), [07](ai-security-vs-safety.md) |
| 적대적 ML 분류 | 지침 | *NIST AI 100-2 E2025* — 적대적 머신러닝(Adversarial Machine Learning)의 공격·완화 분류와 용어(공격 유형·공격자 역량(Attacker Capabilities)·수명주기·완화) | [06](ai-attack-surface-threat-model.md) |
| AI 개념·용어 | 국제표준 | *ISO/IEC 22989* — AI 개념과 용어(AI 시스템 수명주기의 개념과 단계 포함). 유료 표준이므로 명칭·역할만 둔다 | [01](ai-ml-fundamentals.md), [02](generative-ai-llm-fundamentals.md), [04](ai-system-architecture-lifecycle.md) |
| AI 관리체계(Artificial Intelligence Management System) | 국제표준 | *ISO/IEC 42001* — AI 관리체계. 유료 표준이므로 명칭·역할만 둔다 | [07](ai-security-vs-safety.md) |
| AI 수명주기 프로세스 | 국제표준 | *ISO/IEC 5338* — AI 시스템 수명주기 프로세스(AI System Life Cycle Processes). 유료 표준이므로 명칭·역할만 둔다 | [04](ai-system-architecture-lifecycle.md) |
| LLM 위협 | 업계 지침 | OWASP LLM Top 10 2026 — LLM 애플리케이션 보안 위험의 분류·인식 문서. 모든 위험의 완전한 목록은 아님 | [02](generative-ai-llm-fundamentals.md), [06](ai-attack-surface-threat-model.md) |
| AI 검증 기준 | 업계 지침 | OWASP AISVS 1.01 — AI 시스템 보안 검증 표준(Artificial Intelligence Security Verification Standard) | [06](ai-attack-surface-threat-model.md), [07](ai-security-vs-safety.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATLAS — AI 시스템에 대한 공격자 전술·기법(Tactics·Techniques)·사례 지식베이스. 완전한 목록이 아님 | [06](ai-attack-surface-threat-model.md) |
| 제로 트러스트 | 지침 | *NIST SP 800-207* — 제로 트러스트 아키텍처 | [06](ai-attack-surface-threat-model.md) |

- 성격 열의 구분은 [Cloud Posture & Compliance 3. 기준 표준](../../cloud-security/posture-compliance/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 위 자료는 서로 역할이 다르다. OWASP는 위험 분류·검증 기준, MITRE ATLAS는 공격 전술·기법, NIST는 위험 관리·용어 분류, ISO/IEC는 개념·관리체계다. 한 자료가 다른 자료를 대체하지 않는다 → [AI Security 2. 기준 프레임워크](../README.md#2-기준-프레임워크-역할-구분)
- 각 프레임워크의 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다. 공통 정의는 [AI Security References](../references/README.md)에 있다.
- 모델 구조와 학습 방식 같은 AI 개념 설명은 표준이 정의한 용어와 업계에서 통용되는 용어가 다를 수 있다. 문서는 표준의 용어와 실무 용어를 구분해 쓴다.

---

## 4. 범위 경계

- **LLM 애플리케이션 위협 카탈로그(프롬프트 인젝션·RAG·에이전트 위협과 방어)** → [LLM Security](../llm-security/README.md)
- **ML 모델 고유 공격(포이즈닝·회피·모델 추출)과 방어** → [ML Security](../ml-security/README.md)
- **GPU·서빙·플랫폼·공급망의 보안 통제** → [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **위험 관리 체계·규제·영향 평가** → [AI Governance & Risk](../ai-governance/README.md)
- **보안 점검·레드팀·체크리스트** → [AI Security Assessment](../ai-security-assessment/README.md)
- **위협 모델링 방법론, 제로 트러스트, 접근 통제, 데이터 분류의 일반 개념** → [Security Fundamentals](../../security-fundamentals/README.md)
- **5G·통신망의 AI 적용** → [Telecom AI Security](../telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 AI 기초 주제 |
|------|--------------------|
| Security Fundamentals | 위협 모델링·제로 트러스트·데이터 보호 같은 일반 개념을 AI 구성 요소에 적용 → [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) |
| Cloud | 클라우드에서 운영하는 AI 플랫폼·서빙의 공동 책임(Shared Responsibility)과 데이터 보호 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 망 운영·탐지에 쓰이는 AI/ML과 O-RAN의 AI 적용 → [5G Security](../../5g-security/README.md) |
| PQC | 모델·데이터·통신 구간의 암호 사용 현황 점검 → [PQC Security](../../pqc-security/README.md) |
