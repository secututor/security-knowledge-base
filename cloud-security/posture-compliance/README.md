# Cloud Posture & Compliance (클라우드 보안 태세·컴플라이언스)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=연방 정보처리 표준, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CIS=Center for Internet Security, AICPA=미국공인회계사협회, IAASB=국제감사인증기준위원회

클라우드 환경에서 **우리 설정이 정한 기준대로 유지되는가, 사업자를 믿을 근거는 무엇이고 그 근거는 어디까지 유효한가, 감사·법·개인정보 요구는 클라우드에서 어떻게 달라지는가, 계약으로 무엇을 확보해야 하는가**를 다루는 하위 영역이다.
보안 태세(Security Posture)는 고객이 직접 관리하는 설정과 워크로드의 상태이고, 컴플라이언스(Compliance)는 그 상태와 사업자의 통제를 법·규제·계약·기준에 비춰 보여 주는 일이다. 클라우드에서는 설정이 API(Application Programming Interface)로 언제든 바뀌어 한 번 점검으로 끝나지 않고, 사업자 계층은 고객이 직접 감사할 수 없어 사업자가 내놓는 인증·보고서로 확인해야 하며, 데이터가 여러 관할을 지나 법적 요구가 겹친다.
중심 질문은 **기준선(Baseline)을 무엇으로 정하고 차이를 어떻게 찾아 고치는가, 사업자의 인증·보고서가 우리가 쓰는 서비스와 기간을 실제로 덮는가, 감사·법적 요구를 사업자와 어떻게 나눠 증명하는가, 그 경계를 계약에 어떻게 적는가**다.

> 감사·법·개인정보·공급자 관리의 공통 개념은 [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)에 있다. 이 하위 영역은 그 개념이 **클라우드에서 어떻게 달라지고, 사업자와 고객이 무엇을 나눠 맡고 증명하는가**를 다룬다.

---

## 1. 클라우드 보안 태세·컴플라이언스 지도

### 1.1 기준을 세우고 → 지키고 → 사업자를 확인하고 → 감사받고 → 법과 계약으로 묶는다

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 기준 세우기 (Baseline) | 안전한 설정의 기준은 무엇인가? | 안전한 기본 설정(Secure by Default), 보안 위생(Security Hygiene, 패치·기준선·불변 인프라(Immutable Infrastructure)·강화), 운영체제·워크로드 강화 기준선(Hardening Baseline), 골든 이미지(Golden Image), 예방·탐지 가드레일(Guardrail), 설정 기준 자료(CIS Benchmarks 등)의 쓰임 | [01](cloud-secure-configuration.md) |
| 지키기 (Continuous Posture) | 기준에서 벗어난 것을 어떻게 찾고 고치는가? | 클라우드 보안 태세 관리(CSPM:Cloud Security Posture Management)의 개념, 설정 점검과 시정, 워크로드 취약점(Vulnerability) 평가, 예외 관리(Exception Management), 지속적 컴플라이언스(Continuous Compliance) 증거 | [02](cspm-continuous-compliance.md) |
| 사업자 확인 (Assurance) | 사업자를 믿을 근거는 어디까지 유효한가? | 평가 기준 대조, 보증 자료의 종류(인증·보증 보고서(Assurance Report)·자가 평가(Self-Assessment)), CSA STAR·CAIQ, 클라우드 보안·개인정보 지침의 쓰임, 제품 인증(Common Criteria·*FIPS 140*), 보고서의 범위와 제한, 지속 확인 | [03](cloud-assurance-certifications.md) |
| 감사받기 (Audit) | 클라우드에서 감사는 무엇이 달라지는가? | 감사 요구의 영향, 감사 권리의 제약과 보고서 활용, 가상화·클라우드 보증의 어려움, 갭 분석(Gap Analysis)·위험 통제 자가 평가(RCSA:Risk and Control Self-Assessment), 감사 계획(Audit Planning), 내부 관리체계·내부 통제(Internal Control)와 클라우드, 클라우드 정책, 이해관계자, 규제 산업(Regulated Industry) 요구, 분산된 IT(Distributed IT)의 영향 | [04](cloud-audit.md) |
| 법·개인정보 (Legal & Privacy) | 여러 관할에 걸친 데이터에 어떤 법이 적용되는가? | 국가 간 법 충돌(Conflict of Laws), 클라우드 고유의 법적 위험, 전자 증거 개시(eDiscovery), 개인정보 보호 기준(클라우드 개인정보 지침·개인정보 원칙·GDPR(General Data Protection Regulation)), 투명성(Transparency) 요구(침해 통지(Breach Notification)·재무 보고 규제) | [05](cloud-legal-privacy.md) |
| 계약으로 묶기 (Contracts) | 계약으로 무엇을 확보하는가? | 업무 요구 문서(SLA:Service Level Agreement·MSA:Master Service Agreement·SOW:Statement of Work), 공급자 평가(Vendor Assessment)·종속(Lock-in)·존속 가능성(Viability)·에스크로(Escrow), 계약 조항(감사권(Right to Audit)·지표·정의·해지·분쟁·보증·준수·데이터 접근과 소유·보안 요구·사이버 보험(Cyber Insurance)), 위험 환경 평가 | [06](cloud-contracts-vendor-management.md) |

