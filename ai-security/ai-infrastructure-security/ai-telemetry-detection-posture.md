# AI Telemetry, Detection & Posture

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, API=Application Programming Interface, RAG=Retrieval-Augmented Generation, SIEM=Security Information and Event Management, SOAR=Security Orchestration, Automation and Response, UEBA=User and Entity Behavior Analytics, CVE=Common Vulnerabilities and Exposures, NIST=미국 국립표준기술연구소, SP=Special Publication, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, ATT&CK=Adversarial Tactics, Techniques, and Common Knowledge

AI 시스템에서 **무엇을 기록하고, 기록을 어떻게 보호하며, 그 기록으로 무엇을 탐지하고, 취약점(Vulnerability)·구성·노출 상태를 어떻게 관리하는지** 설명하는 문서다. 로그 설계·상관 분석(Correlation Analysis)·탐지의 일반 원리는 [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)에, 클라우드 기록은 [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md)에, AI 운영 활동의 요약은 [Security Operations in Practice 3.4 AI 시스템 운영](../../security-fundamentals/security-operations/security-operations-in-practice.md#34-ai-시스템-운영)에 있다. 위협별 탐지 신호는 [LLM Security](../llm-security/README.md)의 각 문서 "5.2 탐지"에 있다. 이 문서는 그 위에서 **AI 텔레메트리의 종류와 수집 수준, 마스킹, 무결성(Integrity), 상관, 런타임 탐지, 구성·취약점·노출 관리(Exposure Management)**를 이어 준다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

**AI 텔레메트리(AI Telemetry)** 는 AI 시스템이 동작하면서 남기는 기록이다. 일반 애플리케이션 로그(요청·인증·오류)에 더해 **프롬프트·출력, 검색 결과, 도구 호출(Tool Calling), 에이전트 단계, 토큰 사용량, 가드레일(Guardrail) 판정, 모델·구성 버전**이 들어간다. 이 기록은 공격 탐지와 사고 조사에 필요하지만, 동시에 **사용자가 입력한 민감 정보를 담는 새로운 유출 경로**이기도 하다.

비유하면 **비행기의 비행 기록 장치와 관제탑**이다. 기록 장치가 없으면 사고 원인을 알 수 없고, 관제(탐지)가 없으면 이상 비행을 늦게 안다. 그러나 조종실 대화를 모두 녹음해 누구나 듣게 하면 그 녹음이 새 문제가 된다. 무엇을 얼마나 남기고 누가 볼 수 있게 할지를 먼저 정한다.

| 질문 | 절 |
|------|:---:|
| AI에서는 무엇이 기록되는가? | [2.1](#21-ai-텔레메트리의-종류) |
| 얼마나 자세히 남기는가? | [2.2](#22-수집-수준과-흐름) |
| 어디서 어떻게 모으는가? | [3.1](#31-수집-위치와-상관-키) |
| 기록 속 민감 정보는? | [3.2](#32-개인정보-보호-마스킹) |
| 기록이 바뀌지 않았음을 어떻게 보이는가? | [3.3](#33-로그-무결성과-증거) |
| AI 이벤트를 다른 이벤트와 어떻게 잇는가? | [3.4](#34-이벤트-상관) |
| 운영 중 무엇을 탐지하는가? | [3.5](#35-런타임-탐지-신호) |
| AI로 보안 운영을 돕는다면? | [3.6](#36-ai를-활용한-보안-운영) |
| 구성 변경과 드리프트(Drift)는? | [3.7](#37-구성-관리와-드리프트) |
| 취약점과 패치는? | [3.8](#38-취약점과-패치-관리) |
| 노출과 상태는 어떻게 관리하는가? | [3.9](#39-노출-목록과-상태-관리) |

## 2. 배경 / 원리 (Why & How)

### 2.1 AI 텔레메트리의 종류

| 종류 | 예 | 보안 가치 | 민감도·주의 |
|------|----|---------|-----------|
| 입력·프롬프트 | 사용자 입력, 시스템 지시(System Instruction) 버전, 첨부 파일 식별자 | 인젝션 시도·남용 조사 | 개인정보·기밀이 섞이기 쉬움 |
| 출력·완성 | 응답 본문, 차단 여부, 길이 | 민감 정보 노출·정책 위반 확인 | 입력과 같은 수준의 민감도 |
| 검색 | 검색 질의, 반환된 문서 식별자·출처, 권한 필터 결과 | 권한 밖 문서 반환·오염 문서 추적 | 문서 내용 자체를 남기면 원문 사본이 됨 |
| 임베딩 요청 | 요청 주체, 대상 컬렉션, 건수 | 대량 수집·색인 변경 탐지 | 특정 모델·데이터·공격 조건에서 벡터에서 원문이나 민감 정보가 복원될 수 있어 일반 로그와 같게 다루지 않음 |
| 도구 호출 | 도구 이름, 인자 요약, 결과 상태, 실행 신원(Identity) | 과도한 권한 사용·이상 실행 탐지 | 인자에 비밀·개인정보가 들어갈 수 있음 |
| 에이전트 단계 | 계획·단계 수, 승인 요청과 결과, 중단 사유 | 루프·자율성 남용 확인 | 중간 사고 과정 기록은 양이 많음 |
| API 트래픽 | 인증 주체, 키 식별자, 요청 수, 토큰 수, 지연, 오류 | 키 탈취·남용·추출 시도 | 키 원문은 남기지 않음 |
| 가드레일 판정 | 차단·경고 규칙, 점수 | 우회 시도·오탐(False Positive) 분석 | 판정 규칙 노출에 주의 |
| 모델·구성 버전 | 모델 버전·해시, 프롬프트·색인·도구 구성 버전 | 사고 당시 구성 재현 | — |
| 자원 사용 | 가속기 사용률, 비용, 동시 실행 | 자원 남용·크립토마이닝 등 탐지 | — |
| 파이프라인·저장소 | 데이터셋·모델 등록·승급·다운로드·삭제 | 자산 변조·유출 탐지 | — |
| 인프라 | 컨테이너·노드·네트워크·클라우드 관리 기록 | 일반 침해 탐지 | 일반 인프라 기록과 같음 |

- 이 분류는 이 지식베이스의 설명용 정리이며 표준이 정한 텔레메트리 목록이 아니다. 실제로 어떤 항목이 남는지는 서빙 소프트웨어·오케스트레이터·관측 도구의 설정과 구현에 따라 다르다.
- 외부 모델 API를 쓰면 공급자 쪽에도 기록이 남을 수 있다. 공급자 기록의 범위·보존·접근 조건은 계약과 설정에 따른다 → [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임).

### 2.2 수집 수준과 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["생성<br>게이트웨이·서빙·도구"] --> B["최소화·마스킹<br>수집 전"]
    B --> C["전달<br>인증·암호화"]
    C --> D["저장<br>접근 통제·보존"]
    D --> E["상관·탐지<br>SIEM"]
    E --> F["대응<br>SOAR·사람"]
    F --> A
```

텍스트 설명: 기록은 게이트웨이·서빙·도구 서버에서 생성되고, 수집 전에 최소화·마스킹을 거쳐 인증·암호화된 경로로 전달되며, 접근 통제(Access Control)와 보존 정책이 적용된 저장소에 쌓인다. 저장된 기록은 SIEM에서 상관·탐지에 쓰이고, 탐지 결과는 자동화 도구나 사람의 대응으로 이어지며, 대응 결과에 따라 무엇을 기록할지 다시 조정한다. 이 그림은 이 지식베이스의 **개념 모델**이며 NIST가 정한 고정 단계가 아니다. 로그 관리 활동의 일반 모델은 [Security Logging](../../security-fundamentals/security-operations/security-logging.md)에 있다.

| 수집 수준 | 남기는 것 | 맞는 경우 | 한계 |
|----------|---------|---------|------|
| 메타데이터 | 주체·시각·모델 버전·토큰 수·차단 여부·도구 이름 | 기본값, 대부분의 탐지 | 내용 기반 조사가 어려움 |
| 마스킹된 내용 | 민감 항목을 가린 입력·출력·인자 | 남용 패턴 분석, 품질 조사 | 마스킹이 놓친 정보가 남을 수 있음 |
| 원문 | 입력·출력·검색 문서 전체 | 고위험 시스템의 조사, 법적 보존(Legal Hold) 요구 | 민감 정보 사본, 접근·보존 통제 필요 |
| 표본·조건부 원문 | 경보가 난 요청이나 일부 표본만 원문 | 비용·민감도와 조사 가치의 절충 | 표본 밖 사건은 재구성이 어려움 |

- 수준은 **탐지·조사에 필요한 것에서 거꾸로** 정한다. 위협 모델에서 우선 탐지할 기법을 정하고, 그 탐지에 필요한 필드만 남기면 과잉 수집과 누락이 함께 줄어든다 → [Security Logging 3.1 무엇을 기록하는가](../../security-fundamentals/security-operations/security-logging.md#31-무엇을-기록하는가).
- 메타데이터 중심 수집을 기본값으로 두는 것은 이 지식베이스의 실무 권고이며 표준이 모든 시스템에 정한 요구가 아니다. 메타데이터에도 사용자 식별자·문서 식별자·이용 패턴이 담기므로 개인정보·기밀 관점의 보호가 필요하다.
- 원문을 남길지는 데이터 분류(Data Classification)·위험 등급·법적 요구로 판단하고 목적·접근 통제·보존 기간(Retention Period)과 함께 근거를 기록한다. 기록하지 않은 것은 사고 뒤에 만들어 낼 수 없다는 점도 함께 고려한다.

## 3. 상세 (Details)

### 3.1 수집 위치와 상관 키

| 위치 | 잘 보이는 것 | 보이지 않는 것 |
|------|-----------|-------------|
| 추론(Inference) 게이트웨이·API 관리 | 인증 주체, 키, 요청 수, 토큰 수, 차단 | 에이전트 내부 단계, 도구 하위 호출 |
| 모델 서버 | 모델 버전, 지연, 오류, 자원 사용 | 사용자 맥락(게이트웨이가 전달하지 않으면) |
| 오케스트레이터·에이전트 | 단계, 도구 선택, 승인, 중단 | 도구 서버 안에서 일어난 일 |
| 도구 서버·하위 API | 실제 실행, 대상 자원, 결과 | 왜 그 호출이 일어났는가(모델 판단) |
| 검색·벡터 저장소 | 질의, 반환 문서, 권한 필터 | 응답에 실제로 쓰였는지 |
| 파이프라인·모델 저장소(Model Registry) | 등록·승급·다운로드·삭제 | 서빙에서의 사용 |
| 클라우드·클러스터 | 관리 작업, 네트워크, 노드 | 애플리케이션 의미 |

- 한 위치만으로는 사건을 설명할 수 없다. **요청 ID·세션 ID·원 사용자·실행 신원·모델 버전**을 상관 키(Correlation Key)로 모든 위치에 함께 남기면 여러 기록을 이어 붙일 수 있다 → [Security Logging 3.2 기록할 필드](../../security-fundamentals/security-operations/security-logging.md#32-기록할-필드).
- 실행 신원과 원 사용자를 함께 남기는 방법은 [AI Workload Identity & Access 3.7 책임 추적과 부인방지](ai-workload-identity-access.md#37-책임-추적과-부인방지)에 있다.
- 기록 수집 경로와 수집기(Collector)는 여러 시스템의 데이터가 지나가는 고가치 대상이므로 인증·암호화하고 접근을 제한한다 → [SIEM & Security Data Pipeline 3.1 수집](../../security-fundamentals/security-operations/siem-data-pipeline.md#31-수집).

### 3.2 개인정보 보호 마스킹

| 수단 | 내용 | 한계 |
|------|------|------|
| 수집 최소화 | 필요 없는 필드는 처음부터 남기지 않음 | 나중에 필요해지면 복원 불가 |
| 수집 전 마스킹 | 식별자·연락처·카드 번호·키 패턴을 기록 전에 가림 | 문맥 속 정보(자유 서술의 이름·상황)는 놓치기 쉬움 |
| 가명 처리(Pseudonymization)·토큰화(Tokenization) | 사용자 식별자를 대체 값으로 바꾸고 매핑을 분리 보관 | 추가 정보나 매핑 테이블로 재식별될 수 있어 분리 보관과 접근 통제가 필요 |
| 필드별 접근 통제 | 메타데이터는 운영자, 원문은 승인된 조사자만 | 권한 설계와 검토가 필요 |
| 짧은 보존 | 원문은 짧게, 메타데이터는 길게 보존 | 장기 조사에는 원문이 없음 |
| 분리 저장 | 원문 저장소를 일반 로그와 분리하고 별도 키로 암호화 | 운영 복잡도 증가 |

- 마스킹은 **위험을 줄이는 수단**이지 민감 정보가 전혀 남지 않는다는 보증이 아니다. 마스킹 규칙의 누락률을 표본으로 점검한다.
- 기록이 유출되는 경로(관측 도구 공유, 디버그 로그, 외부 분석 서비스 전달)는 [Sensitive Information Disclosure 3.3 파이프라인 — 로그·관측 도구·파생 데이터](../llm-security/sensitive-information-disclosure.md#33-파이프라인--로그관측-도구파생-데이터)에, 로그와 개인정보의 일반 원칙은 [Security Logging 3.8 로그와 개인정보](../../security-fundamentals/security-operations/security-logging.md#38-로그와-개인정보)에 있다.
- 기록에 남은 개인정보도 삭제 요구의 대상이 될 수 있다. 보존 기간(Retention Period)과 삭제 범위를 데이터 처리 정책과 맞춘다 → [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제).
- 기록의 내용은 다른 AI 도구가 읽을 때 **입력**이 된다. 사용자가 프롬프트에 넣은 지시문이 로그를 분석하는 AI 도구에 영향을 줄 수 있으므로, 로그 내용을 신뢰할 수 없는 데이터로 다룬다 → [3.6](#36-ai를-활용한-보안-운영).

### 3.3 로그 무결성과 증거

| 통제 | 내용 |
|------|------|
| 별도 저장소 | 기록을 생성 시스템과 다른 계정·권한의 저장소로 전달 → [Cloud Logging & Monitoring 3.4 중앙 수집](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#34-중앙-수집) |
| 변경 방지 | 쓰기 전용 경로, 보존 잠금(Retention Lock) 같은 변경 불가 저장(Immutable Storage), 삭제 권한 분리 |
| 무결성 확인 | 해시·서명·해시 연결(Hash Chaining)로 저장 이후의 변경 탐지 |
| 시간 동기화 | 모든 수집 위치의 시각을 같은 기준에 맞춤 |
| 설정 변경 감시 | 기록 중지·보존 단축·전달 대상 변경을 별도 경보로 |
| 접근 기록 | 기록 저장소 자체의 조회·내보내기 기록 |

- 해시·서명은 **수집·저장 이후 바뀌지 않았음**을 보일 뿐, 원천 기록이 실제 상황을 빠짐없이 반영했는지나 기록을 만든 시스템이 침해되지 않았는지는 보이지 않는다. 수집 경로와 원천 시스템의 신뢰성, 시간 동기화, 외부 저장소의 독립성을 함께 확보한다. 모델이 생성한 설명이나 도구가 보고한 결과를 실제 발생한 사실과 같게 보지 않는다 → [Cloud Forensics 3.4 증거 관리와 관리 연속성](../../cloud-security/cloud-security-operations/cloud-forensics.md#34-증거-관리와-관리-연속성).
- 변경 불가 저장은 삭제 요구와 충돌할 수 있다. 보존 근거·기간·해제 절차를 정한다 → [Model & Data Asset Protection 3.5 무결성: 서명과 불변성](model-data-asset-protection.md#35-무결성-서명과-불변성).
- 사고 때 증거로 쓸 기록과 모델·구성 상태의 보존 절차는 [AI Incident Response & Recovery](ai-incident-response-recovery.md)에서 다룬다.

### 3.4 이벤트 상관

AI 이벤트만 보면 정상처럼 보여도 **인프라·신원 이벤트와 이으면** 공격 흐름이 드러나는 경우가 있다.

| 상관 예 | 이어 보는 이벤트 | 의미할 수 있는 것 |
|--------|---------------|----------------|
| 키 사용 위치 변화 + 토큰 급증 | API 트래픽, 신원 기록 | 외부 모델 API 키 탈취·남용 |
| 가드레일 차단 반복 + 같은 주체의 다른 경로 요청 | 가드레일 판정, 게이트웨이 | 우회 시도 |
| 도구 호출 실패 반복 + 권한 거부 | 도구 서버, 하위 API, 신원 | 에이전트의 범위 밖 접근 시도(조작 또는 구성 오류) |
| 모델 저장소 대량 다운로드 + 외부 송신 증가 | 저장소 접근, 네트워크 | 가중치(Weight) 유출 시도 |
| 색인 대량 변경 + 새 문서 원천 | 벡터 저장소, 파이프라인 | 검색 저장소 오염(Retrieval Store Poisoning) 시도 |
| 모델 해시 불일치 + 배포 기록 없음 | 서빙, 모델 저장소, 배포 파이프라인 | 승인되지 않은 모델 교체(재패키징·양자화(Quantization)·형식 변환으로도 해시가 바뀌므로 버전·서명·출처·승인 기록과 함께 확인) |

- 표의 "의미할 수 있는 것"은 가설이다. 같은 조합이 정상 업무(대규모 재색인, 신규 서비스 출시, 지역 이전, 프록시 경로 변경, 자동 확장(Auto Scaling), 승인된 배포·백업)로도 생기므로 변경 기록·업무 일정과 함께 판단한다.
- 상관·규칙 관리는 SIEM, 정해진 대응 실행은 SOAR가 맡는 구성이 흔하다. 자동 대응은 되돌리는 방법과 예외 승인 절차를 함께 둔다 → [Cloud Incident Response 3.4 대응 자동화](../../cloud-security/cloud-security-operations/cloud-incident-response.md#34-대응-자동화).
- 위협 인텔리전스(Threat Intelligence)는 알려진 악성 모델 저장소·패키지, 공격 기법, 남용 패턴을 탐지 규칙(Detection Rule)에 넣는 입력이다 → [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md).
- 탐지 규칙을 공격 기법 분류와 연결할 때 AI 대상 기법은 MITRE ATLAS, 인프라 기법은 MITRE ATT&CK를 참고할 수 있다. 두 체계와 OWASP 위험 항목은 서로 다른 분류이므로 일대일로 대응시키지 않는다.

### 3.5 런타임 탐지 신호

| 영역 | 신호(예) | 정상으로도 생기는 경우 | 위협별 상세 |
|------|---------|-------------------|-----------|
| 입력·프롬프트 | 알려진 인젝션 표현, 비정상적으로 긴 입력, 인코딩된 지시(Encoded Instructions) | 보안 시험, 긴 문서 요약 | [Prompt Injection 5.2](../llm-security/prompt-injection.md#52-탐지) |
| 검색 체인 | 권한 필터에 걸린 문서 반환 시도, 평소와 다른 원천의 문서 상위 노출 | 새 문서 원천 추가 | [Vector & Embedding Weaknesses 5.2](../llm-security/vector-embedding-weaknesses.md#52-탐지) |
| 출력 | 민감 정보 패턴, 시스템 지시 내용 노출, 정책 위반 응답 | 사용자가 자기 정보를 다시 요청 | [Sensitive Information Disclosure 5.2](../llm-security/sensitive-information-disclosure.md#52-탐지), [Hidden Context Exposure 5.2](../llm-security/hidden-context-exposure.md#52-탐지) |
| 도구 실행 | 평소 쓰지 않는 도구, 고위험 인자, 권한 거부 반복, 승인 없이 끝난 고위험 행위 | 새 기능 출시, 구성 오류 | [Excessive Agency 5.2](../llm-security/excessive-agency.md#52-탐지) |
| 신원·접근 | 새 신원의 대량 호출, 범위 밖 자원 접근, 업무 시간 밖 관리 작업 | 배치 작업, 장애 대응 | [AI Workload Identity & Access 3.8](ai-workload-identity-access.md#38-신원-수명주기와-감사) |
| 비밀 노출 | 출력·로그·도구 인자에 키 형식 문자열 | 시험용 가짜 키 | [Model & Data Asset Protection 3.4](model-data-asset-protection.md#34-비밀-관리) |
| 자원 소모 | 토큰·호출 급증, 가속기 사용 이상, 비용 알림 | 정상 업무 증가, 대규모 평가 | [Unbounded Consumption 5.2](../llm-security/unbounded-consumption.md#52-탐지) |
| 자산 무결성 | 모델 해시 불일치, 저장소 버전 덮어쓰기 시도, 색인 대량 변경 | 승인된 재학습·재색인 | [Data & Model Poisoning 5.2](../llm-security/data-model-poisoning.md#52-탐지) |
| 행동·성능 | 거부율·오류율 급변, 출력 분포 변화, 평가 세트(Evaluation Set) 점수 하락 | 입력 분포 변화, 모델 업데이트 | [AI Reliability & Evaluation 3.4](../fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하) |

- 신호 하나로 공격을 단정하지 않는다. 신호는 **조사 시작점**이며, 정상 발생 경우를 함께 적어 두면 분류(Triage)가 빨라진다 → [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md).
- 입력 패턴 기반 탐지는 표현을 바꾼 공격을 놓치기 쉽다. 입력 탐지만 믿지 말고 **결과(도구 실행·데이터 접근·출력)** 쪽 신호를 함께 둔다.
- 성능 드리프트와 보안 사건은 원인이 다르다. 성능 저하가 보이면 데이터 분포 변화, 모델·구성 변경, 오염 가능성을 함께 확인한다.
- 실시간 감시의 범위는 위험 등급에 맞춘다. 고위험 에이전트의 도구 실행은 실시간 알림, 저위험 내부 도구는 주기적 검토처럼 차등을 둔다.

### 3.6 AI를 활용한 보안 운영

보안 운영에도 AI를 쓴다. 이상 행동 분석(UEBA:User and Entity Behavior Analytics), 경보 자동 분류(Automated Alert Triage), 조사 요약, 위협 헌팅(Threat Hunting) 질의 작성 보조 같은 용도다.

| 용도 | 도움이 되는 점 | 주의 |
|------|-------------|------|
| 이상 행동 분석 | 신원·자원별 기준선(Baseline)과의 차이 탐지 | 기준선 학습 기간의 오염, 정상 변화의 오탐 |
| 경보 분류 | 반복 경보의 우선순위·요약 | 미탐(False Negative)은 드러나지 않음, 분류 기준 검토 필요 |
| 조사 요약 | 여러 기록을 묶어 설명 | 요약이 틀리거나 빠뜨릴 수 있어 원본 기록으로 확인 |
| 헌팅 보조 | 질의·가설 작성 | 생성된 질의의 정확성 확인 → [Threat Hunting & Adversary Emulation](../../security-fundamentals/security-operations/threat-hunting-emulation.md) |

- **분석 대상 기록이 공격 입력이 될 수 있다.** 로그·메일·티켓에 들어 있는 지시문이 분석 AI의 판단을 바꿀 수 있으므로, 분석 AI에 자동 조치 권한을 주지 않거나 범위를 좁히고 사람 확인을 둔다 → [Prompt Injection 3.2 간접 프롬프트 인젝션](../llm-security/prompt-injection.md#32-간접-프롬프트-인젝션).
- 분석 AI에 넘기는 기록도 민감 정보를 담는다. 외부 AI 서비스로 보내면 데이터 전송 조건과 보존·학습 이용 조건을 확인한다.
- 분석 AI 자체도 이 문서의 통제 대상이다. 어떤 기록을 읽었고 무엇을 권고·실행했는지 기록한다.

### 3.7 구성 관리와 드리프트

AI 시스템의 동작은 **모델 가중치만이 아니라 프롬프트·검색 색인·도구 구성·가드레일·런타임 설정**이 함께 정한다 → [MLOps & LLMOps Pipeline Security 3.8 LLMOps에서 더해지는 요소](mlops-llmops-pipeline-security.md#38-llmops에서-더해지는-요소).

| 대상 | 기준 구성(Baseline) | 감지할 변경 |
|------|-----------------|-----------|
| 모델 | 승인된 버전·해시 | 해시 불일치, 승인 없는 버전 로드 |
| 외부 모델 | 고정한 모델 버전 또는 별칭 | 공급자 쪽 버전·동작 변경(통지·회귀 평가로 확인) |
| 프롬프트·시스템 지시 | 승인된 버전 | 직접 수정, 승인 없는 배포 |
| 검색 색인 | 원천 목록·색인 버전 | 승인 밖 원천, 대량 변경 |
| 도구·에이전트 구성 | 연결 도구·권한 목록 | 도구 추가, 권한 확대 |
| 가드레일 | 정책 버전·예외 목록 | 규칙 비활성화, 예외 추가 |
| 서빙·인프라 | 이미지·설정의 코드화된 정의 | 수동 변경, 정의와 실제의 차이 → [Cloud Secure Configuration](../../cloud-security/posture-compliance/cloud-secure-configuration.md) |

- **구성 드리프트(Configuration Drift)와 모델 쪽 변화는 다르다.** 감지 방법과 담당이 각각 다르다.

| 구분 | 뜻 | 감지 방법 예 |
|------|----|------------|
| 구성 드리프트 | 선언된 구성과 실제 배포 상태의 불일치 | 구성 비교, 정책 검사, 코드화된 정의 검증 |
| 데이터 드리프트(Data Drift) | 입력 데이터 분포의 변화 | 통계적 분포 비교 |
| 개념 드리프트(Concept Drift) | 입력과 예측 대상 사이 관계의 변화 | 성능·예측 오류 분석 |
| 모델 행동 변화 | 모델 버전·추론 설정·실행 환경 변화로 기대 성능·행동에서 벗어남 | 회귀 시험(Regression Testing), 평가 세트, 레드팀(Red Teaming) |

- 데이터·개념 드리프트가 늘 성능 저하로 이어지는 것은 아니다 → [AI Reliability & Evaluation 3.4 수명주기 성능 저하](../fundamentals/ai-reliability-evaluation.md#34-수명주기-성능-저하).
- **자동 모델 업데이트**(자동 재학습·자동 승급, 외부 공급자의 모델 교체)는 변경 관리(Change Management)의 예외가 되기 쉽다. 자동 경로도 게이트·기록·롤백 대상에 넣고, 외부 모델은 통지 수신과 정기 회귀 평가로 변경을 확인한다 → [AI Third-Party & Supply Chain Governance 3.6 지속 모니터링과 종료](../ai-governance/ai-third-party-supply-chain-governance.md#36-지속-모니터링과-종료).

### 3.8 취약점과 패치 관리

| 대상 | 예 | 주의 |
|------|----|------|
| 서빙·추론 소프트웨어 | 모델 서버, 추론 엔진(Inference Engine), 게이트웨이 | 외부 노출 엔드포인트가 있으면 우선 |
| 학습·데이터 라이브러리 | 학습 프레임워크, 데이터 처리 라이브러리 | 노트북·실험 환경에도 같은 의존성이 있음 |
| 모델 로더·파일 형식 처리 | 직렬화 형식(Serialization Format) 로더, 변환 도구 | 일부 직렬화 형식·로더는 역직렬화(Deserialization) 과정에서 코드 실행을 유발할 수 있어(모든 형식이 그렇지는 않음) 신뢰할 수 없는 파일에는 코드를 담지 않는 형식과 제한된 로딩 방식을 씀 → [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 가속기 드라이버·펌웨어 | 드라이버, 런타임, 펌웨어 | 하드웨어·운영체제·버전에 따라 재부팅이나 장치 재설정이 필요할 수 있고 드라이버·런타임·프레임워크 호환성 검증이 필요 → [GPU & Accelerator Security](gpu-accelerator-security.md) |
| 컨테이너 이미지·기반 OS | 서빙·학습 이미지 | 이미지에 포함된 소프트웨어 변경은 일반적으로 재빌드·재배포까지 해야 반영(이미지 밖 런타임 설정·비밀·마운트 데이터는 배포 구조에 따라 별도 반영) → [Container Security](../../cloud-security/cloud-native/container-security.md) |
| 에이전트 도구 서버 | 도구 서버, 커넥터, 플러그인 | 외부 배포 도구의 갱신 경로 확인 |
| 오픈소스 모델 | 공개 가중치(Open Weights) | 결함 공지·새 릴리스 감시 |

- 일반 절차(목록·평가·우선순위·패치·검증·예외)는 [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)를 따른다.
- **소프트웨어 결함과 모델 행동 문제를 구분한다.** 서빙 소프트웨어·라이브러리·드라이버의 보안 취약점은 일반 소프트웨어처럼 CVE로 식별되고 패치로 대응하는 경우가 많다. CVE 프로그램은 AI·ML이라는 기술 유형만으로 할당 대상에서 빼지 않는다. 다만 모델의 탈옥(Jailbreak)·백도어(Backdoor) 같은 현상이 CVE가 되려면 특정 제품·구성요소의 악용 가능한 취약점과 보안상 부정적 영향으로 구체화되고 CNA(CVE Numbering Authority)의 범위·공개 같은 할당 요건을 충족해야 하며, 편향·정확도·품질 문제는 그 자체로 CVE 취약점이 아니다. 편향·품질 문제를 포함한 모델 행동상의 위험 전부가 CVE와 소프트웨어 패치 방식으로 표현되지는 않으며, 모델 교체·재학습·가드레일·사용 제한·데이터와 모델의 출처 검증으로 대응하는 경우가 많다.
- **우선순위는 맥락과 결과로 정한다.** 점수만이 아니라 외부 노출 여부, 다루는 데이터 민감도, 연결된 권한(도구·하위 API), 악용 가능성(Exploitability), 대체 수단을 함께 본다 → [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md).
- **레거시 모델·구성요소**는 지원이 끝났거나 패치가 없는 경우가 있다. 바로 바꿀 수 없으면 보완 통제(노출 축소, 입력·출력 제한, 연결 권한 회수, 사용 사례 제한, 강화된 감시)를 두고 교체 기한과 위험 수용(Risk Acceptance)을 기록한다.
- 패치·재배포는 롤백 가능하게 단계적으로 한다 → [Model Serving & Inference Security 3.8 변경과 롤아웃](model-serving-inference-security.md#38-변경과-롤아웃).

### 3.9 노출 목록과 상태 관리

**노출·취약점 등록부**

| 항목 | 기록할 내용 |
|------|-----------|
| 대상 | 모델·버전, 서빙 엔드포인트, 구성요소, 사용 사례 |
| 발견 내용 | 소프트웨어 결함, 모델 행동 문제, 구성 오류, 외부 노출 |
| 근거 | 공지·시험 결과·평가 보고, 재현 조건 |
| 영향 | 노출 범위, 데이터 민감도, 연결 권한, 사용자 영향 |
| 조치 | 패치·재학습·가드레일·사용 제한·보완 통제, 담당자, 기한 |
| 상태 | 열림·조치 중·위험 수용·종결, 재평가 계기 |

- 등록부는 자산 목록(Asset Inventory)과 연결해 "이 결함이 어느 모델·서비스·사용 사례에 영향을 주는가"를 답할 수 있게 한다 → [AI Third-Party & Supply Chain Governance 3.3 구성요소 목록](../ai-governance/ai-third-party-supply-chain-governance.md#33-구성요소-목록).
- **승인되지 않은 AI 사용(Shadow AI)과 노출 자산을 찾는다.** 외부에 열린 추론 엔드포인트·노트북·벡터 저장소, 승인 목록 밖의 외부 AI 서비스 사용, 개발자가 띄운 모델 서버는 목록에 없을 때 가장 위험하다. 네트워크·클라우드 자원 탐색과 송신 기록으로 주기적으로 찾는다.

**지속 검토와 상태 지표**

| 유형 | 지표 예 | 해석 주의 |
|------|--------|---------|
| 범위 | 목록에 등록된 AI 서비스·엔드포인트 비율, 텔레메트리가 수집되는 서비스 비율 | 목록 밖 자산은 분모에 없어 통제 수준이 과대평가될 수 있음. 발견된 AI 서비스 중 목록 등록 비율, 미승인 AI 서비스 발견 건수를 함께 봄 |
| 통제 상태 | 인증 없는 엔드포인트 수, 장기 키 수, 기준 구성과 다른 구성 수 | 수가 줄어도 남은 하나의 위험이 클 수 있어 건수와 심각도를 나눠 봄 |
| 대응 속도 | 높은 위험 결함의 조치 기간, 경보 분류 시간 | 빠른 종결이 정확한 종결은 아님. 평균만 보면 오래 방치된 높은 위험이 가려지므로 위험 등급별 기간과 재발률을 함께 봄 |
| 탐지 품질 | 시험(레드팀·모의 공격)에서 탐지된 비율, 오탐 비율 | 시험 시나리오 밖의 공격은 반영되지 않음. 시나리오의 유형·난이도·환경을 함께 기록 |

- 지표는 정의서(분자·분모·수집 원천·주기)를 먼저 정하고, 수치 하나로 보안 수준을 단정하지 않는다 → [Security Operations in Practice 3.5 운영 지표의 정의](../../security-fundamentals/security-operations/security-operations-in-practice.md#35-운영-지표의-정의).
- 지속 검토는 정기 일정만이 아니라 **모델 교체·새 도구 연결·새 데이터 원천·사고** 같은 계기에도 다시 한다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 프롬프트·출력 원문을 기본으로 모두 저장 | 기록 저장소가 민감 정보 사본이 되고 유출 경로가 늘어남 | 메타데이터 기본, 원문은 위험 기반으로 제한·짧은 보존 |
| 기록을 남기지 않거나 메타데이터만 너무 적게 남김 | 사고 때 누가 어떤 모델·구성으로 무엇을 했는지 재구성하기 어려움 | 탐지·조사에 필요한 필드부터 정의, 상관 키 |
| 마스킹을 완전한 보호로 믿음 | 문맥 속 정보가 남아 노출될 수 있음 | 표본 점검, 접근 통제·보존 병행 |
| 기록을 생성 시스템과 같은 권한으로 저장 | 침해자가 흔적을 지울 수 있음 | 별도 저장소·권한, 변경 방지, 설정 변경 경보 |
| 게이트웨이 기록만 수집 | 에이전트 단계·도구 하위 호출이 보이지 않음 | 오케스트레이터·도구 서버·하위 API까지 수집 |
| 상관 키 없이 위치별로 기록 | 여러 기록을 이을 수 없음 | 요청 ID·원 사용자·실행 신원·모델 버전 공통 기록 |
| 입력 패턴 탐지만 둠 | 표현을 바꾼 공격을 놓칠 수 있음 | 도구 실행·데이터 접근·출력 신호 병행 |
| 신호 하나로 자동 차단 | 정상 업무가 멈출 수 있음 | 정상 발생 경우 기록, 단계적 대응, 되돌리기 |
| 분석 AI에 넓은 자동 조치 권한 | 로그 속 지시문으로 잘못된 조치가 실행될 수 있음 | 권한 축소, 사람 확인, 분석 AI 기록 |
| 자동 모델 업데이트를 변경 관리 밖에 둠 | 동작이 바뀌어도 모르고 회귀를 늦게 발견 | 자동 경로도 게이트·기록·회귀 평가 |
| 모델 행동 문제를 소프트웨어 패치로만 관리 | 탈옥·백도어·편향이 등록부에서 빠짐 | 행동 문제도 등록부·조치 유형에 포함 |
| 레거시 모델을 제한 없이 계속 사용 | 알려진 문제가 계속 노출됨 | 보완 통제·사용 제한·교체 기한·위험 수용 기록 |
| 목록 밖 AI 엔드포인트를 찾지 않음 | 인증 없는 모델 서버·노트북이 외부에 열려 있을 수 있음 | 주기적 자산 탐색과 송신 기록 점검 |

**어디에 쓰이는가**

- AI 서비스 운영: 게이트웨이·서빙·에이전트 기록과 탐지 규칙 → [LLM Security](../llm-security/README.md).
- 클라우드 AI 플랫폼: 관리 기록·중앙 수집·기록 보호 → [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md).
- 사고 대응: 증거와 영향 범위의 출발점 → [AI Incident Response & Recovery](ai-incident-response-recovery.md).
- 점검·감사: 텔레메트리 범위·마스킹·무결성·지표가 점검 항목 → [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 텔레메트리 항목별 수집 수준 예(설명용)

| 항목 | 낮은 위험 시스템 | 높은 위험 시스템 |
|------|---------------|---------------|
| 입력·출력 | 메타데이터(길이·차단 여부·토큰 수) | 마스킹된 내용 + 경보 시 원문(짧은 보존·승인 조회) |
| 검색 | 반환 문서 식별자 | 문서 식별자·권한 필터 결과·원천 |
| 도구 호출 | 도구 이름·결과 상태 | 이름·인자 요약(마스킹)·실행 신원·승인 기록 |
| 에이전트 단계 | 단계 수·중단 사유 | 단계별 도구 선택·승인 요청과 결과 |
| 모델·구성 | 모델 버전 | 모델 해시·프롬프트·색인·도구·가드레일 버전 |
| 보존 | 운영 필요 기간 | 원문은 짧게, 메타데이터·승인 기록은 정책 기간 |

- 위 표는 이 지식베이스의 예시이며 조직마다 다르다. 위험 등급과 데이터 분류를 기준으로 정한다 → [AI Risk & Impact Assessment 3.6 등급과 통제의 연결](../ai-governance/ai-risk-impact-assessment.md#36-등급과-통제의-연결).

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 범위 | 게이트웨이·서빙·오케스트레이터·도구 서버·검색·파이프라인·인프라 기록이 모두 수집되는가? 목록 밖 서비스가 있는가? |
| 수준 | 수집 수준(메타데이터·마스킹·원문)이 위험 등급별로 정해지고 근거가 기록되어 있는가? |
| 상관 | 요청 ID·원 사용자·실행 신원·모델 버전이 모든 위치에 공통으로 남는가? |
| 마스킹 | 수집 전 마스킹이 있고 누락률을 점검하는가? 원문 접근이 승인·기록되는가? |
| 무결성 | 기록이 별도 권한 저장소로 전달되고 변경 방지·설정 변경 경보가 있는가? |
| 탐지 | 입력·검색·출력·도구·신원·비밀·자원·무결성·행동 신호가 규칙으로 정의되고 정상 발생 경우가 적혀 있는가? |
| 자동화 | 자동 대응과 분석 AI의 권한이 좁고 되돌리는 방법이 있는가? |
| 구성 | 모델·프롬프트·색인·도구·가드레일·서빙 구성의 기준과 드리프트 감지가 있는가? 자동 업데이트도 포함되는가? |
| 취약점 | 서빙·라이브러리·로더·드라이버·이미지·도구 서버·오픈소스 모델이 패치 대상 목록에 있고, 모델 행동 문제도 등록부에 있는가? |
| 레거시 | 지원이 끝난 모델·구성요소에 보완 통제·사용 제한·교체 기한이 있는가? |
| 지표 | 상태 지표의 정의서가 있고 계기 기반 재검토가 있는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-92* | 로그 관리 지침(정식판). 로그 관리의 정책·프로세스·인프라 |
| *NIST SP 800-61 Rev. 3* | 사고 대응 권고(Incident Response Recommendations and Considerations for Cybersecurity Risk Management). 탐지와 대응의 연결 |
| *NIST SP 800-40 Rev. 4* | 기업 패치 관리 계획 지침(Guide to Enterprise Patch Management Planning) |
| MITRE ATLAS | AI 시스템 대상 공격 전술·기법. 탐지 규칙의 기법 분류 참고 |
| MITRE ATT&CK | 인프라 공격 기법. AI 인프라의 일반 침해 탐지 참고 |
| OWASP LLM Top 10 2026 | 위협별 탐지 신호의 출발점(각 위협 문서의 "5.2 탐지") |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [AI Workload Identity & Access](ai-workload-identity-access.md)
- 다음: [AI Incident Response & Recovery](ai-incident-response-recovery.md)
- 일반 운영: [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)
- 클라우드: [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md), [Cloud Threat Detection](../../cloud-security/cloud-security-operations/cloud-threat-detection.md)
- 위협: [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md), [Unbounded Consumption](../llm-security/unbounded-consumption.md), [Excessive Agency](../llm-security/excessive-agency.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-92*, *NIST SP 800-61 Rev. 3*, *NIST SP 800-40 Rev. 4* | 로그 관리, 사고 대응 연결, 패치 관리 |
| MITRE ATLAS, MITRE ATT&CK | 공격 기법 분류 참고 |
| OWASP LLM Top 10 2026 | 위협별 탐지 신호 |

- 텔레메트리 종류 표, 수집 흐름 모델, 수집 수준·위치·마스킹·무결성·상관·탐지 신호·구성·취약점·등록부·지표 표, 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
