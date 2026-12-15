# AI Security Assessment (AI 보안 점검·평가)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, ISO/IEC=국제표준화기구/국제전기기술위원회, AI=Artificial Intelligence, LLM=Large Language Model

AI 시스템을 **정해진 범위와 기준으로 평가하고, 통제가 실제로 있는지 점검하고, 공격자 관점에서 시험하고, 그 결과를 결정할 수 있는 보고서로 만드는 방법**을 다루는 하위 영역이다.
앞선 하위 영역이 AI 시스템의 구조와 위협, 방어를 설명했다면, 이 하위 영역은 그 방어가 **실제 시스템에서 작동하는지 확인하는 방법**을 다룬다. AI 시스템의 평가는 일반 소프트웨어와 달리 출력이 확률적이고, 동작이 코드뿐 아니라 데이터와 모델 가중치(Weight)로 정해지며, 사업자의 모델을 호출하는 경우 모델이 평가자 모르게 바뀔 수 있다. 그래서 "한 번 시험해서 통과했다"가 "안전하다"를 뜻하지 않는다.
중심 질문은 **무엇을 평가하는가, 어떤 기준으로 확인하는가, 실제로 뚫리는가, 그 결과를 누가 어떻게 결정하는가**다.

> 위험 평가(Risk Assessment)·위협 모델링(Threat Modeling)·보안 시험(Security Testing)의 일반 개념은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)과 [Secure Development](../../security-fundamentals/secure-development/README.md)에 있다. 이 하위 영역은 그 개념이 **AI 시스템에서 어떻게 달라지는가**를 다룬다.
> 모델 성능과 신뢰성의 평가(정확도·환각(Hallucination)·드리프트(Drift) 측정)는 [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md)에, LLM 애플리케이션의 위험별 시험은 [LLM Security](../llm-security/README.md)의 각 문서에 있다. 이 하위 영역은 그것들을 **하나의 평가 활동으로 묶는 방법**을 다룬다.

---

## 1. AI 보안 점검·평가 지도

### 1.1 평가하고 → 검증하고 → 시험하고 → 보고한다

| 활동 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 평가 기초 (Assessment Fundamentals) | 무엇을, 어느 범위에서, 어떤 증거로 평가하는가? | 평가 활동의 구분, 범위와 책임 경계, 접근 수준, 증거와 비결정적(Non-deterministic) 결과의 기록, 재평가 트리거, 안전한 수행 | [01](ai-security-assessment-fundamentals.md) |
| 위협 모델링 (Threat Modeling) | 어디로 들어와 무엇이 위험한가? | 구성 패턴별 데이터 흐름도(DFD:Data Flow Diagram), 위협 도출 기법의 선택, 성립 조건과 우선순위, 위협을 점검 항목과 시험 시나리오로 옮기기 | [02](ai-threat-modeling.md) |
| 요구사항 검증 (Verification) | 통제가 기준 요구사항을 충족하는가? | AISVS의 구조·검증 수준(Verification Level), 시스템 위험에 맞는 수준 선택, 요구사항을 점검 항목으로 쓰는 방법 | [03](ai-security-verification-standard.md) |
| 보안 시험 (Security Testing) | 통제가 실제 입력에서 작동하는가? | 기능·성능·부하·스트레스 시험(Functional, Performance, Load, and Stress Testing), 가드레일(Guardrail) 시험, 적대적 시험(Adversarial Testing), 반복·회귀 시험(Regression Testing) | [04](ai-security-testing.md) |
| 레드팀 (Red Teaming) | 공격자가 목표를 이룰 수 있는가? | 범위·목표·교전 규칙(Rules of Engagement), 모델 수준과 시스템 수준, 시나리오 설계, AI 보조 도구 | [05](ai-red-teaming.md) |
| 점검 (Checklist Review) | 영역별로 무엇을 확인해야 하는가? | 영역별 점검 항목과 통과 기준, 기준 자료 연결, 증거 유형, 자동·수동 구분 | [06](ai-security-checklist.md) |
| 보고 (Reporting) | 결과를 어떻게 결정으로 잇는가? | 발견사항(Finding) 분류, 보안 취약점(Vulnerability)과 모델 한계의 구분, 프레임워크 대응, 증거와 재현 단계, 완화 검증, 보고 대상별 소통 | [07](ai-assessment-report.md) |

