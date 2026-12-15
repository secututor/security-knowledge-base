# 03-07. RRC Manipulation (RRC 메시지 악용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

RRC Manipulation(RRC 메시지 악용)은 단말과 기지국 사이의 무선 자원 제어(RRC:Radio Resource Control) 메시지를 **위조하거나 악용해 연결을 끊거나, 재접속을 늦추거나, 무선 설정을 바꾸려는** 위협이다. RRC는 연결 설정(Connection Setup)·해제·재구성(Reconfiguration)·측정·이동성(Mobility)을 다루므로 이 메시지를 통제하면 단말의 무선 동작을 바꿀 수 있다. 접속 계층(AS) 보안이 활성화된 뒤의 RRC 메시지는 무결성(Integrity) 보호를 받으므로, 이 위협이 성립하는 곳은 **보안 활성화(Security Activation) 전의 메시지, 규격이 보호 없이 허용한 메시지, 침해된 기지국(Compromised gNB), 구현 결함(Implementation Flaw)**이다. 보안 활성화 전 메시지라도 그 내용을 단말이 모두 따르는 것은 아니다. 보안 활성화 전의 연결 해제 메시지(RRC Release Message)에서 단말은 대기 시간(Wait Time) 외의 정보를 무시한다.

- 이 문서는 03-07 RRC Manipulation과 함께 03-08 RRC Release Attack(연결 해제 반복), 03-09 RRC Reconfiguration Abuse(재구성 절차 악용)를 다룬다. 세 이슈는 **RRC 메시지로 단말의 무선 동작을 바꾸려는 위협**이라는 점이 같다.
- 가짜 기지국 일반과 단말 유인은 [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md), 세대 낮춤(Inter-RAT Downgrade)은 [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md), 랜덤 액세스 단계의 자원 고갈은 [03-05 PRACH Attack](03-05-PRACH_Attack.md), MAC 계층 제어 요소(MAC Control Element) 악용은 [03-10 MAC CE Abuse](03-10-MAC_CE_Abuse.md)에서 다룬다.
- 접속 계층 보안의 구조는 [NAS & Access Stratum Security 3.4 접속 계층 보안 모드 절차(AS Security Mode Command Procedure)](../../fundamentals/nas-access-stratum-security.md#34-접속-계층-보안-모드-절차)와 [3.6 보호 전 구간과 초기 메시지(Initial Message)](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)에 있다.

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
| 보안 활성화 전 RRC 메시지 | 연결 설정 요청(RRC Setup Request)·연결 설정·연결 거부(RRC Reject), 보안 활성화 전 연결 해제 | 접속 계층 보안이 켜지기 전에 오가는 메시지 |
| 연결 해제 메시지 | 연결 종료, 대기 시간, 다른 주파수·세대로의 안내 | 다른 주파수·세대 안내를 담을 수 있지만, 보안 활성화 전에 받은 해제에서 단말은 대기 시간 외의 정보를 무시한다 |
| 재구성 메시지 | 무선 베어러(Radio Bearer), 측정 설정(Measurement Configuration), 이동성 | 보안 활성화 이후에 쓰이며 무결성 보호를 받는다 |
| 측정 설정과 보고 | 어떤 셀을 측정·보고할지 | 이동성 결정의 입력 |
| 기지국 | RRC 메시지를 만드는 쪽 | 침해되면 정상 지위로 메시지를 보낸다 |

- 핵심 표면은 **단말이 무결성 확인 없이 따르는 RRC 메시지**와 **RRC 메시지를 정상 지위로 보낼 수 있는 침해된 기지국**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 보안 활성화 전 메시지 | 초기 연결 설정 요청·연결 설정·연결 거부와 보안 활성화 전에 받는 연결 해제는 접속 계층 보안이 켜지기 전에 오가므로 무결성 보호를 받지 못한다. 초기 보안 활성화 절차의 보안 모드 명령(Security Mode Command)과 성공한 보안 모드 완료(Security Mode Complete)는 무결성 보호가 적용되므로, 보안 활성화 전후의 모든 RRC 메시지가 무보호인 것은 아니다 | 표준 구조 | 공격자가 단말에 하향 메시지를 보낼 수 있는 위치(가짜 기지국 등) |
| 보안 활성화 전 해제·거부의 대기 시간 | 보안 활성화 전에 받은 연결 해제에서 단말은 대기 시간 외의 모든 정보를 무시하므로, 다른 주파수·세대 안내는 따르지 않는다. 연결 거부의 대기 시간은 단말의 재접속을 늦춘다 | 표준 구조(효과가 대기 시간으로 한정됨) | 단말이 보안 활성화 전 상태에서 위조 거부·해제를 받음 |
| 보안 활성화 이후 메시지의 보호 | 보안 활성화 이후의 RRC 시그널링은 RRC 규격이 명시한 예외 메시지를 제외하고 무결성 보호를 받아야 한다. 이를 무보호로 받아들이거나, 보안 활성화 전 해제의 안내 정보를 따르는 단말 구현은 규격을 벗어난다 | 구현 결함(규격 위반) | 해당 결함이 있는 단말과 위조 메시지 삽입 위치 |
| 무보호 무결성 알고리즘(Null Integrity Protection Algorithm) | 단말과 기지국은 무보호 알고리즘(NIA0)을 구현해야 하지만, 구현 의무가 일반 RRC 시그널링에서의 사용 허용을 뜻하지 않는다. NIA0은 미인증 긴급 세션(Unauthenticated Emergency Session) 예외에서만 허용되며, 그 지원이 규제상 요구되지 않는 배포에서는 기지국이 NIA0을 비활성화해야 한다. 범위 밖에서 선택되면 보호가 없다 | 규격 예외와 구성 오류 | 범위 밖에서 선택되는 구성 |
| 침해된 기지국 | 서비스 중인 기지국(Serving gNB)은 단말의 K_gNB에서 RRC 무결성 키를 파생해 쓰는 신뢰된 끝점이다. 침해되면 유효하게 보호된 악성 RRC 메시지를 만들 수 있다 | 구현·운영 | 기지국 장비·관리 접근의 침해([04-01](../04-gnb-interfaces/04-01-gNB_Impersonation.md)) |
| 재구성 처리 결함 | 단말이 비정상적인 재구성 값을 규격대로 거부하지 않거나, 처리 중 오류로 연결이 끊긴다 | 구현 결함 | 해당 결함과, 보호된 메시지를 보낼 수 있는 위치(침해된 기지국) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 보안 활성화 전 메시지는 연결을 시작하기 위한 표준 구조이며, 위반은 보호가 필요한 메시지를 무보호로 처리하는 구현과 NIA0의 범위 밖 사용이다.
- 보안 활성화 이후의 재구성 메시지를 외부 공격자가 무선 구간에서 **단순히 위조·변조하는 공격은 정상 무결성 검증을 통과하지 못한다**. 그래서 재구성 악용(03-09)은 **침해된 서비스 기지국(Serving gNB)**이나 **단말·기지국의 RRC 처리·무결성 검증 구현 결함**을 전제로 설명한다. 외부 공격자가 그런 구현 결함을 이용할 가능성은 배제되지 않는다.
- 보안 활성화 전 초기 RRC 메시지의 조작은 이와 다른 범주다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 보안 활성화 전 거부·해제 위조 | 가짜 기지국 등 하향 메시지 삽입 위치 | 단말이 연결 설정 단계(보안 활성화 전)에 있음 | 연결 실패, 대기 시간 지시에 따른 재접속 지연 |
| B. 다른 주파수·세대로 유도 시도 | 가짜 기지국 | 보안 활성화 전 해제의 안내 정보는 정상 단말이 무시하므로 이 경로로는 성립하지 않는다. 성립하려면 안내를 따르는 단말 구현 결함이 있거나, 가짜 셀이 단말의 셀 선택(Cell Selection)을 끌어오는 다른 경로([01-05](../01-ue-privacy/01-05-False_Base_Station.md))가 필요하다 | 결함이 있는 단말을 다른 주파수나 4G 셀로 보냄. 이후 공격([02-07](../02-auth-nas/02-07-NAS_Security_Downgrade.md))의 발판이 될 수 있다 |
| C. 반복 거부·해제 | 시나리오 A를 반복할 수 있는 위치 | 단말이 계속 같은 가짜 셀을 선택 | 지속적인 서비스 방해 |
| D. 보호된 메시지 위조 시도 | 하향 메시지 삽입 위치 | 단말이 보안 활성화 이후 메시지를 무보호로 받아들이는 구현 결함 | 결함에 따른 연결 해제·설정 변경. 정상 구현에서는 성립하지 않는다 |
| E. 침해된 기지국의 재구성 악용 | 서비스 중인 기지국의 장비·관리 접근 침해 | 침해된 기지국이 정상 키로 보호된 메시지를 만듦 | 측정·이동성 설정 변경, 연결 해제. 영향은 그 기지국이 서비스하는 단말에 한정 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant X as 가짜 기지국
    participant G as 정상 기지국
    U->>X: 연결 설정 요청
    X-->>U: 거부·해제 (보안 활성화 전)
    Note over U: 대기 시간만 적용<br/>다른 주파수·세대 안내는 무시
    Note over U,G: 정상 기지국과 보안 활성화 이후
    X->>U: 위조 재구성·해제
    Note over U: 무결성 검증 실패로 폐기
```

텍스트 설명: 단말이 가짜 기지국에 연결 설정을 요청하면, 가짜 기지국은 보안 활성화 전 단계의 거부·해제 메시지를 보낼 수 있다. 단말은 이 메시지의 무결성을 확인할 수 없지만, 보안 활성화 전 해제에서는 대기 시간 외의 정보를 무시하므로 효과는 연결 실패와 재접속 지연에 그친다. 정상 기지국과 접속 계층 보안이 활성화된 뒤에는 공격자가 재구성·해제 메시지를 위조해도 무결성 검증에 실패해 버려진다. 이 그림은 설명용 모델이며 실제 처리는 메시지 종류와 단말 상태에 따른다.

- 외부 공격자의 시나리오(A~D)는 **하향 메시지를 넣을 수 있는 위치**(대개 가짜 기지국)를 전제로 하고, E는 **기지국 침해**를 전제로 한다.
- 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 연결 실패·해제, 재접속 지연 | 보안 활성화 전 메시지이거나 구현 결함·기지국 침해인 경우에 한한다 |
| 보안 수준 | 다른 세대로 유도되면 그 세대의 보안 체계가 적용된다 | 보안 활성화 전 해제만으로는 성립하지 않는다. 단말 구현 결함, 다른 유도 경로, 침해된 기지국이 결합하는 경우 |
| 이동성·측정 | 측정·이동성 설정이 바뀌어 잘못된 셀로 이동할 수 있다 | 침해된 기지국인 경우 |
| 기밀성(Confidentiality) | 이 위협만으로 보호된 내용이 드러나지는 않는다 | 다른 경로와 결합하지 않는 한 |

- 영향의 크기는 **보안 활성화 여부와 공격자가 기지국을 침해했는지**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 보안 활성화 이후 RRC 무결성 보호와 단말의 무보호 거부 | 표준의 규범 요구(Normative Requirement) | 시나리오 D를 막는다. 단말 구현을 시험해야 한다 |
| 보안 활성화 전 해제의 대기 시간 외 정보 무시 | 표준의 규범 요구 | 시나리오 B의 직접 경로를 막는다. 단말 구현을 시험해야 한다 |
| NIA0의 규격 예외 밖 비활성화 | 표준 요구와 사업자 설정(Operator Configuration) | 접속 계층 무보호 협상을 막는다 |
| 가짜 기지국 대응 | 운영 통제와 연구 단계 방안 | 시나리오 A~C의 전제를 줄인다. 보안 활성화 전 메시지의 위조 자체는 규격상 남는다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| 단말의 세대 선택 정책 | 단말 설정과 사업자 정책 | 4G 셀로 이동할지를 제한할 수 있다. 서비스 연속성(Service Continuity)과 균형이 필요하다 |
| 기지국 장비·관리 접근 통제(Access Control) | 사업자 운영 | 시나리오 E를 줄인다 → [04-01](../04-gnb-interfaces/04-01-gNB_Impersonation.md) |

### 6.2 탐지

- 특정 지역에서 연결 설정 실패, 짧은 연결 뒤 해제, 다른 세대로의 이동이 몰리는지 본다.
- 기지국별 재구성·해제 메시지의 양과 종류가 평소와 다른지 본다(침해 탐지).

### 6.3 점검

- 단말이 보안 활성화 이후 RRC 메시지를 무보호로 받아들이지 않는지, 보안 활성화 전 해제의 대기 시간 외 정보를 무시하는지, NIA0이 범위 밖에서 선택되지 않는지, 기지국 관리 접근이 통제되는지를 시험·점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(보안 활성화 전 메시지)**와 **구현 결함·침해**를 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.331* | RRC 절차와 메시지 |
| 3GPP | *3GPP TS 33.501* | 접속 계층 보안, NIA0 예외 |
| 3GPP | *3GPP TR 33.809* | 가짜 기지국 대응 연구(연구 보고서(Technical Report)) |
| 미국 | NIST CSWP 36 | 5G 보안 기능 개요 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 무선 구간 위협 |
| 논문 | P1 | 5G SA 공격 조사(RRC 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 접속 계층 보안
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 가짜 기지국
- [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md) — 세대 낮춤
- [03-05 PRACH Attack](03-05-PRACH_Attack.md) — 접속 단계 자원 고갈
- [Security Risks 03. RAN](README.md)

## 출처

- 3GPP, *TS 38.331*, *TS 33.501*, *TR 33.809*.
- NIST CSWP 36, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
