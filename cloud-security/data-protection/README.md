# Cloud Data Protection (클라우드 데이터 보호)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=연방 정보 처리 표준, RFC=IETF 표준·권고 문서 시리즈, IETF=국제 인터넷 표준화 기구, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, MITRE=미국 비영리 연구기관

클라우드에 두는 **데이터를 어디에 어떤 형태로 저장하고, 암호화 키와 비밀(Secret)·인증서(Certificate)를 누가 쥐고, 데이터가 어디로 흐르며, 어떻게 되돌리고 보관하고 지우는가**를 다루는 하위 영역이다.
클라우드에서는 저장소가 API 호출 하나로 만들어지고 설정값 하나로 공개되며, 데이터가 서비스 설정에 따라 여러 지역과 사본으로 퍼진다. 암호화 기능도 서비스가 제공하므로, 암호화가 "켜져 있는가"보다 **누가 복호화할 수 있고 누가 키를 통제하는가**가 보호 수준을 정한다.
중심 질문은 **데이터가 어디에 있고, 누가 읽을 수 있으며, 키는 누가 쥐고, 사고 뒤에 되돌릴 수 있고, 끝나면 지워지는가**다.

> 데이터 분류(Data Classification)·수명주기·보존·매체 삭제(Media Sanitization)와 암호·키 관리(Key Management)의 일반 개념은 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)와 [Cryptography](../../security-fundamentals/cryptography/README.md)에 있다. 이 하위 영역은 그 개념이 **클라우드에서 어떻게 달라지고, 사업자와 고객 중 누가 어느 통제를 맡는가**를 다룬다.

---

## 1. 클라우드 데이터 보호 지도

### 1.1 두고 → 잠그고 → 관리하고 → 되돌리고 → 지운다

| 활동 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 저장소 보호 (Storage Security) | 데이터를 어떤 저장소에 두고, 그 저장소는 어떻게 노출되는가? | 저장소 유형(객체·볼륨·파일·데이터베이스·임시·장기 보관), 유형별 위협, 공개 설정과 접근 경로, 데이터 분산(Data Dispersion), 스냅숏(Snapshot)과 복제본(Replica)의 접근 | [01](cloud-storage-security.md) |
| 암호화와 키 관리 (Encryption & Key Management) | 누가 데이터를 복호화할 수 있는가? | 저장·전송 중 암호화(Encryption in Transit)의 클라우드 적용, 서버 측과 클라이언트 측 암호화(Client-side Encryption), 사업자 관리 키(Provider-Managed Key)·고객 관리 키(Customer-Managed Key)·외부 키 저장소, 키 관리 서비스(KMS:Key Management Service)와 클라우드 HSM(Hardware Security Module)의 책임 경계, 키 권한과 회전·폐기 | [02](cloud-encryption-key-management.md) |
| 비밀·인증서 관리 (Secrets & Certificates) | 접속 정보와 인증서를 어디에 두고 어떻게 바꾸는가? | 비밀 저장·주입·회전, 코드·이미지·설정에 남는 비밀, 인증서 발급·갱신·폐기와 만료 장애, 사설 인증 기관(CA:Certificate Authority) 서비스 | [03](cloud-secrets-certificates.md) |
| 데이터 거버넌스 (Data Governance) | 데이터가 어디에 무엇이 있고 어디로 흐르는가? | 수명주기 단계별 통제, 데이터 위치·지역·계정 간 흐름, 구조·반정형(Semi-structured)·비정형(Unstructured) 데이터 발견(Data Discovery), 데이터 매핑과 태깅, 문서 권한 관리(IRM:Information Rights Management), 마스킹·토큰화(Tokenization)·데이터 유출 방지(DLP:Data Loss Prevention)의 배치 | [04](cloud-data-governance.md) |
| 백업·보관·보존 (Backup, Archive & Retention) | 사고 뒤에 되돌릴 수 있고, 보관과 삭제가 정책대로 되는가? | 백업·스냅숏·복제·아카이브의 구분, 보존 정책과 수명주기 규칙(Lifecycle Rule), 변경 불가 저장(Immutable Storage)과 객체 잠금(Object Lock), 계정 분리 백업, 법적 보존(Legal Hold), 복구 시험, 삭제와 잔존 사본 | [05](cloud-backup-archive-retention.md) |