- 이 표의 여섯 단계는 이 지식베이스가 문서 배치를 위해 나눈 관점이며, 특정 표준의 공식 단계가 아니다. 실제로는 순서대로 한 번 진행하는 것이 아니라 계약·감사 결과가 다시 기준과 점검으로 돌아가는 순환이다. 여섯 영역은 서로 배타적이지 않다. 예를 들어 설정 점검에서 찾은 공개 저장소는 보안 태세 문제이면서 개인정보 규제 위반 위험이고 계약상 통지 의무와도 이어지므로, 문서끼리 서로 링크해 연결한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    B["고객 설정 기준<br>01"] --> P["지속 점검<br>02"]
    P --- F(["차이·시정"]) --> B
    A["사업자 보증 자료<br>03"] --> U["감사<br>04"]
    P --> U
    L["법·개인정보 요구<br>05"] --> C["계약<br>06"]
    A --> C
    C --> U
    U --- R(["발견사항"]) --> B
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class F,R aux
```

텍스트 설명: 고객은 자기가 관리하는 설정의 기준을 정하고(01), 실제 상태가 그 기준에서 벗어났는지 계속 점검해 고친다(02). 사업자 계층은 고객이 직접 점검할 수 없으므로 사업자가 제공하는 인증·보증 보고서·자가 평가로 확인한다(03). 법·개인정보 요구(05)와 사업자 보증 자료의 범위는 계약에 무엇을 넣을지 정하고(06), 감사(04)는 고객 쪽 점검 결과, 사업자 보증 자료, 계약 조항을 함께 근거로 삼는다. 감사 발견사항(Finding)은 다시 기준과 점검으로 돌아간다. 이 그림은 설명용 모델이다.

### 1.2 클라우드에서 달라지는 것

| 일반 환경 | 클라우드에서 | 태세·컴플라이언스에 미치는 영향 |
|---------|------------|------------------------|
| 설정은 장비 담당자가 바꾸고 가끔 점검 | 누구든 권한이 있으면 API·콘솔로 즉시 바꾸고, 자원이 자동으로 생기고 사라짐 | 정기 점검만으로는 상태를 충분히 파악하기 어려워, 이미 있는 자원의 설정을 계속 수집·평가하는 지속 점검, 정책에 어긋나는 생성·변경 요청을 막는 배포 전 정책 검사·차단, 이미 생긴 위반을 고치는 시정을 함께 운영. 세 가지는 서로 다른 활동(01, 02) |
| 기본 설정은 조직이 정함 | 사업자 서비스의 기본값이 출발점이며, 서비스와 시점에 따라 다르고 바뀔 수 있음 | 기본값이 조직의 보안 기준과 일치한다고 가정하지 않고(안전하지 않다고 단정하는 것도 아님), 사용 목적과 위험에 비춰 서비스별로 검증. 사업자의 기본값 변경 공지를 기준선 갱신으로 연결(01) |
| 감사인이 시설·시스템을 직접 확인 | 사업자 시설·내부 운영에 고객·고객 감사인이 직접 들어가 감사하기 어려운 경우가 많음. 다만 계약상 감사권, 규제기관의 접근권, 사업자의 협조 절차가 있을 수 있음 | 사업자의 인증서·독립된 제3자 보증 보고서·자가 평가를 근거로 쓰고, 그 대상 법인·서비스·지역·기간·예외, 하위 서비스 조직(Subservice Organization)의 포함 여부, 고객이 갖춰야 할 보완 통제(Complementary Controls)를 확인(03, 04) |
| 데이터 위치가 분명 | 데이터와 사본이 여러 지역·국가에 저장·처리될 수 있고 하위 처리자(Sub-processor)가 관여 | 적용 법과 관할이 겹치거나 충돌할 수 있어 데이터 위치와 처리 경로를 계약·설정으로 관리(05, 06) |
| 공급자와 개별 협상 | 표준 약관(Standard Terms)과 사업자가 정한 조건으로 계약하는 경우가 많음 | 협상할 수 없는 조항은 공개 문서·보증 자료로 확인하고 남는 위험을 위험 관리(Risk Management)에 기록(06) |

### 1.3 책임 분담

| 영역 | 사업자 (일반적) | 고객 |
|------|---------------|------|
| 기본 설정 | 서비스 기본값, 보안 기능과 설정 기준 안내 | 서비스별 기본값 확인, 조직 기준선 결정과 적용 |
| 설정 점검 | 설정 점검·권고·정책 평가 기능 제공(지원 범위는 서비스·요금제·지역·활성화 조건별) | 기능 사용과 점검 범위 결정, 조직 정책 정의·배포, 발견사항 시정, 예외 승인(위험 소유자(Risk Owner) 승인·사유·보완 통제·유효 기간·재검토 조건을 남김) |
| 사업자 계층 통제 | 자기 통제의 운영과 제3자 인증·보증 보고서 취득·제공 | 보고서의 범위·기간·예외 검토, 보고서가 요구하는 고객 측 통제의 이행 |
| 감사 | 계약·보고서로 정한 범위의 감사 협조 | 자기 관리 범위의 감사 대응, 사업자 자료를 감사 증거로 쓸 수 있는지 판단 |
| 법·개인정보 | 실제 처리 관계에서 정해지는 역할(처리자 등)에 따른 법적 의무, 데이터 위치 선택 기능 | 적용 법 판단, 처리 목적·범위·보유 기간 결정과 역할 정의, 데이터 위치·국외 이전·하위 처리자·삭제 조건 확인, 통지 의무 이행 |
| 계약 | 표준 약관·SLA·데이터 처리 조건 제시 | 요구 사항 정의, 조항 검토, 공급자 평가와 지속 관리 |

- 대부분의 항목은 양쪽이 함께 맡는다. 사업자의 인증·제3자 보증은 그 사업자와 서비스 범위의 통제에 대한 증거이며, 그 서비스를 쓰는 고객의 컴플라이언스가 자동으로 충족되지는 않는다. 고객 계정의 인증·권한·데이터 보호 설정·기록·백업·개인정보 처리 근거는 고객이 따로 평가한다.
- 개인정보 처리에서 사업자와 고객의 역할은 계약서의 명칭만으로 정해지지 않고, 실제 처리 목적·수단과 적용 법률에 따라 정해진다. 데이터 위치를 선택할 수 있어도 백업·지원·기록·하위 처리자의 데이터가 모두 그 위치에만 있다고 단정하지 않는다.
- 이 표는 여러 사업자에 공통으로 나타나는 경향을 이 지식베이스가 정리한 것이다. 실제 경계는 서비스 문서와 계약으로 확인한다 → [Shared Responsibility Model](../fundamentals/shared-responsibility-model.md)

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 안전한 기본 설정 | [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md) | 클라우드 서비스 기본값의 확인과 조직 기준선 |
| 패치·취약점 관리(Vulnerability Management) | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) | 클라우드 워크로드의 취약점 평가(Vulnerability Assessment)와 이미지 단위 시정 |
| 통제 프레임워크 | [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md) | 클라우드 통제 기준(CCM 등)과 매핑의 쓰임 |
| 감사·인증·보증 | [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) | 사업자 보증 자료의 범위 제한, 감사 권리의 제약, 클라우드 감사 계획 |
| 법·조사 | [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md) | 관할 충돌, 클라우드 고유 법적 위험, 클라우드에서의 전자 증거 개시 |
| 개인정보 | [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) | 클라우드 사업자의 처리 역할과 클라우드 개인정보 지침 |
| 공급자·계약 | [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) | 클라우드 계약 문서·조항, 종속과 출구 전략(Exit Strategy) |
| 위험 관리 | [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md) | 클라우드 위험 환경의 평가 요소 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 Cloud 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [Cloud Security Fundamentals](../fundamentals/README.md) | 공동 책임 모델과 설계 고려사항이 기준선과 계약 요구의 출발점 |
| [Cloud Native Security](../cloud-native/README.md) | 인프라 코드(IaC:Infrastructure as Code)·설정 차이(Drift)·이미지 강화는 그곳에서, 그 결과를 기준선으로 관리하고 점검하는 일은 이 하위 영역에서 |
| [Cloud Security Operations](../cloud-security-operations/README.md) | 구성 관리(Configuration Management) 프로세스와 기록 보존, 포렌식 계약 요구는 그곳에서, 법적 의무와 감사 증거로서의 쓰임은 이 하위 영역에서 |
| [Cloud Security Assessment](../assessment/README.md) | 사업자 위험 관리 프로그램 평가, 위험 평가(Risk Assessment), 침투 시험(Penetration Testing)은 그곳에서 |
| [Data Protection](../data-protection/README.md) | 데이터 위치·보존·삭제의 기술 수단은 그곳에서, 법적 요구는 이 하위 영역에서 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Secure Configuration](cloud-secure-configuration.md) | 안전한 기본 설정과 서비스 기본값 확인, 보안 위생(패치·기준선·불변 인프라·강화), 운영체제·컨테이너 호스트·가상화 호스트의 강화 기준선과 감시·시정, 골든 이미지, 예방·탐지 가드레일(조직 정책·배포 전 정책 검사·탐지 규칙(Detection Rule)), 설정 기준 자료의 선택과 적용, 기준선의 예외와 갱신 | 핵심 |
| 02 | [CSPM & Continuous Compliance](cspm-continuous-compliance.md) | 클라우드 보안 태세 관리의 개념과 한계, 설정 점검 범위(계정·지역·서비스·SaaS), 발견사항의 우선순위와 시정·자동 시정(Auto-remediation)의 조건, 워크로드 취약점 평가(에이전트·스냅숏 기반 검사·이미지 검사), 예외와 위험 수용(Risk Acceptance), 지속적 모니터링(Continuous Monitoring)과 컴플라이언스 증거 | 핵심 |
| 03 | [Cloud Assurance & Certifications](cloud-assurance-certifications.md) | 사업자를 평가 기준과 대조하는 방법, 보증 자료의 종류와 성격(인증·제3자 보증 보고서·자가 평가 질문서(Self-assessment Questionnaire)), CSA STAR와 CAIQ, 클라우드 보안·개인정보 지침과 인증 범위의 관계, 제품·암호 모듈 인증(Common Criteria·*FIPS 140*)의 의미와 한계, 보고서 범위 제한(대상 서비스·기간·하위 서비스 조직·고객 측 통제), 보증 자료의 지속 확인 | 핵심 |
| 04 | [Cloud Audit](cloud-audit.md) | 감사 요구가 클라우드 설계·운영에 주는 영향, 감사 권리의 제약과 보고서 활용, 가상화·클라우드의 보증 과제, 갭 분석·위험 통제 자가 평가, 클라우드 감사 계획, 내부 관리체계·내부 통제에 클라우드 넣기, 정책 계층(조직·기능·클라우드), 이해관계자 참여(Stakeholder Engagement), 규제 산업 요구(전력·의료·카드 결제 예), 분산된 IT와 관할 | 확장 |
| 05 | [Cloud Legal & Privacy](cloud-legal-privacy.md) | 국가 간 법 충돌과 데이터 위치, 클라우드 고유의 법적 위험, 클라우드에서의 전자 증거 개시와 법적 보존(Legal Hold), 클라우드 개인정보 보호 기준과 사업자 역할, 투명성 요구(침해 통지, 재무 보고 규제, 개인정보 규제)와 사업자 통지 연계 | 확장 |
| 06 | [Cloud Contracts & Vendor Management](cloud-contracts-vendor-management.md) | 업무 요구를 담는 계약 문서(SLA·MSA·SOW)와 서비스 수준 정의, 공급자 평가·종속 위험·존속 가능성·에스크로, 계약 조항(감사권·지표·정의·해지와 출구·분쟁·보증·준수·데이터 접근과 소유·보안 요구·사이버 보험), 공급망(Supply Chain)과 하위 처리자, 클라우드 위험 환경 평가(서비스·공급자·인프라·업무) | 확장 |

- **핵심 과정(01~03)**: 고객이 직접 관리하는 설정의 기준을 세우고(01) 지키며(02), 직접 볼 수 없는 사업자 계층은 보증 자료로 확인한다(03).
- **확장 과정(04~06)**: 외부 감사(External Audit)를 받는 조직은 04, 여러 관할에서 개인정보를 다루는 조직은 05, 계약을 협상하거나 공급자를 관리하는 조직은 06을 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 설정 차이 | [Cloud Application Development 3.5 설정 차이](../cloud-native/cloud-application-development.md#35-설정-차이)는 인프라 코드와 실제 상태의 차이를 찾는 개발·배포 관점, 01·02는 보안 기준선(Security Baseline) 대비 차이를 점검·시정하는 관점 |
| 구성 관리 | [Cloud Service Management 3.3 구성 관리](../cloud-security-operations/cloud-service-management.md#33-구성-관리)는 운영 프로세스, 01은 보안 기준선의 내용과 적용 |
| 이미지 강화 | [Container Security](../cloud-native/container-security.md)는 컨테이너 이미지와 격리, 01은 운영체제·호스트 기준선과 골든 이미지의 관리 |
| 취약점 관리 | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)는 일반 순환, 02는 클라우드 워크로드의 평가 방식 |
| 보증 보고서 | [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)는 인증과 보증 보고서 일반, 03은 사업자 보고서를 고객이 읽고 쓰는 방법 |
| 법적 보존 | [Cloud Forensics](../cloud-security-operations/cloud-forensics.md)는 사고 조사의 증거, 05는 소송·규제 대응의 전자 증거 개시와 법적 의무 |
| 계약상 포렌식·사고 통지 | [Cloud Forensics 3.6 사업자 협조와 계약상 포렌식 요구](../cloud-security-operations/cloud-forensics.md#36-사업자-협조와-계약상-포렌식-요구)와 [Cloud Incident Response 3.6 사업자 지원과 통지](../cloud-security-operations/cloud-incident-response.md#36-사업자-지원과-통지)는 운영 관점, 06은 계약 조항 전체 |
| 위험 평가 | [Cloud Security Assessment](../assessment/README.md)는 위험 평가 수행과 사업자 위험 관리 프로그램 평가, 06은 계약·공급자 관점의 위험 환경 요소 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>안전한 설정"] --> B["02<br>지속 점검"]
    C["03<br>사업자 보증"] --> D["04<br>감사"]
    B --> D
    E["05<br>법·개인정보"] --> F["06<br>계약·공급자"]
    C --> F
    F --> D
```

