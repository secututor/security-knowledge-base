# AI Security vs Safety

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, OWASP=Open Worldwide Application Security Project, AI=Artificial Intelligence, LLM=Large Language Model, RMF=Risk Management Framework

AI(Artificial Intelligence)의 **보안(Security)과 안전(Safety)이 무엇이 다르고 어디서 겹치는지, 그리고 Responsible AI 원칙·가드레일(Guardrail)·모델 검증·환경 격리 같은 통제가 각각 어느 목적에 쓰이는지**를 다루는 문서다.
두 말은 자주 섞여 쓰인다. 같은 출력 필터가 "보안 통제(Security Control)"로도 "안전 장치"로도 불리고, 한 팀이 둘을 함께 맡기도 한다. 그러나 다루는 위험의 원인과 평가 방법이 다르기 때문에, 구분하지 않으면 **한쪽 통제를 다른 쪽의 증거로 착각**하게 된다. 예를 들어 유해 표현을 잘 거르는 필터는 안전 평가에 좋은 근거지만, 그 필터가 있다고 데이터 유출이 막히지는 않는다.
위협의 분류는 [AI Attack Surface & Threat Model](ai-attack-surface-threat-model.md), 위험 관리 체계와 규제는 [AI Governance & Risk](../ai-governance/README.md), 가드레일·격리의 구현 상세는 [LLM Security](../llm-security/README.md)와 [AI Infrastructure Security](../ai-infrastructure-security/README.md)에 있다.

## 1. 개요 (What)

이 지식베이스에서는 두 말을 다음과 같이 구분한다. 아래 구분은 설명 모델이며 자료와 표준마다 경계를 다르게 긋는다.

| 구분 | 주로 다루는 질문 | 위험의 원인 | 예 |
|------|---------------|-----------|----|
| 보안 | 악의적인 행위자가 시스템·데이터·모델을 침해하거나 악용하는가? | 의도적인 공격 | 프롬프트 인젝션(Prompt Injection), 데이터 포이즈닝(Data Poisoning), 모델 추출(Model Extraction), 데이터 유출 |
| 안전 | 시스템이 사람·조직·사회에 해로운 결과를 내는가? | 공격이 없어도 생길 수 있음(설계·데이터·사용 방식) | 위험한 조언, 편향된 판단, 잘못된 자동 행동, 유해 콘텐츠 생성 |
| 겹치는 곳 | 공격이 안전 사고를 일으키거나, 한 통제가 두 목적에 쓰임 | 둘 다 | 정책 우회(Jailbreak)로 유해 내용 생성, 오염된 데이터로 만든 위험한 판단 모델, 출력 필터 |

*NIST AI RMF 1.0*은 신뢰할 수 있는 AI(Trustworthy AI)의 특성으로 안전(Safe)과 보안·복원력(Secure and Resilient)을 서로 구분된 특성으로 제시한다. 한쪽을 만족한다고 다른 쪽이 자동으로 만족되지 않는다는 뜻이다.

비유하면 보안은 **도둑과 방화범을 막는 일**이고, 안전은 **전기 배선과 비상구를 제대로 만드는 일**이다. 자물쇠가 튼튼해도 배선이 엉망이면 불이 나고, 배선이 완벽해도 문이 열려 있으면 도둑이 든다. 방화범이 낸 불은 두 문제에 모두 걸친다.

