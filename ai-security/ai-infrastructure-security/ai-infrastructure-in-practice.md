# AI Infrastructure in Practice

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, API=Application Programming Interface, RAG=Retrieval-Augmented Generation, GPU=Graphics Processing Unit, RAN=Radio Access Network, O-RAN=Open Radio Access Network, RIC=RAN Intelligent Controller, NFV=Network Functions Virtualization, MEC=Multi-access Edge Computing, NIST=미국 국립표준기술연구소, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard

앞선 문서에서 다룬 AI 인프라 통제를 **실제 환경에 어떻게 적용하고 점검하는지** 잇는 문서다. 새 통제를 더하기보다 ① 배포 형태에 따라 어디에 먼저 손을 대는지, ② Web·Cloud·5G·AI 에이전트 환경에서 통제가 어떻게 달라 보이는지, ③ 아키텍처 검토를 어떤 순서로 하는지, ④ 발견사항(Finding)을 어떻게 정리하는지를 다룬다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

AI 인프라 보안은 문서마다 대상이 다르지만(가속기, 서빙, 파이프라인, 자산, 신원(Identity), 텔레메트리, 사고 대응(Incident Response)), 실제 시스템에서는 한 요청과 한 모델이 이 모두를 지나간다. 점검은 문서 단위가 아니라 **"이 모델은 어디서 와서, 어디에 저장되고, 누가 어떤 신원으로 부르고, 무엇이 기록되고, 문제가 생기면 무엇을 멈추는가"** 를 따라가며 한다.

