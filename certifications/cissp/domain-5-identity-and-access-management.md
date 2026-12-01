# Domain 5. Identity and Access Management (IAM)

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

ISC2 CISSP 시험 Domain 5의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
IAM(Identity and Access Management)은 **누구인지 확인하고(식별·인증), 무엇을 할 수 있는지 정하고(인가), 그 권한을 계정이 사라질 때까지 관리하는(수명주기)** 영역이다.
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

## 2. 목표별 내용

### 5.1 Control physical and logical access to assets

보호 대상이 데이터든 건물이든 접근 통제는 같은 질문에 답한다. **누가, 무엇에, 어떤 조건으로** 접근할 수 있는가.
물리적 접근(출입)과 논리적 접근(계정·권한)은 함께 설계한다. 한쪽이 약하면 다른 쪽 통제를 우회할 수 있다. 예를 들어 전산실에 들어갈 수 있으면 서버 콘솔로 계정 통제를 건너뛸 수 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.1.1 Information | 데이터 자체의 읽기·수정·삭제 권한. 데이터 분류 등급에 맞춰 접근 범위를 정한다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), Asset & Data Security (작성 예정) |
| 5.1.2 Systems | 서버·OS(Operating System)·데이터베이스의 로그인과 관리 권한. 관리자 권한은 PAM(Privileged Access Management)으로 따로 통제한다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.1.3 Devices | 노트북·모바일·IoT(Internet of Things) 기기의 접속 허용 여부. 기기 상태와 신뢰 수준을 접근 조건에 넣는다 | [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md) |
| 5.1.4 Facilities | 건물·전산실·보관실 출입 통제 | Physical Security (작성 예정) |
| 5.1.5 Applications | 애플리케이션 안의 기능·데이터 단위 인가. 서버 측에서 요청마다 확인한다 | [Access Control in Practice](../../security-fundamentals/access-control/access-control-in-practice.md), [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md) |
| 5.1.6 Services | API(Application Programming Interface)·마이크로서비스·워크로드 사이의 서비스 간 접근. 사람이 아닌 주체에도 신원을 준다 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) |

### 5.2 Design identification and authentication strategy (e.g., people, devices, and services)

사람·기기·서비스마다 신원을 어떻게 만들고, 무엇으로 증명하게 할지 정하는 설계 목표다.
식별(누구라고 주장)과 인증(그 주장을 증명)을 구분하고, 인증 강도, 인증 이후의 세션, 자격 증명 보관까지 하나의 전략으로 묶는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.2.1 Groups and Roles | 권한을 개인이 아니라 그룹·역할에 부여해 관리 단위를 줄인다 | [RBAC](../../security-fundamentals/access-control/rbac.md), [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |
| 5.2.2 AAA (MFA, password-less) | AAA(Authentication, Authorization and Accounting)는 인증·인가·기록(책임 추적)을 한 체계로 본다. MFA(Multi-Factor Authentication)와 패스워드리스 인증이 인증 강도를 높인다 | [Identity Fundamentals](../../security-fundamentals/pki-identity/identity-fundamentals.md), [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md), [FIDO2 · WebAuthn · Passkey](../../security-fundamentals/pki-identity/fido2-webauthn-passkey.md) |
| 5.2.3 Session management | 인증 이후 세션을 언제 만들고, 얼마나 유지하고, 어떻게 끝낼지 정한다 | [Session & Token Lifecycle](../../security-fundamentals/pki-identity/session-token-lifecycle.md) |
| 5.2.4 Registration, proofing, and establishment of identity | 처음 등록할 때 실제 그 사람이 맞는지 확인(신원 증명)한 뒤 계정과 자격 증명을 발급한다 | [Identity Fundamentals](../../security-fundamentals/pki-identity/identity-fundamentals.md), [Digital Credentials](../../security-fundamentals/pki-identity/digital-credentials.md) |
| 5.2.5 Federated Identity Management | FIM(Federated Identity Management)은 다른 조직·도메인의 IdP(Identity Provider)가 수행한 인증을 신뢰해 받아들인다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.2.6 Credential management systems (Password vault) | 비밀번호·키 같은 자격 증명을 안전하게 보관·교체·회수한다. 특권 계정 비밀번호는 금고(Vault)에서 꺼내 쓰고 사용 후 교체한다 | [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.2.7 Single sign-on | SSO(Single Sign-On)는 한 번의 인증으로 여러 서비스에 접근하게 한다. 편의가 커지는 만큼 최초 인증과 세션 보호가 중요해진다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.2.8 Just-In-Time | JIT(Just-In-Time)는 필요한 순간에 계정이나 권한을 만든다. 연합 인증의 첫 로그인 때 계정을 자동 생성하는 방식과, 특권을 기한부로 부여하는 방식이 있다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md), [PAM](../../security-fundamentals/access-control/pam.md) |

### 5.3 Federated identity with a third-party service

외부 IdP나 외부 서비스와 신원을 연합하는 목표다. 신뢰의 근거(IdP의 서명과 메타데이터 검증)는 같지만, 신원 원본이 어디에 있느냐에 따라 구성이 달라진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.3.1 On-premise | 조직 내부 디렉터리·IdP를 신원 원본으로 두고 외부 서비스와 연합한다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md), [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 5.3.2 Cloud | 클라우드 IdP를 신원 원본으로 쓰고 SaaS(Software as a Service)와 연합한다 | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md), [Cloud IAM](../../cloud-security/iam/README.md) (작성 예정) |
| 5.3.3 Hybrid | 온프레미스 디렉터리와 클라우드 IdP를 동기화하거나 연합해 함께 쓴다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |

