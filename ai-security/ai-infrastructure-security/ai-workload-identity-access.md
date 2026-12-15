# AI Workload Identity & Access

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, API=Application Programming Interface, M2M=Machine-to-Machine, TLS=Transport Layer Security, mTLS=mutual TLS, JWT=JSON Web Token, SPIFFE=Secure Production Identity Framework for Everyone, RBAC=Role-Based Access Control, ABAC=Attribute-Based Access Control, PBAC=Policy-Based Access Control, JIT=Just-in-Time, MFA=Multi-Factor Authentication, SSO=Single Sign-On, IdP=Identity Provider, MCP=Model Context Protocol, NIST=미국 국립표준기술연구소, SP=Special Publication, IETF=인터넷 표준화 기구, RFC=IETF 표준 문서, OWASP=Open Worldwide Application Security Project

AI 시스템에서 **사람이 아닌 주체(학습 작업, 파이프라인, 모델 서버, 에이전트, 도구)** 가 어떤 신원(Identity)으로 인증하고, 어떤 권한으로 무엇에 접근하며, 그 행위를 어떻게 추적하는지 설명하는 문서다. 워크로드 신원(Workload Identity)의 일반 원리는 [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md)에, 클라우드의 신원·정책 구조는 [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md)와 [Cloud Federation & Workload Identity](../../cloud-security/iam/cloud-federation-workload-identity.md)에, 에이전트가 권한을 넘는 **위협**은 [Excessive Agency](../llm-security/excessive-agency.md)에 있다. 이 문서는 그 위에서 **AI 환경의 신원 목록, 기계 간 인증(Machine-to-Machine Authentication), 위임, 최소 권한(Least Privilege)·한시 권한, 실행 경계, 신원 수명주기(Identity Lifecycle)와 감사**를 정리한다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

AI 시스템을 운영하면 사람 계정보다 **비인간 신원(Non-Human Identity)** 이 많아지기 쉽다. 데이터를 읽는 학습 작업, 모델 저장소(Model Registry)에 쓰는 파이프라인, 가중치(Weight)를 내려받는 모델 서버, 외부 모델 API를 부르는 애플리케이션, 사용자를 대신해 도구를 실행하는 에이전트가 모두 자격 증명(Credential)을 가지고 무언가에 접근한다.

비유하면 **사무실 출입 관리**다. 직원에게만 출입증을 주던 건물에 배송 로봇, 청소 로봇, 대리인이 함께 드나들게 되었다. 누가 어떤 출입증을 가졌는지, 그 출입증으로 어느 층까지 들어갈 수 있는지, 대리인이 누구 대신 들어왔는지, 일이 끝난 로봇의 출입증을 회수했는지를 관리하지 않으면 건물 안에서 일어난 일을 설명할 수 없다.

