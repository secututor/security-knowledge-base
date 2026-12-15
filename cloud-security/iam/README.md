# Identity & Access Management (클라우드 신원·접근 관리)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, IETF=Internet Engineering Task Force, RFC=Request for Comments, OASIS=Organization for the Advancement of Structured Information Standards, CSA=Cloud Security Alliance, CIS=Center for Internet Security, MITRE=미국 비영리 연구기관

클라우드에서 **누가(사람·워크로드·사업자 서비스) 어떤 자격 증명(Credential)으로 관리 평면(Management Plane)과 자원에 접근하고, 그 권한이 어떤 정책으로 정해지는가**를 다루는 하위 영역이다.
클라우드에서는 관리 API가 자원과 보안 설정을 직접 바꾸므로, 신원과 권한이 핵심 접근 통제(Access Control) 지점이 된다. 네트워크 경계만으로는 보호하기 어렵고, 유효한 자격 증명과 권한을 가진 공격자는 경계를 통과한 뒤 관리 API로 자원 생성·데이터 접근·로그 설정 변경과 삭제 같은 관리 작업을 할 수 있다.
중심 질문은 **이 환경에 어떤 신원이 있고, 각 신원이 어떤 경로로 인증되며, 여러 정책이 합쳐져 실제로 무엇을 허용하는가, 그리고 그 권한이 어떤 경로로 넓어질 수 있는가**다.

> 인증 방식·OAuth·OIDC(OpenID Connect)·SAML(Security Assertion Markup Language)·워크로드 신원(Workload Identity)의 원리와 RBAC(Role-Based Access Control)·ABAC(Attribute-Based Access Control)·PAM(Privileged Access Management) 같은 인가(Authorization) 모델 일반은 [PKI & Identity](../../security-fundamentals/pki-identity/README.md)와 [Access Control](../../security-fundamentals/access-control/README.md)에 있다. 이 하위 영역은 그 개념이 **클라우드 계정 구조와 정책 모델 안에서 어떻게 달라지는가**를 다룬다.

---

## 1. 클라우드 IAM 지도

