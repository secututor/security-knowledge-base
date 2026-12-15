# Domain 2. Asset Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=미국 연방 정보처리 표준, ISO/IEC=국제표준화기구/국제전기기술위원회

ISC2 CISSP 시험 Domain 2의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 10%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **무엇을 가지고 있고, 얼마나 중요하며, 생성부터 폐기까지 어떻게 다뤄야 하는가**를 다룬다. 다른 도메인의 접근 통제(Access Control)·암호·운영 통제가 "무엇을 얼마나 보호할지"를 정할 때 이 도메인의 결과를 입력으로 쓴다.
지식베이스에서는 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)가 이 도메인 전체를 다루고, 개인정보의 법적 역할은 [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md), 암호와 키는 [Cryptography](../../security-fundamentals/cryptography/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["2.3 자산 목록<br>소유권·관리"] --> C["2.1 분류<br>정보·자산"]
    C --> H["2.2 처리 요구<br>등급별 규칙"]
    H --> L["2.4 데이터 수명주기<br>역할·수집·보존·폐기"]
    H --> S["2.6 보호 통제<br>상태·기준·기술"]
    I --> R["2.5 자산 보존<br>EOL·지원 종료"]
    L --> S
```

2.3에서 자산을 목록에 올리고 소유자를 정해야 2.1에서 정보와 자산을 분류할 수 있다. 분류 결과는 2.2의 등급별 처리 요구(Handling Requirements)가 되고, 그 요구가 2.4의 데이터 수명주기(Data Lifecycle, 누가, 무엇을 모으고, 어디에 두고, 언제까지 보존하고, 어떻게 없애는가)와 2.6의 보호 통제(데이터 상태(Data States)별 통제, 기준선(Baseline) 조정, 보호 기술(Data Protection Methods)) 선택으로 이어진다. 2.5는 자산 자체의 수명 끝(판매·지원 종료(End of Sale / End of Support))에 대응하는 흐름이다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 2.1 Identify and classify information and assets

정보와 자산을 가치와 손상 시 영향에 따라 등급으로 나누는 목표다. 분류의 목적은 보호를 중요도에 비례시키는 것이며, 등급이 정해져야 처리 요구(2.2)와 통제(2.6)를 고를 수 있다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.1.1 Data classification | 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability) 영향, 법·계약 요구, 업무 가치로 등급을 정하고, 표시·라벨을 붙이며, 결합이나 시간 경과로 민감도가 바뀌면 다시 평가한다. 분류 결정은 데이터 소유자(Data Owner)가 한다 | [Data Classification & Handling 3.1 분류 기준](../../security-fundamentals/asset-data-security/data-classification.md#31-분류-기준), [3.4 표시와 라벨링](../../security-fundamentals/asset-data-security/data-classification.md#34-표시와-라벨링), [3.7 집적과 재분류](../../security-fundamentals/asset-data-security/data-classification.md#37-집적과-재분류) |
| 2.1.2 Asset Classification | 정보를 저장·처리·전송하는 시스템·기기·매체는 그 정보의 보호 요구를 반영해 분류하고 보호한다. 민감도가 다른 데이터를 충분히 분리하지 못하면 보안 목표(기밀성·무결성·가용성)별로 가장 높은 영향 수준을 고려한다. 데이터 민감도와 별도로 업무 중요도와 서비스 중단 영향을 평가해 보호 우선순위를 정한다. 정보 분류, 자산 분류, 시스템 보안 범주화(Security Categorization), 업무 중요도는 서로 구분되는 평가다 | [Data Classification & Handling 3.5 자산 분류](../../security-fundamentals/asset-data-security/data-classification.md#35-자산-분류) |

- 정부 비밀 등급, 미국 연방의 영향 기반 범주화, 민간 등급 체계는 목적과 구조가 다르다 → [Data Classification & Handling 3.2 분류 체계의 예](../../security-fundamentals/asset-data-security/data-classification.md#32-분류-체계의-예)

### 2.2 Establish information and asset handling requirements

등급마다 접근·저장·전송·외부 공유·출력·이동식 매체·폐기를 어떻게 할지 정하는 목표다. 처리 요구는 정책·표준으로 승인하고 가능한 만큼 기술 통제로 강제한다. 직원에게는 허용 사용 규칙과 함께 교육한다.

관련 문서: [Data Classification & Handling 3.6 등급별 처리 요구](../../security-fundamentals/asset-data-security/data-classification.md#36-등급별-처리-요구), [Security Policy Framework](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md)

### 2.3 Provision information and assets securely

자산을 들여와 운영에 넣는 과정에서 소유자를 정하고, 목록에 올리고, 기준 구성(Baseline Configuration)으로 배치하는 목표다. 소유자 없이, 목록 없이, 기본 설정 그대로 운영에 들어가는 자산은 흔한 빈틈이다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.3.1 Information and asset ownership | 업무 가치와 보호 요구에 책임지는 소유자(Owner)와, 소유자가 정한 정책에 따라 기술적·운영적으로 보호하는 관리 담당자(Custodian)를 나눠 정한다. 소유자는 일반적으로 해당 정보·자산의 업무적 책임자이지만, 데이터·시스템·서비스 소유자의 경계는 조직의 거버넌스 구조에 따라 다르다 | [Asset & Data Security Fundamentals 3.4 소유권과 데이터 역할](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#34-소유권과-데이터-역할) |
| 2.3.2 Asset inventory (e.g., tangible, intangible) | 정보·소프트웨어·하드웨어·서비스·신원(Identity)·시설·무형 자산까지 목록에 올리고, 여러 원천과 대사해 누락과 낡은 항목을 고친다 | [Asset & Data Security Fundamentals 3.1 자산의 범위](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#31-자산의-범위), [3.2 자산 목록](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#32-자산-목록) |
| 2.3.3 Asset management | 취득부터 배치·운영·변경·반납·폐기까지 자산 수명주기 단계마다 보안 활동을 둔다. 퇴사·계약 종료 시 자산 반납도 포함한다 | [Asset & Data Security Fundamentals 3.5 자산 수명주기](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#35-자산-수명주기), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |

### 2.4 Manage data lifecycle

데이터가 수집되어 저장·사용·공유되고 보존되다가 없어질 때까지, 각 단계에서 누가 책임지고 무엇을 지키는지 정하는 목표다. 조직의 거버넌스 역할과 개인정보 법의 역할을 구분하고, 수집 최소화, 위치 파악, 무결성 유지, 보존 일정(Retention Schedule), 잔존 데이터와 삭제를 단계별로 다룬다. 운영 시스템에서 분석 플랫폼으로, 내부에서 협력사로 옮기는 것처럼 단계가 바뀔 때 등급·라벨·접근 통제가 함께 넘어가지 않으면 보호가 끊기기 쉽다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.4.1 Data roles (i.e., owners, controllers, custodians, processors, users/subjects) | 소유자·관리 담당자·사용자는 조직의 거버넌스 역할이고, 컨트롤러(Controller)·프로세서(Processor)·정보 주체(Data Subject)는 개인정보 법의 역할이다. 특히 사용자(User)와 정보 주체는 다른 개념으로, 개인정보를 이용하는 사람이 그 데이터의 정보 주체인 것은 아니다. 컨트롤러는 단독 또는 공동으로 목적과 수단을 정할 수 있고, 용어와 판단 기준은 법마다 다를 수 있다. 내부 명칭이나 계약상 명칭이 법적 지위를 정하지 않으며, 실제 처리 목적·수단의 결정과 처리 관계로 판단한다 | [Asset & Data Security Fundamentals 3.4 소유권과 데이터 역할](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#34-소유권과-데이터-역할), [Privacy 3.2 처리 주체의 역할](../../security-fundamentals/governance-risk-compliance/privacy.md#32-처리-주체의-역할) |
| 2.4.2 Data collection | 목적에 필요한 항목만, 필요한 정밀도로 모으고, 생성 시점에 분류한다. 개인정보는 법적 최소화 원칙이 걸린다 | [Data Lifecycle & States 3.1 수집 최소화](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#31-수집-최소화) |
| 2.4.3 Data location | 시스템·클라우드 지역·국가·기기·제3자 중 어디에 저장·복제·처리·접근되는지 파악한다. 저장 위치만으로 적용 법이 정해지지는 않는다 | [Data Lifecycle & States 3.2 데이터 위치](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#32-데이터-위치) |
| 2.4.4 Data maintenance | 데이터를 생성·수정·이용하는 동안 정확성·최신성·무결성을 유지하고, 변경 이력과 필요한 출처 정보(Provenance)를 관리한다. 이동·복제·변환 과정에서는 계보를 기록하고 분류 등급과 처리 요구가 유지되도록 관리한다 | [Data Lifecycle & States 3.3 데이터 흐름과 계보](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#33-데이터-흐름과-계보), [3.4 무결성 유지](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#34-무결성-유지) |
| 2.4.5 Data retention | 기록 유형마다 보존 기간(Retention Period)·기산점·근거·처분 방법을 보존 일정으로 정하고, 법적 보존(Legal Hold)이 걸리면 그 범위에서 삭제를 보류한다 | [Data Retention & Disposal 3.1 보존 일정](../../security-fundamentals/asset-data-security/data-retention-disposal.md#31-보존-일정), [3.4 법적 보존과의 충돌](../../security-fundamentals/asset-data-security/data-retention-disposal.md#34-법적-보존과의-충돌) |
| 2.4.6 Data remanence | 삭제·포맷·초기화 뒤에도 매체에 데이터의 일부나 전체가 남아 복구될 수 있는 현상. SSD(Solid State Drive)는 웨어 레벨링(Wear Leveling)·예비 블록·예비 영역(Over-provisioning) 때문에 일반 논리 쓰기로 모든 물리 영역을 덮어쓰거나 확인하기 어렵다 | [Media Sanitization 2.1 데이터 잔존](../../security-fundamentals/asset-data-security/media-sanitization.md#21-데이터-잔존) |
| 2.4.7 Data destruction | 데이터 수준의 삭제(논리 삭제, 레코드·파일 삭제)와 저장 매체 수준의 삭제(Clear·Purge·Destroy)를 구분한다. 암호화된 매체는 조건을 충족하면 암호 삭제(Cryptographic Erase)를 쓸 수 있다. 백업·복제본·캐시 같은 사본도 범위에 넣고 결과를 검증·기록한다. 익명 처리(Anonymization)는 보존 기간 뒤 삭제 대신 쓸 수 있는 개인정보 비식별 처리(De-identification)이며, 데이터·매체 파기와는 다르다 | [Data Retention & Disposal 3.6 삭제의 수준](../../security-fundamentals/asset-data-security/data-retention-disposal.md#36-삭제의-수준), [Media Sanitization 3.1 Clear·Purge·Destroy](../../security-fundamentals/asset-data-security/media-sanitization.md#31-clearpurgedestroy) |

### 2.5 Ensure appropriate asset retention (e.g., End of Life (EOL), End of Support)

자산을 수명주기에 걸쳐 적절히 보존·관리하는 목표이며, Outline은 수명 종료(EOL:End of Life)와 지원 종료(End of Support)를 예로 든다. 판매 종료(End of Sale)·생산 종료(End of Production)·수명 종료·지원 종료는 제조사와 제품마다 뜻과 날짜가 다르므로 같은 날로 가정하지 않는다. 지원이 끝난 자산은 교체, 연장 지원(Extended Support), 격리, 기한과 책임자가 분명한 위험 수용(Risk Acceptance) 중에서 대응을 고른다.

- 자산 목록에는 보안 업데이트·취약점 대응의 제공 기한, 기술 지원·유지보수, 펌웨어·소프트웨어 갱신, 호환성·의존성, 교체 제품과 이전 가능성을 적는다.
- 폐기·교체 전에는 보존 기간이 남은 데이터가 그 자산의 구형 소프트웨어·데이터 형식·암호 키·라이선스·구성요소에 의존하는지도 확인한다. Outline의 예시를 넘어선 학습 내용이다.

관련 문서: [Asset & Data Security Fundamentals 3.6 지원 종료 자산](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md#36-지원-종료-자산), [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md)

### 2.6 Determine data security controls and compliance requirements

분류와 수명주기 요구를 실제 통제로 바꾸는 목표다. 데이터 상태마다 통제를 고르고, 기준선을 환경에 맞게 조정하며, 적용할 표준을 정하고, 보호 기술을 배치한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 2.6.1 Data states (e.g., in use, in transit, at rest) | 저장 중·전송 중·사용 중마다 위협과 보호 요구가 다르다. 암호화 계층마다 보호 대상과 한계가 다르고, 전송 암호화는 복호화가 일어나는 종단점에서 보호 경계가 생긴다. 사용 중 데이터는 접근 통제·프로세스 격리(Process Isolation)와 함께 메모리 보호, 기밀 실행 환경, 출력·표시 통제로 보호한다 | [Data Lifecycle & States 2.2 세 가지 상태](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#22-세-가지-상태), [3.5 저장 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#35-저장-중-데이터), [3.6 전송 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#36-전송-중-데이터), [3.7 사용 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#37-사용-중-데이터), [5.3 기밀 컴퓨팅](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#53-기밀-컴퓨팅), [Cryptography in Practice](../../security-fundamentals/cryptography/cryptography-in-practice.md) |
| 2.6.2 Scoping and tailoring | 위험과 요구에 맞는 통제 기준선(Control Baseline)을 고르고, 범위 지정(적용 가능성·대상·구현 방식 검토)과 조정(조직 정의 매개변수(Organization-Defined Parameters) 값 지정, 보완 통제(Compensating Control), 추가 통제(Supplemental Controls))으로 환경에 맞춘다. 진행 순서는 프레임워크와 조직 절차에 따라 다를 수 있다. 제외·변경·대체 사유와 잔여 위험(Residual Risk)은 조직의 위험 관리(Risk Management) 절차에 따라 문서화하고 적절한 권한자가 검토·승인한다 | [Data Lifecycle & States 3.8 기준 선택과 범위 지정·조정](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#38-기준-선택과-범위-지정조정) |
| 2.6.3 Standards selection | 영향 수준·업종·규제·계약·위험 수준에 맞는 표준과 기준선을 고른다. 표준마다 성격이 다르다(예: *NIST SP 800-53*은 통제 카탈로그, NIST CSF(Cybersecurity Framework)는 결과 중심 프레임워크로 인증 기준이 아님, *ISO/IEC 27001*은 인증 가능한 관리 체계 요구, *PCI DSS*(Payment Card Industry Data Security Standard)는 업종 요구). 강제력은 문서 형식이 아니라 그 표준을 요구하는 법·규정·계약에서 생긴다 | [Control Frameworks 3.6 프레임워크 매핑과 선택](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#36-프레임워크-매핑과-선택), [Data Classification & Handling 5.1 FIPS 199와 NIST SP 800-60](../../security-fundamentals/asset-data-security/data-classification.md#51-fips-199와-nist-sp-800-60) |
| 2.6.4 Data protection methods (e.g., Digital Rights Management (DRM), data loss prevention (DLP), cloud access security broker (CASB)) | Outline의 예는 DRM·DLP·CASB다. 유출 탐지·차단(DLP), 파일에 결합한 사용 통제(DRM), 클라우드 이용 가시성·정책 집행(CASB)은 답하는 질문이 달라 서로 대체하지 않는다. CASB의 가시성과 통제 범위는 API(Application Programming Interface) 연동·프록시 같은 배치 방식에 따라 다르다. 마스킹·토큰화(Tokenization)는 학습을 위해 넓힌 노출 축소 기술이며, 모든 유출·재식별 위험(Re-identification Risk)을 없애지는 않는다 | [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md) |

## 3. 다른 도메인과의 연결

세부 번호(예: 2.4.6, 2.6.1)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline(2024-04-15 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 2.1 분류 | [Domain 5](domain-5-identity-and-access-management.md) 5.1 자산 접근 통제(Control Physical and Logical Access to Assets) | 자산 분류가 물리·논리 접근 통제의 범위를 정한다 |
| 2.1 분류 | [Domain 5](domain-5-identity-and-access-management.md) 5.4 인가(Authorization) 메커니즘 | 분류 등급이 강제적 접근 통제(MAC:Mandatory Access Control) 같은 인가 메커니즘의 입력이 된다 |
| 2.1 분류 | [Domain 1](domain-1-security-and-risk-management.md) 1.9 위험 관리 | 분류의 영향 판단과 위험 평가(Risk Assessment)의 영향 기준을 맞춘다 |
| 2.4.1 데이터 역할 | [Domain 1](domain-1-security-and-risk-management.md) 1.4 법·규제 | 개인정보 법의 컨트롤러·프로세서 역할과 의무 |
| 2.4.4 데이터 유지 | [Domain 1](domain-1-security-and-risk-management.md) 1.2 보안 개념 | 무결성 속성을 데이터의 생성·수정·이용 동안 유지한다 |
| 2.4.6·2.4.7 잔존·삭제 | [Domain 7](domain-7-security-operations.md) 7.5 자원 보호(Resource Protection) | 매체 관리(Media Management)·보호 기법과 매체 삭제 |
| 2.4.7 삭제 | [Domain 7](domain-7-security-operations.md) 7.1 조사 | 삭제·파기 증적과 증거 관리, 법적 보존 |
| 2.5 자산 보존 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.10 정보 시스템 수명주기(Information System Lifecycle) | 운영·유지보수에서 은퇴·폐기까지의 시스템 수명주기 |
| 2.5 자산 보존 | [Domain 7](domain-7-security-operations.md) 7.8 패치·취약점 관리(Vulnerability Management) | 지원 종료 자산은 패치가 나오지 않아 보완 통제가 필요하다 |
| 2.5 자산 보존 | [Domain 7](domain-7-security-operations.md) 7.9 변경 관리(Change Management) | 지원 종료에 따른 자산 교체·이전 |
| 2.6.1 데이터 상태 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션(Cryptographic Solutions) | 저장 중·전송 중 암호화(Encryption in Transit)와 키 관리(Key Management) |
| 2.6.1 데이터 상태 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.4 정보 시스템의 보안 기능(Security Capabilities of Information Systems) | 메모리 보호·암호화 같은 시스템 보안 기능 |
| 2.6.2 범위 지정·조정 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.3 시스템 보안 요구에 따른 통제 선택(Select Controls Based upon Systems Security Requirements) | 기준선 선택과 조정 |
| 2.6.4 보호 기술 | [Domain 7](domain-7-security-operations.md) 7.2 로깅·모니터링 | DLP·CASB 이벤트의 기록과 모니터링 |
| 2.6.4 보호 기술 | [Domain 7](domain-7-security-operations.md) 7.7 탐지·예방 수단 운영(Operate and Maintain Detection and Preventative Measures) | 탐지·예방 통제로서의 운영과 유지 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 2.1 | 2 | 2 | 0 | 0 |
| 2.2 | 0 | 목표 단위 연결 | 0 | 0 |
| 2.3 | 3 | 3 | 0 | 0 |
| 2.4 | 7 | 7 | 0 | 0 |
| 2.5 | 0 | 목표 단위 연결 | 0 | 0 |
| 2.6 | 4 | 4 | 0 | 0 |
| 합계 | 16 | 16 | 0 | 0 |

모든 세부 목표가 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)의 문서로 연결된다. 2.6의 클라우드 데이터 보호 관점은 [Cloud Data Protection](../../cloud-security/data-protection/README.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md), [Asset & Data Security in Practice](../../security-fundamentals/asset-data-security/asset-data-in-practice.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
