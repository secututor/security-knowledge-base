# File & Parser Attacks (파일·파서 공격)

> 약어: MITRE=미국 비영리 연구기관(CWE·CAPEC 관리)

## 1. 개요 (What)

파일·파서 공격은 **애플리케이션이 외부에서 받은 파일·경로·문서·직렬화 데이터를 해석할 때, 그 형식과 구조를 믿고 처리하다가 공격자가 원하는 동작을 하게 되는 공격**이다.
[Injection](injection.md)이 문자열이 명령으로 해석되는 문제라면, 이 문서의 공격은 **파일 이름, 파일 형식, 문서 구조, 객체 구조, 메시지 경계**가 해석되는 방식을 노린다.

| 공격 | 무엇을 믿다가 | 결과 |
|------|-------------|------|
| 위험한 파일 업로드 | 파일 이름·확장자·`Content-Type` | 서버에서 코드 실행, 같은 Origin에서 스크립트 실행, 악성 파일 배포 |
| 경로 조작 (Path Traversal) | 입력으로 만든 파일 경로 | 허용 디렉터리 밖 파일 읽기·쓰기 |
| XXE(XML External Entity) | XML(Extensible Markup Language) 문서 안의 엔티티 선언 | 서버 파일 읽기, 서버 측 요청 위조(SSRF:Server-Side Request Forgery), 자원 고갈 |
| 안전하지 않은 역직렬화(Deserialization) | 직렬화된 데이터가 만들 객체의 종류와 구조 | 원격 코드 실행, 객체 조작, 자원 고갈 |
| 구성 요소 간 해석 차이 | 프록시와 서버가 같은 요청을 같게 해석한다는 가정 | 경계 통제 우회, 다른 사용자 요청 오염 |

