# 02-04. Authentication Relay (인증 메시지 중계)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Authentication Relay(인증 중계)는 공격자가 단말과 정상 망 사이에 끼어들어 **인증과 이후 시그널링을 바꾸지 않고 실시간으로 그대로 전달하는** 위협이다. 공격자는 단말 근처에서는 기지국처럼, 정상 망 쪽에서는 단말처럼 동작한다. 메시지를 바꾸지 않으므로 인증은 정상적으로 성공하고, 공격자는 키를 얻지 못한다. 대신 **단말이 실제로 있는 곳과 망이 보는 접속 위치가 분리되고, 공격자가 그 경로를 통제한다**는 상황이 만들어진다.

- 이 문서는 02-04를 다룬다. 5G-AKA 공격 표면 전체와 중계의 위치는 [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md), 가짜 기지국 일반은 [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md), 메시지의 변조·재전송(Replay)은 [01-12 NAS Message Tampering](../01-ue-privacy/01-12-NAS_Message_Tampering.md)에서 다룬다.
- 인증이 무엇을 확인하는지는 [5G Authentication 3.2 서빙망 이름 결합(Serving Network Name Binding)](../../fundamentals/authentication.md#32-서빙망-이름-결합)에 있다. 이 문서는 인증이 성공해도 **중계로 남는 문제**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 중계가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 단말–망 무선 경로 | 메시지 전달 경로 | 공격자가 경로 중간에 들어간다 |
| 망이 보는 접속 위치 | 셀·추적 영역(TA:Tracking Area) 정보 | 망은 중계 장비가 접속한 셀을 단말의 위치로 본다 |
| 시그널링·사용자 데이터의 흐름 | 전달 여부, 시점, 양 | 공격자는 내용이 아닌 흐름을 통제한다 |
| 사용자 평면(User Plane) 무결성(Integrity) 설정 | 사용자 데이터의 변조 탐지 | 무결성이 꺼진 구성에서는 암호화된 데이터의 조작 연구가 있다 |

- 핵심 표면은 **인증이 확인하지 않는 것, 즉 무선 경로와 접속 위치**다. 인증은 단말과 홈망(Home Network)이 서로의 비밀을 확인하는 절차이며 둘 사이 경로가 직접 연결인지 확인하지 않는다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 경로 확인의 부재 | 인증은 단말과 홈망이 공유 비밀(Shared Secret)을 확인하는 절차이며, 메시지가 어떤 경로로 전달되었는지는 확인하지 않는다 | 구조적 특성 | 공격자가 단말 근처와 정상 망 쪽 양쪽에서 동작할 수 있음 |
| 서빙망 이름 결합의 범위 | 서빙망 이름 결합은 다른 서빙망으로의 재사용을 제한한다. 같은 서빙망으로 실시간 중계하는 것은 막지 않는다 | 표준 설계의 범위 | 중계가 같은 서빙망으로 이어짐 |
| 기지국 개별 인증 없음 | 단말은 초기 접속 단계에서 개별 물리 기지국의 신원(Identity)을 직접 확인하지 않는다 | 접속 구조의 특성 | 단말이 공격자 장비를 셀로 선택 |
| 사용자 평면 무결성 미적용 | 사용자 평면 무결성 보호는 세션 정책(User Plane Security Policy)에 따라 적용되며, 꺼져 있으면 암호화된 사용자 데이터가 바뀌어도 탐지되지 않는다 | 사업자 설정과 표준이 허용한 선택 | 해당 세션의 무결성 보호가 꺼져 있고 공격자가 데이터 구조를 추정할 수 있음(연구 문헌) |
| 메타데이터의 노출 | 암호화된 메시지라도 크기·시점·빈도는 중계자에게 보인다 | 구조적 한계 | 중계 위치 유지 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 중계는 표준이 막도록 설계한 대상이 아니며, 막을 수 있는 것은 그 결과(데이터 변조, 위치 위장)의 일부다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 접속 위치 위장(Location Spoofing) | 단말 근처의 가짜 셀과 다른 장소의 단말 역할 장비, 그 사이 연결 | 단말이 가짜 셀을 선택하고, 중계 지연이 절차의 시간 제한 안에 머묾 | 망은 단말이 중계 장비 쪽에 있다고 본다. 위치 기반 서비스(Location-Based Service)·통계가 어긋난다 |
| B. 흐름 관찰·통제 | 시나리오 A의 중계 위치 | 중계가 유지됨 | 시그널링·데이터의 시점·양 관찰, 선택적 차단·지연. 내용은 보호되어 읽지 못한다 |
| C. 사용자 데이터 조작 | 중계 위치 | 해당 세션의 사용자 평면 무결성이 꺼져 있고, 공격자가 암호화된 데이터의 구조를 추정할 수 있음(연구 문헌 수준) | 암호문 조작(Ciphertext Manipulation)으로 복호화된 사용자 데이터에 영향을 주는 시도(연구에서는 DNS 요청 목적지 변경 같은 사례가 분석됨). 실제 가능성과 영향은 암호화 방식, 패킷 구조, 상위 프로토콜의 검증, 공격 위치에 따라 다르다. 무결성 보호가 켜져 있으면 탐지된다 |
| D. 다른 공격의 발판 | 중계 위치 | 다른 공격의 조건(다운그레이드 조건, 거부 메시지 위조 조건)이 함께 있음 | [02-07](02-07-NAS_Security_Downgrade.md), [01-12](../01-ue-privacy/01-12-NAS_Message_Tampering.md)의 공격과 결합 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant F as 중계 장비 (셀 역할)
    participant E as 중계 장비 (단말 역할)
    participant N as 정상 망
    U->>F: 접속·등록
    F->>E: 그대로 전달
    E->>N: 그대로 전달
    N-->>E: 인증 요청
    E-->>F: 그대로 전달
    F-->>U: 그대로 전달
    Note over U,N: 인증 성공, 키는 단말과 망만 보유
    Note over F,E: 내용은 읽지 못하고 흐름만 통제
```

텍스트 설명: 단말이 공격자의 셀 역할 장비에 접속하면 공격자는 메시지를 단말 역할 장비를 거쳐 정상 망으로 그대로 전달하고, 망의 응답도 반대 방향으로 그대로 전달한다. 메시지를 바꾸지 않으므로 인증은 성공하고 키는 단말과 망만 갖는다. 공격자는 내용을 읽지 못하지만 메시지의 전달 여부와 시점, 망이 보는 접속 위치를 통제한다. 이 그림은 설명용 모델이며 실제 중계 구성과 지연 허용 범위는 다르다.

- 중계는 **인증 우회가 아니다.** 메시지를 그대로 전달하는 중계자는 일반적으로 앵커 키(K_SEAF)와 그 아래의 NAS·접속 계층(Access Stratum) 키를 얻지 못하므로, 보호가 활성화된 NAS·접속 계층 통신을 풀거나 바꿀 수 없다. 다만 보안 활성화(Security Activation) 전 메시지와 사용자 평면 무결성이 꺼진 데이터는 따로 봐야 하고, 중계자가 단순 전달을 넘어 악성 기지국(Malicious Base Station)·단말 역할까지 하면 공격자 모델(Attacker Model)을 다시 정해야 한다.
- 이 문서는 중계 장비의 구성이나 운용을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 위치 정보의 무결성 | 망이 보는 단말 위치가 실제와 달라진다 | 중계가 유지되는 동안에 한한다 |
| 가용성(Availability) | 선택적 차단·지연으로 서비스가 방해된다 | 중계 위치 유지 |
| 무결성(Integrity) | 사용자 데이터가 조작될 수 있다 | 사용자 평면 무결성이 꺼진 세션이고 조작 조건이 성립하는 경우 |
| 프라이버시(Privacy) | 활동 시점·양이 관찰된다 | 중계 위치 유지 |
| 기밀성(Confidentiality) | 보호가 활성화된 내용은 드러나지 않는다 | 단순 중계자는 키를 얻지 못하므로. 보안 활성화 전 메시지의 평문 정보는 별도다 |

- 영향의 크기는 **중계를 유지할 수 있는 시간과 사용자 평면 무결성 설정**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 사용자 평면 무결성 보호의 적용(필요한 세션) | 표준이 정의한 수단, 적용은 세션 정책(사업자 결정) | 시나리오 C를 막는다. 단말·기지국 지원과 처리 부담을 고려한다 |
| 가짜 기지국 대응 | 운영 통제와 연구 단계의 방안 | 중계의 앞단(가짜 셀 선택)을 줄인다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| 위치 정보에 의존하는 서비스의 추가 확인 | 서비스 설계 | 망이 보는 위치를 단독 근거로 쓰지 않는다 |

- 중계 자체를 표준 기능으로 완전히 막는 방법은 규격에 없다. 대응은 결과를 줄이고 탐지하는 방향이다.

### 6.2 탐지

- 단말이 보고하는 측정 정보(주변 셀)와 망이 보는 접속 셀이 맞지 않는지, 비정상적인 지연이 있는지를 본다. 측정 보고(Measurement Report) 기반 탐지는 규격의 정보성 부속서가 예로 드는 구현 종속적(Implementation-specific) 방법이며 규범 요구(Normative Requirement)가 아니다. 불일치만으로 가짜 기지국이나 중계를 확정하지 않으며 정상 이동, 측정 오차, 셀 재선택(Cell Reselection)·핸드오버를 함께 고려한다.
- 같은 가입자가 짧은 시간에 멀리 떨어진 셀에서 보이는 이상을 본다.

### 6.3 점검

- 민감한 서비스의 세션에 사용자 평면 무결성이 필요한지와 실제 적용 여부, 위치에 의존하는 서비스의 추가 확인 여부를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 막지 않는 중계 자체**와 **설정으로 줄일 수 있는 결과(데이터 조작)**를 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 인증·서빙망 이름 결합, 사용자 평면 무결성 |
| 3GPP | *3GPP TR 33.809* | 가짜 기지국 대응 연구(연구 보고서) |
| 미국 | NIST CSWP 36 | 5G 보안 기능 개요 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 중간자(Man-in-the-Middle)·가짜 기지국 위협 |
| 논문 | P1 | 5G SA 공격 조사(중계 공격(Relay Attack) 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Authentication](../../fundamentals/authentication.md) — 인증이 확인하는 것
- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 사용자 평면 보호
- [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md) — 인증 공격 표면
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 가짜 셀
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 33.501*, *TR 33.809*.
- NIST CSWP 36, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
