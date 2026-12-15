# Domain 8. Software Development Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, CISA=미국 사이버보안·인프라보안청

ISC2 CISSP 시험 Domain 8의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 10%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **소프트웨어를 만들고 들여오는 과정 전체에 보안을 어떻게 넣고, 그 효과를 어떻게 확인하는가**를 다룬다. 직접 만든 코드뿐 아니라 가져다 쓴 라이브러리, 빌드·배포 도구, 사서 쓰는 상용 제품과 클라우드 서비스까지 범위에 든다.
지식베이스에서는 [Secure Development](../../security-fundamentals/secure-development/README.md)가 이 도메인의 대부분을 다루고, 소스 코드 수준의 약점과 API(Application Programming Interface) 보안은 [Web & Application Security](../../security-fundamentals/web-app-security/README.md), 위험 분석은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), 변경 기록(Change Logging)과 패치는 [Security Operations](../../security-fundamentals/security-operations/README.md), 도입 소프트웨어(Acquired Software)의 공급자 평가는 [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    L["8.1 SDLC 보안<br>방법론·성숙도·변경"] --> C["8.5 코딩 기준<br>약점·API·실천"]
    L --> E["8.2 개발 생태계<br>도구·CI/CD·검사"]
    C --> E
    A["8.4 도입 소프트웨어<br>상용·오픈소스·클라우드"] --> E
    E --> V["8.3 효과 평가<br>변경 기록·위험 분석"]
    A --> V
    V --> L
```

8.1은 개발 주기의 각 단계에 보안 활동을 넣는 틀이다. 그 틀 안에서 8.5가 코드를 어떻게 쓸지 기준을 정하고, 8.2의 개발 생태계(언어·라이브러리·도구·저장소·파이프라인·보안 테스트)가 그 기준을 실제로 강제하고 검증한다. 8.4의 도입 소프트웨어는 직접 만들지 않았지만 같은 생태계에 들어와 같은 위험을 만든다. 8.3은 직접 만든 것과 들여온 것 모두에 대해 변경 기록과 위험 분석으로 보안 활동의 효과를 확인하고, 그 결과를 다시 8.1의 절차와 기준에 반영한다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 8.1 Understand and integrate security in the Software Development Life Cycle (SDLC)

SDLC(Software Development Life Cycle)의 요구사항·설계·구현·빌드·검증·릴리스·운영 단계마다 보안 활동을 넣는 목표다. 이렇게 보안을 통합한 개발 방식을 SSDLC(Secure Software Development Life Cycle)라고 부르며, 별도의 방법론이 아니라 이미 쓰는 개발 주기에 보안 실천을 더하는 접근이다. 개발 방식에 맞추는 방법, 수준을 재는 성숙도 모델(Maturity Model), 출시 뒤 운영과 변경, 함께 일하는 팀 구성까지 이어져야 활동이 실제로 돌아간다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 8.1.1 Development methodologies (e.g., Agile, Waterfall, DevOps, DevSecOps, Scaled Agile Framework) | 보안 활동은 같아도 개발 방식에 따라 넣는 시점과 단위가 다르다. 폭포수(Waterfall)는 단계가 끝날 때 보안 검토 게이트를 두고, 애자일(Agile)은 보안 요구사항(Security Requirements)을 사용자 스토리(User Story)·수용 기준(Acceptance Criteria)과 완료 정의(DoD:Definition of Done)에 넣으며, DevOps·DevSecOps는 검사를 파이프라인에 자동화하고 운영 결과를 개발로 되돌린다. Scaled Agile Framework(SAFe)는 여러 애자일 팀을 조율하고 조직 수준의 계획·실행·전달을 맞추는 프레임워크로, 팀이 늘어도 같은 보안 기준을 공유하게 하는 것이 관건이다 | [Secure Development Fundamentals 3.3 개발 방식별 적용](../../security-fundamentals/secure-development/secure-development-fundamentals.md#33-개발-방식별-적용), [3.2 Shift Left의 실천과 함정](../../security-fundamentals/secure-development/secure-development-fundamentals.md#32-shift-left의-실천과-함정) |
| 8.1.2 Maturity models (e.g., Capability Maturity Model (CMM), Software Assurance Maturity Model (SAMM)) | 성숙도 모델은 "지금 얼마나 하고 있고 다음에 무엇을 할지"에 답한다. OWASP SAMM(Software Assurance Maturity Model)은 다섯 비즈니스 기능(Business Functions)과 15개 보안 실천별로 1~3단계 성숙도를 자체 평가하고, 실천마다 목표 수준을 따로 정하는 처방형 모델(Prescriptive Model)이다. CMM(Capability Maturity Model)은 소프트웨어 개발 조직의 프로세스 성숙도를 단계별로 평가하고 개선하기 위한 모델로 보안 전용이 아니며, CMMI(Capability Maturity Model Integration)는 이를 통합·확장한 프로세스 개선 모델로, 소프트웨어뿐 아니라 시스템 엔지니어링·서비스 등에도 적용한다. 실천 목록인 SSDF(Secure Software Development Framework)나 관찰 기반 모델(Descriptive Model)인 BSIMM(Building Security In Maturity Model)과는 목적이 다르다 | CMM·CMMI는 이 페이지에서 설명. SSDF·SAMM·BSIMM: [SSDF & Maturity Models 2.2 실천 목록, 처방형 모델, 기술형 모델](../../security-fundamentals/secure-development/ssdf-maturity-models.md#22-실천-목록-처방형-모델-기술형-모델), [3.2 OWASP SAMM](../../security-fundamentals/secure-development/ssdf-maturity-models.md#32-owasp-samm), [3.5 선택과 조합](../../security-fundamentals/secure-development/ssdf-maturity-models.md#35-선택과-조합) |
| 8.1.3 Operation and maintenance | 출시 뒤에도 취약점(Vulnerability)을 접수·분석·수정·공지하고, 의존성을 다시 검사하고, 근본 원인(Root Cause)을 요구사항·코딩 기준·테스트로 되돌린다. 운영 중인 시스템의 패치는 자산 목록(Asset Inventory)·우선순위·검증을 갖춘 취약점 관리(Vulnerability Management) 절차로 적용한다 | [Secure Development Fundamentals 3.1 단계별 보안 활동](../../security-fundamentals/secure-development/secure-development-fundamentals.md#31-단계별-보안-활동), [Vulnerability Response 3.2 처리 절차](../../security-fundamentals/secure-development/vulnerability-response.md#32-처리-절차), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |
| 8.1.4 Change management | 코드·파이프라인 정의·설정의 변경은 리뷰·승인·기록을 거쳐 반영한다. 보호 브랜치(Protected Branch)와 필수 리뷰로 자기 변경을 스스로 승인하지 못하게 하고, 운영 배포는 지정된 승인자의 승인 뒤에 진행하며, 게이트를 건너뛴 배포는 사유·승인자·만료를 남기고 사후 검토한다. 인증 흐름이나 외부 노출 API처럼 위험이 큰 변경에는 위협 모델링(Threat Modeling)과 집중 리뷰를 더한다. 설정 변경은 구성 관리(Configuration Management)의 기준 구성과 대조해 검증한다 | [CI/CD Pipeline Security 3.2 소스와 파이프라인 정의의 보호](../../security-fundamentals/secure-development/cicd-pipeline-security.md#32-소스와-파이프라인-정의의-보호), [3.5 보안 게이트의 배치와 강제](../../security-fundamentals/secure-development/cicd-pipeline-security.md#35-보안-게이트의-배치와-강제), [Network Monitoring & Operations 3.9 구성 관리와 변경 검증](../../security-fundamentals/network-security/network-monitoring-operations.md#39-구성-관리와-변경-검증) |
| 8.1.5 Integrated Product Team | 개발·시험·운영·보안·사업 담당처럼 제품에 관계된 여러 기능의 인원이 한 팀으로 모여 제품 결과를 함께 책임지는 조직 방식이며, 구성원은 프로젝트에 따라 달라진다. 보안 담당이 처음부터 구성원으로 참여하면 요구사항과 설계 단계에서 보안 판단이 나오고, 출시 직전에 보안 검토가 몰리는 일이 줄어든다. 팀 안의 역할 구분(개발자, 보안 챔피언(Security Champion), 플랫폼 담당, 제품 책임자(Product Owner))은 관련 문서에 있다 | 이 페이지에서 설명. 역할과 책임: [Secure Development Fundamentals 3.4 역할과 책임](../../security-fundamentals/secure-development/secure-development-fundamentals.md#34-역할과-책임) |

### 8.2 Identify and apply security controls in software development ecosystems

코드를 만드는 데 쓰는 언어·라이브러리·도구·저장소·파이프라인·실행 환경과 보안 테스트 도구를 하나의 생태계로 보고, 각 요소에 맞는 통제를 두는 목표다. 이 생태계의 어느 한 곳이 변조되면 정상 코드에서도 오염된 산출물이 나오므로, 개발 환경 자체가 보호 대상이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 8.2.1 Programming languages | C·C++처럼 메모리를 직접 다루는 언어에서는 경계 밖 접근(Out-of-bounds Access), 해제 후 사용(Use After Free) 같은 결함이 코드 실행으로 이어질 수 있다. 새 코드에는 메모리 안전 언어를 우선 쓰고, 기존 코드는 정적 분석(Static Analysis)·Fuzzing·컴파일러 보호 기능으로 보완한다. Injection과 인가(Authorization) 누락은 언어와 관계없이 생기므로 언어별 코딩 기준이 함께 필요하다 | [Secure Coding 3.6 메모리 안전](../../security-fundamentals/secure-development/secure-coding.md#36-메모리-안전), [5.3 언어별 기준](../../security-fundamentals/secure-development/secure-coding.md#53-언어별-기준) |
| 8.2.2 Libraries | 인증·암호·파싱은 직접 구현하지 않고 검증된 라이브러리를 쓴다. 대신 라이브러리는 간접 의존성(Transitive Dependency)까지 끌고 와 알려진 취약 버전, 이름을 흉내 낸 악성 패키지(Typosquatting), Dependency Confusion, 탈취된 계정의 악성 새 버전 같은 위험이 생긴다. 사내 저장소를 거쳐 받고, 잠금 파일(Lock File)로 버전과 해시를 고정하고, 출시 뒤에도 다시 검사한다 | [Secure Coding 2.2 핵심 원리](../../security-fundamentals/secure-development/secure-coding.md#22-핵심-원리), [Software Supply Chain Security 3.1 의존성 위험](../../security-fundamentals/secure-development/software-supply-chain.md#31-의존성-위험), [3.2 안전한 의존성 사용](../../security-fundamentals/secure-development/software-supply-chain.md#32-안전한-의존성-사용) |
| 8.2.3 Tool sets | 컴파일러·빌드 도구·패키지 관리자(Package Manager)·파이프라인의 공유 작업과 플러그인도 공급망의 일부다. 도구가 변조되면 비밀 정보가 새거나 산출물이 오염된다. 공유 작업은 바뀔 수 있는 태그 대신 커밋 해시로 고정하고, 검토한 도구만 허용 목록(Allowlist)으로 쓰며, 도구에 넘기는 토큰의 범위를 확인한다 | [CI/CD Pipeline Security 3.7 외부 작업과 도구](../../security-fundamentals/secure-development/cicd-pipeline-security.md#37-외부-작업과-도구), [Software Supply Chain Security 2.1 공급망의 구성과 공격 지점](../../security-fundamentals/secure-development/software-supply-chain.md#21-공급망의-구성과-공격-지점) |
| 8.2.4 Integrated Development Environment | IDE(Integrated Development Environment)는 개발자가 코드를 쓰고 디버그하는 작업 환경이다. IDE 플러그인으로 정적 분석과 비밀 정보 검사(Secret Scanning)를 돌리면 결함을 코드 작성 중에 고칠 수 있다. IDE의 확장 기능과 연결된 저장소 토큰은 개발자 권한으로 동작하므로, 확장 기능도 들여온 코드처럼 출처를 확인해 설치한다 | 확장 기능 관리는 이 페이지에서 설명. 검사 도구: [Secure Development Fundamentals 3.2 Shift Left의 실천과 함정](../../security-fundamentals/secure-development/secure-development-fundamentals.md#32-shift-left의-실천과-함정), [Security Testing 3.1 SAST](../../security-fundamentals/secure-development/security-testing.md#31-sast) |
| 8.2.5 Runtime | 코드가 실제로 실행되는 인터프리터·가상 머신(VM:Virtual Machine)·컨테이너·운영체제 환경이다. 스택 보호(Stack Protection)·ASLR(Address Space Layout Randomization) 같은 컴파일러·플랫폼 보호 기능을 켜고, 실행 계정과 토큰의 권한을 필요한 만큼으로 줄인다(최소 권한(Least Privilege)). 운영 중 애플리케이션 내부 행위를 감시해 공격을 막는 RASP(Runtime Application Self-Protection)는 테스트 중 결함을 찾는 IAST(Interactive Application Security Testing)와 목적이 다르다 | [Secure Coding 3.6 메모리 안전](../../security-fundamentals/secure-development/secure-coding.md#36-메모리-안전), [2.2 핵심 원리](../../security-fundamentals/secure-development/secure-coding.md#22-핵심-원리), [Security Testing 3.3 IAST](../../security-fundamentals/secure-development/security-testing.md#33-iast) |
| 8.2.6 Continuous Integration and Continuous Delivery (CI/CD) | CI/CD(Continuous Integration/Continuous Delivery) 파이프라인에는 코드·비밀 정보·배포 권한이 모여 공격 표면(Attack Surface)이 넓다. 외부 기여 코드를 실행하는 작업과 비밀·배포 권한이 있는 작업을 분리하고, 장기 키 대신 실행마다 발급되는 단기 자격 증명(Short-lived Credential)을 쓰고, 작업마다 새로 만들고 버리는 러너를 쓴다. 보안 검사는 파이프라인 파일이 아니라 저장소 설정의 필수 조건으로 두고, 배포 시점에 서명·출처 증명(Provenance Attestation)을 다시 확인한다 | [CI/CD Pipeline Security 3.1 파이프라인의 공격 표면](../../security-fundamentals/secure-development/cicd-pipeline-security.md#31-파이프라인의-공격-표면), [3.3 비밀 정보와 실행 권한](../../security-fundamentals/secure-development/cicd-pipeline-security.md#33-비밀-정보와-실행-권한), [3.4 러너와 실행 환경](../../security-fundamentals/secure-development/cicd-pipeline-security.md#34-러너와-실행-환경), [3.5 보안 게이트의 배치와 강제](../../security-fundamentals/secure-development/cicd-pipeline-security.md#35-보안-게이트의-배치와-강제) |
| 8.2.7 Software configuration management (CM) | 소스·의존성·빌드 설정·IaC(Infrastructure as Code)를 버전 관리(Version Control)해, 어떤 릴리스가 어떤 구성으로 만들어졌는지 재현하고 추적할 수 있게 하는 구성 관리다. 잠금 파일로 의존성을 고정하고, SBOM(Software Bill of Materials)으로 릴리스의 구성요소를 기록하며, 코드와 실제 인프라의 차이(드리프트(Drift))를 탐지한다 | [Software Supply Chain Security 3.2 안전한 의존성 사용](../../security-fundamentals/secure-development/software-supply-chain.md#32-안전한-의존성-사용), [3.3 SBOM](../../security-fundamentals/secure-development/software-supply-chain.md#33-sbom), [CI/CD Pipeline Security 3.6 IaC 검사](../../security-fundamentals/secure-development/cicd-pipeline-security.md#36-iac-검사) |
| 8.2.8 Code repositories | 저장소는 직접 푸시를 막고 필수 리뷰·필수 검사를 통과해야 병합되는 보호 브랜치, 파이프라인 정의 파일에 대한 코드 소유자 리뷰(Code Owner Review), 계정의 MFA(Multi-Factor Authentication)와 퇴사 시 회수, 연동 앱의 정기 검토로 지킨다. 저장소에 올라간 비밀 정보는 이력에서 지워도 이미 복제되었을 수 있으므로 폐기하고 재발급한다 | [CI/CD Pipeline Security 3.2 소스와 파이프라인 정의의 보호](../../security-fundamentals/secure-development/cicd-pipeline-security.md#32-소스와-파이프라인-정의의-보호), [Secure Coding 3.5 비밀 정보 취급](../../security-fundamentals/secure-development/secure-coding.md#35-비밀-정보-취급) |
| 8.2.9 Application security testing (e.g., static application security testing (SAST), dynamic application security testing (DAST), software composition analysis, Interactive Application Security Test (IAST)) | SAST(Static Application Security Testing)는 실행하지 않은 코드에서 입력 흐름을, DAST(Dynamic Application Security Testing)는 실행 중인 애플리케이션의 외부 응답을, IAST는 테스트 중 내부 계측(Instrumentation)으로 실행된 경로를, SCA(Software Composition Analysis)는 외부 구성요소의 알려진 취약점과 라이선스를 본다. 보는 대상이 달라 서로 대체하지 않고 조합하며, 도구가 아무것도 찾지 못했다는 것이 결함이 없다는 뜻은 아니다 | [Secure Development 1.3 결함을 찾는 방법의 지도](../../security-fundamentals/secure-development/README.md#13-결함을-찾는-방법의-지도), [Security Testing 3.1 SAST](../../security-fundamentals/secure-development/security-testing.md#31-sast), [3.2 DAST](../../security-fundamentals/secure-development/security-testing.md#32-dast), [3.3 IAST](../../security-fundamentals/secure-development/security-testing.md#33-iast), [3.4 SCA](../../security-fundamentals/secure-development/security-testing.md#34-sca), [3.7 파이프라인 배치](../../security-fundamentals/secure-development/security-testing.md#37-파이프라인-배치) |

### 8.3 Assess the effectiveness of software security

개발 보안 활동이 실제로 효과가 있는지 확인하는 목표다. 정책과 도구가 있다는 사실보다 실제 릴리스에서 활동이 수행되었는지를 본다. 최근 릴리스를 골라 보안 요구사항, 위협 모델, 리뷰 기록, 테스트 결과, 예외 승인, SBOM·서명, 출시 후 취약점 처리까지 증거를 따라가고, 수정 소요 시간(Time to Remediate)·기한 초과 건수·유형별 재발률 같은 지표로 추세를 본다.

관련 문서: [Secure Development in Practice 3.5 개발 보안 점검 방법](../../security-fundamentals/secure-development/secure-development-in-practice.md#35-개발-보안-점검-방법), [Secure Development Fundamentals 5.2 단계별 점검 증거](../../security-fundamentals/secure-development/secure-development-fundamentals.md#52-단계별-점검-증거), [5.3 지표](../../security-fundamentals/secure-development/secure-development-fundamentals.md#53-지표)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 8.3.1 Auditing and logging of changes | 누가·언제·어느 커밋으로 무엇을 바꾸고 배포·승인했는지 기록하고, 파이프라인 정의·보호 규칙·비밀 정보·러너 설정의 변경도 남긴다. 로그의 무결성(Integrity)과 접근 통제(Access Control)를 위해 로그는 CI/CD 시스템 밖의 중앙 저장소로 보내 파이프라인 관리자도 지우지 못하게 하고, 보호 규칙 변경이나 평소와 다른 주체의 운영 배포를 탐지 대상으로 삼는다 | [CI/CD Pipeline Security 3.8 로깅과 감사](../../security-fundamentals/secure-development/cicd-pipeline-security.md#38-로깅과-감사), [Security Logging 3.7 무결성과 접근 통제](../../security-fundamentals/security-operations/security-logging.md#37-무결성과-접근-통제) |
| 8.3.2 Risk analysis and mitigation | 위협 모델링으로 찾은 위협을 발생 가능성(Likelihood)과 영향으로 평가해 위험 등록부(Risk Register)에 올리고, 개발 중 발견사항은 위험 기반 차단 기준으로 수정 여부를 정한다. 기한 안에 고칠 수 없으면 보완 통제(Compensating Control)·만료 기한·책임자를 적은 예외를 만들고, 잔여 위험(Residual Risk)은 위험 소유자(Risk Owner)나 지정된 승인 권한자가 승인한다 | [Risk Assessment 3.7 위협 모델에서 위험 등록부로](../../security-fundamentals/threat-modeling/risk-assessment.md#37-위협-모델에서-위험-등록부로), [Secure Development Fundamentals 3.5 보안 게이트와 예외](../../security-fundamentals/secure-development/secure-development-fundamentals.md#35-보안-게이트와-예외), [Risk Treatment 3.4 잔여 위험과 수용 승인](../../security-fundamentals/threat-modeling/risk-treatment.md#34-잔여-위험과-수용-승인) |

### 8.4 Assess security impact of acquired software

직접 만들지 않고 사거나 가져오거나 맡겨서 쓰는 소프트웨어의 보안 영향을 평가하는 목표다. 소프트웨어를 들여와도 그 위험을 관리할 책임은 들여온 조직에 남는다. 그래서 도입 소프트웨어의 평가는 제3자 위험(Third-Party Risk) 관리의 일부가 된다. 유형마다 볼 수 있는 증거와 통제할 수 있는 범위가 달라 평가 방법도 달라진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 8.4.1 Commercial-off-the-shelf (COTS) | 상용 기성 소프트웨어(COTS)는 구매자가 소스 코드·설계·빌드 과정에 접근하지 못하는 경우가 많아 내부 개발을 직접 검증하기 어렵다. 그래서 공급자를 제3자 위험 관리(Third-Party Risk Management) 대상으로 두고, 바이너리 분석(Binary Analysis)과 취약점 시험, SBOM, 코드 서명(Code Signing)·무결성 검증, 공급자의 보증 자료(보안 개발 자가 증명(Secure Software Development Self-Attestation), 취약점 공개·처리 정책, 보안 업데이트 지원 기간), 독립 평가 결과로 보완하고, 도입 뒤에는 기본 설정을 강화하고 보안 공지(Security Advisory)와 패치를 추적한다 | [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기), [Secure Development Fundamentals 5.1 SSDF의 성격](../../security-fundamentals/secure-development/secure-development-fundamentals.md#51-ssdf의-성격), [Software Supply Chain Security 3.3 SBOM](../../security-fundamentals/secure-development/software-supply-chain.md#33-sbom) |
| 8.4.2 Open source | 코드를 누구나 볼 수 있다는 것이 누군가 검토했다는 보장은 아니며, 관리자가 자원봉사자인 경우가 많다. 들이기 전에 관리 활동·관리자 수·보안 정책(Security Policy)을 확인하고, 사내 저장소를 거쳐 받고, 버전과 해시를 고정하고, SCA로 취약점과 라이선스를 계속 확인한다. 자동 점검 점수는 참고 자료일 뿐 취약점이 없다는 뜻이 아니다 | [Software Supply Chain Security 2.2 왜 어려운가](../../security-fundamentals/secure-development/software-supply-chain.md#22-왜-어려운가), [3.2 안전한 의존성 사용](../../security-fundamentals/secure-development/software-supply-chain.md#32-안전한-의존성-사용), [Security Testing 3.4 SCA](../../security-fundamentals/secure-development/security-testing.md#34-sca) |
| 8.4.3 Third-party | 외주 개발 코드, 협력사가 만든 구성요소나 플러그인처럼 제3자가 만든 소프트웨어다. 맡겨도 발주 조직의 위험 관리(Risk Management) 책임은 남으므로, 공급자를 중요도로 등급을 나눠 실사(Due Diligence)하고, 계약에 보안 요구사항·사고 통지·검증 권리를 넣고, 인수할 때 보안 시험을 거친다 | [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기), [3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항) |
| 8.4.4 Managed services (e.g., enterprise applications) | 사업자가 운영까지 맡는 전사 애플리케이션 같은 관리형 서비스는 사업자가 우리 망과 데이터에 닿는 경로를 가진다. 사업자의 접근 경로와 계정을 통제하고, 사고 통지 조항을 계약에 넣고, 인증서·보증 보고서(Assurance Report)의 범위에 우리가 쓰는 서비스가 들어가는지와 고객이 갖춰야 할 통제를 확인한다 | [Secure Communication Channels 3.7 제3자 연결](../../security-fundamentals/network-security/secure-communication-channels.md#37-제3자-연결), [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기) |
| 8.4.5 Cloud services (e.g., Software as a Service (SaaS), Infrastructure as a Service (IaaS), Platform as a Service (PaaS)) | SaaS(Software as a Service)·PaaS(Platform as a Service)·IaaS(Infrastructure as a Service)는 공동 책임 모델(Shared Responsibility Model)에 따라 사업자와 고객이 통제를 나누며, 그 경계는 서비스 유형과 구성에 따라 다르다. 사업자의 인증·보증 보고서는 물려받는 통제(Inherited Controls)를 보여 줄 뿐, 계정·권한·설정·데이터처럼 고객 몫인 통제를 대신하지 않는다 | [Governance, Risk & Compliance in Practice 3.2 Cloud](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md#32-cloud), [Control Frameworks 4. 보안 관점](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#4-보안-관점-security-relevance), [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기), [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md) |

### 8.5 Define and apply secure coding guidelines and standards

조직의 언어와 프레임워크에 맞는 Secure Coding 기준을 정하고 적용하는 목표다. 기준은 문서로 두는 것만으로는 효과가 없고, 코드 리뷰·자동 검사·검증된 공통 구성요소로 강제할 때 같은 유형의 결함이 줄어든다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 8.5.1 Security weaknesses and vulnerabilities at the source-code level | 같은 유형의 결함이 반복되므로, 특정 제품의 특정 취약점(CVE:Common Vulnerabilities and Exposures)이 아니라 그 취약점이 속한 결함 유형(CWE:Common Weakness Enumeration)으로 원인을 기록해야 재발을 막을 수 있다. 소스 코드 수준의 대표 유형은 Injection, XSS(Cross-Site Scripting), 경계 검사 누락, 비밀 정보 하드코딩, 인가 검사 누락이다 | [Secure Coding 5.1 CWE의 구조](../../security-fundamentals/secure-development/secure-coding.md#51-cwe의-구조), [Vulnerability Response 3.3 CVE와 CWE](../../security-fundamentals/secure-development/vulnerability-response.md#33-cve와-cwe), [3.5 근본 원인 분석](../../security-fundamentals/secure-development/vulnerability-response.md#35-근본-원인-분석), [Web & Application Security 1.3 OWASP Top 10:2025와 이 지식베이스](../../security-fundamentals/web-app-security/README.md#13-owasp-top-102025와-이-지식베이스) |
| 8.5.2 Security of application programming interfaces (API) | API에서는 객체·속성·기능 수준의 인가 결함(BOLA:Broken Object Level Authorization·BOPLA:Broken Object Property Level Authorization·BFLA:Broken Function Level Authorization)과 제한 없는 자원 소비(Unrestricted Resource Consumption), 관리되지 않는 API가 흔하다. 명세를 먼저 정하고, 모든 요청에서 기능·객체·속성 권한을 확인하고, 스키마로 입력을 검증하고, 여러 단위의 속도 제한과 API 목록을 관리한다. API 게이트웨이는 객체 수준 인가를 대신하지 못한다 | [API Security 3.1 객체 수준 인가 결함 — BOLA](../../security-fundamentals/web-app-security/api-security.md#31-객체-수준-인가-결함--bola), [3.6 관리되지 않는 API — 인벤토리 결함](../../security-fundamentals/web-app-security/api-security.md#36-관리되지-않는-api--인벤토리-결함), [5.1 예방](../../security-fundamentals/web-app-security/api-security.md#51-예방) |
| 8.5.3 Secure coding practices | 서버 측에서 입력을 정규화(Canonicalization)한 뒤 허용 목록으로 입력 검증(Input Validation)을 하고, 출력 문맥에 맞게 인코딩하고, 질의·명령은 매개변수화해 입력이 구조를 바꾸지 못하게 한다. 보안 검사 중 예외가 나면 거부로 끝내고, 비밀 정보는 코드에 넣지 않으며, 인증·인가·암호·입력 파싱을 바꾸는 변경을 집중 리뷰한다. AI 코딩 도구가 만든 코드도 같은 기준으로 리뷰한다 | [Secure Coding 3.1 입력 검증](../../security-fundamentals/secure-development/secure-coding.md#31-입력-검증), [3.3 매개변수화와 안전한 API](../../security-fundamentals/secure-development/secure-coding.md#33-매개변수화와-안전한-api), [3.4 오류 처리와 로깅](../../security-fundamentals/secure-development/secure-coding.md#34-오류-처리와-로깅), [3.8 코드 리뷰](../../security-fundamentals/secure-development/secure-coding.md#38-코드-리뷰), [5.2 코딩 기준과 CWE 대응](../../security-fundamentals/secure-development/secure-coding.md#52-코딩-기준과-cwe-대응) |
| 8.5.4 Software-defined security | 하나의 엄격한 표준 정의는 없으며, 인프라와 워크로드 전반의 보안 정책과 통제를 장비마다 손으로 설정하는 대신 소프트웨어로 정의·관리·자동화하는 넓은 접근을 가리킨다. API, 중앙 정책 관리, Policy as Code, 자동 배포를 쓸 수 있고 구현은 아키텍처에 따라 다르다. SDN(Software-Defined Networking) 컨트롤러의 중앙 정책, 중앙에서 정의해 각 호스트에 배포하는 분산 방화벽(Distributed Firewall), IaC와 Policy as Code로 정의한 클라우드 설정이 예다. 정책이 코드가 되므로 코드처럼 리뷰·검사·버전 관리하고, 정책을 바꿀 수 있는 컨트롤러·API·라벨 권한을 가장 높은 수준으로 보호한다 | [Network Virtualization & Edge 3.5 SDN](../../security-fundamentals/network-security/network-virtualization-edge.md#35-sdn), [3.4 분산 방화벽](../../security-fundamentals/network-security/network-virtualization-edge.md#34-분산-방화벽), [CI/CD Pipeline Security 3.6 IaC 검사](../../security-fundamentals/secure-development/cicd-pipeline-security.md#36-iac-검사) |

## 3. 다른 도메인과의 연결

세부 번호(예: 8.2.9, 8.4.5)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 8.1 SDLC 보안 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.10 정보 시스템 수명주기(Information System Lifecycle) | 요구사항부터 폐기까지의 시스템 수명주기 안에서 개발 단계의 보안 활동 |
| 8.1·8.5 설계와 코딩 기준 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.1 안전한 설계 원칙(Secure Design Principles) | 최소 권한, 실패 시 안전(Fail-safe), 기본 보안 설정(Secure by Default) 같은 설계 원칙을 코딩 기준으로 구체화 |
| 8.1.3 운영·유지보수 | [Domain 7](domain-7-security-operations.md) 7.8 패치·취약점 관리 | 출시 뒤 패치의 배포와 운영 환경 적용 |
| 8.1.4 변경 관리 | [Domain 7](domain-7-security-operations.md) 7.9 변경 관리 | 운영 변경의 승인·기록 절차와 코드·배포 변경 통제 |
| 8.2.7 소프트웨어 구성 관리 | [Domain 7](domain-7-security-operations.md) 7.3 구성 관리 | 기준 구성, 자동화, 드리프트 탐지 |
| 8.2.5 실행 환경 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.4 정보 시스템의 보안 기능(Security Capabilities of Information Systems) | 메모리 보호 같은 플랫폼 보안 기능 |
| 8.2.9 보안 테스트 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.2 보안 통제 시험(Security Controls Testing) | 코드 리뷰와 시험(6.2.5), 오용 사례 시험(6.2.6), 인터페이스 시험(6.2.8) |
| 8.3 효과 평가 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.4 시험 결과 분석과 보고(Analyze Test Output and Generate Report) | 발견사항 정리와 개선 과제 |
| 8.3.1 변경 기록 | [Domain 7](domain-7-security-operations.md) 7.2 로깅·모니터링 | 로그 관리와 중앙 수집, 이상 탐지 |
| 8.3.2 위험 분석 | [Domain 1](domain-1-security-and-risk-management.md) 1.9 위험 관리 | 위험 평가·처리·수용의 공통 체계 |
| 8.3.2 위험 분석 | [Domain 1](domain-1-security-and-risk-management.md) 1.10 위협 모델링 | 위험 분석의 입력이 되는 위협 식별 |
| 8.4 도입 소프트웨어 | [Domain 1](domain-1-security-and-risk-management.md) 1.11 공급망 위험 관리(SCRM:Supply Chain Risk Management) | 공급자 제품·서비스의 위험과 제3자 평가·최소 보안 요구사항 같은 완화 |
| 8.4.5 클라우드 서비스 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.5 취약점 평가(Vulnerability Assessment)와 완화 | 클라우드 기반 시스템(3.5.6)의 취약점과 책임 분담 |
| 8.5.2 API 보안 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.5 취약점 평가와 완화 | 마이크로서비스와 API(3.5.9)의 취약점 |
| 8.5.2 API 보안 | [Domain 5](domain-5-identity-and-access-management.md) 5.4 인가 메커니즘 | 객체·기능 수준 인가 결정의 모델과 집행 |
| 8.5.4 소프트웨어 정의 보안 | [Domain 4](domain-4-communication-and-network-security.md) 4.1 네트워크 아키텍처의 안전한 설계 원칙(Secure Design Principles in Network Architectures) | SDN(4.1.16)과 마이크로 세그멘테이션(4.1.11) |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 8.1 | 5 | 4 | 1 (8.1.5) | 0 |
| 8.2 | 9 | 9 | 0 | 0 |
| 8.3 | 2 | 2 | 0 | 0 |
| 8.4 | 5 | 5 | 0 | 0 |
| 8.5 | 4 | 4 | 0 | 0 |
| 합계 | 25 | 24 | 1 | 0 |

8.1.5는 이 페이지에서 설명하고 역할 구분만 관련 문서로 연결한다. 8.1.2의 CMM·CMMI와 8.2.4의 IDE 확장 기능 관리는 다루는 지식베이스 문서가 없어 이 페이지에서 설명하고, 두 세부 목표의 나머지 내용(SSDF·SAMM·BSIMM, IDE 검사 도구)은 관련 문서로 연결해 문서 연결로 센다. 8.4.5의 서비스 유형별 책임 경계는 [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Secure Development](../../security-fundamentals/secure-development/README.md), [Secure Development in Practice](../../security-fundamentals/secure-development/secure-development-in-practice.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
