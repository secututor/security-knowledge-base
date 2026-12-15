# CI/CD Pipeline Security

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, CISA=미국 사이버보안·인프라보안청, NSA=미국 국가안보국

## 1. 개요 (What)

CI/CD(Continuous Integration/Continuous Delivery) 파이프라인 보안은 **코드를 빌드·테스트·배포하는 자동화 체계 자체를 공격으로부터 지키는 일**이다.
파이프라인은 소스 코드를 읽고, 비밀 정보를 쓰고, 산출물(Artifact)에 서명하고, 운영 환경에 배포한다. 개발 조직에서 가장 넓은 권한을 가진 시스템인 경우가 많다. 그래서 파이프라인을 장악하면 코드 리뷰도, 보안 테스트도, 서명도 우회해 운영 환경까지 바로 들어갈 수 있다.

공장에 비유하면 생산 라인이다. 원자재 검사와 완제품 검사를 아무리 잘해도, 누군가 생산 라인 설정을 몰래 바꾸면 검사를 통과한 것처럼 보이는 불량품이 출하된다. 생산 라인 자체에 출입 통제와 변경 기록이 필요하다.

이 문서는 네 가지를 다룬다.
- 파이프라인의 공격 표면(Attack Surface)은 무엇인가 ([3.1 파이프라인의 공격 표면](#31-파이프라인의-공격-표면))
- 비밀 정보와 실행 권한을 어떻게 다루는가 ([3.3 비밀 정보와 실행 권한](#33-비밀-정보와-실행-권한))
- 보안 게이트(Security Gate)를 어떻게 우회할 수 없게 배치하는가 ([3.5 보안 게이트의 배치와 강제](#35-보안-게이트의-배치와-강제))
- IaC(Infrastructure as Code)를 어떻게 검사하는가 ([3.6 IaC 검사](#36-iac-검사))

어떤 검사를 어느 단계에 둘지는 [Security Testing 3.7 파이프라인 배치](security-testing.md#37-파이프라인-배치), 차단 기준과 예외는 [Secure Development Fundamentals 3.5 보안 게이트와 예외](secure-development-fundamentals.md#35-보안-게이트와-예외), SBOM(Software Bill of Materials)·출처 증명(Provenance)·서명의 원리는 [Software Supply Chain Security](software-supply-chain.md)에 있다. 이 문서는 그것들을 **파이프라인 안에서 실제로 구현하고 지키는 방법**을 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 파이프라인이 노려지는 이유

- **권한이 모여 있다.** 저장소 쓰기, 패키지 게시, 클라우드 배포, 서명 키 사용 권한이 한곳에 있다.
- **코드가 곧 설정이다.** 파이프라인 정의 파일이 저장소 안에 있어, 저장소에 코드를 올릴 수 있으면 파이프라인 동작도 바꿀 수 있다.
- **외부 코드를 많이 실행한다.** 공유 작업(Action·Plugin·Orb 등), 빌드 도구, 의존성 설치 스크립트가 파이프라인 안에서 실행된다.
- **사람의 눈이 적다.** 자동으로 돌아가므로 이상 동작을 알아채기 어렵고, 로그를 보는 사람이 드물다.

### 2.2 핵심 원리

| 원리 | 파이프라인에서의 의미 |
|------|----------------------|
| 최소 권한(Least Privilege) | 작업(Job)마다 필요한 권한만, 필요한 동안만 |
| 신뢰 경계(Trust Boundary) 분리 | 신뢰할 수 없는 코드(외부 기여 PR(Pull Request))를 실행하는 작업과 비밀·배포 권한이 있는 작업을 분리 |
| 변경 통제(Change Control) | 파이프라인 정의, 보호 브랜치(Protected Branch), 배포 승인 규칙의 변경은 리뷰와 기록 |
| 단기 자격 증명(Short-lived Credential) | 장기 키 대신 실행마다 발급되는 단기 토큰(Short-lived Token) |
| 무결성(Integrity) 검증 | 빌드 산출물은 서명·출처 증명을 남기고 배포 전에 검증 |
| 가시성 | 누가 언제 무엇을 실행·변경·배포했는지 기록 |

## 3. 상세 (Details)

### 3.1 파이프라인의 공격 표면

OWASP Top 10 CI/CD Security Risks는 파이프라인 위험을 다음 열 가지로 정리한다(순서대로).

| 위험 | 내용 |
|------|------|
| Insufficient Flow Control Mechanisms | 리뷰·승인 같은 통제가 부족해 코드나 산출물이 검증 없이 다음 단계·운영까지 흘러갈 수 있음 |
| Inadequate Identity and Access Management | 파이프라인 관련 시스템의 사람·자동화 계정과 권한 관리 부실(과다 권한, 방치 계정, 공유 계정) |
| Dependency Chain Abuse | 의존성을 가져오는 방식의 허점(Dependency Confusion, Typosquatting 등) |
| Poisoned Pipeline Execution (PPE) | 파이프라인 정의나 그것이 참조하는 파일을 바꿔 빌드 과정에서 악성 명령을 실행 |
| Insufficient PBAC (Pipeline-Based Access Controls) | 파이프라인과 각 단계가 필요 이상의 자원·비밀에 접근해, 한 단계가 장악되면 다른 시스템으로 확산 가능 |
| Insufficient Credential Hygiene | 비밀 정보의 노출·과다 범위·장기 사용 |
| Insecure System Configuration | CI/CD 시스템·러너의 보안 설정 미흡 |
| Ungoverned Usage of 3rd Party Services | 통제 없이 연결된 외부 서비스·앱 |
| Improper Artifact Integrity Validation | 코드·산출물의 무결성과 출처를 검증하지 않아 변조되어도 확인하지 못함 |
| Insufficient Logging and Visibility | 파이프라인 활동을 기록·탐지하지 못함 |

**Poisoned Pipeline Execution의 흐름**

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 공격자
    participant R as 소스 저장소
    participant CI as CI 러너
    participant X as 공격자 서버
    A->>R: 빌드 스크립트를 바꾼 PR 제출
    R->>CI: PR 이벤트로 파이프라인 실행
    CI->>CI: 바뀐 스크립트 실행, 비밀 정보 읽기
    CI->>X: 비밀 정보 전송
    Note over A,X: 리뷰·병합 전에 비밀 탈취
```

텍스트 설명: 공격자가 빌드 스크립트나 파이프라인 정의를 바꾼 PR을 올리면, PR 이벤트로 파이프라인이 자동 실행된다.
그 작업에 비밀 정보가 주어져 있으면 바뀐 스크립트가 비밀을 읽어 외부로 보낸다. 코드가 리뷰·병합되기 전에 피해가 생긴다는 점이 핵심이다.

대응은 [3.4 러너와 실행 환경](#34-러너와-실행-환경)의 신뢰 경계 분리와 [3.3 비밀 정보와 실행 권한](#33-비밀-정보와-실행-권한)의 비밀 범위 제한이다.

### 3.2 소스와 파이프라인 정의의 보호

| 대상 | 통제 |
|------|------|
| 보호 브랜치 | 직접 푸시 금지, 필수 리뷰, 필수 상태 검사(Required Status Check) 통과 후에만 병합 |
| 파이프라인 정의 파일 | 변경 시 지정된 소유자의 리뷰 필수(코드 소유자 규칙), 변경 이력 감시 |
| 리뷰 규칙 자체 | 브랜치 보호·리뷰 규칙을 바꿀 수 있는 관리자 권한을 최소화, 관리자도 규칙을 우회하지 못하게 설정 |
| 계정 | SCM(Source Code Management) 계정에 MFA(Multi-Factor Authentication), 퇴사·역할 변경 시 즉시 회수, 공유 계정 금지 |
| 외부 연동 앱 | 저장소에 연결된 앱·토큰의 권한과 사용 여부를 정기 검토 |

- 자기가 올린 변경을 자기가 승인할 수 없게 한다. 리뷰어가 1명이면 그 1명의 계정이 탈취될 때 통제가 사라진다. 중요한 저장소는 두 명 이상의 승인을 요구한다.

### 3.3 비밀 정보와 실행 권한

| 원칙 | 내용 |
|------|------|
| 장기 키 대신 단기 토큰 | 클라우드 배포에는 저장된 장기 접근 키 대신, 배포 작업이 요청한 OIDC(OpenID Connect) 신원 토큰을 클라우드의 단기 자격 증명으로 교환하는 연동을 쓴다. 토큰은 자동으로 주어지지 않고 작업에 토큰 요청 권한을 명시해야 한다(GitHub Actions는 `id-token: write`). 이 방식을 흔히 Workload Identity Federation 또는 OIDC 기반 연합이라 부르며 사업자별 공식 명칭은 다르다 → [Workload Identity](../pki-identity/workload-identity.md) |
| 신뢰 조건을 좁게 | 클라우드 쪽 신뢰 정책(Trust Policy)에서 토큰의 대상(aud)과 주체(sub) 등을 검증하고, 저장소·브랜치·환경 조건을 구체적으로 건다. 조건이 넓으면 다른 저장소·브랜치의 실행도 같은 권한을 얻는다 |
| 작업별 권한 | 작업마다 저장소 토큰의 권한을 필요한 만큼(예: 읽기 전용)으로 줄인다 |
| 환경별 비밀 | 운영 배포 비밀은 운영 환경에만 두고, 승인 규칙이 있는 배포 작업에서만 접근 |
| 신뢰할 수 없는 코드에 비밀 주지 않기 | 외부 포크(Fork)의 PR로 실행되는 작업에는 비밀을 주지 않고 저장소 토큰을 읽기 전용으로 둔다. GitHub Actions의 일반 PR 이벤트는 외부 포크에 대해 기본으로 이렇게 동작한다 |
| 로그 마스킹은 보조 수단 | 로그의 비밀 마스킹은 대개 문자열 일치에 의존해, 인코딩·변환·부분 출력·구조화된 데이터 안의 값은 가려지지 않을 수 있다. 비밀을 출력하지 않는 것이 기본이고, 작업 중 변환하거나 새로 만든 비밀 값은 따로 마스킹 등록한다 |
| 노출 시 폐기 | 비밀이 로그·산출물에 남았으면 지우는 것으로 끝내지 않고 폐기·재발급한다 |

- 비밀 정보를 코드에 넣지 않는 원칙은 [Secure Coding 3.5 비밀 정보 취급](secure-coding.md#35-비밀-정보-취급)에 있다. 여기서는 파이프라인이 비밀을 **받는 방식과 범위**를 다룬다.

### 3.4 러너와 실행 환경

러너(Runner·Agent)는 파이프라인 작업을 실제로 실행하는 기계다.

| 통제 | 내용 |
|------|------|
| 일회성 러너(Ephemeral Runner) | 작업마다 새 환경을 만들고 끝나면 폐기한다. 이전 작업이 남긴 파일·프로세스·캐시가 다음 작업에 영향을 주지 못하게 한다 |
| 신뢰 수준별 분리 | 외부 기여 코드를 실행하는 러너와 운영 배포 러너를 분리한다. 공개 저장소에 자체 운영(Self-hosted) 러너를 연결하는 것은 피한다. 외부인의 PR이 그 기계에서 코드를 실행할 수 있고, 러너가 재사용되면 침해가 지속되며 남은 파일·자격 증명이 노출될 수 있다 |
| 네트워크 제한 | 러너의 외부 통신을 필요한 대상으로 제한해 비밀 유출 경로를 줄인다. 내부망 접근도 필요한 범위만 |
| 러너 권한 | 러너가 실행되는 계정·클라우드 역할을 최소화한다. 러너 기계의 클라우드 메타데이터 권한도 확인한다 |
| 캐시 | 신뢰 수준이 다른 작업끼리 빌드 캐시를 공유하지 않는다. 오염된 캐시(Poisoned Cache)가 다른 빌드에 들어갈 수 있다 |

- GitHub Actions의 `pull_request_target` 트리거는 기본 브랜치의 신뢰된 워크플로를 실행하며, 저장소 비밀과 쓰기 권한 토큰을 쓸 수 있다. 트리거 자체가 취약한 것은 아니다. 위험한 것은 이 맥락에서 외부 PR의 코드를 체크아웃한 뒤 그 스크립트·Makefile·테스트 코드를 **실행**하는 것이다. GitHub는 이를 pwn request라고 부르며, 위의 Poisoned Pipeline Execution이 그대로 성립한다.

### 3.5 보안 게이트의 배치와 강제

게이트는 **파이프라인을 수정할 수 있는 사람이 끌 수 없어야** 의미가 있다.

| 통제 | 내용 |
|------|------|
| 필수 상태 검사 | 보안 검사를 보호 브랜치(또는 규칙 집합) 병합의 필수 조건으로 저장소 설정에 둔다. 파이프라인 파일 안에서만 정의하면 파일을 고쳐 지우거나 조건을 바꿔 건너뛸 수 있다. 필수 검사만으로 충분하지는 않다. 워크플로 파일 변경에 코드 소유자 리뷰를 요구하고, 관리자·우회 권한과 검사가 건너뛰어진(skipped) 상태를 통과로 보는 조건도 함께 통제한다 |
| 중앙 관리 템플릿 | 보안 검사 단계를 중앙에서 관리하는 공통 템플릿으로 제공하고, 팀 파이프라인이 이를 포함하도록 강제한다 |
| 배포 승인 | 운영 배포는 지정된 승인자의 승인 후에만 진행(환경 보호 규칙) |
| 배포 시점 재검증 | 배포 단계에서 산출물 서명·출처 증명·필수 검사 결과를 다시 확인한다. 빌드 단계의 통과 기록만 믿지 않는다 |
| 예외의 기록 | 게이트를 건너뛴 배포는 사유·승인자·만료를 남기고 사후 검토한다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    M["병합<br>리뷰·필수 검사"] --> B["빌드<br>SBOM·서명·출처 증명"]
    B --> S["산출물 저장소"]
    S --> A["배포 승인"]
    A --> V["배포 시 검증<br>서명·출처·검사 결과"]
    V --> P["운영"]
```

텍스트 설명: 리뷰와 필수 검사를 통과해야 병합되고, 빌드 단계에서 SBOM·서명·출처 증명을 만들어 산출물 저장소(Artifact Repository)에 올린다.
운영 배포는 승인을 거친 뒤, 배포 단계에서 서명·출처 증명·검사 결과를 다시 확인하고 통과한 산출물만 운영에 들어간다.

- Kubernetes 환경에서는 Admission Controller(Validating Admission Policy, 또는 OPA(Open Policy Agent) Gatekeeper·Kyverno 같은 외부 정책 엔진(Policy Engine)의 Admission Webhook)로 리소스 생성·변경 시점에 이미지 출처·서명·보안 설정을 검증하고 위반 요청을 거부할 수 있다 → [Cloud Native](../../cloud-security/cloud-native/README.md).

### 3.6 IaC 검사

IaC는 서버·네트워크·권한 같은 인프라를 코드(Terraform, Kubernetes 매니페스트, Helm 차트, 클라우드 템플릿 등)로 정의한 것이다. 코드이므로 배포 전에 검사할 수 있다.

| 검사 | 찾는 것 |
|------|---------|
| 설정 검사 | 공개된 저장소, 암호화 꺼짐, 0.0.0.0/0으로 열린 관리 포트, 과다 권한 역할, 특권 컨테이너(Privileged Container) |
| 정책 코드(Policy as Code) | 조직 정책을 코드로 표현해 자동 판정(예: OPA 기반 정책) |
| 비밀 검사 | IaC 파일·변수 파일에 들어간 비밀 |
| 상태 파일(State File) 보호 | IaC 도구의 상태 파일(예: Terraform state)에는 자원 정보와 비밀번호·API(Application Programming Interface) 토큰 같은 비밀이 평문으로 남을 수 있다. 출력을 가리는 `sensitive` 설정은 상태 파일에서 값을 없애지 않는다. 암호화·접근 통제·감사 로그가 있는 원격 상태 저장소에 두고, 저장소에 커밋하지 않는다 |
| 드리프트(Drift) 탐지 | 코드와 실제 인프라의 차이(누군가 콘솔에서 직접 바꾼 설정)를 찾는다 |
| 컨테이너 이미지 | 기본 이미지의 취약 구성요소, 이미지 안의 비밀, 불필요한 패키지 |

- IaC 검사는 PR 단계에 두어 개발자가 바로 고치게 하고, 같은 정책을 운영 중인 클라우드 설정 점검(CSPM:Cloud Security Posture Management)에도 쓰면 기준이 하나로 맞는다 → [Cloud Posture & Compliance](../../cloud-security/posture-compliance/README.md).
- 클라우드 설정의 세부 기준은 Cloud 영역에서 다룬다. 여기서는 파이프라인 안의 검사 배치만 다룬다.

### 3.7 외부 작업과 도구

| 통제 | 내용 |
|------|------|
| 버전 고정 | 공유 작업·플러그인은 바뀔 수 있는 태그·브랜치 대신 전체 길이 커밋 해시(SHA:Secure Hash Algorithm 값)로 고정한다. 태그는 관리자 계정이 탈취되면 악성 버전을 가리키게 바뀔 수 있다. 플랫폼이 워크플로 의존성 잠금 파일을 지원하면 간접 의존까지 고정할 수 있어 더 강하다 |
| 허용 목록(Allowlist) | 조직이 검토한 작업·플러그인만 쓰도록 제한한다 |
| 갱신 | 고정한 버전은 자동 업데이트 PR로 갱신하고 리뷰한다 |
| 권한 확인 | 외부 작업에 넘기는 토큰·비밀의 범위를 확인한다 |

### 3.8 로깅과 감사

- 파이프라인 정의·보호 규칙·비밀·러너 설정의 변경, 실행 기록(누가·무엇을·어느 커밋으로), 배포 기록(무엇이·언제·어디에), 승인 기록을 남긴다.
- 로그는 CI/CD 시스템 밖의 중앙 로그 저장소로 보내 파이프라인 관리자도 지울 수 없게 한다.
- 탐지 예: 보호 규칙 변경, 평소와 다른 시간·주체의 운영 배포, 러너에서 낯선 외부 주소로의 통신, 비밀 접근 급증 → [Security Operations](../security-operations/README.md).

### 3.9 어디에 쓰이는가

| 영역 | 파이프라인 보안 적용 |
|------|---------------------|
| Web·SaaS(Software as a Service) | 외부 기여 PR과 배포 작업 분리, 운영 배포 승인, 패키지 게시 토큰 보호 |
| Cloud | OIDC 연동 단기 자격 증명, IaC 검사, 배포 시 이미지 서명 검증 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 네트워크 기능(Network Function) 소프트웨어의 빌드·배포 자동화에서 산출물 무결성과 배포 승인, 사업자 환경으로의 전달 경로 보호 → [5G Security](../../5g-security/README.md) |
| AI | 모델 학습·배포 파이프라인(MLOps:Machine Learning Operations)의 데이터·모델 산출물 무결성, 학습 환경의 비밀 정보 보호 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 외부 PR 작업에 비밀 제공 | Poisoned Pipeline Execution으로 비밀 탈취 | 신뢰할 수 없는 작업과 비밀 작업 분리 |
| 장기 클라우드 키를 CI 비밀로 저장 | 유출 시 장기간 악용 | OIDC 연동 단기 자격 증명 |
| 단기 토큰 신뢰 조건이 넓음 | 다른 저장소·브랜치가 운영 권한 획득 | 저장소·브랜치·환경 조건 고정 |
| 보안 검사를 파이프라인 파일에만 정의 | 파일 수정으로 검사 우회 | 저장소 설정의 필수 검사, 중앙 템플릿 |
| 관리자가 보호 규칙을 우회 가능 | 한 계정 탈취(Account Takeover)로 통제 소멸 | 관리자 포함 규칙 강제, 관리자 최소화 |
| 공개 저장소에 자체 러너 연결 | 외부인이 내부 기계에서 코드 실행 | 공개 저장소는 일회성 호스팅 러너 |
| 러너 재사용·캐시 공유 | 이전 작업의 흔적·오염 캐시 | 일회성 러너, 신뢰 수준별 캐시 분리 |
| 외부 작업을 태그로 참조 | 태그 변조로 악성 코드 실행 | 커밋 해시 고정, 허용 목록 |
| 빌드 통과 기록만 믿고 배포 | 바꿔치기된 산출물 배포 | 배포 시 서명·출처 재검증 |
| IaC 상태 파일을 저장소에 커밋 | 비밀·인프라 정보 노출 | 암호화된 원격 상태 저장소 |
| 파이프라인 로그를 CI 안에만 보관 | 침해 후 흔적 삭제 | 중앙 로그 저장소 |

점검 시 확인할 것: 보호 브랜치·필수 리뷰·필수 상태 검사 설정, 파이프라인 정의 파일의 변경 통제, 관리자 권한과 규칙 우회 가능성, 외부 PR 작업의 비밀·권한, 클라우드 자격 증명 방식(장기 키 여부)과 OIDC 신뢰 조건, 환경별 비밀 범위와 배포 승인, 러너 유형(일회성·자체 운영)과 네트워크 제한, 외부 작업의 버전 고정 방식, 배포 시 서명 검증, IaC 검사와 상태 파일 위치, 파이프라인 감사 로그의 보관 위치.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 관련 자료

| 자료 | 내용 |
|------|------|
| OWASP Top 10 CI/CD Security Risks | 파이프라인 위험 열 가지와 대응 |
| *NIST SP 800-204D* | 클라우드 네이티브 애플리케이션의 DevSecOps CI/CD 파이프라인에 소프트웨어 공급망 보안을 통합하는 전략 |
| NSA·CISA, *Defending Continuous Integration/Continuous Delivery (CI/CD) Environments* | CI/CD 환경의 위협과 공격 표면을 분석하고 보안 강화 권고를 담은 공동 CSI(Cybersecurity Information Sheet) |
| SLSA | 빌드 플랫폼 강화 수준 → [Software Supply Chain Security 3.5 SLSA](software-supply-chain.md#35-slsa) |
| *NIST SP 800-218* | 코드·산출물 보호(PS)와 안전한 개발 환경(PO) 실천 → [SSDF & Maturity Models](ssdf-maturity-models.md) |

### 5.2 Poisoned Pipeline Execution의 유형

OWASP는 PPE를 공격자가 무엇을 바꾸는가에 따라 나눈다.

| 유형 | 내용 |
|------|------|
| Direct PPE | 공격자가 파이프라인 정의 파일 자체를 바꾼다 |
| Indirect PPE | 정의 파일은 그대로 두고, 파이프라인이 실행하는 스크립트·빌드 파일·테스트 코드 등 참조 파일을 바꾼다 |
| Public PPE (3PE) | 공개 저장소에서 익명의 외부인이 PR을 올리는 것만으로 Direct·Indirect PPE가 가능한 상황. 별도의 변조 방식이라기보다 공격이 일어나는 상황을 구분한 것이다 |

- Indirect PPE는 정의 파일 변경 감시만으로는 막히지 않는다. 신뢰할 수 없는 코드를 실행하는 작업에는 비밀과 쓰기 권한을 주지 않는 것이 근본 대책이다.

### 5.3 점검 증거

| 영역 | 확인할 증거 |
|------|------------|
| 흐름 통제(Flow Control) | 보호 브랜치 설정 화면·설정 내보내기, 최근 병합의 리뷰 기록 |
| 신원·권한 | CI/CD·SCM 관리자 목록, 미사용 계정, 연결된 앱과 토큰 목록 |
| 자격 증명 | 저장된 비밀 목록과 범위, 마지막 교체 시점, OIDC 신뢰 정책 |
| 러너 | 러너 목록·유형·연결된 저장소, 네트워크 정책 |
| 산출물 무결성 | 서명·출처 증명 생성 단계, 배포 시 검증 정책과 거부 기록 |
| 로그 | 감사 로그 전송 설정, 보관 기간, 탐지 규칙(Detection Rule) |

## 관련 문서

- 이전: [Software Supply Chain Security](software-supply-chain.md)
- 다음: [Vulnerability Response](vulnerability-response.md)
- 검사 배치: [Security Testing 3.7 파이프라인 배치](security-testing.md#37-파이프라인-배치)
- 게이트와 예외: [Secure Development Fundamentals 3.5 보안 게이트와 예외](secure-development-fundamentals.md#35-보안-게이트와-예외)
- 파이프라인 신원: [Workload Identity](../pki-identity/workload-identity.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10 CI/CD Security Risks | 위험 열 가지, PPE 유형 |
| *NIST SP 800-204D* | DevSecOps 파이프라인 공급망 보안 전략 |
| CISA·NSA, *Defending Continuous Integration/Continuous Delivery (CI/CD) Environments* | CI/CD 환경 방어 권고 |
| GitHub Actions 보안 문서(Secure use reference, pull_request_target 안전 사용, OpenID Connect) | 트리거 위험, 비밀 마스킹, 커밋 해시 고정, OIDC 연동 예 |
| HashiCorp Terraform 문서(State, 민감 데이터 관리) | 상태 파일의 비밀 |
| Kubernetes 문서(Admission Control, Validating Admission Policy) | 배포 시 정책 검증 |
