# 07-03. Slice Isolation Failure (슬라이스 격리 실패)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

Slice Isolation Failure(슬라이스 격리 실패)는 하나의 물리망 위에 나뉜 슬라이스 사이의 **분리가 기대만큼 작동하지 않아, 한 슬라이스의 침해·장애·오용이 다른 슬라이스나 다른 임차인(Tenant)에게 영향을 주는 위협**이다. "슬라이스는 격리되어 있다"는 말은 접근, 시그널링·데이터, 망 기능(NF:Network Function) 인스턴스, 컴퓨팅·네트워크 자원, 관리처럼 서로 다른 층의 격리를 한 단어로 묶은 것이다. 한 층의 격리가 잘 되어도 다른 층이 공유되어 있으면 영향은 넘어갈 수 있다.

- 이 문서는 07-03 Slice Isolation Failure를 중심으로, 원인이 같은 07-01 Inter-Slice Attack(슬라이스에서 슬라이스로의 확산)과 07-08 Slice Tenant Isolation Failure(임차인 사이 격리 실패)를 함께 다룬다. 같은 슬라이스 안의 공격인 07-02 Intra-Slice Attack은 **격리가 막으려는 범위의 바깥**이므로, 이 문서에서는 격리의 경계를 설명하는 데에만 쓴다.
- 슬라이스 자원 고갈([07-04 Cross-Slice DoS](07-04-Cross-Slice_DoS.md), [07-09 Slice Resource Starvation](07-04-Cross-Slice_DoS.md))과 슬라이스 관리 기능(MnF:Management Function)의 공격([07-05 Slice Configuration Tampering](07-05-Slice_Configuration_Tampering.md), [07-10 Slice Management API Attack](07-05-Slice_Configuration_Tampering.md))은 각 이슈로 다루고, 이 문서는 이들이 **격리를 깨는 경로가 되는 지점**만 짚는다.
- 슬라이스의 격리 층과 접근 통제(Access Control) 구조는 [Slicing, Virtualization & O-RAN Security 3.3 슬라이스 격리의 층](../../fundamentals/slicing-virtualization-oran-security.md#33-슬라이스-격리의-층)에 있다. 이 문서는 그 격리가 **어디서 약해지는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 격리가 깨지는가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 슬라이스 접근 판단 | 누가 어떤 슬라이스를 쓰는가 | 가입 정보, 허용 슬라이스 정보(Allowed NSSAI:Network Slice Selection Assistance Information), 슬라이스별 추가 인증(NSSAA:Network Slice-Specific Authentication and Authorization) |
| 슬라이스별 세션·사용자 데이터 | PDU(Protocol Data Unit) 세션과 데이터 경로 | 세션이 슬라이스 식별 정보(S-NSSAI:Single Network Slice Selection Assistance Information)에 묶여 처리된다 |
| 슬라이스가 공유하는 망 기능 | 공통 AMF(Access and Mobility Management Function)·NRF(Network Repository Function)·UDM(Unified Data Management) 같은 기능 | 슬라이스마다 전용 인스턴스를 둘 수도, 공유할 수도 있다 |
| 공유 컴퓨팅·네트워크 자원 | 같은 서버·가상화 기반(NFVI:NFV Infrastructure)·망 | 자원 예약(Resource reservation)·격리 기술은 구현과 구성에 따른다 |
| 슬라이스 관리 기능 | 오케스트레이션, 슬라이스 관리 API | 여러 슬라이스를 한 번에 바꿀 수 있는 권한이 모인다 |
| 임차인 경계 | 임차인별 데이터·설정·관리 범위 | 슬라이스를 여러 고객이 쓰는 구성에서의 분리 |

- 핵심 표면은 **슬라이스가 공유하는 것**이다. 슬라이스가 논리적 구분이라는 점에서, 무엇을 공유하는지가 곧 격리가 깨질 수 있는 경로의 목록이다.
- 표준이 정하는 것은 슬라이스 선택(Network Slice Selection)·접근 통제·추가 인증·슬라이스 관리 상호작용의 보안이다. 관리 상호작용은 관리 서비스 소비자(Management Service (MnS) consumer)가 사업자 신뢰 도메인(operator's trust domain) 밖에 있을 때 TLS 기반 상호 인증(Mutual Authentication)과 메시지 보호를 요구하고, 요청 인가는 OAuth 기반 또는 제공자의 로컬 정책(Local policy) 기반으로 구성할 수 있다. 반면 모든 배포에 동일한 격리 수준이나 단일 구현 방식을 강제하지는 않는다. 격리의 강도는 사업자 구성과 구현에 따른다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 접근 허용의 과대 해석 | 허용 슬라이스 정보에 들어 있다는 사실을 슬라이스 안 모든 자원에 접근할 수 있다는 뜻으로 운영한다. 실제로는 PDU 세션 설정, 가입된 데이터 네트워크 이름(DNN:Data Network Name) 허용, 품질·자원 정책, 망 기능 서비스 인가(Authorization), 응용별 인가가 별도로 적용된다 | 운영 | 슬라이스 접근 이후 단계의 인가가 느슨함 |
| 가입·정책의 오설정 | 가입 정보나 AMF·NSSF(Network Slice Selection Function)의 로컬 정책이 의도하지 않은 슬라이스를 허용 목록(Allowlist)에 넣는다. 로컬 정책에 따라 요청하지 않은 슬라이스를 추가하는 것은 표준이 허용한 선택이나 가입된 S-NSSAI에 한하며, 서비스 가능 여부·위치별 가용성(Availability) 같은 조건을 함께 고려한다. 가입되지 않은 임의의 슬라이스를 추가하는 것이 아니다 | 사업자 설정 | 해당 단말이 해당 슬라이스 등록·세션 설정 절차를 수행할 수 있음 |
| 추가 인증 미적용 | 슬라이스별 추가 인증(NSSAA)은 모든 슬라이스에 일괄 적용되는 절차가 아니라 가입 정보·정책상 특정 S-NSSAI에 요구되는 경우에 수행한다. 민감한 슬라이스라는 분류만으로 자동 적용되지 않으며, 요구되지 않도록 설정되면 적용되지 않는다. 요구된 경우에는 규격 절차에 따라 수행해야 한다 | 표준이 허용한 구조, 사업자·서비스 정책 | 슬라이스가 가입 정보 외의 별도 검증을 요구하지 않음 |
| 공유 망 기능 인스턴스 | 여러 슬라이스가 같은 망 기능 인스턴스를 쓰면 그 인스턴스의 침해·오설정이 모든 슬라이스에 영향을 준다 | 사업자 구성 | 공유 인스턴스에 대한 접근 또는 결함 |
| 공유 자원의 논리 격리(Logical isolation) | 같은 서버·가상화 기반·망을 공유하면서 논리 분리에만 의존한다. 논리적으로 분리되어 있다는 것과 한쪽의 침해·장애가 다른 쪽에 영향을 주지 않는다는 것은 다르다 | 구현·구성 | 공유 호스트나 관리 시스템의 취약점(Vulnerability) 또는 설정 오류 |
| 슬라이스 사이 망 경로 | 슬라이스별 데이터 경로와 관리 경로를 분리하지 않아 한 슬라이스의 장비가 다른 슬라이스의 장비에 도달한다 | 사업자 구성 | 분리되지 않은 전송망(Transport Network)·관리망(Management Network)에 도달 |
| 관리·오케스트레이션 권한의 집중 | 여러 슬라이스를 한 번에 바꿀 수 있는 관리 기능이 침해되면 슬라이스 사이 경계는 의미가 줄어든다 | 구현·운영 | 관리 기능 또는 그 자격 증명(Credential) 침해 |
| 임차인 범위 설정 | 임차인별 관리 접근의 범위가 슬라이스·자원 단위와 맞지 않거나 공유 설정 객체가 있다 | 구현·운영 | 임차인의 관리 접근 또는 공유 설정에 도달 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 슬라이스 사이 자원·데이터 격리를 모든 배포에 같은 수준으로 강제하지 않으므로 공유 구성 자체는 위반이 아니다.
- 격리 층 구분은 표준의 공식 분류가 아니라 이 지식베이스의 설명 모델이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 허용되지 않은 슬라이스 이용 | 정상 가입자 단말 또는 자격 증명을 가진 단말 | 가입·정책 오설정으로 대상 슬라이스가 허용되고, 추가 인증이 요구되지 않거나 통과됨 | 해당 슬라이스에 등록·세션 설정 시도. 세션 이후 접근은 데이터 네트워크와 서비스 인가에 따로 달려 있다 |
| B. 공유 망 기능을 통한 확산 | 한 슬라이스의 망 기능 또는 단말 | 대상 슬라이스와 공유하는 망 기능 인스턴스에 도달하고, 그 인스턴스의 결함·오설정이 있음 | 공유 인스턴스가 처리하는 다른 슬라이스의 정보나 동작에 영향 |
| C. 공유 인프라를 통한 확산 | 한 슬라이스의 망 기능 실행 환경을 침해한 공격자 | 같은 호스트·가상화 기반·관리 영역을 다른 슬라이스가 공유하고, 인프라 쪽 격리가 약함 | 다른 슬라이스의 실행 환경이나 데이터에 접근 시도([08. NFV & Cloud](../08-nfv-cloud/README.md)) |
| D. 임차인 사이 이동 | 한 임차인의 관리 접근 | 임차인별 범위가 슬라이스·자원 단위와 맞지 않거나 공유 설정·API가 존재 | 다른 임차인의 슬라이스 설정·데이터에 접근 시도 |
| E. 관리 기능 경유 | 오케스트레이션·슬라이스 관리 기능의 침해 | 관리 기능이 여러 슬라이스에 걸친 권한을 가짐 | 여러 슬라이스의 설정 변경·생성·삭제([07-10 Slice Management API Attack](07-05-Slice_Configuration_Tampering.md)) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    X["침해된 슬라이스 A의 구성요소"]
    subgraph L["공유할 수 있는 층"]
        N["공유 망 기능 인스턴스"]
        I["공유 서버·가상화 기반"]
        M["관리·오케스트레이션"]
    end
    Y["슬라이스 B"]
    X -->|"공유 NF 경유"| N
    X -->|"인프라 격리 약함"| I
    X -->|"관리 권한 침해"| M
    N --> Y
    I --> Y
    M --> Y
```

텍스트 설명: 침해된 슬라이스 A의 구성요소가 슬라이스 B에 영향을 주려면 두 슬라이스가 공유하는 층을 거쳐야 한다. 공유 망 기능 인스턴스, 공유 서버·가상화 기반, 관리·오케스트레이션이 대표적인 경로이며, 각 경로는 해당 층의 격리가 약하거나 권한이 집중된 경우에만 성립한다. 슬라이스마다 전용 인스턴스와 분리된 인프라·관리 영역을 쓰는 구성에서는 경로가 줄어든다. 이 그림은 설명용 모델이며 실제 공유 구조는 사업자 구성에 따라 다르다.

- 모든 시나리오는 공격자가 **한 슬라이스 안의 위치나 권한**을 이미 가진 것을 전제로 한다. 슬라이스 사이 경계는 이 출발점이 다른 슬라이스로 번지는지를 가른다.
- 같은 슬라이스 안에서 일어나는 공격은 격리로 막을 수 있는 범위가 아니다. 슬라이스 안의 접근 통제와 일반 보안 통제(Security Control)가 맡는다.
- 이 문서는 공격 수행 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 다른 슬라이스·임차인의 데이터나 설정이 노출될 수 있다 | 공유된 층(망 기능·인프라·관리 기능)에 접근한 경우에 한한다 |
| 무결성(Integrity) | 다른 슬라이스의 설정이나 동작이 바뀔 수 있다 | 관리 권한을 얻었거나 공유 구성요소의 결함을 이용한 경우 |
| 가용성(Availability) | 한 슬라이스의 장애·과부하가 다른 슬라이스에 파급될 수 있다 → [07-04 Cross-Slice DoS](07-04-Cross-Slice_DoS.md) | 자원 예약·한도가 없고 자원을 공유하는 경우 |
| 서비스 분리 | 서로 다른 보안 요구의 서비스(예: 일반 대중 서비스와 산업용 서비스)가 같은 위험에 묶인다 | 슬라이스별 요구 수준이 다른데 격리가 그 수준에 못 미치는 경우 |
| 임차인 신뢰 | 임차인 사이 신뢰가 깨지고 계약상 분리 약속과 실제 구성이 어긋난다 | 임차인 경계가 실제로 약한 경우 |

- 영향은 **어떤 층을 공유하는지, 그 층의 격리가 어떻게 구현되어 있는지**에 달려 있다. 슬라이스 하나의 침해가 곧 다른 슬라이스의 침해는 아니다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 슬라이스별 격리 요구 수준의 정의와 층별 구현 확인 | 사업자 운영 | 요구 수준이 구체적이어야 점검할 수 있다. 공유할 층과 전용으로 둘 층을 명시한다 |
| 슬라이스 접근 통제(가입·정책 점검)와 민감한 슬라이스에 NSSAA를 요구하도록 정책 설정 | 표준이 정의한 수단(NSSAA 요구 여부는 가입 정보·정책), 사업자 운영 | 시나리오 A를 줄인다. 허용 이후의 세션·서비스 인가는 별도다 → [Slicing, Virtualization & O-RAN Security 3.2 슬라이스 접근 통제](../../fundamentals/slicing-virtualization-oran-security.md#32-슬라이스-접근-통제) |
| 민감한 슬라이스의 전용 망 기능 인스턴스·전용 자원 | 사업자 구성 | 공유 경로를 줄인다. 비용과 자원 효율의 균형이 따른다 |
| 슬라이스별 데이터·관리 경로의 망 분리 | 사업자 운영 | 시나리오 B·C의 도달 경로를 줄인다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |
| 공유 가상화 기반의 격리·강화 | 사업자 운영 | 시나리오 C를 줄인다. 구체적인 통제는 [08. NFV & Cloud](../08-nfv-cloud/README.md)와 [Cloud Security](../../../cloud-security/README.md)에 있다 |
| 자원 예약·한도(슬라이스별 할당) | 사업자 운영 | 한 슬라이스의 과부하 파급을 줄인다. 한도가 실제 구현에서 강제되어야 한다 |
| 관리·오케스트레이션의 최소 권한(Least Privilege)과 임차인 범위 설정 | 사업자 운영 | 시나리오 D·E를 줄인다. 슬라이스 관리 상호작용의 인증·인가는 표준이 정한 부분과 사업자 운영 부분을 나눠 확인한다 |

### 6.2 탐지

- 슬라이스 식별 정보(S-NSSAI)별 세션·트래픽의 비정상(허용되지 않은 슬라이스로의 등록 시도, 슬라이스 사이에 보이지 않아야 할 흐름)을 본다.
- 슬라이스 관리 기능의 설정 변경·생성·삭제 이력과 임차인별 관리 접근을 감사한다.
- 슬라이스별 자원 사용량이 한도에 가까워지는지, 한 슬라이스의 증가가 다른 슬라이스의 지연·손실과 같이 움직이는지 본다.

### 6.3 점검

- 슬라이스마다 어떤 층(접근·세션·망 기능·인프라·관리)을 공유하는지 표로 만들고, 공유한다면 그 층의 격리 수단이 무엇인지, 슬라이스 사이 경로가 실제로 차단되는지를 확인한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 정하는 부분**(접근 선택, 추가 인증, 슬라이스 관리 보안)과 **사업자가 정하는 부분**(자원·데이터 격리 수준, 구현 방식)을 나눠 적는다. 슬라이스가 자원을 공유하는 것 자체를 표준 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 23.501* | 슬라이스 선택·세션·아키텍처 |
| 3GPP | *3GPP TS 33.501* | 슬라이스 접근 통제, 추가 인증, 관리 상호작용 보안 |
| 3GPP | *3GPP TS 28.530*, *3GPP TS 28.531* | 슬라이스 관리 개념과 절차 |
| 미국 | CISA·NSA 5G 자료 | 슬라이싱 위협 벡터 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks), ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) | 슬라이스 격리 위협과 통제 정리 |
| 논문 | P5, P6 | 슬라이싱 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 슬라이스 접근 통제와 격리의 층
- [5G Authentication](../../fundamentals/authentication.md) — 슬라이스별 추가 인증
- [08. NFV & Cloud](../08-nfv-cloud/README.md) — 공유 가상화 기반의 위협
- [07-04 Cross-Slice DoS](07-04-Cross-Slice_DoS.md) — 슬라이스 사이 자원 고갈
- [07-05 Slice Configuration Tampering](07-05-Slice_Configuration_Tampering.md) — 슬라이스 관리·설정 변조
- 07-01 Inter-Slice Attack, 07-02 Intra-Slice Attack, 07-08 Slice Tenant Isolation Failure — 이 문서에서 함께 다룬다([이슈 카탈로그](README.md))
- [Security Risks 07. Network Slicing](README.md)

## 출처

- 3GPP, *TS 23.501*, *TS 33.501*, *TS 28.530*, *TS 28.531*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