### 5.4 Implement and manage authorization mechanisms

인증된 주체에게 무엇을 허용할지 판단하는 방식을 고르고 집행하는 목표다. 모델마다 **권한을 정하는 주체**가 다르다. 소유자(DAC), 시스템 정책(MAC), 역할(RBAC), 속성(ABAC), 일괄 규칙(Rule-based), 위험 신호(Risk-based)다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.4.1 Role-based access control | RBAC(Role-Based Access Control)는 직무 역할에 권한을 묶고, 사용자에게 역할을 준다 | [RBAC](../../security-fundamentals/access-control/rbac.md) |
| 5.4.2 Rule based access control | 요청한 주체가 누구인지와 상관없이 모든 요청에 같은 규칙을 적용한다. 방화벽 규칙, 접속 시간대 제한이 대표적이다. 역할에 따라 권한이 달라지는 RBAC와 구분한다 | 이 페이지에서 설명 |
| 5.4.3 Mandatory access control | MAC(Mandatory Access Control)는 시스템이 정한 보안 등급·레이블로 접근을 강제한다. 사용자가 권한을 바꿀 수 없다 | [DAC & MAC](../../security-fundamentals/access-control/dac-mac.md) |
| 5.4.4 Discretionary access control | DAC(Discretionary Access Control)는 객체 소유자가 다른 사용자에게 권한을 준다 | [DAC & MAC](../../security-fundamentals/access-control/dac-mac.md) |
| 5.4.5 Attribute-based access control | ABAC(Attribute-Based Access Control)는 주체·자원·환경 속성을 조합한 정책으로 판단한다 | [ABAC & PBAC](../../security-fundamentals/access-control/abac-pbac.md) |
| 5.4.6 Risk based access control | 위치, 기기 상태, 평소와 다른 행위 같은 위험 신호로 허용·추가 인증·차단을 정한다 | [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md), [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md) |
| 5.4.7 Access policy enforcement (PDP, PEP) | PDP(Policy Decision Point)가 허용 여부를 판단하고, PEP(Policy Enforcement Point)가 그 결과대로 요청을 막거나 통과시킨다 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md), [Policy Engines](../../security-fundamentals/access-control/policy-engines.md) |

### 5.5 Manage the identity and access provisioning lifecycle