| 질문 | 절 |
|------|:---:|
| 보안과 안전은 무엇으로 구분하는가? | [3.1](#31-보안과-안전의-구분) |
| Responsible AI 원칙은 무엇인가? | [3.2](#32-responsible-ai-원칙) |
| LLM 가드레일은 무엇이고 어디까지 믿을 수 있는가? | [3.3](#33-llm-가드레일) |
| 모델은 어떻게 검증하는가? | [3.4](#34-모델-검증-기법) |
| AI 환경은 어떻게 격리하는가? | [3.5](#35-ai-환경-격리) |
| 통제를 목적별로 어떻게 정리하는가? | [3.6](#36-통제-목적별-정리) |

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 구분하는가

| 관점 | 보안 | 안전 |
|------|------|------|
| 주요 원인 | 악의적 공격자와 무단 접근, 그것을 가능하게 하는 취약점(Vulnerability, 적응하는 공격자(Adaptive Adversary)가 방어를 보고 방법을 바꿈) | 의도된 기능·오작동·설계 결함·환경과 사용 조건(의도적 악용도 고려 대상이 될 수 있음) |
| 주된 평가 | 위협 모델, 공격 시나리오, 레드팀(Red Teaming), 취약점 평가(Vulnerability Assessment) | 위험 분석, 시험·검증, 실제 사용 조건과 극한 상황 평가 |
| 주된 통제 | 접근 제한, 인증·인가(Authorization), 격리, 방어·탐지 | 위험 제거·감소, 안전장치(차단 장치 등 강제 통제 포함), 운영 제한, 사람 검토 |
| 실패의 의미 | 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability) 침해 등(공격 성공 가능성과 피해 규모로 평가) | 사람·재산·환경 등에 대한 위해(빈도·심각도로 평가하되 단 한 번의 치명적 사고도 중시) |
| 주로 맡는 조직 | 보안 조직 | 제품·위험 관리·윤리·법무 조직(조직마다 다름) |

- 이 비교는 주된 목적과 접근 방식의 경향이며 상호 배타적이지 않다. 보안은 악의적 공격과 무단 접근으로부터 시스템과 데이터를 보호하는 데, 안전은 의도된 기능과 오작동으로 사람·환경·재산에 생길 수 있는 위해를 예방하거나 줄이는 데 중점을 둔다. 안전 평가도 악의적 사용과 최악 조건을 고려하고, 보안 평가도 정상 운영 환경과 사용자 피해를 고려한다. 보안도 위험 감소(Risk Mitigation)를 추구하고, 안전도 강제 통제를 쓴다.
- 구분하는 목적은 **각 통제가 어떤 위험에 대한 증거인지 정확히 말하기 위해서**다. "안전 필터 통과율 99%"는 공격 저항의 증거가 아니고, "침투 시험(Penetration Testing) 통과"는 편향이 없다는 증거가 아니다.

### 2.2 겹치는 곳

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["공격<br>의도적 침해"] --> S["보안 사고<br>유출·변조·중단"]
    A --> H["해로운 결과<br>사람·조직 피해"]
    N["공격 없음<br>설계·데이터·사용"] --> H
    S --> H
```

텍스트 설명: 공격은 보안 사고(Security Incident, 데이터 유출, 모델 변조, 서비스 중단)를 일으키고, 그 일부는 사람·조직에 대한 해로운 결과로 이어진다. 공격이 없어도 설계 결함, 편향된 데이터, 부적절한 사용 방식으로 해로운 결과가 생길 수 있다. 정책 우회처럼 공격이 곧바로 해로운 출력을 만드는 경우도 있다. 이 그림은 설명용 모델이다.

## 3. 상세 (Details)

### 3.1 보안과 안전의 구분

| 항목 | 보안 질문 | 안전 질문 |
|------|----------|----------|
| 데이터 | 누가 학습 데이터(Training Data)를 오염시킬 수 있는가? | 학습 데이터가 실제 사용 집단을 고르게 담는가? |
| 모델 | 모델 파일을 누가 바꾸거나 빼낼 수 있는가? | 모델이 위험한 상황에서 어떻게 동작하는가? |
| 입력 | 조작된 입력으로 동작을 바꿀 수 있는가? | 평범한 사용자가 위험한 요청을 하면 어떻게 되는가? |
| 출력 | 출력으로 비밀이 새거나 인젝션이 전달되는가? | 출력이 해롭거나 차별적이거나 틀린가? |
| 행동 | 공격자가 에이전트의 권한을 쓸 수 있는가? | 에이전트가 의도와 다른 해로운 행동을 하는가? |
| 운영 | 침해를 탐지·대응할 수 있는가? | 해로운 결과를 발견·보고·시정할 수 있는가? |

- 정책 우회는 대표적인 겹침이다. 모델의 안전 동작을 피하려는 **의도적 공격**이므로 보안 평가 대상이고, 결과가 **해로운 출력**이 될 수 있으므로 안전 평가 대상이다. 다만 정책 우회의 성공과 실제 위해의 발생은 따로 평가한다. 위협 분류의 상세는 [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](ai-attack-surface-threat-model.md#33-적대적-위협-개관)에 있다.

### 3.2 Responsible AI 원칙

Responsible AI는 AI를 **사람과 사회에 이롭고 공정하며 책임 있게** 만들고 쓰기 위한 원칙의 묶음이다. 원칙의 목록과 이름은 기관·기업·법령마다 다르다. 자주 나오는 원칙은 다음과 같다.

| 원칙 | 뜻 | 보안과의 관계 |
|------|----|-------------|
| 투명성(Transparency) | AI를 쓴다는 사실, 목적, 한계, 데이터 사용을 알림 | 사고 시 영향 범위 설명의 기반 |
| 설명 가능성(Explainability) | 결과가 어떻게 나왔는지 이해할 수 있는 설명을 제공 | 오염·조작의 탐지와 조사에 도움(완전한 증거는 아님) |
| 해석 가능성(Interpretability) | 모델 내부 구조나 작동 원리를 사람이 이해할 수 있는 정도 | 설명 가능성과 구분해 쓰는 자료가 많지만 정의가 하나로 확정되어 있지는 않음. *NIST AI RMF 1.0*은 두 개념을 하나의 특성(Explainable and Interpretable)으로 묶음 |
| 공정성(Fairness)과 편향 인식 | 집단 간 부당한 차별을 줄이고 편향을 식별·관리 | 포이즈닝이 특정 집단에 편향을 심을 수 있음 |
| 책임추적성(Accountability) | 결정과 결과에 책임질 주체와 기록이 있음 | 감사 기록(Audit Log), 승인 기록과 같은 기반 |
| 프라이버시 | 개인정보를 보호하고 목적 안에서 씀 | 학습 데이터 추출·추론(Inference) 공격 대응과 겹침 |
| 신뢰성·안전 | 의도한 대로 동작하고 해로운 결과를 피함 → [AI Reliability & Evaluation](ai-reliability-evaluation.md) | 견고성(Robustness)은 공격 저항과 겹침 |
| 포용성 | 다양한 사용자가 접근하고 혜택을 받음 | 접근성(Accessibility)·언어 지원과 관련 |

- **편향(Bias)** 은 데이터에서만 오지 않는다. *NIST SP 1270*은 AI의 편향을 체계적(Systemic) 편향, 통계적·계산적(Statistical and Computational) 편향, 인간(Human) 편향으로 나눠 본다 → [5.2](#52-편향의-유형)
- 원칙은 그 자체로 통제가 아니다. 원칙을 평가 기준·승인 절차·기록 같은 운영 통제로 옮겨야 효과가 있다. 원칙을 관리 체계로 운영하는 방법(*ISO/IEC 42001* 등)과 법적 요구(EU AI Act 등)는 [AI Governance & Risk](../ai-governance/README.md)에서 다룬다.

### 3.3 LLM 가드레일

**가드레일(Guardrail)** 은 LLM(Large Language Model) 애플리케이션의 입력·출력·행동이 정해진 정책 범위를 벗어나지 않게 하는 통제의 묶음이다. 한 가지 기술이 아니라 여러 층의 조합이다.

| 층 | 통제 예 | 주된 목적 |
|----|--------|----------|
| 입력 | 입력 검증(Input Validation, 길이·형식), 프롬프트 인젝션 탐지, 민감 정보 탐지, 주제 제한 | 보안·안전 |
| 컨텍스트 | 신뢰할 수 없는 콘텐츠 표시, 권한에 맞는 문서만 포함 | 보안 |
| 모델 | 안전 학습, 시스템 지시(System Prompt) | 안전(보안은 보조) |
| 출력 | 유해성 분류, 민감 정보 가림(Redaction), 형식 검증, 근거 대조 | 안전·보안 |
| 행동 | 도구 허용 목록(Allowlist), 인자 검증, 승인, 실행 격리 | 보안 |
| 감시 | 입력·출력·도구 호출(Tool Calling) 기록, 이상 탐지, 사용자 신고 | 보안·안전 |

- **가드레일의 분류기(Classifier)도 모델이다.** 오탐(False Positive)과 미탐(False Negative)이 있고, 우회 입력(다른 언어, 인코딩, 나눠 보내기(Payload Splitting))에 약할 수 있으며, 언어·분야마다 성능이 다르다. 가드레일 통과가 안전·보안의 증명이 아니다.
- 우회될 수 있는 층(모델·입력·출력 분류)과 강제되는 층(권한·허용 목록·격리)을 구분한다. 보안 경계는 강제되는 층에 둔다 → [Generative AI & LLM Fundamentals 4. 보안 관점](generative-ai-llm-fundamentals.md#4-보안-관점-security-relevance)
- 과잉 차단도 실패다. 정상 요청을 너무 많이 막으면 사용자가 우회 방법을 찾거나 통제를 끄게 된다. 차단률과 과잉 차단률을 함께 잰다.

### 3.4 모델 검증 기법

모델이 **의도한 요구를 만족하는지(검증, Verification)** 와 **실제 용도에 맞는지(확인, Validation)** 를 여러 기법으로 본다. 두 말의 구분은 자료마다 다르다.

| 기법 | 무엇을 보는가 | 한계 |
|------|-------------|------|
| 평가 세트(Evaluation Set) 시험 | 정해진 데이터에서의 성능·안전 동작 → [AI Reliability & Evaluation](ai-reliability-evaluation.md) | 평가 세트 밖 입력은 알 수 없음 |
| 견고성 시험 | 입력을 조금 바꿨을 때 결과가 유지되는가 | 시험한 변형 범위만 보장 |
| 적대적 시험(Adversarial Testing)·레드팀 | 공격자가 고른 입력에서 실패하는가 → [AI Security Assessment](../ai-security-assessment/README.md) | 시험자의 능력·시간에 좌우, 실패 부재를 증명하지 못함 |
| 공정성 평가 | 집단별 성능·결과 차이 | 집단 정보가 필요하고 공정성 기준끼리 충돌할 수 있음 |
| 설명 가능성 분석 | 어떤 입력 특성이 결과에 영향을 줬는가 | 설명 기법의 결과가 실제 내부 동작과 다를 수 있음 |
| 형식 검증(Formal Verification) | 특정 입력 영역과 명시된 성질(작은 입력 변화에 대한 견고성, 출력 범위, 안전 속성 등)에 대해 수학적 보장을 제공 | 모델 규모와 계산 복잡도가 커질수록 확장성·실용성에 한계가 있어, 대규모 모델 전체에 대한 일반적이고 완전한 형식 검증은 어렵다고 봄 |
| 회귀 시험(Regression Testing) | 모델·프롬프트·설정 변경 후 기존 동작 유지 | 고정 시험 세트가 새 위험을 반영하지 못할 수 있음 |
| 무결성·출처 검증 | 배포된 모델이 승인된 그 모델인가(해시·서명·출처 기록) → [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](ai-system-architecture-lifecycle.md#35-데이터-출처와-계보) | 승인 전부터의 결함은 알 수 없음 |

- 모델 워터마킹(Model Watermarking, 모델에 소유권 식별 신호를 심거나 특정 입력에 대한 응답 패턴으로 소유권을 입증)과 모델 핑거프린팅(Model Fingerprinting, 모델 고유의 출력 특성으로 모델을 식별)은 모델의 소유권·출처 확인에, 출력 워터마킹(Output Watermarking)은 생성 콘텐츠의 출처 표시에 쓰인다. 목적이 다른 기술이며, 제거·위조·덮어쓰기 공격(Removal·Forgery·Overwriting Attacks)에 대한 견고성과 성능 저하 면에서 기법마다 한계가 다르다.
- 한 기법으로 끝나지 않는다. 용도의 위험 수준에 맞춰 기법을 조합하고 결과를 승인 기록에 남긴다.

### 3.5 AI 환경 격리

격리는 **한 구성 요소가 침해되거나 잘못 동작해도 피해가 다른 곳으로 퍼지지 않게** 하는 통제다. 이 문서는 개관만 다루고, 구현은 각 문서로 넘긴다.

| 격리 대상 | 방법(예) | 막으려는 것 | 상세 |
|-----------|--------|-----------|------|
| 학습 환경과 운영 환경 | 계정·네트워크·자격 증명(Credential) 분리 | 학습 환경 침해의 운영 전파 | [AI System Architecture & Lifecycle](ai-system-architecture-lifecycle.md) |
| 코드 실행·화면 조작 도구 | 샌드박스(Sandbox), 컨테이너·가상 머신(VM:Virtual Machine), 자격 증명 미탑재 | 에이전트가 실행한 코드의 환경 침해 | [Agentic AI Systems 3.7 권한과 격리 설계의 출발점](agentic-ai-systems.md#37-권한과-격리-설계의-출발점) |
| 네트워크 송신 | 송신 대상 허용 목록, 프록시 | 데이터 반출, 외부 명령 수신 | [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md) |
| 테넌트·사용자 | 저장소·색인·메모리 분리, 요청 단위 권한 | 다른 사용자 데이터 노출 | [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스) |
| 가속기 | 하드웨어 분할, 전용 자원, 작업 사이 초기화 | 메모리 잔류 데이터, 공유 자원 간섭 | [AI System Architecture & Lifecycle 3.9 AI 하드웨어 인프라](ai-system-architecture-lifecycle.md#39-ai-하드웨어-인프라) |
| 외부 모델 시험 | 격리 환경에서 로드·평가 | 로드 시 코드 실행, 숨은 동작 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |

- 격리의 강도는 방법마다 다르다. 컨테이너는 호스트 커널을 공유하므로 하이퍼바이저 기반 가상 머신보다 격리 수준이 낮을 수 있다. 시스템 호출 제한(System Call Filtering), 강제 접근 통제(MAC:Mandatory Access Control), 루트 권한 없는 실행(Rootless Execution), 전용 런타임으로 격리를 강화할 수 있으며, 신뢰할 수 없는 코드를 실행하거나 높은 격리가 필요하면 가상 머신이나 별도 샌드박스 환경을 검토한다 → [Container Security](../../cloud-security/cloud-native/container-security.md)

### 3.6 통제 목적별 정리

| 통제 | 보안 목적 | 안전 목적 | 한계 |
|------|----------|----------|------|
| 출력 유해성 분류 | 정책 우회 결과 차단 | 유해 콘텐츠 감소 | 우회 가능, 오탐·미탐 |
| 프롬프트 인젝션 탐지 | 지시 덮어쓰기(Instruction Override) 탐지 | — | 우회 가능, 탐지만으로 경계가 되지 않음 |
| 도구 권한·허용 목록 | 조작된 행동의 피해 제한 | 잘못된 자동 행동의 피해 제한 | 허용된 범위 안의 오용은 못 막음 |
| 사람 승인 | 위험 행동 차단 | 해로운 결정 방지 | 승인 피로·자동화 편향(Automation Bias)·형식적 승인·책임 분산(Diffusion of Responsibility). 독립 검토·권한 제한·감사와 함께 써야 함 |
| 안전 학습 | 정책 우회를 어렵게 함 | 해로운 출력 감소 | 미세 조정(Fine-tuning)으로 약해질 수 있음, 우회 가능 |
| 공정성 평가 | 편향 포이즈닝 탐지에 도움 | 차별 감소 | 기준 선택에 따라 결과가 다름 |
| 레드팀 | 공격 경로 발견 | 해로운 동작 발견 | 실패 부재를 증명하지 못함 |
| 격리 | 침해 확산 방지 | 오작동 확산 방지 | 격리 경계 자체의 결함 |
| 기록·감시 | 탐지·조사 | 해로운 결과 발견·시정 | 기록 속 개인정보 보호 필요 |

- 같은 통제를 두 목적에 쓰는 것은 효율적이지만, **어느 목적의 효과를 재는지 밝혀야** 한다. 안전 목적으로만 평가한 필터를 보안 통제로 보고하지 않는다.

## 4. 보안 관점 (Security Relevance)

보안과 안전을 구분하는 이유는 **통제의 효과를 정확한 위험에 연결하기 위해서**다. 아래 실수는 대부분 한쪽의 통제나 평가를 다른 쪽의 증거로 쓰는 데서 나온다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 안전 필터를 보안 경계로 사용 | 우회 입력으로 데이터 유출·권한 오용 | 보안 경계는 권한·허용 목록·격리처럼 강제되는 통제로 |
| 침투 시험 통과를 편향·안전의 근거로 보고 | 해로운 결과를 놓침 | 안전 평가(공정성·유해성·위험 상황)를 별도로 수행 |
| 안전 평가 결과를 공격 저항의 근거로 보고 | 적응하는 공격자에 대한 평가 부재 | 적대적 시험·레드팀 별도 수행 |
| Responsible AI 원칙을 선언만 함 | 운영에서 아무것도 바뀌지 않음 | 원칙을 평가 기준·승인 절차·기록으로 옮김 |
| 가드레일 분류기의 성능을 확인하지 않음 | 미탐으로 유해 출력 통과, 과잉 차단으로 통제 무력화 | 오탐·미탐률을 언어·분야별로 측정 |
| 설명 가능성 결과를 내부 동작의 증거로 사용 | 잘못된 조사 결론 | 설명은 참고 정보로, 다른 증거와 함께 판단 |
| 모델 검증을 배포 전에 한 번만 함 | 모델·프롬프트·데이터 변경 후 결함 | 변경마다 회귀 시험 |
| 코드 실행 도구를 운영 환경과 같은 곳에서 실행 | 실행 코드가 운영 자격 증명·데이터에 접근 | 격리된 실행 환경, 송신 제한 |
| 보안과 안전의 책임 조직을 정하지 않음 | 겹치는 위험(정책 우회 등)이 양쪽에서 빠짐 | 겹치는 위험의 책임과 협업 절차를 정함 |

## 5. 심화 (Advanced)

### 5.1 신뢰할 수 있는 AI의 특성

*NIST AI RMF 1.0*은 신뢰할 수 있는 AI의 특성을 다음과 같이 제시한다.

| 특성 | 이 지식베이스에서 주로 다루는 곳 |
|------|------------------------------|
| Valid and Reliable | [AI Reliability & Evaluation](ai-reliability-evaluation.md) |
| Safe | 이 문서 |
| Secure and Resilient | [AI Attack Surface & Threat Model](ai-attack-surface-threat-model.md), 이 문서 |
| Accountable and Transparent | 이 문서, [AI Governance & Risk](../ai-governance/README.md) |
| Explainable and Interpretable | 이 문서 |
| Privacy-Enhanced | [AI System Architecture & Lifecycle 3.6 학습 데이터의 개인정보 보호](ai-system-architecture-lifecycle.md#36-학습-데이터의-개인정보-보호) |
| Fair with Harmful Bias Managed | 이 문서 |

- 특성끼리는 서로 절충될 수 있다(예: 설명 가능성과 성능, 프라이버시와 정확도). 어느 특성을 얼마나 우선할지는 용도와 위험에 따라 정한다.

### 5.2 편향의 유형

*NIST SP 1270*은 AI의 편향을 세 범주로 나눠 본다.

| 범주 | 뜻 | 예 |
|------|----|----|
| 체계적 편향(Systemic Bias) | 제도·관행이 특정 집단에 불리하게 작동해 생기는 편향 | 과거 차별이 반영된 기록을 학습 데이터로 사용 |
| 통계적·계산적 편향(Statistical and Computational Bias) | 표본·측정·모델링 과정에서 생기는 편향 | 특정 집단이 적게 표본된 데이터, 대리 변수(Proxy Variable) 사용 |
| 인간 편향(Human Bias) | 설계·레이블링·사용 과정의 사람의 인지 편향(Cognitive Bias) | 레이블 작업자의 고정 관념, 자동화 편향 |

- 편향은 기술만으로 해결되지 않는다. 데이터 개선, 평가, 사용 방식, 거버넌스를 함께 다룬다.

### 5.3 설명 가능성 기법

| 구분 | 설명 | 예 |
|------|------|----|
| 전역 설명(Global Explanation) | 모델 전체가 어떤 특성을 중요하게 쓰는가 | 특성 중요도(Feature Importance) |
| 지역 설명(Local Explanation) | 특정 결과 하나가 왜 나왔는가 | 특성 기여도 분석(SHAP:SHapley Additive exPlanations, LIME:Local Interpretable Model-agnostic Explanations 등) |
| 본질적으로 해석 가능한 모델(Intrinsically Interpretable Model) | 구조 자체가 이해하기 쉬운 모델을 씀 | 결정 트리(Decision Tree), 선형 모델(Linear Model) |
| 생성형 모델의 설명 | 근거 문서 제시, 추론 과정 표시 | 인용, 단계별 설명 |

- SHAP·LIME은 모델의 예측을 설명하는 도구이지 모델 내부 계산을 직접 읽어 내는 도구가 아니다. LIME은 주변 입력으로 학습한 대리 모델(Surrogate Model)을 쓰고, SHAP은 입력 표현·배경 데이터(Background Data)·근사 방법에 따라 설명이 달라질 수 있다.
- 설명 자체가 조작될 수 있다는 연구가 있다(입력 특성 표현 방식에 따라 설명이 왜곡되는 경우 포함). 설명 결과를 유일한 근거로 쓰지 않는다.
- 생성형 모델이 출력하는 추론 설명(단계별 풀이 등)이 실제 예측에 영향을 준 요인을 충실히 반영하지 않을 수 있다는 연구가 있다.

### 5.4 가드레일 설계 점검

| 질문 | 확인할 것 |
|------|----------|
| 어떤 층에 무엇이 있는가? | 입력·컨텍스트·모델·출력·행동·감시 층별 통제 목록 |
| 우회되면 무엇이 남는가? | 분류 층이 뚫렸을 때 권한·허용 목록·격리가 남는가 |
| 성능은 측정했는가? | 오탐·미탐률, 언어·분야별 차이, 우회 입력 시험 |
| 과잉 차단은? | 정상 요청 차단률과 사용자 불만 |
| 누가 정책을 바꾸는가? | 정책 변경 권한, 변경 기록, 변경 후 회귀 시험 |
| 기록은? | 차단·통과 기록, 개인정보 보호 |

### 5.5 점검 질문

| 영역 | 질문 |
|------|------|
| 구분 | 각 통제가 보안·안전 중 어느 목적인지, 무엇으로 효과를 재는지 정해져 있는가? |
| 책임 | 보안과 안전, 겹치는 위험(정책 우회 등)의 책임 조직이 정해져 있는가? |
| 원칙 | Responsible AI 원칙이 평가 기준·승인 절차·기록으로 옮겨졌는가? |
| 편향 | 집단별 성능과 결과 차이를 평가하는가? |
| 가드레일 | 우회되는 층과 강제되는 층이 구분되고, 분류기 성능을 측정하는가? |
| 검증 | 위험 수준에 맞는 검증 기법을 조합하고, 변경마다 회귀 시험을 하는가? |
| 격리 | 코드 실행·외부 모델 시험·테넌트 데이터가 격리되는가? |
| 보고 | 안전 평가 결과와 보안 평가 결과를 구분해 보고하는가? |

### 5.6 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI RMF 1.0* | 신뢰할 수 있는 AI의 특성(안전과 보안·복원력의 구분) |
| *NIST AI 600-1* | 생성형 AI 프로파일(Generative Artificial Intelligence Profile). 생성형 AI의 안전·보안 위험 범주 |
| *NIST SP 1270* | AI 편향의 식별과 관리(Towards a Standard for Identifying and Managing Bias in Artificial Intelligence) |
| *ISO/IEC 42001* | AI 관리체계(Artificial Intelligence Management System). 유료 표준이므로 명칭·역할만 둔다 |
| *ISO/IEC 23894* | AI 위험 관리 지침(Artificial Intelligence Guidance on Risk Management). 유료 표준이므로 명칭·역할만 둔다 |
| OWASP LLM Top 10 2026 | LLM 애플리케이션 보안 위험의 분류·인식 문서. 모든 위험의 완전한 목록은 아님 |

- Responsible AI 원칙의 목록과 이름, 보안과 안전의 경계는 기관·기업·법령마다 다르다. 법적 요구는 관할마다 다르므로 [AI Governance & Risk](../ai-governance/README.md)에서 관할과 적용 대상을 붙여 다룬다.

## 관련 문서

- 상위: [AI Security Fundamentals](README.md)
- 이전: [AI Attack Surface & Threat Model](ai-attack-surface-threat-model.md)
- 신뢰성과 평가: [AI Reliability & Evaluation](ai-reliability-evaluation.md)
- 구성 요소: [Agentic AI Systems](agentic-ai-systems.md), [AI System Architecture & Lifecycle](ai-system-architecture-lifecycle.md)
- 이후 하위 영역: [LLM Security](../llm-security/README.md), [AI Governance & Risk](../ai-governance/README.md), [AI Security Assessment](../ai-security-assessment/README.md), [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- 일반 보안 개념: [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), [Container Security](../../cloud-security/cloud-native/container-security.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI RMF 1.0*, *NIST AI 600-1*, *NIST SP 1270* | 신뢰할 수 있는 AI의 특성, 생성형 AI 위험, 편향 범주 |
| *ISO/IEC 42001*, *ISO/IEC 23894*, OWASP LLM Top 10 2026 | AI 관리체계·위험 관리의 역할, LLM 애플리케이션 위험 |
| Responsible AI·가드레일·모델 검증·설명 가능성에 관한 공개 연구와 일반 기술 자료 | 원칙, 가드레일 층, 검증 기법의 개념 수준 설명 |

- 보안·안전 구분 표, 관점 비교, 겹침 그림, 원칙과 보안의 관계 표, 가드레일 층 표, 검증 기법 표, 격리 대상 표, 통제 목적별 정리와 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다.
