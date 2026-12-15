# Cloud Threats & Risks

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, CSA=Cloud Security Alliance, MITRE=미국 비영리 연구기관

클라우드에서 **무엇이 새로 위험해지고, 공격자는 그 구조를 어떻게 이용하며, 어떻게 막고 찾고 시험하는지**를 다루는 문서다.
클라우드 침해가 반드시 새로운 공격 기법에서 시작되는 것은 아니다. 사업자 위협 분석과 업계 보고서에서는 자격 증명(Credential) 탈취·오용, 설정 오류(Misconfiguration), 취약한 API와 권한 관리 같은 익숙한 약점이 주요 초기 침입 경로(Initial Access Vector)로 반복해서 관찰된다(관찰 범위가 보고서마다 달라 모든 사고로 일반화하지는 않는다). 다만 클라우드에서는 그 약점이 관리 API 하나로 환경 전체에 닿고, 자동화로 순식간에 퍼지며, 고객이 볼 수 없는 공유 계층과 얽힌다. 이 문서는 클라우드 고유 위험과 대표 공격 유형의 지도를 그리고, 세부 통제는 각 하위 영역으로 연결한다.

## 1. 개요 (What)

클라우드 위협은 두 갈래로 나눠 보면 정리가 쉽다.

- **클라우드 고유 위험(Cloud-specific Risk)**: 공유 기술(Shared Technology), 사업자 내부자(CSP Insider), 가시성·통제 부족, 법·관할(Legal & Jurisdiction)처럼 **클라우드라는 운영 방식 자체**에서 생기는 위험. 공격이 없어도 존재하며 계약·설계·보증으로 다룬다.
- **클라우드 공격 유형**: 설정 오류 악용, 자격 증명 탈취와 관리 평면(Management Plane) 악용, 메타데이터 서비스(Metadata Service) 악용, 테넌트 경계 공격(Cross-tenant Attack), 자원 남용(Resource Abuse), 공급망(Supply Chain) 경로처럼 **공격자가 클라우드 구조를 이용하는 방법**.

