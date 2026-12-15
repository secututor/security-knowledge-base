# 5G Security Architecture (5G 보안 아키텍처)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report

## 1. 개요 (What)

5G 보안 아키텍처는 **5G 시스템을 이루는 구성요소들이 서로 얼마나 믿을 수 있고, 그 사이를 무엇으로 보호하는가**를 정리한 구조다. 3GPP는 이를 *3GPP TS 33.501*(5G System의 보안 아키텍처와 절차(Security Architecture and Procedures for 5G System))에 정의한다. 이 지식베이스는 기준판을 *3GPP TS 33.501 V19.7.0 (Release 19)*로 통일해 쓴다.

5G 망은 여러 층으로 이루어진다. 사용자의 단말, 단말과 전파로 통신하는 기지국, 가입자를 인증하고 데이터를 중계하는 코어망(Core Network), 그리고 이들을 실행하는 가상화 기반이 있다. 아파트에 비유하면 **현관(무선 구간), 경비실(인증), 관리 사무소(코어), 동과 동 사이 통로(인터페이스)** 마다 잠금 방식이 다르다. 한 곳의 잠금이 튼튼해도 다른 곳이 열려 있으면 전체 보호가 성립하지 않는다.

| 질문 | 이 문서에서 |
|------|-----------|
| 5G 시스템은 무엇으로 이루어지는가? | [2.1 5G 시스템의 구성](#21-5g-시스템의-구성) |
| 코어 망 기능(NF:Network Function)은 서로 어떻게 호출하는가? | [2.2 서비스 기반 아키텍처(Service-Based Architecture)](#22-서비스-기반-아키텍처) |
| 4G와 무엇이 달라졌는가? | [2.3 4G와 달라진 점](#23-4g와-달라진-점) |
| 5G 보안은 무엇을 몇 가지로 나눠 보는가? | [3.1 보안 도메인(Security Domain) 구분](#31-보안-도메인-구분) |
| 누가 누구를 믿는가? | [3.2 신뢰 경계와 책임](#32-신뢰-경계와-책임) |
| 구간마다 무엇이 보호하는가? | [3.3 구간별 보호 지도](#33-구간별-보호-지도) |
| 표준 기능과 실제 운영은 어떻게 다른가? | [4. 보안 관점](#4-보안-관점-security-relevance), [5.1 표준의 요구와 실제 적용](#51-표준의-요구와-실제-적용) |

- 이 문서는 구조와 신뢰 관계(Trust Relationship)를 다룬다. 식별자 보호, 인증, 키, NAS(Non-Access Stratum)와 접속 계층 보호, 서비스 기반 인터페이스(SBI:Service-Based Interface) 보호는 이어지는 문서에서 각각 설명한다([Fundamentals README 2. 문서 목록](README.md#2-문서-목록)).

## 2. 배경 / 원리 (Why & How)

### 2.1 5G 시스템의 구성

5G 시스템은 크게 단말(UE:User Equipment), 무선 접속망(NG-RAN:Next Generation Radio Access Network), 코어망(5GC:5G Core), 그리고 코어 밖의 데이터망(DN:Data Network)으로 나뉜다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["단말 UE<br>ME + USIM"] --> G["기지국 gNB<br>NG-RAN"]
    G --> A["AMF<br>접속·이동성"]
    G --> P["UPF<br>사용자 평면"]
    A --> S["SMF<br>세션 관리"]
    S --> P
    A --> AU["AUSF·UDM<br>인증·가입자 데이터"]
    P --> D["데이터망<br>인터넷·기업망"]
    N["NRF·PCF 등<br>서비스 기반 망 기능"] -.-> A
    N -.-> S
```

텍스트 설명: 단말은 무선 구간으로 기지국(gNB:next generation NodeB)에 접속한다. 기지국은 제어 신호를 접속·이동성 관리 기능(AMF:Access and Mobility Management Function)으로, 사용자 데이터를 사용자 평면 기능(UPF:User Plane Function)으로 보낸다. AMF는 세션 관리 기능(SMF:Session Management Function)과 인증·가입자 데이터 기능(AUSF:Authentication Server Function, UDM:Unified Data Management)과 연동하고, SMF는 UPF를 제어한다. UPF가 사용자 데이터를 데이터망으로 내보낸다. 점선은 등록·탐색·정책 같은 서비스를 제공하는 다른 망 기능이 코어 안에서 서로 호출하는 관계를 뜻한다. 이 그림은 설명용 모델이며 실제 배치는 사업자와 제품에 따라 다르다.

| 구성요소 | 역할 | 보안에서 맡는 일 |
|----------|------|------------------|
| 단말(UE) | 단말 장비(ME:Mobile Equipment)와 가입자 식별·인증 모듈(USIM:Universal Subscriber Identity Module)로 구성 | USIM이 가입자 자격 증명(Credential)을 보관하고 인증에 쓴다. 인증 계산은 USIM과 ME가 나눠 수행한다 |
| 기지국(gNB) | 무선 접속을 제공하는 NG-RAN 노드 | 무선 구간 보호의 한쪽 끝. 코어로 가는 인터페이스를 가진다 |
| AMF | 단말 등록, 접속, 이동성 관리 | NAS 시그널링의 종단. 서빙망(Serving Network)의 보안 앵커 기능(SEAF:Security Anchor Function)이 AMF를 통해 제공된다 |
| SMF | 데이터 세션 관리, UPF 제어 | 세션 설정, 사용자 평면 보안 정책(Security Policy)의 전달 |
| UPF | 사용자 데이터 패킷 처리와 전달 | 사용자 평면 경로의 중계 지점 |
| AUSF | 인증 서버 기능 | 홈망(Home Network)에서 인증 요청을 처리하고 단말의 응답을 확인해 결과를 서빙망에 알린다(인증 값(Authentication Vector) 생성은 UDM과 연계된 ARPF) |
| UDM | 가입자 데이터 관리 | 가입자 인증 자격 증명을 저장·처리하는 기능(ARPF:Authentication credential Repository and Processing Function)과 연계되고, 가입자 식별자 복원 기능(SIDF:Subscription Identifier De-concealing Function)을 서비스로 제공한다 |
| NRF | 망 기능의 등록과 탐색(Network Repository Function) | 어떤 망 기능이 존재하고 어떤 서비스를 제공하는지의 기준 정보. 망 기능 서비스 인가(Authorization)에 쓰는 접근 토큰(Access Token)을 발급하는 인가 서버(Authorization Server) 역할도 한다 |
| SEPP | 사업자 사이 로밍 경계의 보안 프록시(Security Edge Protection Proxy) | 사업자 사이 제어 평면(Control Plane) 메시지의 보호와 정책 적용. 단순 방화벽(Firewall)이 아니다 |

- SEAF는 별도 망 기능이 아니라 AMF를 통해 제공되는 서빙망의 인증 앵커 기능이고, ARPF·SIDF는 UDM과 연계되는 기능이다. 이 기능들을 어느 장비에 어떻게 합쳐 구현하는지는 제품에 따라 다르다. 세부는 [5.2 인증 관련 기능의 분담](#52-인증-관련-기능의-분담)에 있다.
- 사용자 평면은 UPF 하나만 지나는 구조뿐 아니라 여러 UPF를 N9 인터페이스로 이어 쓰는 구조도 있다.
- 기지국(gNB)은 구현·배치 구조에 따라 중앙 부분(CU:Central Unit)과 분산 부분(DU:Distributed Unit)으로 나눠질 수 있고, CU는 다시 제어(CU-CP)와 사용자 데이터(CU-UP)로 나눠질 수 있다. 모든 gNB가 분리되는 것은 아니다. 분리되면 F1-C(CU-CP와 DU), F1-U(CU-UP와 DU), E1(CU-CP와 CU-UP) 인터페이스로 연결된다. 이 분리가 만드는 내부 인터페이스의 위협은 [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md)에서 다룬다.

### 2.2 서비스 기반 아키텍처

4G 코어(EPC:Evolved Packet Core)는 MME, HSS, SGW, PGW 같은 노드 사이에 정의된 참조점(Reference Point)·인터페이스 중심으로 구성되었다. 5G 코어는 이 참조점 구조(N1, N2, N3, N4, N6 등)를 유지하면서, **제어 평면(Control Plane)** 에 망 기능이 서로 서비스를 제공하고 호출하는 **서비스 기반 아키텍처(SBA:Service-Based Architecture)** 를 도입했다.

- 망 기능(NF)은 서비스를 제공하는 쪽과 호출하는 쪽이 될 수 있다. 호출은 **서비스 기반 인터페이스(SBI)** 로 이루어지며 HTTP/2(Hypertext Transfer Protocol version 2) 위에서 동작한다. 전송 보호로 TLS가 지원되도록 요구되고, 다른 수단으로 망 보안이 제공되지 않으면 TLS를 쓴다(*3GPP TS 29.500*).
- 새 망 기능이 등장하면 NRF에 등록하고, 다른 망 기능은 NRF에서 필요한 기능을 찾아 호출한다. 그래서 **누가 누구를 호출해도 되는가**를 확인하는 인가(Authorization)가 보안의 핵심 문제가 된다.
- **사용자 평면(User Plane)** 은 SBA가 아니라 UPF를 지나는 터널 경로를 따르고, 제어 평면과 별도의 프로토콜로 제어된다.

| 비교 항목 | 4G 코어(EPC) | 5G 코어 |
|-----------|-------------|---------|
| 아키텍처 모델 | 참조점 기반 | 참조점 기반과 서비스 기반이 함께 있다 |
| 제어 평면 통신 | MME·HSS·SGW·PGW 등 사이의 정의된 인터페이스 | SBA 영역에서는 망 기능의 서비스 제공·호출(참조점 인터페이스도 함께 쓰인다) |
| 서비스 탐색(Service Discovery) | 인터페이스 중심의 연결 | NRF에 등록하고 탐색 |
| 호출 인가 | 인터페이스별 보안 | 기존 보호에 더해 OAuth 2.0 기반 서비스 인가(접근 토큰)를 쓸 수 있다 |
| 보안 쟁점 | 노드 간 시그널링 보호 | SBA에서 특히 강조되는 점검 영역: 호출자 신원, 인가 범위, API 입력, 서비스 폭주 |

- 위 비교는 설계 경향이다. 4G 코어에도 인터페이스를 통한 서비스 제공과 인터페이스별 인증·보호 수단이 있고, 5G에도 참조점 인터페이스가 그대로 있다. SBA의 호출 보호가 실제로 켜져 있는지는 사업자 구성에 달려 있다.
- OAuth 2.0 기반 인가는 모든 요청에 무조건 적용되는 것이 아니라, 이를 쓰도록 구성된 경우 NRF가 발급한 접근 토큰으로 이루어진다.

### 2.3 4G와 달라진 점

5G는 4G에서 알려진 약점을 줄이도록 설계된 부분이 있다. 아래는 구조적 차이의 요약이며, 각 항목은 이어지는 문서에서 자세히 다룬다.

| 영역 | 4G | 5G에서 정의된 개선 | 한계 |
|------|----|-------------------|------|
| 가입자 식별자 | 유효한 임시 식별자가 없는 초기 접속 같은 상황에서 영구 식별자(IMSI:International Mobile Subscriber Identity)가 평문으로 노출될 수 있었다 | 영구 식별자(SUPI:Subscription Permanent Identifier)를 공개키 기반(ECIES)으로 은폐한 식별자(SUCI:Subscription Concealed Identifier)를 전송 | 은폐하지 않는 방식(null scheme)도 정의되어 있고, 이 방식에서는 SUPI 기밀성(Confidentiality)이 제공되지 않는다 |
| 인증 | 홈망(HSS)이 인증 벡터(AV:Authentication Vector)를 만들고 서빙망이 사용 | 5G-AKA·EAP-AKA'에서 서빙망 이름(Serving Network Name) 확인, 홈망의 인증 통제(Increased Home Control)와 결과 확인, 앵커 키(Anchor Key)를 포함한 확장된 키 계층(Key Hierarchy) | 로밍과 구성에 따라 적용 방식이 다르다 |
| 사용자 데이터 | 사용자 평면 암호화는 지원하며 적용은 사업자 선택이다. 단말–기지국(Uu) 사용자 평면 패킷에는 무결성(Integrity) 보호를 적용하지 않도록 규정되어 있었다(릴레이 노드 구간의 일부 예외 제외) | 사용자 평면 무결성 보호가 정의됨 | 켜는 것은 SMF가 주는 세션별 보안 정책(필수·선호·불필요(Required·Preferred·Not Needed))과 단말·기지국의 지원 능력(Security Capabilities)에 따른다 |
| 코어 구조 | 참조점 기반 인터페이스 | 참조점에 더해 SBA와 호출 인가가 표준에 포함 | 인가·전송 보호가 실제로 구성되어 있어야 효과가 있다 |
| 확장 구조 | 주로 단일 망 구조(가상화 도입 사례는 있었다) | 네트워크 슬라이싱, 가상화·클라우드 기반, 개방형 RAN(Open RAN)이 구조의 주요 요소로 들어옴 | 격리·공급망(Supply Chain) 문제의 중요성이 커진다 |

- 표에서 "정의됨"은 표준이 기능을 규정했다는 뜻이다. 모든 사업자가 같은 방식으로 켜 두었다는 뜻이 아니다.

## 3. 상세 (Details)

### 3.1 보안 도메인 구분

*3GPP TS 33.501*은 5G 시스템의 보안 기능을 다섯 개의 보안 도메인으로 나눠 설명하고, 보안 가시성(Visibility)과 설정 가능성(Configurability)은 별도로 다룬다. 개념 설명에서는 이를 포함해 여섯 묶음으로 설명할 수도 있지만, 표준의 공식 분류는 다섯 도메인과 별도 규정이다. 구분은 이해를 위한 것이며 완전히 독립된 경계는 아니다. 한 메커니즘이 여러 도메인에 걸칠 수 있다.

| 도메인 | 보호하려는 것 | 이 지식베이스에서 |
|--------|--------------|-------------------|
| 망 접속 보안(Network Access Security) | 단말이 망에 안전하게 접속하고 서비스를 받는 것. 식별자 은폐(Identifier Concealment), 인증, 무선 구간과 NAS 보호 | 02~05 |
| 망 도메인 보안(Network Domain Security) | 사업자 망 안의 노드 사이 시그널링과 사용자 데이터 교환 | 06 |
| 사용자 도메인 보안(User Domain Security) | 사용자의 모바일 장비에 대한 접근 보호 | 03 |
| 응용 도메인 보안(Application Domain Security) | 사용자 도메인과 사업자 도메인(Provider Domain)의 응용 사이 메시지 교환 | 이 문서 |
| SBA 도메인 보안(SBA Domain Security) | 서비스 기반 아키텍처 망 기능 사이의 서비스 통신과 인가 | 06 |
| 보안 가시성·설정 가능성(별도) | 사용자가 보안 기능의 동작 여부를 알고 설정할 수 있는 것 | 이 문서 |

- 숫자 문서는 [Fundamentals README 2. 문서 목록](README.md#2-문서-목록)의 순서다.
- 응용 도메인 보안과 가시성·설정 가능성은 망 안의 보호 메커니즘이라기보다 응용과 사용자 쪽 요구에 가깝다. 이 하위 영역은 망 접속, 망 도메인, SBA 도메인을 중심으로 설명한다.

### 3.2 신뢰 경계와 책임

5G는 가입자 정보를 가진 쪽(홈망)과 현재 단말을 받는 쪽(서빙망)을 나눠 생각한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph SUB["가입자 영역"]
        U["단말 UE"] --- US["USIM<br>가입자 자격 증명"]
    end
    subgraph SRV["서빙망"]
        G["gNB"] --> A["AMF·SEAF"]
    end
    subgraph HOME["홈망"]
        AU["AUSF"] --> UD["UDM<br>ARPF·SIDF"]
    end
    U --> G
    A --> SE["SEPP<br>로밍 시 사업자 경계"]
    SE --> AU
```

텍스트 설명: 가입자 영역의 단말과 USIM은 서빙망의 기지국을 통해 접속한다. 서빙망의 AMF와 SEAF는 인증을 시작하지만, 인증 자격 증명은 홈망의 UDM이 보관하고 AUSF가 홈망 쪽 인증을 수행한다. 로밍이 아닐 때 서빙망과 홈망은 같은 사업자의 망이고, 로밍일 때 두 망 사이의 제어 평면 메시지는 각 사업자의 SEPP를 지난다. SEPP가 보호하는 것은 사업자 사이 제어 평면 메시지 교환이며, 로밍 시 모든 데이터가 SEPP를 지난다는 뜻은 아니다. 이 그림은 설명용 모델이며 실제 구성은 사업자에 따라 다르다.

| 주체 | 믿는 것 | 믿지 않는 것 |
|------|---------|--------------|
| 단말과 USIM | 홈망이 가입자 자격 증명을 안전하게 보관한다 | 무선 구간의 다른 단말·가짜 기지국(False Base Station) |
| 서빙망 | 홈망이 가입자를 인증한다 | 단말이 보내는 식별자와 요청의 진위(인증 전까지) |
| 홈망 | 자기 가입자 자격 증명, 자기 코어 안의 망 기능 | 서빙망이 인증 결과를 단독으로 확정하는 것 |
| 로밍 파트너 | 상대 사업자가 SEPP로 정책을 적용한다 | 상대 망이 보낸 시그널링의 내용(필터링·검증 대상) |

- 이 표는 5G 보안 설계를 이해하기 위한 설명 모델이며 표준의 공식 신뢰 모델 표가 아니다.
- 5G-AKA에서는 홈망이 가입자 자격 증명으로 인증 벡터를 만들고 AUSF가 인증 결과를 확인하며, 서빙망의 SEAF는 서빙망 쪽 앵커 역할을 한다. 서빙망이 홈망의 확인 없이 가입자 인증을 독자적으로 확정하는 구조가 아니라는 점이 핵심이다. 그래서 홈망 쪽 자격 증명과 홈망의 인증 기능이 장악되면 이후 모든 보호가 무너진다([05. Core](../security-risks/05-core-security/README.md)).
- 표의 "믿는 것"은 설계상의 가정이며 표준이 보증하는 사실이 아니다. 로밍 파트너 사이의 신뢰도 상호 합의된 정책과 메시지 검증을 전제로 한다.

### 3.3 구간별 보호 지도

| 구간 | 보호 대상 | 표준이 정의한 보호 수단 | 적용에서 확인할 것 | 위협 카테고리 |
|------|-----------|------------------------|--------------------|---------------|
| 가입자 식별자 | 영구 식별자 노출 | 영구 식별자를 은폐한 식별자(SUCI)로 전송 | 은폐 방식(null 방식 포함)과 설정 | [01](../security-risks/01-ue-privacy/README.md) |
| 단말 – AMF (NAS) | 시그널링의 기밀성(Confidentiality)·무결성 | NAS 보안 컨텍스트(NAS Security Context)와 알고리즘 협상(Algorithm Negotiation) | 허용 알고리즘 범위, 보안 모드(Security Mode Command) 적용 | [02](../security-risks/02-auth-nas/README.md) |
| 단말 – 기지국 (무선 구간) | 제어 신호와 사용자 데이터 | 무선 접속 계층의 암호화·무결성. 사용자 평면 무결성은 세션별 보안 정책에 따름 | 무결성 정책, 접속 전 단계의 노출 | [03](../security-risks/03-ran-security/README.md) |
| 기지국 – 코어 (N2·N3) | N2는 제어 신호(NGAP), N3는 사용자 데이터(GTP-U) | 기밀성·무결성·재생 방지(Replay Protection) 보호 요구와 IPsec 구현·인증서 기반 인증(N2는 DTLS 지원 포함) 같은 요구가 정의되고, 실제 보호 방식(Protection Scheme)과 적용 구성은 그 요구와 사업자 보안 정책에 따라 정해지며 물리적 보안 환경(Secure Environment) 등 다른 보호 수단도 고려된다 | 인터페이스별 IPsec 구현 지원 여부, 실제 보호 적용 판단, 폐쇄망 가정 | [04](../security-risks/04-gnb-interfaces/README.md) |
| 기지국 사이·내부 (Xn·F1·E1) | 기지국 사이 시그널링, CU·DU 분리 구조의 내부 연결 | 인터페이스별 IPsec·DTLS 지원 요구가 정의됨(인터페이스마다 다름) | 요구 수준과 실제 적용 | [04](../security-risks/04-gnb-interfaces/README.md) |
| 코어 내부 (SBI) | 망 기능 사이 호출 | TLS 전송 보호(지원 요구, 다른 수단으로 보안이 제공되지 않으면 사용), OAuth 2.0 기반 서비스 인가(접근 토큰) 또는 로컬 정책 기반 정적 인가(Static Authorization) | 직접·간접 통신(Direct·Indirect Communication) 구분, 상호 인증(Mutual Authentication)과 인가 검증의 적용 범위 | [06](../security-risks/06-sba-security/README.md) |
| 사업자 사이 (로밍) | 사업자 사이 제어 평면 메시지 | SEPP를 통한 보호와 정책 적용 | 파트너별 정책, 메시지 검증 | [06](../security-risks/06-sba-security/README.md) |
| 실행 기반 | 망 기능을 실행하는 가상화·컨테이너 | gNB의 보안 환경·운영 관리 접근 보호·소프트웨어 검증 같은 일부 요구는 3GPP가 규정하고, 가상화·컨테이너·관리 계층의 상세 통제는 ETSI NFV·클라우드 보안 규격과 사업자 통제로 보완. 제품 보안 보증(SCAS) | 이미지 출처·무결성, 격리, 오케스트레이션 권한, 패치·변경 관리(Change Management) | [08](../security-risks/08-nfv-cloud/README.md) |

- 표의 "표준이 정의한 보호 수단"은 지원이 요구되거나 선택지로 정의된 것이다. 같은 줄의 "적용에서 확인할 것"이 실제 운영에서 보호가 성립하는지를 가른다. 인터페이스별로 요구 수준과 선택 여지가 다르므로 [5.1 표준의 요구와 실제 적용](#51-표준의-요구와-실제-적용)에서 구분한다. N2·N3·Xn·F1·E1은 규격의 구현·지원 요구와 실제 보호 적용(규격 요구와 사업자 보안 정책에 따름)을 나눠 봐야 하며, 인터페이스별 요구는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호](sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에 있다.
- TLS와 OAuth 2.0은 역할이 다르다. TLS는 통신 채널을 보호하고, OAuth 2.0은 서비스 접근을 인가하며, 접근 토큰은 그 인가 결과를 나타낸다.

### 3.4 5G 보안이 전제하는 것

5G 보안 아키텍처의 보호는 몇 가지 전제 위에서 성립한다.

- USIM과 홈망의 가입자 자격 증명이 유출되지 않는다.
- 홈망이 가입자 인증을 최종 판단한다.
- 코어 안과 사업자 사이의 인터페이스 보호가 구성되어 있다.
- 무선 구간은 신뢰할 수 없는 매체다. 접속 직후 보호 컨텍스트(Security Context)가 만들어지기 전의 일부 시그널링은 완전한 보호를 받지 못한다([Subscriber Identity & Privacy](subscriber-identity-privacy.md) 문서에서 다룬다).
- 망 기능이 실행되는 가상화·클라우드 기반의 상세 통제는 ETSI NFV·클라우드 보안 규격과 일반 IT 보안 통제(Security Control)로 지킨다. 3GPP는 gNB 보안 환경 같은 일부만 규정한다.

전제가 하나라도 깨지면 그 위의 보호가 약해진다. 위협 문서는 각 전제가 어떻게 깨지는지를 설명한다.

## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 표준에 있는 보호 기능을 켜지 않거나 약한 선택지를 쓴다(예: SUCI를 은폐하지 않는 방식) | 식별자 노출, 추적 | 가입자 프로파일과 보호 방식 설정 점검 → [01. UE & Privacy](../security-risks/01-ue-privacy/README.md) |
| 기지국–코어 구간을 폐쇄망이라 믿고 보호 수단의 지원 여부와 적용 판단 없이 전송 보호를 두지 않는다 | 구간 내부 침입 시 시그널링·사용자 데이터 노출·변조 | 구간별 IPsec 구현 지원 확인, 실제 보호 적용 판단(물리 보호 환경 포함), 접근 통제(Access Control) → [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md) |
| 코어 망 기능 사이 상호 인증만으로 충분하다고 보고 제공하는 쪽의 서비스 인가 검증을 느슨하게 둔다 | 한 망 기능 침해가 다른 기능 호출로 번진다 | 직접·간접 통신 구조를 구분하고 적용한 토큰 기반 또는 정적 인가에 따라 서비스 접근 권한을 검증 → [06. SBA](../security-risks/06-sba-security/README.md) |
| 로밍 경계의 정책을 설정하지 않는다 | 상대 망에서 온 시그널링 검증 누락 | SEPP 정책, 메시지 검증 → [06. SBA](../security-risks/06-sba-security/README.md) |
| 망 기능을 실행하는 컨테이너·가상 머신(VM:Virtual Machine)의 격리를 과신한다 | 기반 침해의 영향이 공유 기반 위의 여러 망 기능으로 번질 수 있음 | 이미지 무결성, 격리, 오케스트레이션 통제 → [08. NFV & Cloud](../security-risks/08-nfv-cloud/README.md) |
| 슬라이스를 논리 분리만으로 충분하다고 본다 | 슬라이스 사이 영향 | 격리 수준 점검 → [07. Network Slicing](../security-risks/07-network-slicing/README.md) |

5G 구조는 다른 영역과도 만난다. 무선 구간의 일반 위협은 [Wireless & Mobile Network Security](../../security-fundamentals/network-security/wireless-security.md), 서비스 기반 인터페이스의 API 위협은 [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md), 가상화 기반은 [Cloud Security](../../cloud-security/README.md), 통신망 안의 AI·자동화는 [Telecom AI Security](../../ai-security/telecom-ai-security/README.md), 아키텍처 관점의 적용은 [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md)에서 다룬다.

## 5. 심화 (Advanced)

### 5.1 표준의 요구와 실제 적용

표준이 어떤 기능을 정의하는 것과 사업자가 그것을 켜는 것은 다른 문제다. 표의 "표준에서의 위치"는 이 지식베이스의 요약이며, 정확한 요구 수준은 *3GPP TS 33.501 V19.7.0 (Release 19)* 원문에서 확인한다. 표준이 "지원해야 한다"고 규정한 기능과 실제 망에서 그 기능을 켜서 운영하는 것은 다른 문제다.

| 보호 기능 | 표준에서의 위치 | 적용 확인 질문 |
|-----------|----------------|----------------|
| 식별자 은폐(SUCI) | 보호 방식이 여러 개 정의되어 있고 은폐하지 않는 방식도 선택지에 있다(이 방식에서는 SUPI 기밀성이 제공되지 않는다) | 가입자 프로파일의 보호 방식과 홈망 공개키(Home Network Public Key)가 설정되어 있는가 |
| NAS 보호 | 보안 모드 절차로 알고리즘을 협상한다. 무결성 보호와 기밀성 보호의 적용 요구는 서로 다르다 | 허용 알고리즘 범위와 우선순위, 무결성·기밀성 보호별 적용 상태, 보호 없음(NEA0/NIA0:Null Algorithm) 선택의 허용 조건 |
| 접속 계층 보호 | 제어 신호와 사용자 데이터의 암호화·무결성이 정의된다. 사용자 평면 무결성은 SMF가 주는 세션별 정책(필수·선호·불필요)과 단말·기지국의 지원 능력으로 정해지며, 필수인데 기지국이 적용할 수 없으면 해당 세션의 사용자 평면 자원 설정(PDU Session Resource Setup)을 거부한다 | 세션 정책에서 사용자 평면 무결성이 어떻게 설정되어 있는가, 선호로 두어 꺼진 세션은 없는가 |
| 기지국–코어 보호 | 보호 요구와 전송 보호 수단(IPsec 구현·인증서 기반 인증, 인터페이스별 DTLS 지원)의 요구가 정의되고, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책에 따라 정해지며, 다른 보호 수단이 있는 환경도 고려된다 | 인터페이스(N2·N3·Xn·F1·E1)별로 실제 무엇을 쓰는가 |
| SBI 보호 | TLS 지원이 요구되며 다른 수단으로 보안이 제공되지 않으면 사용한다. 간접 통신은 직접 상호 인증과 구분한다. 인가는 OAuth 2.0 접근 토큰 또는 로컬 정책 기반 정적 인가로 이루어진다 | 직접·간접 통신을 구분했을 때 상호 인증과 서비스 인가 검증이 모든 호출에 적용되는가 |
| 로밍 경계 보호 | SEPP를 통한 보호(기본 검증)와 파트너·중개자(IPX:Intermediary)별 수정 정책(Modification Policy)이 정의된다 | 파트너별 정책이 설정되어 있고, 표준의 기본 검증과 사업자 정책에 따른 추가 필터링을 구분해 점검하는가 |

### 5.2 인증 관련 기능의 분담

| 기능 | 위치 | 하는 일 |
|------|------|---------|
| USIM | 단말 | 가입자 자격 증명을 보관하고 인증 계산에 쓴다 |
| ARPF | 홈망(UDM과 연계) | 가입자 인증 자격 증명을 저장하고 인증에 쓰는 값을 만든다 |
| SIDF | 홈망(UDM이 제공하는 서비스) | SUCI에서 영구 식별자(SUPI)를 복원한다 |
| AUSF | 홈망 | 홈망 쪽 인증 요청을 처리하고 결과를 확인해 서빙망에 전달한다(인증 값 생성은 ARPF) |
| SEAF | 서빙망(AMF를 통해 제공) | 서빙망의 보안 앵커로서 AUSF로부터 앵커 키(K_SEAF)를 받아 서빙망 보안 컨텍스트의 출발점으로 쓴다 |
| AMF | 서빙망 | NAS 시그널링의 종단으로서 NAS 보호를 적용한다 |

- SEAF·ARPF·SIDF는 독립된 망 기능이 아니라 AMF·UDM과 연계되어 제공되는 기능이다. 구현 배치는 제품에 따라 다르다.
- 인증 절차는 [5G Authentication](authentication.md), 키 파생(Key Derivation)은 [5G Key Hierarchy](key-hierarchy.md)에서 다룬다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 시스템의 보안 아키텍처와 절차, 보안 도메인 구분 |
| *3GPP TS 23.501* | 5G 시스템 아키텍처(System Architecture for the 5G System), 망 기능의 역할 |
| *3GPP TS 29.500* | 서비스 기반 인터페이스의 일반 사항(Technical Realization of Service Based Architecture) |
| *3GPP TS 38.401* | NG-RAN 아키텍처(NG-RAN; Architecture Description), 기지국의 분리 구조 |
| *3GPP TS 33.117* | 장비 보안 보증(SCAS) 일반 카탈로그(Catalogue of General Security Assurance Requirements) |

- 이 문서는 위 규격의 Release 19 기준으로 쓴다. 다른 Release의 문구나 기능을 가져올 때는 본문에서 따로 표시한다.

## 관련 문서

- [5G Security Fundamentals](README.md) — 문서 목록과 읽는 순서
- [5G Key Hierarchy](key-hierarchy.md)
- [Security Risks](../security-risks/README.md) — 구간별 위협 카탈로그
- [References: 3GPP / O-RAN Standards](../references/3gpp-standards/README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 23.501*, *TS 29.500*, *TS 38.401*, *TS 33.117*.
- 위 규격의 내용을 한국어로 재구성했고, 3.2의 신뢰 표와 3.3의 구간별 보호 지도, 4의 실수·대응 표는 이 지식베이스의 설명 모델이다.
