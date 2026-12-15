# AI Governance & Risk (AI 거버넌스·위험 관리)

> 약어: AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, RMF=Risk Management Framework, ISO=국제표준화기구, IEC=국제전기기술위원회, EU=유럽연합, GDPR=General Data Protection Regulation, LLM=Large Language Model, HITL=Human-in-the-Loop, HOTL=Human-on-the-Loop, SBOM=Software Bill of Materials

AI 시스템을 **누가, 어떤 기준으로, 어떤 위험을 감수하며 쓰는지**를 조직이 정하고 운영하는 방법을 다루는 하위 영역이다. 위협과 방어 기술은 [LLM Security](../llm-security/README.md)와 [ML Security](../ml-security/README.md)가, 시험 방법은 [AI Security Assessment](../ai-security-assessment/README.md)가 다룬다. 이 영역은 그 위에서 **정책·역할·위험 평가(Risk Assessment)·규제 대응·감독·감사**를 하나의 체계로 묶는다.
중심 질문은 **어떤 AI를 어디에 쓰고 있는가, 그 AI의 위험을 누가 어떤 기준으로 판단하는가, 법과 표준이 조직에 무엇을 요구하며 그 요구를 어떻게 증명하는가**다.
AI 거버넌스는 일반 IT·기업 거버넌스와 분리된 별개의 체계가 아니라, 기존 거버넌스에 AI 시스템의 특성과 영향에 관한 감독·책임·위험 관리 요소를 더한 확장이다. 그래서 이 영역은 [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)를 기반으로, 전통적인 IT 시스템과 비교해 AI에서 중요성이 커지는 특성(학습 데이터(Training Data)와 모델의 변화, 확률적 동작과 출력 변동성, 다양한 수준의 자율성, 사람의 판단과 AI 출력의 상호작용, 개인·사회에 미치는 영향)만 더한다. *NIST AI RMF*는 AI 위험을 기술 요소만이 아니라 사회적 맥락과 인간 행동이 결합된 사회기술적(socio-technical) 위험으로 보며, AI 위험 관리를 조직의 전사적 위험 관리(Enterprise Risk Management)에 통합하도록 권한다.

> **구분 주의**: Responsible AI 원칙의 개념 설명은 [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md)에 있다. 이 영역은 그 원칙을 조직의 정책·평가·감독·감사로 옮기는 방법을 다룬다. 법적 요구는 **관할(어느 나라·지역의 법인가)·적용 대상(누구에게, 어떤 조건에서)·의무 주체(누가 의무를 지는가)** 를 붙여 쓰며, 표준과 지침은 법적 의무와 구분한다.

---

## 1. AI 거버넌스 지도

### 1.1 AI 거버넌스가 정하는 것

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["법·표준<br>요구"] --> B["정책·역할<br>사용 승인"]
    B --> C["위험·영향<br>평가"]
    C --> D["통제<br>기술·운영"]
    D --> E["감독·감사<br>증거"]
    E --> F["개선<br>재평가"]
    F --> B
