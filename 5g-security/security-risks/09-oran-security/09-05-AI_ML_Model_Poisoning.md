# 09-05. AI/ML Model Poisoning (RAN 제어 모델 오염)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, O-RAN=Open RAN, WG=Working Group, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

AI/ML Model Poisoning(모델 오염)은 개방형 RAN(O-RAN:Open RAN)에서 무선 접속망(RAN:Radio Access Network)의 최적화·제어에 쓰이는 **기계 학습 모델이 학습 데이터(Training Data), 학습 과정, 모델 파일, 갱신 경로 중 어딘가에서 조작되어, 배포된 뒤 잘못된 판단을 정상 동작처럼 내리는** 위협이다. RAN 제어 모델은 셀 부하·이동·에너지 절감(Energy Saving) 같은 결정에 쓰이고, 그 판단이 E2를 거쳐 RAN 노드의 동작이 되므로, 모델이 오염되면 RIC와 인터페이스가 정상이어도 제어가 틀린다.

- 이 문서는 09-05를 다룬다. RAN 지능화의 위협 전반(실행 중 입력 조작(Runtime Input Manipulation), 앱 권한 남용, 앱 간 충돌, 모델 탈취(Model Theft))은 [RAN AI/ML Security](../../../ai-security/telecom-ai-security/ran-ai-ml-security.md)에, 데이터 오염과 백도어의 일반 원리는 [ML Data Poisoning & Backdoor](../../../ai-security/ml-security/ml-data-poisoning-backdoor.md)에 있다. 이 문서는 **O-RAN 구성요소와 인터페이스 위에서 모델이 오염되는 경로**를 망 요소 관점으로 정리하고, 원리는 위 문서로 잇는다.
- RIC·xApp 자체의 침해는 [09-01 Near-RT RIC Compromise](09-01-Near-RT_RIC_Compromise.md), 학습·판단 입력이 지나는 E2·A1의 공격은 [09-03 E2 Interface Attack](09-03-E2_Interface_Attack.md), 코어 분석 기능(NWDAF:Network Data Analytics Function)의 모델 위협은 [Network Analytics & Automation Security](../../../ai-security/telecom-ai-security/network-analytics-automation-security.md)에서 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 공격이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 학습 데이터 | RAN 노드의 측정·성능 데이터, 단말 보고, 외부 보강 데이터(Enrichment Data) | E2·관리 인터페이스·외부 원천에서 모인다 |
| 학습 환경 | 서비스 관리·오케스트레이션(SMO:Service Management and Orchestration)·비실시간 RIC(Non-RT RIC) 쪽 학습 기능, 학습 파이프라인 | 모델을 만들고 평가한다. 대표적인 구성에서는 Non-RT RIC가 학습한 모델을 Near-RT RIC에 배포하고 xApp이 추론(Inference)에 쓰지만, 학습·추론 기능의 실제 배치와 모델 전달 방식은 사용 사례와 구현에 따라 다르다 |
| 모델 파일과 저장소 | 학습된 모델, 모델 저장소(Model Registry), 모델 메타데이터 | 배포 전 보관되는 곳이다 |
| 모델 배포·갱신 경로 | xApp·rApp 패키지에 포함된 모델, 모델 관리 정보 전달 | 모델이 준실시간 RIC나 앱으로 옮겨진다 |
| 운영 중 재학습 | 운영 데이터로 모델을 다시 학습·조정하는 절차 | 재학습 주기마다 새 입력이 들어온다 |
| 모델 소비 앱 | 모델 출력을 제어 요청으로 바꾸는 xApp·rApp | 출력을 얼마나 믿는지가 영향을 정한다 |

