# ML Security (머신러닝 보안)

> 약어: ML=Machine Learning, AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, LLM=Large Language Model

머신러닝 모델 자체를 노리는 공격의 **원리와 방어**를 다루는 하위 영역이다. 학습 데이터(Training Data)를 오염시켜 모델 동작을 바꾸고(포이즈닝), 추론(Inference) 시점의 입력을 조작해 틀린 판단을 유도하고(회피), 질의 응답에서 모델이나 학습 데이터를 알아내는(추출·추론) 공격이 중심이다.
LLM 애플리케이션의 위험은 대부분 "신뢰할 수 없는 글이 지시처럼 동작하는" 데서 시작하지만, 이 하위 영역의 공격은 **데이터와 모델의 통계적 성질**을 이용한다. 분류·탐지·추천 같은 판별형(Discriminative) 모델에서 원리가 명확하게 정리되어 있고, LLM에서도 같은 원리가 변형되어 나타난다. 그래서 이 영역은 LLM 문서가 "일반 원리는 ML Security"로 링크하는 기반이 된다.
중심 질문은 **누가 데이터·모델·질의 중 무엇에 접근할 수 있고, 그 접근으로 무엇을 바꾸거나 알아낼 수 있으며, 어떤 방어가 어떤 조건에서 효과가 있는가**다.

> **구분 주의**: LLM 애플리케이션에서 이 공격들이 드러나는 모습(RAG 지식 저장소 오염(Knowledge Base Poisoning), 질의 기반 모델 복제(Query-based Model Extraction), 민감 정보 추출 등)은 [LLM Security](../llm-security/README.md)에서 다룬다. 이 영역은 모델 종류에 상관없는 일반 원리와 판별형 ML 중심의 방어를 다룬다. 서빙·저장소·공급망(Supply Chain) 인프라의 통제는 [AI Infrastructure Security](../ai-infrastructure-security/README.md), 공격 시험과 보고는 [AI Security Assessment](../ai-security-assessment/README.md)에 있다.

---

## 1. ML 보안 지도

### 1.1 ML 시스템의 어디가 공격받는가

| 위치 | 공격자가 할 수 있는 일 | 대표 공격 | 문서 |
|------|-------------------|-----------|:---:|
| 학습 데이터·레이블 | 데이터나 레이블을 넣거나 바꿈 | 데이터 포이즈닝(Data Poisoning), 백도어(Backdoor) | [02](ml-data-poisoning-backdoor.md) |
| 학습 과정·모델 | 학습 코드·업데이트·모델 파일을 바꿈 | 모델 포이즈닝(Model Poisoning), 백도어 삽입 | [02](ml-data-poisoning-backdoor.md), [05](federated-learning-security.md) |
| 추론 입력 | 모델에 입력을 보내 오판을 유도 | 회피(Evasion), 적대적 예제(Adversarial Example) | [03](evasion-attacks.md) |
| 추론 출력(질의 접근) | 질의로 출력을 모아 분석 | 모델 추출(Model Extraction), 멤버십 추론(Membership Inference), 모델 반전(Model Inversion) | [04](model-extraction-privacy-attacks.md) |
| 분산 학습(Distributed Learning) | 참여자로서 업데이트를 보냄 | 연합 학습(Federated Learning) 포이즈닝·추론 | [05](federated-learning-security.md) |

### 1.2 문서가 따르는 분류 틀

