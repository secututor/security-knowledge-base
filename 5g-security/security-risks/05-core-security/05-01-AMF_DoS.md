# 05-01. AMF DoS (코어 망 기능 서비스 거부)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

AMF DoS(코어 망 기능(NF:Network Function) 서비스 거부)는 5G 코어의 핵심 망 기능에 **처리 용량을 넘는 요청이나 트래픽을 보내 정상 가입자의 접속·세션·데이터 전달을 방해하는** 위협이다. 대상은 접속·이동성 관리 기능(AMF:Access and Mobility Management Function), 세션 관리 기능(SMF:Session Management Function), 사용자 평면 기능(UPF:User Plane Function)이다. 세 기능은 서로 이어져 있어서, 한 기능의 과부하가 다른 기능의 요청 실패와 재시도로 번질 수 있다.

- 부하는 여러 방향에서 들어온다. 단말 쪽 NAS(Non-Access Stratum) 절차, 기지국 쪽 NGAP(NG Application Protocol) 시그널링, 코어 안 다른 망 기능의 서비스 호출, SMF–UPF 사이 제어(PFCP:Packet Forwarding Control Protocol), 사용자 평면 트래픽이다. 이 문서는 **코어 망 기능 자체의 처리 용량과 과부하 대응**에 초점을 두고, 각 출발점의 세부는 해당 문서로 잇는다.
- 이 문서는 05-01 AMF DoS와 함께 05-02 SMF DoS(세션 관리 기능 서비스 거부), 05-03 UPF DoS(사용자 평면 자원 고갈)를 다룬다. 세 이슈는 **코어 망 기능의 처리 자원을 고갈시키는 위협**이라는 점이 같다.
- 단말 쪽 NAS 절차의 반복은 [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md), 기지국–AMF 시그널링 폭주는 [04-02 NGAP Flooding](../04-gnb-interfaces/04-02-NGAP_Flooding.md), 사용자 평면 패킷·제어 메시지의 위조는 [05-09 GTP-U Spoofing](05-09-GTP-U_Spoofing.md), 서비스 기반 인터페이스(SBI:Service-Based Interface)의 프로토콜 수준 폭주는 [06-07 HTTP/2 DoS](../06-sba-security/06-07-HTTP2_DoS.md), 한 슬라이스의 부하가 다른 슬라이스로 번지는 문제는 [07-04 Cross-Slice DoS](../07-network-slicing/07-04-Cross-Slice_DoS.md)에서 다룬다.
- 코어 구조는 [5G Security Architecture 2.2 서비스 기반 아키텍처(Service-Based Architecture)](../../fundamentals/5g-security-architecture.md#22-서비스-기반-아키텍처)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 고갈이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| AMF | 등록·서비스 요청(Service Request)·이동성·페이징 처리 | 단말과 기지국의 제어 신호가 처음 닿는 코어 기능 |
| SMF | 세션 수립·변경·해제 처리, UPF 제어 | 세션마다 상태를 만들고 UPF에 처리 규칙(packet handling rules)을 내려보낸다 |
| UPF | 사용자 데이터 전달, 세션별 처리 규칙, 하향 데이터(Downlink Data) 버퍼링 | 사용자 평면 트래픽과 세션 규칙을 함께 처리한다 |
| 코어 안 서비스 호출 | AMF·SMF가 다른 기능(UDM:Unified Data Management·PCF:Policy Control Function·NRF:Network Repository Function 등)을 부르고 불리는 처리 | 한 기능의 지연이 호출 체인 전체로 번질 수 있다 |
| 정상 가입자의 서비스 | 접속, 세션, 데이터 전달, 착신 | 피해의 대상 |

- 핵심 표면은 **요청마다 상태와 처리를 만들어야 하는 코어 절차**와 **망 기능 사이의 의존 관계**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 절차마다 생기는 상태와 처리 | 등록·세션 수립 같은 절차는 요청마다 상태를 만들고 여러 망 기능을 호출한다. 요청이 늘면 처리 부담이 함께 늘어난다 | 표준 구조 | 많은 요청을 만들 수 있는 출발점(다수 단말, 침해된 기지국, 침해된 망 기능) |
| 망 기능 사이 의존 | AMF·SMF는 인증·가입 정보·정책·탐색 기능의 응답이 있어야 절차를 마친다. 한 기능이 느려지면 앞 기능에 대기 상태가 쌓이고, 재시도가 부하를 키울 수 있다 | 구조적 특성 | 의존 기능의 지연·장애와 재시도 정책 |
| 신뢰된 호출자(NF Service Consumer)의 처리 의무 | 망 기능은 인증·인가(Authorization)를 통과한 호출자의 요청을 처리해야 한다. 침해된 망 기능은 정상 지위로 대량 요청을 보낼 수 있다 | 표준 구조 | 코어 안 망 기능의 침해([06. SBA](../06-sba-security/README.md)) |
| 세션 수와 세션 자원 | 단말은 여러 세션을 가질 수 있고, 세션마다 SMF 상태와 UPF 규칙이 생긴다 | 표준 구조와 사업자 설정 | 많은 세션 요청을 만들 수 있는 단말, 세션 수 제한의 미설정 |
| 사용자 평면 트래픽의 처리 | UPF는 들어오는 트래픽을 받아 처리하거나 버려야 한다. 세션 단위 속도 제한(세션 최대 합산 전송률(Session-AMBR))은 한 세션의 트래픽을 제한하지만, 많은 세션의 합이나 외부 데이터망(DN:Data Network) 쪽에서 들어오는 대량 트래픽의 처리 부담까지 없애지는 못한다 | 구조적 특성과 사업자 설정 | 대량 트래픽을 보낼 수 있는 위치(다수 단말, 외부 데이터망) |
| 하향 데이터의 호출 유발 | 유휴 상태(CM-IDLE state) 단말의 하향 데이터가 UPF에 도착하면, UPF는 세션에 설정된 하향 데이터 통지(DDN:Downlink Data Notification)·버퍼링 방식에 따라 SMF에 알릴 수 있고, SMF가 AMF에 단말 호출을 요청하면 AMF가 필요에 따라 페이징한다. 그래서 외부에서 단말 주소로 보낸 원하지 않는 트래픽도 조건에 따라 페이징과 시그널링 부하를 일으킬 수 있다. 공격자가 AMF에 직접 닿지 않고 사용자 평면으로 제어 평면(Control Plane) 부하를 늘리는 경로다. 패킷이 도착할 때마다 반드시 페이징이 일어나는 것은 아니다 | 표준 구조 | 단말 주소에 도달할 수 있는 외부 위치, 원하지 않는 유입 트래픽을 거르지 않는 구성 |
| 과부하 대응의 미설정 | 과부하 시 부하를 줄이는 수단(기지국에 대한 과부하 지시(NGAP), NAS 혼잡 제어(NAS-level Congestion Control), 서비스 기반 인터페이스의 부하·과부하 제어(Load Control·Overload Control))이 설정되지 않거나 기준이 느슨하다 | 사업자 설정 | 해당 수단이 꺼져 있거나 늦게 동작 |
| 처리 결함 | 비정상 요청을 처리하다 망 기능이 과도한 자원을 쓰거나 멈춘다 | 구현 결함 | 해당 결함과 요청을 보낼 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 요청마다 상태를 만드는 절차와 망 기능 사이 의존은 표준 구조이고, 줄이는 것은 과부하 대응 설정·용량 계획(Capacity Planning)·출발점 통제의 몫이다.
- 정전 뒤 동시 재접속, 대량 사물 단말(IoT device)의 같은 주기 동작, 설정 오류처럼 **공격자 없이 생기는 과부하**도 같은 자원을 고갈시킨다.

**4G와의 차이.** 4G 코어(EPC:Evolved Packet Core)에서도 이동성 관리(MME:Mobility Management Entity)와 게이트웨이의 과부하가 같은 방식으로 다뤄졌다. 호출 체인의 지연 전파는 4G의 Diameter 기반 제어 평면에도 있던 의존성 문제다. 5G 코어는 망 기능 사이 호출이 서비스 기반 인터페이스로 바뀌어, 망 기능별 부하·과부하 제어, 시간 초과·재시도 정책, 대체 인스턴스(Alternative NF instance) 선택을 서비스 기반 인터페이스 위에서 설계해야 한다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 다수 단말의 등록·세션 요청 | 감염되거나 공격자가 통제하는 다수 가입 단말 | 접속 제한·혼잡 제어·세션 수 제한으로 충분히 줄지 않음 | AMF·SMF 과부하, 정상 요청의 거부·지연 → [02-03](../02-auth-nas/02-03-Authentication_DoS.md) |
| B. 침해된 기지국의 시그널링 | 정상 N2 연결을 가진 기지국의 침해 | 침해된 기지국의 연결이 유지됨 | AMF 처리 부담 증가 → [04-02](../04-gnb-interfaces/04-02-NGAP_Flooding.md) |
| C. 침해된 망 기능의 대량 호출 | 코어 안 망 기능의 침해 | 침해된 기능이 인가를 통과한 호출 권한을 가짐, 호출자별 제한이 없음 | 대상 기능의 처리 지연, 호출 체인 전체의 지연 |
| D. 사용자 평면 트래픽 폭주 | 다수 단말, 또는 외부 데이터망 쪽 위치 | 트래픽 합이 UPF 처리 용량과 외부 쪽 여과를 넘음 | UPF 처리 지연, 정상 사용자 데이터 손실 |
| E. 원하지 않는 하향 트래픽으로 페이징 유발 | 단말 주소에 도달할 수 있는 외부 위치 | 해당 세션이 있고 단말이 유휴 상태이며, 외부 쪽에서 원하지 않는 유입 트래픽을 거르지 않고, UPF의 통지·버퍼링 설정이 그 패킷에 통지를 일으킴 | 페이징 시그널링 증가, 단말 전력 소모 |
| F. 의존 기능 장애의 연쇄 | 공격자 없음 또는 한 기능에 대한 공격 | 재시도·대기 처리가 부하를 키우는 구성 | 여러 기능의 동시 지연·실패 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 외부 데이터망
    participant P as UPF
    participant S as SMF
    participant A as AMF
    X->>P: 유휴 단말 주소로 원하지 않는 트래픽
    P->>S: 하향 데이터 도착 알림
    S->>A: 단말 호출 요청
    A->>A: 페이징 시작
    Note over X,A: 유입 트래픽을 거르지 않으면<br/>요청마다 코어 시그널링 발생
```

텍스트 설명: 외부 데이터망 쪽에서 유휴 상태 단말의 주소로 원하지 않는 트래픽을 보내면, UPF는 설정된 통지·버퍼링 방식에 따라 하향 데이터가 도착했다고 SMF에 알릴 수 있고, SMF는 AMF에 단말 호출을 요청하며, AMF는 필요하면 페이징을 시작한다. 외부에서 들어오는 원하지 않는 트래픽을 거르지 않으면 이런 트래픽마다 코어 시그널링이 생기고 단말의 전력도 소모된다. 이 그림은 설명용 모델이며 실제 알림·버퍼링·호출 동작은 세션 설정과 구현에 따른다.

- 시나리오 A는 **다수 단말의 통제**를, B·C는 **기지국·망 기능의 침해**를, D·E는 **다수 단말이나 외부 데이터망 쪽 위치**를 전제로 한다. F는 공격자 없이도 생긴다.
- 이 문서는 요청·트래픽 생성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 등록·세션 수립 실패, 데이터 전달 지연·손실, 착신 실패 | 부하가 처리 용량과 과부하 대응 효과를 넘는 경우 |
| 영향 범위 | 해당 망 기능 인스턴스가 맡는 가입자, 호출 체인으로 이어진 다른 기능 | 망 기능의 중복·부하 분산(Load Balancing) 구성과 슬라이스 분리에 따라 다르다 |
| 단말 | 반복 페이징에 따른 전력 소모 | 시나리오 E |
| 기밀성(Confidentiality)·무결성(Integrity) | 이 위협만으로 가입자 정보가 드러나거나 바뀌지는 않는다 | 처리 자원 고갈이므로 |

- 영향의 크기는 **부하의 출발점과 규모, 망 기능의 중복·분산 구성, 과부하 대응의 설정**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| AMF의 기지국 대상 과부하 지시(NGAP) | 표준이 정의한 수단, 적용 기준은 사업자 설정 | AMF와 기지국 사이 시그널링 부하를 줄인다. 침해된 기지국은 따르지 않을 수 있다 → [04-02](../04-gnb-interfaces/04-02-NGAP_Flooding.md) |
| NAS 혼잡 제어(이동성 관리 수준, 데이터망 이름(DNN:Data Network Name) 단위, 슬라이스(S-NSSAI:Single Network Slice Selection Assistance Information) 단위)와 재시도 대기 타이머(Back-off Timer) | 표준이 정의한 수단, 적용 기준은 사업자 설정 | 규격을 따르는 단말의 요청과 재시도를 줄인다. 데이터망 이름·슬라이스 단위 제어는 해당 데이터망·슬라이스의 세션 요청을 제한하는 것이며 AMF 전체의 과부하를 해결하는 기능은 아니다. 따르지 않는 장비는 막지 못한다 → [02-03](../02-auth-nas/02-03-Authentication_DoS.md) |
| 서비스 기반 인터페이스의 부하·과부하 제어 | 표준이 정의한 수단, 적용은 구현·사업자 설정 | 제공하는 쪽(NF Service Producer)이 부하·과부하 정보를 알리면 호출하는 쪽(NF Service Consumer)이 요청을 줄이거나 사용 가능한 대체 인스턴스로 돌린다. 부하 제어(분배)와 과부하 제어(제한·우회)는 목적이 다르고, 우회는 대체 인스턴스가 있을 때만 가능하다. 침해된 호출자는 따르지 않을 수 있다 |
| 망 기능의 중복과 집합 구성(같은 기능의 여러 인스턴스를 묶는 망 기능 집합(NF Set)), 문맥 이전·복구(Context transfer and restoration) 절차 | 표준이 정의한 구조, 구성은 사업자 설계 | 집합은 선택과 부하 분산을 돕고, 문맥 이전·복구와 결합하면 한 인스턴스의 장애·과부하에 대한 복원력을 높인다. 집합 자체가 자동 문맥 이전이나 무중단 장애 조치(Failover)를 보장하지는 않으며, 전체 용량을 넘는 부하는 남는다 |
| 호출자별 요청 제한과 이상 호출자 차단 | 구현·사업자 운영 | 시나리오 C의 영향을 한 호출자로 가둔다. 정상 순간 부하와 구별하는 기준이 필요하다 |
| 세션 속도 제한과 세션 수 제한 | 표준이 정의한 수단(UPF가 집행하는 세션 최대 합산 전송률), 기준은 사업자 설정 | 한 세션·단말의 영향을 제한한다. 많은 세션의 합과 외부 쪽 트래픽은 따로 다뤄야 한다 |
| 외부 데이터망 쪽 여과(원하지 않는 유입 차단, 속도 제한) | 사업자 운영 | 시나리오 D·E의 유입을 줄인다. 단말이 시작한 통신의 응답은 통과시켜야 한다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |
| 재시도·대기 시간 설계와 용량 계획 | 구현·사업자 설계 | 의존 기능 장애가 연쇄로 번지는 것을 줄인다(시나리오 F) |

### 6.2 탐지

- 망 기능별 요청량, 처리 지연, 실패율, 과부하 지시 빈도를 감시하고 급변을 경보한다.
- 특정 호출자·기지국·가입 단말·외부 주소에서 요청이나 트래픽이 몰리는지 본다.
- 하향 데이터 도착 알림과 페이징이 특정 단말·주소 범위에 몰리면 시나리오 E를 의심한다.

### 6.3 점검

- 과부하 대응(기지국 대상 지시, NAS 혼잡 제어, 서비스 기반 인터페이스 부하·과부하 제어) 설정, 망 기능 중복 구성, 호출자별 제한, 세션 제한, 외부 데이터망 쪽 여과, 재시도 설계를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(요청마다 생기는 상태, 망 기능 의존)**와 **사업자 설정·설계(과부하 대응, 중복, 여과)**를 나눠 적고, 공격자 없는 과부하에 대한 대비를 함께 본다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 23.501* | 망 기능 구조, 혼잡·과부하 제어, 세션 속도 제한, 망 기능 집합 |
| 3GPP | *3GPP TS 23.502* | 등록·세션·페이징 절차 |
| 3GPP | *3GPP TS 29.500* | 서비스 기반 인터페이스의 부하·과부하 제어 |
| 3GPP | *3GPP TS 24.501* | NAS 혼잡 제어와 재시도 대기 |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 코어 서비스 거부 위협 |
| 논문 | P1, P4 | 5G SA 공격 조사, 5G 코어 제어 평면 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Security Architecture](../../fundamentals/5g-security-architecture.md) — 코어 구조
- [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md) — 단말 쪽 NAS 폭주
- [04-02 NGAP Flooding](../04-gnb-interfaces/04-02-NGAP_Flooding.md) — 기지국–AMF 시그널링 폭주
- [05-09 GTP-U Spoofing](05-09-GTP-U_Spoofing.md) — 사용자 평면 위조
- [06-07 HTTP/2 DoS](../06-sba-security/06-07-HTTP2_DoS.md), [07-04 Cross-Slice DoS](../07-network-slicing/07-04-Cross-Slice_DoS.md) — 서비스 기반 인터페이스·슬라이스 사이 자원 고갈
- [Security Risks 05. Core](README.md)

## 출처

- 3GPP, *TS 23.501*, *TS 23.502*, *TS 29.500*, *TS 24.501*.
- NIST CSWP 36E, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
