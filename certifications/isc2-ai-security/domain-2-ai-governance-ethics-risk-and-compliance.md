# Domain 2. AI Governance, Ethics, Risk, and Compliance

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 2의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 2.1 Establish AI Governance, Frameworks, and Policies

관련 문서: [Security Governance Fundamentals](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md), [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md)

- 2.1.1 Core AI regulations and standards (e.g., European Union (EU) AI Act, NIST AI Risk Management Framework (AI RMF), International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 42001, General Data Protection Regulation (GDPR)) → [NIST AI Risk Management Framework](../../ai-security/ai-governance/nist-ai-rmf.md), [*ISO/IEC 42001* AI Management System](../../ai-security/ai-governance/iso-iec-42001-ai-management-system.md), [AI Regulation Landscape](../../ai-security/ai-governance/ai-regulation-landscape.md)
- 2.1.2 Differences between AI governance and traditional Information Technology (IT) governance → [AI Governance Fundamentals 2.1 일반 IT 거버넌스와의 차이](../../ai-security/ai-governance/ai-governance-fundamentals.md#21-일반-it-거버넌스와의-차이)
- 2.1.3 AI policies, standards, and procedures → [AI Governance Fundamentals 3.1 정책·표준·절차](../../ai-security/ai-governance/ai-governance-fundamentals.md#31-정책표준절차)
- 2.1.4 Centralized AI use-case inventories → [AI Governance Fundamentals 3.2 AI 사용 사례 목록](../../ai-security/ai-governance/ai-governance-fundamentals.md#32-ai-사용-사례-목록)
- 2.1.5 Organizational roles (e.g., Chief AI Officer, AI Champions, AI Ethics Officer) → [AI Governance Fundamentals 3.3 조직 역할과 책임](../../ai-security/ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임)

### 2.2 Apply Responsible AI Principles and Ethics

관련 문서: [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md)

- 2.2.1 Core Responsible AI principles (e.g., fairness, reliability, safety, privacy, inclusiveness, transparency) → [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙)
- 2.2.2 Algorithmic bias mitigation and fairness across protected groups → [Responsible AI: Fairness & Transparency 3.1 편향과 공정성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#31-편향과-공정성)
- 2.2.3 AI transparency and explainability → [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙), [Responsible AI: Fairness & Transparency 3.2 설명 가능성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#32-설명-가능성)
- 2.2.4 Systemic impacts, sustainability, and societal tradeoffs of AI deployments → [Responsible AI: Fairness & Transparency 3.5 시스템 수준 영향과 절충](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#35-시스템-수준-영향과-절충)

### 2.3 Implement AI Risk Management and Assessments

관련 문서: [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md), [Risk Assessment (위험 평가)](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Treatment (위험 처리)](../../security-fundamentals/threat-modeling/risk-treatment.md), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md)

- 2.3.1 AI-specific risk quantification and mapping → [NIST AI Risk Management Framework 3.1 네 가지 핵심 기능](../../ai-security/ai-governance/nist-ai-rmf.md#31-네-가지-핵심-기능), [AI Risk & Impact Assessment 3.2 위험 식별과 분석](../../ai-security/ai-governance/ai-risk-impact-assessment.md#32-위험-식별과-분석)
- 2.3.2 Impact assessments (e.g., algorithmic risk, blast radius, autonomous actions) → [AI Risk & Impact Assessment 3.3 영향 평가 제도의 구분](../../ai-security/ai-governance/ai-risk-impact-assessment.md#33-영향-평가-제도의-구분)
- 2.3.3 Use-case risk tiers based on human impact and technical complexity → [AI Risk & Impact Assessment 3.1 사용 사례 위험 등급](../../ai-security/ai-governance/ai-risk-impact-assessment.md#31-사용-사례-위험-등급)
- 2.3.4 Risk treatments for AI components → [AI Risk & Impact Assessment 3.4 위험 처리와 수용](../../ai-security/ai-governance/ai-risk-impact-assessment.md#34-위험-처리와-수용)
- 2.3.5 Reassessment triggers (e.g., model updates, behavioral drift, vulnerability disclosures) → [AI Risk & Impact Assessment 3.5 재평가 계기](../../ai-security/ai-governance/ai-risk-impact-assessment.md#35-재평가-계기)

### 2.4 Ensure Data Privacy, Protection, and Intellectual Property (IP) Rights

관련 문서: [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md), [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md), [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md)

- 2.4.1 Regulated and sensitive data types (e.g., Personally Identifiable Information (PII), Protected Health Information (PHI), financial, export-controlled) → [AI Data, Privacy & IP Governance 3.1 규제·민감 데이터와 AI 사용 기준](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#31-규제민감-데이터와-ai-사용-기준)
- 2.4.2 IP, copyright compliance, and fair use of training data → [AI Data, Privacy & IP Governance 3.2 학습 데이터와 지식재산](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#32-학습-데이터와-지식재산)
- 2.4.3 Risks of data derivation and regulatory contamination → [AI Data, Privacy & IP Governance 3.3 파생 데이터와 규제 오염](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#33-파생-데이터와-규제-오염)
- 2.4.4 Data retention and deletion management → [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제)
- 2.4.5 Consent mechanisms for data collection and public data usage Artificial Intelligence Security → [AI Data, Privacy & IP Governance 3.5 동의와 공개 데이터](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#35-동의와-공개-데이터)

### 2.5 Manage Third-Party and AI Supply Chain Risks

관련 문서: [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [AI Infrastructure Security (AI 인프라 보안)](../../ai-security/ai-infrastructure-security/README.md)

- 2.5.1 Third-party AI due diligence and provider security controls → [AI Third-Party & Supply Chain Governance 3.1 외부 AI 실사](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#31-외부-ai-실사)
- 2.5.2 Procurement controls, security Service-Level Agreements (SLA), and incident notification rights → [AI Third-Party & Supply Chain Governance 3.2 구매 통제와 계약 조건](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#32-구매-통제와-계약-조건)
- 2.5.3 AI component dependency tracking (e.g., Software Bill of Materials (SBOM), AI Bill of Materials (AIBOM)) → [AI Third-Party & Supply Chain Governance 3.3 구성요소 목록](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#33-구성요소-목록)
- 2.5.4 Shared responsibility models → [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임)
- 2.5.5 Data center security considerations (e.g., Trusted Execution Environments, confidential computing) → [AI Third-Party & Supply Chain Governance 3.5 인프라와 실행 환경](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#35-인프라와-실행-환경)

### 2.6 Enforce Accountability, Human Oversight, and Auditing

관련 문서: [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md)

- 2.6.1 Human-in-the-Loop (HITL) and Human-on-the-Loop (HOTL) oversight → [Misinformation 5.1 예방](../../ai-security/llm-security/misinformation.md#51-예방), [Human Oversight, Accountability & Audit 3.1 감독 모델](../../ai-security/ai-governance/human-oversight-accountability-audit.md#31-감독-모델)
- 2.6.2 Intervention, override, and sign-off authorities → [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](../../ai-security/ai-governance/human-oversight-accountability-audit.md#33-개입승인중지-권한)
- 2.6.3 Shadow AI detection and management → [AI Governance Fundamentals 3.4 그림자 AI](../../ai-security/ai-governance/ai-governance-fundamentals.md#34-그림자-ai)
- 2.6.4 Governance artifacts (e.g., model documentation, decision logs, exception records) → [Human Oversight, Accountability & Audit 3.4 책임성과 거버넌스 산출물](../../ai-security/ai-governance/human-oversight-accountability-audit.md#34-책임성과-거버넌스-산출물)
- 2.6.5 AI interaction labeling (e.g., synthetic content, deepfake disclosure) → [Responsible AI: Fairness & Transparency 3.4 고지와 합성 콘텐츠 표시](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#34-고지와-합성-콘텐츠-표시)
- 2.6.6 Internal and external audits for compliance, bias, drift, and business outcomes → [Human Oversight, Accountability & Audit 3.5 AI 감사](../../ai-security/ai-governance/human-oversight-accountability-audit.md#35-ai-감사)

### 2.7 Develop AI Security Education and Awareness

관련 문서: [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md)

- 2.7.1 Skills assessments and gap analyses for AI operator competence → [AI Governance in Practice 3.2 교육과 역량](../../ai-security/ai-governance/ai-governance-in-practice.md#32-교육과-역량)
- 2.7.2 Role-based AI security and ethics training programs → [AI Governance in Practice 3.2 교육과 역량](../../ai-security/ai-governance/ai-governance-in-practice.md#32-교육과-역량)
- 2.7.3 Metrics for training program effectiveness and risk-aware culture Artificial Intelligence Security → [AI Governance in Practice 3.3 효과 측정](../../ai-security/ai-governance/ai-governance-in-practice.md#33-효과-측정)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 2.1 | 5 | 연결 |
| 2.2 | 4 | 연결 |
| 2.3 | 5 | 연결 |
| 2.4 | 5 | 연결 |
| 2.5 | 5 | 연결 + 보강 예정 |
| 2.6 | 6 | 연결 |
| 2.7 | 3 | 연결 |
| 합계 | 33 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
