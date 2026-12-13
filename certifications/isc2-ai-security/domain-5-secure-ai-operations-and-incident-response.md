# Domain 5. Secure AI Operations and Incident Response (IR)

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, AI=Artificial Intelligence, IR=Incident Response, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, ATT&CK=Adversarial Tactics, Techniques, and Common Knowledge, CVE=Common Vulnerabilities and Exposures

ISC2 AI Security 파일럿 시험 Domain 5의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 19%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **운영 중인 AI 시스템에서 무엇을 기록하고 감시하며, 취약점(Vulnerability)과 노출을 어떻게 관리하고, 사고가 나면 무엇을 멈추고 보존하고 없애고 되돌리는가**를 다룬다. Domain 4가 설계한 구조를 실제로 운영하고, 그 구조가 깨졌을 때 대응하는 자리다.
지식베이스에서는 일반 운영과 사고 대응을 [Security Operations](../../security-fundamentals/security-operations/README.md)와 [Business Continuity](../../security-fundamentals/business-continuity/README.md)가, AI 텔레메트리·탐지·상태 관리와 AI 사고 대응을 [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)가, 위협별 탐지 신호를 [LLM Security](../../ai-security/llm-security/README.md) 각 문서의 "5.2 탐지"가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["5.1 운영 준비<br>역할·출시 기준·절차서"] --> B["5.2 텔레메트리<br>수집·마스킹·무결성"]
    B --> C["5.3 런타임 탐지<br>오용·침해 신호"]
    B --> D["5.4 취약점·상태<br>등록부·패치·지표"]
    C --> E["5.5 대응·격리<br>분류·차단·보존"]
    E --> F["5.6 조사·근절<br>재구성·원인·재시험"]
    F --> G["5.7 복구·사후 검토<br>롤백·연속성·폐기"]
    G --> A
