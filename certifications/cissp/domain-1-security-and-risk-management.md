# Domain 1. Security and Risk Management

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회

ISC2 CISSP 시험 Domain 1의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 16%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **보안이 무엇을 위해 존재하고, 누가 결정하며, 어떤 위험을 얼마나 감수하고, 밖에서 무엇을 요구받는가**를 다룬다. 다른 도메인의 기술 통제가 놓일 방향과 기준을 정하는 영역이다.
지식베이스에서는 [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)가 거버넌스·법·사람을, [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)이 위협 모델링과 개별 위험의 평가·처리를 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    E["1.1 윤리<br>1.2 보안 개념"] --> G["1.3 거버넌스<br>방향·책임"]
    L["1.4 법·규제<br>1.5 조사"] --> P["1.6 정책 체계<br>기준"]
    G --> P
    G --> R["1.9 위험 관리<br>1.10 위협 모델링"]
    R --> S["1.11 공급망 위험"]
    P --> H["1.8 인적 보안<br>1.12 교육"]
    R --> B["1.7 업무 연속성"]
```

1.1의 윤리와 1.2의 보안 개념은 이 도메인 전체의 출발점이다. 1.3 거버넌스가 보안의 방향과 책임자를 정하고, 1.4의 법·규제·계약 의무와 1.5의 조사 요구가 외부에서 기준을 만든다. 두 흐름이 1.6의 정책·표준·절차·지침으로 합쳐진다.
거버넌스는 1.9에서 위험을 얼마나 감수할지 정하고, 1.10 위협 모델링이 구체적인 위협을 찾는다. 위험 관리는 외부 공급자(1.11)와 업무 연속성(BC:Business Continuity, 1.7)으로 넓어지고, 정책은 사람을 다루는 1.8 인적 보안(Personnel Security)과 1.12 교육으로 구체화된다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 1.1 Understand, adhere to, and promote professional ethics

보안 전문가는 시스템과 정보에 넓은 접근 권한을 가지므로, 그 권한을 어떻게 쓰는지가 신뢰의 근거가 된다. 이 목표는 자격 보유자가 따라야 하는 윤리 강령과 소속 조직의 윤리 규범을 이해하고 실천하는 것이다. 두 세부 목표의 설명은 이 페이지에 직접 쓰고, 조직 윤리 규범(Organizational Code of Ethics)이 정책 체계·고용 계약과 이어지는 부분만 지식베이스 문서로 연결한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.1.1 ISC2 Code of Professional Ethics | ISC2 자격 보유자가 지켜야 하는 강령. 서문과 네 개의 원칙(Canon)으로 이루어지며, 원칙은 사회·공익·공공의 신뢰와 기반 시설 보호, 명예롭고 정직하며 공정하고 책임 있으며 합법적인 행동, 서비스를 맡긴 위임자(Principal — 고객·고용주·의뢰인 등)에 대한 성실하고 유능한 서비스, 전문가 집단의 발전과 보호를 다룬다 | 이 페이지에서 설명 |
| 1.1.2 Organizational code of ethics | 조직 구성원에게 요구되는 윤리적 행동 기준. 이해 상충, 조직 정보·자산의 사적 이용, 부정행위 신고 경로 등을 정할 수 있으며 구성은 조직의 법적 환경·규모·정책 체계에 따라 다르다. 일반적으로 정책 체계에 따라 승인·배포되고 구성원의 확인(Acknowledgement)을 거치며, 위반 시 조사·징계 절차와 이어질 수 있다 | 이 페이지에서 설명, [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md), [Personnel & Third-Party Security 3.2 고용 계약과 정책 동의](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#32-고용-계약과-정책-동의) |

- 강령의 원문과 위반 신고 절차는 ISC2 공식 자료에서 확인한다. 위 설명은 원칙의 주제를 요약한 것이다.

### 1.2 Understand and apply security concepts

보안이 지키려는 속성을 정의하는 목표다. 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability)에 진위성(Authenticity)과 부인방지(Nonrepudiation)를 더해 다섯 속성으로 본다. 속성마다 필요한 통제가 다를 수 있고, 한 통제가 여러 속성을 지원하기도 한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.2.1 Confidentiality, integrity, and availability, authenticity, and nonrepudiation (5 Pillars of Information Security) | 기밀성은 허가된 주체만 정보를 보게, 무결성은 정보가 허가 없이 바뀌지 않게, 가용성은 필요할 때 쓸 수 있게 한다. 진위성은 정보나 주체가 주장대로 진짜임을, 부인방지는 행위자가 나중에 행위를 부인할 수 없음을 보장한다. 암호는 기밀성(암호화), 무결성·진위성(MAC:Message Authentication Code·디지털 서명), 부인방지(디지털 서명과 신뢰할 수 있는 키·증거 관리)에 쓰이고, 가용성은 암호만으로 보장되지 않는다. MAC은 송신자와 수신자가 비밀키를 공유해 수신자도 같은 값을 만들 수 있으므로, 제3자에 대한 부인방지를 제공하지 않는다. 디지털 서명은 개인키의 적절한 통제, 신뢰할 수 있는 인증서·공개키 검증, 검증 기록, 필요하면 신뢰할 수 있는 타임스탬프가 있을 때 부인방지의 근거가 될 수 있으며, 실제 부인방지는 키 관리(Key Management)·인증 절차·증거 보존(Evidence Preservation)과 적용 법률에 달려 있다 | [Cryptography Overview](../../security-fundamentals/cryptography/cryptography-overview.md), [Digital Signature](../../security-fundamentals/cryptography/digital-signature.md) |

### 1.3 Evaluate and apply security governance principles

보안이 조직의 목표에 봉사하도록 방향을 정하고 책임을 나누는 목표다. 누가 결정하고, 어떤 틀로 통제하며, 합리적인 주의를 기울였는지를 다룬다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.3.1 Alignment of the security function to business strategy, goals, mission, and objectives | 보안 목표를 보안팀이 혼자 정하지 않고 조직의 사명·전략·이해관계자 요구에서 끌어낸다 | [Security Governance Fundamentals 3.1 사업 목표와의 정렬](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md#31-사업-목표와의-정렬) |
| 1.3.2 Organizational processes (e.g., acquisitions, divestitures, governance committees) | 인수·합병·분할은 신뢰 관계(Trust Relationship)·계정·연결이 한꺼번에 바뀌는 시점이다. 보안 위원회는 보안 결정을 조직 전체의 결정으로 만든다 | [Security Governance Fundamentals 3.3 보안 위원회와 의사결정](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md#33-보안-위원회와-의사결정), [3.4 조직 변화와 보안](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md#34-조직-변화와-보안) |
| 1.3.3 Organizational roles and responsibilities | 이사회·경영진, CISO(Chief Information Security Officer), 위험·데이터·시스템 소유자, 관리 담당자(Custodian)의 책임과 위험 수용(Risk Acceptance) 권한을 나눈다 | [Security Governance Fundamentals 3.2 역할과 책임](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md#32-역할과-책임) |
| 1.3.4 Security control frameworks (e.g., International Organization for Standardization (ISO), National Institute of Standards and Technology (NIST), Control Objectives for Information and Related Technology (COBIT), Sherwood Applied Business Security Architecture (SABSA), Payment Card Industry (PCI), Federal Risk and Authorization Management Program (FedRAMP)) | 프레임워크는 목적이 다르다. *ISO/IEC 27001*은 정보보안 관리체계(ISMS:Information Security Management System) 요구사항, NIST CSF(Cybersecurity Framework)는 사이버보안 결과를 기능·범주·하위 범주(Functions, Categories, Subcategories)로 구조화한 프레임워크, *NIST SP 800-53*은 보안·개인정보 통제 카탈로그, COBIT은 기업 정보·기술의 거버넌스·관리 프레임워크, SABSA는 비즈니스 요구와 위험에서 출발하는 보안 아키텍처 방법론, *PCI DSS*(Payment Card Industry Data Security Standard)는 결제 카드 계정 데이터 보호를 위한 기술·운영 보안 요구사항(Security Requirements)이다. FedRAMP는 일반 보안 프레임워크라기보다, 미국 연방 기관이 쓰는 클라우드 서비스의 보안 평가·승인(Security Assessment and Authorization)·지속적 모니터링(Continuous Monitoring)을 표준화한 프로그램으로 *NIST SP 800-53* 기반 통제를 쓴다. FedRAMP의 클라우드 서비스 승인과 각 연방 기관의 시스템 사용 승인은 구분되며, 기관은 승인 자료를 재사용해도 자기 시스템의 위험을 따로 수용·승인한다 | [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), [Security Architecture Fundamentals 5.3 SABSA의 계층 구조](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#53-sabsa의-계층-구조), FedRAMP는 이 페이지에서 설명 |
| 1.3.5 Due care/due diligence | 조직이 보안에 합리적인 주의를 기울였는지를 따지는 개념이다. 자료마다 정의가 조금씩 다르며, 대체로 Due Diligence는 위험을 알기 위한 조사·검토, Due Care는 그에 맞는 보호 조치의 실행으로 설명된다 | [Security Governance Fundamentals 3.5 Due Care와 Due Diligence](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md#35-due-care와-due-diligence) |

### 1.4 Understand legal, regulatory, and compliance issues that pertain to information security in a holistic context

보안에 걸리는 외부 의무를 전체적으로 보는 목표다. 법은 국가마다 다르고 자주 바뀌므로, 각 의무가 **어느 나라의, 누구에게, 어떤 조건에서** 적용되는지를 구분해 본다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.4.1 Cybercrimes and data breaches | 정보 시스템을 대상으로 하거나 수단으로 쓰는 범죄와, 침해 사고 시 신고·통지 의무. 신고 대상·기준·기한은 법마다 달라 공통 규칙이 없다 | [Legal, Regulatory & Investigations 3.1 사이버 범죄와 침해 신고](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#31-사이버-범죄와-침해-신고) |
| 1.4.2 Licensing and Intellectual Property requirements | 저작권·특허·상표·영업비밀과 소프트웨어 라이선스 조건. 영업비밀은 비밀 관리(Secrets Management) 조치가 보호의 근거가 된다 | [Legal, Regulatory & Investigations 3.2 지식재산과 라이선스](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#32-지식재산과-라이선스) |
| 1.4.3 Import/export controls | 암호 제품·침입 도구 같은 이중 용도 품목(Dual-use Items)과 기술의 수출 통제. 기술 자료의 전자적 전송이나 외국인에 대한 기술 제공도 대상이 될 수 있다 | [Legal, Regulatory & Investigations 3.3 수출입 통제](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#33-수출입-통제) |
| 1.4.4 Transborder data flow | 데이터를 다른 나라에 저장·전송할 때 보내는 나라와 받는 나라의 법이 함께 걸린다. 데이터 현지화(Data Localization)와 정부 접근, 개인정보 국외 이전 요건을 함께 본다 | [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#34-국경-간-데이터-이전), [Privacy 3.5 국외 이전](../../security-fundamentals/governance-risk-compliance/privacy.md#35-국외-이전) |
| 1.4.5 Issues related to privacy (e.g., General Data Protection Regulation (GDPR), California Consumer Privacy Act, Personal Information Protection Law, Protection of Personal Information Act) | EU(European Union) GDPR, 미국 캘리포니아주 법, 중국 PIPL(Personal Information Protection Law), 남아공 POPIA(Protection of Personal Information Act)는 적용 범위·처리 주체 용어·정보 주체(Data Subject) 권리·이전 요건이 서로 다르다 | [Privacy 3.3 주요 법의 구조](../../security-fundamentals/governance-risk-compliance/privacy.md#33-주요-법의-구조) |
| 1.4.6 Contractual, legal, industry standards, and regulatory requirements | 법이 직접 요구하지 않아도 계약과 산업 표준이 보안 의무를 만든다. 산업 표준은 법령에 인용되면 법적 의무가, 계약에 편입되면 계약상 의무가 된다 | [Legal, Regulatory & Investigations 3.5 계약과 산업 표준 요구](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#35-계약과-산업-표준-요구) |

### 1.5 Understand requirements for investigation types (i.e., administrative, criminal, civil, regulatory, industry standards)

조사는 유형마다 **누가 조사하고, 무엇을 입증해야 하며, 결과가 무엇인지**가 다르다. 조직 내부(행정) 조사, 형사 수사, 민사 사실 조사, 규제기관 조사와, 이와 구분되는 산업 표준·인증 기준에 따른 평가가 있다. 처음부터 법적 증거로 쓸 수 있는 수준으로 증거를 다루면 조사 유형이 바뀌어도 대응할 수 있다.

관련 문서: [Legal, Regulatory & Investigations 3.6 조사의 유형](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#36-조사의-유형), [3.7 증거와 법적 보존](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#37-증거와-법적-보존), [Incident Response 3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존)

### 1.6 Develop, document, and implement security policy, standards, procedures, and guidelines

조직이 지키기로 약속한 것을 문서로 만드는 목표다. 정책은 방향과 원칙, 표준은 필수 요구, 절차는 단계별 수행 방법, 지침은 권고를 담는다. 계층 구성은 조직의 문서 체계에 따라 다르며, 승인·배포·예외·정기 검토의 수명주기로 관리하고 정책과 실제의 차이를 측정한다.

관련 문서: [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md)

### 1.7 Identify, analyze, assess, prioritize, and implement Business Continuity (BC) requirements

사고나 재해가 나도 핵심 업무를 이어 가기 위한 요구를 정하는 목표다. 어떤 업무가 얼마나 오래 멈춰도 되는지를 먼저 분석하고, 그 결과로 복구 목표와 우선순위를 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.7.1 Business impact analysis (BIA) | 업무 영향 분석(BIA:Business Impact Analysis)은 업무가 중단될 때의 영향을 분석해 핵심 업무, 허용 중단 시간(Maximum Tolerable Downtime), 복구 우선순위와 복구 목표를 정한다 | [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md) |
| 1.7.2 External dependencies | 공급자·클라우드·통신·전력처럼 조직 밖에 있는 의존 대상. 여러 핵심 업무가 한 공급자나 같은 하위 의존에 몰려 있는지(집중 위험(Concentration Risk))를 본다 | [Personnel & Third-Party Security 3.8 지속 모니터링과 종료](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#38-지속-모니터링과-종료), [Business Impact Analysis 3.6 외부 의존성과 집중 위험](../../security-fundamentals/business-continuity/business-impact-analysis.md#36-외부-의존성과-집중-위험) |

### 1.8 Contribute to and enforce personnel security policies and procedures

사람이 조직에 들어오고, 일하고, 자리를 옮기고, 떠나는 동안의 위험과, 외부 인력·공급자에게 일을 맡길 때의 위험을 다루는 목표다. 정당한 권한을 가진 사람의 부정 행위나 실수는 접근 통제(Access Control)만으로 막기 어려우므로, 들어오기 전(심사·계약), 있는 동안(권한 검토·교육), 떠날 때(회수·의무 고지)를 모두 관리한다. 업무를 외부에 맡겨도 맡긴 조직의 위험 관리·감독 책임은 남는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.8.1 Candidate screening and hiring | 직무가 다루는 정보와 권한의 민감도에 비례해 심사 수준을 정한다. 법이 허용하는 범위에서만 조회한다 | [Personnel & Third-Party Security 3.1 직무 위험 지정과 채용 심사](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#31-직무-위험-지정과-채용-심사) |
| 1.8.2 Employment agreements and policy driven requirements | 고용 계약의 보안 조항, 비밀유지계약(Non-Disclosure Agreement), 허용 사용 정책(Acceptable Use Policy) 동의, 접근 전 확인, 공식 징계 절차 | [Personnel & Third-Party Security 3.2 고용 계약과 정책 동의](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#32-고용-계약과-정책-동의) |
| 1.8.3 Onboarding, transfers, and termination processes | 입사 때 교육과 최소 권한, 이동 때 기존 권한 재검토, 퇴사 때 계정 회수·자산 반납·퇴직 후 의무 고지. 인사 시스템과 계정 관리를 연동한다 | [Personnel & Third-Party Security 2.2 인적 보안의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#22-인적-보안의-수명주기), [3.4 이동과 퇴사](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#34-이동과-퇴사), [Least Privilege 3.1 계정 수명주기 — 입사·이동·퇴사](../../security-fundamentals/access-control/least-privilege.md#31-계정-수명주기--입사이동퇴사) |
| 1.8.4 Vendor, consultant, and contractor agreements and controls | 외주 인력은 계약 기간·업무 범위로 제한된 개인별 계정과 만료일, 인력 변동 통보 의무로 관리한다. 공급자 계약에는 보안 요구, 사고 통지, 감사 권리(Right to Audit), 재위탁, 종료 조항을 넣는다 | [Personnel & Third-Party Security 3.5 외주 인력과 컨설턴트](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#35-외주-인력과-컨설턴트), [3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항) |

### 1.9 Understand and apply risk management concepts

위험을 찾고, 분석·평가하고, 처리하고, 계속 지켜보는 목표다. 개별 위험을 다루는 방법과, 그 방법을 조직 전체에서 굴리는 위험 관리 체계(역할·위험 성향(Risk Appetite)·보고·개선)를 함께 다룬다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.9.1 Threat and vulnerability identification | 자산을 노리는 위협과 그 위협이 이용할 수 있는 취약점을 찾는다. 위협 모델링과 위협 정보를 입력으로 쓴다 | [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) |
| 1.9.2 Risk analysis, assessment, and scope | 평가 범위를 정하고, 가능성과 영향을 정성·정량으로 분석해 위험 수준을 매긴다 | [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md) |
| 1.9.3 Risk response and treatment (e.g., cybersecurity insurance) | 회피·감소·공유(전가)·수용 중에서 고른다. 사이버 보험은 보장 범위 안의 금전 손실 일부를 나눌 뿐, 법적 책임과 평판 피해는 남는다 | [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md) |
| 1.9.4 Applicable types of controls (e.g., preventive, detection, corrective) | 통제는 구현 영역(관리·기술·물리)과 위험에 작용하는 기능(예방·탐지·교정 등) 두 축으로 나눠 본다. 한 통제가 여러 기능을 할 수 있다 | [Control Frameworks 2.1 통제를 나누는 두 축](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#21-통제를-나누는-두-축) |
| 1.9.5 Control assessments (e.g., security and privacy) | 통제가 구현되어 의도대로 운영되고 목적을 달성하는지 검토·면담·시험(Examine, Interview, Test)으로 확인한다 | [Compliance & Audit 3.2 통제 평가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#32-통제-평가) |
| 1.9.6 Continuous monitoring and measurement | 통제 상태와 위험을 위험에 맞는 빈도로 계속 확인한다. 자동화는 증거 수집·분석·경보를 돕지만, 통제가 적절한지, 잔여 위험(Residual Risk)이 얼마인지, 관리 통제가 제대로 운영되는지는 사람이 판단한다 | [Compliance & Audit 3.5 지속적 모니터링](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#35-지속적-모니터링) |
| 1.9.7 Reporting (e.g., internal, external) | 내부로는 경영진·이사회에 위험 상태와 필요한 결정을, 외부로는 규제기관·고객에 법정 보고와 인증·보고서를 제공한다 | [Risk Management Program 3.5 위험 보고](../../security-fundamentals/governance-risk-compliance/risk-management-program.md#35-위험-보고), [Compliance & Audit 3.7 보고](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#37-보고) |
| 1.9.8 Continuous improvement (e.g., risk maturity modeling) | 위험 관리 프로그램도 평가하고 개선한다. 성숙도 모델은 단계 상승 자체가 아니라 빈틈과 개선 순서를 찾는 데 쓴다 | [Risk Management Program 3.6 성숙도와 개선](../../security-fundamentals/governance-risk-compliance/risk-management-program.md#36-성숙도와-개선), [Governance, Risk & Compliance in Practice 3.6 성숙도 평가](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md#36-성숙도-평가) |
| 1.9.9 Risk frameworks (e.g., International Organization for Standardization (ISO), National Institute of Standards and Technology (NIST), Control Objectives for Information and Related Technology (COBIT), Sherwood Applied Business Security Architecture (SABSA), Payment Card Industry (PCI)) | 위험 관리 참조 문서는 다루는 높이가 다르다. *ISO 31000*은 조직 전반, *ISO/IEC 27005*는 정보보안, *NIST SP 800-39*는 조직·업무(임무·비즈니스 기능(Mission/Business Process))·정보 시스템 관점의 정보보안 위험 관리, *NIST SP 800-37 Rev. 2* RMF(Risk Management Framework)는 시스템 수명주기에 보안·개인정보 위험 관리를 통합하는 절차를 다룬다. Outline이 함께 예로 든 COBIT은 위험 관리 목표·활동을 포함한 기업 정보·기술의 거버넌스·관리 프레임워크, SABSA는 비즈니스 요구와 위험에서 출발하는 보안 아키텍처 방법론(위험·기회 관리 포함), *PCI DSS*는 결제 계정 데이터 보호를 위한 구체적인 기술·운영 요구사항이다. 목적과 범위가 달라 위험 관리 체계와 함께 쓸 수 있으며, 각각의 성격은 [1.3 Evaluate and apply security governance principles](#13-evaluate-and-apply-security-governance-principles)의 1.3.4에서 정리했다 | [Risk Management Program 3.1 주요 참조 문서와 역할](../../security-fundamentals/governance-risk-compliance/risk-management-program.md#31-주요-참조-문서와-역할), [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md) |

### 1.10 Understand and apply threat modeling concepts and methodologies

시스템을 만들거나 바꿀 때 무엇이 잘못될 수 있는지를 체계적으로 찾는 목표다. STRIDE(Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) 같은 위협 분류, 공격 트리(Attack Tree), 개인정보 위협을 보는 방법론 등이 있고, 결과는 보안 요구사항과 위험 평가로 이어진다.

관련 문서: [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [Attack Tree](../../security-fundamentals/threat-modeling/attack-trees.md), [Threat Modeling Methodologies](../../security-fundamentals/threat-modeling/threat-modeling-methodologies.md)

### 1.11 Apply supply chain risk management (SCRM) concepts

제품과 서비스를 외부에서 들여올 때 생기는 위험을 다루는 공급망 위험 관리(SCRM:Supply Chain Risk Management) 목표다. 공급자의 침해나 변조가 우리 조직의 침해로 번질 수 있으므로, 들이기 전 평가와 들인 뒤의 확인을 함께 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.11.1 Risks associated with the acquisition of products and services from suppliers and providers (e.g., product tampering, counterfeits, implants) | Outline이 예로 든 유통 중 변조, 위조 부품, 악성 기능 삽입과, 이를 넓힌 실무 사례인 공급자 침해를 통한 악성 업데이트 같은 위험. 소프트웨어 의존성·빌드 경로와 공급자 조직 관계 양쪽에서 생긴다 | [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [Personnel & Third-Party Security 3.6 제3자 위험 관리의 수명주기](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#36-제3자-위험-관리의-수명주기), [5.2 공급자 관계와 공급망 위험 관리 표준](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#52-공급자-관계와-공급망-위험-관리-표준) |
| 1.11.2 Risk mitigations (e.g., third-party assessment and monitoring, minimum security requirements, service level requirements, silicon root of trust, physically unclonable function, software bill of materials) | 공급자 평가와 지속적 모니터링, 계약상 최소 보안 요구와 서비스 수준, 소프트웨어 구성요소 목록(SBOM:Software Bill of Materials)이 있다. 하드웨어 쪽에서는 하드웨어에 기반한 신뢰의 출발점(Silicon Root of Trust)이 부팅 과정에서 펌웨어와 이후 소프트웨어의 무결성을 측정하거나 검증하는 기준이 된다(측정, 검증, 보안 부팅(Secure Boot), 키 보호 중 무엇을 하는지는 구현마다 다름). PUF(Physically Unclonable Function)는 반도체 제조 과정의 물리적 편차에서 칩마다 고유한 응답을 얻어 기기 식별이나 암호 키 재생성에 쓴다. 키를 저장하지 않고 필요할 때 다시 만들며, 응답이 온도·전압·노화·잡음에 따라 달라질 수 있어 오류 정정과 보조 데이터(Helper Data), 퍼지 추출기(Fuzzy Extractor)가 필요할 수 있다 | [Personnel & Third-Party Security 3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항), [3.8 지속 모니터링과 종료](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#38-지속-모니터링과-종료), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), Silicon Root of Trust·PUF는 이 페이지에서 설명 |

### 1.12 Establish and maintain a security awareness, education, and training program

구성원이 위험을 알아채고, 자기 역할에서 안전하게 일하고, 이상을 보면 신고하도록 만드는 목표다. 교육은 기술 통제를 대신하지 않고, 쉬운 신고 경로와 처벌하지 않는 문화와 함께 설계해야 효과가 난다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.12.1 Methods and techniques to increase awareness and training (e.g., social engineering, phishing, security champions, gamification) | 역할별 교육, 사회공학 유형별 확인 절차, 모의 피싱 훈련(사전 승인, 즉시 학습, 처벌 대신 추가 학습), 팀 안의 Security Champion, 게이미피케이션 | [Security Awareness & Training 3.3 사회공학 유형과 교육 주제](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#33-사회공학-유형과-교육-주제), [3.4 모의 피싱 훈련](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#34-모의-피싱-훈련), [3.5 참여를 늘리는 방법 — Security Champion과 게이미피케이션](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#35-참여를-늘리는-방법--security-champion과-게이미피케이션) |
| 1.12.2 Periodic content reviews to include emerging technologies and trends (e.g., cryptocurrency, artificial intelligence (AI), blockchain) | 정기 검토와 사고·위협 변화·신기술 도입 같은 계기 검토를 함께 둔다. 신기술 주제는 구성원이 실제로 마주칠 상황과 규칙에 맞춘다 | [Security Awareness & Training 3.6 주기적 내용 갱신](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#36-주기적-내용-갱신) |
| 1.12.3 Program effectiveness evaluation | 이수율만 보지 않고 반응(Reaction)·학습(Learning)·행동(Behavior)·결과(Results) 수준으로 평가할 수 있다. 이 네 수준은 Kirkpatrick 교육 평가 모델에서 온 것으로, Outline이 지정한 방법이 아니라 활용할 수 있는 방법의 하나다. 모의 피싱은 클릭률과 함께 신고율·신고 시간을 보고 시나리오 난이도를 기록한다 | [Security Awareness & Training 3.7 효과 측정](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#37-효과-측정) |

## 3. 다른 도메인과의 연결

세부 번호(예: 1.3.4, 1.9.5)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline(2024-04-15 시행) 기준이다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 1.2 보안 개념 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션(Cryptographic Solutions) | 기밀성·무결성·진위성·부인방지를 암호로 구현한다 |
| 1.3.4 SABSA | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.10 정보 시스템 수명주기(Information System Lifecycle) (3.10.1 이해관계자 요구, 3.10.3 아키텍처 설계(Architectural Design)) | 비즈니스 요구에서 보안 요구와 아키텍처 설계로 내려가는 추적성(Traceability) |
| 1.5 조사 유형 | [Domain 7](domain-7-security-operations.md) 7.1 조사 수행(Investigations) | 조사 유형의 요구가 증거 수집·처리와 보고 방식을 정한다 |
| 1.7 업무 연속성 | [Domain 7](domain-7-security-operations.md) 7.10~7.13 복구 전략(Recovery Strategy)·재해 복구(DR:Disaster Recovery)·연속성 계획(Business Continuity Planning) | BIA 결과가 복구 전략과 훈련의 기준이 된다 |
| 1.8 인적 보안 | [Domain 5](domain-5-identity-and-access-management.md) 5.5 신원·접근 수명주기(Identity and Access Provisioning Lifecycle) | 입사·이동·퇴사 절차가 계정 부여·회수의 출발점이다 |
| 1.8 인적 보안 | [Domain 7](domain-7-security-operations.md) 7.4 보안 운영(Security Operations) 기본 개념 | 직무 분리(SoD:Separation of Duties), 직무 순환(Job Rotation), 최소 권한 |
| 1.9.5 통제 평가 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.1 평가·시험·감사 전략(Assessment, Test, and Audit Strategies), 6.5 보안 감사 | 통제 평가 방법과 내부·외부·제3자 감사 |
| 1.11 공급망 위험 | [Domain 8](domain-8-software-development-security.md) 8.4 도입 소프트웨어의 보안 영향(Security Impact of Acquired Software) | 외부 소프트웨어·클라우드 서비스의 평가 |
| 1.12 교육 | [Domain 7](domain-7-security-operations.md) 7.15 인원 안전·보안(Personnel Safety and Security) | 내부자 위협(Insider Threat), 소셜 미디어, MFA(Multi-Factor Authentication) 피로 공격(Fatigue Attack)에 대한 교육 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 1.1 | 2 | 0 | 2 (1.1.1, 1.1.2) | 0 |
| 1.2 | 1 | 1 | 0 | 0 |
| 1.3 | 5 | 5 | 0 | 0 |
| 1.4 | 6 | 6 | 0 | 0 |
| 1.5 | 0 | 목표 단위 연결 | 0 | 0 |
| 1.6 | 0 | 목표 단위 연결 | 0 | 0 |
| 1.7 | 2 | 2 | 0 | 0 |
| 1.8 | 4 | 4 | 0 | 0 |
| 1.9 | 9 | 9 | 0 | 0 |
| 1.10 | 0 | 목표 단위 연결 | 0 | 0 |
| 1.11 | 2 | 2 | 0 | 0 |
| 1.12 | 3 | 3 | 0 | 0 |
| 합계 | 34 | 32 | 2 | 0 |

행의 주된 설명이 이 페이지에 쓰여 있으면 "이 페이지에서 설명"으로, 지식베이스 문서에 있으면 "지식베이스 문서 연결"로 센다. 1.1.2는 정책·고용 계약 문서를 함께 연결하지만 조직 윤리 규범 자체의 설명이 이 페이지에 있어 "이 페이지에서 설명"으로 셌다. 문서 연결로 센 행 가운데 1.3.4의 FedRAMP와 1.11.2의 Silicon Root of Trust·PUF는 연결 문서에 없는 용어여서 이 페이지에서 설명을 보탰다. 1.7.2는 공급자 관리의 집중 위험과 업무 영향 분석의 외부 의존성 분석을 함께 연결했다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md), [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
- ISC2 Code of Ethics — 1.1.1의 강령 구성. 원칙의 요약은 이 지식베이스가 직접 작성했다.
- FedRAMP 공식 안내 — 1.3.4의 프로그램 성격.
