# AI Infrastructure Fundamentals

> 약어: AI=Artificial Intelligence, GPU=Graphics Processing Unit, LLM=Large Language Model, API=Application Programming Interface, NIST=미국 국립표준기술연구소, SP=Special Publication, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ISO=국제표준화기구, IEC=국제전기기술위원회, VM=Virtual Machine

AI가 돌아가는 **인프라의 구성과 신뢰 경계(Trust Boundary)**를 처음 잡는 문서다. AI 시스템의 데이터·모델·서빙 구조 자체는 [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md)에, 구성요소별 공격 표면은 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)에 있다. 이 문서는 그 구조를 **어디까지가 우리 통제이고, 무엇을 어느 배포 형태로 운영하며, 경계를 어디에 긋는가**라는 인프라 관점으로 다시 읽는다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

AI 인프라는 AI 워크로드를 **학습·평가·저장·배포·서비스**하는 데 쓰이는 컴퓨팅(CPU·GPU 같은 가속기), 스토리지, 네트워크, 오케스트레이션, 파이프라인, 모델 저장소(Model Registry), 서빙 환경, 그리고 그 위의 신원(Identity)·키·관측 체계를 묶어 부르는 말이다. 새로운 종류의 인프라가 아니라 기존 클라우드·컨테이너·CI/CD(Continuous Integration/Continuous Delivery) 인프라 위에 고가의 자원과 큰 아티팩트, 데이터 의존성이 더해진 것이다.

비유하면 **대형 연구소의 시설 관리**다. 값비싼 장비(가속기), 귀한 시료(데이터와 모델 가중치(Weight)), 실험실(학습 환경), 고객 접수 창구(서빙)가 있다. 장비를 누가 쓰는지, 시료가 어디서 어디로 이동하는지, 실험실과 접수 창구 사이에 어떤 문이 있는지를 정해 두지 않으면, 한 구역의 문제가 연구소 전체로 번진다.

