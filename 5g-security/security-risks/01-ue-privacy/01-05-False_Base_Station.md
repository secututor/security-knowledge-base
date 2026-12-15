# 01-05. False Base Station (가짜 기지국)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

False Base Station(FBS, 가짜 기지국)은 공격자가 정상 기지국(gNB:next generation NodeB)처럼 보이는 무선 장비를 운용해, 주변 단말(UE:User Equipment)이 정상 망 대신 그 장비에 접속하도록 유인하는 위협이다. 4G에서 IMSI 캐처(IMSI Catcher)로 알려진 공격과 같은 계열이며, 5G에서도 접속 초기 단계의 구조 때문에 완전히 사라지지 않았다. 3GPP는 이 문제를 별도 연구 과제(*TR 33.809*)로 다뤘다.

- 가짜 기지국 자체는 **유인 수단**이다. 유인에 성공한 뒤 무엇을 얻을 수 있는지는 식별자 보호 설정, 단말의 접속 기술(RAT:Radio Access Technology) 설정, 인증·보안 수립 여부 같은 **추가 조건**에 달려 있다.
- 5G는 SUCI(Subscription Concealed Identifier)로 영구 식별자 노출을 줄였고, 인증과 보안 수립 이후의 NAS(Non-Access Stratum)·접속 계층(Access Stratum) 메시지는 보호된다. 남는 표면은 **인증 이전 구간, 접속 방해, 다른 접속 기술로의 유도, 접속 중계(Relay)**다.
- 이 문서는 전파로 단말을 유인하는 가짜 기지국을 다룬다. 4G의 IMSI 캐처와 같은 계열이라 카탈로그의 01-02 IMSI/SUPI Catching도 이 문서에서 함께 다룬다. 망에 연결된 악성·침해 기지국(Rogue gNB)은 코어 쪽 인터페이스를 가질 수 있어 [04. gNB Interfaces](../04-gnb-interfaces/README.md)의 기지국 가장(gNB Impersonation)과 함께 본다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 공격 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 유인이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 무엇을 얻는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 단말의 셀 선택·재선택(Cell Selection and Reselection) | 어느 셀에 접속하는가 | 신호 품질과 우선순위 설정에 따라 정해진다 |
| 무선 구간의 초기 정보 | 시스템 정보 방송(System Information Broadcast), 접속 요청 | 인증 이전에 오가며 진위를 개별로 검증하기 어렵다 |
| 보호 전 시그널링 | 초기 NAS 메시지(Initial NAS Message)의 평문 정보, 보안 활성화(Security Activation) 이전의 RRC(Radio Resource Control) 메시지 | 보안 컨텍스트가 만들어지기 전에는 일부 정보가 평문이다([NAS & Access Stratum Security 3.6 보호 전 구간과 초기 메시지](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)) |
| 단말의 접속 기술 설정 | 5G 대신 다른 접속 기술로의 이동 | 단말의 LTE 지원과 선택·재선택 조건에 달려 있다 |

