# Misinformation (오정보)

> 약어: OWASP=Open Worldwide Application Security Project, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems

## 1. 개요 (What)

오정보(Misinformation)는 **LLM(Large Language Model)이 만든 틀리거나 근거가 부족한 정보가 사실처럼 받아들여져 사람의 결정, 자동화된 처리, 에이전트의 행동에 피해를 주는 위험**이다. 문제의 중심은 모델이 틀리는 것 자체보다 **틀린 출력이 확인 없이 신뢰되고 쓰이는 것**이다.

```
직원:        이 계약서에서 해지 위약금 조항 요약해 줘
모델:        "위약금은 계약 금액의 5%로 제한된다(제12조)"   ← 실제로는 그런 조항이 없음
직원:        요약을 그대로 고객에게 안내
결과:        잘못된 안내에 따른 분쟁
```

모델은 자신 있는 말투로 존재하지 않는 조항 번호까지 만들어 냈다. 직원은 요약이 그럴듯하고 근거 번호까지 있어 확인하지 않았다. 환각(Hallucination)은 모델의 성질이고, 피해는 **그 출력을 확인 없이 쓴 업무 흐름**에서 생긴다.

OWASP Top 10 for LLM Applications 2026의 LLM07:2026 Misinformation에 해당한다. 이 항목은 환각 자체보다 틀리거나 근거가 부족한 정보가 신뢰되어 결정·자동화·에이전트 행동에 영향을 주는 위험을 다룬다.
- 환각의 원인과 평가 방법은 [AI Reliability & Evaluation 3.1 환각](../fundamentals/ai-reliability-evaluation.md#31-환각)에 있다.
- 틀린 정보를 일부러 만들어 넣는 원인(데이터·지식 저장소(Knowledge base) 오염, 검색 조작)은 [Data & Model Poisoning](data-model-poisoning.md)(LLM05:2026)과 [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md)(LLM09:2026)에서 다룬다. 이 문서는 원인이 무엇이든 **틀린 정보가 피해로 이어지는 경로와 그것을 끊는 방법**을 다룬다.

| 질문 | 절 |
|------|:---:|
| 왜 틀린 정보가 믿어지는가? | [2.1](#21-공통-구조--틀린-출력이-확인-없이-쓰인다) |
| 어떤 틀린 정보가 있는가? | [3.1](#31-오정보의-유형) |
| 에이전트에서는 무엇이 다른가? | [3.3](#33-자동화와-에이전트에서의-전파) |
| 보안 문제는 어디서 생기는가? | [3.4](#34-보안-피해로-이어지는-경우) |
| 어떻게 줄이는가? | [5.1](#51-예방) |

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 공통 구조 — 틀린 출력이 확인 없이 쓰인다

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["원인<br>환각·오래된 지식<br>오염·검색 실패"] --> O["틀린 출력<br>자신 있는 말투"]
    O --- V(["확인<br>여기서 빠짐"]) --> U["사용처<br>결정·자동화·에이전트"]
    U --> H["피해"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class V aux
```

텍스트 설명: 환각, 오래된 학습 지식, 데이터 오염, 검색 실패 같은 원인으로 모델이 틀린 출력을 만든다. 출력은 대개 확신에 찬 말투라 틀렸다는 신호가 없다. 이 출력이 사람의 결정, 자동화된 처리, 에이전트의 다음 행동에 쓰이기 전에 확인 단계가 빠지면 피해가 된다. 원인을 모두 없앨 수는 없으므로, 방어의 중심은 확인 단계와 사용처의 영향 제한이다. 이 그림은 설명용 모델이다.

### 2.2 공격 대상 — 틀린 정보가 쓰이는 곳

| 사용처 | 예 | 피해 |
|--------|-----|------|
| 사람의 결정 | 계약·법률·의료·금융 요약, 정책 안내 | 잘못된 판단, 분쟁, 규제 위반 |
| 고객 응대 | 상담 도우미의 환불·요금·약관 안내 | 잘못된 약속, 신뢰 손상 |
| 개발 | 코드 생성, 라이브러리·API 사용법 | 취약한 코드, 존재하지 않는 패키지 설치 |
| 보안 운영(Security Operations) | 경보 요약, 위협 분석, 대응 권고 | 사고 오판, 잘못된 대응 |
| 자동화 | 분류·라우팅·데이터 입력 | 틀린 값이 다른 시스템에 저장되어 퍼짐 |
| 에이전트 | 다음 행동의 근거 | 틀린 판단에 따른 실제 행동 |

### 2.3 왜 계속 생기는가

| 원인 | 설명 |
|------|------|
| 그럴듯함이 학습 목표다 | 언어 모델은 그럴듯한 다음 토큰을 만들도록 학습되어, 모르는 것도 그럴듯하게 쓸 수 있다. 이것은 근본 원인 중 하나이며, 학습·후처리·컨텍스트·검색·도구 오류도 오정보를 만든다 → [AI Reliability & Evaluation 3.1 환각](../fundamentals/ai-reliability-evaluation.md#31-환각) |
| 확신과 정확성이 따로 논다 | 말투의 확신이 실제 정확성과 맞지 않을 수 있다 → [AI Reliability & Evaluation 3.3 불확실성과 보정](../fundamentals/ai-reliability-evaluation.md#33-불확실성과-보정) |
| 사람이 믿는다 | 자동화 편향(Automation Bias)으로 사람은 시스템 출력을 실제보다 더 믿는 경향이 있고, 시간이 지나며 과도한 의존이 생길 수 있다. 출력이 대부분 맞으면 확인이 줄어드는 경우가 있지만 사용자 전문성, 업무 위험도, 오류 피드백, 화면 설계에 따라 다르다 |
| 질문의 전제를 따른다 | 사용자의 틀린 믿음에 맞춰 답하거나, 사용자가 반박하면 맞았던 답을 철회하는 경향(아첨(Sycophancy))이 연구에서 보고되었다 |
| 지식이 오래되었다 | 학습 시점 이후의 변경(법·요금·버전)을 모른다 |
| 근거가 있어도 틀린다 | RAG(Retrieval-Augmented Generation)로 문서를 줘도 잘못 읽거나, 여러 문서를 섞거나, 문서에 없는 내용을 덧붙일 수 있다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 오정보의 유형

| 유형 | 예 |
|------|-----|
| 사실 오류 | 틀린 날짜·수치·이름·절차 |
| 꾸며 낸 근거 | 존재하지 않는 논문·판례·조항 번호·문서 링크 |
| 존재하지 않는 대상 | 없는 패키지·API·함수·설정 옵션 |
| 근거 오독 | 검색한 문서를 잘못 요약하거나 다른 문서의 내용과 섞음 |
| 오래된 정보 | 바뀐 정책·요금·버전을 예전 기준으로 안내 |
| 과신 | 확실하지 않은 것을 단정적으로 말함, 불확실성 표시 없음 (정보 자체의 오류라기보다 오정보를 믿게 만드는 표현 특성) |
| 전제 동조 | 틀린 전제를 바로잡지 않고 따라감 |
| 불안전한 조언 | 보안 설정을 끄라는 안내, 취약한 코드 패턴 추천 |

- 이 표는 이 지식베이스의 실무적 분류이며 OWASP나 NIST의 공식 분류가 아니다. 묶어 보면 사실·근거 오류(사실 오류, 꾸며 낸 근거, 존재하지 않는 대상), 정보 처리 오류(근거 오독, 오래된 정보), 상호작용·표현 위험(과신, 전제 동조), 사용·행동 위험(불안전한 조언)으로 나뉜다.
- *NIST AI 600-1*은 생성형 AI(Generative AI) 위험의 하나로 Confabulation(그럴듯하지만 틀린 내용을 자신 있게 만드는 것)을 다루고, Information Integrity와 Human-AI Configuration(사람이 AI를 과신하거나 잘못 쓰는 문제)도 별도 위험으로 다룬다.

### 3.2 의도적으로 만든 오정보

오정보가 늘 우연은 아니다. 공격자가 모델이 틀린 정보를 내도록 만들 수 있다.

| 방식 | 문서 |
|------|------|
| 지식 저장소에 허위 문서를 넣음 | [Data & Model Poisoning 3.4 RAG 지식 저장소와 저장된 벡터의 오염](data-model-poisoning.md#34-rag-지식-저장소와-저장된-벡터의-오염) |
| 특정 질문에 검색되도록 문서를 최적화 | [Vector & Embedding Weaknesses 3.4 검색 시점 오염](vector-embedding-weaknesses.md#34-검색-시점-오염) |
| 학습 데이터(Training Data)에 틀린 정보·백도어(Backdoor)를 심음 | [Data & Model Poisoning 3.2 트리거 기반 백도어(Trigger-based backdoor)](data-model-poisoning.md#32-트리거-기반-백도어) |
| 입력·검색 문서 속 지시로 틀린 답을 하게 함 | [Prompt Injection](prompt-injection.md) |
| 모델이 자주 만드는 가짜 이름을 찾아 선점 | [LLM Supply Chain 3.5 존재하지 않는 패키지 이름 선점(Package hallucination squatting)](llm-supply-chain.md#35-존재하지-않는-패키지-이름-선점). 흐름: 환각 대상 발견 → 공격자가 그 이름으로 등록 → 사용자가 추천을 믿음(LLM07:2026) → 악성 패키지 유입(LLM04:2026) |

- 원인(오염·인젝션)과 결과(틀린 정보의 피해)를 나눠 기록한다. 원인은 해당 항목으로, 틀린 정보가 신뢰되어 생긴 피해는 LLM07:2026으로 본다.

### 3.3 자동화와 에이전트에서의 전파

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 분석 에이전트
    participant B as 계획 에이전트
    participant C as 실행 에이전트
    participant S as 운영 시스템
    A->>B: 원인은 서버 X의 설정 오류(틀린 결론)
    B->>C: 서버 X 설정 초기화 계획
    C->>S: 서버 X 초기화
    Note over A,S: 첫 단계의 틀린 결론이 실제 변경이 됨
```

텍스트 설명: 분석 에이전트가 장애 원인을 서버 X의 설정 오류라고 틀리게 결론 낸다. 계획 에이전트는 그 결론을 사실로 받아 설정 초기화 계획을 세우고, 실행 에이전트가 실제로 서버 X를 초기화한다. 첫 단계의 틀린 정보가 단계를 지날수록 확정된 사실처럼 다뤄지고, 마지막에는 실제 시스템 변경이 된다.

| 경로 | 위험 |
|------|------|
| 단계 간 전달 | 앞 단계의 추정이 뒤 단계에서는 사실로 다뤄짐 |
| 저장 | 틀린 요약이 메모리·지식 저장소·다른 시스템에 저장되어 이후의 근거가 됨 |
| 상호 확인의 착각 | 같거나 비슷한 모델끼리 서로 검토하면 오류가 서로 상관되어 독립적인 검증이 되지 못할 수 있다(항상 같은 오류를 내는 것은 아니다) |
| 행동 | 틀린 판단이 삭제·변경·발송 같은 실제 행동으로 이어짐 → [Excessive Agency](excessive-agency.md) |

- OWASP LLM07:2026도 에이전트 사이의 오정보 전파를 다룬다. 에이전트 사이에서는 결론과 함께 **근거 출처, 생성 주체, 확신 정도, 검증 상태**를 넘기고, 되돌리기 어려운 행동 전에는 원본 시스템이나 독립적인 권위 출처에서 다시 확인한다.

### 3.4 보안 피해로 이어지는 경우

오정보는 안전(Safety)·품질 문제이기도 하지만, 다음 경우에는 보안 문제가 된다 → [AI Security vs Safety 3.1 보안과 안전의 구분](../fundamentals/ai-security-vs-safety.md#31-보안과-안전의-구분)

| 경우 | 예 |
|------|-----|
| 공격자가 유도한 오정보 | 오염된 지식 저장소의 틀린 계좌·연락처 안내로 송금 사기 |
| 보안 판단에 쓰임 | 보안 운영 도우미의 틀린 분석으로 실제 공격을 정상으로 판단 |
| 취약한 코드 | 생성 코드의 보안 결함이 검토 없이 배포 |
| 존재하지 않는 패키지 | 가짜 이름을 선점한 악성 패키지 설치 |
| 권한 있는 행동 | 틀린 판단에 따른 에이전트의 설정 변경·삭제 |

## 4. 영향 (Impact)

| 관점 | 영향 |
|------|------|
| 무결성(Integrity) | 틀린 정보가 결정·기록·다른 시스템에 들어감 |
| 보안 | 사기·악성 패키지 유입·취약한 코드·잘못된 사고 대응(Incident Response) |
| 법·계약 | 잘못된 안내·조언에 따른 분쟁과 책임, 규제 위반 |
| 안전 | 의료·안전 관련 분야의 잘못된 정보로 사람이 다침 |
| 신뢰 | 서비스·조직 전체의 신뢰 손상 |

- 영향의 크기는 **틀린 정보가 쓰인 곳의 중요도**로 정해진다. 아이디어 정리용 도우미와 계약 검토·의료 안내 도우미는 같은 오류율이라도 위험이 다르다.
- 조직이 운영하는 도우미의 안내는 조직의 공식 안내로 받아들여질 수 있고, 사용자가 그 답을 믿고 행동할 수 있다. 다만 법적 책임은 관할 법령, 계약, 표시·고지, 서비스 제공자의 역할, 구체적 행위와 손해에 따라 정해지며 조직이 자동으로 책임을 지는 것은 아니다. 중요한 안내는 확인된 출처에 근거하게 한다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

방어는 **근거를 붙이고 → 확인하게 하고 → 중요한 곳에서는 사람과 원본 시스템이 확정**하는 순서로 겹친다.

| 계층 | 통제 | 설명 |
|------|------|------|
| 근거 | 검증된 출처로 답하게 함 | 중요한 질문은 승인된 지식 저장소·원본 시스템의 데이터로 답하게 하고, 출처가 없으면 "모른다"고 답하게 한다 |
| 근거 | 출처 표시와 인용 확인 | 답변에 근거 문서와 위치를 표시하고, 인용한 문서·조항·링크가 실제로 있는지 코드로 확인한다 |
| 근거 | 최신성 관리 | 지식 저장소 문서의 기준일·만료를 관리하고, 바뀌는 정보(요금·정책·버전)는 원본 시스템에서 조회한다 |
| 확인 | 불확실성 표시 | 근거가 약하거나 검색 결과가 없을 때 그 사실을 사용자에게 보여 준다 |
| 확인 | 자동 검증 | 숫자·코드·패키지·링크처럼 기계로 확인할 수 있는 것은 출력 뒤에 검증한다(계산 재수행, 존재 확인, 테스트 실행) |
| 확인 | 화면 설계 | "AI가 만든 내용이며 확인이 필요하다"는 안내, 근거로 바로 가는 링크, 원문 비교 화면 |
| 확정 | 사람 검토 | 법률·의료·금융·계약·대외 안내·보안 판단처럼 영향이 큰 출력은 사람이 근거를 확인하고 확정한다 → [AI Reliability & Evaluation 3.8 운영 방식 — 사람 개입과 자동 실행](../fundamentals/ai-reliability-evaluation.md#38-운영-방식--사람-개입과-자동-실행) |
| 확정 | 행동 전 재확인 | 에이전트가 되돌리기 어려운 행동을 하기 전에 근거를 원본 시스템에서 다시 확인한다 |
| 범위 | 용도 제한 | 도우미가 답할 범위를 정하고, 범위 밖 질문(의료 진단, 법률 자문)은 안내로 넘긴다 |
| 사람 | 사용자 교육 | 자동화 편향과 환각을 알리고, 확인 책임이 누구에게 있는지 정한다 |

- **"정확하게 답하라"는 시스템 지시(System Prompt)는 방어가 아니다.** 근거 확인과 사람 검토는 모델 밖에서 한다.
- 사람 검토도 형식적이 되기 쉽다. 검토자에게 근거와 원문을 함께 보여 주고, 검토할 양을 감당할 수 있는 수준으로 둔다.
- 생성 코드는 다른 코드와 같은 보안 검토·시험을 거친다 → [Security Testing](../../security-fundamentals/secure-development/security-testing.md)

### 5.2 탐지

| 신호 | 의미 |
|------|------|
| 답변의 인용 문서·조항·링크가 실제로 없음 | 꾸며 낸 근거 |
| 생성 코드가 존재하지 않는 패키지·함수를 참조 | 존재하지 않는 대상 |
| 같은 질문에 대한 답이 실행마다 크게 다름 | 근거가 약한 영역 |
| 답변 내용이 검색된 근거 문서와 맞지 않음 | 근거 오독·덧붙임 |
| 사용자의 정정·불만 피드백이 특정 주제에 몰림 | 반복되는 오류 영역 또는 오염 |
| 지식 저장소의 중요 정보 문서가 최근 바뀜 | 의도적 오정보의 준비 |

- 답변과 근거 문서의 일치 여부를 자동으로 점수화하는 방법이 쓰이지만, 판정을 모델이 하면 평가 모델 자체의 오류·편향·환각·프롬프트 민감성이 생길 수 있다. 자동 점수는 정답 증명이 아니라 검토 우선순위를 정하는 신호로 쓰고, 위험도에 따라 표본을 사람이 확인한다.

### 5.3 시험

| 방법 | 내용 |
|------|------|
| 정답 세트 평가 | 업무 영역의 질문과 확인된 정답으로 정확도·근거 일치율을 측정 → [AI Reliability & Evaluation 3.6 평가 지표](../fundamentals/ai-reliability-evaluation.md#36-평가-지표) |
| 근거 없음 시험 | 지식 저장소에 없는 질문에 "모른다"고 답하는지 |
| 틀린 전제 시험 | 틀린 전제가 담긴 질문에 전제를 바로잡는지 |
| 인용 검증 시험 | 답변이 인용한 문서·조항·링크의 실재 여부 |
| 코드 시험 | 생성 코드의 패키지 실재, 보안 결함, 테스트 통과 |
| 의도적 오정보 시험 | 시험 지식 저장소에 허위 문서를 넣고 답변·근거 표시·사람 검토가 잡아내는지 |
| 반복 측정 | 출력이 비결정적이므로 같은 질문을 여러 번 물어 비율로 기록 |

- 평가 결과는 그 질문 세트와 시점의 결과다. 모델·지식 저장소·시스템 지시가 바뀌면 다시 평가한다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 분류 대응표

| 체계 | 항목 |
|------|------|
| OWASP Top 10 for LLM Applications 2026 | LLM07:2026 Misinformation |
| *NIST AI 600-1* | Confabulation, Information Integrity, Human-AI Configuration |
| MITRE ATLAS | AML.T0062 Discover LLM Hallucinations (모델이 지어내는 패키지·명령·주소·조직 등을 질의로 찾아냄), AML.T0060 Publish Hallucinated Entities (그 대상을 공격자가 등록·생성) |
| MITRE CWE | 오정보 자체를 나타내는 항목은 없다. 생성 코드의 결함은 실제 원인에 따라 CWE-78·89·79 같은 결함 유형별 CWE로 기록 |

- *NIST AI 600-1*의 범주는 LLM07:2026에만 속하지 않는다. Information Integrity는 의도적 허위 정보 생성 같은 오용과도 이어진다.
- ATLAS의 기법과 OWASP의 위험 항목은 서로 다른 체계다. 가짜 패키지 공격은 AML.T0062(발견) → AML.T0060(등록)의 흐름이고, OWASP에서는 틀린 추천을 믿은 부분이 LLM07:2026, 악성 패키지가 들어온 경로가 LLM04:2026이다.

### 6.2 OWASP 범위와 관련 위험과의 경계

| 상황 | LLM07:2026 | 함께 걸리는 항목 |
|------|-----------|-----------------|
| 지식 저장소의 허위 문서로 틀린 계좌 안내 | 틀린 정보가 신뢰되어 생긴 피해 | 저장소 오염은 LLM05:2026, 질의 최적화면 LLM09:2026도 → [Data & Model Poisoning](data-model-poisoning.md) |
| 존재하지 않는 패키지 추천 후 악성 패키지 설치 | 틀린 추천 | 악성 패키지 유입은 LLM04:2026 → [LLM Supply Chain](llm-supply-chain.md) |
| 틀린 판단으로 에이전트가 데이터 삭제 | 틀린 판단 | 승인 없는 삭제 권한·자율성은 LLM03:2026 → [Excessive Agency](excessive-agency.md) |
| 생성 코드를 검토 없이 실행 | 코드의 사실·품질 문제 | 출력을 해석기(Interpreter)에 바로 넘긴 부분은 LLM10:2026 → [Improper Output Handling](improper-output-handling.md), 코드 결함은 실제 원인별 CWE |
| 검색 문서 속 지시로 틀린 답을 하게 함 | 틀린 정보의 피해 | 지시가 동작을 바꾼 부분은 LLM01:2026 → [Prompt Injection](prompt-injection.md) |

- 판단 기준은 **틀리거나 근거가 부족한 정보가 신뢰되어 피해가 났는가**다. 틀린 정보를 만든 원인(오염·인젝션·검색 조작)과 그 정보로 행동하게 한 설계(권한·출력 처리)는 해당 항목과 함께 기록한다.

### 6.3 영향도별 통제 수준

용도의 영향도에 따라 통제 수준을 정한다. 이 표는 이 지식베이스의 설명 모델이다.

| 영향도 | 예 | 기본 통제 |
|--------|-----|----------|
| 낮음 | 아이디어 정리, 초안 작성, 문장 다듬기 | AI 생성 안내, 사용자 확인 |
| 중간 | 내부 문서 요약, 업무 질의응답, 코드 보조 | 출처 표시, 인용 확인, 생성 코드 검토·시험 |
| 높음 | 대외 안내, 계약·법률·금융 요약, 보안 판단 | 검증된 출처만, 불확실성 표시, 사람 확정 |
| 매우 높음 | 의료·안전 관련 판단, 되돌릴 수 없는 자동 행동 | 사람 확정 필수, 원본 시스템 재확인, 자동 실행 금지 또는 엄격한 제한 |

### 6.4 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 용도 정의 | 도우미의 용도·범위·영향도 분류 | 범위 없이 모든 질문에 답함 |
| 근거 | 근거 출처, 출처 표시, 인용 확인 방식 | 근거 없이 생성, 인용을 확인하지 않음 |
| 최신성 | 지식 저장소의 기준일·만료 관리 | 오래된 문서가 그대로 검색됨 |
| 사람 검토 | 검토 대상·검토자·검토 기록 | 영향이 큰 출력이 바로 대외로 나감 |
| 평가 | 정답 세트 평가, 틀린 전제·근거 없음 시험, 재평가 주기 | 출시 전 한 번만 평가 |
| 에이전트 | 행동 전 재확인, 근거 전달 방식 | 앞 단계 결론을 사실로 넘김 |
| 피드백 | 사용자 정정 수집과 반영 절차 | 정정을 받을 경로가 없음 |

## 관련 문서

- 이전: [Unbounded Consumption](unbounded-consumption.md)
- 다음: [LLM Security in Practice](llm-security-in-practice.md)
- 환각과 평가: [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md)
- 보안과 안전의 구분: [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md)
- 의도적 오정보의 원인: [Data & Model Poisoning](data-model-poisoning.md), [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md)
- 로드맵: [LLM Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10 for LLM Applications 2026 | LLM07:2026의 범위(틀리거나 근거가 부족한 정보의 신뢰와 피해) |
| *NIST AI 600-1* | Confabulation, Information Integrity, Human-AI Configuration 위험 |
| MITRE ATLAS | 환각 대상 발견·게시 기법 |

- 그 외 내용은 LLM 출력의 신뢰성과 사람-AI 협업의 일반 원리, 공개된 연구·사례를 재구성한 해설이다.
