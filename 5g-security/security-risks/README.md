# 5G Security Risks (5G 위협·취약점)

> 약어: 3GPP=3rd Generation Partnership Project, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, O-RAN=Open RAN

5G 망의 위협과 취약점(Vulnerability) 이슈 100건을 구조 위치별 10개 카테고리로 정리한다. 각 위협 문서는 **무엇을 공격하고(공격 대상), 왜 가능하며(취약점), 어떻게 진행되고(시나리오), 어떤 영향이 있고, 무엇으로 막는가(대응)**를 같은 틀로 설명하고 3GPP·O-RAN 규격, ENISA, NIST·CISA, 연구 논문과 연결한다.
위협 문서는 표준이 정의한 보호 메커니즘이 **설정·구현·운영에서 어떻게 약해지는가**를 다룬다. 보호 메커니즘 자체는 [5G Security Fundamentals](../fundamentals/README.md)에 있다.

> 이 하위 영역은 5G 위협 이슈 100건의 **카탈로그**다. 100건 전체를 카테고리 README의 표로 보여 주고, 상세 문서는 대표 이슈부터 단계적으로 쓴다. 상세 문서에서는 어떤 구현·설정에서 성립하는지, 필요한 공격자 위치와 능력을 함께 적는다. 원인과 대응이 같은 이슈는 한 문서에서 함께 다룰 수 있다.

---

## 1. 위협 지도

### 1.1 카테고리와 구조 위치

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C01["01 단말·프라이버시"] --> C03["03 RAN 무선 구간"]
    C02["02 인증·NAS"] --> C05["05 코어"]
    C03 --> C04["04 기지국 인터페이스"]
    C04 --> C05
    C05 --> C06["06 SBA"]
    C06 --> C07["07 슬라이싱"]
    C08["08 NFV·클라우드 기반"] -.-> C05
    C08 -.-> C06
    C09["09 O-RAN"] -.-> C03
    C10["10 V2X·공급망"] -.-> C08
