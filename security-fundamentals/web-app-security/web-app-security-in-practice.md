# Web & Application Security in Practice

> 약어: OWASP=Open Worldwide Application Security Project, NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, 3GPP=이동통신 표준화 기구

## 1. 개요 (What)

이 문서는 앞의 여덟 문서에서 다룬 웹 공격과 방어를 **실제 서비스에 배치하고 점검하는 방법**을 정리한다.
새 공격 유형을 더하기보다, 경계 장비가 맡는 몫과 애플리케이션이 맡아야 하는 몫을 나누고, 같은 원리가 Cloud·5G SBA(Service Based Architecture)·AI 애플리케이션에서 어떻게 나타나는지 연결하는 지도다.

| 질문 | 문서 |
|------|------|
| 요청은 어디를 지나고 어디서 데이터를 믿게 되는가 | [Web Security Fundamentals](web-security-fundamentals.md) |
| 브라우저는 무엇을 막아 주고 서버는 무엇을 지시해야 하는가 | [Browser Security Model](browser-security-model.md) |
| 데이터가 명령으로 해석되지 않게 하려면 | [Injection](injection.md), [Cross-Site Scripting](cross-site-scripting.md) |
| 요청한 주체를 혼동하지 않으려면 | [Request Forgery — CSRF·SSRF](request-forgery.md) |
| 파일·형식·구조를 믿지 않으려면 | [File & Parser Attacks](file-parser-attacks.md) |
| 객체·속성·기능 단위로 허락을 확인하려면 | [API Security](api-security.md) |
| 정상 요청으로 업무 규칙을 깨는 공격을 막으려면 | [Business Logic & Automated Threats](business-logic-automated-threats.md) |

## 2. 배경 / 원리 (Why & How)

### 2.1 방어를 어디에 둘 것인가

웹 방어는 한 지점에 모을 수 없다. 공격마다 **그 공격을 알아볼 수 있는 정보가 있는 곳**이 다르기 때문이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    B["브라우저<br>SOP·CSP·쿠키 속성"] --> E["경계<br>CDN·WAF·게이트웨이"]
    E --> R["런타임<br>RASP"]
    R --> C["애플리케이션 코드<br>인가·업무 규칙·출력 처리"]
    C --> O["운영<br>로그·탐지·대응"]
