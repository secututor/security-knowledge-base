# 5G Security (5G 보안)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, ETSI=European Telecommunications Standards Institute, GSMA=GSM Association, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, O-RAN=Open RAN, NESAS=Network Equipment Security Assurance Scheme, SCAS=Security Assurance Specification

5G 이동통신망의 보안을 다루는 **최상위 영역**이다. 5G 보안은 단말(UE:User Equipment)과 기지국(gNB:next generation NodeB) 사이 무선 구간, 기지국과 코어망(5GC:5G Core) 사이 인터페이스, 코어 안의 망 기능(NF:Network Function) 사이 통신, 그 아래의 가상화·클라우드 기반, 사업자 사이 로밍 경계가 서로 다른 방식으로 보호된다는 점이 출발점이다.
이 영역의 중심 질문은 **5G는 무엇을 어떤 메커니즘으로 보호하도록 설계됐고, 그 설계가 어느 지점에서 설정·구현·운영 때문에 약해지는가**다.

> 암호·신원(Identity)·접근 통제(Access Control)·위협 모델링(Threat Modeling) 같은 일반 개념은 [Security Fundamentals](../security-fundamentals/README.md)에 있고, 이 영역은 그 개념이 **5G 망에서 어떻게 구현되고 어디서 깨지는가**를 다룬다.
> 표준이 정의한 보안 기능과 실제 사업자·제조사의 구현·설정은 구분해서 쓴다. 표준이 어떤 기능을 규정한다고 해서 모든 망이 그 기능을 같은 방식으로 켜 둔다는 뜻은 아니다. 문서는 사업자·제품 중립으로 쓴다.
> 5G 망 요소 자체의 위협(O-RAN 인터페이스, RIC, 망 기능 가상화)은 이 영역의 [Security Risks](security-risks/README.md)에, 그 위에서 쓰이는 AI 모델·자동화의 보안은 [Telecom AI Security](../ai-security/telecom-ai-security/README.md)에 있다.

---

## 1. 5G 보안 지도

### 1.1 5G 시스템 구조와 위협이 놓이는 위치

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["단말 UE<br>USIM"] -->|"무선 구간<br>RRC·사용자 평면"| G["기지국 gNB<br>RAN 인터페이스"]
    U -.->|"NAS<br>단말과 AMF"| A["코어 제어 평면<br>AMF·AUSF·UDM 등"]
    G -->|"NG 인터페이스"| A
    G -->|"사용자 데이터"| P["코어 사용자 평면<br>UPF"]
    A <-->|"서비스 기반 인터페이스"| S["SBA<br>NRF·SMF·PCF 등"]
    A --- R["SEPP<br>로밍 사업자 경계"]
    V["가상화·클라우드·관리<br>오케스트레이션"] -.-> A
    V -.-> P
    V -.-> G
