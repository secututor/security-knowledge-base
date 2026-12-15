# Network Virtualization & Edge

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers), ETSI=유럽 전기통신 표준협회(European Telecommunications Standards Institute), ETSI GS=ETSI 그룹 규격(Group Specification), 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

네트워크 가상화(Network Virtualization)는 **하나의 물리 네트워크 위에 여러 개의 논리 네트워크를 소프트웨어로 만들고 나누는 기술**이고, 엣지(Edge)는 **조직 네트워크가 인터넷·사업자·다른 조직과 만나는 출입 지점**이다.
VLAN(Virtual Local Area Network)·VRF(Virtual Routing and Forwarding)·오버레이, SDN(Software-Defined Networking)·SD-WAN(Software-Defined Wide Area Network)·NFV(Network Functions Virtualization), 클라우드의 VPC(Virtual Private Cloud), CDN(Content Delivery Network)이 모두 여기에 든다.

건물에 비유하면, 예전에는 부서마다 벽을 쌓고 복도를 따로 냈다면, 지금은 한 층을 칸막이와 출입 카드 설정으로 나눈다. 칸막이는 빨리 바꿀 수 있지만, **설정 하나가 틀리면 칸막이가 없는 것과 같고, 칸막이를 관리하는 시스템을 뺏기면 모든 칸막이가 한꺼번에 열린다.**

