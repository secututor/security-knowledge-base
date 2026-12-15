# Secure Network Protocols

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers)

## 1. 개요 (What)

보안 네트워크 프로토콜은 **원래 보호 기능이 없던 통신에 암호화·무결성(Integrity)·상대 인증(Peer Authentication)을 더하는 프로토콜**이다.
인터넷의 기본 프로토콜은 대부분 서로 믿는 연구망 시절에 만들어져, 내용을 숨기거나 상대를 확인하는 기능이 없다. 그래서 같은 일을 하는 보안판 프로토콜을 따로 두거나, 기존 통신을 보호 계층으로 감싸는 방식으로 보완해 왔다.

봉투에 비유하면, 엽서(평문 프로토콜(Cleartext Protocol))는 배달하는 모든 사람이 읽고 고쳐 쓸 수 있다. 보안 프로토콜은 엽서를 봉인한 봉투에 넣는 것이다. 다만 **봉투를 어디서 봉하고 어디서 뜯는지**에 따라 보호 구간이 달라진다. 회사 우편실에서 뜯어 다시 엽서로 돌린다면 그 뒤는 보호되지 않는다.

| 질문 | 이 문서에서 |
|------|-----------|
| 보호를 어느 계층에 두는가? | [2.1 보호를 두는 계층](#21-보호를-두는-계층) |
| 캡슐화(Encapsulation)와 터널은 보안에 어떤 영향을 주는가? | [2.2 다층 프로토콜(Multilayer Protocols)과 캡슐화의 영향](#22-다층-프로토콜과-캡슐화의-영향) |
| IPsec은 어떻게 동작하는가? | [3.1 IPsec](#31-ipsec) |
| SSH는 무엇을 보호하고 어디서 약한가? | [3.2 SSH](#32-ssh) |
| TLS는 어디까지 보호하는가? | [3.3 TLS의 위치와 한계](#33-tls의-위치와-한계) |
| DNS는 어떻게 보호하는가? | [3.4 DNS 보안](#34-dns-보안) |
| 경로 정보는 어떻게 보호하는가? | [3.5 라우팅 보안](#35-라우팅-보안) |
| 시간 동기화는 왜, 어떻게 보호하는가? | [3.6 시간 동기화 보안](#36-시간-동기화-보안) |
| 장비 관리 통신과 오래된 평문 프로토콜은 어떻게 바꾸는가? | [3.7 관리 프로토콜과 평문 프로토콜의 대체](#37-관리-프로토콜과-평문-프로토콜의-대체) |

- 이 문서가 바탕으로 삼는 계층 모델과 캡슐화는 [Network Security Fundamentals](network-security-fundamentals.md)에, TLS 핸드셰이크와 인증서 검증은 [TLS Overview](../cryptography/tls-overview.md)에, 키 합의 원리는 [Key Exchange](../cryptography/key-exchange.md)에 있다. 이 문서는 프로토콜별 보호 범위와 약점, 그리고 어떤 상황에 무엇을 쓰는지를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 보호를 두는 계층

같은 통신도 여러 계층에서 보호할 수 있고, 계층마다 보호 범위가 다르다.

| 보호 위치 | 대표 기술 | 보호 범위 | 장점 | 한계 |
|-----------|-----------|-----------|------|------|
| 링크 계층 | 무선 암호화, MACsec(Media Access Control Security) | 옆 장비까지 한 구간 | 위 계층과 무관하게 모든 트래픽 보호 | 장비마다 풀렸다 다시 묶여, 중간 장비에서는 평문 |
| 인터넷 계층 | IPsec(Internet Protocol Security) | 두 IPsec 끝점(호스트 또는 게이트웨이) 사이 | 애플리케이션 수정 없이 IP 트래픽 전체 보호 | 끝점 뒤 구간은 보호하지 않음. 정책·키 구성이 복잡 |
| 전송 위 계층 | TLS(Transport Layer Security), QUIC | 두 애플리케이션 끝점 사이 | 애플리케이션 단위로 상대 인증과 보호 | 프록시·부하 분산기(Load Balancer)에서 끝나면 그 뒤는 따로 보호해야 함 |
| 애플리케이션 계층 | SSH(Secure Shell), 메시지 서명·암호화, DNSSEC(DNS Security Extensions) | 프로토콜과 데이터에 따라 다름 | 데이터 자체를 보호하거나 서명 | 프로토콜마다 따로 설계·구현해야 함 |

- 계층은 서로를 대신하지 않는다. IPsec 터널 안에서도 애플리케이션은 TLS를 쓸 수 있고, 둘은 서로 다른 구간과 위협을 맡는다.
- 보호 위치를 고를 때는 **보호가 어디서 끝나고, 그 뒤 구간은 누가 보호하는가**를 먼저 묻는다.

### 2.2 다층 프로토콜과 캡슐화의 영향

현대 네트워크는 프로토콜 위에 프로토콜을 겹겹이 싣는다. VPN(Virtual Private Network) 터널, 오버레이 네트워크, 웹 위의 DNS, HTTP(Hypertext Transfer Protocol) 위의 다른 프로토콜이 모두 그렇다.

| 영향 | 내용 | 대응 |
|------|------|------|
| 검사 사각지대 | 암호화된 터널 안은 경로 중간의 방화벽(Firewall)·IDS(Intrusion Detection System)가 보지 못한다 | 검사가 필요한 지점에서 터널을 끝내거나, 끝점에서 검사·기록 |
| 통제 우회 | 허용된 프로토콜(예: HTTPS(HTTP Secure)) 안에 다른 프로토콜을 실어 차단 정책을 피한다 | 허용 목적지 제한, 프록시를 통한 애플리케이션 계층 확인 |
| 신뢰의 전이 | 터널 끝점이 침해되면 터널 반대편 망 전체가 노출된다 | 터널 끝에서 다시 접근 통제, 터널별 허용 범위 최소화 |
| 크기와 단편화(Fragmentation) | 헤더가 겹칠수록 패킷이 커져 단편화·경로 MTU(Maximum Transmission Unit) 문제가 생긴다 | MTU 설계, ICMP(Internet Control Message Protocol) 선별 허용 |
| 정체 확인 어려움 | 바깥 헤더만으로는 안쪽 통신의 출발지·목적지를 알 수 없다 | 터널 끝점 로그와 바깥 흐름 기록(Flow Log)을 함께 보관 |

- 캡슐화는 보호 수단이자 우회 수단이다. 같은 터널 기술이 정상 VPN에도, 공격자의 외부 통신 은닉에도 쓰인다.

## 3. 상세 (Details)

### 3.1 IPsec

IPsec은 **IP 계층에서 패킷을 보호하는 프로토콜 묶음(Protocol Suite)**이다. 보호 방식(ESP·AH), 보호할 트래픽을 정하는 정책, 보호에 쓸 키와 알고리즘을 협상하는 키 교환(IKE)으로 이루어진다.

| 구성요소 | 하는 일 |
|----------|---------|
| ESP(Encapsulating Security Payload) | SA 구성에 따라 기밀성(Confidentiality), 무결성·출처 인증(Data Origin Authentication), 재전송 방지(Anti-replay)를 제공한다. 암호화와 인증을 함께 쓰거나 하나의 알고리즘(AEAD:Authenticated Encryption with Associated Data)으로 둘 다 얻을 수 있고, 무결성만 쓰는 구성도 가능하다. 일반적인 VPN 구성에서 주로 쓰인다 |
| AH(Authentication Header) | 무결성·출처 인증(재전송 방지 선택)만 제공하고 기밀성은 없다. 전송 중 바뀌지 않는 IP 헤더 필드까지 보호하므로 주소를 바꾸는 NAT(Network Address Translation)와 함께 쓰기 어렵다 |
| IKEv2(Internet Key Exchange Protocol Version 2) | 두 끝점이 서로를 인증하고, 보호에 쓸 SA(Security Association, 보안 연관)와 키를 설정·갱신. SA는 단방향이라 양방향 통신에는 보통 방향마다 하나씩 쓴다 |
| 보안 정책(Security Policy) | 어떤 트래픽을 보호하고, 통과시키고, 버릴지 정한 규칙 |

IPsec은 두 가지 모드로 쓴다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph T["전송 모드 — 호스트 대 호스트"]
        H1["호스트 A"] --- P1(["원래 IP 헤더 유지<br>내용만 보호"]) --> H2["호스트 B"]
    end
    subgraph N["터널 모드 — 게이트웨이 대 게이트웨이"]
        L1["사내망 A"] --> G1["게이트웨이 A"]
        G1 --- P2(["원래 패킷 전체를<br>새 IP 헤더로 감쌈"]) --> G2["게이트웨이 B"]
        G2 --> L2["사내망 B"]
    end
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class P1,P2 aux
```

텍스트 설명: 전송 모드(Transport Mode)는 원래 IP 헤더를 그대로 두고 그 뒤의 내용만 보호하며, 주로 두 호스트가 직접 통신할 때 쓴다. 터널 모드(Tunnel Mode)는 원래 패킷 전체를 보호한 뒤 게이트웨이 주소를 담은 새 IP 헤더로 감싸며, 사업장 간 VPN(Site-to-Site VPN)처럼 게이트웨이 사이에서 쓴다. 터널 모드에서는 게이트웨이 뒤의 사내망 구간이 IPsec으로 보호되지 않는다. "내용만 보호"는 ESP 기준이며, AH는 전송 모드에서도 원래 IP 헤더의 바뀌지 않는 필드를 인증한다.

- 모드 선택은 고정 규칙이 아니라 구성에 따른다. 호스트가 직접 터널 모드를 쓰는 원격 접속 VPN(Remote Access VPN)도 흔하다.
- 중간에 NAT가 있으면 ESP를 UDP(User Datagram Protocol)로 한 번 더 감싸 통과시킨다. IKE는 UDP 500으로 시작해 NAT를 감지하면 UDP 4500으로 옮기고, ESP도 UDP 4500에 감싸 보낸다([5.1 IPsec 구성과 점검 항목](#51-ipsec-구성과-점검-항목)).
- IPsec은 정책과 키 관리(Key Management)가 복잡해 설정 오류가 잦다. 약한 사전 공유 키(PSK:Pre-Shared Key), 오래된 알고리즘 허용, 너무 넓은 보호 대상이 흔한 결함이다.
- 원격 접속과 사업장 간 연결에서의 쓰임은 [Secure Communication Channels](secure-communication-channels.md)에서 다룬다.

### 3.2 SSH

SSH는 **원격 로그인, 명령 실행, 파일 전송, 포트 전달(Port Forwarding)을 암호화된 채널로 제공하는 프로토콜**이다. 평문으로 비밀번호를 보내던 원격 로그인 도구를 대체했다.

| 계층 | 하는 일 |
|------|---------|
| 전송 계층 | 서버 인증(호스트 키(Host Key)), 키 교환, 암호화와 무결성 |
| 사용자 인증 | 공개키, 비밀번호, 호스트 기반(*RFC 4252*), 키보드 대화형(*RFC 4256*) 등으로 사용자 확인 |
| 연결 계층(Connection Protocol) | 하나의 암호화 채널 안에 여러 세션·포트 전달을 다중화(Multiplexing) |

SSH의 보안은 **서버 신원(Identity) 확인과 키 관리**에서 갈린다.

| 약점 | 결과 | 대응 |
|------|------|------|
| 처음 접속 때 호스트 키를 확인 없이 수락 | 중간자가 자기 키를 내밀어도 알아채지 못함 | 호스트 키를 미리 배포하거나 인증서로 서명, 키 변경 경고를 무시하지 않음 |
| 비밀번호 인증 허용 | 무차별 대입(Brute Force)·자격 증명(Credential) 재사용 공격 | 공개키·인증서 기반 인증, 필요 시 다중 인증(MFA:Multi-Factor Authentication) |
| 관리되지 않는 사용자 키 | 퇴사자·옛 시스템의 키가 계속 유효 | 키 목록 관리, 만료가 있는 SSH 인증서, 주기적 회수 |
| 포트 전달 허용 | SSH 채널이 방화벽을 우회하는 터널이 됨 | 필요한 계정만 전달 허용, 점프 서버(Jump Server)에서 통제 |
| 에이전트 전달(Agent Forwarding) | 개인키는 넘어가지 않지만, 중간 서버가 침해되면 전달된 에이전트로 사용자 대신 서명을 요청해 연결이 유지되는 동안 다른 서버에 인증할 수 있음 | 꼭 필요한 경우만, 점프 호스트 기능으로 대체 |
| 오래된 알고리즘·옛 프로토콜판 허용 | 약한 암호로 협상 | 현행 알고리즘만 허용하도록 서버·클라이언트 설정 |

- SSH 계정은 대부분 특권 접근이다. 접근 승인·기록·회수는 [PAM](../access-control/pam.md)에서 다룬다.

### 3.3 TLS의 위치와 한계

TLS는 TCP(Transmission Control Protocol) 위에서 **두 애플리케이션 끝점 사이의 통신을 보호**한다. 동작 원리는 [TLS Overview](../cryptography/tls-overview.md)에 있고, 여기서는 네트워크 구성 관점의 한계를 본다.

| 한계 | 내용 | 대응 |
|------|------|------|
| 종단 위치 | 부하 분산기·리버스 프록시·CDN(Content Delivery Network)에서 TLS가 끝나면, 그 뒤 서버까지는 처음 연결의 보호 범위 밖이다 | 내부 구간의 위험과 보호 요구에 따라 TLS 재적용·mTLS(mutual TLS)·접근 통제를 정하고, 종단 지점(Termination Point) 목록 관리 |
| 보이는 정보 | IP 주소·포트·패킷 크기·통신량·시간은 관찰할 수 있다. 접속할 서버 이름(SNI:Server Name Indication)은 ClientHello에서 보이며, ECH(Encrypted Client Hello, *RFC 9849*)를 적용해야 보호된다. ECH를 써도 IP·크기·시간 같은 정보는 남는다 | 메타데이터 노출을 전제로 설계 |
| 검사와의 충돌 | 내용 검사(Content Inspection)를 위해 TLS를 중간에서 풀고 다시 묶으면(TLS 검사(TLS Inspection)), 그 장비가 모든 평문을 보는 고가치 표적(High-value Target)이 된다 | 검사 대상 최소화, 검사 장비의 인증서 검증·키 보호 |
| 인증서 검증 누락 | 클라이언트가 인증서를 확인하지 않으면 암호화돼도 중간자 공격(MITM:Man-in-the-Middle)이 가능하다 | 검증 끄기 금지, 내부 CA(Certificate Authority) 관리 |

- QUIC은 UDP 위에서 TLS 1.3 핸드셰이크를 통합해 같은 보호를 제공한다. UDP 443을 막으면 HTTP/3 연결이 실패해 브라우저가 TCP 443 기반 HTTPS로 대체 연결(Fallback)하는 경우가 많고, 허용하면 UDP 443 흐름도 TCP와 같은 수준으로 통제·기록해야 한다.

### 3.4 DNS 보안

DNS(Domain Name System)는 거의 모든 통신의 첫 단계라서, 위조되면 뒤의 통신이 통째로 엉뚱한 곳으로 간다. DNS 보안에는 **성격이 다른 두 가지 보호**가 있다.

| 기술 | 보호하는 것 | 보호하지 않는 것 |
|------|-------------|------------------|
| DNSSEC | 응답 데이터의 출처 인증과 무결성. 영역 소유자(Zone Owner)가 레코드에 서명하고, 검증하는 리졸버(또는 직접 검증하는 단말)가 신뢰 앵커(Trust Anchor)에서 시작해 상위 영역(Parent Zone)에서 이어지는 서명 사슬(Chain of Trust)로 확인 | 기밀성(질의·응답 내용은 보인다), 서명하지 않은 영역(Unsigned Zone), 검증하지 않는 리졸버 뒤의 구간 |
| 암호화 DNS (DoT(DNS over TLS)·DoH(DNS over HTTPS)) | 단말과 리졸버 사이 전송 구간의 기밀성과 무결성. 리졸버의 신원은 인증서와 서버 이름을 실제로 검증하는 구성일 때만 확인된다 | 리졸버가 받은 데이터 자체의 진위(그건 DNSSEC의 몫), 리졸버 운영자에 대한 노출 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["단말"] --- E(["암호화 DNS<br>DoT·DoH"]) --> R["리졸버"]
    R --- V(["DNSSEC 서명 검증"]) --> A["권한 있는<br>네임서버"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class E,V aux
```

텍스트 설명: 단말과 리졸버 사이는 암호화 DNS가 엿보기와 변조를 막고, 리졸버는 권한 있는(Authoritative) 네임서버에서 받은 응답의 DNSSEC 서명을 검증해 데이터가 진짜인지 확인한다. 두 기술은 서로 다른 구간과 위협을 맡아 함께 쓴다.

- 단말이 직접 검증하는 구성도 가능하지만, 리졸버만 검증하고 단말은 결과만 받는 일반 구성에서는, 단말과 리졸버 사이 구간을 따로 보호해야 위조를 막을 수 있다.
- 기업망에서는 애플리케이션이 외부 DoH 서비스로 직접 질의하면 사내 DNS 정책·로그를 우회한다. 사내 리졸버 사용을 정책으로 정하고, 허용되지 않은 외부 리졸버로의 흐름을 통제한다.
- 내부 이름을 외부에 노출하지 않도록 내부·외부 이름 해석을 분리한다. DNS 터널링 같은 공격은 [Network Attacks](network-attacks.md)에서 다룬다.

### 3.5 라우팅 보안

라우팅 프로토콜은 **"이 주소로 가려면 이쪽으로"라는 정보를 장비끼리 주고받는다.** 대부분 이웃이 보낸 정보를 믿는 구조라, 잘못된 정보 하나가 넓은 범위의 트래픽을 바꾼다.

| 구간 | 위협 | 보호 수단 |
|------|------|-----------|
| 조직 내부 라우팅 | 허가되지 않은 장비가 경로 정보를 주입 | 라우팅 프로토콜의 이웃 인증(Neighbor Authentication), 사용자 포트에서 라우팅 프로토콜 차단, 경로 필터(Route Filter) |
| 조직 간 라우팅 (BGP:Border Gateway Protocol) | 남의 주소를 자기 것처럼 알리는 경로 하이재킹(Route Hijacking), 잘못된 설정으로 인한 경로 누출(Route Leak) | 이웃 세션 보호, 경로 필터링, RPKI(Resource Public Key Infrastructure) 기반 출발지 검증(Route Origin Validation) |
| 라우팅 세션 자체 | 위조 패킷으로 세션을 끊거나 가로챔 | 세션 인증, 이웃에서 온 패킷인지 확인하는 기법 |

- RPKI 기반 출발지 검증은 **경로를 처음 알린 AS(Autonomous System)가 그 주소를 알릴 권한이 있는지**를 확인한다. 경로 전체가 정당한지는 확인하지 않으므로, 경로 중간을 위조하는 공격은 막지 못한다. AS 경로 전체를 서명·검증하는 BGPsec은 출발지 검증을 대체하지 않고 보완하며, 실제로 쓰려면 경로에 참여하는 AS들의 상호 운용·키 관리·배치가 필요하다. BGPsec도 실제 패킷이 지나는 경로나 경로상 AS의 정직한 동작까지 보장하지는 않는다.
- 출발지 검증은 주소 소유자가 RPKI에 권한 정보(ROA:Route Origin Authorization)를 등록하고, 경로를 받는 쪽이 검증을 켜야 효과가 있다. 한쪽만으로는 동작하지 않는다.
- 위조 출발지 주소 필터링은 [Network Security Fundamentals 5.2 주소 범위와 특수 주소](network-security-fundamentals.md#52-주소-범위와-특수-주소)에 있다.

### 3.6 시간 동기화 보안

시간은 보안 기능의 공통 기반이다. 인증서와 토큰의 유효 기간, 로그의 순서, 일회용 비밀번호, 재전송 방지가 모두 시각에 의존한다.

| 시각이 틀어지면 | 결과 |
|-----------------|------|
| 앞당겨지거나 늦춰짐 | 만료된 인증서·토큰을 유효하다고 판단하거나, 유효한 것을 거부 |
| 장비마다 다름 | 사고 때 로그 순서를 맞출 수 없어 분석이 틀어짐 |
| 공격자가 조작 | 시간 기반 일회용 비밀번호와 재전송 방지 우회, 서비스 장애 |

- NTP(Network Time Protocol) 버전 4에는 대칭키 인증(Symmetric Key Authentication) 기능이 있지만, 별도 설정 없이 인증 없이 쓰이는 경우가 많아 위조 시간 응답에 취약하다. NTS(Network Time Security)는 TLS로 서버를 인증하고 키를 설정한 뒤, NTP 패킷을 인증하고 NTS 관련 필드를 암호화해 보호한다. NTS는 통신을 보호할 뿐 시간 서버가 옳은 시간을 주는지까지 보장하지는 않으므로 여러 시간원(Time Source)을 함께 쓴다.
- 여러 시간원을 쓰고, 내부 장비는 지정한 내부 시간 서버에서만 시간을 받도록 한다. 정밀 시간이 필요한 통신·산업망에서는 *IEEE 1588* 정밀 시간 프로토콜(PTP:Precision Time Protocol)을 쓰며, 별도의 보호 설계가 필요하다.
- 로그 시각 형식과 시간대 문제는 [Security Logging](../security-operations/security-logging.md)에 있다.

### 3.7 관리 프로토콜과 평문 프로토콜의 대체

장비 관리 통신은 관리자 자격 증명과 장비 설정을 실어 나른다. 평문으로 오가면 한 번의 도청으로 망 전체의 관리 권한이 넘어간다.

| 용도 | 평문·약한 프로토콜 | 보안 대안 |
|------|---------------------|-----------|
| 원격 로그인 | Telnet, rlogin | SSH |
| 파일 전송 | FTP(File Transfer Protocol) | FTP에 TLS를 적용한 FTPS, 또는 SSH 기반의 SFTP(SSH File Transfer Protocol)·SCP(Secure Copy Protocol). 셋은 구조와 기능이 다른 별개 프로토콜이다 |
| 장비 이미지·설정 배포 | TFTP(Trivial File Transfer Protocol, 인증 없음) | SFTP나 HTTPS 같은 보안 전송. 기능과 동작이 TFTP와 다르므로 장비 지원 여부를 확인 |
| 장비 감시 | SNMP(Simple Network Management Protocol) v1·v2c (평문 커뮤니티 문자열(Community String)) | SNMPv3, 보안 수준(Security Level)은 인증과 암호화를 모두 쓰는 authPriv |
| 장비 설정 | 웹 관리 화면(HTTP) | HTTPS, SSH 위의 NETCONF(Network Configuration Protocol), HTTPS 위의 RESTCONF |
| 로그 전송 | UDP syslog | TLS를 쓰는 syslog |
| 디렉터리 조회 | 평문 LDAP(Lightweight Directory Access Protocol) | TLS 위의 LDAP(LDAPS) 또는 StartTLS |
| 웹 | HTTP | HTTPS |

- 보안 대안이 있어도 **평문 방식이 함께 켜져 있으면** 공격자는 약한 쪽을 쓴다. 대안을 켜는 것과 평문 방식을 끄는 것은 별개의 작업이다.
- SNMPv3의 보안 수준은 인증·암호화 없음(noAuthNoPriv), 인증만(authNoPriv), 인증과 암호화(authPriv) 세 가지다. 인증만 쓰는 설정도 가능하므로 보안 수준을 명시적으로 확인한다. *RFC 3414*가 정의한 초기 알고리즘(MD5·SHA-1 기반 인증, DES 암호화)은 현재 기준에 맞지 않을 수 있어, 구현이 지원하는 더 강한 알고리즘을 고른다.
- 일부 구현의 `scp` 명령은 내부적으로 SFTP 프로토콜을 쓴다. 명령 이름과 실제 프로토콜을 구분해 점검한다.
- 오래된 장비가 평문만 지원하면 관리망 분리와 접근 출발지 제한으로 보완하고, 교체 계획을 세운다([Network Segmentation 3.5 관리망 분리](../security-architecture/network-segmentation.md#35-관리망-분리)).

### 3.8 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web | CDN·부하 분산기 뒤 내부 구간의 TLS, DoH를 포함한 브라우저 DNS 설정, QUIC(HTTP/3) 허용 정책 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 사업장과 클라우드를 잇는 IPsec VPN, 관리형 DNS의 DNSSEC 서명, 사업자 시간 서비스, 관리 API의 TLS → [Cloud Security](../../cloud-security/README.md) |
| 5G | 기지국과 코어 사이, 사업자 간 구간의 IPsec·TLS 보호, 코어 NF(Network Function) 간 TLS, 기지국의 정밀 시간 동기화. 인터페이스마다 보호 방식과 적용 조건이 다르다 → [5G Security](../../5g-security/README.md) |
| AI | 모델 서빙 API의 TLS, 학습 클러스터 노드 간 통신 보호, 외부 모델 API로 가는 DNS·TLS 흐름의 통제 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

보안 프로토콜은 **켜 두었다는 사실보다 어떻게 설정했는가**가 결과를 가른다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 보안판을 켜고 평문 방식을 그대로 둠 | 공격자가 평문 쪽으로 접속하거나 하위 방식으로 유도(Downgrade) | 평문 서비스·포트 비활성화, 정기 스캔으로 확인 |
| 터널 끝점 뒤를 보호 구간으로 착각 | 게이트웨이·부하 분산기 뒤 내부 구간에서 평문 노출 | 보호 구간 지도 작성, 내부 구간 별도 보호 |
| 인증서·호스트 키 검증 생략 | 암호화된 채 중간자에게 연결 | 검증 강제, 키 변경 경고 처리 절차 |
| 약한 사전 공유 키·오래된 알고리즘 허용 | 협상 단계에서 약한 보호로 떨어지거나 키 추측 | 인증서 기반 인증, 현행 알고리즘만 허용 |
| SSH 포트 전달·에이전트 전달 무제한 | SSH가 통제 우회 터널이 되거나 키 대리 사용 | 계정별 제한, 점프 서버에서 통제·기록 |
| DNSSEC을 서명만 하고 검증하지 않음(또는 그 반대) | 위조 응답을 그대로 받음 | 서명과 검증을 짝으로 운영, 키 교체(Key Rotation) 절차 |
| 외부 암호화 DNS 무통제 | 사내 DNS 정책·로그 우회, 유출 통로 | 사내 리졸버 지정, 허용되지 않은 리졸버 흐름 통제 |
| 라우팅 이웃 무인증·필터 없음 | 경로 주입(Route Injection)·하이재킹으로 대규모 가로채기 | 이웃 인증, 경로 필터, RPKI 출발지 검증 |
| 시간원 하나, 인증 없음 | 시각 조작으로 인증서·토큰 판단 오류, 로그 순서 혼란 | 여러 시간원, 인증된 시간 동기화 |
| SNMP v1·v2c 기본 커뮤니티 문자열 | 장비 정보 노출, 쓰기 권한이면 설정 변경 | SNMPv3 인증·암호화, 관리망에서만 허용 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 IPsec 구성과 점검 항목

| 요소 | 내용 | 점검에서 볼 점 |
|------|------|---------------|
| 보안 정책 데이터베이스(SPD:Security Policy Database) | 트래픽별로 보호·통과·폐기(PROTECT·BYPASS·DISCARD)를 정함 | 보호 대상이 필요한 범위로 좁은가, 예상 밖 통과 규칙은 없는가 |
| 보안 연관 데이터베이스(SAD:Security Association Database) | 수립된 SA의 키·알고리즘·수명 | SA 수명과 키 갱신(Rekeying) 주기 |
| IKEv2 인증 | 인증서 또는 사전 공유 키, EAP(Extensible Authentication Protocol) | 사전 공유 키의 길이·공유 범위, 인증서 검증 |
| ESP | SA 구성에 따른 기밀성·무결성·재전송 방지 | 인증 없는 암호화만 쓰는 구성이 없는가, 기밀성이 필요한 흐름에 암호화가 켜져 있는가, 현행 알고리즘 |
| NAT 통과(NAT Traversal) | ESP를 UDP 4500으로 감싸 NAT를 통과 (*RFC 3948*). IKE는 UDP 500에서 시작해 NAT 감지(NAT Detection) 후 4500으로 이동 | UDP 500·4500 허용 범위 |

- 규격: *RFC 4301*(보안 구조), *RFC 4303*(ESP), *RFC 4302*(AH), *RFC 7296*(IKEv2). 구현·구성 지침은 *NIST SP 800-77 Rev. 1*.
- 알고리즘 선택 기준은 [Cryptography](../cryptography/README.md)의 각 문서를 따른다. 이 문서는 특정 알고리즘 목록을 고정하지 않는다.

### 5.2 DNSSEC 레코드

| 레코드 | 역할 |
|--------|------|
| DNSKEY | 영역의 공개키(Zone Public Key) |
| RRSIG | 이름과 유형이 같은 레코드 묶음(RRset)에 대한 디지털 서명(Digital Signature) |
| DS(Delegation Signer) | 상위 영역에 두는 하위 영역 DNSKEY 레코드의 다이제스트. 서명 사슬의 연결 고리 |
| NSEC·NSEC3 | 이름이 존재하지 않음을 서명으로 증명. NSEC은 영역 안 이름을 차례로 알아낼 수 있게 해, NSEC3은 이름을 해시해 열거를 어렵게 하지만, 흔한 이름을 사전 대입(Dictionary Attack)해 해시를 비교하는 추측까지 막지는 못한다(완화이지 방지가 아님) |

- 규격: *RFC 4033*·*RFC 4034*·*RFC 4035*(DNSSEC), *RFC 5155*(NSEC3), *RFC 7858*(DoT), *RFC 8484*(DoH).
- 운영에서 흔한 장애는 키 교체 중 상위 영역의 DS와 하위 영역 키가 어긋나는 것이다. 검증하는 리졸버는 이때 응답을 검증 실패(Bogus)로 처리해 그 영역을 해석하지 못한다. 새 키를 먼저 게시하고 상위 DS 변경과 캐시 유지 시간(TTL)을 고려한 뒤 옛 키를 제거하는 순서를 지킨다(운영 지침 *RFC 6781*). DNSSEC은 보안 기능이면서 가용성(Availability) 위험도 가진다.

### 5.3 라우팅·시간·관리 프로토콜 규격

| 대상 | 규격 | 내용 |
|------|------|------|
| BGP 출발지 검증 | *RFC 6480*(RPKI 구조, Informational), *RFC 6811* | 경로 출발지 AS의 권한 확인 |
| BGP 경로 검증 | *RFC 8205* (BGPsec) | AS 경로 서명·검증. 참여 AS 간 배치가 필요하고 출발지 검증을 보완 |
| 라우팅 세션 보호 | *RFC 5925* (TCP-AO:TCP Authentication Option), *RFC 5082* (GTSM:Generalized TTL Security Mechanism) | TCP 세그먼트 인증(기밀성 없음), 이웃에서 직접 온 패킷인지 TTL(Time to Live) 값으로 확인(암호학적 인증이 아닌 단일 홉 확인) |
| 도메인 간(Inter-domain) 지침 | *NIST SP 800-189* | BGP 보안, 출발지 주소 검증, DDoS(Distributed Denial of Service) 완화 |
| 시간 | *RFC 5905* (NTPv4), *RFC 8915* (NTS) | NTP와 그 인증 |
| 장비 감시 | *RFC 3414* (SNMPv3 사용자 기반 보안 모델(User-based Security Model)) | 보안 수준 세 가지(noAuthNoPriv·authNoPriv·authPriv) |
| 장비 설정 | *RFC 6241* (NETCONF), *RFC 6242* (SSH 위 NETCONF), *RFC 8040* (RESTCONF) | 구조화된 설정 관리 |
| 로그 | *RFC 5425* (syslog over TLS) | 로그 전송 보호 |
| 파일 전송 | *RFC 4217* (FTP over TLS) | FTPS. 제어 연결과 데이터 연결(Control Connection and Data Connection)의 보호를 각각 확인 |
| 디렉터리 | *RFC 4513* | LDAP 인증 방법과 TLS 적용 |

- SSH 기반 파일 전송(SFTP)은 널리 쓰이지만 IETF에서 RFC로 완결되지 않은 초안 기반 프로토콜이다. "SSH 기반"이라는 점과 FTP over TLS(FTPS)와 다른 프로토콜이라는 점을 구분한다.

### 5.4 자주 보는 포트

| 서비스 | 평문·기본 | 보안판 |
|--------|-----------|--------|
| 원격 로그인 | Telnet TCP 23 | SSH TCP 22 |
| SNMP | UDP 161, 트랩 162 (TCP도 등록되어 있으나 UDP가 일반적) | SNMPv3도 같은 포트(보안 여부는 설정) |
| syslog | UDP 514 | TLS TCP 6514 |
| DNS | UDP·TCP 53 | DoT TCP 853, DoH 443(HTTPS 기본 포트로 DoH 전용이 아님, HTTP/3이면 UDP) |
| NTP | UDP 123 | NTS 키 설정 TCP 4460, 이후 NTP는 UDP 123 |
| IKE·IPsec | — | IKE 시작 UDP 500, NAT 통과 시 IKE·ESP 모두 UDP 4500 |
| BGP | TCP 179 | 같은 포트(세션 보호는 옵션) |
| NETCONF | — | SSH TCP 830 |

- 포트는 관례이며 설정으로 바뀐다. 포트로 프로토콜을 단정하지 말고, 흐름 내용과 장비 설정으로 확인한다.

### 5.5 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 평문 프로토콜 | 장비·서버별 열린 서비스 목록, 스캔 결과 | Telnet·HTTP 관리 화면·SNMP v2c가 켜져 있음 |
| 보호 구간 | TLS·IPsec 종단 지점 목록, 그 뒤 구간의 보호 방식 | 부하 분산기 뒤 평문 |
| IPsec | 보호 정책, 인증 방식, 허용 알고리즘, SA 수명 | 짧은 사전 공유 키, 넓은 보호 대상 |
| SSH | 서버 설정(인증 방식·전달 허용·알고리즘), 키 목록과 회수 기록 | 비밀번호 인증, 주인 없는 키 |
| DNS | 서명 영역과 키 교체 절차, 리졸버 검증 설정, 외부 리졸버 흐름 통제 | 검증 꺼짐, 외부 DoH 무통제 |
| 라우팅 | 이웃 인증 설정, 경로 필터, RPKI 검증 상태 | 무인증 이웃, 필터 없음 |
| 시간 | 시간원 목록, 인증 여부, 장비 간 시각 차이 | 단일 외부 시간원, 장비 시각 불일치 |
| 관리 프로토콜 | SNMP 보안 수준, 허용 관리 출발지 | 기본 커뮤니티 문자열, 사용자망에서 접근 가능 |

## 관련 문서

- 이전: [Network Security Fundamentals](network-security-fundamentals.md)
- 다음: [Network Components & Devices](network-components.md)
- TLS 동작과 인증서 검증: [TLS Overview](../cryptography/tls-overview.md)
- 키 합의: [Key Exchange](../cryptography/key-exchange.md)
- 인증서와 내부 CA: [PKI & Certificates](../pki-identity/pki-certificates.md)
- 관리 계정 통제: [PAM](../access-control/pam.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *RFC 4301*, *RFC 4302*, *RFC 4303*, *RFC 7296*, *RFC 3948* | IPsec 구조, AH·ESP, IKEv2, NAT 통과 |
| *NIST SP 800-77 Rev. 1* | IPsec VPN 구성 지침 |
| *RFC 4251*, *RFC 4252*, *RFC 4253*, *RFC 4254*, *RFC 4256* | SSH 구조, 사용자 인증, 전송 계층, 연결 프로토콜, 키보드 대화형 인증 |
| *RFC 9846*, *RFC 9849* | TLS 1.3, ECH |
| *RFC 9000*, *RFC 9001* | QUIC과 TLS 통합 |
| *RFC 4033*, *RFC 4034*, *RFC 4035*, *RFC 5155*, *RFC 6781*, *RFC 7858*, *RFC 8484*, *RFC 8310* | DNSSEC, NSEC3, DNSSEC 운영, DoT, DoH, DoT 서버 인증 프로파일 |
| *RFC 4271*, *RFC 6480*, *RFC 6811*, *RFC 8205*, *RFC 5925*, *RFC 5082*, *NIST SP 800-189* | BGP, 라우팅 보안 |
| *RFC 5905*, *RFC 8915*, *IEEE 1588* | 시간 동기화와 보호 |
| *RFC 3414*, *RFC 6241*, *RFC 6242*, *RFC 8040*, *RFC 5425*, *RFC 4217*, *RFC 4513* | 관리·로그·파일 전송·디렉터리 프로토콜 |

- 질문 표, 보호 계층 표, 캡슐화 영향 표, IPsec 모드 그림, SSH 약점 표, TLS 한계 표, DNS 보호 비교 표·그림, 라우팅 표, 시간 표, 평문 대체 표, 실수 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
