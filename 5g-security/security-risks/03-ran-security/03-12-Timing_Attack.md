# 03-12. Timing Attack (시간 동기·물리 계층 위조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, IEEE=Institute of Electrical and Electronics Engineers, ITU-T=International Telecommunication Union Telecommunication Standardization Sector, O-RAN=Open Radio Access Network, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

Timing Attack(시간 동기 공격)은 무선망이 의존하는 **시간·동기 정보를 방해하거나 위조해** 단말이나 기지국이 잘못된 시점·셀에 맞추게 하는 위협이다. 동기는 두 층에 있다. 단말은 기지국이 보내는 동기 신호(Synchronization Signal)로 셀의 시점을 맞추고, 기지국은 위성 항법 신호(GNSS:Global Navigation Satellite System)나 전송망(Transport Network)의 시간 동기 프로토콜(Time Synchronization Protocol)로 망 전체의 시점을 맞춘다. 동기 신호와 방송 정보(Broadcast Information)는 단말이 셀을 찾을 때 쓰는 보안 이전 정보이고, 기지국이 쓰는 시간 원천(Time Source)의 신뢰성과 물리적 보호는 *3GPP TS 33.501*이 직접 보장하는 기능이 아니다.

- 이 문서는 03-12 Timing Attack과 함께 03-13 Synchronization Signal Attack(동기 신호 위조), 03-14 Physical-layer Spoofing(물리 계층 신호 위조)을 다룬다. 세 이슈는 **암호 보호가 없는 물리 계층의 시점·신호를 정상인 것처럼 꾸미는 위협**이라는 점이 같다.
- 동기 신호를 포함한 채널을 **방해해 수신을 막는** 공격은 [03-01 RF Jamming](03-01-RF_Jamming.md), 가짜 셀로 단말을 끌어와 식별자를 얻거나 다른 공격으로 잇는 경우는 [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md), 연결 중 단말의 전송 시점 조정 명령(Timing Advance Command) 위조는 [03-10 MAC CE Abuse](03-10-MAC_CE_Abuse.md)에서 다룬다.
- 이 문서는 위조 신호로 **시점과 셀 판단을 흐트러뜨리는 것**과 **기지국의 시간 원천을 공격하는 것**에 초점을 둔다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 공격이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 동기 신호 블록(SSB:Synchronization Signal Block) | 셀 발견, 시점 맞춤, 물리 셀 식별(Physical Cell Identification) | 주 동기 신호(PSS:Primary Synchronization Signal)·보조 동기 신호(SSS:Secondary Synchronization Signal)와 방송 채널(PBCH:Physical Broadcast Channel), 그 복조 기준 신호(DM-RS:Demodulation Reference Signal)로 이뤄진다. 방송 채널은 기본 시스템 정보(MIB:Master Information Block)를 싣는다 |
| 방송 시스템 정보(Broadcast System Information) | 셀 접근에 필요한 설정 | 방송 채널과 별도 하향 전송으로 전달되며, 단말이 접속 전에 읽는다. 단말별 PDCP(Packet Data Convergence Protocol) 보호가 적용되지 않는다 |
| 물리 계층 신호 일반 | 제어·데이터 채널의 신호 | 정상 신호에 겹쳐 보낸 위조 신호가 먼저 해독될 수 있다 |
| 기지국의 시간 원천 | GNSS 수신기, 전송망의 시간 동기(PTP:Precision Time Protocol) | 기지국과 이웃 기지국(Neighbour gNB)의 시점을 맞추는 기준 |
| 시분할 이중화(TDD:Time Division Duplex) 셀 | 상향·하향 전송 구간의 정렬 | 이웃 셀과 시점이 어긋나면 상향과 하향이 서로 간섭한다 |
| 개방형 프런트홀(Open Fronthaul)의 동기 | 무선부(O-RU:Radio Unit)와 분산 부분(DU:Distributed Unit)의 시점 | O-RAN 프런트홀은 동기를 제어·사용자 평면(Control and User Planes)과 구분한 동기 평면(Synchronization Plane, S-Plane)으로 전달한다. 논리적·프로토콜적 구분이며 물리적으로 분리된 망이라는 뜻은 아니다 |

