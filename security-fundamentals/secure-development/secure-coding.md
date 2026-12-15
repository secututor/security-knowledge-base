# Secure Coding

> 약어: OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관(CWE 관리, CVE Program 운영 지원), NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청, NSA=미국 국가안보국, SEI=카네기멜런대 소프트웨어공학연구소(Software Engineering Institute)

## 1. 개요 (What)

Secure Coding은 **알려진 결함 유형을 만들지 않도록 코드를 작성하는 기준과 습관**이다.
보안 취약점(Vulnerability)의 상당수는 새로운 공격 기법이 아니라 오래전부터 알려진 같은 유형의 실수에서 나온다. 문자열을 이어 붙여 만든 질의, 검사하지 않은 배열 경계, 코드에 박아 둔 비밀번호 같은 것이다.

전기 공사에 비유하면, 전선 굵기·차단기·접지 규정을 지키면 대부분의 화재를 막을 수 있다. 규정은 과거 사고에서 나왔다. Secure Coding 기준도 과거 취약점에서 나온 규정이다.

이 문서는 다섯 가지를 다룬다.
- 입력을 어떻게 다루는가 ([3.1 입력 검증(Input Validation)](#31-입력-검증), [3.2 출력 인코딩(Output Encoding)](#32-출력-인코딩), [3.3 매개변수화와 안전한 API](#33-매개변수화와-안전한-api))
- 오류와 로그를 어떻게 다루는가 ([3.4 오류 처리와 로깅](#34-오류-처리와-로깅))
- 비밀 정보를 코드에서 어떻게 다루는가 ([3.5 비밀 정보 취급](#35-비밀-정보-취급))
- 메모리 안전(Memory Safety)을 어떻게 확보하는가 ([3.6 메모리 안전](#36-메모리-안전))
- 결함 유형을 CWE(Common Weakness Enumeration)로 어떻게 연결하는가 ([5.1 CWE의 구조](#51-cwe의-구조))

개별 웹 취약점(Injection, XSS:Cross-Site Scripting 등)의 공격 원리와 시나리오는 [Web & Application Security](../web-app-security/README.md)에서 다룬다. 이 문서는 **코드를 쓰는 쪽의 기준**을 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 같은 유형의 결함이 반복된다

MITRE는 실제 취약점 기록을 분석해 가장 위험한 결함 유형 목록(CWE Top 25 Most Dangerous Software Weaknesses)을 공개한다. 목록에는 해마다 순위는 바뀌어도 비슷한 유형이 계속 등장한다.
- 입력이 명령·질의로 해석되는 유형: SQL(Structured Query Language) Injection, OS(Operating System) 명령 Injection, XSS
- 메모리를 잘못 다루는 유형: 경계 밖 쓰기·읽기, 해제 후 사용(Use After Free)
- 권한 검사를 빠뜨리는 유형: 인가(Authorization) 누락, 잘못된 인가(Incorrect Authorization)

같은 유형이 반복된다는 것은, 개별 취약점을 고치는 것보다 **유형 자체를 만들 수 없게 하는 기준과 도구**가 더 효과적이라는 뜻이다.

### 2.2 핵심 원리

| 원리 | 의미 | 막는 결함 |
|------|------|----------|
| 경계에서 검증 | 신뢰할 수 없는 입력은 신뢰 경계(Trust Boundary)를 넘을 때 서버에서 검증 | 잘못된 형식·범위의 입력이 내부로 전달 |
| 데이터와 명령 분리 | 입력을 질의·명령의 구조가 아니라 값으로만 전달 | Injection 계열 |
| 문맥에 맞는 출력 인코딩 | 출력되는 위치(HTML:HyperText Markup Language, 속성, JavaScript, URL)에 맞게 변환 | XSS 등 출력 Injection |
| 실패 시 안전(Fail-safe) | 예외가 나면 거부하고, 사용자에게 내부 정보를 보이지 않음 | 예외로 인한 검사 우회, 정보 노출 |
| 검증된 구성요소 재사용 | 인증·암호·파싱을 직접 구현하지 않음 | 직접 구현한 보안 기능의 결함 |
| 최소 권한(Least Privilege) | 코드가 실행되는 계정·토큰의 권한을 필요한 만큼만 | 결함이 악용될 때의 피해 범위 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["외부 입력"] --- V(["경계에서<br>형식·의미 검증"]) --> P["처리"]
    P --- Q(["값으로만 전달<br>매개변수화"]) --> D["DB·OS·외부 API"]
    P --- E(["출력 문맥에 맞게<br>인코딩"]) --> O["화면·응답"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class V,Q,E aux
```

텍스트 설명: 외부 입력은 신뢰 경계에서 형식과 의미를 검증한 뒤 처리한다. 처리 결과를 데이터베이스·운영체제·외부 API(Application Programming Interface)로 보낼 때는 매개변수화해 값으로만 전달하고, 화면이나 응답으로 내보낼 때는 출력 문맥에 맞게 인코딩한다.
세 지점은 서로 대체하지 않는다. 검증을 통과한 입력도 질의와 출력에서는 다시 안전하게 다룬다.

## 3. 상세 (Details)

### 3.1 입력 검증

| 원칙 | 내용 |
|------|------|
| 서버에서 검증 | 클라이언트 측 검증은 사용 편의 기능이다. 공격자는 클라이언트를 거치지 않고 요청을 보낼 수 있다 |
| 허용 목록(Allowlist) 우선 | "허용할 것"을 정의한다(형식, 길이, 범위, 문자 집합, 열거값). 금지 목록은 우회 표현을 다 막기 어렵다 |
| 형식과 의미 모두 | 형식 검증(날짜 형식, 숫자)과 의미 검증(시작일이 종료일보다 앞인가, 이 사용자가 고를 수 있는 값인가)을 함께 한다 |
| 정규화 후 검증 | 실제 처리에 쓰일 표현으로 디코딩·정규화한 뒤 검증하고, 검증 후 같은 입력을 다시 디코딩하지 않는다. 다시 디코딩하면 검증이 무력화된다 |
| 구조화된 입력은 파서로 | JSON(JavaScript Object Notation)·XML(Extensible Markup Language)은 검증된 파서와 스키마로 검증한다. XML 파서는 별도의 보안 설정이 필요하다. 가능하면 DTD(Document Type Definition)를 끄고, 필요하면 외부 엔티티와 외부 DTD 로딩을 막는다(XXE:XML External Entity 방어) |

- 입력 검증만으로 Injection을 막을 수는 없다. 이름 필드에 작은따옴표가 들어가는 것처럼 정상 입력에도 특수문자가 있다. Injection의 1차 방어는 [3.3 매개변수화와 안전한 API](#33-매개변수화와-안전한-api)다. 입력 검증은 그 위에 더하는 방어다.

### 3.2 출력 인코딩

데이터를 출력할 때는 **출력되는 문맥**에 맞게 특수문자를 변환한다. 같은 문자열도 HTML 본문, HTML 속성, JavaScript 문자열, URL에서 위험한 문자가 다르다. URL은 전체가 아니라 동적 파라미터 값을 인코딩하고, URL을 HTML 속성에 넣을 때는 속성 문맥도 함께 고려한다.

| 방법 | 내용 |
|------|------|
| 자동 이스케이프 템플릿(Auto-escaping Template) | 템플릿 엔진·프레임워크의 기본 이스케이프를 켜 둔다. 이스케이프를 끄는 기능(원문 출력)은 예외로 관리한다 |
| 문맥별 인코더 | 직접 출력해야 하면 문맥에 맞는 인코딩 함수를 쓴다. HTML용 인코딩을 JavaScript 문맥에 쓰면 막히지 않는다 |
| CSS(Cascading Style Sheets) | 신뢰할 수 없는 데이터를 CSS 소스에 직접 넣지 않는다. 동적 스타일이 필요하면 고정된 속성명에 허용 목록에서 고른 값만 넣는다 |
| HTML 허용이 필요하면 Sanitizer | 사용자가 HTML 자체를 작성하는 기능은 출력 인코딩으로는 기능이 깨지므로, DOMPurify 같은 검증된 HTML Sanitizer로 정리한다. Sanitize한 결과를 다시 문자열로 고치면 방어가 무력화될 수 있다 |
| 위험한 API 회피 | 문자열을 코드나 HTML로 해석하는 API(동적 코드 실행, 원문 HTML 삽입)를 피한다 |

### 3.3 매개변수화와 안전한 API

| 대상 | 안전한 방식 | 피할 방식 |
|------|------------|----------|
| SQL | 준비된 질의(Prepared Statement)와 바인딩 변수(Bind Variable) | 문자열 연결로 질의 생성. ORM(Object-Relational Mapping)의 원문 질의 기능에 입력 연결 |
| OS 명령 | 먼저 명령 실행 자체를 피하고 같은 기능의 라이브러리 함수·API 사용. 불가피하면 셸을 거치지 않고 실행 파일과 인자를 따로 전달하며, 각 인자를 허용 목록으로 검증 | 입력을 포함한 명령 문자열을 셸로 실행 |
| 파일 경로 | 정규화한 경로가 허용된 기준 디렉터리 안인지 확인, 가능하면 사용자 입력 대신 내부 ID로 파일 선택 | 입력을 경로에 그대로 연결 |
| 역직렬화(Deserialization) | 신뢰할 수 없는 데이터는 언어 고유 객체 직렬화 형식 대신 JSON 같은 데이터 전용 형식. JSON도 스키마·타입·입력 크기·중첩 깊이를 검증하고, 객체 역직렬화가 불가피하면 허용된 타입만 생성 | 신뢰할 수 없는 데이터를 언어 고유 직렬화 형식(예: 역직렬화 중 코드가 실행될 수 있는 Python pickle)으로 역직렬화, JSON 라이브러리의 임의 클래스 생성 기능 허용 |
| 서버 측 요청 | 요청할 대상을 허용 목록으로 제한, 내부 주소·메타데이터 주소 차단 | 사용자가 준 URL(Uniform Resource Locator)로 서버가 그대로 요청(SSRF:Server-Side Request Forgery) |
| 디렉터리 질의 | LDAP(Lightweight Directory Access Protocol) 질의용 이스케이프·필터 API | 입력을 필터 문자열에 그대로 연결 |

- 원리는 하나다. **입력이 질의·명령의 구조를 바꾸지 못하게 한다.** 매개변수화는 데이터와 명령을 처음부터 다른 통로로 보내는 방법이다.
- 셸을 거치지 않아도 인자 주입(Argument Injection)은 남는다. 예를 들어 `-`로 시작하는 값이 옵션으로 해석될 수 있으므로 인자마다 따로 검증한다.
- 매개변수화는 Injection을 막지만 인가 오류나 과도한 데이터 조회까지 막지는 않는다. 인가는 [3.7 동시성(Concurrency)과 업무 논리(Business Logic)](#37-동시성과-업무-논리)와 [Authorization Attacks](../access-control/authorization-attacks.md)에서 따로 다룬다.
- 테이블 이름·정렬 열처럼 바인딩 변수로 넣을 수 없는 부분은 허용 목록에서 고르게 한다.

### 3.4 오류 처리와 로깅

| 원칙 | 내용 |
|------|------|
| 사용자에게는 일반 메시지 | 스택 트레이스, SQL 오류, 내부 경로, 버전 정보를 응답에 넣지 않는다. 상세 내용은 로그에 남기고 추적용 ID만 돌려준다 |
| 보안 검사의 예외는 거부 | 인가·서명 검증 중 예외가 나면 허용이 아니라 거부로 끝낸다 |
| 예외를 삼키지 않음 | 빈 `catch` 블록은 실패를 숨긴다. 처리할 수 없으면 기록하고 상위로 올린다 |
| 로그에 비밀 정보 금지 | 비밀번호, 액세스 토큰, 세션 ID, 암호 키, DB(Database) 연결 문자열, 민감한 개인정보를 직접 기록하지 않는다. 추적이 필요하면 세션 ID 등은 해시·가명 처리(Pseudonymization)한다 |
| 로그 주입(Log Injection) 방지 | 신뢰할 수 없는 값을 로그에 쓸 때 CR(Carriage Return)·LF(Line Feed)와 구분 문자를 정제하고 로그 형식에 맞게 인코딩해 가짜 로그 줄을 만들지 못하게 한다. JSON 같은 구조화된 로그 형식도 도움이 된다 |
| 보안 이벤트 기록 | 로그인 성공·실패, 권한 변경, 관리 기능 사용, 입력 검증 실패 반복을 기록한다 |

- 어떤 이벤트를 어떻게 수집·탐지하는지는 [Security Operations](../security-operations/README.md)에서 다룬다.

### 3.5 비밀 정보 취급

| 원칙 | 내용 |
|------|------|
| 하드코딩 금지 | 비밀번호·API 키·개인키를 소스 코드, 설정 파일, 컨테이너 이미지에 넣지 않는다 |
| 비밀 관리(Secrets Management) 도구 사용 | 실행 시점에 비밀 관리 서비스에서 읽어 온다. 가능하면 장기 키 대신 단기 자격 증명(Short-lived Credential)과 워크로드 신원을 쓴다 → [Workload Identity](../pki-identity/workload-identity.md) |
| 커밋 전 검사 | 커밋 전·PR(Pull Request) 단계에서 비밀 정보 검사 도구를 돌린다 |
| 유출되면 폐기 | 저장소에 올라간 비밀은 이력에서 지워도 이미 복제되었을 수 있다. 즉시 폐기·재발급한다 |
| 환경 변수의 한계 | 환경 변수는 소스 코드 하드코딩 문제를 줄이지만 안전한 비밀 저장소를 대체하지 않는다. 다른 프로세스가 읽거나 자식 프로세스로 전달될 수 있고, 로그·시스템 덤프에 남을 수 있다. 전용 비밀 관리 도구를 우선 쓰고, 불가피하면 접근 권한과 노출 범위를 최소화한다. 컨테이너 이미지 빌드 설정에 넣은 값은 하드코딩과 같다 |

- 암호 기능은 직접 구현하지 않는다. 검증된 라이브러리의 고수준 API를 쓰고, 난수는 암호학적으로 안전한 난수 생성기(CSPRNG:Cryptographically Secure Pseudo-Random Number Generator)를 쓴다. 알고리즘 선택과 흔한 실수는 [Cryptography in Practice](../cryptography/cryptography-in-practice.md), 키의 수명주기는 [Key Management](../cryptography/key-management.md)에 있다.
- 파이프라인·빌드 환경의 비밀 정보는 CI/CD(Continuous Integration/Continuous Delivery) 파이프라인 보안을 다루는 [CI/CD Pipeline Security](cicd-pipeline-security.md)에서 다룬다.

### 3.6 메모리 안전

C·C++처럼 메모리를 직접 다루는 언어에서는 경계 밖 쓰기·읽기, 해제 후 사용(Use After Free), 정수 오버플로 같은 결함이 코드 실행으로 이어질 수 있다. 이 유형은 CWE Top 25에 꾸준히 오르는 결함이다.

| 대응 | 내용 |
|------|------|
| 메모리 안전 언어(Memory-Safe Language) | Rust, Go, Java, C#, Python, Swift처럼 경계 검사(Bounds Checking)·자동 메모리 관리를 제공하는 언어를 새 코드에 우선 적용 |
| 위험 구성요소 우선 전환 | 외부 입력을 파싱하는 코드, 네트워크에 노출된 코드처럼 위험이 큰 부분부터 단계적으로 전환 |
| 기존 C·C++ 코드 | 안전한 문자열·버퍼 함수, 경계 검사, 정적 분석(Static Analysis), Fuzzing, 런타임 검사 도구로 결함을 줄임 |
| 컴파일러·플랫폼 보호 | Stack Canary, 주소 공간 무작위화(ASLR:Address Space Layout Randomization), 실행 불가 스택(Non-executable Stack), 제어 흐름 무결성(CFI:Control-Flow Integrity) 같은 완화 기능을 켬 |
| 안전하지 않은 영역 관리 | 메모리 안전 언어의 `unsafe` 영역과 다른 언어 호출(FFI:Foreign Function Interface) 경계를 최소화하고 집중 리뷰 |

- 메모리 안전 언어도 언어마다 보장 범위가 다르고, 안전성 보장 밖의 코드·네이티브 라이브러리·FFI에서는 메모리 문제가 생길 수 있다. Injection, 인가 누락(Missing Authorization), 업무 논리 결함은 언어와 관계없이 생긴다.
- 컴파일러·플랫폼 보호 기능은 악용을 어렵게 하는 완화 기능이지 결함을 없애지는 않는다. 우회 사례도 알려져 있다.
- CISA·NSA 등은 제조사에 메모리 안전 로드맵을 수립·공개하라고 권고한다 → [Secure by Design 5.1 CISA 지침이 제시하는 Secure by Default 실천](../security-architecture/secure-by-design.md#51-cisa-지침이-제시하는-secure-by-default-실천).

### 3.7 동시성과 업무 논리

| 결함 | 예 | 대응 |
|------|----|------|
| 검사와 사용 사이의 경쟁(TOCTOU:Time-of-Check to Time-of-Use) | 잔액 확인 후 차감 사이에 동시 요청으로 중복 출금 | 확인과 변경을 하나의 원자적 연산(Atomic Operation)·트랜잭션으로, 데이터베이스 제약 조건 |
| 클라이언트 값 신뢰 | 요청에 담긴 가격·할인율·역할 값을 그대로 사용 | 서버에서 다시 계산하거나 서버 데이터에서 조회 |
| 객체 단위 인가 누락 | ID만 바꾸면 남의 데이터 접근 | 객체마다 소유자·권한 확인 → [Authorization Attacks](../access-control/authorization-attacks.md) |
| 절차 건너뛰기 | 결제 단계를 건너뛰고 완료 요청 | 서버에서 상태 전이(State Transition) 검증 |

- 이 유형은 자동 도구가 찾기 어려워 [Security Requirements 3.3 오용 사례](security-requirements.md#33-오용-사례)와 코드 리뷰로 다룬다.

### 3.8 코드 리뷰

| 리뷰 초점 | 확인할 것 |
|-----------|----------|
| 신뢰 경계 | 외부 입력이 들어오는 곳과 검증 위치 |
| 위험한 호출 | 질의·명령·파일·역직렬화·동적 코드 실행 호출과 인자 출처 |
| 인증·인가 | 새 엔드포인트의 인증·인가 검사, 객체 단위 확인 |
| 비밀 정보 | 코드·설정·테스트 데이터의 비밀, 로그 출력 |
| 오류 처리 | 보안 검사의 예외 처리, 응답에 노출되는 정보 |
| 의존성 | 새로 추가된 라이브러리와 그 이유 |

- 모든 변경을 같은 깊이로 보지 않는다. 인증·인가·암호·입력 파싱·외부 노출 API를 바꾸는 변경을 집중해서 본다.
- AI 코딩 도구가 만든 코드도 사람이 쓴 코드와 같은 기준으로 리뷰하고 검사한다. 그럴듯해 보이는 코드에 오래된 API나 검증 누락이 섞일 수 있다.
- AI 코딩 도구는 존재하지 않는 패키지 이름을 실제 라이브러리처럼 추천하기도 한다(Package Hallucination). 공격자가 그 이름으로 악성 패키지를 등록하는 공격을 Slopsquatting이라고 부른다. AI가 제안한 외부 패키지는 공식 저장소에서 실제 존재 여부, 배포자, 이력, 무결성을 확인한 뒤 쓴다 → [Software Supply Chain Security](software-supply-chain.md).

### 3.9 어디에 쓰이는가

| 영역 | Secure Coding 적용 |
|------|-------------------|
| Web·API | 준비된 질의, 자동 이스케이프 템플릿, 객체 단위 인가, 오류 응답 통일 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 클라우드 SDK(Software Development Kit)에 장기 키 하드코딩 금지, 메타데이터 주소로의 SSRF 차단, 함수 실행 역할의 최소 권한 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 프로토콜 메시지를 파싱하는 장비·NF(Network Function) 소프트웨어의 경계 검사와 Fuzzing, 메모리 안전 → [5G Security](../../5g-security/README.md) |
| AI | 모델 출력을 신뢰할 수 없는 입력으로 취급(질의·명령·HTML로 그대로 쓰지 않음), 도구 호출(Tool Calling) 인자 검증 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 문자열 연결로 SQL·명령 생성 | Injection으로 데이터 유출·명령 실행 | 준비된 질의, 인자 배열 실행, 셸 회피 |
| 클라이언트 측에서만 검증 | 요청 조작으로 검증 우회 | 서버 측 허용 목록 검증 |
| 금지 목록으로 입력 필터링 | 인코딩·대소문자 변형으로 우회 | 허용 목록, 정규화 후 검증, 매개변수화 |
| 출력 이스케이프 끄기·문맥 무시 | XSS | 자동 이스케이프, 문맥별 인코더, Sanitizer |
| 신뢰할 수 없는 데이터 역직렬화 | 원격 코드 실행(Remote Code Execution) | 데이터 전용 형식, 허용 타입 제한 |
| 상세 오류를 응답에 노출 | 내부 구조·버전 정보 유출 | 일반 메시지와 추적 ID, 상세는 로그 |
| 보안 검사 예외 시 허용 | 검사 우회 | 예외 시 거부 |
| 비밀 정보 하드코딩 | 저장소 유출 시 즉시 악용 | 비밀 관리 도구, 커밋 전 검사, 유출 시 폐기 |
| 로그에 토큰·비밀번호 기록 | 로그 접근자가 계정 탈취(Account Takeover) | 마스킹, 기록 금지 항목 정의 |
| 직접 만든 암호·난수 | 예측 가능한 토큰, 약한 암호화 | 검증된 라이브러리, CSPRNG |
| C·C++ 경계 검사 누락 | 메모리 손상(Memory Corruption), 코드 실행 | 메모리 안전 언어 우선, 정적 분석·Fuzzing |
| 확인과 변경을 따로 처리 | 경쟁 조건(Race Condition)으로 중복 사용 | 원자적 연산, 트랜잭션 |
| AI 생성 코드를 리뷰 없이 병합 | 검증 누락, 환각된 패키지 이름으로 악성 패키지 설치 | 같은 리뷰·검사 기준, 새 패키지의 실재·배포자 확인 |

점검 시 확인할 것: 조직의 Secure Coding 기준 문서와 언어별 적용, 질의·명령 생성 방식, 입력 검증 위치(서버 측)와 허용 목록 사용, 템플릿 자동 이스케이프 설정과 예외, 역직렬화 사용처, 오류 응답 형식, 로그 기록 금지 항목, 비밀 정보 저장 방식과 비밀 검사 도구, 메모리 안전 언어 사용 현황과 전환 계획, 코드 리뷰 기준과 고위험 변경 정의.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 CWE의 구조

CWE는 소프트웨어·하드웨어 결함 유형의 공통 목록이다. CVE(Common Vulnerabilities and Exposures)가 "특정 제품의 특정 취약점"이라면, CWE는 "그 취약점이 속한 결함 유형"이다.

| 구성 | 의미 |
|------|------|
| Weakness | 결함 유형 하나. 추상화 수준(Abstraction Level)에 따라 Pillar(가장 추상적), Class(언어·기술에 독립적), Base(탐지·예방 방법을 구체화할 수 있는 수준), Variant(특정 언어·기술에 특화)로 나뉜다. 모든 약점이 네 단계를 다 갖지는 않는다 |
| Category | 공통 특성으로 묶은 결함 모음 |
| View | 특정 관점·목적에 맞춰 CWE 항목을 모은 집합. 개발자 관점, 연구 관점 등이 있다 |

- Category와 View는 Weakness의 추상화 단계가 아니라 항목을 묶는 방식이다. Category 자체가 하나의 결함 유형을 뜻하지는 않는다.

- MITRE의 근본 원인 매핑(Root Cause Mapping) 지침은 결함을 정확히 설명하는 범위에서 Base·Variant 수준을 우선 쓰도록 권고한다. 구체성을 높이려고 맞지 않는 하위 항목을 억지로 고르지 않는다. 원인 유형이 정확해야 재발 방지 대책을 세울 수 있다.
- CWE Top 25는 공개된 CVE 기록의 근본 원인 CWE 매핑을 분석해, 각 CWE의 발생 빈도와 해당 취약점의 평균 심각도(CVSS:Common Vulnerability Scoring System)를 결합해 순위를 매긴다. 매핑을 검토·보정하는 과정도 포함한다. 순위는 해마다 바뀌므로 특정 판의 순위를 고정값처럼 인용하지 않는다.
- CVE 기록에 근본 원인 CWE를 정확히 적는 것은 [Secure by Design 3.4 제조사 책임과 투명성](../security-architecture/secure-by-design.md#34-제조사-책임과-투명성)의 투명성(Transparency) 요구와 연결된다.

### 5.2 코딩 기준과 CWE 대응

| 코딩 기준 | 관련 CWE |
|-----------|---------|
| 입력 검증 | CWE-20 Improper Input Validation |
| SQL 매개변수화 | CWE-89 SQL Injection |
| OS 명령 인자 분리 | CWE-78 OS Command Injection |
| 출력 인코딩 | CWE-79 Cross-site Scripting |
| 경로 정규화·기준 디렉터리 확인 | CWE-22 Path Traversal |
| 안전한 역직렬화 | CWE-502 Deserialization of Untrusted Data |
| 서버 측 요청 대상 제한 | CWE-918 Server-Side Request Forgery |
| 오류 응답에 내부 정보 미포함 | CWE-209 Generation of Error Message Containing Sensitive Information |
| 로그 주입 방지 | CWE-117 Improper Output Neutralization for Logs |
| 비밀 정보 하드코딩 금지 | CWE-798 Use of Hard-coded Credentials |
| 안전한 난수 | CWE-338 Use of Cryptographically Weak Pseudo-Random Number Generator |
| 경계 검사 | CWE-787 Out-of-bounds Write, CWE-125 Out-of-bounds Read |
| 해제 후 사용 방지 | CWE-416 Use After Free |
| 정수 범위 검사 | CWE-190 Integer Overflow or Wraparound |
| 원자적 처리 | CWE-367 Time-of-check Time-of-use Race Condition |
| 인가 검사 | CWE-862 Missing Authorization, CWE-863 Incorrect Authorization |
| 업로드 형식·위치 제한 | CWE-434 Unrestricted Upload of File with Dangerous Type |

- 위 이름은 CWE 항목 이름을 줄여 적은 것이다(예: CWE-89의 정식 이름은 "Improper Neutralization of Special Elements used in an SQL Command"). 정식 이름과 하위 항목은 CWE 목록에서 확인한다.
- CWE-862는 인가 검사가 아예 없는 경우, CWE-863은 검사는 있으나 판단이 잘못된 경우다. CWE-117은 로그에 쓰는 데이터의 무력화 문제, CWE-209는 오류 메시지의 정보 노출 문제로 서로 다르다.

### 5.3 언어별 기준

| 자료 | 내용 |
|------|------|
| SEI CERT Coding Standards | C, C++, Java 등 언어·플랫폼별 Secure Coding 표준 모음 |
| OWASP Cheat Sheet Series | 주제별(입력 검증, Injection 방지, 오류 처리, 로깅, 비밀 관리 등) 실무 지침 |
| OWASP Developer Guide | 개발자를 위한 보안 지침과 점검 항목. 예전 OWASP Secure Coding Practices Quick Reference Guide는 보관(Archived) 처리되었고 그 점검 항목이 이 가이드로 옮겨졌다 |
| SAFECode(Software Assurance Forum for Excellence in Code) 공개 가이드 | 소프트웨어·정보통신 기업들이 결성한 비영리 업계 단체가 정리한 안전한 개발 실천(설계·코딩·시험 등) 자료와 교육 자료. 국제표준이나 인증 기준이 아니라 업계 경험에 기반한 실천 가이드이며, *NIST SP 800-218* SSDF 같은 공식 프레임워크와 함께 쓸 수 있다 |
| MISRA(Motor Industry Software Reliability Association) C·C++ | C·C++ 기반 중요 시스템(Critical Systems)의 품질·안전성·보안성을 높이기 위한 코딩 지침. 자동차·산업용 임베디드 분야에서 널리 쓰이며, 보안만을 위한 전용 기준은 아니다 |

- 조직의 코딩 기준은 이 자료를 그대로 복사하기보다, 쓰는 언어·프레임워크에 맞춰 "이렇게 쓴다 / 이렇게 쓰지 않는다"와 승인된 라이브러리 목록으로 짧게 만든다. 길고 일반적인 기준은 읽히지 않는다.
- *NIST SP 800-218* SSDF의 PW 그룹에는 Secure Coding 실천을 따라 소스 코드를 작성하는 실천이 있다 → [SSDF & Maturity Models](ssdf-maturity-models.md).

## 관련 문서

- 이전: [Security Requirements](security-requirements.md)
- 다음: [Security Testing](security-testing.md)
- 암호 구현: [Cryptography in Practice](../cryptography/cryptography-in-practice.md)
- 인가 결함: [Authorization Attacks](../access-control/authorization-attacks.md)
- 메모리 안전 로드맵: [Secure by Design](../security-architecture/secure-by-design.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| MITRE CWE, CWE Top 25 Most Dangerous Software Weaknesses | 결함 유형과 구조, 반복되는 유형 |
| OWASP Cheat Sheet Series (Input Validation, XML External Entity Prevention, SQL Injection Prevention, OS Command Injection Defense, Cross Site Scripting Prevention, Error Handling, Logging, Secrets Management, Deserialization 등) | 코딩 기준 |
| OWASP Developer Guide | 개발자 점검 항목 |
| SEI CERT Coding Standards, MISRA C·C++ | 언어별 기준 |
| SAFECode 공개 가이드 | 업계 실천 가이드 |
| CISA·NSA 등, *The Case for Memory Safe Roadmaps* | 메모리 안전 전환, 완화 기법과 그 한계 |
| CISA·NSA, *Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development* | 메모리 안전 언어의 예 |
| "Package Hallucinations: How LLMs Can Invent Vulnerabilities" (USENIX Security) | AI 코딩 도구의 패키지 이름 환각 |
| *NIST SP 800-218* | Secure Coding 실천 |
