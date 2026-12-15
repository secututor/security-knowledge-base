# Network Analytics & Automation Security

> 약어: AI=Artificial Intelligence, ML=Machine Learning, NWDAF=Network Data Analytics Function, UDM=Unified Data Management, AnLF=Analytics Logical Function, MTLF=Model Training Logical Function, MDA=Management Data Analytics, NF=Network Function, AF=Application Function, NEF=Network Exposure Function, NRF=Network Repository Function, PCF=Policy Control Function, OAM=Operations, Administration and Maintenance, SBA=Service Based Architecture, UE=User Equipment, KPI=Key Performance Indicator, 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소

5G 코어망의 분석 기능과 관리 계층의 분석·자동화가 **어떤 데이터를 모아 어떤 결과를 누구에게 주고, 그 결과가 어떻게 망 동작으로 이어지는가**를 보안 관점에서 다루는 문서다. 통신망 AI의 위치와 조치 수준은 [Telecom AI Fundamentals](telecom-ai-fundamentals.md)에, RAN 쪽 AI 앱은 [RAN AI/ML Security](ran-ai-ml-security.md)에 있다. 망 기능(NF:Network Function) 사이의 인증·인가(Authorization) 위협 자체는 [SBA Security](../../5g-security/security-risks/06-sba-security/README.md)에, 슬라이스 위협은 [Network Slicing Security](../../5g-security/security-risks/07-network-slicing/README.md)에 있다.

## 1. 개요 (What)

이 문서가 다루는 대상은 두 갈래다.

| 대상 | 무엇을 하는가 | 근거 규격 |
|------|-----------|---------|
| 코어망 분석 | NWDAF가 망 기능·관리 계층·응용 기능(Application Function) 등의 데이터를 모아 통계·예측 분석 결과를 만들고, 요청·구독한 소비자(망 기능, 관리 계층)에게 제공. 외부 응용 기능에 대한 노출은 NEF를 경유하는 절차를 지원 | *3GPP TS 23.288* |
| 관리 분석·자동화 | 관리 데이터 분석(MDA)이 관리 데이터로 통계·예측·근본 원인 분석(Root Cause Analysis)·권고를 만들고, 관리 기능·운영자가 결정해 설정 변경을 실행. AI/ML 모델의 학습·시험·배포 관리 | *3GPP TS 28.104*, *28.105* |

두 대상의 공통점은 **분석 결과가 다른 기능의 판단 입력이 된다**는 것이다. 정책 제어 기능(Policy Control Function)이 분석 결과를 보고 서비스 품질 정책(QoS Policy)을 바꾸거나, 관리 기능이 분석 권고를 받아 망 설정을 바꿀 수 있다. 그래서 분석 결과가 틀리면(오염·조작) 그 결과를 믿는 기능의 결정도 틀린다. 또 분석 결과가 가입자 위치·이동·통신 패턴을 담으면 결과 자체가 민감 정보가 된다.

비유하면 **도시의 통계청과 교통 정책 부서**다. 통계청(분석 기능)이 여러 기관의 기록을 모아 예측 보고서를 내고, 정책 부서(소비자 기능)가 그 보고서로 정책을 바꾼다. 원자료가 조작되면 보고서가 틀리고 정책도 틀린다. 보고서를 아무에게나 주면 개인의 이동 패턴이 새어 나간다. 정책 부서가 보고서를 받자마자 자동으로 정책을 바꾸면 틀린 보고서 한 장이 도시 전체에 영향을 준다.

NWDAF와 MDA는 둘 다 분석 기능이지만 같은 기능이 아니다.

| 구분 | NWDAF | MDA |
|------|-------|-----|
| 규격 | *3GPP TS 23.288* | *3GPP TS 28.104* |
| 영역 | 5G 코어망 | 관리·오케스트레이션(Management and Orchestration) |
| 분석 대상 | 코어 망 기능·단말 관련 데이터 등 | 관리 대상 망·서비스 데이터 |
| 소비자 | 코어 망 기능, 관리 계층 등 | 관리 서비스 소비자(Management Service Consumer) |
| 목적 | 망 데이터 분석 | 관리·운영 의사결정 지원 |

그래서 이 문서의 보안 질문은 분석 기능 자체의 보호에 그치지 않는다. **데이터 원천의 신뢰성, 분석 결과의 무결성(Integrity)·신뢰도, 결과 소비자(Analytics Consumer)의 접근 인가, 결과를 쓰는 자동 결정·실행 과정**까지 함께 본다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 분석·자동화의 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["데이터 원천<br>망 기능·관리·외부"] --> C["데이터 수집<br>저장"]
    C --> T["모델 학습<br>MTLF·관리 계층"]
    C --> A["분석<br>AnLF·MDA"]
    T --> A
    A --> K["소비자<br>망 기능·관리 기능"]
    K --> X["결정·실행<br>정책·설정 변경"]
    X --> S
