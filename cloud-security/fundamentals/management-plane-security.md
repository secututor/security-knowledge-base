# Management Plane Security

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance

클라우드 자원을 **만들고 바꾸고 지우는 관리 기능(관리 평면)이 무엇으로 이루어지고, 왜 핵심 신뢰 경계(Trust Boundary)가 되며, 어떻게 지키는지**를 다루는 문서다.
클라우드에서는 서버를 켜는 일도, 방화벽(Firewall) 규칙을 바꾸는 일도, 로그를 끄는 일도 모두 관리 API 호출 하나다. 그래서 관리 권한을 얻은 공격자는 네트워크 경계를 넘지 않고도 환경 전체를 바꿀 수 있다. 이 문서는 관리 평면의 구성과 기능, 관리 도구를 안전하게 설치·구성하는 방법, 관리 평면을 노리는 위협과 보호 원칙을 정리한다.

## 1. 개요 (What)

관리 평면(Management Plane)은 **클라우드 자원의 생성·설정·변경·삭제와 계정·권한 관리를 수행하는 인터페이스와 그 뒤의 처리 기능**이다. 웹 콘솔, 명령줄 도구(CLI:Command-Line Interface), SDK(Software Development Kit), 인프라 코드(IaC:Infrastructure as Code) 도구는 일반적으로 사업자가 제공하는 관리 API나 이를 중개하는 서비스 계층을 통해 관리 작업을 수행한다. 클라우드 문서에서는 제어 평면(Control Plane)이라는 용어를 같은 의미로 쓰는 경우가 많아 이 문서도 그렇게 쓰지만, 네트워크·분산 시스템 같은 다른 분야에서는 두 용어의 범위가 다를 수 있다.

건물 관리 시스템에 비유할 수 있다. 세입자는 각자 사무실(데이터 평면(Data Plane))에서 일하지만, 관리 시스템으로는 출입 카드 발급, 층별 출입 권한, 감시 카메라 설정, 엘리베이터 운행을 모두 바꿀 수 있다. 관리 시스템 계정을 잃으면 문 하나를 여는 것이 아니라 건물 전체의 규칙이 바뀐다.

