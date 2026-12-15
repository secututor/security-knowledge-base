# Web & Application Security (웹·애플리케이션 보안)

> 약어: IETF=인터넷 표준화 기구, RFC=IETF 표준 문서, W3C=World Wide Web Consortium(웹 표준화 기구), WHATWG=Web Hypertext Application Technology Working Group(HTML·Fetch 표준 관리), MITRE=미국 비영리 연구기관(CWE·CAPEC 운영), 3GPP=이동통신 표준화 기구

웹 브라우저와 서버, API(Application Programming Interface)가 주고받는 요청에서 **공격이 어떻게 들어오고 어떻게 막는지**를 다루는 하위 영역이다.
웹 취약점(Vulnerability) 대부분은 "외부에서 온 데이터를 믿거나", "누가 요청했는지를 혼동하거나", "허락받지 않은 객체·기능에 접근하게 두는" 데서 생긴다.
개별 취약점을 외우기보다 요청이 지나는 경로와 신뢰 경계(Trust Boundary)로 묶어 이해하고, OWASP(Open Worldwide Application Security Project) Top 10과 API Security Top 10은 그 지도 위에 겹쳐 읽는다.

> **구분 주의**: 이 영역은 **공격의 원리와 방어 구조**를 다룬다. 코드를 쓰는 쪽의 기준(매개변수화·출력 인코딩(Output Encoding) 규칙, CWE 결함 유형)은 [Secure Coding](../secure-development/secure-coding.md), 검사 도구와 파이프라인 배치는 [Security Testing](../secure-development/security-testing.md)에 있다.
> 인증·세션·토큰은 [PKI & Identity](../pki-identity/README.md), 인가(Authorization) 모델과 인가 공격의 일반 원리는 [Access Control](../access-control/README.md)에 있고, 이 영역은 그것이 웹·API에서 드러나는 모습을 연결한다.

---

## 1. 웹·애플리케이션 보안 지도

### 1.1 요청이 지나는 경로

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    B["브라우저<br>클라이언트"] --> E["경계<br>CDN·WAF·게이트웨이"]
    E --> A["애플리케이션<br>서버·API"]
    A --> D["해석기·저장소<br>SQL·템플릿·OS"]
    A --> I["내부 서비스<br>메타데이터·다른 API"]
    A --> F["파일·파서<br>업로드·XML·직렬화"]
