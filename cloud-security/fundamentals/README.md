# Cloud Security Fundamentals (클라우드 보안 기초)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance

클라우드를 **무엇으로 정의하고, 어떤 구조 위에서 동작하며, 보안 책임이 사업자와 고객 사이에 어떻게 나뉘는지**를 다루는 하위 영역이다.
클라우드 사고의 상당수는 새로운 공격 기법보다 책임 경계를 잘못 이해한 데서 시작한다. 고객이 맡아야 할 설정·계정·데이터를 사업자가 지켜 줄 것이라고 가정하거나, 반대로 고객이 확인할 수 없는 사업자 영역을 확인했다고 믿는 경우다.
중심 질문은 **이 서비스에서 어느 계층을 누가 운영하고, 고객이 통제할 수 있는 것과 보증 자료로만 확인할 수 있는 것은 무엇이며, 그 구조에서 어떤 위협이 생기는가**다.

> 이 하위 영역은 다른 클라우드 하위 영역의 공통 바탕이다. 신원(Identity)·네트워크·데이터·운영의 세부 통제는 각 하위 영역에서 다루고, 여기서는 그 통제가 놓이는 구조와 책임을 정한다.

---

## 1. 클라우드 보안 기초 지도

### 1.1 개념 → 책임 → 구조 → 위협 → 설계

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 개념 (Concepts) | 무엇을 클라우드라고 부르는가? | 정의와 필수 특성(주문형 셀프서비스(On-demand Self-service)·폭넓은 네트워크 접근(Broad Network Access)·자원 풀링(Resource Pooling)·빠른 탄력성(Rapid Elasticity)·측정 서비스(Measured Service)), 멀티 테넌시(Multi-tenancy) 개념, 역할(고객·사업자·파트너와 그 하위 역할(Sub-role), 규제기관 같은 외부 이해관계자), 클라우드 활동(Cloud Computing Activity)과 기능 유형(Cloud Capabilities Type), 서비스 범주(IaaS:Infrastructure as a Service·PaaS:Platform as a Service·SaaS:Software as a Service 등), 배포 모델(퍼블릭·프라이빗·하이브리드·커뮤니티·멀티 클라우드), 구성 기술 | [01](cloud-computing-concepts.md) |
| 책임 (Responsibility) | 누가 무엇을 지키는가? | 서비스 범주별 책임 분담, 개별 서비스와 계약으로 경계 확인, 고객이 물려받는 통제와 고객이 갖춰야 할 통제, 책임 분담을 오해할 때의 결과 | [02](shared-responsibility-model.md) |
| 구조 (Infrastructure) | 무엇 위에서 동작하는가? | 지역·가용 영역(Availability Zone)과 사업자 시설, 연산·저장·네트워크 구성요소, 테넌트 분리 설계, 사업자 데이터센터를 보증 자료로 확인하는 방법 | [03](cloud-infrastructure-components.md) |
| 가상화 (Virtualization) | 다른 고객과 무엇을 나눠 쓰는가? | 하이퍼바이저(Hypervisor) 유형과 격리, 가상 하드웨어(Virtual Hardware) 설정, 게스트 도구, 임시 연산(Ephemeral Computing), 하드웨어 기반 보호(HSM:Hardware Security Module·TPM:Trusted Platform Module), 호스트 클러스터(Host Cluster)와 게스트의 가용성(Availability) | [04](virtualization-security.md) |
| 관리 평면 (Management Plane) | 클라우드를 무엇으로 움직이는가? | 콘솔·관리 API·명령줄 도구(CLI:Command-Line Interface)·인프라 코드(IaC:Infrastructure as Code) 도구, 일정·오케스트레이션(Orchestration)·유지보수 기능, 관리 평면이 핵심 신뢰 경계(Trust Boundary)이자 공격 표면인 이유, 보호 원칙 | [05](management-plane-security.md) |
| 위협 (Threats) | 클라우드에서 무엇이 잘못되는가? | 설정 오류(Misconfiguration), 자격 증명(Credential) 탈취, 관리 평면 악용(Management Plane Abuse), 공유 기술 취약점(Vulnerability), 사업자 내부자(Provider Insider), 가시성·통제 부족, 관할 문제 | [06](cloud-threats-risks.md) |
| 설계 (Design) | 처음부터 어떻게 설계하는가? | 공통 고려사항(상호 운용성(Interoperability)·이식성(Portability)·가역성(Reversibility)·서비스 수준(Service Level)·감사 가능성(Auditability) 등), 사업자 종속(Vendor Lock-in), 설계 원칙과 참조 아키텍처(Reference Architecture), 관련 기술의 영향, 클라우드 도입의 비용·편익 판단 | [07](secure-cloud-design.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    W["고객 데이터·신원<br>애플리케이션·구성"]
    S["서비스<br>IaaS · PaaS · SaaS 01·02"]
    M["관리 평면<br>콘솔·관리 API 05"]
    V["가상화 계층<br>하이퍼바이저·격리 04"]
    H["시설·하드웨어<br>지역·가용 영역 03"]
    W --> S
    S --> V
    V --> H
    M --- C(["모든 계층을<br>만들고 바꿈"]) --> S
    M --> V
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class C aux
```

텍스트 설명: 고객의 데이터·신원·애플리케이션·구성은 사업자가 제공하는 서비스 위에 놓이고, 서비스는 가상화 계층과 사업자의 시설·하드웨어 위에서 동작한다(01·03·04). 서비스 범주에 따라 고객이 운영하는 계층과 사업자가 운영하는 계층의 경계가 아래위로 움직인다(02). 관리 평면은 이 계층들을 만들고 바꾸는 통로이므로, 과도한 관리 권한을 얻은 공격자는 데이터 평면(Data Plane)의 네트워크 경계를 거치지 않고 관리 API로 자원과 보안 설정(네트워크 규칙·권한·저장소 정책·로그 설정)을 만들고 바꾸고 지울 수 있다(05). 그래서 관리 평면에는 강한 인증, 최소 권한(Least Privilege), 권한 분리, 변경 감사와 지속적 모니터링(Continuous Monitoring)이 필요하다. 이 그림은 설명을 위한 단순화된 모델이며, 실제 계층 구분과 관리 기능의 범위는 서비스마다 다르다.

### 1.2 책임 경계의 기본 형태

| 계층 | IaaS | PaaS | SaaS |
|------|:---:|:---:|:---:|
| 데이터·신원의 소유와 거버넌스(데이터 분류(Data Classification)·접근 정책·사용자와 계정 관리) | 고객 | 고객 | 고객 |
| 애플리케이션 설정·테넌트 설정 | 고객 | 고객 | 고객 (사업자가 제공한 설정 범위 안에서) |
| 애플리케이션 | 고객 | 고객이 배포한 것은 고객, 사업자가 제공하는 관리형 구성요소는 사업자 | 사업자 |
| 운영체제·런타임·미들웨어 | 고객 | 사업자 | 사업자 |
| 가상화·하드웨어·물리 네트워크·시설 | 사업자 | 사업자 | 사업자 |

- 이 표는 일반적인 퍼블릭 클라우드의 책임 분담을 설명하는 개념 모델이다. 실제 경계는 **개별 서비스의 책임 모델과 계약**, 관리형 기능의 사용 여부, 설정 방식에 따라 정해지며, 같은 범주 안에서도 서비스마다 다르다. 예를 들어 IaaS에서도 관리형 운영체제 패치 같은 기능을 쓰면 일부가 사업자 쪽으로 옮겨 간다.
- 고객은 어느 서비스 범주에서도 자기 데이터와 사용자 신원에 대한 소유와 거버넌스 책임을 유지한다. 다만 인증 기반 시설, 데이터 저장·암호화·백업 같은 개별 보호 활동은 서비스 기능과 계약에 따라 사업자와 나눌 수 있다.
- 사업자가 운영하는 계층이라도 고객은 그 계층이 제대로 운영되는지 **보증 자료로 확인할 책임**을 진다. 운영 책임과 확인 책임은 다르다 → [Personnel & Third-Party Security 5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법)
- 세부 분담과 확인 방법은 02에서 다룬다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 기초와의 관계 |
|-----------|---------------|
| [Identity & Access Management](../iam/README.md) | 05의 관리 평면 접근을 신원·정책·특권 접근(Privileged Access)으로 통제 |
| [Cloud Network Security](../network-security/README.md) | 03의 네트워크 구성요소를 가상 사설 네트워크 구조와 통제로 구체화 |
| [Data Protection](../data-protection/README.md) | 03의 저장 구성요소와 04의 하드웨어 기반 보호를 저장소·키 관리(Key Management)로 구체화 |
| [Cloud Native Security](../cloud-native/README.md) | 04의 격리를 컨테이너·서버리스 수준으로 이어 감 |
| [Cloud Posture & Compliance](../posture-compliance/README.md) | 02의 책임 분담을 보증 자료·감사·계약으로 확인 |
| [Cloud Security Operations](../cloud-security-operations/README.md) | 05의 관리 평면 활동을 감사 로그로 감시, 06의 위협을 탐지·대응 |
| [Cloud Security Assessment](../assessment/README.md) | 06의 위협과 02의 책임 분담을 위험 평가(Risk Assessment)의 입력으로 사용 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Computing Concepts](cloud-computing-concepts.md) | 클라우드의 정의, 필수 특성과 멀티 테넌시 개념, 역할 모델(ISO/IEC의 고객·사업자·파트너와 하위 역할, NIST의 다섯 행위자(Five Actors))과 외부 이해관계자(규제기관), 클라우드 활동과 기능 유형(애플리케이션·플랫폼·인프라), 서비스 범주, 배포 모델, 구성 기술(가상화·저장·네트워크·데이터베이스·오케스트레이션) | 핵심 |
| 02 | [Shared Responsibility Model](shared-responsibility-model.md) | 서비스 범주별 책임 분담과 그 한계, 개별 서비스·계약으로 경계 확인, 고객이 물려받는 통제와 고객이 갖춰야 할 통제, 운영 책임과 확인 책임, 책임 공백이 생기는 지점 | 핵심 |
| 03 | [Cloud Infrastructure Components](cloud-infrastructure-components.md) | 지역·가용 영역, 사업자 시설과 물리 환경, 연산(가상 머신(VM:Virtual Machine)·컨테이너·서버리스)·저장·네트워크 구성요소, 테넌트 분리 설계(계정·가상화·네트워크·데이터 계층), 사업자 데이터센터 설계를 고객이 확인하는 방법 | 핵심 |
| 04 | [Virtualization Security](virtualization-security.md) | 하이퍼바이저 1형·2형과 공격 표면(Attack Surface), 가상 머신 탈출(VM Escape), 가상 CPU·메모리·저장·네트워크의 격리 설정, 게스트 도구, 임시 연산, HSM·TPM과 가상 TPM(vTPM:Virtual Trusted Platform Module)의 책임 경계, 호스트 클러스터의 고가용성(HA:High Availability)·자원 재배치·유지보수 모드(Maintenance Mode), 게스트 운영체제 가용성, 하드웨어 감시 | 핵심 |
| 05 | [Management Plane Security](management-plane-security.md) | 관리 평면의 구성(콘솔·관리 API·명령줄 도구·SDK(Software Development Kit)·인프라 코드 도구), 일정·오케스트레이션·유지보수 기능, 관리 도구의 설치·구성, 관리 평면 위협, 보호 원칙(최고 권한 계정 보호·장기 키 제거·감사 로그·변경 통제(Change Control)) | 핵심 |
| 06 | [Cloud Threats & Risks](cloud-threats-risks.md) | 클라우드 고유 위험(공유 기술, 사업자 내부자, 가시성·통제 부족, 법·관할), 대표 공격 유형(설정 오류 악용, 자격 증명 탈취, 관리 평면·메타데이터 서비스(Metadata Service) 악용, 테넌트 경계 공격(Cross-tenant Attack), 자원 남용(Resource Abuse))과 시나리오, 대응 | 핵심 |
| 07 | [Secure Cloud Design](secure-cloud-design.md) | 공통 고려사항(상호 운용성·이식성·가역성·가용성·복원력(Resilience)·성능·거버넌스·유지보수와 버전 관리·서비스 수준·감사 가능성·규제·외부 위탁(Outsourcing)), 기능적 보안 요구와 사업자 종속, 설계 원칙·참조 아키텍처·사업자 아키텍처 프레임워크, 관련 기술(AI·컨테이너·엣지·기밀 컴퓨팅(Confidential Computing)·양자 컴퓨팅 등)의 영향, 클라우드 도입의 비용·편익 판단 | 핵심 |

- **핵심 과정(01~07)**: 정의와 책임을 먼저 정하고, 구조·가상화·관리 평면을 이해한 뒤, 그 구조에서 생기는 위협과 설계 원칙으로 넘어간다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 책임 분담과 보증 | 02는 책임이 어떻게 나뉘는지와 확인할 대상, [Cloud Posture & Compliance](../posture-compliance/README.md)는 보증 보고서(Assurance Report)·인증의 종류와 읽는 법, [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md)는 공급자 관리 일반 |
| 물리 시설 | [Site & Facility Design](../../security-fundamentals/physical-security/site-facility-design.md)은 시설 설계 일반, 03은 고객이 직접 볼 수 없는 사업자 시설을 어떻게 확인하는가 |
| 가상화와 컨테이너 | 04는 가상 머신과 하이퍼바이저 계층의 격리, [Cloud Native Security](../cloud-native/README.md)는 컨테이너 이미지·런타임·Kubernetes, [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md)는 가상 네트워크와 망 기능 가상화(NFV:Network Functions Virtualization) |
| 관리 평면과 IAM | 05는 관리 평면이 무엇이고 왜 위험한가, [Identity & Access Management](../iam/README.md)는 그 접근을 통제하는 신원·정책·특권 접근 |
| 하드웨어 기반 보호 | 04는 HSM·TPM이 클라우드에서 누구 책임인가, [Key Management](../../security-fundamentals/cryptography/key-management.md)는 키 관리 원리와 HSM 일반, [Data Protection](../data-protection/README.md)는 클라우드 키 관리 서비스(KMS:Key Management Service)와 고객 관리 키(Customer-Managed Key) |
| 위협 | 06은 클라우드 위협의 지도와 대표 시나리오, 각 하위 영역은 해당 위협의 세부 공격과 통제, [Threat Modeling in Practice](../../security-fundamentals/threat-modeling/threat-modeling-in-practice.md)는 위협 모델링 방법 |
| 설계와 업무 연속성 | 07은 클라우드 설계 고려사항과 패턴, [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud)는 지역 배치·백업 분리·전환 시험, [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md)는 가용성 설계 일반 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>개념"] --> B["02<br>공동 책임"]
    A --> C["03<br>인프라"]
    C --> D["04<br>가상화"]
    C --> E["05<br>관리 평면"]
    B --> F["06<br>위협"]
    D --> F
    E --> F
    F --> G["07<br>설계"]
    B --> G
```

텍스트 설명: 01의 정의와 서비스 범주가 02의 책임 분담과 03의 인프라 설명의 바탕이 된다. 03의 구성요소 가운데 다른 고객과 나눠 쓰는 계층은 04에서, 그 모두를 움직이는 관리 기능은 05에서 다룬다. 06은 02의 책임 경계와 04·05의 구조에서 생기는 위협을 모으고, 07은 그 위협과 책임 분담을 설계 고려사항으로 잇는다.

### 권장 학습 우선순위

1. **용어와 범주** — 정의, 역할, 서비스 범주, 배포 모델 (01)
2. **누가 무엇을** — 책임 분담과 확인 방법 (02)
3. **무엇 위에서** — 인프라, 가상화, 관리 평면 (03, 04, 05)
4. **무엇이 잘못되는가** — 클라우드 위협 (06)
5. **어떻게 설계하는가** — 설계 고려사항과 패턴 (07)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 정의 | 지침 | *NIST SP 800-145* — 클라우드 컴퓨팅의 정의(The NIST Definition of Cloud Computing). 필수 특성 5개, 서비스 모델 3개, 배포 모델 4개 | [01](cloud-computing-concepts.md) |
| 용어·개념·참조 아키텍처 | 국제표준 | *ISO/IEC 22123* 시리즈 — Part 1 용어, Part 2 개념과 개념 사이의 관계, Part 3 참조 아키텍처(역할·하위 역할·활동·기능 구성요소). Part 1이 *ISO/IEC 17788*을, Part 3이 *ISO/IEC 17789*를 대체했다 | [01](cloud-computing-concepts.md), [03](cloud-infrastructure-components.md) |
| 참조 아키텍처 | 지침 | *NIST SP 500-292* — NIST 클라우드 컴퓨팅 참조 아키텍처(NIST Cloud Computing Reference Architecture). 행위자(소비자·제공자·감사자·중개자·전송 사업자)와 그 활동 | [01](cloud-computing-concepts.md), [02](shared-responsibility-model.md) |
| 클라우드 보안 지침 | 지침 | *NIST SP 800-144* — 퍼블릭 클라우드의 보안·개인정보 지침(Guidelines on Security and Privacy in Public Cloud Computing), *NIST SP 800-210* — 클라우드 시스템의 접근 통제(Access Control) 일반 지침(General Access Control Guidance for Cloud Systems) | [02](shared-responsibility-model.md), [06](cloud-threats-risks.md) |
| 가상화 | 지침 | *NIST SP 800-125* — 전가상화 기술의 보안(Guide to Security for Full Virtualization Technologies), *NIST SP 800-125A Rev. 1* — 서버 하이퍼바이저 플랫폼의 보안 권고(Security Recommendations for Server-based Hypervisor Platforms), *NIST SP 800-125B* — 가상 머신 보호를 위한 가상 네트워크 구성(Secure Virtual Network Configuration for Virtual Machine (VM) Protection) | [04](virtualization-security.md) |
| 클라우드 보안 통제(Security Control) | 국제표준 | *ISO/IEC 27017* — 클라우드 서비스의 정보보안 통제 지침(고객과 사업자 양쪽의 통제와 구현 지침) | [02](shared-responsibility-model.md), [05](management-plane-security.md) |
| 상호 운용성·이식성 | 국제표준 | *ISO/IEC 19941-1* — 클라우드 컴퓨팅의 상호 운용성과 이식성의 개요·용어·개념(유형과 서로의 관계) | [07](secure-cloud-design.md) |
| 서비스 수준 계약 | 국제표준 | *ISO/IEC 19086* 시리즈 — 클라우드 서비스 수준 계약(SLA:Service Level Agreement)의 개요와 개념(Part 1), 측정 지표 모델(Part 2), 핵심 적합성 요구사항(Part 3), 보안과 개인정보 보호 구성요소(Part 4). 모든 서비스에 하나의 SLA 구조나 공통 서비스 수준 목표(SLO:Service Level Objective)를 강제하지 않고, 서비스 특성에 맞게 SLA를 구성할 공통 기반을 준다 | [07](secure-cloud-design.md) |
| 업계 지침 | 업계 지침 | CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* — 클라우드 보안의 주제별 지침, CSA Top Threats — 클라우드의 주요 위협·취약점·위험을 분석하는 연구 보고서 시리즈(판마다 다루는 위협과 순서가 달라 인용 시 판을 밝힌다), CSA Enterprise Architecture — 안전한 클라우드 설계를 위한 엔터프라이즈 아키텍처 프레임워크(비즈니스·보안·기술 영역의 도메인과 구성요소) | [02](shared-responsibility-model.md), [06](cloud-threats-risks.md), [07](secure-cloud-design.md) |
| 통제 기준 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1 — 클라우드 통제 목록, 다른 프레임워크와의 매핑, 통제별 사업자·고객 구현 책임 안내(공동 책임은 각자 독립적으로 하는 형태와 한쪽 기능에 의존하는 형태로 나뉜다), CAIQ(Consensus Assessments Initiative Questionnaire) — CCM 통제의 이행 여부를 묻는 예·아니오 형식의 평가 질문서(Assessment Questionnaire) | [02](shared-responsibility-model.md) |

- 성격 열의 구분: **지침**은 정부 기관의 권고, **국제표준**은 ISO/IEC 표준, **업계 지침**은 업계 단체의 권고다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- *NIST SP 800-145*의 정의는 필수 특성 5개, 서비스 모델 3개, 배포 모델 4개를 둔다. 멀티 클라우드는 이 배포 모델에 들어가지 않는 업계의 아키텍처·운영 용어다. 멀티 테넌시는 ISO/IEC 클라우드 표준이 다루는 주요 개념(여러 테넌트가 공유 자원을 쓰면서 테넌트별 데이터·처리·관리를 논리적으로 분리)이지만, 모든 서비스가 같은 방식으로 구현한다는 뜻은 아니다. 그 밖의 서비스 범주(예: 데이터베이스·보안 서비스를 별도 범주로 부르는 방식)는 이 정의 밖의 업계 용어이거나 다른 표준의 분류이므로, 문서에서는 어느 기준의 분류인지 밝힌다.
- ISO/IEC 표준은 유료이므로 원문을 옮기지 않고 명칭·역할·공개 요약만 둔다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에도 정리되어 있다.
- ISO/IEC의 역할 모델(고객·사업자·파트너와 하위 역할)과 *NIST SP 500-292*의 행위자 모델(소비자·제공자·감사자·중개자·전송 사업자)은 서로 다른 참조 모델이다. 고객·제공자는 대응하지만, ISO/IEC의 파트너는 감사자·중개자보다 넓고 전송 사업자는 ISO/IEC의 주요 역할이 아니다. 두 모델을 같은 분류처럼 섞지 않는다.

---

## 4. 범위 경계

- **클라우드 신원·정책·특권 접근의 세부 설정** → [Identity & Access Management](../iam/README.md)
- **가상 사설 네트워크·보안 그룹(Security Group)·사설 연결의 설계** → [Cloud Network Security](../network-security/README.md)
- **저장소 보호, 클라우드 키 관리 서비스, 비밀·인증서 관리** → [Data Protection](../data-protection/README.md)
- **컨테이너·Kubernetes·서버리스 워크로드 보안** → [Cloud Native Security](../cloud-native/README.md)
- **보증 보고서·인증, 감사, 법·개인정보, 계약** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **로그·탐지·사고 대응(Incident Response)·포렌식** → [Cloud Security Operations](../cloud-security-operations/README.md)
- **위험 평가 절차와 점검 체크리스트** → [Cloud Security Assessment](../assessment/README.md)
- **시설 설계·출입 통제·전원·화재 일반** → [Physical Security](../../security-fundamentals/physical-security/README.md)
- **업무 영향 분석(BIA:Business Impact Analysis)·복구 전략(Recovery Strategy)·연속성 계획(Continuity Plan) 일반** → [Business Continuity](../../security-fundamentals/business-continuity/README.md)
- **망 기능 가상화와 5G 코어의 클라우드 네이티브 위협** → [5G Security](../../5g-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 클라우드 기초 개념 |
|------|----------------------------|
| 5G | 통신 사업자의 가상화 인프라와 클라우드 네이티브 망 기능에도 책임 분담(장비·플랫폼·망 기능 공급자와 사업자), 하이퍼바이저·컨테이너 격리, 관리 평면 보호가 그대로 적용된다 → [5G Security](../../5g-security/README.md) |
| AI | 모델 학습·서빙을 관리형 서비스(Managed Service)로 쓰면 모델·데이터·프롬프트 기록의 책임 경계를 서비스마다 다시 확인한다. 연산 자원의 공유와 격리도 04의 문제다 → [AI Security](../../ai-security/README.md) |
| Web·API | SaaS로 제공하는 웹 서비스는 사업자 쪽에서 보면 고객 테넌트 사이의 분리가 핵심 통제다 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
