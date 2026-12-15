# 02-02. EAP-AKA' Attack (EAP-AKA' 인증 절차 악용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, IETF=Internet Engineering Task Force, RFC=Request for Comments, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

EAP-AKA' Attack(EAP-AKA' 인증 절차 악용)은 5G의 1차 인증(Primary Authentication) 방식 가운데 하나인 EAP-AKA'(IETF EAP(Extensible Authentication Protocol) 틀 위의 AKA(Authentication and Key Agreement) 인증)를 쓰는 구성에서 **EAP 메시지 처리, 서빙망 이름 결합(Serving Network Name Binding), 인증자(Authenticator)·서버 역할 분담, 비3GPP 접속(Non-3GPP Access) 경로의 약한 곳을 이용해 인증을 방해하거나 잘못된 결과로 이끌려는** 위협이다. EAP-AKA'는 AKA의 암호 기반을 그대로 쓰므로 가입자 비밀키(Subscriber Long-term Key)를 모르면 정상 응답을 만들 수 없다. 이 위협이 현실적인 곳은 **구현의 EAP 상태 처리, 서빙망 이름 확인, 결과 전달 단계, 접속 경로별 구성**이다.

- 이 문서는 02-02를 다룬다. 5G-AKA의 공격 표면은 [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md), 인증 메시지를 그대로 중계하는 공격은 [02-04 Authentication Relay](02-04-Authentication_Relay.md), 인증 요청 폭주는 [02-03 Authentication DoS](02-03-Authentication_DoS.md)에서 다룬다. 두 방식에 공통인 위협(순서 값 동기화(SQN Synchronisation), 가짜 기지국(False Base Station))은 02-01의 서술을 링크한다.
- EAP-AKA'의 구조와 5G-AKA와의 차이는 [5G Authentication 3.4 EAP-AKA'](../../fundamentals/authentication.md#34-eap-aka)와 [3.5 두 방식의 비교](../../fundamentals/authentication.md#35-두-방식의-비교)에 있다. 이 문서는 그 구조가 **어디서 약해지는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 악용이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| EAP 서버(AUSF) | 응답 검증과 성공 결정 | 홈망(Home Network)의 AUSF(Authentication Server Function)가 EAP 서버로서 최종 판단한다 |
| EAP 인증자(SEAF) | EAP 메시지 전달 | 서빙망의 SEAF(Security Anchor Function)가 단말과 AUSF 사이에서 EAP 메시지를 투명하게 전달한다 |
| EAP 피어(단말) | 챌린지 검증과 응답 계산 | 단말이 홈망을 확인하고 응답을 만든다 |
| 서빙망 이름 결합 | CK'·IK'(AKA의 암호키 CK(Cipher Key)·IK(Integrity Key)에서 파생한 키) 파생 입력 | 서빙망 이름이 키 파생(Key Derivation)에 결합되어 다른 망에서 쓰인 키와 구별된다 |
| EAP 결과 전달 | 성공·실패 메시지(EAP-Success / EAP-Failure)와 앵커 키 | AUSF의 결정이 서빙망에 전달되는 단계 |
| 비3GPP 접속 경로 | N3IWF(Non-3GPP Interworking Function)를 거치는 접속 | 비신뢰 비3GPP 접속(Untrusted Non-3GPP Access)에서도 쓰일 수 있다 |

- 핵심 표면은 **EAP 메시지가 오가는 각 단계의 상태 처리와 결합 값의 확인**이다. AKA의 암호 계산 자체보다 그 주변의 처리 논리가 공격 대상이 된다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| EAP 상태 처리 결함 | EAP 서버·피어가 예상하지 않은 순서의 메시지, 반복 메시지, 잘못된 속성을 규격대로 거부하지 않는다 | 구현 결함 | 공격자가 EAP 메시지를 위조·변조해 상대에게 전달할 수 있는 위치 |
| 서빙망 이름 확인 | 단말과 AUSF가 각각 서빙망 이름을 키 파생에 넣고, AUSF는 요청한 서빙망이 그 이름을 쓸 권한이 있는지 확인한다. 이 확인이 약하면 다른 망 이름으로 만든 키가 쓰일 여지가 생긴다 | 표준 요구와 구현 | 서빙망 이름을 사칭할 수 있는 위치와 AUSF의 확인 누락 |
| 인증자의 역할 오해 | SEAF는 EAP 메시지를 전달하는 인증자이며 인증 응답의 암호학적 검증과 최종 성공 판단을 하지 않는다(EAP 패킷 형식이나 NAS 절차 관련 확인까지 하지 않는다는 뜻은 아니다). 서빙망이 EAP 결과를 홈망의 결정 없이 확정하는 구현은 규격을 벗어난다 | 구현 결함(규격 위반) | 서빙망 구현이 AUSF 결정 전에 성공으로 처리 |
| 결과 메시지의 보호 | EAP 성공은 NAS 메시지에 담겨 전달되며, 인증 결과(Authentication Result) 메시지로 오면 NAS 보안 수립 전에 전달될 수 있고 보안 모드 명령(Security Mode Command)에 담기면 무결성 보호를 받는다. 인증 실패는 EAP 실패의 무보호 전달로 일반화하지 않고 NAS 인증 절차의 인증 거부(Authentication Reject) 등과 구분한다. 보호 전에 오는 결과 메시지를 단말이 어떻게 처리하는지가 영향을 정한다 | 표준 구조와 구현 | 공격자가 결과 메시지를 위조해 단말에 전달 |
| 방식 협상·속성 처리 | EAP-AKA'는 키 파생 함수(KDF:Key Derivation Function) 선택 속성을 쓴다. 서버가 선호 순서로 하나 이상을 제시하면 피어는 첫 번째를 쓸 수 있으면 그대로 쓰고, 아니면 대체 함수 하나를 응답에 담으며, 쓸 수 있는 함수가 없으면 인증을 실패시킨다. 이 속성은 메시지 무결성 검증(AT_MAC) 대상이라 임의 변조는 검출된다. 처리 규칙(중복·미지원 값 처리 포함)을 지키지 않는 구현에서 문제가 생긴다 | 구현 결함 | 협상 메시지를 변조할 수 있는 위치와 구현 결함 |
| 비3GPP 접속 경로 | N3IWF를 거치는 접속에서는 단말과 N3IWF 사이에 IKEv2(Internet Key Exchange version 2) 기반 IPsec 보안 연결(Security Association)을 맺고, 그 인증 절차 안에서 EAP-5G로 NAS 메시지를 전달한다. EAP-5G는 NAS 메시지 전달 수단이며 가입자 1차 인증은 NAS 인증 절차의 5G-AKA 또는 EAP-AKA'가 수행한다. 구간별 보호 구성과 N3IWF 구현이 약하면 인증 전 구간이 넓어진다 | 사업자 구성과 구현 | 비신뢰 비3GPP 접속 경로의 사용 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 대부분은 구현이 EAP·AKA 규칙을 지키지 않을 때 생기며, 가입자 비밀키를 모르는 공격자가 올바른 응답을 계산할 수 있다는 뜻이 아니다.
- 5G-AKA와 EAP-AKA' 가운데 무엇을 쓸지는 홈망이 정한다. 어느 쪽이 더 안전한가보다 선택한 방식의 구현이 규칙을 지키는가가 실무 질문이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. EAP 메시지 혼란 | 단말과 망 사이에 메시지를 넣을 수 있는 위치(가짜 기지국 등) | EAP 피어나 서버가 예상 밖의 메시지·속성을 규격대로 거부하지 않음 | 인증 실패 유도, 재시도 지연. 정상 응답을 위조할 수는 없다 |
| B. 서빙망 이름 사칭 | 다른 서빙망처럼 인증을 요청할 수 있는 위치(침해된 서빙망 기능 등) | AUSF가 요청한 서빙망의 이름 사용 권한을 확인하지 않음 | 다른 서빙망 이름으로 결합된 키를 얻으려는 시도. 확인이 동작하면 거부된다 |
| C. 서빙망 단독 확정 | 서빙망 쪽 구현 결함 | SEAF가 AUSF의 결정 전에 성공으로 처리하거나 앵커 키 없이 진행 | 홈망 통제(Increased Home Control)를 벗어난 접속 진행. 앵커 키가 없으면 이후 보안 수립이 성립하지 않는다 |
| D. 결과 메시지 위조 | 단말에 하향 메시지를 보낼 수 있는 위치 | 단말이 위조된 실패 메시지를 처리 규칙에 따라 받아들임 | 인증 실패로 인한 서비스 방해 |
| E. 비3GPP 경로 이용 | 비신뢰 비3GPP 접속 경로에 접근 | N3IWF 구성이나 구현이 약함 | 인증 전 구간에서의 방해·자원 소모 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말 (EAP 피어)
    participant S as SEAF (EAP 인증자)
    participant H as AUSF (EAP 서버)
    S->>H: 인증 요청 (서빙망 이름)
    Note over H: 서빙망 이름 사용 권한 확인
    H-->>S: EAP 요청 (챌린지)
    S-->>U: EAP 요청 전달
    U->>S: EAP 응답
    S->>H: EAP 응답 전달
    Note over H: 응답 검증, 성공 결정
    H-->>S: EAP 성공 + 앵커 키
    S-->>U: EAP 성공 전달
```

텍스트 설명: 서빙망의 SEAF가 서빙망 이름을 담아 인증을 요청하면 홈망 AUSF가 그 이름의 사용 권한을 확인하고 챌린지를 담은 EAP 요청을 보낸다. SEAF는 EAP 메시지를 단말과 AUSF 사이에서 전달만 하고, 응답의 검증과 성공 결정은 AUSF가 한다. 성공하면 AUSF가 앵커 키와 함께 결과를 서빙망에 보낸다. 공격은 이 흐름의 각 단계에서 상태 처리·권한 확인·결과 처리가 규칙을 벗어날 때 성립한다. 이 그림은 설명용 모델이며 실제 메시지 구성은 *3GPP TS 33.501*과 IETF *RFC 9048*을 따른다.

- 모든 시나리오는 공격자가 **단말과 망 사이에 메시지를 넣을 수 있는 위치이거나, 서빙망 기능을 침해한 위치**에 있다는 것을 전제로 한다.
- 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 인증 실패·지연으로 등록이 막힐 수 있다 | 메시지 삽입 위치가 있고 상태 처리나 결과 처리가 약한 경우에 한한다 |
| 인증 무결성(Integrity) | 홈망 통제를 벗어나 접속이 진행될 수 있다 | 서빙망 구현이 AUSF 결정 전에 확정하는 결함이 있는 경우 |
| 키 결합 | 다른 서빙망 이름으로 결합된 키가 쓰일 여지가 생긴다 | AUSF의 서빙망 이름 권한 확인이 누락된 경우 |
| 가입자 비밀 | 가입자 비밀키와 정상 응답은 이 위협으로 드러나지 않는다 | AKA의 암호 기반이 유지되는 한 |

- 영향의 크기는 **어느 단계의 처리가 규칙을 벗어났는가**에 달려 있다. 정상 구현에서는 대부분 서비스 방해 수준에 머문다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| EAP 상태·속성 처리의 규격 준수(예상 밖 메시지·속성 거부) | 표준 요구(IETF·3GPP)와 구현 | 시나리오 A를 줄인다. 피어·서버 구현을 시험해야 한다 |
| AUSF의 서빙망 이름 사용 권한 확인 | 표준의 규범 요구 | 시나리오 B를 줄인다 |
| 서빙망은 AUSF 결정과 앵커 키 수신 뒤에만 성공 처리 | 표준의 규범 요구 | 시나리오 C를 막는다 |
| 결과 메시지의 처리 규칙 준수 | 표준 요구와 구현 | 시나리오 D의 영향을 줄인다. 보호 전 구간의 위조 자체는 남는다 |
| 비3GPP 경로의 구간 보호와 N3IWF 강화 | 사업자 운영 | 시나리오 E를 줄인다 |
| 인증 결과의 홈망 저장과 분석 활용 | 표준이 정한 통지와 사업자 정책 | AUSF가 인증 성공·실패 결과를 UDM에 통지하고 UDM이 저장해 후속 절차에 활용한다(규격 기능). 사업자는 이를 별도 분석 시스템과 연계해 반복 실패·이상 패턴·사기 탐지(Fraud Detection)에 쓸 수 있으나, 사기 탐지 자체는 규격의 필수 기능이 아니다 |

### 6.2 탐지

- AUSF에서 EAP 처리 오류, 서빙망 이름 권한 확인 실패, 반복되는 인증 실패를 기록하고 본다.
- 특정 서빙망이나 접속 경로에서 실패가 몰리는지 본다.

### 6.3 점검

- EAP 피어·서버가 예상 밖 메시지와 속성을 거부하는지, AUSF가 서빙망 이름 권한을 확인하는지, 서빙망이 AUSF 결정 전에 성공 처리하지 않는지를 시험한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 정한 역할(인증자는 전달, 서버는 판단)**과 **구현의 처리**를 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | EAP-AKA' 사용, 서빙망 이름 결합, 홈망 통제 |
| 3GPP | *3GPP TS 29.509* | AUSF 인증 서비스(AUSF UE Authentication Service) |
| IETF | *RFC 9048*, *RFC 3748* | EAP-AKA', EAP 틀(EAP Framework) |
| 미국 | NIST CSWP 36 | 5G 보안 기능 개요 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) | 인증 통제 해설 |
| 논문 | P1 | 5G SA 공격 조사(인증 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Authentication](../../fundamentals/authentication.md) — EAP-AKA'의 구조와 비교
- [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md) — 두 방식에 공통인 위협
- [02-03 Authentication DoS](02-03-Authentication_DoS.md) — 인증 요청 폭주
- [02-04 Authentication Relay](02-04-Authentication_Relay.md) — 인증 중계
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 29.509*. IETF, *RFC 9048*, *RFC 3748*.
- NIST CSWP 36, ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
