# Asset & Data Security (자산·데이터 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 보고서, FIPS=미국 연방 정보처리 표준, ISO/IEC=국제표준화기구/국제전기기술위원회, IEEE=국제전기전자기술자협회

조직이 **무엇을 가지고 있고, 그것이 얼마나 중요하며, 생성부터 폐기까지 어떻게 다뤄야 하는가**를 다루는 하위 영역이다.
암호·접근 통제(Access Control)·로깅 같은 통제는 "무엇을 보호하는가"가 정해져야 수준을 정할 수 있다. 이 영역은 그 출발점인 자산 식별과 분류, 그리고 데이터가 거치는 수명주기 전체의 보호를 정리한다.
중심 질문은 **데이터의 가치와 상태에 따라 어떤 보호 요구를 적용하고, 그 보호가 수명주기 끝까지 유지되는가**다.

> **구분 주의**: 개인정보 보호의 법·원칙·처리 주체 역할은 [Privacy](../governance-risk-compliance/privacy.md)에, 암호화 알고리즘과 키 관리(Key Management)는 [Cryptography](../cryptography/README.md)에 있다.
> 이 영역은 그 위에서 **어떤 데이터를 어느 등급으로 보고, 등급과 상태에 따라 어떤 통제를 고르며, 언제 어떻게 없애는가**를 다룬다.

---

## 1. 자산·데이터 보안 지도

