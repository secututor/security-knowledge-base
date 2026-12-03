# Domain 4. Communication and Network Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, IEEE=전기전자기술자협회(Institute of Electrical and Electronics Engineers)

ISC2 CISSP 시험 Domain 4의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **네트워크를 어떤 구조로 설계하고, 그 구성요소를 어떻게 지키며, 설계에 맞는 통신 경로를 어떻게 구현하는가**를 다룬다. 계층 모델과 주소 같은 기초 위에 분리·가상화·무선 같은 설계 선택(4.1)이 놓이고, 장비·매체·단말 보호(4.2)와 원격 접속·음성·회선·제3자 연결(4.3)이 그 설계를 실제로 만든다.
지식베이스에서는 [Network Security](../../security-fundamentals/network-security/README.md)가 이 도메인 전체를 다루고, 영역 분리 설계는 [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), TLS(Transport Layer Security)의 동작 원리는 [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md), 이동통신 세부는 [5G Security](../../5g-security/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    B["4.1 기초<br>계층·주소·흐름"] --> S["4.1 설계<br>분리·가상화·엣지"]
    B --> W["4.1 무선<br>Wi-Fi·셀룰러"]
    S --> N["4.2 구성요소<br>장비·매체·NAC·단말"]
    S --> C["4.3 통신 경로<br>원격·음성·회선·제3자"]
    W --> C
    N --> O["4.1 감시·관리<br>가시성·용량·장애"]
    C --> O
```

4.1의 기초(계층 모델, IP 주소와 전달 방식, 보안 프로토콜, 장비의 평면, 트래픽 흐름)를 알아야 네트워크를 물리·논리·마이크로 단위로 나누고, 가상화·클라우드·엣지 구조를 고르며, 무선과 이동통신을 설계에 넣을 수 있다. 그 설계는 4.2의 장비·전송 매체·접속 통제·단말 보호와 4.3의 원격 접속·음성·영상·데이터 회선·제3자 연결로 구현된다. 구현된 망은 다시 4.1의 감시와 관리(가시성, 트래픽 제어, 용량, 장애 처리)로 운영된다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 4.1 Apply secure design principles in network architectures

네트워크 구조를 설계할 때 보안 원칙을 적용하는 목표이며, 이 도메인에서 범위가 가장 넓다. 계층 모델·주소·전달 방식 같은 기초에서 시작해 물리·논리 분리, 가상화와 클라우드 네트워크, 무선·이동통신, 감시와 관리까지 이어진다. 모든 세부 목표에 공통인 질문은 **각 보호가 어디서 끝나고, 그 뒤 구간은 누가 보호하는가**다.

관련 문서: [Network Security](../../security-fundamentals/network-security/README.md), [Network Security Fundamentals](../../security-fundamentals/network-security/network-security-fundamentals.md), [Secure Network Protocols](../../security-fundamentals/network-security/secure-network-protocols.md), [Wireless & Mobile Network Security](../../security-fundamentals/network-security/wireless-security.md), [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md), [Network Monitoring & Operations](../../security-fundamentals/network-security/network-monitoring-operations.md), [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md), [5G Security](../../5g-security/README.md)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 4.1.1 Open System Interconnection (OSI) and Transmission Control Protocol/Internet Protocol (TCP/IP) models | OSI는 통신 기능을 7계층으로 나눈 참조 모델이고, TCP/IP 모델은 실제 인터넷 프로토콜 묶음을 링크·인터넷·전송·애플리케이션 4계층으로 나눈다. 보안에서는 위협의 위치, 통제가 보는 범위, 보호가 끝나는 지점을 계층으로 말한다. 두 모델의 대응은 대략적이며 모든 프로토콜이 한 계층에 정확히 들어가지는 않는다 | [Network Security Fundamentals 2.1 계층 모델로 보는 이유](../../security-fundamentals/network-security/network-security-fundamentals.md#21-계층-모델로-보는-이유), [3.1 OSI 모델과 TCP/IP 모델](../../security-fundamentals/network-security/network-security-fundamentals.md#31-osi-모델과-tcpip-모델) |
| 4.1.2 Internet Protocol (IP) version 4 and 6 (IPv6) (e.g., unicast, broadcast, multicast, anycast) | IPv4는 32비트, IPv6는 128비트 주소를 쓴다. Unicast는 한 목적지로, Broadcast는 같은 영역 전체로(IPv6에는 없고 Multicast가 그 기능을 맡음), Multicast는 가입한 장비 묶음으로, Anycast는 같은 주소를 둔 여러 곳 중 라우팅상 가까운 곳으로 보낸다. IPv6는 기본으로 켜져 있는 경우가 많아 IPv4만 관리한다고 생각한 망에도 정책·로그 밖의 통신이 생길 수 있다. 주소 변환(NAT(Network Address Translation))은 주소를 바꾸는 기능이지 그 자체로 보안 통제(Security Control)가 아니며, 같은 장비에 방화벽(Firewall)이 함께 있으면 통제는 그 방화벽 정책이다 | [Network Security Fundamentals 3.2 IPv4와 IPv6](../../security-fundamentals/network-security/network-security-fundamentals.md#32-ipv4와-ipv6), [3.3 전달 방식](../../security-fundamentals/network-security/network-security-fundamentals.md#33-전달-방식), [3.4 IPv6 도입 시의 보안 차이](../../security-fundamentals/network-security/network-security-fundamentals.md#34-ipv6-도입-시의-보안-차이) |
| 4.1.3 Secure protocols (e.g., Internet Protocol Security (IPSec), Secure Shell (SSH), Secure Sockets Layer (SSL)/Transport Layer Security (TLS)) | IPsec은 IP 계층에서 패킷을 보호하는 프로토콜 묶음으로, 두 끝점이 키 교환(Key Exchange)으로 보안 연관을 맺고 전송 모드나 터널 모드로 쓴다. SSH는 원격 로그인·명령 실행·파일 전송을 암호화된 채널로 제공하며, 보안은 서버 호스트 키 확인과 사용자 키 관리(Key Management)에 달려 있다. TLS는 두 애플리케이션 끝점 사이를 보호하므로 부하 분산기(Load Balancer)·프록시에서 끝나면 그 뒤 구간은 따로 보호해야 한다. SSL 2.0·3.0은 쓰지 않으며, 후속 프로토콜인 TLS도 1.2 이상을 쓴다(1.0·1.1은 폐기) | [Secure Network Protocols 3.1 IPsec](../../security-fundamentals/network-security/secure-network-protocols.md#31-ipsec), [3.2 SSH](../../security-fundamentals/network-security/secure-network-protocols.md#32-ssh), [3.3 TLS의 위치와 한계](../../security-fundamentals/network-security/secure-network-protocols.md#33-tls의-위치와-한계), [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md) |
| 4.1.4 Implications of multilayer protocols | 프로토콜 위에 프로토콜을 싣는 캡슐화(Encapsulation) 구조(VPN(Virtual Private Network) 터널, 오버레이, 웹 트래픽 안의 다른 프로토콜)는 보호 수단이자 우회 수단이다. 암호화된 터널 안은 경로 중간의 방화벽·IDS(Intrusion Detection System)가 보지 못하고, 허용된 프로토콜 안에 다른 프로토콜을 실어 차단 정책을 피할 수 있으며, 터널 끝점이 침해되면 반대편 망이 노출된다. 헤더가 겹칠수록 단편화와 최대 전송 단위(MTU(Maximum Transmission Unit)) 문제도 생긴다 | [Secure Network Protocols 2.2 다층 프로토콜과 캡슐화의 영향](../../security-fundamentals/network-security/secure-network-protocols.md#22-다층-프로토콜과-캡슐화의-영향), [Network Security Fundamentals 2.2 캡슐화](../../security-fundamentals/network-security/network-security-fundamentals.md#22-캡슐화) |
| 4.1.5 Converged protocols (e.g., Internet Small Computer Systems Interface (iSCSI), Voice over Internet Protocol (VoIP), InfiniBand over Ethernet, Compute Express Link) | 저장·음성·메모리 통신을 IP·이더넷 같은 범용 네트워크 위로 옮긴 프로토콜이다. 전용 망의 물리적 분리가 주던 보호가 사라지므로 망 분리와 인증으로 채운다. iSCSI는 저장 데이터가 IP망으로 흐르고, VoIP는 신호·미디어 보호와 음성 전용 영역 분리가 필요하며, InfiniBand over Ethernet에 해당하는 이더넷 기반 RDMA 기술은 RoCE(RDMA(Remote Direct Memory Access) over Converged Ethernet)다(iWARP(Internet Wide Area RDMA Protocol)는 TCP 기반 RDMA). 데이터 이동을 네트워크 카드가 처리하고 데이터 경로가 커널 네트워크 스택을 우회할 수 있어 커널 기반 호스트 방화벽이 이 경로를 검사하지 못할 수 있다. 모든 RDMA 트래픽이 방화벽을 우회하는 것은 아니며, 카드·스위치·호스트에서 RDMA 접근 통제를 검토한다. 성능 때문에 암호화를 끈 저장·고속 연산망은 분리와 접근 통제(Access Control)가 사실상 유일한 보호다 | [Network Virtualization & Edge 3.11 융합 프로토콜](../../security-fundamentals/network-security/network-virtualization-edge.md#311-융합-프로토콜) |
| 4.1.6 Transport architecture (e.g., topology, data/control/management plane, cut-through/store-and-forward) | 토폴로지는 장비와 회선이 연결된 형태이고, 평면은 장비 기능의 구분이다. 데이터 평면(Data Plane)은 트래픽을 전달하고, 제어 평면(Control Plane)은 경로를 정하며, 관리 평면(Management Plane)은 장비를 설정·감시한다. 관리 평면은 별도 경로로 분리하고 제어 평면은 인증된 이웃과만 경로를 교환한다. 스위치는 프레임 전체를 받아 오류 검사 후 넘기는 Store-and-forward나 필요한 헤더만 읽고 프레임 끝의 FCS(Frame Check Sequence)를 확인하기 전에 전달을 시작하는 Cut-through로 전달하며, Cut-through에서는 손상된 프레임이 다음 장비까지 갈 수 있다 | [Network Security Fundamentals 3.6 데이터·제어·관리 평면](../../security-fundamentals/network-security/network-security-fundamentals.md#36-데이터제어관리-평면), [Network Components & Devices 3.4 스위치의 프레임 전달 방식](../../security-fundamentals/network-security/network-components.md#34-스위치의-프레임-전달-방식) |
| 4.1.7 Performance metrics (e.g., bandwidth, latency, jitter, throughput, signal-to-noise ratio) | 대역폭(Bandwidth)은 링크의 전송 용량, 처리량(Throughput)은 실제로 전달된 양, 지연(Latency)은 도달까지 걸린 시간, 지터(Jitter)는 지연의 변동, 신호 대 잡음비(SNR(Signal-to-Noise Ratio))는 수신 신호와 잡음 전력의 비다. 평소 값을 알아야 서비스 거부(DoS(Denial of Service))·유출·경로 가로채기로 생긴 변화를 알아챌 수 있고, 같은 증상이 장애일 수도 공격일 수도 있어 성능 감시와 보안 감시를 함께 본다 | [Network Security Fundamentals 3.8 성능 지표](../../security-fundamentals/network-security/network-security-fundamentals.md#38-성능-지표) |
| 4.1.8 Traffic flows (e.g., north-south, east-west) | North-South는 경계 안팎을, East-West는 경계 안쪽 시스템 사이를 오가는 흐름이다. 침입 후 내부 이동(Lateral Movement)은 East-West를 타고 외곽 장비를 지나지 않으므로, 허용 흐름 최소화·서비스 간 인증·내부 흐름 관찰이 필요하다. 나가는 흐름(Egress)을 모두 허용하면 악성코드의 외부 통신과 데이터 유출이 막히지 않는다 | [Network Security Fundamentals 3.7 트래픽 흐름](../../security-fundamentals/network-security/network-security-fundamentals.md#37-트래픽-흐름), [Network Segmentation 3.4 East-West 트래픽 통제](../../security-fundamentals/security-architecture/network-segmentation.md#34-east-west-트래픽-통제) |
| 4.1.9 Physical segmentation (e.g., in-band, out-of-band, air-gapped) | 대역 내 관리(In-band Management)는 관리 트래픽이 업무망을 함께 쓰고, 대역 외 관리(Out-of-band Management)는 관리 전용 네트워크나 콘솔 회선을 쓴다. 망 단절(Air-gap)은 다른 네트워크와 물리적으로 연결하지 않는 방식이며, 데이터 반입·반출과 유지보수 장비가 감염 경로가 되므로 반입·반출 절차가 보안의 중심이다. 대역 외 경로가 셀룰러 모뎀이나 인터넷 회선이면 그 자체가 분리를 우회하는 외부 연결이 된다 | [Network Virtualization & Edge 3.1 물리 분리](../../security-fundamentals/network-security/network-virtualization-edge.md#31-물리-분리), [Network Segmentation 3.5 관리망 분리](../../security-fundamentals/security-architecture/network-segmentation.md#35-관리망-분리) |
| 4.1.10 Logical segmentation (e.g., virtual local area networks (VLANs), virtual private networks (VPNs), virtual routing and forwarding, virtual domain) | VLAN은 2계층 브로드캐스트 영역을, VRF(Virtual Routing and Forwarding)는 라우터 안의 라우팅 표를, VPN은 암호화 터널로 망 사이 연결을, 가상 도메인은 방화벽·라우터 한 대를 여러 논리 장비로 나눈다. VLAN은 분리 수단이지 접근 통제가 아니므로 VLAN 사이 흐름은 라우터나 방화벽에서 따로 통제한다. VRF는 라우팅 표·영역을 논리적으로 나눌 뿐 암호화나 무결성(Integrity) 보호를 하지 않는다. 가상 도메인은 구현에 따라 하드웨어·운영체제·커널이나 하이퍼바이저를 공유하므로, 공유 구성요소의 취약점(Vulnerability)이 여러 도메인에 영향을 줄 수 있다 | [Network Virtualization & Edge 3.2 논리 분리 기술](../../security-fundamentals/network-security/network-virtualization-edge.md#32-논리-분리-기술) |
| 4.1.11 Micro-segmentation (e.g., network overlays/encapsulation; distributed firewalls, routers, intrusion detection system (IDS)/intrusion prevention system (IPS), zero trust) | 마이크로 세그멘테이션(Micro-segmentation)은 워크로드나 작은 자원 묶음 단위로 경계를 두고 그 사이 흐름을 개별 정책으로 통제하는 방식이며, Zero Trust를 구현하는 접근 방식의 하나다. 오버레이는 기존 IP망 위에 논리 망을 만든다. 예를 들어 VXLAN(Virtual eXtensible Local Area Network) 헤더 자체는 암호화와 인증을 제공하지 않으므로 내용 보호가 필요하면 IPsec 등을 함께 쓰고, 다른 오버레이는 프로토콜마다 보호 기능을 확인한다. 분산 방화벽은 호스트·하이퍼바이저 가까이에서 정책을 집행하며, 정책을 라벨로 쓰면 라벨 변경 권한이 곧 정책 변경 권한이 된다 | [Network Segmentation 3.3 마이크로 세그멘테이션](../../security-fundamentals/security-architecture/network-segmentation.md#33-마이크로-세그멘테이션), [Network Virtualization & Edge 3.3 오버레이와 캡슐화](../../security-fundamentals/network-security/network-virtualization-edge.md#33-오버레이와-캡슐화), [3.4 분산 방화벽](../../security-fundamentals/network-security/network-virtualization-edge.md#34-분산-방화벽) |
| 4.1.12 Edge networks (e.g., ingress/egress, peering) | 엣지는 조직의 망이 외부와 만나는 지점이며 흐름 방향마다 통제가 다르다. 들어오는 흐름(Ingress)은 기본 거부(Default Deny)와 위조 출발지 주소 필터링, 나가는 흐름(Egress)은 서버의 외부 목적지 제한과 프록시 경유, 다른 망과의 직접 연결(Peering)은 상대별 허용 경로 필터링과 RPKI(Resource Public Key Infrastructure) 기반 출발지 검증으로 통제한다. Egress 통제가 가장 자주 빠진다 | [Network Virtualization & Edge 3.10 엣지 네트워크](../../security-fundamentals/network-security/network-virtualization-edge.md#310-엣지-네트워크) |
| 4.1.13 Wireless networks (e.g., Bluetooth, Wi-Fi, Zigbee, satellite) | Wi-Fi는 WEP(Wired Equivalent Privacy)·WPA(Wi-Fi Protected Access)를 쓰지 않고, 새 망은 WPA3를, 업무망은 사용자·기기별 기업용 인증을 쓴다. 관리 프레임 보호가 위조된 접속 해제를 걸러 내고, 불법 접속점·Evil Twin은 무선 침입 탐지와 서버 인증서 검증으로 대응한다. Bluetooth는 확인 절차가 있는 페어링, Zigbee는 중앙 집중형 보안 모델이 공개적으로 알려진 기본 전역 신뢰 센터 링크 키(Global Trust Center Link Key)를 지원하므로 기기별 고유 키나 설치 코드(Install Code) 기반 키를 쓰고, 위성은 넓게 퍼지는 신호를 전제로 암호화한다 | [Wireless & Mobile Network Security 3.1 Wi-Fi 보안 방식의 변화](../../security-fundamentals/network-security/wireless-security.md#31-wi-fi-보안-방식의-변화), [3.4 무선 고유의 공격](../../security-fundamentals/network-security/wireless-security.md#34-무선-고유의-공격), [3.6 근거리 무선](../../security-fundamentals/network-security/wireless-security.md#36-근거리-무선), [3.7 위성과 기타 무선](../../security-fundamentals/network-security/wireless-security.md#37-위성과-기타-무선) |
| 4.1.14 Cellular/mobile networks (e.g., 4G, 5G) | 셀룰러 네트워크는 단말, 무선 접속망, 코어망으로 이루어지며, 가입자 식별 모듈(SIM(Subscriber Identity Module))에 든 장기 키로 단말과 망이 서로 인증한다. 4G(LTE(Long Term Evolution))는 상호 인증을 하고 NAS(Non-Access Stratum)·RRC(Radio Resource Control) 제어 신호의 무결성 보호를 규정하지만, 일반 사용자 평면 데이터에는 무결성 보호를 적용하지 않는다(일부 후속 확장의 선택적 지원뿐). 5G는 사용자 평면 무결성 보호를 규격에 정의하지만 실제 활성화는 단말 능력, 망 정책, 사업자 설정에 따르며, 가입자 영구 식별자를 숨겨 보내는 구조를 둔다. 가짜 기지국과 전파 방해는 여전한 위협이고, 기업 관점에서는 셀룰러를 외부 사업자 망으로 본다 | [Wireless & Mobile Network Security 3.8 셀룰러 네트워크](../../security-fundamentals/network-security/wireless-security.md#38-셀룰러-네트워크), [5G Security](../../5g-security/README.md) |
| 4.1.15 Content distribution networks (CDN) | 엣지 서버에 콘텐츠를 캐시해 사용자 가까이에서 응답하는 분산 네트워크이며, 대규모 트래픽 흡수와 엣지의 웹 방화벽 적용이 보안 효과다. 원본 서버 주소가 알려지면 CDN을 건너뛰어 원본을 직접 공격할 수 있으므로 원본은 CDN에서 오는 요청만 받게 제한한다. TLS를 CDN에서 끝내면 사업자가 복호화된 요청을 처리하고, 사용자별 응답이 캐시되면 다른 사용자에게 노출될 수 있다 | [Network Virtualization & Edge 3.9 CDN](../../security-fundamentals/network-security/network-virtualization-edge.md#39-cdn) |
| 4.1.16 Software defined networks (SDN), (e.g., application programming interface (API), Software-Defined Wide-Area Network, network functions virtualization) | SDN은 제어 평면을 데이터 전달 기능과 분리해 프로그래밍할 수 있게 한 구조로, 흔히 경로 결정을 중앙 컨트롤러로 모은다. 컨트롤러나 상위 API가 장악되면 전체 망의 경로와 정책이 바뀌므로 이중화·인증·최소 권한(Least Privilege)이 필요하다. SD-WAN(Software-Defined Wide Area Network)은 여러 회선을 소프트웨어로 묶어 경로를 고르며 지점에서 바로 나가는 경로가 본사 검사를 건너뛴다. NFV(Network Functions Virtualization)는 네트워크 기능을 범용 서버 위의 소프트웨어로 실행해 물리 경계를 가상 경계로 바꾼다 | [Network Virtualization & Edge 3.5 SDN](../../security-fundamentals/network-security/network-virtualization-edge.md#35-sdn), [3.6 SD-WAN](../../security-fundamentals/network-security/network-virtualization-edge.md#36-sd-wan), [3.7 NFV](../../security-fundamentals/network-security/network-virtualization-edge.md#37-nfv) |
| 4.1.17 Virtual Private Cloud (VPC) | 클라우드 사업자의 물리 네트워크 위에 고객마다 논리적으로 격리된 가상 네트워크다. 고객이 주소 대역·서브넷·라우팅 표·접근 규칙·다른 망과의 연결을 정하며, 경로 하나가 노출 범위를 바꾼다. 물리 네트워크와 가상화 계층은 사업자가, VPC 구성은 고객이 책임지는 것이 일반적이며 책임 범위는 서비스 유형마다 다르다 | [Network Virtualization & Edge 3.8 VPC](../../security-fundamentals/network-security/network-virtualization-edge.md#38-vpc) |
| 4.1.18 Monitoring and management (e.g., network observability, traffic flow/shaping, capacity management, fault detection and handling) | 가시성은 흐름 기록·전체 패킷 수집·DNS(Domain Name System) 로그·프록시와 방화벽 기록·TLS 메타데이터·장비 상태에서 얻으며, 수집 위치가 보이는 범위를 정한다. 트래픽 우선순위(QoS(Quality of Service))와 속도 제한(Policing·Shaping)은 공격 때도 중요한 흐름을 살리고, 용량 관리와 기준선(Baseline)이 이상 탐지의 바탕이 된다. 장애는 탐지·분류·처리·확인·사후 검토로 다루며, 장애 중 임시로 연 규칙은 만료 기한을 두고 원복을 확인한다 | [Network Monitoring & Operations 3.1 가시성 데이터 원천](../../security-fundamentals/network-security/network-monitoring-operations.md#31-가시성-데이터-원천), [3.7 트래픽 제어와 용량 관리](../../security-fundamentals/network-security/network-monitoring-operations.md#37-트래픽-제어와-용량-관리), [3.8 장애 탐지와 처리](../../security-fundamentals/network-security/network-monitoring-operations.md#38-장애-탐지와-처리) |

### 4.2 Secure network components

네트워크를 이루는 장비·전송 매체·접속 지점·단말을 지키는 목표다. 장비는 전원·부품·소프트웨어 지원이 끊기지 않아야 하고, 매체는 엿듣기와 신호 품질을, 접속 지점은 기기가 붙는 순간의 판단을, 단말은 접속한 뒤의 마지막 방어선을 맡는다.

관련 문서: [Network Components & Devices](../../security-fundamentals/network-security/network-components.md), [Network Access Control & Endpoint Security](../../security-fundamentals/network-security/network-access-control.md)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 4.2.1 Operation of infrastructure (e.g., redundant power, warranty, support) | 이중 전원 공급 장치는 서로 다른 전원 회로와 무정전 전원 장치(UPS(Uninterruptible Power Supply))에 연결하고, 예비 회선이 같은 관로나 같은 통신사 설비를 지나지 않게 한다. 보증은 주로 하드웨어 결함의 수리·교체를 다루고, 소프트웨어 업데이트·보안 패치는 별도 지원 계약의 범위일 수 있어 계약 내용을 확인한다. 지원 종료 일정은 자산 목록(Asset Inventory)에 기록하고 교체를 계획한다 | [Network Components & Devices 3.6 장비 운영](../../security-fundamentals/network-security/network-components.md#36-장비-운영), [3.7 장비 강화와 관리 평면 보호](../../security-fundamentals/network-security/network-components.md#37-장비-강화와-관리-평면-보호) |
| 4.2.2 Transmission media (e.g., physical security of media, signal propagation quality) | 구리선은 회선에 장비를 물리거나 전자기 방출로 정보를 수집할 위험이 있고, 광섬유는 전자기 도청 위험이 낮지만 선을 구부리거나 분기 장비를 끼워 빛을 빼낼 수 있으며(굽힘은 광 손실을 남기므로 손실을 감시하고 배선 경로를 보호한다), 무선은 범위 안이면 누구나 수신한다. 배관·잠긴 배선 경로로 노출 구간을 줄이고, 보호가 어려운 구간은 암호화로 보완한다. 광 신호 세기의 기준값을 기록해 두면 변화를 알아챌 수 있지만 신호 변화만으로 도청을 확정하지는 않는다 | [Network Components & Devices 3.5 전송 매체](../../security-fundamentals/network-security/network-components.md#35-전송-매체) |
| 4.2.3 Network Access Control (NAC) systems (e.g., physical, and virtual solutions) | NAC는 하나의 표준 프로토콜이 아니라 *IEEE 802.1X* 포트 기반 인증과 RADIUS(Remote Authentication Dial-In User Service) 같은 요소를 묶어 접속 전 기기 상태 확인, 접속 중 재확인, 정책 적용, 가시성을 제공하는 솔루션 범주이며 전용 장비·가상 장비·클라우드 서비스 형태로 제공된다. 기기 상태 일부는 에이전트가 보고한 값이라 침해된 기기가 꾸밀 수 있으므로 다른 정보원과 교차 확인한다 | [Network Access Control & Endpoint Security 3.1 포트 기반 접근 통제](../../security-fundamentals/network-security/network-access-control.md#31-포트-기반-접근-통제), [3.5 NAC](../../security-fundamentals/network-security/network-access-control.md#35-nac) |
| 4.2.4 Endpoint security (e.g., host-based) | 네트워크에 붙은 뒤에는 기기 자체가 마지막 방어선이다. 호스트 방화벽, 허용 목록(Allowlist)과 차단 목록(Denylist), 악성코드 방지(Anti-malware), 단말 탐지·대응(EDR(Endpoint Detection and Response)), 기기 구성 기준을 함께 쓰며, 허용 목록과 차단 목록은 서로 대신하지 않는다. 사용자 계정에서 관리자 권한을 빼는 것이 단말 보안의 기본이다 | [Network Access Control & Endpoint Security 3.7 호스트 기반 통제](../../security-fundamentals/network-security/network-access-control.md#37-호스트-기반-통제) |

### 4.3 Implement secure communication channels according to design

설계에서 정한 경로를 실제 통신 채널로 구현하는 목표다. 원격 접속, 음성·영상·협업, 지점과 기지국을 잇는 회선, 외부 조직의 연결이 모두 조직 망으로 들어오는 입구가 된다. 어떤 채널이든 접속 수단보다 접속한 뒤에 닿을 수 있는 범위가 피해 크기를 정한다.

관련 문서: [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md), [Secure Network Protocols](../../security-fundamentals/network-security/secure-network-protocols.md)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 4.3.1 Voice, video, and collaboration (e.g., conferencing, Zoom rooms) | 인터넷 전화와 화상회의는 신호(SIP(Session Initiation Protocol))와 미디어(RTP(Real-time Transport Protocol))를 나눠 보내며, 신호는 TLS로, 미디어는 SRTP(Secure Real-time Transport Protocol)로 보호한다. 미디어 키를 신호에 담는 방식은 신호가 보호될 때만 의미가 있다. 과금 사기·발신 번호 위조·신호 플러딩 같은 음성 고유의 위협이 있고, 협업 도구는 회의 접근 통제, 녹화·전사의 보존 기준, 회의실 장비 관리가 필요하다 | [Secure Communication Channels 3.5 음성·영상·협업](../../security-fundamentals/network-security/secure-communication-channels.md#35-음성영상협업) |
| 4.3.2 Remote access (e.g., network administrative functions) | 원격 접속은 IPsec·TLS VPN, ZTNA(Zero Trust Network Access), 가상 데스크톱 중에서 고르며, 원격 데스크톱 포트를 인터넷에 직접 여는 구성은 피한다. 분할 터널(Split Tunneling)은 침해된 기기가 인터넷과 사내망을 잇는 다리가 될 수 있고, VPN 게이트웨이는 인터넷에 노출된 고가치 표적이다. 네트워크 관리 기능은 점프 서버·관리망·대역 외 관리로 일반 사용자 경로와 분리하고 개인 계정·다중 인증(MFA(Multi-Factor Authentication))·세션 기록을 기본으로 한다 | [Secure Communication Channels 3.1 원격 접속 방식](../../security-fundamentals/network-security/secure-communication-channels.md#31-원격-접속-방식), [3.2 VPN](../../security-fundamentals/network-security/secure-communication-channels.md#32-vpn), [3.3 ZTNA](../../security-fundamentals/network-security/secure-communication-channels.md#33-ztna), [3.4 관리 기능의 원격 접근](../../security-fundamentals/network-security/secure-communication-channels.md#34-관리-기능의-원격-접근) |
| 4.3.3 Data communications (e.g., backhaul networks, satellite) | 전용 회선은 물리적·논리적으로 전용 경로를 주지만 그 자체로 종단 간 암호화·무결성을 보장하지 않는다. MPLS(Multiprotocol Label Switching) L3VPN(Layer 3 VPN) 같은 통신사 VPN은 고객별 라우팅 영역을 논리적으로 분리할 뿐이며, 분리는 암호화나 변조 탐지가 아니다. 기밀성(Confidentiality)이 필요한 트래픽은 IPsec이나 링크 계층 암호화를 위에 얹는다. 백홀(Backhaul)은 기지국·지점의 트래픽을 상위 집선망이나 코어망으로 전달하는 구간이라 많은 사용자의 트래픽이 모인다. 위성 링크는 사업자가 암호화한다고 가정하지 말고 확인하거나 직접 암호화하며, 의존하는 업무에는 대체 경로를 둔다 | [Secure Communication Channels 3.6 데이터 통신 회선](../../security-fundamentals/network-security/secure-communication-channels.md#36-데이터-통신-회선) |
| 4.3.4 Third-party connectivity (e.g., telecom providers, hardware support) | 통신사, 장비·소프트웨어 지원 업체, 관리형 서비스 사업자, 업무 협력사는 조직 망에 닿는 경로를 가진 외부 조직이다. 연결마다 경로·범위·계정·담당자·근거 계약·종료 조건을 목록으로 관리하고, 상시 연결 대신 요청·승인·기한부 활성화로 열며, 업체 공용 계정 대신 기술자 개인 계정과 세션 기록을 쓴다. 계약상 보안 요구와 종료 시 접근 회수는 제3자 보안 관리에서 다룬다 | [Secure Communication Channels 3.7 제3자 연결](../../security-fundamentals/network-security/secure-communication-channels.md#37-제3자-연결), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) |

## 3. 다른 도메인과의 연결

세부 번호(예: 4.1.3, 4.3.2)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 4.1.3 보안 프로토콜 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션 | IPsec·SSH·TLS의 키 교환, 인증서, 키 관리(Key Management) |
| 4.1.3 보안 프로토콜 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.7 암호 해독 공격 | 인증서·호스트 키 검증을 빠뜨리면 암호화해도 중간자 공격(MITM(Man-in-the-Middle))이 가능하다 |
| 4.1.8~4.1.11 흐름과 분리 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 설계 원칙 | 심층 방어(Defense in Depth)·Zero Trust·최소 권한을 네트워크 분리로 구현한다 |
| 4.1.16 SD-WAN | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 설계 원칙 | 네트워크 보안 기능과 SD-WAN을 클라우드 서비스로 묶는 SASE(Secure Access Service Edge) |
| 4.1.17 VPC | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 설계 원칙, 3.5 취약점 평가와 완화 | 사업자와 고객의 공동 책임, 클라우드 기반 시스템의 네트워크 구성 |
| 4.1.13 무선 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.5 취약점 평가와 완화 | Bluetooth·Zigbee를 쓰는 IoT(Internet of Things) 기기는 갱신이 어려워 별도 영역에 둔다 |
| 4.1.18 감시 | [Domain 7](domain-7-security-operations.md) 7.2 로깅·모니터링 | 흐름 기록·DNS 로그의 수집, IDS·IPS 경보, 나가는 흐름 감시 |
| 4.1.18 관리 | [Domain 7](domain-7-security-operations.md) 7.3 구성 관리(Configuration Management), 7.9 변경 관리(Change Management) | 장비 구성 기준, 설정 백업, 변경 전후 검증, 차이 탐지 |
| 4.1.18 감시 | [Domain 1](domain-1-security-and-risk-management.md) 1.4 법·규제 | 네트워크 감시가 다루는 통신 정보의 개인정보 처리와 고지 |
| 4.2.1 장비 운영 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.9 시설 보안 통제 | 배선실·서버실과 전원 이중화의 물리적 설계 |
| 4.2.1 장비 운영 | [Domain 2](domain-2-asset-security.md) 2.5 자산 보존, [Domain 7](domain-7-security-operations.md) 7.8 패치·취약점 관리(Vulnerability Management) | 지원 종료 장비의 기록·교체와 펌웨어 패치 |
| 4.2.3 NAC | [Domain 5](domain-5-identity-and-access-management.md) 5.2 식별·인증 전략 | 사람뿐 아니라 기기를 인증해 네트워크 접속을 판단한다 |
| 4.2.4 단말 보안 | [Domain 7](domain-7-security-operations.md) 7.7 탐지·예방 수단 운영 | 허용·차단 목록, 악성코드 방지의 운영 |
| 4.3.1 협업 | [Domain 2](domain-2-asset-security.md) 2.4 데이터 수명주기(Data Lifecycle) | 녹화·전사·채팅 기록의 보존 기간(Retention Period)과 접근 권한 |
| 4.3.2 원격 관리 | [Domain 5](domain-5-identity-and-access-management.md) 5.4 인가(Authorization) 메커니즘, [Domain 7](domain-7-security-operations.md) 7.4 보안 운영(Security Operations) 기본 개념 | 관리 계정의 명령 단위 인가와 특권 접근 관리(PAM(Privileged Access Management)) |
| 4.3.3 데이터 통신 | [Domain 7](domain-7-security-operations.md) 7.10 복구 전략(Recovery Strategy) | 회선·위성 의존 업무의 대체 통신 경로 |
| 4.3.4 제3자 연결 | [Domain 1](domain-1-security-and-risk-management.md) 1.11 공급망(Supply Chain) 위험 관리(Risk Management) | 외부 사업자 연결의 평가·감시·계약 요구 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 4.1 | 18 | 18 | 0 | 0 |
| 4.2 | 4 | 4 | 0 | 0 |
| 4.3 | 4 | 4 | 0 | 0 |
| 합계 | 26 | 26 | 0 | 0 |

모든 세부 목표가 [Network Security](../../security-fundamentals/network-security/README.md)와 [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md)의 문서로 연결된다. 4.1.17의 사업자별 규칙 평가 방식과 연결 기능은 [Cloud Network Security](../../cloud-security/network-security/README.md) (작성 예정)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Network Security](../../security-fundamentals/network-security/README.md), [Network Security in Practice](../../security-fundamentals/network-security/network-security-in-practice.md) — 점검 관점의 종합
- [Network Attacks](../../security-fundamentals/network-security/network-attacks.md) — 이 도메인의 설계·통제가 막으려는 공격 유형

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
