# 01. UE & Privacy (단말·프라이버시)

> 약어: SUPI=Subscription Permanent Identifier, SUCI=Subscription Concealed Identifier, 5G-GUTI=5G Globally Unique Temporary Identifier, IMSI=International Mobile Subscriber Identity, NAS=Non-Access Stratum, gNB=next generation NodeB, 3GPP=3rd Generation Partnership Project, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

가입자 식별자와 단말 프라이버시를 다룬다. 영구 식별자(SUPI), 이를 숨긴 식별자(SUCI), 임시 식별자(5G-GUTI)가 무선 구간(Radio Interface)과 초기 접속(Initial Access) 단계에서 어디서 노출되고 추적되는가가 중심 질문이다. 가짜 기지국(False Base Station)이나 설정 오류가 보호 설계를 어떻게 약하게 만드는지를 함께 본다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 15건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 01-01 | SUPI Exposure | 가입자의 영구 식별자인 SUPI가 공격자에게 노출되는 문제 | *TS 33.501* | NIST CSWP 36A · ENISA 위협 지형(Threat Landscape) · 논문 P1 · 논문 P2 | [보기](01-01-SUPI_Exposure.md) |
| 01-02 | IMSI/SUPI Catching | 가짜 기지국 등을 이용해 가입자 식별자를 수집하는 공격 | *TR 33.809*, *TS 33.501* | NIST CSWP 36A · ENISA 위협 지형 · 논문 P1 | [보기](01-05-False_Base_Station.md) (False Base Station 문서에서 함께 다룸) |
| 01-03 | SUCI Null Scheme | SUCI를 사용하더라도 null protection을 사용하면 식별정보 보호 효과가 제한되는 문제 | *TS 33.501* | NIST CSWP 36A · ENISA 5G 규격 보안(Security in 5G Specifications) · 논문 P1 | [보기](01-01-SUPI_Exposure.md) (SUPI Exposure 문서의 Null 방식·공개키 설정 경로에서 함께 다룸) |
| 01-04 | SUCI Misconfiguration | SUCI 보안 설정 오류로 가입자 privacy가 약화되는 문제 | *TS 33.501* | NIST CSWP 36A · ENISA 통제 매트릭스(5G Security Controls Matrix) · 논문 P1 | [보기](01-01-SUPI_Exposure.md) (SUPI Exposure 문서의 Null 방식·공개키 설정 경로에서 함께 다룸) |
| 01-05 | False Base Station | 공격자가 정상 gNB처럼 위장해 UE를 유인하는 공격 | *TR 33.809* | NIST CSWP 36A · ENISA 위협 지형 · 논문 P1 | [보기](01-05-False_Base_Station.md) |
| 01-06 | Rogue gNB | 악성 gNB를 이용한 가입자 및 signaling 공격 | *TR 33.809*, *TS 33.501* | NIST CSWP 36A · ENISA 위협 지형 · 논문 P1 | [보기](../04-gnb-interfaces/04-01-gNB_Impersonation.md) (망 연결형은 gNB Impersonation 문서에서, 전파 유인형은 [01-05](01-05-False_Base_Station.md)에서 함께 다룸) |
| 01-07 | Temporary Identity Tracking | 임시 식별자의 장기간 사용을 이용한 사용자 추적 | *TS 33.501* | NIST CSWP 36C · ENISA 위협 지형 · 논문 P1 | [보기](01-07-Temporary_Identity_Tracking.md) |
| 01-08 | GUTI Reallocation Failure | 임시 ID를 적절히 갱신하지 않아 위치·신원 추적이 가능해지는 문제 | *TS 33.501* | NIST CSWP 36C · ENISA 통제 매트릭스 · 논문 P1 | [보기](01-07-Temporary_Identity_Tracking.md) |
| 01-09 | SUPI-based Paging | Paging에서 SUPI가 사용될 경우 가입자 위치정보가 노출될 수 있는 문제 | *TS 24.501*, *TS 23.502* | NIST CSWP 36D · ENISA 위협 지형 · 논문 P1 | [보기](01-09-SUPI-based_Paging.md) |
| 01-10 | Paging Privacy Leakage | Paging 패턴을 이용한 특정 가입자의 존재·위치 추적 | *TS 23.502* | NIST CSWP 36D · ENISA 위협 지형 · 논문 P1 | [보기](01-09-SUPI-based_Paging.md) |
| 01-11 | Initial NAS Information Exposure | Initial NAS Message에 민감정보가 노출될 수 있는 문제 | *TS 24.501*, *TS 33.501* | NIST CSWP 36F · ENISA 5G 규격 보안 · 논문 P1 | [보기](01-11-Initial_NAS_Information_Exposure.md) |
| 01-12 | NAS Message Tampering | NAS signaling이 변조되는 공격 | *TS 24.501*, *TS 33.501* | NIST CSWP 36F · ENISA 5G 규격 보안 · 논문 P1 | [보기](01-12-NAS_Message_Tampering.md) |
| 01-13 | NAS Replay | 과거 NAS 메시지를 재전송해 정상 절차를 혼란시키는 공격 | *TS 33.501* | NIST CSWP 36F · ENISA 위협 지형 · 논문 P1 | [보기](01-12-NAS_Message_Tampering.md) |
| 01-14 | UE Identity Tracking | 여러 무선 이벤트를 결합해 사용자를 지속적으로 추적하는 공격 | *TS 33.501* | NIST CSWP 36C · NIST CSWP 36D · ENISA 위협 지형 · 논문 P1 · 논문 P2 | [보기](01-07-Temporary_Identity_Tracking.md) |
| 01-15 | UE Privacy Configuration Error | 표준에 있는 privacy 기능을 운영자가 제대로 활성화하지 않아 발생하는 문제 | *TS 33.501* | NIST CSWP 36A · NIST CSWP 36C · NIST CSWP 36D · ENISA 통제 매트릭스 · 논문 P1 | [보기](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
