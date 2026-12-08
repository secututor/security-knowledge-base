# Domain 1. Cloud Concepts, Architecture and Design

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 1의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 1.1 Understand cloud computing concepts

관련 문서: [Cloud Computing Concepts](../../cloud-security/fundamentals/cloud-computing-concepts.md), [Cloud Security Fundamentals (클라우드 보안 기초)](../../cloud-security/fundamentals/README.md)

- 1.1.1 Cloud computing definitions
- 1.1.2 Cloud computing roles and responsibilities (e.g., cloud service customer, Cloud Service Provider (CSP), cloud service partner, cloud service broker, regulator)
- 1.1.3 Essential cloud computing characteristics (e.g., on-demand self-service, broad network access, multi-tenancy, rapid elasticity and scalability, resource pooling, measured service)
- 1.1.4 Building block technologies (e.g., virtualization, storage, networking, databases, orchestration)

### 1.2 Describe cloud reference architecture

관련 문서: [Cloud Computing Concepts](../../cloud-security/fundamentals/cloud-computing-concepts.md), [Secure Cloud Design](../../cloud-security/fundamentals/secure-cloud-design.md), [Cloud Security Fundamentals (클라우드 보안 기초)](../../cloud-security/fundamentals/README.md)

- 1.2.1 Cloud computing activities
- 1.2.2 Cloud service capabilities (e.g., application capability types, platform capability types, infrastructure capability types)
- 1.2.3 Cloud service categories (e.g., Software as a Service (SaaS), Infrastructure as a Service (IaaS), Platform as a Service (PaaS))
- 1.2.4 Cloud deployment models (e.g., public, private, hybrid, community, multi-cloud)
- 1.2.5 Cloud shared considerations (e.g., interoperability, portability, reversibility, availability, security, privacy, resiliency, performance, governance, maintenance and versioning, service levels and service-level agreements (SLA), auditability, regulatory, outsourcing) → [Secure Cloud Design 3.1 공통 고려사항](../../cloud-security/fundamentals/secure-cloud-design.md#31-공통-고려사항)
- 1.2.6 Impact of related technologies (e.g., data science, machine learning, artificial intelligence (AI), blockchain, Internet of Things (IoT), containers, quantum computing, edge computing, confidential computing) → [Secure Cloud Design 3.5 관련 기술의 영향](../../cloud-security/fundamentals/secure-cloud-design.md#35-관련-기술의-영향)

### 1.3 Understand security concepts relevant to cloud computing

관련 문서: [Cryptography in Practice (암호학의 실제 적용)](../../security-fundamentals/cryptography/cryptography-in-practice.md), [Access Control Fundamentals (접근 통제 기초)](../../security-fundamentals/access-control/access-control-fundamentals.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md), [Network Segmentation (네트워크 분리)](../../security-fundamentals/security-architecture/network-segmentation.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Cloud Threats & Risks](../../cloud-security/fundamentals/cloud-threats-risks.md), [Cloud Native Security (클라우드 네이티브 보안)](../../cloud-security/cloud-native/README.md)

- 1.3.1 Cryptography and key management → [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md)
- 1.3.2 Identity and access control (e.g., user access, privilege access, service access) → [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md), [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md), [Cloud IAM Attacks](../../cloud-security/iam/cloud-iam-attacks.md)
- 1.3.3 Data and media sanitization (e.g., overwriting, cryptographic erase)
- 1.3.4 Network security (e.g., network security groups, traffic inspection, geofencing) → [Cloud Network Controls 3.1 보안 그룹과 네트워크 ACL](../../cloud-security/network-security/cloud-network-controls.md#31-보안-그룹과-네트워크-acl), [3.2 클라우드 방화벽과 인라인 검사](../../cloud-security/network-security/cloud-network-controls.md#32-클라우드-방화벽과-인라인-검사), [3.4 지오펜싱](../../cloud-security/network-security/cloud-network-controls.md#34-지오펜싱)
- 1.3.5 Virtualization security (e.g., hypervisor security, container security, ephemeral computing, serverless technology, isolation) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md), [Container Security](../../cloud-security/cloud-native/container-security.md), [Serverless Security](../../cloud-security/cloud-native/serverless-security.md)
- 1.3.6 Common cloud threats → [Cloud Threats & Risks](../../cloud-security/fundamentals/cloud-threats-risks.md)
- 1.3.7 Security hygiene (e.g., patching, baselining, immutable architecture, hardening) → [Cloud Secure Configuration 3.2 보안 위생](../../cloud-security/posture-compliance/cloud-secure-configuration.md#32-보안-위생), [Container Security 3.8 불변 인프라](../../cloud-security/cloud-native/container-security.md#38-불변-인프라), [3.6 호스트 운영체제 강화](../../cloud-security/cloud-native/container-security.md#36-호스트-운영체제-강화)

### 1.4 Understand design principles of secure cloud computing

관련 문서: [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md), [Secure Cloud Design](../../cloud-security/fundamentals/secure-cloud-design.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md), [Secure Development Fundamentals](../../security-fundamentals/secure-development/secure-development-fundamentals.md), [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud)

- 1.4.1 Cloud secure data lifecycle → [Cloud Data Governance 2.1 수명주기 단계별 통제](../../cloud-security/data-protection/cloud-data-governance.md#21-수명주기-단계별-통제)
- 1.4.2 Cloud-based Business Continuity (BC) and Disaster Recovery (DR) planning
- 1.4.3 Business Impact Analysis (BIA) (e.g., Cost-Benefit Analysis (CBA), Return On Investment (ROI)) → [Secure Cloud Design 3.6 비용·편익 판단](../../cloud-security/fundamentals/secure-cloud-design.md#36-비용편익-판단)
- 1.4.4 Functional security requirements (e.g., portability, interoperability, vendor lock-in) → [Secure Cloud Design 3.3 기능적 보안 요구](../../cloud-security/fundamentals/secure-cloud-design.md#33-기능적-보안-요구)
- 1.4.5 Security considerations and responsibilities for different cloud categories (e.g., Software as a Service (SaaS), Infrastructure as a Service (IaaS), Platform as a Service (PaaS))
- 1.4.6 Cloud design patterns (e.g., SANS security principles, Well-Architected Framework, Cloud Security Alliance (CSA) Enterprise Architecture, secure by design) → [Secure Cloud Design 3.4 설계 원칙과 참조 아키텍처](../../cloud-security/fundamentals/secure-cloud-design.md#34-설계-원칙과-참조-아키텍처)
- 1.4.7 DevOps security

### 1.5 Evaluate Cloud Service Providers (CSP)

관련 문서: [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md)

- 1.5.1 Verification against criteria → [Cloud Assurance & Certifications 3.1 기준 대조](../../cloud-security/posture-compliance/cloud-assurance-certifications.md#31-기준-대조), [3.2 범위 확인](../../cloud-security/posture-compliance/cloud-assurance-certifications.md#32-범위-확인)
- 1.5.2 System/subsystem product certifications (e.g., Common Criteria (CC), Federal Information Processing Standard (FIPS) 140-2) → [Cloud Assurance & Certifications 3.5 제품과 암호 모듈 인증](../../cloud-security/posture-compliance/cloud-assurance-certifications.md#35-제품과-암호-모듈-인증)

### 1.6 Comprehend Artificial Intelligence (AI)/Machine Learning (ML)

관련 문서: [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md) (작성 예정)

- 1.6.1 Cloud threat detection and analysis → [Cloud Threat Detection](../../cloud-security/cloud-security-operations/cloud-threat-detection.md), [3.6 기계 학습·AI 기반 탐지의 쓰임과 한계](../../cloud-security/cloud-security-operations/cloud-threat-detection.md#36-기계-학습ai-기반-탐지의-쓰임과-한계)
- 1.6.2 Data source validation and verification
- 1.6.3 Security Orchestration, Automation And Response (SOAR) → [Cloud Incident Response 3.4 대응 자동화](../../cloud-security/cloud-security-operations/cloud-incident-response.md#34-대응-자동화)
- 1.6.4 Ethical concerns
- 1.6.5 Regulatory requirements

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 1.1 | 4 | 연결 |
| 1.2 | 6 | 연결 |
| 1.3 | 7 | 연결 + 보강 예정 |
| 1.4 | 7 | 연결 + 보강 예정 |
| 1.5 | 2 | 연결 |
| 1.6 | 5 | 연결 + 보강 예정 |
| 합계 | 31 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
