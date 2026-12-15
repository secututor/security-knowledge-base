# Cloud Native Security (클라우드 네이티브 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안청, CNCF=Cloud Native Computing Foundation, OCI=Open Container Initiative, CSA=Cloud Security Alliance, CIS=Center for Internet Security, MITRE=미국 비영리 연구기관, 3GPP=3세대 이동통신 표준화 기구

클라우드에 맞게 만든 애플리케이션, 곧 **코드가 자동화된 파이프라인으로 빌드·배포되고, 컨테이너·오케스트레이터·함수 같은 짧게 사는 실행 단위 위에서 돌며, 여러 작은 서비스가 네트워크로 서로 호출하는 애플리케이션**의 보안을 다루는 하위 영역이다.
이런 애플리케이션에서는 보호 대상이 서버 한 대가 아니라 **코드 → 아티팩트 → 실행 환경 → 서비스 간 통신**으로 이어지는 흐름 전체다. 실행 단위는 자주 새로 만들어지고 사라지므로, 실행 중인 자원을 고치기보다 만들어지는 단계(이미지·설정·정책)에서 통제하는 비중이 커진다.
중심 질문은 **무엇이 어떤 경로로 만들어져 배포되는가, 실행 단위끼리와 실행 단위와 호스트 사이의 격리 경계(Isolation boundary)는 어디인가, 오케스트레이터의 권한은 누가 갖는가, 서비스끼리는 서로를 어떻게 확인하는가, 그리고 각 계층을 사업자와 고객 중 누가 맡는가**다.

> 개발 보안 일반(SSDLC:Secure Software Development Life Cycle·CI/CD:Continuous Integration/Continuous Delivery 파이프라인·소프트웨어 공급망(Supply Chain))은 [Secure Development](../../security-fundamentals/secure-development/README.md)에, 워크로드 신원의 원리는 [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md)에, 웹·API 취약점(Vulnerability)은 [Web & Application Security](../../security-fundamentals/web-app-security/README.md)에, 가상 머신(VM:Virtual Machine)과 하이퍼바이저의 격리는 [Virtualization Security](../fundamentals/virtualization-security.md)에 있다. 이 하위 영역은 그 개념이 **컨테이너·Kubernetes·서버리스·서비스 메시에서 어떻게 달라지는가**를 다룬다.

---

## 1. 클라우드 네이티브 보안 지도

### 1.1 코드 → 아티팩트 → 실행 → 통신

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 개발·배포 (Build & Deploy) | 무엇을 어떤 경로로 만들어 내보내는가? | 클라우드 개발의 흔한 실수, 인프라 코드(IaC:Infrastructure as Code), 구성 관리(Configuration Management)와 버전, 배포 후 설정 차이(Drift), CI/CD의 기능·비기능 시험(Functional and Non-functional Testing), 외부에서 가져온 이미지·템플릿·SaaS(Software as a Service) 연동 | [01](cloud-application-development.md) |
| 아티팩트 배포 (Distribute) | 실행할 이미지는 믿을 수 있는가? | 컨테이너 이미지 구성과 기반 이미지(Base Image), 이미지 취약점(Vulnerability) 검사, 서명과 출처 확인, 레지스트리 접근 통제(Access Control)·보관·배포, 배포 시점의 서명 확인, 이미지 안의 비밀 값 | [02](container-security.md) |
| 실행 환경 (Runtime) | 실행 단위는 서로와 호스트로부터 얼마나 격리되는가? | 커널 공유와 격리 기술, 컨테이너 권한 축소, 컨테이너 단위 런타임 감시(프로세스·시스템 호출(system call)·파일·네트워크 행위), 샌드박스, 호스트 운영체제 강화(Hardening), 불변 인프라(Immutable Infrastructure) | [02](container-security.md) |
| 오케스트레이션 (Orchestration) | 클러스터를 누가 어떤 권한으로 움직이는가? | Kubernetes 제어 평면(Control Plane)과 API 서버 접근, 클러스터 RBAC(Role-Based Access Control)와 서비스 계정(Service Account), 배포 허용 정책(어드미션 제어(Admission Control)), Pod 보안 기준(Pod Security Standards), 네트워크 정책(NetworkPolicy), Secret, 감사 로그, 클러스터·워크로드 단위 런타임 탐지, 관리형 Kubernetes의 책임 분담과 두 관리 영역(사업자 관리 API·Kubernetes API) | [03](kubernetes-security.md) |
| 함수 실행 (Function) | 서버를 보지 않을 때 무엇을 지키는가? | 이벤트 기반 실행(Event-driven Execution)과 입력 검증(Input Validation), 함수별 권한, 짧은 실행 환경과 상태 잔존, 의존성, 실행 시간·동시성 제한(Concurrency Limit)과 비용 남용(Cost Abuse) | [04](serverless-security.md) |
| 서비스 간 통신 (Service-to-Service) | 서비스끼리는 서로를 어떻게 확인하는가? | 마이크로서비스 구조의 위험, 서비스 신원(Service Identity)과 mTLS(mutual TLS), 서비스 간 인가(Authorization), API 게이트웨이와 서비스 메시의 역할 분담, 메시 제어 평면(인증서 발급·갱신, 정책 배포, 제어 평면 권한), 내부 흐름(East-West)의 관찰 | [05](microservices-service-mesh.md) |

