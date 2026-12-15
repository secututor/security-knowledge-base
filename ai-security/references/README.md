# AI Security References

> 약어: AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, IS=International Standard, TR=Technical Report, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, ATT&CK=Adversarial Tactics, Techniques, and Common Knowledge, NIST=미국 국립표준기술연구소, RMF=Risk Management Framework, SP=Special Publication, SSDF=Secure Software Development Framework, ISO=국제표준화기구, IEC=국제전기기술위원회, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, FBI=미국 연방수사국, CSA=Cloud Security Alliance, EU=European Union, GDPR=General Data Protection Regulation, 3GPP=3rd Generation Partnership Project

AI Security 영역의 문서들이 인용하는 검증 기준·위험 목록·공격 지식베이스·위험 관리 지침·국제표준·정부 기관 지침·법을 모은 정의집이다. 자료마다 역할, 지위, 이 영역에서 주로 인용하는 하위 영역, 공식 링크를 정리했다.
여러 영역이 함께 쓰는 일반 표준(*NIST SP 800-30 Rev. 1*, *NIST SP 800-53A Rev. 5*, *NIST SP 800-207*, *ISO/IEC 27001* 등)의 정의는 [Security Fundamentals References](../../security-fundamentals/references/README.md)에, 5G·O-RAN 규격은 [5G Security References](../../5g-security/references/README.md)에 있고, 여기서는 AI 고유 자료만 적는다.

## 1. 기준판

