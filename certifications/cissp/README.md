# CISSP

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

CISSP는 ISC2가 운영하는 정보보호 자격으로, 보안 관리·설계·운영 전반을 8개 도메인으로 다룬다.
이 맵은 각 도메인의 시험 목표를 **빠짐없이** 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다.
시험 요령이나 문제는 다루지 않는다. 개념 설명은 링크된 지식베이스 문서에 있다.

---

## 1. 도메인 목록

| 도메인 | 출제 비중 | 목표 / 세부 목표 | 주로 연결되는 지식베이스 영역 | 상태 |
|---|---:|---:|---|---|
| [Domain 1. Security and Risk Management](domain-1-security-and-risk-management.md) | 16% | 12 / 34 | [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md) | 설명 완료 |
| [Domain 2. Asset Security](domain-2-asset-security.md) | 10% | 6 / 16 | [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md) | 설명 완료 |
| [Domain 3. Security Architecture and Engineering](domain-3-security-architecture-and-engineering.md) | 13% | 10 / 62 | [Security Architecture](../../security-fundamentals/security-architecture/README.md), [Cryptography](../../security-fundamentals/cryptography/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md) | 설명 완료 |
| [Domain 4. Communication and Network Security](domain-4-communication-and-network-security.md) | 13% | 3 / 26 | [Network Security](../../security-fundamentals/network-security/README.md), [5G Security](../../5g-security/README.md) | 설명 완료 |
| [Domain 5. Identity and Access Management (IAM)](domain-5-identity-and-access-management.md) | 13% | 6 / 29 | [PKI & Identity](../../security-fundamentals/pki-identity/README.md), [Access Control](../../security-fundamentals/access-control/README.md) | 설명 완료 |
| [Domain 6. Security Assessment and Testing](domain-6-security-assessment-and-testing.md) | 12% | 5 / 27 | [Secure Development](../../security-fundamentals/secure-development/README.md), [Security Operations](../../security-fundamentals/security-operations/README.md) | 설명 완료 |
| [Domain 7. Security Operations](domain-7-security-operations.md) | 13% | 15 / 58 | [Security Operations](../../security-fundamentals/security-operations/README.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md) | 설명 완료 |
| [Domain 8. Software Development Security](domain-8-software-development-security.md) | 10% | 5 / 25 | [Secure Development](../../security-fundamentals/secure-development/README.md), [Web & Application Security](../../security-fundamentals/web-app-security/README.md) | 설명 완료 |

- 상태: "설명 완료"는 도메인 지도·목표별 설명·다른 도메인과의 연결·커버리지까지 갖춘 페이지다. 여덟 도메인 모두 이 상태다.
- 목표 수는 합계 62개, 세부 목표는 277개다.

## 2. 도메인 페이지 읽는 법

모든 도메인 페이지는 같은 구성을 따른다.

| 절 | 내용 |
|---|---|
| 1. 도메인 지도 | 목표들이 어떻게 묶이고 이어지는지 한 장의 그림과 설명으로 보여준다 |
| 2. 목표별 내용 | 목표마다 무엇을 다루는지 설명하고, 세부 목표별 핵심 내용과 관련 문서를 표로 정리한다 |
| 3. 다른 도메인과의 연결 | 같은 개념이 다른 도메인의 어느 목표와 이어지는지 보여준다 |
| 4. 커버리지 | 세부 목표 중 문서가 연결된 것, 페이지에서 직접 설명한 것, 작성 예정인 것을 센다 |

- 관련 문서가 아직 없는 항목은 `이름 (작성 예정)`으로 표시한다.
- 지식베이스의 일반 문서로 다루기에는 시험 범위에 가까운 항목(예: 윤리 강령)은 도메인 페이지에서 직접 설명한다.

## 3. 기준

- 기준: ISC2 CISSP Certification Exam Outline 현행판(2024-04-15 시행). 목표 번호(N.M)와 영문 명칭은 Outline을 그대로 따르고, 설명은 이 지식베이스가 직접 작성했다.
- 공식 Outline은 목표 아래 항목을 번호 없이 글머리표로 나열한다. 세부 목표 번호(N.M.K)는 이 지식베이스가 순서대로 붙인 편의 번호다.
- 다음 개정판은 2027-04-15부터 적용된다고 공지되어 있다.

## 관련 문서

- [Certification Maps](../README.md)
- [Security Fundamentals](../../security-fundamentals/README.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 도메인 구성, 출제 비중, 목표 번호와 영문 명칭.