- 이 표의 여섯 단계는 이 지식베이스가 문서 배치를 위해 나눈 구분이다. CNCF Cloud Native Security Whitepaper는 클라우드 네이티브 보안 수명주기(Lifecycle)를 Develop·Distribute·Deploy·Runtime 네 단계로 설명하며, 대략 개발·배포가 Develop·Deploy에, 아티팩트 배포가 Distribute에, 실행 환경 이하가 Runtime에 해당한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["코드·인프라 코드"] --- B(["빌드·시험<br>01"]) --> R["이미지·레지스트리<br>02"]
    R --- D(["배포 허용 정책<br>03"]) --> O["오케스트레이터<br>03"]
    O --> C["컨테이너·호스트<br>02"]
    S --- F(["함수 배포<br>04"]) --> FN["함수 실행 환경<br>04"]
    C --> M["서비스 간 통신<br>05"]
    FN --> M
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class B,D,F aux
```

텍스트 설명: 코드와 인프라 코드는 파이프라인에서 빌드·시험되어(01) 이미지로 레지스트리에 들어간다(02). 오케스트레이터는 배포 허용 정책으로 이미지와 설정을 확인한 뒤(03) 컨테이너를 호스트에 배치하고, 컨테이너는 호스트 커널을 공유하는 격리 경계 안에서 돈다(02). 함수는 사업자가 관리하는 실행 환경에 코드로 배포된다(04). 컨테이너와 함수는 서비스 간 통신으로 서로 호출하며, 그 인증·인가를 05가 다룬다. 이 그림은 설명용 모델이며, 실제 구성은 서비스 형태(자체 관리 클러스터, 관리형 클러스터, 서버리스 컨테이너, 함수)에 따라 다르다.

### 1.2 실행 모델별 격리와 책임

| 실행 모델 | 격리 경계의 경향 | 고객이 주로 맡는 것 | 주로 보는 위험 | 문서 |
|-----------|-----------------|--------------------|----------------|:---:|
| 가상 머신 | 하이퍼바이저가 게스트 운영체제(Guest OS)를 나눔 | 게스트 운영체제, 애플리케이션, 설정 | 게스트 패치 누락, 관리 접근 경로 | [Virtualization Security](../fundamentals/virtualization-security.md) |
| 컨테이너 (일반) | 같은 호스트의 컨테이너가 호스트 커널을 공유하고, 커널 기능으로 프로세스·자원을 나눔 | 이미지, 컨테이너 권한 설정, 호스트(자체 관리 시) | 커널 취약점, 특권 실행·과도한 권한·호스트 네임스페이스 공유(Host Namespace Sharing)를 통한 컨테이너 탈출(Container Escape), 취약한 이미지. 커널 격리는 완전한 보안 경계가 아님 | [02](container-security.md) |
| 샌드박스 컨테이너 | 일반 컨테이너에 추가 격리 계층을 두어 호스트 커널에 대한 직접 노출을 줄임. 구현에는 사용자 공간 커널(User-space Kernel), 경량 가상 머신(Lightweight VM) 등이 있고 보호 수준과 성능·호환성은 구현마다 다름 | 이미지, 권한 설정, 샌드박스 방식 선택 | 샌드박스 대신 일반 런타임으로 실행, 특권 실행·과도한 권한·호스트 네임스페이스 공유·호스트 경로와 장치 접근 허용, 샌드박스·가상화 계층의 취약점과 설정 오류 | [02](container-security.md) |
| 오케스트레이터 위 워크로드 | 실행 격리는 컨테이너 방식을 따르고, 접근은 클러스터 RBAC·네트워크 정책이 나눔 | 클러스터 권한, 배포 정책, 네트워크 정책, Secret, 노드(서비스 모드에 따라) | 과도한 클러스터 권한, 정책 없는 평면 네트워크(Flat Network), API 서버 노출 | [03](kubernetes-security.md) |
| 함수 | 사업자가 실행 인프라와 기본 격리 환경을 운영 | 함수 코드와 의존성, 런타임 선택, 실행 신원과 권한, 이벤트 출처(Event Source)와 호출 권한, 네트워크 연결, 환경 변수와 비밀 값, 로그·호출 제한 | 신뢰할 수 없는 이벤트 입력(외부에 노출된 이벤트 출처일수록 커짐), 과도한 실행 권한, 취약한 의존성, 비밀 값 노출, 비정상 호출에 따른 비용 증가 | [04](serverless-security.md) |

- 이 표는 일반적인 경향이다. 같은 실행 모델이라도 사업자와 서비스에 따라 격리 기술과 책임 범위가 다르다. 예를 들어 서버리스 형태의 컨테이너 플랫폼은 대개 호스트와 오케스트레이션 인프라의 운영 부담을 사업자에게 옮긴다. 관리형 Kubernetes는 제어 평면을 사업자가 관리하는 것이 일반적이며, 노드 책임은 서비스 모드와 노드 옵션(고객 관리 노드, 사업자가 수명주기를 자동화하는 노드, 사업자가 노드까지 운영하는 모드 등)에 따라 달라진다. 사업자가 노드 수명주기를 자동화해도 노드 구성·워크로드 보안 책임이 고객에게서 모두 사라지는 것은 아니다. 실제 경계는 해당 서비스 문서와 계약에서 확인한다 → [Shared Responsibility Model](../fundamentals/shared-responsibility-model.md)
- 격리 경계가 다르다고 한쪽이 늘 안전하다는 뜻은 아니다. 하이퍼바이저나 샌드박스 계층도 취약점이 있을 수 있고, 강한 격리 위에서도 과도한 권한과 설정 오류는 그대로 위험이다.

### 1.3 클라우드 네이티브에서 달라지는 것

| 전통적 운영 | 클라우드 네이티브에서 | 보안에 미치는 영향 |
|------------|---------------------|-------------------|
| 서버를 오래 쓰고 그 위에서 패치 | 실행 단위를 자주 새로 만들고, 고칠 때는 이미지를 다시 빌드해 교체 | 실행 중인 컨테이너를 직접 고치기보다 이미지·빌드·배포 파이프라인에서 수정하고 검증한 뒤 교체하는 방식이 권장됨. 직접 고친 내용은 다음 배포 때 사라지거나 설정 차이가 되기 쉬우나, 영속 볼륨(Persistent Volume)·외부 저장소·노드 변경처럼 남는 경우도 있음. 호스트·노드·제어 평면·런타임·메시의 패치와 업그레이드는 별도로 남음 |
| 설정을 사람이 직접 변경 | 인프라와 정책을 코드로 선언하고 파이프라인으로 적용 | 코드 저장소와 파이프라인의 권한이 곧 인프라 변경 권한이 됨 |
| 몇 개의 큰 애플리케이션 | 많은 작은 서비스가 네트워크로 호출 | 내부 통신 경로와 서비스 신원이 늘어나고, 내부 흐름의 인증·인가가 필요해짐 |
| 서버 단위의 로그와 포렌식 | 짧게 사는 실행 단위 | 실행 단위가 사라지면 로컬 흔적도 사라지므로 로그를 밖으로 보내고, 생성 시점의 이미지·설정을 기록 |
| 호스트 방화벽(Host-based Firewall)과 네트워크 경계 | 오케스트레이터가 주소를 동적으로 배정 | 실행 단위의 생성·재배치로 주소가 바뀔 수 있어, 클러스터 안에서는 라벨·네임스페이스 선택자(Label/Namespace Selector)나 워크로드 신원 기반 정책(Identity-based Policy)을 함께 씀. 주소·대역 기반 통제는 네트워크 경계와 외부 통신 제어에서 계속 필요함. 클러스터 네트워크 정책은 네트워크 플러그인(CNI:Network Plugin)의 지원에 의존하며, 워크로드 신원 기반 인가와 같은 기능이 아님 |

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 개발 보안 | [Secure Development Fundamentals](../../security-fundamentals/secure-development/secure-development-fundamentals.md), [Security Testing](../../security-fundamentals/secure-development/security-testing.md) | 클라우드 개발의 흔한 실수, 클라우드 기능을 쓰는 코드의 시험 |
| 파이프라인 | [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) | 클라우드 배포 신원, 인프라 코드 적용과 설정 차이 관리 |
| 공급망 | [Software Supply Chain](../../security-fundamentals/secure-development/software-supply-chain.md) | 기반 이미지·레지스트리, 외부 이미지와 템플릿, 배포 시점의 서명 확인 |
| 워크로드 신원 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) | Kubernetes 서비스 계정의 권한과 클라우드 IAM(Identity and Access Management) 연결, 함수 권한, 서비스 메시의 서비스 신원 |
| 접근 통제 | [RBAC](../../security-fundamentals/access-control/rbac.md), [Policy Engines](../../security-fundamentals/access-control/policy-engines.md) | 클러스터 RBAC, 배포 허용 정책, 서비스 간 인가 정책 |
| 네트워크 분리 | [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md) | 클러스터 네트워크 정책, 서비스 메시의 내부 흐름 통제 |
| API 보안 | [API Security](../../security-fundamentals/web-app-security/api-security.md) | API 게이트웨이와 서비스 메시의 역할 분담, 함수의 이벤트 입력 |
| 취약점·패치 관리 | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) | 이미지 재빌드를 통한 패치, 레지스트리와 실행 중 이미지의 취약점 추적 |

- 일반 개념은 다시 설명하지 않고 링크한다. 이 하위 영역의 문서는 "클라우드 네이티브 환경에서 무엇이 달라지는가"와 "누가 그 통제를 맡는가"에 집중한다.

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Application Development](cloud-application-development.md) | 클라우드 개발 기초(관리형 서비스(Managed Service) API·SDK(Software Development Kit) 사용, 서비스 신원, 확장과 장애를 전제한 설계), 흔한 실수(하드코딩한 자격 증명(Credential), 공개 설정, 과도한 권한, 사업자 기능의 기본값 가정), 인프라 코드와 구성 관리·버전 관리, 배포 후 설정 차이, CI/CD의 기능·비기능 시험, 외부 소프트웨어(마켓플레이스 이미지·템플릿·SaaS 연동)의 관리 | 핵심 |
| 02 | [Container Security](container-security.md) | OCI 규격의 역할, 이미지 구성과 기반 이미지, 이미지 검사와 서명, 레지스트리 접근 통제·보관·배포 시점 확인, 이미지 안의 비밀 값, 컨테이너 격리(커널 공유, 커널 격리 기능, 권한 축소), 컨테이너 탈출, 샌드박스 방식, 호스트 운영체제 강화, 컨테이너 단위 런타임 감시, 불변 인프라 | 핵심 |
| 03 | [Kubernetes Security](kubernetes-security.md) | 제어 평면 구성요소와 API 서버 접근, 인증과 클러스터 RBAC, 서비스 계정과 클라우드 IAM 연결, 배포 허용 정책(어드미션 제어)과 Pod 보안 기준, 네트워크 정책, Secret 보호, 노드 보안, 감사 로그, 클러스터·워크로드 단위 런타임 탐지, 관리형 Kubernetes의 책임 분담과 두 관리 영역(사업자 관리 API를 통한 클러스터·인프라 관리 권한과 Kubernetes API를 통한 클러스터 내부 자원 관리 권한, 사업자별 IAM 연동에 따른 두 영역의 연결) | 핵심 |
| 04 | [Serverless Security](serverless-security.md) | 함수 실행 모델과 책임 분담, 이벤트 출처별 입력 위험, 함수별 최소 권한(Least Privilege), 짧은 실행 환경의 재사용과 상태 잔존, 의존성과 계층 관리, 실행 시간·동시성 제한, 비용 남용, 함수 관측성(Observability) | 확장 |
| 05 | [Microservices & Service Mesh](microservices-service-mesh.md) | 마이크로서비스 구조의 보안 문제(넓어진 내부 통신 표면, 분산된 인가), 서비스 신원과 mTLS, 서비스 간 인가 정책, API 게이트웨이(외부 진입)와 서비스 메시(내부 흐름)의 역할 분담, 프록시 배치 방식, 메시 제어 평면(인증서 발급·갱신, 정책 배포, 제어 평면 권한, 설정 변경 감시), 내부 흐름 관찰 | 확장 |

- 이미지의 빌드는 01의 파이프라인에서, 빌드된 이미지의 검사·서명·레지스트리·배포 시점 확인은 02에서 다룬다. 런타임 감시는 02가 컨테이너 단위, 03이 클러스터·워크로드 단위를 맡는다.
- **핵심 과정(01~03)**: 만들고 배포하는 경로(01)를 먼저 보고, 실행 단위인 컨테이너(02)와 그것을 움직이는 오케스트레이터(03)로 넘어간다.
- **확장 과정(04~05)**: 함수 기반 애플리케이션이나 많은 내부 서비스를 운영하는 환경에서 읽는다. 02·03의 격리와 권한 개념을 전제로 한다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 파이프라인 | [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md)는 파이프라인 자체의 공격 표면(Attack Surface)과 보호, 01은 클라우드 배포에서 생기는 실수·인프라 코드 적용·설정 차이·시험 |
| 이미지와 공급망 | [Software Supply Chain](../../security-fundamentals/secure-development/software-supply-chain.md)은 의존성·SBOM(Software Bill of Materials)·출처 증명 일반, 02는 컨테이너 이미지와 레지스트리, 실행 시점의 확인 |
| 가상화 격리 | [Virtualization Security](../fundamentals/virtualization-security.md)는 하이퍼바이저와 가상 머신, 02는 커널을 공유하는 컨테이너와 샌드박스 |
| 클러스터 신원 | [Workload Identity 3.2 Kubernetes Service Account](../../security-fundamentals/pki-identity/workload-identity.md#32-kubernetes-service-account)는 서비스 계정 토큰의 원리, [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md)는 클라우드 실행 환경의 서비스 신원, 03은 클러스터 RBAC와 서비스 계정 권한·클라우드 IAM 연결 |
| 함수 권한 | [Cloud IAM Attacks](../iam/cloud-iam-attacks.md)는 함수를 이용한 권한 상승(Privilege Escalation) 경로, 04는 함수 자체의 권한 설계와 입력·실행 환경 위험 |
| 서비스 간 인증 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md)는 mTLS·SPIFFE(Secure Production Identity Framework for Everyone)의 원리, 05는 서비스 메시에서의 적용과 운영 |
| API 진입점 | [API Security](../../security-fundamentals/web-app-security/api-security.md)는 API 취약점과 대응, 05는 게이트웨이와 메시의 역할 분담, [Cloud Network Security](../network-security/README.md)는 관리형 게이트웨이·부하 분산기(Load Balancer)·웹 애플리케이션 방화벽(WAF:Web Application Firewall) 배치 |
| 설정 기준과 지속 점검 | 01·02·03은 각 계층의 안전한 설정, [Cloud Posture & Compliance](../posture-compliance/README.md)는 기준선(Baseline)과 지속적 설정 점검 |
| 탐지와 대응 | 02·03은 런타임 감시와 감사 로그의 원천, [Cloud Security Operations](../cloud-security-operations/README.md)는 탐지 규칙(Detection Rule)·사고 대응(Incident Response)·포렌식 |
| 5G 위협 | [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md)는 5G 망 기능(NF:Network Function) 환경의 위협 문서(컨테이너 탈출, 이미지 변조, 오케스트레이터 침해 등), 이 하위 영역은 일반 클라우드 네이티브 환경의 통제 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>개발·배포"] --> B["02<br>컨테이너"]
    B --> C["03<br>Kubernetes"]
    A --> D["04<br>서버리스"]
    C --> E["05<br>서비스 메시"]
    D --> E
```

