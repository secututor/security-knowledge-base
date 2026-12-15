# Request Forgery — CSRF·SSRF (요청 위조)

> 약어: MITRE=미국 비영리 연구기관(CWE·CAPEC 관리)

## 1. 개요 (What)

요청 위조는 **공격자가 직접 요청하는 대신, 더 많은 권한을 가진 쪽이 공격자가 원하는 요청을 대신 보내게 만드는 공격**이다. 요청을 받는 쪽은 "누가 이 요청을 원했는가"를 혼동한다.

| 공격 | 대신 요청하는 쪽 | 빌려 쓰는 권한 | 예 |
|------|----------------|---------------|-----|
| CSRF(Cross-Site Request Forgery) | 피해자의 **브라우저** | 피해자의 로그인 상태(쿠키) | 악성 페이지를 연 피해자의 브라우저가 은행에 송금 요청 |
| SSRF(Server-Side Request Forgery) | 애플리케이션 **서버** | 서버의 네트워크 위치와 자격 증명(Credential) | 이미지 URL 가져오기 기능으로 서버가 내부 관리 화면·클라우드 메타데이터 서비스(Cloud Metadata Service)에 요청 |

두 공격은 권한을 가진 대리인(deputy)이 요청의 출처를 확인하지 않고 공격자의 의도대로 행동하는 **Confused Deputy** 구조로 함께 설명할 수 있다. 다만 대리인이 다르다. CSRF에서는 피해자의 브라우저가 사용자 권한으로, SSRF에서는 취약한 서버가 서버 자신의 네트워크 권한으로 요청한다. 이 공통 구조는 설명 모델이며, 분류는 각각의 CWE(Common Weakness Enumeration) 항목을 쓴다 → [6.1 분류 대응표](#61-분류-대응표)

OWASP(Open Worldwide Application Security Project) Top 10:2025에서 둘 다 A01 Broken Access Control에 포함된다. SSRF는 OWASP API Security Top 10 2023의 API7:2023 Server Side Request Forgery이기도 하다.
브라우저가 요청을 보내고 쿠키를 붙이는 규칙은 [Browser Security Model](browser-security-model.md), 클라우드 메타데이터 서비스 쪽 방어는 [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스)에 있다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 CSRF가 가능한 조건

CSRF는 브라우저가 인증 정보를 자동으로 붙이는 환경에서, 공격자가 피해자의 권한으로 요청을 일으킬 수 있고, 서버가 요청의 출처나 의도를 충분히 확인하지 않을 때 성립한다. 아래는 전형적인 조건이며 엄밀한 필요충분조건은 아니다.

| 조건 | 설명 |
|------|------|
| 자동으로 붙는 인증 | 브라우저가 요청에 쿠키(또는 브라우저가 기억한 Basic 인증 정보 등)를 자동으로 붙인다 |
| 상태를 바꾸는 동작 | 송금, 이메일·비밀번호 변경, 권한 부여, 게시처럼 결과가 남는 요청 |
| 예측 가능한 요청 | 공격자가 필요한 파라미터를 예측하거나 정할 수 있다(요청에 공격자가 모르는 비밀 값이 없다) |

- [SOP(Same-Origin Policy)](browser-security-model.md#32-same-origin-policy--무엇을-막고-무엇을-막지-않는가)는 다른 Origin의 응답 **읽기**만 막고 요청 **보내기**는 대체로 허용한다. 공격자는 결과를 읽지 못해도 요청을 보내 상태를 바꿀 수 있다.
- 인증이 클라이언트 코드가 요청마다 붙이는 `Authorization` 헤더 토큰으로만 이루어지면 첫 조건이 깨져 CSRF 위험이 낮다. 판단 기준은 헤더 이름이 아니라 **자동 전송 여부**다 → [Web Security Fundamentals 3.3 상태 관리](web-security-fundamentals.md#33-상태-관리--쿠키와-토큰)
- 같은 Origin에 XSS(Cross-Site Scripting)가 있으면 CSRF 방어는 대부분 무력해진다. 스크립트가 페이지 안의 토큰을 읽어 정상 요청처럼 보낼 수 있기 때문이다 → [Cross-Site Scripting](cross-site-scripting.md)

### 2.2 SSRF가 가능한 조건과 대상

SSRF는 **서버가 외부에서 받은 주소(또는 주소에 영향을 주는 값)로 요청을 보내는 기능**에서 생긴다.

| 흔한 기능 | 주소가 들어오는 곳 |
|----------|------------------|
| URL로 이미지·파일 가져오기, 링크 미리보기 | 사용자가 준 URL |
| 웹훅 발송 | 사용자가 등록한 콜백 주소 |
| 문서·HTML을 PDF·이미지로 변환 | 문서 안의 이미지·스타일·프레임 주소 |
| XML·SVG(Scalable Vector Graphics) 처리 | 외부 엔티티·외부 자원 참조 → [File & Parser Attacks 3.3 XXE](file-parser-attacks.md#33-xxe--xml-외부-엔티티) |
| 연동 설정 | 사용자가 입력한 저장소·API(Application Programming Interface) 서버 주소 |
| 서버 쪽 주소 조합 | 파라미터로 받은 호스트 이름·경로 조각을 내부 API 주소에 붙임 |

서버는 외부 사용자가 닿지 못하는 곳에 닿는다.

| 대상 | 공격자가 얻는 것 |
|------|----------------|
| 클라우드 인스턴스 메타데이터 서비스(링크 로컬(Link-Local) 주소 `169.254.169.254` 등) | 인스턴스에 연결된 역할의 **임시 자격 증명**, 설정 정보 |
| `localhost`·내부망의 관리 화면, 인증 없는 내부 API | 관리 기능 실행, 내부 데이터 조회 |
| 내부 데이터 저장소·캐시·검색 엔진의 HTTP 인터페이스 | 데이터 조회·변경 |
| 내부망 주소 범위 | 응답 시간·오류 차이로 내부 호스트와 열린 포트를 찾는 정찰 |

- 내부 서비스가 "내부망에서 왔으면 믿는다"는 가정으로 인증 없이 열려 있을수록 SSRF의 피해가 커진다. 서비스 간 인증과 [Zero Trust](../security-architecture/zero-trust.md)는 SSRF의 피해를 줄이는 구조적 방어이기도 하다.

### 2.3 왜 계속 생기는가

| 원인 | 설명 |
|------|------|
| CSRF: 쿠키 세션이 여전히 흔하다 | 쿠키는 자동으로 붙는다. 프레임워크의 CSRF 보호를 API 경로에서 꺼 두는 경우가 많다 |
| CSRF: `GET`으로 상태 변경 | 링크·이미지 태그만으로 요청이 일어나고 `SameSite=Lax`도 막지 못한다 |
| SSRF: 주소 검증이 어렵다 | 같은 주소를 표현하는 방법이 많고(10진수 IP(Internet Protocol) 주소, IPv6, 다른 도메인이 가리키는 내부 IP), 리다이렉트·DNS(Domain Name System) 응답 변경으로 검증 후 목적지가 바뀐다 |
| SSRF: 블랙리스트 | `127.0.0.1`·`localhost`만 막는 검사는 다른 표현으로 우회된다 |
| SSRF: URL 파서 차이 | 검증에 쓴 라이브러리와 실제 요청을 보내는 라이브러리가 같은 URL을 다르게 해석한다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 CSRF 시나리오

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant V as 피해자 브라우저
    participant B as bank.example
    participant E as 악성 페이지
    V->>B: 로그인 (세션 쿠키 저장)
    V->>E: 악성 페이지 열람
    E-->>V: 자동 전송되는 숨은 폼
    V->>B: POST /transfer + 세션 쿠키
    Note over B: 출처를 확인하지 않으면<br>정상 송금으로 처리
```

텍스트 설명: 피해자가 은행 사이트에 로그인해 세션 쿠키가 브라우저에 있다. 그 상태로 악성 페이지를 열면, 페이지에 숨은 폼이 자동으로 은행에 송금 요청을 보낸다.
브라우저가 은행 쿠키를 붙여 보내므로, 은행이 요청의 출처를 확인하지 않으면 피해자가 직접 송금한 것과 구별하지 못한다.

| 변형 | 내용 |
|------|------|
| 폼 자동 전송 | 숨은 폼을 스크립트로 전송. 가장 흔한 형태 |
| `GET` 요청 | 이미지 태그 하나로 요청. `GET`으로 상태를 바꾸는 기능이 대상 |
| JSON(JavaScript Object Notation) 본문 위장 | 폼은 `application/x-www-form-urlencoded`·`multipart/form-data`·`text/plain`을 사전 요청 없이 교차 출처로 보낼 수 있다. `text/plain`으로 필드 이름·값을 조작해 JSON처럼 보이는 본문을 만들고, 서버가 `Content-Type`을 무시하거나 `text/plain` 본문도 JSON으로 파싱하면 통한다 |
| 로그인 CSRF | 피해자를 **공격자 계정으로** 로그인시킨다. 피해자가 입력한 검색 기록·결제 정보가 공격자 계정에 남는다 |
| 같은 Site의 하위 도메인 | 침해되었거나 사용자 콘텐츠를 올리는 하위 도메인에서 보낸 요청은 교차 사이트가 아니어서 `SameSite`로 막히지 않는다 |

### 3.2 SSRF 시나리오

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 공격자
    participant W as 웹 서버<br>미리보기 기능
    participant M as 메타데이터 서비스
    participant C as 클라우드 API
    A->>W: url=메타데이터 주소
    W->>M: 서버가 대신 요청
    M-->>W: 역할의 임시 자격 증명
    W-->>A: 응답 내용 그대로 반환
    A->>C: 탈취한 자격 증명으로 호출
```

텍스트 설명: 공격자가 링크 미리보기 기능에 클라우드 메타데이터 서비스 주소를 넣는다. 웹 서버는 그 주소로 대신 요청하고, 메타데이터 서비스는 인스턴스 역할의 임시 자격 증명을 돌려준다.
서버가 받은 응답을 그대로 공격자에게 보여 주면, 공격자는 그 자격 증명으로 클라우드 API를 직접 호출한다. 웹 결함 하나가 클라우드 계정 침해로 이어지는 경로다.

| 변형 | 내용 |
|------|------|
| 응답 노출형 | 서버가 가져온 내용을 응답에 보여 준다. 데이터를 바로 빼낼 수 있다 |
| Blind SSRF | 응답은 안 보이지만 요청은 일어난다. 상태를 바꾸는 내부 API 호출, 응답 시간으로 내부망 정찰, 공격자 서버로 오는 요청으로 존재 확인 |
| 다른 스킴 | `file://`(서버 파일 읽기), `gopher://`·`ftp://` 등으로 HTTP가 아닌 내부 서비스와 통신. 라이브러리가 그 스킴을 지원할 때 위험하다 |
| 리다이렉트 | 처음 주소는 허용된 외부 서버, 그 서버가 내부 주소로 리다이렉트 |
| DNS Rebinding | 검증할 때는 외부 IP, 실제 요청할 때는 내부 IP를 돌려주는 도메인 |
| 주소 표현 변형 | `127.0.0.1`을 정수·8진수·16진수 등으로 표기(지원 여부는 URL 파서·네트워크 라이브러리에 따라 다름), IPv6(`::1`, IPv4 매핑 주소 `::ffff:127.0.0.1`), 내부 IP를 가리키는 공개 도메인 |
| URL 사용자 정보·파서 혼동 | `https://allowed.example@evil.example/`은 표준 URL 문법상 `allowed.example`이 사용자 정보이고 실제 호스트는 `evil.example`이다. 문자열 접두사로 허용 목록(Allowlist)을 검사하면 우회된다. 이와 별도로, 특수 문자가 섞인 URL을 라이브러리마다 다르게 해석하는 파서 차이도 우회 지점이 된다 |

## 4. 영향 (Impact)

| 관점 | CSRF | SSRF |
|------|------|------|
| 기밀성(Confidentiality) | 직접 읽기는 어렵다. 이메일 변경 → 비밀번호 재설정으로 계정 탈취(Account Takeover) 후 노출 | 내부 데이터·서버 파일·클라우드 자격 증명 유출 |
| 무결성(Integrity) | 피해자 이름으로 송금·설정 변경·권한 부여 | 내부 관리 API로 데이터·설정 변경 |
| 가용성(Availability) | 계정 삭제, 서비스 해지 | 내부 서비스에 대량 요청, 내부 관리 기능으로 중단 |
| 확산 | 관리자 대상이면 시스템 전체 설정 변경 | 탈취한 클라우드 자격 증명으로 다른 자원 접근, 내부망 확산 |

- SSRF로 얻은 클라우드 자격 증명의 피해 범위는 **그 인스턴스·함수에 붙은 역할의 권한**이 정한다. 워크로드 역할의 최소 권한이 마지막 방어선이다 → [Least Privilege](../access-control/least-privilege.md)

## 5. 대응 방안 (Countermeasure)

### 5.1 CSRF 예방

먼저 프레임워크 내장 CSRF 방어를 쓰고, 상태 변경 요청에 토큰 검증을 적용하는 것이 기본이다. Fetch Metadata는 현대 브라우저 환경에서 효과적인 추가 방어, Origin·Referer 확인은 보완책, `SameSite`와 재인증은 추가 계층이다.

| 통제 | 방법 | 비고 |
|------|------|------|
| CSRF 토큰 (Synchronizer Token) | 세션마다(또는 요청마다) 예측 불가능한 값을 발급해 폼·요청 헤더에 넣고 서버가 세션 값과 비교 | 기본 방어. 프레임워크 내장 기능을 쓴다. 토큰을 URL에 넣지 않는다 |
| 서명된 Double-Submit Cookie | 상태를 서버에 저장하기 어려울 때. 토큰을 세션에 묶어 서명하고 쿠키와 요청 값 양쪽을 비교 | 서명 없는 단순 방식은 하위 도메인의 쿠키 주입으로 우회될 수 있어 권하지 않는다 |
| 사용자 정의 요청 헤더 | API 요청에 정해진 헤더를 요구. 교차 출처에서 이 헤더를 붙이려면 CORS(Cross-Origin Resource Sharing) 사전 요청이 필요하다 | CORS 허용 Origin이 좁게 설정되어 있을 때만 유효 |
| Fetch Metadata 확인 | 브라우저가 붙이는 `Sec-Fetch-Site` 헤더(`same-origin`·`same-site`·`cross-site`·`none`)로 교차 사이트 요청을 거부 | `same-site`는 `same-origin`이 아니다. 같은 Site의 다른 하위 도메인에서 온 요청도 `same-site`이므로 무조건 신뢰하지 않는다. 헤더를 보내지 않는 클라이언트의 처리 방침을 정한다 |
| Origin·Referer 확인 | 상태 변경 요청의 `Origin`(없으면 `Referer`)이 신뢰하는 Origin인지 확인 | 보완책. 헤더가 없는 경우의 처리를 정한다 |
| `SameSite` 쿠키 | 세션 쿠키에 `Lax` 또는 `Strict` | 추가 계층. 같은 Site의 하위 도메인과 `GET` 탐색은 막지 못한다 → [Browser Security Model 3.3 Site와 쿠키 전송](browser-security-model.md#33-site와-쿠키-전송--samesite) |
| 메서드 규칙 | `GET`·`HEAD`로 상태를 바꾸지 않는다 | 다른 방어가 `POST` 등에만 적용되는 경우가 많다 |
| 민감 작업 재확인 | 송금·이메일 변경·권한 부여는 재인증·추가 확인 | CSRF뿐 아니라 세션 탈취(Session Hijacking)에도 효과 |

- 로그인 요청에도 CSRF 방어를 적용한다. 인증 전 세션(pre-session)을 만들어 로그인 폼에 토큰을 넣고, 로그인에 성공하면 그 세션을 그대로 쓰지 말고 폐기한 뒤 새 세션을 발급한다.
- 엄격한 `Content-Type` 허용 목록(단순 형식 거부)은 유효한 방어지만, 서버가 **실제로 다른 형식을 거부하는지** 확인해야 하고 단독으로 모든 CSRF를 막는다고 보지 않는다. 토큰 등과 함께 쓴다.

### 5.2 SSRF 예방

방어는 **기능 설계 → 애플리케이션 검증 → 네트워크 차단 → 피해 제한**으로 겹친다.

| 계층 | 통제 | 설명 |
|------|------|------|
| 기능 설계 | 사용자에게 전체 URL을 받지 않음 | 연동 대상을 미리 정한 목록에서 고르게 하고 사용자에게는 식별자·도메인만 받아, URL은 애플리케이션이 허용 목록에 따라 만든다 |
| 애플리케이션 검증 | 목적지 허용 목록 | 목적지를 특정할 수 있으면 업무에 필요한 도메인·IP만 허용한다. 임의의 외부 주소가 불가피한 기능만 거부 목록과 네트워크 통제로 보완한다 |
| 애플리케이션 검증 | 해석 후 검증과 고정 | 도메인을 IP로 해석해 IPv4·IPv6 주소를 모두 확인하고, **확인한 그 IP로 실제 연결을 고정**한다. 이때 `Host` 헤더·SNI(Server Name Indication)·인증서 검증은 원래 호스트 이름 기준으로 한다. 검증과 요청 사이에 DNS가 바뀌는 것(DNS Rebinding)을 막는다 |
| 애플리케이션 검증 | 스킴·포트 제한 | `https`(필요하면 `http`)만, 정해진 포트만 |
| 애플리케이션 검증 | 리다이렉트·재시도 | 리다이렉트를 따라가지 않거나, 따라갈 때마다 같은 검증을 다시 한다. 재시도·대체 연결에도 같은 정책을 적용한다 |
| 애플리케이션 검증 | 검증 결과 = 실제 목적지 | 검증에 쓴 파싱 결과와 실제 연결 목적지가 달라지지 않게 한다. 같은 파서를 쓰는 것이 출발점이지만, 같은 파서라도 DNS 재조회·리다이렉트를 허용하면 우회된다 |
| 애플리케이션 검증 | 응답 처리 | 가져온 원본 응답을 사용자에게 그대로 돌려주지 않는다. 기대한 형식(이미지 등)인지 확인하고 크기·시간 제한 |
| 네트워크 차단 | 외부 요청 전용 구성 | 외부 주소를 가져오는 기능을 내부망과 분리된 별도 서비스·네트워크에서 실행하고, 그 구간의 송신을 방화벽(Firewall)·프록시로 제한한다 |
| 네트워크 차단 | 메타데이터 서비스 보호 | 토큰이 필요한 방식(AWS IMDSv2 등, IMDS:Instance Metadata Service)을 강제하고, 필요 없는 워크로드는 메타데이터 접근을 막는다 → [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스) |
| 피해 제한 | 내부 서비스 인증 | 내부 API도 인증·인가를 요구한다. "내부망이면 신뢰"를 없앤다 |
| 피해 제한 | 워크로드 역할 최소 권한 | 메타데이터로 자격 증명이 새도 할 수 있는 일을 줄인다 |

- 애플리케이션 검증만으로는 주소 표현·파서 차이·DNS 변경을 모두 막기 어렵다. **네트워크 수준의 송신 제한**을 함께 둔다.
- IMDSv2는 먼저 `PUT` 요청으로 세션 토큰을 받고 이후 요청에 토큰 헤더를 넣게 하므로, URL만 조작할 수 있는 SSRF를 크게 어렵게 한다. 효과를 보려면 IMDSv1을 막는 설정(`HttpTokens=required`)이 필요하고, 응답 홉 제한(Hop Limit) 같은 추가 설정도 검토한다. 공격자가 메서드·헤더를 조작하고 토큰 발급 응답까지 읽을 수 있는 SSRF에는 위험이 남는다.

### 5.3 탐지

| 신호 | 의미 |
|------|------|
| 상태 변경 요청의 `Origin`·`Sec-Fetch-Site`가 교차 사이트, CSRF 토큰 검증 실패 급증 | CSRF 시도 |
| 같은 동작(이메일 변경·송금)이 여러 계정에서 비슷한 시각에 같은 외부 `Referer`로 발생 | CSRF 대량 시도 |
| 외부 주소 가져오기 기능의 요청 주소에 사설 IP·링크 로컬·`localhost`·특이한 표기 | SSRF 시도 |
| 웹 서버에서 메타데이터 서비스·내부 관리 주소로 나가는 요청 | SSRF 성공 가능성 |
| 인스턴스 역할 자격 증명이 그 인스턴스가 아닌 곳(외부 IP)에서 사용됨 | 메타데이터 자격 증명 탈취 |
| 외부 요청 전용 구간에서 허용되지 않은 목적지로의 연결 차단 기록 | 송신 제한이 SSRF를 막은 흔적 |

- 클라우드 사업자의 위협 탐지(Threat Detection) 서비스는 인스턴스 자격 증명이 클라우드 밖에서 사용되는 신호를 제공하기도 한다(예: Amazon GuardDuty의 `UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS`). 이는 SSRF 자체가 아니라 탈취 후 사용이라는 후속 징후다 → [Cloud Security](../../cloud-security/README.md)

### 5.4 시험

| 대상 | 방법 |
|------|------|
| CSRF | 상태 변경 요청마다 토큰 제거·다른 세션의 토큰·빈 값으로 재전송, `Origin` 변경, `GET`으로 바꿔 전송, `Content-Type` 변경 |
| CSRF | 로그인·로그아웃·계정 연결 기능, 하위 도메인에서의 요청 |
| SSRF | 주소를 받는 모든 기능(미리보기, 웹훅, 가져오기, 변환, 연동 설정) 목록화 |
| SSRF | 공격자가 통제하는 외부 서버로의 요청 발생 여부(Blind 확인), 내부·메타데이터 주소, 주소 표현 변형, 리다이렉트, DNS 응답이 바뀌는 도메인 |

- SSRF 시험은 실제 내부 서비스에 요청을 일으킨다. 허가된 범위와 대상에서만 하고, 상태를 바꾸는 내부 API는 피한다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 이 문서의 유형 | OWASP | CWE | CAPEC |
|----------------|-------|-----|-------|
| CSRF | Top 10:2025 A01 | CWE-352 Cross-Site Request Forgery (CSRF) | CAPEC-62 Cross Site Request Forgery |
| SSRF | Top 10:2025 A01, API Security Top 10 API7:2023 | CWE-918 Server-Side Request Forgery (SSRF) | CAPEC-664 Server Side Request Forgery |
| Confused Deputy 일반 | — | CWE-441 Unintended Proxy or Intermediary ('Confused Deputy') | — |

### 6.2 SSRF 주소 검증에서 막아야 할 범위

| 범위 | 예 | 이유 |
|------|-----|------|
| 루프백(Loopback) | `127.0.0.0/8`, `::1` | 서버 자신의 관리 포트 |
| 사설 주소(Private Address) | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, IPv6 고유 로컬 주소 `fc00::/7` | 내부망 |
| 링크 로컬 | `169.254.0.0/16`, `fe80::/10` | 클라우드 메타데이터 서비스 |
| 특수 주소 | `0.0.0.0/8` (`0.0.0.0/32`는 "This host on this network") | 일반적인 목적지 주소가 아니다. 일부 구현에서 로컬 호스트 접근과 비슷하게 처리될 수 있어 차단한다. 모든 시스템에서 `localhost`와 같게 동작하는 것은 아니다 |
| IPv4 매핑 IPv6 | `::ffff:0:0/96` (예: `::ffff:127.0.0.1`) | IPv4 주소를 IPv6로 표현한 것. 정규화하거나 안의 IPv4 주소까지 검사하지 않으면 위 범위를 우회한다 |
| 공유 주소 | `100.64.0.0/10` | 통신사 NAT(Network Address Translation)·일부 클라우드 내부 |

- 이 목록은 **거부 목록**이다. 업무 목적지가 정해져 있다면 허용 목록이 우선이고, 거부 목록은 허용 목록을 쓸 수 없는 기능(임의 외부 URL 미리보기)에서 함께 쓴다.
- 클라우드마다 메타데이터 서비스의 주소·호스트 이름·필수 헤더가 다르다. 예를 들어 AWS는 IMDSv2 토큰 헤더, Azure는 `Metadata: true`, Google Cloud는 `Metadata-Flavor: Google` 헤더를 요구하고, Google Cloud는 `metadata.google.internal` 호스트 이름도 쓴다. 쓰는 클라우드의 공식 문서로 확인한다.

### 6.3 CSRF 토큰 구현 점검

| 항목 | 기준 |
|------|------|
| 생성 | 암호학적 난수, 충분한 길이 |
| 결합 | 사용자 세션에 묶임. 다른 사용자의 토큰으로 통과하지 않음 |
| 전달 | 폼 숨은 필드 또는 요청 헤더. URL·`Referer`·로그에 남지 않음 |
| 검증 | 상태 변경 요청 전부에서. 토큰이 없거나 형식·인코딩·길이가 잘못되면 거부 |
| 비교 | 서명된 Double-Submit의 HMAC(Hash-based Message Authentication Code) 비교는 상수 시간 비교 함수로 한다 |
| 수명 | 로그인으로 새 세션을 발급할 때 토큰도 새 세션에 묶어 재발급, 로그아웃 시 폐기 |

## 관련 문서

- 이전: [Cross-Site Scripting](cross-site-scripting.md)
- 다음: [File & Parser Attacks](file-parser-attacks.md)
- 쿠키 전송 규칙: [Browser Security Model](browser-security-model.md)
- 메타데이터 서비스와 워크로드 신원: [Workload Identity](../pki-identity/workload-identity.md)
- 인가 공격 일반: [Authorization Attacks](../access-control/authorization-attacks.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10:2025 | A01:2025 Broken Access Control에 CSRF·SSRF 포함 |
| OWASP API Security Top 10 2023 | API7:2023 Server Side Request Forgery |
| OWASP Cross-Site Request Forgery Prevention Cheat Sheet | 토큰, 서명된 Double-Submit, 사용자 정의 헤더, Fetch Metadata, Origin 확인, 로그인 CSRF |
| OWASP Server Side Request Forgery Prevention Cheat Sheet | 허용 목록, 해석 후 검증, 리다이렉트, 네트워크 분리(Network Segmentation) |
| OWASP WSTG | CSRF·SSRF 시험 방법 |
| MITRE CWE, MITRE CAPEC | CWE-352·918·441, CAPEC-62·664 |

- 그 외 내용은 요청 위조의 일반 원리와 점검 경험을 재구성한 해설이다.
