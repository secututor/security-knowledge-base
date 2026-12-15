# 08-10. Hardware/Platform Integrity Failure (서버 플랫폼 무결성 실패)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, NIST=미국 국립표준기술연구소, SP=Special Publication, TCG=Trusted Computing Group, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Hardware/Platform Integrity Failure(플랫폼 무결성 실패)는 5G 망 기능(NF:Network Function)이 실행되는 **서버의 하드웨어·펌웨어·부팅 과정·원격 관리 기능 중 어딘가가 변조되었거나, 변조되지 않았음을 확인할 수 없어 그 위의 가상화 기반(NFVI:NFV Infrastructure)과 망 기능을 신뢰할 수 없는** 문제다. 플랫폼은 하이퍼바이저·운영체제·컨테이너 런타임보다 아래에 있으므로, 여기가 변조되면 위 계층의 격리와 보호가 정상으로 보여도 우회될 수 있다.

- 이 문서는 08-10을 다룬다. 실행 경계(VM·컨테이너·하이퍼바이저)의 탈출은 [08-01 VM Escape](08-01-VM_Escape.md), 소프트웨어 이미지의 변조는 [08-04 Container Image Tampering](08-04-Container_Image_Tampering.md), 관리 계층의 장악은 [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md), 제조·유통 단계를 포함한 공급 경로 전체는 [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md)에서 다룬다. 이 문서는 **운영 중인 서버 플랫폼의 무결성과 그 확인**에 초점을 둔다.
- NIST CSWP 36B는 하드웨어 신뢰 루트(Hardware Root of Trust)와 TPM 기반 측정·원격 증명(Remote Attestation)으로 5G 서버 플랫폼의 신뢰 상태(Trust status)를 검증하고, 그 결과를 클라우드 네이티브 망 기능(CNF:Cloud-native Network Function)의 배치 정책(Placement policy)에 연결하는 방식(원격 증명 서버의 신뢰 상태와 서버 자산 태그(Server asset tag)를 확인해 신뢰 기준을 만족하는 서버에만 배치)을 제시한다. 기기 증명(Device attestation)의 일반 원리와 한계는 [Identity-Centric Architecture](../../../security-fundamentals/security-architecture/identity-centric-architecture.md), 가상화의 하드웨어 기반 보호는 [Virtualization Security 3.4 하드웨어 기반 보호](../../../cloud-security/fundamentals/virtualization-security.md#34-하드웨어-기반-보호)에 있다.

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
| 플랫폼 펌웨어 | 시스템 펌웨어(BIOS:Basic Input/Output System·UEFI:Unified Extensible Firmware Interface), 장치 펌웨어(네트워크 카드·저장 장치·가속기) | 운영체제보다 먼저 실행되고 하드웨어를 직접 다룬다 |
| 부팅 과정 | 부트 로더, 커널, 하이퍼바이저의 적재 순서 | 앞 단계가 다음 단계를 적재한다 |
| 하드웨어 신뢰 루트 | TPM(Trusted Platform Module) 같은 보안 칩, 프로세서의 신뢰 기능 | 측정값(Measurements)을 PCR(Platform Configuration Register)에 누적(extend) 방식으로 기록하고, 선택한 PCR 값의 증명(quote)에 증명 키(AK:Attestation Key)로 서명한다 |
| 원격 관리 기능 | 보드 관리 제어기(BMC:Baseboard Management Controller) 같은 대역 외 관리(Out-of-Band (OOB) management) | 운영체제와 별개로 전원·콘솔·펌웨어 갱신을 제어한다 |
| 측정 기준값(Reference Values)과 증명 검증(attestation verification) | 정상 상태의 기준값, 증명을 검증하는 서비스 | 증명 결과를 판단하는 근거다 |
| 엣지·원격 사이트의 서버 | 기지국·엣지 사이트에 놓인 서버 | 물리 접근 통제(Access Control)가 데이터센터보다 약할 수 있다 |

- 핵심 표면은 **운영체제 아래에서 실행되는 모든 코드와 그것을 확인하는 수단**이다. 플랫폼이 변조되면 그 위 계층의 로그와 보안 도구도 변조된 상태를 보지 못할 수 있다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 펌웨어 변조 | 펌웨어 갱신 경로의 서명 검증이 약하거나 꺼져 있으면 변조된 펌웨어가 설치된다 | 구현·사업자 설정 | 갱신 권한이나 관리 기능 접근, 펌웨어 서명 검증 미흡 |
| 부팅 검증의 구분 | 보안 부팅(Secure Boot)은 서명이 맞지 않는 다음 단계의 실행을 막고, 측정 부팅(Measured Boot)은 부팅 구성요소와 관련 설정을 측정해 이벤트 로그와 PCR에 기록할 뿐 실행을 막지 않는다. 두 기능은 함께 쓸 수 있고, 보안 부팅의 보호 범위는 이미지 인증 정책(Image authentication policy)과 플랫폼 구성에 따른다. 측정값은 누군가 검증해야 의미가 있다 | 구조적 특성과 사업자 설정 | 보안 부팅 꺼짐, 측정값 미검증 |
| 증명의 범위 | 원격 증명은 플랫폼에서 수집한 측정값과 증명 정보를 검증해 설정된 신뢰 기준을 만족하는지 판단한다. 부팅 측정 기반 증명은 측정 대상과 시점에 한정되므로, 측정되지 않은 구성요소, 기준값 자체의 오류, 부팅 뒤 실행 중 변조는 자동으로 드러나지 않는다. PCR 값만으로는 무엇이 측정되었는지 알기 어려워 이벤트 로그를 함께 보며, 재사용된 증명은 현재 상태를 반영하지 못하므로 새 난수(nonce)로 신선도(Freshness)를 확인한다. 이 한계는 실행 중 무결성 측정(Runtime integrity measurement), 지속적 증명(Continuous attestation), 배치 정책 연동으로 보완한다 | 구조적 특성 | 부팅 뒤 변조, 측정 범위 밖 구성요소, 기준값 관리 미흡 |
| 증명 결과의 미사용 | 증명을 수집해도 그 결과로 배치나 접근을 제한하지 않으면 확인되지 않은 서버에도 망 기능이 실행된다 | 사업자 운영 | 배치 정책과 증명 결과의 연동 없음 |
| 원격 관리 기능의 노출 | 대역 외 관리 기능이 넓은 망에서 접근 가능하거나 기본 자격 증명(Credential)·오래된 펌웨어를 쓴다 | 사업자 설정·운영 | 관리망 도달, 자격 증명 침해 |
| 물리 접근 | 원격 사이트 서버에 물리적으로 접근해 장치를 바꾸거나 펌웨어를 다시 쓴다 | 사업자 운영 | 사이트 물리 접근, 함체·봉인·감시 미흡 |
| 펌웨어 갱신 지연 | 서버 펌웨어의 공개 결함이 망 기능 가용성(Availability) 부담 때문에 늦게 반영된다 | 운영 | 결함 공개 뒤 미반영 기간 |
| 공급 단계의 변조 | 도착 전 하드웨어·펌웨어가 바뀐다 | 공급망 | 제조·유통 단계 접근 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 3GPP는 망 제품·가상화 제품의 보안 보증(*3GPP TS 33.117*, *3GPP TS 33.527*)과 5G 시스템 보안 구조(*3GPP TS 33.501*)를 정한다. TPM 측정·증명 같은 구체 메커니즘은 TCG 규격이 정의하고, NIST는 플랫폼 무결성 검증(Platform integrity verification)·원격 증명 활용(NIST CSWP 36B)과 펌웨어 복원력(*NIST SP 800-193*) 지침을 내며, ETSI NFV 보안 규격도 가상화 인프라(NFVI:NFV Infrastructure)와 가상화 망 기능의 신뢰·격리 요구를 다룬다. 두 층의 책임을 섞어 쓰지 않는다.
- 증명이 보여 주는 것은 **측정된 것이 기준값과 맞는가**이지 **플랫폼이 안전한가**가 아니다. 기준값을 누가 만들고 어떻게 갱신하는지가 증명의 신뢰를 정한다.

**4G와의 차이.** 4G 망 요소는 제조사 전용 장비가 많아 플랫폼 무결성은 주로 제조사 책임과 장비 단위 보증으로 다뤘다. 5G의 가상화 망 기능은 범용 서버(COTS (Commercial Off-The-Shelf) server) 위에서 여러 제조사의 소프트웨어가 실행되므로, **사업자가 직접 서버 플랫폼의 상태를 확인하고 그 결과로 배치를 정하는 일**이 운영의 일부가 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 원격 관리 기능 경유 펌웨어 변조 | 대역 외 관리 기능에 도달하거나 그 자격 증명 확보 | 관리망 노출, 펌웨어 서명 검증 미흡 | 운영체제 아래의 지속적 실행 권한 |
| B. 부팅 단계 변조 | 부트 로더·커널을 바꿀 수 있는 권한 | 보안 부팅이 꺼져 있거나 측정값을 검증하지 않음 | 하이퍼바이저·커널 수준 제어 |
| C. 확인되지 않은 서버에 배치 | 공격자가 이미 변조한 서버 | 배치 정책이 증명 결과를 쓰지 않음 | 그 서버에 배치된 망 기능의 데이터·키 접근 |
| D. 원격 사이트 물리 변조 | 엣지·기지국 사이트 물리 접근 | 함체·봉인·감시와 증명이 약함 | 장치 교체, 펌웨어 재기록 |
| E. 부팅 뒤 변조 | 실행 중 플랫폼 결함 이용 | 측정이 부팅까지만 다룸 | 증명은 정상으로 보이는 상태의 변조 |
| F. 공급 단계 변조 | 제조·유통 단계 접근 | 수령 검사·증명이 약함 | 처음부터 변조된 플랫폼 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant H as 서버(펌웨어·부팅·TPM)
    participant V as 증명 검증 서비스
    participant O as 오케스트레이터
    H->>H: 부팅 단계마다 측정값 기록
    V->>H: 증명 요청
    H-->>V: 서명된 측정값
    Note over V: 기준값과 대조<br/>기준값이 틀리면 판단도 틀림
    V-->>O: 신뢰 / 불신 결과
    Note over O: 결과를 배치 정책에 써야 효과가 있음
```

텍스트 설명: 서버는 부팅 단계마다 측정값을 보안 칩에 기록하고, 증명 검증 서비스가 요청하면 서명된 측정값을 보낸다. 검증 서비스는 이를 기준값과 대조해 신뢰 여부를 판단하고, 그 결과를 오케스트레이터에 알린다. 오케스트레이터가 이 결과를 배치 정책에 써서 신뢰되지 않은 서버에 망 기능을 두지 않아야 효과가 있다. 기준값이 틀렸거나 부팅 뒤 변조가 생기면 이 흐름은 그것을 드러내지 못한다. 이 그림은 설명용 모델이며 실제 증명 방식과 연동은 구현에 따라 다르다.

- 시나리오 A·B는 **관리 기능이나 부팅 구성요소에 대한 권한**을, C는 **이미 변조된 서버**를, D는 **물리 접근**을, E는 **실행 중 플랫폼 결함**을, F는 **공급 단계 접근**을 전제로 한다.
- 이 문서는 펌웨어·부팅 변조 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 무결성(Integrity) | 하이퍼바이저·운영체제·망 기능 동작의 변조, 보안 도구의 무력화 | 플랫폼 수준 실행 권한을 얻은 경우 |
| 기밀성(Confidentiality) | 그 서버에서 처리되는 가입자 데이터와 망 기능 키·인증서 노출 | 변조된 플랫폼에 망 기능이 배치된 경우 |
| 가용성(Availability) | 서버 동작 불능, 펌웨어 손상에 따른 장기 중단 | 펌웨어를 손상시킨 경우 |
| 지속성(Persistence) | 운영체제 재설치·이미지 재배포 뒤에도 남는 변조 | 펌웨어 수준 변조인 경우 |
| 탐지 어려움 | 위 계층의 로그·보안 도구가 변조를 보지 못함 | 변조가 그 도구보다 아래에서 실행되는 경우 |

- 영향의 크기는 **변조된 계층의 깊이, 그 서버에 배치된 망 기능, 증명과 배치 정책의 연동**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 보안 부팅 활성화와 펌웨어 서명 검증 | 플랫폼 기능, 적용은 사업자 설정 | 시나리오 A·B를 줄인다. 서명 키가 침해되었거나 서명된 결함 펌웨어는 막지 못한다 |
| 측정 부팅과 원격 증명(증명 키 신뢰, 신선한 난수, PCR 선택, 이벤트 로그, 기준값과 검증 정책), 필요하면 실행 중 측정·지속적 증명 | 플랫폼 기능과 사업자 운영(NIST CSWP 36B가 적용 방법 제시) | 측정 대상의 변조를 찾는다. 측정 범위 밖 구성요소와 검증 시점 뒤의 변화는 자동으로 보장하지 않는다 |
| 증명 결과를 배치 정책에 연동(신뢰 상태·서버 자산 태그를 확인해 확인된 서버에만 망 기능 배치) | 사업자 운영(NIST CSWP 36B가 CNF 배치 연동 방식 제시) | 시나리오 C를 줄인다. 검증 서비스와 연동 경로, 배치를 집행하는 오케스트레이터 자체도 보호해야 한다 → [08-08](08-08-Orchestrator_Compromise.md) |
| 대역 외 관리 기능의 관리망 분리, 기본 자격 증명 제거, 펌웨어 갱신 | 사업자 운영 | 시나리오 A를 줄인다 → [Management Plane Security](../../../cloud-security/fundamentals/management-plane-security.md) |
| 원격 사이트의 함체·봉인·출입 감시 | 사업자 운영 | 시나리오 D를 줄인다 → [Physical Security](../../../security-fundamentals/physical-security/README.md) |
| 플랫폼 펌웨어 복원력(보호·탐지·복구(Protection·Detection·Recovery)) | NIST 지침(*NIST SP 800-193*), 적용은 제조사·사업자 | 펌웨어 손상 뒤 복구를 돕는다 |
| 수령 검사와 공급 경로 확인 | 사업자 운영과 제조사 제공 자료 | 시나리오 F의 위험을 줄인다 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |
| 기밀 컴퓨팅(Confidential Computing, 신뢰 실행 환경(TEE:Trusted Execution Environment)) 적용 | 플랫폼 기능, 적용은 사업자 구성 | 하드웨어 기반 격리(Hardware-based isolation)로 사용 중인 데이터와 실행 코드를 일부 플랫폼 소프트웨어로부터 보호할 수 있다. 격리 단위(응용 영역 단위, VM 단위 등)와 신뢰 모델은 프로세서 구조와 구현마다 다르며, 하드웨어 취약점(Vulnerability)·부채널(Side Channel)·펌웨어·공유 입출력(Shared I/O)·원격 증명 체인의 신뢰는 따로 고려해야 한다 |

### 6.2 탐지

- 증명 실패·기준값 불일치·증명 미응답 서버를 경보하고 배치에서 제외한다.
- 대역 외 관리 기능의 접속·펌웨어 갱신 이력을 감사한다.
- 원격 사이트의 함체 개방·전원 차단 기록을 증명 결과와 함께 본다.

### 6.3 점검

- 서버별 보안 부팅·측정 부팅 상태, 증명 수집과 기준값 갱신 절차, 증명 결과의 배치 연동, 대역 외 관리 기능의 노출·자격 증명·펌웨어 버전, 원격 사이트 물리 통제를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준·지침이 정의한 수단(제품 보증, 플랫폼 펌웨어 복원력, 증명 방식)**과 **사업자 운영(활성화, 기준값, 배치 연동)**을 나눠 적는다. 증명 통과를 플랫폼 안전의 증거로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.117*, *3GPP TS 33.527* | 망 제품·가상화 제품의 보안 보증 |
| 3GPP | *3GPP TS 33.501* | 5G 시스템 보안 구조(망 기능 보호의 전제) |
| 미국 | NIST CSWP 36B | 하드웨어 기반 보안으로 5G 시스템 플랫폼 무결성 확보(Using Hardware-Enabled Security to Ensure 5G System Platform Integrity) |
| 미국 | *NIST SP 800-193* | 플랫폼 펌웨어 복원력 |
| TCG | TCG TPM 규격(TCG TPM 2.0 Library Specification) | 하드웨어 신뢰 루트와 측정 |
| ETSI | ETSI NFV 보안 규격 시리즈 | 가상화 기반의 원격 증명 |
| 미국 | CISA·NSA 5G 자료 | 5G 클라우드 인프라 무결성 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix), ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G 통제 정리, NFV 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 가상화 기반의 신뢰
- [Virtualization Security](../../../cloud-security/fundamentals/virtualization-security.md) — 하드웨어 기반 보호
- [08-01 VM Escape](08-01-VM_Escape.md) — 실행 경계 탈출
- [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) — 증명 결과를 쓰는 배치 계층
- [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) — 공급 단계 변조
- [Security Risks 08. NFV & Cloud](README.md)

## 출처

- 3GPP, *TS 33.117*, *TS 33.527*, *TS 33.501*. NIST CSWP 36B, *NIST SP 800-193*. TCG TPM 규격. ETSI NFV 보안 규격 시리즈.
- CISA·NSA 5G 자료, ENISA 5G 통제·NFV 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
