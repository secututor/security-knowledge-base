# Cloud Security Assessment (클라우드 보안 점검·평가)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CIS=Center for Internet Security, OWASP=Open Worldwide Application Security Project

클라우드 환경을 **정해진 범위와 기준으로 평가하고, 통제가 실제로 있는지 점검하고, 공격자 관점에서 시험하고, 그 결과를 결정할 수 있는 보고서로 만드는 방법**을 다루는 하위 영역이다.
[Cloud Posture & Compliance](../posture-compliance/README.md)가 설정을 계속 지키고 사업자 보증 자료와 감사로 증명하는 일을 다룬다면, 이 하위 영역은 특정 시점·범위에서 **평가를 수행하는 일**을 다룬다. 클라우드에서는 평가 범위가 계정·지역·서비스와 공동 책임(Shared Responsibility)으로 정해지고, 사업자 계층은 직접 시험할 수 없으며, 시험 활동은 사업자의 시험 정책(Penetration Testing Policy) 안에서만 할 수 있다.
중심 질문은 **무엇이 얼마나 위험한가, 통제가 기준대로 있는가, 실제로 뚫리는가, 그 결과를 누가 어떻게 결정하는가**다.

> 위험 평가(Risk Assessment)·위험 처리(Risk Treatment)·보안 시험의 일반 개념은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)과 [Secure Development](../../security-fundamentals/secure-development/README.md)에 있다. 이 하위 영역은 그 개념이 **클라우드에서 어떻게 달라지고, 사업자와 고객의 경계에서 무엇을 평가하는가**를 다룬다.

---

## 1. 클라우드 보안 점검·평가 지도

### 1.1 평가하고 → 점검하고 → 시험하고 → 보고한다

| 활동 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 위험 평가 (Risk Assessment) | 무엇이 얼마나 위험한가? | 평가 범위와 입력(공동 책임, 보증 자료, 가시성 한계, 위협), 위험 식별(Risk Identification)·분석, 위험 처리 전략의 선택, 사업자 위험 관리(Risk Management) 프로그램 평가 | [01](cloud-risk-assessment.md) |
| 점검 (Checklist Review) | 통제가 기준대로 있는가? | 영역별 점검 항목과 통과 기준(Pass Criteria), 근거 통제·설정 기준·관련 위협의 연결, 증거 유형, 자동 점검과 수동 확인 | [02](cloud-security-checklist.md) |
| 침투 시험 (Penetration Testing) | 취약점(Vulnerability)이 실제 공격 경로에서 악용될 수 있는가? | 사업자 시험 정책 안의 범위와 허용 활동, 교전 규칙(Rules of Engagement), 클라우드 공격 경로 시험, 탐지 검증(시험 목적에 포함한 경우) | [03](cloud-penetration-testing.md) |
| 보고 (Reporting) | 결과를 어떻게 결정으로 잇는가? | 보고서 구성, 발견사항(Findings) 기록, 위험 등급(Risk Rating), 공동 책임 표시, 시정 추적(Remediation Tracking)과 재평가(Reassessment) | [04](cloud-assessment-report.md) |

- 네 활동은 이 지식베이스가 문서 배치를 위해 나눈 관점이며, 특정 표준의 공식 단계가 아니다. 실제 평가에서는 점검과 침투 시험의 결과가 위험 평가를 고치고, 보고 뒤의 시정이 다음 평가의 범위가 된다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    S["범위·기준<br>계정·서비스·책임"] --> R["위험 평가<br>01"]
    R --> C["점검<br>02"]
    R --> T["침투 시험<br>03"]
    C --> F["발견사항"]
    T --> F
    F --> P["보고<br>04"]
    P --> D["위험 처리 결정<br>시정·수용"]
    D --> S
