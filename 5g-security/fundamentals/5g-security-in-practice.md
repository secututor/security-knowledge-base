# 5G Security in Practice (5G 보안 실무 적용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, GSMA=GSM Association, NESAS=Network Equipment Security Assurance Scheme, SCAS=Security Assurance Specification, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소, CISA=미국 사이버보안·인프라보안국

## 1. 개요 (What)

앞의 일곱 문서는 5G가 **무엇을 어떤 메커니즘으로 보호하도록 설계됐는가**를 다뤘다. 이 문서는 그 설계를 실제 망에서 **어떻게 확인하고, 어디서 틀어지는지 어떻게 찾고, 찾은 것을 어떤 위협 문서와 이어 읽는가**를 정리한다.
새로운 표준 사실을 더하기보다 앞선 문서를 점검의 관점으로 다시 묶는 지도다.

| 질문 | 이 문서에서 | 바탕 문서 |
|------|-------------|-----------|
| 제품 보안 보증(SCAS·NESAS)은 무엇을 보증하고 무엇은 보증하지 않는가? | [3.1 제품 보안 보증](#31-제품-보안-보증) | [5G Security Architecture](5g-security-architecture.md) |
| 점검은 어떤 순서로 하는가? | [3.2 점검 절차](#32-점검-절차) | 전체 |
| 어떤 방법으로 확인하는가? | [3.3 점검 방법](#33-점검-방법) | 전체 |
| 점검에서 나온 발견을 어떻게 정리하는가? | [3.4 발견사항 정리 예](#34-발견사항-정리-예) | 전체 |
| 발견을 어느 위협 문서와 이어 읽는가? | [3.5 위협 문서 연결](#35-위협-문서-연결) | [Security Risks](../security-risks/README.md) |
| 영역별로 무엇을 먼저 물어보는가? | [5.1 문서별 핵심 점검 질문](#51-문서별-핵심-점검-질문) | 01~07 |
| Web·Cloud·AI 영역과 어떻게 겹치는가? | [4.2 다른 영역과의 대응](#42-다른-영역과의-대응) | [Cloud Security](../../cloud-security/README.md) 외 |

- 이 문서의 점검 방법은 **방어자와 운영자의 점검**을 전제로 한다. 공격 기법과 절차는 [Security Risks](../security-risks/README.md)의 위협 문서에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 보증·점검·위협 분석은 다른 일이다

"5G 표준이 안전하다", "제품이 보안 시험을 통과했다", "우리 망이 안전하게 구성되어 있다"는 서로 다른 주장이다. 각각 확인하는 대상과 한계가 다르다.

| 층 | 무엇을 확인하는가 | 주로 누가 | 한계 |
|----|-------------------|-----------|------|
| 표준의 보호 설계 | 메커니즘이 어떤 전제 위에서 성립하는가 | 표준 기구, 연구자 | 구현과 구성이 설계대로인지는 알 수 없다 |
| 제품 보안 보증 | 제품(망 기능(NF:Network Function))이 정해진 보안 요구사항(Security Requirements)을 충족하는가 | 제조사, 시험 기관(Security Test Laboratory), 사업자의 조달 | 평가 대상 제품의 특정 버전·구성과 평가 범위에 한정된다. 사업자의 실제 배치 구성, 연동 제품, 운영 정책, 변경된 설정의 안전성은 별도로 확인해야 한다 |
| 구축 환경 점검 | 배치된 망이 설계와 정책대로 구성·운영되는가 | 사업자, 감사자, 독립 점검 | 점검 범위와 시점에 한정된다 |
| 위협 분석 | 어떤 공격이 어떤 조건에서 성립하는가 | 연구자, 보안 담당자 | 가능성 분석이며 실제 노출 여부는 점검으로 확인한다 |

- 한 층의 결과를 다른 층의 결론으로 옮기면 안 된다. 예를 들어 제품이 보증 시험을 통과했다는 사실만으로 그 제품이 놓인 망의 설정이 안전하다고 말할 수 없다.
- 위 표는 이 지식베이스의 설명 모델이며 표준의 공식 분류가 아니다.

### 2.2 점검의 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1 범위 정하기"] --> B["2 설계 기준 정리"]
    B --> C["3 구성·동작 확인"]
    C --> D["4 발견 정리"]
    D --> E["5 위협 문서와 연결"]
    E --> F["6 조치·재확인"]
    F -.-> A
```

텍스트 설명: 점검은 범위를 정하는 것에서 시작해 설계 기준 정리, 구성·동작 확인, 발견 정리, 위협 문서와의 연결, 조치와 재확인 순으로 이어진다. 재확인 결과는 다시 다음 점검의 범위 설정으로 돌아간다. 이 순서는 설명용 모델이며 조직의 절차에 맞게 조정한다.

## 3. 상세 (Details)

### 3.1 제품 보안 보증

- **SCAS(Security Assurance Specification)**: 3GPP가 정의하는, 특정 제품 유형(망 기능)에 적용되는 보안 요구사항과 그 적합성을 확인하는 시험 사례(Test Case)다. 제품 유형에 공통인 일반 보안 보증 요구사항(General Security Assurance Requirements)은 *3GPP TS 33.117*에 있고, 제품 유형별 세부 요구사항과 시험 사례는 개별 SCAS 규격이 다룬다.
- **NESAS(Network Equipment Security Assurance Scheme)**: GSMA가 관리·운영하는 망 장비 보안 보증 체계다. 제조사의 개발·제품 수명주기 절차를 감사하고, 그 절차로 개발된 제품을 채택된 SCAS에 따라 평가한다. 제품 평가(Product Evaluation)를 수행하는 시험 기관에도 요건이 있다. NESAS는 제조사나 제품을 인증하는 제도가 아니므로 "NESAS 평가를 거친 제품"처럼 평가 사실을 서술하고 포괄적 보안 인증으로 표현하지 않는다.
- 두 가지는 함께 읽는다. SCAS는 제품 유형별 요구사항과 시험 기준을 제공하고, NESAS는 제조사 절차 감사와 제품 평가를 수행하는 보증 체계를 제공한다.

| 보증이 말해 주는 것 | 보증이 말해 주지 않는 것 |
|---------------------|--------------------------|
| 평가 대상 제품 버전·구성이 평가 범위에 포함된 SCAS 보안 요구사항과 시험 기준을 충족했다는 근거 | 사업자가 실제 배치한 전체 구성·정책·운영 환경이 안전하다는 보증 |
| 제조사의 개발·제품 수명주기 절차가 NESAS 평가 기준에 부합한다는 근거 | 평가 이후 새로운 취약점(Vulnerability)이 발견되지 않는다는 보증 |
| 제품 유형별 보안 요구사항과 시험의 공통 기준선(Baseline) | 여러 제품·인터페이스·운영 환경을 결합한 망 전체의 보안 보증 |
| 조달 시 제품 평가 범위와 결과를 비교할 공통 기준 | 평가 범위 밖의 가상화 인프라·클라우드 관리 계층과 사업자 운영 절차까지 안전하다는 보증 |

- 보증은 **조달·검수 단계의 근거**이고, 운영 중 구성 변경·패치·연동 변화는 구축 환경 점검으로 확인한다.
- 보증 범위를 해석할 때는 어떤 제품 종류, 어떤 버전, 어떤 요구사항 항목이 대상이었는지를 확인한다. "보증됨"이라는 한 단어로 압축하지 않는다.
- 가상화 기반과 관리 계층의 보안이 3GPP와 다른 규격에 나뉘어 있다는 점은 [Slicing, Virtualization & O-RAN Security 3.4 가상화 기반의 신뢰](slicing-virtualization-oran-security.md#34-가상화-기반의-신뢰)에 있다.

### 3.2 점검 절차

| 단계 | 하는 일 | 산출물 |
|------|---------|--------|
| 1 범위 정하기 | 대상 망·구간·기능, 점검 목적(조달 검수, 정기 점검, 변경 후 확인), 시험이 서비스에 주는 영향을 정한다 | 점검 범위서, 허용 조건 |
| 2 설계 기준 정리 | 대상에 적용되는 표준 요구사항, 사업자 정책, 제품 설정 기준을 모은다. 표준이 요구하는 것과 사업자 선택을 구분해 적는다 | 기준 목록(무엇이 어떻게 설정되어야 하는가) |
| 3 구성·동작 확인 | 설정을 읽고, 실제 동작을 관찰하고, 필요한 시험을 한다 | 증거(설정 사본, 관찰 기록, 시험 결과) |
| 4 발견 정리 | 기준과 실제의 차이를 발견사항으로 적는다 | 발견사항 목록 |
| 5 위협 문서와 연결 | 각 발견이 어떤 위협 조건과 이어지는지 확인한다 | 영향 평가, 우선순위 |
| 6 조치·재확인 | 조치 후 같은 방법으로 다시 확인한다 | 재확인 기록 |

- 2단계에서 **표준의 요구와 사업자의 선택을 나눠 적는 것**이 중요하다. 표준이 선택 사항으로 둔 기능을 "표준 위반"으로 보고하면 잘못된 발견이 된다.
- 5단계에서 영향은 **공격이 성립하는 조건**과 함께 평가한다. 기능이 약하다는 사실만으로 공격이 성립한다고 쓰지 않는다.
- 위 6단계는 3GPP나 GSMA NESAS가 정한 공식 평가 절차가 아니라, 표준 요구사항과 실제 구축·운영 상태를 비교하기 위한 실무 점검 모델이다. NESAS에는 제조사 절차 평가(Vendor Process Assessment)와 제품 평가의 별도 절차가 있다.

### 3.3 점검 방법

| 방법 | 확인하는 것 | 적합한 경우 | 한계 |
|------|-------------|-------------|------|
| 설계·문서 검토 | 구조, 신뢰 경계(Trust Boundary), 책임 분담 | 초기 설계, 조달 검토 | 실제 설정과 다를 수 있다 |
| 설정 점검 | 보호 기능의 활성 여부, 알고리즘·정책 설정, 접근 통제(Access Control) | 정기 점검, 변경 후 확인 | 설정이 있어도 실제 동작이 다를 수 있다 |
| 트래픽·메시지 관찰 | 실제로 무엇이 평문으로 오가고 무엇이 보호되는가 | 구간별 보호 확인 | 관찰 위치와 시점에 따라 보이는 범위가 다르다 |
| 로그·모니터링 검토 | 이상 징후, 인증 실패, 설정 변경 기록 | 운영 중 점검 | 기록되지 않는 것은 알 수 없다 |
| 기능 시험 | 보호 기능이 정해진 조건에서 동작하는가 | 인수 시험, 변경 후 확인 | 시험한 조건에 한정된다 |
| 취약점 점검 | 알려진 취약점과 설정 약점 | 제품·가상화 기반 점검 | 도구·데이터베이스·시험 범위에 따라 탐지되지 않는 취약점이 남을 수 있고, 결과만으로 실제 악용 가능성(Exploitability)이나 전체 보안성을 보증하지 않는다 |

- 시험은 가능한 한 **상용망과 분리된 시험 환경**에서 수행한다. 시험 구성의 PLMN(Public Land Mobile Network) 식별자 예로 001/01을 쓸 수 있으나 이 코드가 무선 송신 허가를 뜻하지는 않는다. 운영 망에서 하는 시험은 서비스 영향을 먼저 평가한다.
- 무선 신호를 송신하는 시험은 해당 관할의 면허·허가 조건과 주변 서비스 영향을 따라야 한다. 이 문서는 무선 간섭을 일으키는 시험 절차를 다루지 않는다.
- 점검 도구의 결과는 증거의 하나이며 결론이 아니다. 도구가 보지 못하는 영역(프로토콜 상태, 사업자 운영 절차)은 문서 검토와 인터뷰로 보완한다.
- 로그 설계의 일반 원리는 [Security Logging](../../security-fundamentals/security-operations/security-logging.md)에 있다.

### 3.4 발견사항 정리 예

발견사항은 **기준 → 실제 → 영향 → 연결 위협 → 권고 방향**의 순서로 적는다. 아래는 형식을 보여 주는 가상의 예시이며 실제 점검 결과가 아니다.

| 발견 | 기준 | 실제 | 영향(조건 포함) | 연결 위협 | 권고 방향 |
|------|------|------|-----------------|-----------|-----------|
| 가입자 식별자 은폐(Subscription Identifier Concealment) 설정 | 단말의 SUCI(Subscription Concealed Identifier) 생성과 SUPI(Subscription Permanent Identifier) 보호가 표준 요구사항에 부합하고, 보호 방식(Protection Scheme)·키 설정이 홈망(Home Network) 정책에 맞는가 | 일부 가입자 프로파일에서 은폐가 꺼져 있다 | 무선 구간 관찰자가 식별자를 얻을 수 있다. 해당 프로파일의 단말에 한정 | [SUPI Exposure](../security-risks/01-ue-privacy/01-01-SUPI_Exposure.md) | 프로파일 설정 점검, 은폐 방식(Concealment Scheme) 정책 정리 |
| 서비스 기반 인터페이스(SBI:Service-Based Interface)의 토큰 검증 | NRF가 발급한 접근 토큰(Access Token)을 서비스 제공자(NF Service Producer)가 검증하고 대상 NF·허용 범위에 따라 서비스 접근을 인가(Authorization)하는가 | 일부 서비스가 토큰 없는 요청을 수락하도록 설정되어 있다(제공자 로컬 설정에 따른 동작) | 접근 통제가 호출자(NF Service Consumer) 신뢰에만 기대게 된다. 해당 서비스에 한정 | [OAuth Token Abuse](../security-risks/06-sba-security/06-06-OAuth_Token_Abuse.md) | 허용 설정의 근거 정리, 토큰 사용 범위 확대 |
| 로밍 경계의 메시지 필터링 | 사업자 간 N32 보안 절차와 메시지 보호가 적용되고, 로밍 중개자(Roaming Intermediary)가 있으면 허용된 메시지 변경 범위와 보호 정책이 정해져 있는가 | 필터링·변경 허용 정책이 문서화되어 있지 않다 | 외부에서 온 비정상 메시지 처리 기준이 불명확하다 | [SBA API Abuse](../security-risks/06-sba-security/06-04-SBA_API_Abuse.md) | 정책 문서화, 규칙 점검 주기 정의 |
| 컨테이너 이미지 출처 | 배포 이미지의 출처·무결성(Integrity)·취약점·서명 검증이 조직의 컨테이너 공급망(Supply Chain) 보안 기준에 따라 수행되는가(3GPP 공통 의무가 아니라 사업자·플랫폼 기준) | 일부 이미지가 서명 검증 없이 배포된다 | 악성·취약 이미지가 들어올 수 있다. 해당 배포 경로에 한정 | [Container Image Tampering](../security-risks/08-nfv-cloud/08-04-Container_Image_Tampering.md) | 서명 검증 도입, 배포 경로 통일 |

- 영향 칸에 **성립 조건과 범위**를 함께 적는다. "취약하다"만 쓰면 우선순위를 정할 수 없다.
- 위 예시의 위협 문서 연결은 해당 위협 카테고리가 다루는 주제와 맞는지 확인한 뒤 쓴다.

### 3.5 위협 문서 연결

점검 영역과 위협 카테고리는 다음처럼 대응한다. 각 카테고리의 이슈 카탈로그와 상세 문서는 위협 문서에 있다.

| 점검 영역 | 바탕 문서 | 위협 카테고리 | 대표 상세 문서 |
|-----------|-----------|----------------|--------------------|
| 가입자 식별자·단말 프라이버시 | [Subscriber Identity & Privacy](subscriber-identity-privacy.md) | [01. UE & Privacy](../security-risks/01-ue-privacy/README.md) | [SUPI Exposure](../security-risks/01-ue-privacy/01-01-SUPI_Exposure.md), [False Base Station](../security-risks/01-ue-privacy/01-05-False_Base_Station.md) |
| 인증·NAS 보호 | [5G Authentication](authentication.md), [NAS & Access Stratum Security](nas-access-stratum-security.md) | [02. Authentication & NAS](../security-risks/02-auth-nas/README.md) | [5G-AKA Attack Surface](../security-risks/02-auth-nas/02-01-5G-AKA_Attack_Surface.md) |
| 무선 접속망(Radio Access Network)·기지국 | [NAS & Access Stratum Security](nas-access-stratum-security.md) | [03. RAN Security](../security-risks/03-ran-security/README.md) | [RF Jamming](../security-risks/03-ran-security/03-01-RF_Jamming.md), [RRC Manipulation](../security-risks/03-ran-security/03-07-RRC_Manipulation.md) |
| 기지국 인터페이스 | [SBA & Network Domain Security](sba-network-domain-security.md) | [04. gNB & Interfaces](../security-risks/04-gnb-interfaces/README.md) | [gNB Impersonation](../security-risks/04-gnb-interfaces/04-01-gNB_Impersonation.md), [NGAP Manipulation](../security-risks/04-gnb-interfaces/04-03-NGAP_Manipulation.md) |
| 코어 | [SBA & Network Domain Security](sba-network-domain-security.md) | [05. Core Security](../security-risks/05-core-security/README.md) | [AMF DoS](../security-risks/05-core-security/05-01-AMF_DoS.md), [UDM Data Exposure](../security-risks/05-core-security/05-04-UDM_Data_Exposure.md) |
| 서비스 기반 아키텍처(Service-Based Architecture) | [SBA & Network Domain Security](sba-network-domain-security.md) | [06. SBA Security](../security-risks/06-sba-security/README.md) | [NF Impersonation](../security-risks/06-sba-security/06-01-NF_Impersonation.md), [OAuth Token Abuse](../security-risks/06-sba-security/06-06-OAuth_Token_Abuse.md) |
| 슬라이싱 | [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md) | [07. Network Slicing](../security-risks/07-network-slicing/README.md) | [Slice Isolation Failure](../security-risks/07-network-slicing/07-03-Slice_Isolation_Failure.md), [Slice Configuration Tampering](../security-risks/07-network-slicing/07-05-Slice_Configuration_Tampering.md) |
| 가상화·클라우드 | [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md) | [08. NFV & Cloud](../security-risks/08-nfv-cloud/README.md) | [VM Escape](../security-risks/08-nfv-cloud/08-01-VM_Escape.md), [Container Image Tampering](../security-risks/08-nfv-cloud/08-04-Container_Image_Tampering.md) |
| 개방형 RAN(Open RAN) | [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md) | [09. O-RAN Security](../security-risks/09-oran-security/README.md) | [Near-RT RIC Compromise](../security-risks/09-oran-security/09-01-Near-RT_RIC_Compromise.md), [E2 Interface Attack](../security-risks/09-oran-security/09-03-E2_Interface_Attack.md) |
| 공급망·V2X·설정 오류 | [3.1 제품 보안 보증](#31-제품-보안-보증) | [10. V2X & Supply Chain](../security-risks/10-v2x-supply-chain/README.md) | [Supply Chain Compromise](../security-risks/10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md), [5G Security Misconfiguration](../security-risks/10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md) |

- 이 대응은 3GPP나 GSMA의 공식 분류가 아니라 이 지식베이스가 점검 영역과 위협 카테고리를 연결한 편집상 분류다. 10번 카테고리는 공급망, V2X, 보안 기능 설정 오류를 함께 담는다.

## 4. 보안 관점 (Security Relevance)

### 4.1 점검에서 자주 생기는 실수

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 제품 보증 결과를 망 전체의 안전으로 읽는다 | 구성·연동·운영의 약점이 점검 밖에 남는다 | 보증 범위(제품 종류·버전·항목)를 확인하고 구축 환경 점검을 따로 한다 |
| 표준이 선택 사항으로 둔 기능을 필수로 보고한다 | 잘못된 발견으로 우선순위가 흐트러진다 | 점검 기준에 "표준 요구"와 "사업자 정책"을 나눠 적는다 |
| 설정 파일만 보고 동작을 확인하지 않는다 | 설정은 있으나 실제로 적용되지 않는 구간을 놓친다 | 설정 점검과 동작 관찰을 함께 한다 |
| 한 구간만 점검한다 | 구간 사이의 신뢰 가정이 어긋난 곳을 놓친다 | 구간별 보호 지도와 신뢰 경계를 기준으로 범위를 정한다 |
| 가상화 기반과 관리 계층을 범위에서 뺀다 | 관리 침해가 전체로 번지는 경로가 점검 밖에 남는다 | 망 기능 점검과 기반·관리 계층 점검을 연결한다 |
| 발견사항에 성립 조건을 적지 않는다 | 영향이 과대·과소 평가된다 | 영향 칸에 조건과 범위를 함께 적는다 |
| 서비스 영향 평가 없이 운영 망에서 시험한다 | 가입자 서비스가 중단될 수 있다 | 시험 환경 분리, 영향 평가와 허가 |
| 조치 뒤 재확인을 하지 않는다 | 조치가 실제로 적용됐는지 알 수 없다 | 같은 방법으로 다시 확인하고 기록한다 |

### 4.2 다른 영역과의 대응

5G 점검은 새로운 학문이 아니라 일반 보안 점검의 활동을 통신망에 적용하는 것이다. 겹치는 부분은 해당 영역의 원리를 쓰고, 5G에서만 달라지는 점을 이 하위 영역에서 본다.

| 영역 | 겹치는 점검 | 5G에서 달라지는 점 | 문서 |
|------|-------------|--------------------|------|
| Web·API | 서비스 간 호출의 인증·인가, 토큰 검증, 입력 처리 | 5GC 서비스 기반 아키텍처에서는 망 기능(NF)이 서비스 API의 호출자와 제공자 역할을 하고, 로밍 시 사업자 간 서비스 연동과 SEPP(Security Edge Protection Proxy) 보안이 중요하다 | [Web Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md), [OAuth 2.0 & OIDC](../../security-fundamentals/pki-identity/oauth2-oidc.md), [Token Security](../../security-fundamentals/pki-identity/token-security.md) |
| Cloud | 가상화·컨테이너 기반, 이미지, 오케스트레이션, 비밀 정보 | 기반 침해가 통신 서비스 중단과 가입자 데이터 노출로 직결된다 | [Cloud Security](../../cloud-security/README.md) |
| 아키텍처 | 분리, 신뢰 경계, 제로 트러스트 | 3GPP는 주요 인터페이스별 보안 요구사항과 보호 메커니즘을 규정하며, 실제 적용은 인터페이스별 요구사항·지원 조건·사업자 선택에 따라 달라진다 | [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md), [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md), [Security Architecture in Practice](../../security-fundamentals/security-architecture/security-architecture-in-practice.md) |
| 개발 | 공급망, 취약점 대응, 보안 시험 | 제품 유형별 보안 요구사항과 시험 기준인 SCAS, 제조사 절차 감사와 제품 평가를 포함하는 NESAS가 활용된다 | [Secure Development in Practice](../../security-fundamentals/secure-development/secure-development-in-practice.md) |
| 암호 | 키 관리, TLS, 알고리즘 수명 | 표준화된 키 계층(Key Hierarchy)과 파생 절차를 쓰며, 장기 가입자 키(Long-term Subscriber Key) K는 USIM과 홈망의 ARPF(Authentication credential Repository and Processing Function)에 저장된다 | [Key Management](../../security-fundamentals/cryptography/key-management.md), [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md) |
| AI | 모델·데이터 보안, 자동화의 오제어 | O-RAN의 Near-RT RIC 응용(xApp)과 Non-RT RIC 응용(rApp)은 각자의 제어·최적화 역할과 인터페이스를 통해 RAN 운영과 무선 자원 관리(Radio Resource Management)에 영향을 줄 수 있다 | [Telecom AI Security](../../ai-security/telecom-ai-security/README.md) |

## 5. 심화 (Advanced)

### 5.1 문서별 핵심 점검 질문

아래 질문은 이 지식베이스가 앞선 문서에서 뽑은 **점검 출발점**이다. 표준의 요구사항 목록이 아니며, 답은 사업자의 정책과 제품 구성에 따라 달라진다.

| 문서 | 핵심 점검 질문 | 확인 증거 |
|------|----------------|-----------|
| [5G Security Architecture](5g-security-architecture.md) | 신뢰 경계와 구간별 보호가 설계 문서에 그려져 있는가? 경계마다 책임 주체가 정해져 있는가? | 아키텍처 문서, 책임 분담표 |
| [Subscriber Identity & Privacy](subscriber-identity-privacy.md) | 단말의 SUCI 생성과 SUPI 보호가 표준 요구사항에 부합하는가? 홈망의 보호 방식·키 설정과 단말 구현은 적절한가? 임시 식별자(Temporary Identifier)의 할당·재할당(Allocation·Reallocation) 절차가 표준과 사업자 운영 정책에 맞게 수행되는가? | 가입자 프로파일·단말 설정, 관찰 기록 |
| [5G Authentication](authentication.md) | 어떤 인증 방식이 가입자·접속 유형별로 적용되는가? 인증 실패 시 표준 절차와 사업자 정책에 따른 거부·재인증 처리가 수행되는가? | 인증 정책, 설정, 인증 실패 로그 |
| [5G Key Hierarchy](key-hierarchy.md) | 엔티티별 키 저장·보호·접근 통제가 표준 요구사항에 부합하는가? 키 파생(Key Derivation)·갱신·전환 절차가 적절히 수행되는가? | 키 관리 절차, 설정, 접근 기록 |
| [NAS & Access Stratum Security](nas-access-stratum-security.md) | 알고리즘의 지원, 선택, 실제 사용을 나눠 보았을 때 표준 요구사항과 사업자 정책에 부합하는가? 사용자 평면 보호 정책(User Plane Security Policy)이 세션별로 올바르게 전달·적용되는가? | 알고리즘 정책, 설정, 협상 결과 관찰 |
| [SBA & Network Domain Security](sba-network-domain-security.md) | 서비스 기반 인터페이스의 전송 보호와 OAuth 기반 인가가 각각 적용되는가? 로밍 경계에서 SEPP·N32 보안 절차와 사업자 간 정책이 적절히 적용되는가? 인터페이스별 보호 수단이 표준 요구사항과 사업자 보안 정책(Security Policy)에 부합하는가? | 인터페이스 설정, 토큰 정책, 경계 장비 정책 |
| [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md) | 슬라이스 격리 요구가 정해져 있고 점검되는가? 관리·오케스트레이션 접근 통제는? 이미지 출처는 확인되는가? 개방 인터페이스(Open Interfaces)마다 인증·보호가 있는가? | 격리 요구서, 접근 통제 설정, 이미지 서명 기록, 인터페이스 설정 |

### 5.2 자료 지도

| 자료 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.117*, 개별 SCAS 규격 | 제품 보안 보증의 기준 |
| GSMA NESAS | 보증 체계의 틀 |
| ENISA의 5G 위협 지형(Threat Landscape)·보안 통제(Security Control) 자료 | 점검 기준을 정리할 때 참고 |
| NIST 5G 사이버보안 시리즈(NIST 5G Cybersecurity series), CISA·NSA의 5G 자료 | 구현·운영 지침 참고 |

- 자료의 정의와 접근 경로는 [References](../references/README.md)에 있다. 자료의 권고를 표준의 요구사항처럼 쓰지 않는다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.117* | 제품 보안 보증의 일반 요구사항·시험 항목 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 점검의 설계 기준(앞선 문서의 바탕) |
| GSMA NESAS | 보증 체계 |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [Slicing, Virtualization & O-RAN Security](slicing-virtualization-oran-security.md)
- [Security Risks](../security-risks/README.md) — 위협 카탈로그
- [Secure Development in Practice](../../security-fundamentals/secure-development/secure-development-in-practice.md)

## 출처

- 3GPP, *TS 33.117*, *TS 33.501*.
- GSMA NESAS, ENISA·NIST·CISA의 5G 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2.1의 층 구분, 3.2의 점검 절차, 3.3의 방법 표, 3.4의 발견사항 예시, 4의 실수·대응 표, 5.1의 점검 질문은 이 지식베이스의 설명 모델이다.
