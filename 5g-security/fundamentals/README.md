# 5G Security Fundamentals (5G 보안 기초)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, GSMA=GSM Association, NESAS=Network Equipment Security Assurance Scheme, SCAS=Security Assurance Specification, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소, CISA=미국 사이버보안·인프라보안국

5G 보안 설계의 **기준 개념**을 다루는 하위 영역이다. 위협 문서([Security Risks](../security-risks/README.md))는 "무엇이 어떻게 공격받는가"를 설명하는데, 그 설명은 "원래 무엇이 어떻게 보호되도록 설계됐는가"를 알아야 읽힌다. 이 하위 영역은 그 설계를 보안 아키텍처, 가입자 식별자 보호(Subscription Identifier Privacy), 인증과 키, NAS(Non-Access Stratum)·접속 계층 보호, 서비스 기반 아키텍처(Service-Based Architecture), 슬라이싱·가상화·O-RAN(Open RAN) 순으로 정리한다.
중심 질문은 **5G는 무엇을 누구로부터 어떤 메커니즘으로 보호하는가, 그 메커니즘은 어떤 전제 위에서 성립하는가**다.

> **구분 주의**: 이 하위 영역은 표준이 정의한 **보호 메커니즘의 원리와 전제**를 다룬다. 그 메커니즘이 어떻게 우회·약화되는지는 [Security Risks](../security-risks/README.md), 암호 알고리즘의 일반 원리는 [Cryptography](../../security-fundamentals/cryptography/README.md), 인증·신원의 일반 개념은 [PKI & Identity](../../security-fundamentals/pki-identity/README.md)에 있다. 규격의 항목 위치는 본문에 쓰지 않는다.

---

## 1. 5G 보안 기초 지도

### 1.1 5G 보안 도메인

*3GPP TS 33.501*은 5G 시스템의 보안 기능을 다섯 개의 보안 도메인(Security Domain)으로 나눠 설명하고, 보안 가시성과 설정 가능성(Visibility and Configurability of Security)은 별도로 규정한다. 개념 설명에서는 이를 포함해 여섯 묶음으로 설명할 수도 있다. 구분은 이해를 돕는 것이며 완전히 독립된 경계는 아니다. 한 메커니즘이 여러 도메인에 걸칠 수 있다.

| 도메인 | 보호하려는 것 | 이 하위 영역의 문서 |
|--------|--------------|:---:|
| 망 접속 보안(Network Access Security) | 단말이 망에 안전하게 접속하고 서비스를 받는 것 — 가입자 식별자 보호, 인증, 무선 구간 보호 | 02, 03, 04, 05 |
| 망 도메인 보안(Network Domain Security) | 사업자 망 안의 노드 사이 시그널링과 사용자 데이터 교환 | 06 |
| 사용자 도메인 보안(User Domain Security) | 사용자의 모바일 장비에 대한 접근 보호 | 03 |
| 응용 도메인 보안(Application Domain Security) | 사용자 도메인과 사업자 도메인(Provider Domain)의 응용 사이 메시지 교환 | 01 |
| SBA 도메인 보안(SBA Domain Security) | 서비스 기반 아키텍처 망 기능(NF:Network Function) 사이의 서비스 통신과 인가(Authorization) | 06 |
| 보안 가시성·설정 가능성(별도) | 사용자가 보안 기능의 동작 여부를 알고 설정할 수 있는 것 | 01 |

### 1.2 문서 사이의 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>보안 아키텍처"] --> B["02<br>식별자·프라이버시"]
    B --> C["03<br>인증"]
    C --> D["04<br>키 계층"]
    D --> E["05<br>NAS·접속 계층 보호"]
    A --> F["06<br>SBA·네트워크 도메인"]
    F --> G["07<br>슬라이싱·가상화·O-RAN"]
    E --> H["08<br>실무 적용"]
    G --> H
