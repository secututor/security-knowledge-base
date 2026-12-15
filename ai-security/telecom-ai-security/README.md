# Telecom AI Security (통신 AI 보안)

> 약어: AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, RAN=Radio Access Network, O-RAN=Open RAN, RIC=RAN Intelligent Controller, SMO=Service Management and Orchestration, NWDAF=Network Data Analytics Function, NF=Network Function, NFV=Network Functions Virtualization, UE=User Equipment, gNB=5G 기지국(next generation NodeB), NR=New Radio, NG-RAN=Next Generation RAN, EN-DC=E-UTRA-NR Dual Connectivity, OAuth=Open Authorization, AIOps=Artificial Intelligence for IT Operations, 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, WG=Working Group, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard

통신망 안에서 동작하는 AI의 보안을 다루는 하위 영역이다. 기지국 무선 자원 제어, 코어망 분석, 망 관리 자동화, 망 운영과 보안 관제에 AI·ML 모델이 쓰일 수 있고, 이런 모델은 일반 AI 서비스와 같은 공격을 받는 동시에 **잘못 동작하면 통신 서비스 자체에 영향**을 준다.
중심 질문은 **통신망 AI는 어디에 놓이고 어떤 데이터로 무엇을 제어하는가, 측정 데이터나 제3자 앱을 통해 모델이 어떻게 공격받는가, 모델이 틀렸을 때 망을 어떻게 안전하게 유지하는가**다.
이 영역은 새로운 공격 이론을 세우지 않는다. [ML Security](../ml-security/README.md)·[LLM Security](../llm-security/README.md)의 공격 원리와 [AI Infrastructure Security](../ai-infrastructure-security/README.md)의 기반 통제를 통신망 구조에 적용하고, 5G 고유 위협의 본문은 [5G Security](../../5g-security/README.md)의 위협 문서로 연결한다.

> **구분 주의**: O-RAN 인터페이스 공격, RIC 장악(RIC Compromise), 망 기능(NF:Network Function) 컨테이너 탈출(Container Escape)처럼 **5G 망 요소(Network Element) 자체의 위협**은 [5G Security Risks](../../5g-security/security-risks/README.md)에 있다. 이 영역은 그 망 요소 위에서 쓰이는 **모델·학습 데이터(Training Data)·AI 앱·자동화 결정**의 보안을 다룬다. 표준이 AI 기능을 정의한다고 해서 모든 통신사업자가 그 기능을 같은 방식으로 배치한다는 뜻은 아니며, 사업자·제품 중립으로 쓴다.

---

## 1. 통신 AI 보안 지도

### 1.1 통신망에서 AI가 놓이는 위치

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["단말<br>무선 환경"] --> R["기지국<br>RAN 기능"]
    R --> N["Near-RT RIC<br>xApp"]
    N --> S["SMO·Non-RT RIC<br>rApp·모델 관리"]
    R --> C["코어망<br>NWDAF 분석"]
    C --> M["관리 분석<br>자동화"]
    S --> M
    M --> O["망 운영·보안 관제<br>운영 보조·위협 탐지"]
