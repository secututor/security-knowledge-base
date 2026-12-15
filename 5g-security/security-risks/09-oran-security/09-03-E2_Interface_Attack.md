# 09-03. E2 Interface Attack (E2·A1 인터페이스 공격)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, O-RAN=Open RAN, WG=Working Group, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

E2 Interface Attack(E2 인터페이스 공격)은 개방형 RAN(O-RAN:Open RAN)의 준실시간 RAN 지능형 제어기(Near-RT RIC:Near-Real-Time RAN Intelligent Controller)와 RAN 노드 사이의 **E2 인터페이스, 그리고 비실시간 RIC(Non-RT RIC)와 준실시간 RIC 사이의 A1 인터페이스에서 메시지를 가로채거나 바꾸거나 위조하거나 쏟아 넣어, RAN 제어와 그 판단 근거를 흔드는** 위협이다. E2는 RAN 노드의 측정을 RIC로 올리고 RIC의 제어 요청(RIC Control Request)을 RAN 노드로 내리며, A1은 상위 제어기의 정책과 보강 정보(Enrichment Information)를 RIC로 전달한다. 두 인터페이스가 RIC의 **입력과 출력**이다.

- 이 문서는 09-03 E2 Interface Attack과 함께 09-04 A1 Interface Attack을 다룬다. 두 이슈는 **RIC로 들어가고 나오는 개방 인터페이스의 보호와 끝점 확인**이라는 점이 같다. 인터페이스마다 규격이 정한 보호 수단과 요구 수준은 다르다.
- RIC 플랫폼·xApp 자체의 침해는 [09-01 Near-RT RIC Compromise](09-01-Near-RT_RIC_Compromise.md), 제어에 쓰이는 모델의 오염은 [09-05 AI/ML Model Poisoning](09-05-AI_ML_Model_Poisoning.md), 3GPP가 정의한 기지국 내부·기지국 사이 인터페이스(F1·E1·Xn·NG)의 공격은 [04. gNB Interfaces](../04-gnb-interfaces/README.md), O-RAN 관리 인터페이스(O1·O2)와 관리 계층은 [08-08 Orchestrator Compromise](../08-nfv-cloud/08-08-Orchestrator_Compromise.md)에서 다룬다.
- O-RAN의 구조는 [Slicing, Virtualization & O-RAN Security 3.6 O-RAN 구조](../../fundamentals/slicing-virtualization-oran-security.md#36-o-ran-구조)에 있다. E2·A1은 3GPP가 아니라 O-RAN Alliance가 규격화하며, 보안 요구는 O-RAN 보안 규격에서 확인한다.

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
| E2 연결 수립 | RIC와 E2 노드(O-CU:O-RAN Central Unit의 제어·사용자 평면 부분인 O-CU-CP·O-CU-UP, O-DU(O-RAN Distributed Unit) 등) 사이의 연결과 기능 교환 | 연결 수립(E2 Setup) 때 E2 노드가 지원하는 RAN 기능 목록(RAN Function List)을 알리고, RIC는 이를 바탕으로 지원 서비스 모델(E2 Service Model)과 기능을 확인한다 |
| E2 측정·보고 | 구독에 따라 E2 노드가 보내는 측정·상태 보고 | 보고 범위는 서비스 모델(E2SM)이 정의한 측정 항목, E2 노드의 지원 기능, 구독의 이벤트 조건·동작 정의(Event Trigger Definition·Action Definition)에 따른다. 성능 측정 서비스 모델(E2SM-KPM)은 셀 단위뿐 아니라 단말별 측정 보고도 지원할 수 있으나, 실제 제공 여부와 범위는 지원 모델과 구독 설정에 따른다 |
| E2 제어 요청 | RIC가 E2 노드에 보내는 제어 요청 | 허용되는 제어는 서비스 모델과 E2 노드 구현이 정한다 |
| A1 정책 | Non-RT RIC가 Near-RT RIC에 주는 정책(A1-P) | 목표·조건·적용 대상·자원 관련 지침을 담은 선언적 정책(Declarative Policy)이며, E2 노드에 직접 가는 제어 명령이 아니다. Near-RT RIC가 자체 기능과 xApp으로 정책을 해석하고 필요하면 E2로 구체적 제어 요청을 보내므로, 정책은 간접적으로 실제 무선 동작에 영향을 준다. 해석 방식은 구현마다 다르다 |
| A1 보강 정보 | Non-RT RIC가 제공하는 외부·분석 정보(A1-EI) | xApp의 판단 입력이 된다 |
| A1 모델 관리 | 학습 모델 관리 정보의 전달(A1-M) | 모델 오염과 연결된다 → [09-05](README.md) |
| 인터페이스 끝점 | RIC, E2 노드, Non-RT RIC의 인터페이스 처리 기능 | 메시지 해석과 상태 관리를 맡는다 |

- 핵심 표면은 **RIC가 받는 정보가 진짜인가, RIC가 보내는 제어가 정당한 상대에게만 가는가**다. E2·A1 메시지가 조작되면 xApp은 정상적으로 동작해도 틀린 판단을 내린다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 전송 보호 미적용 | O-RAN 보안 규격은 E2에 기밀성(Confidentiality)·무결성(Integrity)·재전송 방지(Anti-replay Protection)·데이터 출처 인증(Data Origin Authentication)을 요구하고 IPsec 기반 보호를 정의한다. A1에는 TLS(Transport Layer Security) 기반 기밀성·무결성, 상호 TLS(Mutual TLS) 기반 상호 인증(Mutual Authentication, 연결 상대 확인), OAuth 2.0 기반 API 인가(Authorization, 특정 API 사용 권한 확인)를 정의한다. 규격의 지원 요구와 실제 배포의 보안 프로파일·적용은 다르며, 적용하지 않은 구성에서는 경로상의 관찰·변조·삽입이 가능하다 | 규격 요구와 사업자 구성 | 인터페이스 전송 경로 도달, 보호 미적용 |
| 끝점 인증의 약함 | 연결 상대를 인증서 등으로 확인하지 않거나 확인 범위가 넓으면, 거짓 RIC나 거짓 E2 노드가 연결을 맺을 수 있다 | 사업자 설정 | 인터페이스 도달, 상대 확인 미흡 |
| 정상 끝점의 거짓 보고 | 보호가 적용되어도 침해된 E2 노드나 Non-RT RIC는 정상 자격으로 틀린 측정·정책·보강 정보를 보낼 수 있다 | 구조적 특성 | 끝점 침해 |
| 구독·보고 폭주(Subscription/Report Flooding) | 대량 구독 요청이나 대량 보고로 RIC·E2 노드의 처리 자원이 고갈된다 | 구현·사업자 설정 | 인터페이스에서 요청·보고를 보낼 수 있는 위치, 빈도 제한(Rate Limiting) 없음 |
| 제어 요청의 허용 범위 | E2AP(E2 Application Protocol)는 연결 수립·구독·보고·제어 같은 절차와 메시지, 오류 처리를 정하고, 각 RAN 기능의 제어 파라미터와 서비스 범위는 해당 서비스 모델(E2SM)이 정한다. 실제 적용 가능 범위, 무선 자원 보호, 운영상 허용 조건은 서비스 모델 정의 안에서 E2 노드 구현과 사업자 정책이 정한다 | 구현 | 제어 요청을 보낼 수 있는 위치 |
| A1 입력의 검증 | Near-RT RIC가 받은 정책·보강 정보의 값 범위와 출처를 검증하지 않으면, 부당한 입력이 xApp의 판단으로 이어진다 | 구현·사업자 설정 | A1 요청을 보낼 수 있는 위치나 Non-RT RIC 침해 |
| 메시지 해석 결함 | 인터페이스 메시지(E2AP의 부호화 메시지(ASN.1-encoded Message), A1의 API 본문)를 해석하다 끝점이 잘못 동작하거나 멈춘다 | 구현 결함 | 해당 결함과 메시지를 보낼 수 있는 위치 |
| 측정 정보의 노출 | E2 보고에 단말 관련 정보가 포함되면, 보호와 접근 통제(Access Control)가 약할 때 그 정보가 새어 나간다 | 구현·사업자 설정 | 경로 관찰이나 RIC 쪽 접근 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 인터페이스별 보안 요구는 O-RAN 보안 규격 원문으로 확인하며, 요구가 있는 부분과 사업자 구성에 맡겨진 부분을 구분해 읽는다.
- 전송 보호는 **경로 위의 공격(On-path Attack)**(도청·변조·출처 위조(Source Spoofing)·재전송)을 막지만 **정상 인증을 통과한 침해된 끝점의 거짓 내용**은 막지 못한다. 전송 계층 인증은 상대 시스템의 신원(Identity)을 확인할 뿐 그 시스템이 보내는 데이터의 사실성이나 업무상 정당성을 보장하지 않으므로, 측정값 타당성 검증, 정책 승인, 비정상 동작 탐지가 따로 필요하다.

**4G와의 차이.** 4G LTE에도 자동 최적화(SON:Self-Organizing Network)가 있었고, 제어 로직의 위치에 따라 관리 시스템에서 실행되는 중앙형(Centralized SON), 망 기능(NF:Network Function) 계층에서 실행되는 분산형(Distributed SON), 둘을 함께 쓰는 혼합형(Hybrid SON)으로 나뉘며 제조사 관리 시스템과 기지국 기능으로 구현되기도 했다. O-RAN은 이 자동 최적화 개념을 RAN 노드 밖의 RIC와 개방 인터페이스(A1·E2)로 확장해, **RAN 제어 입출력이 지나는 새 인터페이스**를 만들었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 경로상 E2 메시지 변조·삽입 | E2 전송 경로 도달 | 전송 보호가 적용되지 않음 | 측정 보고 조작, 제어 요청 삽입·변경 |
| B. 거짓 RIC 연결 | E2 노드에 연결을 맺을 수 있는 위치 | E2 노드가 RIC를 인증하지 않음 | E2 노드에 대한 제어 요청, 측정 수집 |
| C. 거짓·침해 E2 노드의 거짓 보고 | 거짓 E2 노드 운영 또는 E2 노드 침해 | 보호가 있어도 내용 검증이 없음 | xApp의 판단 왜곡, 다른 셀 제어 결정에 영향 |
| D. 구독·보고 폭주 | 인터페이스에서 요청·보고를 보낼 수 있는 위치 | 빈도 제한·자원 한도가 없음 | RIC·E2 노드 처리 지연 |
| E. A1 정책·보강 정보 조작 | A1 경로 도달 또는 Non-RT RIC·rApp 침해 | A1 보호나 입력 검증(Input Validation)이 약함 | 부당한 최적화 목표, 오염된 판단 입력 → [09-05](README.md) |
| F. 측정 정보 수집 | 경로 관찰이나 RIC 쪽 접근 | 보호·접근 통제가 약하고 보고에 단말 관련 정보가 포함 | 셀·단말 관련 정보 노출 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    NR["Non-RT RIC<br>(SMO 안)"]
    RIC["Near-RT RIC<br>xApp"]
    E2N["E2 노드<br>(O-CU·O-DU)"]
    X1["경로상 공격자<br>(보호 미적용 시)"]
    X2["침해된 끝점<br>(보호 적용과 무관)"]
    NR -->|"A1 정책·보강 정보"| RIC
    RIC -->|"E2 제어 요청"| E2N
    E2N -->|"E2 측정 보고"| RIC
    X1 -.-> RIC
    X2 -.-> RIC
```

텍스트 설명: Non-RT RIC는 A1로 정책과 보강 정보를 Near-RT RIC에 보내고, Near-RT RIC는 E2로 E2 노드에 제어 요청을 보내며 E2 노드는 E2로 측정을 보고한다. 경로상 공격자(On-path Attacker)는 전송 보호가 적용되지 않은 경우에만 이 메시지를 보거나 바꿀 수 있다. 반면 침해된 끝점(E2 노드나 Non-RT RIC)은 보호 적용 여부와 관계없이 정상 자격으로 틀린 내용을 보낼 수 있어, RIC 쪽의 내용 검증이 따로 필요하다. 이 그림은 설명용 모델이며 실제 배치와 보호 구성은 사업자 구성에 따라 다르다.

- 시나리오 A·F(경로 관찰)는 **보호되지 않은 전송 경로 도달**을, B는 **연결을 맺을 수 있는 위치와 약한 상대 확인**을, C·E는 **끝점 침해나 거짓 끝점**을, D는 **요청·보고를 보낼 수 있는 위치**를 전제로 한다.
- 이 문서는 인터페이스 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 무결성(Integrity) | RAN 최적화 판단과 제어의 왜곡 | 측정·정책·제어 메시지가 조작되고 내용 검증이 없는 경우 |
| 가용성(Availability) | RIC 의존 기능의 지연·중단, 부적절한 제어에 따른 셀 성능 저하 | 폭주나 부당한 제어가 받아들여진 경우. 영향 범위는 서비스 모델과 RAN 구현이 허용하는 제어에 한한다 |
| 기밀성(Confidentiality) | 셀·단말 관련 측정 정보 노출 | 보고에 그 정보가 포함되고 보호·접근 통제가 약한 경우 |
| 프라이버시(Privacy) | 단말 위치·이동 패턴 추정 | 단말 단위 측정이 노출된 경우 |

- 영향의 크기는 **보호 적용 여부, 끝점 확인, RIC 쪽 내용 검증, E2 노드의 제어 허용 범위**에 달려 있다. RIC는 RAN 제어 계층이므로 영향은 무선 접속 동작과 관측 정보에 먼저 나타나며, 코어 장악으로 확대해 쓰지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| E2 전송 보호(IPsec)의 실제 적용 | O-RAN 보안 규격의 요구, 적용은 사업자 구성 | 시나리오 A·F(경로 관찰)를 줄인다. 침해된 끝점은 막지 못한다 |
| A1의 TLS 보호, 상호 TLS 인증, OAuth 2.0 API 인가 | O-RAN 보안 규격의 요구, 적용은 사업자 구성 | 시나리오 E의 경로 공격과 인가되지 않은 요청을 줄인다 |
| 연결 상대의 인증서 기반 확인과 허용 목록(Allowlist) | 사업자 설정 | 시나리오 B와 거짓 E2 노드를 줄인다 |
| RIC 쪽 측정·정책·보강 정보의 범위·일관성 검증 | 구현·사업자 설정 | 시나리오 C·E의 내용 조작 영향을 줄인다. 그럴듯한 범위 안의 거짓 값은 남는다 |
| 구독·보고·요청의 빈도 제한과 자원 한도 | 구현·사업자 설정 | 시나리오 D를 줄인다 |
| E2 노드의 제어 요청 처리·오류 검증과 허용 범위 제한 | 규격이 정한 절차·오류 처리(E2AP)와 서비스 범위(E2SM), 허용 조건은 구현·정책 | 부당한 제어의 영향을 줄인다. 제한이 지나치면 정상 제어도 막는다 |
| 인터페이스 해석기의 견고성 시험(Robustness Testing) | 구현과 O-RAN 보안 시험 규격(O-RAN Security Test Specifications) | 메시지 해석 결함을 줄인다 |
| 단말 관련 보고의 최소화와 RIC 쪽 접근 통제 | 사업자 설정 | 시나리오 F를 줄인다 |

### 6.2 탐지

- E2 연결 수립·해제, 새로 나타난 E2 노드나 RIC, 인증 실패를 기록하고 본다.
- 셀별 측정 보고가 이웃 셀·과거 패턴과 맞지 않는지, 제어 이후 성능 지표(KPI:Key Performance Indicator)가 급변하는지 본다.
- 구독·보고·A1 요청의 양과 출처를 감시하고, A1 정책 변경을 승인 기록과 대조한다.

### 6.3 점검

- E2·A1별 실제 전송 보호와 상대 확인, 허용 목록, RIC 쪽 입력 검증, 빈도 제한, E2 노드의 제어 허용 범위, 단말 관련 보고 범위를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **O-RAN 규격이 요구하는 것(보호 수단 지원·인증)**과 **사업자 구성·구현이 정하는 것(적용, 내용 검증, 허용 범위)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| O-RAN | O-RAN Alliance WG3 규격 | E2 인터페이스(E2AP·서비스 모델) |
| O-RAN | O-RAN Alliance WG2 규격 | A1 인터페이스 |
| O-RAN | O-RAN Alliance WG11 규격 | E2·A1 보안 요구·위협 분석·시험 |
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처 |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 개방형 RAN 위협 정리 |
| 논문 | P8 | O-RAN 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — O-RAN 구조와 보안 질문
- [09-01 Near-RT RIC Compromise](09-01-Near-RT_RIC_Compromise.md) — RIC·xApp 침해
- [04. gNB Interfaces](../04-gnb-interfaces/README.md) — 3GPP 기지국 인터페이스
- [Telecom AI Security](../../../ai-security/telecom-ai-security/README.md) — RAN 지능화의 모델·데이터 보안
- [09-05 AI/ML Model Poisoning](09-05-AI_ML_Model_Poisoning.md) — RAN 제어 모델 오염
- [Security Risks 09. O-RAN](README.md)

## 출처

- O-RAN Alliance WG2·WG3·WG11 규격, 3GPP *TS 38.401*.
- NIST CSWP 36E, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
