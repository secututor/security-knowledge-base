# Network Components & Devices

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NSA=미국 국가안보국, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments)

## 1. 개요 (What)

네트워크 구성요소는 **트래픽을 전달하고, 나누고, 검사하고, 중계하는 장비와 그 장비가 쓰는 전송 매체(Transmission Media)**다. 스위치·라우터는 길을 만들고, 방화벽(Firewall)·IDS(Intrusion Detection System)·IPS(Intrusion Prevention System)는 길목을 지키며, 프록시·부하 분산기(Load Balancer)는 통신을 대신 받아 넘긴다.
이 장비들은 보호 수단이면서 동시에 공격 대상이다. 망의 모든 트래픽이 지나가고 설정 하나로 흐름 전체가 바뀌므로, 장비 자체가 침해되면 그 장비가 지키던 범위 전체가 노출된다.

도로망에 비유하면, 스위치는 동네 골목의 교차로, 라우터는 도시 사이의 분기점, 방화벽은 검문소, IDS는 감시 카메라, IPS는 카메라와 차단기를 함께 둔 검문소, 프록시는 대신 심부름하는 대리인이다. 검문소가 어디에 있고 누가 열쇠를 갖는가가 도로망 전체의 안전을 정한다.

| 질문 | 이 문서에서 |
|------|-----------|
| 장비마다 무엇을 보고 무엇을 하는가? | [2.1 장비의 역할과 보는 정보](#21-장비의-역할과-보는-정보) |
| 장비는 어디에 두는가? | [2.2 배치](#22-배치) |
| 방화벽에는 어떤 기술이 있는가? | [3.1 방화벽 기술](#31-방화벽-기술) |
| 프록시와 부하 분산기는 보안에서 무엇을 하는가? | [3.2 프록시와 부하 분산기](#32-프록시와-부하-분산기) |
| IDS와 IPS는 어떻게 배치하는가? | [3.3 IDS와 IPS의 배치](#33-ids와-ips의-배치) |
| 스위치는 프레임을 어떻게 넘기는가? | [3.4 스위치의 프레임 전달 방식](#34-스위치의-프레임-전달-방식) |
| 케이블과 광섬유는 어떻게 보호하는가? | [3.5 전송 매체](#35-전송-매체) |
| 장비는 어떻게 운영·유지하는가? | [3.6 장비 운영](#36-장비-운영) |
| 장비 자체는 어떻게 지키는가? | [3.7 장비 강화(Device Hardening)와 관리 평면 보호](#37-장비-강화와-관리-평면-보호) |

- 방화벽을 어느 영역 경계에 두고 정책을 어떤 원칙으로 쓰는지는 [Network Segmentation](../security-architecture/network-segmentation.md)과 그 [5.1 방화벽 종류와 정책](../security-architecture/network-segmentation.md#51-방화벽-종류와-정책)에 있다. 이 문서는 장비의 동작 방식, 배치, 운영을 다룬다. 탐지 규칙(Detection Rule)과 경보 분석은 [Threat Detection](../security-operations/threat-detection.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 장비의 역할과 보는 정보

장비는 **자기가 보는 정보까지만 판단할 수 있다.** 주소만 보는 장비는 내용 속 공격을 모르고, 내용을 보는 장비는 그만큼 느리고 복잡하다.

| 장비 | 주로 하는 일 | 판단에 쓰는 정보 | 보안에서의 역할과 한계 |
|------|-------------|------------------|----------------------|
| 스위치 | 같은 네트워크 안에서 프레임 전달 | 링크 주소(MAC:Media Access Control 주소), VLAN(Virtual Local Area Network) | 포트 접근 통제, VLAN 분리, 2계층 보호 기능. 기본적으로 위 계층 내용은 보지 않는다 |
| 라우터 | 네트워크 사이에서 패킷 전달 | IP 주소, 경로 정보 | 일반적인 접근 목록(ACL:Access Control List)은 헤더 기반 무상태 필터링(Stateless Filtering), 경로 통제. 일부 라우터는 상태 기반 방화벽(Stateful Inspection)·애플리케이션 검사(Application Inspection) 기능을 별도로 제공하므로 장비 유형만으로 검사 기능을 단정하지 않는다 |
| 방화벽 | 정책에 따라 흐름 허용·차단 | 주소·포트·연결 상태, 기술에 따라 애플리케이션 정보 | 영역 경계의 통제 지점. 허용된 흐름 안의 공격은 별도 검사가 필요 |
| 프록시 | 클라이언트 대신 요청을 받아 중계 | 애플리케이션 요청 내용 | 내용 검사, 출발지 숨김, 접근 정책. 프록시 자체가 고가치 표적(High-value Target) |
| 부하 분산기 | 여러 서버로 요청 분배 | 주소·포트 또는 애플리케이션 요청 | 서버 숨김(구성에 따라), TLS(Transport Layer Security) 종단, 가용성(Availability). 뒤 구간 보호는 별도 |
| IDS | 트래픽을 관찰해 공격 징후 경보 | 패킷·흐름·내용 | 탐지만 한다. 차단은 다른 장비나 사람이 |
| IPS | 트래픽 경로에서 공격을 탐지하고 차단 | 패킷·흐름·내용 | 즉시 차단이 가능하지만 오탐(False Positive)이 곧 정상 서비스 차단이 된다 |

- 실제 제품은 여러 역할을 합친다. 방화벽이 IPS·VPN(Virtual Private Network)·프록시 기능을 함께 갖거나, 스위치가 라우팅과 접근 목록을 함께 처리한다. 제품 이름보다 **켜 둔 기능이 무엇인가**로 판단한다.

### 2.2 배치

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["인터넷"] --> R["경계 라우터"]
    R --> F["외곽 방화벽<br>IPS"]
    F --> D["DMZ<br>리버스 프록시·부하 분산기"]
    D --> F2["내부 방화벽"]
    F2 --> S["서버 영역"]
    U["사용자 영역<br>스위치"] --> P["포워드 프록시"]
    P --> F
    F2 --- T(["복사 트래픽"]) --> IDS["IDS 센서"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class T aux
```

텍스트 설명: 인터넷에서 들어온 트래픽은 경계 라우터(Border Router)를 거쳐 외곽 방화벽(Perimeter Firewall)·IPS를 지나고, 공개 서비스는 DMZ(Demilitarized Zone)의 리버스 프록시·부하 분산기가 받는다. DMZ에서 서버 영역으로 가는 흐름은 내부 방화벽이 다시 통제한다. 사용자의 외부 웹 접속은 포워드 프록시를 거치고, IDS 센서는 내부 방화벽 구간의 트래픽 복사본을 받아 관찰한다. 이 그림은 설명을 위한 단순화된 예이며, 실제 배치는 조직과 클라우드 사용 방식에 따라 다르다.

| 배치 원칙 | 내용 |
|-----------|------|
| 흐름이 반드시 지나는 곳 | 통제 장비를 우회하는 경로(예비 회선(Backup Circuit), 직접 연결된 관리 포트, 무선)가 있으면 통제는 의미가 없다 |
| 검사 지점과 암호화 종단 일치 | 암호화된 흐름은 끝나는 곳에서만 내용을 볼 수 있다([Secure Network Protocols 2.2 다층 프로토콜과 캡슐화의 영향](secure-network-protocols.md#22-다층-프로토콜과-캡슐화의-영향)) |
| 직렬과 수동 배치의 선택 | 경로 위(직렬, Inline)는 차단할 수 있지만 장애·지연이 서비스에 바로 영향을 준다. 트래픽 복사본을 받는 수동 배치(Passive)는 서비스 영향이 없지만 직접 차단하지 못한다 |
| 장애 시 동작 | 장비가 멈추면 트래픽을 통과시킬지(fail-open) 막을지(fail-closed)를 서비스 중요도와 위험에 따라 미리 정한다 |
| 내부 흐름 | 외곽만 지키면 내부 이동(Lateral Movement)이 보이지 않는다. 내부 경계와 East-West 흐름에도 통제·관찰 지점을 둔다 |

## 3. 상세 (Details)

### 3.1 방화벽 기술

방화벽은 하나의 기술이 아니라 **흐름을 판단하는 여러 기술의 묶음**이다. *NIST SP 800-41 Rev. 1*이 설명하는 기술을 기준으로 정리하면 다음과 같다.

| 기술 | 동작 | 장점 | 한계 |
|------|------|------|------|
| 패킷 필터링 (Packet Filtering) | 패킷마다 주소·포트·프로토콜만 보고 판단. 연결 상태를 기억하지 않음 | 빠르고 단순, 라우터 접근 목록으로도 구현 | 응답 트래픽(Return Traffic)도 별도 규칙으로 허용해야 해 규칙이 복잡해지거나 허용 범위가 넓어지기 쉬움, 내용 속 공격 모름. 순수 무상태 방식만 쓰는 장비는 드물다 |
| 상태 추적 (Stateful Inspection) | 연결 상태 표(State Table)를 유지해, 허용된 연결의 응답만 통과 | 응답 허용을 좁게 할 수 있음, 현재 방화벽의 기본 | 상태 표나 처리 자원이 고갈되면 새 연결이 실패하거나 지연될 수 있음(동작은 제품마다 다름), 내용은 제한적으로만 봄 |
| 애플리케이션 방화벽 (Application Firewall) | 상태 추적에 더해 프로토콜이 규격대로 동작하는지 내용까지 분석 | 허용 포트 안의 비정상 프로토콜 사용 탐지 | 처리 부담, 암호화된 흐름은 종단해야 볼 수 있음, 규격과 다르게 구현된 정상 제품이 엄격한 검사에 걸리는 상호 운용 문제 |
| 애플리케이션 프록시 게이트웨이 (Application-Proxy Gateway) | 클라이언트와 서버 사이에서 연결을 두 개로 끊고 대신 중계 | 직접 연결이 없어 내부 호스트 주소를 직접 노출하지 않고 내용을 깊이 검사 | 지원하는 프로토콜만 처리, 성능 부담 |
| 웹 애플리케이션 방화벽 (WAF:Web Application Firewall) | HTTP(Hypertext Transfer Protocol) 요청·응답을 검사해 웹 공격을 차단 | 웹 공격에 특화 | 애플리케이션 결함 자체를 고치지는 않음 → [Web & Application Security](../web-app-security/README.md) |
| 가상 인프라용 방화벽(Firewalls for Virtual Infrastructures) | 가상화 플랫폼 안에서 가상 머신(VM:Virtual Machine) 사이 흐름을 통제 | 물리 장비를 지나지 않는 내부 흐름 통제 | 플랫폼마다 구현이 다름 |
| 호스트 기반·개인용 방화벽, 개인용 방화벽 장비(Personal Firewall Appliance) | 개별 서버·단말에서 그 장비의 흐름을 통제, 또는 가정·소규모 망 앞의 작은 장비 | 같은 영역 안 장비끼리도 통제 | 장비마다 관리 필요, 장비가 침해되면 끌 수 있음 → [Network Access Control & Endpoint Security](network-access-control.md) |

- 같은 지침은 VPN, NAC(Network Access Control), 여러 보안 기능을 한 장비에 합친 UTM(Unified Threat Management)도 함께 다룬다. 이들은 좁은 의미의 방화벽 검사 기술이 아니라 방화벽과 결합되는 관련 기술이다.
- **차세대 방화벽(NGFW:Next-Generation Firewall)** 은 위 지침의 분류 이름이 아니라, 기존 방화벽 기능에 애플리케이션 식별, 사용자 식별, 침입 방지, 위협 탐지 같은 기능을 통합해 애플리케이션·사용자 단위로 정책을 적용하는 **제품 범주**다. 이 기능을 모두 갖춰야 한다는 정의는 없고, 제조사·제품·라이선스마다 포함하는 기능이 다르므로 이름보다 실제로 켠 기능을 확인한다.
- 정책 수립 원칙(기본 거부(Default Deny), 최소 허용, 규칙 검토)은 [Network Segmentation 5.1 방화벽 종류와 정책](../security-architecture/network-segmentation.md#51-방화벽-종류와-정책)을 따른다.

### 3.2 프록시와 부하 분산기

| 구분 | 위치 | 보안에서 하는 일 | 주의 |
|------|------|-----------------|------|
| 포워드 프록시 | 내부 사용자와 외부 서비스 사이 | 외부 접속 정책(목적지 제한), 내용 검사, 접속 기록, 내부 주소 숨김 | 프록시를 거치지 않는 직접 외부 연결을 막아야 의미가 있다 |
| 리버스 프록시 | 외부 사용자와 내부 서버 사이 | 서버 숨김, TLS 종단(TLS Termination), 요청 검사, 인증 위임 | 프록시와 서버 사이 구간 보호, 프록시 설정 오류로 내부 서버 노출 |
| 부하 분산기 | 여러 서버 앞 | 요청 분배, 장애 서버 제외, 서비스 거부(DoS:Denial of Service) 부담 분산, TLS 종단 | 방식에 따라 서버가 보는 출발지가 부하 분산기 주소로 바뀐다(애플리케이션 계층 프록시형) |

- 애플리케이션 계층 리버스 프록시·부하 분산기 뒤의 서버는 TCP 연결 상대로 **중계 장비 주소를 보는 것이 일반적**이다. 전송 계층 부하 분산의 출발지 주소 보존(Source IP Preservation) 설정이나 서버가 클라이언트에 직접 응답하는 방식(DSR:Direct Server Return)에서는 구성에 따라 원래 주소가 그대로 보일 수 있다. 중계 장비가 원래 주소를 헤더(예: `Forwarded`, `X-Forwarded-For`)나 연결 앞 정보로 전달할 때, 사용자가 이 헤더를 직접 써 넣어 위조할 수 있다. 서버는 **신뢰하는 중계 장비가 붙인 값만** 쓰고, 로그와 접근 통제에 어느 값을 쓰는지 정해 둔다([5.3 실제 출발지 주소 전달](#53-실제-출발지-주소-전달)).
- 포워드 프록시에서 외부 TLS를 풀어 검사(Break and Inspect)하면 **검사 대상 트래픽의 평문**이 프록시를 지나고, 검사용 인증서·개인키도 프록시에 모인다. 그래서 프록시는 보호 가치가 높은 표적이 된다. 복호화 범위를 필요한 트래픽으로 제한하고, 검사 예외(금융·의료 등 민감 서비스), 인증서 관리, 관리 접근 통제, 로그 보호를 함께 설계한다. NSA도 TLS 검사가 가시성과 함께 새 위험을 만든다고 보고, 전체 복호화보다 선택적 검사를 권고한다.

### 3.3 IDS와 IPS의 배치

*NIST SP 800-94*는 IDPS(Intrusion Detection and Prevention System)를 보는 위치에 따라 네트워크 기반(Network-based), 무선, 네트워크 행위 분석(NBA:Network Behavior Analysis), 호스트 기반으로 나눈다.

| 유형 | 보는 것 | 강점 | 한계 |
|------|---------|------|------|
| 네트워크 기반 | 망 구간의 패킷과 애플리케이션 프로토콜 | 여러 호스트를 한 지점에서 관찰 | 암호화된 내용, 센서를 지나지 않는 흐름 |
| 무선 | 무선 구간의 프로토콜 동작 | 불법 AP(Access Point)·무선 공격 탐지 | 유선 트래픽은 보지 않음 → [Wireless & Mobile Network Security](wireless-security.md) |
| 네트워크 행위 분석 | 흐름 기록(Flow Log)의 통계 | 스캔·비정상 통신량·새 연결 관계 탐지 | 내용 기반 공격은 잘 모름 |
| 호스트 기반 | 한 호스트의 로그·프로세스·파일·트래픽 | 암호화가 풀린 뒤의 행위를 봄 | 호스트마다 설치·관리 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph IL["직렬 배치 — 차단 가능"]
        A1["출발지"] --> S1["IPS 센서"] --> B1["목적지"]
    end
    subgraph PS["수동 배치 — 관찰만"]
        A2["출발지"] --> SW["스위치"] --> B2["목적지"]
        SW --- C(["미러 포트·탭으로<br>복사"]) --> S2["IDS 센서"]
    end
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class C aux
```

텍스트 설명: 직렬 배치는 센서가 트래픽 경로 위에 있어 공격 패킷을 그 자리에서 막을 수 있지만, 센서의 장애·지연·오탐이 곧 서비스에 영향을 준다. 수동 배치는 네트워크 TAP 또는 스위치의 SPAN(Switched Port Analyzer, 포트 미러링)으로 받은 트래픽 복사본을 서비스 경로 밖(Out-of-band)에서 분석하므로 서비스 경로에 끼지 않지만, 전달 경로에서 직접 막지는 못한다. 차단(예방)까지 하려면 일반적으로 직렬 배치가 필요하다. 대신 양쪽에 TCP 리셋을 보내 연결을 끊으려 하거나 방화벽·라우터에 차단을 요청하는 제한적 대응은 할 수 있으며, 리셋이 제때 도착하지 않는 등 직렬 차단보다 효과와 신뢰성이 낮다.

- 미러 포트는 설정 오류나 스위치 부하로 복사본이 빠질 수 있고, 여러 감시 장비가 나눠 쓰기 어렵다. 탭은 물리 회선에서 복사본을 받아 스위치 부하 문제를 피하지만, 설치에 회선 중단이 필요할 수 있고 탭과 감시 장비의 용량에 따라 손실이 생길 수 있어 무손실을 보장하지는 않는다. 어느 쪽이든 센서가 받는 트래픽 양이 처리 용량을 넘지 않게 한다.
- IPS의 차단 규칙은 오탐이 곧 장애다. 그래서 운영에서는 새 규칙을 탐지 모드(Detection Mode)나 시험 환경에서 먼저 돌려 오탐과 서비스 영향을 확인한 뒤 차단으로 바꾸는 것이 모범 관행이다. 표준이 모든 규칙에 요구하는 필수 절차는 아니다. 규칙 운영과 조정은 [Network Monitoring & Operations](network-monitoring-operations.md)에서 다룬다.

### 3.4 스위치의 프레임 전달 방식

스위치가 프레임을 받아 다음 포트로 넘기는 방식에는 대표적으로 두 가지가 있다.

| 방식 | 동작 | 장점 | 한계 |
|------|------|------|------|
| Store-and-forward | 프레임 전체를 받아 오류 검사(FCS:Frame Check Sequence) 후 전달 | 손상된 프레임을 걸러 냄 | 프레임 크기만큼 지연 |
| Cut-through | 목적지 주소 등 필요한 헤더를 읽자마자 프레임 전체를 받기 전에 전달 시작 | 지연이 짧음 | 오류 검사(FCS) 결과가 나올 때는 이미 일부가 전달된 뒤라 손상된 프레임이 다음 장비까지 갈 수 있음 |

- 프레임 앞 64바이트를 받은 뒤 전달해 충돌로 잘린 프레임을 걸러 내려는 Fragment-free 같은 변형(모든 장비가 지원하지는 않음)이나 상황에 따라 방식을 바꾸는 장비도 있다. 지연에 민감한 데이터센터·금융 망에서는 Cut-through가, 일반 망에서는 Store-and-forward가 흔하다.
- 보안 관점에서 이 선택이 직접 공격을 막지는 않는다. 다만 Cut-through 구간에서는 손상·비정상 프레임이 다음 장비까지 전파될 수 있어, 오류 통계 감시와 다음 장비의 검사가 중요해진다.

### 3.5 전송 매체

전송 매체는 신호가 실제로 지나는 물리적 길이다. 매체마다 엿듣기 쉬운 정도와 신호가 약해지는 방식이 다르다.

| 매체 | 특징 | 엿듣기·방해 위험 | 신호 품질 문제 |
|------|------|-----------------|---------------|
| 구리선 (꼬임쌍선(Twisted Pair)·동축) | 설치가 쉽고 흔함 | 회선에 장비를 물리는 방식이 가능하고, 조건에 따라 전자기 방출(Electromagnetic Emanation)이나 유도 신호로 정보를 수집할 위험이 있음. 실제 위험은 차폐·배선·접지·신호 특성·장비 감도에 따라 다름 | 거리에 따른 감쇠, 선 사이 간섭(누화), 외부 전자기 간섭(Electromagnetic Interference) |
| 광섬유 | 빛으로 신호 전달, 장거리·대역폭 | 전자기 방출을 통한 도청 위험이 낮고 구리선보다 물리적 도청이 어렵지만, 선을 구부리거나 광 커플러 같은 분기 장비를 끼워 빛을 빼내는 방식으로 가능 | 감쇠, 접속부 손실, 과도한 굽힘 |
| 무선 | 전파로 신호 전달 | 범위 안이면 누구나 수신, 전파 방해 가능 | 거리·장애물·간섭에 따른 품질 저하 → [Wireless & Mobile Network Security](wireless-security.md) |

- 매체 자체를 지키는 방법은 노출 구간을 줄이는 것이다. 배관(Conduit)·잠긴 배선 경로·배선함으로 접근을 막고, 사용하지 않는 포트는 끄고, 회선의 물리적 경로와 끝점을 문서로 관리한다. 배선실·서버실 같은 시설의 출입 통제는 [Physical Security](../physical-security/README.md)에서 다룬다.
- 신호 품질 저하는 장애처럼 보이지만 공격의 흔적일 수도 있다. 도청 장치를 설치하면 광 링크 감쇠가 늘 수 있으므로 광 신호 세기의 기준값을 기록해 두고 갑작스러운 변화를 확인한다. 다만 커넥터 오염, 접속 불량, 선 손상, 온도 변화로도 손실이 생기므로 신호 변화만으로 도청을 확정하지 않는다.
- 매체 보호가 어려운 구간(건물 밖, 공용 경로)을 지나는 통신은 암호화로 보완한다([Secure Network Protocols 2.1 보호를 두는 계층](secure-network-protocols.md#21-보호를-두는-계층)).

### 3.6 장비 운영

장비가 오래 안전하게 동작하려면 **전원, 부품, 소프트웨어 지원**이 이어져야 한다.

| 항목 | 내용 | 흔한 결함 |
|------|------|-----------|
| 전원 이중화 | 이중 전원 공급 장치(Redundant Power Supply)를 서로 다른 전원 회로·무정전 전원 장치(UPS:Uninterruptible Power Supply)에 연결 | 두 전원 공급 장치를 같은 회로에 연결 |
| 장비·회선 이중화 | 핵심 장비와 회선의 예비 구성, 서로 다른 경로의 회선 | 예비 회선이 같은 관로·같은 통신사 설비를 지남 |
| 보증과 지원 계약(Support Contract) | 보증은 일반적으로 제조상 결함·하드웨어 고장의 수리·교체 조건이 중심이고, 별도 지원 계약은 계약 범위에 따라 기술 지원·소프트웨어 업데이트·보안 패치·교체 부품과 대응 시간을 포함할 수 있다. 구체적 범위는 제조사와 계약마다 다르다 | 보증만 있고 소프트웨어 업데이트 권리가 없음 |
| 지원 종료 | 수명주기 용어(EOL:End of Life, EOS, 마지막 지원일 등)는 제조사마다 정의가 다르다. 예를 들어 EOS를 판매 종료(End of Sale)로 쓰는 제조사도 있고 지원 종료(End of Support)로 쓰는 곳도 있다. 판매 종료와 기술 지원·보안 패치 종료는 서로 다른 시점일 수 있으므로, 제조사 정책에서 해당 제품의 최종 지원일을 확인한다 | 지원 종료 장비가 경계에 남아 있음 |
| 예비 부품·설정 백업 | 고장 시 빠르게 교체하기 위한 예비 장비와 최신 설정 사본 | 설정 백업이 오래되었거나 복원 시험을 하지 않음 |
| 장비 공급망(Supply Chain) | 정식 경로로 구매한 정품 장비, 펌웨어의 출처 확인 | 출처를 모르는 중고·위조 장비(Counterfeit Equipment) |

- 지원 종료 일정은 자산 목록(Asset Inventory)에 함께 기록하고 교체 계획을 세운다. 자산 수명주기는 [Asset & Data Security Fundamentals](../asset-data-security/asset-data-fundamentals.md), 패치 운영은 [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md)에 있다.
- 장비·회선 이중화를 업무 복구 목표와 연결하는 방법은 [Recovery Strategies](../business-continuity/recovery-strategies.md)에 있다.

### 3.7 장비 강화와 관리 평면 보호

네트워크 장비는 기본 설정으로 쓰면 안 된다. 출고 상태(Factory Default)는 **설치하기 쉽게** 맞춰져 있지, 안전하게 맞춰져 있지 않다.

| 영역 | 강화 내용 |
|------|-----------|
| 계정과 인증 | 기본 계정·비밀번호 변경 또는 제거, 중앙 인증(AAA:Authentication, Authorization, Accounting) 연동, 명령 단위 권한(Command Authorization), 비상용 로컬 계정의 별도 보관 |
| 관리 접근 | 암호화된 관리 프로토콜만 사용, 관리 접근을 지정한 출발지·관리망으로 제한, 사용자망에서 관리 화면 차단 → [Secure Network Protocols 3.7 관리 프로토콜과 평문 프로토콜의 대체](secure-network-protocols.md#37-관리-프로토콜과-평문-프로토콜의-대체) |
| 불필요 기능 | 쓰지 않는 서비스·포트·프로토콜 끄기, 사용하지 않는 스위치 포트 비활성화 |
| 제어 평면(Control Plane) | 라우팅 이웃 인증, 장비로 올라오는 트래픽 양 제한 → [Network Security Fundamentals 3.6 데이터·제어·관리 평면](network-security-fundamentals.md#36-데이터제어관리-평면) |
| 소프트웨어 | 지원되는 버전 유지, 펌웨어·운영체제 이미지의 무결성(Integrity) 확인(제조사가 제공한 해시와 비교 등), 부트로더·부팅 구성의 안전한 관리, 장비가 지원하면 보안 부팅(Secure Boot) 같은 하드웨어 기반 부팅 무결성 기능 적용 |
| 기록 | 관리 접속·설정 변경 로그를 외부 수집 서버로 전송, 시각 동기화 |
| 설정 관리 | 설정 백업과 변경 이력, 설정 무결성 확인. 조직이 기준 설정(Baseline Configuration)을 정해 두었다면 실제 설정과의 차이 점검 |

- 관리 평면(Management Plane)은 가능하면 사용자 트래픽과 다른 경로(대역 외 관리망, OOB(Out-of-Band))로 분리한다. 분리 설계는 [Network Segmentation 3.5 관리망 분리](../security-architecture/network-segmentation.md#35-관리망-분리)에 있다.
- 장비 관리 계정은 망 전체를 바꿀 수 있는 특권 계정(Privileged Account)이다. 승인·기록·회수는 [PAM](../access-control/pam.md)에서 다룬다.

### 3.8 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web | 리버스 프록시·부하 분산기·WAF 배치, 실제 출발지 주소 처리, TLS 종단 위치 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 사업자가 제공하는 가상 방화벽·부하 분산기·WAF, 보안 그룹(Security Group)과 네트워크 접근 목록, 트래픽 미러링(Traffic Mirroring) 기능. 물리 장비 운영은 사업자, 가상 장비 구성은 서비스 유형에 따라 고객이 맡는다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 기지국과 코어 사이 보안 게이트웨이(Security Gateway), 코어 앞 방화벽, 사업자 간 연결 지점의 보호 장비, 통신 장비의 강화와 지원 종료 관리 → [5G Security](../../5g-security/README.md) |
| AI | 모델 서빙 앞의 API(Application Programming Interface) 게이트웨이·부하 분산기, 외부 모델 API로 나가는 흐름의 포워드 프록시 통제 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

장비는 망을 지키는 도구이면서 **가장 넓은 범위를 한 번에 잃게 만드는 표적**이다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 통제 장비를 우회하는 경로를 방치 | 예비 회선·직접 연결·무선으로 방화벽을 거치지 않는 흐름 | 망 구성도와 실제 연결 대조, 우회 경로 차단 |
| 제품 이름만 믿음("NGFW니까 다 막는다") | 켜지 않은 기능, 볼 수 없는 암호화 흐름을 놓침 | 실제 켠 기능과 검사 범위 확인 |
| 중계 헤더의 출발지 주소를 그대로 믿음 | 주소 위조로 접근 통제 우회, 로그 오염 | 신뢰하는 중계 장비가 붙인 값만 사용 |
| IPS 규칙을 바로 차단 모드(Prevention Mode)로 배포 | 오탐으로 정상 서비스 중단 | 탐지 모드·시험 환경에서 먼저 확인 후 전환(운영 관행), 변경 기록 |
| 센서 용량 부족·미러 포트 누락 | 트래픽 일부만 보고 공격을 놓침 | 처리 용량 확인, 탭 사용, 수집 누락 감시 |
| 장애 시 동작을 정하지 않음 | 장비 장애 때 무방비로 열리거나 서비스 전체 중단 | 서비스별 fail-open·fail-closed 결정과 시험 |
| 기본 계정·기본 설정 사용 | 공개된 기본 비밀번호로 장비 장악 | 설치 전 강화 기준 적용 |
| 관리 화면을 사용자망·인터넷에 노출 | 장비 관리 기능의 취약점·무차별 대입(Brute Force) 공격 | 관리망 분리, 접근 출발지 제한 |
| 지원 종료 장비 계속 사용 | 패치 없는 취약점이 경계에 남음 | 제조사별 최종 지원일 관리와 교체, 임시 보완 통제(Compensating Control) |
| 두 전원·두 회선이 같은 실패 지점 공유 | 이중화했는데 한 번에 함께 멈춤 | 회로·경로·통신사 설비 분리 확인 |
| 설정 변경을 기록·검토하지 않음 | 몰래 넣은 허용 규칙·경로를 알아채지 못함 | 기준 설정과 자동 비교, 변경 승인 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 방화벽 기술 정리

*NIST SP 800-41 Rev. 1*이 다루는 기술은 네트워크 방화벽 기술과 그와 함께 쓰이는 기술, 그리고 호스트 방화벽으로 나뉜다.

| 묶음 | 기술 |
|------|------|
| 네트워크 방화벽 기술 | 패킷 필터링, 상태 추적, 애플리케이션 방화벽, 애플리케이션 프록시 게이트웨이, 전용 프록시 서버(Dedicated Proxy Server), 웹 애플리케이션 방화벽, 가상 인프라용 방화벽 |
| 함께 다루는 관련 기술 | VPN, NAC, UTM (방화벽과 결합되지만 좁은 의미의 방화벽 검사 기술은 아님) |
| 개별 호스트·가정망 방화벽 | 호스트 기반 방화벽과 개인용 방화벽, 개인용 방화벽 장비 |

- 위 묶음은 지침의 구성을 읽기 쉽게 재구성한 것이다. 시장의 제품 범주(NGFW 등)와 지침의 기술 분류는 같은 축이 아니다.
- 이 지침은 방화벽 기술과 정책을 다룬 오래된 정식판이다. 클라우드·원격 근무 같은 현대 환경은 *NIST SP 800-215*가 다룬다.

### 5.2 센서 배치 방식

| 방식 | 동작 | 점검에서 볼 점 |
|------|------|---------------|
| 직렬(Inline) | 센서가 트래픽 경로 위에 있음 | 장애 시 우회 장치(바이패스)의 동작, 처리 용량, 지연 |
| 미러 포트(SPAN 등) | 스위치가 지정 포트의 트래픽을 복사 | 설정 오류·부하 시 복사 누락, 복사 대상 포트 범위, 감시 장비 공유 한계 |
| 네트워크 탭 | 회선 신호를 물리적으로 복사 | 설치 구간, 센서 연결 상태, 탭·센서 용량(무손실 보장 아님) |
| 패킷 중개 장비(Network Packet Broker) | 여러 탭·미러 트래픽을 모아 여러 센서로 분배 | 분배 규칙, 중복·누락 |
| 흐름 기록 | 장비가 흐름 요약을 내보냄 | 표본 추출 비율(Sampling Rate), 수집 범위 |

- 클라우드에서는 사업자가 제공하는 트래픽 미러링·흐름 로그 기능이 탭·미러 포트 역할을 한다. 제공 범위와 비용 구조가 사업자마다 다르다.

### 5.3 실제 출발지 주소 전달

| 방식 | 내용 | 주의 |
|------|------|------|
| `Forwarded` 헤더 | HTTP에서 중계 장비가 원래 클라이언트 정보를 전달하는 표준 헤더 (*RFC 7239*) | 사용자가 같은 헤더를 미리 넣어 보낼 수 있음 |
| `X-Forwarded-For` 헤더 | 널리 쓰이는 관례 헤더. 표준 RFC로 정의된 것은 아님 | 여러 값이 쌓이므로 어느 위치의 값을 믿을지 정해야 함 |
| 전송 계층 전달 방식 | 부하 분산기가 연결 앞에 원래 주소 정보를 붙이는 방식(제조사·오픈소스 구현) | 서버가 그 방식을 기대하는 연결에서만 받아들이도록 설정 |

- 원칙: 신뢰하는 중계 장비 목록을 정하고, 그 장비가 덧붙인 값만 쓴다. 그 앞에 있는 값은 사용자가 쓴 값으로 본다.

### 5.4 장비 강화 기준

- 공통 기준으로 NSA, *Network Infrastructure Security Guide*가 망 설계, 장비 구성 강화, 관리 접근, 로그와 감시를 다룬다. 제조사별 세부 설정은 제조사의 강화 지침(Hardening Guide)과 조직의 기준 설정을 따른다.
- 조직의 기준 설정은 장비 종류별로 문서화하고, 실제 설정과 정기적으로 비교하는 것이 실무 관행이다. 차이는 승인된 예외인지 확인한다.

### 5.5 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 배치 | 최신 망 구성도, 통제 장비를 지나는 경로와 우회 경로 확인 결과 | 예비 회선·관리 포트 우회 |
| 방화벽 | 켠 기능 목록, 정책 규칙과 검토 기록, 사용 안 된 규칙 | 넓은 허용, 오래된 규칙 |
| 프록시·부하 분산기 | TLS 종단 지점, 뒤 구간 보호, 출발지 주소 처리 설정 | 사용자가 쓴 헤더를 신뢰 |
| IDS·IPS | 센서 위치와 수집 범위, 처리 용량, 탐지·차단 모드별 규칙 | 수집 누락, 검증 없는 차단 |
| 장애 시 동작 | 장비별 fail-open·fail-closed 설정과 시험 기록 | 정하지 않음 |
| 매체 | 회선 경로 문서, 배선 경로 보호, 광 신호 기준값 | 경로 문서 없음 |
| 장비 운영 | 전원·회선 이중화의 실제 분리, 지원 계약 범위, 지원 종료 일정 | 같은 회로, 지원 종료 장비 |
| 강화 | 기준 설정과 실제 설정 비교, 관리 접근 제한, 로그 전송 | 기본 계정, 사용자망에서 관리 접근 |

## 관련 문서

- 이전: [Secure Network Protocols](secure-network-protocols.md)
- 다음: [Network Access Control & Endpoint Security](network-access-control.md)
- 영역 분리와 방화벽 정책 원칙: [Network Segmentation](../security-architecture/network-segmentation.md)
- 탐지 규칙과 경보: [Threat Detection](../security-operations/threat-detection.md)
- 장비 패치: [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-41 Rev. 1* | 방화벽 기술의 종류와 함께 쓰이는 기술, 호스트·개인용 방화벽 |
| *NIST SP 800-94* | IDPS 유형과 센서 배치(직렬·병렬), 병렬 센서(Passive Sensor)의 제한적 대응, 미러 포트·탭의 한계 |
| *NIST SP 800-215* | 현대 기업망 환경 |
| *RFC 7239* | `Forwarded` 헤더 |
| NSA, *Network Infrastructure Security Guide* | 장비 구성 강화, AAA, 관리 접근, 소프트웨어 무결성 확인, 로그 전송 |
| NSA, *Managing Risk from Transport Layer Security Inspection* | TLS 검사의 위험과 선택적 검사 |

- 장비 역할 표, 배치 그림·원칙 표, 방화벽 기술 표, 프록시·부하 분산기 표, IDPS 유형 표·배치 그림, 프레임 전달 방식 표, 매체 표, 장비 운영 표, 강화 표, 실수 표, 센서 배치 표, 출발지 주소 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
