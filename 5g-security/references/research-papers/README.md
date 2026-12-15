# 참조 논문 (Research Papers)

5G Security 문서가 인용하는 학술 논문의 정의다. 위협 문서의 "관련 표준·자료"와 카탈로그의 "주요 자료" 열은 논문 코드를 쓴다. P7은 학술 논문이 아니라 ENISA 보고서로 확인되어 "ENISA NFV 보안"으로 옮겼고, 번호는 비워 둔다(재사용하지 않는다). 논문은 조사(survey) 성격이라 표준의 사실을 대체하지 않으며, 규격 사실은 3GPP 같은 상위 등급 자료로 확인한다.

---

## 논문 코드 정의

| 코드 | 논문 | 주요 대상 영역 |
|------|------|----------------|
| **P1** | *A survey of existing attacks on 5G SA* | UE·RAN·코어 |
| **P2** | *Towards secure 5G networks: A Survey* | 5G 전체 |
| **P3** | *On Threats to the 5G Service Based Architecture* | SBA |
| **P4** | *5G core network control plane: Network security challenges and solution requirements* | 5G 코어 |
| **P5** | *Security Threats, Requirements and Recommendations on Creating 5G Network Slicing System: A Survey* | 네트워크 슬라이싱 |
| **P6** | *A Survey on Network Slicing Security: Attacks, Challenges, Solutions and Research Directions* | 네트워크 슬라이싱 |
| **P8** | *A Brief Survey of Open Radio Access Network (O-RAN) Security* | O-RAN |
| **P9** | *Security of 5G-V2X: Technologies, Standardization and Research Directions* | V2X |

---

## 쓰임

- **P1**: UE·RAN·코어 공격을 조사한 논문으로, 대부분의 UE·RAN·코어 이슈에서 기본 논문으로 인용한다.
- **P2**: 5G 전체를 다루는 조사로, 영역을 가로지르는 이슈에 쓴다.
- **P3·P4**: SBA(로밍 N32 포함)와 5G 코어 제어 평면의 위협(망 기능 위장(NF Impersonation), NRF, API 등)에 쓴다.
- **P5·P6**: 슬라이싱 격리와 수명주기 위협에 쓴다. P6은 신뢰·프라이버시도 다룬다.
- **P8**: O-RAN(RIC, xApp, E2·A1, 클라우드, AI/ML) 이슈에 쓴다.
- **P9**: V2X(메시지 위조(Message Forgery), Sybil, 재전송(Replay)) 이슈에 쓴다.

---

## 접근 경로

- 논문은 저자의 분석·제안·실험 결과이며 표준 요구사항이 아니다.

- 논문 제목으로 학술 검색 서비스에서 검색한다. 게재지·저자·DOI는 원문 페이지에서 확인한다.
- 논문의 주장은 "해당 논문이 정리한 내용"으로 인용하고, 3GPP 규격의 요구와 구분해 쓴다.
