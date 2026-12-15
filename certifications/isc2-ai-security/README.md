# ISC2 AI Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence, ML=Machine Learning

ISC2 AI Security는 ISC2가 파일럿 시험으로 운영하는 AI 보안 자격으로, AI·ML 시스템의 개념·거버넌스·데이터와 모델·설계와 신원(Identity)·운영과 사고 대응(Incident Response)·위협과 시험을 6개 도메인으로 다룬다.
이 맵은 각 도메인의 시험 목표(Exam Objectives)를 **빠짐없이** 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다.
시험 요령이나 문제는 다루지 않는다. 개념 설명은 링크된 지식베이스 문서에 있다.

---

## 1. 도메인 목록

| 도메인 | 출제 비중 | 목표 / 세부 목표 | 주로 연결되는 지식베이스 영역 | 상태 |
|---|---:|---:|---|---|
| [Domain 1. Artificial Intelligence (AI) Concepts and Security Fundamentals](domain-1-ai-concepts-and-security-fundamentals.md) | 10% | 7 / 35 | [AI Security](../../ai-security/README.md), [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md) | 설명 완료 |
| [Domain 2. AI Governance, Ethics, Risk, and Compliance](domain-2-ai-governance-ethics-risk-and-compliance.md) | 17% | 7 / 33 | [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md), [AI Security](../../ai-security/README.md) | 설명 완료 |
| [Domain 3. AI Data Management, Privacy, and Model Security](domain-3-ai-data-management-privacy-and-model-security.md) | 19% | 7 / 35 | [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md), [Cryptography](../../security-fundamentals/cryptography/README.md), [AI Security](../../ai-security/README.md), [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md) | 설명 완료 |
| [Domain 4. Secure AI Architecture, Engineering, and Identity and Access Management (IAM)](domain-4-secure-ai-architecture-engineering-and-iam.md) | 18% | 7 / 32 | [Security Architecture](../../security-fundamentals/security-architecture/README.md), [PKI & Identity](../../security-fundamentals/pki-identity/README.md), [Access Control](../../security-fundamentals/access-control/README.md), [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md) | 설명 완료 |
| [Domain 5. Secure AI Operations and Incident Response (IR)](domain-5-secure-ai-operations-and-incident-response.md) | 19% | 7 / 35 | [Security Operations](../../security-fundamentals/security-operations/README.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md), [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md) | 설명 완료 |
| [Domain 6. AI Threats, Testing, and Lifecycle Management](domain-6-ai-threats-testing-and-lifecycle-management.md) | 17% | 6 / 27 | [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), [Secure Development](../../security-fundamentals/secure-development/README.md), [AI Security](../../ai-security/README.md) | 설명 완료 |

- 상태: "목표·문서 연결"은 목표 목록과 관련 문서 연결까지, "설명 완료"는 도메인 지도·목표별 설명·커버리지까지 갖춘 페이지다.
- 목표 수는 합계 41개, 세부 목표는 197개다. 6개 도메인 모두 설명 완료 페이지이며, 설명 완료 페이지는 세부 목표마다 핵심 내용과 관련 문서를 싣고, 연결 상태를 각 페이지의 4. 커버리지에 정리한다.
- AI에 고유한 내용(모델·LLM 개념, 생성형 AI(Generative AI)와 에이전트 구조, AI 거버넌스 규제, 모델 보안, AI 레드팀(Red Teaming))은 [AI Security](../../ai-security/README.md)가 다루고, 접근 통제·암호·운영 같은 공통 개념은 [Security Fundamentals](../../security-fundamentals/README.md) 문서로 연결한다.

## 2. 도메인 페이지 읽는 법

도메인 페이지 구성은 [CISSP 2. 도메인 페이지 읽는 법](../cissp/README.md#2-도메인-페이지-읽는-법)과 같다. 도메인 지도, 목표별 내용, 다른 도메인과의 연결, 커버리지 순서다.

## 3. 기준

- 기준: ISC2 AI Security Pilot Exam Outline(파일럿판, 2026-10-26 시행). 목표 번호(N.M)와 영문 명칭은 Outline을 그대로 따르고, 설명은 이 지식베이스가 직접 작성한다.
- 파일럿판이므로 정식판에서 도메인·목표가 바뀔 수 있다. 정식판이 나오면 목표 목록을 다시 대조한다.
- 공식 Outline은 목표 아래 항목을 번호 없이 글머리표로 나열한다. 세부 목표 번호(N.M.K)는 이 지식베이스가 순서대로 붙인 편의 번호다.
- 영문 명칭의 철자와 표기는 Outline 원문을 그대로 옮겼다.

## 관련 문서

- [Certification Maps](../README.md)
- [CISSP](../cissp/README.md)
- [CCSP](../ccsp/README.md)

## 출처

- ISC2, AI Security Pilot Exam Outline — 도메인 구성, 출제 비중, 목표 번호와 영문 명칭.
