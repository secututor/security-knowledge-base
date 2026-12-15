# 01-11. Initial NAS Information Exposure (초기 NAS 메시지 정보 노출)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Initial NAS Information Exposure(초기 NAS 메시지 정보 노출)는 단말이 망에 처음 보내는 NAS(Non-Access Stratum) 메시지(등록 요청(Registration Request)·서비스 요청(Service Request) 등)가 **NAS 보안이 수립되기 전에 전송되어, 그 안의 정보가 무선 구간에서 관찰되거나 보호되지 않은 상태로 처리되는** 위협이다. 5G는 이 구간에 실을 수 있는 평문 정보를 규격으로 제한하고, 나머지는 보호된 컨테이너로 옮겨 보내도록 설계했다. 그래도 평문으로 허용된 정보, 구현이 규칙을 지키지 않는 경우, 접속 계층에 별도로 실리는 정보가 남는다.

- 이 문서는 01-11을 다룬다. 초기 메시지의 영구 식별자 노출(SUCI의 Null 방식 등)은 [01-01 SUPI Exposure](01-01-SUPI_Exposure.md)에서, 초기 메시지의 변조·재전송은 [01-12 NAS Message Tampering](01-12-NAS_Message_Tampering.md)에서, 보안 협상을 약하게 만드는 공격은 [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md)에서 다룬다.
- 초기 NAS 메시지의 보호 규칙은 [NAS & Access Stratum Security 3.6 보호 전 구간과 초기 메시지](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)와 [Slicing, Virtualization & O-RAN Security 3.2 슬라이스 접근 통제](../../fundamentals/slicing-virtualization-oran-security.md#32-슬라이스-접근-통제)(NSSAI의 노출)에 있다. 이 문서는 그 규칙이 **어디서 약해지는가**를 다룬다.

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
| 평문으로 허용된 정보 요소 | 식별자(SUCI:Subscription Concealed Identifier 또는 5G-GUTI(5G Globally Unique Temporary Identifier)), 단말 보안 능력(UE Security Capability), 등록 유형(5GS Registration Type) 등 | 보안 설정에 필요해 규격이 평문을 허용한 정보 |
| 보호 대상 정보 요소(Non-cleartext IE) | 요청 슬라이스 정보(Requested NSSAI:Network Slice Selection Assistance Information) 등 | 보안 컨텍스트가 있으면 암호화된 NAS 컨테이너로, 없으면 보안 모드 완료(Security Mode Complete) 메시지의 컨테이너로 보내도록 규정된 정보 |
| 접속 계층의 별도 정보 | RRC(Radio Resource Control) 연결 설정에 실리는 정보 | 조건에 따라 NAS와 별개로 접속 계층에 NSSAI 등이 실릴 수 있다 |
| 초기 메시지 처리 | AMF(Access and Mobility Management Function)가 보호되지 않은 메시지를 다루는 방식 | 보호 전 메시지에 근거한 처리 범위 |
| 단말 구현 | 규칙대로 정보를 나눠 담는가 | 구현이 보호 대상 정보를 평문에 넣는 결함 |

- 핵심 표면은 **NAS 보안이 아직 없는 순간에 무엇이 오가는가**다. 보안 컨텍스트가 있는 단말과 없는 단말에서 규칙이 다르므로 두 경우를 나눠 봐야 한다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 평문 허용 정보(Cleartext IE) | 인증과 보안 컨텍스트 수립에 필요한 정보는 평문으로 보낸다. 주요 항목은 등록 유형, 단말 식별자(SUCI 또는 5G-GUTI 등), 단말 보안 능력, NAS 키 집합 식별자(ngKSI:Key Set Identifier for Next Generation Radio Access Network), 추가 GUTI(Additional GUTI)이며, 그 밖에 메시지 식별·처리와 EPS 연동 등에 필요한 정보 요소가 규격의 평문 허용 목록(Allowlist)에 있다. 평문 허용 정보가 곧 취약점(Vulnerability)은 아니며, 문제는 이 정보가 추적·식별·능력 협상 악용에 어떤 재료를 주는가이다 | 표준이 허용한 구조 | 무선 구간을 관측할 수 있는 위치 |
| 보호 대상 정보의 평문 포함 | 규격은 평문 허용 목록(Allowlist)에 없는 정보를 보호된 컨테이너로 보내도록 정한다. 단말이나 망 구현이 이를 지키지 않으면 보호 대상 정보가 평문으로 나간다 | 구현 결함(규격 위반) | 해당 결함이 있는 단말·구현 |
| 보안 컨텍스트 없음 | 유효한 NAS 보안 컨텍스트가 없는 단말은 최초 등록(Initial Registration) 요청에 평문 허용 정보만 담고, NAS 보안이 활성화된 뒤 전체 등록 요청을 보안 모드 완료 메시지의 NAS 메시지 컨테이너에 담아 보낸다. 이 사이의 평문 정보는 관찰될 수 있다 | 표준이 허용한 구조 | 최초 등록 등 컨텍스트가 없는 상황 |
| 기존 컨텍스트로 확인 실패 | AMF가 기존 보안 컨텍스트를 찾지 못하거나 초기 메시지의 무결성(Integrity) 검증에 실패하면 필요한 인증과 NAS 보안 모드 절차(Security Mode Control Procedure)를 수행하고, 규격이 정한 조건에서 보안 모드 명령(Security Mode Command)에 전체 초기 메시지 재전송 요청(Retransmission of Initial NAS Message Request)을 넣는다. 단말은 전체 메시지를 보안 모드 완료의 컨테이너에 담아 다시 보낸다. 임의의 복호화 실패마다 재전송을 요청하는 것은 아니다 | 표준이 정한 절차 | AMF와 단말의 컨텍스트 불일치([02-05](../02-auth-nas/02-05-Authentication_Context_Exposure.md)) |
| 접속 계층의 별도 노출 | 사업자 제어 모드(a~d)에 따라 RRC 연결 설정(RRC Connection Setup)에 슬라이스 정보가 실릴 수 있고, 이 시점은 접속 계층 보안 활성화 전이다. 모드 a~c는 초기 등록과 이동 등록 갱신(Mobility Registration Update)에서 요청 슬라이스 정보를 싣고, 그 밖의 절차에서는 모드마다 다르다(모드 c는 서비스 요청 등에서는 싣지 않는다). 모드 d는 싣지 않는다. NAS 등록 요청에 슬라이스 정보가 들어가는 것과 접속 계층에 싣는 것은 별개 절차다 | 사업자 설정과 표준이 허용한 선택 | 홈망(Home Network)이 해당 모드를 허용했거나 단말 기본 모드를 c로 사전 설정했고, 단말이 그 모드로 동작 |
| 보호 전 메시지에 근거한 처리 | 보안 수립 전 메시지를 근거로 상태를 바꾸는 처리가 규격이 허용하는 범위를 넘는 구현 | 구현 결함 | 해당 구현과 변조·위조 메시지([01-12](01-12-NAS_Message_Tampering.md)) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 평문 허용 정보와 보안 컨텍스트 없는 초기 메시지의 구조는 표준이 허용한 것이고, 위반은 보호 대상 정보를 평문에 넣거나 규격을 넘는 처리를 하는 경우다.
- "초기 메시지는 보호되지 않는다"로 일반화하지 않는다. NAS에서는 보호 대상이 정해져 있고, 접속 계층에 별도로 실리는 경우에만 별도의 노출 가능성이 생긴다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 평문 허용 정보 관찰 | 셀 근처의 수동 관측자(Passive Observer) | 단말이 초기 메시지를 보내는 순간을 관측 | 식별자(SUCI나 임시 식별자), 단말 보안 능력, 등록 유형. SUCI가 비-Null이면 가입자 식별 부분은 드러나지 않는다 |
| B. 구현 결함을 통한 보호 대상 정보 관찰 | 수동 관측자 | 단말 또는 망 구현이 보호 대상 정보를 평문에 넣음 | 요청 슬라이스 정보 같은 보호 대상 정보 |
| C. 접속 계층 정보 관찰 | 수동 관측자 | 홈망이 접속 계층에 슬라이스 정보를 싣는 모드를 허용하고 단말이 그 모드로 동작 | 단말이 요청한 슬라이스 정보. 사용하는 서비스 유형 추정의 재료가 될 수 있다 |
| D. 가짜 기지국(False Base Station)을 통한 유도 | 가짜 기지국을 운용하는 공격자 | 단말이 가짜 셀에 접속하고 보안 컨텍스트 없는 초기 메시지를 보내게 됨 | 시나리오 A의 정보를 원하는 시점에 얻음([01-05](01-05-False_Base_Station.md)). 보호 대상 정보는 보안 모드 완료 전까지 보내지지 않는다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant A as AMF
    participant X as 수동 관측자
    alt 보안 컨텍스트 없음
        U->>A: 등록 요청 (평문 허용 정보만)
        Note over X: 평문 허용 정보 관찰 가능
        A->>U: NAS 보안 모드 명령
        U->>A: 보안 모드 완료 (전체 메시지를 보호된 컨테이너로)
    else 보안 컨텍스트 있음
        U->>A: 평문 허용 정보 + 비평문 정보가 있으면 전체 메시지를 암호화된 컨테이너로
        Note over X: 평문 허용 정보만 관찰 가능
    end
```

텍스트 설명: 보안 컨텍스트가 없는 단말은 등록 요청에 평문 허용 정보만 담아 보내고, AMF의 NAS 보안 모드 명령 뒤에 전체 메시지를 보호된 컨테이너에 담아 보낸다. 보안 컨텍스트가 있는 단말은 보내야 할 비평문 정보가 있으면 평문 허용 정보와 함께 전체 메시지를 암호화된 컨테이너에 담고 외부 메시지에 무결성 보호를 적용한다. 비평문 정보가 없으면 컨테이너를 생략한다. 두 경우 모두 관측자가 볼 수 있는 것은 평문으로 허용된 정보이며, 보호 대상 정보가 평문으로 보인다면 구현 결함이다. 이 그림은 설명용 모델이며 접속 계층에 별도로 실리는 정보는 따로 본다.

- 모든 시나리오는 공격자가 **무선 구간을 관측하거나 가짜 기지국을 운용할 수 있는 위치**에 있다는 것을 전제로 한다.
- 이 문서는 관측 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 프라이버시(Privacy) | 단말의 보안 능력, 등록 유형, 요청 슬라이스 같은 정보가 관찰될 수 있다 | 평문 허용 정보이거나 구현 결함·접속 계층 별도 탑재인 경우에 한한다 |
| 식별자 기밀성(Confidentiality) | 가입자 식별 부분은 SUCI가 비-Null이면 드러나지 않는다 | Null 방식이면 [01-01](01-01-SUPI_Exposure.md)의 노출이 생긴다 |
| 추적 | 관찰된 임시 식별자·능력 정보가 다른 관측과 결합되어 추적에 쓰일 수 있다 | [01-07](01-07-Temporary_Identity_Tracking.md)의 조건과 결합하는 경우 |
| 서비스 추정 | 요청 슬라이스 정보로 단말이 쓰려는 서비스 유형을 추정할 수 있다 | 시나리오 B·C의 경우 |
| 공격 준비 | 단말 보안 능력 정보가 다운그레이드 시도의 재료가 될 수 있다 | 협상 보호를 우회할 수 있는 다른 조건이 함께 있을 때([02-07](../02-auth-nas/02-07-NAS_Security_Downgrade.md)) |

- 영향의 크기는 **보안 컨텍스트 유무, 구현이 규칙을 지키는지, 사업자 모드 설정**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 초기 메시지의 평문 정보 최소화와 보호 컨테이너 사용 | 표준의 규범 요구 | 시나리오 B를 줄인다. 단말과 AMF 구현이 규칙을 지키는지 시험해야 한다 |
| 비-Null SUCI 사용 | 사업자 설정 | 평문 식별자가 가입자를 직접 드러내지 않게 한다 → [01-01](01-01-SUPI_Exposure.md) |
| 접속 계층 슬라이스 정보 탑재 모드의 제한 | 사업자 설정 | 시나리오 C를 줄인다. 3GPP 접속에서 단말 기본 모드는 접속 계층에 싣지 않는 모드 d이며, 서빙망(Serving Network) AMF는 홈망의 명시적 허용 없이 다른 모드를 지시할 수 없다. 홈망 사업자가 기본 모드를 c로 사전 설정하는 예외가 있다 |
| 보호 전 메시지에 근거한 처리 제한 | 표준 요구와 구현 | 보호 전 메시지로 바꿀 수 있는 상태를 규격 범위로 제한한다 |
| 보안 컨텍스트 유지 | 표준 절차와 구현 | 기존 컨텍스트가 있으면 비평문 정보를 처음부터 보호된 컨테이너로 보낸다. 실제 기밀성은 선택된 NAS 암호화 알고리즘에 따르며 무암호화 알고리즘(NEA0:Null Ciphering Algorithm)이 선택된 특수 상황까지 기밀성이 확보된다고 일반화하지 않는다 |

### 6.2 탐지

- 초기 메시지를 망 쪽에서 분석해 평문에 보호 대상 정보가 들어온 사례(단말 구현 결함)를 기록한다.
- 기존 컨텍스트로 확인·복호화하지 못해 재전송을 요청한 비율을 지표로 본다. 급증하면 컨텍스트 불일치나 위조 시도를 의심한다.

### 6.3 점검

- 단말과 AMF가 초기 메시지에서 평문 허용 정보만 평문으로 다루는지, 보호 대상 정보를 컨테이너로 처리하는지, 접속 계층 슬라이스 정보 모드가 어떻게 설정되어 있는지를 시험한다. NIST CSWP 36F(초안)가 초기 NAS 메시지 보안(Initial NAS Message Security)을 실제 망에서 확인하는 방법을 설명한다. NIST 자료는 3GPP의 규범 요구가 아니라 적용·확인 지침이다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 허용한 평문 정보**와 **구현 결함으로 평문에 들어간 정보**를 나눠 적는다. 평문 허용 정보가 보인다는 사실 자체를 결함으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 초기 NAS 메시지 보호 |
| 3GPP | *3GPP TS 24.501* | 평문 허용 정보 요소와 NAS 컨테이너 |
| 3GPP | *3GPP TS 23.501*, *3GPP TS 38.331* | 접속 계층의 슬라이스 정보 탑재 |
| 미국 | NIST CSWP 36F | 초기 NAS 메시지 보안의 적용·확인 방법(초안) |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 단말·무선 구간 위협 |
| 논문 | P1 | 5G SA 공격 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 보호 전 구간과 초기 메시지
- [01-01 SUPI Exposure](01-01-SUPI_Exposure.md) — 영구 식별자 노출
- [01-05 False Base Station](01-05-False_Base_Station.md) — 보호 전 구간을 이용하는 공격
- [01-12 NAS Message Tampering](01-12-NAS_Message_Tampering.md) — 초기 메시지의 변조·재전송
- [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md) — NAS 보안 하향
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*, *TS 23.501*, *TS 38.331*.
- NIST CSWP 36F, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
