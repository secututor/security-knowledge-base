# 02-01. 5G-AKA Attack Surface (5G-AKA 공격 표면)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

5G-AKA(5G Authentication and Key Agreement)는 단말과 망이 서로를 확인하고 이후 통신을 보호할 키의 출발점을 합의하는 5G의 기본 1차 인증(Primary Authentication) 방식이다. 인증은 USIM(Universal Subscriber Identity Module)과 홈망(Home Network)이 공유하는 장기 가입자 비밀(Long-term Subscriber Key) `K`에 기반한다. 절차의 구조는 [5G Authentication](../../fundamentals/authentication.md)에 있고, 이 문서는 그 절차 **주변에서 공격이 시도될 수 있는 표면**을 지도로 정리한다.

- 표준 절차가 정상으로 구현·운영되면 `K`를 모르는 공격자가 인증 응답(Authentication Response)을 위조하기는 어렵다. 표면은 대부분 **절차 자체의 암호가 아니라 그 주변**, 즉 메시지가 오가는 경로, 구현의 검증 누락, 가입자 비밀의 관리, 인증 처리 자원, 인증 이후의 보안 컨텍스트에 있다.
- 이 문서는 표면별로 **어떤 조건에서 어떤 약점이 되는지**를 묶어 보여 주고, 개별 이슈는 카탈로그의 02-03~02-07로 연결한다.
- EAP-AKA'의 고유 약점은 02-02, 인증 이후 NAS 보호의 약화는 02-07, 등록·서비스 요청 같은 절차의 악용은 02-08~02-10에서 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 어디가 공격 표면인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 약점이 되는가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 표면 | 대상 | 설명 |
|------|------|------|
| ① 식별자 입력 | 단말의 SUCI(Subscription Concealed Identifier) 생성, 홈망의 복원 | 인증의 입력이며 노출 경로는 [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md)에서 다룬다 |
| ② 챌린지·응답 전달 구간 | 단말–서빙망(Serving Network) 사이 무선·NAS 경로, 서빙망–홈망 경로 | 인증 값이 오가는 경로 |
| ③ 서빙망의 응답 확인과 키 사용 | AMF(Access and Mobility Management Function)·SEAF(Security Anchor Function) 구현 | 1차 확인과 앵커 키 사용의 구현 |
| ④ 홈망 인증 기능 | AUSF(Authentication Server Function), UDM(Unified Data Management)·ARPF(Authentication credential Repository and Processing Function) | 인증 벡터(AV:Authentication Vector) 생성, 서빙망 이름(Serving Network Name) 권한 확인, 순서 값(Sequence Number) 관리 |
| ⑤ 가입자 비밀 | USIM, 홈망 가입자 저장소, 제조·배포 과정 | 인증 전체의 전제 |
| ⑥ 인증 처리 자원 | AMF, AUSF, UDM의 계산·조회 용량 | 요청마다 비용이 드는 절차 |
| ⑦ 인증 이후의 보안 컨텍스트 | 키 계층(Key Hierarchy), NAS 보안 컨텍스트 | 인증 결과로 만들어진 상태의 관리 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말 UE
    participant S as AMF·SEAF
    participant A as AUSF
    participant D as UDM·ARPF
    Note over U: 표면 ① SUCI 생성
    U->>S: 등록 요청 (SUCI)
    Note over S,D: 표면 ⑥ 요청마다 서빙망·홈망 처리 비용
    S->>A: 인증 요청 (SUCI, 서빙망 이름)
    A->>D: 인증 정보 요청
    Note over A,D: 표면 ④ 서빙망 이름 권한 확인, 인증 벡터, 순서 값 관리
    D-->>A: 인증 벡터
    A-->>S: 챌린지와 서빙망 검증 값
    Note over U,S: 표면 ② 챌린지·응답이 오가는 경로
    S-->>U: 인증 요청 (RAND, AUTN)
    U-->>S: 인증 응답 (RES*)
    Note over S: 표면 ③ 1차 확인, 최종 결과를 받은 뒤 키 사용
    S->>A: RES* 전달
    A-->>S: 인증 성공과 앵커 키
    Note over U,D: 표면 ⑤ 모든 단계가 가입자 비밀에 의존<br>표면 ⑦ 이후의 보안 컨텍스트 관리
