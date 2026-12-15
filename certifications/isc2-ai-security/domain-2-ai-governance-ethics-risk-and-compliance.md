# Domain 2. AI Governance, Ethics, Risk, and Compliance

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, ISO/IEC=국제표준화기구/국제전기기술위원회

ISC2 AI Security 파일럿 시험 Domain 2의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **조직이 AI를 누구의 책임 아래, 어떤 규칙과 위험 판단으로 쓰고, 그것을 어떻게 기록하고 확인하는가**를 다룬다. 기술 통제(Domain 3~6)가 무엇을 얼마나 강하게 할지는 이 도메인의 위험 등급과 정책에서 정해진다.
지식베이스에서는 [AI Governance](../../ai-security/ai-governance/README.md)가 이 도메인 전체를 다루고, 일반 거버넌스·위험 관리(Risk Management)·개인정보·감사의 기반은 [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md), 위험 평가(Risk Assessment)와 처리의 일반 원리는 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)이 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["2.1 거버넌스<br>법·표준·정책·목록·역할"] --> C["2.3 위험 관리<br>등급·영향 평가·처리"]
    B["2.2 원칙·윤리<br>공정성·설명·영향"] --> C
    C --> D["2.4 데이터·지식재산<br>민감 데이터·권리·삭제"]
    C --> E["2.5 제3자·공급망<br>실사·계약·목록"]
    C --> F["2.6 책임·감독·감사<br>권한·기록·감사"]
    F --> C
    G["2.7 교육·인식<br>역할별 역량·측정"] --> F
    A --> G