| 질문 | 절 |
|------|:---:|
| AI 인프라는 일반 인프라와 무엇이 다른가? | [2.1](#21-일반-인프라와-달라지는-점) |
| 신뢰 경계는 어디에 긋는가? | [2.2](#22-신뢰-경계) |
| 구성요소마다 무엇을 통제하는가? | [3.1](#31-구성요소와-통제-질문) |
| 어떤 배포 형태를 고르고 무엇을 비교하는가? | [3.2](#32-배포-형태와-선택-기준) |
| 환경은 어떻게 나누는가? | [3.3](#33-환경-분리와-제로-트러스트) |
| 기본 하드닝은 무엇인가? | [3.4](#34-기본-하드닝) |
| 보안 통제(Security Control)와 다른 목표가 부딪힐 때는? | [3.5](#35-구조적-절충) |

## 2. 배경 / 원리 (Why & How)

### 2.1 일반 인프라와 달라지는 점

아래는 일반 IT 인프라와 비교한 **경향**이다. 모든 AI 환경이 같은 정도로 해당하지는 않으며, 소규모 환경이나 외부 API만 쓰는 환경에서는 일부가 해당하지 않는다.

| 특성 | 의미 | 보안에서 달라지는 점 |
|------|------|-------------------|
| 고가의 공유 자원 | 가속기는 비싸 여러 작업·사용자가 나눠 쓰는 경우가 많음 | 자원 격리, 작업 사이 초기화, 비용 남용 |
| 큰 아티팩트 | 모델 가중치와 체크포인트, 데이터셋이 매우 큼 | 저장·전송·암호화·백업 비용, 사본 관리 |
| 데이터가 동작을 결정 | 학습·참조 데이터의 변화가 모델 동작에 직접 영향(데이터가 실행 코드라는 뜻은 아님) | 데이터 출처·무결성(Integrity)이 인프라 통제의 일부 |
| 확률적·가변적 서비스 | 생성형 모델은 모델 설정·샘플링·버전·입력에 따라 같은 입력에도 출력이 달라질 수 있고, 요청당 비용 차이가 큼(모든 AI 서비스가 비결정적인 것은 아님) | 입력·요청 제한, 시험 결과의 해석 |
| 실험 중심 환경 | 연구·개발·학습 환경에서 연구자·개발자가 노트북·실험 환경에서 자유롭게 코드를 실행(운영 환경까지 그런 것은 아님) | 권한 과다, 자격 증명(Credential) 노출, 운영과의 분리 |
| 빠른 변화 | 프레임워크·모델·드라이버가 자주 바뀜 | 패치·변경 관리(Change Management), 의존성 그래프(Dependency Graph) |
| 외부 의존 | 모델·데이터·서비스를 외부에서 받는 경우가 많음 | 공급자 변경·중단, 출처 확인 |

- 위 목록은 이 지식베이스의 설명용 정리이며 표준이 정한 분류가 아니다. 항목들은 AI 인프라에만 있는 고유 속성이 아니라, 일반 IT 인프라에도 있는 특성이 대규모 모델의 개발·학습·서빙 환경에서 규모·비용·운영 복잡성·보안 영향 면에서 두드러질 수 있다는 뜻이다. 실제 정도는 구축 형태·규모·서비스 유형에 따라 다르다.
- AI 인프라 통제의 상당 부분은 **기존 통제를 AI 자원에 빠짐없이 적용하는 것**이다. 새 기술이 필요한 곳은 가속기 공유, 대형 모델 파일 취급, 서빙 시의 요청 비용, 데이터·모델 아티팩트의 승인 같은 일부다.

### 2.2 신뢰 경계

신뢰 경계(Trust Boundary)는 **서로 다른 신뢰 수준의 주체·구성요소가 만나는 선**이다. 경계를 넘는 데이터와 요청마다 인증·검증·제한이 필요하다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자·외부 시스템"] --> S["서빙 영역<br>API·모델 서버"]
    S --> M["모델 저장소<br>승인된 모델"]
    D["데이터 영역<br>원천·학습 데이터"] --> T["학습 영역<br>학습·평가"]
    T --> M
    V["외부 공급자<br>모델·데이터·API"] --> T
    S --> V
    A["관리 영역<br>관리 콘솔·키·CI/CD"] --- S
    A --- T
    A --- M
```

텍스트 설명: 사용자와 외부 시스템은 서빙 영역으로만 들어오고, 서빙 영역은 승인된 모델을 모델 저장소에서 가져온다. 학습 영역은 데이터 영역의 데이터로 모델을 만들고 결과를 모델 저장소에 올린다. 외부 공급자는 학습 영역으로 모델·데이터를 들여오거나 서빙 영역이 외부 API를 호출하는 경로가 된다. 관리 영역은 서빙·학습·모델 저장소를 모두 바꿀 수 있어 가장 높은 권한이 모이는 곳이다. 이 그림은 설명용 모델이며 모든 환경이 같은 영역 구분을 쓰지는 않는다.

- **서빙 영역은 가장 바깥**이다. 사용자 입력이 처음 닿는 곳이므로 가장 엄격한 입력·요청 통제가 필요하다 → [Model Serving & Inference Security](model-serving-inference-security.md).
- **학습 영역은 가장 느슨해지기 쉽다.** 연구자의 실험 편의로 권한이 넓어지기 쉬운데, 이곳에서 만든 모델이 운영으로 올라간다. 운영 환경과 자격 증명(Credential)·네트워크를 분리해야 학습 환경의 침해가 서빙으로 번지지 않는다 → [AI Security vs Safety 3.5 AI 환경 격리](../fundamentals/ai-security-vs-safety.md#35-ai-환경-격리).
- **모델 저장소는 두 영역을 잇는 지점**이다. 여기에 올라간 아티팩트가 서빙으로 신뢰되어 흘러가므로 누가 올리고 누가 승인하는지가 핵심 통제다 → [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md).
- **관리 영역은 권한이 모이는 곳**이다. 관리 평면에 과도한 권한이 집중되거나 다른 영역과 분리되지 않으면, 관리 영역의 침해가 워크로드 배포·서빙·학습 자원·모델 저장소로 확산될 수 있다. 실제 영향 범위는 권한 구조와 네트워크·저장소 분리 수준에 따라 달라진다. 관리 콘솔·키·파이프라인 권한을 별도로 보호한다 → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md).
- 외부 공급자 경로는 두 방향이다. 들여오는 모델·데이터(공급망(Supply Chain))와 내보내는 입력(데이터 반출(Data Exfiltration))이다.

## 3. 상세 (Details)

### 3.1 구성요소와 통제 질문

구성요소의 역할은 [AI System Architecture & Lifecycle 3.1 AI 시스템 아키텍처](../fundamentals/ai-system-architecture-lifecycle.md#31-ai-시스템-아키텍처)와 [3.9 AI 하드웨어 인프라](../fundamentals/ai-system-architecture-lifecycle.md#39-ai-하드웨어-인프라)에 있다. 아래는 인프라 관점의 **통제 질문**과 이 하위 영역의 문서 위치다.

| 구성요소 | 통제 질문 | 상세 |
|---------|----------|------|
| 가속기·클러스터 | 누가 어떤 자원을 쓰고, 작업 사이에 격리·초기화가 되는가 | [GPU & Accelerator Security](gpu-accelerator-security.md) |
| 학습·실험 환경 | 어떤 권한·자격 증명으로 어떤 데이터에 접근하는가, 운영과 분리되는가 | [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md) |
| 데이터·특징 저장소(Feature Store) | 데이터의 출처·접근·무결성은 어떻게 보증되는가 | [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보) |
| 모델 저장소 | 누가 올리고 승인하고 운영 상태로 바꾸는가 | [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md), [Model & Data Asset Protection](model-data-asset-protection.md) |
| 서빙·게이트웨이 | 누가 호출할 수 있고, 요청은 어떻게 제한·기록되는가 | [Model Serving & Inference Security](model-serving-inference-security.md) |
| 신원·권한 | 워크로드·에이전트·도구에 어떤 신원과 권한이 있는가 | [AI Workload Identity & Access](ai-workload-identity-access.md) |
| 키·비밀 | 가중치 암호화 키, 데이터 접근 자격 증명은 어디서 어떻게 관리되는가 | [Model & Data Asset Protection](model-data-asset-protection.md) |
| 관측 | 무엇을 기록하고 어떻게 탐지하는가 | [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md) |
| 사고 대응 | 모델·데이터·파이프라인을 어떻게 멈추고 되돌리는가 | [AI Incident Response & Recovery](ai-incident-response-recovery.md) |

- 일반 클라우드 인프라의 구성과 테넌트 분리는 [Cloud Infrastructure Components](../../cloud-security/fundamentals/cloud-infrastructure-components.md)에 있다.
- 구성요소를 빠짐없이 **목록으로 관리**하는 것이 출발점이다. 목록에 없는 학습 클러스터, 잊힌 노트북 서버, 오래된 모델 서버가 흔한 침해 경로다. 외부 구성요소의 목록 관리는 [AI Third-Party & Supply Chain Governance 3.3 구성요소 목록](../ai-governance/ai-third-party-supply-chain-governance.md#33-구성요소-목록)에 있다.

### 3.2 배포 형태와 선택 기준

AI 인프라를 어디서 어떻게 운영할지는 보안뿐 아니라 비용·성능·규제·인력의 문제다. 보안 관점의 선택 기준을 정리한다.

| 배포 형태 | 설명 | 통제권·부담(경향) | 보안에서 특히 볼 점 |
|---------|------|-----------------|------------------|
| 외부 모델 API | 사업자가 호스팅하는 모델을 호출 | 인프라 운영 부담은 작고 모델 내부·학습·추론 환경·물리 인프라에 대한 통제는 제한적(입력·출력·계약·접근 정책은 고객이 통제) | 입력 데이터의 외부 전송·보존·학습 이용, 모델 변경, 확인 책임 |
| 관리형 AI 플랫폼 | 플랫폼이 학습·서빙을 운영 | 서비스 범위에 따라 차이가 큼(모델 API만 제공하는 서비스와 고객이 클러스터·런타임을 설정하는 플랫폼은 다름). 설정은 고객 몫 | 공동 책임의 경계, 로그·위치, 기능별 설정 |
| 자체 운영(클라우드 위) | 클라우드 가속기 인스턴스에 직접 구성 | 통제권은 크지만 운영 부담이 큼 | 가속기 공유, 이미지·드라이버 관리, 키·네트워크 |
| 온프레미스 | 조직 시설에 가속기 클러스터 | 시설·물리·인력 부담이 큰 경향. 실제 통제권은 조직의 운영 역량과 외부 유지보수·위탁 범위에 따라 달라짐 | 전원·냉각·물리 보안, 패치·펌웨어 |
| 하이브리드 | 위 형태를 함께 사용 | 일관된 통제 어려움 | 환경 간 정책 불일치, 연결 구간 보호 |
| 엣지·단말 탑재 | 모델을 단말·현장 장비에서 실행 | 모델이 조직 밖 장비뿐 아니라 조직 내부의 공장·매장·기지국 같은 분산 현장 장비에 있을 수도 있음 | 모델 추출(Model Extraction)·변조, 업데이트 경로 |

- 표의 "통제권·부담"은 **경향**이며 절대적인 순위가 아니다. **통제권**(기술적으로 설정·변경·검증할 수 있는 범위)과 **책임**(계약·법률·실제 운영 역할에 따라 지는 보안·개인정보·서비스 책임)은 다르다. 통제권이 크다고 모든 책임을 조직이 단독으로 지는 것은 아니며, 외부 API를 쓴다고 고객의 데이터 처리 책임이 사라지는 것도 아니다.
- 표의 "통제권·부담"은 **경향**이다. 같은 형태라도 사업자·계약·설정에 따라 다르며, 외부 API라고 해서 반드시 안전하지도 위험하지도 않다.
- **호스팅형 vs 자체 운영(Build vs Buy)** 을 정할 때 보안 질문은 다음과 같다.

| 질문 | 호스팅형에 유리한 경우 | 자체 운영에 유리한 경우 |
|------|-------------------|--------------------|
| 데이터를 외부로 보낼 수 있는가 | 입력이 공개·저민감 | 규제·계약·기밀로 외부 전송이 어렵거나 위치 통제가 필요 |
| 모델·설정을 얼마나 통제해야 하는가 | 사업자 기본 통제로 충분 | 모델 버전 고정(Version Pinning)·세부 통제·감사 증거가 필요 |
| 운영 인력이 있는가 | 가속기·MLOps 운영 역량이 부족 | 운영 역량과 시설이 있음 |
| 변경·중단 위험을 감수할 수 있는가 | 대체 경로가 있음 | 서비스 연속성이 핵심 |
| 확인 가능한 증거가 있는가 | 공급자 보고서·계약으로 충분 | 직접 시험·감사가 필요 |

- 선택 결과는 [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md)의 위험 등급과 [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md)의 실사(Due Diligence)와 연결해 기록한다. 하나의 정답은 없고, 같은 조직이 사용 사례별로 다른 형태를 고르는 것이 흔하다.
- 책임 분담은 형태에 따라 달라진다 → [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md), [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임).

### 3.3 환경 분리와 제로 트러스트

| 분리 대상 | 방법(예) | 막으려는 것 |
|----------|--------|-----------|
| 학습·실험 ↔ 운영 서빙 | 계정·네트워크·자격 증명·모델 저장소 권한 분리 | 학습 환경 침해의 운영 전파 |
| 개발·승인·배포 권한 | 직무 분리(SoD:Separation of Duties), 모델 승급 승인 | 한 사람의 단독 운영 반영 |
| 민감 데이터 영역 | 별도 네트워크·접근 통제(Access Control), 데이터 반출 통제 | 학습 환경에서의 데이터 대량 유출 |
| 테넌트·고객 | 데이터·색인·세션·캐시 분리 | 다른 사용자 데이터 노출 |
| 관리 평면 | 관리 콘솔·파이프라인 권한 분리, 강한 인증 | 관리 권한 탈취의 전면 영향 |
| 외부 연결 | 송신 허용 목록(Allowlist), 프록시 | 데이터 반출, 외부 명령 수신 |

- **제로 트러스트(Zero Trust)** 는 네트워크 위치나 소유권만으로 암묵적 신뢰(Implicit Trust)를 주지 않고, 주체와 자원을 중심으로 접근 세션을 맺기 전과 세션 중에도 정책에 따라 인증·인가(Authorization)·평가하는 접근이다 → [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md). AI 인프라에서는 **워크로드·에이전트·도구 같은 사람이 아닌 주체**에도 같은 원칙이 적용된다 → [AI Attack Surface & Threat Model 3.6 AI에서의 제로 트러스트](../fundamentals/ai-attack-surface-threat-model.md#36-ai에서의-제로-트러스트).
- **심층 방어(Defense in Depth)** 로 층을 겹친다. 서빙 입력 검증(Input Validation) 하나에 의존하지 않고, 모델 저장소 승인, 네트워크 분리(Network Segmentation), 권한 제한, 모니터링이 함께 작동하게 한다 → [Defense in Depth](../../security-fundamentals/security-architecture/defense-in-depth.md).
- 분리의 비용이 크면 분리 수준을 낮추고 **보완 통제(Compensating Control)**(추가 모니터링, 한시 권한, 승인 절차)를 둔다. 보완 통제를 두었다면 근거와 한계를 함께 기록한다.

### 3.4 기본 하드닝

하드닝(Hardening)은 구성을 안전한 기준선(Baseline)에 맞추는 일이다. 클라우드·온프렘·하이브리드에 공통인 항목이다. 상세는 일반 인프라 문서에 있다 → [Cloud Secure Configuration](../../cloud-security/posture-compliance/cloud-secure-configuration.md), [Container Security](../../cloud-security/cloud-native/container-security.md), [Kubernetes Security](../../cloud-security/cloud-native/kubernetes-security.md).

| 항목 | AI 인프라에서 특히 확인할 것 |
|------|----------------------|
| 구성 기준선 | 학습·서빙 노드, 가속기 호스트, 노트북·실험 서버가 승인된 이미지·구성에서 출발하는가 |
| 관리 인터페이스 | 노트북 서버, 실험 추적 서버(Experiment Tracking Server), 모델 서버 관리 포트, 오케스트레이션 콘솔이 인터넷이나 불필요하게 넓은 내부 네트워크에 노출되어 있지 않은가, 접근이 인증·인가·네트워크 제한·최소 권한(Least Privilege)·감사 로그로 통제되는가(내부망이라는 이유만으로 안전하지 않음) |
| 패치·갱신 | 프레임워크, 서빙 소프트웨어, 드라이버·펌웨어, 컨테이너 이미지가 정해진 절차로 갱신되는가 → [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |
| 스토리지 | 데이터·체크포인트·모델 저장소가 암호화·접근 통제·공개 설정 점검을 받는가 → [Cloud Storage Security](../../cloud-security/data-protection/cloud-storage-security.md) |
| 비밀 | 학습·서빙 코드·노트북에 자격 증명이 하드코딩되지 않았는가 → [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md) |
| 네트워크 | 학습 클러스터·서빙 영역의 송신이 통제되고 분리되어 있는가 → [Cloud Network Architecture](../../cloud-security/network-security/cloud-network-architecture.md) |
| 이미지·레지스트리 | 컨테이너·VM 이미지를 신뢰하는 레지스트리에서만 받는가 |
| 계정·권한 | 연구자·서비스 계정(Service Account)의 권한이 최소 권한인가 → [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md) |
| 로깅 | 관리 작업과 모델 승급이 기록되는가 → [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md) |

- 하이브리드에서는 **환경마다 같은 기준선이 적용되는지**와 환경을 잇는 연결 구간의 인증·암호화를 점검한다. 환경마다 도구가 달라 정책이 어긋나는 것이 흔한 문제다.
- 하드닝 기준선은 조직이 선택한다. CIS 벤치마크 같은 공개 기준을 참고할 수 있으나 특정 제품·버전에 대한 기준이므로 해당 환경에 맞는지 확인한다.

### 3.5 구조적 절충

보안 통제는 다른 목표와 부딪힌다. 부딪힘을 숨기지 않고 **어떤 근거로 어느 쪽을 택했는지 기록**하는 것이 설계의 일이다. 아래는 이 지식베이스의 정리이며 표준이 정한 목록이 아니다.

| 절충 | 예 | 결정할 때 보는 것 |
|------|----|----------------|
| 보호 ↔ 지연 | 요청 검사·암호화·격리 계층이 추론 지연을 늘림 | 사용 사례의 지연 허용 범위, 검사 위치(비동기 사후 검사 포함) |
| 격리 ↔ 비용 | 전용 가속기·분리 클러스터는 자원 활용률을 낮춤 | 데이터 민감도, 위험 등급, 공유 시 보완 통제 |
| 통제 ↔ 개발 속도 | 승인·검증 게이트가 실험 속도를 늦춤 | 실험 환경과 운영 경로의 구분, 게이트의 위치 |
| 가시성 ↔ 개인정보 | 프롬프트·출력 로그가 탐지에 유용하지만 민감 정보를 담음 | 필요한 필드만 기록, 마스킹, 보존 기한 |
| 가용성(Availability) ↔ 보안 | 장애 시 우회·폴백 경로가 통제를 건너뜀 | 폴백이 같은 보안 수준을 갖는지 |
| 설명 가능성(Explainability) ↔ 성능 | 해석하기 쉬운 모델이 성능이 낮을 수 있음 | → [Responsible AI: Fairness & Transparency 3.5 시스템 수준 영향과 절충](../ai-governance/responsible-ai-fairness-transparency.md#35-시스템-수준-영향과-절충) |
| 통제권 ↔ 운영 부담 | 자체 운영은 통제권이 크지만 인력·시설 부담 | [3.2](#32-배포-형태와-선택-기준) |

- 절충이 항상 양자택일은 아니다. 설계에 따라 두 목표를 함께 개선할 수 있다(예: 캐시를 전부 공유하거나 전부 분리하는 대신 선택적 공유·분리 정책).
- 절충은 **사용 사례별로** 다르다. 같은 조직의 사내 요약 도구와 고객 대면 결정 보조는 다른 선택을 한다.
- 절충 결정은 위험 등급과 승인 기록에 남긴다 → [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md).

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 구성요소 목록이 없음 | 잊힌 학습 서버·노트북 서버·모델 서버가 방치되어 침해 경로가 됨 | 구성요소 목록과 담당자, 주기적 탐색 |
| 학습 환경과 운영 환경을 같은 권한·네트워크로 운영 | 학습 환경 침해가 서빙·모델 저장소로 확산 | 계정·네트워크·자격 증명 분리 |
| 노트북·실험 서버를 광범위하게 노출 | 인증 없는 접근으로 코드 실행·데이터 접근 | 관리 인터페이스 접근 제한, 강한 인증, 세션 제한 |
| 모델 저장소에 누구나 올릴 수 있음 | 승인되지 않은 모델이 서빙으로 흘러감 | 업로드·승급 권한 분리와 승인 |
| 관리 영역 권한을 광범위하게 부여 | 권한이 분리되지 않은 구조에서는 관리 계정 침해가 여러 영역으로 확산될 수 있음 | 관리 권한 최소화, 강한 인증, 별도 감사 |
| 배포 형태를 보안 검토 없이 비용으로만 선택 | 데이터 외부 전송·확인 책임 공백 | 위험 등급·공동 책임을 기준에 포함 |
| 하이브리드 환경의 정책 불일치 | 약한 쪽이 경로가 됨 | 공통 기준선과 환경 간 점검 |
| 장애 시 폴백이 통제를 우회 | 장애 때 보호가 사라짐 | 폴백 경로도 같은 통제를 가지도록 설계 |
| 절충을 기록하지 않음 | 나중에 근거를 설명하지 못함 | 결정과 근거·잔여 위험(Residual Risk)을 승인 기록에 남김 |
| 사업자 기능을 일반 보장으로 믿음 | 제품이 약속하지 않은 보호를 기대 | 기능의 적용 범위·조건을 문서·시험으로 확인 |

**어디에 쓰이는가**

- 아키텍처 검토: 신뢰 경계와 영역 분리를 확인하는 기본 틀 → [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md).
- 위협 모델링: 영역별 공격 표면 식별 → [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md).
- 배포 형태 선택·공급자 평가 → [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md).
- 클라우드 AI 서비스 이용: 공동 책임과 설정 → [Cloud Security](../../cloud-security/README.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 배포 형태별 통제 책임 확인표(설명용)

아래는 조직이 **어느 통제를 누가 실행·확인하는지**를 정리할 때 쓰는 질문표다. 구체 분담은 사업자·서비스·계약마다 다르므로 값을 채워 쓴다.

| 통제 | 확인 질문 | 외부 API | 관리형 플랫폼 | 자체 운영 |
|------|---------|:---:|:---:|:---:|
| 서빙 인프라 패치 | 누가 하고 어떻게 확인하는가 | 계약·보고서 확인 | 플랫폼 + 설정 확인 | 조직 |
| 모델 변경 | 누가 언제 바꾸고 어떻게 알리는가 | 변경 통지 확인 | 설정에 따름 | 조직 |
| 입력 데이터 전송 | 어디로 가고 얼마나 보존되는가 | 계약·설정 | 계약·설정 | 조직 |
| 로그 | 어디에 어떤 내용이 쌓이는가 | 계약·설정 | 설정 | 조직 |
| 접근 권한 | 누가 어떤 자원에 접근하는가 | 계정·키 관리(Key Management) | 플랫폼 권한 + 조직 | 조직 |
| 사고 통지 | 누가 누구에게 언제 알리는가 | 계약 | 계약·플랫폼 | 조직 |

- 이 표는 설명용이며, 구체적 분담은 [AI Third-Party & Supply Chain Governance 3.4 공동 책임](../ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임)과 같이 서비스별 문서·계약으로 확인한다.

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 목록 | AI 인프라 구성요소(가속기 호스트, 학습·실험 환경, 모델 저장소, 서빙, 관리 도구) 목록이 있고 담당자가 있는가? |
| 경계 | 신뢰 경계와 영역(서빙·학습·데이터·관리·외부)이 그려져 있고 경계의 통제가 있는가? |
| 분리 | 학습·실험 환경과 운영 서빙이 계정·네트워크·자격 증명으로 분리되는가? |
| 승급 | 모델 저장소에 올리는 권한과 운영으로 올리는 승인 권한이 분리되는가? |
| 관리 | 관리 콘솔·파이프라인 권한이 최소화되고 강한 인증·감사를 받는가? |
| 노출 | 노트북·실험·모델 서버 관리 인터페이스가 필요한 곳에만 열려 있는가? |
| 형태 | 배포 형태 선택 근거(데이터·통제·운영 역량·변경 위험·증거)가 기록되는가? |
| 하이브리드 | 환경 간 같은 기준선과 연결 구간 보호가 확인되는가? |
| 폴백 | 장애 시 폴백 경로가 같은 보안 통제를 가지는가? |
| 절충 | 보안·지연·비용 절충 결정이 근거와 함께 승인 기록에 남는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-207* | 제로 트러스트 원칙(주체와 자원에 대한 지속적 인증·인가) |
| *NIST SP 800-207A* | 클라우드 네이티브 애플리케이션의 접근 통제를 위한 제로 트러스트 모델(서비스 신원(Service Identity)·게이트웨이·프록시 기반 접근 통제) |
| *NIST AI RMF 1.0* | 위험 식별·관리 틀, 인프라 통제의 위험 판단 근거 |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 공격 분류(인프라 통제의 위협 근거) |
| OWASP AISVS 1.01 | AI 시스템 보안 요구사항(Security Requirements) 카탈로그. 인프라 관련 요구는 원문 확인(장 구성은 원문 대조 후 인용) |
| CISA·NSA 등의 *Deploying AI Systems Securely* | AI 시스템 배포 환경의 보안 모범 사례 지침(법적 의무 아님) |
| *ISO/IEC 27001*·*27002* | 정보보호 관리체계(Information Security Management System)와 통제의 일반 틀(명칭·역할만 인용) |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 다음: [GPU & Accelerator Security](gpu-accelerator-security.md)
- AI 구조·수명주기: [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md), [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- 거버넌스: [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md), [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md)
- 일반 클라우드·아키텍처: [Cloud Security](../../cloud-security/README.md), [Security Architecture](../../security-fundamentals/security-architecture/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-207* | 제로 트러스트 원칙 |
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | 위험 관리(Risk Management) 틀 |
| *NIST AI 100-2 E2025* | 공격 분류 참조 |
| OWASP AISVS 1.01 | 요구사항 카탈로그 참조 |
| CISA·NSA 등의 *Deploying AI Systems Securely* | 배포 환경 보안 지침 참조 |

- 특성 표, 신뢰 경계 모델, 구성요소 통제 질문, 배포 형태 비교, 환경 분리·하드닝·절충 표는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
