# Domain 3. Security Architecture and Engineering

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=미국 연방 정보처리 표준, ISO/IEC=국제표준화기구·국제전기기술위원회, IEEE=전기전자기술자협회

ISC2 CISSP 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **어떤 원칙과 모델로 시스템을 설계하고, 그 설계가 구성요소·암호·시설의 어디에서 깨질 수 있으며, 요구사항부터 폐기까지 시스템의 수명 전체에서 보안을 어떻게 유지하는가**를 다룬다.
지식베이스에서는 [Security Architecture](../../security-fundamentals/security-architecture/README.md)가 설계 원칙과 아키텍처를, [Cryptography](../../security-fundamentals/cryptography/README.md)가 암호 솔루션과 암호 공격을, [Physical Security](../../security-fundamentals/physical-security/README.md)가 시설 설계와 시설 통제를 다룬다. 보안 모델은 [Access Control](../../security-fundamentals/access-control/README.md), 수명주기 활동은 [Secure Development](../../security-fundamentals/secure-development/README.md), 가상화·엣지 구성은 [Network Security](../../security-fundamentals/network-security/README.md)에서 이어진다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    L["3.10 수명주기<br>요구→설계→폐기"] --> P["3.1 설계 원칙"]
    P --> M["3.2 보안 모델"]
    P --> C["3.3 통제 선택<br>요구사항 기반"]
    M --> C
    C --> S["3.4 시스템<br>보안 기능"]
    C --> V["3.5 구성요소별<br>취약점 평가"]
    C --> K["3.6 암호<br>솔루션"]
    K --> A["3.7 암호 해독<br>공격"]
    A --> V
    P --> F["3.8 시설<br>설계 원칙"]
    F --> FC["3.9 시설<br>보안 통제"]
