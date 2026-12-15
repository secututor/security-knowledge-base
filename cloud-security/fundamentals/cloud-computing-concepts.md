# Cloud Computing Concepts

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance

클라우드를 **무엇으로 정의하고, 누가 어떤 역할로 참여하며, 서비스와 배포 형태를 어떻게 나누는지**를 정리하는 문서다. 클라우드 보안의 나머지 문서는 모두 이 용어 위에서 설명한다.
같은 "클라우드"라는 말도 사람마다 가상 머신(VM:Virtual Machine) 임대, 관리형 데이터베이스(Managed Database), 업무용 SaaS(Software as a Service)를 가리킬 수 있다. 무엇을 쓰는지 정확히 부르지 못하면 누가 무엇을 지키는지도 정할 수 없다.

## 1. 개요 (What)

클라우드 컴퓨팅(Cloud Computing)은 **서버·저장소·네트워크·애플리케이션 같은 설정 가능한 컴퓨팅 자원의 공유 풀(Shared Pool)에 네트워크로 편리하게, 필요할 때 접근하고, 그 자원을 빠르게 할당(Provisioning)하고 해제(Release)하는 모델**이다. 관리 노력과 사업자와의 상호작용을 최소화하는 것이 핵심이다. *NIST SP 800-145*의 정의를 재구성한 설명이다.

전기에 비유하면 이해가 쉽다. 공장이 발전기를 직접 돌리는 대신 전력망에 연결해 쓴 만큼 요금을 내듯, 조직은 서버를 사서 전산실에 두는 대신 사업자의 자원을 필요한 만큼 빌려 쓴다. 다만 전기와 달리 클라우드에는 조직의 데이터와 업무 논리(Business Logic)가 올라간다. 그래서 "누가 그 자원을 운영하고, 누가 그 위의 데이터와 설정을 책임지는가"가 보안의 출발점이 된다.

