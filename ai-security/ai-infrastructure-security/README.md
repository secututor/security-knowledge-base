# AI Infrastructure Security (AI 인프라 보안)

> 약어: AI=Artificial Intelligence, GPU=Graphics Processing Unit, LLM=Large Language Model, ML=Machine Learning, MLOps=Machine Learning Operations, LLMOps=Large Language Model Operations, API=Application Programming Interface, NIST=미국 국립표준기술연구소, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, SSDF=Secure Software Development Framework, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ISO=국제표준화기구, IEC=국제전기기술위원회, IAM=Identity and Access Management, KMS=Key Management Service

AI가 실제로 **학습되고, 저장되고, 배포되고, 서비스되는 환경**의 보안을 다루는 하위 영역이다. 모델이 어떤 공격을 받는지는 [LLM Security](../llm-security/README.md)와 [ML Security](../ml-security/README.md)가, 조직이 AI를 어떻게 통제하는지는 [AI Governance & Risk](../ai-governance/README.md)가 다룬다. 이 영역은 그 아래에서 **가속기·클러스터·파이프라인·모델 서버·저장소·신원·텔레메트리·사고 대응(Incident Response)** 같은 기반이 어떻게 보호되어야 하는지를 정리한다.
중심 질문은 **AI 워크로드는 일반 서버·컨테이너와 무엇이 달라서 어떤 통제가 더 필요한가, 모델 가중치(Weight)와 학습 데이터(Training Data) 같은 AI 자산을 어디서 어떻게 지키는가, 사고가 나면 모델·데이터·파이프라인을 어떻게 멈추고 되돌리는가**다.
AI 인프라는 새로운 종류의 인프라가 아니라 **기존 클라우드·컨테이너·CI/CD(Continuous Integration/Continuous Delivery) 인프라 위에 고가의 가속기, 큰 모델 파일, 대용량 데이터, 확률적으로 동작하는 서비스가 얹힌 것**이다. 그래서 이 영역은 [Cloud Security](../../cloud-security/README.md)와 [Security Fundamentals](../../security-fundamentals/README.md)의 통제를 그대로 전제하고, AI에서 달라지거나 더 중요해지는 부분만 더한다.

> **구분 주의**: 외부에서 받은 모델·데이터셋의 변조·위장 같은 **공급망 공격과 그 기술 통제**는 [LLM Supply Chain](../llm-security/llm-supply-chain.md)에, 외부 AI 공급자의 **실사(Due Diligence)·계약·책임 분담**은 [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md)에 있다. 이 영역은 조직 안에서 모델과 데이터가 **저장·처리·배포되는 기반의 통제**를 다룬다. 사업자·제품 중립으로 쓰며, 특정 사업자의 기능명은 일반 개념의 이름으로 쓰지 않는다.

---

## 1. AI 인프라 보안 지도

### 1.1 AI 인프라의 구성

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["데이터<br>수집·저장"] --> B["학습·평가<br>파이프라인"]
    B --> C["모델 저장소<br>승인·배포"]
    C --> D["서빙·추론<br>API"]
    D --> E["애플리케이션<br>에이전트"]
    P["기반<br>가속기·클러스터·클라우드"] --- B
    P --- D
    X["공통 통제<br>신원·키·텔레메트리"] --- A
    X --- C
    X --- D
