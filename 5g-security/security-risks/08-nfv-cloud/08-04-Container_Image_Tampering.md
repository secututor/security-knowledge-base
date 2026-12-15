# 08-04. Container Image Tampering (컨테이너·VNF 이미지 변조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, ETSI=European Telecommunications Standards Institute, NFV=Network Functions Virtualization, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

Container Image Tampering(이미지 변조)은 망 기능(NF:Network Function)을 배포하는 데 쓰는 **컨테이너 이미지나 VNF(Virtualized Network Function) 패키지·이미지가 만들어진 뒤 실행되기 전에 바뀌어, 변조된 내용이 정상 망 기능으로 실행되는** 위협이다. 가상화된 망 기능은 이미지에서 출발하므로, 이미지가 바뀌면 그 위의 모든 보호, 즉 상호 인증(Mutual Authentication)과 접근 토큰(Access Token)은 변조된 코드가 정상 자격으로 쓰게 된다.

- 이 문서는 08-04 Container Image Tampering과 함께 08-05 VNF Image Tampering(VNF 이미지 변조)을 다룬다. 두 이슈는 **배포 단위(이미지·패키지)의 무결성(Integrity)이 저장·전달·배포 단계에서 깨지는 위협**이라는 점이 같고, 형식만 다르다.
- 제조사의 개발·빌드 단계에서 오염된 채 오는 경우는 [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md), 실행된 뒤 격리를 넘는 것은 [08-01 VM Escape](08-01-VM_Escape.md), 오케스트레이터 자체의 장악은 [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md)에서 다룬다. 이 문서는 **사업자가 받은 뒤의 저장소·전달·배포 단계**에 초점을 둔다.
- 이미지의 출처와 무결성이 신뢰의 출발점이라는 점은 [Slicing, Virtualization & O-RAN Security 3.5 클라우드 네이티브와 컨테이너](../../fundamentals/slicing-virtualization-oran-security.md#35-클라우드-네이티브와-컨테이너)에, 이미지 서명(Image Signing)·레지스트리의 일반 통제는 [Container Security](../../../cloud-security/cloud-native/container-security.md)에 있다.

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
| 컨테이너 이미지와 레지스트리 | 이미지 계층, 태그, 다이제스트, 저장소 접근 권한 | 망 기능 컨테이너가 레지스트리에서 내려받아 실행된다 |
| VNF 패키지 | 패키지 설명(배포 요구·자원·연결), 소프트웨어 이미지, 목록(manifest)과 서명 | ETSI NFV는 VNF 패키지 형식과 무결성·진위 확인(Authenticity verification) 수단을 정의한다 |
| 가상화 기반(NFVI:NFV Infrastructure)의 이미지 저장소(Image repository) | 가상 머신 이미지 | 가상화 인프라 관리(VIM:Virtualised Infrastructure Manager) 쪽에 저장된 이미지로 VNF 인스턴스가 만들어진다 |
| 등록(onboarding)·배포 단계 | 패키지 등록, 배포 시점 확인 | 오케스트레이터와 클러스터가 받은 패키지·이미지를 확인하고 배치한다 |
| 배포 설명과 설정 | 이미지와 함께 쓰이는 배포 정의(권한·포트·마운트) | 이미지가 정상이어도 배포 정의가 바뀌면 실행 권한이 달라진다 |
| 엣지 사이트의 사본 | 원격 사이트의 레지스트리 사본(Registry mirror)·캐시 | 기지국·엣지 사이트에 이미지 사본을 두는 구성이 있다 |
| 서명 키와 신뢰 설정 | 서명 키, 신뢰하는 서명자 목록 | 서명 검증의 신뢰 근거다 |

- 핵심 표면은 **이미지가 확인된 시점과 실행되는 시점 사이**다. 확인하지 않은 단계가 있으면 그 단계 이후의 변조는 정상 이미지로 실행된다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 레지스트리·저장소 쓰기 권한 | 이미지를 올리거나 바꿀 수 있는 권한이 넓거나 그 자격 증명(Credential)이 유출된다 | 운영 | 쓰기 권한 계정·연동 자격 증명의 침해 |
| 태그 재지정 | 태그는 다른 이미지를 가리키도록 바뀔 수 있다. 다이제스트(내용 해시(Content hash))로 지정하면 내용이 고정되지만, 태그로 지정하면 같은 이름으로 다른 이미지가 배포될 수 있다 | 구조적 특성과 사업자 설정 | 태그 기반 배포, 태그 변경 권한 |
| 서명 검증 미적용 | 이미지·패키지에 서명이 있어도 배포 시점에 검증을 강제하지 않으면 서명 없는 이미지나 다른 서명자의 이미지가 실행된다 | 사업자 설정 | 검증 정책 미설정 또는 예외 허용 |
| 등록 시점에만 확인 | 패키지 등록 때 무결성을 확인해도 이후 이미지 저장소나 오케스트레이터에서 가상화 인프라 관리로 전달되는 과정에서 이미지가 바뀔 수 있다. 가상화 제품 보안 보증(*3GPP TS 33.527*)은 등록 때의 검증과 인스턴스 생성(Instantiation) 때의 이미지 검증을 함께 다루므로, 위험은 인스턴스 생성 시점 검증이 실제로 적용되지 않는 구성에서 생긴다 | 구현·사업자 운영 | 등록 뒤 저장소·전달 경로 변경, 인스턴스 생성 시점 검증 미적용 |
| 배포 정의의 변경 | 이미지와 별개로 배포 정의(특권, 호스트 마운트, 네트워크)를 바꾸면 정상 이미지가 넓은 권한으로 실행된다 | 운영 | 배포 정의 변경 권한 → [08-01](08-01-VM_Escape.md) |
| 서명 키·신뢰 설정의 침해 | 서명 키가 유출되거나 신뢰하는 서명자 목록이 바뀌면 변조 이미지가 유효한 서명을 가진다 | 운영 | 서명 키 또는 신뢰 설정에 대한 접근 |
| 엣지 사본의 관리 | 원격 사이트의 사본·캐시가 중앙과 같은 검증·접근 통제(Access Control)를 받지 않는다 | 사업자 운영 | 원격 사이트 접근 |
| 서명 검증의 범위 | 서명 검증은 서명자가 서명한 내용 그대로라는 것을 보여 줄 뿐 무해성을 보이지 않는다. 오염된 채 서명된 이미지는 검증을 통과한다 | 구조적 특성 | 서명 이전 단계의 오염 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 제품 보안 보증 규격(*3GPP TS 33.117*)은 네트워크 제품 소프트웨어 패키지의 설치·갱신 때 암호학적 무결성 검증(Cryptographic integrity verification)과 검증 실패 시 설치·실행 차단, 승인된 사용자만 갱신을 시작하도록 요구하고, 가상화 제품의 VNF 패키지·이미지 무결성은 *3GPP TS 33.527*이 더 구체적으로 다루며, ETSI NFV는 VNF 패키지의 무결성·진위 확인 수단을 정의한다. 위험을 가르는 것은 그 확인이 **어느 단계에서 실제로 강제되는가**와 저장소·서명 키·배포 정의의 보호다.
- 확인 시점은 등록, 저장, 전달, 인스턴스 생성, 실행 중으로 나뉜다. 등록·인스턴스 생성 시점 검증은 **새로 만들어지는 인스턴스**에 변조 이미지가 쓰이는 것을 막는 수단이며, 이미 실행 중인 인스턴스의 메모리·파일 시스템·실행 상태를 복구하거나 바꾸지 않는다. 실행 중 인스턴스가 갱신·재생성·재배포되면 그때 새 검증이 적용될 수 있다. 실행 중 무결성은 별도의 런타임 보호 문제다.

**4G와의 차이.** 4G 코어에서도 전용 장비와 NFV 기반 가상화 망 기능(VNF)이 함께 쓰였고, 제조사 소프트웨어·펌웨어 갱신이 중요한 운영 방식이었다. 5G 클라우드 네이티브 환경은 컨테이너 이미지, 이미지 레지스트리, 오케스트레이션 배포 정의, 지속적 배포(CD:Continuous Deployment), 자동 확장(Auto Scaling)·재배포가 넓어져 같은 이미지가 여러 단계를 거쳐 여러 번 배포되므로, **저장과 배포의 각 단계가 무결성 확인 지점**이 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 레지스트리의 이미지 교체 | 레지스트리 쓰기 권한이나 그 자격 증명의 침해 | 태그 기반 배포이고 배포 시점 서명 검증이 없음 | 다음 배포·확장·재시작에서 변조 이미지 실행 |
| B. 가상화 이미지 저장소 변경 | 가상화 인프라 관리 쪽 저장소 접근 | 등록 뒤 재확인 없이 저장소 이미지로 인스턴스 생성 | 변조된 VNF 인스턴스 실행 |
| C. 배포 정의 변경 | 배포 정의·오케스트레이션 설정 변경 권한 | 배포 정의 변경의 검토·정책 확인이 없음 | 정상 이미지의 과도한 권한 실행 → [08-01](08-01-VM_Escape.md) |
| D. 서명 키·신뢰 설정 침해 | 서명 키나 신뢰 설정에 대한 접근 | 키 보호·변경 감사가 약함 | 유효한 서명을 가진 변조 이미지 배포 |
| E. 엣지 사본 오염 | 원격 사이트의 사본·캐시 접근 | 원격 사이트에서 서명 검증을 하지 않음 | 그 사이트의 망 기능 실행 이미지 변조 |
| F. 서명 이전 오염 | 제조사·빌드 단계의 침해 | 서명이 오염 뒤에 이뤄짐 | 검증을 통과하는 오염 이미지 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    P["제조사 패키지·이미지<br>(서명)"]
    O["등록 확인"]
    R["레지스트리·이미지 저장소"]
    D["배포 시점 확인"]
    X["실행되는 망 기능"]
    P --> O --> R --> D --> X
    A1["저장소 변조"] -.->|"등록 뒤"| R
    A2["배포 정의 변경"] -.-> D
```

텍스트 설명: 제조사가 서명한 패키지·이미지는 등록 확인을 거쳐 레지스트리·이미지 저장소에 들어가고, 배포 시점 확인을 거쳐 망 기능으로 실행된다. 등록 뒤 저장소의 이미지가 바뀌면 등록 확인은 그 변경을 보지 못하므로, 배포 시점에 서명과 다이제스트를 다시 확인해야 변조를 막을 수 있다. 배포 정의의 변경은 이미지 서명과 별개이므로 배포 정의도 따로 정책으로 확인해야 한다. 이 그림은 설명용 모델이며 실제 확인 지점은 사업자 구성과 도구에 따라 다르다.

- 시나리오 A~E는 **사업자 쪽 저장소·관리·원격 사이트에 대한 접근**을, F는 **제조사·빌드 단계의 침해**를 전제로 한다.
- 이 문서는 이미지 변조 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 무결성(Integrity) | 망 기능이 의도하지 않은 코드로 동작 | 변조 이미지가 확인 없이 실행된 경우 |
| 기밀성(Confidentiality) | 망 기능이 다루는 가입자 정보·키·토큰의 유출 | 변조 코드가 그 정보에 접근할 수 있는 망 기능인 경우 |
| 가용성(Availability) | 망 기능 장애, 같은 이미지를 쓰는 여러 인스턴스의 동시 장애 | 변조가 동작을 멈추게 하는 경우 |
| 신뢰 연쇄 | 변조 망 기능이 정상 인증서·토큰으로 다른 기능을 호출 | 망 기능 자격 증명이 실행 환경에 주어지는 경우 → [06-01](../06-sba-security/06-01-NF_Impersonation.md) |
| 영향 범위 | 같은 이미지를 쓰는 모든 인스턴스·사이트 | 배포 규모와 자동 확장 범위에 따라 다르다 |

- 영향의 크기는 **변조가 들어간 단계 이후에 확인 지점이 있는가, 그 이미지가 어느 망 기능에 얼마나 배포되는가**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 패키지 등록 시 무결성·진위 확인(목록의 다이제스트 대조, 서명·인증서 검증) | ETSI NFV가 정의한 수단, 적용은 사업자 운영 | 받은 패키지의 변조를 찾는다. 등록 뒤 저장소·전달 경로 변경은 인스턴스 생성 시점 검증으로 따로 막아야 한다 |
| 인스턴스 생성·배포 시점 서명 검증 강제와 다이제스트 지정 | 가상화 제품 보증 요구(*3GPP TS 33.527*)와 사업자 설정 | 시나리오 A·B·E를 줄인다. 예외 허용이 우회로가 되지 않게 관리한다. 다이제스트는 내용을 고정할 뿐 그 이미지가 무해하거나 믿을 만한 공급자가 만들었음을 보장하지 않는다. 이미 실행 중인 인스턴스는 바꾸지 않는다 |
| 레지스트리·저장소 쓰기 권한 최소화와 변경 감사 | 사업자 운영 | 시나리오 A·B의 출발점을 줄인다 |
| 배포 정의의 정책 확인(특권·호스트 마운트·네트워크 제한) | 사업자 설정 | 시나리오 C를 줄인다 → [Kubernetes Security 3.4 어드미션 제어와 Pod 보안 기준](../../../cloud-security/cloud-native/kubernetes-security.md#34-어드미션-제어와-pod-보안-기준) |
| 서명 키 보호와 신뢰 설정 변경 통제 | 사업자 운영 | 시나리오 D를 줄인다 |
| 원격 사이트의 사본에도 같은 검증 적용 | 사업자 운영 | 시나리오 E를 줄인다 |
| 구성요소 목록과 출처 증명(Provenance Attestation) 확인, 취약점(Vulnerability) 검사 | 사업자 운영과 제조사 제공 자료 | 시나리오 F의 위험을 줄이지만 서명 이전 오염을 모두 찾지는 못한다 → [Software Supply Chain](../../../security-fundamentals/secure-development/software-supply-chain.md) |
| 제품 보안 보증의 패키지 무결성 요구 활용 | 표준이 정의한 요구(*3GPP TS 33.117*, 가상화 제품에는 *3GPP TS 33.527*) | 제품이 설치·갱신 때 패키지 무결성을 검증하는지(*3GPP TS 33.117*), VNF 패키지·이미지를 등록·인스턴스 생성 때 검증하는지(*3GPP TS 33.527*) 확인하는 기준이다. 사업자 쪽 저장소·파이프라인·배포 정의는 별도로 점검한다 |

### 6.2 탐지

- 레지스트리·이미지 저장소의 업로드·태그 변경·삭제 이력을 감사하고, 승인된 변경 기록과 대조한다.
- 실행 중인 인스턴스의 이미지 다이제스트를 승인된 목록과 주기적으로 비교한다.
- 배포 시점 검증의 거부·예외 기록과 배포 정의 변경 이력을 본다.

### 6.3 점검

- 망 기능별로 이미지 지정 방식(태그·다이제스트), 등록·배포 시점의 검증 위치, 저장소 권한, 서명 키와 신뢰 설정 관리, 원격 사이트 사본의 검증, 배포 정의 정책을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준·규격이 정의한 수단(패키지 형식과 무결성 확인, 제품 보증 요구)**과 **사업자 운영(검증 강제 위치, 권한, 키 관리(Key Management))**을 나눠 적는다. 서명 검증 통과를 무해성의 근거로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.117* | 네트워크 제품 소프트웨어 패키지의 설치·갱신 무결성 검증 요구 |
| 3GPP | *3GPP TS 33.527* | 가상화 네트워크 제품(Virtualized network products)의 보안 보증(VNF 패키지·이미지 무결성, 신뢰된 이미지로부터의 인스턴스 생성) |
| 3GPP | *3GPP TS 28.500* 시리즈 | 가상화 망 기능의 관리 개념 |
| ETSI | ETSI NFV 규격 시리즈(VNF 패키지 형식·보안 포함) | VNF 패키지의 구성과 무결성·진위 확인 |
| 미국 | CISA·NSA 5G 자료 | 5G 클라우드 인프라 위협과 통제 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix), ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G 통제 정리, NFV 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — 이미지와 클라우드 네이티브
- [Container Security](../../../cloud-security/cloud-native/container-security.md) — 이미지 서명·레지스트리·배포 시점 확인
- [Software Supply Chain](../../../security-fundamentals/secure-development/software-supply-chain.md) — 구성요소 목록과 출처 증명
- [08-01 VM Escape](08-01-VM_Escape.md) — 실행 뒤 격리 경계
- [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) — 공급 경로 전체의 신뢰
- [08-08 Orchestrator Compromise](08-08-Orchestrator_Compromise.md) — 오케스트레이터 장악
- [Security Risks 08. NFV & Cloud](README.md)

## 출처

- 3GPP, *TS 33.117*, *TS 33.527*, *TS 28.500* 시리즈. ETSI NFV 규격 시리즈.
- CISA·NSA 5G 자료, ENISA 5G 통제·NFV 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
