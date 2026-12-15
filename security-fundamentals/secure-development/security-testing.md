# Security Testing

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, IR=NIST 내부·기관 간 보고서, OWASP=Open Worldwide Application Security Project, OASIS=구조화 정보 표준 발전 기구

## 1. 개요 (What)

보안 테스트(Security Testing)는 **소프트웨어에 보안 결함이 있는지 코드·실행 동작·구성요소·사람의 분석으로 확인하는 활동**이다.
방법마다 보는 대상이 달라, 한 가지 방법으로는 모든 결함을 찾을 수 없다.

건강검진에 비유하면 이해가 쉽다.

| 건강검진 | 보안 테스트 | 보는 것 |
|----------|------------|--------|
| 혈액·소변 검사 | SAST(Static Application Security Testing) | 실행하지 않은 코드 |
| 체력 측정 | DAST(Dynamic Application Security Testing) | 실행 중인 애플리케이션의 외부 반응 |
| 내시경 | IAST(Interactive Application Security Testing) | 실행 중 애플리케이션 내부 |
| 가족력·복용 약 확인 | SCA(Software Composition Analysis) | 가져다 쓴 구성요소 |
| 운동 부하 검사 | Fuzzing | 비정상·변형 입력에 대한 반응 |
| 전문의 진찰 | 수동 리뷰·침투 시험(Penetration Testing) | 사람의 맥락 분석 |

