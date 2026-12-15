# RAN AI/ML Security

> 약어: AI=Artificial Intelligence, ML=Machine Learning, RAN=Radio Access Network, NR=New Radio, O-RAN=Open RAN, RIC=RAN Intelligent Controller, SMO=Service Management and Orchestration, O-CU=O-RAN Central Unit, O-DU=O-RAN Distributed Unit, UE=User Equipment, CSI=Channel State Information, KPI=Key Performance Indicator, 3GPP=3rd Generation Partnership Project, TR=Technical Report, TS=Technical Specification, WG=Working Group, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안국, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems

RAN에서 쓰이는 AI·ML 모델과 AI 앱이 **어떤 경로로 공격받고 어떻게 지키는가**를 다루는 문서다. 통신망 AI의 위치·기능 틀(Functional Framework)·조치 수준은 [Telecom AI Fundamentals](telecom-ai-fundamentals.md)에, RIC 장악(RIC Compromise)이나 E2·A1 인터페이스 공격 같은 **망 요소(Network Element) 자체의 위협**은 [O-RAN Security](../../5g-security/security-risks/09-oran-security/README.md)에 있다. 이 문서는 그 위에서 **모델·학습 데이터(Training Data)·앱 반입·앱 간 상호작용**의 관점을 맡는다. 포이즈닝·회피·모델 추출(Model Extraction)의 일반 원리는 [ML Security](../ml-security/README.md)로 연결한다.

## 1. 개요 (What)

RAN AI/ML 보안은 기지국 기능, O-RAN 제어기(RIC)의 앱, 무선 접속 구간(Air Interface)의 모델이 **잘못된 데이터로 학습하거나, 조작된 입력으로 잘못 판단하거나, 악성·취약한 앱으로 바뀌거나, 서로 충돌하는** 경우를 막는 일이다. 대상은 크게 세 가지다.

| 대상 | 예 | 주요 질문 |
|------|---|---------|
| RIC와 AI 앱 | Near-RT RIC의 xApp, Non-RT RIC의 rApp, 그 안의 모델 | 앱은 무엇을 읽고 무엇을 바꿀 수 있는가, 누가 앱을 반입하는가 |
| RAN 노드의 AI 기능 | 장비에 내장된 에너지 절감(Energy Saving)·부하 분산(Load Balancing)·이동성 최적화(Mobility Optimization) 모델 | 모델은 어떤 입력을 믿고, 누가 모델을 갱신하는가 |
| 무선 접속 구간 모델 | CSI 피드백 개선(CSI Feedback Enhancement), 빔 관리(Beam Management), 위치 정확도 개선(Positioning Accuracy Enhancement) 모델(단말 쪽(UE-side)·망 쪽·양측) | 단말과 망에 걸친 모델의 무결성(Integrity)과 호환을 어떻게 보장하는가 |

비유하면 **여러 업체가 납품한 자동 신호 제어 프로그램이 한 관제 센터에서 함께 도는 상황**이다. 감지기 보고가 조작되면 모든 프로그램이 틀린 판단을 하고(데이터 오염), 한 업체의 프로그램이 몰래 다른 데이터를 모으거나(앱 권한 남용), 두 프로그램이 같은 신호를 서로 반대로 바꾸려 하면(앱 간 충돌) 교통이 엉킨다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 RIC 구조와 공격 표면

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph SG["SMO"]
        R["rApp"] -->|"R1"| NR["Non-RT RIC<br>프레임워크"]
        M["관리 기능"]
    end
    NR -->|"A1"| NP["Near-RT RIC<br>플랫폼"]
    X["xApp"] --- NP
    NP -->|"E2"| E["E2 Node<br>O-CU·O-DU 등"]
    M -->|"O1"| E
    U["단말"] --> E
