# 5G Authentication (5G 인증)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, IETF=Internet Engineering Task Force, RFC=Request for Comments

## 1. 개요 (What)

5G 인증은 **단말과 망이 서로 상대가 진짜인지 확인하고, 이후 통신을 보호할 키의 출발점을 함께 만드는 절차**다. 단말이 망에 접속할 때 가장 먼저 수행하는 보안 절차이며, 이후의 NAS·무선 구간 보호는 이 인증의 결과로 만들어진 키 위에서 성립한다. 이 절차를 1차 인증(Primary Authentication)이라 부른다. *3GPP TS 33.501*이 정의한다. 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)*이다.

출입 심사에 비유하면 이렇다. 가입자 카드(USIM)와 홈망(Home Network)은 서로 같은 비밀 값을 갖고 있다. 서빙망(Serving Network, 현재 단말을 받는 망)은 그 비밀을 모르는 중간 심사관이다. 홈망이 질문(챌린지, Challenge)을 내고, 단말이 비밀을 이용해 답하고, 단말도 질문이 진짜 홈망에서 왔는지 확인한다. 서빙망은 이 과정을 중계하며 결과를 확인하지만, 최종 판단은 홈망이 한다.

| 질문 | 이 문서에서 |
|------|-----------|
| 5G 인증은 무엇을 확인하는가? | [2.1 인증이 푸는 문제](#21-인증이-푸는-문제) |
| 누가 어떤 역할을 하는가? | [2.2 참여자와 역할](#22-참여자와-역할) |
| 5G-AKA는 어떻게 진행되는가? | [2.3 5G-AKA의 흐름](#23-5g-aka의-흐름), [3.1 챌린지와 단말 쪽 검증](#31-챌린지와-단말-쪽-검증) |
| 서빙망 이름(Serving Network Name)은 왜 응답에 들어가는가? | [3.2 서빙망 이름 결합](#32-서빙망-이름-결합) |
| 서빙망은 왜 홈망 확인과 별도로 응답을 확인하는가? | [3.3 두 단계 응답 확인과 홈망 통제(Home Network Control)](#33-두-단계-응답-확인과-홈망-통제) |
| EAP-AKA'는 5G-AKA와 무엇이 다른가? | [3.4 EAP-AKA'](#34-eap-aka), [3.5 두 방식의 비교](#35-두-방식의-비교) |
| 어떤 방식을 언제 쓰는가? | [3.6 방식 선택과 시작 시점](#36-방식-선택과-시작-시점) |
| 순서 값(Sequence Number)이 어긋나면? | [3.7 순서 값 동기화 실패(Synchronization Failure)](#37-순서-값-동기화-실패) |
| 2차 인증(Secondary Authentication)은 무엇인가? | [3.8 2차 인증 개요](#38-2차-인증-개요) |
| 그래도 남는 약점은? | [3.9 남는 한계](#39-남는-한계) |

- 이 문서는 인증 절차의 구조를 다룬다. 가입자 식별자(SUCI)는 인증의 입력이므로 [Subscriber Identity & Privacy](subscriber-identity-privacy.md)에서, 인증 뒤에 만들어지는 키의 파생은 [5G Key Hierarchy](key-hierarchy.md)에서, 인증 절차를 대상으로 한 공격은 [02. Authentication & NAS](../security-risks/02-auth-nas/README.md)에서 다룬다.
- 인증·신원의 일반 개념은 [PKI & Identity](../../security-fundamentals/pki-identity/README.md), 메시지 인증 코드(Message Authentication Code)와 해시는 [Hashing & MAC](../../security-fundamentals/cryptography/hashing-mac.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 인증이 푸는 문제

무선 구간에서는 누구나 신호를 보내고 들을 수 있다. 그래서 "이 단말이 정말 가입자인가"와 "이 망이 정말 내 가입 정보를 가진 망의 승인을 받았는가"를 모두 확인해야 한다. 5G 인증이 다루는 것은 다음과 같다.

- **단말 인증**: 망이 단말(USIM)이 가입자 비밀(Long-term Subscriber Key)을 알고 있음을 확인한다.
- **망 인증**: 단말이 챌린지가 가입자 비밀을 아는 홈망에서 만들어진 것임을 확인한다. 이로써 상호 인증(Mutual Authentication)이 이뤄진다.
- **서빙망 결합(Serving Network Binding)**: 인증 결과가 특정 서빙망에 묶이도록 한다. 다른 서빙망에서 만든 인증 응답이 이 서빙망에서 통하지 않게 하려는 장치다.
- **키 합의(Key Agreement)**: 인증이 성공하면 단말과 망이 같은 키를 갖게 되고, 이 키에서 NAS와 무선 구간 보호 키가 파생된다.

- 이 인증은 **가입자 비밀 `K`를 공유한다는 점**을 기반으로 한다. `K`는 USIM과 홈망의 가입자 저장소에만 있고, 서빙망과 무선 구간에는 나오지 않는다.
- 인증은 단말이 "누구인지"를 확인하는 절차이며, 단말이 무엇을 해도 되는지(인가(Authorization))는 이후 별도 절차의 문제다.

### 2.2 참여자와 역할

| 참여자 | 위치 | 인증에서 하는 일 |
|--------|------|------------------|
| USIM | 단말 | 가입자 비밀 `K`를 보관하고 챌린지 검증과 응답 계산을 한다 |
| ME(Mobile Equipment) | 단말 | USIM과 망 사이를 중계하고, 인증 결과로 얻은 키를 이어 쓴다 |
| AMF·SEAF | 서빙망 | 인증을 시작하고, 챌린지를 단말에 전달하며, 단말의 응답을 1차로 확인한다 |
| AUSF | 홈망 | 홈망 쪽에서 인증을 수행하고 최종 결과를 판단해 서빙망에 알린다 |
| UDM·ARPF | 홈망 | `K`를 저장하고, 인증 방식을 정하고, 챌린지와 기대 응답(Expected Response)이 들어 있는 인증 벡터(Authentication Vector)를 만든다 |

- 이 기능들의 배치는 [5G Security Architecture 5.2 인증 관련 기능의 분담](5g-security-architecture.md#52-인증-관련-기능의-분담)에 있다.
- 서빙망은 `K`를 알지 못한다. 서빙망이 아는 것은 챌린지, 기대 응답에서 파생한 검증 값, 인증 성공 시 받는 앵커 키(Anchor Key)다.

### 2.3 5G-AKA의 흐름

5G-AKA(5G Authentication and Key Agreement)는 3GPP가 정의한 기본 인증 방식이다. 4G의 EPS-AKA를 바탕으로 서빙망 이름 결합, 홈망의 결과 확인, 앵커 키를 포함한 확장 키 계층(Key Hierarchy)을 더했다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말 UE
    participant S as AMF·SEAF
    participant A as AUSF
    participant D as UDM·ARPF
    U->>S: 등록 요청 (SUCI)
    S->>A: 인증 요청 (SUCI, 서빙망 이름)
    A->>D: 인증 정보 요청
    Note over D: SUCI에서 SUPI 복원, 인증 방식 결정, 인증 벡터 생성
    D-->>A: 인증 벡터
    A-->>S: 챌린지 (RAND, AUTN) + 서빙망 검증 값
    S-->>U: 인증 요청 (RAND, AUTN)
    Note over U: AUTN 검증으로 홈망 확인, 응답 RES* 계산
    U-->>S: 인증 응답 (RES*)
    Note over S: 서빙망 검증 값과 비교
    S->>A: RES* 전달
    Note over A: 기대 응답과 비교 (홈망 확인)
    A-->>S: 인증 성공 + SUPI + 앵커 키
```

텍스트 설명: 단말이 SUCI로 등록을 요청하면 서빙망이 홈망 AUSF로 전달한다. UDM이 SUPI를 복원하고 인증 벡터를 만들면, AUSF가 챌린지와 서빙망용 검증 값만 서빙망에 보낸다. 단말은 챌린지로 홈망을 확인한 뒤 응답을 계산해 보낸다. 서빙망이 1차로 응답을 확인한 뒤 AUSF에 전달하고, AUSF가 홈망 기준으로 최종 확인해 성공 결과, SUPI, 앵커 키를 서빙망에 돌려준다. 이 그림은 설명용 모델이며 실제 메시지 구성은 *3GPP TS 33.501*의 절차에 따른다.

## 3. 상세 (Details)

### 3.1 챌린지와 단말 쪽 검증

챌린지-응답(Challenge-Response) 방식은 비밀을 직접 보내지 않고, 비밀을 알아야만 만들 수 있는 값을 주고받는다. 5G-AKA에서 오가는 값은 다음과 같다.

| 값 | 만드는 쪽 | 의미 |
|----|-----------|------|
| RAND | 홈망 | 매 인증마다 새로 만드는 난수(Random Number) 챌린지 |
| AUTN | 홈망 | 홈망이 진짜임을 단말이 확인하는 값. 은폐된 순서 값(SQN⊕AK), 인증 관리 필드(AMF), 메시지 인증 값(MAC-A)으로 구성된다 |
| RES* | 단말 | USIM이 RAND와 `K`로 계산한 RES를 바탕으로, ME가 CK‖IK, 서빙망 이름, RAND, RES를 입력해 계산한 응답 |
| 기대 응답(XRES*) | 홈망 | 홈망(UDM·ARPF)이 XRES를 바탕으로 서빙망 이름을 결합해 계산한 정답. AUSF가 임시로 보관하며 단말의 RES*와 비교한다. 서빙망에는 원본이 전달되지 않는다 |
| K_AUSF | 5G-AKA는 홈망(ARPF)과 단말(ME), EAP-AKA'는 AUSF와 단말(ME)이 각각 파생 | 홈망과 단말 사이의 중간 키(Intermediate Key). AUSF가 홈망 정책에 따라 저장할 수 있다 |
| K_SEAF(앵커 키) | AUSF와 단말(ME) | 서빙망에 바인딩된 앵커 키. 인증 성공 뒤 AUSF가 SEAF에 전달하며 이후 키 계층의 출발점이다 |

- 단말(USIM)은 RAND와 `K`로 AK(Anonymity Key)를 계산해 AUTN의 SQN⊕AK에서 순서 값(SQN:Sequence Number)을 복원하고, RAND, SQN, AMF 등으로 메시지 인증 값(MAC-A)을 다시 계산해 AUTN의 값과 비교한다. 검증이 성공하면 AUTN이 가입자 비밀 `K`를 공유하는 홈망 인증 기능이 만든 유효한 값임을 확인할 수 있다. 특정 물리 기지국이나 AMF의 신원을 인증하는 것은 아니다.
- SQN은 인증 벡터의 신선도(Freshness)를 확인하고 재사용·재전송 공격(Replay Attack)을 막는 데 쓰인다. USIM은 MAC-A를 검증하고 SQN이 허용 가능한 신선도 범위에 있는지 확인한다. 동기화 실패가 생기면 USIM이 AUTS를 만들고, 단말이 이를 홈망에 보내 동기화를 복구한다. SQN은 AK와 XOR된 값으로 AUTN에 들어 있어 평문으로 직접 전송되지 않는다.
- RES*는 서빙망 이름을 결합해 계산하므로, 같은 `K`와 RAND라도 서빙망이 다르면 값이 달라진다.

### 3.2 서빙망 이름 결합

서빙망 이름(Serving Network Name)은 서빙망을 식별하는 문자열이다. 5G에서는 이 이름을 RES*와 앵커 키의 계산에 포함한다.

- 서빙망 이름은 RES*와 홈망의 XRES* 계산, 그리고 K_AUSF와 K_SEAF 파생에 포함된다.
- 목적: 한 서빙망 안에서 만든 인증 정보와 키가 다른 서빙망에서 그대로 통하지 않게 한다. 서빙망 이름이 다르면 단말이 계산한 응답과 홈망의 기대 응답이 달라지기 때문이다.
- 서빙망의 SEAF는 인증 요청에 서빙망 이름을 담아 홈망 AUSF로 보내고, AUSF는 그 SEAF가 해당 서빙망 이름을 쓸 권한이 있는지 확인한다. 권한이 없으면 요청을 거부한다. 이후 인증 방식 선택과 인증 벡터 생성은 UDM·ARPF가 한다.
- 한계: 이 장치는 서빙망 이름이 다른 서빙망의 인증 정보를 재사용하기 어렵게 할 뿐이다. 단말과 정상 서빙망 사이를 물리적으로 중계(Relay)하는 공격은 별개의 문제로, 구성과 로밍 조건에 따라 영향이 달라진다. 이 위협은 [02-04 Authentication Relay](../security-risks/02-auth-nas/02-04-Authentication_Relay.md)에서 다룬다.

### 3.3 두 단계 응답 확인과 홈망 통제

5G-AKA에서는 단말의 응답을 두 곳에서 확인한다.

| 단계 | 확인하는 쪽 | 비교 대상 | 의미 |
|------|-------------|-----------|------|
| 1차 | 서빙망(SEAF) | 단말의 RES*로 계산한 HRES*(RAND와 RES*에서 계산)와 AUSF가 준 HXRES* | 응답의 사전 검증이다. 일치하면 서빙망 관점에서 성공으로 본다. 불일치하면 서빙망 관점에서 인증 실패로 판단하되, 어느 경우든 RES*를 AUSF에 전달하고 AUSF의 응답을 받은 뒤 규격에 따라 최종 처리한다 |
| 2차 | 홈망(AUSF) | 단말이 보낸 RES*와 UDM·ARPF가 계산해 둔 XRES* | 홈망 관점의 최종 인증 판단이다 |

- SEAF는 HRES*와 HXRES*가 일치하지 않으면 서빙망 관점에서 인증을 실패로 판단한다. 규격은 이 경우에도 UE가 보낸 RES*를 AUSF에 전달하도록 한다. 이후 SEAF와 AUSF 중 어느 쪽에서라도 검증이 실패했다면, 최초 요청이 SUCI였을 때는 인증 거부(Authentication Reject)를 보내고, 5G-GUTI였을 때는 식별 절차(Identification Procedure)로 SUCI를 확보한 뒤 추가 인증을 시작할 수 있다. 실패 판단과 실패 처리 완료는 다른 단계다.
- HXRES*는 홈망의 XRES*와 RAND에서 파생한 값이다. 서빙망은 기대 응답 원본(XRES*)을 알지 못한다.
- AUSF는 인증 벡터를 받은 뒤 K_AUSF로 K_SEAF를 미리 파생하지만, 서빙망에 보내는 초기 인증 벡터(SE AV)에는 K_SEAF를 넣지 않고 RAND·AUTN·HXRES*만 담는다. AUSF가 RES*와 XRES*를 비교해 홈망 관점의 인증 성공을 판단한 뒤에야 인증 결과와 K_SEAF를, 초기 요청에 SUCI가 있었다면 SUPI도 서빙망에 전달한다. 그래서 **서빙망 단독으로 인증을 확정하지 못한다.** 이것이 홈망 통제(Home Network Control)다.
- AUSF는 별도로 인증 결과와 시각, SUPI, 인증 유형, 서빙망 이름을 UDM에 통지해야 하고, UDM은 이를 저장하고 응답한다. UDM은 이후 등록 같은 절차에서 저장된 인증 이력을 홈망 정책에 따라 사기 탐지·보호 조치에 활용할 수 있다.

### 3.4 EAP-AKA'

EAP-AKA'는 IETF의 EAP(Extensible Authentication Protocol, *RFC 3748*) 틀 위에서 AKA를 수행하는 방식이다(*RFC 9048*).

- 구조: 단말이 EAP 피어(Peer), AUSF가 EAP 서버, SEAF가 EAP 인증자(Authenticator)다. SEAF는 EAP 메시지를 단말과의 NAS 메시지로, AUSF와는 서비스 기반 인터페이스(SBI:Service-Based Interface)로 투명하게 전달한다.
- 계산: AKA의 암호키 CK와 IK에서 서빙망 이름(접속망 식별자(Access Network Identity))을 결합한 CK'와 IK'를 만들고, 여기서 EAP가 쓰는 키를 파생한다. 앵커 키는 이 키에서 나온다.
- 홈망 통제: EAP 서버가 홈망의 AUSF이므로, 응답의 최종 확인과 EAP 성공 결정이 홈망에서 이뤄진다.
- 용도: 3GPP 접속의 1차 인증에 쓰이고, N3IWF를 거치는 비신뢰 비3GPP 접속(Untrusted Non-3GPP Access)의 1차 인증에도 쓸 수 있다. 이때 단말과 N3IWF 사이의 EAP-5G는 NAS 메시지를 감싸는 전달 방식이며, 가입자 인증 자체는 5G-AKA나 EAP-AKA' 같은 1차 인증 절차가 수행한다. 기존 NAS 보안 컨텍스트(NAS Security Context)를 재사용할 수 있으면 새 인증을 생략할 수 있다.

### 3.5 두 방식의 비교

| 비교 항목 | 5G-AKA | EAP-AKA' |
|-----------|--------|----------|
| 프로토콜 틀 | 3GPP가 정의한 5G AKA 절차(EPS AKA를 확장하고 홈망 최종 확인을 추가) | IETF EAP 틀을 쓰는 AKA 기반 인증 방식 |
| 서빙망의 응답 확인 | SEAF가 HRES*/HXRES*로 사전 확인하고 AUSF가 RES*/XRES*로 최종 확인 | SEAF는 EAP 메시지를 통과시키는 인증자이고 AUSF가 EAP 서버로서 응답을 검증 |
| 홈망의 최종 판단 | 있음 | 있음 |
| 서빙망 이름 결합 | RES*/XRES* 계산과 K_AUSF·K_SEAF 파생에 포함 | CK'·IK' 계산과 K_SEAF 파생에 포함 |
| 쓰임 | 1차 인증 방식 중 하나 | 1차 인증 방식 중 하나. 3GPP 접속과 비신뢰 비3GPP 접속에서 쓸 수 있다 |

- 두 방식 모두 가입자 비밀 `K`를 기반으로 하며 홈망이 최종 판단한다는 점은 같다. 다만 키 파생(Key Derivation) 경로는 다르다. 5G-AKA는 `K`에서 CK·IK를 거쳐 K_AUSF로, EAP-AKA'는 `K`에서 CK·IK, CK'·IK', EMSK를 거쳐 K_AUSF로 간다. 어느 쪽이 더 안전한가보다 어느 구성에서 어떤 방식이 요구되는가가 실무 질문이다.
- 단말과 서빙망은 5G-AKA와 EAP-AKA'를 모두 지원해야 하고, 실제 방식은 홈망 사업자가 선택한다. 사설망 같은 특정 구성에서는 규격의 추가 절차와 조건에 따라 별도 EAP 기반 인증을 쓸 수 있다([5.2 인증 방식과 알고리즘 세트](#52-인증-방식과-알고리즘-세트)).

### 3.6 방식 선택과 시작 시점

- **방식 선택**: 5G-AKA와 EAP-AKA' 중 무엇을 쓸지는 홈망의 결정이다. UDM·ARPF가 SUCI를 SUPI로 복원한 뒤 SUPI와 홈망의 로컬 정책에 따라 고르고, 그 방식에 필요한 인증 벡터를 만든다. 서빙망이 임의로 고르지 않는다.
- **시작 시점**: 서빙망의 SEAF는 단말과 시그널링 연결(Signalling Connection)을 만드는 절차에서 자체 정책에 따라 인증을 시작할 수 있다. UDM이 재인증을 요청하는 절차도 있으며, 실제 재인증 여부와 시점은 AMF·SEAF가 자체 정책과 단말 상태를 고려해 정한다. 이미 만든 보안 컨텍스트(Security Context)를 재사용할 수 있으면 새 인증을 하지 않을 수 있다.
- **인증 결과와 키**: 인증이 성공하면 앵커 키에서 서빙망이 AMF용 키를 파생하고, 그 뒤 NAS 보안 모드(NAS Security Mode Command) 절차로 NAS 보호가 시작된다([NAS & Access Stratum Security](nas-access-stratum-security.md)에서 다룬다).

### 3.7 순서 값 동기화 실패

단말은 SQN이 허용 범위를 벗어나면 챌린지를 거부하고, 동기화 실패를 알리는 응답(AUTS)을 보낸다. 메시지 인증 값(MAC-A)이 맞지 않는 경우는 이와 다른 오류이며, 이때 AUTS를 보내는 것은 아니다.

- AUTS는 은폐된 단말 쪽 SQN과 동기화용 메시지 인증 값(MAC-S)으로 구성된다. 홈망은 이를 검증해 SQN을 다시 맞춘 새 인증 벡터를 만든다.
- 이는 정상적인 복구 절차다. 다만 SQN 관리는 홈망 가입자 저장소의 구현과 운영 상태에 달려 있어, 관리가 틀어지면 인증 실패나 반복 시도가 늘 수 있다([02-06 Security Context Desynchronization](../security-risks/02-auth-nas/02-05-Authentication_Context_Exposure.md)).
- 절차의 세부와 SQN 구조는 *3GPP TS 33.102*와 *3GPP TS 33.501*에서 확인한다.

### 3.8 2차 인증 개요

1차 인증은 단말이 **통신 가입자로서 망에 접속할 자격**을 확인한다. 이와 별개로, 특정 서비스나 슬라이스를 쓸 때 **외부 서버가 추가로 사용자를 확인**하는 절차가 2차 인증이다.

| 구분 | 확인 대상 | 확인하는 곳 | 쓰임 |
|------|-----------|-------------|------|
| 1차 인증 | 가입자 자격 | 홈망(UDM·ARPF, AUSF) | 5G 코어 등록과 1차 인증이 필요한 접속 |
| 데이터 네트워크 2차 인증 | PDU 세션 설정(PDU Session Establishment) 시 외부 데이터 네트워크 접근 자격 | 외부 데이터 네트워크의 AAA 서버가 최종 인증 서버. SMF가 EAP 인증자이고 UPF를 거쳐 통신한다(홈 라우팅 로밍(Home-Routed Roaming)에서는 H-SMF가 인증자이고 V-SMF가 전달) | 기업망, 전용 서비스 접속 |
| 슬라이스 2차 인증(NSSAA) | 특정 슬라이스(S-NSSAI) 사용 자격 | 슬라이스 담당 AAA 서버(AAA-S). AMF·SEAF가 EAP 인증자이고 NSSAAF가 AAA 프로토콜 연동을 맡으며, 제3자 AAA-S는 AAA 프록시(AAA-P)를 거칠 수 있다 | 슬라이스별 접근 통제(Access Control) |

- 두 절차 모두 EAP 틀을 쓰는 선택적 기능이며 인증자와 전달 경로가 다르다. 데이터 네트워크 2차 인증은 PDU 세션 설정 중 수행된다. NSSAA는 1차 인증 이후 특정 슬라이스에 별도 인증·인가가 필요할 때 AMF가 시작하고, AAA-S의 재인증·인가 변경 요청으로 후속 절차가 수행될 수도 있다.
- 규격은 2차 인증의 틀과 메시지 전달을 정하고, 어떤 EAP 방식으로 무엇을 확인할지는 외부 AAA 서버와 서비스 구성에 달려 있다. 적용 여부는 가입자 정보와 사업자 정책에 따른다.
- 슬라이스 수준 설계는 [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md)에서 다룬다.

### 3.9 남는 한계

인증은 가입자 비밀과 절차가 안전할 때 성립한다. 아래는 인증이 다루지 않거나 전제하는 부분이다.

| 한계 | 왜 남는가 | 영향 | 대응 방향 |
|------|-----------|------|-----------|
| 가입자 비밀 유출 | 인증 전체가 `K` 비밀에 의존한다 | 공격자가 해당 가입자의 인증 응답을 재현해 가입자를 사칭할 수 있다. 과거·미래 통신 키의 재현과 복호는 인증 입력(RAND 등), 서빙망 이름, SUPI·ABBA 같은 추가 정보와 접근 가능성에 달려 있으며 자동으로 이뤄지는 것은 아니다 | USIM·가입자 저장소의 키 관리(Key Management), 키 생성·배포 단계 통제 |
| 홈망 장악 | 최종 판단이 홈망에 있다 | UDM·ARPF가 침해되면 `K`와 인증 벡터 생성의 신뢰가, AUSF가 침해되면 응답 검증과 키 처리의 신뢰가 무너진다 | 코어 기능 접근 통제, 장비 보증 → [05. Core](../security-risks/05-core-security/README.md) |
| 중계·재전송(Relay·Replay) | 서빙망 이름 결합은 한 서빙망용 인증 응답·키를 다른 서빙망에서 재사용하는 것을 제한한다. 정상 서빙망을 통한 실시간 메시지 중계 자체는 막지 못한다 | 접속 위치·경로 오인, 접속 방해, 인증 메시지 중계 악용 | 서빙망 이름 바인딩과 신선도 검증 유지, 무선 접속·위치·운영 보안 대책 병행 |
| 인증 절차 폭주(Authentication Request Flooding) | 인증은 계산과 홈망 조회 비용이 든다 | 신규 접속·재인증 지연 | 요청 제한(Rate Limiting), 이상 트래픽 탐지, 인증 서버 용량 설계(운영 정책) |
| 인증 전 단계 | 신규 보안 컨텍스트가 설정되기 전에는 보호되지 않는 메시지와 정보 요소(Information Element)가 있다(기존 NAS 보안 컨텍스트가 유효하면 초기 접속에서도 NAS 보호가 적용될 수 있다) | 평문 정보 관찰, 접속 방해 | 초기 메시지 정보 최소화, 기존 보안 컨텍스트 검증 |
| 인증과 인가의 차이(Authentication vs. Authorization) | 인증은 누구인지를 확인할 뿐이다 | 인증된 가입자가 허용 범위를 넘는 서비스 사용 | 가입 프로파일, 슬라이스·세션 정책 점검 |

- 이 표는 이 지식베이스가 정리한 한계 목록이며 표준의 공식 분류가 아니다.

## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| SEAF가 HRES*/HXRES* 1차 비교만으로 인증을 확정하거나 AUSF의 최종 결과를 확인하지 않는다(표준 절차와 맞지 않는 구현 오류) | 홈망의 최종 검증이 우회되어 인증 신뢰가 훼손된다 | AUSF의 RES*/XRES* 최종 결과를 받은 뒤에만 K_SEAF를 쓰도록 구현·검증 → [02-01 5G-AKA Attack Surface](../security-risks/02-auth-nas/02-01-5G-AKA_Attack_Surface.md) |
| AUSF가 요청한 SEAF의 서빙망 이름 사용 권한을 확인하지 않는다 | 다른 서빙망을 사칭하거나 다른 서빙망용 인증 정보를 재사용할 여지가 생긴다 | AUSF에서 서빙망 이름 사용 권한을 검증하고 권한이 없으면 요청을 거부 |
| 인증 요청에 비용 제한이 없다 | 요청 폭주로 인증 자원 고갈 | 요청 제한, 용량 설계 → [02-03 Authentication DoS](../security-risks/02-auth-nas/02-03-Authentication_DoS.md) |
| 가입자 비밀 `K`를 제조·배포·저장 과정에서 관리하지 않는다 | 가입자 사칭 대량 가능 | 키 생성·전달·보관 통제, 접근 감사 |
| SQN 상태를 가입자 저장소가 잘못 관리한다 | 동기화 실패 반복, 인증 지연 | AUTS 기반 동기화 복구 절차와 저장소 복구·백업 점검 → [02-06 Security Context Desynchronization](../security-risks/02-auth-nas/02-05-Authentication_Context_Exposure.md) |
| 2차 인증 서버를 통제 없이 운영한다 | 슬라이스·외부 서비스 접근 통제 약화 | 외부 서버 신뢰 경계(Trust Boundary)와 방식 점검 |

- 5G-AKA와 EAP-AKA'는 가입자 장기 비밀과 암호 기반 챌린지-응답을 쓰는 상호 인증·키 합의 방식이다. 비밀번호 기반 웹 인증과는 자격 증명(Credential) 저장 위치, 인증 벡터 생성, 키 계층 파생 구조가 다르다. 일반 개념은 [Authentication Methods](../../security-fundamentals/pki-identity/authentication-methods.md)에서 다룬다.
- 가입자 인증에 쓰는 AKA 알고리즘 세트와 가입자별 비밀키는 홈망 사업자가 관리·프로비저닝한다. 이는 NAS·접속 계층 보호의 NEA/NIA 알고리즘 선택과 별개다. 알고리즘 일반 원리는 [Symmetric Encryption](../../security-fundamentals/cryptography/symmetric-encryption.md)에 있다.

## 5. 심화 (Advanced)

### 5.1 5G-AKA 값 정리

| 값 | 설명 | 사용 위치 |
|----|------|----------|
| `K` | USIM과 홈망 ARPF가 공유하는 장기 가입자 비밀 | AKA 계산의 기반 |
| RAND | 홈망이 만드는 인증 챌린지 난수 | USIM·ME와 홈망의 인증 계산 |
| AUTN | SQN⊕AK, AMF, MAC-A를 포함하는 홈망 인증 값 | USIM의 홈망 인증·신선도 검증 |
| RES* | RES를 바탕으로 ME가 계산하는 서빙망 바인딩 응답 | SEAF 1차 확인, AUSF 최종 확인 |
| XRES* | 홈망이 계산한 기대 응답 | AUSF 최종 확인 |
| HRES* | RAND와 RES*에서 계산한 응답 해시 값 | SEAF 1차 확인 |
| HXRES* | XRES*와 RAND에서 계산한 서빙망 검증 값 | SEAF 1차 확인 |
| K_AUSF | 홈망과 단말 사이의 중간 키 | K_SEAF 파생 |
| K_SEAF | 서빙망에 바인딩된 앵커 키 | SEAF에 전달, 이후 키 계층의 기반 → [5G Key Hierarchy](key-hierarchy.md) |
| 5G HE AV | RAND, AUTN, XRES*, K_AUSF로 구성되는 홈망 인증 벡터(Home Environment Authentication Vector) | UDM·ARPF → AUSF |
| 5G SE AV | RAND, AUTN, HXRES*로 구성되는 서빙망 인증 벡터(Serving Environment Authentication Vector) | AUSF → SEAF |
| ABBA | 보안 기능 낮춤 방지(Bidding-down Prevention)용 파라미터 | 인증 요청, K_AMF 파생 |
| ngKSI | NAS 보안 컨텍스트 식별자(Key Set Identifier) | 단말·AMF 보안 컨텍스트 관리 |
| AUTS | 동기화 실패 때 USIM이 만드는 동기화 정보(Re-synchronization Token) | 홈망 SQN 동기화 복구 |

- `RES*`와 `XRES*`의 `*`는 5G AKA용 파생 함수(Key Derivation Function)로 계산된 응답이라는 표시이며, 이 파생에 서빙망 이름이 들어간다. `HRES*`와 `HXRES*`는 각각 RES*와 XRES*에서 별도 해시 함수(Hash Function)로 계산한다. `*`를 모든 인증 값의 공통 "서빙망 이름 표시"로 읽으면 안 된다. 파생 방법의 세부는 *3GPP TS 33.501*에서 확인한다.

### 5.2 인증 방식과 알고리즘 세트

- 인증 방식(5G-AKA·EAP-AKA')과 AKA 안에서 쓰는 암호 함수는 다른 층위의 선택이다. 전자는 절차, 후자는 `K`로 값을 계산하는 함수다. 함수는 사업자의 관리 영역이며, 3GPP는 예시 알고리즘 세트(Example Algorithm Set)로 Milenage와 TUAK을 *3GPP TS 35* 시리즈에 정의한다. 사업자는 예시 세트를 쓰거나 자체 알고리즘을 정의할 수 있고, USIM과 홈망 ARPF에는 같은 알고리즘과 비밀 설정이 필요하다.
- 독립 비공개망(SNPN) 등에서는 가입자 자격 증명을 외부 자격 증명 보유자(Credentials Holder)가 관리하는 구성이 가능하고, 별도의 EAP 기반 인증 절차를 쓸 수 있다. 이는 일반 PLMN의 1차 인증 방식 선택 구조와 구분해야 한다. 이 문서는 사업자 홈망이 가입자 비밀을 관리하는 기본 구조를 설명한다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 1차 인증 절차, 서빙망 결합, 홈망 통제, 2차 인증 틀 |
| *3GPP TS 33.102* | AKA 기본 구조, 순서 값 관리 |
| *3GPP TS 24.501* | NAS 메시지로 인증 값 전달 |
| *3GPP TS 23.003* | 서빙망 이름·식별자 형식 |
| IETF *RFC 3748*, *RFC 9048* | EAP 틀, EAP-AKA' |
| *3GPP TS 35* 시리즈 | 인증 암호 함수 세트 |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [Subscriber Identity & Privacy](subscriber-identity-privacy.md)
- [5G Key Hierarchy](key-hierarchy.md)
- [02-01 5G-AKA Attack Surface](../security-risks/02-auth-nas/02-01-5G-AKA_Attack_Surface.md)
- [Security Risks 02. Authentication & NAS](../security-risks/02-auth-nas/README.md) — 이슈 카탈로그

## 출처

- 3GPP, *TS 33.501*, *TS 33.102*, *TS 24.501*, *TS 23.003*, *TS 35* 시리즈.
- IETF, *RFC 3748*, *RFC 9048*.
- 위 규격의 내용을 한국어로 재구성했고, 3.9의 한계 목록과 4의 실수·대응 표는 이 지식베이스의 설명 모델이다.