```

텍스트 설명: 먼저 평가 범위(계정·지역·서비스)와 기준, 고객과 사업자의 책임 경계를 정한다. 위험 평가(01)로 어디가 위험한지 정하고, 그 결과로 점검(02)과 침투 시험(03)의 우선순위를 정한다. 두 활동의 발견사항을 보고서(04)로 정리해 위험 처리 결정(시정, 위험 수용(Risk Acceptance))으로 잇고, 결정과 시정 결과가 다음 평가의 범위가 된다. 이 그림은 설명용 모델이다.

### 1.2 클라우드에서 달라지는 것

| 일반 환경 | 클라우드에서 | 평가에 미치는 영향 |
|---------|------------|-----------------|
| 평가 범위는 네트워크 대역·장비 목록 | 범위가 조직 구조·계정·지역·서비스·신원(Identity)으로 정해지고, 자원이 자동으로 생기고 사라짐 | 범위를 계정·서비스 단위로 정하고, 기준 시점의 자원 목록을 남김 |
| 평가자가 모든 계층을 시험 | 사업자 계층(물리·가상화·사업자 내부 운영)은 고객의 직접 시험이 계약·정책상 제한되는 경우가 많음 | 사업자 계층은 독립 보증 자료·사업자 보안 자료·계약상 감사권(Contractual Right to Audit)으로 확인하고, 서비스별 공동 책임에 따라 고객이 관리하는 계정·설정·워크로드·애플리케이션을 시험 → [Cloud Assurance & Certifications](../posture-compliance/cloud-assurance-certifications.md) |
| 시험 허가는 조직 내부 승인 | 사업자의 시험 정책이 허용 활동·금지 활동·사전 승인 여부를 정하고, 서비스마다 다를 수 있음 | 시험 전에 사업자 정책과 대상 서비스의 조건을 확인 |
| 설정은 장비에 들어가 확인 | 자원 설정을 관리 API·설정 점검 도구·정책 엔진(Policy Engine)으로 수집해 기준과 대조할 수 있음 | 자동 증거 수집과 수동 평가를 조합. 관리 통제·절차가 실제로 운영되는지는 문서·면담·표본 확인(Sample Testing)이 필요할 수 있고(승인 이력·티켓처럼 자동 수집되는 증거도 있음), API가 제공하지 않는 기술 설정은 수동 확인 |
| 위협은 네트워크 경계 중심 | 신원·권한·관리 평면(Management Plane)·메타데이터·교차 계정(Cross-account) 신뢰가 주요 공격 경로 | 위험 평가와 침투 시험에 신원·권한 경로를 포함 → [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md) |
| 공급자 위험은 계약 검토 중심 | 사업자의 위험 관리 프로그램 자체가 고객 위험의 입력 | 사업자의 통제·방법론·정책·위험 성향(Risk Appetite)을 평가. 내부 위험 프로파일(Risk Profile)·위험 성향은 공개되지 않을 수 있어 보증 보고서(Assurance Report)·인증서·보안 질문서(Security Questionnaire)·계약상 보안 약정 같은 접근 가능한 증거로 간접 평가 |

### 1.3 평가 활동의 구분

비슷해 보이는 활동은 목적과 질문, 증거, 결과가 다르다. 아래 구분은 이 지식베이스의 설명 체계이며 표준의 공식 분류가 아니고, 서로 배타적이지도 않다. 예를 들어 통제 평가(*NIST SP 800-53A Rev. 5*)는 검토·면담·시험(Examine, Interview, Test)을 방법으로 쓰고, 침투 시험 결과는 위험 평가의 입력이나 감사의 증거로 쓰일 수 있다.

| 활동 | 질문 | 결과 | 문서 |
|------|------|------|------|
| 위험 평가 | 어떤 위험이 얼마나 큰가? | 위험 목록과 수준, 처리 선택(Risk Treatment Options) | [01](cloud-risk-assessment.md) |
| 점검 | 통제가 기준대로 구현·운영되는가? | 항목별 충족 여부와 증거 | [02](cloud-security-checklist.md) |
| 취약점 평가(Vulnerability Assessment) | 알려진 취약점(Vulnerability)·약점·설정 오류가 어디에 있는가? (자동 스캔과 수동 점검 포함) | 취약점 목록, 심각도, 조치 권고 | [CSPM & Continuous Compliance 3.3 워크로드 취약점 평가](../posture-compliance/cspm-continuous-compliance.md#33-워크로드-취약점-평가) |
| 침투 시험 | 정의된 범위에서 공격 기법을 적용할 때 취약점이 악용될 수 있는가? 안전과 업무 영향 때문에 증거가 충분하면 악용을 멈출 수 있음 | 악용 가능성(Exploitability), 공격 경로와 영향, 통제 효과(Control Effectiveness). 탐지·대응 여부는 시험 목적에 포함한 경우(탐지·대응 역량이 목적이면 레드팀(Red Teaming)·공격 시뮬레이션과 연계) | [03](cloud-penetration-testing.md) |
| 감사 | 기준을 충족한다고 독립적으로 말할 수 있는가? | 감사 의견(Audit Opinion)·발견사항 | [Cloud Audit](../posture-compliance/cloud-audit.md) |
| 지속 점검 | 지금도 기준을 지키고 있는가? | 설정 발견사항과 추세 | [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md) |

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 위험 평가 | [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md) | 공동 책임·보증 자료·가시성 한계를 반영한 클라우드 위험 평가 |
| 위험 점수화 | [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md) | 클라우드 발견사항의 등급 기준 |
| 위험 처리 | [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md) | 출구·다중 지역(Multi-Region)·계약 같은 클라우드 특유의 처리 선택 |
| 보안 시험 | [Security Testing](../../security-fundamentals/secure-development/security-testing.md) | 사업자 시험 정책과 클라우드 공격 경로 시험 |
| 통제 평가 | [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) | 클라우드 점검 항목과 증거 |
| 위협 모델링(Threat Modeling) 적용 | [Threat Modeling in Practice](../../security-fundamentals/threat-modeling/threat-modeling-in-practice.md) | 위협 모델을 클라우드 평가 범위로 옮기기 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 Cloud 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [Cloud Security Fundamentals](../fundamentals/README.md) | 클라우드 위협·공동 책임이 위험 평가의 입력 |
| [Cloud IAM](../iam/README.md) | 권한 상승(Privilege Escalation)·신원 연결 공격 경로가 침투 시험과 점검의 주요 대상 |
| [Cloud Native Security](../cloud-native/README.md) | 컨테이너·쿠버네티스·서버리스의 점검 항목과 시험 대상 |
| [Cloud Security Operations](../cloud-security-operations/README.md) | 침투 시험 결과로 탐지 규칙(Detection Rule)과 대응 절차를 검증 |
| [Cloud Posture & Compliance](../posture-compliance/README.md) | 설정 기준선(Baseline)이 점검의 기준, 사업자 보증 자료가 사업자 계층의 근거, 계약 조항이 시험 권리의 근거 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Risk Assessment](cloud-risk-assessment.md) | 클라우드 위험 평가의 범위와 입력(공동 책임, 사업자 보증 자료, 가시성 한계, 클라우드 위협), 위험 식별·분석, 위험 처리 전략(회피·감소·공유·전가·수용(Avoid·Mitigate·Share·Transfer·Accept) 등, 표준마다 이름과 묶는 방식이 다름)과 클라우드 특유의 선택(출구, 다중 지역, 계약, 고객 측 통제), 사업자 위험 관리 프로그램 평가(통제·방법론·정책·위험 프로파일·위험 성향) | 핵심 |
| 02 | [Cloud Security Checklist](cloud-security-checklist.md) | 점검 영역(조직 구조·신원·네트워크·데이터 보호·기록·워크로드·사업자 관리)별 점검 항목과 통과 기준, 근거 통제(CSA CCM)·설정 기준(CIS Benchmarks)·관련 위협(ATT&CK)의 연결, 증거 유형, 자동 점검과 수동 확인의 구분 | 핵심 |
| 03 | [Cloud Penetration Testing](cloud-penetration-testing.md) | 클라우드 침투 시험의 범위(관리 평면·신원·워크로드·서비스 설정·SaaS), 사업자 시험 정책과 허용·금지 활동, 시험 계획과 교전 규칙(Rules of Engagement), 클라우드 공격 경로 시험(권한 상승·메타데이터 서비스(Metadata Service)·교차 계정 신뢰), 탐지 검증(목적에 포함한 경우), 시험 결과와 자격 증명(Credential)의 안전한 처리 | 확장 |
| 04 | [Cloud Assessment Report](cloud-assessment-report.md) | 평가 보고서 구성(요약·범위·방법·발견사항·위험 등급·권고·한계), 발견사항 기록 양식, 공동 책임 표시, 시정 추적과 재평가, 보고 대상별 정리 | 핵심 |

- **핵심 과정(01·02·04)**: 위험을 평가하고(01), 통제를 점검하고(02), 결과를 보고해 결정으로 잇는다(04).
- **확장 과정(03)**: 공격자 관점의 검증이 필요한 조직은 03을 읽는다. 시험은 사업자 정책과 내부 승인 안에서만 한다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다. 02와 04는 점검·보고 양식을 중심으로 쓴다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 위험 평가·처리 | [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md)·[Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md)는 일반 방법, 01은 클라우드 입력과 처리 선택 |
| 위험 환경 요소 | [Cloud Contracts & Vendor Management 3.8 위험 환경 평가](../posture-compliance/cloud-contracts-vendor-management.md#38-위험-환경-평가)는 계약·공급자 관점의 요소 목록, 01은 위험 평가 수행 |
| 사업자 보증 | [Cloud Assurance & Certifications](../posture-compliance/cloud-assurance-certifications.md)는 보증 자료의 범위 확인, 01은 사업자 위험 관리 프로그램 전체의 평가 |
| 설정 기준 | [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md)은 기준선의 내용, 02는 그 기준을 점검 항목으로 쓰는 방법 |
| 취약점 평가 | [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md)는 워크로드 취약점 평가, 03은 악용을 통한 영향 확인 |
| 보안 시험 일반 | [Security Testing](../../security-fundamentals/secure-development/security-testing.md)은 개발 단계의 시험 방법, 03은 운영 중인 클라우드 환경의 침투 시험 |
| 공격 기법 | [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md)·[Cloud IAM Attacks](../iam/cloud-iam-attacks.md)는 공격 원리, 03은 그 경로를 시험하는 방법 |
| 감사 보고 | [Cloud Audit](../posture-compliance/cloud-audit.md)는 감사 계획과 증거, 04는 평가 보고서 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>위험 평가"] --> B["02<br>점검"]
    A --> C["03<br>침투 시험"]
    B --> D["04<br>보고"]
    C --> D
```

