# 05-09. GTP-U Spoofing (사용자 평면 터널·PFCP 위조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

GTP-U Spoofing(사용자 평면 터널 위조)은 공격자가 GTP-U(GPRS Tunnelling Protocol User Plane) 패킷을 만들어 기지국–UPF(User Plane Function) 구간(N3)이나 UPF 사이 구간(N9)의 사용자 데이터 터널에 끼워 넣으려는 위협이다. 같은 계열로 SMF(Session Management Function)와 UPF 사이 구간(N4)에서 PFCP(Packet Forwarding Control Protocol) 메시지를 위조해 UPF의 패킷 처리 규칙(packet handling rules)을 바꾸려는 위협이 있다(05-10 PFCP Manipulation). 두 위협은 모두 **코어 안의 사용자 평면 구간에서, 상대가 정상 장비인지 확인하지 않는 프로토콜 처리**에 기대므로 원인과 대응이 겹쳐 한 문서에서 다룬다.

- 이 문서는 05-09 GTP-U Spoofing과 05-10 PFCP Manipulation을 함께 다룬다. GTP-U는 **사용자 데이터가 지나는 터널**이고, PFCP는 SMF가 UPF의 **처리 규칙을 정하는 제어 프로토콜**이라는 점이 다르다.
- UPF의 처리 용량을 소진시키는 위협은 [05-03 UPF DoS](05-01-AMF_DoS.md)에서 다룬다. 이 문서는 패킷·메시지의 **위조**에 집중한다.
- 기지국이 코어에 접속하는 제어 구간(N2)의 가장은 [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md)에서 다룬다.
- 구간별 보호 구조는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호(NDS:Network Domain Security)](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에 있고, 이 문서는 그 보호가 **어디서 약해지는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 위조가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 기지국–UPF 구간(N3) | 사용자 데이터(GTP-U) | 단말의 사용자 데이터가 상향·하향(Uplink/Downlink) 터널로 오가는 구간 |
| UPF 사이 구간(N9) | 사용자 데이터(GTP-U) | UPF를 여러 개 거치는 구성에서 UPF 사이를 잇는 터널 |
| SMF–UPF 구간(N4) | 제어 메시지(PFCP) | 세션 설정·변경·삭제와 UPF의 처리 규칙 |
| UPF의 처리 규칙 | 패킷 분류·전달·품질 보장·사용량 보고 규칙 | 패킷 탐지 규칙(PDR:Packet Detection Rule), 전달 동작 규칙(FAR:Forwarding Action Rule), 품질 보장 규칙(QER:QoS Enforcement Rule), 사용량 보고 규칙(URR:Usage Reporting Rule)으로 구성된다 |
| 터널·세션 식별자 | 터널 식별자(TEID:Tunnel Endpoint Identifier), 세션 식별자(SEID:Session Endpoint Identifier) | 수신 측이 패킷·메시지를 어느 문맥에 연결할지 정하는 값 |
| 전송망(Transport Network)과 UPF 장비 | 구간을 잇는 회선, UPF 장비와 관리 접근 | 공격자가 구간에 도달하는 위치 |

- 핵심 표면은 **UPF·기지국·SMF가 받아들이는 사용자 평면·N4 패킷에 도달할 수 있는 위치**다. 공격자가 그 위치에 있고, 수신 장비가 출처를 확인하지 않는 조건이 맞을 때 위조가 성립한다.
- 이 위협은 단말의 무선 구간이 아니라 **사업자 내부 전송망**을 전제로 한다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 프로토콜 보호의 하위 계층 의존 | GTP-U와 PFCP는 UDP(User Datagram Protocol) 위에서 동작하며 프로토콜 메시지 자체의 암호학적 인증·기밀성(Confidentiality) 기능을 제공하지 않고, 구간 보호는 하위 계층의 보호(IPsec:Internet Protocol Security 등 망 도메인 보안(NDS/IP:Network Domain Security for IP))나 다른 보호 수단에 의존하는 구조다 | 프로토콜 설계와 표준이 허용한 구조 | 구간 보호가 적용되지 않은 구간에 도달 |
| 구간 보호의 실제 사용 | N3는 사용자 데이터의 기밀성·무결성(Integrity)·재생 보호(Replay Protection)가 요구되고 IPsec 구현 지원을 요구하며, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책(Security Policy)에 따라 정해진다. N4·N9는 비-SBA 내부 인터페이스(non-SBA internal interfaces)로서 기밀성·무결성·재생 보호가 요구되고 IPsec 구현 지원을 요구하지만, 보호 방식은 IPsec 외에 물리적 보안 등 다른 수단 중에서 사업자가 선택할 수 있다. 즉 N4·N9에서 선택 사항인 것은 보호 방식이지 보호 요구가 아니다. 물리적 보안을 근거로 할 때는 그 환경이 해당 노드뿐 아니라 주변 노드와 링크까지 포함해야 한다 | 사업자 설정과 표준이 허용한 선택 | 해당 구간에 암호 보호가 없고 공격자가 전송망 위치를 확보 |
| 터널 식별자 의존 | 수신 측은 TEID로 터널 문맥을 찾는다. TEID가 맞으면 출발지 확인 없이 받아들이는 구현이면 위조 패킷이 문맥에 연결된다. TEID는 수신 측 엔드포인트가 할당해 송신 측에 전달한다. 일부 레거시 인터페이스에는 예측하기 어려운 할당을 요구하는 규정이 있으나 이를 N3·N9의 일반 요구로 확대할 수는 없다 | 구현 | 대상 문맥의 TEID를 알거나 추정, 수신 장비의 출발지 확인이 약함 |
| 전송망 출발지 검증 | 전송망이 내부 주소를 사칭한 패킷을 걸러내지 않는다(예: 출발지 주소 기준 입구 필터링(Ingress Filtering) 없음) | 운영 | 공격자가 전송망 안쪽 또는 출발지 위조가 가능한 위치 |
| 내부 패킷의 주소 확인 | UPF는 SMF가 설정한 패킷 탐지 규칙(PDR)의 매칭 조건에 따라 패킷을 처리한다. 단말 주소(UE IP 주소)가 조건으로 설정된 상향 규칙에서는 내부 패킷의 출발지를 세션에 할당된 주소와 대조할 수 있고 QFI(QoS Flow Identifier)·SDF(Service Data Flow) 필터 같은 조건도 함께 쓰인다. 모든 규칙에 단말 주소 조건이 들어가는 것은 아니므로 모든 상향 패킷에 같은 검사가 일어난다고 볼 수 없다 | 구현·정책 | 위조한 내부 패킷이 UPF의 세션 문맥에 도달하고 해당 규칙의 매칭 조건을 통과 |
| N4 상대 확인 | UPF가 PFCP 연결을 받아들일 상대(SMF)를 허용 목록(Allowlist)이나 구간 인증으로 제한하는 정도는 구성에 따른다. PFCP 연결(Association)과 세션 식별자를 아는 것은 세션 조작의 필요 조건이지 발신자의 진위를 보장하는 인증이 아니며, 세션 식별자(SEID)를 모른다는 사실도 보안 통제(Security Control)가 아니다. SMF 집합(SMF Set)의 장애 복구·제어권 이전 절차처럼 다른 SMF가 세션을 다루는 정상 예외 절차도 있다 | 구현·운영 | UPF의 N4 수신 주소에 도달, 상대가 허용된 제어 기능(SMF)으로 수락되는 조건 |
| 장비·관리 접근의 침해 | UPF·SMF 장비나 관리 접근이 침해되면 정상 상대의 지위로 규칙을 바꿀 수 있다. 위조가 아니라 정상 권한 악용이다 | 구현·운영 | 장비 또는 운영 관리 접근의 침해(가상화 기반이면 [08. NFV & Cloud](../08-nfv-cloud/README.md)) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 구간 보호를 쓰지 않는 구성은 표준이 허용한 선택일 수 있고, 위반이 되는 경우는 해당 규격의 요구를 원문으로 확인해야 한다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 상향 터널 삽입(Uplink Tunnel Injection) | 기지국–UPF 전송 구간 또는 UPF 주소에 도달할 수 있는 위치 | 해당 구간에 암호 보호·상대 확인이 없음. 수신 터널 문맥과 TEID가 유효하고, 해당 세션 규칙의 매칭 조건(설정된 경우 단말 주소·QFI·필터)과 UPF의 출발지 확인을 통과함. TEID 추정만으로는 충분하지 않다 | 위조 패킷이 해당 세션의 상향 데이터처럼 데이터 네트워크로 전달될 수 있다. 기존 트래픽을 엿보는 것과는 다르다 |
| B. 하향 터널 삽입(Downlink Tunnel Injection) | 기지국 쪽 N3 주소에 도달할 수 있는 위치 | 기지국이 UPF를 출발지로 한 하향 패킷으로 받아들이고 하향 터널 문맥이 유효함 | 해당 단말에 사용자 데이터를 전달하려는 시도. 단말에 도달하면 정상 사용자 평면 데이터로 처리된다 |
| C. PFCP 세션 조작 | N4 구간에 도달하고 UPF가 상대를 SMF로 받아들이는 위치 | 구간 보호·상대 확인 부재, 사전에 수립된 PFCP 연결과 대상 세션의 유효한 식별자가 있고 요청 발신 제어 기능의 연결 관계에 부합함. 연결 상태와 식별자 지식은 필요 조건이며 충분 조건이 아니다 | 세션 삭제, 처리 규칙 변경(전달 경로·품질·사용량 보고). 규칙 변경으로 트래픽이 다른 곳으로 향하거나 정책·과금 정보가 어긋날 수 있다 |
| D. 정상 권한 악용 | SMF·UPF 장비 또는 운영 관리 접근의 침해 | 침해된 장비의 정상 N4·N3 연결이 유지됨 | 위조 없이 정상 지위로 같은 효과. 상대 확인으로는 막지 못한다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as SMF
    participant U as UPF
    participant G as 정상 기지국
    participant X as 공격자
    S->>U: PFCP 세션 설정 (N4)
    G->>U: 정상 GTP-U 상향 터널 (N3)
    Note over X: 전송망 위치 확보
    alt 구간 보호·상대 확인 적용
        X->>U: 위조 GTP-U 또는 PFCP
        Note over U: 보호 연결 또는 허용 상대 검증 실패
    else 보호 없음 또는 확인 약함
        X->>U: 위조 GTP-U 또는 PFCP
        Note over U: 터널·세션 문맥 일치 여부 검토
        U-->>X: 조건이 맞으면 처리
    end
```

텍스트 설명: SMF는 N4로 UPF에 세션 규칙을 설정하고, 정상 기지국은 N3 터널로 사용자 데이터를 보낸다. 공격자가 전송망 위치를 확보해 위조 GTP-U나 PFCP를 UPF로 보낼 때, 구간 보호와 상대 확인이 적용되어 있으면 검증에서 걸러진다. 보호가 없거나 확인이 약하면, UPF가 터널·세션 문맥과 일치하는지 검토하고 조건이 맞을 때 처리한다. 이 그림은 설명용 모델이며 실제 거부 방식은 구성과 구현에 따라 다르다.

- 모든 시나리오는 공격자가 **사업자 전송망 또는 장비에 접근**하는 것을 전제로 한다. 단말에서 무선으로 시작하는 공격과 위치가 다르다.
- 이 문서는 패킷·메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 무결성(Integrity) | 위조 데이터가 정상 세션의 데이터처럼 처리될 수 있고, 처리 규칙 변경으로 전달 경로·품질이 바뀔 수 있다 | 터널·세션 문맥이 일치하고 수신 장비가 받아들인 경우에 한한다 |
| 기밀성(Confidentiality) | 규칙 변경으로 트래픽이 다른 목적지로 향하면 데이터가 노출될 수 있다 | PFCP 규칙을 바꿀 수 있고 목적지에 도달하는 경우. 터널에 패킷을 삽입하는 것만으로는 일반적으로 기존 트래픽을 읽는 것이 아니다 |
| 가용성(Availability) | 세션 삭제나 규칙 변경으로 특정 단말·세션의 서비스가 끊길 수 있다 → [05-03 UPF DoS](05-01-AMF_DoS.md) | N4 메시지가 수락된 경우 |
| 정책·과금 정확성 | 품질·사용량 보고 규칙이 바뀌면 정책 집행(Policy Enforcement)과 사용량 기록이 실제와 어긋날 수 있다 | QER·URR에 해당하는 규칙을 바꿀 수 있는 경우 |
| 출처 추적성 | 위조 패킷이 특정 단말의 세션에서 온 것처럼 기록될 수 있다 | 내부 주소·터널 문맥 확인이 약한 경우 |

- 영향 범위는 **어느 구간에 어떤 지위로 접근했는지**에 달려 있다. 한 세션의 터널을 건드리는 것은 코어 전체의 장악이 아니다. 다만 N4에서 규칙을 바꿀 수 있으면 영향받는 세션이 한 곳에 머물지 않을 수 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| N3·N4·N9 구간의 보호(IPsec 등 망 도메인 보안 또는 다른 보호 수단) | 표준이 요구하는 보호 결과와 지원 수단, 실제 보호 방식과 적용은 규격 요구와 사업자 보안 정책에 따름 | 종단 사이의 도청·변조·삽입을 줄인다. 종단 장비가 침해되면 효과가 없고, 구현 지원 여부와 실제 사용 여부를 구분해 확인한다 |
| 허용 상대 목록(기지국·UPF·SMF 주소)과 전송망 분리 | 사업자 운영 | 알 수 없는 출발지를 거부한다. 허용된 주소를 사칭할 수 있는 전송망이면 보조 수단이다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |
| 전송망의 출발지 주소 검증(입구 필터링) | 사업자 운영 | 내부 주소를 사칭한 패킷을 줄인다 |
| UPF의 터널 문맥 확인(출발지·TEID 일치), 예측하기 어려운 TEID 할당(구현이 제공하는 경우) | 구현 | 구현이 제공하는 범위에서 위조 성공 가능성을 낮춘다. 값을 모른다는 사실에 의존하는 방식은 단독 통제가 아니다 |
| 단말 주소·QFI 등 패킷 매칭 조건 설정 | 구현·정책 | 단말 주소 조건이 설정된 규칙에서 세션에 할당된 주소와 맞지 않는 패킷을 거른다. 규칙 구성에 따라 적용 범위가 다르다 |
| N4 상대 제한(허용 SMF), PFCP 연결 변경 감사 | 사업자 운영 | 시나리오 C를 줄인다 |
| UPF·SMF 장비와 관리 접근의 통제 | 사업자 운영 | 시나리오 D를 줄인다. 가상화 기반이면 [08. NFV & Cloud](../08-nfv-cloud/README.md)의 통제도 필요하다 |

### 6.2 탐지

- UPF의 알 수 없는 터널 식별자 수신, 터널 오류 통지(Error Indication)의 증가, 예상하지 못한 출발지 주소를 기록하고 본다.
- N4의 새 연결, 세션 삭제·변경의 급증, 허용 목록에 없는 상대의 시도를 감시한다.
- 단말별 사용량 기록과 UPF의 실제 처리량이 어긋나는지 비교한다.

### 6.3 점검

- 구간(N3·N4·N9)별로 실제 어떤 보호가 쓰이는지, 허용 상대 목록과 전송망 분리가 있는지, UPF가 터널 문맥과 내부 주소를 어디까지 확인하는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격의 구현·지원 요구**와 **실제 보호 적용(규격 요구와 사업자 보안 정책에 따름)**을 나눠 적는다. 지원을 요구하는 기능이 꺼져 있는 것 자체를 표준 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 29.281* | GTP-U 프로토콜 |
| 3GPP | *3GPP TS 29.244* | PFCP 프로토콜 |
| 3GPP | *3GPP TS 23.501*, *3GPP TS 23.502* | 코어 아키텍처와 세션 절차 |
| 3GPP | *3GPP TS 33.501*, *3GPP TS 33.210* | 망 도메인 보호 요구 |
| 미국 | CISA·NSA 5G 자료 | 5G 인프라 위협 벡터 |
| 유럽 | ENISA 위협 지형(Threat Landscape), ENISA 통제 매트릭스(5G Security Controls Matrix) | 코어 구간 위협과 통제 정리 |
| 논문 | P1, P4 | 5G SA 공격 표면(Attack Surface), 코어 제어 평면(Control Plane) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 구간별 IPsec·DTLS 요구
- [5G Security Architecture](../../fundamentals/5g-security-architecture.md) — 구간별 보호 지도
- [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md) — 기지국 쪽 제어 구간의 가장
- [05-01 AMF DoS](05-01-AMF_DoS.md) — 코어 망 기능(NF:Network Function) 서비스 거부(05-03 UPF DoS 포함)
- [Security Risks 05. Core](README.md)

## 출처

- 3GPP, *TS 29.281*, *TS 29.244*, *TS 23.501*, *TS 23.502*, *TS 33.501*, *TS 33.210*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
