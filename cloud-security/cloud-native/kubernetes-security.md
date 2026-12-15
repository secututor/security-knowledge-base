# Kubernetes Security

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안청, CIS=Center for Internet Security, CNCF=Cloud Native Computing Foundation, MITRE=미국 비영리 연구기관

Kubernetes 클러스터를 **누가 어떤 경로로 조작할 수 있고, 어떤 워크로드가 어떤 설정으로 배치될 수 있으며, 워크로드끼리 무엇을 주고받고, 그 모든 일이 어떻게 기록되는가**를 다루는 문서다.
Kubernetes는 컨테이너를 배치·확장·복구하는 오케스트레이터다. 클러스터의 모든 변경은 API 서버를 거치므로, API 서버에 대한 권한이 곧 클러스터 안의 워크로드·비밀·네트워크를 바꾸는 권한이다. 컨테이너 하나의 격리는 [Container Security](container-security.md)에서 다뤘고, 이 문서는 그 컨테이너들을 움직이는 클러스터 수준의 통제를 다룬다.
이 문서는 Kubernetes 프로젝트 자체의 개념을 기준으로 쓴다. 관리형 Kubernetes 서비스는 같은 API를 제공하더라도 인증 연동·노드 관리·기본 설정이 서비스마다 다르다.

## 1. 개요 (What)

Kubernetes 보안은 **API 서버로 들어오는 요청(사람·워크로드·구성요소)을 인증·인가(Authorization)·검사하고, 배치된 워크로드의 권한·통신·비밀을 제한하며, 제어 평면(Control Plane)과 노드를 보호하는 일**이다.

공장의 관제실에 비유할 수 있다. 관제실(API 서버)에 들어오는 지시는 출입증 확인(인증), 권한 확인(인가), 작업 규정 검사(어드미션 제어(Admission Control))를 거쳐 장부(etcd)에 기록되고, 각 작업장(노드)의 반장(kubelet)이 장부를 보고 기계(컨테이너)를 돌린다. 관제실 출입증이 너무 넓게 퍼져 있거나 장부가 잠겨 있지 않으면 공장 전체가 위험하다.