- 핵심 표면은 **모델의 수명주기 각 단계에 들어오는 입력과 그 단계를 바꿀 수 있는 권한**이다. 학습 위치와 배포 방식은 O-RAN 구성과 사업자 구현에 따라 다르다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 학습 데이터 원천의 신뢰 | 단말 보고·RAN 측정은 허용된 경로로 들어오며, 원천이 조작되면 형식상 정상인 잘못된 값이 학습 데이터에 섞인다 | 구조적 특성 | 조작 단말 다수 통제, RAN 노드·관리 경로 침해, 학습 저장소 접근 |
| 학습 전 검증 부족 | 이상값 검사(Outlier Detection), 원천 사이 교차 확인, 데이터 출처 기록(Data Provenance) 없이 학습한다 | 구현·사업자 운영 | 오염 값이 결과를 바꿀 비중을 차지함 |
| 학습 환경·파이프라인 권한 | 학습 코드·설정·하이퍼파라미터를 바꿀 수 있는 권한이 넓다 | 사업자 운영 | 파이프라인·학습 환경 접근 |
| 모델 파일 무결성(Integrity) | 모델 파일이 앱 패키지 서명 범위에 들어 있으면 패키지 서명 검증이 모델 파일의 무결성 확인에도 적용될 수 있다. 모델이 패키지 서명 범위 밖에 있거나 별도 저장소·갱신 경로로 전달되면 그 경로에서 별도의 서명·출처·무결성 확인이 필요하며, 이것이 없으면 교체된 모델이 쓰일 수 있다. 서명은 서명 뒤 변경 여부와 서명 주체를 확인할 뿐 모델의 무해성을 보이지 않는다 | 구현·사업자 운영 | 저장소·배포 경로 쓰기 권한 → [08-04](../08-nfv-cloud/08-04-Container_Image_Tampering.md) |
| 재학습의 자동 반영 | 운영 중 재학습 결과를 평가·승인 없이 바로 배포한다 | 사업자 운영 | 재학습 입력에 영향을 줄 수 있는 위치 |
| 백도어(Backdoor) | 특정 입력 조건에서만 잘못 동작하도록 학습된 모델은 일반 평가를 통과할 수 있다 | 구조적 특성 | 학습 데이터·과정 또는 외부 공급 모델 조작 |
| 출력 신뢰 | 모델 출력을 제어 요청으로 바꿀 때 한계값(Threshold)·영향 범위 제한·사후 확인이 없다 | 구현·사업자 설정 | 오염 모델의 배포 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 역할은 이렇게 나뉜다. O-RAN WG2는 RAN AI/ML 작업 흐름(학습·배포·추론·성능 평가·갱신)을, O-RAN WG11은 O-RAN 구성요소·앱 패키지의 보안 요구와 검증 기준을 다룬다. *3GPP TS 28.105*는 5G 시스템의 AI/ML 모델과 추론 기능을 관리하는 기능·서비스(학습·시험·배포·추론 관리)를 정한다. 백도어·데이터 오염 같은 공격 유형은 *NIST AI 100-2* 같은 적대적 기계 학습 분류를 따르고, 오염 경로와 공격자 통제 범위의 분석은 이 지식베이스의 위협 모델(Threat Model)이다. 학습 데이터 검증 기준, 재학습 승인, 출력 한계값은 주로 구현과 사업자 운영 몫이다.
- 오염의 성공은 **공격자가 바꿀 수 있는 입력의 비중과 위치**에 달려 있다(이 지식베이스의 위협 모델). 단말 보고가 실제로 학습 데이터로 쓰이는지, 검증·여과를 거치는지, 공격자 통제 비중이 얼마인지에 따라 위험이 크게 달라지며, 한두 개 단말의 보고만으로 모델이 바뀐다고 일반화하지 않는다. 데이터 오염(학습·피드백 데이터), 모델 오염(파라미터·파일·갱신), 추론 입력 조작(모델은 그대로)은 서로 다른 경로다.

