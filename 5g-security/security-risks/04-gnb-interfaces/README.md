# 04. gNB Interfaces (기지국 인터페이스)

> 약어: gNB=next generation NodeB, NG=기지국과 코어 사이 인터페이스, NGAP=NG Application Protocol, XnAP=Xn Application Protocol, CU=Central Unit, DU=Distributed Unit, CP=Control Plane, UP=User Plane, RAN=Radio Access Network, 3GPP=3rd Generation Partnership Project, PDU=Protocol Data Unit

기지국과 코어 사이(NG), 기지국 사이(Xn), 기지국 내부 분리 구조(CU·DU 사이의 F1, CU 제어·사용자 부분(CU-CP/CU-UP:Control Plane and User Plane Parts) 사이의 E1) 인터페이스의 위협을 다룬다. 기지국 가장(gNB Impersonation), 인터페이스 프로토콜 메시지 조작과 폭주, 설정 변조(Configuration Tampering)가 중심이며, 인터페이스를 어떤 망 도메인 보호(NDS:Network Domain Security)로 감싸는지에 따라 위험이 달라진다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([5G Security Architecture](../../fundamentals/5g-security-architecture.md)와 [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 04-01 | gNB Impersonation | 공격자가 정상 gNB로 위장 | *TS 38.401* | CISA·NSA 5G 자료 · ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) · 논문 P1 | [보기](04-01-gNB_Impersonation.md) |
| 04-02 | NGAP Flooding | gNB-AMF 간 NGAP signaling 폭주 | *TS 38.413* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 · 논문 P4 | [보기](04-02-NGAP_Flooding.md) |
| 04-03 | NGAP Manipulation | NGAP 메시지 변조 | *TS 38.413* | NIST CSWP 36 · ENISA 5G 규격 보안(ENISA Security in 5G Specifications) · 논문 P1 | [보기](04-03-NGAP_Manipulation.md) |
| 04-04 | XnAP Attack | gNB 간 Xn signaling 공격 | *TS 38.423* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](04-03-NGAP_Manipulation.md) |
| 04-05 | Xn Interface DoS | Xn interface 자원 고갈 | *TS 38.423* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](04-02-NGAP_Flooding.md) |
| 04-06 | F1-C Attack | CU-DU control interface 공격 | *TS 38.473* | NIST CSWP 36E · ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) · 논문 P1 | [보기](04-06-F1-C_Attack.md) |
| 04-07 | F1-U Attack | CU-DU user-plane interface 공격 | *TS 38.425*, *TS 38.474* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P1 | [보기](04-06-F1-C_Attack.md) |
| 04-08 | E1 Attack | CU-CP와 CU-UP 사이 interface 공격 | *TS 38.463* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P1 | [보기](04-06-F1-C_Attack.md) |
| 04-09 | RAN Configuration Tampering | gNB 설정값을 불법 변경 | *TS 38.401* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P1 | [보기](04-09-RAN_Configuration_Tampering.md) |
| 04-10 | RAN Signaling Storm | 대량 signaling으로 RAN 자원을 고갈 | *TS 38.401* | NIST CSWP 36E · ENISA 위협 지형 · 논문 P1 | [보기](04-02-NGAP_Flooding.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
