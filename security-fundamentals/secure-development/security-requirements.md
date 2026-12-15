# Security Requirements

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, ISO/IEC=국제표준화기구/국제전기기술위원회, 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

보안 요구사항은 **소프트웨어가 무엇을 막아야 하고, 어떤 보안 동작을 해야 하는지를 개발·테스트 가능한 문장으로 적은 것**이다.
"안전해야 한다"는 요구사항이 아니다. "관리자 기능은 MFA(Multi-Factor Authentication)를 완료한 세션에서만 호출할 수 있다"처럼 구현할 수 있고 통과·실패를 판정할 수 있어야 요구사항이다.

집을 지을 때 "튼튼하게"라고만 주문하면 시공사마다 다르게 짓는다. "현관문은 잠금장치 2개, 창문은 외부에서 열 수 없게"처럼 적어야 시공하고 검수할 수 있다.

보안 요구사항이 없으면 개발자는 무엇을 만들어야 하는지 모르고, 테스트는 무엇을 확인해야 하는지 모르며, 출시 판단은 감에 의존한다.
그래서 보안 요구사항은 [Secure Development Fundamentals 3.1 단계별 보안 활동](secure-development-fundamentals.md#31-단계별-보안-활동)의 첫 단계이자, 뒤따르는 Secure Coding·테스트·출시 판단의 기준이 된다.

이 문서는 네 가지를 다룬다.
- 보안 요구사항을 어디서 어떻게 도출하는가 ([3.1 요구사항의 출처](#31-요구사항의-출처), [3.2 요구사항 도출 절차](#32-요구사항-도출-절차))
- 공격자 관점의 오용 사례(Misuse Case)를 어떻게 쓰는가 ([3.3 오용 사례](#33-오용-사례))
- OWASP ASVS 검증 수준(Verification Level)을 어떻게 고르는가 ([3.4 OWASP ASVS와 검증 수준](#34-owasp-asvs와-검증-수준))
- 요구사항을 테스트와 어떻게 연결하는가 ([3.6 요구사항과 테스트 연결](#36-요구사항과-테스트-연결))

## 2. 배경 / 원리 (Why & How)

### 2.1 좋은 보안 요구사항의 조건

| 조건 | 나쁜 예 | 좋은 예 |
|------|---------|---------|
| 구체적 | 비밀번호를 안전하게 저장한다 | 비밀번호는 승인된 비밀번호 해시 함수(Hash Function)와 사용자별 Salt로 저장하고, 원문·가역 암호문으로 저장하지 않는다 |
| 검증 가능 | 무차별 대입(Brute Force)을 막는다 | 같은 계정에 연속 실패가 기준 횟수를 넘으면 지연·추가 확인을 적용하고, 그 동작을 테스트로 확인한다 |
| 범위가 분명 | 모든 데이터를 암호화한다 | 개인정보 필드는 저장 시 암호화(Encryption at Rest)하고, 외부 구간 통신은 TLS(Transport Layer Security)로 보호한다 |
| 근거가 있음 | (근거 없음) | 위협 모델의 "계정 탈취(Account Takeover)" 위협, 규제의 접근 기록 의무에서 도출 |
| 추적 가능 | (번호 없음) | 고유 ID를 붙여 설계·코드·테스트·증거와 연결 |

- 요구사항은 "무엇을"을 적고, "어떻게"는 가능한 한 설계에 맡긴다. 다만 조직이 특정 라이브러리·알고리즘을 표준으로 정했다면 요구사항에 명시할 수 있다.
- 수치 기준(실패 횟수, 세션 만료 시간 등)은 조직 정책이나 참조 표준에서 가져와 적는다. 근거 없는 숫자를 지어내지 않는다.

### 2.2 기능 요구사항과 비기능 요구사항

| 종류 | 의미 | 예 |
|------|------|----|
| 보안 기능 요구사항(Functional Requirements) | 시스템이 제공해야 하는 보안 기능 | 로그인, MFA, 권한 관리 화면, 감사 로그 조회 |
| 보안 품질(비기능) 요구사항 | 모든 기능이 지켜야 하는 성질 | 모든 입력은 서버에서 검증, 모든 API(Application Programming Interface)는 인가(Authorization) 검사 후 처리, 오류 응답에 내부 정보 미포함 |
| 제약 | 설계·구현 선택을 제한하는 조건 | 승인된 암호 라이브러리만 사용, 특정 지역에만 데이터 저장 |

- 보안 기능은 화면과 기능 명세에 드러나 빠뜨리기 어렵다. 보안 품질 요구사항은 기능 명세에 드러나지 않아 쉽게 빠진다.
- 보안 요구사항이 빠지거나 충분히 구체화되지 않으면 설계·구현·운영 단계에서 통제가 빠지거나 잘못 적용될 수 있다. 취약점(Vulnerability)의 원인은 요구사항 누락 외에도 설계 결함, 구현 결함, 구성 오류, 운영 문제, 공급망(Supply Chain) 문제 등 여러 가지다. 그래서 보안 요구사항은 기능 요구사항과 함께 초기부터 정의하고 설계·구현·검증 단계에서 추적한다.

## 3. 상세 (Details)

### 3.1 요구사항의 출처

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["데이터 분류"] --> R["보안 요구사항"]
    T["위협 모델"] --> R
    L["규제·계약"] --> R
    S["표준·기준<br>ASVS 등"] --> R
    P["조직 정책"] --> R
    I["과거 사고·취약점"] --> R
    R --> A["설계·구현"]
    R --> V["테스트·검증"]
```

텍스트 설명: 보안 요구사항은 하나의 출처에서 나오지 않는다. 데이터 분류(Data Classification), 위협 모델, 규제·계약, ASVS 같은 표준, 조직 정책, 과거 사고와 취약점에서 모아 하나의 목록으로 정리하고, 그 목록이 설계·구현과 테스트·검증의 기준이 된다.

| 출처 | 얻는 것 | 예 |
|------|---------|----|
| 데이터 분류 | 데이터별 보호 수준 | 개인정보·결제정보 필드의 암호화·마스킹·보존 기간(Retention Period) |
| 위협 모델 | 이 시스템 고유의 위협에 대한 대응 | 결제 금액 변조 위협 → 서버 측 금액 재계산 → [Threat Modeling](../threat-modeling/README.md) |
| 규제·계약 | 법적·계약상 의무 | 접근 기록 보관, 개인정보 처리 제한, 고객 계약의 보안 조항 |
| 표준·기준 | 일반적으로 필요한 통제의 목록 | OWASP ASVS, 모바일은 OWASP MASVS(Mobile Application Security Verification Standard) |
| 조직 정책 | 사내 공통 기준 | 사내 인증 시스템 연동, 승인된 암호 알고리즘 목록 |
| 과거 사고·취약점 | 반복을 막는 요구사항 | 같은 유형 취약점이 반복된 기능에 추가 검증 요구 |

- 표준 목록만 쓰면 이 시스템 고유의 업무 논리(Business Logic) 위협(쿠폰 중복 사용, 금액 변조)을 놓친다. 위협 모델만 쓰면 기본 통제를 빠뜨린다. 두 출처를 함께 쓴다.

### 3.2 요구사항 도출 절차

| 단계 | 할 일 | 산출물 |
|------|------|--------|
| 1. 범위 | 시스템 경계, 사용자 유형, 외부 연동, 처리 데이터 확인 | 범위 정의 |
| 2. 분류 | 데이터와 기능의 민감도 분류 | 데이터·기능 분류표 |
| 3. 기준선(Baseline) | 민감도에 맞는 ASVS 수준과 조직 정책 선택 | 기본 요구사항 목록 |
| 4. 고유 위협 | 위협 모델링과 오용 사례로 시스템 고유 요구사항 추가 | 추가 요구사항 |
| 5. 정리 | 중복 제거, ID 부여, 우선순위, 수용 기준(Acceptance Criteria) 작성 | 보안 요구사항 목록 |
| 6. 합의 | 제품 책임자·개발·보안 담당 검토, 제외 항목은 사유와 승인 기록 | 승인된 목록, 제외 기록 |

- 애자일 개발에서는 이 절차를 한 번에 끝내지 않는다. 기준선은 프로젝트 초기에 정하고, 고유 요구사항은 기능마다 사용자 스토리(User Story)의 수용 기준으로 추가한다.
- 기준선에서 제외한 요구사항은 그 이유와 승인자를 기록한다. 제외는 잔여 위험(Residual Risk)의 수용이다 → [Risk Treatment](../threat-modeling/risk-treatment.md).

### 3.3 오용 사례

일반 사용 사례(Use Case)가 "정상 사용자가 무엇을 하는가"라면, 오용 사례(Misuse Case)는 **"공격자가 무엇을 하려 하는가"** 를 같은 형식으로 적은 것이다. 비슷한 개념으로 Abuse Case가 있다. 자료에 따라 두 용어를 구분하기도 하지만, 공격자 관점의 부적절한 사용을 표현하는 유사한 개념으로 혼용되는 경우도 많다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자"] --> UC["비밀번호 재설정"]
    X["공격자"] --> MC["남의 계정<br>재설정 시도"]
    MC -->|"위협"| UC
    RQ["요구사항<br>재설정 토큰 1회용·만료<br>계정 존재 여부 미노출"] -->|"완화"| MC
```

텍스트 설명: 사용자의 "비밀번호 재설정" 사용 사례에 대해, 공격자의 "남의 계정 재설정 시도"라는 오용 사례가 그 기능을 위협한다.
이 오용 사례를 완화하는 요구사항(1회용·만료되는 재설정 토큰, 계정 존재 여부를 응답으로 드러내지 않음)이 도출된다.

**작성 방법**

1. 중요한 사용 사례(로그인, 결제, 권한 변경, 파일 업로드, 데이터 내보내기)를 고른다.
2. 각 사례마다 "공격자라면 이 기능으로 무엇을 하려 할까"를 묻는다. STRIDE(Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) 같은 분류를 질문 목록으로 쓰면 빠뜨림이 줄어든다 → [STRIDE](../threat-modeling/stride.md).
3. 오용 사례마다 막아야 할 결과와 완화 요구사항을 적는다.
4. 완화 요구사항을 시험할 수 있는 입력·행위·예상 결과(거부·차단·안전한 실패)로 구체화해 테스트 시나리오로 바꾼다. 오용 사례는 이렇게 구체화한 **부정 테스트(Negative Test)** 로 검증한다.

| 사용 사례 | 오용 사례 | 완화 요구사항 |
|-----------|-----------|---------------|
| 주문 결제 | 요청의 금액·수량 변조 | 금액은 서버에서 다시 계산, 클라이언트 값 불신 |
| 쿠폰 사용 | 같은 쿠폰을 동시 요청으로 여러 번 사용 | 쿠폰 사용을 원자적으로 처리, 1회 사용 보장 |
| 파일 업로드 | 실행 파일·초대형 파일 업로드 | 허용 형식·크기 제한, 저장 위치에서 실행 불가 |
| 다른 사용자 주문 조회 | 주문 ID를 바꿔 남의 주문 조회 | 객체마다 소유자 인가 검사 → [Authorization Attacks](../access-control/authorization-attacks.md) |

### 3.4 OWASP ASVS와 검증 수준

OWASP ASVS(Application Security Verification Standard)는 **웹 애플리케이션과 웹 서비스의 보안 요구사항을 검증 가능한 형태로 체계화한 표준**이다. 보안 요구사항 정의, 개발 과정의 보안 기준, 보안 테스트·검증, 외주·조달의 보안 기준으로 쓸 수 있다. 이 문서는 ASVS 5.0을 기준으로 한다.

ASVS는 요구사항을 세 수준으로 나눈다.

| 수준 | 성격 | 적합한 대상 |
|------|------|------------|
| Level 1 | 최소 출발점. 일반적인 공격을 막는 기본적이고 중요한 첫 번째 방어 계층 | 모든 애플리케이션의 출발점 |
| Level 2 | 대부분의 애플리케이션이 목표로 삼아야 하는 수준. 일반적인 공격에 대한 더 깊은 보호와 덜 흔한 공격에 대한 방어 포함 | 민감한 데이터·중요한 업무를 다루는 대부분의 애플리케이션 |
| Level 3 | 가장 높은 보안 수준을 추구하는 경우. 심층 방어(Defense in Depth)와 구현이 까다로운 추가 통제 포함 | 결제·의료·핵심 기반 시설(Critical Infrastructure)처럼 침해 영향이 매우 큰 애플리케이션 |

- 수준은 누적된다. Level 2를 달성하려면 Level 1과 Level 2의 요구사항을, Level 3은 Level 1~3의 요구사항을 모두 충족해야 하며, 자기 수준보다 높은 수준의 요구사항은 권고로 남는다. 다만 요구사항마다 지정 수준이 하나씩 붙어 있어 모든 요구사항이 세 수준에 중복 표시되지는 않고, 같은 주제라도 상위 수준에서 더 엄격한 조건의 요구사항이 따로 있거나 상위 수준에서 상대적 중요도가 낮아지는 요구사항이 있다(예: 비밀번호 요구사항은 상위 수준에서 다중 인증 요구가 더 중요해짐).
- ASVS 5.0에서는 Level 1도 외부 침투 시험(Penetration Testing)만으로 검증할 수 있다고 보장하지 않는다. 문서·설계 정보·소스 코드 접근이 필요한 요구사항이 있다. 이전 판(4.0)의 "Level 1은 블랙박스(Black-box) 침투 시험으로 검증할 수 있는 수준"이라는 설명은 5.0에는 맞지 않는다.
- ASVS는 조직이 위험에 맞게 맞춤화(해당 없는 장 제외, 요구사항 조정)하는 것을 허용한다. 이 맞춤화로 관리자 기능이나 결제·개인정보 처리 기능처럼 민감한 부분에 더 높은 수준의 요구사항을 적용할 수 있다. 이는 ASVS의 수준 정의 자체가 아니라 조직이 ASVS를 바탕으로 기준을 조정하는 방식이다.
- ASVS는 일반적인 기준선이다. 이 시스템 고유의 업무 논리 위협은 [3.3 오용 사례](#33-오용-사례)와 위협 모델로 보완한다.
- ASVS를 그대로 전부 요구사항으로 넣으면 해당 없는 항목이 많아진다. 적용 범위를 정하고, 해당 없음은 사유를 적는다.

### 3.5 사용자 스토리와 수용 기준

애자일 개발에서는 보안 요구사항을 사용자 스토리의 **수용 기준(Acceptance Criteria)** 으로 적으면 개발 흐름에서 빠지지 않는다.

```text
스토리: 사용자로서 비밀번호를 잊었을 때 재설정할 수 있다.

보안 수용 기준:
- 재설정 토큰은 암호학적으로 안전한 난수로 충분한 길이로 만들고, 정해진 시간 후 만료된다(만료 시간은 조직 정책 값).
- 토큰은 한 번 사용하면 즉시 무효가 된다.
- 계정 존재 여부와 관계없이 같은 응답 메시지와 비슷한 응답 시간을 돌려준다.
- 변경 완료 후 기존 세션은 정책에 따라 무효화한다. 계정 침해가 의심되는 복구라면 기존 세션과 사용하지 않은 복구 토큰을 무효화한다.
- 변경 완료 사실을 등록된 안전한 채널로 사용자에게 알린다.
- 재설정 요청·검증·변경·세션 무효화 결과를 감사 로그에 남기되, 비밀번호와 원본 토큰은 기록하지 않는다.
```

- 토큰·응답·세션·알림 기준은 OWASP Forgot Password Cheat Sheet의 권고를 따른 것이다. 감사 로그 기준은 그 Cheat Sheet의 직접 권고가 아니라 일반적인 보안 운영(Security Operations) 통제로 덧붙였다.
- 보안 수용 기준을 완료 정의(Definition of Done)와 함께 관리하면, 기준을 통과하지 못한 스토리는 완료로 처리되지 않는다.

### 3.6 요구사항과 테스트 연결

요구사항은 테스트로 확인될 때 의미가 있다. 요구사항마다 **어떻게 검증할지**를 함께 정한다.

| 요구사항 | 검증 방법 | 증거 |
|----------|-----------|------|
| 모든 API는 인가 검사 후 처리 | 다른 사용자 토큰으로 접근하는 자동 테스트, 코드 리뷰 | 테스트 결과, 리뷰 기록 |
| 질의는 매개변수화 | 정적 분석(Static Analysis) 규칙, 코드 리뷰 | 분석 결과 |
| 재설정 토큰 1회용 | 같은 토큰 재사용 테스트 | 테스트 결과 |
| 오류 응답에 내부 정보 미포함 | 동적 분석(Dynamic Analysis), 오류 유발 테스트 | 스캔 결과 |
| 관리자 기능 MFA 필수 | MFA 미완료 세션으로 호출하는 테스트 | 테스트 결과 |

- 검증 방법이 정해지지 않은 요구사항은 대개 너무 모호하다. 다시 써야 한다는 신호다.
- 자동 테스트로 만들 수 있는 요구사항은 회귀 테스트(Regression Test)에 넣어 매 빌드마다 확인한다. 한 번 고친 취약점이 다시 생기는 것을 막는다.
- 도구별로 확인하기 쉬운 요구사항은 다르다. 어떤 방법으로 검증할지는 [Security Testing](security-testing.md)에서 다룬다.

### 3.7 어디에 쓰이는가

| 영역 | 보안 요구사항 예 |
|------|-----------------|
| Web·API | ASVS 기반 기준선, 객체 단위 인가, 입력 검증(Input Validation), 세션 관리(Session Management) → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 저장소 비공개 기본값, 저장 시 암호화, 관리 API 접근 제한, 데이터 저장 지역 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 3GPP는 네트워크 제품 유형마다 SCAS(Security Assurance Specification)를 두어 그 제품의 보안 요구사항과 평가 기준을 정의한다. 일반적인 보안 보증 요구사항(Security Assurance Requirements)은 *3GPP TS 33.117*이 다룬다 → [5G Security](../../5g-security/README.md) |
| AI | 프롬프트 인젝션(Prompt Injection) 대응, 모델 출력의 검증, 도구 실행 권한 제한, 학습 데이터(Training Data) 출처 관리 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| "안전해야 한다" 같은 모호한 요구사항 | 구현·테스트 기준 없음, 출시 판단이 감에 의존 | 구체적·검증 가능한 문장, 수용 기준 |
| 보안 기능만 적고 품질 요구사항을 빠뜨림 | 모든 기능에 걸친 입력 검증·인가 누락 | 보안 품질 요구사항을 기준선으로 별도 관리 |
| 표준 목록만 사용 | 업무 논리 결함(금액 변조, 중복 사용) 누락 | 위협 모델과 오용 사례로 고유 요구사항 추가 |
| ASVS 전체를 무조건 복사 | 해당 없는 항목 다수, 형식적 준수 | 적용 범위와 수준 선택, 해당 없음 사유 기록 |
| 요구사항에 검증 방법이 없음 | 구현 여부를 확인하지 못함 | 요구사항마다 검증 방법·증거 지정 |
| 요구사항 ID가 없음 | 설계·코드·테스트와 추적 불가 | ID 부여, 추적표(Traceability Matrix) |
| 제외한 요구사항의 기록이 없음 | 누가 왜 위험을 받아들였는지 모름 | 제외 사유와 승인자 기록 |
| 요구사항을 프로젝트 초기에만 작성 | 새 기능·변경의 보안 요구 누락 | 스토리마다 보안 수용 기준 |
| 근거 없는 수치 기준 | 과도하거나 부족한 통제 | 조직 정책·참조 표준에서 수치 인용 |

점검 시 확인할 것: 보안 요구사항 목록의 존재와 출처(데이터 분류·위협 모델·규제·표준), 선택한 ASVS 수준과 적용 범위, 오용 사례 작성 여부, 요구사항 ID와 추적표, 요구사항별 검증 방법과 증거, 제외 항목의 사유와 승인 기록, 스토리 단위 보안 수용 기준.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 ASVS 5.0의 구성

ASVS 5.0은 요구사항을 다음과 같은 주제의 장(Chapter)으로 묶는다.

| 묶음 | 장 |
|------|----|
| 입력·출력 | Encoding and Sanitization, Validation and Business Logic, File Handling |
| 프런트엔드·API | Web Frontend Security, API and Web Service, WebRTC |
| 신원(Identity)·세션·인가 | Authentication, Session Management, Authorization, Self-contained Tokens, OAuth and OIDC |
| 암호·통신·데이터 | Cryptography, Secure Communication, Data Protection |
| 구성·코드·로깅 | Configuration, Secure Coding and Architecture, Security Logging and Error Handling |

- 묶음은 이 문서의 정리이고, ASVS의 공식 분류는 장 단위다.
- 각 요구사항에는 적용 수준(1~3)이 표시되어 있다. 선택한 수준 이하의 요구사항이 기준선이 된다.
- ASVS 요구사항을 문서·점검 보고서·도구에서 인용할 때는 판이 포함된 식별자(예: `v5.0.0-1.2.5` 형식)를 쓰도록 OWASP가 권고한다. 판에 따라 요구사항 번호와 내용이 바뀌고, 판이 없는 식별자는 최신판을 가리키는 것으로 보기 때문에 오래된 보고서의 기준이 불분명해진다.
- 관련 개념: 인증은 [Authentication Methods](../pki-identity/authentication-methods.md), 세션은 [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md), 토큰은 [Token Security](../pki-identity/token-security.md), OAuth·OIDC(OpenID Connect)는 [OAuth 2.0 & OIDC](../pki-identity/oauth2-oidc.md), 인가는 [Access Control](../access-control/README.md).

### 5.2 요구사항 공학 방법론

| 방법 | 내용 |
|------|------|
| 오용 사례(Misuse Case) | 사용 사례를 확장해 시스템을 악의적·부적절하게 쓰는 행위를 표현하고 보안 요구사항을 도출하는 방법. Guttorm Sindre와 Andreas L. Opdahl이 체계화했다 |
| Abuse Case | 공격자가 시스템을 악용하는 상호작용을 기술하는 방법. Gary McGraw, Paco Hope 등이 소프트웨어 보안 실천에 적용해 소개했다(용어를 처음 만들었다는 뜻은 아니다) |
| SQUARE(Security Quality Requirements Engineering) | 카네기멜런대 SEI(Software Engineering Institute)가 개발한 보안 요구사항 공학 방법론. 9단계 절차로 프로젝트 초기에 보안 요구사항을 도출·분류·우선순위화하고 이해관계자(Stakeholder)와 검토·합의한다 |
| *ISO/IEC 27034* | 조직 수준의 ONF(Organization Normative Framework)에 모은 애플리케이션 보안 통제(Security Control)를, 애플리케이션 수준의 ANF(Application Normative Framework)에서 그 애플리케이션의 위험과 환경에 맞게 선택·적용하고 결과와 검증 증거를 기록하는 관리 체계 |
| *NIST SP 800-160 Vol. 1 Rev. 1* (Engineering Trustworthy Secure Systems) | 이해관계자의 보호 필요(Protection Needs)와 보안 요구사항을 도출하고 이를 시스템 보안 요구사항으로 구체화하는 시스템 보안 공학(Systems Security Engineering) 과정 |

### 5.3 추적표

점검과 감사에서는 요구사항이 끝까지 이어지는지 **추적표(Traceability Matrix)** 로 확인한다.

| 요구사항 ID | 출처 | 설계 | 구현 | 검증 | 증거 | 상태 |
|-------------|------|------|------|------|------|------|
| SR-012 | 위협 모델: 주문 조회 권한 우회 | 주문 서비스의 소유자 확인 | 인가 미들웨어 | 다른 사용자 토큰 테스트 | 테스트 결과 | 통과 |
| SR-031 | ASVS (선택 수준) | 공통 오류 처리기 | 오류 응답 필터 | 동적 분석 | 스캔 결과 | 통과 |
| SR-044 | 규제: 접근 기록 | 감사 로그 서비스 | 로그 기록 | 로그 항목 확인 | 로그 샘플 | 예외 승인(만료 기한 있음) |

- 끊긴 지점이 빈틈이다. 출처는 있으나 설계가 없으면 반영 누락, 구현은 있으나 검증이 없으면 확인 누락, 검증은 있으나 증거가 없으면 증명 누락이다.
- 위 ID 형식과 열 구성은 예시다. 조직의 요구사항 관리 도구에 맞춘다.

## 관련 문서

- 이전: [SSDF & Maturity Models](ssdf-maturity-models.md)
- 다음: [Secure Coding](secure-coding.md)
- 위협에서 요구사항으로: [Threat Modeling Fundamentals](../threat-modeling/threat-modeling-fundamentals.md), [STRIDE](../threat-modeling/stride.md)
- 제외 요구사항과 위험 수용(Risk Acceptance): [Risk Treatment](../threat-modeling/risk-treatment.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP ASVS 5.0 | 검증 수준, 장 구성, 요구사항 형식 |
| OWASP MASVS | 모바일 요구사항 기준 (같은 프로젝트의 MASTG(Mobile Application Security Testing Guide)는 테스트 방법을 다룬다) |
| OWASP Forgot Password Cheat Sheet | 비밀번호 재설정 수용 기준 |
| Sindre·Opdahl, "Eliciting Security Requirements with Misuse Cases" | 오용 사례 방법 |
| Hope·McGraw·Antón, "Misuse and Abuse Cases: Getting Past the Positive" | Abuse Case의 소프트웨어 보안 적용 |
| SEI SQUARE | 보안 요구사항 공학 방법론 |
| *ISO/IEC 27034*, *NIST SP 800-160 Vol. 1 Rev. 1* | 요구사항 관리와 시스템 보안 공학 |
| *3GPP TS 33.117* | 5G 일반 보안 보증 요구사항 |
