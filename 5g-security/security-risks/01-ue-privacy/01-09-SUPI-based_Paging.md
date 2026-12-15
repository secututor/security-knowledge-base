# 01-09. SUPI-based Paging (페이징을 통한 식별·위치 노출)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

SUPI-based Paging(영구 식별자 기반 페이징)은 망이 쉬고 있는 단말을 부를 때 쓰는 **페이징(Paging)에 영구 식별자(SUPI:Subscription Permanent Identifier)가 실리거나, 임시 식별자로 부르더라도 페이징의 발생과 패턴을 관찰해 특정 가입자의 존재·위치를 확인하는** 위협이다. 페이징은 단말별 보안이 수립되기 전에 셀 전체로 방송되므로 그 안의 식별 정보와 발생 시점은 근처의 누구나 관찰할 수 있다.

- 이 문서는 01-09 SUPI-based Paging과 함께 01-10 Paging Privacy Leakage(페이징 패턴을 이용한 존재·위치 추적)를 다룬다. 앞의 것은 **페이징에 무엇이 실리는가**, 뒤의 것은 **페이징이 언제 어디서 일어나는가**의 문제다.
- 임시 식별자의 장기 사용과 무선 관측 결합 추적은 [01-07 Temporary Identity Tracking](01-07-Temporary_Identity_Tracking.md)에서 다룬다. 이 문서는 그중 **페이징을 이용하는 경로**에 집중한다.
- 페이징의 보호 상태는 [Subscriber Identity & Privacy 3.5 페이징과 초기 NAS 메시지](../../fundamentals/subscriber-identity-privacy.md#35-페이징과-초기-nas-메시지)와 [NAS & Access Stratum Security 3.6 보호 전 구간과 초기 메시지](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 노출이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 페이징 메시지의 식별자 | 단말을 부르는 값 | 유휴 상태(Idle State)와 비활성 상태(Inactive State)의 코어망(CN:Core Network) 페이징은 임시 식별자(5G-S-TMSI:5G S-Temporary Mobile Subscription Identifier)를, 비활성(RRC_INACTIVE) 상태의 RAN(Radio Access Network) 페이징은 RAN 컨텍스트를 가리키는 I-RNTI(Inactive Radio Network Temporary Identifier)를 쓴다. 5G NR 페이징 메시지의 단말 식별자(UE Identity)에는 SUPI가 정의되어 있지 않다 |
| 페이징의 발생 시점과 셀 | 언제, 어디서 불렸는가 | 셀 전체로 방송되어 근처에서 관찰 가능하다 |
| 페이징을 일으키는 외부 행위 | 전화·메시지·데이터 도착 | 외부에서 표적에게 무언가를 보내면 망이 페이징을 시작한다 |
| 페이징 후 재할당(Reallocation) | 페이징 응답 뒤의 새 임시 식별자 | 페이징으로 노출된 값의 연결을 끊는 장치 |
| 4G 연동 구간 | 4G의 페이징 체계 | 4G 접속에서는 4G의 페이징 규칙이 적용된다 |

- 핵심 표면은 **누구나 관찰할 수 있는 방송 신호와, 외부에서 페이징을 일으킬 수 있다는 사실의 결합**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 영구 식별자의 페이징 사용 | 페이징 식별자로 영구 식별자를 쓰면 그 값이 셀 전체로 퍼진다. 5G 페이징 메시지의 단말 식별자에는 SUPI가 정의되어 있지 않아 5G 절차는 SUPI 기반 페이징을 쓰지 않는다 | 규격 구조(5G), 다른 세대 절차에서의 위험 | 영구 식별자가 실린 페이징이 방송되는 구현·구성 |
| 4G 연동 | 4G(EPS:Evolved Packet System)의 페이징 메시지에는 S-TMSI와 함께 영구 식별자(IMSI:International Mobile Subscriber Identity)가 페이징 식별자로 정의되어 있고, 임시 식별자를 쓸 수 없는 특정 상황에서 쓰일 수 있다. 4G 무선(E-UTRA)이 5G 코어에 연결된 경우에는 IMSI를 페이징 식별자로 쓰지 않는다 | 4G 규격의 절차 | 단말이 4G 코어(EPC:Evolved Packet Core)에 접속해 있고 해당 상황이 생김 |
| 페이징 유발과 관찰의 결합 | 외부에서 표적에게 호·메시지를 보내 페이징을 일으킨 뒤, 그 시점에 나타난 페이징을 관찰하면 표적의 임시 식별자와 존재를 연결할 수 있다 | 구조적 한계 | 공격자가 표적의 전화번호 등 연락 수단을 알고, 표적이 있을 법한 셀에서 관찰 |
| 페이징 후 재할당 누락 | 규격은 페이징에 응답한 서비스 요청(Service Request) 뒤에 새 5G-GUTI(5G Globally Unique Temporary Identifier)를 할당하도록 요구한다. 이 재할당이 빠지면 페이징으로 연결된 값이 계속 쓰인다 | 구현 결함(규격 위반) | 같은 값이 이후에도 관찰됨 |
| 페이징 시점(PO:Paging Occasion)의 계산 | 단말이 페이징을 기다리는 시점(페이징 프레임(PF:Paging Frame)·페이징 시점)은 5G-S-TMSI에서 도출한 값을 입력으로, DRX(Discontinuous Reception) 설정과 셀의 페이징 파라미터를 함께 적용해 계산된다(확장 DRX(eDRX:Extended DRX)에서는 도출 방식이 다르다). RAN 페이징에서도 메시지의 식별자는 I-RNTI이지만 시점 계산은 5G-S-TMSI 기반 값을 쓴다. 같은 식별자가 오래 쓰이면 시점 패턴도 일정하게 유지된다 | 구조적 한계 | 시점 패턴을 장기간 관찰 |
| 반복 패턴 | 임시 식별자를 써도 페이징의 빈도·시간대·셀 이동이 단말의 활동을 드러낼 수 있다 | 구조적 한계 | 장기간·여러 위치의 관찰 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 규격 위반이 되는 것은 5G 규격이 금지하거나 요구하는 동작(예: 페이징 응답 뒤의 재할당)을 지키지 않는 경우다.
- 페이징 패턴의 은폐는 표준이 모든 사업자에게 의무화한 기능이 아니다. 줄이는 방향은 설계·운영 선택이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 영구 식별자 페이징 관찰 | 셀 근처의 수동 관측자(Passive Observer) | 영구 식별자가 실린 페이징이 방송됨(4G 연동 절차나 규격을 벗어난 구현) | 해당 가입자가 그 셀 범위에 있다는 사실과 영구 식별자 |
| B. 유발된 페이징으로 존재 확인 | 표적의 연락 수단을 알고, 의심 지역의 셀에서 관측 | 공격자가 표적에게 착신 서비스(호·메시지)를 일으킬 수 있고, 표적 단말이 페이징을 받을 수 있는 상태이며, 그 시점의 페이징을 관찰해 식별자·시점을 상관 분석(Correlation Analysis)할 수 있음 | 표적 단말이 그 영역에서 페이징 대상이 되었거나 도달 가능한 상태였다는 추정과, 그때 쓰인 임시 식별자. 사용자가 단말을 소지했거나 응답했다는 증명은 아니다 |
| C. 연결된 값의 지속 추적 | 시나리오 B를 성공한 공격자 | 페이징 응답 뒤 재할당이 이뤄지지 않음 | 이후에도 같은 임시 식별자로 표적을 추적([01-07](01-07-Temporary_Identity_Tracking.md)) |
| D. 패턴 기반 추적 | 장기간·여러 위치의 관측 | 같은 식별자 또는 일정한 시점 패턴이 유지됨 | 활동 시간대와 이동 경로의 추정 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격자
    participant N as 망
    participant U as 표적 단말
    X->>N: 표적에게 호·메시지 전송
    N-->>U: 페이징 (임시 식별자, 셀 방송)
    Note over X: 같은 시점의 페이징을 관찰
    U->>N: 페이징 응답 (서비스 요청)
    alt 재할당 수행
        N-->>U: 보호된 메시지로 새 임시 식별자
        Note over X: 관찰한 값은 이후 쓰이지 않음
    else 재할당 누락
        Note over X: 같은 값으로 계속 추적
    end
```

텍스트 설명: 공격자가 표적에게 호나 메시지를 보내면 망이 표적을 임시 식별자로 페이징하고, 이 페이징은 셀 전체로 방송된다. 공격자는 같은 시점의 페이징을 관찰해 표적의 존재와 그때의 임시 식별자를 연결하려 한다. 표적이 응답한 뒤 망이 규격대로 새 임시 식별자를 할당하면 관찰한 값은 더 쓰이지 않고, 재할당이 누락되면 공격자는 같은 값으로 추적을 이어 간다. 이 그림은 설명용 모델이며 실제 페이징 절차는 규격과 구성에 따른다.

- 존재 확인(시나리오 B)은 임시 식별자를 써도 성립할 수 있다. 식별자 보호는 "무엇으로 부르는가"를 다루고, "언제 불렸는가"는 남는다. 페이징 응답 뒤 재할당은 이전 식별자로 이어지는 후속 추적을 제한하지만 이미 관찰된 정보를 없애지 않으며, 새 식별자에 대한 별도 상관 분석 가능성까지 없애는 것은 아니다.
- 이 문서는 관측 장비나 유발 방법의 세부를 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 프라이버시(Privacy) | 특정 가입자가 특정 지역에 있다는 사실이 드러날 수 있다 | 공격자가 표적의 연락 수단과 관측 위치를 갖춘 경우에 한한다 |
| 식별자 기밀성(Confidentiality) | 영구 식별자가 페이징으로 방송되면 노출된다 | 시나리오 A의 조건(4G 연동 절차나 규격을 벗어난 구현)인 경우 |
| 추적 지속 | 페이징으로 연결된 임시 식별자가 이후 추적에 쓰일 수 있다 | 페이징 응답 뒤 재할당이 누락된 경우 |
| 위치 정밀도 | 페이징 범위(추적 영역(TA:Tracking Area)·셀)에 따라 추정 정밀도가 달라진다 | 망 구성에 따라 다르다 |

- 영향의 크기는 **어떤 식별자가 실리는지, 재할당이 지켜지는지, 페이징 범위가 얼마나 좁은지**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 5G 페이징에 임시 식별자 사용(페이징 단말 식별자에 SUPI 미정의) | 5G 규격 구조 | 시나리오 A를 줄인다. 4G 연동 구간에는 4G 규칙이 적용된다 |
| 페이징 응답 서비스 요청 뒤의 5G-GUTI 재할당 | 표준의 규범 요구(Normative Requirement) | 시나리오 C를 줄인다. 구현이 실제로 재할당하는지 시험해야 한다 |
| 4G 연동 구성에서 영구 식별자 페이징 사용 점검 | 사업자 운영 | 4G 구간의 노출을 줄인다. 4G 규격의 절차를 운영으로 어디까지 제한할 수 있는지는 구성에 따른다 |
| 페이징 범위·전략 설계 | 사업자 운영 | 범위를 넓히면 위치 정밀도가 낮아지지만 시그널링 부담이 커진다. 개인정보 보호 기능으로 설계된 것이 아니라 부수 효과다 |
| 임시 식별자 재할당 정책 강화 | 표준 권고와 사업자 운영 | 시점 패턴의 장기 유지를 줄인다 → [01-07](01-07-Temporary_Identity_Tracking.md) |

### 6.2 탐지

- 망 쪽에서는 짧은 시간 안에 같은 가입자에게 반복되는 페이징 유발(짧은 호·메시지의 반복)을 이상 지표로 볼 수 있다. 정상 서비스에서도 생길 수 있으므로 단독 판단 근거로 쓰지 않는다.
- 페이징 응답 뒤 재할당이 실패하거나 생략된 비율을 지표로 본다.

### 6.3 점검

- 5G 페이징에 쓰이는 식별자, 페이징 응답 뒤의 재할당 동작, 4G 연동 구성의 영구 식별자 페이징 사용 여부를 시험한다. NIST CSWP 36D가 SUPI 기반 페이징 방지와 페이징 뒤 재할당을 실제 망에서 확인하는 방법을 설명한다(3GPP 규범 요구가 아니라 적용·확인 지침). 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격 위반(재할당 누락 등)**과 **구조적 한계(유발된 페이징의 관찰)**를 나눠 적는다. 후자는 망이 규격을 지켜도 남는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 임시 식별자 재할당과 페이징 관련 보안 요구 |
| 3GPP | *3GPP TS 38.304*, *3GPP TS 38.331* | 유휴 상태 단말의 페이징 수신과 RRC 페이징 |
| 3GPP | *3GPP TS 24.501* | 페이징 응답 서비스 요청 절차 |
| 미국 | NIST CSWP 36D | SUPI 기반 페이징 방지의 적용·확인 방법 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 가입자 위치 추적 위협 |
| 논문 | P1 | 5G SA 공격 조사(페이징 관련 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — 페이징과 임시 식별자
- [01-07 Temporary Identity Tracking](01-07-Temporary_Identity_Tracking.md) — 임시 식별자 장기 사용과 관측 결합 추적
- [01-01 SUPI Exposure](01-01-SUPI_Exposure.md) — 영구 식별자 노출 경로
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 38.304*, *TS 38.331*, *TS 24.501*.
- NIST CSWP 36D, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
