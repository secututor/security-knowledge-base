# 07-05. Slice Configuration Tampering (슬라이스 관리·설정 변조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Slice Configuration Tampering(슬라이스 설정 변조)은 슬라이스를 만들고 바꾸고 없애는 **관리 계층의 요청·설정·절차를 부당하게 이용해, 슬라이스의 구성·자원 몫·격리 배치·수명주기(Lifecycle)를 의도와 다르게 바꾸는 위협**이다. 슬라이스는 관리 시스템이 고객 요구를 슬라이스 요구사항(network slice requirements)으로 바꾸고, 이를 무선·코어·전송·가상화 자원의 구성으로 내려보내 만들어진다. 이 경로 어딘가의 요청이나 설정이 바뀌면 단말 쪽 보호가 정상이어도 슬라이스 자체가 다른 모습으로 운영된다.

- 이 문서는 07-05 Slice Configuration Tampering과 함께 07-06 Slice Lifecycle Attack(생성·변경·삭제 단계 공격), 07-07 Slice Provisioning Attack(프로비저닝 과정 공격), 07-10 Slice Management API Attack(슬라이스 관리 API 공격)을 다룬다. 네 이슈는 **슬라이스 관리 계층의 권한과 절차를 공격한다**는 점이 같다.
- 슬라이스 격리가 깨진 결과는 [07-03 Slice Isolation Failure](07-03-Slice_Isolation_Failure.md), 자원 몫을 바꿔 생기는 굶김은 [07-04 Cross-Slice DoS](07-04-Cross-Slice_DoS.md), 가상화 관리·오케스트레이터 자체의 장악은 [08-08 Orchestrator Compromise](../08-nfv-cloud/08-08-Orchestrator_Compromise.md), 배포 이미지의 변조는 [08-04 Container Image Tampering](../08-nfv-cloud/08-04-Container_Image_Tampering.md), 운영 중 보안 설정 오류 일반은 [10-05 5G Security Misconfiguration](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md)에서 다룬다.
- 슬라이스 격리의 층과 관리 층의 보호 범위는 [Slicing, Virtualization & O-RAN Security 3.3 슬라이스 격리의 층](../../fundamentals/slicing-virtualization-oran-security.md#33-슬라이스-격리의-층)에 있다. 이 문서는 그 가운데 **관리 층**을 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 공격이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 슬라이스 관리 서비스(Network Slice Management Service)와 그 API | 슬라이스·슬라이스 하위망(Network Slice Subnet)의 할당·변경·해제 요청 | 3GPP 관리 시스템은 서비스 기반 관리 구조(SBMA:Service Based Management Architecture)에서 관리 서비스의 생산자·소비자(MnS producer·MnS consumer) 관계로 슬라이스 관리를 정의한다. 관리 서비스 구조(Management service architecture)는 *3GPP TS 28.533*에, 슬라이싱 관리 프레임워크(Network slicing management framework)는 *3GPP TS 28.530*에 있다 |
| 슬라이스 요구사항과 관리 모델(NRM:Network Resource Model) | 슬라이스가 지켜야 할 요구(성능·범위·단말 수 등)와 하위망별 요구 | 관리 모델의 객체와 속성으로 표현되어 하위 구성으로 내려간다 |
| 망 기능(NF:Network Function) 설정 | 슬라이스 식별 정보(S-NSSAI:Single Network Slice Selection Assistance Information)의 지원 목록, 선택·수용 통제(NSAC:Network Slice Admission Control) 기준, 무선 자원 비율(RRM policy ratio) | 슬라이스 관리 결과는 슬라이스 구성요소(Network slice constituents)의 프로비저닝과 구성에 반영되며, AMF(Access and Mobility Management Function)·NSSF(Network Slice Selection Function)의 슬라이스 지원·선택 정보와 기지국의 무선 자원 설정이 관리 대상에 포함될 수 있다. 관리 결과가 실제 망 기능 설정으로 반영되는 절차는 사업자 관리 구조와 구현에 따른다 |
| 가상화 배치 | 슬라이스 망 기능의 배치 위치, 전용·공유 여부, 자원 예약 | 3GPP 관리 시스템과 연동되는 ETSI NFV 관리·오케스트레이션(ETSI NFV MANO) 같은 3GPP 밖 관리 시스템으로 실현할 수 있다. 3GPP 슬라이스 관리가 그 세부 배치 방식을 직접 정하지는 않는다 |
| 수명주기 단계(Lifecycle phases) | 준비, 개통, 운영, 해제(Preparation, Commissioning, Operation, Decommissioning) | 단계마다 다른 작업과 권한이 쓰인다. 운영 단계의 비활성화(Deactivation)는 인스턴스를 유지한 채 서비스만 멈추는 것이고, 해제는 인스턴스를 종료하는 것이다 |
| 외부 소비자 접점 | 슬라이스 고객(임차인(Tenant))이 쓰는 주문·조회·변경 인터페이스 | 사업자가 관리 기능(MnF:Management Function) 일부를 고객에게 열 수 있다 |
| 자동화 | 의도 기반 관리(Intent-based Management), 분석 결과에 따른 자동 변경 | 사람 승인 없이 설정이 바뀔 수 있다 |

- 핵심 표면은 **관리 요청이 설정으로 바뀌는 경로 전체**다. 관리 계층은 여러 슬라이스와 여러 망 기능을 한 번에 바꿀 수 있어 권한이 모인다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 관리 상호작용의 인증·인가(Authorization) | 규격은 관리 서비스 소비자가 사업자 신뢰 도메인(operator's trust domain) 밖에 있을 때 TLS(Transport Layer Security) 기반 상호 인증(Mutual Authentication)과 무결성(Integrity)·재전송 방지(Replay Protection)·기밀성(Confidentiality) 보호를 요구한다. 인증은 인증서 기반 방식이나 규격이 허용한 사전 공유 키(PSK:Pre-Shared Key) 기반 TLS 방식으로 할 수 있고, 요청 인가는 OAuth 기반 또는 관리 서비스 생산자(MnS producer)의 로컬 정책(Local policy) 기반으로 한다. 신뢰 도메인 안의 관리 상호작용도 인증·인가 대상이며, 인증 기능의 배치와 세부 접근 통제(Access Control)는 사업자 관리 구조에 따른다 | 표준 구조와 사업자 설정 | 관리 서비스에 도달할 수 있는 위치, 넓은 인가 정책 |
| 관리 자격 증명(Credential)·관리 접근의 침해 | 운영자 계정, 자동화 계정, 관리 시스템 사이 연동 자격 증명이 유출되면 정상 권한으로 변경할 수 있다 | 운영 | 자격 증명 침해, 관리 접근 경로 노출 |
| 임차인 범위 설정 | 고객에게 연 관리 기능의 범위가 자기 슬라이스·자기 자원으로 제한되지 않으면, 한 고객이 다른 고객의 슬라이스 정보를 조회하거나 바꿀 수 있다 | 구현·사업자 설정 | 고객 쪽 관리 접근, 객체 단위 인가(Object-Level Authorization) 미흡 |
| 요구사항 값의 검증 | 관리 시스템이 요청된 요구 값(단말 수, 범위, 공유 여부)을 사업자 정책·용량·계약과 대조하지 않으면, 부당한 요구가 그대로 하위 구성으로 내려간다 | 구현·사업자 운영 | 요청 권한, 값 범위·정책 검증 미흡 |
| 변경의 전파 | 한 번의 관리 변경이 여러 망 기능·하위망 설정으로 자동 전파된다. 변경 검토와 단계적 적용(Staged rollout)이 없으면 오류나 악의적 변경이 넓게 바로 반영된다 | 구조적 특성과 사업자 운영 | 자동 전파, 변경 검토·되돌리기(Rollback) 절차 부족 |
| 해제 단계의 정리 | 해제 뒤 망 기능 설정·자원·데이터가 남거나, 반대로 사용 중인 슬라이스가 잘못 해제된다 | 운영 | 해제 절차의 확인·정리 미흡, 해제 권한 침해 |
| 배치 정보의 변경 | 전용 배치·분리 배치를 요구한 슬라이스의 망 기능이 공유 자원으로 옮겨지면 격리가 약해진다 | 사업자 운영 | 가상화 배치 정보에 대한 변경 권한 → [08. NFV & Cloud](../08-nfv-cloud/README.md) |
| 자동화 입력의 신뢰 | 의도 기반 관리나 분석 결과로 설정을 바꾸는 자동화가 입력의 출처와 변경 범위를 제한하지 않는다 | 구현·사업자 설정 | 자동화 입력의 조작, 변경 범위 제한 없음 |
| 관리 시스템의 처리 결함 | 비정상 관리 요청을 처리하다 관리 시스템이 잘못된 구성을 만들거나 멈춘다 | 구현 결함 | 해당 결함과 요청을 보낼 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 관리 서비스 구조와 자동 전파는 표준 구조이고, 위험을 가르는 것은 관리 접근의 인증·인가, 임차인 범위, 요구 값 검증, 변경 통제(Change Control), 해제 정리다.
- 관리 계층은 단말과 망 사이 보호(NAS·AS 보호)의 대상이 아니다. 관리 권한이 침해되면 공격자가 표준 관리 절차로 유효한 설정 변경을 요청할 수 있다. 관리 시스템과 망 기능은 설정의 형식·범위·상태 전이·일관성을 검증할 수 있지만, 그 변경이 사업자의 상위 업무 의도와 보안 정책(Security Policy)에 맞는지까지 독립적으로 판단한다는 보장은 없다(이 지식베이스의 위협 모델(Threat Model)).
- 관리 보안은 세 단계로 나눠 본다. 관리 서비스 인증은 요청한 소비자가 누구인지, 관리 서비스 인가는 그 소비자가 어떤 관리 서비스를 쓸 수 있는지, 관리 작업 인가는 그 소비자가 특정 슬라이스 인스턴스·하위망을 생성·변경·종료할 수 있는지를 확인한다. 관리 서비스에 접근할 수 있다는 것이 모든 슬라이스의 변경 권한을 뜻하지는 않으며, 세분화 수준은 노출한 관리 서비스와 사업자 권한 정책에 따른다.

**4G와의 차이.** 4G 망도 운용 관리(OAM:Operations, Administration and Maintenance) 시스템으로 망 요소(Network Element) 설정을 바꿨고, 관리 접근 침해는 그때도 큰 위험이었다. 4G에도 전용 코어망(DECOR:Dedicated Core Networks), 망 공유(Network Sharing), 접속점 이름(APN:Access Point Name) 기반 서비스 분리 같은 분리·공유 기능이 있었다. 다만 고객 요구를 받아 무선·코어·전송 자원을 조합하고 슬라이스 인스턴스의 생성·변경·해제를 통합 관리하는 5G와 같은 종단 간 슬라이싱 관리 프레임워크는 없었다. 5G는 슬라이스 단위의 생성·변경·해제를 관리 서비스로 자동화하고 일부를 고객에게 개방할 수 있어, **관리 요청 하나가 여러 영역의 설정을 바꾸는 구조**와 **고객이 관리 접점에 닿는 구조**가 새 표면이 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 침해된 관리 계정의 설정 변경 | 운영자·자동화 계정이나 관리 연동 자격 증명의 침해 | 변경 검토·이중 승인(dual approval)이 없고 계정 권한이 넓음 | 슬라이스 요구·자원 몫·허용 범위 변경 → [07-04](07-04-Cross-Slice_DoS.md) |
| B. 고객 관리 접점에서 다른 고객 슬라이스 접근 | 한 고객의 정상 관리 접근 | 관리 API가 객체 단위로 고객 범위를 확인하지 않음 | 다른 고객 슬라이스의 정보 조회나 변경 → [07-03](07-03-Slice_Isolation_Failure.md) |
| C. 부당한 프로비저닝 요청 | 고객 관리 접근 또는 침해된 관리 소비자 | 요청 값이 정책·용량과 대조되지 않음 | 과도한 자원 예약, 다른 슬라이스의 몫 감소 |
| D. 사용 중 슬라이스 해제·변경 | 해제·변경 권한을 가진 계정의 침해나 오조작 | 해제 전 영향 확인과 승인이 없음 | 슬라이스 서비스 중단 |
| E. 전용 배치의 공유 전환 | 가상화 배치 정보에 대한 변경 권한 | 배치 요구와 실제 배치의 대조가 없음 | 격리 약화, 다른 슬라이스와 같은 자원 사용 → [08. NFV & Cloud](../08-nfv-cloud/README.md) |
| F. 자동화 입력 조작 | 자동화가 쓰는 입력(분석 결과·의도 표현(Intent expression))에 영향을 줄 수 있는 위치 | 자동화의 변경 범위·승인 조건이 없음 | 사람 확인 없는 설정 변경 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    C["관리 요청<br>(고객·운영자·자동화)"]
    M["슬라이스 관리 서비스"]
    Q1["확인 지점<br>인증·인가, 고객 범위, 값 검증, 변경 승인"]
    S["하위망 관리<br>무선·코어·전송"]
    V["가상화 관리·오케스트레이션"]
    N["망 기능 설정·배치"]
    C --> M
    M --- Q1
    M --> S
    M --> V
    S --> N
    V --> N
```

텍스트 설명: 고객, 운영자, 자동화가 보낸 관리 요청은 슬라이스 관리 서비스에서 하위망 관리(무선·코어·전송)와 가상화 관리·오케스트레이션으로 나뉘어 내려가고, 최종적으로 망 기능의 설정과 배치가 된다. 요청이 하위로 내려가기 전 슬라이스 관리 서비스에서 인증·인가, 고객 범위, 요구 값 검증, 변경 승인을 확인해야 한다. 이 확인이 빠지면 아래 단계는 받은 요청을 정상 설정으로 반영한다. 이 그림은 설명용 모델이며 실제 관리 구성과 확인 위치는 사업자 구성에 따라 다르다.

- 시나리오 A·D·E는 **관리 계정이나 관리 권한의 침해·오조작**을, B·C는 **고객 쪽 관리 접근**을, F는 **자동화 입력에 영향을 줄 수 있는 위치**를 전제로 한다.
- 이 문서는 관리 요청 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 슬라이스 중단, 다른 슬라이스의 자원 부족 | 해제·자원 몫 변경이 검토 없이 반영된 경우 |
| 무결성(Integrity) | 슬라이스 요구·허용 범위·배치가 의도와 다르게 운영 | 변경 권한을 얻었거나 값 검증이 약한 경우 |
| 기밀성(Confidentiality) | 다른 고객 슬라이스의 구성·사용 정보 노출 | 고객 범위 확인이 약한 경우 |
| 격리 | 전용 배치가 공유로 바뀌어 격리 약속과 실제가 어긋남 | 배치 정보가 바뀐 경우 → [07-03](07-03-Slice_Isolation_Failure.md) |
| 영향 범위 | 한 슬라이스부터 관리 계층이 다루는 모든 슬라이스까지 | 침해된 권한의 범위에 따라 다르다 |

- 영향의 크기는 **침해된 관리 권한의 범위, 변경 검토와 단계적 적용, 고객 범위 확인**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 관리 상호작용의 상호 인증·메시지 보호와 요청 인가 | 표준이 정의한 수단(신뢰 도메인 밖 소비자에는 TLS 보호 요구), 신뢰 도메인 안의 인증·인가 배치는 사업자 관리 구조 | 알 수 없는 관리 요청을 막는다. 침해된 정상 계정은 막지 못한다 |
| 관리 계정의 최소 권한(Least Privilege)과 작업별 분리(조회·변경·해제) | 사업자 운영 | 시나리오 A·D의 범위를 줄인다 → [PAM](../../../security-fundamentals/access-control/pam.md) |
| 고객 관리 접점의 객체 단위 고객 범위 확인 | 구현·사업자 설정 | 시나리오 B를 줄인다 → [API Security](../../../security-fundamentals/web-app-security/api-security.md) |
| 요구 값의 정책·용량·계약 대조 | 구현·사업자 운영 | 시나리오 C를 줄인다. 정책 범위 안의 부당한 요청은 남는다 |
| 중요 변경·해제의 영향 확인, 이중 승인, 단계적 적용과 되돌리기 | 사업자 운영 | 시나리오 A·D의 피해를 줄인다. 긴급 변경(Emergency Change) 절차가 우회로가 되지 않게 관리한다 |
| 배치 요구와 실제 배치의 주기적 대조 | 사업자 운영 | 시나리오 E를 찾아 되돌린다 |
| 자동화의 변경 범위·한도와 사람 확인 조건 | 구현·사업자 설정 | 시나리오 F를 줄인다 → [Network Analytics & Automation Security](../../../ai-security/telecom-ai-security/network-analytics-automation-security.md) |
| 해제 절차의 정리 확인(설정·자원·데이터) | 사업자 운영 | 해제 뒤 남는 구성과 데이터를 줄인다 |

### 6.2 탐지

- 슬라이스 관리 요청(할당·변경·해제)의 주체, 대상, 변경 전후 값을 기록하고, 평소와 다른 주체·시간·규모의 변경을 경보한다.
- 고객 계정이 자기 범위 밖의 객체를 요청한 실패 기록을 본다.
- 관리 시스템의 의도된 구성(Intended configuration)과 망 기능·가상화 배치의 실제 구성을 주기적으로 비교해 차이를 찾는다.

### 6.3 점검

- 관리 접근의 인증·인가 방식, 계정별 권한, 고객 관리 접점의 범위 확인, 요구 값 검증, 변경 승인·되돌리기 절차, 배치 대조, 자동화 한도, 해제 정리를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(관리 서비스 구조, 신뢰 도메인 밖 소비자의 보호 요구)**와 **사업자 설정·운영(권한, 범위 확인, 변경 통제, 자동화 한도)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 28.530* | 슬라이스 관리 개념·사용 사례·요구사항, 수명주기 단계 |
| 3GPP | *3GPP TS 28.531* | 슬라이스·슬라이스 하위망의 프로비저닝 절차 |
| 3GPP | *3GPP TS 28.533* | 서비스 기반 관리 구조 |
| 3GPP | *3GPP TS 28.541* | 슬라이스 관리 모델 |
| 3GPP | *3GPP TS 33.501* | 슬라이스 관리 상호작용 보안 |
| ETSI | ETSI NFV 규격 시리즈 | 가상화 관리·오케스트레이션과의 연동 |
| 미국 | CISA·NSA 5G 자료 | 슬라이싱 위협 벡터 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) | 슬라이스 관리 통제 |
| 논문 | P5, P6 | 슬라이싱 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 슬라이스 격리의 층과 관리 층
- [07-03 Slice Isolation Failure](07-03-Slice_Isolation_Failure.md) — 슬라이스 격리 실패
- [07-04 Cross-Slice DoS](07-04-Cross-Slice_DoS.md) — 자원 몫 변경에 따른 굶김
- [08-04 Container Image Tampering](../08-nfv-cloud/08-04-Container_Image_Tampering.md) — 배포 이미지 변조
- [08-08 Orchestrator Compromise](../08-nfv-cloud/08-08-Orchestrator_Compromise.md), [10-05 5G Security Misconfiguration](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md) — 오케스트레이터 장악, 보안 설정 오류
- [Security Risks 07. Network Slicing](README.md)

## 출처

- 3GPP, *TS 28.530*, *TS 28.531*, *TS 28.533*, *TS 28.541*, *TS 33.501*. ETSI NFV 규격 시리즈.
- CISA·NSA 5G 자료, ENISA 5G 통제 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