**4G와의 차이.** LTE의 자동 최적화(SON:Self-Organizing Network)도 측정·관리 데이터로 자동 최적화를 했고 중앙형·분산형·혼합형(Centralized·Distributed·Hybrid SON)으로 배치될 수 있었으며, 알고리즘 자체는 3GPP가 표준화하지 않아 사업자·제조사 솔루션에 의존했다. O-RAN은 학습된 모델을 여러 공급자의 앱으로 올리고 운영 데이터로 다시 학습할 수 있게 해, **학습 데이터와 모델 파일 자체가 제어 로직의 일부**가 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 측정 데이터 오염 | 조작 단말 다수 통제 또는 RAN 노드 침해 | 학습 전 이상값 검사·교차 확인이 없고 오염 비중이 충분함 | 특정 셀·시간대의 잘못된 최적화 → [RAN AI/ML Security 3.1 측정·보고 데이터 오염](../../../ai-security/telecom-ai-security/ran-ai-ml-security.md#31-측정보고-데이터-오염) |
| B. 학습 파이프라인 조작 | 학습 환경·파이프라인 접근 | 학습 설정·코드 변경의 검토가 없음 | 의도한 방향으로 편향된 모델 |
| C. 모델 파일 교체 | 모델 저장소·배포 경로 쓰기 권한 | 모델 서명·출처 확인이 없음 | 공격자가 만든 모델의 배포 |
| D. 재학습 경로 오염 | 운영 데이터에 영향을 줄 수 있는 위치 | 재학습 결과가 평가·승인 없이 배포됨 | 시간에 걸친 점진적 왜곡 |
| E. 외부 공급 모델의 백도어 | 모델·앱 공급자 쪽 침해 | 반입 평가가 일반 성능만 봄 | 특정 조건에서만 나타나는 잘못된 제어 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["학습 데이터<br>(측정·보고·외부)"]
    T["학습·평가"]
    S["모델 저장소"]
    P["배포<br>(RIC·앱)"]
    I["추론·제어"]
    D --> T --> S --> P --> I
    I -.->|"운영 데이터로 재학습"| D
    A1["데이터 오염"] -.-> D
    A2["파이프라인 조작"] -.-> T
    A3["모델 교체"] -.-> S
```

텍스트 설명: 측정·보고·외부 데이터로 모델을 학습·평가하고, 모델 저장소에 둔 뒤 RIC나 앱으로 배포하며, 배포된 모델이 추론해 제어를 만든다. 운영 데이터로 다시 학습하면 이 흐름이 되풀이된다. 공격자는 학습 데이터 오염, 학습 파이프라인 조작, 저장소의 모델 교체로 이 흐름의 서로 다른 단계에 들어갈 수 있으며, 단계마다 필요한 권한과 막는 통제가 다르다. 이 그림은 설명용 모델이며 실제 학습 위치와 배포 방식은 O-RAN 구성과 사업자 구현에 따라 다르다.

- 시나리오 A·D는 **입력 데이터에 영향을 줄 수 있는 위치**를, B·C는 **학습 환경·저장소 권한**을, E는 **공급자 쪽 침해**를 전제로 한다.
- 이 문서는 오염 데이터나 백도어 제작 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 부적절한 부하 분산(Load Balancing)·에너지 절감 결정에 따른 셀 혼잡, 서비스 품질 저하 | 오염 모델의 출력이 한계값 없이 제어로 이어진 경우 |
| 무결성(Integrity) | RAN 최적화 정책의 지속적 왜곡 | 오염이 재학습과 갱신으로 유지되는 경우 |
| 탐지 어려움 | 정상 운영 변동과 구별이 어려운 점진적 품질 저하 | 오염이 작고 넓게 퍼진 경우 |
| 영향 범위 | 그 모델을 쓰는 모든 셀·사이트 | 같은 모델을 넓게 배포한 경우 |

- 영향의 크기는 **오염된 단계, 모델 배포 범위, 출력이 제어로 바뀔 때의 한계값과 사후 확인**에 달려 있다. RAN 제어 모델의 오염은 무선 접속 동작에 먼저 나타나며, 코어 장악으로 확대해 쓰지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 학습 데이터 출처 기록, 이상값 검사, 원천 사이 교차 확인 | 구현·사업자 운영 | 시나리오 A·D를 줄인다. 정상 범위 안의 조작은 남는다 → [ML Data Poisoning & Backdoor](../../../ai-security/ml-security/ml-data-poisoning-backdoor.md) |
| 학습 환경·파이프라인의 접근 통제(Access Control)와 변경 검토 | 사업자 운영 | 시나리오 B를 줄인다 |
| 모델 파일의 서명·출처 확인과 저장소 쓰기 권한 최소화 | O-RAN 보안 요구(앱 패키지 서명·검증)와 사업자 운영 | 시나리오 C를 줄인다. 패키지 서명 범위 밖의 모델 갱신은 따로 검증한다. 서명은 무해성을 보이지 않는다 |
| 재학습 결과의 평가·승인과 단계적 배포(Staged Rollout) | 사업자 운영 | 시나리오 D의 왜곡이 넓게 퍼지는 것을 줄인다 |
| 외부 공급 모델의 반입 평가(일반 성능 외 특정 조건 시험, 공급자 정보) | 사업자 운영 | 시나리오 E를 줄이지만 백도어를 모두 찾지는 못한다 |
| 출력의 한계값·영향 범위 제한, 사후 성능 지표 확인과 되돌림(Rollback) | 구현·사업자 설정 | 모든 시나리오의 피해 범위를 줄인다 |
| E2·A1 보호와 입력 검증(Input Validation) | O-RAN 규격 수단과 구현 | 학습·추론 입력 경로의 조작을 줄인다 → [09-03](09-03-E2_Interface_Attack.md) |

### 6.2 탐지

- 학습 데이터 분포가 원천·셀·시간대별로 급변하는지, 특정 단말 집단의 보고가 이웃 셀 지표와 맞지 않는지 본다.
- 모델 갱신 뒤 셀 성능 지표(KPI:Key Performance Indicator)와 제어 요청 패턴의 변화를 이전 모델과 비교한다.
- 모델 저장소·파이프라인의 변경 이력을 승인 기록과 대조한다.

### 6.3 점검

- 모델마다 학습 데이터 원천, 학습 위치, 저장·배포 경로의 무결성 확인, 재학습 승인 절차, 출력의 한계값과 되돌림 조건을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)와 [Telecom AI Security in Practice](../../../ai-security/telecom-ai-security/telecom-ai-security-in-practice.md)에 있다.
- 점검은 **규격이 정한 부분(앱·패키지 보안 요구, AI/ML 관리 구조)**과 **사업자 운영(데이터 검증, 재학습 승인, 출력 한계)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| O-RAN | O-RAN Alliance WG2 규격 | AI/ML 작업 흐름, Non-RT RIC |
| O-RAN | O-RAN Alliance WG11 규격 | RIC·앱 보안 요구·위협 분석 |
| 3GPP | *3GPP TS 28.105* | 5G 시스템 AI/ML 모델·추론 기능의 관리 기능·서비스 |
| 미국 | *NIST AI 100-2* | 적대적 기계 학습 공격 유형(데이터 오염·백도어) |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 개방형 RAN 위협 정리 |
| 논문 | P8 | O-RAN 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [RAN AI/ML Security](../../../ai-security/telecom-ai-security/ran-ai-ml-security.md) — RAN 지능화 위협 전반
- [ML Data Poisoning & Backdoor](../../../ai-security/ml-security/ml-data-poisoning-backdoor.md) — 데이터 오염·백도어의 일반 원리
- [09-01 Near-RT RIC Compromise](09-01-Near-RT_RIC_Compromise.md) — RIC·xApp 침해
- [09-03 E2 Interface Attack](09-03-E2_Interface_Attack.md) — 학습·추론 입력 인터페이스
- [Security Risks 09. O-RAN](README.md)

## 출처

- O-RAN Alliance WG2·WG11 규격, 3GPP *TS 28.105*, *NIST AI 100-2*.
- NIST CSWP 36E, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
