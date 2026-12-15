# 02. Authentication & NAS (인증·NAS)

> 약어: AKA=Authentication and Key Agreement, EAP=Extensible Authentication Protocol, NAS=Non-Access Stratum, AMF=Access and Mobility Management Function, DoS=Denial of Service, 3GPP=3rd Generation Partnership Project

단말과 코어 사이의 인증 절차와 NAS 시그널링 보호를 다룬다. 5G-AKA와 EAP-AKA' 인증의 공격 표면(Attack Surface), 보안 컨텍스트의 동기화, NAS 메시지 보호의 약화(변조·재전송(Replay)·다운그레이드), 등록·서비스 요청(Registration Request / Service Request) 같은 시그널링 절차의 악용이 중심이다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([5G Authentication](../../fundamentals/authentication.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 02-01 | 5G-AKA Attack Surface | 5G AKA 인증절차를 대상으로 하는 공격 표면 | *TS 33.501* | NIST CSWP 36 · ENISA 5G 규격 보안(Security in 5G Specifications) · 논문 P1 · 논문 P2 | [보기](02-01-5G-AKA_Attack_Surface.md) |
| 02-02 | EAP-AKA' Attack | EAP 기반 인증 절차의 오용 또는 구현 취약점(Vulnerability) | *TS 33.501* | NIST CSWP 36 · ENISA 5G 규격 보안 · 논문 P1 | [보기](02-02-EAP-AKA_prime_Attack.md) |
| 02-03 | Authentication DoS | 인증 요청을 대량 발생시켜 네트워크 자원을 고갈시키는 공격 | *TS 33.501* | NIST CSWP 36 · ENISA 위협 지형(Threat Landscape) · 논문 P1 · 논문 P4 | [보기](02-03-Authentication_DoS.md) |
| 02-04 | Authentication Relay | 정상 인증 메시지를 중계해 인증 절차를 우회하려는 공격 | *TS 33.501* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](02-04-Authentication_Relay.md) |
| 02-05 | Authentication Context Exposure | 인증 관련 context가 잘못 관리되어 노출되는 문제 | *TS 33.501* | NIST CSWP 36 · ENISA 5G 규격 보안 · 논문 P1 | [보기](02-05-Authentication_Context_Exposure.md) |
| 02-06 | Security Context Desynchronization | UE와 네트워크의 보안 context가 서로 달라지는 문제 | *TS 33.501* | NIST CSWP 36 · ENISA 5G 규격 보안 · 논문 P1 | [보기](02-05-Authentication_Context_Exposure.md) |
| 02-07 | NAS Security Downgrade | 강력한 NAS 보안 대신 약한 보안 상태로 유도하는 공격 | *TS 33.501* | NIST CSWP 36F · ENISA 위협 지형 · 논문 P1 | [보기](02-07-NAS_Security_Downgrade.md) |
| 02-08 | Registration Request Flooding | Registration 요청을 폭주시켜 AMF 자원을 소모시키는 공격 | *TS 24.501* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](02-03-Authentication_DoS.md) |
| 02-09 | Deregistration Abuse | Deregistration 절차를 악용해 UE 서비스를 방해 | *TS 24.501* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](02-09-Deregistration_Abuse.md) |
| 02-10 | Service Request Abuse | Service Request를 반복 발생시켜 signaling/resource를 소모 | *TS 24.501* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](02-03-Authentication_DoS.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점 → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
