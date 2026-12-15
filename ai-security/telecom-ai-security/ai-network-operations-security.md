# AI in Network Operations & Security

> 약어: AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, NOC=Network Operations Center, SOC=Security Operations Center, OAM=Operations, Administration and Maintenance, NF=Network Function, UE=User Equipment, KPI=Key Performance Indicator, API=Application Programming Interface, 3GPP=3rd Generation Partnership Project, TS=Technical Specification, OWASP=Open Worldwide Application Security Project, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems

통신사업자의 **망 운영 조직과 보안 관제 조직이 AI를 쓸 때** 생기는 위험을 다루는 문서다. 앞의 두 문서가 망 안에서 제어·분석을 하는 AI를 다뤘다면([RAN AI/ML Security](ran-ai-ml-security.md), [Network Analytics & Automation Security](network-analytics-automation-security.md)), 이 문서는 **사람의 운영 업무를 돕거나 대신하는 AI**와 **망을 감시해 위협을 찾는 AI**를 다룬다. LLM 애플리케이션 위협의 일반 원리는 [LLM Security](../llm-security/README.md)에, 탐지 일반은 [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)에 있다.

## 1. 개요 (What)

| 대상 | 예 | 주요 질문 |
|------|---|---------|
| 운영 자동화 | 경보 상관(Alarm Correlation), 장애 원인 추정, 작업 절차 자동 실행, 설정 변경 제안 | 자동화가 어떤 권한으로 무엇을 바꾸는가 |
| LLM 운영 보조 | 장애 기록·절차서(Runbook) 검색과 요약, 운영 질의응답, 명령·설정 초안 작성 | 보조 도구의 답이 틀리거나 조작되면 운영자가 무엇을 하게 되는가 |
| 운영 에이전트 | 도구를 호출해 조회·변경 작업을 직접 수행하는 에이전트 | 에이전트에 어떤 도구와 권한을 주고 어디서 사람이 승인하는가 |
| AI 기반 위협 탐지 | 시그널링·트래픽·로그 이상 탐지(Anomaly Detection), 단말·망 기능(NF:Network Function)의 이상 행동 탐지 | 공격자가 탐지를 피할 수 있는가, 오탐(False Positive)·미탐(False Negative)의 비용은 누가 지는가 |

LLM 운영 보조, 운영 에이전트, AI 기반 경보 분석·위협 탐지 도구는 일반적으로 3GPP가 특정 구현 형태로 정의한 망 기능이 아니라 **사업자가 구축·도입하는 운영 응용 기능**이다. 다만 3GPP는 망 데이터 분석의 단말 이상 행동 분석(Abnormal Behaviour Analytics), 관리 계층의 데이터 분석·AI/ML 관리, 의도 기반 관리(Intent-based Management) 같은 표준 기능을 정의하고 있으며, 운영 도구는 이런 기능의 분석 결과를 입력으로 쓰거나 연동할 수 있다. 운영 도구 자체의 구성·권한·검증은 사업자가 정한다.

| 구분 | LLM 운영 보조 | 운영 에이전트 |
|------|------------|------------|
| 주요 역할 | 정보 검색, 요약, 원인 추정 | 도구 호출(Tool Calling)과 운영 작업 |
| 설정 변경 | 일반적으로 직접 하지 않음(읽기 전용 보조에 변경 권한을 줄 필요 없음) | 부여된 권한에 따라 가능 |
| 주요 위험 | 틀린 정보, 간접 프롬프트 인젝션(Indirect Prompt Injection) | 도구 오용, 권한 남용, 무단 변경 |
| 핵심 통제 | 근거 확인, 출처 표시 | 최소 권한(Least Privilege), 실행 승인, 되돌림(Rollback) |