계정은 만들 때보다 **바뀌고 남을 때** 위험해진다. 입사·이동·퇴사에 맞춰 권한을 주고 거두며, 정기 검토로 쌓인 권한을 걷어 내는 흐름이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.5.1 Account access review (user, system, service) | 사용자·시스템·서비스 계정의 권한이 아직 필요한지 정기적으로 확인하고, 필요 없는 권한을 회수한다 | [Least Privilege](../../security-fundamentals/access-control/least-privilege.md) |
| 5.5.2 Provisioning and deprovisioning | 입사 때 부여하고, 이동 때 조정하고, 퇴사 때 즉시 회수한다 | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md), [Least Privilege](../../security-fundamentals/access-control/least-privilege.md) |
| 5.5.3 Role definition and transition | 역할을 정의하고, 역할이 바뀐 사람에게 이전 역할의 권한이 남지 않게 한다(권한 누적 방지) | [RBAC](../../security-fundamentals/access-control/rbac.md) |
| 5.5.4 Privilege escalation (sudo, auditing) | 평소에는 낮은 권한으로 일하고 필요할 때만 권한을 올리며, 권한 상승 사용을 기록·감사한다 | [PAM](../../security-fundamentals/access-control/pam.md) |
| 5.5.5 Service accounts management | 사람이 아닌 계정에도 소유자를 지정하고, 최소 권한을 주고, 자격 증명을 주기적으로 교체한다 | [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md), [PAM](../../security-fundamentals/access-control/pam.md) |

### 5.6 Implement authentication systems

5.2의 전략을 실제 시스템으로 구현하는 목표다. 세부 목표는 따로 없다.
기업 내부에서는 디렉터리와 Kerberos가, 웹·클라우드에서는 SAML(Security Assertion Markup Language)·OIDC(OpenID Connect) 같은 연합 프로토콜이 주로 쓰인다.
원격 접속과 네트워크 장비 인증에는 RADIUS(Remote Authentication Dial-In User Service)·TACACS+(Terminal Access Controller Access-Control System Plus) 같은 AAA 프로토콜이 쓰인다.

| 구현 영역 | 관련 문서 |
|---|---|
| 디렉터리·Kerberos | [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md) |
| SAML·SSO | [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| OAuth 2.0·OIDC | [OAuth 2.0 · OpenID Connect](../../security-fundamentals/pki-identity/oauth2-oidc.md) |
| 인증 수단 | [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md) |
| RADIUS·TACACS+ | Network Security (작성 예정) |

## 3. 다른 도메인과의 연결

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 5.2 인증 전략 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션 | 인증서·전자서명 기반 인증은 PKI 위에서 동작한다 |
| 5.4 인가 메커니즘 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 설계 원칙, 3.2 보안 모델 | 최소 권한·직무 분리, Bell-LaPadula·Biba 같은 보안 모델이 MAC의 이론적 바탕이다 |
| 5.5 수명주기 | [Domain 1](domain-1-security-and-risk-management.md) 1.8 인적 보안 | 채용·이동·퇴사 절차가 계정 부여·회수의 출발점이다 |
| 5.5 수명주기 | [Domain 7](domain-7-security-operations.md) 7.4 보안 운영 기본 개념 | Need-to-know, 직무 분리, 특권 계정 관리 |
| 5.5.1 접근 검토 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.3 보안 프로세스 데이터 | 계정 관리 기록이 통제 평가의 근거가 된다 |
| 5.1.4 시설 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.9 시설 보안 통제, [Domain 7](domain-7-security-operations.md) 7.14 물리 보안 | 출입 통제의 설계와 운영 |
| 5.6 인증 시스템 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.7 암호 해독 공격 | Pass the hash, Kerberos 악용은 인증 시스템을 노린다 → [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md) |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 5.1 | 6 | 5 | 0 | 1 (5.1.4 Physical Security) |
| 5.2 | 8 | 8 | 0 | 0 |
| 5.3 | 3 | 3 | 0 | 0 |
| 5.4 | 7 | 6 | 1 (5.4.2) | 0 |
| 5.5 | 5 | 5 | 0 | 0 |
| 5.6 | 0 | 목표 단위 연결 | 0 | RADIUS·TACACS+ (Network Security) |
| 합계 | 29 | 27 | 1 | 1 |

5.1.1은 문서가 연결되어 있지만 데이터 분류 내용은 Asset & Data Security (작성 예정)에서 보강한다. 5.3.2의 클라우드 IdP 설정은 Cloud IAM (작성 예정)에서 다룬다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [PKI & Identity](../../security-fundamentals/pki-identity/README.md), [Access Control](../../security-fundamentals/access-control/README.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
