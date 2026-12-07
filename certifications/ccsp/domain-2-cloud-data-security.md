# Domain 2. Cloud Data Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 2의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 20%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 2.1 Describe cloud data concepts

관련 문서: [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md)

- 2.1.1 Cloud data lifecycle phases
- 2.1.2 Data dispersion
- 2.1.3 Data flows

### 2.2 Design and implement cloud data storage architectures

관련 문서: [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Data Protection (데이터 보호)](../../cloud-security/data-protection/README.md) (작성 예정)

- 2.2.1 Storage types (e.g., long-term, ephemeral, raw storage, object storage, volume storage)
- 2.2.2 Threats to storage types

### 2.3 Design and apply data security technologies and strategies

관련 문서: [Cryptography in Practice (암호학의 실제 적용)](../../security-fundamentals/cryptography/cryptography-in-practice.md), [Hashing & MAC (해시·메시지 인증 코드)](../../security-fundamentals/cryptography/hashing-mac.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md)

- 2.3.1 Encryption and key management
- 2.3.2 Hashing (e.g., data integrity, non-repudiation)
- 2.3.3 Data obfuscation (e.g., masking, anonymization)
- 2.3.4 Tokenization
- 2.3.5 Data Loss Prevention (DLP)
- 2.3.6 Keys, secrets and certificates management

### 2.4 Implement data discovery

관련 문서: [Asset & Data Security Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md)

- 2.4.1 Structured data
- 2.4.2 Unstructured data
- 2.4.3 Semi-structured data
- 2.4.4 Data location

### 2.5 Plan and implement data classification

관련 문서: [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md)

- 2.5.1 Data classification policies
- 2.5.2 Data mapping
- 2.5.3 Data labeling and tagging

### 2.6 Design and implement Information Rights Management (IRM)

관련 문서: [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [PKI & Identity (PKI·신원·인증)](../../security-fundamentals/pki-identity/README.md)

- 2.6.1 Objectives (e.g., data rights, provisioning, access models)
- 2.6.2 Appropriate tools (e.g., issuing and revocation of certificates)

### 2.7 Plan and implement data retention, deletion and archiving policies

관련 문서: [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md), [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md)

- 2.7.1 Data retention policies
- 2.7.2 Data deletion procedures and mechanisms
- 2.7.3 Data archiving procedures and mechanisms
- 2.7.4 Legal hold (e.g., authorized access, deletion prevention)

### 2.8 Design and implement auditability, traceability and accountability of data events

관련 문서: [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Digital Signature (디지털 서명)](../../security-fundamentals/cryptography/digital-signature.md)

- 2.8.1 Definition of event sources and requirement of event attributes (e.g., identity, Internet Protocol (IP) address, geolocation) → [Cloud Logging & Monitoring 3.2 이벤트 출처 정의와 이벤트 속성](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#32-이벤트-출처-정의와-이벤트-속성)
- 2.8.2 Logging, storage and analysis of data events → [Cloud Logging & Monitoring 3.3 데이터 이벤트의 추적성과 책임추적성](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#33-데이터-이벤트의-추적성과-책임추적성)
- 2.8.3 Chain of custody and non-repudiation → [Cloud Forensics 3.4 증거 관리와 관리 연속성](../../cloud-security/cloud-security-operations/cloud-forensics.md#34-증거-관리와-관리-연속성), [3.5 부인방지와 기록의 한계](../../cloud-security/cloud-security-operations/cloud-forensics.md#35-부인방지와-기록의-한계)

### 2.9 Comprehend data protection of Artificial Intelligence (AI) and Machine Learning (ML) data

관련 문서: [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md), [ML Security (머신러닝 보안)](../../ai-security/ml-security/README.md) (작성 예정)

- 2.9.1 Data set and model privacy
- 2.9.2 Data set and model security (e.g., validation, verification)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 2.1 | 3 | 연결 |
| 2.2 | 2 | 연결 + 보강 예정 |
| 2.3 | 6 | 연결 |
| 2.4 | 4 | 연결 |
| 2.5 | 3 | 연결 |
| 2.6 | 2 | 연결 |
| 2.7 | 4 | 연결 |
| 2.8 | 3 | 연결 |
| 2.9 | 2 | 연결 + 보강 예정 |
| 합계 | 29 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