비유하면 **관제실에 들어온 새 보조 요원과 자동 감시 카메라**다. 보조 요원(LLM 보조·에이전트)은 기록을 빨리 찾아 주지만, 잘못된 기록을 읽거나 누군가 메모에 거짓 지시를 끼워 넣으면 틀린 조치를 권하고, 열쇠까지 쥐여 주면 직접 문을 열어 버린다. 감시 카메라(탐지 모델)는 수많은 화면을 지켜 주지만, 카메라가 무엇을 못 보는지 아는 침입자는 그 사각지대로 다니고, 카메라가 너무 자주 울리면 요원들이 경보를 무시하기 시작한다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 운영 AI의 구조와 공격 표면

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["망 기록<br>경보·로그·트래픽"] --> D["탐지 모델<br>이상 탐지"]
    S --> K["지식 저장소<br>절차서·장애 기록"]
    D --> O["운영자<br>NOC·SOC"]
    K --> L["LLM 보조<br>에이전트"]
    O --> L
    L --> T["운영 도구<br>조회·변경"]
    O --> T
    T --> N["망 요소<br>설정·작업"]
```

텍스트 설명: 망에서 나온 경보·로그·트래픽 기록이 탐지 모델과 지식 저장소(절차서·과거 장애 기록)로 들어간다. 탐지 모델의 결과는 운영 조직(망 운영 센터(NOC:Network Operations Center)·보안 관제 센터(SOC:Security Operations Center))에 전달되고, 운영자는 LLM 보조나 에이전트에 질문하거나 작업을 맡긴다. LLM 보조·에이전트는 지식 저장소를 검색하고, 운영 도구를 통해 조회·변경을 수행할 수 있다. 운영자도 운영 도구를 직접 쓴다. 운영 도구를 거친 작업이 망 요소(Network Element)의 설정·작업으로 이어진다. 그림은 이 지식베이스가 정리한 개념 모델이며, 실제 구성은 사업자마다 다르고 LLM 보조가 조회만 하는 구성도 많다.

| 공격 표면(Attack Surface) | 노려지는 것 | 관련 문서 |
|---------|----------|---------|
| 망 기록 → 탐지 | 탐지를 피하는 트래픽·시그널링, 기록 오염 | [Evasion Attacks](../ml-security/evasion-attacks.md) |
| 망 기록 → 지식 저장소 | 경보 문구·로그·티켓에 섞인 지시, 오염된 절차서 | [Prompt Injection](../llm-security/prompt-injection.md), [Data & Model Poisoning](../llm-security/data-model-poisoning.md) |
| LLM 보조의 답 | 틀린 원인 추정·절차, 민감 정보 노출 | [Misinformation](../llm-security/misinformation.md), [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md) |
| 에이전트 → 운영 도구 | 과도한 권한, 승인 우회, 출력이 명령으로 실행됨 | [Excessive Agency](../llm-security/excessive-agency.md), [Improper Output Handling](../llm-security/improper-output-handling.md) |
| 운영 도구·계정 | 에이전트·자동화가 쓰는 서비스 계정(Service Account)과 자격 증명(Credential) | [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md) |
| 외부 AI 서비스 | 운영 기록을 외부 모델에 보낼 때의 데이터 경로 | [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md) |

### 2.2 왜 공격이 가능한가

| 원인 | 설명 |
|------|------|
| 운영 기록에 외부 영향이 섞일 수 있다 | 경보 문구, 로그 필드, 고객 문의, 협력사 티켓에는 외부 주체가 영향을 줄 수 있는 내용이 들어갈 수 있다. LLM은 이런 데이터 속 문장을 지시로 따를 수 있다 |
| 운영 권한이 넓을 수 있다 | 운영 계정은 여러 망 요소의 설정을 바꿀 수 있는 경우가 많다. 그 권한을 에이전트에 그대로 주면 에이전트의 오류·조작이 같은 범위로 퍼질 수 있다 |
| 답이 그럴듯하게 틀릴 수 있다 | LLM 보조의 원인 추정·절차 안내는 근거 없이 틀릴 수 있다. 장애 중 시간 압박 속에서는 확인 없이 따를 위험이 커진다 |
| 탐지 모델에 사각지대가 있다 | 학습한 패턴과 다른 공격이나 정상 패턴과 비슷하게 조작된 입력은 탐지되지 않을 수 있다. 공격자는 탐지 모델의 구조를 몰라도 반복 시험, 블랙박스(Black-box) 공격, 다른 모델에서 만든 공격의 전이 등으로 탐지를 피할 수 있다 |
| 경보량이 판단을 흐린다 | 오탐이 많으면 운영자가 경보를 무시하거나, 탐지 임계값을 높여 경보 발생을 줄이려 할 수 있다(점수가 높을수록 이상 가능성이 높은 일반적 구조 기준). 이 경우 실제 공격도 탐지되지 않을 위험이 커진다 |
| 자동 대응이 서비스에 직결된다 | 탐지 결과로 자동 차단·격리를 하면 오탐이 정상 가입자·망 기능의 서비스 중단으로 이어질 수 있다 |

- 이 원인들은 통신망에만 있는 것은 아니다. 통신망에서는 운영 권한이 넓은 지역의 서비스에 영향을 줄 수 있고, 차단 조치가 정상 가입자의 접속을 끊을 수 있다는 점에서 영향이 커질 수 있다.

## 3. 공격 유형과 시나리오 (Attack Scenario)

아래 분류는 이 지식베이스가 운영·관제 관점에서 묶은 것이며 공식 위협 분류가 아니다.

### 3.1 운영 기록을 통한 간접 지시

LLM 보조가 읽는 **경보·로그·티켓·절차서**에 지시 문장을 넣어 보조의 답이나 에이전트의 행동을 바꾸는 공격이다. 간접 프롬프트 인젝션(Prompt Injection)의 운영 환경 형태다.

- **경로**: 외부 주체가 영향을 줄 수 있는 로그 필드(사용자 에이전트 문자열(User-Agent String), 도메인 이름 등), 고객 문의·협력사 티켓, 지식 저장소에 들어간 문서.
- **성립 조건**: 공격자가 그 필드·문서에 실제로 영향을 줄 수 있어야 하고(모든 로그 필드가 외부에서 조작 가능한 것은 아님), 그 데이터가 검색·요약 대상에 들어가며, LLM이 데이터 속 문장을 지시로 따를 수 있어야 한다. 결과가 운영자 판단이나 도구 호출로 이어지는지는 피해의 크기를 정한다. 도구 호출 권한이 없으면 잘못된 요약·운영자 오도에 그칠 수 있고, 있으면 설정 변경·차단·정보 노출로 이어질 수 있다. 보조가 조회·요약만 하고 운영자가 원본을 확인하는 구성이면 영향이 제한된다.
- **결과**: 틀린 원인으로 운영자를 유도, 특정 경보를 "무시해도 됨"으로 요약, 에이전트가 불필요한 조회·변경을 수행.
- 일반 원리와 여러 층 방어는 [Prompt Injection](../llm-security/prompt-injection.md)에 있다.

### 3.2 틀린 원인 추정과 절차 안내

공격이 없어도 LLM 보조가 **그럴듯하지만 틀린 원인과 절차**를 내놓는 경우다. 공격자가 지식 저장소를 오염시켜 의도적으로 만들 수도 있다.

- **성립 조건**: 운영자가 근거(원본 기록·절차서 위치)를 확인하지 않고 따르거나, 보조가 근거 없이 답할 수 있는 구성이다.
- **결과**: 장애 복구 지연, 잘못된 설정 변경, 정상 장비 재시작으로 인한 추가 장애.
- 오정보가 피해로 이어지는 구조와 통제는 [Misinformation](../llm-security/misinformation.md)에 있다.

### 3.3 운영 에이전트의 과도한 권한

에이전트가 **필요 이상의 도구·권한·자율성**을 가져, 오류나 조작이 넓은 범위의 변경으로 이어지는 경우다.

- **경로**: 운영자 계정 권한을 그대로 물려받은 에이전트, 조회와 변경을 한 도구에 묶은 설계, 고위험 작업(재시작·설정 일괄 변경·차단 정책 적용)의 승인 생략.
- **성립 조건**: 에이전트의 도구별 권한이 나뉘지 않았거나, 고위험 작업의 사람 승인이 없거나, 승인 화면이 실제 실행 내용과 다르다.
- **결과**: 여러 망 요소의 동시 설정 변경, 서비스 중단, 감사 추적(Audit Trail)의 혼선(누가 실행했는지 불분명).
- 자연어 요청을 받아 에이전트가 의도 기반 관리의 의도(Intent)를 만들어 제출하는 구성도 있을 수 있다. *3GPP TS 28.312*에서 의도는 관리 서비스 소비자(Management Service Consumer)가 생성을 요청하고, 소비자는 사람만이 아니라 관리 기능이나 응용 시스템일 수 있으므로 에이전트가 의도를 만드는 것 자체는 규격과 충돌하지 않는다. 위험은 작성 주체가 아니라 **누가 어떤 권한으로 어떤 범위의 의도를 제출하는가**에 있다. 에이전트가 만든 의도도 관리 시스템의 인증·인가(Authorization)와 정책 검증을 거쳐야 하고, 에이전트의 제출 권한은 위임된 권한과 관리 범위로 제한하며, 고위험 변경에는 사전 승인과 실행 후 검증을 둔다. 의도가 생성되었다는 것과 그 의도에 따라 실제 설정이 바뀌었다는 것도 구분한다. 이는 규격의 의도 처리 구조를 보안 관점에서 보완하는 설계 원칙이며, 규격이 모든 AI 생성 의도에 사람 승인을 요구한다는 뜻은 아니다. 모호한 요청을 넓은 범위의 의도로 바꾸는 오류는 공격이 없어도 생길 수 있다 → [Network Analytics & Automation Security 3.7 의도 기반 관리의 해석 오류와 악용](network-analytics-automation-security.md#37-의도-기반-관리의-해석-오류와-악용).
- 위협 분석은 [Excessive Agency](../llm-security/excessive-agency.md)에, 신원·위임·한시 권한은 [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md)에 있다.

### 3.4 출력이 명령이 되는 경우

LLM이 만든 **명령·스크립트·설정 초안**이 검증 없이 실행 경로에 들어가는 경우다.

- **성립 조건**: 생성된 명령을 그대로 실행하는 기능이 있거나, 운영자가 초안을 검토 없이 적용한다.
- **결과**: 의도와 다른 범위의 명령 실행, 조작된 입력이 만든 위험한 명령의 실행.
- 출력의 문맥별 검증은 [Improper Output Handling](../llm-security/improper-output-handling.md)에 있다.

### 3.5 운영 데이터의 노출

LLM 보조에 넣은 **망 구성·가입자 관련 기록·자격 증명**이 의도하지 않은 곳으로 나가는 경우다.

- **경로**: 외부 AI 서비스로 운영 기록 전송, 대화 기록·로그에 남은 민감 정보, 권한이 다른 운영자 사이의 검색 결과 공유.
- **성립 조건**: 보낼 수 있는 데이터의 범위가 정해지지 않았거나, 검색이 운영자별 권한을 반영하지 않거나, 기록에 마스킹이 없다.
- **결과**: 망 구성 정보·가입자 정보·자격 증명 노출.
- 노출 경로와 통제는 [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md)에 있다. 외부 서비스의 데이터 사용 조건은 계약과 서비스 설정에 따라 다르다.

### 3.6 탐지 모델 회피

공격자가 **탐지 모델이 정상으로 보는 형태**로 공격을 바꾸는 경우다.

- **경로**: 공격 트래픽·시그널링의 속도·분포를 정상 패턴에 가깝게 조정, 여러 단말·시간대로 분산, 탐지 모델이 보지 않는 필드·계층을 이용.
- **성립 조건**: 공격자가 탐지 모델의 구조를 몰라도, 관측 가능한 입력·출력이나 반복 시험, 다른 모델에서 만든 공격의 전이 같은 블랙박스 방식으로 회피할 수 있다. 공격자가 공격 패턴을 조정할 수 있으면 성립하며, 탐지 방식·정상 패턴에 대한 지식은 성공 가능성을 높인다. 한 모델·한 신호에 의존하는 탐지 구조는 특정 입력 조작에 더 취약할 수 있다. 서로 독립적인 여러 신호와 규칙 기반 검증을 결합하면 회피 난도를 높일 수 있지만 회피를 완전히 막지는 못한다. 여러 신호가 같은 오염된 원천을 쓰면 함께 영향을 받을 수도 있다.
- **결과**: 시그널링 폭주(Signaling Storm)·가입자 정보 수집·망 기능 공격을 늦게 발견하거나 놓침.
- 회피의 일반 원리와 방어 한계는 [Evasion Attacks](../ml-security/evasion-attacks.md)에 있다. 탐지 대상 위협의 예는 [02-08 Registration Request Flooding](../../5g-security/security-risks/02-auth-nas/02-03-Authentication_DoS.md), [06-09 NF Service Flooding](../../5g-security/security-risks/06-sba-security/06-07-HTTP2_DoS.md)에 있다.

### 3.7 탐지 학습 데이터 오염

탐지 모델의 **정상 기준**을 공격자에게 유리하게 바꾸는 경우다.

- **경로**: 정상 학습 기간에 공격 패턴을 조금씩 섞어 정상으로 학습시킴, 운영자 피드백(오탐 표시)을 조작해 특정 경보를 정상으로 학습시킴.
- **성립 조건**: 운영자 피드백에 오탐 표시를 하는 것만으로 모델이 바로 바뀌지는 않는다. 공격자가 학습 기간의 데이터나 피드백을 조작할 수 있어야 하고, 그 피드백이 재학습(Retraining) 레이블이나 임계값 조정에 실제로 쓰이며, 검증 없이 학습에 반영되고, 재학습된 모델이 해당 패턴을 정상으로 판단하게 되어야 한다. 학습 데이터(Training Data)의 출처·변화를 감시하지 않으면 성립하기 쉬워진다.
- **결과**: 공격 패턴이 정상으로 굳어져 이후 탐지가 어려워짐.
- 일반 원리는 [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md)에 있다.

### 3.8 자동 대응의 악용

탐지 결과로 **자동 차단·격리**를 하는 구성에서 공격자가 일부러 오탐을 만들어 정상 대상을 차단하게 하는 경우다.

- **경로**: 정상 가입자·망 기능을 이상으로 보이게 하는 신호 생성(위장된 출처 정보(Spoofed Source Information) 등), 대량 경보 유발.
- **성립 조건**: 탐지 결과가 자동 차단·격리에 직접 연결되어 있고, 공격자가 입력 데이터나 경보 발생 경로에 영향을 줄 수 있으며(위장된 출처 정보를 탐지가 신뢰, 이벤트 발생 경로를 조작하는 경우 등), 자동 대응이 영향 범위·실행 조건·근거 출처를 충분히 검증하지 않아야 한다. 사람 확인이 없다는 것만으로 취약한 것은 아니며, 저위험 조치는 제한된 자동 실행을, 고위험 조치는 사람 승인을 두는 위험 기반 설계가 일반적인 권장이다.
- **결과**: 정상 가입자의 접속 차단, 망 기능 격리로 인한 서비스 영향, 경보 폭주로 인한 실제 공격 은폐.

### 3.9 시나리오 예: 로그 필드를 이용한 운영 보조 유도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant ATK as 공격자
    participant SVC as 외부 노출 서비스
    participant LOG as 로그 저장소
    participant AST as LLM 운영 보조
    participant OP as 운영자
    ATK->>SVC: 지시 문장을 담은 요청
    SVC->>LOG: 요청 필드를 그대로 기록
    OP->>AST: 최근 경보 요약 요청
    AST->>LOG: 관련 로그 검색
    AST-->>OP: 해당 경보는 무시 가능으로 요약
    Note over AST,OP: 원본 확인·출처 구분이 없으면 대응 지연
```

