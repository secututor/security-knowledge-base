# Cloud Infrastructure Components

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, ANSI=미국 국가표준협회, TIA=미국 통신산업협회(Telecommunications Industry Association), CSA=Cloud Security Alliance

클라우드 서비스가 **어떤 물리·논리 구성요소 위에서 동작하고, 여러 고객을 어떻게 나눠 담으며, 고객이 볼 수 없는 사업자 시설을 어떻게 확인하는지**를 다루는 문서다.
고객은 사업자의 데이터센터에 들어갈 수 없고 서버 한 대를 가리킬 수도 없다. 그래도 지역을 고르고, 연산·저장 형태를 고르고, 장애가 어디까지 번질지를 판단해야 한다. 그 판단의 바탕이 되는 구조를 정리한다.

## 1. 개요 (What)

클라우드 인프라(Cloud Infrastructure)는 **사업자의 시설과 하드웨어, 그 위의 가상화 계층, 그리고 이를 연산·저장·네트워크 자원으로 나눠 주는 소프트웨어의 묶음**이다. 고객은 이 묶음을 API(Application Programming Interface)와 콘솔로 요청하고, 사업자는 요청에 맞춰 공유 자원 풀(Shared Resource Pool)에서 자원을 떼어 준다.

택배 물류망에 비유할 수 있다. 고객은 물류 센터가 어디에 몇 개 있는지 몰라도 "수도권 당일 배송"처럼 지역과 서비스 수준을 고른다. 물류 센터가 여러 곳으로 나뉘어 있어 한 곳이 멈춰도 다른 곳에서 처리하지만, 전국 배차 시스템이 멈추면 모든 센터가 함께 멈춘다. 클라우드도 시설은 나뉘어 있지만 일부 공통 기능은 나뉘어 있지 않을 수 있다.

