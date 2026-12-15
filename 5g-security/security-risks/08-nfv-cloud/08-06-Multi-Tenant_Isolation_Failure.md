# 08-06. Multi-Tenant Isolation Failure (가상화 기반의 임차인 격리 실패와 횡 이동)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, MEC=Multi-access Edge Computing, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

Multi-Tenant Isolation Failure(임차인 격리 실패)는 5G 망 기능(NF:Network Function)이 얹힌 가상화·클라우드 기반을 **여러 임차인(Tenant)이 함께 쓸 때, 네트워크·저장소·신원(Identity)·관리·공유 서비스(Shared services) 중 어느 층의 분리가 약해 한 임차인의 침해가 다른 임차인의 워크로드로 번지는** 위협이다. 여기서 임차인은 **같은 가상화 기반(NFVI:NFV Infrastructure)을 쓰면서 서로 격리되어야 하는 논리적 주체**를 말한다. 서로 다른 고객·사업자·제조사, 서로 다른 망 기능 운영 주체, 엣지에 올라간 외부 응용, 사업자 내부의 분리된 운영 조직이 그 예다.

> **용어 구분**: 3GPP 관리 체계에서 임차인은 슬라이스 서비스와 관리 기능 접근 권한을 기준으로 구분되는 주체(예: 슬라이스를 서비스로 받는 기업·가상 사업자(MVNO:Mobile Virtual Network Operator), 또는 관리 서비스 소비자(Management Service (MnS) consumer) 묶음)다. NFV·클라우드의 임차인은 기반 자원과 관리 권한의 격리 단위다. 두 개념은 연결되지만 같은 식별자나 같은 권한 모델을 쓴다는 뜻은 아니다. 이 문서는 뒤의 것을 다루고, 앞의 것은 [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md)과 [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md)에서 다룬다.

