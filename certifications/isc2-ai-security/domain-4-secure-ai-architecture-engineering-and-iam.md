# Domain 4. Secure AI Architecture, Engineering, and Identity and Access Management (IAM)

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 4의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 18%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 4.1 Apply AI Architecture and Secure Design Principles

관련 문서: [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md), [Defense in Depth (심층 방어)](../../security-fundamentals/security-architecture/defense-in-depth.md), [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md), [Threat Modeling Fundamentals (위협 모델링 기초)](../../security-fundamentals/threat-modeling/threat-modeling-fundamentals.md), [API Security (API 보안)](../../security-fundamentals/web-app-security/api-security.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 4.1.1 AI-specific security strategies (e.g., Zero Trust (ZT), Defense-in-Depth (DiD), Privacy-by-Design, Secure Defaults) → [AI Attack Surface & Threat Model 3.6 AI에서의 제로 트러스트](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#36-ai에서의-제로-트러스트)
- 4.1.2 AI threat modeling across architectural components (e.g., Retrieval Augmented Generation (RAG), vector databases, inference) → [AI Attack Surface & Threat Model 3.5 AI 위협 모델링 절차](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#35-ai-위협-모델링-절차), [AI Attack Surface & Threat Model 3.1 구성 요소별 공격 표면](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#31-구성-요소별-공격-표면), [Vector & Embedding Weaknesses 2.1 공통 구조 — 가까움은 신뢰가 아니다](../../ai-security/llm-security/vector-embedding-weaknesses.md#21-공통-구조--가까움은-신뢰가-아니다)
- 4.1.3 Architectural trade-offs (e.g., latency vs. explainability vs. cost) → [AI Infrastructure Fundamentals 3.5 구조적 절충](../../ai-security/ai-infrastructure-security/ai-infrastructure-fundamentals.md#35-구조적-절충)
- 4.1.4 Build vs. buy evaluations (e.g., hosted vs. self-managed) → [AI Infrastructure Fundamentals 3.2 배포 형태와 선택 기준](../../ai-security/ai-infrastructure-security/ai-infrastructure-fundamentals.md#32-배포-형태와-선택-기준)
- 4.1.5 Secure integration for tools, Application Programming Interfaces (API), and plugins (e.g., Model Context Protocol (MCP), Agent-to-Agent (A2A)) → [Agentic AI Systems 3.1 도구 호출](../../ai-security/fundamentals/agentic-ai-systems.md#31-도구-호출), [Agentic AI Systems 3.2 도구 연결 프로토콜](../../ai-security/fundamentals/agentic-ai-systems.md#32-도구-연결-프로토콜), [Excessive Agency 3.4 도구 연결 프로토콜의 권한 문제](../../ai-security/llm-security/excessive-agency.md#34-도구-연결-프로토콜의-권한-문제)

### 4.2 Architect Secure AI Infrastructure and Platforms

관련 문서: [Network Segmentation (네트워크 분리)](../../security-fundamentals/security-architecture/network-segmentation.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [AI Infrastructure Security (AI 인프라 보안)](../../ai-security/ai-infrastructure-security/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md)

- 4.2.1 Hardening of cloud, on-premises, and hybrid AI deployments → [AI Infrastructure Fundamentals 3.4 기본 하드닝](../../ai-security/ai-infrastructure-security/ai-infrastructure-fundamentals.md#34-기본-하드닝)
- 4.2.2 Isolation and sandboxing for AI training and inference workloads → [AI Security vs Safety 3.5 AI 환경 격리](../../ai-security/fundamentals/ai-security-vs-safety.md#35-ai-환경-격리), [Model Serving & Inference Security 3.4 워크로드 격리와 샌드박스](../../ai-security/ai-infrastructure-security/model-serving-inference-security.md#34-워크로드-격리와-샌드박스)
- 4.2.3 Availability controls against resource exhaustion (e.g., rate limiting, compute throttling) → [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방), [Model Serving & Inference Security 3.2 요청 제한과 가용성 통제](../../ai-security/ai-infrastructure-security/model-serving-inference-security.md#32-요청-제한과-가용성-통제)
- 4.2.4 Isolated accelerator capacity → [AI System Architecture & Lifecycle 3.9 AI 하드웨어 인프라](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#39-ai-하드웨어-인프라)
- 4.2.5 Physical and environmental security (e.g., data center power, cooling, rack security, fire suppression) → [Physical Security in Practice 3.4](../../security-fundamentals/physical-security/physical-security-in-practice.md#34-ai-연산-시설)

### 4.3 Secure Data and Model Deployment Pipelines (e.g., MLOps/LLMOps)

관련 문서: [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [AI Infrastructure Security (AI 인프라 보안)](../../ai-security/ai-infrastructure-security/README.md)

- 4.3.1 Secure Continuous Integration and Continuous Delivery (CI/CD) and model deployment pipelines (e.g., packaging, containerization) → [AI System Architecture & Lifecycle 3.7 학습에서 운영까지](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#37-학습에서-운영까지), [MLOps & LLMOps Pipeline Security 3.6 배포 파이프라인](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#36-배포-파이프라인)
- 4.3.2 Integrity and confidentiality controls for data ingestion and transformation → [Data & Model Poisoning 5.1 예방](../../ai-security/llm-security/data-model-poisoning.md#51-예방), [MLOps & LLMOps Pipeline Security 3.2 데이터 수집·변환의 무결성과 계보](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#32-데이터-수집변환의-무결성과-계보)
- 4.3.3 Lineage tracking for fine-tuning → [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보), [MLOps & LLMOps Pipeline Security 3.2 데이터 수집·변환의 무결성과 계보](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#32-데이터-수집변환의-무결성과-계보)
- 4.3.4 Validation checkpoints and pipeline gating patterns → [MLOps & LLMOps Pipeline Security 3.4 평가와 검증 게이트](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#34-평가와-검증-게이트)
- 4.3.5 Data unlearning capabilities for trained artifacts Artificial Intelligence Security → [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기), [ML Security in Practice 3.3 머신 언러닝](../../ai-security/ml-security/ml-security-in-practice.md#33-머신-언러닝), [MLOps & LLMOps Pipeline Security 3.9 삭제 요구와 파이프라인](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#39-삭제-요구와-파이프라인)

### 4.4 Design and Implement AI Guardrails and Controls

관련 문서: [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 4.4.1 AI input/output handling (e.g., prompt sanitization, content filtering, context boundary validation) → [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일), [Prompt Injection 5.1 예방](../../ai-security/llm-security/prompt-injection.md#51-예방), [Improper Output Handling 5.1 예방](../../ai-security/llm-security/improper-output-handling.md#51-예방), [Hidden Context Exposure 5.1 예방](../../ai-security/llm-security/hidden-context-exposure.md#51-예방)
- 4.4.2 Architectural guardrails for autonomous AI behavior (e.g., harness, orchestration) → [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일), [LLM Security in Practice 2.1 통제를 어디에 둘 것인가](../../ai-security/llm-security/llm-security-in-practice.md#21-통제를-어디에-둘-것인가)
- 4.4.3 Functional, performance, and load testing → [AI Security Testing 3.2 기능·성능 시험의 보안 관점](../../ai-security/ai-security-assessment/ai-security-testing.md#32-기능성능-시험의-보안-관점), [AI Security Testing 3.3 부하·스트레스·예외 처리 시험](../../ai-security/ai-security-assessment/ai-security-testing.md#33-부하스트레스예외-처리-시험)
- 4.4.4 Stress testing and exception handling validation → [AI Security Testing 3.3 부하·스트레스·예외 처리 시험](../../ai-security/ai-security-assessment/ai-security-testing.md#33-부하스트레스예외-처리-시험)

### 4.5 Implement AI Identification and Authentication Strategies

관련 문서: [Identity Fundamentals (신원·인증·인가(Authorization) 기초)](../../security-fundamentals/pki-identity/identity-fundamentals.md), [Workload Identity (워크로드 신원)](../../security-fundamentals/pki-identity/workload-identity.md), [Token Security (토큰 보안)](../../security-fundamentals/pki-identity/token-security.md), [Federation & SSO (연합 인증과 SSO)](../../security-fundamentals/pki-identity/federation-sso.md), [Authentication Methods (인증 방식)](../../security-fundamentals/pki-identity/authentication-methods.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md)

- 4.5.1 Classification of human vs. non-human identities (e.g., workloads, agents, services, tools)
- 4.5.2 Identity architectures for non-repudiation and verified accountability
- 4.5.3 Machine-to-Machine (M2M) authentication protocols and API tokens
- 4.5.4 Federated identities, Multi-Factor Authentication (MFA), and Single Sign-On (SSO)
- 4.5.5 Secrets and key management for AI platforms → [Model & Data Asset Protection 3.4 비밀 관리](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#34-비밀-관리)

### 4.6 Design and Enforce AI Authorization and Access Controls

관련 문서: [Least Privilege (최소 권한)](../../security-fundamentals/access-control/least-privilege.md), [RBAC (역할 기반 접근 통제)](../../security-fundamentals/access-control/rbac.md), [ABAC & PBAC (속성·정책 기반 접근 통제)](../../security-fundamentals/access-control/abac-pbac.md), [PAM (특권 접근 관리)](../../security-fundamentals/access-control/pam.md), [Authorization Attacks (인가 공격)](../../security-fundamentals/access-control/authorization-attacks.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 4.6.1 Principle of Least Privilege (PoLP) and Separation of Duties (SoD) across AI models and agentic workflows → [Excessive Agency 5.1 예방](../../ai-security/llm-security/excessive-agency.md#51-예방)
- 4.6.2 Authorization methodologies and Just-in-Time (JIT) access (e.g., Role-Based Access Control (RBAC), Attribute-Based Access Control (ABAC), Policy-Based Access Control (PBAC))
- 4.6.3 Execution boundaries and API scope limitations → [Agentic AI Systems 3.7 권한과 격리 설계의 출발점](../../ai-security/fundamentals/agentic-ai-systems.md#37-권한과-격리-설계의-출발점), [Excessive Agency 6.3 도구 위험도 매트릭스](../../ai-security/llm-security/excessive-agency.md#63-도구-위험도-매트릭스)
- 4.6.4 Prevention of excessive agency, over-delegation, and lateral movement by autonomous agents → [Excessive Agency 2.2 세 가지 과도함 — 기능·권한·자율성](../../ai-security/llm-security/excessive-agency.md#22-세-가지-과도함--기능권한자율성), [Excessive Agency 3.2 과도한 권한 — 넓은 자격 증명과 Confused Deputy](../../ai-security/llm-security/excessive-agency.md#32-과도한-권한--넓은-자격-증명과-confused-deputy)

### 4.7 Manage Identity Lifecycle and Auditing

관련 문서: [Enterprise Identity (기업 디렉터리와 인증)](../../security-fundamentals/pki-identity/enterprise-identity.md), [Least Privilege (최소 권한)](../../security-fundamentals/access-control/least-privilege.md), [Security Logging](../../security-fundamentals/security-operations/security-logging.md)

- 4.7.1 AI identity inventories (e.g., human, non-human)
- 4.7.2 Provisioning and deprovisioning transitions
- 4.7.3 Periodic access reviews and Identity Security Posture Management (ISPM)
- 4.7.4 Audit of AI resource utilization (e.g., token accounting, rate limits, session time-outs) Artificial Intelligence Security → [Unbounded Consumption 5.2 탐지](../../ai-security/llm-security/unbounded-consumption.md#52-탐지)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 4.1 | 5 | 연결 + 보강 예정 |
| 4.2 | 5 | 연결 + 보강 예정 |
| 4.3 | 5 | 연결 + 보강 예정 |
| 4.4 | 4 | 연결 + 보강 예정 |
| 4.5 | 5 | 연결 |
| 4.6 | 4 | 연결 + 보강 예정 |
| 4.7 | 4 | 연결 |
| 합계 | 32 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