| 질문 | 절 |
|------|:---:|
| 관리 평면과 데이터 평면은 무엇이 다른가? | [2.1](#21-관리-평면과-데이터-평면) |
| 관리 평면은 왜 핵심 신뢰 경계인가? | [2.2](#22-왜-핵심-신뢰-경계인가) |
| 관리 평면은 무엇으로 이루어지는가? | [3.1](#31-관리-평면의-구성) |
| 일정·오케스트레이션·유지보수 기능은 무엇을 하는가? | [3.2](#32-일정오케스트레이션유지보수) |
| 관리 도구는 어떻게 설치·구성하는가? | [3.3](#33-관리-도구의-설치와-구성) |
| 관리 평면은 어떻게 공격받고, 어떻게 지키는가? | [3.4](#34-관리-평면-위협), [3.5](#35-보호-원칙) |
| 관리 평면이 멈추면 무엇이 멈추는가? | [3.6](#36-관리-평면의-가용성) |

- 클라우드 신원 유형, 정책 모델, 권한 상승(Privilege Escalation) 경로의 세부는 [Identity & Access Management](../iam/README.md), 관리 평면 활동을 감사 로그로 감시하고 대응하는 방법은 [Cloud Security Operations](../cloud-security-operations/README.md)에서 다룬다. 특권 접근 관리 일반은 [PAM](../../security-fundamentals/access-control/pam.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 관리 평면과 데이터 평면

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["관리자·자동화<br>콘솔·CLI·SDK·IaC"] --> API["관리 API"]
    API --> IAM["신원·정책 평가"]
    IAM --> R["자원 생성·변경·삭제<br>네트워크 규칙·권한·로그 설정"]
    API --> LOG["감사 로그"]
    E["최종 사용자·서비스"] --> D["데이터 평면<br>애플리케이션·저장소·네트워크 트래픽"]
    R --> D
```

텍스트 설명: 관리자와 자동화 도구는 콘솔·명령줄 도구·SDK·인프라 코드 도구를 통해 관리 API를 호출한다(중개 서비스 계층을 거칠 수 있다). 관리 API는 요청한 신원과 정책을 평가한 뒤 자원을 만들고 바꾸며, 호출 기록을 감사 로그로 남긴다. 최종 사용자와 서비스는 데이터 평면으로 애플리케이션과 저장소를 쓴다. 관리 평면에서 바꾼 설정이 데이터 평면의 동작(누가 접속할 수 있는지, 데이터가 공개되는지)을 정한다.

| 구분 | 관리 평면 | 데이터 평면 (Data Plane) |
|------|----------|------------------------|
| 하는 일 | 자원과 설정을 만들고 바꿈 | 자원이 실제 업무 요청을 처리 |
| 예 | 가상 머신(VM:Virtual Machine) 생성, 보안 그룹(Security Group) 규칙 변경, 저장소 정책 변경, 권한 부여, 로그 설정 | 웹 요청 처리, 저장소 객체 읽기·쓰기, 데이터베이스 질의 |
| 접근 경로 | 사업자가 제공하는 관리 엔드포인트(Management Endpoint) (공개 엔드포인트가 많고, 서비스에 따라 사설 접근 가능) | 고객이 설정한 네트워크 경로와 서비스 엔드포인트 |
| 통제 수단 | 관리 신원과 정책, 조직 수준 정책, 감사 로그 | 네트워크 규칙, 애플리케이션 인증·인가(Authorization), 자원 정책 |

- 저장소처럼 **같은 서비스에서도 관리 작업과 데이터 접근이 서로 다른 권한·감사 이벤트 유형으로 나뉘는 경우가 많다.** "저장소 정책 변경"은 관리 작업이고 "객체 읽기"는 데이터 접근이다. 데이터 접근 로그는 관리 이벤트 로그(Management Event Log)와 따로 제공되거나 별도 활성화·설정이 필요한 서비스가 있으므로, 서비스별 로그 범위와 기본 설정을 확인한다.
- 권한도 두 질문으로 나눠 검토한다. **관리 권한**은 자원 구성·권한·보안 정책(Security Policy)을 바꿀 수 있는가, **데이터 권한**은 실제 데이터를 읽고·쓰고·지울 수 있는가다. 관리 권한이 곧 데이터 내용 접근은 아니고 그 반대도 아니지만, 서비스에 따라 관리 권한이 데이터 접근을 포함하거나 권한 변경으로 자신에게 데이터 접근을 줄 수 있는 간접 경로가 있다.
- 구분은 서비스마다 다르다. 관리형 Kubernetes처럼 사업자의 관리 API와 클러스터 자체의 API가 겹겹이 있는 서비스도 있다 → [Cloud Native Security](../cloud-native/README.md)

### 2.2 왜 핵심 신뢰 경계인가

- **한 번의 호출로 넓은 범위가 바뀐다.** 방화벽 규칙, 권한, 암호화 키 정책, 로그 설정, 백업 삭제가 모두 같은 인터페이스에 있다. 공격자는 데이터를 훔치는 데 그치지 않고 탐지를 끄고 복구 수단을 지울 수 있다.
- **조직 네트워크 경계 밖에 있을 수 있다.** 관리 API는 사업자의 관리 엔드포인트로 제공되며, 공개 네트워크에서 접근 가능한 엔드포인트가 있으면 자격 증명(Credential)만으로 어디서든 호출될 수 있다. 이때는 내부망 분리만으로 관리 API 접근을 통제하기 어려우므로 **신원·권한·접근 조건**을 함께 적용한다. 서비스에 따라 출발지 네트워크, 관리 단말 상태, 사설 엔드포인트(Private Endpoint), 콘솔 자체의 사설 접근으로 경로를 더 제한할 수 있다 → [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md)
- **사람과 기계가 함께 쓴다.** 관리자뿐 아니라 배포 파이프라인, 인프라 코드 도구, 모니터링 도구, 서드파티 연동(Third-party Integration)이 관리 권한을 가진다. 기계 자격 증명(Machine Credential)은 오래 살아 있고 코드·설정 파일로 새기 쉽다.
- **사업자 쪽 관리 기능도 공격 표면(Attack Surface)이다.** 고객은 사업자 내부 관리 기능을 보지 못한다. 사업자 관리 계층의 결함이 여러 고객에게 영향을 줄 수 있으므로, 보증 자료와 사업자의 보안 공지(Security Bulletin)로 확인한다 → [Shared Responsibility Model](shared-responsibility-model.md)

## 3. 상세 (Details)

### 3.1 관리 평면의 구성

| 구성요소 | 쓰임 | 보안 포인트 |
|----------|------|-------------|
| 웹 콘솔 | 사람이 브라우저로 자원을 보고 바꿈 | 피싱 저항 인증(Phishing-resistant Authentication), 세션 수명(Session Lifetime), 콘솔 접속 조건(기기·위치), 최고 권한 계정의 일상 사용 금지 |
| 관리 API | 관리 작업의 통로. 요청마다 신원을 인증하고 정책으로 인가 | 서명된 요청(Signed Request)과 임시 자격 증명(Temporary Credential), 호출 감사, 접근 조건(네트워크·기기) 정책 |
| 명령줄 도구 (CLI:Command-Line Interface) | 관리자가 터미널에서 관리 API를 호출 | 단말에 저장되는 자격 증명·캐시, 프로필 분리, 도구 무결성(Integrity) |
| SDK | 애플리케이션·스크립트가 관리 API를 호출 | 코드 안 자격 증명 금지, 워크로드 신원(Workload Identity) 사용 |
| 인프라 코드 도구 | 원하는 상태를 코드로 적고 도구가 API를 호출해 맞춤 | 실행 권한의 범위, 상태 파일(State File) 보호, 공급자 플러그인(Provider Plugin)·모듈의 출처, 변경 검토 |
| 조직 관리 기능 | 여러 계정을 묶고 상위 정책을 적용 | 조직 관리 계정의 보호, 권한 상한 정책, 계정 생성·이동 통제 |
| 서드파티 연동 | 비용 관리·보안 점검·모니터링 도구가 위임받은 권한으로 API 호출 | 위임 권한(Delegated Permission)의 범위, 외부 신원 연동 조건, 연동 목록과 정기 검토 |

- 콘솔과 명령줄 도구는 같은 관리 기능에 이르는 다른 경로다. 콘솔 로그인에만 MFA(Multi-Factor Authentication)를 걸고 장기 API 키를 쓸 수 있게 두면, 공격자는 콘솔 MFA를 거치지 않는 API 인증 경로를 악용할 수 있다. 콘솔 로그인과 프로그래밍 방식 접근(Programmatic Access)을 각각 통제한다.

### 3.2 일정·오케스트레이션·유지보수

관리 평면은 사람이 매번 손으로 하지 않도록 **작업을 예약하고, 여러 자원을 묶어 만들고, 정해진 때에 유지보수하는 기능**을 제공한다.

| 기능 | 하는 일 | 보안 포인트 |
|------|--------|-------------|
| 예약 실행 (Scheduling) | 고객이 예약 작업(Scheduled Task)·스케줄러·이벤트 트리거(Event Trigger) 기능으로 정해진 시각·주기·조건에 명령이나 코드를 실행(자원 시작·중지, 백업, 스냅숏, 스크립트) | 예약 작업이 쓰는 실행 역할(Execution Role)의 권한, 예약 작업·이벤트 트리거 목록의 정기 검토. 공격자가 악성 작업을 주기적으로 실행하거나 지속 거점(Persistence)으로 악용할 수 있음 |
| 자원 배치 스케줄링 | 사업자 내부 스케줄러가 가상 머신·컨테이너·작업을 어느 물리 호스트나 실행 노드에 둘지 결정 | 고객이 직접 조작하는 예약 작업과 다른 사업자 내부 기능. 고객은 배치 옵션(전용 호스트, 분산 배치 규칙)으로만 영향을 줌 |
| 오케스트레이션 (Orchestration) | 여러 서비스·자원의 생성과 연결을 하나의 흐름으로 자동 수행(템플릿·인프라 코드 배포, 자동 확장(Auto Scaling), 워크플로) | 오케스트레이터는 넓은 권한을 가지므로 실행 신원 최소화, 템플릿과 입력 값의 검토, 배포 이력(Deployment History) 보존 |
| 유지보수 (Maintenance) | 관리형 서비스(Managed Service)의 패치·판 갱신 일정, 사업자의 호스트 유지보수, 고객이 정하는 유지보수 기간(Maintenance Window) | 유지보수 기간과 알림 설정, 자동 판 갱신 정책, 유지보수가 미뤄질 때의 위험 |

- 자동화는 사람 실수를 줄이지만 **실수를 대량으로 복제**하기도 한다. 잘못된 템플릿 하나가 수백 개 자원에 같은 공개 설정을 만든다. 템플릿과 인프라 코드는 배포 전에 검사하고, 배포 후 설정 차이(Drift)를 감시한다 → [CI/CD Pipeline Security 3.6 IaC 검사](../../security-fundamentals/secure-development/cicd-pipeline-security.md#36-iac-검사)
- 관리형 서비스의 유지보수 일정을 늦출 수 있게 두면 패치가 계속 밀린다. 늦출 수 있는 최대 기간과 승인자를 정한다 → [Vulnerability & Patch Management 3.5 예외와 위험 수용](../../security-fundamentals/security-operations/vulnerability-patch-management.md#35-예외와-위험-수용)
- 호스트 유지보수와 가상 머신 이전·재시작은 [Virtualization Security 3.5 호스트 클러스터의 가용성](virtualization-security.md#35-호스트-클러스터의-가용성)에 있다.

### 3.3 관리 도구의 설치와 구성

관리 도구는 관리자 단말, 점프 서버(Jump Server), 배포 파이프라인 러너(Pipeline Runner)에 설치된다. 도구가 놓인 곳이 곧 관리 권한이 있는 곳이므로, **설치 경로·자격 증명 저장·실행 환경**을 함께 관리한다.

| 단계 | 할 일 | 이유 |
|------|------|------|
| 설치 | 공식 배포 경로에서 받고 서명·해시를 확인, 판을 고정(Version Pinning)하고 정기 갱신 | 위조·변조된 도구와 오래된 취약 판 방지 |
| 플러그인·모듈 | 인프라 코드 도구의 공급자 플러그인·공용 모듈은 출처와 판을 고정하고 잠금 파일(Lock File)로 관리 | 공급망(Supply Chain) 경로로 관리 권한이 넘어감 → [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) |
| 자격 증명 | 장기 접근 키(Long-term Access Key)를 설정 파일에 두지 않고, 조직 신원 공급자(IdP:Identity Provider)와 연동한 로그인으로 짧은 수명의 임시 자격 증명을 받는 방식을 우선. 장기 키는 불가피한 경우에만 제한적으로 쓰고 교체·폐기·감사 정책을 적용 | 단말 설정 파일·캐시는 악성코드와 백업으로 쉽게 샘 |
| 프로필 분리 | 계정·환경(개발·운영)별 프로필을 나누고, 운영 프로필은 추가 인증·승인 후에만 쓰게 함 | 엉뚱한 환경에 명령을 보내는 실수 방지 |
| 실행 환경 | 운영 관리 작업은 관리 전용 단말이나 점프 서버, 사업자의 브라우저 기반 관리 셸에서 수행 | 일반 업무 단말의 피싱·악성코드가 관리 권한으로 이어지는 것 방지 → [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md) |
| 파이프라인 | 배포 파이프라인은 지원되는 경우 워크로드 신원 연동(OIDC:OpenID Connect 등)으로 작업에 필요한 최소 권한(Least Privilege)의 임시 자격 증명을 받고, 환경별로 권한을 나눔 | 저장소·러너 침해가 관리 권한 탈취로 이어지는 것 방지 → [Workload Identity 3.4 Workload Identity Federation — 장기 키 없이 외부 워크로드 연결](../../security-fundamentals/pki-identity/workload-identity.md#34-workload-identity-federation--장기-키-없이-외부-워크로드-연결) |
| 상태 파일 | 인프라 코드 도구의 상태 파일은 접근이 통제된 원격 저장소에 두고, 저장·전송 시 암호화, 동시 수정 잠금(State Locking), 버전 관리, 접근 감사를 적용. 버전 관리는 과거 상태의 비밀 값도 보존하므로 이력 접근과 보존 정책도 통제하고, 상태에 불필요한 비밀 값이 남지 않게 설계 | 상태 파일에는 자원 구조·속성과 자격 증명 같은 민감한 값이 들어갈 수 있고, 로컬 상태 파일은 평문으로 저장될 수 있음 |

- 도구 설치와 구성도 **기준선(Baseline)** 으로 정해 관리 단말·러너 이미지에 넣는다. 사람마다 다르게 설치하면 어느 단말에 어떤 자격 증명이 남아 있는지 알 수 없다.

### 3.4 관리 평면 위협

| 위협 | 흐름 | 결과 | ATT&CK 연관 기법 (예) |
|------|------|------|------|
| 관리 자격 증명 탈취(Management Credential Theft) | 코드 저장소·설정 파일·파이프라인 로그에 남은 장기 키, 콘솔 피싱, 세션 토큰 탈취(Session Token Theft) | 공격자가 정상 관리자처럼 API 호출 | Valid Accounts(Cloud Accounts) — 탈취와 탈취한 계정의 악용은 구분 |
| 과도한 권한(Excessive Permissions) | 관리 역할과 자동화 신원에 광범위한 권한을 상시 부여 | 한 신원의 침해가 환경 전체로 번짐 | 공격 기법이라기보다 다른 기법을 가능하게 하는 조건 |
| 권한 상승 | 자기 정책 수정, 더 높은 권한의 역할 전환, 권한 있는 실행 역할을 붙인 자원 생성 | 낮은 권한에서 최고 권한으로 상승 | Account Manipulation(Additional Cloud Roles) |
| 탐지 회피(Defense Evasion) | 감사 로그·탐지 기능 끄기, 로그 보존 기간(Retention Period) 축소, 경보 규칙(Alert Rule) 삭제 | 이후 활동이 기록되지 않음 | Disable or Modify Cloud Log |
| 파괴·인질 | 백업·스냅숏 삭제, 키 삭제 예약(Scheduled Key Deletion), 자원 대량 삭제 후 금전 요구 | 복구 불가, 업무 중단 | Data Destruction, Inhibit System Recovery, Modify Cloud Compute Infrastructure — 세부 행위에 따라 다르며 키 삭제 예약에 대응하는 단일 공통 기법은 없음 |
| 자원 남용(Resource Abuse) | 대량 연산 자원 생성(암호화폐 채굴 등), 한도 상향 요청(Quota Increase Request) | 비용 폭증, 서비스 한도 고갈 | Resource Hijacking |
| 지속 거점 | 새 관리 사용자·접근 키 생성, 외부 계정·IdP·테넌트에 대한 신뢰 관계(Trust Relationship) 추가, 예약 작업·이벤트 트리거 등록 | 자격 증명을 바꿔도 접근이 남음 | Create Account(Cloud Account), Account Manipulation(Additional Cloud Credentials), Domain or Tenant Policy Modification, Scheduled Task/Job, Event Triggered Execution |
| 관리 도구 공급망 | 변조된 관리 도구·인프라 코드 모듈·플러그인, 파이프라인의 외부 작업, 관리 에이전트, 침해된 파이프라인 | 정상 배포 흐름 안에서 관리 권한 악용 | Supply Chain Compromise, Trusted Relationship |
| 사업자 관리 계층의 결함 | 사업자 관리 서비스의 취약점(Vulnerability)이나 내부자 | 고객 통제 밖에서 여러 고객에 영향 | 단일 기법이 아니라 공격 대상·취약점 범주 |

- ATT&CK 열은 이해를 돕는 예시다. 위협과 기법은 일대일로 대응하지 않고, 기법의 이름·분류는 ATT&CK 판에 따라 바뀌므로 탐지 규칙(Detection Rule)을 만들 때는 현행판을 확인한다.
- 이 위협들은 서로 이어진다. 장기 키 유출 → 권한 확인 → 로그 끄기 → 지속 거점 생성 → 데이터 유출 또는 파괴 순서가 흔하다. 클라우드 위협의 전체 지도와 대표 시나리오는 [Cloud Threats & Risks](cloud-threats-risks.md)에서 다룬다.

### 3.5 보호 원칙

| 원칙 | 내용 |
|------|------|
| 최고 권한 계정 보호 | 최고 권한 계정(예: 계정 소유자나 루트 사용자(Root User). 명칭과 관리 방식은 사업자마다 다름)은 일상 작업에 쓰지 않는다. 피싱 저항 MFA를 우선 적용하고(사업자가 지원하는 MFA에는 피싱 저항이 아닌 방식도 있다), 가능하면 프로그래밍 방식 접근 키를 만들지 않으며, 로그인·인증 수단 변경·민감한 관리 작업을 별도 감사하고 즉시 경보 → [PAM 3.3 클라우드 최고 권한 보호](../../security-fundamentals/access-control/pam.md#33-클라우드-최고-권한-보호) |
| 장기 키 제거 | 사람은 IdP 연동 로그인과 임시 자격 증명, 워크로드는 워크로드 신원을 쓴다. 남은 장기 키는 목록화해 회전·폐기 일정을 둔다 |
| 피싱 저항 인증 | 관리 콘솔과 명령줄 로그인에 피싱 저항 인증을 쓴다 → [Authentication Methods 2.3 피싱 저항성 (Phishing Resistance)](../../security-fundamentals/pki-identity/authentication-methods.md#23-피싱-저항성-phishing-resistance) |
| 최소 권한(Least Privilege)과 상시 특권 제거(Zero Standing Privileges) | 관리 권한은 필요한 범위·시간만 승인 후 부여(Just-in-Time)하고, 일상 계정과 관리 계정을 나눈다 |
| 조직 수준 상한 정책 | 상위 조직의 정책과 권한 상한 정책으로, 지원되는 범위에서 하위 계정·프로젝트·구독의 위험 작업(로그 끄기, 허용 지역 밖 자원 생성, 특정 보안 설정 변경)을 제한한다. 적용 범위와 예외(조직 관리 계정, 사업자가 쓰는 서비스 역할, 정책이 지원하지 않는 작업, 하위 수준의 재정의·예외, 기록만 하고 차단하지 않는 시험 모드)는 사업자·정책 유형마다 다르므로 우회 가능성과 예외 권한을 따로 검증한다. 조직 이탈·계정 이동은 별도 권한과 사업자별 통제를 검토한다 |
| 접근 조건 | 관리 API 호출을 관리 단말·기업 네트워크·사설 엔드포인트 같은 조건으로 제한할 수 있으면 제한한다. 신원 통제를 대신하지 않고 더한다 |
| 감사 로그 보호 | 모든 계정·지역의 관리 이벤트를 운영 계정과 분리된 보안 전용 계정·프로젝트나 별도 보안 영역(Security Zone)으로 중앙 수집한다. 저장소에는 최소 권한, 역할 분리, 변경 불가능한 보존(WORM:Write Once Read Many 등), 암호화, 접근 감사를 적용하고, 보존 기간·삭제 권한·법적 보존(Legal Hold)을 함께 정한다. 데이터 접근 로그는 서비스별 기본 설정을 확인해 필요한 범위를 켠다 → [Security Logging 3.7 무결성과 접근 통제](../../security-fundamentals/security-operations/security-logging.md#37-무결성과-접근-통제) |
| 변경 통제 | 운영 환경 변경은 인프라 코드와 검토를 거쳐 배포하고, 콘솔 직접 변경은 예외로 기록한다. 설정 차이를 감시해 승인되지 않은 변경을 찾는다 |
| 위험 작업 보호 | 백업·키·로그 삭제에 삭제 보호·지연 삭제·다중 승인(Multi-party Approval)을 건다. 백업은 별도 계정에 둔다 → [Resilience & Recovery 3.2 백업과 격리](../../security-fundamentals/security-architecture/resilience-recovery.md#32-백업과-격리) |
| 비상 접근(Break-glass Access) | IdP 장애에 대비한 비상 계정(Break-glass)을 소수로 두고, 사용 시 경보와 사후 검토 → [PAM 3.4 비상 계정 (Break-glass)](../../security-fundamentals/access-control/pam.md#34-비상-계정-break-glass) |
| 서드파티 연동 관리 | 외부 도구에 준 권한과 신뢰 관계를 목록화하고, 외부 신원 연동에는 연동 대상을 특정하는 조건을 건다 |

- 이 원칙들은 하나로 충분하지 않다. 인증이 뚫려도 상한 정책과 삭제 보호가 피해를 줄이고, 둘 다 뚫려도 별도 계정의 로그와 백업이 조사와 복구를 가능하게 한다 → [Defense in Depth](../../security-fundamentals/security-architecture/defense-in-depth.md)

### 3.6 관리 평면의 가용성

관리 평면이 장애를 일으키면 **새 자원 생성·설정 변경·확장 같은 관리 작업이 멈출 수 있다.** 이미 실행 중인 데이터 평면은 관리 기능과의 런타임 의존(Runtime Dependency)이 분리되어 있으면 계속 동작하도록 설계할 수 있지만, 모든 서비스가 이를 보장하지는 않는다. 데이터 평면의 요청 처리가 관리 쪽의 인증·정책 조회·라우팅·상태 조회 등에 의존하면 관리 평면 장애가 기존 서비스 요청에도 영향을 준다.

- 장애 시 복구 절차가 관리 API에 의존하는지 확인한다. 관리 API를 쓸 수 없을 때도 버틸 수 있도록 필요한 용량을 미리 확보하고, 장애 중에 새로 만들어야 하는 자원을 줄인다. 이런 장애 독립성 설계를 한 사업자는 정적 안정성(Static Stability)이라는 이름의 복원력 원칙으로 설명한다. 업계 공통으로 정의된 표준 용어는 아니다.
- 관리 콘솔·IdP·사업자 공통 신원 기능이 함께 멈추는 경우에 대비해 비상 접근 경로를 시험한다 → [Cloud Infrastructure Components 5.1 장애 영역](cloud-infrastructure-components.md#51-장애-영역)

### 3.7 프라이빗 클라우드와 자체 가상화 환경

자체 환경에서는 하이퍼바이저 관리 서버(Hypervisor Management Server)와 관리 인터페이스, 클라우드 관리 소프트웨어, 가상화·컨테이너 오케스트레이터가 관리 평면을 이룬다. 서버 하드웨어의 전원·원격 콘솔·펌웨어를 제어하는 대역 외 관리(Out-of-Band Management) 장치 BMC(Baseboard Management Controller)는 이들과 다른 계층이며, 별도의 고위험 관리 경로로 보호한다. 퍼블릭 클라우드에서 사업자가 하던 보호를 조직이 직접 한다.

| 대상 | 할 일 |
|------|------|
| 관리 서버·관리 소프트웨어 | 관리 전용 네트워크에 두고 업무망에서 직접 접근하지 않게 분리, 패치, 관리 계정의 강한 인증 → [Network Segmentation 3.5 관리망 분리](../../security-fundamentals/security-architecture/network-segmentation.md#35-관리망-분리) |
| 관리 계정 | 조직 디렉터리 연동, 개인별 계정(공용 관리자 계정(Shared Administrator Account) 금지), 역할 분리 |
| 관리 데이터 | 관리 서버의 설정·데이터베이스 백업과 복구 시험 |
| 감사 로그 | 관리 작업 감사 로그를 관리 시스템 밖에 보관 |
| 대역 외 관리 | BMC를 별도 접근 통제(Access Control)가 있는 관리망으로 분리, 계정·펌웨어 관리 → [Virtualization Security 3.7 하드웨어 감시](virtualization-security.md#37-하드웨어-감시) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 최고 권한 계정으로 일상 작업, 접근 키 보유 | 키 하나 유출로 조직 전체 장악 | 최고 권한 계정 잠금, 키 삭제, 사용 경보 |
| 장기 접근 키를 코드·설정 파일·파이프라인 변수(Pipeline Variable)에 둠 | 저장소·로그·단말 유출로 관리 권한 탈취 | IdP 로그인과 임시 자격 증명, 워크로드 신원 연동, 비밀 검사(Secret Scanning) |
| 콘솔에만 MFA, API 키는 그대로 | 공격자가 약한 쪽(API 키)으로 우회 | 모든 관리 경로에 같은 인증 강도(Authentication Strength) 적용 |
| 관리 역할에 광범위한 권한 상시 부여 | 한 계정 침해가 환경 전체로 번짐 | 최소 권한, Just-in-Time 승인, 관리 계정 분리 |
| 감사 로그를 같은 계정에 두고 누구나 끌 수 있음 | 공격자가 흔적 삭제 | 조직 수준 정책으로 끄기 금지, 별도 계정의 변경 불가능한 저장소 |
| 데이터 접근 이벤트를 켜지 않음 | 저장소 유출이 있었는지 확인 불가 | 중요 데이터 범위의 데이터 접근 로그 활성화 |
| 백업을 같은 계정·같은 권한으로 관리 | 관리 권한 탈취 시 원본과 백업 동시 삭제 | 별도 계정 백업, 삭제 보호·지연 삭제 |
| 콘솔에서 운영 설정을 직접 바꿈 | 변경 이력·검토 없음, 코드와 실제 설정의 차이 | 인프라 코드 배포, 직접 변경 예외 기록, 설정 차이 감시 |
| 인프라 코드 상태 파일을 공개 저장소·개인 단말에 둠 | 자원 구조와 비밀 값 노출 | 접근 통제(Access Control)된 원격 저장소, 암호화, 잠금 |
| 서드파티 연동 권한을 정리하지 않음 | 쓰지 않는 외부 도구가 관리 권한을 계속 보유 | 연동 목록·정기 검토, 외부 신원 연동 조건 |
| 예약 작업·자동화 신원을 검토하지 않음 | 공격자의 지속 거점이 남음 | 예약 작업·신뢰 관계 목록의 정기 검토와 변경 경보 |
| 복구 절차가 관리 API에 전적으로 의존 | 관리 평면 장애 때 복구 불가 | 사전 용량 확보, 비상 접근 경로 시험 |

### 4.1 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 배포 파이프라인이 관리 API로 웹 서비스를 배포한다. 파이프라인의 실행 신원이 관리 평면 권한의 대부분을 쥐므로 파이프라인 보안이 곧 관리 평면 보안이다 → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| 5G | 클라우드 네이티브 망 기능(NF:Network Function)은 오케스트레이터와 관리 시스템이 배포·확장·복구한다. 이 관리 계층이 침해되면 망 기능 설정과 배치가 바뀐다 → [5G Security](../../5g-security/README.md) |
| AI | 학습·서빙 플랫폼의 관리 API로 모델 저장소(Model Registry), 학습 데이터(Training Data) 접근 권한, 추론(Inference) 엔드포인트 공개 여부가 정해진다. 고가 가속기 자원은 자원 남용의 표적이 된다 → [AI Security](../../ai-security/README.md) |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 감시할 관리 이벤트

아래는 관리 평면 감사 로그에서 우선 경보를 걸 만한 이벤트 유형이다. 이벤트 이름은 사업자마다 다르므로 유형으로 정리했다.

| 이벤트 유형 | 의미 |
|------------|------|
| 최고 권한 계정 로그인·키 사용 | 평소 쓰지 않아야 할 계정의 사용 |
| 감사 로그·탐지 기능의 중지·삭제·보존 기간 축소 | 탐지 회피 시도 |
| 새 관리 사용자·접근 키 생성, 외부 계정 신뢰 관계 추가 | 지속 거점 생성 |
| 정책 변경으로 자기 권한 확대, 권한 높은 역할 전환 | 권한 상승 |
| 저장소·스냅숏 공개 설정, 외부 계정과의 공유 | 데이터 유출 준비 |
| 백업·스냅숏 대량 삭제, 키 삭제 예약 | 파괴·인질 준비 |
| 평소 쓰지 않는 지역의 자원 생성, 자원 한도 상향 요청 | 자원 남용 |
| 네트워크 규칙에서 관리 포트(Management Port)를 전체 인터넷에 공개 | 공격 경로 개방 |
| 조직 수준 정책 변경, 계정의 조직 이탈 | 상위 통제 무력화 |

- 탐지 규칙(Detection Rule)의 설계와 공격 기법 대응은 [Cloud Security Operations](../cloud-security-operations/README.md)에서 다룬다.

### 5.2 계층별 책임과 확인 항목

| 항목 | 사업자 | 고객 | 고객의 증거 |
|------|-------|------|------------|
| 관리 API 기반 시설·가용성(Availability) | 운영·보호 | 사업자 보증 자료 확인 | 보증 보고서(Assurance Report) 검토 기록 |
| 관리 신원·정책 기능 | 기능 제공 | 신원 구성, 정책 설계, 최고 권한 계정 보호 | 계정·역할·정책 목록, MFA 적용 현황 |
| 감사 로그 | 기록 기능 제공 | 기록 범위 활성화, 별도 보관, 보존·분석 | 로그 설정, 보관 저장소 정책 |
| 조직 수준 정책 | 기능 제공 | 상한 정책 설계와 적용 | 정책 목록과 적용 범위 |
| 관리 도구·파이프라인 | — | 설치·구성·자격 증명 관리 | 도구 기준선, 장기 키 목록, 파이프라인 신원 설정 |
| 서드파티 연동 | — | 연동 승인·권한·검토 | 연동 목록, 검토 기록 |
| 사업자 내부 관리 접근 | 내부 운영자 접근 통제·기록 | 사업자 통제 확인, 제공되는 경우 사업자 접근 승인·기록 기능 사용 | 보증 보고서, 사업자 접근 기록 |

- 사업자 내부 운영자의 고객 데이터 접근에 대해 고객 승인 절차나 접근 기록을 제공하는 기능이 있을 수 있다. 제공 여부, 적용 서비스, 접근 유형, 승인 예외(서비스 운영·보안 사고(Security Incident) 대응(Incident Response)·법적 의무 등), 로그의 상세 수준은 사업자·서비스·계약 조건에 따라 다르며, 이런 기능이 모든 내부 접근을 고객이 승인하거나 볼 수 있다는 보장은 아니다.

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-210* | 클라우드 시스템의 접근 통제(Access Control) 일반 지침. 서비스 모델별 접근 통제 고려사항 |
| *NIST SP 800-53 Rev. 5* | 계정 관리(Account Management), 최소 권한, 감사 기록(Audit Log), 구성 관리(Configuration Management) 통제 → [Control Frameworks 3.3 NIST SP 800-53 Rev. 5](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#33-nist-sp-800-53-rev-5) |
| *ISO/IEC 27017* | 클라우드 서비스 고객과 사업자에게 적용되는 정보보안 통제와 구현 지침. 관리자 운영(Administrator's Operational Security), 서비스 운영과 감시 관련 고려사항을 포함한다. 관리 평면의 기술 요구를 독립 영역으로 규정하는 표준은 아니다 |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 관리 평면을 클라우드 보안의 핵심 영역으로 다루는 관점 |
| CSA CCM 4.1 | 신원·접근, 로깅·감시(Logging and Monitoring), 변경 관리(Change Management) 영역의 통제와 책임 안내 |

## 관련 문서

- 이전: [Virtualization Security](virtualization-security.md)
- 다음: [Cloud Threats & Risks](cloud-threats-risks.md)
- 특권 접근 일반: [PAM](../../security-fundamentals/access-control/pam.md)
- 클라우드 인가 적용: [Access Control in Practice 3.3 클라우드](../../security-fundamentals/access-control/access-control-in-practice.md#33-클라우드)
- 파이프라인 보안: [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md)
- 로드맵: [Cloud Security Fundamentals](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-210* | 클라우드 접근 통제 |
| *NIST SP 800-53 Rev. 5* | 계정·권한·감사·구성 관리 통제 |
| *ISO/IEC 27017* | 관리자 운영 보안, 클라우드 서비스 감시 (유료 표준이라 공개 요약 수준) |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 관리 평면 보안 관점 |
| CSA CCM 4.1 | 통제 영역과 책임 안내 |

- 구성요소 표, 위협 표, 보호 원칙 표, 감시 이벤트 표, 책임 표는 위 자료와 일반적인 사업자 구조를 바탕으로 이 지식베이스가 재구성한 해설이다. 기능 이름과 세부 동작은 사업자마다 다르다.