텍스트 설명: 01의 배포 경로와 인프라 코드가 모든 문서의 바탕이다. 02는 01이 만든 이미지가 실행되는 격리 경계를, 03은 그 컨테이너를 배치하고 권한을 나누는 오케스트레이터를 다룬다. 04는 01의 배포 경로를 함수 실행 환경에 적용한다. 05는 03의 클러스터와 04의 함수가 서로 호출할 때의 인증·인가를 다룬다.

### 권장 학습 우선순위

1. **무엇이 어떤 경로로 배포되는가** — 흔한 실수, 인프라 코드, 설정 차이, 시험 (01)
2. **실행 단위의 격리** — 이미지, 레지스트리, 컨테이너 격리, 런타임 (02)
3. **클러스터의 권한** — API 서버, RBAC, 배포 허용 정책, 네트워크 정책 (03)
4. **환경에 따라** — 함수 기반이면 04, 내부 서비스가 많으면 05

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 컨테이너 보안 | 지침 | *NIST SP 800-190* — Application Container Security Guide. 이미지·레지스트리·오케스트레이터·컨테이너·호스트 운영체제의 위험과 대응. 특정 오케스트레이터 전용이 아닌 애플리케이션 컨테이너 보안 가이드 | [02](container-security.md), [03](kubernetes-security.md) |
| 마이크로서비스 | 지침 | *NIST SP 800-204* — 마이크로서비스 기반 애플리케이션의 보안 전략(Security Strategies for Microservices-based Application Systems) | [05](microservices-service-mesh.md) |
| 서비스 메시 | 지침 | *NIST SP 800-204A* — 서비스 메시 구조를 이용한 마이크로서비스 보안(Building Secure Microservices-based Applications Using Service-Mesh Architecture), *NIST SP 800-204B* — 서비스 메시에서의 속성 기반 접근 통제(Access Control) | [05](microservices-service-mesh.md) |
| DevSecOps | 지침 | *NIST SP 800-204C* — 서비스 메시를 쓰는 마이크로서비스 애플리케이션의 DevSecOps 구현(Implementation of DevSecOps for a Microservices-based Application with Service Mesh), *NIST SP 800-204D* — DevSecOps CI/CD 파이프라인에 소프트웨어 공급망 보안을 통합하는 전략(Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines) | [01](cloud-application-development.md), [05](microservices-service-mesh.md) |
| 개발 보안 | 지침 | *NIST SP 800-218* — SSDF(Secure Software Development Framework). 정식판(Final) 기준 | [01](cloud-application-development.md) |
| Kubernetes 강화 | 정부 지침 | NSA·CISA Kubernetes Hardening Guidance — 주요 권고 영역은 Pod 보안과 최소 권한, 네트워크 분리, 인증·인가, 감사 로그와 모니터링, 패치·설정 검토 | [03](kubernetes-security.md) |
| 컨테이너 형식 | 업계 규격 | OCI Image·Runtime·Distribution 규격 — 이미지 형식, 컨테이너 실행 구성·동작, 콘텐츠 배포 API의 상호 운용성(Interoperability). 콘텐츠 주소 지정(Content Addressing)·해시 같은 보안 관련 요소도 포함하지만, 취약점 관리(Vulnerability Management)·접근 통제·이미지 신뢰 검증 등 컨테이너 보안 전체를 포괄하는 보안 프레임워크는 아님 | [02](container-security.md) |
| Pod 보안 기준 | 프로젝트 문서 | Kubernetes Pod Security Standards — Pod 보안 설정을 Privileged·Baseline·Restricted 세 수준의 정책으로 정의. 이미지·레지스트리·API RBAC·네트워크 정책·Secret은 범위 밖 | [03](kubernetes-security.md) |
| 설정 기준 | 업계 지침 | CIS Benchmarks — Kubernetes와 주요 관리형 Kubernetes, 일부 컨테이너 플랫폼·런타임, 운영체제별 설정 기준. 모든 조합에 있는 것은 아니며 대상과 지원 판은 CIS 카탈로그에서 확인 | [02](container-security.md), [03](kubernetes-security.md) |
| 통제 기준 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1 — 애플리케이션 보안, 인프라·가상화 보안(Infrastructure & Virtualization Security), 변경 관리(Change Management) 영역의 통제와 책임 안내 | [01](cloud-application-development.md)~[05](microservices-service-mesh.md) |
| 업계 백서 | 업계 자료 | CNCF Cloud Native Security Whitepaper — 수명주기를 Develop·Distribute·Deploy·Runtime 네 단계로 나누고 단계마다 보안 통제(Security Control)를 넣는 관점 | [01](cloud-application-development.md)~[05](microservices-service-mesh.md) |
| 공격 지식 | 업계 지식베이스 | MITRE ATT&CK Enterprise — Containers 플랫폼(컨테이너와 오케스트레이션 환경 대상 기법), IaaS(Infrastructure as a Service) 플랫폼의 기법 | [02](container-security.md), [03](kubernetes-security.md), [04](serverless-security.md) |

