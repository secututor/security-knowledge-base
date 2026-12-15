# Secure Cloud Design

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CISA=미국 사이버보안·인프라보안청

클라우드 서비스를 **처음 설계하고 고를 때 무엇을 함께 따져야 하고, 어떤 원칙과 참조 모델(Reference Model)로 설계하며, 도입의 비용과 편익을 어떻게 판단하는지**를 다루는 문서다.
클라우드 보안의 많은 부분은 운영 중이 아니라 설계 단계에서 정해진다. 어느 사업자의 어떤 서비스를 쓰는지, 데이터를 어디에 두는지, 계정과 네트워크를 어떻게 나누는지, 사업자를 바꿀 수 있는지가 나중에 바꾸기 어려운 결정이다. 앞선 문서(01~06)에서 다룬 정의·책임·구조·위협을 설계 결정(Design Decision)으로 잇는다.

## 1. 개요 (What)

안전한 클라우드 설계(Secure Cloud Design)는 **보안을 다른 요구와 함께 처음부터 설계 결정에 넣는 일**이다. 보안만 따로 떼어 나중에 덧붙이지 않고, 가용성(Availability)·성능·비용·이식성(Portability)·규제와 같은 고려사항을 한 번에 저울질한다.

집을 지을 때 기초와 배관 위치는 입주 후에 바꾸기 어렵다. 방범창은 나중에 달 수 있지만, 비상구를 어디에 낼지, 이웃집과 벽을 공유할지, 땅이 어느 지자체 관할인지는 설계 때 정해진다. 클라우드도 계정 구조, 데이터 위치, 사업자 고유 기능에 대한 의존은 나중에 바꾸기 어렵다.