| 질문 | 절·문서 |
|------|--------|
| 우리 배포 형태에서 무엇이 우리 책임인가? | [3.1](#31-배포-형태별-우선순위) |
| Web·API 서비스에 AI를 붙이면? | [3.2](#32-webapi-서비스) |
| 클라우드 AI 플랫폼에서는? | [3.3](#33-cloud-ai-플랫폼) |
| 통신망·엣지에서는? | [3.4](#34-5g통신망과-엣지) |
| 에이전트·도구 연동에서는? | [3.5](#35-에이전트도구-연동-서비스) |
| 아키텍처 검토는 어떤 순서로 하는가? | [3.6](#36-아키텍처-검토-절차) |
| 발견사항은 어떻게 정리하는가? | [3.7](#37-발견사항-정리-예) |
| 문서별로 무엇을 묻는가? | [5.1](#51-문서별-핵심-점검-질문) |

## 2. 배경 / 원리 (Why & How)

### 2.1 하나의 모델을 끝까지 따라가기

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["출처<br>반입·학습<br>04"] --> B["저장<br>자산 보호<br>05"]
    B --> C["실행<br>가속기·서빙<br>02·03"]
    C --> D["호출<br>신원·권한<br>06"]
    D --> E["기록<br>탐지·관리<br>07"]
    E --> F["중지·복구<br>사고 대응<br>08"]
```

텍스트 설명: 모델은 외부 반입이나 학습으로 만들어지고(04), 저장소에 보관되며(05), 가속기와 서빙 환경에서 실행되고(02·03), 사람·워크로드·에이전트가 신원과 권한을 가지고 호출하며(06), 그 과정이 기록·탐지되고(07), 문제가 생기면 멈추고 되돌린다(08). 이 흐름은 이 지식베이스가 정리한 점검용 **개념 모델**이며 표준의 단계가 아니다. 01의 구성요소와 신뢰 경계(Trust Boundary)가 이 흐름 전체의 지도다.

- 흐름의 **이음매**에서 빈틈이 잘 생긴다. 승인된 모델과 서빙이 실제로 로드한 모델이 같은지, 저장소의 접근 기록과 서빙의 호출 기록이 같은 식별자로 이어지는지, 사고 때 멈출 대상이 목록에 있는지를 본다.
- 점검은 구성요소 목록부터 시작한다 → [AI Infrastructure Fundamentals 3.1 구성요소와 통제 질문](ai-infrastructure-fundamentals.md#31-구성요소와-통제-질문).

### 2.2 같은 통제, 다른 책임

같은 통제라도 배포 형태에 따라 **누가 설정·실행하고 누가 확인하는가**가 달라진다. 운영 통제권의 일반적인 출발점은 [AI Third-Party & Supply Chain Governance 3.4 공동 책임(Shared Responsibility)](../ai-governance/ai-third-party-supply-chain-governance.md#34-공동-책임)에 있고, 법률상 책임은 그 표가 아니라 각 주체의 법적 지위와 역할로 따로 판단한다. 아래 절은 그 위에서 **점검자가 먼저 볼 곳**을 정리한다.

## 3. 상세 (Details)

### 3.1 배포 형태별 우선순위

아래는 이 지식베이스의 점검 우선순위 예시이며, 서비스 구성과 계약에 따라 다르다.

| 배포 형태 | 조직이 먼저 볼 것 | 공급자 쪽은 무엇으로 확인하는가 | 관련 문서 |
|----------|----------------|---------------------------|---------|
| 외부 모델 API | 호출 키·게이트웨이, 입력 데이터 범위, 출력 처리, 프롬프트·색인·도구 구성, 모델 변경 감지, 기록 | 계약·데이터 처리 조건, 보안 보고서, 변경 통지 | [03](model-serving-inference-security.md), [06](ai-workload-identity-access.md), [07](ai-telemetry-detection-posture.md), [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md) |
| 관리형 AI 플랫폼 | 계정·권한, 네트워크 노출, 모델 저장소(Model Registry)·배포 권한, 키, 로그 활성화, 플랫폼 기능의 설정 | 공동 책임 문서, 인증·보고서 | [01](ai-infrastructure-fundamentals.md), [04](mlops-llmops-pipeline-security.md), [05](model-data-asset-protection.md), [06](ai-workload-identity-access.md), [07](ai-telemetry-detection-posture.md) |
| 자체 운영(클라우드 인스턴스) | 위 항목 + 서빙 소프트웨어·이미지·드라이버 패치, 가속기 공유 방식, 클러스터 | 인스턴스 아래 계층(물리·하이퍼바이저)의 사업자 보고서 | [02](gpu-accelerator-security.md), [03](model-serving-inference-security.md), [04](mlops-llmops-pipeline-security.md), [05](model-data-asset-protection.md) |
| 자체 운영(온프렘) | 위 항목 + 가속기·펌웨어·고속 연결·관리 경로·물리 환경 | 장비 제조사의 보안 공지·지원(공지는 조직의 패치 적용을 증명하지 않으므로 내부 적용 기록과 함께) | [02](gpu-accelerator-security.md), [07](ai-telemetry-detection-posture.md), [08](ai-incident-response-recovery.md) |
| 엣지·장치 배포 | 모델 파일 보호, 서명 업데이트(오프라인 포함)와 실패 시 복구, 추출 위험, 장치 신원·자격 증명(Credential) 폐기, 분실·탈취 시 보호, 원격 관리 채널 | 장치 제조사의 보안 기능·펌웨어 지원 기간·취약점(Vulnerability) 대응 정책·초기화 절차 | [05](model-data-asset-protection.md), [06](ai-workload-identity-access.md) |

- 외부 모델 API만 쓰는 조직도 **자기 애플리케이션의 프롬프트·검색·도구 구성, 사용자·서비스 신원(Service Identity), 호출 권한, 업무 기록과 사용량 관리**는 직접 책임진다. 모델 내부 운영·실행 기록과 플랫폼 기능의 책임은 계약과 서비스 구성에 따라 공급자와 나뉜다. 공급자 보안 보고서는 고객 쪽 설정까지 보증하지 않는다. "인프라가 없다"는 이유로 점검을 생략하지 않는다 → [MLOps & LLMOps Pipeline Security 3.8 LLMOps에서 더해지는 요소](mlops-llmops-pipeline-security.md#38-llmops에서-더해지는-요소).
- 배포 형태가 여럿 섞인 경우(외부 API + 자체 색인 + 관리형 학습) 형태마다 표를 따로 적용하고, 형태 사이의 데이터 이동 경로를 따로 본다.

### 3.2 Web·API 서비스

웹 서비스에 AI 기능(요약·상담·검색)을 붙이는 경우다.

| 점검 대상 | 확인할 것 | 문서 |
|---------|---------|------|
| 추론 경로 | 사용자 인증·권한이 AI 기능에도 똑같이 적용되는가, 요청 제한·비용 상한 | [Model Serving & Inference Security 3.1](model-serving-inference-security.md#31-노출-경로와-인증인가), [3.2](model-serving-inference-security.md#32-요청-제한과-가용성-통제) |
| 출력 처리 | 모델 출력을 화면·후속 시스템에 넘기기 전 검증 | [Improper Output Handling](../llm-security/improper-output-handling.md) |
| 검색 데이터 | 사용자별 문서 권한이 검색 결과에 유지되는가 | [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 외부 API 키 | 브라우저·앱에 키가 노출되지 않는가, 서버 측 게이트웨이 | [AI Workload Identity & Access 3.2](ai-workload-identity-access.md#32-기계-간-인증과-api-토큰) |
| 기록 | 프롬프트·응답 기록의 수집 수준과 접근 제한 | [AI Telemetry, Detection & Posture 2.2](ai-telemetry-detection-posture.md#22-수집-수준과-흐름) |
| 중지 | AI 기능만 끌 수 있는가(서비스 전체를 내리지 않고) | [AI Incident Response & Recovery 3.4](ai-incident-response-recovery.md#34-격리-조치) |

- 일반 웹 보안의 인증·인가(Authorization)·입력 검증(Input Validation)은 AI 기능에도 그대로 적용된다 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md), [Security Architecture in Practice 3.1 Web·API](../../security-fundamentals/security-architecture/security-architecture-in-practice.md#31-webapi).

### 3.3 Cloud AI 플랫폼

| 점검 대상 | 확인할 것 | 문서 |
|---------|---------|------|
| 계정·환경 분리 | 학습·실험·운영이 계정·네트워크·자격 증명(Credential)으로 나뉘는가 | [AI Infrastructure Fundamentals 3.3](ai-infrastructure-fundamentals.md#33-환경-분리와-제로-트러스트) |
| 관리 권한 | 모델 배포·저장소·키·로그를 바꾸는 권한이 좁고 기록되는가 | [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md) |
| 서비스 신원(Service Identity) | 학습 작업·모델 서버에 붙은 신원과 권한, 신원을 붙이는 권한 | [AI Workload Identity & Access 3.2](ai-workload-identity-access.md#32-기계-간-인증과-api-토큰) |
| 노출 | 엔드포인트·노트북·저장소의 공개 설정 | [Cloud Secure Configuration](../../cloud-security/posture-compliance/cloud-secure-configuration.md) |
| 키·저장 | 가중치(Weight)·데이터 암호화 범위, 키 사용 권한 | [Model & Data Asset Protection 3.3](model-data-asset-protection.md#33-암호화와-키-관리) |
| 가속기 자원 | 생성 권한·쿼터·비용 알림 | [GPU & Accelerator Security 3.6](gpu-accelerator-security.md#36-스케줄링과-격리된-가속기-용량) |
| 기록 | 관리 기록·데이터 접근 기록의 활성화와 중앙 수집 | [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md) |

- 관리형 AI 플랫폼의 기능 이름과 기본값은 사업자마다 다르다. 점검 항목은 기능 이름이 아니라 **보안 목적과 통제 결과**로 적고, 사업자 문서로 어떤 설정이 그 결과를 내는지 확인한다.

### 3.4 5G·통신망과 엣지

통신망에서는 AI가 망 운영(무선 자원 최적화, 이상 탐지, 트래픽 예측)에 쓰이고, 모델이 RAN 지능형 제어기(RAN Intelligent Controller)·NFV·MEC 같은 통신 인프라 위에서 돈다.

| 점검 대상 | 확인할 것 | 문서 |
|---------|---------|------|
| 모델 반입·배포 | 망 제어 애플리케이션과 모델의 출처·서명·승인 | [09-02 Malicious xApp](../../5g-security/security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md), [09-05 AI/ML Model Poisoning](../../5g-security/security-risks/09-oran-security/09-05-AI_ML_Model_Poisoning.md) |
| 학습 데이터(Training Data) | 망 측정·운영 데이터의 무결성(Integrity)과 오염 가능성 | [MLOps & LLMOps Pipeline Security 3.2](mlops-llmops-pipeline-security.md#32-데이터-수집변환의-무결성과-계보) |
| 실행 기반 | 가상화·컨테이너 기반의 격리와 무결성 | [08-06 Multi-Tenant Isolation Failure](../../5g-security/security-risks/08-nfv-cloud/08-06-Multi-Tenant_Isolation_Failure.md), [08-10 Hardware/Platform Integrity Failure](../../5g-security/security-risks/08-nfv-cloud/08-10-Hardware_Platform_Integrity_Failure.md) |
| 엣지 장비 | 기지국·엣지 사이트의 물리 접근, 모델 파일 보호 | [Model & Data Asset Protection 3.8](model-data-asset-protection.md#38-엣지와-조직-밖-배포), [Physical Security in Practice 3.3](../../security-fundamentals/physical-security/physical-security-in-practice.md#33-5g-기지국과-엣지-사이트) |
| 중지·복구 | 모델이 잘못 동작할 때 AI 제어 기능만 끄고 검증된 기존 제어 로직·수동 운영·사전에 정한 대체 동작으로 전환할 수 있는가 | [AI Incident Response & Recovery 3.7](ai-incident-response-recovery.md#37-복구와-업무-연속성) |

- 통신망은 서비스 연속성과 제어 기능의 가용성(Availability)이 중요하므로 AI 기능의 **격리·중지 조치가 기존 망 기능에 미치는 영향**을 미리 평가한다. 모델을 비활성화했을 때 어떤 동작으로 전환되는지와 그 전환 절차가 시험되었는지 확인한다. 이런 대체 동작은 모든 통신망에 공통인 표준 기능이 아니라 통신사업자가 기능별로 설계·시험해야 하는 운영 요구이며, 망 구조 표준(O-RAN 등)은 모델 관리의 배경으로 참고한다.
- 운영 데이터가 바로 온라인 학습(Online Learning)에 들어가는 구조인지, 승인된 일괄 학습(Batch Learning)을 거치는 구조인지에 따라 오염 위험과 통제 위치가 달라진다.
- 통신망 AI의 위협과 구조는 [Telecom AI Security](../telecom-ai-security/README.md)와 [5G Security](../../5g-security/README.md)에서 다룬다.

### 3.5 에이전트·도구 연동 서비스

| 점검 대상 | 확인할 것 | 문서 |
|---------|---------|------|
| 실행 신원 | 에이전트·도구가 누구의 권한으로 실행하는가, 원 사용자 기준의 데이터 범위 확인 | [AI Workload Identity & Access 3.4](ai-workload-identity-access.md#34-위임과-에이전트-신원) |
| 권한 범위 | 도구별 최소 권한(Least Privilege), 고위험 행위의 승인과 한시 권한 | [AI Workload Identity & Access 3.5](ai-workload-identity-access.md#35-최소-권한한시-권한직무-분리) |
| 실행 경계 | 코드 실행 샌드박스, 송신 제한, 자원 상한 | [AI Workload Identity & Access 3.6](ai-workload-identity-access.md#36-실행-경계와-api-범위-제한) |
| 구성 관리(Configuration Management) | 도구·프롬프트·가드레일(Guardrail) 구성의 버전·승인·드리프트(Drift) | [AI Telemetry, Detection & Posture 3.7](ai-telemetry-detection-posture.md#37-구성-관리와-드리프트) |
| 기록 | 원 사용자·각 단계 신원·도구 호출(Tool Calling)·승인 기록 | [AI Workload Identity & Access 3.7](ai-workload-identity-access.md#37-책임-추적과-부인방지) |
| 중지 | 도구 연결 해제, 위임 토큰 폐기, 에이전트 종료를 실제로 시험했는가 | [AI Incident Response & Recovery 3.4](ai-incident-response-recovery.md#34-격리-조치) |

- 위협 분석은 [Excessive Agency](../llm-security/excessive-agency.md)와 [Agentic AI Systems](../fundamentals/agentic-ai-systems.md)에 있다. 이 절은 그 통제가 **인프라에서 실제로 걸려 있는지**를 본다.

### 3.6 아키텍처 검토 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1 범위<br>배포 형태"] --> B["2 구성 목록<br>신뢰 경계"]
    B --> C["3 흐름 추적<br>모델·요청"]
    C --> D["4 통제 확인<br>설정·증거"]
    D --> E["5 대응 능력<br>중지·복구 시험"]
    E --> F["6 발견사항<br>정리·보고"]
```

텍스트 설명: 먼저 검토 범위와 배포 형태를 정하고, 구성요소 목록과 신뢰 경계를 그린다. 모델 하나와 요청 하나를 끝까지 따라가며 각 단계의 통제를 설정과 증거로 확인하고, 중지·롤백·복구가 실제로 되는지 시험 기록으로 확인한 뒤, 발견사항을 정리해 보고한다. 이 그림은 이 지식베이스의 검토 절차 예시이며 표준이 정한 단계가 아니다.

| 단계 | 하는 일 | 증거 예 |
|------|-------|-------|
| 1 범위 | 대상 사용 사례, 배포 형태, 공급자, 위험 등급, 처리 데이터 민감도, 외부 연결·도구 사용, 자율 실행 범위 | 사용 사례 목록, 위험 평가(Risk Assessment) 결과 |
| 2 구성 목록 | 가속기·학습·저장소·서빙·게이트웨이·도구·기록 구성요소와 신뢰 경계 | 구성도, 자산 목록(Asset Inventory), 신원 목록 |
| 3 흐름 추적 | 모델의 출처→저장→실행→호출→기록, 요청의 진입→도구→하위 시스템 | 승인 기록, 해시, 배포 기록, 호출 기록 |
| 4 통제 확인 | 각 단계 통제가 설정되어 있고 작동하는지 | 설정 화면·코드, 정책, 시험 결과 |
| 5 대응 능력 | 롤백·기능 끄기·도구 해제·토큰 폐기·에이전트 종료(서로 대체하지 않음)·파이프라인 중지·복구 시간 | 훈련·시험 기록 |
| 6 정리 | 발견사항·영향·권고·잔여 위험(Residual Risk) | 보고서 → [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md) |

- 위협 도출과 점검 항목 선정은 [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md)과 [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md)를 따른다.
- **설정이 있는 것과 작동하는 것은 다르다.** "서명 검증 기능이 있다"보다 "서빙이 로드한 모델 아티팩트의 해시가 승인된 배포 기록의 해시와 같고, 그 승인 기록과 검증 절차의 무결성이 확인되었다"를, "롤백 절차가 있다"보다 "최근 훈련에서 목표 버전으로 실제 복귀했고 색인·도구 구성·권한·기록까지 정상화되기까지 걸린 시간"을 증거로 쓴다.
- 증거는 설정이 있음 → 활성화됨 → 실제 트래픽에 적용됨 → 우회 경로가 없음 → 시험에서 기대한 결과가 나옴의 순서로 단계를 나눠 본다. 복구 시간은 측정의 시작·끝(탐지부터인지, 격리 결정부터인지, 업무 정상화까지인지)을 정하고, 복구 목표 시간(RTO)과 실제 소요 시간을 구분한다.

### 3.7 발견사항 정리 예

아래는 기록 형식의 예시이며 실제 시스템의 결과가 아니다. 발견사항은 기준·관찰·영향·원인(가설)·권고로 나눠 쓴다 → [AI Assessment Report 3.2 발견사항 기록 양식](../ai-security-assessment/ai-assessment-report.md#32-발견사항-기록-양식).

| 항목 | 예시 1 | 예시 2 |
|------|-------|-------|
| 제목 | 서빙이 변경 가능한 별칭으로 모델을 로드함 | 외부 모델 API 키가 애플리케이션별로 직접 보관됨 |
| 기준 | 운영 배포는 불변 버전 식별자·해시로 참조하고 로드 시 검증 → 04 3.5, 05 3.5 | 외부 키는 비밀 저장소·게이트웨이로 관리하고 키별 상한을 둠 → 06 3.2 |
| 관찰 | 서빙 설정이 별칭만 참조하고 로드 시 해시 확인이 없음. 검토 기간 중 별칭 대상이 두 번 바뀜 | 세 애플리케이션 설정 파일에 같은 키가 있음. 키별 사용량 상한·알림 없음 |
| 영향 | 별칭 변경 권한이 탈취·오용되거나 승인 절차를 우회한 변경이 생기고, 서빙이 변경된 대상의 승인 여부와 해시를 검증하지 않으면 승인되지 않은 버전이 로드될 수 있음(별칭 변경 자체는 정상 운영일 수 있어 승인 기록과 비교) | 공통 키가 유출되면 그 키에 부여된 권한 범위에서 여러 애플리케이션의 API 호출이 무단 사용될 수 있고, 키별 상한·알림이 없어 비정상 호출과 비용 증가를 늦게 발견할 수 있음 |
| 원인(가설) | 승급 절차와 서빙 구성이 따로 관리됨 | 키 발급 절차가 없고 팀별로 직접 등록 |
| 권고 | 서빙이 고정 버전·해시로 참조하고 로드 시 검증, 별칭 변경을 승인 대상으로, 저장소 쓰기 권한 축소 | 공통 키 사용 현황 조사 → 애플리케이션별 키 분리 → 비밀 저장소 → 게이트웨이 → 키별 상한·알림 → 기존 키 폐기·회전(게이트웨이 도입만으로 이미 유출된 키가 무효화되지 않음) |
| 잔여 위험 | 저장소 관리자 권한자의 오남용은 남음(역할 분리, 중요 변경 이중 승인, 변경 감사·이상 탐지, 접근 검토로 보완) | 게이트웨이 자체가 고가치 대상이 됨(관리자 권한 분리, 관리 작업 감사, 우회 경로 차단, 가용성·복구 계획으로 보완) |

- 영향에는 **성립 조건**을 함께 적는다. 결함이 있다는 사실과 그것이 악용될 조건을 나눠 쓰면 우선순위 판단이 정확해진다.
- 한 발견사항에 여러 분류(OWASP 항목, ATLAS 기법, 내부 통제 번호)를 붙일 때는 각각이 원인·경로·결과 중 무엇에 대응하는지 밝힌다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 외부 API만 쓴다고 인프라 점검을 생략 | 키·게이트웨이·LLMOps 구성·기록의 빈틈이 남음 | 배포 형태별 우선순위 적용(3.1) |
| 문서 단위로만 점검 | 단계 사이의 이음매(승인 모델≠로드 모델, 끊긴 기록)를 놓침 | 모델·요청 하나를 끝까지 추적(2.1) |
| 사업자 기능 이름으로 점검 항목을 씀 | 다른 사업자·구성에서 쓸 수 없고 목적이 흐려짐 | 보안 목적·통제 결과로 쓰고 설정은 사업자 문서로 확인 |
| 설정 존재를 작동 증거로 씀 | 실제로는 작동하지 않는 통제를 통과로 판단 | 해시 일치·시험 결과·훈련 기록을 증거로 |
| 중지·롤백을 시험하지 않음 | 사고 때 멈추지 못하거나 서비스 전체를 내림 | 대응 능력 단계(3.6)에서 시험 기록 확인 |
| 통신망에서 모델 중지 시 기본 동작을 확인하지 않음 | 중지가 망 장애로 이어질 수 있음 | 안전한 기본 동작과 시험 |
| 발견사항에 성립 조건을 적지 않음 | 위험이 과대·과소 평가됨 | 영향에 조건, 잔여 위험 분리 |

**어디에 쓰이는가**

- AI 서비스 출시 전 검토: 3.6 절차와 5.1 질문을 출시 승인 자료로 사용 → [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md).
- 정기 점검·감사: 배포 형태별 우선순위와 증거 목록 → [Human Oversight, Accountability & Audit 3.5 AI 감사](../ai-governance/human-oversight-accountability-audit.md#35-ai-감사).
- 공급자 평가: 외부 API·관리형 플랫폼의 확인 자료 → [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md).
- 사고 후 검토: 통제 공백을 이 문서의 질문으로 되짚음 → [AI Incident Response & Recovery 3.8 사후 검토](ai-incident-response-recovery.md#38-사후-검토).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 질문 | 확인 증거 예 |
|------|---------|------------|
| [01 AI Infrastructure Fundamentals](ai-infrastructure-fundamentals.md) | 구성요소 목록과 신뢰 경계가 있고, 학습·실험·운영이 분리되어 있는가? 기본 하드닝 기준이 있는가? | 구성도, 환경 분리 설계, 하드닝 기준과 편차 |
| [02 GPU & Accelerator Security](gpu-accelerator-security.md) | 가속기 공유 방식이 데이터 민감도·테넌트 신뢰 수준·격리 요구로 정해지고, 작업 간 메모리 초기화 범위(사업자 관리 범위면 보증 자료)·드라이버 갱신·패브릭 분리가 확인되는가? | 공유 방식 결정 근거, 노드별 버전 목록, 패브릭 구성과 통신 차단 시험 결과 |
| [03 Model Serving & Inference Security](model-serving-inference-security.md) | 추론 경로마다(게이트웨이 우회·내부 호출 포함) 인증·인가·요청 제한이 있고, 관리 API가 보호되며, 관련 구성까지 포함한 롤아웃·롤백이 시험되었는가? | 게이트웨이 정책, 관리 API 접근 설정, 롤백 시험 기록 |
| [04 MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md) | 데이터셋·모델이 버전·해시로 고정되고, 게이트·승급 권한이 분리되며, 모델과 프롬프트·색인·도구 구성의 버전·승인·배포 관계를 추적할 수 있는가? | 승인 시점 구성 기록, 승급 기록, 구성 변경 이력 |
| [05 Model & Data Asset Protection](model-data-asset-protection.md) | 자산 목록·분류가 있고, 암호화·키 사용 권한·서명 검증·백업 격리·삭제 범위(원본·복제본·캐시·색인·백업·학습 데이터, 모델에 학습된 영향은 별도)가 정해져 있는가? | 자산 목록, 키 정책, 서명 검증 지점, 복구 시험 |
| [06 AI Workload Identity & Access](ai-workload-identity-access.md) | 비인간 신원(Non-Human Identity)이 목록화되고, 짧은 수명·좁은 범위의 자격을 쓰며, 에이전트 위임 방식과 실행 경계가 정해져 있는가? 단기 자격을 쓰기 어려운 레거시에는 대체 통제가 있는가? | 신원 목록, 토큰 설정, 위임 설계, 접근 검토 기록 |
| [07 AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md) | 수집 수준·마스킹·상관 키(Correlation Key)·기록 보호가 있고, 런타임 탐지 규칙(Detection Rule)과 구성·취약점 관리(Vulnerability Management)가 있는가? | 기록 설계서, 탐지 규칙, 구성 기준선(Baseline), 취약점 등록부 |
| [08 AI Incident Response & Recovery](ai-incident-response-recovery.md) | 역할·출시 기준·절차서가 있고, 격리·보존·복구가 시험되었으며, 사후 검토가 추적되는가? | 절차서, 훈련 기록, 측정 기준이 정해진 복구 시간, 개선 조치 목록 |

- 이 표는 문서 사이를 잇는 요약이며 점검 항목 전체가 아니다. 세부 질문은 각 문서의 "점검 질문" 절에 있고, 표준 기준과의 대응은 [AI Security Verification Standard](../ai-security-assessment/ai-security-verification-standard.md)에서 다룬다.

### 5.2 기준 자료

이 문서는 새 표준 사실을 더하지 않는다. 기준 자료는 각 문서의 "기준 자료" 절과 [AI Infrastructure Security 3. 기준 표준](README.md#3-기준-표준)을 따른다.

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [AI Incident Response & Recovery](ai-incident-response-recovery.md)
- 점검 방법: [AI Security Assessment](../ai-security-assessment/README.md), [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md), [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md)
- 다른 실무 문서: [ML Security in Practice](../ml-security/ml-security-in-practice.md), [AI Governance in Practice](../ai-governance/ai-governance-in-practice.md), [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md)

## 출처

- 이 문서는 이 하위 영역의 01~08 문서를 환경별 적용과 점검 절차로 묶은 지식베이스의 재구성 해설이다. 배포 형태별 우선순위, 점검 흐름·검토 절차 모델, 발견사항 예시는 이 지식베이스가 정리한 예시이며 표준이 정한 목록이 아니다. 근거 자료는 각 문서의 출처 절에 있다.
