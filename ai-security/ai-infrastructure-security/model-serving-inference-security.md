# Model Serving & Inference Security

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, API=Application Programming Interface, GPU=Graphics Processing Unit, TLS=Transport Layer Security, mTLS=mutual TLS, VM=Virtual Machine, SBOM=Software Bill of Materials, RAG=Retrieval-Augmented Generation, NIST=미국 국립표준기술연구소, SP=Special Publication, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

모델을 **서비스로 제공하는 환경**, 곧 사용자가 요청을 보내고 모델이 추론 결과를 돌려주는 서빙 계층의 보안을 설명하는 문서다. 프롬프트 인젝션(Prompt Injection)·출력 처리 같은 **입력·출력 내용에 대한 위협**은 [LLM Security](../llm-security/README.md)에, 요청 폭주와 모델 복제(Model Replication) **위협 자체의 분석**은 [Unbounded Consumption](../llm-security/unbounded-consumption.md)에 있다. 이 문서는 그 위협을 줄이는 **서빙 환경의 인증·권한·제한·격리·구성 통제**를 다룬다. 개요 지도는 [AI Infrastructure Security](README.md)에 있고, 구성과 신뢰 경계(Trust Boundary)는 [AI Infrastructure Fundamentals](ai-infrastructure-fundamentals.md)에 있다.

## 1. 개요 (What)

**모델 서빙(Model Serving)** 은 학습된 모델을 메모리에 올려 두고 요청이 들어오면 추론을 수행해 결과를 반환하는 서비스다. 일반 웹 서비스와 닮았지만 **요청 하나의 비용 차이가 크고, 큰 모델 파일을 읽어 들이며, 가속기와 캐시를 요청 사이에 공유**하는 점이 다르다.

비유하면 **특급 주방의 주문 창구**다. 손님(요청)은 창구로만 주문하고, 주방(모델 서버)은 비싼 장비(가속기)를 쓴다. 주문 한 건이 다른 한 건보다 훨씬 오래 걸릴 수 있고, 한 손님의 폭주가 다른 손님의 주문을 막을 수 있다. 창구에서 손님을 확인하고, 주문량을 제한하고, 주방과 홀을 분리하고, 주방 설비를 안전하게 유지해야 한다.