```

텍스트 설명: 보안 아키텍처(01)가 구성요소와 영역을 정하면, 단말 쪽 보호는 식별자(02), 인증(03), 키 계층(Key Hierarchy, 04), NAS·접속 계층 보호(05) 순으로 이어지고, 코어 안쪽 보호는 SBA와 네트워크 도메인(06)에서 슬라이싱·가상화·O-RAN(07)으로 이어진다. 두 갈래는 실무 적용(08)에서 합쳐진다.

### 1.3 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 식별자와 인증 | 02는 식별자가 무엇이고 어떻게 숨기는가, 03은 인증 절차 자체. SUCI는 인증 절차의 입력이므로 02에서 정의하고 03에서 쓴다 |
| 인증과 키 | 03은 누가 누구를 어떻게 확인하는가, 04는 인증의 결과로 만들어지는 키의 파생과 사용 |
| 키와 NAS·접속 계층 | 04는 키가 어떻게 만들어지는가, 05는 그 키로 무엇을 어떻게 보호하는가 |
| SBA와 슬라이싱·가상화 | 06은 망 기능 사이 호출과 사업자 경계, 07은 슬라이스 격리·가상화 기반·개방형 RAN(Open RAN) 구성요소 |
| 표준 기능과 구현 | 각 문서에서 표준이 요구하는 것과 사업자·제품의 선택·설정은 구분해서 쓴다 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [5G Security Architecture](5g-security-architecture.md) | 5G 시스템 구성(단말·NG-RAN·5GC), 서비스 기반 아키텍처와 사용자 평면(User Plane), 보안 도메인(Security Domain) 구분, 신뢰 경계(Trust Boundary), 4G 대비 달라진 점 | 핵심 |
| 02 | [Subscriber Identity & Privacy](subscriber-identity-privacy.md) | SUPI·SUCI·5G-GUTI, SUCI 은폐 방식(Concealment Scheme)과 보호 방식(Protection Scheme) 선택, 홈망(Home Network) 복원, 임시 식별자 갱신(Temporary Identifier Reallocation), 남는 프라이버시 한계 | 핵심 |
| 03 | [5G Authentication](authentication.md) | 1차 인증(5G-AKA, EAP-AKA'), 홈망의 제어(Increased Home Control), 인증 결과 확인, 단말·슬라이스 2차 인증(Secondary Authentication) 개요 | 핵심 |
| 04 | [5G Key Hierarchy](key-hierarchy.md) | 키 계층과 파생, NAS·접속 계층 키, 키 갱신(Key Refresh)과 이동 시 키 연쇄 | 핵심 |
| 05 | [NAS & Access Stratum Security](nas-access-stratum-security.md) | NAS 보안 모드(NAS Security Mode Command)와 알고리즘 협상(Algorithm Negotiation), RRC·사용자 평면 보호, 사용자 평면 무결성(Integrity)의 지원과 활성화 구분, 초기 메시지 보호(Protection of Initial NAS Message) 범위 | 핵심 |
| 06 | [SBA & Network Domain Security](sba-network-domain-security.md) | 서비스 기반 인터페이스(SBI:Service-Based Interface) 전송 보호와 인가, 토큰 기반 접근(Token-based Authorization), NRF의 역할, 로밍 경계(SEPP), 코어 구간 보호 | 확장 |
| 07 | [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md) | 슬라이스 격리와 슬라이스별 인증(Network Slice-Specific Authentication and Authorization), 가상화·컨테이너 기반의 신뢰, O-RAN 보안 구조 개요 | 확장 |
| 08 | [5G Security in Practice](5g-security-in-practice.md) | 보안 보증(SCAS·NESAS), 점검 방법, 위협 문서 연결, Web·Cloud·AI 영역 적용 | 확장 |

- **핵심 과정(01~05)**: 단말이 망에 접속하고 보호되는 흐름을 처음부터 끝까지 이해한다.
- **확장 과정(06~08)**: 코어 안쪽 통신, 슬라이싱·가상화·O-RAN, 실무 적용으로 넓힌다.
- 문서 형식은 개념 문서(개요 → 배경·원리 → 상세 → 보안 관점 → 심화)를 따르고, 본문은 일반 IT 실무자 수준, 규격 세부는 "심화" 절에 둔다.

### 권장 읽기 순서

1. **구조** — 무엇이 어디에 있는가 (01)
2. **단말 쪽 보호** — 식별자·인증·키·NAS·접속 계층 (02~05)
3. **코어 안쪽 보호** — SBA·네트워크 도메인 (06)
4. **확장 구조** — 슬라이싱·가상화·O-RAN (07)
5. **적용** — 보증·점검·다른 영역 연결 (08)

---

## 3. 기준 표준

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 보안 아키텍처와 절차(Security Architecture and Procedures for 5G System) | *3GPP TS 33.501* — 기준판 *V19.7.0 (Release 19)* | 01~07 |
| 시스템 구조·절차(System Architecture·Procedures) | *3GPP TS 23.501*, *3GPP TS 23.502* | 01, 06 |
| NAS 프로토콜 | *3GPP TS 24.501* | 05 |
| 무선 RRC 프로토콜 | *3GPP TS 38.331* | 05 |
| 서비스 기반 인터페이스 | *3GPP TS 29.500* | 06 |
| 가입자 식별자 형식 | *3GPP TS 23.003* | 02 |
| 보안 보증 | *3GPP TS 33.117*, GSMA NESAS | 08 |
| 위협 연구(Threat Study) | *3GPP TR 33.809* (False Base Station) | 02 |
| 위협 지형·통제(Threat Landscape·Security Controls) | ENISA의 5G 위협 지형·보안 통제(Security Control) 자료 | 01, 08 |
| 구현 지침 | NIST 5G 사이버보안 시리즈(*NIST CSWP 36*), CISA·NSA의 5G 자료 | 02, 07, 08 |

- 5G 규격은 Release마다 바뀐다. 문서는 위 기준판을 따르고, 판에 따라 내용이 다른 곳은 본문에서 구분한다. 자료의 정의와 접근 경로는 [References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **5G 위협의 상세 시나리오·영향·대응** → [Security Risks](../security-risks/README.md)
- **암호 알고리즘(ECIES·AES·ML-KEM 등)의 원리** → [Cryptography](../../security-fundamentals/cryptography/README.md)
- **인증·토큰·연합의 일반 개념** → [PKI & Identity](../../security-fundamentals/pki-identity/README.md)
- **가상화·컨테이너의 일반 보안** → [Cloud Security](../../cloud-security/README.md)
- **통신망 AI·ML 모델과 자동화의 보안** → [Telecom AI Security](../../ai-security/telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 5G 보안 기초 |
|------|----------------------|
| 위협 문서 | 01~05는 [UE & Privacy](../security-risks/01-ue-privacy/README.md)·[Authentication & NAS](../security-risks/02-auth-nas/README.md), 06은 [SBA](../security-risks/06-sba-security/README.md), 07은 [Network Slicing](../security-risks/07-network-slicing/README.md)·[NFV & Cloud](../security-risks/08-nfv-cloud/README.md)·[O-RAN](../security-risks/09-oran-security/README.md)의 바탕이다 |
| Security Fundamentals | 무선 보안 일반 → [Wireless Security](../../security-fundamentals/network-security/wireless-security.md), 5G 아키텍처 적용 → [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md) |
| PQC Security | 식별자 보호·키 합의(Key Agreement)에 쓰이는 공개키 암호(Public-Key Cryptography)의 전환 → [PQC Security](../../pqc-security/README.md) |