```

텍스트 설명: 법과 표준의 요구에서 출발해 조직의 정책·역할·사용 승인 기준을 세우고, 위험·영향 평가(Impact Assessment)로 AI 사용 사례의 등급을 정한다. 등급에 맞는 기술·운영 통제를 두고, 사람의 감독과 감사로 증거를 남기며, 그 결과로 정책과 평가를 개선하고 재평가한다.

| 질문 | 다루는 내용 | 문서 |
|------|-----------|:---:|
| 우리 조직에서 AI 거버넌스는 무엇이 다른가? | 일반 IT 거버넌스와의 차이, 정책·표준·절차, AI 사용 사례 목록, 역할, 그림자 AI(Shadow AI) | [01](ai-governance-fundamentals.md) |
| 위험을 어떤 틀로 관리하는가? | *NIST AI RMF*의 네 기능, 생성형 AI(Generative AI) 프로파일 | [02](nist-ai-rmf.md) |
| 관리체계(Management System)로 운영하고 인증받으려면? | *ISO/IEC 42001*, 관련 표준과의 관계 | [03](iso-iec-42001-ai-management-system.md) |
| 법은 무엇을 요구하는가? | EU AI Act와 주요 관할의 규제, 개인정보 보호법과의 관계, 의무 주체 | [04](ai-regulation-landscape.md) |
| 위험은 어떻게 평가하고 등급을 매기는가? | 사용 사례 위험 등급, 영향 평가, 위험 처리(Risk Treatment), 재평가 계기 | [05](ai-risk-impact-assessment.md) |
| 공정성(Fairness)·투명성(Transparency)은 어떻게 다루는가? | 편향 완화, 설명 가능성(Explainability), 모델 문서, 합성 콘텐츠(Synthetic Content) 표시 | [06](responsible-ai-fairness-transparency.md) |
| 사람은 어디서 어떻게 감독하는가? | HITL·HOTL, 개입·승인 권한, 거버넌스 산출물, 감사 | [07](human-oversight-accountability-audit.md) |
| 학습 데이터·저작권·개인정보는? | 규제 대상 데이터, 지식재산(Intellectual Property), 파생 데이터(Derived Data), 보존·삭제, 동의 | [08](ai-data-privacy-ip-governance.md) |
| 외부 AI와 공급망(Supply Chain)은? | 제3자 실사(Due Diligence), 계약·SLA, 구성요소 목록(Bill of Materials), 공동 책임(Shared Responsibility) | [09](ai-third-party-supply-chain-governance.md) |
| 실제 조직에는 어떻게 적용·점검하는가? | 정책 운영, 교육, 점검 절차, 발견사항(Findings) 정리 | [10](ai-governance-in-practice.md) |

### 1.2 틀의 역할 구분

AI 거버넌스에 쓰이는 자료는 성격이 다르다. 역할을 구분하지 않으면 지침을 법처럼, 법을 지침처럼 읽게 된다.

| 구분 | 예 | 성격 | 이 영역에서의 쓰임 |
|------|----|------|-----------------|
| 법·규제 | EU AI Act, GDPR, 각국 개인정보 보호법 | 관할·적용 대상·의무 주체가 정해진 법적 의무. 단순한 영토 내 적용에 한정되지 않고 EU 밖 사업자에게 적용되는 조건을 두는 법도 있음 | [04](ai-regulation-landscape.md), [08](ai-data-privacy-ip-governance.md) |
| 위험 관리 프레임워크(Risk Management Framework) | *NIST AI RMF*, *NIST AI 600-1*(생성형 AI 프로파일) | 자발적 프레임워크. 자체적인 적합성 인증 제도나 인증 요구사항을 규정하지 않으며, 조직이 내부 위험 관리 체계나 평가 기준을 설계하는 데 활용 | [02](nist-ai-rmf.md) |
| 관리체계 표준 | *ISO/IEC 42001* | 조직의 AI 관리체계 요구사항. 독립된 인증기관(Certification Body)을 통해 인증받을 수 있으나 인증이 의무는 아님. 인증기관에 대한 요구사항은 *ISO/IEC 42006* | [03](iso-iec-42001-ai-management-system.md) |
| 위험 관리 지침 표준 | *ISO/IEC 23894* | AI 위험 관리 방법과 프로세스에 관한 지침을 제공하는 국제표준. *ISO/IEC 42001*과 같은 인증 가능한 관리체계 요구사항 표준은 아님(이 문서 자체가 인증의 기준이 아니라는 뜻) | [02](nist-ai-rmf.md), [03](iso-iec-42001-ai-management-system.md) |
| 개념·용어·조직 거버넌스·영향 평가 표준 | *ISO/IEC 22989*(개념·용어), *ISO/IEC 38507*(조직 통치기구(Governing Body)의 AI 활용 감독 지침), *ISO/IEC 42005*(AI 시스템 영향 평가 지침) | 이 지식베이스가 역할별로 묶은 분류이며 ISO/IEC의 공식 분류가 아님 | [01](ai-governance-fundamentals.md), [03](iso-iec-42001-ai-management-system.md), [05](ai-risk-impact-assessment.md) |
| 수명주기·데이터 표준 | *ISO/IEC 5338*(AI 시스템 수명주기 프로세스(Life Cycle Processes)), *ISO/IEC 8183*(AI 데이터 수명주기(Data Lifecycle) 프레임워크), *ISO/IEC 5259* 시리즈(AI 데이터 품질) | 관리체계(*ISO/IEC 42001*)가 정한 요구를 실제 개발·운영 프로세스와 데이터 관리에 연결하는 국제표준. *ISO/IEC 5259* 시리즈 중 일부 파트는 요구사항을 포함하므로 파트별로 성격을 확인 | [03](iso-iec-42001-ai-management-system.md), [08](ai-data-privacy-ip-governance.md) |
| 보안 검증 기준 | OWASP AISVS | OWASP 커뮤니티 기반의 AI 보안 검증 요구사항 카탈로그. AI 거버넌스 전체를 포괄하거나 법정 인증 기준인 것은 아님 | [AI Security Assessment](../ai-security-assessment/ai-security-verification-standard.md) |
| 내부 정책 | 사용 정책, 승인 절차, 위험 등급 기준 | 조직이 정함 | [01](ai-governance-fundamentals.md), [05](ai-risk-impact-assessment.md), [10](ai-governance-in-practice.md) |

- 지침이나 국제표준을 적용했다는 사실만으로 관련 법률의 모든 의무가 **자동으로 충족되지는 않는다.** 다만 법령이 특정 표준에 법적 효과를 부여하는 경우(예: EU AI Act의 조화표준(Harmonised Standards) 준수에 따른 적합성 추정(Presumption of Conformity))에는 그 범위에서 효과가 생길 수 있다. 이때도 표준이 조화표준으로 지정되어 공식 게재되었는지, 적용 범위가 해당 요구사항을 포함하는지를 확인한다. 반대로 법이 관리체계의 도입을 직접 요구하지 않아도 조직은 *ISO/IEC 42001* 같은 관리체계 표준을 자발적으로 채택해 운영할 수 있다.
- 법령이 특정 주체에게 부과한 의무와 법적 지위는 계약만으로 임의로 바꿀 수 없다. 다만 해당 법령이 허용하는 범위에서는 계약으로 업무 수행·책임 분담·일부 의무의 배분을 정할 수 있다(예: EU AI Act는 유통자(Distributor)·수입자(Importer)·배포자(Deployer) 또는 제3자가 이미 출시된 고위험 AI 시스템(High-risk AI System)에 자기 이름이나 상표를 붙이는 특정 상황에서 계약상 의무의 다른 배분을 명시적으로 고려한다. 이 예외를 모든 제공자(Provider)·배포자 의무의 포괄적 계약 이전으로 확대하지 않으며, 실질적 변경(Substantial Modification)이나 의도된 목적(Intended Purpose) 변경으로 제공자 지위가 생기는 경우는 별도 요건을 본다. GDPR은 컨트롤러와 프로세서 사이의 위탁 계약을 두면서 프로세서에게도 직접 의무를 부과하고 손해배상 책임을 각각의 요건에 따라 정한다). 계약상 배분이 규제기관이나 정보주체(Data Subject) 같은 제3자에 대한 법정 책임을 언제나 대체하지는 않는다. 각 법령의 역할 정의와 예외 조항에 따라 따로 판단하며 다른 관할로 일반화하지 않는다 → 04.

### 1.3 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 보안 거버넌스 | [Security Governance Fundamentals](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md) | AI 사용 승인 기준, AI 위험 소유자(Risk Owner), 사람의 감독 범위 |
| 정책 체계 | [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md) | AI 사용 정책·표준·절차 |
| 위험 관리 | [Risk Management Program](../../security-fundamentals/governance-risk-compliance/risk-management-program.md), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md) | AI 고유 위험(편향, 비결정성(Non-determinism), 모델 변경)과 영향 평가 |
| 준수·감사 | [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) | 편향·드리프트(Drift)·업무 성과까지 포함하는 AI 감사 |
| 개인정보 | [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) | 학습 데이터와 모델에서의 개인정보, 삭제 요구 |
| 제3자 위험(Third-Party Risk) | [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) | 외부 AI 서비스·모델 공급망 |
| 교육 | [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md) | AI 운영자 역량과 AI 윤리·보안 교육 |

### 1.4 다른 AI 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [AI Security Fundamentals](../fundamentals/README.md) | 구조·위협 모델, Responsible AI 원칙의 개념 |
| [LLM Security](../llm-security/README.md) | 거버넌스가 통제를 요구하는 위협 목록 |
| [ML Security](../ml-security/README.md) | 같은 목적의 기술 방어와 한계 |
| [AI Security Assessment](../ai-security-assessment/README.md) | 이 영역의 요구를 점검하고 보고하는 방법 |
| [AI Infrastructure Security](../ai-infrastructure-security/README.md) | 거버넌스가 요구하는 모델·서빙·공급망 통제의 기술 구현 |
| [Telecom AI Security](../telecom-ai-security/README.md) | 통신망 AI의 규제·위험 관리 교차 참조 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [AI Governance Fundamentals](ai-governance-fundamentals.md) | AI 거버넌스와 일반 IT 거버넌스의 차이, 조직 통치기구의 AI 감독(*ISO/IEC 38507*), 정책·표준·절차, AI 사용 사례 목록, 조직 역할, 그림자 AI(Shadow AI) | 핵심 |
| 02 | [NIST AI Risk Management Framework](nist-ai-rmf.md) | *NIST AI RMF 1.0*의 Govern·Map·Measure·Manage, 생성형 AI 프로파일, 적용 방법과 한계 | 핵심 |
| 03 | [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md) | AI 관리체계의 요구 구조, 인증과 인증기관 요구사항(*ISO/IEC 42006*), *ISO/IEC 23894*·*22989*와의 관계, AI 시스템 수명주기 프로세스(*ISO/IEC 5338*)와의 연결, *ISO/IEC 27001*과의 통합 | 핵심 |
| 04 | [AI Regulation Landscape](ai-regulation-landscape.md) | EU AI Act의 위험 기반(Risk-based) 구조·적용 범위(역외 적용(Extraterritorial Application) 조건 포함)·의무 주체, 계약상 의무 배분의 한계, 조화표준과 적합성 추정, 대한민국 인공지능기본법을 포함한 관할별 접근 유형, GDPR 등 개인정보 법과의 관계, 의무와 업무의 구분 | 핵심 |
| 05 | [AI Risk & Impact Assessment](ai-risk-impact-assessment.md) | 사용 사례 위험 등급, 영향 평가(*ISO/IEC 42005*, EU AI Act의 기본권 영향 평가(Fundamental Rights Impact Assessment), GDPR의 개인정보 영향 평가(Data Protection Impact Assessment)를 구분), 위험 정량화·매핑, 위험 처리, 재평가 계기 | 핵심 |
| 06 | [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) | 알고리즘 편향과 공정성 완화, 설명 가능성, 모델·데이터 문서, 시스템 영향, 합성 콘텐츠 표시 | 핵심 |
| 07 | [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) | HITL·HOTL, 개입·승인 권한, 거버넌스 산출물, 내부·외부 감사(External Audit) | 핵심 |
| 08 | [AI Data, Privacy & IP Governance](ai-data-privacy-ip-governance.md) | 규제·민감 데이터, 학습 데이터 지식재산, 파생 데이터, 데이터 수명주기·품질(*ISO/IEC 8183*·*5259*), 보존·삭제, 동의 | 확장 |
| 09 | [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md) | 외부 AI 실사, 구매 통제·SLA·사고 통지, 구성요소 목록(AIBOM), 공동 책임 | 확장 |
| 10 | [AI Governance in Practice](ai-governance-in-practice.md) | 정책 운영, 교육·역량, 점검 절차, 발견사항 정리 | 확장 |

- **핵심 과정(01~07)**: 모든 AI 사용 조직에 해당한다. 틀(02·03·04)을 이해하고, 위험 등급(05)과 감독(06·07)으로 운영한다.
- **확장 과정(08~10)**: 학습 데이터를 직접 다루거나 외부 AI를 도입하거나, 실제 조직에서 운영·점검하는 경우에 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 컨설턴트·점검자를 위한 "심화" 절로 나뉜다. 법·규제 문서(04, 08)는 관할·적용 대상·의무 주체를 먼저 정리한다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| Responsible AI 원칙 | 개념과 보안·안전 구분은 [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md), 조직 운영(평가·문서·감독)은 06·07 |
| AI 위협 위험 | 위협별 분석은 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), 조직 위험 등급·영향 평가는 05 |
| 위험 평가 방법 | 일반 방법은 [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), AI 사용 사례 등급과 영향 평가는 05 |
| 점검과 감사 | 점검 항목·시험·보고는 [AI Security Assessment](../ai-security-assessment/README.md), 감사 체계·산출물은 07 |
| 외부 모델·구성요소 | 보안 통제(Security Control)는 [LLM Supply Chain](../llm-security/llm-supply-chain.md), 계약·실사·책임 구조는 09 |
| 개인정보 | 일반 개념은 [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), AI 학습·모델 관점은 08 |
| 모델 삭제 요구 | 기술(머신 언러닝(Machine Unlearning))은 [ML Security in Practice 3.3 머신 언러닝](../ml-security/ml-security-in-practice.md#33-머신-언러닝), 거버넌스 판단은 08 |
| 정책 체계 | 일반은 [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md), AI 사용 정책은 01·10 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>NIST RMF"]
    A --> C["03<br>ISO 42001"]
    A --> D["04<br>규제"]
    B --> E["05<br>위험 평가"]
    C --> E
    D --> E
    E --> F["06<br>공정성"]
    E --> G["07<br>감독·감사"]
    E --> H["08<br>데이터"]
    E --> I["09<br>공급망"]
    F --> J["10<br>실무"]
    G --> J
    H --> J
    I --> J
```