```

텍스트 설명: 요청은 브라우저의 보호 기능을 거쳐 CDN(Content Delivery Network)·WAF(Web Application Firewall)·API(Application Programming Interface) 게이트웨이 같은 경계를 지나고, 애플리케이션 런타임 안의 RASP(Runtime Application Self-Protection)와 애플리케이션 코드에 도착한다.
운영 계층은 모든 계층이 남긴 기록으로 공격을 탐지하고 대응한다. 왼쪽 계층일수록 넓은 범위를 한 번에 보호하지만 업무 맥락을 모르고, 오른쪽으로 갈수록 맥락을 알지만 기능마다 따로 구현해야 한다.

| 계층 | 아는 것 | 모르는 것 | 잘 맡는 일 |
|------|---------|-----------|-----------|
| 브라우저 | 페이지의 Origin, 스크립트 출처, 쿠키 속성 | 서버의 업무 규칙 | 교차 출처 읽기 차단, 서버가 지시한 CSP(Content Security Policy)·HSTS(HTTP Strict Transport Security) 집행 |
| 경계 (WAF·게이트웨이) | 요청의 문법, 알려진 공격 패턴, 호출 빈도, 토큰의 유효성 | 이 사용자가 이 객체의 주인인지, 업무 단계 순서 | 알려진 패턴 차단, 속도 제한, 스키마 검증, TLS(Transport Layer Security) 종료 |
| 런타임 (RASP) | 입력이 실제로 어느 질의·명령·파일 경로에 들어가는지 | 업무 규칙, 객체 소유 관계 | 주입·경로 조작(Path Traversal)의 실행 시점 차단 |
| 애플리케이션 코드 | 사용자·객체·기능·업무 흐름 | — | 인가(Authorization), 업무 규칙, 출력 맥락별 인코딩, 매개변수화 |
| 운영 | 여러 요청·사용자에 걸친 패턴 | 개별 요청의 의도 | 열거·자동화·계정 탈취(Account Takeover) 탐지, 사고 대응(Incident Response) |

- 이 표는 역할의 경향을 정리한 것이다. 제품에 따라 경계 장비가 세션·사용자 정보를 받아 일부 업무 규칙을 집행하기도 하고, 게이트웨이에서 인가 정책 엔진(Policy Engine)을 호출하기도 한다. 그래도 **객체 수준 인가와 업무 규칙은 애플리케이션 데이터가 있어야 판단할 수 있다**는 점은 같다 → [API Security 5.1 예방](api-security.md#51-예방)
- 방어 계층을 겹치는 이유와 단일 실패 지점(SPOF:Single Point of Failure)을 없애는 설계는 [Defense in Depth](../security-architecture/defense-in-depth.md)에 있다.

### 2.2 WAF — 경계에서 요청을 검사

WAF는 HTTP(Hypertext Transfer Protocol) 요청과 응답을 검사해 알려진 웹 공격 패턴을 탐지·차단하는 보안 계층이다. 리버스 프록시, CDN·클라우드 사업자의 관리형 서비스(Managed Service), 웹 서버 모듈 같은 형태로 배치된다.

| 탐지 방식 | 동작 | 특징 |
|-----------|------|------|
| 부정 모델 (차단 목록(Denylist)) | 알려진 공격 문자열·구조와 일치하면 차단 | 범용 규칙 집합으로 바로 적용할 수 있다. 처음 보는 변형과 업무 논리 공격은 놓친다 |
| 긍정 모델 (허용 목록(Allowlist)) | 경로·메서드·파라미터 형식을 정해 두고 벗어나면 차단 | 정확하지만 애플리케이션이 바뀔 때마다 규칙도 바꿔야 한다. API 명세 기반 스키마 검증이 이 방식에 가깝다 |
| 점수 방식 (Anomaly Scoring) | 여러 규칙의 일치 점수를 합해 기준을 넘으면 차단 | 규칙 하나의 오탐(False Positive)으로 차단되는 일을 줄인다 |

- 세 방식은 서로 배타적인 표준 분류가 아니라 설명을 위한 구분이다. 실제 제품은 이를 조합해 쓴다. API 명세 기반 스키마 검증은 긍정 모델에 가까운 통제지만 모든 WAF에 내장된 기능은 아니며, API 게이트웨이나 WAAP(Web Application and API Protection) 제품이 따로 제공하기도 한다.

- 오픈소스 범용 규칙 집합으로 OWASP CRS(Core Rule Set)가 있다. 규칙이 일치하면 심각도에 따른 점수를 누적하고, 누적 점수가 차단 기준(Anomaly Threshold)을 넘으면 차단하는 방식을 기본으로 쓴다. 이와 별개로 **Paranoia Level**은 얼마나 많은 규칙을 실행할지를 정한다. 단계를 높이면 더 많은 공격 패턴을 잡지만 오탐도 늘어나기 쉽다. 그래서 운영에서는 단계를 올려 탐지 결과를 관찰하고, 오탐 규칙을 조정한 뒤 차단 기준을 정하는 순서로 진행한다.
- **가상 패치(Virtual Patching)**: 코드를 고치기 전까지 특정 취약점의 악용 요청을 경계 규칙으로 막는 임시 완화다. 취약한 코드는 그대로 남고, 인코딩 변형이나 우회 페이로드가 규칙을 피할 수 있으므로 기한을 두고 근본 수정으로 대체한다 → [Vulnerability & Patch Management 3.4 조치 방법](../security-operations/vulnerability-patch-management.md#34-조치-방법)

WAF가 못 하는 것:

| 한계 | 이유 |
|------|------|
| 인가 결함(BOLA:Broken Object Level Authorization·BFLA:Broken Function Level Authorization) | 요청이 문법상 정상이다. 주문 ID 1001을 1002로 바꾼 요청에는 공격 문자열이 없다 |
| 업무 논리 악용·자동화 위협 | 정상 기능을 정상 형식으로 쓴다. 판단에 업무 맥락이 필요하다 |
| 해석 차이를 이용한 우회 | WAF와 애플리케이션이 인코딩·중복 파라미터·경로·본문 형식을 다르게 해석하면, WAF가 본 요청과 애플리케이션이 처리한 요청이 달라진다 → [File & Parser Attacks 3.5 구성 요소 간 해석 차이](file-parser-attacks.md#35-구성-요소-간-해석-차이) |
| 검사하지 않는 경로 | 원 서버(Origin Server)가 외부에서 직접 접근 가능한 구성이면 WAF를 거치지 않고 접근할 수 있다. 검사 크기 한도를 넘는 본문은 제품·설정에 따라 차단, 부분 검사, 검사 없이 통과로 처리가 갈리며, 통과로 처리되면 검사받지 않는다. 검사 대상에서 뺀 형식도 마찬가지다 |
| 오탐 때문에 꺼 둔 규칙 | 오탐이 많으면 규칙을 끄거나 탐지 전용 모드로만 운영하게 되어 보호 효과가 사라진다. 규칙 전체를 끄기보다 해당 URL·파라미터·규칙 ID로 한정한 예외를 둔다 |

### 2.3 RASP — 애플리케이션 안에서 실행을 감시

RASP는 애플리케이션 런타임에 계측 에이전트나 라이브러리로 보안 기능을 넣고, **SQL 실행·명령 실행·파일 접근·역직렬화(Deserialization)·동적 코드 실행 같은 민감한 실행 지점에서 입력과 실행 맥락을 분석**해 공격을 탐지·차단하는 보호 기능이다. 어느 지점을 어떻게 감시하는지는 제품마다 다르다. IAST(Interactive Application Security Testing)도 런타임 내부 정보를 쓰지만, IAST는 테스트 중 취약점 위치와 데이터 흐름을 찾아 보고하는 것이 목적이고 RASP는 운영 중 공격을 막는 것이 목적이다 → [Security Testing 3.3 IAST](../secure-development/security-testing.md#33-iast)

| 구분 | WAF | RASP |
|------|-----|------|
| 위치 | 애플리케이션 앞 | 애플리케이션 안 |
| 판단 근거 | 요청에 보이는 패턴 | 입력이 질의·명령의 구조를 실제로 바꾸는지 |
| 해석 차이 우회 | 파서·인코딩 차이에 취약할 수 있다 | 실제 실행 맥락을 보므로 상대적으로 유리할 수 있다 |
| 적용 범위 | HTTP 트래픽이 지나는 서비스, 언어·프레임워크와 무관 | 지원하는 언어·런타임·프레임워크에 한정 |
| 운영 부담 | 규칙 조정, 오탐 관리 | 에이전트 호환성, 성능 영향, 런타임 갱신 시 재검증 |
| 인가·업무 논리 | 기본적으로 판단하기 어렵다 | 별도 업무 인가 정책을 구현하지 않으면 판단하지 못한다 |

- *NIST SP 800-53 Rev. 5*에도 런타임 애플리케이션 자체 보호가 통제 강화 항목으로 들어 있다. 다만 RASP는 결함을 고치는 것이 아니라 악용을 줄이는 보완 통제다.
- RASP 에이전트는 애플리케이션과 같은 권한으로 실행되므로, 에이전트 자체도 공급망 관리 대상이다 → [Software Supply Chain Security](../secure-development/software-supply-chain.md)

### 2.4 규제가 경계 방어를 요구하는 경우

*PCI DSS v4.0.1*(Payment Card Industry Data Security Standard)은 공개된(public-facing) 웹 애플리케이션에 웹 기반 공격을 자동으로 탐지·방지하는 기술적 솔루션을 배포하도록 요구한다. 이 요구는 2025-03-31부터 필수 적용이다. 대상은 공개 웹 애플리케이션이며, 특정 제품 유형(WAF)을 지정하는 것이 아니라 그런 기능을 하는 자동화된 솔루션을 요구한다. 이런 요구가 있어도 WAF는 **애플리케이션 결함을 고치는 일을 대신하지 않는다.** 규제 준수를 위한 설치와 실제 보호 효과(차단 모드 운영, 규칙 조정, 우회 시험)는 따로 확인한다.

## 3. 상세 (Details)

### 3.1 웹 점검의 기준 — ASVS와 WSTG

웹 점검에서 자주 쓰는 OWASP 자료 두 가지는 역할이 다르다.

| 자료 | 답하는 질문 | 쓰는 방법 |
|------|------------|-----------|
| OWASP ASVS(Application Security Verification Standard) 5.0 | **무엇을** 갖춰야 하는가 | 검증 수준(L1~L3)을 정하고 요구사항을 점검 기준으로 삼는다 → [Security Requirements 3.4 OWASP ASVS와 검증 수준](../secure-development/security-requirements.md#34-owasp-asvs와-검증-수준) |
| OWASP WSTG(Web Security Testing Guide) 4.2 | **어떻게** 시험하는가 | 범주별 시험 방법으로 점검 절차를 짠다 |
| OWASP Top 10:2025, API Security Top 10 2023 | 무엇이 **흔하고 영향이 큰가** | 우선순위와 보고서 분류에 쓴다. 점검 기준 자체로 쓰지 않는다 → [Web & Application Security 1.3 OWASP Top 10:2025와 이 지식베이스](README.md#13-owasp-top-102025와-이-지식베이스) |

- WSTG는 개발 중인 다음 판이 있어, 이 지식베이스는 안정판 4.2를 기준으로 한다.
- 점검 기준을 Top 10만으로 잡으면 목록에 없는 결함(업무 규칙, 특정 기능의 인가)이 범위에서 빠지기 쉽다.

### 3.2 점검 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["범위·규칙<br>합의"] --> I["정보 수집<br>공격 표면"]
    I --> A["자동 검사"]
    A --> M["수동 검사<br>인가·업무 논리"]
    M --> V["발견사항<br>검증·위험 평가"]
    V --> P["보고"]
    P --- N(["수정 후<br>재검사"]) --> M
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N aux
```