```

텍스트 설명: 데이터가 수집·저장되어 학습·평가 파이프라인으로 들어가고, 승인된 모델이 모델 저장소(Model Registry)를 거쳐 서빙·추론(Inference) API로 배포되어 애플리케이션과 에이전트가 사용한다. 학습과 서빙은 가속기·클러스터·클라우드 같은 기반 위에서 돌고, 신원·키·텔레메트리 같은 공통 통제가 데이터·저장소·서빙 전반을 가로지른다. 이 그림은 이 지식베이스가 정리한 **개념 모델**이며 모든 AI 시스템이 같은 구성을 갖는다는 뜻이 아니다.

| 질문 | 다루는 내용 | 문서 |
|------|-----------|:---:|
| AI 인프라는 무엇으로 이루어지고 어디가 공격 표면인가? | 구성요소, 배포 형태(클라우드·온프렘·하이브리드, 호스팅형·자체 운영), 신뢰 경계(Trust Boundary), 구조적 절충(Architectural Trade-off) | [01](ai-infrastructure-fundamentals.md) |
| 가속기와 클러스터는 어떻게 보호하는가? | 멀티테넌트 환경의 격리, 메모리 초기화·잔존 데이터 관리, 드라이버·펌웨어, 고속 상호 연결(High-speed Interconnect), 하드웨어 기반 보호, 물리 환경 | [02](gpu-accelerator-security.md) |
| 모델 서버와 추론 API는 어떻게 보호하는가? | 인증·권한·쿼터, 입력 한계, 워크로드 격리(Workload Isolation), 서빙 구성요소의 노출, 가용성(Availability) 통제 | [03](model-serving-inference-security.md) |
| 학습·배포 파이프라인은 어떻게 지키는가? | 데이터 수집·학습·평가·배포 흐름, 실험 환경, 승인·검증 게이트, 롤백, 계보 | [04](mlops-llmops-pipeline-security.md) |
| 모델 가중치와 데이터는 어떻게 지키는가? | 기밀성(Confidentiality)·무결성(Integrity), 암호화·키 관리, 비밀 관리(Secrets Management), 저장소 접근, 삭제 | [05](model-data-asset-protection.md) |
| AI 워크로드와 에이전트의 신원·권한은? | 비인간 신원(Non-Human Identity), 기계 간 인증(Machine-to-Machine Authentication), 최소 권한(Least Privilege)·한시 권한, 실행 경계, 신원 목록·검토 | [06](ai-workload-identity-access.md) |
| 무엇을 기록하고 어떻게 탐지·관리하는가? | AI 텔레메트리, 런타임 탐지, 취약점(Vulnerability)·패치·구성 변경, 노출 목록 | [07](ai-telemetry-detection-posture.md) |
| AI 사고에서는 무엇을 멈추고 어떻게 되돌리는가? | 사고 분류, 격리 조치(Containment), 증거 보존(Evidence Preservation), 포렌식, 근절, 복구, 폐기 | [08](ai-incident-response-recovery.md) |
| 실제 환경에는 어떻게 적용·점검하는가? | 환경별 적용, 아키텍처 검토, 점검 질문 | [09](ai-infrastructure-in-practice.md) |

### 1.2 통제 계층

| 계층 | 보호 대상 | AI에서 더 중요해지는 점 | 문서 |
|------|---------|----------------------|:---:|
| 물리·기반 | 시설, 전원·냉각, 가속기 서버 | 가속기 서버는 고밀도·고전력·고가인 경우가 많으며, 클라우드·클러스터 환경에서는 자원 공유와 물리적 접근 통제(Access Control)가 중요해짐 | [02](gpu-accelerator-security.md) |
| 가속기·클러스터 | GPU·가속기, 드라이버·펌웨어, 고속 상호 연결, 오케스트레이션 | 멀티테넌트 환경의 가속기 자원 격리, 메모리 초기화·잔존 데이터 관리, 드라이버·펌웨어 보안 갱신 | [02](gpu-accelerator-security.md) |
| 워크로드 | 컨테이너·VM, 모델 서버, 노트북·실험 환경 | 모델 파일과 직렬화 형식(Serialization Format)의 안전한 로딩, 대규모 의존성 관리, 실험·개발 환경의 권한과 격리 | [03](model-serving-inference-security.md), [04](mlops-llmops-pipeline-security.md) |
| 파이프라인 | 데이터 수집, 학습, 평가, 배포 | 학습·평가 데이터의 무결성과 출처가 모델 동작에 직접 영향을 미치므로(데이터가 실행 코드라는 뜻이 아님) 데이터 검증·승인·검증 게이트가 중요 | [04](mlops-llmops-pipeline-security.md) |
| 자산 | 모델 가중치, 데이터셋, 임베딩·벡터 저장소 | 모델 가중치는 복제·유출 시 지식재산과 보안상 손실을 낳을 수 있는 핵심 자산이며 접근·저장·배포 방식에 따라 위험이 달라 이를 통제해야 함 | [05](model-data-asset-protection.md) |
| 신원·권한 | 워크로드·에이전트·도구·사람 | 서비스 계정(Service Account)·워크로드 신원(Workload Identity)·에이전트 같은 비인간 신원이 늘어날 수 있고, 에이전트·도구 연동에서는 위임 권한 사슬의 추적·제한이 중요 | [06](ai-workload-identity-access.md) |
| 관측·대응 | 텔레메트리, 탐지, 사고 대응 | 프롬프트·출력·추론 데이터가 로그에 포함되면 민감 정보 노출 위험이 있어 로그 최소화·마스킹·접근 통제가 필요. 모델 롤백·서비스 중지는 모든 플랫폼이 기본 제공하는 기능이 아니라 조직이 준비해야 할 대응 능력 | [07](ai-telemetry-detection-posture.md), [08](ai-incident-response-recovery.md) |

- 아래 계층이 침해되면 위 계층의 통제가 의미를 잃을 수 있다. 예를 들어 모델 저장소의 가중치가 바뀌면 서빙 계층의 입력 검증(Input Validation)이 엄격해도 변조된 모델이 응답한다 → [AI System Architecture & Lifecycle 2.2 아키텍처는 계층이다](../fundamentals/ai-system-architecture-lifecycle.md#22-아키텍처는-계층이다).
- 이 표는 이 지식베이스의 설명용 정리이며 표준이 정한 계층 모델이 아니다. "AI에서 더 중요해지는 점"은 모든 AI 환경에 공통인 사실이 아니라 GPU·대규모 모델 운영 환경에서 두드러질 수 있는 경향이며, 단일 서버·자체 구축 클러스터·관리형 AI 클라우드·외부 API 사용 환경마다 통제 책임과 구현 방식이 다르다.

### 1.3 Security Fundamentals·Cloud Security와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 클라우드 책임·격리 | [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md), [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md) | 가속기 공유·메모리 잔존, 관리형 AI 서비스의 분담 |
| 컨테이너·쿠버네티스 | [Container Security](../../cloud-security/cloud-native/container-security.md), [Kubernetes Security](../../cloud-security/cloud-native/kubernetes-security.md) | 가속기 스케줄링, 모델 서버 이미지, 대형 아티팩트 |
| 클라우드 신원 | [Cloud IAM Fundamentals](../../cloud-security/iam/cloud-iam-fundamentals.md), [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) | 에이전트·도구 신원, 위임 사슬 |
| 암호화·키·비밀 | [Key Management](../../security-fundamentals/cryptography/key-management.md), [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md), [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md) | 가중치 암호화, 서빙 시점의 키 사용, 학습 자격 증명(Credential) |
| 네트워크 | [Cloud Network Architecture](../../cloud-security/network-security/cloud-network-architecture.md), [Network Security Fundamentals](../../security-fundamentals/network-security/network-security-fundamentals.md) | 추론 API 노출, 고속 상호 연결, 학습 클러스터 분리 |
| CI/CD·공급망 | [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) | 데이터·모델 아티팩트의 파이프라인, 승인 게이트 |
| 로그·탐지·대응 | [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md) | 프롬프트·출력 텔레메트리, 모델 롤백, 모델 상태 보존 |
| 취약점·패치 | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) | 모델 서버·프레임워크·드라이버, 레거시 모델 |
| 데이터 보호 | [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md) | 고밀도 저장소의 삭제, 학습 데이터·가중치의 상태별 보호 |
| 물리·환경 | [Physical Security](../../security-fundamentals/physical-security/README.md) | 고밀도 가속기 시설의 전원·냉각·화재 |

### 1.4 다른 AI 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [AI Security Fundamentals](../fundamentals/README.md) | 구성·수명주기, 위협 모델, 환경 격리의 개관 |
| [LLM Security](../llm-security/README.md) | 프롬프트·에이전트·RAG 위협과 통제 — 이 영역은 그 통제가 돌아가는 기반 |
| [ML Security](../ml-security/README.md) | 적대적 공격·모델 탈취·포이즈닝의 기술 — 이 영역은 기반 통제와 대응 |
| [AI Governance & Risk](../ai-governance/README.md) | 정책·위험 등급·공급자 관리 — 이 영역은 요구를 구현하는 기술 통제 |
| [AI Security Assessment](../ai-security-assessment/README.md) | 이 영역의 통제를 점검·시험하는 방법 |
| [Telecom AI Security](../telecom-ai-security/README.md) | 통신망 AI의 인프라 교차 참조 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [AI Infrastructure Fundamentals](ai-infrastructure-fundamentals.md) | AI 인프라 구성요소, 배포 형태(클라우드·온프렘·하이브리드, 호스팅형 vs 자체 운영), 공격 표면(Attack Surface)과 신뢰 경계, 구조적 절충(지연·비용·설명 가능성(Explainability)·통제) | 핵심 |
| 02 | [GPU & Accelerator Security](gpu-accelerator-security.md) | 가속기 공유·격리, 메모리 잔존, 드라이버·펌웨어, 고속 상호 연결, 하드웨어 기반 보호(신뢰 실행), 전력·냉각 등 물리 환경 | 확장 |
| 03 | [Model Serving & Inference Security](model-serving-inference-security.md) | 서빙 스택 구성, 추론 API 인증·권한·쿼터, 입력 한계, 워크로드 격리·샌드박스, 가용성 통제, 모델 서버 노출 | 핵심 |
| 04 | [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md) | 데이터 수집·학습·평가·배포 파이프라인, 실험·노트북 환경, 모델 저장소·승인, 검증 게이트, 롤백, 계보 | 핵심 |
| 05 | [Model & Data Asset Protection](model-data-asset-protection.md) | 모델 가중치·데이터셋의 기밀성·무결성, 암호화·키 관리, 비밀 관리, 저장소 접근, 서명·버전, 삭제 | 핵심 |
| 06 | [AI Workload Identity & Access](ai-workload-identity-access.md) | 비인간 신원(워크로드·에이전트·도구), 기계 간 인증·토큰, 최소 권한·한시 권한, 실행 경계, 신원 목록·검토·감사 | 핵심 |
| 07 | [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md) | AI 텔레메트리 수집·마스킹, 이벤트 상관(Event Correlation), 런타임 탐지, 취약점·패치·구성 변경, 노출·자산 목록(Asset Inventory) | 확장 |
| 08 | [AI Incident Response & Recovery](ai-incident-response-recovery.md) | AI 사고 분류, 에스컬레이션, 격리 조치(롤백·중지·킬 스위치(Kill Switch)), 증거 보존, 포렌식, 근절, 복구·연속성, 폐기 | 확장 |
| 09 | [AI Infrastructure in Practice](ai-infrastructure-in-practice.md) | 환경별 적용(Web·Cloud·5G·AI), 아키텍처 검토 방법, 문서별 핵심 점검 질문 | 확장 |

- **핵심 과정(01·03·04·05·06)**: AI를 직접 운영하는 모든 조직에 해당한다. 구성과 경계를 이해하고(01), 서빙·파이프라인·자산·신원을 보호한다.
- **확장 과정(02·07·08·09)**: 가속기 클러스터를 직접 운영하거나, 운영 단계의 탐지·대응 체계를 만들거나, 환경별로 점검할 때 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 모델·데이터셋 변조, 악성 모델 파일 | 공격과 기술 통제는 [LLM Supply Chain](../llm-security/llm-supply-chain.md), 저장소·서명·접근의 인프라 통제는 05 |
| 외부 AI 공급자 | 실사·계약·책임 분담은 [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md), 서빙 구성은 03 |
| 질의 폭주·모델 복제(Model Replication) | 위협은 [Unbounded Consumption](../llm-security/unbounded-consumption.md), 모델 추출 기술은 [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md), 서빙 쪽 쿼터·격리는 03 |
| 에이전트 권한 과다 | 위협 분석은 [Excessive Agency](../llm-security/excessive-agency.md), 신원·권한 기반은 06 |
| 로그에 남는 민감 정보 | 노출 경로는 [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md), 수집·마스킹·보존 설계는 07 |
| 학습 데이터 오염 | 공격은 [Data & Model Poisoning](../llm-security/data-model-poisoning.md)·[ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md), 수집·승인 파이프라인은 04 |
| 일반 클라우드·컨테이너 보안 | [Cloud Security](../../cloud-security/README.md), 가속기·모델 서버 특성만 이 영역 |
| 사고 대응 일반 | [Incident Response](../../security-fundamentals/security-operations/incident-response.md), AI 고유 격리·복구는 08 |
| 정책·위험 등급·감사 | [AI Governance & Risk](../ai-governance/README.md) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>구성·경계"] --> B["02<br>가속기"]
    A --> C["03<br>서빙"]
    A --> D["04<br>파이프라인"]
    A --> F["06<br>신원"]
    D --> E["05<br>자산 보호"]
    C --> E
    F --> E
    C --> G["07<br>탐지·관리"]
    D --> G
    G --> H["08<br>사고 대응"]
    B --> I["09<br>실무"]
    E --> I
    H --> I
```

