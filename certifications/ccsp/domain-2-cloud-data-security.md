# Domain 2. Cloud Data Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=미국 연방 정보 처리 표준

ISC2 CCSP 시험 Domain 2의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 20%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **클라우드의 데이터가 어디에 어떤 사본으로 있는지 알고, 분류에 따라 보호 기술을 고르며, 보존·삭제와 데이터 이벤트(Data Events) 기록을 설계하는가**를 다룬다. 클라우드에서는 사본과 위치가 설정 하나로 늘어나므로 원본만 보호해서는 충분하지 않다.
지식베이스에서는 클라우드 고유 내용을 [Cloud Data Protection](../../cloud-security/data-protection/README.md)이, 공통 원리를 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)·[Cryptography](../../security-fundamentals/cryptography/README.md)가, 데이터 이벤트 기록과 증거를 [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md)가, AI·머신러닝 데이터를 [ML Security](../../ai-security/ml-security/README.md)·[AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["2.1 데이터 개념<br>수명주기·분산·흐름"] --> B["2.2 저장 구조<br>유형·위협"]
    C["2.4 발견<br>구조·위치"] --> D["2.5 분류<br>정책·매핑·태그"]
    B --> E["2.3 보호 기술<br>암호·토큰·DLP"]
    D --> E
    D --> F["2.6 IRM<br>사용 권리"]
    D --> G["2.7 보존·삭제<br>보관·법적 보존"]
    E --> H["2.8 감사·추적<br>이벤트·증거"]
    G --> H
```

2.1에서 데이터의 수명주기·분산·흐름을 이해하고 2.2에서 저장소 유형별 위협을 보면 어디를 보호해야 하는지가 정해진다. 2.4의 발견과 2.5의 분류는 어느 데이터에 어떤 보호가 필요한지를 정하는 입력이고, 그 결과로 2.3의 보호 기술, 2.6의 사용 권리 통제, 2.7의 보존·삭제 규칙을 고른다. 2.8은 이 통제들이 실제로 작동했는지와 누가 데이터에 무엇을 했는지를 기록으로 보이는 단계다. 2.9는 같은 질문을 AI·머신러닝의 데이터셋과 모델에 적용한다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 2.1 Describe cloud data concepts

클라우드 데이터를 수명주기·분산·흐름의 세 관점으로 보는 목표다. 클라우드에서는 사본(스냅숏·복제본·백업·로그)과 위치가 설정으로 쉽게 늘어나, 원본 하나만 보면 노출 지점과 삭제 대상을 놓친다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.1.1 Cloud data lifecycle phases | 생성 → 저장 → 사용 → 공유 → 보관 → 폐기의 6단계는 클라우드 데이터 보호 자료에서 흔히 쓰는 설명용 모델이며, 자료에 따라 단계 수와 이름이 다르고 실제로는 활동이 여러 단계에 겹친다. 사용과 공유 단계에서 사본과 흐름이 가장 많이 생기며, 단계마다 위치·사본·접근·기록을 함께 관리한다 | [Cloud Data Governance 2.1 수명주기 단계별 통제](../../cloud-security/data-protection/cloud-data-governance.md#21-수명주기-단계별-통제), [Data Lifecycle & States 2.1 수명주기 단계](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#21-수명주기-단계) |
| 2.1.2 Data dispersion | 데이터 분산은 데이터를 여러 장치·시설·지역에 나누거나 복제해 두는 것으로, 사업자 내부의 복제·분할·소거 부호화(Erasure Coding)와 고객이 설정하는 지역 간 복제(Cross-region Replication)가 대표적인 두 경로다(이 둘이 모든 분산을 포괄하는 공식 분류는 아님). 가용성(Availability)과 내구성(Durability)을 위한 설계이지 기밀성(Confidentiality) 통제가 아니며, 사본과 위치가 늘어 각 사본의 접근 통제(Access Control)·암호화·삭제와 관할 요구를 따로 확인해야 한다 | [Cloud Storage Security 3.5 데이터 분산](../../cloud-security/data-protection/cloud-storage-security.md#35-데이터-분산) |
| 2.1.3 Data flows | 위치는 저장·복제와 사본·처리·접근·부수 데이터(로그·메타데이터·색인)로 나눠 보며, 지역을 고르는 것이 처리와 원격 접근의 위치까지 정해 주지는 않는다. 흐름은 계정 간 공유, 지역 간 복제, 서비스 간 연동, 외부 SaaS(Software as a Service) 연동, 내보내기, 로그 전달처럼 설정으로 만들어지므로 유형별 목록을 주기적으로 갱신한다. 허용 지역 정책의 적용 범위는 사업자·서비스마다 달라 기존 자원과 서비스 내부 복제까지 자동으로 통제한다고 가정하지 않는다 | [Cloud Data Governance 3.1 데이터 위치와 계정·지역 간 흐름](../../cloud-security/data-protection/cloud-data-governance.md#31-데이터-위치와-계정지역-간-흐름), [Data Lifecycle & States 3.3 데이터 흐름과 계보](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#33-데이터-흐름과-계보) |

### 2.2 Design and implement cloud data storage architectures

저장소 유형을 고르고 유형별 위협과 성립 조건을 보는 목표다. 데이터에 닿으려면 접근 권한, 네트워크 경로, 필요한 경우 키 사용 권한이 모두 맞아야 하지만, 평가 방식이 서비스마다 달라 한 층만으로 안전하다고 단정하지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.2.1 Storage types (e.g., long-term, ephemeral, raw storage, object storage, volume storage) | 블록(볼륨)·파일·객체는 접근 방식에 따른 구분이고, 임시·장기 보관(Ephemeral·Long-term Storage)은 수명과 접근 빈도에 따른 구분이어서 두 축이 다르다. 임시 저장은 인스턴스·작업의 수명주기에 묶여 데이터가 사라질 수 있고 언제 지워지는지가 서비스마다 다르며, 장기 보관은 등급에 따라 즉시 접근 또는 별도 복원이 필요하다. Outline 예의 원시 저장(raw storage)은 서비스가 제공하는 원시 블록 저장 공간을 상위 파일 시스템이나 데이터 관리 계층 없이 고객이 직접 초기화·구성해 쓰는 형태를 가리킬 수 있으며(실무적 해석이고 표준의 고정 정의는 아님), 물리 매체에 직접 접근한다는 뜻은 아니다 | [Cloud Infrastructure Components 3.4 저장](../../cloud-security/fundamentals/cloud-infrastructure-components.md#34-저장), [Cloud Storage Security 3.1 저장소 유형별 위협](../../cloud-security/data-protection/cloud-storage-security.md#31-저장소-유형별-위협) |
| 2.2.2 Threats to storage types | 객체 저장소는 의도하지 않은 공개·교차 계정(Cross-account) 접근·서명 기반 접근 주소 유출과 삭제·악성 암호화(Malicious Encryption, Ransomware), 블록 볼륨은 스냅숏을 다른 가상 머신(VM:Virtual Machine)에 붙여 읽기, 파일 저장소는 의도하지 않은 클라이언트의 마운트, 관리형 데이터베이스는 공인 접속점(Public Endpoint)과 스냅숏 공유·읽기 복제본(Read Replica)·내보내기 대상의 권한 차이, 임시 저장소는 잔존 데이터(Residual Data)가 대표 위협이다. 노출은 공개(익명), 교차 계정·외부 공유, 내부 과다 권한(Excessive Permissions)으로 나눠 점검하고, 원본과 다른 권한·암호화 상태로 남는 사본을 함께 본다 | [Cloud Storage Security 3.1 저장소 유형별 위협](../../cloud-security/data-protection/cloud-storage-security.md#31-저장소-유형별-위협), [3.2 공개 설정과 접근 경로](../../cloud-security/data-protection/cloud-storage-security.md#32-공개-설정과-접근-경로), [3.3 스냅숏과 복제본](../../cloud-security/data-protection/cloud-storage-security.md#33-스냅숏과-복제본), [3.4 임시 저장소와 반납된 자원](../../cloud-security/data-protection/cloud-storage-security.md#34-임시-저장소와-반납된-자원) |

### 2.3 Design and apply data security technologies and strategies

데이터 보호 기술을 클라우드의 어느 위치에 둘지 정하는 목표다. 기술마다 막는 위협과 한계가 달라, 분류와 매핑 결과로 어느 데이터에 어느 기술이 필요한지를 먼저 정한다. 모든 데이터에 같은 기술을 적용하면 비용과 마찰이 커진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.3.1 Encryption and key management | 암호화는 전송·저장·애플리케이션 중 어디에 적용하는가와 키를 누가 쥐는가(사업자 관리 키(Provider-Managed Key), 고객 관리 키(Customer-Managed Key), 외부 키 관리, 고객 제공 키, 클라이언트 측 암호화(Client-side Encryption))를 함께 정하며, 이 방식들은 서로 배타적인 공식 분류가 아니어서(고객 관리 키와 고객 제공 키는 구현에 따라 겹치거나 구별됨) 이름보다 누가 키를 생성·보관·회전·폐기하고 누가 암호 연산(Cryptographic Operations)을 수행하며 누가 평문을 볼 수 있는지, 키 사본·캐시·백업·복구 경로가 어디 있는지를 따로 묻는다. 키 사용 권한이 곧 데이터 접근 권한이 되므로 키 정책을 데이터 접근 설계의 일부로 다루고, 더 많은 통제가 항상 더 안전한 것은 아니어서 키를 잃거나 외부 키 관리자가 멈추면 데이터를 잃거나 서비스가 멈추는 위험을 함께 설계한다 | [Cloud Encryption & Key Management 3.1 암호화를 적용하는 위치](../../cloud-security/data-protection/cloud-encryption-key-management.md#31-암호화를-적용하는-위치), [3.2 키 통제 방식](../../cloud-security/data-protection/cloud-encryption-key-management.md#32-키-통제-방식), [3.4 키 권한 설계](../../cloud-security/data-protection/cloud-encryption-key-management.md#34-키-권한-설계), [3.5 회전·비활성화·삭제](../../cloud-security/data-protection/cloud-encryption-key-management.md#35-회전비활성화삭제) |
| 2.3.2 Hashing (e.g., data integrity, non-repudiation) | 해시는 데이터가 바뀌었는지 확인하는 데 쓰지만, 공격자가 데이터와 해시를 함께 바꿀 수 있는 곳에서는 해시만으로 의도적 변조를 막지 못해 키가 있는 MAC(Message Authentication Code)이나 디지털 서명, 별도로 보호한 기준 해시가 필요하다. Outline의 예인 부인방지는 해시 자체가 아니라 서명자 개인키로 해시에 서명하는 디지털 서명이 제공하며, MAC은 양쪽이 같은 키를 가져 부인방지를 주지 못한다 | [Hashing & MAC 2.1 암호학적 해시 함수의 성질](../../security-fundamentals/cryptography/hashing-mac.md#21-암호학적-해시-함수의-성질), [3.1 MAC과 디지털 서명의 차이](../../security-fundamentals/cryptography/hashing-mac.md#31-mac과-디지털-서명의-차이), [Digital Signature](../../security-fundamentals/cryptography/digital-signature.md) |
| 2.3.3 Data obfuscation (e.g., masking, anonymization) | 정적 마스킹(Static Data Masking)은 운영 데이터를 시험·분석 환경으로 복사하는 파이프라인에 두어 사본의 원본 값 노출 위험을 줄이고(원본에는 값이 그대로 남음), 동적 마스킹(Dynamic Data Masking)은 조회 시점에 표시만 바꾸므로 높은 권한·직접 접근·내보내기·추론(Inference)으로 노출될 수 있다. 마스킹·토큰화(Tokenization)만으로 가명·익명 처리(Anonymization)가 보장되지 않으므로 대응표 보유 여부·추가 정보와의 결합 가능성을 포함한 재식별 위험(Re-identification Risk)을 따로 평가한다 | [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치), [Data Protection Technologies 3.4 데이터 마스킹](../../security-fundamentals/asset-data-security/data-protection-technologies.md#34-데이터-마스킹), [3.6 가명·익명 처리와의 구분](../../security-fundamentals/asset-data-security/data-protection-technologies.md#36-가명익명-처리와의-구분) |
| 2.3.4 Tokenization | 결제 정보·식별자 같은 값을 토큰으로 바꾸는 서비스를 신뢰 경계(Trust Boundary) 안에 두고 다른 시스템에는 토큰만 넘긴다. 원래 값으로 되돌리는 기능이 있는 구현에서는 토큰 보관소(Token Vault)·매핑 정보·되돌리기 기능(Detokenization)이 새 핵심 보호 대상이 되므로(모든 토큰화가 중앙 보관소를 쓰는 것은 아님) 되돌리기 권한·생성과 되돌리기 기록·보관소와 키의 백업·복구를 통제한다 | [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치), [Data Protection Technologies 3.5 토큰화](../../security-fundamentals/asset-data-security/data-protection-technologies.md#35-토큰화) |
| 2.3.5 Data Loss Prevention (DLP) | 클라우드에서는 저장소 검사(공유·공개된 민감 데이터 탐지)와 이메일·엔드포인트·네트워크 경로 검사로 배치한다. 저장소 검사는 저장된 민감 데이터의 발견·분류에 주로 쓰이고 접근·공유 시점의 차단·격리·공유 제한 기능은 제품과 저장소 통합 방식에 따라 다르다. 암호화된 트래픽은 TLS(Transport Layer Security) 종료 지점((TLS) Termination Point)·프록시·에이전트처럼 평문을 볼 수 있는 검사 지점이 없으면 내용 기반 검사(Content Inspection)가 제한된다 | [Cloud Data Governance 3.4 보호 기술의 클라우드 배치](../../cloud-security/data-protection/cloud-data-governance.md#34-보호-기술의-클라우드-배치), [Data Protection Technologies 3.1 DLP](../../security-fundamentals/asset-data-security/data-protection-technologies.md#31-dlp) |
| 2.3.6 Keys, secrets and certificates management | 비밀 값은 코드·이미지·환경 변수·로그로 유출되기 쉬워 비밀 관리(Secrets Management) 서비스에 두고 실행 시 주입하며, 가능하면 워크로드 신원(Workload Identity)과 임시 자격 증명(Temporary Credential)으로 비밀 자체를 줄인다. 회전과 폐기, 인증서 수명주기 자동화와 만료 감시, 사설 CA(Certificate Authority) 운영, 인증서 개인키 보호를 함께 관리한다 | [Cloud Secrets & Certificates 3.1 비밀의 종류와 흔한 유출 경로](../../cloud-security/data-protection/cloud-secrets-certificates.md#31-비밀의-종류와-흔한-유출-경로), [3.4 비밀을 줄이는 방법](../../cloud-security/data-protection/cloud-secrets-certificates.md#34-비밀을-줄이는-방법), [3.6 인증서 수명주기와 자동화](../../cloud-security/data-protection/cloud-secrets-certificates.md#36-인증서-수명주기와-자동화) |

### 2.4 Implement data discovery

어느 저장소에 어떤 민감 데이터가 있는지 찾는 목표다. 데이터 구조에 따라 방법과 한계가 다르고, 검사 신원(Identity)은 민감 데이터를 읽는 강한 신원이라 최소 권한(Least Privilege)과 검사 기록 감시가 필요하다. 발견 결과는 분류·태그로 이어져야 의미가 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.4.1 Structured data | 관계형 데이터베이스와 테이블은 스키마·열 이름·값 샘플로 민감 열을 찾고 접근 기록과 결합한다. 열 이름이 의미를 반영하지 않거나 열이 암호화되어 있으면 놓칠 수 있다. 데이터 형식별 방법은 대표적인 것이지 고정된 규칙이 아니며, 지원 형식·검사 권한·암호화·샘플링 범위에 따라 발견 누락이 생긴다 | [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견) |
| 2.4.2 Unstructured data | 문서·이미지·음성·압축 파일은 파싱과 패턴·키워드·콘텐츠 검사로 찾고, 이미지 속 글자는 별도 추출 기능이 필요하다. 암호화·손상·비지원 형식·크기 제한은 놓칠 수 있고 오탐(False Positive)·미탐(False Negative)이 있으며 지원 범위는 제품마다 다르다 | [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견), [Data Protection Technologies 3.7 데이터 발견과 추적](../../security-fundamentals/asset-data-security/data-protection-technologies.md#37-데이터-발견과-추적) |
| 2.4.3 Semi-structured data | JSON·로그·메시지·이벤트처럼 구조가 있으나 고정되지 않은 데이터는 필드 이름·값 패턴 검사와 샘플링으로 찾는다. 스키마 변경·중첩·가변 구조 때문에 누락될 수 있고 같은 필드 이름이 다른 의미일 수 있다 | [Cloud Data Governance 3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견) |
| 2.4.4 Data location | 발견은 데이터의 종류뿐 아니라 원본·사본·부수 데이터의 위치까지 찾아야 한다. 전수 검사는 비용이 커 외부 노출 가능성과 민감 데이터 가능성으로 우선순위를 정하고 표본 검사를 병행하며, 표본에서 못 찾았다고 없다고 단정하지 않는다 | [Cloud Data Governance 3.1 데이터 위치와 계정·지역 간 흐름](../../cloud-security/data-protection/cloud-data-governance.md#31-데이터-위치와-계정지역-간-흐름), [3.2 데이터 발견](../../cloud-security/data-protection/cloud-data-governance.md#32-데이터-발견), [Data Lifecycle & States 3.2 데이터 위치](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#32-데이터-위치) |

### 2.5 Plan and implement data classification

분류를 정책으로 정하고 클라우드 자원에 연결하는 목표다. 분류는 보호 수준을 정하는 출발점이고, 클라우드에서는 태그가 정책 조건으로 쓰여 태그를 바꿀 권한이 곧 접근 권한을 바꾸는 권한이 될 수 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.5.1 Data classification policies | 기밀성·무결성·가용성 영향, 법·계약 요구, 업무 가치, 시간에 따른 민감도 변화를 기준으로 등급을 정하고, 등급마다 저장·전송·공유·폐기의 처리 요구(Handling Requirements)를 둔다. 등급 이름은 주로 기밀성을 기준으로 하지만 무결성·가용성은 따로 평가하며, 데이터의 결합·축적·맥락 변화로 위험이 달라질 수 있어(결합이 자동으로 등급을 올린다는 뜻은 아님) 재평가·재분류 조건을 정한다 | [Data Classification & Handling 3.1 분류 기준](../../security-fundamentals/asset-data-security/data-classification.md#31-분류-기준), [3.6 등급별 처리 요구](../../security-fundamentals/asset-data-security/data-classification.md#36-등급별-처리-요구), [3.7 집적과 재분류](../../security-fundamentals/asset-data-security/data-classification.md#37-집적과-재분류) |
| 2.5.2 Data mapping | 데이터 매핑은 데이터 종류를 저장소·소유자·처리 목적과 법적 근거(Lawful Basis)·등급과 보존·접근과 흐름에 잇는 목록으로, 처리 활동 기록(RoPA:Records of Processing Activities)·영향 평가(DPIA:Data Protection Impact Assessment) 같은 법적 요구와 사고 시 영향받은 데이터 파악에 쓰인다. 자원이 자동으로 생기므로 설정·기록·발견 결과로 주기적으로 갱신한다 | [Cloud Data Governance 3.3 데이터 매핑과 태그](../../cloud-security/data-protection/cloud-data-governance.md#33-데이터-매핑과-태그) |
| 2.5.3 Data labeling and tagging | 태그·라벨로 소유자·등급·보존 기간(Retention Period)을 표시해 정책 조건으로 쓸 수 있다. 태그는 자원 메타데이터라 실제 데이터의 등급을 보장하지 않으므로 발견 결과와 대조하고, 사본에 태그가 자동으로 따라가는지는 서비스마다 다르며, 태그 값에는 식별 불가능한 코드값을 쓴다 | [Cloud Data Governance 3.3 데이터 매핑과 태그](../../cloud-security/data-protection/cloud-data-governance.md#33-데이터-매핑과-태그), [Data Classification & Handling 3.4 표시와 라벨링](../../security-fundamentals/asset-data-security/data-classification.md#34-표시와-라벨링) |

### 2.6 Design and implement Information Rights Management (IRM)

파일이 어디로 가든 허가된 사용자만 허가된 동작을 하게 하는 통제를 설계하는 목표다. IRM은 파일 암호화와 사용 권한 정책을 결합하며, 권한 회수가 이미 내려받은 사본이나 화면 촬영까지 막지는 못한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.6.1 Objectives (e.g., data rights, provisioning, access models) | 데이터 권리(열람·편집·인쇄·복사·전달·유효 기간), 권한 부여(조직 계정·그룹 연동, 외부 협업자 초대), 접근 모델(신원 확인 후 권한 서버가 키·라이선스·정책 적용, 오프라인 사용 허용 여부)로 나눠 설계한다(이 지식베이스의 설명 틀). SaaS에서는 조직 내 한정·특정 사용자 지정·익명 링크처럼 공유 링크 종류가 핵심이며, 권한을 회수해도 발급된 라이선스의 만료 전 접근·오프라인 기간·캐시·내려받은 사본은 즉시 막히지 않을 수 있다 | [Cloud Data Governance 3.5 SaaS 문서의 사용 권리 통제](../../cloud-security/data-protection/cloud-data-governance.md#35-saas-문서의-사용-권리-통제), [Data Protection Technologies 3.2 문서 권한 관리](../../security-fundamentals/asset-data-security/data-protection-technologies.md#32-문서-권한-관리) |
| 2.6.2 Appropriate tools (e.g., issuing and revocation of certificates) | 모든 구현에 공통인 구조는 아니지만, 권한 서버가 사용자 인증서·라이선스를 발급하고 폐기하는 구현에서는 그 발급·폐기 권한과 서버 가용성이 핵심 통제점이다. 서버 장애나 인증서 만료가 곧 업무 중단이 되므로 폐기 상태 확인(Revocation Status Checking)이 실제로 동작하는지 점검하고, 외부 협업자의 계정 관리와 권한 회수 절차를 함께 정한다 | [Cloud Data Governance 3.5 SaaS 문서의 사용 권리 통제](../../cloud-security/data-protection/cloud-data-governance.md#35-saas-문서의-사용-권리-통제), [Cloud Secrets & Certificates 3.6 인증서 수명주기와 자동화](../../cloud-security/data-protection/cloud-secrets-certificates.md#36-인증서-수명주기와-자동화) |

### 2.7 Plan and implement data retention, deletion and archiving policies

보존 일정(Retention Schedule)을 정책으로 정하고 저장소 설정으로 실행하는 목표다. 보존 일정은 정책이고 수명주기 규칙(Lifecycle Rule)은 그 정책을 실행하는 설정이며, 만료·삭제 규칙을 바꾸는 권한은 대량 삭제를 일으킬 수 있는 고위험 권한이다. 오래 보관할수록 삭제 의무와 노출 면적이 늘어난다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.7.1 Data retention policies | 보존 기간은 법·계약·업무 필요로 정하고, 저장소에서는 계층 이동·만료 삭제·버전 정리·기록 순환(Log Rotation) 규칙으로 실행한다. 규칙 변경은 기존 객체에도 영향을 줄 수 있고 적용 대상·버전·예외·반영 시점이 서비스마다 달라 시험으로 확인한다. 만료·삭제 규칙을 바꿀 수 있는 권한은 대량 삭제를 일으킬 수 있는 고위험 권한이므로 별도 승인·감사 대상으로 둔다 | [Cloud Backup, Archive & Retention 3.4 보존 정책과 수명주기 규칙](../../cloud-security/data-protection/cloud-backup-archive-retention.md#34-보존-정책과-수명주기-규칙), [Data Retention & Disposal 3.1 보존 일정](../../security-fundamentals/asset-data-security/data-retention-disposal.md#31-보존-일정) |
| 2.7.2 Data deletion procedures and mechanisms | 삭제는 원본에서 끝나지 않아 이전 버전·스냅숏·복제본·백업·키까지 남는 곳과 기간을 정책에 명시한다. 암호 삭제(Cryptographic Erase)는 데이터가 처음부터 적절히 암호화되었고(암호화 전에 평문으로 저장된 적이 없음), 복호화에 필요한 키 계층(Key Hierarchy)의 모든 유효 키와 백업·복제·캐시·외부 키 관리·복구 경로가 제거되며, 임시 파일·내보내기 같은 평문 사본이 없음을 확인할 수 있을 때 성립한다. 키 삭제 API 호출만으로 효과가 입증되지는 않으므로 결과를 검증하고 남은 위험을 승인한다. 사업자의 삭제는 계약과 보증 자료, 무엇을·언제·어떻게 지웠는지 적힌 확인서(Certificate of Destruction)로 확인한다 | [Cloud Backup, Archive & Retention 3.8 삭제와 잔존 사본](../../cloud-security/data-protection/cloud-backup-archive-retention.md#38-삭제와-잔존-사본), [Data Retention & Disposal 3.6 삭제의 수준](../../security-fundamentals/asset-data-security/data-retention-disposal.md#36-삭제의-수준), [3.7 공급자·클라우드 사업자의 삭제](../../security-fundamentals/asset-data-security/data-retention-disposal.md#37-공급자클라우드-사업자의-삭제) |
| 2.7.3 Data archiving procedures and mechanisms | 아카이브는 거의 읽지 않는 데이터를 낮은 비용으로 오래 두는 계층으로, 복원은 대량 읽기·전송을 수반할 수 있어 일반 조회와 구분해 복원 권한을 분리하고 승인·기록한다. 복원 시간이 복구 목표를 만족하는지, 장기 보관 중 무결성을 주기적으로 검증하는지, 보존 기간 동안 복호화 키를 읽을 수 있는지, 형식과 암호 알고리즘이 노후화되지 않는지를 확인하고, 보존 기간이 끝나면 폐기로 이어진다 | [Cloud Backup, Archive & Retention 3.5 아카이브](../../cloud-security/data-protection/cloud-backup-archive-retention.md#35-아카이브) |
| 2.7.4 Legal hold (e.g., authorized access, deletion prevention) | 법적 보존은 소송·조사가 예상되거나 진행될 때 관련 자료의 삭제·변경을 막는 조치로, 필요 여부·대상 범위·해제는 법무의 판단을 포함한 조직의 승인 절차(개인정보·기록 관리·보안·데이터 소유자(Data Owner) 참여)로 정하고 시스템마다 기술로 반영한다(보존 기능, 수명주기 예외, 로그·백업 만료 정지, 계정 삭제 보류). 기간 기반 보존 잠금은 기간이 끝나면 풀리고 법적 보존은 권한 있는 주체가 해제할 때까지 유지되는 방식이 일반적이며(일반 보존 기간을 항상 대체하는 것은 아님), 거는 사람·푸는 사람·우회할 수 있는 사람을 나누고 해제를 잊지 않는다 | [Cloud Backup, Archive & Retention 3.6 법적 보존](../../cloud-security/data-protection/cloud-backup-archive-retention.md#36-법적-보존), [Data Retention & Disposal 3.4 법적 보존과의 충돌](../../security-fundamentals/asset-data-security/data-retention-disposal.md#34-법적-보존과의-충돌) |

### 2.8 Design and implement auditability, traceability and accountability of data events

데이터에 일어난 일을 되짚고 행위 주체를 특정할 수 있게 기록을 설계하는 목표다. 데이터 접근 기록을 켜지 않은 저장소에서 유출이 일어나면 사후에 그 기록을 만들 방법이 없으므로, 기록을 켜는 결정은 사고 전에 한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.8.1 Definition of event sources and requirement of event attributes (e.g., identity, Internet Protocol (IP) address, geolocation) | 출처 목록을 먼저 정하고 주체 신원·인증 문맥(Authentication Context)·출발지 주소·시간·대상·작업과 결과·요청 연결 식별자를 속성으로 남긴다. 역할 수임(Role Assumption) 세션은 원래 주체를 따로 추적해야 하고, 사업자 서비스가 대신 호출하면 최종 사용자 주소 대신 서비스 측·중계 지점의 주소가 기록될 수 있다(서비스마다 다르므로 필드 정의와 호출 구조를 확인). 지리 위치(Geolocation)는 실제 사용자 위치가 아니라 대개 분석 도구가 주소로 추정해 덧붙이는 보조 신호여서 VPN(Virtual Private Network)·프록시·주소 변환(NAT:Network Address Translation)·모바일 네트워크에서는 실제와 다를 수 있다 | [Cloud Logging & Monitoring 3.2 이벤트 출처 정의와 이벤트 속성](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#32-이벤트-출처-정의와-이벤트-속성), [Security Logging](../../security-fundamentals/security-operations/security-logging.md) |
| 2.8.2 Logging, storage and analysis of data events | 데이터 분류에 따라 민감 저장소·비밀 관리·키 관리 서비스(KMS:Key Management Service)의 데이터 접근 기록을 켜고, 공용 계정(Shared Accounts)을 쓰지 않아 기록의 주체가 하나로 특정되게 한다. 키 사용 기록은 복호화 요청을 보여 주는 간접 감사 증거이지 특정 데이터의 실제 열람까지 입증하지 않아 애플리케이션·데이터 접근 기록과 결합한다. 기록은 중앙으로 모아 변경 방지와 별도 접근 통제로 보호하고, 공유·외부 노출 설정 변경을 감시한다 | [Cloud Logging & Monitoring 3.3 데이터 이벤트의 추적성(Traceability)과 책임추적성](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#33-데이터-이벤트의-추적성과-책임추적성), [3.4 중앙 수집](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#34-중앙-수집), [3.5 기록 저장소의 보호](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#35-기록-저장소의-보호) |
| 2.8.3 Chain of custody and non-repudiation | 관리 연속성(Chain of Custody)은 원본 자원 식별, 수집에 쓴 신원·도구·시각, 해시, 계정·지역 간 이동, 보관 위치와 접근자, 증거 사본의 암호화 키까지 끊김 없이 기록하는 것이다. 클라우드 기록이 보여 주는 것은 어떤 자격 증명이 사용되었는가이지 누가 실제로 썼는가가 아니어서, 부인방지에는 개인 신원·강한 인증·원래 주체 추적·기록 무결성·시각 신뢰가 함께 필요하고, 실제 사용자를 판단하려면 다중 인증(MFA:Multi-Factor Authentication)·세션·단말·위임 관계·애플리케이션 기록 같은 다른 증거와 대조한다. 기술적 부인방지와 법적 증거 능력(Admissibility of Evidence)은 별개다 | [Cloud Forensics 3.4 증거 관리와 관리 연속성](../../cloud-security/cloud-security-operations/cloud-forensics.md#34-증거-관리와-관리-연속성), [3.5 부인방지와 기록의 한계](../../cloud-security/cloud-security-operations/cloud-forensics.md#35-부인방지와-기록의-한계) |

### 2.9 Comprehend data protection of Artificial Intelligence (AI) and Machine Learning (ML) data

AI·머신러닝의 데이터셋과 모델을 데이터 보호 대상으로 다루는 목표다. 모델 가중치(Weight)·체크포인트·임베딩 같은 파생물은 원본의 민감도를 이어받을 수 있고, 데이터의 오염은 모델에 남아 이후의 모든 사용에 영향을 준다. 같은 분류·접근 통제·암호화·삭제 원칙을 적용하되, 질의만으로 학습 데이터(Training Data) 정보가 새는 경로가 더해진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.9.1 Data set and model privacy | 학습 데이터의 개인정보는 데이터셋 유출뿐 아니라 모델 질의로도 샐 수 있다. 멤버십 추론(Membership Inference)은 특정 기록이 학습에 쓰였는지 알아내고, 모델 반전(Model Inversion)은 학습 데이터의 특징이나 대표 샘플을 재구성하며(원문 복원과 같지 않음), 생성 모델(Generative Models)은 암기한 내용을 출력할 수 있다. 학습 데이터 최소화(Data Minimization)와 가명 처리(Pseudonymization), 과적합(Overfitting) 줄이기, 출력 정보 최소화, 질의 한도, 차등 프라이버시(Differential Privacy) 학습(개인정보 단위·예산(Privacy Unit·Privacy Budget) 설정 필요)으로 위험을 낮출 수 있으나 어느 것도 단독으로 공격을 제거한다고 보장하지 않으며, 각 통제는 서비스 기능이나 정확도·비용과 맞바꾼다. 체크포인트·임베딩 같은 파생물의 법적·계약상 지위는 따로 평가한다 | [Model Extraction & Privacy Attacks 5.1 예방](../../ai-security/ml-security/model-extraction-privacy-attacks.md#51-예방), [3.2 멤버십 추론](../../ai-security/ml-security/model-extraction-privacy-attacks.md#32-멤버십-추론), [Sensitive Information Disclosure 3.1 학습 시점 — 암기와 추출](../../ai-security/llm-security/sensitive-information-disclosure.md#31-학습-시점--암기와-추출), [AI Data, Privacy & IP Governance 3.3 파생 데이터와 규제 오염](../../ai-security/ai-governance/ai-data-privacy-ip-governance.md#33-파생-데이터와-규제-오염) |
| 2.9.2 Data set and model security (e.g., validation, verification) | 데이터셋은 신뢰하는 원천에서 받아 버전·해시로 고정하고 레이블 교차 검토·이상 데이터 검사로 검증하되, 정제가 표적 오염(Targeted Poisoning)을 모두 제거하지는 못해 쓰기 권한과 출처 관리를 함께 둔다. 모델은 서명과 덮어쓸 수 없는 버전으로 무결성을 확인하고, 배포 전 평가 게이트에서 행동을 검증한다. 서명·해시는 출처와 무변조를 확인할 뿐 모델에 백도어나 편향이 없다는 증명이 아니다 | [MLOps & LLMOps Pipeline Security 3.2 데이터 수집·변환의 무결성과 계보](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#32-데이터-수집변환의-무결성과-계보), [3.4 평가와 검증 게이트](../../ai-security/ai-infrastructure-security/mlops-llmops-pipeline-security.md#34-평가와-검증-게이트), [Model & Data Asset Protection 3.5 무결성: 서명과 불변성](../../ai-security/ai-infrastructure-security/model-data-asset-protection.md#35-무결성-서명과-불변성), [Data Poisoning & Backdoors 5.1 예방](../../ai-security/ml-security/ml-data-poisoning-backdoor.md#51-예방) |

## 3. 다른 도메인과의 연결

세부 번호(예: 2.1.1, 2.9.2)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행판 Outline(2026-08-01 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 2.1.1 데이터 수명주기 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.4 설계 원칙 | 수명주기를 설계 원칙으로 적용 |
| 2.1.2·2.1.3 분산·흐름 | [Domain 6](domain-6-legal-risk-and-compliance.md) 6.1 법적 요구, 6.2 개인정보 요구 | 위치·관할과 국외 이전(Cross-border Transfer) |
| 2.2 저장 구조 | [Domain 3](domain-3-cloud-platform-and-infrastructure-security.md) 3.1 인프라 구성요소 | 저장 구성요소와 테넌트 분리(Tenant Partitioning) |
| 2.3.1·2.3.6 키·비밀·인증서 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.3 보안 개념, [Domain 4](domain-4-cloud-application-security.md) 4.7 IAM 설계 | 키 통제 방식, 워크로드 신원으로 비밀 줄이기 |
| 2.3.3~2.3.5 마스킹·토큰화·DLP | [Domain 6](domain-6-legal-risk-and-compliance.md) 6.2 개인정보 요구, [Domain 4](domain-4-cloud-application-security.md) 4.6 클라우드 애플리케이션 아키텍처, [Domain 5](domain-5-cloud-security-operations.md) 5.2 인프라 운영 | 가명·익명 처리와 개인정보 보호 기준, 애플리케이션 계층의 적용, DLP 정책 운영·경보·예외 처리 |
| 2.4·2.5 발견·분류 | [Domain 3](domain-3-cloud-platform-and-infrastructure-security.md) 3.4 보안 통제(Security Control), [Domain 5](domain-5-cloud-security-operations.md) 5.2 인프라 운영 | 분류에 따른 통제와 태그 기반 정책의 운영 |
| 2.5 분류 | [Domain 6](domain-6-legal-risk-and-compliance.md) 6.2 개인정보 요구 | 분류 결과를 개인정보 보호·보존 의무의 입력으로 사용 |
| 2.6 IRM | [Domain 4](domain-4-cloud-application-security.md) 4.7 IAM 설계, [Domain 6](domain-6-legal-risk-and-compliance.md) 6.5 외부 위탁·계약 | 외부 협업자 신원과 권한 회수, 협력사 계약의 권리 부여·회수 조건 |
| 2.7.1~2.7.3 보존·삭제·보관 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.3 보안 개념, [Domain 3](domain-3-cloud-platform-and-infrastructure-security.md) 3.5 BC·DR 계획 | 암호 삭제, 백업 보존과 복구 |
| 2.7.4 법적 보존 | [Domain 6](domain-6-legal-risk-and-compliance.md) 6.1 법적 요구, [Domain 5](domain-5-cloud-security-operations.md) 5.4 디지털 포렌식(Digital Forensics) | 전자 증거 개시(eDiscovery)와 보존 의무, 조사 증거 보존(Evidence Preservation)과의 연계 |
| 2.8.1·2.8.2 데이터 이벤트 기록 | [Domain 5](domain-5-cloud-security-operations.md) 5.6 보안 운영 | 기록 수집과 탐지 |
| 2.8.3 관리 연속성·부인방지 | [Domain 5](domain-5-cloud-security-operations.md) 5.4 디지털 포렌식 | 증거 수집과 보존 |
| 2.9 AI·ML 데이터 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.6.2 데이터 출처 검증(Data Source Validation), [Domain 4](domain-4-cloud-application-security.md) 4.3 SDLC 적용, [Domain 5](domain-5-cloud-security-operations.md) 5.6 보안 운영, [Domain 6](domain-6-legal-risk-and-compliance.md) 6.1 법적 요구, 6.2 개인정보 요구 | 데이터 출처 검증, 파이프라인 검증, 운영 중 유출·프라이버시 공격 대응, AI 윤리·규제와 개인정보 요구 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 2.1 | 3 | 3 | 0 | 0 |
| 2.2 | 2 | 2 | 0 | 0 |
| 2.3 | 6 | 6 | 0 | 0 |
| 2.4 | 4 | 4 | 0 | 0 |
| 2.5 | 3 | 3 | 0 | 0 |
| 2.6 | 2 | 2 | 0 | 0 |
| 2.7 | 4 | 4 | 0 | 0 |
| 2.8 | 3 | 3 | 0 | 0 |
| 2.9 | 2 | 2 | 0 | 0 |
| 합계 | 29 | 29 | 0 | 0 |

모든 세부 목표가 지식베이스 문서로 연결된다. 이전에 목표 단위로만 연결되어 있던 2.1.1, 2.3.2, 2.5.1, 2.9.1, 2.9.2는 해당 문서의 절로 연결했다. 2.3.2의 부인방지는 해시가 아니라 디지털 서명이 제공함을 밝혀 서명 문서와 함께 연결했고, 2.9는 ML Security·AI Infrastructure Security·AI Governance의 프라이버시·무결성 절로 연결했다.

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법
- [Cloud Data Protection](../../cloud-security/data-protection/README.md), [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md), [ML Security](../../ai-security/ml-security/README.md)

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
