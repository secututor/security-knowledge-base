# Domain 3. Security Architecture and Engineering

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional

ISC2 CISSP 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.
> 완성된 형태는 [Domain 5. Identity and Access Management (IAM)](domain-5-identity-and-access-management.md)에서 볼 수 있다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 3.1 Research, implement and manage engineering processes using secure design principles

관련 문서: [Security Architecture](../../security-fundamentals/security-architecture/README.md), [Defense in Depth](../../security-fundamentals/security-architecture/defense-in-depth.md), [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md), [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md), [Least Privilege](../../security-fundamentals/access-control/least-privilege.md)

- 3.1.1 Threat modeling
- 3.1.2 Least privilege
- 3.1.3 Defense in depth
- 3.1.4 Secure defaults
- 3.1.5 Fail securely
- 3.1.6 Segregation of Duties (SoD)
- 3.1.7 Keep it simple and small
- 3.1.8 Zero trust or trust but verify
- 3.1.9 Privacy by design
- 3.1.10 Shared responsibility
- 3.1.11 Secure access service edge

### 3.2 Understand the fundamental concepts of security models (e.g., Biba, Star Model, Bell-LaPadula)

관련 문서: [DAC & MAC](../../security-fundamentals/access-control/dac-mac.md), 이 페이지에서 직접 설명 (작성 예정)

### 3.3 Select controls based upon systems security requirements

관련 문서: 이 페이지에서 직접 설명 (작성 예정)

### 3.4 Understand security capabilities of Information Systems (IS) (e.g., memory protection, Trusted Platform Module (TPM), encryption/decryption)

관련 문서: 이 페이지에서 직접 설명 (작성 예정)

### 3.5 Assess and mitigate the vulnerabilities of security architectures, designs, and solution elements

관련 문서: [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md), [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md), [Cloud Security](../../cloud-security/README.md)

- 3.5.1 Client-based systems
- 3.5.2 Server-based systems
- 3.5.3 Database systems
- 3.5.4 Cryptographic systems
- 3.5.5 Industrial Control Systems (ICS)
- 3.5.6 Cloud-based systems (e.g., Software as a Service (SaaS), Infrastructure as a Service (IaaS), Platform as a Service (PaaS))
- 3.5.7 Distributed systems
- 3.5.8 Internet of Things (IoT)
- 3.5.9 Microservices (e.g., application programming interface (API))
- 3.5.10 Containerization
- 3.5.11 Serverless
- 3.5.12 Embedded systems
- 3.5.13 High-Performance Computing systems
- 3.5.14 Edge computing systems
- 3.5.15 Virtualized systems

### 3.6 Select and determine cryptographic solutions

관련 문서: [Cryptography](../../security-fundamentals/cryptography/README.md), [Key Management](../../security-fundamentals/cryptography/key-management.md), [PKI & Certificates](../../security-fundamentals/pki-identity/pki-certificates.md), [Digital Signature](../../security-fundamentals/cryptography/digital-signature.md)

- 3.6.1 Cryptographic life cycle (e.g., keys, algorithm selection)
- 3.6.2 Cryptographic methods (e.g., symmetric, asymmetric, elliptic curves, quantum)
- 3.6.3 Public key infrastructure (PKI) (e.g., quantum key distribution)
- 3.6.4 Key management practices (e.g., rotation)
- 3.6.5 Digital signatures and digital certificates (e.g., non-repudiation, integrity)

### 3.7 Understand methods of cryptanalytic attacks

관련 문서: [Symmetric Encryption](../../security-fundamentals/cryptography/symmetric-encryption.md), [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md), [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md), 이 페이지에서 직접 설명 (작성 예정)

- 3.7.1 Brute force
- 3.7.2 Ciphertext only
- 3.7.3 Known plaintext
- 3.7.4 Frequency analysis
- 3.7.5 Chosen ciphertext
- 3.7.6 Implementation attacks
- 3.7.7 Side-channel
- 3.7.8 Fault injection
- 3.7.9 Timing
- 3.7.10 Man-in-the-Middle (MITM)
- 3.7.11 Pass the hash
- 3.7.12 Kerberos exploitation
- 3.7.13 Ransomware

### 3.8 Apply security principles to site and facility design

관련 문서: Physical Security (작성 예정)

### 3.9 Design site and facility security controls

관련 문서: Physical Security (작성 예정)

- 3.9.1 Wiring closets/intermediate distribution facilities
- 3.9.2 Server rooms/data centers
- 3.9.3 Media storage facilities
- 3.9.4 Evidence storage
- 3.9.5 Restricted and work area security
- 3.9.6 Utilities and Heating, Ventilation, and Air Conditioning (HVAC)
- 3.9.7 Environmental issues (e.g., natural disasters, man-made)
- 3.9.8 Fire prevention, detection, and suppression
- 3.9.9 Power (e.g., redundant, backup)

### 3.10 Manage the information system lifecycle

관련 문서: [Security Architecture Fundamentals](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md), [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md)

- 3.10.1 Stakeholders needs and requirements
- 3.10.2 Requirements analysis
- 3.10.3 Architectural design
- 3.10.4 Development /implementation
- 3.10.5 Integration
- 3.10.6 Verification and validation
- 3.10.7 Transition/deployment
- 3.10.8 Operations and maintenance/sustainment
- 3.10.9 Retirement/disposal

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서나 이 페이지의 직접 설명으로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 3.1 | 11 | 연결 |
| 3.2 | 0 | 연결 + 보강 예정 |
| 3.3 | 0 | 직접 설명 예정 |
| 3.4 | 0 | 직접 설명 예정 |
| 3.5 | 15 | 연결 + 보강 예정 |
| 3.6 | 5 | 연결 |
| 3.7 | 13 | 연결 + 보강 예정 |
| 3.8 | 0 | 작성 예정 |
| 3.9 | 9 | 작성 예정 |
| 3.10 | 9 | 연결 |

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
