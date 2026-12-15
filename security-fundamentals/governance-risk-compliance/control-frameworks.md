# Control Frameworks

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, ISACA=정보시스템 감사·통제 전문가 단체(COBIT 관리), FIPS=연방 정보처리 표준, CIS=Center for Internet Security, CSA=Cloud Security Alliance, AICPA=미국공인회계사협회, GSMA=GSM Association

## 1. 개요 (What)

통제(Control)는 **위험을 줄이기 위해 두는 수단**이다. 접근 권한 검토, 암호화, 출입 통제(Physical Access Control), 교육, 백업이 모두 통제다.
통제 프레임워크(Control Framework)는 이런 통제를 **빠짐없이, 같은 언어로 정리한 목록과 구조**다. 조직은 프레임워크를 기준으로 "무엇을 갖춰야 하는가"를 정하고, 갖췄는지 점검하고, 외부에 설명한다.

| 질문 | 프레임워크가 주는 것 |
|------|---------------------|
| 무엇을 빠뜨렸는가? | 검증된 통제 목록(Control Catalog)과 분류 |
| 어디까지 하면 되는가? | 기준선(Baseline), 구현 단계, 성숙도 |
| 남에게 어떻게 설명하는가? | 감사인·고객·규제기관과 같은 용어 |
| 여러 요구를 어떻게 한 번에 맞추는가? | 프레임워크 간 매핑(Framework Mapping, Crosswalk) |

