# Identity-Centric Architecture (신원 중심 아키텍처)

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청

## 1. 개요 (What)

신원 중심 아키텍처(Identity-Centric Architecture)는 **접근 판단의 중심을 네트워크 위치가 아니라 "누가(어떤 사람·워크로드가), 어떤 기기로, 어떤 상황에서" 요청하는가에 두는 설계**다.
자원이 사내망, 여러 클라우드, SaaS(Software as a Service)에 흩어지면서, 모든 접근에 공통으로 걸 수 있는 거의 유일한 지점이 신원이 되었다. 업계에서는 이를 흔히 "신원이 새로운 경계(Identity is the new perimeter)"라고 표현한다.
이 말은 표준 용어가 아니라 비유다. 신원이 네트워크 경계를 대체한다는 뜻이 아니라, 접근 허용의 주된 판단 근거가 네트워크 위치에서 신원·권한·기기 상태(Device Posture)·요청 맥락으로 옮겨 간다는 뜻이다.

공항에 비유하면 이해가 쉽다. 공항 건물 안에 들어왔다고 아무 비행기나 탈 수 있지 않다. 탑승권(신원과 권한)을 탑승구마다 확인하고, 보안 검색(기기 상태)을 통과해야 하며, 의심스러운 신호가 있으면 추가 확인(재인증(Reauthentication))을 한다.

