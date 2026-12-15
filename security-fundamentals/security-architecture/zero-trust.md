# Zero Trust

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청, NCCoE=NIST 국가 사이버보안 우수센터, 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

Zero Trust는 **네트워크 위치만으로 신뢰를 주지 않고, 자원에 접근할 때마다 요청한 주체·기기·맥락을 정책으로 평가해 허용 여부를 정하는 보안 설계 원칙의 묶음**이다.
"사내망에 있으니 믿는다", "VPN(Virtual Private Network)에 접속했으니 믿는다" 같은 **위치 기반의 암묵적 신뢰(Implicit Trust)**를 없애는 것이 핵심이다.

건물로 비유하면, 정문 출입증 하나로 모든 방에 들어가는 대신 **방마다 출입을 다시 확인하는** 방식이다.
확인할 때는 출입증만 보지 않고, 누가 들어오는지, 지금 시각과 장소가 평소와 맞는지, 들고 있는 물건이 안전한지도 함께 본다. 방에 들어간 뒤에도 그 방에 필요한 범위만 쓸 수 있다.

Zero Trust를 적용한 아키텍처를 ZTA(Zero Trust Architecture)라고 부른다. ZTA는 제품 하나가 아니라 **원칙에 맞게 신원(Identity)·기기·네트워크·애플리케이션·데이터 통제를 다시 배치한 구조**이며, 한 번에 전환하지 않고 단계적으로 성숙도를 올린다.