- 일곱 활동은 이 지식베이스가 문서 배치를 위해 나눈 관점이며, 특정 표준의 공식 단계가 아니다. 실제 평가에서는 시험 결과가 위협 모델을 고치고, 보고 뒤의 완화 결과가 다음 평가의 범위가 된다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    S["범위·기준<br>01"] --> T["위협 모델링<br>02"]
    T --> V["요구사항 검증<br>03·06"]
    T --> X["시험·레드팀<br>04·05"]
    V --> F["발견사항"]
    X --> F
    F --> R["보고<br>07"]
    R --> D["완화 결정<br>시정·수용"]
    D --> S
```

텍스트 설명: 먼저 평가 범위와 기준, 책임 경계를 정한다(01). 위협 모델링(02)으로 어디가 위험한지 정하고, 그 결과로 요구사항 검증·점검(03·06)과 시험·레드팀(04·05)의 우선순위를 정한다. 두 갈래의 발견사항을 보고서(07)로 정리해 완화 결정(시정, 위험 수용(Risk Acceptance))으로 잇고, 결정과 완화 결과가 다음 평가의 범위가 된다. 이 그림은 설명용 모델이다.

### 1.2 AI에서 달라지는 것

| 일반 소프트웨어 | AI 시스템에서 | 평가에 미치는 영향 |
|--------------|------------|------------------|
| 같은 입력에 같은 출력 | 출력이 확률적이라 같은 입력에도 결과가 다를 수 있음 | 시험을 한 번이 아니라 반복해 비율로 기록하고, 모델·설정·도구가 바뀌면 다시 한다 |
| 코드가 동작을 정함 | 데이터와 가중치가 동작을 정함 | 코드 변경이 없어도 모델·데이터·검색 문서가 바뀌면 재평가 대상이 된다 |
| 입력은 정해진 형식 | 자연어·이미지 같은 자유 형식 입력이 지시를 담을 수 있음 | 입력 공간(Input Space)이 넓어 시험 입력의 변형과 간접 경로(검색 문서·도구 결과)를 함께 다룬다 |
| 평가자가 전체 구성을 통제 | 외부 모델 API를 쓰면 모델 계층은 사업자가 운영하고 평가자 모르게 바뀔 수 있음 | 평가 시점의 모델 버전을 기록하고, 사업자 계층은 사업자 자료와 계약으로 확인하며, 시험은 이용 조건 안에서 한다 |
| 평균 성능이 곧 품질 | 평균 입력에서 좋아도 공격자가 고른 입력에서는 실패할 수 있음 | 성능 평가와 보안 평가를 구분하고, 공격 성공률(ASR:Attack Success Rate)·영향 범위를 따로 본다 |
| 오류는 예외로 드러남 | 틀린 출력도 정상 응답처럼 나옴 | 보안 취약점과 모델 한계를 구분해 분류한다 |
| 시험 부작용은 시험 환경 안 | 에이전트는 도구를 실행해 외부 시스템에 부작용을 냄 | 시험 환경과 도구를 격리하고 비용·호출 상한을 둔다 |

### 1.3 평가 활동의 구분

비슷해 보이는 활동은 목적과 질문, 증거, 결과가 다르다. 아래 구분은 이 지식베이스의 설명 체계이며 표준의 공식 분류가 아니고, 서로 배타적이지도 않다. 예를 들어 레드팀 결과는 위험 평가의 입력이 되고, 요구사항 검증은 시험과 설정 확인을 방법으로 쓴다.

| 활동 | 질문 | 결과 | 문서 |
|------|------|------|------|
| 위험 평가 | 어떤 위험이 얼마나 큰가? | 위험 목록과 수준, 처리 선택 | [01](ai-security-assessment-fundamentals.md), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md) |
| 위협 모델링 | 어떤 공격이 어떤 조건에서 가능한가? | 위협 목록, 성립 조건, 통제 후보 | [02](ai-threat-modeling.md) |
| 요구사항 검증 | 기준 요구사항을 충족하는가? | 요구사항별 충족 여부와 증거 | [03](ai-security-verification-standard.md), [06](ai-security-checklist.md) |
| 보안 시험 | 통제가 정해진 시나리오에서 작동하는가? | 시험 기록(조건·성공 비율·영향) | [04](ai-security-testing.md) |
| 레드팀 | 목표 지향 공격으로 시스템이 뚫리는가? | 공격 경로, 영향, 탐지·대응 여부 | [05](ai-red-teaming.md) |
| 성능·신뢰성 평가 | 정상 입력에서 정확하고 믿을 만한가? | 지표·벤치마크 결과 | [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |
| 안전성 평가 | 해로운 출력을 막는가? | 거절률(Refusal Rate)·과잉 거절률(Over-refusal Rate) | [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md) |
| 감사·인증 | 기준 충족을 독립적으로 말할 수 있는가? | 감사 의견(Audit Opinion)·인증 | [AI Governance & Risk](../ai-governance/README.md) |

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 위협 모델링 | [Threat Modeling Fundamentals](../../security-fundamentals/threat-modeling/threat-modeling-fundamentals.md), [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [Attack Trees](../../security-fundamentals/threat-modeling/attack-trees.md) | AI 구성 패턴별 데이터 흐름도와 위협 도출 |
| 위험 평가·점수화·처리 | [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md), [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md) | AI 발견사항의 등급 기준과 보안 취약점·모델 한계의 구분 |
| 보안 시험 | [Security Testing](../../security-fundamentals/secure-development/security-testing.md) | 확률적 출력에 맞춘 반복 시험과 적대적 시험 |
| 공격자 모방 | [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md) | AI 시스템 레드팀의 범위와 방법 |
| 통제 평가(Control Assessment) | [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) | AI 통제의 점검 항목과 증거 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 AI 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [AI Security Fundamentals](../fundamentals/README.md) | 위협 모델과 공격 표면(Attack Surface), 신뢰성 평가, 보안과 안전의 구분이 평가의 입력 |
| [LLM Security](../llm-security/README.md) | 위험별 시험 방법과 [LLM Security in Practice](../llm-security/llm-security-in-practice.md)의 점검 절차를 AI 시스템 일반으로 넓힌다 |
| [ML Security](../ml-security/README.md) | 회피·포이즈닝·추출·추론(Inference) 공격의 원리와 시험 대상 |
| [AI Infrastructure Security](../ai-infrastructure-security/README.md) | 서빙·저장소·공급망(Supply Chain) 통제의 점검 대상 |
| [AI Governance & Risk](../ai-governance/README.md) | 위험 관리(Risk Management) 체계와 감사·인증이 평가의 요구와 보고 대상을 정함 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [AI Security Assessment Fundamentals](ai-security-assessment-fundamentals.md) | 평가 활동의 구분, 평가 범위(데이터·모델·파이프라인·애플리케이션·에이전트·인프라)와 책임 경계, 접근 수준과 모델 수준·시스템 수준 평가, 보안·안전·성능 평가의 구분, 증거와 비결정적 결과의 기록, 재평가 트리거, 안전한 평가 수행 | 핵심 |
| 02 | [AI Threat Modeling](ai-threat-modeling.md) | 구성 패턴별(RAG·도구 호출(Tool Calling) 에이전트·다중 에이전트(Multi-Agent)·학습 파이프라인·외부 모델 소비) 데이터 흐름도, 위협 도출 기법(STRIDE·공격 트리·ATLAS 기반 시나리오·에이전트 계층 틀·프라이버시 위협)의 선택, 성립 조건과 우선순위, 위협을 점검 항목·시험 시나리오로 옮기기 | 핵심 |
| 03 | [AI Security Verification Standard](ai-security-verification-standard.md) | AISVS의 구조(요구사항 영역·검증 수준), 시스템 위험에 맞는 수준 선택, 요구사항을 점검 항목과 증거로 바꾸는 방법, 다른 프레임워크와의 대응 | 핵심 |
| 04 | [AI Security Testing](ai-security-testing.md) | 기능·성능·부하·스트레스·예외 처리 시험, 가드레일 시험, 입력·출력·도구 경로의 적대적 시험, 반복 시험과 회귀 시험, 자동화 도구의 쓰임과 한계 | 확장 |
| 05 | [AI Red Teaming](ai-red-teaming.md) | 범위·목표·교전 규칙, 모델 수준과 시스템 수준 레드팀, 시나리오 설계(ATLAS 활용), 팀 구성, AI 보조 도구, 사업자 이용 정책 | 확장 |
| 06 | [AI Security Checklist](ai-security-checklist.md) | 영역별 점검 항목과 통과 기준, AISVS·OWASP·ATLAS 연결, 증거 유형, 자동 점검과 수동 확인의 구분 | 핵심 |
| 07 | [AI Assessment Report](ai-assessment-report.md) | 보고서 구성, 발견사항 기록 양식, 심각도(Severity)·악용 가능성(Exploitability)·재현성(Reproducibility)·업무 영향에 따른 분류, 보안 취약점과 모델 한계의 구분, 완화 검증과 재시험(Retest), 보고 대상별 소통 | 핵심 |

- **핵심 과정(01·02·03·06·07)**: 평가 범위와 방법을 정하고(01), 위협을 모델링하고(02), 기준 요구사항으로 검증하고(03·06), 결과를 보고해 결정으로 잇는다(07).
- **확장 과정(04·05)**: 시험과 공격자 관점의 검증이 필요한 조직은 04·05를 읽는다. 시험은 사업자 정책과 내부 승인 안에서만 한다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다. 06과 07은 점검·보고 양식을 중심으로 쓴다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 위협 모델링 | [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)은 공격 표면 지도·행위자·위협 개관·모델링 절차·STRIDE 적용·기록 양식, 02는 구성 패턴별 데이터 흐름도와 도출·우선순위·평가로의 연결 |
| 성능·신뢰성 평가 | [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md)은 지표·벤치마크·드리프트, 01·04는 보안 평가와의 구분과 보안 시험에서의 쓰임 |
| LLM 애플리케이션 점검 | [LLM Security in Practice](../llm-security/llm-security-in-practice.md)는 LLM 애플리케이션 점검 절차와 발견사항 예, 01·06·07은 AI 시스템 일반의 평가 방법과 양식 |
| 위험별 시험 방법 | [LLM Security](../llm-security/README.md)의 각 문서는 위험별 시험, 04는 시험 설계의 공통 방법 |
| 보안·안전 구분 | [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md)는 개념과 가드레일, 07은 발견사항 분류에서의 구분 |
| 위험 점수화 | [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)는 일반 방법, 07은 AI 발견사항에 적용할 때의 고려 |
| 일반 보안 시험 | [Security Testing](../../security-fundamentals/secure-development/security-testing.md)은 개발 단계의 SAST·DAST·SCA, 04는 AI 시스템 특유의 시험 |
| 모델 공격의 원리 | [ML Security](../ml-security/README.md)는 공격 원리와 방어, 04·05는 그 공격을 시험하는 방법 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>평가 기초"] --> B["02<br>위협 모델링"]
    B --> C["03<br>AISVS"]
    B --> D["04<br>시험"]
    D --> E["05<br>레드팀"]
    C --> F["06<br>점검"]
    D --> G["07<br>보고"]
    E --> G
    F --> G
```