- *NIST SP 800-204* 계열 다섯 문서는 모두 정식판(Final)이다.
- 성격 열의 구분: **지침**은 정부 기관의 권고, **업계 규격**·**프로젝트 문서**는 해당 기술을 만든 단체의 규격과 문서, **업계 지침**·**업계 자료**·**업계 지식베이스**는 업계 단체의 자료다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 서버리스 보안은 하나의 범용 표준으로 규정하기보다 일반 클라우드 보안 통제(*NIST SP 800-53 Rev. 5*, CSA CCM), 안전한 개발 기준(*NIST SP 800-218*), 사업자별 서버리스 보안 지침을 조합해 적용하는 것이 일반적이다. 04는 여러 사업자에 공통으로 나타나는 함수 실행 모델을 바탕으로 설명한다.
- Kubernetes는 오픈소스 프로젝트이며, 사업자의 관리형 Kubernetes는 같은 API를 제공하더라도 인증 연동, 노드 관리, 기본 설정이 서비스마다 다르다. 문서는 Kubernetes 자체의 개념을 기준으로 쓰고, 관리형 서비스의 차이는 책임 분담 관점에서만 일반화한다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **SSDLC·보안 시험 방법론·시큐어 코딩(Secure Coding) 일반** → [Secure Development](../../security-fundamentals/secure-development/README.md)
- **CI/CD 파이프라인 자체의 보호, 의존성·SBOM·출처 증명 일반** → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [Software Supply Chain](../../security-fundamentals/secure-development/software-supply-chain.md)
- **웹·API 취약점과 대응** → [Web & Application Security](../../security-fundamentals/web-app-security/README.md)
- **하이퍼바이저·가상 머신 격리** → [Virtualization Security](../fundamentals/virtualization-security.md)
- **클라우드 계정의 신원·정책·권한 상승 경로** → [Identity & Access Management](../iam/README.md)
- **가상 사설 네트워크·보안 그룹(Security Group)·관리형 게이트웨이와 방화벽** → [Cloud Network Security](../network-security/README.md)
- **비밀 관리(Secrets Management) 서비스·키 관리(Key Management) 서비스·인증서 관리** → [Data Protection](../data-protection/README.md)
- **기준선과 지속적 설정 점검** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **로그 수집·탐지 규칙·사고 대응·포렌식** → [Cloud Security Operations](../cloud-security-operations/README.md)
- **AI 모델 서빙·학습 플랫폼 고유의 위험** → [AI Security](../../ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 클라우드 네이티브 주제 |
|------|-------------------------------|
| 5G | 5G 코어 망 기능은 VNF(Virtualized Network Function)나 CNF(Cloud-native Network Function) 형태로 구현될 수 있고, CNF의 배포·운영에는 컨테이너와 Kubernetes가 쓰인다. 이는 구현 경향이며 3GPP 규격이 요구하는 배치 방식은 아니다. 컨테이너 탈출, 이미지 변조, 오케스트레이터 침해 같은 위협은 망 기능 환경에서도 같은 원리로 생기며, 5G 고유의 위협 문서는 [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md)에 있다. 5G SBA(Service Based Architecture)에서 망 기능 사이의 서비스 접근 인증·인가는 *3GPP TS 33.501 V19.7.0 (Release 19)*의 체계를 기준으로 설계한다. 서비스 메시의 mTLS·인가 정책은 플랫폼 통신 보호 계층이며 3GPP 인가를 대체하지 않는다. 두 체계는 연동될 수 있으므로 역할과 정책 연계 범위를 정해 둔다 |
| AI | 모델 서빙과 AI 에이전트는 컨테이너·함수로 배포되는 경우가 많고, 모델 파일과 서빙 이미지는 아티팩트 공급망의 일부다 → [AI Security](../../ai-security/README.md) |
| Web·API | 마이크로서비스의 외부 API와 서버리스 백엔드는 웹·API 취약점을 그대로 가진다 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
