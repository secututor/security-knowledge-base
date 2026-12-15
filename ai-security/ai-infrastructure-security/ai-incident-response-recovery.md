# AI Incident Response & Recovery

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, ML=Machine Learning, MLOps=Machine Learning Operations, API=Application Programming Interface, RAG=Retrieval-Augmented Generation, RTO=Recovery Time Objective, RPO=Recovery Point Objective, TTP=Tactics, Techniques, and Procedures, NIST=미국 국립표준기술연구소, SP=Special Publication, CSF=Cybersecurity Framework, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, ISO=국제표준화기구, IEC=국제전기기술위원회

AI 시스템에서 사고가 났을 때 **무엇을 사고로 보고, 누구를 부르고, 무엇을 멈추고, 무엇을 보존하고, 어떻게 원인을 찾아 없애고, 어떤 상태로 되돌리는지** 설명하는 문서다. 사고 대응의 일반 원리는 [Incident Response](../../security-fundamentals/security-operations/incident-response.md)에, 클라우드의 격리·증거 수집은 [Cloud Incident Response](../../cloud-security/cloud-security-operations/cloud-incident-response.md)와 [Cloud Forensics](../../cloud-security/cloud-security-operations/cloud-forensics.md)에, 업무 연속성은 [Business Continuity](../../security-fundamentals/business-continuity/README.md)에 있다. 위협별 대응 방안은 [LLM Security](../llm-security/README.md)와 [ML Security](../ml-security/README.md)의 각 문서에 있다. 이 문서는 그 위에서 **AI 사고의 분류, 에스컬레이션, AI 고유의 격리 조치(Containment), 모델·데이터 상태의 보존, 근절과 재도입 시험, 복구·연속성, 사후 검토(Post-Incident Review), 폐기**를 이어 준다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

AI 사고 대응은 일반 사고 대응의 절차를 그대로 쓰되, **대상이 코드와 서버만이 아니라 모델·데이터·프롬프트·검색 색인·에이전트 구성**이라는 점이 다르다. 서버를 다시 설치해도 오염된 데이터로 학습한 모델이 그대로 배포되면 사고는 끝나지 않는다. 반대로 모델을 섣불리 지우면 원인을 밝힐 증거가 사라진다.

비유하면 **식품 공장의 오염 사고**다. 기계를 멈추고(격리), 문제 제품을 회수하고(롤백), 원재료와 생산 기록을 보관하고(증거 보존(Evidence Preservation)), 어느 원료 묶음에서 시작됐는지 추적하고(원인 분석), 오염된 원료와 그 원료로 만든 모든 제품을 폐기하고(근절), 검사를 다시 통과한 뒤에야 생산을 재개한다(재도입 시험). 원료 묶음 번호를 기록해 두지 않았으면 무엇을 회수할지 알 수 없다.

