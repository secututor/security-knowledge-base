# SBA & Network Domain Security (SBA·망 도메인 보안)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, IETF=Internet Engineering Task Force, RFC=Request for Comments

## 1. 개요 (What)

앞의 문서들은 단말과 망 사이의 보호를 다뤘다. 이 문서는 **망 안쪽**, 즉 코어의 망 기능(Network Function)끼리 서로 호출할 때와 사업자 사이 로밍 경계에서 무엇이 어떻게 보호되는지를 다룬다. 5G 코어의 제어 평면(Control Plane)은 망 기능이 서로 서비스를 제공하고 호출하는 서비스 기반 아키텍처(SBA)로 구성되므로, 이 호출에서 **누가 누구에게 무엇을 요청해도 되는가**가 보안의 중심 질문이 된다. 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)*다.

사무실 건물에 비유하면 이렇다. 층 안의 부서끼리 서류를 주고받을 때는 출입증으로 서로를 확인하는 상호 인증(Mutual Authentication)을 거치고, 서류를 봉투에 넣어 전달하며(전송 보호), 특정 서류는 결재권자가 발급한 허가증이 있어야 받을 수 있다(토큰 기반 인가(Authorization)). 다른 회사(다른 사업자)와는 별도의 접수 창구(SEPP)를 통해서만 주고받는다.

