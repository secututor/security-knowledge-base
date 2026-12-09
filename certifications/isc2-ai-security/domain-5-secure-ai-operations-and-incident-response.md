# Domain 5. Secure AI Operations and Incident Response (IR)

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 5의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 19%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 5.1 Establish AI SecOps Foundations and Operational Readiness

관련 문서: [Security Operations Fundamentals](../../security-fundamentals/security-operations/security-operations-fundamentals.md), [Least Privilege (최소 권한)](../../security-fundamentals/access-control/least-privilege.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 5.1.1 Core security principles in AI operations (e.g., Principle of Least Privilege (PoLP), Separation of Duties (SoD))
- 5.1.2 AI operational roles and responsibilities (e.g., model owners, data owners)
- 5.1.3 Release requirements (e.g., human override baselines, reject rate thresholds)
- 5.1.4 Operational playbooks, runbooks, and tabletop simulations (e.g., data poisoning, model tampering)
- 5.1.5 Configuration Management (CM), automated model updates, and configuration drift tracking

### 5.2 Monitor, Log, and Collect AI Security Telemetry

관련 문서: [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md)

- 5.2.1 AI telemetry data (e.g., prompts, completions, embeddings, tool calls, Application Programming Interface (API) traffic)
- 5.2.2 AI event correlation across Security Information and Event Management (SIEM), Security Orchestration, Automation and Response (SOAR), and threat intelligence pipelines
- 5.2.3 Log integrity and evidence documentation
- 5.2.4 Privacy-preserving telemetry masking → [Sensitive Information Disclosure 5.1 예방](../../ai-security/llm-security/sensitive-information-disclosure.md#51-예방)
- 5.2.5 Real-time monitoring of AI behavior, performance drift, and agent actions → [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../../ai-security/fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하)

### 5.3 Detect Runtime Threats, Misuse, and Compromises

관련 문서: [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 5.3.1 Runtime threat detection (e.g., inputs, prompts, retrieval chains, outputs, resource consumption) → [Prompt Injection 5.2 탐지](../../ai-security/llm-security/prompt-injection.md#52-탐지), [Improper Output Handling 5.2 탐지](../../ai-security/llm-security/improper-output-handling.md#52-탐지)
- 5.3.2 AI access and agency misuse (e.g., unauthorized identities, over-privileged agents) → [Excessive Agency 5.2 탐지](../../ai-security/llm-security/excessive-agency.md#52-탐지)
- 5.3.3 Secret exposure and tool execution anomalies → [Sensitive Information Disclosure 5.2 탐지](../../ai-security/llm-security/sensitive-information-disclosure.md#52-탐지), [Excessive Agency 5.2 탐지](../../ai-security/llm-security/excessive-agency.md#52-탐지), [Hidden Context Exposure 5.2 탐지](../../ai-security/llm-security/hidden-context-exposure.md#52-탐지)
- 5.3.4 AI asset and lifecycle integrity (e.g., data, knowledge bases, models, deployment pipelines) → [Vector & Embedding Weaknesses 5.2 탐지](../../ai-security/llm-security/vector-embedding-weaknesses.md#52-탐지), [Data & Model Poisoning 5.2 탐지](../../ai-security/llm-security/data-model-poisoning.md#52-탐지)
- 5.3.5 AI-driven security operations (e.g., User and Entity Behavior Analytics (UEBA), automated alert triage, threat hunting) Artificial Intelligence Security

### 5.4 Manage AI Vulnerabilities and Asset Posture

관련 문서: [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Risk Scoring (위험 점수화)](../../security-fundamentals/threat-modeling/risk-scoring.md)

- 5.4.1 Model vulnerability and exposure registers
- 5.4.2 Context and consequence prioritization
- 5.4.3 Patch management for AI pipelines, dependencies, and open-source components
- 5.4.4 Compensating controls and strict usage restrictions for legacy models
- 5.4.5 Continuous AI security reviews and posture assurance metrics

### 5.5 Respond to and Contain AI Security Incidents

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 5.5.1 AI-specific triage taxonomy (e.g., prompt injection, jailbreaking, data poisoning, model theft) → [Prompt Injection 6.2 OWASP 범위와 관련 위험과의 경계](../../ai-security/llm-security/prompt-injection.md#62-owasp-범위와-관련-위험과의-경계)
- 5.5.2 Multi-disciplinary escalation paths (e.g., SecOps, MLOps, data science, legal, compliance)
- 5.5.3 AI-specific containment actions (e.g., model rollback, endpoint isolation, rate limiting) → [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방)
- 5.5.4 Pipeline suspension and agent termination
- 5.5.5 Preservation of investigative artifacts (e.g., model states, weights, configurations, dataset snapshots)

### 5.6 Investigate, Eradicate, and Perform Forensics on AI Incidents

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md)

- 5.6.1 Attack kill chain reconstruction (e.g., data poisoning, untrusted tool outputs) → [Prompt Injection 3.2 간접 프롬프트 인젝션](../../ai-security/llm-security/prompt-injection.md#32-간접-프롬프트-인젝션)
- 5.6.2 Root Cause Analysis (RCA), forensics, and timeline tracking
- 5.6.3 Threat actor attribution
- 5.6.4 Threat eradication (e.g., data sanitization, model retraining, patching vulnerabilities) → [Data & Model Poisoning 5.3 시험과 대응](../../ai-security/llm-security/data-model-poisoning.md#53-시험과-대응)
- 5.6.5 Safety regression testing prior to production reintroduction

### 5.7 Execute Recovery, Business Continuity (BC), and Post-Incident Reviews

관련 문서: [Business Continuity in Practice 3.4 AI](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#34-ai), [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md), [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md)

- 5.7.1 Recovery strategies (e.g., trusted model rollback, clean checkpoint restoration, vector-store recovery) → [Data & Model Poisoning 5.3 시험과 대응](../../ai-security/llm-security/data-model-poisoning.md#53-시험과-대응)
- 5.7.2 AI circuit breakers and kill switches → [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방)
- 5.7.3 Business Continuity and Disaster Recovery (BC/DR) plans and critical AI dependency mapping
- 5.7.4 Post-incident reviews, lessons learned, and Tactics, Techniques, and Procedures (TTP) register updates
- 5.7.5 Secure decommissioning, disposal, and remediation (e.g., machine unlearning, model termination) Artificial Intelligence Security → [ML Security in Practice 3.3 머신 언러닝](../../ai-security/ml-security/ml-security-in-practice.md#33-머신-언러닝)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 5.1 | 5 | 연결 |
| 5.2 | 5 | 연결 |
| 5.3 | 5 | 연결 + 보강 예정 |
| 5.4 | 5 | 연결 |
| 5.5 | 5 | 연결 |
| 5.6 | 5 | 연결 |
| 5.7 | 5 | 연결 |
| 합계 | 35 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
