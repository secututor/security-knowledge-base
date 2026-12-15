# 08-08. Orchestrator Compromise (오케스트레이터 장악과 기반 설정 변조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, O-RAN=Open RAN, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, NIST=미국 국립표준기술연구소

## 1. 개요 (What)

Orchestrator Compromise(오케스트레이터 장악)는 망 기능(NF:Network Function)을 배치·변경·삭제하는 **관리·오케스트레이션 계층(MANO:Management and Orchestration, 컨테이너 오케스트레이션의 제어 평면(Control Plane), O-RAN의 서비스 관리·오케스트레이션(SMO:Service Management and Orchestration))을 공격자가 장악하거나 그 권한을 악용해, 그 아래 여러 망 기능과 기반을 한 번에 바꾸는** 위협이다. 오케스트레이터는 정상 기능으로 망 기능을 만들고 지우고 설정을 바꾸므로, 장악되면 탈출이나 위조 없이 **정상 관리 동작**으로 넓은 피해를 낼 수 있다.

- 이 문서는 08-08 Orchestrator Compromise와 함께 08-09 Cloud Configuration Tampering(클라우드 기반 설정 변조)을 다룬다. 두 이슈는 **기반 관리 권한으로 배치와 설정을 바꾸는 위협**이라는 점이 같다. 앞의 것은 관리 계층 자체의 장악을, 뒤의 것은 그 권한이나 설정 원천(구성 저장소(Configuration repository), 배포 정의)을 통한 변경을 가리킨다.
- 슬라이스 관리 계층의 변조는 [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md), 배포 이미지의 변조는 [08-04 Container Image Tampering](08-04-Container_Image_Tampering.md), 임차인 사이 이동은 [08-06 Multi-Tenant Isolation Failure](08-06-Multi-Tenant_Isolation_Failure.md), 서버 플랫폼 자체의 무결성(Integrity)은 [08-10 Hardware/Platform Integrity Failure](08-10-Hardware_Platform_Integrity_Failure.md), 운영 중 보안 설정 오류 일반은 [10-05 5G Security Misconfiguration](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md)에서 다룬다.
- 가상화 관리 구성요소와 신뢰 집중은 [Slicing, Virtualization & O-RAN Security 3.4 가상화 기반의 신뢰](../../fundamentals/slicing-virtualization-oran-security.md#34-가상화-기반의-신뢰)에, 관리 평면의 일반 보안은 [Management Plane Security](../../../cloud-security/fundamentals/management-plane-security.md)에 있다.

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
| NFV 관리·오케스트레이션 | 오케스트레이터(NFVO:NFV Orchestrator), 망 기능 관리(VNFM:VNF Manager), 가상화 인프라 관리(VIM:Virtualised Infrastructure Manager) | NFVO는 네트워크 서비스 수명주기(Network Service (NS) lifecycle)와 가상화 인프라 자원 오케스트레이션(NFVI resource orchestration)을, VNFM은 VNF 인스턴스 수명주기(VNF instance lifecycle)를, VIM은 가상화 인프라의 컴퓨팅·저장·네트워크 자원 관리를 맡는다 |
| 컨테이너 오케스트레이션 제어 평면 | API 서버, 클러스터 상태 저장소(cluster state store), 컨트롤러 | 클라우드 네이티브 망 기능의 배치·확장·네트워크 정책을 정한다 |
| O-RAN 관리 계층 | 서비스 관리·오케스트레이션(SMO:Service Management and Orchestration)과 O-Cloud 관리(O2) | SMO가 O2로 O-Cloud(O-RAN 구성요소가 실행되는 클라우드 기반)를 관리한다. O2는 인프라 관리 서비스(O2-IMS:Infrastructure Management Services)와 배포 관리 서비스(O2-DMS:Deployment Management Services)로 나뉜다 |
| 설정 원천 | 구성 저장소(코드형 인프라(IaC:Infrastructure as Code)·배포 정의), 배포 파이프라인 | 저장소의 내용이 자동으로 실제 구성이 되는 구조가 있다 |
| 관리 자격 증명(Credential)과 비밀 정보(Secrets) | 관리자·자동화 계정, 오케스트레이터가 보관하는 인증서·토큰·키 | 오케스트레이터가 망 기능에 비밀 정보를 전달하기도 한다 |
| 관리 인터페이스 | 오케스트레이터의 북향·남향 API(northbound·southbound API) | 상위 관리 시스템과 하위 인프라·망 기능을 잇는다 |

- 핵심 표면은 **오케스트레이터가 가진 권한의 범위**다. 오케스트레이터는 많은 망 기능을 한 번에 바꿀 수 있어 신뢰가 집중된다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 관리 자격 증명의 침해 | 관리자·자동화 계정, 관리 시스템 사이 연동 자격 증명이 유출되면 정상 권한으로 모든 관리 동작을 할 수 있다 | 운영 | 자격 증명 유출, 다중 인증(MFA:Multi-Factor Authentication)·접근 경로 제한 부족 |
| 관리 인터페이스의 노출 | 오케스트레이터 API가 넓은 망에서 접근 가능하거나 인증·인가(Authorization)가 약하다. O-RAN 보안 규격은 O2에 상호 인증(Mutual Authentication)·기밀성(Confidentiality)·무결성·재전송 방지(Replay Protection)와 최소 권한(Least Privilege) 기반 인가를 요구하고 TLS·상호 TLS(Mutual TLS)·OAuth 2.0 기반 통제를 정의하지만, 규격의 '지원' 요구와 실제 배포에서의 활성화·정책은 구분해 확인한다 | 사업자 설정과 규격 선택 | 관리 인터페이스 도달 |
| 넓은 관리 권한 | 하나의 계정·역할이 모든 망 기능·임차인·사이트에 대한 생성·변경·삭제 권한을 가진다 | 사업자 운영 | 그 계정·역할의 침해 |
| 설정 원천의 쓰기 권한 | 구성 저장소나 배포 파이프라인에 쓸 수 있으면 오케스트레이터에 직접 접근하지 않고도 실제 구성이 바뀐다 | 운영 | 저장소·파이프라인 쓰기 권한, 변경 검토 생략 |
| 의도 구성(Intended (desired) configuration)과 실제 구성의 차이 | 오케스트레이터 밖에서 직접 바꾼 설정이 감지되지 않거나, 반대로 자동 동기화·자동 복원(auto-sync·self-heal)이 켜진 구성에서는 수동으로 적용한 보안 조치가 저장소의 선언 상태(Declared (desired) state)로 되돌아간다. 이 동작은 도구와 동기화 설정에 따라 다르다 | 운영 | 구성 차이 감시 부족 |
| 오케스트레이터가 보관하는 비밀 정보 | 망 기능에 전달하는 인증서·토큰·키를 오케스트레이터가 평문이나 넓은 접근 권한으로 보관한다 | 구현·운영 | 오케스트레이터 저장소 접근 |
| 오케스트레이터 소프트웨어의 취약점(Vulnerability) | 관리 소프트웨어와 그 의존 구성요소의 결함 | 구현 | 해당 결함과 접근 경로 |
| 노드 자격 증명의 권한 | 노드가 침해되면 그 노드에 저장된 자격 증명이나 노드 에이전트(node agent)의 API 권한이 악용될 수 있다. 정상적인 노드 인증·인가 구성(노드 전용 인가(Node Authorization)와 노드 권한 제한(NodeRestriction admission plugin))에서는 노드 권한이 자기 노드와 그 위 워크로드에 한정되어 곧바로 클러스터 관리자 권한이 되지는 않는다. 노드에 넓은 서비스 계정(Service Account) 권한, 관리 API 자격 증명, 배포 토큰을 두는 구성에서 관리 계층으로 번질 위험이 커진다 | 사업자 설정 | 노드 침해 → [08-01](08-01-VM_Escape.md) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 3GPP는 가상화 망 기능의 관리 개념(*3GPP TS 28.500* 시리즈)과 서비스 기반 관리 구조(*3GPP TS 28.533*)를 정하고, NFV 관리·오케스트레이션의 인터페이스와 보안은 ETSI NFV 규격이, O-RAN 관리 인터페이스의 보안은 O-RAN Alliance 보안 규격이 다룬다. 관리 계정의 권한 설계와 운영 통제는 사업자 몫이다.
- 오케스트레이터 장악은 **실행 환경의 격리 경계를 넘는 탈출과 구별된다.** 공격자가 정상 관리 권한을 얻으면 관리 API, 선언적 구성 저장소(Declarative Configuration Repository), 배포 파이프라인으로 배포·권한·네트워크·자원 격리 설정을 바꿀 수 있다. 그래서 실행 격리를 강하게 해도 관리 계층이 장악되면 그 격리 설정 자체가 바뀔 수 있다. 다만 권한 분리, 변경 승인, 별도 보안 관리 영역, 정책 검증이 있으면 바꿀 수 있는 범위는 줄어든다.
- 진입점은 세 갈래로 나눠 본다. 실행 계층 침해는 취약점으로 컨테이너·VM·호스트의 격리를 넘는 것([08-01](08-01-VM_Escape.md)), 관리 계층 침해는 정상 관리 권한·구성 원천을 악용하는 것(이 문서), 공급망(Supply Chain) 계층 침해는 이미지 저장소·패키지 서명(Package signing)·파이프라인을 조작해 악성 워크로드를 정상 배포 절차로 들이는 것([08-04](08-04-Container_Image_Tampering.md))이다.
- 플랫폼 무결성 확인 결과를 배치에 쓰는 구성에서는 오케스트레이터가 그 배치 결정을 집행한다. 관리 계층이 장악되면 증명 결과(Attestation results)와 무관하게 확인되지 않은 서버에 망 기능을 배치할 수도 있다 → [08-10](08-10-Hardware_Platform_Integrity_Failure.md)

**4G와의 차이.** 4G 망 요소도 운용 관리(OAM:Operations, Administration and Maintenance) 시스템으로 설정을 바꿨고, 관리 계정 침해는 그때도 큰 위험이었다. 5G의 가상화·클라우드 네이티브 망은 관리 계층이 설정 변경을 넘어 **망 기능 자체의 생성·삭제·배치와 네트워크 정책까지** 자동으로 수행하므로, 관리 계층 하나에 모이는 권한이 더 크다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 관리 자격 증명으로 망 기능 변경 | 관리자·자동화 계정의 침해 | 다중 인증·접근 경로 제한·변경 승인이 약함 | 망 기능 삭제·재배치, 설정 변경, 악성 워크로드 배치 |
| B. 설정 원천 변조 | 구성 저장소·배포 파이프라인 쓰기 권한 | 변경 검토·서명 없이 자동 반영 | 네트워크 정책 완화, 권한 확대, 이미지 지정 변경 → [08-04](08-04-Container_Image_Tampering.md) |
| C. 노출된 관리 API 악용 | 관리 인터페이스에 도달할 수 있는 위치 | 인증·인가가 약하거나 소프트웨어 결함이 있음 | 오케스트레이터 권한 획득 |
| D. 노드에서 관리 계층으로 | 실행 노드 하나의 침해 | 노드 권한 제한이 적용되지 않았거나, 노드에 넓은 관리 자격 증명·배포 토큰이 있음 | 클러스터·인프라 수준 변경 → [08-01](08-01-VM_Escape.md) |
| E. 비밀 정보 수집 | 오케스트레이터 저장소·상태 저장소 접근 | 비밀 정보 암호화·접근 통제(Access Control)가 약함 | 망 기능 인증서·토큰 수집 → [06-01](../06-sba-security/06-01-NF_Impersonation.md) |
| F. 보안 조치 덮어쓰기 | 공격자 없음 또는 설정 원천 변경 | 자동 동기화가 수동 보안 조치를 이전 상태로 되돌림 | 차단·격리 조치의 무효화 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    C["관리 자격 증명"]
    G["구성 저장소·파이프라인"]
    N["침해된 실행 노드"]
    O["오케스트레이터<br>(관리·오케스트레이션 계층)"]
    W["여러 망 기능·네트워크 정책·인프라 자원"]
    C -->|"유출"| O
    G -->|"자동 반영"| O
    N -->|"넓은 노드 권한"| O
    O -->|"정상 관리 동작"| W
```

텍스트 설명: 공격자는 유출된 관리 자격 증명, 자동으로 반영되는 구성 저장소·파이프라인, 넓은 관리 권한을 가진 침해된 실행 노드 중 하나로 오케스트레이터의 권한에 닿는다. 오케스트레이터는 그 권한으로 여러 망 기능, 네트워크 정책, 인프라 자원을 정상 관리 동작으로 바꾸므로, 실행 격리가 유지되어도 피해가 넓다. 세 출발점마다 다중 인증, 변경 검토, 노드 권한 최소화를 두면 경로가 줄어든다. 이 그림은 설명용 모델이며 실제 관리 구성은 사업자 구성에 따라 다르다.

- 시나리오 A·C는 **관리 자격 증명이나 관리 인터페이스 도달**을, B는 **설정 원천 쓰기 권한**을, D는 **실행 노드 침해**를, E는 **오케스트레이터 저장소 접근**을 전제로 한다. F는 공격자 없이도 생긴다.
- 이 문서는 관리 계층 공격 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 여러 망 기능의 삭제·중단, 사이트 단위 서비스 중단 | 삭제·변경 권한을 얻은 경우 |
| 무결성(Integrity) | 망 기능 배치·설정·네트워크 정책의 변경, 악성 워크로드 배치 | 변경 권한이나 설정 원천 쓰기 권한을 얻은 경우 |
| 기밀성(Confidentiality) | 망 기능 인증서·토큰·키 노출과 이를 이용한 망 기능 가장 | 오케스트레이터가 비밀 정보를 보관하고 그 접근을 얻은 경우 |
| 격리 | 분리 배치·네트워크 정책이 바뀌어 임차인·슬라이스 격리가 약해짐 | 배치·정책 변경 권한을 얻은 경우 → [08-06](08-06-Multi-Tenant_Isolation_Failure.md) |
| 영향 범위 | 오케스트레이터가 관리하는 모든 망 기능·사이트 | 관리 권한의 범위와 계층 분리에 따라 다르다 |

- 영향의 크기는 **침해된 권한의 범위, 관리 계층의 분리(사이트·임차인·기능별), 변경 승인과 되돌리기 절차**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 관리 접근의 다중 인증, 관리 경로 제한, 특권 접근 관리 | 사업자 운영 | 시나리오 A·C를 줄인다. 자동화 계정은 다중 인증 대신 권한·출발지 제한과 자격 증명 수명 관리(Credential lifecycle management)가 필요하다 → [PAM](../../../security-fundamentals/access-control/pam.md) |
| 관리 인터페이스의 규격 보호 수단 적용(ETSI NFV 관리 인터페이스, O-RAN O2 등) | 각 규격이 정한 수단, 적용은 사업자 구성 | 알 수 없는 관리 요청을 막는다. 침해된 정상 계정은 막지 못한다 |
| 관리 권한의 범위 분리(사이트·임차인·기능별, 조회·변경·삭제 분리) | 사업자 운영 | 한 계정 침해의 피해 범위를 줄인다 |
| 설정 원천의 변경 검토·서명·보호된 분기(Protected branch)와 파이프라인 권한 최소화 | 사업자 운영 | 시나리오 B를 줄인다 → [Software Supply Chain](../../../security-fundamentals/secure-development/software-supply-chain.md) |
| 의도 구성과 실제 구성의 주기적 대조, 보안 조치의 설정 원천 반영 | 사업자 운영 | 시나리오 F와 직접 변경을 찾는다 |
| 오케스트레이터 비밀 정보의 암호화 저장과 접근 최소화 | 구현·사업자 운영 | 시나리오 E를 줄인다 → [Kubernetes Security 3.6 Secret 보호](../../../cloud-security/cloud-native/kubernetes-security.md#36-secret-보호) |
| 노드 인증·인가 제한 적용, 노드에 두는 서비스 계정·관리 자격 증명·배포 토큰 최소화 | 사업자 설정 | 시나리오 D를 줄인다 |
| 관리 계층의 보안 갱신과 관리망 분리(Management network separation) | 사업자 운영 | 시나리오 C를 줄인다 |
| 관리 계층 상태의 백업과 복구 절차 | 사업자 운영 | 장악·삭제 뒤 복구 시간을 줄인다. 백업도 같은 자격 증명으로 지울 수 없게 분리한다 |

### 6.2 탐지

- 관리 동작(생성·삭제·권한 변경·네트워크 정책 변경)의 주체·시간·규모를 감사하고 평소와 다른 패턴을 경보한다.
- 설정 원천의 변경 이력을 승인 기록과 대조한다.
- 실제 구성과 의도 구성의 차이, 비밀 정보 조회 이력, 노드 자격 증명의 관리 API 사용을 감시한다.

### 6.3 점검

- 관리 계정·역할별 권한 범위, 관리 인터페이스의 노출과 보호 수단, 설정 원천의 쓰기 권한과 검토 절차, 구성 차이 감시, 비밀 정보 보관 방식, 노드 권한, 백업 분리를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격이 정한 부분(관리 구조, 인터페이스 보호 수단)**과 **사업자 운영(권한 설계, 변경 통제, 구성 대조)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 28.500* 시리즈 | 가상화 망 기능의 관리 개념 |
| 3GPP | *3GPP TS 28.533* | 서비스 기반 관리 구조 |
| ETSI | ETSI NFV 규격 시리즈 | NFV 관리·오케스트레이션 구조·인터페이스·보안 |
| O-RAN | O-RAN Alliance WG11 규격 | SMO·O2 보안 요구 |
| 미국 | CISA·NSA 5G 자료 | 5G 클라우드 인프라 보안 가이드(내부 이동(Lateral Movement) 방지·탐지, 네트워크 자원 격리 등 문서별 주제) |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix), ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G 통제 정리, NFV 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 가상화 기반의 신뢰
- [Management Plane Security](../../../cloud-security/fundamentals/management-plane-security.md) — 관리 평면의 일반 보안
- [Kubernetes Security](../../../cloud-security/cloud-native/kubernetes-security.md) — 클러스터 제어 평면
- [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md) — 슬라이스 관리 계층
- [08-04 Container Image Tampering](08-04-Container_Image_Tampering.md), [08-06 Multi-Tenant Isolation Failure](08-06-Multi-Tenant_Isolation_Failure.md) — 이미지 변조(Image tampering), 임차인 격리
- [Security Risks 08. NFV & Cloud](README.md)

## 출처

- 3GPP, *TS 28.500* 시리즈, *TS 28.533*. ETSI NFV 규격 시리즈. O-RAN Alliance 보안 규격.
- CISA·NSA 5G 자료, NIST CSWP 36E, ENISA 5G 통제·NFV 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
