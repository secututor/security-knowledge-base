# SSDF & Maturity Models

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, ISO/IEC=국제표준화기구/국제전기기술위원회, IEC=국제전기기술위원회, CISA=미국 사이버보안·인프라보안청

## 1. 개요 (What)

개발 보안을 조직 차원에서 운영하려면 두 가지 질문에 답해야 한다. **"무엇을 해야 하는가"** 와 **"지금 얼마나 하고 있고, 다음에 무엇을 해야 하는가"** 다.
첫 번째 질문에는 *NIST SP 800-218* SSDF(Secure Software Development Framework) 같은 실천 목록이, 두 번째 질문에는 OWASP SAMM(Software Assurance Maturity Model)·BSIMM(Building Security In Maturity Model) 같은 성숙도 모델이 답한다.

운동에 비유하면 SSDF는 "건강하려면 해야 할 운동 목록", SAMM은 "내 체력을 스스로 측정하고 다음 목표를 정하는 기록표", BSIMM은 "다른 사람들이 실제로 어떤 운동을 얼마나 하는지 조사한 통계"에 가깝다.

이 문서는 세 가지를 다룬다.
- SSDF의 네 가지 실천 그룹(Practice Groups)이 무엇을 요구하는가 ([3.1 SSDF의 네 가지 실천 그룹](#31-ssdf의-네-가지-실천-그룹))
- SAMM과 BSIMM은 어떻게 다르고 어떻게 평가하는가 ([3.2 OWASP SAMM](#32-owasp-samm), [3.3 BSIMM](#33-bsimm))
- 여러 프레임워크를 어떻게 고르고 조합하는가 ([3.5 선택과 조합](#35-선택과-조합))

SSDLC(Secure Software Development Life Cycle)의 단계별 활동과 SSDF의 목표는 [Secure Development Fundamentals](secure-development-fundamentals.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 프레임워크가 필요한가

- **공통 언어**: 팀마다 "보안 리뷰"라는 말의 뜻이 다르면 비교도 개선도 어렵다. 프레임워크는 활동의 이름과 범위를 맞춘다.
- **빈틈 찾기**: 도구 도입이나 진단처럼 눈에 띄는 활동만 하고, 교육·보안 요구사항(Security Requirements)·출시 후 대응 같은 활동을 빠뜨리기 쉽다. 목록과 대조하면 빈 곳이 보인다.
- **외부 설명**: 고객·감사·조달 담당자에게 "어떻게 개발하는가"를 설명할 기준이 된다. 미국 연방 조달의 자가 증명(Self-Attestation)은 SSDF를 기준으로 한다([Secure Development Fundamentals 5.1 SSDF의 성격](secure-development-fundamentals.md#51-ssdf의-성격)).
- **우선순위**: 모든 활동을 한 번에 할 수는 없다. 성숙도 모델은 현재 수준과 목표 수준의 차이로 다음에 할 일을 정하게 한다.

### 2.2 실천 목록, 처방형 모델, 기술형 모델

| 구분 | 질문 | 대표 | 성격 |
|------|------|------|------|
| 실천 목록 | 무엇을 해야 하는가? | *NIST SP 800-218* SSDF | 달성할 실천과 작업을 정한다. 구현 방법과 수준은 조직이 정한다 |
| 처방형(Prescriptive) 성숙도 모델 | 어떤 순서로 무엇을 갖추면 좋은가? | OWASP SAMM | 실천별 성숙도 단계(Maturity Level)를 정의하고, 자체 평가로 현재 수준과 목표를 정한다 |
| 기술형(Descriptive) 성숙도 모델 | 다른 조직은 실제로 무엇을 하는가? | BSIMM | 여러 조직의 실제 활동을 관찰해 정리한다. "해야 한다"가 아니라 "하고 있다"를 보여 준다 |

- SAMM은 스스로를 처방형 모델로, BSIMM은 기술형 모델로 설명한다. 처방형이라고 해서 모든 조직에 같은 구현을 강제하는 것은 아니며, SAMM도 조직의 규모와 위험에 맞춰 적용한다. 두 모델 모두 평가와 개선에 쓸 수 있다.
- 제품 하나가 보안 요구사항을 만족하는지 검증하는 기준(OWASP ASVS:Application Security Verification Standard)은 조직의 성숙도 모델과 다르다. ASVS는 [Security Requirements](security-requirements.md)에서 다룬다.

## 3. 상세 (Details)

### 3.1 SSDF의 네 가지 실천 그룹

SSDF는 개발 보안 실천을 네 그룹으로 나눈다. 각 그룹은 여러 실천(Practice)으로, 각 실천은 여러 작업(Task)으로 구성된다.

| 그룹 | 무엇을 하는가 | 실천 예 |
|------|---------------|---------|
| PO(Prepare the Organization) | 조직이 개발 보안을 할 준비를 한다 | 개발 보안 요구사항 정의, 역할과 책임, 지원 도구 체계(Supporting Toolchains), 보안 점검 기준(Criteria for Software Security Checks), 안전한 개발 환경(Secure Environments for Software Development) |
| PS(Protect the Software) | 코드와 산출물을 변조·무단 접근에서 보호한다 | 모든 형태의 코드 보호, 릴리스 무결성(Integrity) 검증 수단 제공, 릴리스 보관과 보호 |
| PW(Produce Well-Secured Software) | 취약점(Vulnerability)이 적은 소프트웨어를 만든다 | 보안 요구사항을 반영한 설계와 설계 리뷰, 검증된 구성요소 재사용, Secure Coding, 빌드 설정 강화, 코드 리뷰·분석, 실행 코드 테스트(Test Executable Code), 안전한 기본 설정 |
| RV(Respond to Vulnerabilities) | 출시 후 취약점에 대응한다 | 지속적인 취약점 식별·확인, 평가·우선순위·수정, 근본 원인 분석(Root Cause Analysis) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    PO["PO<br>조직 준비"] --> PW["PW<br>안전하게 생산"]
    PO --> PS["PS<br>코드·산출물 보호"]
    PW --> RV["RV<br>취약점 대응"]
    PS --> RV
    RV --- F(["근본 원인<br>기준·교육에 반영"]) --> PO
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class F aux
```

텍스트 설명: 조직 준비(PO)가 역할·도구·기준을 마련하면, 그 위에서 소프트웨어를 안전하게 만들고(PW) 코드와 산출물을 보호한다(PS).
출시 후 취약점 대응(RV)에서 찾은 근본 원인은 다시 조직의 기준·교육·도구(PO)로 돌아간다. 네 그룹은 순서가 아니라 동시에 운영되는 묶음이다.

- 실천과 작업은 "무엇을 달성할지"를 적고, 구현 예시(Notional Implementation Examples)는 참고용이다. 같은 작업이라도 조직 규모와 위험에 따라 구현이 달라진다.
- SSDF는 실천과 작업을 정의하지만, 조직의 개발 보안 역량을 평가할 성숙도 단계나 점수 체계는 자체적으로 정의하지 않는다. "얼마나 잘하는가"를 단계로 보려면 SAMM 같은 성숙도 모델과 함께 쓴다.

### 3.2 OWASP SAMM

SAMM은 조직이 개발 보안 활동의 성숙도를 **자체 평가하고, 목표를 정하고, 개선 로드맵을 세우는** 모델이다. 특정 기술·조직 형태에 묶이지 않도록 설계되었다.

| 구성 | 내용 |
|------|------|
| 비즈니스 기능(Business Function) | Governance, Design, Implementation, Verification, Operations의 다섯 가지 |
| 보안 실천(Security Practice) | 기능마다 세 개씩, 모두 15개. 예: Threat Assessment, Security Requirements, Secure Build, Security Testing, Incident Management |
| 흐름(Stream) | 실천마다 두 개의 활동 흐름 |
| 성숙도 단계 | 실천·흐름마다 1~3단계. 단계가 오를수록 활동의 범위와 체계성이 커진다 |

평가는 실천별 질문에 답하고 증거를 확인해 점수를 매기는 방식이다. OWASP는 평가용 도구(Toolbox)를 제공한다.

- 모든 실천을 3단계로 올리는 것이 목표가 아니다. 조직의 위험과 자원에 맞는 **목표 수준**을 실천마다 따로 정한다.
- 평가 단위(전사, 사업부, 제품 팀)를 먼저 정한다. 여러 팀을 평균 내면 약한 팀이 가려진다.

### 3.3 BSIMM

BSIMM은 여러 조직의 소프트웨어 보안 프로그램(Software Security Initiative)을 **관찰해, 실제로 수행되는 활동을 정리한** 모델이다. 참여 조직의 관찰 데이터를 반영해 판별로 갱신된다. 다만 판마다 실천 구조가 반드시 바뀌는 것은 아니다.

| 구성 | 내용 |
|------|------|
| 영역(Domain) | Governance, Intelligence, SSDL(Secure Software Development Lifecycle) Touchpoints, Deployment의 네 가지 |
| 실천(Practice) | 영역마다 세 개씩, 모두 12개. 예: Training, Attack Models, Code Review, Penetration Testing |
| 활동(Activity) | 실천마다 여러 활동. 관찰 빈도에 따라 Level 1(가장 자주 관찰)부터 Level 3(가장 드물게 관찰)으로 나뉜다 |

- BSIMM의 Level은 SAMM처럼 조직이 순서대로 달성해야 하는 성숙도 단계가 아니라, 참여 조직에서 활동이 얼마나 자주 관찰되었는지를 나타낸다.
- BSIMM 평가는 조직의 활동을 관찰된 활동 목록과 대조해, **어떤 활동을 하고 있는지**와 다른 조직과의 차이를 보여 준다.
- 기술형 모델이라 "많은 조직이 하는 활동"이 곧 "우리에게 필요한 활동"이라는 뜻은 아니다. 비교 결과는 우선순위를 정하는 참고로 쓴다.
- BSIMM은 중앙에서 소프트웨어 보안 활동을 수행·지원하는 SSG(Software Security Group)와, 개발·엔지니어링 조직에 분산되어 보안 활동에 참여하는 Satellite 네트워크도 다룬다. Satellite는 개발자뿐 아니라 아키텍트, 테스터, 배포 엔지니어 등 여러 역할로 구성될 수 있고, 최근에는 Security Champions라는 이름으로 더 많이 불린다. SSG의 부담을 줄이고 각 조직의 보안 참여를 넓히는 역할을 한다.

### 3.4 그 밖의 프레임워크

| 프레임워크 | 성격 | 주로 쓰는 곳 |
|-----------|------|-------------|
| Microsoft SDL(Security Development Lifecycle) | 한 제조사의 개발 보안 절차를 공개한 것 | 절차 설계의 참고 |
| *ISO/IEC 27034* | 애플리케이션 보안을 조직·프로젝트 수준에서 관리하는 국제 표준 | 정보보호 관리체계와 연계 |
| *IEC 62443-4-1* | 산업 자동화·제어 시스템(IACS:Industrial Automation and Control Systems) 제품의 보안 개발 수명주기 요구사항(Secure Product Development Lifecycle Requirements) | 산업 제어 제품의 개발자·유지보수자 (통합자·사용자에게 직접 적용되는 요구사항은 아님) |
| OWASP DSOMM(DevSecOps Maturity Model) | DevSecOps 파이프라인 활동의 성숙도 | 자동화 중심 조직 |
| OWASP ASVS | 애플리케이션 단위의 보안 요구사항 검증 기준 | 제품 검증·조달 요구사항 |

### 3.5 선택과 조합

프레임워크는 하나만 골라야 하는 것이 아니다. 목적에 따라 역할을 나눠 쓴다.

| 목적 | 적합한 자료 |
|------|------------|
| 외부(고객·조달)에 개발 보안을 설명 | SSDF (미국 연방 조달은 SSDF 기반 자가 증명), 산업별로 *IEC 62443-4-1* 등 |
| 현재 수준을 평가하고 개선 로드맵 수립 | SAMM |
| 다른 조직과 비교 | BSIMM |
| 제품 하나의 보안 요구사항 검증 | ASVS |
| 파이프라인 자동화 수준 점검 | DSOMM |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["SSDF<br>공통 실천 기준"] --- M(["실천별<br>현재·목표 수준"]) --> A["SAMM<br>평가·로드맵"]
    A --- C(["필요 시<br>다른 조직과 비교"]) --> B["BSIMM<br>벤치마킹"]
    A --- P(["제품 단위<br>검증"]) --> V["ASVS<br>요구사항 검증"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class M,C,P aux
```

텍스트 설명: SSDF를 조직의 공통 실천 기준으로 두고, SAMM으로 실천별 현재 수준과 목표 수준을 평가해 개선 로드맵을 만든다.
다른 조직과의 비교가 필요하면 BSIMM을, 개별 제품의 보안 요구사항 검증에는 ASVS를 함께 쓴다. 이 조합은 하나의 실무 예이며 표준이 정한 방식은 아니다.

- 여러 프레임워크를 함께 쓰면 **대응표**를 하나 만들어 같은 활동을 두 번 평가하지 않게 한다. SSDF는 작업마다 관련 자료(SAMM·BSIMM·ISO/IEC 표준 등)와의 참조 관계를 제공하므로 출발점으로 쓸 수 있다. 다만 이 참조는 프레임워크 사이의 공식적인 일대일 동등성이나 완전한 대응을 뜻하지 않는다.
- 작은 조직은 SSDF 목록을 체크리스트로 쓰는 것부터 시작해도 된다. 성숙도 평가는 활동이 어느 정도 자리 잡은 뒤에 의미가 커진다.

### 3.6 평가를 진행하는 방법

| 단계 | 할 일 |
|------|------|
| 범위 정하기 | 평가 단위(전사·사업부·제품), 대상 프레임워크, 참여자 |
| 자료 수집 | 인터뷰와 함께 산출물(정책, 위협 모델, 리뷰 기록, 테스트 결과, 취약점 처리 기록) 확인 |
| 점수 매기기 | 실천별 현재 수준과 근거 기록 |
| 목표 정하기 | 위험·규제·자원을 고려한 실천별 목표 수준 |
| 로드맵 | 차이가 크고 위험이 높은 실천부터 단계별 개선 계획 |
| 재평가 | 정해진 주기나 큰 조직 변화 뒤 다시 평가해 추세 확인 |

### 3.7 어디에 쓰이는가

| 영역 | 적용 |
|------|------|
| Web·SaaS(Software as a Service) | 제품 팀별 SAMM 평가, 고객 보안 질의에 SSDF 기준으로 답변 |
| Cloud | 플랫폼 팀의 안전한 템플릿·파이프라인을 SSDF의 조직 준비·코드 보호 실천으로 설명 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 장비 제조사의 개발·수명주기 절차가 보증 체계의 감사 대상 → [Secure Development Fundamentals 3.6 어디에 쓰이는가](secure-development-fundamentals.md#36-어디에-쓰이는가) |
| AI | 생성형 AI(Generative AI)·기반 모델(Foundation Model) 개발에는 SSDF를 확장한 *NIST SP 800-218A* Community Profile → [Secure Development in Practice](secure-development-in-practice.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 성숙도 점수 자체를 목표로 삼음 | 증거 없는 점수 부풀리기, 실제 보안은 그대로 | 점수마다 근거 산출물, 결과 지표와 함께 보기 |
| 자체 평가만 하고 검증하지 않음 | 낙관적 평가 | 산출물 확인, 주기적으로 외부·타 부서 검토 |
| 여러 팀 점수를 평균 냄 | 약한 팀이 가려짐 | 팀별 결과와 최저 수준을 함께 보고 |
| 모든 실천을 최고 단계로 올리려 함 | 자원 분산, 중요한 빈틈은 남음 | 위험 기반 목표 수준을 실천별로 설정 |
| BSIMM의 흔한 활동을 그대로 따라 함 | 우리 위험과 무관한 활동에 투자 | 비교는 참고, 우선순위는 위협·위험으로 결정 |
| SSDF를 문서로만 준수 | 정책은 있으나 실행 증거 없음 | 실천별 구현 방식과 증거 정의 |
| 프레임워크마다 따로 평가 | 같은 활동을 중복 평가, 피로 누적 | 대응표 하나로 통합 평가 |
| 한 번 평가하고 방치 | 조직 변화가 반영 안 됨 | 정해진 주기 재평가, 추세 관리 |

점검 시 확인할 것: 기준 프레임워크와 평가 범위, 실천별 현재 수준과 근거 산출물, 목표 수준 설정 근거, 개선 로드맵과 진척, 재평가 주기, 프레임워크 간 대응표, 외부 설명(고객·조달)에 쓰는 기준과 실제 활동의 일치.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 SSDF 실천 목록

*NIST SP 800-218* Version 1.1 기준 실천을 그룹별로 정리하면 다음과 같다. 각 실천 아래에 여러 작업이 있다.

| 그룹 | 실천 |
|------|------|
| PO | 개발 보안 요구사항 정의 / 역할과 책임 이행 / 지원 도구 체계 구현 / 보안 점검 기준 정의와 사용 / 안전한 개발 환경 구현·유지 |
| PS | 모든 형태의 코드를 무단 접근·변조에서 보호 / 릴리스 무결성 검증 수단 제공 / 각 릴리스 보관과 보호 |
| PW | 보안 요구사항을 충족하고 위험을 완화하도록 설계 / 설계가 요구사항과 위험 정보를 따르는지 리뷰 / 가능하면 기능을 중복 구현하지 않고 검증된 기존 소프트웨어 재사용 / Secure Coding 실천을 따라 소스 코드 작성 / 컴파일·인터프리터·빌드 과정을 설정해 실행 파일 보안 강화 / 사람이 읽을 수 있는 코드를 리뷰·분석 / 실행 코드 테스트 / 기본 설정이 안전하도록 구성 |
| RV | 취약점을 지속적으로 식별·확인 / 평가·우선순위·수정 / 근본 원인 분석 |

- 표의 나열 순서는 구현 순서나 상대적 중요도를 뜻하지 않는다.
- 점검에서는 실천 단위가 아니라 **작업 단위**로 구현 방식과 증거를 확인하면 빈틈이 잘 드러난다.
- 개정판(*NIST SP 800-218 Rev. 1*)은 초안 단계이므로, 실천 목록이 바뀌면 이 표를 함께 검토한다.

### 5.2 SAMM 보안 실천

| 비즈니스 기능 | 보안 실천 |
|---------------|----------|
| Governance | Strategy & Metrics, Policy & Compliance, Education & Guidance |
| Design | Threat Assessment, Security Requirements, Secure Architecture |
| Implementation | Secure Build, Secure Deployment, Defect Management |
| Verification | Architecture Assessment, Requirements-driven Testing, Security Testing |
| Operations | Incident Management, Environment Management, Operational Management |

### 5.3 BSIMM 실천

| 영역 | 실천 |
|------|------|
| Governance | Strategy & Metrics, Compliance & Policy, Training |
| Intelligence | Attack Models, Security Features & Design, Standards & Requirements |
| SSDL Touchpoints | Architecture Analysis, Code Review, Security Testing |
| Deployment | Penetration Testing, Software Environment, Configuration Management & Vulnerability Management |

- 활동의 개수와 수준 배정은 판마다 관찰 결과에 따라 바뀐다. 특정 판의 활동 수를 고정값처럼 인용하지 않는다.

### 5.4 대략적인 대응 관계

세 자료의 구성 단위를 주제별로 나란히 놓으면 다음과 같다. 정확한 대응은 SSDF의 참조(References) 항목과 각 프레임워크가 공개한 대응 자료로 확인한다.

| 주제 | SSDF 그룹 | SAMM 실천 | BSIMM 실천 |
|------|----------|----------|-----------|
| 전략·정책·교육 | PO | Strategy & Metrics, Policy & Compliance, Education & Guidance | Strategy & Metrics, Compliance & Policy, Training |
| 위협·요구사항·설계 | PO, PW | Threat Assessment, Security Requirements, Secure Architecture | Attack Models, Standards & Requirements, Security Features & Design, Architecture Analysis |
| 구현·빌드 | PW, PS | Secure Build, Secure Deployment | Code Review, Software Environment |
| 검증 | PW | Architecture Assessment, Requirements-driven Testing, Security Testing | Security Testing, Penetration Testing |
| 취약점·운영 | RV | Defect Management, Incident Management, Environment Management, Operational Management | Configuration Management & Vulnerability Management |

- 이 표는 이해를 돕기 위한 주제별 묶음이다. 한 프레임워크의 실천이 다른 프레임워크의 실천과 일대일로 대응하지는 않으며, SSDF의 실천 하나가 여러 영역에 걸치기도 한다.

## 관련 문서

- 이전: [Secure Development Fundamentals](secure-development-fundamentals.md)
- 다음: [Security Requirements](security-requirements.md)
- 설계 원칙과 SSDF의 관계: [Secure by Design 5.2 개발 보안 프레임워크와의 관계](../security-architecture/secure-by-design.md#52-개발-보안-프레임워크와의-관계)
- 위험 기반 우선순위: [Risk Assessment](../threat-modeling/risk-assessment.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-218* | 네 가지 실천 그룹, 실천·작업 구성, 참조 대응 |
| *NIST SP 800-218A* | 생성형 AI Community Profile |
| OWASP SAMM 공식 자료 | 비즈니스 기능, 보안 실천, 흐름, 성숙도 단계, 평가 도구 |
| BSIMM 공식 자료 | 영역, 실천, 관찰 기반 모델 |
| *ISO/IEC 27034*, *IEC 62443-4-1* | 그 밖의 프레임워크 |
| OWASP DSOMM, OWASP ASVS | 그 밖의 프레임워크 |
