# Secure Development (개발 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 간 보고서, CISA=미국 사이버보안·인프라보안청, OWASP=Open Worldwide Application Security Project, ISO/IEC=국제표준화기구/국제전기기술위원회, MITRE=미국 비영리 연구기관(CWE 관리, CVE Program 운영 지원)

소프트웨어를 **만드는 과정 안에서** 보안 결함을 줄이고, 만든 것과 가져다 쓴 것을 검증하고, 출시 후 발견된 취약점(Vulnerability)에 대응하는 활동을 다루는 하위 영역이다.
보안 아키텍처가 "무엇을 어떤 구조로 지킬지"를 정한다면, 개발 보안은 그 설계가 **코드·빌드·배포 단계에서 실제로 지켜지게 하는 일**이다.
보안 요구사항(Security Requirements), Secure Coding, 보안 테스트(Security Testing), 소프트웨어 공급망(Software Supply Chain), CI/CD(Continuous Integration/Continuous Delivery) 파이프라인, 취약점 대응(Vulnerability Response)까지 하나의 흐름으로 정리한다.

> **구분 주의**: 설계 원칙과 제조사 책임은 [Secure by Design](../security-architecture/secure-by-design.md), 설계 단계의 위협 식별은 [Threat Modeling](../threat-modeling/README.md)에 있다.
> 개별 웹 취약점 유형(Injection, XSS:Cross-Site Scripting 등)의 원리는 [Web & Application Security](../web-app-security/README.md)에서 다룬다.
> 이 영역은 그것들을 **개발 주기 안에서 언제, 어떻게 적용하고 검증하는지**를 다룬다.

---

## 1. 개발 보안 지도

### 1.1 개발 주기와 보안 활동

SSDLC(Secure Software Development Life Cycle)는 별도의 개발 방법론이라기보다, 이미 쓰는 SDLC(Software Development Life Cycle, 폭포수·애자일·DevOps 등)의 **각 단계와 활동에 보안 실천사항(Security Practices)을 통합하는 접근 방식**이다.