- 이 문서는 08-06 Multi-Tenant Isolation Failure와 함께 08-07 Cloud Lateral Movement(한 자원 장악 뒤 다른 망 기능으로 이동)를 다룬다. 앞의 것은 **분리가 약한 상태**를, 뒤의 것은 **그 약함을 따라 이동하는 행위**를 가리키며, 대응(분리·신원·권한 축소)이 같다.
- 실행 경계(VM·컨테이너·하이퍼바이저)를 넘는 탈출은 [08-01 VM Escape](08-01-VM_Escape.md), 슬라이스 접근·관리 수준의 격리 실패는 [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md), 오케스트레이터 자체의 장악은 [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md), 망 기능 사이 호출의 가장은 [06-01 NF Impersonation](../06-sba-security/06-01-NF_Impersonation.md)에서 다룬다. 이 문서는 **가상화 기반의 네트워크·신원·관리·공유 서비스 층**에 초점을 둔다.
- 가상화 기반의 신뢰 구조는 [Slicing, Virtualization & O-RAN Security 3.4 가상화 기반의 신뢰](../../fundamentals/slicing-virtualization-oran-security.md#34-가상화-기반의-신뢰)에, 클러스터의 다중 임차 일반은 [Kubernetes Security 3.9 네임스페이스와 멀티 테넌시](../../../cloud-security/cloud-native/kubernetes-security.md#39-네임스페이스와-멀티-테넌시)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 격리가 깨지는가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 워크로드 사이 네트워크 | 같은 기반 안 동서 방향 통신(East-west traffic), 오버레이 망(Overlay network), 관리망(Management Network) | 망 기능 사이 서비스 호출과 운용 관리 트래픽(OAM traffic)이 같은 기반 위를 지난다 |
| 신원과 자격 증명(Credential) | 서비스 계정(Service Account), 워크로드 인증서, 클러스터·가상화 관리 자격 증명 | 실행 환경에 주어진 자격 증명이 다른 자원에 대한 접근 열쇠가 된다 |
| 관리 범위 | 가상화 관리의 프로젝트·임차인 단위, 클러스터 네임스페이스 | 관리 권한이 어느 범위까지 닿는지를 정한다 |
| 저장소 | 공유 볼륨, 이미지·백업 저장소 | 같은 저장소를 여러 임차인이 쓸 수 있다 |
| 공유 서비스 | 이름 해석(Name Resolution), 시각 동기(Time synchronization), 로그·감시 수집, 레지스트리 | 모든 임차인이 의존하는 공통 기능이다 |
| 엣지 공용 기반 | 엣지 사이트에서 UPF(User Plane Function)와 외부 응용(MEC 응용(MEC application))이 함께 쓸 수 있는 기반 | 5G 엣지 컴퓨팅 구조에서는 UPF를 단말 가까운 로컬 사이트에 두고 엣지 응용 트래픽을 로컬 데이터망(local Data Network)으로 보낼 수 있다. 사업자 배치에 따라 UPF와 엣지 응용이 같은 엣지 사이트나 가상화 기반을 공유할 수 있지만, 같은 서버·클러스터를 쓰도록 규격이 요구하는 것은 아니다 |

- 핵심 표면은 **임차인 사이에 공유되는 것과 임차인에게 주어진 자격 증명이 닿는 범위**다. 실행 경계가 유지되어도 네트워크·신원·관리 층이 열려 있으면 이동이 가능하다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 평평한 동서 방향 네트워크(Flat east-west network) | 워크로드 사이 통신을 기본 허용(Default Allow)으로 두면 한 워크로드에서 다른 임차인의 망 기능·관리 인터페이스에 바로 닿는다 | 사업자 설정 | 침해된 워크로드, 네트워크 정책·분리 미적용 |
| 관리 범위 단위의 오해 | 클러스터 네임스페이스는 자원 이름을 구분하고 네임스페이스 범위의 권한·자원 한도·네트워크 정책을 적용하는 단위다. 그 자체가 커널·노드·클러스터 수준의 강한 보안 격리를 주지는 않으며, 노드, 클러스터 범위 자원(클러스터 역할(ClusterRole), 사용자 정의 자원(CRD:Custom Resource), 웹훅 등)과 관리 권한은 네임스페이스를 넘는다. 네임스페이스를 만든다고 워크로드 사이 통신이 자동으로 막히지도 않는다 | 구조적 특성과 사업자 설계 | 신뢰 수준이 다른 임차인을 같은 클러스터·노드에 둠 |
| 넓은 서비스 계정·자격 증명 | 워크로드에 필요 이상의 관리 API 권한이나 공용 자격 증명이 주어지면, 한 워크로드 침해가 다른 임차인 자원 조회·변경으로 이어진다 | 사업자 운영 | 침해된 워크로드에서 자격 증명 접근 → [Cloud IAM Attacks](../../../cloud-security/iam/cloud-iam-attacks.md) |
| 공유 저장소 | 여러 임차인이 같은 볼륨·저장소를 접근 통제(Access Control) 구분 없이 쓴다 | 사업자 설정 | 저장소 접근 경로 |
| 공유 서비스의 신뢰 | 이름 해석·로그 수집·레지스트리 같은 공통 기능이 침해되거나 임차인별로 분리되지 않으면 모든 임차인에 영향을 준다 | 사업자 설계·운영 | 공유 서비스에 대한 접근 또는 그 침해 |
| 관리망 공유 | 운용 관리 트래픽과 망 기능 관리 인터페이스가 임차인 구분 없는 관리망에 있다 | 사업자 설계 | 관리망 도달 |
| 엣지의 외부 응용 혼재 | 외부 응용과 UPF·망 기능이 같은 노드·망을 쓰면, 외부 응용의 침해가 망 기능 쪽으로 이어질 수 있다 | 사업자 설계 | 외부 응용의 침해, 엣지 기반의 분리 미흡 |
| 망 기능 사이 호출 신뢰 | 기반 안에서 닿은 망 기능의 서비스 인터페이스가 상호 인증(Mutual Authentication)·인가(Authorization) 없이 호출을 받는다 | 사업자 설정 | 서비스 인터페이스 보호 미적용 → [06-01](../06-sba-security/06-01-NF_Impersonation.md) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 여러 임차인이 같은 기반을 쓰는 것은 정상 구성이고, 위험을 가르는 것은 층별 분리, 자격 증명의 범위, 공유 서비스의 보호, 망 기능 사이 호출의 인증·인가다.
- 규격의 역할은 다음처럼 나뉜다. *3GPP TS 33.117*은 일반 제품 보안 보증, *3GPP TS 33.527*은 가상화 네트워크 제품(Virtualized network products)의 보안 보증(VNF 트래픽 분리(VNF traffic separation) 포함), *3GPP TS 33.501*은 망 기능 사이 서비스 호출 보호를 정한다. VM·컨테이너·가상화 인프라(NFVI:NFV Infrastructure)의 임차인 사이 자원·신뢰 도메인(Trust domain) 격리는 ETSI NFV 보안 규격(격리·신뢰 도메인 규격 포함)과 Kubernetes·일반 클라우드 보안 통제(Security Control)가 더 구체적으로 다룬다. 두 층의 책임을 섞어 쓰지 않는다.

**4G와의 차이.** 4G 망 요소는 전용 장비나 사업자 전용 가상화 환경에 놓이는 경우가 많아, 임차인 사이 분리는 주로 물리·망 분리로 다뤘다. 5G는 클라우드 네이티브 망 기능, 여러 제조사의 기능, 슬라이스별 기능, 엣지의 외부 응용이 한 기반을 나눠 쓰는 구성이 늘어, **논리적 분리의 층별 강도**가 직접 위험을 가르게 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 동서 방향 이동 | 한 임차인 워크로드의 침해 | 네트워크 정책·분리가 없고 대상 서비스 인터페이스의 인증·인가가 약함 | 다른 임차인 망 기능·관리 인터페이스 접근 |
| B. 자격 증명을 통한 이동 | 한 워크로드의 침해와 그 환경의 자격 증명 접근 | 자격 증명 권한이 임차인 범위를 넘음 | 다른 임차인 자원 조회·변경, 새 워크로드 배치 → [08-08](README.md) |
| C. 공유 서비스 경유 | 공유 서비스에 대한 접근이나 그 침해 | 공유 서비스가 임차인별로 분리·보호되지 않음 | 이름 해석 조작, 로그 열람, 레지스트리 변경 → [08-04](08-04-Container_Image_Tampering.md) |
| D. 공유 저장소 경유 | 저장소 접근 경로가 있는 워크로드의 침해 | 임차인별 접근 통제가 없음 | 다른 임차인 데이터 조회·변경 |
| E. 엣지 외부 응용에서 망 기능으로 | 엣지 외부 응용의 침해 | 외부 응용과 망 기능이 같은 노드·망을 분리 없이 공유 | UPF·엣지 망 기능 접근 시도 |
| F. 실행 경계 탈출 뒤 이동 | 탈출에 성공한 공격자 | 호스트의 자격 증명·네트워크 도달 범위가 넓음 | 다른 임차인 워크로드 접근 → [08-01](08-01-VM_Escape.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["침해된 임차인 A 워크로드"]
    subgraph L["공유될 수 있는 층"]
        N["동서 방향 네트워크"]
        I["자격 증명·관리 범위"]
        S["공유 서비스·저장소"]
    end
    B["임차인 B 망 기능"]
    A -->|"네트워크 정책 없음"| N
    A -->|"넓은 권한"| I
    A -->|"분리 없음"| S
    N --> B
    I --> B
    S --> B
```

텍스트 설명: 침해된 임차인 A의 워크로드가 임차인 B의 망 기능에 닿으려면 두 임차인이 공유하는 층을 지나야 한다. 네트워크 정책이 없는 동서 방향 네트워크, 임차인 범위를 넘는 자격 증명·관리 권한, 임차인별로 분리되지 않은 공유 서비스·저장소가 대표 경로다. 층마다 분리와 최소 권한(Least Privilege)이 적용되면 그 층을 통한 이동은 막히고, 실행 경계가 유지되어도 이 층들이 열려 있으면 이동이 가능하다. 이 그림은 설명용 모델이며 실제 공유 구조는 사업자 구성에 따라 다르다.

- 모든 시나리오는 공격자가 **한 임차인의 워크로드나 공유 서비스에 이미 위치를 얻은 것**을 전제로 한다. 그 첫 침해의 경로(응용 취약점(Vulnerability), 이미지 변조(Image tampering), 자격 증명 유출)는 별도다.
- 이 문서는 이동 수행 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 다른 임차인 망 기능이 다루는 가입자 정보·키·설정 노출 | 공유 층을 통해 닿고 대상 쪽 인증·인가가 약한 경우 |
| 무결성(Integrity) | 다른 임차인 워크로드·설정·이미지 변경 | 관리 권한이나 공유 서비스 쓰기 권한을 얻은 경우 |
| 가용성(Availability) | 다른 임차인 망 기능 중단, 공유 서비스 장애에 따른 동시 영향 | 공유 서비스나 관리 권한에 영향을 준 경우 |
| 책임 경계 | 제조사·고객·사업자 사이 책임 분담과 실제 분리가 어긋남 | 임차인 경계가 실제로 약한 경우 |

- 영향의 크기는 **어떤 층을 공유하는지, 자격 증명이 어디까지 닿는지, 대상 망 기능이 호출을 인증·인가하는지**에 달려 있다. 한 임차인의 침해가 곧 다른 임차인의 침해는 아니다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 임차인·신뢰 수준별 네트워크 분리와 기본 거부(Default Deny) 네트워크 정책 | 사업자 설정 | 시나리오 A를 줄인다. 허용된 통신 경로 안의 공격은 남는다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |
| 네임스페이스 범위 통제(권한·네트워크 정책·자원 한도·워크로드 보안 기준(Pod Security Standards))와 신뢰 수준이 다른 임차인의 노드·클러스터 분리(필요하면 가상 제어 평면(Control Plane)이나 전용 클러스터) | 사업자 설계 | 네임스페이스만으로 나눌 때보다 공유 범위를 줄인다. 비용과 자원 효율의 균형이 따른다 |
| 워크로드 자격 증명의 최소 권한과 임차인 범위 제한 | 사업자 운영 | 시나리오 B를 줄인다 → [Kubernetes Security 3.3 서비스 계정과 클라우드 IAM 연결](../../../cloud-security/cloud-native/kubernetes-security.md#33-서비스-계정과-클라우드-iam-연결) |
| 공유 서비스의 임차인별 분리·접근 통제와 강화 | 사업자 설계·운영 | 시나리오 C를 줄인다 |
| 저장소의 임차인별 접근 통제 | 사업자 설정 | 시나리오 D를 줄인다 |
| 관리망 분리(Management network separation)와 관리 접근 경로 제한 | 사업자 설계 | 관리 인터페이스로의 이동을 줄인다 → [Management Plane Security](../../../cloud-security/fundamentals/management-plane-security.md) |
| 엣지 외부 응용과 망 기능의 노드·망 분리 | 사업자 설계 | 시나리오 E를 줄인다 |
| 망 기능 사이 호출의 상호 인증·인가 유지 | 표준이 정의한 수단, 적용은 사업자 설정 | 기반 안에서 닿더라도 호출 위조를 막는다. 정상 자격 증명을 얻은 공격자는 막지 못한다 → [06-01](../06-sba-security/06-01-NF_Impersonation.md) |

### 6.2 탐지

- 임차인 사이에 허용되지 않은 흐름(평소 통신하지 않는 워크로드 사이 연결, 관리망 접근)을 흐름 기록(Flow Log)으로 본다.
- 워크로드 자격 증명의 사용 위치·대상이 평소와 다른지, 임차인 범위 밖 자원에 대한 요청이 있는지 감사 기록(Audit Log)으로 본다.
- 공유 서비스(이름 해석·레지스트리·로그)의 설정 변경과 비정상 질의를 감시한다.

### 6.3 점검

- 임차인마다 어떤 층(네트워크·신원·관리·저장소·공유 서비스·노드)을 공유하는지 표로 만들고, 층별 분리 수단과 자격 증명 범위, 임차인 사이 경로의 실제 차단 여부를 확인한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 정하는 부분(제품 보안 보증, 망 기능 사이 호출 보호)**과 **가상화 기반·사업자 설계가 정하는 부분(층별 분리, 자격 증명 범위, 공유 서비스)**을 나눠 적는다. 여러 임차인이 같은 기반을 쓰는 것 자체를 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 23.501*, *3GPP TS 23.548* | 슬라이스·엣지 컴퓨팅 구조 |
| 3GPP | *3GPP TS 33.501* | 망 기능 사이 호출 보호 |
| 3GPP | *3GPP TS 33.117*, *3GPP TS 33.527* | 망 제품·가상화 제품의 보안 보증 |
| 3GPP | *3GPP TS 28.500* 시리즈 | 가상화 망 기능의 관리 개념 |
| ETSI | ETSI NFV 보안 규격 시리즈 | 가상화 인프라·관리 보안 |
| 미국 | CISA·NSA 5G 자료 | 5G 클라우드 인프라 위협(내부 이동 포함)과 통제 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix), ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G 통제 정리, NFV 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 가상화 기반의 신뢰
- [08-01 VM Escape](08-01-VM_Escape.md) — 실행 경계 탈출
- [08-04 Container Image Tampering](08-04-Container_Image_Tampering.md) — 이미지 변조
- [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md) — 슬라이스 수준 격리 실패
- [Kubernetes Security](../../../cloud-security/cloud-native/kubernetes-security.md) — 클러스터의 다중 임차와 서비스 계정
- [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) — 오케스트레이터 장악
- [Security Risks 08. NFV & Cloud](README.md)

## 출처

- 3GPP, *TS 23.501*, *TS 23.548*, *TS 33.501*, *TS 33.117*, *TS 33.527*, *TS 28.500* 시리즈. ETSI NFV 보안 규격 시리즈.
- CISA·NSA 5G 자료, ENISA 5G 통제·NFV 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
