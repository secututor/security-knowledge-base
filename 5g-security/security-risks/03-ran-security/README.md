# 03. RAN (무선 접속망)

> 약어: RAN=Radio Access Network, RRC=Radio Resource Control, MAC=Medium Access Control, CE=Control Element, HARQ=Hybrid Automatic Repeat Request, RF=Radio Frequency, PDCCH=Physical Downlink Control Channel, PDSCH=Physical Downlink Shared Channel, PUSCH=Physical Uplink Shared Channel, PRACH=Physical Random Access Channel, RACH=Random Access Channel, 3GPP=3rd Generation Partnership Project, DL=Downlink, UL=Uplink

무선 구간(물리 계층·MAC·RRC)에서 일어나는 위협을 다룬다. 전파 간섭(Radio Interference)과 채널별 재밍, 임의 접속 절차(Random Access Procedure)의 악용, RRC 제어 메시지 조작, MAC·HARQ 제어, 동기·타이밍 공격(Synchronization and Timing Attacks)이 중심이다. 무선 구간의 공격은 공격자의 위치·장비·전파 환경에 크게 좌우되므로, 문서는 공격 전제를 함께 적는다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 15건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 03-01 | RF Jamming | 무선 주파수를 방해해 통신 자체를 마비 | *TS 38.211* | CISA·NSA 5G 자료 · ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) · 논문 P1 · 논문 P2 | [보기](03-01-RF_Jamming.md) |
| 03-02 | PDCCH Jamming | 제어채널(Control Channel)을 집중적으로 방해 | *TS 38.211*, *TS 38.213* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-01-RF_Jamming.md) (RF Jamming 문서에서 함께 다룸) |
| 03-03 | PDSCH Jamming | DL 데이터 전송을 방해 | *TS 38.211* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-01-RF_Jamming.md) (RF Jamming 문서에서 함께 다룸) |
| 03-04 | PUSCH Jamming | UL 데이터 전송을 방해 | *TS 38.211* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-01-RF_Jamming.md) (RF Jamming 문서에서 함께 다룸) |
| 03-05 | PRACH Attack | Random Access 절차를 공격 | *TS 38.211*, *TS 38.321* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-05-PRACH_Attack.md) |
| 03-06 | RACH Flooding | RACH 요청을 폭주시켜 무선 자원(Radio Resource)을 고갈 | *TS 38.321* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-05-PRACH_Attack.md) |
| 03-07 | RRC Manipulation | RRC 메시지를 악용한 제어 공격 | *TS 38.331* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](03-07-RRC_Manipulation.md) |
| 03-08 | RRC Release Attack | RRC 연결을 반복적으로 끊어 서비스 방해 | *TS 38.331* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](03-07-RRC_Manipulation.md) |
| 03-09 | RRC Reconfiguration Abuse | RRC 재구성 절차(RRC Reconfiguration Procedure)를 악용 | *TS 38.331* | NIST CSWP 36 · ENISA 위협 지형 · 논문 P1 | [보기](03-07-RRC_Manipulation.md) |
| 03-10 | MAC CE Abuse | MAC Control Element를 이용한 protocol abuse | *TS 38.321* | NIST CSWP 36 · ENISA 5G 규격 보안(ENISA Security in 5G Specifications) · 논문 P1 | [보기](03-10-MAC_CE_Abuse.md) |
| 03-11 | HARQ Manipulation | HARQ 동작을 방해하여 통신 성능 저하 | *TS 38.321*, *TS 38.213* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-10-MAC_CE_Abuse.md) |
| 03-12 | Timing Attack | 시간 동기(Time Synchronization) 관련 정보를 공격 | *TS 38.211*, *TS 38.213* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-12-Timing_Attack.md) |
| 03-13 | Synchronization Signal Attack | synchronization signal을 이용한 공격 | *TS 38.211* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-12-Timing_Attack.md) |
| 03-14 | Physical-layer Spoofing | 정상 무선 신호처럼 위조 | *TS 38.211* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 · 논문 P2 | [보기](03-12-Timing_Attack.md) |
| 03-15 | Radio Resource Exhaustion | 무선 자원을 고갈시키는 DoS | *TS 38.300 series* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P1 | [보기](03-05-PRACH_Attack.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
