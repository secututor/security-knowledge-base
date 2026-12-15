# Network Security (네트워크 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), BCP=IETF 모범 관행 문서(Best Current Practice), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers), NSA=미국 국가안보국, 3GPP=3세대 이동통신 표준화 기구

데이터가 **어떤 계층과 장비, 경로를 거쳐 오가는지 이해하고, 그 길목마다 누가 붙을 수 있고 무엇이 보호되는지**를 다루는 하위 영역이다.
대부분의 공격은 네트워크를 지나간다. 정찰, 침입, 내부 이동(Lateral Movement), 유출, 서비스 거부(DoS:Denial of Service)가 모두 어떤 흐름을 타고 일어나며, 방어도 그 흐름을 보고 통제하는 지점에서 이루어진다.
중심 질문은 **필요한 흐름만 열려 있고, 그 흐름이 암호와 인증으로 보호되며, 장비와 경로가 안전하게 운영되고, 이상한 흐름이 보이는가**다.

> **구분 주의**: 네트워크를 신뢰 수준별 영역으로 나누는 **설계 원칙과 구조**(영역 분리, DMZ, 마이크로 세그멘테이션, 관리망 분리)는 [Network Segmentation](../security-architecture/network-segmentation.md)에, TLS의 동작은 [TLS Overview](../cryptography/tls-overview.md)에 있다.
> 이 영역은 그 설계를 실제로 구현하는 **프로토콜·장비·접속 통제·통신 경로·운영**을 다룬다.

---

## 1. 네트워크 보안 지도

