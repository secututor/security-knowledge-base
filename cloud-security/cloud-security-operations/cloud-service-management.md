# Cloud Service Management

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CIS=Center for Internet Security, CSA=Cloud Security Alliance, COSO=미국 트레드웨이위원회 후원조직위원회, ISACA=정보시스템 감사·통제 전문가 단체(COBIT 관리)

클라우드 서비스를 **어떻게 바꾸고 내보내며, 무엇으로 구성되어 있는지 어떻게 알고, 장애와 그 원인을 어떻게 다루며, 약속한 수준·가용성(Availability)·용량을 어떻게 지키고, 이 모든 활동에 보안을 어떻게 넣는가**를 다루는 문서다.
클라우드에서는 변경이 잦고 자동화되어 있으며, 자원이 짧게 살다 사라지고, 사업자가 고객의 통제 밖에서 서비스를 바꾸거나 점검한다. 그래서 장비 대장과 변경 회의 중심의 전통적인 운영 프로세스를 그대로 가져오면 실제 변경을 따라가지 못한다. 변경·구성의 실수는 공개 노출·권한 확대 같은 보안 사고(Security Incident)로 이어질 수 있어, 운영 프로세스는 보안 통제(Security Control)가 놓이는 자리이기도 하다.
이 문서는 여러 사업자와 서비스 관리 자료에 공통으로 나타나는 구조를 바탕으로 쓴다. 기능의 이름과 동작은 사업자와 도구마다 다르다.

## 1. 개요 (What)

서비스 관리(Service Management)는 **IT 서비스를 계획·설계·전달·운영·개선하는 관리 활동의 묶음**이다. 이 문서는 그중 대표적인 열두 활동(변경·릴리스·배포·구성·사고·문제·서비스 수준(Service Level)·가용성·용량·연속성·정보보안·지속 개선(Continual Improvement))이 클라우드에서 어떻게 달라지고, 각 활동의 어디에 보안 통제가 들어가는가를 다룬다.

공항 운영에 비유할 수 있다. 활주로 공사 일정(변경)을 정하고, 새 항공편 묶음(릴리스)을 띄우고, 비행기를 게이트에 배정한다(배포). 어떤 장비가 어디 있는지 대장(구성)이 있어야 사고(사고 관리(Incident Management))가 나면 무엇이 영향을 받는지 알고, 같은 고장이 반복되면 원인(문제 관리(Problem Management))을 찾는다. 정시 운항률(서비스 수준)·운항 가능 시간(가용성)·수용 인원(용량)을 관리하고, 관제 시스템이 멈춰도 운항을 이어 가는 계획(연속성)을 둔다. 그런데 클라우드에서는 공항 건물 일부를 다른 회사(사업자)가 운영하고, 그 회사가 공사 일정을 따로 공지한다.