```

텍스트 설명: SMO 안의 Non-RT RIC 프레임워크에서 rApp이 R1 서비스를 이용해 동작하고, Non-RT RIC는 A1 인터페이스로 Near-RT RIC에 정책 기반 지침(Policy-based Guidance), 보강 정보(Enrichment Information), ML 모델 관리 지원을 제공한다. Near-RT RIC 플랫폼이 xApp을 호스팅하며, xApp은 E2 인터페이스를 통해 RAN 노드(E2 Node, 예: O-CU·O-DU)와 정보 교환·제어 절차를 수행한다. SMO는 O1 인터페이스로 Near-RT RIC를 포함한 관리 대상 O-RAN 요소를 관리하고, 단말의 측정 보고(Measurement Report)는 E2 Node로 들어간다. 그림은 O-RAN 구조의 주요 구성요소만 단순화한 것이며, 실제 배치와 인터페이스 범위는 O-RAN 규격의 판과 사업자 구현에 따라 다르다.

| 공격 표면(Attack Surface) | 무엇이 오가는가 | AI 관점에서 노려지는 것 | 망 요소 위협 문서 |
|---------|-------------|-------------------|--------------|
| 단말 → E2 Node | 측정 보고, 상태 정보 | 학습·추론(Inference) 입력 | [RAN Security](../../5g-security/security-risks/03-ran-security/README.md) |
| E2 | RAN 정보, 제어 메시지 | 앱 입력, 앱이 내리는 제어 | [09-03 E2 Interface Attack](../../5g-security/security-risks/09-oran-security/09-03-E2_Interface_Attack.md) |
| Near-RT RIC 플랫폼 | 앱 실행, 공용 데이터, 앱 간 조정 | 앱 격리, 공용 데이터 접근, 충돌 조정 | [09-01 Near-RT RIC Compromise](../../5g-security/security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md) |
| xApp·rApp | 앱 코드와 모델 | 악성·취약 앱, 과도한 권한, 모델 변조 | [09-02 Malicious xApp](../../5g-security/security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md) |
| A1 | 정책, 보강 정보 | 조작된 정책·보강 정보로 앱 판단을 바꿈 | [09-04 A1 Interface Attack](../../5g-security/security-risks/09-oran-security/09-03-E2_Interface_Attack.md) |
| R1·SMO | rApp의 데이터·서비스 접근, 모델 학습·배포 | 학습 데이터, 모델 저장·배포 경로 | — |
| O1 | 관리·구성, 성능 데이터 | 학습 데이터 원천, 설정 변경 경로 | — |

- 각 인터페이스의 보안 프로토콜과 보호 요구사항(인증·인가(Authorization), 기밀성(Confidentiality)·무결성 보호 등)은 O-RAN Alliance WG11 규격이 **인터페이스의 특성에 따라** 정한다. 모든 인터페이스에 같은 방식이 적용되는 것은 아니다. 규격에 보안 요구사항(Security Requirements)이 있다는 사실과 실제 망에서 그 보호가 활성화되고 올바르게 구성되어 있다는 사실은 별개이므로 점검에서는 활성화·구성 상태를 확인한다.

### 2.2 왜 공격이 가능한가

| 원인 | 설명 |
|------|------|
| 일부 입력이 망 밖의 영향을 받는다 | 단말 보고와 무선 환경 등 일부 입력은 망 외부의 단말이나 전파 환경에 영향을 받을 수 있다. 기지국 내부 측정값·성능 카운터·운영 데이터 같은 다른 입력도 있다 |
| 모델은 입력의 출처를 보장하지 않는다 | 모델 자체는 입력의 출처와 무결성을 보장하지 않는다(이상 입력을 탐지하는 모델이 있어도 출처 인증과는 다르다). 입력 검증(Input Validation)은 데이터 수집·전처리·검증 같은 모델 밖의 통제와 함께 해야 한다 |
| 앱이 여러 공급자에서 온다 | 개방형 구조에서는 플랫폼 공급자와 앱 개발자가 다를 수 있어, 앱 반입 검증과 권한 범위가 운영자의 통제 과제가 된다 |
| 앱이 같은 자원을 함께 다룬다 | 여러 앱이 같은 셀의 파라미터나 서로 영향을 주는 파라미터를 바꿀 수 있다 |
| 결정이 빠르고 자동일 수 있다 | 준실시간(Near-Real-Time) 이하 루프에서는 결정마다 사람이 확인하기 어려워, 자동 실행되는 기능의 잘못된 결정이 반복될 수 있다. 모든 xApp이 자동 제어를 하는 것은 아니다 |
| 피드백이 학습으로 돌아올 수 있다 | 조치 결과나 운영 데이터가 후속 학습에 재사용되는 구조에서는 오염된 데이터가 다음 모델의 학습이나 성능에 영향을 줄 수 있다. 모든 구조가 자동으로 피드백을 학습에 쓰는 것은 아니다 → [Telecom AI Fundamentals 2.2 기능 단위와 흐름](telecom-ai-fundamentals.md#22-기능-단위와-흐름) |

- 이 원인들은 O-RAN에만 있는 것이 아니다. 장비 내장 AI 기능도 입력 신뢰·모델 갱신·피드백 문제를 같이 가진다. 개방형 구조에서는 구성요소와 인터페이스가 분리되어 보안 통제(Security Control) 지점을 명시적으로 설계할 수 있는 면이 있다. 반면 공급자와 인터페이스가 늘어나면 책임 경계, 구성 일관성, 통합 보안 검증이 복잡해질 수 있다. 인터페이스가 공개되어 있어도 공급자 간 책임 분담이나 운영 권한이 불명확할 수 있다.

## 3. 공격 유형과 시나리오 (Attack Scenario)

아래 분류는 이 지식베이스가 RAN AI 관점에서 묶은 것이며 O-RAN이나 3GPP의 공식 위협 분류가 아니다. O-RAN WG11의 위협 모델(Threat Model)은 원문을 기준으로 본다.

### 3.1 측정·보고 데이터 오염

학습에 쓰이는 측정값·보고·성능 데이터에 잘못된 값을 섞어 **모델이 잘못 배우게** 하는 공격이다.

- **경로**: 조작된 단말이 허용된 보고 경로로 잘못된 측정값을 보내거나, 침해된 RAN 노드·관리 경로가 성능 데이터를 바꾸거나, 학습 데이터 저장소에 직접 접근한다.
- **성립 조건**: 오염된 값이 검증 없이 학습 데이터에 들어가고, 공격자가 결과를 바꿀 만큼의 비중을 차지할 수 있어야 한다(여러 단말 통제, 특정 셀·시간대에 집중 등). 학습 전 이상값 검사와 원천 간 교차 확인이 있으면 성립이 어려워진다.
- **결과**: 특정 셀의 부하를 낮게 학습시켜 그 셀로 단말이 몰리게 하거나, 에너지 절감 모델이 필요한 시간대에 셀을 끄게 하는 식의 품질 저하.
- 일반 원리와 방어의 한계는 [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md)에 있다. 망 요소 관점의 사례는 [09-05 AI/ML Model Poisoning](../../5g-security/security-risks/09-oran-security/09-05-AI_ML_Model_Poisoning.md)에 있다.

### 3.2 실행 중 입력 조작

이미 배포된 모델에 **조작된 입력을 넣어 그 순간의 판단을 바꾸는** 공격이다. 회피 공격(Evasion Attack)의 통신망 형태다.

- **경로**: 조작된 단말 보고, 무선 신호 조작(간섭·가짜 신호), 침해된 E2 Node가 보내는 RAN 정보, 조작된 A1 보강 정보.
- **성립 조건**: 공격자가 모델 입력의 일부를 바꿀 수 있어야 하고, 그 변화가 모델 결정을 바꿀 만큼 커야 한다. 무선 신호를 이용하는 경우 전파 환경·거리·출력 같은 물리 조건이 붙는다. 연구에서는 무선 신호 분류 모델 등에 대한 적대적 입력(Adversarial Input)과, 공격자가 보낸 교란 신호가 수신 신호에 겹쳐 분류 결과를 바꾸는 무선 구간(over-the-air) 교란이 보고되었다. 특정 실험 조건의 결과이며 운영망에서 같은 효과가 재현된다는 뜻은 아니다. 성립 여부와 영향은 전파 환경, 공격자와 수신기 사이의 거리·채널 상태, 송신 출력, 수신 조건, 공격자가 아는 채널 정보에 좌우된다.
- **결과**: 잘못된 핸드오버·빔 선택·부하 분산 결정, 탐지 모델 회피.
- 일반 원리는 [Evasion Attacks](../ml-security/evasion-attacks.md)에 있다.

### 3.3 악성·취약한 앱과 모델의 반입

xApp·rApp이나 그 안의 모델이 **처음부터 악성이거나, 취약점(Vulnerability)을 가지거나, 반입 경로에서 바뀌는** 경우다.

- **경로**: 악성 앱 반입, 정상 앱의 갱신 경로 변조, 앱이 쓰는 라이브러리·컨테이너 이미지·모델 파일의 변조, 안전하지 않은 모델 파일 로딩.
- **성립 조건**: 반입 시 출처·서명·요구 권한 검토가 없거나 형식적이고, 플랫폼이 앱에 넓은 권한을 준다. 앱 서명은 출처와 패키지 무결성을 확인하는 수단이지 앱 자체가 안전하거나 서명 주체를 믿을 수 있음을 보증하지 않는다. 서명한 주체가 악의적이거나 서명 키가 유출되면 막지 못하므로, 운영자는 서명·인증서 검증 외에 요구 권한, 취약점 분석 결과, 동작 특성, 시험 결과를 함께 검토한다. 이런 검증 절차의 구성은 운영자가 정하며 규격이 모든 앱에 같은 절차를 의무화한 것은 아니다.
- **결과**: 앱이 허용된 범위 밖의 데이터를 모으거나, 잘못된 제어를 내리거나, 플랫폼 침해의 발판이 된다.
- 공급망 공격의 일반 통제는 [LLM Supply Chain](../llm-security/llm-supply-chain.md)과 [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md)에, 모델 파일 보호는 [Model & Data Asset Protection](../ai-infrastructure-security/model-data-asset-protection.md)에 있다.

### 3.4 앱 권한 남용과 데이터 노출

정상적으로 반입된 앱이라도 **필요 이상의 데이터를 읽거나 필요 이상의 제어를 하는** 경우다.

- **경로**: xApp이 업무에 필요한 범위를 넘어 단말 단위 정보나 이벤트를 구독하거나, 플랫폼의 공용 데이터 저장소에서 다른 앱이 생성·관리하는 데이터에 접근하거나, 허용된 제어 범위를 넘는 요청을 보낸다.
- **성립 조건**: 앱이 해당 서비스에 접근할 권한을 얻었거나 권한 검사가 미흡해야 한다. 앱별 서비스 구독·제어 권한이 충분히 세분되지 않았거나, 공용 데이터에 대한 앱별 인증·인가와 격리가 미흡한 경우다. 권한이 적절히 분리되어 있으면 xApp이라는 이유만으로 다른 앱의 정보를 볼 수는 없다. O-RAN WG11 보안 요구사항은 Near-RT RIC의 데이터 접근 인증·인가와 최소 권한(Least Privilege)을 다룬다.
- **결과**: 단말 단위 측정·위치 관련 정보의 노출(프라이버시), 다른 앱 결정의 방해.
- 앱 신원과 최소 권한의 일반 통제는 [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md)에 있다.

### 3.5 앱 간 충돌과 조정 악용

여러 앱이 **같은 파라미터나 서로 영향을 주는 파라미터, 상충하는 목표 지표**를 다루면서 서로의 결정을 무력화하거나 망을 불안정하게 만드는 경우다. 공격이 아니어도 생기며, 악성 앱은 이를 이용할 수 있다.

- **형태**: O-RAN은 충돌을 세 가지로 나눈다. 직접 충돌(Direct Conflict)은 여러 앱이 같은 대상의 같은 파라미터에 서로 다른 값을 요청하는 경우다. 간접 충돌(Indirect Conflict)은 서로 다른 파라미터를 바꾸지만 같은 제어 효과나 시스템 동작에 영향을 주는 경우다(예: 안테나 기울기(Antenna Tilt)와 측정 오프셋이 모두 핸드오버 경계를 바꿈). 암묵적 충돌(Implicit Conflict)은 명시적인 파라미터 충돌은 없지만 파악하기 어려운 상호작용으로 전체 성능이나 서비스 목표가 나빠지는 경우다(예: 에너지 절감과 용량 확보의 상호작용).
- **성립 조건**: 플랫폼의 충돌 조정 기능이 없거나 앱의 영향 범위를 알지 못한다. 앱이 자신이 바꾸는 파라미터를 정직하게 선언하지 않으면 조정이 어렵다.
- **결과**: 파라미터 진동, 핑퐁 핸드오버, 특정 기능의 무력화.
- O-RAN Near-RT RIC는 여러 xApp의 제어 요청에서 생길 수 있는 충돌을 탐지·회피·해결하기 위한 충돌 완화(Conflict Mitigation) 기능과 절차를 정의한다. 다만 모든 충돌을 자동으로 탐지하거나 해결할 수 있는 것은 아니며, 특히 간접·암묵적 충돌은 탐지와 완화가 어렵다. 실제 효과는 플랫폼이 가진 정보, xApp의 지원, 적용 절차에 따라 다르다.

### 3.6 정책·보강 정보 조작

Non-RT RIC에서 Near-RT RIC로 가는 **정책과 보강 정보**를 바꿔 xApp의 판단을 간접적으로 바꾸는 경우다.

- **경로**: 침해된 rApp이나 Non-RT RIC, 보호되지 않은 A1 구간, 보강 정보를 만드는 외부 데이터의 변조.
- **성립 조건**: Near-RT RIC가 받은 정책의 출처·범위를 검증하지 않거나, xApp이 정책·보강 정보를 검증 없이 따른다.
- **결과**: 정책 범위 안에서 반복되는 잘못된 최적화, 여러 셀에 걸친 영향.

### 3.7 모델 탈취와 데이터 추론

배포된 모델이나 학습 데이터에서 **모델 자체나 가입자 정보를 빼내는** 경우다.

- **경로**: RIC 플랫폼·엣지 사이트에 저장된 모델 파일 탈취, 앱 권한을 이용한 반복 질의, 학습 데이터 저장소 접근.
- **성립 조건**: 모델 파일 접근 통제(Access Control)와 암호화가 약하거나, 앱이 다른 앱의 모델에 질의할 수 있는 구조다. 질의 기반 추출(Query-based Extraction)은 질의 접근과 충분한 질의량이 필요하다.
- **결과**: 사업자·공급자의 모델 자산 유출, 학습 데이터에 포함된 단말 위치·이동 패턴의 추론.
- 일반 원리는 [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md)에 있다.

### 3.8 무선 접속 구간 모델의 경계

단말 쪽에 모델이 있거나 단말과 망이 모델 부분을 나눠 쓰는 구조에서는 **단말이 모델 실행 위치**가 된다.

- **경로**: 단말 쪽 모델의 변조(단말 침해), 모델 전달 경로(Model Transfer/Delivery Path)의 변조, 단말이 보내는 압축 정보·보고의 조작.
- **성립 조건**: 망이 단말 쪽 모델의 출력이나 상태를 그대로 믿고, 성능 감시(Performance Monitoring)와 이전 동작으로 돌아가는 조건이 없다. 단말 침해에는 별도의 조건(기기 보안 우회 등)이 필요하다.
- **결과**: 잘못된 채널 정보에 따른 전송 품질 저하, 빔·위치 결정 오류.
- 단말이 모델 실행 위치가 되는 것은 단말 쪽 또는 양측 모델에 한한다. NR 무선 접속 구간의 AI/ML은 *3GPP TR 38.843* 등의 연구를 거쳐 일부 기능과 절차가 후속 규범 규격에 반영되는 단계로 진행되고 있으며, 모든 연구 항목이 규격화된 것은 아니다. 구체적 보안 메커니즘은 해당 규격을 원문으로 확인한다.

### 3.9 시나리오 예: 다수 단말 보고를 이용한 부하 분산 교란

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant ATK as 공격자
    participant UE as 조작 단말 다수
    participant E2N as E2 Node
    participant RIC as Near-RT RIC xApp
    participant CELL as 대상 셀
    ATK->>UE: 측정 보고 값 조작
    UE->>E2N: 허용된 경로로 보고
    E2N->>RIC: RAN 정보 전달
    RIC->>RIC: 대상 셀을 여유로 판단
    RIC->>E2N: 부하 분산 제어
    E2N->>CELL: 단말 이동 유도
    Note over RIC,CELL: 입력 검증·한계값이 없으면 혼잡 반복
```

