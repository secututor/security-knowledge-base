# 08-01. VM Escape (가상 머신·컨테이너·하이퍼바이저 탈출)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

VM Escape(가상 머신 탈출)는 가상 머신(VM:Virtual Machine)이나 컨테이너 안에서 실행되는 망 기능(NF:Network Function)을 장악한 공격자가 **격리 경계(Isolation boundary)를 넘어 그 아래의 호스트 환경으로 나가는** 위협이다. 5G 코어와 RAN의 망 기능이 가상화·클라우드 기반에서 실행되면, 망 기능 하나의 침해가 그 기능이 얹힌 서버와 같은 서버의 다른 망 기능으로 번질 수 있는지가 보안의 쟁점이 된다. 이 문서는 가상화 기반(NFVI:NFV Infrastructure)의 세 경계, 즉 VM과 하이퍼바이저의 경계, 컨테이너와 호스트 커널의 경계, 하이퍼바이저 자체의 공격 표면(Attack Surface)을 함께 다룬다.

- 이 문서는 08-01 VM Escape와 함께 08-02 Container Escape, 08-03 Hypervisor Attack을 다룬다. 세 위협은 **망 기능 안의 침해가 실행 기반으로 넘어가는 경로**라는 점이 같고 대응(기반 강화·워크로드 분리(Workload separation))도 겹친다. 경계의 종류만 다르다.
- 이미지 변조([08-04 Container Image Tampering](08-04-Container_Image_Tampering.md), [08-05 VNF Image Tampering](08-04-Container_Image_Tampering.md))는 침해가 **들어오는** 경로이고, 이 문서는 침해가 **기반으로 번지는** 경로다. 호스트를 얻은 뒤 다른 망 기능으로 이동하는 것([08-07 Cloud Lateral Movement](08-06-Multi-Tenant_Isolation_Failure.md))과 관리 계층의 장악([08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md))은 각 이슈로 다룬다.
- 슬라이스 사이의 격리 문제는 [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md)에서 다룬다. 이 문서의 경로는 그 문서의 "공유 인프라를 통한 확산"을 일으키는 기술적 원인 가운데 하나다.
- 가상화 기반의 신뢰 구조는 [Slicing, Virtualization & O-RAN Security 3.4 가상화 기반의 신뢰](../../fundamentals/slicing-virtualization-oran-security.md#34-가상화-기반의-신뢰)와 [3.5 클라우드 네이티브와 컨테이너](../../fundamentals/slicing-virtualization-oran-security.md#35-클라우드-네이티브와-컨테이너)에 있다. 가상화·컨테이너의 일반 보안은 [Cloud Security](../../../cloud-security/README.md)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 탈출이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 격리 경계(VM과 하이퍼바이저) | 게스트와 호스트의 분리 | 가상 머신은 보통 독립된 게스트 커널을 갖고 하이퍼바이저가 자원을 나눈다 |
| 격리 경계(컨테이너와 호스트 커널) | 컨테이너와 호스트의 분리 | 일반적인 컨테이너는 호스트 커널을 공유하고 커널 기능과 권한 제한으로 격리한다 |
| 하이퍼바이저·컨테이너 런타임 | 가상화 기반의 핵심 소프트웨어 | 장치 에뮬레이션(Device emulation), 관리 인터페이스, 런타임 구성요소를 포함한다 |
| 호스트 운영체제와 노드 | 같은 서버에서 실행되는 다른 워크로드 | 탈출에 성공했을 때 접근하게 되는 영역 |
| 노드가 가진 자격 증명(Credential)·비밀 정보 | 오케스트레이션 접속 정보, 마운트된 비밀(Mounted secrets) | 호스트에 있는 인증서·토큰 |
| 같은 서버를 쓰는 다른 망 기능 | 다른 슬라이스·다른 임차인(Tenant)의 워크로드 | 배치에 따라 같은 호스트를 공유한다 |

- 핵심 표면은 **게스트(또는 컨테이너)가 호스트에 요청할 수 있는 모든 경로**다. 장치 에뮬레이션, 호스트와 공유하는 자원, 컨테이너에 부여한 권한이 그 경로에 해당한다.
- VM과 컨테이너 중 어느 쪽이 더 안전하다고 일률로 말할 수 없다. 격리 경계와 공격 표면이 다르고, 런타임·설정·커널·하드웨어 보호 기능에 따라 달라진다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 하이퍼바이저·장치 에뮬레이션의 결함 | 게스트가 접근하는 가상 장치와 하이퍼바이저 구성요소의 구현 취약점(Vulnerability)이 격리를 깨뜨릴 수 있다 | 구현 | 게스트 안에서 코드를 실행할 수 있고, 해당 결함이 패치되지 않은 상태 |
| 커널 공유(Shared kernel) | 컨테이너는 호스트 커널을 공유하므로 커널의 취약점이 격리 경계 전체의 약점이 된다 | 구조와 구현 | 컨테이너 안에서 코드를 실행할 수 있고, 해당 커널 결함이 있으며 보호 기능이 이를 막지 못함 |
| 과도한 컨테이너 권한 | 특권 모드(Privileged mode), 넓은 커널 권한(capability), 호스트 경로·장치 마운트, 호스트 네트워크·프로세스 공유처럼 격리를 약하게 만드는 설정을 쓴다 | 사업자 설정·운영 | 해당 설정이 적용된 컨테이너에서 코드를 실행할 수 있음 |
| 런타임·오케스트레이션 설정 | 런타임 소켓이나 관리 인터페이스가 컨테이너에 노출되거나, 기본 보안 프로파일이 꺼져 있다 | 사업자 설정·운영 | 노출된 인터페이스에 접근할 수 있음 |
| 패치 지연 | 망 기능의 가용성(Availability) 부담 때문에 하이퍼바이저·호스트·런타임 갱신이 늦어진다 | 운영 | 알려진 결함이 공개되고 아직 반영되지 않은 기간 |
| 워크로드 혼재 | 신뢰 수준이 다른 워크로드(예: 외부 공급자 소프트웨어와 핵심 망 기능)를 같은 호스트에 둔다 | 배치 결정 | 탈출 이후 같은 호스트의 다른 워크로드에 접근 가능 |
| 관리 접근의 노출 | 하이퍼바이저·호스트의 관리 인터페이스가 넓은 범위에서 접근 가능하다 | 운영 | 해당 인터페이스에 대한 접근과 자격 증명 침해 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 3GPP는 *3GPP TS 33.117*의 일반 보안 보증 요구사항(Catalogue of general security assurance requirements)과 제품 유형별 SCAS로 망 제품의 보안 요구와 시험 기준을 정하고, 가상화 네트워크 제품(Virtualized network products)에는 가상화 제품용 SCAS(*3GPP TS 33.527*)도 적용될 수 있다. ETSI NFV 보안 규격 시리즈(ETSI NFV-SEC specification series)는 가상화 인프라(NFVI:NFV Infrastructure), 가상화 계층, 컨테이너 환경, NFV 관리·오케스트레이션(NFV MANO)의 보안 요구와 구현 지침을 더 구체적으로 다루며 일반 클라우드·컨테이너 보안 통제(Security Control)와 함께 참조한다. 3GPP가 가상화 제품 보안을 다루지 않는다는 뜻이 아니며, 두 층의 책임을 섞어 쓰지 않는다.
- 이 표는 경로의 대표적인 예시이며 모든 탈출 경로를 이 항목으로 한정하지 않는다. 격리 수준은 실제 배포 구성, 커널·하이퍼바이저의 보안 상태, 권한 설정에 따라 달라진다. 표의 결함은 일반 가상화·컨테이너 기술의 알려진 유형이며, 어떤 제품·버전에 해당하는지는 이 문서가 다루지 않는다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. VM에서 호스트로 | 가상 머신 안의 망 기능 또는 그 위 소프트웨어에서 코드를 실행할 수 있는 공격자 | 하이퍼바이저·장치 에뮬레이션의 해당 결함이 패치되지 않음. 결함이 실제 배포 구성의 장치·기능에서 접근 가능함 | 호스트 수준의 실행 권한 또는 다른 VM에 대한 접근 시도 |
| B. 컨테이너에서 호스트로(권한·설정) | 컨테이너 안에서 코드를 실행할 수 있는 공격자 | 특권 모드, 호스트 경로 마운트, 넓은 권한, 노출된 런타임 소켓 같은 설정이 적용됨 | 호스트 파일·프로세스·런타임에 대한 접근 |
| C. 컨테이너에서 호스트로(커널) | 컨테이너 안에서 코드를 실행할 수 있는 공격자 | 호스트 커널의 해당 결함이 있고 커널 수준 보호(프로파일·권한 제한)가 이를 막지 못함 | 호스트 커널 수준의 실행 권한 |
| D. 관리 접근 경유 | 하이퍼바이저·호스트 관리 인터페이스에 접근하거나 관리 자격 증명을 얻은 공격자 | 관리 접근이 넓게 열려 있고 인증·권한 통제가 약함. 탈출이 아니라 정상 관리 권한의 악용에 가깝다 | 해당 호스트의 모든 워크로드에 대한 영향 |
| E. 탈출 이후의 확산 | 위 A~D 중 하나를 성공한 공격자 | 같은 호스트에 다른 망 기능이 배치되고, 호스트의 자격 증명·네트워크 도달 범위가 넓음 | 다른 망 기능·슬라이스·임차인에 대한 접근 시도([08-07 Cloud Lateral Movement](08-06-Multi-Tenant_Isolation_Failure.md)) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    X["침해된 망 기능<br>(VM 또는 컨테이너)"]
    B1["격리 경계<br>하이퍼바이저·장치 에뮬레이션"]
    B2["격리 경계<br>호스트 커널·런타임·권한 설정"]
    H["호스트 환경"]
    O["같은 호스트의 다른 망 기능<br>노드 자격 증명"]
    X -->|"VM인 경우"| B1
    X -->|"컨테이너인 경우"| B2
    B1 -->|"경계 약화"| H
    B2 -->|"경계 약화"| H
    H --> O
```

텍스트 설명: 침해된 망 기능이 VM 안에 있으면 하이퍼바이저와 장치 에뮬레이션이, 컨테이너 안에 있으면 호스트 커널·런타임·권한 설정이 격리 경계가 된다. 경계가 결함이나 설정으로 약해졌을 때만 호스트 환경에 닿고, 호스트에 닿은 뒤에야 같은 호스트의 다른 망 기능과 노드 자격 증명이 위험해진다. 경계가 유지되면 침해는 처음의 망 기능 안에 머문다. 이 그림은 설명용 모델이며 실제 경계 구성은 사업자 구성에 따라 다르다.

- 모든 시나리오는 **공격자가 이미 망 기능(VM·컨테이너) 안에서 코드를 실행할 수 있는 것**을 전제로 한다(시나리오 D 제외). 그 첫 침해의 경로는 이미지 변조, 응용 취약점, 정상 권한 악용 등 별도다.
- 탈출 성공이 곧 코어 전체의 장악은 아니다. 호스트에서 어디까지 닿는지는 배치, 네트워크 분리(Network Segmentation), 자격 증명의 범위가 정한다.
- 이 문서는 탈출 수행 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 같은 호스트의 다른 망 기능이 처리하는 데이터나 호스트에 있는 비밀 정보(인증서·토큰·키)에 접근할 수 있다 | 탈출에 성공하고 해당 데이터·비밀이 호스트에서 접근 가능한 경우에 한한다 |
| 무결성(Integrity) | 같은 호스트의 다른 망 기능의 동작이나 설정을 바꾸고 이미지·구성을 조작할 수 있다 | 호스트 수준 권한을 얻은 경우 |
| 가용성(Availability) | 호스트의 자원을 소진시키거나 워크로드를 중단시켜 같은 호스트의 여러 망 기능에 영향을 줄 수 있다 | 호스트 또는 하이퍼바이저에 영향을 줄 수 있는 경우 |
| 신뢰 연쇄 | 노드의 자격 증명이 오케스트레이션 접근에 쓰이면 영향이 호스트를 넘어 확산될 수 있다 → [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) | 해당 자격 증명이 넓은 권한을 가진 경우 |
| 서비스 분리 | 서로 다른 슬라이스·임차인의 워크로드가 같은 호스트에 있으면 격리 약속이 깨진다 → [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md) | 워크로드 혼재 배치인 경우 |

- 영향은 **어느 경계가 깨졌는지, 호스트에 무엇이 함께 있는지**에 달려 있다. 신뢰 수준이 같은 워크로드만 한 호스트에 두고 노드 자격 증명의 권한을 좁게 두면 탈출의 피해는 줄어든다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 하이퍼바이저·호스트·런타임의 보안 갱신 | 사업자 운영 | 시나리오 A·C를 줄인다. 갱신 전 시험과 망 기능 가용성 계획이 필요하고, 알려지지 않은 결함은 막지 못한다 |
| 컨테이너 권한 최소화(특권 모드 금지, 권한 제한, 호스트 경로·장치 마운트 제한, 보안 프로파일 적용) | 사업자 운영 | 시나리오 B를 줄인다. 배포 도구가 이 설정을 강제해야 효과가 유지된다 |
| 신뢰 수준별 워크로드 분리(전용 호스트 또는 노드 집합) | 사업자 구성 | 시나리오 E의 영향을 줄인다. 자원 효율과 비용의 균형이 따른다 |
| 더 강한 격리 수단의 선택(가상 머신 기반 격리, 샌드박스 런타임 등) | 사업자 구성 | 경계를 바꾸는 선택이며 어느 쪽이 항상 안전하다고 할 수 없다. 해당 수단의 공격 표면과 성능·호환성을 함께 평가한다 |
| 호스트의 노드 자격 증명 권한 최소화 | 사업자 운영 | 탈출 이후 오케스트레이션으로의 확산을 줄인다 → [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) |
| 관리 인터페이스의 접근 제한과 강한 인증(Strong authentication) | 사업자 운영 | 시나리오 D를 줄인다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |
| 제품 단위 보안 보증의 활용 | 표준이 정의한 수단(*3GPP TS 33.117*, 개별 SCAS, 가상화 제품에는 *3GPP TS 33.527*) | 망 기능 제품의 보안 요구와 시험의 기준선(Baseline)이다. 평가 범위 밖의 가상화 기반과 운영 구성은 별도로 점검한다 |

### 6.2 탐지

- 컨테이너의 비정상 시스템 호출(system call), 예상하지 못한 호스트 파일·장치 접근, 권한 상승(Privilege Escalation) 시도를 런타임 수준에서 기록하고 본다.
- 호스트의 새 프로세스, 노드 자격 증명 사용 이력, 오케스트레이션 API 호출의 급변을 감시한다.
- 하이퍼바이저·호스트 로그에서 게스트 장치 오류의 반복이나 비정상 종료 패턴을 본다.

### 6.3 점검

- 망 기능별로 어떤 경계(VM·컨테이너)에서 실행되는지, 호스트를 누구와 공유하는지, 컨테이너 권한과 마운트가 필요한 만큼인지, 갱신 현황과 지연 사유를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 정하는 부분**(제품 보증 요구)과 **가상화 기반·사업자 운영이 정하는 부분**(격리 구성, 갱신, 배치)을 나눠 적는다. 컨테이너나 VM 중 어느 하나를 쓰는 것 자체를 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.117* | 망 제품의 일반 보안 보증 요구 |
| 3GPP | *3GPP TS 33.527* | 가상화 네트워크 제품의 보안 보증 요구와 시험 |
| 3GPP | *3GPP TS 28.500* 시리즈 | 가상화 네트워크 기능(VNF:Virtualized Network Function)을 포함하는 이동통신망의 관리 개념·아키텍처·요구사항. 가상화 기반의 보안 통제를 직접 규정하는 규격은 아니다 |
| ETSI | ETSI NFV 보안 규격 시리즈 | 가상화 인프라·관리 보안의 상세 |
| 미국 | CISA·NSA 5G 자료 | 5G 클라우드 인프라 위협과 통제 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) | 5G 통제 정리 |
| 유럽 | ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G NFV 보안 과제와 모범 사례 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 가상화 기반의 신뢰, 클라우드 네이티브와 컨테이너
- [5G Security in Practice](../../fundamentals/5g-security-in-practice.md) — 제품 보안 보증의 범위와 점검
- [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md) — 공유 인프라를 통한 슬라이스 확산
- [08-04 Container Image Tampering](08-04-Container_Image_Tampering.md) — 이미지 변조
- [08-06 Multi-Tenant Isolation Failure](08-06-Multi-Tenant_Isolation_Failure.md) — 임차인 격리 실패와 내부 이동
- [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) — 오케스트레이터 장악
- [Security Risks 08. NFV & Cloud](README.md)

## 출처

- 3GPP, *TS 33.117*, *TS 33.527*, *TS 28.500* 시리즈. ETSI NFV 보안 규격 시리즈.
- CISA·NSA 5G 자료, ENISA 5G 통제 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