이 문서는 세 가지를 다룬다.
- 방법별로 어떻게 동작하고 어디에 강한가 ([3.1 SAST](#31-sast)~[3.6 침투 테스트와 수동 리뷰](#36-침투-테스트와-수동-리뷰))
- 오탐(False Positive)과 미탐(False Negative)을 어떻게 다루는가 ([2.2 오탐과 미탐](#22-오탐과-미탐))
- 결과를 어떻게 분류하고 수정까지 이어 가는가 ([3.8 결과 분류와 수정 흐름](#38-결과-분류와-수정-흐름))

방법별 한계의 요약은 [Secure Development 1.3 결함을 찾는 방법의 지도](README.md#13-결함을-찾는-방법의-지도)에 있다. 무엇을 검증할지(요구사항)는 [Security Requirements](security-requirements.md), 구성요소·SBOM 관리는 [Software Supply Chain Security](software-supply-chain.md), 파이프라인 안의 배치 보안은 [CI/CD Pipeline Security](cicd-pipeline-security.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 여러 방법을 조합하는가

- **보는 대상이 다르다.** 코드만 보는 방법은 실행 환경의 설정을 모르고, 외부에서만 보는 방법은 도달하지 못한 코드를 모른다.
- **결함 종류가 다르다.** 질의 문자열 연결처럼 코드 패턴으로 드러나는 결함도 있고, 결제 단계 건너뛰기처럼 업무 맥락을 알아야 보이는 결함도 있다.
- **비용과 속도가 다르다.** 자동 검사는 매 변경마다 돌릴 수 있고, 침투 시험은 비싸지만 깊다.

*NIST IR 8397*은 개발자가 소프트웨어를 검증할 때 위협 모델링(Threat Modeling), 자동 테스트(Automated Testing), 정적 분석(Static Analysis), 하드코딩된 비밀 정보 탐지(Review for Hardcoded Secrets), Fuzzing, 웹 애플리케이션 스캐너 등 여러 기법을 **조합**하도록 권고한다([5.1 NIST IR 8397의 검증 기법](#51-nist-ir-8397의-검증-기법)).

### 2.2 오탐과 미탐

| 구분 | 의미 | 결과 |
|------|------|------|
| 오탐(False Positive) | 결함이 아닌데 결함으로 보고 | 확인 시간 낭비, 경고 무시 습관 |
| 미탐(False Negative) | 결함인데 보고하지 않음 | 결함이 그대로 출시 |
| 정탐(True Positive) | 실제 결함을 보고 | 수정 대상 |

- 오탐과 미탐은 함께 움직이는 경향이 있다. 규칙을 넓히면 더 많이 찾지만 오탐이 늘고, 좁히면 오탐이 줄지만 놓치는 것이 생긴다.
- 오탐이 많으면 개발자가 도구를 믿지 않게 된다. 도구 도입 초기에는 경고만 내는 단계에서 규칙을 조정하고, 정확도가 확인된 규칙부터 차단 기준으로 쓴다.
- **"도구가 아무것도 찾지 못했다"는 "결함이 없다"가 아니다.** 도구가 보지 못하는 범위가 있다.

## 3. 상세 (Details)

### 3.1 SAST

SAST는 실행하지 않은 소스 코드·바이트코드를 분석한다. 대표 방식은 **오염 분석(Taint Analysis)** 이다. 신뢰할 수 없는 데이터가 들어오는 지점(Source)에서 변수·함수를 거쳐(Propagation) 질의 실행·명령 실행·HTML 출력 같은 민감한 작업(Sink)까지 어떻게 전달되는지 추적한다. 그 Sink의 문맥에 맞는 검증·정제·인코딩 또는 매개변수화가 적용되지 않은 흐름을 잠재적 취약점(Vulnerability)으로 보고한다.

- Sink에 도달했다고 모두 취약한 것은 아니다. 예를 들어 입력이 준비된 질의(Prepared Statement)의 바인딩 값으로 전달되면 SQL(Structured Query Language) Injection으로 판단하지 않는다.
- Sanitizer가 있는지만이 아니라 그 Sink에 맞는 처리인지가 중요하다. 도구마다 Source·Sink·Sanitizer를 정의하고 인식하는 방식이 달라, 사내 공통 함수를 등록하지 않으면 오탐·미탐이 생긴다.

| 항목 | 내용 |
|------|------|
| 잘 찾는 것 | 위험한 함수 사용, 검증 없는 입력 흐름(Injection 계열), 하드코딩된 비밀, 안전하지 않은 API 사용 |
| 한계가 생기기 쉬운 부분 | 실행 환경의 설정·런타임 동작은 충분히 반영하기 어렵고, 업무 맥락이 필요한 복잡한 인가(Authorization) 결함은 놓칠 수 있다. 프레임워크·생성 코드의 흐름을 따라가지 못하면 미탐이 생긴다 |
| 배치 | IDE(Integrated Development Environment) 플러그인, PR(Pull Request)마다 변경분 분석, 정기 전체 분석 |
| 운영 | 프레임워크에 맞춘 규칙 조정, 사내 공통 Sanitizer를 도구에 등록, 오탐 처리는 사유와 함께 기록 |

- 비밀 정보 검사(Secret Scanning)는 SAST와 별도 도구인 경우가 많지만 같은 시점(커밋·PR)에 배치한다.

### 3.2 DAST

DAST는 실행 중인 애플리케이션에 요청을 보내고 응답을 분석한다. 화면을 따라가며(Crawling) 입력 지점을 찾고, 공격 형태의 입력을 넣어 반응을 본다.

| 항목 | 내용 |
|------|------|
| 잘 찾는 것 | 실제 응답에 드러나는 취약점, 보안 헤더·쿠키 속성 누락, 서버 설정 오류, 노출된 관리 페이지 |
| 한계가 생기기 쉬운 부분 | 테스트에서 도달하지 못한 기능·조건부 경로는 놓칠 수 있고, 소스 코드의 정확한 원인 위치는 파악하기 어렵다 |
| 배치 | 테스트·스테이징 환경 배포 후, API(Application Programming Interface)는 OpenAPI 명세를 입력으로 검사 |
| 운영 | 인증이 필요한 기능은 테스트 계정으로 로그인한 상태에서 검사(인증 검사(Authenticated Scan))해야 검사 대상에 들어간다. 역할별 계정 준비. 공개 페이지·인증 없는 API는 비인증 상태로도 검사 가능 |

- DAST의 화면 탐색(Spidering)과 능동 검사(Active Scan)는 실제 요청을 보낸다. 특히 능동 검사는 공격 형태의 입력을 보내 애플리케이션 데이터를 만들거나 바꾸거나 지울 수 있다. 격리된 테스트 환경과 테스트 데이터·계정으로 돌리고, 운영 환경 검사가 꼭 필요하면 승인과 일정 합의 후 범위를 제한한다. 이미 오간 요청·응답만 관찰하는 수동 검사(Passive Scan)는 영향이 상대적으로 작다.

### 3.3 IAST

IAST는 테스트 중인 애플리케이션 안에 계측 에이전트(Instrumentation Agent)를 넣어, 기능 테스트나 DAST가 실행되는 동안 내부 데이터 흐름을 관찰한다.

| 항목 | 내용 |
|------|------|
| 잘 찾는 것 | 실제로 실행된 경로의 입력 흐름과 그 원인 코드 위치 |
| 한계가 생기기 쉬운 부분 | 테스트에서 실행되지 않은 코드 경로·기능은 탐지하기 어렵다. 지원 언어·런타임이 제한될 수 있다 |
| 배치 | 자동 기능 테스트·QA(Quality Assurance) 환경 |
| 운영 | 기능 테스트 커버리지가 곧 IAST의 커버리지다. 테스트를 늘리면 함께 넓어진다 |

- 비슷한 계측 방식의 RASP(Runtime Application Self-Protection)는 운영 중 애플리케이션 내부의 실행 행위를 감시해 공격을 **막는** 보호 기능이고, IAST는 테스트 중에 결함을 **찾는** 기능이다. 목적은 다르지만 같은 에이전트 기술을 서로 다른 모드로 쓰는 제품도 있다.

### 3.4 SCA

SCA는 애플리케이션이 쓰는 오픈소스·외부 구성요소를 식별하고, 알려진 취약점과 라이선스를 확인한다.

| 항목 | 내용 |
|------|------|
| 잘 찾는 것 | 알려진 취약점(CVE:Common Vulnerabilities and Exposures 등)이 있는 구성요소, 간접 의존성(Transitive Dependency), 라이선스 문제, 유지보수가 끊긴 구성요소 |
| 한계가 생기기 쉬운 부분 | 직접 작성한 코드의 논리 결함과 아직 알려지지 않은 취약점은 직접 탐지하는 데 한계가 있다. 의존성 선언 파일을 기준으로 하는 SCA는 패키지 관리자를 거치지 않고 복사해 넣은 코드를 식별하지 못할 수 있다(일부 도구는 파일 지문·바이너리 분석으로 찾는다) |
| 배치 | 의존성 추가·변경 PR, 빌드, 출시 후에도 정기 재검사(새 취약점은 출시 후에 공개된다) |
| 운영 | 잠금 파일(Lock File)로 실제 설치 버전을 고정·분석, 일부 도구는 애플리케이션 코드에서 취약한 함수로 이어지는 호출 경로가 있는지(도달 가능성, Reachability) 분석 |

- 호출 경로가 있다는 것(Reachable)이 곧 공격자가 악용할 수 있다는 뜻은 아니다. 반대로 경로가 확인되지 않았다는 것도 분석 범위 안의 결과다.
- 출시 후 새로 공개된 취약점이 내 제품에 해당하는지 판단하고 공지하는 일은 [Vulnerability Response](vulnerability-response.md), 구성요소 목록(SBOM:Software Bill of Materials)의 관리는 [Software Supply Chain Security](software-supply-chain.md)에서 다룬다.

### 3.5 Fuzzing

Fuzzing은 비정상·변형 입력을 대량으로 자동 생성해 넣고, 충돌·멈춤·메모리 오류 같은 이상 동작을 찾는다.

| 방식 | 내용 |
|------|------|
| 변형 기반(Mutation-based) | 정상 입력 샘플을 조금씩 바꿔 넣는다 |
| 생성 기반(Generation-based) | 입력 형식(문법·프로토콜 명세)을 알고 그에 맞춰 입력을 만든다 |
| 커버리지 기반(Coverage-guided) | 실행 경로·코드 커버리지 정보를 보고, 새 경로를 연 입력을 골라 계속 변형해 점점 깊은 곳에 도달한다. libFuzzer, AFL++ 등 |

- 세 방식은 서로 배타적인 분류가 아니다. 커버리지 기반 도구는 대개 변형 기반 방식과 결합되어 있다.

- Fuzzing은 "무엇이 이상 동작인가"를 판정하는 기준(테스트 오라클(Test Oracle))이 있어야 효과가 있다. 충돌은 판정이 쉽고, 메모리 오류는 AddressSanitizer·UndefinedBehaviorSanitizer 같은 Sanitizer를 켜고 빌드한 바이너리로 돌리면 잘 드러난다. AddressSanitizer는 경계 밖 접근, 해제 후 사용, 이중 해제(Double Free) 등을 탐지한다.
- 파서, 파일 형식 처리, 네트워크 프로토콜 처리 코드에 특히 효과적이다. 업무·인가 결함은 상태 모델과 판정 기준을 따로 정의하지 않으면 일반적인 입력 기반 Fuzzing만으로는 찾기 어렵다.
- Google OSS-Fuzz는 오픈소스 프로젝트를 대상으로 Fuzzing을 지속적으로 수행하고, 발견한 보안 취약점과 안정성 결함을 프로젝트 개발자에게 보고하는 무료 서비스다.

### 3.6 침투 테스트와 수동 리뷰

침투 시험은 사람이 공격자 관점에서 시스템을 분석하고 실제로 공격을 시도해 결함과 그 영향을 확인한다.

| 항목 | 내용 |
|------|------|
| 잘 찾는 것 | 업무 논리·인가 결함, 여러 결함을 이은 공격 경로, 도구가 해석하지 못하는 맥락 |
| 한계가 생기기 쉬운 부분 | 정해진 범위·기간 안의 결과다. 범위 밖은 보지 않으며, 결과는 수행자의 역량에 따라 달라진다 |
| 시점 | 큰 기능 출시 전, 구조 변경 후, 정기 점검 |
| 준비 | 서면 승인, 범위·제외 대상·시간대·연락 체계를 정한 교전 규칙(RoE:Rules of Engagement), 테스트 계정 |

| 접근 | 테스터가 아는 것 |
|------|-----------------|
| 블랙박스(Black-box) | 외부에서 보이는 것만 |
| 그레이박스(Gray-box) | 계정·일부 문서 |
| 화이트박스(White-box) | 설계 문서·소스 코드 |

- 화이트박스·그레이박스는 내부 구조와 설계 정보를 활용해 특정 유형의 결함을 더 효율적으로 찾을 수 있다. *NIST SP 800-115*도 맞춤형 애플리케이션의 보안 결함을 찾는 데 화이트박스 기법이 블랙박스보다 효율적이고 비용 효과적인 경향이 있다고 설명한다. 다만 결함 발견 수는 대상, 범위, 테스터 역량, 수행 시간에 따라 달라지므로 어느 방식이 항상 더 많이 찾는다고 단정할 수 없다.
- 블랙박스는 "외부 공격자가 실제로 무엇을 할 수 있나"를 보여 주는 데 의미가 있다. 화이트박스는 외부 환경·배포·운영 과정의 문제를 놓칠 수 있다.
- 웹 애플리케이션 테스트 항목은 OWASP WSTG(Web Security Testing Guide), 요구사항 기반 검증은 OWASP ASVS(Application Security Verification Standard)를 기준으로 쓸 수 있다.
- 수동 보안 코드 리뷰의 초점은 [Secure Coding 3.8 코드 리뷰](secure-coding.md#38-코드-리뷰)에 있다.

### 3.7 파이프라인 배치

| 시점 | 방법 | 속도 요구 |
|------|------|----------|
| 코드 작성 중 | IDE의 SAST·비밀 검사 | 즉시 |
| 커밋·PR | 변경분 SAST, 비밀 검사, 의존성 변경 시 SCA | 수 분 이내 |
| 빌드 | 전체 SCA, SBOM 생성 | 빌드 시간 안 |
| 테스트 환경 배포 후 | DAST, IAST(기능 테스트와 함께), API 검사 | 수십 분~수 시간 |
| 정기(야간·주간) | 전체 SAST, 장시간 Fuzzing, 전체 DAST | 제한 적음 |
| 출시 전·정기 | 침투 시험, 수동 리뷰 | 일~주 |
| 운영 중 | 출시된 버전의 SCA 재검사 | 정기 |

- 빠른 검사는 앞쪽에, 느리고 깊은 검사는 정기 실행으로 나눈다. PR마다 몇 시간 걸리는 검사를 돌리면 우회가 생긴다.
- 어떤 결과로 빌드를 막을지는 [Secure Development Fundamentals 3.5 보안 게이트와 예외](secure-development-fundamentals.md#35-보안-게이트와-예외)를 따른다.

### 3.8 결과 분류와 수정 흐름

도구 결과는 그대로 수정 목록이 아니다. **분류(Triage)** 를 거쳐 실제 결함만 담당자에게 간다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    A["도구 결과"] --> B["중복 제거"]
    B --> C{"실제 결함?"}
    C -->|"아니오"| D["오탐 처리<br>사유 기록·규칙 조정"]
    C -->|"예"| E["위험 평가<br>노출·악용 가능성"]
    E --> F["담당자·기한 지정"]
    F --> G["수정"]
    G --> H["재검사"]
    H --> I["종료·원인 유형 기록"]
```

텍스트 설명: 여러 도구의 결과에서 중복을 없앤 뒤 실제 결함인지 판단한다. 오탐이면 사유를 기록하고 규칙을 조정한다.
실제 결함이면 노출 여부와 악용 가능성(Exploitability)으로 위험을 평가하고, 담당자와 기한을 정해 수정한다. 수정 후에는 반드시 재검사로 확인하고, 원인 유형(CWE:Common Weakness Enumeration)을 기록해 재발 방지에 쓴다.

| 단계 | 할 일 | 흔한 실수 |
|------|------|----------|
| 중복 제거 | 여러 도구·여러 실행에서 같은 결함을 하나로 묶음 | 같은 결함이 여러 건으로 보고되어 규모가 부풀려짐 |
| 판정 | 실제 결함인지, 도달 가능한지 확인 | 도구 심각도를 그대로 수용 |
| 위험 평가(Risk Assessment) | 외부 노출, 데이터 민감도, 악용 가능성, 완화 통제를 반영 → [Risk Scoring](../threat-modeling/risk-scoring.md) | 모든 "High"를 같은 우선순위로 처리 |
| 할당 | 코드 소유 팀과 기한 지정 | 보안팀이 대신 수정하거나 담당자 없음 |
| 수정·재검사 | 수정 후 같은 방법으로 다시 확인 | 재검사 없이 종료 |
| 예외 | 기한 내 수정 불가 시 보완 통제·만료 기한·승인 | 기한 없는 억제(Suppress) |
| 원인 기록 | CWE 유형, 같은 유형 재발 여부 | 개별 수정만 하고 유형을 보지 않음 |

- 오탐 처리(억제)는 코드 안의 주석이나 도구 설정에 **사유와 처리자**를 남긴다. 사유 없는 억제는 미탐과 같다.

### 3.9 어디에 쓰이는가

| 영역 | 보안 테스트 적용 |
|------|-----------------|
| Web·API | SAST + 인증 상태 DAST + API 명세 기반 검사, 객체 단위 인가는 수동 테스트 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | IaC(Infrastructure as Code)·컨테이너 이미지 검사, 클라우드 설정 점검 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 프로토콜 메시지 처리 코드의 Fuzzing, 제품 유형별 보안 요구사항에 따른 장비 시험 → [5G Security](../../5g-security/README.md) |
| AI | 기존 테스트에 더해 프롬프트 인젝션(Prompt Injection)·모델 출력 처리·도구 호출(Tool Calling) 권한을 시험하는 AI 레드팀(Red Teaming) 테스트 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 한 가지 도구로 보안 테스트를 대신함 | 그 도구가 보지 못하는 결함이 출시 | 방법 조합, 위험 큰 영역은 수동 테스트 |
| "발견 0건"을 안전으로 해석 | 미탐을 안전으로 오인 | 검사 범위·커버리지를 함께 보고 |
| 도구 결과를 분류 없이 개발자에게 전달 | 오탐에 지쳐 경고 무시 | 분류 후 실제 결함만 할당, 규칙 조정 |
| 인증 설정 없이 DAST 실행 | 로그인이 필요한 페이지·API가 검사 대상에서 빠짐 | 역할별 테스트 계정으로 인증 검사 |
| 운영 환경에서 사전 합의 없이 검사 | 데이터 변경·장애 | 테스트 환경, 운영 검사는 승인·일정 합의 |
| 출시 후 SCA를 다시 돌리지 않음 | 새로 공개된 취약점을 모름 | 출시 버전 정기 재검사 |
| 사유 없이 경고 억제 | 실제 결함이 영구히 숨음 | 억제 사유·처리자·검토 주기 |
| 수정 후 재검사 없음 | 고쳐지지 않은 채 종료 | 같은 방법으로 재검사 후 종료 |
| 침투 시험 범위를 문서화하지 않음 | 보지 않은 영역을 점검된 것으로 오인 | 범위·제외 대상을 보고서에 명시 |
| 서면 승인 없이 침투 시험 | 법적 문제, 운영 장애 | 서면 승인과 교전 규칙 |

점검 시 확인할 것: 사용하는 테스트 방법과 각 방법의 적용 범위, 파이프라인 배치 시점, 인증 검사 여부, 오탐 처리와 억제 사유 기록, 결과 분류 담당과 수정 기한, 재검사 기록, 출시 후 SCA 재검사 주기, 침투 시험의 범위·승인·교전 규칙·재검사, 발견 사항의 CWE 유형 집계.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST IR 8397의 검증 기법

*NIST IR 8397* (Guidelines on Minimum Standards for Developer Verification of Software)은 개발자 검증의 최소 기준으로 다음 기법을 권고한다.

| 기법 | 내용 |
|------|------|
| 위협 모델링 | 설계 수준의 보안 문제를 찾고 테스트 대상을 정한다 |
| 자동 테스트 | 일관성과 반복성을 위해 테스트를 자동화한다 |
| 정적 코드 분석(Code-Based (Static) Analysis) | 코드의 주요 결함을 찾는다 |
| 하드코딩된 비밀 정보 탐지 | 코드에 들어간 비밀번호·개인키 등을 찾는다 |
| 언어가 제공하는 검사·보호 기능을 켜고 실행(Run with Language-Provided Checks and Protection) | 언어의 내장 검사와 보호 기능, 하드웨어·운영체제의 완화 기능을 켠다 |
| 블랙박스 테스트 케이스 | 명세 기반으로 기능·보안 동작을 시험한다 |
| 코드 기반 테스트 케이스(Code-Based Test Cases) | 코드 구조와 구현을 바탕으로 테스트 케이스를 만든다 |
| 과거 테스트 케이스(Historical Test Cases) | 과거 결함을 재현하는 회귀 테스트를 유지한다 |
| Fuzzing | 비정상 입력으로 이상 동작을 찾는다 |
| 웹 애플리케이션 스캐닝(Web Application Scanners) | 해당하는 경우 웹 애플리케이션 스캐너로 동적으로 검사한다 |
| 포함된 소프트웨어 구성요소 확인(Check Included Software Components) | 포함된 라이브러리·패키지·서비스의 보안 상태를 확인한다(오늘날 SCA와 관련되지만 범위가 더 넓다) |

- 이 문서는 기법을 나열하고 조합을 권고하는 자료다. 각 기법의 한계를 정의한 문서로 인용하지 않는다.

### 5.2 도구 정확도 측정

도구를 고르거나 규칙을 조정할 때는 알려진 결함이 들어 있는 시험용 애플리케이션으로 정확도를 측정한다.

| 지표 | 의미 |
|------|------|
| 정탐률(TPR:True Positive Rate) | 실제 결함 중 도구가 찾은 비율. TP / (TP + FN) |
| 오탐률(FPR:False Positive Rate) | 결함이 아닌 것 중 도구가 결함으로 보고한 비율. FP / (FP + TN) |

TP·FN·FP·TN은 각각 정탐, 미탐, 오탐, 정상으로 바르게 판단한 경우(True Negative)다.

- OWASP Benchmark는 실행 가능한 시험용 애플리케이션 모음이다. 의도적으로 취약한 테스트 케이스와 취약하지 않은 테스트 케이스가 들어 있고, 케이스마다 CWE와 기대 결과가 지정되어 있다. SAST·DAST·IAST 도구의 결과를 기대 결과와 비교해 정탐률과 오탐률을 구하고, 둘을 결합한 정확도 점수(Benchmark Accuracy Score, Youden Index 기반)도 계산한다.
- 정탐률만 높고 오탐률도 높은 도구는 실제 운영에서 쓰기 어렵다. 두 값을 함께 본다.
- 시험용 애플리케이션의 결과가 내 코드에서의 결과와 같지는 않다. 실제 코드 일부로 시험 운영(파일럿)해 확인한다.

### 5.3 결과 교환 형식

여러 도구의 결과를 한곳에 모으려면 공통 형식이 필요하다. SARIF(Static Analysis Results Interchange Format)는 서로 다른 정적 분석 도구의 결과를 공통 JSON(JavaScript Object Notation) 형식으로 표현해 교환하기 위한 OASIS 표준이다. 현행 정식 표준은 Version 2.1.0이고, Version 2.2는 초안 단계다. 많은 SAST 도구와 코드 저장소 서비스가 이 형식을 지원해, 결과를 PR 화면이나 취약점 관리(Vulnerability Management) 도구로 모을 수 있다.

### 5.4 침투 테스트 기준

| 자료 | 내용 |
|------|------|
| OWASP WSTG | 웹 애플리케이션 테스트 항목과 방법 |
| OWASP ASVS | 검증할 보안 요구사항 목록 → [Security Requirements 3.4 OWASP ASVS와 검증 수준(Verification Level)](security-requirements.md#34-owasp-asvs와-검증-수준) |
| *NIST SP 800-115* (Technical Guide to Information Security Testing and Assessment) | 기술적 보안 테스트·평가의 계획, 기법, 수행, 결과 분석, 개선 권고에 관한 지침. 지금도 유효한 정식판이고 이를 공식적으로 대체한 문서는 없지만, 오래되어 최신 개발 보안 검증은 *NIST IR 8397*, 개발 절차는 *NIST SP 800-218*로 보완한다 |
| PTES(Penetration Testing Execution Standard) | 사전 협의(Pre-engagement Interactions), 정보 수집(Intelligence Gathering), 위협 모델링, 취약점 분석(Vulnerability Analysis), 악용, 침투 이후 분석(Post Exploitation), 보고의 7단계로 침투 시험 수행 과정을 정리한 업계 공개 프레임워크. 표준기관이 제정한 표준은 아니다 |

- 보고서에는 범위·제외 대상, 사용한 접근(블랙·그레이·화이트박스), 발견 사항별 재현 절차·영향·위험 등급·권고, 재검사 결과를 남긴다.

## 관련 문서

- 이전: [Secure Coding](secure-coding.md)
- 다음: [Software Supply Chain Security](software-supply-chain.md)
- 무엇을 검증할지: [Security Requirements](security-requirements.md)
- 결과 우선순위: [Risk Scoring](../threat-modeling/risk-scoring.md)
- 게이트와 예외: [Secure Development Fundamentals](secure-development-fundamentals.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST IR 8397* | 개발자 검증 기법과 조합 권고 |
| *NIST SP 800-115* | 보안 테스트·평가 지침 |
| OWASP WSTG, OWASP ASVS | 웹 테스트 항목과 검증 기준 |
| OWASP Benchmark | 도구 정확도 측정 |
| OWASP DevSecOps Guideline, OWASP Developer Guide | 방법별 성격과 파이프라인 배치 |
| OASIS SARIF | 결과 교환 형식 |
| LLVM libFuzzer·AddressSanitizer 문서, Google OSS-Fuzz 문서 | Fuzzing 방식과 Sanitizer |
| OWASP ZAP 문서 | DAST 인증 검사와 능동 검사의 데이터 영향 |