이 문서는 *NIST SP 800-207*의 원칙과 논리 구성요소(Logical Components), 배치 모델(Deployment Models), CISA의 성숙도 모델(Maturity Model), 단계적 전환 방법을 다룬다.
경계 중심 설계(Perimeter-based Design)와의 경향 비교는 [Security Architecture 1.2 경계 중심에서 신원·요청 중심으로](README.md#12-경계-중심에서-신원요청-중심으로)에, 신원을 중심에 둔 접근 판단은 [Identity-Centric Architecture](identity-centric-architecture.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 위치 기반 신뢰가 깨졌는가

경계 중심 설계는 "안쪽은 비교적 안전하다"는 가정에 기대었다. 이 가정이 맞지 않는 상황이 일상이 되었다.

| 변화 | 위치 기반 신뢰의 문제 |
|------|----------------------|
| 클라우드·SaaS(Software as a Service) 사용 | 보호할 자원이 사내망 밖에 있다 |
| 원격 근무·개인 기기(Bring Your Own Device) | 사용자가 사내망 밖에서, 회사가 관리하지 않는 기기로 접속한다 |
| 협력사·외부 연동 | 외부 주체가 내부 자원에 정상적으로 접근해야 한다 |
| 침해 후 내부 이동(Lateral Movement) | 피싱으로 들어온 단말 하나가 "내부" 신뢰를 그대로 얻는다 |
| 서비스 간 호출 증가 | 사람보다 워크로드·API(Application Programming Interface) 호출이 더 많다 |

이 상황에서 "어디에 있는가"는 신뢰의 근거로 부족하다. 그래서 **누가, 어떤 기기로, 어떤 맥락에서, 어떤 자원에** 접근하는지를 요청마다 판단한다.

### 2.2 기본 생각: 침해를 전제로 한다

Zero Trust는 공격자가 이미 네트워크 안에 있을 수 있다고 본다. 그래서 다음을 목표로 한다.
- **접근 단위를 작게**: 네트워크 전체가 아니라 개별 자원 단위로 허용한다.
- **판단을 자주**: 한 번 로그인한 것으로 끝내지 않고, 세션 단위(Per-session)로 판단하고 상태가 바뀌면 다시 평가한다.
- **근거를 풍부하게**: 신원만이 아니라 기기 상태(Device Posture), 위치·시각, 행위, 위협 정보(Threat Intelligence)를 함께 본다.
- **관찰을 계속**: 모든 접근을 기록하고, 그 결과로 정책을 고친다.

### 2.3 NIST SP 800-207의 원칙

*NIST SP 800-207*은 Zero Trust의 기본 원칙(tenets)을 일곱 가지로 정리한다. 요지를 정리하면 다음과 같다.

| # | 원칙 | 의미 |
|:-:|------|------|
| 1 | 모든 데이터 원천(Data Sources)과 컴퓨팅 서비스는 자원이다 | 서버뿐 아니라 SaaS, 개인 기기가 보내는 데이터, 작은 장치도 보호 대상 자원으로 본다 |
| 2 | 네트워크 위치와 관계없이 모든 통신을 보호한다 | 사내망 안의 통신도 외부와 같은 수준으로 보호하고 인증한다 |
| 3 | 개별 자원에 대한 접근은 세션 단위로 허용한다 | 한 자원에 대한 허용이 다른 자원의 허용으로 이어지지 않는다 |
| 4 | 접근은 동적 정책(Dynamic Policy)으로 결정한다 | 주체 신원, 요청한 애플리케이션·서비스, 요청 기기의 상태, 그 밖의 행위·환경 속성으로 판단한다 |
| 5 | 소유하거나 연관된 모든 자산의 무결성(Integrity)과 보안 상태를 감시·측정한다 | 어떤 자산도 원래부터 신뢰하지 않으며, 상태에 따라 접근이 달라진다 |
| 6 | 모든 자원의 인증과 인가(Authorization)는 접근 전에 동적으로, 엄격하게 집행한다 | 접근 허용 이후에도 재인증(Reauthentication)·재인가(Reauthorization)를 계속하는 순환이다 |
| 7 | 자산·네트워크·통신의 현재 상태를 최대한 수집해 보안 상태 개선에 쓴다 | 수집한 정보가 정책을 고치는 근거가 된다 |

- 6번의 재인증·재인가 순환은 정해진 주기로 무조건 다시 묻는다는 뜻이 아니다. 위험 상태, 시간, 정책 변경 같은 조건에 따라 세션 중 다시 평가하는 구조다.
- 이 원칙은 "모든 내부 트래픽을 막는다"거나 "요청마다 사용자에게 다시 로그인을 요구한다"는 뜻이 아니다. 판단의 근거에서 **위치를 빼고**, 판단의 단위를 **자원과 세션**으로 좁히는 것이다.

## 3. 상세 (Details)

### 3.1 논리 구성요소

*NIST SP 800-207*은 ZTA를 판단하는 쪽과 집행하는 쪽으로 나눠 설명한다.

| 구성요소 | 역할 |
|----------|------|
| 정책 엔진(PE:Policy Engine) | 정책과 입력 정보를 바탕으로 접근 허용·거부·회수를 **결정**한다 |
| 정책 관리자(PA:Policy Administrator) | PE의 결정을 실행해 주체와 자원 사이의 통신 경로를 열거나 닫도록 PEP에 **지시**한다. 세션별 인증 정보나 토큰·자격 증명(Credential)을 만들 수 있다(구현에 따라 다른 구성요소가 발급하기도 한다) |
| 정책 집행 지점(PEP:Policy Enforcement Point) | 주체와 자원 사이에서 연결을 **허용·감시·종료**한다 |

- PE·PA·PEP는 **논리** 구성요소다. 반드시 별도 서버로 나눌 필요는 없고, PE와 PA가 하나의 서비스로 결합될 수도 있다.
- PE와 PA를 합쳐 PDP(Policy Decision Point)라고 부른다. 판단과 집행을 나누는 일반 구조는 [Access Control Fundamentals 2.2 판단과 집행의 분리](../access-control/access-control-fundamentals.md#22-판단과-집행의-분리)에 있다.
- PE의 판단에는 여러 정보 원천(Data Sources)이 입력으로 쓰인다. *NIST SP 800-207*이 예로 드는 것은 기기 상태를 진단·완화하는 CDM(Continuous Diagnostics and Mitigation) 시스템, 위협 정보, 네트워크·시스템 활동 로그(Network and System Activity Logs), 데이터 접근 정책(Data Access Policies), 기업 신원 관리 인프라(ID Management System), 주체·자산 데이터베이스와 관찰된 상태, 자원별 접근 요구사항이다.
  PKI(Public Key Infrastructure)와 SIEM(Security Information and Event Management)은 신원 검증과 보안 이벤트 분석을 지원하는 연계 시스템으로 함께 쓰인다.
- PE·PA·PEP 사이의 정책 결정과 제어 통신은 **제어 평면**(Control Plane), 주체와 자원 사이의 실제 애플리케이션 데이터 통신은 **데이터 평면**(Data Plane)으로 나눈다. 제어 평면은 별도로 보호한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["주체<br>사용자·기기"] -->|요청| PEP["PEP<br>집행"]
    PEP -->|허용 시| R["자원"]
    PEP <-->|제어 평면| PA["PA<br>지시"]
    PA <--> PE["PE<br>결정"]
    D["정보 원천<br>신원·기기·위협·로그"] --> PE
```

텍스트 설명: 주체의 요청은 PEP에 먼저 도착한다. PEP는 제어 평면으로 PA에 묻고, PA는 PE의 결정을 받아 PEP에 연결을 열거나 닫도록 지시한다.
PE는 신원 관리, 기기 상태, 위협 정보, 활동 로그 같은 정보 원천을 입력으로 판단한다. 허용되면 PEP를 거쳐 자원과 통신하고, 세션 중 상태가 바뀌면 PE가 접근을 회수할 수 있다.

### 3.2 구현 접근 방식

*NIST SP 800-207*은 ZTA를 구현하는 주된 접근을 세 가지로 소개한다. 실제 구현은 대개 이들을 섞는다.

| 접근 | 판단의 중심 | 예 |
|------|-------------|----|
| 강화된 신원 거버넌스(Enhanced Identity Governance) | 주체의 신원과 속성 | 신원과 역할·속성, 기기 상태를 근거로 자원별 접근 정책 |
| 마이크로 세그멘테이션 | 자원을 둘러싼 작은 영역 | 자원 또는 자원 묶음마다 게이트웨이·호스트 방화벽(Host-based Firewall)을 PEP로 두기 |
| 네트워크 인프라·SDP(Software Defined Perimeter) | 오버레이 네트워크 | 허용이 결정되기 전에는 자원이 보이지 않게 하고, 결정 후에만 연결을 구성 |

- 마이크로 세그멘테이션의 세부 방법은 [Network Segmentation](network-segmentation.md)에서 다룬다.

### 3.3 배치 모델

PEP를 어디에 두느냐에 따라 배치 모델이 나뉜다.

| 모델 | PEP 위치 | 잘 맞는 경우 | 설계상 주의점 |
|------|----------|--------------|--------|
| 기기 에이전트·게이트웨이(Device Agent/Gateway-Based Deployment) | 주체 기기의 에이전트 + 자원 앞 게이트웨이 | 회사가 관리하는 기기, 자원 앞에 게이트웨이를 둘 수 있을 때 | 에이전트를 설치할 수 없는 기기 |
| 엔클레이브 게이트웨이(Enclave-Based Deployment) | 자원 묶음(엔클레이브) 경계의 게이트웨이 | 개별 게이트웨이를 둘 수 없는 기존 시스템 묶음 | 게이트웨이 뒤쪽 자원 간 통신을 별도 PEP로 통제하지 않으면 엔클레이브 내부가 덜 통제될 수 있음 |
| 자원 포털(Resource Portal-Based Deployment) | 주체가 접속하는 포털이 접근을 중개 | 관리하지 않는 기기, 협력사 접속 | 관리하지 않는 기기의 상세 상태를 파악하기 어려울 수 있고, 포털을 거치지 않는 직접 접근을 막아야 하며, 포털 자체가 공격 표면(Attack Surface) |
| 기기 애플리케이션 샌드박스(Device Application Sandboxing) | 기기 안의 격리된 실행 환경 | 기기 전체를 믿기 어렵지만 앱만 통제할 때 | 샌드박스 밖의 앱과 자원의 통신은 별도로 통제해야 하고, 기기 자체의 침해에는 한계 |

- 위 주의점은 설계에서 확인할 항목이며, 모든 구현에서 반드시 생기는 문제는 아니다.
- 하나의 조직이 여러 모델을 함께 쓰는 것이 일반적이다. 예: 직원 관리 기기는 에이전트 모델, 협력사는 포털 모델, 레거시 시스템은 엔클레이브 모델.
- 원격 접속 VPN을 대신하는 ZTNA(Zero Trust Network Access) 제품은 위 모델 중 하나 이상을 구현한 것이다. ZTNA 도입이 곧 ZTA 완성은 아니다.

### 3.4 신뢰 판단 방식

PE가 요청을 평가하는 방식(신뢰 알고리즘(Trust Algorithm))은 크게 두 축으로 나눠 볼 수 있다.

| 축 | 방식 | 설명 |
|----|------|------|
| 판단 기준 | 조건 기반(Criteria-based) | 정해진 조건을 모두 만족하면 허용 (예: 관리 기기 + 피싱 저항 MFA(Multi-Factor Authentication) + 업무 시간) |
| | 점수 기반(Score-based) | 여러 입력에서 신뢰 점수(Trust Score)를 계산해 자원별 기준과 비교 |
| 맥락 사용 | 단일 요청(Singular) | 각 요청을 독립적으로 평가 |
| | 맥락 반영(Contextual) | 주체의 최근 행동 이력을 함께 반영 (예: 평소와 다른 대량 조회) |

- 점수 기반은 유연하지만 왜 거부됐는지 설명하기 어렵다. 중요한 자원일수록 조건 기반의 명확한 규칙을 함께 둔다.
- 맥락 반영은 이전 요청과 행위를 함께 본다는 뜻이며, 반드시 머신러닝(ML:Machine Learning) 기반이라는 뜻은 아니다. 탐지 능력을 높이지만, 행동 이력을 저장·분석하는 구성요소가 새 공격 표면이 된다.

### 3.5 성숙도 모델

CISA의 Zero Trust Maturity Model Version 2.0은 전환 정도를 다섯 기둥(Pillar)과 네 단계로 나눠 평가한다.

| 기둥 | 다루는 것 |
|------|-----------|
| 신원(Identity) | 사용자·서비스의 인증, 신원 저장소(Identity Stores), 위험 평가(Risk Assessment) |
| 기기(Devices) | 기기 목록, 상태 확인, 위협 보호(Threat Protection) |
| 네트워크(Networks) | 분리, 트래픽 관리(Traffic Management), 암호화 |
| 애플리케이션·워크로드(Applications and Workloads) | 접근 인가, 위협 보호, 안전한 개발·배포 |
| 데이터(Data) | 데이터 목록·분류, 가용성(Availability), 암호화, 접근 |

다섯 기둥에 공통으로 걸친 능력으로 **가시성·분석(Visibility and Analytics)**, **자동화·조율(Automation and Orchestration)**, **거버넌스(Governance)** 를 둔다.

| 단계 | 특징 |
|------|------|
| Traditional | 수동 설정과 정적 정책, 기둥별로 따로 운영, 수동 대응 |
| Initial | 속성 할당(Attribute Assignment)·정책 결정·집행의 자동화 시작, 외부 시스템 연계, 내부 가시성 통합 시작 |
| Advanced | 여러 기둥에 걸친 자동화와 정책 조정, 중앙화된 가시성, 위험·상태 평가에 따른 동적 접근 변경 |
| Optimal | 자산·자원 수명주기와 속성 할당의 자동화, 지속적 감시, 필요한 때 필요한 만큼만 주는 동적 최소 권한(Least Privilege) |

- 모든 기둥을 같은 속도로 올릴 필요는 없다. 위험이 큰 기둥부터 올리고, 기둥 사이의 의존(예: 데이터 접근 정책은 신원 성숙도에 기댄다)을 고려한다.
- 이 모델은 인증 기준이나 의무 순서가 아니라 개선 방향을 정하기 위한 모델이다. "Optimal"이 모든 조직의 목표일 필요는 없다.

### 3.6 단계적 전환

Zero Trust는 기존 경계 중심 구조와 **함께 쓰면서** 단계적으로 옮긴다. *NIST SP 800-207*이 설명하는 전환 흐름을 정리하면 다음과 같다. 기존 네트워크를 한 번에 바꾸지 않고 업무 흐름 단위로 옮기는 것이 핵심이다.

1. **기반 목록화** — 기업 전체의 주체, 자산, 업무 프로세스, 트래픽 흐름과 의존 관계를 파악한다.
   주체에는 사람뿐 아니라 서비스 계정(Service Account), 워크로드 같은 비인간 주체(NPE:Non-Person Entity)도 넣는다. 목록에 없는 자산에는 정책을 적용할 수 없다.
2. **대상 업무 프로세스 선정(Identify Key Processes)** — 중요도만이 아니라 위험과 ZTA 적용 효과를 함께 보고 첫 대상을 고른다.
3. **대상 흐름의 주체·자산 식별과 위험 분석** — 그 업무 흐름에 관여하는 주체와 자산, 보안 요구사항(Security Requirements)을 정리한다.
4. **대상 흐름의 정책 수립** — 누가 어떤 조건에서 무엇에 접근하는지 정한다.
5. **후보 솔루션(Candidate Solutions)과 배치 모델 선정** — 배치 모델과 제품을 고른다.
6. **초기 배치와 관찰(Initial Deployment and Monitoring)** — 처음에는 차단하지 않고 기록 위주로 운영하며 정책을 다듬는다.
7. **평가와 확장(Expanding the ZTA)** — 효과와 문제점을 평가해 정책을 조정하고, 집행 모드(Enforcement Mode)로 바꾼 뒤 다음 업무 흐름으로 넓힌다.

- 처음부터 새로 만드는 시스템은 ZTA로 설계하기 쉽지만, 대부분의 조직은 기존 경계 구조와 ZTA가 함께 있는 **혼합 상태**로 오래 운영한다.
- 관찰 모드(Monitor Mode)에 머무르기만 하면 실제 보호는 생기지 않는다. 집행으로 바꾸는 시점과 기준을 계획에 넣는다.

### 3.7 어디에 쓰이는가

| 영역 | Zero Trust 적용 |
|------|------------------|
| 사내 업무 | VPN 대신 애플리케이션 단위 접근, 기기 상태와 피싱 저항 MFA를 조건으로 하는 조건부 접근 |
| Cloud | 계정·자원 단위 정책, 워크로드 신원(Workload Identity) 기반 서비스 간 인증, 관리 API 접근의 조건부 정책 → [Cloud Security](../../cloud-security/README.md) |
| 클라우드 네이티브 | 서비스 메시의 상호 TLS(Transport Layer Security)로 서비스 신원(Service Identity)을 확인하고, 신원 기반 정책(Identity-based Policy)과 네트워크 정책을 함께 적용 → [Workload Identity](../pki-identity/workload-identity.md) |
| 5G | 망 내부라고 NF(Network Function)를 신뢰하지 않고, SBA(Service Based Architecture)에서 NF 간 상호 인증(Mutual Authentication)과 토큰 기반 인가로 서비스 호출마다 판단 → [5G Security](../../5g-security/README.md) |
| AI | 에이전트의 도구 호출마다 사용자 권한으로 인가, 검색 문서에도 접근 정책 적용, 모델 자체를 신뢰된 주체로 보지 않음 → [Threat Modeling in Practice 3.4 AI 시스템](../threat-modeling/threat-modeling-in-practice.md#34-ai-시스템) |

## 4. 보안 관점 (Security Relevance)

Zero Trust는 잘못 이해하면 이름만 바뀐 경계 보안(Perimeter Security)이 된다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 제품 하나를 사면 Zero Trust가 된다고 봄 | 구조는 그대로, 위치 기반 신뢰가 남음 | 원칙 기준으로 기둥별 성숙도를 평가하고 단계 계획 |
| VPN을 ZTNA로 바꾸고 내부는 그대로 둠 | 원격 접속만 바뀌고 내부 이동은 여전히 자유 | 서비스 간 인증·인가와 영역 분리까지 확장 |
| 로그인 시점에만 판단 | 세션 중 기기 침해·권한 변경이 반영되지 않음 | 세션 단위 판단, 상태 변화 시 재평가·회수 |
| 사람만 대상으로 하고 서비스 계정·워크로드는 제외 | 비인간 주체가 넓은 권한으로 남음 | NPE를 주체 목록에 넣고 워크로드 신원 적용 |
| PDP를 이중화(Redundancy)하지 않음 | 장애 시 전체 접근 중단 또는 무제한 허용 | 이중화, 장애 시 동작을 자원별로 사전 결정 |
| PDP·PA 관리 권한을 약하게 보호 | 정책을 바꾸면 모든 판단이 공격자 뜻대로 | 관리 평면(Management Plane) 분리, 피싱 저항 MFA, 변경 승인과 기록 |
| 너무 넓은 정책 ("직원은 모든 앱 허용") | 판단 단위가 작아지지 않음 | 업무 흐름 단위로 자원별 정책 |
| 기기 상태를 확인할 수 없는 경로를 예외로 방치 | 예외 경로가 공격 경로 | 포털 모델·제한된 권한 등 대체 통제와 잔여 위험(Residual Risk) 기록 |
| 관찰 모드에서 멈춤 | 기록만 있고 차단은 없음 | 집행 전환 기준과 일정 |
| 탈취된 정상 자격 증명 | 정책을 통과하는 정상 요청으로 보임 | 피싱 저항 인증(Phishing-Resistant Authentication), 행위 기반 맥락, 짧은 세션 |

점검 시 확인할 것: 주체(NPE 포함)·자산 목록(Asset Inventory), 자원별 정책의 범위, PEP 배치와 우회 경로 여부, PDP 이중화와 장애 시 동작, 제어 평면과 관리 권한 보호, 세션 중 재평가·회수 동작, 기둥별 성숙도와 전환 계획, 관찰 모드에서 집행으로의 전환 상태.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST SP 800-207이 제시하는 ZTA 위협

*NIST SP 800-207*은 ZTA 자체에 대한 위협도 정리한다. 점검 항목으로 바로 쓸 수 있다.

| 위협 | 의미 | 점검 관점 |
|------|------|-----------|
| 판단 과정의 무력화(Subversion of ZTA Decision Process) | PE·PA 설정이나 관리 권한을 장악해 정책을 바꿈 | 관리 권한 보호, 정책 변경 승인·기록 |
| PEP·PA에 대한 서비스 거부(DoS:Denial of Service) | 판단·집행 지점을 멈춰 접근 자체를 막음 | 이중화, 분산 배치, 장애 시 동작 |
| 탈취된 자격 증명·내부자(Stolen Credentials/Insider Threat) | 정책상 허용된 주체로 위장 | 피싱 저항 인증, 최소 권한, 행위 기반 맥락 |
| 네트워크 가시성 부족(Visibility on the Network) | 암호화 트래픽이나 관리하지 않는 기기의 상태를 보기 어려움 | 메타데이터 기반 분석, 기기 상태 정보 확보 |
| 시스템·네트워크 정보 저장(Storage of System and Network Information) | 정책 판단을 위해 모은 정보가 공격자의 정찰 자료가 됨 | 수집 정보의 접근 통제와 보호 |
| 독점 데이터 형식 의존(Reliance on Proprietary Data Formats or Solutions) | 특정 제품의 형식에 묶여 상호 운용과 교체가 어려움 | 표준 형식·인터페이스 사용 |
| 관리에 쓰이는 비인간 주체(Use of Non-person Entities in ZTA Administration) | ZTA 관리에 쓰이는 서비스 계정·자동화 에이전트·AI 기반 에이전트 같은 비인간 주체가 탈취·오용되거나 잘못 판단함 | NPE 인증, 권한 최소화, 행위 감시 |

### 5.2 NIST SP 800-207A — 클라우드 네이티브 환경

*NIST SP 800-207A* (A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments)는 여러 클라우드에 걸친 클라우드 네이티브 애플리케이션에 ZTA를 적용하는 모델을 다룬다.

- 접근 정책을 **네트워크 계층(Network-tier)**(네트워크 위치·경로·연결 정책)과 **신원 계층(Identity-tier)**(사용자·서비스·애플리케이션 신원 기반 정책)으로 나누고 **함께** 적용한다. 네트워크 계층 정책을 버리고 신원 계층만 쓰는 구조가 아니다.
- 정책을 집행하는 구성요소로 API 게이트웨이, 사이드카 프록시, 서비스 메시, 애플리케이션 신원 인프라(SPIFFE:Secure Production Identity Framework For Everyone 기반 서비스 신원 등), 인증·인가 모듈을 다룬다.
  서비스 메시 전체가 곧 PEP라는 뜻은 아니고, 게이트웨이와 사이드카 프록시 같은 구성요소가 PEP 역할을 한다.
- 워크로드 신원의 발급과 검증은 [Workload Identity](../pki-identity/workload-identity.md)에서 다룬다.

### 5.3 NIST SP 1800-35 — 구현 실증

NIST NCCoE의 *SP 1800-35* (Implementing a Zero Trust Architecture)는 참여 기업의 상용 제품을 실험 환경에 통합해 여러 ZTA 구현(build)을 구축·시연·문서화한 실증 가이드(Practice Guide)다.
구현 접근(ZTA Approaches)으로 강화된 신원 거버넌스, SDP, 마이크로 세그멘테이션, SASE(Secure Access Service Edge)를 포함한다. 같은 원칙을 서로 다른 제품 조합과 배치 모델로 구현한 구성을 제시하므로, 설계를 검토할 때 **구성요소의 역할 분담과 통합 지점**을 비교하는 참고로 쓸 수 있다.

- 제품을 실제로 통합해 기능을 시연했지만, 그 제품을 추천하거나 인증한 것은 아니다. 조직의 환경과 위험에 맞춰 구성요소를 고른다.

### 5.4 점검 질문 모음

| 영역 | 질문 |
|------|------|
| 원칙 | 네트워크 위치가 접근 허용의 근거로 남아 있는 경로가 있는가 |
| 판단 | 자원별 정책이 있는가, 판단 입력(신원·기기·맥락)은 무엇인가, 거부 사유를 설명할 수 있는가 |
| 집행 | 모든 자원 접근이 PEP를 거치는가, PEP를 우회하는 직접 경로가 있는가 |
| 지속성 | 세션 중 기기 상태·위험 신호 변화가 반영되는가, 회수까지 걸리는 시간은 얼마인가 |
| 보호 | PE·PA·정책 저장소의 관리 권한과 변경 기록, 이중화와 장애 시 동작 |
| 범위 | NPE(서비스 계정·워크로드·AI 에이전트)가 같은 원칙으로 다뤄지는가 |
| 성숙도 | 기둥별 현재 단계와 목표, 다음 대상 업무 흐름과 집행 전환 일정 |

## 관련 문서

- 이전: [Defense in Depth](defense-in-depth.md)
- 다음: [Network Segmentation](network-segmentation.md), [Identity-Centric Architecture](identity-centric-architecture.md)
- 판단과 집행의 분리, 정책 엔진: [Access Control Fundamentals](../access-control/access-control-fundamentals.md), [Policy Engines](../access-control/policy-engines.md)
- 세션과 지속적 접근 평가: [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)
- 서비스 신원: [Workload Identity](../pki-identity/workload-identity.md)
- 로드맵: [Security Architecture](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-207* | 원칙 일곱 가지, 논리 구성요소, PE 입력 정보, 구현 접근, 배치 모델, 신뢰 알고리즘, ZTA 위협, 전환 흐름 |
| *NIST SP 800-207A* | 클라우드 네이티브 환경의 네트워크·신원 계층 정책과 집행 구성요소 |
| NIST NCCoE *SP 1800-35* | ZTA 구현 실증 |
| CISA Zero Trust Maturity Model Version 2.0 | 다섯 기둥, 공통 능력(Cross-Cutting Capabilities), 네 단계 |

- 원칙과 구성요소의 설명은 원문을 요약·재구성한 것이며, 실수·대응 표와 점검 질문은 작성자 해설이다.