| 질문 | 절 |
|------|:---:|
| 왜 설계 단계가 중요한가? | [2.1](#21-설계-단계에서-정해지는-것) |
| 설계할 때 무엇을 함께 따지는가? | [3.1](#31-공통-고려사항) |
| 사업자를 바꿀 수 있게 하려면? | [3.2](#32-상호-운용성이식성가역성과-사업자-종속) |
| 보안 요구를 어떻게 설계 요구로 쓰는가? | [3.3](#33-기능적-보안-요구) |
| 어떤 원칙과 참조 모델을 쓰는가? | [3.4](#34-설계-원칙과-참조-아키텍처) |
| 새 기술은 설계를 어떻게 바꾸는가? | [3.5](#35-관련-기술의-영향) |
| 도입의 비용과 편익은 어떻게 판단하는가? | [3.6](#36-비용편익-판단) |

- 보안 아키텍처 일반의 원칙과 산출물은 [Security Architecture Fundamentals](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md), 기본 보안 설정(Secure by Default)과 제조사 책임은 [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md)에 있다. 이 문서는 그 원칙이 클라우드 설계에서 어떤 결정이 되는지를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 설계 단계에서 정해지는 것

| 결정 | 나중에 바꾸기 어려운 이유 | 관련 문서 |
|------|------------------------|----------|
| 서비스 범주와 사업자 | 책임 경계와 쓸 수 있는 보안 기능이 함께 정해진다 | [Shared Responsibility Model](shared-responsibility-model.md) |
| 지역과 데이터 위치 | 복제본·백업까지 관할이 따라간다 | [Cloud Infrastructure Components 2.2 지역과 가용 영역](cloud-infrastructure-components.md#22-지역과-가용-영역) |
| 계정·조직 구조 | 권한·정책·로그·비용의 경계가 된다 | [Cloud Infrastructure Components 3.5 테넌트 분리 설계](cloud-infrastructure-components.md#35-테넌트-분리-설계) |
| 격리 수준 | 전용 자원·기밀 컴퓨팅(Confidential Computing) 여부가 인스턴스 유형과 비용을 정한다 | [Virtualization Security](virtualization-security.md) |
| 관리 경로와 자동화 | 파이프라인·인프라 코드(IaC:Infrastructure as Code) 구조가 변경 통제의 바탕이 된다 | [Management Plane Security](management-plane-security.md) |
| 사업자 고유 기능 의존 | 많이 쓸수록 옮기기 어렵다 | [3.2](#32-상호-운용성이식성가역성과-사업자-종속) |

### 2.2 설계의 입력

설계는 세 가지 입력에서 출발한다.

- **업무 요구(Business Requirements)와 영향**: 무엇이 얼마 동안 멈추면 안 되는가, 어떤 데이터가 얼마나 민감한가 → [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md)
- **위협과 위험**: 이 구조에서 무엇이 잘못될 수 있는가 → [Cloud Threats & Risks](cloud-threats-risks.md), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md)
- **책임과 의무**: 누가 무엇을 맡고, 어떤 법·계약·인증 요구가 있는가 → [Shared Responsibility Model](shared-responsibility-model.md)

## 3. 상세 (Details)

### 3.1 공통 고려사항

아래 열네 가지는 표준이 정한 공식 목록이 아니라, 클라우드 설계 때 함께 검토할 고려사항을 이 지식베이스가 종합한 목록이다. 이들 사이에는 **서로 보완하는 관계와 맞바꾸는 관계(Trade-off)가 함께 있으므로**, 업무 중요도·규제·위험 수용(Risk Acceptance) 수준·비용을 고려해 균형을 잡는다. 예를 들어 여러 지역 배치는 복원력을 높이지만 비용과 관할 문제를 늘리고, 사업자 고유 관리형 서비스(Managed Service)는 운영 부담을 줄이지만 이식성을 낮춘다. 짧은 보존 기간(Retention Period)은 개인정보 노출을 줄이지만 사고 조사·감사 증거 확보에 불리할 수 있다. 반대로 보안과 가용성처럼 서로를 강화하는 관계도 있다.

| 고려사항 | 뜻 | 설계 질문 |
|----------|---|----------|
| 상호 운용성 (Interoperability) | 서로 다른 시스템·서비스가 정보를 주고받고 함께 쓰는 능력 | 다른 사업자·온프레미스와 표준 인터페이스로 연결되는가 |
| 이식성 (Portability) | 데이터와 애플리케이션을 다른 환경으로 옮길 수 있는 능력 | 데이터를 쓸 수 있는 형식으로 꺼낼 수 있는가, 애플리케이션이 특정 서비스에 묶였는가 |
| 가역성 (Reversibility) | 서비스를 끝낼 때 고객이 데이터와 애플리케이션 산출물(Application Artifacts)을 돌려받고, 사업자가 합의한 기간 뒤에 고객 데이터와 계약상 지정된 클라우드 서비스 파생 데이터(Cloud Service Derived Data)를 삭제하는 과정. 삭제 대상 파생 데이터의 범위와 보존 예외는 계약과 법적 의무로 정한다 | 종료 시 반환 형식·기간, 삭제 대상(파생 데이터 포함 범위)·삭제 확인이 계약에 있는가 |
| 가용성 | 필요할 때 쓸 수 있는 정도 | 목표 가용성(Availability Target)과 서비스 수준 계약(SLA:Service Level Agreement)이 업무 요구를 충족하는가 |
| 복원력 (Resiliency) | 장애를 견디고 회복하는 능력 | 장애 영역을 나눴는가, 복구를 시험했는가 → [Cloud Infrastructure Components 5.1 장애 영역](cloud-infrastructure-components.md#51-장애-영역) |
| 보안 | 기밀성(Confidentiality)·무결성(Integrity)·가용성의 보호 | 책임 경계별 통제가 있는가 |
| 개인정보 보호 (Privacy) | 개인정보의 적법하고 최소한의 처리 | 처리 위치·국외 이전(Cross-border Transfer)·처리 주체 역할이 정리되었는가 → [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |
| 성능 | 응답 시간·처리량(Throughput) | 지역 선택과 암호화·검사 통제가 성능 요구와 맞는가 |
| 거버넌스 | 의사결정·책임·정책의 체계 | 누가 서비스 도입을 승인하고, 조직 정책을 어떻게 강제하는가 |
| 유지보수와 버전 관리 | 사업자의 판 갱신·기능 폐기(Deprecation)·API(Application Programming Interface) 변경에 대한 대응 | 판 갱신 일정과 폐기 공지(Deprecation Notice)를 추적하는가, 판을 고정(Version Pinning)할 수 있는가 |
| 서비스 수준과 SLA | 사업자가 약속한 수준과 측정·보상 방식 | 측정 지표(Metrics)·예외·보상이 업무 영향과 맞는가. SLA는 백업이나 복구 계획을 대신하지 않는다 |
| 감사 가능성 (Auditability) | 통제와 활동을 증거로 확인할 수 있는 정도 | 필요한 로그와 보증 자료를 받을 수 있는가 → [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) |
| 규제 | 법·산업 규정·인증 요구 | 적용 법과 인증 범위가 서비스·지역과 맞는가 |
| 외부 위탁 (Outsourcing) | 운영의 일부를 사업자에게 맡김 | 위탁해도 남는 책임과 감독 방법이 정해졌는가 → [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) |

### 3.2 상호 운용성·이식성·가역성과 사업자 종속

사업자 종속(Vendor Lock-in)은 **다른 사업자나 자체 환경으로 옮기는 비용·시간·위험이 커서 사실상 바꾸기 어려운 상태**다. 사업자 고유 기능을 쓰는 것 자체가 잘못은 아니다. 문제는 그 의존을 모르고 쌓거나, 떠나야 할 때의 방법이 없는 것이다.

| 종속이 생기는 곳 | 예 | 줄이는 방법 |
|-----------------|---|------------|
| 데이터 | 사업자 고유 형식, 대량 반출 비용(Data Egress Cost), 반출 속도 | 표준 형식 보관, 정기 반출 시험, 반출 비용의 계약 확인 |
| 애플리케이션 | 사업자 고유 API·관리형 서비스에 깊이 의존 | 추상화 계층, 표준 인터페이스, 컨테이너 같은 이식 가능한 실행 단위 |
| 신원(Identity) | 사업자 신원 체계에만 있는 사용자·권한 | 조직 신원 공급자(IdP:Identity Provider) 중심의 연동 |
| 키 | 사업자 키 관리(Key Management) 서비스 밖으로 꺼낼 수 없는 키에 데이터 보호가 묶임. 다만 꺼낼 수 없는 키가 곧 종속은 아니다(대상 환경의 새 키로 데이터를 다시 암호화하거나 키 반입(BYOK:Bring Your Own Key) 구조로 바꿀 수 있다) | 키를 그대로 옮기는 것과 새 키로 재암호화(Re-encryption)하는 것을 구분해 이전 계획 수립, 키 반입·외부 키 관리(External Key Management) 선택지 검토 → [Data Protection](../data-protection/README.md) |
| 운영 지식·도구 | 사업자 고유 콘솔·도구에 맞춘 절차 | 인프라 코드와 문서화된 절차 |
| 계약 | 장기 약정(Long-term Commitment), 종료 조항(Termination Clause) 부재 | 종료·반환·삭제 조항, 종료 계획(Exit Plan) |

- 종속을 0으로 만들 수는 없다. **중요 업무부터 종료 계획(Exit Plan)을 세우고 반출을 시험**해, 바꿔야 할 때 얼마나 걸리는지 아는 상태를 목표로 한다.
- 여러 사업자를 쓰는 멀티 클라우드는 종속을 줄일 수 있지만, 사업자마다 다른 보안 기능·로그·권한 모델·공동 책임 모델을 관리해야 해 설정 오류의 위험과 운영 부담이 커진다. 각 사업자의 고유 관리형 서비스에 깊이 의존하면 여러 사업자를 써도 전환 비용(Switching Cost)은 여전히 높으므로 종속이 자동으로 줄지는 않는다.

### 3.3 기능적 보안 요구

보안 요구사항(Security Requirements)은 세 종류로 나눠 쓸 수 있다(*NIST SP 800-160 Vol. 1 Rev. 1*의 시스템 보안 엔지니어링(Systems Security Engineering) 관점을 참고한 정리이며, 모든 보안 요구에 적용되는 단일 공식 분류표는 아니다).

- **기능적 보안 요구(Functional Security Requirement)**: 시스템이 제공해야 하는 보호 기능과 정책 집행 동작(인증·인가(Authorization)·암호화·로그 기록·데이터 삭제 등).
- **비기능 보안 요구(Nonfunctional Security Requirement)**: 그 보호 기능의 강도·성능·품질·제약 조건.
- **보증 요구(Assurance Requirement)**: 요구가 충족됐는지 확인할 검증·평가 방법과 증거.

이식성·상호 운용성·가역성·데이터 위치는 그 자체로 기능 요구라기보다 **품질 속성(Quality Attribute)이나 정책 제약**이므로, 이를 실현하는 구체적인 기능 요구와 검증 기준을 따로 적는다. 시험 가능성(Testability)은 분류와 다른 문제다. 비기능 요구도 측정하고 시험할 수 있다. 클라우드에서는 사업자를 고르기 전에 이 요구를 적어 두고, 후보 서비스가 충족하는지 확인한다.

| 설계 요구 | 기능 요구의 예 | 비기능·품질 요구의 예 | 검증 방법 |
|----------|--------------|--------------------|----------|
| 이식성 | 표준 형식의 데이터 내보내기 기능 | 정해진 시간 안에 전체 데이터 이전 완료 | 실제 데이터 내보내기 시험 |
| 애플리케이션 이전(Application Migration) | 표준 런타임·컨테이너로 배포 | 다른 환경에서의 재배포 소요 시간 | 다른 환경에서 배포·실행 |
| 상호 운용성 | 조직 신원 공급자와 표준 연동 인증, 표준 API로 데이터 교환 | 시스템 간 호환 수준, 데이터 의미 보존(데이터 사전(Data Dictionary)·스키마 문서화) | 연동 시험, 이전 전후 의미·정합성 비교 |
| 가역성 | 종료 시 데이터·산출물 반환과 삭제 기능 | 반환 기간, 삭제 완료 기한 | 삭제 증적과 잔존 데이터 확인 |
| 신원 | 사용자·워크로드 인증과 권한 검사, 관리 접근의 피싱 저항 인증(Phishing-Resistant Authentication) | 인증 강도, 토큰 수명(Token Lifetime) | 설정 점검, 인증 우회 시험(Authentication Bypass Test) |
| 데이터 | 고객 관리 키(Customer-Managed Key)로 저장 시 암호화(Encryption at Rest), 분류별 접근 통제(Access Control) | 암호 강도, 보존 기간 | 암호화 설정·키 정책 확인 |
| 로그 | 관리 작업·데이터 접근 이벤트 기록과 조직 저장소로의 전송 | 보존 기간, 수집 지연(Ingestion Latency), 무결성(Integrity) | 탐지 시험, 로그 누락 점검 |
| 위치 | 허용 지역에서만 저장·처리 | 지역 제한(Region Restriction)의 적용 범위(복제본·백업·로그 포함) | 자원 목록과 조직 정책 대조 |
| 복구 | 다중 지역·별도 백업 구성 | 복구 목표 시간(RTO:Recovery Time Objective)·시점 | 정기 복구 시험 |

- 요구사항을 쓰고 시험과 잇는 방법은 [Security Requirements](../../security-fundamentals/secure-development/security-requirements.md)에 있다.

### 3.4 설계 원칙과 참조 아키텍처

아래 여덟 가지는 특정 표준이 정한 고정 목록이 아니라, 여러 보안 아키텍처 지침과 사업자 아키텍처 프레임워크의 원칙을 클라우드에 맞게 종합한 것이다.

| 원칙 | 클라우드 설계에서의 모습 |
|------|------------------------|
| 최소 권한(Least Privilege) | 사람·워크로드·서드파티 신원마다 필요한 권한만, 관리 권한은 필요한 시간만 |
| 심층 방어(Defense in Depth) | 조직 정책·신원·네트워크·데이터 암호화·로그를 겹쳐 하나가 뚫려도 다른 것이 막게 함 → [Defense in Depth](../../security-fundamentals/security-architecture/defense-in-depth.md) |
| 기본 보안 (Secure by Default) | 공개 차단·암호화·로그를 기본으로 켜고, 예외는 승인 |
| 장애 영역 분리(Fault Domain Isolation) | 계정·지역·가용 영역(Availability Zone)을 나눠 한 장애나 침해의 범위를 줄임 |
| 신원 중심(Identity-centric) | 네트워크 위치보다 신원과 정책을 경계로 → [Identity-Centric Architecture](../../security-fundamentals/security-architecture/identity-centric-architecture.md) |
| 자동화와 불변 인프라(Immutable Infrastructure) | 인프라 코드로 만들고, 실행 중 수정 대신 교체 |
| 관측 가능성(Observability) | 설계 단계에서 로그·지표·추적(Metrics·Traces)을 어디로 모을지 정함 |
| 데이터 중심 보호(Data-centric Security) | 데이터 분류(Data Classification)에 따라 위치·암호화·접근을 정함 |

| 참조 모델·프레임워크 | 성격 | 쓰임 |
|--------------------|------|------|
| CSA Enterprise Architecture | 안전한 클라우드 설계를 위한 엔터프라이즈 아키텍처 프레임워크이자 방법론. 비즈니스 운영 지원(BOSS:Business Operation Support Services), IT 운영·지원(ITOS:Information Technology Operation & Support), 기술 솔루션 서비스(TSS:Technology Solution Services), 보안·위험 관리(SRM:Security and Risk Management) 도메인으로 비즈니스·기술·운영·보안을 잇는다. 단순한 통제 목록이 아니다 | 조직 전체의 클라우드 보안 역량 지도 |
| *NIST SP 500-292* | NIST 클라우드 컴퓨팅 참조 아키텍처(행위자와 활동) | 역할과 책임의 정리 |
| *ISO/IEC 22123* 시리즈 | 용어·개념·참조 아키텍처(역할·활동·기능 구성요소) | 국제 표준 용어로 요구사항 작성 |
| 사업자 아키텍처 프레임워크 | 여러 사업자가 공개하는 설계 점검 프레임워크. 보안·신뢰성(Reliability)·성능·비용·운영 같은 축의 질문과 모범 사례(Best Practices). 축의 구성과 이름은 사업자마다 다름 | 해당 사업자 서비스로 설계할 때의 점검 |
| Secure by Design 원칙 | 제조사가 기본 보안을 책임지는 설계 원칙(Design Principles) | 사업자·SaaS(Software as a Service) 선택 기준, 자체 서비스 설계 → [Secure by Design 3.3 CISA Secure by Design 원칙](../../security-fundamentals/security-architecture/secure-by-design.md#33-cisa-secure-by-design-원칙) |

- 사업자 아키텍처 프레임워크는 그 사업자의 서비스에 맞춘 지침이다. 조직 전체의 보안·거버넌스 기준을 대신하지 않으므로, 조직의 공통 정책과 규제 요구를 상위 기준으로 두고 사업자 지침은 설계 검토와 구현의 참고로 쓴다.

### 3.5 관련 기술의 영향

| 기술 | 설계에 미치는 영향 | 관련 문서 |
|------|------------------|----------|
| 데이터 과학·머신러닝(ML:Machine Learning)·AI | 대량 데이터를 한곳에 모으고 고가 연산 자원을 쓴다. 학습 데이터(Training Data) 저장소의 접근 통제(Access Control), 모델·데이터의 출처, 외부 모델 API로 가는 데이터가 새 설계 대상이 된다 | [AI Security](../../ai-security/README.md) |
| 블록체인 | 노드를 클라우드에서 운영할 수 있지만, 같은 사업자·지역·관리 영역에 노드가 몰리면 공통 장애와 운영 통제의 집중으로 분산성(Decentralization)과 복원력이 약해질 수 있다. 서명 키(Signing Key) 보호(HSM:Hardware Security Module·다중 승인 등)와 노드 사이의 신뢰 경계(Trust Boundary)를 따로 설계한다 | [Key Management](../../security-fundamentals/cryptography/key-management.md) |
| 사물인터넷 (IoT:Internet of Things) | 많은 기기가 클라우드로 데이터를 보낸다. 기기의 대량 등록과 고유 식별, 자격 증명(Credential) 발급·갱신·폐기, 안전한 초기 설정과 단종 처리(Decommissioning), 수집 엔드포인트(Ingestion Endpoint) 보호가 필요하다 | [PKI & Certificates](../../security-fundamentals/pki-identity/pki-certificates.md) |
| 컨테이너 | 이식성을 높이지만 이미지·레지스트리·오케스트레이터·호스트 운영체제·비밀 값 관리라는 새 위험 영역(공격 표면(Attack Surface))을 만든다 | [Cloud Native Security](../cloud-native/README.md) |
| 양자 컴퓨팅 | 장기 기밀성이 필요한 데이터는 지금 저장된 암호문이 나중에 해독될 위험(Harvest Now, Decrypt Later)이 있어 키 설정(키 교환(Key Exchange)) 방식의 전환을 먼저 검토하고, 디지털 서명(Digital Signature)·인증 체계는 위험 특성이 달라 따로 계획한다. TLS(Transport Layer Security) 종단·VPN(Virtual Private Network)·API 게이트웨이·키 관리 서비스(KMS:Key Management Service)·HSM이 전환 범위에 들어가며, 사업자의 양자내성 암호(PQC:Post-Quantum Cryptography) 지원이 선택 기준이 된다. 공개키 암호(Public-Key Cryptography) 전반의 전환은 해당 영역에서 다룬다 | [PQC Security](../../pqc-security/README.md) |
| 엣지 컴퓨팅 | 처리를 사용자 가까운 소규모 시설로 옮긴다. 물리 보호가 약한 위치에 데이터와 키가 놓이므로 장치 인증, 암호화, 변조 감지(Tamper Detection), 안전한 업데이트(Secure Update), 원격 관리를 함께 설계한다 | [Network Virtualization & Edge 3.10 엣지 네트워크](../../security-fundamentals/network-security/network-virtualization-edge.md#310-엣지-네트워크) |
| 기밀 컴퓨팅 | 사용 중 데이터를 호스트로부터 보호하는 선택지가 생긴다. 원격 증명(Remote Attestation)의 검증 주체(Verifier), 허용할 측정값 정책(Reference Value Policy), 증명 실패 시 키를 내주지 않는 조건, 비용·성능과 호환성을 설계에 넣는다 | [Virtualization Security 3.4 하드웨어 기반 보호](virtualization-security.md#34-하드웨어-기반-보호) |

### 3.6 비용·편익 판단

클라우드 도입과 보안 통제(Security Control)는 비용과 편익을 함께 보고 결정한다.

| 방법 | 내용 | 주의할 점 |
|------|------|----------|
| 비용·편익 분석 (CBA:Cost-Benefit Analysis) | 선택지마다 비용(도입·운영·종료)과 편익(운영 부담 감소·확장성·위험 감소(Risk Mitigation))을 나열해 비교 | 종료 비용과 데이터 반출 비용을 빠뜨리기 쉽다 |
| 투자 수익률 (ROI:Return On Investment) | (편익 − 비용) ÷ 비용. 같은 기간·같은 기준으로 선택지를 비교 | 보안 통제의 편익은 "생기지 않은 손실"이라 추정이 필요하다 |
| 총소유비용 (TCO:Total Cost of Ownership) | 일정 기간의 전체 비용(사용료·인력·도구·교육·이전·종료) | 자체 시설과 비교할 때 시설·전력·인력 비용을 같은 범위로 맞춘다 |

- 보안 통제의 경제적 편익은 **통제 전후의 예상 손실 감소액**으로 추정할 수 있다. 정량적 위험 평가(Quantitative Risk Assessment)가 가능한 경우 연간 예상 손실(ALE:Annualized Loss Expectancy) 같은 지표로 통제 전후를 비교한다. 다만 연간 예상 손실은 모든 위험 평가에 쓰는 필수 지표가 아니고, 확률과 손실액은 추정치라 불확실성이 있으며, 평판·법률·생명·안전 같은 비금전적 손실은 수익률에 다 담기지 않는다 → [Risk Assessment 5.3 고전적 정량 지표: ALE](../../security-fundamentals/threat-modeling/risk-assessment.md#53-고전적-정량-지표-ale)
- 업무 영향 분석의 결과(중단 시 영향, 복구 목표)는 복원력 설계에 얼마를 쓸지 정하는 근거가 된다. 일반적인 경향으로 복구 목표 시간(RTO)이 짧을수록 상시 대기 환경(Hot Standby), 지속 복제(Continuous Replication), 자동 전환(Automatic Failover), 복구 자동화의 비용이 커진다. 목표를 꼭 여러 지역 배치로 달성해야 하는 것은 아니며, 단일 지역 안의 장애 격리 등 서비스 특성에 맞는 방법이 있을 수 있다 → [Recovery Strategies 2.1 목표와 비용의 균형](../../security-fundamentals/business-continuity/recovery-strategies.md#21-목표와-비용의-균형)
- 클라우드는 큰 초기 투자를 사용량 기반 운영비(OpEx:Operating Expenditure)로 바꿀 수 있지만 모든 비용이 변동비(Variable Cost)가 되는 것은 아니다(예약·약정(Reservations·Commitments), 최소 사용량, 라이선스, 전용 인프라, 네트워크·데이터 반출 비용). 사용량 통제가 없으면 자동 확장(Auto Scaling)·대량 전송·과도한 로그 보존으로 비용이 예측보다 커진다. 비용 경보(Cost Alert)와 확장 상한은 보안 통제이기도 하다 → [Cloud Threats & Risks 3.5 자원 남용과 서비스 거부](cloud-threats-risks.md#35-자원-남용과-서비스-거부)

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 보안을 서비스 선택 후에 검토 | 필요한 보안 기능(고객 관리 키, 로그 반출(Log Export), 지역 제한)이 없는 서비스에 묶임 | 기능·비기능·보증 요구를 선택 전에 쓰고 후보를 대조 → [3.3 기능적 보안 요구](#33-기능적-보안-요구) |
| 종료 계획 없이 사업자 고유 기능에 깊이 의존 | 사업자 장애·정책 변경·계약 분쟁 때 옮길 수 없음 | 중요 업무의 종료 계획, 정기 반출 시험 |
| 가역성 조항 없는 계약 | 종료 시 데이터 반환 형식·기간·삭제 확인이 없음 | 반환·삭제·삭제 확인 조항 |
| 여러 지역 배치로 복원력만 봄 | 데이터가 여러 관할에 놓이고 비용 증가 | 허용 지역 정책, 관할 검토, 비용·편익 비교 |
| 사업자 아키텍처 프레임워크를 조직 기준으로 그대로 씀 | 다른 사업자·조직 요구와 어긋남 | 조직 정책을 상위 기준으로 두고 사업자 지침은 구현 참고로 사용 |
| SLA를 백업·복구 계획으로 여김 | 사업자 장애·고객 실수에 복구 수단 없음 | 별도 백업과 복구 시험 |
| 멀티 클라우드를 보안 대책으로만 봄 | 사업자마다 다른 권한·로그 모델로 설정 오류 증가 | 공통 정책·중앙 로그·사업자별 기준선(Baseline) |
| 보안 통제를 비용으로만 판단 | 예상 손실 감소가 의사결정에 반영되지 않음 | 정량화할 수 있으면 위험 평가 지표로 편익을 추정하고, 비금전적 편익은 따로 기술 |
| 새 기술(AI·엣지·IoT)을 기존 설계에 그대로 얹음 | 데이터 집중·물리 노출·기기 신원 같은 새 위험을 놓침 | 기술별 영향 검토 → [3.5 관련 기술의 영향](#35-관련-기술의-영향) |

### 4.1 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 웹 서비스를 관리형 서비스로 만들지 컨테이너로 만들지는 운영 부담과 이식성의 맞교환이다. 설계 검토에서 보안 요구사항과 종료 계획을 함께 본다 → [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md) |
| 5G | 통신 사업자는 망 기능(NF:Network Function)을 자체 클라우드·퍼블릭 클라우드·엣지에 나눠 배치하며, 관할·가용성·사업자 종속을 함께 설계한다 → [5G Security](../../5g-security/README.md) |
| AI | 학습·추론(Inference) 플랫폼의 선택은 데이터 위치, 외부 모델 API로 가는 데이터, 고가 연산 자원의 비용을 함께 정한다 → [AI Security](../../ai-security/README.md) |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 상호 운용성과 이식성의 측면

*ISO/IEC 19941-1*은 상호 운용성과 이식성을 별개이면서 서로 보완하는 개념으로 다루고, 각각을 여러 측면(facet)으로 나눠 본다. 상호 운용성은 다섯 측면, 데이터 이식성(Data Portability)은 세 측면이며, 애플리케이션 이식성(Application Portability)은 서비스 유형과 정책 측면으로 따로 본다. 아래는 공개 요약 수준의 재구성이다.

| 구분 | 측면 | 뜻 |
|------|------|---|
| 상호 운용성 | 전송 | 데이터를 주고받는 통신 수단이 맞는가 |
| | 구문 | 데이터 형식과 구조를 서로 해석할 수 있는가 |
| | 의미 데이터(Semantic Data) | 데이터의 의미를 같게 이해하는가 |
| | 동작 | 기대하는 동작 결과가 같은가 |
| | 정책 | 법·조직 정책·보안 정책(Security Policy)이 함께 쓰는 것을 허용하는가 |
| 데이터 이식성 | 구문·의미·정책 | 데이터를 다른 환경에서 형식·의미·정책 면에서 쓸 수 있는가 |
| 애플리케이션 이식성 | 서비스 유형별 기능과 정책 | IaaS(Infrastructure as a Service)에서는 가상 머신(VM:Virtual Machine)·운영체제·네트워크·저장 의존, PaaS(Platform as a Service)에서는 런타임·미들웨어·관리형 서비스·API 의존, 애플리케이션 기능(SaaS)에서는 기능과 데이터·구성의 이전 가능성을 보고, 법·규정·계약·조직 정책 측면을 함께 본다 |

- 이식성과 상호 운용성은 같은 말이 아니다. 데이터를 꺼낼 수 있어도(이식성) 다른 서비스가 그 의미를 같게 해석하지 못하면(의미 상호 운용성(Semantic Interoperability)) 실제로 옮겨 쓰기 어렵다.

### 5.2 설계 검토 질문

| 영역 | 질문 |
|------|------|
| 책임 | 이 서비스의 책임 모델을 통제 활동 단위로 정리했는가 |
| 위치 | 원본·복제본·백업·로그의 지역이 허용 범위 안인가 |
| 계정 | 환경·업무별 계정 분리와 상위 조직 정책이 있는가 |
| 신원 | 조직 신원 공급자 연동, 장기 키 없는 워크로드 신원(Workload Identity), 최고 권한 계정 보호가 있는가 |
| 데이터 | 분류에 맞는 암호화와 키 관리 방식, 공개 차단이 있는가 |
| 로그 | 관리·데이터 접근 로그가 별도 보안 계정으로 모이는가 |
| 복원력 | 장애 영역별 대비와 복구 시험 계획이 있는가 |
| 종속 | 종료 계획과 반출 시험, 계약상 반환·삭제 조항이 있는가 |
| 비용 | 비용·편익 비교에 종료·반출 비용이 들어갔는가, 비용 경보가 있는가 |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *ISO/IEC 19941-1* | 상호 운용성·이식성의 개요·용어·개념 |
| *ISO/IEC 19086* 시리즈 | 서비스 수준 계약의 개요·개념, 측정 지표 모델(Metric Model), 핵심 적합성 요구(Core Conformance Requirements), 보안·개인정보 보호 구성요소(Components of Security and of Protection of PII). 모든 서비스에 하나의 SLA 구조나 필수 목표 목록을 강제하지 않는다 |
| *ISO/IEC 22123* 시리즈 | 가역성 등 클라우드 용어와 참조 아키텍처 |
| *NIST SP 500-292* | 클라우드 참조 아키텍처 |
| *NIST SP 800-144* | 퍼블릭 클라우드 도입 시 보안·개인정보 고려사항 |
| *NIST SP 800-160 Vol. 1 Rev. 1* | 보안 요구의 기능·비기능·보증 구분 |
| CSA Enterprise Architecture | 클라우드 보안 엔터프라이즈 아키텍처 프레임워크 |
| CISA Secure by Design | 기본 보안과 제조사 책임 원칙 |

## 관련 문서

- 이전: [Cloud Threats & Risks](cloud-threats-risks.md)
- 보안 아키텍처 일반: [Security Architecture Fundamentals](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md)
- 업무 영향 분석: [Business Impact Analysis](../../security-fundamentals/business-continuity/business-impact-analysis.md)
- 로드맵: [Cloud Security Fundamentals](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *ISO/IEC 19941-1* | 상호 운용성·이식성의 측면 (유료 표준이라 공개 요약 수준) |
| *ISO/IEC 19086* 시리즈 | 서비스 수준 계약 |
| *ISO/IEC 22123* 시리즈 | 가역성 등 용어 |
| *NIST SP 500-292*, *NIST SP 800-144* | 참조 아키텍처, 도입 고려사항 |
| *NIST SP 800-160 Vol. 1 Rev. 1* | 보안 요구의 구분 |
| CSA Enterprise Architecture, CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 설계 프레임워크와 관점 |
| CISA Secure by Design | 설계 원칙 |

- 고려사항 표, 종속 표, 요구·검증 표, 원칙 표, 기술 영향 표, 검토 질문은 위 자료와 일반적인 클라우드 설계 관행을 바탕으로 이 지식베이스가 재구성한 해설이다.