```

2.1에서 적용 법과 프레임워크를 파악하고, 정책과 AI 사용 사례 목록(Use Case Inventory), 책임 역할을 정한다. 2.2의 원칙은 무엇을 피해로 볼지를 정해 2.3의 위험 판단에 들어간다. 2.3은 사용 사례마다 위험 등급을 매기고 영향을 평가해 처리 방법을 정하며, 그 결과가 데이터와 권리(2.4), 외부 공급자(2.5), 사람의 감독과 기록(2.6)에 대한 요구로 이어진다. 2.6의 감사와 감독에서 드러난 문제는 다시 2.3의 재평가로 돌아간다. 2.7의 교육은 정책을 알리고 감독자가 실제로 판단할 수 있게 하는 기반이다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 2.1 Establish AI Governance, Frameworks, and Policies

AI 거버넌스의 틀을 세우는 목표다. AI 거버넌스는 새로운 체계가 아니라 기존 IT·보안 거버넌스(Security Governance)의 정책·역할·위험·감사 구조를 AI의 특성에 맞게 넓힌 것이다. 법(구속력), 자발적 프레임워크(Voluntary Framework), 인증 가능한 관리체계 표준(Management System Standard)은 성격이 달라 서로 대신하지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.1.1 Core AI regulations and standards (e.g., European Union (EU) AI Act, NIST AI Risk Management Framework (AI RMF), International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 42001, General Data Protection Regulation (GDPR)) | EU AI Act는 AI 시스템의 용도·위험과 경제 주체(Operator)의 역할에 따라 의무를 달리하는 EU의 구속력 있는 규정이며, 의무는 계약상 명칭이 아니라 제공자·배포자·수입자·유통자(Provider·Deployer·Importer·Distributor) 같은 실제 역할과 행위로 정해진다. *NIST AI RMF*는 Govern·Map·Measure·Manage 기능으로 된 자발적 프레임워크로 NIST가 운영하는 인증 제도가 없다(조직·조달 계약이 적용을 요구할 수는 있음). *ISO/IEC 42001*은 조직의 AI 관리체계 요구사항으로 제3자 인증(Third-party Certification)이 가능하지만 인증은 자발적이며, 관리체계의 적합성 평가(Conformity Assessment)일 뿐 개별 모델의 안전성이나 법 준수를 보증하지 않는다. GDPR은 개인정보 처리가 그 적용 범위에 들면 AI 법과 별도로 함께 적용되고, AI 법 준수가 GDPR 준수를 자동으로 충족하지 않는다 | [NIST AI Risk Management Framework](../../ai-security/ai-governance/nist-ai-rmf.md), [*ISO/IEC 42001* AI Management System](../../ai-security/ai-governance/iso-iec-42001-ai-management-system.md), [AI Regulation Landscape 3.1 EU AI Act의 구조](../../ai-security/ai-governance/ai-regulation-landscape.md#31-eu-ai-act의-구조), [3.5 개인정보 보호법과의 관계](../../ai-security/ai-governance/ai-regulation-landscape.md#35-개인정보-보호법과의-관계) |
| 2.1.2 Differences between AI governance and traditional Information Technology (IT) governance | 학습 데이터(Training Data)와 모델의 변화, 확률적 동작(Probabilistic Behavior)과 출력 변동성, 다양한 자율성, 사람 판단과 AI 출력의 상호작용, 개인·사회에 미치는 영향, 외부 의존이 관리 대상으로 더해진다. 이 특성은 AI에만 있거나 모든 AI에 같은 정도로 나타나지 않으며, 별도 체계가 아니라 전사적 위험 관리(Enterprise Risk Management)에 통합한다 | [AI Governance Fundamentals 2.1 일반 IT 거버넌스와의 차이](../../ai-security/ai-governance/ai-governance-fundamentals.md#21-일반-it-거버넌스와의-차이), [Security Governance Fundamentals](../../security-fundamentals/governance-risk-compliance/security-governance-fundamentals.md) |
| 2.1.3 AI policies, standards, and procedures | 정책·표준·절차·지침의 층으로 쓰고, 정책은 짧고 안정적으로, 표준과 절차는 자주 갱신할 수 있게 둔다. AI 정책은 데이터 분류(Data Classification)·접근 통제(Access Control)·개인정보·공급망(Supply Chain) 같은 기존 정책과 충돌하지 않게 연결하고 AI 고유 사항만 더한다. 국제표준은 원칙적으로 자발적이며, 법령의 인용, 계약·조달 조건, 조직 내부 정책이 요구할 때 그 범위에서 준수 의무가 생긴다 | [AI Governance Fundamentals 3.1 정책·표준·절차](../../ai-security/ai-governance/ai-governance-fundamentals.md#31-정책표준절차), [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md) |
| 2.1.4 Centralized AI use-case inventories | 조직이 쓰거나 개발 중인 AI의 중앙 대장으로, 목적·소유자·구성·데이터·영향 대상·자율성·위험 등급·승인 상태·연결 권한·재평가 시점을 담는다. 목록이 없으면 위험 평가·사고 대응(Incident Response)·규제 대응·감사가 대상 파악부터 막힌다. 등록을 승인·조달·계정 발급의 필수 단계로 묶어야 최신으로 유지된다 | [AI Governance Fundamentals 3.2 AI 사용 사례 목록](../../ai-security/ai-governance/ai-governance-fundamentals.md#32-ai-사용-사례-목록) |
| 2.1.5 Organizational roles (e.g., Chief AI Officer, AI Champions, AI Ethics Officer) | 예시 직함은 AI 관리체계 표준을 포함해 어떤 표준도 모든 조직에 요구하는 필수 직책이 아니며(관리체계 표준은 경영진의 책임과 역할·권한의 배정을 요구), 조직은 규모·위험·업무에 맞게 책임과 권한을 배정한다. 위험 소유자(Risk Owner)를 정하고, 보안·법무는 조언·점검하며, 위험 수용(Risk Acceptance) 권한은 등급에 따라 올라가게 설계한다. 사람이 AI를 멈출 권한도 역할로 정해 둔다 | [AI Governance Fundamentals 3.3 조직 역할과 책임](../../ai-security/ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임) |

### 2.2 Apply Responsible AI Principles and Ethics

Responsible AI 원칙을 실제 평가와 결정으로 옮기는 목표다. 원칙의 목록과 이름은 기관마다 다르고 원칙 자체는 통제가 아니다. 공정성(Fairness) 지표끼리, 공정성과 정확도처럼 서로 충돌하는 경우가 많아 무엇을 우선했는지와 누가 결정했는지를 기록하는 것이 거버넌스의 일이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.2.1 Core Responsible AI principles (e.g., fairness, reliability, safety, privacy, inclusiveness, transparency) | 공정성·신뢰성과 안전·프라이버시·포용성(Inclusiveness)·투명성·책임추적성(Accountability) 같은 원칙이며 목록과 이름은 기관·기업·법령마다 다르다. *NIST AI RMF*의 신뢰할 수 있는 AI 특성(Characteristics of Trustworthy AI)과 겹치지만 같은 목록이 아니다. 원칙은 평가 기준·승인 절차·기록 같은 운영 통제로 옮겨야 효과가 있다 | [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙), [NIST AI Risk Management Framework 3.2 신뢰할 수 있는 AI의 특성](../../ai-security/ai-governance/nist-ai-rmf.md#32-신뢰할-수-있는-ai의-특성) |
| 2.2.2 Algorithmic bias mitigation and fairness across protected groups | 편향은 데이터 대표성, 라벨에 담긴 과거 판단, 대리 변수(Proxy Variable), 목적 함수(Objective Function), 배포 맥락(Deployment Context), 피드백 루프에서 생긴다. 공정성에는 단일한 정의가 없고 주요 지표는 조건에 따라 동시에 만족할 수 없으며, 보호 속성(Protected Attribute)의 범위와 수집 가능성은 관할마다 다르므로 법적 제약을 고려해 평가 방법을 설계한다(속성을 직접 수집할 수 없다고 평가가 불가능한 것은 아님). 완화는 편향을 없애는 것이 아니라 정한 지표 안에서 줄이고 한계를 기록하는 활동이다 | [Responsible AI: Fairness & Transparency 3.1 편향과 공정성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#31-편향과-공정성) |
| 2.2.3 AI transparency and explainability | 투명성은 목적·능력·한계·데이터·책임을 알 수 있는 정도이고, 설명 가능성은 특정 결과의 이유를 이해할 수 있게 주는 능력이다. 사후 설명(Post-hoc Explanation)과 LLM(Large Language Model)의 자기 설명은 실제 내부 동작을 반영한다고 보장되지 않으므로 충실성(Faithfulness)을 따로 시험한다. AI 사용 사실을 알리는 투명성 의무, 자동화된 결정(Automated Decision-making)에 관한 정보 제공과 보호, 특정 결정의 설명 요구·이의 제기 권리는 서로 다른 제도다. 예를 들어 EU AI Act의 설명받을 권리(Right to Explanation)는 특정 고위험 AI 시스템(High-risk AI System)의 출력에 근거해 개인에게 중대한 영향을 준 배포자의 결정에 한정되며, 모든 AI 결정에 대한 일반적 설명권이 아니다 | [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙), [Responsible AI: Fairness & Transparency 3.2 설명 가능성](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#32-설명-가능성), [3.3 모델·데이터 문서화](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#33-모델데이터-문서화) |
| 2.2.4 Systemic impacts, sustainability, and societal tradeoffs of AI deployments | 개별 결정을 넘어 환경·자원, 노동과 업무, 접근성과 포용, 정보 환경, 소수 공급자 의존, 이해관계자 의견 반영 같은 누적 영향을 거버넌스 대상으로 본다. 합의된 측정 방법이 제한적이라 항목을 식별하고 감시하는 수준에서 시작하는 경우가 많다. 공정성과 정확도, 투명성과 보안 같은 절충은 숨기지 않고 결정 근거를 기록한다 | [Responsible AI: Fairness & Transparency 3.5 시스템 수준 영향과 절충](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#35-시스템-수준-영향과-절충) |

### 2.3 Implement AI Risk Management and Assessments

AI 위험을 사용 사례 단위로 식별·분석·처리하고 변화가 생기면 다시 평가하는 목표다. 기존 IT 위험에 신뢰성, 편향, 자율성, 외부 의존 같은 위험 원천(Risk Source)이 더해진다. 위험 허용 수준(Risk Tolerance)은 어떤 프레임워크도 정해 주지 않으며 조직이 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.3.1 AI-specific risk quantification and mapping | 사용 맥락을 파악해 위험을 식별(Map)하고 정량·정성·혼합 방법으로 분석(Measure)한다. 위험 원천은 보안 위협, 신뢰성·성능, 편향, 개인정보·지식재산, 자율성·오남용, 외부 의존, 법·평판으로 나눠 볼 수 있다(공식 목록 아님). 수치에는 불확실성과 가정을 함께 적고, 시험에서 문제가 없었다는 사실을 위험이 없다는 증거로 쓰지 않는다 | [NIST AI Risk Management Framework 3.1 네 가지 핵심 기능](../../ai-security/ai-governance/nist-ai-rmf.md#31-네-가지-핵심-기능), [AI Risk & Impact Assessment 3.2 위험 식별과 분석](../../ai-security/ai-governance/ai-risk-impact-assessment.md#32-위험-식별과-분석), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md) |
| 2.3.2 Impact assessments (e.g., algorithmic risk, blast radius, autonomous actions) | 영향 평가는 영향받는 사람의 관점을 반영해 AI가 개인·집단·사회에 미치는 영향을 본다. *ISO/IEC 42005*는 AI 시스템 영향 평가의 자발적 지침이고, EU AI Act의 기본권 영향 평가(Fundamental Rights Impact Assessment)는 모든 고위험 AI 배포자가 아니라 법이 지정한 특정 배포자에게 적용되는 의무이며, GDPR의 개인정보 영향 평가(Data Protection Impact Assessment)는 개인정보 처리로 높은 위험이 예상될 때 컨트롤러에게 요구된다. 세 평가는 목적·법적 성격·의무 주체가 달라 자동으로 서로 대체하지 않으며, 요건에 따라 함께 수행하거나 연계할 수 있다. 자율 행동의 피해 범위(Blast Radius)는 에이전트·도구가 실행되는 신원(Identity)과 권한으로 정해지므로 자율성 수준·되돌림 가능성과 함께 평가한다 | [AI Risk & Impact Assessment 3.3 영향 평가 제도의 구분](../../ai-security/ai-governance/ai-risk-impact-assessment.md#33-영향-평가-제도의-구분), [Excessive Agency 3.2 과도한 권한 — 넓은 자격 증명과 Confused Deputy](../../ai-security/llm-security/excessive-agency.md#32-과도한-권한--넓은-자격-증명과-confused-deputy) |
| 2.3.3 Use-case risk tiers based on human impact and technical complexity | 같은 정책 안에서 사용 사례마다 통제 강도를 다르게 하려는 분류로, 영향 대상, 결정의 성격, 자율성, 되돌림 가능성, 데이터, 규모, 기술 복잡도, 법적 환경을 본다. 등급 단계와 경계값은 조직이 정하는 예시다. 내부 등급은 법의 분류와 다르며 법정 분류를 대체하거나 의무를 면제하지 않는다 | [AI Risk & Impact Assessment 3.1 사용 사례 위험 등급](../../ai-security/ai-governance/ai-risk-impact-assessment.md#31-사용-사례-위험-등급), [3.6 등급과 통제의 연결](../../ai-security/ai-governance/ai-risk-impact-assessment.md#36-등급과-통제의-연결) |
| 2.3.4 Risk treatments for AI components | 완화·회피·이전·수용(Mitigate·Avoid·Transfer·Accept) 중에서 고른다. 계약상 면책·배상 조항과 보험은 당사자 사이의 경제적 부담을 나눌 수 있지만, 법이 특정 주체에게 직접 지운 의무와 제3자에 대한 법적 책임을 계약만으로 자동 이전·면제하지 못한다. 책임 배분은 강행 법규와 제3자 권리의 범위 안에서 검토한다. 잔여 위험(Residual Risk)은 정책이 정한 권한자가 근거와 함께 수용하고, 수용할 수 없는 위험의 기준을 둔다. 검증하지 않은 완화는 효과를 가정한 것일 뿐이다 | [AI Risk & Impact Assessment 3.4 위험 처리와 수용](../../ai-security/ai-governance/ai-risk-impact-assessment.md#34-위험-처리와-수용), [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md) |
| 2.3.5 Reassessment triggers (e.g., model updates, behavioral drift, vulnerability disclosures) | 정기 검토 외에 모델·데이터·용도·자율성과 권한의 변경, 성능·행동 이상, 사고와 민원, 법·표준 변경, 외부 공급자 변경을 재평가 계기(Reassessment Trigger)로 미리 정한다. 누가 감지하고 누가 재평가를 시작하는지 정해 변경 관리(Change Management)와 연결해야 실제로 일어난다. 외부 모델은 알리지 않고 바뀔 수 있어 변경 통지 조항과 지속적 모니터링(Continuous Monitoring)으로 보완한다 | [AI Risk & Impact Assessment 3.5 재평가 계기](../../ai-security/ai-governance/ai-risk-impact-assessment.md#35-재평가-계기) |

### 2.4 Ensure Data Privacy, Protection, and Intellectual Property (IP) Rights

AI에 넣고, AI로 만들고, AI가 남기는 데이터의 법적 제약과 권리를 관리하는 목표다. 원본의 권리·제약·민감성은 모델·임베딩·로그 같은 파생물로 이어질 수 있고, 학습한 모델에서 특정 데이터의 영향만 지우기는 일반적으로 어렵다. 적용 법은 관할·주체·목적에 따라 다르며 이 지식베이스의 내용은 법률 자문이 아니다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.4.1 Regulated and sensitive data types (e.g., Personally Identifiable Information (PII), Protected Health Information (PHI), financial, export-controlled) | 개인정보, 민감한 개인정보, 건강·금융 정보, 수출 통제 데이터(Export-controlled Data), 영업비밀, 계약상 제한 데이터, 취약한 집단(Vulnerable Groups)의 데이터를 구분한다(법적 분류가 아닌 예시). 데이터 분류 라벨을 외부 모델·내부 모델·RAG 같은 AI 사용 규칙에 연결해야 통제가 된다. 개인정보 국외 이전과 수출 통제의 기술 공개 규율은 서로 다른 문제다 | [AI Data, Privacy & IP Governance 3.1 규제·민감 데이터와 AI 사용 기준](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#31-규제민감-데이터와-ai-사용-기준), [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md) |
| 2.4.2 IP, copyright compliance, and fair use of training data | 학습 목적의 복제가 허용되는지는 관할과 사안에 따라 다르고 쟁점이 계속 다투어지고 있다(텍스트·데이터 마이닝 예외(Text and Data Mining (TDM) Exception)를 둔 관할, 공정 이용(Fair Use)처럼 사안별로 판단하는 관할). 저작권 외에 라이선스, 약관, 데이터베이스 권리(Database Right), 영업비밀, 초상 관련 권리(Right of Publicity)를 함께 보고, 출처 기록·라이선스 목록·권리자 거부 의사(Rights Reservation) 처리 절차를 둔다. 출력도 권리 침해 주장의 대상이 될 수 있다 | [AI Data, Privacy & IP Governance 3.2 학습 데이터와 지식재산](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#32-학습-데이터와-지식재산) |
| 2.4.3 Risks of data derivation and regulatory contamination | 모델·가중치(Weight), 임베딩과 벡터 저장소(Vector Store), 합성 데이터(Synthetic Data), 프롬프트·출력 로그, 요약·라벨에 원본의 권리·제약이 이어질 수 있다. 합성 데이터는 합성이라는 이유만으로 익명이 되지 않는다. 임베딩도 개인과 연결되거나 개인을 식별하거나 개인에 관한 정보를 알아낼 수 있으면 개인정보일 수 있지만, 모든 임베딩이 자동으로 개인정보인 것은 아니다. 규제 오염(Regulatory Contamination)은 공식 법률 용어가 아닌 실무 표현이며, 계보 기록과 학습 투입 전 확인이 사후 대응보다 훨씬 싸다 | [AI Data, Privacy & IP Governance 3.3 파생 데이터와 규제 오염](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#33-파생-데이터와-규제-오염) |
| 2.4.4 Data retention and deletion management | 학습·평가 데이터, 프롬프트·출력 로그, 벡터 저장소, 체크포인트와 백업, 외부 서비스에 보낸 데이터까지 보존·삭제 정책의 대상에 넣는다. 원본 삭제, 파생물 삭제, 모델의 영향 제거는 다른 작업이고, 출력 필터만으로 모델 안의 개인정보가 삭제된 것은 아니다. 삭제 의무와 법적 보존(Legal Hold)이 충돌하면 관련성·필요성·비례성을 검토한다 | [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제), [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md) |
| 2.4.5 Consent mechanisms for data collection and public data usage | 동의는 개인정보 처리의 여러 법적 근거(Lawful Basis) 중 하나이고, 어떤 근거가 허용되는지는 관할과 목적에 따라 다르다. 공개된 데이터는 자유롭게 쓸 수 있는 데이터가 아니며 공개 여부는 이용 권리를 판단하는 요소의 하나일 뿐이다. 수집 목적과 학습 목적의 양립성(Compatibility)을 검토하고, 동의 철회 시 학습된 모델에 대한 처리 방안을 미리 정한다 | [AI Data, Privacy & IP Governance 3.5 동의와 공개 데이터](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#35-동의와-공개-데이터), [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |

### 2.5 Manage Third-Party and AI Supply Chain Risks

외부 모델·서비스·데이터셋·플랫폼을 들여오고 쓰는 동안의 위험을 관리하는 목표다. 공급자의 답변과 인증은 범위가 있는 주장이므로 증거로 확인하고, 확인하지 못한 부분은 잔여 위험으로 남긴다. 계약상 책임 분담과 법적 지위는 다르다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.5.1 Third-party AI due diligence and provider security controls | 실사(Due Diligence)는 사용 사례의 위험 등급에 맞는 깊이로, 보안 통제·데이터 처리·모델 정보·변경 관리·인증·지식재산·연속성·하위 공급자를 본다. 인증·보고서는 범위를 확인해야 하며, 관리체계 인증이 그 공급자의 개별 모델이 안전하거나 공정하다는 보증이 아니다. 공개 가중치(Open-weight) 모델은 계약 상대가 없을 수 있어 출처·라이선스·변조·평가 확인이 중심이 된다 | [AI Third-Party & Supply Chain Governance 3.1 외부 AI 실사](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#31-외부-ai-실사), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) |
| 2.5.2 Procurement controls, security Service-Level Agreements (SLA), and incident notification rights | 구매 통제(Procurement Controls)는 AI가 들어오는 문을 하나로 모아 사용 사례 목록·승인 경로·허용 목록(Allowlist)과 연결한다. 계약에는 데이터 이용 제한, 보존·삭제, 하위처리자(Sub-processor), 변경·사고 통지, 감사·증거 제공, 종료를 담는다. SLA는 주로 가용성(Availability)·응답 시간·지원 같은 서비스 수준을 정하며 따로 정하지 않으면 출력의 정확성·공정성을 보증하지 않는다. 품질 기준은 측정 지표·허용 한계·시험 방법으로 계약에 별도로 정할 수 있다. 또 계약상 사고 통지를 받았다고 법령상 통지 의무가 대신 이행되지 않는다. 계약 조건은 계약마다 다르다 | [AI Third-Party & Supply Chain Governance 3.2 구매 통제와 계약 조건](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#32-구매-통제와-계약-조건) |
| 2.5.3 AI component dependency tracking (e.g., Software Bill of Materials (SBOM), AI Bill of Materials (AIBOM)) | 모델, 데이터셋, 임베딩 모델과 벡터 저장소, 프롬프트와 도구, 소프트웨어 구성요소, 외부 서비스, 평가·승인 기록을 목록으로 관리한다. AIBOM은 SBOM을 AI로 넓힌 실무 용어로 단일 정식 표준이 있다고 보기 어렵다. 외부 API 모델은 목록이 불완전하므로 모르는 항목을 추정으로 채우지 않고 잔여 위험으로 기록하며, 목록 자체가 안전을 보증하지 않는다 | [AI Third-Party & Supply Chain Governance 3.3 구성요소 목록](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#33-구성요소-목록), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) |
| 2.5.4 Shared responsibility models | 외부 API 모델, 관리형 AI 플랫폼(Managed AI Platform), 공개 가중치 자체 운영(Self-hosting)에 따라 통제를 실제로 설정·실행하는 주체가 달라진다(사업자·서비스마다 다른 설명용 정리). 실행 책임, 확인 책임, 최종·법률상 책임을 구분한다. 법적 지위는 API를 쓰는지 자체 운영하는지가 아니라 제공·배포 역할, 자기 이름으로 제공하는지, 실제 목적으로 정해진다 | [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임) |
| 2.5.5 Data center security considerations (e.g., Trusted Execution Environments, confidential computing) | 처리 위치, 접근 통제, 격리, 시설·물리 보안, 실행 중 데이터 보호(Protection of Data in Use)를 거버넌스 질문으로 확인한다. 신뢰 실행 환경(TEE:Trusted Execution Environment)과 기밀 컴퓨팅(Confidential Computing)의 효과는 적용 범위, 증명 검증(Attestation Verification), 신뢰 범위, 우회 경로에 따라 달라지며 법적 의무를 자동으로 충족하거나 모든 위협을 막지 않는다. 위치·시설 요구는 법·계약·고객 요구 중 어디서 왔는지 구분해 기록한다 | [AI Third-Party & Supply Chain Governance 3.5 인프라와 실행 환경](../../ai-security/ai-governance/ai-third-party-supply-chain-governance.md#35-인프라와-실행-환경), [Data Lifecycle & States 5.3 기밀 컴퓨팅](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#53-기밀-컴퓨팅) |

### 2.6 Enforce Accountability, Human Oversight, and Auditing

누가 결정하고, 누가 멈출 수 있으며, 그것이 기록으로 증명되고 독립적으로 확인되는지를 다루는 목표다. 감독자가 있다는 것과 감독이 작동한다는 것은 다르며, 사람의 감독은 다른 통제를 대체하지 않는 통제의 하나다. 책임은 기록으로 증명된다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.6.1 Human-in-the-Loop (HITL) and Human-on-the-Loop (HOTL) oversight | HITL은 사람이 AI의 처리 과정에 직접 참여해 판단·수정·승인하는 방식이고(중요한 건의 실행 전 승인이 대표적이지만 모든 건의 사전 승인을 뜻하지는 않음), HOTL은 AI가 실행하고 사람이 감시하며 개입·중지할 수 있는 방식이다. 널리 쓰이는 실무 용어지만 문헌·규제마다 경계가 다르며, 위험 등급·되돌림 가능성·건수에 따라 조합한다. 역량·정보·시간·권한·독립성이 없으면 형식적 승인이 되므로 개입률과 사후 오류로 실효성을 잰다 | [Human Oversight, Accountability & Audit 3.1 감독 모델](../../ai-security/ai-governance/human-oversight-accountability-audit.md#31-감독-모델), [3.2 실효성 있는 감독의 조건](../../ai-security/ai-governance/human-oversight-accountability-audit.md#32-실효성-있는-감독의-조건), [Misinformation 5.1 예방](../../ai-security/llm-security/misinformation.md#51-예방) |
| 2.6.2 Intervention, override, and sign-off authorities | 승인, 개입, 우회, 중지, 롤백, 예외 승인(Exception Approval) 권한을 사고 전에 사람에게 배정한다. 중지 권한은 위험이 높을수록 더 넓은 사람이 가질 수 있게 하고, 중지와 롤백은 실제로 시험해 둔다. 예외는 기한과 보완 통제(Compensating Control)를 붙여 기록하며, 승인 요청 자체가 조작이나 피로 유발(Approval Fatigue)의 공격 경로가 될 수 있다 | [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](../../ai-security/ai-governance/human-oversight-accountability-audit.md#33-개입승인중지-권한) |
| 2.6.3 Shadow AI detection and management | 그림자 AI(Shadow AI)는 조직의 승인·관리 범위 밖에서 쓰는 AI 도구·서비스를 가리키는 실무 용어로, 대부분 업무 편의에서 생긴다. 금지만으로는 줄이기 어려워 승인된 대안, 쉬운 신청 경로, 데이터 등급별 사용 제한, 사후 감시를 함께 운영한다. 네트워크·계정·결제·소프트웨어 목록·면담 중 어느 하나로도 전체를 파악하지 못한다 | [AI Governance Fundamentals 3.4 그림자 AI](../../ai-security/ai-governance/ai-governance-fundamentals.md#34-그림자-ai) |
| 2.6.4 Governance artifacts (e.g., model documentation, decision logs, exception records) | 사용 사례 목록, 위험 등록부(Risk Register)와 영향 평가, 모델·데이터·시스템 문서, 승인·변경 기록, 결정 기록(Decision Log), 예외 기록(Exception Record), 시험 기록, 사고·개입 기록이 산출물이다. 책임은 역할표로 나누고, 기록은 변조가 어렵고 시점이 확인되어야 증거가 된다. AI는 출력이 달라질 수 있어 모델 버전·프롬프트·도구·설정을 함께 남기고, 결정 기록의 개인정보는 최소화한다 | [Human Oversight, Accountability & Audit 3.4 책임성과 거버넌스 산출물](../../ai-security/ai-governance/human-oversight-accountability-audit.md#34-책임성과-거버넌스-산출물) |
| 2.6.5 AI interaction labeling (e.g., synthetic content, deepfake disclosure) | AI 사용 고지(AI Use Disclosure), 능력·한계 고지, 결정 관련 고지, 합성 콘텐츠 표시(Synthetic Content Labeling)를 구분한다. 보이는 표시, 서명된 출처 메타데이터, 보이지 않는 워터마크, 탐지 분류기는 모두 제거·변형·오탐(False Positive)의 한계가 있어 단독으로 완전하지 않다. 표시가 없다고 사람이 만든 것이 아니고 표시가 있다고 내용이 참인 것도 아니며, 법의 요구는 관할마다 다르다 | [Responsible AI: Fairness & Transparency 3.4 고지와 합성 콘텐츠 표시](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md#34-고지와-합성-콘텐츠-표시) |
| 2.6.6 Internal and external audits for compliance, bias, drift, and business outcomes | 내부 감사(Internal Audit), 외부 감사, 관리체계 인증 심사(Management System Certification Audit), 규제기관 점검을 구분한다. 일반 IT 감사에 더해 사용 사례 목록의 완전성, 등급 근거, 집단별 결과, 운영 중 드리프트, 업무 성과, 감독의 실효성, 데이터 권리, 공급자 이행을 본다. 증거는 문서만이 아니라 표본 재수행(Re-performance)·시험 재현·로그 분석이며, 외부 모델 공급자가 직접 감사를 허용하지 않으면 독립 평가 보고서, 기술 문서, 계약상 보증, 자체 시험 같은 대체 증거를 쓰되, 직접 감사와 같은 수준의 증거가 아니므로 확보한 것과 확인하지 못한 것을 구분해 기록한다 | [Human Oversight, Accountability & Audit 3.5 AI 감사](../../ai-security/ai-governance/human-oversight-accountability-audit.md#35-ai-감사), [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) |

### 2.7 Develop AI Security Education and Awareness

정책과 감독이 실제로 작동하도록 사람의 역량을 만드는 목표다. 역할마다 필요한 지식이 다르고, 교육 이수율 같은 활동 지표만으로는 역량이나 위험 감소(Risk Mitigation)를 알 수 없다. 일반 교육 프로그램의 구조 위에 AI 고유 내용을 더한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.7.1 Skills assessments and gap analyses for AI operator competence | 역할별 필요 역량을 정의하고 현재 수준을 파악해 격차를 도출하며 시나리오 훈련으로 확인한다. 자격증 보유는 역량을 보여 주는 자료의 하나일 뿐 충분조건도 일반적인 법적 요건도 아니며, 업무에서 그 판단을 실제로 내릴 수 있는지를 본다. EU AI Act의 AI 리터러시 규정은 제공자·배포자에게 직원 등의 리터러시 개발을 지원하는 조치를 요구하지만, 특정 자격증 취득이나 모든 개인의 일정 수준 달성을 요구하지 않는 것으로 안내된다. 대상·조치·예외는 현행 원문으로 확인한다 | [AI Governance in Practice 3.2 교육과 역량](../../ai-security/ai-governance/ai-governance-in-practice.md#32-교육과-역량) |
| 2.7.2 Role-based AI security and ethics training programs | 모든 사용자, 감독자·검토자, AI 개발·운영자, 조달·법무·개인정보 담당, 경영진·위험 소유자, 내부 감사에게 다른 내용을 가르친다. 사용자에게는 승인된 사용 방법, 입력하면 안 되는 데이터, 출력의 오류 가능성과 검증 책임을, 감독자에게는 AI의 한계, 자동화 편향(Automation Bias), 개입·거부·중지 방법을 가르친다. 교육 설계·갱신·참여의 일반 구조는 보안 인식 교육(Security Awareness Training)과 같다 | [AI Governance in Practice 3.2 교육과 역량](../../ai-security/ai-governance/ai-governance-in-practice.md#32-교육과-역량), [Security Awareness & Training 3.2 대상별 설계](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#32-대상별-설계) |
| 2.7.3 Metrics for training program effectiveness and risk-aware culture | 지표를 활동·통제 효과·결과·품질 지표로 나눠 읽고, 분자·분모·기간을 고정한다. 활동 지표가 100%여도 역량이 충분하거나 위험이 사라졌다는 뜻이 아니며, 지표 하나로 문화를 판단하지 않는다. 신고자를 처벌하면 신고가 줄고 위험이 숨으므로 신고와 개입이 늘어나는 것을 나쁜 신호로만 읽지 않는다 | [AI Governance in Practice 3.3 효과 측정](../../ai-security/ai-governance/ai-governance-in-practice.md#33-효과-측정), [Security Awareness & Training 3.7 효과 측정](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#37-효과-측정) |

## 3. 다른 도메인과의 연결

세부 번호(예: 2.3.5, 2.6.4)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 파일럿판 Outline(2026-10-26 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 2.1.1 법·표준 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.2 개인정보 보호·준수 통제 | 법적 요구를 데이터 처리의 기술 통제로 옮김 |
| 2.1.4 사용 사례 목록 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.4 취약점·자산 상태 관리 | 사용 사례·시스템 목록을 기준으로 AI 자산을 식별하고 노출·취약점·운영 상태를 관리 |
| 2.1.4 사용 사례 목록 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.1 위협 모델링 | 위협 모델링과 점검의 범위 설정 |
| 2.2.2 편향 | [Domain 1](domain-1-ai-concepts-and-security-fundamentals.md) 1.6 통제·원칙, [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.3 학습 데이터 보안 | 공정성 원칙과 편향 평가의 개념, 학습 데이터의 대표성·품질·오염이 편향에 미치는 영향 |
| 2.2.3 투명성·설명 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.5 모델 수명주기 거버넌스 | 모델·데이터 문서의 버전 관리와 갱신 |
| 2.3.2 영향 평가 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.6 인가(Authorization)·접근 통제 | 자율 행동의 피해 범위를 정하는 도구 권한과 위임 |
| 2.3.3·2.3.4 등급·처리 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.6 완화의 정의·구현·검증 | 처리 결정을 구현하고 효과를 검증 |
| 2.3.5 재평가 계기 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.2 텔레메트리, [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.2 개발 수명주기·변경 관리 | 드리프트·이상 감지와 변경 관리에 재평가를 연결 |
| 2.4.3 파생 데이터 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.1 데이터 거버넌스·계보 | 원본 제약이 파생물로 이어지는지 추적하는 계보 |
| 2.4.4 보존·삭제 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.3 배포 파이프라인, [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.7 복구·폐기 | 보존·삭제 요구를 학습 데이터·파생 데이터·모델 산출물의 수명주기에 반영하고 언러닝·재학습·폐기 조치와 그 효과를 검증 |
| 2.5.1~2.5.3 실사·계약·목록 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.7 데이터·모델 공급망, [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.3 공급망·조달·출처 | 외부 데이터·모델의 출처 확인과 조달 통제의 기술 측면 |
| 2.5.5 실행 환경 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.4 암호·데이터 보호, [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.2 AI 인프라·플랫폼 | 기밀 컴퓨팅과 증명 검증의 구현 |
| 2.6.1 HITL·HOTL | [Domain 1](domain-1-ai-concepts-and-security-fundamentals.md) 1.3 한계와 성능 | 운영 방식을 고르는 기준(실패 비용·되돌림·측정된 성능) |
| 2.6.2 중지·롤백 권한 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.5 대응·격리 | 사고 때 AI 중지와 이전 버전 복귀(Rollback)의 실행 |
| 2.6.3 그림자 AI | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.4 취약점·자산 상태 관리 | 미승인 AI 사용의 탐지와 목록 반영 |
| 2.6.4 거버넌스 산출물 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.7 신원 수명주기(Identity Lifecycle)·감사, [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.6 조사·포렌식 | 신원·권한·감사 기록(Audit Log)의 무결성(Integrity)과 추적성(4.7), 사고 조사에 필요한 재현 가능한 증거 보존(Evidence Preservation, 5.6) |
| 2.6.6 감사 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.5 평가 결과의 검증·보고 | 보안 시험 결과와 거버넌스 감사의 구분과 보고 |
| 2.7 교육·인식 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.1 보안 운영(Security Operations) 기반·준비 | 운영자 역량과 대응 준비 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 2.1 | 5 | 5 | 0 | 0 |
| 2.2 | 4 | 4 | 0 | 0 |
| 2.3 | 5 | 5 | 0 | 0 |
| 2.4 | 5 | 5 | 0 | 0 |
| 2.5 | 5 | 5 | 0 | 0 |
| 2.6 | 6 | 6 | 0 | 0 |
| 2.7 | 3 | 3 | 0 | 0 |
| 합계 | 33 | 33 | 0 | 0 |

모든 세부 목표가 [AI Governance](../../ai-security/ai-governance/README.md)의 문서로 연결되고, 일반 원리는 [Governance, Risk & Compliance](../../security-fundamentals/governance-risk-compliance/README.md)와 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) 문서로 보충한다. 실제 조직 적용과 점검 순서는 [AI Governance in Practice](../../ai-security/ai-governance/ai-governance-in-practice.md)에 있다.

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법
- [AI Governance](../../ai-security/ai-governance/README.md), [AI Governance in Practice](../../ai-security/ai-governance/ai-governance-in-practice.md)

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