### 1.1 기초 → 보호 수단 → 경로 → 공격과 운영

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 기초 (Fundamentals) | 데이터가 어떤 계층과 경로로 흐르는가? | OSI(Open Systems Interconnection)·TCP/IP(Transmission Control Protocol/Internet Protocol) 모델, IPv4·IPv6(Internet Protocol version 4·6) 주소와 전달 방식, 데이터·제어·관리 평면(Management Plane), 트래픽 흐름(North-South·East-West), 성능 지표 | [01](network-security-fundamentals.md) |
| 프로토콜 (Protocols) | 각 계층에서 무엇으로 보호하는가? | IPsec(Internet Protocol Security), SSH(Secure Shell), TLS(Transport Layer Security), 이름 해석(Name Resolution)·라우팅·시간·관리 프로토콜의 보안 대안, 다층 프로토콜(Multilayer Protocols)과 캡슐화(Encapsulation)의 영향 | [02](secure-network-protocols.md) |
| 구성요소 (Components) | 어떤 장비가 어디서 흐름을 통제하는가? | 라우터·스위치·방화벽(Firewall)·프록시·부하 분산기(Load Balancer), IDS(Intrusion Detection System)·IPS(Intrusion Prevention System)의 배치, 전송 매체(Transmission Media), 장비 운영(전원 이중화(Redundant Power)·보증·지원) | [03](network-components.md) |
| 네트워크 접근 통제 (Network Access Control) | 누가 어떤 기기로 네트워크에 붙는가? | 포트 기반 접근 통제(Port-Based Network Access Control), AAA(Authentication, Authorization, Accounting) 프로토콜, NAC(Network Access Control), 단말 보안(Endpoint Security) | [04](network-access-control.md) |
| 통신 경로 (Communication Channels) | 원격·외부와 어떻게 안전하게 잇는가? | 원격 접속과 관리 접속, 음성·영상·협업, 백홀·위성 같은 데이터 통신, 통신사·유지보수 업체 같은 제3자 연결 | [05](secure-communication-channels.md) |
| 무선 (Wireless) | 선이 없는 구간은 어떻게 지키는가? | Wi-Fi, Bluetooth, Zigbee, 위성, Li-Fi, 셀룰러(4G·5G) | [06](wireless-security.md) |
| 가상화·엣지 (Virtualization·Edge) | 소프트웨어로 만든 네트워크는 무엇이 다른가? | VLAN(Virtual Local Area Network)·VRF(Virtual Routing and Forwarding)·오버레이, SDN(Software-Defined Networking)·SD-WAN(Software-Defined Wide Area Network)·NFV(Network Functions Virtualization), VPC(Virtual Private Cloud), CDN(Content Delivery Network), 엣지(Ingress·Egress·Peering), 융합 프로토콜(Converged Protocols) | [07](network-virtualization-edge.md) |
| 공격 (Attacks) | 네트워크에서 어떤 공격이 일어나는가? | 정찰·스캐닝, 도청, 스푸핑, 중간자 공격(MITM:Man-in-the-Middle), 세션 탈취(Session Hijacking), 서비스 거부, 라우팅·이름 해석 공격, 2계층 공격 | [08](network-attacks.md) |
| 운영 (Monitoring·Operations) | 잘 동작하고, 공격이 보이는가? | 흐름·패킷 가시성, IDS·IPS 운영, 허니팟, 외부 보안 서비스, 용량·장애 관리, 구성 관리(Configuration Management) | [09](network-monitoring-operations.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자 단말<br>유선·무선"] --- A(["접속 통제<br>04·06"]) --> L["사내망<br>스위치·라우터"]
    I["인터넷"] --> E["엣지<br>방화벽·IPS·프록시"]
    R["원격 사용자<br>제3자"] --- C(["보호된 경로<br>05"]) --> E
    E --> L
    L --> S["서버·클라우드<br>가상 네트워크 07"]
    M["관리 평면<br>장비 관리 03"] --- P(["보안 프로토콜<br>02"]) --> L
    L --- O(["흐름 관찰<br>09"]) --> D["탐지·운영"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A,C,P,O aux
```

텍스트 설명: 사용자 단말은 유선이나 무선으로 사내망에 붙고, 이때 접속 통제가 사용자와 기기를 확인한다(04·06). 인터넷과 원격 사용자·제3자는 엣지의 방화벽·IPS·프록시를 거쳐 들어오며, 원격 경로는 암호화와 인증으로 보호한다(05).
사내망 안쪽의 서버와 클라우드 자원은 가상 네트워크로 나뉘고(07), 장비를 바꾸는 관리 평면은 보안 프로토콜과 별도 경로로 보호한다(02·03). 흐름을 관찰해 이상을 찾는 일은 09가 맡는다. 이 그림은 설명을 위한 단순화된 기업망 모델이며, 실제 구조는 조직과 클라우드 사용 방식마다 다르다.

### 1.2 계층별 위협과 보호 수단

| 계층 (TCP/IP 기준) | 주요 위협 | 대표 보호 수단 | 문서 |
|------|-----------|----------------|:---:|
| 네트워크 접근 (물리·링크) | 유선 도청(Wiretapping)·무선 수신(Wireless Interception), 무단 연결, MAC(Media Access Control) 주소 위조, ARP(Address Resolution Protocol) 스푸핑, VLAN 호핑 | 매체·장비의 물리 보호, 포트 기반 접근 통제, 스위치 보호 기능, 무선 암호화, 링크 계층 암호화(MACsec:MAC Security) | [03](network-components.md), [04](network-access-control.md), [06](wireless-security.md), [08](network-attacks.md) |
| 인터넷 | IP 주소 위조, 경로 정보 위조(Route Spoofing)·가로채기(BGP:Border Gateway Protocol 하이재킹), 정찰 스캔, 플러딩 | 출발지 주소 필터링(Source Address Filtering), 라우팅 보안(RPKI:Resource Public Key Infrastructure 기반 출발지 검증(Route Origin Validation) 등), IPsec | [02](secure-network-protocols.md), [03](network-components.md), [08](network-attacks.md) |
| 전송 | 연결 고갈(SYN Flood 등), 세션 탈취(상위 계층과도 연관), 포트 스캔 | 운영체제·장비의 연결 보호 기능, 불필요한 포트 노출 최소화 | [03](network-components.md), [08](network-attacks.md) |
| 애플리케이션 | DNS(Domain Name System) 응답 위조·캐시 오염(Cache Poisoning), 평문 관리 프로토콜의 자격 증명(Credential) 탈취, 애플리케이션 계층 서비스 거부 | DNSSEC(DNS Security Extensions), 암호화 DNS(Encrypted DNS), SSH, TLS로 보호한 애플리케이션 프로토콜, 프록시·WAF(Web Application Firewall) | [02](secure-network-protocols.md), [03](network-components.md), [08](network-attacks.md) |
| 계층 공통 | 여러 계층의 정보를 함께 쓰는 공격(정찰, 내부 이동, 유출) | 상태 추적(Stateful Inspection) 방화벽, IDS·IPS, 네트워크 접근 통제, 흐름 모니터링(Flow Monitoring) | [03](network-components.md), [04](network-access-control.md), [09](network-monitoring-operations.md) |

- 계층 구분은 설명을 위한 모델이다. 실제 프로토콜과 공격은 여러 계층에 걸치며, 터널과 캡슐화는 한 계층 위에 다른 계층을 다시 싣는다. 그래서 "어느 계층에서 보호했는가"와 함께 "그 보호가 끝나는 지점이 어디인가"를 본다(02).
- TLS는 전송 계층(TCP) 위에서 애플리케이션 통신을 보호하는 프로토콜이라, 4계층 모델에서는 애플리케이션 계층 쪽에 두는 경우가 많다. 상태 추적은 특정 계층의 프로토콜이 아니라 방화벽이 연결 상태와 흐름을 추적하는 기능이므로 계층 공통 통제로 두었다.
- DNSSEC와 암호화 DNS는 보호하는 것이 다르다. DNSSEC는 DNS 데이터의 출처 인증(Data Origin Authentication)과 무결성(Integrity)을 제공하고 기밀성(Confidentiality)은 제공하지 않는다. DoT(DNS over TLS)·DoH(DNS over HTTPS)는 DNS 통신 구간의 기밀성을 보호하며, 한 계층으로 단정하기 어렵다.
- 위 표의 통제는 예시다. 같은 위협도 환경에 따라 여러 계층의 통제를 조합한다. HTTP·API 수준의 공격과 WAF 규칙은 [Web & Application Security](../web-app-security/README.md)에 있다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 네트워크 보안과의 관계 |
|-----------|------------------------|
| [Security Architecture](../security-architecture/README.md) | 영역 분리·DMZ·마이크로 세그멘테이션·관리망 분리의 설계 → [Network Segmentation](../security-architecture/network-segmentation.md), 네트워크 위치만으로 신뢰하지 않는 접근 판단 → [Zero Trust](../security-architecture/zero-trust.md), 이중화 설계 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| [Cryptography](../cryptography/README.md) | TLS의 동작과 인증서 검증 → [TLS Overview](../cryptography/tls-overview.md), 키 합의(Key Agreement) → [Key Exchange](../cryptography/key-exchange.md), 장비·터널 키의 관리 → [Key Management](../cryptography/key-management.md) |
| [PKI & Identity](../pki-identity/README.md) | 장비·서비스 인증서 → [PKI & Certificates](../pki-identity/pki-certificates.md), 장비 관리자 인증 → [Authentication Methods](../pki-identity/authentication-methods.md), 서비스 간 신원 → [Workload Identity](../pki-identity/workload-identity.md) |
| [Access Control](../access-control/README.md) | 장비 관리 권한의 최소화와 특권 접근 → [Least Privilege](../access-control/least-privilege.md), [PAM](../access-control/pam.md) |
| [Security Operations](../security-operations/README.md) | 네트워크 로그 수집 → [Security Logging](../security-operations/security-logging.md), 탐지 규칙(Detection Rule)과 오탐(False Positive) 관리 → [Threat Detection](../security-operations/threat-detection.md), 장비 취약점과 패치 → [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md) |
| [Business Continuity](../business-continuity/README.md) | 통신 회선·통신사 의존과 집중 위험(Concentration Risk) → [Business Impact Analysis](../business-continuity/business-impact-analysis.md), 대체 통신 경로 → [Recovery Strategies](../business-continuity/recovery-strategies.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Network Security Fundamentals](network-security-fundamentals.md) | OSI·TCP/IP 모델과 계층별 보안의 의미, IPv4·IPv6와 전달 방식(Unicast·Broadcast·Multicast·Anycast), IPv6 도입 시의 보안 차이, 이름 해석·시간 같은 공통 서비스, 데이터·제어·관리 평면, 트래픽 흐름(North-South·East-West), 성능 지표(대역폭(Bandwidth)·지연·지터·처리량(Throughput)·신호 대 잡음비(Signal-to-Noise Ratio))와 보안의 관계 | 핵심 |
| 02 | [Secure Network Protocols](secure-network-protocols.md) | 다층 프로토콜과 캡슐화의 보안 영향, IPsec(전송·터널 모드, 키 교환), SSH, TLS의 위치와 한계, DNS 보안(DNSSEC·암호화 DNS), 라우팅 보안, 시간 동기화 보안, 관리 프로토콜의 보안판, 평문 레거시 프로토콜의 대체 | 핵심 |
| 03 | [Network Components & Devices](network-components.md) | 스위치·라우터·방화벽·프록시·부하 분산기의 역할과 배치, 방화벽 기술(패킷 필터(Packet Filter)·상태 추적·애플리케이션 프록시 등)과 여러 기능을 통합한 차세대 방화벽(NGFW:Next-Generation Firewall) 제품 범주의 구분, IDS·IPS의 배치 방식, 스위치의 프레임 전달 방식(Cut-through·Store-and-forward 등), 전송 매체의 물리 보호와 신호 품질, 장비 운영(전원 이중화·보증·지원 계약(Support Contract)·지원 종료(End of Support)), 장비 강화(Device Hardening)와 관리 평면 보호 | 핵심 |
| 04 | [Network Access Control & Endpoint Security](network-access-control.md) | 포트 기반 접근 통제(*IEEE 802.1X*)와 EAP(Extensible Authentication Protocol), AAA 프로토콜(RADIUS:Remote Authentication Dial-In User Service·TACACS+:Terminal Access Controller Access-Control System Plus)와 TACACS+의 TLS 보호, 링크 계층 암호화(MACsec), NAC(물리·가상, 접속 전·후 점검), 기기 상태 확인, 호스트 기반 통제(호스트 방화벽(Host-based Firewall), 허용·차단 목록(Denylist), 악성코드 방지(Anti-malware)) | 핵심 |
| 05 | [Secure Communication Channels](secure-communication-channels.md) | 원격 접속(VPN:Virtual Private Network·ZTNA:Zero Trust Network Access·점프 서버(Jump Server))과 네트워크 관리 기능의 원격 접근, 음성·영상·협업 도구의 보안(신호·미디어 보호(Signaling and Media Protection), 회의 접근 통제), 백홀·위성 같은 데이터 통신, 통신사·하드웨어 지원 업체 같은 제3자 연결의 통제 | 핵심 |
| 06 | [Wireless & Mobile Network Security](wireless-security.md) | Wi-Fi 보안(WPA2·WPA3:Wi-Fi Protected Access, 개인·기업 인증(Personal·Enterprise Mode)), 무선 고유의 공격(불법 AP(Access Point)·Evil Twin·인증 해제(Deauthentication)), Bluetooth·Zigbee 같은 근거리 무선, 위성 통신과 Li-Fi, 셀룰러 네트워크(4G·5G)의 보안 구조 개요 | 핵심 |
| 07 | [Network Virtualization & Edge](network-virtualization-edge.md) | 물리 분리(In-band·Out-of-band·Air-gap)와 논리 분리 기술(VLAN·VPN·VRF·가상 도메인), 오버레이·캡슐화, 분산 방화벽(Distributed Firewall), SDN·SD-WAN·NFV, VPC, CDN, 엣지 네트워크(Ingress·Egress·Peering), 융합 프로토콜(iSCSI:Internet Small Computer Systems Interface·VoIP:Voice over Internet Protocol·InfiniBand over Ethernet·CXL:Compute Express Link) | 핵심 |
| 08 | [Network Attacks](network-attacks.md) | 정찰·스캐닝, 도청, 스푸핑(ARP·IP·DNS), 중간자 공격, 세션 탈취, 서비스 거부(DoS)와 분산 서비스 거부(DDoS:Distributed Denial of Service)·증폭 공격(Amplification Attack), 라우팅 공격, 2계층 공격(VLAN 호핑·MAC 플러딩), 예방·탐지·시험 | 핵심 |
| 09 | [Network Monitoring & Operations](network-monitoring-operations.md) | 네트워크 가시성(흐름 기록(Flow Log)·패킷·DNS 로그), IDS·IPS 운영과 조정, 허니팟·허니넷, 샌드박스 연계, 외부 보안 서비스(DDoS 방어·관리형 보안 서비스(Managed Security Services)), 트래픽 제어·용량 관리·장애 탐지와 처리, 구성 관리와 변경 검증 | 핵심 |
| 10 | [Network Security in Practice](network-security-in-practice.md) | Web·Cloud·5G·AI의 네트워크 보안 적용, 점검 방법 | 확장 |

- **핵심 과정(01~09)**: 네트워크의 구조를 이해하고, 프로토콜·장비·접속 통제·통신 경로·무선·가상 네트워크를 차례로 보호한 뒤, 공격과 운영으로 확인하는 흐름을 다룬다.
- **확장 과정(10)**: 영역별 적용과 점검으로 잇는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 영역 분리 | [Network Segmentation](../security-architecture/network-segmentation.md)은 영역을 나누는 원칙과 구조(DMZ·마이크로 세그멘테이션·East-West 통제·관리망 분리), 07은 그 구조를 구현하는 기술(VLAN·VRF·오버레이·분산 방화벽)의 동작과 약점, 01은 트래픽 흐름 용어 |
| 방화벽 | [Network Segmentation 5.1 방화벽 종류와 정책](../security-architecture/network-segmentation.md#51-방화벽-종류와-정책)은 설계 관점의 종류와 정책 원칙, 03은 장비의 동작 방식·배치·운영, WAF 규칙은 [Web & Application Security](../web-app-security/README.md) |
| TLS | [TLS Overview](../cryptography/tls-overview.md)는 핸드셰이크·인증서 검증·버전, 02는 계층별 보호 프로토콜의 비교와 각 보호가 끝나는 지점 |
| 탐지 | [Threat Detection](../security-operations/threat-detection.md)은 탐지 방식·규칙·오탐 관리 일반, 09는 네트워크 데이터 원천과 IDS·IPS·허니팟 운영 |
| 단말 보안 | 04는 네트워크 접속 조건으로서의 기기 상태와 호스트 기반 통제, 단말 탐지·대응 도구의 운영은 [Threat Detection](../security-operations/threat-detection.md), 패치는 [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md) |
| 원격 접속 | [Zero Trust](../security-architecture/zero-trust.md)·[Identity-Centric Architecture](../security-architecture/identity-centric-architecture.md)는 신원·기기·맥락에 따른 접근 판단, 05는 VPN·ZTNA·점프 서버 같은 원격 경로의 구성과 약점, 특권 접근은 [PAM](../access-control/pam.md) |
| 네트워크 공격과 신원 공격 | [Identity Attacks](../pki-identity/identity-attacks.md)는 피싱·인증 중계·토큰 탈취 같은 신원 공격, 08은 패킷·경로·이름 해석·가용성(Availability)을 노리는 네트워크 공격 |
| 이중화 | [Resilience & Recovery 3.1 가용성 설계](../security-architecture/resilience-recovery.md#31-가용성-설계)는 이중화 설계 패턴, [Recovery Strategies](../business-continuity/recovery-strategies.md)는 복구 전략(Recovery Strategy)의 선택, 03은 장비·회선·전원의 이중화와 지원 계약 |
| 물리 보호 | 03은 전송 매체와 네트워크 장비 자체의 물리 보호 요구, 배선실·서버실 같은 시설 통제는 [Physical Security](../physical-security/README.md) |
| 셀룰러 | 06은 셀룰러 네트워크의 일반 보안 구조와 다른 무선과의 비교, 5G의 위협과 표준 보안 기능은 [5G Security](../../5g-security/README.md) |
| 클라우드 네트워크 | 07은 VPC와 가상 네트워크의 일반 개념, 사업자별 보안 그룹(Security Group)·라우팅·비공개 연결의 상세는 [Cloud Network Security](../../cloud-security/network-security/README.md) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>프로토콜"]
    A --> C["03<br>구성요소"]
    C --> D["04<br>접속 통제"]
    B --> E["05<br>통신 경로"]
    D --> F["06<br>무선"]
    C --> G["07<br>가상화·엣지"]
    B --> H["08<br>공격"]
    C --> H
    H --> I["09<br>운영"]
    I --> J["10<br>실무 적용"]
```

텍스트 설명: 01의 계층 모델과 평면·흐름 개념이 모든 문서의 바탕이 된다. 02의 보안 프로토콜은 05의 원격 경로 보호로 이어지고, 03의 장비 이해는 04의 접속 통제와 07의 가상 네트워크로 이어진다. 06의 무선 보안은 04의 포트 기반 접근 통제와 인증을 다시 쓴다.
08은 02와 03에서 본 프로토콜과 장비의 약점을 공격 관점에서 정리하고, 09는 그 공격을 보고 대응하는 운영을 다룬다. 10에서 영역별 적용과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **흐름 이해** — 계층, 주소, 평면, 트래픽 흐름 (01)
2. **보호 수단** — 보안 프로토콜과 장비 (02, 03)
3. **누가 붙는가** — 접속 통제와 단말 (04)
4. **바깥과 잇기** — 원격·제3자 경로와 무선 (05, 06)
5. **소프트웨어 네트워크** — 가상화·클라우드·엣지 (07)
6. **공격과 운영** — 네트워크 공격과 관찰·대응 (08, 09)
7. **실제 적용** — 영역별 적용과 점검 (10)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| IPsec | 규격 | *RFC 4301* — IPsec 보안 구조(Security Architecture for the Internet Protocol), *RFC 7296* — IKEv2(Internet Key Exchange Protocol Version 2). IPsec은 보안 구조이고, IKE는 SA(Security Association)를 설정·관리하는 키 교환 프로토콜이다 | [02](secure-network-protocols.md) |
| SSH | 규격 | *RFC 4251* — SSH 프로토콜 구조(The Secure Shell (SSH) Protocol Architecture), *RFC 4252* — 사용자 인증, *RFC 4253* — 전송 계층, *RFC 4254* — 연결 프로토콜(Connection Protocol) | [02](secure-network-protocols.md) |
| DNS | 규격 | *RFC 4033*·*RFC 4034*·*RFC 4035* — DNSSEC(출처 인증·무결성), *RFC 7858* — DNS over TLS, *RFC 8484* — DNS over HTTPS | [02](secure-network-protocols.md), [08](network-attacks.md) |
| 라우팅 | 규격 | *RFC 6480* — RPKI 기반 인터넷 라우팅 보안 구조(An Infrastructure to Support Secure Internet Routing) (Informational) | [02](secure-network-protocols.md), [08](network-attacks.md) |
| 시간 동기화 | 규격 | *RFC 8915* — NTP(Network Time Protocol)용 NTS(Network Time Security). TLS 기반 키 설정(NTS Key Establishment)과 NTP 패킷 인증 | [02](secure-network-protocols.md) |
| 접속 통제 | 규격 | *IEEE 802.1X* — 포트 기반 네트워크 접근 통제 프레임워크(Control Framework), *RFC 3748* — EAP, *RFC 2865* — RADIUS, *RFC 8907* — TACACS+ (Informational), *RFC 9887* — TACACS+ 통신에 TLS 1.3 적용 | [04](network-access-control.md) |
| 링크 계층 암호화 | 규격 | *IEEE 802.1AE* — MACsec | [04](network-access-control.md) |
| 음성·영상 | 규격 | *RFC 3261* — SIP(Session Initiation Protocol), 세션 제어·신호, *RFC 3711* — SRTP(Secure Real-time Transport Protocol), RTP(Real-time Transport Protocol) 미디어 트래픽 보호 | [05](secure-communication-channels.md) |
| 무선 | 규격 | *IEEE 802.11* — 무선 LAN, WPA3 — Wi-Fi Alliance의 보안 인증 프로그램과 관련 규격 | [06](wireless-security.md) |
| 가상 LAN·오버레이 | 규격 | *IEEE 802.1Q* — 브리지 네트워크(Bridged Networks)와 VLAN, *RFC 7348* — VXLAN(Virtual eXtensible Local Area Network) (Informational) | [07](network-virtualization-edge.md) |
| 출발지 주소 필터링 | 모범 관행(Best Current Practice) | *BCP 38* (*RFC 2827*) — 네트워크 진입 지점에서 유효하지 않은 출발지 주소를 걸러 위조 주소를 쓰는 서비스 거부 공격을 줄이는 진입 필터링(Ingress Filtering). 모든 주소 위조를 막는 것은 아니다 | [08](network-attacks.md) |
| 방화벽 | 지침 | *NIST SP 800-41 Rev. 1* — 방화벽 기술의 종류와 보안 기능, 방화벽 정책 수립, 선정·구성·시험·배치·관리 지침. 오래된 정식판 | [03](network-components.md) |
| 기업 네트워크 | 지침 | *NIST SP 800-215* — 클라우드 서비스, 여러 데이터센터·사업장, 마이크로서비스, 원격 접근이 섞인 현대 기업망 환경의 보안 지침 | [01](network-security-fundamentals.md), [05](secure-communication-channels.md), [07](network-virtualization-edge.md) |
| 침입 탐지·차단 | 지침 | *NIST SP 800-94* — 네트워크 기반·무선·NBA(Network Behavior Analysis)·호스트 기반 IDPS(Intrusion Detection and Prevention System)의 설계·배치·운영 지침. 오래된 정식판이며, 개정 초안은 정식판이 되지 않고 폐기되었다 | [03](network-components.md), [09](network-monitoring-operations.md) |
| IPsec VPN | 지침 | *NIST SP 800-77 Rev. 1* — IPsec VPN 구현 지침 | [02](secure-network-protocols.md), [05](secure-communication-channels.md) |
| 라우팅 | 지침 | *NIST SP 800-189* — 도메인 간 트래픽 교환에서의 BGP 보안(RPKI 기반 출발지 검증 등), 출발지 주소 검증, DDoS 완화 | [02](secure-network-protocols.md), [08](network-attacks.md) |
| 원격 접속 | 지침 | *NIST SP 800-46 Rev. 2* — 원격 근무(Telework)·원격 접속·BYOD(Bring Your Own Device) 보안 지침 | [05](secure-communication-channels.md) |
| 무선 | 지침 | *NIST SP 800-153* — WLAN(Wireless Local Area Network) 보안 지침, *NIST SP 800-121 Rev. 2 Update 1* — Bluetooth 보안 지침 | [06](wireless-security.md) |
| 장비 강화 | 지침 | NSA, *Network Infrastructure Security Guide* — 경계·내부 방어, 네트워크 장비 구성 강화, 모니터링과 관리 접근 통제 권고 | [03](network-components.md), [09](network-monitoring-operations.md) |

- 성격 열의 구분: **규격**은 프로토콜과 기술을 정의하는 IETF·IEEE·Wi-Fi Alliance 문서, **지침**은 그 기술의 보안 요구사항(Security Requirements)·위험 관리(Risk Management)·구현·구성·운영에 관한 NIST·NSA의 권고, **모범 관행**은 IETF BCP다. 프로토콜의 동작은 규격을 기준으로 이해하고, 지침의 권고를 규격의 요구처럼 쓰지 않는다.
- NIST SP는 미국 연방 기관을 주요 대상으로 하지만 민간 기업과 일반 조직도 참고할 수 있다.
- RFC는 문서마다 지위가 다르다. 이 표에서 *RFC 6480*·*RFC 7348*·*RFC 8907*은 Informational, *RFC 2827*은 *BCP 38*이고, 나머지 RFC는 Standards Track이다. Informational도 정식으로 발행된 RFC지만 인터넷 표준을 정의하지는 않는다.
- 규격이 보안 기능을 정의한다고 해서 모든 장비와 서비스가 그 기능을 켜고 쓰는 것은 아니다. 문서에서는 규격의 정의와 장비·사업자의 실제 구현·기본 설정을 구분한다.
- 셀룰러 네트워크 보안의 기준은 [5G Security](../../5g-security/README.md)가 쓰는 3GPP 규격이다.
- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **영역 분리의 원칙과 구조, DMZ, 마이크로 세그멘테이션, East-West 통제, 관리망 분리 설계** → [Network Segmentation](../security-architecture/network-segmentation.md)
- **네트워크 위치에 기반한 암묵적 신뢰 제거, 정책 판단·집행 구조** → [Zero Trust](../security-architecture/zero-trust.md)
- **TLS 핸드셰이크·인증서 검증·버전, 암호 알고리즘** → [TLS Overview](../cryptography/tls-overview.md), [Cryptography](../cryptography/README.md)
- **HTTP·API 수준의 공격과 방어, WAF 규칙** → [Web & Application Security](../web-app-security/README.md)
- **탐지 방식·규칙 작성·오탐 관리, 로그 수집 체계, 사고 대응** → [Threat Detection](../security-operations/threat-detection.md), [Security Logging](../security-operations/security-logging.md), [Incident Response](../security-operations/incident-response.md)
- **배선실·서버실·데이터센터 같은 시설의 물리 통제** → [Physical Security](../physical-security/README.md)
- **클라우드 사업자별 네트워크 구성(보안 그룹·라우팅·비공개 연결)** → [Cloud Network Security](../../cloud-security/network-security/README.md)
- **5G RAN·코어·SBA의 위협과 3GPP 보안 기능** → [5G Security](../../5g-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 네트워크 보안 개념 |
|------|----------------------------|
| Cloud | 가상 네트워크와 서브넷, 보안 그룹과 네트워크 접근 목록(Network ACL), 비공개 연결과 엔드포인트, 외부로 나가는 흐름(Egress) 통제, 흐름 로그(Flow Log). 물리 네트워크는 사업자가 운영하고, 가상 네트워크 구성은 서비스 유형에 따라 고객이 맡는 범위가 다르다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | RAN(Radio Access Network)·전송망·코어의 분리, 기지국과 코어 사이 구간의 보호, 사업자 간 연결 지점, 운영관리망 분리, 네트워크 슬라이스 → [5G Security](../../5g-security/README.md) |
| AI | 모델 서빙 엔드포인트의 노출 범위, 학습·추론(Inference) 클러스터 내부 고속 네트워크의 분리, 외부 모델 API로 나가는 흐름의 통제와 기록 → [AI Security](../../ai-security/README.md) |
| Web·개발 | 부하 분산기·리버스 프록시·CDN 뒤의 실제 출발지 확인, 서비스 간 통신 보호, 개발·빌드 환경의 외부 연결 통제 → [Web & Application Security](../web-app-security/README.md), [Secure Development](../secure-development/README.md) |
