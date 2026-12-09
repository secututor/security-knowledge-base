# Domain 1. Artificial Intelligence (AI) Concepts and Security Fundamentals

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence

ISC2 AI Security 파일럿 시험 Domain 1의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 10%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 1.1 Artificial Intelligence (AI) Concepts and Security Fundamentals

관련 문서: [AI Security Fundamentals (AI 보안 기초)](../../ai-security/fundamentals/README.md)

- 1.1.1 AI types, evolution, and the broader AI ecosystem → [AI & ML Fundamentals 3.1 AI의 유형과 발전](../../ai-security/fundamentals/ai-ml-fundamentals.md#31-ai의-유형과-발전), [3.6 AI 생태계](../../ai-security/fundamentals/ai-ml-fundamentals.md#36-ai-생태계)
- 1.1.2 ML paradigms (e.g., supervised, unsupervised, reinforcement) → [AI & ML Fundamentals 3.2 머신러닝 학습 방식](../../ai-security/fundamentals/ai-ml-fundamentals.md#32-머신러닝-학습-방식)
- 1.1.3 Deep learning and evolutionary computation → [AI & ML Fundamentals 3.3 딥러닝과 진화적 계산](../../ai-security/fundamentals/ai-ml-fundamentals.md#33-딥러닝과-진화적-계산)
- 1.1.4 Neural networks (e.g., Convolutional Neural Networks (CNN), Recurrent Neural Networks (RNN), transformers) → [AI & ML Fundamentals 3.4 신경망의 기본 구조](../../ai-security/fundamentals/ai-ml-fundamentals.md#34-신경망의-기본-구조)
- 1.1.5 AI hardware infrastructure (e.g., Graphics Processing Unit (GPU), Tensor Processing Unit (TPU), memory) → [AI System Architecture & Lifecycle 3.9 AI 하드웨어 인프라](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#39-ai-하드웨어-인프라)

### 1.2 Analyze Generative Artificial Intelligence (GenAI) and Modern Architectures

관련 문서: [AI Security Fundamentals (AI 보안 기초)](../../ai-security/fundamentals/README.md), [Generative AI & LLM Fundamentals](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md), [Agentic AI Systems](../../ai-security/fundamentals/agentic-ai-systems.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md)

- 1.2.1 GenAI, language, and multi-modal models → [Generative AI & LLM Fundamentals 1 개요](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#1-개요-what), [Generative AI & LLM Fundamentals 3.1 생성형 모델의 종류](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#31-생성형-모델의-종류)
- 1.2.2 Prompt engineering concepts → [Generative AI & LLM Fundamentals 3.5 프롬프트와 프롬프트 설계](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#35-프롬프트와-프롬프트-설계)
- 1.2.3 Retrieval-Augmented Generation (RAG) → [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스)
- 1.2.4 Model fine-tuning techniques (e.g., Low-Rank Adaptation (LoRA), Parameter-Efficient Fine-Tuning (PEFT)) → [Generative AI & LLM Fundamentals 3.7 미세 조정](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#37-미세-조정)
- 1.2.5 Autonomous systems, agents, and Agentic AI (e.g., agent-to-agent, session persistence, memory) → [Agentic AI Systems 1 개요](../../ai-security/fundamentals/agentic-ai-systems.md#1-개요-what), [Agentic AI Systems 3.4 메모리와 세션 지속](../../ai-security/fundamentals/agentic-ai-systems.md#34-메모리와-세션-지속), [Agentic AI Systems 3.5 다중 에이전트와 에이전트 간 통신](../../ai-security/fundamentals/agentic-ai-systems.md#35-다중-에이전트와-에이전트-간-통신)
- 1.2.6 Natural Language Processing (NLP) building blocks → [Generative AI & LLM Fundamentals 3.2 자연어 처리 구성 요소](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#32-자연어-처리-구성-요소)
- 1.2.7 Embeddings and context windows → [Generative AI & LLM Fundamentals 3.4 임베딩과 컨텍스트 윈도우](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#34-임베딩과-컨텍스트-윈도우)
- 1.2.8 Token management → [Generative AI & LLM Fundamentals 3.3 토큰과 토큰 관리](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#33-토큰과-토큰-관리)
- 1.2.9 Vector databases → [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](../../ai-security/fundamentals/generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스)

### 1.3 Evaluate AI Limitations and Performance

관련 문서: [AI Security Fundamentals (AI 보안 기초)](../../ai-security/fundamentals/README.md), [AI Reliability & Evaluation](../../ai-security/fundamentals/ai-reliability-evaluation.md)

- 1.3.1 Model reliability limitations (e.g., hallucinations, non-determinism, uncertainty) → [AI Reliability & Evaluation 3.1 환각](../../ai-security/fundamentals/ai-reliability-evaluation.md#31-환각), [AI Reliability & Evaluation 3.2 비결정성](../../ai-security/fundamentals/ai-reliability-evaluation.md#32-비결정성), [AI Reliability & Evaluation 3.3 불확실성과 보정](../../ai-security/fundamentals/ai-reliability-evaluation.md#33-불확실성과-보정), [Misinformation 2.3 왜 계속 생기는가](../../ai-security/llm-security/misinformation.md#23-왜-계속-생기는가)
- 1.3.2 Lifecycle degradation (e.g., model, data, and behavioral drift) → [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../../ai-security/fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하), [AI System Architecture & Lifecycle 3.8 드리프트 관리](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#38-드리프트-관리)
- 1.3.3 Model collapse → [AI Reliability & Evaluation 3.5 모델 붕괴](../../ai-security/fundamentals/ai-reliability-evaluation.md#35-모델-붕괴)
- 1.3.4 Standard evaluation metrics and benchmarks → [AI Reliability & Evaluation 3.6 평가 지표](../../ai-security/fundamentals/ai-reliability-evaluation.md#36-평가-지표), [AI Reliability & Evaluation 3.7 벤치마크와 그 한계](../../ai-security/fundamentals/ai-reliability-evaluation.md#37-벤치마크와-그-한계)
- 1.3.5 Operational modes (e.g., Human-in-the-Loop (HITL) vs. automated execution) Artificial Intelligence Security → [AI Reliability & Evaluation 3.8 운영 방식 — 사람 개입과 자동 실행](../../ai-security/fundamentals/ai-reliability-evaluation.md#38-운영-방식--사람-개입과-자동-실행)

### 1.4 Apply Data Management and Privacy in AI

관련 문서: [AI System Architecture & Lifecycle](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md), [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md)

- 1.4.1 Data types and collection parameters (e.g., structured vs. unstructured) → [AI System Architecture & Lifecycle 3.2 데이터 유형과 수집](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#32-데이터-유형과-수집)
- 1.4.2 Data lifecycle stages (e.g., acquisition, extraction, cleaning, transformation, labeling) → [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기)
- 1.4.3 Data quality standards (e.g., accuracy, completeness, relevance) → [AI System Architecture & Lifecycle 3.4 데이터 품질](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#34-데이터-품질)
- 1.4.4 Data provenance → [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보)
- 1.4.5 Privacy preservation techniques (e.g., tokenization, k-anonymity, masking, synthetic data) → [AI System Architecture & Lifecycle 3.6 학습 데이터의 개인정보 보호](../../ai-security/fundamentals/ai-system-architecture-lifecycle.md#36-학습-데이터의-개인정보-보호)

### 1.5 Identify AI Security Fundamentals and Threats

관련 문서: [AI Attack Surface & Threat Model](../../ai-security/fundamentals/ai-attack-surface-threat-model.md), [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md), [AI Security References (참조 정의집)](../../ai-security/references/README.md) (작성 예정)

- 1.5.1 Zero Trust (ZT) principles in AI → [AI Attack Surface & Threat Model 3.6 AI에서의 제로 트러스트](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#36-ai에서의-제로-트러스트)
- 1.5.2 Adversarial threats (e.g., prompt injection, jailbreaking, evasion, exfiltration) → [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Evasion Attacks](../../ai-security/ml-security/evasion-attacks.md), [Prompt Injection 3 공격 유형과 시나리오](../../ai-security/llm-security/prompt-injection.md#3-공격-유형과-시나리오-attack-scenario), [Improper Output Handling 3.2 Markdown 이미지와 링크 미리보기를 통한 반출](../../ai-security/llm-security/improper-output-handling.md#32-markdown-이미지와-링크-미리보기를-통한-반출)
- 1.5.3 Model inversion and data poisoning → [AI Attack Surface & Threat Model 3.3 적대적 위협 개관](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#33-적대적-위협-개관), [Model Extraction & Privacy Attacks 3.3 모델 반전](../../ai-security/ml-security/model-extraction-privacy-attacks.md#33-모델-반전), [Data Poisoning & Backdoors](../../ai-security/ml-security/ml-data-poisoning-backdoor.md)
- 1.5.4 Common AI threat frameworks (e.g., Open Worldwide Application Security Project (OWASP), National Institute of Standards and Technology (NIST), MITRE Adversarial Threat Landscape for Artificial-Intelligence Systems (ATLAS)) → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../../ai-security/fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할)

### 1.6 Implement AI Controls, Safeguards, and Principles

관련 문서: [AI Security vs Safety](../../ai-security/fundamentals/ai-security-vs-safety.md), [LLM Security (대규모 언어 모델 보안)](../../ai-security/llm-security/README.md), [AI Governance (AI 거버넌스)](../../ai-security/ai-governance/README.md), [AI Infrastructure Security (AI 인프라 보안)](../../ai-security/ai-infrastructure-security/README.md)

- 1.6.1 Large Language Model (LLM) guardrails (e.g., input/output validation, toxicity detection) → [AI Security vs Safety 3.3 LLM 가드레일](../../ai-security/fundamentals/ai-security-vs-safety.md#33-llm-가드레일)
- 1.6.2 Responsible AI principles (e.g., transparency, explainability, fairness, bias awareness) → [AI Security vs Safety 3.2 Responsible AI 원칙](../../ai-security/fundamentals/ai-security-vs-safety.md#32-responsible-ai-원칙)
- 1.6.3 Model verification techniques → [AI Security vs Safety 3.4 모델 검증 기법](../../ai-security/fundamentals/ai-security-vs-safety.md#34-모델-검증-기법)
- 1.6.4 Isolation techniques for AI environments → [AI Security vs Safety 3.5 AI 환경 격리](../../ai-security/fundamentals/ai-security-vs-safety.md#35-ai-환경-격리)

### 1.7 Analyze AI Solutions and Use Cases

관련 문서: [Security Operations in Practice](../../security-fundamentals/security-operations/security-operations-in-practice.md), [AI Security Fundamentals (AI 보안 기초)](../../ai-security/fundamentals/README.md)

- 1.7.1 AI deployments in business workflows and software development
- 1.7.2 Industry-specific use cases (e.g., healthcare, finance, law enforcement)
- 1.7.3 AI for security operations (e.g., threat analysis, vulnerability management, security automation) Artificial Intelligence Security

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 AI 고유 내용이 작성 예정 문서로 채워진다는 뜻이며, "작성 예정"은 아직 연결할 문서가 없다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 1.1 | 5 | 작성 예정 |
| 1.2 | 9 | 작성 예정 |
| 1.3 | 5 | 작성 예정 |
| 1.4 | 5 | 연결 |
| 1.5 | 4 | 연결 + 보강 예정 |
| 1.6 | 4 | 작성 예정 |
| 1.7 | 3 | 연결 + 보강 예정 |
| 합계 | 35 | |

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
