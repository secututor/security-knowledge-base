# Secure Communication Channels

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

보안 통신 경로(Secure Communication Channel)는 **조직 바깥에 있는 사람·장소·조직이 안쪽 자원과 이어지는 길을, 누가 쓰고, 무엇으로 보호하며, 어디까지 닿게 할지 정해 운영하는 일**이다.
VPN(Virtual Private Network)·ZTNA(Zero Trust Network Access) 같은 원격 접속을 쓰는 근무자, 장비를 원격으로 관리하는 관리자, 지점과 기지국을 잇는 회선, 화상회의와 인터넷 전화(Voice over Internet Protocol), 통신사·유지보수 업체의 연결이 모두 여기에 든다.

건물에 비유하면, 정문 말고도 직원 통용문, 특정 층만 가는 전용 엘리베이터, 관리자만 쓰는 통제실 출입구, 물류 전용 도로, 협력 업체 출입증이 있다. 출입구마다 확인 방식과 갈 수 있는 범위가 달라야 하고, 하나라도 허술하면 그 문으로 들어온다.

| 질문 | 이 문서에서 |
|------|-----------|
| 경로가 늘면 무엇이 문제인가? | [2.1 경로마다 입구가 생긴다](#21-경로마다-입구가-생긴다) |
| 모든 경로에 무엇을 묻는가? | [2.2 모든 경로에 던지는 질문](#22-모든-경로에-던지는-질문) |
| 원격 접속 방식은 무엇이 다른가? | [3.1 원격 접속 방식](#31-원격-접속-방식) |
| VPN은 어디까지 열어 주는가? | [3.2 VPN](#32-vpn) |
| ZTNA는 무엇이 다른가? | [3.3 ZTNA](#33-ztna) |
| 장비·서버 관리는 어떤 경로로 하는가? | [3.4 관리 기능의 원격 접근](#34-관리-기능의-원격-접근) |
| 전화·화상회의는 무엇을 보호하는가? | [3.5 음성·영상·협업](#35-음성영상협업) |
| 회선·백홀·위성은 믿어도 되는가? | [3.6 데이터 통신 회선](#36-데이터-통신-회선) |
| 외부 업체의 연결은 어떻게 통제하는가? | [3.7 제3자 연결](#37-제3자-연결) |

- 경로를 보호하는 프로토콜(IPsec:Internet Protocol Security·TLS:Transport Layer Security·SSH:Secure Shell)의 동작은 [Secure Network Protocols](secure-network-protocols.md)에, 신원(Identity)·기기·맥락으로 접근을 판단하는 설계는 [Zero Trust](../security-architecture/zero-trust.md)에, 특권 계정의 관리는 [PAM](../access-control/pam.md)에, 공급자 계약과 심사는 [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 경로마다 입구가 생긴다

예전에는 사내 사용자가 사내망 안에서 일하고, 외부와 닿는 곳은 인터넷 출입구 몇 개였다. 지금은 원격 근무, 클라우드, 외주 운영, 협업 도구 때문에 바깥과 안쪽을 잇는 경로가 훨씬 많다. 경로 하나하나가 입구다.

| 경로 | 주로 쓰는 주체 | 대표 위험 |
|------|----------------|-----------|
| 원격 접속 (Remote Access) | 직원, 계약직 | 탈취된 계정으로 접속, 인터넷에 노출된 원격 접속 장비의 취약점(Vulnerability), 관리되지 않는 개인 기기 |
| 관리 원격 접근 | 시스템·네트워크 관리자 | 관리 기능이 일반 경로에 노출, 특권 자격 증명(Credential) 탈취, 기록 없는 변경 |
| 음성·영상·협업 | 전 직원, 외부 참여자 | 통화·회의 엿듣기, 회의 무단 참여, 교환기(PBX) 악용 과금 사기(Toll Fraud), 녹화·채팅 기록 유출 |
| 데이터 통신 회선 | 지점, 기지국, 데이터센터 사이 | 사업자 망을 그대로 믿고 평문 전송, 위성·무선 구간 엿듣기, 회선 장애 |
| 제3자 연결 | 통신사, 유지보수 업체, 관리형 서비스 사업자(Managed Service Provider) | 업체 계정·도구가 침해되어 우리 망으로 들어옴, 상시 열린 연결, 공유 계정(Shared Account) |

- 인터넷에 노출된 VPN·원격 접속 장비는 침입 경로로 자주 악용된다. 이 장비는 외부에서 바로 닿고, 뚫리면 내부망 접속 권한을 함께 주기 때문이다. 장비 강화와 패치는 [Network Components & Devices 3.7 장비 강화와 관리 평면 보호](network-components.md#37-장비-강화와-관리-평면-보호)에 있다.

### 2.2 모든 경로에 던지는 질문

경로의 종류는 달라도 확인할 것은 같다.

| 질문 | 확인할 것 | 예 |
|------|-----------|----|
| 누가 쓰는가 | 개인별 계정과 강한 인증(Strong authentication) | 다중 인증(MFA:Multi-Factor Authentication), 공유 계정 금지 |
| 어떤 기기로 쓰는가 | 기기의 관리 여부와 상태 | 회사 관리 기기만 허용, 패치·보안 도구 상태 확인 |
| 어디까지 닿는가 | 연결 뒤에 접근할 수 있는 범위 | 네트워크 전체가 아니라 필요한 서버·애플리케이션만 |
| 무엇으로 보호하는가 | 암호화와 무결성(Integrity) 보호, 그리고 그 보호가 끝나는 지점 | IPsec·TLS 터널, 암호화가 풀리는 장비의 위치 |
| 무엇이 남는가 | 접속·세션·명령의 기록 | 누가 언제 어디로 접속해 무엇을 했는지 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["외부 주체<br>직원·관리자·업체"] --- A(["누가<br>개인 계정·MFA"]) --> D["기기 확인"]
    D --- S(["어디까지<br>필요한 자원만"]) --> R["내부 자원"]
    U --- P(["무엇으로<br>암호화 터널"]) --> R
    R --- L(["무엇이 남는가<br>접속·세션 기록"]) --> M["감시·검토"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A,S,P,L aux
```

텍스트 설명: 외부 주체는 개인 계정과 다중 인증으로 확인받고, 사용하는 기기의 상태를 확인받은 뒤, 필요한 자원에만 닿도록 범위가 제한된다. 그 사이의 통신은 암호화 터널로 보호되고, 접속과 세션은 기록되어 감시와 정기 검토에 쓰인다. 이 그림은 설명용 모델이며, 실제 확인 순서와 구성은 방식과 제품에 따라 다르다.

## 3. 상세 (Details)

### 3.1 원격 접속 방식

| 방식 | 연결되는 범위 | 장점 | 주의 |
|------|---------------|------|------|
| IPsec 원격 접속 VPN | 네트워크 계층 터널. 접속하면 허용된 내부 주소 대역에 닿음 | 거의 모든 애플리케이션을 그대로 씀 | 기본 설정이 넓으면 사내망 상당 부분이 열림. 전용 클라이언트 필요 |
| TLS VPN | 브라우저 포털로 특정 애플리케이션만 쓰거나, 클라이언트로 네트워크 터널을 만듦 | 보통 HTTPS(Hypertext Transfer Protocol Secure) 포트를 써서 방화벽(Firewall)을 통과하기 쉬움 | TLS로 원격 접속을 보호하는 제품·기술 범주다(SSL VPN이라고도 부름). TLS는 IETF 표준이지만 TLS VPN이라는 단일 표준 프로토콜은 없고, 터널·프록시·인증 구조는 제품마다 다르다. 포털이 인터넷에 노출된 표적 |
| ZTNA | 정책이 허용한 애플리케이션 단위 | 네트워크 대신 애플리케이션만 열어 줌, 요청마다 판단 | 제품 범주이며 기능·구조가 제품마다 다름. 정책이 넓으면 VPN과 다르지 않음 |
| 원격·가상 데스크톱 (VDI:Virtual Desktop Infrastructure) | 화면과 입력만 오가고, 작업은 내부의 데스크톱에서 함 | 데이터가 단말에 덜 남음 | 클립보드·파일 전송·드라이브 연결을 허용하면 데이터가 나감. 접속 게이트웨이 보호 필요 |
| 원격 데스크톱 포트 직접 노출 | 인터넷에서 내부 서버의 원격 데스크톱 포트로 바로 접속 | 구성이 단순 | 비밀번호 추측과 취약점 공격에 그대로 노출. 피해야 할 구성 |

- 방식은 섞어 쓴다. 예를 들어 일반 업무 애플리케이션은 ZTNA로, 장비 관리는 VPN 뒤의 점프 서버(Jump Server)로, 외부 협력사는 가상 데스크톱으로 연결할 수 있다.
- 어떤 방식이든 **접속 수단보다 접속 뒤의 범위**가 피해 크기를 정한다. 원격 사용자의 영역에서 필요한 서버와 포트만 허용하는 설계는 [Network Segmentation](../security-architecture/network-segmentation.md)에 있다.

### 3.2 VPN

VPN은 공용 망 위에 **암호화된 터널**을 만들어 떨어진 두 지점을 같은 망처럼 잇는다. 쓰임에 따라 둘로 나뉜다.

| 구분 | 잇는 대상 | 예 |
|------|-----------|----|
| 사이트 간 (Site-to-Site) | 망과 망. 양쪽 경계 장비가 터널을 맺음 | 본사–지점, 사내망–클라우드, 사내망–협력사 |
| 원격 접속 (Remote Access) | 사용자 기기와 망. 기기의 클라이언트가 VPN 게이트웨이에 접속 | 재택 근무자의 사내망 접속 |

**전체 터널(Full Tunnel)과 분할 터널(Split Tunneling)**

| 구분 | 동작 | 보안 관점 |
|------|------|-----------|
| 전체 터널 (Full Tunnel) | 기기의 모든 트래픽이 터널을 지나 조직을 거쳐 나감 | 인터넷 트래픽에도 조직의 검사·기록이 적용됨. 대역폭과 지연 부담 |
| 분할 터널 (Split Tunneling) | 사내 목적지만 터널로, 나머지는 기기에서 바로 인터넷으로 | 인터넷 트래픽을 조직이 중앙에서 검사·통제하기 어려움(단말의 보안 도구나 별도 웹 보호가 있으면 일부 보완). 기기가 인터넷과 사내망에 동시에 붙어 있어, 침해된 기기가 신뢰하는 망과 신뢰하지 않는 망을 잇는 다리가 될 수 있음 |

- 분할 터널을 쓰면 기기 자체의 보호(호스트 방화벽, 악성코드 방지, 웹 접근 통제)를 더 강하게 요구한다([Network Access Control & Endpoint Security 3.7 호스트 기반 통제](network-access-control.md#37-호스트-기반-통제)).
- VPN 게이트웨이는 **인터넷에 노출된 고가치 표적**이다. 관리 인터페이스를 인터넷에 열지 않고, 보안 패치를 빨리 적용하며, 다중 인증을 쓰고, 접속 기록을 중앙에 모은다.
- VPN 인증은 개인 계정과 다중 인증, 가능하면 기기 인증서를 함께 쓴다. 공유 계정이나 여러 사용자가 같은 사전 공유 키(그룹 PSK(Pre-Shared Key))만으로 인증하는 구성은 누가 접속했는지 구분하지 못하고, 그 키가 새면 공격자가 여러 클라이언트나 VPN 서버를 사칭할 수 있다. 사용자별 인증서나 EAP(Extensible Authentication Protocol) 같은 개별 인증을 쓴다.
- VPN에 붙었다는 사실만으로 내부 모든 자원을 허용하지 않는다. 원격 사용자 대역을 별도 영역으로 두고 필요한 흐름만 연다.

### 3.3 ZTNA

ZTNA는 [Zero Trust](../security-architecture/zero-trust.md)의 생각(네트워크 위치로 신뢰하지 않고 요청마다 판단)을 원격 접근에 적용한 **제품 범주의 이름**이다. 하나의 표준 프로토콜이 아니며, 표준 지침인 *NIST SP 800-207*은 Zero Trust 구조를 설명하지만 ZTNA라는 제품을 정의하지 않는다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U1["원격 사용자"] --> G["VPN 게이트웨이"]
    G --> N["내부망 대역"]
    N --> A1["앱 A"]
    N --> A2["앱 B"]
    N --> S1["다른 서버들"]
    U2["원격 사용자"] --> B["정책 판단<br>브로커"]
    B --> C["커넥터"]
    C --> A3["허용된 앱 A만"]
```

텍스트 설명: 위쪽 VPN 흐름에서는 사용자가 게이트웨이를 지나 내부망 대역에 들어가고, 그 대역에 있는 여러 애플리케이션과 서버에 닿을 수 있다. 아래쪽 ZTNA 흐름에서는 사용자의 요청을 정책 판단 지점(브로커)이 평가하고, 애플리케이션 앞의 커넥터가 허용된 애플리케이션 하나에만 연결해 준다. 이 그림은 경향을 보여 주는 설명용 비교이며, VPN도 영역 분리로 범위를 좁힐 수 있고 ZTNA도 정책이 넓으면 범위가 넓어진다.

| 구성 요소 (일반적인 형태) | 하는 일 |
|---------------------------|---------|
| 단말 에이전트 또는 브라우저 | 사용자 인증, 기기 상태 보고, 터널 수립 |
| 정책 판단 (브로커·컨트롤러) | 사용자·기기·맥락을 평가해 어떤 애플리케이션에 연결할지 결정 |
| 커넥터 (게이트웨이) | 애플리케이션 가까이에서 허용된 연결만 중계. 많은 구현에서 커넥터가 사업자 게이트웨이나 정책 판단 지점 쪽으로 바깥 방향 연결(Outbound Connection)을 맺어, 애플리케이션 쪽에 인터넷에서 들어오는 포트를 열 필요를 줄인다. 흔한 구현 방식이지 모든 제품의 필수 구조는 아니며, 커넥터 자체의 권한과 내부 접근 범위도 좁혀야 한다 |

- 장점은 **애플리케이션 단위 범위**와 **요청마다 판단**이다. 사용자는 허용되지 않은 서버의 존재조차 보지 못하는 구성이 가능하다.
- 한계도 있다. 브로커·커넥터가 새로운 집중 지점이라 장애와 침해의 영향이 크고, 웹이 아닌 프로토콜 지원은 제품마다 다르며, 정책을 "부서 전체 → 모든 내부 앱"처럼 넓게 쓰면 VPN과 다르지 않다. 서비스형으로 쓰면 트래픽이 사업자 인프라를 지나므로 그 사업자도 신뢰 범위에 들어간다.

### 3.4 관리 기능의 원격 접근

네트워크 장비·서버·클라우드 관리 기능(SSH, 관리 웹 화면, 관리 API(Application Programming Interface), 콘솔)은 **일반 사용자 경로와 분리된 전용 경로**로만 접근하게 한다. 이 기능을 쓰는 계정은 시스템 전체를 바꿀 수 있어 공격자의 목적지가 된다.

| 수단 | 하는 일 | 주의 |
|------|---------|------|
| 점프 서버 (Jump Server, Bastion Host) | 관리자는 이 서버를 거쳐서만 관리 대상에 접속. 관리 대상은 점프 서버에서 오는 관리 접속만 허용 | 점프 서버 자체가 가장 강하게 지켜야 할 대상. 메일·웹 탐색 같은 일반 업무에 쓰지 않음 |
| 관리망 (Management Network) | 관리 트래픽만 다니는 별도 영역 | 관리망과 사용자망을 잇는 예외 경로가 생기지 않게 관리 |
| 대역 외 관리 (Out-of-band Management) | 콘솔 서버, 별도 회선·셀룰러 모뎀으로 장애 때도 장비에 닿는 경로 | 평소 쓰지 않아 잊히기 쉽다. 인증·기록·점검 대상에 포함 |
| 특권 접근 관리 | 관리 계정의 비밀번호 보관, 필요할 때만 권한 부여, 세션 기록(Session Recording) | → [PAM](../access-control/pam.md) |

- 관리 접속에는 개인 계정, 다중 인증, 명령·세션 기록을 기본으로 한다. 장비 관리 로그인의 중앙 인증과 명령 단위 인가(Authorization)는 [Network Access Control & Endpoint Security 3.3 AAA 프로토콜](network-access-control.md#33-aaa-프로토콜)에 있다.
- 관리망을 영역으로 나누는 설계는 [Network Segmentation](../security-architecture/network-segmentation.md)에, 대역 내(In-band)·대역 외 관리의 물리·논리 분리 기술은 [Network Virtualization & Edge](network-virtualization-edge.md)에 있다.
- 클라우드 관리 콘솔과 API도 관리 기능이다. 인터넷 어디서나 닿기 때문에 네트워크 경로보다 계정·인증·조건부 접근이 주 통제가 된다 → [Cloud Security](../../cloud-security/README.md).

### 3.5 음성·영상·협업

인터넷 전화(VoIP:Voice over Internet Protocol)와 화상회의는 **신호(Signaling)와 미디어(Media)** 를 나눠 보낸다. 신호는 "누가 누구에게 전화를 건다, 받는다, 끊는다"를 주고받는 제어 메시지이고, 미디어는 실제 음성·영상 데이터다. 둘은 경로도 보호 수단도 다르다.

| 구분 | 대표 프로토콜 | 보호 수단 | 보호하지 않으면 |
|------|---------------|-----------|----------------|
| 신호 | SIP(Session Initiation Protocol) | SIP over TLS. 구간별(hop-by-hop) 보호라 중간 SIP 서버에서 TLS가 끝나고 메시지가 처리된다. 다음 구간의 TLS 적용 여부는 따로 확인해야 한다 | 통화 상대·시간 노출, 통화 가로채기(Call Interception)·위조, 미디어 키(Media Key) 노출 |
| 미디어 | RTP(Real-time Transport Protocol) | SRTP(Secure Real-time Transport Protocol). 키는 신호 메시지에 담아 전달하거나 미디어 경로에서 따로 합의. 기밀성(Confidentiality)·인증의 적용 여부는 설정에 따라 다르다 | 통화·회의 내용 엿듣기와 녹음 |

- 미디어 키를 신호 메시지에 담는 방식은 **신호의 기밀성과 무결성이 보호될 때만** 의미가 있다. 신호를 평문으로 두고 미디어만 SRTP로 암호화하면, 신호를 엿본 공격자가 키를 얻거나 보안 설정을 바꿔 미디어 보호를 무력화할 수 있다. 신호가 중간 SIP 서버에서 풀리는 구조라면 그 서버들도 키를 본다. 키 전달 방식의 차이는 [5.2 음성·영상 보안 규격](#52-음성영상-보안-규격)에 있다.
- 브라우저 기반 실시간 통신(WebRTC:Web Real-Time Communication)은 규격상 미디어 암호화를 선택이 아니라 필수로 두고, 키 설정에 DTLS-SRTP(DTLS로 SRTP 키를 합의하는 방식, DTLS=Datagram Transport Layer Security)를 쓰며 신호에 키를 담는 방식은 쓰지 않는다.

**음성 고유의 위협**

| 위협 | 내용 | 대응 |
|------|------|------|
| 과금 사기 (Toll Fraud) | 교환기·SIP 계정을 탈취해 국제·유료 번호로 대량 발신 | 내선 계정의 강한 비밀번호, 국제·유료 발신 제한, 발신량 이상 감시 |
| 발신 번호 위조 (Caller ID Spoofing) | 다른 번호로 위장해 전화를 걸어 사람을 속임 | 발신자 신원 서명(STIR:Secure Telephone Identity Revisited) 같은 통신사 측 기술, 사용자 교육. STIR는 발신 번호의 진위를 보증할 뿐 통화 내용을 암호화하지 않는다 |
| 신호 플러딩(Signaling Flooding) | 대량의 통화 요청으로 교환기를 마비 | 경계의 SBC(Session Border Controller)에서 요청량 제한, 출발지 제한 |
| 음성망과 데이터망의 혼재 | 전화기가 붙은 포트로 다른 기기가 들어옴 | 음성용 VLAN(Virtual Local Area Network) 분리, 포트 기반 접근 통제 |

- SBC는 SIP 기반 음성·영상 통신의 경계에서 신호와 미디어 흐름을 제어하는 장비·소프트웨어 제품 범주다. 신호·미디어 중계, 내부 구조 감추기(Topology Hiding), 요청 제한, 메시지 정규화를 할 수 있으며, 미디어를 직접 중계하는지와 TLS를 어디서 끝내는지는 제품과 배치에 따라 다르다. 음성망의 방화벽과 비슷한 위치에 놓인다.
- 전화로 사람을 속이는 음성 피싱(Vishing)은 기술 통제만으로 막기 어렵다. 사람을 겨냥한 신원 공격은 [Identity Attacks](../pki-identity/identity-attacks.md)에 있다.

**협업·화상회의**

| 항목 | 통제 |
|------|------|
| 회의 접근 | 회의별 고유 링크와 암호, 대기실, 인증된 사용자로 참여 제한, 주최자만 화면 공유·녹화 허용 |
| 외부 참여자 | 외부인이 참여할 수 있는 회의 유형을 정하고, 외부인의 파일 공유·녹화 권한을 제한 |
| 녹화·전사·채팅 | 저장 위치, 보존 기간(Retention Period), 접근 권한을 정함. 녹화본은 회의보다 오래 남아 유출 대상이 됨 |
| 암호화 | 서비스 구간 암호화는 기본. 엄밀한 종단 간 암호화(E2EE:End-to-End Encryption)에서는 키가 참여 단말에만 있어 사업자의 중계 서버도 내용을 복호화하지 못한다. 그래서 서버에서 평문을 처리하는 녹화·전사는 제한될 수 있고, 단말에서 하는 녹화·전사나 녹화용 참여자 추가 방식은 가능할 수 있다(서비스마다 다름). 참가자·접속 시간·주소 같은 메타데이터는 E2EE로 숨겨지지 않는다 |
| 회의실 장비 | 회의실 단말·카메라·마이크를 네트워크 장비처럼 관리: 기본 비밀번호 변경, 펌웨어 갱신, 원격 관리 포트 제한, 별도 영역 배치 |

- 협업 도구는 메시지·파일·회의 기록이 한곳에 모이는 데이터 저장소이기도 하다. 데이터 분류(Data Classification)와 보존 기준은 [Asset & Data Security](../asset-data-security/README.md)에 있다.

### 3.6 데이터 통신 회선

지점, 기지국, 데이터센터를 잇는 회선은 대부분 **통신사가 운영하는 망**을 지난다. 이 구간을 어떻게 볼지가 핵심이다.

| 회선 | 설명 | 보안 관점 |
|------|------|-----------|
| 전용 회선(Leased Line) | 통신사가 고객에게 물리적 또는 논리적으로 전용 경로를 제공하는 회선 | 경로를 전용으로 쓰는 것이지 그 자체로 종단 간 암호화나 무결성을 보장하지 않는다 |
| 통신사 VPN(Provider-provisioned VPN) | 다중 프로토콜 레이블 교환(MPLS:Multiprotocol Label Switching) 기반 L3VPN(Layer 3 VPN) 등 통신사 망 안에서 고객별 라우팅 영역을 나눠 제공하는 VPN | 고객별 라우팅 영역의 **논리적 분리**이며, 분리는 암호화나 변조 탐지가 아니다. IPsec 같은 암호화를 따로 얹지 않으면 통신사 망 안에서 평문으로 전달될 수 있다 |
| 인터넷 기반 회선 | 일반 인터넷 회선 위에 IPsec 터널이나 SD-WAN(Software-Defined Wide Area Network)으로 연결 | 터널 암호화가 기본. 회선 품질은 보장되지 않음 |
| 백홀 (Backhaul) | 기지국·무선 접속점·기업 지점 같은 말단 접속망의 트래픽을 상위 집선망(Aggregation Network)이나 코어망(Core Network)으로 전달하는 중간 구간. 이동통신에서는 보통 기지국과 코어망(또는 상위 사업자 망) 사이 | 많은 사용자의 트래픽이 모여 지나가는 구간이라 엿듣기·장애의 영향이 큼 |
| 마이크로파·위성 | 무선 전파로 지점이나 외딴 지역을 연결 | 전파가 넓게 퍼져 수신 장비만 있으면 엿들을 수 있음. 링크 암호화나 상위 계층 암호화가 필요 |

- 원칙은 **사업자 망을 신뢰 영역으로 보지 않는 것**이다. 기밀성(Confidentiality)이 필요한 트래픽은 회선 종류와 관계없이 IPsec이나 링크 계층 암호화(MACsec:Media Access Control Security)를 위에 얹는다([Secure Network Protocols 2.1 보호를 두는 계층](secure-network-protocols.md#21-보호를-두는-계층)).
- 일부 정지궤도(GEO:Geostationary Earth Orbit) 위성 링크에서 이동통신 백홀, 음성·문자, 기업 내부 통신 같은 트래픽이 암호화 없이 전송되어 수신 장비로 수동 관찰(Passive Interception)할 수 있었다는 연구(2025년 공개 등)가 보고되었다. 위성 사업자가 링크를 암호화한다고 가정하지 말고, 계약과 시험으로 확인하거나 직접 암호화한다.
- 위성 서비스는 단말과 지상국(Ground Station), 그리고 사업자의 관리망으로 이루어진다. 지상국이나 관리·제어망이 침해되면 그 사업자 망에 연결된 많은 단말과 서비스로 영향이 번질 가능성이 있다(실제 범위는 관리망의 권한과 분리 구조에 따라 다르다). 그래서 위성 회선에 의존하는 업무는 대체 통신 경로를 함께 둔다([Recovery Strategies](../business-continuity/recovery-strategies.md)). 위성 통신의 무선 측면은 [Wireless & Mobile Network Security](wireless-security.md)에 있다.
- 5G에서 기지국(gNB:next generation Node B)과 코어 사이의 제어 평면(Control Plane) 구간(N2)과 사용자 평면(User Plane) 구간(N3)에 대해, *3GPP TS 33.501 V19.7.0 (Release 19)* 규격은 무결성·기밀성·재전송 방지(Anti-replay) 보호를 정하고 IPsec 기반 보호 기능의 **구현**을 요구한다. 그러나 암호 보호를 실제로 **적용할지**는 물리적·관리적 보안 환경을 고려해 사업자가 정할 수 있다. 그래서 "규격이 IPsec 구현을 요구한다"와 "모든 N2·N3 트래픽이 IPsec으로 암호화된다"는 다른 말이다([5.3 보호가 끝나는 지점](#53-보호가-끝나는-지점)). 이 구간의 위협은 [gNB Interfaces & Protocols](../../5g-security/security-risks/04-gnb-interfaces/README.md)에 있다.

### 3.7 제3자 연결

통신사, 장비·소프트웨어 지원 업체, 관리형 서비스 사업자(MSP:Managed Service Provider), 업무 협력사는 **우리 망에 닿는 경로를 가진 외부 조직**이다. 이들이 침해되면 그 경로로 공격자가 들어온다.

| 유형 | 연결 형태 | 주의 |
|------|-----------|------|
| 통신사 | 회선 끝의 사업자 관리 장비(라우터·모뎀), 원격 관리 경로 | 우리 망 끝에 사업자가 관리하는 장비가 있다. 그 장비 뒤에 우리 경계 장비를 둔다 |
| 장비·소프트웨어 지원 업체 | 원격 진단·유지보수 접속, 장비가 제조사로 보내는 상태 정보 | 상시 열린 유지보수 경로, 업체 공용 계정, 목록에 없는 외부 송신 |
| 관리형 서비스 사업자 | 관리 도구 설치, 상시 관리 권한 | 사업자의 관리 도구가 침해되면 여러 고객이 함께 피해를 입을 수 있다 |
| 업무 협력사 | 사이트 간 VPN, API 연결, 파일 교환 | 협력사 망 전체와 이어지는 넓은 터널 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant V as 지원 업체 기술자
    participant O as 조직 담당자
    participant J as 점프 서버
    participant T as 대상 장비
    V->>O: 작업 요청 (대상·시간·사유)
    O->>J: 승인, 기한부 계정 활성화
    V->>J: 개인 계정 + MFA로 접속
    J->>T: 허용된 대상에만 연결 (세션 기록)
    V->>O: 작업 종료 알림
    O->>J: 계정 비활성화, 기록 검토
```

텍스트 설명: 지원 업체 기술자가 작업 대상·시간·사유를 담아 요청하면, 조직 담당자가 승인하고 그 작업에만 쓸 기한부 계정을 활성화한다. 기술자는 개인 계정과 다중 인증으로 점프 서버에 접속하고, 점프 서버는 허용된 대상 장비에만 연결하며 세션을 기록한다. 작업이 끝나면 계정을 비활성화하고 기록을 검토한다. 이 흐름은 설명용 모델이며, 승인 단계와 도구는 조직마다 다르다.

- **연결 목록**을 유지한다. 업체마다 연결 경로, 접근 범위, 사용하는 계정, 조직 쪽 담당자, 근거 계약, 종료 조건을 적는다. 장비가 제조사로 보내는 원격 지원·상태 정보 송신도 목록에 넣는다.
- **필요할 때만 연다.** 상시 연결 대신 요청–승인–기한부 활성화로 운영하고, 업체 공용 계정 대신 기술자 개인 계정을 쓰게 한다.
- **범위를 좁히고 기록한다.** 업체가 닿는 곳은 계약한 장비와 포트로 제한하고, 세션을 기록하며 이상 행위를 감시한다.
- 계약에 보안 요구사항(Security Requirements), 사고 통지(Incident Notification), 점검 권리(Right to Audit), 종료 시 접근 회수(Access Revocation)를 넣는 일은 [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)에, 통신사와 단일 회선에 대한 의존 분석은 [Business Impact Analysis](../business-continuity/business-impact-analysis.md)에 있다.

### 3.8 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 개발자의 운영 환경 접근을 점프 서버·ZTNA로 제한, 빌드·배포 도구의 외부 연결 통제, 외주 개발사의 저장소·환경 접근 → [Secure Development](../secure-development/README.md) |
| Cloud | 사내망–클라우드 사이트 간 VPN·전용 연결, 클라우드 관리 콘솔·API 접근 통제, 클라우드 서버의 원격 관리 경로 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 기지국–코어 백홀 보호, 사업자 간 연결 지점, 장비 제조사의 원격 유지보수 경로, 운영관리망 접근 → [5G Security](../../5g-security/README.md) |
| AI | 외부 모델 API로 나가는 연결의 통제·기록, 학습 클러스터 원격 관리 경로, 모델·데이터 공급자 연결 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

통신 경로의 사고는 대부분 **경로가 있다는 사실을 잊었거나, 경로가 열어 주는 범위를 넓게 둔 데서** 시작한다.

| 실수 | 결과 | 대응 |
|------|------|------|
| VPN을 비밀번호만으로 인증 | 유출·추측된 비밀번호로 공격자가 사내망에 접속 | 다중 인증, 가능하면 기기 인증서, 실패·이상 위치 접속 감시 |
| VPN 게이트웨이 패치 지연, 관리 화면 인터넷 노출 | 알려진 취약점으로 장비가 장악되어 내부망 진입 | 인터넷 노출 장비 우선 패치, 관리 인터페이스 비노출, 장비 로그 중앙 수집 |
| VPN 접속자에게 내부망 전체 허용 | 계정 하나의 침해가 사내망 전체로 번짐 | 원격 사용자 영역 분리, 애플리케이션 단위 허용, ZTNA 검토 |
| 분할 터널을 쓰면서 단말 보호는 그대로 | 인터넷에서 감염된 기기가 사내망과의 다리가 됨 | 분할 터널 범위 최소화, 단말 보호 강화, 회사 관리 기기만 허용 |
| 원격 데스크톱 포트를 인터넷에 직접 노출 | 비밀번호 추측·취약점 공격으로 서버 장악 | 직접 노출 금지, VPN·ZTNA·게이트웨이 뒤로 이동 |
| 관리자가 일반 업무 단말에서 바로 장비에 접속 | 피싱으로 감염된 단말에서 관리 자격 증명이 탈취됨 | 점프 서버·관리 전용 기기, 관리망 분리, 세션 기록 |
| 대역 외 관리 모뎀·콘솔 서버를 방치 | 기본 비밀번호의 잊힌 경로로 장비에 직접 접근 | 대역 외 경로를 자산 목록(Asset Inventory)과 점검 범위에 포함, 인증·기록 적용 |
| 신호는 평문, 미디어만 암호화 | 신호에서 미디어 키가 노출되어 통화 내용을 복호화 | 신호 TLS 보호, 키 전달 방식 확인 |
| 교환기 국제 발신 무제한 | 탈취된 내선 계정으로 대규모 과금 사기 | 발신 제한, 발신량 이상 감시, 계정 비밀번호 강화 |
| 화상회의 링크를 공개 게시, 대기실 없음 | 외부인이 회의에 들어와 내용을 듣거나 방해 | 회의별 암호·대기실, 인증 사용자 제한 |
| 통신사 전용 회선이라 암호화하지 않음 | 사업자 망이나 회선 구간에서 평문 노출 | 기밀성이 필요한 트래픽은 IPsec·MACsec 적용 |
| 유지보수 업체 연결을 상시 열어 두고 공용 계정 사용 | 업체 침해나 퇴사자 계정으로 무단 접근, 누가 했는지 모름 | 기한부 활성화, 개인 계정·다중 인증, 세션 기록, 연결 목록 정기 검토 |
| 계약 종료 뒤 업체 연결·계정을 회수하지 않음 | 끝난 관계의 경로가 계속 열려 있음 | 종료 절차에 연결·계정·인증서 회수 포함, 연결 목록과 계약 대조 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 원격 접속 규격과 지침

| 문서 | 다루는 내용 |
|------|------------|
| *NIST SP 800-46 Rev. 2* | 원격 근무·원격 접속·개인 기기 사용(BYOD:Bring Your Own Device) 보안. 원격 접속 서버와 클라이언트 기기의 보호, 원격 접속 방식별 고려 사항 |
| *NIST SP 800-77 Rev. 1* | IPsec VPN의 계획·구성·구현 지침 |
| *NIST SP 800-207* | Zero Trust 구조. 정책 판단·집행 지점과 배치 모델 |
| *NIST SP 800-215* | 클라우드·여러 사업장·원격 접근이 섞인 현대 기업망의 보안 지침 |
| *RFC 4301*, *RFC 7296* | IPsec 보안 구조, IKEv2(Internet Key Exchange Protocol Version 2). IKEv2는 EAP로 원격 사용자를 인증할 수 있다. 보통 VPN 서버는 인증서로 자신을 인증하고 사용자는 EAP로 인증하며, 키를 만들지 않는 EAP 방식은 중간자 공격(MITM:Man-in-the-Middle) 위험 때문에 피한다 |
| *RFC 9846* | TLS 1.3 |

**IPsec VPN과 TLS VPN의 경향 비교**

| 항목 | IPsec VPN | TLS VPN |
|------|-----------|---------|
| 규격 | IETF 표준(IPsec·IKEv2) | TLS는 표준이지만 TLS VPN이라는 단일 표준 프로토콜은 없음 |
| 보호 계층 | 네트워크 계층 | TLS 위(애플리케이션 전달 또는 터널) |
| 주소 변환 장비 통과(NAT Traversal) | IKE는 보통 UDP(User Datagram Protocol) 500으로 시작하고, 주소 변환이 감지되면 이후 IKE와 ESP(Encapsulating Security Payload)를 UDP 4500으로 캡슐화(NAT-T:Network Address Translation Traversal). 주소 변환이 없어도 처음부터 4500을 쓰는 구현도 있다 | 흔히 TCP(Transmission Control Protocol) 443을 써서 통과가 쉬움. 일부 제품은 DTLS나 별도 UDP 전송도 지원 |
| 쓰임 | 사이트 간 연결, 관리형 기기의 원격 접속 | 원격 사용자 접속, 브라우저 포털 |

- 위 비교는 경향이다. 같은 제품이 두 방식을 모두 지원하기도 하고, 상호 운용성(Interoperability)은 제조사 구현에 좌우된다.

### 5.2 음성·영상 보안 규격

| 규격 | 내용 |
|------|------|
| *RFC 3261* | SIP. 기본 포트는 5060(UDP·TCP), TLS는 5061. 요청 경로 전체에서 보안 전송을 유지하도록 요구하는 SIPS URI(Uniform Resource Identifier) 체계를 정의한다. SIPS는 단순히 5061 포트를 쓴다는 뜻이 아니다. TLS 보호는 구간별이다 |
| *RFC 3711* | SRTP와 SRTCP(Secure RTCP). RTP·RTCP(RTP Control Protocol) 미디어에 기밀성, 메시지 인증, 재전송 방지를 제공할 수 있다. SRTP의 기밀성과 인증은 선택이고(인증은 권고), 재전송 방지는 무결성 보호와 함께 쓴다. SRTCP는 무결성 보호가 필수다. 실제 보호 수준은 협상된 암호 묶음(Cipher Suite)과 설정에 따라 다르다 |
| *RFC 4568* | SDES(Session Description Protocol Security Descriptions). SDP(Session Description Protocol)의 `a=crypto` 속성에 SRTP 키와 파라미터를 담아 신호로 전달. 키 교환 보안을 스스로 제공하지 않으며, 키가 든 SDP에 기밀성·무결성 보호가 필요하다 |
| *RFC 5764* | DTLS-SRTP. 미디어 경로에서 DTLS로 키를 합의해 SRTP에 씀 |
| *RFC 6189* (Informational) | ZRTP. 단말 사이에서 미디어 경로로 키를 합의하고, 짧은 확인 문자열(SAS:Short Authentication String)을 만든다. 양쪽 사용자가 실제로 비교해야 중간자 공격(MITM)을 찾아낼 수 있고, 비교하지 않으면 이 보호는 없다 |
| *RFC 8827* | WebRTC 보안 구조. 모든 미디어를 SRTP·SRTCP로 보호하고 키 설정에 DTLS-SRTP를 필수로 둔다. 평문 RTP와 SDES는 쓰지 않는다 |
| *RFC 8224*, *RFC 8225* | STIR. SIP 요청에 발신자 신원을 서명해 붙이는 방식과 그 서명 토큰 형식(PASSporT:Personal Assertion Token) |

- 미디어 키를 어디서 정하느냐가 보호 범위를 정한다. SDES는 키가 신호 경로의 각 SIP 서버를 지나므로 그 서버들을 믿어야 하고, DTLS-SRTP·ZRTP는 미디어 경로 끝점끼리 키를 합의한다. 다만 회의 서버가 미디어를 섞거나 중계하는 구조에서는 그 서버에서 미디어가 풀릴 수 있다.

### 5.3 보호가 끝나는 지점

"보호된 통신"이라도 **암호화되는 구간, 키를 가진 주체, 중간 장비에서 평문이 되는지**는 기술마다 다르다. 점검할 때는 이 세 가지를 따로 묻는다.

| 기술 | 암호화되는 구간 | 키를 가진 주체 | 중간에서 평문이 되는 곳 |
|------|-----------------|----------------|------------------------|
| IPsec 사이트 간 VPN | 양쪽 VPN 장비 사이 | 양쪽 VPN 장비 | VPN 장비 안쪽의 사내 구간 |
| TLS VPN | 단말과 VPN 게이트웨이 사이 | 단말, 게이트웨이 | 게이트웨이 뒤 내부 구간. 포털·프록시형은 게이트웨이가 애플리케이션 트래픽을 처리 |
| ZTNA | 단말–사업자 게이트웨이, 게이트웨이–커넥터 구간 | 단말, 게이트웨이·커넥터(구조에 따라 사업자) | 서비스형이면 사업자 게이트웨이, 커넥터 뒤 애플리케이션 구간 |
| SIP over TLS | SIP 서버 사이의 각 구간 | 각 구간의 양 끝 | 중간 SIP 서버·SBC |
| SRTP + SDES | 미디어 경로 | 단말, 그리고 신호를 처리하는 서버(키가 신호에 실림) | 신호를 처리하는 서버는 키를 보므로 복호화 가능 |
| SRTP + DTLS-SRTP | 미디어 경로 끝점 사이 | 미디어 끝점 | 미디어를 섞거나 중계하는 회의 서버가 끝점이면 그 서버 |
| 엄밀한 E2EE 회의 | 참여 단말 사이 | 참여 단말 | 없음(메타데이터는 보임) |
| MPLS VPN | 암호화 없음(논리적 분리) | — | 통신사 망 전체 |
| 5G N2·N3 IPsec | gNB와 코어 장비 사이 | gNB, 코어 측 보안 게이트웨이(Security Gateway)·장비 | 사업자가 암호 보호를 적용하지 않은 구간 |

- 이 표는 일반적인 구성을 기준으로 한 설명용 정리다. 같은 기술도 TLS를 끝내는 위치, 중계 장비의 배치, 사업자 구성에 따라 결과가 달라진다.
- 5G N2·N3 규격의 보호 요구는 다음과 같다. N2는 AMF(Access and Mobility Management Function)와 접속망 사이의 제어 평면, N3는 접속망과 UPF(User Plane Function) 사이의 사용자 평면이다. 두 구간 모두 IPsec ESP와 IKEv2 인증 기반 보호의 구현이 요구되고, N2는 DTLS나 IKEv2로 상호 인증(Mutual Authentication)을 지원한다. 실제 암호 보호 적용은 사업자 결정이다.

### 5.4 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 원격 접속 인증 | VPN·ZTNA·가상 데스크톱의 인증 설정, 다중 인증 적용 범위, 예외 계정 | 일부 그룹·서비스 계정(Service Account) 다중 인증 예외 |
| 원격 접속 범위 | 원격 사용자 영역의 허용 규칙, ZTNA 정책 목록 | 내부망 전체 허용, 넓은 애플리케이션 그룹 |
| 게이트웨이 운영 | 펌웨어 판과 패치 이력, 관리 인터페이스 노출 여부, 로그 전송 | 패치 지연, 인터넷에서 관리 화면 접근 가능 |
| 분할 터널 | 터널 설정, 단말 보호 요구 조건 | 분할 터널인데 단말 통제 없음 |
| 관리 접근 | 점프 서버 경유 강제 여부(관리 대상의 접근 허용 규칙), 세션 기록, 대역 외 경로 목록 | 관리 대상에 직접 접속 가능, 잊힌 콘솔 모뎀 |
| 음성·협업 | 신호 TLS·미디어 SRTP 적용, 국제 발신 제한, 회의 기본 설정(암호·대기실·녹화 권한), 회의실 장비 계정 | 신호 평문, 기본 비밀번호의 회의실 장비 |
| 데이터 회선 | 회선별 암호화 여부(규격의 구현 요구와 실제 적용 설정을 구분), 위성·마이크로파 구간의 보호, 대체 경로 | 통신사 회선 평문 전송, 단일 회선 의존 |
| 제3자 연결 | 연결 목록과 계약 대조, 업체 계정 목록, 기한부 활성화 기록, 세션 기록 | 상시 연결, 공용 계정, 종료된 업체 계정 잔존 |

## 관련 문서

- 이전: [Network Access Control & Endpoint Security](network-access-control.md)
- 다음: [Wireless & Mobile Network Security](wireless-security.md)
- 경로를 보호하는 프로토콜: [Secure Network Protocols](secure-network-protocols.md)
- 원격 접근 판단의 설계: [Zero Trust](../security-architecture/zero-trust.md), [Identity-Centric Architecture](../security-architecture/identity-centric-architecture.md)
- 특권 접근: [PAM](../access-control/pam.md)
- 공급자 관리: [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-46 Rev. 2* | 원격 접속 방식, 분할 터널, 원격 접속 서버·클라이언트 보호 |
| *NIST SP 800-77 Rev. 1*, *RFC 4301*, *RFC 7296* | IPsec VPN, IKEv2 원격 사용자 인증, 주소 변환 통과 |
| *NIST SP 800-207*, *NIST SP 800-215* | Zero Trust 구조와 원격 접근, 현대 기업망 |
| *RFC 9846* | TLS 1.3 |
| *RFC 3948*, *RFC 4364* | IPsec ESP의 UDP 캡슐화, MPLS 기반 VPN의 분리와 보안 한계 |
| *RFC 3261*, *RFC 3711*, *RFC 4568*, *RFC 5764*, *RFC 6189*, *RFC 8827* | SIP, SRTP, 미디어 키 전달 방식, WebRTC 미디어 보호 |
| *RFC 8224*, *RFC 8225* | 발신자 신원 서명 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | N2·N3 구간의 보호 요구와 IPsec 구현 요구, 적용의 사업자 결정 |
| 정지궤도 위성 트래픽 수동 관찰 연구(2025년 공개) | 암호화되지 않은 위성 링크 트래픽 |

- 질문 표, 경로별 위험 표, 다섯 질문 표와 그림, 원격 접속 방식 비교, VPN 구분·터널 방식 표, VPN·ZTNA 비교 그림, ZTNA 구성 표, 관리 접근 수단 표, 신호·미디어 표, 음성 위협 표, 보호가 끝나는 지점 표, 협업 통제 표, 회선 표, 제3자 유형 표와 지원 업체 접속 흐름, 실수 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