```

텍스트 설명: 요청은 브라우저나 클라이언트에서 출발해 CDN(Content Delivery Network)·WAF(Web Application Firewall)·API 게이트웨이 같은 경계를 지나 애플리케이션에 도착한다.
애플리케이션은 받은 데이터로 데이터베이스 질의·템플릿·운영체제 명령 같은 해석기를 호출하고, 내부 서비스나 다른 API에 다시 요청을 보내며, 파일과 문서를 파싱한다. 각 지점마다 다른 종류의 공격이 생긴다.

| 지점 | 무엇이 잘못되는가 | 대표 공격 | 문서 |
|------|------------------|-----------|:---:|
| 브라우저 | 다른 사이트의 스크립트·요청이 사용자 권한으로 동작 | XSS(Cross-Site Scripting), CSRF(Cross-Site Request Forgery), 클릭재킹(Clickjacking) | [02](browser-security-model.md), [04](cross-site-scripting.md), [05](request-forgery.md) |
| 경계 | 보안 헤더·TLS(Transport Layer Security)·노출 설정 누락, 경계 장비에만 의존 | 설정 오류, 우회 | [02](browser-security-model.md), [09](web-app-security-in-practice.md) |
| 애플리케이션 | 요청한 사용자가 그 객체·기능을 쓸 수 있는지 확인하지 않음, 업무 규칙 우회 | BOLA(Broken Object Level Authorization), 업무 흐름 악용, 자동화 공격 | [07](api-security.md), [08](business-logic-automated-threats.md) |
| 해석기·저장소 | 외부 데이터가 질의·명령의 **코드 부분**으로 들어감 | SQL(Structured Query Language) Injection, OS(Operating System) 명령 주입, 템플릿 주입 | [03](injection.md) |
| 내부 서비스 | 서버가 공격자가 고른 목적지로 대신 요청 | SSRF(Server-Side Request Forgery) | [05](request-forgery.md) |
| 파일·파서 | 파일 이름·형식·구조를 믿고 처리 | 경로 조작(Path Traversal), XXE(XML External Entity, XML=Extensible Markup Language), 안전하지 않은 역직렬화(Deserialization) | [06](file-parser-attacks.md) |

### 1.2 웹 취약점을 묶는 세 가지 질문

| 질문 | 깨지면 | 예 |
|------|--------|-----|
| 이 데이터는 **데이터로만** 쓰이는가? | 데이터가 코드·명령으로 해석된다 | Injection, XSS, XXE, 역직렬화 |
| 이 요청은 **누가, 어디서** 보낸 것인가? | 다른 사이트나 서버가 사용자·서버의 권한을 빌려 쓴다 | CSRF, SSRF, 클릭재킹 |
| 이 주체가 **이 객체·기능·흐름**을 써도 되는가? | 허락받지 않은 데이터·기능·업무 단계에 접근한다 | BOLA, BFLA(Broken Function Level Authorization), 업무 논리 악용 |

이 세 질문은 문서 사이를 잇는 설명 틀이며 OWASP의 공식 분류가 아니다.

### 1.3 OWASP Top 10:2025와 이 지식베이스

OWASP Top 10은 웹 애플리케이션에서 영향이 큰 위험을 고른 인식 제고(awareness) 문서다. 위험 식별·교육·우선순위 설정에 쓰지만, 검증 가능한 보안 요구사항(Security Requirements)을 체계적으로 정할 때는 OWASP ASVS(Application Security Verification Standard)를 쓴다.
위험 하나가 여러 하위 영역에 걸쳐 있어서, 이 영역 밖의 문서로 연결되는 항목이 많다.

| 순번 | 위험 | 주로 다루는 문서 |
|:---:|------|-----------------|
| A01 | Broken Access Control | [Authorization Attacks](../access-control/authorization-attacks.md), [API Security](api-security.md), [Request Forgery — CSRF·SSRF](request-forgery.md) |
| A02 | Security Misconfiguration | [Browser Security Model](browser-security-model.md), [Web & Application Security in Practice](web-app-security-in-practice.md) |
| A03 | Software Supply Chain Failures (의존성·빌드·배포·배포 인프라의 공급망 위험) | [Software Supply Chain Security](../secure-development/software-supply-chain.md) |
| A04 | Cryptographic Failures | [Cryptography in Practice](../cryptography/cryptography-in-practice.md), [TLS Overview](../cryptography/tls-overview.md) |
| A05 | Injection | [Injection](injection.md), [Cross-Site Scripting](cross-site-scripting.md) |
| A06 | Insecure Design (위협 모델링·보안 설계·아키텍처·업무 논리 결함) | [Threat Modeling](../threat-modeling/README.md), [Business Logic & Automated Threats](business-logic-automated-threats.md) |
| A07 | Authentication Failures | [Identity Attacks](../pki-identity/identity-attacks.md), [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md) |
| A08 | Software or Data Integrity Failures (코드·데이터 아티팩트의 무결성 검증, 안전하지 않은 역직렬화 포함. 공급망과 이어진다) | [File & Parser Attacks](file-parser-attacks.md), [Software Supply Chain Security](../secure-development/software-supply-chain.md) |
| A09 | Security Logging and Alerting Failures | [Security Logging](../security-operations/security-logging.md), [Threat Detection](../security-operations/threat-detection.md) |
| A10 | Mishandling of Exceptional Conditions (오류·예외·비정상 상태 처리, Fail-open) | [Secure Coding 3.4 오류 처리와 로깅](../secure-development/secure-coding.md#34-오류-처리와-로깅) |

- 위 표는 시작점이다. 항목별로 어떤 CWE(Common Weakness Enumeration)와 이어지는지는 각 문서 "심화"의 분류 대응표에 있다.

### 1.4 OWASP API Security Top 10 2023과 이 지식베이스

API Security Top 10은 API에서 특히 자주 드러나는 위험을 고른 목록이다. 인가·인증·SSRF·설정 오류처럼 웹 Top 10과 겹치는 주제도 API 관점으로 다시 묶었다.

| 순번 | 위험 | 주로 다루는 문서 |
|:---:|------|-----------------|
| API1 | Broken Object Level Authorization | [API Security 3.1 객체 수준 인가 결함 — BOLA](api-security.md#31-객체-수준-인가-결함--bola), [Authorization Attacks 3.1 객체 수준 인가 결함 — IDOR·BOLA](../access-control/authorization-attacks.md#31-객체-수준-인가-결함--idorbola) |
| API2 | Broken Authentication | [Token Security](../pki-identity/token-security.md), [Identity Attacks](../pki-identity/identity-attacks.md) |
| API3 | Broken Object Property Level Authorization | [API Security 3.2 속성 수준 인가 결함 — BOPLA](api-security.md#32-속성-수준-인가-결함--bopla) |
| API4 | Unrestricted Resource Consumption | [API Security 3.4 제한 없는 자원 소비](api-security.md#34-제한-없는-자원-소비) |
| API5 | Broken Function Level Authorization | [API Security 3.3 기능 수준 인가 결함 — BFLA](api-security.md#33-기능-수준-인가-결함--bfla), [Authorization Attacks 3.2 기능 수준 인가 결함 — BFLA](../access-control/authorization-attacks.md#32-기능-수준-인가-결함--bfla) |
| API6 | Unrestricted Access to Sensitive Business Flows | [Business Logic & Automated Threats](business-logic-automated-threats.md) |
| API7 | Server Side Request Forgery | [Request Forgery 3.2 SSRF 시나리오](request-forgery.md#32-ssrf-시나리오) |
| API8 | Security Misconfiguration | [Browser Security Model 3.4 CORS](browser-security-model.md#34-cors--읽기를-허용하는-예외), [Web & Application Security in Practice](web-app-security-in-practice.md) |
| API9 | Improper Inventory Management | [API Security 3.6 관리되지 않는 API — 인벤토리 결함](api-security.md#36-관리되지-않는-api--인벤토리-결함) |
| API10 | Unsafe Consumption of APIs | [API Security 3.7 외부 API의 안전하지 않은 소비](api-security.md#37-외부-api의-안전하지-않은-소비) |

### 1.5 다른 하위 영역과의 관계

| 하위 영역 | 웹·애플리케이션 보안과의 관계 |
|-----------|------------------------------|
| [Secure Development](../secure-development/README.md) | 취약점을 만들지 않는 코딩 기준, 요구사항(ASVS), 검사 도구 |
| [Access Control](../access-control/README.md) | 객체·기능 수준 인가의 모델과 공격 원리 |
| [PKI & Identity](../pki-identity/README.md) | 로그인, 세션 쿠키, OAuth·OIDC(OpenID Connect) 토큰 |
| [Cryptography](../cryptography/README.md) | HTTPS(Hypertext Transfer Protocol Secure)와 TLS, 토큰 서명, 비밀번호 저장 |
| [Security Operations](../security-operations/README.md) | 웹·API 로그, 비정상 요청과 계정 탈취(Account Takeover) 탐지 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Web Security Fundamentals](web-security-fundamentals.md) | 웹 애플리케이션 구성과 요청 경로, HTTP(Hypertext Transfer Protocol) 요청·응답과 상태 관리, 신뢰 경계와 공격 표면(Attack Surface), 취약점 분류 체계(OWASP Top 10·CWE:Common Weakness Enumeration·CAPEC:Common Attack Pattern Enumeration and Classification)의 관계 | 핵심 |
| 02 | [Browser Security Model](browser-security-model.md) | Origin과 SOP(Same-Origin Policy), Site와 쿠키 `SameSite`, CORS(Cross-Origin Resource Sharing), CSP(Content Security Policy), 보안 응답 헤더(HSTS:HTTP Strict Transport Security·클릭재킹 방어 등) | 핵심 |
| 03 | [Injection](injection.md) | 데이터가 명령으로 해석되는 구조, SQL·NoSQL·OS 명령·LDAP(Lightweight Directory Access Protocol)·템플릿 주입(SSTI:Server-Side Template Injection), 매개변수화·허용 목록(Allowlist)·최소 권한(Least Privilege) | 핵심 |
| 04 | [Cross-Site Scripting](cross-site-scripting.md) | Reflected·Stored·DOM(Document Object Model) 기반 XSS, 출력 맥락별 인코딩, 자동 이스케이프 템플릿과 HTML(Hypertext Markup Language) 정제, CSP·Trusted Types | 핵심 |
| 05 | [Request Forgery — CSRF·SSRF](request-forgery.md) | 요청 주체의 혼동, CSRF와 `SameSite`·토큰·Origin 확인, SSRF와 내부·메타데이터 주소, 목적지 허용 목록·네트워크 분리(Network Segmentation) | 핵심 |
| 06 | [File & Parser Attacks](file-parser-attacks.md) | 파일 업로드, 경로 조작, XXE, 안전하지 않은 역직렬화, 구성 요소 간 해석 차이 | 확장 |
| 07 | [API Security](api-security.md) | REST(Representational State Transfer)·GraphQL API의 공격 표면, 객체·속성·기능 수준 인가(BOLA·BOPLA:Broken Object Property Level Authorization·BFLA), 제한 없는 자원 소비(Unrestricted Resource Consumption), API 인벤토리와 명세(OpenAPI)·게이트웨이, 외부 API 소비 | 확장 |
| 08 | [Business Logic & Automated Threats](business-logic-automated-threats.md) | 업무 흐름 우회, 경쟁 조건(Race Condition), 자동화 위협(OWASP Automated Threats to Web Applications)과 봇 대응, 민감한 업무 흐름 보호 | 확장 |
| 09 | [Web & Application Security in Practice](web-app-security-in-practice.md) | WAF·RASP(Runtime Application Self-Protection)의 역할과 한계, 웹 점검 방법(OWASP WSTG:Web Security Testing Guide·ASVS), Cloud·5G SBA(Service Based Architecture)·AI 애플리케이션 적용 | 확장 |

- **핵심 과정(01~05)**: 웹의 신뢰 구조와 가장 흔한 세 갈래(주입, 스크립트 실행, 요청 위조)를 다룬다.
- **확장 과정(06~09)**: 파일·파서, API, 업무 논리, 실제 적용과 점검으로 넓힌다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 주입·XSS와 코딩 기준 | 03·04는 공격 원리·시나리오·방어 구조, [Secure Coding](../secure-development/secure-coding.md)은 코드 작성 기준과 결함 유형 |
| 인가 결함 | [Authorization Attacks](../access-control/authorization-attacks.md)는 인가 공격의 일반 원리(IDOR:Insecure Direct Object Reference는 전통적인 취약점 패턴 명칭, BOLA는 OWASP API Security Top 10의 위험 범주 명칭), 07은 API에서 드러나는 모습(속성 수준 인가, 대량 할당, 기능 수준 인가) |
| 쿠키 | 02는 브라우저가 쿠키를 언제 보내는가(`SameSite`·Origin), [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)은 세션의 발급·갱신·만료 |
| SSRF와 클라우드 | 05는 SSRF의 원리와 애플리케이션 방어, [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스)는 메타데이터 서비스(Metadata Service) 쪽 방어 |
| 업무 논리 | 08은 운영 중인 업무 흐름의 악용과 자동화 공격, [Security Requirements 3.3 오용 사례](../secure-development/security-requirements.md#33-오용-사례)는 설계 단계에서 오용을 찾는 방법 |
| 점검 | 09는 웹 점검의 범위와 방법, [Security Testing](../secure-development/security-testing.md)은 SAST(Static Application Security Testing)·DAST(Dynamic Application Security Testing) 등 검사 기법 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>브라우저 모델"]
    A --> C["03<br>Injection"]
    B --> D["04<br>XSS"]
    B --> E["05<br>CSRF·SSRF"]
    C --> D
    C --> F["06<br>파일·파서"]
    A --> G["07<br>API"]
    G --> H["08<br>업무 논리"]
    D --> I["09<br>실무 적용"]
    E --> I
    F --> I
    H --> I
```