텍스트 설명: 01의 위험 평가 결과가 02 점검과 03 침투 시험의 우선순위를 정한다. 02와 03의 발견사항은 04 보고서로 모여 위험 처리 결정으로 이어진다.

### 권장 학습 우선순위

1. **무엇이 위험한가** — 클라우드 위험 평가와 처리 선택, 사업자 위험 평가 (01)
2. **통제가 있는가** — 점검 항목과 증거 (02)
3. **결과를 어떻게 정리하는가** — 보고서와 시정 추적 (04)
4. **필요에 따라** — 공격자 관점의 검증은 03

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 위험 평가 | 지침 | *NIST SP 800-30 Rev. 1* — 위험 평가 수행 지침(Guide for Conducting Risk Assessments) | [01](cloud-risk-assessment.md) |
| 정보보안 위험 관리 | 국제표준 | *ISO/IEC 27005* — 정보보안 위험 관리 지침(Guidance on managing information security risks) | [01](cloud-risk-assessment.md) |
| 공급망(Supply Chain) 위험 | 지침 | *NIST SP 800-161 Rev. 1* — 사이버 보안 공급망 위험 관리(SCRM:Supply Chain Risk Management) | [01](cloud-risk-assessment.md) |
| 클라우드 통제 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1, CAIQ(Consensus Assessments Initiative Questionnaire) — 클라우드 통제 기준과 자가 평가(Self-Assessment) 질문서 | [01](cloud-risk-assessment.md), [02](cloud-security-checklist.md) |
| 설정 기준 | 업계 지침 | CIS Benchmarks — 제품·서비스별 안전한 설정 권고 | [02](cloud-security-checklist.md) |
| 통제 평가 | 지침 | *NIST SP 800-53A Rev. 5* — 보안·개인정보 통제의 평가 절차(Assessing Security and Privacy Controls in Information Systems and Organizations) | [02](cloud-security-checklist.md) |
| 보안 시험 | 지침 | *NIST SP 800-115* — 정보보안 시험·평가의 기술 지침(계획·수행·분석·보고, 완화 전략). 기본 시험 방법론으로 참조하고, 클라우드 API·컨테이너·관리형 서비스(Managed Service)는 사업자 정책과 최신 기술 지침으로 보완 | [03](cloud-penetration-testing.md), [04](cloud-assessment-report.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge) — 실제 관찰된 공격자 행동을 바탕으로 한 전술·기법(Tactics·Techniques) 지식베이스(클라우드 관련 플랫폼 포함). 취약점 평가 기준이나 인증 표준이 아니며, 모든 공격 기법을 담은 완전한 목록도 아님 | [01](cloud-risk-assessment.md), [02](cloud-security-checklist.md), [03](cloud-penetration-testing.md) |
| 웹 애플리케이션 시험 | 업계 지침 | OWASP Web Security Testing Guide — 웹 애플리케이션 보안 시험 방법 | [03](cloud-penetration-testing.md) |

