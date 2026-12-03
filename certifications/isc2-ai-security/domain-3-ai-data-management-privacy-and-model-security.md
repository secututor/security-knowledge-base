# Domain 3. AI Data Management, Privacy, and Model Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 19%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 3.1 Establish AI Data Governance, Lineage, and Accountability

관련 문서: [Asset & Data Security Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md), [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 3.1.1 Data ownership roles (e.g., information owner, steward, controller)
- 3.1.2 Data sovereignty and cross-border residency requirements
- 3.1.3 Data classification, tagging, and sensitive data impact assessments
- 3.1.4 Data provenance, lineage, and sourcing (e.g., real vs. synthetic)
- 3.1.5 Chain-of-custody controls
- 3.1.6 AI data lifecycle (e.g., collection, validation, transformation, retention, archiving, deletion)

### 3.2 Implement Data Privacy and Compliance Controls

관련 문서: [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md)

- 3.2.1 Privacy by Design principles (e.g., consent, purpose limitation, lawful usage, data minimization)
- 3.2.2 Data protection techniques (e.g., tokenization, anonymization, differential privacy, masking, noise injection)
- 3.2.3 Global privacy regulations (e.g., General Data Protection Regulation (GDPR), Health Insurance Portability and Accountability Act (HIPAA), Payment Card Industry Data Security Standard (PCI DSS))
- 3.2.4 AI-specific privacy challenges (e.g., unintentional bias, right to erasure)

### 3.3 Secure AI Training Data and Datasets

관련 문서: [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md) (작성 예정)

- 3.3.1 Training data integrity
- 3.3.2 Mitigation of data poisoning, backdoors, and extraction threats
- 3.3.3 Protection against unauthorized label modification and malicious datasets
- 3.3.4 Dataset tampering and versioning
- 3.3.5 Recursive training data security and synthetic data trustworthiness Artificial Intelligence Security

### 3.4 Apply Cryptographic and Data Protection Solutions

관련 문서: [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md), [ABAC & PBAC (속성·정책 기반 접근 통제(Access Control))](../../security-fundamentals/access-control/abac-pbac.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md)

- 3.4.1 Data Security Posture Management (DSPM)
- 3.4.2 Data Loss Prevention (DLP) and semantic filtering on AI inputs/outputs
- 3.4.3 Encryption for data states (e.g., in use, in transit, at rest)
- 3.4.4 Key management lifecycle (e.g., Key Management Service (KMS), Bring Your Own Keys (BYOK), secret management, key rotation)
- 3.4.5 Purpose-based and restricted data access controls (e.g., Agentic AI data catalogs)
- 3.4.6 Media sanitization on high-density AI storage (e.g., cryptographic erasure, micro-shredding)

### 3.5 Manage AI Model Lifecycle and Security Governance

관련 문서: [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md) (작성 예정), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md) (작성 예정)

- 3.5.1 Model governance (e.g., ownership, risk classification, approval workflows)
- 3.5.2 Model documentation and approved model registries (e.g., model cards)
- 3.5.3 Model deployment pipeline security (e.g., validation, packaging, serving, credential management)
- 3.5.4 Input/output sanitization, updates, and rollback procedures
- 3.5.5 Security lifecycle monitoring (e.g., model drift, bias tracking, anomaly detection)
- 3.5.6 Privacy-preserving audit trails for AI data events

### 3.6 Ensure Model Confidentiality, Integrity, and Availability

관련 문서: [Digital Signature (디지털 서명)](../../security-fundamentals/cryptography/digital-signature.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md) (작성 예정)

- 3.6.1 Model confidentiality (e.g., secure model weights, algorithms, IP)
- 3.6.2 Model extraction prevention
- 3.6.3 Model watermarking and fingerprinting
- 3.6.4 Model integrity (e.g., model signing, hashing, version control)
- 3.6.5 Model availability controls (e.g., rate limiting, quota enforcement, graceful degradation)

### 3.7 Assess AI Data and Model Supply Chain Risks

관련 문서: [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md) (작성 예정)

- 3.7.1 Supply chain risk assessments for third-party, open, and public datasets
- 3.7.2 Provenance and authenticity verification for third-party vendors
- 3.7.3 Risks associated with foundation and pre-trained models Artificial Intelligence Security

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 3.1 | 6 | 연결 |
| 3.2 | 4 | 연결 |
| 3.3 | 5 | 작성 예정 |
| 3.4 | 6 | 연결 |
| 3.5 | 6 | 연결 + 보강 예정 |
| 3.6 | 5 | 연결 + 보강 예정 |
| 3.7 | 3 | 연결 + 보강 예정 |
| 합계 | 35 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
