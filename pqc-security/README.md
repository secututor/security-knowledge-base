# PQC Security (양자 전환 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 보고서(Interagency or Internal Report), FIPS=미국 연방 정보 처리 표준, NCCoE=NIST 국가 사이버보안 우수 센터, CISA=미국 사이버보안·인프라보안청, NSA=미국 국가안보국, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), ETSI=유럽 전기통신 표준협회(European Telecommunications Standards Institute), 3GPP=3세대 이동통신 표준화 기구, KISA=한국인터넷진흥원

양자 컴퓨터(Quantum Computer) 시대에 대비해 조직의 공개키 암호(Public-Key Cryptography)를 **양자내성 암호(PQC:Post-Quantum Cryptography)로 옮기는 일**을 다루는 최상위 영역이다.
충분히 큰 오류 보정 양자 컴퓨터가 구현되면 Shor 알고리즘으로 인수분해(Integer Factorization)와 이산로그 문제(Discrete Logarithm Problem)를 효율적으로 풀 수 있어, 이 문제에 기반한 RSA·유한체 DH(Diffie-Hellman)·ECC(Elliptic Curve Cryptography) 같은 공개키 방식의 보안이 근본적으로 무너질 수 있다. 대칭키 암호와 해시 함수(Hash Function)는 같은 방식으로 무너지지 않지만, Grover 알고리즘 등에 따른 보안 강도(Security Strength) 저하를 고려해 키 길이와 출력 길이를 정해야 한다. 새 알고리즘은 표준으로 나왔지만, 실제 과제는 알고리즘보다 **어디에 어떤 암호가 쓰이는지 찾고, 무엇부터 바꾸고, 프로토콜·인증서·장비를 함께 바꾸며, 다음 변화에도 대비하는 것**이다.
중심 질문은 **무엇이 언제 위험해지고, 무엇부터 어떻게 바꾸며, 바꾼 것을 어떻게 확인하는가**다.

> 알고리즘의 원리와 파라미터는 [Cryptography](../security-fundamentals/cryptography/README.md)에 있고, 이 영역은 그 위에서 **조직 전체의 전환**을 다룬다.
> 표준과 정책이 빠르게 바뀌는 분야이므로 각 문서는 인용한 표준의 지위(정식판·초안)를 함께 적는다.

---

## 1. 양자 전환 지도

### 1.1 하위 영역

| 코드 | 하위 영역 | 질문 | 다루는 내용 |
|:---:|-----------|------|-------------|
| 00 | **[PQC Fundamentals](fundamentals/README.md)** (작성 예정) | 양자 컴퓨터는 무엇을 깨고, 언제 위험한가? | 양자 위협 모델(공개키 암호와 대칭키 암호·해시에 미치는 영향의 차이), Harvest Now, Decrypt Later, 위협 시점 판단, 전환이 오래 걸리는 이유 |
| 01 | **[Standards & Policy](standards-policy/README.md)** (작성 예정) | 누가 무엇을 표준으로 정하고, 언제까지 바꾸라고 하는가? | NIST 표준과 후속 표준화, 미국 정부 지침, 유럽·한국의 표준화와 전환 정책, 기관별 일정 비교 |
| 02 | **[Protocols & PKI](protocols-pki/README.md)** (작성 예정) | 실제 프로토콜과 인증서는 어떻게 바뀌는가? | TLS(Transport Layer Security) 하이브리드 키 교환(Key Exchange), IKEv2·IPsec(Internet Protocol Security), SSH(Secure Shell), X.509 인증서와 인증서 체계 전환, 코드·펌웨어 서명(Code and Firmware Signing), 크기·성능 영향 |
| 03 | **[Migration](migration/README.md)** (작성 예정) | 조직은 무엇부터 어떻게 바꾸는가? | 암호 자산 목록(Cryptographic Inventory)과 발견, 우선순위, 암호 민첩성(Crypto Agility), 공급망(Supply Chain)과 제조사 일정, 시험과 전환 검증, 전환 거버넌스 |
| 04 | **[Domain Applications](domain-applications/README.md)** (작성 예정) | 영역마다 무엇이 다른가? | 5G·Cloud·AI·IoT(Internet of Things)/OT(Operational Technology)의 전환 대상과 제약 |
| 05 | **[PQC Assessment](assessment/README.md)** (작성 예정) | 준비 상태를 어떻게 점검하는가? | 양자 준비도(Quantum Readiness) 점검 항목, 증거, 발견사항(Finding) 정리 |
| — | **[PQC References](references/README.md)** (작성 예정) | 어떤 기준을 인용하는가? | NIST·CISA·NSA·IETF·ETSI·국내 자료 정의집 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["Cryptography<br>알고리즘 원리"] --> F["00 기초<br>위협·시점"]
    F --> S["01 표준·정책"]
    F --> P["02 프로토콜·PKI"]
    S --> M["03 전환"]
    P --> M
    M --> D["04 영역별 적용"]
    M --> A["05 점검"]
    D --> A