| 질문 | 이 문서에서 |
|------|-----------|
| 코어 안에서 무엇을 보호하는가? | [2.1 보호 대상 구간](#21-보호-대상-구간), [2.2 한 번의 호출이 묻는 네 가지](#22-한-번의-호출이-묻는-네-가지) |
| 망 기능끼리는 서로를 어떻게 확인하는가? | [3.1 상호 인증과 전송 보호](#31-상호-인증과-전송-보호) |
| 호출 권한은 어떻게 정하는가? | [3.2 토큰 기반 인가](#32-토큰-기반-인가) |
| 등록·탐색(NF Registration·Discovery) 기능(NRF)은 왜 중요한가? | [3.3 NRF의 역할과 보호](#33-nrf의-역할과-보호) |
| 중계 기능(SCP)이 있으면? | [3.4 간접 통신(Indirect Communication)과 SCP](#34-간접-통신과-scp) |
| 다른 사업자와는 어떻게 연결되는가? | [3.5 로밍 경계 SEPP](#35-로밍-경계-sepp) |
| 기지국–코어 같은 다른 구간은? | [3.6 코어 구간과 망 도메인 보호](#36-코어-구간과-망-도메인-보호) |
| 그래도 남는 약점은? | [3.7 남는 한계](#37-남는-한계) |

- 이 문서는 보호 구조를 다룬다. 이 구조의 우회·남용은 [06. SBA Security](../security-risks/06-sba-security/README.md)와 [05. Core Security](../security-risks/05-core-security/README.md)에서, 기지국 쪽 인터페이스 위협은 [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md)에서 다룬다.
- OAuth 2.0과 토큰의 일반 원리는 [OAuth 2.0 & OIDC](../../security-fundamentals/pki-identity/oauth2-oidc.md)와 [Token Security](../../security-fundamentals/pki-identity/token-security.md), TLS는 [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md), 인증서는 [PKI & Certificates](../../security-fundamentals/pki-identity/pki-certificates.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 보호 대상 구간

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph A["사업자 A 망"]
        C["호출하는 망 기능"] -->|"SBI 호출"| P["제공하는 망 기능"]
        C -.->|"토큰 요청"| R["NRF"]
        G["기지국"] -->|"N2·N3"| K["AMF·UPF"]
        A1["SEPP A"]
    end
    subgraph B["사업자 B 망"]
        B1["SEPP B"]
    end
    A1 ---|"N32"| B1
    C --> A1
```

텍스트 설명: 사업자 A 망 안에서 호출하는 망 기능(NF Service Consumer)은 서비스 기반 인터페이스(SBI)로 제공하는 망 기능(NF Service Producer)을 호출하고, 필요하면 NRF에 접근 토큰(Access Token)을 요청한다. 기지국은 N2와 N3로 AMF·UPF와 연결되는데 이 구간은 SBA가 아니라 별도의 전송 구간이다. 다른 사업자 망과의 제어 평면 메시지는 각 사업자의 SEPP를 지나 N32 인터페이스로 오간다. 이 그림은 설명용 모델이며 실제 배치는 사업자에 따라 다르다.

| 구간 | 무엇을 보호하는가 | 이 문서에서 |
|------|------------------|-------------|
| 코어 안 SBI(망 기능 사이) | 호출자(NF Service Consumer) 확인, 메시지 기밀·무결성(Integrity), 호출 권한 | 3.1~3.4 |
| 사업자 사이(N32) | 로밍 시 제어 평면 메시지 | 3.5 |
| 기지국–코어(N2·N3) 등 | 시그널링과 사용자 데이터의 전송 구간 | 3.6 |

### 2.2 한 번의 호출이 묻는 네 가지

망 기능 하나가 다른 망 기능을 호출할 때 보안은 네 가지를 묻는다.

| 질문 | 무엇으로 답하는가 |
|------|-------------------|
| 호출한 쪽이 정말 그 망 기능인가? | 상호 인증. 전송 계층 보호를 쓰면 TLS의 인증서로, 다른 수단으로 망 보안이 제공되면 그 수단에 의한 인증으로 한다 |
| 전달 중 엿보거나 바꿀 수 없는가? | 전송 계층 보호(TLS). 다른 수단으로 망 보안이 제공되지 않을 때 쓴다 |
| 호출한 쪽이 이 서비스를 요청할 권한이 있는가? | 접근 토큰 또는 로컬 정책 기반 인가(Authorization) |
| 요청 내용 자체가 안전한가? | 입력 검증(Input Validation), 속도 제한(Rate Limiting) 같은 API 보호 |

- 앞의 세 가지는 5G 표준이 정의한 보호 구조이고, 네 번째는 표준 밖의 구현·운영 통제다. 네 번째는 [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md)에서 다루는 일반 API 보안과 겹친다.
- 4G 코어는 노드 사이 정의된 인터페이스 위주였고, 5G는 호출 관계가 훨씬 유연해졌다. 그만큼 "허용된 호출만 통과"를 확인하는 일이 중요해졌다([5G Security Architecture 2.2 서비스 기반 아키텍처](5g-security-architecture.md#22-서비스-기반-아키텍처)).

## 3. 상세 (Details)

### 3.1 상호 인증과 전송 보호

- 서비스 기반 인터페이스는 HTTP/2 위에서 동작한다. 다른 수단으로 망 보안이 제공되지 않는 경우 SBI 메시지의 전송 계층 보호에 TLS(Transport Layer Security)를 쓰도록 규정되어 있다. 물리적 보안이나 IP 계층 망 도메인 보안(NDS/IP) 같은 다른 수단으로 보안이 제공되는 구성에서는 TLS를 쓰지 않을 수 있다.
- 망 기능은 서로를 확인하는 상호 인증을 지원해야 한다. TLS를 쓰면 TLS 계층의 인증서 기반 인증으로 하고, 전송 계층 보호를 쓰지 않는 경우에는 NDS/IP나 물리적 보안에 의한 암묵적 인증(Implicit Authentication)이 허용될 수 있다. 인증서의 형식과 발급 체계는 PKI 규격에 따른다.
- 직접 통신(Direct Communication)과 간접 통신(SCP 경유)은 구분해야 한다. 간접 통신에서는 망 기능과 SCP 사이의 홉별 인증(Hop-by-hop Authentication)을 바탕으로 인증을 구성할 수 있어, 호출자와 제공자 사이의 종단 간(End-to-end) 상호 인증이 그대로 성립하는 것은 아니다.
- **TLS 지원 요구와 실제 켜서 운영하는 것은 다르다.**
- TLS가 해 주는 것은 채널 보호와 상대 인증이다. 이것만으로 호출 권한이 정해지지는 않는다. 같은 TLS 연결 위에서 어떤 서비스를 호출해도 되는지는 별도 인가의 문제다.

### 3.2 토큰 기반 인가

호출 권한은 OAuth 2.0(Open Authorization 2.0) 기반의 접근 토큰으로 정할 수 있다. NRF가 인가 서버(Authorization Server) 역할을 한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant C as 호출하는 망 기능
    participant N as NRF
    participant P as 제공하는 망 기능
    C->>N: 접근 토큰 요청 (대상 서비스·범위)
    Note over N: 호출자 인증, 권한 확인, 토큰 서명
    N-->>C: 접근 토큰
    C->>P: 서비스 요청 + 접근 토큰
    Note over P: 서명·유효기간·호출자·범위 확인
    P-->>C: 응답
```

텍스트 설명: 호출하는 망 기능이 NRF에 대상 서비스와 범위를 밝혀 접근 토큰을 요청하면, NRF가 호출자를 인증하고 권한을 확인한 뒤 서명한 토큰을 발급한다. 호출하는 쪽은 서비스 요청과 함께 토큰을 보내고, 제공하는 쪽은 서명, 유효기간, 호출자, 범위를 확인한 뒤 응답한다. 이 그림은 설명용 모델이며 실제 메시지 구성은 *3GPP TS 33.501*과 *3GPP TS 29.510*을 따른다.

- 접근 토큰은 JSON Web Token(JWT) 형식이고 JSON Web Signature(JWS)로 보호된다. 보호 방식은 NRF의 디지털 서명(Digital Signature) 또는 MAC이며, 규격은 MAC도 허용하지만 사전 공유 키(PSK:Pre-Shared Key)의 배포·관리가 복잡해 권장하지 않는다고 설명한다.
- 토큰에는 발급자(NRF의 NF 인스턴스 ID), 호출자 NF의 인스턴스 ID, 대상(제공자의 NF 종류 또는 인스턴스), 허용 범위(Scope), 만료 시각(Expiration Time) 같은 정보가 들어간다. 범위는 서비스 이름만으로 접근을 허용하는 방식과 서비스 이름에 리소스·작업을 더해 지정하는 방식으로 구성할 수 있고, 어느 수준을 요구할지는 제공자의 로컬 설정에 따른다.
- 제공하는 쪽은 토큰의 무결성, 대상, 범위, 필요하면 호출자 식별과 추가 정보를 확인한다. 만료 시각만 확인하는 것이 아니다.
- OAuth 2.0 프레임워크는 NRF와 망 기능이 지원해야 하는 기능이지만 모든 서비스 요청이 반드시 토큰을 쓴다는 뜻은 아니다. 토큰을 쓰지 않는 요청을 받아들일지는 제공하는 쪽의 로컬 설정에 따른다.
- 토큰의 효과는 **검증이 실제로 이뤄질 때** 성립한다. 서명·만료·범위·호출자 확인 중 하나라도 생략하면 토큰이 있어도 권한 통제가 약해진다([Token Security](../../security-fundamentals/pki-identity/token-security.md)).
- 로밍 중에는 방문망(Visited Network) NRF가 호출하는 쪽을 인증하고, 홈망(Home Network) NRF가 요청을 인가하며 토큰을 만든다. 두 NRF 사이의 신뢰는 SEPP 사이 N32의 상호 인증을 통한 간접 신뢰로 만들어진다. 토큰의 호출자·대상 정보에는 PLMN 식별 정보가 결합되고, 방문망 SEPP가 토큰의 호출자 PLMN 정보를 N32 문맥과 대조한다.

### 3.3 NRF의 역할과 보호

NRF(Network Repository Function)는 망 기능의 **전화번호부**이자 **허가증 발급소**다.

| 역할 | 내용 |
|------|------|
| 등록 | 망 기능이 자신의 프로파일(종류, 제공 서비스, 주소)을 등록한다 |
| 탐색 | 호출하려는 망 기능이 필요한 제공자를 찾는다 |
| 인가 서버 | 접근 토큰을 발급한다 |
| 등록·탐색 권한 확인 | 요청자를 인증한 뒤 해당 요청을 할 수 있는지 확인한다. 탐색 응답에는 요청자가 탐색할 권한이 있는 망 기능 인스턴스만 담는다 |

- 모든 NRF 요청에 반드시 접근 토큰이 쓰이는 것은 아니다. 요청 종류와 구성에 따라 인증·권한 확인 방식이 다르다.
- NRF가 신뢰의 중심이므로 NRF가 장악되면 탐색 결과가 조작되거나 토큰이 오남용될 수 있다. 그래서 NRF와의 통신은 상호 인증과 전송 보호 대상이고, 등록·탐색 요청에도 권한 확인이 필요하다.
- 위험은 구조에서 나온다. 모든 망 기능이 NRF를 믿으므로 NRF 신뢰가 깨지면 영향이 넓다. 이 위협은 [06. SBA Security](../security-risks/06-sba-security/README.md)에서 다룬다.

### 3.4 간접 통신과 SCP

호출하는 쪽과 제공하는 쪽 사이에 중계 기능(SCP:Service Communication Proxy)이 들어가는 구성이 있다.

- 직접 통신: 호출하는 쪽이 제공하는 쪽을 직접 호출한다.
- 간접 통신: 호출이 SCP를 거친다. 호출 경로가 여러 구간으로 나뉘므로 구간마다 전송 보호가 필요하다.
- 일반적인 토큰 기반 요청에서 접근 토큰의 최종 검증은 제공하는 쪽이 한다. 다만 간접 통신에서는 SCP도 범위를 확인하고, 필요하면 NRF에서 토큰을 얻거나 토큰의 허용 범위를 확인하는 절차에 관여한다. 따라서 "SCP는 토큰에 관여하지 않는다"고 쓰면 틀리고, "SCP가 호출 권한을 대신 판단해 주므로 제공하는 쪽 검증은 필요 없다"고 가정해도 안 된다.
- 어떤 구성이 쓰이는지, 중계 구간의 인증·인가를 어디서 확인하는지는 사업자 구성에 따라 다르다.

### 3.5 로밍 경계 SEPP

사업자 사이 로밍에서는 두 망의 제어 평면 메시지가 서로 오가야 한다. 각 사업자는 자기 망 경계에 SEPP(Security Edge Protection Proxy)를 두어 이를 맡는다. 두 SEPP 사이 인터페이스가 N32다.

| 구성 | 역할 |
|------|------|
| N32-c | 두 SEPP가 연결을 맺고 보호 방식을 협상하는 제어 구간 |
| N32-f | 보호된 메시지를 실제로 전달하는 구간 |

- SEPP는 메시지를 상대 사업자로 내보내기 전에 보호하고, 받은 메시지를 검증하고 정책을 적용한다. 단순한 방화벽(Firewall)이 아니라 메시지 단위의 보호와 정책 적용을 맡는 기능이다.
- N32-f 보호 방식은 중개 사업자(Roaming Intermediary)의 유무에 따라 정해진다. 중개자(IPX:Intermediary)가 없으면 TLS를 쓴다. IP 라우팅만 제공하는 중개자(예: IPX(IP eXchange))가 있으면 TLS 또는 PRINS(Protocol for N32 Interconnect Security)를 쓸 수 있다. 중개자가 메시지를 수정·관찰하거나 기능을 더해야 하면 PRINS를 쓴다.
- PRINS에서는 송신 SEPP가 보호 대상 메시지 요소를 JSON Web Encryption(JWE)으로 보호하고, 중개자는 허용된 변경 사항을 JWS로 서명해 전달한다. 수신 SEPP가 원본을 복원하고 중개자의 변경 사항을 검증해 적용한다. 변경할 수 있는 정보 요소(Information Element)는 두 SEPP가 교환하는 수정 정책(Modification Policy)으로 제한되므로, 중개자가 임의의 필드를 자유롭게 고칠 수 있는 구조가 아니다.
- SEPP는 내부 토폴로지 은닉(Topology Hiding)을 해야 하고, 상호 인증과 메시지 보호, 속도 제한, 출발지 위조 방지(Anti-spoofing) 같은 기능도 규정되어 있다. 허용된 메시지 유형만 통과시키는 필터링은 사업자의 정책에 따라 적용하는 기능으로 구분한다. 어떤 정책을 켜는지는 사업자와 파트너 계약에 따른다.
- SEPP는 로밍 제어 평면 메시지를 다루며, 로밍 중 모든 데이터가 SEPP를 지난다는 뜻이 아니다([5G Security Architecture 3.2 신뢰 경계와 책임](5g-security-architecture.md#32-신뢰-경계와-책임)).
- 4G 시대 로밍 시그널링(SS7·Diameter)과의 차이는 규격이 로밍 경계에서 메시지 단위 보호와 정책 적용을 구조에 넣었다는 점이다. 다만 실제 적용 수준은 사업자 구성과 파트너 정책에 달려 있다.

### 3.6 코어 구간과 망 도메인 보호

SBA 밖의 구간도 보호 대상이다. 이를 망 도메인 보안(Network Domain Security)이라 한다.

| 인터페이스 | 대상 | IPsec(ESP·IKEv2 인증) | DTLS |
|------------|------|----------------------|------|
| N2(기지국–AMF) | 제어 평면 | 구현·지원 요구 | 지원 요구 |
| N3(기지국–UPF) | 사용자 평면 | 구현·지원 요구 | 별도 요구 없음 |
| Xn-C(기지국 사이 제어) | 제어 평면 | 지원 요구 | 지원 요구 |
| Xn-U(기지국 사이 사용자) | 사용자 평면 | 지원 요구 | 별도 요구 없음 |
| F1-C(CU–DU 제어) | 제어 평면 | 구현·지원 요구 | 지원 요구 |
| F1-U(CU–DU 사용자) | 사용자 평면 | 구현·지원 요구 | 별도 요구 없음 |
| E1(CU-CP–CU-UP) | 제어 평면 | 구현·지원 요구 | 지원 요구 |

- 모든 인터페이스에서 기밀성(Confidentiality)·무결성·재생 방지 보호가 요구되며, **구현·지원 요구와 실제 적용은 다르다.** 각 인터페이스의 실제 보호 방식과 적용 구성은 규격 요구와 사업자 보안 정책(Security Policy)에 따라 정해진다. 물리적으로 보호된 환경(Physically Protected Environment)을 근거로 할 때는 그 환경이 해당 노드뿐 아니라 주변 노드와 링크까지 포함해야 한다.
- 모든 구간이 IPsec만 쓰는 것도, 모든 구간이 DTLS를 지원하는 것도 아니다. F1-C와 F1-U는 서로 독립적으로 보호할 수 있다.
- 사업자 경계는 도메인 사이 구간 보호를 위해 경계에 보안 게이트웨이(Security Gateway)를 둔다.
- 구간 보호의 대표 수단은 IPsec(Internet Protocol Security)이다. 규격은 보호 요구와 함께 보호 수단의 **구현·지원**을 요구하고, 물리적으로 보호된 환경 등 사업자가 신뢰할 수 있다고 판단하는 환경에서는 그 요구 범위 안에서 실제 적용을 달리 정할 수 있다. 구현·지원 요구와 실제 운영은 구분해야 한다.
- 구간 보호를 쓰더라도 이는 **구간(홉)** 보호다. 구간 끝의 장비가 장악되면 구간 보호는 그 지점 이후를 지키지 못한다.
- 이 구간들의 위협 시나리오는 [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md)에서 다룬다.

### 3.7 남는 한계

| 한계 | 왜 남는가 | 영향 | 대응 방향 |
|------|-----------|------|-----------|
| 전송 보호 미적용 | TLS 지원이 요구되더라도 다른 수단으로 망 보안이 제공되지 않는 구간에서 실제 적용 여부를 확인해야 한다 | 전송 중 도청·변조 위험이 남을 수 있다 | 인터페이스별 실제 보호 수단과 신뢰 환경의 범위 점검 |
| 서비스 인가(Service Authorization) 검증 생략 | 토큰 기반 인가나 로컬 인가 정책에 따른 정적 인가(Static Authorization)가 올바르게 적용되지 않으면 호출 권한을 확인할 수 없다 | 허용되지 않은 망 기능 서비스 호출이 가능해진다 | 적용된 인가 방식에 따라 토큰 검증(서명·만료·범위·대상·호출자 관련 정보)이나 로컬 정책 검증 확인 |
| 과도한 토큰 범위 | 서비스 수준 범위만으로 충분하지 않거나 추가 범위가 과도하게 부여될 수 있다. 세분화 정도는 제공하는 쪽의 설정에 따른다 | 토큰 탈취·오용 시 허용 범위 안에서 피해가 커진다 | 최소 범위 발급, 유효기간 관리(구체적 기준은 표준이 일률로 정하지 않는다) |
| NRF 신뢰 집중 | NRF가 등록·탐색·토큰 발급에 관여한다 | NRF 침해가 관련 망 기능의 신뢰·인가 절차에 영향을 줄 수 있다 | NRF 접근 통제(Access Control)·상호 인증·자격 증명(Credential) 보호·변경 감사 |
| 중계 구간 가정 | 중계 기능(SCP 등)을 쓰면 직접 통신과 인증 관계가 달라지고, 중계 기능이 인가를 대신한다고 가정하기 쉽다 | 중계 경로 우회나 경로별 인증·인가·정책 불일치로 통제가 약해질 수 있다 | 제공하는 쪽의 인가 검증 유지, 중계 경로에서 누가 무엇을 검증하는지 명확히 함 |
| 로밍 정책 미설정 | SEPP의 메시지 보호·수정 정책은 파트너·중개자별 합의와 구성이 필요하다 | 부적절한 메시지 변경이나 정책 불일치가 생길 수 있다 | 파트너·중개자별 정책 구성, 기본 검증 규칙과 대조, 변경 검토 |
| 요청 내용 자체 | 인증·인가 성공은 입력 데이터의 안전성을 보장하지 않는다 | 입력 악용, API 남용, 자원 고갈(Resource Exhaustion) | 입력 검증, 자원 사용량 통제, 속도 제한(표준의 공통 의무가 아니라 일반 API 보안 통제(Security Control)) |
| 보호 연결의 종단점(Endpoint) | TLS·IPsec은 설정된 보호 연결의 종단점 사이를 보호한다 | 종단 장비가 침해되면 그 장비에서 처리되는 데이터와 키가 노출될 수 있다 | 종단 장비 보안·키 보호 강화, 필요하면 응용 계층 보호 추가 |

- 이 표는 이 지식베이스가 정리한 한계 목록이며 표준의 공식 분류가 아니다.

## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 코어 내부를 폐쇄망이라 믿고, 다른 보호 수단의 근거 없이 SBI 전송 보호와 상호 인증을 적용하지 않는다 | 한 곳 침입 시 호출 위조·평문 관찰 | 규격이 요구하는 TLS 또는 다른 수단에 의한 보호와 상호 인증 방식 적용, 신뢰 환경 가정 점검 → [06. SBA Security](../security-risks/06-sba-security/README.md) |
| 접근 토큰을 쓰지만 제공하는 쪽이 서명·만료·범위를 확인하지 않는다 | 토큰이 있어도 권한 통제 불가 | 검증 항목 구현·시험 |
| 토큰 범위를 넓게, 유효기간을 길게 발급한다 | 탈취된 토큰의 피해 확대 | 최소 범위, 짧은 유효기간(보안 권고이며 표준이 값을 정하지 않는다) |
| NRF의 인가 서버·등록·탐색 역할을 고려하지 않고 일반 망 기능과 같은 수준으로 보호한다 | NRF 장악 시 코어 전반 영향 | NRF 접근·변경 통제, 감사 → [05. Core Security](../security-risks/05-core-security/README.md) |
| 중계 기능이 인가를 대신한다고 보고 제공하는 쪽의 인가 검증을 생략한다 | 중계 우회 호출 | 제공하는 쪽의 인가 검증 유지, 간접 통신에서 누가 어떤 검증을 하는지 구분 |
| SEPP에서 파트너·중개자별 수정 정책을 구성하지 않거나 과도하게 허용한다 | 허용되지 않은 변경이나 부적절한 메시지가 로밍 경계를 통과 | 파트너별 정책 구성, 기본 검증 규칙과 대조, 변경 검토 |
| N2·N3의 IPsec 구현 지원 요구를 확인하지 않고, 실제 보호 적용 여부와 물리적 신뢰 환경도 점검하지 않는다 | 배치 환경의 위협에 맞지 않는 보호 수준으로 도청·변조 위험이 남을 수 있다 | IPsec·IKEv2 구현 지원 여부를 확인하고, 암호 보호 적용 여부는 사업자 보안 결정과 물리적 신뢰 환경에 따라 점검 → [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md) |
| 인증서 기반 인증을 쓰면서 망 기능 인증서의 발급·갱신·폐기를 관리하지 않는다 | 만료·유출 인증서로 호출자 위조 | 인증서 수명주기 관리, 폐기 확인 |

- 일반 API와 토큰의 위협은 [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md)와 겹친다. 망 기능이 컨테이너 등 가상화 기반에서 실행되는 경우의 위협은 [08. NFV & Cloud](../security-risks/08-nfv-cloud/README.md)에서 다룬다.
- SBA의 호출 인가는 Zero Trust 관점과도 맞닿아 있다([Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md)).

## 5. 심화 (Advanced)

### 5.1 보호 수단 비교

| 보호 수단 | 막으려는 것 | 확인해 주는 것 | 확인해 주지 않는 것 |
|-----------|-------------|----------------|---------------------|
| TLS 상호 인증 | 호출자 위조, 도청, 변조 | 인증서 검증과 개인키 소유 증명(Proof of Possession)으로 TLS 종단의 상대를 인증 | 인증된 상대가 이 서비스를 호출할 권한이 있는지 |
| 접근 토큰 | 권한 없는 호출 | NRF가 발급한 유효한 토큰이며, 제공하는 쪽이 서비스 범위와 적용 가능한 대상·호출자 관련 정보를 검증해 요청을 인가했다는 것 | 채널 보호, 토큰 소지자의 현재 신원. 탈취되면 유효기간과 범위 안에서 오용될 수 있다 |
| 정적 인가(로컬 인가 정책) | 인가되지 않은 서비스 탐색·호출 | NRF와 제공하는 쪽의 로컬 인가 정책에 따른 허용 여부. 토큰 기반 인가를 쓰지 않을 때 적용 | 정책의 적절성, 정책 변경의 정당성, 전송 보호 |
| 응용 계층 메시지 보호(로밍 PRINS) | 중개 사업자의 임의 변조 | 보호된 메시지의 무결성과, 수정 정책이 허용한 정보 요소의 변경과 그 외 변경의 구분 | 허용된 변경이 업무상 정당한지 |
| IPsec 구간 보호 | 구간 도청·변조 | 협상된 IPsec 연결의 종단점 사이에서 무결성·재생 방지와 설정에 따른 기밀성 보호 | 종단점 및 그 이후 장비와 처리 데이터의 안전 |

- 한 수단이 모든 질문에 답하지 않는다. 전송 보호, 호출자 확인, 권한 확인은 서로 다른 층이다.

### 5.2 신뢰 도메인과 보안 게이트웨이

망 도메인 보안(NDS/IP)은 단일 관리 권한(Single Administrative Authority)이 관리하는 네트워크를 보안 도메인(Security Domain)으로 보고, 도메인 경계를 보안 게이트웨이(SEG:Security Gateway)로 보호한다. NDS/IP 트래픽은 도메인에 드나들기 전에 SEG를 지난다. 한 사업자 망이 하나의 도메인이 될 수도 있고 여러 하위 도메인으로 나뉠 수도 있으며, 도메인마다 SEG를 하나 이상 둘 수 있다. SEG의 필터링·방화벽 정책은 규격이 구체적으로 정하지 않는다. 이 구조는 구간 보호가 어디에서 시작하고 끝나는지를 설명하는 틀이며 모든 5GC 내부 구성에 같은 물리 구조를 강제하지 않는다. 세부는 *3GPP TS 33.210*에서 확인한다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | SBA 보안, 토큰 기반 인가, SEPP·N32 보호, 망 도메인 보안 |
| *3GPP TS 29.500* | 서비스 기반 인터페이스 일반 사항(Technical Realization of Service Based Architecture) |
| *3GPP TS 29.510* | NRF 서비스(등록·탐색·접근 토큰) |
| *3GPP TS 33.210* | 망 도메인 보안(IP 계층) |
| *3GPP TS 33.310* | 인증서 프로파일(SBA 엔터티의 TLS·토큰 서명 검증용, IPsec/IKEv2·DTLS용은 해당 인터페이스 요구가 참조하는 절) |
| IETF *RFC 6749*, *RFC 7519* | OAuth 2.0, JSON Web Token |
| IETF *RFC 7515*, *RFC 7516* | JSON Web Signature, JSON Web Encryption |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [5G Authentication](authentication.md)
- [NAS & Access Stratum Security](nas-access-stratum-security.md)
- [Security Risks 06. SBA Security](../security-risks/06-sba-security/README.md) — 이슈 카탈로그
- [Security Risks 05. Core Security](../security-risks/05-core-security/README.md) — 이슈 카탈로그
- [OAuth 2.0 & OIDC](../../security-fundamentals/pki-identity/oauth2-oidc.md)

## 출처

- 3GPP, *TS 33.501*, *TS 29.500*, *TS 29.510*, *TS 33.210*, *TS 33.310*.
- IETF, *RFC 6749*, *RFC 7519*, *RFC 7515*, *RFC 7516*.
- 위 규격의 내용을 한국어로 재구성했고, 2.1의 구간 표, 3.6의 보호 요구 표, 3.7의 한계 목록, 4의 실수·대응 표, 5.1의 비교표는 이 지식베이스의 설명 모델이다.