텍스트 설명: 01이 정한 기준선이 02 지속 점검의 기준이 된다. 04 감사는 02의 점검 증거와 03의 사업자 보증 자료, 06의 계약 조항을 근거로 삼는다. 06 계약은 05의 법·개인정보 요구와 03에서 확인한 보증 자료의 범위를 바탕으로 무엇을 계약에 넣을지 정한다.

### 권장 학습 우선순위

1. **설정의 기준은 무엇인가** — 기본값 확인, 기준선, 가드레일 (01)
2. **기준에서 벗어난 것을 어떻게 찾고 고치는가** — 설정 점검, 취약점 평가, 예외 (02)
3. **사업자를 믿을 근거는 어디까지인가** — 보증 자료의 종류와 범위 (03)
4. **필요에 따라** — 외부 감사는 04, 여러 관할의 개인정보는 05, 계약·공급자 관리는 06

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 설정 기준 | 업계 지침 | CIS Benchmarks — 제품·서비스별 안전한 설정 권고 | [01](cloud-secure-configuration.md), [02](cspm-continuous-compliance.md) |
| 보호 조치 우선순위 | 업계 지침 | CIS Controls — 자산 목록(Asset Inventory)·안전한 구성·취약점 관리 등 보호 조치 | [01](cloud-secure-configuration.md), [02](cspm-continuous-compliance.md) |
| 설정 점검 목록 | 지침 | *NIST SP 800-70 Rev. 5* — 보안 설정 점검 목록(Checklist)의 개발·사용 지침과 국가 점검 목록 프로그램(National Checklist Program) | [01](cloud-secure-configuration.md) |
| 구성 관리 | 지침 | *NIST SP 800-128* — 보안 중심 구성 관리(Security-Focused Configuration Management) | [01](cloud-secure-configuration.md) |
| 패치 관리 | 지침 | *NIST SP 800-40 Rev. 4* — 예방적 유지보수로서의 패치 관리 계획(Guide to Enterprise Patch Management Planning: Preventive Maintenance for Technology) | [01](cloud-secure-configuration.md), [02](cspm-continuous-compliance.md) |
| 지속적 모니터링 | 지침 | *NIST SP 800-137* — 정보보호 지속적 모니터링(자산 가시성, 위협·취약점 인식, 통제 효과 확인). 클라우드 구성 관리나 배포 전 차단을 직접 규정하지는 않음 | [02](cspm-continuous-compliance.md) |
| 퍼블릭 클라우드 보안·개인정보 | 지침 | *NIST SP 800-144* — 퍼블릭 클라우드 컴퓨팅의 보안·개인정보 지침(Guidelines on Security and Privacy in Public Cloud Computing). 클라우드 위탁의 기본 위험과 고려 사항의 근거로 쓰고, 현재 기능은 사업자 문서로 보완 | [05](cloud-legal-privacy.md), [06](cloud-contracts-vendor-management.md) |
| 클라우드 통제와 보증 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1, CAIQ(Consensus Assessments Initiative Questionnaire), CSA STAR(Security, Trust, Assurance and Risk) | [03](cloud-assurance-certifications.md), [04](cloud-audit.md) |
| 클라우드 보안·개인정보 통제 | 국제표준 | *ISO/IEC 27017* — 클라우드 서비스 정보보안 통제 지침(Code of practice for information security controls based on *ISO/IEC 27002* for cloud services), *ISO/IEC 27018* — 퍼블릭 클라우드 개인정보 처리자의 개인정보 보호 지침(Code of practice for protection of personally identifiable information (PII) in public clouds acting as PII processors) | [03](cloud-assurance-certifications.md), [05](cloud-legal-privacy.md) |
| 관리체계 | 국제표준 | *ISO/IEC 27001* — 정보보안 관리체계 요구사항(Information security management systems — Requirements) | [03](cloud-assurance-certifications.md), [04](cloud-audit.md) |
| 제품 보안 평가 | 국제표준 | *ISO/IEC 15408* (Common Criteria) — IT 제품 보안 평가 기준(Evaluation criteria for IT security) | [03](cloud-assurance-certifications.md) |
| 암호 모듈 | 표준 | *FIPS 140-3* — 암호 모듈 보안 요구사항(Security Requirements, *FIPS 140-2*의 후속). *ISO/IEC 15408* 평가와 암호 모듈 검증은 대상이 다르고, 검증 상태는 검증 기관의 목록으로 확인 | [03](cloud-assurance-certifications.md) |
| 보증 보고서 | 업계 기준 | SOC(System and Organization Controls) 보고서 — AICPA SSAE(Statement on Standards for Attestation Engagements)와 관련 기준에 따른 서비스 조직 통제 보고서(Service Organization Controls Report). IAASB ISAE(International Standard on Assurance Engagements) 3000 (Revised) — 역사적 재무 정보의 감사·검토가 아닌 보증 업무(Assurance Engagements Other than Audits or Reviews of Historical Financial Information)의 일반 기준, ISAE 3402 — 서비스 조직 통제가 이용 기업의 재무 보고 관련 내부 통제에 미치는 영향을 다루는 보증 보고서 기준. SOC 2와 ISAE 3402는 같은 종류의 보고서가 아님 | [03](cloud-assurance-certifications.md), [04](cloud-audit.md) |
| 전자 증거 개시 | 국제표준 | *ISO/IEC 27050* 계열 — 전자 증거 개시 | [05](cloud-legal-privacy.md) |
| 개인정보 원칙 | 업계 기준 | GAPP(Generally Accepted Privacy Principles) — AICPA와 캐나다 공인회계사회가 만든 개인정보 원칙. AICPA는 그 후속으로 Privacy Management Framework를 내어 GAPP를 갱신한 자료로 설명 | [05](cloud-legal-privacy.md) |
| 클라우드 SLA | 국제표준 | *ISO/IEC 19086* 계열 — 클라우드 서비스 수준 계약의 개념·용어·구성 요소와 요구. 사업자가 따라야 할 공통 서비스 수준 목표나 SLA 형식을 강제하지 않음 | [06](cloud-contracts-vendor-management.md) |
| 공급자 관계 보안 | 국제표준 | *ISO/IEC 27036* 계열 — 공급자 관계의 정보보안(Information security for supplier relationships). Part 4는 클라우드 서비스 고객과 사업자의 보안 위험 관리 지침 | [06](cloud-contracts-vendor-management.md) |

