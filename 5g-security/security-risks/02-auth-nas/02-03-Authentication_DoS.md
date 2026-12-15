# 02-03. Authentication DoS (인증·등록 시그널링 폭주)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

Authentication DoS(인증 서비스 거부)는 **인증·등록·서비스 요청(Service Request) 같은 NAS 절차를 대량으로 일으켜 AMF(Access and Mobility Management Function), AUSF(Authentication Server Function), UDM(Unified Data Management)의 처리 자원을 소모시키는** 위협이다. 이 절차들은 가입자를 확인하기 전에 시작되어야 하므로, 정상 자격 증명(Credential)이 없는 요청도 망이 일정 단계까지 처리한다. 특히 SUCI(Subscription Concealed Identifier)로 시작하는 등록은 홈망(Home Network)이 은폐된 식별자를 복원하는 계산을 해야 하므로, 요청 하나가 서빙망(Serving Network)에서 홈망까지 여러 기능의 작업을 일으킨다.

- 이 문서는 02-03 Authentication DoS와 함께 02-08 Registration Request Flooding(등록 요청 폭주), 02-10 Service Request Abuse(서비스 요청 반복)를 다룬다. 세 이슈는 **단말 쪽에서 시작하는 NAS 절차로 코어의 처리 자원을 소모시키는 위협**이라는 점이 같다.
- 코어 기능 자체를 대상으로 한 서비스 거부(망 안쪽에서의 공격 포함)는 [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md), 기지국–AMF 시그널링 폭주는 [04-02 NGAP Flooding](../04-gnb-interfaces/04-02-NGAP_Flooding.md), 무선 접속 단계의 자원 고갈은 [03-05 PRACH Attack](../03-ran-security/03-05-PRACH_Attack.md)에서 다룬다.
- 인증과 식별자 복원의 구조는 [5G Authentication 2.3 5G-AKA의 흐름](../../fundamentals/authentication.md#23-5g-aka의-흐름)과 [Subscriber Identity & Privacy 2.2 SUCI 만들기와 복원](../../fundamentals/subscriber-identity-privacy.md#22-suci-만들기와-복원)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 폭주가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| AMF | 등록·서비스 요청 처리, NAS 상태 관리 | 단말 요청을 가장 먼저 받는 코어 기능 |
| AUSF·UDM | 인증 처리, 인증 벡터(AV:Authentication Vector) 생성 | 인증 요청마다 홈망 쪽 작업이 생긴다 |
| SUCI 복원 기능(SIDF:Subscription Identifier De-concealing Function) | 은폐 식별자의 복호화 | 공개키 기반 계산이 필요하다 |
| 서빙망–홈망 경로 | 로밍 시그널링 | 로밍 단말의 인증은 사업자 경계를 넘는다 |
| 기지국·무선 자원 | 연결 설정(Connection Establishment) | 요청마다 무선 연결이 필요하다 |
| 정상 가입자의 서비스 | 등록·접속 성공률 | 자원이 소모되면 정상 요청이 지연·거부된다 |

- 핵심 표면은 **가입자 확인 전에 처리되어야 하는 절차**다. 망은 요청이 정상인지 알기 전에 일정량의 작업을 해야 한다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 인증 전 처리 비용 | 등록 요청은 가입자 확인 전에 받아들여 인증 절차를 시작해야 한다 | 표준이 허용한 구조 | 공격자가 망에 등록 요청을 보낼 수 있음(무선 접속 또는 비3GPP 접속 경로) |
| SUCI 복원 비용 | 공개키 보호 방식(Profile A·B)의 SUCI가 인증 절차에 전달되면 UDM이 SIDF를 불러 복원한다. 형식이 맞으면 가입자가 존재하지 않아도 복원과 가입자 조회가 일어날 수 있고, 형식이 틀리면 해석 단계에서 오류가 날 수 있다. Null 방식 SUCI는 공개키 복호화가 없다. SUCI는 식별자 은폐 수단이지 인증 증명이 아니므로 임의로 만든 SUCI로 인증을 통과할 수는 없다 | 표준 구조 | 공격자가 형식이 맞는 SUCI를 대량으로 만들 수 있고, 요청이 인증 절차까지 도달해 홈망 처리 자원을 실제로 소모하며, 요청 제한·과부하 제어(Overload Control)의 효과를 넘는 양이어야 함 |
| 처리 경로의 증폭 | 서빙망의 요청 하나가 AUSF·UDM 작업과 로밍 시그널링을 일으킨다 | 구조적 특성 | 요청이 서빙망 단계에서 걸러지지 않음 |
| 반복 요청의 제한 부족 | 같은 단말이나 같은 출처의 반복 요청을 제한하는 혼잡 제어(Congestion Control)·백오프가 설정되지 않거나 약하다 | 사업자 설정·구현 | 혼잡 제어 기능이 꺼져 있거나 기준이 느슨함 |
| 서비스 요청의 반복 | 등록된 단말이 서비스 요청을 반복하면 NAS 처리, 연결 복구, 세션 관련 처리가 반복된다. 서비스 요청은 일반적으로 기존 보안 컨텍스트로 무결성(Integrity) 보호되므로, 자격 증명이 없는 공격자가 유효한 서비스 요청을 마음대로 위조할 수는 없다 | 구조와 단말 동작 | 공격자가 유효한 가입·보안 컨텍스트를 가진 단말(또는 다수의 단말)을 통제 |
| 다수 단말의 동원 | 감염되거나 공격자가 통제하는 다수 단말이 동시에 요청한다 | 운영 환경 | 공격자가 다수 단말·가입을 통제 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 인증 전 처리와 SUCI 복원은 프라이버시 보호와 접속을 위해 표준이 허용한 구조이며, 서비스 거부를 줄이는 것은 혼잡 제어·용량·운영 통제의 몫이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 위조 SUCI 등록 폭주(Registration Flooding with Forged SUCIs) | 망에 등록 요청을 보낼 수 있는 장비 다수 또는 고속 요청 능력 | 요청이 서빙망에서 걸러지지 않고 홈망 복원·인증 단계까지 진행되며, 요청량이 처리 용량과 혼잡 제어 효과를 넘음. 복호화가 일어난다는 것과 인증 기능이 서비스 거부 상태에 빠진다는 것은 다른 주장이다 | AMF·AUSF·UDM·SIDF 자원 소모. 위조 SUCI는 복원·인증에서 실패하므로 접속을 얻지는 못한다 |
| B. 인증 단계 반복 | 정상 가입 다수 또는 인증 실패를 반복 유도할 수 있는 위치 | 인증 실패 후 재시도 제한이 약함 | 인증 처리 자원과 홈망 시그널링 소모 |
| C. 서비스 요청 반복 | 유효한 가입·보안 컨텍스트를 가진 단말 다수를 통제(감염 단말 등) | 서비스 요청 빈도 제한·혼잡 제어가 약함 | AMF와 기지국의 연결 처리 자원 소모 |
| D. 로밍 경계 부담 | 방문망(Visited Network)에서 다수 요청 | 방문망이 요청을 걸러내지 않고 홈망으로 전달 | 사업자 사이 시그널링과 홈망 자원 소모 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    X["다수의 요청<br>(위조 SUCI 또는 다수 단말)"]
    G["기지국"]
    A["AMF"]
    H["AUSF·UDM·SIDF"]
    X -->|"연결 설정"| G
    G -->|"등록·서비스 요청"| A
    A -->|"인증 요청"| H
    A -.->|"혼잡 제어·백오프로 일부 거부"| X
```

텍스트 설명: 다수의 요청은 기지국의 연결 설정을 거쳐 AMF에 등록·서비스 요청으로 도착하고, AMF는 인증을 위해 홈망의 AUSF·UDM·SIDF에 작업을 요청한다. 요청 하나가 여러 기능의 작업으로 이어지므로 걸러지지 않으면 부담이 뒤쪽으로 커진다. AMF가 혼잡 제어와 백오프로 요청을 거부하면 일부 부담이 앞단에서 멈춘다. 이 그림은 설명용 모델이며 실제 거부 지점과 방식은 구성에 따라 다르다.

- 시나리오 A는 접속을 얻는 공격이 아니라 **처리 비용을 쓰게 만드는 공격**이다. 위조 SUCI로는 인증을 통과할 수 없다.
- 이 문서는 요청 생성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 정상 가입자의 등록·서비스 요청이 지연되거나 거부될 수 있다 | 요청량이 처리 용량과 혼잡 제어 기준을 넘는 경우에 한한다 |
| 홈망 부담 | 인증·복원 작업이 홈망에 몰린다 | 요청이 서빙망에서 걸러지지 않는 경우 |
| 사업자 간 영향 | 로밍 시그널링이 늘어 파트너 망에도 부담을 준다 | 로밍 요청인 경우 |
| 기밀성(Confidentiality)·무결성(Integrity) | 이 위협만으로 가입자 정보가 드러나거나 바뀌지는 않는다 | 다른 경로와 결합하지 않는 한 |

- 영향의 크기는 **요청량, 처리 용량, 혼잡 제어가 걸러내는 단계**에 달려 있다. 걸러내는 지점이 앞단일수록 뒤쪽 부담이 줄어든다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| NAS 수준 혼잡 제어와 백오프(혼잡 원인값(Congestion Cause Value)과 함께 재시도 대기 타이머(Back-off Timer)를 지시하는 등록·서비스 거부(Registration Reject / Service Reject)) | 표준이 정의한 수단, 적용 기준은 사업자 설정 | 반복 요청의 부담을 줄인다. 긴급 서비스(Emergency Services)·고우선순위 접근(High Priority Access) 등에는 규격상 예외가 있다. 공격자가 백오프를 따르지 않는 장비를 쓰면 무선·연결 단계의 부담은 남는다 |
| AMF의 과부하 시 기지국에 대한 부하 제어(NGAP 과부하 시작 지시(Overload Start)) | 표준이 정의한 수단 | NAS 수준 혼잡 제어와 별개로, 기지국이 해당 AMF로 보내는 시그널링을 줄이게 한다 → [04-02](../04-gnb-interfaces/04-02-NGAP_Flooding.md) |
| 처리 용량과 SUCI 복원 처리량 확보 | 사업자 운영 | 폭주를 견디는 여유를 늘린다. 비용이 따른다 |
| 반복 실패 출처의 제한(가입·장비·위치 단위) | 사업자 운영 | 시나리오 B·C를 줄인다. 정상 단말의 일시 장애와 구별하는 기준이 필요하다 |
| 로밍 경계에서의 요청 속도 제한(Request Rate Limiting) | 사업자 운영과 파트너 협의 | 시나리오 D를 줄인다 → [SBA & Network Domain Security 3.5 로밍 경계 SEPP](../../fundamentals/sba-network-domain-security.md#35-로밍-경계-sepp) |

### 6.2 탐지

- 등록·인증 요청 수, SUCI 복원 실패율, 인증 실패율, 서비스 요청 빈도를 기지국·지역·가입 단위로 보고 급변을 감시한다.
- 존재하지 않는 가입자의 SUCI가 몰리면 위조 SUCI 폭주를 의심한다.

### 6.3 점검

- 혼잡 제어·백오프 기준, 과부하 시 동작, SUCI 복원 처리량, 로밍 경계의 속도 제한을 점검하고 부하 시험(Load Testing)으로 확인한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 허용한 인증 전 처리**와 **사업자의 용량·혼잡 제어 설정**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 24.501* | 등록·서비스 요청 절차와 NAS 혼잡 제어 |
| 3GPP | *3GPP TS 33.501* | 인증과 SUCI 복원 |
| 3GPP | *3GPP TS 23.501*, *3GPP TS 23.502* | 과부하 제어 개념과 절차 |
| 미국 | CISA·NSA 5G 자료 | 5G 인프라 서비스 거부 위협 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 시그널링 서비스 거부 정리 |
| 논문 | P1, P4 | 5G SA 공격 조사, 코어 제어 평면(Control Plane) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Authentication](../../fundamentals/authentication.md) — 인증 흐름
- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — SUCI 복원
- [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md) — 인증 절차의 공격 표면
- [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md) — 코어 망 기능(NF:Network Function) 서비스 거부
- [04-02 NGAP Flooding](../04-gnb-interfaces/04-02-NGAP_Flooding.md) — 기지국–AMF 시그널링 폭주
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 24.501*, *TS 33.501*, *TS 23.501*, *TS 23.502*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
