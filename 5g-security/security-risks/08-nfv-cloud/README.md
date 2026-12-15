# 08. NFV & Cloud (가상화·클라우드 기반)

> 약어: NFV=Network Functions Virtualization, VNF=Virtualized Network Function, VM=Virtual Machine, 3GPP=3rd Generation Partnership Project, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안국, CNF=Cloud-native Network Function, MANO=Management and Orchestration, MEC=Multi-access Edge Computing

5G 망 기능(NF:Network Function)이 실행되는 가상화·컨테이너·오케스트레이션 기반의 위협을 다룬다. 가상 머신·컨테이너 탈출(Container Escape), 이미지 변조(Image tampering), 다중 임차인 격리와 내부 이동(Lateral Movement), 오케스트레이터·설정·플랫폼 무결성(Integrity)이 중심이다. 일반적인 가상화·클라우드 보안은 Cloud Security에서 다루고, 이 카테고리는 5G 망 기능이 얹히는 경우의 영향을 다룬다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 08-01 | VM Escape | VNF VM에서 host 환경으로 탈출 | *TS 28.500 series* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) · ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | [보기](08-01-VM_Escape.md) |
| 08-02 | Container Escape | CNF container에서 host로 탈출 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-01-VM_Escape.md) |
| 08-03 | Hypervisor Attack | virtualization layer를 공격 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-01-VM_Escape.md) |
| 08-04 | Container Image Tampering | 악성 container image를 배포 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-04-Container_Image_Tampering.md) |
| 08-05 | VNF Image Tampering | VNF image 변조 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-04-Container_Image_Tampering.md) |
| 08-06 | Multi-Tenant Isolation Failure | 서로 다른 고객의 자원 격리 실패 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-06-Multi-Tenant_Isolation_Failure.md) |
| 08-07 | Cloud Lateral Movement | 하나의 cloud 자원 장악 후 다른 NF로 이동 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-06-Multi-Tenant_Isolation_Failure.md) |
| 08-08 | Orchestrator Compromise | MANO/orchestrator 장악 | *TS 28.500* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-08-Orchestrator_Compromise.md) |
| 08-09 | Cloud Configuration Tampering | cloud configuration 변경 | *TS 28.500* | NIST CSWP 36E · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-08-Orchestrator_Compromise.md) |
| 08-10 | Hardware/Platform Integrity Failure | 서버 플랫폼 자체의 무결성을 신뢰할 수 없는 문제 | *TS 33.501* | NIST CSWP 36B · ENISA 통제 매트릭스 · ENISA NFV 보안 | [보기](08-10-Hardware_Platform_Integrity_Failure.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