```

텍스트 설명: 망 기능·관리 계층·외부 응용 기능 같은 원천의 데이터가 수집·저장되어 모델 학습과 분석에 쓰인다. 코어망의 NWDAF는 논리적으로 분석 기능(AnLF:Analytics Logical Function)과 모델 학습 기능(MTLF:Model Training Logical Function)을 구분할 수 있으며, 배치 구성에 따라 하나 또는 두 기능을 포함한다(물리적 분리가 필수는 아님). 관리 계층에서는 MDA와 AI/ML 관리 기능이 비슷한 역할을 하지만 영역과 소비자가 다르다. 분석 결과는 요청·구독한 소비자 기능에 전달되고, 소비자가 결정해 정책·설정 변경을 실행하며, 그 결과가 다시 데이터 원천의 상태를 바꾼다. 그림은 이 지식베이스가 정리한 개념 모델이며, 실제 기능 분할과 배치는 규격의 선택 사항과 사업자 구현에 따라 다르다.

| 공격 표면(Attack Surface) | 무엇이 오가는가 | 노려지는 것 | 망 요소(Network Element) 위협 문서 |
|---------|-------------|----------|--------------|
| 원천 → 수집 | 망 기능 이벤트·통계, 관리 데이터, 외부 응용 기능 데이터 | 학습·분석 입력의 무결성 | [06-10 Inter-NF Trust Abuse](../../5g-security/security-risks/06-sba-security/06-01-NF_Impersonation.md) |
| 수집 저장소 | 장기간 쌓인 운영·가입자 관련 데이터 | 대량 노출, 학습 데이터(Training Data) 오염 | — |
| 학습 → 분석 | 학습된 모델과 그 메타데이터 | 모델 변조, 승인되지 않은 모델 사용 | — |
| 분석 → 소비자 | 분석 결과(통계·예측·권고) | 결과 조작, 인가되지 않은 소비자의 결과 조회 | [06-06 OAuth Token Abuse](../../5g-security/security-risks/06-sba-security/06-06-OAuth_Token_Abuse.md) |
| 소비자 → 실행 | 정책·설정 변경 | 분석 결과를 근거로 한 잘못된 자동 변경 | [05-07 PCF Manipulation](../../5g-security/security-risks/05-core-security/05-07-PCF_Manipulation.md) |
| 관리 계층 | 관리 서비스, 자동화 규칙·의도 | 관리 접근 권한, 자동화 규칙 변경 | [07-10 Slice Management API Attack](../../5g-security/security-risks/07-network-slicing/07-05-Slice_Configuration_Tampering.md) |
| 외부 노출 | 외부 응용 기능에 주는 분석 결과, 외부에서 받는 데이터 | 노출 범위, 외부 입력 신뢰 | — |

- NWDAF도 5G 코어의 망 기능이므로 SBA 보안 구조(망 기능 간 상호 인증(Mutual Authentication), 서비스 접근 인가(Service Access Authorization), 보안 통신)의 적용 대상이다. 분석 결과의 접근 통제(Access Control)는 아래처럼 여러 수준에서 생각할 수 있다.

| 인가 수준 | 질문 |
|---------|------|
| 망 기능 | 어떤 망 기능이 서비스를 호출할 수 있는가 |
| 서비스 | 어떤 NWDAF 서비스를 쓸 수 있는가 |
| 분석 유형 | 어떤 분석 유형(Analytics ID)에 접근할 수 있는가 |
| 분석 대상 | 어떤 단말·그룹·영역의 분석을 요청할 수 있는가 |

- *3GPP TS 33.501*은 로밍 환경의 데이터·분석 교환에 대해 데이터·분석 수준의 인가를 다루며, 분석 요청 파라미터에 기반한 사업자 인가 정책과 접근 토큰(Access Token)에 분석 유형을 담는 방식이 있다. 다만 모든 분석 유형·대상 조합의 세부 권한 모델이 일률적으로 규격화된 것은 아니며, 정책의 세분화와 집행은 사업자 구현 영역을 포함한다.

### 2.2 왜 공격이 가능한가

| 원인 | 설명 |
|------|------|
| 분석 결과가 다른 기능의 입력이 된다 | 소비자 기능은 분석 결과를 받아 정책·설정을 결정할 수 있다. 결과를 검증하지 않고 쓰면 분석 기능의 오류·오염이 소비자 결정으로 이어질 수 있다 |
| 데이터 원천이 많다 | 여러 망 기능, 관리 계층, 외부 응용 기능에서 데이터가 온다. 원천 하나가 침해되면 그 원천의 데이터가 학습·분석에 들어갈 수 있다 |
| 과거 데이터가 저장·재사용될 수 있다 | 분석과 모델 학습을 위해 운영·가입자 관련 데이터가 수집되고, 구성에 따라 과거 데이터가 저장·재사용될 수 있다. 보존 기간(Retention Period)과 데이터 범위에 따라 저장소 노출 시 피해가 커질 수 있다 |
| 결과가 개인을 드러낼 수 있다 | 단말 이동성·통신 패턴 같은 분석은 가입자 단위 정보가 될 수 있다. 집계 수준과 소비자 인가가 약하면 추적에 쓰일 수 있다 |
| 자동화가 결정을 이어 붙일 수 있다 | 분석 → 결정 → 실행을 자동으로 잇는 폐루프(Closed Loop) 구성에서는 사람 확인 없이 잘못된 변경이 반복될 수 있다. 모든 구성이 자동 실행인 것은 아니다 |
| 관리 계층 권한이 넓을 수 있다 | 관리 기능과 자동화 규칙은 부여된 권한과 관리 범위에 따라 여러 망 요소의 설정을 바꿀 수 있다. 관리 접근이 침해되면 자동화 기능이 공격 수단으로 악용될 수 있다 |

- 데이터 원천이 많다는 것은 공격 표면이 넓어진다는 뜻이지 그 자체가 취약점(Vulnerability)은 아니다. 이 원인들은 분석 기능에 AI·ML 모델이 쓰이는지와 상관없이 생길 수 있다. 규칙 기반 통계 분석도 원천 오염과 결과 노출 문제를 가진다. AI·ML 모델이 쓰이면 학습 데이터 오염, 모델 변조, 모델 탈취(Model Theft)가 더해진다.

## 3. 공격 유형과 시나리오 (Attack Scenario)

아래 분류는 이 지식베이스가 분석·자동화 관점에서 묶은 것이며 3GPP의 공식 위협 분류가 아니다.

### 3.1 분석 입력 데이터 오염

분석·학습에 쓰이는 데이터에 잘못된 값을 섞어 **분석 결과나 학습된 모델을 바꾸는** 공격이다.

- **경로**: 침해된 망 기능이 조작된 이벤트·통계를 보고, 관리 계층 데이터의 변조, 외부 응용 기능이 보내는 데이터의 조작, 수집 저장소에 직접 접근.
- **성립 조건**: 공격자가 원천 망 기능·관리 시스템·외부 응용 기능을 침해하거나 그 권한을 얻어야 하고, 수집 단계의 원천 인증·값 검증·교차 확인이 약해야 한다. 정상 단말을 이용한 대량 행위(예: 특정 서비스 사용 패턴 생성)로 통계를 바꾸는 경우에는 결과를 바꿀 만한 규모가 필요하다.
- **결과**: 망 기능 부하(NF Load) 예측이 틀려 선택·정책이 한쪽으로 몰리거나, 단말 이상 행동 분석(Abnormal Behaviour Analytics)의 오류로 정상 단말이 이상으로 분류(오탐(False Positive))되거나 실제 이상 단말을 놓친다(미탐(False Negative)). 오탐·미탐은 이상 탐지(Anomaly Detection) 일반의 성능 문제이기도 하므로, 오염이 원인인지는 별도로 확인한다.
- 학습 데이터 오염의 일반 원리는 [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md)에 있다.

### 3.2 분석 결과 조작과 위장

분석 결과 자체가 **전달 중이나 분석 기능에서 바뀌거나, 가짜 분석 기능이 결과를 주는** 경우다.

- **경로**: 침해된 분석 기능, 분석 기능을 사칭하는 망 기능, 보호되지 않은 전달 구간.
- **성립 조건**: 망 기능 간 상호 인증과 전달 구간 보호가 약하거나, 소비자가 분석 기능의 신원(Identity)을 확인하지 않거나, 망 기능 등록·탐색(NF Registration and Discovery) 과정이 오염되어 소비자가 잘못된 분석 기능을 찾는다.
- **결과**: 소비자 기능이 조작된 결과로 정책·설정을 결정한다.
- 망 기능 사칭과 등록·탐색 오염은 [06-01 NF Impersonation](../../5g-security/security-risks/06-sba-security/06-01-NF_Impersonation.md), [06-02 NF Discovery Poisoning](../../5g-security/security-risks/06-sba-security/06-03-NRF_Compromise.md)에 있다.

### 3.3 인가되지 않은 결과 조회와 가입자 정보 추론

분석 결과를 **받을 자격이 없는 주체가 받거나, 자격이 있는 주체가 필요 이상으로 받아** 가입자 정보를 알아내는 경우다.

- **경로**: 넓은 범위로 인가된 소비자 기능, 탈취된 서비스 접근 토큰, 외부 응용 기능에 대한 과도한 노출, 집계 결과를 반복 조회해 개인 단위로 좁히는 질의.
- **성립 조건**: 분석 유형·대상(단말·지역·슬라이스)별 인가가 세분되지 않았거나, 외부 노출 시 집계·최소화가 약하거나, 질의 범위·빈도 제한이 없다. 토큰 탈취에는 토큰 보호 실패라는 별도 조건이 필요하다.
- **결과**: 특정 가입자의 이동 경로·체류 위치·통신 패턴 노출, 위치 추적.
- 가입자 데이터를 분석에 쓰는 것과 그 결과를 제공하는 것은 관할의 개인정보 보호법·통신 비밀 관련 법의 적용을 받을 수 있다. *3GPP TS 23.288*은 지역 규정과 사업자 정책에 따라 단말 가입 정보 저장소(UDM)의 사용자 동의(User Consent)를 확인하고, 분석·모델 학습 목적에 대한 동의 여부와 철회 상태를 처리하는 절차를 정의한다(동의가 없거나 철회되면 해당 단말 데이터의 수집·분석·학습 사용을 제한). 이 절차는 동의를 확인·처리하는 수단이며, 실제로 동의가 필요한지와 처리의 법적 근거는 관할 법률과 처리 목적에 따라 판단한다 → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md).
- 모델·통계 결과에서 개인을 추론(Inference)하는 일반 원리는 [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md)에 있다.

### 3.4 수집 저장소와 모델의 노출·변조

분석을 위해 **쌓인 데이터와 학습된 모델**을 노리는 경우다.

- **경로**: 저장소 접근 권한 탈취, 백업·복제본 노출, 모델 저장 위치의 접근 통제 부재, 승인되지 않은 모델 교체.
- **성립 조건**: 저장소·모델에 대한 접근 통제와 암호화가 약하거나, 모델 배포에 승인·서명·해시 확인이 없다.
- **결과**: 대량의 가입자 관련 데이터 유출, 변조된 모델이 그 모델을 쓰는 분석 전체에 영향.
- 모델·데이터 자산 보호의 일반 통제는 [Model & Data Asset Protection](../ai-infrastructure-security/model-data-asset-protection.md)에, 모델 학습·배포 경로는 [MLOps & LLMOps Pipeline Security](../ai-infrastructure-security/mlops-llmops-pipeline-security.md)에 있다.

### 3.5 분산 학습 참여자의 오염

여러 분석 기능이 모델을 함께 학습하는 구성에서 **참여자 하나가 학습을 오염시키는** 경우다.

- **경로**: 침해되거나 악의적인 참여 분석 기능이 조작된 모델 갱신을 보냄.
- **성립 조건**: 분산 학습(Distributed Learning) 구성을 실제로 쓰고, 집계 단계에 강건한 집계(Robust Aggregation)·참여자 검증이 없다.
- **결과**: 공동 모델의 성능 저하나 특정 입력에서의 오동작.
- *3GPP TS 23.288*은 여러 NWDAF 사이의 연합 학습(Federated Learning)을 규격화하고 있다. 연합 학습 서버(FL Server) 역할의 NWDAF가 클라이언트 NWDAF들의 로컬 학습 결과를 모아 전역 모델(Global Model)을 만들고, 클라이언트는 자기 데이터로 로컬 학습을 한다. 이미 학습된 모델을 다른 NWDAF에 전달하는 **모델 공유(Model Sharing)는 연합 학습과 다르다.** 규격에 기능이 있다는 것과 사업자가 실제로 배치·활성화했다는 것은 별개다.

| 위협 | 설명 |
|------|------|
| 악성 클라이언트 | 조작된 로컬 학습 결과를 서버에 보냄 |
| 전역 모델 오염 | 전역 모델의 정확도·신뢰성 저하, 특정 입력에서의 오동작 |
| 학습 정보 노출 | 공유되는 학습 정보에서 로컬 데이터의 특성이 드러날 가능성 |
| 서버 침해 | 전역 모델 집계·배포의 무결성 훼손 |
| 모델 배포 변조 | 검증되지 않은 모델이 다른 NWDAF로 전달 |

- 원본 데이터를 공유하지 않는다는 사실이 개인정보·보안 위험을 완전히 없애지는 않는다. 일반 원리는 [Federated Learning Security](../ml-security/federated-learning-security.md)에 있다.

### 3.6 폐루프 자동화의 악용

분석 → 결정 → 실행이 자동으로 이어지는 구성에서 **자동화 자체가 공격의 증폭기**가 되는 경우다.

- **경로**: 3.1~3.3으로 분석 결과를 바꾸거나, 자동화 규칙·임계값·의도(Intent)를 바꿀 수 있는 관리 권한을 얻음.
- **성립 조건**: 결정·실행 단계에 변경 범위 제한, 변경 빈도 제한, 사람 승인, 사후 확인이 없거나 약하다. 자동화 규칙 변경이 승인 대상이 아니다.
- **결과**: 잘못된 설정 변경이 빠르게 여러 망 요소에 퍼지거나, 자동화 규칙끼리 서로 반대로 동작해 설정이 진동한다.
- *3GPP TS 28.104*는 관리 제어 루프(Management Control Loop)를 관측·분석·결정·실행으로 나누며, 분석 결과 생성과 조치의 결정·실행은 논리적으로 구분된다. 개방형 루프(Open Loop)에서는 운영자가 조치를 결정하고, 폐루프에서는 분석 결과를 소비하는 관리 기능이 사람 확인 없이 조치를 결정·실행할 수 있다. 그래서 분석 오류가 자동화된 관리 조치로 이어질 가능성을 고려한다 → [Telecom AI Fundamentals 3.1 사용 위치별 정리](telecom-ai-fundamentals.md#31-사용-위치별-정리).

### 3.7 의도 기반 관리의 해석 오류와 악용

운영자가 원하는 결과(의도)를 선언하면 시스템이 이를 구체적 설정으로 바꾸는 **의도 기반 관리(Intent-based Management)**에서는 의도의 표현과 해석이 새로운 경계가 된다.

- **경로**: 권한 없는 주체가 의도를 제출·변경, 모호한 의도를 시스템이 넓게 해석, 의도와 실제 적용 설정이 어긋남.
- **성립 조건**: 의도 제출 권한이 세분되지 않았거나, 의도가 바꿀 설정의 범위를 사전에 보여 주지 않거나, 의도 충족(Intent Fulfilment) 여부를 사후 확인하지 않는다.
- **결과**: 의도한 범위보다 넓은 설정 변경, 다른 서비스·슬라이스에 영향.
- 자연어 운영 보조나 에이전트가 의도를 만들어 내는 경우의 위협은 [AI in Network Operations & Security 3.3 운영 에이전트의 과도한 권한](ai-network-operations-security.md#33-운영-에이전트의-과도한-권한)에서 다룬다.

### 3.8 슬라이스 관리와의 연계

분석 결과가 **슬라이스 부하·품질 판단과 슬라이스 관리 자동화**에 쓰일 때의 위험이다.

- **경로**: 슬라이스 단위 분석 결과의 조작, 슬라이스 관리 인터페이스를 통한 자동 변경, 한 테넌트가 다른 테넌트 슬라이스의 분석 결과를 조회.
- **성립 조건**: 슬라이스 단위 결과의 소비자 인가가 테넌트별로 나뉘지 않았거나, 슬라이스 자원 변경 자동화에 범위 제한이 없다.
- **결과**: 슬라이스 자원 배분 왜곡, 다른 테넌트 정보 노출.
- 슬라이스 위협은 [07-05 Slice Configuration Tampering](../../5g-security/security-risks/07-network-slicing/07-05-Slice_Configuration_Tampering.md), [07-09 Slice Resource Starvation](../../5g-security/security-risks/07-network-slicing/07-04-Cross-Slice_DoS.md)에 있다.

### 3.9 시나리오 예: 부하 예측 오염을 통한 정책 왜곡

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant ATK as 공격자
    participant SRC as 침해된 원천 NF
    participant AN as 분석 기능
    participant CON as 소비자 NF
    participant NET as 망 자원
    ATK->>SRC: 원천 NF 침해
    SRC->>AN: 조작된 부하 통계 보고
    AN->>AN: 잘못된 부하 예측
    AN->>CON: 예측 결과 제공
    CON->>NET: 선택·정책 변경
    Note over CON,NET: 검증·범위 제한이 없으면 한쪽 자원에 부하 집중
```

