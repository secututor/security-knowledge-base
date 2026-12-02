# Domain 6. Security Assessment and Testing

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

ISC2 CISSP 시험 Domain 6의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 12%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.
> 완성된 형태는 [Domain 5. Identity and Access Management (IAM)](domain-5-identity-and-access-management.md)에서 볼 수 있다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 6.1 Design and validate assessment, test, and audit strategies

관련 문서: [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Compliance & Audit 3.1 감사의 종류](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#31-감사의-종류), [3.2 통제 평가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#32-통제-평가), 이 페이지에서 직접 설명 (작성 예정)

- 6.1.1 Internal (e.g., within organization control)
- 6.1.2 External (e.g., outside organization control)
- 6.1.3 Third-party (e.g., outside of enterprise control)
- 6.1.4 Location (e.g., on-premise, cloud, hybrid)

### 6.2 Conduct security controls testing

관련 문서: [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Security Logging](../../security-fundamentals/security-operations/security-logging.md)

- 6.2.1 Vulnerability assessment
- 6.2.2 Penetration testing (e.g., red, blue, and/or purple team exercises)
- 6.2.3 Log reviews
- 6.2.4 Synthetic transactions/benchmarks
- 6.2.5 Code review and testing
- 6.2.6 Misuse case testing
- 6.2.7 Coverage analysis
- 6.2.8 Interface testing (e.g., user interface, network interface, application programming interface (API))
- 6.2.9 Breach attack simulations
- 6.2.10 Compliance checks

### 6.3 Collect security process data (e.g., technical and administrative)

관련 문서: [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md), 이 페이지에서 직접 설명 (작성 예정)

- 6.3.1 Account management
- 6.3.2 Management review and approval
- 6.3.3 Key performance and risk indicators
- 6.3.4 Backup verification data
- 6.3.5 Training and awareness
- 6.3.6 Disaster recovery (DR) and Business Continuity (BC)

### 6.4 Analyze test output and generate report

관련 문서: [Vulnerability Response](../../security-fundamentals/secure-development/vulnerability-response.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)

- 6.4.1 Remediation
- 6.4.2 Exception handling
- 6.4.3 Ethical disclosure

### 6.5 Conduct or facilitate security audits

관련 문서: [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) — [3.1 감사의 종류](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#31-감사의-종류)(1자·2자·3자 감사), [3.3 인증과 보증](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#33-인증과-보증--무엇이-다른가), [3.4 감사 증거](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#34-감사-증거), [3.6 발견사항과 시정](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#36-발견사항과-시정), [Personnel & Third-Party Security 5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법)

- 6.5.1 Internal (e.g., within organization control)
- 6.5.2 External (e.g., outside organization control)
- 6.5.3 Third-party (e.g., outside of enterprise control)
- 6.5.4 Location (e.g., on-premises, cloud, hybrid)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서나 이 페이지의 직접 설명으로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 6.1 | 4 | 연결 + 보강 예정 |
| 6.2 | 10 | 연결 |
| 6.3 | 6 | 연결 + 보강 예정 |
| 6.4 | 3 | 연결 |
| 6.5 | 4 | 연결 |

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