| 질문 | 절 |
|------|:---:|
| 어떤 특성이 있어야 클라우드인가? | [2.1](#21-필수-특성) |
| 여러 고객이 자원을 나눠 쓴다는 것은 무슨 뜻인가? | [2.2](#22-멀티-테넌시) |
| 클라우드는 어떤 기술로 만들어지는가? | [2.3](#23-구성-기술) |
| 누가 어떤 역할로 참여하는가? | [3.1](#31-역할-모델-isoiec)~[3.2](#32-행위자-모델-nist) |
| 클라우드가 제공하는 기능은 어떻게 나뉘는가? | [3.3](#33-기능-유형과-서비스-범주) |
| IaaS(Infrastructure as a Service)·PaaS(Platform as a Service)·SaaS는 무엇이 다른가? | [3.4](#34-서비스-모델-iaaspaassaas) |
| 퍼블릭·프라이빗·하이브리드는 무엇이 다른가? | [3.5](#35-배포-모델) |

- 서비스 모델별로 누가 어느 계층을 책임지는지는 [Shared Responsibility Model](shared-responsibility-model.md)에서, 클라우드를 이루는 구성요소의 상세는 [Cloud Infrastructure Components](cloud-infrastructure-components.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 필수 특성

*NIST SP 800-145*는 클라우드의 필수 특성(Essential Characteristics)을 다섯 가지로 정의한다. 다섯 특성은 각각 운영상의 이점이면서, 동시에 보안 통제(Security Control)가 달라지는 지점이다.

| 특성 | 뜻 | 보안에서 달라지는 것 |
|------|-----|-------------------|
| 주문형 셀프서비스 (On-demand Self-service) | 사업자 담당자를 거치지 않고 고객이 직접 자원을 만들고 조정한다 | 자원 생성이 구매·승인 절차를 거치지 않는다. 누가 무엇을 만들 수 있는지를 권한과 정책으로 통제하고, 만들어진 자원을 계속 목록으로 파악해야 한다 |
| 폭넓은 네트워크 접근 (Broad Network Access) | 표준 방식으로 네트워크를 통해 다양한 단말에서 접근한다 | 관리 기능까지 인터넷으로 열려 있는 경우가 많다. 신원(Identity) 확인과 접근 경로 통제가 경계 방화벽(Firewall)보다 중요해진다 |
| 자원 풀링 (Resource Pooling) | 사업자가 물리·가상 자원을 풀로 묶어 여러 고객에게 동적으로 할당한다. 고객은 보통 자원의 정확한 물리 위치를 모르지만 지역 같은 상위 수준의 위치는 고를 수 있다 | 다른 고객과 같은 하드웨어를 나눠 쓸 수 있어 격리가 핵심 통제가 된다. 데이터의 물리 위치는 지역 선택과 계약으로 통제한다. 지정할 수 있는 수준(국가·지역·가용 영역(Availability Zone))은 서비스 기능과 계약에 따라 다르다 |
| 빠른 탄력성 (Rapid Elasticity) | 수요에 따라 자원을 빠르게 늘리고 줄인다. 고객에게는 거의 무한한 자원처럼 보인다. 실제로 무한하다는 뜻은 아니며, 계약·할당 한도·서비스 수준 계약(SLA:Service Level Agreement)의 제한이 있다 | 자원이 짧게 생겼다 사라지므로 수작업 점검이 따라가지 못한다. 기준 이미지와 자동 점검, 사라진 자원의 로그 보존이 필요하다 |
| 측정 서비스 (Measured Service) | 자원 사용량을 계측해 모니터링·통제·보고하고 자원 사용을 최적화한다. 사용량 기반 과금은 이 계측을 활용하는 일반적인 방식이다 | 사용량 기록이 이상 징후의 단서가 된다(예: 탈취된 계정의 대량 연산 자원 생성). 반대로 공격이 곧바로 비용 피해로 이어진다 |

- 다섯 특성은 클라우드라고 부를 수 있는 기준이다. 서버를 외부 데이터센터에 두고 요청이 사업자의 수작업 승인과 위탁 운영에 크게 의존한다면 주문형 셀프서비스 특성이 약해 위탁 운영이나 호스팅에 가깝다. 다만 SaaS처럼 고객이 내부 자원의 할당·회수를 직접 하지 않는 서비스도 클라우드다.
- 자원 위치를 지역 수준으로 고를 수 있다는 점은 법적 의무와 연결된다 → [Data Lifecycle & States 3.2 데이터 위치](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#32-데이터-위치)

### 2.2 멀티 테넌시

멀티 테넌시(Multi-tenancy)는 **여러 테넌트가 같은 물리·가상 자원을 함께 쓰되, 각 테넌트의 데이터와 연산이 서로 격리되어 다른 테넌트가 접근할 수 없게 하는 특성**이다. *ISO/IEC 22123*은 멀티 테넌시를 자원 풀링과 별개의 주요 특성(Key Characteristics)으로 다룬다. 자원 풀링은 자원을 풀로 모아 할당하는 방식이고, 멀티 테넌시는 그 공유 속에서 격리를 유지하는 특성이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    A["테넌트 A<br>데이터·설정"]
    B["테넌트 B<br>데이터·설정"]
    C["테넌트 C<br>데이터·설정"]
    I["격리 계층<br>계정·가상화·네트워크·데이터"]
    P["공유 자원 풀<br>서버·저장소·네트워크"]
    A --> I
    B --> I
    C --> I
    I --> P
```

텍스트 설명: 여러 테넌트가 하나의 자원 풀을 나눠 쓰고, 그 사이에 계정·가상화·네트워크·데이터 계층의 격리가 놓인다. 어느 한 계층의 격리가 깨지면 다른 테넌트의 데이터를 읽거나 자원을 방해할 수 있다. 이 그림은 설명용 모델이며, 어느 계층에서 얼마나 강하게 격리하는지는 서비스마다 다르다.

- 격리 방식은 서비스마다 다르다. 같은 물리 서버를 나눠 쓰는 가상 머신, 같은 운영체제 커널을 나눠 쓰는 컨테이너, 같은 애플리케이션과 데이터베이스를 나눠 쓰고 테넌트 식별자(Tenant Identifier)로만 구분하는 SaaS는 격리 모델과 실패 양상이 다르다. 이는 강도 순위가 아니며, 같은 형태라도 추가 격리 기술과 설정에 따라 격리 수준이 달라진다. 모든 서비스가 같은 방식으로 멀티 테넌시를 구현한다는 뜻은 아니다.
- 테넌트는 꼭 다른 회사만 뜻하지 않는다. 한 고객이 한 사업자와 여러 테넌시를 가질 수 있어, 한 조직 안의 부서·사업부·자회사가 각각 별도 테넌트가 될 수 있다. 반대로 커뮤니티·퍼블릭 클라우드에서는 여러 고객의 사용자가 하나의 테넌시에 들어가는 배치도 가능하다. 그래서 고객과 테넌트를 같은 것으로 보지 않는다.
- **논리적 격리가 성능 간섭까지 없애지는 않는다.** 데이터와 연산은 격리되어도 공유 CPU·메모리·저장·네트워크의 자원 경쟁(Resource Contention)으로 다른 테넌트의 부하가 성능에 영향을 줄 수 있다(Noisy Neighbor). 데이터 격리와 성능 격리(Performance Isolation)는 따로 확인한다.
- 고객이 자원을 다른 고객과 나눠 쓰지 않도록 지정하는 전용 자원(Dedicated Resource)도 자원 풀링 개념과 모순되지 않는다.
- 가상화 계층의 격리는 [Virtualization Security](virtualization-security.md), 애플리케이션 수준에서 테넌트를 가르는 인가는 [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md)에서 다룬다.

### 2.3 구성 기술

클라우드는 새로운 단일 기술이 아니라 기존 기술을 묶어 자동화한 것이다.

| 구성 기술 | 클라우드에서 하는 일 | 보안 관점 |
|-----------|---------------------|-----------|
| 가상화 (Virtualization) | 물리 서버를 여러 가상 머신으로 나누고, 컨테이너로 프로세스 단위까지 나눈다 | 격리의 기반이자 공유 기술 취약점(Vulnerability)의 출처 → [Virtualization Security](virtualization-security.md) |
| 저장 (Storage) | 블록·파일·객체 저장소를 네트워크 서비스로 제공한다 | 접근 정책 하나로 데이터 전체가 공개될 수 있다. 사본·스냅숏이 쉽게 늘어난다 |
| 네트워크 (Networking) | 소프트웨어로 정의한 가상 네트워크를 고객별로 만든다 | 네트워크 경계가 설정 값이 된다 → [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md) |
| 데이터베이스 (Databases) | 설치·패치·백업을 사업자가 맡는 관리형 데이터베이스를 제공한다 | 운영 부담은 줄지만 고객이 보거나 바꿀 수 있는 범위도 줄어든다 |
| 오케스트레이션 (Orchestration) | 자원의 생성·배치·확장·회수를 API(Application Programming Interface)와 정책으로 자동화한다 | 오케스트레이션 권한이 곧 전체 환경을 바꾸는 권한이다 → [Management Plane Security](management-plane-security.md) |

- 다섯 기술 모두 **API로 제어된다**는 공통점이 있다. 그래서 클라우드에서는 물리 접근보다 API를 호출할 수 있는 자격 증명(Credential)과 권한이 더 중요한 보호 대상이 된다.

## 3. 상세 (Details)

### 3.1 역할 모델 (ISO/IEC)

*ISO/IEC 22123* 시리즈는 클라우드에 참여하는 당사자를 세 가지 주요 역할로 나누고, 각 역할 아래 하위 역할(Sub-role)을 둔다.

| 주요 역할 | 뜻 | 하위 역할 |
|-----------|-----|---------------|
| 클라우드 서비스 고객 (CSC:Cloud Service Customer) | 클라우드 서비스를 이용하기 위해 사업자와 관계를 맺은 당사자 | 서비스 사용자(Cloud Service User), 서비스 관리자(Cloud Service Administrator), 사업 관리자(Cloud Service Business Manager), 서비스 통합자(Cloud Service Integrator) |
| 클라우드 서비스 사업자 (CSP:Cloud Service Provider) | 클라우드 서비스를 제공하는 당사자 | 운영 관리자(Cloud Service Operations Manager), 배포 관리자(Cloud Service Deployment Manager), 서비스 관리자(Cloud Service Manager), 사업 관리자(Cloud Service Business Manager), 고객 지원 담당(Customer Support and Care Representative), 클라우드 간 제공자(Inter-cloud Provider), 보안·위험 관리자(Cloud Service Security and Risk Manager), 네트워크 제공자(Network Provider) |
| 클라우드 서비스 파트너 (CSN:Cloud Service Partner) | 사업자나 고객의 활동을 지원하거나 보조하는 당사자 | 서비스 개발자(Cloud Service Developer), 감사자(Cloud Auditor), 중개자(Cloud Service Broker) |

- **역할은 조직도의 직책이 아니라 클라우드 서비스를 제공·이용하며 하는 활동의 묶음이다.** 한 사람이 여러 하위 역할을 맡을 수 있고, 한 조직이 서비스 관계마다 다른 역할을 맡는다. 사업자의 서비스 위에 자체 SaaS를 만들어 파는 회사는 아래쪽 사업자와의 관계에서는 고객이고, 자기 고객과의 관계에서는 사업자다.
- 감사자와 중개자는 독립된 주요 역할이 아니라 파트너의 하위 역할이다.
- **규제기관(Regulator)** 은 이 세 역할 밖의 외부 이해관계자다. 고객·사업자 모두에게 법적 요구를 부과하고 감독하지만, 클라우드 서비스의 제공·이용 관계에 참여하지는 않는다 → [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md)
- 보안 책임을 정할 때 "고객 조직"을 하나로 보지 말고 하위 역할로 나눠 본다. 서비스 관리자 계정과 일반 사용자 계정은 권한과 위험이 크게 다르다.

### 3.2 행위자 모델 (NIST)

*NIST SP 500-292*의 참조 아키텍처는 다섯 행위자(Actor)를 둔다.

| 행위자 | 하는 일 |
|--------|--------|
| 클라우드 소비자 (Cloud Consumer) | 사업자와 업무 관계를 맺고 서비스를 이용한다 |
| 클라우드 제공자 (Cloud Provider) | 서비스를 이용할 수 있게 만들고 운영한다 |
| 클라우드 감사자 (Cloud Auditor) | 서비스·운영·성능·보안에 대해 독립적으로 평가한다. 보안 감사만이 아니라 개인정보 영향 감사(Privacy Impact Audit)·성능 감사(Performance Audit)도 포함한다 |
| 클라우드 중개자 (Cloud Broker) | 서비스의 사용·성능·전달을 관리하고 소비자와 제공자 사이의 관계를 조정한다 |
| 클라우드 전송 사업자 (Cloud Carrier) | 소비자와 제공자 사이의 연결과 전송을 제공한다 |

- ISO/IEC 역할 모델과 NIST 행위자 모델은 **서로 다른 참조 모델**이다. 고객·소비자와 사업자·제공자는 대응하지만, ISO/IEC의 파트너는 감사자·중개자보다 넓고(개발자 등 포함), 전송 사업자는 ISO/IEC의 주요 역할이 아니다. 두 모델을 한 표로 비교할 수는 있어도 같은 분류처럼 섞어 쓰지 않는다 → [5.1 NIST와 ISO/IEC 분류 비교](#51-nist와-isoiec-분류-비교)
- 중개자를 쓰면 고객과 실제 사업자 사이에 당사자가 하나 늘어난다. 데이터가 누구를 거쳐 가는지, 사고 통지와 감사 권리(Right to Audit)가 실제 사업자까지 이어지는지 계약으로 확인한다.

### 3.3 기능 유형과 서비스 범주

ISO/IEC 분류는 클라우드가 고객에게 주는 **기능 유형(Cloud Capabilities Type)** 과, 그 기능을 묶어 파는 **서비스 범주(Cloud Service Category)** 를 구분한다.

| 기능 유형 | 고객이 받는 것 |
|-----------|---------------|
| 애플리케이션 기능 유형(Application Capabilities Type) | 사업자의 애플리케이션을 그대로 쓴다 |
| 플랫폼 기능 유형(Platform Capabilities Type) | 사업자가 지원하는 언어·실행 환경에 고객의 애플리케이션을 배포·운영한다 |
| 인프라 기능 유형(Infrastructure Capabilities Type) | 연산·저장·네트워크 자원을 할당받아 그 위에 고객이 직접 구성한다 |

- 기능 유형은 이 세 가지뿐이다. 서비스 범주는 이와 별도로, 기능 유형과 서비스의 목적으로 서비스를 분류한 것이며 **하나 이상의 기능 유형**을 제공할 수 있다.

| 서비스 범주 | 제공하는 것 |
|-------------|------------|
| SaaS · PaaS · IaaS | 각각 애플리케이션 · 플랫폼 · 인프라 기능 유형 |
| NaaS(Network as a Service) | 네트워크 연결과 관련 기능. 네트워크 관련 애플리케이션·플랫폼·인프라 기능을 제공할 수 있다 |
| CaaS(Communications as a Service) | 실시간 상호작용·협업 같은 통신 기능 |
| CompaaS(Compute as a Service) | 소프트웨어 배포·실행에 필요한 연산 자원 |
| DSaaS(Data Storage as a Service) | 데이터 저장과 관련 기능 |

- 네트워크·연산·데이터 저장은 네 번째 기능 유형이 아니라 서비스 범주다. NaaS 같은 범주는 통신 사업자의 네트워크 서비스와 네트워크 API를 설명할 때 쓸모가 있다.
- 업계에서는 함수형 서비스(FaaS:Function as a Service)·컨테이너 서비스·보안 서비스처럼 더 많은 "~ as a Service" 이름을 쓴다. 이름보다 **고객이 무엇을 통제하고 무엇을 통제하지 못하는가**로 서비스를 분류해야 책임이 정확해진다.

### 3.4 서비스 모델 (IaaS·PaaS·SaaS)

*NIST SP 800-145*는 서비스 모델(Service Model)을 세 가지로 정의한다. 셋을 가르는 기준은 **고객이 어디부터 통제하는가**다.

| 서비스 모델 | 고객이 하는 일 | 고객이 통제하지 않는 것 | 예 |
|-------------|---------------|------------------------|-----|
| IaaS | 연산·저장·네트워크 자원을 받아 운영체제와 애플리케이션을 직접 배포·운영 | 그 아래의 물리·가상화 기반. 일부 네트워크 구성요소(호스트 방화벽(Host-based Firewall) 등)는 제한적으로 통제 | 가상 머신, 블록 저장소, 가상 네트워크 |
| PaaS | 사업자가 지원하는 언어·라이브러리·도구로 만든 애플리케이션을 배포하고, 실행 환경 설정 일부를 조정 | 운영체제·서버·저장소·네트워크를 포함한 기반 | 애플리케이션 실행 플랫폼, 관리형 데이터베이스, 함수형 서비스 |
| SaaS | 사업자의 애플리케이션을 쓰고, 제한된 사용자별 설정을 조정. 실무에서는 사용자 계정·역할·접근 정책·테넌트 설정도 고객이 관리하지만, 이것이 애플리케이션 자체를 통제한다는 뜻은 아니다 | 애플리케이션 자체와 그 아래 전부 | 메일·협업·고객 관리·인사 업무 서비스 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["IaaS<br>운영체제부터 고객"] --- A(["통제 범위가<br>줄어듦"]) --> P["PaaS<br>애플리케이션부터 고객"]
    P --- B(["통제 범위가<br>줄어듦"]) --> S["SaaS<br>설정·데이터·사용자만 고객"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A,B aux
```

텍스트 설명: IaaS에서 PaaS, SaaS로 갈수록 고객이 직접 운영하는 계층이 줄고 사업자가 운영하는 계층이 늘어난다. 고객의 운영 부담은 줄지만, 고객이 직접 보고 바꿀 수 있는 범위도 함께 줄어든다. 어느 모델에서도 데이터·사용자·설정은 고객에게 남는다.

- **통제가 줄면 가시성도 준다.** IaaS에서는 운영체제 로그와 패치를 고객이 다루지만, SaaS에서는 사업자가 제공하는 감사 로그와 설정 화면이 고객이 볼 수 있는 전부다. 서비스를 고를 때 필요한 로그와 보안 설정을 제공하는지 함께 확인한다.
- 실제 서비스는 경계가 섞인다. 관리형 운영체제 패치를 켠 IaaS, 고객이 코드를 올리는 SaaS 확장 기능처럼 모델 이름만으로 책임을 정할 수 없는 경우가 많다 → [Shared Responsibility Model](shared-responsibility-model.md)

### 3.5 배포 모델

*NIST SP 800-145*는 배포 모델(Deployment Model)을 **누가 그 클라우드 인프라를 쓰는가**로 네 가지로 나눈다.

| 배포 모델 | 뜻 | 보안 관점 |
|-----------|-----|-----------|
| 퍼블릭 (Public) | 일반 대중이 쓸 수 있게 열린 인프라. 기업·학술기관·정부기관 등이 소유·관리·운영할 수 있고, 클라우드 제공자의 시설에 있다 | 다른 고객과 자원을 나눠 쓰므로 격리와 사업자 보증이 중요. 고객 통제는 설정·신원·데이터에 집중 |
| 프라이빗 (Private) | 한 조직이 단독으로 쓰는 인프라. 그 조직, 제3자, 또는 둘이 함께 소유·관리·운영하고, 조직 안팎 어디에나 있을 수 있다. 외부 사업자가 운영하는 전용 환경도 프라이빗일 수 있다 | 공유 위험은 줄지만 운영 책임이 커진다. 외부 운영자가 있으면 그 운영자의 접근을 통제 |
| 커뮤니티 (Community) | 같은 목적·요구(임무, 보안 요구, 규제 준수 등)를 가진 여러 조직의 공동체가 함께 쓰는 인프라 | 참여 조직 사이의 신뢰·책임·탈퇴 조건을 정해야 한다 |
| 하이브리드 (Hybrid) | 둘 이상의 서로 다른 인프라가 각자 독립성을 유지하면서, 데이터와 애플리케이션을 옮길 수 있게 표준 또는 독자 기술(Proprietary Technology)로 연결된 형태 | 서로 다른 클라우드를 단순히 함께 쓰는 것만으로는 이 정의에 맞지 않고, 이식성(Portability)을 지원하는 결합이 있어야 한다. 연결 지점이 새 신뢰 경계(Trust Boundary)가 된다. 양쪽 신원·정책·로그를 맞추지 않으면 빈틈이 생긴다 |

- **멀티 클라우드(Multi-cloud)** 는 여러 사업자의 클라우드를 함께 쓰는 아키텍처·운영 방식을 가리키는 말로, *NIST SP 800-145*의 네 가지 배포 모델에 들어가지 않는다. *ISO/IEC 22123*은 둘 이상의 사업자가 제공하는 퍼블릭 클라우드 서비스를 쓰는 배포 모델로 정의하므로, 어느 기준의 용어인지 밝혀 쓴다. 사업자마다 권한 모델·로그 형식·보안 기능이 달라, 통제를 일관되게 적용하고 점검하는 부담이 커진다.
- "프라이빗 클라우드"가 곧 "더 안전하다"는 뜻은 아니다. 공유 위험이 줄어드는 대신 사업자가 하던 패치·격리·물리 보안을 조직이 직접 해야 한다. 어느 모델이 더 안전한지는 조직의 운영 역량과 위협에 따라 다르다.
- 퍼블릭 클라우드가 제공하는 일반적인 "가상 프라이빗 클라우드(VPC:Virtual Private Cloud)"는 퍼블릭 인프라 안에 고객별로 논리적으로 격리된 네트워크 환경을 만드는 기능이며, 그 자체로 프라이빗 배포 모델을 뜻하지 않는다. 일부 상품은 전용 자원 같은 추가 격리를 함께 제공하므로, 실제 배포 모델은 자원의 전용성·사용 범위·운영 구조로 판단한다 → [Cloud Network Security](../network-security/README.md)

## 4. 보안 관점 (Security Relevance)

용어를 정확히 쓰는 것은 형식 문제가 아니다. 무엇을 쓰는지 잘못 부르면 통제가 빠진다.

| 실수 | 결과 | 대응 |
|------|------|------|
| "클라우드니까 사업자가 지켜 준다"고 가정 | 고객 책임인 설정·계정·데이터 보호가 비어 있음 | 서비스 모델과 개별 서비스 책임 모델로 고객 몫을 목록화 → [Shared Responsibility Model](shared-responsibility-model.md) |
| 셀프서비스를 누구에게나 허용 | 승인되지 않은 자원·공개 저장소가 생기고 목록에서 빠짐 | 자원 생성 권한 제한, 조직 수준 정책, 자원 목록 자동 수집 → [Asset & Data Security in Practice 3.2 Cloud](../../security-fundamentals/asset-data-security/asset-data-in-practice.md#32-cloud) |
| 관리 기능이 인터넷에 열린 것을 잊음 | 유출된 자격 증명 하나로 환경 전체 접근 | 강한 인증, 장기 키 제거, 관리 접근 경로 제한 → [Management Plane Security](management-plane-security.md) |
| 멀티 테넌시 격리를 무조건 신뢰 | 공유 기술 취약점·SaaS 테넌트 분리 오류 시 다른 고객에 노출 | 민감도에 따라 전용 자원·고객 관리 키(Customer-Managed Key) 검토, 사업자 보증 자료 확인 |
| 탄력성을 고려하지 않은 점검 | 짧게 생겼다 사라진 자원의 흔적이 없음 | 기준 이미지, 생성 시점 자동 점검, 로그를 중앙에 보존 |
| 사용량 경보 없음 | 탈취된 계정의 대량 자원 생성(채굴 등)을 청구서로 알게 됨 | 예산·사용량 경보, 비정상 지역·자원 유형 생성 탐지 |
| SaaS를 서비스 모델 이름만 보고 판단 | 로그·설정 기능 부족을 도입 뒤에 발견 | 도입 전 감사 로그·데이터 반출·보안 설정 범위 확인 |
| 하이브리드 연결을 내부망처럼 취급 | 한쪽 침해가 다른 쪽으로 번짐 | 연결 지점을 신뢰 경계로 보고 인증·분리·감시 |
| 중개자·파트너를 거치는 데이터 흐름을 모름 | 계약·감사 권리가 실제 사업자까지 닿지 않음 | 데이터 흐름과 하위 위탁(Subcontracting) 확인, 계약 조항 → [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) |

### 4.1 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 애플리케이션을 IaaS·PaaS·함수형 서비스 중 어디에 올릴지에 따라 패치·런타임·로그 책임이 달라진다 → [Secure Development](../../security-fundamentals/secure-development/README.md) |
| 5G | 통신 사업자의 망 기능(NF:Network Function)도 가상화·컨테이너 플랫폼 위에서 돌며, 사업자 자체 프라이빗 클라우드와 퍼블릭 클라우드를 함께 쓰는 하이브리드 구성이 나타난다 → [5G Security](../../5g-security/README.md) |
| AI | 외부 모델 API는 SaaS에, 관리형 학습·서빙 플랫폼은 PaaS에, 연산 자원 임대는 IaaS에 가깝다. 모델에 따라 프롬프트·학습 데이터(Training Data)의 책임 경계가 달라진다 → [AI Security](../../ai-security/README.md) |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST와 ISO/IEC 분류 비교

| 항목 | *NIST SP 800-145* · *NIST SP 500-292* | *ISO/IEC 22123* 시리즈 |
|------|---------------------------------------|----------------------|
| 특성 | 필수 특성 5개(주문형 셀프서비스, 폭넓은 네트워크 접근, 자원 풀링, 빠른 탄력성, 측정 서비스) | 주요 특성 6개. 다섯에 멀티 테넌시를 별도 특성으로 더하고, 탄력성을 확장성과 함께 다룬다(Rapid elasticity and scalability). 탄력성과 확장성의 관계도 따로 설명한다 |
| 서비스 | 서비스 모델 3개(IaaS·PaaS·SaaS) | 기능 유형 3개(애플리케이션·플랫폼·인프라)와 별도의 서비스 범주(SaaS·PaaS·IaaS·NaaS·CaaS·CompaaS·DSaaS 등) |
| 배포 | 배포 모델 4개(퍼블릭·프라이빗·커뮤니티·하이브리드). 하이브리드는 프라이빗·커뮤니티·퍼블릭 중 둘 이상의 독립 인프라 결합 | 같은 네 이름을 쓰지만 세부 정의는 다르다. 하이브리드는 프라이빗과 퍼블릭 클라우드를 함께 쓰는 모델로 정의. 멀티 클라우드(둘 이상의 사업자의 퍼블릭 클라우드 서비스 이용)도 배포 모델로 정의 |
| 참여자 | 행위자 5개(소비자·제공자·감사자·중개자·전송 사업자) | 주요 역할 3개(고객·사업자·파트너)와 하위 역할 |
| 문서 구성 | 정의(*SP 800-145*)와 참조 아키텍처(*SP 500-292*)가 별도 문서 | Part 1 용어, Part 2 개념, Part 3 참조 아키텍처. 기존 *ISO/IEC 17788*·*ISO/IEC 17789*를 대체 |

- 이름이 같아도 정의가 같다고 보지 않는다. 특히 하이브리드의 범위는 두 기준에서 다르다.
- 점검 보고서나 정책 문서에서 분류를 쓸 때는 **어느 기준의 분류인지** 밝힌다. 예를 들어 "멀티 테넌시는 필수 특성"이라고 쓰면 NIST 기준으로는 틀리고, "멀티 클라우드는 배포 모델"이라고 쓰면 NIST 기준으로는 틀리고 *ISO/IEC 22123* 기준으로는 맞다.
- 두 체계는 대응 관계를 보여 줄 수 있을 뿐 같은 분류가 아니다. 특히 ISO/IEC의 파트너와 NIST의 감사자·중개자는 일대일로 같지 않다.

### 5.2 중개자의 서비스 유형 (NIST)

*NIST SP 500-292*는 중개자가 제공하는 서비스를 세 가지로 나눈다.

| 유형 | 내용 | 보안에서 볼 것 |
|------|------|---------------|
| 서비스 중개 (Service Intermediation) | 특정 서비스에 신원 관리·성능 보고·보안 강화 같은 부가 기능을 더한다 | 중개자가 인증·데이터 경로에 들어오는가, 그 기능이 멈추면 서비스도 멈추는가 |
| 서비스 집계 (Service Aggregation) | 여러 서비스를 하나로 묶어 새 서비스로 제공한다 | 데이터가 여러 사업자 사이를 오가며, 사고 시 책임 소재가 복잡해진다 |
| 서비스 차익 (Service Arbitrage) | 집계와 비슷하지만 묶는 서비스를 고정하지 않고, 조건(가격·성능 등)에 따라 바꿔 고른다. 실시간 자동 전환을 뜻하는 것은 아니고, 조합이 미리 고정되지 않는다는 점이 핵심이다 | 데이터가 어느 사업자·지역에 있는지 시점마다 달라질 수 있다 |

- 클라우드 접근 보안 중개(CASB:Cloud Access Security Broker)는 클라우드 접근 과정에서 보안 정책(Security Policy)을 집행하는 보안 제품·서비스 범주다. 이름에 "Broker"가 들어가지만 NIST의 중개자 행위자와 같은 개념은 아니다. 다만 보안 강화 기능을 더한다는 점에서 서비스 중개와 비슷한 일부 기능을 할 수 있다 → [Data Protection Technologies 3.3 CASB](../../security-fundamentals/asset-data-security/data-protection-technologies.md#33-casb)

### 5.3 점검 질문

| 질문 | 확인할 것 |
|------|----------|
| 쓰는 클라우드 서비스를 모두 알고 있는가? | 계정·구독·프로젝트 목록, SaaS 이용 목록, 승인되지 않은 서비스(Shadow IT) 탐지 결과 |
| 서비스마다 서비스 모델과 배포 모델이 기록되어 있는가? | 자산 목록(Asset Inventory)의 서비스 유형 항목, 고객 책임 범위 표시 |
| 역할이 하위 역할 수준으로 나뉘어 있는가? | 서비스 관리자·사용자·통합자 계정의 분리, 사업 관리자의 계약 관리 |
| 중개자·파트너를 거치는 흐름이 파악되어 있는가? | 데이터 흐름도(DFD:Data Flow Diagram), 하위 위탁 목록, 계약상 통지·감사 조항 |
| 자원 위치를 통제하고 있는가? | 허용 지역 정책, 복제·백업 지역 설정 |
| 탄력적으로 생기는 자원도 점검 대상인가? | 생성 시점 점검, 기준 이미지, 삭제된 자원의 로그 보존 |
| 사용량 이상을 감지하는가? | 예산·사용량 경보, 비정상 자원 생성 탐지 규칙(Detection Rule) |
| 하이브리드·멀티 클라우드 연결이 신뢰 경계로 다뤄지는가? | 연결 지점의 인증·분리·감시, 사업자 간 정책 일관성 점검 |

## 관련 문서

- 다음: [Shared Responsibility Model](shared-responsibility-model.md)
- 구성요소 상세: [Cloud Infrastructure Components](cloud-infrastructure-components.md)
- 가상 네트워크 기술: [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md)
- 공급자 관리 일반: [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md)
- 로드맵: [Cloud Security Fundamentals](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-145* | 클라우드 정의, 필수 특성, 서비스 모델, 배포 모델 |
| *NIST SP 500-292* | 행위자 모델, 중개자 서비스 유형 |
| *ISO/IEC 22123* 시리즈 | 역할·하위 역할, 기능 유형, 서비스 범주, 멀티 테넌시 (유료 표준이라 공개 요약 수준) |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 클라우드 특성과 보안의 관계 해설 |

- 특성·역할·모델 표의 "보안 관점" 열, 실수 표, 점검 질문은 위 자료를 바탕으로 이 지식베이스가 재구성한 해설이다.