```

텍스트 설명: 단말 쪽에서 시작하는 위협(01 프라이버시, 02 인증·NAS, 03 무선 구간)이 기지국 인터페이스(04)를 거쳐 코어(05)와 서비스 기반 아키텍처(06), 슬라이싱(07)으로 이어지는 흐름을 실선으로 표시했다. 점선은 한 구조 요소 아래에서 영향을 주는 관계다. 가상화·클라우드 기반(08)은 코어와 SBA의 실행 기반이고, O-RAN(09)은 RAN에 새 구성요소를 더하며, V2X·공급망(Supply Chain, 10)은 응용과 공급 경로에서 기반으로 이어진다. 이 그림은 설명용 모델이며 카테고리 사이의 영향은 구성에 따라 달라진다.

### 1.2 카테고리

| 카테고리 | 구조 위치 | 이슈 수 | 대표 상세 문서 |
|----------|-----------|:---:|-----------|
| [01. UE & Privacy](01-ue-privacy/README.md) | 가입자 식별자, 초기 접속 | 15 | [SUPI Exposure](01-ue-privacy/01-01-SUPI_Exposure.md) |
| [02. Authentication & NAS](02-auth-nas/README.md) | 인증 절차, NAS 시그널링 | 10 | [5G-AKA Attack Surface](02-auth-nas/02-01-5G-AKA_Attack_Surface.md) |
| [03. RAN](03-ran-security/README.md) | 무선 구간 | 15 | [RF Jamming](03-ran-security/03-01-RF_Jamming.md) |
| [04. gNB Interfaces](04-gnb-interfaces/README.md) | NG·Xn·F1·E1 | 10 | [gNB Impersonation](04-gnb-interfaces/04-01-gNB_Impersonation.md) |
| [05. Core](05-core-security/README.md) | 코어 망 기능(Core Network Function), 사용자 평면(User Plane) | 10 | [GTP-U & PFCP Abuse](05-core-security/05-09-GTP-U_Spoofing.md) |
| [06. SBA](06-sba-security/README.md) | 서비스 기반 인터페이스(SBI:Service-Based Interface) | 10 | [OAuth Token Abuse](06-sba-security/06-06-OAuth_Token_Abuse.md) |
| [07. Network Slicing](07-network-slicing/README.md) | 슬라이스 격리·관리 | 10 | [Slice Isolation Failure](07-network-slicing/07-03-Slice_Isolation_Failure.md) |
| [08. NFV & Cloud](08-nfv-cloud/README.md) | 가상화·컨테이너·오케스트레이션 | 10 | [VM & Container Escape](08-nfv-cloud/08-01-VM_Escape.md) |
| [09. O-RAN](09-oran-security/README.md) | RIC·xApp·E2·A1 | 5 | [Near-RT RIC & xApp Compromise](09-oran-security/09-01-Near-RT_RIC_Compromise.md) |
| [10. V2X & Supply Chain](10-v2x-supply-chain/README.md) | 차량 응용, 공급 경로 | 5 | [Supply Chain Compromise](10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

- 이슈 수의 합계는 100건이다. 모든 이슈가 상세 문서와 연결되어 있으며, 원인·대응이 같은 이슈는 한 문서에서 함께 다룬다.
- 카테고리마다 먼저 읽을 **대표 문서**가 있다. 카테고리의 공격 모델과 대응의 틀이 거기에 있다.

### 1.3 위협 분류의 관점

| 질문 | 위협의 성격 | 주로 해당하는 카테고리 |
|------|------------|-----------------------|
| 무엇이 새어 나가는가? | 식별자·가입 데이터(Subscription Data)·위치 노출 | 01, 05 |
| 무엇이 우회되는가? | 인증·무결성(Integrity) 보호·접근 인가(Authorization)의 우회 | 02, 04, 06 |
| 무엇이 마비되는가? | 무선·시그널링·코어·서비스 호출의 서비스 거부(DoS:Denial of Service) | 03, 04, 05, 06, 07 |
| 무엇이 장악되는가? | 망 기능·실행 기반·제어기의 장악 | 06, 08, 09 |
| 무엇이 들어오는가? | 변조된 이미지·장비·모델·메시지 | 08, 09, 10 |

이 표는 문서를 찾기 위한 설명 틀이며 3GPP·ENISA의 공식 분류가 아니다. 한 위협이 여러 성격에 걸칠 수 있다.

---

## 2. 위협 문서의 구성

각 위협 문서는 다음 틀을 따른다.

| 절 | 내용 |
|----|------|
| 개요 | 위협 한 줄 정의, 5G 구조에서의 위치, 왜 문제인가 |
| 공격 대상 | 공격받는 자산·기능·인터페이스 |
| 취약점 | 공격이 성립하는 원인(표준의 선택 사항, 설정·구현·운영의 약점). 표준 요구와 구현 차이를 구분 |
| 공격 시나리오(Attack Scenario) | 공격자 위치·능력·전제 조건과 진행 단계 |
| 영향 | 기밀성(Confidentiality)·무결성·가용성(Availability)과 서비스 영향 |
| 대응 방안(Countermeasure) | 예방·탐지·완화, 표준 기능과 운영 통제 |
| 관련 표준·자료 | 3GPP·O-RAN 규격, ENISA, NIST·CISA, 연구 논문 |

---

## 3. 기준 자료

| 자료 | 역할 |
|------|------|
| *3GPP TS 33.501* (기준판 *V19.7.0 (Release 19)*) | 보호 메커니즘의 정의 |
| *3GPP TR 33.809* | False Base Station 위협 연구(Study on 5G Security Enhancement against False Base Stations) |
| ENISA의 5G 위협 지형(Threat Landscape)·보안 통제(Security Control) 자료 | 자산·위협·통제의 종합 |
| NIST 5G 사이버보안 시리즈(5G Cybersecurity Series), CISA·NSA 5G 자료 | 구현·운영 지침 |
| O-RAN Alliance 보안 규격 | O-RAN 인터페이스·구성요소 |

자료의 정의와 접근 경로는 [References](../references/README.md)에 있다.

### 자료 약칭

카탈로그 표의 "주요 자료" 열은 아래 약칭을 쓴다. 자료의 정의와 접근 경로는 [References](../references/README.md)에 있다.

| 약칭 | 자료 |
|------|------|
| NIST CSWP 36 | NIST의 5G 사이버보안·프라이버시 백서 시리즈(5G Cybersecurity and Privacy White Paper Series) 전체 개요 |
| NIST CSWP 36A | 가입자 식별자 보호(SUCI) |
| NIST CSWP 36B | 하드웨어 기반 신뢰 루트·플랫폼 무결성 |
| NIST CSWP 36C | 임시 식별자 재할당(Reallocation of Temporary Identities) |
| NIST CSWP 36D | SUPI 기반 페이징 방지 |
| NIST CSWP 36E | 5G 네트워크 보안 설계 원칙 |
| NIST CSWP 36F | 초기 NAS 메시지 보안(Initial NAS Message Security) |
| CISA·NSA 5G 자료 | CISA·NSA의 5G 인프라 위협 벡터(Potential Threat Vectors to 5G Infrastructure), 슬라이싱, 클라우드 보안 자료 |
| ENISA 위협 지형 | ENISA의 5G 위협 지형 자료 |
| ENISA 통제 매트릭스(5G Security Controls Matrix) | ENISA의 5G 보안 통제 매트릭스 |
| ENISA 5G 규격 보안 | ENISA의 5G 규격 보안 해설(Security in 5G Specifications) 자료 |
| ENISA NFV 보안 | ENISA의 5G NFV 보안 과제·모범 사례 보고서(NFV Security in 5G - Challenges and Best Practices) |
| 논문 P1~P6, P8, P9 | [Research Papers](../references/research-papers/README.md)의 논문 코드(P7은 ENISA NFV 보안으로 이동) |

## 4. 범위 경계

- **보호 메커니즘의 원리** → [5G Security Fundamentals](../fundamentals/README.md)
- **통신망 AI·ML 모델의 보안** → [Telecom AI Security](../../ai-security/telecom-ai-security/README.md)
- **가상화·컨테이너의 일반 보안** → [Cloud Security](../../cloud-security/README.md)
- **무선 보안 일반, 위협 모델링 방법** → [Wireless Security](../../security-fundamentals/network-security/wireless-security.md), [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)