텍스트 설명: 구성과 경계(01)가 가속기(02), 서빙(03), 파이프라인(04), 신원(06)의 출발점이다. 파이프라인과 서빙, 신원이 자산 보호(05)로 모이고, 서빙과 파이프라인에서 나오는 텔레메트리가 탐지·관리(07)와 사고 대응(08)으로 이어진다. 가속기, 자산 보호, 사고 대응이 실무(09)에서 환경별 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **구성과 신뢰 경계** — 무엇이 어디서 돌고 누가 접근하는가 (01)
2. **서빙과 파이프라인** — 사용자와 데이터가 들어오는 두 문 (03, 04)
3. **자산과 신원** — 가중치·데이터와 사람이 아닌 신원의 통제 (05, 06)
4. **필요에 따라** — 가속기(02), 탐지·관리(07), 사고 대응(08)
5. **실무 적용** — 환경별 점검 (09)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| AI 위험 관리(Risk Management) | 자발적 프레임워크(Voluntary Framework) | *NIST AI RMF 1.0* — AI 위험 관리 틀. 인프라 통제의 위험 판단 근거로 참고 | [01](ai-infrastructure-fundamentals.md) |
| AI 공격 분류 | 분류·용어 자료 | *NIST AI 100-2 E2025* — 적대적 머신러닝(Adversarial Machine Learning)의 공격·완화 분류와 용어. 인프라 통제의 위협 근거로 참고 | [01](ai-infrastructure-fundamentals.md), [03](model-serving-inference-security.md), [05](model-data-asset-protection.md) |
| 보안 검증 | 커뮤니티 기반 검증 표준 | OWASP AISVS 1.01(정식 발표판 기준, 개발 중인 판은 기준에서 제외) — AI 시스템의 기술적 보안 요구사항(Security Requirements) 카탈로그. 인프라 보안 요구를 포함하며 장 구성은 원문 확인. 법적 지위나 국제표준과 같은 지위를 갖지 않음 | [03](model-serving-inference-security.md), [04](mlops-llmops-pipeline-security.md), [05](model-data-asset-protection.md), [09](ai-infrastructure-in-practice.md) |
| 공격 기법 | 지식 베이스 | MITRE ATLAS — AI 시스템 대상 공격 전술·기법·사례(Tactics, Techniques, and Case Studies) | [07](ai-telemetry-detection-posture.md), [08](ai-incident-response-recovery.md) |
| 개발 실무 | 지침 | *NIST SP 800-218*(SSDF) — 안전한 소프트웨어 개발 실천(Secure Software Development Practices). *NIST SP 800-218A* — 생성형 AI(Generative AI)·이중 용도 파운데이션 모델(Dual-Use Foundation Model) 개발을 위한 SSDF 커뮤니티 프로파일 | [04](mlops-llmops-pipeline-security.md) |
| 컨테이너 | 지침 | *NIST SP 800-190* — 애플리케이션 컨테이너 보안 지침(Application Container Security Guide) | [03](model-serving-inference-security.md), [04](mlops-llmops-pipeline-security.md) |
| 아키텍처 | 지침 | *NIST SP 800-207* — 제로 트러스트(Zero Trust) 아키텍처 | [01](ai-infrastructure-fundamentals.md), [06](ai-workload-identity-access.md) |
| AI 안전한 배포·데이터 보안 | 정부 기관 공동 지침 | NSA 인공지능보안센터(Artificial Intelligence Security Center)가 CISA·FBI와 협력국 사이버보안 기관과 함께 낸 공동 정보 시트(Joint Cybersecurity Information Sheet) *Deploying AI Systems Securely*, 그리고 NSA·CISA·FBI와 협력국 기관의 *AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems* — AI 시스템 배포·데이터 보안에 관한 권고·모범 사례. 법적 의무가 아니며 계약·규제·내부 정책이 준수를 요구하면 해당 조직에는 별도 의무가 생길 수 있음 | [03](model-serving-inference-security.md), [05](model-data-asset-protection.md) |
| 정보보호 관리체계(Information Security Management System) | 국제표준(요구사항, 인증 가능) | *ISO/IEC 27001*·*27002* — 정보보호 관리체계와 통제. AI 인프라의 일반 통제 틀로 참고. 유료 표준이므로 명칭·역할만 인용 | [01](ai-infrastructure-fundamentals.md), [09](ai-infrastructure-in-practice.md) |

