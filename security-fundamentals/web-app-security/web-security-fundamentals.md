# Web Security Fundamentals (웹 보안 기초)

> 약어: IETF=인터넷 표준화 기구, RFC=IETF 표준 문서, MITRE=미국 비영리 연구기관(CWE·CAPEC 관리)

## 1. 개요 (What)

웹 보안은 **브라우저나 클라이언트가 보낸 요청이 서버와 그 뒤의 구성 요소를 지나는 동안, 공격자가 그 요청을 이용해 허락받지 않은 일을 하지 못하게 하는 것**이다.
웹 애플리케이션은 인터넷 어디서든 닿을 수 있고, 요청의 모든 부분을 보내는 쪽이 정한다. 그래서 서버는 받은 요청의 어느 부분도 그대로 믿을 수 없다.

이 문서는 다음을 다룬다.

- 웹 애플리케이션이 어떤 구성 요소로 이루어지고 요청이 어떤 경로로 흐르는가 ([2.1 요청이 지나는 경로](#21-요청이-지나는-경로))
- HTTP(Hypertext Transfer Protocol) 요청·응답의 구조와, 상태가 없는 프로토콜 위에서 로그인 상태를 유지하는 방법 ([3.1 HTTP 요청과 응답](#31-http-요청과-응답), [3.3 상태 관리](#33-상태-관리--쿠키와-토큰))
- 신뢰 경계(Trust Boundary)와 공격 표면(Attack Surface)을 어떻게 찾는가 ([3.4 신뢰 경계](#34-신뢰-경계--어디서부터-믿지-않는가), [3.5 공격 표면](#35-공격-표면-찾기))
- OWASP(Open Worldwide Application Security Project) Top 10, CWE(Common Weakness Enumeration), CAPEC(Common Attack Pattern Enumeration and Classification), CVE(Common Vulnerabilities and Exposures)가 서로 어떻게 다른가 ([3.6 취약점(Vulnerability) 분류 체계](#36-취약점-분류-체계--top-10cwecapeccve))

브라우저가 지켜 주는 경계(Origin·쿠키 전송 규칙·보안 헤더)는 [Browser Security Model](browser-security-model.md)에서, 개별 공격은 이어지는 문서에서 다룬다. 이 문서는 그 바탕이 되는 **요청의 구조와 신뢰의 위치**를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 요청이 지나는 경로

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant C as 브라우저
    participant E as CDN·WAF
    participant P as 리버스 프록시
    participant A as 애플리케이션
    participant D as DB·내부 API
    C->>E: HTTPS 요청
    E->>P: 필터링 후 전달
    P->>A: 헤더 추가·전달
    A->>D: 질의·내부 호출
    D-->>A: 결과
    A-->>C: 응답 (경계를 거꾸로 지남)
    Note over C,E: 요청 내용은 보내는 쪽이 정함
```

텍스트 설명: 브라우저가 보낸 HTTPS(Hypertext Transfer Protocol Secure) 요청은 CDN(Content Delivery Network)이나 WAF(Web Application Firewall) 같은 경계 장비, 리버스 프록시(Reverse Proxy)·부하 분산기(Load Balancer)를 지나 애플리케이션에 닿는다.
애플리케이션은 데이터베이스나 내부 API(Application Programming Interface)를 호출해 결과를 만들고, 응답은 같은 경로를 거꾸로 지나 브라우저로 돌아간다. 실제 구성은 조직마다 다르며 일부 구성 요소가 없거나 더 많을 수 있다.

| 구성 요소 | 하는 일 | 보안상 주의 |
|-----------|---------|------------|
| 브라우저·클라이언트 | 요청을 만들고 응답을 해석·실행 | 공격자가 완전히 통제할 수 있다. 클라이언트 쪽 검증은 사용 편의일 뿐 보안 통제(Security Control)가 아니다 |
| CDN·WAF | 캐시, 알려진 공격 패턴 차단, 트래픽 분산 | 우회 경로(원본 서버 직접 접속)가 있으면 효과가 없다. 애플리케이션 결함을 고치지 못한다 |
| 리버스 프록시·부하 분산기·API 게이트웨이 | TLS(Transport Layer Security) 종료, 전달, 인증·속도 제한 일부 | 원래 접속 주소 같은 정보를 헤더로 덧붙인다. 구성 요소마다 요청을 해석하는 방식이 다를 수 있다 |
| 애플리케이션 서버 | 인증·인가(Authorization), 업무 처리 | 대부분의 웹 취약점이 생기는 곳 |
| 데이터베이스·해석기 | 질의, 명령, 템플릿 처리 | 외부 데이터가 코드 부분으로 들어가면 주입 공격이 된다 |
| 내부 서비스 | 다른 API, 메타데이터 서비스(Metadata Service), 관리 기능 | 서버가 대신 요청을 보내면 외부에서 닿지 않던 곳에 닿는다 |
| 제3자 구성 요소 | 외부 스크립트, 라이브러리, 외부 API | 내 페이지·서버 안에서 내 권한으로 실행된다 |

### 2.2 왜 웹은 공격받기 쉬운가

- **누구나 닿는다.** 인터넷에 공개된 애플리케이션은 공격자가 시간 제한 없이 반복해서 시험할 수 있다.
- **요청의 모든 부분을 보내는 쪽이 정한다.** URL(Uniform Resource Locator), 파라미터, 헤더, 쿠키, 본문, 숨긴 입력 필드, 화면에서 비활성화한 버튼이 보내는 값까지 바꿀 수 있다. 화면에 안 보이는 것은 숨긴 것이 아니다.
- **데이터와 코드가 같은 문자열로 섞인다.** SQL(Structured Query Language) 질의, HTML(Hypertext Markup Language), 셸 명령은 모두 문자열이라, 외부 데이터를 이어 붙이면 데이터가 명령의 일부가 될 수 있다.
- **브라우저는 여러 사이트의 코드를 한 사용자 권한으로 실행한다.** 다른 사이트가 사용자의 브라우저를 통해 내 사이트에 요청을 보낼 수 있다.
- **구성 요소가 많다.** 프록시·캐시·프레임워크·라이브러리가 각자 요청을 해석하고, 그 해석이 어긋나는 지점이 공격 지점이 된다.

### 2.3 방어의 기본 방향

| 원칙 | 웹에서의 의미 |
|------|--------------|
| 서버에서 판단한다 | 인증·인가·입력 검증(Input Validation)·가격 계산은 서버에서 한다. 클라이언트가 보낸 판단 결과(`isAdmin=true`, 계산된 금액)를 믿지 않는다 |
| 데이터와 코드를 분리한다 | 매개변수화된 질의, 출력 맥락에 맞는 인코딩, 문자열 결합 대신 안전한 API |
| 기본 거부(Default Deny) | 정해진 형식·값·목적지만 허용하고 나머지는 거부 |
| 요청마다 인가 | 로그인했는지가 아니라 이 사용자가 **이 객체·이 기능**을 쓸 수 있는지 매번 확인 → [Authorization Attacks](../access-control/authorization-attacks.md) |
| 경계 장비는 보조 | WAF·게이트웨이는 시간을 벌고 잡음을 줄이지만, 애플리케이션의 결함을 대신 고치지 않는다 |

이 원칙을 코드 수준 기준으로 옮긴 것은 [Secure Coding](../secure-development/secure-coding.md)에 있다.

## 3. 상세 (Details)

### 3.1 HTTP 요청과 응답

HTTP 요청은 **메서드, 대상(경로와 쿼리), 헤더, 본문**으로, 응답은 **상태 코드, 헤더, 본문**으로 이루어진다.

```
POST /orders?coupon=SPRING HTTP/1.1
Host: shop.example
Cookie: session=...
Content-Type: application/json

{"itemId": 1001, "quantity": 2}
```

| 부분 | 예 | 공격자가 바꿀 수 있는가 |
|------|----|:---:|
| 메서드 | `GET`, `POST`, `PUT`, `DELETE` | 예 |
| 경로·쿼리 | `/orders?coupon=SPRING` | 예 |
| 헤더 | `Host`, `Cookie`, `Authorization`, `Content-Type`, `Origin`, `Referer` | 예 (브라우저 안의 스크립트는 Fetch 표준이 금지한 요청 헤더(`Host`, `Cookie`, `Origin`, `Content-Length` 등)를 직접 설정할 수 없다. 그러나 curl 같은 일반 HTTP 클라이언트는 대부분의 헤더를 마음대로 보낼 수 있으므로, 브라우저의 제한을 서버가 헤더를 믿을 근거로 삼지 않는다) |
| 본문 | JSON(JavaScript Object Notation), 폼 데이터, 파일 | 예 |

- **메서드의 의미를 지킨다.** `GET`은 조회용(안전한 메서드(Safe Method))이다. `GET` 요청으로 상태를 바꾸면(삭제·송금) 링크 하나, 이미지 태그 하나로 그 동작이 일어나고 캐시·로그·주소 기록에도 남는다 → 메서드 속성은 [5.2 메서드의 속성](#52-메서드의-속성)
- **상태 코드는 정보를 흘린다.** "없는 사용자"와 "비밀번호 틀림"을 다른 응답으로 구분하면 계정 존재 여부를 알려 준다. 상세 오류 메시지·스택 추적은 내부 구조를 알려 준다.
- **HTTP/1.1, HTTP/2, HTTP/3은 전송 방식이 다르지만 메서드·상태 코드·헤더 같은 의미는 공통이다.** 보안 판단은 대부분 이 공통 의미 위에서 한다 → [5.1 HTTP 규격 체계](#51-http-규격-체계)

### 3.2 헤더를 믿을 때 생기는 문제

헤더는 요청의 일부라 보내는 쪽이 정한다. 특히 다음 헤더를 근거로 보안 판단을 하면 문제가 된다.

| 헤더 | 흔한 오용 | 결과 | 대응 |
|------|----------|------|------|
| `X-Forwarded-For`·`Forwarded` | 이 값을 클라이언트 IP로 보고 접근 통제(Access Control)·속도 제한 | 공격자가 값을 바꿔 차단 우회, 로그 위조 | 신뢰 경계 밖에서 온 값은 믿지 않는다. 신뢰하는 프록시를 명시하고, 그 프록시가 추가·정규화한 값만 클라이언트 주소 판단에 쓴다. 프록시와 애플리케이션 사이 구간도 보호한다 |
| `Host` | 이 값으로 비밀번호 재설정 링크·리다이렉트 주소 생성 | 공격자 도메인을 가리키는 재설정 링크가 피해자에게 발송될 수 있음 | 허용된 호스트 목록으로 검증하거나 설정값으로 주소 생성 |
| `Referer`·`Origin` | 유일한 인가 근거로 사용 | 위조·누락 상황을 처리하지 못함 | 인가는 세션·토큰으로 하고, Origin 확인은 CSRF(Cross-Site Request Forgery) 방어의 보조 수단으로 |
| 내부 전용 헤더 (`X-User-Id`, `X-Internal`) | 게이트웨이가 붙인다고 가정하고 그대로 신뢰 | 외부에서 같은 헤더를 보내면 다른 사용자로 위장 | 경계에서 외부 요청의 해당 헤더를 제거하고, 내부 구간은 따로 인증 |

### 3.3 상태 관리 — 쿠키와 토큰

HTTP는 **상태가 없는(stateless) 프로토콜**이다. 각 요청은 독립적이라, 서버는 이전 요청과 이번 요청이 같은 사용자인지 스스로 알지 못한다. 그래서 로그인 상태를 요청마다 실어 보낸다. 상태가 없다는 것은 세션을 유지할 수 없다는 뜻이 아니라, 각 요청의 의미가 이전 요청과의 연결 상태에 기대지 않는다는 뜻이다. 세션은 쿠키·토큰과 서버 쪽 세션 저장소로 그 위에 만든다.

| 방식 | 동작 | 웹 보안에서의 특징 |
|------|------|-------------------|
| 세션 쿠키 | 서버가 세션 ID를 쿠키로 주고, 브라우저가 이후 요청에 자동으로 붙인다 | **자동으로 붙는다**는 점이 CSRF의 원인이 된다. `HttpOnly`(스크립트 접근 차단)·`Secure`(HTTPS에서만 전송)·`SameSite`(교차 사이트 요청의 쿠키 전송 제한) 속성으로 노출과 전송 범위를 줄인다. `HttpOnly`는 XSS 자체를 막지 않고, `Secure`는 HTTPS 접속을 강제하지 않는다(강제는 HSTS(HTTP Strict Transport Security)) |
| `Authorization` 헤더의 토큰 | 클라이언트 코드가 Access Token을 요청마다 직접 붙인다 | 브라우저가 자동으로 보내지 않는 구조라면 CSRF 위험이 일반적으로 낮다. 그러나 토큰을 스크립트가 읽을 수 있는 곳에 두면 XSS(Cross-Site Scripting)로 탈취될 수 있고, XSS가 생기면 토큰을 훔치지 않고도 사용자 권한으로 요청을 보낼 수 있다 |

- 토큰 방식이라도 브라우저가 인증 정보를 자동으로 붙이는 구성(토큰을 쿠키에 저장, 브라우저가 기억한 Basic 인증 정보 등)이면 CSRF 위험은 쿠키 방식과 같다. CSRF 위험은 헤더 이름이 아니라 **자동 전송 여부**로 판단한다.
- 어느 방식이든 **상태를 담은 값은 서버가 검증한다.** 쿠키 안에 사용자 ID·권한을 평문으로 넣고 그대로 믿으면 바꿔치기된다.
- 세션 ID의 생성·갱신·만료와 로그아웃은 [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), 토큰의 형식과 검증은 [Token Security](../pki-identity/token-security.md)에서 다룬다.
- 브라우저가 쿠키를 **언제 보내는가**(`SameSite`, Site와 Origin의 차이)는 [Browser Security Model](browser-security-model.md)에서 다룬다.

### 3.4 신뢰 경계 — 어디서부터 믿지 않는가

신뢰 경계(Trust Boundary)는 **데이터나 요청의 신뢰 수준이 바뀌는 지점**이다. 경계를 넘어 들어오는 것은 검증하고, 경계를 넘어 나가는 것은 받는 쪽 맥락에 맞게 처리한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph U["신뢰하지 않음"]
        C["브라우저<br>외부 클라이언트"]
        X["외부 API 응답<br>업로드 파일"]
    end
    subgraph S["애플리케이션"]
        A["입력 검증<br>인증·인가"]
    end
    subgraph I["해석기·내부"]
        D["DB·템플릿<br>OS 명령"]
        N["내부 서비스"]
    end
    C --> A
    X --> A
    A --> D
    A --> N
```

텍스트 설명: 브라우저와 외부 클라이언트, 외부 API의 응답, 업로드된 파일은 신뢰하지 않는 영역에서 온다. 애플리케이션은 이것들을 받아 검증하고 인증·인가를 판단한다.
애플리케이션이 데이터베이스·템플릿·운영체제 명령 같은 해석기나 내부 서비스로 데이터를 넘길 때 다시 경계를 넘는다. 이때는 받는 쪽이 데이터를 코드로 해석하지 않도록 매개변수화·인코딩을 적용한다.

| 경계 | 들어올 때 | 나갈 때 |
|------|----------|--------|
| 클라이언트 → 애플리케이션 | 형식·길이·범위·허용 값 검증, 인증·인가 | — |
| 애플리케이션 → 해석기 | — | 매개변수화된 질의, 안전한 API, 출력 맥락별 인코딩 |
| 애플리케이션 → 브라우저(응답) | — | HTML·JavaScript·URL 맥락에 맞는 인코딩, 보안 응답 헤더 |
| 외부 API·파일 → 애플리케이션 | 사용자 입력과 같은 수준으로 검증 (신뢰하는 업체의 응답이라도) | — |
| 애플리케이션 → 내부 서비스 | — | 목적지 허용 목록(Allowlist), 서비스 간 인증, 최소 권한(Least Privilege) |

- **"내부에서 왔으니 안전하다"는 가정이 가장 흔한 실수다.** 데이터베이스에 저장된 값도 처음에는 사용자가 넣은 것이다(Stored XSS·2차 SQL 주입의 원인). 내부 API도 공격자가 SSRF(Server-Side Request Forgery)로 부르면 외부 요청과 같다.
- 신뢰 경계를 그리는 방법은 [Threat Modeling](../threat-modeling/README.md)의 데이터 흐름도, 영역 분리 설계는 [Security Architecture Fundamentals](../security-architecture/security-architecture-fundamentals.md)에서 다룬다.

### 3.5 공격 표면 찾기

공격 표면(Attack Surface)은 **공격자가 입력을 넣거나 동작을 일으킬 수 있는 지점 전체**다. 문서화된 화면과 API만 세면 실제보다 작게 보인다.

| 종류 | 놓치기 쉬운 예 |
|------|---------------|
| 진입점 | 모바일 앱 전용 API, 이전 버전 API(`/v1/`), 웹훅 수신 주소, 관리자 화면 |
| 입력 위치 | 쿼리·본문뿐 아니라 헤더, 쿠키, 파일 이름, 파일 내용(메타데이터 포함), JSON의 예상 밖 필드 |
| 개발·운영 흔적 | 디버그·상태 확인 엔드포인트, API 문서 페이지, 백업 파일, 소스맵, 기본 계정이 남은 관리 콘솔 |
| 간접 입력 | 다른 시스템이 저장한 데이터, 외부 API 응답, 메시지 큐, 이메일로 들어오는 내용 |
| 서버가 대신 하는 일 | URL로 이미지 가져오기, 웹훅 발송, 문서 변환, 미리보기 생성 |
| 제3자 구성 요소 | 외부에서 불러오는 스크립트, 오픈소스 라이브러리와 프레임워크 → [Software Supply Chain Security](../secure-development/software-supply-chain.md) |

- 단일 페이지 애플리케이션(SPA:Single-Page Application)에서는 화면 로직이 브라우저로 옮겨 가고 서버는 API만 남는다. 화면에서 메뉴를 숨겨도 **API는 그대로 열려 있다.** 인가는 API마다 서버에서 한다.
- 공격 표면을 줄이는 가장 확실한 방법은 **쓰지 않는 것을 없애는 것**이다. 쓰지 않는 엔드포인트·이전 API 버전·디버그 기능을 운영 환경에서 제거한다 → [Secure by Design](../security-architecture/secure-by-design.md)

### 3.6 취약점 분류 체계 — Top 10·CWE·CAPEC·CVE

웹 취약점을 이야기할 때 쓰는 이름들은 서로 **다른 질문**에 답한다.

| 체계 | 질문 | 단위 | 예 |
|------|------|------|-----|
| OWASP Top 10 | 무엇부터 신경 써야 하는가 | 위험 범주 (여러 결함 유형을 묶음) | A05:2025 Injection |
| CWE | 코드·설계에 어떤 종류의 결함이 있는가 | 결함 유형 | CWE-89 SQL Injection |
| CAPEC | 공격자는 그 결함을 어떤 방식으로 이용하는가 | 공격 패턴 | CAPEC-66 SQL Injection |
| CVE | 어느 제품의 어느 버전에 실제로 있는가 | 공개된 개별 취약점의 식별자 (분류 체계가 아님) | 특정 제품 버전의 SQL 주입 취약점 하나 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    T["OWASP Top 10<br>위험 범주"] --- M(["여러 CWE를<br>묶음"]) --> W["CWE<br>결함 유형"]
    P["CAPEC<br>공격 패턴"] --- E(["어떤 결함을<br>노리는지 연결"]) --> W
    V["CVE<br>개별 취약점 식별자"] --- R(["원인 결함<br>CWE 매핑"]) --> W
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class M,E,R aux
```

텍스트 설명: CWE가 가운데에 있다. OWASP Top 10의 각 위험 범주는 여러 CWE를 묶은 것이고, CAPEC의 공격 패턴은 그 공격이 노리는 CWE와 연결된다. CVE는 개별 취약점을 식별하는 번호이며, CVE 레코드에 원인 결함 유형으로 CWE를 매핑할 수 있다. 하나의 CWE에 여러 CAPEC이, 하나의 CAPEC에 여러 CWE가 연결될 수 있다.

- **Top 10은 인식 제고 문서다.** 위험 식별·교육·우선순위 설정에 쓰지만, "Top 10을 모두 점검했다"가 "안전하다"는 뜻은 아니다. 검증 요구사항은 OWASP ASVS(Application Security Verification Standard)로 정한다 → [Security Requirements 3.4 OWASP ASVS와 검증 수준](../secure-development/security-requirements.md#34-owasp-asvs와-검증-수준)
- **CWE는 개발자가, CAPEC은 점검자와 위협 모델링 담당이 주로 쓴다.** 코드 결함을 고칠 때는 CWE로, 어떤 공격을 시험할지 정할 때는 CAPEC으로 접근한다. CWE 구조는 [Secure Coding 5.1 CWE의 구조](../secure-development/secure-coding.md#51-cwe의-구조)에 있다.
- **CVE는 우리 코드의 결함이 아니라 쓰는 제품·라이브러리의 결함을 관리할 때** 쓴다. CWE·CAPEC은 MITRE가 관리하는 분류 체계이고, CVE는 CVE Program이 관리하는 식별 체계다 → [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md)
- 체계 간 연결은 대응 관계를 보여 주는 참조이며, 한 항목이 다른 체계의 한 항목과 1:1로 대응하지 않는 경우가 많다 → 대표 예는 [5.3 같은 취약점을 체계별로 보면](#53-같은-취약점을-체계별로-보면)

### 3.7 어디에 쓰이는가

| 영역 | 웹 보안 기초의 적용 |
|------|-------------------|
| Cloud | 클라우드 콘솔과 관리 API도 웹 애플리케이션이다. 서버가 대신 요청을 보내는 기능은 메타데이터 서비스로 이어질 수 있다 → [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스) |
| 5G | 5G 코어 제어 평면(Control Plane)의 NF(Network Function) 서비스는 SBI(Service Based Interface)에서 HTTP/2 기반 API로 상호작용한다. 요청의 모든 부분을 검증하고 요청마다 인가하는 원칙이 그대로 적용된다 → [SBA API Abuse](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md) |
| AI | LLM(Large Language Model) 애플리케이션에서는 모델 출력과 검색해 온 문서도 신뢰 경계 밖에서 온 데이터로 다룬다 → [LLM Security](../../ai-security/llm-security/README.md) |
| 보안 운영(Security Operations) | 요청 ID·인증 결과·인가 실패를 남겨 경로 전체를 추적한다 → [Security Logging](../security-operations/security-logging.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 클라이언트 쪽 검증만 함 | 프록시 도구로 요청을 바꿔 검증 우회 | 같은 검증을 서버에서 다시 한다 |
| 숨긴 필드·클라이언트 계산값을 믿음 (가격, 권한, 사용자 ID) | 가격 조작, 권한 상승(Privilege Escalation), 다른 사용자로 위장 | 서버가 가진 값으로 다시 계산·조회 |
| 화면에서 메뉴만 숨김 | API를 직접 호출하면 기능 실행 | API마다 서버에서 기능 수준 인가 |
| `GET` 요청으로 상태 변경 | 링크·이미지 태그로 동작 유도, 주소가 로그·기록에 남음 | 상태 변경은 `POST` 등 안전하지 않은 메서드로, CSRF 방어 적용 |
| `X-Forwarded-For`를 그대로 신뢰 | IP 기반 차단·속도 제한 우회, 로그 위조 | 신뢰하는 프록시가 추가·정규화한 값만 사용 |
| `Host` 헤더로 절대 주소 생성 | 재설정 링크 등이 공격자 도메인을 가리킴 | 허용 호스트 목록 또는 설정값 사용 |
| 게이트웨이가 붙이는 내부 헤더를 무조건 신뢰 | 외부에서 같은 헤더를 보내 위장 | 경계에서 외부 요청의 내부 헤더 제거, 내부 구간 인증 |
| 저장된 데이터·외부 API 응답을 신뢰 | Stored XSS, 2차 주입 | 출처와 관계없이 사용 시점의 맥락에 맞게 처리 |
| 상세 오류·스택 추적 노출, 계정 존재 여부를 다른 응답으로 구분 | 내부 구조·계정 목록 노출 | 일반화된 오류 응답, 상세는 서버 로그에만 |
| WAF만 믿고 코드를 고치지 않음 | 우회 기법이나 원본 서버 직접 접속으로 공격 | WAF는 보조, 결함은 코드에서 수정 |
| 쓰지 않는 엔드포인트·디버그 기능 방치 | 잊힌 공격 표면 | API 목록 관리, 운영 환경에서 제거 |

점검 시 확인할 것: 요청 경로상의 구성 요소 목록과 각 구성 요소의 역할, 원본 서버 직접 접속 차단 여부, 서버 쪽 입력 검증과 인가의 위치, 신뢰하는 프록시와 전달 헤더 처리 방식, `Host` 헤더 검증, 내부 전용 헤더의 경계 제거, 메서드별 상태 변경 여부, 오류 응답 형식, 문서화되지 않은 엔드포인트·이전 API 버전·디버그 기능, 외부 스크립트와 외부 API 응답의 처리 방식.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 HTTP 규격 체계

HTTP는 버전과 관계없는 **의미(Semantics)** 와 버전별 **전송 형식**을 나눠 정의한다.

| 규격 | 다루는 내용 | 지위 |
|------|------------|------|
| *RFC 9110* HTTP Semantics | 메서드, 상태 코드, 헤더 필드의 의미 (모든 버전 공통) | Internet Standard |
| *RFC 9111* HTTP Caching | 캐시 동작 | Internet Standard |
| *RFC 9112* HTTP/1.1 | 텍스트 기반 메시지 형식, 연결 관리 | Internet Standard |
| *RFC 9113* HTTP/2 | 이진 프레임, 스트림 다중화 | Proposed Standard |
| *RFC 9114* HTTP/3 | QUIC 위의 HTTP | Proposed Standard |

- 점검 관점에서 중요한 것은 **구성 요소 사이의 해석 차이**다. 예를 들어 HTTP/1.1 본문 길이를 `Content-Length`와 `Transfer-Encoding` 중 무엇으로 판단하는지가 프록시와 애플리케이션 서버에서 다르면, 한 요청 안에 다른 요청을 끼워 넣는 HTTP Request Smuggling이 가능해진다. 실제 공격 가능 여부는 구현과 프록시 구성에 따라 다르다. 방어의 핵심은 구성 요소 간 파싱 일관성, 모호하거나 형식이 잘못된 메시지 거부, 안전한 연결 재사용이다. 해석 차이 공격은 [File & Parser Attacks 3.5 구성 요소 간 해석 차이](file-parser-attacks.md#35-구성-요소-간-해석-차이)에서 다룬다.
- 캐시가 요청의 일부(일부 헤더 등)를 캐시 키에 넣지 않은 채 그 값에 따라 달라지는 응답을 저장하면, 공격자가 만든 응답이 다른 사용자에게 제공될 수 있다(Web Cache Poisoning). 사용자별 응답이 공용 캐시에 저장되지 않게 `Cache-Control`을 지정한다.

### 5.2 메서드의 속성

*RFC 9110*은 메서드에 다음 속성을 정의한다.

| 메서드 | 안전(Safe) | 멱등(Idempotent) | 일반적 용도 |
|--------|:---:|:---:|------|
| `GET` | 예 | 예 | 조회 |
| `HEAD` | 예 | 예 | 본문 없이 헤더만 조회 |
| `OPTIONS` | 예 | 예 | 지원 기능 확인. CORS(Cross-Origin Resource Sharing) 사전 요청(preflight)에 쓰인다. 모든 OPTIONS 요청이 사전 요청인 것은 아니다 |
| `TRACE` | 예 | 예 | 받은 요청 메시지를 응답으로 되돌려 경로를 진단. 불필요한 메서드를 줄이고 XST(Cross-Site Tracing) 같은 정보 노출 위험을 낮추려고 운영 환경에서는 일반적으로 비활성화한다. XST는 현대 브라우저에서 과거보다 크게 제한된 공격 경로다 |
| `PUT` | 아니오 | 예 | 대상 자원 생성·교체 |
| `DELETE` | 아니오 | 예 | 삭제 |
| `POST` | 아니오 | 아니오 | 처리 요청 (생성, 실행) |
| `PATCH` | 아니오 | 아니오 | 부분 수정 (*RFC 5789*). 특정 PATCH 요청을 멱등하게 설계할 수는 있지만 메서드 자체가 멱등을 보장하지 않는다 |

- **안전**은 클라이언트가 서버 상태 변경을 요청하지 않는다는 **의미상 약속**이다. 로그 기록·통계 증가 같은 부수 효과까지 금지하지는 않는다. 서버 구현이 실제로 상태를 바꾸지 않는다는 보장은 아니며, 그 약속을 지키게 구현하는 것은 개발자의 몫이다.
- **멱등**은 같은 요청을 여러 번 보내도 의도한 효과가 한 번 보낸 것과 같다는 뜻이다. 로그·감사 기록(Audit Log)처럼 요청마다 달라지는 서버 내부 동작까지 같다는 뜻은 아니다. 재시도 안전성과 관련 있고, 중복 결제 같은 업무 논리 문제와 이어진다 → [Business Logic & Automated Threats 3.3 경쟁 조건(Race Condition)](business-logic-automated-threats.md#33-경쟁-조건-race-condition)
- 프레임워크가 메서드를 덮어쓰는 기능(`X-HTTP-Method-Override` 헤더, `_method` 파라미터 등)을 지원하면, 메서드 기준 접근 통제가 우회될 수 있다. 예를 들어 접근 통제가 원래 메서드(`POST`)로 권한을 확인한 뒤 프레임워크가 메서드를 `DELETE`로 바꿔 실행하면 둘이 어긋난다. 실제 우회 여부는 미들웨어 처리 순서에 달려 있다. 쓰지 않으면 끄고, 쓴다면 **실제로 실행되는 메서드**를 기준으로 권한을 확인하며 프록시·WAF·애플리케이션의 메서드 처리를 일치시킨다.

### 5.3 같은 취약점을 체계별로 보면

| 취약점 | OWASP Top 10:2025 | CWE | CAPEC |
|--------|-------------------|-----|-------|
| SQL 주입 | A05 Injection | CWE-89 | CAPEC-66 |
| XSS | A05 Injection | CWE-79 | CAPEC-63 |
| CSRF | A01 Broken Access Control | CWE-352 | CAPEC-62 |
| SSRF | A01 Broken Access Control | CWE-918 | CAPEC-664 |
| 경로 조작 (Path Traversal) | A01 Broken Access Control | CWE-22 | CAPEC-126 |
| 사용자가 바꿀 수 있는 키로 인가 우회 (IDOR:Insecure Direct Object Reference) | A01 Broken Access Control | CWE-639 | 직접 대응하는 단일 항목을 지정하지 않음 |
| 신뢰할 수 없는 데이터의 역직렬화(Deserialization) | A08 Software or Data Integrity Failures | CWE-502 | CAPEC-586 |

- 표는 대표 연결 예다. Top 10은 공격 이름별로 범주를 정하는 체계가 아니라 범주마다 CWE 목록을 묶는다. 실제 범주는 그 범주의 공식 CWE 매핑 목록과 대조해 정하고, CAPEC의 관련 CWE도 각 프로젝트의 공식 목록에서 확인한다.
- 경로 조작은 세분화된 항목도 있다(상대 경로 조작은 CWE-23, CAPEC-139). 표는 일반 항목 기준이다.
- 점검 보고서에는 위험 범주(Top 10)보다 **결함 유형(CWE)** 을 적는 편이 수정과 재발 방지에 유용하다. 같은 CWE가 반복되면 공통 구성 요소나 개발 기준의 문제다.

### 5.4 웹 점검 범위를 정할 때 확인할 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 구성 | 요청 경로 구성도(CDN·WAF·프록시·게이트웨이·애플리케이션·내부 서비스) | 원본 서버가 인터넷에서 직접 닿음 |
| 진입점 | API 명세, 라우팅 목록, 모바일·파트너 API 목록 | 명세에 없는 엔드포인트가 응답함 |
| 신뢰 헤더 | 프록시·게이트웨이의 헤더 추가·제거 설정 | 외부에서 보낸 내부 헤더가 애플리케이션까지 도달 |
| 인가 위치 | 인가를 처리하는 공통 구성 요소와 예외 목록 | 기능마다 인가 코드를 각자 작성 |
| 오류 처리 | 운영 환경 오류 응답 예시 | 스택 추적·프레임워크 버전 노출 |
| 제3자 | 외부 스크립트·외부 API 목록과 검증 방식 | 출처 목록이 없음 |

## 관련 문서

- 다음: [Browser Security Model](browser-security-model.md)
- 인가: [Authorization Attacks](../access-control/authorization-attacks.md)
- 세션과 토큰: [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), [Token Security](../pki-identity/token-security.md)
- 코딩 기준: [Secure Coding](../secure-development/secure-coding.md)
- 신뢰 경계 그리기: [Threat Modeling](../threat-modeling/README.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *RFC 9110* | HTTP 요청·응답 구조, 메서드의 안전·멱등 속성, 상태 코드 |
| *RFC 9111*, *RFC 9112*, *RFC 9113*, *RFC 9114* | 캐시, 버전별 전송 형식 |
| *RFC 5789* | `PATCH` 메서드 |
| OWASP Top 10:2025 | 위험 범주와 CWE 묶음, SSRF·XSS의 범주 위치 |
| MITRE CWE, MITRE CAPEC | 결함 유형과 공격 패턴의 정의, 체계 간 연결 |