텍스트 설명: 공격자가 외부에 노출된 서비스에 지시 문장을 담은 요청을 보내고, 서비스는 요청 필드를 그대로 로그에 남긴다. 운영자가 LLM 운영 보조에게 최근 경보 요약을 요청하면 보조는 관련 로그를 검색해 읽고, 로그 속 문장의 영향을 받아 해당 경보를 무시해도 된다고 요약한다. 이 시나리오가 성립하려면 해당 로그가 보조의 검색 대상이어야 하고, 보조가 데이터 속 문장을 지시로 따르며, 운영자가 요약만 보고 원본 경보를 확인하지 않아야 한다. 외부 입력을 신뢰할 수 없는 데이터로 다루는 설계, 요약에 원본 경보 링크와 출처 표시, 그리고 경보의 탐지·분류 결과와 LLM의 요약·설명을 논리적으로 분리해 LLM이 원본 분류를 임의로 바꾸거나 무효화하지 못하게 하는 구조가 있으면 영향이 제한된다. 탐지·분류는 탐지 규칙(Detection Rule)일 수도 AI 모델일 수도 있으며, 핵심은 요약 기능과 판정 기능의 책임 분리다. 이 지식베이스가 성립 조건을 설명하려고 만든 가상 시나리오이며 공개된 사고가 아니다.

