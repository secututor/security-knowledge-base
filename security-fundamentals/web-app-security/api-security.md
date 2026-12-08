# API Security (API 보안)

> 약어: IETF=인터넷 표준화 기구, RFC=IETF 표준 문서, MITRE=미국 비영리 연구기관(CWE·CAPEC 관리)

## 1. 개요 (What)

API(Application Programming Interface) 보안은 **사람이 보는 화면이 아니라 프로그램이 직접 호출하는 인터페이스에서, 누가 어떤 객체·속성·기능을 얼마나 쓸 수 있는지를 지키는 일**이다.
모바일 앱, 단일 페이지 애플리케이션(SPA(Single-Page Application)), 파트너 연동, 서비스 간 호출은 대부분 API로 이루어진다. 화면이 숨겨 주던 것이 API에서는 그대로 드러난다.

| 화면 중심 웹과 다른 점 | 결과 |
|----------------------|------|
| 호출자가 요청을 자유롭게 만든다 | 화면에 없는 파라미터·필드·메서드를 시험할 수 있다 |
| 객체 ID가 요청마다 드러난다 | ID만 바꿔 다른 사용자 객체에 접근하는 시도가 쉽다 |
| 응답이 데이터 그대로다 | 화면에 안 보이던 필드가 응답에 담겨 나간다 |
| 자동화가 기본이다 | 대량 호출·열거·자원 소비가 쉽다 |
| 버전과 엔드포인트가 많다 | 관리되지 않는 이전 버전·테스트용 API가 남는다 |