| 질문 | 절 |
|------|:---:|
| 서빙 환경은 어떤 구조이고 어디가 노출되는가? | [2.1](#21-서빙-경로) |
| 누가 호출할 수 있게 하는가? | [3.1](#31-노출-경로와-인증인가) |
| 요청량과 자원은 어떻게 제한하는가? | [3.2](#32-요청-제한과-가용성-통제) |
| 입력은 어디서 어떻게 검증하는가? | [3.3](#33-입력-처리와-한계) |
| 서빙 워크로드는 어떻게 격리하는가? | [3.4](#34-워크로드-격리와-샌드박스) |
| 서빙 소프트웨어는 어떻게 관리하는가? | [3.5](#35-서빙-소프트웨어와-의존성) |
| 서빙 중 모델 가중치(Weight)는 어떻게 보호하는가? | [3.6](#36-서빙-중-모델-가중치-보호) |
| 로그·변경은 어떻게 다루는가? | [3.7](#37-로그와-관측) , [3.8](#38-변경과-롤아웃) |

## 2. 배경 / 원리 (Why & How)

### 2.1 서빙 경로

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["클라이언트<br>앱·에이전트"] --> G["게이트웨이<br>인증·쿼터·정책"]
    G --> P["전처리<br>입력 검증"]
    P --> I["추론 서버<br>모델·배치·캐시"]
    I --> A["가속기<br>메모리·연산"]
    I --> R["참조 저장소<br>RAG·도구"]
    I --> O["후처리<br>출력 처리"]
    O --> C
    S["모델 저장소"] --> I
    L["로그·관측"] --- G
    L --- I
```

텍스트 설명: 클라이언트의 요청은 게이트웨이에서 인증·쿼터·정책 검사를 받고, 전처리에서 입력 검증(Input Validation)을 거쳐 추론 서버(Inference Server)로 간다. 추론 서버는 모델 저장소(Model Registry)에서 가져온 모델을 가속기에 올려 연산하고, 필요하면 참조 저장소나 도구를 호출한 뒤 후처리를 거쳐 응답한다. 로그·관측이 게이트웨이와 추론 서버를 가로지른다. 이 그림은 이 지식베이스가 정리한 **개념 모델**이며 서빙 소프트웨어와 구성에 따라 단계가 합쳐지거나 없을 수 있다.

| 구간 | 보안에서 보는 점 |
|------|----------------|
| 게이트웨이 | 인증, 권한, 쿼터, 정책 집행. 정책 집행 지점(Policy Enforcement Point)이자 단일 실패 지점(SPOF:Single Point of Failure)이 될 수 있음 |
| 전처리·후처리 | 입력 파싱과 출력 처리 코드는 일반 소프트웨어의 취약점(Vulnerability)을 가질 수 있음 |
| 추론 서버 | 모델 로딩, 요청 배치 처리(Request Batching), 캐시, 상태 보유. 요청 사이 자원 공유 |
| 가속기 | 메모리, 연산 시간, 공유 시 격리 → [GPU & Accelerator Security](gpu-accelerator-security.md) |
| 참조 저장소·도구 | RAG 문서 접근 권한, 도구 호출(Tool Calling) 권한 → [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md), [Excessive Agency](../llm-security/excessive-agency.md) |
| 모델 저장소 | 서빙이 신뢰하는 아티팩트의 출처 → [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md) |

### 2.2 서빙의 특성

아래는 일반 웹 서비스와 비교한 **경향**이다. 서비스 구성에 따라 해당하지 않을 수 있다.

| 특성 | 의미 | 보안에서 달라지는 점 |
|------|------|-------------------|
| 요청당 비용 차이 | 입력·출력 길이, 도구 호출에 따라 자원 소모가 크게 다름 | 요청 수만이 아니라 토큰·시간·자원 단위의 제한이 필요 |
| 큰 모델 파일 로딩 | 서버가 시작할 때 큰 파일을 읽어 메모리에 올림 | 로딩하는 파일의 신뢰, 로딩 경로의 접근 통제(Access Control) |
| 배치·캐시로 자원 공유 | 여러 요청을 묶어 처리하거나 계산 중간값을 재사용 | 요청·사용자 사이 격리, 캐시 공유 범위 |
| 상태 보유 | 대화 세션·컨텍스트를 서버나 외부에 저장 | 세션 분리, 저장 범위와 보존 |
| 스트리밍 응답 | 응답을 조각으로 계속 전송 | 연결 점유, 중간 응답 처리 |
| 다중 모델·버전 | 같은 엔드포인트가 여러 모델·버전을 라우팅 | 어떤 요청이 어떤 모델로 가는지의 통제 |

## 3. 상세 (Details)

### 3.1 노출 경로와 인증·인가

서빙은 여러 경로로 노출된다. 경로마다 필요한 통제가 다르다.

| 경로 | 설명 | 통제 방향 |
|------|------|---------|
| 공개 추론 API | 인터넷 사용자·고객이 호출 | 강한 인증, 쿼터, 입력 제한, 남용 탐지 |
| 내부 추론 API | 내부 서비스·애플리케이션이 호출 | 서비스 신원(Service Identity) 인증, 호출자별 권한 |
| 배치·비동기 | 큐·스케줄러가 대량 요청 전달 | 큐 접근 통제, 작업 권한, 결과 접근 |
| 관리 인터페이스 | 모델 로딩·버전·설정·메트릭 | 추론 경로와 분리, 강한 인증, 접근 제한 |
| 에이전트·도구 경유 | 에이전트가 모델·도구를 호출 | 위임 권한 확인, 최초 요청자 신원(Identity) 전달 → [Excessive Agency](../llm-security/excessive-agency.md) |

- **인증(Authentication)**: API 키, 토큰, 클라이언트 인증서(mTLS:mutual TLS) 등으로 호출자를 확인한다. 공개 API는 사용자 인증과 키의 수명·회수를 관리한다. 내부 호출은 서비스(워크로드) 신원으로 인증한다 → [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md).
- **인가(Authorization)**: 호출자가 **어떤 모델·기능·데이터에 접근할 수 있는지**를 정한다. "인증된 사용자는 모든 모델을 호출할 수 있다"처럼 넓게 두지 않는다. 특히 **모델이 반환하는 데이터에 대한 접근 권한**은 모델이 아니라 호출자 권한에 근거해야 한다 → [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md).
- **관리 인터페이스를 추론 경로와 분리**한다. 일부 서빙 소프트웨어는 기본 구성에서 인증 없이 요청을 받거나 관리 기능을 같은 포트로 노출할 수 있고, 인증이 일부 엔드포인트에만 적용되거나 내부 통신(분산 처리·캐시 전송) 포트에 별도의 네트워크 통제가 필요할 수 있으므로, 소프트웨어와 버전의 기본값을 확인하고 필요한 곳에만 열도록 설정한다. 기본값은 제품·버전·배포 방식에 따라 다르며, 특정 제품의 사례를 모든 서빙 소프트웨어의 기본 설정으로 일반화하지 않는다. 사용 중인 버전의 보안 문서와 엔드포인트 목록을 확인한다.
- **전송 구간은 암호화**한다 → [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md).
- **게이트웨이는 단일 실패 지점이 될 수 있다.** 다중 인스턴스·이중화(Redundancy)·장애 조치(Failover)로 가용성(Availability) 위험을 줄일 수 있으므로 항상 그런 것은 아니다. 게이트웨이를 우회하는 경로(추론 서버에 직접 접근하는 네트워크 경로)가 있으면 게이트웨이의 인증·쿼터가 소용없다. 추론 서버는 게이트웨이를 통해서만 접근되도록 네트워크를 제한하고, 게이트웨이와 백엔드 사이에도 인증·인가를 적용하며, 게이트웨이 장애 때의 안전한 장애 조치나 제한된 서비스 정책을 정해 둔다.
- 외부 모델 API를 쓰는 경우 위 통제의 상당 부분은 사업자가 맡고, 조직은 **자신의 호출 키 관리(Key Management), 호출 권한, 입력 데이터 범위**를 맡는다 → [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임).

### 3.2 요청 제한과 가용성 통제

요청 폭주와 자원 소진(Resource Exhaustion)의 **위협 분석**은 [Unbounded Consumption](../llm-security/unbounded-consumption.md)에 있다. 서빙 환경에서 이를 줄이는 통제는 다음과 같다. 통제는 서로를 대체하지 않고 겹쳐서 쓴다.

| 통제 | 설명 | 유의점 |
|------|------|--------|
| 요청률 제한(Rate Limiting) | 시간당 요청 수 제한 | 요청 수만으로는 비용 차이를 못 잡음 |
| 토큰·자원 예산 | 요청당·사용자당 입력·출력 길이, 연산 시간 상한 | 서비스 용도에 필요한 만큼으로 정함 |
| 쿼터(Quota) | 사용자·테넌트·세션별 일/월 사용 한도 | 초과 시 동작(차단·저속화)을 정함. IP 단위 제한만으로는 다중 사용자·다중 계정 환경의 악용을 막기 어려움 |
| 동시성 제한(Concurrency Limit) | 동시에 처리할 요청 수 제한 | 큐 길이·대기 시간과 함께 설계 |
| 타임아웃·취소 | 오래 걸리는 요청 중단 | 연결 점유와 가속기 점유 해제 |
| 큐·우선순위·풀 분리 | 중요 사용자·내부 호출과 공개 호출의 자원 풀 분리 | 한 사용자의 폭주가 전체에 영향 주지 않게 |
| 점진적 성능 저하(Graceful Degradation) | 과부하 때 기능을 줄이거나 작은 모델로 폴백 | 폴백 경로가 같은 보안 통제(Security Control)를 갖도록 |
| 서킷 브레이커(Circuit Breaker) | 장애·오류가 지속되는 하위 구성요소로의 호출을 차단해 장애 전파를 줄이는 복원력 패턴(요청량 제한과 목적이 다름) | 에이전트·도구 연쇄에서 비정상 비용이 반복될 때 호출을 끊는 데도 쓸 수 있음 |

- 제한은 **누구에게(사용자·테넌트·키·IP) 적용되는지**를 정한다. 키 하나로 여러 사용자를 대신하는 서비스에서는 최종 사용자 단위 제한이 별도로 필요하다.
- **질의 기반 모델 복제(Query-based Model Extraction)**를 줄이는 데도 쿼터와 이상 질의 탐지가 쓰이지만 완전한 차단은 아니다. 공격자는 계정 분산·요청 분산·저속 질의(Low-and-slow Querying)로 단순 제한을 우회할 수 있다 → [Unbounded Consumption 3.4 질의 기반 모델 복제](../llm-security/unbounded-consumption.md#34-질의-기반-모델-복제), [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md). 제한이 엄격할수록 정상 사용자 불편이 커질 수 있으므로 업무 특성·사용자 등급·요청 유형에 맞게 정한다.
- 비용 통제는 보안 통제이기도 하다. 사용량 알림과 상한 없이 열려 있으면 탈취된 키로 비용이 누적될 수 있다.
- 가용성(Availability) 통제는 **정상 부하 증가**와 **남용**을 구분하지 못할 수 있다. 사용량 지표를 기준 시험·과거 추세와 비교해 본다 → [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md).

### 3.3 입력 처리와 한계

입력 내용(프롬프트 인젝션 등)의 통제는 [LLM Security](../llm-security/README.md)와 [AI Security vs Safety 3.3 LLM 가드레일](../fundamentals/ai-security-vs-safety.md#33-llm-가드레일)에 있다. 서빙 환경에서는 **입력을 받아 처리하는 코드와 경로**가 별도로 문제다.

| 통제 | 설명 |
|------|------|
| 크기·형식 검증 | 요청 본문 크기, 필드 길이, 허용 형식(스키마) 검증을 모델 이전에 수행 |
| 파일·멀티모달 파싱 | 이미지·문서·음성 파서는 일반 소프트웨어 취약점을 가질 수 있어 격리된 환경에서 처리하고 의존성을 갱신 |
| 인코딩·정규화(Normalization) | 문자 인코딩·유니코드 변형·압축 해제 폭탄(Decompression Bomb) 같은 처리 부담과 우회를 줄이는 정규화. 모든 입력에 무차별 적용하면 의미나 서명 검증이 달라질 수 있어 용도별로 정함 |
| 외부 참조 가져오기 | 요청 안의 URL을 서버가 가져오는 기능은 서버 측 요청 위조(SSRF:Server-Side Request Forgery) 위험 → 송신 허용 목록(Allowlist) |
| 컨텍스트 조립 | 사용자 입력과 시스템 지시(System Instruction)·참조 문서의 경계를 코드로 구분 |
| 요청 크기·깊이 상한 | 도구·에이전트 연쇄 횟수, 컨텍스트 길이 상한 |

- 입력 검증은 **모델 앞의 일반 소프트웨어 통제**이며, 모델이 악의적 지시를 따르는 문제를 해결하지 않는다. 두 층을 모두 둔다.
- 입력 필터는 정상 입력을 막는 오탐(False Positive)과 우회 가능성이 있다. 기술 통제 하나로 경계를 삼지 않는다 → [Prompt Injection](../llm-security/prompt-injection.md).

### 3.4 워크로드 격리와 샌드박스

| 격리 대상 | 방법(예) | 막으려는 것 |
|----------|--------|-----------|
| 모델 서버 프로세스 | 컨테이너·VM, 비root 실행, 읽기 전용 파일시스템(Read-only Filesystem), 권한 최소화 | 서버 취약점 악용의 호스트 확산 |
| 모델 로딩 | 신뢰할 수 있는 저장소에서만 로드, 서명·해시 확인, 역직렬화(Deserialization) 안전 형식 | 로딩 시 코드 실행 → [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 송신 | 모델 서버의 외부 송신 허용 목록 | 침해 시 데이터 반출(Data Exfiltration)·외부 명령 수신 |
| 테넌트 | 테넌트별 전용 인스턴스 또는 논리 분리 | 사용자 간 데이터·성능 간섭 |
| 요청 상태 | 요청·세션별 컨텍스트·캐시 분리 | 다른 사용자 데이터 노출 |
| 코드 실행 도구 | 별도 샌드박스, 자격 증명(Credential) 미탑재 | 에이전트가 실행한 코드의 환경 침해 → [Agentic AI Systems 3.7 권한과 격리 설계의 출발점](../fundamentals/agentic-ai-systems.md#37-권한과-격리-설계의-출발점) |
| 가속기 | 하드웨어 분할(Hardware Partitioning)·전용 자원·작업 사이 초기화 | 메모리 잔존 데이터, 간섭 → [GPU & Accelerator Security](gpu-accelerator-security.md) |

- 컨테이너는 호스트 커널을 공유하므로 하이퍼바이저 기반 가상 머신보다 격리 경계가 약할 수 있다. 신뢰할 수 없는 코드나 모델 파일을 실행하거나 높은 격리가 필요하면 VM이나 검증된 별도 샌드박스를 검토한다. VM도 하이퍼바이저 취약점·잘못된 설정에서 자유롭지 않고 "샌드박스"라는 이름만으로 VM 수준의 격리가 보장되지 않으며, 컨테이너도 권한 제한·시스템 호출 제한(System Call Filtering)·강제 접근 통제(Mandatory Access Control)·읽기 전용 파일시스템 같은 조합으로 강화할 수 있다. 실제 격리 수준은 런타임·권한·커널·설정에 따라 달라진다 → [Container Security](../../cloud-security/cloud-native/container-security.md), [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md).
- **캐시와 상태의 격리**는 서빙 특유의 문제다. 추론 서버가 이미 계산한 앞부분의 중간 결과(KV 캐시·접두부 캐시(Prefix Cache))를 여러 요청에서 재사용하는 구조에서 서로 신뢰하지 않는 사용자·테넌트가 캐시를 공유하면, 캐시 적중(Cache Hit) 여부에 따른 응답 시간 차이를 이용해 다른 사용자의 프롬프트 일부를 추론하는 시간 기반 부채널(Side Channel) 위험이 있다는 연구 보고가 있고, 일부 서빙 소프트웨어의 보안 문서도 같은 서버 프로세스 안에서 테넌트 간 격리를 제공하지 않는다고 안내한다. 모든 캐시 공유가 곧바로 정보 노출은 아니며 같은 캐시 공유 구조, 공격자의 요청 접근, 측정 가능한 시간 차이 같은 조건이 필요하다. 실제 위험은 서빙 소프트웨어·캐시 격리·키 구성·설정에 따라 다르므로 **캐시를 어느 범위에서 공유하는지**를 확인하고, 민감한 용도에서는 사용자·테넌트 단위로 분리하거나 공유를 끈다.
- 테넌트 격리(Tenant Isolation)는 **전용 인스턴스(강한 분리, 비용 큼)** 와 **공유 인스턴스+논리 분리(비용 효율, 분리 검증 필요)** 의 절충이다. 격리 수준은 데이터 민감도와 위험 등급으로 정한다 → [AI Infrastructure Fundamentals 3.5 구조적 절충(Architectural Trade-off)](ai-infrastructure-fundamentals.md#35-구조적-절충).

### 3.5 서빙 소프트웨어와 의존성

서빙 환경은 모델 외에 **추론 서버, 런타임·프레임워크, 컨테이너 이미지, 드라이버, 운영체제**로 이루어진다. 이들의 취약점이 모델과 무관하게 침해 경로가 된다.

| 구성요소 | 관리 방법 |
|---------|---------|
| 추론 서버·프레임워크 | 버전 고정(Version Pinning), 취약점 공지 확인, 갱신 절차와 시험 |
| 컨테이너 이미지 | 신뢰하는 레지스트리, 최소 이미지(Minimal Image), 이미지 서명(Image Signing)·스캔 |
| 드라이버·펌웨어 | 호환성 검증 후 갱신, 가속기 호스트 관리 |
| 사용자 정의 코드 | 전처리·후처리·플러그인 코드는 일반 코드 검토·시험 대상 |
| 의존성 목록 | SBOM(Software Bill of Materials)·구성요소 목록 유지 → [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) |
| 관리·메트릭 엔드포인트 | 필요한 곳에만 노출, 인증 |

- 패치는 **서빙 중단·성능 변화**와 맞물려 지연되기 쉽다. 영향을 줄이는 롤링 갱신(Rolling Update)·카나리 배포 절차를 미리 만든다 → [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md).
- 오래된 모델과 서빙 환경(레거시)은 지원이 끝나도 쓰이는 경우가 많다. 이때는 노출 제한, 사용 제한 같은 **보완 통제(Compensating Control)**를 기록한다.
- 서빙 소프트웨어의 기본 설정과 취약점 사례는 제품·버전마다 다르므로, 이 문서는 특정 제품을 일반화하지 않고 점검 항목으로만 다룬다.

### 3.6 서빙 중 모델 가중치 보호

모델 가중치(Weights)는 서빙 중 **디스크, 메모리, 가속기 메모리, 네트워크 전송 구간**에 존재한다. 저장소·키·서명의 인프라 통제는 [Model & Data Asset Protection](model-data-asset-protection.md)에 있고, 이 절은 서빙 시점의 확인 사항만 쓴다.

| 위치 | 확인할 것 |
|------|---------|
| 모델 저장소 → 서빙 | 신뢰 경로로 전송(암호화), 가져올 때 무결성(Integrity) 확인 |
| 서빙 호스트 디스크 | 접근 통제, 필요 시 저장 시 암호화(Encryption at Rest), 캐시된 가중치 파일의 권한 |
| 메모리·가속기 메모리 | 같은 호스트의 다른 프로세스·사용자의 접근 가능성, 공유 환경의 격리 |
| 엣지·단말 배포 | 모델 파일이 조직 밖 장비에 있어 추출·변조 위험, 암호화·변조 확인의 한계 |

- 가중치를 **볼 수 있는 사람**(운영자, 관리자 권한자)을 제한한다. 서빙 호스트에 접근하는 계정은 가중치 접근 권한을 가질 수 있다.
- 추론 API를 통한 **질의 기반 복제(Query-based Model Extraction)**와 **파일 유출**은 다른 경로다. 전자는 쿼터·탐지로, 후자는 접근 통제·암호화·모니터링으로 줄인다.
- 하드웨어 기반 보호(신뢰 실행 환경(TEE:Trusted Execution Environment), 기밀 컴퓨팅(Confidential Computing))로 서빙 중 가중치·입력을 보호하려는 경우 **보호 범위와 증명 검증, 신뢰 조건**을 확인한다. 이 기술이 모든 위협을 막는 것은 아니다 → [AI Third-Party & Supply Chain Governance 3.5 인프라와 실행 환경](../ai-governance/ai-third-party-supply-chain-governance.md#35-인프라와-실행-환경).

### 3.7 로그와 관측

서빙 로그는 탐지와 사고 대응(Incident Response)에 필요하지만 **프롬프트·출력에 개인정보와 기밀이 들어간다.**

| 항목 | 방침 |
|------|------|
| 무엇을 기록 | 요청 메타데이터(시간, 호출자, 모델·버전, 크기, 지연, 상태 코드), 쿼터 이벤트, 오류. 내용 기록은 필요한 경우로 제한 |
| 내용 기록 | 기록한다면 마스킹·최소화, 접근 통제, 보존 기한 |
| 보호 | 로그의 무결성과 접근 통제, 변조·삭제 방지 |
| 활용 | 이상 사용량·남용 탐지, 사고 때 재구성 |

- 상세한 수집·마스킹·상관·탐지 설계는 [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md)에 있고, 노출 경로는 [Sensitive Information Disclosure 3.3 파이프라인 — 로그·관측 도구·파생 데이터](../llm-security/sensitive-information-disclosure.md#33-파이프라인--로그관측-도구파생-데이터)에 있다.

### 3.8 변경과 롤아웃

| 통제 | 설명 |
|------|------|
| 버전 고정 | 서빙이 참조하는 모델·이미지·설정 버전을 명시하고 이름만으로 참조하지 않음 |
| 단계적 롤아웃(Staged Rollout) | 일부 트래픽에 먼저 적용하고 지표를 본 뒤 확대(카나리) |
| 롤백 | 이전 모델·설정으로 신속히 되돌릴 수 있게 이전 버전을 보존하고 되돌리기를 시험 |
| 변경 승인·기록 | 누가 어떤 모델·설정을 운영에 올렸는지 기록 → [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md) |
| 변경 후 재평가 | 모델·프롬프트·설정이 바뀌면 보안·성능 시험을 다시 수행 → [AI Risk & Impact Assessment 3.5 재평가 계기](../ai-governance/ai-risk-impact-assessment.md#35-재평가-계기) |

- 롤백과 서비스 중지는 **모든 플랫폼이 기본으로 제공하는 기능이 아니라 조직이 준비해야 할 능력**이다. 사고 때 쓰려면 사전에 시험해 둔다. 이전에 검증된 모델 버전과 배포 아티팩트를 보존하고, 모델 가중치만이 아니라 토크나이저·런타임·프롬프트 템플릿·검색 인덱스·설정의 호환성을 함께 관리하며, 롤백이 데이터·API 호환성을 깨지 않는지, 비상시 추론 요청 차단이나 대체 경로 전환이 가능한지, 모델 교체·중지 권한이 통제·기록되는지 확인한다 → [AI Incident Response & Recovery](ai-incident-response-recovery.md).

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 추론 서버에 직접 접근하는 경로가 열려 있음 | 게이트웨이의 인증·쿼터 우회 | 추론 서버는 게이트웨이에서만 접근되게 네트워크 제한 |
| 관리 인터페이스를 추론과 같은 경로로 노출 | 모델·설정 변경, 정보 노출 | 관리 경로 분리, 강한 인증, 접근 제한 |
| 서빙 소프트웨어의 기본값을 확인하지 않음 | 인증되지 않은 접근이 가능하면 무단 추론·운영 기능 실행·정보 노출 위험이 커질 수 있음 | 기본값 점검과 하드닝 기준선(Baseline) |
| 인증만 있고 모델·데이터별 권한이 없음 | 인증된 사용자가 허용되지 않은 모델·데이터 이용 | 모델·기능·데이터 단위 인가 |
| 요청 수만 제한 | 비용이 큰 요청으로 자원 소진 | 토큰·시간·동시성·예산 제한 병행 |
| 한 풀에서 모든 호출 처리 | 한 사용자의 폭주가 전체 장애 | 풀 분리, 사용자·테넌트별 제한 |
| 폴백 경로가 통제를 우회 | 장애 때 보호가 사라짐 | 폴백도 같은 인증·제한 적용 |
| 신뢰할 수 없는 파일을 서버에서 그대로 파싱·로딩 | 파서·로더 취약점이 있으면 코드 실행 위험 | 격리된 환경 처리, 안전 형식, 의존성 갱신 |
| 캐시·세션을 사용자 사이에서 공유 | 구조와 공격 조건에 따라 시간 기반 부채널로 프롬프트 추론 위험 | 공유 범위 확인, 민감 용도에서 분리 |
| 모델 서버의 송신을 제한하지 않음 | 침해 시 반출·외부 명령 | 송신 허용 목록 |
| 로그에 프롬프트·출력 전체를 무기한 저장 | 민감 정보 노출 | 최소화·마스킹·보존 기한 |
| 롤백을 시험하지 않음 | 사고 때 되돌리지 못함(모델만 되돌려도 토크나이저·템플릿·인덱스 호환 문제가 남을 수 있음) | 이전 버전·관련 구성요소 보존과 정기 시험 |
| 사용량 상한·알림이 없음 | 탈취된 키로 비용 누적 | 예산 상한·알림·키 회수 절차 |

**어디에 쓰이는가**

- 외부 공개 서비스: 공개 API의 인증·쿼터·남용 탐지 설계.
- 내부 LLM 플랫폼: 호출자별 권한과 테넌트 격리.
- 에이전트: 도구 호출 경로의 최초 요청자 확인과 연쇄 제한 → [Agentic AI Systems](../fundamentals/agentic-ai-systems.md).
- 점검: 서빙 환경의 시험 → [AI Security Testing](../ai-security-assessment/ai-security-testing.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 서빙 형태별 통제 위치

| 서빙 형태 | 조직이 직접 통제하는 부분 | 확인에 의존하는 부분 |
|---------|-----------------------|-------------------|
| 외부 모델 API 사용 | 호출 키 관리, 호출 권한, 입력 데이터 범위, 앱 쪽 입력·출력 처리, 쿼터 | 공급자 서빙 인프라, 모델 변경, 공급자 로그·보존 |
| 관리형 플랫폼 | 엔드포인트 인증·권한 설정, 네트워크 구성, 로그 설정, 모델 선택 | 플랫폼 인프라, 플랫폼 기능의 적용 범위 |
| 자체 서빙 | 전부(서빙 소프트웨어, 호스트, 가속기, 네트워크, 로그) | 하드웨어·펌웨어 공급자, 서빙 소프트웨어의 취약점 공지 |
| 엣지·단말 | 모델 배포·업데이트 | 단말 환경(조직 밖), 변조·추출 방지의 한계 |

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 노출 | 서빙의 모든 노출 경로(공개·내부·배치·관리)가 목록에 있고 경로별 통제가 있는가? |
| 우회 | 추론 서버에 게이트웨이를 거치지 않고 접근할 수 있는가? |
| 인증 | 호출자가 인증되고 키·토큰의 수명·회수가 관리되는가? |
| 인가 | 모델·기능·데이터 단위로 권한이 나뉘고 모델 출력 데이터가 호출자 권한에 근거하는가? |
| 관리 | 관리 인터페이스가 추론 경로와 분리되고 기본값이 점검되었는가? |
| 제한 | 요청률 외에 토큰·시간·동시성·예산이 제한되고 최종 사용자 단위 제한이 있는가? |
| 격리 | 모델 서버가 최소 권한(Least Privilege)·읽기 전용·송신 제한으로 실행되고 테넌트·세션·캐시가 분리되는가? |
| 입력 | 크기·형식·파일 파싱·외부 URL 가져오기가 통제되고 파서는 격리·갱신되는가? |
| 소프트웨어 | 서빙 소프트웨어·이미지·드라이버가 버전 고정·갱신·구성요소 목록 관리 대상인가? |
| 가중치 | 서빙 호스트의 가중치 접근 권한과 저장·전송·메모리 보호가 점검되는가? |
| 로그 | 로그가 내용을 최소화·마스킹하고 무결성·접근 통제·보존 기한이 있는가? |
| 변경 | 롤아웃이 단계적이고 롤백이 시험되었으며 변경 후 재평가가 이뤄지는가? |
| 폴백 | 과부하·장애 시 폴백이 같은 통제를 가지는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| OWASP AISVS 1.01 | AI 시스템 보안 요구사항(Security Requirements) 카탈로그. 서빙·배포 관련 요구는 원문 확인(장 구성은 원문 대조 후 인용) |
| *NIST AI 100-2 E2025* | 공격 분류(모델 추출, 가용성 공격(Availability Attack) 등)의 용어 |
| *NIST SP 800-190* | 컨테이너 보안 지침(이미지·런타임·호스트) |
| *NIST SP 800-207* | 제로 트러스트(Zero Trust) 원칙(호출 주체 인증·인가) |
| *NIST SP 800-207A* | 클라우드 네이티브 환경의 서비스 신원·게이트웨이 기반 접근 통제 모델 |
| CISA·NSA 등의 *Deploying AI Systems Securely* | AI 시스템 배포 환경 보안 모범 사례 지침(법적 의무 아님) |
| MITRE ATLAS | 서빙 환경 대상 공격 기법 참조 |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [AI Infrastructure Fundamentals](ai-infrastructure-fundamentals.md)
- 위협: [Unbounded Consumption](../llm-security/unbounded-consumption.md), [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md), [Excessive Agency](../llm-security/excessive-agency.md), [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md)
- 일반 클라우드·컨테이너: [Container Security](../../cloud-security/cloud-native/container-security.md), [Cloud Network Controls](../../cloud-security/network-security/cloud-network-controls.md)
- 점검: [AI Security Testing](../ai-security-assessment/ai-security-testing.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-190*, *NIST SP 800-207* | 컨테이너 격리, 제로 트러스트 원칙 |
| *NIST AI 100-2 E2025* | 공격 분류 용어 |
| OWASP AISVS 1.01 | 요구사항 카탈로그 참조 |
| CISA·NSA 등의 *Deploying AI Systems Securely* | 배포 환경 지침 참조 |

- 서빙 경로 모델, 특성 표, 노출 경로·제한·입력·격리·소프트웨어·가중치·로그·롤아웃 통제 표는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
