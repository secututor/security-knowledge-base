# Injection (주입 공격)

> 약어: MITRE=미국 비영리 연구기관(CWE·CAPEC 관리), IETF=인터넷 표준화 기구, RFC=IETF 표준 문서

## 1. 개요 (What)

주입 공격(Injection)은 **신뢰할 수 없는 입력이 질의·명령·표현식의 문법 구조에 영향을 주어, 데이터가 아니라 명령의 일부로 해석되게 만드는 공격**이다. 가장 흔한 원인은 외부 데이터를 질의·명령·템플릿 문자열에 이어 붙이는 코드다.
공격자는 특수 문자나 문법 조각을 넣어 해석기(데이터베이스, 셸, 디렉터리 서버, 템플릿 엔진)가 원래 의도와 다른 명령을 실행하게 한다.

```
의도한 질의:  SELECT * FROM users WHERE name = '홍길동'
입력:        ' OR '1'='1
실제 질의:    SELECT * FROM users WHERE name = '' OR '1'='1'
```

입력에 든 작은따옴표가 문자열을 닫고, 뒤의 `OR '1'='1'`이 조건문으로 해석되어 모든 행이 조회된다. 데이터 자리에 들어간 값이 **질의의 구조**를 바꾼 것이다.

OWASP(Open Worldwide Application Security Project) Top 10:2025에서는 A05 Injection에 해당하며, 이 범주에는 XSS(Cross-Site Scripting)도 포함된다. XSS는 해석기가 브라우저라는 점이 달라 [Cross-Site Scripting](cross-site-scripting.md)에서 따로 다룬다.
코드를 쓰는 쪽의 기준(어떤 API를 쓰고 무엇을 피할지)은 [Secure Coding 3.3 매개변수화와 안전한 API](../secure-development/secure-coding.md#33-매개변수화와-안전한-api)에 있다. 이 문서는 **공격이 어떻게 일어나고, 방어가 왜 그렇게 설계되는지**를 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 공통 구조 — 데이터와 명령이 한 통로로 섞인다

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph V["취약한 방식"]
        I1["외부 입력"] --- C1(["문자열 결합"]) --> Q1["질의 문자열<br>명령+데이터"]
        Q1 --> P1["해석기가<br>전체를 파싱"]
    end
    subgraph S["안전한 방식"]
        T2["질의 틀<br>명령만"] --> P2["해석기"]
        I2["외부 입력"] --- B2(["바인딩<br>데이터 통로"]) --> P2
    end
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class C1,B2 aux
```

텍스트 설명: 취약한 방식에서는 외부 입력을 질의 문자열에 이어 붙인 뒤, 해석기가 명령과 데이터가 섞인 문자열 전체를 파싱한다. 입력 안의 문법 조각도 명령으로 읽힌다.
안전한 방식에서는 명령만 담긴 질의 틀을 먼저 보내고, 입력은 바인딩이라는 별도 통로로 전달한다. 해석기는 입력을 처음부터 값으로만 다루므로 입력이 질의 구조를 바꿀 수 없다.

아래 세 조건은 주입이 왜 생기는지 설명하는 틀이다. 모든 주입 유형의 엄격한 필요충분조건은 아니며(NoSQL처럼 문자열 결합 없이 입력의 **타입**이 구조를 바꾸는 경우도 있다), 방어를 어디에 둘지 고를 때 쓴다.

| 조건 | 의미 | 깨는 방법 |
|------|------|----------|
| 해석기 | 문자열을 문법에 따라 해석해 실행하는 구성 요소 | 해석기를 쓰지 않는 API 사용 (셸 대신 라이브러리 함수) |
| 외부 데이터 | 공격자가 내용을 정할 수 있는 값 | 사용자 입력 대신 내부 ID·허용 목록(Allowlist)에서 선택 |
| 같은 통로 | 데이터가 명령과 한 문자열로 섞여 해석기에 전달 | 매개변수화로 통로 분리 |

### 2.2 공격 대상 — 해석기의 종류

| 해석기 | 주입 유형 | 공격자가 얻는 것 |
|--------|----------|----------------|
| 관계형 데이터베이스 | SQL(Structured Query Language) Injection | 데이터 조회·변경·삭제, 인증 우회, 경우에 따라 서버 파일 접근·명령 실행 |
| 문서형 데이터베이스 | NoSQL Injection | 조건 우회, 데이터 조회, 일부 엔진에서 서버 쪽 스크립트 실행 |
| 운영체제 셸 | OS(Operating System) Command Injection | 서버에서 임의 명령 실행 |
| 실행 파일의 인자 해석 | Argument Injection | 프로그램 옵션 조작 (파일 쓰기, 다른 명령 실행) |
| 디렉터리 서버 | LDAP(Lightweight Directory Access Protocol) Injection | 인증 우회, 사용자·조직 정보 조회 |
| 서버 쪽 템플릿 엔진 | SSTI(Server-Side Template Injection) | 템플릿 언어로 서버 객체 접근, 흔히 원격 코드 실행 |
| 그 밖의 해석기 | XPath, 표현식 언어(Expression Language), HTTP 헤더(CRLF:Carriage Return Line Feed), 로그 형식 | 질의 조작, 코드 실행, 응답 분할(HTTP Response Splitting), 가짜 로그 줄 |

### 2.3 왜 계속 생기는가

| 원인 | 설명 |
|------|------|
| 문자열 결합이 가장 쉬운 코드다 | `"... WHERE id = " + id`는 짧고 바로 동작한다. 안전한 방식이 한 줄 더 길 뿐인데도 시간 압박 속에서 결합을 쓴다 |
| 매개변수화할 수 없는 자리 | 테이블·열 이름, 정렬 방향(`ASC`·`DESC`), `IN` 목록 길이는 바인딩 변수로 넣을 수 없어 결합하게 된다 |
| 안전한 도구의 위험한 기능 | ORM(Object-Relational Mapping)의 원문 질의 기능, 저장 프로시저(Stored Procedure) 안의 동적 SQL, 템플릿 엔진에 사용자 문자열을 템플릿으로 넘기는 기능 |
| "내부 데이터는 안전하다"는 가정 | 데이터베이스에 저장된 값, 다른 서비스의 응답도 처음에는 외부에서 왔다 |
| 블랙리스트 필터 | 특정 문자·단어만 막는 필터는 인코딩·대소문자·주석·다른 문법으로 우회된다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 SQL Injection

결과를 얻는 방식에 따라 나눈다. OWASP WSTG(Web Security Testing Guide)는 In-band, Inferential(Blind), Out-of-band를 큰 분류로 두고, UNION·오류·참거짓·시간은 그 안의 세부 기법으로 설명한다.

| 방식 | 동작 | 단서 |
|------|------|------|
| In-band — UNION | 조작한 질의 결과가 화면에 나옴. `UNION SELECT`로 다른 테이블 내용을 붙여 가져오기 | 목록·검색 화면 |
| In-band — 오류 기반 | 데이터베이스 오류 메시지에 데이터가 섞여 나옴 | 상세 오류가 응답에 노출될 때 |
| Inferential(블라인드) — 참·거짓 | 결과는 안 보이지만 조건의 참·거짓에 따라 응답이 달라짐. 한 번에 한 비트씩 추측 | 로그인 성공·실패, 결과 있음·없음 |
| Inferential(블라인드) — 시간 | 조건이 참이면 일부러 응답을 늦추는 함수 실행 | 응답이 똑같아도 시간 차이로 판단 |
| Out-of-band(대역 외) | 데이터베이스가 외부 주소로 DNS(Domain Name System)·HTTP 요청을 보내게 해 데이터 전달 | 데이터베이스 서버의 외부 통신이 열려 있을 때 |

- **블라인드 방식은 화면에 아무것도 안 보여도 데이터를 빼낸다.** "오류가 안 보이니 안전하다"는 판단은 틀리다. 자동화 도구로 짧은 시간에 테이블 전체를 추출할 수 있다.
- 피해 범위는 **애플리케이션이 쓰는 데이터베이스 계정의 권한, DBMS(Database Management System)의 기능, 서버 설정, 네트워크 접근 가능성**에 따라 달라진다. 고권한 계정으로 연결했고 DBMS의 파일 접근·확장 기능이 열려 있다면 다른 데이터베이스 조회, 파일 읽기·쓰기, 운영체제 명령 실행까지 이어질 수 있다. 주입이 있다고 항상 명령 실행까지 가는 것은 아니다.

**2차 주입(Second-order Injection)** 은 입력이 들어오는 시점과 실행되는 시점이 다르다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 공격자
    participant W as 가입 기능
    participant D as DB
    participant J as 야간 정산 작업
    A->>W: 이름에 SQL 조각 입력
    W->>D: 바인딩으로 안전하게 저장
    Note over D: 값 그대로 저장됨
    J->>D: 저장된 이름 조회
    J->>D: 이름을 질의에 결합해 실행
    Note over J,D: 이때 주입 발생
```

텍스트 설명: 공격자가 가입할 때 이름에 SQL 조각을 넣는다. 가입 기능은 바인딩을 써서 값을 안전하게 저장하므로 이 시점에는 아무 일도 일어나지 않는다.
나중에 야간 정산 작업이 저장된 이름을 꺼내 다른 질의에 문자열로 결합하면, 그때 주입이 일어난다. 입력 지점만 점검하면 놓친다. 저장할 때 안전했다는 사실이 이후 사용까지 안전하게 만들지 않으므로, **질의를 실행하는 시점마다** 매개변수화한다.

### 3.2 NoSQL Injection

문서형 데이터베이스는 SQL 문자열 대신 **질의 객체**(JSON(JavaScript Object Notation) 형태)를 받는다. 문자열 결합이 없어도, 입력이 **연산자를 담은 객체**로 해석되면 조건이 바뀐다.

```
의도:   { "user": "kim", "password": "입력값" }
요청 본문: {"user": "kim", "password": {"$ne": null}}
결과:   { "user": "kim", "password": { "$ne": null } }  → "비밀번호가 null이 아니면" 일치
```

- 애플리케이션이 요청 본문의 JSON을 그대로 질의 조건에 넣으면, 문자열이어야 할 자리에 `$ne`(같지 않음)·`$gt`(보다 큼)·`$regex` 같은 연산자 객체가 들어온다.
- 일부 엔진은 질의 안에서 서버 쪽 JavaScript를 실행하는 연산자(MongoDB의 `$where` 등)를 제공한다. 여기에 입력이 들어가면 의도하지 않은 표현식이 서버에서 평가된다. MongoDB 공식 문서도 표준 연산자로 표현할 수 있는 조건에는 표준 연산자를 쓰도록 권한다.
- 방어의 핵심은 **질의 구조를 서버가 직접 만들고 클라이언트에게서는 값만 받는 것**이다. 요청 JSON을 그대로 질의 조건으로 쓰지 않는다.
  - 타입 검증: 문자열이어야 할 값이 문자열인지 확인한다. 스키마 검증 라이브러리를 쓰면 일관되게 적용된다.
  - 허용된 필드와 연산자만 쓴다. 사용자 입력 안의 `$` 시작 키 거부는 보조 수단이다.
  - `$where`·`$function`·`$expr`처럼 표현식을 평가하는 기능에 사용자가 영향을 주지 못하게 하고, 쓰지 않으면 서버 쪽 JavaScript 실행을 끈다.
  - 데이터베이스 계정 최소 권한(Least Privilege).

### 3.3 OS Command Injection과 Argument Injection

애플리케이션이 외부 프로그램을 **셸을 통해** 실행하면, 셸이 특수하게 해석하는 문자로 명령을 이어 붙일 수 있다.

```
의도:   ping -c 1 {입력}
입력:   8.8.8.8; cat /etc/passwd
실행:   ping -c 1 8.8.8.8; cat /etc/passwd
```

셸 메타문자의 의미는 셸 종류(Bash 등 POSIX 계열, Windows CMD, PowerShell)에 따라 다르다. 아래는 POSIX 계열의 대표 예다.

| 셸이 해석하는 문자 (예) | 효과 |
|------------------------|------|
| `;`, `&&`, `\|\|`, 줄바꿈 | 다음 명령 실행 |
| `\|` | 출력을 다른 명령으로 넘김 |
| `` `…` ``, `$(…)` | 명령 실행 결과를 그 자리에 치환 |
| `>`, `<` | 파일 쓰기·읽기 |

- 출력이 안 보여도 시간 지연(`sleep`)이나 외부 주소로의 요청으로 성공 여부를 확인하는 블라인드 방식이 있다.
- **셸을 거치지 않아도 인자 주입은 남는다.** 실행 파일과 인자를 따로 넘기더라도, 입력이 `-`나 `--`로 시작하면 프로그램이 그것을 옵션으로 해석할 수 있다. 일부 프로그램은 특정 옵션으로 파일을 쓰거나 다른 명령을 실행할 수 있어 그 자체로 위험하다. 지원하는 프로그램이면 옵션 끝을 표시하는 `--`를 넣고, 값의 형식을 허용 목록으로 검증한다. `--`를 지원하지 않는 프로그램도 있고, 옵션 해석을 끝내도 인자 자체의 위험한 의미(예: 접속할 주소, 쓸 파일)는 남으므로 프로그램별 인자 처리 규칙을 확인한다.
- 가장 확실한 방어는 **외부 명령 실행을 없애는 것**이다. 이미지 변환·압축·네트워크 확인처럼 흔한 작업은 대부분 언어 라이브러리로 할 수 있다.

### 3.4 LDAP Injection

LDAP 필터는 괄호와 논리 연산자로 이루어진 문자열이다.

```
의도:   (&(uid={입력})(userPassword={입력2}))
입력:   uid 자리에 *)(uid=*))(|(uid=*
결과:   필터 구조가 바뀌어 비밀번호 조건이 무력화될 수 있음
```

- `*`(와일드카드), `(`, `)`, `\`, NUL 문자가 필터 문법에 쓰인다(*RFC 4515*). 필터용 이스케이프 함수로 값을 처리하거나 필터를 구성하는 API를 쓴다. DN(Distinguished Name)의 이스케이프 규칙은 필터와 다르므로 섞어 쓰지 않는다.
- 디렉터리 서버로 로그인하는 시스템에서는 **안전하게 만든 필터로 사용자 DN을 찾은 뒤, 그 DN과 입력 비밀번호로 바인드(인증)를 시도**하는 방식이 흔히 쓰인다(모든 구현이 이 순서는 아니다). 필터 결과만으로 인증을 판단하지 않는다.
- Simple Bind에서 DN은 있는데 비밀번호가 빈 문자열이면 인증이 아니라 인증 없는 바인드(unauthenticated bind)로 처리될 수 있다(*RFC 4513*). 규격은 서버가 기본적으로 이를 거부하도록 권고하지만, 애플리케이션도 빈 비밀번호를 따로 거부한다.

### 3.5 SSTI — 서버 쪽 템플릿 주입

템플릿 엔진은 `{{ 변수 }}` 같은 문법으로 화면을 만든다. 안전한 사용은 **템플릿은 개발자가 정하고 사용자 입력은 변수 값으로만** 넘기는 것이다. 사용자 입력을 **템플릿 문자열 자체**로 넘기면, 입력 안의 템플릿 문법이 서버에서 실행된다.

| 사용 방식 | 결과 |
|----------|------|
| `render("안녕하세요 {{ name }}", name=입력)` | 안전. 입력은 값으로 출력된다 |
| `render("안녕하세요 " + 입력)` | 위험. 입력에 `{{ ... }}`가 있으면 템플릿 코드로 실행된다 |

- 점검자는 `{{7*7}}` 같은 식을 넣어 결과가 `49`로 나오는지로 존재를 확인하고, 엔진 종류를 추정한다.
- 영향은 엔진과 실행 환경에 따라 다르다. 단순한 표현식 계산에 그칠 수도 있고, 내부 객체·데이터·파일 접근, 함수 호출을 거쳐 일부 환경에서는 **원격 코드 실행**까지 이어진다. 템플릿 안에서 언어의 객체·클래스에 접근할 수 있는 엔진일수록 위험이 크다.
- 사용자가 템플릿을 직접 편집하는 기능(알림 문구, 메일 양식)이 필요하면, 로직 없는(logic-less) 템플릿이나 기능이 제한된 샌드박스 모드를 쓰고 그 한계를 시험한다. 샌드박스는 추가 방어 계층이며 우회된 사례가 있어 단독 방어로 믿지 않는다. 근본 방어는 신뢰할 수 없는 입력을 템플릿 소스에 결합하지 않는 것이다.
- 브라우저 쪽 템플릿 엔진이 사용자 입력을 표현식으로 해석하는 경우는 CSTI(Client-Side Template Injection)라 한다. XSS와 완전히 같은 취약점(Vulnerability)은 아니지만 브라우저에서 실행되어 XSS로 이어질 수 있고, OWASP WSTG도 별도 시험 항목으로 다룬다.

### 3.6 그 밖의 주입

| 유형 | 원리 | 방어 |
|------|------|------|
| CRLF·헤더 주입 | 응답 헤더 값에 줄바꿈 문자(CR·LF)가 들어가 새 헤더나 본문을 만든다(HTTP Response Splitting) | 헤더 값의 줄바꿈 거부. 현대 프레임워크·HTTP 라이브러리는 일반적으로 이를 제한하지만, 사용자 정의 헤더 처리·오래된 구성 요소·직접 만든 HTTP 처리에는 남을 수 있다 |
| 로그 주입(Log Injection) | 로그에 줄바꿈을 넣어 가짜 로그 줄을 만든다 | 구조화 로그, 줄바꿈 정제 → [Secure Coding 3.4 오류 처리와 로깅](../secure-development/secure-coding.md#34-오류-처리와-로깅) |
| XPath 주입 | XML(Extensible Markup Language) 문서 질의 문자열 조작 | 매개변수화된 XPath 질의 API |
| 표현식 언어 주입 | 프레임워크의 표현식 평가 기능에 입력이 들어가 코드 실행 | 사용자 입력을 표현식으로 평가하지 않음 |
| 이메일 헤더 주입 | 메일 헤더에 줄바꿈을 넣어 수신자 추가 | 메일 라이브러리의 헤더 API 사용 |
| 스프레드시트 수식 주입 (CSV Injection) | 내보낸 CSV(Comma-Separated Values)를 스프레드시트 프로그램에서 열 때 셀이 수식으로 해석된다. 대표 시작 문자는 `=`·`+`·`-`·`@` | 시작 문자 외에 탭·CR·LF, 셀 구분자·따옴표 처리까지 고려해 셀 값을 처리. 첫 글자만 보면 구분자로 새 셀을 만들어 우회된다 |

- LLM(Large Language Model)의 프롬프트 인젝션(OWASP LLM Top 10 2026 기준 LLM01:2026 Prompt Injection)도 "데이터가 지시로 해석된다"는 점에서 구조가 비슷하다. 다만 LLM은 지시와 데이터를 같은 토큰 흐름으로 처리해, 매개변수화처럼 둘을 구조적으로 확실히 분리하는 방법이 없다. 방어 수단이 없다는 뜻은 아니며 신뢰 경계(Trust Boundary) 설계, 도구 권한 최소화, 민감 작업의 사용자 승인, 출력 검증을 겹쳐 쓴다 → [Prompt Injection](../../ai-security/llm-security/prompt-injection.md)

## 4. 영향 (Impact)

| 관점 | 영향 |
|------|------|
| 기밀성(Confidentiality) | 데이터베이스 전체 추출, 비밀번호 해시·개인정보·결제 정보 유출, 서버 파일 읽기 |
| 무결성(Integrity) | 데이터 변조·삭제, 관리자 계정 생성, 웹 페이지 변조, 악성 코드 설치 |
| 가용성(Availability) | 테이블 삭제, 무거운 질의로 데이터베이스 과부하, 서버 명령으로 서비스 중단 |
| 인증·권한 | 로그인 우회, 다른 사용자로 위장, 서버 권한 획득 후 내부망 확산 |
| 법·규제 | 대량 개인정보 유출 신고 의무, 결제 정보 보호 기준 위반 |

- 명령 주입은 서버에서 명령을 실행하므로 **서버 장악**으로 이어지기 쉽다. SQL 주입·NoSQL 주입·SSTI의 영향은 엔진, 실행 환경, 계정 권한, 설정에 따라 데이터 노출부터 서버 장악까지 폭이 넓다.
- 인터넷에 공개된 애플리케이션의 결함을 이용해 처음 들어오는 것은 MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge)의 Exploit Public-Facing Application(T1190) 기법에 해당한다. 모든 주입 공격이 이 기법인 것은 아니며, 공격자가 실제로 인터넷 공개 애플리케이션의 결함으로 초기 접근을 얻은 경우를 말한다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

방어는 **통로 분리 → 입력 제한 → 피해 제한** 순서로 겹친다.

| 계층 | 통제 | 설명 |
|------|------|------|
| 통로 분리 (1차) | 매개변수화된 질의, 안전한 API | 데이터가 명령 구조를 바꿀 수 없게 한다. 이것이 근본 방어다 |
| 통로 분리 | 해석기 자체를 피함 | 셸 대신 라이브러리 함수, 사용자 문자열을 템플릿·표현식으로 평가하지 않음 |
| 입력 제한 | 허용 목록 | 테이블·열 이름, 정렬 방향처럼 바인딩할 수 없는 자리는 미리 정한 값 중에서 고른다 |
| 입력 제한 | 타입·형식 검증 | 숫자는 숫자로, 문자열은 문자열로. NoSQL에서는 연산자 객체 거부 |
| 입력 제한 | 해석기별 이스케이프 | 매개변수화가 불가능할 때의 차선책. 해석기와 문맥에 맞는 라이브러리 함수를 쓴다(직접 만든 치환은 피한다) |
| 피해 제한 | 최소 권한 연결 계정 | 애플리케이션 DB(Database) 계정에 필요한 테이블·작업 권한만. 관리자·스키마 변경 권한 금지 → [Least Privilege](../access-control/least-privilege.md) |
| 피해 제한 | 실행 환경 제한 | 애플리케이션 프로세스를 낮은 권한 계정·컨테이너로 실행, 데이터베이스 서버의 외부 통신 차단 |
| 피해 제한 | 오류 메시지 일반화 | 데이터베이스 오류를 응답에 노출하지 않는다 |
| 보조 | WAF(Web Application Firewall) | 알려진 패턴을 걸러 시간을 번다. 우회 기법이 많아 코드 수정을 대신하지 않는다 |

- **입력 검증(Input Validation)만으로는 주입을 막을 수 없다.** 정상 이름에도 작은따옴표가 들어간다(`O'Brien`). 검증은 통로 분리 위에 더하는 방어다.
- **저장 프로시저는 자동으로 안전하지 않다.** 프로시저 안에서 입력을 결합해 동적 SQL을 만들면 그대로 주입된다.
- **ORM을 써도** 원문 질의 기능·문자열 조건에 입력을 결합하면 주입된다. ORM 사용 여부가 아니라 결합 여부를 본다.

### 5.2 탐지

| 신호 | 의미 |
|------|------|
| 요청 파라미터에 질의 문법 조각(`'`, `--`, `UNION`, `SLEEP`)이나 셸 문자 반복 | 주입 시도·자동화 도구 |
| 데이터베이스 문법 오류의 급증 | 주입 지점 탐색 |
| 같은 엔드포인트의 응답 시간이 특정 파라미터 값에서만 길어짐 | 시간 기반 블라인드 시도 |
| 애플리케이션 DB 계정의 평소 없는 질의(시스템 테이블 조회, 대량 조회) | 주입 성공 후 데이터 수집 |
| 웹 서버 프로세스가 셸·네트워크 도구를 실행 | 명령 주입·SSTI 성공 |
| 데이터베이스·웹 서버에서 외부로 나가는 DNS·HTTP 요청 | 대역 외 데이터 유출 |

- 시도는 흔하고 대부분 실패한다. 실패한 시도보다 **성공의 신호**(평소 없는 질의, 프로세스 실행, 외부 통신)에 경보 우선순위를 둔다 → [Threat Detection](../security-operations/threat-detection.md)

### 5.3 시험

| 방법 | 내용 |
|------|------|
| 정적 분석(Static Analysis) | 외부 입력이 질의·명령 함수에 결합되는 흐름(Taint 분석)을 찾는다. 2차 주입처럼 저장소를 거치는 흐름은 놓칠 수 있다 |
| 동적 분석(Dynamic Analysis) | 파라미터마다 주입 문자열을 넣고 응답·시간·오류 차이를 본다. 인증이 필요한 화면, JSON 본문, 헤더까지 포함해야 한다 |
| 수동 점검 | 바인딩할 수 없는 자리(정렬·열 이름), 저장 후 다른 기능에서 쓰이는 값, 배치 작업, 내보내기 기능 |
| 코드 리뷰 | 문자열 결합으로 만든 질의·명령, 원문 질의 기능, 셸 실행 옵션, 템플릿 문자열 생성 |

- 자동화 도구는 공격 문자열을 대량으로 보내 데이터를 바꾸거나 지울 수 있다. 운영 환경에서는 허가된 범위·시간에만, 가능하면 시험 환경에서 실행한다 → [Security Testing](../secure-development/security-testing.md)

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 이 문서의 유형 | CWE | CAPEC |
|----------------|-----|-------|
| 주입 전체 (상위 개념) | CWE-74 (Improper Neutralization of Special Elements in Output Used by a Downstream Component) | — |
| SQL Injection | CWE-89 | CAPEC-66 |
| NoSQL Injection | CWE-943 (데이터 질의 논리의 특수 요소 무력화 실패) | CAPEC-676 |
| OS Command Injection | CWE-78 | CAPEC-88 |
| Argument Injection | CWE-88 | 관련 패턴: CAPEC-137 Parameter Injection |
| LDAP Injection | CWE-90 | CAPEC-136 |
| SSTI | CWE-1336 (템플릿 엔진에서 쓰이는 특수 요소 무력화 실패) | — |
| 표현식 언어 주입 | CWE-917 | — |
| XPath 주입 | CWE-643 | CAPEC-83 |
| CRLF 주입 | CWE-93 | — |
| 스프레드시트 수식 주입 | CWE-1236 | — |

- CWE-74는 Class 수준의 상위 개념이며, CWE는 이를 실제 취약점 매핑에 쓰지 않도록(Discouraged) 표시한다. 개념 설명에만 쓰고 개별 취약점에는 더 구체적인 하위 항목을 쓴다.
- CWE-1336(템플릿 엔진)과 CWE-917(표현식 언어)은 비슷하지만 별개의 항목이다.
- CWE와 CAPEC은 1:1 대응 구조가 아니다. "관련 패턴"은 공식 직접 관계로 단정하지 않는다는 뜻이고, "—"는 이 표에서 직접 대응을 지정하지 않았다는 뜻이며 관련 항목이 없다는 뜻은 아니다.

### 6.2 매개변수화의 한계와 보완

| 자리 | 바인딩 가능 여부 | 보완 |
|------|:---:|------|
| `WHERE` 조건 값 | 가능 | 바인딩 |
| `LIKE` 패턴 값 | 가능 | 바인딩하되 `%`·`_` 와일드카드를 이스케이프하지 않으면 의도보다 넓게 일치한다 (주입은 아니지만 대량 조회·성능 문제) |
| `IN (…)` 목록 | 개수만큼 자리 표시자 생성 | 자리 표시자를 입력 개수만큼 만들고 값은 각각 바인딩. 개수 상한 |
| 테이블·열 이름 | 불가 | 허용 목록에서 선택 |
| `ORDER BY` 방향·열 | 불가 | 허용 목록 (`ASC`·`DESC`, 정해진 열) |
| `LIMIT`·`OFFSET` | 데이터베이스마다 다름 | 정수 변환 후 범위 확인 |

### 6.3 블라인드 SQL 주입의 추출 속도

- 참·거짓 방식은 요청 한 번에 한 비트를 얻는다. 문자 하나를 이진 탐색으로 맞히는 데 드는 요청 수는 후보 문자 수 M에 대해 대략 log₂M을 올림한 값이다(숫자 10개면 4회, 영문 대소문자·숫자 62개면 6회, 256개 값이면 8회). 실제로는 응답 잡음·재시도 때문에 더 든다. 수만 행도 자동화 도구로 수 시간 안에 추출될 수 있어, **요청 속도 제한은 추출을 늦출 뿐 막지 못한다.**
- 시간 방식은 네트워크 지연의 잡음을 피하려고 같은 조건을 반복하므로 더 느리지만, 응답 내용이 전혀 달라지지 않는 곳에서도 동작한다.

### 6.4 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 데이터 접근 방식 | 질의 생성 공통 계층, 원문 질의 사용처 목록 | 문자열 결합 질의가 기능마다 흩어져 있음 |
| DB 연결 계정 | 계정별 권한 목록 | 애플리케이션이 관리자·스키마 소유자 계정으로 연결 |
| 외부 명령 | 외부 프로그램 실행 지점 목록, 실행 방식 | 셸 실행 옵션 사용, 입력을 명령 문자열에 결합 |
| 템플릿 | 템플릿 문자열을 동적으로 만드는 코드, 사용자 편집 템플릿 기능 | 사용자 입력이 템플릿 문자열로 전달 |
| 오류 처리 | 운영 환경 오류 응답 | DB 오류 메시지 노출 |
| 탐지 | DB 질의 감사 기록(Audit Log), 웹 서버 프로세스 실행 감시 | 성공 신호를 볼 로그가 없음 |

## 관련 문서

- 이전: [Browser Security Model](browser-security-model.md)
- 다음: [Cross-Site Scripting](cross-site-scripting.md)
- 코딩 기준: [Secure Coding 3.3 매개변수화와 안전한 API](../secure-development/secure-coding.md#33-매개변수화와-안전한-api)
- 시험 기법: [Security Testing](../secure-development/security-testing.md)
- 연결 계정 권한: [Least Privilege](../access-control/least-privilege.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10:2025 | A05:2025 Injection 범주 |
| OWASP SQL Injection Prevention Cheat Sheet, Query Parameterization Cheat Sheet | 매개변수화, 허용 목록, 저장 프로시저·이스케이프의 위치 |
| OWASP OS Command Injection Defense Cheat Sheet, LDAP Injection Prevention Cheat Sheet | 명령·인자 주입, LDAP 필터 이스케이프 |
| OWASP WSTG | 주입 시험 방법 |
| MITRE CWE, MITRE CAPEC | 주입 결함 유형과 공격 패턴 분류 |
| MITRE ATT&CK Enterprise | Exploit Public-Facing Application |

- 그 외 내용은 주입 공격의 일반 원리와 점검 경험을 재구성한 해설이다.
