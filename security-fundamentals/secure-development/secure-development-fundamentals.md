# Secure Development Fundamentals

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, OMB=미국 관리예산처(Office of Management and Budget), OWASP=Open Worldwide Application Security Project, CISA=미국 사이버보안·인프라보안청, ISO/IEC=국제표준화기구/국제전기기술위원회, 3GPP=3세대 이동통신 표준화 기구, GSMA=세계이동통신사업자협회

## 1. 개요 (What)

SSDLC(Secure Software Development Life Cycle)는 **소프트웨어를 만드는 각 단계에 보안 활동을 넣어, 결함을 덜 만들고, 만든 결함은 일찍 찾고, 출시 후 발견된 결함에는 체계적으로 대응하는 개발 방식**이다.
별도의 개발 방법론이라기보다, 이미 쓰고 있는 SDLC(Software Development Life Cycle)의 단계와 활동에 보안 실천사항(Security Practices)을 통합하는 접근이다.

건물에 비유하면, 완공 뒤에 안전 점검만 하는 것이 아니라 설계 도면 검토, 시공 중 감리, 준공 검사, 입주 후 하자 보수까지 이어지는 체계다.
완공 뒤 점검에서 구조 결함이 나오면 벽을 허물어야 하지만, 도면 단계에서 찾으면 선 몇 개를 고치면 된다.

*NIST SP 800-218* SSDF(Secure Software Development Framework)는 이런 활동의 목표를 세 가지로 정리한다.
- 출시되는 소프트웨어의 취약점(Vulnerability) 수를 줄인다.
- 발견되지 않았거나 해결되지 않은 취약점이 악용될 때의 영향을 줄인다.
- 취약점의 근본 원인을 해결해 같은 유형이 다시 생기지 않게 한다.