OWASP(Open Worldwide Application Security Project) API Security Top 10 2023이 이 차이를 위험 목록으로 정리한다. 항목별로 어느 문서가 다루는지는 [Web & Application Security 1.4 OWASP API Security Top 10 2023과 이 지식베이스](README.md#14-owasp-api-security-top-10-2023과-이-지식베이스)에 있다.
인가 결함의 일반 원리는 [Authorization Attacks](../access-control/authorization-attacks.md), 토큰과 인증은 [OAuth 2.0 · OpenID Connect](../pki-identity/oauth2-oidc.md)·[Token Security](../pki-identity/token-security.md), SSRF(Server-Side Request Forgery)는 [Request Forgery](request-forgery.md), 민감한 업무 흐름의 자동화 악용은 [Business Logic & Automated Threats](business-logic-automated-threats.md)에 있다. 이 문서는 **API에서 특히 드러나는 모습**(속성 수준 인가, 기능 수준 인가, 자원 소비, 인벤토리, 외부 API 소비, GraphQL)을 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 API 스타일별 공격 표면

| 스타일 | 구조 | 공격 표면(Attack Surface)의 특징 |
|--------|------|-----------------|
| REST(Representational State Transfer) | 자원마다 URL, HTTP 메서드로 동작 구분 (`GET /orders/1001`) | 경로의 객체 ID, 메서드별 인가 차이, 엔드포인트 수가 많아 누락이 생김 |
| GraphQL | 하나의 엔드포인트에 질의 언어로 필요한 필드·관계를 요청 | 엔드포인트 단위 통제가 무의미, 필드·관계마다 인가 필요, 한 요청의 비용이 질의에 따라 크게 달라짐, 스키마 조회(Introspection) |
| gRPC·메시지 기반 | 정의 파일(IDL(Interface Definition Language))로 메서드 호출, 이진 형식 | 일반 웹 도구로 보기 어려워 점검에서 빠지기 쉬움. 원리는 같다 |
| WebSocket | 한 번 연결 후 양방향 메시지 | 연결 수립 때만 인증하고 메시지마다 인가하지 않는 문제(인증된 연결이 모든 메시지의 실행 권한을 뜻하지 않음), 브라우저가 쿠키를 자동으로 보내는 점을 노린 CSWSH(Cross-Site WebSocket Hijacking). 핸드셰이크 때 `Origin`을 허용 목록(Allowlist)으로 확인한다 |

### 2.2 왜 API에서 결함이 많은가

| 원인 | 설명 |
|------|------|
| 클라이언트가 걸러 줄 것이라는 가정 | 앱이 필요한 필드만 보여 주니 서버는 객체 전체를 돌려주고, 앱이 버튼을 숨기니 서버는 기능 인가를 빠뜨린다 |
| 프레임워크의 자동 바인딩 | 요청 본문을 객체에 자동으로 채워 넣는 기능이 보호해야 할 속성(`role`, `isAdmin`)까지 받아들인다 |
| 객체 단위 인가의 반복 | 엔드포인트마다, 객체마다 소유·관계를 확인해야 해 하나만 빠져도 구멍이 된다 |
| 비용 감각이 없는 설계 | 한 번의 호출이 큰 목록, 큰 파일, 외부 유료 서비스(문자·메일·AI(Artificial Intelligence) 모델 호출)를 일으킨다 |
| 목록 관리 부재 | 어떤 API가 어디에 어떤 버전으로 열려 있는지 모른다 |
| 외부 API를 내부처럼 신뢰 | 파트너·제3자 API의 응답을 검증 없이 쓴다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 객체 수준 인가 결함 — BOLA

BOLA(Broken Object Level Authorization)는 요청한 사용자가 **그 객체**에 접근할 수 있는지 확인하지 않아, ID만 바꾸면 다른 사용자의 객체를 읽고 바꾸는 결함이다. API Top 10의 첫 항목이며, 원리와 방어는 [Authorization Attacks 3.1 객체 수준 인가 결함](../access-control/authorization-attacks.md#31-객체-수준-인가-결함--idorbola)에 있다.

API에서 덧붙일 점:

- ID가 경로뿐 아니라 쿼리, 본문, 헤더, GraphQL 인자, 일괄 처리 요청의 배열 안에도 있다. **객체 ID를 받는 모든 위치**에서 확인한다.
- 추측하기 어려운 ID(UUID(Universally Unique Identifier) 등)는 열거를 어렵게 할 뿐 인가를 대신하지 않는다. ID는 로그·URL·공유 링크로 새어 나간다.

### 3.2 속성 수준 인가 결함 — BOPLA

BOPLA(Broken Object Property Level Authorization)는 객체에는 접근할 수 있어도 **그 객체의 특정 속성**을 읽거나 바꿀 권한이 없는데 허용하는 결함이다. 두 방향이 있다.

| 방향 | 이름 | 예 |
|------|------|-----|
| 읽기 | 과도한 데이터 노출 (Excessive Data Exposure) | 사용자 프로필 API가 화면에 쓰지 않는 `email`, `phone`, `passwordResetToken`, 내부 메모까지 응답에 담는다 |
| 쓰기 | 대량 할당 (Mass Assignment) | `PATCH /users/me`에 `{"nickname": "kim", "role": "admin"}`을 보내면 프레임워크가 `role`까지 객체에 채워 저장한다 |

- API Security Top 10 2019판에서는 이 둘이 별개 항목이었고, 2023판에서 BOPLA로 합쳐졌다. 공통 원인이 **속성 단위 인가의 부재나 부적절한 검증**이기 때문이다. 읽기 권한과 쓰기 권한은 따로 확인한다.
- 방어는 **응답과 입력의 필드를 명시적으로 정하는 것**이다. 응답은 객체를 그대로 직렬화하지 말고 역할별 응답 형식(DTO(Data Transfer Object))으로 필요한 필드만 담는다. 입력은 수정 가능한 필드 허용 목록으로 받고, 자동 바인딩을 끄거나 제한한다.

### 3.3 기능 수준 인가 결함 — BFLA

BFLA(Broken Function Level Authorization)는 일반 사용자가 **관리자 기능이나 다른 역할의 기능**을 호출할 수 있는 결함이다.

| 패턴 | 예 |
|------|-----|
| 경로 추측 | `GET /api/users/me`가 있으면 `GET /api/admin/users`를 시험 |
| 메서드 변경 | 조회(`GET /users/1001`)는 허용, 삭제(`DELETE /users/1001`)도 확인 없이 허용 |
| 버전·채널 차이 | 웹 API는 확인하지만 모바일 전용·이전 버전 API는 확인하지 않는 배포 환경 간 인가 정책 불일치 |
| 관리 기능의 공용 경로 | 관리 기능이 일반 API와 같은 경로 아래에 섞여 있어 인가 규칙이 하나로 적용됨 |

- 방어는 **기본 거부(Default Deny)와 중앙화된 기능 인가**다. 모든 엔드포인트·메서드 조합에 역할 규칙을 두고, 규칙이 없는 조합은 거부한다 → [Authorization Attacks 5.1 예방](../access-control/authorization-attacks.md#51-예방)

### 3.4 제한 없는 자원 소비

API4:2023 Unrestricted Resource Consumption은 **한 호출자가 쓸 수 있는 자원의 양에 한도가 없어** 서비스 거부(DoS(Denial of Service))나 비용 폭증이 일어나는 결함이다.

| 자원 | 남용 예 |
|------|--------|
| 요청 수 | 짧은 시간에 대량 호출, 자동화된 열거 |
| 반환 레코드 수 | `?limit=1000000`, 페이지당 반환 레코드 수 제한 없음 |
| 처리 비용 | CPU(Central Processing Unit)·메모리·대역폭, 실행 시간, 무거운 검색·정렬·보고서 생성, 큰 파일 변환 |
| 요청 크기·작업 수 | 아주 큰 본문, 큰 배열, 수천 개 항목의 일괄 요청(단일 요청의 작업 수). GraphQL에서는 질의 중첩 깊이도 해당 |
| 외부 비용 | 호출 한 번이 문자·메일 발송, 유료 외부 API, AI 모델 추론(Inference)을 일으킴 |
| 저장 공간 | 업로드 크기·개수 제한 없음 |

- 속도 제한은 IP(Internet Protocol) 주소에 더해 **사용자·API 키·테넌트·기능·업무 작업** 단위로 둔다. 비용이 큰 기능은 더 낮은 한도를 둔다.
- 한도를 넘으면 `429 Too Many Requests`(*RFC 6585*)로 응답할 수 있고, 재시도 시점은 `Retry-After` 헤더(의미는 *RFC 9110*)로 알릴 수 있다.
- 실행 시간 제한, 메모리 제한, 동시 처리 수 제한, 페이지 크기 상한, 외부 서비스 지출 한도(알림 포함)를 함께 둔다.
- 업무 흐름 자체의 남용(예약 선점, 쿠폰 대량 발급)은 요청 수가 정상 범위여도 일어난다. 이는 [Business Logic & Automated Threats](business-logic-automated-threats.md)에서 다룬다.

### 3.5 GraphQL 고유의 공격

| 공격 | 내용 | 방어 |
|------|------|------|
| 깊은 중첩·순환 질의 | `user { friends { friends { friends … } } }`처럼 관계를 따라 깊게 내려가 서버 부하를 키운다 | 질의 깊이·복잡도(비용) 제한, 시간 제한 |
| 별칭(alias)·일괄 처리 | 한 요청 안에 같은 필드를 별칭으로 수백 번 호출해 요청 수 기반 속도 제한을 피한다(로그인·OTP(One-Time Password) 추측 등) | 요청 수가 아니라 **작업 수·객체 수** 기준 제한. 로그인·OTP 같은 민감 작업은 일괄 처리를 막고 계정·대상 객체 단위 한도를 따로 둔다 |
| 스키마 조회 | 운영 환경에서 Introspection이 열려 있어 숨은 관리 필드·타입이 드러난다 | 공개 여부와 문서 정책에 따라 운영에서 비활성화하거나 인증·권한으로 제한(인가를 대신하지는 않음). 꺼져 있어도 필드 이름은 추측될 수 있고, 오타에 대한 필드 이름 추천 기능이 실제 이름을 흘릴 수 있다 |
| 필드·관계 인가 누락 | 처음 객체에는 권한이 있지만 관계를 따라간 객체에는 권한이 없다 | 인가 정책은 리졸버마다 중복 구현하지 않고 중앙 업무 계층에 두며, 각 리졸버는 그 계층의 인가 검사를 거쳐 데이터를 반환·변경 → [Authorization Attacks 6.2 GraphQL의 인가](../access-control/authorization-attacks.md#62-graphql의-인가) |
| 임의 질의 허용 | 공개 클라이언트가 어떤 질의든 보낼 수 있다 | 클라이언트가 정해져 있으면 빌드 시점에 등록한 질의 목록을 서버가 검증하고 미등록 질의를 거부(Safelisting). 처음 받은 질의를 캐시에 등록하는 자동 Persisted Query만으로는 허용 목록이 되지 않는다 |

### 3.6 관리되지 않는 API — 인벤토리 결함

API9:2023 Improper Inventory Management는 **어떤 API가 어디에 어떤 버전으로 열려 있는지 관리하지 못해** 보호가 약한 API가 남는 결함이다.

| 유형 | 예 |
|------|-----|
| 이전 버전 | `/v1/`은 새 버전에서 고친 인가 결함을 그대로 가진 채 운영 중 |
| 비운영 환경 | 개발·스테이징 API가 인터넷에 열려 있고 운영 데이터 사본을 가짐 |
| 문서에 없는 API | 내부용이라고 생각한 엔드포인트, 디버그 엔드포인트가 외부 게이트웨이를 통해 닿음 |
| 데이터 흐름 미파악 | 어떤 API가 어떤 민감 데이터를 어느 제3자에게 보내는지 모름 |

- API 명세(OpenAPI Specification 등)를 코드와 함께 관리하고, 게이트웨이에 등록된 API·실제 트래픽에 나타난 API·명세를 서로 대조해 차이를 찾는다.
- 버전마다 폐기 일정과 소유자를 두고, 폐기한 버전은 실제로 내린다.

### 3.7 외부 API의 안전하지 않은 소비

API10:2023 Unsafe Consumption of APIs는 **우리가 호출하는 외부·파트너 API의 응답을 사용자 입력보다 더 믿다가** 생기는 결함이다.

| 위험 | 예 |
|------|-----|
| 응답 검증 생략 | 외부 API가 준 값을 그대로 질의·HTML(Hypertext Markup Language)·명령에 넣어 주입이 일어남 |
| 리다이렉트 추종 | 외부 API의 리다이렉트를 따라가 의도하지 않은 목적지(내부 주소 포함)에 요청 |
| 자원·시간 제한 없음 | 외부 API가 아주 큰 응답을 돌려주거나 응답하지 않아, 응답 처리 자원 제한·호출 타임아웃이 없는 우리 서비스 자원이 고갈 |
| 평문 통신 | 외부 API와 TLS(Transport Layer Security) 없이 통신하거나 인증서 검증을 끔 |
| 침해된 제3자 | 신뢰하던 외부 서비스가 침해되어 악성 데이터를 보냄 |

- 외부 응답도 **신뢰 경계(Trust Boundary) 밖의 입력**으로 검증한다(스키마·크기·형식) → [Web Security Fundamentals 3.4 신뢰 경계](web-security-fundamentals.md#34-신뢰-경계--어디서부터-믿지-않는가)
- 시간 제한·크기 제한, 리다이렉트 제한, TLS와 인증서 검증, 외부 서비스별 허용 목록을 둔다.

### 3.8 그 밖의 API 위험

| 위험 | 이 지식베이스의 위치 |
|------|---------------------|
| API2:2023 Broken Authentication — 토큰 검증 누락, 약한 API 키, 자격 증명(Credential) 대입 | [Token Security](../pki-identity/token-security.md), [Identity Attacks](../pki-identity/identity-attacks.md) |
| API6:2023 Unrestricted Access to Sensitive Business Flows — 구매·예약·가입 흐름의 자동화 남용 | [Business Logic & Automated Threats](business-logic-automated-threats.md) |
| API7:2023 Server Side Request Forgery | [Request Forgery 3.2 SSRF 시나리오](request-forgery.md#32-ssrf-시나리오) |
| API8:2023 Security Misconfiguration — CORS(Cross-Origin Resource Sharing) 설정 오류, 상세 오류, 불필요한 메서드 | [Browser Security Model 3.4 CORS](browser-security-model.md#34-cors--읽기를-허용하는-예외), [Web Security Fundamentals](web-security-fundamentals.md) |

- API 키는 주로 호출하는 **애플리케이션·프로젝트를 식별하고 사용량을 통제**하는 수단이다. 서비스에 따라 인증 요소로 쓰이기도 하지만, API 키만으로 최종 사용자의 신원이나 객체·기능 수준 권한을 보장할 수는 없다. 사용자 권한이 필요한 API는 OAuth 2.0 Access Token처럼 범위·대상·만료가 있는 토큰으로 사용자 인증·인가를 따로 한다.

## 4. 영향 (Impact)

| 관점 | 영향 |
|------|------|
| 기밀성(Confidentiality) | ID 열거로 전체 고객 데이터 수집(BOLA), 응답에 숨은 민감 필드 유출(BOPLA) |
| 무결성(Integrity) | 권한 자가 부여(대량 할당), 관리 기능 실행(BFLA), 외부 응답을 통한 주입 |
| 가용성(Availability) | 무거운 질의·대량 요청으로 서비스 거부, 외부 유료 서비스 비용 폭증 |
| 가시성 | 관리되지 않는 이전 버전·비운영 API가 공격 경로로 남음 |
| 법·규제 | 대량 개인정보 유출 신고 의무, 파트너 계약상 데이터 보호 위반 |

- API 공격은 대부분 **문법상 정상인 요청**이다. 특수 문자가 없어 일반적인 WAF(Web Application Firewall) 규칙으로 잡기 어렵고, 업무 맥락을 아는 인가와 사용 패턴 감시가 필요하다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 계층 | 통제 | 설명 |
|------|------|------|
| 설계 | 명세 우선 | 엔드포인트·메서드·입출력 스키마·필요 권한을 명세에 먼저 정하고 코드와 함께 관리 |
| 설계 | 응답·입력 형식 명시 | 역할별 응답 형식, 수정 가능 필드 허용 목록. 객체를 그대로 직렬화·바인딩하지 않음 |
| 인가 | 객체·속성·기능 3단 확인 | 모든 요청에서 기능(역할), 객체(소유·관계), 속성(필드) 권한을 확인. 중앙 정책과 데이터 접근 계층 범위 한정 → [Access Control](../access-control/README.md) |
| 인가 | 기본 거부 | 규칙이 없는 엔드포인트·메서드는 거부 |
| 인증 | 표준 토큰 | 사용자 권한은 범위·대상·만료가 있는 토큰, 서비스 간은 워크로드 신원 → [Workload Identity](../pki-identity/workload-identity.md) |
| 자원 | 다층 한도 | 사용자·키·테넌트·기능별 속도 제한, 페이지 크기·요청 크기·실행 시간·GraphQL 깊이·복잡도 제한, 외부 비용 한도 |
| 입력 | 스키마 검증 | 명세의 스키마로 타입·형식·크기·알 수 없는 필드를 검증. 게이트웨이와 애플리케이션에서 같은 스키마를 쓴다 |
| 인벤토리 | API 목록과 수명 관리 | 명세·게이트웨이·트래픽 대조, 버전별 소유자·폐기 일정, 비운영 환경 외부 노출 금지 |
| 외부 API | 외부 응답 검증 | 스키마·크기·시간 제한, TLS 검증, 리다이렉트 제한 |
| 게이트웨이 | 공통 통제 집중 | 인증 토큰 검증, 속도 제한, 스키마 검증, 로깅을 게이트웨이에서 일관되게. 객체·속성 인가는 업무 맥락이 있는 애플리케이션에서 한다 |

- **API 게이트웨이는 객체 수준 인가를 대신하지 못한다.** 게이트웨이는 "이 토큰이 이 API를 부를 수 있는가"는 볼 수 있지만, "이 사용자가 주문 1001의 주인인가"는 애플리케이션 데이터가 있어야 안다.

### 5.2 탐지

| 신호 | 의미 |
|------|------|
| 한 호출자가 짧은 시간에 연속된·많은 서로 다른 객체 ID 요청 | BOLA 열거 |
| 요청 본문에 명세에 없는 필드(`role`, `isAdmin`, `ownerId`) | 대량 할당 시도 |
| 일반 사용자 토큰으로 관리 경로 호출, 403 응답의 급증 | BFLA 탐색 |
| 폐기 예정·이전 버전 API로의 트래픽, 명세에 없는 경로 호출 | 인벤토리 빈틈 이용 |
| GraphQL 요청 하나에 비정상적으로 많은 별칭·깊은 중첩 | 속도 제한 우회·자원 소비 |
| 특정 키·테넌트의 비용 큰 기능 사용 급증 | 자원 소비 남용 |

- 탐지에는 요청 ID, 호출자(사용자·클라이언트·테넌트), 엔드포인트, 객체 ID, 결과(허용·거부)를 담은 구조화된 로그가 필요하다 → [Security Logging](../security-operations/security-logging.md)

### 5.3 시험

| 방법 | 내용 |
|------|------|
| 명세 기반 시험 | 명세의 모든 엔드포인트·메서드를 역할별로 호출해 기대 결과와 비교(역할 매트릭스) |
| 두 계정 시험 | 계정 A의 객체 ID를 계정 B로 조회·수정·삭제 |
| 필드 시험 | 응답에 불필요한 필드가 있는지, 요청에 보호 필드를 넣으면 반영되는지 |
| 한도 시험 | 페이지 크기·요청 크기·일괄 처리 개수·GraphQL 깊이를 키워 보며 한도 확인 |
| 인벤토리 시험 | 이전 버전 경로, 비운영 호스트, 문서 페이지, 명세에 없는 경로 탐색 |
| 자동 회귀 | 역할 매트릭스와 필드 규칙을 CI(Continuous Integration) 테스트로 만들어 배포마다 실행 → [Security Testing](../secure-development/security-testing.md) |

- 자동 스캐너는 사용자별 객체 소유 관계, 역할·권한 차이, 업무 규칙을 충분히 알지 못하는 경우가 많아 BOLA·BOPLA를 놓치기 쉽다. 여러 권한 수준의 시험 계정과 객체를 준비해 결과를 비교하고 수동 검증을 함께 한다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 이 문서의 유형 | OWASP API Security Top 10 2023 | 해당 항목 페이지가 제시한 CWE(Common Weakness Enumeration) |
|----------------|-------------------------------|-----|
| 객체 수준 인가 | API1:2023 Broken Object Level Authorization | CWE-285, CWE-639 |
| 속성 수준 인가 (노출·대량 할당) | API3:2023 Broken Object Property Level Authorization | CWE-213, CWE-915 |
| 자원 소비 | API4:2023 Unrestricted Resource Consumption | CWE-770, CWE-400, CWE-799 |
| 기능 수준 인가 | API5:2023 Broken Function Level Authorization | CWE-285 |
| 인벤토리 | API9:2023 Improper Inventory Management | CWE-1059 |
| 외부 API 소비 | API10:2023 Unsafe Consumption of APIs | CWE-20, CWE-200, CWE-319 |

- 위 표는 OWASP 항목 페이지가 제시한 CWE를 옮긴 것이다. 이와 별도로 개별 결함을 분류할 때는 원인에 맞는 구체적인 항목을 고른다. 예를 들어 인가 검사가 없으면 CWE-862, 있는데 틀리면 CWE-863을 검토한다 → [Authorization Attacks 6.1 분류 대응표](../access-control/authorization-attacks.md#61-분류-대응표)

### 6.2 GraphQL 보호 설정 점검

| 항목 | 기준 |
|------|------|
| 깊이 제한 | 업무상 필요한 최대 깊이를 정하고 초과 질의 거부 |
| 복잡도·비용 제한 | 필드·목록 크기에 가중치(Weight)를 두고 요청당 총비용 상한 |
| 별칭·일괄 처리 | 요청당 작업 수 상한, 인증·OTP 같은 민감 작업은 일괄 처리 제외 |
| Introspection·필드 추천 | 운영 환경에서 비활성화 여부 |
| 허용 질의 | 공개 클라이언트가 아닌 경우 등록 질의 Safelisting 적용 여부(자동 Persisted Query 캐싱과 구분) |
| 인가 위치 | 정책이 중앙 업무 계층에 있고 모든 리졸버가 그 계층을 거치는지 |
| 오류 메시지 | 스택 추적·스키마 정보 노출 여부 |

### 6.3 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 인벤토리 | API 명세 목록, 게이트웨이 등록 목록, 버전별 소유자·폐기 일정 | 명세·게이트웨이·트래픽 사이에 차이가 있음 |
| 인가 | 역할×엔드포인트×메서드 매트릭스, 객체·필드 인가 구현 위치 | 인가 코드가 엔드포인트마다 흩어져 있음 |
| 응답·입력 형식 | 역할별 응답 형식, 수정 가능 필드 목록 | 엔터티 객체를 그대로 직렬화·바인딩 |
| 한도 | 속도 제한 기준(단위·값), 페이지·요청 크기 상한, 외부 비용 한도 | IP 기준 한도만 있음 |
| 외부 API | 연동 목록, 응답 검증·시간 제한·TLS 설정 | 외부 응답을 그대로 사용 |
| 로깅 | API 로그 필드 | 호출자·객체 ID·결과가 없음 |

## 관련 문서

- 이전: [File & Parser Attacks](file-parser-attacks.md)
- 다음: [Business Logic & Automated Threats](business-logic-automated-threats.md)
- 인가 공격 일반: [Authorization Attacks](../access-control/authorization-attacks.md)
- 토큰: [OAuth 2.0 · OpenID Connect](../pki-identity/oauth2-oidc.md), [Token Security](../pki-identity/token-security.md)
- 위험 목록과 문서 대응: [Web & Application Security 1.4 OWASP API Security Top 10 2023과 이 지식베이스](README.md#14-owasp-api-security-top-10-2023과-이-지식베이스)
- 5G SBA API: [SBA API Abuse](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md), [API Parameter Manipulation](../../5g-security/security-risks/06-sba-security/06-05-API_Parameter_Manipulation.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP API Security Top 10 2023 | API1~API10 위험 정의, 2019판 대비 BOPLA 통합 |
| OWASP REST Security Cheat Sheet, Mass Assignment Cheat Sheet, GraphQL Cheat Sheet | 입출력 형식, 대량 할당 방어, GraphQL 한도 |
| *RFC 6585* | `429 Too Many Requests` |
| OpenAPI Specification | API 명세 |
| MITRE CWE | 결함 유형 대응 |

- 그 외 내용은 API 보안의 일반 원리와 점검 경험을 재구성한 해설이다.