텍스트 설명: 공격자가 데이터 원천인 망 기능 하나를 침해해 조작된 부하 통계를 분석 기능에 보고하게 한다. 분석 기능은 이 데이터로 잘못된 부하 예측을 만들고, 예측을 구독한 소비자 망 기능(Consumer NF)이 그 결과로 선택·정책을 바꾼다. 그 결과 특정 자원에 부하가 몰릴 수 있다. 이 시나리오가 성립하려면 공격자가 원천 망 기능을 침해하는 별도 단계를 거쳐야 하고, 조작된 정보가 충분한 검증·교차 확인 없이 분석에 쓰여야 한다. 또 분석 결과가 틀렸다고 소비자가 반드시 잘못된 결정을 하는 것은 아니다. 소비자가 해당 분석 유형을 실제 결정에 쓰고, 결과를 추가 검증 없이 자동 결정에 반영하고, 그 결정이 자원 선택이나 부하 분산(Load Balancing)에 실제로 적용되어야 부하 집중이 생긴다. 분석 결과를 어떻게 쓰는지는 분석 유형과 소비자 기능에 따라 다르며, 분석 결과가 곧 설정 변경 명령이 되는 구조라고 일반화할 수 없다. 실제 성립 여부는 원천 데이터 검증, 교차 확인, 소비자 쪽 정책 검증, 실행 후 감시 수준에 따라 달라진다. 원천 침해가 이미 일어났다면 공격자는 분석 기능을 거치지 않는 다른 공격도 할 수 있으므로, 이 시나리오의 핵심은 침해의 영향이 분석 결과를 통해 **다른 기능의 결정으로 넓어지는 경로**다. 이 지식베이스가 성립 조건을 설명하려고 만든 가상 시나리오이며 규격에 명시된 공격 절차나 공개된 사고가 아니다.

