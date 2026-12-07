# Domain 6. Legal, Risk and Compliance

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 6의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 6.1 Articulate legal requirements and unique risks within the cloud environment

관련 문서: [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md)

- 6.1.1 Conflicting international legislation → [Cloud Legal & Privacy 3.1 국가 간 법 충돌](../../cloud-security/posture-compliance/cloud-legal-privacy.md#31-국가-간-법-충돌)
- 6.1.2 Evaluation of legal risks specific to cloud computing → [Cloud Legal & Privacy 3.2 클라우드 고유의 법적 위험](../../cloud-security/posture-compliance/cloud-legal-privacy.md#32-클라우드-고유의-법적-위험)
- 6.1.3 Legal and regulatory frameworks and guidelines
- 6.1.4 eDiscovery (e.g., International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27050, Cloud Security Alliance (CSA) Guidance) → [Cloud Legal & Privacy 3.3 전자 증거 개시와 법적 보존](../../cloud-security/posture-compliance/cloud-legal-privacy.md#33-전자-증거-개시와-법적-보존)
- 6.1.5 Forensics requirements (e.g., Cloud Security Alliance (CSA), International Organization For Standardization/International Electrotechnical Commission (ISO/IEC) 27037:2012/27041:2015/ 27042:2015/ 27043:2015) → [Cloud Forensics 3.6 사업자 협조와 계약상 포렌식 요구](../../cloud-security/cloud-security-operations/cloud-forensics.md#36-사업자-협조와-계약상-포렌식-요구), [5.1 디지털 증거 국제 표준의 역할](../../cloud-security/cloud-security-operations/cloud-forensics.md#51-디지털-증거-국제-표준의-역할), [5.3 CSA 자료](../../cloud-security/cloud-security-operations/cloud-forensics.md#53-csa-자료)

### 6.2 Understand privacy requirements

관련 문서: [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md)

- 6.2.1 Difference between contractual and regulated private data (e.g., Protected Health Information (PHI), Personally Identifiable Information (PII))
- 6.2.2 Country-specific legislation related to private data (e.g., Family Educational Rights And Privacy Act (FERPA), The Personal Information Protection And Electronic Documents Act (PIPEDA), General Data Protection Regulation (GDPR), Health Insurance Portability and Accountability Act (HIPPA), Digital Personal Data Protection Act)
- 6.2.3 Jurisdictional differences in data privacy
- 6.2.4 Standard privacy requirements (e.g., International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27018, Generally Accepted Privacy Principles (GAPP), General Data Protection Regulation (GDPR)) → [Cloud Legal & Privacy 3.4 개인정보 보호 기준과 사업자 역할](../../cloud-security/posture-compliance/cloud-legal-privacy.md#34-개인정보-보호-기준과-사업자-역할)
- 6.2.5 Privacy Impact Assessments (PIA)

### 6.3 Understand audit processes, methodologies, and required adaptations for a cloud environment

관련 문서: [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md), [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md), [Cloud Posture & Compliance (클라우드 보안 태세·컴플라이언스)](../../cloud-security/posture-compliance/README.md)

- 6.3.1 Internal and external audit controls → [Cloud Audit 3.5 내부 관리체계와 내부 통제](../../cloud-security/posture-compliance/cloud-audit.md#35-내부-관리체계와-내부-통제)
- 6.3.2 Impact of audit requirements → [Cloud Audit 3.1 감사 요구가 설계와 운영에 주는 영향](../../cloud-security/posture-compliance/cloud-audit.md#31-감사-요구가-설계와-운영에-주는-영향)
- 6.3.3 Identify assurance challenges of virtualization and cloud → [Cloud Audit 2.1 클라우드 감사가 어려운 이유](../../cloud-security/posture-compliance/cloud-audit.md#21-클라우드-감사가-어려운-이유)
- 6.3.4 Types of audit reports (e.g., Statement on Standards for Attestation Engagements (SSAE), Service Organization Control (SOC), International Standard on Assurance Engagements (ISAE)) → [Cloud Audit 3.2 감사 권리의 제약과 사업자 보고서 활용](../../cloud-security/posture-compliance/cloud-audit.md#32-감사-권리의-제약과-사업자-보고서-활용)
- 6.3.5 Restrictions of audit scope statements (e.g., Statement on Standards for Attestation Engagements (SSAE), International Standard on Assurance Engagements (ISAE)) → [Cloud Audit 3.2 감사 권리의 제약과 사업자 보고서 활용](../../cloud-security/posture-compliance/cloud-audit.md#32-감사-권리의-제약과-사업자-보고서-활용)
- 6.3.6 Gap analysis (e.g., control analysis, baselines risk and control self-assessment) → [Cloud Audit 3.3 갭 분석과 위험 통제 자가 평가](../../cloud-security/posture-compliance/cloud-audit.md#33-갭-분석과-위험-통제-자가-평가)
- 6.3.7 Audit planning → [Cloud Audit 3.4 감사 계획](../../cloud-security/posture-compliance/cloud-audit.md#34-감사-계획)
- 6.3.8 Internal Information Security Management System (ISMS) → [Cloud Audit 3.5 내부 관리체계와 내부 통제](../../cloud-security/posture-compliance/cloud-audit.md#35-내부-관리체계와-내부-통제)
- 6.3.9 Internal information security controls system → [Cloud Audit 3.5 내부 관리체계와 내부 통제](../../cloud-security/posture-compliance/cloud-audit.md#35-내부-관리체계와-내부-통제)
- 6.3.10 Policies (e.g., organizational, functional, cloud computing) → [Cloud Audit 3.6 정책 계층](../../cloud-security/posture-compliance/cloud-audit.md#36-정책-계층)
- 6.3.11 Identification and involvement of relevant stakeholders → [Cloud Audit 3.7 이해관계자](../../cloud-security/posture-compliance/cloud-audit.md#37-이해관계자)
- 6.3.12 Specialized compliance requirements for highly-regulated industries (e.g., North American Electric Reliability Corporation Critical Infrastructure Protection (NERC CIP), Health Insurance Portability and Accountability Act (HIPAA), Health Information Technology for Economic and Clinical Health (HITECH) Act, Payment Card Industry (PCI)) → [Cloud Audit 3.8 규제 산업의 요구](../../cloud-security/posture-compliance/cloud-audit.md#38-규제-산업의-요구)
- 6.3.13 Impact of distributed Information Technology (IT) model (e.g., diverse geographical locations and crossing over legal jurisdictions) → [Cloud Audit 3.9 분산된 IT와 관할](../../cloud-security/posture-compliance/cloud-audit.md#39-분산된-it와-관할)

### 6.4 Understand implications of cloud to enterprise risk management

관련 문서: [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md), [Risk Treatment (위험 처리)](../../security-fundamentals/threat-modeling/risk-treatment.md), [Asset & Data Security Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md)

- 6.4.1 Assess providers risk management programs (e.g., controls, methodologies, policies, risk profile, risk appetite) → [Cloud Risk Assessment 3.6 사업자 위험 관리 프로그램 평가](../../cloud-security/assessment/cloud-risk-assessment.md#36-사업자-위험-관리-프로그램-평가)
- 6.4.2 Difference between data roles (e.g., owner, controller, custodian, processor, stewards)
- 6.4.3 Regulatory transparency requirements (e.g., breach notification, Sarbanes-Oxley (SOX), General Data Protection Regulation (GDPR)) → [Cloud Legal & Privacy 3.5 투명성 요구와 통지 연계](../../cloud-security/posture-compliance/cloud-legal-privacy.md#35-투명성-요구와-통지-연계)
- 6.4.4 Risk treatment (e.g., avoid, mitigate, transfer, share, accept)
- 6.4.5 Different risk frameworks
- 6.4.6 Metrics for risk management
- 6.4.7 Assessment of risk environment (e.g., service, vendor, infrastructure, business) → [Cloud Contracts & Vendor Management 3.8 위험 환경 평가](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#38-위험-환경-평가)

### 6.5 Understand outsourcing and cloud contract design

관련 문서: [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md)

- 6.5.1 Business requirements (e.g., Service-Level Agreement (SLA), Master Service Agreement (MSA), Statement Of Work (SOW)) → [Cloud Contracts & Vendor Management 3.1 계약 문서의 구성](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#31-계약-문서의-구성), [3.2 서비스 수준과 지표](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#32-서비스-수준과-지표)
- 6.5.2 Vendor management (e.g., vendor assessments, vendor lock-in risks, vendor viability, escrow) → [Cloud Contracts & Vendor Management 3.3 공급자 평가](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#33-공급자-평가), [3.4 종속과 존속 가능성](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#34-종속과-존속-가능성), [3.5 에스크로](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#35-에스크로)
- 6.5.3 Contract management (e.g., right to audit, metrics, definitions, termination, litigation, assurance, compliance, access to cloud/data, cyber risk insurance, data ownership, security requirements) → [Cloud Contracts & Vendor Management 3.6 계약 조항](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#36-계약-조항)
- 6.5.4 Supply-chain management (e.g., International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27036) → [Cloud Contracts & Vendor Management 3.7 공급망과 하위 처리자](../../cloud-security/posture-compliance/cloud-contracts-vendor-management.md#37-공급망과-하위-처리자)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 6.1 | 5 | 연결 |
| 6.2 | 5 | 연결 |
| 6.3 | 13 | 연결 |
| 6.4 | 7 | 연결 |
| 6.5 | 4 | 연결 |
| 합계 | 34 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
