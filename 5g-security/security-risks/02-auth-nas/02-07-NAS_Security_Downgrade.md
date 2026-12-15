# 02-07. NAS Security Downgrade (NAS 보안 수준 낮춤)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

NAS Security Downgrade(NAS 보안 낮춤)는 단말과 망이 **더 약한 보호(약한 알고리즘, 무보호 알고리즘(Null Algorithm), 더 약한 세대의 접속)로 통신하도록 유도하는** 위협이다. 협상이 시작될 때는 아직 보호가 없으므로 공격자가 단말의 보안 능력 목록(UE Security Capability List)을 바꾸거나, 단말이 더 약한 세대의 셀로 가도록 만들려 할 수 있다. 5G는 협상 정보를 보호된 메시지로 다시 확인하는 장치를 두었으므로, 이 위협이 현실적인 곳은 **망 자신의 구성(우선순위·허용 목록(Allowlist)), 규격 예외, 세대 간 이동(Inter-system Mobility)**이다.

- 이 문서는 02-07을 다룬다. 보안 수립 전 메시지의 변조 일반은 [01-12 NAS Message Tampering](../01-ue-privacy/01-12-NAS_Message_Tampering.md), 가짜 기지국을 통한 세대 유도는 [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md), 보안 기능을 설정하지 않는 운영 오류 전반은 [10-05 5G Security Misconfiguration](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md)에서 다룬다.
- 협상과 낮춤 방지(Negotiation and Bidding-down Prevention)의 원리는 [NAS & Access Stratum Security 3.3 협상과 낮춤 방지](../../fundamentals/nas-access-stratum-security.md#33-협상과-낮춤-방지)에 있다. 이 문서는 그 장치가 **어디서 효과를 잃는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 낮춤이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 단말 보안 능력(UE Security Capability) | 단말이 지원한다고 알리는 알고리즘 목록 | 협상의 입력. 보호 전에 오간다 |
| AMF(Access and Mobility Management Function)의 알고리즘 우선순위·허용 목록 | 어떤 알고리즘을 고를지 | 사업자가 구성한다 |
| 무보호 알고리즘 | NEA0(NR Encryption Algorithm의 Null 방식, 암호화 없음), NIA0(NR Integrity Algorithm의 Null 방식, 무결성(Integrity) 없음) | 규격이 정한 예외에서 쓰인다 |
| 세대 간 이동 | 5G에서 4G로의 이동·연동 | 4G의 보안 체계가 적용된다 |
| 낮춤 방지 파라미터(Anti-bidding-down Parameter) | 구조 간 낮춤 방지 값(ABBA:Anti-Bidding down Between Architectures) | 키 파생(Key Derivation) 입력으로 쓰인다 |

- 핵심 표면은 **협상의 입력과 망의 선택 기준**이다. 입력의 변조는 5G의 재확인 장치(Replayed Security Capabilities Check)가 잡지만, 망이 처음부터 약한 것을 고르게 구성되어 있으면 재확인으로는 드러나지 않는다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 보안 능력 목록 변조 | 보호 전에 오가는 보안 능력을 공격자가 바꾸려 할 수 있다. AMF가 이를 무결성 보호된 보안 모드 명령(Security Mode Command)에 되돌려 담고 단말이 대조하므로 변조가 드러난다 | 표준이 방지 장치를 둔 경로 | 방지 장치를 지키지 않는 구현(단말이 대조하지 않음 등) |
| 망 구성의 약한 우선순위 | NAS 알고리즘은 AMF가, 접속 계층(Access Stratum) 알고리즘은 gNB·ng-eNB가 각자 구성된 허용 목록과 우선순위에 따라 단말이 지원하는 것 중 가장 높은 것을 고른다. 선택 결과는 보호된 방식으로 단말에 전달된다. 우선순위나 허용 목록(Allowlist)이 약하게 구성되면 정상 협상이 약한 결과를 낸다 | 사업자 설정 | 약한 알고리즘이 앞에 있거나 무보호 알고리즘이 허용됨 |
| 무보호 알고리즘의 범위 밖 사용 | NIA0은 규격 예외(미인증 긴급 세션(Unauthenticated Emergency Session) 등)에서만 쓰인다. NEA0은 단말과 gNB가 구현해야 하는 무암호화 알고리즘(NEA0)이지만, 구현 의무(Mandatory-to-Implement)가 일반 세션에서의 사용을 허용한다는 뜻은 아니다. 실제 사용 여부는 해당 계층의 선택 절차, 허용 목록과 우선순위, 규격이 정한 예외 조건을 함께 보고 판단한다 | 규격 예외와 구성 | 예외에 해당하지 않는 세션에서 선택되도록 구성 |
| 세대 간 낮춤 | 단말이 5G 코어 대신 4G 코어(EPC:Evolved Packet Core)에 접속하면 EPS(Evolved Packet System) 보안 절차가 적용된다. 4G에도 인증과 NAS·AS 보호가 있지만 보안 활성화(Security Activation) 전 절차는 별도의 공격 표면(Attack Surface)이다. 공격자는 전파 방해(Jamming), 가짜 기지국, 보안 수립 전 메시지 처리 결함, 비단독(NSA:Non-Standalone) 구성의 LTE 앵커 구조를 이용해 4G로 전환을 유도하려 할 수 있다. 가짜 4G 셀만으로 4G 인증이 우회되지는 않는다 | 구조적 특성과 공격 시도 | 단말이 4G를 허용하고, 공격자가 5G 접속 방해·4G 유도 수단을 가짐 |
| 구조 간 낮춤 방지 값의 처리 | 구조 간 낮춤 방지 값(ABBA)은 K_AMF 파생 입력이므로 단말과 SEAF가 같은 값을 써야 같은 K_AMF가 나온다. 보안 기능 설정을 키 파생에 결합해 이후 도입되는 보안 기능의 낮춤 방지를 지원하는 구조이며, 모든 알고리즘 낮춤을 단독으로 막는 장치는 아니다. 처리하지 않는 구현은 이 효과를 잃는다 | 구현 | 해당 결함이 있는 구현 |
| 사용자 평면(User Plane) 보호의 정책 낮춤 | 사용자 평면 무결성은 세션 정책(User Plane Security Policy)에 따라 꺼질 수 있다. 공격이 아니라 정책이 약한 경우다 | 사업자 설정과 표준이 허용한 선택 | 민감한 세션에 무결성이 필요 없음으로 설정 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 우선순위 구성과 세대 간 이동은 표준이 허용한 선택이며, 위반은 방지 장치를 지키지 않는 구현과 규격 예외 밖의 무보호 알고리즘 사용이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 보안 능력 목록 변조 | 단말과 망 사이 중계·삽입 위치 | 단말이 되돌려 받은 보안 능력을 대조하지 않는 구현 결함 | 약한 알고리즘의 선택. 정상 구현에서는 단말이 보안 모드 명령을 수락하지 않아 실패한다 |
| B. 약한 구성의 이용 | 공격자의 개입 없이도 성립 | AMF가 약한 알고리즘을 앞에 두거나 무보호 알고리즘을 허용 | 정상 협상의 결과로 약한 보호. 공격자는 이를 관찰하거나 다른 공격에 이용 |
| C. 세대 낮춤(Inter-RAT Downgrade) 유도 | 5G 셀 접속을 방해하거나 가짜 4G 셀을 운용 | 단말이 4G 접속을 허용하고, 방해·유도가 성공 | 4G 보안 체계에서의 노출([01-01](../01-ue-privacy/01-01-SUPI_Exposure.md)의 4G 경로 등). 4G에서도 인증과 보호는 동작하므로 전환 자체로 보호가 무력화되지는 않으며, 성공 여부는 단말의 세대 전환 정책, 망 구성, 구현에 달려 있다 |
| D. 구현 결함 결합 | 중계 위치와 구현 결함 | 낮춤 방지 값 처리나 보안 모드 대조 결함 | 결함에 따른 보호 약화 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant X as 공격자
    participant A as AMF
    U->>X: 등록 요청 (보안 능력)
    X->>A: 보안 능력을 약하게 변조
    A->>U: 보안 모드 명령 (받은 보안 능력을 되돌려 담고 무결성 보호)
    Note over U: 되돌려 온 값과 보낸 값 대조
    alt 정상 구현
        Note over U: 불일치로 명령 거부, 낮춤 실패
    else 대조하지 않는 구현
        Note over U: 약한 알고리즘으로 진행
    end
```

텍스트 설명: 단말이 보안 능력을 담아 등록을 요청하면 공격자가 중간에서 이를 약하게 바꿔 AMF에 보낸다. AMF는 받은 보안 능력을 무결성 보호된 보안 모드 명령에 되돌려 담고, 단말은 이를 자신이 보낸 값과 대조한다. 정상 구현에서는 값이 달라 명령을 거부하므로 낮춤이 실패하고, 대조하지 않는 구현에서만 약한 알고리즘으로 진행된다. 이 그림은 설명용 모델이며 망 구성이 약한 경우(시나리오 B)는 이 대조로 드러나지 않는다.

- 5G에서 협상 입력의 변조는 대부분 **정상 구현에서 실패**한다. 실무에서 더 흔한 원인은 망 구성(시나리오 B)과 세대 간 이동(시나리오 C)이다.
- 이 문서는 메시지 조작이나 셀 유도 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 약한 암호화나 무암호화로 NAS 내용이 노출될 위험 | 약한·무보호 알고리즘이 선택된 경우에 한한다 |
| 무결성(Integrity) | 무결성 보호가 약하거나 없어 메시지 위조 위험 | NIA0이 범위 밖에서 선택된 경우 |
| 식별자·프라이버시 | 4G 접속 경로의 식별자 노출 | 세대 낮춤이 성공하고 4G 경로의 노출 조건이 성립하는 경우 |
| 이후 공격의 발판 | 다른 공격(변조, 추적)의 조건을 만든다 | 다른 공격과 결합하는 경우 |

- 영향의 크기는 **어떤 알고리즘이 선택되었는지와 어느 세대로 내려갔는지**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 보안 모드 명령에서의 보안 능력 재확인 | 표준의 규범 요구 | 시나리오 A를 막는다. 단말 구현이 대조해야 한다 |
| 알고리즘 우선순위·허용 목록의 강한 구성 | 사업자 설정 | 시나리오 B를 막는다. 일반 세션에서 NEA0이 선택되지 않게 한다 |
| NIA0의 규격 예외 밖 비활성화 | 표준 요구와 사업자 설정 | 미인증 긴급 세션 지원이 요구되지 않는 배포에서는 비활성화한다 |
| 구조 간 낮춤 방지 값의 처리 | 표준의 규범 요구 | 시나리오 D 중 해당 결함을 줄인다 |
| 4G 연동 구성과 가짜 기지국 대응 | 사업자 운영과 단말 설정 | 시나리오 C를 줄인다. 4G를 허용하는 한 완전히 막을 수는 없다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| 민감한 세션의 사용자 평면 무결성 정책 | 사업자 설정 | 정책 낮춤을 줄인다 |

### 6.2 탐지

- AMF에서 선택된 알고리즘의 분포, 보안 모드 거부(Security Mode Reject), NEA0·NIA0 선택 사례를 기록하고 본다.
- 특정 지역에서 5G 접속 실패와 4G 접속이 함께 늘면 세대 낮춤 유도를 의심한다.

### 6.3 점검

- AMF의 알고리즘 우선순위·허용 목록, NIA0·NEA0의 사용 범위, 단말의 보안 능력 대조 동작, 4G 연동 구성을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준의 방지 장치가 잡는 것(입력 변조)**과 **잡지 못하는 것(약한 구성, 세대 이동)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 알고리즘 협상(Algorithm Negotiation), 낮춤 방지, 무보호 알고리즘 예외 |
| 3GPP | *3GPP TS 24.501* | 보안 모드 절차와 보안 능력 재확인 |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) | 보안 협상 통제 해설 |
| 논문 | P1 | 5G SA 공격 조사(낮춤 공격(Bidding-down Attack) 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 협상과 낮춤 방지
- [5G Key Hierarchy](../../fundamentals/key-hierarchy.md) — 구조 간 낮춤 방지 값
- [01-12 NAS Message Tampering](../01-ue-privacy/01-12-NAS_Message_Tampering.md) — 보호 전 메시지 변조
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 세대 낮춤 유도
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*.
- NIST CSWP 36E, ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