- 성격 열의 구분은 [AI Governance & Risk 3. 기준 표준](../ai-governance/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- **표준 요구사항과 구현 예시를 구분한다.** 관리체계 표준은 요구사항을 정할 뿐 특정 가속기 격리 기술이나 모델 롤백 구현을 지정하지 않는다.
- **기술 통제와 제품 기능을 구분한다.** 신뢰 실행 환경(TEE:Trusted Execution Environment), 가속기 메모리 격리, 모델 서명, 킬 스위치는 통제 수단이며 특정 제품이 이를 어떻게 제공하는지는 별도로 확인할 사항이다.
- **적용 조건을 표시한다.** 단일 서버, 자체 구축 클러스터, 관리형 AI 클라우드, 외부 API 사용 환경은 통제 책임과 구현 방식이 다르다.
- 유료 표준(*ISO/IEC*)은 원문을 옮기지 않고 명칭·역할·공개 요약만 둔다.
- 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따르며, 그 표에 없는 자료는 각 문서가 인용한 판을 문서에 적는다. 공통 정의는 [AI Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **프롬프트 인젝션(Prompt Injection)·에이전트·RAG 위협과 통제** → [LLM Security](../llm-security/README.md)
- **적대적 공격·모델 추출·포이즈닝 기술** → [ML Security](../ml-security/README.md)
- **외부 모델·데이터셋의 변조·위장 공격과 기술 통제** → [LLM Supply Chain](../llm-security/llm-supply-chain.md)
- **외부 AI 공급자의 실사·계약·책임** → [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md)
- **정책·위험 등급·감사** → [AI Governance & Risk](../ai-governance/README.md)
- **점검 항목·시험·레드팀(Red Teaming)·보고서 양식** → [AI Security Assessment](../ai-security-assessment/README.md)
- **일반 클라우드·컨테이너·IAM·로깅** → [Cloud Security](../../cloud-security/README.md)
- **통신망 AI 교차 참조** → [Telecom AI Security](../telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 AI 인프라 개념 |
|------|----------------------|
| Cloud | 관리형 AI 서비스의 공동 책임(Shared Responsibility), 가속기 인스턴스 격리, 클라우드 키 관리 → [Cloud Security](../../cloud-security/README.md) |
| Security Operations | AI 텔레메트리의 수집·상관, AI 사고 대응 → [Security Operations](../../security-fundamentals/security-operations/README.md) |
| Cryptography | 가중치·데이터 암호화, 키 수명주기(Key Lifecycle) → [Cryptography](../../security-fundamentals/cryptography/README.md) |
| Physical Security | 고밀도 가속기 시설의 전원·냉각·화재 → [Physical Security](../../security-fundamentals/physical-security/README.md) |
| PQC | 장기 보관 모델·데이터의 암호 전환 → [PQC Security](../../pqc-security/README.md) |
| 5G | 통신망 AI 모델의 배포·무결성 → [O-RAN AI/ML 모델 포이즈닝](../../5g-security/security-risks/09-oran-security/README.md) |
