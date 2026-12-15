# 04-06. F1-C Attack (기지국 내부 분리 인터페이스 공격)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, O-RAN=Open Radio Access Network

## 1. 개요 (What)

F1-C Attack(기지국 내부 분리 인터페이스 공격)은 기지국(gNB:next generation NodeB)을 중앙 부분(CU:Central Unit)과 분산 부분(DU:Distributed Unit)으로, CU를 다시 제어 부분(CU-CP:CU Control Plane)과 사용자 데이터 부분(CU-UP:CU User Plane)으로 나눈 구조에서, 그 사이 인터페이스(F1-C·F1-U·E1)의 메시지와 데이터를 **도청·변조·삽입하거나 한쪽 장비를 침해해** 단말의 무선 설정·데이터 전달·보안 설정에 영향을 주려는 위협이다. 분리 구조(Split Architecture)는 구현·배치 선택이며 모든 기지국이 나뉘는 것은 아니다. 나뉘면 하나의 장비 안에 있던 통신이 **망을 지나는 인터페이스**가 된다.

- 분리 구조에서 MAC(Medium Access Control)·RLC(Radio Link Control)·물리 계층은 DU가, PDCP(Packet Data Convergence Protocol)·RRC(Radio Resource Control)는 CU가 처리한다. 접속 계층 보호는 PDCP에서 적용되므로 **보안이 활성화된 뒤 보호 대상 RRC 메시지는 CU의 PDCP에서 암호화·무결성(Integrity) 보호된 뒤 F1AP(F1 Application Protocol)의 RRC 컨테이너(RRC Container)에 담겨** 지난다. 초기 접속과 보안 활성화(Security Activation) 전의 RRC 메시지(연결 설정(Connection Setup) 요청(RRC Setup Request)·연결 설정·연결 설정 완료(RRC Setup Complete) 등)는 이 보호를 받지 않는다. 사용자 데이터는 F1-U에서 PDCP 형태로 지나되 암호화 여부는 그 세션의 사용자 평면(User Plane) 보호 적용에 따른다.
- 이 문서는 04-06 F1-C Attack과 함께 04-07 F1-U Attack(CU–DU 사용자 평면 인터페이스 공격), 04-08 E1 Attack(CU-CP–CU-UP 인터페이스 공격)을 다룬다. 세 이슈는 **분리형 기지국(Split gNB) 내부 인터페이스의 보호와 양끝 장비의 신뢰에 의존하는 위협**이라는 점이 같다.
- 기지국과 코어·이웃 기지국(Neighbour gNB) 사이의 메시지 변조는 [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md), 기지국 가장은 [04-01 gNB Impersonation](04-01-gNB_Impersonation.md), DU가 처리하는 MAC 계층의 악용은 [03-10 MAC CE Abuse](../03-ran-security/03-10-MAC_CE_Abuse.md), O-RAN의 개방형 프런트홀(무선부(O-RU:Radio Unit)–DU)은 [09. O-RAN](../09-oran-security/README.md)에서 다룬다.
- 인터페이스별 보호 요구는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호(NDS:Network Domain Security)](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에, 분리 구조의 위치는 [5G Security Architecture 2.1 5G 시스템의 구성](../../fundamentals/5g-security-architecture.md#21-5g-시스템의-구성)에 있다.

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
| F1-C(CU-CP–DU 제어, F1AP) | 단말 문맥(UE Context) 설정·변경, RRC 메시지 전달, 시스템 정보(System Information), 페이징 | RRC 메시지는 F1AP 안에 담겨 오간다 |
| DU가 만든 무선 설정 | DU가 담당하는 무선 자원(Radio Resource) 설정(셀 그룹 설정(Cell Group Configuration)) | DU가 만든 설정을 F1AP 응답으로 CU에 보내고, CU가 RRC 재구성(Reconfiguration) 등에 넣어 보호한 뒤 단말에 보낸다 |
| F1-U(CU-UP–DU 사용자 평면) | 사용자 데이터(PDCP 형태), 흐름 제어(Flow Control)·전달 상태 정보(Data Delivery Status) | GTP-U(GPRS Tunnelling Protocol User Plane) 터널과 NR 사용자 평면 프로토콜(NR User Plane Protocol)로 전달된다 |
| E1(CU-CP–CU-UP, E1AP:E1 Application Protocol) | 베어러 문맥 설정(Bearer Context Setup), 사용자 평면 보안 정보 | CU-CP가 베어러 문맥 설정의 보안 정보로 CU-UP에 사용자 평면 암호화·무결성 알고리즘과 키를 전달한다. 키·알고리즘 전달과 실제 보호 활성화는 다르며, 보호 적용 여부는 SMF의 사용자 평면 보안 정책(Security Policy)과 활성화 절차를 따른다 |
| DU·CU-UP 장비 | 분리된 각 부분의 소프트웨어와 관리 접근 | 각각이 별도 사이트·플랫폼에 놓일 수 있다 |

- 핵심 표면은 **분리 전에는 장비 내부였던 통신이 지나는 전송망(Transport Network)**과 **보호가 끝나는 각 부분의 장비**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 내부 통신의 외부화 | 분리 구조에서는 CU와 DU, CU-CP와 CU-UP가 서로 다른 장소·플랫폼에 놓일 수 있어, 그 사이 통신이 전송망을 지난다 | 구현·배치 선택 | 분리 구조를 쓰고, 공격자가 그 전송망에 도달 |
| 구간 보호의 적용 | *3GPP TS 33.501*은 F1-C·F1-U·E1에 기밀성(Confidentiality)·무결성·재생 방지(Replay Protection) 보호 요구와 IPsec(Internet Protocol Security) 구현·지원, 제어 인터페이스(F1-C·E1)의 DTLS(Datagram Transport Layer Security) 지원 같은 요구를 정의한다. 이 요구가 보호를 실제로 켜야 한다는 뜻은 아니며, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책에 따라 정해진다. F1-C와 F1-U는 서로 다른 인터페이스이므로 각각의 보안 정책과 보호 구성을 적용할 수 있다(규격이 독립된 터널을 반드시 요구하는 것은 아니다) | 사업자 설정(Operator Configuration)과 표준이 허용한 선택 | 해당 구간에 암호 보호가 없음 |
| PDCP 보호의 범위 | 보안 활성화 뒤의 RRC 메시지와 사용자 데이터는 PDCP 형태로 지나므로, F1 구간의 공격자가 그 내용을 읽거나 바꾸려면 PDCP 보호를 넘어야 한다. 다만 보안 활성화 전 RRC 메시지, F1AP 자체의 필드, 사용자 평면 암호화가 적용되지 않은 세션의 데이터는 PDCP 보호가 없다 | 표준 구조 | 해당 메시지·세션이 PDCP 보호 밖에 있음 |
| CU가 보호하기 전의 무선 설정 | DU가 만든 무선 설정은 F1-C로 CU에 전달된 뒤 CU가 RRC 메시지에 넣어 PDCP로 보호한다. 그래서 F1-C 구간이나 DU에서 바뀐 설정은 정상 보호를 받은 채 단말에 전달될 수 있다 | 표준 구조(구간 보호와 DU 신뢰에 의존) | 보호 없는 F1-C 구간의 변조 위치, 또는 DU 침해 |
| E1의 사용자 평면 키 전달 | CU-CP는 E1로 CU-UP에 사용자 평면 보호 키와 알고리즘을 전달한다. 보호가 없는 E1에서 이 정보가 드러나거나 바뀌면 해당 세션의 사용자 평면 보호가 무력화될 수 있다 | 표준 구조(구간 보호에 의존) | 보호 없는 E1 구간의 도청·변조 위치 |
| 사용자 평면 프로토콜의 무보호 | F1-U의 NR 사용자 평면 프로토콜 자체는 기밀성·무결성·재생 방지 기능을 제공하지 않으며, F1-U 전송 보호는 별도 인터페이스 보안(IPsec)에 의존한다. 보호가 없는 구간에서 흐름 제어·전달 상태 정보가 바뀌면 전송 속도 조절과 재전송이 어긋난다 | 프로토콜 설계 | 보호 없는 F1-U 구간의 변조 위치 |
| 분리된 장비의 침해 | DU·CU-UP는 각자 신뢰된 종단이다. DU는 PDCP 보호 내용을 풀지 못하지만 무선 자원과 데이터 전달을 통제하고, CU-UP는 사용자 평면 키를 가지므로 침해되면 해당 세션의 사용자 데이터가 드러날 수 있다 | 구현·운영 | 장비·관리 접근·실행 플랫폼의 침해 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 분리 구조와 그에 따른 인터페이스는 표준이 정의한 선택이고, 위험을 가르는 것은 구간 보호의 실제 적용과 분리된 장비가 놓인 환경이다.
- 분리 구조에서 DU는 셀 사이트처럼 물리 접근이 쉬운 곳에, CU는 집중된 데이터센터나 가상화 기반(NFVI:NFV Infrastructure)에 놓이는 경우가 많다. 이 배치는 구현 선택이며, 각 위치의 물리·실행 기반 보호가 구간 보호와 함께 평가되어야 한다.

**4G와의 차이.** 4G(EPC에 연결되는 E-UTRAN)의 기본 구조는 기지국이 RRC부터 물리 계층까지 통합하는 형태였고, 5G NR의 F1·E1 같은 분리 구조를 기본 아키텍처로 정의하지 않았다. 다만 3GPP는 LTE 기지국의 CU·DU 분리를 연구했고, 5G 코어에 연결되는 E-UTRA 기지국(ng-eNB)에는 W1 인터페이스가 따로 정의되었다. 5G NR은 F1과 E1로 분리 구조를 본격적으로 표준화했고, 그만큼 보호해야 할 구간과 신뢰해야 할 장비가 늘었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. F1-C 구간의 무선 설정 변조(Configuration Tampering) | CU–DU 사이 전송망의 경로 위치 | F1-C에 암호 보호가 없음 | DU가 만든 무선 설정을 바꿔 CU가 보호해 단말에 보내게 함. 연결 품질 저하·연결 실패 |
| B. F1-C 구간의 보호 전 메시지 조작 | 같은 위치 | 보안 활성화 전 RRC 메시지, 시스템 정보·페이징 관련 F1AP 메시지 | 접속 실패, 잘못된 셀 정보 전달 |
| C. E1 구간의 키 도청·보안 정보 변조 | CU-CP–CU-UP 사이 전송망의 경로 위치 | E1에 암호 보호가 없음 | 사용자 평면 키 획득(무선 구간 관찰이 함께 있으면 해당 세션 데이터 해독), 보호 적용 여부 변경 |
| D. F1-U 구간의 흐름 제어 조작 | CU–DU 사이 사용자 평면 경로 위치 | F1-U에 암호 보호가 없음 | 처리량 저하, 재전송 증가. 사용자 평면 암호화가 꺼진 세션은 데이터 노출 |
| E. 침해된 DU | DU 장비·관리 접근·실행 기반의 침해 | 침해된 DU가 정상 F1 연결을 유지 | 무선 설정·스케줄링·데이터 전달의 조작과 차단. PDCP 보호 내용은 드러나지 않는다 → [03-10](../03-ran-security/03-10-MAC_CE_Abuse.md) |
| F. 침해된 CU-UP | CU-UP 장비·실행 기반의 침해 | 침해된 CU-UP가 사용자 평면 키를 가짐 | 해당 CU-UP가 처리하는 세션의 사용자 데이터 노출·변조 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant D as DU
    participant C as CU-CP
    participant P as CU-UP
    D->>C: DU가 만든 무선 설정 (F1-C)
    Note over D,C: F1-C 보호가 없으면 구간에서 변조 가능
    C->>P: 사용자 평면 키·알고리즘 (E1)
    Note over C,P: E1 보호가 없으면 키 노출 가능
    C->>D: PDCP로 보호한 RRC 메시지 (F1-C)
    D->>U: RRC 메시지 전달
    Note over U: 보호는 정상이지만<br/>내용은 CU가 받은 설정
```

텍스트 설명: DU는 단말에 필요한 무선 설정을 만들어 F1-C로 CU-CP에 보내고, CU-CP는 E1로 CU-UP에 사용자 평면 키와 알고리즘을 보낸다. CU-CP는 DU가 만든 설정을 RRC 메시지에 넣어 PDCP로 보호한 뒤 F1-C와 DU를 거쳐 단말에 보낸다. 그래서 F1-C 구간에서 설정이 바뀌면 단말은 정상 보호를 받은 메시지로 바뀐 설정을 받는다. E1 구간에 보호가 없으면 사용자 평면 키가 드러날 수 있다. 이 그림은 설명용 모델이며 실제 메시지 구성은 규격과 구현에 따른다.

- 시나리오 A~D는 **분리 구조를 쓰고 해당 구간에 암호 보호가 없으며 공격자가 전송망 위치를 확보한 경우**를, E·F는 **분리된 장비의 침해**를 전제로 한다.
- 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 사용자 평면 키 노출에 따른 세션 데이터 해독, 사용자 평면 암호화가 꺼진 세션의 데이터 노출 | 보호 없는 E1·F1-U 구간이거나 CU-UP 침해 |
| 무결성(Integrity) | 단말의 무선 설정·보호 적용 여부·데이터의 변경 | 보호 없는 구간이거나 장비 침해. 보안 활성화 뒤 RRC 메시지 내용은 F1 구간에서 바꿀 수 없다 |
| 가용성(Availability) | 연결 실패, 처리량 저하, 데이터 전달 차단 | 보호 없는 구간이거나 DU 침해 |
| 영향 범위 | 해당 CU·DU·CU-UP가 다루는 셀과 단말 | 분리 구조의 배치와 장비 하나가 맡는 범위에 따라 다르다 |

- 영향의 크기는 **분리 구조를 쓰는지, 어느 구간에 보호가 없는지, 어느 장비가 침해되었는지**에 달려 있다. NAS(Non-Access Stratum)로 보호된 내용은 이 위협만으로 바뀌지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| F1-C·F1-U·E1 구간 보호와 상호 인증(IPsec, 제어 인터페이스의 DTLS) | 표준이 정의한 요구와 사업자 보안 정책에 따른 적용 | 시나리오 A~D를 막는다. F1-C와 F1-U, E1을 각각 확인해야 하며, 물리적 보호 환경을 근거로 할 때는 연결 노드와 주변 링크까지 포함하는지 본다. 침해된 장비는 막지 못한다 |
| 사용자 평면 암호화·무결성의 적용 | 표준이 정의한 수단, 적용은 세션 정책 | F1-U 구간과 DU에서 사용자 데이터가 노출·변조되는 범위를 줄인다. CU-UP 침해는 막지 못한다 |
| 분리된 장비의 설치 환경과 실행 기반 보호 | 표준 요구(기지국 보안 환경(Secure Environment) 일부)와 사업자 운영 | DU 사이트의 물리 보호, CU·CU-UP 실행 기반의 격리와 무결성 확인으로 시나리오 E·F를 줄인다 → [08. NFV & Cloud](../08-nfv-cloud/README.md) |
| 장비·관리 접근 통제(Access Control)와 소프트웨어 검증 | 표준 요구(일부)와 사업자 운영 | 장비 침해 경로를 줄인다 → [04-09](04-09-RAN_Configuration_Tampering.md) |
| 허용 상대 목록과 전송망 분리 | 사업자 운영 | 알 수 없는 상대의 F1·E1 연결을 거부한다 |

### 6.2 탐지

- F1·E1 연결의 상대와 보호 상태를 기록하고, 보호되지 않은 연결이나 예상하지 못한 상대를 찾는다.
- DU별 연결 실패율, 재구성 실패, 처리량 저하가 특정 DU에 몰리는지 본다(침해·변조 의심).
- CU-UP의 베어러 문맥과 보호 적용 상태가 세션 정책과 맞는지 대조한다.

### 6.3 점검

- 분리 구조 사용 여부와 각 인터페이스(F1-C·F1-U·E1)의 실제 보호 방식, 상호 인증, 사용자 평면 보호 적용, 분리된 장비의 설치 환경과 실행 기반 보호를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격의 구현·지원 요구**와 **실제 보호 적용(규격 요구와 사업자 보안 정책에 따름)**을 인터페이스마다 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처와 기지국 분리 구조 |
| 3GPP | *3GPP TS 38.473* | F1AP |
| 3GPP | *3GPP TS 38.425*, *3GPP TS 38.474* | NR 사용자 평면 프로토콜, F1 데이터 전송(F1 Data Transport) |
| 3GPP | *3GPP TS 38.463* | E1AP |
| 3GPP | *3GPP TS 33.501* | F1·E1 보호 요구, 분리 구조의 보안 |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) | 기지국 구성요소 통제 |
| 논문 | P1 | 5G SA 공격 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 인터페이스별 보호
- [5G Security Architecture](../../fundamentals/5g-security-architecture.md) — 기지국 분리 구조
- [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md) — 기지국 인터페이스 메시지 변조
- [04-09 RAN Configuration Tampering](04-09-RAN_Configuration_Tampering.md) — 기지국 설정 변조
- [03-10 MAC CE Abuse](../03-ran-security/03-10-MAC_CE_Abuse.md) — DU가 처리하는 MAC 계층
- [Security Risks 04. gNB Interfaces](README.md)

## 출처

- 3GPP, *TS 38.401*, *TS 38.473*, *TS 38.425*, *TS 38.474*, *TS 38.463*, *TS 33.501*.
- NIST CSWP 36E, ENISA 5G 통제 매트릭스.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