```

텍스트 설명: 단말과 무선 환경에서 나온 측정값이 기지국(RAN 기능)으로 들어가고, O-RAN 구조에서는 두 제어기가 역할을 나눈다. 준실시간 제어기(Near-RT RIC:Near-Real-Time RIC)에서 실행되는 xApp은 E2 인터페이스로 연결된 RAN 노드(E2 Node)에서 정보를 모아 준실시간 RAN 제어·최적화를 수행한다. SMO 안의 논리 기능인 비실시간 제어기(Non-RT RIC:Non-Real-Time RIC)에서 동작하는 rApp은 Non-RT RIC 프레임워크의 R1 서비스를 이용해 장기 분석·최적화와 정책 생성을 맡고, 정책이나 보강 정보(Enrichment Information)를 A1 인터페이스 등으로 Near-RT RIC에 제공한다. rApp은 무선 자원을 직접 제어하지 않으며 xApp과 같은 제어 루프(Control Loop)의 앱이 아니다. 코어망에서는 NWDAF 같은 분석 기능이 망 기능의 데이터를 모아 분석 결과를 다른 망 기능에 제공하고, 관리 계층의 분석·자동화가 설정 변경을 이끈다. 망 운영과 보안 관제는 이 모든 계층의 기록을 받아 운영 보조와 위협 탐지(Threat Detection)에 AI를 쓸 수 있다. 화살표는 데이터가 모이는 방향이며 제어 결정은 반대 방향으로 내려간다. 이 그림은 이 지식베이스가 정리한 **개념 모델**이며, 실제 배치는 사업자·구조(O-RAN 채택 여부 등)·제품에 따라 다르다.

| 질문 | 다루는 내용 | 문서 |
|------|-----------|:---:|
| 통신망 AI는 어디에서 무엇을 결정하는가? | 사용 위치(RAN·코어 분석·관리 자동화·운영·보안), 제어 루프의 시간 규모, 데이터 원천, 다중 공급자(Multi-vendor) 신뢰 경계(Trust Boundary) | [01](telecom-ai-fundamentals.md) |
| RAN의 AI 앱과 모델은 어떻게 공격받는가? | RIC 플랫폼과 xApp·rApp, 측정 데이터 위조·오염, 제3자 앱·모델 반입, 앱 간 충돌, 무선 접속 구간(Air Interface) AI | [02](ran-ai-ml-security.md) |
| 코어 분석과 망 자동화는 어떻게 보호하는가? | 분석 데이터 수집·인가(Authorization), 분석 결과 오염, 분석 결과를 통한 가입자 정보 추론(Inference), 폐루프(Closed Loop) 자동화의 안전 장치 | [03](network-analytics-automation-security.md) |
| 망 운영·보안 관제의 AI는 무엇을 조심하는가? | 운영 자동화·LLM 운영 보조·에이전트의 권한, AI 기반 위협 탐지와 회피, 오탐(False Positive)·미탐(False Negative)의 비용 | [04](ai-network-operations-security.md) |
| 실제 통신망에는 어떻게 점검·적용하는가? | 운영자·공급자·앱 개발자별 점검, 5G 위협 문서와 AI 문서 연결, 문서별 점검 질문 | [05](telecom-ai-security-in-practice.md) |

### 1.2 제어 루프의 시간 규모

O-RAN 구조는 무선 제어 루프를 시간 규모에 따라 구분한다. 일반적으로 1초 이상의 비실시간 루프는 Non-RT RIC, 약 10ms 이상 1초 미만의 준실시간 루프는 Near-RT RIC, 약 10ms 미만의 실시간 루프는 E2 Node 내부 기능(예: 무선 스케줄링)에서 처리한다. 코어망 분석과 관리 자동화는 이보다 긴 주기로 동작하는 경우가 많지만 고정된 값은 없다.

| 루프 | 대표 위치 | 보안상 의미 |
|------|---------|-----------|
| 실시간 | E2 Node 내부 RAN 기능 | 결정마다 사람이 확인할 수 없다. 모델과 설정의 사전 검증, 출력 한계값, 이상 시 대체 동작(Fallback)이 통제의 중심 |
| 준실시간 | Near-RT RIC·xApp | 결정이 빠르고 여러 앱이 같은 자원을 다룰 수 있다. 앱 권한, 앱 간 충돌 조정, 한계값이 중요 |
| 비실시간 | SMO 안의 Non-RT RIC·rApp | 모델 학습·배포와 정책·보강 정보 생성이 이루어진다. 학습 데이터(Training Data)·모델 반입·정책 승인 통제가 중요 |
| 관리·분석 | NWDAF·관리 분석·운영 자동화 | 결과가 설정 변경으로 이어질 때 승인 단계와 변경 범위 제한을 둘 수 있는 여지가 상대적으로 크다 |

- 루프가 짧을수록 사람의 승인을 결정마다 넣기 어렵다. 그래서 통제는 **배포 전 검증과 실행 중 한계값·감시·중지 수단**으로 옮겨 간다 → [AI Incident Response & Recovery 3.7 복구와 업무 연속성](../ai-infrastructure-security/ai-incident-response-recovery.md#37-복구와-업무-연속성).
- 시간 값은 고정된 표준 경계가 아니라 O-RAN 구조 설명이 제시하는 전형적인 범위다. 구체적인 시간 범위와 기능 배치는 사용 사례와 RAN 기능 분할(RAN Functional Split)에 따라 달라질 수 있다.
- O-RAN 구조 설명에 따르면 Near-RT RIC에 장애가 나도 E2 Node는 기본 서비스를 계속 제공할 수 있지만, Near-RT RIC에 의존하는 부가 기능은 멈출 수 있다. 그래서 점검할 때는 **RIC 없이도 동작해야 하는 기본 RAN 기능**과 **RIC에 의존하는 AI 기반 최적화 기능**을 나눠 본다.

### 1.3 통신 AI에서 달라지는 점

| 특성 | 보안상 의미 | 문서 |
|------|-----------|:---:|
| 결정이 서비스에 직결 | 잘못된 모델 결정이 셀 용량·접속·이동성 관리(Mobility Management)·에너지 절감(Energy Saving) 동작에 바로 영향을 줄 수 있다. 공격 목표가 정보 탈취보다 서비스 품질 저하나 장애일 수 있다 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md) |
| 입력의 출처 | 측정값과 보고 데이터는 단말(UE), RAN 노드, 다른 망 기능 등에서 수집될 수 있다. 조작된 단말이 허용된 보고 경로로 잘못된 측정값을 보내거나, 수집 경로에 있는 망 기능이 침해되면 일부 입력의 정확성과 무결성(Integrity)이 영향을 받을 수 있다. 가짜 기지국(False Base Station)은 단말을 속이거나 수집 경로에 개입할 수 있는 조건에서 위협원이 된다. 입력의 신뢰도는 출처·인증·검증 수준에 따라 평가하며, 모든 단말 보고를 신뢰할 수 없다고 보는 것도 아니다 | [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md) |
| 다중 공급자와 제3자 앱 | 개방형 구조에서는 RIC 플랫폼, xApp·rApp, 모델의 공급자가 서로 다를 수 있다. 앱과 모델마다 신원(Identity)·권한·반입 검증이 필요하다 | [02](ran-ai-ml-security.md) |
| 자동 실행 | 분석 결과가 사람 확인 없이 설정 변경으로 이어지는 폐루프 구성이 있다. 변경 범위 제한과 되돌림(Rollback)이 필요하다 | [03](network-analytics-automation-security.md) |
| 분산 배치 | 제어기와 분석 기능이 중앙 데이터센터, 엣지 사이트, 클라우드에 나뉘어 배치될 수 있다. 플랫폼 격리와 물리 보호가 함께 필요하다 | [02](ran-ai-ml-security.md), [05](telecom-ai-security-in-practice.md) |
| 가입자 데이터 | 위치·이동·사용 패턴이 학습 데이터와 분석 결과에 들어갈 수 있다. 분석 결과로 개인을 추론하는 경로를 막아야 한다 | [03](network-analytics-automation-security.md) |
| 규제 환경 | 일부 관할에서는 통신망이나 통신사업자를 핵심 기반시설(Critical Infrastructure)로 지정하고 별도 보안 의무를 부과할 수 있다. 적용 여부와 의무 범위는 관할 법령, 지정 여부, 사업자 지위에 따라 달라진다 | [05](telecom-ai-security-in-practice.md) |

- 이 표는 통신망 AI에서 두드러질 수 있는 **경향**이며 모든 통신 AI 기능에 공통인 성질이 아니다. 같은 위치의 기능이라도 모델이 권고만 하는지 직접 실행하는지에 따라 위험이 크게 다르다. 학습 방식(승인된 일괄 학습, 온라인 학습 등)도 모델·서비스·사업자 설계에 따라 다르다.

### 1.4 AI 공통 개념과 5G 위협 문서의 연결

| AI 공통 개념 | 통신망에서의 모습 | AI 문서 | 5G 위협 문서 |
|------------|----------------|--------|------------|
| 데이터 포이즈닝(Data Poisoning) | 학습에 쓰이는 측정·운영 데이터의 오염 | [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md) | [09-05 AI/ML Model Poisoning](../../5g-security/security-risks/09-oran-security/09-05-AI_ML_Model_Poisoning.md) |
| 회피 공격(Evasion Attack) | 실행 중 입력 조작으로 제어·탐지 모델의 판단을 바꾸는 것 | [Evasion Attacks](../ml-security/evasion-attacks.md) | — |
| 공급망(Supply Chain) | 제3자 xApp·rApp, 모델, 데이터셋, 컨테이너 이미지, 개발 도구, 빌드·배포 파이프라인의 반입 | [LLM Supply Chain](../llm-security/llm-supply-chain.md) | [09-02 Malicious xApp](../../5g-security/security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md)(공급망을 통한 악성 앱 유입은 한 사례) |
| 실행 플랫폼 | AI 앱과 모델이 실행되는 RIC 플랫폼 | [Model Serving & Inference Security](../ai-infrastructure-security/model-serving-inference-security.md) | [09-01 Near-RT RIC Compromise](../../5g-security/security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md)(RIC 침해는 플랫폼 전체의 침해이며 모델 서빙 보안보다 넓음) |
| 워크로드 신원·권한 | xApp·rApp의 실행 신원, 서비스 계정(Service Account), 인증서·토큰, 최소 권한(Least Privilege) | [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md) | — |
| 인터페이스 보안 | E2·A1로 오가는 측정·제어·정책·보강 정보의 인증·무결성·접근 통제(Access Control) | — | [09-03 E2 Interface Attack](../../5g-security/security-risks/09-oran-security/09-03-E2_Interface_Attack.md), [09-04 A1 Interface Attack](../../5g-security/security-risks/09-oran-security/09-03-E2_Interface_Attack.md) |
| 실행 기반 격리 | 제어기·분석 기능이 올라가는 가상화·컨테이너 기반 | [GPU & Accelerator Security](../ai-infrastructure-security/gpu-accelerator-security.md) | [08-06 Multi-Tenant Isolation Failure](../../5g-security/security-risks/08-nfv-cloud/08-06-Multi-Tenant_Isolation_Failure.md), [08-08 Orchestrator Compromise](../../5g-security/security-risks/08-nfv-cloud/08-08-Orchestrator_Compromise.md) |
| 망 기능 간 신뢰 | 분석 기능이 다른 망 기능에 데이터를 요청하거나 분석 결과를 제공할 때의 망 기능 인증·서비스 접근 인가(Service Access Authorization) | [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md) | [06-10 Inter-NF Trust Abuse](../../5g-security/security-risks/06-sba-security/06-01-NF_Impersonation.md) |
| 과도한 권한(Excessive Agency) | 망 설정을 바꿀 수 있는 운영 에이전트 | [Excessive Agency](../llm-security/excessive-agency.md) | — |
| 추론 공격(Inference Attack) | 모델이나 분석 결과에서 학습 데이터의 가입자 정보나 위치·행동을 추론 | [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md) | — |
| 사고 대응(Incident Response) | AI 제어 기능 중지와 기존 제어로의 전환 | [AI Incident Response & Recovery](../ai-infrastructure-security/ai-incident-response-recovery.md) | — |

- "—"는 대응하는 문서가 없다는 뜻이다. 연결은 공격 대상·경로·통제 목적이 겹치는 위협을 묶은 것이며 위협 이름이 일대일로 대응한다는 뜻은 아니다. 5G 위협 문서는 상당수가 작성 중이며, 연결은 각 문서가 다루는 위협 범위를 기준으로 한다.
- 인터페이스 보안(E2·A1로 오가는 데이터의 보호)과 워크로드 권한(그 인터페이스를 쓰는 앱의 신원·권한)은 다른 문제다. 둘 다 확인해야 한다.
- 단말 식별자를 무선 구간에서 추적하는 위협([01-14 UE Identity Tracking](../../5g-security/security-risks/01-ue-privacy/01-07-Temporary_Identity_Tracking.md))은 피해(추적)가 비슷해도 경로가 달라 추론 공격과 같은 행으로 묶지 않았다.

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Telecom AI Fundamentals](telecom-ai-fundamentals.md) | 통신망 AI의 사용 위치(RAN·코어 분석·관리 자동화·운영·보안), 제어 루프의 시간 규모, 데이터 원천과 흐름, 다중 공급자 신뢰 경계, 통신 AI가 일반 AI 서비스와 다른 점 | 핵심 |
| 02 | [RAN AI/ML Security](ran-ai-ml-security.md) | RIC 플랫폼과 xApp·rApp, 인터페이스를 통한 데이터·정책·모델 흐름, 측정 데이터 위조·오염, 제어 모델 회피, 제3자 앱·모델 반입, 앱 간 충돌, 무선 접속 구간 AI | 핵심 |
| 03 | [Network Analytics & Automation Security](network-analytics-automation-security.md) | 코어망 분석 기능과 관리 분석, 분석 데이터 수집·인가, 분석 결과 오염, 가입자 정보 추론, 폐루프 자동화·의도 기반 관리(Intent-based Management)의 안전 장치, 슬라이스 관리 연계 | 핵심 |
| 04 | [AI in Network Operations & Security](ai-network-operations-security.md) | 운영 자동화·LLM 운영 보조·에이전트의 권한과 승인, AI 기반 위협 탐지(시그널링·트래픽 이상 탐지(Anomaly Detection))와 회피, 오탐·미탐의 운영 비용 | 확장 |
| 05 | [Telecom AI Security in Practice](telecom-ai-security-in-practice.md) | 운영자·공급자·앱 개발자별 점검, 다른 AI 하위 영역과 5G 위협 문서 연결, 규제 확인 질문, 문서별 핵심 점검 질문 | 확장 |

- **핵심 과정(01·02·03)**: 통신망에 AI 제어·분석 기능을 도입하거나 점검하는 조직에 해당한다. 위치와 경계를 이해하고(01), RAN 쪽(02)과 코어·관리 쪽(03)을 나눠 본다.
- **확장 과정(04·05)**: 망 운영 조직이 운영 보조·보안 관제에 AI를 쓰거나, 통신망 AI를 종합 점검할 때 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| RIC 장악, E2·A1 인터페이스 공격, 악성 xApp | 망 요소 위협은 [O-RAN Security](../../5g-security/security-risks/09-oran-security/README.md), 모델·학습 데이터·앱 반입의 AI 관점은 02 |
| 망 기능 가상화·컨테이너 위협 | [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md)와 [Cloud Native Security](../../cloud-security/cloud-native/README.md), 이 영역은 링크만 |
| 포이즈닝·회피의 일반 원리 | [ML Security](../ml-security/README.md), 통신 데이터의 특성(무선 측정·단말 보고·망 기능 데이터)만 02·03 |
| 모델 서빙·파이프라인·자산 보호 | [AI Infrastructure Security](../ai-infrastructure-security/README.md), RIC 플랫폼·분석 기능의 특성만 02·03 |
| 운영 에이전트 권한 | 위협 분석은 [Excessive Agency](../llm-security/excessive-agency.md), 신원 기반은 [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md), 망 운영 권한의 맥락만 04 |
| 위협 탐지 일반 | [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md), 통신 신호·트래픽 탐지 모델과 그 회피만 04 |
| 네트워크 슬라이싱 | 슬라이스 위협은 [Network Slicing Security](../../5g-security/security-risks/07-network-slicing/README.md), 슬라이스 관리 자동화의 AI만 03 |
| 무선 방해(재밍) | [RAN Security](../../5g-security/security-risks/03-ran-security/README.md), AI 모델 입력을 노린 무선 신호 조작만 02 |
| 점검 방법·보고서 | [AI Security Assessment](../ai-security-assessment/README.md), 통신 특성 점검 질문만 05 |
| 위험 등급·규제 | [AI Governance & Risk](../ai-governance/README.md), 통신 규제 확인 질문만 05 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>위치·경계"] --> B["02<br>RAN AI"]
    A --> C["03<br>분석·자동화"]
    A --> D["04<br>운영·관제"]
    C --> D
    B --> E["05<br>실무"]
    C --> E
    D --> E
```