텍스트 설명: 01 기초에서 요청 경로와 신뢰 경계를 잡는다. 브라우저 모델(02)은 XSS(04)와 CSRF·SSRF(05)의 바탕이고, Injection(03)은 XSS와 파일·파서 공격(06)의 원리와 이어진다.
API 보안(07)은 업무 논리·자동화 위협(08)으로 넓어진다. 모두 실무 적용(09)에서 합쳐진다.

### 권장 학습 우선순위

1. **요청 경로와 신뢰 경계** — 어디서 데이터를 믿게 되는가 (01)
2. **브라우저가 지켜 주는 것과 못 지켜 주는 것** — Origin, 쿠키, 보안 헤더 (02)
3. **흔한 세 갈래** — 주입, 스크립트 실행, 요청 위조 (03, 04, 05)
4. **API와 업무 논리** — 인가와 흐름이 깨지는 곳 (07, 08)
5. **파일·파서** — 형식과 구조를 믿는 처리 (06)
6. **실무 적용** — 경계 방어의 한계와 점검 방법 (09). OWASP 목록과 문서의 대응은 [1.3](#13-owasp-top-102025와-이-지식베이스)·[1.4](#14-owasp-api-security-top-10-2023과-이-지식베이스)

---

## 3. 기준 표준

각 문서가 인용할 표준과 자료다.

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 웹 위험 목록 | OWASP Top 10:2025 (최신 정식판) | [01](web-security-fundamentals.md), 1.3 |
| API 위험 목록 | OWASP API Security Top 10 2023 | [07](api-security.md), 1.4 |
| 검증 요구사항 | OWASP ASVS 5.0 (안정판) | [09](web-app-security-in-practice.md) |
| 점검 방법 | OWASP WSTG — 안정판 4.2 기준. 5.0은 개발 중이라 기준에서 제외 | [09](web-app-security-in-practice.md) |
| 방어 구현 지침 | OWASP Cheat Sheet Series (주제별 방어 지침 모음) | [02](browser-security-model.md)~[08](business-logic-automated-threats.md) |
| 자동화 위협 | OWASP Automated Threats to Web Applications — 자동화된 소프트웨어로 정상 기능을 대량·비정상적으로 쓰는 행위까지 포함한 분류 | [08](business-logic-automated-threats.md) |
| HTTP | *RFC 9110* HTTP Semantics (Internet Standard) | [01](web-security-fundamentals.md) |
| Origin | *RFC 6454* The Web Origin Concept (Proposed Standard) | [02](browser-security-model.md) |
| 쿠키 | *RFC 6265* (Proposed Standard), *draft-ietf-httpbis-rfc6265bis* (Internet-Draft, 아직 RFC 아님) | [02](browser-security-model.md), [05](request-forgery.md) |
| CORS | WHATWG *Fetch Standard* (Living Standard) | [02](browser-security-model.md) |
| CSP | W3C *Content Security Policy Level 3* (Working Draft) | [02](browser-security-model.md), [04](cross-site-scripting.md) |
| HSTS | *RFC 6797* (Proposed Standard) | [02](browser-security-model.md) |
| 결함·공격 분류 | MITRE CWE, MITRE CAPEC | [01](web-security-fundamentals.md) |
| API 명세 | OpenAPI Specification | [07](api-security.md) |
| LLM 애플리케이션 출력 처리 | OWASP LLM Top 10 2026 | [09](web-app-security-in-practice.md) |

- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **인증 방식, 세션·토큰의 수명과 검증** → [PKI & Identity](../pki-identity/README.md), [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), [Token Security](../pki-identity/token-security.md)
- **인가 모델과 인가 공격의 일반 원리** → [Access Control](../access-control/README.md), [Authorization Attacks](../access-control/authorization-attacks.md)
- **코딩 기준과 CWE 결함 유형** → [Secure Coding](../secure-development/secure-coding.md)
- **보안 요구사항과 ASVS 검증 수준** → [Security Requirements](../secure-development/security-requirements.md)
- **SAST·DAST 등 검사 기법과 파이프라인 배치** → [Security Testing](../secure-development/security-testing.md)
- **TLS 프로토콜과 인증서 검증** → [TLS Overview](../cryptography/tls-overview.md)
- **웹 로그 수집·탐지·사고 대응(Incident Response)** → [Security Operations](../security-operations/README.md)
- **클라우드 관리 API·메타데이터 서비스·서버리스** → [Cloud Security](../../cloud-security/README.md)
- **5G SBA의 NF 간 API 위협** → [SBA & Service Security](../../5g-security/security-risks/06-sba-security/README.md)
- **LLM(Large Language Model) 애플리케이션 고유 위협(프롬프트 인젝션(Prompt Injection) 등)** → [LLM Security](../../ai-security/llm-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 웹·애플리케이션 보안 개념 |
|------|-----------------------------------|
| PKI & Identity | 로그인 API를 겨냥한 자격 증명(Credential) 공격, 세션 쿠키 탈취, 토큰 검증 누락 → [Identity Attacks](../pki-identity/identity-attacks.md) |
| Security Operations | 웹 서버·WAF·애플리케이션 로그, 비정상 API 호출과 계정 탈취 탐지 → [Threat Detection](../security-operations/threat-detection.md) |
| Cloud | SSRF로 메타데이터 서비스에 접근해 임시 자격 증명 탈취, API 게이트웨이와 관리형 WAF → [Cloud Security](../../cloud-security/README.md) |
| 5G | 5G 코어 제어 평면(Control Plane)의 NF(Network Function) 서비스는 SBI(Service Based Interface)로 상호작용하며, SBI는 HTTP/2와 JSON(JavaScript Object Notation) 기반의 RESTful 서비스 구조를 쓴다(*3GPP TS 29.500*). 보안 아키텍처와 보호 절차는 *3GPP TS 33.501 V19.7.0 (Release 19)*이 정한다. 사용자 평면 통신은 이 구조가 아니다. 객체·파라미터 조작, OAuth 2.0 토큰 오용, HTTP/2 자원 고갈(DoS:Denial of Service)은 웹·API 공격과 원리가 같다 → [SBA API Abuse](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md), [API Parameter Manipulation](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md), [HTTP/2 DoS](../../5g-security/security-risks/06-sba-security/06-07-HTTP2_DoS.md) |
| AI | LLM 애플리케이션도 웹·API 위에서 동작한다. 모델 출력을 출력 문맥에 맞는 검증·인코딩 없이 HTML·질의·명령·파일 경로·요청 주소에 쓰면 XSS·주입·경로 조작·SSRF로 이어질 수 있다(OWASP LLM Top 10 2026 기준 LLM10:2026 Improper Output Handling). 도구 호출(Tool Calling)은 API 인가 문제가 된다 → [Improper Output Handling](../../ai-security/llm-security/improper-output-handling.md) |