이 문서는 네 가지를 다룬다.
- 단계별로 어떤 보안 활동을 하는가 ([3.1 단계별 보안 활동](#31-단계별-보안-활동))
- Shift Left를 어떻게 실천하고 무엇을 조심하는가 ([3.2 Shift Left의 실천과 함정](#32-shift-left의-실천과-함정))
- 폭포수·애자일·DevOps에 어떻게 맞추는가 ([3.3 개발 방식별 적용](#33-개발-방식별-적용))
- 누가 무엇을 책임지는가 ([3.4 역할과 책임](#34-역할과-책임))

SSDF와 성숙도 모델의 구조는 [SSDF & Maturity Models](ssdf-maturity-models.md), 개별 도구의 비교는 [Security Testing](security-testing.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 개발 단계에서 다루는가

- **늦게 찾을수록 고치는 범위가 커진다.** 설계 결함을 운영 중에 발견하면 코드 수정만이 아니라 데이터 이전, 고객 공지, 재배포까지 필요해진다.
- **출시 후 패치는 모든 고객에게 부담을 넘긴다.** 고객은 패치를 확인하고, 시험하고, 적용해야 한다. 적용하지 못한 고객은 계속 노출된다.
- **같은 유형의 결함은 반복된다.** 개별 취약점만 고치면 다음 릴리스에 같은 유형이 다시 나온다. 원인 유형을 찾아 코딩 기준·라이브러리·테스트로 막아야 줄어든다.
- **사고 후에는 "어떻게 만들었는가"를 설명해야 한다.** 고객·규제기관·조달 담당자는 점점 개발 과정의 보안 활동과 그 증거를 요구한다.

### 2.2 설계 결함과 구현 결함

보안 결함은 생긴 위치에 따라 두 가지로 나누면 대응 방법이 분명해진다. 표준이 통일해 정의한 구분은 아니고, 업계에서 설명에 흔히 쓰는 구분이다.

| 구분 | 의미 | 예 | 주로 찾는 방법 |
|------|------|----|----------------|
| 설계 결함(Flaw) | 구조나 요구사항 자체가 잘못됨 | 인가(Authorization) 검사를 클라이언트에만 둠, 관리 기능을 일반 API(Application Programming Interface)와 같은 경로에 노출, 비밀번호 재설정 절차가 본인 확인을 생략 | 위협 모델링(Threat Modeling), 설계 리뷰, 수동 침투 시험(Penetration Testing) |
| 구현 결함(Bug) | 설계는 맞으나 코드가 잘못됨 | 문자열을 이어 붙여 만든 SQL(Structured Query Language) 질의, 경계 검사(Bounds Checking) 누락, 출력 인코딩(Output Encoding) 누락 | 코드 리뷰, SAST(Static Application Security Testing), Fuzzing, DAST(Dynamic Application Security Testing) |

- 자동화 분석 도구는 코드 수준의 구현 결함 탐지에 상대적으로 강하다. 시스템 구조·신뢰 관계(Trust Relationship)·업무 권한 모델과 관련된 설계 결함은 위협 모델링과 아키텍처 리뷰 같은 사람의 맥락 분석이 중요하다. 도구가 설계 관련 문제를 전혀 찾지 못하는 것은 아니지만, 도구만으로는 부족하다. 그래서 SSDLC는 도구와 함께 설계 단계의 활동을 둔다.
- *NIST SP 800-218*도 취약점의 원인으로 코드 오류만이 아니라 잘못된 신뢰 가정, 보안 설정, 갱신되지 않은 위험 분석 등을 함께 본다.
- 두 구분은 경계가 겹친다. 예를 들어 인가 검사 누락은 설계에서 빠졌을 수도, 구현에서 한 엔드포인트만 빠뜨렸을 수도 있다.

### 2.3 대표적인 개발 보안 체계

| 체계 | 성격 |
|------|------|
| Microsoft SDL(Security Development Lifecycle) | Microsoft가 자사 소프트웨어의 보안을 높이려고 만들어 내부 개발 절차에 적용한 체계. 이후 실천사항과 자료를 외부에 공개해 업계의 개발 보안 절차에 영향을 주었다 |
| *NIST SP 800-218* SSDF | 특정 SDLC 모델에 묶이지 않는 개발 보안 실천의 공통 목록. "무엇을 달성할지"를 정하고 방법은 조직이 고른다 |
| OWASP SAMM(Software Assurance Maturity Model) | 조직이 개발 보안 활동의 성숙도를 자체 평가하고 개선 목표와 로드맵을 정하는 모델 |
| BSIMM(Building Security In Maturity Model) | 여러 조직에서 실제로 수행되는 활동을 관찰·분석해 공통 활동 체계로 정리한 모델. 조직 간 비교와 벤치마킹에 쓰인다 |

- 네 체계는 서로 대체 관계가 아니라 목적이 다르다. 구조와 비교는 [SSDF & Maturity Models](ssdf-maturity-models.md)에서 다룬다.

## 3. 상세 (Details)

### 3.1 단계별 보안 활동

| 단계 | 보안 활동 | 산출물 | 주 담당 |
|------|-----------|--------|---------|
| 요구사항 | 데이터 분류(Data Classification), 규제·계약 요구 확인, 보안 요구사항(Security Requirements)과 오용 사례 작성, 검증 수준(Verification Level) 선택 | 보안 요구사항 목록 | 제품 책임자, 보안 담당 |
| 설계 | 위협 모델링, 신뢰 경계(Trust Boundary) 확인, 보안 설계 리뷰, 사용할 보안 구성요소(인증·암호 라이브러리) 결정 | 위협 모델, 설계 리뷰 기록 | 설계자, 보안 담당 |
| 구현 | Secure Coding 기준 적용, 동료 코드 리뷰(Peer Code Review), IDE(Integrated Development Environment)·커밋 단계 검사, 비밀 정보 하드코딩 방지 | 리뷰 기록, 정적 분석(Static Analysis) 결과 | 개발자 |
| 빌드·통합 | 의존성 분석(SCA:Software Composition Analysis), SBOM(Software Bill of Materials) 생성, 빌드 환경 보호, 산출물 서명(Artifact Signing) | SBOM, 빌드 기록, 서명 | 플랫폼·DevOps |
| 검증 | 동적 분석(Dynamic Analysis), Fuzzing, 보안 요구사항 기반 테스트, 침투 시험 | 테스트 결과, 발견사항(Finding) 목록 | QA(Quality Assurance), 보안 담당 |
| 릴리스 | 남은 발견사항 판단, 잔여 위험(Residual Risk) 승인, 출고 설정 점검(디버그 기능·기본 계정 제거) | 릴리스 승인 기록 | 제품 책임자 |
| 운영·대응 | 취약점 접수, 분석·수정·공지, 근본 원인 분석(Root Cause Analysis), 결과를 요구사항·기준에 반영 | 보안 권고(Security Advisory), 원인 분석 기록 | 제품 보안 조직, 개발자 |

- 모든 활동을 모든 변경에 똑같이 적용하지 않는다. 새 기능·인증 흐름 변경·외부 노출 API처럼 위험이 큰 변경에 무거운 활동(위협 모델링·침투 시험)을 집중하고, 일상 변경은 자동 검사와 코드 리뷰로 다룬다.
- 각 활동의 상세는 [Security Requirements](security-requirements.md), [Secure Coding](secure-coding.md), [Security Testing](security-testing.md), [Software Supply Chain Security](software-supply-chain.md), [Vulnerability Response](vulnerability-response.md)에서 다룬다. 설계 단계의 위협 모델링은 [Threat Modeling](../threat-modeling/README.md)에 있다.

### 3.2 Shift Left의 실천과 함정

Shift Left는 보안 활동과 검증을 개발 주기의 앞쪽으로 당기려는 업계의 접근 방식이다. 표준이 정의한 통제는 아니다.

**실천 예**

| 기존 방식 | 앞쪽으로 당긴 방식 |
|-----------|--------------------|
| 출시 직전에 한 번 취약점 진단 | 코드 작성 중 IDE 검사, PR(Pull Request)마다 자동 검사 |
| 테스트 단계에서 처음 보안 검토 | 설계 단계에서 위협 모델링 |
| 운영 중 의존성 취약점 발견 | 의존성 추가 시점에 SCA 검사 |
| 저장소에 올라간 비밀 정보를 나중에 발견 | 커밋 전 비밀 정보 검사 |
| 팀마다 보안 설정을 직접 구현 | 플랫폼 팀이 기본 보안 설정(Secure by Default)을 갖춘 템플릿·라이브러리 제공 |

마지막 줄처럼 **안전한 방식을 가장 쉬운 방식으로 만드는 것**이 효과가 크다. 업계에서는 이를 Paved Road 또는 Guardrail이라고 부른다. 개발자가 인증·암호·로깅을 매번 직접 구현하지 않고, 검증된 공통 구성요소를 쓰게 하는 방식이다.

**흔한 함정**

| 함정 | 결과 |
|------|------|
| 도구를 많이 붙이고 결과를 개발자에게 그대로 넘김 | 오탐(False Positive)에 지쳐 경고를 무시하게 됨 |
| 결과를 고치는 방법을 알려 주지 않음 | 같은 결함 반복, 보안팀 의존 |
| 앞쪽 활동만 두고 운영 피드백이 없음 | 운영 설정·새 취약점·실제 공격을 놓침 |
| 모든 발견사항으로 빌드를 막음 | 개발 지연, 게이트 우회와 예외 남발 |

- 개발 초기부터 운영까지 보안 활동을 이어 가는 관점을 업계에서는 Shift Everywhere라고도 부른다. Shift Left를 대체하는 것이 아니라 보완한다.

### 3.3 개발 방식별 적용

SSDLC의 활동은 같지만, 개발 방식에 따라 **언제·어떤 단위로** 하는지가 달라진다.

| 개발 방식 | 적용 방법 |
|-----------|-----------|
| 폭포수 | 단계가 끝날 때 보안 검토를 거치는 단계 게이트. 요구사항·설계 산출물에 보안 항목을 포함 |
| 애자일 | 보안 요구사항을 사용자 스토리(User Story)·수용 기준(Acceptance Criteria)으로 작성, 완료 정의(Definition of Done)에 보안 기준 포함, 보안 부채(Security Debt)를 백로그로 관리, 큰 기능은 스프린트 계획 때 위협 모델링 |
| DevOps·DevSecOps | 검사를 파이프라인에 자동화하고 결과를 빠르게 되돌려 줌, 운영 지표·사고를 개발로 피드백, 사람의 검토는 위험이 큰 변경에 집중 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    P["계획<br>보안 스토리"] --> C["코드<br>IDE·커밋 검사"]
    C --> R["PR<br>리뷰·SAST"]
    R --> B["빌드<br>SCA·SBOM"]
    B --> T["테스트<br>DAST·Fuzzing"]
    T --> D["배포<br>설정 점검"]
    D --> O["운영<br>모니터링·대응"]
    O --- F(["사고·취약점<br>다음 계획에 반영"]) --> P
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class F aux
```

텍스트 설명: DevOps 방식에서는 계획 단계에 보안 스토리를 넣고, 코드 작성·PR·빌드·테스트·배포의 각 지점에 자동 검사를 둔다.
운영 중 드러난 사고와 취약점은 다음 계획의 보안 스토리와 기준으로 돌아간다. 파이프라인 자체의 보안은 [CI/CD Pipeline Security](cicd-pipeline-security.md)에서 다룬다.

- DevSecOps는 개발·보안·운영을 통합하는, 업계에 널리 정착한 접근 방식이다. 다만 특정 표준이 하나의 고정된 구현 절차로 규정한 것은 아니다.
- 자동화가 늘어도 사람의 판단이 필요한 활동(위협 모델링, 업무 논리(Business Logic) 검토, 잔여 위험 승인)은 남는다.

### 3.4 역할과 책임

| 역할 | 책임 | 흔한 문제 |
|------|------|-----------|
| 개발자 | 보안 요구사항 구현, Secure Coding, 리뷰, 발견사항 수정 | 보안 교육 부족, 수정 방법을 모름 |
| 보안 챔피언(Security Champion) | 개발 팀 안에서 보안 질문의 첫 창구, 위협 모델링·리뷰 참여 | 시간 배정 없이 이름만 지정 |
| 애플리케이션 보안 담당(AppSec:Application Security) | 기준·도구 선정, 결과 분류 지원, 고위험 변경 검토, 예외 판단 지원 | 모든 검토를 혼자 맡아 병목 |
| 플랫폼·DevOps | 파이프라인·빌드 환경 보호, 안전한 템플릿·공통 구성요소 제공 | 파이프라인 권한 과다 |
| 제품 책임자 | 보안 활동 일정 확보, 위험 소유자(Risk Owner)로 지정된 경우 잔여 위험 승인 | 일정 압박으로 보안 항목을 계속 미룸 |
| 제품 보안 조직(PSIRT:Product Security Incident Response Team) | 출시 후 취약점 접수·처리·공지 | 접수 창구 부재, 개발과 연결 안 됨 |

- 보안 챔피언은 공식 자격이나 직책이 아니라 업계에서 널리 쓰는 조직 운영 실천이다. 보안 담당이 모든 팀을 직접 지원할 수 없을 때 개발 팀과 보안 팀을 잇고 지식을 팀 안으로 옮긴다.
- 잔여 위험의 **수용·승인 권한**은 보안 담당에게 자동으로 있는 것이 아니라, 조직의 위험 관리(Risk Management) 정책이 지정한 위험 소유자 또는 승인 권한자에게 둔다. 제품·사업·시스템 책임자 중 누가 맡을지는 조직마다 다르다. 보안 담당은 위험 분석과 통제 대책을 제시하고, 승인 권한자가 조직의 위험 허용 수준(Risk Tolerance)을 고려해 수용 여부를 결정한다.
- *ISO/IEC 27005*는 위험 소유자를 위험을 관리할 책임과 권한을 가진 사람 또는 조직으로 본다. 미국 연방기관이 쓰는 NIST RMF(Risk Management Framework, *NIST SP 800-37 Rev. 2*)에서는 시스템의 위험 수용(Risk Acceptance)을 AO(Authorizing Official)가 결정하며, 이 명시적 위험 수용은 다른 사람에게 위임할 수 없다.
- 위험 처리와 승인은 [Risk Treatment](../threat-modeling/risk-treatment.md)에 있다.

### 3.5 보안 게이트와 예외

보안 게이트(Security Gate)는 **정해진 기준을 넘는 발견사항이 있으면 다음 단계로 넘어가지 못하게 하는 지점**이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    A["발견사항"] --> B{"차단 기준<br>해당?"}
    B -->|"아니오"| C["백로그 등록<br>기한 내 수정"]
    B -->|"예"| D{"기한 내<br>수정 가능?"}
    D -->|"예"| E["수정 후 재검사"]
    D -->|"아니오"| F["예외 요청<br>보완 통제·기한·책임자"]
    F --> G["승인 권한자 승인"]
```

텍스트 설명: 발견사항이 차단 기준에 해당하지 않으면 백로그에 올려 정해진 기한 안에 고친다.
차단 기준에 해당하면 수정 후 다시 검사한다. 기한 안에 고칠 수 없으면 보완 통제(Compensating Control)·만료 기한·책임자를 적은 예외를 요청하고, 위험 소유자 등 지정된 승인 권한자가 승인한다.

- **차단 기준**은 심각도 점수 하나보다 악용 가능성(Exploitability)·노출 여부·데이터 민감도를 함께 본다. 점수와 우선순위의 결합은 [Risk Scoring](../threat-modeling/risk-scoring.md)에 있다.
- 예외에는 **만료 기한**을 둔다. 기한 없는 예외는 사실상 영구 허용이다.
- 처음부터 모든 기준으로 막지 않는다. 새 도구는 경고만 내는 단계로 시작해 오탐을 줄인 뒤 차단 기준을 적용한다.

### 3.6 어디에 쓰이는가

| 영역 | SSDLC 적용 |
|------|-----------|
| Web·API | 인증·인가·입력 처리를 공통 구성요소로 제공, API 명세 기반 테스트, 외부 노출 엔드포인트 변경 시 리뷰 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | IaC(Infrastructure as Code) 검사, 컨테이너 이미지 검사, 배포 파이프라인의 최소 권한(Least Privilege) → [Cloud Security](../../cloud-security/README.md) |
| 5G | GSMA NESAS(Network Equipment Security Assurance Scheme)는 이동통신 장비 제조사의 개발·제품 수명주기 절차 감사와 장비 제품의 보안 평가를 결합한 보증 체계다. 제품 평가는 해당 제품 유형의 3GPP SCAS(Security Assurance Specification)가 정한 보안 요구사항과 평가 기준을 쓴다 → [5G Security](../../5g-security/README.md) |
| AI | AI 코딩 도구가 만든 코드도 같은 리뷰·검사 대상, 모델·데이터·프롬프트를 개발 산출물로 관리 → [Secure Development in Practice](secure-development-in-practice.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 출시 직전 진단 한 번으로 보안을 대신함 | 설계 결함이 늦게 발견되어 큰 재작업, 또는 알고도 출시 | 요구사항·설계 단계 활동 추가, 위험 큰 변경에 위협 모델링 |
| 도구만 도입하고 결과 처리 절차가 없음 | 발견사항이 쌓이기만 하고 수정 안 됨 | 결과 분류 담당·수정 기한·추적 절차 |
| 모든 발견사항으로 빌드를 막음 | 게이트 우회, 예외 남발 | 위험 기반 차단 기준, 경고 단계부터 도입 |
| 기한 없는 예외 | 위험이 영구히 남음 | 예외마다 만료 기한·보완 통제·책임자 |
| 위험 승인을 보안팀이 떠안음 | 보안팀 병목, 사업 책임 회피 | 정책으로 지정한 위험 소유자·승인 권한자가 승인, 보안팀은 분석과 대책 제시 |
| 팀마다 인증·암호를 직접 구현 | 같은 결함이 팀마다 반복 | 검증된 공통 구성요소와 안전한 템플릿 |
| 개별 취약점만 고치고 원인을 보지 않음 | 같은 유형이 다음 릴리스에 재발 | 근본 원인 분석 결과를 코딩 기준·테스트에 반영 |
| 출시 후 취약점 접수 창구가 없음 | 외부 제보가 공개 폭로로 이어짐 | 취약점 공개 정책(Vulnerability Disclosure Policy)과 접수 창구, PSIRT |
| 보안 활동의 기록이 없음 | 고객·감사에 개발 보안을 증명할 수 없음 | 활동별 산출물 보관 |

점검 시 확인할 것: 단계별 보안 활동의 정의와 실제 수행 기록, 위협 모델링 적용 기준, 코딩 기준과 리뷰 절차, 자동 검사의 종류와 배치 위치, 차단 기준과 예외 절차(만료 기한 포함), 잔여 위험 승인 주체, 보안 교육과 보안 챔피언 운영, 취약점 접수 창구와 처리 기한, 근본 원인 분석 기록.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 SSDF의 성격

- SSDF는 특정 도구·프로그래밍 언어·SDLC 방법론을 강제하지 않는 고수준의 실천 프레임워크다. 실천(Practice), 작업(Task), 구현 예시(Notional Implementation Examples), 참조(References)로 구성된다. 구현 예시는 반드시 따라야 하는 목록이 아니고 유일한 구현 방법도 아니어서, 조직은 실천의 목적을 달성할 자기 방식의 구현과 증거를 정해야 한다. 이 문서는 이 성격을 "결과 중심"이라고 요약한다(NIST의 공식 분류명은 아니다).
- SSDF는 각 실천·작업마다 관련 있는 기존 자료(Microsoft SDL, OWASP SAMM, BSIMM, OWASP ASVS, ISO/IEC·IEC 표준 등)와의 대응 관계를 선택적으로 제시한다. 모든 실천에 모든 자료가 대응하지는 않는다. 이미 다른 체계를 쓰는 조직이 기존 체계와 연계해 SSDF로 설명할 수 있게 하기 위해서다.
- 미국 연방기관은 *OMB M-22-18*·*OMB M-23-16*의 적용 대상 소프트웨어를 쓰기 전에, 제조사가 SSDF에 기반해 연방정부가 지정한 보안 개발 실천을 따른다는 자가 증명(Self-Attestation)을 받도록 요구된다. CISA는 공통 증명 양식을 제공하고, 제조사는 그 소프트웨어를 쓰는 **연방기관에** 양식을 제출한다.
  - 적용 대상: 일정 시점 이후 개발되었거나 주요 버전이 바뀐 소프트웨어, SaaS(Software as a Service)처럼 코드가 계속 바뀌는 소프트웨어.
  - 제외 예: 연방기관이 직접 개발한 소프트웨어, 무료로 공개되어 누구나 얻을 수 있는 소프트웨어.
  - 증명을 받지 못한 경우: 기관은 제조사의 POA&M(Plan of Action and Milestones)과 위험 완화 조치를 근거로 OMB에 연장·면제를 요청할 수 있고, 제3자 평가 자료를 대신 쓰는 방식도 있다.
  - 개발 보안 활동이 **조달 요건**이 된 사례다. 세부 적용 범위는 원문 지침으로 확인한다.
- 네 실천 그룹(Practice Groups)의 구조와 성숙도 모델과의 비교는 [SSDF & Maturity Models](ssdf-maturity-models.md)에서 다룬다.

### 5.2 단계별 점검 증거

개발 보안 점검에서는 "하고 있다"는 진술이 아니라 **활동의 산출물**을 확인한다.

| 단계 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 요구사항 | 보안 요구사항 목록, 데이터 분류 결과 | 기능 명세에 보안 항목이 없음 |
| 설계 | 위협 모델, 설계 리뷰 기록과 조치 결과 | 위협 모델이 있으나 조치 추적이 없음 |
| 구현 | 코딩 기준 문서, 리뷰 승인 기록, 정적 분석 결과와 처리 내역 | 리뷰 없이 병합된 변경, 같은 경고의 장기 방치 |
| 빌드 | SBOM, 의존성 검사 결과, 빌드 기록, 서명 검증 기록 | 빌드 환경에 사람이 직접 접근해 수정 |
| 검증 | 테스트 계획과 결과, 침투 시험 보고서와 재검사 | 발견사항의 재검사 기록 없음 |
| 릴리스 | 잔여 위험 승인 기록, 예외 목록(만료 기한 포함) | 만료된 예외가 계속 유효 |
| 운영·대응 | 취약점 접수·처리 기록, 보안 권고, 근본 원인 분석 | 같은 CWE(Common Weakness Enumeration) 유형의 반복 |

### 5.3 지표

개발 보안 수준을 꾸준히 보려면 몇 가지 지표를 정해 추적한다. 아래는 실무에서 흔히 쓰는 예이며, 표준이 정한 목록은 아니다.

| 지표 | 보는 것 | 해석 주의 |
|------|---------|-----------|
| 심각도별 수정 소요 시간 | 발견부터 수정까지 걸린 시간 | 평균만 보면 오래된 고위험 건이 가려짐. 기한 초과 건수를 함께 본다 |
| 기한 초과 발견사항 수 | 정해진 기한을 넘긴 미수정 건 | 예외로 돌린 건을 따로 센다 |
| 유형별 재발률 | 같은 CWE 유형의 반복 | 재발이 많으면 개별 수정이 아니라 공통 구성요소·기준 문제 |
| 활동 적용률 | 고위험 변경 중 위협 모델링·리뷰를 거친 비율 | 대상 정의가 바뀌면 비교가 어렵다 |
| 출시 전·후 발견 비율 | 출시 전에 찾은 결함의 비중 | 출시 후 발견이 0이라고 결함이 없는 것은 아니다 |
| 예외 수와 만료 상태 | 승인된 예외의 규모 | 만료된 예외의 처리 여부를 본다 |

- 결함은 발견 시점이 늦을수록 수정뿐 아니라 영향 분석, 재설계, 재시험, 운영 환경 변경 비용이 더해질 수 있다. 다만 "몇 배로 늘어난다"는 증가 배수는 결함 유형, 시스템 규모, 개발 방식, 측정 기준에 따라 달라진다. 특정 시스템을 분석한 정량 연구는 있지만, 그 결과를 보편적인 배수로 단정해 인용하지 않는다.

## 관련 문서

- 다음: [SSDF & Maturity Models](ssdf-maturity-models.md)
- 설계 원칙과 제조사 책임: [Secure by Design](../security-architecture/secure-by-design.md)
- 설계 단계 위협 식별: [Threat Modeling Fundamentals](../threat-modeling/threat-modeling-fundamentals.md), [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md)
- 잔여 위험 승인: [Risk Treatment](../threat-modeling/risk-treatment.md)
- 발견사항 우선순위: [Risk Scoring](../threat-modeling/risk-scoring.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-218* | SSDF의 목표, 결과 중심 성격, 기존 자료와의 대응 관계 |
| CISA Secure Software Development Attestation Form, *OMB M-22-18*, *OMB M-23-16* | SSDF 기반 자가 증명의 대상·제출·예외 |
| *NIST SP 800-37 Rev. 2*, *ISO/IEC 27005* | 위험 소유자와 위험 수용 권한 |
| OWASP SAMM, BSIMM | 성숙도 모델의 성격 |
| Microsoft SDL 공식 자료 | 제조사 개발 보안 절차의 예 |
| GSMA NESAS, 3GPP SCAS | 5G 장비 보안 보증 체계 |
