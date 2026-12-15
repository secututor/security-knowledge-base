# Domain 6. Security Assessment and Testing

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물

ISC2 CISSP 시험 Domain 6의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 12%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **보안 통제(Security Control)가 설계대로 구현되어 실제로 작동하는지를 누가, 어떤 방법과 증거로 확인하고, 그 결과를 어떻게 시정과 보고로 잇는가**를 다룬다. 다른 도메인이 만든 통제(접근 통제(Access Control)·로깅·백업·개발 보안)가 이 도메인에서 시험과 감사의 대상이 된다.
지식베이스에서는 [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)이 평가·감사의 종류와 증거, 시정을, [Security Testing](../../security-fundamentals/secure-development/security-testing.md)이 소프트웨어 보안 테스트 방법을, [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)와 [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md)이 운영 환경의 취약점 진단과 공격 재현을 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["6.1 전략<br>누가·어디서·얼마나"] --> T["6.2 통제 시험<br>기술적 확인"]
    S --> D["6.3 프로세스 데이터<br>운영 기록 수집"]
    S --> A["6.5 감사<br>기준 대비 독립 확인"]
    D --> A
    T --> R["6.4 분석·보고<br>시정·예외·공개"]
    D --> R
    R --> S
```

6.1에서 평가·시험·감사를 누가(조직 안, 조직 밖, 조직에서 독립된 제3자), 어디에서(온프레미스·클라우드·하이브리드), 어떤 깊이로 할지 정한다. 그 전략에 따라 6.2는 취약점 진단·침투 시험(Penetration Testing)·로그 검토 같은 기술적 시험으로 통제를 직접 확인하고, 6.3은 계정 관리·백업·교육·재해 복구(DR:Disaster Recovery) 같은 프로세스가 평소에 남기는 기록을 모은다. 6.5의 감사는 기준에 비추어 이를 독립적으로 확인하며, 6.3의 기록이 감사 증거(Audit Evidence)가 된다. 6.4는 시험 결과를 판정해 시정·예외·공개로 처리하고 보고하며, 그 결과가 다음 전략에 반영된다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 6.1 Design and validate assessment, test, and audit strategies

평가·시험·감사를 언제, 누가, 어떤 범위와 깊이로 할지 정하고, 그 전략이 확인하려는 목적에 맞는지 검증하는 목표다. 통제 평가 방법으로 *NIST SP 800-53A Rev. 5*는 검토(Examine)·면담(Interview)·시험(Test)을 정의하며, 평가자는 통제의 성격·평가 목적·위험에 따라 이를 선택하거나 조합한다. 한 방법만 쓰면 문서와 실제 운영, 결과 중 일부를 놓치기 쉽다. 수행 주체가 조직 안인지 밖인지에 따라 독립성(Independence)과 결과의 쓰임이 달라지고, 대상이 있는 위치에 따라 시험 권한과 방법이 달라진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 6.1.1 Internal (e.g., within organization control) | 조직이 자기 인력으로 수행하는 평가·시험이다. 업무 부서의 자체 점검(1선), 위험·컴플라이언스 기능의 모니터링(2선), 경영진의 관리 책임에서 독립된 내부 감사(Internal Audit, 3선)는 독립성 수준이 다르므로, 통제를 운영하는 사람이 자기 통제를 평가하지 않도록 역할을 나눈다 | [Compliance & Audit 2.3 독립성과 세 개의 선(Three Lines Model)](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#23-독립성과-세-개의-선), [3.2 통제 평가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#32-통제-평가) |
| 6.1.2 External (e.g., outside organization control) | 조직 밖의 주체가 조직을 평가하는 경우다. 고객이 계약상 감사 권리로 하는 평가, 규제기관의 검사가 있으며, 인증기관(Certification Body)·독립 감사인의 심사처럼 평가자의 독립성이 핵심이면 6.1.3의 제3자 평가로 본다. 범위·일정·증거 제출 방식은 평가 주체의 기준과 계약을 따른다 | [Compliance & Audit 3.1 감사의 종류](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#31-감사의-종류), [Personnel & Third-Party Security 3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항) |
| 6.1.3 Third-party (e.g., outside of enterprise control) | Outline의 예시는 "outside of enterprise control"이다. 이 맵에서는 두 개념을 나눠 본다: 제3자 평가(Third-party Assessment)는 조직에서 독립된 평가자가 수행해 객관성을 확보하는 평가이고, 조직이 통제하지 못하는 외부 공급자·서비스에 대한 평가는 제3자 위험 관리(Third-Party Risk Management) 활동이다. 둘이 겹치는 경우와 공급자 등급별로 증거를 조합하는 방법은 관련 문서에 있다 | [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기), [5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법) |
| 6.1.4 Location (e.g., on-premise, cloud, hybrid) | 온프레미스는 조직이 시험 범위와 방법을 직접 정할 수 있다. 클라우드는 책임 분담에 따라 사업자 통제는 사업자의 인증서·보증(Assurance) 보고서로 확인하고, 고객이 맡은 계정·권한·데이터·서비스 설정은 고객이 직접 시험하고 증명한다. 사업자가 소유한 자원을 시험하려면 사업자의 정책과 계약이 허용하는 범위를 먼저 확인한다. 하이브리드는 두 방식을 함께 쓰고, 둘을 잇는 연결과 신원(Identity) 연동을 범위에서 빠뜨리지 않는다 | [Governance, Risk & Compliance in Practice 3.2 Cloud](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md#32-cloud), [Compliance & Audit 3.8 어디에 쓰이는가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#38-어디에-쓰이는가), [Cloud Posture & Compliance](../../cloud-security/posture-compliance/README.md) |

### 6.2 Conduct security controls testing

통제가 실제로 공격을 막고, 기록을 남기고, 이상을 탐지하는지 기술적으로 확인하는 목표다. 방법마다 보는 대상이 달라 한 가지로 모든 결함을 찾을 수 없으므로 여러 방법을 조합한다. 공격 형태의 시험은 서면 승인과 교전 규칙(RoE:Rules of Engagement)을 먼저 정하고, "발견 0건"을 안전으로 해석하지 않도록 시험 범위와 커버리지를 함께 기록한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 6.2.1 Vulnerability assessment | 알려진 취약점(Vulnerability)과 잘못된 설정을 넓게 찾아 목록화한다. 비인증 스캔(Unauthenticated Scan)은 외부에서 보이는 노출을, 인증 스캔(Authenticated (Credentialed) Scan)과 에이전트는 설치된 패키지와 설정을 본다. 버전 문자열만 보는 판정은 이미 고친 취약점을 남아 있다고 보고하는 오탐(False Positive)을 낳을 수 있어, 오탐 판정에는 근거를 남긴다. 자체 개발 애플리케이션의 결함은 보안 테스트로 찾는다 | [Vulnerability & Patch Management 3.2 식별](../../security-fundamentals/security-operations/vulnerability-patch-management.md#32-식별), [Threat Hunting & Adversary Emulation 3.4 공격 재현 활동의 구분](../../security-fundamentals/security-operations/threat-hunting-emulation.md#34-공격-재현-활동의-구분) |
| 6.2.2 Penetration testing (e.g., red, blue, and/or purple team exercises) | 사람이 공격자 관점에서 결함을 이어 실제 침투 가능성과 영향을 증명한다. 레드팀(Red Team)은 조직 전체의 탐지·대응 능력을 현실적으로 시험하는 공격 측, 블루팀(Blue Team)은 방어 측이며, 퍼플팀(Purple Team)은 두 팀이 협업해 공격 기법에 대한 탐지·대응을 검증하고 개선하는 활동이나 운영 방식으로, 실시간 협업·사후 공동 분석·탐지 규칙(Detection Rule) 조정처럼 형태가 다양하다. 시작 전에 승인권자, 범위·제외 대상, 허용 기법, 중단 조건을 문서로 합의한다 | [Security Testing 3.6 침투 테스트와 수동 리뷰](../../security-fundamentals/secure-development/security-testing.md#36-침투-테스트와-수동-리뷰), [Threat Hunting & Adversary Emulation 3.4 공격 재현 활동의 구분](../../security-fundamentals/security-operations/threat-hunting-emulation.md#34-공격-재현-활동의-구분), [3.5 퍼플팀과 탐지 검증](../../security-fundamentals/security-operations/threat-hunting-emulation.md#35-퍼플팀과-탐지-검증), [3.6 교전 규칙과 안전](../../security-fundamentals/security-operations/threat-hunting-emulation.md#36-교전-규칙과-안전) |
| 6.2.3 Log reviews | 로그에서 의심 행위를 찾는 동시에, 로그 자체가 정책대로 남고 있는지(중요 시스템의 수집 누락, 수집 중단, 시간 동기화, 기록 금지 데이터 포함)를 확인한다. 양이 많아 수동 검토만으로는 한계가 있으므로 여러 이벤트를 묶는 상관분석(Correlation) 규칙과 함께 쓴다 | [Security Logging 2.3 로그 관리 정책](../../security-fundamentals/security-operations/security-logging.md#23-로그-관리-정책), [4. 보안 관점](../../security-fundamentals/security-operations/security-logging.md#4-보안-관점-security-relevance), [SIEM & Security Data Pipeline 3.6 상관분석](../../security-fundamentals/security-operations/siem-data-pipeline.md#36-상관분석) |
| 6.2.4 Synthetic transactions/benchmarks | 합성 트랜잭션(Synthetic Transaction)은 미리 만든 스크립트가 실제 사용자 대신 요청을 보내, 기능과 응답 시간, 가용성(Availability)을 정해진 주기로 확인하는 방법이다. 실제 사용자 트래픽을 관찰하는 방식과 달리 사용자가 없는 시간에도 이상을 찾지만, 정해진 경로만 확인하므로 위치·네트워크·기기·사용 방식이 다른 실제 사용자 경험 전체를 대표하지는 않는다. 벤치마크(Benchmark)는 측정 결과를 기준과 비교하는 일로, 보안에서는 제품·플랫폼별 공개 설정 기준이나 조직의 기준 구성(Baseline Configuration)과 실제 설정을 대조하는 데 많이 쓴다 | 이 페이지에서 설명. 설정 기준: [Security Policy Framework 5.2 기준선의 출처](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md#52-기준선의-출처) |
| 6.2.5 Code review and testing | 사람의 코드 리뷰는 신뢰 경계(Trust Boundary), 위험한 호출, 인증·인가(Authorization)를 바꾸는 변경을 집중해서 본다. 자동 테스트는 SAST(Static Application Security Testing)·DAST(Dynamic Application Security Testing)·IAST(Interactive Application Security Testing)·SCA(Software Composition Analysis)·Fuzzing을 조합하고, 빠른 검사는 커밋 단계에, 느리고 깊은 검사는 정기 실행에 배치한다 | [Secure Coding 3.8 코드 리뷰](../../security-fundamentals/secure-development/secure-coding.md#38-코드-리뷰), [Security Testing 2.1 왜 여러 방법을 조합하는가](../../security-fundamentals/secure-development/security-testing.md#21-왜-여러-방법을-조합하는가), [3.7 파이프라인 배치](../../security-fundamentals/secure-development/security-testing.md#37-파이프라인-배치) |
| 6.2.6 Misuse case testing | 오용 사례(Misuse Case)는 "공격자가 이 기능으로 무엇을 하려 하는가"를 사용 사례(Use Case) 형식으로 적은 것이며, 그 완화 요구사항을 부정 테스트(Negative Test)로 바꿔 확인한다. 업무 흐름 우회(Business Logic Bypass), 금액·수량 변조, 경쟁 조건(Race Condition)처럼 자동 스캐너가 놓치기 쉬운 결함을 찾는 데 쓴다 | [Security Requirements 3.3 오용 사례](../../security-fundamentals/secure-development/security-requirements.md#33-오용-사례), [Business Logic & Automated Threats 5.3 시험](../../security-fundamentals/web-app-security/business-logic-automated-threats.md#53-시험) |
| 6.2.7 Coverage analysis | 시험이 대상의 얼마만큼을 실제로 건드렸는지 측정한다. 실행된 코드 경로, 요구사항(요구사항마다 검증 방법이 있는가), 공격 기법(탐지 규칙이 공격 재현으로 검증되었는가) 같은 축이 있다. IAST는 실행된 경로의 데이터 흐름을 분석하므로 테스트가 닿지 않은 경로의 결함은 찾기 어렵고, Fuzzing은 다양한 입력을 생성하며 커버리지 기반 방식(Coverage-guided Fuzzing)으로 경로를 넓힐 수 있지만 한 번도 실행되지 않은 경로를 직접 검증하지는 못한다. 커버리지 밖은 시험되지 않은 것이지 안전한 것이 아니다 | [Security Testing 3.3 IAST](../../security-fundamentals/secure-development/security-testing.md#33-iast), [3.5 Fuzzing](../../security-fundamentals/secure-development/security-testing.md#35-fuzzing), [Security Requirements 3.6 요구사항과 테스트 연결](../../security-fundamentals/secure-development/security-requirements.md#36-요구사항과-테스트-연결), [Threat Detection 3.3 탐지 커버리지](../../security-fundamentals/security-operations/threat-detection.md#33-탐지-커버리지) |
| 6.2.8 Interface testing (e.g., user interface, network interface, application programming interface (API)) | 사용자 인터페이스(UI:User Interface), 네트워크 인터페이스, API(Application Programming Interface)처럼 사용자나 구성요소가 시스템과 만나는 지점을 시험한다. API는 명세의 모든 엔드포인트를 역할별로 호출하고 다른 계정의 객체 ID로 접근해 보며, 화면은 로그인한 상태의 DAST로, 네트워크 인터페이스는 노출된 포트·서비스 스캔과 구성 관리(Configuration Management)에 따른 변경 전후의 연결 검증으로 확인한다 | [API Security 5.3 시험](../../security-fundamentals/web-app-security/api-security.md#53-시험), [Security Testing 3.2 DAST](../../security-fundamentals/secure-development/security-testing.md#32-dast), [Network Monitoring & Operations 3.9 구성 관리와 변경 검증](../../security-fundamentals/network-security/network-monitoring-operations.md#39-구성-관리와-변경-검증), [Vulnerability & Patch Management 3.2 식별](../../security-fundamentals/security-operations/vulnerability-patch-management.md#32-식별) |
| 6.2.9 Breach attack simulations | BAS(Breach and Attack Simulation)는 자동화 도구로 공격 기법을 반복 실행해, 통제가 그 기법을 막고 탐지하는지 지속적으로 점검한다. 로그 원천(Log Source)이나 탐지 규칙 변경으로 조용히 무력화된 통제를 일찍 찾을 수 있지만, 사람이 결함을 이어 가는 침투 시험과 레드팀을 완전히 대체하지는 않는다 | [Threat Hunting & Adversary Emulation 3.4 공격 재현 활동의 구분](../../security-fundamentals/security-operations/threat-hunting-emulation.md#34-공격-재현-활동의-구분), [3.5 퍼플팀과 탐지 검증](../../security-fundamentals/security-operations/threat-hunting-emulation.md#35-퍼플팀과-탐지-검증) |
| 6.2.10 Compliance checks | 통제가 정책·기준선(Baseline)·외부 요구에 맞는 상태로 켜져 있는지 확인한다. 설정 점검, 패치·암호화·다중 인증(MFA:Multi-Factor Authentication) 적용률 수집, 코드화된 정책 평가(Policy as Code Evaluation) 같은 자동 점검은 기술 통제만 볼 수 있고 규칙이 틀리면 결과도 틀리므로, 점검 범위와 규칙 자체를 정기적으로 검토한다 | [Compliance & Audit 3.5 지속적 모니터링](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#35-지속적-모니터링), [Defense in Depth 5.4 통제 검증](../../security-fundamentals/security-architecture/defense-in-depth.md#54-통제-검증) |

### 6.3 Collect security process data (e.g., technical and administrative)

시험 한 번의 결과가 아니라, 보안 프로세스가 평소에 돌아가며 남기는 기술적·관리적 기록을 모아 통제 효과의 근거로 쓰는 목표다. 이 데이터는 감사 증거와 경영진 보고의 재료가 되므로, 운영 중 자동으로 남는 기록을 우선하고 모집단(Population)의 완전성(Completeness)과 기록 시점을 확인한다. 심사 직전에 만든 기록은 평가 기간 동안의 운영을 증명하지 못한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 6.3.1 Account management | 입사·이동·퇴사(JML:Joiner-Mover-Leaver)에 따른 계정 생성·변경·비활성화 기록, 정기 권한 검토(Access Review) 결과, 특권 계정 목록이 대표적인 데이터다. 퇴사자 계정 회수를 확인할 때는 피평가자가 준 목록을 그대로 쓰지 않고 인사 시스템 같은 원천과 대사한 모집단에서 표본을 뽑는다 | [Least Privilege 3.1 계정 수명주기 — 입사·이동·퇴사](../../security-fundamentals/access-control/least-privilege.md#31-계정-수명주기--입사이동퇴사), [3.3 권한 검토와 회수](../../security-fundamentals/access-control/least-privilege.md#33-권한-검토와-회수), [Compliance & Audit 3.4 감사 증거](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#34-감사-증거) |
| 6.3.2 Management review and approval | 경영진이 감사 결과·시정 상태·위험 상태를 정기적으로 검토하고 자원 배정이나 위험 수용(Risk Acceptance) 같은 결정을 내린 기록이다. 승인 기록에는 잔여 위험(Residual Risk) 평가, 위임 체계(Delegation of Authority)에 맞는 승인자, 근거와 재검토 시점이 있어야 한다 | [Compliance & Audit 3.7 보고](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#37-보고), [Risk Treatment 3.4 잔여 위험과 수용 승인](../../security-fundamentals/threat-modeling/risk-treatment.md#34-잔여-위험과-수용-승인) |
| 6.3.3 Key performance and risk indicators | 핵심 성과 지표(KPI:Key Performance Indicator)는 프로세스가 목표만큼 수행되는지(예: 고위험 취약점 조치 기한 준수율)를, 핵심 위험 지표(KRI:Key Risk Indicator)는 위험이 커지고 있다는 앞선 신호(예: MFA 미적용 계정 비율, 만료된 예외 건수)를 보여 준다. 지표마다 측정 대상, 시작·종료 시점, 임계값과 넘었을 때의 행동을 정한다 | [Risk Treatment 5.4 핵심 위험 지표](../../security-fundamentals/threat-modeling/risk-treatment.md#54-핵심-위험-지표), [Security Operations Fundamentals 3.6 운영 지표의 개념](../../security-fundamentals/security-operations/security-operations-fundamentals.md#36-운영-지표의-개념), [Risk Management Program 3.5 위험 보고](../../security-fundamentals/governance-risk-compliance/risk-management-program.md#35-위험-보고) |
| 6.3.4 Backup verification data | 백업 작업이 성공했다는 기록만으로는 부족하고, 실제 복원 시험(Restore Test) 결과와 복원에 걸린 시간을 RTO(Recovery Time Objective)와 비교한 기록이 핵심 증거다. 백업 삭제, 보존 정책 변경, 백업 작업 중단 같은 이벤트 기록도 함께 본다 | [Resilience & Recovery 3.2 백업과 격리](../../security-fundamentals/security-architecture/resilience-recovery.md#32-백업과-격리), [3.6 복원력 시험](../../security-fundamentals/security-architecture/resilience-recovery.md#36-복원력-시험) |
| 6.3.5 Training and awareness | 이수율·참석률은 교육이 전달되었다는 사실만 보여 주므로, 사전·사후 평가 점수, 모의 피싱(Phishing Simulation) 신고율·클릭률·신고까지 걸린 시간 같은 행동 지표, 사람 요인 사고 같은 결과 지표를 함께 모은다 | [Security Awareness & Training 3.7 효과 측정](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#37-효과-측정) |
| 6.3.6 Disaster recovery (DR) and Business Continuity (BC) | 재해 복구(DR)와 업무 연속성(BC:Business Continuity) 시험·훈련의 결과 보고서, 측정한 실제 복구 시간·데이터 손실과 목표(RTO, RPO:Recovery Point Objective)의 차이, 개선 조치의 담당자·기한·완료 상태가 프로세스 데이터다 | [BC & DR Testing & Exercises 3.5 결과 평가와 보고](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#35-결과-평가와-보고), [Business Continuity in Practice 3.6 점검 절차](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#36-점검-절차) |

### 6.4 Analyze test output and generate report

도구와 시험의 결과를 그대로 넘기지 않고, 중복 제거(Deduplication)와 판정(실제 결함인가)을 거쳐 위험으로 우선순위를 매긴 뒤, 받는 사람에 맞게 보고하는 목표다. 보고서에는 범위와 제외 대상, 사용한 접근 방식, 발견 사항별 재현 절차·영향·위험 등급·권고와 재검사(Retest) 결과를 남긴다. 경영진에게는 결론과 필요한 결정을 먼저 쓴다.

관련 문서: [Security Testing 3.8 결과 분류와 수정 흐름](../../security-fundamentals/secure-development/security-testing.md#38-결과-분류와-수정-흐름), [5.4 침투 테스트 기준](../../security-fundamentals/secure-development/security-testing.md#54-침투-테스트-기준), [Compliance & Audit 3.7 보고](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#37-보고)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 6.4.1 Remediation | 발견 사항마다 담당자와 기한을 정해 고치고, 같은 방법으로 재검사한 뒤 종료한다. 드러난 문제를 고치는 즉시 조치와 원인을 없애는 재발 방지 조치를 구분하고, 패치 배포 도구의 "성공" 표시만 믿지 않고 실제 적용 여부를 확인한다 | [Security Testing 3.8 결과 분류와 수정 흐름](../../security-fundamentals/secure-development/security-testing.md#38-결과-분류와-수정-흐름), [Compliance & Audit 3.6 발견사항과 시정](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#36-발견사항과-시정), [Vulnerability & Patch Management 3.6 검증](../../security-fundamentals/security-operations/vulnerability-patch-management.md#36-검증) |
| 6.4.2 Exception handling | 기한 안에 고칠 수 없는 발견 사항은 대상, 사유, 보완 통제(Compensating Control), 승인자, 만료일을 적은 기록된 예외로 다룬다. 만료일 없는 예외는 영구 허용과 같고, 사유 없는 경고 억제(Suppress)는 미탐(False Negative)과 같다. 예외가 계속 늘고 연장만 반복되면 처리 역량이나 우선순위 설정에 문제가 있다는 신호로 본다 | [Vulnerability & Patch Management 3.5 예외와 위험 수용](../../security-fundamentals/security-operations/vulnerability-patch-management.md#35-예외와-위험-수용), [Security Testing 3.8 결과 분류와 수정 흐름](../../security-fundamentals/secure-development/security-testing.md#38-결과-분류와-수정-흐름), [Risk Treatment 3.5 예외 관리](../../security-fundamentals/threat-modeling/risk-treatment.md#35-예외-관리) |
| 6.4.3 Ethical disclosure | 시험 중 다른 조직의 제품이나 서비스에서 취약점을 발견하면, 공급자와 협력해 수정·완화를 준비하고 공개 시점과 내용을 조율하는 조율된 취약점 공개(CVD:Coordinated Vulnerability Disclosure)를 따른다. 공급자의 공개 정책과 접수 창구를 쓰고, 연락이 닿지 않으면 조정 기관(Coordinator)을 거친다. 선의의 연구(Good-faith Security Research)를 보호하겠다는 약속도 그 조직이 통제하지 않는 제3자 시스템까지 허락하지는 않는다 | [Vulnerability Response 3.1 접수와 조율된 공개](../../security-fundamentals/secure-development/vulnerability-response.md#31-접수와-조율된-공개) |

### 6.5 Conduct or facilitate security audits

정해진 기준에 비추어 독립적으로 확인하는 감사(Audit)를 직접 수행하거나, 외부 감사(External Audit)가 원활히 진행되도록 범위·증거·담당자를 준비하는 목표다. 감사는 개별 통제 평가보다 넓게 관리체계(Management System)와 통제가 기준을 따르고 효과적인지 본다. 감사의 가치는 독립성에서 나오며, 발견사항이 원인 분석·시정·경영진 보고로 이어져야 의미가 있다.

관련 문서: [Compliance & Audit 3.4 감사 증거](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#34-감사-증거), [3.6 발견사항과 시정](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#36-발견사항과-시정)

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 6.5.1 Internal (e.g., within organization control) | 조직이 자기 자신을 감사하는 1자 감사(First-party Audit)다. 내부 감사(Internal Audit)는 감사 대상 업무에서 독립된 인력이 계획된 주기와 범위로 수행하고, 결과를 경영진 검토와 외부 심사 준비에 쓴다 | [Compliance & Audit 3.1 감사의 종류](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#31-감사의-종류), [2.3 독립성과 세 개의 선](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#23-독립성과-세-개의-선) |
| 6.5.2 External (e.g., outside organization control) | 고객 같은 이해관계자가 계약상 감사 권리로 조직을 감사하는 2자 감사(Second-party Audit)가 대표적이다. "외부 감사(External Audit)"라는 말은 2자와 3자 감사를 함께 가리키거나 회계 감사를 뜻하기도 해 문맥으로 구분한다 | [Compliance & Audit 3.1 감사의 종류](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#31-감사의-종류), [Personnel & Third-Party Security 3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항) |
| 6.5.3 Third-party (e.g., outside of enterprise control) | 독립된 외부 조직이 수행하는 3자 감사(Third-party Audit)로, 인증 심사(Certification Audit)와 보증 업무(Assurance Engagement)가 있다. 인증은 기준 적합성(Conformity)을 확인해 인증서를 발행하고, SOC(System and Organization Controls) 2 같은 보증 보고서(Assurance Report)는 독립 감사인의 의견을 담는다. SOC 2 Type 1은 특정 시점의 통제 설계·구현을, Type 2는 일정 기간의 운영 효과(Operating Effectiveness)를 보며 통제 시험 내용과 예외까지 담는다. 어느 쪽도 범위 밖은 말하지 않으므로 범위·기간·예외·고객 책임 통제(Complementary User Entity Controls)를 읽는다 | [Compliance & Audit 3.3 인증과 보증 — 무엇이 다른가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#33-인증과-보증--무엇이-다른가), [Personnel & Third-Party Security 5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법) |
| 6.5.4 Location (e.g., on-premises, cloud, hybrid) | 클라우드에서는 사업자의 인증서·보증 보고서로 사업자 통제를 확인하고, 고객이 맡은 계정·권한·데이터·서비스 설정은 고객이 직접 운영하고 증명한다. 사업자 보고서는 고객의 실제 설정을 대신 보증하지 않는다. 하이브리드는 온프레미스 감사 증거와 사업자 보고서를 함께 쓰고, 둘 사이의 연결과 신원 연동 통제를 범위에 넣는다 | [Governance, Risk & Compliance in Practice 3.2 Cloud](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md#32-cloud), [Cloud Posture & Compliance](../../cloud-security/posture-compliance/README.md) |

## 3. 다른 도메인과의 연결

세부 번호(예: 6.2.4, 6.3.1)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 6.1 전략 | [Domain 1](domain-1-security-and-risk-management.md) 1.9 위험 관리(Risk Management) | 평가의 깊이·범위·주기를 위험과 보증 요구에 맞춰 정한다 |
| 6.1.3·6.5.3 제3자 | [Domain 1](domain-1-security-and-risk-management.md) 1.11 공급망 위험 관리(SCRM:Supply Chain Risk Management) | 외부 공급자·서비스의 평가와 모니터링은 공급망 위험의 완화 수단이며, 독립된 제3자의 평가 보고서가 그 증거로 쓰인다 |
| 6.1.4·6.5.4 위치 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.5 아키텍처 취약점 평가(Vulnerabilities of Security Architectures) | 클라우드 기반 시스템의 서비스 모델별 책임 경계 |
| 6.2.1 취약점 진단 | [Domain 7](domain-7-security-operations.md) 7.8 패치·취약점 관리(Vulnerability Management) | 진단 결과가 우선순위·조치·검증 순환의 입력이 된다 |
| 6.2.2·6.2.9 침투 시험·BAS | [Domain 7](domain-7-security-operations.md) 7.7 탐지·예방 수단 운영(Operate and Maintain Detection and Preventative Measures) | 공격 재현 결과로 탐지 규칙과 예방 통제를 고친다 |
| 6.2.3 로그 검토 | [Domain 7](domain-7-security-operations.md) 7.2 로깅·모니터링 | 로그 수집·보존·검토 활동 |
| 6.2.5·6.2.6 코드 리뷰·오용 사례 | [Domain 8](domain-8-software-development-security.md) 8.3 소프트웨어 보안 효과 평가(Effectiveness of Software Security), 8.5 보안 코딩 기준(Secure Coding Guidelines and Standards) | 개발 단계의 보안 시험과 코딩 기준 |
| 6.2.8 인터페이스 시험 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.5 아키텍처 취약점 평가 | 마이크로서비스의 API 같은 구성요소 접점의 취약점 |
| 6.2.10 준수 점검 | [Domain 7](domain-7-security-operations.md) 7.3 구성 관리(Configuration Management) | 기준 구성과 실제 설정의 차이 |
| 6.3.1 계정 관리 | [Domain 5](domain-5-identity-and-access-management.md) 5.5 신원·접근 수명주기(Identity and Access Provisioning Lifecycle) | 계정 부여·검토·회수 기록이 통제 평가의 근거가 된다 |
| 6.3.2·6.3.3 경영진 검토·지표 | [Domain 1](domain-1-security-and-risk-management.md) 1.3 보안 거버넌스(Security Governance) | 경영진 보고와 의사결정 |
| 6.3.4·6.3.6 백업·DR·BC | [Domain 7](domain-7-security-operations.md) 7.10 복구 전략(Recovery Strategy), 7.12 DRP(Disaster Recovery Plan) 시험, 7.13 BC 계획·훈련(BC Planning and Exercises) | 복원·전환 시험과 훈련 결과 |
| 6.3.5 교육·인식 | [Domain 1](domain-1-security-and-risk-management.md) 1.12 보안 인식·교육 프로그램(Security Awareness, Education, and Training Program) | 교육 효과 측정 |
| 6.4.2 예외 처리 | [Domain 1](domain-1-security-and-risk-management.md) 1.9 위험 관리 | 예외는 기한이 있는 위험 수용 결정이다 |
| 6.4.3 윤리적 공개 | [Domain 1](domain-1-security-and-risk-management.md) 1.1 직업 윤리(Professional Ethics) | 발견한 취약점의 책임 있는 처리 |
| 6.5 감사 | [Domain 1](domain-1-security-and-risk-management.md) 1.4 법·규제·컴플라이언스 | 감사 기준이 되는 의무의 출처 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 6.1 | 4 | 4 | 0 | 0 |
| 6.2 | 10 | 9 | 1 (6.2.4) | 0 |
| 6.3 | 6 | 6 | 0 | 0 |
| 6.4 | 3 | 3 | 0 | 0 |
| 6.5 | 4 | 4 | 0 | 0 |
| 합계 | 27 | 26 | 1 | 0 |

6.2.4의 합성 트랜잭션은 다루는 지식베이스 문서가 없어 이 페이지에서 설명한다. 클라우드 환경의 평가·감사(6.1.4, 6.5.4)는 [Cloud Assurance & Certifications](../../cloud-security/posture-compliance/cloud-assurance-certifications.md), [Cloud Audit](../../cloud-security/posture-compliance/cloud-audit.md), [Cloud Penetration Testing](../../cloud-security/assessment/cloud-penetration-testing.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md), [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Governance, Risk & Compliance in Practice](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