```

텍스트 설명: 단말은 무선 구간에서 기지국과 시그널링(RRC)과 사용자 데이터를 주고받고, 단말과 코어의 접속·이동성 관리 기능(AMF:Access and Mobility Management Function) 사이에는 기지국을 거쳐 가는 NAS(Non-Access Stratum) 시그널링이 있다. 기지국은 NG 인터페이스로 코어 제어 평면(Control Plane)과 사용자 평면(UPF:User Plane Function)에 연결된다. 코어 제어 평면의 망 기능은 서비스 기반 인터페이스(SBI:Service-Based Interface)로 서로 호출하고, 사업자 사이 로밍 경계에는 SEPP(Security Edge Protection Proxy)가 놓인다. 이 모든 요소는 가상화·클라우드 기반과 관리·오케스트레이션 위에서 동작할 수 있다. 이 그림은 설명용 모델이며 실제 구성과 배치는 사업자와 제품에 따라 다르다.

### 1.2 하위 영역

| 하위 영역 | 질문 | 다루는 내용 |
|-----------|------|-------------|
| **[Fundamentals](fundamentals/README.md)** | 5G는 어떤 구조이고, 보안은 어떻게 설계됐는가? | 보안 아키텍처와 보안 도메인(Security Domain), 가입자 식별자 보호(SUPI·SUCI), 인증과 키 계층(Key Hierarchy), NAS·접속 계층(Access Stratum) 보호, 서비스 기반 아키텍처(Service-Based Architecture)와 네트워크 도메인 보호(Network Domain Security), 슬라이싱·가상화·O-RAN, 실무 적용 |
| **[Security Risks](security-risks/README.md)** | 어디가 어떻게 공격받는가? | 단말·프라이버시, 인증·NAS, RAN, 기지국 인터페이스, 코어, SBA, 슬라이싱, NFV·클라우드, O-RAN, V2X·공급망(Supply Chain)의 위협 문서 |
| **[References](references/README.md)** | 어떤 기준을 인용하는가? | 3GPP·O-RAN 규격, ENISA 자료, NIST·CISA·NSA 자료, 연구 논문 |

### 1.3 위협 카테고리 지도

| 카테고리 | 구조상 위치 | 중심 질문 |
|----------|------------|-----------|
| [01. UE & Privacy](security-risks/01-ue-privacy/README.md) | 단말·가입자 식별자·무선 구간 | 가입자 영구 식별자(Subscription Permanent Identifier)와 임시 식별자(Temporary Identifier)가 어디서 노출·추적되는가? |
| [02. Authentication & NAS](security-risks/02-auth-nas/README.md) | 단말–코어 인증, NAS 시그널링 | 인증 절차와 NAS 보호가 어떻게 우회·약화되는가? |
| [03. RAN](security-risks/03-ran-security/README.md) | 무선 구간(RRC·MAC·물리 계층) | 무선 자원과 접속 절차가 어떻게 방해·악용되는가? |
| [04. gNB Interfaces](security-risks/04-gnb-interfaces/README.md) | 기지국–코어, 기지국 사이, 기지국 내부 분리 구조 | 기지국 연동 인터페이스가 어떻게 가장·조작·마비되는가? |
| [05. Core](security-risks/05-core-security/README.md) | 코어 망 기능과 사용자 평면 | 코어 기능과 터널·제어 프로토콜이 어떻게 공격받는가? |
| [06. SBA](security-risks/06-sba-security/README.md) | 서비스 기반 인터페이스, NRF, 토큰 | 망 기능 사이 신뢰·인가(Authorization)·API가 어떻게 악용되는가? |
| [07. Network Slicing](security-risks/07-network-slicing/README.md) | 슬라이스 격리와 관리 | 슬라이스 사이 격리와 수명주기가 어떻게 깨지는가? |
| [08. NFV & Cloud](security-risks/08-nfv-cloud/README.md) | 가상화·컨테이너·오케스트레이션 기반 | 망 기능을 실행하는 기반이 어떻게 장악되는가? |
| [09. O-RAN](security-risks/09-oran-security/README.md) | RIC·xApp·E2·A1 | 개방형 RAN(Open RAN)의 새 구성요소가 어떻게 악용되는가? |
| [10. V2X & Supply Chain](security-risks/10-v2x-supply-chain/README.md) | 차량 통신, 장비·소프트웨어 공급 | 응용과 공급 경로의 위험은 무엇인가? |

---

## 2. 기준 자료와 기준판

| 영역 | 자료 | 역할 |
|------|------|------|
| 보안 규격 | *3GPP TS 33.501* — 5G System 보안 아키텍처와 절차(Security Architecture and Procedures for 5G System). 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)* | 보안 기능·절차의 정의 |
| 보안 보증 | *3GPP TS 33.117* — SCAS 일반 카탈로그(Catalogue of General Security Assurance Requirements), GSMA NESAS | 장비 보안 시험의 틀 |
| 위협 연구(Threat Study) | *3GPP TR 33.809* — False Base Station 대응 연구(Study on 5G Security Enhancements against False Base Stations) | 가짜 기지국 위협 분석 |
| 시스템·프로토콜 | *3GPP TS 23.501*, *TS 24.501*, *TS 38.331*, *TS 29.500* 등 | 구조와 절차(System Architecture and Procedures)의 근거 |
| 위협 지형(Threat Landscape) | ENISA의 5G 위협 지형·보안 통제(Security Control) 자료 | 자산·위협·통제의 종합 |
| 실무 지침 | NIST 5G 사이버보안 시리즈(*NIST CSWP 36*), CISA·NSA의 5G 자료 | 구현·운영 관점 |
| 개방형 RAN | O-RAN Alliance 보안 규격 | RIC·E2·A1 등 |

- 자료마다 역할이 다르다. 3GPP 규격은 **무엇이 요구되는가**, ENISA는 **위협과 통제의 종합 지도**, NIST·CISA·NSA는 **구현·운영 지침**, 논문은 **구체 공격의 분석 사례**다. 같은 위협이라도 표준의 정의와 실제 사업자 구현은 따로 확인한다.
- 각 자료의 정의와 접근 경로는 [References](references/README.md)에 있다.

---

## 3. 이 영역을 읽는 방법

1. [Fundamentals](fundamentals/README.md)로 5G 보안 설계의 기준 개념(식별자 보호, 인증, 키, NAS·접속 계층 보호, SBA)을 먼저 잡는다.
2. [Security Risks](security-risks/README.md)에서 관심 구조(무선 구간, 코어, 가상화 기반 등)의 카테고리를 골라 이슈 카탈로그를 훑고, 상세 문서가 있는 대표 이슈부터 읽는다.
3. 위협 문서는 같은 틀로 쓴다: 개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료.

---

## 4. 다른 영역과의 연결

| 영역 | 연결되는 5G 보안 내용 |
|------|----------------------|
| Security Fundamentals | 무선 보안 일반 → [Wireless Security](../security-fundamentals/network-security/wireless-security.md), 위협 모델링 5G 적용 → [Threat Modeling in Practice](../security-fundamentals/threat-modeling/threat-modeling-in-practice.md), 아키텍처 적용 → [Security Architecture in Practice](../security-fundamentals/security-architecture/security-architecture-in-practice.md), 운영 적용 → [Security Operations in Practice](../security-fundamentals/security-operations/security-operations-in-practice.md) |
| Cloud Security | 5G 망 기능을 가상화·컨테이너로 운영할 때의 기반 보안 → [Cloud Security](../cloud-security/README.md) |
| AI Security | 통신망에서 쓰이는 AI 모델·자동화 → [Telecom AI Security](../ai-security/telecom-ai-security/README.md) |
| PQC Security | 5G가 쓰는 공개키 암호(Public-Key Cryptography, 예: SUCI의 ECIES(Elliptic Curve Integrated Encryption Scheme))의 양자 내성 전환 → [PQC Security](../pqc-security/README.md) |
