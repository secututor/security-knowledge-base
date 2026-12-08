# Domain 3. Cloud Platform and Infrastructure Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 3.1 Comprehend cloud infrastructure components

관련 문서: [Cloud Infrastructure Components](../../cloud-security/fundamentals/cloud-infrastructure-components.md), [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md), [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md), [Cloud Security Fundamentals (클라우드 보안 기초)](../../cloud-security/fundamentals/README.md), [Cloud Network Security (클라우드 네트워크 보안)](../../cloud-security/network-security/README.md)

- 3.1.1 Physical environment
- 3.1.2 Network and communications → [Cloud Network Architecture](../../cloud-security/network-security/cloud-network-architecture.md), [Cloud Network Controls](../../cloud-security/network-security/cloud-network-controls.md)
- 3.1.3 Compute
- 3.1.4 Virtualization → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 3.1.5 Storage → [Cloud Storage Security](../../cloud-security/data-protection/cloud-storage-security.md)
- 3.1.6 Management plane → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md), [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md)

### 3.2 Design a secure data center

관련 문서: [Cloud Infrastructure Components](../../cloud-security/fundamentals/cloud-infrastructure-components.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [Physical Security](../../security-fundamentals/physical-security/README.md)

- 3.2.1 Logical design (e.g., tenant partitioning, access control)
- 3.2.2 Physical design (e.g., location, buy or build) → [Site & Facility Design](../../security-fundamentals/physical-security/site-facility-design.md)
- 3.2.3 Environmental design (e.g., Heating, Ventilation, and Air Conditioning (HVAC), multi-vendor pathway connectivity) → [Power & Environmental Controls 3.5](../../security-fundamentals/physical-security/power-environmental-controls.md#35-공조와-온습도)
- 3.2.4 Design resilience (e.g., power, Heating, Ventilation, and Air Conditioning (HVAC), connectivity) → [Power & Environmental Controls 3.3](../../security-fundamentals/physical-security/power-environmental-controls.md#33-이중-급전과-전력-분배)

### 3.3 Analyze risks associated with cloud infrastructure and platforms

관련 문서: [Risk Assessment (위험 평가)](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Treatment (위험 처리)](../../security-fundamentals/threat-modeling/risk-treatment.md), [Cloud Threats & Risks](../../cloud-security/fundamentals/cloud-threats-risks.md)

- 3.3.1 Risk assessment (e.g., identification, analysis) → [Cloud Risk Assessment 3.2 위험 식별](../../cloud-security/assessment/cloud-risk-assessment.md#32-위험-식별), [3.3 위험 분석](../../cloud-security/assessment/cloud-risk-assessment.md#33-위험-분석)
- 3.3.2 Cloud vulnerabilities, threats and attacks → [Cloud Threats & Risks](../../cloud-security/fundamentals/cloud-threats-risks.md)
- 3.3.3 Risk treatment strategies → [Cloud Risk Assessment 3.4 위험 처리 전략](../../cloud-security/assessment/cloud-risk-assessment.md#34-위험-처리-전략), [3.5 잔여 위험과 수용](../../cloud-security/assessment/cloud-risk-assessment.md#35-잔여-위험과-수용)

### 3.4 Plan and implementation of security controls

관련 문서: [Access Control Fundamentals (접근 통제 기초)](../../security-fundamentals/access-control/access-control-fundamentals.md), [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [Identity & Access Management (IAM)](../../cloud-security/iam/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md)

- 3.4.1 Physical and environmental protection (e.g., on-premises) → [Perimeter & Internal Controls](../../security-fundamentals/physical-security/perimeter-internal-controls.md), [Power & Environmental Controls](../../security-fundamentals/physical-security/power-environmental-controls.md)
- 3.4.2 System, storage and communication protection → [Cloud Storage Security 3.2 공개 설정과 접근 경로](../../cloud-security/data-protection/cloud-storage-security.md#32-공개-설정과-접근-경로), [Cloud Encryption & Key Management 3.1 암호화를 적용하는 위치](../../cloud-security/data-protection/cloud-encryption-key-management.md#31-암호화를-적용하는-위치)
- 3.4.3 Identification, authentication and authorization in cloud environments → [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md)
- 3.4.4 Audit mechanisms (e.g., log collection, correlation, packet capture) → [Cloud Logging & Monitoring 3.6 감사 수단: 상관분석과 패킷 수집](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#36-감사-수단-상관분석과-패킷-수집)

### 3.5 Plan Business Continuity (BC) and Disaster Recovery (DR)

관련 문서: [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md), [Recovery Strategies](../../security-fundamentals/business-continuity/recovery-strategies.md), [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md), [BC & DR Testing & Exercises](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md), [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md)

- 3.5.1 Business Continuity (BC) / Disaster Recovery (DR) strategy
- 3.5.2 Business requirements (e.g., Recovery Time Objective (RTO), Recovery Point Objective (RPO), recovery service level)
- 3.5.3 Creation, implementation and testing of plan

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 3.1 | 6 | 연결 + 보강 예정 |
| 3.2 | 4 | 연결 + 보강 예정 |
| 3.3 | 3 | 연결 |
| 3.4 | 4 | 연결 + 보강 예정 |
| 3.5 | 3 | 연결 + 보강 예정 |
| 합계 | 20 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