| 프레임워크 | 기준판 | 공식 출처 |
|-----------|--------|-----------|
| OWASP Top 10 for LLM Applications | **2026** | [OWASP GenAI Security Project](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) |
| OWASP AISVS | **1.01** | [GitHub](https://github.com/OWASP/AISVS) |
| OWASP Machine Learning Security Top 10 | — | [OWASP](https://owasp.org/www-project-machine-learning-security-top-10/) |
| MITRE ATLAS | — | [MITRE](https://atlas.mitre.org/) |
| *NIST AI RMF 1.0* | 1.0 | [NIST](https://www.nist.gov/itl/ai-risk-management-framework) |
| *ISO/IEC 42001* | 2023 (유료 표준) | [ISO](https://www.iso.org/standard/81230.html) |
| EU AI Act(*Regulation (EU) 2024/1689*) | — | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |

- 기준판은 문서 사이의 일관성을 위해 정한 판이며 최신판을 뜻하지 않는다. 정식 발표판만 기준으로 삼고, 개발 중인 판은 기준에서 제외한다.
- "—"는 판을 고정하지 않는다는 뜻이며, 이때는 각 문서가 인용한 판을 그 문서에 적는다. OWASP ML Security Top 10은 판을 고정하지 않으므로 항목 번호·이름을 쓸 때는 판을 함께 적는다. MITRE ATLAS의 기법 ID와 명칭은 현행 페이지에서 확인한 값만 쓴다.
- 기준판을 바꿀 때는 영향받는 문서를 함께 검토한다. 영역 전체의 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)과 같다.

## 2. 자료를 읽을 때의 구분

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    L["법·규제<br>EU AI Act·인공지능기본법"] --- G["위험 관리·보안 개발 지침<br>ISO/IEC·NIST RMF·SP 800-218A"]
    G --- T["공격 분류·위험 개념<br>NIST AI 100-2·SP 1270"]
    T --- R["위험 목록<br>OWASP Top 10"]
    R --- V["검증 요구사항<br>OWASP AISVS"]
    T --- A["공격자 행동·기법<br>MITRE ATLAS"]
```

텍스트 설명: 법·규제는 관할과 의무 주체가 정해진 법적 의무를 준다. 관리체계(Management System) 표준·위험 관리 프레임워크(Risk Management Framework)와 보안 개발 지침(*NIST SP 800-218A*), 정부 기관 공동 지침은 조직이 AI 위험을 다루고 시스템을 안전하게 만드는 틀과 권고를 준다. *NIST AI 100-2 E2025*는 공격과 완화를 분류하는 용어를, *NIST SP 1270*은 편향의 개념과 관리 접근을 다루는 연구 보고서다. OWASP Top 10은 대표 위험을 알리는 목록을, OWASP AISVS는 점검할 수 있는 기술 요구사항을, MITRE ATLAS는 공격자의 실제 전술·기법(Tactics and Techniques)과 사례를 준다. 이 구분은 자료의 주된 역할을 설명하려는 지식베이스의 분류이며, 자료가 한 역할만 한다는 뜻이 아니다(예: *NIST AI 100-2 E2025*는 분류와 완화를 함께 다룬다). 선은 자료가 서로 이어져 쓰인다는 뜻이며 상하 위계나 대응 관계를 뜻하지 않는다.

- **자료마다 역할이 다르다.** 위험 목록은 판정 기준이 아니고, 공격 기법 지식베이스는 완전한 목록이 아니며, 검증 요구사항은 법적 지위를 갖지 않는다. 한 자료가 다른 자료를 대신하지 않는다 → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할).
- **분류 체계끼리 일대일로 대응시키지 않는다.** OWASP 위험 항목, ATLAS 기법, CWE 결함 유형은 서로 다른 축이다. 같은 OWASP 안에서도 LLM Top 10과 Agentic Top 10은 다대다 관계다. 한 사례를 여러 항목에 연결할 때는 각각이 원인·경로·결과 중 무엇에 해당하는지 밝힌다.
- **지침·표준을 법적 의무처럼 쓰지 않는다.** "*NIST AI RMF 1.0*이 요구한다"가 아니라 "권고한다", "AISVS 인증을 받아야 한다"가 아니라 "AISVS로 보안 요구사항(Security Requirements)을 검증할 수 있다"처럼 쓴다. 다만 법령·계약·조직 정책이 채택하면 그 조직에는 의무가 생길 수 있다.
- **유료 표준(ISO/IEC)은 원문을 옮기지 않는다.** 명칭·역할·공개 요약·공식 링크만 둔다. 국제표준(IS)과 기술 보고서(TR)도 구분한다.

## 3. 자료별 정의

### 3.1 OWASP 자료

| 자료 | 역할 | 지위 | 주요 인용 하위 영역 | 공식 링크 |
|------|------|------|----------------|-----------|
| OWASP Top 10 for LLM Applications | LLM 애플리케이션의 대표 보안 위험을 알리는 인식 문서(Awareness Document). 위험마다 설명·공격 사례·완화 방안을 둔다. 모든 위험의 완전한 목록이나 인증 기준이 아니다. 판마다 항목의 순서·명칭이 달라 ID는 판과 함께 쓴다(예: LLM01:2026) | 커뮤니티 지침, 기준판 2026 | [LLM Security](../llm-security/README.md), [AI Security Assessment](../ai-security-assessment/README.md) | [OWASP GenAI Security Project](https://genai.owasp.org/) |
| OWASP Top 10 for Agentic Applications | 에이전트의 자율적 목표 수행, 도구 사용, 권한 위임, 메모리, 에이전트 간 통신(Inter-Agent Communication)에서 생기는 위험(도구 오용(Tool Misuse), 신원(Identity)·권한 남용, 에이전트 공급망(Supply Chain), 메모리·컨텍스트 오염(Memory and Context Poisoning), 에이전트 간 통신 등)을 따로 분류한 목록. LLM Top 10과 서로 연관되지만 위험 범위와 분류 기준이 달라 일대일이 아니라 다대다 관계다. 완전한 위험 목록이나 강제 기준이 아니다 | 커뮤니티 지침 | [LLM Security](../llm-security/README.md), [AI Security Assessment](../ai-security-assessment/README.md) | [OWASP GenAI Security Project](https://genai.owasp.org/) |
| OWASP AISVS | AI 시스템의 수명주기 전반(학습 데이터(Training Data)·모델 개발, 배포·에이전트 구성, 모니터링·폐기)에 적용할 수 있는 테스트 가능한 기술적 보안 요구사항 카탈로그. 요구사항을 영역별로 묶고 각 요구사항에 검증 수준(Verification Level)을 부여한다. 검증 수준은 조직이 시스템의 위험과 보증 수준에 맞춰 고르는 기준이며 법률상의 위험 등급과 같은 개념이 아니다. 장·요구사항 이름은 원문과 대조해 인용하고, 이 지식베이스는 개별 요구사항 ID를 쓰지 않는다. 법적 지위나 국제표준과 같은 지위를 갖지 않으며 정부 인증 기준도 아니다 | 커뮤니티 검증 표준, 기준판 1.01(정식 발표판) | [AI Security Assessment](../ai-security-assessment/README.md), [AI Infrastructure Security](../ai-infrastructure-security/README.md) | [GitHub](https://github.com/OWASP/AISVS) |
| OWASP Machine Learning Security Top 10 | 머신러닝 시스템의 대표 보안 위험을 알리는 인식 문서 | 커뮤니티 지침, 판 고정 안 함 | [ML Security](../ml-security/README.md) | [OWASP](https://owasp.org/www-project-machine-learning-security-top-10/) |

- 일반 웹 위험 목록(OWASP Top 10:2025)·검증 표준(OWASP ASVS)은 [Web & Application Security](../../security-fundamentals/web-app-security/README.md)에서 다룬다.

### 3.2 공격 지식베이스

| 자료 | 역할 | 지위 | 주요 인용 하위 영역 | 공식 링크 |
|------|------|------|----------------|-----------|
| MITRE ATLAS | AI 시스템을 대상으로 한 공격자 전술·기법·사례의 지식베이스. 위협 모델링(Threat Modeling)·레드팀(Red Teaming) 시나리오·탐지 규칙(Detection Rule) 분류에 쓴다. 통과·실패 판정 기준이 아니고 완전한 목록도 아니다 | 지식베이스, 판 고정 안 함 | 전 하위 영역 | [MITRE](https://atlas.mitre.org/) |

- 기법 ID와 명칭은 한 쌍으로, 현행 페이지에서 확인한 값만 쓴다. 기억이나 검증 의견의 명칭을 그대로 옮기지 않는다.
- 일반 IT·클라우드 공격 기법의 지식베이스(MITRE ATT&CK)는 [Cloud Security References](../../cloud-security/references/README.md)와 [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)에서 다룬다.

### 3.3 NIST 자료

| 자료 | 역할 | 지위 | 주요 인용 하위 영역 | 공식 링크 |
|------|------|------|----------------|-----------|
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | AI 위험 관리 프레임워크. Govern·Map·Measure·Manage 네 기능으로 위험 관리를 정리하고, 신뢰할 수 있는 AI(Trustworthy AI)의 특성을 정의한다. AI 위험을 사회기술적(Socio-technical) 위험으로 보며, 자체 적합성 인증 제도가 없다 | 자발적 프레임워크 | [AI Governance & Risk](../ai-governance/README.md), [AI Security Fundamentals](../fundamentals/README.md) | [NIST](https://www.nist.gov/itl/ai-risk-management-framework) |
| *NIST AI 600-1* | *NIST AI RMF 1.0*을 생성형 AI(Generative AI)에 적용하기 위한 분야 공통 프로파일(Cross-sectoral Profile)이자 보완 자료. 생성형 AI 특유의 위험을 식별하고 위험 관리 조치를 제안한다. *NIST AI RMF 1.0*을 대체하지 않는다 | 프로파일 | [AI Governance & Risk](../ai-governance/README.md), [LLM Security](../llm-security/README.md) | [NIST](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning)의 공격·완화 분류와 용어. 예측형 AI(Predictive AI)와 생성형 AI를 구분해 공격 유형(회피·포이즈닝·프라이버시 공격, 생성형 AI는 오용 포함)을 분류하고, 공격 목표(Attacker Goals and Objectives), 공격자의 능력·지식, 수명주기 단계를 함께 분석한다. 생성형 AI에 대해서는 직접·간접 프롬프트 인젝션(Prompt Injection)과 에이전트 관련 공격·완화도 다룬다. 방어의 한계도 함께 적는다. 모든 공격을 망라한 완결 목록이 아니라 향후 표준·실무 지침을 위한 공통 분류·용어 기반이며, 공격자 행동을 단계별로 나열하는 ATLAS와 같은 종류의 자료가 아니다 | 분류·용어 자료(기술 보고서) | [ML Security](../ml-security/README.md), [LLM Security](../llm-security/README.md), [AI Security Fundamentals](../fundamentals/README.md) | [NIST CSRC](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) |
| *NIST SP 800-218A* | 생성형 AI·이중 용도 파운데이션 모델(Dual-Use Foundation Model) 개발을 위한 SSDF(*NIST SP 800-218*) 커뮤니티 프로파일(Community Profile). SSDF를 대체하지 않고 함께 쓰며, AI 모델 개발에 필요한 보안 개발 실천을 보완한다 | 보안 개발 지침 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) | [NIST CSRC](https://csrc.nist.gov/pubs/sp/800/218/a/final) |
| *NIST SP 1270* | AI 시스템의 편향(Bias)을 식별·이해·관리하기 위한 개념과 접근 방법을 제시하고, 관련 표준화의 기반을 논의하는 연구 보고서. 확립된 규범적 표준이나 인증 요구사항이 아니다 | 연구 보고서 | [AI Governance & Risk](../ai-governance/README.md) | [NIST](https://www.nist.gov/publications) |

- *NIST SP 800-218*(SSDF), *NIST SP 800-61 Rev. 3*(사고 대응(Incident Response)), *NIST SP 800-115*(보안 시험), *NIST SP 800-88 Rev. 2*(매체 삭제(Media Sanitization)) 같은 일반 지침은 [Security Fundamentals References](../../security-fundamentals/references/README.md)를 따른다.

### 3.4 ISO/IEC 국제표준

모두 유료 표준이며, 명칭·역할·공개 요약만 둔다.

| 자료 | 역할 | 성격 | 주요 인용 문서 |
|------|------|------|-------------|
| *ISO/IEC 42001* | AI 관리체계(AIMS:AI Management System) 요구사항. 인증 기준이 된다. 인증이 법 준수를 자동으로 뜻하지 않는다 | 요구사항, 인증 가능 | [*ISO/IEC 42001* AI Management System](../ai-governance/iso-iec-42001-ai-management-system.md) |
| *ISO/IEC 42006* | *ISO/IEC 42001*에 따른 심사·인증을 수행하는 기관의 추가 요구사항. 조직이 아니라 인증기관(Certification Body)을 대상으로 한다 | 인증기관 요구사항 | [*ISO/IEC 42001* AI Management System](../ai-governance/iso-iec-42001-ai-management-system.md) |
| *ISO/IEC 42005* | AI 시스템이 개인·집단·사회에 미치는 영향의 평가 지침. 법적 영향 평가 의무와 구분된다 | 지침 | [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md) |
| *ISO/IEC 23894* | AI 위험 관리 지침. 인증 요구사항 표준이 아니다 | 지침 | [NIST AI Risk Management Framework](../ai-governance/nist-ai-rmf.md) |
| *ISO/IEC 22989* | AI 개념과 용어(AI 시스템 수명주기(Lifecycle)의 개념과 단계 포함) | 개념·용어 | [AI & ML Fundamentals](../fundamentals/ai-ml-fundamentals.md), [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md) |
| *ISO/IEC 5338* | AI 시스템 수명주기 프로세스(Life Cycle Processes). 머신러닝 기반과 휴리스틱 기반 시스템을 포함한다 | 프로세스 | [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md) |
| *ISO/IEC 38507* | 조직의 AI 활용이 거버넌스에 미치는 영향과 통치기구(Governing Body)의 감독 지침 | 거버넌스 지침 | [AI Governance Fundamentals](../ai-governance/ai-governance-fundamentals.md) |
| *ISO/IEC 8183* | AI 시스템 수명주기 전반의 데이터 수명주기(Data Lifecycle, 획득·생성·개발·배포·유지보수·폐기) 프레임워크 | 프레임워크 | [AI Data, Privacy & IP Governance](../ai-governance/ai-data-privacy-ip-governance.md) |
| *ISO/IEC 5259* 시리즈 | 분석·머신러닝(ML)용 데이터 품질 시리즈. Part 1 개요·용어·사례, Part 2 데이터 품질 측정, Part 3 데이터 품질 관리 요구사항·지침, Part 4 데이터 품질 프로세스 프레임워크, Part 5 데이터 품질 거버넌스 프레임워크. 별도의 기술 보고서인 *ISO/IEC TR 5259-6*은 데이터 품질 시각화 프레임워크를 다룬다(Part 1~5와 문서 유형이 다름) | 시리즈(국제표준 Part 1~5, 기술 보고서 Part 6) | [AI Data, Privacy & IP Governance](../ai-governance/ai-data-privacy-ip-governance.md) |

- 공식 카탈로그는 [ISO](https://www.iso.org/)에서 표준 번호로 찾는다.

### 3.5 정부 기관 공동 지침

| 자료 | 역할 | 지위 | 주요 인용 하위 영역 |
|------|------|------|----------------|
| *Deploying AI Systems Securely* | NSA 인공지능보안센터(AISC:Artificial Intelligence Security Center)가 CISA·FBI 및 호주·캐나다·뉴질랜드·영국의 사이버보안 기관과 공동으로 발표한 사이버보안 정보 시트(CSI:Cybersecurity Information Sheet). AI 시스템의 안전한 배포·운영을 위한 권고 | 권고(법적 의무 아님) | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| *AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems* | NSA 인공지능보안센터가 CISA·FBI 및 호주·뉴질랜드·영국의 사이버보안 기관과 공동으로 발표한 사이버보안 정보 시트. AI 개발·시험·운영 데이터의 보안 모범 사례. 공동 발표 기관 구성은 위 자료와 다르다 | 권고(법적 의무 아님) | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| NSA·CISA, *Open RAN Security Considerations* | 개방형 RAN 도입 시 보안 고려 사항. 통신망 AI 앱·다중 공급자 구조의 배경 | 권고(법적 의무 아님) | [Telecom AI Security](../telecom-ai-security/README.md) |

- 권고는 그 자체로 법적 의무가 아니지만, 계약·규제·내부 정책이 준수를 요구하면 해당 조직에는 별도 의무가 생길 수 있다.
- AI 보안 자료 안내는 [CISA](https://www.cisa.gov/ai)에 있고, 개별 문서의 원문은 발행 기관(NSA 등)의 발표 페이지에서 문서 제목으로 찾는다. 문서명은 파일명이 아니라 표지 제목으로 인용한다.

### 3.6 업계 프레임워크

| 자료 | 역할 | 지위 | 주요 인용 문서 |
|------|------|------|-------------|
| CSA MAESTRO | 에이전트 AI 시스템의 계층별 위협 모델링 프레임워크. ISO/IEC·NIST의 공식 표준이 아니다. 개인정보 위협 분석 방법론 LINDDUN의 하위 방법과 이름이 같을 수 있어 CSA MAESTRO로 구분해 쓴다 | 업계 프레임워크 | [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md) |
| MCP(Model Context Protocol) 규격 | 모델과 외부 도구·데이터를 잇는 개방형 규격. 개정이 활발하므로 인용한 판과 기능을 원문으로 확인한다 | 개방형 규격 | [Excessive Agency](../llm-security/excessive-agency.md) |

### 3.7 법·규제

| 자료 | 역할 | 주요 인용 문서 |
|------|------|-------------|
| EU AI Act(*Regulation (EU) 2024/1689*) | EU의 법적 구속력이 있는 위험 기반(Risk-based) AI 규정. 적용 대상과 의무 주체(제공자(Provider)·배포자(Deployer) 등)는 적용 범위 조항의 조건으로 판단한다 | [AI Regulation Landscape](../ai-governance/ai-regulation-landscape.md) |
| 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」(약칭 인공지능기본법, 대한민국) | 인공지능사업자를 인공지능개발사업자와 인공지능이용사업자로 구분하고, 사업자의 역할과 인공지능의 용도·영향(고영향 인공지능, 생성형 인공지능 등)에 따라 의무를 정한다. 국가·지방자치단체, 이용자, 영향받는 자도 법의 적용·보호 체계에 들어간다. EU AI Act의 역할 체계와 일대일로 대응시키지 않는다 | [AI Regulation Landscape](../ai-governance/ai-regulation-landscape.md) |
| GDPR 등 각 관할의 개인정보 보호법 | 학습·운영 데이터의 처리 근거(Lawful Basis)와 정보 주체(Data Subject) 권리. GDPR은 컨트롤러와 프로세서의 법적 지위와 직접 의무를 구분하며, 다른 관할의 법이 같은 체계를 갖는다고 일반화하지 않는다 | [AI Data, Privacy & IP Governance](../ai-governance/ai-data-privacy-ip-governance.md), [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |

- 법은 관할·적용 대상·의무 주체를 붙여 인용한다. 이 정의집은 법적 판단을 하지 않는다.

### 3.8 통신 AI 관련 규격

3GPP 규격(*TS 23.288*, *TS 28.104*, *TS 28.105*, *TS 28.312*, *TS 28.100*, *TR 37.817*, *TR 38.843*, *TR 33.866*, *TS 33.501 V19.7.0 (Release 19)*)과 O-RAN Alliance 규격은 [3GPP / O-RAN Standards](../../5g-security/references/3gpp-standards/README.md)를 기준으로 하며, 통신 AI에서의 쓰임은 [Telecom AI Security 3. 기준 표준](../telecom-ai-security/README.md#3-기준-표준)에 있다. 기술 보고서(3GPP TR)는 연구 결과이며 규범 요구사항이 아니다.

## 관련 문서

- 상위: [AI Security](../README.md)
- 일반 표준: [Security Fundamentals References](../../security-fundamentals/references/README.md)
- 클라우드 자료: [Cloud Security References](../../cloud-security/references/README.md)
- 5G 자료: [5G Security References](../../5g-security/references/README.md)