텍스트 설명: 통신망 AI의 위치와 신뢰 경계(01)가 RAN AI(02), 코어 분석·자동화(03), 망 운영·관제(04)의 출발점이다. 분석·자동화의 결과가 운영 조직의 판단과 조치로 이어지므로 03이 04로 연결되고, 세 문서가 실무(05)의 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **위치와 경계** — 어떤 AI가 어느 계층에서 무엇을 결정하는가 (01)
2. **RAN과 코어** — 제어 모델과 분석 기능을 각각의 입력·권한·자동화로 본다 (02, 03)
3. **필요에 따라** — 운영 보조·보안 관제의 AI (04)
4. **실무 적용** — 역할별 점검 (05)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 5G 보안 구조 | 3GPP 기술 규격(TS:Technical Specification) | *3GPP TS 33.501 V19.7.0 (Release 19)* — 5G 시스템 보안 구조와 절차(Security architecture and procedures for 5G System). 5G SBA(Service Based Architecture) 환경에서 NWDAF를 포함한 망 기능 간 인증과 서비스 접근 인가의 보안 기반을 정의하며 OAuth 2.0 기반 토큰 인가 절차도 규정한다. 실제 적용 방식은 규격의 절차와 망 구성에 따라 구분해야 한다. 이 지식베이스 전체의 5G 기준판 | [01](telecom-ai-fundamentals.md), [03](network-analytics-automation-security.md) |
| 코어 분석 | 3GPP 기술 규격 | *3GPP TS 23.288* — NWDAF를 포함한 망 데이터 분석 서비스를 지원하는 5G 시스템 구조(Architecture enhancements for 5G System (5GS) to support network data analytics services) | [03](network-analytics-automation-security.md) |
| 관리 분석·AI/ML 관리 | 3GPP 기술 규격 | *3GPP TS 28.104* — 관리 데이터 분석(MDA:Management Data Analytics). *3GPP TS 28.105* — 3GPP 관리·오케스트레이션(Management and Orchestration) 관점의 AI/ML 관리(학습·시험·배포 등 모델 수명주기(Lifecycle) 관리). AI 개발·운영 실무 전반을 다루는 일반 표준은 아님 | [01](telecom-ai-fundamentals.md), [03](network-analytics-automation-security.md) |
| RAN AI/ML | 3GPP 기술 보고서(TR:Technical Report) | *3GPP TR 37.817* — NR·EN-DC의 데이터 수집 개선 연구(Study on enhancement for data collection for NR and EN-DC). AI/ML 관련 데이터 수집과 연계해 참고할 수 있음(AI/ML 전용 연구는 아님). *3GPP TR 38.843* — NR 무선 접속 구간의 AI/ML 적용 연구(Study on Artificial Intelligence (AI)/Machine Learning (ML) for NR air interface). 둘 다 연구 결과를 담은 보고서이며 그 자체로 규범적 구현 요구사항을 부과하지 않음 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md) |
| O-RAN | 단체 규격 | O-RAN Alliance 규격 — 구조와 인터페이스(E2·A1·O1 등), AI/ML 작업 흐름, WG11의 보안 요구사항(Security Requirements)·위협 모델(Threat Model). 3GPP와 별개 단체의 규격이지만 3GPP의 RAN 구조·인터페이스를 활용·연계해 개방형 인터페이스를 더한다. 채택 여부와 범위는 사업자가 정하며, 규격의 보안 요구사항과 실제 구현·운영 통제는 따로 검증한다 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md) |
| 5G 위협 지형 | 기관 보고서 | ENISA 5G Threat Landscape ([EU-1](../../5g-security/references/enisa-framework/README.md)) — 5G 자산·위협·통제의 종합 지형 | [01](telecom-ai-fundamentals.md) |
| O-RAN 도입 보안 | 정부 기관 지침 | NSA·CISA, *Open RAN Security Considerations* — O-RAN 도입 시 보안 고려 사항. 권고이며 그 자체로 법적 의무가 아니지만, 관할의 법령·규정이나 사업자 계약·보안 정책(Security Policy)이 채택하면 별도의 준수 의무가 생길 수 있음 | [02](ran-ai-ml-security.md) |
| AI 공통 | 분류·지식 베이스·검증 표준 | *NIST AI 100-2 E2025*(적대적 머신러닝(Adversarial Machine Learning) 분류), MITRE ATLAS(공격 기법), OWASP AISVS 1.01(검증 요구사항) — 통신 AI에도 같은 분류와 기준을 적용 | [02](ran-ai-ml-security.md), [04](ai-network-operations-security.md), [05](telecom-ai-security-in-practice.md) |
| 연구 | 논문 | O-RAN 보안 조사 논문 ([P8](../../5g-security/references/research-papers/README.md)) — RIC·xApp·인터페이스·AI/ML 위협 개관 | [02](ran-ai-ml-security.md) |