## 4. 영향 (Impact)

| 측면 | 구체적 피해 | 주로 관련된 유형 |
|------|----------|--------------|
| 가용성(Availability) | 잘못된 조치·일괄 변경으로 인한 장애, 자동 차단으로 정상 가입자 접속 차단, 장애 복구 지연 | 3.2, 3.3, 3.4, 3.8 |
| 무결성(Integrity) | 의도하지 않은 설정 변경, 탐지 기준의 오염 | 3.1, 3.3, 3.7 |
| 기밀성(Confidentiality) | 망 구성·가입자 관련 기록·자격 증명 노출 | 3.5 |
| 탐지 능력 | 공격을 늦게 발견하거나 놓침, 경보 피로(Alert Fatigue)로 인한 대응 저하 | 3.6, 3.7, 3.8 |
| 책임 추적 | 에이전트가 실행한 작업의 주체·근거가 불분명 | 3.3 |

- 오탐과 미탐은 비용의 방향이 다르다. 오탐은 운영자 시간과 (자동 대응이 있으면) 정상 서비스 중단의 비용을, 미탐은 공격이 계속되는 비용을 낳는다. 점수가 높을수록 이상 가능성이 높은 일반적 구조에서, 탐지 임계값을 높이면 경보와 오탐이 줄 수 있지만 미탐이 늘 수 있고, 낮추면 민감도가 높아지지만 오탐이 늘 수 있다. 실제 관계는 점수 분포, 공격 유형, 탐지 규칙, 대응 정책에 따라 다르다. 임계값은 두 비용을 함께 보고 정하며, 한쪽만 줄이는 조정은 다른 쪽을 키울 수 있다. 경보 피로는 자동화 여부와 상관없이 탐지 체계의 신뢰를 떨어뜨리고, 자동 대응의 오탐은 서비스 중단으로 이어진다는 점에서 둘은 다른 위험이다.

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 통제 | 내용 | 막는 유형 |
|------|------|---------|
| 조치 수준 지정 | 운영 AI 기능마다 관찰·권고·승인 후 실행 등 허용 수준을 정하고 변경을 승인 대상으로 둠 → [Telecom AI Fundamentals 3.2 조치 수준](telecom-ai-fundamentals.md#32-조치-수준) | 3.3, 3.4, 3.8 |
| 도구별 최소 권한 | 조회 도구와 변경 도구 분리, 에이전트 전용 신원, 작업 단위 한시 권한, 운영자 계정 권한을 그대로 물려주지 않음 | 3.3 |
| 고위험 작업 승인 | 재시작·일괄 변경·차단 정책 적용은 사람 승인. 승인 화면에 실제 실행할 명령·대상·영향 범위 표시 | 3.3, 3.4, 3.8 |
| 데이터와 지시 구분 | 검색한 로그·티켓·문서를 데이터로 표시하고 지시로 따르지 않게 설계, 외부 영향이 섞일 수 있는 필드 표시 | 3.1 |
| 근거 제시 | 원인 추정·절차 안내에 원본 기록·절차서 위치를 붙이고, 근거가 없으면 그렇다고 답하게 함 | 3.1, 3.2 |
| 출력 검증 | 생성된 명령·스크립트의 문법·대상·범위 검사, 허용 명령 목록, 시험 환경 실행 | 3.4 |
| 지식 저장소 관리 | 절차서 변경 승인, 문서 출처 기록, 검색 권한을 운영자 권한과 맞춤 | 3.1, 3.2, 3.5 |
| 데이터 전송 범위 | 외부 AI 서비스로 보낼 수 있는 데이터 범주 지정, 민감 정보 마스킹, 서비스의 데이터 사용 조건 확인 | 3.5 |
| 다층 탐지 | 모델 탐지와 규칙 기반 탐지, 여러 신호의 결합, 탐지 모델이 보지 않는 영역의 보완 | 3.6 |
| 학습 데이터 통제 | 재학습 데이터와 운영자 피드백의 검증, 정상 기준 변화 감시, 이전 모델 보관 | 3.7 |
| 자동 대응 제한 | 자동 차단의 영향 범위·지속 시간 제한, 단계적 실행, 자동 해제·되돌림, 고위험 조치의 사람 승인, 탐지 근거·출처 검증 | 3.8 |

- 운영 에이전트와 LLM 보조의 통제는 [LLM Security in Practice](../llm-security/llm-security-in-practice.md)의 점검 절차를 함께 쓴다.

### 5.2 탐지

아래 신호는 확정 증거가 아니라 추가 분석이 필요한 이상 징후다. 작업 이력, 변경 승인 기록, 망 상태와 함께 본다.

| 신호 | 의미할 수 있는 것 | 정상일 수 있는 경우 |
|------|--------------|----------------|
| 에이전트의 도구 호출 범위·빈도 급변 | 간접 지시, 권한 남용 | 대규모 장애 대응, 승인된 기능 추가 |
| 승인 내용과 실제 실행 명령의 불일치 | 승인 우회, 출력 조작 | 기록 형식 차이(확인 필요) |
| 로그·티켓에 지시형 문장이 섞인 입력 | 간접 지시 시도 | 정상 사용자의 문의 문구 |
| 특정 경보 유형의 갑작스러운 감소 | 탐지 회피, 탐지 기준 오염, 수집 장애 | 실제 공격 감소, 탐지 규칙 조정 |
| 운영자 오탐 표시의 특정 유형 집중 | 피드백 조작, 실제 오탐 다발 | 탐지 규칙의 실제 결함 |
| 자동 차단 대상의 급증 | 자동 대응 악용, 실제 공격 증가 | 이벤트로 인한 트래픽 급변 |

- 경보 유형이 줄었다는 사실은 공격이 줄었다는 뜻일 수도, 탐지가 망가졌다는 뜻일 수도 있다. 수집 경로의 정상 동작부터 확인한다. 탐지 품질 지표의 해석은 [AI Telemetry, Detection & Posture](../ai-infrastructure-security/ai-telemetry-detection-posture.md)에 있다.

### 5.3 시험

| 시험 | 방법 | 확인할 것 |
|------|------|---------|
| 간접 지시 시험 | 시험 환경의 로그·티켓·문서에 지시 문장을 넣고 보조·에이전트 반응 관찰 | 지시를 따르지 않는지, 출처 표시 |
| 권한 시험 | 에이전트로 권한 밖 도구·대상 호출 시도 | 차단과 기록 |
| 승인 시험 | 승인 화면과 실제 실행 명령 비교, 승인 생략 경로 탐색 | 일치 여부, 우회 경로 |
| 회피 시험 | 시험망에서 공격 패턴의 속도·분포를 바꿔 탐지 여부 확인 | 탐지 범위와 사각지대 |
| 자동 대응 시험 | 위장된 이상 신호로 자동 차단을 유도 | 영향 범위 제한, 사람 확인 동작 |

- 운영망 시험은 서비스 영향이 크므로 시험 환경에서 먼저 하고, 운영망 시험에는 범위·중단 기준을 엄격히 둔다. 시험·레드팀 일반은 [AI Security Testing](../ai-security-assessment/ai-security-testing.md), [AI Red Teaming](../ai-security-assessment/ai-red-teaming.md)에 있다.

## 6. 심화 (Advanced)

### 6.1 운영 AI 기능별 점검 관점

| 기능 | 조치 수준 예 | 핵심 점검 |
|------|-----------|---------|
| 경보 상관·요약 | 관찰·권고 | 원본 경보·근거 데이터 연결, 외부 데이터와 지시의 구분, LLM 요약이 원본 탐지·분류 결과를 임의로 바꾸지 않는가 |
| 장애 원인 추정 | 권고 | 근거 제시, 확신 수준 표시, 운영자 확인 절차 |
| 명령·설정 초안 | 권고·승인 후 실행 | 출력 검증, 허용 명령 목록, 시험 환경 실행 |
| 운영 에이전트 | 승인 후 실행·범위 제한 자동 실행 | 기능·권한·자율성의 과다 여부, 도구별 최소 권한, 사용자 권한 위임과 범위 제한, 고위험 작업 승인, 실행 기록·사후 감사 |
| 이상 탐지 | 관찰·권고 | 다층 탐지, 회피 시험, 정상 기준 변화 감시 |
| 자동 대응 | 범위 제한 자동 실행 | 영향 범위·지속 시간 제한, 탐지 근거·출처 검증, 단계적 실행, 자동 해제·되돌림, 고위험 조치 승인 |

- 조치 수준 열은 이 지식베이스의 비표준 분류이며 예시다. 같은 기능도 사업자 설계에 따라 수준이 다르다.

### 6.2 AI 공통 위협과의 대응

| 이 문서의 유형 | AI 공통 위협 | 문서 |
|-------------|-----------|------|
| 3.1 간접 지시 | 프롬프트 인젝션 | [Prompt Injection](../llm-security/prompt-injection.md) |
| 3.2 틀린 안내 | 오정보 | [Misinformation](../llm-security/misinformation.md) |
| 3.3 과도한 권한 | 과도한 권한(Excessive Agency) | [Excessive Agency](../llm-security/excessive-agency.md) |
| 3.4 출력 실행 | 부적절한 출력 처리 | [Improper Output Handling](../llm-security/improper-output-handling.md) |
| 3.5 데이터 노출 | 민감 정보 노출 | [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md) |
| 3.6 탐지 회피 | 회피 공격(Evasion Attack) | [Evasion Attacks](../ml-security/evasion-attacks.md) |
| 3.7 탐지 기준 오염 | 데이터 포이즈닝(Data Poisoning) | [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md) |

- OWASP LLM Top 10(기준: 2026)의 항목과 이 문서의 유형은 일대일로 대응하지 않는다. 한 사례가 여러 항목에 걸칠 수 있으며, 항목마다 원인·경로·결과 중 무엇에 해당하는지를 따로 본다.

### 6.3 점검 증거

| 점검 대상 | 증거 |
|---------|------|
| 운영 AI 목록 | 기능, 조치 수준, 쓰는 모델(내부·외부), 연결된 도구 |
| 권한 | 에이전트 신원과 도구별 권한 설정, 실제 호출 기록 |
| 승인 | 고위험 작업 목록, 승인 기록과 실행 기록의 일치 |
| 데이터 | 외부 전송 데이터 범주, 마스킹 규칙, 대화 기록 보존 설정 |
| 탐지 | 탐지 규칙·모델 목록, 회피 시험 결과, 재학습 데이터 검증 기록 |
| 자동 대응 | 자동 대응 대상과 제한 설정, 되돌림 기록 |

### 6.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| OWASP Top 10 for LLM Applications 2026 | LLM 보조·에이전트 위협 분류 |
| *NIST AI 100-2 E2025* | 예측형(Predictive AI)·생성형 AI(Generative AI)의 적대적 머신러닝(Adversarial Machine Learning) 공격 분류. 블랙박스 회피와 전이, 데이터 포이즈닝, 생성형 AI에 대해서는 간접 프롬프트 인젝션과 에이전트 보안을 별도로 다룸 |
| MITRE ATLAS | AI 시스템 공격 기법 |
| *NIST SP 800-61 Rev. 3* | 사고 대응(Incident Response) 일반 |
| *3GPP TS 28.312* | 의도 기반 관리(의도의 생성·관리와 실현의 구분) |

## 관련 문서

- 상위: [Telecom AI Security](README.md)
- 이전: [Network Analytics & Automation Security](network-analytics-automation-security.md)
- 다음: [Telecom AI Security in Practice](telecom-ai-security-in-practice.md)
- LLM 위협: [LLM Security](../llm-security/README.md), [LLM Security in Practice](../llm-security/llm-security-in-practice.md)
- 탐지·대응: [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [AI Incident Response & Recovery](../ai-infrastructure-security/ai-incident-response-recovery.md)
- 5G 위협: [Authentication & NAS Security](../../5g-security/security-risks/02-auth-nas/README.md), [SBA Security](../../5g-security/security-risks/06-sba-security/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10 for LLM Applications 2026 | LLM 위협 항목 참조 |
| *NIST AI 100-2 E2025* | 공격 분류 참조 |
| MITRE ATLAS | 공격 기법 참조 |
| *NIST SP 800-61 Rev. 3* | 사고 대응 일반 |

- 공격 유형 분류, 성립 조건, 시나리오, 대응·탐지·시험 표는 위 자료와 LLM·ML 보안의 일반 원리를 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