텍스트 설명: 기초(01)가 용어와 조직 구조를 주고, 위험 관리 지침(02), 관리체계 표준(03), 규제(04)가 요구의 세 갈래를 보여 준다. 이들이 위험·영향 평가(05)로 모이고, 평가 결과가 공정성·투명성(06), 감독·감사(07), 데이터(08), 공급망(09)의 통제로 이어진다. 모두 실무(10)에서 정책 운영과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **조직 구조와 용어** — 일반 IT 거버넌스와의 차이, 사용 사례 목록 (01)
2. **요구의 세 갈래** — 지침(02), 관리체계(03), 법(04). 서로 대체하지 않는다
3. **위험 평가** — 사용 사례 등급과 영향 평가 (05)
4. **운영 통제** — 공정성·투명성(06), 감독·감사(07)
5. **필요에 따라** — 데이터(08), 공급망(09)
6. **실무 적용** — 정책 운영·교육·점검 (10)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| AI 위험 관리 | 자발적 프레임워크 | *NIST AI RMF 1.0* — 자체 적합성 인증 제도가 없는 위험 관리 틀(Govern·Map·Measure·Manage) | [02](nist-ai-rmf.md), [05](ai-risk-impact-assessment.md) |
| 생성형 AI 위험 | 프로파일 | *NIST AI 600-1* — *NIST AI RMF 1.0*의 생성형 AI 프로파일(대체 프레임워크가 아니라 보완 자료) | [02](nist-ai-rmf.md) |
| AI 조직 거버넌스 | 국제표준(조직 AI 거버넌스 지침) | *ISO/IEC 38507* — 조직의 AI 활용이 거버넌스에 미치는 영향과 통치기구의 감독 지침. 유료 표준 | [01](ai-governance-fundamentals.md) |
| AI 관리체계 | 국제표준(AI 관리체계 요구사항, 인증 가능) | *ISO/IEC 42001* — AI 관리체계 요구사항. 유료 표준이므로 명칭·역할·공개 요약만 인용 | [03](iso-iec-42001-ai-management-system.md) |
| AI 관리체계 심사·인증 | 국제표준(AIMS 인증기관 요구사항) | *ISO/IEC 42006* — *ISO/IEC 42001*에 따른 AI 관리체계 심사·인증을 수행하는 기관의 추가 요구사항. 조직의 관리체계 요구사항이 아니라 인증기관만을 대상으로 함. 유료 표준 | [03](iso-iec-42001-ai-management-system.md) |
| AI 위험 관리 지침 | 국제표준(AI 위험 관리 지침) | *ISO/IEC 23894* — AI 위험 관리 지침을 담은 국제표준. 인증 요구사항 표준이 아님. 유료 표준 | [03](iso-iec-42001-ai-management-system.md), [05](ai-risk-impact-assessment.md) |
| AI 개념·용어 | 국제표준(개념·용어) | *ISO/IEC 22989* — AI 개념과 용어를 정립하는 국제표준. 공개 열람이 가능한 판본이 제공될 수 있으나 저작권·재사용 조건은 따로 확인 | [01](ai-governance-fundamentals.md), [03](iso-iec-42001-ai-management-system.md) |
| AI 시스템 수명주기 | 국제표준(수명주기 프로세스) | *ISO/IEC 5338* — AI 시스템의 정의·통제·관리·실행·개선을 위한 수명주기 프로세스. 머신러닝 기반과 휴리스틱 기반 시스템을 포함. 유료 표준 | [03](iso-iec-42001-ai-management-system.md), [10](ai-governance-in-practice.md) |
| AI 데이터 수명주기 | 국제표준(데이터 수명주기 프레임워크) | *ISO/IEC 8183* — AI 시스템 수명주기 전반에서 데이터의 획득·생성·개발·배포·유지보수·폐기 단계를 정의 | [08](ai-data-privacy-ip-governance.md) |
| AI 데이터 품질 | 국제표준(데이터 품질 관리 시리즈) | *ISO/IEC 5259* 시리즈 — 개요·용어, 품질 측정, 품질 관리 요구사항·지침, 품질 프로세스 프레임워크, 품질 거버넌스 프레임워크. 파트마다 성격이 다름 | [08](ai-data-privacy-ip-governance.md) |
| AI 영향 평가 | 국제표준(AI 영향 평가 지침) | *ISO/IEC 42005* — AI 시스템이 개인·집단·사회에 미치는 영향의 평가 지침. 법적 영향 평가 의무와 구분. 유료 표준 | [05](ai-risk-impact-assessment.md) |
| 규제 | 법 | EU AI Act — EU의 법적 구속력이 있는 위험 기반 규정. EU에서 AI 시스템을 시장에 출시(Placing on the Market)하거나 서비스 개시(Putting into Service)하는 제공자는 소재지가 EU인지 제3국인지와 관계없이 적용 대상이 될 수 있고, 제3국에 소재한 제공자·배포자도 AI 시스템의 출력이 EU에서 사용되는 경우 등 적용 범위 조항의 조건에 따라 적용될 수 있음. 적용 대상과 의무 주체는 04에서 구분 | [04](ai-regulation-landscape.md) |
| 규제(대한민국) | 법 | 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」 — 인공지능사업자(개발사업자·이용사업자) 중심 구조. EU AI Act의 역할 체계와 일대일로 대응시키지 않음 | [04](ai-regulation-landscape.md) |
| 개인정보 | 법 | GDPR 등 각 관할의 개인정보 보호법. GDPR은 컨트롤러와 프로세서의 법적 지위와 직접 의무를 구분하며, 다른 관할의 법이 같은 역할·책임 체계를 갖는다고 일반화하지 않음 | [04](ai-regulation-landscape.md), [08](ai-data-privacy-ip-governance.md) |
| 보안 검증 | 커뮤니티 기반 검증 표준 | OWASP AISVS 1.01 — AI 시스템의 테스트 가능한 기술적 보안 요구사항(Security Requirements) 카탈로그. 개발 중인 판은 기준에서 제외하며 법적 지위나 국제표준과 같은 지위를 갖지 않음 | [07](human-oversight-accountability-audit.md), [10](ai-governance-in-practice.md) |