```

텍스트 설명: 단말이 SUCI로 등록을 요청하면 서빙망이 홈망에 인증을 요청하고, 홈망이 만든 챌린지가 서빙망을 거쳐 단말에 전달된다. 단말의 응답은 서빙망이 1차로 확인한 뒤 홈망 AUSF가 최종 확인하고 앵커 키가 서빙망으로 전달된다. 그림의 표면 번호는 위 표의 번호와 같다. 이 그림은 설명용 모델이며 실제 메시지는 *TS 33.501*의 절차를 따른다.

## 3. 취약점 (Why possible)

| 표면 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| ① 식별자 입력 | SUCI를 은폐하지 않는 Null 방식 설정 등 | 표준 허용 조건과 사업자 설정 | [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md)의 조건 |
| ② 전달 구간 | 서빙망 이름 결합(Serving Network Name Binding)은 한 서빙망용 인증 값과 키를 다른 서빙망에서 재사용하기 어렵게 할 뿐, 정상 서빙망을 통한 실시간 메시지 중계 자체는 막지 못한다. 단말의 AUTN 검증은 홈망이 만든 값임을 확인하는 것이며 특정 기지국이나 AMF의 신원을 인증하는 것은 아니다 | 구조의 특성 | 공격자가 단말과 정상 서빙망 사이에서 메시지를 실시간으로 전달할 수 있는 위치와 능력 |
| ③ 응답 확인·키 사용 | SEAF가 HRES*와 HXRES*를 비교해 서빙망 관점의 1차 확인을 하는 것은 표준 절차다. 표준 절차와 맞지 않는 구현은 AUSF의 성공 응답과 앵커 키(K_SEAF)를 받기 전에 인증을 최종 확정하거나 AMF용 키를 생성·사용하거나 서비스를 제공하는 것, AUSF가 실패를 알렸는데 성공으로 처리하는 것이다 | 구현 결함(표준 위반) | 해당 결함이 있는 구현과 공격자의 메시지 접근 |
| ④ 홈망 인증 기능 | AUSF는 요청한 SEAF가 해당 서빙망 이름을 사용할 권한이 있는지 확인해야 하며 이를 확인하지 않으면 다른 서빙망 사칭의 여지가 생긴다(표준 요구 위반). 순서 값 동기화 실패(Synchronisation Failure)는 정상 상태 불일치로도 생기며 정상적인 재동기화 절차(Resynchronisation Procedure)가 있다. 가입자 저장소의 상태 불일치·복구 오류나 반복적인 비정상 요청이 있으면 인증 실패와 홈망 처리 부하가 늘 수 있다 | 구현·운영 | 서빙망 쪽 요청 경로에 접근할 수 있거나 가입자 저장소 운영 오류가 있음 |
| ⑤ 가입자 비밀 | 인증 전체가 장기 비밀 `K`에 의존하며 `K`는 제조·배포·저장 단계에서 노출될 수 있다. `K`의 노출과 특정 인증 벡터·파생 키(K_AUSF, K_SEAF)의 노출은 영향 범위가 다른 별개의 침해다 | 운영·공급 단계의 통제 | 해당 단계에 대한 접근 권한이나 침해 |
| ⑥ 처리 자원 | 인증은 계산과 홈망 조회 비용이 든다. 요청 제한(Rate Limiting)이 약하면 폭주가 자원을 소모한다. 영향은 요청이 홈망 처리까지 도달하는 경로와 용량·제어 정책에 따라 다르며 표준 자체의 결함은 아니다 | 구현·운영 | 많은 등록·인증 요청을 보낼 수 있는 접속 수단 |
| ⑦ 보안 컨텍스트 | 인증 이후 상태(키, NAS 컨텍스트)의 동기화·노출·다운그레이드는 별도 약점이 된다 | 구현·운영 | 02-05~02-07의 조건 |

**4G와의 차이.** 4G의 EPS-AKA에서도 홈망이 인증 벡터를 만든다. 5G-AKA는 서빙망 이름을 응답과 앵커 키 계산에 결합하고, 홈망이 응답을 최종 확인하며, 앵커 키를 포함한 확장 키 계층을 쓴다. 그래도 위 표면은 인증 절차 **밖**의 조건에서 남는다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 인증 메시지 중계 | 단말과 정상 서빙망 사이에서 메시지를 실시간 전달 | 중계가 유지되는 동안 | 실제 무선 접속 지점과 인증 메시지 전달 경로의 분리, 접속 시점·존재의 관찰, 메시지 지연·차단에 따른 접속 지연·실패. 앵커 키는 얻지 못한다. 인증 메시지 재생·연결 추적 공격(Linkability Attack)은 별도 추가 조건이다 → [02-04 Authentication Relay](02-04-Authentication_Relay.md) |
| B. 인증 요청 폭주(Authentication Request Flooding) | 대량의 등록·인증 요청을 보낼 수 있는 접속 수단 | AMF·AUSF·UDM의 요청 제한이 약함 | 신규 접속·재인증(Reauthentication) 지연 → [02-03 Authentication DoS](02-03-Authentication_DoS.md) |
| C. 구현 결함 악용 | 해당 결함이 있는 구현에 메시지를 보낼 수 있는 위치 | ③(AUSF 최종 확인 전 확정·키 사용)이나 ④(서빙망 이름 권한 미확인)의 결함이 실제로 존재. 두 결함은 서로 다르다 | 결함에 따라 인증 확정 우회나 서빙망 사칭의 여지. 정상 구현에서는 성립하지 않는다 |
| D. 가입자 비밀·홈망 기능 침해 | 제조·배포·가입자 저장소·홈망 기능에 대한 접근(내부자 또는 침해 후) | `K`나 인증 벡터 생성 기능에 접근. 인증 벡터 생성 기능에 대한 제한적 접근만으로는 `K`가 노출되지 않는다 | `K`를 얻으면 해당 가입자의 인증 응답 재현과 사칭 → [05. Core Security](../05-core-security/README.md) |
| E. 동기화 실패 유발 | 과거 인증 메시지의 재전송이나 전달 조작이 가능한 위치 | 단말의 순서 값 검증에서 동기화 실패가 판단되어 단말이 동기화 응답(AUTS)을 만들게 해야 한다. AUTS는 공격자가 임의로 만들 수 없고 홈망이 RAND와 AUTS를 검증하며, SEAF는 AUSF 응답 전에 새 인증 요청을 보내지 않는 등 재동기화 절차가 제어된다 | 인증 지연, 반복 시도에 따른 홈망 처리 부하 증가. 이 제어를 우회하는 것은 아니다 → [02-06 Security Context Desynchronization](02-05-Authentication_Context_Exposure.md) |

- 시나리오 A는 인증이 정상으로 끝나도 성립할 수 있다. 서빙망 이름 결합은 이 중계를 막는 장치가 아니라 **다른 서빙망으로의 재사용**을 제한하는 장치다.
- 시나리오 C·D·E는 표준 위반 구현이나 운영 결함, 내부 접근을 전제로 한다. 표준 절차를 따르는 정상 구현에서 외부 공격자가 `K` 없이 인증을 통과하는 것은 어렵다.
- 공격 절차의 실행 세부(메시지 조작 방법 등)는 이 문서에서 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 장기 비밀 `K`가 침해되면 해당 가입자의 인증 응답과 파생 키를 계산할 수 있어 후속 인증과 세션 보안이 위협받는다. 특정 인증 벡터나 파생 키만 노출되면 해당 인증 실행과 키 계층에 영향이 한정될 수 있다 | 인증 벡터 생성 기능에 접근할 수 있다는 사실만으로 `K` 자체가 노출되거나 모든 후속 키를 재현할 수 있는 것은 아니다. 단순한 인증 메시지 중계만으로는 앵커 키를 얻지 못한다 |
| 무결성(Integrity) | 구현 결함이 있으면 인증 확정이나 보안 컨텍스트 수립이 잘못될 수 있다 | 해당 결함이 있는 구현에 한정 |
| 가용성(Availability) | 인증 폭주·동기화 실패 반복으로 신규 접속과 재인증이 지연된다 | 요청 제한과 서버 용량에 따라 다르다 |
| 프라이버시(Privacy) | 인증 흐름의 관찰로 접속 시점·경로 같은 부가 정보를 얻을 수 있다 | 식별자 보호는 ①의 조건에 따른다 |

- 가장 큰 영향은 **가입자 비밀·홈망 기능의 침해**(D)이고, 가장 현실적인 영향은 **가용성**(B·E)이다. 중계(A)는 인증 우회가 아니라 접속 경로와 위치에 관한 문제다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 표준 절차 준수: AUSF의 최종 확인과 앵커 키를 받은 뒤에만 AMF용 키 생성·서비스 제공, 서빙망 이름 권한 확인 | 표준 요구, 구현 | 구현 결함을 막는다. 제품 보증 시험(SCAS:Security Assurance Testing)과 구축 환경 점검으로 확인해야 한다 |
| 서빙망 이름 결합과 순서 값(신선도(Freshness)) 검증 유지 | 표준 기능 | 다른 서빙망 재사용과 재전송을 제한한다. 실시간 중계는 막지 못한다 |
| 가입자 비밀의 생성·배포·저장 통제와 접근 감사 | 사업자·공급자 운영 | 시나리오 D의 전제를 줄인다. 한 번 노출된 비밀은 해당 가입자에게 계속 영향을 준다 |
| 인증 요청 제한, 이상 트래픽 탐지, 인증 서버 용량 설계 | 사업자 운영 | 폭주의 영향을 줄인다. 접속 수단 자체를 막지는 않는다 |
| 순서 값 저장소의 복구·백업 점검 | 사업자 운영 | 동기화 실패 반복을 줄인다. 백업 복원 때 단말의 순서 값 상태와 어긋나지 않게 해야 한다 |
| 인증 이후 보안 컨텍스트 관리·NAS 보호 | 표준 기능과 운영 | 02-05~02-07 → [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) |

### 6.2 탐지

- 인증 실패율, 인증 요청률, 동기화 실패 응답의 비율을 모니터링한다.
- 같은 가입자의 서로 다른 위치·시점에서의 비정상적인 인증 요청 패턴을 상관 분석한다.
- 홈망 인증 기능과 가입자 저장소에 대한 접근·변경 기록을 점검한다.

### 6.3 점검

- SEAF·AUSF의 응답 확인과 서빙망 이름 권한 확인이 표준 절차대로 동작하는지, 인증 요청 제한이 설정되어 있는지, 가입자 비밀의 관리 절차가 있는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 요구하는 것**과 **사업자가 정한 정책**을 나눠 적는다. 요청 제한의 구체적 수치는 표준이 정하지 않는 운영 정책이다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 5G-AKA 절차, 서빙망 이름 결합, 홈망 통제(Increased Home Control) |
| 3GPP | *3GPP TS 33.102* | AKA 기본 구조, 순서 값 관리 |
| 3GPP | *3GPP TS 24.501* | NAS 메시지로 인증 값 전달 |
| 미국 | NIST CSWP 36 시리즈 | 5G 보안 기능의 구현·검증 관점 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) | 3GPP 보안 규격의 인증 관련 통제 해설 |
| 논문 | P1, P2 | 5G SA 공격 조사, 5G 보안 survey |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST 시리즈](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Authentication](../../fundamentals/authentication.md) — 인증 절차의 구조
- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md), [5G Key Hierarchy](../../fundamentals/key-hierarchy.md)
- [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md) — 식별자 노출 경로
- [02-03 Authentication DoS](02-03-Authentication_DoS.md) — 인증 요청 폭주
- [02-04 Authentication Relay](02-04-Authentication_Relay.md), [02-06 Security Context Desynchronization](02-05-Authentication_Context_Exposure.md) — 인증 중계, 보안 문맥 불일치
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 33.102*, *TS 24.501*.
- NIST, *CSWP 36* 시리즈. ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 표면 표, 3의 약점 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