## 4. 영향 (Impact)

| 측면 | 구체적 피해 | 주로 관련된 유형 |
|------|----------|--------------|
| 가용성(Availability) | 잘못된 선택·정책으로 특정 자원에 부하 집중, 자동화로 퍼진 잘못된 설정, 설정 진동 | 3.1, 3.2, 3.6, 3.7 |
| 무결성 | 분석 결과·모델이 공격자 의도대로 바뀌고, 그 결과를 믿는 기능의 결정이 함께 틀어짐 | 3.1, 3.2, 3.4, 3.5 |
| 기밀성(Confidentiality) | 수집 저장소의 대량 데이터 유출, 분석 모델 자산 유출 | 3.4 |
| 프라이버시 | 이동 경로·체류 위치·통신 패턴 노출, 위치 추적 | 3.3, 3.4 |
| 테넌트 경계 | 다른 슬라이스 테넌트의 분석 결과 노출, 자원 배분 왜곡 | 3.8 |

- 영향의 크기는 분석 결과를 쓰는 기능의 조치 수준과 영향 범위에 따라 다르다. 결과를 운영자가 보고 판단하는 구성과 소비자 기능이 자동으로 반영하는 구성은 같은 오염에도 피해가 다르다 → [Telecom AI Fundamentals 3.2 조치 수준](telecom-ai-fundamentals.md#32-조치-수준).

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 통제 | 내용 | 막는 유형 |
|------|------|---------|
| 망 기능 인증·서비스 인가 | 분석 기능과 원천·소비자 망 기능 사이의 상호 인증과 서비스 접근 인가가 실제로 활성화되고 올바르게 구성되어 있는지 확인 | 3.2, 3.3 |
| 소비자별 세분 인가 | 분석 유형·대상(단말·지역·슬라이스)·조회 범위별로 소비자 인가를 나눔. 외부 응용 기능에는 노출 기능(Exposure Function)을 거쳐 필요한 집계 수준만 제공 | 3.3, 3.8 |
| 원천 검증 | 원천별 값 범위·일관성 검사, 여러 원천의 교차 확인, 원천 하나의 영향 제한 | 3.1 |
| 데이터 최소화(Data Minimization) | 분석 목적에 필요한 데이터만 수집·사용, 가능한 경우 가입자 식별 정보의 가명 처리(Pseudonymization)·집계, 보존 기간 제한, 사용자 동의 확인 절차의 적용 | 3.3, 3.4 |
| 저장소·모델 보호 | 수집 저장소와 모델의 접근 통제·암호화, 모델 배포의 승인·서명·해시 확인, 이전 버전 보관 | 3.4 |
| 분산 학습 통제 | 참여 분석 기능의 인증, 강건한 집계, 참여자별 갱신 감시 | 3.5 |
| 결과 신뢰성 확인 | 분석 입력의 출처·수집 경로 확인, 비정상 통계 변화 탐지, 분석 결과에 담길 수 있는 신뢰도·유효 기간(Validity Period) 정보의 활용, 소비자 쪽 한계값과 결과가 이상할 때의 기본 동작 | 3.1, 3.2, 3.6 |
| 자동화 안전 장치 | 자동 변경의 범위·빈도 제한, 영향 범위가 큰 변경의 사람 승인, 사후 KPI 확인과 자동 되돌림(Rollback) 조건, 자동화 규칙·임계값 변경의 승인 | 3.6, 3.7 |
| 의도 처리 통제 | 의도 제출 권한 세분, 적용 전 변경 범위 표시, 충족 여부 사후 확인 | 3.7 |
| 관리 접근 통제 | 관리 계층 계정의 최소 권한(Least Privilege)·다중 인증(MFA:Multi-Factor Authentication)·변경 기록 | 3.6, 3.7, 3.8 |

- 망 기능 인증·인가의 규격 기반은 *3GPP TS 33.501 V19.7.0 (Release 19)*이고, 망 자동화 지원 기능(eNA:enablers for Network Automation)의 보안 측면은 3GPP 연구 보고서(*3GPP TR 33.866*)에서도 검토되었다. 연구 보고서의 검토 결과가 곧 규범 요구사항은 아니지만 위협 모델(Threat Model)과 연구 배경의 근거로 쓸 수 있다.
- 위 통제 목록은 규격이 모든 NWDAF에 일률적으로 요구하는 필수 절차가 아니라, 규격의 분석 구조를 바탕으로 이 지식베이스가 정리한 보안 설계 권고다.
- 데이터 최소화와 가명 처리는 위험을 줄이지만, 가명 처리는 익명 처리(Anonymization)와 다르다. 식별자를 바꿔도 이동 패턴·접속 시간·위치 정보를 결합하면 재식별(Re-identification)될 수 있고, 가명 처리만으로 법률상 개인정보 보호 의무가 자동으로 충족되지 않는다 → [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md).

### 5.2 탐지

아래 신호는 보안 사고(Security Incident)나 분석 이상을 확정하는 증거가 아니라 추가 분석이 필요한 이상 징후다. 변경 이력, 트래픽, 망 구성, 장애 정보와 함께 본다.

| 신호 | 의미할 수 있는 것 | 정상일 수 있는 경우 |
|------|--------------|----------------|
| 원천 하나의 보고 값이 다른 원천과 설명되지 않게 어긋남 | 원천 침해, 데이터 조작 | 측정 범위·시점 차이, 원천 장애 |
| 분석 결과가 실제 KPI와 반복적으로 어긋남 | 입력 오염, 모델 변조, 모델 노후 | 트래픽 패턴 변화, 망 구성 변경 |
| 소비자의 조회 유형·대상·빈도 급변 | 권한 남용, 토큰 탈취, 개인 단위 추론 시도 | 승인된 기능 추가, 행사·장애 대응 |
| 단말 단위 결과의 대량 조회 | 위치 추적·정보 수집 | 승인된 운영 분석 |
| 자동 변경의 빈도 급증, 같은 설정의 왕복 변경 | 자동화 악용, 규칙 충돌 | 실제 망 상태 변화, 경계 조건 진동 |
| 자동화 규칙·임계값·의도의 미승인 변경 | 관리 권한 악용 | 기록되지 않은 정상 변경(절차 위반) |
| 모델 버전·해시의 미승인 변경 | 모델 변조 | 기록되지 않은 정상 배포(절차 위반) |

- 분석 결과 조회 기록, 자동 변경 기록, 망 KPI를 같은 시간 축에서 함께 봐야 원인을 좁힐 수 있다. 수집·상관 분석의 일반 설계는 [AI Telemetry, Detection & Posture](../ai-infrastructure-security/ai-telemetry-detection-posture.md)에 있다.

### 5.3 시험

| 시험 | 방법 | 확인할 것 |
|------|------|---------|
| 인가 시험 | 권한이 다른 소비자로 분석 유형·대상별 조회 시도 | 범위 밖 조회 차단, 기록 |
| 원천 조작 시험 | 시험 환경에서 원천 하나의 값을 바꿔 분석 결과와 소비자 결정을 관찰 | 교차 확인·한계값 동작, 영향 범위 |
| 추론 시험 | 집계 결과를 반복·조합 조회해 개인 단위로 좁혀지는지 확인 | 집계 수준·질의 제한의 효과 |
| 자동화 중지·되돌림 시험 | 자동 변경을 멈추거나 이전 설정으로 되돌림 | 기본 동작 유지, 전환 시간, 서비스 영향 |
| 의도 처리 시험 | 모호하거나 범위가 넓은 의도 제출 | 변경 범위 표시, 승인 요구, 거부 동작 |

- 운영망에서의 시험은 서비스 영향이 크므로 시험 환경에서 먼저 하고, 운영망 시험에는 범위·중단 기준을 엄격히 둔다. AI 시험 일반은 [AI Security Testing](../ai-security-assessment/ai-security-testing.md)에 있다.

## 6. 심화 (Advanced)

### 6.1 규격 자료별 점검 관점

| 자료 | 다루는 것 | 성격 | 점검 관점 |
|------|---------|:---:|---------|
| *3GPP TS 23.288* | 망 데이터 분석 서비스 구조(NWDAF, 분석·학습 기능 분할, 데이터 수집, 분석 결과 제공, 연합 학습, 사용자 동의 처리) | 기술 규격(TS:Technical Specification) | 원천·소비자 목록, 분석 유형별 소비자, 외부 노출 경로 |
| *3GPP TS 28.104* | MDA 구조와 관리 제어 루프에서의 관측·분석·결정·실행 역할(개방형·폐루프) | 기술 규격 | 분석 결과와 실행의 분리, 결정 주체 |
| *3GPP TS 28.105* | 관리 계층의 AI/ML 관리와 운영 작업 흐름(학습·시험·에뮬레이션·배포·추론, 에뮬레이션은 선택) | 기술 규격 | 모델 승인·배포 기록, 시험 결과 |
| *3GPP TS 28.312* | 이동통신망의 의도 기반 관리 서비스(Intent driven management services for mobile networks) | 기술 규격 | 의도 제출 권한, 충족 보고(Intent Fulfilment Report) |
| *3GPP TS 28.100* | 자율망 수준(Autonomous Network Levels) | 기술 규격 | 자동화 수준의 설명(이 지식베이스의 조치 수준과는 다른 분류) |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 코어 보안 구조(Security architecture and procedures for 5G System), 망 기능 인증·서비스 접근 보안, 데이터·분석 교환 보호 | 기술 규격 | 분석 기능에 적용된 인증·인가 설정, 분석 수준 인가 |
| *3GPP TR 33.866* | 5G 시스템 망 자동화 지원 기능(eNA)의 보안 측면 연구(Phase 2) | 연구 보고서 | 위협 모델·연구 배경의 근거(규범 요구사항 아님) |

- 기능 이름(분석 기능·학습 기능 분할 등)과 분석 유형의 정확한 목록은 규격 원문을 기준으로 하며, 규격이 정한 선택 사항 중 무엇을 쓰는지는 사업자 구성으로 확인한다.

### 6.2 규격 정의와 운영자 확인 사항

| 구분 | 규격이 정의하는 것 | 운영자·구현자가 확인할 것 |
|------|---------------|----------------------|
| 분석 구조 | 분석 기능, 데이터 수집, 결과 제공 절차 | 실제 배치된 분석 기능과 기능 분할, 쓰는 분석 유형 |
| 인증·인가 | 망 기능 간 인증, 서비스 접근 인가 틀 | 소비자별 인가 범위의 세분 정도, 토큰 보호 |
| 외부 노출 | 노출 기능을 거친 외부 제공 구조 | 외부 응용 기능별 제공 범위와 집계 수준 |
| 관리 분석 | 관측·분석·결정·실행의 구분 | 어떤 권고가 자동 실행으로 이어지는가 |
| AI/ML 관리 | 학습·시험·배포 등 관리 기능 | 모델 승인 절차, 버전 기록, 되돌림 |
| 의도 기반 관리 | 의도 표현과 처리 | 의도 제출 권한, 변경 범위 표시와 승인 |
| 개인정보 | 규격의 보안·프라이버시 관련 요구 | 관할 법령에 따른 처리 근거·동의·보존 기간 |

### 6.3 점검 증거

| 점검 대상 | 증거 |
|---------|------|
| 분석 기능 목록 | 배치된 분석 기능, 분석 유형, 원천·소비자 목록, 모델 버전 |
| 인가 | 소비자별 인가 설정과 실제 조회 기록의 비교 |
| 외부 노출 | 외부 응용 기능별 제공 분석과 집계 수준 설정 |
| 데이터 | 수집 항목, 보존 기간, 가명 처리 방식, 저장소 접근 기록 |
| 자동화 | 자동 실행 대상 목록, 범위·빈도 제한 설정, 승인 기록, 되돌림 시험 기록 |
| 모델 | 배포 모델의 해시·서명과 승인 기록의 일치 |

### 6.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *3GPP TS 23.288* | 코어망 분석 구조 |
| *3GPP TS 28.104*, *28.105*, *28.312*, *28.100* | 관리 분석, AI/ML 관리, 의도 기반 관리, 자율망 수준 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 망 기능 간 인증·인가 |
| *3GPP TR 33.866* | 망 자동화 보안 측면 연구 |
| ENISA 5G Threat Landscape ([EU-1](../../5g-security/references/enisa-framework/README.md)) | 5G 자산·위협 지형 |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 공격 분류 |

## 관련 문서

- 상위: [Telecom AI Security](README.md)
- 이전: [RAN AI/ML Security](ran-ai-ml-security.md)
- 다음: [AI in Network Operations & Security](ai-network-operations-security.md)
- 5G 위협: [SBA Security](../../5g-security/security-risks/06-sba-security/README.md), [Core Network Security](../../5g-security/security-risks/05-core-security/README.md), [Network Slicing Security](../../5g-security/security-risks/07-network-slicing/README.md)
- ML 원리: [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md), [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md)
- AI 인프라: [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md), [Model & Data Asset Protection](../ai-infrastructure-security/model-data-asset-protection.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 23.288* | 분석 기능 구조, 분석 결과 제공 |
| *3GPP TS 28.104*, *28.105*, *28.312*, *28.100* | 관리 분석·AI/ML 관리·의도 기반 관리·자율망 수준 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 망 기능 간 인증·인가 |
| *3GPP TR 33.866* | 망 자동화 보안 측면 연구 |
| *NIST AI 100-2 E2025* | 공격 분류 참조 |

- 공격 유형 분류, 성립 조건, 시나리오, 대응·탐지·시험 표는 위 자료와 ML 보안의 일반 원리를 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