| 질문 | 절 |
|------|:---:|
| AI 환경에는 어떤 신원이 있는가? | [2.1](#21-ai-환경의-신원-유형) |
| AI에서 무엇이 달라지는가? | [2.2](#22-ai에서-달라지는-점) |
| 신원은 어떻게 목록화하는가? | [3.1](#31-신원-목록과-분류) |
| 기계끼리는 어떻게 인증하는가? | [3.2](#32-기계-간-인증과-api-토큰) |
| 사람의 접근은 어떻게 하는가? | [3.3](#33-사람의-접근-연합-인증mfasso) |
| 에이전트가 사용자를 대신할 때는? | [3.4](#34-위임과-에이전트-신원) |
| 권한을 어떻게 줄이는가? | [3.5](#35-최소-권한한시-권한직무-분리) |
| 실행 범위를 어떻게 제한하는가? | [3.6](#36-실행-경계와-api-범위-제한) |
| 누가 했는지 어떻게 증명하는가? | [3.7](#37-책임-추적과-부인방지) |
| 신원의 생성·검토·폐기는? | [3.8](#38-신원-수명주기와-감사) |

## 2. 배경 / 원리 (Why & How)

### 2.1 AI 환경의 신원 유형

| 유형 | 예 | 주로 쓰는 자격 증명(예) | 유의점 |
|------|----|----------------------|--------|
| 사람 — 내부 | 연구자, 데이터 엔지니어, 운영자, 플랫폼 관리자 | 조직 IdP(Identity Provider) 로그인, MFA(Multi-Factor Authentication) | 노트북·콘솔·명령줄 도구(Command-line Tool)가 각각 진입점 |
| 사람 — 최종 사용자 | AI 애플리케이션 사용자 | 애플리케이션 세션·토큰 | 에이전트에 권한을 위임하는 출발점 |
| 워크로드 | 학습 작업, 파이프라인 러너, 모델 서버, 색인 작업 | 플랫폼 서비스 신원(Service Identity), 단기 토큰, 인증서 | 작업이 끝나도 신원·권한이 남기 쉬움 |
| 서비스 클라이언트 | 외부 모델 API·벡터 저장소·데이터 원천을 부르는 애플리케이션 | API 키, OAuth 2.0 클라이언트 자격(Client Credentials) | 외부 서비스가 API 키만 제공하는 경우가 있음 |
| 에이전트 | 사용자 요청을 받아 도구를 고르고 실행하는 구성 | 자체 서비스 신원, 사용자 위임 토큰, 또는 둘의 조합 | 판단이 조작될 수 있는 주체가 실행 권한과 연결됨 → [Excessive Agency 2.1](../llm-security/excessive-agency.md#21-공통-구조--조작될-수-있는-판단과-실제-권한이-연결된다) |
| 도구 | 도구 서버, 플러그인, 외부 API 커넥터 | 도구 자체의 서비스 신원, 하위 API(Downstream API) 자격 증명 | 도구가 가진 하위 자격 증명이 실제 피해 범위를 정함 |
| 장치 | 모델을 내려받는 엣지 장비 | 장치 인증서, 장치 토큰 | 물리 접근자에게 노출될 수 있음 → [Model & Data Asset Protection 3.8](model-data-asset-protection.md#38-엣지와-조직-밖-배포) |

- 이 분류는 이 지식베이스의 설명용 정리이며 표준이 정한 분류가 아니다. 하나의 실행 단위가 여러 신원을 함께 쓰기도 한다(예: 에이전트가 자체 신원으로 도구 서버에 붙고, 사용자 위임 토큰으로 하위 API를 부름).
- **사람과 비인간 신원을 섞지 않는다.** 사람 계정의 장기 키를 파이프라인에 넣거나, 여러 사람이 하나의 서비스 계정(Service Account)을 공유하면 행위자를 특정할 수 없다.

### 2.2 AI에서 달라지는 점

아래는 일반 워크로드와 비교한 **경향**이다. 모든 AI 환경이 같은 정도로 해당하지는 않는다.

| 달라지는 점 | 설명 | 통제 방향 |
|------------|------|---------|
| 신원 수 증가 | 실험·작업·에이전트·도구마다 신원이 생기고 수명이 짧음 | 목록 자동화, 생성 시 소유자·만료 지정 |
| 판단과 권한의 연결 | 에이전트는 조작될 수 있는 모델 판단으로 도구를 실행 | 권한을 모델 밖에서 제한, 고위험 행위 승인 |
| 위임 사슬 | 사용자 → 에이전트 → 도구 → 하위 API로 권한이 이어짐 | 각 단계의 신원·대상·범위 기록과 검증 |
| 고가 자원 | 가속기·외부 모델 호출은 비용이 큼 | 신원별 쿼터·사용량 감사 |
| 넓은 데이터 접근 | 학습·색인 작업이 많은 데이터를 읽음 | 작업 단위 데이터 범위 제한 |
| 실험 환경의 자격 증명 | 노트북·실험 기록에 키가 남기 쉬움 | 단기 자격(Short-lived Credential), 비밀 스캔 → [Model & Data Asset Protection 3.4 비밀 관리](model-data-asset-protection.md#34-비밀-관리) |

### 2.3 요청 한 번에 걸리는 신원과 검사

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자<br>세션"] --> A["에이전트<br>오케스트레이터"]
    A --> T["도구 서버"]
    T --> D["하위 API<br>데이터"]
    A --> M["모델 서빙<br>API"]
    P["정책 집행<br>인증·인가"] --- A
    P --- T
    P --- D
    L["기록<br>원 사용자·신원·대상"] --- A
    L --- T
    L --- D
```

텍스트 설명: 사용자가 세션으로 에이전트(오케스트레이터)에 요청하면, 에이전트는 모델 서빙 API를 부르고 도구 서버를 호출하며, 도구 서버는 하위 API와 데이터에 접근한다. 각 홉에서 인증·인가(Authorization)를 하는 정책 집행 지점(Policy Enforcement Point)이 있어야 하고, 기록에는 원래 사용자, 각 단계의 신원, 접근 대상이 함께 남아야 한다. 이 그림은 이 지식베이스의 **개념 모델**이며 실제 구성에서는 홉 수와 집행 위치가 다르다.

- **모델은 권한을 집행하지 않는다.** 모델은 도구 호출(Tool Calling)을 요청할 뿐이고, 실제 권한은 오케스트레이터·도구 서버·하위 API의 신원과 정책이 정한다 → [Agentic AI Systems 2.1 에이전트 루프](../fundamentals/agentic-ai-systems.md#21-에이전트-루프).
- 홉마다 **"누가 요청했는가(인증)"와 "그 요청을 허용하는가(인가)"** 를 따로 판단한다. 앞 단계에서 인증되었다는 사실이 뒤 단계의 인가를 대신하지 않는다.

## 3. 상세 (Details)

### 3.1 신원 목록과 분류

| 항목 | 기록할 내용 |
|------|-----------|
| 식별 | 신원 식별자, 유형(사람·워크로드·에이전트·도구·장치), 실행 위치 |
| 소유 | 책임자(사람 또는 팀), 용도, 연결된 AI 시스템·사용 사례 |
| 자격 증명 | 종류(서비스 신원·토큰·인증서·API 키), 발급처, 수명, 보관 위치 |
| 권한 | 붙은 역할·정책, 접근 가능한 데이터·모델·도구, 위임 가능 여부 |
| 상태 | 생성일·마지막 사용·만료 예정, 활성·비활성 |
| 위험 | 고위험 권한 보유 여부, 외부 노출 여부 |

- 목록은 클라우드 계정, 쿠버네티스 클러스터, 모델 플랫폼, 외부 AI 서비스 콘솔, 비밀 저장소처럼 **신원이 생기는 곳마다 따로 흩어져 있다.** 한 곳의 목록만 보면 외부 모델 API 키나 도구 서버의 하위 자격 증명을 놓친다.
- 자산 목록(Asset Inventory)·구성요소 목록과 연결하면 "이 모델 서버는 어떤 신원으로 어떤 가중치를 읽는가"를 답할 수 있다 → [Model & Data Asset Protection 3.1 자산 목록과 분류](model-data-asset-protection.md#31-자산-목록과-분류).
- 소유자가 없는 신원, 마지막 사용이 오래된 신원, 만료 없는 장기 키는 우선 정리 대상이다.

### 3.2 기계 간 인증과 API 토큰

| 방식 | 동작 | 장점 | 한계·주의 |
|------|------|------|---------|
| API 키 | 요청에 고정 문자열을 붙임 | 단순, 외부 서비스가 널리 지원 | 장기·Bearer, 유출 시 그대로 사용. 키 자체에는 표준화된 주체·권한·대상 표현이 없고 권한·사용 제한은 발급 시스템 구현에 의존 → [Workload Identity 3.1 API Key의 한계](../../security-fundamentals/pki-identity/workload-identity.md#31-api-key의-한계) |
| OAuth 2.0 클라이언트 자격 | 클라이언트가 자신의 자격으로 인가 서버(Authorization Server)에서 접근 토큰(Access Token)을 받아 사용 | 짧은 수명, 범위(Scope)·대상 자원(Target Resource) 제한을 둘 수 있음 | 토큰 수명·범위·대상 제한은 인가 서버 정책과 지원 규격에 따름(부여 방식 자체가 보장하지 않음). 클라이언트 인증 방식(공유 비밀(Shared Secret)·비대칭 키(Asymmetric Key)·mTLS)에 따라 강도가 다름 → [OAuth 2.0 & OIDC 3.3](../../security-fundamentals/pki-identity/oauth2-oidc.md#33-클라이언트-유형과-클라이언트-인증) |
| mTLS(mutual TLS) | 양쪽이 인증서로 서로 인증하고 연결을 보호 | 전송 구간 인증과 결합. 인증서 결합 접근 토큰(Certificate-Bound Access Token)을 함께 쓰면 토큰 사용 때 해당 개인키 소유 증명(Proof of Possession)이 필요해 탈취 토큰의 재사용 위험이 줄어듦 | mTLS만으로는 토큰 결합 효과가 없음(일반 Bearer 토큰은 다른 곳에서 재사용될 수 있음). 인증서 발급·갱신·폐기 체계 필요 → [TLS Overview 3.4](../../security-fundamentals/cryptography/tls-overview.md#34-mtls--클라이언트도-인증서로-인증) |
| 플랫폼 서비스 신원 | 실행 자원에 신원을 붙이고 실행 환경에서 단기 자격을 받음 | 코드에 키가 없음 | 신원을 붙이는 권한이 곧 간접 권한 → [Cloud Federation & Workload Identity 3.6](../../cloud-security/iam/cloud-federation-workload-identity.md#36-실행-환경의-서비스-신원) |
| 증명 기반 워크로드 신원 | 발급 체계가 실행 환경·등록 정보를 확인하고 짧은 수명의 검증 가능한 신원 문서(Verifiable Identity Document)를 발급(SPIFFE 같은 규격) | 환경 간 공통 신원 표현, 짧은 수명 | 실제 증명 수준과 발급 신뢰성은 플랫폼·발급 체계 구현에 따라 다름. 구축·운영 체계가 필요하고 모든 환경이 지원하지는 않음 |
| 외부 워크로드 연합(Workload Identity Federation) | 외부 발급자(Issuer)가 서명한 토큰을 신뢰 관계(Trust Relationship)와 주체·대상 조건으로 검증해 대상 환경의 자격으로 교환하거나 연합 방식으로 사용 | 장기 키 없이 다른 환경 연결 | 발급자·대상·주체 조건을 좁게 설정해야 함 → [Workload Identity 3.4](../../security-fundamentals/pki-identity/workload-identity.md#34-workload-identity-federation--장기-키-없이-외부-워크로드-연결) |

- 원칙은 **짧은 수명, 좁은 범위, 정해진 대상**이다. 토큰이 특정 서비스(대상)에서만 받아들여지게 하면, 한 서비스에서 유출된 토큰을 다른 서비스에 쓰기 어려워진다.
- **외부 모델 API가 API 키만 제공하는 경우**에는 보완 통제(Compensating Control)를 둔다. 키를 비밀 저장소에 두고 애플리케이션이 직접 갖지 않게 하거나, 내부 게이트웨이가 키를 대신 붙이고 내부 호출자는 조직의 워크로드 신원으로 인증하게 하는 구성이 있다. 키별 사용량 상한·알림과 정기 회전, 유출·노출·담당 변경 때의 즉시 회전도 함께 둔다. 게이트웨이를 거쳐도 외부 키의 권한이 넓으면 내부 호출자가 과도한 작업을 할 수 있으므로 게이트웨이에도 호출자별 모델·기능·비용·데이터 전송 정책을 적용한다 → [Model Serving & Inference Security 3.2](model-serving-inference-security.md#32-요청-제한과-가용성-통제).
- 모델 서버 내부 API(관리·적재·지표 엔드포인트)도 인증 대상이다. 내부망에 있다는 이유로 인증을 생략하지 않는다 → [AI Infrastructure Fundamentals 3.3 환경 분리와 제로 트러스트](ai-infrastructure-fundamentals.md#33-환경-분리와-제로-트러스트).

### 3.3 사람의 접근: 연합 인증·MFA·SSO

| 접근 | 통제 |
|------|------|
| 연구자·운영자의 플랫폼 접근 | 조직 IdP의 연합 인증(Federation)과 SSO(Single Sign-On), 플랫폼별 로컬 계정 최소화 → [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md) |
| 관리 콘솔·모델 저장소 승급·키 관리(Key Management) | 피싱 저항(Phishing-Resistant) MFA, 고위험 작업 재인증(Reauthentication) → [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md) |
| 노트북·실험 서버 | IdP 로그인, 세션 시간 제한, 공유 계정 금지 |
| 명령줄 도구 | IdP 로그인으로 단기 자격을 받게 하고 사람에게 장기 키를 발급하지 않음 |
| 외부 AI 서비스 콘솔 | 조직 IdP 연동 가능 여부 확인, 불가하면 별도 MFA와 계정 목록 관리 |

- 연합 인증을 쓰면 IdP와 신뢰 설정 자체가 핵심 자산이 된다. IdP에서 그룹을 바꿀 수 있는 사람은 AI 플랫폼 권한을 간접적으로 쥔다 → [Cloud Federation & Workload Identity 2.1 왜 연합인가](../../cloud-security/iam/cloud-federation-workload-identity.md#21-왜-연합인가).
- MFA는 주로 사람 사용자의 인증 강도를 높이는 수단이다. 비인간 신원에는 사용자 MFA 대신 mTLS·워크로드 인증서·짧은 수명의 자격 증명·실행 환경 증명 같은 기계 신원(Machine Identity) 인증을 적용한다. 사람이 강하게 인증해도 그 사람이 만든 장기 API 키가 별도로 돌아다니면 우회 경로가 된다.

### 3.4 위임과 에이전트 신원

에이전트가 도구를 실행할 때 **누구의 권한으로 실행하는가**는 설계 선택이다.

| 방식 | 동작 | 장점 | 위험·주의 |
|------|------|------|---------|
| 에이전트 자체 신원 | 에이전트·도구가 자신의 서비스 신원으로 하위 API에 접근 | 구현이 단순 | 여러 사용자를 대신하면서 사용자별 권한을 확인하지 않으면 Confused Deputy 구조가 됨 → [Excessive Agency 3.2](../llm-security/excessive-agency.md#32-과도한-권한--넓은-자격-증명과-confused-deputy) |
| 사용자 위임 | 사용자가 승인한 범위와 인가 서버 정책에 따라 발급된 토큰으로 하위 API에 접근 | 권한 축소와 하위 서비스의 인가 검증이 적용되면 사용자 권한 범위 안으로 제한할 수 있음 | 인가 서버가 과도한 범위를 발급하거나, 권한 변경이 기존 토큰에 반영되지 않거나, 하위 API가 검증을 소홀히 하면 그 보장이 깨질 수 있음. 사용자 권한 전체를 넘기면 범위가 과함, 토큰 범위·수명·갱신 관리 필요 |
| 결합 | 에이전트 신원과 원 사용자 정보를 함께 담은 토큰을 받아 하위 서비스가 둘 다 확인 | 행위 주체와 원 사용자를 함께 추적 | 토큰 교환(Token Exchange)을 지원하는 인가 서버·하위 서비스가 필요하고 구현마다 다름 |

- 위임 방식과 프로토콜별 차이는 [Agentic AI Systems 5.4 위임과 신원](../fundamentals/agentic-ai-systems.md#54-위임과-신원)에 있다. *RFC 8693*(OAuth 2.0 Token Exchange)은 토큰 교환을 정의하고, 주체·현재 행위자(Current Actor)·위임 가능 관계를 토큰 클레임으로 나타낼 수 있게 한다(교환된 토큰에 늘 두 주체가 함께 담기는 것은 아니다). 그 정보로 어떤 작업을 허용할지는 인가 서버와 하위 서비스의 정책이 정한다.
- **받은 토큰을 다른 서비스에 무분별하게 전달하지 않는다.** 한 서비스를 대상으로 발급된 토큰을 다른 하위 API에 전달하면 대상 자원 제한을 어기게 되고, 하위 API의 대상 검증이 부실하면 토큰 오용으로 이어질 수 있으며, 어느 단계가 요청했는지 기록도 흐려진다. 하위 API에는 그 API를 대상으로 발급된 토큰을 쓰고, 필요하면 토큰 교환으로 별도 토큰을 받는다.
- 다중 에이전트(Multi-Agent) 구성에서는 에이전트 사이의 호출도 인증한다. 다른 에이전트가 보낸 결과·요청을 사용자 지시와 같은 신뢰 수준으로 다루지 않는다 → [Agentic AI Systems 3.5 다중 에이전트와 에이전트 간 통신](../fundamentals/agentic-ai-systems.md#35-다중-에이전트와-에이전트-간-통신).
- 위임 범위는 작업 단위로 좁히고, 작업이 끝나면 위임 토큰을 폐기한다. 장기 갱신 토큰(Refresh Token)을 에이전트가 계속 보관하는 구성은 갱신 토큰의 보호와 폐기 절차를 함께 둔다 → [Session & Token Lifecycle](../../security-fundamentals/pki-identity/session-token-lifecycle.md).

### 3.5 최소 권한·한시 권한·직무 분리

권한은 여러 방향으로 줄인다 → [Least Privilege 2.2 권한의 다섯 가지 차원](../../security-fundamentals/access-control/least-privilege.md#22-권한의-다섯-가지-차원).

| 대상 | 줄이는 방향 |
|------|-----------|
| 학습 작업 | 필요한 데이터셋 버전만 읽기, 모델 저장소에는 등록만, 배포 권한 없음 |
| 파이프라인 | 단계별로 다른 신원(수집·학습·등록·배포), 배포 신원은 운영 상태 모델만 배포 → [MLOps & LLMOps Pipeline Security 3.7](mlops-llmops-pipeline-security.md#37-비밀자격-증명과-권한) |
| 모델 서버 | 서빙할 모델의 읽기만, 저장소 쓰기·삭제 없음, 외부 송신 제한 |
| 에이전트·도구 | 작업에 필요한 도구만 연결, 도구별로 읽기·쓰기 분리, 데이터 범위를 사용자·테넌트로 한정 |
| 사람 | 상시 관리자 권한 대신 필요할 때 승인받아 일정 시간만 쓰는 JIT(Just-in-Time) 접근 → [Least Privilege 3.2 필요할 때만 주기 — JIT 접근](../../security-fundamentals/access-control/least-privilege.md#32-필요할-때만-주기--jit-접근) |

**인가 모델의 선택**

| 모델 | AI 환경에서 잘 맞는 곳 | 한계 |
|------|-------------------|------|
| RBAC(Role-Based Access Control) | 연구자·운영자·파이프라인 단계처럼 역할이 안정적인 경우 → [RBAC](../../security-fundamentals/access-control/rbac.md) | 데이터 라벨·테넌트·사용자 맥락 같은 조건을 담기 어렵고 역할이 늘어남 |
| ABAC(Attribute-Based Access Control)·PBAC(Policy-Based Access Control) | 데이터 분류(Data Classification) 라벨, 테넌트, 사용 사례, 원 사용자 같은 속성으로 판단해야 하는 경우 → [ABAC & PBAC](../../security-fundamentals/access-control/abac-pbac.md) | 속성의 출처·무결성(Integrity) 관리와 정책 시험이 필요 |
| 관계 기반(Relationship-Based Access Control) | 문서·폴더 공유 관계를 따라 검색 결과를 제한해야 하는 경우(검색 증강의 문서 권한) | 관계 데이터의 동기화와 성능 |

- 한 가지만 쓰기보다 섞어 쓰는 경우가 많다. 예를 들어 역할로 "검색 도구를 쓸 수 있다"를 정하고, 속성으로 "이 사용자가 볼 수 있는 문서만 반환한다"를 정한다.
- **에이전트의 고위험 행위에도 한시 권한을 쓸 수 있다.** 송금·삭제·외부 발송처럼 되돌리기 어려운 행위는 사람의 명시적 승인을 요구하고, 승인된 대상·작업 범위에 한정된 단기 자격을 발급하는 구성이 있다. 단기 토큰만으로 승인이 보장되지는 않으므로 실행 때 승인 내용(대상·작업·파라미터)과 실제 요청이 일치하는지 확인한다 → [Excessive Agency 3.3 과도한 자율성](../llm-security/excessive-agency.md#33-과도한-자율성--승인-없는-고위험-행동).
- **직무 분리(SoD:Separation of Duties)**: 모델 업로드와 운영 승급, 게이트 기준 변경과 통과 승인, 키 관리와 데이터 접근, 에이전트 도구 구성 변경과 그 변경의 승인을 서로 다른 신원에 둔다. 소규모 조직은 독립적인 2차 승인, 변경 이력, 사후 검토 같은 보완 통제를 둔다.

### 3.6 실행 경계와 API 범위 제한

권한이 있어도 **실행이 일어나는 범위**를 따로 제한하면 판단이 틀렸을 때의 피해가 줄어든다 → [Agentic AI Systems 3.7 권한과 격리 설계의 출발점](../fundamentals/agentic-ai-systems.md#37-권한과-격리-설계의-출발점).

| 경계 | 내용 |
|------|------|
| 실행 격리 | 코드 실행 도구·모델 로딩을 샌드박스·전용 컨테이너에서 수행 → [Model Serving & Inference Security 3.4](model-serving-inference-security.md#34-워크로드-격리와-샌드박스) |
| 네트워크 | 도구·에이전트의 외부 송신 허용 목록(Allowlist), 내부 관리 API 접근 차단 |
| API 범위 | 토큰의 범위·대상을 도구 하나·작업 하나에 맞춤, 도구 인자의 허용 값 제한 |
| 데이터 범위 | 사용자·테넌트 경계 밖의 데이터 반환 차단(검색 결과도 문서 권한으로 재확인) → [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 자원 범위 | 신원별 호출 수·토큰 수·실행 시간·비용 상한 |
| 정책 집행 위치 | 허용 여부 판단을 모델 출력이 아니라 도구 서버·게이트웨이·하위 API의 코드와 정책에 둠 |

- 실행 경계는 내부 이동(Lateral Movement)을 막는 장치이기도 하다. 에이전트가 침해되어도 다른 도구·다른 테넌트·관리 평면(Management Plane)으로 넘어가지 못하게 경계를 나눈다.
- 도구 위험도에 따라 경계의 강도를 다르게 둔다 → [Excessive Agency 6.3 도구 위험도 매트릭스](../llm-security/excessive-agency.md#63-도구-위험도-매트릭스).

### 3.7 책임 추적과 부인방지

사고가 나면 **"누가, 누구를 대신해, 어떤 신원으로, 무엇을 했는가"** 를 답할 수 있어야 한다.

| 기록할 것 | 이유 |
|----------|------|
| 원 사용자(요청을 시작한 사람·시스템) | 에이전트 행위의 책임 출발점 |
| 각 단계의 신원(에이전트·도구·서비스) | 어느 단계가 실제로 실행했는가 |
| 위임·토큰 교환 기록 | 권한이 어떻게 이어졌는가 |
| 도구 호출과 결과 상태 | 무엇이 실제로 바뀌었는가 |
| 승인 기록(승인자·대상·시각) | 고위험 행위의 사람 판단 근거 |
| 모델·프롬프트·도구 구성 버전 | 당시 어떤 구성이 판단했는가 |

- **공유 계정과 공유 키는 책임 추적(Accountability)을 끊는다.** 여러 사람·작업이 같은 키를 쓰면 기록이 있어도 행위자를 특정할 수 없다.
- 부인방지(Non-repudiation)는 기록만으로 성립하지 않는다. 신원 확인 수준, 키를 누가 통제했는가, 기록의 무결성(Integrity), 시간 동기화가 함께 갖춰져야 한다. 서명은 **그 키를 쓸 수 있는 주체가 서명했다**는 것을 보일 뿐, 사람의 의도나 에이전트가 조작되지 않았다는 것을 증명하지 않는다 → [Cloud Forensics 3.5 부인방지와 기록의 한계](../../cloud-security/cloud-security-operations/cloud-forensics.md#35-부인방지와-기록의-한계).
- 기록의 수집·마스킹·보존과 탐지 활용은 [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md)에서 다룬다.

### 3.8 신원 수명주기와 감사

| 단계 | 할 일 |
|------|------|
| 생성 | 요청·승인, 소유자·용도·만료 지정, 최소 권한으로 시작 |
| 변경 | 권한 추가는 승인·기록, 용도 변경 시 재검토 |
| 회전 | 장기 자격은 정기 회전, 가능하면 단기 자격으로 전환 |
| 비활성화 | 실험·프로젝트 종료, 담당자 이동·퇴사, 에이전트·도구 폐기 시 신원과 위임 토큰 회수 |
| 폐기 | 신원 삭제, 남은 자격 증명·위임·신뢰 관계(Trust Relationship) 제거, 기록은 보존 정책에 따라 유지 |

- 사람의 입사·이동·퇴사 절차와 비인간 신원을 연결한다. 퇴사자가 만든 서비스 계정·API 키·에이전트가 남으면 소유자 없는 신원(Orphaned Identity)이 된다 → [Least Privilege 3.1 계정 수명주기](../../security-fundamentals/access-control/least-privilege.md#31-계정-수명주기--입사이동퇴사).
- 퇴사·폐기 때는 계정만이 아니라 **이미 발급된 토큰과 갱신 토큰, 에이전트가 보관한 위임**까지 폐기한다.

**정기 접근 검토(Access Review)와 상태 점검**

| 검토 항목 | 질문 |
|----------|------|
| 미사용 신원 | 일정 기간 쓰이지 않은 신원·키가 있는가 |
| 과도한 권한 | 실제 사용한 권한보다 붙은 권한이 넓은가 |
| 소유자 | 소유자가 없거나 퇴사한 신원이 있는가 |
| 장기 자격 | 만료 없는 키·인증서가 있는가 |
| 위임 | 에이전트가 보유한 사용자 위임이 작업 범위를 넘는가 |
| 외부 연결 | 외부 AI 서비스·도구 서버에 연결된 신원과 그 권한이 목록과 일치하는가 |

- 신원 구성의 위험 상태(미사용·과다 권한·장기 키·잘못된 신뢰 설정)를 지속적으로 점검하는 도구 범주를 ISPM(Identity Security Posture Management)이라고 부르기도 한다. 업계의 도구 범주 이름이며 표준이 정한 기능 목록은 없으므로, 도구가 실제로 어떤 신원 원천과 점검 항목을 지원하는지 확인한다.

**자원 사용 감사**

| 항목 | 내용 |
|------|------|
| 토큰 회계 | 신원·사용 사례별 입력·출력 토큰 수와 비용 집계 |
| 호출 상한 | 신원별 요청 수·동시 실행·토큰 상한과 초과 기록 |
| 세션 시간 제한 | 에이전트 세션·사람 세션의 최대 길이와 유휴 만료(Idle Timeout) |
| 가속기 사용 | 사용자·프로젝트별 가속기 시간과 쿼터 |

- 사용량 급증은 키 탈취·남용·에이전트 루프의 신호일 수 있지만 정상적인 업무 증가로도 생긴다. 탐지 규칙(Detection Rule)은 기준선(Baseline)과 업무 맥락을 함께 본다 → [Unbounded Consumption 5.2 탐지](../llm-security/unbounded-consumption.md#52-탐지).

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 비인간 신원의 목록이 없음 | 외부 모델 API 키·도구 하위 자격 증명이 관리 밖에 남음 | 신원이 생기는 곳별 목록, 소유자·만료 지정 |
| 사람 계정의 장기 키를 파이프라인에 넣음 | 담당자 퇴사 후에도 동작하고, 유출되면 사람 권한 전체가 노출될 수 있음 | 워크로드 신원·단기 자격으로 전환 |
| 여러 작업·사람이 하나의 서비스 계정·키를 공유 | 행위자를 특정할 수 없음 | 작업·용도별 신원 분리 |
| 에이전트가 넓은 서비스 신원으로 여러 사용자를 대신하면서 사용자별 권한을 확인하지 않음 | 조작된 요청으로 다른 사용자의 데이터에 접근될 수 있음 | 사용자 위임 또는 원 사용자 기반 인가, 데이터 범위 재확인 |
| 받은 토큰을 하위 API에 그대로 전달 | 대상 검증이 무력화되고 기록이 흐려질 수 있음 | 하위 API 대상 토큰 발급, 토큰 교환 |
| 사용자 권한 전체를 에이전트에 위임 | 작업에 필요 없는 범위까지 실행될 수 있음 | 작업 단위 범위·기간 제한, 작업 후 폐기 |
| 허용 판단을 모델 출력에 맡김 | 프롬프트 인젝션(Prompt Injection)으로 판단이 바뀌면 그대로 실행될 수 있음 | 도구 서버·게이트웨이 정책에서 집행 |
| 외부 모델 API 키를 애플리케이션마다 직접 보관 | 유출 지점이 늘고 사용량 추적이 어려움 | 비밀 저장소·내부 게이트웨이, 키별 상한 |
| 모델 서버 관리 API를 내부망이라 인증 없이 둠 | 내부에 들어온 공격자가 모델 교체·설정 변경을 할 수 있음 | 관리 API 인증·네트워크 분리(Network Segmentation) |
| 실험 종료 후 신원·토큰을 정리하지 않음 | 소유자 없는 권한이 남음 | 만료 기본값, 종료 시 회수, 미사용 신원 검토 |
| 퇴사 시 계정만 막고 발급된 토큰·위임을 두고 감 | 남은 토큰으로 접근이 이어질 수 있음 | 토큰·갱신 토큰·위임 폐기까지 절차화 |
| 사용량 감사를 하지 않음 | 키 탈취·남용·루프를 늦게 발견 | 토큰 회계·상한·이상 알림 |

**어디에 쓰이는가**

- 에이전트·도구 연동 서비스: 위임 방식 선택, 토큰 범위, 실행 경계 → [Excessive Agency](../llm-security/excessive-agency.md).
- 클라우드 AI 플랫폼: 서비스 신원·연합·교차 계정(Cross-account) 접근 → [Cloud IAM](../../cloud-security/iam/README.md).
- 학습·배포 파이프라인: 단계별 신원과 권한 분리 → [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md).
- 감사·점검: 신원 목록, 접근 검토, 위임 기록이 감사 증거 → [Human Oversight, Accountability & Audit 3.5 AI 감사](../ai-governance/human-oversight-accountability-audit.md#35-ai-감사).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 위임 방식별 점검 포인트

| 방식 | 하위 서비스가 확인할 것 | 기록에 남길 것 |
|------|---------------------|-------------|
| 에이전트 자체 신원 | 원 사용자 정보를 별도로 받는가, 그 사용자의 권한으로 데이터 범위를 다시 거르는가 | 에이전트 신원, 원 사용자 식별자, 세션 |
| 사용자 위임 | 토큰의 대상이 이 서비스인가, 범위가 작업에 맞는가, 만료가 짧은가 | 사용자, 클라이언트(에이전트), 범위 |
| 결합(토큰 교환) | 행위자와 원 주체를 모두 확인하는가, 허용할 행위자 목록이 정해져 있는가 | 행위자, 원 주체, 교환 이력 |

- 결합 방식에서 행위자 정보는 **누가 대신했는가를 알려 줄 뿐 권한을 주지 않는다.** 허용 여부는 하위 서비스 정책이 정한다.

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 목록 | 사람·워크로드·에이전트·도구·장치 신원이 원천별로 목록화되고 소유자·용도·만료가 있는가? |
| 분리 | 사람과 비인간 신원, 작업·단계별 신원이 분리되어 있는가? 공유 계정·공유 키가 있는가? |
| 인증 | 기계 간 인증이 짧은 수명·좁은 범위·정해진 대상의 자격을 쓰는가? 장기 API 키에는 보완 통제가 있는가? |
| 사람 | 관리 콘솔·승급·키 관리에 피싱 저항 MFA와 재인증이 있는가? 사람에게 장기 키를 발급하지 않는가? |
| 위임 | 에이전트가 누구의 권한으로 실행하는지 정해져 있고, 원 사용자 기준의 데이터 범위 확인이 있는가? 토큰을 그대로 전달하지 않는가? |
| 권한 | 단계·도구별 최소 권한, 고위험 행위의 승인과 한시 권한, 직무 분리가 있는가? |
| 경계 | 실행 격리·송신 제한·API 범위·자원 상한이 신원별로 설정되어 있는가? 허용 판단이 모델 밖에서 이루어지는가? |
| 추적 | 원 사용자·각 단계 신원·위임·도구 호출·승인·구성 버전이 기록되는가? |
| 수명주기 | 생성 승인, 회전, 종료·퇴사 시 토큰·위임 회수, 정기 접근 검토가 있는가? |
| 사용량 | 신원별 토큰 회계·상한·세션 시간 제한과 이상 알림이 있는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-207* | 제로 트러스트(Zero Trust) 아키텍처. 요청마다 주체를 인증·인가하고 위치만으로 신뢰하지 않는 원칙 |
| *NIST SP 800-63-4* | 사람의 디지털 신원·인증 지침(인증 수단 강도) |
| *RFC 6749* | OAuth 2.0 인가 프레임워크(클라이언트 자격 부여 방식 포함) |
| *RFC 8693* | OAuth 2.0 Token Exchange. 토큰 교환과 행위자·원 주체 표현 |
| *RFC 8705* | OAuth 2.0 상호 TLS 클라이언트 인증(Mutual-TLS Client Authentication)과 인증서 결합 접근 토큰(두 기능은 독립적으로도 쓸 수 있음) |
| *RFC 9700*, *RFC 8707* | OAuth 2.0 보안 모범 사례(BCP), 자원 지시자(토큰의 대상 자원 제한) |
| SPIFFE | 이기종 환경의 워크로드 신원 식별과 검증 가능한 신원 문서 형식을 정한 공개 규격과 오픈소스 생태계(IETF RFC 아님) |
| OWASP LLM Top 10 2026 | LLM03:2026 Excessive Agency — 에이전트 권한 과다의 위협 |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [Model & Data Asset Protection](model-data-asset-protection.md)
- 다음: [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md)
- 일반 신원: [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md), [Token Security](../../security-fundamentals/pki-identity/token-security.md), [Least Privilege](../../security-fundamentals/access-control/least-privilege.md), [PAM](../../security-fundamentals/access-control/pam.md)
- 클라우드: [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md), [Cloud Federation & Workload Identity](../../cloud-security/iam/cloud-federation-workload-identity.md), [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md), [Cloud IAM Attacks](../../cloud-security/iam/cloud-iam-attacks.md)
- 위협: [Excessive Agency](../llm-security/excessive-agency.md), [Agentic AI Systems](../fundamentals/agentic-ai-systems.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-207*, *NIST SP 800-63-4* | 제로 트러스트 원칙, 사람 인증 |
| *RFC 6749*, *RFC 8693*, *RFC 8705*, *RFC 9700*, *RFC 8707* | 기계 간 인증, 토큰 교환, 인증서 결합, 토큰 대상 제한 |
| SPIFFE 규격 | 증명 기반 워크로드 신원 |
| OWASP LLM Top 10 2026 | 에이전트 권한 위협 |

- 신원 유형 표, 요청 흐름 모델, 인증 방식 비교, 위임 방식 비교, 최소 권한·실행 경계·기록·수명주기 표, 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
