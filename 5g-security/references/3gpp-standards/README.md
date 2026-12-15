# 3GPP / O-RAN 표준

5G Security 문서가 인용하는 3GPP 규격(TS:Technical Specification, TR:Technical Report)과 O-RAN Alliance 규격의 정의다. 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)*이다.

> TS = 규범적 규격(정식 표준), TR = 연구 보고서(스터디). TR은 연구·분석 문서이므로 그 자체를 구현 의무로 인용하지 않고, TR의 후보 방안(Candidate Solution)을 표준 기능처럼 쓰지 않는다. TS를 인용할 때는 요구 수준(`shall`·`should`·`may`)을 구분한다. 번호는 시리즈별로 나뉜다.

---

## 보안 (33 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 33.501* | 5G 시스템 보안 아키텍처와 절차(핵심 보안 규격) | 인증, NAS·AS 보안, 키 계층(Key Hierarchy), SUCI, SBA 보안, 슬라이스 접근·관리 보안 |
| *3GPP TR 33.809* | 가짜 기지국(False Base Station) 대응 보안 개선 연구(연구 보고서이며 의무 규격이 아님) | 가짜 기지국, Rogue gNB, 식별자 수집(Identifier Catching) |
| *3GPP TS 33.536* | V2X 서비스 보안(Security Aspects of 3GPP Support for Advanced V2X Services) | V2X 메시지 위조·재전송·Sybil |
| *3GPP TS 33.117* | 일반 보안 보증 요구사항 카탈로그(시험 항목 포함) | 제품 보안 보증(Network Product Security Assurance), 공급망(Supply Chain) |
| *3GPP TS 33.527* | 가상화 네트워크 제품의 보안 보증(SCAS) | 가상화 제품, 공급망 |
| *3GPP TS 33.210* | 망 도메인 보안(IP 계층) | 구간 보호, 보안 게이트웨이(Security Gateway) |
| *3GPP TS 33.310* | 망 도메인 인증 프레임워크(인증서 프로파일) | 망 기능(NF:Network Function) 인증서 |

## 시스템 아키텍처 (23 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 23.501* | 5G 시스템 아키텍처(Stage 2) | 코어, 슬라이싱 |
| *3GPP TS 23.502* | 5G 시스템 절차(Stage 2) | 등록·세션 절차 |
| *3GPP TS 23.287* | V2X 서비스 지원을 위한 5G 시스템 아키텍처 개선(보안은 *3GPP TS 33.536*과 함께 본다) | V2X |

## NAS 프로토콜 (24 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 24.501* | 5G 시스템 NAS 프로토콜(5GS:Non-Access-Stratum (NAS) Protocol for 5G System) | NAS 메시지, 등록·서비스 요청(Service Request) |

## NR 무선과 NG-RAN (38 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 38.211* | NR 물리 채널과 변조(NR; Physical Channels and Modulation) | 재밍, 동기 신호(Synchronization Signal) |
| *3GPP TS 38.212* | NR 다중화와 채널 코딩(NR; Multiplexing and Channel Coding) | 물리 계층 |
| *3GPP TS 38.213* | NR 물리 계층 제어 절차 | PDCCH, 타이밍 |
| *3GPP TS 38.300* | NR·NG-RAN 전체 설명(Stage 2) | 무선 자원 |
| *3GPP TS 38.304* | 유휴·비활성 상태 단말의 절차(셀 선택(Cell Selection), 페이징 수신) | 페이징 |
| *3GPP TS 38.321* | NR MAC 프로토콜 | RACH |
| *3GPP TS 38.331* | NR RRC 프로토콜 | RRC 절차 |
| *3GPP TS 38.401* | NG-RAN 아키텍처(NG-RAN; Architecture Description) | 기지국 구조 |
| *3GPP TS 38.413* | NGAP | 기지국–AMF 시그널링 |
| *3GPP TS 38.423* | XnAP | 기지국 사이 시그널링 |
| *3GPP TS 38.463* | E1AP | CU-CP–CU-UP |
| *3GPP TS 38.473* | F1AP | CU–DU 제어 |
| *3GPP TS 38.425* | NR 사용자 평면(User Plane) 프로토콜(F1-U 등에서 사용) | CU–DU 사용자 평면 |
| *3GPP TS 38.474* | F1 데이터 전송(NG-RAN; F1 Data Transport) | CU–DU 사용자 평면 전송 |

