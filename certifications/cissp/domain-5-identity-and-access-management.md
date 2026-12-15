# Domain 5. Identity and Access Management (IAM)

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

ISC2 CISSP 시험 Domain 5의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
IAM(Identity and Access Management)은 **누구인지 확인하고(식별(Identification)·인증(Authentication)), 무엇을 할 수 있는지 정하고(인가(Authorization)), 그 권한을 계정이 사라질 때까지 관리하는(수명주기)** 영역이다.
지식베이스에서는 [PKI & Identity](../../security-fundamentals/pki-identity/README.md)가 식별·인증을, [Access Control](../../security-fundamentals/access-control/README.md)이 인가와 권한 관리를 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["5.1<br>자산 접근 통제<br>무엇을 보호하나"] --> B["5.2<br>식별·인증 전략<br>누구인가"]
    B --> C["5.3<br>제3자 연합 신원"]
    B --> D["5.6<br>인증 시스템 구현"]
    B --> E["5.4<br>인가 메커니즘<br>무엇을 할 수 있나"]
    F["5.5<br>신원·접근 수명주기<br>부여·변경·검토·회수"] --> B
    F --> E
```

5.1은 보호할 대상(정보·시스템·기기·시설·애플리케이션·서비스)을 정한다. 그 대상에 접근하려는 주체를 어떻게 식별하고 인증할지가 5.2다.
5.2의 전략은 외부 서비스와의 연합(5.3)과 실제 인증 시스템(5.6)으로 구현된다. 인증된 주체에게 무엇을 허용할지는 5.4의 인가 메커니즘이 판단한다.
5.5는 이 전체를 시간 축에서 관리한다. 계정과 권한을 만들고, 바꾸고, 정기적으로 검토하고, 회수하는 일이 인증(5.2)과 인가(5.4) 양쪽에 걸친다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 5.1 Control physical and logical access to assets

보호 대상이 데이터든 건물이든 접근 통제는 같은 질문에 답한다. **누가, 무엇에, 어떤 조건으로** 접근할 수 있는가.
물리적 접근(출입)과 논리적 접근(계정·권한)은 함께 설계한다. 물리적 접근 통제가 약하면 서버 콘솔이나 부팅 매체 등을 통해 논리적 접근 통제를 우회할 가능성이 생긴다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.1.1 Information | 데이터 자체의 읽기·수정·삭제 권한. 데이터 분류 등급에 맞춰 접근 범위를 정한다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), [Data Classification & Handling 5.3 분류와 접근 통제](../../security-fundamentals/asset-data-security/data-classification.md#53-분류와-접근-통제) |
| 5.1.2 Systems | 서버·OS(Operating System)·데이터베이스의 로그인과 관리 권한. 관리자 권한은 PAM(Privileged Access Management) 같은 수단으로 따로 통제한다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.1.3 Devices | 노트북·모바일·IoT(Internet of Things) 기기의 접속 허용 여부. 기기 상태와 신뢰 수준을 접근 조건에 넣는다 | [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md) |
| 5.1.4 Facilities | 건물·전산실·보관실 출입 통제 | [Physical Security](../../security-fundamentals/physical-security/README.md) — [Perimeter & Internal Controls](../../security-fundamentals/physical-security/perimeter-internal-controls.md) |
| 5.1.5 Applications | 애플리케이션 안의 기능·데이터 단위 인가. 서버 측에서 요청마다 확인한다 | [Access Control in Practice](../../security-fundamentals/access-control/access-control-in-practice.md), [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md) |
| 5.1.6 Services | API(Application Programming Interface)·마이크로서비스·워크로드 사이의 서비스 간 접근. 사람이 아닌 주체에도 신원을 준다 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) |

### 5.2 Design identification and authentication strategy (e.g., people, devices, and services)

사람·기기·서비스마다 신원을 어떻게 만들고, 무엇으로 증명하게 할지 정하는 설계 목표다.
식별(누구라고 주장)과 인증(그 주장을 증명)을 구분하고, 인증 강도, 인증 이후의 세션, 자격 증명(Credential) 보관까지 하나의 전략으로 묶는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.2.1 Groups and Roles | 권한을 개인이 아니라 그룹·역할에 부여해 관리 단위를 줄인다 | [RBAC](../../security-fundamentals/access-control/rbac.md), [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |
| 5.2.2 Authentication, Authorization and Accounting (AAA) (e.g., multi-factor authentication (MFA), password-less authentication) | AAA(Authentication, Authorization and Accounting)는 인증·인가·사용 내역 기록을 통합해 다루는 체계다. Accounting 기록은 감사와 책임추적성(Accountability)의 근거가 된다. MFA(Multi-Factor Authentication)와 패스워드리스 인증은 AAA의 인증 부분에 속하는 방식·강도를 다룬다 | [Identity Fundamentals](../../security-fundamentals/pki-identity/identity-fundamentals.md), [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md), [FIDO2 · WebAuthn · Passkey](../../security-fundamentals/pki-identity/fido2-webauthn-passkey.md) |
| 5.2.3 Session management | 인증 이후 세션을 언제 만들고, 얼마나 유지하고, 어떻게 끝낼지 정한다 | [Session & Token Lifecycle](../../security-fundamentals/pki-identity/session-token-lifecycle.md) |
| 5.2.4 Registration, proofing, and establishment of identity | 등록할 때 신원 증명(Identity Proofing)으로 신청자가 제시한 신원 증거(Identity Evidence)와 속성을 확인·검증해 신원을 확립한 뒤 계정과 자격 증명을 발급한다 | [Identity Fundamentals 2.3 신원 증명·인증·연합 — 서로 다른 세 기능](../../security-fundamentals/pki-identity/identity-fundamentals.md#23-신원-증명인증연합--서로-다른-세-기능), [Digital Credentials](../../security-fundamentals/pki-identity/digital-credentials.md) |
| 5.2.5 Federated Identity Management (FIM) | FIM(Federated Identity Management)은 다른 조직·도메인의 IdP(Identity Provider)가 발행한 인증 결과와 신원 속성을 신뢰 관계(Trust Relationship)에 따라 검증해 받아들인다. 프로토콜에 따라 발급자(Issuer), 대상(Audience), 서명·키, 메타데이터, 유효기간 등을 확인한다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.2.6 Credential management systems (e.g., Password vault) | 비밀번호·키·토큰 같은 자격 증명을 안전하게 보관하고 접근을 통제하며, 정책에 따라 교체·회수한다. 특권 계정 자격 증명은 금고(Vault)로 중앙 관리하고 사용 이력을 남길 수 있다 | [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.2.7 Single sign-on (SSO) | SSO(Single Sign-On)는 한 번의 인증으로 여러 서비스에 접근하게 한다. 편의가 커지는 만큼 최초 인증과 세션 보호가 중요해진다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.2.8 Just-In-Time | JIT(Just-In-Time)는 필요한 순간에 계정이나 권한을 생성·부여한다. 연합 인증의 첫 로그인 때 계정을 자동 생성하는 JIT Provisioning과, 관리 작업에 필요한 특권을 일정 시간만 부여하는 JIT Privileged Access가 있다. 앞은 계정 프로비저닝, 뒤는 권한 부여·상승이다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md), [PAM](../../security-fundamentals/access-control/pam.md) |

### 5.3 Federated identity with a third-party service

외부 IdP나 외부 서비스와 신원을 연합하는 목표다. 신뢰를 검증하는 방식은 같지만, 신원 원본(Authoritative Identity Source)이 어디에 있느냐에 따라 구성이 달라진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.3.1 On-premise | 조직 내부 디렉터리·IdP를 신원 원본으로 두고 외부 서비스와 연합한다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md), [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.3.2 Cloud | 클라우드 IdP를 신원 원본으로 쓰고 SaaS(Software as a Service)와 연합한다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.3.3 Hybrid | 온프레미스 디렉터리와 클라우드 IdP를 연동해 함께 운영한다. 계정·속성 동기화와 인증 연합은 별개의 기능이며, 둘 중 하나만 쓸 수도 있다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |

### 5.4 Implement and manage authorization mechanisms

인증된 주체에게 무엇을 허용할지 판단하는 방식을 고르고 집행하는 목표다. 모델마다 **판단의 기준**이 다르다. DAC(Discretionary Access Control)는 소유자, MAC(Mandatory Access Control)는 시스템 정책과 보안 레이블(Security Label), RBAC(Role-Based Access Control)는 역할, ABAC(Attribute-Based Access Control)는 속성, Rule-based는 미리 정의한 규칙, Risk-based는 위험 신호를 기준으로 판단한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.4.1 Role-based access control (RBAC) | RBAC는 직무 역할에 권한을 묶고, 사용자에게 역할을 준다 | [RBAC](../../security-fundamentals/access-control/rbac.md) |
| 5.4.2 Rule based access control | 미리 정의한 규칙과 요청 조건을 비교해 허용·거부한다. 방화벽(Firewall)의 IP(Internet Protocol) 주소·포트 규칙, 접속 시간대 제한이 대표적이다. 널리 합의된 단일 정의가 있는 용어는 아니며, 역할에 권한을 연결하는 RBAC와 구분되지만 함께 적용할 수도 있다 | 이 페이지에서 설명 |
| 5.4.3 Mandatory access control (MAC) | MAC는 시스템이 정한 보안 등급·레이블과 중앙 정책으로 접근을 강제한다. 일반 사용자는 객체의 보안 레이블이나 접근 정책을 임의로 바꿀 수 없다 | [DAC & MAC](../../security-fundamentals/access-control/dac-mac.md) |
| 5.4.4 Discretionary access control (DAC) | DAC는 객체 소유자가 다른 사용자에게 권한을 준다 | [DAC & MAC](../../security-fundamentals/access-control/dac-mac.md) |
| 5.4.5 Attribute-based access control (ABAC) | ABAC는 주체·자원·환경 속성을 조합한 정책으로 판단한다 | [ABAC & PBAC](../../security-fundamentals/access-control/abac-pbac.md) |
| 5.4.6 Risk based access control | 위치, 기기 상태, 평소와 다른 행위 같은 위험 신호를 평가해 접근을 허용하거나 추가 인증(Step-up Authentication)을 요구하거나 차단한다. 위험 신호는 추가 통제를 유도할 뿐 인증 요소를 대신하지 않는다 | [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md), [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md) |
| 5.4.7 Access policy enforcement (e.g., policy decision point, policy enforcement point) | PDP(Policy Decision Point)가 허용 여부를 판단하고, PEP(Policy Enforcement Point)가 그 결과대로 요청을 막거나 통과시킨다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), [Policy Engines](../../security-fundamentals/access-control/policy-engines.md) |

### 5.5 Manage the identity and access provisioning lifecycle

계정은 만들 때보다 **바뀌고 남을 때** 위험해진다. 입사·이동·퇴사에 맞춰 권한을 주고 거두며, 정기 검토로 쌓인 권한을 걷어 내는 흐름이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.5.1 Account access review (e.g., user, system, service) | 사용자·시스템·서비스 계정(Service Account)의 권한이 아직 필요한지 정기적으로 확인하고, 필요 없는 권한을 회수한다 | [Least Privilege](../../security-fundamentals/access-control/least-privilege.md) |
| 5.5.2 Provisioning and deprovisioning (e.g., on/off boarding and transfers) | 입사 때 필요한 권한을 부여하고, 이동 때 역할에 맞게 조정하며, 퇴사 때 계정·활성 세션·토큰·인증서·서비스 자격 증명을 지체 없이 비활성화하거나 회수한다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md), [Least Privilege](../../security-fundamentals/access-control/least-privilege.md) |
| 5.5.3 Role definition and transition (e.g., people assigned to new roles) | 역할을 정의하고, 역할이 바뀐 사람에게 이전 역할의 권한이 남지 않게 한다(권한 누적(Privilege Creep) 방지) | [RBAC](../../security-fundamentals/access-control/rbac.md) |
| 5.5.4 Privilege escalation (e.g., use of sudo, auditing its use) | 평소에는 낮은 권한으로 일하고 필요할 때만 권한을 올리며, 권한 상승 사용을 기록·감사한다 | [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.5.5 Service accounts management | 사람이 아닌 계정에도 책임 있는 소유자를 지정하고, 최소 권한을 주며, 자격 증명의 발급·보관·교체·폐기를 관리한다 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md), [Enterprise Identity 3.2 서비스 계정 관리](../../security-fundamentals/pki-identity/enterprise-identity.md#32-서비스-계정-관리), [Least Privilege 3.5 프로그램·서비스의 최소 권한](../../security-fundamentals/access-control/least-privilege.md#35-프로그램서비스의-최소-권한), [PAM](../../security-fundamentals/access-control/pam.md) |

### 5.6 Implement authentication systems

5.2의 전략을 실제 인증 시스템으로 구현하는 목표다. 현행 Outline에는 이 목표 아래 세부 항목이 없으며, 아래 표의 프로토콜은 이해를 돕는 예시이고 시험 목표의 공식 하위 목록이 아니다.
기업 내부에서는 디렉터리와 Kerberos가, 웹·클라우드에서는 SAML(Security Assertion Markup Language)·OIDC(OpenID Connect) 같은 연합 프로토콜이, 네트워크 접속과 장비 관리에는 RADIUS(Remote Authentication Dial In User Service)·TACACS+(Terminal Access Controller Access-Control System Plus) 같은 중앙 집중식 AAA 프로토콜이 주로 쓰인다.

| 구현 영역 | 역할 | 관련 문서 |
|---|---|---|
| 디렉터리·Kerberos | 기업 내부의 디렉터리 계정과 티켓 기반 인증 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |
| SAML·SSO | 조직 간 연합 인증과 SSO | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| OAuth 2.0·OIDC | OAuth 2.0은 인가 프레임워크(Authorization Framework)이고, OIDC는 그 위에 인증 계층을 얹은 것 | [OAuth 2.0 · OpenID Connect](../../security-fundamentals/pki-identity/oauth2-oidc.md) |
| 인증 수단 | 비밀번호·MFA·패스워드리스 같은 인증 방식 | [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md) |
| RADIUS·TACACS+ | RADIUS는 네트워크 접속 사용자의 인증·인가와 Accounting, TACACS+는 라우터·스위치 같은 네트워크 장비의 관리자 인증·명령 단위 인가(Command Authorization)·감사에 주로 쓰임 | [Network Access Control & Endpoint Security 3.3 AAA 프로토콜](../../security-fundamentals/network-security/network-access-control.md#33-aaa-프로토콜) |

## 3. 다른 도메인과의 연결

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 5.2 인증 전략 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션(Cryptographic Solutions) | 인증서·디지털 서명(Digital Signature) 기반 인증은 PKI(Public Key Infrastructure) 위에서 동작한다 |
| 5.4 인가 메커니즘 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 설계 원칙(Secure Design Principles), 3.2 보안 모델(Security Models) | 최소 권한·직무 분리(SoD:Separation of Duties)는 접근 통제의 설계 원칙(3.1)이고, Bell-LaPadula(기밀성(Confidentiality))와 Biba(무결성(Integrity))는 MAC과 연관되는 대표적인 보안 모델(3.2)이다 |
| 5.5 수명주기 | [Domain 1](domain-1-security-and-risk-management.md) 1.8 인적 보안(Personnel Security) | 채용·이동·퇴사 절차가 계정 부여·회수의 출발점이다 |
| 5.5 수명주기 | [Domain 7](domain-7-security-operations.md) 7.4 보안 운영(Security Operations) 기본 개념 | Need-to-know, 직무 분리, 특권 계정 관리(Privileged Account Management) |
| 5.5.1 접근 검토 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.3 보안 프로세스 데이터(Security Process Data) | 계정 관리 기록이 통제 평가의 근거가 된다 |
| 5.1.4 시설 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.9 시설 보안 통제(Security Control), [Domain 7](domain-7-security-operations.md) 7.14 물리 보안 | 출입 통제의 설계와 운영 |
| 5.6 인증 시스템 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.7 암호 해독 공격(Cryptanalytic Attacks) | Pass the hash와 Kerberos 악용은 암호 알고리즘 자체의 해독이라기보다 인증 자격 증명과 인증 프로토콜을 노리는 공격이며, Outline 3.7의 세부 항목(3.7.11 Pass the hash, 3.7.12 Kerberos exploitation)이다 → [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md) |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 5.1 | 6 | 6 | 0 | 0 |
| 5.2 | 8 | 8 | 0 | 0 |
| 5.3 | 3 | 3 | 0 | 0 |
| 5.4 | 7 | 6 | 1 (5.4.2) | 0 |
| 5.5 | 5 | 5 | 0 | 0 |
| 5.6 | 0 | 목표 단위 연결 | 0 | 0 |
| 합계 | 29 | 28 | 1 | 0 |

5.3.2는 [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md)로 연결되며, 클라우드 IdP 설정은 [Cloud IAM](../../cloud-security/iam/README.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [PKI & Identity](../../security-fundamentals/pki-identity/README.md), [Access Control](../../security-fundamentals/access-control/README.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