- 핵심 표면은 **단말과 망 사이의 신뢰가 확립되기 전의 초기 접속 구간**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 개별 기지국의 신원(Identity) | 단말은 초기 접속 전에 개별 기지국의 신원을 상호 인증(Mutual Authentication)하는 절차를 수행하지 않는다. 5G의 가입자 인증은 홈망(Home Network)과 단말 사이의 인증이며 접속을 제공하는 개별 기지국을 직접 인증하는 것과 다르다 | 접속 구조의 특성 | 공격자가 단말 근처에서 가짜 기지국을 운용하고 단말이 그 셀을 선택한다 |
| 시스템 정보 방송의 진위 | 셀 선택에 쓰이는 시스템 정보(SIB:System Information Block) 등 초기 방송 정보는 접속 전에 방송되며, 일반적인 초기 접속 절차만으로 개별 셀의 진위를 암호학적으로 검증하기는 제한적이다. *TR 33.809*는 시스템 정보의 디지털 서명(Digital Signature), 공유 키 기반 보호, AS 보안 기반 무결성(Integrity) 정보 제공 같은 후보 방안(Candidate Solution)을 연구했다 | 연구 단계의 후보 방안. 방안마다 적용 절차와 필요한 UE·망 기능(NF:Network Function)이 다르고, 일부는 셀 재선택에만 적용되어 초기 등록 단계의 셀 진위 검증은 하지 않는다. TR에 기술되었다는 사실이 모든 Release 19 망에 의무 적용된다는 뜻은 아니다 | 공격자가 정상 방송과 유사한 신호를 만들 수 있다 |
| 셀 선택·재선택 기준 | 단말은 셀의 수신 품질과 셀 적합성(Cell Suitability), 주파수·접속 기술 우선순위 등 규격과 사업자 설정에 따른 조건으로 셀을 선택·재선택한다. 정상 셀보다 유리한 무선 조건을 제공하면 위장 셀이 선택될 가능성이 있다 | 단말 구현·설정과 무선 환경 | 공격자의 위치, 장비 출력, 단말 상태와 선택 조건. 강한 신호만으로 반드시 선택되는 것은 아니다 |
| 보호 전 구간의 평문 정보 | NAS 보안 컨텍스트가 없는 단말의 초기 NAS 메시지에는 보안 설정에 필요한 일부 정보 요소(Information Element)가 평문으로 담긴다. 유효한 기존 NAS 보안 컨텍스트가 있으면 초기 메시지의 나머지 내용을 암호화된 NAS 컨테이너에 담고 무결성 보호할 수 있다. RRC 무결성 보호는 접속 계층 보안 모드 절차(Security Mode Command Procedure)에서 활성화되므로 그 이전의 초기 RRC 단계와 구분해야 한다 | 표준이 정한 범위 | 접속 초기 단계 |
| 접속 기술 설정 | 단말이 LTE를 지원하고 선택·재선택 조건이 맞으면 5G가 아닌 접속으로 이동할 수 있다 | 단말 구현, 사업자 구성 | 공격자의 유도 능력과 단말·망 설정. 모든 단말에 보편적으로 성립하는 동작은 아니다 |
| 식별자 보호 설정 | Null 방식 SUCI에서는 SUPI의 보호 대상 부분이 평문이다. 비-Null SUCI에서는 보호 대상 부분이 암호화되지만 홈망 식별정보 등 일부 라우팅 정보는 평문으로 남는다. 4G 접속에서는 SUCI 보호가 적용되지 않고 IMSI가 평문으로 전송되는 절차가 있다 | 사업자 설정, 4G 규격의 절차 | [01-01 SUPI Exposure](01-01-SUPI_Exposure.md)의 노출 경로 조건 |

**4G와의 차이.** 4G에서는 유효한 임시 식별자가 없는 초기 접속에서 IMSI가 평문으로 노출될 수 있었다. 5G는 SUCI로 이를 줄였지만, 개별 기지국의 신원 확인과 방송 정보 보호는 여전히 연구·강화가 진행되는 영역이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 식별 정보 수집 시도 | 근처에서 가짜 기지국 운용 | 단말이 위장 셀을 선택하고, Null 방식이거나 4G 접속으로 이동하는 등 [01-01 SUPI Exposure](01-01-SUPI_Exposure.md)의 조건이 맞음 | 평문 영구 식별자. 비-Null SUCI이면 홈망 식별정보 등 라우팅 정보 |
| B. 접속 방해 | 근처에서 위장 셀 운용(무선 방해가 함께 쓰일 수도 있음) | 위장 셀이 접속 거부 메시지를 보내거나 필요한 응답을 하지 않거나, 정상 셀의 접속을 방해함 | 등록·접속 실패나 지연. 중단 시간은 단말 타이머, 셀 재선택·복귀 조건, 주변 정상 셀의 가용성(Availability)에 따라 다름 |
| C. 다른 접속 기술로의 유도 | 위장 셀 운용과 유도 능력 | 단말의 LTE 지원, 선택·재선택 조건, 망 구성이 맞음 | 4G 절차 적용(IMSI 노출 가능, 약한 보호 구성의 노출). 5G NSA는 LTE 앵커 구조라 따로 평가 |
| D. 접속 중계와 관찰 | 위장 셀과 실제 망 사이의 실시간 중계 능력. 피해 단말의 접속을 원격 단말을 거쳐 코어로 전달하는 인증 중계(Authentication Relay) 형태도 *TR 33.809*가 다룬다 | 단말이 접속하고 중계가 유지됨 | 보호 전의 평문 정보와 하위 계층 제어 정보를 관찰·삭제·변조·삽입·재생할 수 있다. 인증·보안 수립 뒤 보호된 메시지는 내용 열람과 임의 변조가 제한되지만, 공격자는 이를 수정 없이 중계하거나 전달을 막을 수 있고 전송 시점·길이·방향 같은 메타데이터를 관찰할 수 있다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant UE as 단말 UE
    participant FBS as 가짜 기지국
    participant GNB as 정상 기지국
    GNB-->>UE: 정상 셀 방송
    FBS-->>UE: 위장 셀 방송 (단말이 선택하는 조건)
    UE->>FBS: 접속 시도
    alt 접속 방해
        FBS-->>UE: 접속 거부 또는 무응답
        Note over UE: 정상 셀로 복귀하기 전까지 서비스 불가
    else 식별 정보 수집 시도
        FBS-->>UE: 식별 요청
        UE->>FBS: SUCI 또는 조건에 따른 평문 식별자
    else 다른 접속 기술 유도
        FBS-->>UE: 5G 접속 포기 유도
        Note over UE: 단말 조건이 맞으면 LTE로 이동
    end
