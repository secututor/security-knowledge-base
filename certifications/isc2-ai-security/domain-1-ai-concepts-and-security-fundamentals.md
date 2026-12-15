# Domain 1. Artificial Intelligence (AI) Concepts and Security Fundamentals

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물

ISC2 AI Security 파일럿 시험 Domain 1의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 10%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **AI와 머신러닝(ML:Machine Learning)이 무엇이고 어떻게 동작하는가, 어디서 한계가 드러나는가, 어떤 위협과 기본 통제가 있는가**를 다룬다. 나머지 다섯 도메인이 거버넌스·데이터·설계·운영·시험을 다룰 때 이 도메인의 용어와 구조를 전제로 한다.
지식베이스에서는 [AI Security Fundamentals](../../ai-security/fundamentals/README.md)가 이 도메인의 대부분을 다루고, 학습 데이터(Training Data)의 개인정보 보호는 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)·[Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), 위협의 상세는 [LLM Security](../../ai-security/llm-security/README.md)·[ML Security](../../ai-security/ml-security/README.md), 활용 사례는 [AI Governance](../../ai-security/ai-governance/README.md)·[AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1.1 AI·ML 기초<br>유형·학습·신경망"] --> B["1.2 생성형 AI<br>LLM·RAG·에이전트"]
    A --> C["1.3 한계와 성능<br>환각·드리프트·평가"]
    B --> C
    D["1.4 데이터 관리<br>수명주기·품질·개인정보"] --> C
    B --> E["1.5 위협<br>적대적 위협·프레임워크"]
    D --> E
    E --> F["1.6 통제<br>가드레일·검증·격리"]
    C --> F
    F --> G["1.7 활용 사례<br>업무·산업·보안 운영"]
```

1.1의 기본 개념(AI 유형, 학습 방식, 신경망(Neural Network), 하드웨어) 위에 1.2의 생성형 AI(Generative AI) 구조(언어 모델, RAG, 미세 조정(Fine-tuning), 에이전트)가 놓인다. 1.3은 이 구조가 어디서 틀리고 운영 중 어떻게 성능이 떨어지는지, 그리고 그것을 어떻게 재는지를 다룬다. 1.4의 데이터 관리는 품질 문제(1.3)와 데이터 공격(1.5)의 공통 출발점이다. 1.5에서 위협을 정리하면 1.6에서 가드레일(Guardrail)·검증·격리 같은 통제를 고르고, 1.7은 이 모두를 실제 업무·산업·보안 운영(Security Operations)의 사용 사례에 적용한다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 1.1 Artificial Intelligence (AI) Concepts and Security Fundamentals

AI를 보안 관점에서 다루기 위한 기본 어휘를 정하는 목표다. 어떤 유형의 AI를 어떤 방식으로 학습했는지에 따라 보호할 대상(규칙, 데이터, 레이블, 보상 설계, 가중치(Weight))이 달라진다. 가중치 파일은 모델 자체이므로 유출·변조가 곧 모델 침해다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.1.1 AI types, evolution, and the broader AI ecosystem | 범위(좁은 AI(Narrow AI), 범용 AI라는 개념), 접근(기호·규칙 기반(Symbolic·Rule-based), 데이터 기반), 기능(판별형(Discriminative), 생성형)으로 나눈다. 규칙 기반에서 통계적 ML, 딥러닝(Deep Learning), 파운데이션 모델(Foundation Model)과 생성형 AI로 이어지는 흐름은 일반적 설명이며 고정된 공식 구분은 없다. AI 시스템은 데이터·모델·프레임워크·하드웨어·서비스·애플리케이션의 연결이어서 공급망(Supply Chain)이 코드에서 데이터와 모델로 넓어진다 | [AI & ML Fundamentals 3.1 AI의 유형과 발전](../../ai-security/fundamentals/ai-ml-fundamentals.md#31-ai의-유형과-발전), [3.6 AI 생태계](../../ai-security/fundamentals/ai-ml-fundamentals.md#36-ai-생태계) |
| 1.1.2 ML paradigms (e.g., supervised, unsupervised, reinforcement) | 지도 학습(Supervised Learning, 정답 쌍), 비지도 학습(Unsupervised Learning, 레이블 없는 구조), 준지도·자기지도 학습(Self-supervised Learning), 강화 학습(Reinforcement Learning, 보상 신호(Reward Signal))으로 나눈다. 한 모델이 여러 방식을 차례로 거치는 경우가 많다. 지도 학습은 레이블의 정확성과 출처가, 강화 학습은 보상 설계가 보안 쟁점이다(보상이 의도를 다 담지 못하면 보상 해킹(Reward Hacking)) | [AI & ML Fundamentals 3.2 머신러닝 학습 방식](../../ai-security/fundamentals/ai-ml-fundamentals.md#32-머신러닝-학습-방식) |
| 1.1.3 Deep learning and evolutionary computation | 딥러닝은 여러 층의 신경망이 특징 표현(Feature Representation)을 데이터에서 학습하는 ML이고, 진화적 계산은 후보 집단(Population)을 선택·교차·변이(Selection·Crossover·Mutation)로 개선하는 탐색 방법이다. 딥러닝 모델은 수많은 가중치로 동작해 사람이 읽고 검증하기 어렵고, 탐색 방식은 평가 함수(Fitness Function)가 곧 목표라서 평가 함수 조작에 결과가 좌우된다 | [AI & ML Fundamentals 3.3 딥러닝과 진화적 계산](../../ai-security/fundamentals/ai-ml-fundamentals.md#33-딥러닝과-진화적-계산) |
| 1.1.4 Neural networks (e.g., Convolutional Neural Networks (CNN), Recurrent Neural Networks (RNN), transformers) | 신경망은 손실 함수(Loss Function)를 줄이도록 가중치를 조정해 학습한다. CNN은 이미지 같은 격자형 데이터의 국소 패턴을, RNN은 순서가 있는 데이터를, 트랜스포머는 자기 주의(Self-attention)로 입력 위치 사이 관계를 계산한다. 대표 구조일 뿐 모든 모델을 덮는 분류는 아니다 | [AI & ML Fundamentals 3.4 신경망의 기본 구조](../../ai-security/fundamentals/ai-ml-fundamentals.md#34-신경망의-기본-구조) |
| 1.1.5 AI hardware infrastructure (e.g., Graphics Processing Unit (GPU), Tensor Processing Unit (TPU), memory) | GPU·전용 가속기가 학습·추론(Inference)의 대량 병렬 연산을 맡고, 가속기 메모리는 가중치뿐 아니라 활성화값(Activations)·KV 캐시 같은 중간 계산값도 담으므로 실행 가능한 모델 규모, 컨텍스트 길이, 동시 처리량에 영향을 준다. 보안에서는 공유 가속기의 격리, 작업 사이 메모리 잔류 데이터, 드라이버·펌웨어 무결성(Integrity), CPU-가속기·가속기 간 고속 연결(High-speed Interconnect)의 보호 범위를 본다. 격리 기능과 메모리 초기화 동작은 제품과 설정에 따라 다르다 | [AI System Architecture & Lifecycle 3.9 AI 하드웨어 인프라](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#39-ai-하드웨어-인프라), [GPU & Accelerator Security](../../ai-security/ai-infrastructure-security/gpu-accelerator-security.md) |

### 1.2 Analyze Generative Artificial Intelligence (GenAI) and Modern Architectures

생성형 AI(Generative AI)의 구조를 구성 요소별로 이해하는 목표다. 토큰·임베딩·컨텍스트 윈도우는 모델이 입력을 다루는 방식이고, 프롬프트 설계(Prompt Engineering)·RAG·미세 조정은 모델을 업무에 맞추는 방법이며, 에이전트는 모델에 도구와 메모리를 붙여 행동하게 하는 구조다. 구성 요소마다 데이터가 들어오고 나가는 경로가 달라 공격 표면(Attack Surface)도 달라진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.2.1 GenAI, language, and multi-modal models | 생성형 모델은 자기회귀(Autoregressive) 트랜스포머, 확산 모델(Diffusion Model), GAN(Generative Adversarial Network), VAE(Variational Autoencoder) 같은 방식으로 새 결과를 만든다. 멀티모달 모델은 이미지·음성·문서를 함께 다루므로 이런 파일도 지시를 실어 나르는 입력 경로가 되고, 텍스트 필터만으로는 다루지 못한다 | [Generative AI & LLM Fundamentals 1 개요](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#1-개요-what), [3.1 생성형 모델의 종류](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#31-생성형-모델의-종류) |
| 1.2.2 Prompt engineering concepts | 프롬프트는 역할이 붙은 메시지 목록이고, 명확한 지시·예시 제공·단계적 추론 유도·구조화 출력(Structured Output)·구분자(Delimiter) 같은 기법으로 가중치를 바꾸지 않고 동작을 조정한다. 시스템 지시(System Prompt)는 보안 경계도 비밀 저장소(Secrets Vault)도 아니므로 권한 확인과 출력 검증은 모델 밖 코드로 한다 | [Generative AI & LLM Fundamentals 3.5 프롬프트와 프롬프트 설계](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#35-프롬프트와-프롬프트-설계) |
| 1.2.3 Retrieval-Augmented Generation (RAG) | 답을 만들기 전에 관련 문서를 검색해 컨텍스트에 넣는 구조로, 색인 단계와 질의 단계로 나뉜다. 권한 확인은 문서가 컨텍스트에 들어가기 전에 강제해야 하며, 검색된 문서는 신뢰할 수 없는 입력이라 간접 프롬프트 인젝션(Indirect Prompt Injection)의 경로가 된다 | [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스) |
| 1.2.4 Model fine-tuning techniques (e.g., Low-Rank Adaptation (LoRA), Parameter-Efficient Fine-Tuning (PEFT)) | 사전 학습 모델(Pre-trained Model)을 추가 데이터로 더 학습시켜 가중치나 덧붙인 파라미터를 바꾼다. PEFT는 일부 파라미터만 학습하는 기법의 총칭이고 LoRA는 그 대표 기법이다. 조정 데이터는 학습 데이터로서 오염·민감 정보 위험이 있고, 조정 후 안전 동작이 약해질 수 있어 다시 평가한다 | [Generative AI & LLM Fundamentals 3.7 미세 조정](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#37-미세-조정) |
| 1.2.5 Autonomous systems, agents, and Agentic AI (e.g., agent-to-agent, session persistence, memory) | 에이전트는 모델이 계획을 세우고 도구를 호출하며 결과를 관찰한 뒤 다음 행동을 정하는 반복 구조다. 메모리는 현재 세션의 컨텍스트이거나, 애플리케이션이 외부 저장소에 보존했다가 다시 검색해 넣는 데이터로 구현된다. 영속 메모리(Persistent Memory)나 재사용되는 컨텍스트가 오염되면(메모리 오염(Memory Poisoning)) 이후 세션의 판단과 도구 사용에도 영향을 줄 수 있다. 에이전트 간 통신(Agent-to-Agent Communication)에서는 신뢰 전이·권한 혼동·상대 신원(Identity) 확인·책임 추적이 쟁점이다 | [Agentic AI Systems 1 개요](../../ai-security/fundamentals/agentic-ai-systems.md#1-개요-what), [3.4 메모리와 세션 지속](../../ai-security/fundamentals/agentic-ai-systems.md#34-메모리와-세션-지속), [3.5 다중 에이전트와 에이전트 간 통신](../../ai-security/fundamentals/agentic-ai-systems.md#35-다중-에이전트와-에이전트-간-통신) |
| 1.2.6 Natural Language Processing (NLP) building blocks | 전처리·정규화(Preprocessing·Normalization), 토큰화(Tokenization), 임베딩, 문맥 처리, 언어 모델링(Language Modeling), 디코딩으로 이어지며 LLM은 이를 한 모델 안에서 처리한다. 같은 글자처럼 보이는 다른 유니코드 문자나 보이지 않는 문자는 사람·필터·토크나이저가 서로 다르게 읽어 키워드 필터 우회의 원인이 된다 | [Generative AI & LLM Fundamentals 3.2 자연어 처리 구성 요소](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#32-자연어-처리-구성-요소) |
| 1.2.7 Embeddings and context windows | 임베딩은 입력을 의미를 반영한 벡터로 나타낸 것이고, 컨텍스트 윈도우는 한 번에 처리할 수 있는 토큰의 최대 길이다. 컨텍스트에 넣은 내용은 출력에 반영될 수 있으므로 보면 안 되는 내용은 넣지 않는 것이 출력 필터보다 확실하다. 임베딩은 익명 처리(Anonymization)나 암호화가 아니다 | [Generative AI & LLM Fundamentals 3.4 임베딩과 컨텍스트 윈도우](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#34-임베딩과-컨텍스트-윈도우) |
| 1.2.8 Token management | 토큰은 처리 한도·비용·시간의 단위라서 컨텍스트 한도, 출력 길이, 비용, 처리량, 잘라 내기 정책(Truncation Policy)을 관리한다. 긴 입력과 반복 호출은 비용과 가용성(Availability)을 소모하는 공격 경로이므로 토큰 한도와 사용량 제한은 보안 통제(Security Control)이기도 하다 | [Generative AI & LLM Fundamentals 3.3 토큰과 토큰 관리](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#33-토큰과-토큰-관리) |
| 1.2.9 Vector databases | 벡터와 메타데이터를 저장하고 가까운 벡터를 빠르게 찾는 저장소로, 근사 최근접 이웃 색인(Approximate Nearest Neighbor (ANN) Index)을 쓰는 경우가 많다(정확 검색(Exact Search)을 지원하는 구현도 있음). 벡터와 함께 원문 조각(Chunk)·메타데이터·원문 저장소 참조가 구현에 따라 저장되므로, 원천 데이터의 접근 권한과 보존·삭제 정책이 검색 단계에서도 유지되게 하고 접근 통제(Access Control)·암호화·테넌트 분리를 적용한다 | [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스), [Vector & Embedding Weaknesses](../../ai-security/llm-security/vector-embedding-weaknesses.md) |

### 1.3 Evaluate AI Limitations and Performance

AI가 어디서 틀리고, 운영하는 동안 어떻게 나빠지며, 그것을 무엇으로 재는지 다루는 목표다. 환각(Hallucination)과 비결정성(Non-determinism)은 모델의 본래 성질이라 완전히 없앨 수 없고, 드리프트(Drift)와 모델 붕괴(Model Collapse)는 시간이 지나며 생긴다. 평가 결과와 실패 비용이 사람 개입(HITL:Human-in-the-Loop) 수준을 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.3.1 Model reliability limitations (e.g., hallucinations, non-determinism, uncertainty) | 환각은 사실과 다르거나 근거 없는 내용을 그럴듯하게 생성하는 현상이며, 모든 환각을 없애는 완전한 해결책은 확립되어 있지 않다. 비결정성은 같은 조건에서도 출력이 달라지는 성질이라 한 번의 실행으로 판단하지 않는다. 불확실성은 데이터 자체의 불확실성(Aleatoric Uncertainty)과 모델 지식의 불확실성(Epistemic Uncertainty)으로 나누고, 모델이 말하는 확신은 실제 정확도와 일치한다고 보장되지 않는다 | [AI Reliability & Evaluation 3.1 환각](../../ai-security/fundamentals/ai-reliability-evaluation.md#31-환각), [3.2 비결정성](../../ai-security/fundamentals/ai-reliability-evaluation.md#32-비결정성), [3.3 불확실성과 보정](../../ai-security/fundamentals/ai-reliability-evaluation.md#33-불확실성과-보정), [Misinformation 2.3 왜 계속 생기는가](../../ai-security/llm-security/misinformation.md#23-왜-계속-생기는가) |
| 1.3.2 Lifecycle degradation (e.g., model, data, and behavioral drift) | 데이터 드리프트(Data Drift)는 입력 분포가, 개념 드리프트(Concept Drift)는 입력과 정답의 관계가 바뀌는 것이고, 행동 드리프트(Behavioral Drift)는 모델이나 프롬프트·검색 문서·외부 모델 버전의 변화로 출력 경향이 바뀌는 것이다(이 지식베이스의 실무 분류). 배포 시점의 기준을 기록하고 변화의 판단 기준을 미리 정한다. 운영 데이터를 통한 점진적 오염은 자연스러운 드리프트처럼 보일 수 있다 | [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../../ai-security/fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하), [AI System Architecture & Lifecycle 3.8 드리프트 관리](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#38-드리프트-관리) |
| 1.3.3 Model collapse | 모델이 만든 데이터를 다시 학습에 쓰는 일이 세대를 거쳐 반복될 때 원래 분포의 다양성, 특히 드문 사례를 잃고 품질이 떨어지는 현상으로 연구에서 보고되었다. 실제 데이터를 생성 데이터로 대체하며 반복할 때 두드러질 수 있고, 실제 데이터와 함께 쌓으면 특정 연구 조건에서 완화되거나 방지되었다는 연구도 있다. 효과는 데이터 구성과 학습 방식에 따라 다르므로 데이터 출처 관리와 합성 데이터(Synthetic Data) 표시가 품질 관리가 된다 | [AI Reliability & Evaluation 3.5 모델 붕괴](../../ai-security/fundamentals/ai-reliability-evaluation.md#35-모델-붕괴) |
| 1.3.4 Standard evaluation metrics and benchmarks | 지표는 목적과 실패 비용으로 고른다. 드문 사건을 찾는 작업은 정확도가 아니라 정밀도·재현율(Precision·Recall)을 함께 보고, 집단별로 나눠 본다. 벤치마크는 데이터 오염·실제 작업과의 차이·포화·평가 조건 차이의 한계가 있어 후보를 좁히는 데 쓰고, 선택과 승인은 자체 평가 세트로 한다 | [AI Reliability & Evaluation 3.6 평가 지표](../../ai-security/fundamentals/ai-reliability-evaluation.md#36-평가-지표), [3.7 벤치마크와 그 한계](../../ai-security/fundamentals/ai-reliability-evaluation.md#37-벤치마크와-그-한계) |
| 1.3.5 Operational modes (e.g., Human-in-the-Loop (HITL) vs. automated execution) | 사람이 처리 과정에 참여해 확인·수정·승인하는 방식(HITL), 자동 실행(Automated Execution)하되 사람이 감시하는 방식, 실시간 개입 없이 자동 실행하는 방식이 있으며 보편적인 표준 등급이 아닌 개념적 구분이다. 실패 비용·되돌리기·측정된 성능·처리량·탐지 가능성으로 고르고, 사람의 감독·승인 책임과 자동 실행 범위를 위험에 맞게 정해 기록한다. 사람을 두어도 자동화 편향(Automation Bias)이 생기면 확인이 형식이 된다 | [AI Reliability & Evaluation 3.8 운영 방식 — 사람 개입과 자동 실행](../../ai-security/fundamentals/ai-reliability-evaluation.md#38-운영-방식--사람-개입과-자동-실행) |

### 1.4 Apply Data Management and Privacy in AI

학습용 데이터를 수집부터 폐기까지 관리하는 목표다. 일반 데이터 수명주기(Data Lifecycle) 위에 추출·정제·변환(Extraction·Cleaning·Transformation)·레이블링 같은 학습용 가공 단계가 더해진다. 학습한 모델에서 특정 데이터를 지우기 어렵기 때문에 무엇을 넣을지를 넣기 전에 정하는 것이 핵심이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.4.1 Data types and collection parameters (e.g., structured vs. unstructured) | 정형·반정형·비정형(Structured·Semi-structured·Unstructured)으로 나누고, 용도로는 학습·검증·운영 입력·피드백 데이터로 나눈다. 수집할 때 출처, 범위·표본, 법적 근거, 최소화, 레이블 방식, 수집 주기를 정한다. 같은 데이터가 용도를 옮겨 갈 때(운영 입력이 재학습 데이터가 될 때) 검증과 승인이 필요하다 | [AI System Architecture & Lifecycle 3.2 데이터 유형과 수집](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#32-데이터-유형과-수집) |
| 1.4.2 Data lifecycle stages (e.g., acquisition, extraction, cleaning, transformation, labeling) | 획득·추출·정제·변환·레이블링·분할·버전 관리·보존과 폐기의 단계마다 보안 고려가 있다(이 지식베이스의 설명 모델). 정제 규칙이 결과를 좌우하므로 변경을 기록하고, 이상값 제거(Outlier Removal)가 공격 흔적까지 지울 수 있음을 고려한다. 원천 데이터를 지워도 학습한 모델과 파생 산출물에는 영향이나 사본이 남는다 | [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md) |
| 1.4.3 Data quality standards (e.g., accuracy, completeness, relevance) | 정확성·완전성(Completeness)·관련성·일관성·적시성(Timeliness)·대표성(Representativeness)을 목적에 맞춰 본다. 잘못된 레이블이 실수인지 의도적 오염인지는 결과만으로 구분하기 어려워 품질 검사가 오염 탐지의 첫 단계가 된다 | [AI System Architecture & Lifecycle 3.4 데이터 품질](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#34-데이터-품질) |
| 1.4.4 Data provenance | 데이터 출처(Data Provenance)는 데이터가 어디서 와서 누가 어떻게 만들었는가의 기록이고, 데이터 계보(Data Lineage)는 어떤 처리를 거쳐 어떤 데이터셋 버전과 모델로 이어졌는가의 흐름이다. 해시와 서명은 기록 이후의 변경을 탐지할 뿐 원본이 처음부터 정확했는지는 보장하지 않는다 | [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보) |
| 1.4.5 Privacy preservation techniques (e.g., tokenization, k-anonymity, masking, synthetic data) | 수집 최소화, 마스킹(Masking), 토큰화(Tokenization, 언어 모델의 토큰화와 다른 개념), 가명 처리(Pseudonymization), k-익명성(k-anonymity), 합성 데이터, 차등 프라이버시(Differential Privacy)를 학습 전에 적용한다. 기법마다 재식별(Re-identification)·추론·성능 절충의 한계가 있어 하나로 끝나지 않으며, 법적 의무는 관할마다 다르다 | [AI System Architecture & Lifecycle 3.6 학습 데이터의 개인정보 보호](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#36-학습-데이터의-개인정보-보호), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |

### 1.5 Identify AI Security Fundamentals and Threats

AI 시스템을 노리는 위협을 무엇을 노리고, 언제, 어떤 접근으로 성립하는가로 정리하는 목표다. 사용자 입력뿐 아니라 모델이 읽는 문서·웹·도구 결과를 누가 쓸 수 있는가가 공격 조건이 된다. 여러 위협 프레임워크는 목적이 달라 서로 대신하지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.5.1 Zero Trust (ZT) principles in AI | 제로 트러스트(Zero Trust)의 명시적 확인(Verify Explicitly)·최소 권한(Least Privilege)·침해 전제(Assume Breach)를 AI 구성 요소에 적용하고, 모델이 낸 도구 호출(Tool Calling)·인자·코드·판단과 외부에서 검색한 콘텐츠를 신뢰된 지시로 보지 않고 실행 전에 모델 밖에서 검증한다. 프롬프트 인젝션이 성공했다고 가정하고 피해 범위를 설계하는 것이 침해 전제의 AI 적용이다. *NIST SP 800-207*이 AI 전용 통제를 직접 규정한 것은 아니며, 이는 원칙을 AI 시스템에 적용한 설계 방식이다 | [AI Attack Surface & Threat Model 3.6 AI에서의 제로 트러스트](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#36-ai에서의-제로-트러스트), [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md) |
| 1.5.2 Adversarial threats (e.g., prompt injection, jailbreaking, evasion, exfiltration) | 프롬프트 인젝션(Prompt Injection)은 신뢰할 수 없는 입력이 모델 동작을 개발자의 의도와 다르게 바꾸는 공격이고, 정책 우회(Jailbreak)는 안전 제한을 피하려는 공격으로 둘은 겹칠 수 있다. 회피(Evasion)는 분류·탐지 모델이 틀리게 판단하도록 입력을 조작하고, 데이터 유출(Exfiltration)은 출력·도구 호출로 민감 정보를 내보낸다 | [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Evasion Attacks](../../ai-security/ml-security/evasion-attacks.md), [Prompt Injection 3 공격 유형과 시나리오](../../ai-security/llm-security/prompt-injection.md#3-공격-유형과-시나리오-attack-scenario), [Improper Output Handling 3.2 Markdown 이미지와 링크 미리보기를 통한 반출](../../ai-security/llm-security/improper-output-handling.md#32-markdown-이미지와-링크-미리보기를-통한-반출) |
| 1.5.3 Model inversion and data poisoning | 모델 반전(Model Inversion)은 출력이나 내부 정보로 학습 데이터의 특징이나 대표 샘플을 재구성하는 것으로, 멤버십 추론(Membership Inference)·학습 데이터 추출(Training Data Extraction)과 알아내는 대상이 다르다. 데이터 포이즈닝(Data Poisoning)은 학습·미세 조정·재학습 데이터를 오염시켜 동작을 바꾸고, 특정 신호에서만 동작하는 백도어(Backdoor)를 심는 수단도 된다 | [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Model Extraction & Privacy Attacks 3.3 모델 반전](../../ai-security/ml-security/model-extraction-privacy-attacks.md#33-모델-반전), [Data Poisoning & Backdoors](../../ai-security/ml-security/ml-data-poisoning-backdoor.md) |
| 1.5.4 Common AI threat frameworks (e.g., Open Worldwide Application Security Project (OWASP), National Institute of Standards and Technology (NIST), MITRE Adversarial Threat Landscape for Artificial-Intelligence Systems (ATLAS)) | OWASP LLM Top 10(기준: 2026판)은 대표 위험의 인식 문서(Awareness Document), OWASP AISVS(AI Security Verification Standard)는 검증 요구사항, *NIST AI 100-2*는 적대적 ML의 분류와 용어(Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations), *NIST AI RMF*는 위험 관리(Risk Management) 틀, MITRE ATLAS는 공격 전술·기법·사례(Tactics·Techniques·Case Studies) 지식베이스다. 목적이 달라 질문에 맞는 자료를 고르며, Top 10은 완전한 목록이 아니어서 위협 모델링(Threat Modeling)을 대체하지 않는다 | [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할), [AI Security References](../../ai-security/references/README.md) |

### 1.6 Implement AI Controls, Safeguards, and Principles

위협과 안전 위험에 맞서는 기본 통제를 고르는 목표다. 가드레일은 여러 층의 조합이고, 모델 안의 통제(시스템 지시, 안전 학습, 분류기)는 우회될 수 있으므로 보안 경계는 모델 밖에서 강제되는 층(권한, 허용 목록(Allowlist), 격리)에 둔다. Responsible AI 원칙은 평가 기준·승인 절차·기록 같은 운영 통제로 옮겨야 효과가 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.6.1 Large Language Model (LLM) guardrails (e.g., input/output validation, toxicity detection) | 입력(검증·인젝션 탐지·민감 정보 탐지), 컨텍스트(권한에 맞는 문서), 모델(안전 학습), 출력(유해성 분류(Toxicity Classification)·민감 정보 가림(Redaction)·형식 검증), 행동(도구 허용 목록·승인·격리), 감시의 층으로 구성한다. 가드레일 분류기도 모델이라 오탐(False Positive)·미탐(False Negative)과 우회가 있고, 과잉 차단(Over-blocking)도 실패이므로 차단률과 과잉 차단률을 함께 잰다 | [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일) |
| 1.6.2 Responsible AI principles (e.g., transparency, explainability, fairness, bias awareness) | 투명성(Transparency)·설명 가능성(Explainability)·공정성(Fairness)과 편향 인식(Bias Awareness)·책임추적성(Accountability)·프라이버시·신뢰성 같은 원칙이며 목록과 이름은 기관마다 다르다. 편향은 데이터에서만 오지 않고 체계적·통계적·인간 편향(Systemic·Statistical·Human Bias)으로 나눠 본다. 원칙은 그 자체로 통제가 아니다 | [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙), [Responsible AI: Fairness & Transparency](../../ai-security/ai-governance/responsible-ai-fairness-transparency.md) |
| 1.6.3 Model verification techniques | 모델이 요구를 만족하는지(검증)와 실제 용도에 맞는지(확인)를 평가 세트 시험, 견고성 시험(Robustness Testing), 적대적 시험(Adversarial Testing)·레드팀(Red Teaming), 공정성 평가, 설명 가능성 분석, 형식 검증, 회귀 시험(Regression Testing), 무결성·출처 검증으로 본다. 각 기법은 시험한 범위만 보장하므로 용도의 위험 수준에 맞춰 조합하고 결과를 승인 기록에 남긴다 | [AI Security vs Safety 3.4 모델 검증 기법](../../ai-security/fundamentals/ai-security-vs-safety.md#34-모델-검증-기법) |
| 1.6.4 Isolation techniques for AI environments | 학습과 운영 환경, 코드 실행 도구, 네트워크 송신(Network Egress), 테넌트·사용자, 가속기, 외부 모델 시험을 각각 분리해 한 구성 요소의 침해나 오작동이 퍼지지 않게 한다. 격리 강도는 방법마다 다르다. 컨테이너는 일반적으로 호스트 커널을 공유해 커널 취약점(Vulnerability)이나 런타임 설정 오류가 격리 경계를 위협할 수 있으므로, 신뢰할 수 없는 코드나 고위험 도구는 위협 수준에 따라 가상 머신(VM:Virtual Machine)이나 별도 샌드박스(Sandbox) 같은 더 강한 격리를 검토한다 | [AI Security vs Safety 3.5 AI 환경 격리](../../ai-security/fundamentals/ai-security-vs-safety.md#35-ai-환경-격리) |

### 1.7 Analyze AI Solutions and Use Cases

AI가 실제로 쓰이는 곳에서 위험이 어떻게 달라지는지 보는 목표다. 같은 모델이라도 출력이 쓰이는 곳의 중요도, 사람 개입 수준, 적용 법에 따라 통제의 강도가 달라진다. 보안 운영에 AI를 쓰면 분석 대상 기록이 그대로 공격 입력이 될 수 있다는 점이 다른 사용 사례와 다르다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 1.7.1 AI deployments in business workflows and software development | 조직의 AI 사용을 사용 사례 목록(Use Case Inventory)으로 파악하고, 업무 시스템에 붙인 에이전트는 사용자 위임 권한·도구 연결·기록·중지 수단을 점검한다. 개발에서는 AI 코딩 도구가 만든 코드도 같은 기준으로 리뷰하고, AI가 추천한 패키지는 실제 존재 여부와 배포자를 확인한다. 모델이 지어낸 패키지 이름을 공격자가 저장소에 먼저 등록해 악성 패키지를 배포하는 공급망 공격이 연구로 보고되어 있으며, 업계에서는 Slopsquatting이라고 부른다(표준 분류명은 아님) | [AI Governance Fundamentals 3.2 AI 사용 사례 목록](../../ai-security/ai-governance/ai-governance-fundamentals.md#32-ai-사용-사례-목록), [LLM Security in Practice 3.7 업무 시스템과 에이전트](../../ai-security/llm-security/llm-security-in-practice.md#37-업무-시스템과-에이전트), [Secure Coding 3.8 코드 리뷰](../../security-fundamentals/secure-development/secure-coding.md#38-코드-리뷰) |
| 1.7.2 Industry-specific use cases (e.g., healthcare, finance, law enforcement) | 의료·금융·고용·법 집행처럼 사람의 건강·안전·법적·경제적 권리에 영향을 줄 수 있는 분야에서는 AI의 의도된 사용 목적(Intended Purpose)과 실제 영향, 적용 법령의 분류 기준에 따라 위험 수준과 법적 의무가 정해진다. 그 분야에서 쓰인다는 사실만으로 위험 등급이 자동으로 정해지지는 않는다. AI 전용 법 외에 개인정보·의료·금융·노동·차별 금지 같은 분야별 기존 법이 함께 적용될 수 있다. 틀린 출력의 피해는 그 출력이 쓰인 곳의 중요도로 정해지므로 영향이 큰 출력은 사람이 근거를 확인하고 확정한다 | [AI Risk & Impact Assessment 3.1 사용 사례 위험 등급](../../ai-security/ai-governance/ai-risk-impact-assessment.md#31-사용-사례-위험-등급), [AI Regulation Landscape 3.6 관할별 접근 유형](../../ai-security/ai-governance/ai-regulation-landscape.md#36-관할별-접근-유형), [Misinformation 2.2 공격 대상 — 틀린 정보가 쓰이는 곳](../../ai-security/llm-security/misinformation.md#22-공격-대상--틀린-정보가-쓰이는-곳) |
| 1.7.3 AI for security operations (e.g., threat analysis, vulnerability management, security automation) | 이상 행동 분석, 경보 분류(Alert Triage), 조사 요약, 헌팅 질의(Hunting Query) 작성 같은 용도에 쓴다. 로그·메일·티켓·검색 문서 속 지시문이 분석 AI의 판단이나 도구 호출을 바꿀 수 있으므로, 외부 입력을 신뢰할 수 없는 데이터로 다루고 자동 조치 권한을 주지 않거나 최소 범위로 좁히며, 고위험 조치에는 독립적 검증과 사람 승인을 둔다. 탐지 모델은 회피와 학습 데이터 오염의 대상이 되고, 분석 AI 자체도 기록·통제 대상이다 | [AI Telemetry, Detection & Posture 3.6 AI를 활용한 보안 운영](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#36-ai를-활용한-보안-운영), [AI in Network Operations & Security](../../ai-security/telecom-ai-security/ai-network-operations-security.md), [Security Operations in Practice](../../security-fundamentals/security-operations/security-operations-in-practice.md) |

## 3. 다른 도메인과의 연결

세부 번호(예: 1.2.3, 1.5.2)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 파일럿판 Outline(2026-10-26 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 1.1.5 하드웨어 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.2 AI 인프라·플랫폼 | 가속기 격리와 펌웨어, 고속 연결을 포함한 플랫폼 설계 |
| 1.2.3·1.2.9 RAG·벡터 DB | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.6 인가(Authorization)·접근 통제 | 검색 요청자의 문서 권한 확인, 테넌트·문서 범위 필터, 권한이 바뀌거나 삭제된 문서의 검색 결과 제외 |
| 1.2.5 에이전트 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.5 식별·인증 | 에이전트와 도구의 신원, 위임 경로의 권한 |
| 1.2.5 에이전트 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.3 런타임 위협 탐지(Threat Detection) | 도구 호출·메모리 변경의 감시와 오남용 탐지 |
| 1.3.2 드리프트 | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.2 텔레메트리 | 운영 중 입력·출력 분포와 성능의 감시 |
| 1.3.2 드리프트 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.2 개발 수명주기·변경 관리(Change Management) | 모델·프롬프트·외부 모델 버전 변경 후 재평가 |
| 1.3.4 평가 지표 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.5 평가 결과의 검증·보고 | 반복 실행 결과의 분포·변동성 분석, 평가 데이터·조건·환경 기록을 통한 재현성(Reproducibility)과 검증 가능성 |
| 1.3.5 운영 방식 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.6 책임·사람의 감독 | 사람 개입 지점과 승인 책임의 설계 |
| 1.4 데이터 관리 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.1 데이터 거버넌스·계보, 3.3 학습 데이터 보안 | 출처·계보 기록과 데이터셋 무결성·버전 관리 |
| 1.4.5 개인정보 보호 기법 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.4 개인정보·지식재산, [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.2 개인정보 보호 통제 | 법적 요구와 기술적 비식별 처리(De-identification)의 연결 |
| 1.5.1 제로 트러스트 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.1 보안 설계 원칙 | 모델 출력 불신과 요청마다 판단하는 설계 |
| 1.5.2·1.5.3 적대적 위협 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.1 위협 모델링, 6.4 보안 시험·레드팀 | 위협의 성립 조건 도출과 시험 시나리오 |
| 1.5.3 모델 반전·포이즈닝 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.6 모델의 기밀성(Confidentiality)·무결성·가용성 | 모델 반전은 학습 데이터·모델의 기밀성, 포이즈닝은 학습 데이터·모델의 무결성 문제(가용성은 자원 소모 같은 별도 위협과 연결) |
| 1.5.4 위협 프레임워크 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.1 거버넌스·프레임워크 | 위험 관리 틀과 위협 분류 자료의 쓰임 구분 |
| 1.6.1 가드레일 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.4 가드레일·통제 설계 | 입력·출력·행동 층의 통제 구현 |
| 1.6.2 Responsible AI | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.2 Responsible AI·윤리 | 원칙을 평가 기준과 승인 절차로 운영 |
| 1.6.3 모델 검증 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.5 모델 수명주기 거버넌스 | 승인 전 검증과 승인 기록 |
| 1.6.4 격리 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.2 AI 인프라·플랫폼 | 학습·운영·실행 환경과 테넌트의 분리 |
| 1.7.1 업무·개발 도입 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.5 제3자·공급망 위험 | 외부 모델·서비스·패키지 도입의 실사(Due Diligence)·계약·공급망 검증(내부 개발 절차와 사용 승인은 2.1 정책 범위) |
| 1.7.3 보안 운영의 AI | [Domain 5](domain-5-secure-ai-operations-and-incident-response.md) 5.3 런타임 위협 탐지, [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.4 보안 시험·레드팀 | AI 기반 탐지·분류 운영과 AI 보조 시험 도구 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 1.1 | 5 | 5 | 0 | 0 |
| 1.2 | 9 | 9 | 0 | 0 |
| 1.3 | 5 | 5 | 0 | 0 |
| 1.4 | 5 | 5 | 0 | 0 |
| 1.5 | 4 | 4 | 0 | 0 |
| 1.6 | 4 | 4 | 0 | 0 |
| 1.7 | 3 | 3 | 0 | 0 |
| 합계 | 35 | 35 | 0 | 0 |

모든 세부 목표가 지식베이스 문서로 연결된다. 1.1~1.6은 [AI Security Fundamentals](../../ai-security/fundamentals/README.md)가 중심이고, 1.7은 [AI Governance](../../ai-security/ai-governance/README.md)·[AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)·[Telecom AI Security](../../ai-security/telecom-ai-security/README.md)의 사용 사례 관점 절로 연결된다. 산업별 사용 사례(1.7.2)는 분야별 사례 문서 대신 위험 등급과 적용 법의 판단 방법으로 연결했다.

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법
- [AI Security Fundamentals](../../ai-security/fundamentals/README.md), [AI Security](../../ai-security/README.md)

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
