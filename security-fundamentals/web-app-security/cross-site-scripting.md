# Cross-Site Scripting (XSS)

> 약어: W3C=World Wide Web Consortium(웹 표준화 기구), MITRE=미국 비영리 연구기관(CWE·CAPEC 관리)

## 1. 개요 (What)

XSS(Cross-Site Scripting)는 **공격자가 만든 스크립트가 정상 사이트의 페이지 안에서, 그 사이트의 Origin 권한으로 피해자 브라우저에서 실행되는 공격**이다.
[Injection](injection.md)과 원리는 같다. 다만 데이터가 명령으로 해석되는 해석기가 데이터베이스나 셸이 아니라 **피해자의 브라우저**(HTML(Hypertext Markup Language) 파서와 JavaScript 엔진)다.

```
의도한 출력:  <p>검색어: 노트북</p>
입력:        <img src=x onerror=alert(document.domain)>
실제 출력:    <p>검색어: <img src=x onerror=alert(document.domain)></p>
```

검색어가 글자가 아니라 HTML 태그로 해석되고, 이미지 로딩 실패 이벤트에 붙은 스크립트가 실행된다. [Same-Origin Policy](browser-security-model.md#32-same-origin-policy--무엇을-막고-무엇을-막지-않는가)는 다른 Origin에 대한 접근을 제한할 뿐, 그 Origin 안에서 실행되는 스크립트 자체를 막지 않는다. XSS는 SOP를 우회하는 것이 아니라 **SOP가 신뢰하는 Origin 안에서** 공격 코드가 실행되는 것이다.

OWASP(Open Worldwide Application Security Project) Top 10:2025에서는 A05 Injection에 포함된다. 출력 인코딩(Output Encoding)의 코딩 기준은 [Secure Coding 3.2 출력 인코딩](../secure-development/secure-coding.md#32-출력-인코딩), CSP(Content Security Policy)의 동작 원리는 [Browser Security Model 3.5 CSP](browser-security-model.md#35-csp--실행할-수-있는-것을-제한)에 있다. 이 문서는 **XSS가 생기는 경로와, 그 경로별 방어를 어떻게 겹치는지**를 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 무엇이 위험해지는가

XSS 스크립트는 피해자가 그 사이트에서 할 수 있는 일을 **모두 피해자의 이름으로** 할 수 있다.

| 할 수 있는 일 | 예 |
|--------------|-----|
| 사용자 대신 요청 | 송금, 비밀번호·이메일 변경, 게시물 작성, 관리자 기능 실행. CSRF(Cross-Site Request Forgery) 토큰이 페이지 DOM이나 스크립트가 접근할 수 있는 곳에 있으면 읽어서 함께 보낼 수 있다 |
| 화면의 데이터 읽기 | 개인정보, 메시지, 페이지에 들어 있는 토큰 |
| 저장소 읽기 | 스크립트가 읽을 수 있는 쿠키, `localStorage`에 둔 Access Token |
| 화면 조작 | 가짜 로그인 창 표시, 입력 내용 가로채기 |

- `HttpOnly` 쿠키는 스크립트가 세션 쿠키를 **읽어 가는 것**만 막는다. 스크립트가 그 세션으로 **요청을 보내는 것**은 막지 못한다. XSS가 있으면 세션 탈취(Session Hijacking) 없이도 사용자 권한으로 행동할 수 있다.
- 관리자가 보는 화면에서 XSS가 실행되면 관리자 권한으로 행동한다. 그래서 관리자 화면에 표시되는 사용자 입력(문의 내용, 로그, 신고)이 특히 위험하다.

### 2.2 세 가지 경로

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    R1["조작된 링크"] --- R2(["Reflected<br>요청 값을 응답에 바로 출력"]) --> B["피해자 브라우저<br>스크립트 실행"]
    S1["게시물·프로필"] --- S2(["Stored<br>저장 후 다른 사용자에게 출력"]) --> B
    D1["URL 조각·메시지"] --- D2(["DOM 기반<br>페이지 스크립트가 직접 삽입"]) --> B
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class R2,S2,D2 aux
```

텍스트 설명: Reflected XSS는 조작된 링크에 든 값을 서버가 응답에 그대로 되돌려 실행된다. Stored XSS는 게시물·프로필처럼 저장된 값이 나중에 다른 사용자의 화면에 출력될 때 실행된다.
DOM 기반 XSS는 서버 응답과 관계없이, 페이지의 JavaScript가 URL 조각이나 메시지 같은 값을 읽어 HTML로 직접 삽입할 때 실행된다.

| 유형 | 값이 들어오는 곳 | 위험한 출력 위치 | 특징 |
|------|----------------|----------------|------|
| Reflected | 같은 요청의 파라미터 | 서버가 만든 응답 HTML | 피해자가 조작된 링크를 열어야 한다. 피싱 메일·메신저와 결합 |
| Stored | 저장된 데이터(게시물, 이름, 파일 이름, 로그) | 서버가 만든 응답 HTML | 피해자의 행동 없이 해당 화면을 보는 모든 사용자에게 실행. 영향 범위가 가장 넓다 |
| DOM 기반 | 브라우저 쪽 값(`location`의 해시·쿼리, `postMessage` 데이터, `document.referrer`, 저장소 값) | 페이지 스크립트가 쓰는 위험한 DOM(Document Object Model) API | 서버 로그·서버 쪽 검사에 안 보일 수 있다. 해시(`#` 뒤)는 서버로 전송되지 않는다(애플리케이션이 그 값을 별도 요청으로 보내면 그 요청은 보인다) |

- 이 분류는 서로 배타적이지 않다. Reflected·Stored는 **공격 값이 피해자에게 전달·저장되는 방식**에 따른 분류이고, DOM 기반은 **브라우저 쪽 DOM 처리 과정**에서 생기는 XSS를 가리킨다. 저장된 값을 페이지 스크립트가 꺼내 `innerHTML`에 넣으면 Stored이면서 DOM 기반이다.
- OWASP는 별도로 **신뢰할 수 없는 데이터가 어디서 안전하지 않게 처리되는가**(서버 쪽 응답 생성인지, 브라우저 쪽 스크립트인지)에 따른 Server XSS·Client XSS 관점을 제시한다. 방어 위치를 정할 때는 이 관점이 더 쓸모 있다.
- 공격자가 실행 결과를 직접 확인하기 어려운 곳에서 나중에 실행되는 Stored XSS를 실무에서는 Blind XSS라고 부른다. 관리자 콘솔, 내부 운영 도구, 로그 뷰어가 대표적이지만 그곳에만 한정되지는 않는다.

### 2.3 왜 계속 생기는가

| 원인 | 설명 |
|------|------|
| 출력 맥락이 여러 가지다 | HTML 본문, 속성, JavaScript 문자열, URL, CSS는 위험한 문자가 다르다. 한 가지 인코딩을 모든 곳에 쓰면 어딘가 뚫린다 |
| 프레임워크의 안전장치를 끄는 기능 | 원문 HTML을 넣는 기능(React의 `dangerouslySetInnerHTML`, Vue의 `v-html`, Angular의 `bypassSecurityTrust…` 계열)은 이름 그대로 보호를 끈다 |
| 위험한 DOM API | `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`는 문자열을 HTML로 파싱한다. `eval`, 문자열을 넘긴 `setTimeout`, `Function`은 문자열을 코드로 실행한다 |
| 서식 있는 입력이 필요한 기능 | 게시판 편집기, Markdown, 메일 본문 표시는 일부 HTML을 허용해야 해 인코딩만으로 해결되지 않는다 |
| "우리 데이터"라는 가정 | 다른 서비스가 준 값, 파일 이름, 관리자 화면에 보이는 로그도 출처는 외부다 |
| 블랙리스트 필터 | `<script>`만 막는 필터는 이벤트 속성(`onerror`), `javascript:` URL, SVG(Scalable Vector Graphics), 대소문자·인코딩 변형으로 우회된다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 출력 맥락별로 깨지는 방식

같은 입력도 **어디에 출력되느냐**에 따라 깨지는 방식과 막는 방법이 다르다.

| 맥락 | 예 | 깨지는 방식 | 방어 |
|------|-----|------------|------|
| HTML 본문 | `<p>{값}</p>` | `<`로 새 태그 시작 | HTML 엔티티 인코딩 (`<` → `&lt;`) |
| 따옴표로 감싼 속성 | `<input value="{값}">` | `"`로 속성을 닫고 이벤트 속성 추가 | 속성 인코딩. 속성 값은 항상 따옴표로 감싼다 |
| 따옴표 없는 속성 | `<input value={값}>` | 공백 하나로 새 속성 추가 | 따옴표 없는 속성을 쓰지 않는다 |
| URL 속성 | `<a href="{값}">` | `javascript:` 스킴으로 클릭 시 실행 | `https:`·`mailto:` 등 허용 스킴을 확인한다. 값의 일부만 동적이면 그 구성 요소를 URL 인코딩한 뒤 속성 인코딩을 적용하는 식으로 겹친 맥락을 모두 처리한다. 인코딩만으로는 `javascript:`를 막지 못한다 |
| JavaScript 문자열 | `<script>var q = "{값}";</script>` | `"`로 문자열 탈출, 또는 `</script>`로 블록 자체를 닫음 | 이 위치에 값을 직접 넣지 않는 것이 최선. 데이터 속성이나 JSON(JavaScript Object Notation) 블록으로 전달하고 스크립트가 읽게 한다 |
| 이벤트 속성 | `<button onclick="go('{값}')">` | HTML 디코딩 후 JavaScript로 해석되는 이중 맥락 | 사용자 값을 이벤트 속성에 넣지 않는다 |
| CSS | `<div style="{값}">` | 일부 브라우저·속성에서 외부 자원 로드, 화면 위장 | 사용자 값으로 스타일을 만들지 않는다. 필요하면 허용 값 목록 |

- **어떤 맥락은 인코딩으로도 안전하게 만들기 어렵다.** 스크립트 블록 안, 이벤트 속성 안, 스타일 안에 사용자 값을 넣는 설계 자체를 피한다.
- 서버가 JSON을 HTML 안 `<script>` 블록에 넣어 넘길 때, 값에 `</script>`가 있으면 JSON 문법이 맞아도 HTML 파서가 먼저 블록을 닫는다. `type="application/json"`은 스크립트 실행만 막을 뿐 이 종료 태그 처리는 바꾸지 못한다. 안전한 직렬화기로 `<`를 `\u003c`처럼 이스케이프하거나, JSON을 별도 응답으로 받아 `JSON.parse()`로 파싱한다.

### 3.2 DOM 기반 XSS — Source와 Sink

DOM 기반 XSS는 **공격자가 정할 수 있는 값(Source)** 이 **문자열을 HTML·코드로 해석하는 API(Sink)** 에 들어갈 때 생긴다.

```javascript
// 취약: URL 해시를 HTML로 삽입
const name = decodeURIComponent(location.hash.slice(1));
document.getElementById("greeting").innerHTML = "안녕하세요 " + name;

// 안전: 글자로 삽입
document.getElementById("greeting").textContent = "안녕하세요 " + name;
```

| 대표 Source | 대표 Sink | 안전한 대안 |
|------------|----------|------------|
| `location.hash`, `location.search`, `location.href` | `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write` | `textContent`, `setAttribute`(안전한 속성), DOM 노드 생성 |
| `postMessage`의 `event.data` | `eval`, `Function`, 문자열 `setTimeout`·`setInterval` | 코드 실행 대신 데이터 해석(JSON 파싱) |
| `document.referrer`, `window.name` | `element.src`·`href`에 문자열 대입 (스킴·목적지에 따라 위험) | 허용 스킴·출처 확인 후 대입 |
| 신뢰할 수 없는 데이터가 저장된 `localStorage` 등 브라우저 저장소 | 라이브러리의 HTML 삽입 함수(예: jQuery `html()`) | 텍스트 삽입 함수 |

- `setAttribute`도 항상 안전하지 않다. `onclick` 같은 이벤트 속성이나 `srcdoc`처럼 실행 가능한 속성에 값을 넣으면 위험하다. `textContent`도 `<script>` 요소에 쓰면 그 내용이 코드가 되므로 예외다.
- `postMessage` 데이터는 `event.origin`과 메시지 구조를 확인한 뒤 쓴다.
- URL의 해시는 서버로 전송되지 않는다. 서버 로그나 서버 쪽 WAF(Web Application Firewall)는 이 공격을 보지 못할 수 있다.

### 3.3 서식 있는 입력 — 정제가 필요한 경우

게시판 편집기처럼 굵게·링크·목록 같은 일부 HTML을 허용해야 하면, 인코딩 대신 **HTML 정제(Sanitization)** 를 쓴다. 정제기는 HTML을 파싱해 허용 목록(Allowlist)에 있는 태그·속성만 남기고 나머지를 제거한다.

| 원칙 | 내용 |
|------|------|
| 검증된 라이브러리 사용 | 정규식으로 태그를 지우는 직접 구현은 거의 확실히 우회된다. DOMPurify 같은 널리 쓰이고 유지되는 정제기를 쓴다 |
| 허용 목록 | 허용할 태그·속성·URL 스킴을 최소로 정한다. 이벤트 속성, `style`, `javascript:` URL은 허용하지 않는다 |
| 정제 후 다시 바꾸지 않음 | 정제한 HTML을 다시 문자열 조작·다른 파서로 처리하면, 파서마다 해석이 달라 정제를 우회하는 구조가 다시 생길 수 있다(Mutation XSS) |
| 라이브러리 갱신 | 정제기 우회는 계속 발견된다. 최신 버전을 유지한다 |

- **Markdown도 HTML이 된다.** Markdown 변환기가 원문 HTML을 통과시키거나 `javascript:` 링크를 허용하면 XSS가 된다. 가능하면 변환기의 원문 HTML을 끄고, URL 스킴 허용 목록을 적용하고, 변환 결과를 정제기에 통과시킨다. LLM(Large Language Model) 출력을 Markdown으로 그리는 챗 화면도 같다 → [Browser Security Model 3.9 어디에 쓰이는가](browser-security-model.md#39-어디에-쓰이는가)
- 사용자가 올린 SVG·HTML 파일은 같은 Origin에서 열리면 스크립트가 실행된다. 별도 도메인에서 제공하거나 다운로드로 내려보낸다 → [File & Parser Attacks 3.1 위험한 파일 업로드](file-parser-attacks.md#31-위험한-파일-업로드)

## 4. 영향 (Impact)

| 관점 | 영향 |
|------|------|
| 기밀성(Confidentiality) | 화면의 개인정보·메시지 유출, 스크립트가 읽을 수 있는 토큰·쿠키 탈취 |
| 무결성(Integrity) | 사용자 이름으로 게시·송금·설정 변경, 관리자 화면에서 실행되면 계정 생성·권한 변경 |
| 인증 | 세션 탈취(`HttpOnly`가 없을 때), 가짜 로그인 창으로 자격 증명(Credential) 수집 |
| 가용성(Availability) | Stored XSS가 스스로 퍼지며 대량 게시(웜 형태), 화면 깨뜨리기 |
| 신뢰 | 정상 도메인에서 피싱 화면이 뜨므로 사용자가 의심하기 어렵다 |

- 영향은 **실행되는 화면의 권한**에 비례한다. 같은 결함이라도 비로그인 안내 페이지보다 관리자 콘솔에서 훨씬 크다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

방어는 **기본 보안 설정(Secure by Default) → 맥락별 처리 → 실행 제한** 순서로 겹친다.

| 계층 | 통제 | 설명 |
|------|------|------|
| 기본 보안 설정 (1차) | 자동 이스케이프 템플릿·프레임워크 | 템플릿 변수와 프레임워크 바인딩은 기본으로 HTML 인코딩된다. 이 기본값을 끄는 기능의 사용처를 목록으로 관리하고 리뷰한다 |
| 기본 보안 설정 | 안전한 DOM API | `innerHTML` 대신 `textContent`, 노드 생성 API |
| 맥락별 처리 | 출력 맥락에 맞는 인코딩 | 템플릿이 자동으로 못 하는 맥락(URL, 속성 안의 URL)은 맥락별 인코딩 함수와 허용 스킴 확인 → [3.1 출력 맥락별로 깨지는 방식](#31-출력-맥락별로-깨지는-방식) |
| 맥락별 처리 | HTML 정제 | 서식 있는 입력만. 검증된 정제기와 최소 허용 목록 |
| 맥락별 처리 | 입력 검증(Input Validation) | 형식이 정해진 값(숫자, 날짜, 코드값)은 형식을 검증한다. 다만 자유 텍스트는 검증만으로 막을 수 없어 출력 처리가 본 방어다 |
| 실행 제한 | CSP | Nonce·Hash 기반 정책으로 주입된 스크립트의 실행을 막는다. 출력 처리가 실패했을 때의 추가 계층이다 |
| 실행 제한 | Trusted Types | DOM 기반 XSS의 위험한 Sink에 문자열 대신 정해진 정책을 거친 값만 넣게 강제한다 → [6.2 Trusted Types](#62-trusted-types) |
| 피해 제한 | 쿠키 `HttpOnly`, 토큰 저장 위치 | 세션 쿠키 탈취를 막는다. 사용자 권한 행동 자체는 막지 못한다 |
| 피해 제한 | 위험한 콘텐츠의 Origin 분리 | 사용자 업로드 파일, 사용자 작성 HTML 미리보기는 별도 도메인·샌드박스 `iframe` |
| 피해 제한 | 민감 작업 재인증 | 비밀번호·이메일 변경, 송금은 재인증을 요구해 XSS만으로 끝나지 않게 한다 |

- `X-XSS-Protection` 헤더는 대책이 아니다 → [Browser Security Model 3.8 기타 보안 응답 헤더](browser-security-model.md#38-기타-보안-응답-헤더)
- **입력 단계에서 HTML을 미리 인코딩해 저장하지 않는다.** 저장된 값이 HTML이 아닌 곳(JSON API, 메일, PDF)에서 깨지고, 두 번 인코딩되거나 다른 맥락에서는 여전히 위험하다. 원본을 저장하고 **출력할 때** 그 맥락에 맞게 처리한다.

### 5.2 탐지

| 신호 | 의미 |
|------|------|
| CSP 위반 보고의 급증, 특정 페이지에서 반복되는 인라인 스크립트 차단 | 주입 시도 또는 정책 누락 |
| 요청 파라미터·저장 데이터에 `<script`, `onerror=`, `javascript:` 등 패턴 | 주입 시도·자동화 도구 |
| 사용자 프로필·게시물에 HTML 태그나 이벤트 속성이 저장됨 | Stored XSS 시도 |
| 짧은 시간에 같은 내용의 게시·친구 추가·설정 변경이 여러 계정에서 발생 | 퍼지는 Stored XSS |
| 관리자 세션에서 평소 없는 계정 생성·권한 변경 | 관리자 화면의 XSS 성공 가능성 |

- DOM 기반 XSS는 서버 로그에 흔적이 없을 수 있어 CSP 위반 보고와 클라이언트 쪽 오류 수집이 중요한 신호가 된다. 다만 CSP 보고는 **정책 위반**의 신호일 뿐이다. 정책이 느슨하거나 공격 코드가 정책을 위반하지 않으면 보고되지 않으므로 모든 XSS 실행을 탐지하는 수단은 아니다.

### 5.3 시험

| 방법 | 내용 |
|------|------|
| 맥락별 수동 시험 | 입력값이 응답의 어느 맥락(본문·속성·스크립트·URL)에 나타나는지 먼저 찾고, 그 맥락을 깨는 문자를 넣는다 |
| 저장 경로 추적 | 입력한 값이 다른 화면(관리자 콘솔, 알림, 메일, 내보내기)에 어떻게 표시되는지 확인한다 |
| DOM 분석 | 페이지 스크립트에서 Source가 Sink로 가는 흐름을 찾는다. 브라우저 개발자 도구와 DOM 분석 도구를 쓴다 |
| 정적 분석(Static Analysis) | 원문 HTML 삽입 기능, 위험한 DOM API, 이스케이프를 끈 템플릿 구문 검색 |
| 동적 분석(Dynamic Analysis) | 자동 스캐너는 Reflected를 잘 찾지만, Stored(다른 화면 출력)와 DOM 기반은 놓치기 쉽다 |
| CSP 평가 | 정책에 `'unsafe-inline'`, 넓은 도메인 허용, `base-uri` 누락이 있는지 확인 |

- 점검 결과에는 "XSS 있음"보다 **입력 위치, 출력 맥락, 실행되는 화면의 권한**을 함께 적어야 위험도와 수정 위치가 분명해진다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 이 문서의 유형 | CWE | CAPEC |
|----------------|-----|-------|
| XSS 전체 | CWE-79 (Improper Neutralization of Input During Web Page Generation) | CAPEC-63 Cross-Site Scripting (XSS) |
| Reflected | CWE-79 | CAPEC-591 Reflected XSS |
| Stored | CWE-79 | CAPEC-592 Stored XSS |
| DOM 기반 | CWE-79 | CAPEC-588 DOM-Based XSS |

- 개별 취약점(Vulnerability)에는 보통 CWE-79를 쓴다. 유형별 차이는 CAPEC 공격 패턴으로 구분한다.

### 6.2 Trusted Types

Trusted Types는 CSP 지시어로 켜는 브라우저 기능이다.

```
Content-Security-Policy: require-trusted-types-for 'script'; trusted-types app-sanitizer
```

| 구성 | 역할 |
|------|------|
| `require-trusted-types-for 'script'` | `innerHTML`·`eval`·스크립트 `src` 같은 위험한 Sink에 일반 문자열을 넣으면 브라우저가 거부한다 |
| 정책(Policy) | 개발자가 만든 변환 함수. 정제기 호출 등을 거친 값만 `TrustedHTML`·`TrustedScript`·`TrustedScriptURL` 타입으로 만든다 |
| `trusted-types` | 만들 수 있는 정책 이름을 제한한다 |

- 효과는 **위험한 Sink를 쓰는 지점을 정책 몇 개로 모으는 것**이다. 리뷰 대상이 코드 전체에서 정책 함수로 줄어든다.
- Trusted Types는 입력을 자동으로 정제하지 않는다. 정책 함수가 아무 검사 없이 문자열을 통과시키면 보호가 없으므로, 정책 안에서 검증·정제를 한다.
- W3C *Trusted Types*는 Working Draft이며(정식 Recommendation 아님), 구형 브라우저는 지원하지 않을 수 있으므로 지원 범위를 확인한다. 먼저 Report-Only로 위반 지점을 수집한 뒤 강제한다.

### 6.3 프레임워크별 위험 지점

| 프레임워크 | 기본 동작 | 보호를 끄는 지점 |
|-----------|----------|-----------------|
| React | JSX(JavaScript XML) 표현식을 텍스트로 출력 | `dangerouslySetInnerHTML`, `href`·`src`에 사용자 URL 대입, DOM 직접 조작(`ref` 후 `innerHTML`) |
| Angular | 바인딩 값을 맥락에 따라 정제 | `bypassSecurityTrustHtml` 등 `bypassSecurityTrust…` 계열, 템플릿을 동적으로 생성 |
| Vue | 보간(`{{ }}`)은 텍스트로 출력 | `v-html`, 사용자 입력으로 템플릿 생성 |
| 서버 템플릿 엔진 | 대부분 자동 이스케이프 지원 | 이스케이프 해제 구문(엔진별 `safe`·`raw` 필터 등), 자동 이스케이프를 끈 설정 |

- 프레임워크의 기본 보호가 모든 DOM 조작·외부 라이브러리·URL 검증을 해결하지는 않는다.
- `javascript:` URL 처리는 프레임워크와 버전에 따라 다르다. OWASP Cheat Sheet는 React 19가 `href`·`src`의 `javascript:` URL을 차단한다고 설명하고, Angular는 일반 URL 바인딩에서 위험한 URL을 자동 정제한다. Vue 공식 문서는 사용자 URL의 `javascript:` 스킴을 백엔드에서 저장 전에 정제하도록 권한다. 프레임워크가 막아 주는 경우에도 애플리케이션 전체의 URL 검증을 대신하지 않으므로 허용 스킴을 직접 확인한다.
- 사용자 입력이 템플릿 문법으로 해석되는 경우(CSTI(Client-Side Template Injection))는 [Injection 3.5 SSTI](injection.md#35-ssti--서버-쪽-템플릿-주입)를 함께 본다.

### 6.4 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 템플릿 | 자동 이스케이프 설정, 이스케이프 해제 구문 사용처 목록 | 해제 구문이 많고 사유가 없음 |
| 프런트엔드 | 원문 HTML 삽입 기능·위험한 DOM API 사용처 | `innerHTML`이 코드 전반에 흩어져 있음 |
| 정제 | 정제기 종류·버전·허용 목록 설정 | 정규식 기반 자체 필터 |
| 서식 입력 | Markdown·편집기 변환 경로 | 변환 결과를 정제하지 않음 |
| CSP | 정책 원문, 보고 수신 설정 | `'unsafe-inline'`, 넓은 도메인, 보고 미수집 |
| 업로드 | 사용자 파일 제공 도메인, 응답 헤더 | 주 도메인에서 HTML·SVG를 그대로 제공 |
| 관리자 화면 | 사용자 입력이 표시되는 관리 화면 목록 | 출력 처리를 일반 화면과 다르게 함 |

## 관련 문서

- 이전: [Injection](injection.md)
- 다음: [Request Forgery — CSRF·SSRF](request-forgery.md)
- 브라우저 규칙과 CSP: [Browser Security Model](browser-security-model.md)
- 코딩 기준: [Secure Coding 3.2 출력 인코딩](../secure-development/secure-coding.md#32-출력-인코딩)
- 세션 쿠키와 토큰 저장: [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), [Token Security](../pki-identity/token-security.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10:2025 | A05:2025 Injection에 XSS 포함 |
| OWASP Cross Site Scripting Prevention Cheat Sheet, DOM based XSS Prevention Cheat Sheet | 출력 맥락별 처리, 안전한 Sink, 위험한 맥락 |
| OWASP Types of Cross-Site Scripting | Reflected·Stored·DOM 분류와 서버·클라이언트 관점 |
| OWASP WSTG | XSS 시험 방법 |
| W3C *Trusted Types*, W3C *Content Security Policy Level 3* | Trusted Types 지시어와 정책, CSP 기반 실행 제한 |
| MITRE CWE, MITRE CAPEC | CWE-79, XSS 공격 패턴 분류 |
| React·Angular·Vue 공식 문서 | 프레임워크 기본 동작과 보호 해제 기능 |

- 그 외 내용은 XSS의 일반 원리와 점검 경험을 재구성한 해설이다.
