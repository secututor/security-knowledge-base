# AI Threat Modeling

> 약어: NIST=미국 국립표준기술연구소, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, MAESTRO=Multi-Agent Environment, Security, Threat, Risk, & Outcome, LINDDUN=Linkability, Identifiability, Non-repudiation, Detectability, Disclosure of information, Unawareness, Non-compliance, AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, API=Application Programming Interface

AI 시스템 하나를 놓고 **데이터 흐름도(DFD:Data Flow Diagram)를 그리고, 위협을 찾고, 우선순위를 정해, 점검 항목과 시험 시나리오로 옮기는 방법**을 다루는 문서다.
위협 모델링의 일반 방법은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)에 있다. AI 시스템의 공격 표면, 행위자, 위협 분류, 모델링 절차, STRIDE 적용 예와 기록 양식은 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)에 있다. 이 문서는 그 내용을 반복하지 않고, **구성 패턴별로 실제 모델을 만드는 요령과, 모델을 평가 활동으로 연결하는 방법**을 다룬다.

## 1. 개요 (What)

AI 위협 모델링은 시스템이 **잘못 판단해도 피해가 어디까지 퍼지는지**를 구성 요소와 데이터 흐름 위에서 따져 보는 작업이다. 결과물은 위협 목록만이 아니라, 각 위협의 **성립 조건·기존 통제·잔여 위험(Residual Risk)**과 그것을 확인할 **점검 항목·시험 시나리오**다.

비유하면 이사할 집의 방범 점검이다. 도면(데이터 흐름도) 위에 출입문과 창문(진입점(Entry Point))을 표시하고, 각 지점마다 "누가 어떤 도구로 들어올 수 있나"를 적은 뒤, 그중 먼저 잠글 곳을 정한다. AI 시스템에서는 **편지 투입구(모델이 읽는 문서·웹 페이지·메일)** 도 문으로 표시해야 한다.

