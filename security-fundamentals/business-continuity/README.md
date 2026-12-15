# Business Continuity (업무 연속성)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO=국제표준화기구, ISO/IEC=국제표준화기구/국제전기기술위원회, ISO/TS=ISO 기술 시방서(Technical Specification)

조직이 **사고·장애·재해로 업무가 멈췄을 때, 무엇을 먼저 살리고, 어디서 어떻게 이어 가며, 언제까지 정상으로 돌아오는가**를 미리 정하고 시험하는 하위 영역이다.
기술 구조가 아무리 견고해도 건물 출입 불가, 핵심 공급자 중단, 대규모 랜섬웨어처럼 업무 전체가 흔들리는 상황은 생긴다. 이때 필요한 것은 사고 중에 처음 내리는 판단이 아니라 미리 합의하고 연습한 우선순위·전략·절차다.
중심 질문은 **업무가 감당할 수 있는 중단 한계를 알고, 그 안에 복구할 수 있는 전략과 계획을 갖추었으며, 그것이 실제로 동작함을 시험으로 확인했는가**다.

> **구분 주의**: 장애에도 버티고 공격자가 지울 수 없는 백업·격리 복구 환경(Isolated Recovery Environment)을 만드는 **기술 설계**는 [Resilience & Recovery](../security-architecture/resilience-recovery.md)에, 보안 사고(Security Incident)의 탐지·격리·근절은 [Incident Response](../security-operations/incident-response.md)에 있다.
> 이 영역은 그 위에서 **어떤 업무를 얼마 안에 되살려야 하는지 정하고, 그에 맞는 복구 전략(Recovery Strategy)·계획·조직·시험을 갖추는 일**을 다룬다.

---

## 1. 업무 연속성 지도