```

텍스트 설명: 가짜 기지국이 정상 셀과 같은 방송을 하면 단말은 신호 품질과 우선순위 조건에 따라 위장 셀을 선택할 수 있다. 접속 이후 가짜 기지국은 접속을 거부하거나 응답하지 않아 서비스를 방해할 수 있고, 식별 정보를 요청하거나, 단말의 조건이 맞을 때 다른 접속 기술로 이동하도록 유도할 수 있다. 어떤 결과가 나오는지는 단말·망의 설정과 공격자의 능력에 달려 있다. 이 그림은 설명용 모델이다.

- 모든 시나리오는 **공격자가 무선 범위 안에서 위장 셀을 운용**해야 하고, 영향은 그 범위의 단말에 한정된다.
- 시나리오 A와 C의 식별자 노출 조건은 [01-01 SUPI Exposure](01-01-SUPI_Exposure.md)에서 자세히 다룬다. 이 문서는 같은 내용을 반복하지 않는다.
- 위장 셀의 구현 방법과 장비 설정은 이 문서에서 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 식별자, 단말 능력(UE Capability) 같은 초기 정보 노출 | 비-Null SUCI이면 영구 식별자 노출이 제한되지만 홈망 식별정보 등은 보인다. Null 방식·4G 접속·보호 전 평문 정보 요소가 대상 |
| 무결성(Integrity) | 위조된 방송 정보, 보호 전·예외 메시지의 변조·삽입 | NAS·RRC 무결성 보호가 활성화되고 Null 무결성 알고리즘(NIA0:Null Integrity Algorithm)을 쓰지 않으면 보호 메시지의 변조와 유효한 인증 없는 삽입은 탐지되고 재생 방지(Replay Protection)가 적용된다. 보안 수립 전 메시지, 규격상 예외 메시지, 무인증 긴급 세션(Unauthenticated Emergency Session)의 Null 무결성은 보호 범위가 다르다 |
| 가용성(Availability) | 위장 셀에 머무는 동안 서비스 중단, 정상 셀 접속 방해 | 단말의 재선택·복귀 조건에 따라 지속 시간이 다르다 |
| 프라이버시(Privacy) | 접속 시점·셀 정보·무선 측정치 등의 반복 관찰로 단말의 활동·위치 패턴 추정 | 같은 SUPI 노출이나 같은 임시 식별자의 반복 관찰은 연결 추적을 쉽게 한다. 식별자 재할당 여부와 무선·시간 메타데이터에 따라 추적 가능성이 달라진다 |

- 5G는 SUCI와 초기 NAS 메시지 보호 등으로 4G 대비 일부 식별정보 수집 위협을 완화한다. 그러나 Null 방식, 세대 간 이동(Inter-system Mobility), 보호 전 정보 같은 식별정보 관련 위험은 남아 있고, 가짜 기지국 위협에는 접속 방해, 다운그레이드, 인증 중계, 시스템 정보 조작, 측정 정보 오염, 메타데이터 관찰도 포함된다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 일반 상용 가입자에 비-Null SUCI 보호 방식 적용 | 표준 기능, 홈망 설정 | 식별자 수집의 가치를 낮춘다. 가짜 기지국의 유인 자체를 막지는 않는다 → [01-01 SUPI Exposure](01-01-SUPI_Exposure.md) |
| NAS·RRC 무결성 보호 적용과 Null 무결성 허용 예외 점검, NAS 암호화 사용 여부 점검 | 표준 요구와 사업자 설정 | NAS·RRC 무결성 보호는 규격 예외를 제외하면 원칙적으로 적용해야 하며, Null 무결성 알고리즘은 무인증 긴급 세션 등 규격이 허용한 조건에서만 쓴다. NAS 암호화는 사업자 설정에 따른 선택 사항이므로 무결성과 따로 점검한다. 보안 수립 이전 구간과 규격상 예외 메시지는 이 통제로 보호되지 않는다 |
| 방송 정보 보호와 셀 진위 검증 | *TR 33.809*가 연구한 후보 방안 | 방안마다 적용 절차와 필요한 UE·gNB 기능이 다르고 일부는 초기 등록 단계를 보호하지 않는다. 실제 효과는 표준 반영 여부, UE·gNB 지원, 사업자 배포에 달려 있다 |
| 단말의 접속 기술 설정 정책(예: 5G 우선, 4G 연동 점검) | 사업자·단말 구성 | 유도 가능성을 줄이지만 5G 우선 설정만으로 공격을 막지는 못한다. 4G를 무조건 차단하면 음영 지역(Coverage Hole)·이동성·긴급 서비스 등 서비스 연속성(Service Continuity)에 영향을 줄 수 있다 |
| 임시 식별자 재할당 준수 | 표준 요구와 운영 | 반복 관찰로 인한 추적 가능성을 줄인다 |

### 6.2 탐지

- 예상하지 못한 셀 식별자(PCI:Physical Cell Identity)·주파수 조합, 급격한 신호 변화 같은 무선 환경 이상을 모니터링한다.
- 단말의 측정 보고(Measurement Report)와 접속 실패·거부 패턴을 상관 분석(Correlation Analysis)해 위장 셀의 존재를 추정한다. *TS 33.501*은 단말 측정 보고를 활용한 네트워크 기반 가짜 기지국 탐지 방안을 정보성 부속서로 예시한다. 규범적 요구사항(Normative Requirement)이나 모든 단말·망에 의무화된 기능이 아니다.
- 특정 구역에서 단말이 짧은 시간에 반복해서 접속 이상을 보이는지 본다.
- 이 탐지들은 가짜 기지국이 있을 가능성을 알려 주는 단서이며, 각각 오탐(False Positive)이 있을 수 있다.

### 6.3 점검

- 점검은 가입자 프로파일의 SUCI 보호 방식, 단말의 접속 기술 설정 정책, 보호 없음 선택의 허용 조건, 탐지 체계의 운영 상태를 확인한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 무선 신호를 송신하는 시험은 해당 관할의 면허·허가 조건과 주변 서비스 영향을 따라야 하며, 가능하면 차폐된 시험 환경(Shielded Test Environment)에서 한다. 이 문서는 위장 셀의 운용 절차를 다루지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TR 33.809* | 가짜 기지국 위협과 대응 방안 연구(Study on 5G Security Enhancement against False Base Stations) |
| 3GPP | *3GPP TS 33.501* | SUCI 보호, 보안 모드, 정보성 부속서의 측정 보고 기반 탐지 |
| 3GPP | *3GPP TS 24.501*, *3GPP TS 24.301* | 5GS·EPS NAS의 식별·초기 메시지 절차 |
| 미국 | NIST CSWP 36A, NIST CSWP 36F(초안) | SUCI 식별자 보호(Protecting Subscriber Identifiers with SUCI), 초기 NAS 메시지 보안(Initial NAS Message Security) |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 가짜 기지국을 5G 위협의 한 항목으로 정리 |
| 논문 | P1 | 5G SA 공격 표면(Attack Surface) 조사에서 가짜 기지국 계열을 분석 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST 시리즈](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — 식별자 은폐의 원리
- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 보호 전 구간과 보안 수립
- [01-01 SUPI Exposure](01-01-SUPI_Exposure.md) — 식별자 노출 경로
- 01-02 IMSI/SUPI Catching — 이 문서에서 함께 다룸
- [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md) — 망 쪽 인터페이스를 속이는 위협. 01-06 Rogue gNB의 망 연결형
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TR 33.809*, *TS 33.501*, *TS 24.501*, *TS 24.301*.
- NIST, *CSWP 36A*, *CSWP 36F*. ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
