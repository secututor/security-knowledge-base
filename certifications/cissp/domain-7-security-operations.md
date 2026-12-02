# Domain 7. Security Operations

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

ISC2 CISSP 시험 Domain 7의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.
> 완성된 형태는 [Domain 5. Identity and Access Management (IAM)](domain-5-identity-and-access-management.md)에서 볼 수 있다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 7.1 Understand and comply with investigations

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md), 이 페이지에서 직접 설명 (작성 예정)

- 7.1.1 Evidence collection and handling
- 7.1.2 Reporting and documentation
- 7.1.3 Investigative techniques
- 7.1.4 Digital forensics tools, tactics, and procedures
- 7.1.5 Artifacts (e.g., data, computer, network, mobile device)

### 7.2 Conduct logging and monitoring activities

관련 문서: [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md), [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md)

- 7.2.1 Intrusion detection and prevention (IDPS)
- 7.2.2 Security information and event management (SIEM)
- 7.2.3 Continuous monitoring and tuning
- 7.2.4 Egress monitoring
- 7.2.5 Log management
- 7.2.6 Threat intelligence (e.g., threat feeds, threat hunting)
- 7.2.7 User and Entity Behavior Analytics (UEBA)

### 7.3 Perform configuration management (CM) (e.g., provisioning, baselining, automation)

관련 문서: [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), 이 페이지에서 직접 설명 (작성 예정)

### 7.4 Apply foundational security operations concepts

관련 문서: [Least Privilege](../../security-fundamentals/access-control/least-privilege.md), [PAM](../../security-fundamentals/access-control/pam.md), [RBAC](../../security-fundamentals/access-control/rbac.md), 이 페이지에서 직접 설명 (작성 예정)

- 7.4.1 Need-to-know/least privilege
- 7.4.2 Segregation of Duties (SoD) and responsibilities
- 7.4.3 Privileged account management
- 7.4.4 Job rotation
- 7.4.5 Service-level agreements (SLA)

### 7.5 Apply resource protection

관련 문서: [Media Sanitization 3.6 매체 관리](../../security-fundamentals/asset-data-security/media-sanitization.md#36-매체-관리), [Media Sanitization 3.1 Clear·Purge·Destroy](../../security-fundamentals/asset-data-security/media-sanitization.md#31-clearpurgedestroy), [Data Lifecycle & States 2.2 세 가지 상태](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#22-세-가지-상태), [Cryptography in Practice](../../security-fundamentals/cryptography/cryptography-in-practice.md)

- 7.5.1 Media management
- 7.5.2 Media protection techniques
- 7.5.3 Data at rest/data in transit

### 7.6 Conduct incident management

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 7.6.1 Detection
- 7.6.2 Response
- 7.6.3 Mitigation
- 7.6.4 Reporting
- 7.6.5 Recovery
- 7.6.6 Remediation
- 7.6.7 Lessons learned

### 7.7 Operate and maintain detection and preventative measures

관련 문서: [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), Network Security (작성 예정)

- 7.7.1 Firewalls (e.g., next generation, web application, network)
- 7.7.2 Intrusion detection systems (IDS) and intrusion prevention systems (IPS)
- 7.7.3 Whitelisting/blacklisting
- 7.7.4 Third-party provided security services
- 7.7.5 Sandboxing
- 7.7.6 Honeypots/honeynets
- 7.7.7 Anti-malware
- 7.7.8 Machine learning and artificial intelligence (AI) based tools

### 7.8 Implement and support patch and vulnerability management

관련 문서: [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)

### 7.9 Understand and participate in change management processes

관련 문서: 이 페이지에서 직접 설명 (작성 예정)

### 7.10 Implement recovery strategies

관련 문서: [Recovery Strategies](../../security-fundamentals/business-continuity/recovery-strategies.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md)

- 7.10.1 Backup storage strategies (e.g., cloud storage, onsite, offsite)
- 7.10.2 Recovery site strategies (e.g., cold vs. hot, resource capacity agreements)
- 7.10.3 Multiple processing sites
- 7.10.4 System resilience, high availability (HA), Quality of Service (QoS), and fault tolerance

### 7.11 Implement disaster recovery (DR) processes

관련 문서: [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 7.11.1 Response
- 7.11.2 Personnel
- 7.11.3 Communications (e.g., methods)
- 7.11.4 Assessment
- 7.11.5 Restoration
- 7.11.6 Training and awareness
- 7.11.7 Lessons learned

### 7.12 Test disaster recovery plans (DRP)

관련 문서: [BC & DR Testing & Exercises](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md)

- 7.12.1 Read-through/tabletop
- 7.12.2 Walkthrough
- 7.12.3 Simulation
- 7.12.4 Parallel
- 7.12.5 Full interruption
- 7.12.6 Communications (e.g., stakeholders, test status, regulators)

### 7.13 Participate in Business Continuity (BC) planning and exercises

관련 문서: [Business Continuity Fundamentals](../../security-fundamentals/business-continuity/business-continuity-fundamentals.md), [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md), [BC & DR Testing & Exercises](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md), [Business Continuity in Practice](../../security-fundamentals/business-continuity/business-continuity-in-practice.md)

### 7.14 Implement and manage physical security

관련 문서: Physical Security (작성 예정)

- 7.14.1 Perimeter security controls
- 7.14.2 Internal security controls

### 7.15 Address personnel safety and security concerns

관련 문서: 이 페이지에서 직접 설명 (작성 예정)

- 7.15.1 Travel
- 7.15.2 Security training and awareness (e.g., insider threat, social media impacts, two-factor authentication (2FA) fatigue)
- 7.15.3 Emergency management
- 7.15.4 Duress

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서나 이 페이지의 직접 설명으로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 7.1 | 5 | 연결 + 보강 예정 |
| 7.2 | 7 | 연결 |
| 7.3 | 0 | 연결 + 보강 예정 |
| 7.4 | 5 | 연결 + 보강 예정 |
| 7.5 | 3 | 연결 |
| 7.6 | 7 | 연결 |
| 7.7 | 8 | 연결 + 보강 예정 |
| 7.8 | 0 | 연결 |
| 7.9 | 0 | 직접 설명 예정 |
| 7.10 | 4 | 연결 |
| 7.11 | 7 | 연결 |
| 7.12 | 6 | 연결 |
| 7.13 | 0 | 연결 |
| 7.14 | 2 | 작성 예정 |
| 7.15 | 4 | 직접 설명 예정 |

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