```

3.10의 정보 시스템 수명주기는 이해관계자 요구에서 시작해 폐기까지 이어지는 틀이고, 그 안에서 3.1의 설계 원칙이 모든 결정의 기준이 된다. 원칙은 3.2의 보안 모델로 형식화되고, 시스템 보안 요구사항(Security Requirements)과 함께 3.3의 통제 선택으로 이어진다. 고른 통제는 3.4의 시스템 보안 기능(메모리 보호, 하드웨어 신뢰점, 암호화)과 3.6의 암호 솔루션으로 구현되며, 3.5는 클라이언트·서버·클라우드·IoT 같은 구성요소 유형별로 그 설계가 어디서 약한지 평가한다. 3.7의 암호 해독 공격은 암호 솔루션을 노리는 방법이자 3.5에서 암호 시스템을 평가할 때의 관점이다. 같은 설계 원칙을 물리 공간에 적용한 것이 3.8의 시설 설계 원칙이고, 3.9는 그 원칙을 배선실·서버실·전원·화재 같은 개별 시설 통제로 구체화한다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 3.1 Research, implement and manage engineering processes using secure design principles

보안 설계 원칙을 엔지니어링 과정에 넣고 유지하는 목표다. 원칙은 제품 목록이 아니라 "무엇이 보장되어야 하는가"에서 출발해 구조를 정하는 기준이며, 사람뿐 아니라 서비스 계정(Service Account)·파이프라인·클라우드 자원에도 적용한다. 원칙끼리는 부딪힐 수 있으므로(안전한 기본값(Fail-safe Defaults)과 가용성(Availability), 단순성과 심층 방어(Defense in Depth) 등) 어떻게 정리했는지를 설계 결정 기록에 남긴다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.1.1 Threat modeling | 설계를 보고 "무엇이 잘못될 수 있는가"를 미리 찾는 활동이다. 데이터 흐름도(DFD(Data Flow Diagram))와 자산·신뢰 경계(Trust Boundary)를 그리고, 그 위에서 위협과 대응 결정, 분석의 전제가 된 가정을 기록한다. 코드를 고치는 것보다 설계에서 고치는 편이 싸다 | [Threat Modeling Fundamentals](../../security-fundamentals/threat-modeling/threat-modeling-fundamentals.md), [3.4 신뢰 경계 찾기](../../security-fundamentals/threat-modeling/threat-modeling-fundamentals.md#34-신뢰-경계-찾기), [Threat Modeling](../../security-fundamentals/threat-modeling/README.md) |
| 3.1.2 Least privilege | 필요한 권한만, 필요한 동안만 준다. 공격을 막기보다 계정·프로그램이 뚫렸을 때 피해 반경(Blast Radius)을 줄이는 통제이며, 상시 권한 대신 필요할 때만 주는 JIT(Just-In-Time) 권한은 특권 권한에 특히 효과적이다 | [Least Privilege 2.1 왜 필요한가 — 피해 반경 줄이기](../../security-fundamentals/access-control/least-privilege.md#21-왜-필요한가--피해-반경-줄이기), [Security Architecture Fundamentals 3.2 설계 원칙의 현대적 해석](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#32-설계-원칙의-현대적-해석) |
| 3.1.3 Defense in depth | 서로 다른 종류의 통제를 여러 겹 두어 한 겹이 실패해도 다음 겹이 막거나 늦추거나 드러내게 한다. 겹의 수보다 겹이 서로 다른 방식으로 실패하는지가 중요하고, 모든 겹이 함께 무너지는 단일 실패 지점(SPOF(Single Point of Failure))을 찾아 없앤다 | [Defense in Depth 3.3 통제 종류의 다양성](../../security-fundamentals/security-architecture/defense-in-depth.md#33-통제-종류의-다양성), [3.5 단일 실패 지점 제거](../../security-fundamentals/security-architecture/defense-in-depth.md#35-단일-실패-지점-제거) |
| 3.1.4 Secure defaults | 처음 설치한 상태가 안전한 상태여야 한다. 장비마다 고유한 초기 비밀번호, 관리 인터페이스 외부 비노출, 암호화 프로토콜 기본 사용, 새 저장소 비공개 생성이 예다. 접근 판단의 기본값을 거부로 두는 안전한 기본값은 이보다 좁은 원칙이다 | [Secure by Design 3.1 기본 보안 설정](../../security-fundamentals/security-architecture/secure-by-design.md#31-기본-보안-설정), [Security Architecture Fundamentals 3.2 설계 원칙의 현대적 해석](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#32-설계-원칙의-현대적-해석) |
| 3.1.5 Fail securely | 구성요소가 멈출 때 어느 쪽으로 실패할지(판단 불가 시 거부하는 fail-closed, 제한된 범위로 허용하는 fail-open, 기능 축소)를 자원 중요도별로 미리 정하고 장애 시험으로 확인한다. 출입문의 fail-safe·fail-secure는 전원 상실 시 잠금 상태를 가리키는 다른 용어이며, 안전한 기본값과도 구분한다 | [Resilience & Recovery 3.5 장애 시 안전한 동작](../../security-fundamentals/security-architecture/resilience-recovery.md#35-장애-시-안전한-동작), [Security Architecture Fundamentals 3.3 원칙끼리 충돌할 때](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#33-원칙끼리-충돌할-때), [Perimeter & Internal Controls 3.6 출입문의 전원 상실 시 동작](../../security-fundamentals/physical-security/perimeter-internal-controls.md#36-출입문의-전원-상실-시-동작) |
| 3.1.6 Segregation of Duties (SoD) | 최소 권한이 개별 권한의 크기를 본다면 직무 분리(SoD)는 권한의 조합을 본다. 거래 생성과 승인, 시스템 변경과 감사 로그 삭제처럼 한 사람이 가지면 혼자 부정을 완결할 수 있는 조합을 미리 목록으로 정하고 역할 배정 때 확인한다 | [Least Privilege 5.3 직무 분리와의 관계 — 위험한 조합](../../security-fundamentals/access-control/least-privilege.md#53-직무-분리와의-관계--위험한-조합), [RBAC 2.4 직무 분리 제약](../../security-fundamentals/access-control/rbac.md#24-직무-분리-제약) |
| 3.1.7 Keep it simple and small | 보안 장치는 작고 단순해야 검증할 수 있다(Economy of Mechanism). 인증·인가(Authorization)·암호처럼 틀리기 쉬운 기능은 검증된 공통 구성요소로 모으고, 쓰지 않는 기능·포트·계정을 없애 공격 표면(Attack Surface)을 줄인다 | [Security Architecture Fundamentals 3.2 설계 원칙의 현대적 해석](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#32-설계-원칙의-현대적-해석), [Access Control Fundamentals 5.1 Saltzer·Schroeder 설계 원칙](../../security-fundamentals/access-control/access-control-fundamentals.md#51-saltzerschroeder-설계-원칙), [Secure by Design 3.2 공격 표면 축소](../../security-fundamentals/security-architecture/secure-by-design.md#32-공격-표면-축소) |
| 3.1.8 Zero trust or trust but verify | Zero Trust는 침해를 전제로 네트워크 위치나 자산 소유를 근거로 한 암묵적 신뢰를 두지 않는다. 자원과의 세션을 맺기 전에 사용자와 기기를 인증·인가하고, 접근 중에도 신원(Identity)·기기 상태·맥락을 동적 정책으로 계속 평가한다. 요청마다 같은 방식으로 다시 인증한다는 뜻은 아니다. Outline이 함께 적은 trust but verify는 신뢰를 전제로 하더라도 검증으로 확인해야 한다는 일반 원칙이다 | [Zero Trust 2.2 기본 생각: 침해를 전제로 한다](../../security-fundamentals/security-architecture/zero-trust.md#22-기본-생각-침해를-전제로-한다), [2.3 NIST SP 800-207의 원칙](../../security-fundamentals/security-architecture/zero-trust.md#23-nist-sp-800-207의-원칙) |
| 3.1.9 Privacy by design | 개인정보 보호를 나중에 덧붙이지 않고 설계 단계부터 넣는다. 사용자가 아무것도 하지 않아도 보호되는 기본 설정, 수집 최소화, 분석에는 식별자를 뺀 데이터 사용이 예이며, 보안 요구사항과 함께 도출하면 비용이 줄어든다 | [Privacy 3.7 Privacy by Design과 기본 설정](../../security-fundamentals/governance-risk-compliance/privacy.md#37-privacy-by-design과-기본-설정), [5.2 Privacy by Design의 7원칙](../../security-fundamentals/governance-risk-compliance/privacy.md#52-privacy-by-design의-7원칙) |
| 3.1.10 Shared responsibility | 클라우드 사업자는 계약된 서비스 범위의 기반 시설과 관리형 구성요소를, 고객은 자기가 관리하는 구성·애플리케이션·데이터·계정을 책임진다. 경계는 서비스 모델 구분만이 아니라 개별 서비스의 책임 모델과 계약으로 확인하며, 사업자 인증만 보고 고객 몫 통제를 생략하는 것이 흔한 공백이다 | [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud), [Control Frameworks 4. 보안 관점](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#4-보안-관점-security-relevance), [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md) |
| 3.1.11 Secure access service edge | SASE(Secure Access Service Edge)는 네트워크 보안 기능과 SD-WAN(Software-Defined Wide Area Network)을 클라우드 서비스로 묶는 업계 아키텍처 용어다. 독립된 프로토콜 표준이 아니고 구성 요소가 사업자마다 달라 실제 포함 기능을 확인한다. 대표적 사용처는 지점에서 클라우드로 바로 나가는 흐름의 검사를 클라우드 쪽이 맡는 것이며, 원격 사용자 접근은 구성 요소의 하나인 ZTNA(Zero Trust Network Access)가 맡으며, ZTNA 자체가 SASE는 아니다 | [Network Virtualization & Edge 3.6 SD-WAN](../../security-fundamentals/network-security/network-virtualization-edge.md#36-sd-wan), [Data Protection Technologies 3.3 CASB](../../security-fundamentals/asset-data-security/data-protection-technologies.md#33-casb) |

### 3.2 Understand the fundamental concepts of security models (e.g., Biba, Star Model, Bell-LaPadula)

보안 모델은 "누가 무엇에 어떻게 접근해도 되는가"라는 정책을 주체·객체·규칙으로 형식화해, 시스템이 그 정책을 지키는지 따져 볼 수 있게 하는 틀이다. 강제적 접근 통제(MAC(Mandatory Access Control))의 고전 모델인 Bell-LaPadula는 기밀성(Confidentiality)을, Biba는 무결성(Integrity)을 지키는 읽기·쓰기 규칙을 정하며, 상업 환경에서는 인증된 절차로만 데이터를 바꾸고 업무를 나누는 Clark-Wilson이 쓰인다. Star Model이라는 이름의 독립 모델은 Outline에 정의되어 있지 않으며, 이름이 비슷한 별표 규칙(`*-Property`, `*-Integrity Property`)은 위 두 모델의 규칙이다. 모델은 허용된 경로만 통제하므로, 자원 사용량·타이밍으로 새는 은닉 채널(Covert Channel)은 따로 분석해야 한다.

관련 문서: [DAC & MAC 3.4 고전 MAC 모델 — 기밀성과 무결성](../../security-fundamentals/access-control/dac-mac.md#34-고전-mac-모델--기밀성과-무결성), [5.1 Bell-LaPadula와 Biba의 규칙](../../security-fundamentals/access-control/dac-mac.md#51-bell-lapadula와-biba의-규칙), [RBAC 2.4 직무 분리 제약](../../security-fundamentals/access-control/rbac.md#24-직무-분리-제약)

### 3.3 Select controls based upon systems security requirements

통제는 제품 목록이 아니라 시스템의 보안 요구사항(Security Requirements)에서 고른다. 요구사항은 업무·위험 평가(Risk Assessment)·법·조직 표준에서 나오며, 시스템이 해야 하는 보안 동작(기능 요구사항)과 그 동작을 얼마나 믿어야 하는가(보증 요구사항)로 나눠 검증 가능한 문장으로 쓴다. 통제 카탈로그·프레임워크에서 기준선(Baseline)을 고른 뒤 범위 지정(Scoping)과 조정(Tailoring)으로 시스템에 맞추고, 요구사항 → 통제 → 구성요소를 잇는 통제 매핑표로 빠진 요구와 근거 없는 통제를 찾는다. 기준선에서 빼거나 조정한 통제는 그 근거와 보완 통제(Compensating Control)를 기록하며, 법·규제·정책이 요구하는 통제는 임의로 뺄 수 없다. 해당 기능이 없어 통제가 적용되지 않는다고 판단하는 것은 위험 수용(Risk Acceptance)이 아니다. 조정 뒤에도 잔여 위험(Residual Risk)이 남으면 권한 있는 책임자가 위험 평가를 근거로 수용할지 추가로 대응할지 결정한다.

관련 문서: [Security Architecture Fundamentals 3.1 보안 요구사항에서 출발한다](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#31-보안-요구사항에서-출발한다), [3.6 아키텍처 산출물](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#36-아키텍처-산출물), [Data Lifecycle & States 3.8 기준 선택과 범위 지정·조정](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#38-기준-선택과-범위-지정조정), [Control Frameworks 3.6 프레임워크 매핑과 선택](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#36-프레임워크-매핑과-선택), [Security Requirements 3.2 요구사항 도출 절차](../../security-fundamentals/secure-development/security-requirements.md#32-요구사항-도출-절차)

### 3.4 Understand security capabilities of Information Systems (IS) (e.g., memory protection, Trusted Platform Module (TPM), encryption/decryption)

정보 시스템(IS(Information Systems))의 하드웨어와 운영체제가 기본으로 제공하는 보안 기능을 이해하는 목표다. 메모리 보호는 프로세스마다 주소 공간을 나눠 한 프로세스가 다른 프로세스나 커널의 메모리를 읽거나 쓰지 못하게 하는 기능이며, 주소 공간 무작위화(ASLR(Address Space Layout Randomization))·실행 불가 스택 같은 플랫폼 완화 기능은 메모리 결함의 악용을 어렵게 할 뿐 결함을 없애지는 않는다. TPM(Trusted Platform Module)은 하드웨어에 묶인 키와 플랫폼 측정값으로 기기 신원과 원격 증명(Attestation)의 근거를 주지만, TPM이 있다고 기기 전체가 안전한 것은 아니며 측정 체인과 검증 절차가 신뢰를 결정한다. 암호화·복호화 기능은 키를 하드웨어 보안 모듈(HSM(Hardware Security Module))이나 키 관리 서비스(KMS(Key Management Service)) 안에 두고 연산만 제공하는 구조, 사용 중 데이터를 하드웨어 기반 신뢰 실행 환경(TEE(Trusted Execution Environment))에서 처리하는 기밀 컴퓨팅(Confidential Computing), 부팅 구성요소를 검증하는 보안 부팅과 함께 본다.

관련 문서: 프로세스별 주소 공간 분리는 이 페이지에서 설명. 메모리 안전 언어와 플랫폼 완화 기능은 [Secure Coding 3.6 메모리 안전](../../security-fundamentals/secure-development/secure-coding.md#36-메모리-안전), [Identity-Centric Architecture 3.5 기기 신뢰](../../security-fundamentals/security-architecture/identity-centric-architecture.md#35-기기-신뢰), [Key Management 3.2 HSM과 KMS](../../security-fundamentals/cryptography/key-management.md#32-hsm과-kms), [Data Lifecycle & States 3.7 사용 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#37-사용-중-데이터), [Physical Security Fundamentals 2.2 물리 접근은 논리 통제를 우회한다](../../security-fundamentals/physical-security/physical-security-fundamentals.md#22-물리-접근은-논리-통제를-우회한다)

### 3.5 Assess and mitigate the vulnerabilities of security architectures, designs, and solution elements

같은 원칙도 구성요소 유형마다 약한 곳이 다르다. 이 목표는 클라이언트·서버·데이터베이스부터 클라우드·컨테이너·IoT·엣지까지 유형별로 신뢰 경계, 권한, 격리, 갱신 경로가 어디서 무너지는지 평가하고 완화하는 일이다. 평가는 "이 구성요소가 침해되면 공격자는 무엇에 닿는가"라는 피해 반경 질문에서 시작한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.5.1 Client-based systems | 네트워크에 붙은 단말은 마지막 방어선이다. 호스트 방화벽(Firewall), 허용 목록(Allowlist), 악성코드 방지, 단말 탐지·대응(EDR(Endpoint Detection and Response)), 기기 구성 기준을 쓰고, 사용자 계정에서 관리자 권한을 빼는 것이 기본이다 | [Network Access Control & Endpoint Security 3.7 호스트 기반 통제](../../security-fundamentals/network-security/network-access-control.md#37-호스트-기반-통제) |
| 3.5.2 Server-based systems | 서버는 쓰지 않는 서비스·포트·디버그 기능을 끄고 관리자 권한 없이 실행해 공격 표면을 줄인다. 실행할 프로그램이 정해져 있어 허용 목록이 잘 맞고, 패치와 구성 기준의 차이를 계속 확인한다 | [Secure by Design 3.2 공격 표면 축소](../../security-fundamentals/security-architecture/secure-by-design.md#32-공격-표면-축소), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Security Architecture in Practice 3.1 Web·API](../../security-fundamentals/security-architecture/security-architecture-in-practice.md#31-webapi) |
| 3.5.3 Database systems | 개별로는 덜 민감한 정보를 모으면 새 민감 정보가 드러나는 집적(Aggregation)과, 허용된 데이터에서 허용되지 않은 정보를 끌어내는 추론(Inference)이 데이터베이스 고유의 위험이다. 행 수준 보안을 쓸 때는 애플리케이션 연결 계정이 그 정책을 우회하는 권한을 갖지 않게 하고, 질의는 매개변수화한다 | [Data Classification & Handling 3.7 집적과 재분류](../../security-fundamentals/asset-data-security/data-classification.md#37-집적과-재분류), [Authorization Attacks 6.3 데이터 접근 계층에서 막기](../../security-fundamentals/access-control/authorization-attacks.md#63-데이터-접근-계층에서-막기), [Injection 3.1 SQL Injection](../../security-fundamentals/web-app-security/injection.md#31-sql-injection) |
| 3.5.4 Cryptographic systems | 암호 시스템의 사고는 알고리즘보다 사용 방식에서 자주 난다. 직접 설계, 폐기된 알고리즘, Nonce 재사용 같은 잘못된 모드·파라미터, 예측 가능한 난수, 키 하드코딩, 인증서·서명 검증 누락을 점검하고, 암호 모듈은 *FIPS 140-3* 검증 인증서가 유효한지, 검증된 모듈 경계·버전과 운영 환경이 실제와 같은지, 모듈 보안 정책(Security Policy)의 구성·초기화 조건을 따랐는지, Approved mode가 실제로 동작하는지 확인한다. 검증 모듈 사용, 검증 조건대로의 배포, Approved mode 운영은 서로 다르다 | [Cryptography Overview 3.3 암호 사용에서 반복되는 실패 유형](../../security-fundamentals/cryptography/cryptography-overview.md#33-암호-사용에서-반복되는-실패-유형), [Key Management 3.5 암호 모듈 검증 — "FIPS 인증"이 뜻하는 것](../../security-fundamentals/cryptography/key-management.md#35-암호-모듈-검증--fips-인증이-뜻하는-것) |
| 3.5.5 Industrial Control Systems (ICS) | 산업 제어 시스템(ICS)은 물리 공정을 감시·제어하므로 인명 안전·물리 설비 보호와 공정의 가용성(Availability)·무결성이 기밀성보다 앞서는 경우가 많다. 장비 수명이 길고, 제조사 패치가 늦게 나오며, 공정 중단 위험과 호환성·안전성 검증 부담 때문에 패치와 재부팅이 늦어지므로, 업무망과의 분리, 원격 접근을 하나의 관문으로 모으고 세션을 기록하는 방식, 변경 전 시험이 주된 완화책이다 | 이 페이지에서 설명. 원격 접근 관문은 [PAM 3.6 어디에 쓰이는가](../../security-fundamentals/access-control/pam.md#36-어디에-쓰이는가), 망 분리는 [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md) |
| 3.5.6 Cloud-based systems (e.g., Software as a Service (SaaS), Infrastructure as a Service (IaaS), Platform as a Service (PaaS)) | 클라우드에서는 네트워크 위치보다 계정 경계와 사용자·워크로드 신원(Workload Identity)이 핵심 통제 경계다. 서비스 모델(SaaS·IaaS·PaaS)에 따라 고객 책임 범위가 달라지며, 장기 접근 키, 공개 저장소, 상시 관리자 역할, 같은 계정에 있는 로그·백업이 대표적인 빈틈이다 | [Security Architecture in Practice 3.2 Cloud](../../security-fundamentals/security-architecture/security-architecture-in-practice.md#32-cloud), [Cloud Security](../../cloud-security/README.md), [Cloud Computing Concepts](../../cloud-security/fundamentals/cloud-computing-concepts.md), [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md) |
| 3.5.7 Distributed systems | 여러 노드가 네트워크로 협력하는 시스템은 노드끼리 서로를 인증하고 메시지 무결성을 지켜야 하며, 한 노드의 침해가 다른 노드로 번지지 않게 권한을 나눈다. 일부 노드의 장애·지연과 권한 데이터의 복제 지연 때문에 오래된 판단이 쓰일 수 있으므로, 장애 시 동작과 판단 결과의 최신성을 설계에서 정한다 | 이 페이지에서 설명. 노드 간 인증은 [Workload Identity 3.5 mTLS — 서비스끼리 인증서로 확인](../../security-fundamentals/pki-identity/workload-identity.md#35-mtls--서비스끼리-인증서로-확인), 권한 데이터의 최신성은 [ReBAC 3.3 일관성 — "새로운 적" 문제](../../security-fundamentals/access-control/rebac.md#33-일관성--새로운-적-문제) |
| 3.5.8 Internet of Things (IoT) | IoT(Internet of Things) 기기는 같은 기본 비밀번호, 갱신이 어려운 펌웨어, 근거리 무선 프로토콜의 약한 페어링·공개된 기본 키가 흔한 약점이다. 기기별 고유 자격 증명(Credential), 펌웨어 갱신, 업무망과 분리된 별도 망, 자산 목록(Asset Inventory) 등록으로 완화한다 | [Wireless & Mobile Network Security 3.6 근거리 무선](../../security-fundamentals/network-security/wireless-security.md#36-근거리-무선), [Secure by Design 3.1 기본 보안 설정](../../security-fundamentals/security-architecture/secure-by-design.md#31-기본-보안-설정) |
| 3.5.9 Microservices (e.g., application programming interface (API)) | 서비스가 API(Application Programming Interface)로 서로 호출하므로 게이트웨이 한 번의 검사로 끝내지 않고 각 서비스가 자기 자원 접근을 다시 판단한다(완전 중재(Complete Mediation)). 객체·속성·기능 수준 인가 결함, 관리되지 않는 API, 장기 API 키가 대표 위험이며 서비스 간에는 TLS(Transport Layer Security)로 양쪽이 서로 인증하는 mTLS(mutual TLS)와 워크로드 신원을 쓴다 | [API Security](../../security-fundamentals/web-app-security/api-security.md), [Workload Identity 3.5 mTLS — 서비스끼리 인증서로 확인](../../security-fundamentals/pki-identity/workload-identity.md#35-mtls--서비스끼리-인증서로-확인), [Security Architecture in Practice 3.1 Web·API](../../security-fundamentals/security-architecture/security-architecture-in-practice.md#31-webapi) |
| 3.5.10 Containerization | 컨테이너는 호스트 커널을 공유해 가상 머신보다 격리 수준이 낮을 수 있고, 커널·호스트 구성요소의 취약점이나 컨테이너 탈출(Container Escape)이 생기면 같은 호스트의 다른 컨테이너까지 영향을 받을 수 있다. 워크로드마다 별도 Service Account와 최소 권한, 토큰 자동 마운트 해제, root가 아닌 실행과 capability 최소화, 특권 컨테이너 금지, 네트워크 정책과 Admission 정책을 함께 둔다 | [Workload Identity 3.2 Kubernetes Service Account](../../security-fundamentals/pki-identity/workload-identity.md#32-kubernetes-service-account), [Access Control in Practice 3.2 Kubernetes](../../security-fundamentals/access-control/access-control-in-practice.md#32-kubernetes), [Network Segmentation 5.3 Kubernetes 네트워크 정책의 동작](../../security-fundamentals/security-architecture/network-segmentation.md#53-kubernetes-네트워크-정책의-동작) |
| 3.5.11 Serverless | 사업자가 물리 서버, 호스트 운영체제, 실행 플랫폼·런타임을 관리하고, 고객은 함수 코드, 실행 역할과 권한, 이벤트 입력 검증(Input Validation), 비밀 정보와 데이터 접근을 책임진다(실제 경계는 서비스마다 다름). 함수마다 역할을 좁게 나누지 않으면 한 함수의 취약점이 넓은 권한으로 이어진다. 고객은 대개 호스트 운영체제에 접근할 수 없으므로 플랫폼 감사 로그, 함수 실행 로그·추적, 설정 점검, 코드·의존성 분석으로 확인한다 | 이 페이지에서 설명. 함수에 붙는 워크로드 신원은 [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../../security-fundamentals/pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스) |
| 3.5.12 Embedded systems | 장비 안에 들어간 전용 컴퓨터는 사용 기간이 길고 갱신 경로가 제한적이다. 서명을 검증하는 펌웨어 갱신, 보안 부팅, 출고 시 디버그 포트·기본 계정 제거, 물리 접근으로 저장 매체나 키를 꺼내지 못하게 하는 보호가 핵심이다 | 이 페이지에서 설명. 기본값은 [Secure by Design 3.1 기본 보안 설정](../../security-fundamentals/security-architecture/secure-by-design.md#31-기본-보안-설정), 물리 접근 대응은 [Physical Security Fundamentals 2.2 물리 접근은 논리 통제를 우회한다](../../security-fundamentals/physical-security/physical-security-fundamentals.md#22-물리-접근은-논리-통제를-우회한다) |
| 3.5.13 High-Performance Computing systems | 고성능 연산 클러스터는 원격 메모리 직접 접근(RDMA(Remote Direct Memory Access))을 쓰는 고속 연결망(InfiniBand·RoCE(RDMA over Converged Ethernet) 등)을 쓰며, 이 경로는 운영체제 커널의 일반 네트워크 경로를 덜 거쳐 호스트 기반 검사 도구가 보지 못할 수 있다. 암호화·복호화 오버헤드가 성능에 영향을 줄 수 있으므로 보안 요구사항을 유지하면서 하드웨어 가속과 암호화 방식의 최적화를 고려하고, 전용 망 분리와 접근 통제를 함께 쓴다. 고밀도 장비의 전력·냉각도 가용성 위험이다 | [Network Virtualization & Edge 3.11 융합 프로토콜](../../security-fundamentals/network-security/network-virtualization-edge.md#311-융합-프로토콜), [Physical Security in Practice 3.4 AI 연산 시설](../../security-fundamentals/physical-security/physical-security-in-practice.md#34-ai-연산-시설) |
| 3.5.14 Edge computing systems | 연산을 사용자·장치 가까운 무인 사이트에 두면 현장 대응이 늦어지므로 원격 감시·경보, 함체 개방 감지, 장비 자체의 변조 방지와 저장 데이터 암호화를 강화한다. 엣지 서버에서 TLS를 끝내는 콘텐츠 전송 네트워크(CDN(Content Delivery Network)) 구성이면 그 지점에 복호화된 데이터와 인증서 키가 있다 | [Physical Security in Practice 3.3 5G 기지국과 엣지 사이트](../../security-fundamentals/physical-security/physical-security-in-practice.md#33-5g-기지국과-엣지-사이트), [Network Virtualization & Edge 3.9 CDN](../../security-fundamentals/network-security/network-virtualization-edge.md#39-cdn) |
| 3.5.15 Virtualized systems | 가상 머신 사이의 논리 분리는 하이퍼바이저와 가상화 관리 도구가 정확히 동작한다는 신뢰 위에 서 있다. 가상화 계층이 침해되면 그 위의 모든 기능이 영향을 받으므로 관리 평면(Management Plane)을 가장 높은 수준으로 보호하고, 신뢰 수준이 크게 다른 워크로드를 같은 하드웨어에 둘지는 위험으로 정한다 | [Network Virtualization & Edge 2.2 분리의 강도](../../security-fundamentals/network-security/network-virtualization-edge.md#22-분리의-강도), [3.7 NFV](../../security-fundamentals/network-security/network-virtualization-edge.md#37-nfv), [Data Lifecycle & States 3.7 사용 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#37-사용-중-데이터) |

### 3.6 Select and determine cryptographic solutions

목적에 맞는 암호 기능을 고르고, 키와 알고리즘을 수명주기 전체에서 관리하는 목표다. 내용을 숨길지, 변조를 탐지할지, 누가 보냈는지 증명할지에 따라 도구가 다르며, 실제 시스템은 공개키로 키를 합의하고 대칭키로 데이터를 보호하는 식으로 조합한다. 암호학적으로 의미 있는 규모의 양자 컴퓨터(Quantum Computer)가 나오면 Shor 알고리즘으로 소인수분해·이산로그에 기반한 공개키 암호(Public-Key Cryptography)를 깰 수 있으므로, 알고리즘을 바꿀 수 있는 구조(Crypto agility)가 선택 기준에 들어간다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.6.1 Cryptographic life cycle (e.g., keys, algorithm selection) | 키는 생성·분배·저장·사용·교체·백업·폐기 단계를 거치고, 알고리즘도 현행·퇴출·폐기 상태가 바뀐다. 어디서 어떤 알고리즘과 키를 쓰는지 인벤토리로 관리해야 폐기 알고리즘 교체와 양자 전환 순서를 정할 수 있다 | [Key Management 2.1 키 수명주기](../../security-fundamentals/cryptography/key-management.md#21-키-수명주기), [Symmetric Encryption 3.3 대표 알고리즘 현황](../../security-fundamentals/cryptography/symmetric-encryption.md#33-대표-알고리즘-현황), [Cryptography in Practice 3.6 양자 전환 — 모든 영역의 공통 과제](../../security-fundamentals/cryptography/cryptography-in-practice.md#36-양자-전환--모든-영역의-공통-과제) |
| 3.6.2 Cryptographic methods (e.g., symmetric, asymmetric, elliptic curves, quantum) | 대칭키는 빠르지만 키 배포 문제가 있고, 공개키는 키 배포·서명에 유리하지만 느리다. 타원곡선 암호(ECC(Elliptic Curve Cryptography))는 같은 강도를 더 짧은 키로 얻는다. 대규모 양자 컴퓨터가 나오면 RSA·ECC·DH(Diffie-Hellman)/ECDH(Elliptic Curve Diffie-Hellman)는 Shor 알고리즘으로 깨질 수 있지만 대칭키·해시는 길이를 늘려 대응할 수 있으므로, 공개키 방식은 양자 공격에 견디도록 설계된 양자내성암호(PQC(Post-Quantum Cryptography))로 전환한다. *FIPS 203*의 ML-KEM(Module-Lattice-Based Key-Encapsulation Mechanism)은 키 캡슐화(키 설정)용이고, *FIPS 204*의 ML-DSA(Module-Lattice-Based Digital Signature Algorithm)와 *FIPS 205*의 SLH-DSA(Stateless Hash-Based Digital Signature Algorithm)는 서명용이다 | [Cryptography Overview 2.3 암호 기능 분류](../../security-fundamentals/cryptography/cryptography-overview.md#23-암호-기능-분류), [Asymmetric Encryption 3.2 ECC](../../security-fundamentals/cryptography/asymmetric-encryption.md#32-ecc), [3.4 양자 컴퓨터의 영향](../../security-fundamentals/cryptography/asymmetric-encryption.md#34-양자-컴퓨터의-영향) |
| 3.6.3 Public key infrastructure (PKI) (e.g., quantum key distribution) | 공개키 기반구조(PKI)는 "이 공개키가 정말 그 주체의 것인가"를 인증 기관(CA(Certificate Authority))의 서명으로 보증하며, 검증자는 미리 믿기로 한 루트에서 말단 인증서까지 체인을 따라간다. Outline이 예로 든 양자 키 분배(QKD(Quantum Key Distribution))는 양자 통신으로 키를 나누는 방식이며, 고전 컴퓨터에서 동작하는 PQC와는 다른 개념이다 | [PKI & Certificates 2.1 신뢰 체인 — 루트에서 말단까지](../../security-fundamentals/pki-identity/pki-certificates.md#21-신뢰-체인--루트에서-말단까지), [Asymmetric Encryption 3.5 PQC 지형도](../../security-fundamentals/cryptography/asymmetric-encryption.md#35-pqc-지형도) |
| 3.6.4 Key management practices (e.g., rotation) | 키는 정해진 사용 기간(Cryptoperiod)이 끝나면 교체하고, 데이터 키(DEK(Data Encryption Key))를 키 암호화 키(KEK(Key Encryption Key))로 감싸는 계층을 두면 KEK 교체 때 데이터 전체가 아니라 DEK만 다시 감싸면 된다. 한 키는 한 용도로만 쓰고, 유출이 의심되면 정해진 침해 대응 순서를 따른다 | [Key Management 2.3 사용 기간 (Cryptoperiod)](../../security-fundamentals/cryptography/key-management.md#23-사용-기간-cryptoperiod), [3.1 키 계층과 KEK/DEK](../../security-fundamentals/cryptography/key-management.md#31-키-계층과-kekdek), [3.3 키 침해 대응 (Key Compromise)](../../security-fundamentals/cryptography/key-management.md#33-키-침해-대응-key-compromise) |
| 3.6.5 Digital signatures and digital certificates (e.g., non-repudiation, integrity) | 디지털 서명(Digital Signature)은 개인키로 서명하고 누구나 공개키로 검증하므로 무결성·인증을 준다. 개인키의 적절한 통제, 신뢰할 수 있는 인증서·공개키 검증, 검증 기록, 필요하면 신뢰할 수 있는 타임스탬프가 갖춰질 때 부인방지(Non-repudiation)의 근거가 될 수 있으며, 실제 부인방지는 키 관리·인증 절차·증거 보존(Evidence Preservation)과 적용 법률에 달려 있다. 인증서는 공개키를 신원에 묶을 뿐 개인키를 그 주체만 통제함을 증명하지 않으며, 키가 유출되면 만료와 별개로 인증서를 폐기(Revocation)한다 | [Digital Signature 1. 개요](../../security-fundamentals/cryptography/digital-signature.md#1-개요-what), [3.4 서명의 신뢰는 공개키의 신뢰에서 나온다](../../security-fundamentals/cryptography/digital-signature.md#34-서명의-신뢰는-공개키의-신뢰에서-나온다), [PKI & Certificates 3.3 만료와 폐기는 다르다](../../security-fundamentals/pki-identity/pki-certificates.md#33-만료와-폐기는-다르다) |

### 3.7 Understand methods of cryptanalytic attacks

암호를 깨거나 우회하는 방법을 이해하는 목표다. 공격은 공격자가 무엇을 갖고 있는가(암호문만, 평문-암호문 쌍, 원하는 암호문의 복호 결과)에 따라 나뉘며, 좋은 설계는 강한 공격자 모델에서도 안전해야 한다. Outline은 알고리즘 자체의 해독 외에 구현을 노리는 공격, 인증 자료를 재사용하는 공격(Pass the hash, Kerberos 악용), 랜섬웨어까지 이 목표에 넣는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.7.1 Brute force | 가능한 키나 비밀번호를 모두 시도하는 공격이다. 잘 설계된 대칭키 암호는 전수 조사가 최선의 공격이 되도록 키 길이만큼의 강도를 목표로 하고, 비밀번호는 속도 제한·다중 인증(MFA(Multi-Factor Authentication))과 느린 비밀번호 해시로 막는다 | [Identity Attacks 3.1 비밀번호 추측 — Brute Force, Password Spraying, Credential Stuffing](../../security-fundamentals/pki-identity/identity-attacks.md#31-비밀번호-추측--brute-force-password-spraying-credential-stuffing), [Symmetric Encryption 3.1 키 길이와 보안 강도](../../security-fundamentals/cryptography/symmetric-encryption.md#31-키-길이와-보안-강도) |
| 3.7.2 Ciphertext only | 공격자가 암호문만 관찰하는 가장 약한 공격자 모델이다. 현대 암호가 기본으로 견뎌야 하는 조건이다 | [Cryptography Overview 2.4 안전성의 개념](../../security-fundamentals/cryptography/cryptography-overview.md#24-안전성의-개념) |
| 3.7.3 Known plaintext | 공격자가 평문과 그 암호문의 쌍을 가진 모델이다. 정형화된 머리글처럼 내용을 짐작할 수 있는 메시지가 많으므로, 이 조건에서도 키를 알아낼 수 없어야 한다 | [Cryptography Overview 2.4 안전성의 개념](../../security-fundamentals/cryptography/cryptography-overview.md#24-안전성의-개념) |
| 3.7.4 Frequency analysis | 평문 문자의 출현 빈도가 암호문에 그대로 남는 고전 치환 암호에서, 암호문 빈도를 언어 통계와 비교해 평문을 추측하는 기법이다. 현대 블록 암호를 올바른 운용 모드(Mode of Operation)로 쓰면 통하지 않지만, 같은 평문 블록이 같은 암호문이 되는 ECB(Electronic Codebook) 모드는 패턴을 드러낸다 | 이 페이지에서 설명. 운용 모드는 [Symmetric Encryption 2.3 운용 모드 (Mode of operation)](../../security-fundamentals/cryptography/symmetric-encryption.md#23-운용-모드-mode-of-operation) |
| 3.7.5 Chosen ciphertext | 공격자가 고른 암호문을 복호화시키고 그 결과나 오류 반응을 관찰하는 모델이다. 인증되지 않은 암호문을 복호화하면서 패딩 오류를 다른 오류와 구별되게 응답하는 서버가 대표 예(패딩 오라클)다. 인증 암호화(AEAD(Authenticated Encryption with Associated Data))를 쓰거나, CBC(Cipher Block Chaining) 모드라면 Encrypt-then-MAC으로 복호화·패딩 검사 전에 MAC(Message Authentication Code)을 검증하고, 응답과 처리 시간에서 패딩 오류와 인증 오류가 구별되지 않게 한다. RSA 암호화에는 PKCS(Public-Key Cryptography Standards) #1 v1.5 대신 OAEP(Optimal Asymmetric Encryption Padding)를 쓴다 | 이 페이지에서 설명. 사례는 [Asymmetric Encryption 3.1 RSA](../../security-fundamentals/cryptography/asymmetric-encryption.md#31-rsa), [Symmetric Encryption 4. 보안 관점](../../security-fundamentals/cryptography/symmetric-encryption.md#4-보안-관점-security-relevance) |
| 3.7.6 Implementation attacks | 알고리즘이 안전해도 구현과 사용에서 깨진다. 직접 만든 암호, Nonce 재사용, 예측 가능한 난수, 검증 생략이 예이며, DSA(Digital Signature Algorithm)·ECDSA(Elliptic Curve Digital Signature Algorithm) 서명마다 쓰는 Nonce를 다른 메시지에 재사용하면 그 서명들로 개인키(Private Key)를 계산할 수 있고, Nonce가 통째로 노출되면 서명 하나로 충분하다. Nonce 일부가 새거나 통계적으로 편향되면 여러 서명을 모아 암호 분석으로 개인키를 복구할 수 있으며, 필요한 서명 수는 새는 정도에 따라 다르다 | [Cryptography Overview 3.3 암호 사용에서 반복되는 실패 유형](../../security-fundamentals/cryptography/cryptography-overview.md#33-암호-사용에서-반복되는-실패-유형), [Digital Signature 3.2 ECDSA의 Nonce 문제](../../security-fundamentals/cryptography/digital-signature.md#32-ecdsa의-nonce-문제) |
| 3.7.7 Side-channel | 연산 시간, 전력 소모, 전자기 방출, 캐시 사용 같은 물리적 부산물로 키나 비밀 값을 추정하는 공격이다. 수학적으로 안전한 알고리즘도 구현에서 정보가 새므로, 검증된 라이브러리의 고수준 기능과 입력에 따라 실행 시간이 달라지지 않는 구현을 쓰고 공격자의 물리 접근을 줄인다 | 이 페이지에서 설명. 직접 구현의 위험은 [Symmetric Encryption 4. 보안 관점](../../security-fundamentals/cryptography/symmetric-encryption.md#4-보안-관점-security-relevance), 신뢰 실행 환경의 한계는 [Data Lifecycle & States 3.7 사용 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#37-사용-중-데이터) |
| 3.7.8 Fault injection | 전압·클록 교란, 전자기 펄스, 레이저 조사 같은 방법으로 연산 중에 일부러 오류를 일으키고, 잘못된 결과에서 키를 알아내거나 검증 단계를 건너뛰게 하는 공격이다. 공격자가 장치를 손에 쥘 수 있는 스마트카드·임베디드 기기가 주 대상이며, 결과 재검증, 중복 연산, 오류 감지 시 민감한 출력 중단, 전압·클록 이상 감지 센서, 변조 방지 설계로 완화한다. 변조 방지 설계만으로 완전히 막지는 못한다 | 이 페이지에서 설명 |
| 3.7.9 Timing | 처리 시간의 차이로 비밀을 알아내는 부채널(Side Channel) 공격이다. 인증 태그를 첫 불일치에서 바로 멈추는 일반 비교로 확인하면 실행 시간이 일치한 앞부분의 길이에 따라 달라진다. 잡음이 있어도 공격자는 측정을 반복해 태그를 앞에서부터 추측할 수 있으므로 constant-time 비교 함수를 쓴다 | [Hashing & MAC 4. 보안 관점](../../security-fundamentals/cryptography/hashing-mac.md#4-보안-관점-security-relevance) |
| 3.7.10 Man-in-the-Middle (MITM) | 중간자 공격(MITM)은 두 당사자 사이에 끼어들어 엿보거나 바꾸면서 양쪽이 직접 통신한다고 믿게 한다. 인증 없는 키 교환은 이 공격에 취약하며, 가장 강한 대응은 경로 위치를 막는 것보다 끝점 사이의 인증된 암호화와 올바른 인증서 검증이다 | [Network Attacks 3.4 중간자 공격](../../security-fundamentals/network-security/network-attacks.md#34-중간자-공격), [Key Exchange 2.4 인증 없는 키 교환은 중간자 공격에 취약하다](../../security-fundamentals/cryptography/key-exchange.md#24-인증-없는-키-교환은-중간자-공격에-취약하다) |
| 3.7.11 Pass the hash | NTLM(NT LAN Manager)은 비밀번호 해시 자체를 인증 비밀로 쓰므로, 메모리에서 꺼낸 해시만으로 비밀번호 원문 없이 인증할 수 있다. NTLM 축소, 관리자 계정 분리, 자격 증명 격리, 특권 자격 증명이 낮은 신뢰 호스트의 메모리에 남지 않게 하는 것이 대응이다 | [Identity Attacks 3.5 대체 인증 자료 — Pass-the-Hash, Pass-the-Ticket, Kerberoasting](../../security-fundamentals/pki-identity/identity-attacks.md#35-대체-인증-자료--pass-the-hash-pass-the-ticket-kerberoasting) |
| 3.7.12 Kerberos exploitation | Kerberos의 티켓은 각각 특정 계정의 키로 암호화되므로, 그 키를 얻거나 대입하면 공격이 된다. 서비스 티켓을 받아 오프라인에서 서비스 계정 비밀번호를 대입하는 Kerberoasting, 티켓 발급 계정 키 유출로 누구의 티켓(TGT(Ticket Granting Ticket))이든 위조하는 Golden Ticket, 훔친 티켓을 재사용하는 Pass-the-Ticket이 대표적이다 | [Enterprise Identity 2.3 Kerberos — 티켓으로 인증하기](../../security-fundamentals/pki-identity/enterprise-identity.md#23-kerberos--티켓으로-인증하기), [Identity Attacks 3.5 대체 인증 자료 — Pass-the-Hash, Pass-the-Ticket, Kerberoasting](../../security-fundamentals/pki-identity/identity-attacks.md#35-대체-인증-자료--pass-the-hash-pass-the-ticket-kerberoasting) |
| 3.7.13 Ransomware | 데이터를 암호화해 몸값을 요구하는 공격으로, 암호화 전에 데이터를 빼내 공개를 협박하는 경우가 많아 백업만으로는 끝나지 않는다. 변경 불가·오프라인 백업과 별도 자격 증명, 관리망 분리, 대량 변경 탐지, 유출 통제와 데이터 최소화(Data Minimization)를 함께 둔다 | [Resilience & Recovery 3.4 랜섬웨어 대비](../../security-fundamentals/security-architecture/resilience-recovery.md#34-랜섬웨어-대비) |

### 3.8 Apply security principles to site and facility design

물리 공간에도 같은 설계 원칙을 적용하는 목표다. 보호 대상의 위치, 건물 구조, 구역과 동선은 설계 단계에서 정해야 싸고 효과적이며, 나중에 통제 장치를 덧붙이는 것으로는 나쁜 배치를 보완하기 어렵다. 인명 안전이 언제나 먼저이고, 바깥에서 안쪽으로 통제를 겹겹이 쌓는 계층 방어와, 탐지 뒤 남은 지연 시간이 대응 시간보다 긴지 따지는 탐지·지연·대응의 시간 관계가 설계 기준이 된다. 환경 설계를 통한 범죄 예방(CPTED(Crime Prevention Through Environmental Design))은 시야·동선·관리 상태로 범죄 기회를 줄인다.

관련 문서: [Physical Security Fundamentals 2.1 인명 안전이 먼저다](../../security-fundamentals/physical-security/physical-security-fundamentals.md#21-인명-안전이-먼저다), [3.3 탐지·지연·대응의 시간 관계](../../security-fundamentals/physical-security/physical-security-fundamentals.md#33-탐지지연대응의-시간-관계), [3.4 계층 방어](../../security-fundamentals/physical-security/physical-security-fundamentals.md#34-계층-방어), [Site & Facility Design 2.1 설계 단계에서 정하는 이유](../../security-fundamentals/physical-security/site-facility-design.md#21-설계-단계에서-정하는-이유), [2.2 환경 설계를 통한 범죄 예방](../../security-fundamentals/physical-security/site-facility-design.md#22-환경-설계를-통한-범죄-예방), [3.1 입지 선정](../../security-fundamentals/physical-security/site-facility-design.md#31-입지-선정), [3.2 구역 설계와 동선](../../security-fundamentals/physical-security/site-facility-design.md#32-구역-설계와-동선)

### 3.9 Design site and facility security controls

시설의 공간·설비 유형마다 맞는 물리 통제를 설계하는 목표다. 배선실·서버실·보관 시설처럼 공간마다 노리는 위험이 다르고, 전원·공조·화재·재해 같은 설비 통제는 가용성을 지키는 동시에 사람의 안전과 맞물린다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.9.1 Wiring closets/intermediate distribution facilities | 층·구역마다 회선을 나누는 중간 분배 시설(IDF(Intermediate Distribution Frame))은 스위치에 직접 닿으면 콘솔 연결, 무단 장비 연결, 회선 분기, 전원 차단이 가능하다. 잠긴 전용 공간, 다른 용도와 겸용 금지, 출입 기록, 회선 표시와 도면이 기본이다 | [Site & Facility Design 3.4 배선실과 중간 분배 시설](../../security-fundamentals/physical-security/site-facility-design.md#34-배선실과-중간-분배-시설) |
| 3.9.2 Server rooms/data centers | 외벽·창·물 배관의 영향을 줄이는 위치, 업무상 필요한 소수만의 출입과 모든 출입 기록, 잠긴 랙·케이지로 내부 구분, 장비·매체 반입·반출 기록을 둔다. 공동 사용 시설은 사업자와 고객의 책임 범위를 책임 분담표와 계약으로 확인한다 | [Site & Facility Design 3.5 서버실과 데이터센터](../../security-fundamentals/physical-security/site-facility-design.md#35-서버실과-데이터센터) |
| 3.9.3 Media storage facilities | 매체 단위 반출·반입 기록, 매체에 맞는 온습도, 내화 보관 설비, 원본과 같은 재해 영향권 밖의 사본 보관이 요구된다. 매체를 암호화하면 분실 시 기밀성 피해는 줄지만 분실·열화로 인한 가용성 손실은 막지 못한다 | [Site & Facility Design 3.6 매체 보관 시설](../../security-fundamentals/physical-security/site-facility-design.md#36-매체-보관-시설) |
| 3.9.4 Evidence storage | 증거가 효력을 가지려면 누가 언제 접근했는지 설명할 수 있어야 한다. 지정된 권한자만 접근하고, 출입 기록과 별도로 증거의 인계·열람·반환 이력을 잇는 관리 연속성(Chain of Custody) 기록, 개봉 흔적이 남는 봉인, 사건별 분리 보관을 둔다 | [Site & Facility Design 3.7 증거 보관 시설](../../security-fundamentals/physical-security/site-facility-design.md#37-증거-보관-시설) |
| 3.9.5 Restricted and work area security | 개방형 사무실·출력 공간·회의실·제한 구역마다 엿보기, 출력물 방치, 대화 노출, 무단 출입이 위험이다. 구역별 출입 권한, 클린 데스크와 화면 잠금, 인증 후 출력, 출입증 패용으로 다루며 사람의 습관에 의존하므로 교육과 순회 점검을 함께 둔다 | [Site & Facility Design 3.8 제한 구역과 근무 구역](../../security-fundamentals/physical-security/site-facility-design.md#38-제한-구역과-근무-구역), [Perimeter & Internal Controls 3.8 근무 구역 보안](../../security-fundamentals/physical-security/perimeter-internal-controls.md#38-근무-구역-보안) |
| 3.9.6 Utilities and Heating, Ventilation, and Air Conditioning (HVAC) | 공조(HVAC)는 장비 흡입구 기준 온도와 습도를 권장 범위에 맞추고, 열·냉 통로 분리나 액체 냉각으로 열을 뺀다. 냉각 설비도 전원이 필요해 정전부터 냉각 재가동까지 공백이 생길 수 있고, 냉각수·배관 누수는 감지와 차단 밸브로 대비한다 | [Power & Environmental Controls 3.5 공조와 온습도](../../security-fundamentals/physical-security/power-environmental-controls.md#35-공조와-온습도), [3.6 누수와 수해](../../security-fundamentals/physical-security/power-environmental-controls.md#36-누수와-수해) |
| 3.9.7 Environmental issues (e.g., natural disasters, man-made) | 지진·태풍·낙뢰·폭염 같은 자연재해와 인근 화재·공사 사고·소요 같은 인위적 재해마다 물리 대비가 다르다. 어떤 재해가 현실적인지는 지역 위험 평가로 정하고, 시설을 쓸 수 없게 되면 대체 시설(Alternate Site)과 업무 연속성(BC(Business Continuity)) 계획으로 이어 간다 | [Power & Environmental Controls 3.7 자연재해와 인위적 재해](../../security-fundamentals/physical-security/power-environmental-controls.md#37-자연재해와-인위적-재해) |
| 3.9.8 Fire prevention, detection, and suppression | 화재 보호는 예방, 감지·경보, 구획, 소화의 통제 전체이며, 정보 시설에서는 소화 과정의 장비 피해를 줄이는 목표가 더해진다. 사람의 대피가 장비보다 먼저이고, 가스계 소화 설비는 방출 전 대피와 사람의 안전을 함께 설계한다 | [Fire Protection](../../security-fundamentals/physical-security/fire-protection.md), [3.2 감지기와 경보](../../security-fundamentals/physical-security/fire-protection.md#32-감지기와-경보), [3.5 가스계 소화 설비와 사람의 안전](../../security-fundamentals/physical-security/fire-protection.md#35-가스계-소화-설비와-사람의-안전) |
| 3.9.9 Power (e.g., redundant, backup) | 무정전 전원 장치(UPS(Uninterruptible Power Supply))는 오래 버티는 장치가 아니라 발전기가 전원을 넘겨받을 때까지 공백을 메우는 장치인 경우가 많다. 발전기는 부하를 건 시험을 해야 필요할 때 동작한다고 볼 수 있고, 이중 급전과 전력 분배로 단일 실패 지점을 없앤다 | [Power & Environmental Controls 3.2 무정전 전원 장치와 발전기](../../security-fundamentals/physical-security/power-environmental-controls.md#32-무정전-전원-장치와-발전기), [3.3 이중 급전과 전력 분배](../../security-fundamentals/physical-security/power-environmental-controls.md#33-이중-급전과-전력-분배) |

### 3.10 Manage the information system lifecycle

정보 시스템을 요구 정의부터 폐기까지 단계마다 보안 활동을 넣어 관리하는 목표다. 보안을 제품을 붙여 얻는 기능이 아니라 시스템 전체가 만들어 내는 성질로 보는 시스템 보안 공학 관점(*NIST SP 800-160 Vol. 1 Rev. 1*)이 바탕이며, 이 관점은 시스템 보안 공학의 원칙·활동·작업을 *ISO/IEC/IEEE 15288* 같은 시스템 공학 표준의 수명주기 프로세스에 통합하며, 그 표준을 대체하지 않는다. 단계마다 무거운 활동을 똑같이 적용하지 않고 위험이 큰 변경에 집중한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.10.1 Stakeholders needs and requirements | 업무, 위험 평가, 법·규제·계약, 조직 표준에서 보안 요구를 모은다. "보안 강화" 같은 모호한 문장이 아니라 무엇이 보장되어야 하는지를 이해관계자와 합의한다 | [Security Architecture Fundamentals 3.1 보안 요구사항에서 출발한다](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#31-보안-요구사항에서-출발한다), [Security Requirements 3.1 요구사항의 출처](../../security-fundamentals/secure-development/security-requirements.md#31-요구사항의-출처) |
| 3.10.2 Requirements analysis | 요구를 구체적이고 검증 가능하며 범위·근거가 분명하고 추적 가능한 문장으로 다듬는다. 범위 확인, 분류, 기준선 선택, 위협 모델링으로 고유 요구 추가, 정리, 합의를 거치고 제외한 요구는 사유와 승인자를 남긴다 | [Security Requirements 2.1 좋은 보안 요구사항의 조건](../../security-fundamentals/secure-development/security-requirements.md#21-좋은-보안-요구사항의-조건), [3.2 요구사항 도출 절차](../../security-fundamentals/secure-development/security-requirements.md#32-요구사항-도출-절차) |
| 3.10.3 Architectural design | 신뢰 수준과 데이터 민감도로 보안 영역(Security Zone)을 나누고, 영역 사이 허용 흐름과 경계별 통제를 정한다. 영역·경계도, 통제 매핑표, 설계 결정 기록, 가정·잔여 위험 목록을 산출물로 남긴다 | [Security Architecture Fundamentals 3.4 신뢰 경계와 보안 영역](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#34-신뢰-경계와-보안-영역), [3.6 아키텍처 산출물](../../security-fundamentals/security-architecture/security-architecture-fundamentals.md#36-아키텍처-산출물) |
| 3.10.4 Development /implementation | 시큐어 코딩(Secure Coding) 기준, 동료 코드 리뷰, 정적 분석(Static Analysis), 비밀 정보 하드코딩 방지를 적용한다. 같은 유형의 결함이 반복되므로 메모리 안전 언어, 매개변수화된 질의처럼 결함 유형 자체를 없애는 방법이 효과가 크다 | [Secure Coding](../../security-fundamentals/secure-development/secure-coding.md), [Secure Development Fundamentals 3.1 단계별 보안 활동](../../security-fundamentals/secure-development/secure-development-fundamentals.md#31-단계별-보안-활동) |
| 3.10.5 Integration | 구성요소를 묶는 단계에서 의존성 분석(SCA(Software Composition Analysis)), 소프트웨어 구성요소 목록(SBOM(Software Bill of Materials)) 생성, 빌드 환경 보호, 산출물 서명을 한다. 파이프라인의 비밀 정보와 실행 권한도 공격 표면이다 | [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| 3.10.6 Verification and validation | 요구사항마다 어떻게 검증할지를 정하고, 동적 분석(Dynamic Analysis)·Fuzzing·요구사항 기반 테스트·침투 테스트로 확인한다. 검증 방법을 정할 수 없는 요구사항은 대개 다시 써야 한다 | [Security Requirements 3.6 요구사항과 테스트 연결](../../security-fundamentals/secure-development/security-requirements.md#36-요구사항과-테스트-연결), [Security Testing](../../security-fundamentals/secure-development/security-testing.md) |
| 3.10.7 Transition/deployment | 릴리스 전에 남은 발견사항을 판단하고 잔여 위험을 승인하며, 디버그 기능·기본 계정 제거 같은 출고 설정을 점검한다. 보안 게이트는 기준을 넘는 발견사항이 있으면 다음 단계로 넘어가지 못하게 하고, 예외에는 보완 통제·만료 기한·책임자를 둔다 | [Secure Development Fundamentals 3.5 보안 게이트와 예외](../../security-fundamentals/secure-development/secure-development-fundamentals.md#35-보안-게이트와-예외), [Secure by Design 3.1 기본 보안 설정](../../security-fundamentals/security-architecture/secure-by-design.md#31-기본-보안-설정) |
| 3.10.8 Operations and maintenance/sustainment | 운영 중에는 자산 목록을 바탕으로 취약점을 식별·우선순위화·조치·검증하는 순환을 돌리고, 제품을 만드는 쪽은 취약점 접수와 수정·공지 절차를 유지한다. 원인 분석 결과는 다시 요구사항과 기준에 반영한다 | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Vulnerability Response](../../security-fundamentals/secure-development/vulnerability-response.md) |
| 3.10.9 Retirement/disposal | 지원 종료 자산은 교체, 연장 지원, 격리, 기한이 있는 위험 수용 중에서 대응을 고른다. 폐기할 때는 매체 유형에 맞는 삭제(Clear·Purge·Destroy)와 결과 검증을 하고, 남은 키·인증서·계정도 함께 정리한다 | [Asset & Data Security Fundamentals 3.6 지원 종료 자산](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#36-지원-종료-자산), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md) |

## 3. 다른 도메인과의 연결

세부 번호(예: 3.1.6, 3.7.12)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 3.1.1 위협 모델링 | [Domain 1](domain-1-security-and-risk-management.md) 1.10 위협 모델링 개념과 방법론 | 설계 원칙으로서의 위협 모델링과 방법론(STRIDE(Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) 등) |
| 3.1.2·3.1.6 최소 권한·직무 분리 | [Domain 5](domain-5-identity-and-access-management.md) 5.4 인가 메커니즘 | 역할 배정의 직무 분리 제약과 최소 권한 인가 |
| 3.1.2·3.1.6 최소 권한·직무 분리 | [Domain 7](domain-7-security-operations.md) 7.4 보안 운영(Security Operations) 기본 개념 | 운영에서의 Need-to-know, 직무 분리, 특권 계정 관리 |
| 3.1.8·3.1.11 Zero Trust·SASE | [Domain 4](domain-4-communication-and-network-security.md) 4.1 네트워크 아키텍처의 보안 설계 원칙 | 위치 기반 신뢰 제거, 네트워크 분리, 클라우드형 네트워크 보안 서비스 |
| 3.1.10 공동 책임 | [Domain 1](domain-1-security-and-risk-management.md) 1.11 공급망 위험 관리(SCRM(Supply Chain Risk Management)) | 사업자·공급자에게 맡긴 통제의 확인과 고객 몫 통제 |
| 3.2 보안 모델 | [Domain 5](domain-5-identity-and-access-management.md) 5.4 인가 메커니즘 | Bell-LaPadula·Biba는 강제적 접근 통제(MAC(Mandatory Access Control))의 이론적 기반이다 |
| 3.3 통제 선택 | [Domain 2](domain-2-asset-security.md) 2.6 데이터 보안 통제 | 기준선 선택과 범위 지정·조정(2.6.2), 표준 선택(2.6.3) |
| 3.3 통제 선택 | [Domain 1](domain-1-security-and-risk-management.md) 1.9 위험 관리 | 위험 평가 결과가 통제 선택과 잔여 위험 수용의 근거가 된다 |
| 3.4·3.6 시스템 보안 기능·암호 | [Domain 2](domain-2-asset-security.md) 2.6 데이터 보안 통제 | 저장 중·전송 중·사용 중 데이터 상태(2.6.1)별 암호화와 하드웨어 기반 격리 |
| 3.5 취약점 평가(Vulnerability Assessment) | [Domain 6](domain-6-security-assessment-and-testing.md) 6.2 보안 통제 시험 | 구성요소별 취약점 평가와 시험 |
| 3.5.9 마이크로서비스(API) | [Domain 8](domain-8-software-development-security.md) 8.5 시큐어 코딩 지침과 표준 | API 보안(8.5.2) |
| 3.6 암호 솔루션 | [Domain 4](domain-4-communication-and-network-security.md) 4.1.3 보안 프로토콜 | IPsec(Internet Protocol Security)·SSH(Secure Shell)·TLS 같은 보안 프로토콜이 키 교환과 인증서 위에서 동작한다 |
| 3.6.3·3.6.5 PKI·인증서 | [Domain 5](domain-5-identity-and-access-management.md) 5.2 식별·인증 전략 | 인증서·디지털 서명 기반 인증 |
| 3.7.11·3.7.12 Pass the hash·Kerberos | [Domain 5](domain-5-identity-and-access-management.md) 5.6 인증 시스템 | 인증 프로토콜과 인증 자료를 노리는 공격 |
| 3.7.13 랜섬웨어 | [Domain 7](domain-7-security-operations.md) 7.6 사고 관리, 7.10 복구 전략(Recovery Strategy) | 랜섬웨어 대응 절차와 격리된 백업·복구 |
| 3.8·3.9 시설 | [Domain 7](domain-7-security-operations.md) 7.14 물리 보안, 7.15 인원 안전 | 시설 통제의 운영과 비상 대응 |
| 3.9 시설 통제 | [Domain 5](domain-5-identity-and-access-management.md) 5.1 자산 접근 통제 | 시설 출입 통제(5.1.4) |
| 3.9.3 매체 보관 | [Domain 7](domain-7-security-operations.md) 7.5 자원 보호 | 매체 관리와 보호 기법 |
| 3.9.4 증거 보관 | [Domain 7](domain-7-security-operations.md) 7.1 조사 | 증거 수집과 관리 연속성 |
| 3.9.7·3.9.9 재해·전원 | [Domain 1](domain-1-security-and-risk-management.md) 1.7 업무 연속성 요구사항, [Domain 7](domain-7-security-operations.md) 7.11 재해 복구(DR(Disaster Recovery)) | 시설을 쓸 수 없을 때의 대체 시설과 복구 |
| 3.10 수명주기 | [Domain 8](domain-8-software-development-security.md) 8.1 SDLC(Software Development Life Cycle) 보안 통합 | 개발 방법론과 단계별 보안 활동 |
| 3.10.6 검증·확인 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.1 평가·시험·감사 전략 | 검증 계획과 시험 전략 |
| 3.10.8 운영·유지보수 | [Domain 7](domain-7-security-operations.md) 7.3 구성 관리(Configuration Management), 7.8 패치 관리(Patch Management)·취약점 관리(Vulnerability Management), 7.9 변경 관리(Change Management) | 운영 중 구성·패치·변경의 통제 |
| 3.10.9 은퇴·폐기 | [Domain 2](domain-2-asset-security.md) 2.4 데이터 수명주기, 2.5 자산 보존 | 데이터 삭제(2.4.7)와 지원 종료 자산 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 3.1 | 11 | 11 | 0 | 0 |
| 3.2 | 0 | 목표 단위 연결 | 0 | 0 |
| 3.3 | 0 | 목표 단위 연결 | 0 | 0 |
| 3.4 | 0 | 목표 단위 연결 | 0 | 0 |
| 3.5 | 15 | 11 | 4 (3.5.5, 3.5.7, 3.5.11, 3.5.12) | 0 |
| 3.6 | 5 | 5 | 0 | 0 |
| 3.7 | 13 | 9 | 4 (3.7.4, 3.7.5, 3.7.7, 3.7.8) | 0 |
| 3.8 | 0 | 목표 단위 연결 | 0 | 0 |
| 3.9 | 9 | 9 | 0 | 0 |
| 3.10 | 9 | 9 | 0 | 0 |
| 합계 | 62 | 54 | 8 | 0 |

산업 제어·분산·서버리스·임베디드 시스템과 빈도 분석·선택 암호문·부채널·오류 주입 공격, 3.4 메모리 보호의 프로세스별 주소 공간 분리는 지식베이스에 전용 문서가 없어 이 페이지에서 직접 설명하며, 3.1.10과 3.5.6의 클라우드 관점은 [Shared Responsibility Model](../../cloud-security/fundamentals/shared-responsibility-model.md)과 [Cloud Computing Concepts](../../cloud-security/fundamentals/cloud-computing-concepts.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Security Architecture](../../security-fundamentals/security-architecture/README.md), [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md)
- [Cryptography](../../security-fundamentals/cryptography/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