| 질문 | 절 |
|------|:---:|
| 클라우드에서 운영 프로세스는 무엇이 다른가? | [2.1](#21-클라우드에서-달라지는-것) |
| 열두 활동은 서로 어떻게 이어지는가? | [2.2](#22-활동의-묶음과-흐름) |
| 변경을 어떻게 통제하는가? | [3.1](#31-변경-관리) |
| 릴리스와 배포는 무엇이 다른가? | [3.2](#32-릴리스와-배포-관리) |
| 짧게 사는 자원의 구성을 어떻게 아는가? | [3.3](#33-구성-관리) |
| 장애와 그 원인을 어떻게 다루는가? | [3.4](#34-사고와-문제-관리) |
| 서비스 수준·가용성·용량은 무엇에 달려 있는가? | [3.5](#35-서비스-수준가용성용량-관리) |
| 연속성과 정보보안은 어떻게 녹이는가? | [3.6](#36-연속성과-정보보안-관리) |
| 무엇을 기준으로 개선하는가? | [3.7](#37-지속-개선) |
| 사업자의 공지는 어느 프로세스로 들어가는가? | [3.8](#38-사업자-공지와-고객-프로세스의-연결) |
| 운영 통제 프레임워크(Control Framework)와는 어떤 관계인가? | [3.9](#39-운영-통제-프레임워크와의-관계) |

- 열두 활동은 이 지식베이스가 클라우드 보안 운영(Security Operations)과 맞닿는 대표 활동으로 고른 것이며, 특정 표준의 공식 목록이 아니다. 명칭 대응은 [5.1 활동 명칭의 대응](#51-활동-명칭의-대응)에 있다.
- 보안 사고 대응은 [Cloud Incident Response](cloud-incident-response.md)에, 인프라 코드(IaC:Infrastructure as Code)와 설정 차이(Drift)는 [Cloud Application Development](../cloud-native/cloud-application-development.md)에, 업무 영향 분석(BIA:Business Impact Analysis)과 복구 전략(Recovery Strategy)은 [Business Continuity](../../security-fundamentals/business-continuity/README.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 클라우드에서 달라지는 것

| 일반 운영 | 클라우드에서 | 운영 프로세스에 미치는 영향 |
|---------|------------|----------------------|
| 변경은 정해진 시간에 사람이 수행 | 배포 파이프라인과 인프라 코드가 변경을 자주 반영하고, 콘솔·API(Application Programming Interface)로 즉시 바꿀 수도 있음 | 변경 승인을 회의가 아니라 파이프라인의 검사·승인 단계와 정책으로 넣고, 파이프라인 밖의 변경을 탐지해야 함 |
| 구성 항목은 오래 사는 장비 | 자원이 자동 확장(Auto Scaling)·재배포로 생기고 사라짐 | 개별 자원보다 이미지·템플릿·인프라 코드를 구성의 기준으로 삼고, 실제 상태는 사업자의 자원 목록으로 확인 |
| 인프라 변경은 조직이 결정 | 사업자가 유지보수·기능 변경·기본값 변경·API 버전 종료를 공지하고 수행 | 사업자 공지를 받아 고객의 변경·릴리스·사고 프로세스로 넣는 경로가 필요 |
| 용량은 장비를 사서 늘림 | 자동 확장과 사업자의 할당량(Quota)·요청 속도 제한(Rate Limiting, Throttling), 지역별 실제 자원 부족, 비용 한도 | 용량 관리(Capacity Management)가 성능뿐 아니라 할당량·실제 자원 확보·비용·사업자 제약을 함께 다룸 |
| 가용성은 자체 설비 이중화 | 사업자의 서비스 가용성과 고객의 다중 영역·지역 설계가 함께 결정 | 사업자 서비스 수준 계약(SLA:Service Level Agreement)만으로 고객 서비스의 가용성이 정해지지 않음 |
| 장애는 내부 문제 | 사업자 장애, 연동 SaaS(Software as a Service) 장애, 고객 변경 실수가 섞임 | 사고 관리에서 원인 위치를 구분하고, 문제 관리에 사업자의 사후 분석 보고(Post-incident Report, Post-mortem)를 반영 |

### 2.2 활동의 묶음과 흐름

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    CH["변경"] --> RL["릴리스"]
    RL --> DP["배포"]
    CF["구성"] --- A(["영향 범위 판단"]) --> CH
    DP --> CF
    DP --> IN["사고"]
    IN --> PB["문제"]
    PB --- B(["원인 제거"]) --> CH
    SL["서비스 수준"] --> AV["가용성·용량·연속성"]
    AV --> CH
    PB --> CI["지속 개선"]
    SL --> CI
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A,B aux
```

텍스트 설명: 변경은 릴리스로 묶여 배포되고, 배포 결과는 구성 정보를 갱신한다. 구성 정보는 다음 변경의 영향 범위를 판단하는 근거가 된다. 배포 뒤 서비스가 중단·저하되면 사고 관리가 복구하고, 반복되거나 원인이 불분명하면 문제 관리가 근본 원인(Root Cause)을 찾아 변경으로 제거한다. 서비스 수준 목표(SLO:Service Level Objective)는 가용성·용량·연속성 요구로 이어지고, 그 요구를 맞추기 위한 조치도 변경으로 들어간다. 문제 관리의 결과와 서비스 수준의 측정은 지속 개선의 입력이 된다. 정보보안 관리는 이 모든 활동에 보안 요구를 넣는 활동이라 그림에 따로 두지 않았다. 이 그림은 이 지식베이스의 설명용 모델이며 특정 표준의 공식 흐름이 아니다.

## 3. 상세 (Details)

### 3.1 변경 관리

변경 관리(Change Management)는 **변경의 위험을 평가하고 승인해, 서비스에 미치는 악영향 없이 변경이 이뤄지게 하는 활동**이다.

| 변경 유형 | 내용 | 클라우드에서 |
|---------|------|-----------|
| 표준 변경(Standard Change) | 위험이 낮고 절차가 정해져 미리 승인된 변경 | 검증된 템플릿·파이프라인으로 하는 반복 변경(예: 정해진 크기 안의 확장) |
| 일반 변경(Normal Change) | 변경마다 위험 평가(Risk Assessment)와 승인이 필요한 변경 | 인프라 코드 변경 요청(Change Request)의 검토·승인을 변경 기록으로 씀 |
| 긴급 변경(Emergency Change) | 사고 대응처럼 빨리 해야 하는 변경 | 사고 중 콘솔·API로 바꾼 설정을 사후에 기록·검토하고 인프라 코드에 반영 |

| 보안 접점 | 내용 |
|---------|------|
| 보안 영향 판단(Security Impact Analysis) | 권한·네트워크 경계·암호화·기록 설정을 바꾸는 변경은 보안 검토 대상으로 분류 |
| 직무 분리(Separation of Duties) | 변경 작성자와 승인자를 나누고, 파이프라인에서 작성자가 자기 변경을 승인할 수 없게 함 |
| 정책 검사 | 정책 코드(Policy as Code)로 위험한 설정(공개 저장소, 넓은 권한, 기록 중지)을 배포 전에 막거나 경고 |
| 파이프라인 밖의 변경 | 콘솔·API 직접 변경을 관리 작업 기록과 설정 차이 탐지로 찾아 변경 기록과 대조 → [Cloud Application Development 3.5 설정 차이](../cloud-native/cloud-application-development.md#35-설정-차이) |
| 되돌리기(Rollback) | 변경마다 되돌리는 방법을 정하고, 인프라 코드 버전으로 이전 상태를 재현할 수 있게 함 |
| 사업자 변경 | 사업자의 기본값 변경·기능 폐기·API 버전 종료는 고객 쪽 변경 요구로 등록(3.8) |

- 변경 승인은 회의가 아니라 증거의 문제다. 누가 무엇을 왜 바꾸었고 누가 승인했는지가 남아야 한다. 자동화된 변경도 파이프라인 실행 기록·검토 기록·승인 기록이 변경 기록이 된다.

### 3.2 릴리스와 배포 관리

릴리스 관리(Release Management)는 **무엇을 묶어 언제 사용자에게 제공할지 정하는 활동**이고, 배포 관리(Deployment Management)는 **그 구성요소를 실제 환경으로 옮기는 활동**이다. 배포는 했지만 기능을 아직 켜지 않는 경우처럼 두 활동이 분리될 수 있다.

| 활동 | 클라우드에서 | 보안 접점 |
|-----|-----------|---------|
| 릴리스 계획 | 기능 묶음, 기능 플래그(Feature Flag)로 켜는 시점, 사용자 대상 범위 | 보안 수정의 릴리스 우선순위, 보안 요구 충족 확인 |
| 산출물(Artifact) | 컨테이너 이미지, 함수 패키지, 인프라 코드 버전 | 산출물 서명·출처 확인, 취약점(Vulnerability) 검사 → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| 배포 방식 | 점진 배포(일부 사용자부터), 병행 환경 전환(Blue/Green Deployment), 일괄 교체 | 점진 배포 중 오류·보안 지표 감시, 이상 시 자동 중단 |
| 배포 신원(Identity) | 파이프라인이 쓰는 서비스 신원(Service Identity) | 배포 권한을 환경별로 나누고 운영 환경 배포 권한을 최소화 |
| 환경 분리 | 개발·시험·운영 계정 분리 | 운영 데이터를 시험 환경에 복사하지 않거나 비식별 처리 |
| 되돌리기 | 이전 버전 재배포, 트래픽 전환 | 되돌린 뒤에도 바뀐 데이터·스키마·권한은 따로 확인 |

### 3.3 구성 관리

구성 관리(Configuration Management)는 **서비스를 이루는 구성 항목(CI:Configuration Item)과 그 관계·상태를 정확히 유지해, 변경·사고·보안 판단의 근거로 쓰는 활동**이다.

| 원칙 | 클라우드에서 |
|-----|-----------|
| 정보의 원천 | 수작업 대장보다 아래 표의 네 원천을 쓰고, 구성 관리 데이터베이스(CMDB:Configuration Management Database)는 이를 모아 관계를 잇는 곳으로 씀. 어느 하나만을 유일한 원천으로 삼지 않음 |
| 관리 단위 | 짧게 사는 자원이 많으므로 템플릿·이미지·인프라 코드·정책의 버전을 중심으로 관리하되, 실제로 존재하는 개별 자원도 생성·변경·삭제 이력을 추적하고 태그로 소유자·서비스에 연결 |
| 기준선(Baseline) | 승인된 안전한 구성 기준선(Configuration Baseline)을 정하고, 실제 상태와의 차이를 정기적·자동으로 비교 |
| 관계 | 서비스 → 계정 → 자원 → 신원·네트워크·데이터의 의존 관계. 사고 때 영향 범위와 연락 대상을 찾는 근거 |
| 누락 | 태그 없는 자원, 쓰지 않는 지역의 자원, 연동 SaaS 설정은 목록에서 빠지기 쉬워 따로 조회 |

| 구성 정보 | 관리할 내용 | 원천 |
|----------|----------|------|
| 클라우드 자원 | 현재 존재하는 가상 머신(VM:Virtual Machine)·네트워크·저장소·데이터베이스 등 | 사업자의 자원 목록·조회 API |
| 실제 구성 상태 | 현재 적용된 설정, 네트워크 규칙, 권한, 정책 | 사업자의 구성 조회·구성 이력, 관리 작업 기록 |
| 선언된 구성 | 의도한 인프라 구성과 변경 이력 | 인프라 코드 저장소와 버전 관리(Version Control) |
| 배포 산출물 | 운영체제 이미지, 컨테이너 이미지(태그와 다이제스트), 애플리케이션 패키지 | 이미지·산출물 저장소, 배포 파이프라인 기록 |

- 선언된 구성과 실제 상태를 둘 다 관리한다. 인프라 코드에 특정 포트만 열도록 선언해도 누군가 콘솔에서 다른 포트를 열면 실제 상태가 달라진다(설정 차이). 인프라 코드만으로 실제 운영 상태를 대신할 수 없다.
- 비밀 정보와 자격 증명(Credential)은 인프라 코드에 평문으로 두지 않고 비밀 관리(Secrets Management) 체계로 분리한다.
- 구성 정보가 실제와 다르면 변경의 영향 판단과 사고 대응이 틀린 지도를 보고 움직이게 된다. 구성 정보의 정확성 자체를 점검 대상으로 둔다.
- 인프라 코드와 구성 관리 활동은 [Cloud Application Development 3.3 인프라 코드와 구성 관리](../cloud-native/cloud-application-development.md#33-인프라-코드와-구성-관리)에, 자산 목록(Asset Inventory)의 일반 원칙은 [Asset & Data Security Fundamentals](../../security-fundamentals/asset-data-security/asset-data-fundamentals.md)에 있다.

### 3.4 사고와 문제 관리

사고 관리(Incident Management)는 **서비스의 계획되지 않은 중단·품질 저하를 빨리 복구하는 활동**이고, 문제 관리(Problem Management)는 **사고의 근본 원인을 찾아 없애거나 영향을 줄이는 활동**이다. 서비스 관리의 사고는 보안 사고만이 아니라 모든 서비스 중단을 포함한다.

| 활동 | 클라우드에서 | 보안 접점 |
|-----|-----------|---------|
| 사고 분류 | 고객 변경 실수, 사업자 장애, 연동 서비스 장애, 용량 부족, 보안 사고를 구분 | 원인이 불분명한 중단(예: 갑작스러운 자원 삭제, 비용 급증)은 보안 사고 가능성을 함께 검토하고 보안 대응으로 넘기는 기준을 둠 → [Cloud Incident Response](cloud-incident-response.md) |
| 사업자 장애 | 사업자 상태 공지·계정별 상태 알림 확인, 우회(다른 영역·지역 전환) | 장애 중 임시 우회 조치(권한 확대, 통제 해제)를 기록하고 사후 원상 복구 |
| 문제 기록 | 반복 사고의 근본 원인, 알려진 오류(Known Error)와 임시 해결책(Workaround) | 보안 사고의 사후 검토(Post-Incident Review) 결과도 문제로 등록해 재발 방지 변경으로 이음 |
| 사업자 사후 분석 | 사업자가 공개·제공하는 장애 사후 분석 보고 | 고객 설계의 가정(영역 독립성, 관리 평면(Management Plane) 의존)을 다시 확인 |

### 3.5 서비스 수준·가용성·용량 관리

| 활동 | 내용 | 클라우드에서 |
|-----|------|-----------|
| 서비스 수준 관리(Service Level Management) | 서비스 목표를 고객과 합의하고 측정·보고 | 고객이 약속하는 수준은 사업자 SLA, 연동 서비스, 고객 설계를 함께 고려해 정함. 측정 지점(사용자 관점 응답·오류율)을 정의 |
| 가용성 관리(Availability Management) | 서비스가 필요할 때 쓸 수 있게 설계·감시 | 다중 영역·지역 배치, 관리 평면·신원 공급자(IdP:Identity Provider) 같은 공통 의존 요소의 장애 대비, 사업자 유지보수 일정 반영 |
| 용량 관리(Capacity Management) | 현재와 미래의 수요에 맞는 성능·용량 확보 | 자동 확장 범위, 할당량·요청 속도 제한, 지역별 실제 자원 부족, 비용 한도. 재해 복구용 대체 지역의 할당량 확인·증설과 실제 자원 확보 가능성 검증 |

- 주요 사업자의 서비스별 SLA는 가용성 목표를 밑돌 때 서비스 크레딧(Service Credit)이나 이에 준하는 요금상 보상을 정하는 경우가 많다. 크레딧은 대개 이후 이용료에 적용되며, 고객의 영업 손실·데이터 손실·간접 손해를 자동으로 보전하는 보험이나 손해배상과는 다르다. 보상 범위와 그것이 유일한 구제 수단인지는 서비스별 SLA와 기본 계약으로 확인하고, 가용성 목표는 고객 설계로 확보한다.
- 할당량과 요청 속도 제한은 서비스, 계정이나 프로젝트, 지역·영역 같은 사업자별 범위로 적용된다. 할당량은 실제 자원 용량의 보장이 아니어서, 할당량이 충분해도 특정 지역에서 원하는 자원 유형(가속기 등)의 실제 용량을 확보하지 못할 수 있다. 할당량 증설 요청은 검토 시간이 걸릴 수 있으므로 재해 복구(DR:Disaster Recovery) 전에 미리 확인한다.
- 여러 구성요소에 직렬로 의존하는 서비스의 전체 가용성은 각 구성요소의 가용성보다 낮아진다(중복 구성이나 우회 경로가 없고 장애가 서로 독립이라고 가정하면 각 가용성의 곱). 같은 지역·네트워크·관리 평면을 함께 쓰는 공통 원인 장애(Common-Cause Failure)처럼 장애가 서로 연관되면 단순 곱으로 계산할 수 없다. 그래서 사업자 SLA 값을 그대로 고객 서비스의 목표로 쓰지 않는다.
- 용량은 보안과 이어진다. 자동 확장 한도가 없으면 공격이나 오용이 비용 폭증으로 이어지고, 할당량이 부족하면 사고 대응·복구 때 새 자원을 만들지 못한다. 성능·용량 감시 항목은 [Cloud Logging & Monitoring 3.7 성능·용량 감시](cloud-logging-monitoring.md#37-성능용량-감시)에 있다.

### 3.6 연속성과 정보보안 관리

| 활동 | 내용 | 클라우드에서 |
|-----|------|-----------|
| 연속성 관리(Continuity Management) | 큰 장애·재해에도 합의한 수준으로 서비스를 이어 가거나 복구 | 지역 장애·사업자 장애·계정 침해를 시나리오에 넣고, 백업의 계정·지역 분리, 복구 절차 시험. 업무 영향 분석·복구 전략은 연속성 계획에서 정하고 이 활동은 그 계획을 운영에 연결 → [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud) |
| 정보보안 관리(Information Security Management) | 정보의 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability)을 지키도록 보안 정책(Security Policy)·통제·위험을 관리 | 정보보안 관리 체계(ISMS:Information Security Management System)의 요구를 변경(보안 검토)·릴리스(보안 시험)·구성(안전한 기준선)·공급자 관리(사업자 평가)·사고 관리(보안 사고 연계)에 넣음 → [Control Frameworks 3.1 ISO/IEC 27001과 27002](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#31-isoiec-27001과-27002) |

- 정보보안 관리를 별도 부서의 일로만 두면 변경·릴리스가 보안 검토를 거치지 않고 지나간다. 다른 활동의 절차 안에 보안 확인 단계가 있는지가 핵심 점검 대상이다.

### 3.7 지속 개선

지속 개선(Continual Improvement)은 **서비스와 관리 활동을 측정하고, 개선 기회를 찾아 우선순위를 정해 실행하고, 결과를 다시 측정하는 활동**이다.

| 입력 | 개선으로 이어지는 예 |
|-----|-----------------|
| 사고·문제의 사후 검토 | 반복 원인의 변경, 탐지 규칙(Detection Rule) 추가, 대응 절차 수정 |
| 서비스 수준 측정 | 목표 미달 구간의 설계 변경, 측정 지점 조정 |
| 감사·점검 발견사항 | 통제 보완, 증거 수집 자동화 |
| 사업자 변경·신기능 | 더 나은 관리형 기능으로 전환, 폐기 예정 기능 제거 |
| 비용·용량 추세 | 자원 규모 조정, 할당량 재계획 |

- 개선 과제를 개선 등록부(Continual Improvement Register)에 모아 소유자·기한·효과 측정 방법을 붙인다. 측정 없이 끝난 개선은 효과를 알 수 없다.

### 3.8 사업자 공지와 고객 프로세스의 연결

| 사업자 공지 | 받는 고객 프로세스 | 할 일 |
|-----------|---------------|------|
| 정기 유지보수·예정 작업 | 변경, 가용성 | 고객 변경 일정과 겹치지 않게 조정, 영향 서비스 확인 |
| 기능 폐기·API 버전 종료·기본값 변경 | 변경, 릴리스 | 영향받는 코드·설정 찾기, 이전 계획과 기한 |
| 장애·성능 저하 | 사고 | 고객 사고로 등록, 우회 조치, 고객 대상 소통 |
| 장애 사후 분석 | 문제, 가용성 | 설계 가정 재확인, 개선 과제 등록 |
| 보안 공지·취약점 권고 | 정보보안, 변경 | 고객 측 조치(설정·키 교체(Key Rotation)·버전 갱신) 여부 판단 → [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |
| 할당량·용량 제약 | 용량 | 할당량 증설 요청, 대체 지역 계획 |
| 약관·SLA 변경 | 서비스 수준 | 고객이 약속한 수준과 계약 검토 |

- 사업자는 예정된 유지보수, 서비스·기능 폐기, API 버전 종료, 주요 동작 변경을 서비스별 정책에 따라 공지한다. 공지는 상태 대시보드·콘솔·API·메일·구독형 알림 등으로 제공되며, 일부 알림은 고객이 대상 계정·프로젝트·지역·이벤트 유형과 수신 채널을 미리 설정해야 받을 수 있다. 버전 종료나 기본값 변경은 장애 알림과 다른 공지 체계로 올 수도 있다. 알림 설정, 공지를 받는 연락처와 담당 팀, 공지를 고객 프로세스로 옮기는 책임자를 정해 둔다. 사업자의 유지보수와 일정 관리는 [Management Plane Security 3.2 일정·오케스트레이션·유지보수](../fundamentals/management-plane-security.md#32-일정오케스트레이션유지보수)에 있다.

### 3.9 운영 통제 프레임워크와의 관계

운영 프로세스는 여러 통제 프레임워크가 요구하는 통제가 실제로 실행되는 자리다. 프레임워크마다 성격이 달라 같은 종류로 비교하지 않는다 → [Control Frameworks 5.2 프레임워크 성격 비교](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#52-프레임워크-성격-비교)

| 프레임워크 | 성격 | 운영 프로세스와의 관계 |
|-----------|------|------------------|
| *ISO/IEC 20000-1* | 서비스 관리 체계 요구사항(인증 기준) | 변경·릴리스·배포·구성·사고·문제·서비스 수준·가용성·용량·연속성·정보보안 관리와 개선을 관리 체계 요구로 정함 |
| ITIL(Information Technology Infrastructure Library) 4 | 서비스 관리 실무 지침 | 활동을 Practice로 설명하는 실무 프레임워크. 인증 가능한 요구사항 표준과는 성격이 다름 |
| *ISO/IEC 27001*, *ISO/IEC 27002* | 정보보안 관리 체계 요구사항과 통제 지침 | 변경 관리, 용량 관리, 구성 관리, 업무 연속성을 위한 ICT(Information and Communication Technology) 준비 같은 통제가 운영 프로세스에서 실행됨. *ISO/IEC 27002*는 통제 지침이며 그 자체로 인증받는 표준이 아님 |
| *NIST SP 800-53 Rev. 5* | 보안·프라이버시 통제 목록(Security and Privacy Controls for Information Systems and Organizations) | 구성 관리, 비상 계획(Contingency Planning), 사고 대응, 유지보수 통제군(Control Family)이 운영 프로세스에 적용할 보안 통제 요구를 제공. 통제군은 통제의 분류이며 운영 프로세스를 정의하지 않고, ITIL Practice나 *ISO/IEC 20000-1* 요구와 일대일로 대응하지 않음 |
| *NIST SP 800-128* | 보안 중심 구성 관리 지침(Guide for Security-Focused Configuration Management of Information Systems) | 구성 기준선, 변경 통제(Configuration Change Control), 구성 감시(Configuration Monitoring)의 절차 |
| NIST CSF(Cybersecurity Framework) 2.0 | 결과 중심 분류 | 자산 관리(Asset Management)·플랫폼 보안(Platform Security)·사고 대응·복구 결과를 운영 활동으로 달성 |
| CIS Controls | 우선순위가 붙은 실행 목록 | 기업 자산 목록(Inventory and Control of Enterprise Assets), 소프트웨어 자산 목록(Inventory and Control of Software Assets), 안전한 구성 관리(Secure Configuration of Enterprise Assets and Software)가 구성 관리의 기반과 대응(관련되지만 같은 활동은 아님). 버전 관리되는 인프라 코드로 구성을 관리하는 방식도 다룸 |
| COBIT (ISACA) | 정보·기술 거버넌스·관리 프레임워크 | 변경·구성·서비스 수준·가용성·용량·연속성 관련 관리 목표(Management Objectives)를 포함 |
| COSO 내부 통제 프레임워크(Internal Control — Integrated Framework) | 재무 보고 등 내부 통제의 일반 프레임워크 | 통제 환경(Control Environment)·위험 평가·통제 활동(Control Activities)·정보와 의사소통(Information and Communication)·모니터링 활동(Monitoring Activities)으로 내부 통제를 설명하고, 기술에 대한 일반 통제(General Controls over Technology)를 통제 활동의 일부로 다룸. IT 일반 통제(ITGC:IT General Controls)의 세부 목록이나 변경 관리 절차를 직접 정하지는 않으며, 재무 보고 관련 내부 통제를 평가할 때 COSO 원칙을 IT 환경에 적용해 변경 관리·접근 통제(Access Control)의 운영을 평가함 |
| HIPAA(Health Insurance Portability and Accountability Act) Security Rule | 미국 의료 정보 보호 규제(규제 예) | 비상 계획(백업·재해 복구(DR)·비상 운영(Emergency Mode Operation)), 보안 사고 절차(Security Incident Procedures), 감사 통제(Audit Controls) 같은 요구가 운영 프로세스로 실행됨. 세부 명세(Implementation Specifications)는 필수(Required)와 조건부(Addressable)로 나뉨 |
| CSA CCM(Cloud Controls Matrix) 4.1 | 클라우드 통제 프레임워크 | Change Control and Configuration Management, Business Continuity Management and Operational Resilience 영역 등의 통제와 사업자·고객 책임 |

- 같은 운영 증거(변경 기록, 구성 기준선 비교 결과, 복구 시험 기록)를 여러 프레임워크에 쓸 수 있지만, 매핑은 대응 관계일 뿐 충족을 보장하지 않는다 → [Control Frameworks 3.6 프레임워크 매핑과 선택](../../security-fundamentals/governance-risk-compliance/control-frameworks.md#36-프레임워크-매핑과-선택)

### 3.10 어디에 쓰이는가

| 영역 | 적용 |
|------|------|
| 5G | 클라우드에 배치한 망 기능(NF:Network Function)의 소프트웨어 갱신은 변경·릴리스 관리로 통제하고, 망 운영 영향과 통신 규제 요구를 변경 승인에 반영 → [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md) |
| AI | 모델 교체·프롬프트·도구 설정 변경도 변경·릴리스 대상으로 관리하고, 연산 자원 할당량을 용량 관리에 넣음 → [AI Security](../../ai-security/README.md) |
| Web·API | API 버전 종료와 하위 호환 변경을 릴리스 계획으로 관리하고, 점진 배포 중 오류·보안 지표를 감시 → [API Security](../../security-fundamentals/web-app-security/api-security.md) |

## 4. 보안 관점 (Security Relevance)

운영 프로세스의 보안 실패는 **변경이 통제를 우회하는 것, 구성 정보가 실제와 다른 것, 사업자 변경과 용량 제약을 늦게 아는 것**에서 생긴다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 콘솔 직접 변경을 허용하고 기록과 대조하지 않음 | 승인 없는 설정 변경이 공개 노출·권한 확대로 이어짐 | 직접 변경 제한, 설정 차이 탐지, 변경 기록 대조 |
| 변경 작성자가 자기 변경을 승인 | 악의적·실수 변경이 그대로 반영 | 파이프라인 승인 단계에서 직무 분리 |
| 긴급 변경을 사후 기록하지 않음 | 사고 중 연 권한·규칙이 남음 | 긴급 변경 사후 검토, 인프라 코드 반영 |
| 보안 영향 변경을 일반 변경과 같이 처리 | 권한·경계 변경이 보안 검토 없이 반영 | 보안 영향 분류와 정책 검사 |
| 산출물 출처를 확인하지 않고 배포 | 변조된 이미지·패키지 배포 | 서명·출처 확인 |
| 태그 없는 자원이 구성 목록에서 빠짐 | 소유자 없는 자원이 패치·감시 밖에 남음 | 태그 강제, 미태그 자원 정기 조회 |
| 사업자 기능 폐기 공지를 놓침 | 기한 후 기능 중단 또는 보안 설정 기본값 변화 | 공지 수신 책임자, 변경 요구로 등록 |
| 자동 확장 한도 없음 | 공격·오용이 비용 폭증으로 이어짐 | 확장 상한, 비용 경보 |
| 대체 지역 할당량·실제 용량 미확인 | 재해 복구 때 자원을 만들지 못하거나 늦어짐 | 복구용 할당량 사전 확보, 실제 자원 확보 가능성 시험 |
| 사업자 SLA를 고객 가용성 목표로 그대로 사용 | 의존 요소 장애로 목표 미달 | 의존 구조 기반 목표, 다중 영역 설계 |
| 장애 중 임시 우회 조치를 되돌리지 않음 | 확대된 권한·해제된 통제가 남음 | 우회 조치 기록과 사후 원상 복구 |
| 보안 사고의 사후 검토가 문제 관리로 이어지지 않음 | 같은 원인으로 재발 | 사후 검토 결과를 문제·개선 과제로 등록 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 활동 명칭의 대응

| 이 문서의 활동 | ITIL 4 Practice | ITIL 4 Practice 구분 | *ISO/IEC 20000-1*에서 |
|-------------|---------------|-------------------|-------------------|
| 변경 관리 | Change Enablement | Service management | 변경 관리 |
| 릴리스 관리 | Release Management | Service management | 릴리스 및 배포 관리(하나의 요구사항 묶음) |
| 배포 관리 | Deployment Management | Technical management | 릴리스 및 배포 관리(하나의 요구사항 묶음) |
| 구성 관리 | Service Configuration Management | Service management | 구성 관리 |
| 사고 관리 | Incident Management | Service management | 사고 관리 |
| 문제 관리 | Problem Management | Service management | 문제 관리 |
| 서비스 수준 관리 | Service Level Management | Service management | 서비스 수준 관리 |
| 가용성 관리 | Availability Management | Service management | 서비스 가용성 관리(Service Availability Management) |
| 용량 관리 | Capacity and Performance Management | Service management | 용량 관리 |
| 연속성 관리 | Service Continuity Management | Service management | 서비스 연속성 관리 |
| 정보보안 관리 | Information Security Management | General management | 정보보안 관리 |
| 지속 개선 | Continual Improvement | General management | 개선(관리 체계 전반의 요구) |

- ITIL 4는 이전 판의 프로세스 중심 설명을 Practice로 넓혔다. Practice는 프로세스를 없앤 것이 아니라 조직과 사람(Organizations and People), 정보와 기술(Information and Technology), 파트너와 공급자(Partners and Suppliers), 가치 흐름과 프로세스(Value Streams and Processes)를 함께 고려하는 역량이다. Practice는 General management·Service management·Technical management로 나뉘며, 이 표의 Practice는 전체 가운데 운영과 맞닿는 일부다. Change Enablement는 변경 유형으로 표준·일반·긴급 변경을 든다.
- *ISO/IEC 20000-1*에는 이 밖에도 서비스 요청 관리(Service Request Management), 공급자 관리, 서비스 카탈로그 관리(Service Catalogue Management), 자산 관리 같은 요구가 있다. 이 표는 이 문서의 열두 활동에 대응하는 것만 골랐다.
- *ISO/IEC 20000-1*은 ITIL Practice를 그대로 채택한 것이 아니어서 요구사항의 구조와 명칭이 ITIL과 다르다. 이 표의 대응은 개념상 대응이며, ITIL을 적용했다고 *ISO/IEC 20000-1* 요구를 충족한 것이 되지 않는다.

### 5.2 활동 간 입력과 출력

| 활동 | 주요 입력 | 주요 출력 |
|-----|---------|---------|
| 변경 | 변경 요청, 구성 정보, 문제 관리의 해결책, 사업자 공지 | 승인된 변경, 변경 기록 |
| 릴리스·배포 | 승인된 변경, 검증된 산출물 | 배포 기록, 갱신된 구성 정보 |
| 구성 | 배포 기록, 사업자 자원 목록, 인프라 코드 | 구성 항목과 관계, 기준선 차이 |
| 사고 | 경보, 사용자 신고, 사업자 장애 공지 | 복구, 사고 기록 |
| 문제 | 사고 기록, 사후 검토, 사업자 사후 분석 | 근본 원인, 알려진 오류, 변경 요청 |
| 서비스 수준 | 고객 요구, 측정 결과 | 목표, 보고, 개선 요구 |
| 가용성·용량 | 서비스 수준 목표, 감시 지표, 할당량 | 설계 요구, 용량 계획, 변경 요청 |
| 연속성 | 업무 영향 분석, 복구 전략 | 복구 절차, 시험 기록 |
| 정보보안 | 보안 정책, 위험 평가 | 각 활동의 보안 확인 단계, 통제 |
| 지속 개선 | 모든 활동의 측정·검토 결과 | 개선 과제, 효과 측정 |

### 5.3 점검 증거

| 점검 | 확인할 증거 | 부족한 신호 |
|------|------------|------------|
| 변경 통제 | 변경 기록과 실제 변경(관리 작업 기록·설정 차이)의 대조 결과, 승인자 ≠ 작성자 | 파이프라인 밖 변경이 기록 없이 존재 |
| 긴급 변경 | 긴급 변경의 사후 검토 기록, 인프라 코드 반영 | 사고 후 남은 임시 설정 |
| 보안 영향 변경 | 보안 검토 대상 분류 기준, 정책 검사 결과 | 권한·경계 변경이 일반 변경으로 처리 |
| 배포 | 산출물 서명·출처 확인 기록, 환경별 배포 권한 | 운영 배포 권한이 넓음 |
| 구성 정보 | 구성 목록과 사업자 자원 목록의 대조, 미태그 자원 수 추세 | 목록 밖 자원 다수 |
| 기준선 | 안전한 구성 기준선과 차이 보고, 조치 기록 | 기준선 없음 |
| 사고·문제 | 사고와 문제의 연결, 알려진 오류 기록, 보안 사고 사후 검토의 문제 등록 | 같은 원인의 사고 반복 |
| 서비스 수준·가용성 | 측정 지점과 결과, 의존 구조, 다중 영역 시험 | 사업자 SLA 값만 인용 |
| 용량 | 할당량 현황, 확장 상한, 비용 경보, 대체 지역 할당량과 실제 자원 확보 시험 | 할당량 미확인, 할당량을 용량 보장으로 간주 |
| 연속성 | 복구 시험 기록(계정·지역 장애 시나리오 포함) | 시험 없음 |
| 사업자 공지 | 공지 수신 경로, 처리 책임자, 공지에서 변경 요구로 이어진 기록 | 공지 처리 기록 없음 |
| 지속 개선 | 개선 등록부, 소유자·기한·효과 측정 | 개선 과제가 끝나지 않음 |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *ISO/IEC 20000-1* | 서비스 관리 체계 요구사항. 활동의 범위와 관리 체계 구조 |
| ITIL 4 | 서비스 관리 실무 지침. Practice 명칭과 변경 유형 |
| *ISO/IEC 27001*, *ISO/IEC 27002* | 운영 관련 정보보안 통제 |
| *NIST SP 800-53 Rev. 5*, *NIST SP 800-128* | 구성 관리·비상 계획·사고 대응 통제, 보안 중심 구성 관리 절차 |
| NIST CSF 2.0, CIS Controls, COBIT, COSO 내부 통제 프레임워크 | 운영 통제와 거버넌스·내부 통제의 연결 |
| HIPAA Security Rule | 규제가 운영 프로세스에 요구를 만드는 예 |
| CSA CCM 4.1 | 클라우드 변경·구성, 업무 연속성 통제와 책임 |

## 관련 문서

- 이전: [Cloud Forensics](cloud-forensics.md)
- 보안 사고 대응: [Cloud Incident Response](cloud-incident-response.md)
- 인프라 코드와 설정 차이: [Cloud Application Development](../cloud-native/cloud-application-development.md)
- 통제 프레임워크: [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md)
- 업무 연속성: [Business Continuity](../../security-fundamentals/business-continuity/README.md)
- 로드맵: [Cloud Security Operations](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *ISO/IEC 20000-1*, ITIL 4 | 서비스 관리 활동과 명칭 |
| *ISO/IEC 27001*, *ISO/IEC 27002*, *NIST SP 800-53 Rev. 5*, *NIST SP 800-128*, NIST CSF 2.0, CIS Controls, COBIT, COSO, HIPAA Security Rule | 운영 통제 프레임워크와의 관계 |
| CSA CCM 4.1 | 클라우드 운영 통제와 책임 |
| 여러 사업자의 운영·SLA·공지 공식 문서 | 클라우드 운영의 공통 구조 |

- 달라지는 것 표, 활동 흐름 그림, 활동별 클라우드 적용과 보안 접점 표, 사업자 공지 연결 표, 프레임워크 관계 표, 활동 명칭 대응, 입력·출력 표, 점검 증거는 위 자료와 여러 사업자에 공통으로 나타나는 구조를 바탕으로 이 지식베이스가 재구성한 해설이다. *ISO/IEC 20000-1*과 ITIL은 유료 자료이므로 명칭과 역할만 인용한다.
