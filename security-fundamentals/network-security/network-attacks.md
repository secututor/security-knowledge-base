# Network Attacks (네트워크 공격)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), BCP=IETF 모범 관행 문서(Best Current Practice), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers), MITRE=미국 비영리 연구기관

## 1. 개요 (What)

네트워크 공격(Network Attack)은 **패킷, 주소, 경로, 이름 해석, 연결 자원처럼 네트워크가 동작하는 방식 자체를 이용해 통신을 엿보거나, 가로채거나, 바꾸거나, 멈추게 하는 공격**이다.
공격자는 애플리케이션의 버그를 찾기 전에 네트워크에서 먼저 정보를 모으고(정찰), 통신 경로에 끼어들고(중간자), 서비스를 마비시킨다(서비스 거부(DoS:Denial of Service)).

많은 네트워크 프로토콜은 **서로 믿을 수 있는 소수의 기관이 쓰던 시절에 설계**되었다. 그래서 "보낸 사람이 정말 그 주소인가", "이 응답이 내가 물은 질문의 답인가", "이 경로 광고(Route Advertisement)가 정당한가"를 확인하지 않는 경우가 많다. 네트워크 공격의 대부분은 이 확인의 빈틈을 이용한다.

| 공격 유형 | 노리는 것 | 이 문서에서 |
|-----------|-----------|-----------|
| 정찰·스캐닝 | 공격할 대상의 목록 | [3.1 정찰과 스캐닝](#31-정찰과-스캐닝) |
| 도청 | 통신 내용 | [3.2 도청](#32-도청) |
| 스푸핑 | 신원(Identity)과 응답의 진위 | [3.3 스푸핑](#33-스푸핑) |
| 중간자 공격(MITM:Man-in-the-Middle) | 통신 경로 | [3.4 중간자 공격](#34-중간자-공격) |
| 세션 탈취(Session Hijacking) | 이미 인증된 연결 | [3.5 세션 탈취](#35-세션-탈취) |
| 서비스 거부 | 가용성(Availability) | [3.6 서비스 거부와 증폭](#36-서비스-거부와-증폭) |
| 라우팅 공격 | 인터넷·내부망의 경로 | [3.7 라우팅 공격](#37-라우팅-공격) |
| 2계층 공격 | 스위치와 같은 링크 안의 통신 | [3.8 2계층 공격](#38-2계층-공격) |

- 피싱·인증 중계(Authentication Relay)·토큰 탈취(Token Theft) 같은 신원 공격은 [Identity Attacks](../pki-identity/identity-attacks.md)에, HTTP·API 수준의 공격은 [Web & Application Security](../web-app-security/README.md)에, 무선 고유의 공격(가짜 접속점(Rogue Access Point)·인증 해제(Deauthentication))은 [Wireless & Mobile Network Security 3.4 무선 고유의 공격](wireless-security.md#34-무선-고유의-공격)에 있다. 이 문서는 패킷·경로·이름 해석·가용성을 노리는 네트워크 공격을 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 공격이 노리는 것

| 보안 목표 | 깨지는 방식 | 대표 공격 |
|-----------|-------------|-----------|
| 기밀성 (Confidentiality) | 통신 내용이나 구조가 노출 | 도청, 중간자 공격, 정찰 |
| 무결성 (Integrity) | 통신 내용·주소·경로가 바뀜 | 스푸핑, 중간자 공격, DNS(Domain Name System) 캐시 오염(Cache Poisoning), 경로 위(On-path)조(Route Forgery) |
| 가용성 | 통신이나 서비스가 멈춤 | 서비스 거부(DoS), 분산 서비스 거부(DDoS:Distributed Denial of Service), 경로 가로채기(Route Hijacking) |
| 인증 | 다른 주체로 위장 | 주소 위조(Address Spoofing), 세션 탈취 |

### 2.2 왜 가능한가

| 근본 원인 | 설명 | 예 |
|-----------|------|----|
| 출처를 확인하지 않는 프로토콜 | 메시지에 보낸 이를 증명하는 장치가 없음 | ARP(Address Resolution Protocol), 기본 DNS 응답, 기본 BGP(Border Gateway Protocol) 경로 광고, DHCP(Dynamic Host Configuration Protocol) |
| 위조할 수 있는 주소 | 출발지 주소를 보낸 쪽이 적어 넣음 | UDP(User Datagram Protocol) 패킷의 출발지 IP 주소, 링크 주소 |
| 같은 매체·같은 영역 안의 신뢰 | 같은 링크나 내부망에 있으면 믿음 | 같은 VLAN(Virtual Local Area Network) 안의 ARP, 내부망 평문 관리 프로토콜 |
| 한정된 자원 | 연결 상태·대역폭·처리량에 한계가 있음 | 연결 대기 표(Connection Backlog), 회선 대역폭, 서버의 연결 수 |
| 요청보다 큰 응답 | 작은 요청에 큰 응답을 돌려주는 서비스 | 공개된 DNS 재귀 서버(Recursive Resolver), 일부 UDP 서비스 |
| 평문 통신 | 암호화하지 않아 엿들으면 바로 읽힘 | 평문 관리 프로토콜, 평문 웹·메일 |

- 보안 프로토콜(IPsec:Internet Protocol Security·TLS:Transport Layer Security·SSH:Secure Shell·DNSSEC:DNS Security Extensions·RPKI:Resource Public Key Infrastructure)은 이 빈틈의 일부를 메운다. 그러나 **켜지 않았거나, 검증을 끄거나, 보호 범위 밖**이면 같은 공격이 그대로 통한다. 프로토콜별 보호 범위는 [Secure Network Protocols](secure-network-protocols.md)에 있다.

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 정찰과 스캐닝

정찰(Reconnaissance)은 공격 대상의 주소, 열린 서비스, 소프트웨어 종류와 버전, 조직 구조를 알아내는 단계다.

| 방식 | 내용 | 흔적 |
|------|------|------|
| 수동 정찰(Passive Reconnaissance) | 공개 DNS 기록, 인증서 발급 공개 기록(Certificate Transparency), 검색 엔진, 인터넷 전체를 상시 스캔하는 공개 서비스의 결과를 조회 | 대상 조직의 장비에 거의 남지 않음 |
| 호스트 탐색(Host Discovery) | 주소 대역에 응답 요청을 보내 살아 있는 호스트를 찾음 | 짧은 시간의 대량 요청 |
| 포트 스캔 (Port Scanning) | 여러 포트에 연결을 시도해 열린 서비스를 찾음. 연결을 끝까지 맺지 않고 응답만 보는 방식도 있음 | 여러 포트·여러 호스트로 향하는 실패한 연결 |
| 서비스·버전 식별(Service and Version Detection) | 응답 배너와 동작 특징으로 소프트웨어와 버전을 추정 | 비정상적인 요청 형태 |
| 운영체제 추정(OS Fingerprinting) | 패킷 응답의 미세한 차이로 운영체제를 추정 | 특이한 플래그 조합의 패킷 |

- 인터넷에 노출된 서비스는 **공격자가 스캔하기 전에 이미 공개 스캔 서비스의 목록에 올라 있다**고 보는 편이 안전하다. 조직이 먼저 자기 노출 범위를 알아야 한다.
- 스캔을 완전히 막을 수는 없다. 노출 서비스를 줄이고, 배너에서 불필요한 버전 정보를 빼고, 스캔을 탐지해 다음 단계 공격의 조짐으로 다룬다.

### 3.2 도청

도청(Sniffing, Eavesdropping)은 통신을 몰래 엿듣는 것이다. 평문 프로토콜이면 비밀번호와 데이터가 그대로 보이고, 암호화되어 있어도 누가 누구와 언제 얼마나 통신하는지(메타데이터)는 보인다.

| 환경 | 공격자가 필요한 것 |
|------|--------------------|
| 공유 매체(Shared Medium) (무선, 예전 허브) | 신호 수신만으로 충분 |
| 스위치 환경 | 스위치는 목적지 포트로만 프레임을 보내므로, 미러 포트 설정을 얻거나 ARP 스푸핑·MAC(Media Access Control) 플러딩으로 트래픽을 자기에게 오게 만들어야 함 |
| 사업자·중간 경로 | 회선이나 중간 장비에 대한 접근, 또는 경로를 자기 쪽으로 돌리기 |

- 대응의 중심은 **암호화**다. 내부망이라도 관리 프로토콜과 업무 통신을 암호화한다. 스위치 보호 기능은 도청을 위한 준비 단계(ARP 스푸핑·MAC 플러딩)를 막는다([3.8 2계층 공격](#38-2계층-공격)).

### 3.3 스푸핑

스푸핑(Spoofing)은 **다른 주체의 주소나 이름, 응답을 흉내 내는 공격**이다.

| 대상 | 방법 | 결과 | 대표 대응 |
|------|------|------|-----------|
| IP 주소 | 출발지 주소를 다른 주소로 적어 보냄 | 응답은 진짜 주소로 가므로 경로 밖(Off-path)의 공격자는 대개 응답을 받지 못함(경로 위 공격자는 볼 수 있음). 반사·증폭 공격과 주소 기반 신뢰 우회에 쓰임 | 진입·출구(Ingress·Egress)의 출발지 주소 필터링(*BCP 38*) |
| ARP | 다른 호스트(보통 기본 게이트웨이)의 IP에 자기 링크 주소를 대응시키는 위조 응답으로 피해자의 ARP 캐시를 오염시킴. ARP에는 보낸 이를 인증하는 기능이 없음 | 같은 링크의 트래픽이 공격자에게 옴(중간자 공격의 준비) | 동적 ARP 검사(Dynamic ARP Inspection) 같은 스위치 기능, 고정 대응표(중요 장비), 탐지 |
| DNS | 진짜 응답보다 먼저 질의 조건에 맞는 가짜 응답을 보내 재귀 서버의 캐시에 가짜 기록을 넣음(캐시 오염(Cache Poisoning)) | 사용자가 가짜 서버로 접속 | 질의 식별값(Query ID)·출발지 포트 무작위화(Source Port Randomization), DNSSEC 검증, 암호화 DNS |
| DHCP | 가짜 DHCP 서버가 주소 제안(DHCPOFFER)을 보내고, 단말이 그 제안을 고르면 기본 게이트웨이·DNS 서버를 공격자 주소로 배정(단말은 여러 제안 중 하나를 고르므로 먼저 응답한다고 항상 선택되지는 않음) | 단말의 트래픽이 공격자를 거침 | DHCP 응답을 허용 포트로만 받는 스위치 기능(DHCP Snooping) |
| 링크 주소 | 다른 기기의 링크 주소를 흉내 냄 | 링크 주소 기반 허용 목록(Allowlist) 우회 | 링크 주소를 신원으로 쓰지 않음 → [Network Access Control & Endpoint Security 3.4 802.1X를 쓰지 못하는 기기](network-access-control.md#34-8021x를-쓰지-못하는-기기) |

- DNS 캐시 오염이 성공하려면 위조 응답이 질의 이름·유형·클래스, 질의 식별값, 응답의 출발지 주소와 포트 같은 여러 조건을 맞춰야 한다. *RFC 5452*는 질의 식별값과 출발지 포트를 예측하기 어렵게 해 위조를 어렵게 하지만 원리적으로 불가능하게 하지는 않는다. 응답 데이터의 출처와 무결성을 암호로 확인하는 것은 별도 메커니즘인 DNSSEC 검증이다.
- 동적 ARP 검사, DHCP Snooping 같은 스위치 보호 기능은 표준 프로토콜이 아니라 장비 제조사가 구현한 기능이며 이름과 동작이 장비마다 다르다.

### 3.4 중간자 공격

중간자 공격(MITM)은 **두 통신 당사자 사이에 끼어들어 내용을 엿보거나 바꾸면서, 양쪽이 서로 직접 통신한다고 믿게 하는 공격**이다. 업계에서는 Adversary-in-the-Middle이라고도 부른다.

먼저 경로에 끼어들 위치를 확보하고, 그다음 보호 장치를 우회한다.

| 단계 | 방법 |
|------|------|
| 위치 확보 | ARP 스푸핑, 가짜 DHCP, DNS 위조, 가짜 무선 접속점, 경로 위조(BGP), 감염된 프록시·라우터 |
| 보호 우회 | 평문 통신이면 바로 성공. 암호 통신이면 사용자가 인증서 경고를 무시하게 하거나, 인증서 검증을 하지 않는 클라이언트를 노리거나, 암호화되지 않은 첫 요청을 가로채 계속 평문으로 머물게 함(SSL Stripping) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant V as 피해 단말
    participant A as 공격자
    participant G as 기본 게이트웨이
    A->>V: 게이트웨이 IP = 공격자 링크 주소 (위조 ARP)
    A->>G: 피해 단말 IP = 공격자 링크 주소 (위조 ARP)
    V->>A: 외부로 가는 트래픽
    A->>G: 그대로 전달 (엿보기·변조)
    G->>A: 응답
    A->>V: 그대로 전달
    Note over V,A: 암호 통신이면 인증서 검증이<br>이 공격을 드러낸다
```

텍스트 설명: 공격자는 같은 링크에서 피해 단말에게는 "게이트웨이 주소가 내 링크 주소"라는 위조 ARP 응답을, 게이트웨이에게는 "피해 단말 주소가 내 링크 주소"라는 위조 응답을 보낸다. 그 뒤 양쪽 트래픽이 공격자를 거치고, 공격자는 내용을 엿보거나 바꾼 뒤 그대로 넘겨 통신이 정상처럼 보이게 한다. 통신이 TLS로 보호되고 클라이언트가 인증서를 제대로 검증하면 공격자는 내용을 읽을 수 없고, 가짜 인증서를 내밀면 검증에서 드러난다. 이 흐름은 설명용으로 단순화했다.

- 중간자 공격에 대한 가장 강한 대응은 **위치 확보를 막는 것보다 끝점 사이의 인증된 암호화**다. 공격자가 경로에 있어도 TLS·SSH·IPsec의 상대 인증(Peer Authentication)이 제대로 동작하면 내용을 읽거나 바꿀 수 없다. 인증서 검증의 세부는 [TLS Overview](../cryptography/tls-overview.md)에 있다.
- 웹에서 HTTPS(Hypertext Transfer Protocol Secure)만 쓰게 하는 설정(HSTS:HTTP Strict Transport Security)은 브라우저가 그 도메인의 정책을 이미 알고 있을 때 HTTP 요청을 HTTPS로 바꿔, 평문 요청을 가로채 계속 평문에 머물게 하는 공격을 막는다. 정책을 아직 받지 않은 첫 방문은 보호되지 않으므로, 브라우저에 미리 탑재된 목록(HSTS Preload) 등록으로 보완한다(*RFC 6797*).

### 3.5 세션 탈취

세션 탈취(Session Hijacking)는 **이미 인증이 끝난 연결이나 세션을 가로채 그 사용자로 행동하는 공격**이다.

| 수준 | 방법 | 대응 |
|------|------|------|
| TCP(Transmission Control Protocol) 연결 | 연결의 순서 번호(Sequence Number)를 맞혀 위조 패킷을 끼워 넣거나 연결을 끊음 | 예측하기 어려운 초기 순서 번호(*RFC 6528*, 현대 운영체제 기본), 인증된 암호화·무결성 보호로 위조 패킷 거부 |
| 애플리케이션 세션 | 평문 통신에서 세션 쿠키·토큰을 엿들어 재사용 | 모든 구간 TLS, 쿠키의 Secure 속성, 토큰 수명 단축 |
| 원격 관리 세션 | 평문 원격 접속 프로토콜의 세션에 명령을 끼워 넣음 | SSH 같은 암호화 프로토콜로 교체 |

- 순서 번호 무작위화는 경로 밖 공격자가 번호를 추측하기 어렵게 하는 방어다. 경로 위의 공격자는 번호를 그대로 보므로 무작위화로 막을 수 없고, 인증된 암호화와 무결성 보호가 필요하다. 암호화만 하고 무결성 보호가 없으면 변조 위험이 남는다.
- 단말에서 세션 쿠키를 훔치는 방식처럼 네트워크를 거치지 않는 세션 탈취는 [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)과 [Identity Attacks](../pki-identity/identity-attacks.md)에 있다.

### 3.6 서비스 거부와 증폭

서비스 거부는 **정상 사용자가 서비스를 쓰지 못하게 만드는 공격**이고, 여러 곳(보통 감염된 기기 무리인 봇넷(Botnet))에서 동시에 하면 분산 서비스 거부다.

| 유형 | 노리는 것 | 예 | 대표 대응 |
|------|-----------|----|-----------|
| 대역폭 고갈 (Volumetric) | 회선 용량 | 대량의 UDP 트래픽, 반사·증폭 공격 | 사업자·외부 방어 서비스에서 상류 차단(Upstream Filtering), CDN(Content Delivery Network)·Anycast로 분산 |
| 프로토콜·상태 고갈(Protocol / State Exhaustion) | 서버·방화벽(Firewall)의 연결 상태 표 | 연결 요청(SYN)만 보내고 마지막 확인(ACK)을 보내지 않아 반쯤 열린 연결(Half-open Connection)을 쌓는 SYN Flood, 조각 패킷(Fragmented Packets) | SYN 쿠키(연결 상태를 응답의 순서 번호에 담아 처음에는 상태를 만들지 않는 방식, 대기열이 넘칠 때 쓰는 보조 기능), SYN 캐시, 방화벽·프록시의 연결 수립 대행(SYN Proxy), 요청량 제한, 상태 표 용량·시간 제한, 상류 필터링 |
| 애플리케이션 계층 | 서버의 처리 능력 | 무거운 검색·로그인 요청의 대량 반복 | 요청량 제한, 캐시, 봇 판별 → [Web & Application Security](../web-app-security/README.md) |

**반사·증폭 공격**

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["공격자·봇넷"] --- Q(["작은 요청<br>출발지=피해자 주소"]) --> R["공개 반사 서버들<br>DNS 등 UDP 서비스"]
    R --- B(["큰 응답"]) --> V["피해자"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class Q,B aux
```

텍스트 설명: 공격자는 출발지 주소를 피해자 주소로 위조한 작은 요청을 인터넷의 공개 서비스(반사 서버(Reflector))들에 보낸다. 반사 서버들은 요청을 보낸 줄 아는 피해자에게 요청보다 훨씬 큰 응답을 보내고, 피해자의 회선이 이 응답으로 가득 찬다. 공격자의 실제 주소는 피해자 쪽에서 보이지 않는다. 이 그림은 설명용으로 단순화했다.

- **반사(Reflection)** 는 출발지를 피해자 주소로 위조한 요청을 제3자 서버에 보내 응답이 피해자에게 가게 하는 것이고, **증폭(Amplification)** 은 그중 요청보다 훨씬 큰 응답을 내는 서비스를 골라 피해 트래픽을 키우는 것이다. 반사에는 보통 출발지 주소 위조(IP Spoofing)와 응답하는 제3자 서버가 필요하고, 증폭에는 여기에 큰 응답이 더해진다. 연결 수립 없이 응답하는 UDP가 흔히 악용되지만 UDP에만 한정되지는 않으며, 누구에게나 응답하는 공개 서버가 흔한 악용 대상이다. 증폭 비율은 프로토콜과 서버 설정마다 크게 다르다.
- 조직이 할 일은 둘이다. **자기 망이 반사 서버가 되지 않게**(인터넷 전체에 열린 재귀 DNS를 제한하고 불필요한 UDP 서비스의 외부 노출을 줄임. 권한 DNS(Authoritative DNS)처럼 공개해야 하는 서비스는 유지하되 응답량을 제한) 하고, **자기 망에서 위조 출발지 패킷이 나가지 않게**(조직 주소 대역에 맞지 않는 출발지를 출구에서 차단하는 Egress 출발지 주소 검증) 한다.
- 대규모 공격은 조직 회선에 도착하기 전에 상류에서 걸러야 한다. 조직의 방화벽은 회선이 가득 찬 뒤에는 도움이 되지 않는다. 외부 방어 서비스와 사업자 협력은 [Network Monitoring & Operations](network-monitoring-operations.md)에 있다.

### 3.7 라우팅 공격

| 공격 | 방법 | 결과 | 대표 대응 |
|------|------|------|-----------|
| 경로 가로채기 (BGP Hijacking) | 자기 것이 아닌 주소 대역을 광고하거나, 더 좁은(구체적인) 대역(More-specific Prefix)을 광고해 우선 선택되게 함 | 트래픽이 공격자 망으로 가서 엿보기·차단·위조 서비스 | 경로 필터링, RPKI 기반 출발지 검증, 경로 감시(Route Monitoring) |
| 경로 누출 (Route Leak) | 학습한 경로가 의도된 광고 정책(Export Policy) 범위를 넘어 다른 AS로 전파됨(설정 실수인 경우가 많음). *RFC 7908*이 여러 유형을 분류 | 트래픽이 의도하지 않은 망을 거쳐 지연·차단·노출 | 상대별 경로 필터링, 광고 정책 관리 |
| 내부 라우팅 위조 | 인증 없는 내부 라우팅 프로토콜에 가짜 경로 정보 주입 | 내부 트래픽이 공격자에게 우회 | 라우팅 이웃 인증, 라우팅 프로토콜을 사용자망에 노출하지 않음 |
| 경로 변경 메시지(ICMP Redirect) 악용 | 위조한 ICMP(Internet Control Message Protocol) 경로 변경(Redirect) 메시지로 단말의 다음 경로를 바꿈 | 단말 트래픽이 공격자를 거침 | 중요 단말·서버에서 Redirect 수신 비활성화 검토, 라우터의 불필요한 Redirect 송신 제한. 표준 호스트 동작(*RFC 1122*는 Redirect 처리를 요구)과 구분되는 보안 강화 설정 |

- 경로 가로채기는 조직이 직접 막기 어렵고 인터넷 전체의 협력이 필요하다. 자기 주소 대역의 RPKI 등록과 경로 감시로 피해를 빨리 알아차린다.
- RPKI 출발지 검증은 경로를 처음 광고한 망(AS:Autonomous System)이 그 대역을 광고할 권한이 있는지만 본다. 중간 경로가 정당한지까지는 확인하지 않는다([Secure Network Protocols](secure-network-protocols.md)).

### 3.8 2계층 공격

같은 스위치나 같은 VLAN 안에서 일어나는 공격이다. 내부에 들어온 공격자나 감염된 단말이 주로 쓴다.

| 공격 | 방법 | 결과 | 대표 대응 |
|------|------|------|-----------|
| MAC 플러딩 (MAC Flooding) | 가짜 링크 주소를 대량으로 보내 스위치의 주소 표(MAC Address Table)를 채움 | 일부 스위치는 표가 차면 모르는 목적지 프레임을 모든 포트로 보내 도청이 쉬워짐 | 포트당 학습 주소 수 제한(포트 보안(Port Security) 기능) |
| VLAN 호핑 (VLAN Hopping) | 스위치가 단말 포트를 트렁크로 바꾸게 협상을 흉내 내거나, 태그를 두 겹 붙여 다른 VLAN으로 프레임을 보냄(이중 태깅(Double Tagging)) | 허용되지 않은 VLAN에 접근. 이중 태깅은 첫 스위치가 바깥 태그(기본 VLAN)를 떼고 안쪽 태그가 남은 프레임을 다음 스위치가 처리하는 구조를 이용하며, 일반적인 구성에서는 주로 한 방향 전달만 됨(기본 VLAN·태깅 설정에 따라 조건이 달라짐) | 단말 포트의 트렁크 자동 협상 끄기, 기본 VLAN을 미사용 전용 VLAN으로, 트렁크 허용 VLAN 제한 → [Network Virtualization & Edge 3.2 논리 분리 기술](network-virtualization-edge.md#32-논리-분리-기술) |
| 스패닝 트리 조작(STP Manipulation) | 더 높은 우선순위의 루트 브리지라고 주장하는 제어 메시지(BPDU)를 보냄 | 트래픽 경로가 공격자 쪽으로 바뀌거나 망이 불안정해짐 | 단말 포트에서 스패닝 트리 제어 메시지를 받지 않게 하는 스위치 기능 |
| DHCP 고갈 (DHCP Starvation) | 위조한 링크 주소나 클라이언트 식별자(Client Identifier)로 주소를 대량 요청해 주소 풀(Address Pool)을 고갈 | 정상 단말이 주소를 받지 못함. 가짜 DHCP 서버의 준비 단계로도 쓰임 | DHCP Snooping, 포트당 요청량 제한 |
| ARP 스푸핑 | [3.3 스푸핑](#33-스푸핑) 참조 | 중간자 공격의 준비 | 동적 ARP 검사, 탐지 |

- 2계층 보호 기능 대부분은 장비 제조사 기능이다. 이름과 지원 범위가 장비마다 다르므로, 점검 때는 기능 이름보다 "이 공격을 막는 설정이 이 포트에 켜져 있는가"를 확인한다.
- 2계층 공격은 같은 영역 안에서만 통한다. 영역을 작게 나누고 사용자 포트에 접속 통제를 두면 공격자가 설 자리가 줄어든다([Network Access Control & Endpoint Security](network-access-control.md)).

## 4. 영향 (Impact)

| 영향 | 내용 | 관련 공격 |
|------|------|-----------|
| 정보 노출 | 평문 자격 증명(Credential)·데이터 유출, 통신 상대·시간 같은 메타데이터 노출 | 도청, 중간자 공격, 정찰 |
| 위조·변조 | 가짜 사이트 접속, 소프트웨어 갱신 파일 바꿔치기, 전송 데이터 변조 | DNS 위조, 중간자 공격, 경로 가로채기 |
| 위장 | 신뢰된 주소·세션으로 위장해 접근 | 주소 위조, 세션 탈취 |
| 서비스 중단 | 매출 손실, 고객 이탈, 비상 대응 비용, 연쇄 장애(Cascading Failure) | 서비스 거부, 경로 누출, 2계층 공격 |
| 추가 공격의 발판 | 정찰 결과와 확보한 위치로 내부 이동(Lateral Movement) | 정찰, ARP 스푸핑, 2계층 공격 |
| 다른 조직 피해 | 자기 망이 반사 서버나 봇넷이 되어 남을 공격 | 증폭 공격, 감염 기기 |

- 서비스 거부는 다른 공격을 가리거나 대응 자원을 분산시키는 데 쓰일 수 있다(모든 서비스 거부가 그렇다는 뜻은 아니다). 대응팀이 가용성 회복에 몰두하는 동안 다른 침입을 놓치지 않도록, 서비스 거부 중에도 다른 경보를 계속 본다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 통제 | 막는 공격 |
|------|-----------|
| 끝점 사이 인증된 암호화(TLS·SSH·IPsec)와 인증서 검증 | 도청, 중간자 공격, 세션 탈취 |
| 평문 관리·업무 프로토콜 제거 | 도청, 자격 증명 탈취 |
| 진입·출구 출발지 주소 필터링(*BCP 38*) | 주소 위조, 반사 공격 참여 |
| DNSSEC 검증, 암호화 DNS, 재귀 DNS의 외부 개방 금지 | DNS 위조, 반사 서버 악용 |
| 스위치 보호 기능(DHCP Snooping, 동적 ARP 검사, 포트 보안, 트렁크 협상(Trunk Negotiation) 끄기, 스패닝 트리 보호) | 2계층 공격, ARP·DHCP 스푸핑 |
| 포트 기반 접근 통제, 영역 분리 | 내부 공격자의 위치 확보 |
| 경로 필터링, RPKI 출발지 검증, 라우팅 이웃 인증 | 경로 가로채기·누출, 내부 라우팅 위조 |
| 노출 서비스 최소화, 배너 정보 축소 | 정찰의 효과 |
| 외부 DDoS 방어 서비스·사업자 협력, 용량 여유, 연결 상태 보호 설정 | 서비스 거부 |

### 5.2 탐지

| 신호 | 의심할 공격 | 데이터 원천 |
|------|-------------|-------------|
| 한 출발지에서 여러 호스트·포트로 향하는 짧은 연결 시도 | 스캐닝 | 방화벽 기록, 흐름 기록(Flow Log), IDS(Intrusion Detection System) |
| 같은 IP에 대한 링크 주소가 갑자기 바뀜, 게이트웨이 주소의 링크 주소 중복 | ARP 스푸핑 | 스위치 기능 경보, ARP 감시 |
| 승인하지 않은 DHCP 응답 | 가짜 DHCP | 스위치 기능 경보 |
| 질의하지 않은 DNS 응답, 같은 이름의 응답이 평소와 다른 주소 | DNS 위조 | DNS 서버 기록, DNS 로그 분석 |
| 인증서 오류 급증, 예상과 다른 인증서 | 중간자 공격 | 클라이언트·프록시 기록 |
| 트래픽·연결 수의 급증, 특정 UDP 출발 포트의 대량 응답 | 서비스 거부·증폭 | 흐름 기록, 회선 사용률 |
| 자기 주소 대역의 출발지 AS 변경, 예상치 못한 더 좁은 대역 광고 | 경로 가로채기 | 외부 경로 감시 서비스, RPKI 검증 결과 |
| 포트의 주소 수 급증, 스패닝 트리 루트 변경 | MAC 플러딩, 스패닝 트리 조작 | 스위치 기록 |

- 탐지 규칙(Detection Rule)과 오탐(False Positive) 관리 일반은 [Threat Detection](../security-operations/threat-detection.md)에, 네트워크 데이터 원천의 수집과 IDS 운영은 [Network Monitoring & Operations](network-monitoring-operations.md)에 있다.

### 5.3 시험

- **노출 확인**: 조직이 직접 외부에서 자기 주소 대역을 스캔해 열린 서비스와 배너를 확인하고, 공개 스캔 서비스에 조직 자산이 어떻게 보이는지 조회한다.
- **내부 시험**: 승인된 범위에서 사용자 포트에 시험 단말을 붙여 ARP·DHCP 스푸핑, 트렁크 협상, MAC 플러딩이 막히는지 확인한다.
- **반사 서버 여부**: 외부에서 조직의 DNS·UDP 서비스가 아무에게나 응답하는지, 위조 출발지 패킷이 조직 출구를 나가는지 확인한다.
- **서비스 거부 대비 훈련**: 외부 방어 서비스 전환 절차, 사업자 연락 경로, 비상 연락망을 훈련한다. 실제 부하 시험은 사업자·방어 서비스와 합의한 범위에서만 한다.
- 모든 시험은 **서면 승인과 범위 합의** 뒤에 한다. 다른 조직의 망이나 공용 인프라를 대상으로 한 무단 스캔·부하 시험은 법적 문제가 된다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 공격 | MITRE CAPEC(Common Attack Pattern Enumeration and Classification) | MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge) 기법 이름 |
|------|------------------------|--------------------------|
| 포트 스캔 | CAPEC-300 Port Scanning | Active Scanning(정찰 단계), Network Service Discovery(침입 뒤 내부 탐색 단계) |
| 도청 | CAPEC-158 Sniffing Network Traffic | Network Sniffing |
| 중간자 공격 | CAPEC-94 Adversary in the Middle | Adversary-in-the-Middle |
| DNS 캐시 오염 | CAPEC-142 DNS Cache Poisoning | — |
| 서비스 거부 | CAPEC-125 Flooding | Network Denial of Service |
| 증폭 | CAPEC-490 Amplification | Network Denial of Service의 하위 기법(Sub-technique) Reflection Amplification |

- ATT&CK은 판마다 기법 구성과 번호가 바뀌므로 이 표에는 이름만 적었다. 보고서에 쓸 때는 현행판에서 번호를 확인한다.
- CAPEC은 공격 패턴(Attack Pattern), ATT&CK은 실제 공격자 행위를 정리한 것으로 목적이 다르다. 같은 공격이 두 체계에서 다른 단위로 나뉠 수 있다.

### 6.2 구현 함정

| 함정 | 결과 |
|------|------|
| 내부망은 안전하다고 보고 관리 프로토콜을 평문으로 둠 | 내부에 들어온 공격자의 도청·중간자 공격에 그대로 노출 |
| 인증서 검증을 끈 내부 도구·스크립트 | 경로 위의 공격자가 가짜 인증서로 중간자 공격 |
| 스위치 보호 기능을 일부 층·일부 포트에만 적용 | 적용되지 않은 포트에서 ARP·DHCP 스푸핑 |
| 권한 DNS가 영역에 서명했지만 질의 경로의 재귀 리졸버가 검증하지 않음 | 출처 인증과 무결성 확인 효과가 없음(서명은 권한 DNS, 검증은 재귀 리졸버가 각각 구성) |
| Ingress 필터링만 하고 Egress 출발지 필터링을 안 함 | 자기 망의 감염 기기가 위조 주소로 반사 공격에 참여 |
| 서비스 거부 대응을 방화벽에만 의존 | 회선이 가득 차면 방화벽 앞에서 이미 서비스 중단 |
| 탐지 경보를 장비에만 남기고 수집하지 않음 | 공격이 있어도 아무도 모름 |

### 6.3 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 외부 노출 | 외부 스캔 결과, 노출 서비스 목록과 업무 근거 | 목록에 없는 열린 포트, 버전 배너 노출 |
| 평문 프로토콜 | 내부 관리·업무 프로토콜 목록 | 평문 원격 관리·파일 전송 잔존 |
| 2계층 보호 | 스위치 포트별 보호 기능 설정, 트렁크 협상 상태 | 일부 포트 미적용, 단말 포트 자동 협상 |
| 출발지 필터링 | 경계의 Ingress·Egress 필터 규칙 | Egress 출발지 필터 없음 |
| DNS | 재귀 서버의 외부 개방 여부, DNSSEC 검증 설정 | 외부에 열린 재귀 서버, 검증 꺼짐 |
| 라우팅 | 경로 필터, RPKI 등록과 검증, 라우팅 이웃 인증 | 필터 없음, 이웃 인증 없음 |
| 서비스 거부 대비 | 외부 방어 서비스 계약, 전환 절차와 훈련 기록, 사업자 연락처 | 절차 없음, 훈련 기록 없음 |
| 탐지 | 위 신호의 수집과 경보 규칙, 처리 기록 | 스위치 경보 미수집 |

## 관련 문서

- 이전: [Network Virtualization & Edge](network-virtualization-edge.md)
- 다음: [Network Monitoring & Operations](network-monitoring-operations.md)
- 보안 프로토콜의 보호 범위: [Secure Network Protocols](secure-network-protocols.md)
- 신원 공격: [Identity Attacks](../pki-identity/identity-attacks.md)
- 무선 공격: [Wireless & Mobile Network Security](wireless-security.md)
- 탐지 일반: [Threat Detection](../security-operations/threat-detection.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *RFC 2827* (*BCP 38*) | 위조 출발지 주소 필터링 |
| *RFC 4987* (Informational) | SYN Flood와 일반적인 완화 방법(TCP SYN Flooding Attacks and Common Mitigations) |
| *RFC 4732* (Informational) | 인터넷 서비스 거부의 고려 사항(Internet Denial-of-Service Considerations) |
| *RFC 5452* | 위조 DNS 응답에 대한 내성(질의 식별값·포트 무작위화) |
| *RFC 6528* | TCP 순서 번호 추측 공격 방어(Defending against Sequence Number Attacks) |
| *RFC 7908* (Informational) | 경로 누출의 정의와 유형(Problem Definition and Classification of BGP Route Leaks) |
| *RFC 4033* | DNSSEC |
| *RFC 6797* | HSTS와 첫 방문 시의 한계 |
| *RFC 1122* | 호스트의 ICMP Redirect 처리 |
| *NIST SP 800-189* | BGP 보안, 출발지 주소 검증, DDoS 완화 |
| *NIST SP 800-94* | 침입 탐지·차단 |
| MITRE CAPEC, MITRE ATT&CK | 공격 분류 |

- 공격 유형 표, 보안 목표별 표, 근본 원인 표, 정찰 방식 표, 도청 환경 표, 스푸핑 표, 중간자 단계 표와 ARP 스푸핑 흐름, 세션 탈취 표, 서비스 거부 유형 표와 반사·증폭 그림, 라우팅 공격 표, 2계층 공격 표, 영향 표, 예방·탐지 표, 분류 대응표, 구현 함정 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