- 프레임워크마다 목적이 다르다. 인증 기준이 되는 요구사항(*ISO/IEC 27001*), 통제 지침(*ISO/IEC 27002*), 결과 중심 분류(NIST CSF 2.0:Cybersecurity Framework 2.0), 상세 통제 목록(*NIST SP 800-53 Rev. 5*), 우선순위가 붙은 실행 목록(CIS Controls), 정보·기술 거버넌스 체계(COBIT)를 같은 종류로 비교하지 않는다.
- 통제를 계층으로 배치하는 설계는 [Defense in Depth](../security-architecture/defense-in-depth.md), 통제 선택의 근거가 되는 위험 평가는 [Risk Assessment](../threat-modeling/risk-assessment.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 통제를 나누는 두 축

통제는 보통 두 가지 관점으로 분류한다. 두 축은 서로 독립이라 교차해서 쓴다.

| 구현 영역 → / 기능 ↓ | 관리적 (Administrative) | 기술적 (Technical) | 물리적 (Physical) |
|------|------|------|------|
| 예방 (Preventive) | 직무 분리(SoD:Separation of Duties), 채용 심사(Pre-employment Screening) | 접근 통제(Access Control), 암호화, MFA(Multi-Factor Authentication) | 출입문 잠금, 울타리 |
| 탐지 (Detective) | 접근 권한 정기 검토(회수는 교정), 감사 | 로그 감시, 침입 탐지(Intrusion Detection) | CCTV(Closed-Circuit Television), 출입 기록 |
| 교정 (Corrective) | 사고 대응(Incident Response) 절차, 징계 | 확인된 취약점(Vulnerability) 패치, 격리, 악성코드 제거 | 손상 설비 교체 |

| 기능 | 하는 일 |
|------|--------|
| 예방 | 사건이 일어나지 않게 막는다 |
| 탐지 | 일어난 사건을 알아차린다 |
| 교정 | 일어난 사건의 영향을 줄이고 원래 상태로 고친다 |
| 억제 (Deterrent) | 공격 의지를 꺾는다 (경고문, 처벌 고지) |
| 복구 (Recovery) | 서비스·데이터를 되살린다 (백업 복원, 대체 사이트) |
| 보완 (Compensating) | 기본 통제를 쓸 수 없을 때 같은 위험을 다른 방법으로 줄인다 |
| 지시 (Directive) | 해야 할 행동을 지시한다 (정책, 절차) |

- 두 축과 일곱 가지 기능은 실무·교육에서 널리 쓰는 설명 모델이며, 표준이 정한 공식 분류가 아니다. 자료마다 이름과 구성이 다르다. 예를 들어 *ISO/IEC 27002*는 통제를 조직·인적·물리적·기술적 네 주제로 묶고, 통제 유형 속성으로 예방·탐지·교정을 붙인다 → [3.1 ISO/IEC 27001과 27002](#31-isoiec-27001과-27002)
- 기능은 서로 배타적이지 않고, 같은 통제도 목적과 시점에 따라 기능이 달라진다. CCTV는 탐지 통제지만 카메라가 보이면 억제 효과도 있다. 접근 권한 검토는 부적절한 권한을 찾는 탐지이고, 이어지는 회수는 교정이다. 패치는 확인된 취약점을 고치면 교정, 악용 전에 미리 적용하면 예방 효과로 본다.
- "관리적"을 "관리(Managerial)·운영(Operational)"으로 다시 나누는 자료도 있다. 이것도 설명 방식의 하나이며 *ISO/IEC 27002*의 네 주제와 같은 분류가 아니다.

### 2.2 프레임워크는 어디서 쓰이는가

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    R["위험 평가<br>무엇을 막을까"] --> S["통제 선택<br>프레임워크 목록"]
    O["외부 요구<br>법·계약·인증"] --> S
    S --> T["조정<br>적용 제외·추가"]
    T --> I["구현·운영"]
    I --> A["평가<br>설계·운영 효과"]
    A --> R
```

텍스트 설명: 위험 평가가 무엇을 막아야 하는지 정하고, 법·계약·인증 같은 외부 요구가 갖춰야 할 통제를 더한다. 조직은 프레임워크의 통제 목록에서 통제를 고르고, 자기 환경에 맞게 적용 제외와 추가를 정한 뒤 구현·운영한다.
운영 중인 통제는 설계가 맞는지, 실제로 효과가 있는지 평가하고, 그 결과를 다음 위험 평가에 반영한다. 이 순환은 설명을 위한 그림이며 특정 표준의 고정 단계는 아니다.

## 3. 상세 (Details)

### 3.1 ISO/IEC 27001과 27002

| 문서 | 성격 | 핵심 |
|------|------|------|
| *ISO/IEC 27001:2022* | ISMS(Information Security Management System) **요구사항**. 인증 심사의 기준 | 관리체계(조직 상황(Context of the Organization)·범위, 리더십, 위험 평가·처리 기획, 지원, 운영, 성과 평가(Performance Evaluation), 개선)를 수립·구현·유지·개선한다. 위험 처리(Risk Treatment)로 필요한 통제를 정한 뒤 참조 통제 목록(Reference Control Set)과 비교해 빠진 통제가 없는지 확인한다 |
| *ISO/IEC 27002:2022* | 정보보안 **통제 지침**. 그 자체로 인증 기준은 아님 | 27001이 참조하는 통제마다 속성, 목적, 구현 지침을 설명한다. 통제를 조직·인적·물리적·기술적 네 주제로 묶는다 |

- 27001은 참조 통제를 모두 적용하라고 요구하지 않는다. 참조 목록은 누락을 확인하는 기준이지 고정 목록이 아니다. 조직은 위험 처리 결과로 고른 통제와 선정 근거, 구현 여부, 제외한 참조 통제의 사유를 **적용성 보고서(SoA:Statement of Applicability)**에 적는다. 참조 목록에 없는 통제라도 위험 처리상 필요하면 SoA에 넣는다 → [Risk Treatment](../threat-modeling/risk-treatment.md)
- 27002는 통제마다 다섯 가지 속성을 붙여, 조직이 필요한 관점으로 통제를 다시 묶어 볼 수 있게 한다.

| 속성 | 값의 예 |
|------|--------|
| 통제 유형 (Control type) | Preventive, Detective, Corrective |
| 정보보안 속성 (Information security properties) | Confidentiality, Integrity, Availability |
| 사이버보안 개념 (Cybersecurity concepts) | Identify, Protect, Detect, Respond, Recover |
| 운영 역량 (Operational capabilities) | Governance, Asset management, Information protection 등 |
| 보안 도메인 (Security domains) | Governance and Ecosystem, Protection, Defence, Resilience |

- 유료 표준이라 원문을 옮기지 않는다.

### 3.2 NIST CSF 2.0

CSF는 **달성할 결과(Outcome)**를 기능(Function)·범주(Category)·하위 범주(Subcategory)로 정리한 프레임워크다. 구현 방법은 정하지 않는다.

| 기능 | 다루는 것 (요약) |
|------|-----------------|
| Govern | 위험 관리(Risk Management) 전략·기대·정책의 수립·전달·감독 → [Security Governance Fundamentals](security-governance-fundamentals.md) |
| Identify | 자산·위험·개선 기회 파악 |
| Protect | 위험을 관리하기 위한 보호 조치 |
| Detect | 공격·이상 징후의 발견과 분석 |
| Respond | 탐지된 사고에 대한 조치 |
| Recover | 사고로 영향받은 자산·운영의 복구 |

- 여섯 기능은 순서대로 밟는 단계가 아니라 함께, 계속 수행하는 기능이다.
- **Profile**: 조직의 현재 상태(Current Profile)와 목표 상태(Target Profile)를 CSF 결과로 표현하고, 그 차이로 개선 계획을 세운다. Profile은 점수표가 아니라 업무 목적·위험 허용 수준(Risk Tolerance)·자원을 반영해 고른 결과의 묶음이다.
- **Tier**: 조직의 사이버보안 위험 거버넌스와 위험 관리 관행이 얼마나 엄격한지(rigor)를 Partial → Risk Informed → Repeatable → Adaptive 네 단계로 설명한다. 성숙도 점수나 보안 수준 점수로 읽지 않는다.
- CSF는 다른 통제 목록을 대체하지 않는다. 결과마다 *NIST SP 800-53*·*ISO/IEC 27001*·CIS Controls 같은 참조 자료(Informative References)를 연결해 쓴다. 참조 자료는 결과 달성을 돕는 연결이며, 해당 표준의 준수나 인증을 뜻하지 않는다.

### 3.3 NIST SP 800-53 Rev. 5

*NIST SP 800-53 Rev. 5*는 보안·개인정보 통제의 **상세 목록**이다. 통제를 20개 통제군(Family)으로 묶는다. 기본 통제(Base Control)에는 필요에 따라 기능·구체성·강도를 보강하는 통제 강화 항목(Control Enhancement)이 붙는다. 모든 기본 통제에 강화 항목이 있지는 않고, 강화 항목은 해당 기본 통제와 함께 선택·구현한다.

- 미국 연방 정보시스템의 기준이지만, 내용이 상세해 민간에서도 통제 목록의 참고로 쓴다.
- 통제를 얼마나 고를지는 *NIST SP 800-53B*의 기준선(영향 수준별)에서 출발해 조정한다 → [Security Policy Framework 5.2 기준선의 출처](security-policy-framework.md#52-기준선의-출처)
- 통제 구현 책임을 나누는 개념도 함께 쓰인다. 여러 시스템이 함께 물려받는 공통 통제(Common Control), 시스템마다 구현하는 시스템 고유 통제(System-Specific Control), 한 통제의 일부는 공통, 일부는 시스템 고유로 구현하는 하이브리드 통제(Hybrid Control)다. 클라우드 사업자가 구현한 통제를 고객이 물려받는 구조를 설명할 때도 유용하다. 다만 상속은 자동이 아니다. 고객은 물려받는 통제가 자기 시스템의 요구를 충족하는지와 평가·보증 근거를 확인하고, 고객 책임 영역의 통제는 직접 구현·평가한다.
- 통제군 이름은 [5.1 NIST SP 800-53 Rev. 5 통제군](#51-nist-sp-800-53-rev-5-통제군)에 있다.

### 3.4 CIS Controls

CIS Controls는 **가장 널리 발생하는 공격에 효과가 큰 조치를 우선순위대로** 정리한 실행 목록이다. 18개 통제(Control)와 그 아래 세부 조치(Safeguard)로 구성된다.

- 조직의 위험 프로파일과 구현 자원에 따라 구현 그룹(IG:Implementation Group, IG1~IG3)을 고른다. 규모만으로 정하는 등급이 아니다. IG1은 모든 조직이 먼저 갖출 기본 위생(essential cyber hygiene)이고, IG2·IG3으로 갈수록 범위가 넓어진다.
- 자산 목록(Asset Inventory), 소프트웨어 목록(Software Inventory), 데이터 보호, 안전한 구성(Secure Configuration), 계정·접근 관리(Account and Access Control Management)처럼 **기초부터** 시작하게 되어 있어, 처음 보안 체계를 세우는 조직에 쓰기 좋다.
- 제품 설정 기준인 CIS Benchmarks와는 다른 자료다.

### 3.5 COBIT과 그 밖의 프레임워크

| 프레임워크 | 성격 | 쓰임 |
|-----------|------|------|
| COBIT (ISACA) | 기업 정보·기술(I&T, Information and Technology) 전반의 거버넌스·관리 프레임워크. 보안 전용 아님. 버전마다 목표·구조·평가 방법이 달라 구분해서 본다 | IT 거버넌스와 감사 체계 안에 보안을 넣을 때 → [Security Governance Fundamentals 5.2 COBIT의 거버넌스·관리 목적 구조](security-governance-fundamentals.md#52-cobit의-거버넌스관리-목적-구조) |
| *PCI DSS v4.0.1* (Payment Card Industry Data Security Standard) | 결제 계정 데이터를 저장·처리·전송하거나 그 환경의 보안에 영향을 주는 조직의 산업 보안 표준. 일반 관리체계 인증 표준이 아님 | 카드 결제 환경 |
| AICPA SOC(System and Organization Controls) 2 | Trust Services Criteria를 기준으로 독립 회계사가 서비스 조직의 시스템·통제를 검증하는 보증 업무와 보고서. 인증(certification)이 아님. Type 1은 특정 시점의 설계·구현, Type 2는 일정 기간의 운영 효과까지 본다 | 고객에게 통제 수준을 보여줄 때 → [Compliance & Audit](compliance-audit.md) |
| CSA CCM(Cloud Controls Matrix) | 클라우드 통제 프레임워크와 다른 프레임워크 매핑. 구현 여부를 묻는 질문서는 CAIQ(Consensus Assessments Initiative Questionnaire) | 클라우드 사업자·고객 → [Cloud Security](../../cloud-security/README.md) |
| ISMS-P 인증 기준 | 국내 정보보호·개인정보보호 관리체계 인증 기준 | 국내 인증 대상 기업 |

### 3.6 프레임워크 매핑과 선택

조직은 보통 여러 요구를 동시에 받는다. 고객은 SOC 2 보고서를, 규제기관은 국내 인증을, 해외 고객은 27001 인증을 요구할 수 있다. 같은 통제를 프레임워크마다 따로 운영하면 일이 몇 배가 된다.

| 방법 | 내용 |
|------|------|
| 기준 프레임워크 하나를 정함 | 조직 내부 통제 목록의 뼈대로 한 프레임워크를 고른다 |
| 매핑표 작성 | 내부 통제 하나가 여러 프레임워크의 어떤 요구를 충족하는지 연결한다 |
| 증거 공유 | 같은 증거(접근 검토 기록 등)를 여러 감사에 쓴다 |
| 차이 관리 | 한 프레임워크에만 있는 요구는 따로 표시한다 |

- 매핑은 "비슷하다"이지 "같다"가 아니다. 대응 관계를 보여줄 뿐 동등성이나 대체 가능성을 뜻하지 않는다. 범위·강도(의무·권고)·주기·책임 주체·평가 방법·증거 수준이 다를 수 있어, 매핑만 보고 충족했다고 판단하면 안 된다.
- NIST는 프레임워크 간 대응 관계를 공개하는 OLIR(Online Informative References) 프로그램을 운영한다. 외부 기관이 제출한 매핑은 형식 요건을 확인받을 뿐, 내용의 정확성을 NIST가 모두 검증하거나 보증하지는 않는다. CSA CCM도 다른 프레임워크와의 매핑을 함께 제공한다.

| 선택 기준 | 질문 |
|----------|------|
| 의무 | 법·규제·계약이 특정 기준을 요구하는가? |
| 인증 | 외부에 보여줄 인증·보고서가 필요한가? |
| 업종 | 업종에서 통용되는 기준이 있는가? (카드 결제, 공공, 클라우드) |
| 성숙도 | 처음 시작하는가, 이미 체계가 있는가? |
| 자원 | 상세 목록을 운영할 인력이 있는가? |

### 3.7 어디에 쓰이는가

| 영역 | 프레임워크 적용 |
|------|----------------|
| Web·개발 | 개발 보안 통제(Security Control)를 *ISO/IEC 27002*·*NIST SP 800-53*의 개발 관련 통제와 매핑, 검증 요구사항은 ASVS → [Security Requirements](../secure-development/security-requirements.md) |
| Cloud | 공동 책임 모델(Shared Responsibility Model)로 통제를 사업자·고객에 나누고, 사업자의 인증·보증 보고서(Assurance Report)로 물려받는 통제를 확인 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 통신 사업자 보안 통제와 장비 보안 보증(GSMA NESAS:Network Equipment Security Assurance Scheme와 그 제품 평가에 쓰는 3GPP SCAS:Security Assurance Specification)를 함께 운영 → [5G Security](../../5g-security/README.md) |
| AI | AI 위험 관리 프레임워크와 기존 통제 체계 통합 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 위험 평가 없이 프레임워크 목록을 그대로 적용 | 필요 없는 통제에 자원 낭비, 고유 위험 누락 | 위험 평가로 선택·조정, 고유 위험은 통제 추가 |
| 성격이 다른 프레임워크를 같은 종류로 비교 | 잘못된 선택(예: CSF를 통제 목록처럼 감사) | 요구사항·지침·결과·통제 목록·거버넌스를 구분 |
| 프레임워크마다 통제를 따로 운영 | 중복 작업, 증거 불일치 | 기준 프레임워크와 매핑표, 증거 공유 |
| 매핑만 보고 충족했다고 판단 | 범위·주기 차이로 감사 지적 | 매핑 후 요구별 차이 확인 |
| 통제 하나가 모든 기능을 한다고 가정 | 예방만 있고 탐지·복구가 없음 | 기능 축(예방·탐지·교정·복구)으로 빈칸 점검 |
| 보완 통제를 근거 없이 인정 | 기본 통제가 막던 위험이 그대로 남음 | 보완 통제가 같은 위험을 줄이는 근거·시험 |
| 사업자 인증만 보고 고객 통제 생략 | 공동 책임의 고객 몫 공백 | 물려받는 통제와 고객이 구현할 통제 구분 |
| 문서만 갖추고 운영하지 않음 | 인증은 있지만 실제 보호 없음 | 운영 효과 평가 |

점검 시 확인할 것: 기준 프레임워크와 선택 근거, 통제 목록과 위험 평가의 연결, 적용 제외 통제의 사유(SoA 등), 프레임워크 간 매핑표와 차이 관리, 통제별 소유자·구현 상태·증거, 보완 통제의 근거, 공통·물려받은 통제의 출처와 확인 방법.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST SP 800-53 Rev. 5 통제군

| 통제군 (원문 명칭) | 다루는 것 (요약) |
|------|------|
| Access Control | 계정·권한·접근 집행 |
| Awareness and Training | 인식 교육·직무 교육 |
| Audit and Accountability | 감사 기록(Audit Log)과 책임 추적 |
| Assessment, Authorization, and Monitoring | 통제 평가, 운영 승인, 지속적 모니터링(Continuous Monitoring) |
| Configuration Management | 기준 구성(Baseline Configuration), 변경 통제(Configuration Change Control) |
| Contingency Planning | 비상 계획, 백업, 복구 |
| Identification and Authentication | 식별·인증 |
| Incident Response | 사고 대응 |
| Maintenance | 시스템 유지보수 |
| Media Protection | 매체 보호·폐기 |
| Physical and Environmental Protection | 물리·환경 보호 |
| Planning | 보안·개인정보 계획 |
| Program Management | 조직 수준 보안 프로그램 |
| Personnel Security | 인적 보안 |
| PII Processing and Transparency | 개인정보 처리와 투명성 |
| Risk Assessment | 위험 평가, 취약점 점검 |
| System and Services Acquisition | 시스템·서비스 획득, 개발 보안 |
| System and Communications Protection | 경계·통신 보호, 암호 |
| System and Information Integrity | 결함 수정, 악성코드 방어, 모니터링 |
| Supply Chain Risk Management | 공급망 위험 관리 |

- 20개 중 17개는 *FIPS 200*의 최소 보안 요구 영역(Minimum Security Requirements Areas)과 대응하고, Program Management·PII Processing and Transparency·Supply Chain Risk Management는 조직 프로그램·개인정보·공급망 요구를 반영해 더해진 통제군이다.

### 5.2 프레임워크 성격 비교

| 프레임워크 | 성격 | 인증·보고 | 구현 방법 제시 |
|-----------|------|----------|---------------|
| *ISO/IEC 27001* | 관리체계 요구사항 | 인증 | 아니오 (관리체계 요구) |
| *ISO/IEC 27002* | 통제 지침 | 아니오 | 지침 수준 |
| NIST CSF 2.0 | 결과 중심 분류 | 아니오 | 아니오 (참조 자료 연결) |
| *NIST SP 800-53 Rev. 5* | 상세 통제 카탈로그 | 아니오. 연방 RMF(Risk Management Framework)에서 기준선(*SP 800-53B*)·평가 절차(*SP 800-53A*)와 함께 쓰이며, 운영 승인은 승인권자(AO, Authorizing Official)가 결정 | 통제 문장 수준 |
| CIS Controls | 우선순위 실행 목록 | 아니오 | 세부 조치 수준 |
| COBIT | 정보·기술 거버넌스·관리 | 아니오 (평가 모델 제공) | 목표·활동 수준 |
| SOC 2 | 서비스 조직 통제에 대한 보증 업무·보고 체계 | Type 1·Type 2 보증 보고서 (인증 아님) | 아니오 (평가 기준만) |
| *PCI DSS v4.0.1* | 결제 계정 데이터 보호 산업 표준 | 준수 평가 | 기술적·운영적 요구사항 수준 |
| CSA CCM | 클라우드 통제 프레임워크 | 아니오 (CAIQ로 자가 평가(Self-Assessment)·공개) | 통제 수준 |
| ISMS-P | 국내 관리체계 인증 기준 | 인증 | 아니오 (인증 기준) |

- 위 비교는 성격을 이해하기 위한 정리다. 각 행의 칸은 대표적인 쓰임이며, 조직이 이를 다르게 쓰는 경우도 있다.

### 5.3 통제 평가의 두 질문

| 질문 | 확인 방법 | 예 |
|------|----------|-----|
| 설계가 맞는가 (Design Effectiveness) | 통제 문서·설정을 보고 위험을 막을 수 있게 설계되었는지 | 퇴사자 계정 비활성화 절차가 인사 시스템과 연동되어 있는가 |
| 운영되는가 (Operating Effectiveness) | 실제 환경에서 일정 기간 의도대로 일관되게 작동했는지. 통제 특성에 따라 기록·로그·면담·관찰·설정 확인·표본 시험을 쓴다 | 지난 분기 퇴사자 표본의 계정이 기한 안에 비활성화되었는가 |

- 자동화된 통제는 설정과 시스템 동작을 직접 확인하고, 수동 통제는 수행 기록·면담·표본으로 확인하는 경우가 많다.
- *NIST SP 800-53A*는 이 두 질문보다 넓게, 통제가 올바르게 구현되었는지·의도대로 운영되는지·원하는 결과를 내는지를 평가하도록 한다.
- 평가 방법(검토·면담·시험)과 감사 절차는 [Compliance & Audit](compliance-audit.md)에서 다룬다.

### 5.4 점검 증거

| 영역 | 요청할 증거 | 부족한 신호 |
|------|------------|-------------|
| 선택 | 기준 프레임워크 결정 기록, 위험 평가와의 연결 | "업계 표준이라서"만 근거 |
| 적용성 | SoA 또는 통제 적용 목록, 제외 사유 | 제외 사유 없음 |
| 매핑 | 내부 통제 ↔ 외부 요구 매핑표 | 프레임워크마다 별도 체크리스트 |
| 소유 | 통제별 소유자·구현 상태 | 소유자 칸 비어 있음 |
| 공통 통제 | 물려받는 통제의 출처(사업자 보고서 등)와 확인 | 사업자 인증서 사본만 보관 |
| 보완 통제 | 보완 통제의 근거와 시험 결과 | 근거 없는 대체 |
| 평가 | 설계·운영 효과 평가 기록 | 문서 존재만 확인 |

## 관련 문서

- 이전: [Security Policy Framework](security-policy-framework.md)
- 다음: [Risk Management Program](risk-management-program.md)
- 통제의 계층 배치: [Defense in Depth](../security-architecture/defense-in-depth.md)
- 통제 선택과 위험 처리: [Risk Treatment](../threat-modeling/risk-treatment.md)
- 로드맵: [Governance, Risk & Compliance](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *ISO/IEC 27001:2022*, *ISO/IEC 27002:2022* | 관리체계 요구사항, 통제 주제·속성 |
| NIST CSF 2.0, *NIST SP 1302* | 기능·Profile·Tier, 참조 자료 |
| *NIST SP 800-53 Rev. 5*, *NIST SP 800-53B*, *NIST SP 800-53A Rev. 5*, *NIST SP 800-37 Rev. 2*, *FIPS 200* | 통제군, 통제 강화, 공통·시스템 고유·하이브리드 통제와 상속, 기준선, 통제 평가 |
| CIS Controls | 통제·세부 조치·구현 그룹 |
| ISACA COBIT | 거버넌스·관리 프레임워크의 성격 |
| *PCI DSS v4.0.1*, AICPA Trust Services Criteria·SOC 2, CSA CCM·CAIQ, ISMS-P 인증 기준 | 산업·보증·클라우드 통제 기준 |
| NIST OLIR (*NIST IR 8278 Rev. 1*) | 프레임워크 간 대응 관계와 매핑 검토 범위 |

- 통제 분류 두 축, 프레임워크 비교, 선택 기준은 위 자료를 재구성한 해설이다.
