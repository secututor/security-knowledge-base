# 03-05. PRACH Attack (랜덤 액세스·무선 자원 고갈)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

PRACH Attack(랜덤 액세스 공격)은 단말이 기지국에 처음 접근할 때 쓰는 **랜덤 액세스(Random Access) 절차와 그 뒤의 연결 설정(Connection Setup)을 대량으로 일으키거나 방해해, 기지국의 접속 자원을 소모시키는** 위협이다. 랜덤 액세스는 단말이 누구인지 확인하기 전에 일어나는 절차이므로 보안 보호가 없다. 공격자는 정상 단말처럼 접근 신호(Random Access Preamble)를 보내기만 해도 기지국이 응답하고 자원을 배정하게 만들 수 있다.

- 이 문서는 03-05 PRACH Attack과 함께 03-06 RACH Flooding(랜덤 액세스 요청 폭주), 03-15 Radio Resource Exhaustion(무선 자원 고갈)을 다룬다. 세 이슈는 **보안 이전 단계의 무선 접속 절차로 기지국 자원을 소모시키는 위협**이라는 점이 같다.
- 전파 자체를 방해하는 공격은 [03-01 RF Jamming](03-01-RF_Jamming.md), 연결 설정 이후의 RRC 메시지 악용은 [03-07 RRC Manipulation](03-07-RRC_Manipulation.md), 등록·인증 단계의 폭주는 [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md)에서 다룬다.
- 무선 구간의 보호 구조와 보호 전 구간은 [NAS & Access Stratum Security 3.6 보호 전 구간과 초기 메시지(Initial Message)](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 고갈이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 랜덤 액세스 채널(PRACH) | 접근 신호(프리앰블)를 받는 자원 | 셀이 정해 둔 시간·주파수 자원과 프리앰블 집합 |
| 랜덤 액세스 응답(Random Access Response) | 기지국의 응답과 상향 자원 배정(Uplink Grant) | 접근 신호마다 응답과 자원이 배정될 수 있다 |
| 연결 설정 요청(RRC Setup Request) 처리 | RRC(Radio Resource Control) 연결 설정 | 랜덤 액세스 뒤의 연결 요청과 단말 컨텍스트(UE Context) |
| 기지국의 동시 처리 용량 | 동시에 다룰 수 있는 접속·연결 수 | 고갈의 최종 대상 |
| 정상 단말의 접속 | 접속 성공률(Access Success Rate)과 지연 | 피해의 대상 |

- 핵심 표면은 **누가 보냈는지 확인하지 않고 처리해야 하는 접근 신호와 연결 요청**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 보안 이전 절차 | 랜덤 액세스와 RRC 연결 설정의 초기 단계는 단말의 망 컨텍스트 확인과 접속 계층 보안(Access Stratum (AS) Security) 활성화 전에 수행된다. 접속 계층 보안은 기지국이 코어망(Core Network)에서 단말 컨텍스트를 받은 뒤 활성화된다 | 표준 구조 | 공격자가 셀 범위에서 상향 신호를 보낼 수 있는 장비 |
| 경쟁 기반 접근(Contention-based Access) | 경쟁 기반 랜덤 액세스(CBRA:Contention-Based Random Access)에서는 여러 단말이 같은 자원이나 프리앰블을 고를 수 있어 충돌과 재시도가 생긴다. 공격자가 자원을 계속 차지하면 정상 단말의 충돌과 재시도가 늘어난다. 망이 단말에 전용 자원을 배정하는 비경쟁 기반 랜덤 액세스(CFRA:Contention-Free Random Access)는 별도 절차다 | 표준 구조 | 공격자가 프리앰블을 대량으로, 또는 정상 단말과 같은 시점에 보낼 수 있음 |
| 응답·자원 배정의 비용 | 접근 신호마다 기지국이 응답과 상향 자원을 배정하면, 연결 설정이 끝나지 않는 요청도 자원을 쓴다 | 구조적 특성 | 요청량이 처리 용량을 넘음 |
| 미완료 절차의 자원 소비 | 초기 접속 절차를 반복해 시작하고 완료하지 않으면 기지국의 처리 자원과 일시적 프로토콜 상태가 소비될 수 있다. 규격은 절차의 응답 대기와 타이머를 정하지만, 단말별 컨텍스트를 언제 얼마나 할당하고 언제 해제하는지는 기지국 구현과 절차 단계에 따라 다르다. 모든 미완료 요청이 같은 컨텍스트를 정해진 시간 동안 잡는다고 일반화할 수 없다 | 구조적 특성과 구현 | 공격자가 연결 설정을 중간에서 멈추는 요청을 반복 |
| 접속 제한 설정 | 셀의 접속 제한(접속 차단(Access Barring)), 백오프, 거부 시 대기 시간(Wait Time) 같은 수단이 설정되지 않거나 약하다 | 사업자 설정(Operator Configuration) | 해당 수단이 꺼져 있거나 기준이 느슨함 |
| 수단을 따르지 않는 장비 | 백오프 지시(Backoff Indicator), 연결 거부(RRC Reject)의 대기 시간, UAC는 규격을 따르는 단말의 재시도·접속을 제어하는 수단이다. 이를 무시하는 공격 장비의 송신을 직접 막지는 못한다 | 구조적 한계 | 공격 장비가 규격 동작을 따르지 않음 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 보안 이전 절차와 경쟁 기반 접근은 접속을 위한 표준 구조이며, 줄이는 것은 접속 제한 설정과 기지국 용량의 몫이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 접근 신호 폭주(Preamble Flooding) | 셀 범위에서 상향 신호를 보낼 수 있는 장비 | 공격 신호량이 랜덤 액세스 자원과 응답 처리 용량을 넘음 | 정상 단말의 충돌·재시도 증가, 접속 지연 |
| B. 중단된 연결 설정 반복 | 연결 설정 요청까지 진행할 수 있는 장비 | 기지국 구현이 완료되지 않는 요청에 처리 자원이나 상태를 일정 기간 할당 | 동시 처리 용량의 소모. 규모는 기지국 구현과 절차 단계에 따라 다르다 |
| C. 정상 단말과의 경쟁 방해 | 정상 단말의 접근 시점을 노려 같은 자원에 신호를 보낼 수 있는 장비 | 경쟁 기반 랜덤 액세스의 경쟁 해결(Contention Resolution) 단계에서 정상 단말이 반복적으로 밀림(연구 문헌 수준) | 특정 단말·영역의 접속 방해 |
| D. 다수 장비의 동원 | 감염되거나 공격자가 통제하는 다수 단말 | 정상 가입 단말이 많아 접속 제한로 구별하기 어려움 | 넓은 범위의 자원 고갈 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격 장비
    participant G as 기지국
    participant U as 정상 단말
    X->>G: 접근 신호 다수
    G-->>X: 응답과 상향 자원 배정
    X->>G: 연결 설정 요청 (완료하지 않음)
    Note over G: 처리 자원·상태 소비 (구현에 따라)
    U->>G: 접근 신호
    Note over G: 자원 부족·충돌로 지연
    G-->>U: 백오프 또는 거부·대기 지시(설정에 따라)
```

텍스트 설명: 공격 장비가 접근 신호를 대량으로 보내면 기지국은 응답과 상향 자원을 배정하고, 공격 장비가 연결 설정 요청을 완료하지 않으면 기지국의 처리 자원과 일시적 상태가 소비될 수 있으며, 그 크기와 유지 시간은 기지국 구현에 따른다. 그 사이 정상 단말의 접근 신호는 자원 부족과 충돌로 지연되고, 설정에 따라 백오프나 거부·대기 지시를 받는다. 이런 지시는 규격을 따르는 단말을 제어하며, 공격 장비는 따르지 않을 수 있다. 이 그림은 설명용 모델이며 실제 처리 방식은 기지국 구현과 셀 설정에 따른다.

- 모든 시나리오는 공격자가 **셀 범위 안에서 상향 신호를 보낼 수 있는 장비**를 갖는 것을 전제로 한다. 전파 사용은 각국 전파법의 규제를 받는다.
- 이 문서는 신호 생성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 셀의 정상 단말 접속이 지연·실패한다 | 공격 신호량이 처리 용량과 접속 제한 효과를 넘는 경우에 한한다 |
| 영향 범위 | 해당 셀 또는 인접 셀(Neighbour Cell)에 한정된다 | 공격 장비의 위치와 출력에 따라 다르다 |
| 기밀성(Confidentiality)·무결성(Integrity) | 이 위협만으로 가입자 정보가 드러나거나 바뀌지는 않는다 | 보안 이전 절차의 자원 소모이므로 |

- 영향의 크기는 **공격 장비의 수와 위치, 셀의 접속 제한 설정, 기지국 용량**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 접속 제한(UAC:Unified Access Control의 접속 차단) | 표준이 정의한 수단, 기준은 사업자 설정 | 규격을 따르는 단말이 셀이 알린 파라미터와 자기 접속 유형에 따라 접속 시도 여부를 판단하게 한다. 이를 무시하는 공격 장비의 송신을 직접 막지는 못하지만, 정상 단말의 접속 부하를 줄여 셀의 여유를 늘린다 |
| 랜덤 액세스 응답의 백오프 지시, 연결 거부 시 대기 시간 | 표준이 정의한 수단, 적용은 사업자 설정 | 백오프 지시는 랜덤 액세스 재시도를, 대기 시간은 연결 재시도를 늦춘다. 정상 단말의 재시도 폭주를 줄이지만 공격 장비는 따르지 않을 수 있다 |
| 랜덤 액세스 자원 구성(PRACH Configuration)과 용량 계획(Capacity Planning) | 사업자 운영 | 폭주를 견디는 여유를 늘린다 |
| 완료되지 않는 절차의 빠른 정리 | 구현·운영 | 시나리오 B의 자원 소비 시간을 줄인다. 정상 단말의 느린 접속과 균형이 필요하다 |
| 간섭·이상 신호 탐지와 규제 집행 협조 | 사업자 운영과 당국 | 공격 장비 위치를 찾아 제거한다. 집행 권한은 당국에 있다 |

### 6.2 탐지

- 셀별 접근 신호 수, 응답 대비 연결 완료 비율, 연결 설정 실패율을 보고 급변을 감시한다.
- 연결 완료 없이 끝나는 요청이 몰리면 시나리오 B를 의심한다.

### 6.3 점검

- 셀의 접속 제한·백오프·거부 대기 설정, 완료되지 않는 절차의 자원 정리 방식, 랜덤 액세스 자원 구성을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(보안 이전 절차)**와 **사업자 설정(접속 제한)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.321* | 랜덤 액세스 절차와 백오프 |
| 3GPP | *3GPP TS 38.331* | RRC 연결 설정·거부, 접속 제한 정보 |
| 3GPP | *3GPP TS 38.211*, *3GPP TS 38.300* | 랜덤 액세스 채널 구조, NR 전체 설명 |
| 미국 | CISA·NSA 5G 자료 | 5G 인프라 서비스 거부 위협 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 무선 구간 서비스 거부 정리 |
| 논문 | P1 | 5G SA 공격 조사(RAN 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 보호 전 구간
- [03-01 RF Jamming](03-01-RF_Jamming.md) — 전파 방해(Radio Jamming)
- [03-07 RRC Manipulation](03-07-RRC_Manipulation.md) — 연결 설정 이후의 RRC 악용
- [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md) — 등록·인증 폭주
- [Security Risks 03. RAN](README.md)

## 출처

- 3GPP, *TS 38.321*, *TS 38.331*, *TS 38.211*, *TS 38.300*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
