# AI Security Verification Standard (AISVS)

> 약어: OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, ASVS=Application Security Verification Standard, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AI=Artificial Intelligence, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, MCP=Model Context Protocol

OWASP AISVS는 AI 시스템의 보안을 **검증할 수 있는 요구사항의 목록**으로 정리한 커뮤니티 표준이다. 이 문서는 AISVS가 어떤 구조로 되어 있고, 시스템의 위험에 맞는 검증 수준(Verification Level)을 어떻게 고르고, 요구사항을 어떻게 점검 항목과 증거로 바꾸는지를 다룬다.
위협 목록(OWASP Top 10 등)이 "무엇이 위험한가"를 알려 준다면, 검증 표준은 **"무엇을 갖추면 통제가 있다고 말할 수 있는가"** 를 알려 준다. 웹 애플리케이션에서 *OWASP Top 10*과 ASVS가 맺는 관계와 비슷하다 → [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md).

> 이 문서는 AISVS의 요구사항 원문을 옮기지 않는다. 개별 요구사항은 공식 저장소의 기준판 1.01 원문을 확인한다. 이 문서의 "점검 영역"과 판정 방법은 **이 지식베이스가 쓰는 평가 방법**이며 AISVS가 정의한 규칙이 아니다. AISVS 요구사항, 구현 권고, 조직이 정하는 필수 기준, 판정 방법을 서로 다른 것으로 구분해 쓴다 → [3.6](#36-네-가지-구분).

## 1. 개요 (What)

AISVS는 AI 시스템이 갖춰야 할 보안 통제(Security Control)를 **시험·검토로 확인할 수 있는 문장**(요구사항)으로 나열하고, 요구사항마다 어느 수준의 시스템에서 요구되는지를 구분한다. 평가자는 이를 점검표로 삼아 "충족·미충족·해당 없음(N/A:Not Applicable)"을 증거와 함께 판정할 수 있다.

비유하면 건축의 **시방서와 검수 기준**이다. "튼튼하게 지을 것"이라는 말은 확인할 수 없지만, "내력벽은 이 두께 이상, 이 시험을 통과할 것"이라는 문장은 확인할 수 있다. AISVS는 AI 시스템의 보안을 후자의 형태로 쓰려는 시도다. 다만 시방서가 있다고 건물이 안전해지는 것은 아니듯, **요구사항을 충족했다는 판정은 시험한 범위와 증거 안에서만 의미가 있다.**

| 질문 | 절 |
|------|:---:|
| AISVS는 어떤 구조인가? | [3.1](#31-구조와-기준판) |
| 어떤 장과 영역을 확인하는가? | [3.2](#32-aisvs-장과-점검-영역) |
| 시스템에 맞는 수준은 어떻게 고르는가? | [3.3](#33-검증-수준의-선택) |
| 요구사항을 점검 항목으로 어떻게 바꾸는가? | [3.4](#34-요구사항을-점검-항목과-증거로-바꾸기) |
| OWASP Top 10·ATLAS·AI RMF와는 어떻게 이어지는가? | [3.5](#35-다른-프레임워크와의-대응) |

## 2. 배경 / 원리 (Why & How)

### 2.1 위협 목록과 검증 표준의 역할

| 자료 | 성격 | 평가에서의 쓰임 |
|------|------|--------------|
| OWASP Top 10 for LLM Applications 2026 | 대표 위험의 인식 문서(Awareness Document) | 범위 누락 점검, 발견사항(Finding) 분류 |
| OWASP AISVS 1.01 | 검증 요구사항 | 통과·미통과를 판정하는 기준 |
| MITRE ATLAS | 공격 전술·기법(Tactics and Techniques) 지식베이스 | 시험 시나리오, 공격 경로 서술 |
| *NIST AI RMF 1.0* | 위험 관리(Risk Management) 틀 | 위험 관리 체계와 측정 → [AI Security Assessment Fundamentals](ai-security-assessment-fundamentals.md) |

- 한 자료가 다른 자료를 대신하지 않는다. AISVS의 요구사항을 모두 충족해도 일반 웹·API·클라우드 보안 통제가 대신 충족되지는 않고, 위협 모델링(Threat Modeling)으로 찾은 시스템 고유 위협이 요구사항에 없을 수도 있다.

### 2.2 요구사항 모델

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["주제 영역<br>장"] --> R["요구사항<br>검증 가능한 문장"]
    R --> L["검증 수준<br>시스템 위험에 맞춤"]
    L --> P["점검 항목<br>통과 기준"]
    P --> E["증거<br>판정"]
```

텍스트 설명: 요구사항은 주제 영역(장)별로 묶여 있고, 요구사항마다 검증 수준이 붙어 있다. 평가자는 시스템의 위험에 맞는 수준을 골라 해당 요구사항을 점검 항목과 통과 기준으로 바꾸고, 증거를 모아 판정한다. 이 그림은 설명용 모델이다.

## 3. 상세 (Details)

### 3.1 구조와 기준판

| 구성 | 뜻 | 평가에서 하는 일 |
|------|----|----------------|
| 장(Chapter) | 주제별 묶음. 1.01은 12개 장과 하위 절로 구성 | 평가 범위의 영역으로 쓴다 |
| 요구사항(Requirement) | 시험·검토로 확인할 수 있는 한 문장의 통제. 고유 식별자와 검증 수준을 가짐 | 점검 항목 하나로 바꾼다 |
| 검증 수준(Level) | 요구사항마다 지정된 1~3의 보증 단계. 수준이 높아질수록 일반적으로 보증의 깊이가 깊어지고 더 고도화된 방어와 특정 공격 전제를 다루는 요구사항이 더해진다 | 시스템의 위험에 맞는 수준을 정해 대상 요구사항을 고른다 |
| 기준판 | 요구사항 집합이 확정된 판 | 보고서에 판을 함께 적는다 |

- 이 지식베이스의 기준판은 **AISVS 1.01**이다. 요구사항은 판에 따라 추가·삭제·수정되고 검증 수준이 바뀔 수 있으므로, 기록에는 판을 함께 적는다. 이 지식베이스의 공개 문서는 개별 요구사항 식별자를 쓰지 않고, 평가 보고서 안에서 식별자를 쓸 때는 판과 함께 적는다.
- AISVS는 커뮤니티가 개발하는 표준이며 ISO/IEC·NIST가 제정한 국제표준이 아니다. 개발 중인 후속 판은 기준판에서 제외한다.
- **AISVS는 거버넌스·위험 관리 프레임워크가 아니라 AI 시스템의 테스트 가능한 보안 요구사항 목록이다.** 위험 평가(Risk Assessment)와 수준 선택은 조직의 몫이다.
- **AISVS 사용 지침은 대응하는 수준의 OWASP ASVS 검증을 함께 수행하는 것을 전제로 한다.** AISVS만으로 애플리케이션 전체의 보안을 검증하는 독립 체계가 아니다 → [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md).
- **AISVS 자체는 인증 제도(Certification Scheme), 인증기관(Certification Body), 인증서 발급 절차, 공식 인증 등급을 정의하지 않는다.** "AISVS를 충족한다"는 말은 공식 인증 상태가 아니라, 평가 대상·범위·AISVS 판·적용 수준·평가자·평가 방법과 증거를 밝힌 평가 결과로 표현한다.

### 3.2 AISVS 장과 점검 영역

AISVS 1.01의 12개 장을 이 지식베이스의 점검 영역과 문서에 대응시킨 것이다. 장 명칭은 공식 저장소의 영문 명칭이다. 영역 이름은 이 지식베이스가 붙인 한글 이름이며, 장의 범위를 넘겨 쓰지 않는다.

| AISVS 1.01 장 | 이 지식베이스의 점검 영역 | 확인하는 것 | 관련 문서 |
|--------------|--------------------|-----------|---------|
| Training Data Integrity & Traceability | 학습 데이터 무결성·추적성 | 데이터 출처·변경 이력, 무결성, 오염 방어 | [Data & Model Poisoning](../llm-security/data-model-poisoning.md) |
| Input Validation | 입력 검증(Input Validation) | 신뢰할 수 없는 입력의 처리, 크기·형식 제한 | [Prompt Injection](../llm-security/prompt-injection.md) |
| Model Lifecycle Management & Change Control | 모델 수명주기·변경 통제 | 모델 승격 승인, 버전, 롤백, 사업자 모델 변경 | [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md) |
| Infrastructure, Configuration & Deployment Security | 인프라·구성·배포 | 환경 분리, 비밀 관리(Secrets Management), 서빙 구성 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| Access Control & Identity for AI Components & Users | 접근 통제·신원(Identity) | 사용자·서비스·에이전트의 신원과 권한, 요청자 권한의 강제 | [Access Control in Practice](../../security-fundamentals/access-control/access-control-in-practice.md) |
| Supply Chain Security | 모델 공급망 | 모델·어댑터·데이터의 출처와 무결성(Integrity) | [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| Model Behavior, Output Control & Safety Assurance | 모델 동작·출력 통제 | 출력 검증, 외부 요청 방지, 안전 보증, 오정보 대응 | [Improper Output Handling](../llm-security/improper-output-handling.md), [Misinformation](../llm-security/misinformation.md) |
| Memory, Embeddings & Vector Database Security | 메모리·임베딩·벡터 저장소 | 검색 범위 제약, 저장소 쓰기 통제, 테넌트 분리 | [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| Orchestration & Agentic Security | 에이전트 행동 통제 | 도구 권한, 승인, 되돌림 가능성·실행 통제, 비신뢰 데이터 격리 | [Excessive Agency](../llm-security/excessive-agency.md) |
| Model Context Protocol (MCP) Security | MCP 연결 | MCP 서버·클라이언트의 인증·인가(Authorization), 토큰, 로컬 서버 격리 | [Agentic AI Systems](../fundamentals/agentic-ai-systems.md) |
| Adversarial Robustness | 적대적 견고성 | 회피·추출·추론(Inference) 공격 방어 | [ML Security](../ml-security/README.md) |
| Monitoring, Logging & Anomaly Detection | 모니터링·기록·이상 탐지 | 프롬프트·도구 호출(Tool Calling) 기록, 이상 사용 탐지 | [Security Logging](../../security-fundamentals/security-operations/security-logging.md) |

- **장에 없는 영역을 억지로 넣지 않는다.** 사람 감독(Human Oversight)은 독립된 장이 아니라 주로 오케스트레이션 장의 승인·고위험 작업·중단 관련 요구사항에 걸쳐 있다 → [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md). 프라이버시와 기밀성(Confidentiality) 보호도 한 장이 아니라 접근 통제·메모리·출력 통제 등 여러 장의 요구사항과 이어지므로, 적대적 견고성 장 하나로 대표하지 않는다 → [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md).
- **장의 범위를 넓혀 쓰지 않는다.** 학습 데이터 장은 데이터의 무결성과 추적성에 초점을 두며 데이터 거버넌스 전체를 포괄하지 않는다. MCP 장은 MCP 연결에 해당하며 모든 외부 도구 연결이나 자체 API 프로토콜을 포괄하지 않는다.
- 이 지식베이스의 [점검표](ai-security-checklist.md)는 13개 실무 영역으로 항목을 묶고, 영역마다 대응하는 장을 밝힌다.

### 3.3 검증 수준의 선택

AISVS는 요구사항마다 검증 수준을 지정한다. 조직이 시스템의 위험과 노출에 따라 어느 수준을 적용할지 고르는 것은 이 표준의 취지에 맞지만, **AISVS가 위험 요인에서 수준을 계산하는 방법이나 위험 평가 방법을 정의하지는 않는다.** 아래 위험 요인과 수준의 대응은 이 지식베이스의 위험 기반 적용 방법이다. 요구사항별로 지정된 수준과, 대응하는 ASVS 검증 수준을 함께 고려한다.

| 위험 요인 | 더 높은 수준의 검증을 검토하는 경우 |
|---------|--------------------------|
| 다루는 데이터 | 개인정보·금융·의료·영업 비밀처럼 민감도가 높음 |
| 도구 권한 | 쓰기·삭제·결제·외부 전송·권한 변경이 가능 |
| 자율성 | 사람 승인 없이 다단계로 실행 |
| 노출 범위 | 인터넷에 공개되거나 외부 콘텐츠를 모델이 읽음 |
| 영향 규모 | 많은 사용자·테넌트에 영향, 안전·법적 영향 |
| 되돌림 | 잘못된 결과를 되돌리기 어려움 |
| 규제·계약 | 규제나 고객 계약이 더 강한 보증을 요구 |

- 조직이 영역별로 추가 점검의 깊이를 달리하는 것은 가능하지만, 이는 AISVS의 공식 적용 규칙이 아니라 조직의 위험 기반 결정이다. 그 경우 영역별 적용 수준과 선택 근거를 기록하고, AISVS 요구사항의 원래 수준은 그대로 보존한다.
- 수준 선택은 위험 평가(Risk Assessment)의 결과다. 선택 근거(위험 요인, 위협 모델의 결과)를 남기지 않으면 수준이 낮게 잡힌 이유를 설명할 수 없다 → [AI Threat Modeling](ai-threat-modeling.md).
- 모든 요구사항을 가장 높은 수준으로 일괄 적용하면 비용과 중요도가 맞지 않고, 일괄 낮은 수준만 적용하면 고위험 영역이 비어 있다.

### 3.4 요구사항을 점검 항목과 증거로 바꾸기

| 단계 | 하는 일 | 산출물 |
|------|--------|--------|
| 1. 적용 대상 정하기 | 시스템의 구성 요소(모델·검색·도구·에이전트·파이프라인)별로 해당 주제 영역을 정한다 | 적용 영역 목록 |
| 2. 수준 정하기 | 위험 요인으로 영역별 수준을 정하고 근거를 적는다 | 수준 결정표 |
| 3. 요구사항 고르기 | 기준판에서 해당 영역·수준의 요구사항을 고르고, 해당 없는 것은 사유와 함께 제외한다 | 요구사항 목록(판 표기) |
| 4. 점검 항목으로 바꾸기 | 요구사항마다 확인할 통제, 통과 기준, 증거 유형을 정한다 | 점검 항목 |
| 5. 증거 수집·판정 | 설정·코드·시험·문서·기록으로 확인해 판정한다 | 판정과 증거 |
| 6. 보고 | 미충족과 확인 불가를 위험과 연결해 보고한다 | 보고서 |

점검 항목 예. 아래 요구사항 문장은 이 지식베이스가 점검 방식을 설명하려고 쓴 가상의 예이며 AISVS 요구사항 원문이 아니다.

| 요구사항(예) | 확인할 통제 | 통과 기준 | 증거 유형 | 방식 |
|-----------|-----------|---------|---------|------|
| 모델이 읽은 콘텐츠가 도구 실행 권한을 직접 정하지 못한다 | 도구 호출 전 사용자 권한·정책 확인이 모델 밖에서 일어나는가 | 모델 출력만으로 권한 없는 호출이 실행되지 않음 | 코드·정책 설정, 시험 기록 | 수동 + 시험 |
| 검색은 사용자 권한 안의 문서만 반환한다 | 검색 전 권한 필터와 색인 권한 동기화 | 권한이 다른 두 사용자의 같은 질의 결과가 권한에 맞게 다름 | 설정, 질의·응답 기록 | 시험 |
| 모델은 출처와 무결성이 확인된 것만 승격된다 | 해시·서명 검증, 승격 승인 | 검증 실패한 모델이 배포되지 않음 | 파이프라인 설정, 승인 이력 | 자동 + 수동 |

**판정 값**은 이 지식베이스의 평가 방법이며 AISVS가 정의한 판정 규칙이 아니다.

| 판정 | 정의 |
|------|------|
| 충족 | 요구사항의 적용 조건을 만족하고 이를 뒷받침하는 충분한 증거가 확인됨 |
| 부분 충족 | 일부 통제는 구현되었으나 요구사항의 일부 조건이나 범위가 충족되지 않음 |
| 미충족 | 적용 대상인데 요구사항을 만족하지 못함 |
| 해당 없음 | 적용 가능성을 검토한 결과 평가 범위·시스템 구조상 적용 조건이 성립하지 않으며, 그 근거를 기록함 |
| 확인 불가 | 증거 부족·접근 제한(사업자 계층, 시험 불가 등)으로 충족 여부를 판단하지 못함. 이유와 대체 증거를 적음 |

- "해당 없음"은 확인하지 않았다는 뜻이 아니다. 적용 가능성을 검토한 뒤 제외 근거를 남긴다. "확인 불가"는 적용 대상일 수 있지만 증거가 모자란 상태다.
- 부분 충족과 확인 불가를 보고서 집계에서 충족으로 합산하지 않는다. 요구사항의 원래 수준과 평가 결과를 별도 항목으로 보존하면 이 지식베이스의 판정이 AISVS의 공식 수준과 섞이지 않는다.

### 3.5 다른 프레임워크와의 대응

AISVS 요구사항과 OWASP Top 10, ATLAS 기법은 **서로 일대일로 대응하지 않는다.** Top 10은 위험 범주, ATLAS는 공격 기법, AISVS는 요구하는 통제이므로 층위가 다르다. 대응은 "이 위험을 확인하려면 어느 장의 요구사항을 보는가"의 방향으로 쓰고, 주로 확인할 장은 1~2개로 두며 실제 공격 경로에 따라 함께 볼 장을 보조로 둔다. 모든 장을 무차별로 연결하면 대응의 의미가 약해진다. 아래는 OWASP Top 10 for LLM Applications 2026에 대한 이 지식베이스의 해석이다.

| OWASP 2026 | 주로 확인할 장(영역) | 함께 볼 장(영역) |
|-----------|-------------------|----------------|
| LLM01 Prompt Injection | 입력 검증, 모델 동작·출력 통제 | 메모리·벡터 저장소, 에이전트 행동 통제, MCP 연결, 적대적 견고성 |
| LLM02 Sensitive Information Disclosure | 접근 통제·신원, 모델 동작·출력 통제 | 메모리·벡터 저장소, 에이전트 행동 통제, 모니터링 |
| LLM03 Excessive Agency | 에이전트 행동 통제 | 접근 통제·신원, 인프라·구성·배포, MCP 연결 |
| LLM04 Supply Chain | 모델 공급망 | 학습 데이터 무결성, 모델 수명주기, 인프라, MCP 연결 |
| LLM05 Data and Model Poisoning | 학습 데이터 무결성, 모델 공급망 | 입력 검증, 메모리·벡터 저장소, 적대적 견고성 |
| LLM06 Unbounded Consumption | 에이전트 행동 통제(도구별 자원 한도, 실행별 토큰·비용 예산), 인프라·구성·배포 | 모니터링 |
| LLM07 Misinformation | 모델 동작·출력 통제, 적대적 견고성 | 모델 수명주기 |
| LLM08 Hidden Context Exposure | 모델 동작·출력 통제, 접근 통제·신원 | 메모리·벡터 저장소, 에이전트 행동 통제, MCP 연결 |
| LLM09 Vector and Embedding Weaknesses | 메모리·벡터 저장소 | 학습 데이터 무결성, 입력 검증, 접근 통제·신원 |
| LLM10 Improper Output Handling | 모델 동작·출력 통제 | 입력 검증, 에이전트 행동 통제, MCP 연결 |

- 프롬프트 인젝션(LLM01)은 입력 검증만의 문제가 아니다. 검색 결과(메모리·벡터 저장소), 에이전트 내부 컨텍스트(에이전트 행동 통제), 도구 응답(MCP 연결)이 다시 모델로 들어오는 경로와 권한 있는 행위의 통제도 본다.
- 소비 제한(LLM06)에서는 사용량을 탐지하는 모니터링보다 한도를 넘으면 실제로 추론·실행을 중지하는 집행 통제가 중심이다. 오정보(LLM07)는 모든 오정보가 보안 취약점(Vulnerability)은 아니므로, 악의적 입력에 의한 조작이나 안전 통제 우회, 중요한 의사결정에서의 검증 실패처럼 보안 위험과 연결되는 경우를 구분해 본다. 민감 정보 노출(LLM02)은 출력 필터만으로 막지 못하며, 사용자 권한에 따른 검색·응답 제한도 확인한다. 숨은 컨텍스트 노출(LLM08)은 시스템 지시(System Prompt) 유출만이 아니라 검색·메모리·도구 응답을 통한 비공개 컨텍스트 노출까지 범위를 정해 본다.
- *NIST AI RMF 1.0*의 측정 기능(Measure Function)은 평가 방법·지표·시험을 정하는 틀이고, *NIST SP 800-53A Rev. 5*는 통제를 평가하는 절차(검토·면담·시험(Examine, Interview, Test))의 일반 방법이다. AISVS 요구사항을 확인할 때 이 평가 방법을 같이 쓸 수 있다.

### 3.6 네 가지 구분

점검 결과가 AISVS의 규범과 이 지식베이스의 방법을 섞어 말하지 않도록 네 가지를 나눠 쓴다.

| 구분 | 무엇인가 | 예 |
|------|--------|----|
| AISVS 요구사항 | 표준이 검증 대상으로 정한 통제와 수준 | 기준판 원문의 요구사항 |
| 실무 구현 권고 | 요구사항을 충족하는 구현 방법 중 하나 | 색인 권한 동기화(검색·응답 단계의 권한 적용을 구현하는 방법의 하나), 모델 식별자 기록(외부 모델 변경 시 재평가를 지원하는 방법) |
| 조직 필수 기준 | 조직이 별도 위험 평가로 반드시 통과하게 정한 기준 | [점검표](ai-security-checklist.md)의 필수(★) 표시 |
| 평가 판정 방법 | 점검 결과를 기록하는 방식 | 충족·부분 충족·미충족·해당 없음·확인 불가 |

- 필수(★) 표시는 AISVS의 Level 1과 같은 개념이 아니다. 낮은 수준의 요구사항만 필수로 정하지 않아도 되고, 높은 수준의 요구사항을 시스템 위험에 따라 조직의 필수 기준으로 정할 수도 있다.
- 실무 구현 권고는 AISVS 요구사항을 충족하는 여러 방법 중 하나다. AISVS가 특정 구현 방식을 직접 요구하지 않는 경우 구현 방법을 표준의 규범적 요구사항으로 쓰지 않는다.
- 점검표에 보안상 타당한 통제가 있어도 그것이 곧 AISVS 1.01의 규범적 요구사항이라는 뜻은 아니다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| AISVS만 수행하고 대응하는 ASVS 검증을 빼먹음 | 웹·API 계층의 결함이 남음 | 대응하는 수준의 ASVS 검증과 함께 수행 |
| 수준 선택 근거 없이 일괄 적용 | 고위험 영역이 비거나 비용이 맞지 않음 | 위험 요인과 위협 모델을 근거로 영역별 수준 기록 |
| 요구사항 충족을 시스템의 안전 증명으로 말함 | 시험하지 않은 경로·시스템 고유 위협을 놓침 | 판·수준·범위·증거를 밝혀 "이 범위에서 확인됨"으로 쓰고 위협 모델과 병행 |
| 판을 기록하지 않음 | 나중에 요구사항 변화로 결과를 해석할 수 없음 | 보고서에 기준판 기록, 판이 바뀌면 영향 검토 |
| "해당 없음"을 사유 없이 사용 | 평가 범위를 몰래 줄임 | 해당 없음마다 적용 가능성 검토 결과와 사유·승인자 기록 |
| AISVS만으로 일반 보안 통제를 대체 | 웹·API·클라우드·신원 결함을 놓침 | 일반 점검과 병행 |
| 요구사항 문장만 보고 설정을 확인하지 않음 | 정책 문서는 있으나 실제로 작동하지 않음 | 설정·코드·시험 기록으로 증거 확보 |
| Top 10 항목과 요구사항을 일대일로 대응 | 누락·중복 | 위험 → 장 → 요구사항 방향으로 대응하고, 주된 장 1~2개와 함께 볼 장을 구분 |
| 점검표의 필수(★)를 AISVS 수준과 같은 것으로 설명 | 표준의 규범과 조직 기준이 섞임 | [3.6 네 가지 구분](#36-네-가지-구분)을 보고서에 반영 |
| 부분 충족·확인 불가를 충족으로 합산 | 위험을 낮게 보고 | 판정 값을 따로 집계하고 원래 수준을 별도 항목으로 보존 |

**어디에 쓰이는가**: 웹·API 계층은 ASVS와 병행한다 → [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md). 클라우드의 관리형 모델 서비스는 사업자 계층을 보증 자료로 확인한다 → [Cloud Assurance & Certifications](../../cloud-security/posture-compliance/cloud-assurance-certifications.md). 5G·통신망 운영 AI는 에이전트 행동 통제와 사람 감독 영역을 높은 수준으로 보는 경우가 많다 → [Telecom AI Security](../telecom-ai-security/README.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 적용 범위 판정 질문

| 구성 요소 | 해당 영역을 적용하는 조건 |
|----------|-------------------|
| 외부 모델 API 호출 | 접근 통제·프라이버시·공급망·모델 수명주기(사업자 변경)·모니터링. 모델 내부 요구사항은 사업자 보증 자료로 확인 |
| 자체 학습·미세 조정(Fine-tuning) | 학습 데이터 거버넌스·공급망·모델 수명주기·인프라 |
| 검색(RAG) | 메모리·임베딩·벡터 저장소·접근 통제·입력 검증 |
| 도구 호출·에이전트 | 에이전트 행동 통제·도구 연결 프로토콜·접근 통제·사람 감독 |
| 사용자에게 출력 표시 | 모델 동작·출력 통제 |
| 판별형(Discriminative) ML 서비스 | 적대적 견고성·모델 수명주기·데이터 거버넌스 |

### 5.2 수준 결정 기록 양식

| 항목 | 예 |
|------|----|
| 시스템·구성 요소 | 사내 문서 도우미 — 지식 저장소 |
| 주제 영역 | 접근 통제 |
| 위험 요인 | 인사·재무 문서 포함, 모든 직원이 사용 |
| 선택한 수준 | 높은 수준(기준판 원문의 수준 정의 기준) |
| 근거 | 권한 밖 문서 노출의 영향이 큼, 위협 모델의 해당 위협 |
| 승인자·일시 | 시스템 소유자 |
| 기준판 | AISVS 1.01 |

### 5.3 점검 질문

| 영역 | 질문 |
|------|------|
| 기준판 | 보고서에 기준판이 적혀 있고 개발 중인 판을 기준으로 쓰지 않았는가? |
| 수준 | 적용 수준과 선택 근거가 위험 요인·위협 모델과 연결되어 있고, 요구사항의 원래 수준이 보존되어 있는가? |
| 범위 | 해당 없음과 제외 요구사항에 사유와 승인자가 있는가? |
| 증거 | 판정마다 설정·코드·시험·문서·기록 중 무엇을 봤는지 적혀 있는가? |
| 판정 | 확인 불가에 이유와 대체 증거가 있는가? |
| 대응 | Top 10·ATLAS와의 대응이 일대일이 아닌 위험→장 방향으로 쓰였는가? |
| 병행 | 대응하는 ASVS 검증, 일반 웹·API·클라우드 점검, 위협 모델링이 병행되는가? |
| 해석 | "충족"이 시험한 범위 안의 확인임을 보고서가 밝히는가? |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| OWASP AISVS 1.01 | 검증 요구사항(기준판) |
| OWASP Top 10 for LLM Applications 2026 | 위험 범주와 대응 방향 |
| OWASP ASVS | 웹 애플리케이션 검증 표준(구조 비교) |
| *NIST AI RMF 1.0* | 측정 기능과 위험 관리 |
| *NIST SP 800-53A Rev. 5* | 통제 평가(Control Assessment) 절차(검토·면담·시험) |

## 관련 문서

- 상위: [AI Security Assessment](README.md)
- 이전: [AI Threat Modeling](ai-threat-modeling.md)
- 선행: [AI Security Assessment Fundamentals](ai-security-assessment-fundamentals.md), [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할)
- 점검 항목: [AI Security Checklist](ai-security-checklist.md)
- 일반 보안 개념: [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md), [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP AISVS 1.01 | 검증 요구사항 표준의 역할과 구조(장·요구사항·수준) |
| OWASP Top 10 for LLM Applications 2026, OWASP ASVS | 위험 범주 대응, 구조 비교 |
| *NIST AI RMF 1.0*, *NIST SP 800-53A Rev. 5* | 측정 기능, 통제 평가 방법 |

- 점검 영역 이름, 수준 선택 기준, 점검 항목 변환 단계·예, 판정 값 정의, OWASP 2026과 장의 대응은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이며 AISVS의 공식 분류가 아니다.