| 질문 | 절 |
|------|:---:|
| 클러스터는 무엇으로 이루어지는가? | [2.1](#21-클러스터-구성요소) |
| 요청은 어떤 단계를 거치는가? | [2.2](#22-요청-처리-단계) |
| 관리형 Kubernetes의 권한은 어떻게 나뉘는가? | [2.3](#23-관리형-kubernetes의-두-관리-영역) |
| API 서버는 어떻게 보호하는가? | [3.1](#31-api-서버-접근과-인증) |
| 누구에게 어떤 권한을 주는가? | [3.2](#32-클러스터-rbac) |
| 워크로드의 신원(Identity)은 어떻게 다루는가? | [3.3](#33-서비스-계정과-클라우드-iam-연결) |
| 위험한 워크로드 설정은 어떻게 막는가? | [3.4](#34-어드미션-제어와-pod-보안-기준) |
| Pod 사이 통신은 어떻게 제한하는가? | [3.5](#35-네트워크-정책) |
| Secret은 어떻게 보호하는가? | [3.6](#36-secret-보호) |
| 노드는 어떻게 보호하는가? | [3.7](#37-노드-보안) |
| 무엇을 기록하고 탐지하는가? | [3.8](#38-감사-로그와-클러스터-단위-탐지) |
| 네임스페이스로 팀·고객을 나눌 수 있는가? | [3.9](#39-네임스페이스와-멀티-테넌시) |

- 서비스 계정 토큰의 원리는 [Workload Identity 3.2 Kubernetes Service Account](../../security-fundamentals/pki-identity/workload-identity.md#32-kubernetes-service-account)에, RBAC(Role-Based Access Control) 모델 일반은 [RBAC](../../security-fundamentals/access-control/rbac.md)에, 클라우드 계정의 신원과 정책은 [Identity & Access Management](../iam/README.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 클러스터 구성요소

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자·파이프라인"] --> API["API 서버"]
    API --> E["etcd<br>클러스터 상태"]
    SC["스케줄러·컨트롤러"] --> API
    K["노드의 kubelet"] --> API
    K --> C["컨테이너 런타임<br>Pod"]
    P["Pod 안 워크로드"] --> API
```

텍스트 설명: 사용자·배포 파이프라인, 스케줄러와 컨트롤러, 각 노드의 kubelet, Pod 안의 워크로드는 모두 API 서버를 통해 클러스터 상태를 읽고 바꾼다. 일반적인 구성에서는 API 서버(와 승인된 백업 도구)만 etcd에 직접 접근하며, kubelet은 API 서버에서 받은 Pod 정의대로 컨테이너 런타임에 컨테이너를 실행시킨다. 그래서 API 서버의 인증·인가와 etcd 보호가 클러스터 보안의 중심이다.

| 구성요소 | 역할 | 침해되면 |
|----------|------|---------|
| API 서버 | 모든 요청의 인증·인가·어드미션 제어, 클러스터 상태 읽기·쓰기의 유일한 관문 | 클러스터 전체 조작 |
| etcd | API 서버가 관리하는 영속 클러스터 데이터 저장(Secret 포함). 실행 중 상태·로그·노드 로컬 파일은 etcd 밖에 있음 | Secret 등 API 자원 전체 노출·변조 |
| 스케줄러·컨트롤러 관리자(kube-controller-manager) | Pod 배치, 원하는 상태(Desired State) 유지 | 워크로드 배치 조작 |
| 클라우드 컨트롤러(cloud-controller-manager) | 부하 분산기(Load Balancer)·디스크·노드 같은 클라우드 자원 연동 | 그 구성요소가 가진 클라우드 자격 증명(Credential)의 권한 사용 |
| kubelet | 노드에서 Pod 실행, 노드·Pod 상태 보고 | 그 노드의 Pod와 Pod에 전달된 비밀 접근 |
| 컨테이너 런타임 | 컨테이너 실행 | 그 노드의 컨테이너 장악 → [Container Security 3.4 컨테이너 탈출](container-security.md#34-컨테이너-탈출) |
| 네트워크 플러그인(CNI:Network Plugin)·추가 구성요소(Add-ons) | Pod 네트워크, DNS(Domain Name System), 수집 에이전트 등 | 강한 권한으로 동작하는 경우가 많아 클러스터 범위 영향 |

### 2.2 요청 처리 단계

API 서버로 들어온 요청은 **인증 → 인가 → 어드미션 제어 → 저장** 순서로 처리된다.

| 단계 | 묻는 것 | 주된 수단 | 절 |
|------|--------|----------|:---:|
| 인증 (Authentication) | 누가 보냈는가? | 클라이언트 인증서, 서비스 계정 토큰, 외부 신원 공급자(IdP:Identity Provider) 연동 토큰, 인증 웹훅 | 3.1 |
| 인가 (Authorization) | 그 주체가 이 자원에 이 작업을 해도 되는가? | RBAC, 노드 인가(Node Authorization), 인가 웹훅 | 3.2 |
| 어드미션 제어 (Admission Control) | 이 요청의 내용(Pod 설정 등)이 정책에 맞는가? 기본값을 채워야 하는가? | 내장 어드미션 컨트롤러, Pod 보안 기준 적용, 정책 기반 검사, 변경·검증 웹훅(Mutating/Validating Admission Webhook) | 3.4 |
| 저장 | 상태를 etcd에 쓴다 | 저장 시 암호화(Encryption at Rest) 설정 | 3.6 |

- RBAC 인가는 주로 **주체·작업·대상 자원(Subject·Verb·Resource)**에 대한 권한을 판단하며, 생성하려는 객체의 보안 설정 검증은 어드미션 제어 같은 별도 통제가 맡는다. 그래서 Pod를 만들 권한이 있으면 어드미션 제어가 막지 않는 한 특권 Pod(Privileged Pod)도 만들 수 있다. 변경 단계(Mutating Admission Phase) 안의 여러 웹훅 실행 순서는 고정되어 있지 않다.
- 이 순서는 API 서버를 거치는 요청에만 적용된다. etcd에 직접 접근하면 인증·인가·어드미션 제어를 모두 건너뛰고 API 서버 감사 로그에도 남지 않는다. 노드의 운영체제·런타임 권한을 이미 얻은 공격자가 런타임을 직접 조작해 컨테이너를 실행하는 것도 이 경로를 우회한다.

### 2.3 관리형 Kubernetes의 두 관리 영역

관리형 Kubernetes에는 권한 영역이 두 개 있다.

| 영역 | 무엇을 하는가 | 권한 체계 |
|------|-------------|----------|
| 사업자 관리 API | 클러스터 생성·삭제, 노드 묶음(Node Pool) 관리, 버전 업그레이드, 네트워크·로그·사업자 기능 설정, 클러스터 접속 정보(Cluster Credentials) 발급 | 클라우드 IAM(Identity and Access Management) |
| Kubernetes API | 네임스페이스·Pod·배포·서비스·Secret·역할과 역할 연결(RoleBinding/ClusterRoleBinding) 같은 클러스터 내부 자원 관리 | Kubernetes 인증과 RBAC |

- 두 영역은 따로 통제한다. 클라우드 계정에서 클러스터 관리 권한이 있다고 클러스터 내부 자원을 모두 조작할 수 있다고 가정하지 않고, 클러스터 내부의 최고 권한을 얻었다고 사업자 계정의 클러스터 삭제나 네트워크 변경 권한을 얻는 것도 아니다.
- 다만 관리형 Kubernetes는 클라우드 IAM과 Kubernetes 인증·인가를 연계하므로 두 영역이 연결된다. 연계 방식은 클라우드 IAM 신원을 Kubernetes 사용자·그룹으로 대응시키는 방식과, 클러스터 인가 자체를 클라우드 IAM 정책으로 판단하는 방식 등이 있다. 클러스터 생성자의 초기 관리자 권한(자동 부여 여부를 선택할 수 있는 서비스도 있음), 신원 대응 규칙, 인가 연계 방식은 서비스와 클러스터 설정마다 다르므로 직접 확인한다.
- 그 연동 설정 자체를 바꿀 수 있는 클라우드 IAM 권한은 클러스터 관리자 권한과 같은 무게로 다룬다 → [Cloud IAM Fundamentals](../iam/cloud-iam-fundamentals.md)

## 3. 상세 (Details)

### 3.1 API 서버 접근과 인증

| 통제 | 내용 |
|------|------|
| 엔드포인트 노출 | API 서버를 사설 네트워크로만 열거나, 공개해야 하면 출발지 허용 목록(Allowlist)으로 제한. 네트워크 제한은 인증·인가를 대신하지 않음 |
| 익명 요청(Anonymous Request) | 익명 요청을 허용하지 않거나, 허용해야 하는 경로를 최소화하고 익명 주체에 권한을 주지 않음 |
| 사람의 인증 | 외부 신원 공급자(조직 IdP) 연동으로 짧은 수명의 토큰과 MFA(Multi-Factor Authentication)를 쓰게 함 → [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md) |
| 클라이언트 인증서 | Kubernetes 클라이언트 인증서 인증은 개별 인증서 폐기(Certificate Revocation)를 지원하지 않아 유출된 인증서는 만료까지 쓰일 수 있고, 폐기하려면 발급 CA(Certificate Authority) 교체가 필요할 수 있으므로 사람에게 쓰지 않고, 구성요소용 인증서는 수명과 갱신을 관리 |
| 최고 권한 그룹(system:masters Group) | 인가를 우회하는 내장 최고 권한 그룹이 있다. 이 그룹 구성원의 권한은 역할 연결을 지우거나 줄여도 회수되지 않으므로, 어떤 인증 수단(인증서·외부 인증)이 이 그룹을 부여하는지 확인하고 일상 사용을 금지하고 비상용으로만 보관 |
| 접속 정보 파일(kubeconfig File) | 클러스터 접속 정보 파일(자격 증명 포함)을 저장소·이미지·공유 폴더에 두지 않음 |
| 버전 | Kubernetes와 구성요소의 지원 기간은 제한되어 있으므로 정기적으로 업그레이드 |

### 3.2 클러스터 RBAC

Kubernetes RBAC는 **역할(Role, ClusterRole)에 자원·작업을 적고, 역할 연결(RoleBinding, ClusterRoleBinding)로 사용자·그룹·서비스 계정에 준다.** 네임스페이스 범위와 클러스터 범위가 있으며, Kubernetes RBAC 자체에는 명시적 거부 규칙(Explicit Deny Rule)이 없고, 여러 역할 연결로 받은 허용이 합쳐진다(한 연결에서 허용된 작업은 다른 연결로 취소되지 않음).

| 위험한 권한 (예) | 왜 위험한가 |
|------------------|------------|
| 클러스터 관리자 역할 연결 | 클러스터 전체 조작 |
| Secret 읽기·목록·감시(get/list/watch) | 목록·감시 응답에도 Secret 데이터가 포함되므로 이름만 보는 권한이 아님 |
| Pod·워크로드 생성 | 직접 읽기 권한은 아니지만, 같은 네임스페이스의 Secret을 볼륨·환경 변수로 붙이거나 더 강한 서비스 계정을 지정해 간접 사용 가능. 어드미션 제어가 없으면 특권 Pod 생성. 실제 악용 가능성(Exploitability)은 네임스페이스의 다른 제한에 따라 다름 |
| Pod 안 명령 실행·포트 연결(exec/port-forward) | 실행 중인 컨테이너 안에서 명령 실행, 내부 서비스 접근 |
| 역할 연결 권한(Bind Verb)·권한 상승(Privilege Escalation) 권한 | 자신이 갖지 않은 권한을 담은 역할을 만들거나 연결 |
| 가장(Impersonate) 권한 | 다른 사용자·그룹·서비스 계정으로 행동 |
| 서비스 계정 토큰 발급(TokenRequest) | 다른 서비스 계정의 토큰을 받아 그 권한 사용 |
| 노드 프록시(nodes/proxy) | 읽기 권한이라도 kubelet API를 통해 컨테이너 로그 조회·명령 실행에 닿을 수 있고, API 서버의 어드미션 제어와 감사 기록(Audit Log)을 우회할 수 있음 |
| 어드미션 웹훅·정책 변경 | 보안 검사를 끄거나 요청을 바꾸는 웹훅 등록 |
| 와일드카드(모든 자원·모든 작업) | 앞으로 추가될 자원까지 포함 |

- Kubernetes는 같은 범위에서 자신이 갖지 않은 권한을 담은 역할을 만들거나 고치는 것과, 그런 권한을 남에게 연결하는 것을 막는다. 권한 상승 권한(escalate)이나 역할 연결 권한(bind)을 별도로 받으면 이 보호가 우회되므로, 역할·역할 연결 자원의 생성·수정·연결 권한은 일반 권한과 따로 관리한다.
- 사람에게는 개인 계정이 아니라 IdP 그룹 단위로 역할을 연결하고, 네임스페이스 범위 역할을 기본으로 한다. 클러스터 범위 권한과 위 표의 권한은 별도 검토 대상이다.
- 내장 기본 역할(Default Roles)과 추가 구성요소가 설치한 역할도 정기적으로 검토한다. 추가 구성요소는 넓은 클러스터 권한을 요구하는 경우가 있다.

### 3.3 서비스 계정과 클라우드 IAM 연결

| 통제 | 내용 |
|------|------|
| 워크로드별 서비스 계정 | 네임스페이스마다 생기는 기본 서비스 계정을 쓰지 않고, 워크로드마다 서비스 계정을 만들어 필요한 권한만 연결 |
| 토큰 자동 탑재(Service Account Token Automount) | API 서버를 호출하지 않는 워크로드는 서비스 계정이나 Pod 설정에서 토큰 자동 탑재를 끔. API를 써야 하면 필요한 토큰만 따로 제공 |
| 토큰 수명 | 현행 Kubernetes의 기본 방식은 토큰 요청 API(TokenRequest API)로 대상(audience)과 만료가 있는 짧은 수명 토큰을 발급해 투영 볼륨(Projected Volume)으로 Pod에 넣고, kubelet이 만료 전에 갱신하는 것이다. 예전 판과 달리 만료 없는 토큰 Secret은 자동으로 만들어지지 않지만, 이전에 생긴 것이나 수동으로 만든 것은 남아 있을 수 있으므로 조사해 정리 → [Workload Identity 3.2 Kubernetes Service Account](../../security-fundamentals/pki-identity/workload-identity.md#32-kubernetes-service-account) |
| 클라우드 IAM 연결 | 서비스 계정 토큰을 클라우드 IAM의 워크로드 연합에 연결해, 노드의 서비스 신원(Service Identity) 대신 워크로드별 클라우드 권한을 줌. 신뢰 조건에 클러스터 발급자(Cluster OIDC Issuer)·네임스페이스·서비스 계정 이름을 모두 넣음 → [Workload Identity 3.4 Workload Identity Federation — 장기 키 없이 외부 워크로드 연결](../../security-fundamentals/pki-identity/workload-identity.md#34-workload-identity-federation--장기-키-없이-외부-워크로드-연결) |
| 노드 신원 | 워크로드가 노드의 서비스 신원을 쓰지 못하도록 Pod에서 메타데이터 서비스(Metadata Service) 접근을 제한하고, 노드 신원 권한은 노드 운영에 필요한 것만 |

- 워크로드별 클라우드 권한을 연결해도, Pod가 노드의 메타데이터 서비스에 닿아 노드 자격 증명을 받을 수 있는 구성이면 노드 신원의 권한을 쓸 수 있다. 워크로드 연결 기능이 메타데이터 요청을 가로채더라도 호스트 네트워크(hostNetwork)를 쓰는 Pod처럼 예외가 있을 수 있다. 메타데이터 접근 제한, 노드 신원 최소 권한(Least Privilege), 예외 경로 점검을 함께 적용한다 → [Cloud Federation & Workload Identity 3.6 실행 환경의 서비스 신원](../iam/cloud-federation-workload-identity.md#36-실행-환경의-서비스-신원)
- 연결 방식(토큰 교환(Token Exchange), 사업자 에이전트, 주석 기반 대응)과 신뢰 조건의 표현은 사업자마다 다르다.

### 3.4 어드미션 제어와 Pod 보안 기준

어드미션 제어는 **인가를 통과한 요청의 내용을 검사하고, 필요하면 기본값을 채우거나 거부한다.** 변경 단계가 먼저, 검증 단계(Validating Admission Phase)가 나중에 실행된다.

| 수단 | 내용 |
|------|------|
| Pod 보안 기준 적용 | Pod Security Standards는 정책 정의이고, 내장 어드미션 기능(Pod Security Admission)이 네임스페이스 라벨로 이를 적용한다. 강제(위반 거부)·감사(감사 이벤트에 기록하고 허용)·경고(요청자에게 경고하고 허용) 모드마다 다른 수준을 지정할 수 있어, Baseline을 강제하면서 Restricted 위반을 감사·경고하는 점진 적용이 가능 |
| 정책 기반 검사 | 내장 정책 기능이나 외부 정책 엔진으로 조직 규칙(승인된 레지스트리, 서명 확인, 자원 제한 필수, 라벨 필수 등)을 검사 → [Policy Engines](../../security-fundamentals/access-control/policy-engines.md) |
| 변경 웹훅 | 요청을 바꿈(기본 보안 설정(Secure by Default) 주입 등). 웹훅이 침해되면 요청을 악의적으로 바꿀 수 있음 |
| 검증 웹훅 | 요청을 허용·거부 |

Pod 보안 기준의 세 수준:

| 수준 | 성격 |
|------|------|
| Privileged | 제한이 거의 없음. 시스템·인프라 구성요소용 |
| Baseline | 알려진 권한 상승을 막는 최소 제한(특권 실행, 호스트 네임스페이스 공유(Host Namespace Sharing), 호스트 경로 등 금지) |
| Restricted | 현재 권장되는 강화 관행(비루트 실행, 권한 상승 금지, 권한 제거(Drop Capabilities), 시스템 호출 필터(System Call Filter) 적용 등) |

- Pod 보안 기준은 **Pod 설정**만 다룬다. 이미지 출처·RBAC·네트워크 정책·Secret 관리는 범위 밖이므로 다른 통제와 함께 쓴다. 컨테이너 설정의 의미는 [Container Security 3.3 컨테이너 권한 축소](container-security.md#33-컨테이너-권한-축소)에 있다.
- 기본 수준은 Restricted로 두고, 강한 권한이 필요한 시스템 구성요소만 별도 네임스페이스에서 예외로 승인한다. 새 수준을 적용하기 전에 감사·경고 모드로 영향을 먼저 본다.
- 웹훅 호출이 실패할 때 요청을 **허용**하도록(실패 무시(failurePolicy: Ignore)) 설정하면, 웹훅 장애나 공격으로 그 검사가 꺼진다. 실패 정책(Failure Policy)의 기본값은 거부다. 보안 정책(Security Policy)을 최종 강제하는 검증 웹훅은 실패 시 거부(failurePolicy: Fail)로 두고 웹훅 자체의 가용성(Availability)을 설계한다. 변경 웹훅은 가용성을 위해 실패를 무시하게 두고, 뒤의 검증 단계에서 최종 객체 상태를 강제하는 설계도 가능하다. 실패 시 거부는 웹훅 장애가 배포 중단으로 이어지므로 시스템 네임스페이스 제외 범위를 신중히 정한다.
- 배포 시점의 이미지 서명·출처 확인은 이 단계에서 할 수 있다 → [Container Security 3.2 서명·레지스트리·배포 시점 확인](container-security.md#32-서명레지스트리배포-시점-확인)

### 3.5 네트워크 정책

Kubernetes 기본 동작에서 **Pod는 격리되지 않는다.** 모든 Pod가 다른 모든 Pod와 통신할 수 있다.

| 특성 | 내용 |
|------|------|
| 격리 시작 | 어떤 네트워크 정책이 Pod를 수신(또는 송신) 방향으로 선택하면, 그 방향은 정책이 허용한 통신만 가능 |
| 결합 | 여러 정책의 허용이 합쳐짐(합집합). 기본 네트워크 정책에는 거부 규칙이 없음 |
| 양방향 | 두 Pod 사이 연결이 되려면 송신 쪽의 송신 허용과 수신 쪽의 수신 허용이 모두 필요(둘 다 격리된 경우) |
| 선택 방식 | Pod 라벨, 네임스페이스 라벨, 주소 대역(CIDR:IP Block), 포트. 허용된 연결의 응답 트래픽, 노드와 Pod 사이 통신은 별도 고려가 필요 |
| 플러그인 의존 | 네트워크 플러그인이 정책을 구현해야 동작. 지원하지 않으면 정책을 만들어도 효과 없음 |
| 계층 | 주소·포트 수준. 서비스 신원 기반 인가나 요청 내용 검사는 아님 → [Microservices & Service Mesh](microservices-service-mesh.md) |

- 네임스페이스마다 **기본 거부(Default Deny) 정책**을 두고 필요한 통신만 허용한다. 송신도 제한해 메타데이터 서비스·외부 인터넷·다른 네임스페이스로의 통신을 필요한 것만 연다.
- 라벨로 대상을 고르므로, 라벨을 바꿀 수 있는 권한이 있으면 정책 적용 대상도 바꿀 수 있다. 라벨 변경 권한과 네임스페이스 라벨은 보호한다 → [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md)
- 클러스터 밖의 통제(가상 사설 네트워크, 보안 그룹(Security Group))는 클러스터 경계를 지키고, 네트워크 정책은 클러스터 안 Pod 사이를 지킨다 → [Cloud Network Security](../network-security/README.md)

### 3.6 Secret 보호

Kubernetes의 Secret 값은 **인코딩된 표현일 뿐 암호화가 아니다.** Kubernetes 자체의 기본 설정에서는 etcd에 암호화되지 않은 채 저장되므로 저장 시 암호화를 따로 구성한다. 관리형 Kubernetes는 플랫폼 저장소 암호화와 API 객체 자체의 봉투 암호화(Envelope Encryption) 제공 범위가 서비스·판마다 다르므로 실제 클러스터 설정을 확인한다.

| 통제 | 내용 |
|------|------|
| 저장 시 암호화 | API 서버의 저장 시 암호화를 켜고, 가능하면 외부 키 관리(Key Management) 서비스와 연동해 데이터 키(DEK:Data Encryption Key)를 클러스터 밖의 키로 감쌈. 저장 매체(디스크) 암호화는 Secret 객체 암호화를 대신하지 않음. 관리형 서비스(Managed Service)는 기본 제공 범위와 고객 관리 키(Customer-Managed Key) 선택지가 다름 |
| etcd 보호 | etcd 접근을 API 서버로만 제한, 통신 암호화, etcd 백업도 같은 수준으로 보호 |
| 접근 권한 | Secret 읽기·목록·감시 권한을 최소화. 같은 네임스페이스에서 Pod를 만들 수 있으면 Secret을 간접 사용할 수 있음을 전제로 네임스페이스를 나눔 |
| 전달 방식 | 파일 볼륨 탑재는 환경 변수의 노출 경로(프로세스 환경 정보, 디버깅 출력, 오류 기록)를 피할 수 있음. Secret 볼륨은 노드의 메모리 기반 파일 시스템(Tmpfs)에 두어 영속 저장소에 쓰지 않음. 다만 파일 읽기 권한·컨테이너 내부 접근·로그 출력 위험은 남고, 특권 컨테이너(Privileged Container)는 노드의 Secret에 접근할 수 있음 |
| 외부 비밀 저장소 | 클라우드 비밀 관리(Secrets Management) 서비스에 원본을 두고 실행 시 가져오는 방식도 있음 → [Data Protection](../data-protection/README.md) |
| 기록 | 감사 로그에 Secret 요청 본문이 남지 않도록 감사 수준(Audit Level)을 정함(3.8) |

- Secret 원본을 인프라 코드(IaC:Infrastructure as Code)나 배포 정의 저장소에 평문으로 두지 않는다. 저장소에 둬야 하면 암호화된 형태로 두고 클러스터에서 복호화한다.

### 3.7 노드 보안

| 통제 | 내용 |
|------|------|
| kubelet 접근 | kubelet API의 익명 접근을 끄고, 인증서나 토큰 검토(TokenReview)로 인증하며, 인가를 API 서버에 위임해 확인하고, 인증 없는 읽기 전용 포트(kubelet Read-only Port)를 쓰지 않음 |
| 노드 권한 제한 | 노드 인가(Node Authorizer)는 kubelet이 자기 노드에 배치된 Pod와 그 Pod에 필요한 Secret·설정·볼륨 자원에만 접근하도록 인가하고, 노드 제한 어드미션(NodeRestriction)은 kubelet이 자기 Node 객체와 자기 노드의 Pod 객체만 바꾸게 한다. 둘은 별개 통제이므로 Kubernetes 판과 배포 설정에서 둘 다 켜져 있는지 확인 |
| 노드 운영체제 | 최소 운영체제, 패치와 교체, 직접 접속 최소화 → [Container Security 3.6 호스트 운영체제 강화](container-security.md#36-호스트-운영체제-강화) |
| 노드 분리 | 민감한 워크로드는 전용 노드 묶음에 두고, 노드 선택·배제 규칙(Node Selector/Affinity and Taints/Tolerations)으로 다른 워크로드가 오지 않게 함 |
| 노드 신원 | 노드의 클라우드 서비스 신원 권한 최소화, Pod의 메타데이터 서비스 접근 제한(3.3) |

### 3.8 감사 로그와 클러스터 단위 탐지

API 서버 감사 로그는 **누가, 언제, 어느 자원에, 어떤 작업을 했고, 결과가 무엇이었는가**를 남긴다. 감사 정책(Audit Policy)으로 요청마다 기록 수준(Audit Level)을 정한다.

| 기록 수준 | 남는 것 |
|----------|--------|
| None | 기록하지 않음 |
| Metadata | 요청 주체·자원·작업·시간 같은 메타데이터 |
| Request | 메타데이터와 요청 본문 |
| RequestResponse | 메타데이터와 요청·응답 본문 |

- Secret·토큰 관련 요청은 Metadata 수준으로 기록해 로그에 비밀 값이 남지 않게 한다. 이는 자동 기본값이 아니라 감사 정책 작성자가 정해야 하며, 정책은 위에서부터 처음 맞는 규칙이 적용되므로 Secret 규칙을 넓은 범위 규칙보다 앞에 둔다. 그리고 권한·워크로드 변경은 요청 본문까지 남겨 무엇이 바뀌었는지 확인할 수 있게 한다.
- 관리형 서비스에서는 사업자가 제어 평면 감사 로그를 생성·제공하는 경우가 많지만, 로그 유형별 기본 활성화 여부, 고객 저장소로의 전달, 보존 기간(Retention Period)과 비용은 서비스마다 다르다. 사업자가 로그를 생성한다는 것과 고객 계정에 자동 저장·보존된다는 것은 다르며, 전달 지연·실패와 별도 보관 책임도 확인한다.

| 탐지 신호 (예) | 의미 |
|----------------|------|
| 클러스터 관리자 역할 연결 생성, 역할에 와일드카드 추가 | 권한 상승·지속성(Persistence) |
| 특권 Pod·호스트 경로 Pod·호스트 네임스페이스 공유 Pod 생성 | 호스트 접근 경로 만들기 |
| 평소 없던 주체의 Pod 안 명령 실행 | 실행 중 컨테이너 조작 |
| 평소와 다른 주체의 Secret 읽기·목록 | 자격 증명 수집(Credential Access) |
| 익명 요청 성공, 권한 거부 급증 | 노출된 API 서버 탐색 |
| 어드미션 웹훅·정책 변경·삭제 | 보안 검사 무력화 |
| 서비스 계정 토큰 발급 요청 | 다른 워크로드 신원 획득 |
| 감사 정책·로그 설정 변경 | 흔적 제거(Indicator Removal) |

- 컨테이너 안의 행위(프로세스·시스템 호출)는 감사 로그에 보이지 않는다. 클러스터 단위 탐지는 감사 로그로, 컨테이너 단위 행위는 런타임 감시(Runtime Monitoring)로 보고 둘을 연결한다 → [Container Security 3.7 컨테이너 단위 런타임 감시](container-security.md#37-컨테이너-단위-런타임-감시)
- 탐지 규칙(Detection Rule)과 대응 절차는 [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)과 [Cloud Security Operations](../cloud-security-operations/README.md)에서 다룬다.

### 3.9 네임스페이스와 멀티 테넌시

네임스페이스는 **권한·정책·자원 할당을 나누는 단위**이지 강한 보안 경계가 아니다. 같은 클러스터의 네임스페이스들은 API 서버·노드·커널·클러스터 범위 자원을 공유한다.

| 상황 | 권장 |
|------|------|
| 같은 조직의 팀 분리 | 네임스페이스별 RBAC, 기본 거부 네트워크 정책, 자원 할당 제한(ResourceQuota/LimitRange), Pod 보안 기준 |
| 신뢰 수준이 다른 워크로드 | 위에 더해 전용 노드 묶음, 샌드박스 런타임 → [Container Security 3.5 샌드박스](container-security.md#35-샌드박스) |
| 서로 다른 고객·신뢰할 수 없는 코드 | 클러스터 분리를 우선 검토. 클러스터를 나눠도 클라우드 계정·네트워크·관리자 권한·노드·런타임 격리는 함께 설계 |

- 클러스터 범위 자원(노드, 역할, 사용자 정의 자원 정의(CRD:CustomResourceDefinition), 어드미션 정책)은 네임스페이스 관리자가 바꿀 수 없도록 한다.

### 3.10 관리형 Kubernetes의 책임 분담

| 영역 | 사업자 (일반적) | 고객 |
|------|---------------|------|
| 제어 평면(API 서버·etcd·컨트롤러) | 운영·패치·가용성 | 엔드포인트 노출 설정, 인증 연동, 감사 로그 활성화 |
| 버전 | 지원 버전 제공, 제어 평면 업그레이드, 자동 업그레이드 채널·유지보수 기간(Maintenance Window) 기능(서비스별) | 업그레이드 계획과 호환성 시험, 노드 묶음 업그레이드·유지보수 설정, 고객이 설치한 추가 구성요소(네트워크·저장소 플러그인, 인그레스 등) 업그레이드 |
| 노드 | 서비스 모드에 따라 노드 운영까지 | 고객 관리 노드면 노드 이미지·패치·접근 통제 |
| RBAC·네임스페이스·정책 | 기능 제공 | 역할·연결·정책 설계와 검토 |
| 네트워크 정책 | 지원 플러그인 제공 | 정책 작성과 적용 |
| Secret 암호화 | 저장 매체 암호화와 API 객체 봉투 암호화의 기본 제공 범위는 서비스·판별 | 실제 적용 상태 확인, 고객 관리 키 선택, 접근 권한 |
| 워크로드 | — | 이미지·Pod 설정·서비스 계정 |
| 두 관리 영역의 연결 | 연동 기능 제공 | 클라우드 IAM과 Kubernetes 권한 대응 설계 |

→ [Cloud Native Security 1.2 실행 모델별 격리와 책임](README.md#12-실행-모델별-격리와-책임)

### 3.11 어디에 쓰이는가

| 영역 | 적용 |
|------|------|
| 5G | 망 기능(NF:Network Function)이 컨테이너 형태로 배치되는 클러스터의 RBAC·네트워크 정책·노드 분리, 오케스트레이터 침해 위협 → [08-08. Orchestrator Compromise](../../5g-security/security-risks/08-nfv-cloud/08-08-Orchestrator_Compromise.md) |
| AI | 학습·서빙 클러스터의 고가 연산 노드 분리, 모델·데이터 Secret, 사용자 코드 실행 네임스페이스의 격리 → [AI Security](../../ai-security/README.md) |
| Web·API | 서비스 공개 방식(부하 분산기·인그레스)과 내부 서비스의 네트워크 정책 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |

## 4. 보안 관점 (Security Relevance)

Kubernetes 침해는 **API 서버에 닿는 자격 증명과 넓은 RBAC**, 그리고 **내용 검사 없이 허용되는 워크로드 설정**의 조합에서 자주 시작된다.

| 실수 | 결과 | 대응 |
|------|------|------|
| API 서버를 인터넷에 공개하고 익명 접근 허용 | 탐색과 무단 조작 | 사설 엔드포인트(Private Endpoint)·허용 목록, 익명 권한 제거 |
| 클러스터 관리자 역할을 여러 사람·자동화에 연결 | 자격 증명 하나로 클러스터 장악 | 네임스페이스 범위 역할, 그룹 연결, 정기 검토 |
| Pod 생성 권한만 생각하고 어드미션 제어 없음 | 특권 Pod로 노드 장악 | Pod 보안 기준 Restricted, 정책 검사 |
| 기본 서비스 계정·토큰 자동 탑재 | 침해된 Pod가 API 서버 호출 | 워크로드별 서비스 계정, 자동 탑재 끔 |
| Pod가 노드 메타데이터 서비스에 닿음 | 노드 클라우드 신원 탈취 | 송신 네트워크 정책, 워크로드별 클라우드 연결 |
| 네트워크 정책 없음 | 침해된 Pod에서 모든 내부 서비스 접근 | 네임스페이스 기본 거부 |
| Secret 저장 시 암호화 안 함, etcd 백업 미보호 | 백업·저장소 접근으로 Secret 노출 | 외부 키로 암호화, 백업 보호 |
| Secret 요청 본문까지 감사 기록 | 로그 접근으로 비밀 노출 | Secret은 Metadata 수준 |
| 최종 검증 웹훅을 실패 시 허용으로 설정 | 웹훅 장애·공격으로 검사 무력화 | 최종 검증 웹훅은 실패 시 거부, 가용성 설계 |
| 클러스터 IAM 연동 설정을 넓게 허용 | 클라우드 IAM 권한으로 클러스터 관리자 획득 | 연동 설정 변경 권한을 특권으로 관리 |
| 업그레이드 지연 | 지원 종료(EOL:End of Life) 버전의 알려진 취약점(Vulnerability) | 정기 업그레이드 계획 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 SP 800-190의 오케스트레이터 위험과 이 문서

*NIST SP 800-190*의 오케스트레이터 위험 범주를 이 문서의 절에 대응시킨 표다. 이 지침은 위험 분류의 근거로 쓰고, Kubernetes 기능과 관리형 서비스의 기본 설정은 현행 Kubernetes·사업자 문서로 확인한다.

| 위험 (요약) | 이 문서 |
|------------|:---:|
| 제한 없는 관리 접근(Unbounded Administrative Access) | 3.1, 3.2 |
| 무단 접근(Unauthorized Access) | 3.1, 3.3 |
| 컨테이너 간 네트워크 트래픽 분리 부족(Poorly Separated Inter-container Network Traffic) | 3.5 |
| 민감도가 다른 워크로드 혼합(Mixing of Workload Sensitivity Levels) | 3.7, 3.9 |
| 오케스트레이터 노드 신뢰(Orchestrator Node Trust) | 3.7 |

### 5.2 점검 증거

| 점검 | 확인할 증거 | 부족한 신호 |
|------|------------|------------|
| API 서버 노출 | 엔드포인트 설정, 허용 목록, 익명 요청 설정 | 공개 엔드포인트·허용 목록 없음 |
| 인증 | IdP 연동 설정, 장기 클라이언트 인증서 사용 현황, 최고 권한 그룹 자격 증명 보관 | 사람이 장기 인증서 사용 |
| RBAC | 클러스터 관리자 연결 목록, 3.2 위험 권한 보유 주체 목록, 검토 기록 | 개인·자동화 다수에 관리자 연결 |
| 서비스 계정 | 워크로드별 서비스 계정, 자동 탑재 설정, 만료 없는 토큰 Secret 유무 | 기본 서비스 계정 공용 |
| 클라우드 연결 | 워크로드 연합의 신뢰 조건, Pod의 메타데이터 접근 제한 | 노드 신원 공유 |
| 어드미션 | 네임스페이스별 Pod 보안 수준, 정책 목록, 웹훅 실패 정책 | Privileged 기본, 실패 시 허용 |
| 네트워크 정책 | 네임스페이스별 기본 거부, 송신 제한, 플러그인 지원 확인 | 정책 없음, 미지원 플러그인 |
| Secret | 저장 시 암호화 설정, 키 위치, etcd 백업 보호 | 암호화 없음 |
| 노드 | kubelet 인증·인가 설정, 노드 제한 적용, 노드 이미지 판 | kubelet 익명 접근 |
| 감사 | 감사 정책, 수집·보존 설정, 탐지 규칙 | 감사 로그 미수집 |
| 관리 영역 연결 | 클라우드 IAM ↔ Kubernetes 대응표, 연동 설정 변경 권한 보유자 | 대응 불명 |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| Kubernetes 공식 문서 | 인증·인가·어드미션 제어·Pod Security Standards·네트워크 정책·Secret 암호화·감사의 동작 |
| NSA·CISA Kubernetes Hardening Guidance | Pod 보안과 최소 권한(Least Privilege), 네트워크 분리, 인증·인가, 감사 로그와 모니터링, 패치·설정 검토 권고 |
| CIS Kubernetes Benchmark | 클러스터 구성요소 설정 기준. 관리형 Kubernetes는 서비스별 Benchmark가 따로 있는 경우가 있음 |
| *NIST SP 800-190* | 오케스트레이터 위험 범주 |
| MITRE ATT&CK Enterprise | Containers 플랫폼의 기법 |

## 관련 문서

- 이전: [Container Security](container-security.md)
- 다음: [Serverless Security](serverless-security.md)
- 워크로드 신원: [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md)
- 클라우드 IAM: [Identity & Access Management](../iam/README.md)
- 5G 위협: [08-08. Orchestrator Compromise](../../5g-security/security-risks/08-nfv-cloud/08-08-Orchestrator_Compromise.md)
- 로드맵: [Cloud Native Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| Kubernetes 공식 문서 | 구성요소·요청 처리·보안 기능 동작 |
| NSA·CISA Kubernetes Hardening Guidance, CIS Kubernetes Benchmark | 강화 권고, 설정 기준 |
| *NIST SP 800-190*, MITRE ATT&CK Enterprise | 위험 범주, 공격 기법 |

- 구성요소 표, 위험 권한 표, 통제 표, 탐지 신호 표, 책임 분담 표, 점검 증거는 위 자료와 여러 사업자에 공통으로 나타나는 관리형 Kubernetes 구조를 바탕으로 이 지식베이스가 재구성한 해설이다. 기본 설정과 지원 기능은 Kubernetes 판과 서비스마다 다르다.
