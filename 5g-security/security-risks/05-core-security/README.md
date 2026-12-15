# 05. Core (코어망)

> 약어: AMF=Access and Mobility Management Function, SMF=Session Management Function, UPF=User Plane Function, UDM=Unified Data Management, UDR=Unified Data Repository, AUSF=Authentication Server Function, PCF=Policy Control Function, NRF=Network Repository Function, GTP-U=GPRS Tunnelling Protocol User Plane, PFCP=Packet Forwarding Control Protocol, DoS=Denial of Service, 3GPP=3rd Generation Partnership Project, PDU=Protocol Data Unit

코어망의 개별 망 기능(NF:Network Function)과 사용자 평면(User Plane) 프로토콜의 위협을 다룬다. 접속·세션·사용자 평면 기능의 서비스 거부, 가입 데이터(UDM·UDR)의 노출, 인증·정책·저장소 기능의 악용, 사용자 평면 터널(GTP-U)과 제어 프로토콜(PFCP)의 위조가 중심이다. 망 기능 사이 호출의 인가(Authorization)·신뢰 문제는 SBA 카테고리가 다룬다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([5G Security Architecture](../../fundamentals/5g-security-architecture.md)와 [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 05-01 | AMF DoS | AMF에 요청을 집중시켜 핵심 control-plane 마비 | *TS 23.501*, *TS 23.502* | NIST CSWP 36E · ENISA 위협 지형(Threat Landscape) · 논문 P1 · 논문 P4 | [보기](05-01-AMF_DoS.md) |
| 05-02 | SMF DoS | PDU Session 요청을 이용한 SMF 공격 | *TS 23.502* | NIST CSWP 36E · ENISA 위협 지형 · 논문 P1 · 논문 P4 | [보기](05-01-AMF_DoS.md) |
| 05-03 | UPF DoS | User-plane 자원 고갈 | *TS 23.501* | NIST CSWP 36E · ENISA 위협 지형 · 논문 P1 | [보기](05-01-AMF_DoS.md) |
| 05-04 | UDM Data Exposure | 가입자 데이터가 UDM에서 노출 | *TS 29.503* | NIST CSWP 36E · ENISA 통제 매트릭스(5G Security Controls Matrix) · 논문 P4 | [보기](05-04-UDM_Data_Exposure.md) |
| 05-05 | UDR Data Exposure | 가입자 데이터 저장소 공격 | *TS 29.504* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P4 | [보기](05-04-UDM_Data_Exposure.md) |
| 05-06 | AUSF Attack | 인증 서버(Authentication Server)를 대상으로 한 공격 | *TS 29.509* | NIST CSWP 36 · ENISA 5G 규격 보안(Security in 5G Specifications) · 논문 P1 · 논문 P4 | [보기](05-06-AUSF_Attack.md) |
| 05-07 | PCF Manipulation | 정책을 조작하여 가입자 서비스 변경 | *TS 29.507*, *TS 29.512* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P4 | [보기](05-07-PCF_Manipulation.md) |
| 05-08 | NRF Attack | Network Function Repository 공격 | *TS 29.510* | NIST CSWP 36E · ENISA 통제 매트릭스 · 논문 P3 · 논문 P4 | [보기](../06-sba-security/06-03-NRF_Compromise.md) (NRF Compromise 문서에서 함께 다룸) |
| 05-09 | GTP-U Spoofing | User-plane 패킷 위조 | *TS 29.281* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](05-09-GTP-U_Spoofing.md) |
| 05-10 | PFCP Manipulation | SMF-UPF 사이 PFCP 제어 메시지 공격 | *TS 29.244* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P1 · 논문 P4 | [보기](05-09-GTP-U_Spoofing.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