```

5.1에서 역할, 출시 기준, 절차서, 구성 기준을 정해 두면 운영 중에는 텔레메트리(5.2)를 모아 런타임 위협을 탐지하고(5.3), 같은 기록과 자산 목록(Asset Inventory)으로 취약점과 노출 상태를 관리한다(5.4). 탐지된 사건은 AI 사고 유형으로 분류해 격리하고 조사 자료를 보존하며(5.5), 원인을 재구성해 없앤 뒤 재도입 전에 다시 시험한다(5.6). 복구는 깨끗하다고 확인된 상태로 단계적으로 하고, 사후 검토 결과는 다시 준비 단계(5.1)로 돌아간다(5.7).
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 5.1 Establish AI SecOps Foundations and Operational Readiness

사고가 나기 전에 운영의 기준을 세우는 목표다. 누가 서비스 중단을 승인하는지, 어떤 지표를 넘으면 되돌리거나 멈추는지, 시나리오별로 무엇을 하는지를 미리 정하고 시험해 두어야 사고 중 결정이 늦어지지 않는다. 모델 가중치(Weight)만이 아니라 프롬프트·검색 색인·도구·가드레일(Guardrail) 구성도 운영 기준의 대상이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.1.1 Core security principles in AI operations (e.g., Principle of Least Privilege (PoLP), Separation of Duties (SoD)) | 운영에서도 학습 작업·파이프라인 단계·모델 서버·에이전트·사람마다 필요한 권한만 주고, 사람의 관리자 권한은 필요할 때 승인받아 일정 시간만 쓰게 한다. 직무 분리는 모델 업로드와 운영 승급, 게이트 기준 변경과 통과 승인, 키 관리(Key Management)와 데이터 접근, 도구 구성 변경과 그 승인을 서로 다른 신원(Identity)에 두는 것이며, 소규모 조직은 독립적인 2차 승인·변경 이력·사후 검토로 보완한다 | [AI Workload Identity & Access 3.5 최소 권한·한시 권한·직무 분리](../../ai-security/ai-infrastructure-security/ai-workload-identity-access.md#35-최소-권한한시-권한직무-분리) |
| 5.1.2 AI operational roles and responsibilities (e.g., model owners, data owners) | 사고 지휘자, 모델 소유자(용도·한계·버전 이력을 알고 롤백·중지 결정에 참여), 데이터 소유자(Data Owner)(데이터셋 출처·계보·이용 조건을 알고 오염·유출 범위 판단), MLOps(Machine Learning Operations)·플랫폼 운영자, 보안 운영, 데이터 과학, 법무·개인정보·대외 소통, 외부 공급자·클라우드 사업자의 사고 대응 창구가 함께한다(조직별 책임 배분의 예이며 표준이 정한 고정 역할 목록이 아님). 사고 지휘자는 대응을 조정하고, 서비스 중단·복구 같은 고영향 결정은 사전에 지정한 경영진이나 서비스 책임자가 승인한다. 한 사람이 여러 역할을 맡는 조직이 많지만, 그때도 누가 서비스 중단을 승인하는지와 긴급 상황의 선조치 권한·사후 승인 절차는 사고 전에 정해 둔다 | [AI Incident Response & Recovery 3.1 준비: 역할·출시 기준·절차서·훈련](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#31-준비-역할출시-기준절차서훈련), [AI Governance Fundamentals 3.3 조직 역할과 책임](../../ai-security/ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임) |
| 5.1.3 Release requirements (e.g., human override baselines, reject rate thresholds) | 출시 요건은 운영에 들어가기 전에 정해 승인 기록에 남기는 운영 한계다. 사람의 재정의(Human Override) 기준은 사람이 출력을 무시·번복하거나 처리를 중지할 수 있는 지점과 그 조건이고, 거부율 한계는 모델·가드레일이 요청을 거부하는 비율의 정상 범위로, 벗어나면 경보·기능 축소·사람 검토로 넘긴다. 거부율은 단일 품질 지표가 아니어서 정책상 정상 거부, 오탐(False Positive)에 의한 과잉 차단, 정책 위반이 허용되는 경우를 구분해 해석하고, 거부율이 갑자기 낮아지는 것도 가드레일 우회나 정책 미적용의 신호일 수 있다. 기준선은 사용 사례·위험 등급·입력 유형별로 둔다. 어떤 지표·사건이면 이전 버전으로 되돌리고 어떤 상황이면 멈추는지(예: 민감 정보 노출 확인, 고위험 도구의 승인 없는 실행)도 함께 정한다. 기준값은 사용 사례·위험 등급마다 다르며 표준이 정한 공통 값은 없다 | [AI Incident Response & Recovery 3.1 준비: 역할·출시 기준·절차서·훈련](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#31-준비-역할출시-기준절차서훈련), [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](../../ai-security/ai-governance/human-oversight-accountability-audit.md#33-개입승인중지-권한) |
| 5.1.4 Operational playbooks, runbooks, and tabletop simulations (e.g., data poisoning, model tampering) | 학습 데이터(Training Data) 오염, 모델 파일 변조, 검색 저장소 오염, 프롬프트 인젝션(Prompt Injection)으로 인한 도구 오용, 민감 정보 노출, 외부 모델 API 키 유출, 가중치 유출 같은 시나리오별로 절차서를 둔다. 실행 단계가 구체적인 런북(Runbook)과 판단 기준 중심의 플레이북(Playbook)으로 나누는 경우가 많다(표준이 강제하는 문서 분류가 아니며 하나로 합치는 조직도 있음). 도상 훈련(Tabletop Exercise)으로 누가 무엇을 결정하는지 점검하고, 롤백·중지는 실제로 실행해 보는 시험을 따로 한다 | [AI Incident Response & Recovery 3.1 준비: 역할·출시 기준·절차서·훈련](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#31-준비-역할출시-기준절차서훈련), [Incident Response 3.1 준비](../../security-fundamentals/security-operations/incident-response.md#31-준비) |
| 5.1.5 Configuration Management (CM), automated model updates, and configuration drift tracking | 모델(승인된 버전·해시), 외부 모델(고정한 버전 또는 별칭), 프롬프트, 검색 색인, 도구·에이전트 구성, 가드레일, 서빙·인프라마다 기준 구성(Baseline)을 두고 승인 없는 변경을 감지한다. 구성 드리프트(Configuration Drift)는 선언된 구성과 실제 배포 상태의 불일치로, 데이터 드리프트(Data Drift)·개념 드리프트(Concept Drift)나 모델 행동 변화와 감지 방법과 담당이 다르다. 자동 재학습·자동 승급·외부 공급자의 모델 교체 같은 자동 모델 업데이트는 변경 관리(Change Management)의 예외가 되기 쉬워, 자동 경로도 게이트·기록·롤백 대상에 넣는다. 모든 자동 변경을 수동 승인하라는 뜻은 아니며, 위험도에 따라 사전 승인된 자동 변경 경로를 두되 적용 전후 검증·기록·롤백을 갖춘다. 외부 모델은 통지 수신과 정기 회귀 평가로 변경을 확인한다 | [AI Telemetry, Detection & Posture 3.7 구성 관리와 드리프트](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#37-구성-관리와-드리프트) |

### 5.2 Monitor, Log, and Collect AI Security Telemetry

AI 텔레메트리(AI Telemetry)는 일반 애플리케이션 로그에 더해 프롬프트·출력, 검색 결과, 도구 호출(Tool Calling), 에이전트 단계, 토큰 사용량, 가드레일 판정, 모델·구성 버전을 담는다. 공격 탐지와 사고 조사에 필요하지만 사용자가 입력한 민감 정보를 담는 새로운 유출 경로이기도 하다. 그래서 무엇을 얼마나 남길지는 탐지·조사에 필요한 것에서 거꾸로 정하고, 기록 자체를 보호한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.2.1 AI telemetry data (e.g., prompts, completions, embeddings, tool calls, Application Programming Interface (API) traffic) | 입력·프롬프트, 출력, 검색 질의와 반환 문서, 임베딩 요청, 도구 호출(이름·인자 요약·결과·실행 신원), 에이전트 단계, API 트래픽(인증 주체·키 식별자·요청 수·토큰 수), 가드레일 판정, 모델·구성 버전, 자원 사용, 파이프라인·저장소 기록이 대상이다(이 지식베이스의 설명용 정리). 임베딩 반전(Embedding Inversion) 연구처럼 특정 조건(모델, 공격자의 보조 데이터, 접근 가능한 입력·임베딩 쌍)에서 원문이나 민감 속성이 복원될 수 있어(모든 임베딩에서 복원되는 것은 아님) 임베딩에 접근 통제(Access Control)·보존·전송 정책을 적용하고, 키 원문은 남기지 않는다. 수집 수준(메타데이터, 마스킹된 내용, 원문, 표본·조건부 원문)은 위험 등급·데이터 분류(Data Classification)·법적 요구로 정하며, 외부 모델 API를 쓰면 공급자 쪽 기록의 범위·보존·삭제는 고객이 직접 통제하지 못할 수 있어 계약, 서비스 설정, 공급자 정책으로 확인한다 | [AI Telemetry, Detection & Posture 2.1 AI 텔레메트리의 종류](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#21-ai-텔레메트리의-종류), [2.2 수집 수준과 흐름](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#22-수집-수준과-흐름) |
| 5.2.2 AI event correlation across Security Information and Event Management (SIEM), Security Orchestration, Automation and Response (SOAR), and threat intelligence pipelines | 게이트웨이·모델 서버·오케스트레이터·도구 서버·검색 저장소·파이프라인·클라우드는 각각 보이는 것이 달라, 요청 ID·세션 ID·원 사용자·실행 신원·모델 버전을 상관 키로 모든 위치에 남긴다. AI 이벤트를 인프라·신원 이벤트와 이으면(예: 키 사용 위치 변화와 토큰 급증, 모델 저장소(Model Registry) 대량 다운로드와 외부 송신 증가) 공격 흐름이 드러나지만, 같은 조합이 정상 업무로도 생기므로 상관 결과는 가설로 다룬다. 상관·규칙은 SIEM, 정해진 대응의 조정·실행은 SOAR가 맡는 구성이 흔하며(기능상 구분이며 한 플랫폼이 둘을 함께 제공하기도 함) 자동 대응에는 되돌리는 방법과 예외 승인을 둔다. 위협 인텔리전스(Threat Intelligence)는 알려진 악성 모델 저장소·패키지와 공격 기법을 탐지 규칙(Detection Rule)에 넣는 입력이다 | [AI Telemetry, Detection & Posture 3.1 수집 위치와 상관 키](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#31-수집-위치와-상관-키), [3.4 이벤트 상관](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#34-이벤트-상관), [SIEM & Security Data Pipeline 3.6 상관분석](../../security-fundamentals/security-operations/siem-data-pipeline.md#36-상관분석) |
| 5.2.3 Log integrity and evidence documentation | 기록을 생성 시스템과 다른 계정·권한의 저장소로 보내고, 쓰기 전용 경로·불변 저장·삭제 권한 분리로 변경을 막으며, 해시·서명으로 저장 이후의 변경을 탐지한다. 시간 동기화, 기록 중지·보존 단축·전달 대상 변경의 별도 경보, 기록 저장소 자체의 접근 기록도 둔다. 해시·서명은 수집·저장 이후 바뀌지 않았음을 보일 뿐 원천 기록이 실제 상황을 빠짐없이 반영했는지나 원천 시스템이 침해되지 않았는지는 보이지 않으며, 모델이 생성한 설명이나 도구가 보고한 결과를 실제 발생한 사실과 같게 보지 않는다. 불변 저장은 삭제·정정 요구, 보존 기간(Retention Period) 종료와 충돌할 수 있어 보존 근거·기간, 법적 보존(Legal Hold), 삭제·정정 요구의 처리, 접근 권한, 예외·해제 절차를 함께 설계한다 | [AI Telemetry, Detection & Posture 3.3 로그 무결성과 증거](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#33-로그-무결성과-증거), [Security Logging 3.7 무결성과 접근 통제](../../security-fundamentals/security-operations/security-logging.md#37-무결성과-접근-통제) |
| 5.2.4 Privacy-preserving telemetry masking | 수집 최소화, 수집 전 마스킹(식별자·연락처·카드 번호·키 패턴), 가명 처리(Pseudonymization)·토큰화(Tokenization)와 매핑 분리 보관, 필드별 접근 통제(Access Control, 메타데이터는 운영자, 원문은 승인된 조사자), 짧은 원문 보존, 분리 저장을 겹친다. 마스킹은 위험을 줄이는 수단이지 민감 정보가 전혀 남지 않는다는 보증이 아니라서 문맥 속 정보 누락을 표본으로 점검한다. 기록에 남은 개인정보도 삭제 요구의 대상이 될 수 있고, 기록 내용은 분석 AI 도구에 입력이 되므로 내용의 진실성뿐 아니라 그 안에 든 지시문도 신뢰하지 않고, 분석 결과와 실행 권한을 분리한다 | [AI Telemetry, Detection & Posture 3.2 개인정보 보호 마스킹](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#32-개인정보-보호-마스킹), [Sensitive Information Disclosure 5.1 예방](../../ai-security/llm-security/sensitive-information-disclosure.md#51-예방) |
| 5.2.5 Real-time monitoring of AI behavior, performance drift, and agent actions | 거부율·오류율 급변, 출력 분포 변화, 평가 세트 점수 하락 같은 행동·성능 신호와 평소 쓰지 않는 도구·고위험 인자·승인 없이 끝난 고위험 행위 같은 에이전트 행동 신호를 감시한다. 데이터·개념 드리프트가 늘 성능 저하로 이어지지는 않고, 성능 저하가 보이면 데이터 분포 변화·모델과 구성 변경·오염 가능성을 함께 확인한다. 실시간 감시의 범위는 위험 등급에 맞춰, 고위험 에이전트의 도구 실행은 실시간 알림, 저위험 내부 도구는 주기적 검토처럼 차등을 둔다 | [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../../ai-security/fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하), [AI Telemetry, Detection & Posture 3.5 런타임 탐지 신호](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#35-런타임-탐지-신호) |

### 5.3 Detect Runtime Threats, Misuse, and Compromises

운영 중 공격·오용·침해의 신호를 찾는 목표다. 신호 하나로 공격을 단정하지 않고 조사 시작점으로 쓰며, 정상으로도 생기는 경우를 함께 적어 두면 분류(Triage)가 빨라진다. 입력 패턴 탐지는 표현을 바꾼 공격을 놓치기 쉬워 도구 실행·데이터 접근·출력처럼 결과 쪽 신호를 함께 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.3.1 Runtime threat detection (e.g., inputs, prompts, retrieval chains, outputs, resource consumption) | 입력은 알려진 인젝션 표현·비정상적으로 긴 입력·인코딩된 지시, 검색 체인은 권한 필터에 걸린 문서 반환 시도와 평소와 다른 원천 문서의 상위 노출, 출력은 민감 정보 패턴·시스템 지시 노출·정책 위반 응답, 자원 소비는 토큰·호출 급증과 비용 알림이 신호다. 보안 시험, 긴 문서 요약, 새 문서 원천 추가, 정상 업무 증가처럼 정상으로도 같은 신호가 생긴다 | [Prompt Injection 5.2 탐지](../../ai-security/llm-security/prompt-injection.md#52-탐지), [Improper Output Handling 5.2 탐지](../../ai-security/llm-security/improper-output-handling.md#52-탐지), [AI Telemetry, Detection & Posture 3.5 런타임 탐지 신호](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#35-런타임-탐지-신호) |
| 5.3.2 AI access and agency misuse (e.g., unauthorized identities, over-privileged agents) | 사용자 요청과 관계없는 도구 호출, 한 세션의 과다한 도구 호출, 처음 보는 수신자·대상으로의 쓰기·전송, 요청자 권한으로는 거부되었을 작업이 에이전트 계정으로 성공하는 경우(Confused Deputy), 승인 거절 급증이나 비정상적으로 짧은 승인 시간이 신호다. 신원 쪽은 새 신원의 대량 호출, 범위 밖 자원 접근, 업무 시간 밖 관리 작업을 보되 배치 작업·장애 대응으로도 생긴다. 이 신호를 보려면 도구 호출 기록에 최초 요청자, 위임 주체·체인, 실행 에이전트, 대상 자원, 작업 매개변수, 실행 권한과 정책·승인 결과, 토큰·세션 식별자를 나눠 남겨야 한다 | [Excessive Agency 5.2 탐지](../../ai-security/llm-security/excessive-agency.md#52-탐지), [AI Telemetry, Detection & Posture 3.5 런타임 탐지 신호](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#35-런타임-탐지-신호) |
| 5.3.3 Secret exposure and tool execution anomalies | 출력·로그·도구 인자에 키 형식 문자열이 나타나는지 보고(시험용 가짜 키와 구분), 응답에 시스템 지시나 숨긴 컨텍스트가 노출되는지 본다. 도구 실행 이상은 평소 쓰지 않는 도구, 고위험 인자, 권한 거부 반복, 같은 인자의 반복 호출, 도구 서버의 도구 목록·설명 변경이다. 새 기능 출시나 구성 오류로도 같은 신호가 생긴다 | [Sensitive Information Disclosure 5.2 탐지](../../ai-security/llm-security/sensitive-information-disclosure.md#52-탐지), [Excessive Agency 5.2 탐지](../../ai-security/llm-security/excessive-agency.md#52-탐지), [Hidden Context Exposure 5.2 탐지](../../ai-security/llm-security/hidden-context-exposure.md#52-탐지) |
| 5.3.4 AI asset and lifecycle integrity (e.g., data, knowledge bases, models, deployment pipelines) | 모델 해시 불일치, 저장소 버전 덮어쓰기 시도, 검색 색인 대량 변경, 승인 밖 원천의 문서, 배포 기록 없는 모델 교체가 신호다. 재패키징·양자화·형식 변환으로도 해시가 바뀌므로 해시만으로 동일성·신뢰성을 판단하지 않고 버전·서명·출처·승인 기록과 함께 확인한다. 변환 전후 모델은 서로 다른 아티팩트로 식별하고 변환 작업의 입력·도구·매개변수·출력 해시를 승인 기록과 잇되, 서명과 출처 기록이 모델의 안전성까지 증명하지는 않는다. 또한 승인된 재학습·재색인과 구분한다. 프롬프트·도구·가드레일 구성의 승인 없는 변경은 구성 드리프트 감지로 찾는다 | [Vector & Embedding Weaknesses 5.2 탐지](../../ai-security/llm-security/vector-embedding-weaknesses.md#52-탐지), [Data & Model Poisoning 5.2 탐지](../../ai-security/llm-security/data-model-poisoning.md#52-탐지), [AI Telemetry, Detection & Posture 3.7 구성 관리와 드리프트](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#37-구성-관리와-드리프트) |
| 5.3.5 AI-driven security operations (e.g., User and Entity Behavior Analytics (UEBA), automated alert triage, threat hunting) | 보안 운영에 AI를 써서 신원·자원별 기준선과의 차이를 찾고(UEBA), 반복 경보의 우선순위를 매겨 요약하며, 조사 요약과 위협 헌팅(Threat Hunting) 질의 작성을 돕는다. 기준선 학습 기간에 공격 활동이 섞여 기준선이 오염될 수 있고, 정상 변화의 오탐, 드러나지 않는 미탐(False Negative), 틀리거나 빠진 요약이 한계라서 원본 기록으로 확인한다. 분석 대상인 로그·메일·티켓 속 지시문이 분석 AI의 판단을 바꿀 수 있으므로, 분석 결과는 조사 우선순위와 요약의 보조로 쓰고 격리·계정 정지·데이터 삭제 같은 영향이 큰 자동 조치에는 별도 정책·승인·범위 제한을 두며, 분석 AI가 무엇을 읽고 권고·실행했는지 기록한다 | [AI Telemetry, Detection & Posture 3.6 AI를 활용한 보안 운영](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#36-ai를-활용한-보안-운영) |

### 5.4 Manage AI Vulnerabilities and Asset Posture

AI 구성요소의 취약점과 노출 상태를 목록으로 관리하는 목표다. 서빙 소프트웨어·라이브러리·드라이버의 결함은 일반 소프트웨어처럼 식별·패치하지만, 모델 행동상의 위험은 모두가 패치로 표현되지 않아 재학습·가드레일·사용 제한 같은 다른 조치로 다룬다. 우선순위는 점수만이 아니라 맥락과 결과로 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.4.1 Model vulnerability and exposure registers | 노출·취약점 등록부에 대상(모델·버전, 엔드포인트, 구성요소, 사용 사례), 발견 내용(소프트웨어 결함, 모델 행동 문제, 구성 오류, 외부 노출), 근거, 영향, 조치와 담당·기한, 상태(열림·조치 중·위험 수용(Risk Acceptance)·종결)를 적는다. 등록부를 자산 목록과 연결해 결함이 어느 모델·서비스에 영향을 주는지 답할 수 있게 한다. 외부에 열린 추론(Inference) 엔드포인트·노트북·벡터 저장소, 승인 목록 밖의 외부 AI 서비스 사용, 개발자가 띄운 모델 서버는 목록에 없을 때 가장 위험하므로 자원 탐색과 송신 기록으로 주기적으로 찾는다 | [AI Telemetry, Detection & Posture 3.9 노출 목록과 상태 관리](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#39-노출-목록과-상태-관리) |
| 5.4.2 Context and consequence prioritization | 점수만이 아니라 외부 노출 여부, 다루는 데이터 민감도, 연결된 권한(도구·하위 API), 악용 가능성(Exploitability), 대체 수단을 함께 보고 우선순위를 정한다. 같은 결함이라도 고위험 도구에 연결된 에이전트와 내부 실험 환경에서는 결과가 다르다 | [AI Telemetry, Detection & Posture 3.8 취약점과 패치 관리](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#38-취약점과-패치-관리), [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md) |
| 5.4.3 Patch management for AI pipelines, dependencies, and open-source components | 서빙·추론 소프트웨어, 학습·데이터 라이브러리(노트북·실험 환경 포함), 모델 로더·변환 도구, 가속기 드라이버·펌웨어, 컨테이너 이미지, 에이전트 도구 서버, 오픈소스 모델이 대상이다. 일부 직렬화 형식·로더는 역직렬화(Deserialization) 중 코드 실행을 유발할 수 있고(모든 형식이 그렇지는 않음), 드라이버 갱신은 재부팅·호환성 검증이 필요할 수 있으며, 컨테이너 이미지 기반 배포에서는 이미지에 포함된 소프트웨어 변경을 실행 중인 컨테이너에 개별 패치하기보다 이미지를 재빌드·재배포해 반영한다. CVE 프로그램은 AI·ML이라는 기술 유형만으로 할당 대상에서 빼지 않는다. 다만 탈옥(Jailbreak)·백도어(Backdoor) 같은 현상이 CVE가 되려면 특정 제품·구성요소의 악용 가능한 취약점과 보안상 부정적 영향으로 구체화되고 CNA(CVE Numbering Authority)의 범위·공개 같은 할당 요건을 충족해야 하며, 편향·정확도·품질 문제는 그 자체로 CVE 취약점이 아니다. 모델 행동 위험 전부가 CVE와 패치로 표현되지는 않는다. 패치·재배포는 롤백 가능하게 단계적으로 한다 | [AI Telemetry, Detection & Posture 3.8 취약점과 패치 관리](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#38-취약점과-패치-관리), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |
| 5.4.4 Compensating controls and strict usage restrictions for legacy models | 레거시 모델·구성요소는 지원이 끝났거나 패치가 없는 경우가 있다. 바로 바꿀 수 없으면 노출 축소, 입력·출력 제한, 연결 권한 회수, 사용 사례 제한, 강화된 감시 같은 보완 통제를 두고, 교체 기한과 위험 수용을 기록한다 | [AI Telemetry, Detection & Posture 3.8 취약점과 패치 관리](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#38-취약점과-패치-관리) |
| 5.4.5 Continuous AI security reviews and posture assurance metrics | 범위(목록 등록·텔레메트리 수집 비율), 통제 상태(인증 없는 엔드포인트 수, 장기 키 수, 기준과 다른 구성 수), 대응 속도(높은 위험 결함의 조치 기간), 탐지 품질(시험에서 탐지된 비율, 오탐 비율)을 지표로 본다. 목록 밖 자산은 분모에 없어 통제 수준이 과대평가될 수 있고, 평균 조치 기간은 오래 방치된 높은 위험을 가려 중앙값·상위 백분위·위험 등급별 미조치 건수·기한 초과 건수를 함께 보며(특정 지표 조합을 표준이 의무화하지는 않음), 시험 시나리오 밖의 공격은 반영되지 않는다. 지표는 분자·분모·원천·주기를 정의서로 먼저 정하고 수치 하나로 보안 수준을 단정하지 않으며, 정기 일정 외에 모델 교체·새 도구 연결·새 데이터 원천·사고를 계기로도 다시 검토한다 | [AI Telemetry, Detection & Posture 3.9 노출 목록과 상태 관리](../../ai-security/ai-infrastructure-security/ai-telemetry-detection-posture.md#39-노출-목록과-상태-관리) |

### 5.5 Respond to and Contain AI Security Incidents

AI 사고 대응은 일반 사고 대응의 절차를 쓰되 대상이 코드와 서버만이 아니라 모델·데이터·프롬프트·검색 색인·에이전트 구성이라는 점이 다르다. 서버를 다시 설치해도 오염된 데이터로 학습한 모델이 배포되면 사고는 끝나지 않고, 모델을 섣불리 지우면 원인을 밝힐 증거가 사라진다. 격리와 증거 보존(Evidence Preservation)은 충돌할 수 있어 조치 순서와 책임을 절차서에 정해 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.5.1 AI-specific triage taxonomy (e.g., prompt injection, jailbreaking, data poisoning, model theft) | 프롬프트 인젝션·탈옥, 과도한 권한 사용, 민감 정보 노출, 데이터·모델 오염, 검색 저장소 오염·권한 우회, 공급망(Supply Chain) 변조, 모델 탈취·추출, 자원 소진·비용 폭증, 인프라 침해, 공격이 아닌 모델 오작동·성능 저하로 나눈다(이 지식베이스의 설명용 정리이며 표준 분류가 아님). 한 사고가 여러 분류에 걸치는 경우가 많아(인젝션 → 도구 오용 → 민감 정보 노출) 조직의 분류 정책에 따라 주 분류와 보조 분류를 함께 기록하고(표준이 정한 공통 규칙이 아님), 공격 여부·근본 원인·영향도는 별도 속성으로 구분해 조사 결과에 따라 바꾼다. *NIST AI 100-2 E2025*는 적대적 머신러닝(Adversarial Machine Learning) 공격의 분류이며 조직의 AI 사고 전체를 분류하는 체계가 아니다. 오작동도 사용자 피해·중단·개인정보 침해·규제 영향을 낳으면 사고 관리 체계에서 다룰 수 있고, 심각도는 데이터 민감도·영향 사용자 수·되돌릴 수 있는지·진행 중인지로 정한다 | [Prompt Injection 6.2 OWASP 범위와 관련 위험과의 경계](../../ai-security/llm-security/prompt-injection.md#62-owasp-범위와-관련-위험과의-경계), [AI Incident Response & Recovery 3.2 사고 분류](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#32-사고-분류) |
| 5.5.2 Multi-disciplinary escalation paths (e.g., SecOps, MLOps, data science, legal, compliance) | 모델 행동 이상과 롤백 판단은 모델 소유자·MLOps·데이터 과학, 데이터 오염은 데이터 소유자, 개인정보·기밀 노출은 개인정보 담당·법무, 외부 공급자 구성요소는 공급자 관리 담당, 규제 대상 시스템은 준법 담당, 대외 영향은 대외 소통 담당과 경영진을 부른다. 외부 모델 API나 관리형 플랫폼은 일부 조사·조치를 공급자만 할 수 있어 통지 경로와 기록 제공 범위를 계약과 서비스 조건으로 미리 확인한다. 통지·보고 의무의 유무와 기한은 관할·적용 대상·사고 유형에 따라 다르며, 판단은 법무·준법 담당이 하고 기술 팀은 통지 여부를 단독으로 판단하지 않으며 영향 범위·시점·데이터 종류·대상자·복구 상황을 확인된 사실과 불확실한 점으로 나눠 제공한다 | [AI Incident Response & Recovery 3.3 에스컬레이션](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#33-에스컬레이션) |
| 5.5.3 AI-specific containment actions (e.g., model rollback, endpoint isolation, rate limiting) | 모델 롤백은 이전 버전도 영향받았을 수 있고 부속 구성과 호환되어야 한다. 엔드포인트 격리는 정상 사용자도 멈추며 내부 서비스 신원(Service Identity)·다른 API 경로로는 계속 호출될 수 있어 게이트웨이·내부 경로도 확인한다. 요청 제한 강화는 분산 공격에 우회될 수 있고, 위험한 기능(도구·검색·파일 처리)만 끄는 기능 축소는 끌 수 있게 설계되어 있어야 가능하다. 검색 원천 차단과 색인 되돌리기도 격리 수단이며, 원천 문서를 지워도 기존 색인에서 자동으로 빠지지 않을 수 있어 검색 색인·캐시·복제본·백업의 반영 상태를 따로 확인한다. 멈출 수 있게 설계해야 멈출 수 있으므로 이 능력은 미리 만들고 시험해 둔다 | [AI Incident Response & Recovery 3.4 격리 조치](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#34-격리-조치), [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방) |
| 5.5.4 Pipeline suspension and agent termination | 파이프라인 중지는 오염 데이터의 추가 학습과 자동 승급을 막지만 정상 재학습·배포도 멈춘다. 에이전트 종료는 세션 상태가 휘발성이거나 종료 시 자동 삭제되는 구현에서는 먼저 휘발성 상태와 실행 기록을 확보하지 않으면 조사 자료가 사라질 수 있다. 추가 피해가 진행 중이면 증거 확보와 피해 억제의 우선순위를 사고 상황에 따라 판단한다. 도구 연결 해제와 권한 회수 뒤에도 이미 발급된 토큰·별도 세션이 남을 수 있어 자격 증명(Credential) 폐기와 함께 검토하며, 위임 토큰을 폐기해도 이미 실행된 외부 행위(외부 API 호출, 메일 발송, 결제, 데이터 변경)는 자동으로 취소되지 않아 별도의 취소·보상·정정 절차가 필요하다 | [AI Incident Response & Recovery 3.4 격리 조치](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#34-격리-조치) |
| 5.5.5 Preservation of investigative artifacts (e.g., model states, weights, configurations, dataset snapshots) | 사고 당시 운영 버전의 가중치·해시·서명과 이전 버전, 프롬프트·도구·가드레일·서빙 설정의 당시 버전, 학습·평가·미세 조정(Fine-tuning) 데이터셋, 검색 색인 스냅숏, 실행 기록, 파이프라인 기록, 인프라 증거를 롤백·수정·삭제 전에 보존하고, 보존 기간이 짧은 기록부터 확보한다. 보존 자료는 취득 시점·취득자·해시·보관 위치·복제·이전 이력·보존 기간을 관리 연속성(Chain of Custody)으로 남기고, 민감 정보와 악성 아티팩트(백도어가 든 모델, 오염 데이터)가 섞여 있으므로 접근 통제가 있는 조사 전용 저장소에 두어 배포·학습 경로와 분리하고 악성 아티팩트가 실행되지 않게 한다. 표준이 모든 사고에 격리와 증거 보존의 고정된 순서를 정하지는 않는다. 사고 시점에 남길 수 있는 것은 사고 전에 기록하도록 설정한 것뿐이다 | [AI Incident Response & Recovery 3.5 조사 자료의 보존](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#35-조사-자료의-보존), [Incident Response 3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존) |

### 5.6 Investigate, Eradicate, and Perform Forensics on AI Incidents

사고가 어디서 들어와 무엇까지 이어졌는지 재구성하고, 그것을 가능하게 한 통제 공백을 없애는 목표다. 오염된 데이터나 백도어는 오래 드러나지 않을 수 있어 영향 범위가 여러 모델 버전에 걸치며, 계보가 있어야 영향받은 모델과 서비스를 찾는다. 재학습·정제 후에도 모든 영향이 제거되었다고 단정하기 어려워 재도입 전에 다시 시험한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.6.1 Attack kill chain reconstruction (e.g., data poisoning, untrusted tool outputs) | 입력·검색 문서·도구 결과·데이터 원천 중 어디서 들어와 무엇까지 이어졌는지 시간순으로 재구성한다. 간접 프롬프트 인젝션(Indirect Prompt Injection)처럼 신뢰할 수 없는 도구 결과·문서가 출발점인 사고는 원래 지시를 넣은 원천(웹 페이지·메일·문서)을 찾아야 재발을 막을 수 있고, 데이터 오염은 계보로 오염 데이터가 쓰인 데이터셋 버전·모델·서비스를 찾는다. 공격 기법은 MITRE ATLAS 같은 분류로 정리하면 탐지 규칙과 사후 검토에 쓰기 쉽지만, 분류는 정리 도구이며 원인을 대신하지 않는다 | [Prompt Injection 3.2 간접 프롬프트 인젝션](../../ai-security/llm-security/prompt-injection.md#32-간접-프롬프트-인젝션), [AI Incident Response & Recovery 3.6 조사와 근절](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#36-조사와-근절) |
| 5.6.2 Root Cause Analysis (RCA), forensics, and timeline tracking | 근본 원인 분석은 공격 기법을 나열하는 데 그치지 않고, 그것을 가능하게 한 기술적 원인(취약한 코드·설정·아키텍처·데이터 처리·권한 위임)과 조직적 원인(운영 절차·감시 실패), 통제 공백(승인 없는 원천, 넓은 권한, 검증 누락)을 함께 찾는다. 타임라인은 확인된 사실, 분석상 추정, 미확인 사항을 구분해 기록하고, 디스크·메모리·클라우드 관리 기록 같은 인프라 증거는 일반 포렌식 절차를 따른다. 확률적 출력, 외부 모델 변경, 사라진 세션 맥락 때문에 재현이 어려우므로 당시 구성·입력·버전 기록이 조사의 바탕이 된다 | [AI Incident Response & Recovery 3.6 조사와 근절](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#36-조사와-근절), [Incident Response 3.3 분석과 범위 파악](../../security-fundamentals/security-operations/incident-response.md#33-분석과-범위-파악) |
| 5.6.3 Threat actor attribution | 행위자 귀속(Attribution)은 내부 오류·내부자·외부 공격자 가능성을 증거로 좁히는 일이다. 기록에 남은 신원·주소·도구 흔적은 위장·탈취될 수 있으므로 귀속 결론에는 확신 수준과 근거, 대안 가설과 반대 증거를 함께 적어 관찰된 사실과 분석자의 판단을 나누고(MITRE ATLAS는 기법 지식 기반이지 귀속 체계가 아님), 대응 결정은 귀속이 확정되지 않아도 내릴 수 있게 한다 | [AI Incident Response & Recovery 3.6 조사와 근절](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#36-조사와-근절), [Threat Intelligence 3.4 검증 신뢰도 유효기간](../../security-fundamentals/security-operations/threat-intelligence.md#34-검증-신뢰도-유효기간) |
| 5.6.4 Threat eradication (e.g., data sanitization, model retraining, patching vulnerabilities) | 오염된 학습 데이터는 제거·정제와 원천 차단 뒤 영향 모델을 재학습하거나 오염 전 버전으로 교체하고, 백도어 모델은 출처가 확인된 버전으로 교체하며, 오염된 색인은 문서 제거와 재색인, 소프트웨어 취약점은 패치·구성 변경으로 없앤다. 탈취된 자격 증명은 폐기·재발급하고 공격자가 만든 다른 자격 증명·신뢰 관계(Trust Relationship)·예약 작업 같은 지속성 장치도 찾는다. 찾은 지표로 같은 원천·반입 경로의 다른 모델·데이터셋·파이프라인도 다시 검색하되, 지표 검색만으로 변형된 아티팩트를 모두 찾는다고 보장할 수 없어 행동·계보 기반 확인을 함께 하며, 제거 효과는 확인 가능한 데이터 범위와 시험 시나리오에 한정해 판단하고 잔여 위험(Residual Risk)을 기록한다 | [AI Incident Response & Recovery 3.6 조사와 근절](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#36-조사와-근절), [Data & Model Poisoning 5.3 시험과 대응](../../ai-security/llm-security/data-model-poisoning.md#53-시험과-대응) |
| 5.6.5 Safety regression testing prior to production reintroduction | 재도입 전에 회귀 평가(기준 평가 세트에서 성능·안전 지표가 출시 기준을 만족하는가), 사고 재현 시험(사고를 일으킨 입력·경로가 더 이상 같은 결과를 내지 않는가), 같은 계열 변형 공격에 대한 보안 시험, 구성 확인, 회수·축소한 권한이 되살아나지 않았는지 확인을 한다. 시험 통과는 시험한 조건에서의 결과이므로 재도입 승인자는 시험 범위와 남은 위험을 확인하고 승인한다 | [AI Incident Response & Recovery 3.6 조사와 근절](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#36-조사와-근절), [AI Security Testing](../../ai-security/ai-security-assessment/ai-security-testing.md) |

### 5.7 Execute Recovery, Business Continuity (BC), and Post-Incident Reviews

깨끗하다고 확인된 상태로 단계적으로 되돌리고, AI 기능이 멈춰도 업무가 이어지게 하며, 사고에서 배운 것을 구조에 반영하는 목표다. "이전 버전"이 곧 깨끗한 버전은 아니고, 대형 모델의 재배포·재학습은 오래 걸릴 수 있어 복구 목표와 실제 소요 시간을 시험으로 확인한다. 모델을 퇴역시킬 때는 운영에서 빼는 것과 흔적을 정리하는 것을 함께 한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 5.7.1 Recovery strategies (e.g., trusted model rollback, clean checkpoint restoration, vector-store recovery) | 신뢰할 수 있는 모델 롤백은 이전 버전이 아니라 해시·출처·서명·배포 이력·데이터 계보(Data Lineage)로 깨끗하다고 확인된 버전으로 되돌리는 것이다. 깨끗한 체크포인트 복원은 체크포인트 무결성과 오염 시점을 판단해야 하며 백업 날짜가 이전이라는 이유만으로 신뢰하지 않는다. 검색 저장소 복구는 오염 전 색인 스냅숏 복원이나 검증된 원천으로의 재색인이고, 복원 뒤 누락된 정상 문서와 함께 문서 권한·테넌트·소유자·보안 등급 메타데이터를 검증한다(본문이 정상이어도 권한 정보가 잘못 복원되면 권한 밖 검색 결과가 노출됨). 구성 복원, 외부 모델 대체, AI 기능을 끄고 사람 처리로 돌리는 기능 축소 운영도 전략이며, 복구는 일부 사용자·기능부터 단계적으로 넓힌다. 복구용 백업·이전 버전이 운영과 같은 권한으로 접근되면 침해 때 함께 손상될 수 있다 | [AI Incident Response & Recovery 3.7 복구와 업무 연속성](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#37-복구와-업무-연속성), [Data & Model Poisoning 5.3 시험과 대응](../../ai-security/llm-security/data-model-poisoning.md#53-시험과-대응) |
| 5.7.2 AI circuit breakers and kill switches | 회로 차단기(Circuit Breaker)는 오류·지연·비정상 지표가 미리 정한 기준을 넘으면 요청을 자동으로 차단하거나 제한하는 장애 격리 패턴으로 완전 차단만이 아니라 제한된 요청 허용·대체 경로 전환·일정 시간 후 재시도 같은 구현이 있고, 킬 스위치(Kill Switch)는 특정 기능·서비스의 실행을 긴급히 중단하는 수단을 가리키는 경우가 많다. 두 용어는 업계에서 쓰는 설계 개념이며 구분하는 표준 공통 정의는 없어 조직 정책에서 뜻을 정한다. 오탐으로 정상 업무가 멈출 수 있어 되돌리는 방법과 승인 절차를 두고, AI 킬 스위치는 에이전트 실행뿐 아니라 외부 도구 호출, 다른 호출 경로·서비스 신원, 백그라운드 작업, 캐시된 세션, 이미 발급된 위임 자격 증명까지 막을 수 있는지 시험한다 | [AI Incident Response & Recovery 3.4 격리 조치](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#34-격리-조치), [Unbounded Consumption 5.1 예방](../../ai-security/llm-security/unbounded-consumption.md#51-예방) |
| 5.7.3 Business Continuity and Disaster Recovery (BC/DR) plans and critical AI dependency mapping | 복구 목표 시간(RTO(Recovery Time Objective))과 목표 시점(RPO(Recovery Point Objective))은 AI 서비스의 업무 영향과 자산별 복구 특성(모델 가중치, 학습 데이터, 벡터 색인, 프롬프트·정책 구성, 에이전트 실행 상태)을 고려해 정하고, 모델 재배포·재학습·색인 재구축의 실제 소요 시간을 시험으로 확인한다. 핵심 의존성은 외부 모델 API(장애·중단·정책 변경 때 대체 경로), 가속기 자원(확보 지연·지역 장애), 데이터 원천·검색 저장소, 도구·하위 시스템(도구 장애 때 에이전트가 중단·대기·축소 중 어떻게 동작하는가), 모델·파이프라인을 아는 핵심 인력이다. 외부 모델로 대체하려면 대체 경로와 평가가 미리 있어야 하고 데이터 전송·보존 조건과 보안 통제(Security Control)의 차이를 확인하며, 기능 축소 운영은 업무가 수동 처리로 견딜 수 있는지 미리 확인한다 | [AI Incident Response & Recovery 3.7 복구와 업무 연속성](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#37-복구와-업무-연속성), [Business Continuity in Practice 3.4 AI](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#34-ai), [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md) |
| 5.7.4 Post-incident reviews, lessons learned, and Tactics, Techniques, and Procedures (TTP) register updates | 사후 검토는 타임라인·영향·조치·남은 위험, 작동하지 않은 통제, 더 일찍 알 수 있었던 신호, 격리·복구 능력이 계획대로 작동했는지를 정리한다. 책임자 찾기가 아니라 구조를 고치는 일이므로 개선 조치에 담당자·기한을 붙여 위험 처리(Risk Treatment) 대상으로 추적한다. 확인된 전술·기법·절차는 조직의 기록부와 탐지 규칙에 반영하되 MITRE ATLAS 같은 분류 항목을 그대로 규칙으로 옮기지 않고 실제 기록·환경·공격 경로에서 탐지 가능성과 오탐 영향을 검증하며, 결과는 출시 기준·절차서·훈련 시나리오로 돌아간다 | [AI Incident Response & Recovery 3.8 사후 검토](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#38-사후-검토), [Incident Response 3.9 사후 검토와 재발 방지](../../security-fundamentals/security-operations/incident-response.md#39-사후-검토와-재발-방지) |
| 5.7.5 Secure decommissioning, disposal, and remediation (e.g., machine unlearning, model termination) | 퇴역·폐기는 서빙 참조 제거와 엔드포인트 종료, 모델 저장소의 사용 중지 표시, 의존 서비스·에이전트의 전환, 모델 서버·도구의 신원·키·위임 회수, 복제본·캐시·백업·엣지 배포본의 삭제 또는 보존 결정, 파생 데이터·색인 처리, 매체 삭제(Media Sanitization), 완료 기록으로 이루어진다. 사고 증거나 법적 보존 대상은 폐기 전에 분리 보존한다. 원본 데이터를 지워도 모델에 학습된 영향은 자동으로 사라지지 않으며, 머신 언러닝(Machine Unlearning)·정제 데이터 재학습·모델 교체는 목표·효과·검증 수준이 각각 다르므로 처리별 검증 범위를 밝히고, 제거 여부를 확인할 수 없는 부분은 잔여 위험으로 기록한다. 삭제 대상 데이터와 파생물, 모델에 학습된 영향, 조사·법적 보존 자료를 구분해 다룬다 | [AI Incident Response & Recovery 3.9 폐기와 퇴역](../../ai-security/ai-infrastructure-security/ai-incident-response-recovery.md#39-폐기와-퇴역), [ML Security in Practice 3.3 머신 언러닝](../../ai-security/ml-security/ml-security-in-practice.md#33-머신-언러닝) |

## 3. 다른 도메인과의 연결

세부 번호(예: 5.1.3, 5.7.2)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 파일럿판 Outline(2026-10-26 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 5.1.1 최소 권한·직무 분리 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.6 인가(Authorization)·접근 통제 | 운영 신원의 권한 크기와 조합 설계, 역할 충돌·승인 권한, 긴급 권한의 만료·회수 |
| 5.1.2 운영 역할 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.1 거버넌스·정책 | 모델·데이터 소유자, 서비스 중단 승인권자·경영진의 책임, 공급자 협조 책임의 배정 |
| 5.1.3 출시 요건 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.6 책임성·사람의 감독·감사, [Domain 1](domain-1-ai-concepts-and-security-fundamentals.md) 1.3 한계·성능 | 사람 개입(HITL(Human-in-the-Loop)) 지점과 운영 방식, 거부율·오류율의 정상 범위 |
| 5.1.5 구성 관리 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.2 보안 개발 수명주기·변경 관리 | 자동 업데이트를 포함한 변경 승인과 재평가 |
| 5.2.3 로그 무결성 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.6 책임성·사람의 감독·감사 | 기록의 신뢰성·접근 통제·보존 정책과 감사 가능성 |
| 5.2.4 텔레메트리 마스킹 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.2 개인정보·준수, 3.5 모델 수명주기 | 기록 속 개인정보의 최소화·삭제 요구 처리와 개인정보를 줄인 감사 기록(Audit Log) |
| 5.2.5·5.3 감시·탐지 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.5 모델 수명주기, 3.6 모델 기밀성(Confidentiality)·무결성·가용성(Availability) | 드리프트 감시, 모델 추출(Model Extraction)·자원 남용 탐지 |
| 5.3.2 접근·에이전시 오용 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.6 인가·접근 통제, 4.7 신원 수명주기·감사 | 과도한 에이전시와 신원별 사용량 감사 |
| 5.3.4 자산 무결성 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.3 학습 데이터, 3.6 모델 기밀성·무결성·가용성 | 오염·변조 탐지와 서명·해시 검증 |
| 5.4.1 노출 등록부 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.7 신원 수명주기·감사, [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.3 공급망·조달·출처 | 신원·권한 측면의 목록·상태 점검(신원 목록과 자산 목록은 관련되지만 같지 않음)과 구성요소·모델의 출처 목록 |
| 5.4.3 패치 관리 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.3 공급망·조달·출처 | 오픈소스 구성요소·모델의 출처와 갱신 경로, 취약점 식별·수정·검증 |
| 5.4.5 상태 지표 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.5 평가 결과 검증·보고 | 시험 결과와 지표의 해석, 자산 목록·분모의 완전성 |
| 5.5.1 사고 분류 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.1 위협 모델링(Threat Modeling)·인텔리전스 | 위협 분류와 공격 기법 체계(사고의 원인·영향·공격 여부는 별도 속성) |
| 5.5.2 에스컬레이션 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.5 제3자·공급망 위험 | 공급자 통지·조사 협조·증거 제공·복구 지원과 계약상 책임 |
| 5.5.3·5.7.2 격리·차단 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.2 인프라·플랫폼, 4.4 가드레일·통제 | 가용성 통제와 실행 한도를 사고 때 강화 |
| 5.5.4 에이전트 종료 | [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.5 식별·인증, 4.6 인가·접근 통제 | 위임 토큰 수명주기와 실행 시 인가로 사고 때 자격 증명 폐기·추가 행위 차단 |
| 5.5.5 조사 자료 보존 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.1 데이터 거버넌스, [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.3 공급망·조달·출처 | 관리 연속성과 증거 취급, 모델·데이터·이미지의 출처·계보 기록의 증거 보존 |
| 5.6.5 재도입 시험 | [Domain 6](domain-6-ai-threats-testing-and-lifecycle-management.md) 6.4 보안 시험·레드팀(Red Teaming), 6.6 완화 조치 검증 | 회귀·재현·보안 시험과 완화 효과 검증 |
| 5.7.1 복구 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.5 모델 수명주기, [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.2 인프라·플랫폼 | 롤백 경로, 비상 가속기 용량 |
| 5.7.4 사후 개선 | [Domain 2](domain-2-ai-governance-ethics-risk-and-compliance.md) 2.1 거버넌스·정책 | 개선 조치의 책임자·기한·위험 수용과 지속적 개선 |
| 5.7.5 폐기·언러닝 | [Domain 3](domain-3-ai-data-management-privacy-and-model-security.md) 3.2 개인정보·준수, 3.4 암호·데이터 보호, [Domain 4](domain-4-secure-ai-architecture-engineering-and-iam.md) 4.3 배포 파이프라인 | 삭제 요구 처리, 매체 삭제, 파이프라인의 언러닝·재학습 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 5.1 | 5 | 5 | 0 | 0 |
| 5.2 | 5 | 5 | 0 | 0 |
| 5.3 | 5 | 5 | 0 | 0 |
| 5.4 | 5 | 5 | 0 | 0 |
| 5.5 | 5 | 5 | 0 | 0 |
| 5.6 | 5 | 5 | 0 | 0 |
| 5.7 | 5 | 5 | 0 | 0 |
| 합계 | 35 | 35 | 0 | 0 |

모든 세부 목표가 지식베이스 문서로 연결된다. Outline의 human override baselines와 reject rate thresholds는 지식베이스의 출시 기준(사람 개입 기준, 거부율·오류율 한계)에 대응하며, 이 페이지에서 용어를 먼저 정의하고 연결했다.

## 관련 문서

- [ISC2 AI Security](README.md) — 도메인 목록과 맵 읽는 법
- [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md), [Security Operations](../../security-fundamentals/security-operations/README.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md)

## 출처

- ISC2, AI Security Pilot Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