- 성격 열의 구분: **지침**은 정부 기관의 권고, **표준**은 정부 기관의 표준, **국제표준**은 ISO/IEC 표준, **업계 지침**·**업계 기준**은 업계 단체·전문 기구의 자료다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- ISO/IEC 표준은 유료 문서이므로 명칭·역할만 인용하고 원문을 옮기지 않는다.
- 법과 규제(GDPR, 재무 보고 규제, 의료·전력·카드 결제 업종 요구)는 각 문서에서 대상과 조건을 붙여 인용한다.
- 국내 인증 제도(ISMS-P·CSAP)의 클라우드 관련 기준은 이 하위 영역에 따로 추가한다(작성 예정). 제도의 정의는 [Cloud Security References 2.6 국내 인증](../references/README.md#26-국내-인증)에 있다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **감사·인증·보증 보고서, 법, 개인정보, 공급자 관리의 공통 개념** → [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)
- **인프라 코드·설정 차이·컨테이너 이미지의 개발·배포 관점** → [Cloud Native Security](../cloud-native/README.md)
- **구성 관리·변경 관리(Change Management) 프로세스** → [Cloud Service Management](../cloud-security-operations/cloud-service-management.md)
- **사고 조사 증거와 계약상 포렌식 요구의 운영 관점** → [Cloud Forensics](../cloud-security-operations/cloud-forensics.md)
- **위험 평가 수행, 사업자 위험 관리 프로그램 평가, 침투 시험** → [Cloud Security Assessment](../assessment/README.md)
- **데이터 위치·보존·삭제·암호화의 기술 수단** → [Data Protection](../data-protection/README.md)
- **데이터 역할(소유자·관리자·처리자)과 위험 처리(Risk Treatment) 일반** → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 보안 태세·컴플라이언스 주제 |
|------|-------------------------------|
| 5G | 5G 망 기능(NF:Network Function)을 클라우드에 배치할 때 사업자 보증 자료와 통신 분야 보안 평가 제도를 함께 검토한다 → [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md) |
| AI | AI 서비스·모델 제공자의 보증 자료와 계약(데이터 사용·학습 제외·데이터 위치)을 같은 틀로 평가한다 → [AI Security](../../ai-security/README.md) |
| PQC | 사업자의 암호 모듈 인증과 양자내성 암호 전환 계획을 보증 자료와 계약 요구로 확인한다 → [PQC Security](../../pqc-security/README.md) |
