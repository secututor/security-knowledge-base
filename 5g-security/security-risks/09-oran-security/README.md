# 09. O-RAN (개방형 RAN)

> 약어: O-RAN=Open RAN, RIC=RAN Intelligent Controller, Near-RT RIC=Near-Real-Time RIC, E2=Near-RT RIC와 RAN 노드 사이 인터페이스, A1=Non-RT RIC와 Near-RT RIC 사이 인터페이스, AI=Artificial Intelligence, ML=Machine Learning, WG=Working Group, 3GPP=3rd Generation Partnership Project

개방형 RAN(Open RAN)이 도입하는 새 구성요소의 위협을 다룬다. 준실시간 RIC(Near-RT RIC:Near-Real-Time RAN Intelligent Controller)와 그 위에서 동작하는 제3자 xApp, RIC와 RAN 노드·상위 제어기 사이 인터페이스(E2, A1), 제어에 쓰이는 AI·ML 모델의 오염이 중심이다. 통신망 AI의 모델 보안은 Telecom AI Security와 함께 본다.

> **구분 주의**: 이 카테고리는 위협의 시나리오·영향·대응을 다룬다. 보호 메커니즘의 원리는 [5G Security Fundamentals](../../fundamentals/README.md)([Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) 문서)에 있다.

---

## 1. 이슈 카탈로그

이 카테고리의 이슈 5건이다. 각 행은 이슈의 한 줄 설명, 관련 규격, 주요 자료를 보여 주고, 상세 문서가 있으면 연결한다. 자료 약칭은 [Security Risks 3. 기준 자료](../README.md#3-기준-자료)에 있다.

| 번호 | 이슈 | 설명 | 3GPP·O-RAN 규격 | 주요 자료 | 상세 문서 |
|:---:|------|------|-----------------|-----------|:---:|
| 09-01 | Near-RT RIC Compromise | Near-RT RIC을 장악해 RAN 제어에 개입 | *TS 38.401* + O-RAN WG11 | NIST CSWP 36E · ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) · 논문 P8 | [보기](09-01-Near-RT_RIC_Compromise.md) |
| 09-02 | Malicious xApp | 악성 xApp을 RIC에 설치 | O-RAN WG2/WG11 | NIST CSWP 36E · ENISA 위협 지형 · 논문 P8 | [보기](09-01-Near-RT_RIC_Compromise.md) |
| 09-03 | E2 Interface Attack | RIC과 E2 Node 사이의 공격 | *TS 38.401* + O-RAN E2/WG11 | NIST CSWP 36E · ENISA 위협 지형 · 논문 P8 | [보기](09-03-E2_Interface_Attack.md) |
| 09-04 | A1 Interface Attack | Non-RT RIC과 Near-RT RIC 사이 공격 | O-RAN A1/WG11 | NIST CSWP 36E · ENISA 위협 지형 · 논문 P8 | [보기](09-03-E2_Interface_Attack.md) |
| 09-05 | AI/ML Model Poisoning | RAN 최적화에 사용되는 ML 모델을 오염 | O-RAN WG11 | NIST CSWP 36E · ENISA 위협 지형 · 논문 P8 | [보기](09-05-AI_ML_Model_Poisoning.md) |

- 모든 이슈가 상세 문서와 연결되어 있다. 원인·대응이 같은 이슈는 한 문서에서 함께 다루며, 그 이슈의 행은 해당 문서로 연결된다.
- 상세 문서는 위협 템플릿(개요 → 공격 대상 → 취약점(Vulnerability) → 공격 시나리오 → 영향 → 대응 방안 → 관련 표준·자료)을 따른다.

## 2. 연결

- 상위: [Security Risks](../README.md), [5G Security](../../README.md)
- 표준·자료 정의: [References](../../references/README.md)