텍스트 설명: 공격자가 통제하는 여러 단말이 측정 보고 값을 조작해 정상 경로로 보낸다. E2 Node가 이 정보를 Near-RT RIC로 전달하고, 부하 분산 xApp은 대상 셀이 여유가 있다고 판단해 단말을 그 셀로 옮기는 제어를 내린다. 그 결과 트래픽이 대상 셀로 몰려 혼잡이 악화될 수 있다. 단말 보고와 셀 부하 지표(무선 자원 사용률, 스케줄러 부하, 처리량 등)는 같은 종류의 데이터가 아니며 늘 같은 방향으로 움직이지도 않는다. 이 시나리오가 성립하려면 공격자가 충분한 수의 단말이나 영향력 있는 입력을 통제하고, xApp이 단말 보고에 과도하게 의존하거나 셀 단위 부하 지표와 교차 검증하지 않으며, 잘못된 제어 요청이 E2 Node에 실제로 반영되고, 제어 한계값·영향 범위 제한·사후 KPI 확인·되돌림(Rollback) 절차가 미흡해야 한다. 셀 부하 지표가 별도로 신뢰성 있게 수집되고 제어 로직이 이를 우선하면 영향은 제한될 수 있다. 실제 영향은 xApp의 입력 구성, E2 Node의 측정 방식, 제어 정책, 운영자의 보호 절차에 따라 다르다. 이 시나리오는 O-RAN 규격에 명시된 공격 절차가 아니라, 입력 신뢰 문제를 설명하려고 이 지식베이스가 만든 가상 시나리오다.