- 다섯 활동은 이 지식베이스가 문서 배치를 위해 나눈 관점이며, 특정 표준의 공식 단계가 아니다. 실제로는 한 데이터가 저장소(01)에 있고, 키(02)로 보호되고, 접속 정보(03)로 접근되고, 정책(04)에 따라 흐르고, 백업(05)으로 복제되므로 문제가 한 활동에서 끝나지 않는다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    G["데이터 거버넌스<br>04"] --> S["저장소<br>01"]
    S --> E["암호화·키<br>02"]
    E --> K["비밀·인증서<br>03"]
    S --> B["백업·보관·삭제<br>05"]
    E --> B
    G --> B
```

텍스트 설명: 데이터 거버넌스(04)가 데이터의 위치·분류·흐름 정책을 정하고, 그 정책이 저장소(01)에 적용된다. 저장소의 데이터는 암호화와 키 통제(02)로 보호되며, 키와 접속 정보를 쓰는 서비스는 비밀·인증서 관리(03)에 의존한다. 저장소와 키, 정책은 모두 백업·보관·삭제(05)에 영향을 준다. 백업에도 같은 암호화·키·보존 정책이 적용되기 때문이다. 이 그림은 설명용 모델이다.

### 1.2 클라우드에서 달라지는 것

| 일반 환경 | 클라우드에서 | 데이터 보호에 미치는 영향 |
|---------|------------|------------------------|
| 저장소는 장비를 구매·설치해 만들고 접근은 내부 망으로 제한 | 저장소를 관리 API로 즉시 만들고, 서비스에 따라 공개 접근이나 서명 기반 접근 주소를 설정으로 열 수 있음 | 설정 오류가 곧바로 노출 경로가 될 수 있어 공개 설정과 공유 설정의 점검이 핵심 → [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |
| 데이터 위치는 시설 단위로 알 수 있음 | 지역 선택, 복제 설정, 서비스의 내부 사본·백업 위치에 따라 데이터가 여러 곳에 존재함 | 위치와 사본을 설정과 계약·보증 자료로 확인하고, 계정 간·지역 간 흐름을 통제 → [Cloud Legal & Privacy](../posture-compliance/cloud-legal-privacy.md) |
| 암호화는 선택해 구축 | 많은 저장 서비스가 암호화 기능을 제공하고, 키 관리 서비스와 연동됨. 기본값과 지원 범위는 서비스마다 다름 | "암호화됨"이라는 표시만으로 위협이 줄지 않고, 복호화 권한자와 키 통제 주체를 확인 |
| 키는 조직의 키 관리 시스템에서 관리 | 키를 사업자 관리, 고객이 사업자 서비스에서 관리(고객 관리 키), 고객이 키 재료(Key Material)를 외부에서 관리하거나 요청마다 제공, 데이터를 보내기 전 고객 애플리케이션에서 암호화(클라이언트 측 암호화)하는 방식이 있으며 서비스마다 지원이 다름. 고객 관리 키는 키 정책을 고객이 정해도 키 재료와 암호 연산(Cryptographic Operation)이 사업자 인프라에 있을 수 있어 외부 키 관리와 같지 않음 | 키 재료의 위치, 암호 연산 수행 위치, 통제 범위, 장애·접근 제한 시의 영향이 방식마다 달라짐. 외부 키 관리는 키 가용성(Availability)·성능 운영 부담이 고객 쪽으로 더 옮겨 감 |
| 비밀은 서버 설정 파일과 사람의 관리 | 자동 생성되는 워크로드가 비밀을 주입받고, 코드·이미지·IaC(Infrastructure as Code)에 비밀이 섞이기 쉬움 | 비밀을 코드 밖에서 관리하고, 가능하면 장기 비밀(Long-lived Secrets) 자체를 줄임 → [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md) |
| 삭제는 매체를 직접 지우거나 파기 | 고객은 물리 매체를 직접 지우거나 확인하기 어려움 | 논리 삭제, 암호 삭제(Cryptographic Erase) 같은 수단의 조건과 한계를 확인 → [Media Sanitization 3.3 암호 삭제](../../security-fundamentals/asset-data-security/media-sanitization.md#33-암호-삭제) |
| 백업은 별도 장비·장소에 보관 | 백업이 같은 계정·같은 관리자 권한 안에 있기 쉬움 | 운영 계정이 침해되어도 백업이 지워지지 않도록 권한·계정·삭제 방지를 분리 |

### 1.3 책임 분담

데이터 보호 통제는 서비스 모델에 따라 사업자와 고객의 몫이 달라진다. 아래는 일반적인 경향이며, 실제 분담은 서비스와 계약으로 확인한다 → [Shared Responsibility Model](../fundamentals/shared-responsibility-model.md)

| 통제 | 사업자가 주로 하는 것 | 고객이 주로 하는 것 |
|------|------------------|------------------|
| 저장소 | 물리 매체, 저장 기반의 가용성(Availability)·내구성(Durability), 서비스 내부 격리 | 저장소 접근 정책·공개 설정, 데이터 위치(지역) 선택, 사용 서비스 선택 |
| 암호화 | 암호화 기능 제공, 기본 암호화(제공하는 경우), 사업자 관리 키의 보호 | 암호화 적용 여부와 방식 선택, 고객 관리 키의 정책·회전·폐기, 클라이언트 측 암호화 구현 |
| 비밀·인증서 | 비밀·인증서 관리 서비스 제공과 서비스 자체의 보호 | 무엇을 어디에 저장하고 누가 읽는지, 회전 주기, 코드·이미지에 남은 비밀 |
| 데이터 거버넌스 | 위치·복제 설정 수단과 기록 제공 | 분류·태깅·흐름 정책, 접근 기록 감시, 데이터 위치 선택 |
| 백업·보관 | 서비스 자체 백업 기능, 내구성·복제 기능, 사업자 자체 복구(서비스 모델에 따라) | 백업 대상·주기·보존, 복구 시험, 법적 보존 구현 |

- SaaS(Software as a Service)에서는 데이터 저장 방식과 내보내기·백업 수단이 사업자 기능에 크게 의존하므로, 고객이 직접 할 수 있는 통제가 줄고 계약과 보증 자료의 비중이 커진다. 서비스 모델과 관계없이 고객 데이터와 신원에 대한 고객 책임은 남는다.
- 고객 관리 키를 쓴다고 암호화 책임 전체가 고객으로 넘어가지는 않는다. 사업자는 암호 모듈(Cryptographic Module)과 키 관리 서비스 인프라를 운영하고, 고객은 키 접근 정책·사용 권한·회전·폐기를 맡는 식으로 나뉜다.
- 사업자의 내구성·가용성(데이터가 손실되지 않게 복제·보존하는 것)과 고객의 백업(특정 시점 사본(Point-in-time Copy)을 별도로 보관하고 복구하는 것)은 같은 개념이 아니다. 복제·내구성 기능만으로 고객의 백업·복구 요구가 충족되지는 않는다.
- 이 표는 일반적인 책임 영역을 설명하는 참고 모델이며, 법률상 책임의 최종 귀속을 뜻하지 않는다. 실제 분담은 서비스 모델, 개별 서비스 기능, 설정, 계약에 따라 달라진다.

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 자산·데이터 보안 | [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md), [Asset & Data Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md) | 클라우드 저장소와 데이터 위치 |
| 데이터 분류 | [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md) | 태그·라벨로 분류를 자원에 붙이는 방법과 한계 |
| 수명주기와 상태 | [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md) | 클라우드 수명주기 단계별 통제와 계정·지역 간 흐름 |
| 데이터 보호 기술 | [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md) | 마스킹·토큰화·DLP·CASB의 클라우드 배치 위치 |
| 보존과 폐기 | [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md) | 보존 정책 구현 수단, 사업자 삭제의 한계, 잔존 사본 |
| 암호와 키 관리 | [Key Management](../../security-fundamentals/cryptography/key-management.md), [Symmetric Encryption](../../security-fundamentals/cryptography/symmetric-encryption.md) | 키 통제 주체별 방식과 서비스 책임 경계 |
| 인증서와 PKI | [PKI & Certificates](../../security-fundamentals/pki-identity/pki-certificates.md) | 클라우드의 인증서 자동 발급·만료 장애 |
| 암호 적용 지도 | [Cryptography in Practice 3.2 Cloud](../../security-fundamentals/cryptography/cryptography-in-practice.md#32-cloud) | 저장소별 암호화와 키 방식의 상세 |
| 백업과 복구 | [Recovery Strategies](../../security-fundamentals/business-continuity/recovery-strategies.md), [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud) | 클라우드 백업·복제의 보안 통제(Security Control) |

- 일반 개념은 다시 설명하지 않고 링크한다. 이 하위 영역의 문서는 "클라우드에서 무엇이 달라지는가"와 "누가 그 통제를 맡는가"에 집중한다.

### 1.5 다른 Cloud 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [Cloud Security Fundamentals](../fundamentals/README.md) | 저장 구성요소([Cloud Infrastructure Components](../fundamentals/cloud-infrastructure-components.md))와 하드웨어 기반 보호([Virtualization Security](../fundamentals/virtualization-security.md))가 이 하위 영역의 바탕, 공동 책임(Shared Responsibility)이 통제 분담의 기준 |
| [Cloud IAM](../iam/README.md) | 저장소 접근과 키 사용 권한이 IAM 정책으로 정해지므로 두 하위 영역을 함께 봐야 함. 키 관리 권한과 데이터 사용 권한의 분리가 핵심 |
| [Cloud Native Security](../cloud-native/README.md) | 컨테이너·Kubernetes의 Secret, 이미지에 남는 비밀, 서버리스 함수의 환경 변수가 비밀 관리(Secrets Management)와 맞닿음 |
| [Cloud Network Security](../network-security/README.md) | 관리형 저장소로 가는 접근 경로(사설 연결 등)와 전송 중 암호화 |
| [Cloud Security Operations](../cloud-security-operations/README.md) | 데이터 접근·키 사용·스냅숏 생성 같은 이벤트의 기록과 탐지 → [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |
| [Cloud Posture & Compliance](../posture-compliance/README.md) | 공개 설정·암호화 설정의 기준선(Baseline)과 지속 점검, 데이터 위치와 삭제의 법적 요구, 사업자 계약의 데이터 조항 |
| [Cloud Security Assessment](../assessment/README.md) | 데이터 보호 점검 항목은 [Cloud Security Checklist](../assessment/cloud-security-checklist.md)에 있고, 이 하위 영역은 그 항목의 설명 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Storage Security](cloud-storage-security.md) | 저장소 유형(객체·볼륨·파일·데이터베이스·임시·장기 보관 등)과 유형별 위협, 공개 설정과 접근 경로(정책·서명 기반 접근 주소), 스냅숏·복제본의 노출, 임시 저장소(Ephemeral Storage)의 잔존 데이터, 데이터 분산의 보안 영향, 서비스 모델별 책임 | 핵심 |
| 02 | [Cloud Encryption & Key Management](cloud-encryption-key-management.md) | 저장·전송 중 암호화의 클라우드 적용, 서버 측과 클라이언트 측 암호화의 차이, 키 통제 방식(사업자 관리 키·고객 관리 키·외부 키 저장소, 사용자 지정 키 가져오기(BYOK)), 키 관리 서비스와 클라우드 HSM의 책임 경계, 키 권한 분리·회전·폐기와 암호 삭제, 암호화만으로 부족한 경우 | 핵심 |
| 03 | [Cloud Secrets & Certificates](cloud-secrets-certificates.md) | 비밀의 종류와 흔한 유출 경로, 비밀 관리 서비스·주입·회전·단기 자격 증명(Short-lived Credential), 코드·이미지·IaC·로그에 남는 비밀, 인증서 발급·갱신·폐기와 자동화, 만료 장애, 사설 CA, 비밀 관리 자체의 위험 | 핵심 |
| 04 | [Cloud Data Governance](cloud-data-governance.md) | 클라우드 수명주기 단계별 통제, 데이터 위치·지역·계정 간 흐름, 구조·반정형·비정형 데이터 발견, 데이터 매핑과 태깅, 클라우드의 마스킹·토큰화·DLP 배치, SaaS 문서 권한 관리 | 확장 |
| 05 | [Cloud Backup, Archive & Retention](cloud-backup-archive-retention.md) | 백업·스냅숏·복제·아카이브의 구분, 보존 정책과 수명주기 규칙, 변경 불가 저장·객체 잠금, 계정·키 분리 백업, 법적 보존의 구현, 복구 시험, 호스트·게스트 OS 백업·복구 설정, 삭제와 잔존 사본 | 핵심 |

- **핵심 과정(01·02·03·05)**: 데이터를 어디에 두고(01), 누가 복호화할 수 있는지 정하고(02), 접속 정보와 인증서를 안전하게 다루고(03), 사고 뒤 되돌리고 지우는 방법(05)을 익힌다.
- **확장 과정(04)**: 데이터 분류·위치·흐름을 조직 차원에서 통제해야 할 때 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 키 관리 일반 | [Key Management](../../security-fundamentals/cryptography/key-management.md)는 키 수명주기·KEK/DEK·HSM 일반, 02는 클라우드 키 통제 방식과 서비스 책임 경계 |
| 하드웨어 기반 보호 | [Virtualization Security](../fundamentals/virtualization-security.md)는 HSM·TPM(Trusted Platform Module)이 클라우드에서 누구 책임인가, 02는 키 관리 서비스 안에서의 쓰임 |
| 비밀과 신원 | [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md)는 장기 비밀을 줄이는 신원 설계, 03은 남는 비밀과 인증서의 저장·회전 |
| 컨테이너 비밀 | [Container Security](../cloud-native/container-security.md)와 [Kubernetes Security](../cloud-native/kubernetes-security.md)는 이미지·클러스터 Secret의 설정, 03은 비밀 관리 서비스와 수명주기 |
| 데이터 보호 기술 | [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md)는 DLP·마스킹·토큰화·CASB의 원리, 04는 클라우드 어디에 배치하는가 |
| 삭제와 보존 | [Data Retention & Disposal](../../security-fundamentals/asset-data-security/data-retention-disposal.md)·[Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md)은 일반 원리, [Cloud Legal & Privacy](../posture-compliance/cloud-legal-privacy.md)는 삭제 확인의 법적 요구, 05는 보존·삭제의 기술 구현 |
| 데이터 위치 | [Cloud Legal & Privacy](../posture-compliance/cloud-legal-privacy.md)는 어느 법이 적용되는가, 04는 위치를 설정·기록으로 통제하는 방법 |
| 접근 기록 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md)은 데이터 이벤트의 기록·보존, 01~05는 어떤 이벤트가 중요한지 |
| 백업과 업무 연속성 | [Recovery Strategies](../../security-fundamentals/business-continuity/recovery-strategies.md)는 복구 전략(Recovery Strategy) 일반, 05는 클라우드 백업의 보안 통제 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>저장소"] --> B["02<br>암호화·키"]
    B --> C["03<br>비밀·인증서"]
    A --> D["04<br>거버넌스"]
    A --> E["05<br>백업·보존"]
    B --> E
```

