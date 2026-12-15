# Network Security Fundamentals

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), BCP=IETF 모범 관행 문서(Best Current Practice), ISO/IEC=국제표준화기구/국제전기기술위원회, 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

네트워크 보안의 기초는 **데이터가 어떤 계층을 거쳐 포장되고, 어떤 주소와 방식으로 전달되며, 어떤 장비 기능이 그 흐름을 만들고 바꾸는지**를 아는 것이다.
공격과 방어는 모두 이 구조 위에서 일어난다. 공격자는 계층마다 다른 약점을 노리고, 방어자는 흐름이 지나는 지점에서 보고 막는다. 구조를 모르면 "무엇을 막았는가"는 말할 수 있어도 "무엇이 아직 열려 있는가"는 답하기 어렵다.

택배에 비유할 수 있다. 물건(데이터)은 상자에 담기고, 상자에는 받는 사람 이름(포트), 주소(IP 주소), 다음 물류 거점(링크 주소)이 차례로 붙는다. 운송 중에 각 거점은 자기에게 필요한 표지만 본다. 보안도 마찬가지로 **누가 어느 표지를 보고, 어느 표지를 위조할 수 있는가**를 따진다.

| 질문 | 이 문서에서 |
|------|-----------|
| 계층 모델은 왜 필요한가? | [2.1 계층 모델로 보는 이유](#21-계층-모델로-보는-이유) |
| 데이터는 어떻게 포장되어 가는가? | [2.2 캡슐화(Encapsulation)](#22-캡슐화) |
| OSI와 TCP/IP 모델은 어떻게 다른가? | [3.1 OSI 모델과 TCP/IP 모델](#31-osi-모델과-tcpip-모델) |
| IPv4와 IPv6, 전달 방식의 차이는? | [3.2 IPv4와 IPv6](#32-ipv4와-ipv6), [3.3 전달 방식](#33-전달-방식) |
| IPv6를 쓰면 보안에서 무엇이 달라지는가? | [3.4 IPv6 도입 시의 보안 차이](#34-ipv6-도입-시의-보안-차이) |
| 이름 해석(Name Resolution)·주소 배정·시간 같은 서비스는? | [3.5 공통 서비스](#35-공통-서비스) |
| 장비 안의 기능은 어떻게 나뉘는가? | [3.6 데이터·제어·관리 평면](#36-데이터제어관리-평면) |
| 트래픽 방향은 어떻게 구분하는가? | [3.7 트래픽 흐름](#37-트래픽-흐름) |
| 대역폭·지연 같은 성능 지표는 보안과 어떤 관계인가? | [3.8 성능 지표](#38-성능-지표) |

- 네트워크를 신뢰 수준별 영역으로 나누는 설계는 [Network Segmentation](../security-architecture/network-segmentation.md)에, 계층별 보안 프로토콜은 [Secure Network Protocols](secure-network-protocols.md)에 있다. 이 문서는 그 바탕이 되는 구조와 용어를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 계층 모델로 보는 이유

네트워크 통신은 하나의 프로그램이 아니라 **여러 기능이 쌓인 묶음**이다. 전기 신호를 보내는 일, 옆 장비에 프레임을 넘기는 일, 먼 목적지까지 경로를 찾는 일, 빠진 데이터를 다시 보내는 일, 애플리케이션의 요청을 해석하는 일이 서로 다른 계층에서 이루어진다.

| 보안에서 계층 모델이 쓰이는 곳 | 예 |
|-------------------------------|----|
| 위협을 위치로 나누기 | ARP(Address Resolution Protocol) 스푸핑은 같은 링크 안, IP 주소 위조는 인터넷 계층, DNS(Domain Name System) 응답 위조는 애플리케이션 계층의 문제 |
| 통제가 보는 범위 알기 | 패킷 필터(Packet Filter)는 주소·포트까지만 보고, 애플리케이션 계층 검사 장비는 요청 내용까지 본다 |
| 보호가 끝나는 지점 찾기 | 링크 암호화(Link Encryption)는 다음 장비까지만 보호하고, 애플리케이션 계층 암호화는 종단 사이(End-to-End)를 보호한다 |
| 로그와 증거 고르기 | 흐름 기록(Flow Log)은 누가 누구와 통신했는지, 애플리케이션 로그는 무엇을 요청했는지를 남긴다 |

- 계층 모델은 설명과 설계를 위한 도구다. 실제 프로토콜이 모델의 경계에 정확히 맞지는 않으며, 한 프로토콜이 여러 계층의 성격을 함께 갖기도 한다.

### 2.2 캡슐화

보내는 쪽에서는 위 계층의 데이터에 아래 계층이 **자기 헤더를 붙여 감싸고**, 받는 쪽에서는 역순으로 벗긴다. 이것을 캡슐화(Encapsulation)라 한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    A["애플리케이션 데이터<br>예: HTTP 요청"] --- N1(["전송 헤더 추가<br>포트 번호"]) --> B["세그먼트·데이터그램"]
    B --- N2(["IP 헤더 추가<br>출발지·목적지 주소"]) --> C["패킷"]
    C --- N3(["링크 헤더 추가<br>다음 장비 주소"]) --> D["프레임"]
    D --> E["매체로 전송<br>전기·빛·전파"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N1,N2,N3 aux
```

텍스트 설명: 애플리케이션 데이터에 전송 계층이 포트 번호를 담은 헤더를 붙이고, 인터넷 계층이 출발지·목적지 IP 주소를 담은 헤더를 붙이며, 링크 계층이 다음 장비의 주소를 담은 헤더를 붙여 매체로 내보낸다. 받는 쪽은 아래에서부터 헤더를 하나씩 벗긴다.

보안에서 캡슐화가 중요한 이유는 세 가지다.

- **장비는 자기 계층의 헤더를 주로 본다.** 스위치는 링크 주소를, 라우터는 IP 주소를 보고 전달한다. 위 계층의 내용은 별도 검사 기능이 없으면 보지 않는다.
- **헤더는 기본적으로 보낸 쪽이 쓴 값이다.** 출발지 주소·포트 같은 값은 보낸 쪽이 적어 넣는 것이므로, 별도 검증이 없으면 위조할 수 있다.
- **감싼 것을 다시 감쌀 수 있다.** VPN(Virtual Private Network)·오버레이 네트워크처럼 패킷 전체를 다른 패킷 안에 넣는 터널은 바깥 장비가 안쪽 내용을 보지 못하게 만든다. 보호 수단이 되기도 하고, 통제를 우회하는 통로가 되기도 한다.

## 3. 상세 (Details)

### 3.1 OSI 모델과 TCP/IP 모델

OSI(Open Systems Interconnection) 참조 모델(Reference Model)은 통신 기능을 7계층으로 나눈 개념 모델이고, TCP/IP(Transmission Control Protocol/Internet Protocol) 모델은 인터넷 프로토콜 묶음(Internet Protocol Suite)을 기준으로 4계층(링크·인터넷·전송·애플리케이션)으로 나눈 모델이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph OSI["OSI 7계층"]
        O7["7 응용"] --- O6["6 표현"] --- O5["5 세션"] --- O4["4 전송"] --- O3["3 네트워크"] --- O2["2 데이터 링크"] --- O1["1 물리"]
    end
    subgraph TCP["TCP/IP 4계층"]
        T4["애플리케이션"] --- T3["전송"] --- T2["인터넷"] --- T1["링크<br>네트워크 접근"]
    end
    O5 -.- T4
    O4 -.- T3
    O3 -.- T2
    O2 -.- T1
```

텍스트 설명: OSI의 응용·표현·세션 계층은 대체로 TCP/IP의 애플리케이션 계층에, 전송은 전송에, 네트워크는 인터넷에, 데이터 링크와 물리는 링크(네트워크 접근) 계층에 대응한다. 대응은 대략적인 것이며 모든 프로토콜이 한 칸에 정확히 들어가지는 않는다.

| 구분 | OSI 모델 | TCP/IP 모델 |
|------|----------|-------------|
| 성격 | 통신 기능을 나눠 설명하는 참조 모델 | 실제 인터넷 프로토콜 묶음을 기준으로 한 모델 |
| 쓰이는 곳 | 장비·기능의 위치를 말할 때 공통 용어("L2 스위치", "L7 검사") | 프로토콜의 구조와 동작을 설명할 때 |
| 보안 문서에서 | 통제가 보는 범위를 계층 번호로 표현 | 위협과 보호 수단을 실제 프로토콜에 연결 |

- 실무에서는 두 모델을 섞어 쓴다. "L2 공격"은 OSI 2계층(데이터 링크)을, "애플리케이션 계층"은 TCP/IP 기준으로 말하는 경우가 많다. 문서와 대화에서 어느 모델 기준인지 맞춰 두면 오해가 줄어든다.
- 모델별 대표 프로토콜과 데이터 단위(Protocol Data Unit)는 [5.1 계층별 대표 프로토콜과 데이터 단위](#51-계층별-대표-프로토콜과-데이터-단위)에 있다.

### 3.2 IPv4와 IPv6

IP(Internet Protocol)는 출발지와 목적지 주소를 붙여 패킷을 여러 네트워크 너머로 전달하는 프로토콜이다. 현재 IPv4(Internet Protocol version 4)와 IPv6(Internet Protocol version 6)가 함께 쓰인다.

| 구분 | IPv4 | IPv6 |
|------|------|------|
| 주소 길이 | 32비트 | 128비트 |
| 주소 부족 대응 | 사설 주소(Private Address)와 NAT(Network Address Translation)로 여러 장비가 공인 주소(Public Address)를 나눠 씀 | 주소 공간이 커서 장비마다 전역 주소(Global Address)를 줄 수 있음 |
| 같은 링크의 주소 확인(Address Resolution) | ARP | NDP(Neighbor Discovery Protocol), ICMPv6(Internet Control Message Protocol for IPv6) 메시지를 사용 |
| 주소 자동 설정 | 주로 DHCP(Dynamic Host Configuration Protocol) | 라우터 광고(Router Advertisement)를 이용한 자동 설정(SLAAC:Stateless Address Autoconfiguration) 또는 DHCPv6. 환경에 따라 함께 쓰며, 기본 라우터 정보는 DHCPv6가 아니라 라우터 광고로 전달된다 |
| 전달 방식 | Unicast·Broadcast·Multicast (Anycast는 라우팅으로 구현) | Unicast·Multicast·Anycast (Broadcast 없음) |

- NAT는 주소와 포트를 바꾸는 기능이지 그 자체가 보안 통제(Security Control)는 아니다. 장비의 매핑·필터링 동작에 따라 외부에서 먼저 시작한 연결이 제한되는 부수 효과는 있지만, 안쪽에서 시작한 악성 통신과 허용된 포트 전달(Port Forwarding)을 통한 공격은 막지 않는다. 필요한 차단은 방화벽(Firewall) 정책으로 명시한다.
- 주소 형식과 특수 주소 범위는 [5.2 주소 범위와 특수 주소](#52-주소-범위와-특수-주소)에 있다.

### 3.3 전달 방식

| 방식 | 의미 | 쓰이는 곳 | 보안에서 볼 점 |
|------|------|-----------|---------------|
| Unicast | 한 출발지에서 한 목적지로 | 대부분의 통신 | 출발지 주소 위조(IP Spoofing), 경로 가로채기(Route Hijacking) |
| Broadcast | 같은 네트워크(브로드캐스트 영역(Broadcast Domain))의 모든 장비로 | IPv4의 ARP 요청, DHCP 발견(DHCP Discover) | 같은 영역의 모든 장비가 듣는다. 위조 응답, 폭주 시 영역 전체의 성능 저하. 영역이 클수록 영향이 커진다 |
| Multicast | 가입한 장비 묶음으로 | 영상 배포, 라우팅 프로토콜, IPv6 이웃 탐색 | 가입 범위를 넘는 전달, 위조된 라우팅·이웃 탐색 메시지 |
| Anycast | 같은 주소를 여러 곳에 두고, 라우팅상 가까운 한 곳으로 | DNS 서버, CDN(Content Delivery Network) | 라우팅에 따라 트래픽이 여러 거점으로 나뉘어 한 거점의 부하를 줄이고 서비스 거부(DoS:Denial of Service) 공격의 흡수 능력을 높일 수 있다. 다만 효과는 공격 규모와 경로 구조에 따라 달라지고, 공격 패킷을 걸러 내지는 않는다. 경로 정보가 위조되면 엉뚱한 거점으로 갈 수 있다 |

- 브로드캐스트 영역을 작게 나누는 일(VLAN:Virtual Local Area Network 분리 등)은 성능과 보안 모두에 도움이 된다. 구현 기술은 [Network Virtualization & Edge](network-virtualization-edge.md)에서 다룬다.
- Broadcast를 악용한 증폭형 서비스 거부 공격(Amplification Attack)처럼, 전달 방식 자체가 공격에 쓰이기도 한다. 공격 유형은 [Network Attacks](network-attacks.md)에 있다.

### 3.4 IPv6 도입 시의 보안 차이

IPv6는 IPv4의 단순한 주소 확장이 아니다. 같은 보안 목표라도 **다른 프로토콜과 기본 동작 위에서** 지켜야 한다.

| 항목 | 차이 | 대응 |
|------|------|------|
| 숨은 IPv6 | 운영체제가 기본으로 IPv6를 켜는 경우가 많아, IPv4만 관리한다고 생각한 망에서도 IPv6 통신이 일어날 수 있다 | IPv6를 쓰지 않더라도 존재 여부를 확인하고, 쓰는 경우 IPv4와 같은 수준의 정책·로그를 적용 |
| 이웃 탐색 | ARP 대신 NDP를 쓰며, 위조된 라우터 광고로 단말의 기본 경로(Default Route)를 바꿀 수 있다 | 스위치의 라우터 광고 보호 기능(RA Guard), 이웃 탐색 감시 |
| ICMPv6 | 이웃 탐색과 경로 MTU(Maximum Transmission Unit) 확인 등 기본 동작에 필요해 전부 막을 수 없다 | 필요한 메시지 유형만 허용하는 선별 필터링 |
| 전역 주소 | NAT 없이 장비마다 전역 주소를 가질 수 있다 | "NAT 뒤라서 안 보인다"는 가정 대신 방화벽의 기본 차단 정책(Default Deny Policy) |
| 터널 | IPv6 패킷을 IPv4 패킷 안에 넣어 보내는 전환 기술(6to4·Teredo 같은 자동 터널(Automatic Tunneling) 등)을 쓰면, IPv4 경계 장비가 터널 안의 IPv6 통신을 검사하지 못할 때 기존 정책을 우회하는 통로가 될 수 있다 | 쓰지 않는 전환 터널 차단, 허용한 터널만 통제 지점에서 검사 |
| 주소 추적 | 주소가 많고 자주 바뀌어(임시 주소(Temporary Address) 등) 주소만으로 장비를 식별하기 어렵다 | 주소-장비 대응 기록, 로그에 IPv6 주소 처리 확인 |
| 이중 스택(Dual Stack) | IPv4와 IPv6를 함께 쓰면 정책·장비·로그가 두 벌이 된다 | 두 프로토콜의 정책 일치 점검 |

- IPv6를 쓴다고 통신이 자동으로 암호화되지는 않는다. *RFC 8504*는 IPv6 노드의 IPsec(Internet Protocol Security) 구조 지원을 권고(SHOULD) 수준으로 둔다. 지원하는 것과 실제로 적용하는 것은 별개이며, 보안 정책(Security Policy)·키 관리(Key Management)·적용 설정을 따로 구성해야 한다.
- 대부분의 플랫폼이 IPv6를 기본으로 켜기 때문에 IPv4 전용이라고 생각한 망에서도 IPv6 보안 문제가 생길 수 있다는 점은 *RFC 8504*도 지적한다. 도입 지침은 *NIST SP 800-119*에 있다.

### 3.5 공통 서비스

거의 모든 통신이 의존하는 서비스는 **잘못되면 모든 흐름이 함께 잘못된다.** 그래서 공격자가 먼저 노리는 곳이기도 하다.

| 서비스 | 역할 | 잘못되면 | 보호 방향 |
|--------|------|----------|-----------|
| DNS | 이름을 주소로 바꿈 | 위조된 응답으로 사용자를 가짜 서버로 보냄, 내부 이름 정보 노출, 외부로 데이터를 몰래 내보내는 통로 | 응답 검증, 암호화 DNS(Encrypted DNS), 내부·외부 이름 해석 분리, DNS 로그 |
| DHCP | 주소·기본 게이트웨이(Default Gateway)·DNS 서버를 배정 (IPv6에서는 기본 라우터 정보를 라우터 광고가 전달) | 가짜 DHCP 서버(Rogue DHCP Server)가 공격자를 게이트웨이·DNS로 지정 | 스위치의 DHCP 감시(DHCP Snooping) 기능으로 허용된 포트의 서버만 응답. 프로토콜이 아니라 스위치 제조사가 구현하는 기능 |
| 시간 동기화 (NTP:Network Time Protocol) | 장비의 시각을 맞춤 | 로그 시각이 어긋나 사고 분석이 어려워지고, 시각에 의존하는 인증서·토큰 검증이 틀어짐 | 신뢰할 수 있는 시간원(Time Source), 인증된 시간 동기화 |
| 주소 확인 (ARP·NDP) | IP 주소에 대응하는 링크 주소를 찾음 | 위조 응답으로 중간에서 통신을 가로챔 | 스위치 보호 기능(ARP 검사, 포트별 출발지 주소 확인 등 제조사 구현 기능), 감시 |

- 각 서비스의 보안 프로토콜은 [Secure Network Protocols](secure-network-protocols.md), 공격은 [Network Attacks](network-attacks.md)에 있다.
- 공통 서비스는 영역 사이를 넘나드는 통로가 되기 쉬워 흐름 목록에 넣고 통제한다([Network Segmentation 3.1 영역 나누기](../security-architecture/network-segmentation.md#31-영역-나누기)).

### 3.6 데이터·제어·관리 평면

네트워크 장비 안의 기능은 세 평면(Plane)으로 나눠 본다.

| 평면 | 하는 일 | 예 | 침해되면 |
|------|---------|----|----------|
| 데이터 평면 (Data Plane) | 사용자 트래픽을 실제로 전달 | 패킷 전달, 필터링, 주소 변환(Address Translation) | 트래픽이 막히거나 엉뚱한 곳으로 간다 |
| 제어 평면 (Control Plane) | 트래픽을 어디로 보낼지 결정 | 라우팅 프로토콜, 이웃 탐색, 스위치 간 경로 계산 | 경로가 바뀌어 대규모 가로채기·서비스 거부가 가능하다 |
| 관리 평면 (Management Plane) | 장비를 설정·감시 | 원격 접속, 관리 API(Application Programming Interface), 장비 상태 수집, 설정 백업 | 공격자가 장비 설정 전체를 바꿀 수 있다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    A["관리자·관리 시스템"] --- N1(["설정 변경·감시"]) --> M["관리 평면"]
    M --> C["제어 평면<br>경로 결정"]
    R["이웃 장비"] --- N2(["경로 정보 교환"]) --> C
    C --> D["데이터 평면<br>패킷 전달"]
    U["사용자 트래픽"] --> D
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N1,N2 aux
```

텍스트 설명: 관리자는 관리 평면을 통해 장비 설정을 바꾸고, 제어 평면은 이웃 장비와 경로 정보를 주고받아 경로를 정하며, 데이터 평면은 그 결정에 따라 사용자 트래픽을 전달한다. 위 평면이 침해될수록 영향 범위가 넓다.

- 세 평면은 서로 의존하며, 어느 평면의 침해든 네트워크 전체에 영향을 줄 수 있다. 영향의 크기는 침해된 기능, 권한 수준, 공격 범위, 복구 가능성에 따라 달라진다. 관리 평면은 별도 경로로 분리하고([Network Segmentation 3.5 관리망 분리](../security-architecture/network-segmentation.md#35-관리망-분리)), 제어 평면은 인증된 이웃과만 경로 정보를 주고받으며, 장비가 제어 평면으로 올라오는 트래픽의 양을 제한한다. 라우터 제어 평면 보호(Control Plane Protection) 권고는 *RFC 6192*(Informational)에 있다.
- 같은 구분이 소프트웨어 정의 네트워크(Software-Defined Networking)와 5G에도 쓰인다. 소프트웨어 정의 네트워크는 제어 평면을 중앙 컨트롤러로 모으고([Network Virtualization & Edge](network-virtualization-edge.md)), 5G 코어는 사용자 평면 기능 UPF(User Plane Function)가 패킷 전달·QoS(Quality of Service) 처리·사용량 보고를, 세션 관리 기능 SMF(Session Management Function)가 세션 설정·변경·해제와 UPF 제어를 맡도록 나눈다.

### 3.7 트래픽 흐름

| 흐름 | 의미 | 예 | 보안에서 볼 점 |
|------|------|----|---------------|
| North-South | 경계 안팎을 오가는 흐름 | 인터넷 사용자 → 웹 서버, 내부 단말 → 외부 서비스 | 전통적으로 외곽 방화벽·프록시가 집중적으로 본다 |
| East-West | 경계 안쪽, 시스템과 시스템 사이 흐름 | 웹 서버 → DB, 서비스 → 서비스, 단말 → 파일 서버 | 침입 후 내부 이동(Lateral Movement)이 이 흐름을 탄다. 양이 많고 외곽 장비를 지나지 않아 놓치기 쉽다 |

- 클라우드와 마이크로서비스 환경에서는 East-West 흐름이 크게 늘어난다. 그래서 외곽 통제만으로는 부족하고, 워크로드 단위 통제와 내부 흐름 관찰이 필요하다. 통제 설계는 [Network Segmentation 3.4 East-West 트래픽 통제](../security-architecture/network-segmentation.md#34-east-west-트래픽-통제)에 있다.
- 바깥으로 나가는 흐름(Egress)도 North-South의 일부다. 들어오는 흐름만 엄격하고 나가는 흐름을 모두 허용하면, 악성코드의 외부 통신과 데이터 유출(Data Exfiltration)이 막히지 않는다.

### 3.8 성능 지표

성능 지표는 운영 지표이면서 보안 신호다. **평소 값을 알아야 공격으로 인한 변화를 알아챌 수 있다.**

| 지표 | 의미 | 보안과의 관계 |
|------|------|---------------|
| 대역폭 (Bandwidth) | 네트워크 성능에서는 링크의 전송 용량(bps). 무선 통신에서는 채널이 쓰는 주파수 폭(Hz)을 뜻하기도 해, 두 의미를 구분한다 | 서비스 거부 공격은 대역폭을 채우는 방식으로 일어나기도 한다. 방어 장비와 회선 용량 계획의 기준 |
| 처리량 (Throughput) | 실제로 전달된 데이터 양 | 평소보다 큰 외부 전송은 유출 신호일 수 있다. 검사 장비가 처리량의 병목이 될 수 있다 |
| 지연 (Latency) | 데이터가 출발지에서 목적지까지 가는 데 걸린 시간 | 경로가 갑자기 길어지면 경로 가로채기 신호일 수 있다. 직렬 배치한 검사 장비와 암호화는 지연을 늘린다 |
| 지터 (Jitter) | 패킷 지연 시간의 변동. 연속 패킷 간 지연 차이나 통계값 등 측정 방법이 여러 가지다 | 음성·영상 품질에 직접 영향. 서비스 거부 공격의 초기 증상으로 나타나기도 한다 |
| 패킷 손실 (Packet Loss) | 전달되지 못한 패킷의 비율 | 혼잡·장애·공격의 공통 증상. 재전송으로 처리량이 더 떨어진다 |
| 신호 대 잡음비 (SNR:Signal-to-Noise Ratio) | 수신 신호 전력과 잡음 전력의 비(dB) | 무선 구간에서 낮아지면 전송 속도와 안정성이 떨어진다. 고의적인 전파 방해(재밍)는 간섭 신호를 더해 수신기의 SINR(Signal-to-Interference-plus-Noise Ratio, 신호 대 간섭·잡음비)을 낮추는 공격이다 |

- 같은 증상(지연 증가, 손실 증가)이 장애일 수도 공격일 수도 있다. 그래서 성능 감시와 보안 감시의 정보를 함께 본다. 운영 방법은 [Network Monitoring & Operations](network-monitoring-operations.md)에서 다룬다.
- 보안 장비를 넣을 때는 장비의 처리 용량이 회선 용량과 맞는지 확인한다. 검사 장비가 감당하지 못할 때 트래픽을 그대로 통과시킬지(fail-open) 막을지(fail-closed)도 미리 정한다.

### 3.9 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web | 부하 분산기(Load Balancer)·프록시 뒤에서 실제 출발지 주소 확인, Anycast 기반 CDN과 DNS, 애플리케이션 계층 검사의 위치 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 가상 네트워크의 North-South·East-West 흐름, 사업자가 운영하는 물리·제어 평면과 고객이 구성하는 가상 네트워크, 흐름 로그 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 사용자 평면과 제어 평면의 분리, 무선·전송·코어 구간마다 다른 프로토콜 계층, 운영관리망 분리 → [5G Security](../../5g-security/README.md) |
| AI | 학습·추론(Inference) 클러스터 내부의 대용량 East-West 흐름, 모델 서빙 엔드포인트로 들어오는 North-South 흐름, 외부 모델 API로 나가는 흐름 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

네트워크 구조를 잘못 이해하면 **막았다고 생각한 곳이 열려 있다.**

| 실수 | 결과 | 대응 |
|------|------|------|
| 출발지 주소를 신원(Identity)처럼 믿음 | 위조 주소나 같은 주소를 쓰는 다른 장비의 요청을 허용 | 주소는 위치 정보로만 쓰고 인증은 별도로. 진입 지점에서 위조 주소 필터링(Anti-spoofing Filtering) |
| "NAT 뒤라 안전하다" | 안쪽에서 시작한 연결, 포트 전달, IPv6 전역 주소로 들어오는 공격을 놓침 | 방화벽의 기본 차단 정책을 IPv4·IPv6 모두에 명시 |
| IPv6를 쓰지 않는다고 가정 | 기본으로 켜진 IPv6로 정책·로그 밖의 통신이 생김 | IPv6 존재 확인, 쓰지 않으면 비활성화하거나 같은 수준으로 통제 |
| ICMP·ICMPv6를 일괄 차단 | 경로 MTU 확인(Path MTU Discovery) 실패로 통신이 끊기고, IPv6 이웃 탐색이 동작하지 않음 | 필요한 메시지 유형만 선별 허용 |
| 큰 브로드캐스트 영역 | 위조 응답·폭주의 영향이 영역 전체로 번짐 | 영역을 작게 나누고 스위치 보호 기능 사용 |
| 공통 서비스를 흐름 목록에서 뺌 | DNS·DHCP·NTP가 위조·우회·유출 통로가 됨 | 허용된 서버만 응답하게 하고, 사용 흐름을 통제·기록 |
| 관리 평면을 사용자망에서 접근 가능하게 둠 | 장비 하나의 관리 계정 탈취(Account Takeover)로 망 전체 설정이 바뀜 | 관리망 분리, 관리 접근 인증 강화, 변경 기록 |
| 외곽(North-South)만 감시 | 침입 후 내부 이동(East-West)이 보이지 않음 | 내부 흐름 기록과 워크로드 단위 통제 |
| 나가는 흐름 전체 허용 | 악성코드 외부 통신과 데이터 유출이 그대로 나감 | 목적지·프로토콜별 Egress 정책, 외부 전송량 감시 |
| 성능 기준선(Baseline) 없음 | 서비스 거부·유출·경로 이상을 장애로만 보고 넘어감 | 평소 지표를 기록해 이상 변화를 경보로 |
| 터널을 통제 지점에서 검사하지 않음 | 캡슐화된 트래픽이 경계 통제를 우회 | 허용한 터널만 쓰고, 끝점에서 검사·기록 |

- 계층 하나의 보호만으로는 충분하지 않다. 링크 암호화는 다음 장비까지만, 터널 암호화는 터널 끝점까지만 보호한다. **각 보호가 어디서 끝나고 그 뒤 구간을 누가 보호하는가**를 확인한다.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 계층별 대표 프로토콜과 데이터 단위

| OSI 계층 | TCP/IP 계층 | 데이터 단위 | 대표 프로토콜·기술 | 주소·식별자 |
|----------|-------------|-------------|--------------------|-------------|
| 7 응용 · 6 표현 · 5 세션 | 애플리케이션 | 메시지·데이터 | HTTP(Hypertext Transfer Protocol), DNS, SMTP(Simple Mail Transfer Protocol), SSH(Secure Shell), TLS(Transport Layer Security, 위치는 아래 설명) | 이름, URL(Uniform Resource Locator) |
| 4 전송 | 전송 | 세그먼트(TCP)·데이터그램(UDP:User Datagram Protocol) | TCP, UDP, QUIC(UDP 위에서 동작) | 포트 번호 |
| 3 네트워크 | 인터넷 | 패킷 | IPv4, IPv6, ICMP(Internet Control Message Protocol), IPsec | IP 주소 |
| 2 데이터 링크 | 링크 | 프레임 | 이더넷, 무선 LAN(Local Area Network), ARP(위치에 대한 견해가 갈림) | MAC(Media Access Control) 주소 |
| 1 물리 | 링크 | 비트·신호 | 구리선, 광섬유, 전파 | — |

- TCP/IP 모델의 계층 구성은 *RFC 1122*가 인터넷 호스트의 요구사항을 설명하며 쓰는 링크·인터넷·전송·애플리케이션 구분을 따른다. OSI 참조 모델은 *ISO/IEC 7498-1*이다.
- TLS는 TCP 위에서 애플리케이션 통신을 보호하므로 4계층 모델에서는 애플리케이션 쪽에 두는 경우가 많다. QUIC은 UDP 위에서 스트림 다중화(Stream Multiplexing)·흐름 제어(Flow Control)·연결 마이그레이션(Connection Migration) 같은 전송 기능을 제공하고, TLS 1.3 핸드셰이크를 통합해 키를 설정한다. TCP 위 TLS처럼 TLS 레코드 계층을 그대로 쓰는 구조는 아니다. ARP처럼 계층 경계에 걸친 프로토콜은 자료마다 위치를 다르게 적는다. 계층 번호로 정확한 분류를 단정하지 않는다.

### 5.2 주소 범위와 특수 주소

| 구분 | 범위 | 정의 문서 | 점검에서 볼 점 |
|------|------|-----------|---------------|
| IPv4 사설 주소 | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | *RFC 1918* (*BCP 5*) | 인터넷 쪽에서 이 출발지로 들어오는 패킷은 위조로 보고 차단 |
| IPv6 링크 로컬(Link-Local) | `fe80::/10` | *RFC 4291* | 같은 링크 안에서만 쓰이며, 이웃 탐색에 쓰인다 |
| IPv6 고유 로컬(Unique Local) | `fc00::/7` | *RFC 4193* | IPv4 사설 주소와 비슷한 용도. 외부로 라우팅하지 않음 |
| IPv6 멀티캐스트 | `ff00::/8` | *RFC 4291* | IPv6에서 Broadcast 역할을 대신하는 전달 |
| 문서 예시용 IPv6(IPv6 Documentation Prefix) | `2001:db8::/32` | *RFC 3849* | 실제 망에서 보이면 설정 오류 |

- 위조 출발지 주소 필터링의 기준은 *BCP 38* (*RFC 2827*)이다. 상위 망(예: 인터넷 사업자)이 고객 망에서 들어오는 패킷의 출발지가 고객에게 할당된 주소인지 확인하는 진입 필터링(Ingress Filtering)이며, 고객 망 쪽에서 보면 밖으로 나가는 패킷의 필터링(Egress Filtering)과 같은 동작이다. 이렇게 하면 자기 망이 위조 공격의 출발지가 되는 것을 줄인다.
- 여러 사업자에 연결된 멀티홈 망(Multihomed Network)에서는 출발지 주소 한 범위만 허용하면 정상 트래픽이 막힐 수 있다. 이 환경의 고려사항은 *BCP 84* (*RFC 3704*, *RFC 8704*)에 있다.

### 5.3 IPv6 이웃 탐색 메시지

*RFC 4861*은 이웃 탐색에 다섯 가지 ICMPv6 메시지를 쓴다.

| 메시지 | ICMPv6 유형 | 하는 일 | 위조되면 |
|--------|:---:|---------|----------|
| Router Solicitation | 133 | 단말이 라우터를 찾음 | — |
| Router Advertisement | 134 | 라우터가 접두사(Prefix)·기본 경로·설정 방식을 알림 | 단말의 기본 게이트웨이를 공격자로 바꿈, 악성 접두사나 DNS 관련 설정 정보를 퍼뜨림 |
| Neighbor Solicitation | 135 | 이웃의 링크 주소 확인, 주소 중복 확인(DAD:Duplicate Address Detection) | 이웃 캐시(Neighbor Cache)를 교란할 수 있다 |
| Neighbor Advertisement | 136 | 자기 링크 주소를 알림, 주소 중복 확인에 응답 | 이웃 캐시를 조작해 트래픽을 공격자로 유도(ARP 스푸핑과 같은 가로채기). 주소 중복 확인 중 위조 응답을 보내면 실제 중복이 없어도 주소를 쓸 수 없게 만들어 주소 설정을 막음 |
| Redirect | 137 | 더 나은 다음 경로를 알림 | 트래픽을 공격자 쪽으로 돌림 |

- 스위치 같은 2계층 장비가 허용된 포트에서 온 라우터 광고만 전달하는 RA-Guard는 *RFC 6105*(Informational)가 설명하고, IPv6 확장 헤더(Extension Header)를 이용한 우회 문제와 구현 보완은 이를 업데이트한 *RFC 7113*이 다룬다. RA-Guard는 통신이 그 장비를 지날 때만 동작하며, 터널로 운반된 IPv6 트래픽은 따로 고려해야 한다. 방화벽에서 ICMPv6를 선별 허용하는 권고는 *RFC 4890*(Informational)에 있다.

### 5.4 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 망 구성 이해 | 계층·영역·주요 흐름이 담긴 최신 망 구성도, 공통 서비스 위치 | 구성도가 실제와 다름, IPv6·터널 누락 |
| IPv6 | IPv6 사용 여부 조사 결과, IPv4와 대응하는 IPv6 방화벽 정책, IPv6 로그 수집 | IPv4 정책만 있음 |
| 위조 주소 필터링 | 진입·진출 지점의 출발지 주소 필터 설정 | 외부에서 사설 주소 출발지 허용 |
| 공통 서비스 | 허용된 DNS·DHCP·NTP 서버 목록과 그 외 응답 차단 설정 | 아무 서버나 응답 가능 |
| 평면 분리 | 관리 접근 경로·허용 출발지, 제어 평면 보호 설정, 라우팅 이웃 인증 | 사용자망에서 관리 접근 가능 |
| 흐름 가시성 | North-South와 East-West 흐름 기록의 범위 | 외곽만 기록 |
| Egress 정책 | 영역별로 허용된 외부 목적지·프로토콜 | 나가는 흐름 전체 허용 |
| 성능 기준선 | 주요 링크의 평소 지표와 경보 기준, 검사 장비의 처리 용량과 장애 시 동작 | 기준선 없음, 장애 시 동작 미정 |

## 관련 문서

- 다음: [Secure Network Protocols](secure-network-protocols.md)
- 영역 분리 설계: [Network Segmentation](../security-architecture/network-segmentation.md)
- 네트워크 위치만으로 신뢰하지 않는 설계: [Zero Trust](../security-architecture/zero-trust.md)
- TLS의 동작: [TLS Overview](../cryptography/tls-overview.md)
- 로그 시각과 로그 수집: [Security Logging](../security-operations/security-logging.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *ISO/IEC 7498-1* | OSI 참조 모델의 7계층 |
| *RFC 1122* | TCP/IP 모델의 계층 구분 |
| *RFC 791*, *RFC 8200* | IPv4·IPv6 |
| *RFC 4291* | IPv6 주소 구조, 전달 방식(Unicast·Multicast·Anycast), 링크 로컬·멀티캐스트 주소 |
| *RFC 4861*, *RFC 4862*, *RFC 8415* | IPv6 이웃 탐색, 주소 자동 설정과 주소 중복 확인, DHCPv6 |
| *RFC 8504* | IPv6 노드 요구사항(IPsec 지원은 SHOULD, 기본 활성화된 IPv6의 보안 영향) |
| *RFC 3022* | NAT의 주소 변환 |
| *RFC 1918* (*BCP 5*), *RFC 4193*, *RFC 3849* | 사설·고유 로컬·문서 예시 주소 |
| *BCP 38* (*RFC 2827*), *BCP 84* (*RFC 3704*, *RFC 8704*) | 위조 출발지 주소 필터링, 멀티홈 망의 고려사항 |
| *RFC 6105*, *RFC 7113*, *RFC 4890* | 라우터 광고 보호와 우회 보완, ICMPv6 선별 필터링 |
| *RFC 6192* | 라우터 제어 평면 보호 |
| *RFC 9000*, *RFC 9001* | QUIC과 TLS 1.3 통합 |
| *3GPP TS 23.501* | 5G 코어의 사용자 평면과 세션 관리 기능 |
| *NIST SP 800-119* | IPv6 도입 보안 지침 |
| *NIST SP 800-215* | 현대 기업망의 흐름과 경계 변화 |

- 질문 표, 계층 모델 활용 표, 캡슐화 그림, 두 모델 비교 그림·표, 전달 방식 표, IPv6 보안 차이 표, 공통 서비스 표, 평면 표·그림, 트래픽 흐름 표, 성능 지표 표, 실수 표, 점검 증거 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