- 성격 열의 구분은 [AI Security Assessment 3. 기준 표준](../ai-security-assessment/README.md#3-기준-표준)과 같다. 지침의 권고와 표준의 요구사항을 법적 의무처럼 쓰지 않는다.
- 유료 표준(*ISO/IEC*)은 원문을 옮기지 않고 명칭·역할·공개 요약·공식 링크만 둔다.
- 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다. 공통 정의는 [AI Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **공격 기법과 기술 방어** → [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md)
- **위협 분류와 위협 모델링(Threat Modeling)** → [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- **점검 항목·시험·레드팀(Red Teaming)·보고서 양식** → [AI Security Assessment](../ai-security-assessment/README.md)
- **모델 서빙·저장소·공급망의 기술 통제** → [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **일반 IT 거버넌스·정책·위험·감사 개념** → [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)
- **통신망 AI 규제·위험 교차 참조** → [Telecom AI Security](../telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 AI 거버넌스 개념 |
|------|------------------------|
| Security Governance | AI 사용 승인 기준과 위험 소유자 → [Security Governance Fundamentals](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md) |
| Risk | AI 위험 평가와 점수화 → [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md) |
| Privacy | 학습 데이터·모델과 삭제 요구 → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |
| Cloud | 관리형 AI 서비스의 공동 책임과 규제 준수 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 통신망 AI의 위험 관리 → [O-RAN AI/ML 모델 포이즈닝](../../5g-security/security-risks/09-oran-security/README.md) |
