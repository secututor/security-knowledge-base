# Browser Security Model (브라우저 보안 모델)

> 약어: IETF=인터넷 표준화 기구, RFC=IETF 표준 문서, W3C=World Wide Web Consortium(웹 표준화 기구), WHATWG=Web Hypertext Application Technology Working Group(HTML·Fetch 표준 관리)

## 1. 개요 (What)

브라우저는 한 사용자의 권한으로 **여러 사이트의 코드를 동시에 실행하는 프로그램**이다. 은행 탭과 광고가 섞인 블로그 탭이 같은 브라우저 안에서 돌아간다. 브라우저 보안 모델은 이 사이트들이 **서로의 데이터를 읽거나 서로의 이름으로 행동하지 못하게 하는 규칙의 모음**이다.

이 문서는 다음을 다룬다.

- 브라우저가 "같은 출처"를 어떻게 판단하고, 무엇을 막고 무엇을 막지 않는가 ([3.1 Origin](#31-origin--출처의-단위), [3.2 Same-Origin Policy](#32-same-origin-policy--무엇을-막고-무엇을-막지-않는가))
- Origin과 Site의 차이, 쿠키가 언제 함께 전송되는가 ([3.3 Site와 쿠키 전송](#33-site와-쿠키-전송--samesite))
- 서버가 다른 Origin의 읽기를 허용하는 방법 ([3.4 CORS](#34-cors--읽기를-허용하는-예외))
- 서버가 응답 헤더로 브라우저에 추가 방어를 지시하는 방법 ([3.5 CSP](#35-csp--실행할-수-있는-것을-제한), [3.6 클릭재킹 방어](#36-클릭재킹-방어--다른-사이트에-끼워-넣기-막기), [3.7 HSTS](#37-hsts--https로만-접속하게-하기), [3.8 기타 보안 응답 헤더](#38-기타-보안-응답-헤더))

요청의 구조와 신뢰 경계(Trust Boundary)는 [Web Security Fundamentals](web-security-fundamentals.md), 세션 쿠키의 발급·갱신·만료는 [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)에 있다. 이 모델의 빈틈을 노리는 공격은 [Cross-Site Scripting](cross-site-scripting.md)과 [Request Forgery — CSRF·SSRF](request-forgery.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 필요한가

브라우저에는 사용자의 로그인 쿠키가 사이트마다 저장되어 있다. 규칙이 없다면 악성 사이트의 스크립트가 다음을 할 수 있다.

- 은행 사이트에 요청을 보내고 **응답(계좌 내역)을 읽는다**
- 다른 탭에 열린 메일 페이지의 내용을 읽는다
- 사용자가 모르게 은행 사이트를 투명하게 띄워 놓고 클릭을 가로챈다

브라우저 보안 모델은 이 중 **읽기**를 기본으로 막고, 나머지는 서버가 응답 헤더로 추가 방어를 켜도록 한다.

### 2.2 기본 차단과 서버의 지시

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    B["브라우저 기본 규칙<br>Same-Origin Policy"] --- R(["다른 Origin<br>응답 읽기 차단"]) --> S["서버 응답 헤더"]
    S --- C(["CORS<br>읽기 허용 예외"]) --> X1["허용 범위 확대"]
    S --- P(["CSP·프레임 제한<br>HSTS·쿠키 속성"]) --> X2["추가 제한"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class R,C,P aux
```

텍스트 설명: 브라우저는 기본 규칙인 Same-Origin Policy로 다른 Origin의 응답을 스크립트가 읽지 못하게 한다. 서버는 응답 헤더로 이 규칙을 조정한다.
CORS(Cross-Origin Resource Sharing)는 특정 Origin에 읽기를 **허용하는 예외**이고, CSP(Content Security Policy)·프레임 제한·HSTS(HTTP Strict Transport Security)·쿠키 속성은 브라우저에 **더 강한 제한**을 걸도록 지시한다.

- **브라우저 보안 모델은 브라우저 안에서만 동작한다.** curl 같은 도구나 서버 간 호출에는 적용되지 않는다. 서버는 이 규칙을 자기 보호 수단으로 믿지 않고, 인증·인가(Authorization)를 스스로 한다.
- 응답 헤더로 켜는 방어는 **서버가 보내지 않으면 없다.** 기본값이 안전하지 않은 항목이 많아 명시적으로 설정한다.

## 3. 상세 (Details)

### 3.1 Origin — 출처의 단위

Origin은 **스킴(scheme), 호스트(host), 포트(port)** 세 가지의 조합이다. 셋이 모두 같아야 같은 Origin이다.

| URL | `https://shop.example`과 같은 Origin인가 | 이유 |
|-----|:---:|------|
| `https://shop.example/cart` | 예 | 경로는 Origin에 포함되지 않음 |
| `http://shop.example` | 아니오 | 스킴이 다름 |
| `https://api.shop.example` | 아니오 | 호스트가 다름 (하위 도메인도 다른 Origin) |
| `https://shop.example:8443` | 아니오 | 포트가 다름 |

- 파일·샌드박스 문서 등 일부 상황에서는 어떤 Origin과도 같지 않은 **불투명(opaque) Origin**이 쓰이고, 요청 헤더에 `Origin: null`로 나타날 수 있다. `null`을 허용 목록(Allowlist)에 넣으면 이런 문서를 만들 수 있는 공격자에게 문을 연다.

### 3.2 Same-Origin Policy — 무엇을 막고 무엇을 막지 않는가

SOP(Same-Origin Policy, 동일 출처 정책)는 **한 Origin의 스크립트가 다른 Origin의 자원과 상호작용하는 방식을 제한**한다. 흔한 오해는 "다른 Origin으로의 요청을 막는다"는 것이다. 실제로는 다음과 같다.

| 상호작용 | 기본 동작 | 예 | 보안상 의미 |
|---------|----------|-----|------------|
| 다른 Origin으로 **요청 보내기** | 대체로 허용 | 폼 전송, 링크 이동, 이미지·스크립트 불러오기 | 요청은 서버에 닿고 쿠키가 붙을 수 있다 → CSRF(Cross-Site Request Forgery)의 바탕 |
| 다른 Origin 자원을 **끼워 넣기** | 대체로 허용 | `<img>`, `<script>`, `<iframe>`, CSS | 내 페이지에 남의 페이지를 띄울 수 있다 → 클릭재킹의 바탕 |
| 다른 Origin 응답을 **스크립트로 읽기** | 차단 | `fetch()` 결과 읽기, 다른 Origin `<iframe>`의 DOM(Document Object Model) 접근 | 데이터 탈취를 막는 핵심 |

- **SOP는 읽기를 막지, 요청을 막지 않는다.** 그래서 상태를 바꾸는 요청은 서버가 직접 CSRF 방어를 해야 한다.
- 끼워 넣기가 허용된다고 그 내용을 읽을 수 있는 것은 아니다. 다른 Origin 스크립트를 불러와 실행할 수는 있어도 그 소스를 읽지는 못한다. 다만 이미지 크기·로딩 성공 여부처럼 제한적인 정보는 새어 나갈 수 있어, SOP가 모든 교차 출처 정보 노출을 막는 장치는 아니다.
- 같은 Origin 안에서는 제한이 없다. 같은 Origin의 어느 페이지에서든 스크립트 주입(XSS:Cross-Site Scripting)이 생기면 SOP는 아무것도 막지 못한다. 사용자 업로드 콘텐츠처럼 위험한 내용은 **별도 Origin(별도 도메인)** 에서 제공하는 것이 좋다.
- 창 사이 통신 `postMessage`는 다른 Origin과 메시지를 주고받는 허용된 통로다. 받는 쪽은 `event.origin`을 확인하고 메시지의 구조와 허용된 명령인지도 검증하며, 보내는 쪽은 대상 Origin을 `*` 대신 명시한다.

### 3.3 Site와 쿠키 전송 — SameSite

쿠키의 전송 범위는 Origin이 아니라 **Site** 기준으로 판단하는 경우가 많다. Site는 대략 **스킴 + 등록 가능한 도메인**(예: `example.com`, `example.co.kr`)이다. 등록 가능한 도메인은 공개 접미사 목록(PSL:Public Suffix List)으로 정한다.

| 비교 | 같은 Origin | 같은 Site |
|------|:---:|:---:|
| `https://shop.example.com` ↔ `https://api.example.com` | 아니오 | 예 |
| `https://example.com` ↔ `https://example.com:8443` | 아니오 | 예 (Site는 포트를 보지 않음) |
| `https://example.com` ↔ `http://example.com` | 아니오 | 아니오 (스킴 포함 기준) |
| `https://a.example.com` ↔ `https://b.other.com` | 아니오 | 아니오 |

`SameSite` 쿠키 속성은 **교차 사이트(cross-site) 요청에 쿠키를 붙일지**를 정한다.

| 값 | 교차 사이트 요청에서 | 쓰임 |
|----|-------------------|------|
| `Strict` | 보내지 않음 (외부 사이트 링크로 처음 들어올 때도 인증 쿠키가 빠질 수 있음) | 송금·관리 기능처럼 민감한 세션 |
| `Lax` | 교차 사이트 최상위 탐색(주소 이동) 중 안전한 메서드(`GET` 등) 요청에만 보냄. 교차 사이트 `POST`나 `iframe` 안의 요청에는 보내지 않음 | 일반 로그인 세션 |
| `None` | 보냄. `Secure` 속성이 함께 있어야 함 | 다른 사이트에 끼워 넣어 쓰는 위젯·연합 로그인 등 |

- `SameSite`는 CSRF를 크게 줄이지만 **완전한 방어가 아니다.** 같은 Site의 다른 하위 도메인(침해되었거나 사용자 콘텐츠를 올리는 곳)에서 온 요청은 교차 사이트가 아니라 막지 못하고, `Lax`는 `GET` 최상위 탐색을 허용한다. `GET`으로 상태를 바꾸지 않고 CSRF 토큰·Origin 확인을 함께 쓴다.
- 속성을 생략하면 개정 초안은 `Lax`에 해당하는 기본 동작을 정의하고, 이를 적용한 브라우저도 있다. 그러나 브라우저별 구현과 호환성 예외(막 만들어진 쿠키에 한해 교차 사이트 `POST`를 잠시 허용하는 동작 등)가 있어, 이 예외를 일반 `Lax` 규칙과 혼동하지 않는다 → [Session & Token Lifecycle 5.3 쿠키 규격](../pki-identity/session-token-lifecycle.md#53-쿠키-규격). 보안상 중요한 쿠키는 기본값에 기대지 말고 **명시적으로 지정한다.**
- `Domain` 속성을 넣으면 쿠키가 하위 도메인 전체로 넓어진다. 필요 없으면 생략해 발급한 호스트에만 묶는다. `__Host-` 접두사는 `Secure`·`Path=/`·`Domain` 없음을 강제해 이 묶음을 보장한다 → [5.2 쿠키 접두사](#52-쿠키-접두사)

### 3.4 CORS — 읽기를 허용하는 예외

CORS는 **서버가 특정 다른 Origin의 스크립트에게 자기 응답을 읽어도 된다고 브라우저에 알려 주는** 방식이다. SOP를 약하게 만드는 쪽의 장치라, 잘못 설정하면 SOP가 막던 데이터 탈취가 다시 가능해진다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant P as app.example 페이지
    participant B as 브라우저
    participant S as api.example 서버
    P->>B: fetch PUT /items
    B->>S: OPTIONS 사전 요청<br>Origin·요청 메서드·헤더
    S-->>B: 허용 Origin·메서드·헤더
    B->>S: 실제 PUT 요청
    S-->>B: 응답 + 허용 Origin
    B-->>P: 허용된 경우에만 응답 전달
```

텍스트 설명: `app.example` 페이지의 스크립트가 `api.example`에 `PUT` 요청을 보내려 하면, 브라우저는 먼저 `OPTIONS` 사전 요청(preflight)으로 서버에 이 Origin·메서드·헤더를 허용하는지 묻는다.
서버가 허용하면 브라우저가 실제 요청을 보내고, 응답의 허용 Origin 헤더를 확인한 뒤에만 스크립트에 응답을 넘긴다. 사전 요청은 메서드가 `GET`·`HEAD`·`POST`가 아니거나, 요청 헤더나 `Content-Type`이 Fetch 표준의 CORS-safelisted 조건(목록에 든 헤더와 값 형식·길이 제한, `Content-Type`은 `application/x-www-form-urlencoded`·`multipart/form-data`·`text/plain`)을 벗어날 때 일어난다. 예를 들어 `Content-Type: application/json`이나 `Authorization` 헤더를 붙이면 사전 요청이 일어난다. 조건 안의 단순한 요청은 사전 요청 없이 바로 보내지고, 브라우저는 응답을 스크립트에 넘길지만 판단한다.

| 응답 헤더 | 의미 |
|-----------|------|
| `Access-Control-Allow-Origin` | 응답을 읽어도 되는 Origin (하나 또는 `*`) |
| `Access-Control-Allow-Credentials: true` | 쿠키 등 자격 증명을 붙인 요청의 응답도 읽게 허용. 값은 정확히 `true`여야 하고, 이때 허용 Origin은 `*`일 수 없음 |
| `Access-Control-Allow-Methods`·`-Headers` | 사전 요청에 대한 허용 메서드·헤더 |

- **CORS는 서버의 접근 통제(Access Control)가 아니다.** 브라우저가 응답을 스크립트에 넘길지를 정할 뿐이며, 단순한 요청은 CORS 판단 전에 이미 서버에 닿아 처리된다. API의 인증·인가는 따로 한다.
- 흔한 잘못된 설정:

| 설정 | 문제 |
|------|------|
| 요청의 `Origin` 값을 그대로 허용 Origin으로 되돌려 주면서 자격 증명 허용 | 모든 사이트가 로그인한 사용자의 데이터를 읽을 수 있음 |
| `Origin: null` 허용 | 샌드박스 문서 등으로 `null`을 만들 수 있는 공격자에게 허용 |
| 접미사·정규식 비교 실수 (`endsWith("example.com")`) | `attackerexample.com` 같은 도메인이 통과 |
| 하위 도메인 전체 허용 | 하위 도메인 하나가 뚫리면 API 데이터 노출 |

- 허용 Origin은 **정확히 일치하는 목록**으로 관리한다. 요청 Origin에 따라 `Access-Control-Allow-Origin` 값을 바꿔 돌려준다면, 캐시가 Origin별 응답을 구분하도록 `Vary: Origin`을 붙인다.

### 3.5 CSP — 실행할 수 있는 것을 제한

CSP는 **이 페이지에서 어떤 출처의 스크립트·스타일·프레임 등을 불러오고 실행할 수 있는지**를 서버가 응답 헤더 `Content-Security-Policy`로 브라우저에 지시하는 방식이다. 주입된 스크립트가 실행되지 않게 막는 **추가 방어 계층**이다.

```
Content-Security-Policy: script-src 'nonce-r4nd0m' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'self'
```

| 방식 | 내용 | 평가 |
|------|------|------|
| 출처 허용 목록 (`script-src https://cdn.example`) | 정해진 도메인의 스크립트만 허용 | 허용한 도메인에 사용자 업로드·JSONP(JSON with Padding) 같은 우회 지점이 있으면 뚫림 |
| Nonce 기반 | 응답마다 새로 만든 암호학적 난수 값을 헤더와 `<script>`에 같이 붙여, 값이 맞는 스크립트만 실행 | 권장되는 방식. 값이 예측 가능하거나 재사용되거나 공격자가 얻을 수 있으면 무의미 |
| Hash 기반 | 내용의 해시가 일치하는 인라인 스크립트만 실행 | 정적인 인라인 스크립트에 적합 |
| `'unsafe-inline'` | 인라인 스크립트 전체 허용 | 단독으로 쓰면 XSS 방어 효과를 대부분 잃음. CSP Level 2 이상 브라우저는 Nonce·Hash가 함께 있으면 이 값을 무시하므로, 구형 브라우저 호환용으로만 함께 둔다 |

- **CSP는 출력 인코딩(Output Encoding)을 대신하지 않는다.** 근본 방어는 XSS 자체를 만들지 않는 것이고, CSP는 그것이 실패했을 때 피해를 줄인다. XSS 방어 안에서의 CSP 설계는 [Cross-Site Scripting](cross-site-scripting.md)에서 다룬다.
- 처음부터 차단 모드로 켜면 정상 기능이 깨질 수 있다. `Content-Security-Policy-Report-Only` 헤더로 차단 없이 위반만 관찰해 정책을 다듬은 뒤 적용한다. 보고를 받으려면 보고 수신처 설정이 필요하고, Report-Only 정책은 `<meta>` 태그로 전달할 수 없다.

### 3.6 클릭재킹 방어 — 다른 사이트에 끼워 넣기 막기

클릭재킹(Clickjacking)은 공격자 페이지가 **정상 사이트를 투명한 프레임으로 겹쳐 띄우고** 사용자가 다른 것을 누른다고 믿게 하여 정상 사이트의 버튼(송금·권한 승인·설정 변경)을 누르게 하는 공격이다. SOP는 끼워 넣기를 막지 않으므로, 서버가 "나를 프레임에 넣지 말라"고 지시해야 한다.

| 방법 | 예 | 비고 |
|------|-----|------|
| CSP `frame-ancestors` | `frame-ancestors 'none'` 또는 `'self'` 또는 허용 Origin 목록 | 현재 권장. 여러 Origin 지정 가능 |
| `X-Frame-Options` | `DENY` 또는 `SAMEORIGIN` | 오래된 브라우저 호환용. `ALLOW-FROM`은 쓰지 않음 |

- 두 헤더를 함께 보내면 `frame-ancestors`를 지원하는 브라우저는 `X-Frame-Options`보다 그쪽을 우선한다. 예를 들어 `frame-ancestors 'none'`과 `X-Frame-Options: SAMEORIGIN`을 함께 보내면 같은 Origin의 프레임도 막힌다. 두 정책이 서로 다른 뜻이 되지 않게 맞춘다.
- 화면 스크립트로 프레임을 벗어나게 하는 방식(frame busting)은 우회가 쉬워 단독으로 쓰지 않는다.

### 3.7 HSTS — HTTPS로만 접속하게 하기

사용자가 주소창에 `shop.example`만 입력하면 브라우저는 처음에 HTTP로 접속할 수 있다. 그 첫 요청을 가로챈 공격자는 HTTPS로 넘어가지 못하게 막고 평문으로 통신을 중계할 수 있다(SSL Stripping). HSTS는 서버가 **"앞으로 정해진 기간 동안 나에게는 HTTPS로만 접속하라"** 고 브라우저에 지시하는 응답 헤더다.

```
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

| 항목 | 의미 |
|------|------|
| `max-age` | 브라우저가 이 지시를 기억하는 기간(초) |
| `includeSubDomains` | 하위 도메인에도 적용 |
| 효과 | 기간 동안 HTTP 주소를 자동으로 HTTPS로 바꾸고, 인증서 오류가 나면 사용자가 무시하고 진행할 수 없게 한다 |

- 브라우저는 **HTTPS 응답으로 받은 HSTS 헤더만** 따른다. HTTP 응답의 헤더는 무시한다.
- HSTS를 받기 전의 **첫 접속은 보호되지 않는다.** 이를 메우는 것이 HSTS preload다. preload는 *RFC 6797*이 정의한 프로토콜 기능이 아니라, 브라우저 제조사가 관리하며 브라우저에 미리 넣어 두는 호스트 목록이다. 등록하면 `includeSubDomains` 정책이 적용되어 모든 하위 도메인이 HTTPS를 지원해야 하고, 제거를 요청해도 브라우저 목록이 갱신·배포될 때까지 상당한 시간이 걸리므로 신중히 결정한다.
- TLS(Transport Layer Security) 자체는 [TLS Overview](../cryptography/tls-overview.md)에서 다룬다.

### 3.8 기타 보안 응답 헤더

| 헤더 | 하는 일 | 권장 예 |
|------|---------|---------|
| `X-Content-Type-Options` | 브라우저가 `Content-Type`을 무시하고 내용을 추측해 다른 형식(스크립트 등)으로 해석하는 것을 막음 | `nosniff` |
| `Referrer-Policy` | 다른 사이트로 이동할 때 `Referer`에 보낼 주소 범위를 제한 (주소 안의 토큰·개인정보 유출 방지) | `strict-origin-when-cross-origin` 또는 더 엄격하게 |
| `Permissions-Policy` | 카메라·위치·마이크 같은 브라우저 기능의 사용 범위 제한 | 쓰지 않는 기능은 끔 |
| `Cache-Control` | 사용자별·민감 응답이 공용 캐시나 공유 기기에 남지 않게 함 | 민감 응답에 `no-store` |
| `Cross-Origin-Opener-Policy` 등 교차 출처 격리 헤더 | 창 사이 관계를 격리하거나, 자원을 불러올 수 있는 범위를 정함 (헤더마다 역할이 다름) | 필요에 따라 → [5.3 교차 출처 격리 헤더](#53-교차-출처-격리-헤더) |

- `X-XSS-Protection`은 오래된 브라우저의 XSS 필터를 켜는 헤더로, 현대 브라우저에서는 쓰이지 않고 오히려 문제를 일으킨 적이 있다. 새로 설정하지 않는다.
- 보안 헤더는 **애플리케이션·프록시·CDN 중 한 곳에서 일관되게** 붙이고, 오류 페이지·정적 파일·API 응답에도 빠지지 않았는지 확인한다.

### 3.9 어디에 쓰이는가

| 영역 | 브라우저 보안 모델의 적용 |
|------|------------------------|
| Web·API | SPA(Single-Page Application)와 API가 다른 Origin에 있으면 CORS 설정이 핵심 점검 대상이 된다. 관리자 화면에는 `frame-ancestors 'none'`과 엄격한 CSP |
| 신원 | 연합 로그인·임베디드 위젯은 교차 사이트 쿠키(`SameSite=None`)가 필요해 CSRF 방어를 따로 한다. 브라우저의 제3자 쿠키 제한도 영향을 준다 → [Federation & SSO](../pki-identity/federation-sso.md) |
| Cloud | 객체 저장소·CDN에 CORS를 설정해 웹에서 직접 파일을 올리고 받는 구조에서, 허용 Origin을 넓게 열면 데이터가 노출된다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | SBI(Service Based Interface)의 NF 간 통신은 브라우저를 거치지 않아 SOP·CORS·`SameSite`·CSP가 적용되지 않는다. 그렇다고 통제가 필요 없는 것은 아니며 TLS, NF 간 인증·인가(OAuth 2.0 토큰), API 입력 검증(Input Validation)으로 보호한다. 운영 관리용 웹 콘솔에는 브라우저 보안 모델이 그대로 적용된다 → [5G Security](../../5g-security/README.md) |
| AI | 챗 화면이 모델 출력의 Markdown을 HTML로 그릴 때, 출력에 공격자가 정한 외부 이미지 주소가 섞이면 브라우저가 그 주소로 요청하면서 주소에 담긴 정보가 외부로 나갈 수 있다. CSP `img-src`를 신뢰하는 출처로 제한하면 허용되지 않은 외부 이미지 요청을 막아 이 위험을 줄인다. 단, `img-src *`나 공격자가 쓸 수 있는 이미지 프록시를 허용하면 효과가 약해지고, CSP는 이미지 요청만 제한할 뿐 XSS 방어·Markdown 렌더링의 입력 처리·링크 클릭 같은 다른 외부 통신을 대신하지 않는다 → [Improper Output Handling 3.2 Markdown 이미지와 링크 미리보기를 통한 반출](../../ai-security/llm-security/improper-output-handling.md#32-markdown-이미지와-링크-미리보기를-통한-반출) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| SOP가 다른 Origin으로의 요청을 막는다고 믿음 | CSRF 방어 없이 상태 변경 API 공개 | SOP는 읽기만 막는다. 상태 변경은 CSRF 방어 적용 |
| CORS를 API 접근 통제로 사용 | 브라우저 밖 클라이언트는 그대로 호출 | 인증·인가를 서버에서 따로 수행 |
| `Origin`을 그대로 반사하며 자격 증명 허용 | 모든 사이트가 로그인 사용자 데이터 읽기 | 정확히 일치하는 허용 Origin 목록, `Vary: Origin` |
| `Origin: null` 또는 하위 도메인 전체 허용 | 샌드박스 문서·침해된 하위 도메인에서 데이터 읽기 | `null` 거부, 필요한 Origin만 나열 |
| `SameSite`만으로 CSRF 방어 끝 | 같은 Site의 하위 도메인, `Lax`의 `GET` 탐색으로 공격 | `GET`으로 상태 변경 금지, CSRF 토큰·Origin 확인 병행 |
| 쿠키 속성 생략, 기본값에 의존 | 브라우저마다 다른 전송 범위 | `Secure`·`HttpOnly`·`SameSite` 명시, 가능하면 `__Host-` 접두사 |
| `Domain=example.com`으로 쿠키 발급 | 모든 하위 도메인에 세션 쿠키 전송 | `Domain` 생략, 하위 도메인 분리 |
| CSP에 `'unsafe-inline'`·넓은 허용 도메인 | 주입된 스크립트가 실행됨 | Nonce·Hash 기반 CSP, `object-src 'none'`, `base-uri` 제한 |
| CSP를 출력 인코딩 대신으로 생각 | CSP 우회 시 그대로 XSS | 출력 인코딩이 1차, CSP는 추가 계층 |
| 프레임 제한 헤더 없음 | 클릭재킹으로 민감 동작 유도 | `frame-ancestors`(+ `X-Frame-Options`) |
| HSTS 없음 또는 짧은 `max-age` | 첫 HTTP 접속에서 SSL Stripping | HSTS 적용, 필요 시 preload 검토 |
| 사용자 업로드 파일을 주 도메인에서 제공 | 업로드한 HTML·SVG(Scalable Vector Graphics)가 같은 Origin으로 실행 | 별도 도메인에서 제공, `nosniff`, `Content-Disposition: attachment` |
| `postMessage` 수신 시 Origin 미확인 | 아무 사이트가 메시지로 동작 유발 | `event.origin` 확인, 대상 Origin 명시 |

점검 시 확인할 것: 애플리케이션이 쓰는 Origin과 Site 목록(하위 도메인 포함), CORS 허용 Origin 결정 로직과 자격 증명 허용 여부, `null`·접미사 비교 처리, 세션 쿠키의 `Secure`·`HttpOnly`·`SameSite`·`Domain`·접두사, 상태 변경 요청의 CSRF 방어, CSP 정책과 `'unsafe-inline'` 사용 여부·보고 설정, `frame-ancestors`·`X-Frame-Options`, HSTS의 `max-age`·`includeSubDomains`·preload 여부, `nosniff`·`Referrer-Policy`·민감 응답의 `Cache-Control`, 오류 페이지·정적 파일·API 응답에도 보안 헤더가 붙는지, 사용자 업로드 콘텐츠의 제공 도메인, `postMessage` 사용처.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 규격 체계

| 대상 | 규격 | 지위 |
|------|------|------|
| Origin 개념 | *RFC 6454* The Web Origin Concept | Proposed Standard |
| Origin·Site·브라우징 맥락의 현행 정의 | WHATWG *HTML Living Standard* | Living Standard |
| CORS, 요청 모드, `nosniff`, 금지 요청 헤더 | WHATWG *Fetch Standard* | Living Standard |
| CSP | W3C *Content Security Policy Level 3* | Working Draft |
| HSTS | *RFC 6797* | Proposed Standard |
| `X-Frame-Options` | *RFC 7034* | Informational |
| 쿠키 | *RFC 6265* / *draft-ietf-httpbis-rfc6265bis* | Proposed Standard / Internet-Draft(아직 RFC 아님) |

- 현대 브라우저 동작의 기준은 *RFC 6454*보다 WHATWG 표준이 더 가깝다. 점검 결과를 쓸 때는 어느 규격의 정의를 근거로 했는지 밝힌다.

### 5.2 쿠키 접두사

쿠키 이름 앞의 접두사로 브라우저에 속성 조건을 강제한다(개정 초안과 현대 브라우저 기준).

| 접두사 | 브라우저가 요구하는 조건 | 효과 |
|--------|------------------------|------|
| `__Secure-` | `Secure` 속성, 보안 연결에서 설정 | HTTP 응답이나 평문 구간에서 같은 이름 쿠키를 덮어쓰지 못함 |
| `__Host-` | `Secure`, `Path=/`, `Domain` 속성 없음, 보안 연결에서 설정 | 발급한 호스트에만 묶임. 하위 도메인이 같은 이름의 쿠키를 심는 것(쿠키 주입(Cookie Injection))을 막음 |

### 5.3 교차 출처 격리 헤더

| 헤더 | 하는 일 |
|------|---------|
| `Cross-Origin-Opener-Policy` (COOP) | 최상위 문서를 다른 Origin 문서와 다른 브라우징 맥락 그룹(Browsing Context Group)으로 분리해, 창을 연 쪽·열린 쪽 사이의 참조 관계를 격리한다 (예: `same-origin`) |
| `Cross-Origin-Resource-Policy` (CORP) | **자원을 제공하는 쪽**이 이 자원을 어느 범위(`same-origin`·`same-site` 등)에서 불러올 수 있는지 선언한다. 다른 출처의 로딩을 일괄 차단하는 헤더가 아니라 허용 범위를 정하는 정책이다 |
| `Cross-Origin-Embedder-Policy` (COEP) | **자원을 불러오는 문서 쪽**이, 교차 출처 자원에 CORS나 CORP 같은 명시적 허용이 있을 때만 불러오게 한다 (예: `require-corp`, `credentialless`). CORS 방식으로 요청하는 자원은 여전히 CORS 규칙을 따른다 |

- COOP와 COEP를 적절히 함께 적용하고 추가 조건(Permissions-Policy의 `cross-origin-isolated` 허용 등)을 충족하면 브라우저가 이 문서를 교차 출처 격리(cross-origin isolated) 상태로 다룬다. `SharedArrayBuffer` 같은 일부 강력한 기능은 이 상태에서만 쓸 수 있다. 부채널(side-channel) 공격으로 다른 Origin 데이터를 추측하는 위험을 줄이려는 장치다.

### 5.4 CSP 핵심 지시어

| 지시어 | 역할 | 점검 포인트 |
|--------|------|------------|
| `default-src` | 따로 지정하지 않은 자원 유형의 기본값 | 너무 넓으면 나머지가 모두 넓어짐 |
| `script-src` | 스크립트 출처·실행 조건 | `'unsafe-inline'`, `'unsafe-eval'`, 넓은 도메인 |
| `object-src` | 플러그인 콘텐츠 | `'none'` 권장 |
| `base-uri` | `<base>` 태그로 상대 주소 기준을 바꾸는 것 제한 | 없으면 Nonce 스크립트의 상대 주소가 공격자 서버로 바뀔 수 있음 |
| `frame-ancestors` | 이 페이지를 프레임으로 넣을 수 있는 Origin | `<meta>` 태그로 지정한 CSP에서는 동작하지 않음. 응답 헤더로 보냄 |
| `form-action` | 폼 전송 목적지 | 주입된 폼으로 자격 증명을 외부로 보내는 것 제한 |
| `report-to` / `report-uri` | 위반 보고 | 보고에 페이지 주소 등이 담기므로 수집처 보호 |

- `'strict-dynamic'`은 Nonce·Hash로 신뢰된 스크립트가 동적으로 불러오는 스크립트도 신뢰하게 하여, 도메인 허용 목록 없이 정책을 운영할 수 있게 한다. 반대로 신뢰된 스크립트가 공격자가 정할 수 있는 주소로 스크립트를 불러오면 신뢰가 그대로 전파되므로, 동적 로더가 쓰는 주소를 검증한다.

## 관련 문서

- 이전: [Web Security Fundamentals](web-security-fundamentals.md)
- 다음: [Injection](injection.md)
- 쿠키와 세션 수명: [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md)
- HTTPS와 인증서: [TLS Overview](../cryptography/tls-overview.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *RFC 6454*, WHATWG *HTML Living Standard* | Origin·불투명 Origin·Site의 정의 |
| WHATWG *Fetch Standard* | CORS 프로토콜, 사전 요청, 자격 증명 모드, `nosniff` |
| W3C *Content Security Policy Level 3* | CSP 지시어, Nonce·Hash, `strict-dynamic`, `frame-ancestors` |
| *RFC 6797* | HSTS 동작 |
| *RFC 7034* | `X-Frame-Options` |
| *RFC 6265*, *draft-ietf-httpbis-rfc6265bis* | 쿠키 속성, `SameSite`, 접두사 |
| OWASP HTTP Headers Cheat Sheet, Clickjacking Defense Cheat Sheet, Content Security Policy Cheat Sheet | 헤더 권장 설정, `X-XSS-Protection` 비권장 |
