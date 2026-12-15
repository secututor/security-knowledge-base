# 06. SBA (서비스 기반 아키텍처)

> 약어: SBA=Service-Based Architecture, SBI=Service-Based Interface, NF=Network Function, NRF=Network Repository Function, OAuth=Open Authorization, API=Application Programming Interface, HTTP=Hypertext Transfer Protocol, DoS=Denial of Service, 3GPP=3rd Generation Partnership Project

코어 망 기능(NF:Network Function)이 서로 서비스를 호출하는 서비스 기반 인터페이스(SBI:Service-Based Interface)의 위협을 다룬다. 망 기능 가장(NF Impersonation)과 신뢰 남용(Trust Abuse), 탐색·저장소(NRF)의 오염, API 악용, 접근 토큰(Access Token)의 남용, HTTP/2 기반 서비스 거부가 중심이다. 표준이 정의한 호출 보호와 실제 사업자 구성에서 켜져 있는 보호의 차이를 구분해서 쓴다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 06-01 | NF Impersonation | 악성 NF가 정상 NF로 위장 | *TS 33.501* | NIST CSWP 36E · ENISA 5G 규격 보안(Security in 5G Specifications) · 논문 P3 | [보기](06-01-NF_Impersonation.md) |
| 06-02 | NF Discovery Poisoning | NRF의 NF 정보를 조작 | *TS 29.510* | NIST CSWP 36E · ENISA 위협 지형(Threat Landscape) · 논문 P3 | [보기](06-03-NRF_Compromise.md) |
| 06-03 | NRF Compromise | NRF를 장악하여 NF 전체에 영향 | *TS 29.510* | NIST CSWP 36E · ENISA 통제 매트릭스(5G Security Controls Matrix) · 논문 P3 · 논문 P4 | [보기](06-03-NRF_Compromise.md) |
| 06-04 | SBA API Abuse | 정상 API 권한을 악용 | *TS 29.500* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P3 | [보기](06-04-SBA_API_Abuse.md) |
| 06-05 | API Parameter Manipulation | API 입력값을 조작 | *TS 29.501* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P3 | [보기](06-04-SBA_API_Abuse.md) |
| 06-06 | OAuth Token Abuse | 인증 token을 탈취하거나 악용 | *TS 33.501* | NIST CSWP 36E · ENISA 5G 규격 보안 · 논문 P3 | [보기](06-06-OAuth_Token_Abuse.md) |
| 06-07 | HTTP/2 DoS | HTTP/2를 이용해 NF 자원 고갈 | *TS 29.500* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P3 · 논문 P4 | [보기](06-07-HTTP2_DoS.md) |
| 06-08 | HTTP/2 Stream Multiplexing Attack | 하나의 connection으로 다수 request를 보내 공격 | *TS 29.500* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P3 · 논문 P4 | [보기](06-07-HTTP2_DoS.md) |
| 06-09 | NF Service Flooding | 특정 NF API를 대량 호출 | *TS 29.500* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P3 | [보기](06-07-HTTP2_DoS.md) |
| 06-10 | Inter-NF Trust Abuse | NF 간 신뢰 관계(Trust Relationship)를 악용 | *TS 33.501* | NIST CSWP 36E · ENISA 5G 규격 보안 · 논문 P3 · 논문 P4 | [보기](06-01-NF_Impersonation.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
