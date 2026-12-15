# 01-07. Temporary Identity Tracking (임시 식별자 추적)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Temporary Identity Tracking(임시 식별자 추적)은 5G가 영구 식별자 대신 쓰는 **임시 식별자(5G-GUTI:5G Globally Unique Temporary Identifier와 그 축약형(Shortened Form) 5G-S-TMSI(5G S-Temporary Mobile Subscription Identifier))가 오래 같은 값으로 쓰이거나, 여러 무선 관측을 결합할 수 있을 때 특정 단말의 활동을 연결해 추적하는** 위협이다. 임시 식별자는 영구 식별자(SUPI:Subscription Permanent Identifier)를 무선에 내보내지 않으려는 장치이지만, 같은 값이 반복해서 보이면 그 값 자체가 단말을 가리키는 표지가 된다.

- 이 문서는 01-07 Temporary Identity Tracking과 함께 01-08 GUTI Reallocation Failure(재할당 실패), 01-14 UE Identity Tracking(여러 무선 이벤트를 결합한 추적)을 다룬다. 세 이슈는 **임시 식별자와 무선 관측을 연결해 단말을 알아보는 위협**이라는 점이 같다.
- 영구 식별자(SUPI) 자체가 노출되는 경로는 [01-01 SUPI Exposure](01-01-SUPI_Exposure.md), 페이징으로 존재·위치를 확인하는 경로는 [01-09 SUPI-based Paging](01-09-SUPI-based_Paging.md), 가짜 기지국으로 식별자를 받아내는 경로는 [01-05 False Base Station](01-05-False_Base_Station.md)에서 다룬다.
- 임시 식별자의 구조와 재할당 시점은 [Subscriber Identity & Privacy 3.4 임시 식별자와 갱신](../../fundamentals/subscriber-identity-privacy.md#34-임시-식별자와-갱신)에 있다. 이 문서는 그 보호가 **어디서 약해지는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 추적이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 5G-GUTI·5G-S-TMSI | 단말을 가리키는 임시 값 | AMF(Access and Mobility Management Function)가 할당한다. 축약형은 페이징과 연결 설정(Connection Establishment)에 쓰인다 |
| 재할당 절차 | 새 임시 식별자의 할당 시점 | AMF가 규격이 정한 시점에 새 값을 보호된 메시지로 전달한다 |
| 무선 구간의 평문 정보 | 보안 활성화(Security Activation) 전 메시지, 페이징 | 임시 식별자 일부나 접속 정보가 보이는 구간 |
| 무선 관측 정보 | 시점, 셀, 신호 특성, 반복 패턴 | 식별자가 아니라도 단말을 구별하는 데 쓰일 수 있는 정보 |
| 가입자의 위치·활동 | 이동 경로, 존재 여부 | 추적의 결과로 드러나는 것 |

- 핵심 표면은 **무선 구간에서 반복해서 관찰되는 값과 패턴**이다. 공격자는 보통 수동 관측자(Passive Observer)이며, 메시지를 바꾸지 않고 같은 단말이 남긴 흔적을 연결하는 것이 목표다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 재할당 누락 | 규격은 최초 등록(Initial Registration), 이동에 따른 등록 갱신(Mobility Registration Update), 페이징에 응답한 서비스 요청(Service Request in Response to Paging), 페이징에 응답한 특정 RRC 연결 재개(RRC Connection Resume) 상황에서 새 5G-GUTI 할당을 요구한다(shall). 새 값은 NAS 보안이 성공적으로 활성화된 뒤에만, 활성화된 보안 컨텍스트의 보호를 받아 전달된다. 구현이 이 시점에 재할당하지 않으면 같은 값이 오래 쓰인다 | 구현 결함(규격 위반) | 같은 임시 식별자가 여러 시점에 관찰될 수 있음 |
| 권고 수준 시점의 미적용 | 주기적 등록 갱신(Periodic Registration Update)에서의 재할당은 권고 수준이다. 적용하지 않아도 규격 위반은 아니지만 같은 값의 유지 기간이 길어질 수 있다 | 표준이 허용한 선택, 사업자 설정 | 단말이 오래 같은 지역에 머물고 이동 등록 갱신이 드묾 |
| 재할당 값의 예측 가능성 | 새 값이 이전 값과 쉽게 연결되는 방식(예: 일부만 바뀌거나 순차적으로 증가)으로 만들어진다. 5G-TMSI(5G Temporary Mobile Subscription Identifier)가 AMF 안에서 단말을 유일하게 가리키도록 만드는 구체적 방식은 구현에 맡겨져 있지만, 생성은 예측 불가능한 식별자 생성의 모범 사례(Best Practices for Unpredictable Identifier Generation)를 따르도록 권고된다(should). 이전 값과의 관계나 특정 난수 생성 알고리즘까지 규정하지는 않는다 | 구현(규격 권고에 어긋나는 구현) | 관측자가 연속된 값의 관계를 알아볼 수 있음 |
| 재할당 직후의 연결 고리 | 재할당 전후 메시지의 시점·셀·크기가 이어지면 새 값과 이전 값을 같은 단말로 연결할 수 있다 | 구조적 한계 | 재할당 전후 메시지를 같은 위치에서 관측 |
| 무선 관측 정보의 결합 | 식별자가 바뀌어도 시점, 셀 이동, 신호 특성, 서비스 패턴 같은 정보가 단말을 구별하는 표지가 될 수 있다 | 구조적 한계와 연구 문헌 | 관측자가 충분한 기간·위치에서 관측하고 결합 분석을 할 수 있음 |
| 4G 연동 | 단말이 4G로 접속하면 4G의 GUTI(Globally Unique Temporary Identity) 체계와 EPS NAS 절차에 따른 할당·재할당 정책이 적용된다. 5G-GUTI 재할당 요구를 4G에 그대로 대입하지 않으며, 4G에도 임시 식별자 재할당 절차는 있다 | 4G 규격과 사업자 설정 | 단말이 4G 셀을 쓰는 구성 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 규격 위반이 되는 것은 필수 재할당 시점의 누락이다. 그보다 자주 바꿀지는 구현 선택이다.
- 무선 관측 결합은 표준의 식별자 보호가 직접 다루는 범위 밖에 있다. 공개 연구는 특정 실험 조건에서 이런 결합의 가능성을 보였으며, 그 결과를 모든 망에 일반화하지 않는다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 같은 값의 반복 관찰 | 특정 장소에서 무선 신호를 수동으로 관측하는 공격자 | 공격자가 임시 식별자(5G-S-TMSI 등)를 관측·수집할 수 있고, 재할당이 규격 시점에 이뤄지지 않거나 권고 시점이 적용되지 않아 같은 임시 식별자가 여러 번 보임 | 해당 단말이 그 장소에 반복해서 나타난다는 사실 |
| B. 재할당 전후 연결 | 재할당 시점의 메시지를 관측할 수 있는 위치 | 새 값의 생성이 예측 가능하거나, 전후 메시지의 시점·셀·패턴이 이어짐 | 식별자가 바뀐 뒤에도 같은 단말로 추적을 이어감 |
| C. 관측 결합 추적 | 여러 장소·긴 기간의 관측을 모을 수 있는 공격자 | 임시 식별자 외의 무선 관측 정보가 단말을 구별할 만큼 일관됨 | 이동 경로·활동 패턴의 추정. 결과는 관측 범위와 분석 능력에 따라 다르다 |
| D. 실명과의 연결 | 위 A~C에 더해 표적의 신원을 알고 근처에서 관측할 수 있는 공격자 | 표적이 있는 시점·장소와 관측된 임시 식별자를 대응시킬 수 있음 | 임시 식별자를 특정인에게 연결. 영구 식별자를 얻는 것과는 다르다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant A as AMF
    participant X as 수동 관측자
    U->>A: 등록 (기존 임시 식별자)
    A-->>U: 보호된 메시지로 새 임시 식별자 전달
    Note over X: 재할당이 이뤄지면 이전 값으로 연결 불가
    U->>A: 이후 접속 (새 임시 식별자)
    alt 재할당 누락
        Note over X: 같은 값을 반복 관찰해 연결
    else 재할당은 되었으나 패턴이 이어짐
        Note over X: 시점·셀·패턴으로 전후 연결 시도
    end
```

텍스트 설명: 단말이 등록하면 AMF가 보호된 메시지로 새 임시 식별자를 전달하고, 이후 접속에서는 새 값이 쓰인다. 재할당이 제대로 이뤄지면 수동 관측자는 이전 값으로 단말을 이어 볼 수 없다. 재할당이 누락되면 같은 값의 반복 관찰로 연결되고, 재할당이 되었더라도 시점·셀·패턴이 이어지면 관측자가 전후를 연결하려 시도할 수 있다. 이 그림은 설명용 모델이며 실제 재할당 시점은 규격과 구현 설정에 따른다.

- 모든 시나리오는 공격자가 **무선 신호를 관측할 수 있는 위치**에 있다는 것을 전제로 한다. 수동 관측만으로 성립하는 시나리오는 메시지 보호로 막히지 않는다. 재할당은 이후의 연결을 끊지만 이미 관측된 정보를 없애지는 않는다.
- 이 문서는 관측 장비나 분석 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 프라이버시(Privacy) | 특정 단말의 존재, 이동 경로, 활동 시간대가 드러날 수 있다 | 같은 값이 반복되거나 전후 연결이 가능한 경우에 한한다 |
| 위치 추적(Location Tracking) | 셀 단위의 위치 이력이 쌓일 수 있다 | 공격자가 여러 위치에서 관측할 수 있는 경우 |
| 표적 공격(Targeted Attack)의 입력 | 추적 결과가 다른 공격(가짜 기지국 유도, 표적 방해)의 대상 선정에 쓰일 수 있다 | 표적을 특정한 경우 |
| 식별자 기밀성(Confidentiality) | 영구 식별자(SUPI)는 이 위협만으로 드러나지 않는다 | 다른 경로(01-01)와 결합하지 않는 한 |

- 영향의 크기는 **같은 값의 유지 기간과 관측자의 범위**에 달려 있다. 재할당을 규격대로 하고 값을 예측하기 어렵게 만들면 A·B는 크게 줄지만, C처럼 식별자 밖의 관측을 결합하는 추적은 남을 수 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 규격이 요구하는 시점의 5G-GUTI 재할당 | 표준의 규범 요구(Normative Requirement) | 시나리오 A를 줄인다. 구현이 실제로 모든 필수 시점에서 재할당하는지 시험해야 한다 |
| 주기적 등록 갱신에서의 재할당(권고)과 추가 재할당 정책 | 표준 권고와 사업자 운영 | 같은 값의 유지 기간을 줄인다. 재할당이 잦으면 시그널링 부담(Signalling Overhead)이 늘어난다 |
| 예측하기 어려운 새 값 생성 | 표준 권고(should)와 구현 | 시나리오 B 중 값의 관계로 연결하는 경로를 줄인다. 시점·셀 패턴에 의한 연결은 남는다 |
| 4G 연동 구성의 재할당 정책 점검 | 사업자 운영 | 4G 접속 구간에서의 같은 위협을 줄인다 |
| 무선 구간에서 보이는 정보의 최소화 | 표준과 설계 방향 | 시나리오 C의 재료를 줄인다. 표준이 모든 무선 관측 정보의 은폐를 의무화하는 것은 아니다 |

### 6.2 탐지

- 수동 관측은 망 쪽에서 탐지하기 어렵다. 망 쪽에서는 재할당 실패, 재할당 없이 오래 유지된 임시 식별자의 비율을 지표로 본다.
- 가짜 기지국을 함께 쓰는 능동 추적은 [01-05 False Base Station](01-05-False_Base_Station.md)의 탐지 방법과 함께 본다.

### 6.3 점검

- AMF가 필수 재할당 시점(최초 등록, 이동 등록 갱신, 페이징 응답 서비스 요청, 페이징 응답 RRC 연결 재개)에서 실제로 새 값을 할당하는지, 주기적 갱신 처리가 어떻게 설정되어 있는지, 새 값이 이전 값과 쉽게 연결되지 않는지를 시험한다. NIST CSWP 36C가 재할당을 실제 망에서 확인하는 방법을 설명한다(3GPP 규범 요구가 아니라 적용·확인 지침). 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **필수 시점의 누락(규격 위반)**과 **권고·추가 재할당의 미적용(사업자 선택)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 임시 식별자 재할당 요구 |
| 3GPP | *3GPP TS 24.501* | NAS 절차와 5G-GUTI 할당 |
| 3GPP | *3GPP TS 23.501* | 5G-GUTI·5G-S-TMSI 구조 |
| 미국 | NIST CSWP 36C | 임시 식별자 재할당 적용·확인 방법 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 가입자 추적 위협 정리 |
| 논문 | P1 | 5G SA 공격 조사(추적 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — 식별자 구조와 재할당
- [01-01 SUPI Exposure](01-01-SUPI_Exposure.md) — 영구 식별자 노출
- [01-09 SUPI-based Paging](01-09-SUPI-based_Paging.md) — 페이징을 통한 존재·위치 확인
- [01-05 False Base Station](01-05-False_Base_Station.md) — 능동적인 식별자 수집
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*, *TS 23.501*.
- NIST CSWP 36C, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