| 질문 | 이 문서에서 |
|------|-----------|
| 소프트웨어 네트워크는 무엇이 다른가? | [2.1 물리 네트워크에서 소프트웨어 네트워크로](#21-물리-네트워크에서-소프트웨어-네트워크로) |
| 분리는 어느 정도까지 믿을 수 있는가? | [2.2 분리의 강도](#22-분리의-강도) |
| 관리 경로와 망 단절(Air-gap)은 어떻게 하는가? | [3.1 물리 분리](#31-물리-분리) |
| VLAN·VRF는 무엇을 나누는가? | [3.2 논리 분리 기술](#32-논리-분리-기술) |
| 오버레이는 어떤 위험이 있는가? | [3.3 오버레이와 캡슐화(Encapsulation)](#33-오버레이와-캡슐화) |
| 분산 방화벽(Firewall)은 어디서 막는가? | [3.4 분산 방화벽](#34-분산-방화벽) |
| SDN·SD-WAN·NFV의 약점은? | [3.5 SDN](#35-sdn), [3.6 SD-WAN](#36-sd-wan), [3.7 NFV](#37-nfv) |
| 클라우드 가상 네트워크는? | [3.8 VPC](#38-vpc) |
| CDN과 엣지는 무엇을 지키는가? | [3.9 CDN](#39-cdn), [3.10 엣지 네트워크](#310-엣지-네트워크) |
| 저장·메모리 통신이 네트워크로 오면? | [3.11 융합 프로토콜](#311-융합-프로토콜) |

- 영역을 어떻게 나눌지(신뢰 수준별 영역, DMZ, 마이크로 세그멘테이션, East-West 통제, 관리망)는 [Network Segmentation](../security-architecture/network-segmentation.md)이 다룬다. 이 문서는 그 설계를 **구현하는 기술의 동작과 약점**을 다룬다. 클라우드 사업자별 구성 상세는 [Cloud Network Security](../../cloud-security/network-security/README.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 물리 네트워크에서 소프트웨어 네트워크로

| 항목 | 물리 중심 네트워크 | 소프트웨어 중심 네트워크 |
|------|--------------------|--------------------------|
| 영역을 나누는 방법 | 장비와 케이블을 따로 둠 | 태그·라우팅 표(Routing Table)·정책으로 나눔 |
| 변경 속도 | 장비 설치·배선이 필요해 느림 | 설정이나 API(Application Programming Interface) 호출로 즉시 |
| 통제 지점 | 영역 경계의 방화벽(Firewall) 몇 대 | 컨트롤러·오케스트레이터가 수많은 지점에 정책을 배포 |
| 잘못되면 | 한 장비·한 경계의 문제 | 설정 하나가 많은 영역에 동시에 퍼짐 |
| 가장 중요한 자산 | 경계 장비 | 관리 평면(Management Plane): 컨트롤러, 오케스트레이터, 관리 API와 그 자격 증명(Credential) |

- 소프트웨어 네트워크의 보안은 **관리 평면의 보안**에 크게 기댄다. 데이터가 흐르는 길은 여럿이지만, 그 길을 정하는 곳은 한두 곳이다. 평면 구분은 [Network Security Fundamentals](network-security-fundamentals.md)에 있다.
- 변경이 쉬운 만큼 **구성 기준과 변경 검증**이 중요하다. 의도한 정책과 실제 설정의 차이를 자동으로 확인하는 운영은 [Network Monitoring & Operations](network-monitoring-operations.md)에 있다.

### 2.2 분리의 강도

분리 방식마다 "무엇이 분리를 보장하는가"가 다르다. 아래는 일반적인 경향이며, 같은 방식도 구현과 운영에 따라 강도가 달라진다.

| 분리 방식 | 분리를 보장하는 것 | 깨지는 경우 |
|-----------|--------------------|-------------|
| 망 단절 (Air-gap) | 물리적으로 연결이 없음 | 이동식 매체(Removable Media), 유지보수용 임시 연결, 공급망(Supply Chain), 잊힌 무선·모뎀 |
| 물리 분리 | 별도 장비·회선 | 두 망에 동시에 붙은 장비, 관리 경로 공유 |
| 암호로 보호한 논리 분리 | 암호화·인증된 터널(IPsec:Internet Protocol Security 등) | 키 유출, 터널 끝점(Tunnel Endpoint) 침해, 정책 오류 |
| 논리 분리 | 장비가 태그·라우팅 표를 지킨다는 신뢰 | 설정 오류, 장비·하이퍼바이저 취약점(Vulnerability), 관리 평면 침해 |

- 논리 분리는 **장비와 소프트웨어가 정확히 동작한다는 신뢰** 위에 서 있다. 같은 물리 장비를 공유하는 영역 사이의 위험이 높으면 물리 분리나 암호 보호를 더한다.
- 분리의 강도와 운영 부담은 함께 오른다. 망 단절은 강하지만 업데이트·데이터 반입이 어렵고, 그 예외 절차가 다시 약점이 된다.

## 3. 상세 (Details)

### 3.1 물리 분리

| 방식 | 내용 | 주의 |
|------|------|------|
| 대역 내 관리 (In-band Management) | 관리 트래픽이 업무 트래픽과 같은 네트워크로 다님 | 업무망이 침해되면 관리 경로도 노출. 업무망 장애 때 관리도 끊김 |
| 대역 외 관리 (Out-of-band Management) | 관리 전용 네트워크나 콘솔 회선으로 장비에 접근 | 평소 잘 안 써서 잊히기 쉬움. 이 경로 자체도 인증·기록 대상 |
| 망 단절 (Air-gap) | 다른 네트워크와 물리적으로 연결하지 않음 | 데이터 반입·반출, 갱신 파일, 유지보수 노트북이 감염 경로가 됨 |
| 단방향 전송 장치 (Data Diode) | 물리적으로 한 방향으로만 데이터가 흐르게 함 | 반대 방향 통신이 필요한 프로토콜은 별도 처리. 단방향성은 데이터의 안전을 보장하지 않으므로 악성 내용 검사, 형식 검증, 송신 시스템 접근 통제(Access Control), 수신 측 처리기 보안이 여전히 필요 |

- 망 단절 환경은 **반입·반출 절차**가 보안의 중심이다. 이동식 매체 검사, 전용 반입 단말, 반입 파일의 무결성(Integrity) 확인, 반출 기록을 둔다.
- 대역 외 관리 경로가 셀룰러 모뎀이나 인터넷 회선이면, 그것은 망 단절이나 관리망 분리를 우회하는 외부 연결이다. 관리망을 영역으로 나누는 설계는 [Network Segmentation 3.5 관리망 분리](../security-architecture/network-segmentation.md#35-관리망-분리)에, 원격 관리 접근의 통제는 [Secure Communication Channels 3.4 관리 기능의 원격 접근](secure-communication-channels.md#34-관리-기능의-원격-접근)에 있다.

### 3.2 논리 분리 기술

| 기술 | 나누는 것 | 동작 | 약점 |
|------|-----------|------|------|
| VLAN (*IEEE 802.1Q*) | 2계층 브로드캐스트 영역(Broadcast Domain) | 프레임에 12비트 VLAN 번호 태그를 붙여 같은 스위치에서 여러 망을 분리(일반 VLAN 번호는 1~4094) | 트렁크 포트 설정 오류, 기본(Native) VLAN을 이용한 이중 태깅(Double Tagging) 등 VLAN 호핑(스위치 설정·협상 조건에 따라 다름), 영역 사이 라우팅을 막지 않으면 분리 효과 없음 |
| 사설 VLAN (Private VLAN) | 같은 VLAN 안의 포트 사이 | 한 VLAN을 더 작은 통신 영역으로 나눔. 격리(Isolated) 포트는 다른 격리 포트와 통신하지 못하고 지정 포트(Promiscuous, 보통 게이트웨이)와만 통하며, 커뮤니티(Community) 포트는 같은 커뮤니티끼리와 지정 포트와 통함 | 장비 구현 기능이며(*RFC 5517*은 한 구현을 설명하는 Informational 문서) 지원 방식이 장비마다 다름. 상위 라우터를 통한 우회 확인 필요 |
| VRF | 3계층 라우팅 표 | 한 라우터 안에 여러 개의 독립 라우팅·전달 표를 둠. MPLS 기반 IP VPN(*RFC 4364*)은 사업자 장비에서 고객별 VRF로 경로를 분리 | 라우팅 표 사이 경로 누설(Route Leaking) 설정 오류. 논리적 분리일 뿐 암호화·무결성 보호는 하지 않음 |
| VPN(Virtual Private Network) | 망과 망, 사용자와 망 | 암호화 터널로 논리 연결 | 터널 끝점이 넓게 열리면 분리 효과 감소 → [Secure Communication Channels](secure-communication-channels.md) |
| 가상 도메인 (가상 시스템·컨텍스트) | 한 장비의 기능 | 방화벽·라우터 한 대를 여러 개의 논리 장비로 나눠 각자 정책·관리자를 둠 | 구현에 따라 하드웨어·운영체제·커널이나 하이퍼바이저를 공유하므로, 공유 구성요소의 취약점이나 상위 관리자 권한이 여러 도메인에 영향을 줄 수 있음 |

- VLAN은 **분리 수단이지 접근 통제(Access Control)가 아니다.** VLAN 사이 흐름은 라우터나 방화벽에서 따로 통제해야 한다. VLAN 호핑 같은 2계층 공격과 대응은 [Network Attacks](network-attacks.md)에 있다.
- 트렁크 포트는 필요한 VLAN만 허용하고, 사용하지 않는 포트는 쓰지 않는 VLAN에 두고 끈다. 기본 VLAN은 사용자·서비스가 쓰지 않는 트렁크 전용 VLAN으로 지정한다.
- 판단 결과에 따라 사용자·기기를 VLAN에 자동으로 넣는 방식은 [Network Access Control & Endpoint Security 2.2 판단 결과의 적용](network-access-control.md#22-판단-결과의-적용)에 있다.

### 3.3 오버레이와 캡슐화

오버레이(Overlay)는 **기존 IP 네트워크(언더레이(Underlay)) 위에 프레임을 한 번 더 감싸 보내서, 물리 위치와 상관없는 논리 네트워크를 만드는 방식**이다. 데이터센터와 클라우드에서 수많은 테넌트 망을 만들 때 쓴다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    V1["가상 머신 A<br>테넌트 1"] --> T1["터널 끝점 1<br>감싸기"]
    T1 --- U(["언더레이 IP망<br>바깥 헤더로 전달"]) --> T2["터널 끝점 2<br>풀기"]
    T2 --> V2["가상 머신 B<br>테넌트 1"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class U aux
```

텍스트 설명: 가상 머신(VM:Virtual Machine) A가 보낸 프레임을 같은 호스트의 터널 끝점이 받아, 테넌트 번호(VXLAN Network Identifier)와 바깥 IP 헤더를 붙여 감싼다. 언더레이 IP망은 바깥 헤더만 보고 상대 터널 끝점까지 전달하고, 상대 끝점이 껍데기를 벗겨 같은 테넌트의 가상 머신 B에게 원래 프레임을 넘긴다. 이 그림은 설명용으로 단순화했다.

| 기술 | 특징 |
|------|------|
| VXLAN(Virtual eXtensible Local Area Network) | 이더넷 프레임을 UDP(User Datagram Protocol)로 감쌈. 24비트 망 번호(VXLAN Network Identifier)로 VLAN보다 훨씬 많은 망을 만듦 (*RFC 7348*, Informational) |
| GENEVE(Generic Network Virtualization Encapsulation) | 확장 가능한 옵션 필드를 둔 캡슐화 형식 (*RFC 8926*) |
| EVPN(Ethernet VPN) | 장비가 학습한 링크 주소·IP 도달 정보(Reachability Information)와 망 정보를 BGP(Border Gateway Protocol)로 다른 장비에 배포하는 제어 평면(Control Plane). 로컬 주소 학습(Local MAC Learning)은 데이터 평면(Data Plane)에서 할 수 있다 (*RFC 7432*, VXLAN 등 오버레이 적용은 *RFC 8365*) |

- **VXLAN·GENEVE 헤더 자체에는 암호화와 인증이 없다.** 다른 오버레이 형식은 프로토콜마다 보호 기능을 확인한다. 언더레이에 접근한 공격자는 감싼 패킷을 엿보거나 바꾸거나 새로 넣을 수 있고, 터널 끝점의 상대 확인·매핑 통제가 약하면 다른 테넌트 망에 패킷을 넣을 수 있다. 언더레이를 신뢰 영역으로 엄격히 분리하고, 터널 끝점이 허용된 상대에게서 온 패킷만 받게 한다. 신뢰할 수 없는 구간을 지나면 터널 끝점 사이를 IPsec으로 보호한다. MACsec(Media Access Control Security)은 이더넷 링크 한 구간만 보호하므로 여러 라우팅 구간을 지나는 터널 전체를 보호하지는 못한다.
- 감싼 트래픽은 기존 경계 방화벽·IDS(Intrusion Detection System)가 안쪽 내용을 보지 못할 수 있다. 검사는 터널 끝점이나 호스트에서 하거나, 캡슐화를 이해하는 장비를 둔다([Secure Network Protocols 2.2 다층 프로토콜과 캡슐화의 영향](secure-network-protocols.md#22-다층-프로토콜과-캡슐화의-영향)).
- 캡슐화는 패킷을 키워 최대 전송 단위(MTU:Maximum Transmission Unit) 문제를 낳는다. 단편화나 패킷 손실이 장애로 이어지지 않게 언더레이 MTU를 맞춘다.

### 3.4 분산 방화벽

분산 방화벽(Distributed Firewall)은 **경계의 방화벽 한 대 대신, 각 호스트나 하이퍼바이저 가까이(가상 머신의 가상 네트워크 인터페이스, 가상 스위치 등)에서 정책을 집행하는 방식**이다. 집행 위치는 제품마다 다르다. 정책은 중앙에서 정의하고 각 지점에 배포한다.

- 같은 서브넷 안 가상 머신 사이의 East-West 흐름도 통제할 수 있어, [Network Segmentation 3.3 마이크로 세그멘테이션](../security-architecture/network-segmentation.md#33-마이크로-세그멘테이션)을 구현하는 대표 수단이다.
- 정책을 IP 주소 대신 워크로드 이름·태그·라벨로 정의하는 경우가 많다. 그러면 **라벨을 바꿀 수 있는 권한이 곧 방화벽 정책을 바꾸는 권한**이 된다. 라벨 변경 권한을 좁히고 변경을 기록한다.
- 집행 지점이 호스트 안이나 바로 옆에 있으므로, 호스트(특히 하이퍼바이저)나 가상 네트워크 제어 영역이 침해되면 그에 의존하는 정책의 무결성과 가시성이 손상될 수 있다. 하이퍼바이저와 관리 도구를 가장 높은 수준으로 보호한다.

### 3.5 SDN

SDN은 **제어 평면을 데이터 전달 기능과 분리해 프로그래밍할 수 있게 한 구조**다. 흔한 형태는 **장비마다 따로 하던 경로 결정(제어 평면)을 중앙 컨트롤러로 모으고, 장비는 컨트롤러가 내려준 규칙대로 패킷을 전달(데이터 평면(Data Plane))만 하게 하는 구조**다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    A["애플리케이션·오케스트레이터"] --- N(["상위 API<br>정책 요청"]) --> C["SDN 컨트롤러"]
    C --- S(["하위 프로토콜<br>규칙 배포"]) --> D1["스위치 1"]
    S --> D2["스위치 2"]
    S --> D3["스위치 3"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N,S aux
```

텍스트 설명: 애플리케이션이나 오케스트레이터가 상위 API(Northbound API)로 컨트롤러에 정책을 요청하면, 컨트롤러는 하위 프로토콜(Southbound Protocol)로 각 스위치에 전달 규칙(Forwarding Rules)을 배포한다. 스위치는 받은 규칙대로 패킷을 전달한다. 이 그림은 설명용 모델이며, 제품에 따라 컨트롤러가 여러 대이거나 장비가 일부 결정을 스스로 하기도 한다.

| 공격 지점 | 위험 | 대응 |
|-----------|------|------|
| 컨트롤러 | 장악되면 전체 망의 경로와 정책을 바꿀 수 있음 | 컨트롤러 이중화, 관리망에만 노출, 강화와 패치, 변경 기록 |
| 상위 API | 인증·인가(Authorization)가 약하면 외부 애플리케이션이 망 정책을 바꿈 | API 인증, 호출 주체별 최소 권한(Least Privilege), 변경 승인 |
| 컨트롤러–장비 통신 | 위조 규칙 주입, 엿듣기 | TLS(Transport Layer Security) 등으로 상호 인증(Mutual Authentication)·암호화. 예를 들어 OpenFlow 규격은 TLS를 지원하지만 평문 연결도 허용할 수 있어 설정 확인이 필요 |
| 장비의 규칙 표(Flow Table) | 대량의 새 흐름으로 규칙 표나 컨트롤러 요청을 고갈 | 요청량 제한, 기본 규칙(Table-miss Rule) 설계 |

- 중앙 집중은 일관된 정책과 빠른 대응이라는 장점과, 가용성(Availability)과 침해 영향이 한곳에 모인다는 약점을 함께 가진다. 컨트롤러가 한 대면 단일 실패 지점(Single Point of Failure)이 되므로, 다중 컨트롤러·클러스터 구성과 보안 채널(Secure Channel)로 위험을 줄이고 컨트롤러를 핵심 보호 대상으로 다룬다.

### 3.6 SD-WAN

SD-WAN은 **인터넷·전용 회선·이동통신 같은 여러 회선을 소프트웨어로 묶어 제어하고, 애플리케이션·정책에 따라 경로를 고르는** 광역망(Wide Area Network) 방식이다. 하나의 표준이 아니라 기술·제품 범주이며, IPsec 오버레이와 중앙 관리 도구는 흔한 구현이지 정의상 필수 요건은 아니다.

| 장점 | 보안에서 볼 점 |
|------|---------------|
| 지점 회선 비용 절감, 회선 장애 시 자동 전환(Failover) | 지점 장비가 인터넷에 직접 노출되므로 강화와 패치 |
| 지점에서 클라우드로 바로 나가는 경로(Local Breakout) | 본사 경계의 검사를 건너뜀 → 지점 장비의 보안 기능이나 클라우드형 보안 서비스로 검사 |
| 중앙에서 수백 개 지점 정책을 일괄 배포 | 관리 도구(오케스트레이터)가 장악되면 전 지점이 영향. 관리 계정 다중 인증(MFA:Multi-Factor Authentication), 관리 접근 경로 제한 |
| 지점 간 오버레이 터널(IPsec이 흔하고, 자체 캡슐화를 쓰는 제품도 있음) | 터널 키와 장비 인증서의 관리, 장비 분실·도난 시 회수 |

- 네트워크 보안 기능과 SD-WAN을 클라우드 서비스로 묶는 방식은 SASE(Secure Access Service Edge)라는 업계 아키텍처 용어로 불린다. *NIST SP 800-215*도 이 구성을 다루지만 독립된 프로토콜 표준은 아니며, 구성 요소는 사업자마다 다르다.

### 3.7 NFV

NFV는 **방화벽·라우터·부하 분산기(Load Balancer) 같은 네트워크 기능을 전용 장비 대신 범용 서버 위의 소프트웨어(가상 네트워크 기능)로 실행하는 방식**이다. 통신사 망과 5G 코어에서 널리 쓰인다.

| 구성 (*ETSI GS NFV 002* 구조) | 역할 | 보안에서 볼 점 |
|-------------------------------|------|---------------|
| 가상 네트워크 기능 (VNF:Virtualized Network Function) | 소프트웨어로 만든 네트워크 기능 | 소프트웨어 취약점, 이미지 무결성, 기능 사이 격리 |
| NFV 인프라 (NFVI:NFV Infrastructure) | 서버·저장소·네트워크와 가상화 계층 | 여러 기능이 하드웨어와 하이퍼바이저를 공유. 가상화 계층 침해는 모든 기능에 영향 |
| 관리·오케스트레이션 (MANO:Management and Orchestration) | 기능의 배치·확장·수명주기(Lifecycle) 관리. 단일 구성 요소가 아니라 서비스 오케스트레이터(NFV Orchestrator), 기능 관리자(VNF Manager), 가상 인프라 관리자(Virtualised Infrastructure Manager) 같은 기능 블록의 묶음 | 장악되면 기능을 바꾸거나 멈출 수 있음. 관리 평면 최고 수준 보호 |

- 전용 장비가 맡던 물리 경계가 같은 서버 안의 가상 경계로 바뀐다. 서로 다른 신뢰 수준의 기능을 같은 하드웨어에 둘지는 위험에 따라 정한다.
- 5G 코어의 NFV·클라우드 네이티브 환경의 위협은 [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md)에 있다.

### 3.8 VPC

VPC는 **클라우드 사업자의 물리 네트워크 위에 고객마다 논리적으로 격리된 가상 네트워크를 제공하는 것**이다. 고객은 주소 대역, 서브넷, 라우팅, 인터넷 출입구, 접근 규칙을 직접 정한다.

| 구성 요소 (일반적인 형태) | 보안 관점 |
|---------------------------|-----------|
| 서브넷 (공개·비공개) | 인터넷 출입구로 가는 경로가 있는 서브넷이 공개 서브넷(Public Subnet). 데이터베이스와 내부 서비스는 비공개 서브넷(Private Subnet)에 둠 |
| 라우팅 표 | 어떤 서브넷이 인터넷·다른 VPC·사내망으로 갈 수 있는지 정함. 경로 하나가 노출 범위를 바꿈 |
| 접근 규칙 | 자원(인스턴스) 단위의 상태 추적(Stateful Inspection) 규칙과 서브넷 단위의 무상태 규칙(Stateless Rules)을 함께 제공하는 것이 대표적인 구현 형태. 상태 추적 여부·적용 범위·평가 방식은 사업자마다 다르며 VPC의 표준 정의가 아님 |
| 다른 망과의 연결 | VPC 사이 연결, 사내망과의 VPN·전용 연결, 사업자 서비스로의 비공개 연결 |
| 흐름 기록(Flow Log) | 허용·거부된 흐름의 메타데이터 기록. 패킷 내용은 담지 않으며, 기록 항목과 상세 수준은 서비스마다 다름 |

- VPC 격리는 사업자가 운영하는 가상화 계층에 기댄다. 물리 네트워크와 가상화 계층은 사업자가, VPC 구성은 고객이 책임지는 것이 일반적이며, 책임 범위는 서비스 유형마다 다르다.
- 사업자별 규칙 평가 방식과 연결 기능의 상세는 [Cloud Network Security](../../cloud-security/network-security/README.md)에 있다.

### 3.9 CDN

CDN은 **전 세계 엣지 서버에 콘텐츠를 캐시해 사용자 가까이에서 응답하는 분산 네트워크**다. 성능 외에 보안 효과도 크다.

| 효과 | 주의 |
|------|------|
| 대규모 트래픽을 엣지에서 흡수해 서비스 거부(DoS:Denial of Service) 공격 완화 | 원본 서버(Origin Server) 주소가 알려지면 공격자가 CDN을 건너뛰고 원본을 직접 공격 → 원본은 CDN 사업자가 공개한 주소 범위에서 오는 요청만 받게 제한하고, CDN–원본 사이를 TLS와 원본 인증(상호 TLS(Mutual TLS) 등)으로 보호하며 원본 주소 노출을 줄임 |
| 엣지에서 웹 애플리케이션 방화벽(WAF:Web Application Firewall)·봇 차단 적용 | 규칙 범위 밖의 경로나 CDN을 거치지 않는 경로는 보호받지 못함 |
| 엣지에서 TLS 처리 | TLS를 CDN에서 끝내는 구성이면 CDN 사업자가 복호화된 요청·응답을 처리한다(TLS를 그대로 통과시키는 구성은 다름). 인증서 개인키(Private Key)나 발급 권한도 CDN에 있음. CDN–원본 구간도 TLS로 보호 |
| 캐시로 원본 부하 감소 | 사용자별 응답이 캐시되면 다른 사용자에게 노출. 캐시 키(Cache Key)와 캐시 금지 설정(Cache-Control no-store) 확인 → [Web & Application Security](../web-app-security/README.md) |

### 3.10 엣지 네트워크

엣지는 조직의 망이 외부와 만나는 지점이다. 흐름 방향에 따라 통제가 다르다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["인터넷"] --- IN(["Ingress<br>들어오는 흐름"]) --> E["엣지<br>라우터·방화벽"]
    E --- EG(["Egress<br>나가는 흐름"]) --> I
    P["다른 조직·사업자 망"] --- PE(["Peering<br>직접 연결"]) --> E
    E --> L["조직 내부망"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class IN,EG,PE aux
```

텍스트 설명: 엣지 라우터와 방화벽은 인터넷에서 들어오는 흐름(Ingress), 안에서 인터넷으로 나가는 흐름(Egress), 다른 조직·사업자 망과 직접 맺은 연결(Peering)을 모두 거친다. 세 방향은 통제의 목적이 다르다. 이 그림은 설명용으로 단순화했다.

| 방향 | 목적 | 대표 통제 |
|------|------|-----------|
| Ingress | 공개할 서비스만 받고 나머지는 차단 | 기본 거부(Default Deny), 공개 서비스는 DMZ로, 위조 출발지 주소 필터링(*BCP 38*), 서비스 거부 완화 |
| Egress | 악성코드의 명령 서버(Command and Control Server) 통신과 데이터 유출 방지(DLP:Data Loss Prevention), 내부에서 시작한 공격 차단 | 서버의 외부 목적지 제한, 프록시 경유 강제, 외부 DNS(Domain Name System) 직접 사용 제한, 내부 주소가 아닌 출발지 차단 |
| Peering | 사업자·조직과 경로 정보를 주고받는 연결 | 상대별 허용 경로(Prefix) 목록으로 받고 보내는 경로 필터링, RPKI(Resource Public Key Infrastructure) 기반 출발지 AS(Autonomous System) 검증, 경로 세션 보호. 출발지 검증은 광고한 AS가 그 주소 대역을 광고할 권한이 있는지만 보며, AS 경로 전체나 모든 경로 누출(Route Leak)을 막지는 못함 → [Secure Network Protocols](secure-network-protocols.md) |

- Egress 통제는 자주 빠진다. "나가는 것은 괜찮다"는 기본값이면, 침입 뒤의 통신과 유출을 막을 지점이 없다. 설계 원칙은 [Network Segmentation 3.1 영역 나누기](../security-architecture/network-segmentation.md#31-영역-나누기)에 있다.

### 3.11 융합 프로토콜

융합 프로토콜(Converged Protocol)은 **원래 전용 망에서 쓰던 저장·음성·고속 연산 트래픽을 IP·이더넷 같은 공유 네트워크에 싣는 프로토콜**이다(아래 표). CXL(Compute Express Link)은 IP·이더넷이 아니라 PCIe(Peripheral Component Interconnect Express) 기반으로 프로세서·메모리·가속기 연결을 확장하는 고속 연결 기술이라 성격이 다르지만, 메모리가 여러 장치에 공유된다는 점에서 함께 다룬다. 전용 망이나 장치 안 연결의 물리적 분리가 주던 보호가 줄어드므로, 그만큼을 분리와 인증, 규격의 보호 기능으로 채워야 한다.

| 프로토콜 | 원래 영역 | 보안에서 볼 점 |
|----------|-----------|---------------|
| iSCSI(Internet Small Computer Systems Interface) | 저장 장치 연결(SCSI)을 TCP/IP 위로 | 저장 데이터가 IP망으로 흐름. 규격은 개시자(Initiator)·대상의 CHAP(Challenge-Handshake Authentication Protocol) 인증 구현과 IPsec 지원을 요구하며, 실제 적용은 비밀값 강도와 망 환경에 따라 정함(평문 망의 CHAP은 오프라인 사전 공격 위험). CHAP은 인증만 하고 데이터를 암호화하지 않으므로 기밀성(Confidentiality)·무결성은 IPsec으로 얻음. 저장 전용 망 분리 |
| VoIP(Voice over Internet Protocol) | 전화망을 IP 위로 | 신호·미디어 보호, 음성 VLAN 분리 → [Secure Communication Channels 3.5 음성·영상·협업](secure-communication-channels.md#35-음성영상협업) |
| InfiniBand over Ethernet (RoCE:RDMA over Converged Ethernet) | 고속 연산망의 원격 메모리 직접 접근(RDMA:Remote Direct Memory Access)을 이더넷 위로 | 데이터 이동을 네트워크 카드 하드웨어가 처리하고 데이터 경로가 운영체제 커널의 네트워크 스택을 우회할 수 있다. 그래서 커널 기반 호스트 방화벽·검사 도구가 데이터 경로를 보지 못할 수 있다(카드·드라이버·가상화 계층·네트워크 장비에 따라 다르며, 모든 RDMA 트래픽이 방화벽을 우회하는 것은 아님). 전용 망 분리, 카드·스위치·호스트에서의 RDMA 접근 통제 검토, 메모리 등록(Memory Registration)·접근 권한 관리, 카드·드라이버 보안 설정 |
| CXL | 프로세서·메모리·가속기 사이의 PCIe 기반 고속 연결 | 서버 안이나 랙 안의 연결이 공유 메모리로 확장됨. 규격은 PCIe IDE(Integrity and Data Encryption) 기반 링크 보호(기밀성·무결성·재전송 방지)를 정의하지만, 어떤 데이터·제어 정보가 암호화·무결성 보호되는지는 CXL 프로토콜과 동작 모드에 따라 다름. 장치·플랫폼의 지원 범위와 실제 활성화 확인 |

- 저장·고속 연산망은 성능 때문에 암호화를 끄는 경우가 많다. 그렇다면 **물리 또는 논리 분리와 접근 통제가 주된 보호**이므로 업무망과 섞지 않는다.
- AI 학습·추론(Inference) 클러스터의 고속 연결망이 대표적인 예다 → [AI Security](../../ai-security/README.md).

### 3.12 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | CDN·WAF 뒤의 원본 보호, 개발·운영 환경의 VPC 분리, 인프라 코드(IaC:Infrastructure as Code)로 만드는 네트워크 정책의 검토 → [Secure Development](../secure-development/README.md) |
| Cloud | VPC·서브넷·라우팅·접근 규칙, 클라우드 간·사내망 연결, 흐름 기록, 쿠버네티스 네트워크 정책(Kubernetes NetworkPolicy) → [Cloud Security](../../cloud-security/README.md) |
| 5G | NFV·클라우드 네이티브 코어, 네트워크 슬라이스의 논리 분리, 사업자 간 Peering, 운영관리망의 대역 외 관리 → [5G Security](../../5g-security/README.md) |
| AI | 학습 클러스터의 RDMA 고속망 분리, 추론 엔드포인트의 CDN·엣지 보호, 외부 모델 API로 나가는 Egress 통제 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

소프트웨어 네트워크에서는 **설정이 곧 경계**다. 장비를 뜯지 않고도 경계를 지우거나 새 길을 낼 수 있다.

| 실수 | 결과 | 대응 |
|------|------|------|
| VLAN만 나누고 VLAN 사이 라우팅을 열어 둠 | 분리했다고 믿지만 영역 사이 흐름이 자유로움 | VLAN 사이 흐름을 방화벽·접근 목록으로 통제 |
| 트렁크 포트에 모든 VLAN 허용, 기본 VLAN에 사용자 트래픽 | VLAN 호핑으로 다른 영역에 접근 | 필요한 VLAN만 허용, 기본 VLAN 미사용 |
| VRF 사이 경로 누설을 넓게 설정 | 분리된 라우팅 영역이 서로 통함 | 누설 경로를 최소화하고 변경 검토 |
| 오버레이 언더레이를 신뢰할 수 없는 망과 공유 | 터널 패킷 엿보기·위조로 다른 테넌트 망에 침입 | 언더레이 분리, 터널 끝점 상대 제한, 필요 시 IPsec |
| 분산 방화벽의 라벨 변경 권한을 넓게 줌 | 라벨만 바꿔 정책을 우회 | 라벨 변경 권한 최소화, 변경 기록과 검토 |
| SDN 컨트롤러·SD-WAN 오케스트레이터를 일반망에 노출 | 관리 도구 장악으로 전체 망의 경로·정책 변경 | 관리망 전용, 다중 인증(MFA), 강화·패치, 이중화 |
| 지점의 직접 인터넷 출구를 검사 없이 허용 | 지점 단말이 조직 보안 검사를 건너뜀 | 지점 장비 보안 기능이나 클라우드형 검사 적용 |
| 신뢰 수준이 다른 가상 기능을 같은 하드웨어에 배치 | 가상화 계층 취약점 하나로 경계가 무너짐 | 위험에 따라 하드웨어 분리, 가상화 계층 우선 패치 |
| VPC 비공개 서브넷에 인터넷 경로를 실수로 추가 | 내부 서비스가 인터넷에 노출 | 라우팅 변경 검토, 노출 점검 자동화 |
| CDN 뒤 원본 서버가 인터넷 전체에 열려 있음 | CDN을 우회한 직접 공격 | 원본 접근을 CDN으로 제한, CDN–원본 인증 |
| Egress를 모두 허용 | 침입 뒤 명령 서버 통신과 데이터 유출을 막지 못함 | 서버 목적지 제한, 프록시 경유, DNS 출구 통제 |
| 저장·RDMA 망을 업무망과 공유 | 암호화 없는 저장·메모리 트래픽이 노출 | 전용 망 분리, 대상·개시자 인증 |
| 망 단절 환경의 반입 절차가 느슨함 | 이동식 매체로 악성코드 유입 | 전용 반입 단말, 매체 검사, 반입·반출 기록 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 캡슐화 형식 비교

| 형식 | 식별자 크기 | 전송 | 보안 기능 |
|------|------------|------|-----------|
| VLAN 태그 (*IEEE 802.1Q*) | 12비트 VLAN 번호 | 이더넷 프레임 안의 태그 | 없음 |
| MPLS(Multiprotocol Label Switching) 레이블 (*RFC 3032*) | 20비트 레이블 | 2계층과 3계층 사이의 레이블 묶음(Label Stack) | 없음 |
| VXLAN (*RFC 7348*, Informational) | 24비트 망 번호 | UDP (IANA(Internet Assigned Numbers Authority) 등록 기본 목적지 포트 4789, 구현에서 바꿀 수 있음) | 없음 |
| GENEVE (*RFC 8926*) | 24비트 망 번호 + 가변 옵션 | UDP (IANA 등록 기본 목적지 포트 6081) | 없음 (옵션으로 확장 가능하나 형식 자체는 보호하지 않음) |

- 어느 형식도 자체적으로 기밀성·무결성을 주지 않는다. 터널 전체 보호는 IPsec, 이더넷 링크 한 구간 보호는 MACsec이 맡는다.
- 터널 끝점이 "허용된 상대 주소에서 온 캡슐화 패킷만 받는다"는 규칙이 있어야 외부에서 위조한 캡슐화 패킷을 막을 수 있다. 경계에서 캡슐화 포트로 들어오는 외부 트래픽을 차단한다.

### 5.2 규격과 지침

| 문서 | 내용 |
|------|------|
| *IEEE 802.1Q* | 브리지 네트워크(Bridged Networks)와 VLAN |
| *RFC 4364* | MPLS 기반 IP VPN과 VRF |
| *RFC 7348* (Informational), *RFC 8926* | VXLAN, GENEVE |
| *RFC 7432*, *RFC 8365* | EVPN과 그 오버레이 적용 |
| *RFC 2827* (*BCP 38*) | 진입 지점의 위조 출발지 주소 필터링 |
| *RFC 6811*, *NIST SP 800-189* | RPKI 기반 BGP 출발지 검증, 경로 필터링과 출발지 주소 검증 |
| *RFC 5517* (Informational) | 사설 VLAN의 한 구현 설명 |
| *RFC 7143* | iSCSI. CHAP 인증 구현 필수, IPsec 지원, 약한 CHAP 비밀값 환경의 IPsec 적용 요구 |
| *ETSI GS NFV 002* | NFV 구조 틀(Network Functions Virtualisation (NFV); Architectural Framework) |
| *NIST SP 800-125B* | 가상 머신 보호를 위한 가상 네트워크 구성 지침(Secure Virtual Network Configuration for Virtual Machine (VM) Protection). 네트워크 분리, 경로 이중화, 방화벽 배치와 트래픽 통제, 가상 머신 트래픽 모니터링 |
| *NIST SP 800-215* | 클라우드·여러 사업장·원격 접근이 섞인 현대 기업망 보안 지침 |

- SD-WAN, SASE, 분산 방화벽, 사설 VLAN, 가상 도메인은 업계에서 널리 쓰지만 단일 규격이 정의한 것이 아니다. 점검 보고서에는 제품의 실제 기능과 설정을 적는다.

### 5.3 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| VLAN | 트렁크 허용 VLAN 목록, 기본 VLAN 설정, VLAN 사이 접근 목록 | 모든 VLAN 허용, VLAN 사이 무제한 라우팅 |
| VRF·가상 도메인 | 경로 누설 설정, 도메인별 관리자와 상위 관리자 목록 | 넓은 누설, 공용 상위 관리자 계정 |
| 오버레이 | 언더레이 분리, 터널 끝점 상대 제한, 경계의 캡슐화 포트 차단 | 외부에서 캡슐화 포트 접근 가능 |
| 분산 방화벽 | 정책 목록, 기본 동작(허용·거부), 라벨 변경 권한과 기록 | 기본 허용, 라벨 변경 권한 과다 |
| SDN·SD-WAN 관리 | 컨트롤러·오케스트레이터 접근 경로, 관리 계정 인증, API 권한, 이중화 | 인터넷 노출, 공유 관리 계정 |
| NFV | 가상화 계층 패치, 기능 배치 기준, 관리·오케스트레이션 접근 통제 | 신뢰 수준 무시한 혼합 배치 |
| VPC | 서브넷별 경로, 접근 규칙, 다른 망 연결 목록, 흐름 기록 설정 | 비공개 서브넷의 인터넷 경로, 흐름 기록 꺼짐 |
| CDN·엣지 | 원본 접근 제한, CDN–원본 TLS, Egress 규칙, Peering 경로 필터 | 원본 직접 접근, Egress 전체 허용 |
| 융합 프로토콜 | 저장·RDMA 망 분리, 대상·개시자 인증, 링크 보호 설정 | 업무망과 공유, 인증 없음 |
| 망 단절 | 반입·반출 절차와 기록, 숨은 연결(모뎀·무선) 점검 | 기록 없음, 유지보수용 상시 연결 |

## 관련 문서

- 이전: [Wireless & Mobile Network Security](wireless-security.md)
- 다음: [Network Attacks](network-attacks.md)
- 영역 나누기 설계: [Network Segmentation](../security-architecture/network-segmentation.md)
- 평면 개념: [Network Security Fundamentals](network-security-fundamentals.md)
- 클라우드 네트워크: [Cloud Security](../../cloud-security/README.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *IEEE 802.1Q*, *RFC 3032*, *RFC 4364* | VLAN, MPLS 레이블, MPLS 기반 VPN과 VRF |
| *RFC 7348*, *RFC 8926*, *RFC 7432*, *RFC 8365* | 오버레이 캡슐화와 EVPN |
| *RFC 2827* (*BCP 38*), *RFC 6811*, *NIST SP 800-189* | Ingress 위조 주소 필터링, 경로 출발지 검증 |
| *RFC 5517* | 사설 VLAN |
| *RFC 7143* | iSCSI |
| *ETSI GS NFV 002* | NFV 구성 요소 |
| *NIST SP 800-125B*, *NIST SP 800-215* | 가상 네트워크 구성, 현대 기업망 |

- 질문 표, 물리·소프트웨어 네트워크 비교 표, 분리 강도 표, 물리 분리 표, 논리 분리 기술 표, 오버레이 그림·표, SDN 그림·공격 지점 표, SD-WAN 표, NFV 표, VPC 표, CDN 표, 엣지 그림·방향별 표, 융합 프로토콜 표, 실수 표, 캡슐화 비교 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