## 코어와 서비스 기반 인터페이스 (29 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 29.244* | PFCP(SMF–UPF 제어) | PFCP |
| *3GPP TS 29.281* | GTP-U(사용자 평면 터널링) | GTP-U |
| *3GPP TS 29.500* | 서비스 기반 아키텍처의 기술적 구현(공통 구조) | SBA API, HTTP/2 |
| *3GPP TS 29.501* | 서비스 정의 원칙과 지침(Principles and Guidelines for Services Definition) | API 규약 |
| *3GPP TS 29.503* | UDM 서비스 | UDM |
| *3GPP TS 29.504* | UDR 서비스 | UDR |
| *3GPP TS 29.507* | 접속·이동성 정책 제어 서비스(AM Policy Control) | PCF |
| *3GPP TS 29.512* | 세션 관리(Session Management) 정책 제어 서비스(SM Policy Control) | PCF |
| *3GPP TS 29.509* | AUSF 인증 서비스 | AUSF |
| *3GPP TS 29.518* | AMF 서비스(망 기능 사이 단말 컨텍스트 이전(UE Context Transfer) 포함) | AMF |
| *3GPP TS 29.510* | NRF 서비스: 등록·탐색(NF Registration·Discovery)·접근 토큰(Access Token) 발급 | NRF, 토큰 |

## 관리 (28 시리즈)

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| *3GPP TS 28.500* 시리즈 | 가상화 네트워크 기능을 포함하는 이동통신망의 관리 개념·아키텍처·요구사항(가상화 기반의 보안 통제(Security Control)를 직접 규정하는 규격은 아님) | 가상화 망 관리 |
| *3GPP TS 28.530* | 관리·오케스트레이션의 개념, 사용 사례, 요구사항(슬라이싱 관리 포함, 슬라이싱 전용 규격은 아님) | 슬라이스 관리 |
| *3GPP TS 28.531* | 관리·오케스트레이션의 프로비저닝(슬라이스 프로비저닝 포함) | 슬라이스 생성·변경 |

## O-RAN Alliance 규격

O-RAN은 3GPP와 별도로 O-RAN Alliance가 규격화한다. 보안 요구와 위협 분석은 O-RAN 보안 워킹그룹(Security Work Group)이 다룬다.

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| O-RAN WG11 | 보안(요구사항, 위협 분석, 시험) | RIC, xApp, E2·A1·O1·O2, 개방 프런트홀(Open Fronthaul) |
| O-RAN WG2 | Non-RT RIC와 A1 인터페이스(R1 인터페이스, rApp 관련 기능 포함) | A1, rApp |
| O-RAN WG3 | Near-RT RIC와 E2 인터페이스(xApp 플랫폼 API 포함) | E2, xApp |

- 각 워킹그룹이 기술 영역을 정의하고, 보안 요구는 WG11과 조정된다.

## 그 밖의 표준

| 규격 | 내용 | 주로 쓰이는 곳 |
|------|------|----------------|
| ETSI NFV 보안 규격 시리즈 | 가상화 인프라·관리 보안 요구와 지침 | 가상화·컨테이너 |
| GSMA NESAS | 망 장비 개발 절차 감사와 제품 평가(Product Evaluation) 체계(제조사·제품 인증 제도가 아님) | 제품 보안 보증 |
| IETF *RFC 6749*, *RFC 7519*, *RFC 7515*, *RFC 7516* | OAuth 2.0, JSON Web Token, JSON Web Signature, JSON Web Encryption | 접근 토큰 |

---

## 공식 접근 경로

- 3GPP 규격 검색: [https://www.3gpp.org/specifications-technologies/specifications-search](https://www.3gpp.org/specifications-technologies/specifications-search)
- 3GPP 규격 저장소: [https://www.3gpp.org/ftp/Specs/archive/](https://www.3gpp.org/ftp/Specs/archive/) — 33 시리즈 폴더에서 보안 규격을 찾는다.
- O-RAN Alliance 규격: O-RAN Alliance 공식 사이트의 Specifications.
- 판(Release)은 규격마다 다르므로 인용할 때 기준판을 함께 확인한다.
