# Domain 6. AI Threats, Testing, and Lifecycle Management

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 6의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 6.1 Conduct AI Threat Modeling and Intelligence

관련 문서: [AI Threat Modeling (AI 위협 모델링)](../../ai-security/ai-security-assessment/ai-threat-modeling.md), [Threat Modeling Methodologies (위협 모델링 방법론)](../../security-fundamentals/threat-modeling/threat-modeling-methodologies.md), [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 6.1.1 Threat modeling methodologies for AI/ML pipelines (e.g., Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege (STRIDE), Process for Attack Simulation and Threat Analysis (PASTA), Multi-Agent Environment, Security, Threat, Risk, & Outcome (MAESTRO)) → [AI Attack Surface & Threat Model 3.5 AI 위협 모델링 절차](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#35-ai-위협-모델링-절차), [AI Threat Modeling 3.3 위협 도출 기법의 선택](../../ai-security/ai-security-assessment/ai-threat-modeling.md#33-위협-도출-기법의-선택)
- 6.1.2 AI threat actors, objectives, and insider threats (e.g., human, non-human) → [AI Attack Surface & Threat Model 3.2 위협 행위자와 목표](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#32-위협-행위자와-목표)
- 6.1.3 Adversarial ML attacks (e.g., evasion, poisoning, model extraction, model inversion, backdoors) → [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Adversarial ML Fundamentals 3.1 공격 분류의 네 축](../../ai-security/ml-security/adversarial-ml-fundamentals.md#31-공격-분류의-네-축), [Data Poisoning & Backdoors](../../ai-security/ml-security/ml-data-poisoning-backdoor.md), [Evasion Attacks](../../ai-security/ml-security/evasion-attacks.md), [Model Extraction & Privacy Attacks](../../ai-security/ml-security/model-extraction-privacy-attacks.md), [Federated Learning Security](../../ai-security/ml-security/federated-learning-security.md)
- 6.1.4 Threats specific to GenAI, RAG, agentic workflows, and multimodal systems → [Prompt Injection 3.2 간접 프롬프트 인젝션](../../ai-security/llm-security/prompt-injection.md#32-간접-프롬프트-인젝션), [Prompt Injection 3.3 멀티모달과 숨긴 지시](../../ai-security/llm-security/prompt-injection.md#33-멀티모달과-숨긴-지시), [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [AI Attack Surface & Threat Model 3.1 구성 요소별 공격 표면](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#31-구성-요소별-공격-표면), [Vector & Embedding Weaknesses 3.4 검색 시점 오염](../../ai-security/llm-security/vector-embedding-weaknesses.md#34-검색-시점-오염)
- 6.1.5 Availability attacks (e.g., compute, token exhaustion) → [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Unbounded Consumption 3.1 입력·출력 증폭](../../ai-security/llm-security/unbounded-consumption.md#31-입력출력-증폭), [Unbounded Consumption 3.3 지속하기 어려운 비용 (Denial of Wallet)](../../ai-security/llm-security/unbounded-consumption.md#33-지속하기-어려운-비용-denial-of-wallet)

### 6.2 Manage Secure AI Development Lifecycle (AIDLC) and Change Management

관련 문서: [Secure Development Fundamentals](../../security-fundamentals/secure-development/secure-development-fundamentals.md), [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md)

- 6.2.1 Security integration across the AI/ML pipeline and CI/CD environments (e.g., MLOps/LLMOps)
- 6.2.2 Environmental control adaptations (e.g., separation, PoLP, secure API integration)
- 6.2.3 AI-specific change management (e.g., model, dataset, retrieval versioning)
- 6.2.4 Staged rollouts and rollback procedures (e.g., canary deployments) → [AI System Architecture & Lifecycle 5.4 배포 방식](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#54-배포-방식)

### 6.3 Secure AI Supply Chain, Procurement, and Provenance

관련 문서: [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), [Digital Signature (디지털 서명)](../../security-fundamentals/cryptography/digital-signature.md)

- 6.3.1 Third-party vendor risks, certifications, and assessment reports
- 6.3.2 AI acquisition practices, data ownership, licensing, and legal/regulatory considerations → [LLM Supply Chain 6.3 외부 모델 도입 점검표](../../ai-security/llm-security/llm-supply-chain.md#63-외부-모델-도입-점검표)
- 6.3.3 Pedigree and provenance verification (e.g., cryptographic hashing, digital signatures) → [LLM Supply Chain 5.1 예방](../../ai-security/llm-security/llm-supply-chain.md#51-예방)
- 6.3.4 AI Bill of Materials (AIBOM) for hardware, software, and data dependencies → [AI System Architecture & Lifecycle 5.2 수명주기 산출물](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#52-수명주기-산출물), [LLM Supply Chain 5.1 예방](../../ai-security/llm-security/llm-supply-chain.md#51-예방)

### 6.4 Design and Execute AI Security Testing and Red Teaming

관련 문서: [AI Assessment Report](../../ai-security/ai-security-assessment/ai-assessment-report.md), [AI Red Teaming](../../ai-security/ai-security-assessment/ai-red-teaming.md), [AI Security Testing](../../ai-security/ai-security-assessment/ai-security-testing.md), [AI Security Verification Standard](../../ai-security/ai-security-assessment/ai-security-verification-standard.md), [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md), [AI Security Assessment (AI 보안 점검·평가)](../../ai-security/ai-security-assessment/README.md)

- 6.4.1 Scope, objectives, and test scenarios for AI security assessments → [LLM Security in Practice 3.2 점검 절차](../../ai-security/llm-security/llm-security-in-practice.md#32-점검-절차), [AI Security Assessment Fundamentals 3.1 평가 범위](../../ai-security/ai-security-assessment/ai-security-assessment-fundamentals.md#31-평가-범위), [AI Security Checklist](../../ai-security/ai-security-assessment/ai-security-checklist.md)
- 6.4.2 Adversarial testing targeting GenAI, RAG, and Agentic AI architectures → [Prompt Injection 5.3 시험](../../ai-security/llm-security/prompt-injection.md#53-시험), [Improper Output Handling 5.3 시험](../../ai-security/llm-security/improper-output-handling.md#53-시험), [Vector & Embedding Weaknesses 5.3 시험](../../ai-security/llm-security/vector-embedding-weaknesses.md#53-시험), [AI Security Testing 3.5 적대적 시험](../../ai-security/ai-security-assessment/ai-security-testing.md#35-적대적-시험)
- 6.4.3 AI red teaming methodologies → [AI Red Teaming 3.1 범위·목표·교전 규칙](../../ai-security/ai-security-assessment/ai-red-teaming.md#31-범위목표교전-규칙), [AI Red Teaming 3.3 시나리오 설계](../../ai-security/ai-security-assessment/ai-red-teaming.md#33-시나리오-설계)
- 6.4.4 AI-assisted security tools for evaluating AI controls and novel attack paths Artificial Intelligence Security → [AI Red Teaming 3.5 AI 보조 도구](../../ai-security/ai-security-assessment/ai-red-teaming.md#35-ai-보조-도구), [AI Security Testing 3.7 자동화 도구의 쓰임과 한계](../../ai-security/ai-security-assessment/ai-security-testing.md#37-자동화-도구의-쓰임과-한계)

### 6.5 Evaluate, Validate, and Report Assessment Findings

관련 문서: [Risk Scoring (위험 점수화)](../../security-fundamentals/threat-modeling/risk-scoring.md), [AI Security Assessment (AI 보안 점검·평가)](../../ai-security/ai-security-assessment/README.md)

- 6.5.1 Triage of assessment findings (e.g., severity, exploitability, reproducibility, business impact) → [LLM Security in Practice 3.3 발견사항 정리 예](../../ai-security/llm-security/llm-security-in-practice.md#33-발견사항-정리-예), [AI Assessment Report 3.3 심각도와 분류 기준](../../ai-security/ai-security-assessment/ai-assessment-report.md#33-심각도와-분류-기준)
- 6.5.2 Differentiation between security vulnerabilities and model limitations (e.g., hallucinations) → [Misinformation 3.4 보안 피해로 이어지는 경우](../../ai-security/llm-security/misinformation.md#34-보안-피해로-이어지는-경우), [AI Assessment Report 3.4 보안 취약점과 모델 한계의 구분](../../ai-security/ai-security-assessment/ai-assessment-report.md#34-보안-취약점과-모델-한계의-구분)
- 6.5.3 Correlation of findings against industry frameworks (e.g., MITRE ATLAS, OWASP LLM Top 10) → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할), [AI Security Verification Standard 3.5 다른 프레임워크와의 대응](../../ai-security/ai-security-assessment/ai-security-verification-standard.md#35-다른-프레임워크와의-대응), [AI Assessment Report 3.5 프레임워크 대응](../../ai-security/ai-security-assessment/ai-assessment-report.md#35-프레임워크-대응)
- 6.5.4 Documentation of evidence and reproducibility steps → [LLM Security in Practice 3.2 점검 절차](../../ai-security/llm-security/llm-security-in-practice.md#32-점검-절차), [AI Security Assessment Fundamentals 3.4 증거와 결과의 기록](../../ai-security/ai-security-assessment/ai-security-assessment-fundamentals.md#34-증거와-결과의-기록), [AI Assessment Report 3.6 증거와 재현](../../ai-security/ai-security-assessment/ai-assessment-report.md#36-증거와-재현)
- 6.5.5 Risk communication strategies for stakeholders (e.g., technical vs. non-technical) → [AI Assessment Report 3.8 보고 대상별 소통](../../ai-security/ai-security-assessment/ai-assessment-report.md#38-보고-대상별-소통)

### 6.6 Define, Implement, and Validate Mitigations

관련 문서: [Risk Treatment (위험 처리)](../../security-fundamentals/threat-modeling/risk-treatment.md), [AI Security Assessment (AI 보안 점검·평가)](../../ai-security/ai-security-assessment/README.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md)

- 6.6.1 Targeted mitigations (e.g., adversarial training, provenance tracking, data validation) → [Data Poisoning & Backdoors 5.1 예방](../../ai-security/ml-security/ml-data-poisoning-backdoor.md#51-예방), [Adversarial ML Fundamentals 3.4 방어 원칙과 한계](../../ai-security/ml-security/adversarial-ml-fundamentals.md#34-방어-원칙과-한계), [Evasion Attacks 5.1 예방](../../ai-security/ml-security/evasion-attacks.md#51-예방)
- 6.6.2 Filtering, sandboxing, rate limiting, and watermarking → [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일), [AI Security vs Safety 3.5 AI 환경 격리](../../ai-security/fundamentals/ai-security-vs-safety.md#35-ai-환경-격리), [LLM Security in Practice 2.1 통제를 어디에 둘 것인가](../../ai-security/llm-security/llm-security-in-practice.md#21-통제를-어디에-둘-것인가)
- 6.6.3 Mitigation prioritization based on risk feasibility and business context → [AI Assessment Report 3.7 완화 우선순위와 검증](../../ai-security/ai-security-assessment/ai-assessment-report.md#37-완화-우선순위와-검증)
- 6.6.4 Mitigation validation via regression testing → [LLM Security in Practice 3.2 점검 절차](../../ai-security/llm-security/llm-security-in-practice.md#32-점검-절차), [AI Security Testing 3.6 회귀 시험과 재시험](../../ai-security/ai-security-assessment/ai-security-testing.md#36-회귀-시험과-재시험)
- 6.6.5 Continuous monitoring for residual risks → [AI Assessment Report 3.7 완화 우선순위와 검증](../../ai-security/ai-security-assessment/ai-assessment-report.md#37-완화-우선순위와-검증), [AI Security Assessment Fundamentals 3.5 재평가 트리거](../../ai-security/ai-security-assessment/ai-security-assessment-fundamentals.md#35-재평가-트리거)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 6.1 | 5 | 연결 + 보강 예정 |
| 6.2 | 4 | 연결 |
| 6.3 | 4 | 연결 |
| 6.4 | 4 | 연결 |
| 6.5 | 5 | 연결 |
| 6.6 | 5 | 연결 + 보강 예정 |
| 합계 | 27 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
