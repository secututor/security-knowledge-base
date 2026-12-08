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
- 2.1.2 Data dispersion → [Cloud Storage Security 3.5 데이터 분산](../../cloud-security/data-protection/cloud-storage-security.md#35-데이터-분산)
- 2.1.3 Data flows → [Cloud Data Governance 3.1 데이터 위치와 계정·지역 간 흐름](../../cloud-security/data-protection/cloud-data-governance.md#31-데이터-위치와-계정지역-간-흐름)

### 2.2 Design and implement cloud data storage architectures

관련 문서: [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Data Protection (데이터 보호)](../../cloud-security/data-protection/README.md), [Cloud Storage Security](../../cloud-security/data-protection/cloud-storage-security.md)

- 2.2.1 Storage types (e.g., long-term, ephemeral, raw storage, object storage, volume storage) → [Cloud Storage Security 3.1 저장소 유형별 위협](../../cloud-security/data-protection/cloud-storage-security.md#31-저장소-유형별-위협)
- 2.2.2 Threats to storage types → [Cloud Storage Security 3.1 저장소 유형별 위협](../../cloud-security/data-protection/cloud-storage-security.md#31-저장소-유형별-위협), [3.2 공개 설정과 접근 경로](../../cloud-security/data-protection/cloud-storage-security.md#32-공개-설정과-접근-경로)

### 2.3 Design and apply data security technologies and strategies

관련 문서: [Cryptography in Practice (암호학의 실제 적용)](../../security-fundamentals/cryptography/cryptography-in-practice.md), [Hashing & MAC (해시·메시지 인증 코드)](../../security-fundamentals/cryptography/hashing-mac.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md), [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md), [Cloud Data Governance](../../cloud-security/data-protection/cloud-data-governance.md)

- 2.3.1 Encryption and key management → [Cloud Encryption & Key Management 3.2 키 통제 방식](../../cloud-security/data-protection/cloud-encryption-key-management.md#32-키-통제-방식)
- 2.3.2 Hashing (e.g., data integrity, non-repudiation)
- 2.3.3 Data obfuscation (e.g., masking, anonymization) → [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치)
- 2.3.4 Tokenization → [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치)
- 2.3.5 Data Loss Prevention (DLP) → [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치)
- 2.3.6 Keys, secrets and certificates management → [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md)

### 2.4 Implement data discovery

관련 문서: [Asset & Data Security Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Cloud Data Governance](../../cloud-security/data-protection/cloud-data-governance.md)

- 2.4.1 Structured data → [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견)
- 2.4.2 Unstructured data → [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견)
- 2.4.3 Semi-structured data → [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견)
- 2.4.4 Data location → [Cloud Data Governance 3.1 데이터 위치와 계정·지역 간 흐름](../../cloud-security/data-protection/cloud-data-governance.md#31-데이터-위치와-계정지역-간-흐름)

### 2.5 Plan and implement data classification

관련 문서: [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md), [Cloud Data Governance](../../cloud-security/data-protection/cloud-data-governance.md)

- 2.5.1 Data classification policies
- 2.5.2 Data mapping → [Cloud Data Governance 3.3 데이터 매핑과 태그](../../cloud-security/data-protection/cloud-data-governance.md#33-데이터-매핑과-태그)
- 2.5.3 Data labeling and tagging → [Cloud Data Governance 3.3 데이터 매핑과 태그](../../cloud-security/data-protection/cloud-data-governance.md#33-데이터-매핑과-태그)

### 2.6 Design and implement Information Rights Management (IRM)

관련 문서: [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [PKI & Identity (PKI·신원·인증)](../../security-fundamentals/pki-identity/README.md), [Cloud Data Governance](../../cloud-security/data-protection/cloud-data-governance.md)

- 2.6.1 Objectives (e.g., data rights, provisioning, access models) → [Cloud Data Governance 3.5 SaaS 문서의 사용 권리 통제](../../cloud-security/data-protection/cloud-data-governance.md#35-saas-문서의-사용-권리-통제)
- 2.6.2 Appropriate tools (e.g., issuing and revocation of certificates) → [Cloud Data Governance 3.5 SaaS 문서의 사용 권리 통제](../../cloud-security/data-protection/cloud-data-governance.md#35-saas-문서의-사용-권리-통제), [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md)

### 2.7 Plan and implement data retention, deletion and archiving policies

관련 문서: [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md), [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md), [Cloud Backup, Archive & Retention](../../cloud-security/data-protection/cloud-backup-archive-retention.md)

- 2.7.1 Data retention policies → [Cloud Backup, Archive & Retention 3.4 보존 정책과 수명주기 규칙](../../cloud-security/data-protection/cloud-backup-archive-retention.md#34-보존-정책과-수명주기-규칙)
- 2.7.2 Data deletion procedures and mechanisms → [Cloud Backup, Archive & Retention 3.8 삭제와 잔존 사본](../../cloud-security/data-protection/cloud-backup-archive-retention.md#38-삭제와-잔존-사본)
- 2.7.3 Data archiving procedures and mechanisms → [Cloud Backup, Archive & Retention 3.5 아카이브](../../cloud-security/data-protection/cloud-backup-archive-retention.md#35-아카이브)
- 2.7.4 Legal hold (e.g., authorized access, deletion prevention) → [Cloud Backup, Archive & Retention 3.6 법적 보존](../../cloud-security/data-protection/cloud-backup-archive-retention.md#36-법적-보존)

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
| 2.2 | 2 | 연결 |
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