### 1.1 신원 → 구조 → 정책 → 연합·위임 → 특권 접근 → 공격

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 신원 (Identities) | 누가 접근하는가? | 사람 신원(사용자·그룹), 역할(Role)·위임 신원(사업자에 따라 맡을 수 있는 주체이거나 권한 묶음), 워크로드 신원, 사업자 서비스가 고객 자원에 접근할 때 쓰는 서비스 대리 신원, 장기 자격 증명(Long-lived Credentials)과 임시 자격 증명(임시라도 유효 기간·발급 대상·권한 범위·폐기 가능성을 함께 봄) | [01](cloud-iam-fundamentals.md) |
| 구조 (Account Structure) | 권한의 경계는 어디인가? | 계정·프로젝트·구독 같은 자원 경계, 조직 계층(Organization Hierarchy)과 관리 계정, 환경·업무별 분리 | [01](cloud-iam-fundamentals.md) |
| 정책 (Policy Model) | 무엇이 허용되는가? | 신원 기반 정책(Identity-based Policy), 자원 기반 정책(Resource-based Policy), 조직 수준의 권한 제한, 신원·세션별 권한 제한, 조건 기반 정책(출발지·인증 강도(Authentication Strength)·태그), 여러 정책의 허용·거부를 종합하는 평가 논리(Policy Evaluation Logic). 정책 유형과 결합·평가 방식은 사업자마다 다르다 | [01](cloud-iam-fundamentals.md) |
| 연합·위임 (Federation & Delegation) | 외부 신원(External Identity)과 다른 계정을 어떻게 믿는가? | 조직 IdP(Identity Provider)와 클라우드의 연합, SSO(Single Sign-On)·MFA(Multi-Factor Authentication) 적용 위치, 계정 프로비저닝, 교차 계정(Cross-account) 위임, 외부 워크로드의 토큰 교환(Token Exchange) | [02](cloud-federation-workload-identity.md) |
| 특권 접근 (Privileged Access) | 가장 강한 권한을 어떻게 다루는가? | 최고 권한 계정, 관리 접근 경로(클라우드 관리·운영체제 관리·저수준 관리·중계 접근), 필요 시점 권한 부여(JIT:Just-in-Time Access), 비상 접근(Break-glass Access), 세션 기록(Session Recording) | [03](cloud-privileged-access.md) |
| 공격 (Attacks) | 권한은 어떤 경로로 넓어지는가? | 권한 상승(Privilege Escalation) 경로, 자격 증명 유출, 메타데이터 서비스(Metadata Service) 악용, 교차 계정 신뢰 오용, 연합 신뢰 변조(Federation Trust Tampering), 지속성(Persistence) 확보 | [04](cloud-iam-attacks.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    P["사람 사용자"] --- A1(["조직 IdP<br>SSO·MFA"]) --> C["클라우드 신원<br>역할·임시 자격 증명"]
    W["워크로드"] --- A2(["서비스 신원<br>토큰 교환"]) --> C
    C --> E["정책 평가<br>신원·자원·조직 정책"]
    E --> R["자원과<br>관리 평면"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A1,A2 aux
```

텍스트 설명: 사람 사용자(Human User)는 조직 IdP에서 SSO와 MFA로 인증한 뒤 클라우드의 역할을 맡아 임시 자격 증명을 받는 방식이 흔하다(02). 워크로드는 실행 환경이 주는 서비스 신원(Service Identity)이나 외부 토큰 교환으로 자격 증명을 얻는다(02). 요청마다 신원 기반 정책, 자원 기반 정책, 조직 수준의 상한 같은 여러 정책이 함께 평가되어 허용 여부가 정해진다(01). 특권 접근은 이 흐름 가운데 관리 평면과 최고 권한으로 가는 경로를 따로 다루고(03), 공격은 이 흐름의 어느 단계를 건너뛰거나 넓히는가로 정리한다(04). 이 그림은 설명용 모델이며, 신원 종류와 정책 평가 방식은 사업자와 서비스마다 다르다.

### 1.2 접근 유형별 위치

| 접근 유형 | 예 | 주된 통제 | 문서 |
|-----------|----|-----------|:---:|
| 사용자 접근 (User Access) | 개발자·운영자의 콘솔·명령줄 도구 사용, SaaS(Software as a Service) 사용자 로그인 | 연합과 SSO, MFA, 그룹·역할 기반 권한, 계정 수명주기(Lifecycle) | [01](cloud-iam-fundamentals.md), [02](cloud-federation-workload-identity.md) |
| 특권 접근 (Privileged Access) | 최고 권한 계정, 조직 정책·권한·로그 설정 변경, 가상 머신(VM:Virtual Machine) 원격 접속 | 최고 권한 계정 보호, 필요 시점 권한, 승인, 세션 기록, 비상 접근 절차 | [03](cloud-privileged-access.md) |
| 서비스 접근 (Service Access) | 가상 머신·컨테이너·함수의 API 호출, 배포 파이프라인, 서드파티 연동, 사업자 서비스 간 호출 | 서비스 신원과 임시 자격 증명, 장기 키(Long-lived Key) 제거, 교차 계정 위임의 조건, 워크로드 연합 | [01](cloud-iam-fundamentals.md), [02](cloud-federation-workload-identity.md) |

- 세 유형은 서로 배타적이지 않다. 사용자 접근과 서비스 접근은 **접근 주체**(사람인가 기계인가)에 따른 구분이고, 특권 접근은 **권한 수준과 작업 성격**에 따른 구분이다. 그래서 배포 파이프라인은 서비스 접근이면서, 운영 환경 배포·변경, IAM 정책·역할 수정, 키·비밀 접근, 인프라 생성·삭제 권한이 있으면 특권 접근으로 관리한다. 문서에서는 두 차원을 함께 본다.

### 1.3 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 신원과 인증 | [Identity Fundamentals](../../security-fundamentals/pki-identity/identity-fundamentals.md), [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md) | 클라우드 신원 유형, 장기·임시 자격 증명, 콘솔과 프로그래밍 방식 접근(Programmatic Access)의 인증 차이 |
| 연합과 SSO | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md), [OAuth 2.0 & OIDC](../../security-fundamentals/pki-identity/oauth2-oidc.md), [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) | 조직 IdP와 클라우드 역할의 연결, 여러 계정·사업자로의 연합, 프로비저닝 |
| 워크로드 신원 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) | 실행 환경이 주는 서비스 신원, 메타데이터 서비스, 외부 워크로드의 토큰 교환 |
| 인가 모델 | [RBAC](../../security-fundamentals/access-control/rbac.md), [ABAC & PBAC](../../security-fundamentals/access-control/abac-pbac.md), [Policy Engines](../../security-fundamentals/access-control/policy-engines.md) | 클라우드 정책 문서의 구성, 여러 정책의 결합과 평가, 조직 수준 상한 |
| 최소 권한과 특권 접근 | [Least Privilege](../../security-fundamentals/access-control/least-privilege.md), [PAM](../../security-fundamentals/access-control/pam.md) | 최고 권한 계정, 클라우드 관리 접근 경로, 권한 분석 기능 |
| 신원·인가 공격 | [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md), [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md) | 정책 수정·역할 전달(Role Passing)을 통한 권한 상승, 교차 계정 신뢰 오용, 연합 신뢰 변조 |

- 일반 개념은 다시 설명하지 않고 링크한다. 이 하위 영역의 문서는 "클라우드에서 무엇이 달라지는가"와 "누가 그 통제를 맡는가"에 집중한다.
- 관리 평면이 무엇이고 왜 핵심 신뢰 경계인지는 [Management Plane Security](../fundamentals/management-plane-security.md)에 있다.

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud IAM Fundamentals](cloud-iam-fundamentals.md) | 클라우드 신원 유형(사람 사용자·그룹, 역할, 서비스 신원, 사업자 서비스 신원), 장기·임시 자격 증명, 계정·조직 구조와 관리 계정, 정책 유형(신원 기반·자원 기반·조직 수준 제한·신원·세션별 제한·조건 기반)과 사업자별 차이, 정책 평가 논리, 클라우드 환경의 식별·인증·인가, 책임 분담(사업자는 IAM 기능 제공, 고객은 신원·정책 설정) | 핵심 |
| 02 | [Cloud Federation & Workload Identity](cloud-federation-workload-identity.md) | 조직 IdP와 클라우드의 연합(SAML·OIDC), SSO·MFA를 어디서 적용하는가, 계정 프로비저닝과 회수, SaaS 테넌트의 신원 연동, 교차 계정 위임과 고객별 식별 조건, 실행 환경의 서비스 신원과 메타데이터 서비스, 외부 워크로드(배포 파이프라인 등)의 토큰 교환 | 핵심 |
| 03 | [Cloud Privileged Access](cloud-privileged-access.md) | 최고 권한 계정의 보호와 사용 제한, 관리 접근 경로(클라우드 관리: 콘솔·관리 API·명령줄 도구·SDK(Software Development Kit) / 운영체제 관리: RDP(Remote Desktop Protocol)·SSH(Secure Shell) / 저수준 관리: 직렬 콘솔(Serial Console) / 중계 접근: 점프 서버(Jump Server)·세션 관리(Session Management) 기능·브라우저 기반 관리 셸·VDI(Virtual Desktop Infrastructure)), 필요 시점 권한 부여와 승인, 비상 접근(Break-glass), 세션 기록과 검토(기록 수준은 사업자 기능마다 달라 별도 도구가 필요할 수 있음), 특권 계정·역할의 정기 검토 | 핵심 |
| 04 | [Cloud IAM Attacks](cloud-iam-attacks.md) | 권한 상승 경로(정책 수정·역할 전달·자원 생성을 통한 권한 획득), 장기 키 유출, 메타데이터 서비스 악용, Confused Deputy, 교차 계정 신뢰 오용, 연합 신뢰 변조, 백도어(Backdoor) 신원을 통한 지속성, 예방·탐지·시험 | 핵심 |

- 04의 공격 경로는 위협 모델(Threat Model)로 정리한 것이며 ATT&CK 기법과 일대일로 대응하지 않는다. Confused Deputy는 ATT&CK 기법명이 아니라 권한 있는 서비스가 요청자의 요청을 잘못 대리 수행하는 보안 문제이고, 연합 신뢰 변조는 설정 변경·서명 인증서(Signing Certificate)나 메타데이터 변조·IdP 계정 침해 등 여러 시나리오를 묶은 이름이다.
- **핵심 과정(01~04)**: 신원과 정책 모델을 먼저 이해하고, 외부 신원과 워크로드를 연결하는 방법과 특권 접근을 다룬 뒤, 그 구조에서 생기는 공격 경로로 넘어간다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 관리 평면과 IAM | [Management Plane Security](../fundamentals/management-plane-security.md)는 관리 평면의 구성과 위험, 보호 원칙, 이 하위 영역은 그 접근을 통제하는 신원·정책·특권 접근의 세부 |
| 연합 프로토콜 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md)·[OAuth 2.0 & OIDC](../../security-fundamentals/pki-identity/oauth2-oidc.md)는 프로토콜의 동작, 02는 클라우드 역할·계정과의 연결과 설정 실수 |
| 워크로드 신원 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md)는 워크로드 신원의 원리와 SPIFFE(Secure Production Identity Framework for Everyone) 같은 체계, 02는 클라우드 실행 환경의 서비스 신원과 토큰 교환, [Cloud Native Security](../cloud-native/README.md)는 Kubernetes 서비스 계정(Service Account)과 클러스터 내부 신원 |
| 특권 접근 | [PAM](../../security-fundamentals/access-control/pam.md)은 특권 접근 관리 일반, 03은 클라우드의 최고 권한 계정과 관리 접근 경로 |
| 비밀과 키 | 01·02는 자격 증명을 줄이고 임시화하는 신원 설계, [Data Protection](../data-protection/README.md)는 비밀 관리(Secrets Management) 서비스·키 관리(Key Management) 서비스·인증서 관리 |
| 공격 | [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md)는 클라우드 위협 지도와 대표 시나리오, 04는 신원·권한 경로의 세부 공격과 통제, [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md)는 피싱·자격 증명 공격 일반 |
| 탐지와 로그 | 04는 신원 공격의 탐지 신호, [Cloud Security Operations](../cloud-security-operations/README.md)는 로그 수집·탐지 규칙(Detection Rule)·대응 절차 |
| 사용 현황 가시성 | 02는 SaaS 신원 연동, [Data Protection Technologies 3.3 CASB](../../security-fundamentals/asset-data-security/data-protection-technologies.md#33-casb)는 CASB(Cloud Access Security Broker)의 이용 가시성·정책 집행(Policy Enforcement) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>신원·정책"] --> B["02<br>연합·워크로드"]
    A --> C["03<br>특권 접근"]
    B --> D["04<br>공격"]
    C --> D
    A --> D
```

텍스트 설명: 01의 신원 유형과 정책 평가가 나머지 문서의 바탕이다. 02는 01의 역할과 임시 자격 증명을 외부 IdP와 워크로드에 연결하고, 03은 01의 권한 가운데 가장 강한 것을 따로 다룬다. 04는 01~03의 구조에서 권한이 넓어지는 경로를 모은다.

### 권장 학습 우선순위

1. **무엇이 있고 무엇이 허용되는가** — 신원 유형, 계정 구조, 정책 평가 (01)
2. **누가 어디서 들어오는가** — 연합, 교차 계정 위임, 워크로드 신원 (02)
3. **가장 강한 권한** — 최고 권한 계정과 관리 접근 경로 (03)
4. **권한은 어떻게 넓어지는가** — 공격 경로와 예방·탐지·시험 (04)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 클라우드 접근 통제 | 지침 | *NIST SP 800-210* — 클라우드 시스템의 접근 통제(Access Control) 일반 지침. 서비스 모델(Service Model)별 접근 통제 고려사항 | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 보안 통제(Security Control) | 지침 | *NIST SP 800-53 Rev. 5* — 접근 통제, 식별과 인증(Identification and Authentication), 감사 관련 통제 | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 디지털 신원 | 지침 | *NIST SP 800-63-4* — Digital Identity Guidelines. 신원 확인(Identity Proofing), 인증, 연합의 요구사항과 보증 수준(Assurance Levels). 클라우드 권한 관리 전체의 표준은 아님 | [02](cloud-federation-workload-identity.md) |
| 신원 중심 설계 | 지침 | *NIST SP 800-207* — Zero Trust Architecture. 네트워크 위치만으로 신뢰를 주지 않고(위치는 요청 맥락의 하나), 사용자·장치·요청 자원·정책·환경 정보로 자원 접근을 판단하고 상황 변화에 따라 다시 평가하는 구조. 매 요청마다 재인증(Reauthentication)한다는 뜻은 아님 | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 연합 | 공개 표준 | *OASIS SAML 2.0*, *OpenID Connect Core 1.0* | [02](cloud-federation-workload-identity.md) |
| 토큰 교환 | IETF 표준 | *RFC 8693* — OAuth 2.0 Token Exchange. 인가 서버(Authorization Server)에서 토큰을 교환해 받는 프로토콜(대리·위임(Impersonation·Delegation) 포함). 외부 신원과의 신뢰 구성이나 사업자의 워크로드 연합 구현 전체를 정의하지는 않음 | [02](cloud-federation-workload-identity.md) |
| 프로비저닝 | IETF 표준 | *RFC 7643*·*RFC 7644* — SCIM(System for Cross-domain Identity Management) 스키마와 프로토콜. 사용자·그룹 정보의 생성·수정·조회·삭제를 위한 프로비저닝 표준이며 인증·인가 프로토콜이 아님(자체 인증 방식을 정의하지 않고 기존 HTTP 인증·인가에 의존) | [02](cloud-federation-workload-identity.md) |
| 클라우드 보안 통제 | 국제표준 | *ISO/IEC 27017* — 클라우드 서비스의 정보보안 통제 지침(접근 통제와 관리자 운영 관련 고객·사업자 지침 포함) | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 통제 기준 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1 — 신원·접근 관리 영역의 통제와 사업자·고객 책임 안내 | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 설정 기준 | 업계 지침 | CIS Benchmarks — 사업자별 클라우드 기반 설정 기준의 신원·접근 관련 권고(대상 서비스와 판은 문서마다 명시) | [01](cloud-iam-fundamentals.md), [03](cloud-privileged-access.md) |
| 공격 지식 | 업계 지식베이스 | MITRE ATT&CK Enterprise — Identity Provider·IaaS(Infrastructure as a Service)·SaaS 플랫폼의 계정·자격 증명·권한 관련 기법 | [04](cloud-iam-attacks.md) |

- 성격 열의 구분: **지침**은 정부 기관의 권고, **국제표준**은 ISO/IEC 표준, **공개 표준**·**IETF 표준**은 표준 기구의 규격, **업계 지침**·**업계 지식베이스**는 업계 단체의 자료다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 클라우드 사업자별 IAM 정책 언어(Policy Language)와 권한 평가 모델을 통일하는 범용 표준은 없다. *OASIS XACML 3.0* 같은 일반 접근 통제 정책 표준은 있지만 각 사업자의 고유 정책 모델과 평가 논리를 대체하지 않는다. 문서에서는 여러 사업자에 공통으로 나타나는 형태를 일반화해 설명하고, 특정 사업자의 동작은 예시로만 쓴다.
- 연합 프로토콜·토큰·SCIM의 상세 지위는 [PKI & Identity 3. 기준 표준](../../security-fundamentals/pki-identity/README.md#3-기준-표준)에 있다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **인증 방식·OAuth·OIDC·SAML·토큰의 프로토콜 동작** → [PKI & Identity](../../security-fundamentals/pki-identity/README.md)
- **RBAC·ABAC·ReBAC(Relationship-Based Access Control)·정책 엔진·PAM 일반** → [Access Control](../../security-fundamentals/access-control/README.md)
- **관리 평면의 구성과 보호 원칙** → [Management Plane Security](../fundamentals/management-plane-security.md)
- **Kubernetes 서비스 계정·클러스터 RBAC·서비스 메시 신원** → [Cloud Native Security](../cloud-native/README.md)
- **비밀 관리 서비스, 키 관리 서비스(KMS:Key Management Service), 인증서 관리** → [Data Protection](../data-protection/README.md)
- **보안 그룹(Security Group)·사설 엔드포인트(Private Endpoint)처럼 네트워크로 접근을 제한하는 통제** → [Cloud Network Security](../network-security/README.md)
- **신원 관련 로그 수집·탐지 규칙·사고 대응(Incident Response) 절차** → [Cloud Security Operations](../cloud-security-operations/README.md)
- **IAM 설정의 지속 점검과 기준선(Baseline)** → [Cloud Posture & Compliance](../posture-compliance/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 클라우드 IAM 주제 |
|------|---------------------------|
| 5G | 5G 코어의 SBA(Service Based Architecture)에서는 NF(Network Function) Service Consumer와 NF Service Producer 사이의 서비스 접근 인가에 OAuth 2.0 기반 프레임워크를 쓴다(*3GPP TS 33.501 V19.7.0 (Release 19)*). NRF(Network Repository Function)가 인가 서버, Consumer가 OAuth 2.0 Client, Producer가 Resource Server이며 Client Credentials Grant와 JWT(JSON Web Token) 형식의 Access Token을 쓴다. 모든 SBA 메시지에 일률적으로 적용되지는 않으며, 토큰 기반 인가를 쓰지 않으면 Producer의 로컬 정책으로 인가하는 경로도 있다. 클라우드에 배치한 NF는 클라우드 자원·관리 API 접근을 위한 클라우드 IAM과 NF 서비스 접근을 위한 3GPP 인가 체계를 **별개의 체계로 각각** 적용·운영한다 → [OAuth 2.0 · OpenID Connect 3.9 5G SBA의 OAuth 2.0](../../security-fundamentals/pki-identity/oauth2-oidc.md#39-5g-sba의-oauth-20), [5G Security](../../5g-security/README.md) |
| AI | 모델 학습·서빙 서비스와 AI 에이전트가 쓰는 서비스 신원, 외부 모델 API 키는 서비스 접근의 한 형태다 → [AI Security](../../ai-security/README.md) |
| Web·API | 클라우드 API 게이트웨이와 서버리스 백엔드의 인가, 사용자 토큰과 서비스 신원의 구분 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