- 핵심 표면은 **단말이 확인 없이 따르는 보안 이전 신호**와 **기지국이 외부에서 받아오는 시간 기준**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 동기 신호·방송 정보의 무보호 | 단말은 셀을 찾는 단계에서 동기 신호와 방송 정보를 받으며, 동기 신호와 기본 방송 시스템 정보에는 일반적인 출처 인증(Source Authentication)이나 암호학적 무결성(Integrity) 보호가 적용되지 않는다. 보안은 셀에 접속하고 인증을 거친 뒤에야 활성화된다 | 표준 구조 | 셀 범위에서 하향 신호를 보낼 수 있는 장비 |
| 신호 겹쳐 보내기(Signal Overshadowing) | 정상 신호와 같은 시간·주파수에 더 유리한 세기로 위조 신호를 보내면 단말이 위조 신호를 먼저 해독할 수 있다. 연구 문헌은 LTE(Long Term Evolution) 방송 정보 등에서 이런 위조를 분석했다 | 무선 매체의 특성과 연구 문헌의 분석 | 셀과의 정밀한 시간·주파수 동기, 대상 신호 구조의 파악. 모든 환경에서 성립한다는 뜻은 아니다 |
| 위조 동기 신호로 인한 셀 판단 혼란 | 위조 동기 신호가 더 강하게 수신되면 단말이 엉뚱한 시점에 맞추거나, 접속할 수 없는 셀을 측정·선택하려다 시간을 쓴다 | 표준 구조와 단말 구현 | 단말의 셀 선택 기준(Cell Selection Criterion)을 만족하는 신호 세기 |
| GNSS 신호의 취약성 | 기지국의 시간 원천으로 쓰는 GNSS 신호는 지상에서 약하게 수신되고, 민간 신호는 출처 인증이 일반적이지 않아 방해·위조에 노출된다 | 외부 시스템의 특성 | 기지국 사이트(Cell Site) 근처에서 GNSS 대역에 신호를 낼 수 있는 장비 |
| 전송망 시간 동기의 보호 | 전송망으로 시간을 전달하는 PTP는 *IEEE 1588*에 선택적으로 적용하는 메시지 인증·무결성 보호 기능이 있으나 실제 적용은 장비 지원, 키 관리(Key Management), 망 구성에 따른다. 보호가 없으면 전송망에 접근한 공격자가 시간 메시지를 위조할 수 있고, 인증된 메시지라도 경로에서 지연시키면 시간 오차가 생긴다 | 사업자 설정(Operator Configuration)과 장비 구현 | 시간 동기 경로의 전송망 접근 |
| 시간 원천 이중화의 부족 | 시간 원천이 하나뿐이고 이상을 감지하지 못하면, 원천이 오염되는 동안 잘못된 시간을 그대로 따른다 | 사업자 설계·운영 | 이중화·이상 감지가 없는 구성 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 동기 신호와 방송 정보의 무보호는 단말이 셀을 찾기 위한 표준 구조이고, 기지국이 쓰는 GNSS·PTP 시간 원천의 신뢰성과 물리적 보호는 *3GPP TS 33.501*이 직접 보장하지 않으므로 GNSS 보안, PTP 보안, 동기 인프라의 별도 보안 설계가 필요하다. 그렇다고 5G 시스템의 시간 동기와 관련된 인터페이스가 모두 3GPP 보안 범위 밖이라는 뜻은 아니다.
- 3GPP는 연구 보고서(*3GPP TR 33.809*)에서 가짜 기지국(False Base Station) 대응을 위해 해시 검증, 디지털 서명(Digital Signature) 등 여러 방식의 시스템 정보 보호(System Information Protection) 방안을 검토했다. 연구 보고서의 방안은 *3GPP TS 33.501 V19.7.0 (Release 19)*의 필수 보안 기능이 아니다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 위조 동기 신호 | 셀 범위에서 하향 신호를 보낼 수 있는 장비 | 위조 신호가 정상 셀보다 유리하게 수신됨 | 단말의 셀 발견 지연, 접속 실패. 가짜 셀로 연결까지 끌어오는 경우는 01-05 |
| B. 방송 정보 겹쳐 보내기 | 셀과 정밀하게 동기하고 신호를 겹쳐 보낼 수 있는 장비 | 대상 방송 신호의 구조·시점 파악, 위조 신호가 먼저 해독됨 | 단말이 잘못된 접근 설정을 읽어 접속 지연·실패. 연구 문헌 수준 |
| C. 기지국 GNSS 방해·위조 | 기지국 사이트 근처에서 GNSS 대역 신호를 낼 수 있는 장비 | 기지국이 GNSS를 유일한 시간 원천으로 쓰거나, 보조 원천으로 전환하는 기준이 약함 | 기지국 시점의 이탈. 시분할 이중화 셀에서는 이웃 셀과 교차 링크 간섭(Cross-Link Interference)이 생겨 성능 저하 |
| D. 전송망 시간 메시지 위조·지연 | 시간 동기 경로의 전송망 접근 | 시간 동기 메시지에 보호가 없거나(위조), 보호가 있어도 경로 지연(Path Delay) 조작을 감지하지 못함(지연) | 기지국 시점의 점진적 이탈 |
| E. 프런트홀 동기 방해 | 개방형 프런트홀 구간의 접근 | 동기 평면의 보호·감시가 없음 | 무선부의 시점 이탈과 서비스 저하 → [09. O-RAN](../09-oran-security/README.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as 시간 원천
    participant X as 공격 장비
    participant G as 기지국
    participant N as 이웃 기지국
    S->>G: 정상 시간 기준
    S->>N: 정상 시간 기준
    X->>G: GNSS 방해·위조 신호
    Note over G: 원천 이상 감지 시 보조 원천 전환<br/>감지 못 하면 시점 이탈
    G-->>N: 어긋난 상향·하향 구간
    Note over G,N: 시분할 셀 사이 간섭, 성능 저하
```

텍스트 설명: 기지국과 이웃 기지국은 같은 시간 원천으로 시점을 맞춘다. 공격 장비가 기지국 사이트 근처에서 GNSS 신호를 방해하거나 위조하면, 기지국이 원천 이상을 감지할 때는 보조 원천이나 자체 유지(Holdover) 동작으로 넘어가고, 감지하지 못하면 잘못된 시간을 따라 시점이 이탈한다. 시분할 이중화 셀에서 시점이나 상향·하향 전환 시점이 어긋나면 한 셀의 하향 송신이 이웃 셀의 상향 수신 구간에 겹쳐 간섭이 생긴다. 셀 사이의 상향·하향 구성 차이와 전환 구간 설정도 영향을 준다. 이 그림은 설명용 모델이며 실제 영향은 시간 원천 구성, 보조 원천 전환 기준, 셀 배치에 따른다.

- 단말을 겨냥한 시나리오(A·B)는 **셀 범위의 하향 송신 능력**을, 기지국을 겨냥한 시나리오(C~E)는 **사이트 근처의 무선 위치나 전송망·프런트홀 접근**을 전제로 한다. 전파 사용은 각국 전파법의 규제를 받는다.
- 이 문서는 신호 생성·위조 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 단말의 셀 발견·접속 지연과 실패, 셀 사이 간섭, 처리량 감소 | 위조 신호가 우세하게 수신되는 범위, 또는 시간 원천이 오염되는 동안 |
| 영향 범위 | 단말 대상 공격은 공격 장비 주변, 시간 원천 공격은 그 원천을 쓰는 기지국과 이웃 셀 | 공격 위치와 시간 원천 구성에 따라 다르다 |
| 무결성(Integrity)·기밀성(Confidentiality) | 이 위협만으로 보호된 메시지 내용이 바뀌거나 드러나지는 않는다 | 보안 이전 신호와 시간 기준의 문제이므로 |
| 보안 수준 | 단말을 가짜 셀로 끌어오는 공격의 보조 수단이 될 수 있다 | 가짜 셀이 단말의 선택 조건을 만족하는 경우 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |

- 영향의 크기는 **위조 신호의 우세 범위와 지속 시간, 기지국 시간 원천의 이중화와 이상 감지**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 시간 원천 이중화(GNSS와 전송망 시간 동기, 안정적 발진기(Oscillator)의 자체 유지) | 사업자 설계 | 한 원천이 오염되어도 시점을 유지한다. 자체 유지 가능 시간은 발진기 성능에 따른다 |
| GNSS 수신 이상 감지와 방해 내성 안테나(Anti-jam Antenna) | 사업자 운영과 장비 선택 | 시나리오 C를 줄인다. 감지 기준이 느슨하면 점진적 위조를 놓칠 수 있다 |
| 시간 동기 경로의 보호와 분리(*IEEE 1588* 보안 기능, 전송망 분리) | 표준이 정의한 선택 기능과 사업자 설정 | 메시지 위조를 막는다. 장비 지원과 키 관리가 필요하며, 인증만으로는 경로 지연 조작을 막지 못하므로 지연 이상 감지와 동기 경로 이중화를 함께 쓴다 |
| 프런트홀 접근 통제(Access Control)와 동기 감시 | 사업자 운영과 O-RAN 보안 요구 | 시나리오 E를 줄인다 → [09. O-RAN](../09-oran-security/README.md) |
| 가짜 기지국 대응 | 운영 통제와 연구 단계 방안 | 시나리오 A·B의 전제를 줄인다. 보안 이전 신호의 위조 자체는 규격상 남는다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| 간섭·이상 신호 탐지와 규제 집행 협조 | 사업자 운영과 당국 | 위조 장비의 위치를 찾아 제거한다. 집행 권한은 당국에 있다 |

- 망의 시간·위상 동기(Time and Phase Synchronization) 요구는 *ITU-T G.8271* 계열 권고가 다룬다. 이 권고는 동기 품질의 요구이며 동기 신호의 보안을 보장하는 규격은 아니다.

### 6.2 탐지

- 기지국의 시간 원천 상태(GNSS 수신 품질·위성 수, 원천 전환, 시간 오차)를 감시하고, 여러 사이트에서 동시에 이상이 나면 지역 방해를 의심한다.
- 시분할 셀 사이 간섭 지표가 특정 사이트 주변에서 급증하는지 본다.
- 단말 측정 보고(Measurement Report)에 알려지지 않은 셀이 나타나는지 본다(가짜 셀 탐지와 연결).

### 6.3 점검

- 시간 원천의 이중화와 전환 기준, GNSS 이상 감지, 시간 동기 경로의 보호·분리, 프런트홀 접근 통제, 무선 이상 신호 감시를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(보안 이전 신호의 무보호)**와 **사업자 설계(시간 원천 구성·보호)**를 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.211* | 동기 신호·방송 채널을 포함한 물리 채널(Physical Channel) 구조 |
| 3GPP | *3GPP TS 38.213* | 셀 탐색(Cell Search)과 동기 절차 |
| 3GPP | *3GPP TS 38.331* | 방송 시스템 정보 |
| 3GPP | *3GPP TR 33.809* | 가짜 기지국 대응 연구(방송 정보 보호 후보 방안, 연구 보고서) |
| 시간 동기 | *IEEE 1588*, *ITU-T G.8271* | 전송망 시간 동기 프로토콜, 망 동기 요구 |
| O-RAN | O-RAN WG11 | 개방형 프런트홀 보안 |
| 미국 | CISA·NSA 5G 자료 | 5G 인프라 위협 벡터 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 물리 계층 위협(방해·위조·동기) |
| 논문 | P1, P2 | 5G SA 공격 조사(물리 계층 공격 포함), 5G 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [03-01 RF Jamming](03-01-RF_Jamming.md) — 전파 방해(Radio Jamming)
- [03-10 MAC CE Abuse](03-10-MAC_CE_Abuse.md) — 전송 시점 조정 명령 위조
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 가짜 기지국
- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — O-RAN 보안 구조
- [Security Risks 03. RAN](README.md)

## 출처

- 3GPP, *TS 38.211*, *TS 38.213*, *TS 38.331*, *TR 33.809*.
- *IEEE 1588*, *ITU-T G.8271*, O-RAN WG11 보안 규격.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
