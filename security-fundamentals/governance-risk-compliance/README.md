# Governance, Risk & Compliance (거버넌스·위험·컴플라이언스)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 보고서, ISO/IEC=국제표준화기구/국제전기기술위원회, ISACA=정보시스템 감사·통제 전문가 단체(COBIT 관리), AICPA=미국 공인회계사회, EU=유럽연합

보안을 **누가 결정하고, 어떤 기준으로 통제하며, 그것이 지켜지는지 어떻게 확인하는가**를 다루는 하위 영역이다.
앞선 하위 영역이 "어떻게 지키는가"(암호, 인증, 접근 통제(Access Control), 개발·운영)를 다뤘다면, 이 영역은 그 활동을 조직의 목표·위험·법적 의무에 맞춰 **방향을 정하고 책임을 나누고 증명하는 체계**를 다룬다.
거버넌스(방향과 책임), 위험 관리(Risk Management, 무엇을 얼마나 지킬지), 컴플라이언스(지켜야 할 의무와 그 증명)를 하나의 순환으로 정리한다.

> **구분 주의**: 개별 위험을 식별·평가·점수화·처리하는 **방법**은 [Threat Modeling](../threat-modeling/README.md)의 [Risk Assessment](../threat-modeling/risk-assessment.md)·[Risk Scoring](../threat-modeling/risk-scoring.md)·[Risk Treatment](../threat-modeling/risk-treatment.md)에 있다.
> 이 영역은 그 방법을 조직 전체에서 굴리는 **위험 관리 체계**(역할, 위험 성향(Risk Appetite), 보고, 경영 위험 관리(ERM:Enterprise Risk Management)와의 연결)를 다룬다. 업무 연속성 계획과 재해 복구(DR:Disaster Recovery)는 별도 하위 영역 [Business Continuity](../business-continuity/README.md)에서 다룬다.

---

## 1. 거버넌스·위험·컴플라이언스 지도

