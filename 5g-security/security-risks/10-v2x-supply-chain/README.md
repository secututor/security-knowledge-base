# 10. V2X & Supply Chain (V2X·공급망)

> 약어: V2X=Vehicle-to-Everything, SCAS=Security Assurance Specification, NESAS=Network Equipment Security Assurance Scheme, GSMA=GSM Association, 3GPP=3rd Generation Partnership Project

5G 위에 올라가는 차량 통신(V2X)과 장비·소프트웨어 공급 경로의 위험, 그리고 5G 구성 오류를 다룬다. V2X 메시지 위조·재전송·Sybil 공격, 공급망 침해, 보안 기능 설정 오류가 중심이다. 장비 보안 시험 틀(SCAS·NESAS)이 어디까지 보증하는지의 한계를 함께 본다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([5G Security in Practice](../../fundamentals/5g-security-in-practice.md))에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 5건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 10-01 | V2X Message Spoofing | 차량 메시지를 위조하여 다른 차량을 속이는 공격 | *TS 23.287*, *TS 33.536* | CISA·NSA 5G 자료 · ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) · 논문 P9 | [보기](10-01-V2X_Message_Spoofing.md) |
| 10-02 | V2X Sybil Attack | 하나의 공격자가 여러 차량 identity를 만들어내는 공격 | *TS 33.536* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P9 | [보기](10-01-V2X_Message_Spoofing.md) |
| 10-03 | V2X Replay Attack | 과거 차량 메시지를 재전송 | *TS 33.536* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P9 | [보기](10-01-V2X_Message_Spoofing.md) |
| 10-04 | Supply Chain Compromise | 장비·소프트웨어·오픈소스 공급망을 통해 공격 | *TS 33.117*, *TS 33.501* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) · ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | [보기](10-04-Supply_Chain_Compromise.md) |
| 10-05 | 5G Security Misconfiguration | 표준에 보안기능이 존재하지만 실제 운영환경에서 잘못 설정해 발생하는 취약점(Vulnerability) | *TS 33.501* | NIST CSWP 36 · CISA·NSA 5G 자료 · ENISA 위협 지형 · ENISA 통제 매트릭스 · ENISA 5G 규격 보안(ENISA Security in 5G Specifications) · 논문 P1 · ENISA NFV 보안 | [보기](10-05-5G_Security_Misconfiguration.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점 → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