텍스트 설명: 01에서 저장소 유형과 노출 경로를 먼저 이해하면, 02에서 그 저장소의 데이터를 누가 복호화하는지 이어서 볼 수 있다. 03은 키와 서비스가 쓰는 접속 정보·인증서를 다루므로 02 뒤에 읽는다. 04는 01의 저장소 위에 분류·위치·흐름 정책을 얹고, 05는 01의 저장소와 02의 키를 전제로 백업·보존·삭제를 다룬다.

### 권장 학습 우선순위

1. **데이터가 어디에 있고 어떻게 노출되는가** — 저장소 유형과 위협 (01)
2. **누가 복호화할 수 있는가** — 암호화·키 통제 방식 (02)
3. **접속 정보와 인증서는 어떻게 다루는가** — 비밀·인증서 (03)
4. **사고 뒤에 되돌리고 지울 수 있는가** — 백업·보존·삭제 (05)
5. **필요에 따라** — 조직 차원의 데이터 위치·흐름 통제는 04

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 키 관리 | 지침 | *NIST SP 800-57 Part 1 Rev. 5* — 키 유형·수명주기·사용 기간(Cryptoperiod)·키 침해 대응(Key Compromise Recovery) 등 키 관리 일반 지침(Recommendation for Key Management: Part 1 – General) | [02](cloud-encryption-key-management.md), [03](cloud-secrets-certificates.md), [05](cloud-backup-archive-retention.md) |
| 암호 모듈 | 표준 | *FIPS 140-3* — 암호 모듈의 보안 요구(Security Requirements for Cryptographic Modules). 클라우드 키 관리 서비스·HSM의 검증 주장은 인증서가 적용되는 모듈, 버전, 운영 환경, 승인 모드(Approved Mode), 알고리즘 범위를 확인해야 하며, 서비스 전체나 모든 데이터 처리 경로의 보증이 아님 | [02](cloud-encryption-key-management.md) |
| 저장 보안 | 국제표준 | *ISO/IEC 27040* — 저장 환경의 계획·설계·운영·보호를 다루는 저장 보안 표준(Storage security). 유료 표준이므로 명칭·역할만 둔다 | [01](cloud-storage-security.md), [05](cloud-backup-archive-retention.md) |
| 저장 인프라 | 지침 | *NIST SP 800-209* — 저장 인프라의 보안 지침(Security Guidelines for Storage Infrastructure). 개정판 Rev. 1은 초기 공개 초안(Initial Public Draft)이며 최종판이 아니므로 현행 최종 지침과 구분해 참조 | [01](cloud-storage-security.md) |
| 클라우드 통제 지침 | 국제표준 | *ISO/IEC 27017* — 클라우드 서비스 이용자·제공자별 보안 통제 지침(Code of practice for information security controls based on *ISO/IEC 27002* for cloud services). 유료 표준 | [01](cloud-storage-security.md)~[05](cloud-backup-archive-retention.md) |
| 클라우드 개인정보 | 국제표준 | *ISO/IEC 27018* — 퍼블릭 클라우드에서 개인정보 처리자(PII Processor)로 활동하는 사업자를 위한 보호 지침. 유료 표준 | [04](cloud-data-governance.md), [05](cloud-backup-archive-retention.md) |
| 클라우드 통제 | 업계 지침 | CSA CCM 4.1 — 암호화·키 관리(CEK), 데이터 보안·개인정보 수명주기 관리(DSP, 영문 도메인 명칭 Data Security and Privacy Lifecycle Management), 업무 연속성 관리와 운영 복원력(BCR) 등의 도메인 | [01](cloud-storage-security.md)~[05](cloud-backup-archive-retention.md) |
| 매체 삭제 | 지침 | *NIST SP 800-88 Rev. 2* — 매체 삭제 프로그램(Media Sanitization Program)과 Clear·Purge·Destroy 방법. 암호 삭제는 Purge의 한 기법으로 다룸 | [05](cloud-backup-archive-retention.md) |
| 비상 계획 | 지침 | *NIST SP 800-34 Rev. 1* — 백업·복구를 포함한 비상 계획 지침(Contingency Planning Guide for Federal Information Systems) | [05](cloud-backup-archive-retention.md) |
| 인증서 | 표준 | *RFC 5280* — X.509 인증서·인증서 폐기(Certificate Revocation) 목록 프로파일, *RFC 8555* — 인증서 자동 관리 프로토콜(ACME:Automatic Certificate Management Environment, 계정·발급·식별자 소유 검증(Identifier Validation, Challenge)·폐기) | [03](cloud-secrets-certificates.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge) — 클라우드 저장소 접근·유출·파괴 관련 기법과 자격 증명 접근(Credential Access) 기법. 모든 위협을 담은 완전한 목록이 아님 | [01](cloud-storage-security.md), [03](cloud-secrets-certificates.md), [05](cloud-backup-archive-retention.md) |