공격은 **공격자의 목표**(가용성(Availability)·무결성(Integrity)·프라이버시 침해), **공격이 일어나는 단계**(학습·배포·추론), **공격자의 지식(Adversary Knowledge)**(화이트박스(White-box)·블랙박스(Black-box)·그레이박스(Gray-box)), **공격자의 능력(Adversary Capabilities)**(학습 데이터 통제, 모델 통제, 질의 접근 등)으로 구분한다. *NIST AI 100-2 E2025*의 분류를 기본으로 하며 업계에서 통용되는 이름을 함께 쓴다. 지식(어떤 정보를 아는가)과 능력(무엇을 통제하는가)은 서로 다른 축이다. 예측형 AI(PredAI)의 주된 목표는 가용성·무결성·프라이버시이고, 생성형 AI(GenAI)에는 오용 유도(Misuse Enablement)가 추가 목표로 다뤄진다 → [AI Attack Surface & Threat Model 5.1 공격자 지식과 능력](../fundamentals/ai-attack-surface-threat-model.md#51-공격자-지식과-능력).

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["학습 데이터"] --> T["학습"]
    T --> M["모델"]
    M --> S["추론 서비스"]
    X["공격자<br>질의·입력"] --> S
    P["포이즈닝<br>02·05"] -.-> D
    P -.-> T
    E["회피<br>03"] -.-> X
    Q["추출·추론<br>04"] -.-> S
```

텍스트 설명: 학습 데이터로 모델을 학습하고, 모델이 추론 서비스로 제공된다. 포이즈닝(02·05)은 학습 데이터와 학습 과정을 노린다. 회피(03)는 추론 시점의 입력을 조작하고, 추출·추론(04)은 추론 서비스의 질의 응답을 분석한다. 점선은 공격이 닿는 지점이다. 이 그림은 설명용 모델이며 실제 시스템은 구성 요소가 더 많다.

### 1.3 LLM 보안과의 관계

| 이 영역의 원리 | LLM 애플리케이션에서 드러나는 모습 | LLM 문서 |
|-------------|------------------------------|:---:|
| 데이터 포이즈닝·백도어 | 미세 조정(Fine-tuning)·선호 데이터(Preference Data) 오염, RAG 지식 저장소 오염 | [Data & Model Poisoning](../llm-security/data-model-poisoning.md) |
| 모델 추출 | 질의를 반복해 비슷한 모델을 만드는 복제 | [Unbounded Consumption](../llm-security/unbounded-consumption.md) |
| 멤버십 추론·모델 반전·학습 데이터 추출(Training Data Extraction) | 암기한 학습 데이터·민감 정보의 노출 | [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md) |
| 회피(적대적 예제) | 필터·분류기(Classifier) 우회, 정책 우회 입력 | [Prompt Injection](../llm-security/prompt-injection.md) |

- 같은 원리라도 LLM에서는 입력이 자연어이고 출력이 길어 공격 모습과 방어가 달라진다. 이 영역은 원리와 판별형 모델 중심으로 쓰고, LLM에서의 변형은 위 문서에 연결한다.

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 위협 모델링 | [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) | 공격자의 지식·능력 가정에 따른 ML 공격 분류 |
| 암호·디지털 서명 | [Digital Signature](../../security-fundamentals/cryptography/digital-signature.md) | 모델 파일의 서명과 무결성(Integrity) 확인 |
| 개인정보 보호 기법 | [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md) | 차등 프라이버시(Differential Privacy)와 학습 데이터 보호의 한계 |
| 소프트웨어 공급망 | [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) | 학습 데이터·사전 학습 모델(Pre-trained Model)의 출처 확인 |

### 1.5 다른 AI 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [AI Security Fundamentals](../fundamentals/README.md) | 공격 표면·위협 개관·공격자 지식과 능력, 학습·추론 구조 |
| [LLM Security](../llm-security/README.md) | 이 영역의 원리를 LLM 애플리케이션에 적용한 위험 |
| [AI Infrastructure Security](../ai-infrastructure-security/README.md) | 모델 저장소(Model Registry)·서빙·가속기(Accelerator)의 통제, 모델 파일 보호 |
| [AI Security Assessment](../ai-security-assessment/README.md) | 이 영역의 공격을 시험하는 방법과 보고 |
| [Telecom AI Security](../telecom-ai-security/README.md) | 통신망 AI 모델의 포이즈닝·회피, [O-RAN AI/ML 모델 포이즈닝](../../5g-security/security-risks/09-oran-security/README.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Adversarial ML Fundamentals](adversarial-ml-fundamentals.md) | 적대적 머신러닝(Adversarial Machine Learning)의 정의, *NIST AI 100-2 E2025* 분류 틀(목표·단계·지식·능력), 공격 단계별 지도, 위협 모델 작성, 방어 원칙과 방어의 한계, OWASP ML Top 10과의 관계 | 핵심 |
| 02 | [Data Poisoning & Backdoors](ml-data-poisoning-backdoor.md) | 데이터·레이블·모델 포이즈닝의 목표(가용성 저하·표적·백도어), 트리거 기반 백도어, 공격자 능력별 조건, 탐지·정제·견고한 학습(Robust Training), 한계 | 핵심 |
| 03 | [Evasion Attacks](evasion-attacks.md) | 적대적 예제의 원리, 화이트박스·블랙박스·전이성(Transferability), 물리 세계(Physical-world)·특징 공간(Feature Space) 공격, 적대적 학습(Adversarial Training)·인증 견고성(Certified Robustness)·입력 변환(Input Transformation)·탐지와 한계 | 핵심 |
| 04 | [Model Extraction & Privacy Attacks](model-extraction-privacy-attacks.md) | 모델 추출, 멤버십 추론, 모델 반전, 속성 추론(Attribute Inference)·속성 분포 추론(Property Inference), 학습 데이터 추출, 질의 한도·출력 최소화·차등 프라이버시 | 핵심 |
| 05 | [Federated Learning Security](federated-learning-security.md) | 분산 학습 구조, 참여자 포이즈닝, 업데이트 추론, 안전 집계(Secure Aggregation)·강건한 집계(Robust Aggregation)·차등 프라이버시 | 확장 |
| 06 | [ML Security in Practice](ml-security-in-practice.md) | 방어 선택 지도, 모델 보호(워터마킹·지문), 머신 언러닝(Machine Unlearning), Web·Cloud·5G·LLM 적용, 점검 | 확장 |

- **핵심 과정(01~04)**: 분류 틀과 세 가지 공격 갈래(오염·회피·추출·추론)를 이해한다. 모든 ML 서비스에 해당한다.
- **확장 과정(05~06)**: 분산 학습을 쓰거나 실제 방어를 선택·점검하는 조직이 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다. 02~05는 공격 유형 문서 형식(개요 → 공격 대상과 원리 → 유형과 시나리오 → 영향 → 예방·탐지·시험 → 심화)을 따른다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 포이즈닝 | 02는 모델 종류에 관계없는 일반 원리와 판별형 ML, LLM 단계별 오염·RAG 오염은 [Data & Model Poisoning](../llm-security/data-model-poisoning.md) |
| 회피와 프롬프트 인젝션 | 03은 입력을 조작해 오판을 유도하는 일반 원리, 신뢰할 수 없는 글이 지시로 동작하는 문제는 [Prompt Injection](../llm-security/prompt-injection.md) |
| 추출과 자원 소비 | 04는 모델·데이터를 알아내는 공격의 원리, 질의 폭증·비용 문제는 [Unbounded Consumption](../llm-security/unbounded-consumption.md) |
| 프라이버시 공격 | 04는 추론 공격의 원리와 방어 기법, LLM의 민감 정보 노출 경로는 [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md) |
| 모델 파일 무결성 | 06은 서명·지문의 쓰임, 저장소·서빙 통제는 [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 위협 개관 | [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관)은 한눈에 보는 표, 01~05는 각 공격의 원리와 방어 |
| 공격 시험 | 이 영역은 공격 원리와 방어, 시험·레드팀(Red Teaming) 방법은 [AI Security Testing](../ai-security-assessment/ai-security-testing.md) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>포이즈닝"]
    A --> C["03<br>회피"]
    A --> D["04<br>추출·추론"]
    B --> E["05<br>연합 학습"]
    D --> E
    B --> F["06<br>실무"]
    C --> F
    D --> F
    E --> F
```

텍스트 설명: 기초(01)가 분류 틀을 주고, 세 갈래의 공격 문서(02 포이즈닝, 03 회피, 04 추출·추론)가 이어진다. 연합 학습(05)은 참여자가 학습에 영향을 주는 포이즈닝(02)과 업데이트에서 정보를 알아내는 추론(04)이 결합한 구조다. 모두 실무(06)에서 방어 선택과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **분류 틀** — 공격자의 목표·단계·지식·능력 (01)
2. **학습 단계 공격** — 포이즈닝과 백도어 (02)
3. **추론 단계 공격** — 회피 (03), 추출·추론 (04)
4. **필요에 따라** — 연합 학습 (05)
5. **실무 적용** — 방어 선택과 점검 (06)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 공격 분류·용어 | 지침 | *NIST AI 100-2 E2025* — 적대적 머신러닝 공격과 완화의 분류·용어. 방어의 한계도 함께 다룸 | [01](adversarial-ml-fundamentals.md)~[05](federated-learning-security.md) |
| 위험 목록 | 업계 지침 | OWASP ML Security Top 10 — 머신러닝 시스템의 대표 보안 위험의 인식 문서(Awareness Document) | [01](adversarial-ml-fundamentals.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATLAS — AI 시스템 공격 전술·기법(Tactics and Techniques)·사례. 완전한 목록이 아니며 판정 기준이 아님 | [01](adversarial-ml-fundamentals.md)~[05](federated-learning-security.md) |
| 검증 요구사항 | 업계 표준 | OWASP AISVS 1.01 — 학습 데이터 무결성, 적대적 견고성(Adversarial Robustness), 모델 수명주기 등의 영역 | [02](ml-data-poisoning-backdoor.md), [03](evasion-attacks.md), [04](model-extraction-privacy-attacks.md) |
| AI 위험 관리(Risk Management) | 지침 | *NIST AI RMF 1.0* — 위험 관리 틀 | [01](adversarial-ml-fundamentals.md), [06](ml-security-in-practice.md) |

- 성격 열의 구분은 [AI Security Assessment 3. 기준 표준](../ai-security-assessment/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 자료마다 역할이 다르다. OWASP ML Top 10은 위험 인식, *NIST AI 100-2 E2025*는 분류와 용어, MITRE ATLAS는 공격 기법, AISVS는 검증 요구사항이다 → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할).
- 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다. 공통 정의는 [AI Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **LLM 애플리케이션의 오염·복제·노출 경로** → [LLM Security](../llm-security/README.md)
- **공격 표면·위협 분류·공격자 지식과 능력** → [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- **모델 서빙·저장소·가속기·공급망 통제** → [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **공격 시험·레드팀·보고** → [AI Security Assessment](../ai-security-assessment/README.md)
- **위험 관리 체계·규제** → [AI Governance & Risk](../ai-governance/README.md)
- **통신망 AI 모델 적용** → [Telecom AI Security](../telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 ML 보안 개념 |
|------|--------------------|
| Security Operations | 모델 입력·출력 기록과 이상 질의 탐지 → [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md) |
| Cloud | 관리형 ML 서비스의 학습 데이터·모델 접근, 학습 환경 분리 → [Cloud Security](../../cloud-security/README.md) |
| Privacy | 학습 데이터의 개인정보와 추론 공격, 삭제 요구 → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |
| 5G | O-RAN의 AI/ML 모델 포이즈닝 → [O-RAN AI/ML 모델 포이즈닝](../../5g-security/security-risks/09-oran-security/README.md) |