- 성격 열의 구분은 [Cloud Posture & Compliance 3. 기준 표준](../posture-compliance/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 사업자의 침투 시험 정책은 공통 표준이 아니라 각 사업자의 계약·이용 조건이다. 허용 서비스·활동, 금지 행위, 사전 승인·통지 요건, 제3자 시험자의 권한(리소스 소유자의 승인 등)이 사업자뿐 아니라 서비스와 시험 유형에 따라 다르므로, 시험 전에 해당 사업자의 현행 정책과 적용 범위를 확인한다. 어느 사업자에서도 고객의 시험 허용은 자기 자원에 한정되며, 사업자 기반 인프라와 다른 고객의 자원은 시험 대상이 아니다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **위험 평가·위험 점수화·위험 처리의 일반 방법** → [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)
- **개발 단계의 보안 시험(SAST·DAST·SCA 등)** → [Security Testing](../../security-fundamentals/secure-development/security-testing.md)
- **설정 기준선, 지속 점검, 워크로드 취약점 평가** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **사업자 보증 자료의 범위 확인, 감사, 계약 조항** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **공격 기법의 원리** → [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md), [Cloud IAM Attacks](../iam/cloud-iam-attacks.md)
- **탐지·사고 대응(Incident Response) 운영** → [Cloud Security Operations](../cloud-security-operations/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 점검·평가 주제 |
|------|--------------------|
| 5G | 클라우드에 배치한 5G 망 기능(NF:Network Function)의 평가 범위에 사업자 보증 자료와 통신 분야 평가 요구를 함께 넣는다 → [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md) |
| AI | 클라우드에서 운영하는 AI 서비스의 위험 평가와 레드팀 시험은 AI 고유 위협과 함께 평가한다 → [AI Security Assessment](../../ai-security/ai-security-assessment/README.md) |
| PQC | 클라우드 서비스의 암호 사용 현황을 양자 준비도 점검과 같은 틀로 본다 → [PQC Assessment](../../pqc-security/assessment/README.md) |
