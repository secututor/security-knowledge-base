# 01-01. SUPI Exposure (SUPI 노출)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

SUPI Exposure는 5G 가입자의 영구 식별자인 **SUPI(Subscription Permanent Identifier)** 가 무선 구간(Radio Interface)이나 망 안의 시스템에서 허가되지 않은 쪽에 알려지는 문제다. SUPI는 4G의 IMSI(International Mobile Subscriber Identity)에 대응하는 식별자이고 가입자에게 하나가 할당된다. 5G는 단말이 SUPI를 평문으로 보내지 않고, 공개키로 은폐한 **SUCI(Subscription Concealed Identifier)** 로 보내도록 설계했다. 보호 구조의 원리는 [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md)에 있고, 이 문서는 그 구조가 **어디서 약해지는가**를 다룬다.

- SUPI가 노출되어도 가입자 키(Subscriber Key)가 유출되는 것은 아니다. 인증의 신뢰 기반은 식별자가 아니라 USIM(Universal Subscriber Identity Module)과 홈망(Home Network)이 공유하는 가입자 키다.
- 그러나 SUPI는 쉽게 바뀌지 않는 식별자라서, 한 번 알려지면 이후 위치·이동 추적과 표적을 정한 공격(Targeted Attack)의 입력으로 계속 쓰일 수 있다.
- 노출은 크게 세 경로에서 생긴다: SUCI가 은폐되지 않는 설정(Null 방식(Null Scheme)), 5G가 아닌 접속(4G) 경로, 망 안에서 SUPI를 처리하는 시스템(로그·분석)이다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 노출 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 노출이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 노출되는 것 | 설명 |
|------|-------------|------|
| 무선 구간(단말–기지국) | SUCI 또는 평문 식별자 | 접속 초기 단계는 보안 컨텍스트가 만들어지기 전이라 일부 정보가 평문으로 오간다 |
| 단말의 SUCI 설정 | 보호 방식(Protection Scheme) 선택 | 홈망 공개키(Home Network Public Key)·보호 방식 설정이 은폐 여부를 정한다 |
| 홈망의 가입자 프로파일·공개키 프로비저닝 | 보호 방식, 공개키 | 잘못 설정되면 은폐가 꺼지거나 복원이 실패한다 |
| 4G 접속 경로 | IMSI | 5G의 SUCI 체계가 아니라 4G의 식별 절차(Identification Procedure)가 적용된다 |
| 망 안 시스템(로그·분석·고객 지원) | 복원된 SUPI | 코어에서 SUPI를 처리하는 것은 정상이지만, 필요 없는 곳에 복제되면 노출 면이 된다 |

