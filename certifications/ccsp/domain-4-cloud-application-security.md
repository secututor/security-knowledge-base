# Domain 4. Cloud Application Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 4의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 16%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 4.1 Advocate training and awareness for application security

관련 문서: [Web & Application Security (웹·애플리케이션 보안)](../../security-fundamentals/web-app-security/README.md), [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md)

- 4.1.1 Cloud development basics → [Cloud Application Development 3.1 클라우드 개발 기초](../../cloud-security/cloud-native/cloud-application-development.md#31-클라우드-개발-기초)
- 4.1.2 Common pitfalls → [Cloud Application Development 3.2 흔한 실수](../../cloud-security/cloud-native/cloud-application-development.md#32-흔한-실수)
- 4.1.3 Common cloud vulnerabilities (e.g., Open Web Application Security Project (OWASP) Top-10, Application Security Verification Standard (ASVS), Top 10 Application Programming Interface (API), Top 10 for Large Language Model Applications, SANS Top-25)

### 4.2 Describe the Secure Software Development Life Cycle (SDLC) process

관련 문서: [Secure Development Fundamentals](../../security-fundamentals/secure-development/secure-development-fundamentals.md), [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md)

- 4.2.1 Business requirements
- 4.2.2 Phases and methodologies (e.g., design, code, test, maintain, waterfall vs. agile)

### 4.3 Apply the Secure Software Development Life Cycle (SDLC)

관련 문서: [Threat Modeling (위협 모델링)](../../security-fundamentals/threat-modeling/README.md), [Secure Coding](../../security-fundamentals/secure-development/secure-coding.md), [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [Cloud Threats & Risks](../../cloud-security/fundamentals/cloud-threats-risks.md)

- 4.3.1 Cloud-specific risks (e.g., shared technology issues, Cloud Service Provider (CSP) insider threats, lack of visibility and control, legal and jurisdiction issues) → [Cloud Threats & Risks 2.1 클라우드 고유 위험](../../cloud-security/fundamentals/cloud-threats-risks.md#21-클라우드-고유-위험)
- 4.3.2 Threat modeling (e.g., Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege (STRIDE), Disaster, Reproducibility, Exploitability, Affected Users, and Discoverability (DREAD), Architecture, Threats, Attack Surfaces, and Mitigations (ATASM), Process for Attack Simulation and Threat Analysis (PASTA))
- 4.3.3 Avoid common vulnerabilities during development
- 4.3.4 Secure coding (e.g., Open Web Application Security Project (OWASP) Application Security Verification Standard (ASVS), Software Assurance Forum for Excellence in Code (SAFECode))
- 4.3.5 Software Configuration Management (CM) and versioning → [Cloud Application Development 3.3 인프라 코드와 구성 관리](../../cloud-security/cloud-native/cloud-application-development.md#33-인프라-코드와-구성-관리), [3.4 버전 관리](../../cloud-security/cloud-native/cloud-application-development.md#34-버전-관리)

### 4.4 Apply cloud software assurance and validation

관련 문서: [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md)

- 4.4.1 Functional and non-functional testing (e.g., Continuous Integration And Continuous Delivery (CI/CD) processes) → [Cloud Application Development 3.6 기능 시험과 비기능 시험](../../cloud-security/cloud-native/cloud-application-development.md#36-기능-시험과-비기능-시험)
- 4.4.2 Security testing methodologies (e.g., blackbox, whitebox, Software Composition Analysis (SCA), Interactive Application Security Testing (IAST), Static Application Security Testing (SAST), Dynamic Application Security Testing (DAST))
- 4.4.3 Quality Assurance (QA)
- 4.4.4 Abuse case testing

### 4.5 Use verified secure software

관련 문서: [API Security (API 보안)](../../security-fundamentals/web-app-security/api-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md)

- 4.5.1 Securing Application Programming Interfaces (API)
- 4.5.2 Supply-chain management (e.g., vendor assessment, integrity, authenticity, licensing)
- 4.5.3 Third-party software management → [Cloud Application Development 3.7 외부 소프트웨어와 연동의 관리](../../cloud-security/cloud-native/cloud-application-development.md#37-외부-소프트웨어와-연동의-관리)
- 4.5.4 Validated open-source software

### 4.6 Comprehend and apply the specifics of cloud application architecture

관련 문서: [Web & Application Security (웹·애플리케이션 보안)](../../security-fundamentals/web-app-security/README.md), [Cryptography in Practice (암호학의 실제 적용)](../../security-fundamentals/cryptography/cryptography-in-practice.md), [Cloud Native Security (클라우드 네이티브 보안)](../../cloud-security/cloud-native/README.md)

- 4.6.1 Supplemental security components (e.g., Web Application Firewall (WAF), Database Activity Monitoring (DAM), Extensible Markup Language (XML) firewalls, Application Programming Interface (API) gateway, load balancer) → [Cloud Network Controls 3.6 관리형 WAF](../../cloud-security/network-security/cloud-network-controls.md#36-관리형-waf), [3.7 부하 분산기](../../cloud-security/network-security/cloud-network-controls.md#37-부하-분산기), [3.8 API 게이트웨이와 XML 방화벽](../../cloud-security/network-security/cloud-network-controls.md#38-api-게이트웨이와-xml-방화벽), [3.9 데이터베이스 활동 모니터링](../../cloud-security/network-security/cloud-network-controls.md#39-데이터베이스-활동-모니터링)
- 4.6.2 Cryptography
- 4.6.3 Sandboxing → [Container Security 3.5 샌드박스](../../cloud-security/cloud-native/container-security.md#35-샌드박스)
- 4.6.4 Application virtualization and orchestration (e.g., microservices, containers, docker, Kubernetes) → [Container Security](../../cloud-security/cloud-native/container-security.md), [Kubernetes Security](../../cloud-security/cloud-native/kubernetes-security.md), [Microservices & Service Mesh](../../cloud-security/cloud-native/microservices-service-mesh.md)

### 4.7 Design appropriate Identity and Access Management (IAM) solutions

관련 문서: [PKI & Identity (PKI·신원·인증)](../../security-fundamentals/pki-identity/README.md), [Access Control (접근 통제)](../../security-fundamentals/access-control/README.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md), [Cloud Federation & Workload Identity](../../cloud-security/iam/cloud-federation-workload-identity.md)

- 4.7.1 Federated identity
- 4.7.2 Identity Providers (IdP)
- 4.7.3 Single Sign-On (SSO)
- 4.7.4 Multi-Factor Authentication (MFA)
- 4.7.5 Cloud Access Security Broker (CASB)
- 4.7.6 Secrets, key, and certificate management → [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md), [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 4.1 | 3 | 연결 |
| 4.2 | 2 | 연결 |
| 4.3 | 5 | 연결 |
| 4.4 | 4 | 연결 |
| 4.5 | 4 | 연결 |
| 4.6 | 4 | 연결 + 보강 예정 |
| 4.7 | 6 | 연결 |
| 합계 | 28 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