### 1.1 식별 → 분류 → 처리 → 보호 → 보존·폐기

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 식별 (Identification) | 무엇을 가지고 있고, 어디에 있으며, 누가 책임지는가? | 정보와 관련 자산(시스템·기기·서비스·무형 자산)의 목록, 데이터 발견(Data Discovery), 소유자 지정, 자산 수명주기 | [01](asset-data-fundamentals.md) |
| 분류 (Classification) | 얼마나 중요한가? | 가치와 위험(기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability) 영향)에 따른 등급, 표시, 집적(Aggregation)·재분류(Reclassification) | [02](data-classification.md) |
| 처리 (Handling) | 등급마다 어떻게 다루는가? | 등급별 접근·저장·전송·공유·출력 규칙 | [02](data-classification.md) |
| 보호 (Protection) | 수명주기와 상태마다 무엇을 지키는가? | 수집 최소화, 데이터 흐름(Data Flow), 무결성, 저장·전송·사용 중 보호, 기준 선택(Baseline Selection)과 조정 | [03](data-lifecycle-states.md) |
| 보호 기술 (Protection Technologies) | 어떤 기술로 노출과 유출을 줄이는가? | 데이터 유출 방지(DLP:Data Loss Prevention), 문서 권한 관리(DRM:Digital Rights Management), 클라우드 접근 보안 중개(CASB:Cloud Access Security Broker), 마스킹·토큰화(Tokenization) | [04](data-protection-technologies.md) |
| 보존·폐기 (Retention·Disposal) | 언제까지 두고, 언제 없애는가? | 보존 기간(Retention Period)과 삭제 일정, 법적 보존(Legal Hold)과의 충돌, 백업·복제본, 위탁 삭제 확인 | [05](data-retention-disposal.md) |
| 매체 삭제(Media Sanitization) | 어떻게 확실히 없앴다고 보증하는가? | 데이터 잔존(Data Remanence), 삭제 방법(Clear·Purge·Destroy), 암호 삭제(Cryptographic Erase), 검증과 타당성 확인(Validation) | [06](media-sanitization.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["식별<br>목록·소유자"] --> B["분류<br>등급·표시"]
    B --> C["처리 요구<br>등급별 규칙"]
    C --> D["수명주기 보호<br>상태별 통제"]
    D --> E["보존·폐기<br>기간·삭제"]
    E --> F["매체 삭제<br>검증·확인"]
    D --- N(["내용·결합·목적·환경 변경 시<br>목록·등급 재검토"]) --> A
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N aux
```

텍스트 설명: 자산을 식별·등록하고 정보의 가치와 위험에 따라 분류한 뒤, 분류 결과에 맞는 처리·접근·보호 요구를 정한다. 정보의 생성부터 저장·사용·전송·보관·폐기까지 수명주기 전반에 통제를 적용하고, 보존 기간이 끝난 데이터와 매체는 확인 가능한 방법으로 없앤다.
정보의 내용·결합·사용 목적·환경이 바뀌면 수명주기 어느 시점에서든 자산 목록(Asset Inventory)과 분류를 다시 본다. 분류는 한 번 하고 끝나는 절차가 아니다. 이 그림은 설명용 모델이며, 엄격한 순차 절차나 특정 표준의 고정 단계가 아니다.

### 1.2 같은 데이터, 다른 역할

데이터에는 여러 주체가 서로 다른 책임으로 관여한다. 소유자·관리 담당자(Custodian)는 **정보보안·정보 자산 거버넌스에서 흔히 쓰는 역할 구분**이고, Controller·Processor·정보 주체(Data Subject)는 **개인정보 법(GDPR:General Data Protection Regulation 등)의 역할 체계**다. 두 체계는 별개다.

| 역할 | 체계 | 뜻 (요약) |
|------|------|----------|
| 데이터 소유자 (Data Owner) | 거버넌스 | 데이터의 업무적 가치, 분류, 보호 요구, 접근 승인에 책임 |
| 관리 담당자 (Custodian) | 거버넌스 | 소유자가 정한 요구에 따라 저장·백업·접근 통제·운영을 수행 |
| 사용자 (User) | 거버넌스 | 조직이 정한 권한과 목적 범위 안에서 정보를 이용 |
| Controller | 개인정보 법 | 단독 또는 공동으로 개인정보 처리의 목적과 수단을 결정하는 주체(공동 결정이면 Joint Controller) |
| Processor | 개인정보 법 | Controller를 대신해 개인정보를 처리하는 주체 |
| 정보 주체 (Data Subject) | 개인정보 법 | 개인정보가 관련된, 식별되었거나 식별할 수 있는 자연인 |

- 소유자·관리 담당자는 모든 표준·법령에서 같은 뜻으로 정의된 법적 역할이 아니다. 데이터 소유자라는 명칭만으로 GDPR상 Controller 지위가 정해지지 않으며, 법적 지위는 실제로 처리 목적과 수단을 누가 결정하는지로 판단한다.
- 역할 전반은 [Security Governance Fundamentals 3.2 역할과 책임](../governance-risk-compliance/security-governance-fundamentals.md#32-역할과-책임), 개인정보 처리 주체의 역할은 [Privacy 3.2 처리 주체의 역할](../governance-risk-compliance/privacy.md#32-처리-주체의-역할)에 있다. 이 영역의 01에서는 두 체계를 데이터 수명주기(Data Lifecycle)의 책임으로 잇는다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 자산·데이터 보안과의 관계 |
|-----------|---------------------------|
| [Cryptography](../cryptography/README.md) | 저장·전송 중 데이터 암호화, 키 관리, 암호 삭제의 전제 → [Key Management](../cryptography/key-management.md) |
| [Access Control](../access-control/README.md) | 분류 등급이 접근 정책의 입력이 된다 → [Access Control Fundamentals](../access-control/access-control-fundamentals.md) |
| [Governance, Risk & Compliance](../governance-risk-compliance/README.md) | 분류·처리 정책, 자산 소유자와 위험 수용(Risk Acceptance), 개인정보 원칙, 보존 의무와 법적 보존 → [Privacy](../governance-risk-compliance/privacy.md), [Legal, Regulatory & Investigations](../governance-risk-compliance/legal-regulatory-investigations.md) |
| [Security Operations](../security-operations/README.md) | 운영 자산 목록과 취약점 관리(Vulnerability Management), 데이터 유출 탐지 → [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md) |
| [Security Architecture](../security-architecture/README.md) | 백업과 복구 설계 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| [Threat Modeling](../threat-modeling/README.md) | 분류 결과가 위험 평가의 영향 판단 기준이 된다 → [Risk Assessment](../threat-modeling/risk-assessment.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Asset & Data Security Fundamentals](asset-data-fundamentals.md) | 자산의 범위(정보와 관련 자산, 유형·무형), 자산 목록과 관리, 데이터 발견(Data Discovery), 소유권과 데이터 역할(거버넌스·개인정보 법 두 체계), 자산 수명주기와 지원 종료(EOL:End of Life·EOS:End of Support) 자산의 보존·대체 | 핵심 |
| 02 | [Data Classification & Handling](data-classification.md) | 분류의 목적과 기준(가치와 기밀성·무결성·가용성 영향, *FIPS 199*의 보안 범주화(Security Categorization)), 정부·민간 분류 체계의 예, 등급 수 정하기, 표시·라벨링(Marking·Labeling), 자산 분류, 등급별 처리 요구, 집적(Aggregation)과 재분류 | 핵심 |
| 03 | [Data Lifecycle & States](data-lifecycle-states.md) | 수명주기 단계(생성·수집·저장·사용·전송·보관), 수집 최소화, 데이터 위치, 데이터 흐름과 계보(Lineage), 무결성 유지, 저장 중·전송 중·사용 중 데이터(Data at Rest·Data in Transit·Data in Use)와 상태별 통제, 기준 선택과 범위 지정·조정(Scoping·Tailoring), 접근 통제·암호화와의 연결 | 핵심 |
| 04 | [Data Protection Technologies](data-protection-technologies.md) | 성격이 다른 보호 기술의 구분과 배치: DLP(Data Loss Prevention, 유출 탐지·차단), DRM·문서 권한 관리(사용·재배포 통제), CASB(Cloud Access Security Broker, 클라우드 이용 가시성·정책 집행), 마스킹·토큰화(노출·식별 가능성 축소 — 가명·익명 처리(Anonymization)와 구분), 데이터 발견·추적 도구 | 핵심 |
| 05 | [Data Retention & Disposal](data-retention-disposal.md) | 보존 기간과 삭제 일정(무기한 보관 방지), 보존 정책과 법적 보존의 충돌(삭제 보류·접근 제한·해제 후 삭제 재개), 운영 데이터와 백업·복제본·스냅숏의 삭제 차이, 공급자·클라우드 사업자의 삭제 수행과 증적 확인 | 핵심 |
| 06 | [Media Sanitization](media-sanitization.md) | 데이터 잔존(Data Remanence), 파일 삭제·포맷·초기화와 매체 삭제의 차이, 삭제 방법(Clear·Purge·Destroy), 암호 삭제(Cryptographic Erase)의 조건, 매체 유형별 차이(HDD:Hard Disk Drive·SSD:Solid State Drive·모바일·클라우드), 검증(Verification)과 타당성 확인(Validation), 매체 관리(표시·보관·운반·추적)와 기록 | 핵심 |
| 07 | [Asset & Data Security in Practice](asset-data-in-practice.md) | Web·Cloud·5G·AI의 데이터 분류·보호 적용, 데이터 발견·분류 도구의 한계, 점검 방법 | 확장 |

- **핵심 과정(01~06)**: 무엇이 있는지 알고, 얼마나 중요한지 정하고, 수명주기와 상태에 맞게 보호하고, 보존 기간이 끝나면 확실히 없애는 흐름을 다룬다.
- **확장 과정(07)**: 영역별 적용과 점검으로 잇는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 개인정보 | Governance, Risk & Compliance의 [Privacy](../governance-risk-compliance/privacy.md)는 법·원칙·처리 주체의 법적 의무·정보 주체 권리·영향 평가, 이 영역은 개인정보를 포함한 모든 데이터의 분류·민감 정보 식별·마스킹·토큰화·재식별 위험·폐기 |
| 암호화 | [Cryptography](../cryptography/README.md)는 알고리즘·키 수명주기·키 파기, 03은 데이터 상태별로 어디에 암호화를 적용하는가, 06은 암호 삭제의 목적·조건·검증 |
| 보존과 법적 보존 | 05는 기술적 보존·삭제 통제와 법적 보존 상태의 처리, [Legal, Regulatory & Investigations 3.7 증거와 법적 보존](../governance-risk-compliance/legal-regulatory-investigations.md#37-증거와-법적-보존)은 법정 보존 기간·소송·조사 대비 보존 의무 |
| 자산 목록 | 01은 정보와 관련 자산 전체의 목록과 소유권, [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md)는 운영 IT 자산의 취약점 관리 |
| 백업 | 05는 백업·복제본의 보존·삭제, [Resilience & Recovery](../security-architecture/resilience-recovery.md)는 복구 설계, [Business Continuity](../business-continuity/README.md)는 연속성 계획 |
| 데이터 유출 탐지 | 04는 DLP의 정책과 배치, [Threat Detection](../security-operations/threat-detection.md)은 경보 탐지 일반 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>자산·역할"] --> B["02<br>분류·처리"]
    B --> C["03<br>수명주기·상태"]
    C --> D["04<br>보호 기술"]
    C --> E["05<br>보존·폐기"]
    E --> F["06<br>매체 삭제"]
    D --> G["07<br>실무 적용"]
    F --> G
```

텍스트 설명: 01에서 자산과 책임자를 정해야 02에서 분류하고 처리 요구를 정할 수 있다. 분류 결과는 수명주기와 상태별 통제(03)의 기준이 되고, 03의 통제는 보호 기술(04)로 구현된다. 수명주기의 끝은 보존·폐기(05)와 매체 삭제(06)로 이어지며, 07에서 영역별 적용과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **무엇이 있고 누가 책임지나** — 자산 목록과 역할 (01)
2. **얼마나 중요한가** — 분류와 처리 요구 (02)
3. **어떻게 보호하나** — 수명주기·상태별 통제와 보호 기술 (03, 04)
4. **언제 어떻게 없애나** — 보존·폐기와 매체 삭제 (05, 06)
5. **실제 적용** — 영역별 적용과 점검 (07)

---

## 3. 기준 표준

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 보안 범주화 | *FIPS 199* — 미국 연방 정보와 정보 시스템을 기밀성·무결성·가용성 손실의 잠재적 영향(Low·Moderate·High)으로 범주화하는 표준 | [02](data-classification.md) |
| 정보 유형 매핑 | *NIST SP 800-60* — 정보 유형을 *FIPS 199*의 보안 범주와 영향 수준(Impact Level)에 대응시키는 지침. 정식판은 Rev. 1이고 Rev. 2는 Initial Working Draft(최종판 아님) | [02](data-classification.md) |
| 데이터 분류 개념 | *NIST IR 8496* — 데이터 분류의 기본 개념·용어·고려사항을 설명한 Initial Public Draft. 추가 개발이 중단된 초안이라 최종 지침으로 취급하지 않음 | [02](data-classification.md) |
| 정보보안 통제 | *ISO/IEC 27002:2022* — 정보와 관련 자산의 목록, 정보 분류, 정보 표시(Labelling of Information), 정보 전송(Information Transfer), 정보 삭제(Information Deletion), 데이터 마스킹, 데이터 유출 방지 등의 통제 지침. 유료 표준 | [01](asset-data-fundamentals.md)~[06](media-sanitization.md) |
| 매체 삭제 | *NIST SP 800-88 Rev. 2* — 조직 차원의 매체 삭제 프로그램과 삭제 방법(Clear·Purge·Destroy), 검증·타당성 확인. 암호 삭제를 뺀 기술별 세부 기법은 *IEEE 2883* 등 관련 표준을 참조 | [06](media-sanitization.md) |
| 저장 장치 삭제(Storage Sanitization) | *IEEE 2883* — 저장 장치의 논리적·물리적 데이터 삭제 방법과 기술별 요구사항 | [06](media-sanitization.md) |
| 저장 보안(Storage Security) | *ISO/IEC 27040* — 저장 환경의 계획·설계·운영·보호와 수명 종료까지 다루는 저장 보안 표준. 유료 표준 | [03](data-lifecycle-states.md), [06](media-sanitization.md) |
| 개인정보 | GDPR, 한국 개인정보 보호법 — 수집 최소화, 보존 기간, 파기 의무 (상세는 [Privacy](../governance-risk-compliance/privacy.md)) | [03](data-lifecycle-states.md), [05](data-retention-disposal.md) |

- 표준마다 범위와 강제력이 다르다. *FIPS 199*·*NIST SP 800-60*은 미국 연방 정보와 정보 시스템의 보안 범주화 기준이다. 다른 조직도 영향 평가와 정보 유형 매핑 방법을 참고할 수 있지만, 연방 기관의 적용 의무와 민간 조직의 자발적 참고는 구분하며, 조직은 자체 분류 목적·등급·처리 요구를 따로 정의한다. *ISO/IEC 27002*는 통제 지침이다.
- *ISO/IEC 27002:2022*는 이전 판과 통제 구조가 달라 통제를 인용할 때 판을 섞지 않는다. 자산 목록 통제는 정보만이 아니라 관련 자산까지 대상으로 하므로 데이터 목록과 같지 않다.
- *IEEE 2883*(삭제 방법)과 *ISO/IEC 27040*(저장 보안 전반)은 대체 관계가 아니라 서로 보완한다.
- 유료 표준(ISO·IEEE 등)은 원문을 옮기지 않고 명칭·역할·공개 요약만 쓴다.
- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **개인정보 보호 원칙·법·처리 주체의 법적 의무·정보 주체 권리·영향 평가** → [Privacy](../governance-risk-compliance/privacy.md)
- **암호 알고리즘·키 생성·교환·보관·교체·파기, KMS(Key Management Service)·HSM(Hardware Security Module) 상세** → [Cryptography](../cryptography/README.md), [Key Management](../cryptography/key-management.md)
- **접근 통제 모델과 권한 관리** → [Access Control](../access-control/README.md)
- **법정 보존 기간, 계약상 보존 의무, 법적 보존(Legal Hold), 증거 처리** → [Legal, Regulatory & Investigations](../governance-risk-compliance/legal-regulatory-investigations.md), [Incident Response](../security-operations/incident-response.md)
- **자산 거버넌스 체계, 통제 책임과 감사 증거** → [Governance, Risk & Compliance](../governance-risk-compliance/README.md)
- **백업 설계와 복구** → [Resilience & Recovery](../security-architecture/resilience-recovery.md), [Business Continuity](../business-continuity/README.md)
- **운영 자산의 취약점·패치** → [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md)
- **클라우드 보안 아키텍처, 사업자별 상세 기능, 클라우드 데이터 보호 서비스** → [Cloud Security](../../cloud-security/README.md)
- **물리 매체 보관 시설과 출입 통제** → [Physical Security](../physical-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 자산·데이터 보안 개념 |
|------|------------------------------|
| Cloud | 공동 책임 모델(Shared Responsibility Model)에서 고객은 일반적으로 데이터의 업무적 소유권, 분류, 보호 요구, 접근 정책, 보존·삭제 정책을 정한다. 암호화와 키 관리의 실제 운영 책임은 서비스 모델(IaaS:Infrastructure as a Service·PaaS:Platform as a Service·SaaS:Software as a Service), 관리형 서비스(Managed Service), 고객 관리 키(Customer-Managed Key) 선택, 계약 조건에 따라 나뉘고, 삭제도 고객의 정책·요청과 사업자의 저장 매체·백업 관리를 함께 본다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 가입자 식별자·위치·통신 기록 같은 민감 데이터의 분류와 보존, 망 장비 폐기 시 설정·키 삭제 → [5G Security](../../5g-security/README.md) |
| AI | 학습·평가 데이터의 분류와 출처, 프롬프트·응답 기록의 보존, 모델 자체를 자산으로 관리 → [AI Security](../../ai-security/README.md) |
| Web·개발 | 로그·캐시·백업에 남는 민감 데이터, 개발·시험 환경의 운영 데이터 사용(마스킹) → [Secure Development](../secure-development/README.md) |