- 노출 대상의 핵심은 **SUCI가 만들어지고 전송되는 초기 접속 구간**과 **복원된 SUPI를 다루는 망 안 시스템**이다.
- SUCI에서 홈망 식별자(Home Network Identifier)와 라우팅 지시자(Routing Indicator)는 라우팅에 필요해 평문으로 남는다. 이는 "어느 사업자의 가입자인가"를 드러내지만 SUPI 노출은 아니다([Subscriber Identity & Privacy 3.1 SUCI의 구성](../../fundamentals/subscriber-identity-privacy.md#31-suci의-구성)).

## 3. 취약점 (Why possible)

노출 경로마다 원인의 성격이 다르다. 표준이 허용한 선택, 사업자 설정, 구현·운영을 구분해서 본다.

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| Null 방식 | SUCI의 보호 방식으로 은폐하지 않는 Null 방식이 정의되어 있다. Null 방식은 SUCI 형식을 쓰지만 SUPI를 은폐하지 않으며 방식 출력(Scheme Output)에 가입자 식별 부분이 평문으로 들어간다 | 표준 기능이며 사용 조건은 규격이 정한다. 일반 상용 가입자에게 쓰는 것은 규격 위반은 아니지만 SUPI 보호가 없어 프라이버시 보호가 약해지며, 보안 권고·사업자 정책에서 벗어난 설정으로 본다([10-05 5G Security Misconfiguration 3. 취약점 (Why possible)](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md#3-취약점-why-possible)의 ③ 분류) | UE는 ① 홈망이 Null 방식을 쓰도록 설정한 경우(사업자 설정), ② 홈망 공개키가 프로비저닝되지 않은 경우(프로비저닝), ③ 선택한 PLMN(Public Land Mobile Network)에 대한 5G-GUTI가 없는 상태의 비인증 긴급 세션(규격상 예외)에서 Null 방식으로 SUCI를 만든다. ①·②는 홈망의 설정·프로비저닝 책임과 이어지고, ③은 사업자 설정 오류가 아니다 |
| 공개키·프로파일 설정 | UE에 프로비저닝된 홈망 공개키와 홈망 SIDF의 개인키가 짝을 이루지 않거나, 키 식별자(Home Network Public Key Identifier)·보호 방식 설정이 맞지 않는다 | 사업자 운영·프로비저닝 | 공개키가 프로비저닝되지 않으면 규격상 Null 방식이 쓰일 수 있다. 키가 있으나 잘못 설정된 경우는 자동으로 Null 방식이 되는 것이 아니라 SUCI 복원이나 후속 등록·인증 실패로 나타날 수 있다 |
| 4G 접속 | 4G EPS(Evolved Packet System) 접속에는 5G의 SUCI 보호가 적용되지 않는다. UE가 유효한 GUTI(Globally Unique Temporary Identity)를 갖지 않으면 Attach Request에 IMSI를 직접 포함할 수 있고, 임시 식별자를 제시했으나 MME(Mobility Management Entity)가 가입자를 확인하지 못하면 식별 절차로 IMSI를 요청할 수 있다. NAS 보안이 설정되기 전의 이 구간에서 IMSI가 평문으로 노출될 수 있다 | 4G EPS 규격의 절차 | 단말이 LTE 셀에 접속하는 상황(연동·이동 구성, 공격자의 유도 등). 유효한 GUTI로 접속하면 IMSI가 항상 노출되는 것은 아니다 |
| 가짜 기지국(False Base Station) | UE는 초기 접속 전에 개별 기지국의 신원을 상호 인증(Mutual Authentication)하는 절차를 수행하지 않는다. 5G의 가입자 인증은 홈망과 UE 사이의 인증이며, 접속을 제공하는 개별 기지국의 신원을 직접 인증하는 것과 다르다 | 접속 구조의 특성 | 공격자가 단말 근처에서 가짜 기지국을 운용할 수 있고 단말이 그 셀을 선택한다. 이것만으로 SUPI가 얻어지지는 않으며 위의 Null 방식·4G 경로 같은 추가 조건이 필요하다 |
| 망 안 복제(Internal Copies within the Network) | 복원된 SUPI가 업무상 필요하지 않은 로그·분석·지원 시스템에 평문으로 쌓인다 | 구현·운영(사업자 내부의 데이터 처리·접근 통제(Access Control) 문제) | 해당 시스템에 평문 SUPI가 보관되어 있고 공격자가 그 데이터에 접근할 수 있음 |

**4G와의 차이.** 4G에서는 유효한 임시 식별자가 없는 초기 접속 같은 상황에서 IMSI가 평문으로 노출될 수 있었다. 5G는 이를 SUCI로 줄이도록 설계했다. 다만 위 표처럼 Null 방식, 4G 접속, 망 안 복제가 남기 때문에 5G 표준이 있다고 해서 모든 가입자가 보호되는 것은 아니다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 무선 구간 수동 관찰(Passive Observation) | 단말 근처의 무선 수신 능력 | 대상 단말이 Null 방식 SUCI를 보냄 | 평문 가입자 식별 부분(IMSI 형식 SUPI에서는 MSIN). 평문 홈망 식별 정보와 결합해 SUPI를 구성할 수 있다 |
| B. 가짜 기지국 유인 | 근처에서 가짜 기지국 운용 | 단말이 그 셀을 선택하고, ① Null 방식이거나 ② LTE로 이동한 뒤 4G의 IMSI 식별 절차가 일어남. 5G SA(Standalone) 단말이 LTE로 가려면 단말의 LTE 지원, RAT(Radio Access Technology) 선택·재선택 조건, 망 구성, 공격자의 유도 능력이 맞아야 하며 모든 단말에 보편적으로 성립하는 동작은 아니다. 5G NSA(Non-Standalone)는 LTE를 앵커로 쓰는 구조라 따로 평가한다 | 평문 영구 식별자(Null 방식의 가입자 식별 부분 또는 IMSI) |
| C. 망 안 시스템 접근 | 로그·분석 시스템에 대한 권한(내부자 또는 침해 후) | 평문 SUPI가 해당 시스템에 보관되어 있고 공격자가 그 데이터에 접근할 수 있음 | 접근한 범위에 저장된 가입자의 SUPI(계정 권한·접근 통제·보유 기간에 따라 범위가 다름) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant UE as 단말 UE
    participant FBS as 가짜 기지국
    Note over FBS: 공격자가 가짜 기지국 운용
    UE->>FBS: 셀 선택·접속 시도
    FBS-->>UE: 식별 요청
    alt 비-Null 방식 SUCI
        UE->>FBS: SUCI (가입자 식별 부분은 은폐)
        Note over FBS: 홈망 식별 정보만 보임
    else Null 방식 또는 4G 접속
        UE->>FBS: 평문 식별자 (가입자 식별 부분 또는 IMSI)
        Note over FBS: 영구 식별자 수집
    end
```

텍스트 설명: 공격자가 가짜 기지국으로 단말의 접속을 유도하고 식별 정보를 요청한다. 비-Null 방식 SUCI를 쓰는 단말은 가입자 식별 부분이 은폐된 값으로 응답하므로 영구 식별자를 얻기 어렵다. Null 방식이거나 단말이 4G로 접속한 경우에는 평문 식별자가 노출될 수 있다. 이 그림은 시나리오 B의 설명용 모델이다.

- 시나리오 A와 B는 **공격자가 무선 범위 안에 있어야** 하고, 영향은 해당 조건의 단말·가입자에 한정된다.
- 시나리오 C는 무선과 무관하며 영향 범위가 한 번에 넓다. 접근 권한 통제와 로그 설계의 문제다.
- 공격자가 SUPI를 얻은 뒤 하는 일(위치 추정, 특정 가입자를 겨냥한 후속 시도)은 별도의 조건이 필요하며, 이 문서는 노출 자체까지를 다룬다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 영구 가입자 식별자 노출 → 가입자 구독 식별정보 유출. 사업자 가입자 정보나 외부 데이터와 결합되면 실제 가입자 신원 식별로 이어질 수 있다 | 노출 경로에 해당하는 가입자·단말에 한정(시나리오 C는 접근한 범위) |
| 프라이버시(Privacy) | 동일한 값이 노출되면 반복 관찰 결과를 연결할 수 있고, 관찰 시점·셀 정보와 결합하면 이동·체류 패턴을 추정할 수 있다 | Null 방식 SUCI나 4G의 평문 IMSI가 반복 관찰되는 경우. 실제 추적에는 반복 관찰과 위치·시간 정보의 확보가 필요하다. 비-Null 방식 SUCI는 계산마다 새 임시 키(Ephemeral Key)를 쓰므로 반복 관찰로 같은 SUPI를 직접 확인하기 어렵다(규격은 일정 조건에서 저장된 SUCI 재사용을 허용) |
| 무결성(Integrity)·가용성(Availability) | 식별자를 알게 된 공격자가 특정 가입자를 겨냥한 후속 시도를 준비할 수 있음 | 후속 공격의 성립은 별도 조건에 달려 있다 |

- SUPI 노출은 **가입자 키 유출이나 인증 우회와는 다른 문제**다. SUPI는 가입자를 식별하는 값이고 장기 비밀키(Long-term Key) K는 별도 정보로 변조 방지 보안 하드웨어(Tamper-resistant Secure Hardware)에서 보호된다. SUPI를 안다는 사실만으로 K가 드러나거나, 인증 응답(Authentication Response)을 위조하거나, 인증을 우회하거나, 계정·세션을 직접 탈취할 수 있는 것은 아니다. 다만 식별정보가 다른 데이터와 결합되면 추적과 표적형 공격(Targeted Attack)에 쓰일 수 있어 가볍게 볼 문제는 아니다.
- 영구 식별자는 임시 식별자와 달리 갱신으로 무효화되지 않는다. 그래서 노출의 영향이 오래 갈 수 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 일반 상용 가입자에 비-Null 보호 방식(Profile A·B 등) 적용 | 표준이 정의한 기능, 홈망 설정·보안 정책(Security Policy) | 홈망 공개키·키 식별자·보호 방식이 USIM에 올바르게 프로비저닝되고 홈망 SIDF의 개인키·처리 설정과 맞아야 한다. 표준이 일반 상용 가입자에게 특정 프로파일 적용을 의무화하는 것은 아니며 Profile A·B 선택은 홈망의 운영 결정이다. Null 방식은 규격 예외 조건과 사업자 설정을 구분해 관리한다 |
| 공개키·키 식별자·보호 방식의 일관성 검증, 키 교체(Key Rotation) 절차 | 사업자 운영 | 단말과 홈망 SIDF(Subscription Identifier De-concealing Function)의 프로파일이 같아야 한다 |
| 4G 연동 구성 점검 | 사업자 운영 | 4G 접속에는 5G의 SUCI 보호가 적용되지 않는다. 유효한 GUTI 사용 여부와 식별 절차 조건에 따라 노출 여부가 달라지므로, 5G SA뿐 아니라 LTE 연동·NSA 구조의 식별정보 처리 경로를 별도로 점검한다 |
| 망 안 시스템에서 식별정보 최소화(수집 제한, 마스킹, 가명 처리(Pseudonymization), 접근 통제(Access Control), 보유 기간 제한) | 사업자 운영 | 업무상 필요한 곳에서는 복원된 SUPI를 처리해야 한다. 필요 없는 곳으로 복제하지 않는 것이 목표다 |
| 임시 식별자 재할당(초기 등록(Initial Registration)·이동 등록 갱신(Mobility Registration Update)·페이징 응답 시 서비스 요청(Service Request)에서는 재할당 요구, 주기적 등록 갱신(Periodic Registration Update)에서는 권고) | 표준 요구(shall)와 권고(should), 추가 재할당은 구현 선택 | 임시 식별자의 장기 연결 가능성을 줄이는 통제이며 SUPI 노출 자체를 막지는 않는다 → [01-07 Temporary Identity Tracking](01-07-Temporary_Identity_Tracking.md) |

### 6.2 탐지

- 홈망에서 Null 방식 SUCI를 수신하는 비율과 대상 가입자를 관찰해 설정 오류를 일찍 찾는다.
- 비정상 식별 요청 패턴과 셀 환경 이상을 모니터링해 가짜 기지국 유인 시도를 찾는다 → [01-05 False Base Station](01-05-False_Base_Station.md).
- 식별정보가 쌓이는 시스템에 대한 접근 기록을 점검한다.

### 6.3 점검

- 가입자 프로파일의 보호 방식, 홈망 공개키 프로비저닝 상태, 4G 연동 구성, 로그·분석 시스템의 식별정보 보관 현황을 점검한다. 방법은 [5G Security in Practice 3.4 발견사항 정리 예](../../fundamentals/5g-security-in-practice.md#34-발견사항-정리-예)에 있다.
- 점검은 **표준이 요구하는 것**과 **사업자가 정한 정책**을 나눠 적는다. Null 방식은 규격이 정한 조건에서 허용되므로 모든 사용을 "표준 위반"으로 보고하지 않는다. 일반 상용 가입자에게 설정된 경우를 보안 정책에 어긋나는 후보로 보고, 비인증 긴급 세션 같은 규격 예외와 구분한다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | SUCI 은폐·복원 절차와 보호 방식 |
| 3GPP | *3GPP TS 23.003* | SUPI·SUCI 형식 |
| 3GPP | *3GPP TS 24.501* | 5GS NAS에서의 식별자 교환 |
| 3GPP | *3GPP TS 24.301* | 4G EPS의 Attach·식별 절차 |
| 3GPP | *3GPP TR 33.809* | 가짜 기지국 위협 연구(Study on 5G Security Enhancement against False Base Stations) |
| 미국 | NIST CSWP 36A, NIST CSWP 36F(초안) | SUCI를 통한 식별자 보호(Protecting Subscriber Identifiers with SUCI), 초기 NAS 메시지 보안(Initial NAS Message Security) |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 식별자 노출·추적을 5G 위협의 한 항목으로 정리 |
| 논문 | P1, P2 | 5G SA 공격 표면(Attack Surface) 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST 시리즈](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — 식별자 은폐의 원리
- [01-02 IMSI/SUPI Catching](01-05-False_Base_Station.md) — False Base Station 문서에서 함께 다룬다
- [01-05 False Base Station](01-05-False_Base_Station.md)
- 01-03 SUCI Null Scheme, 01-04 SUCI Misconfiguration — 이 문서에서 함께 다룬다([이슈 카탈로그](README.md))
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 23.003*, *TS 24.501*, *TS 24.301*, *TR 33.809*.
- NIST, *CSWP 36A*, *CSWP 36F*. ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