OWASP(Open Worldwide Application Security Project) Top 10:2025에서 경로 조작은 A01 Broken Access Control, 안전하지 않은 역직렬화는 A08 Software or Data Integrity Failures에 포함된다. 그 밖의 유형은 원인이 된 CWE(Common Weakness Enumeration)에 따라 범주가 정해진다 → [6.1 분류 대응표](#61-분류-대응표)
코드 작성 기준은 [Secure Coding 3.3 매개변수화와 안전한 API](../secure-development/secure-coding.md#33-매개변수화와-안전한-api)의 파일 경로·역직렬화 행에 있다. 이 문서는 **공격 경로와 방어 구조**를 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 공격 대상

| 대상 | 흔한 기능 |
|------|----------|
| 파일 업로드 처리 | 프로필 사진, 첨부 파일, 문서 가져오기, 압축 파일 업로드 |
| 파일을 경로로 여는 기능 | 다운로드(`?file=report.pdf`), 템플릿·언어 파일 선택, 로그 보기 |
| XML 파서 | SOAP(Simple Object Access Protocol)·XML API, SAML(Security Assertion Markup Language) 메시지, SVG(Scalable Vector Graphics) 이미지, 오피스 문서(내부가 XML인 압축 파일), 피드 |
| 역직렬화 | 세션·캐시·메시지 큐에 저장한 객체, 쿠키·숨은 필드에 담은 상태, 원격 호출 프로토콜 |
| 경계 구성 요소와 서버 | CDN(Content Delivery Network)·WAF(Web Application Firewall)·리버스 프록시·API(Application Programming Interface) 게이트웨이와 애플리케이션 서버 사이 |

### 2.2 왜 가능한가

| 원인 | 설명 |
|------|------|
| 보내는 쪽이 정한 메타데이터를 믿음 | 파일 이름·확장자·`Content-Type`은 모두 업로드하는 쪽이 정한다 |
| 형식이 실행 능력을 가짐 | SVG·HTML(Hypertext Markup Language)은 스크립트를, XML은 외부 자원 참조를, 언어 고유 직렬화 형식은 객체 생성과 메서드 호출을 담을 수 있다 |
| 편리한 기본값 | 오래된 XML 파서는 외부 엔티티를 기본으로 처리하고, 일부 직렬화 라이브러리는 데이터에 적힌 타입대로 객체를 만든다 |
| 경로·URL 표현이 여러 가지 | `../`, 인코딩한 `%2e%2e%2f`, 운영체제별 구분자, 심볼릭 링크(Symbolic Link)로 같은 위치를 다르게 표현한다 |
| 구성 요소마다 다른 해석 | 같은 요청·경로·문서를 프록시, 프레임워크, 라이브러리가 서로 다르게 읽는다. 검사한 것과 실행되는 것이 달라진다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 위험한 파일 업로드

업로드된 파일이 위험해지는 경로는 셋이다.

| 경로 | 예 | 결과 |
|------|-----|------|
| 서버가 실행 | 웹 루트에 저장된 서버 스크립트 파일(`.php` 등)을 웹 서버가 실행, 디렉터리별 서버 설정 파일 덮어쓰기(Apache에서 그 디렉터리의 `.htaccess` 적용이 허용된 경우 등) | 원격 코드 실행(웹 셸) |
| 브라우저가 실행 | 서비스와 같은 Origin에서 HTML·SVG 같은 활성 콘텐츠로 제공됨 | 같은 Origin의 XSS(Cross-Site Scripting) |
| 처리 과정이 해석 | 이미지 변환·문서 미리보기·압축 해제·악성 코드 검사 도구가 파일을 파싱 | 파서 취약점(Vulnerability) 악용, 압축 폭탄, 경로 조작 |

우회 기법:

| 기법 | 내용 |
|------|------|
| 확장자 변형 | `shell.php.jpg`처럼 이중 확장자, `.PhP`처럼 대소문자, 서버가 실행하는 다른 확장자 |
| `Content-Type` 위조 | 요청의 `Content-Type: image/png`는 업로드하는 쪽이 정한 값이다 |
| 매직 바이트(Magic Bytes) 위장 | 파일 앞부분만 이미지 형식으로 맞추고 뒤에 스크립트를 붙인다. 앞부분 검사만으로는 막지 못한다 |
| 다중 해석 파일 (Polyglot) | 이미지로도 스크립트로도 유효한 파일 |
| 압축 파일 | 항목 이름에 `../`를 넣어 해제 시 디렉터리 밖에 쓰기(Zip Slip), 작은 파일이 엄청난 크기로 풀리는 압축 폭탄 |

### 3.2 경로 조작 (Path Traversal)

```
의도:   /var/app/files/ + 입력  →  /var/app/files/report.pdf
입력:   ../../../etc/passwd
결과:   /var/app/files/../../../etc/passwd  →  /etc/passwd
```

| 변형 | 내용 |
|------|------|
| 상대 경로 | `../`, Windows의 `..\` |
| 인코딩 | `%2e%2e%2f`, 이중 인코딩(`%252e`), 유니코드 변형. 검사 후 디코딩하면 우회된다 |
| 절대 경로 | 입력이 `/etc/passwd`이면 일부 경로 결합 함수가 기준 디렉터리를 버린다 |
| 필터 우회 | `../`를 한 번만 지우는 필터는 `....//`가 지워진 뒤 `../`가 되어 우회된다 |
| 심볼릭 링크 | 허용 디렉터리 안의 링크가 밖을 가리킨다 |

- 읽기뿐 아니라 **쓰기**에도 생긴다. 업로드·압축 해제·내보내기에서 경로를 조작하면 설정 파일이나 실행 파일을 덮어쓸 수 있다.
- 사용자 입력이 PHP `include`·`require`나 비슷한 파일 로딩 기능(템플릿 로더 등)에 들어가면 로컬·원격 파일 포함(LFI:Local File Inclusion·RFI:Remote File Inclusion)이 된다. 포함되는 파일의 위치와 내용에 따라 정보 노출이나 서버 쪽 코드 실행으로 이어진다. RFI는 PHP 설정(`allow_url_include` 등)에 좌우되고, LFI도 로그·업로드 파일처럼 공격자가 내용을 정한 파일을 포함하면 코드 실행이 될 수 있다.

### 3.3 XXE — XML 외부 엔티티

XML은 문서 안의 DTD(Document Type Definition)에서 엔티티를 선언할 수 있다. 외부 엔티티는 지정한 파일이나 URL의 내용을 가져와 그 자리에 넣는다. 파서가 외부 엔티티를 처리하도록 설정되어 있으면, 공격자는 업로드하거나 보낸 XML 문서에 "서버의 특정 파일 내용을 가져오라"는 엔티티를 선언하고 본문에서 참조한다.

| 결과 | 동작 |
|------|------|
| 서버 파일 읽기 | 엔티티가 서버의 로컬 파일을 가리키고, 그 내용이 응답·오류 메시지에 나온다 |
| SSRF | 엔티티가 내부 URL을 가리켜, 파서가 서버 대신 내부로 요청한다 → [Request Forgery 3.2 SSRF 시나리오](request-forgery.md#32-ssrf-시나리오) |
| Blind XXE | 결과가 안 보이면 외부 DTD를 불러오게 해 파일 내용을 공격자 서버로 보내는 방식(대역 외)을 쓴다 |
| 자원 고갈 | 엔티티가 다른 엔티티를 여러 번 참조하도록 중첩해 작은 문서가 메모리를 폭발적으로 차지한다(Billion Laughs, 엔티티 확장 공격). 내부 엔티티만으로도 생기므로 외부 엔티티를 막아도 따로 방어해야 한다 |

- **XML을 직접 받지 않아도 대상이 된다.** SVG 이미지, 오피스 문서(압축을 풀면 XML), SAML 메시지, SOAP 요청, 일부 설정 파일 가져오기 기능이 내부에서 XML 파서를 쓴다. 취약 여부는 XML 입력 기능이 노출됐는지가 아니라 **처리 과정에서 신뢰할 수 없는 XML을 파싱하는지와 그 파서의 설정**으로 정해진다.
- 일부 언어·라이브러리는 최신 버전에서 외부 엔티티를 기본으로 처리하지 않지만, 버전과 설정에 따라 다르다. 기본값에 기대지 않고 명시적으로 끈다.

### 3.4 안전하지 않은 역직렬화

직렬화는 메모리의 객체를 저장·전송할 수 있는 바이트로 바꾸는 것이고, 역직렬화는 그 반대다. **언어 고유의 객체 직렬화 형식**은 데이터 안에 "어떤 클래스의 객체를 만들지"까지 담는다. 공격자가 그 데이터를 만들 수 있으면 애플리케이션이 원하지 않는 객체를 만들게 할 수 있다. 모든 형식이 클래스 이름을 그대로 담는 것은 아니다. 핵심은 **신뢰할 수 없는 입력으로 객체를 복원하는 동안 생성자·역직렬화 콜백·속성 복원 메서드 같은 코드가 실행된다**는 점이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["공격자가 만든<br>직렬화 데이터"] --> D["역직렬화"]
    D --- C(["데이터에 적힌<br>클래스로 객체 생성"]) --> G["라이브러리 안의<br>기존 클래스들"]
    G --- M(["생성·소멸 시<br>자동 호출 메서드 연쇄"]) --> R["파일 쓰기·명령 실행"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class C,M aux
```

텍스트 설명: 공격자가 만든 직렬화 데이터를 애플리케이션이 역직렬화하면, 데이터에 적힌 클래스대로 객체가 만들어진다. 공격자는 애플리케이션이 이미 가진 라이브러리 클래스들을 골라 조합한다.
객체를 복원하는 과정에서 자동으로 불리는 콜백·메서드(Java `readObject`, Python `__reduce__` 등)들이 차례로 이어지며(Gadget Chain), 마지막에 파일 쓰기나 명령 실행 같은 위험한 동작에 닿는다. 공격자가 새 코드를 보내는 것이 아니라 **이미 있는 코드를 조합**한다는 점이 핵심이다.

| 위험 지점 | 예 |
|----------|-----|
| 언어 고유 직렬화 형식 | Java 객체 직렬화, Python `pickle`, PHP `unserialize`, Ruby `Marshal`, .NET의 `BinaryFormatter` 계열 |
| 타입 정보를 따르는 범용 형식 | JSON(JavaScript Object Notation)·YAML(YAML Ain't Markup Language)·XML 라이브러리 중 데이터에 적힌 타입으로 객체를 만드는 다형성 처리 기능, YAML의 안전하지 않은 로드 함수 |
| 데이터가 숨어 있는 곳 | 쿠키, 숨은 필드, 캐시·세션 저장소, 메시지 큐, 원격 호출 프로토콜. Base64 등으로 인코딩되어 직렬화 데이터인지 눈에 잘 안 띈다 |

- 역직렬화 공격은 **역직렬화가 끝난 뒤의 검증으로는 막지 못한다.** 위험한 동작은 객체 복원·콜백 실행 도중에 일어나고, 이미 일어난 부작용은 되돌릴 수 없다.
- 서명·HMAC(Hash-based Message Authentication Code)은 데이터가 변조되지 않았다는 **무결성**을 보완할 뿐, 역직렬화가 **안전한지**를 보장하지 않는다. 키가 안전하고 역직렬화 **전에** 검증해 실패하면 즉시 거부할 때만 효과가 있다. 키가 유출·하드코딩되었거나 서명하는 쪽이 침해되면 악성 데이터도 유효한 서명을 갖는다. 서명을 쓰더라도 역직렬화 가능한 타입 최소화와 크기·깊이 제한을 함께 둔다.

### 3.5 구성 요소 간 해석 차이

요청이 여러 구성 요소를 지날 때 각자가 같은 바이트를 다르게 해석하면, **검사한 것과 실행되는 것이 달라진다.** 경계 통제는 앞의 구성 요소가, 실제 처리는 뒤의 구성 요소가 하기 때문이다.

| 유형 | 내용 |
|------|------|
| HTTP Request Smuggling | 프런트엔드와 백엔드가 HTTP/1.1 본문 길이를 `Content-Length`와 `Transfer-Encoding` 중 무엇으로 판단하는지 다르면 요청 경계가 어긋난다. 한 요청 끝에 숨긴 요청이 다음 사용자의 요청 앞에 붙는다. HTTP/2를 받아 HTTP/1.1로 바꿔 전달하는 구간(다운그레이드), 평문 HTTP/2 업그레이드(h2c) 처리에서도 생길 수 있다 |
| 경로 정규화 차이 | 프록시는 `/admin`을 막지만 백엔드가 `/admin/`(후행 슬래시), `/ADMIN`(대소문자), `/%61dmin`(디코딩 시점), `/public/..;/admin`(일부 Java 웹 서버가 `;`를 경로 매개변수로 해석)을 `/admin`으로 처리할 수 있다. 어떤 변형이 통하는지는 서버·프레임워크·라우터 설정마다 다르다 |
| URL·호스트 해석 차이 | 검증 라이브러리와 요청 라이브러리가 같은 URL의 호스트를 다르게 읽는다 → [Request Forgery 3.2 SSRF 시나리오](request-forgery.md#32-ssrf-시나리오) |
| 중복 키·파라미터 | 같은 이름의 JSON 키나 쿼리 파라미터가 두 번 오면 라이브러리마다 첫 값·마지막 값·배열을 쓴다. 검사 계층은 첫 값을, 처리 계층은 마지막 값을 보게 만든다 |
| 문자 정규화 | 유니코드 정규화·대소문자 변환을 한쪽만 해서, 검사할 때는 다른 문자열이 처리할 때 같은 문자열이 된다 |

- 이 유형은 개별 구성 요소에는 결함이 없어 보이는 경우가 많다. **조합**이 결함이다. 구성 요소를 바꾸거나 추가할 때 다시 점검한다.

## 4. 영향 (Impact)

| 관점 | 영향 |
|------|------|
| 기밀성(Confidentiality) | 서버 설정·소스 코드·비밀키 파일 읽기(경로 조작·XXE), 다른 사용자의 응답 가로채기(Request Smuggling) |
| 무결성 | 설정·실행 파일 덮어쓰기(경로 조작·Zip Slip), 웹 셸 설치(업로드), 객체 상태 조작(역직렬화) |
| 가용성(Availability) | 압축 폭탄·엔티티 확장으로 메모리·디스크 고갈, 큰 파일 반복 업로드 |
| 서버 장악 | 업로드한 스크립트 실행, 역직렬화 Gadget Chain, 파일 포함으로 원격 코드 실행 |
| 경계 우회 | 해석 차이로 WAF·게이트웨이의 접근 통제를 지나 관리 기능 접근 |

- 영향은 애플리케이션 프로세스의 권한과 실행 환경에 따라 달라진다. 낮은 권한 계정·읽기 전용 파일 시스템·컨테이너 격리는 같은 결함의 피해를 줄인다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 대상 | 통제 | 설명 |
|------|------|------|
| 업로드 | 허용 확장자 목록 | 업무에 필요한 확장자만. 디코딩·대소문자 정규화 후 확인하고, 마지막 확장자만 볼지 이중·다중 확장자를 거부할지 정책을 명확히 한다 |
| 업로드 | 내용 확인 | `Content-Type` 헤더를 믿지 않는다. 파일 형식을 라이브러리로 확인한다(파일 서명 확인은 확장자·형식 검사와 함께 쓰는 보조 검증). 이미지는 다시 인코딩(재생성)해 숨은 내용·메타데이터를 줄인다. 재인코딩은 완전한 안전을 보장하지 않고 이미지 파서 자체가 공격 표면(Attack Surface)이므로 최신 라이브러리·허용 형식·크기 제한·격리를 함께 쓴다 |
| 업로드 | 저장 이름 | 서버가 만든 이름(무작위 ID)으로 저장하고, 원래 이름은 표시용 메타데이터로만 보관 |
| 업로드 | 저장 위치 | 웹 루트 밖이나 객체 저장소에 저장하고 실행 권한을 주지 않는다 |
| 업로드 | 제공 방식 | 가장 좋은 격리는 서비스와 다른 등록 가능 도메인(별도 Site)에서 제공하는 것이다. 하위 도메인 분리만으로는 쿠키 범위·`SameSite`에서 완전히 격리되지 않을 수 있다. `Content-Disposition: attachment`, 올바른 `Content-Type`, `X-Content-Type-Options: nosniff`는 보조책이다(`nosniff`는 위험한 HTML·SVG를 안전하게 바꾸지 않는다) → [Browser Security Model 3.8 기타 보안 응답 헤더](browser-security-model.md#38-기타-보안-응답-헤더) |
| 업로드 | 크기·개수 제한 | 업로드 크기, 압축 해제 후 전체 크기·항목 수·중첩 깊이·처리 시간 제한 |
| 업로드 | 처리 격리 | 변환·미리보기·검사 도구를 낮은 권한의 격리된 환경에서 실행하고 갱신한다. 악성 코드 검사는 보조 수단이다 |
| 경로 | 경로 대신 ID | 사용자에게 파일 경로가 아니라 내부 ID를 받고, 서버가 ID로 파일을 찾는다 |
| 경로 | 정규화 후 확인 | 경로를 완전히 디코딩·정규화(심볼릭 링크 해석 포함)한 뒤, 결과가 기준 디렉터리 안인지 **경로 구성 요소 단위**로 확인하고 검사한 그 경로를 연다(`/files`가 `/files_secret`과 일치하지 않게). 검사와 열기 사이에 링크가 바뀌는 TOCTOU가 남으므로, 가능하면 열기 과정에서 디렉터리 경계를 보장하는 API(Linux `openat2`의 `RESOLVE_BENEATH`, Go `os.Root` 등)를 쓴다 |
| 경로 | 압축 해제 | 항목 이름 자체가 공격자 입력이다. 항목마다 결합한 최종 경로가 대상 디렉터리 안인지 확인하고, 심볼릭·하드 링크 항목이 뒤 항목의 추출 위치를 바꾸지 않는지 검사한다 |
| XML | DTD 비활성화 | 가장 안전한 방법은 DTD 처리 자체를 끄거나 `DOCTYPE` 선언을 거부하는 것이다. 불가능하면 외부 일반·파라미터 엔티티와 외부 DTD 로드, XInclude를 끄고, 스키마 검증·스타일시트 처리의 외부 자원 접근도 막는다. 파서마다 설정 이름이 다르고, 보안 설정을 지원하지 않는 파서에서 일부만 설정된 채 처리를 계속하지 말고 설정 실패로 다룬다 |
| XML | 엔티티 확장 제한 | 확장 횟수·크기 제한을 켠다 |
| XML | 형식 재검토 | XML이 필요 없는 API는 JSON으로 바꾼다 |
| 역직렬화 | 데이터 전용 형식 | 신뢰할 수 없는 데이터는 언어 고유 객체 직렬화로 받지 않는다. JSON 같은 데이터 형식을 쓰고 스키마로 검증한다 |
| 역직렬화 | 타입 허용 목록(Allowlist) | 객체 역직렬화가 불가피하면 만들 수 있는 클래스를 허용 목록으로 제한하고, 라이브러리의 다형성 자동 처리는 끈다 |
| 역직렬화 | 무결성 | 서버가 만든 직렬화 데이터를 되돌려 받는 구조라면 서명하고 역직렬화 전에 확인한다. 무결성 보완일 뿐 안전한 역직렬화를 보장하지 않는다. 키는 안전하게 관리한다 → [Key Management](../cryptography/key-management.md) |
| 해석 차이 | 한 번 정규화 | 경계에서 한 번 정규화하고, 그 결과를 뒤의 구성 요소에 넘긴다. 모호한 요청(둘 다 있는 길이 헤더, 중복 키)은 거부 |
| 해석 차이 | 구성 일관성 | 프록시·서버의 HTTP 처리와 경로 정규화 규칙을 맞추고, 백엔드까지 HTTP/2를 쓰는 등 변환 구간을 줄인다. 인증·인가(Authorization)는 실제 라우팅에 쓰이는 정규화된 경로 기준으로 애플리케이션에서도 한다. 보안상 중요한 JSON 필드·쿼리 파라미터의 중복은 거부한다 |

### 5.2 탐지

| 신호 | 의미 |
|------|------|
| 업로드 디렉터리에서 실행 가능한 파일 생성, 웹 서버 프로세스가 업로드 파일을 실행 | 웹 셸 시도·성공 |
| 파일 파라미터에 `../`, 인코딩된 점·슬래시, 절대 경로 | 경로 조작 시도 |
| 웹 애플리케이션이 평소 열지 않는 시스템 파일 접근 | 경로 조작·XXE 성공 가능성 |
| XML 요청에 `DOCTYPE`·`ENTITY` 선언 | XXE 시도 |
| 역직렬화 오류·예외의 급증, 알려진 Gadget 클래스 이름이 담긴 데이터 | 역직렬화 공격 시도 |
| 프록시와 애플리케이션 로그의 요청 수·경로 불일치, 응답이 다른 사용자 요청과 섞임 | Request Smuggling 가능성 |

### 5.3 시험

| 대상 | 방법 |
|------|------|
| 업로드 | 확장자·`Content-Type`·내용 조합 변형, 업로드 후 접근 주소와 응답 헤더, 압축 파일 항목 이름, 처리 도구의 동작 |
| 경로 | 파일 이름을 받는 모든 파라미터에 상대·절대·인코딩 경로, 쓰기 기능 포함 |
| XML | XML을 받는 모든 입력(파일 형식 포함)에 외부 엔티티, 외부 DTD, 엔티티 확장 |
| 역직렬화 | 쿠키·숨은 필드·API 본문에서 직렬화 형식의 특징을 찾고, 코드에서 역직렬화 함수와 다형성 설정 검색 |
| 해석 차이 | 프록시를 거친 요청과 직접 요청의 처리 비교, 경로 변형·중복 파라미터, 시간 지연 기반 Request Smuggling 탐지 도구 |

- Request Smuggling 시험은 다른 사용자의 요청에 영향을 줄 수 있다. 운영 환경에서는 허가와 조율 아래 신중히 한다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 이 문서의 유형 | CWE | CAPEC |
|----------------|-----|-------|
| 위험한 파일 업로드 | CWE-434 Unrestricted Upload of File with Dangerous Type | — |
| 경로 조작 | CWE-22 (하위 항목: 상대 경로 CWE-23) | CAPEC-126 Path Traversal |
| 압축 해제 경로 조작 (Zip Slip) | CWE-22 | — |
| 압축 폭탄 | CWE-409 Improper Handling of Highly Compressed Data (Data Amplification) | — |
| 파일 포함 | CWE-98 Improper Control of Filename for Include/Require Statement in PHP Program (로컬·원격 포함 모두) | — |
| XXE | CWE-611 Improper Restriction of XML External Entity Reference | — |
| 엔티티 확장 | CWE-776 Improper Restriction of Recursive Entity References in DTDs ('XML Entity Expansion') | — |
| 안전하지 않은 역직렬화 | CWE-502 Deserialization of Untrusted Data | CAPEC-586 Object Injection |
| HTTP Request Smuggling | CWE-444 Inconsistent Interpretation of HTTP Requests ('HTTP Request/Response Smuggling') | CAPEC-33 HTTP Request Smuggling |

- "—"는 이 표에서 직접 대응을 지정하지 않았다는 뜻이다. CWE와 CAPEC은 1:1 대응 구조가 아니다.
- Top 10:2025 범주는 범주별 공식 CWE 매핑 목록과 대조해 정한다.

### 6.2 경로 확인 구현의 함정

| 함정 | 결과 | 올바른 방법 |
|------|------|------------|
| 디코딩 전에 검사 | 인코딩된 `../` 통과 | 완전히 디코딩한 뒤 검사 |
| `../` 문자열 제거 | `....//` 우회 | 제거하지 말고 정규화 결과로 판단, 이상하면 거부 |
| 문자열 접두사 비교 (`/files`) | `/files_secret` 통과 | 구분자를 포함한 비교 또는 경로 구성 요소 단위로 비교하는 함수(예: Java `Path.startsWith`) |
| 심볼릭 링크 미해석 | 링크로 밖에 접근 | 실제 경로로 해석한 뒤 비교, 저장 디렉터리에서 링크 생성 금지 |
| 검사와 열기 사이 변경 | 검사 후 파일이 링크로 바뀜(TOCTOU:Time-of-Check to Time-of-Use). `realpath` 검사만으로는 완전하지 않음 | 열기 과정에서 경계를 보장하는 API(`openat2`+`RESOLVE_BENEATH`, Go `os.Root` 등), 사용자 쓰기 불가 디렉터리 |

### 6.3 언어별 역직렬화 위험 함수 예

| 언어 | 신뢰할 수 없는 데이터에 쓰면 위험한 것 | 대안 |
|------|------------------------------------|------|
| Java | `ObjectInputStream.readObject`, 다형성 타입 처리를 켠 JSON 라이브러리 설정 | 가능하면 객체 역직렬화 제거. 불가피하면 역직렬화 필터(JEP 290)로 허용 클래스·깊이·참조 수·크기 제한(필터만으로 완전한 방어는 아님) |
| Python | `pickle.loads`, PyYAML `yaml.load`의 안전하지 않은 로더 | JSON, `yaml.safe_load`(사용자 정의 생성자를 등록하면 다시 공격 표면이 생김) |
| PHP | `unserialize` | `json_decode` |
| Ruby | `Marshal.load`, YAML의 안전하지 않은 로드 | JSON, YAML 안전 로드 |
| .NET | `BinaryFormatter`(Microsoft는 안전하게 만들 수 없는 API로 분류하며, .NET 9부터 기본 구현을 쓰면 예외가 발생한다), 타입 이름 자동 처리를 켠 JSON 설정 | `System.Text.Json` 등. 다형성이 필요하면 명시적으로 등록한 파생 타입만 허용 |

- JSON은 데이터 형식일 뿐 역직렬화 위험을 자동으로 없애지 않는다. 다형성 타입 메타데이터를 입력에 따라 처리하게 설정하면 위험해진다.
- 라이브러리마다 기본 보안 설정(Secure by Default)이 바뀌어 왔다. 사용하는 버전의 공식 문서로 기본 동작을 확인한다.

### 6.4 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 업로드 | 허용 확장자, 저장 위치, 제공 도메인·헤더, 처리 도구와 버전 | 웹 루트 저장, 원래 이름으로 저장, 주 도메인에서 제공 |
| 경로 | 파일을 여는 코드와 경로 결합 방식 | 사용자 입력을 경로에 그대로 결합 |
| XML | 파서 종류와 보안 설정 | 기본 설정 그대로 사용 |
| 역직렬화 | 역직렬화 지점과 형식, 다형성 설정 | 쿠키·캐시에 언어 고유 직렬화 데이터 |
| 경계 | 프록시·게이트웨이·서버의 HTTP 처리 설정, 정규화 위치 | 접근 통제를 경로 문자열로 경계에서만 함 |

## 관련 문서

- 이전: [Request Forgery — CSRF·SSRF](request-forgery.md)
- 다음: [API Security](api-security.md)
- 요청 경로와 해석 차이: [Web Security Fundamentals 5.1 HTTP 규격 체계](web-security-fundamentals.md#51-http-규격-체계)
- 코딩 기준: [Secure Coding 3.3 매개변수화와 안전한 API](../secure-development/secure-coding.md#33-매개변수화와-안전한-api)
- 소프트웨어·데이터 무결성: [Software Supply Chain Security](../secure-development/software-supply-chain.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10:2025 | A01 경로 조작, A08 역직렬화 |
| OWASP File Upload Cheat Sheet | 업로드 통제 |
| OWASP XML External Entity Prevention Cheat Sheet | DTD·외부 엔티티 비활성화 |
| OWASP Deserialization Cheat Sheet | 언어별 위험 함수와 대안 |
| OWASP WSTG | 업로드·경로·XXE·Request Smuggling 시험 |
| MITRE CWE, MITRE CAPEC | 결함 유형과 공격 패턴 분류 |

- 그 외 내용은 파일·파서 공격의 일반 원리와 점검 경험을 재구성한 해설이다.
