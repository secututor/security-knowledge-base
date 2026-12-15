# Domain 3. AI Data Management, Privacy, and Model Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물

ISC2 AI Security 파일럿 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 19%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **AI에 들어가는 데이터와 그 결과물인 모델을, 누가 책임지고, 어디서 왔는지 추적하며, 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability)을 어떻게 지키는가**를 다룬다. Domain 2가 정한 데이터·개인정보 요구를 기술 통제로 옮기는 자리다.
지식베이스에서는 일반 데이터 보호를 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)·[Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md)·[Cryptography](../../security-fundamentals/cryptography/README.md)가, 학습 데이터(Training Data) 공격을 [LLM Security](../../ai-security/llm-security/README.md)·[ML Security](../../ai-security/ml-security/README.md)가, 모델 자산 보호와 파이프라인을 [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["3.1 데이터 거버넌스<br>역할·분류·계보"] --> B["3.2 개인정보·준수<br>원칙·기법·법"]
    A --> C["3.3 학습 데이터<br>무결성·오염·버전"]
    A --> D["3.4 암호·데이터 보호<br>DLP·키·삭제"]
    G["3.7 공급망<br>외부 데이터·모델"] --> C
    G --> E
    C --> E["3.5 모델 수명주기<br>승인·배포·감시"]
    D --> F
    E --> F["3.6 모델 CIA<br>기밀·무결·가용"]
```

3.1에서 데이터의 책임자, 위치와 관할, 분류, 출처와 계보, 증거 취급(Evidence Handling)을 정하면 그 위에 개인정보 통제(3.2), 학습 데이터 보호(3.3), 암호와 데이터 보호 기술(3.4)이 놓인다. 외부에서 들여온 데이터셋과 모델(3.7)은 학습 데이터와 모델 수명주기로 들어오는 입구다. 학습 데이터가 모델이 되면 3.5에서 승인·배포·감시를 관리하고, 3.6에서 모델 자체의 기밀성·무결성·가용성을 지킨다. 3.4의 암호·키·삭제 통제는 데이터와 모델 모두에 쓰인다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 3.1 Establish AI Data Governance, Lineage, and Accountability

AI에 쓰는 데이터의 책임과 추적성(Traceability)을 세우는 목표다. 누가 데이터를 결정하고 누가 실행하는지, 데이터가 어느 관할에 있는지, 어떤 등급인지, 어디서 와서 어떤 모델로 이어졌는지를 기록해야 오염·삭제 요구·사고가 생겼을 때 영향 범위를 찾을 수 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.1.1 Data ownership roles (e.g., information owner, steward, controller) | 데이터 소유자(Data Owner)는 업무적 가치와 보호 요구에 책임지고, 데이터 관리자(Data Steward)는 의미·품질·사용 규칙을, 관리 담당자(Custodian)는 저장·백업·접근 통제(Access Control) 같은 기술적 운영을 맡을 수 있다(모든 조직에 같은 표준 직무 체계가 아니며 이름과 경계가 다름). 컨트롤러(Controller)는 데이터 소유자와 같은 개념이 아닌 개인정보 법의 역할로, 명칭이나 소유권이 아니라 처리 목적과 수단을 실제로 단독 또는 공동으로 결정하는 주체로 판단한다. 실행을 맡겨도 업무적 책임은 자동으로 넘어가지 않는다 | [Asset & Data Security Fundamentals 3.4 소유권과 데이터 역할](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#34-소유권과-데이터-역할), [Privacy 3.2 처리 주체의 역할](../../security-fundamentals/governance-risk-compliance/privacy.md#32-처리-주체의-역할), [AI Governance Fundamentals 3.3 조직 역할과 책임](../../ai-security/ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임) |
| 3.1.2 Data sovereignty and cross-border residency requirements | 데이터 주권(Data Sovereignty)은 데이터의 처리·접근·이용에 어느 나라의 법과 관할권이 미치는가의 문제로, 저장 위치만이 아니라 정보 주체(Data Subject)·컨트롤러·처리자(Processor)의 소재지, 데이터에 대한 접근·통제 관계, 적용 법률과 국외 이전 요건이 함께 영향을 준다(어떤 요소가 관할을 정하는지는 법마다 다름). 데이터 현지화(Data Localization)는 국내 저장·처리·접근 제한을 가리키는 정책·실무 개념으로 단일한 국제 정의가 없다. 국내 지역을 골라도 사업자·계열사·접근 주체에 적용될 수 있는 외국 법은 그 법의 적용 범위로 따로 검토한다. 학습·추론(Inference)이 어느 관할의 시설에서 처리되는지와 사업자의 복제·백업 위치를 계약과 설정으로 확인한다 | [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#34-국경-간-데이터-이전), [Data Lifecycle & States 3.2 데이터 위치](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#32-데이터-위치), [Privacy 3.5 국외 이전](../../security-fundamentals/governance-risk-compliance/privacy.md#35-국외-이전), [AI Third-Party & Supply Chain Governance 3.5 인프라와 실행 환경](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#35-인프라와-실행-환경) |
| 3.1.3 Data classification, tagging, and sensitive data impact assessments | 기밀성·무결성·가용성 영향, 법·계약 요구, 업무 가치로 등급을 정하고, 사람이 읽는 표시와 시스템이 읽는 라벨을 붙인다. 라벨을 외부 모델·내부 모델·RAG 같은 AI 사용 규칙에 연결해야 통제가 되며, 태그는 실제 데이터 등급을 보장하지 않는다. 민감 데이터 처리는 처리 전에 영향 평가를 하고, 평가 제도(GDPR DPIA, 한국 공공기관의 개인정보 영향평가 등)는 관할마다 다르다 | [Data Classification & Handling 3.1 분류 기준](../../security-fundamentals/asset-data-security/data-classification.md#31-분류-기준), [3.4 표시와 라벨링](../../security-fundamentals/asset-data-security/data-classification.md#34-표시와-라벨링), [AI Data, Privacy & IP Governance 3.1 규제·민감 데이터와 AI 사용 기준](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#31-규제민감-데이터와-ai-사용-기준), [Privacy 3.6 영향 평가](../../security-fundamentals/governance-risk-compliance/privacy.md#36-영향-평가) |
| 3.1.4 Data provenance, lineage, and sourcing (e.g., real vs. synthetic) | 데이터 출처(Data Provenance)는 원천·작성자·처리 이력의 기록이고, 데이터 계보(Data Lineage)는 변환을 거쳐 데이터셋 버전과 모델로 이어지는 흐름이다. 원천(내부, 공개 데이터셋, 구매, 웹 수집(Web Scraping), 사용자 생성, 합성)마다 신뢰 수준과 오염 가능성이 다르다. 해시와 서명은 기록 이후의 변경을 탐지할 뿐 원본이 처음부터 정확했는지는 보장하지 않는다 | [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보), [3.2 데이터 유형과 수집](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#32-데이터-유형과-수집) |
| 3.1.5 Chain-of-custody controls | 관리 연속성(Chain of Custody)은 증거의 수집·보관·접근·이전·분석 과정에서 누가 언제 어떤 행위를 했는지 추적할 수 있게 기록하고 무결성을 보호하는 절차로, 증거로 쓰려면 수집 과정을 설명할 수 있어야 한다. AI 사고에서는 모델·구성·데이터셋·검색 색인(Retrieval Index)·실행 기록·파이프라인 기록을 보존 대상으로 삼고 해시를 함께 남긴다. 법적 인정 요건은 각국의 증거법·절차법에 따른다 | [Incident Response 3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존), [AI Incident Response & Recovery 3.5 조사 자료의 보존](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#35-조사-자료의-보존), [Legal, Regulatory & Investigations 3.7 증거와 법적 보존](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#37-증거와-법적-보존) |
| 3.1.6 AI data lifecycle (e.g., collection, validation, transformation, retention, archiving, deletion) | 일반 수명주기 위에 획득·추출·정제·변환·레이블링·분할·버전 관리 같은 학습용 가공 단계가 더해진다(이 지식베이스의 설명 모델). 정제 단계의 이상값 제거(Outlier Removal)가 공격 흔적까지 지울 수 있고, 데이터를 지워도 그 데이터로 학습한 모델에 영향이 남는다. 그래서 학습 데이터에 무엇을 넣을지를 넣기 전에 정한다 | [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md) |

### 3.2 Implement Data Privacy and Compliance Controls

개인정보 보호 원칙과 법적 요구를 AI 데이터 처리의 통제로 옮기는 목표다. 보호 기법은 학습 전에 적용하는 것이 기본이고, 어떤 기법도 하나로 모든 재식별(Re-identification)·추론 위험을 없애지 못한다. 적용 법은 누구의 정보를 어디서 어떤 목적으로 처리하는가로 정해지는 경우가 많다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.2.1 Privacy by Design principles (e.g., consent, purpose limitation, lawful usage, data minimization) | 개인정보 보호를 설계 단계부터 넣는 접근으로, GDPR은 설계·기본 설정에 의한 데이터 보호(Data Protection by Design and by Default)로 의무화했다. 수집 최소화, 기본값 보호(Privacy by Default), 목적별 분리, 보관 기간 자동화, 투명성(Transparency)이 설계 원칙이다. 동의는 여러 법적 근거 중 하나일 뿐이며, 수집 목적과 학습 목적이 양립하는지 따로 검토한다 | [Privacy 3.7 Privacy by Design과 기본 설정](../../security-fundamentals/governance-risk-compliance/privacy.md#37-privacy-by-design과-기본-설정), [3.1 개인정보 보호 원칙](../../security-fundamentals/governance-risk-compliance/privacy.md#31-개인정보-보호-원칙), [5.1 GDPR 처리의 법적 근거](../../security-fundamentals/governance-risk-compliance/privacy.md#51-gdpr-처리의-법적-근거), [Data Lifecycle & States 3.1 수집 최소화](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#31-수집-최소화) |
| 3.2.2 Data protection techniques (e.g., tokenization, anonymization, differential privacy, masking, noise injection) | 마스킹(Masking), 토큰화(Tokenization), 가명 처리(Pseudonymization), 익명 처리(Anonymization), 합성 데이터(Synthetic Data), 차등 프라이버시(Differential Privacy)를 학습 전에 적용한다. 가명 처리는 추가 정보로 개인과 연결될 수 있어 익명 정보(Anonymous Information)와 다르며 GDPR상 개인정보이고, 재식별 가능성이 남으면 익명이 아니다. 차등 프라이버시는 단순한 잡음 추가(Noise Addition)가 아니라 인접 데이터셋(Neighboring Datasets)의 정의, 프라이버시 매개변수(ε, δ), 잡음 메커니즘(Noise Mechanism), 반복 처리에 따른 프라이버시 예산(Privacy Budget) 누적까지 정의되어야 성립하는 수학적 보장이며, 값 하나로 안전하다고 단정하지 않는다 | [AI System Architecture & Lifecycle 3.6 학습 데이터의 개인정보 보호](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#36-학습-데이터의-개인정보-보호), [Privacy 3.8 가명 처리, 익명 처리, 개인정보 보호 강화 기술](../../security-fundamentals/governance-risk-compliance/privacy.md#38-가명-처리-익명-처리-개인정보-보호-강화-기술), [Model Extraction & Privacy Attacks 6.2 차분 프라이버시 학습의 읽는 법](../../ai-security/ml-security/model-extraction-privacy-attacks.md#62-차분-프라이버시-학습의-읽는-법) |
| 3.2.3 Global privacy regulations (e.g., General Data Protection Regulation (GDPR), Health Insurance Portability and Accountability Act (HIPAA), Payment Card Industry Data Security Standard (PCI DSS)) | GDPR은 EU 안 사업장의 활동과 EU 정보 주체를 대상으로 한 처리에 적용되는 포괄법이다. 미국에는 민간 부문의 단일 연방 포괄법이 없고 HIPAA(의료) 같은 분야별 연방법과 주법이 함께 적용된다. *PCI DSS*는 법률이 아니라 카드 결제 데이터에 대한 산업 보안 표준으로 주로 카드 브랜드·매입사(Acquirer)·결제 사업자와의 계약과 준수 프로그램(Compliance Program)을 통해 적용되며, 일부 관할의 법령이 참조할 수 있다 | [Privacy 3.3 주요 법의 구조](../../security-fundamentals/governance-risk-compliance/privacy.md#33-주요-법의-구조), [Legal, Regulatory & Investigations 3.5 계약과 산업 표준 요구](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#35-계약과-산업-표준-요구) |
| 3.2.4 AI-specific privacy challenges (e.g., unintentional bias, right to erasure) | 요청·응답 로그, 평가 도구, 피드백, 임베딩과 색인 같은 사본이 늘어나고, 원본을 지워도 가중치(Weight)·어댑터·임베딩·백업에 반영된 데이터는 남거나 추출될 수 있다. 원본 삭제, 파생물(임베딩·색인·캐시·로그) 삭제, 모델의 영향 제거(언러닝·재학습)는 다른 작업이다. 계보가 없으면 삭제 대상과 파생 산출물의 범위를 추적하고 완료를 입증하기 어려우므로 계보와 삭제 전파 절차를 유지하며, 실제 삭제 의무와 예외는 적용 법과 처리 목적에 따라 판단한다. 의도하지 않은 편향(Unintentional Bias)은 데이터 대표성·대리 변수(Proxy Variable)·배포 맥락(Deployment Context)에서 생기므로 집단별 결과로 확인한다 | [Sensitive Information Disclosure 3.3 파이프라인 — 로그·관측 도구·파생 데이터](../../ai-security/llm-security/sensitive-information-disclosure.md#33-파이프라인--로그관측-도구파생-데이터), [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제), [Responsible AI: Fairness & Transparency 3.1 편향과 공정성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#31-편향과-공정성) |

### 3.3 Secure AI Training Data and Datasets

학습 데이터와 데이터셋의 무결성을 지키는 목표다. 오염은 모델에 남아 이후의 모든 사용에 영향을 주고, 백도어(Backdoor)는 트리거가 없는 평가를 통과한다. 가장 효과가 큰 통제는 쓰기 권한과 출처 관리이며, 검사로 모든 오염을 걸러 낸다고 보장할 수 없어 버전 관리와 복구를 함께 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.3.1 Training data integrity | 출처 허용 목록(Allowlist), 쓰기 권한 최소화, 출처·계보와 버전 기록, 학습 전 검사, 학습 후 평가, 저장소·파이프라인 보호, 깨끗한 스냅숏을 겹쳐 둔다. 데이터 검사는 정상처럼 보이도록 만든 오염까지 걸러 낸다고 보장하지 않는다 | [Data & Model Poisoning 5.1 예방](../../ai-security/llm-security/data-model-poisoning.md#51-예방) |
| 3.3.2 Mitigation of data poisoning, backdoors, and extraction threats | 데이터 포이즈닝(Data Poisoning)은 학습 데이터·레이블·학습 과정을 오염시키고, 백도어는 특정 트리거에서만 공격자가 원하는 동작을 한다. 백도어 탐지는 연구 중인 분야이고 효과는 모델 접근 수준·공격 방식·데이터·검증 조건에 따라 달라서, 찾지 못했다고 없다는 뜻이 아니다. 학습 데이터 추출(Training Data Extraction)은 데이터 최소화와 프라이버시 보호 학습(Privacy-preserving Training)으로 줄인다 | [Data & Model Poisoning 3.2 트리거 기반 백도어](../../ai-security/llm-security/data-model-poisoning.md#32-트리거-기반-백도어), [5.1 예방](../../ai-security/llm-security/data-model-poisoning.md#51-예방), [Data Poisoning & Backdoors](../../ai-security/ml-security/ml-data-poisoning-backdoor.md), [Model Extraction & Privacy Attacks 5.1 예방](../../ai-security/ml-security/model-extraction-privacy-attacks.md#51-예방) |
| 3.3.3 Protection against unauthorized label modification and malicious datasets | 미세 조정(Fine-tuning)·선호 학습(Preference Learning)·피드백 데이터는 조직이 통제할 수 있는 오염 경로이고, 사전 학습 오염(Pre-training Data Poisoning)은 대부분 직접 통제하기 어렵다. 외부 데이터셋은 오염된 학습·평가 데이터, 이용 조건, 같은 이름으로 내용이 바뀌는 변경을 확인한다. 레이블 작업자(Labeler, Annotator) 권한과 검수가 레이블 변조(Label Tampering)를 막는 기본 통제다 | [Data & Model Poisoning 3.1 학습 데이터 오염](../../ai-security/llm-security/data-model-poisoning.md#31-학습-데이터-오염), [LLM Supply Chain 3.4 데이터셋](../../ai-security/llm-security/llm-supply-chain.md#34-데이터셋), [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기) |
| 3.3.4 Dataset tampering and versioning | 데이터셋 버전을 고정하고 해시를 남겨 어떤 모델이 어떤 데이터 버전으로 학습했는지 추적한다. 오염이 앞 단계(사전 학습·미세 조정)에서 들어올수록 복구 비용이 크고, 지식 저장소는 색인·캐시·백업까지 오염되면 비용이 커진다(이 지식베이스의 실무 비교) | [Data & Model Poisoning 6.3 단계별 통제와 복구 비용](../../ai-security/llm-security/data-model-poisoning.md#63-단계별-통제와-복구-비용) |
| 3.3.5 Recursive training data security and synthetic data trustworthiness | 모델이 만든 데이터를 세대를 거쳐 재학습하면 드문 사례를 잃는 모델 붕괴(Model Collapse)가 연구에서 보고되었고, 실제 데이터와 함께 쌓으면 특정 연구 조건에서 완화되었다는 연구도 있다. 웹 수집 데이터에 생성 데이터가 섞일 가능성이 커져 출처 관리가 곧 품질 관리가 된다. 합성 데이터는 실제 데이터와의 비율과 품질을 관리하고 생성 데이터임을 표시한다 | [AI Reliability & Evaluation 3.5 모델 붕괴](../../ai-security/fundamentals/ai-reliability-evaluation.md#35-모델-붕괴) |

### 3.4 Apply Cryptographic and Data Protection Solutions

데이터와 모델 자산에 암호·키·유출 방지·접근 통제·매체 삭제(Media Sanitization)를 적용하는 목표다. 암호화는 키에 접근할 수 있는 주체에게는 효과가 없으므로 키 권한자와 사용 중 상태(Data in Use)를 따로 통제한다. 기술 수단은 위험을 줄일 뿐 법적 의무를 자동으로 충족하지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.4.1 Data Security Posture Management (DSPM) | DSPM은 민감 데이터를 찾아 분류하고 접근 주체·권한·공개 설정을 분석해 데이터 중심으로 위험을 평가하는 도구의 업계 범주이며, 표준 용어가 아니어서 기능과 연동 범위는 제품마다 다르다. 검사 범위 밖 저장소와 오탐(False Positive)·미탐(False Negative)이 한계이고, 표본에서 못 찾았다고 없다고 단정하지 않는다. 발견 결과는 분류·태그로 이어져야 의미가 있다 | [Data Protection Technologies 3.7 데이터 발견과 추적](../../security-fundamentals/asset-data-security/data-protection-technologies.md#37-데이터-발견과-추적), [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견) |
| 3.4.2 Data Loss Prevention (DLP) and semantic filtering on AI inputs/outputs | 넣지 않기, 보여 줄 대상 제한, 남는 곳 관리, 나가는 것 거르기의 순서로 통제한다. 출력 검사(DLP, 패턴 탐지)는 마지막 안전망(Last Line of Defense)이며 형식이 없는 기밀은 패턴으로 잡지 못한다. 문맥·의미·용도로 판단하는 의미 기반 필터링(분류기는 구현 방법의 하나)도 오탐·미탐과 우회가 있어 앞쪽 통제를 대신하지 않는다. DLP는 출력만이 아니라 입력·저장·전송·공유 경로 전반에 적용한다 | [Sensitive Information Disclosure 5.1 예방](../../ai-security/llm-security/sensitive-information-disclosure.md#51-예방), [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일) |
| 3.4.3 Encryption for data states (e.g., in use, in transit, at rest) | 저장 시에는 모든 사본·스냅숏·백업이 범위에 드는지, 전송 중에는 내부 구간과 분산 학습 통신까지 보호하는지 확인한다. 사용 중 데이터(Data in Use)는 접근 통제와 필요 시 신뢰 실행 환경(TEE:Trusted Execution Environment)으로 보호하며, 효과는 보호 범위·증명 검증(Attestation Verification)·신뢰 조건에 따라 다르다 | [Model & Data Asset Protection 3.3 암호화와 키 관리](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#33-암호화와-키-관리), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md) |
| 3.4.4 Key management lifecycle (e.g., Key Management Service (KMS), Bring Your Own Keys (BYOK), secret management, key rotation) | 데이터 키(DEK:Data Encryption Key)를 키 암호화 키(KEK:Key Encryption Key)로 보호하는 키 계층(Key Hierarchy), 자산·환경·테넌트별 키 분리, KMS·HSM(Hardware Security Module) 보관, 복호화 권한 최소화, 회전·회수, 키 백업과 복구 시험을 둔다. 고객이 키를 제공·통제하는 방식(BYOK 포함)이 키의 모든 사용 권한을 고객에게 주는 것은 아니며, 키 보관 위치, 사업자가 키를 쓰는 경로, 회전·폐기·백업·복제·캐시 경로, 키를 비활성화했을 때의 영향은 서비스·계약마다 다르다. 파이프라인과 서빙의 비밀은 전용 저장소에 두고 노트북·실험 기록·이미지로 새지 않게 스캔한다 | [Model & Data Asset Protection 3.3 암호화와 키 관리](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#33-암호화와-키-관리), [3.4 비밀 관리](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#34-비밀-관리), [Key Management](../../security-fundamentals/cryptography/key-management.md) |
| 3.4.5 Purpose-based and restricted data access controls (e.g., Agentic AI data catalogs) | 권한 확인은 모델이 문서를 보기 전, 검색 단계에서 해야 하며 모델에게 권한 판단을 맡기는 것은 방어가 아니다. 공유 메모리·캐시, 과도한 컨텍스트, 도구 결과도 다른 사용자의 데이터가 새는 경로다. 데이터 카탈로그는 데이터 자산의 위치·메타데이터·소유자·계보·민감도·사용 정책을 발견하고 관리하는 체계로, 에이전트가 어떤 데이터를 어떤 목적으로 쓸 수 있는지 파악하는 데 쓰인다. 실제 허용·거부는 카탈로그 정보와 주체·목적·자원·환경 속성을 정책에 대입하는 별도의 집행 메커니즘(ABAC:Attribute-Based Access Control 같은 정책 기반 접근 통제(PBAC:Policy-Based Access Control))이 맡으며, 문서 권한의 변경·철회가 검색 색인에 반영되어야 한다. 에이전트는 사용자 권한 안에서만 데이터를 쓰게 한다 | [Sensitive Information Disclosure 3.2 추론 시점 — 컨텍스트와 다른 세션의 데이터](../../ai-security/llm-security/sensitive-information-disclosure.md#32-추론-시점--컨텍스트와-다른-세션의-데이터), [Cloud Data Governance 3.3 데이터 매핑과 태그](../../cloud-security/data-protection/cloud-data-governance.md#33-데이터-매핑과-태그), [ABAC & PBAC](../../security-fundamentals/access-control/abac-pbac.md), [Access Control in Practice 3.5 AI 에이전트와 RAG](../../security-fundamentals/access-control/access-control-in-practice.md#35-ai-에이전트와-rag) |
| 3.4.6 Media sanitization on high-density AI storage (e.g., cryptographic erasure, micro-shredding) | 암호 삭제(Cryptographic Erase)는 대상 데이터가 처음부터 적절히 암호화되어 있고, 복호화에 필요한 키 계층의 모든 유효 사본·백업·복구 경로가 제거되며, 평문 사본이 따로 남지 않을 때 유효한 Purge 방법이 될 수 있다. 매체 삭제를 했다는 것과 법령상 삭제 의무를 충족했다는 판단은 구분한다. 미세 파쇄(Micro-shredding) 같은 물리적 파쇄·분쇄(Shredding·Disintegration)는 매체 구조와 장비 성능에 따라 효과가 달라(플래시는 외장만 파쇄하면 저장 칩이 남을 수 있음) 조직이 승인한 기준으로 장비·방법·조각 크기(Particle Size)를 정하고 결과를 검증한다. 원본뿐 아니라 임베딩·색인·체크포인트·백업까지 삭제 범위에 넣는다 | [Model & Data Asset Protection 3.7 백업·복구와 삭제](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#37-백업복구와-삭제), [Media Sanitization 3.1 Clear·Purge·Destroy](../../security-fundamentals/asset-data-security/media-sanitization.md#31-clearpurgedestroy), [3.3 암호 삭제](../../security-fundamentals/asset-data-security/media-sanitization.md#33-암호-삭제) |

### 3.5 Manage AI Model Lifecycle and Security Governance

모델을 승인된 것만, 승인된 경로로, 되돌릴 수 있게 배포하고 운영 중 변화를 감시하는 목표다. 모델 저장소(Model Registry)의 업로드 권한과 승급 권한을 나누고, 이름·별칭이 아니라 고정 버전(Pinned Version)으로 참조하며, 기록에는 개인정보가 남지 않게 한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.5.1 Model governance (e.g., ownership, risk classification, approval workflows) | 모델 소유자와 위험 소유자(Risk Owner)를 정하고, 승급 승인을 위험 등급과 연결해 높은 등급일수록 승인자와 증거 요구를 늘린다. 승급 권한은 업로드 권한과 분리한다. 직함은 표준이 요구하는 필수 직책이 아니지만 책임은 누군가에게 배정되어야 한다 | [AI Governance Fundamentals 3.3 조직 역할과 책임](../../ai-security/ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임), [MLOps & LLMOps Pipeline Security 3.5 모델 저장소와 승급](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#35-모델-저장소와-승급) |
| 3.5.2 Model documentation and approved model registries (e.g., model cards) | 모델 저장소는 버전 불변성(Version Immutability), 모델 카드(Model Card) 같은 메타데이터, 승인 시점의 구성 기록, 서명, 외부 모델 반입 경로, 폐기 상태, 접근 로그를 관리한다. 변경 가능한 별칭·태그만 참조하면 대상이 재할당되어 의도하지 않은 버전을 가져올 수 있으므로(저장소마다 구현이 다름), 배포 시에는 버전이나 불변 식별자(Immutable Identifier, Digest)를 고정하고 실제 로드된 모델의 해시·출처를 기록한다. 모델 카드는 용도·평가·한계를 설명하는 문서화 방식이며 단일 필수 서식이 아니고, 모델이 바뀌면 갱신한다 | [MLOps & LLMOps Pipeline Security 3.5 모델 저장소와 승급](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#35-모델-저장소와-승급), [Responsible AI: Fairness & Transparency 3.3 모델·데이터 문서화](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#33-모델데이터-문서화) |
| 3.5.3 Model deployment pipeline security (e.g., validation, packaging, serving, credential management) | 승인된 모델만 배포하고, 구성을 코드로 관리하며, 환경별 승급 경로와 배포 기록을 둔다. 배포 자격 증명은 작업별 최소 권한(Least Privilege)의 단기 자격(Short-lived Credential)과 워크로드 신원(Workload Identity)으로 쓰고 하드코딩하지 않는다. 학습과 배포가 같은 서비스 계정(Service Account)을 공유하면 권한과 신뢰 관계(Trust Relationship)에 따라 침해가 확산될 수 있다 | [MLOps & LLMOps Pipeline Security 3.6 배포 파이프라인](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#36-배포-파이프라인), [3.7 비밀·자격 증명과 권한](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#37-비밀자격-증명과-권한) |
| 3.5.4 Input/output sanitization, updates, and rollback procedures | 입력 쪽은 권한 확인을 모델 밖에서 하고 숨긴 글(Hidden Text)을 정규화하되, 입력 분류기와 출처 표시는 경계를 강제하지 못한다. 출력은 사용자 입력과 같은 신뢰 수준으로 다뤄 문맥별 인코딩(Context-aware Output Encoding)·스키마 검증(Schema Validation)·하위 시스템(Downstream System) 최소 권한을 적용한다. 갱신은 단계적으로 배포하고 이전 버전으로 되돌리는 경로를 준비한다 | [Prompt Injection 5.1 예방](../../ai-security/llm-security/prompt-injection.md#51-예방), [Improper Output Handling 5.1 예방](../../ai-security/llm-security/improper-output-handling.md#51-예방), [MLOps & LLMOps Pipeline Security 3.6 배포 파이프라인](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#36-배포-파이프라인) |
| 3.5.5 Security lifecycle monitoring (e.g., model drift, bias tracking, anomaly detection) | 데이터 드리프트(Data Drift)·개념 드리프트(Concept Drift)·행동 드리프트(Behavioral Drift)와 성능 저하를 입력·출력 분포, 늦게 오는 정답(Delayed Ground Truth), 고정 시험 세트 재실행으로 감지한다. 모델·프롬프트·검색 색인·가드레일(Guardrail) 같은 구성 드리프트(Configuration Drift)는 모델 쪽 변화와 구분하며, 자동 업데이트도 변경 관리(Change Management) 대상에 넣는다. 편향은 집단·하위 집단(Subgroup)별 결과를 계속 측정해 추적한다 | [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../../ai-security/fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하), [AI Telemetry, Detection & Posture 3.7 구성 관리와 드리프트](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#37-구성-관리와-드리프트), [Responsible AI: Fairness & Transparency 3.1 편향과 공정성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#31-편향과-공정성) |
| 3.5.6 Privacy-preserving audit trails for AI data events | 수집 최소화, 수집 전 마스킹, 가명 처리·토큰화, 필드별 접근 통제(Field-level Access Control), 짧은 보존, 분리 저장으로 감사 기록(Audit Log)을 남기면서 개인정보를 줄인다. 마스킹은 민감 정보가 전혀 남지 않는다는 보증이 아니라서 누락률을 표본으로 점검한다. 로그도 원본과 같은 분류·보존 기준을 적용하고 삭제 요구의 대상이 될 수 있다 | [Sensitive Information Disclosure 3.3 파이프라인 — 로그·관측 도구·파생 데이터](../../ai-security/llm-security/sensitive-information-disclosure.md#33-파이프라인--로그관측-도구파생-데이터), [AI Telemetry, Detection & Posture 3.2 개인정보 보호 마스킹](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#32-개인정보-보호-마스킹) |

### 3.6 Ensure Model Confidentiality, Integrity, and Availability

모델 자체를 보호 대상 자산으로 다루는 목표다. 파일 유출과 질의 기반 복제(Query-based Model Extraction)는 접근 조건과 통제가 다르고, 서명은 출처와 무변조를 확인할 뿐 모델이 안전하다는 보증이 아니다. 가용성 통제는 요청 수만이 아니라 토큰·계산·비용 단위로 여러 층에 건다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.6.1 Model confidentiality (e.g., secure model weights, algorithms, IP) | 가중치와 민감 데이터의 읽기 권한을 자산·환경별로 최소화하고, 읽기·쓰기·삭제·승급 권한을 나누며, 관리자·개발자 로컬 사본을 제한한다. 접근자는 생각보다 넓어지기 쉬워 정기 검토로 줄이고, 대량 다운로드는 탐지 대상이다. 암호화는 키 권한자에게는 효과가 없다 | [Model & Data Asset Protection 3.2 접근 통제](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#32-접근-통제), [3.3 암호화와 키 관리](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#33-암호화와-키-관리) |
| 3.6.2 Model extraction prevention | 가중치를 훔치지 않아도 대량의 입력·출력 쌍으로 기능이 비슷한 대체 모델(Surrogate (Substitute) Model)을 학습할 수 있다. 출력 라벨만으로 가능한 공격도 있고, 토큰 확률(Token Probabilities, Logprobs)·신뢰도 같은 추가 출력 정보는 일부 공격에서 더 많은 모델 정보를 빼내는 데 쓰인다. 질의 인증과 한도, 출력 정보 최소화, 이상 질의 탐지로 줄이지만 완전히 막지 못하고 서비스 기능과 맞바꾼다. 워터마킹은 복제 방지 수단이 아니라 사후 소유권 확인의 보조 수단이다 | [Unbounded Consumption 3.4 질의 기반 모델(Base Model) 복제](../../ai-security/llm-security/unbounded-consumption.md#34-질의-기반-모델-복제), [Model Extraction & Privacy Attacks 5.1 예방](../../ai-security/ml-security/model-extraction-privacy-attacks.md#51-예방) |
| 3.6.3 Model watermarking and fingerprinting | 모델 워터마킹은 소유권 신호를 심고, 모델 지문(Model Fingerprinting)은 모델 고유의 특성으로 식별하며, 출력 워터마킹은 생성 콘텐츠의 출처를 표시한다. 미세 조정·가지치기(Pruning)·양자화(Quantization)·증류로 약해지거나 제거될 수 있고 강건성(Robustness)은 삽입 방식과 변경 유형에 따라 다르다. 추출 자체를 막는 수단이 아니라 사후 소유권·출처 확인과 무단 사용 조사에 쓰는 보조 수단이며, 검출 자체에도 오탐·미탐이 있다. 법적 효력은 관할과 사안에 따르며 기술 신호는 증거의 하나다 | [AI Security vs Safety 3.4 모델 검증 기법](../../ai-security/fundamentals/ai-security-vs-safety.md#34-모델-검증-기법), [ML Security in Practice 3.2 모델 보호: 워터마킹과 지문](../../ai-security/ml-security/ml-security-in-practice.md#32-모델-보호-워터마킹과-지문), [Model & Data Asset Protection 3.6 유출 억제와 추적](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#36-유출-억제와-추적) |
| 3.6.4 Model integrity (e.g., model signing, hashing, version control) | 해시를 기록하고 신뢰하는 주체가 서명하며, 저장소 등록·배포·서빙 로드 시점에 검증한다(실무 권장 지점이며 표준의 필수 단계는 아님). 등록된 버전은 덮어쓸 수 없게 하고 해시·고정 버전으로 참조하며, 해시는 자산과 다른 경로·권한으로 보관한다. 서명은 출처와 변경 여부를 확인할 뿐 학습 과정의 무결성이나 모델의 안전성을 보증하지 않으며, 서명된 모델도 학습 단계에서 이미 백도어가 들어갔을 수 있다 | [Model & Data Asset Protection 3.5 무결성: 서명과 불변성](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#35-무결성-서명과-불변성), [LLM Supply Chain 5.1 예방](../../ai-security/llm-security/llm-supply-chain.md#51-예방) |
| 3.6.5 Model availability controls (e.g., rate limiting, quota enforcement, graceful degradation) | 신원(Identity)별 요청률 제한(Rate Limiting), 토큰·자원 예산, 쿼터, 동시성 제한(Concurrency Limit), 타임아웃, 큐와 풀 분리, 차단 장치를 여러 층으로 건다. 점진적 성능 저하(Graceful Degradation)로 폴백할 때는 폴백 경로에도 같은 보안 통제(Security Control)를 둔다. 가용성 통제는 정상 부하 증가와 남용을 구분하지 못할 수 있다 | [Model Serving & Inference Security 3.2 요청 제한과 가용성 통제](../../ai-security/ai-infrastructure-security/model-serving-inference-security.md#32-요청-제한과-가용성-통제), [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방) |

### 3.7 Assess AI Data and Model Supply Chain Risks

외부 데이터셋과 모델을 들여오기 전에 출처와 진위를 확인하는 목표다. 모델 카드가 있다는 것이 출처 증명(Provenance Attestation)은 아니며, 서명과 출처 증명도 모델에 백도어나 편향이 없다는 증명은 아니다. 공급자 계약과 실사(Due Diligence)는 Domain 2가 다루고, 이 목표는 기술적 확인에 초점을 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.7.1 Supply chain risk assessments for third-party, open, and public datasets | 오염된 학습 데이터, 학습 데이터와 겹쳐 점수를 부풀리는 평가 데이터, 상업 이용 금지·출처 표시·개인정보 같은 이용 조건, 같은 이름으로 내용이 바뀌는 변경을 평가한다. 데이터셋 버전과 해시를 고정해 재현성(Reproducibility)을 지킨다 | [LLM Supply Chain 3.4 데이터셋](../../ai-security/llm-security/llm-supply-chain.md#34-데이터셋), [AI Data, Privacy & IP Governance 3.2 학습 데이터와 지식재산](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#32-학습-데이터와-지식재산) |
| 3.7.2 Provenance and authenticity verification for third-party vendors | 제작자, 계보, 무결성, 형식, 이용 조건, 평가, 운영을 도입 전에 확인한다(이 지식베이스의 정리). 신뢰하는 출처 목록, 서명·출처 증명 확인, 버전·해시 고정, 비슷한 이름(Typosquatting) 확인을 쓰되 서명이 안전성의 증명은 아니다. 외부 API만 쓰는 경우에도 공급자 쪽 버전 변경 위험이 남는다 | [LLM Supply Chain 6.3 외부 모델 도입 점검표](../../ai-security/llm-security/llm-supply-chain.md#63-외부-모델-도입-점검표), [5.1 예방](../../ai-security/llm-security/llm-supply-chain.md#51-예방) |
| 3.7.3 Risks associated with foundation and pre-trained models | 백도어 모델, 비슷한 이름, 게시 계정 탈취(Account Takeover), 출처 위장(Provenance Spoofing)이 위험이며, 저장소·모델 이름의 재사용 가능 여부는 플랫폼의 네임스페이스 정책에 따른다. 모델 파일은 직렬화 형식(Serialization Format)과 로더에 따라 역직렬화(Deserialization) 중 임의 코드(Arbitrary Code)가 실행될 수 있어(대표적으로 pickle 기반 형식) 데이터 전용 형식을 우선하되, 그런 형식도 모델의 악성 동작이나 파서 취약점(Vulnerability)까지 없애지 못하므로 로더·설정·사용자 정의 코드(Custom Code)·의존성을 함께 검토한다. 검사·변환은 네트워크·파일·자격 증명 접근을 제한한 격리 환경에서 한다. 파생 모델(Derivative Model)도 기반 모델의 위험을 물려받으므로 재평가한다 | [LLM Supply Chain 3.1 변조되거나 위장된 모델](../../ai-security/llm-security/llm-supply-chain.md#31-변조되거나-위장된-모델), [5.1 예방](../../ai-security/llm-security/llm-supply-chain.md#51-예방) |

## 3. 다른 도메인과의 연결

세부 번호(예: 3.1.5, 3.4.6)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 파일럿판 Outline(2026-10-26 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 3.1.1 데이터 역할 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.1 거버넌스·정책 | 조직 역할과 위험 소유자의 배정 |
| 3.1.2 데이터 주권 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.5 제3자·공급망 위험 | 처리 위치와 시설에 관한 계약·실사 |
| 3.1.3 분류·영향 평가 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.4 개인정보·지식재산 | 규제·민감 데이터 유형과 AI 사용 기준 |
| 3.1.5 관리 연속성 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.6 조사·포렌식 | AI 사고의 증거 보존(Evidence Preservation)과 조사 |
| 3.1.6 데이터 수명주기 | [Domain 1](domain-1-ai-concepts-and-security-fundamentals.md) 1.4 데이터 관리 | 학습 데이터 수명주기와 품질의 기본 개념 |
| 3.2.1·3.2.3 원칙·법 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.1 거버넌스·프레임워크, 2.4 개인정보·지식재산 | 적용 법의 파악과 동의·공개 데이터 판단 |
| 3.2.4 삭제권(Right to Erasure) | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.3 배포 파이프라인, [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.7 복구·폐기 | 원본·파생 데이터·색인·캐시의 삭제 전파, 모델 언러닝·재학습·폐기, 삭제 완료 검증(계보는 3.1) |
| 3.3 학습 데이터 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.3 런타임 위협 탐지(Threat Detection), [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.4 보안 시험·레드팀(Red Teaming) | 운영 중 오염 징후 탐지와 백도어·포이즈닝 시험 |
| 3.4.2 DLP | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.4 가드레일·통제 설계 | 입력·출력 층의 민감 정보 통제 |
| 3.4.4 키·비밀 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.5 식별·인증 | 워크로드 신원과 단기 자격 증명 |
| 3.4.5 목적 기반 접근(Purpose-based Access) | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.6 인가(Authorization)·접근 통제 | 검색 단계의 권한 강제와 에이전트 위임 |
| 3.5.3 배포 파이프라인 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.3 배포 파이프라인 | MLOps·LLMOps 파이프라인 설계 |
| 3.5.4 롤백 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.7 복구·사후 검토(Post-Incident Review) | 사고 후 이전 버전 복귀 |
| 3.5.5 수명주기 감시 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.2 텔레메트리 | 드리프트·이상 신호의 수집과 감시 |
| 3.5.6 감사 기록 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.7 신원 수명주기(Identity Lifecycle)·감사 | 사용자·워크로드·관리자 신원과 권한 이력, 모델 버전·배포·변경·자원 사용 기록의 무결성과 추적성 |
| 3.6.2·3.6.5 복제·가용성 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.3 런타임 위협 탐지 | 모델 추출을 노린 반복·대량 질의와 추론 자원 남용의 탐지(요청 패턴·토큰 사용량·비용·테넌트별 부하) |
| 3.6.4·3.7 무결성·공급망 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.3 공급망·조달·출처 | 외부 모델·데이터의 출처와 무결성 확인 |
| 3.7 공급망 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.5 제3자·공급망 위험 | 실사·계약·구성요소 목록 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 3.1 | 6 | 6 | 0 | 0 |
| 3.2 | 4 | 4 | 0 | 0 |
| 3.3 | 5 | 5 | 0 | 0 |
| 3.4 | 6 | 6 | 0 | 0 |
| 3.5 | 6 | 6 | 0 | 0 |
| 3.6 | 5 | 5 | 0 | 0 |
| 3.7 | 3 | 3 | 0 | 0 |
| 합계 | 35 | 35 | 0 | 0 |

모든 세부 목표가 지식베이스 문서로 연결된다. 이전에 목표 단위로만 연결되어 있던 3.1.1·3.1.2·3.1.3·3.1.5·3.2.1·3.2.3·3.4.1은 Asset & Data Security·Privacy·Legal·Incident Response·Cloud Data Governance의 해당 절로 연결했다. DSPM은 독립 문서가 아니라 데이터 발견(Data Discovery) 도구의 업계 범주로 다룬다.

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법
- [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md), [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