| 질문 | 절 |
|------|:---:|
| 클라우드 인프라는 어떤 층으로 이루어지는가? | [2.1](#21-구성요소-지도) |
| 지역과 가용 영역(Availability Zone)은 무엇이고 왜 나누는가? | [2.2](#22-지역과-가용-영역) |
| 사업자 시설과 물리 환경에서 고객이 볼 것은? | [3.1](#31-물리-환경과-사업자-시설) |
| 네트워크·연산·저장 구성요소는 무엇이 다른가? | [3.2](#32-네트워크와-통신)~[3.4](#34-저장) |
| 여러 고객은 어떤 계층에서 나뉘는가? | [3.5](#35-테넌트-분리-설계) |
| 사업자 데이터센터는 어떻게 확인하는가? | [3.6](#36-사업자-시설을-확인하는-방법) |

- 가상화 계층의 격리는 [Virtualization Security](virtualization-security.md), 인프라를 만들고 바꾸는 관리 기능은 [Management Plane Security](management-plane-security.md)에서 다룬다. 서비스 모델과 책임 분담은 [Cloud Computing Concepts](cloud-computing-concepts.md)와 [Shared Responsibility Model](shared-responsibility-model.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 구성요소 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    M["관리 평면<br>콘솔·관리 API"]
    R["고객 자원<br>연산·저장·가상 네트워크"]
    V["가상화 계층<br>하이퍼바이저·컨테이너 런타임"]
    H["물리 자원<br>서버·저장 장치·네트워크 장비"]
    F["시설<br>데이터센터·가용 영역·지역"]
    M --> R
    R --> V
    V --> H
    H --> F
```

텍스트 설명: 시설 위에 서버·저장 장치·네트워크 장비 같은 물리 자원이 놓이고, 가상화 계층이 이를 나눠 고객 자원(가상 머신(VM:Virtual Machine), 저장 볼륨, 가상 네트워크 등)으로 만든다. 고객과 사업자는 관리 평면을 통해 고객 자원을 만들고 바꾼다. 퍼블릭 클라우드에서 시설·물리 자원·가상화 계층은 사업자가 운영하고, 고객은 고객 자원과 그 설정을 다룬다. 이 그림은 설명용 모델이며, 관리형 서비스(Managed Service)에서는 고객 자원 아래의 계층 구분이 고객에게 보이지 않는다.

- 고객이 직접 다루는 것은 맨 위 두 층뿐인 경우가 많다. 아래층은 **보이지 않지만 의존하는 층**이며, 그 보호는 사업자 통제와 보증 자료로 확인한다 → [3.6 사업자 시설을 확인하는 방법](#36-사업자-시설을-확인하는-방법)

### 2.2 지역과 가용 영역

| 단위 | 일반적 의미 | 고객이 정하는 것 |
|------|------------|-----------------|
| 지역 (Region) | 지리적으로 묶인 사업자 시설의 집합. 보통 여러 가용 영역으로 이루어진다 | 데이터가 저장·처리되는 지리적 범위, 지연 시간, 법적 위치 |
| 가용 영역 (Availability Zone) · 영역 (Zone) | 지역 안의 장애 격리 영역. 일반적으로 하나 이상의 물리적으로 분리된 데이터센터·시설로 이루어지며, 전원·냉각·네트워크 같은 주요 시설 기반의 독립성을 확보하고 영역 사이를 고가용성(HA:High Availability)·저지연 네트워크(Low-latency Network)로 잇도록 설계된다. 구체적 구성과 보장 수준은 사업자·서비스마다 다르다 | 한 시설의 장애가 서비스 전체를 멈추지 않게 자원을 나눠 배치 |
| 엣지·지역 확장 위치 | 사용자 가까이에 둔 소규모 시설(콘텐츠 전송(Content Delivery)·저지연 처리 등) | 엣지에 어떤 데이터와 기능을 두는지 |
| 데이터센터 · 랙 | 서버·네트워크·저장 장비가 설치된 물리 시설과, 장비를 담는 물리 장치 | 직접 고르지 않는 경우가 많다. 일부 배치 옵션으로 같은 랙·호스트를 피하게 할 수 있다 |

- 지역·가용 영역·영역은 사업자가 인프라의 지리적·논리적 배치와 장애 격리 범위를 나타내려고 쓰는 용어다. 사업자 사이에 통일된 규범 정의가 있는 것이 아니어서 **이름이 같아도 물리적 구성, 장애 격리 수준, 서비스 보장 범위가 다를 수 있다.** 한 사업자의 가용 영역과 다른 사업자의 영역을 같은 물리 구성으로 가정하지 않고, 각 사업자의 설명과 계약으로 확인한다.
- 지역·가용 영역·데이터센터·랙은 같은 수준의 개념이 아니다. 앞의 둘은 사업자가 정의한 배치 단위이고, 뒤의 둘은 물리 시설과 장치다.
- 여러 가용 영역에 배치하면 단일 시설이나 영역의 장애(정전·화재·냉각 고장)에 대한 복원력이 높아지지만, 지역 전체 재해, 여러 지역에 영향을 주는 사업자 공통 서비스의 장애, 계정 탈취(Account Takeover)나 권한 오남용에 따른 대량 삭제까지 막지는 않는다. 이런 위험에는 다중 지역 복구 전략(Recovery Strategy), 독립 백업, 권한 분리와 계정 보호가 따로 필요하다. 반대로 지역을 늘리면 복원력은 커지지만 데이터가 여러 관할에 놓일 수 있다 → [Data Lifecycle & States 3.2 데이터 위치](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#32-데이터-위치)
- 지역·가용 영역 배치와 전환 시험(Failover Test) 같은 업무 연속성 관점은 [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud)와 [Recovery Strategies 3.5 다중 처리 사이트](../../security-fundamentals/business-continuity/recovery-strategies.md#35-다중-처리-사이트)에 있다.

## 3. 상세 (Details)

### 3.1 물리 환경과 사업자 시설

퍼블릭 클라우드에서 입지 선정(Site Selection), 건물 구조, 출입 통제, 전원·공조·화재 설비는 사업자가 설계하고 운영한다. 고객은 그 결과를 지역 선택과 보증 자료로만 다룬다.

| 물리 설계 요소 | 사업자가 하는 일 | 고객이 볼 것 |
|----------------|-----------------|-------------|
| 입지 (Location) | 재해 위험·전력·통신 인입·접근성을 보고 시설 위치를 정함 | 지역의 재해 위험, 가용 영역 사이의 거리와 독립성에 대한 사업자 설명 |
| 구축 방식 | 자체 건설, 임차, 코로케이션(Colocation) 시설 이용 등 | 사업자가 다른 시설 운영자에게 의존하는지(보증 보고서(Assurance Report)의 하위 서비스 조직(Subservice Organization)) |
| 전원 | 이중 급전(Dual Power Feed), 무정전 전원 장치(UPS:Uninterruptible Power Supply), 발전기 | 보증 자료의 환경 통제(Environmental Controls) 범위 |
| 공조 (HVAC:Heating, Ventilation, and Air Conditioning) | 냉각 이중화(Cooling Redundancy), 온습도 감시 | 같은 항목 |
| 통신 경로 | 여러 통신 사업자, 물리적으로 분리된 인입 경로 | 지역·가용 영역 간 연결의 독립성에 대한 사업자 설명 |
| 출입 통제 | 구역 분리, 다단계 출입, 감시, 방문자 관리 | 보증 자료의 물리 보안 통제(Security Control)와 예외 |

- 시설 설계와 설비의 원리는 [Site & Facility Design 3.5 서버실과 데이터센터](../../security-fundamentals/physical-security/site-facility-design.md#35-서버실과-데이터센터)와 [Power & Environmental Controls](../../security-fundamentals/physical-security/power-environmental-controls.md)에 있다. 이 문서는 고객이 직접 볼 수 없는 시설을 **어떻게 판단하는가**에 집중한다.
- 조직이 직접 시설을 지을지(build), 코로케이션이나 클라우드를 쓸지(buy)는 통제 범위와 확인 방법의 선택이다.

| 방식 | 조직이 통제하는 것 | 조직이 확인해야 하는 것 |
|------|-------------------|----------------------|
| 자체 데이터센터 | 시설·설비·장비·운영 전부 | 스스로 설계·시험·점검 |
| 코로케이션 | 장비와 그 위의 운영. 시설·전원·냉각·건물 출입은 시설 운영자 | 시설 운영자의 보증 자료, 계약상 설비 수준, 공용 구역과 우리 랙의 출입 |
| 퍼블릭 클라우드 | 서비스 설정·신원(Identity)·데이터 | 사업자 보증 자료, 지역·가용 영역 설계, 계약 |

### 3.2 네트워크와 통신

| 구성요소 | 운영 주체 | 내용 |
|----------|----------|------|
| 물리 네트워크 | 사업자 | 데이터센터 안팎의 스위치·라우터·회선, 지역 간 백본, 인터넷 연결점 |
| 가상 네트워크 | 고객이 설정, 사업자가 구현 | 고객별로 논리적으로 분리된 사설 네트워크, 서브넷, 라우팅, 접근 규칙 |
| 인터넷 경계 | 고객이 설정 | 공인 주소(Public IP Address), 인터넷 게이트웨이(Internet Gateway), 부하 분산기(Load Balancer) |
| 사설 연결 | 고객·사업자·통신 사업자 | 조직 시설과 클라우드를 잇는 전용 회선(Dedicated Line)·VPN(Virtual Private Network), 다른 가상 네트워크와의 연결, 사업자 서비스의 사설 접근 지점 |
| 관리 통신 | 사업자 | 관리 API와 내부 제어 트래픽. 고객 트래픽과 분리해 운영 |

- 가상 네트워크의 경계는 **설정 값**이다. 규칙 한 줄로 내부 자원이 인터넷에 열릴 수 있으므로 설정 검토와 변경 감시가 네트워크 장비 관리만큼 중요하다. 오버레이(Overlay) 같은 구현 원리는 [Network Virtualization & Edge 3.3 오버레이와 캡슐화](../../security-fundamentals/network-security/network-virtualization-edge.md#33-오버레이와-캡슐화)에, 클라우드 네트워크 설계와 통제는 [Cloud Network Security](../network-security/README.md)에 있다.
- 사업자 서비스(저장소, 데이터베이스 등)는 기본적으로 공인 DNS(Domain Name System) 이름이나 공인 주소를 쓰는 엔드포인트로 제공되는 경우가 많다. 그러나 **공인 주소를 쓴다고 트래픽이 반드시 공용 인터넷을 지나는 것은 아니다.** 사업자 백본 안에서 처리될 수도 있다. 반대로 사설 주소를 쓴다고 자동으로 안전한 것도 아니다.
- 고객은 사설 접근 지점(사설 엔드포인트(Private Endpoint)) 기능으로 서비스 접근 경로와 범위를 더 분명하게 통제할 수 있다. 점검할 때는 엔드포인트 유형, 이름 해석(Name Resolution) 결과, 실제 경로, 사설 연결 여부, 엔드포인트 접근 정책, 서비스 간 인증(Service-to-Service Authentication)을 따로 본다.

### 3.3 연산

| 형태 | 고객이 받는 것 | 격리 단위 | 고객이 관리하는 것 | 보안 포인트 |
|------|---------------|----------|-------------------|-------------|
| 가상 머신 (Virtual Machine) | 운영체제를 올릴 수 있는 가상 서버 | 하이퍼바이저(Hypervisor) | 운영체제·패치·소프트웨어·접근 | 이미지 출처, 패치, 원격 접속 경로, 인스턴스에 붙인 역할 |
| 전용 호스트 (Dedicated Host) · 베어메탈 (Bare Metal) | 전용 호스트는 물리 서버를 특정 고객에게 전용으로 할당하고, 베어메탈은 가상화 계층 없이 물리 서버를 직접 쓴다. 고객 계정 단위로만 격리하고 같은 계정의 다른 자원과는 서버를 나누는 전용 인스턴스(Dedicated Instance) 방식도 있다 | 물리 서버 | 가상 머신과 같거나 더 많음 | 공유 하드웨어 위험은 줄지만 펌웨어·초기화 책임 범위 확인 |
| 컨테이너 (Container) | 같은 운영체제 커널을 나눠 쓰는 격리된 프로세스 환경 | 커널의 격리 기능 | 이미지·설정·런타임 권한 | 커널을 공유하므로 가상 머신과 격리 경계가 다르고, 커널 취약점(Vulnerability)이나 잘못된 권한 설정의 영향을 받을 수 있음. 이미지 취약점, 특권 실행 |
| 서버리스·함수 (Serverless) | 코드만 올리면 요청 때 실행되는 환경 | 사업자 구현에 따라 다름(경량 가상 머신, 사용자 공간 커널 샌드박스(User-space Kernel Sandbox) 등) | 코드·의존성·권한·설정 | 실행 역할(Execution Role)의 권한, 이벤트 입력 검증(Input Validation), 비밀 값 관리, 짧은 실행으로 인한 가시성 |

- 이 형태들은 단순한 격리 강도 순위가 아니라 **서로 다른 격리 모델**이다. 컨테이너도 커널 격리 기능·시스템 호출 제한(System Call Filtering)·강제적 접근 통제(MAC:Mandatory Access Control)·샌드박스 런타임(Sandboxed Runtime)을 더하면 격리가 크게 달라진다. 전용 호스트나 베어메탈을 써도 관리 평면과 사업자 네트워크까지 전용이 되는 것은 아니다.
- **임시 연산(Ephemeral Computing)** 이 흔하다. 자원이 몇 분 만에 생겼다 사라지면 사후에 디스크를 들여다볼 수 없으므로, 로그를 밖으로 내보내고 이미지와 설정을 생성 시점에 점검한다.
- 가상 머신과 일부 실행 환경은 **인스턴스 메타데이터 서비스(IMDS:Instance Metadata Service)**로 인스턴스 정보와 임시 자격 증명(Temporary Credential)을 조회한다. 이 서비스는 서버 측 요청 위조(SSRF:Server-Side Request Forgery) 취약점이 있고 메타데이터 보호가 부족할 때 민감 정보와 자격 증명이 새는 중요한 공격 표면(Attack Surface)이다. 세션 토큰 방식 같은 강화된 접근 방식, 메타데이터 접근 제한, 워크로드 최소 권한(Least Privilege), 애플리케이션의 SSRF 방어를 함께 쓴다. 강화된 접근 방식 하나로 SSRF가 해결되지는 않는다 → [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../../security-fundamentals/pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스)
- 하이퍼바이저 격리와 그 위협은 [Virtualization Security](virtualization-security.md), 컨테이너와 서버리스 워크로드 보안은 [Cloud Native Security](../cloud-native/README.md)에서 다룬다.

### 3.4 저장

| 형태 | 성격 | 흔한 쓰임 | 보안 포인트 |
|------|------|----------|-------------|
| 블록 (Block / Volume) | 블록 단위로 접근하는 가상 디스크. 주로 가상 머신에 붙인다 | 운영체제 디스크, 데이터베이스 | 스냅숏 공유·복사, 분리 후 남는 볼륨, 암호화 키 |
| 파일 (File) | 네트워크로 공유하는 파일 시스템 | 여러 서버가 함께 쓰는 파일 | 네트워크 접근 범위, 파일 권한 |
| 객체 (Object) | 객체와 메타데이터를 키로 관리하는 저장. 주로 HTTP(Hypertext Transfer Protocol) API나 SDK로 접근 | 백업, 로그, 정적 웹 자원(Static Web Assets), 데이터 레이크(Data Lake) | 접근 정책 하나로 전체 공개 가능, 공유 링크(Shared Link), 버전과 삭제 보호 |
| 임시 저장 (Ephemeral) | 실행 환경의 수명주기에 묶여 있어 영속성을 보장하지 않을 수 있음 | 캐시, 임시 작업 파일 | 영속 데이터를 두지 않기, 반납 시 삭제 범위 |
| 장기 보관 (Archive) | 장기·저빈도 접근에 맞춘 저장 계층(Storage Tier). 등급에 따라 즉시 접근 또는 별도 복원 필요 | 법정 보존, 오래된 백업 | 보존 기간(Retention Period)과 삭제 잠금, 복원 시간 |
| 관리형 데이터베이스 | 사업자가 운영하는 데이터베이스 엔진 | 업무 데이터 | 네트워크 노출, 인증 방식, 백업 보존·복원 권한 |

- 블록·파일·객체는 데이터에 접근하는 방식에 따른 구분이고, 임시·장기 보관은 수명과 접근 빈도에 따른 구분이다. 두 축은 다르다. 블록 저장소는 가상 머신 외에 베어메탈·컨테이너에도 붙일 수 있고, 객체 저장소는 HTTP API 외에 SDK(Software Development Kit)·명령줄 도구로도 접근한다. 임시 저장소가 언제 지워지는지(재시작·할당 해제·삭제)는 서비스마다 다르고, 장기 보관 계층도 저장 등급(Storage Class)에 따라 즉시 접근할 수 있는 것과 별도 복원 절차·시간이 필요한 것이 있다.
- 클라우드 저장소의 사고는 대부분 **공개 설정과 사본**에서 생긴다. 원본은 잠갔지만 스냅숏·백업·복제본·내보낸 파일이 다른 권한으로 남는 경우다 → [Data Lifecycle & States 3.5 저장 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#35-저장-중-데이터)
- 사업자는 내구성과 가용성을 위해 복제·소거 부호화(Erasure Coding)·여러 장치나 시설에 나눈 저장을 쓸 수 있지만, 실제 저장 위치와 복제 범위는 서비스와 저장 등급마다 다르다(한 영역에만 저장하는 등급도 있다). 고객은 그 배치를 직접 보지 못하므로 삭제 절차와 완료 기준, 백업·복제본의 보존과 삭제, 매체 재사용(Media Reuse)·폐기, 삭제 검증을 계약과 보증 자료로 확인하고, 키 폐기를 통한 암호 삭제(Cryptographic Erase)를 보완 수단으로 검토한다. 평문 사본이 있거나 같은 키를 다른 데이터와 공유하면 암호 삭제만으로 충분하지 않다 → [Media Sanitization 3.3 암호 삭제](../../security-fundamentals/asset-data-security/media-sanitization.md#33-암호-삭제)
- 저장소 유형별 위협과 키 관리(Key Management)의 세부는 [Data Protection](../data-protection/README.md)에서 다룬다.

### 3.5 테넌트 분리 설계

여러 고객을 같은 인프라에 담으려면 **여러 계층에서 겹쳐** 나눠야 한다. 한 계층의 분리가 깨져도 다른 계층이 막도록 설계하는 것이 원칙이다.

| 분리 계층 | 사업자가 하는 일 | 고객이 할 수 있는 일 |
|----------|-----------------|---------------------|
| 계정·조직 | 고객 계정·구독·프로젝트 같은 관리 단위마다 자원과 권한을 나눔 | 환경(개발·운영)과 업무별로 계정을 나누고, 상위 조직 정책으로 묶음 |
| 신원·접근 | 관리 API의 모든 요청을 그 계정의 신원과 정책으로 평가 | 최소 권한(Least Privilege) 정책, 교차 계정(Cross-account) 접근의 엄격한 제한 |
| 가상화 | 하이퍼바이저·하드웨어 기반 격리로 다른 고객의 연산 자원과 분리 | 민감도에 따라 전용 호스트·기밀 컴퓨팅(Confidential Computing) 같은 강한 격리 선택 |
| 네트워크 | 고객별 가상 네트워크를 논리적으로 분리 | 가상 네트워크와 서브넷 분리, 접근 규칙 최소화 |
| 데이터 | 저장 계층에서 고객 데이터를 분리하고 암호화 | 고객 관리 키(Customer-Managed Key), 저장소 접근 정책, 공개 차단 설정 |

- 고객 쪽에서도 같은 원칙을 쓴다. **계정·구독·프로젝트는 자원 소유, 권한, 정책, 비용, 보안 거버넌스(Security Governance)를 나누는 핵심 관리 경계**이며, 보안 수준이나 운영 책임이 다른 워크로드를 별도 경계로 나누는 것이 일반적인 권장 설계다. 한 계정 안에서 정책으로만 나누는 것보다 실수의 영향 범위를 줄인다. 다만 상위 조직 권한, 중앙 관리 계층, 계정 사이의 공유 네트워크·연동이 있으므로 이 경계만으로 완전한 보안 격리가 보장되지는 않는다 → [Access Control in Practice 3.3 클라우드](../../security-fundamentals/access-control/access-control-in-practice.md#33-클라우드)
- SaaS를 직접 만드는 쪽이라면 고객(테넌트)마다 자원을 따로 두는 방식, 하나의 자원을 나눠 쓰고 테넌트 식별자로 구분하는 방식, 둘을 섞는 방식 중에서 고른다. 업계에서는 이를 사일로(Silo)·풀(Pool)·브리지(Bridge)라는 아키텍처 패턴 이름으로 부른다(브리지는 구성요소마다 두 방식을 섞는 것). NIST나 ISO/IEC가 정한 배포 모델이 아니며, 사일로라도 인증·가입 처리(Tenant Onboarding)·운영 관리 계층은 여러 테넌트가 함께 쓸 수 있다. 나눠 쓰는 방식에서는 애플리케이션의 테넌트 인가가 핵심 통제가 되지만, 데이터 저장소·캐시·검색 색인(Search Index)·메시지 대기열(Message Queue) 같은 하위 계층에서도 테넌트 구분을 강제해 인가 결함 하나가 곧 테넌트 간 노출이 되지 않게 한다 → [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md)

### 3.6 사업자 시설을 확인하는 방법

고객은 사업자 데이터센터를 직접 점검할 수 없는 경우가 대부분이다. 대신 **독립된 제3자의 평가 결과**로 확인한다.

| 확인 수단 | 알려 주는 것 | 읽을 때 볼 것 |
|----------|------------|-------------|
| 보증 보고서 (예: SOC(System and Organization Controls) 2) | 일정 기간 사업자 통제가 설계대로 운영되었는지에 대한 독립 감사인(Independent Auditor)의 의견 | 대상 서비스·지역, 기간, 물리·환경 통제, 예외, 하위 서비스 조직(시설 운영자)의 포함·제외(Inclusive·Carve-out), 고객이 갖출 통제 |
| 관리체계 인증(Management System Certification) (예: *ISO/IEC 27001*) | 정보보안 관리체계(Information Security Management System)가 기준에 맞게 운영된다는 인증 | 인증 범위에 우리가 쓰는 서비스·시설이 들어가는가 |
| 클라우드 특화 인증·자가 평가(Self-Assessment) | 클라우드 통제 기준에 대한 평가 결과나 사업자의 답변 | 독립 평가인지 자기 신고(Self-attestation)인지 |
| 사업자 공개 자료 | 시설 설계 원칙, 지역·가용 영역 구조, 장애 이력 | 설명 자료일 뿐 계약상 약속이 아닐 수 있음 |
| 계약 | 보안 의무, 감사 권리 또는 대체 보고서 제공, 시설 위치 | 표준 약관의 범위 |

- 보고서와 인증은 **범위와 기간**을 먼저 본다. 인증서가 있어도 우리가 쓰는 지역이나 서비스가 범위 밖이면 근거가 되지 않는다 → [Personnel & Third-Party Security 5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법)
- 사업자가 코로케이션 시설을 빌려 쓰면 물리 통제의 일부는 시설 운영자가 한다. 보고서가 그 하위 서비스 조직을 제외 방식(Carve-out)으로 다루면, 그 조직의 통제 목표(Control Objective)와 관련 통제는 보고서의 시스템 설명(System Description)과 감사인의 절차 범위 밖이다. 하위 조직이 통제를 하지 않는다는 뜻은 아니므로, 보고서에 적힌 하위 조직과 그 서비스, 하위 조직에 기대하는 통제(CSOC:Complementary Subservice Organization Controls), 사업자의 감독 통제(Monitoring Controls), 하위 조직의 별도 보증 자료를 확인한다.
- 데이터센터 등급·평가 체계는 발행 기관마다 평가 대상, 분류 기준, 인증 범위가 다르다. 설계 적합성 인증은 실제 구축 상태를, 구축 시설 인증은 지속적인 운영 품질과 보안 수준을 자동으로 보장하지 않는다. 운영 상태는 운영 절차·유지보수·인력·장애 대응과 지속 평가 결과로 함께 확인한다 → [Site & Facility Design 3.5 서버실과 데이터센터](../../security-fundamentals/physical-security/site-facility-design.md#35-서버실과-데이터센터)
- 보증 보고서와 인증의 종류, 평가 체계는 [Cloud Posture & Compliance](../posture-compliance/README.md)에서 다룬다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 모든 자원을 한 가용 영역에 둠 | 시설 하나의 장애로 서비스 전체 중단 | 핵심 자원을 여러 가용 영역에 분산, 전환 시험 |
| 가용 영역 분산으로 모든 장애에 대비했다고 봄 | 지역 재해·사업자 공통 기능 장애·계정 침해에는 무력 | 장애 단위별 시나리오, 분리된 백업 → [5.1 장애 영역](#51-장애-영역) |
| 지역을 늘리며 관할을 검토하지 않음 | 복제본이 다른 나라 법의 적용을 받음 | 허용 지역 정책, 복제·백업 지역 검토 |
| 가상 네트워크 규칙을 장비 설정보다 가볍게 다룸 | 규칙 한 줄로 내부 자원이 인터넷에 노출 | 규칙 변경 검토·감시, 기본 거부(Default Deny) |
| 서비스 접근 경로를 확인하지 않음 | 어느 경로로 나가는지, 누가 엔드포인트에 접근할 수 있는지 모름 | 엔드포인트 유형·경로 확인, 사설 접근 지점, 엔드포인트 접근 정책 |
| 메타데이터 서비스 보호를 끔 | SSRF로 임시 자격 증명 탈취 | 세션 토큰 방식 강제, 메타데이터 접근 제한, 워크로드 권한 최소화, SSRF 방어 |
| 임시 자원의 로그를 안에만 둠 | 자원이 사라지면 조사 근거도 사라짐 | 로그를 중앙으로 즉시 전송 |
| 스냅숏·백업을 원본보다 느슨하게 관리 | 원본은 잠갔지만 사본으로 유출 | 사본에도 같은 접근 정책·암호화·공개 차단 |
| 한 계정에 모든 환경을 둠 | 개발 환경 침해가 운영으로 번짐 | 환경별 계정 분리, 상위 조직 정책 |
| 인증서만 보고 범위를 보지 않음 | 우리가 쓰는 지역·서비스는 평가 밖 | 보고서 범위·기간·하위 서비스 조직 확인 |

### 4.1 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 웹 서비스를 여러 가용 영역의 연산 자원과 관리형 데이터베이스로 구성하고, 정적 자원은 객체 저장소와 엣지에서 제공한다 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
| 5G | 통신 사업자의 망 기능(NF:Network Function)이 사업자 자체 데이터센터·엣지 사이트·퍼블릭 클라우드 지역에 나뉘어 배치되면, 시설 단위 장애와 엣지 사이트의 물리 보호를 함께 설계해야 한다 → [5G Security](../../5g-security/README.md) |
| AI | 대규모 연산 자원은 특정 지역·가용 영역에만 있을 수 있어 지역 선택이 데이터 위치와 충돌할 수 있다. 학습 데이터(Training Data)는 주로 객체 저장소에 두므로 저장소 공개 설정이 곧 학습 데이터 보호다 → [AI Security](../../ai-security/README.md) |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 장애 영역

장애 영역(Fault Domain)은 **한 원인으로 함께 멈출 수 있는 자원의 범위**다. 클라우드 설계는 장애 영역을 겹치지 않게 나누는 일이다. 격리와 가용성은 하나의 기술이나 경계로 보장되지 않는다. 시설, 가상화 계층, 네트워크, 계정·테넌트 경계, 관리 평면, 데이터 저장 방식이 각각 다른 장애와 보안 위험을 막는다.

| 장애 영역 | 함께 멈추는 원인의 예 | 고객의 대비 |
|----------|---------------------|-------------|
| 호스트·랙 | 서버 고장, 랙 전원 장애 | 같은 기능의 자원을 다른 호스트·랙에 분산(사업자의 배치 옵션이 있으면 사용) |
| 가용 영역 | 시설 정전·화재·냉각 고장, 시설 네트워크 장애 | 여러 가용 영역 배치, 영역 간 자동 전환(Automatic Failover) |
| 지역 | 대규모 자연재해, 지역 단위 서비스 장애 | 다른 지역의 복구 환경, 지역 간 복제·백업 |
| 사업자 공통 기능 | 여러 지역이 함께 의존하는 관리·신원·이름 해석 기능의 장애, 잘못된 전역 배포 | 관리 경로 장애 시 절차, 중요 업무의 다른 사업자·온프레미스(On-premises) 대안 검토 |
| 고객 계정 | 계정 침해, 잘못된 대량 삭제, 요금 미납에 따른 정지 | 분리된 계정의 백업, 삭제 보호, 비상 접근(Break-glass Access) 계정 |

- 가용 영역과 지역은 시설 장애를 나누지만, 위 표의 마지막 두 행은 **배치로 나눠지지 않는다.** 공통 기능 의존과 계정 단위 위험은 별도의 복구 수단으로 대비한다.
- 관리 기능과 데이터 처리 기능이 장애 때 다르게 움직이는 문제는 [Management Plane Security 3.6 관리 평면의 가용성](management-plane-security.md#36-관리-평면의-가용성)에서 다룬다.

### 5.2 구성요소별 고객 확인 항목

| 구성요소 | 확인 항목 | 증거 |
|----------|----------|------|
| 지역·가용 영역 | 사용 중인 지역 목록, 허용 지역 정책, 핵심 자원의 영역 분산 | 자원 목록, 조직 정책 설정, 배치 구성 |
| 시설 | 보증 보고서 범위(서비스·지역·기간), 하위 서비스 조직, 예외 | 보고서 검토 기록 |
| 네트워크 | 인터넷에 열린 자원, 접근 규칙, 사설 연결, 사업자 서비스 접근 경로 | 규칙 목록, 노출 점검 결과, 흐름 기록(Flow Log) |
| 연산 | 이미지 출처와 기준, 패치 상태, 메타데이터 서비스 보호, 인스턴스 역할 권한 | 이미지 목록, 패치 보고, 설정 점검 결과 |
| 저장 | 공개 설정, 스냅숏·백업 공유, 암호화와 키, 삭제 보호 | 저장소 정책, 공유 목록, 암호화 설정 |
| 테넌트 분리 | 계정 구조, 상위 조직 정책, 교차 계정 접근 | 계정 구조도, 정책 목록, 신뢰 관계(Trust Relationship) 목록 |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-145* | 자원 풀링과 위치 독립성(Location Independence) — 고객은 보통 정확한 위치를 모르지만 상위 수준의 위치를 지정할 수 있다 |
| *NIST SP 500-292* | 제공자의 서비스 오케스트레이션(Service Orchestration)을 물리 자원 계층(연산·네트워크·저장·시설·전원·공조), 자원 추상화와 통제 계층(하이퍼바이저·가상 머신·가상 저장·자원 할당·접근 통제·사용량 감시), 서비스 계층(SaaS·PaaS·IaaS 인터페이스)으로 나눈 논리적 참조 모델. 계층이 물리적으로 따로 구현된다는 뜻이 아니며, 서비스 모델 사이의 의존도 선택적이다 |
| *ISO/IEC 22123* 시리즈 | 참조 아키텍처의 기능 구성요소(Functional Components)와 역할 |
| *ANSI/TIA-942*, *ISO/IEC 22237* 시리즈 | *ISO/IEC 22237*은 데이터센터 시설·인프라의 일반 개념과 분류, 건물 구조, 전력, 환경 제어, 통신 배선(Telecommunications Cabling), 보안 시스템, 운영 관리 정보를 Part별로 다룬다. *ANSI/TIA-942*는 데이터센터의 통신·전력·기계·건축·화재 방호(Fire Protection)·보안·감시 인프라 요구사항을 정한다 → [Site & Facility Design](../../security-fundamentals/physical-security/site-facility-design.md) |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 클라우드 인프라 보안과 사업자 시설 확인의 관점 |

## 관련 문서

- 이전: [Shared Responsibility Model](shared-responsibility-model.md)
- 다음: [Virtualization Security](virtualization-security.md)
- 시설·설비 일반: [Site & Facility Design](../../security-fundamentals/physical-security/site-facility-design.md), [Power & Environmental Controls](../../security-fundamentals/physical-security/power-environmental-controls.md)
- 가상 네트워크 기술: [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md)
- 로드맵: [Cloud Security Fundamentals](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-145* | 자원 풀링과 위치 지정 |
| *NIST SP 500-292* | 제공자의 계층 구조 |
| *ISO/IEC 22123* 시리즈 | 참조 아키텍처 (유료 표준이라 공개 요약 수준) |
| *ANSI/TIA-942*, *ISO/IEC 22237* 시리즈 | 데이터센터 기반 인프라 |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 인프라 보안 관점 |
| AICPA SOC 2 관련 안내 | 보고서 범위, 하위 서비스 조직(Inclusive·Carve-out) |

- 구성요소 표, 분리 계층 표, 장애 영역 표, 확인 항목은 위 자료와 일반적인 사업자 구조를 바탕으로 이 지식베이스가 재구성한 해설이다. 지역·가용 영역의 세부 정의와 보장은 사업자마다 다르다.