| 단계 | 질문 | 대표 보안 활동 | 문서 |
|------|------|----------------|:---:|
| 요구사항 (Requirements) | 무엇을 지켜야 하는가? | 보안 요구사항 정의, 오용 사례(Abuse Case), 검증 수준(Verification Level) 선택 | [03](security-requirements.md) |
| 설계 (Design) | 어떤 구조로 지키는가? | 위협 모델링, 보안 설계 리뷰 | [Threat Modeling](../threat-modeling/README.md) |
| 구현 (Implementation) | 결함 없이 만드는가? | Secure Coding 기준, 코드 리뷰, 정적 분석(Static Analysis) | [04](secure-coding.md), [05](security-testing.md) |
| 빌드·통합 (Build·Integration) | 가져다 쓴 것과 빌드 결과를 믿을 수 있는가? | 의존성 분석, SBOM(Software Bill of Materials), 빌드 무결성(Integrity), 서명 | [06](software-supply-chain.md), [07](cicd-pipeline-security.md) |
| 검증 (Verification) | 실제로 막히는가? | 동적 분석(Dynamic Analysis), Fuzzing, 침투 시험(Penetration Testing) | [05](security-testing.md) |
| 릴리스·운영 (Release·Operations) | 발견된 취약점에 어떻게 대응하는가? | 취약점 접수·분석·수정·공지, 근본 원인 분석(Root Cause Analysis) | [08](vulnerability-response.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    R["요구사항"] --> D["설계"]
    D --> I["구현"]
    I --> B["빌드·통합"]
    B --> V["검증"]
    V --> O["릴리스·운영"]
    O --- F(["취약점·사고<br>근본 원인 반영"]) --> R
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class F aux
```

텍스트 설명: 요구사항에서 무엇을 지킬지 정하고, 설계·구현·빌드·검증을 거쳐 릴리스한다.
운영 중 발견된 취약점과 사고는 수정으로 끝나지 않고, 같은 유형이 다시 생기지 않도록 요구사항·코딩 기준·테스트로 되돌아간다.

### 1.2 Shift Left와 그 한계

- **Shift Left**는 표준이 정의한 통제나 방법론이 아니라, 보안 활동과 검증을 개발 주기의 앞쪽(요구사항·설계·구현)으로 당기려는 업계의 접근 방식이다. 결함은 늦게 발견할수록 고치는 범위가 커지기 때문이다.
- 앞쪽 활동만으로는 충분하지 않다. 운영 환경의 설정, 새로 공개되는 의존성 취약점, 실제 공격 시도는 출시 뒤에야 드러난다. 그래서 출시 후 대응(08)과 운영 피드백을 함께 설계한다. 개발 초기부터 운영까지 보안 활동을 이어 가는 관점을 업계에서는 Shift Everywhere라고도 부르며, Shift Left와 보완 관계다.
- 도구를 앞쪽에 많이 두는 것이 곧 Shift Left는 아니다. 개발자가 결과를 이해하고 고칠 수 있어야 하고, 오탐(False Positive)이 많은 도구는 오히려 경고를 무시하게 만든다.

### 1.3 결함을 찾는 방법의 지도

보안 테스트 도구는 "무엇을 보고 찾는가"로 나누면 정리가 쉽다. 상세 비교와 파이프라인 배치는 05에서 다룬다.

| 방법 | 보는 대상 | 잘 찾는 것 | 한계가 생기기 쉬운 부분 |
|------|-----------|-----------|-------------------------|
| SAST(Static Application Security Testing) | 실행하지 않은 소스·컴파일된 코드 | 위험한 함수 사용, 검증 없는 입력 흐름 | 실행 환경의 설정 오류와 런타임 동작은 충분히 반영하기 어렵고, 업무 맥락이 필요한 복잡한 인가(Authorization) 로직 결함은 놓칠 수 있다 |
| DAST(Dynamic Application Security Testing) | 실행 중인 애플리케이션의 외부 동작 | 실제로 응답에 드러나는 취약점, 설정 오류 | 테스트에서 도달하지 못한 기능·조건부 경로는 놓칠 수 있고, 소스 코드의 정확한 원인 위치는 파악하기 어렵다 |
| IAST(Interactive Application Security Testing) | 테스트 중 애플리케이션 내부 계측 | 실행된 경로의 입력 흐름과 원인 위치 | 테스트에서 실행되지 않은 코드 경로·기능은 탐지하기 어렵다 |
| SCA(Software Composition Analysis) | 의존성·구성요소 목록 | 알려진 취약점이 있는 구성요소, 라이선스 | 직접 작성한 코드의 논리 결함과 아직 알려지지 않은 취약점은 직접 탐지하는 데 한계가 있다 |
| Fuzzing | 비정상·변형 입력에 대한 반응 | 파서·프로토콜 처리의 충돌, 메모리 오류, 예외 처리 오류 | 기대 동작과 보안 속성을 따로 정의해야 하는 업무·인가 로직 결함은 일반적인 입력 기반 Fuzzing만으로는 찾기 어렵다 |
| 수동 리뷰·침투 시험 | 사람의 분석 | 업무 논리·인가 결함, 결함의 연쇄 | 범위 밖 영역, 반복 점검의 일관성 |

- 위 표는 경향의 비교다. 실제 탐지 범위는 도구의 분석 방식·규칙·설정·테스트 커버리지에 따라 달라진다. 예를 들어 SAST도 규칙에 따라 일부 인가 결함을 찾고, 상태 모델과 판정 기준(테스트 오라클(Test Oracle))을 갖춘 API Fuzzing은 인증·인가 문제를 찾기도 한다.
- 하나의 방법이 다른 방법을 대체하지 않는다. *NIST IR 8397*도 위협 모델링, 정적 분석, 하드코딩된 비밀 정보 탐지, Fuzzing, 웹 애플리케이션 스캐너 등 여러 검증 기법을 **조합**하도록 권고한다.

### 1.4 누가 책임지는가

| 주체 | 역할 |
|------|------|
| 개발자 | 보안 요구사항 구현, Secure Coding, 도구 결과 수정 |
| 보안 담당(AppSec) | 기준·도구 선정, 위협 모델링·리뷰 지원, 예외 승인 |
| 플랫폼·DevOps | 파이프라인·빌드 환경 보호, 비밀 관리(Secrets Management), 기본 보안 설정(Secure by Default) 제공 |
| 경영·제품 책임자 | 보안 활동에 쓸 시간·인력 배정, 잔여 위험(Residual Risk) 승인 |
| 공급자·오픈소스 | 가져다 쓰는 구성요소의 품질과 취약점 대응 (사용 조직의 검증 책임은 남는다) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Secure Development Fundamentals](secure-development-fundamentals.md) | SSDLC의 정의와 단계별 활동, Shift Left, 역할과 책임, 개발 방식(애자일·DevOps)별 적용 | 핵심 |
| 02 | [SSDF & Maturity Models](ssdf-maturity-models.md) | *NIST SP 800-218* SSDF의 네 가지 실천 그룹(Practice Groups), OWASP SAMM·BSIMM 성숙도 모델, 프레임워크 선택과 조합 | 핵심 |
| 03 | [Security Requirements](security-requirements.md) | 보안 요구사항 도출, 오용 사례, OWASP ASVS 검증 수준, 요구사항과 테스트 연결 | 핵심 |
| 04 | [Secure Coding](secure-coding.md) | 입력 검증(Input Validation)·출력 인코딩(Output Encoding)·매개변수화, 오류 처리와 로깅, 비밀 정보 취급, 메모리 안전(Memory Safety), CWE(Common Weakness Enumeration) 기반 결함 유형 | 핵심 |
| 05 | [Security Testing](security-testing.md) | SAST·DAST·IAST·SCA·Fuzzing·침투 시험 비교, 오탐·미탐(False Negative), 결과 분류와 수정 흐름 | 핵심 |
| 06 | [Software Supply Chain Security](software-supply-chain.md) | 의존성 위험(취약 구성요소·Typosquatting·Dependency Confusion), SBOM, 빌드 출처 증명(Provenance)과 서명, SLSA(Supply-chain Levels for Software Artifacts) | 확장 |
| 07 | [CI/CD Pipeline Security](cicd-pipeline-security.md) | 파이프라인 자체의 공격 표면(Attack Surface), 비밀 정보와 실행 권한, 보안 게이트(Security Gate) 배치, IaC(Infrastructure as Code) 검사 | 확장 |
| 08 | [Vulnerability Response](vulnerability-response.md) | 취약점 접수·분석·수정·공지, CVE(Common Vulnerabilities and Exposures)·CWE 연결, VEX(Vulnerability Exploitability eXchange), 근본 원인 분석 | 확장 |
| 09 | [Secure Development in Practice](secure-development-in-practice.md) | Web·Cloud·5G·AI 개발에 적용, 생성형 AI(Generative AI) 개발 보안, 성숙도 평가와 점검 방법 | 확장 |

- **핵심 과정(01~05)**: 개발 주기 안의 보안 활동과 그 기준이다.
- **확장 과정(06~09)**: 가져다 쓰는 것과 만드는 과정 자체의 보안, 출시 후 대응, 실제 적용으로 넓힌다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| SCA | 05는 테스트 기법으로서의 비교, 06은 구성요소 식별·SBOM 관리, 08은 발견된 취약점의 처리 |
| SBOM | 06은 의미·구성·관리, 07은 파이프라인에서의 자동 생성·검증 |
| 산출물 서명(Artifact Signing) | 06은 공급망 무결성 원칙과 출처 증명, 07은 빌드·배포 과정의 실제 서명·검증 |
| 비밀 정보 | 04는 코드 안의 비밀 정보 취급(하드코딩 금지), 07은 파이프라인·빌드 환경의 비밀 정보와 권한 |
| IaC·컨테이너 이미지 | 07은 파이프라인 안의 검사 배치, 설정 기준과 런타임 보호는 Cloud 영역 |
| 취약점 공개(Vulnerability Disclosure) | 07은 파이프라인 침해 방지, 08은 제품 취약점의 접수·처리·공개(CSAF·VEX 포함) |
| SSDF와 SLSA | SSDF는 개발 보안 전체 프레임워크(02), SLSA는 빌드·공급망 무결성에 특화된 프레임워크(06) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>SSDF·성숙도"]
    A --> C["03<br>보안 요구사항"]
    C --> D["04<br>Secure Coding"]
    C --> E["05<br>보안 테스트"]
    D --> E
    E --> F["06<br>공급망"]
    E --> G["07<br>CI/CD"]
    F --> G
    E --> H["08<br>취약점 대응"]
    B --> I["09<br>실무 적용"]
    G --> I
    H --> I
```

텍스트 설명: 01 기초에서 개발 주기와 보안 활동의 전체 그림을 잡고, 조직 차원의 기준인 SSDF·성숙도 모델(02)과 제품 차원의 기준인 보안 요구사항(03)으로 나뉜다.
보안 요구사항은 Secure Coding(04)과 보안 테스트(05)의 기준이 된다. 테스트는 가져다 쓴 구성요소(06), 파이프라인(07), 출시 후 취약점 대응(08)으로 이어지고, 실무 적용(09)에서 합쳐진다.

### 권장 학습 우선순위

1. **개발 주기 전체 그림** — 어느 단계에 어떤 활동이 있는가 (01)
2. **보안 요구사항 + Secure Coding** — 무엇을 지켜야 하고 어떻게 만드는가 (03, 04)
3. **보안 테스트** — 도구별로 무엇을 찾고 무엇을 놓치는가 (05)
4. **SSDF·성숙도 모델** — 조직의 개발 보안 수준을 설명하고 점검하는 기준 (02)
5. **공급망 + CI/CD** — 가져다 쓰는 것과 빌드 과정 자체의 보안 (06, 07)
6. **취약점 대응 + 실무 적용** — 출시 후 대응과 영역별 적용 (08, 09)

---

## 3. 기준 표준

각 문서가 인용할 표준과 자료다.

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 개발 보안 프레임워크 | *NIST SP 800-218* SSDF(Secure Software Development Framework) Version 1.1 (Final). 개정판 *NIST SP 800-218 Rev. 1* (Version 1.2)은 초안(Draft) | [01](secure-development-fundamentals.md), [02](ssdf-maturity-models.md) |
| 생성형 AI 개발 보안 | *NIST SP 800-218A* (SSDF의 생성형 AI·이중 용도 기반 모델(Dual-Use Foundation Model) Community Profile) | [09](secure-development-in-practice.md) |
| 성숙도 모델 | OWASP SAMM(Software Assurance Maturity Model), BSIMM(Building Security In Maturity Model) | [02](ssdf-maturity-models.md) |
| 보안 요구사항·검증 | OWASP ASVS(Application Security Verification Standard) | [03](security-requirements.md) |
| 결함 유형 | MITRE CWE, CWE Top 25 Most Dangerous Software Weaknesses | [04](secure-coding.md), [08](vulnerability-response.md) |
| Secure Coding 지침 | OWASP Cheat Sheet Series, SEI(Software Engineering Institute) CERT Coding Standards (언어·플랫폼별 Secure Coding 표준 모음) | [04](secure-coding.md) |
| 개발자 검증 | *NIST IR 8397* (개발자의 소프트웨어 검증 최소 기준(Guidelines on Minimum Standards for Developer Verification of Software)) | [05](security-testing.md) |
| 웹 보안 테스트 | OWASP WSTG(Web Security Testing Guide) | [05](security-testing.md) |
| SBOM 형식 | SPDX(Software Package Data Exchange), CycloneDX | [06](software-supply-chain.md) |
| 빌드 무결성 | SLSA | [06](software-supply-chain.md), [07](cicd-pipeline-security.md) |
| 공급망 위험 관리(Risk Management) | *NIST SP 800-161 Rev. 1* | [06](software-supply-chain.md) |
| CI/CD 위험 | OWASP Top 10 CI/CD Security Risks | [07](cicd-pipeline-security.md) |
| 취약점 공개·처리 | *ISO/IEC 29147* (취약점 공개), *ISO/IEC 30111* (취약점 처리 절차(Vulnerability Handling Processes)), CVE, CSAF(Common Security Advisory Framework), VEX | [08](vulnerability-response.md) |
| 제조사 책임 | CISA Secure by Design 원칙 | [01](secure-development-fundamentals.md), [08](vulnerability-response.md) |

- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **설계 원칙, Secure by Default, 제조사 책임과 투명성(Transparency)** → [Secure by Design](../security-architecture/secure-by-design.md). 여기서는 그 원칙을 **개발 활동으로 옮기는 방법**을 다룬다.
- **위협 식별 방법(STRIDE·Attack Tree)과 위험 평가(Risk Assessment)** → [Threat Modeling](../threat-modeling/README.md)
- **CVSS(Common Vulnerability Scoring System)·EPSS(Exploit Prediction Scoring System)·KEV(Known Exploited Vulnerabilities) 점수와 우선순위** → [Risk Scoring](../threat-modeling/risk-scoring.md)
- **개별 웹·API 취약점 유형의 원리** → [Web & Application Security](../web-app-security/README.md), [OWASP Top 10:2025와 문서 대응](../web-app-security/README.md#13-owasp-top-102025와-이-지식베이스)
- **암호 알고리즘 선택과 키 관리** → [Cryptography in Practice](../cryptography/cryptography-in-practice.md), [Key Management](../cryptography/key-management.md)
- **파이프라인·워크로드의 신원과 토큰** → [Workload Identity](../pki-identity/workload-identity.md)
- **운영 중 탐지·사고 대응(Incident Response)** → [Security Operations](../security-operations/README.md)
- **컨테이너 이미지·클라우드 설정 점검** → [Cloud Native](../../cloud-security/cloud-native/README.md), [Cloud Posture & Compliance](../../cloud-security/posture-compliance/README.md)
- **AI 모델·데이터 공급망** → [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 개발 보안 개념 |
|------|------------------------|
| Security Architecture | 설계 원칙을 요구사항·코딩 기준으로 옮기기, 메모리 안전 언어(Memory-Safe Language) 전환, 기본 보안 설정 → [Secure by Design](../security-architecture/secure-by-design.md) |
| Threat Modeling | 설계 단계 위협 모델을 보안 요구사항과 테스트 범위로 연결 → [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md) |
| Cryptography | 검증된 라이브러리 사용, 직접 구현 금지, 난수·비밀 정보 취급 → [Cryptography in Practice](../cryptography/cryptography-in-practice.md) |
| PKI & Identity | 코드·산출물 서명, 파이프라인의 단기 토큰(Short-lived Token) → [Workload Identity](../pki-identity/workload-identity.md) |
| Cloud | IaC 검사, 컨테이너 이미지 검증, 배포 파이프라인 권한 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 네트워크 장비 소프트웨어의 개발·검증 절차, NF(Network Function) 소프트웨어 공급망 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | 모델·데이터·프롬프트를 포함한 개발 주기, AI 코딩 도구가 만든 코드의 검증 → [AI Security](../../ai-security/README.md) |
