# 01-12. NAS Message Tampering (NAS 메시지 변조·재전송)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

NAS Message Tampering(NAS 메시지 변조)은 단말과 AMF(Access and Mobility Management Function) 사이의 NAS(Non-Access Stratum) 시그널링을 **바꾸거나 위조하거나 예전 메시지를 다시 보내서(재전송) 등록·이동성·세션 절차를 방해하거나 잘못된 상태로 이끄는** 위협이다. NAS 보안이 활성화된 뒤의 메시지는 무결성(Integrity) 보호와 재생 방지(Replay Protection)로 보호되므로, 이 위협이 실제로 성립하는 곳은 **보호가 시작되기 전의 구간, 규격이 무결성 보호 없이 처리하도록 허용한 메시지, 보호가 없는 알고리즘이 선택된 예외, 구현 결함**이다.

- 이 문서는 01-12 NAS Message Tampering과 01-13 NAS Replay(과거 NAS 메시지 재전송)를 다룬다. 변조와 재전송은 막는 장치(무결성 보호와 COUNT 기반 재생 방지)가 같고, 성립하는 구간도 같다.
- 초기 NAS 메시지에서 평문으로 보이는 정보는 [01-11 Initial NAS Information Exposure](01-11-Initial_NAS_Information_Exposure.md), 보안 협상을 약하게 만드는 공격은 [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md), 등록 해제 절차의 악용은 [02-09 Deregistration Abuse](../02-auth-nas/02-09-Deregistration_Abuse.md)에서 다룬다.
- NAS 보호의 원리는 [NAS & Access Stratum Security 2.2 보호의 세 가지 효과](../../fundamentals/nas-access-stratum-security.md#22-보호의-세-가지-효과)와 [3.6 보호 전 구간과 초기 메시지](../../fundamentals/nas-access-stratum-security.md#36-보호-전-구간과-초기-메시지)에 있다. 이 문서는 그 보호가 **어디서 약해지는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 변조·재전송이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 보안 활성화(Security Activation) 전 NAS 메시지 | 등록 요청(Registration Request), 식별·인증 관련 메시지 | 보호가 아직 없는 구간의 메시지 |
| 무결성 보호 없이 처리가 허용된 메시지 | 일부 거부·식별·인증 관련 메시지 | 보안 수립 전에도 단말이나 망이 처리해야 하는 메시지 |
| 보호된 NAS 메시지 | 보안 활성화 이후의 메시지 | 무결성 보호와 NAS COUNT 기반 재생 방지를 받는다 |
| NAS COUNT와 보안 컨텍스트 | 재생 방지의 기준 | 상향·하향(Uplink/Downlink)을 따로 관리하는 순서 값 |
| 단말·AMF의 상태 | 등록 상태, 타이머, 재시도 동작 | 변조된 메시지가 바꾸려는 대상 |

- 핵심 표면은 **단말이나 망이 무결성 확인 없이 받아들이는 메시지**다. 무결성 보호가 적용된 메시지를 바꾸면 검증에 실패해 버려진다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 보안 활성화 전 구간 | NAS 보안 모드 절차(Security Mode Control Procedure)가 끝나기 전의 메시지는 무결성 보호를 받지 못한다 | 표준이 허용한 구조 | 공격자가 보호 전 구간의 메시지를 가로채거나 위조해 상대에게 전달할 수 있음(가짜 기지국(False Base Station) 등) |
| 무결성 없이 처리가 허용된 메시지 | 규격은 보안 수립 전에도 처리해야 하는 메시지를 단말 수신 쪽과 AMF 수신 쪽으로 나눠 정한다. 단말 쪽에는 SUCI를 요청하는 식별 요청(Identity Request), 인증 요청(Authentication Request)·결과·거부, 특정 원인값(Cause Value)을 제외한 등록 거부(Registration Reject)·서비스 거부(Service Reject), 전원 차단(Switch-off)이 아닌 등록 해제 수락(Deregistration Accept) 등이 있고, AMF 쪽에는 등록 요청, SUCI 식별 응답(Identity Response), 인증 응답(Authentication Response)·실패, 보안 모드 거부(Security Mode Reject), 등록 해제 요청(Deregistration Request)·수락 등이 있다. 보안 메시지 교환(Secure Exchange of NAS Messages)이 수립된 뒤에는 무결성 검증에 실패한 메시지를 원칙적으로 처리하지 않는다 | 표준이 허용한 구조와 그 처리 규칙 | 해당 메시지를 위조해 단말에 전달하고, 단말이 규칙에 따라 그 메시지를 처리 |
| 처리 규칙을 넘는 구현 | 무결성 보호 없는 메시지를 규격이 허용한 범위보다 넓게 받아들이거나, 허용된 메시지에 대해 규격이 정한 제한(재시도, 상태 처리 등)을 지키지 않는다 | 구현 결함(규격 위반) | 해당 결함이 있는 단말·AMF |
| 보호 없는 알고리즘 | 무결성 무보호 알고리즘(NIA0, NIA:NR Integrity Algorithm의 Null 방식)은 일반 단말 세션에서 임의로 고를 수 있는 알고리즘이 아니다. 규격 예외는 미인증 단말의 긴급 서비스 세션과, 유선 접속 게이트웨이(W-AGF:Wireline Access Gateway Function)가 FN-RG(Fixed Network Residential Gateway)·N5GC(Non-5G-Capable) 장치를 대신하거나 5G-RG(5G Residential Gateway)가 AUN3(Authenticable Non-3GPP) 장치를 대신하는 경우다. 미인증 긴급 세션(Unauthenticated Emergency Session) 지원이 요구되지 않는 배포에서는 AMF가 NIA0을 비활성화해야 한다. NIA0이 선택되면 무결성 보호와 재생 방지가 없다 | 규격 예외와 구성 오류 | 규격 예외에 해당하지 않는 세션에서 무보호 알고리즘이 선택되는 구성·구현 |
| 재생 방지 처리 결함 | 수신 측은 같은 보안 컨텍스트에서 이미 수락한 NAS COUNT를 다시 수락하지 않아야 한다(내용이 같은지로 판단하는 방식이 아니다). 이 확인을 하지 않거나 COUNT 관리를 잘못하는 구현 | 구현 결함 | 공격자가 과거의 보호된 메시지를 저장했다가 다시 전달 |
| 보호된 메시지의 투명 중계(Transparent Relay)·차단 | 보호된 메시지는 바꿀 수 없지만 전달하지 않거나 지연시킬 수 있다 | 구조적 한계 | 공격자가 단말과 망 사이에 중계 위치를 확보([01-05](01-05-False_Base_Station.md)) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 보안 수립 전 메시지와 무결성 없이 처리가 허용된 메시지는 절차를 시작하기 위해 규격이 허용한 구조다. 위반은 허용 범위를 넘는 처리, NIA0의 범위 밖 사용, 재생 방지 확인 누락이다.
- 무결성 보호는 메시지가 해당 보안 컨텍스트의 키를 가진 쪽이 만들었고 바뀌지 않았음을 확인한다. 메시지를 지우거나 늦추는 것까지 막지는 않는다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 보호 전 거부 메시지 위조 | 가짜 기지국 등으로 단말에 하향 메시지를 보낼 수 있는 공격자 | 단말이 보안 수립 전 상태이고, 위조 메시지가 규격상 무결성 없이 처리가 허용된 종류이며, 단말이 그 처리 규칙에 따라 상태를 바꿈 | 등록 실패·재시도 지연 같은 서비스 방해. 어떤 처리를 하는지는 메시지 종류와 단말의 처리 규칙에 따라 다르다 |
| B. 보호 전 상향 메시지 변조 | 단말과 망 사이 중계 위치 | 보안 수립 전 상향 메시지이고, 변조된 내용이 이후 보안 모드 절차의 확인으로 걸러지지 않음. 단말 보안 능력(UE Security Capability)은 AMF가 무결성 보호된 보안 모드 명령(Security Mode Command)에 되돌려 담고 단말이 자신이 보낸 값과 대조하므로, 변조되면 단말이 보안 모드 명령을 수락하지 않는다 | 절차의 혼란. 단말 보안 능력처럼 이후 보호된 메시지로 재확인되는 정보는 변조가 드러난다([02-07](../02-auth-nas/02-07-NAS_Security_Downgrade.md)) |
| C. 범위 밖 처리 결함 이용 | 단말 또는 AMF에 위조 메시지를 보낼 수 있는 위치 | 구현이 무결성 보호 없는 메시지를 허용 범위보다 넓게 처리함 | 구현 결함이 허용하는 상태 변경 |
| D. 과거 보호 메시지 재전송 | 과거 보호된 메시지를 저장할 수 있는 관측자 | 수신 측이 COUNT 확인을 하지 않거나 잘못 관리함 | 이미 처리된 요청을 다시 일으켜 절차를 혼란시킴. 정상 구현에서는 버려진다 |
| E. 보호된 메시지의 차단·지연 | 중계 위치 | 메시지를 바꾸지 않고 전달하지 않거나 늦춤 | 타이머 만료·재시도로 인한 서비스 지연. 내용 변조는 아니다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격자
    participant U as 단말
    participant A as AMF
    Note over U,A: NAS 보안 활성화 전
    X->>U: 위조 메시지 (무결성 없이 처리가 허용된 종류)
    Note over U: 규격의 처리 규칙에 따라 처리
    Note over U,A: NAS 보안 활성화 후
    X->>U: 변조 또는 재전송한 보호 메시지
    Note over U: 무결성 검증 실패 또는 이미 수락한 COUNT로 폐기
```

텍스트 설명: NAS 보안이 활성화되기 전에는 공격자가 위조한 메시지 중 규격이 무결성 없이 처리하도록 허용한 종류가 단말에서 처리될 수 있으며, 처리 방식은 규격의 규칙에 따른다. 보안이 활성화된 뒤에는 공격자가 메시지를 바꾸면 무결성 검증에 실패하고, 예전 메시지를 다시 보내면 이미 수락한 COUNT라서 버려진다. 이 그림은 설명용 모델이며 실제 처리 규칙은 메시지 종류와 단말 상태에 따라 다르다.

- 모든 시나리오는 공격자가 **단말과 망 사이에 메시지를 넣거나 가로챌 수 있는 위치**(가짜 기지국, 중계)에 있다는 것을 전제로 한다.
- 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 등록 실패, 재시도 지연, 서비스 중단 | 위조 메시지가 처리 규칙에 따라 받아들여지거나 메시지가 차단된 경우에 한한다 |
| 무결성(Integrity) | 절차의 상태가 의도하지 않은 쪽으로 바뀔 수 있다 | 보호 전 구간이거나 구현 결함이 있는 경우 |
| 보안 수준 | 협상에 영향을 주려는 시도의 재료가 될 수 있다 | 이후 보호된 확인 절차로 걸러지지 않는 경우([02-07](../02-auth-nas/02-07-NAS_Security_Downgrade.md)) |
| 기밀성(Confidentiality) | 이 위협만으로 보호된 NAS 내용이 드러나지는 않는다 | 다른 경로와 결합하지 않는 한 |

- 영향은 **보호가 시작되었는지, 위조한 메시지가 무결성 없이 처리가 허용된 종류인지, 구현이 처리 규칙을 지키는지**에 달려 있다. 영향은 대부분 서비스 방해 쪽이며, 보호된 메시지의 내용 변경은 정상 구현에서 성립하지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| NAS 무결성 보호와 COUNT 기반 재생 방지 | 표준의 규범 요구 | 보안 활성화 이후의 변조와 같은 보안 컨텍스트 안의 재전송을 막는다. NIA0이 선택된 경우에는 재생 방지가 활성화되지 않는다. 보호 전 구간과 차단·지연·폐기 같은 가용성 공격은 막지 못한다 |
| 무결성 없는 메시지의 처리 범위를 규격대로 제한 | 표준 요구와 구현 | 시나리오 A·C의 영향을 줄인다. 단말과 AMF가 처리 규칙을 지키는지 시험해야 한다 |
| 무보호 무결성 알고리즘(NIA0)의 범위 제한 | 표준 예외와 사업자 설정 | 규격 예외(미인증 긴급 세션, W-AGF·5G-RG 대리 동작) 밖에서 선택되지 않도록 허용 목록(Allowlist)·우선순위를 구성하고, 긴급 세션 지원이 요구되지 않는 배포에서는 비활성화한다 |
| 보안 모드 절차의 보호된 재확인 | 표준의 규범 요구 | 보호 전에 오간 단말 보안 능력 등이 변조되었는지 이후에 드러나게 한다 |
| 가짜 기지국 대응 | 운영 통제 | 시나리오의 전제(중계·삽입 위치)를 줄인다 → [01-05](01-05-False_Base_Station.md) |

### 6.2 탐지

- AMF에서 무결성 검증 실패, 이미 수락한 COUNT의 메시지, 보안 수립 전 단계에서 반복되는 비정상 실패를 기록하고 본다.
- 특정 지역에서 등록 실패·재시도가 몰리면 가짜 기지국과 함께 의심한다.

### 6.3 점검

- 단말과 AMF가 무결성 보호 없는 메시지를 규격이 허용한 범위만 처리하는지, COUNT 확인이 동작하는지, NIA0이 규격 예외 밖에서 선택되지 않는지를 시험한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격이 허용한 보호 전 처리**와 **허용 범위를 넘는 구현 결함**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | NAS 무결성·재생 방지, NIA0 예외 |
| 3GPP | *3GPP TS 24.501* | 무결성 보호 없이 처리가 허용되는 메시지와 처리 규칙 |
| 미국 | NIST CSWP 36F | 초기 NAS 메시지 보안(Initial NAS Message Security)의 적용·확인 방법(초안) |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 시그널링 위협 정리 |
| 논문 | P1 | 5G SA 공격 조사(NAS 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — NAS 보호와 보호 전 구간
- [01-11 Initial NAS Information Exposure](01-11-Initial_NAS_Information_Exposure.md) — 초기 메시지의 평문 정보
- [01-05 False Base Station](01-05-False_Base_Station.md) — 삽입·중계 위치를 만드는 공격
- [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md), [02-09 Deregistration Abuse](../02-auth-nas/02-09-Deregistration_Abuse.md) — NAS 보안 하향, 등록 해제 악용
- [Security Risks 01. UE & Privacy](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*.
- NIST CSWP 36F, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