이 문서는 신원을 아키텍처의 중심에 놓을 때의 **구성과 배치**를 다룬다.
- 신원 원천과 SSO(Single Sign-On)를 어떻게 구성하는가 ([3.1 신원 원천](#31-신원-원천), [3.2 SSO를 아키텍처에 넣기](#32-sso를-아키텍처에-넣기))
- 조건부 접근을 어떻게 설계하는가 ([3.3 조건부 접근](#33-조건부-접근))
- 로그인 이후에도 판단을 이어 가는 지속적 접근 평가(Continuous Access Evaluation) ([3.4 지속적 접근 평가](#34-지속적-접근-평가))
- 기기를 판단 근거로 쓰는 기기 신뢰(Device Trust) ([3.5 기기 신뢰](#35-기기-신뢰))

인증 방식, 토큰, 세션 자체의 동작은 [PKI & Identity](../pki-identity/README.md)에, 인가(Authorization) 모델과 정책 엔진(Policy Engine)은 [Access Control](../access-control/README.md)에 있다. 여기서는 그 부품을 **어디에 어떻게 배치하는가**를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 신원이 경계가 되었나

| 변화 | 결과 |
|------|------|
| 자원이 여러 클라우드와 SaaS에 흩어짐 | 하나의 네트워크 경계로 감쌀 수 없다 |
| 사용자가 어디서나 접속 | 네트워크 위치가 신뢰의 근거가 되지 못한다 |
| 공격이 자격 증명(Credential) 탈취 중심으로 이동 | 정상 신원으로 들어온 공격은 네트워크 통제를 그대로 통과한다 |
| 서비스·자동화·AI 에이전트의 호출 증가 | 사람이 아닌 주체의 신원도 같은 원칙으로 다뤄야 한다 |

- 신원 중심 아키텍처는 [Zero Trust](zero-trust.md)의 원칙을 실제로 구현하는 주된 방법 중 하나다. *NIST SP 800-207*이 구현 접근으로 드는 강화된 신원 거버넌스(Enhanced Identity Governance)가 이 방향에 해당한다.
- 네트워크 통제를 버리는 것은 아니다. 방화벽(Firewall)과 네트워크 분리(Network Segmentation)는 [Defense in Depth](defense-in-depth.md)의 한 겹으로 계속 쓰고, 접근 허용의 **주된 근거**를 신원과 맥락으로 옮기는 것이다.
- *NIST SP 800-207*의 강화된 신원 거버넌스 접근에서도 정책의 핵심은 주체의 신원과 할당된 속성이며, 기기·자산 상태와 환경 요소가 최종 판단에 추가로 영향을 준다.

### 2.2 구성요소 지도

신원 중심 아키텍처는 여러 구성요소가 한 흐름으로 이어진다.

| 구성요소 | 역할 | 관련 문서 |
|----------|------|-----------|
| 신원 원천 | 사람·워크로드의 권위 있는 정보(누구인가, 소속, 역할) | [Identity Fundamentals](../pki-identity/identity-fundamentals.md) |
| IdP(Identity Provider) | 인증을 수행하고 다른 서비스에 신원을 전달 | [Federation & SSO](../pki-identity/federation-sso.md), [OAuth 2.0 & OIDC](../pki-identity/oauth2-oidc.md) |
| 인증 수단(Authenticator) | 비밀번호, MFA(Multi-Factor Authentication), 패스키, 인증서 | [Authentication Methods](../pki-identity/authentication-methods.md) |
| 정책 엔진(조건부 접근) | 신원·기기·맥락 신호를 모아 접근 여부와 조건을 결정 | [Policy Engines](../access-control/policy-engines.md) |
| 기기 관리·상태 | 기기의 관리 여부와 보안 상태를 판단 근거로 제공 | 이 문서 [3.5 기기 신뢰](#35-기기-신뢰) |
| 신호 공유(Shared Signals) | 계정 정지·세션 취소(Session Revoked)·위험 사건(Risk Events)을 서비스 사이에 전달 | [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md) |
| 애플리케이션(신뢰 당사자(Relying Party)) | IdP의 판단을 받아들이고, 자기 자원에 대한 인가를 수행 | [Access Control Fundamentals](../access-control/access-control-fundamentals.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자<br>기기"] --> IDP["IdP<br>인증"]
    SRC["신원 원천<br>디렉터리"] --> IDP
    DEV["기기 관리<br>상태 정보"] --> POL["조건부<br>접근 정책"]
    IDP --> POL
    POL --> APP["애플리케이션<br>자원별 인가"]
    APP --- S(["보안 이벤트<br>세션 취소·위험"]) --> IDP
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class S aux
```

텍스트 설명: 사용자는 기기에서 IdP로 인증하고, IdP는 디렉터리 같은 신원 원천의 정보를 바탕으로 사용자를 확인한다.
조건부 접근 정책은 IdP의 인증 결과와 기기 관리 시스템의 상태 정보를 함께 보고 접근을 허용할지, 어떤 조건을 붙일지 결정한다.
허용되면 애플리케이션이 자기 자원에 대한 인가를 다시 판단한다. 계정 정지·세션 취소·위험 사건 같은 보안 이벤트는 서비스와 IdP 사이에 공유되어, 이미 열린 세션도 다시 평가된다.

### 2.3 신원 평면은 가장 강하게 지킨다

신원이 경계가 되면, 신원 체계 자체가 **가장 가치 있는 공격 대상**이 된다. IdP 관리 권한, 토큰 서명 키(Token Signing Key), 연합 신뢰 설정을 얻은 공격자는 정상 사용자나 신뢰된 IdP로 가장해 다수의 연결 서비스에 접근할 수 있다.
실제 영향 범위는 서비스별 권한, 세션 정책, Assertion 검증 설정에 따라 달라지지만, 서명 키와 연합 신뢰 설정의 무단 변경은 연합 인증(Federated Authentication) 체계 전체에 영향을 줄 수 있다.

| 신원 평면의 자산 | 침해되면 |
|------------------|----------|
| IdP 관리자 권한 | 정책 변경, 예외 추가, 임의 계정 생성 |
| 토큰·Assertion 서명 키 | 어떤 사용자로든 위조된 신원 발급 |
| 연합 신뢰 설정 | 공격자의 IdP를 신뢰하도록 추가 |
| 신원 원천(디렉터리) 쓰기 권한 | 그룹·역할 변경으로 권한 상승(Privilege Escalation) |
| 계정 복구 절차 | 정상 사용자 계정 탈취(Account Takeover) |

- 그래서 신원 평면은 [Network Segmentation 3.5 관리망 분리](network-segmentation.md#35-관리망-분리)와 같은 수준으로 분리하고, 관리 작업은 피싱 저항(Phishing-Resistant) MFA·관리 전용 기기·변경 승인과 기록을 요구한다.
- 신원 평면은 [Defense in Depth 3.5 단일 실패 지점 제거](defense-in-depth.md#35-단일-실패-지점-제거)의 대표적인 침해 측면 SPOF(Single Point of Failure)다.

## 3. 상세 (Details)

### 3.1 신원 원천

신원 중심 설계의 출발점은 **사람과 워크로드가 누구인지에 대한 하나의 권위 있는 원천(Authoritative Source)**이다.

- **원천을 정한다**: 사람은 인사 시스템, 협력사는 계약 관리 시스템, 워크로드는 배포 플랫폼처럼 각 주체 유형의 원천을 정한다.
- **수명주기를 자동화한다**: 입사·이동·퇴사(Joiner·Mover·Leaver)에 따라 계정과 권한이 자동으로 만들어지고 바뀌고 회수되게 한다. 개념은 [Identity Fundamentals 3.3 신원 수명주기(Identity Lifecycle)](../pki-identity/identity-fundamentals.md#33-신원-수명주기)에, 자동화 규격 SCIM(System for Cross-domain Identity Management)은 [Enterprise Identity 2.5 SCIM — 계정 수명주기 자동화](../pki-identity/enterprise-identity.md#25-scim--계정-수명주기-자동화)에 있다.
- **우회 계정을 없앤다**: 애플리케이션마다 따로 만든 로컬 계정(Local Account), 공유 계정(Shared Account)은 IdP의 정책을 우회한다. 남겨야 하는 비상용 계정은 목록화하고 사용을 감시한다.

### 3.2 SSO를 아키텍처에 넣기

SSO는 사용자 편의 기능이기 전에 **보안 통제(Security Control)를 한곳에 모으는 구조**다.

| 얻는 것 | 이유 |
|---------|------|
| 일관된 인증 강도(Authentication Strength) | MFA·피싱 저항 인증(Phishing-Resistant Authentication)을 IdP 한곳에서 모든 애플리케이션에 적용 |
| 일관된 정책 | 조건부 접근 정책을 애플리케이션마다 따로 만들지 않는다 |
| 빠른 회수 | 퇴사·침해 시 IdP에서 한 번 막으면 연결된 애플리케이션 접근이 함께 막힌다 |
| 한곳의 기록 | 누가 언제 어느 애플리케이션에 들어갔는지 IdP 로그로 볼 수 있다 |

| 대가 | 대응 |
|------|------|
| IdP가 단일 실패 지점 | IdP 이중화(Redundancy), 장애 시 비상 접근(Break-glass Access) 절차 |
| IdP 침해 = 전체 침해 | 신원 평면 보호([2.3 신원 평면은 가장 강하게 지킨다](#23-신원-평면은-가장-강하게-지킨다)) |
| SSO 세션 탈취(Session Hijacking)의 영향이 큼 | 세션 결합(Session Binding), 짧은 세션, 민감한 작업의 재인증 |

설계 요점:
- **모든 애플리케이션을 SSO 뒤에 둔다.** SSO를 쓰면서 애플리케이션의 로컬 로그인을 켜 두면 IdP의 MFA와 정책을 우회하는 길이 남는다.
- **IdP 로그인은 시작일 뿐이다.** SSO로 신원이 전달되어도 각 애플리케이션은 자기 자원에 대한 인가를 직접 판단한다.
- 연합 인증의 동작과 검증은 [Federation & SSO](../pki-identity/federation-sso.md)에 있다.

### 3.3 조건부 접근

조건부 접근(Conditional Access)은 **여러 신호를 조합해 접근을 허용할지, 어떤 조건을 붙일지 결정하는 정책**이다. 표준 규격이 정한 프로토콜이나 기능 집합이 아니라 여러 IdP 제품이 제공하는 기능의 일반 명칭이며, 이름과 지원 범위는 제품마다 다르다.

| 신호 | 예 |
|------|----|
| 주체 | 사용자·그룹·역할, 사람인지 워크로드인지 |
| 인증 강도 | 비밀번호만, MFA, 피싱 저항 MFA |
| 기기 | 관리 기기(Managed Device) 여부, 보안 상태(패치·암호화·보안 에이전트) |
| 위치·네트워크 | 국가, 알려진 네트워크, 익명화 네트워크(Anonymization Network) 여부 |
| 위험 | 로그인 위험(평소와 다른 패턴), 사용자 위험(유출 자격 증명(Leaked Credentials) 탐지) |
| 대상 | 접근하려는 애플리케이션과 그 민감도 |

| 결정 | 예 |
|------|----|
| 허용 | 조건을 모두 만족 |
| 조건부 허용 | 추가 인증(Step-up) 요구, 기기 준수(Device Compliance) 조건 요구, 약관 동의 요구 |
| 제한된 허용 | 짧은 세션, 다운로드 금지, 읽기 전용 (제품의 세션 제어나 애플리케이션 권한 기능과 연계해 구현) |
| 차단 | 고위험 로그인, 허용되지 않은 국가, 오래된 인증 프로토콜(Legacy Authentication Protocol) |

정책 설계 요점:
- **애플리케이션을 민감도로 나눠 정책을 계층화한다.** 예: 일반 업무 앱은 MFA, 고객 데이터 앱은 피싱 저항 MFA + 관리 기기, 관리 콘솔은 그 위에 관리 전용 기기.
- **기본 정책은 넓게, 예외는 좁게.** 모든 사용자·모든 앱에 적용되는 기본 정책을 두고, 예외는 대상·기간·사유를 기록한다. 예외 목록은 공격자가 가장 먼저 찾는 곳이다.
- **오래된 인증 프로토콜을 막는다.** MFA를 지원하지 않는 인증 방식(예: 기본 인증(Basic Authentication)을 쓰는 구형 메일 프로토콜)이 열려 있으면 조건부 접근을 우회한다.
  차단 전에 실제 사용 여부를 로그로 확인하고 대체 인증 방식으로 옮기며, 남겨야 하는 서비스 계정(Service Account)은 별도 통제와 예외 기록으로 관리하고 사용을 계속 감시한다.
- **기록 모드로 먼저 시험한다.** 정책을 차단 없이 적용해 영향을 본 뒤 집행으로 바꾼다.
- 위치 신호는 보조 근거다. 위치만으로 허용하면 위치 기반 신뢰로 돌아간다.

### 3.4 지속적 접근 평가

로그인 시점에 한 번 판단하고 끝나면, 그 뒤에 생긴 변화(계정 정지, 기기 침해, 권한 회수)가 반영되지 않는다. 지속적 접근 평가는 **세션이 열려 있는 동안에도 판단을 이어 가는 구조**다.

| 방법 | 동작 | 한계 |
|------|------|------|
| 짧은 토큰 수명 | 접근 토큰(Access Token)을 짧게 두고 갱신 때마다 다시 판단 | 수명 안에서는 변화가 반영되지 않는다 |
| 갱신 시 재평가 | 갱신 토큰(Refresh Token)으로 새 토큰을 받을 때 정책을 다시 적용 | 갱신 주기에 의존 |
| 이벤트 기반 회수 | 계정 정지·세션 취소·위험 사건을 이벤트로 받아 즉시 반영 | 이벤트를 받은 서비스가 실제로 세션을 끊어야 한다 |
| 민감 작업 재인증 | 결제·권한 변경·대량 내보내기 전에 다시 인증 | 사용자 부담, 적용 범위 설계 필요 |

- 이벤트 기반 회수에 쓰이는 OpenID Foundation의 SSF(Shared Signals Framework)와 CAEP(Continuous Access Evaluation Profile)·RISC(Risk Incident Sharing and Coordination)는 [Session & Token Lifecycle 3.6 강제 종료가 필요한 사건](../pki-identity/session-token-lifecycle.md#36-강제-종료가-필요한-사건)에 정리되어 있다.
- 이 규격들은 보안 상태 변화 이벤트의 전달과 표현을 정의한다. 이벤트를 받는 것만으로 접근이 자동 차단되지는 않으며, 받는 쪽이 이벤트를 해석해 자기 정책에 따라 세션 종료, 토큰 폐기(Token Revocation), 재인증 요구 같은 조치를 해야 한다.
- 그래서 아키텍처에서 중요한 것은 **누가 이벤트를 보내고, 누가 받아서 무엇을 하는가**를 정하는 것이다. 이벤트 수신을 구현하지 않은 애플리케이션은 계정이 정지되어도 기존 세션을 유지한다.
- 재인증 주기의 기준은 [Session & Token Lifecycle 5.1 NIST SP 800-63B-4의 재인증 기준](../pki-identity/session-token-lifecycle.md#51-nist-sp-800-63b-4의-재인증-기준)에 있다.

### 3.5 기기 신뢰

같은 사람이라도 관리되는 업무 기기와 출처를 모르는 기기에서의 요청은 위험이 다르다. 기기 신뢰는 **기기의 신원과 상태를 접근 판단의 근거로 쓰는 것**이다.

| 요소 | 의미 | 예 |
|------|------|----|
| 기기 신원(Device Identity) | 이 기기가 어떤 기기인지 확인 | 기기 인증서(Device Certificate), 하드웨어에 묶인 키(TPM:Trusted Platform Module 등) |
| 관리 상태 | 조직이 관리하는 기기인지 | MDM(Mobile Device Management) 등록 여부 |
| 보안 상태 | 지금 안전한 상태인지 | 운영체제 버전·패치, 디스크 암호화, 보안 에이전트 동작, 탈옥·루팅 여부 |
| 결합 | 자격 증명이 이 기기에 묶여 있는지 | 기기 고정 패스키(Device-bound Passkey), 기기 결합 세션(Device-bound Session) |

- **상태 정보의 신뢰도를 따진다.** 기기 안의 소프트웨어가 스스로 보고하는 상태는 기기가 침해되면 위조될 수 있다. TPM 같은 하드웨어 신뢰점(Hardware Root of Trust)에 묶인 키와 플랫폼 측정값(Platform Measurements)을 이용한 원격 증명(Attestation)이 더 강한 근거가 될 수 있다.
  다만 TPM이 있다고 기기 전체가 안전하다는 뜻은 아니다. 증명 결과의 신뢰성은 측정 체인(Chain of Measurements), 비교할 기준값(Reference Values), 증명을 검증하는 절차와 그 결과에 대한 정책 적용에 달려 있다.
- **관리하지 않는 기기(Unmanaged Device)는 제한된 접근으로.** 개인 기기(BYOD:Bring Your Own Device)나 협력사 기기는 브라우저 기반 포털, 다운로드 금지, 짧은 세션 같은 제한된 방식으로 접근시킨다([Zero Trust 3.3 배치 모델](zero-trust.md#33-배치-모델)).
- **훔친 토큰을 다른 기기에서 못 쓰게 한다.** 세션·토큰을 기기에 결합하면 탈취한 쿠키를 다른 기기에서 재사용하기 어려워진다. 방식은 [Session & Token Lifecycle 3.3 사용 — 훔친 세션을 쓰기 어렵게](../pki-identity/session-token-lifecycle.md#33-사용--훔친-세션을-쓰기-어렵게)에 있다.

### 3.6 사람이 아닌 신원

서비스, 배치 작업(Batch Job), CI/CD(Continuous Integration/Continuous Delivery) 파이프라인, AI 에이전트도 같은 원칙으로 다룬다.

- 장기 비밀키(Long-lived Secret) 대신 플랫폼이 발급하는 짧은 수명의 워크로드 신원을 쓴다. 방식은 [Workload Identity](../pki-identity/workload-identity.md)에 있다.
- 워크로드에도 조건을 붙인다. 예: 이 파이프라인의 신원은 지정 저장소의 지정 브랜치에서 실행될 때만 운영 배포 권한을 얻는다.
- 사용자를 대신해 동작하는 AI 에이전트는 **에이전트 자신의 신원과 위임한 사용자의 권한을 함께** 나타내고 판단한다. 사용자의 신원을 그대로 복제하지 않는다.
  에이전트마다 고유한 신원을 주고, 어떤 사용자·조직이 작업을 시작했는지 추적하며, 위임할 때마다 권한 범위를 줄인다(Attenuation). 하위 에이전트(Sub-agent)나 후속 서비스(Downstream Service)가 상위 주체보다 넓은 권한을 주장할 수 없게 하고, 작업이 없을 때는 상시 권한을 두지 않고 필요한 때 짧게만 준다.
  예: 사용자가 문서 요약을 맡기면 에이전트는 그 작업에 필요한 문서 읽기 권한만 위임받고, 하위 에이전트는 그중 특정 문서 범위만 받으며, 작업이 끝나면 임시 권한과 토큰이 만료·회수된다.

### 3.7 특권 신원

관리자 신원은 신원 중심 아키텍처에서 가장 엄격한 정책을 받는다.

- 일상 업무 계정과 관리자 계정을 분리하고, 관리자 계정은 관리 전용 기기와 피싱 저항 MFA로만 쓴다.
- 상시 관리자 권한 대신 필요할 때 승인을 받아 일정 시간만 쓰는 방식(JIT:Just-In-Time)을 쓴다.
- 특권 계정의 계층 분리는 [Enterprise Identity 3.1 특권 계정 분리 — 계층 모델](../pki-identity/enterprise-identity.md#31-특권-계정-분리--계층-모델)에, 특권 접근 관리는 [PAM](../access-control/pam.md)에 있다.

### 3.8 어디에 쓰이는가

| 영역 | 신원 중심 설계 |
|------|----------------|
| 사내 업무·SaaS | IdP 하나로 모든 업무 앱 SSO, 앱 민감도별 조건부 접근, 퇴사 시 일괄 회수 |
| Cloud | 사람의 콘솔 접근은 IdP 연합으로만, 워크로드는 플랫폼 발급 신원, 장기 접근 키(Long-lived Access Key) 제거 → [Cloud Security](../../cloud-security/README.md) |
| 개발·배포 | 파이프라인의 OIDC(OpenID Connect) 기반 워크로드 신원, 배포 권한에 저장소·브랜치 조건 |
| 5G | NF(Network Function) 간 호출에서 인증서 기반 상호 인증(Mutual Authentication)으로 NF 신원을 확인하고, 토큰으로 서비스 접근을 인가 → [5G Security](../../5g-security/README.md) |
| AI | 에이전트의 신원과 위임 사용자 권한을 함께 판단, 도구 호출마다 사용자 권한으로 인가 → [Threat Modeling in Practice 3.4 AI 시스템](../threat-modeling/threat-modeling-in-practice.md#34-ai-시스템) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| SSO를 도입하고 로컬 로그인을 남김 | IdP의 MFA·정책 우회 | 로컬 로그인 비활성화, 비상 계정만 목록화·감시 |
| 조건부 접근 예외가 넓고 오래 남음 | 예외 대상이 공격 경로 | 예외에 대상·기간·사유, 정기 검토 |
| 오래된 인증 프로토콜 허용 | MFA를 요구하지 않는 경로로 우회 | 레거시 인증(Legacy Authentication) 차단 |
| 로그인 시점에만 판단 | 정지·침해 후에도 세션 유지 | 짧은 토큰, 갱신 시 재평가, 이벤트 기반 회수 |
| 이벤트를 보내기만 하고 받는 쪽 구현 없음 | 회수가 실제로 일어나지 않음 | 수신 애플리케이션의 세션 종료 동작을 시험 |
| 기기 상태를 자기 보고 값만으로 신뢰 | 침해 기기가 정상으로 보임 | 하드웨어 기반 증명(Hardware-based Attestation), 기기 결합 자격 증명 |
| IdP 관리 권한을 일반 관리자와 함께 관리 | IdP 침해 = 전체 침해 | 신원 평면 분리, 피싱 저항 MFA, 변경 승인 |
| 연합 신뢰 설정 변경을 감시하지 않음 | 공격자 IdP 추가로 위조 신원 | 연합·서명 키 설정 변경 경보 |
| 계정 복구 절차가 약함 | 강한 MFA를 복구 절차로 우회 | 복구에도 동등 이상의 신원 확인 |
| 워크로드·에이전트를 사람 정책에서 제외 | 장기 키·넓은 권한의 비인간 주체 | 워크로드 신원, 조건부 권한, 위임 범위 제한 |
| IdP 판단만 믿고 애플리케이션 인가 생략 | 인증된 사용자가 남의 자원에 접근 | 애플리케이션의 자원별 인가 |

점검 시 확인할 것: 신원 원천과 수명주기 자동화, SSO 적용 범위와 로컬 로그인 잔존, 조건부 접근 정책 계층과 예외 목록, 레거시 인증 차단, 지속적 평가 방식(토큰 수명·이벤트 수신), 기기 신뢰 근거의 강도, 비관리 기기(Unmanaged Device) 접근 방식, IdP 관리 권한·서명 키·연합 설정 보호와 변경 감시, 계정 복구 절차, 비인간 신원(Non-Human Identity) 정책.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 보증 수준과 자원 민감도 연결

*NIST SP 800-63-4*는 신원 증명 보증 수준(IAL:Identity Assurance Level), 인증 보증 수준(AAL:Authentication Assurance Level), 연합 보증 수준(FAL:Federation Assurance Level)을 나눠 정의한다. 개념은 [Identity Fundamentals 5.1 NIST SP 800-63-4의 보증 수준](../pki-identity/identity-fundamentals.md#51-nist-sp-800-63-4의-보증-수준)에 있다.

세 수준은 서로 대체하지 않는다. IAL이 높다고 AAL이 높아지는 것이 아니며, FAL은 IdP와 서비스 사이의 연합 과정을 따로 본다.
조건부 접근 정책을 설계할 때 자원 민감도별로 요구 수준을 정하면 정책의 근거가 분명해진다. 아래는 조직의 위험 평가(Risk Assessment)에 따라 정하는 **설계 예시**이며, NIST가 정한 업무별 매핑이 아니다.

| 자원 민감도(예시) | 요구 인증 강도 | 기기 조건 | 세션 |
|-----------------|----------------|-----------|------|
| 일반 업무 | MFA | 제한 없음 또는 기본 상태 확인 | 일반 |
| 고객 데이터·재무 | 피싱 저항 MFA | 관리 기기 | 짧게, 민감 작업 재인증 |
| 관리 콘솔·신원 평면 | 피싱 저항 MFA, 하드웨어에 묶인 인증 수단 | 관리 전용 기기 | 매우 짧게, 작업 단위 승인 |

- 관리 기기 같은 기기 조건은 AAL의 정의에 포함된 요소가 아니라 조직이 추가하는 조건이다. 또 AAL3는 단순히 하드웨어 인증 수단을 쓴다는 뜻이 아니라 피싱 저항 공개키 인증과 내보낼 수 없는 개인키(Non-exportable Private Key) 같은 구체적인 요구사항을 갖는다. 세부 요구는 [Authentication Methods 5.2 AAL별 인증 수단 요구 (요약)](../pki-identity/authentication-methods.md#52-aal별-인증-수단-요구-요약)에 있다.

### 5.2 성숙도 모델의 신원 기둥

CISA Zero Trust Maturity Model Version 2.0의 신원(Identity) 기둥은 인증(Authentication), 신원 저장소(Identity Stores), 위험 평가(Risk Assessments), 접근 관리(Access Management) 네 기능으로 나눠 성숙도를 평가한다.
예를 들어 접근 관리는 영구 권한(Permanent Access)과 주기적 검토(Traditional)에서 시작해, 만료되는 권한(Expiring Access)과 자동 검토, 업무 필요와 세션 기반 접근을 거쳐, 개별 작업·자원에 맞춘 필요한 때 필요한 만큼의 접근(Optimal)으로 발전한다.
신원 중심 아키텍처의 점검은 이 기능별로 현재 단계를 판정하고, [Zero Trust 3.5 성숙도 모델](zero-trust.md#35-성숙도-모델)의 다른 기둥(특히 기기)과의 연계를 함께 본다.

### 5.3 신원 평면 점검 항목

| 영역 | 점검 |
|------|------|
| 관리 권한 | IdP 관리자 역할의 수와 범위, 상시 권한 여부, 관리 작업 기록 |
| 서명 키 | 토큰·Assertion 서명 키의 보관 위치(HSM:Hardware Security Module 등), 교체 주기, 접근 기록 |
| 연합 신뢰 | 신뢰하는 외부 IdP·서비스 등록과 삭제, 메타데이터·인증서 변경, Entity ID·수신 URL(Assertion Consumer Service URL) 변경, NameID·속성 매핑(Attribute Mapping) 변경에 대한 경보와 독립적 감사 |
| 정책 | 조건부 접근 예외, 정책 변경 이력, 기록 모드로만 남은 정책 |
| 비상 계정 | 수, 보관 방법, 사용 시 경보, 사후 검토 |
| 복구 | 계정 복구·MFA 초기화 절차의 신원 확인 강도, 헬프데스크 절차 |

- 서명 키와 연합 신뢰를 노리는 공격(예: 위조된 SAML(Security Assertion Markup Language) Assertion)은 [Identity Attacks](../pki-identity/identity-attacks.md)에 정리되어 있다.

### 5.4 신호 공유의 구성

SSF는 이벤트를 보내는 쪽(Transmitter)과 받는 쪽(Receiver)을 정의하고, 이벤트를 SET(Security Event Token)으로 전달한다. 그 위의 프로파일이 이벤트의 의미를 정한다.

| 프로파일 | 다루는 것 | 이벤트 예 |
|----------|-----------|-----------|
| CAEP | 접근 상태·보안 상태의 변화 | 세션 취소(Session Revoked), 자격 증명 변경(Credential Change), 보증 수준 변경(Assurance Level Change), 기기 준수 상태 변경(Device Compliance Change), 토큰 클레임 변경(Token Claims Change), 위험 수준 변경(Risk Level Change) |
| RISC | 계정과 관련된 위험 사건 | 자격 증명 변경 필요(Account Credential Change Required), 계정 비활성화(Account Disabled, 사유로 계정 탈취 hijacking 포함 가능), 계정 삭제·재활성화(Account Purged/Account Enabled), 식별자 변경·재사용(Identifier Changed/Identifier Recycled), 계정 복구 활성화(Recovery Activated) |

- CAEP의 보증 수준 변경은 계정의 신원 보증 수준만이 아니라, 최초 로그인 이후 인증 방법이 더 강하거나 약한 방법으로 바뀐 상황도 전한다.
- RISC에 "계정 침해"라는 단일 이벤트가 있는 것은 아니다. 탈취는 계정 비활성화 이벤트의 사유 등으로 전달된다.

아키텍처 설계 시 정할 것:

| 질문 | 예 |
|------|----|
| 누가 보내는가 | IdP, 기기 관리 시스템, 위협 탐지(Threat Detection) 시스템 |
| 누가 받는가 | SaaS, 사내 애플리케이션, 다른 IdP |
| 받으면 무엇을 하는가 | 세션 종료, 재인증 요구, 권한 축소, 기록만 |
| 전달이 실패하면 | 재전송, 짧은 토큰 수명으로 보완 |

- 이벤트 규격은 전달 방법과 의미를 정할 뿐, 받은 쪽의 조치는 각 서비스의 정책과 구현에 달려 있다.

## 관련 문서

- 이전: [Secure by Design](secure-by-design.md)
- 다음: [Resilience & Recovery](resilience-recovery.md)
- Zero Trust 원칙과 구성요소: [Zero Trust](zero-trust.md)
- 인증·연합·세션: [Authentication Methods](../pki-identity/authentication-methods.md), [Federation & SSO](../pki-identity/federation-sso.md), [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)
- 워크로드 신원: [Workload Identity](../pki-identity/workload-identity.md)
- 속성 기반 판단: [ABAC & PBAC](../access-control/abac-pbac.md)
- 로드맵: [Security Architecture](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-207* | 강화된 신원 거버넌스 접근 |
| *NIST SP 800-63-4* | IAL·AAL·FAL 보증 수준 |
| CISA Zero Trust Maturity Model Version 2.0 | 신원 기둥의 네 기능, 접근 관리 단계 |
| *OpenID Shared Signals Framework 1.0*, *OpenID CAEP 1.0*, *OpenID RISC 1.0* | 보안 이벤트 공유, 이벤트 종류 |
| *NIST SP 800-193* | TPM의 플랫폼 상태 측정·증명 역할 |
| NIST, Design Tenets for Agent Identity Management Systems | 에이전트 고유 신원, 위임 시 권한 축소, 상시 권한 배제 |

- 그 외 내용은 신원 중심 아키텍처의 일반 원리를 재구성한 해설이다.