- **표준의 정의와 배치를 구분한다.** 규격이 분석 기능이나 AI/ML 관리 절차를 정의해도 실제 통신망이 그 기능을 쓰는지, 어떤 모델을 어느 위치에 두는지는 사업자와 제품이 정한다.
- **3GPP 기술 보고서(TR)와 기술 규격(TS)을 구분한다.** TR은 연구 결과이며, 그 안의 사용 사례를 표준 기능이나 요구사항처럼 쓰지 않는다.
- **O-RAN 규격과 3GPP 규격을 구분한다.** RIC·xApp·rApp은 O-RAN Alliance가 정의한 아키텍처 구성요소이며 3GPP 5G 시스템의 필수 구성요소가 아니다. RIC는 O-RAN 구조를 채택한 배치에서 쓰인다. 다만 O-RAN은 3GPP의 RAN 구조와 인터페이스를 활용·연계하는 개방형 RAN 아키텍처다.
- 표준 명칭은 [3GPP / O-RAN Standards](../../5g-security/references/3gpp-standards/README.md)와 [AI Security References](../references/README.md)를 따르고, AI 공통 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다.

---

## 4. 범위 경계

- **5G 망 요소의 위협(RIC 장악, 인터페이스 공격, 가짜 기지국, 망 기능 공격)** → [5G Security](../../5g-security/README.md)
- **포이즈닝·회피·추출의 일반 원리** → [ML Security](../ml-security/README.md)
- **LLM 애플리케이션·에이전트 위협** → [LLM Security](../llm-security/README.md)
- **서빙·파이프라인·자산·신원·사고 대응의 기반 통제** → [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **위험 등급·규제·공급자 관리** → [AI Governance & Risk](../ai-governance/README.md)
- **점검 항목·시험·레드팀(Red Teaming)·보고서 양식** → [AI Security Assessment](../ai-security-assessment/README.md)
- **표준화되지 않은 연구 단계 기술(차세대 이동통신 연구 동향 등)** → 범위 밖. 표준·공식 지침으로 확인된 구조만 다룬다.

## 5. 다른 영역과의 연결

| 영역 | 연결되는 통신 AI 개념 |
|------|--------------------|
| 5G | 망 요소 위협과 표준 구조 → [5G Security](../../5g-security/README.md), [O-RAN Security](../../5g-security/security-risks/09-oran-security/README.md) |
| Cloud | 망 기능과 제어기가 올라가는 클라우드 네이티브 기반 → [Cloud Native Security](../../cloud-security/cloud-native/README.md) |
| Security Operations | 통신 신호·트래픽 탐지 모델 → [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md) |
| Network Security | 통신망 구조와 보안 프로토콜 → [Network Security](../../security-fundamentals/network-security/README.md) |
| Privacy | 위치·이동 데이터의 분석과 추론 → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |
| Physical Security | 기지국·엣지 사이트의 제어기와 모델 보호 → [Physical Security in Practice 3.3 5G 기지국과 엣지 사이트](../../security-fundamentals/physical-security/physical-security-in-practice.md#33-5g-기지국과-엣지-사이트) |