| 질문 | 절 |
|------|:---:|
| 클라우드라서 새로 생기는 위험은 무엇인가? | [2.1](#21-클라우드-고유-위험) |
| 왜 클라우드에서 공격이 쉬워지는가? | [2.2](#22-왜-가능한가) |
| 대표적인 공격은 어떻게 진행되는가? | [3.1](#31-설정-오류-악용)~[3.6](#36-공급망과-제3자-경로) |
| 피해는 어떤 모습인가? | [4](#4-영향-impact) |
| 어떻게 막고, 찾고, 시험하는가? | [5.1](#51-예방)~[5.3](#53-시험) |

- 문서는 **구조적 원인(2.2) → 공격 시나리오(3) → 탐지 신호(5.2) → 대응 통제(5.1)** 순서로 이어 읽도록 구성했다. 예를 들어 자격 증명이 경계가 되는 구조는 3.2의 키 탈취 시나리오로, 접근 키·외부 신뢰 변경 경보라는 탐지 신호로, 장기 키 제거라는 통제로 이어진다.

| 참고 체계 | 이 문서와의 관계 |
|----------|-----------------|
| CSA Top Threats | 클라우드의 주요 위협·취약점(Vulnerability)·위험을 분석하는 연구 보고서 시리즈. 판마다 다루는 위협과 순서가 달라 인용할 때는 판을 밝힌다 |
| MITRE ATT&CK | 클라우드 관련 플랫폼의 공격 기법. 탐지·대응 설계의 공통 언어 → [6.1 공격 유형과 ATT&CK 연관 기법](#61-공격-유형과-attck-연관-기법) |
| *NIST SP 800-144* | 퍼블릭 클라우드의 보안·개인정보 고려사항 |

- 관리 평면 자체의 위협은 [Management Plane Security 3.4 관리 평면 위협](management-plane-security.md#34-관리-평면-위협), 가상화 계층의 격리 위협은 [Virtualization Security 2.2 격리는 어디서 깨지는가](virtualization-security.md#22-격리는-어디서-깨지는가)에 있다. 이 문서는 그 위협들을 클라우드 전체의 공격 흐름으로 묶는다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 클라우드 고유 위험

| 위험 | 내용 | 고객이 할 수 있는 일 |
|------|------|---------------------|
| 공유 기술 (Shared Technology) | 하이퍼바이저·하드웨어·관리 계층·멀티 테넌트 SaaS 애플리케이션을 여러 고객이 함께 쓴다. 공유 계층의 결함은 여러 고객에 동시에 영향을 줄 수 있다 | 격리 수준과 전용 자원 선택지 평가(전용 자원·기밀 컴퓨팅(Confidential Computing)), 데이터 암호화·키 분리(Key Separation)·최소 권한(Least Privilege), 사업자 사고 통지와 영향 평가(Impact Assessment) 절차, 보증 자료 확인. 이 통제들은 공유 계층의 취약점 자체를 없애지는 않는다 → [Virtualization Security](virtualization-security.md) |
| 사업자 내부자 (CSP Insider) | 사업자 운영자는 고객이 보지 못하는 계층에 접근할 수 있다. 악의뿐 아니라 실수도 포함된다 | 사업자의 내부자 통제·접근 기록에 대한 보증 자료 확인, 제공되는 경우 사업자 접근 승인·기록 기능, 고객 관리 키(Customer-Managed Key) → [Management Plane Security 5.2 계층별 책임과 확인 항목](management-plane-security.md#52-계층별-책임과-확인-항목) |
| 가시성·통제 부족 | 사업자 계층의 로그·설정·물리 시설을 직접 볼 수 없고, 서비스가 주는 로그와 설정만 쓸 수 있다. SaaS일수록 범위가 좁다 | 서비스 선택 시 로그·보안 설정 제공 범위 확인, 제공되는 로그를 모두 수집, 보증 자료로 나머지 확인 → [Shared Responsibility Model](shared-responsibility-model.md) |
| 법·관할 (Legal & Jurisdiction) | 데이터가 여러 나라에 저장·처리되면 데이터 위치뿐 아니라 고객·사업자·처리자의 소재지, 계약에 따라 적용 법률, 정부 기관의 접근 요구, 국경 간 이전(Cross-border Transfer) 제한, 보존 의무가 겹칠 수 있다. 사고 조사에서 고객이 직접 확보할 수 없는 사업자 내부 로그·인프라 자료는 계약과 법적 절차에 따른 사업자 협조가 필요할 수 있다 | 허용 지역 정책, 계약상 데이터 위치·통지 조항, 국경 간 이전 검토 → [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#34-국경-간-데이터-이전) |
| 사업자 의존과 종속 | 사업자의 장애·정책 변경·서비스 종료·계약 분쟁이 그대로 업무 위험이 된다. 사업자 고유 기능을 많이 쓸수록 옮기기 어렵다 | 이식성(Portability)·가역성(Reversibility) 설계, 종료 계획, 다중 지역·대안 검토 → [Secure Cloud Design](secure-cloud-design.md) |
| 셀프서비스의 확산 (위험 증폭 요인) | 위험 자체라기보다 통제가 부족할 때 위험을 키우는 운영 특성이다. 누구나 짧은 시간에 자원을 만들 수 있어 승인되지 않은 자원과 계정이 자산 목록(Asset Inventory) 밖에서 늘어난다 | 조직 수준 정책, 자원 목록 자동 수집, 계정 생성 통제 → [Asset & Data Security in Practice 3.2 Cloud](../../security-fundamentals/asset-data-security/asset-data-in-practice.md#32-cloud) |

- 이 위험 가운데 일부는 고객이 직접 통제하기 어렵다. 사업자 선택, 계약, 아키텍처와 보안 통제(Security Control)로 가능성을 낮추고 영향을 제한하며(전용 자원·데이터 위치 제한·암호화로 일부는 크게 줄일 수 있다), 고객이 직접 없앨 수 없는 부분은 사업자의 보증·감사 자료와 운영 통제를 확인한 뒤 위험 평가(Risk Assessment)에서 잔여 위험(Residual Risk)으로 평가·기록한다 → [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md)

### 2.2 왜 가능한가

아래 일곱 가지는 표준이 정한 분류가 아니라, 클라우드 위험의 구조적 원인을 설명하려고 이 지식베이스가 세운 분석 틀이다.

| 근본 원인(Root Cause) | 설명 |
|-----------|------|
| 설정이 곧 경계 | 네트워크 경계, 저장소 공개 여부, 권한이 모두 설정 값이다. 한 줄의 실수가 바로 노출이 된다 |
| 신원(Identity)이 곧 경계 | 관리 API에 닿는 데 필요한 것은 네트워크 위치보다 자격 증명이다. 유출된 키 하나가 환경 전체에 닿을 수 있다 |
| 자동화와 속도 | 템플릿·파이프라인이 실수를 대량으로 복제하고, 공격자도 같은 API로 빠르게 탐색·확산한다 |
| 책임 오해 | 고객 몫을 사업자가 지켜 준다고 가정하거나, 서비스마다 다른 책임 경계를 같다고 본다 |
| 기본값과 편의 기능 | 공개 공유 링크(Public Sharing Link), 넓은 기본 권한, 장기 키 발급처럼 편한 기능이 위험한 설정을 쉽게 만든다 |
| 짧은 수명 | 양면이 있다. 짧은 수명의 임시 자격 증명(Temporary Credential)은 장기 키보다 노출 피해를 줄이지만, 임시 자원은 실행 흔적·로그가 조사 전에 사라지고, 점검 주기 사이에 생겼다 없어져 수명주기와 권한 변경을 추적하기 어렵다 |
| 공유와 위임 | 여러 계정·외부 도구·사업자 서비스 사이의 신뢰 관계(Trust Relationship)가 복잡해져 위임 경로를 다 보기 어렵다 |

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 설정 오류 악용

공격자는 인터넷 전체를 자동으로 훑어 **공개된 저장소, 공유된 스냅숏, 전체 인터넷에 열린 관리 포트·데이터베이스**를 찾는다. 침투 기술이 필요 없는 경우가 많다.

| 설정 오류의 예 | 결과 |
|---------------|------|
| 저장소 정책·공유 링크로 객체 공개 | 데이터 대량 유출 |
| 스냅숏·이미지·백업을 외부 계정 또는 전체 공개로 공유 | 디스크 전체와 그 안의 비밀 값 유출 |
| 관리 포트·데이터베이스를 전체 인터넷에 개방 | 무차별 대입(Brute Force), 알려진 취약점 악용 |
| 지나치게 넓은 신원 정책(모든 작업·모든 자원 허용) | 한 신원 침해가 환경 전체로 확산 |
| 감사 로그 미설정 | 사고 여부와 범위를 확인할 수 없음 |

- 설정 오류는 공격이 아니라 **공격의 입구**다. 그래서 대응의 중심은 배포 전 검사와 지속적인 설정 점검이다 → [Cloud Posture & Compliance](../posture-compliance/README.md)

### 3.2 자격 증명 탈취와 관리 평면 악용

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 공격자
    participant R as 코드 저장소
    participant API as 관리 API
    participant L as 감사 로그
    participant S as 저장소·백업
    A->>R: 공개 저장소에서 장기 접근 키 발견
    A->>API: 키로 신원·권한 확인
    API-->>A: 넓은 관리 권한
    A->>API: 감사 로그 중지 요청
    API->>L: 기록 중지
    A->>API: 새 접근 키 생성, 외부 계정 신뢰 추가
    A->>S: 데이터 복사 후 백업 삭제
    Note over A,S: 금전 요구 또는 데이터 판매
```

텍스트 설명: 관리 권한을 탈취한 공격자가 쓸 수 있는 대표 시나리오다. 모든 공격이 이 순서를 따르지는 않는다(로그를 끄지 않고 유출하거나, 백업을 지우지 않고 금전을 요구할 수도 있다).
1. 공격자가 공개 코드 저장소·파이프라인 로그·단말에서 장기 접근 키를 찾는다. 피싱이나 세션 토큰 탈취도 같은 출발점이다 → [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md)
2. 키로 관리 API를 호출해 자기 신원과 권한을 확인하고, 어떤 자원이 있는지 탐색한다.
3. 권한이 넓으면 감사 로그를 끄거나 보존 기간(Retention Period)을 줄여 이후 활동을 숨긴다.
4. 새 접근 키 생성이나 외부 계정에 대한 신뢰 관계 추가로, 원래 키를 바꿔도 남는 지속 거점(Persistence)을 만든다.
5. 데이터를 공격자 계정으로 복사하고, 복구를 막으려 백업·스냅숏을 지운 뒤 금전을 요구한다.

- 각 단계는 다른 통제로 끊을 수 있다. 장기 키 제거(1), 최소 권한(Least Privilege)(2), 조직 수준 정책과 별도 계정 로그(3), 신원·신뢰 관계 변경 경보(4), 별도 계정 백업과 변경 불가능한 보존·삭제 보호(5). 각 단계는 서로 독립된 예방·탐지·복구 통제로 끊는다. 별도 계정의 로그와 백업은 그 계정의 관리 권한이 공격받은 권한과 분리되어 있어야 효과가 있다. 조직 전체의 최고 권한이 넘어가면 보호가 충분하지 않을 수 있다 → [Management Plane Security 3.5 보호 원칙](management-plane-security.md#35-보호-원칙)

### 3.3 메타데이터 서비스 악용

인스턴스 메타데이터 서비스(IMDS:Instance Metadata Service)는 가상 머신(VM:Virtual Machine) 안에서 자기 정보와 임시 자격 증명을 조회하는 내부 주소다. 웹 애플리케이션에 서버 측 요청 위조(SSRF:Server-Side Request Forgery) 취약점이 있고 메타데이터 보호가 부족하면, 공격자는 애플리케이션을 시켜 이 주소를 호출하게 하고 **인스턴스에 붙은 역할의 임시 자격 증명**을 얻는다. 그 뒤는 3.2와 같은 관리 평면 악용으로 이어진다.

- 대응은 겹겹이 둔다. 애플리케이션의 SSRF 방어, 메타데이터 서비스의 강화된 접근 방식(세션 토큰 방식 등. 방식과 효과는 사업자 구현마다 다르며 일부 SSRF 경로만 어렵게 한다), 메타데이터 접근 제한, 인스턴스 역할(Instance Role)의 최소 권한. 하나만으로는 충분하지 않다 → [Request Forgery 3.2 SSRF 시나리오](../../security-fundamentals/web-app-security/request-forgery.md#32-ssrf-시나리오), [Workload Identity 3.3 클라우드 워크로드 신원과 메타데이터 서비스](../../security-fundamentals/pki-identity/workload-identity.md#33-클라우드-워크로드-신원과-메타데이터-서비스)

### 3.4 테넌트 경계 공격

| 경계 | 공격 방식 | 누가 막는가 |
|------|----------|------------|
| 가상화 계층 | 가상 머신 탈출, 부채널(Side Channel)로 같은 호스트의 다른 고객에 접근 | 사업자(패치·격리 설계). 고객은 격리 수준 선택 → [Virtualization Security 2.2 격리는 어디서 깨지는가](virtualization-security.md#22-격리는-어디서-깨지는가) |
| 사업자 관리 서비스 | 여러 고객이 함께 쓰는 관리형 서비스(Managed Service)의 인증·인가(Authorization) 결함으로 다른 고객 자원에 접근 | 사업자. 고객은 보안 공지 추적과 영향 평가 |
| SaaS 애플리케이션 | 테넌트 식별자를 바꿔 다른 테넌트 데이터 조회, 테넌트 인가 누락 | SaaS 제공자 → [Authorization Attacks 3.5 멀티테넌트 격리 실패](../../security-fundamentals/access-control/authorization-attacks.md#35-멀티테넌트-격리-실패) |
| 교차 계정(Cross-account) 위임 | 여러 고객을 대신해 고객 계정 권한을 쓰는 제3자 서비스가, 요청한 고객과 위임된 권한의 소유자를 제대로 연결·검증하지 못해 다른 고객의 요청에 피해 고객의 권한을 잘못 쓰는 문제(Confused Deputy). 예: 고객 B가 고객 A의 역할 식별자를 제출 | 위임받는 서비스 제공자(요청 주체 검증)와 위임을 설정하는 고객(고객별 외부 식별자 같은 신뢰 정책(Trust Policy) 조건) → [Authorization Attacks 6.4 교차 계정 위임의 Confused Deputy 방지](../../security-fundamentals/access-control/authorization-attacks.md#64-교차-계정-위임의-confused-deputy-방지) |

- 공유 계층의 결함은 고객이 직접 막을 수 없다. 고객 쪽 대비는 **격리 수준 선택, 데이터 암호화와 키 분리, 최소 권한, 사업자 사고 통지와 영향 평가 절차**이며, 이들은 피해를 줄일 뿐 공유 계층 취약점을 제거하지 않는다. 저장·전송 중 암호화(Encryption in Transit)는 공유 실행 계층이 침해되어 사용 중 데이터가 노출되는 위험까지 막지 못한다.

### 3.5 자원 남용과 서비스 거부

| 유형 | 흐름 | 결과 |
|------|------|------|
| 자원 탈취 (Resource Hijacking) | 탈취한 권한으로 대량의 연산 자원을 만들어 암호화폐 채굴 등에 씀. 평소 쓰지 않는 지역을 고르기도 함 | 비용 폭증, 서비스 한도(Service Quota) 고갈 |
| 비용 소진 공격 | 사용량 과금(Usage-based Billing) 서비스(함수, 저장소 전송, 외부 API)에 요청을 쏟아 비용을 키움. 연구 문헌과 업계에서 Denial of Wallet이라고 부른다(ATT&CK의 독립 기법명은 아님) | 예산 초과, 서비스 중단 결정 강요 |
| 서비스 거부 (DoS:Denial of Service) | 공개 엔드포인트에 대량 트래픽이나 무거운 요청 | 가용성(Availability) 저하. 자동 확장(Auto Scaling)이 있으면 비용 피해가 커지고, 할당량(Quota) 초과·데이터베이스 연결·큐·외부 API 고갈로 가용성 피해도 함께 생길 수 있음 |

- 자동 확장과 사용량 기반 과금은 공격 트래픽에 맞춰 자원을 계속 늘리므로 **비용 피해를 키울 수 있고**, 확장 한계·할당량에 닿으면 가용성 피해도 생긴다. 확장 상한, 예산 경보(Budget Alert), 요청 한도(Rate Limit), 사업자의 분산 서비스 거부(DDoS:Distributed Denial of Service) 방어를 함께 쓴다.

### 3.6 공급망과 제3자 경로

| 경로 | 예 |
|------|---|
| 서드파티 연동 | 관리 권한을 위임받은 외부 도구·서비스가 침해되어 그 권한으로 고객 환경에 접근 |
| 이미지·템플릿·모듈 | 공용 이미지 저장소(Public Image Registry)의 변조된 이미지, 출처 불명의 인프라 코드(IaC:Infrastructure as Code) 모듈 |
| 파이프라인 | 배포 파이프라인의 침해로 정상 배포 흐름 안에서 악성 변경 → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| 사업자의 공급망 | 사업자가 쓰는 하위 서비스 조직·하드웨어·소프트웨어의 결함 → [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md) |

- 이 경로는 정상적인 업무 흐름과 신뢰 관계로 연결되어 있어, 악용되면 **승인된 계정·API·배포 절차를 쓴 행위처럼 보일 수 있다.** 모든 공급망 공격이 정상 경로로 들어오는 것은 아니며(취약점 악용·악성 코드 주입 등), 별도의 신뢰 검증과 변경 감시가 필요하다. 위임 권한의 최소화, 연동 목록과 정기 검토, 이미지·모듈 출처 검증이 대응의 중심이다 → [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md)

## 4. 영향 (Impact)

| 관점 | 피해 |
|------|------|
| 기밀성(Confidentiality) | 공개 저장소·스냅숏·복제를 통한 데이터 대량 유출, 비밀 값 노출로 다른 시스템 침해 |
| 무결성(Integrity) | 설정·권한·네트워크 규칙 변조, 파이프라인을 통한 악성 배포, 로그 변조 |
| 가용성 | 자원·백업 삭제, 키 삭제로 데이터 복구 불가, 서비스 거부, 사업자 장애에 따른 중단 |
| 비용 | 자원 탈취와 비용 소진 공격으로 예산 초과 |
| 법·규제 | 개인정보 유출 신고, 관할 충돌, 계약 위반 |
| 범위 | 관리 권한 하나가 여러 계정·지역·서비스로 번짐. 공유 계층 결함은 여러 고객에 동시에 영향 |

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 대상 | 예방 통제(Preventive Control) |
|------|----------|
| 설정 | 안전한 기준선(Baseline), 배포 전 인프라 코드 검사, 조직 수준 정책으로 공개 설정·위험 작업 제한 |
| 신원 | 장기 키 제거, 피싱 저항 인증(Phishing-Resistant Authentication), 최소 권한, 관리 계정 분리, 교차 계정 위임에 대상 특정 조건 → [Identity & Access Management](../iam/README.md) |
| 워크로드 | 메타데이터 서비스 강화, SSRF 방어, 승인된 이미지만 사용, 실행 역할 최소화 |
| 데이터 | 저장소 공개 차단, 암호화와 키 분리, 별도 계정 백업과 삭제 보호 → [Data Protection](../data-protection/README.md) |
| 네트워크 | 관리 포트·데이터베이스의 인터넷 비공개, 사설 연결, 기본 거부(Default Deny) → [Cloud Network Security](../network-security/README.md) |
| 비용 | 확장 상한, 서비스 한도, 예산 경보 |
| 사업자 위험 | 보증 자료 검토, 계약상 데이터 위치·통지·감사 조항, 종료 계획 |

### 5.2 탐지

| 신호 | 어디서 보는가 |
|------|-------------|
| 감사 로그 중지·보존 기간 축소, 조직 정책 변경 | 관리 이벤트 감사 로그 |
| 새 접근 키·관리 사용자 생성, 외부 계정 신뢰 추가 | 관리 이벤트 감사 로그 |
| 평소 쓰지 않는 지역·서비스의 자원 생성, 급격한 비용 증가 | 감사 로그, 비용 경보(Cost Alert) |
| 저장소 공개 설정, 스냅숏 외부 공유 | 감사 로그, 지속적 설정 점검 |
| 임시 자격 증명이 원래 발급된 워크로드·신원·네트워크·지역과 다른 환경에서 사용 | 감사 로그의 출발지 정보, 사업자 위협 탐지(Threat Detection) 기능 |
| 대량 데이터 읽기·외부 계정으로의 복사 | 데이터 접근 로그, 흐름 기록(Flow Log) |

- 각 신호는 단독으로 공격을 확정하지 않는다. 정상 변경 작업과 비교해 위험도를 판단하는 신호다.
- 탐지 규칙(Detection Rule)의 설계와 운영은 [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)과 [Cloud Security Operations](../cloud-security-operations/README.md)에서 다룬다. 로그가 공격자 손이 닿지 않는 곳에 있어야 탐지가 성립한다 → [Management Plane Security 3.5 보호 원칙](management-plane-security.md#35-보호-원칙)

### 5.3 시험

| 시험 | 내용 |
|------|------|
| 설정 점검 | 기준선 대비 설정 차이(Drift), 공개 자원, 넓은 권한을 자동 도구와 수동 검토로 확인 |
| 권한 경로 분석 | 각 신원이 실제로 도달할 수 있는 권한과 권한 상승(Privilege Escalation) 경로 |
| 침투 시험(Penetration Testing) | 공개 엔드포인트, SSRF와 메타데이터 경로, 탈취 키를 가정한 관리 평면 시나리오. 사업자의 보안 시험 정책·허용 범위·사전 승인 요건(Pre-approval Requirement)·금지 행위(Prohibited Activities)를 먼저 확인한다. 고객이 소유·관리하는 자원과 테넌트 구성(가상 네트워크·신원·저장소·가상 머신)은 허용 범위 안에서 시험하고, 사업자 소유의 물리 인프라·공유 하이퍼바이저·관리 서비스는 고객의 임의 시험 대상에 넣지 않는다 |
| 탐지 시험(Detection Testing) | 3.2의 단계(로그 중지, 키 생성, 신뢰 추가)를 시험 환경에서 재현해 경보가 울리는지 확인 |
| 복구 시험(Recovery Test) | 계정 침해를 가정해 별도 계정 백업으로 복구 |

- 점검 절차와 보고 양식은 [Cloud Security Assessment](../assessment/README.md), 위협 모델링으로 시나리오를 고르는 방법은 [Threat Modeling in Practice 3.2 Cloud](../../security-fundamentals/threat-modeling/threat-modeling-in-practice.md#32-cloud)에 있다.

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 공격 유형과 ATT&CK 연관 기법

아래는 이해를 돕는 예시다. 공격 유형과 기법은 일대일로 대응하지 않으며, 기법의 이름과 분류는 ATT&CK 판에 따라 바뀌므로 탐지 규칙을 만들 때는 현행판을 확인한다.

| 공격 유형 | 연관 기법 (예) |
|----------|---------------|
| 설정 오류 악용 | Data from Cloud Storage, Exploit Public-Facing Application, Cloud Storage Object Discovery |
| 자격 증명 탈취와 관리 평면 악용 | Valid Accounts: Cloud Accounts, Unsecured Credentials, Cloud Service Discovery, Cloud Infrastructure Discovery, Disable or Modify Cloud Log, Account Manipulation, Create Account: Cloud Account, Cloud Administration Command(관리 API로 가상 머신 안에서 명령 실행), Cloud Application Integration(SaaS 앱 연동으로 지속 거점) |
| 메타데이터 서비스 악용 | Unsecured Credentials: Cloud Instance Metadata API |
| 데이터 유출 | Transfer Data to Cloud Account, Data from Cloud Storage |
| 자원 남용 | Resource Hijacking (비용 소진 공격은 이 기법이나 서비스 거부 기법과 연관 지어 볼 수 있다) |
| 서비스 거부 | Network Denial of Service, Endpoint Denial of Service |
| 파괴 | Data Destruction, Inhibit System Recovery, Modify Cloud Compute Infrastructure |
| 공급망·제3자 | Supply Chain Compromise, Trusted Relationship (서로 다른 기법) |

### 6.2 위험 평가의 입력으로 쓰기

클라우드 위협을 위험 평가에 넣을 때는 **가능성을 높이는 조건**과 **영향을 키우는 조건**을 따로 본다.

| 구분 | 확인할 조건 |
|------|------------|
| 가능성을 높이는 조건 | 장기 키의 존재, 인터넷에 공개된 자원, 넓은 권한, 서드파티 연동 수, 메타데이터 보호 미적용, 설정 점검 부재 |
| 영향을 키우는 조건 | 한 계정에 모인 환경, 같은 계정의 백업, 감사 로그를 끌 수 있는 권한, 민감 데이터의 양, 관할이 여러 곳인 데이터 |
| 고객이 줄일 수 없는 조건 | 공유 계층 결함, 사업자 내부자, 사업자 장애 — 보증 자료와 계약으로 확인하고 잔여 위험으로 기록 |

- 위험 수준을 정하는 방법은 [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md)에 있다.

### 6.3 점검 증거

| 항목 | 증거 |
|------|------|
| 공개 자원 | 공개 저장소·공유 스냅숏·인터넷 개방 포트 목록과 조치 기록 |
| 신원 | 장기 키 목록, 최고 권한 계정 상태, 권한 분석 결과, 교차 계정 신뢰 목록 |
| 로그 | 계정·지역별 감사 로그 활성화 상태, 보관 위치와 변경 불가능 설정, 데이터 접근 로그 범위 |
| 메타데이터 | 강화된 접근 방식 적용 현황, 인스턴스 역할 권한 |
| 비용 | 예산 경보·확장 상한 설정 |
| 사업자 위험 | 보증 보고서(Assurance Report) 검토 기록, 계약 조항, 종료 계획 |

## 관련 문서

- 이전: [Management Plane Security](management-plane-security.md)
- 다음: [Secure Cloud Design](secure-cloud-design.md)
- 신원 공격 일반: [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md)
- 인가 공격 일반: [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md)
- 위협 모델링: [Threat Modeling in Practice](../../security-fundamentals/threat-modeling/threat-modeling-in-practice.md)
- 로드맵: [Cloud Security Fundamentals](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| CSA Top Threats | 클라우드 주요 위협의 관점 (판을 고정하지 않고 일반 관점만 사용) |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 클라우드 고유 위험의 관점 |
| *NIST SP 800-144* | 퍼블릭 클라우드의 보안·개인정보 고려사항 |
| MITRE ATT&CK (Enterprise, 클라우드 관련 플랫폼) | 공격 기법 연관 |

- 고유 위험 표, 공격 유형 분류, 시나리오, 대응 표는 위 자료와 일반적인 클라우드 사고 유형을 바탕으로 이 지식베이스가 재구성한 해설이다.