| 질문 | 절 |
|------|:---:|
| AI 사고는 무엇이 다른가? | [2.1](#21-ai-사고에서-달라지는-점) |
| 대응은 어떤 흐름인가? | [2.2](#22-대응-흐름) |
| 무엇을 미리 준비하는가? | [3.1](#31-준비-역할출시-기준절차서훈련) |
| 사고를 어떻게 분류하는가? | [3.2](#32-사고-분류) |
| 누구를 부르는가? | [3.3](#33-에스컬레이션) |
| 무엇을 멈추는가? | [3.4](#34-격리-조치) |
| 무엇을 보존하는가? | [3.5](#35-조사-자료의-보존) |
| 원인은 어떻게 찾고 없애는가? | [3.6](#36-조사와-근절) |
| 어떻게 되돌리고 계속 운영하는가? | [3.7](#37-복구와-업무-연속성) |
| 사고 뒤에는? | [3.8](#38-사후-검토) |
| 모델을 퇴역시킬 때는? | [3.9](#39-폐기와-퇴역) |

## 2. 배경 / 원리 (Why & How)

### 2.1 AI 사고에서 달라지는 점

아래는 일반 IT 사고와 비교한 **경향**이다. 모든 AI 사고가 같은 정도로 해당하지는 않는다.

| 달라지는 점 | 설명 | 대응에서의 의미 |
|------------|------|---------------|
| 대상이 여러 종류 | 모델 가중치(Weight)·데이터셋·프롬프트·검색 색인·도구 구성·가드레일(Guardrail)이 각각 사고의 원인이 될 수 있음 | 격리·복구 대상 목록이 서버보다 넓음 |
| 원인이 늦게 드러남 | 오염된 데이터나 백도어(Backdoor)는 학습 후 오랫동안 드러나지 않을 수 있음 | 영향 범위가 여러 모델 버전에 걸칠 수 있음 |
| 공격과 오작동의 구분이 어려움 | 이상 출력이 공격인지 모델 한계인지 바로 알기 어려움 | 분류 단계에서 가설을 여럿 두고 증거로 좁힘 |
| 재현이 어려움 | 확률적 출력, 외부 모델 변경, 사라진 세션 맥락 | 당시 구성·입력·버전을 남겨야 재현 가능 |
| 관계 부서가 많음 | 보안·MLOps·데이터 과학·법무·개인정보·사업 담당 | 에스컬레이션 경로를 미리 정함 |
| 되돌리기가 단순하지 않음 | 이전 모델이 깨끗하다는 보장이 없고, 부속 구성(토크나이저·프롬프트·색인)과 호환되어야 함 | 깨끗한 복구 지점의 기준과 시험 |

### 2.2 대응 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["준비<br>역할·절차서"] --> B["탐지·분류<br>AI 사고 유형"]
    B --> C["격리<br>롤백·중지"]
    C --> D["보존<br>모델·데이터 상태"]
    D --> E["조사·근절<br>원인 제거"]
    E --> F["재도입 시험"]
    F --> G["복구<br>단계적 재개"]
    G --> H["사후 검토"]
    H --> A
```

텍스트 설명: 준비 단계에서 역할과 절차서를 정해 두고, 탐지된 사건을 AI 사고 유형으로 분류한다. 피해 확산을 막기 위해 롤백·중지 같은 격리 조치를 하고, 모델·데이터·구성의 상태를 보존한다. 조사로 원인을 찾아 제거한 뒤 재도입 전 시험을 통과하면 단계적으로 복구하고, 사후 검토 결과를 다시 준비 단계에 반영한다. 이 그림은 이 지식베이스의 **개념 모델**이며 표준의 고정 단계가 아니다. 실제로는 격리와 보존을 동시에 하거나, 조사 중 새 영향 범위가 발견되면 격리로 되돌아간다.

- *NIST SP 800-61 Rev. 3*는 사고 대응을 CSF 2.0 기능에 맞춘 조직 위험 관리(Risk Management) 활동으로 정리한다. 위 흐름은 그 안에서 AI 대응 활동을 이해하기 위한 순서다 → [Incident Response 2.2 사고 대응의 흐름](../../security-fundamentals/security-operations/incident-response.md#22-사고-대응의-흐름).
- **격리와 증거 보존은 충돌할 수 있다.** 피해가 진행 중이면 추가 피해를 막는 격리를 우선하되, 가능하면 격리 전에 휘발성 증거(Volatile Evidence)를 빠르게 확보하거나 격리와 병행한다. 모델 교체 전 현재 모델·구성·버전 보존, 세션 종료 전 실행 기록 확보처럼 조치 순서와 책임을 절차서에 정해 둔다. 표준이 모든 사고에 하나의 순서를 정하지는 않는다 → [Cloud Incident Response 3.3 격리와 증거 보존의 병행](../../cloud-security/cloud-security-operations/cloud-incident-response.md#33-격리와-증거-보존의-병행).

## 3. 상세 (Details)

### 3.1 준비: 역할·출시 기준·절차서·훈련

**역할**

| 역할 | 사고 때 하는 일 |
|------|---------------|
| 사고 지휘자(Incident Commander) | 선언·우선순위·의사결정 조정 |
| 모델 소유자 | 모델의 용도·한계·버전 이력을 알고 롤백·중지 결정에 참여 |
| 데이터 소유자(Data Owner) | 데이터셋 출처·계보·이용 조건을 알고 오염·유출 범위 판단 |
| MLOps·플랫폼 운영자 | 롤백·파이프라인 중지·배포 차단 실행 |
| 보안 운영(Security Operations) | 탐지·분석·증거 수집 |
| 데이터 과학 | 모델 행동 분석, 재학습·평가 |
| 법무·개인정보·대외 소통 | 통지 의무 판단, 외부 소통 |

- 역할과 책임의 일반 구조는 [AI Governance Fundamentals 3.3 조직 역할과 책임](../ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임)에, 중지 권한의 배정은 [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](../ai-governance/human-oversight-accountability-audit.md#33-개입승인중지-권한)에 있다.
- 위 역할은 조직별 책임 배분의 예이며 표준이 정한 고정 목록이 아니다. 외부 공급자·클라우드 사업자의 사고 대응 창구도 포함한다. 사고 지휘자는 대응을 조정하고, 서비스 중단·복구 같은 고영향 결정은 사전에 지정한 경영진이나 서비스 책임자가 승인한다.
- 한 사람이 여러 역할을 맡는 조직이 많다. 그때도 **누가 서비스 중단을 승인하는가**와 긴급 상황의 선조치 권한·사후 승인 절차는 사고 전에 정해 둔다.

**출시 기준과 운영 한계**

| 기준 | 내용 |
|------|------|
| 사람 개입(HITL:Human-in-the-Loop) 기준 | 사람이 출력을 무시·번복·중지할 수 있는 지점과 그 기준을 출시 전에 정함 |
| 거부율(Refusal Rate)·오류율 한계 | 정상 범위를 정하고, 벗어나면 경보·자동 축소·사람 검토로 넘김 |
| 롤백 조건 | 어떤 지표·사건이면 이전 버전으로 되돌리는지 |
| 중지 조건 | 어떤 상황이면 기능·서비스를 멈추는지(예: 민감 정보 노출 확인, 고위험 도구의 승인 없는 실행) |

- 위 기준은 출시 시점에 정하고 승인 기록에 남긴다 → [MLOps & LLMOps Pipeline Security 5.1 승인 시점 구성 기록 항목 예](mlops-llmops-pipeline-security.md#51-승인-시점-구성-기록-항목-예). 기준값 자체는 사용 사례·위험 등급마다 다르며 표준이 정한 공통 값은 없다.

**절차서와 훈련**

| 시나리오 예 | 절차서에 담을 것 |
|-----------|----------------|
| 학습 데이터(Training Data) 오염 의심 | 영향 데이터셋·모델 식별, 재학습 파이프라인 중지, 이전 버전 평가 |
| 모델 파일 변조 의심 | 해시·서명 확인, 서빙 차단, 저장소 접근 기록 조사 |
| 검색 저장소 오염(Retrieval Store Poisoning) | 원천 차단, 색인 버전 되돌리기, 오염 문서 식별 |
| 프롬프트 인젝션(Prompt Injection)으로 도구 오용 | 해당 도구 연결 해제, 위임 토큰 폐기, 실행된 행위 확인 |
| 민감 정보 노출 | 노출 경로 차단, 로그·응답 범위 파악, 통지 판단 |
| 외부 모델 API 키 유출 | 키 폐기·재발급, 사용 기록 확인, 비용 확인 |
| 가중치 유출 의심 | 접근·송신 기록 확보, 자격 증명(Credential) 회수, 법무 연락 |

- 절차서는 실행 단계가 구체적인 런북(Runbook)과 판단 기준 중심의 플레이북(Playbook)으로 나눠 두는 경우가 많다. 도상 훈련(Tabletop Exercise)으로 "누가 무엇을 결정하는가"를 점검하고, 롤백·중지는 실제로 실행해 보는 시험을 따로 한다 → [Incident Response 3.1 준비](../../security-fundamentals/security-operations/incident-response.md#31-준비).

### 3.2 사고 분류

| 분류 예 | 주로 영향받는 것 | 위협 문서 |
|--------|---------------|---------|
| 프롬프트 인젝션(Prompt Injection)·탈옥(Jailbreak) | 출력, 도구 실행 | [Prompt Injection](../llm-security/prompt-injection.md) |
| 과도한 권한 사용 | 도구·하위 시스템 | [Excessive Agency](../llm-security/excessive-agency.md) |
| 민감 정보 노출 | 기밀성(Confidentiality), 개인정보 | [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md) |
| 데이터·모델 오염 | 무결성(Integrity), 모델 행동 | [Data & Model Poisoning](../llm-security/data-model-poisoning.md), [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md) |
| 검색 저장소 오염·권한 우회 | 응답 근거, 데이터 경계 | [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 공급망 변조 | 모델·패키지·도구 | [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 모델 탈취(Model Theft)·추출 | 지식재산, 가중치 | [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md) |
| 자원 소진(Resource Exhaustion)·비용 폭증 | 가용성(Availability), 비용 | [Unbounded Consumption](../llm-security/unbounded-consumption.md) |
| 인프라 침해 | 서버·클러스터·자격 증명 | [Incident Response](../../security-fundamentals/security-operations/incident-response.md) |
| 모델 오작동·성능 저하(공격 아님) | 신뢰성 | [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |

- 이 분류는 이 지식베이스의 설명용 정리이며 표준이 정한 사고 분류가 아니다. 한 사고가 여러 분류에 걸치는 경우가 많다(예: 인젝션 → 도구 오용 → 민감 정보 노출). 분류는 대응 담당과 절차서를 고르는 데 쓰고, 조직의 분류 정책에 따라 주 분류와 보조 분류를 함께 기록하며 영향도는 별도 속성으로 남긴다(표준이 정한 공통 규칙이 아님).
- **공격이 아닌 오작동도 사고로 다룰 수 있다.** 오작동·성능 저하가 사용자 피해, 서비스 중단, 개인정보 침해, 규제 영향을 낳으면 조직의 사고 관리 체계에 포함해 처리할 수 있다. 공격 여부와 원인은 따로 분류하고 조사 결과에 따라 바꾼다. *NIST AI 100-2 E2025*의 공격 분류는 적대적 공격을 다루며 비적대적 결함은 그 범위 밖이므로, 이 분류 체계와 섞지 않는다.
- 심각도는 노출된 데이터 민감도, 영향 사용자 수, 실행된 행위의 되돌릴 수 있는지, 진행 중인지로 정한다 → [Incident Response 3.2 사고 선언과 지휘](../../security-fundamentals/security-operations/incident-response.md#32-사고-선언과-지휘).

### 3.3 에스컬레이션

| 상황 | 함께 부를 담당 |
|------|-------------|
| 모델 행동 이상, 롤백 판단 | 모델 소유자, MLOps, 데이터 과학 |
| 데이터 오염·출처 문제 | 데이터 소유자, MLOps |
| 개인정보·기밀 노출 | 개인정보 담당, 법무 |
| 외부 공급자 구성요소 관련 | 공급자 관리 담당, 공급자 연락 창구 → [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md) |
| 규제 대상 시스템 | 준법 담당(보고 의무 판단) |
| 대외 영향 | 대외 소통 담당, 경영진 |

- 외부 모델 API나 관리형 플랫폼을 쓰면 일부 조사·조치는 공급자만 할 수 있다. 사고 통지 경로, 공급자가 제공하는 기록의 범위, 공동 대응 방식은 계약과 서비스 조건에 따르므로 사고 전에 확인한다.
- 법적 통지·보고 의무의 유무와 기한은 관할·적용 대상·사고 유형에 따라 다르다. 의무 판단은 법무·준법 담당이 하고, 기술 팀은 판단에 필요한 사실(무엇이, 누구의, 언제부터)을 제공한다 → [AI Regulation Landscape](../ai-governance/ai-regulation-landscape.md).

### 3.4 격리 조치

| 조치 | 막는 것 | 부작용·한계 |
|------|--------|-----------|
| 모델 롤백 | 문제 버전의 계속 사용 | 이전 버전도 영향받았을 수 있음, 부속 구성과의 호환성 필요 → [Model Serving & Inference Security 3.8 변경과 롤아웃](model-serving-inference-security.md#38-변경과-롤아웃) |
| 엔드포인트 격리·차단 | 외부 요청 유입 | 정상 사용자도 중단, 내부 서비스 신원(Service Identity)·다른 API 경로로는 계속 호출될 수 있어 게이트웨이·내부 경로도 확인 |
| 요청 제한 강화 | 남용·추출·비용 폭증 | 공격자가 분산하면 우회, 정상 사용 저하 |
| 기능 축소 | 위험한 기능(도구·검색·파일 처리)만 끔 | 기능을 끌 수 있게 설계되어 있어야 함 |
| 도구 연결 해제·권한 회수 | 에이전트의 추가 실행 | 진행 중이던 작업의 상태 정리 필요, 이미 발급된 토큰·별도 세션이 남을 수 있어 자격 증명 폐기와 함께 검토 |
| 에이전트 종료 | 실행 중인 에이전트 세션 | 세션 상태가 휘발성이거나 종료 시 자동 삭제되는 구현에서는 먼저 확보하지 않으면 조사 자료가 사라질 수 있음 |
| 위임 토큰·자격 증명 폐기 | 탈취된 권한의 재사용 | 이미 실행된 행위(예: 외부 API로 처리된 송금·발송)는 자동으로 취소되지 않음 → [AI Workload Identity & Access 3.8 신원 수명주기와 감사](ai-workload-identity-access.md#38-신원-수명주기와-감사) |
| 파이프라인 중지 | 오염 데이터의 추가 학습·자동 승급 | 정상 재학습·배포도 멈춤 |
| 검색 원천 차단·색인 되돌리기 | 오염 문서의 추가 노출 | 최신 문서가 빠짐, 원천 문서를 지워도 기존 색인에서 자동으로 빠지지 않을 수 있음 |
| 회로 차단기(Circuit Breaker)·킬 스위치(Kill Switch) | 미리 정한 조건에서 기능·서비스를 자동 또는 수동으로 중단 | 오탐(False Positive)으로 정상 업무가 멈출 수 있어 되돌리는 방법과 승인 절차 필요 |

- **멈출 수 있게 설계해야 멈출 수 있다.** 모델 버전 전환, 기능별 끄기, 도구별 연결 해제, 파이프라인 중지는 모든 플랫폼이 기본 제공하는 기능이 아니라 조직이 미리 만들고 시험해 두어야 하는 능력이다.
- 회로 차단기는 오류·지연·비정상 지표가 미리 정한 기준을 넘으면 요청을 자동으로 차단하거나 제한하는 장애 격리 패턴이고, 킬 스위치는 특정 기능·서비스의 실행을 긴급히 중단하는 수단을 가리키는 경우가 많다. 두 용어를 구분하는 표준 공통 정의는 없으며 범위는 조직·제품·아키텍처마다 다르므로 조직 정책에서 뜻을 정한다. AI 킬 스위치는 에이전트 실행뿐 아니라 외부 도구 호출(Tool Calling)과 이미 발급된 위임 자격 증명까지 막을 수 있는지 시험한다.
- 격리 수단의 일반 원리와 부작용은 [Incident Response 3.4 격리](../../security-fundamentals/security-operations/incident-response.md#34-격리)와 [Cloud Incident Response 3.2 격리 수단과 부작용](../../cloud-security/cloud-security-operations/cloud-incident-response.md#32-격리-수단과-부작용)에 있다.

### 3.5 조사 자료의 보존

| 자료 | 보존할 것 | 주의 |
|------|---------|------|
| 모델 | 사고 당시 운영 버전의 가중치·해시·서명, 이전 버전 | 롤백 전에 현재 버전을 보존 |
| 구성 | 프롬프트·시스템 지시·도구 구성·가드레일·서빙 설정의 당시 버전 | 수정 전에 스냅숏 |
| 데이터셋 | 학습·평가·미세 조정(Fine-tuning) 데이터셋의 당시 버전 | 오염 의심 데이터도 삭제 전에 격리 보관 |
| 검색 색인 | 색인 스냅숏, 원천 문서 목록 | 되돌리기 전에 현재 상태 보존 |
| 실행 기록 | 요청·응답·도구 호출(Tool Calling)·에이전트 단계·승인 기록 | 보존 기간(Retention Period)이 짧은 기록부터 확보 |
| 파이프라인 기록 | 학습·평가·승급·배포 실행 기록 | 실행 환경이 사라지기 전에 |
| 인프라 증거 | 디스크·메모리·클라우드 관리 기록 | 일반 포렌식 절차 → [Cloud Forensics 3.2 수집 방법과 증거 유형별 한계](../../cloud-security/cloud-security-operations/cloud-forensics.md#32-수집-방법과-증거-유형별-한계) |

- 보존한 자료는 해시를 기록하고 관리 연속성(Chain of Custody)을 남긴다 → [Incident Response 3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존).
- 보존 자료에는 민감 정보와 악성 아티팩트(백도어가 든 모델, 오염 데이터)가 함께 있다. 조사 전용 저장소에 접근 통제(Access Control)와 암호화를 적용하고, 악성 아티팩트가 다시 배포 경로로 들어가지 않게 분리한다.
- 사고 시점에 남길 수 있는 것은 **사고 전에 기록하도록 설정한 것**뿐이다. 모델·구성 버전과 실행 기록의 수집 설계는 [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md)에 있다.

### 3.6 조사와 근절

**조사**

| 활동 | 내용 |
|------|------|
| 공격 경로 재구성 | 입력·검색 문서·도구 결과·데이터 원천 중 어디서 들어와 무엇까지 이어졌는지 시간순으로 재구성 |
| 영향 범위 | 계보로 오염 데이터가 쓰인 데이터셋 버전과 모델, 그 모델을 쓰는 서비스·사용자를 찾음 → [MLOps & LLMOps Pipeline Security 3.2](mlops-llmops-pipeline-security.md#32-데이터-수집변환의-무결성과-계보) |
| 근본 원인 분석(Root Cause Analysis) | 공격 기법에 그치지 않고, 그것을 가능하게 한 기술적·조직적 원인과 통제 공백(승인 없는 원천, 넓은 권한, 검증 누락)을 함께 찾음 |
| 타임라인 | 확인된 사실, 분석상 추정, 미확인 사항을 구분해 기록 |
| 행위자 판단 | 내부 오류·내부자·외부 공격자 가능성을 증거로 좁힘 |

- 간접 프롬프트 인젝션(Indirect Prompt Injection)처럼 **신뢰할 수 없는 도구 결과·문서**가 출발점인 사고는 원래 지시를 넣은 원천(웹 페이지·메일·문서)을 찾아야 재발을 막을 수 있다 → [Prompt Injection 3.2 간접 프롬프트 인젝션](../llm-security/prompt-injection.md#32-간접-프롬프트-인젝션).
- **행위자 귀속(Attribution)은 조심스럽게 한다.** 기록에 남은 신원·주소·도구 흔적은 위장·탈취될 수 있다. 귀속 결론은 확신 수준과 근거를 함께 적고, 대응 결정은 귀속이 확정되지 않아도 내릴 수 있게 한다.
- 공격 기법은 MITRE ATLAS 같은 분류로 정리하면 탐지 규칙(Detection Rule)과 사후 검토에 쓰기 쉽다. 분류는 정리 도구이며 사고의 원인을 대신하지 않는다.

**근절**

| 원인 | 근절 방법 예 |
|------|-----------|
| 오염된 학습 데이터 | 오염 데이터 제거·정제, 원천 차단, 영향 모델 재학습 또는 오염 전 버전으로 교체 |
| 백도어가 든 모델 | 출처가 확인된 버전으로 교체, 재학습, 반입 경로 차단 |
| 오염된 검색 색인 | 오염 문서 제거, 원천 승인 재검토, 재색인 |
| 소프트웨어 취약점(Vulnerability) | 패치·구성 변경 → [AI Telemetry, Detection & Posture 3.8 취약점과 패치 관리](ai-telemetry-detection-posture.md#38-취약점과-패치-관리) |
| 과도한 권한 | 도구 권한 축소, 위임 범위 재설계 |
| 탈취된 자격 증명 | 폐기·재발급, 공격자가 만든 다른 자격 증명·신뢰 관계(Trust Relationship) 확인 |
| 공격자의 지속성 장치(Persistence Mechanism) | 추가된 신원·키·예약 작업(Scheduled Task)·변경된 구성 제거 |

- 근절 전에 찾은 지표·기법으로 **다른 모델·데이터셋·환경도 다시 검색**한다. 같은 원천에서 받은 다른 데이터셋이나 같은 반입 경로로 들어온 다른 모델이 영향받았을 수 있다 → [Incident Response 3.5 근절](../../security-fundamentals/security-operations/incident-response.md#35-근절).
- 재학습·정제 후에도 오염의 모든 영향이 제거되었다고 단정하기 어렵다(확산 범위를 모르거나, 중복·파생 데이터가 있거나, 백도어가 시험에 드러나지 않을 수 있다). 제거 효과는 확인 가능한 데이터 범위와 시험 시나리오에 한정해 판단하고 잔여 위험(Residual Risk)을 기록한다 → [Data & Model Poisoning 5.3 시험과 대응](../llm-security/data-model-poisoning.md#53-시험과-대응).

**재도입 전 시험**

| 시험 | 확인할 것 |
|------|---------|
| 회귀 평가(Regression Evaluation) | 기준 평가 세트에서 성능·안전 지표가 출시 기준을 만족하는가 |
| 사고 재현 시험 | 사고를 일으킨 입력·경로가 더 이상 같은 결과를 내지 않는가 |
| 보안 시험 | 같은 계열의 변형 공격에 견디는가 → [AI Security Testing](../ai-security-assessment/ai-security-testing.md) |
| 구성 확인 | 모델·프롬프트·도구·가드레일 버전이 승인된 구성과 같은가 |
| 권한 확인 | 회수·축소한 권한이 복구 과정에서 되살아나지 않았는가 |

- 시험 통과는 **시험한 조건에서의 결과**다. 재도입 승인자는 시험 범위와 남은 위험을 확인하고 승인한다.

### 3.7 복구와 업무 연속성

**복구 전략**(Recovery Strategy)

| 전략 | 내용 | 주의 |
|------|------|------|
| 신뢰할 수 있는 모델 롤백 | 오염·변조 전으로 확인된 버전으로 되돌림 | "이전 버전"이 아니라 "깨끗하다고 확인된 버전"을 기준으로(해시만이 아니라 출처·서명·배포 이력·데이터 계보(Data Lineage)를 함께 확인) |
| 깨끗한 체크포인트 복원 | 오염 시점 이전의 학습 체크포인트에서 재개 | 체크포인트 무결성(해시·서명)과 오염 시점 판단(백업 날짜가 이전이라는 이유만으로 신뢰하지 않음) |
| 검색 저장소 복구 | 오염 전 색인 스냅숏 복원 또는 검증된 원천으로 재색인 | 복원 후 누락된 정상 문서 반영, 색인과 함께 문서 권한 메타데이터도 검증 |
| 구성 복원 | 승인된 프롬프트·도구·가드레일 버전으로 되돌림 | 코드화된 구성에서 재배포, 현재 모델과의 호환성 확인 |
| 외부 모델 대체 | 다른 모델·공급자로 전환 | 사전에 대체 경로와 평가가 있어야 함, 데이터 전송·국외 이전·보존 조건과 보안 통제(Security Control)의 차이 확인 |
| 기능 축소 운영 | AI 기능을 끄고 기존 절차나 사람 처리로 운영 | 업무가 수동 처리로 견딜 수 있는지 미리 확인 |

- 복구 목표 시간(RTO:Recovery Time Objective)과 목표 시점(RPO:Recovery Point Objective)을 AI 자산에도 정한다. 대형 모델의 재배포·재학습은 시간이 오래 걸릴 수 있어 목표와 실제 소요 시간을 시험으로 확인한다 → [Resilience & Recovery 2.3 목표 시간과 목표 시점](../../security-fundamentals/security-architecture/resilience-recovery.md#23-목표-시간과-목표-시점).
- 복구는 **단계적으로** 한다. 일부 사용자·기능부터 재개하고 지표를 확인한 뒤 넓힌다.
- 복구용 백업·체크포인트·이전 버전이 운영과 같은 권한으로 접근되면 침해 때 함께 손상될 수 있다 → [Model & Data Asset Protection 3.7 백업·복구와 삭제](model-data-asset-protection.md#37-백업복구와-삭제).

**업무 연속성과 의존성**

| 의존성 | 확인할 것 |
|--------|---------|
| 외부 모델 API | 장애·중단·정책 변경 때 대체 경로 |
| 가속기 자원 | 확보 지연·지역 장애 때 처리 용량 |
| 데이터 원천·검색 저장소 | 원천 중단 때 응답 품질과 대체 |
| 도구·하위 시스템 | 도구 장애 때 에이전트의 동작(중단·대기·축소) |
| 핵심 인력 | 모델·파이프라인을 아는 사람의 부재 |

- AI 기능을 쓰는 업무의 영향 분석과 연속성 계획은 [Business Continuity in Practice 3.4 AI](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#34-ai)와 [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md)에 있다.

### 3.8 사후 검토

| 항목 | 내용 |
|------|------|
| 사실 정리 | 타임라인, 영향, 조치, 남은 위험 |
| 원인과 통제 공백 | 어떤 통제가 없었거나 작동하지 않았는가 |
| 탐지 | 더 일찍 알 수 있었는가, 어떤 신호가 있었는가 |
| 대응 | 격리·복구 능력이 계획대로 작동했는가, 걸린 시간 |
| 개선 조치 | 담당자·기한이 있는 조치 목록 |
| 공격 기법 기록 | 확인된 전술·기법·절차(TTP)를 조직의 기록부와 탐지 규칙에 반영 |

- 사후 검토는 책임자 찾기가 아니라 **구조를 고치는 일**이다. 개선 조치는 위험 처리(Risk Treatment) 대상으로 등록해 추적한다.
- 결과는 출시 기준·절차서·탐지 규칙·훈련 시나리오로 돌아간다 → [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [AI Governance in Practice](../ai-governance/ai-governance-in-practice.md).

### 3.9 폐기와 퇴역

모델을 퇴역시키거나 사고로 폐기할 때는 **운영에서 빼는 것과 흔적을 정리하는 것**을 함께 한다.

| 단계 | 할 일 |
|------|------|
| 운영 중지 | 서빙 참조 제거, 엔드포인트 종료, 모델 저장소(Model Registry)에서 사용 중지 상태로 표시 |
| 의존성 정리 | 그 모델을 쓰는 서비스·에이전트·파이프라인의 전환 |
| 신원·권한 정리 | 모델 서버·도구의 신원·키·위임 회수 |
| 사본 정리 | 복제본·캐시·백업·엣지 배포본의 위치 확인과 삭제 또는 보존 결정 |
| 파생물 정리 | 그 모델의 출력으로 만든 데이터·색인의 처리 |
| 매체 삭제 | 저장 매체의 삭제 방법 결정 → [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md) |
| 기록 | 폐기 사유·범위·보존 예외·완료 확인 |

- **사고 증거나 법적 보존(Legal Hold) 대상은 폐기 전에 분리 보존한다.** 폐기와 보존 의무가 충돌하면 보존 근거·기간·접근 제한을 정한다.
- 원본 데이터를 삭제해도 모델에 학습된 영향이 자동으로 사라지지 않는다. 특정 데이터가 모델에 미친 영향을 줄이거나 없애려면 머신 언러닝(Machine Unlearning), 정제된 데이터로 재학습, 모델 교체 등을 고려하며, 효과와 검증 수준이 각각 다르고 완전한 제거 여부는 따로 확인해야 한다 → [MLOps & LLMOps Pipeline Security 3.9 삭제 요구와 파이프라인](mlops-llmops-pipeline-security.md#39-삭제-요구와-파이프라인), [ML Security in Practice 3.3 머신 언러닝](../ml-security/ml-security-in-practice.md#33-머신-언러닝).

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 누가 AI 서비스 중단을 승인하는지 정하지 않음 | 사고 중 결정이 늦어져 피해가 커질 수 있음 | 중지 권한 사전 배정, 출시 기준에 중지 조건 |
| 롤백·기능 끄기를 만들어 두지 않음 | 서비스 전체를 내리거나 문제 모델을 계속 운영하게 될 수 있음 | 버전 전환·기능별 끄기·도구 해제 설계와 시험 |
| "이전 버전"으로 롤백하고 깨끗한지 확인하지 않음 | 오염이 이전 버전에도 있었다면 사고가 이어짐 | 계보로 오염 시점 판단, 깨끗한 버전 기준 |
| 롤백·삭제 전에 현재 상태를 보존하지 않음 | 원인 분석 증거가 사라짐 | 보존 후 격리 순서를 절차서에 |
| 에이전트를 종료하면서 세션의 실행 기록을 확보하지 않음 | 무엇이 실행됐는지 알 수 없음 | 종료 전 기록 확보, 실행 행위 목록 작성 |
| 보존한 악성 모델·데이터를 일반 저장소에 둠 | 다시 배포 경로로 들어갈 수 있음 | 조사 전용 저장소, 배포 경로와 분리 |
| 근절을 한 모델에만 적용 | 같은 원천·경로의 다른 모델·데이터셋이 남음 | 지표로 전체 재검색 |
| 재도입 시험 없이 복구 | 같은 공격이나 회귀가 다시 생길 수 있음 | 회귀·재현·보안 시험과 승인 |
| 외부 공급자 연락 경로를 모름 | 공급자만 할 수 있는 조치가 늦어짐 | 계약상 통지·협조 경로 사전 확인 |
| 귀속을 서둘러 단정 | 잘못된 대응·대외 발표 | 확신 수준과 근거 명시 |
| 퇴역 모델의 사본·키를 정리하지 않음 | 방치된 사본·자격 증명이 유출 경로가 됨 | 사본·신원·파생물까지 폐기 범위에 포함 |
| 사후 검토를 하고 개선을 추적하지 않음 | 같은 사고가 반복될 수 있음 | 담당자·기한 있는 개선 조치, 탐지 규칙 반영 |

**어디에 쓰이는가**

- AI 서비스 운영 조직: 절차서·출시 기준·격리 능력의 준비.
- 외부 모델·관리형 플랫폼 사용 조직: 공급자와의 공동 대응 경로 → [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md).
- 규제 대상 AI: 사고 기록과 보고 판단의 근거 → [AI Regulation Landscape](../ai-governance/ai-regulation-landscape.md).
- 점검·감사: 훈련 기록, 롤백 시험, 사후 검토가 점검 증거 → [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 분류별 첫 조치 예(설명용)

| 분류 | 첫 격리 | 먼저 보존할 것 | 근절의 중심 |
|------|--------|-------------|-----------|
| 프롬프트 인젝션으로 도구 오용 | 해당 도구 연결 해제, 위임 토큰 폐기 | 세션·도구 호출 기록, 원천 문서 | 도구 권한·실행 전 확인 재설계 |
| 민감 정보 노출 | 해당 기능 축소, 응답 차단 규칙 | 응답·로그·노출 범위 | 데이터 접근 범위·출력 통제 |
| 데이터 오염 | 재학습 파이프라인 중지 | 데이터셋·모델 버전, 원천 기록 | 원천 승인·데이터 검사·재학습 |
| 모델 파일 변조 | 서빙 차단, 확인된 버전으로 교체 | 변조 의심 파일, 저장소 접근 기록 | 저장소 권한·서명 검증 지점 |
| 검색 저장소 오염 | 원천 차단, 색인 되돌리기 | 색인 스냅숏, 원천 목록 | 원천 승인·재색인 통제 |
| 가중치 유출 | 자격 증명 회수, 송신 차단 | 접근·송신 기록 | 접근 범위·반출 통제 |
| 외부 API 키 유출 | 키 폐기·재발급 | 사용 기록·비용 | 키 보관·게이트웨이 구성 |

- 위 표는 이 지식베이스의 예시이며 실제 순서는 사고의 진행 상황과 영향에 따라 정한다.

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 준비 | 모델 소유자·데이터 소유자·MLOps·법무를 포함한 역할과 중지 승인자가 정해져 있는가? |
| 출시 기준 | 사람 개입 기준, 거부율·오류율 한계, 롤백·중지 조건이 출시 승인 기록에 있는가? |
| 절차서 | 데이터 오염·모델 변조·검색 오염·도구 오용·노출·키 유출 시나리오별 절차서와 훈련 기록이 있는가? |
| 격리 능력 | 모델 롤백, 기능별 끄기, 도구 해제, 파이프라인 중지, 킬 스위치를 실제로 시험했는가? |
| 보존 | 롤백·삭제 전에 모델·구성·데이터셋·색인·실행 기록을 보존하는 순서가 정해져 있는가? 조사 저장소가 배포 경로와 분리되어 있는가? |
| 조사 | 계보로 영향 모델·서비스를 찾을 수 있는가? 사실과 추정을 구분해 기록하는가? |
| 근절 | 같은 원천·경로의 다른 자산까지 재검색하는가? 재도입 전 회귀·재현·보안 시험이 있는가? |
| 복구 | 깨끗한 버전의 기준, AI 자산의 RTO·RPO, 대체 경로, 기능 축소 운영 방안이 있는가? |
| 공급자 | 외부 공급자의 통지·기록 제공·공동 대응 경로를 확인했는가? |
| 사후 검토 | 개선 조치가 담당자·기한과 함께 추적되고 탐지 규칙·절차서에 반영되는가? |
| 폐기 | 퇴역 모델의 사본·신원·파생물·매체 처리와 보존 예외가 기록되는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-61 Rev. 3* | 사고 대응을 CSF 2.0 기반 위험 관리에 통합한 권고 |
| *NIST SP 800-34 Rev. 1* | 정보시스템 비상 계획(Contingency Planning) 지침(업무 영향 분석, 복구 전략, 대체 운영, 계획 시험) |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 공격 분류와 용어 |
| MITRE ATLAS | AI 시스템 대상 공격 전술·기법·사례(Tactics, Techniques, and Case Studies). 조사와 사후 검토의 기법 정리 |
| *ISO/IEC 27035* 시리즈 | 정보보안 사고 관리(Information Security Incident Management) 국제표준. 유료 표준이므로 명칭·역할만 인용 |
| OWASP LLM Top 10 2026 | 사고 분류의 위협 출발점 |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md)
- 다음: [AI Infrastructure in Practice](ai-infrastructure-in-practice.md)
- 일반 대응: [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md)
- 클라우드: [Cloud Incident Response](../../cloud-security/cloud-security-operations/cloud-incident-response.md), [Cloud Forensics](../../cloud-security/cloud-security-operations/cloud-forensics.md)
- 거버넌스: [Human Oversight, Accountability & Audit](../ai-governance/human-oversight-accountability-audit.md), [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-61 Rev. 3*, *NIST SP 800-34 Rev. 1* | 사고 대응과 비상 계획의 틀 |
| *NIST AI 100-2 E2025*, MITRE ATLAS | AI 공격 분류·기법 |
| *ISO/IEC 27035* 시리즈 | 사고 관리 국제표준(명칭·역할만) |
| OWASP LLM Top 10 2026 | 위협 분류 |

- 달라지는 점 표, 대응 흐름 모델, 역할·출시 기준·절차서·분류·에스컬레이션·격리·보존·조사·근절·재도입 시험·복구·연속성·사후 검토·폐기 표, 분류별 첫 조치 예, 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