### 1.1 프로그램 → 분석 → 전략 → 계획 → 시험 → 개선

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 프로그램 (Program) | 누가 책임지고, 어디까지 다루는가? | 경영진 후원(Executive Sponsorship), 정책·범위, 역할과 조직, 계획 체계(업무 연속성·재해 복구(DR:Disaster Recovery)·위기 소통(Crisis Communications) 등) | [01](business-continuity-fundamentals.md) |
| 분석 (Analysis) | 무엇이 멈추면 안 되고, 얼마나 버틸 수 있는가? | 업무 영향 분석(BIA:Business Impact Analysis), 중단 한계와 복구 목표, 중요 자원, 외부 의존성, 연속성 관점의 위험 평가(Risk Assessment) | [02](business-impact-analysis.md) |
| 전략 (Strategy) | 어디서, 무엇으로 이어 가는가? | 백업 저장 전략, 대체 시설(Alternate Site, 복구 사이트)과 상호 지원 협약(Reciprocal Agreement), 다중 처리 사이트(Multiple Processing Sites), 고가용성(HA:High Availability)·내결함성(Fault Tolerance)의 선택, 비용과 복구 목표의 균형 | [03](recovery-strategies.md) |
| 계획 (Plan) | 사고가 나면 누가 무엇을 하는가? | 계획 발동(Plan Activation), 비상 대응(Emergency Response)과의 연계, 대응 조직과 인원, 소통 방법, 피해 평가(Damage Assessment), 복구와 원래 환경으로의 복귀, 교육과 인식, 교훈 | [04](bc-dr-plans.md) |
| 시험 (Testing·Exercise) | 계획이 실제로 동작하는가? | 계획 문서 검토, 토론형 훈련(Tabletop·Walk-through), 모의 훈련(Simulation), 실제 전환 시험(Parallel·Full Interruption), 시험 결과 소통 | [05](bc-dr-testing-exercises.md) |
| 개선 (Improvement) | 바뀐 환경에 계획이 맞는가? | 시험·실제 사고의 교훈 반영, 변경 시 재검토, 계획 유지 관리 | [04](bc-dr-plans.md), [05](bc-dr-testing-exercises.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["프로그램<br>정책·범위·역할"] --> B["분석<br>BIA·의존성"]
    B --> C["전략<br>복구 방식·사이트"]
    C --> D["계획<br>절차·조직·소통"]
    D --> E["시험·훈련<br>검증"]
    E --- N(["교훈·조직·시스템<br>변경 시 재검토"]) --> B
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N aux
```

텍스트 설명: 경영진이 정책과 범위를 정하고 책임 조직을 세운 뒤, 업무 영향 분석으로 중요 업무와 중단 한계, 복구 목표를 정한다. 그 목표를 비용 안에서 충족할 복구 전략을 고르고, 전략을 실행할 절차·조직·소통 방법을 계획으로 문서화한다.
계획은 시험과 훈련으로 확인하며, 시험 결과와 실제 사고의 교훈, 조직·시스템·공급자의 변경이 생기면 분석부터 다시 본다. 이 그림은 설명용 개념 모델이며, 특정 표준의 고정 단계가 아니다.

### 1.2 업무 연속성, 재해 복구, 사고 대응, 위기 관리

같은 사고에서도 네 활동은 목적과 대상이 다르고, 서로 연계되어 동시에 움직인다.

| 활동 | 목적 | 주 대상 | 문서 |
|------|------|---------|:---:|
| 업무 연속성 (BC:Business Continuity) | 중단 상황에서도 핵심 제품·서비스와 업무 활동을 허용 가능한 수준으로 유지하거나 재개함. 관리 체계로서는 중단에 대한 준비·대응·복구 전반을 포함 | 업무 프로세스·인력·시설·공급자 | [01](business-continuity-fundamentals.md), [04](bc-dr-plans.md) |
| 재해 복구 (DR) | 재해나 중대한 장애 이후 IT 시스템·데이터·인프라 등 필요한 자원을 복구함 | 시스템·데이터·데이터센터 | [03](recovery-strategies.md), [04](bc-dr-plans.md) |
| 사고 대응 (Incident Response) | 사고를 탐지·분석하고, 확산을 막고, 원인을 없앰. 보안 사고 외 사고까지 다룰지는 조직의 대응 체계에 따라 다름 | 침해된 시스템·계정·데이터 | [Incident Response](../security-operations/incident-response.md) |
| 위기 관리 (Crisis Management) | 조직 차원의 중대한 위기에서 경영진의 판단·우선순위 결정과 이해관계자·대외 소통을 조정 | 경영 판단·평판·이해관계자 | [01](business-continuity-fundamentals.md), [04](bc-dr-plans.md) |

- 랜섬웨어 사고라면 사고 대응이 침해 범위 확인·확산 방지·근절을 맡고, 재해 복구는 백업과 복원 대상의 무결성(Integrity)을 확인한 뒤 신뢰할 수 있는 환경에서 시스템과 데이터를 복원한다. 업무 연속성 계획은 수작업, 대체 경로, 대체 인력·시설·공급자 같은 대체 자원으로 핵심 업무를 허용 가능한 수준으로 유지하고, 위기 관리는 경영진의 의사결정과 대내외 소통을 조정한다.
- 업무 연속성과 재해 복구는 상하 관계라기보다 서로 연계되는 영역이다. 재해 복구는 업무 연속성 전략을 뒷받침하는 중요한 수단이지만, 업무 연속성이 재해 복구만을 뜻하지는 않는다.
- 용어와 계획의 경계는 표준과 조직마다 다르다. 위 구분은 설명을 위한 일반적인 나눔이다. 실제 조직에서는 역할과 계획이 겹치며, 반드시 네 개의 독립된 조직이나 계획으로 나뉘지는 않는다. 각 표준의 계획 유형 정의는 01에서 다룬다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 업무 연속성과의 관계 |
|-----------|---------------------|
| [Security Architecture](../security-architecture/README.md) | 복구 목표를 충족하는 가용성(Availability) 설계·백업 격리·복구 설계 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| [Security Operations](../security-operations/README.md) | 사고 탐지와 대응, 사고에서 재해 복구로 넘어가는 시점 → [Incident Response](../security-operations/incident-response.md) |
| [Governance, Risk & Compliance](../governance-risk-compliance/README.md) | 연속성 정책과 경영진 책임, 공급자의 연속성 요구와 계약, 업종별 규제 요구, 감사 → [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md), [Compliance & Audit](../governance-risk-compliance/compliance-audit.md) |
| [Threat Modeling](../threat-modeling/README.md) | 중단을 일으키는 위협과 위험의 평가·처리 → [Risk Assessment](../threat-modeling/risk-assessment.md), [Risk Treatment](../threat-modeling/risk-treatment.md) |
| [Asset & Data Security](../asset-data-security/README.md) | 중요 업무가 의존하는 자산 목록(Asset Inventory), 백업·복제본의 보존과 삭제 → [Asset & Data Security Fundamentals](../asset-data-security/asset-data-fundamentals.md), [Data Retention & Disposal](../asset-data-security/data-retention-disposal.md) |
| [Cryptography](../cryptography/README.md) | 복구에 필요한 키의 백업과 복구 → [Key Management](../cryptography/key-management.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Business Continuity Fundamentals](business-continuity-fundamentals.md) | 업무 연속성·재해 복구·사고 대응·위기 관리의 관계, 업무 연속성 관리 프로그램(정책·범위·경영진 후원·역할), 계획 체계와 계획 유형, 업무 연속성 수명주기, 법·규제·계약상 요구의 위치 | 핵심 |
| 02 | [Business Impact Analysis](business-impact-analysis.md) | 업무 영향 분석의 절차, 중요 업무와 지원 자원 식별, 영향 기준(재무·법·평판·안전), 중단 한계와 복구 목표의 도출(MTD:Maximum Tolerable Downtime·RTO:Recovery Time Objective·RPO:Recovery Point Objective 관계), 복구 우선순위(Recovery Priorities), 외부 의존성(공급자·클라우드·통신·전력)과 집중 위험(Concentration Risk), 위험 평가와의 차이 | 핵심 |
| 03 | [Recovery Strategies](recovery-strategies.md) | 백업 저장 전략(온사이트·오프사이트·클라우드, 백업 방식과 주기), 대체 시설(Cold·Warm·Hot·Mobile Site 등)과 상호 지원 협약(Reciprocal Agreement)·자원과 처리 용량 확보 협약, 다중 처리 사이트, 고가용성·QoS(Quality of Service)·내결함성의 선택, 인력·시설·공급자 대체 전략, 비용과 복구 목표의 균형 | 핵심 |
| 04 | [BC & DR Plans](bc-dr-plans.md) | 업무 연속성 계획과 재해 복구 계획의 구성, 계획 발동과 선언 기준, 비상 대응·인명 안전(Life Safety) 계획과의 연계, 대응 조직·인원·대체자, 소통 방법과 연락 체계, 피해 평가, 복구·복원과 원래 환경으로의 복귀(실무 용어 Failback), 교육과 인식, 교훈과 계획 유지 관리 | 핵심 |
| 05 | [BC & DR Testing & Exercises](bc-dr-testing-exercises.md) | 시험·훈련·연습의 구분, 시험 방법의 분류(계획 문서 검토(Read-through·Checklist), 토론형 Tabletop·Walk-through, Simulation, 실제 전환을 수반하는 Parallel·Full Interruption)와 운영 영향·위험·비용, 자료마다 다른 분류 수준, 시험 계획(목표·범위·안전장치·성공 기준), 결과 기록과 이해관계자·규제 기관 소통, 개선 반영 | 핵심 |
| 06 | [Business Continuity in Practice](business-continuity-in-practice.md) | Web·Cloud·5G·AI의 연속성 적용, 클라우드 사업자 장애와 공동 책임(Shared Responsibility), 점검 방법 | 확장 |

- **핵심 과정(01~05)**: 프로그램을 세우고, 업무 영향과 복구 목표를 정하고, 목표를 충족할 전략을 고르고, 계획으로 문서화하고, 시험으로 확인하는 흐름을 다룬다.
- **확장 과정(06)**: 영역별 적용과 점검으로 잇는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 복구 목표(MTD·RTO·RPO) | [Resilience & Recovery 2.3 목표 시간과 목표 시점](../security-architecture/resilience-recovery.md#23-목표-시간과-목표-시점)은 용어와 설계 입력으로서의 의미, 02는 업무 영향 분석에서 값을 도출·합의하는 방법과 시스템 간 의존 관계 반영 |
| 백업 | [Resilience & Recovery 3.2 백업과 격리](../security-architecture/resilience-recovery.md#32-백업과-격리)는 공격자가 지울 수 없게 하는 격리·변경 불가·자격 증명(Credential) 분리, 03은 복구 목표에 맞는 저장 위치·방식·주기의 선택, [Data Retention & Disposal](../asset-data-security/data-retention-disposal.md)은 백업의 보존 기간(Retention Period)과 삭제 |
| 가용성 설계 | [Resilience & Recovery 3.1 가용성 설계](../security-architecture/resilience-recovery.md#31-가용성-설계)는 이중화(Redundancy)·기능 축소(Graceful Degradation)·차단기(Circuit Breaker) 같은 설계 패턴, 03은 복구 전략으로서 어느 수준의 가용성을 고를지와 비용 |
| 복구 절차 | [Resilience & Recovery 3.3 복구 설계](../security-architecture/resilience-recovery.md#33-복구-설계)는 침해 후 신뢰할 수 있는 상태로 재구축하는 기술 순서, 04는 계획 발동·조직·소통·정상 복귀를 포함한 조직의 절차 |
| 사고 대응 | [Incident Response](../security-operations/incident-response.md)는 보안 사고의 분석·격리·근절과 증거 보존(Evidence Preservation), 04는 사고가 업무 중단으로 커질 때의 계획 발동과 재해 복구로의 전환 |
| 시험 | [Resilience & Recovery 3.6 복원력 시험](../security-architecture/resilience-recovery.md#36-복원력-시험)은 복원·전환·장애 주입(Fault Injection) 같은 기술 시험, 05는 계획 전체와 조직을 대상으로 하는 시험·훈련 프로그램 |
| 공급자 | [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)는 공급자 위험 평가·계약·지속적 모니터링(Continuous Monitoring), 02는 업무가 의존하는 공급자의 식별과 집중 위험, 03은 대체 공급자 전략 |
| 교육 | [Security Awareness & Training](../governance-risk-compliance/security-awareness-training.md)은 교육 프로그램 일반, 04는 계획 역할자에 대한 연속성 교육과 인식 |
| 비상 대응과 인명 안전 | 대피·시설 비상 관리·근무자 안전의 구체적 절차는 [Physical Security](../physical-security/README.md). 이 영역도 인명 안전을 최우선 전제로 두며, 안전 확보 이후의 업무 지속·복구와 함께 비상 대응에서 업무 재개로 넘어가는 연계(직원 연락, 대체 근무 장소)를 다룬다 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>프로그램·계획 체계"] --> B["02<br>업무 영향 분석"]
    B --> C["03<br>복구 전략"]
    C --> D["04<br>BC·DR 계획"]
    D --> E["05<br>시험·훈련"]
    E --> F["06<br>실무 적용"]
```

텍스트 설명: 01에서 책임과 범위, 계획 체계를 정해야 02에서 분석 대상과 영향 기준을 정할 수 있다. 02의 복구 목표와 우선순위는 03의 전략 선택 기준이 되고, 03에서 고른 전략은 04의 계획으로 실행 절차가 된다. 05에서 계획을 시험해 고칠 점을 찾고, 06에서 영역별 적용과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **누가, 어디까지** — 프로그램과 계획 체계 (01)
2. **무엇을 얼마 안에** — 업무 영향 분석과 복구 목표 (02)
3. **어떻게 이어 가나** — 복구 전략 (03)
4. **사고 때 누가 무엇을** — 계획과 절차 (04)
5. **정말 되는가** — 시험과 훈련 (05)
6. **실제 적용** — 영역별 적용과 점검 (06)

---

## 3. 기준 표준

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 업무 연속성 관리 체계 | *ISO 22301* — 업무 연속성 관리 체계(BCMS:Business Continuity Management System)의 요구사항. 조직의 BCMS 적합성 평가와 인증 심사의 기준으로 쓰인다. 인증 취득은 표준 자체의 의무가 아니며, 인증서는 ISO가 아니라 인증 기관이 발급한다. 유료 표준 | [01](business-continuity-fundamentals.md)~[05](bc-dr-testing-exercises.md) |
| 업무 연속성 관리 지침 | *ISO 22313* — *ISO 22301* 적용을 위한 지침. 유료 표준 | [01](business-continuity-fundamentals.md)~[05](bc-dr-testing-exercises.md) |
| 업무 영향 분석 | *ISO/TS 22317* — 업무 영향 분석 지침. 하나의 획일적인 절차를 강제하지 않는다. 유료 표준 | [02](business-impact-analysis.md) |
| ICT 연속성 준비 | *ISO/IEC 27031* — 업무 연속성을 위한 ICT(Information and Communication Technology) 준비(IRBC:ICT Readiness for Business Continuity) 지침. ICT가 업무 연속성 목표를 지원하도록 준비하는 방법을 다룬다. 유료 표준 | [03](recovery-strategies.md), [04](bc-dr-plans.md) |
| 정보보안 통제 | *ISO/IEC 27002:2022* — 통제 "Information security during disruption"(중단 중에도 적절한 정보보안 수준 유지)과 "ICT readiness for business continuity"(업무 연속성 목표에 따른 ICT 준비의 계획·구현·유지·시험) 등의 통제 지침. 유료 표준 | [01](business-continuity-fundamentals.md), [03](recovery-strategies.md) |
| 정보 시스템 비상 계획 | *NIST SP 800-34 Rev. 1* — 미국 연방 정보 시스템의 비상 계획(Contingency Planning) 지침. 계획 유형, 업무 영향 분석, 예방 통제, 복구 전략, 계획 작성, 시험·훈련·유지 관리의 틀. 오래된 정식판 | [01](business-continuity-fundamentals.md)~[05](bc-dr-testing-exercises.md) |
| 시험·교육·훈련 | *NIST SP 800-84* — IT 계획과 역량을 위한 시험·교육·훈련(TT&E:Test, Training, and Exercise) 프로그램의 설계·개발·수행·평가 지침. 오래된 정식판 | [05](bc-dr-testing-exercises.md) |
| 사이버 사고 복구(Cybersecurity Event Recovery) | *NIST SP 800-184* — 사이버 사고 이후 복구 계획, 플레이북 개발, 시험, 개선 | [04](bc-dr-plans.md) |
| 사이버보안 프레임워크 | NIST CSF(Cybersecurity Framework) 2.0 — 사고로 영향을 받은 자산과 운영을 복원하는 복구(Recover) 기능. 사고 복구 계획 실행(복원 전 백업 무결성 확인 포함)과 복구 소통 | [04](bc-dr-plans.md) |

- 표준마다 성격이 다르다. *ISO 22301*은 인증 가능한 관리 체계 요구사항이고, *ISO 22313*·*ISO/TS 22317*·*ISO/IEC 27031*은 지침이다. *NIST SP 800-34 Rev. 1*·*SP 800-84*는 미국 연방 기관과 정보 시스템을 대상으로 한 지침이다. 민간 조직도 계획·시험의 틀로 참고할 수 있지만, 연방 기관에 대한 적용 맥락과는 구분한다.
- 비슷한 개념도 표준마다 용어와 정의가 다르다. *NIST SP 800-34 Rev. 1*은 업무 프로세스 중단을 조직이 감당할 수 있는 최대 시간을 MTD로, ISO 업무 연속성 분야는 제품·서비스 제공 활동의 중단이 받아들일 수 없는 영향을 일으키기 전까지의 최대 기간을 MTPD(Maximum Tolerable Period of Disruption)로 쓴다. 두 용어는 업무 중단을 허용할 수 있는 최대 시간이라는 실무적 목적에서 비슷하지만, 정의와 적용 맥락이 완전히 같다고 단정하지 않는다. 문서에서는 표준을 밝히고 용어를 섞지 않는다.
- 금융·통신·공공 등 업종에 따라 연속성 계획과 시험을 요구하는 법·감독 규정이나 감독 기관 지침이 따로 있을 수 있다. 법령·감독 규정에 따른 의무와 감독 기관 지침·업계 권고에 따른 기대 사항은 구분하며, 같은 업종이라도 모든 사업자에게 같은 의무가 있는 것은 아니다. 적용 대상과 요구 수준은 업종과 국가마다 다르므로 01에서 구조만 다루고, 법·규제 일반은 [Legal, Regulatory & Investigations](../governance-risk-compliance/legal-regulatory-investigations.md)에 있다.
- 유료 표준(ISO 등)은 원문을 옮기지 않고 명칭·역할·공개 요약만 쓴다.
- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **가용성 설계 패턴, 백업 격리·변경 불가 저장(Immutable Storage), 침해 후 재구축 순서, 랜섬웨어 대비 구조, 장애 시 안전한 동작** → [Resilience & Recovery](../security-architecture/resilience-recovery.md)
- **보안 사고의 탐지·분석·격리·근절, 디지털 포렌식(Digital Forensics)과 증거 보존** → [Incident Response](../security-operations/incident-response.md)
- **개별 위험의 식별·평가·점수·처리** → [Risk Assessment](../threat-modeling/risk-assessment.md), [Risk Treatment](../threat-modeling/risk-treatment.md)
- **공급자 위험 평가, 계약 조항, 지속적 모니터링** → [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)
- **백업·복제본의 보존 기간과 삭제** → [Data Retention & Disposal](../asset-data-security/data-retention-disposal.md)
- **키 백업과 복구** → [Key Management](../cryptography/key-management.md)
- **시설 설계, 전원·공조·화재 대비, 대피·시설 비상 관리의 구체적 절차** → [Physical Security](../physical-security/README.md). 인명 안전을 최우선 전제로 두는 것과 비상 대응에서 업무 재개로의 연계는 이 영역에서도 다룬다
- **네트워크 이중화 구성과 프로토콜** → [Network Security](../network-security/README.md)
- **클라우드 사업자별 가용 영역(Availability Zone)·지역 구성과 백업 서비스 상세** → [Cloud Security](../../cloud-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 업무 연속성 개념 |
|------|--------------------------|
| Cloud | 고객은 일반적으로 업무별 복구 목표(RTO·RPO), 데이터 백업·복구 정책과 시험, 사업자 장애 시 대체 경로를 정한다. 데이터와 신원(Identity) 관리 책임은 서비스 유형과 관계없이 고객에게 남고, 그 밖의 책임 범위는 IaaS(Infrastructure as a Service)·PaaS(Platform as a Service)·SaaS(Software as a Service)와 서비스마다 다르다. 가용 영역·다중 지역 배포(Multi-Region Deployment)·백업은 사업자가 기능을 제공해도 고객이 요구에 맞게 선택·구성해야 하며, 구성 오류, 데이터 손상, 계정 침해, 사업자 공통 장애와 지역 단위 장애까지 해결하지는 않는다. 사업자의 연속성 역량은 계약·SLA(Service Level Agreement)·공개 보증 보고서(Assurance Report)로 확인하되, 계약상 복구 약정과 실제 기술적 복구 능력은 구분한다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 망 장애·재난 시 통신 서비스의 지속, 코어 NF(Network Function)의 지역 이중화, 운영관리망과 공급자 지원 체계의 연속성 → [5G Security](../../5g-security/README.md) |
| AI | 외부 모델 서비스 의존과 대체 경로, 모델·학습 데이터(Training Data)·설정의 복구, 오염된 모델을 되돌리는 절차 → [AI Security](../../ai-security/README.md) |
| Web·개발 | 배포 파이프라인과 코드 저장소의 복구, 외부 API 의존의 장애 대비 → [Secure Development](../secure-development/README.md) |