텍스트 설명: 평가 기초(01)가 범위와 방법의 틀을 주고, 위협 모델링(02)이 무엇을 확인할지 정한다. 위협 모델은 요구사항 검증(03)과 시험(04)으로 나뉘고, 시험의 방법은 레드팀(05)으로 이어진다. 요구사항 검증은 점검 항목(06)으로 구체화된다. 점검(06)·시험(04)·레드팀(05)의 발견사항은 모두 보고(07)로 모인다.

### 권장 학습 우선순위

1. **무엇을 평가하는가** — 범위, 책임 경계, 증거와 비결정적 결과의 기록 (01)
2. **무엇이 위험한가** — 구성 패턴별 위협 모델링 (02)
3. **어떤 기준으로 확인하는가** — AISVS와 점검 항목 (03, 06)
4. **결과를 어떻게 정리하는가** — 보고서와 완화 검증 (07)
5. **필요에 따라** — 시험과 레드팀 (04, 05)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 검증 요구사항 | 업계 표준 | OWASP AISVS 1.01 — AI 시스템 보안 검증 요구사항 | [03](ai-security-verification-standard.md), [06](ai-security-checklist.md) |
| LLM 위험 목록 | 업계 지침 | OWASP Top 10 for LLM Applications 2026 — 대표 위험의 인식 문서(Awareness Document). 완전한 요구사항 목록이나 인증 기준이 아님 | [02](ai-threat-modeling.md), [06](ai-security-checklist.md), [07](ai-assessment-report.md) |
| 에이전트 위험 목록 | 업계 지침 | OWASP Top 10 for Agentic Applications — 에이전트 고유 위험 | [02](ai-threat-modeling.md), [05](ai-red-teaming.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATLAS — AI 시스템 공격 전술·기법(Tactics and Techniques)·사례. 통과·실패 판정 기준이 아니며 완전한 목록도 아님 | [02](ai-threat-modeling.md), [05](ai-red-teaming.md), [07](ai-assessment-report.md) |
| 적대적 머신러닝(Adversarial Machine Learning) 분류 | 지침 | *NIST AI 100-2 E2025* — 공격·완화의 분류와 용어 | [02](ai-threat-modeling.md), [04](ai-security-testing.md) |
| AI 위험 관리 | 지침 | *NIST AI RMF 1.0* — 위험 관리 틀(측정 기능(Measure Function) 포함), *NIST AI 600-1* — 생성형 AI(Generative AI) 프로파일 | [01](ai-security-assessment-fundamentals.md), [07](ai-assessment-report.md) |
| 위험 평가 | 지침 | *NIST SP 800-30 Rev. 1* — 위험 평가 수행 지침(Guide for Conducting Risk Assessments) | [01](ai-security-assessment-fundamentals.md), [02](ai-threat-modeling.md) |
| 보안 시험 | 지침 | *NIST SP 800-115* — 정보보안 시험·평가의 기술 지침(계획·수행·분석·보고). AI 고유 방법은 위 자료로 보완 | [04](ai-security-testing.md), [05](ai-red-teaming.md) |
| 통제 평가 | 지침 | *NIST SP 800-53A Rev. 5* — 보안·개인정보 통제의 평가 절차(Assessing Security and Privacy Controls in Information Systems and Organizations) | [01](ai-security-assessment-fundamentals.md), [06](ai-security-checklist.md) |
| 에이전트 위협 모델링 | 업계 프레임워크 | CSA MAESTRO(Cloud Security Alliance) — 에이전트 AI 시스템의 계층별 위협 모델링 프레임워크. ISO/IEC·NIST의 공식 표준이 아님. 개인정보 위협 분석 방법론 LINDDUN의 하위 방법과 이름이 같을 수 있어 CSA MAESTRO로 구분해 쓴다 | [02](ai-threat-modeling.md) |

- 성격 열의 구분은 [Cloud Assessment 3. 기준 표준](../../cloud-security/assessment/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 자료마다 역할이 다르다. 한 자료가 다른 자료를 대신하지 않는다 → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할)
- 외부 모델 사업자의 시험·레드팀 정책은 공통 표준이 아니라 각 사업자의 이용 조건이다. 허용 활동과 금지 활동, 사전 통지·승인 요건이 사업자와 서비스에 따라 다르므로 시험 전에 현행 정책을 확인한다.
- 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다. 공통 정의는 [AI Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **공격 표면·위협 분류·위협 모델링 절차** → [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- **모델 성능·신뢰성 지표, 드리프트 측정** → [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md)
- **위험별 공격 원리와 방어** → [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md), [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **LLM 애플리케이션 점검 절차와 발견사항 예** → [LLM Security in Practice](../llm-security/llm-security-in-practice.md)
- **위험 관리 체계, 규제, 감사·인증** → [AI Governance & Risk](../ai-governance/README.md)
- **위험 평가·점수화·처리의 일반 방법** → [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)
- **개발 단계 보안 시험(SAST·DAST·SCA 등)** → [Security Testing](../../security-fundamentals/secure-development/security-testing.md)
- **클라우드 환경의 평가** → [Cloud Security Assessment](../../cloud-security/assessment/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 점검·평가 주제 |
|------|--------------------|
| Cloud | 관리형 모델 서비스의 평가 범위와 공동 책임(Shared Responsibility), 사업자 시험 정책 → [Cloud Security Assessment](../../cloud-security/assessment/README.md) |
| Web | LLM 애플리케이션도 웹·API 위에서 동작하므로 웹 점검을 함께 한다 → [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md) |
| Security Operations | 시험 결과로 탐지 규칙(Detection Rule)과 대응 절차를 검증한다 → [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md) |
| 5G | 통신망 운영에 쓰이는 AI의 평가 범위 → [Telecom AI Security](../telecom-ai-security/README.md) |
| PQC | 시스템의 암호 사용 현황 점검과 같은 틀로 본다 → [PQC Assessment](../../pqc-security/assessment/README.md) |
