# EU 보안 프레임워크 (ENISA)

유럽연합 사이버보안청(ENISA, European Union Agency for Cybersecurity)의 5G 보안 자료의 정의다. 위협 문서의 "관련 표준·자료"와 카탈로그의 "주요 자료" 열은 아래 약칭을 쓴다.

> ENISA 자료는 표준이 아니라 위협 분석과 통제 권고 자료다. 어떤 통제가 3GPP에서 규범적으로 요구되는지는 해당 TS로 따로 확인한다. ENISA는 위협 전체 지형을 조망하는 관점이 강하다. 3GPP, ETSI, ISO, NIST, GSMA 등의 자료를 종합한다. ENISA 자료는 3차 등급이므로 규격 사실은 3GPP 같은 상위 등급으로 확인한다.

---

## 자료 약칭

| 약칭 | 자료 | 다루는 문제 |
|------|------|-------------|
| ENISA 위협 지형 | *ENISA Threat Landscape for 5G Networks* | 5G 자산·위협·취약점(Vulnerability)·공격 가능성·보안 통제(Security Control)를 종합한 기본 위협 지형 자료 |
| ENISA 통제 매트릭스 | *5G Security Controls Matrix* | 위협에 대응하는 상세 보안 통제를 정리한 매트릭스 |
| ENISA 5G 규격 보안 | *Security in 5G Specifications – Controls in 3GPP* | 3GPP 보안 규격에 정의된 통제의 성격과 적용을 분석한 보고서(3GPP 규격 자체가 아님) |
| ENISA NFV 보안 | *NFV Security in 5G – Challenges and Best Practices* | 5G NFV의 보안 과제, 공격 시나리오, 보안 통제와 모범 사례 |

---

## 각 자료 설명

### ENISA 위협 지형
5G 아키텍처를 기준으로 단말, RAN, 코어, 슬라이싱, 가상화·NFV, 엣지 컴퓨팅, 관리·오케스트레이션, 공급망(Supply Chain), 프라이버시, 서비스 거부(DoS:Denial of Service) 같은 영역의 위협을 다룬다. 자산에서 취약점, 위협, 위협 행위자(Threat Actor), 영향, 보안 통제로 이어지는 구조로 정리한다.
→ "5G에 어떤 위협이 존재하는가"를 파악할 때 먼저 본다.

### ENISA 통제 매트릭스
"이런 위협이 있다"에서 끝나지 않고 위협에서 보안 통제로 이어지도록 정리한 자료다. 스프레드시트 형태이며 보안 평가에 활용한다.
→ 위협에 대응하는 통제를 대조할 때 쓴다.

### ENISA NFV 보안
5G 망 기능(NF:Network Function) 가상화(NFV)의 위협·취약점·공격 시나리오와 이에 대응하는 보안 통제·모범 사례를 정리한 ENISA 보고서다.
→ NFV·클라우드·공급망 이슈에 쓴다. 학술 논문이 아니라 ENISA의 기술 보고서다.

### ENISA 5G 규격 보안
3GPP 보안 규격(*3GPP TS 33.501* 등)이 정의한 보안 기능과 통제를 이해하기 위한 해설 자료다.
→ 표준의 보안 메커니즘을 해설할 때 쓰되, 규격 사실은 3GPP 원문으로 확인한다.

---

## 공식 접근 경로

- ENISA 발행물 포털: [https://www.enisa.europa.eu/publications](https://www.enisa.europa.eu/publications) — 검색어 `5G Threat Landscape`, `5G Security Controls Matrix`, `Security in 5G Specifications`, `NFV Security in 5G`

---

## 출처 표기

ENISA 자료는 공개되어 있고 재사용이 원칙적으로 허용되지만 조건이 있다.

1. 출처를 명확히 표시한다.
2. ENISA 원문과 작성자 해설을 구분한다. 작성자 분석을 ENISA의 입장처럼 쓰지 않는다.
3. ENISA 로고는 쓰지 않고 텍스트 출처 표기만 쓴다.
4. ENISA 문서 안의 제3자 자료(사진·그림 등)는 별도 저작권이므로 복사하지 않고 직접 새로 그린다.
5. 자료마다 이용 조건이 다를 수 있으므로 해당 문서의 명시를 확인한다.