- 성격 열의 구분은 [Cloud Posture & Compliance 3. 기준 표준](../posture-compliance/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 표준의 요구와 사업자의 실제 구현은 다르다. 저장 서비스의 암호화 방식·기본값·키 통제 옵션은 사업자와 서비스마다 달라서, 각 문서는 일반 원리와 확인할 질문을 쓰고 사업자별 동작은 단정하지 않는다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)와 [Security Fundamentals References](../../security-fundamentals/references/README.md)에 있다.

---

## 4. 범위 경계

- **데이터 분류·수명주기·보존·매체 삭제의 일반 개념** → [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)
- **암호 알고리즘, 키 관리 일반, TLS의 원리** → [Cryptography](../../security-fundamentals/cryptography/README.md)
- **PKI와 인증서 일반** → [PKI & Identity](../../security-fundamentals/pki-identity/README.md)
- **클라우드 신원·정책·특권 접근** → [Identity & Access Management](../iam/README.md)
- **컨테이너·Kubernetes·서버리스의 Secret 설정** → [Cloud Native Security](../cloud-native/README.md)
- **가상 사설 네트워크·사설 연결·전송 구간 통제** → [Cloud Network Security](../network-security/README.md)
- **데이터 이벤트의 기록·보존·분석** → [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md)
- **관할·eDiscovery·개인정보 법, 계약상 데이터 조항** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **공개 설정·암호화 설정의 기준선과 지속 점검** → [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md), [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md)
- **AI 학습 데이터(Training Data)·모델의 보호** → [AI Security](../../ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 데이터 보호 주제 |
|------|--------------------------|
| 5G | 클라우드에 배치한 5G 망 기능(NF:Network Function)이 가입자 데이터와 키를 다룰 때의 저장·키 통제 → [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md), [5G Key Hierarchy](../../5g-security/fundamentals/key-hierarchy.md) |
| AI | 학습 데이터·모델·임베딩 저장소의 보호와 접근 통제(Access Control) → [AI Security](../../ai-security/README.md) |
| PQC | 장기 보관 데이터의 암호화는 양자 컴퓨터(Quantum Computer) 위협 시점과 보관 기간을 함께 본다 → [PQC Fundamentals](../../pqc-security/fundamentals/README.md), [PQC Migration](../../pqc-security/migration/README.md) |
| Web | 업로드·다운로드·서명 기반 접근 주소 같은 애플리케이션의 저장소 이용 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