## 4. 영향 (Impact)

| 측면 | 구체적 피해 | 주로 관련된 유형 |
|------|----------|--------------|
| 가용성(Availability) | 셀 혼잡, 접속 실패, 핑퐁 핸드오버, 필요한 시점의 셀 비활성화 | 3.1, 3.2, 3.5, 3.6 |
| 무결성 | 망 설정·무선 자원 배분이 공격자가 의도한 방향으로 바뀜, 오염된 모델이 다음 버전으로 이어짐 | 3.1, 3.3, 3.6 |
| 기밀성 | 사업자·공급자의 모델 자산 유출, 앱을 통한 망 운영 정보 노출 | 3.3, 3.4, 3.7 |
| 프라이버시 | 단말 단위 측정·위치 관련 정보의 과다 수집·추론 | 3.4, 3.7 |
| 운영·경제 | 에너지 절감 효과 상실, 불필요한 용량 투입, 장애 대응 비용 | 3.1, 3.5 |

- 영향의 크기는 기능의 조치 수준과 적용 범위(셀 하나 / 지역 / 망 전체)에 따라 크게 다르다. 권고만 내는 모델과 자동 실행 모델은 같은 오염에도 피해가 다르다 → [Telecom AI Fundamentals 3.2 조치 수준](telecom-ai-fundamentals.md#32-조치-수준).

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 통제 | 내용 | 막는 유형 |
|------|------|---------|
| 앱 반입 검증 | 출처·서명 확인, 요구 권한(구독 데이터·제어 범위) 검토, 정적 분석(Static Analysis), 시험망에서의 행위 확인 | 3.3, 3.4 |
| 앱별 최소 권한 | 앱마다 구독할 수 있는 데이터와 내릴 수 있는 제어를 기능에 필요한 범위로 제한, 공용 데이터의 앱별 접근 통제 | 3.4, 3.5 |
| 플랫폼 격리 | 앱 간 실행 격리, 앱과 플랫폼 관리 기능의 분리, 플랫폼 기반(컨테이너·가상화)의 일반 통제 | 3.3, 3.4 |
| 인터페이스 보호 | E2·A1·O1·R1 등 각 인터페이스의 특성에 맞는 인증·인가와 전송 중 기밀성·무결성 보호가 실제로 활성화되고 올바르게 구성되어 있는지 확인. R1 같은 API 기반 인터페이스는 앱·서비스별 인증, 서비스 인가(OAuth:Open Authorization 등), 세분된 접근 권한을 함께 점검 | 3.2, 3.6 |
| 입력 검증 | 값 범위·일관성 검사, 단말 보고와 셀 단위 측정 등 여러 원천의 교차 확인, 단말 하나의 영향 제한 | 3.1, 3.2 |
| 학습 데이터 통제 | 학습 전 이상값 검사, 피드백 데이터의 승인된 일괄 학습, 데이터 계보(Data Lineage) 기록 | 3.1 |
| 출력 한계값 | 제어 값의 안전 범위, 변경 빈도 제한, 영향 범위(셀 수) 제한 | 3.1, 3.2, 3.5, 3.6 |
| 충돌 조정 | 앱이 바꾸는 파라미터의 선언과 플랫폼 수준 조정, 우선순위 규칙 | 3.5 |
| 모델 보호 | 모델 파일 서명·해시·버전, 저장 암호화와 접근 통제, 되돌릴 이전 버전 보관 | 3.3, 3.7 |
| 대체 동작(Fallback) | 앱·모델을 끌 때 기존 알고리즘이나 기본 설정으로 돌아가는 경로 | 전체 |

- 개방형 구조의 보안 고려 사항은 NSA·CISA, *Open RAN Security Considerations*가 정리하고 있다. 권고이며 그 자체로 법적 의무가 아니다.
- 플랫폼 기반의 컨테이너·오케스트레이터 통제는 [Container Security](../../cloud-security/cloud-native/container-security.md), [Kubernetes Security](../../cloud-security/cloud-native/kubernetes-security.md)에 있다.

### 5.2 탐지

아래 신호는 보안 사고(Security Incident)나 모델 이상을 확정하는 증거가 아니라 추가 분석이 필요한 이상 징후다. 정상적인 망 운영 변화와 구분하려면 변경 이력, 트래픽, 망 구성, 장애 정보, 다른 측정 지표와 함께 분석한다.

| 신호 | 의미할 수 있는 것 | 정상일 수 있는 경우 |
|------|--------------|----------------|
| 앱의 데이터 구독 범위 변화 | 권한 남용, 앱 변조 | 승인된 앱 갱신 |
| 앱의 제어 요청 빈도·범위 급변 | 오염된 모델, 악성 앱 | 트래픽 급변, 행사 등 |
| 같은 파라미터의 반복 왕복 변경 | 앱 간 충돌, 조정 실패 | 경계 조건의 정상 진동 |
| 단말 보고와 셀 단위 측정값 사이의 설명되지 않는 불일치 | 단말 보고 조작 | 측정 대상·시점·공간 범위·집계 방식의 차이 |
| 특정 모델 결정과 반복적으로 연관되는 KPI 저하 | 오염·회피·잘못된 모델 | 다른 원인의 장애, 트래픽 변화(시간적 선후만으로 원인 단정 불가) |
| 입력 분포의 급변 | 데이터 조작, 회피 시도 | 계절·이벤트·망 구성 변경 |
| 모델 파일 해시·버전의 미승인 변경 | 모델 변조 | 기록되지 않은 정상 배포(절차 위반) |

- 신호는 단독으로 공격을 뜻하지 않는다. 모델 결정 기록, 앱 행위 기록, 망 KPI를 같은 시간 축에서 함께 봐야 원인을 좁힐 수 있다. 텔레메트리 수집과 상관 분석의 일반 설계는 [AI Telemetry, Detection & Posture](../ai-infrastructure-security/ai-telemetry-detection-posture.md)에 있다.

### 5.3 시험

| 시험 | 방법 | 확인할 것 |
|------|------|---------|
| 앱 반입 시험 | 시험망·격리 환경에서 앱을 실행해 실제 구독·제어 범위를 관찰 | 선언한 권한과 실제 행위의 일치 |
| 입력 조작 시험 | 조작된 측정값·보고를 넣어 모델 결정과 입력 검증 동작을 관찰 | 검증 통과 여부, 출력 한계값 동작 |
| 충돌 시험 | 같은 자원을 다루는 앱을 함께 실행 | 조정 동작, 진동 여부 |
| 중지·대체 시험 | 앱·모델을 끄거나 이전 버전으로 되돌림 | 기본 기능 유지, 전환 시간, 서비스 영향 |
| 모델 변경 시험 | 서명되지 않거나 해시가 다른 모델의 배포 시도 | 배포 차단과 기록 |

- 운영망에서의 적대적 시험(Adversarial Testing)은 서비스 영향이 크므로 시험망·디지털 트윈 같은 분리 환경에서 먼저 하고, 운영망 시험에는 범위·중단 기준을 엄격히 둔다. AI 시험 일반은 [AI Security Testing](../ai-security-assessment/ai-security-testing.md)과 [AI Red Teaming](../ai-security-assessment/ai-red-teaming.md)에 있다.

## 6. 심화 (Advanced)

### 6.1 인터페이스별 점검 관점

| 인터페이스 | 연결 | AI 관점에서 오가는 것 | 점검 관점 |
|----------|------|-------------------|---------|
| E2 | Near-RT RIC ↔ E2 Node | RAN 정보, 제어 | 상호 인증(Mutual Authentication)·무결성 보호 활성화, 앱별 구독·제어 범위 |
| A1 | Non-RT RIC ↔ Near-RT RIC | 정책, 보강 정보, ML 모델 관리 지원 | 정책 출처·범위 검증, 보강 정보의 원천 |
| O1 | SMO ↔ 관리 대상 O-RAN 요소 | 관리·구성, 성능 데이터 | 학습 데이터 원천의 무결성, 설정 변경 권한 |
| R1 | rApp ↔ Non-RT RIC 프레임워크(SMO가 노출하는 서비스 포함) | 데이터·서비스 접근 | rApp별 접근 범위, 서비스 접근 기록 |

- 인터페이스 이름과 기능 구분은 O-RAN Alliance 규격을 따른다. 인터페이스별로 요구되는 보안 프로토콜과 그 판별 기준은 WG11 규격 원문으로 확인하며, 이 표는 점검 관점만 정리한다.

### 6.2 AI 공통 위협과의 대응

| 이 문서의 유형 | AI 공통 위협 | 문서 |
|-------------|-----------|------|
| 3.1 데이터 오염 | 데이터 포이즈닝(Data Poisoning) | [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md) |
| 3.2 입력 조작 | 회피 공격 | [Evasion Attacks](../ml-security/evasion-attacks.md) |
| 3.3 앱·모델 반입 | 공급망(Supply Chain) | [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 3.4 권한 남용 | 과도한 권한 | [Excessive Agency](../llm-security/excessive-agency.md), [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md) |
| 3.7 모델 탈취(Model Theft)·추론 | 모델 추출·추론 공격(Inference Attack) | [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md) |

- MITRE ATLAS 같은 공격 기법 지식 베이스로 시나리오를 구체화할 수 있다. 다만 이 문서의 유형과 ATLAS 기법은 서로 다른 분류 체계이므로 일대일로 대응시키지 않으며, 기법 ID는 현행 ATLAS 페이지에서 확인한 뒤 쓴다.

### 6.3 점검 증거

| 점검 대상 | 증거 |
|---------|------|
| 앱 목록 | 배포된 xApp·rApp 목록, 공급자, 버전, 모델 버전, 반입 승인 기록 |
| 권한 | 앱별 구독 데이터·제어 범위 설정과 실제 행위 기록의 비교 |
| 인터페이스 | 구간별 보호 설정과 인증서 상태(설정 존재가 아니라 실제 활성화) |
| 모델 | 배포 모델의 해시·서명과 승인 기록의 일치 |
| 입력 검증 | 검증 규칙과 차단 기록, 시험 결과 |
| 대체 동작 | 중지·되돌림 시험 기록과 서비스 영향 측정 |

### 6.4 규격 정의와 운영자 확인 사항

| 구분 | 규격이 정의하는 것 | 운영자·구현자가 확인할 것 |
|------|---------------|----------------------|
| RIC 구조 | Non-RT RIC·Near-RT RIC·rApp·xApp, A1·E2·O1·R1의 논리적 역할 | 실제 배치 위치, 구성, 활성화된 기능 |
| 인터페이스 보안 | 인증·인가·전송 보호 요구사항과 프로토콜 | 실제 인증서, 정책, 암호 설정, 적용 상태 |
| 앱 반입 | 앱 식별·인증, 패키지 검증 관련 보안 요구 | 공급자 검증, 시험 절차, 승인 정책 |
| 앱 권한 | API·데이터 접근 통제와 최소 권한 요구 | 앱별 실제 구독 범위와 데이터 격리 |
| 충돌 완화 | 충돌 탐지·회피·해결 기능과 절차 | 플랫폼이 실제로 지원하는지, 어떤 충돌을 탐지하는지 |
| AI/ML 입력 | 보안 요구와 통제 원칙 | 단말 보고 검증, 교차 검증, 이상 탐지(Anomaly Detection) 구현 |
| 장애 대응 | 보안·운영 요구사항과 보호 메커니즘 | 제어 제한, 대체 알고리즘, 되돌림, 운영자 승인 정책 |

### 6.5 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| O-RAN Alliance 규격(구조·인터페이스, Near-RT RIC, AI/ML 작업 흐름, WG11 보안) | RIC·앱·인터페이스 구성과 보안 요구사항 |
| *3GPP TR 37.817* | RAN 지능화(RAN Intelligence) 기능 틀과 사용 사례(연구) |
| *3GPP TR 38.843* | 무선 접속 구간 AI/ML(연구) |
| NSA·CISA, *Open RAN Security Considerations* | 개방형 RAN의 보안 고려 사항(권고) |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 공격 분류 |
| MITRE ATLAS | AI 시스템 공격 기법 |

## 관련 문서

- 상위: [Telecom AI Security](README.md)
- 이전: [Telecom AI Fundamentals](telecom-ai-fundamentals.md)
- 다음: [Network Analytics & Automation Security](network-analytics-automation-security.md)
- 5G 위협: [O-RAN Security](../../5g-security/security-risks/09-oran-security/README.md), [RAN Security](../../5g-security/security-risks/03-ran-security/README.md)
- ML 원리: [Adversarial ML Fundamentals](../ml-security/adversarial-ml-fundamentals.md)
- AI 인프라: [AI Workload Identity & Access](../ai-infrastructure-security/ai-workload-identity-access.md), [AI Incident Response & Recovery](../ai-infrastructure-security/ai-incident-response-recovery.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| O-RAN Alliance 규격 | RIC 구조, 인터페이스, 앱 간 충돌 완화 |
| NSA·CISA, *Open RAN Security Considerations* | 다중 공급자(Multi-vendor)·앱 공급망 고려 사항 |
| *3GPP TR 37.817*, *TR 38.843* | RAN·무선 접속 구간 AI/ML 구조 |
| *NIST AI 100-2 E2025* | 공격 분류 참조 |

- 공격 유형 분류, 성립 조건, 시나리오, 대응·탐지·시험 표는 위 자료와 ML 보안의 일반 원리를 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