텍스트 설명: 점검 범위와 허용되는 시험 방식을 합의하고, 공격 표면(Attack Surface, 호스트·경로·API·역할)을 수집한다. 자동 검사로 넓게 훑은 뒤 인가와 업무 논리는 수동으로 시험한다.
발견사항은 재현해 확인하고 위험을 평가해 보고하며, 수정 후 같은 시험으로 재검사한다. 이 흐름은 여러 점검 활동을 묶어 정리한 실무 절차이며, OWASP WSTG 등 특정 표준이 정한 고정 단계는 아니다.

| 단계 | 할 일 | 관련 문서 |
|------|------|-----------|
| 범위·규칙 합의 | 대상 호스트·API·환경, 허용 시간·속도, 금지 시험(서비스 거부(DoS:Denial of Service), 실제 결제), 데이터 처리, 연락 체계. 운영 환경이면 서면 허가 | [Security Testing 5.4 침투 테스트 기준](../secure-development/security-testing.md#54-침투-테스트-기준) |
| 정보 수집 | 하위 도메인·경로·API 명세·이전 버전·관리 화면, 역할 목록, 업무 흐름 | [Web Security Fundamentals 3.5 공격 표면 찾기](web-security-fundamentals.md#35-공격-표면-찾기) |
| 자동 검사 | 인증된 DAST(Dynamic Application Security Testing), 보안 헤더·TLS 설정, 알려진 취약 구성요소 | [Security Testing 3.2 DAST](../secure-development/security-testing.md#32-dast) |
| 수동 검사 | 두 계정·여러 역할로 객체·속성·기능 인가, 업무 흐름 우회·경쟁 조건(Race Condition), 파일·파서, SSRF(Server-Side Request Forgery) | [API Security 5.3 시험](api-security.md#53-시험), [Business Logic & Automated Threats 5.3 시험](business-logic-automated-threats.md#53-시험) |
| 검증·위험 평가(Risk Assessment) | 재현 절차와 증거, 영향 범위, 악용 조건, 위험 등급 | [Risk Scoring](../threat-modeling/risk-scoring.md) |
| 보고·재검사 | 발견사항·근거·권고, 수정 확인 | [3.3 발견사항 정리 예](#33-발견사항-정리-예) |

- **시험 계정이 점검의 질을 정한다.** 권한 수준이 다른 계정, 같은 권한의 두 계정, 다른 테넌트의 계정과 각자의 객체가 있어야 인가 결함을 찾을 수 있다.
- WAF가 있는 환경에서는 두 가지를 구분해 시험한다. 애플리케이션 자체의 결함(점검 출발지를 WAF 예외로 두고 시험)과, WAF를 거친 실제 노출(우회 가능 여부). 어느 쪽을 시험했는지 보고서에 적는다.
- 운영 데이터와 실제 사용자에게 영향을 줄 수 있는 시험(대량 요청, 데이터 변경, 메일 발송)은 사전에 합의한 방식으로만 한다.

### 3.3 발견사항 정리 예

| 발견사항 | 근거 | 위험 | 권고 | 관련 문서 |
|----------|------|------|------|-----------|
| 다른 사용자의 주문 조회 가능 | 계정 B로 계정 A의 주문 ID 요청 시 200 응답과 주문 정보 | 전체 고객 주문 정보 유출 | 데이터 접근 계층에서 소유자 조건 강제, 두 계정 회귀 테스트 | [API Security](api-security.md) |
| 원 서버 직접 접근 가능 | WAF를 거치지 않고 원 서버 주소로 요청 시 정상 응답 | 경계 방어 전체 우회 | 원 서버는 WAF·CDN 출발지에서 온 요청만 허용 | [2.2 WAF — 경계에서 요청을 검사](#22-waf--경계에서-요청을-검사) |
| 쿠폰 동시 사용 | 같은 쿠폰으로 동시 요청 10건 중 4건 성공 | 금전 손실 | 원자적 조건부 갱신, 사용 기록 고유 제약 | [Business Logic & Automated Threats](business-logic-automated-threats.md) |
| URL 미리보기 기능으로 내부 주소 접근 | 내부 관리 주소를 입력하자 응답 내용이 미리보기에 표시 | 내부 서비스·메타데이터 노출 | 목적지 허용 목록, 검증한 주소로 연결 고정, 출구 네트워크 제한 | [Request Forgery — CSRF·SSRF](request-forgery.md) |
| CSP 없음, 사용자 입력이 HTML로 렌더링 | 게시글 미리보기에서 스크립트 실행 | 세션 내 임의 동작 | 맥락별 출력 인코딩(Output Encoding), HTML 정제, CSP | [Cross-Site Scripting](cross-site-scripting.md) |
| WAF가 탐지 전용 모드 | 설정상 차단 비활성, 공격 요청이 애플리케이션에 도달 | 가상 패치·알려진 공격 차단 효과 없음 | 오탐 조정 후 차단 모드 전환, 규칙 예외 관리 | [5.1 WAF 운영 점검](#51-waf-운영-점검) |

- 위 표의 사례는 설명을 위한 예시다. 실제 보고서에는 재현 절차, 요청·응답 증거, 시험 시각과 계정, 영향 범위를 함께 적는다.

### 3.4 Cloud 애플리케이션

| 주제 | 적용 |
|------|------|
| 경계 | 관리형 WAF·CDN·API 게이트웨이를 쓰고, 원 서버(부하 분산기(Load Balancer)·함수 URL·객체 저장소 주소)를 직접 열지 않는다 |
| SSRF | 서버가 메타데이터 서비스(Metadata Service)에 접근해 임시 자격 증명(Temporary Credential)을 얻을 수 있으므로 SSRF 영향이 크다. 애플리케이션 목적지 검증과 메타데이터 서비스 쪽 방어를 함께 쓴다 → [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스) |
| 업로드 | 사전 서명 URL로 객체 저장소에 직접 올리게 할 때도 저장소·객체 키(서버가 만든 고유 키, 기존 객체 덮어쓰기 방지)·허용 메서드·짧은 만료 시간을 서버가 정한다. 크기·형식은 가능하면 업로드 요청 단계에서 제한한다. 예를 들어 AWS S3의 POST 정책은 크기 범위 조건을 걸 수 있지만, 사전 서명 PUT URL에는 같은 방식의 크기 조건이 없어 다른 계층의 제한이 필요하다. 실제 파일 내용은 업로드 후 처리 전에 검사한다 → [File & Parser Attacks](file-parser-attacks.md) |
| 서버리스 | 함수는 HTTP 요청뿐 아니라 큐·저장소 이벤트로도 호출된다. 이벤트 내용도 외부 입력으로 보고 구조·타입·범위·크기·출처를 검증하며, 중복·재전송 이벤트에도 안전하게 처리한다. 이벤트 출처(API 게이트웨이, 저장소, 큐)에 따라 신뢰 수준이 다르다 |
| 권한 | 애플리케이션 결함이 클라우드 권한으로 번지지 않게 실행 역할을 최소화한다 → [Least Privilege](../access-control/least-privilege.md) |

- 클라우드 고유 설정과 공동 책임 모델(Shared Responsibility Model)은 [Cloud Security](../../cloud-security/README.md)에서 다룬다.

### 3.5 5G SBA

5G 코어의 제어 평면(Control Plane) NF(Network Function)는 SBI(Service Based Interface)로 서로의 서비스를 호출하며, SBI는 HTTP/2와 JSON(JavaScript Object Notation) 기반의 RESTful API 구조를 쓴다(*3GPP TS 29.500*). 보안 구조는 *3GPP TS 33.501 V19.7.0 (Release 19)*이 정한다. 사용자 평면 트래픽은 이 구조가 아니다.

| 웹·API 원리 | SBA에서의 모습 |
|------------|---------------|
| 객체 수준 인가 | NF가 요청한 가입자·세션이 그 NF가 다룰 수 있는 대상인지 확인. 식별자만 바꾼 조회·수정 |
| 토큰 인가 | NF 간 서비스 호출의 OAuth 2.0 Access Token. 정적 인가를 쓰지 않는 구성에서는 NRF(Network Repository Function)가 OAuth 2.0 인가 서버 역할을 하며(*3GPP TS 33.501*, *3GPP TS 29.510*), 토큰의 범위·대상 확인 누락이 오용으로 이어진다 → [OAuth 2.0 · OpenID Connect 3.9 5G SBA의 OAuth 2.0](../pki-identity/oauth2-oidc.md#39-5g-sba의-oauth-20) |
| 입력·스키마 검증 | 3GPP API 명세에 정의된 메시지 형식을 기준으로 알 수 없는 필드·범위 밖 값을 거부 |
| 자원 소비 | HTTP/2 스트림·헤더 처리를 노린 자원 고갈 |
| 서버의 대리 요청 | Subscribe-Notify 절차에서 서비스 소비자 NF가 알림을 받을 콜백 URI를 구독 요청에 넣고, 서비스 제공자 NF가 그 주소로 HTTP 알림 요청을 보낸다(*3GPP TS 23.501*, *3GPP TS 29.500*). 서버가 상대가 준 주소로 요청을 보낸다는 점에서 SSRF와 비슷한 공격 표면이 생길 수 있다. 콜백 URI의 허용 대상 검증, DNS·IP 확인(내부·특수 주소, DNS Rebinding, 리다이렉트), 아웃바운드 네트워크 제한이 필요하며, 스키마 검증만으로는 해결되지 않는다 |
| 경계 | 서로 다른 PLMN(Public Land Mobile Network) 사이의 제어 평면 통신은 N32 인터페이스에서 SEPP(Security Edge Protection Proxy)가 보호한다(상호 인증(Mutual Authentication), 메시지 보호, 토폴로지 은닉, 비정상 메시지 거부 등). 범용 웹 WAF 규칙은 3GPP API의 의미를 모르므로, SBI 메시지는 3GPP API 명세와 스키마에 기반한 검증을 함께 한다 |

- 콜백 구조 자체는 3GPP 정의이지만, 이를 SSRF와 연결한 위험 설명과 범용 WAF 규칙의 한계는 웹 원리를 SBA에 적용한 해설이다. 3GPP가 이 구조를 SSRF 취약점으로 규정하거나 WAF 사용을 금지한 것은 아니다.
- 관련 위협: [SBA API Abuse](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md), [API Parameter Manipulation](../../5g-security/security-risks/06-sba-security/06-04-SBA_API_Abuse.md), [OAuth Token Abuse](../../5g-security/security-risks/06-sba-security/06-06-OAuth_Token_Abuse.md), [HTTP/2 DoS](../../5g-security/security-risks/06-sba-security/06-07-HTTP2_DoS.md)

### 3.6 AI 애플리케이션

LLM(Large Language Model) 애플리케이션도 웹·API 위에서 동작한다. 모델 출력과 모델이 읽는 외부 문서를 **신뢰할 수 없는 입력**으로 보면 기존 웹 방어가 그대로 적용된다.

| 웹 원리 | AI 애플리케이션에서의 모습 |
|---------|--------------------------|
| 출력 맥락별 인코딩 | 모델 출력이 맥락별 인코딩·정제 없이 HTML·Markdown 렌더러에 전달되고 브라우저가 그것을 실행 가능한 코드로 해석하면 XSS(Cross-Site Scripting)가 된다. 모델이 스크립트 문자열을 출력했다는 사실만으로 XSS가 되는 것은 아니다. OWASP LLM Top 10 2026 기준 LLM10:2026 Improper Output Handling의 대표 사례다 → [Cross-Site Scripting](cross-site-scripting.md) |
| 매개변수화 | 모델이 만든 값을 질의·명령에 넣을 때도 매개변수화·허용 목록을 쓴다 → [Injection](injection.md) |
| 목적지 허용 목록 | 모델이 고른 URL로 서버가 요청하는 도구는 SSRF 경로가 된다 → [Request Forgery — CSRF·SSRF](request-forgery.md) |
| 객체·기능 인가 | 에이전트의 도구 호출(Tool Calling)도 API 호출이다. 모델이 아니라 실제 사용자 권한으로 인가하고, 도구에 필요한 권한만 준다 → [API Security](api-security.md) |
| 이미지 출처 제한 | 응답에 넣은 외부 이미지 주소로 대화 내용이 새어 나갈 수 있다. CSP `img-src`로 이미지 출처를 제한하면 이 경로는 줄지만, fetch·폼 제출 같은 다른 요청으로도 유출될 수 있어 `connect-src`·`form-action`·`default-src`를 함께 설계한다 → [Browser Security Model 3.5 CSP](browser-security-model.md#35-csp--실행할-수-있는-것을-제한) |
| 자원 한도 | 요청 하나의 비용이 크므로 사용자·키 단위 한도와 비용 한도를 둔다 → [API Security 3.4 제한 없는 자원 소비](api-security.md#34-제한-없는-자원-소비) |

- 프롬프트 인젝션(Prompt Injection)은 문법상 정상인 자연어이고, 사용자 입력뿐 아니라 검색 문서·웹 페이지·도구 응답으로도 들어온다. 그래서 요청 문자열의 패턴을 보는 WAF 규칙으로 안정적으로 걸러 내기 어렵다. WAF는 요청 크기·빈도·접근 통제(Access Control) 같은 주변 공격 표면을 보호하는 보조 수단이다. 출력 처리·권한 제한처럼 **주입이 성공해도 피해가 커지지 않는 설계**가 우선이다.
- AI 고유 위협은 [LLM Security](../../ai-security/llm-security/README.md)에서 다룬다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| WAF를 설치했으니 웹 보안이 끝났다고 본다 | 인가 결함·업무 논리 악용이 그대로 남음 | 인가·업무 규칙은 애플리케이션에서, WAF는 보완 계층으로 |
| WAF를 탐지 전용 모드로 계속 운영 | 차단 효과 없음 | 오탐 조정 기간을 정하고 차단 모드로 전환 |
| 오탐이 나는 규칙을 통째로 끔 | 그 규칙이 막던 공격 전체에 노출 | 경로·파라미터 단위의 좁은 예외, 예외 목록 검토 |
| 원 서버가 인터넷에 직접 열려 있음 | WAF·CDN 우회 | 원 서버는 경계 장비 출발지만 허용 |
| 가상 패치를 영구 해결로 간주 | 우회 변형에 노출, 결함 방치 | 기한을 두고 코드 수정으로 대체 |
| 점검을 자동 스캐너 결과로만 판단 | BOLA·업무 논리 미탐(False Negative) | 여러 역할 계정으로 수동 인가·업무 논리 시험 |
| Top 10 항목만 점검 범위로 정함 | 목록 밖 결함 누락 | ASVS 요구사항으로 범위, WSTG로 방법 |
| 점검 결과를 보고서로만 전달 | 같은 결함 재발 | 근본 원인별 공통 구성요소·회귀 테스트로 연결 |
| 모델 출력을 그대로 렌더링·실행 | XSS·주입·SSRF | 모델 출력도 외부 입력으로 검증·인코딩 |

점검 시 확인할 것: WAF·게이트웨이의 차단 모드와 예외 목록, 원 서버의 직접 노출 여부, 인증된 자동 검사와 다중 역할 수동 시험의 범위, 발견사항의 재검사 기록, 반복 결함의 근본 원인 조치, 클라우드 메타데이터·5G SBI 토큰·AI 도구 호출처럼 영역별로 영향이 커지는 경로의 통제.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 WAF 운영 점검

| 항목 | 확인할 것 | 흔한 문제 |
|------|----------|-----------|
| 적용 범위 | 외부 노출 호스트·경로·API가 모두 WAF를 지나는가 | 새 하위 도메인·API 버전이 빠짐 |
| 원 서버 보호 | 원 서버가 경계 장비 출발지만 허용하는가, 경계 장비가 원 서버에 인증하는가 | 원 서버 공인 주소로 직접 접근 가능 |
| 모드 | 차단 모드인가, 탐지 전용 경로가 있다면 이유와 기한이 있는가 | 도입 이후 계속 탐지 전용 |
| 예외 | 예외가 경로·파라미터·규칙 단위로 좁은가, 소유자·사유·만료가 있는가 | 호스트 전체·규칙 그룹 전체 예외 |
| 검사 한도 | 본문 크기·검사 깊이 한도를 넘는 요청을 어떻게 처리하는가 | 한도 초과분을 검사 없이 통과 |
| 해석 일치 | 인코딩·중복 파라미터·본문 형식을 애플리케이션과 같게 해석하는가 | WAF와 애플리케이션의 해석 차이 |
| 로그 | 차단·탐지 기록이 SIEM(Security Information and Event Management)으로 가고 애플리케이션 로그와 요청 ID로 이어지는가 | 경계 로그만 따로 보관 → [Security Logging](../security-operations/security-logging.md) |
| 시험 | 규칙 변경 후 정상 요청 회귀 시험과 공격 요청 차단 시험을 하는가 | 변경 후 오탐으로 서비스 장애 |

### 5.2 WSTG 4.2 시험 범주와 문서 대응

| WSTG 4.2 범주 | 주로 연결되는 문서 |
|---------------|-------------------|
| Information Gathering | [Web Security Fundamentals](web-security-fundamentals.md) |
| Configuration and Deployment Management Testing | [Browser Security Model](browser-security-model.md), [File & Parser Attacks](file-parser-attacks.md) |
| Identity Management Testing | [Identity Fundamentals](../pki-identity/identity-fundamentals.md) |
| Authentication Testing | [Authentication Methods](../pki-identity/authentication-methods.md), [Identity Attacks](../pki-identity/identity-attacks.md) |
| Authorization Testing | [Authorization Attacks](../access-control/authorization-attacks.md), [API Security](api-security.md) |
| Session Management Testing | [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), [Request Forgery — CSRF·SSRF](request-forgery.md) |
| Input Validation Testing | [Injection](injection.md), [Cross-Site Scripting](cross-site-scripting.md), [Request Forgery — CSRF·SSRF](request-forgery.md), [File & Parser Attacks](file-parser-attacks.md) |
| Testing for Error Handling | [Secure Coding 3.4 오류 처리와 로깅](../secure-development/secure-coding.md#34-오류-처리와-로깅) |
| Testing for Weak Cryptography | [TLS Overview](../cryptography/tls-overview.md), [Cryptography in Practice](../cryptography/cryptography-in-practice.md) |
| Business Logic Testing | [Business Logic & Automated Threats](business-logic-automated-threats.md) |
| Client-side Testing | [Cross-Site Scripting](cross-site-scripting.md), [Browser Security Model](browser-security-model.md) |
| API Testing | [API Security](api-security.md) |

- 범주 이름은 WSTG 4.2 기준이다. 대응 문서는 이 지식베이스의 정리이며 WSTG가 정한 것이 아니다.

### 5.3 문서별 핵심 점검 질문

| 문서 | 핵심 질문 |
|------|----------|
| [Web Security Fundamentals](web-security-fundamentals.md) | 공격 표면 목록(호스트·경로·API·역할)이 있고, 신뢰 경계(Trust Boundary) 밖의 헤더 값을 믿지 않는가 |
| [Browser Security Model](browser-security-model.md) | CORS(Cross-Origin Resource Sharing) 허용 Origin이 목록으로 제한되고, CSP·HSTS·클릭재킹 방어·쿠키 속성이 설정되었는가 |
| [Injection](injection.md) | 모든 질의·명령이 매개변수화되거나 허용 목록으로 제한되는가 |
| [Cross-Site Scripting](cross-site-scripting.md) | 출력 맥락별 인코딩·자동 이스케이프가 기본이고, 예외 사용처가 관리되는가 |
| [Request Forgery — CSRF·SSRF](request-forgery.md) | 상태 변경 요청에 CSRF 방어가 있고, 서버 측 요청의 목적지가 검증·고정되는가 |
| [File & Parser Attacks](file-parser-attacks.md) | 업로드 저장·제공 위치가 분리되고, 경로 확인·XML 파서 설정·역직렬화 제한이 있는가 |
| [API Security](api-security.md) | 모든 API가 인벤토리에 있고, 객체·속성·기능 인가와 자원 한도가 적용되는가 |
| [Business Logic & Automated Threats](business-logic-automated-threats.md) | 민감한 업무 흐름의 상태 전이·동시성·자동화 대응이 서버에서 강제되는가 |

## 관련 문서

- 이전: [Business Logic & Automated Threats](business-logic-automated-threats.md)
- 검사 기법: [Security Testing](../secure-development/security-testing.md)
- 개발 보안 점검: [Secure Development in Practice](../secure-development/secure-development-in-practice.md)
- 운영 적용: [Security Operations in Practice](../security-operations/security-operations-in-practice.md)
- 로드맵: [Web & Application Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP ASVS 5.0, OWASP WSTG 4.2 | 점검 기준과 시험 범주 |
| OWASP Top 10:2025, OWASP API Security Top 10 2023 | 우선순위와 분류 |
| OWASP CRS, OWASP Virtual Patching Cheat Sheet | WAF 규칙 집합과 가상 패치 |
| *NIST SP 800-53 Rev. 5* | 런타임 애플리케이션 자체 보호 통제 |
| *PCI DSS v4.0.1* | 공개 웹 애플리케이션의 자동화된 공격 탐지·차단 요구 |
| *3GPP TS 29.500*, *3GPP TS 23.501*, *3GPP TS 29.510*, *3GPP TS 33.501 V19.7.0 (Release 19)* | SBI 구조, Subscribe-Notify, NRF, SEPP·보안 |
| OWASP LLM Top 10 2026, W3C *Content Security Policy Level 3* | AI 애플리케이션의 출력 처리, CSP 지시어 |
| 이 하위 영역의 [01](web-security-fundamentals.md)~[08](business-logic-automated-threats.md) 문서 | 영역별 적용과 점검 질문 |

- 계층별 역할 비교, 점검 절차, 발견사항 예, 영역별 적용 표는 위 자료와 앞선 문서를 재구성한 해설이다.