### 1.1 방향 → 기준 → 통제 → 확인

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 방향 (Direction) | 보안이 무엇을 위해 존재하고 누가 책임지는가? | 사업 목표와의 정렬, 역할·책임, 보안 위원회(Security Steering Committee), 위험 성향 결정 | [01](security-governance-fundamentals.md), [04](risk-management-program.md) |
| 기준 (Policy·Framework) | 조직은 무엇을 지키기로 약속했는가? | 정책·표준·절차·지침, 통제 프레임워크(Control Framework) 선택 | [02](security-policy-framework.md), [03](control-frameworks.md) |
| 의무 (Obligations) | 밖에서 무엇을 요구하는가? | 법·규제·계약·산업 표준, 개인정보 보호 의무 | [05](legal-regulatory-investigations.md), [06](privacy.md) |
| 사람 (People·Third Parties) | 사람과 외부 조직을 어떻게 통제하는가? | 인적 보안(Personnel Security), 외주·공급자 계약, 인식 교육(Awareness Training) | [07](personnel-third-party-security.md), [08](security-awareness-training.md) |
| 확인 (Assurance) | 실제로 지켜지는지 어떻게 아는가? | 통제 평가(Control Assessment), 내부·외부 감사(External Audit), 인증, 지속적 모니터링(Continuous Monitoring), 보고 | [09](compliance-audit.md), [10](grc-in-practice.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    G["거버넌스<br>방향·책임"] --> R["위험 관리<br>무엇을 얼마나"]
    O["외부 의무<br>법·규제·계약"] --> P["정책·통제<br>기준"]
    R --> P
    P --> C["통제 운영<br>사람·기술·절차"]
    C --> A["확인<br>평가·감사·보고"]
    A --- N(["결과를 경영진에 보고<br>방향·기준 조정"]) --> G
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N aux
```

텍스트 설명: 거버넌스가 보안의 목적과 책임자를 정하고, 위험 관리가 무엇을 얼마나 보호할지 정한다. 법·규제·계약 같은 외부 의무도 기준을 만든다.
두 흐름이 정책과 통제 기준으로 합쳐지고, 통제가 사람·기술·절차로 운영된다. 운영 결과를 평가·감사로 확인해 경영진에 보고하고, 평가 결과와 위험 변화가 정책·통제와 거버넌스 의사결정에 되돌아가 방향과 기준을 다시 조정한다. 이 순환은 여러 프레임워크의 요소를 묶은 설명용 개념 모델이며, NIST나 ISO가 정한 고정 단계 순서는 아니다.

### 1.2 거버넌스, 관리, 운영의 구분

| 층 | 하는 일 | 주로 누가 | 예 |
|----|---------|----------|-----|
| 거버넌스 (Governance) | 방향 설정, 책임 부여, 결과 감독. 위험 관리 체계에서는 감수할 위험 수준(위험 성향)을 정하는 일도 이사회·경영진의 역할로 둔다 | 이사회·경영진, 보안 위원회 | "고객 데이터 유출 위험은 낮은 수준까지만 감수한다" |
| 관리 (Management) | 거버넌스가 정한 방향을 계획·조직·통제로 옮김 | CISO(Chief Information Security Officer)와 보안 조직, 업무 책임자 | 정책 제정, 통제 프레임워크 선택, 예산·인력 배분 |
| 운영 (Operations) | 관리 활동이 실제 통제 수행으로 이어지는 실행 영역 | 시스템·보안 운영(Security Operations) 담당자 | 접근 권한 검토, 패치, 로그 감시 |

- 거버넌스와 관리의 구분은 COBIT의 구조에 기댄 것이다. COBIT은 거버넌스 목적을 평가·지시·감시(EDM:Evaluate, Direct and Monitor), 관리 목적을 계획·구축·운영·감시(Plan, Build, Run and Monitor)로 나눈다. 세 번째 층인 운영은 COBIT의 공식 분류가 아니라 이 지식베이스가 이해를 돕기 위해 덧붙인 실행 영역이며, 조직마다 경계와 명칭이 다르다.
- NIST CSF(Cybersecurity Framework) 2.0은 이전 판(1.1)의 다섯 기능(Identify·Protect·Detect·Respond·Recover)에 Govern을 더해 여섯 기능으로 구성한다. Govern은 사이버보안 위험 관리 전략·기대·정책을 수립·전달·감독하는 기능이며, 다른 다섯 기능과 같은 수준의 Core 기능이다.
- 위험 관리는 위험을 식별·분석·평가·처리·모니터링하는 상위 활동이고, 통제는 위험을 처리하는 수단이다. 통제 평가는 통제가 설계대로 구현되어 의도한 효과를 내는지 확인하는 활동으로, 위험 관리 전체와 같은 개념이 아니다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 거버넌스·위험·컴플라이언스와의 관계 |
|-----------|-------------------------------------|
| [Threat Modeling](../threat-modeling/README.md) | 개별 위험의 식별·평가·점수·처리 방법 → 이 영역은 그것을 조직 단위로 운영하는 체계 |
| [Security Architecture](../security-architecture/README.md) | 정책이 요구하는 통제를 설계로 구현 |
| [Access Control](../access-control/README.md) | 직무 분리(SoD:Separation of Duties)·최소 권한·접근 검토는 정책과 감사의 단골 대상 → [Least Privilege](../access-control/least-privilege.md) |
| [Secure Development](../secure-development/README.md) | 개발 보안 정책(Security Policy), 보안 요구사항의 출처(법·규제) → [Security Requirements](../secure-development/security-requirements.md) |
| [Security Operations](../security-operations/README.md) | 통제 운영의 증거(로그·사고 기록), 침해 신고(Breach Notification) 의무와 사고 대응 → [Incident Response](../security-operations/incident-response.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Security Governance Fundamentals](security-governance-fundamentals.md) | 거버넌스와 관리의 구분, 사업 목표와의 정렬, 조직의 역할·책임(경영진·CISO·위험 소유자(Risk Owner)·데이터 소유자(Data Owner) 등), 보안 위원회, 인수·합병·분할(Mergers, Acquisitions and Divestitures) 같은 조직 변화, Due Care·Due Diligence | 핵심 |
| 02 | [Security Policy Framework](security-policy-framework.md) | 정책·표준·절차·지침의 계층과 차이(계층 구성은 조직의 문서 체계에 따라 다름), 최소 보안 설정·요구사항을 정하는 기준선(Baseline)과의 관계, 작성·승인·배포·예외·검토 주기, 정책과 실제의 차이 관리 | 핵심 |
| 03 | [Control Frameworks](control-frameworks.md) | 통제의 분류(구현 영역에 따른 관리·기술·물리(Administrative·Technical·Physical), 위험에 작용하는 기능에 따른 예방·탐지·교정(Preventive·Detective·Corrective) 등. 두 축은 교차 적용되며 표준마다 명칭과 구성이 다름), *ISO/IEC 27001*·*ISO/IEC 27002*, NIST CSF 2.0, *NIST SP 800-53 Rev. 5*, COBIT, CIS Controls, 프레임워크 간 매핑과 선택 | 핵심 |
| 04 | [Risk Management Program](risk-management-program.md) | 조직 수준 위험 관리와 정보보안 위험 관리의 주요 참조 문서와 그 역할 차이(*NIST SP 800-39* 조직·업무 프로세스·정보 시스템 계층, *NIST SP 800-37 Rev. 2* RMF(Risk Management Framework) 수명주기 절차, *ISO 31000* 조직 전반의 일반 위험 관리 지침, *ISO/IEC 27005* 정보보안 위험 관리 지침), 위험 성향·허용 수준, 경영 위험 관리(ERM:Enterprise Risk Management)와의 연결, 위험 보고와 성숙도(Maturity) | 핵심 |
| 05 | [Legal, Regulatory & Investigations](legal-regulatory-investigations.md) | 사이버 범죄와 침해 신고, 지식재산(Intellectual Property)·라이선스, 수출입 통제(Import/Export Controls), 국경 간 데이터 이전(Cross-border Data Transfer), 계약·산업 표준 요구(PCI DSS:Payment Card Industry Data Security Standard 등), 조사의 유형(조직 내부(행정) 조사(Administrative Investigation), 형사 수사(Criminal Investigation), 민사상 사실 조사(Civil Investigation), 규제기관 조사(Regulatory Investigation))과 요구 차이, 이와 구분되는 표준·인증 기준에 따른 적합성 평가(Conformity Assessment)·감사 | 핵심 |
| 06 | [Privacy](privacy.md) | 개인정보 보호 원칙, 주요 법(GDPR:General Data Protection Regulation·미국 캘리포니아주 법·중국 PIPL(Personal Information Protection Law of the People's Republic of China)·남아공 POPIA(Protection of Personal Information Act)·한국 개인정보 보호법(PIPA:Personal Information Protection Act)), 처리 주체의 역할, 영향 평가(PIA:Privacy Impact Assessment, GDPR이 명시적으로 쓰는 DPIA(Data Protection Impact Assessment), 한국 법의 개인정보 영향평가), Privacy by Design, NIST Privacy Framework | 확장 |
| 07 | [Personnel & Third-Party Security](personnel-third-party-security.md) | 채용 심사(Pre-employment Screening), 고용 계약과 정책 동의, 입사·이동·퇴사(Joiner·Mover·Leaver) 절차, 외주·컨설턴트·공급자 계약과 통제, 제3자 위험(Third-Party Risk) 관리(평가·모니터링·계약 조항) | 확장 |
| 08 | [Security Awareness & Training](security-awareness-training.md) | 인식·교육·훈련의 구분, 프로그램 설계(대상별 내용, 사회공학(Social Engineering)·피싱 훈련(Phishing Simulation), Security Champion), 신기술 주제의 주기적 갱신, 효과 측정 | 확장 |
| 09 | [Compliance & Audit](compliance-audit.md) | 통제 평가(*NIST SP 800-53A Rev. 5*), 내부·외부·제3자 감사, 외부 인증(*ISO/IEC 27001* 인증, ISMS-P 인증)과 보증 보고서(SOC 2:System and Organization Controls 2)의 차이, 증거 관리, 지속적 모니터링과 보고, 발견사항(Findings)의 시정 | 확장 |
| 10 | [Governance, Risk & Compliance in Practice](grc-in-practice.md) | Web·Cloud·5G·AI의 거버넌스·규제 적용, GRC 도구와 자동화의 역할과 한계, 성숙도 평가와 점검 방법 | 확장 |

- **핵심 과정(01~05)**: 누가 결정하고, 무엇을 기준으로 삼고, 위험을 어떻게 다루며, 밖에서 무엇을 요구하는지를 다룬다.
- **확장 과정(06~10)**: 개인정보, 사람과 외부 조직, 교육, 확인과 증명, 실제 적용으로 넓힌다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 위험 | 04는 조직 단위의 체계(역할·성향·보고·ERM 연결), [Risk Assessment](../threat-modeling/risk-assessment.md)·[Risk Treatment](../threat-modeling/risk-treatment.md)는 개별 위험의 평가·처리 방법과 위험 등록부(Risk Register) |
| 통제 | 03은 통제 분류와 프레임워크, [Defense in Depth](../security-architecture/defense-in-depth.md)는 통제를 계층으로 배치하는 설계 |
| 법과 개인정보 | 05는 보안 전반의 법·규제·조사, 06은 개인정보 보호 법과 원칙 |
| 침해 신고 | 05는 신고 의무의 법적 근거, [Incident Response](../security-operations/incident-response.md)는 대응 중의 보고·소통 절차 |
| 공급망 | 07은 계약·평가·모니터링 같은 제3자 관리, [Software Supply Chain Security](../secure-development/software-supply-chain.md)는 소프트웨어 의존성·빌드·서명 |
| 감사와 시험 | 09는 통제 평가와 감사·인증·보증, [Security Testing](../secure-development/security-testing.md)은 소프트웨어 결함을 찾는 기술적 시험 |
| 인적 보안과 계정 | 07은 고용 절차와 계약, [Enterprise Identity](../pki-identity/enterprise-identity.md)·[Least Privilege](../access-control/least-privilege.md)는 계정 부여·회수와 권한 검토 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>거버넌스 기초"] --> B["02<br>정책 체계"]
    A --> D["04<br>위험 관리 체계"]
    B --> C["03<br>통제 프레임워크"]
    D --> C
    E["05<br>법·규제·조사"] --> B
    E --> F["06<br>개인정보"]
    B --> G["07<br>인적·제3자"]
    B --> H["08<br>인식 교육"]
    C --> I["09<br>컴플라이언스·감사"]
    F --> I
    G --> I
    I --> J["10<br>실무 적용"]
    H --> J
```

텍스트 설명: 01 기초에서 거버넌스와 역할을 잡고, 정책 체계(02)와 위험 관리 체계(04)로 나뉜다. 둘은 통제 프레임워크(03)에서 만난다.
법·규제(05)는 정책의 외부 근거가 되고 개인정보(06)로 이어진다. 정책은 사람과 외부 조직(07), 교육(08)으로 구체화된다. 통제·개인정보·제3자 관리는 모두 컴플라이언스·감사(09)에서 확인되고, 실무 적용(10)에서 합쳐진다.

### 권장 학습 우선순위

1. **거버넌스와 역할** — 누가 결정하고 누가 책임지는가 (01)
2. **정책과 통제** — 무엇을 지키기로 약속하고 어떤 틀로 통제하는가 (02, 03)
3. **위험 관리 체계** — 조직이 감수할 위험을 어떻게 정하고 보고하는가 (04)
4. **법·규제와 개인정보** — 밖에서 요구하는 것 (05, 06)
5. **사람과 외부 조직** — 인적 보안, 제3자, 교육 (07, 08)
6. **확인과 실무 적용** — 평가·감사·인증과 영역별 적용 (09, 10)

---

## 3. 기준 표준

각 문서가 인용할 표준과 자료다.

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 보안 프레임워크 | NIST CSF 2.0 (Govern 기능 포함) | [01](security-governance-fundamentals.md), [03](control-frameworks.md), [04](risk-management-program.md) |
| 정보보호 관리체계 | *ISO/IEC 27001:2022* (ISMS(Information Security Management System) 요구사항, 인증 기준), *ISO/IEC 27002:2022* (정보보안 통제 지침·모범 사례, 그 자체로 인증 기준은 아님). 유료 표준 | [03](control-frameworks.md), [09](compliance-audit.md) |
| 정보·기술 거버넌스 | COBIT — ISACA가 개발·관리하는 기업 정보 및 기술(Enterprise I&T)의 거버넌스·관리 프레임워크 | [01](security-governance-fundamentals.md), [03](control-frameworks.md) |
| 통제 목록(Control Catalog) | *NIST SP 800-53 Rev. 5*, CIS Controls | [03](control-frameworks.md) |
| 통제 평가 | *NIST SP 800-53A Rev. 5* | [09](compliance-audit.md) |
| 위험 관리 | *NIST SP 800-39* (조직·업무 프로세스·정보 시스템 계층의 정보보안 위험 관리), *NIST SP 800-37 Rev. 2* (RMF 수명주기 절차), *NIST IR 8286 Rev. 1* 등 IR 8286 시리즈 (사이버보안 위험 관리와 ERM 통합), *ISO 31000* (일반 위험 관리 지침), *ISO/IEC 27005* (정보보안 위험 관리 지침) | [04](risk-management-program.md) |
| 제3자·공급망 위험 | *NIST SP 800-161 Rev. 1* — Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations (C-SCRM:Cybersecurity Supply Chain Risk Management) | [07](personnel-third-party-security.md) |
| 인식·교육 | *NIST SP 800-50 Rev. 1* — Building a Cybersecurity and Privacy Learning Program (개인정보 학습 프로그램 포함) | [08](security-awareness-training.md) |
| 개인정보 | NIST Privacy Framework (개인정보 위험을 관리하는 자발적 프레임워크. 1.0 정식판, 1.1은 초안), *ISO/IEC 27701* (개인정보 관리체계(PIMS:Privacy Information Management System) 요구사항·지침), GDPR, 한국 개인정보 보호법 | [06](privacy.md) |
| 산업 표준 | *PCI DSS v4.0.1* | [05](legal-regulatory-investigations.md), [09](compliance-audit.md) |
| 사이버 범죄 | 유럽평의회 사이버범죄협약(Budapest Convention) — 범죄 구성요건, 전자 증거 확보 절차, 국제 공조 | [05](legal-regulatory-investigations.md) |
| 수출 통제 | 바세나르 체제(Wassenaar Arrangement) — 재래식 무기와 이중 용도 품목(Dual-use Items)·기술의 수출 통제 협력 체제. 조약이 아니며 참가국이 자국 법으로 이행 | [05](legal-regulatory-investigations.md) |
| 보증 보고서 | SOC 2 — 독립 회계사가 AICPA Trust Services Criteria(보안·가용성(Availability)·처리 무결성(Integrity)·기밀성(Confidentiality)·개인정보)를 기준으로 수행하는 검증 업무와 그 보고서 | [09](compliance-audit.md) |
| 국내 인증 | ISMS-P (정보보호 및 개인정보보호 관리체계 인증) — 평가 기준·법적 근거·산출물이 *ISO/IEC 27001* 인증, SOC 2와 다름 | [09](compliance-audit.md) |

- 이 표의 자료는 목적과 강제력이 같지 않다. 법률·규제는 준수 의무를 부과할 수 있고, 국제 표준·산업 표준·프레임워크는 각각 요구사항, 통제 지침, 위험 관리 방법론, 평가 기준을 제공한다. 적용 여부와 강제력은 관할 법령, 계약, 인증 제도, 조직의 채택에 따라 달라진다.
- 인증(Certification)은 인증기관이 정해진 인증 기준에 대한 적합성을 확인하는 활동이고, 보증 보고서(Assurance Report)는 독립된 전문가가 정해진 기준과 업무 기준에 따라 대상 통제나 정보에 대한 결론을 보고하는 문서다.
- 유료 표준(ISO 등)은 원문을 옮기지 않고 명칭·역할·공개 요약만 쓴다.
- 법률은 국가·개정 시점에 따라 내용이 달라진다. 각 문서는 법의 구조와 보안 담당자가 알아야 할 요구를 정리하며, 법률 자문을 대신하지 않는다.
- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **개별 위험의 식별·평가·점수·처리와 위험 등록부** → [Risk Assessment](../threat-modeling/risk-assessment.md), [Risk Scoring](../threat-modeling/risk-scoring.md), [Risk Treatment](../threat-modeling/risk-treatment.md)
- **업무 영향 분석(BIA), 업무 연속성 계획, 재해 복구** → [Business Continuity](../business-continuity/README.md)
- **자산·데이터 분류(Data Classification), 데이터 수명주기(Data Lifecycle)와 역할** → [Asset & Data Security](../asset-data-security/README.md)
- **사고 대응 절차와 디지털 포렌식(Digital Forensics)** → [Incident Response](../security-operations/incident-response.md)
- **소프트웨어 공급망(의존성·SBOM·서명)** → [Software Supply Chain Security](../secure-development/software-supply-chain.md)
- **보안 요구사항 도출과 ASVS** → [Security Requirements](../secure-development/security-requirements.md)
- **클라우드 컴플라이언스(CSPM·ISMS-P·CSAP·*ISO/IEC 27017*)** → [Cloud Security](../../cloud-security/README.md)
- **AI 거버넌스(NIST AI RMF·*ISO/IEC 42001*·EU AI Act)** → [AI Security](../../ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 거버넌스·위험·컴플라이언스 개념 |
|------|------------------------------------------|
| Security Operations | 통제 운영의 증거, 침해 신고 의무를 대응 절차에 반영 → [Incident Response](../security-operations/incident-response.md) |
| Secure Development | 개발 보안 정책과 예외 승인, 규제에서 나온 보안 요구사항 → [Secure Development Fundamentals](../secure-development/secure-development-fundamentals.md) |
| Cloud | 공동 책임 모델(Shared Responsibility Model)에 따른 통제 책임 분담, 사업자 인증·보증 보고서 활용 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 통신 사업자의 망 보안 규제와 장비 보안 인증, 사업자 간 계약 → [5G Security](../../5g-security/README.md) |
| AI | AI 위험 관리와 규제 대응을 기존 위험 관리 체계에 통합 → [AI Security](../../ai-security/README.md) |
