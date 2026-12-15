# 07. Network Slicing (네트워크 슬라이싱)

> 약어: DoS=Denial of Service, API=Application Programming Interface, NSSAI=Network Slice Selection Assistance Information, 3GPP=3rd Generation Partnership Project, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안국

하나의 물리망 위에 논리적으로 나눈 슬라이스 사이의 격리와 슬라이스 관리의 위협을 다룬다. 슬라이스 사이·안에서의 격리 실패, 자원 고갈(Resource Exhaustion), 수명주기(Lifecycle)·프로비저닝 공격, 관리 API와 설정 변조(Configuration Tampering)가 중심이다. 슬라이스 격리의 수준은 구현과 사업자 정책에 따라 다르다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 10건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 07-01 | Inter-Slice Attack | 한 slice에서 다른 slice로 공격 확산 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) · 논문 P5 · 논문 P6 | [보기](07-03-Slice_Isolation_Failure.md) |
| 07-02 | Intra-Slice Attack | 동일 slice 내부의 자원/서비스 공격 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P5 · 논문 P6 | [보기](07-03-Slice_Isolation_Failure.md) |
| 07-03 | Slice Isolation Failure | slice 간 논리적 격리가 깨지는 문제 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) · 논문 P5 · 논문 P6 | [보기](07-03-Slice_Isolation_Failure.md) |
| 07-04 | Cross-Slice DoS | 한 slice의 공격이 다른 slice 자원까지 고갈 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P5 · 논문 P6 | [보기](07-04-Cross-Slice_DoS.md) |
| 07-05 | Slice Configuration Tampering | slice 설정을 불법 변경 | *TS 28.530* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P5 | [보기](07-05-Slice_Configuration_Tampering.md) |
| 07-06 | Slice Lifecycle Attack | 생성·변경·삭제 lifecycle 공격 | *TS 28.530*, *TS 28.531* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P5 · 논문 P6 | [보기](07-05-Slice_Configuration_Tampering.md) |
| 07-07 | Slice Provisioning Attack | slice provisioning 과정 공격 | *TS 28.531* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P5 | [보기](07-05-Slice_Configuration_Tampering.md) |
| 07-08 | Slice Tenant Isolation Failure | 서로 다른 tenant 간 데이터/자원 격리 실패 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P5 · 논문 P6 | [보기](07-03-Slice_Isolation_Failure.md) |
| 07-09 | Slice Resource Starvation | 특정 slice가 공유 자원을 과도하게 점유 | *TS 23.501* | CISA·NSA 5G 자료 · ENISA 위협 지형 · 논문 P5 · 논문 P6 | [보기](07-04-Cross-Slice_DoS.md) |
| 07-10 | Slice Management API Attack | slice 관리 API를 공격 | *TS 28.530 series* | CISA·NSA 5G 자료 · ENISA 통제 매트릭스 · 논문 P5 · 논문 P6 | [보기](07-05-Slice_Configuration_Tampering.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