```

텍스트 설명: Security Fundamentals의 Cryptography가 알고리즘 원리를 제공하고, 00 기초가 양자 컴퓨터가 무엇을 언제 위협하는지 정한다. 01은 어떤 알고리즘과 일정이 기준이 되는지, 02는 그 알고리즘이 TLS·IPsec·인증서 같은 실제 프로토콜에 어떻게 들어가는지 다룬다. 03은 이를 조직의 전환 계획과 실행으로 묶고, 04는 5G·Cloud·AI 같은 영역별 제약을 더한다. 05는 전환 준비 상태를 점검하는 방법을 정리한다.

### 1.2 Security Fundamentals와의 관계

| 주제 | 기본 설명 | 이 영역에서 더하는 것 |
|------|----------|----------------------|
| 양자 컴퓨터의 영향 | [Asymmetric Encryption 3.4 양자 컴퓨터의 영향](../security-fundamentals/cryptography/asymmetric-encryption.md#34-양자-컴퓨터의-영향) | 위협 시점 판단, 데이터 보존 기간(Retention Period)과 전환 기간의 비교 |
| PQC 알고리즘 계열과 표준 | [Asymmetric Encryption 3.5 PQC 지형도](../security-fundamentals/cryptography/asymmetric-encryption.md#35-pqc-지형도), [Digital Signature 3.3 양자내성 서명(Post-Quantum Signature)](../security-fundamentals/cryptography/digital-signature.md#33-양자내성-서명) | 표준화 진행과 기관별 선택, 용도별 알고리즘 선택 기준 |
| 하이브리드 키 교환 | [Key Exchange 3.4 양자내성 하이브리드 키 교환](../security-fundamentals/cryptography/key-exchange.md#34-양자내성-하이브리드-키-교환) | 프로토콜별 적용 방식과 상호 운용성(Interoperability), 성능 영향 |
| 전환 순서 | [Cryptography in Practice 3.6 양자 전환 — 모든 영역의 공통 과제](../security-fundamentals/cryptography/cryptography-in-practice.md#36-양자-전환--모든-영역의-공통-과제) | 암호 자산 목록, 우선순위, 거버넌스, 검증 |
| 인증서와 PKI | [PKI & Certificates](../security-fundamentals/pki-identity/pki-certificates.md) | 인증서 체계의 단계적 전환, 하이브리드·복합 인증서(Composite Certificate) |
| 키 관리 | [Key Management](../security-fundamentals/cryptography/key-management.md) | 암호 모듈(Cryptographic Module)과 키 관리 체계의 PQC 지원, 모듈 검증(Module Validation) |

- 알고리즘 원리와 파라미터는 다시 설명하지 않고 링크한다. 이 영역은 "무엇을, 언제, 어떤 순서로, 어떻게 확인하며 바꾸는가"에 집중한다.

---

## 2. 기준 표준과 자료

| 구분 | 표준·자료 | 지위 |
|------|----------|------|
| 키 캡슐화(Key Encapsulation) | *FIPS 203* — ML-KEM(Module-Lattice-Based Key-Encapsulation Mechanism) | 정식판 |
| 서명 | *FIPS 204* — ML-DSA(Module-Lattice-Based Digital Signature Algorithm), *FIPS 205* — SLH-DSA(Stateless Hash-Based Digital Signature Algorithm) | 정식판 |
| 후속 표준화 (서명) | *FIPS 206* — FN-DSA(FFT over NTRU-Lattice-Based Digital Signature Algorithm). Falcon 기반 | 개발 중 (정식판 아님) |
| 후속 표준화 (키 캡슐화) | HQC(Hamming Quasi-Cyclic) — NIST 4라운드에서 표준화 대상으로 선정 | 선정 단계 (표준 초안·정식판과 구분) |
| 상태 저장형 해시 서명(Stateful Hash-Based Signature) | *NIST SP 800-208* — LMS(Leighton-Micali Signature)·XMSS(eXtended Merkle Signature Scheme) 권고, *RFC 8554*(LMS)·*RFC 8391*(XMSS). *SP 800-208*은 RFC가 정의한 파라미터 전부를 승인하지는 않으며, 서명 상태 관리(Signature State Management)가 필요하다 | 정식판 / Informational |
| 키 캡슐화 사용 지침 | *NIST SP 800-227* — KEM(Key Encapsulation Mechanism)의 정의·보안 요구·사용과 구현 고려사항, 하이브리드 구성 | 정식판 |
| 전환 일정 | *NIST IR 8547* — 양자 취약 알고리즘(Quantum-Vulnerable Algorithms)에서 PQC 표준으로의 전환(Transition to Post-Quantum Cryptography Standards) 방향과 일정 | 정식판 |
| 전환 실증 | NIST NCCoE *SP 1800-38* 시리즈 — PQC 전환 실증 가이드(Migration to Post-Quantum Cryptography). 1800-38A 개요, 1800-38B 공개키 사용 발견 도구(Cryptographic Discovery Tools)의 접근·구조·보안 특성, 1800-38C 양자내성 암호 기술의 상호 운용성·성능 | 권별로 다름 (초안 단계 권 포함) |
| 미국 정부 지침 | CISA·NSA·NIST 공동 "Quantum-Readiness: Migration to Post-Quantum Cryptography", NSA CNSA(Commercial National Security Algorithm Suite) 2.0 — 미국 국가안보시스템(NSS:National Security Systems)의 알고리즘 전환 정책 | 공개 지침 (CNSA 2.0은 적용 대상 한정) |
| 프로토콜 | 프로토콜 — IPsec | *RFC 9370* — IKEv2(Internet Key Exchange Protocol Version 2) 다중 키 교환(기존 (EC)DH와 PQC 키 교환의 결합) | Standards Track |
| 프로토콜 — TLS | *RFC 9954* — TLS 1.3 하이브리드 키 교환의 설계 구조, *RFC 10024* — TLS 1.3의 ECDHE(Elliptic Curve Diffie-Hellman Ephemeral)·ML-KEM 하이브리드 그룹(Hybrid Group) | Informational / Proposed Standard |
| 프로토콜 — 인증서·서명 메시지 | LAMPS(Limited Additional Mechanisms for PKIX and S/MIME) 작업반(Working Group) — ML-DSA: *RFC 9881*(X.509), *RFC 9882*(CMS:Cryptographic Message Syntax) / 복합(Composite) ML-DSA: *RFC 10073*(X.509), *RFC 10082*(CMS) / SLH-DSA: *RFC 9909*(X.509), *RFC 9814*(CMS) / ML-KEM: *RFC 9935*(X.509), *RFC 9936*(CMS) | Proposed Standard |
| 프로토콜 — 복합 키 캡슐화 | LAMPS 작업반 — 복합(Composite) ML-KEM: *draft-ietf-lamps-pq-composite-kem*(X.509), *draft-ietf-lamps-cms-composite-kem*(CMS) | Internet-Draft (RFC 아님) |
| 유럽 | ETSI TC CYBER WG-QSC(Technical Committee Cyber Security, Working Group Quantum-Safe Cryptography)의 기술 보고서(TR:Technical Report)·규격 | 문서별로 다름 |
| 한국 | KpqC(Korean Post-Quantum Cryptography, 한국형 양자내성 암호) 공모 최종 선정 — 서명 AIMer·HAETAE, 키 캡슐화 NTRU+·SMAUG-T. 최종 규격 문서 공개 | 공모 선정 (국가표준 제정은 별도 절차) |
| 한국 | 과학기술정보통신부·KISA의 양자내성 암호 기술 개발, 시범 전환 사업, 전문 인력 양성 | 정부 사업·정책 (적용 의무와 일정은 법령·정책·사업 대상별로 확인) |

- 지위는 세 가지를 구분한다. **정식판**은 발행 기관이 최종 문서로 확정한 표준·권고, **초안**은 기술 내용이 공개되어 있어도 확정되지 않은 문서, **선정**은 공모·표준화 과정에서 뽑혔다는 사실이다. 선정되었다고 표준 초안이 나온 것이 아니고, 초안이 나왔다고 정식 표준이 된 것도 아니다.
- RFC는 모두 인터넷 표준(Internet Standard)이 아니다. Standards Track(Proposed Standard 등)과 Informational을 구분하며, Proposed Standard도 모든 구현에 적용이 의무라는 뜻은 아니다.
- 초안이 정식판으로 바뀌는 일이 잦으므로 각 문서가 인용할 때 지위를 공식 출처로 다시 확인한다. NIST 문서의 현황 기준점은 NIST PQC 프로젝트의 Publications 목록이다 → [https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/publications](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/publications)
- 지식베이스는 정식 발표판만 기준으로 삼고, 초안은 "초안"임을 밝혀 동향으로만 인용한다. 초안의 세부 값을 확정된 요구처럼 쓰지 않는다.
- 기관마다 허용 알고리즘, 하이브리드 사용 여부, 일정이 다르다. 한 기관의 일정을 모든 조직의 의무처럼 쓰지 않고 적용 대상을 함께 적는다.

---

## 3. 문서 구성 원칙

- **알고리즘 원리는 Cryptography, 전환은 이 영역**으로 나눈다. 같은 알고리즘의 설명을 두 곳에 쓰지 않는다.
- 표준 정의와 실제 구현을 구분한다. 표준이 정해졌다고 모든 라이브러리·장비·서비스가 지원한다고 쓰지 않는다. 제품 이름은 쓰지 않고 일반화한다.
- 위협 시점은 단정하지 않는다. "언제 양자 컴퓨터가 나오는가"보다 **데이터를 얼마나 오래 지켜야 하는가와 전환에 얼마나 걸리는가**로 판단하는 틀을 쓴다.
- 일정과 의무는 기관·적용 대상·지위(정식판·초안)를 함께 적는다.
- 연구 제안 명칭과 표준 명칭을 구분한다(Kyber와 ML-KEM, Dilithium과 ML-DSA, SPHINCS+와 SLH-DSA). 표준화 과정에서 세부 규격이 바뀌었으므로 과거 제안판과 같은 것으로 보지 않는다.
- ML-KEM 같은 KEM은 데이터를 직접 암호화하는 알고리즘이 아니라 공유 비밀(Shared Secret)을 설정하는 메커니즘이다. 데이터 암호화에는 그 비밀에서 파생한 키로 대칭키 암호를 쓴다.
- 하이브리드는 두 방식을 함께 쓰기만 하면 안전해지는 것이 아니다. 공유 비밀의 결합 방식과 키 파생(Key Derivation) 절차가 규격에 맞아야 한다.
- 알고리즘 표준을 따르는 것과 구현체(암호 모듈)가 검증을 받은 것은 별개다. PQC 알고리즘을 구현했다고 시스템 전체가 양자 내성을 갖는 것도 아니다. 인증서·서명·키 교환·키 관리·암호 모듈·프로토콜이 모두 함께 바뀌어야 한다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

---

## 4. 범위 경계

- **알고리즘 원리, 파라미터별 크기, 하이브리드 키 교환의 원리** → [Cryptography](../security-fundamentals/cryptography/README.md)
- **인증서 검증·PKI 운영 일반** → [PKI & Identity](../security-fundamentals/pki-identity/README.md)
- **암호 모듈 검증과 키 관리 일반** → [Key Management](../security-fundamentals/cryptography/key-management.md)
- **양자 키 분배(Quantum Key Distribution) 같은 양자 통신 기술** → 이 영역의 범위 밖. PQC는 계산 복잡도에 기반한 암호이고, 양자 키 분배는 양자역학 원리에 기반한 키 분배 기술로 서로 다르다. 필요하면 기초 문서에서 차이만 짧게 설명한다.
- **5G·Cloud·AI 고유의 보안 주제** → 각 영역. 04는 전환에 관련된 부분만 다루고 해당 영역으로 링크한다.

---

## 5. 콘텐츠 로드맵

| 순서 | 하위 영역 | 비고 |
|:---:|-----------|------|
| 1 | Fundamentals | 위협 모델과 시점 판단. 다른 하위 영역의 공통 바탕 |
| 2 | Standards & Policy · References | 인용 체계와 기관별 일정을 먼저 고정 |
| 3 | Protocols & PKI | TLS·IPsec·SSH·인증서 |
| 4 | Migration | 목록·우선순위·암호 민첩성·검증 |
| 5 | Domain Applications | 5G·Cloud·AI·IoT/OT |
| 6 | Assessment | 준비도 점검 |

- 하위 영역마다 README에서 문서 목록과 범위를 먼저 정하고, 문서를 순서대로 쓴다.

---

## 6. 다른 영역과의 연결

| 영역 | 연결되는 양자 전환 주제 |
|------|------------------------|
| 5G | 가입자 식별자 보호(Subscriber Identifier Protection), 망 기능(NF:Network Function) 사이의 인증서와 보안 통신, 오래 운용되는 장비의 전환 → [5G Security](../5g-security/README.md) |
| Cloud | 사업자의 키 관리 서비스(KMS:Key Management Service)와 TLS 종단(TLS Termination)의 PQC 지원, 고객과 사업자의 전환 책임 분담 → [Cloud Security](../cloud-security/README.md) |
| AI | 모델·데이터의 서명과 출처 증명(Provenance), 장기 보존 학습 데이터(Training Data)의 기밀성(Confidentiality) → [AI Security](../ai-security/README.md) |
| Web·API | TLS 하이브리드 키 교환, 토큰 서명 알고리즘의 전환 → [Web & Application Security](../security-fundamentals/web-app-security/README.md) |

---

## 출처 / 저작권

- 공개 표준(NIST FIPS·SP·IR, IETF RFC)과 정부 지침(CISA·NSA)은 출처를 표기하고 한국어로 재구성해 인용한다.
- 유료 표준은 원문을 옮기지 않고 명칭·역할·공개 요약·공식 링크만 둔다.
- 국내 자료(KpqC·정부 정책)는 공식 공개 범위에서 재구성하고 출처를 명시한다.