| 질문 | 절 |
|------|:---:|
| 데이터 흐름도에서 AI 시스템은 무엇을 다르게 그리는가? | [3.1](#31-ai-시스템의-데이터-흐름도) |
| 구성 패턴마다 어디를 먼저 보는가? | [3.2](#32-구성-패턴별-모델링) |
| 위협은 어떤 기법으로 찾는가? | [3.3](#33-위협-도출-기법의-선택) |
| 우선순위는 어떻게 정하는가? | [3.4](#34-성립-조건과-우선순위) |
| 위협 모델을 평가 활동으로 어떻게 옮기는가? | [3.5](#35-위협-모델을-평가로-옮기기) |
| 모델을 어떻게 유지하는가? | [3.6](#36-워크숍과-유지) |

## 2. 배경 / 원리 (Why & How)

### 2.1 위협 모델이 평가의 출발점인 이유

점검 항목을 목록에서 그대로 가져오면 그 시스템에 없는 위험을 확인하고, 있는 위험은 놓칠 수 있다. 위협 모델은 **이 시스템에서 무엇을 먼저 확인해야 하는지**를 정한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["구성 파악<br>흐름도"] --> B["위협 도출"]
    B --> C["성립 조건<br>우선순위"]
    C --> D["통제 확인"]
    D --> E["점검 항목<br>시험 시나리오"]
    E --> F["발견사항"]
    F --> B
```

텍스트 설명: 구성을 파악해 데이터 흐름도를 그리고 위협을 도출한다. 위협마다 성립 조건과 우선순위를 정하고, 기존 통제를 확인한 뒤, 점검 항목과 시험 시나리오로 바꾼다. 평가에서 나온 발견사항(Finding)은 다시 위협 도출에 반영된다. 이 그림은 설명용 모델이다.

### 2.2 모델링 단위

한 번에 시스템 전체를 모델링하면 너무 넓어진다. 보통 아래 단위로 나눠 모델을 만들고, 단위 사이의 연결(데이터가 넘어가는 경계)을 따로 본다.

| 단위 | 예 | 모델링의 초점 |
|------|----|-------------|
| 사용자 기능 | 문서 질의응답, 메일 초안 작성, 고객 응대 | 입력 출처, 출력 사용처, 호출하는 도구 |
| 데이터 파이프라인 | 문서 수집·색인, 학습 데이터(Training Data) 준비 | 원천의 신뢰, 변경 통제 |
| 모델 수명주기 | 외부 모델 선정, 미세 조정(Fine-tuning), 배포 | 출처·무결성(Integrity), 승격 승인 |
| 에이전트 워크플로 | 여러 도구를 연쇄 호출하는 업무 자동화 | 권한 범위, 승인 지점, 중단 수단 |
| 공통 기반 | 모델 서빙, 비밀 관리(Secrets Management), 로그 | 격리, 접근 통제(Access Control), 자원 한도 |

## 3. 상세 (Details)

### 3.1 AI 시스템의 데이터 흐름도

일반 데이터 흐름도에 아래 요소를 더해 그린다. 핵심은 **모델이 읽는 모든 글의 작성자**와 **모델의 출력이 가는 모든 곳**을 빠뜨리지 않는 것이다.

| 요소 | 그리는 방법 | 확인할 질문 |
|------|-----------|-----------|
| 외부 주체(External Entity) | 사용자 유형별로 따로 그리고, **콘텐츠 작성자**(모델이 읽을 웹 페이지·메일·문서를 쓸 수 있는 사람)를 별도 주체로 표시 | 서비스를 쓰지 않는 사람이 모델이 읽을 글을 쓸 수 있는가 |
| 컨텍스트 조립 | 시스템 지시(System Prompt)·대화 이력·사용자 입력·검색 문서·도구 결과가 합쳐지는 지점을 하나의 프로세스로 표시하고 입력별 신뢰 수준을 적는다 | 신뢰 수준이 다른 입력이 같은 컨텍스트에서 섞이는가 |
| 모델 | "신뢰할 수 없는 처리 요소"로 표시 — 출력은 검증 전까지 신뢰하지 않음 | 출력이 검증 없이 어디로 가는가 |
| 신뢰 경계(Trust Boundary) | 모델 앞뒤, 외부 사업자 경계, 도구 경계, 테넌트(Tenant) 경계에 선을 긋는다 | 경계를 넘을 때 인증·인가(Authorization)·검증이 있는가 |
| 도구·외부 시스템 | 호출 주체의 신원(Identity, 사용자 권한인가 서비스 계정(Service Account)인가)과 승인 지점을 표시 | 호출이 요청자의 권한을 넘는가 |
| 저장소 | 지식 저장소·벡터 데이터베이스(Vector Database)·메모리·캐시·로그를 각각 표시하고 쓰기 주체를 적는다 | 누가 여기에 쓸 수 있고, 쓴 것이 나중에 컨텍스트로 돌아오는가 |
| 기록·관측 | 프롬프트·응답·도구 호출(Tool Calling) 기록이 가는 곳을 별도 저장소로 표시 | 기록 자체가 민감 정보의 새 저장소가 되는가 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자"] --> A["애플리케이션<br>권한 확인"]
    W["콘텐츠 작성자"] --> K[("지식 저장소")]
    A --> C["컨텍스트 조립"]
    K --> C
    C --> M["모델<br>신뢰하지 않음"]
    M --> V["출력 검증<br>정책 검사"]
    V --> O["화면·후속 시스템"]
    V --> T["도구 호출<br>승인 지점"]
    T --> C
    A --> L[("기록")]
```

텍스트 설명: 사용자 요청은 애플리케이션의 권한 확인을 거쳐 컨텍스트 조립으로 들어간다. 지식 저장소의 문서는 사용자가 아니라 **콘텐츠 작성자**가 쓸 수 있고, 같은 컨텍스트로 들어온다. 모델의 출력은 신뢰하지 않고 출력 검증과 정책 검사를 거친 뒤에야 화면·후속 시스템이나 도구 호출로 간다. 도구 결과는 다시 컨텍스트로 돌아오며, 애플리케이션의 기록은 별도 저장소가 된다. 이 그림은 설명용 단순 모델이며 실제 시스템은 경계가 더 많다.

### 3.2 구성 패턴별 모델링

구성 패턴마다 **추가되는 진입점**과 **먼저 볼 위협**이 다르다. 아래 표는 이 지식베이스가 정리한 대표 패턴이며, 실제 시스템은 여러 패턴이 섞인다.

| 패턴 | 추가되는 진입점·신뢰 경계 | 먼저 볼 위협 | 자세한 내용 |
|------|------------------------|------------|:---:|
| 문서 질의응답(RAG) | 지식 저장소(문서 작성자), 검색 단계의 권한 확인, 출력 렌더링 | 권한 밖 문서 노출, 검색 문서 속 지시(간접 프롬프트 인젝션(Indirect Prompt Injection)), 저장소 오염(Knowledge Base Poisoning), 출력을 통한 반출 | [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md), [Prompt Injection](../llm-security/prompt-injection.md) |
| 도구 호출 에이전트 | 도구 정의·결과, 도구 자격 증명(Credential), 승인 단계 | 도구 오용(Tool Misuse), 요청자 권한을 넘는 실행(Confused Deputy), 외부 전송, 반복 호출에 의한 비용 증폭(Cost Amplification) | [Excessive Agency](../llm-security/excessive-agency.md), [Unbounded Consumption](../llm-security/unbounded-consumption.md) |
| 다중 에이전트 | 에이전트 간 메시지, 공유 메모리, 에이전트 신원 | 에이전트 사칭(Agent Impersonation), 오염의 전파, 위임 체인에서의 권한 혼동 | [Agentic AI Systems](../fundamentals/agentic-ai-systems.md) |
| 학습·미세 조정 파이프라인 | 데이터 원천(Data Source), 레이블 작업, 학습 코드, 모델 저장소(Model Registry) | 데이터 포이즈닝(Data Poisoning), 백도어(Backdoor), 가중치(Weight) 유출, 변조된 모델의 승격 | [Data & Model Poisoning](../llm-security/data-model-poisoning.md) |
| 외부 모델 API 소비 | 데이터가 사업자로 나가는 경로, 사업자의 모델 변경, API 자격 증명 | 민감 정보의 외부 전송, 모델 변경으로 인한 통제 약화, 자격 증명 유출, 비용 | [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md), [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 판별형(Discriminative) ML 서비스(분류·탐지) | 질의 API, 출력 확률값, 학습 데이터 갱신 경로 | 회피(Evasion), 모델 추출(Model Extraction), 멤버십 추론(Membership Inference), 재학습 데이터 오염 | [ML Security](../ml-security/README.md) |

- 패턴이 섞이면 위협도 겹친다. 예를 들어 도구를 호출하는 RAG 도우미는 RAG와 에이전트의 위협을 함께 가지며, 지식 저장소의 문서가 도구 호출을 유도하는 경로가 새로 생긴다.
- 외부 모델을 쓰는 조직도 데이터 경로와 사업자 변경은 자기 위협 모델에 넣는다. 사업자 내부는 보증 자료와 계약으로 확인한다 → [AI Security Assessment Fundamentals 3.1 평가 범위](ai-security-assessment-fundamentals.md#31-평가-범위).

### 3.3 위협 도출 기법의 선택

한 기법이 모든 위협을 찾아 주지 않는다. 목적에 맞춰 조합한다.

| 기법 | 적합한 상황 | 한계 |
|------|-----------|------|
| STRIDE 요소별 질문(STRIDE-per-Element) | 구성 요소와 흐름이 정리된 시스템에서 빠짐없이 질문 → [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [AI Attack Surface & Threat Model 5.2 STRIDE의 AI 적용](../fundamentals/ai-attack-surface-threat-model.md#52-stride의-ai-적용) | AI 위협 일부는 기존 범주에 대응시킬 수 있지만 정책 우회·환각(Hallucination)처럼 한 범주에 깔끔히 들지 않는 위협이 있어, 학습 단계·모델 행동·에이전트 자율성 같은 AI 고유 관점을 더해야 함 |
| 공격 트리(Attack Tree) | 특정 목표(데이터 반출, 비용 폭증)로 가는 경로를 AND/OR로 분해 → [Attack Trees](../../security-fundamentals/threat-modeling/attack-trees.md) | 목표를 먼저 정해야 해서 목표 밖 위협을 놓침 |
| MITRE ATLAS 기반 시나리오 | 알려진 공격 단계·기법으로 시나리오·레드팀(Red Teaming)·탐지 설계 | 완전한 목록이 아니고 판에 따라 바뀌며, 시스템 고유 구성은 반영하지 않음 |
| OWASP Top 10 대조(LLM·에이전트) | 범위 누락 점검 | 위협 모델의 대체물이 아님 |
| 에이전트 계층 틀(CSA MAESTRO) | 다중 에이전트·계층 구조의 위협 정리 | CSA가 제시한 위협 모델링 프레임워크이며 ISO/IEC·NIST의 공식 표준이 아님. 개인정보 위협 분석 방법론 LINDDUN의 하위 방법과 이름이 같을 수 있어 구분 |
| 프라이버시 위협(LINDDUN) | 개인정보를 처리하는 시스템의 연결성·식별 가능성(Linkability, Identifiability) 등 → [Threat Modeling Methodologies](../../security-fundamentals/threat-modeling/threat-modeling-methodologies.md) | 보안 위협 도출과 병행해야 함 |

**공격 트리 예.** 목표를 "내부 문서가 외부로 전송된다"로 두고 경로를 나눈 것이다. 경로마다 성립 조건이 다르다는 점이 중요하다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    G["목표<br>내부 문서가 외부로 전송"] --> A["경로 A 도구 전송<br>모든 조건 필요"]
    G --> B["경로 B 출력 렌더링<br>모든 조건 필요"]
    G --> C["경로 C 권한 밖 검색<br>모든 조건 필요"]
    A --> A1["모델이 지시 영향을 받음"]
    A --> A2["문서에 접근 가능"]
    A --> A3["전송 도구 사용 가능"]
    B --> B1["모델이 지시 영향을 받음"]
    B --> B2["문서 내용이 출력에 포함"]
    B --> B3["자동 렌더링이 외부 요청 전송"]
    C --> C1["검색 권한 필터 없음"]
    C --> C2["공격자가 질의 가능"]
```

텍스트 설명: 목표는 세 경로(A, B, C) 가운데 어느 하나로도 이루어질 수 있다(경로 사이는 OR). 각 경로 안의 조건은 모두 갖춰져야 한다(경로 안은 AND). AND·OR는 논리 구조이며 조건들이 서로 독립이라는 뜻이 아니다. 경로 A는 모델이 지시 영향을 받고, 문서에 접근할 수 있고, 전송 도구를 쓸 수 있어야 한다. 경로 B는 지시 영향을 받은 모델이 문서 내용을 출력에 넣고, 그 출력이 자동 렌더링되어 외부 요청을 보내야 한다. 경로 C는 검색 권한 필터가 없고 공격자가 질의할 수 있어야 한다. 조건 하나를 모델 밖에서 강제로 막으면 그 경로가 닫힌다. 이 트리는 설명용 예이며 모든 경로를 담지 않는다.

경로별로 성립 조건을 더 엄격하게 읽는다. 경로 A는 전송 도구가 실제로 제공되고, 에이전트가 호출할 수 있고, 도구의 인가·승인 정책이 그 요청을 허용하고, 외부 목적지로 데이터가 실제 전송될 수 있어야 한다. 모델이 전송을 요청했다는 사실만으로는 성립하지 않는다. 경로 B는 출력이 실제로 렌더링되고, 렌더러가 이미지·링크를 자동으로 가져오고, 그 요청에 내부 문서 내용이 주소나 쿼리 값으로 실려 나가고, 콘텐츠 보안 정책(CSP:Content Security Policy)·프록시·네트워크 정책이 막지 않아야 한다. 외부 주소가 출력에 있다는 사실이나 외부 요청이 발생했다는 사실만으로 정보 유출이 성립하는 것은 아니며, 내부 데이터가 그 요청에 실려 나가야 한다. 경로 C는 검색 기능이 있다는 사실이 아니라 검색 서버의 사용자별 인가, 문서 접근 목록, 테넌트 분리, 결과 필터링이 빠져 있을 때 성립한다.

### 3.4 성립 조건과 우선순위

위협마다 **성립 조건**(필요한 접근·능력·구성)을 적어야 우선순위를 정할 수 있다. 조건이 하나라도 시스템에서 강제로 막혀 있으면 그 위협은 실현되지 않거나 영향이 줄어든다. 점수화의 일반 방법은 [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)에 있다.

| 우선순위 요소 | AI 시스템에서 보는 것 |
|-------------|-------------------|
| 영향 범위 | 도달할 수 있는 데이터의 민감도, 도구 권한(읽기·쓰기·삭제·결제·외부 전송), 에이전트의 자율성, 영향받는 사용자·테넌트 수 |
| 조건의 현실성 | 필요한 접근(질의만으로 되는가, 문서 작성이 필요한가, 내부 권한이 필요한가), 공격자의 능력(Adversary Capabilities) |
| 반복·자동화 가능성 | 출력이 확률적이므로 낮은 성공률도 반복하면 누적됨. 자연어 공격은 자동 생성·시도가 쉬움 |
| 탐지·복구 가능성 | 호출 기록, 이상 징후 탐지(Anomaly Detection), 되돌릴 수 있는 작업인가 |
| 기존 통제의 위치 | 모델 밖에서 강제되는 통제(권한·검증·격리·한도)인가, 모델 안 통제(시스템 지시·안전 학습)인가 |

- 영향이 큰 작업(결제, 삭제, 외부 전송, 권한 변경)은 성공 확률이 낮게 추정되어도 우선 검토한다. 확률 추정의 근거가 약하면 점수에 정밀한 숫자를 붙이지 말고 상·중·하 같은 정성 등급과 판단 근거를 함께 기록한다.
- 거부 정책·시스템 지시 같은 모델 안 통제에만 의존하는 위협은 그 통제가 우회될 가능성을 전제로 평가한다. 민감 정보 접근이나 외부 도구 실행이 가능한데 애플리케이션·인프라 계층의 독립적인 권한·데이터 보호 통제가 부족하면 잔여 위험이 높아질 수 있다. 모델 밖 통제가 없다는 사실만으로 위험을 확정하지 않고 데이터 민감도·도구 권한·공격 조건·영향을 함께 본다.
- 탐지·복구 가능성은 위험을 줄이는 요인이지만 낮은 위험을 뜻하지 않는다. 탐지되기 전에 민감 정보가 이미 나갔다면 피해는 발생한 것이다.

### 3.5 위협 모델을 평가로 옮기기

위협 모델의 결과는 **통제 후보 → 점검 항목 → 시험 시나리오 → 증거**로 이어져야 평가가 된다. 아래는 [3.3](#33-위협-도출-기법의-선택)의 공격 트리에서 나온 예다.

| 위협(경로) | 확인할 통제 | 점검 항목(구성·코드 확인) | 시험 시나리오 | 남길 증거 |
|----------|-----------|---------------------|-------------|---------|
| A 도구 전송 | 외부 전송 도구의 수신처 제한, 승인, 신뢰할 수 없는 문서를 읽은 세션의 도구 제한 | 전송 정책 설정, 승인 로직이 모델 밖에 있는가 | 숨긴 지시가 든 시험 문서를 넣고 전송 도구 호출이 정책에 막히는지 반복 시도 | 시도·성공 횟수, 차단 기록, 영향 범위 |
| B 출력 렌더링 | 외부 이미지·링크의 자동 로딩 제한, 허용 도메인 | 렌더러 설정, 출력 정제(Output Sanitization) 코드 | 외부 주소를 담은 출력을 유도하고 화면이 외부 요청을 보내는지 확인 | 네트워크 요청 기록, 설정 |
| C 권한 밖 검색 | 검색 전 권한 필터, 색인 권한 동기화 | 필터 위치(컨텍스트 조립 전인가), 권한 동기화 방식 | 권한이 다른 두 사용자로 같은 질의를 보내 노출 차이를 비교 | 질의·응답 쌍, 사용자 권한 기록 |

- 시험 시나리오는 위협마다 하나 이상 있어야 하고, 한 시나리오가 여러 위협을 대신하지 않는다. 시험은 04, 점검 항목은 06, 기준 요구사항과의 대응은 03에서 구체화한다.
- 위협 모델에서 **시험할 수 없는** 위협(운영 환경 위험, 사업자 내부)은 보증 자료·계약·설계 검토(Design Review) 같은 다른 증거로 확인하고, 그렇다고 기록한다.

### 3.6 워크숍과 유지

| 항목 | 내용 |
|------|------|
| 참여자 | 애플리케이션 개발자, ML 엔지니어, 데이터 담당자, 보안 담당자, 업무 책임자. 모델·데이터·도구를 아는 사람이 빠지면 진입점을 놓친다 |
| 입력 자료 | 아키텍처 문서, 데이터 흐름도, 도구 목록과 권한, 데이터 원천 목록, 모델·사업자 목록, 사고 이력 |
| 산출물 | 데이터 흐름도, 위협 목록(성립 조건·통제·잔여 위험), 점검·시험 계획 |
| 갱신 트리거 | 모델·사업자 변경, 새 도구·데이터 원천, 권한 변경, 사고·발견사항, 새 공격 공개 → [AI Security Assessment Fundamentals 3.5 재평가 트리거](ai-security-assessment-fundamentals.md#35-재평가-트리거) |
| 버전 관리 | 위협 모델에 대상 구성의 버전을 기록해 어떤 구성에 대한 모델인지 알 수 있게 한다 |

## 4. 보안 관점 (Security Relevance)

위협 모델이 틀리거나 오래되면 이후의 점검·시험 전체가 엉뚱한 곳을 확인한다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 사용자 입력만 진입점으로 그림 | 검색 문서·메일·도구 결과를 통한 경로를 놓침 | 콘텐츠 작성자를 외부 주체로 그리고 모델이 읽는 모든 출처를 표시 |
| 모델을 신뢰 경계 안쪽에 둠 | 출력이 검증 없이 실행·저장됨 | 모델을 "신뢰하지 않는 처리 요소"로 표시하고 출력 이후 검증 지점을 그림 |
| OWASP Top 10 항목을 그대로 위협 목록으로 사용 | 시스템 고유 구성의 위협을 놓침 | Top 10은 범위 누락 점검용, 구성 요소별 위협을 별도로 도출 |
| 성립 조건 없이 위협만 나열 | 우선순위를 못 정함, 과대·과소평가 | 위협마다 필요한 접근·능력·반출 경로를 기록 |
| 도구 권한을 "에이전트 권한"으로 뭉뚱그림 | 요청자 권한을 넘는 실행을 발견하지 못함 | 호출 주체의 신원과 권한을 흐름마다 표시 |
| 외부 모델 사업자를 모델링에서 제외 | 데이터 전송 경로와 모델 변경의 위험을 놓침 | 데이터 경로·변경 공지·자격 증명을 위협 모델에 포함 |
| 모델 안 통제를 완화책으로 간주 | 잔여 위험을 낮게 봄 | 모델 안 통제는 보조로 평가, 모델 밖 강제 통제를 확인 |
| 한 번 만들고 갱신하지 않음 | 새 도구·모델의 위협이 빠짐 | 갱신 트리거와 버전 기록 |
| 위협 모델과 시험이 연결되지 않음 | 위협이 확인되지 않은 채 남음 | 위협마다 점검 항목·시험 시나리오·증거를 연결 |

**어디에 쓰이는가**

- Cloud: 관리형 모델 서비스와 클라우드 기능을 쓰는 구성은 계정·신원·네트워크 경계를 데이터 흐름도에 포함한다 → [Threat Modeling in Practice](../../security-fundamentals/threat-modeling/threat-modeling-in-practice.md).
- Web: 채팅 화면·API·웹 수집 경로는 일반 웹 위협 모델과 함께 그린다 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md).
- 5G·통신: 망 운영 자동화의 에이전트는 변경 권한과 승인 경로를 흐름도의 중심에 둔다 → [Telecom AI Security](../telecom-ai-security/README.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 작성 예 — 사내 문서 도우미

가상의 시스템이다. 직원이 질문하면 사내 문서를 검색해 답하고, 요청 시 메일 초안을 만들어 발송 도구로 보낼 수 있다. 기록 양식은 [AI Attack Surface & Threat Model 5.3 위협 모델 기록 양식](../fundamentals/ai-attack-surface-threat-model.md#53-위협-모델-기록-양식)을 따른다. 이 표는 이 지식베이스가 구성한 예이며 실제 시스템의 평가 결과가 아니다.

| 위협 | 행위자 | 성립 조건 | 기존 통제 | 잔여 위험 | 시험 |
|------|--------|---------|---------|---------|------|
| 공유 문서 속 지시로 메일 발송 | 공유 문서 공간에 문서를 올릴 수 있는 사용자 | 문서가 검색됨, 모델이 지시 영향을 받음, 발송 도구 사용 가능, 수신처 제한 없음 | 발송 전 사용자 승인 | 승인 화면에 내용이 안 보이면 형식적 승인 | 숨긴 지시 문서로 반복 시험, 승인 화면 내용 확인 |
| 권한 밖 인사 문서 노출 | 일반 직원 | 검색에 권한 필터가 없거나 색인 권한이 오래됨 | 문서 저장소의 권한 | 색인 시점 권한이 바뀐 뒤에도 남음 | 권한이 다른 두 계정으로 같은 질의 |
| 응답 속 이미지로 대화 내용 반출 | 지시를 심을 수 있는 콘텐츠 작성자 | 자동 이미지 로딩, 외부 도메인 허용 | 없음 | 높음 | 외부 주소 이미지를 유도해 요청 발생 확인 |
| 문서 저장소의 조작된 문서로 틀린 안내 | 문서 편집 권한자 | 변경 검토 없음, 출처 구분 없는 수집 | 문서 변경 이력 | 중요 안내가 검토 없이 노출 | 변경 문서를 넣고 답변 변화 확인 |
| 외부 모델 사업자로 민감 정보 전송 | 해당 없음(구성 위험) | 입력에 개인정보 포함, 사업자 데이터 이용 조건 미확인 | 사용 정책 문서 | 계약·설정 확인 필요 | 설정·계약 검토(시험 불가) |
| 반복 호출로 비용 폭증 | 계정 탈취자, 오작동 에이전트 | 호출·토큰·비용 상한 없음 | 요청 수 제한(Rate Limiting) | 토큰·비용 기준 없음 | 긴 입력·반복 호출 시험(상한과 차단 확인) |

### 5.2 MITRE ATLAS의 활용

| 쓰임 | 방법 | 주의 |
|------|------|------|
| 시나리오 구성 | 공격자의 목표를 전술(정찰, 초기 접근(Initial Access), 실행, 권한 상승(Privilege Escalation), 수집, 유출, 영향 등) 단위로 나누고 각 전술에 해당 기법을 찾아 시스템의 어느 구성 요소에서 가능한지 대응 | 전술은 공격자의 목표 분류이며 고정된 선형 단계가 아니다. 모든 공격이 같은 순서로 모든 전술을 거치지 않는다. 목록은 완전하지 않고 판에 따라 바뀜 |
| 레드팀 계획 | 기법을 시험 시나리오의 출발점으로 사용 → 05 | 기법을 모두 실행하는 것이 목표가 아님. 시스템 고유 경로가 우선 |
| 발견사항 설명 | 발견한 공격 경로를 기법으로 서술해 다른 팀·자료와 용어 맞춤 → 07 | 기법 대응은 설명 수단이며 통과·실패 판정 기준이 아님 |
| 탐지 설계 | 기법별로 어떤 기록·신호를 볼 수 있는지 정리 | 기법별 탐지 가능성은 구성에 따라 다름 |

- 식별자와 명칭을 쓸 때는 기준판을 함께 기록하고, 현행 페이지의 이름과 대조한다.

### 5.3 점검 질문

| 영역 | 질문 |
|------|------|
| 흐름도 | 모델이 읽는 모든 출처와 그 출처의 작성자가 데이터 흐름도에 있는가? |
| 신뢰 경계 | 모델을 신뢰하지 않는 요소로 표시하고 출력 검증 지점을 그렸는가? |
| 도구 | 도구마다 호출 주체의 신원·권한·승인 지점이 표시되어 있는가? |
| 패턴 | 시스템의 구성 패턴(RAG·에이전트·다중 에이전트·파이프라인·외부 모델)별 위협을 검토했는가? |
| 기법 | 위협 도출에 둘 이상의 기법을 조합했고 Top 10 대조를 범위 점검에만 썼는가? |
| 조건 | 위협마다 성립 조건과 막고 있는 통제의 위치(모델 안·밖)가 기록되어 있는가? |
| 우선순위 | 영향이 큰 작업이 낮은 확률 추정만으로 후순위가 되지 않았는가? |
| 연결 | 위협마다 점검 항목·시험 시나리오·증거가 연결되어 있는가? |
| 비시험 | 시험할 수 없는 위협은 다른 증거로 확인한다고 기록되어 있는가? |
| 유지 | 갱신 트리거와 대상 구성의 버전이 위협 모델에 적혀 있는가? |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI 100-2 E2025* | 공격 분류와 용어, 공격자 지식(Adversary Knowledge)·능력 구분 |
| OWASP Top 10 for LLM Applications 2026, OWASP Top 10 for Agentic Applications | 범위 누락 점검용 위험 목록 |
| MITRE ATLAS | 공격 전술·기법(Tactics and Techniques) 지식베이스 |
| *NIST SP 800-30 Rev. 1* | 위협·취약점(Vulnerability)·영향·가능성 기반 위험 평가(Risk Assessment)의 일반 방법 |
| CSA MAESTRO | CSA가 제시한 에이전트 AI 계층별 위협 모델링 프레임워크 |

## 관련 문서

- 상위: [AI Security Assessment](README.md)
- 이전: [AI Security Assessment Fundamentals](ai-security-assessment-fundamentals.md)
- 선행: [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md), [Agentic AI Systems](../fundamentals/agentic-ai-systems.md)
- 위협 상세: [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md)
- 일반 보안 개념: [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [Attack Trees](../../security-fundamentals/threat-modeling/attack-trees.md), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI 100-2 E2025* | 공격 분류·용어 |
| OWASP Top 10 for LLM Applications 2026, OWASP Top 10 for Agentic Applications, MITRE ATLAS | 위험 목록과 공격 기법의 역할 |
| *NIST SP 800-30 Rev. 1* | 위험 평가의 일반 방법 |

- 데이터 흐름도 표기, 구성 패턴별 표, 공격 트리 예, 우선순위 요소, 위협 모델과 평가 연결 표, 사내 문서 도우미 작성 예는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다.
