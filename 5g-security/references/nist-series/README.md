# US 보안 가이드라인 (NIST & CISA/NSA)

미국 정부기관의 5G 보안 자료의 정의다. 위협 문서의 "관련 표준·자료"와 카탈로그의 "주요 자료" 열은 아래 약칭을 쓴다.

- **NIST CSWP 36 시리즈**: NIST(National Institute of Standards and Technology)의 5G 사이버보안·프라이버시 백서(Applying 5G Cybersecurity and Privacy Capabilities) — 기술·구현 관점
- **CISA·NSA 5G 자료**: 미국 사이버보안·인프라보안국(CISA)과 국가안보국(NSA) 등이 단독 또는 공동으로 낸 5G 자료 — 위협·운영 위험 관점. 권고·모범 사례이며 의무 규정이 아니다

---

## NIST CSWP 36 시리즈

*Applying 5G Cybersecurity and Privacy Capabilities*라는 이름의 백서 시리즈다.

| 약칭 | 문서 제목 |
|------|-----------|
| NIST CSWP 36 | *Introduction to the White Paper Series* — 시리즈 전체 개요 |
| NIST CSWP 36A | *Protecting Subscriber Identifiers with Subscription Concealed Identifier (SUCI)* |
| NIST CSWP 36B | *Using Hardware-Enabled Security to Ensure 5G System Platform Integrity* |
| NIST CSWP 36C | *Reallocation of Temporary Identities* |
| NIST CSWP 36D | *No SUPI-Based Paging* |
| NIST CSWP 36E | *5G Network Security Design Principles* |
| NIST CSWP 36F | *Initial NAS Message Security* (Initial Public Draft, 초안) |

### 특징
- **36A**: SUCI로 SUPI를 보호해 식별자 노출과 추적을 줄이는 방법.
- **36B**: 하드웨어 기반 보안 기능(신뢰 루트(Root of Trust), 원격 증명 등)(Remote Attestation)으로 플랫폼 무결성을 확인하는 방법.
- **36C**: 임시 식별자(GUTI 등)를 재할당해 위치·신원(Identity) 추적을 줄이는 방법.
- **36D**: 페이징 과정에서 SUPI가 노출되지 않도록 하는 설계.
- **36E**: 5G 네트워크(코어·인프라) 보안 설계 원칙.
- **36F**: 초기 NAS 메시지(Initial NAS Message)의 민감 정보 보호와 실제 망에서 이를 확인하는 방법(초안).
- NIST CSWP는 3GPP가 정의한 기능을 실제 환경에 적용·확인하는 방법을 설명하는 백서이며, 기능을 표준화하는 문서가 아니다.

> 36A·36C·36D는 프라이버시 주제(SUCI, 임시 식별자, SUPI 없는 페이징(No SUPI-based Paging))를 다룬다.

---

## CISA·NSA 5G 자료

| 약칭 | 다루는 문제 |
|------|-------------|
| CISA·NSA 5G 자료 | 5G 인프라 위협 벡터(Threat Vector), 네트워크 슬라이싱, 클라우드 인프라 보안 |

### 포함 자료 (CISA 5G 자료 라이브러리)
- *Potential Threat Vectors to 5G Infrastructure* — 5G 인프라 영역별 위협 벡터(NSA·CISA·ODNI 공동 분석 자료)
- *5G Network Slicing: Security Considerations for Design, Deployment, and Maintenance* — 슬라이싱 설계·배포·유지의 보안 고려사항(NSA·CISA의 ESF 가이드). 슬라이싱의 잠재 위협을 다룬 별도 문서(*Potential Threats to 5G Network Slicing*)와 구분한다
- *Security Guidance for 5G Cloud Infrastructures* 시리즈
  - Part I — Prevent and Detect Lateral Movement
  - Part II — Securely Isolate Network Resources
  - Part III — Data Protection
  - Part IV — Ensure Integrity of Cloud Infrastructure

---

## 공식 접근 경로

문서의 정적 URL은 바뀔 수 있으므로 공식 검색·라이브러리로 접근한다.

- NIST CSRC 발행물: [https://csrc.nist.gov/publications](https://csrc.nist.gov/publications) — 검색어 `CSWP 36` 또는 `Applying 5G Cybersecurity`
- CISA 5G 자료 라이브러리: [https://www.cisa.gov/5g-library](https://www.cisa.gov/5g-library)

---

## 출처 표기

- 원문을 복사하지 않고 핵심을 한국어로 재구성하며 출처를 밝힌다.
- 예: NIST, *CSWP 36A*(SUCI 관련 백서), CISA·NSA, *5G Network Slicing: Security Considerations for Design, Deployment, and Maintenance*.
