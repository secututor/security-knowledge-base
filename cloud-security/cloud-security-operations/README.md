# Cloud Security Operations (클라우드 보안 운영)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, NIST IR=NIST 내부·기관 간 보고서, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, MITRE=미국 비영리 연구기관, CIS=Center for Internet Security

클라우드 환경에서 **무엇을 기록하고 어떻게 모으며, 그 기록에서 공격을 어떻게 알아차리고, 사고가 나면 클라우드의 수단으로 어떻게 막고 되살리며, 증거는 어떻게 남기고, 일상 운영 프로세스는 어떻게 돌리는가**를 다루는 하위 영역이다.
클라우드에서는 침해가 서버 안에서뿐 아니라 **관리 API(Application Programming Interface) 호출, 신원(Identity)·권한 변경, 데이터 접근**으로도 나타난다. 그래서 운영의 중심이 호스트 감시에서 관리 평면(Management Plane)과 신원의 기록으로 옮겨 가고, 대응 수단도 서버 차단에서 자격 증명(Credential) 폐기·세션 무효화·정책 변경 같은 API 작업으로 바뀌고, 증거 보존(Evidence Preservation)도 스냅숏 같은 API 작업이 된다. 동시에 사업자가 운영하는 물리·내부 운영 계층에는 고객이 직접 닿을 수 없다는 제약이 생긴다.
중심 질문은 **어떤 기록이 생성되고 기본으로 저장되며 그중 무엇을 고객이 켜고 밖으로 보내 오래 보관해야 하는가, 클라우드 고유의 공격을 어떤 신호로 알아차리는가, 사고 때 쓸 권한과 도구는 미리 준비되어 있는가, 사업자와 누가 무엇을 언제 주고받는가**다.

> 보안 운영의 공통 개념(SOC:Security Operations Center, 로깅, SIEM(Security Information and Event Management), 탐지, 사고 대응(Incident Response), 위협 인텔리전스(Threat Intelligence))은 [Security Operations](../../security-fundamentals/security-operations/README.md)에 있다. 이 하위 영역은 그 개념이 **클라우드에서 어떻게 달라지고, 사업자와 고객이 무엇을 나눠 맡는가**를 다룬다.

---

## 1. 클라우드 보안 운영 지도

### 1.1 보고 → 알아차리고 → 대응하고 → 증거를 남기고 → 운영한다

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 보기 (Visibility) | 무엇이 기록되고, 누가 켜고 보관하는가? | 기록의 생성·기본 저장·외부 전달·장기 보존 구분, 로그 원천(관리 작업·데이터 접근·자원·네트워크 흐름·워크로드·신원 공급자(IdP:Identity Provider)·SaaS(Software as a Service)), 이벤트 속성(신원·주소·지리 위치(Geolocation)·시간), 계정 간 중앙 수집, 보존·무결성(Integrity)·접근 통제(Access Control), 데이터 이벤트의 추적성, 성능·용량 감시 | [01](cloud-logging-monitoring.md) |
| 알아차리기 (Detection) | 클라우드 고유의 공격을 어떤 신호로 찾는가? | 사업자 제공 탐지 기능과 자체 탐지 규칙(Detection Rule), 신원·관리 평면 중심 탐지, 클라우드 관련 ATT&CK 플랫폼 기반 커버리지, 보안 통제(Security Control)의 상태 감시, 기계 학습 기반 이상 탐지(Anomaly Detection)의 쓰임과 한계, SIEM 연동, 위협 인텔리전스 활용 | [02](cloud-threat-detection.md) |
| 대응하기 (Response) | 클라우드의 수단으로 막고 되살릴 수 있는가? | 사고 대응 준비(대응용 권한·계정·도구의 사전 배치), 격리 수단(자격 증명 폐기·세션 무효화·정책 차단·네트워크 격리·계정 수준 제한)과 증거 보존의 병행, 대응 자동화(SOAR:Security Orchestration, Automation and Response), 근절과 재배포 복구, 사업자 협조, 관련자 소통 | [03](cloud-incident-response.md) |
| 증거 남기기 (Forensics) | 사업자 계층에 닿지 못할 때 무엇을 증거로 남기는가? | 포렌식 준비도(Forensic Readiness), 클라우드 포렌식의 제약(접근 범위·휘발성(Volatility)·멀티 테넌시(Multi-tenancy)·관할·분산된 증거·시간 정보), 수집 방법(스냅숏·메모리·로그·관리 기록)과 증거 유형별 한계, 증거 관리와 관리 연속성(Chain of Custody)·부인방지(Non-repudiation), 포렌식 국제 표준의 역할, 계약상 포렌식 요구 | [04](cloud-forensics.md) |
| 운영하기 (Service Management) | 일상 운영 프로세스가 보안을 받치는가? | 서비스 관리 프로세스(변경·구성·릴리스·배포·사고·문제·서비스 수준(Service Level)·가용성(Availability)·용량·연속성·정보보안·지속 개선(Continual Improvement))의 클라우드 적용, 운영 통제 프레임워크(Control Framework)와의 연결 | [05](cloud-service-management.md) |

- 이 표의 다섯 단계는 이 지식베이스가 문서 배치를 위해 나눈 운영 관점이며, NIST의 공식 기능이나 순차적인 사고 대응 단계가 아니다. *NIST SP 800-61 Rev. 3*은 사고 대응을 Detect·Respond·Recover에 한정하지 않고 NIST CSF(Cybersecurity Framework) 2.0의 여섯 기능(Govern·Identify·Protect·Detect·Respond·Recover) 전반에 통합하도록 설명한다. 위 단계는 대략 보기·알아차리기가 Detect에, 대응하기가 Respond·Recover에, 운영하기가 Govern·Identify·Protect의 준비 활동에 이어진다.
- 증거 남기기는 특정 단계에 묶이지 않는 횡단 활동이다. 사고 전의 포렌식 준비도(기록·보존 정책·수집 권한과 도구)부터 탐지·분석·대응·복구·사후 검토(Post-Incident Review)까지 이어서 관리한다. 사후 검토와 개선은 03과 05에서 다룬다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    P["사업자가 생성하는 기록<br>관리 작업·데이터 접근"] --- C(["활성화·전달·보존<br>01"]) --> S["중앙 저장·SIEM<br>01"]
    W["고객이 만드는 기록<br>워크로드·애플리케이션"] --> S
    S --> D["탐지<br>02"]
    D --> R["대응<br>03"]
    R --> F["증거 수집<br>04"]
    R --- L(["사후 검토"]) --> M["운영 프로세스<br>05"]
    M --> P
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class C,L aux
```

텍스트 설명: 사업자는 관리 작업 기록을 생성하고 서비스에 따라 일정 기간 기본 저장소에 보관한다. 데이터 접근 기록은 서비스와 데이터 유형에 따라 별도로 켜야 하는 경우가 있고, 고객 저장소·SIEM으로의 전달과 장기 보존은 서비스별 기본 정책과 고객 설정에 따라 달라진다(01). 고객이 운영하는 워크로드·애플리케이션의 기록과 함께 중앙 저장소·SIEM에 모은다(01). 그 위에서 클라우드 고유의 신호로 공격을 찾고(02), 사고가 확인되면 자격 증명 폐기·정책 차단·자원 격리 같은 클라우드 수단으로 대응하면서(03) 증거를 함께 보존·수집한다(04). 사후 검토의 결과는 변경·구성·용량 같은 운영 프로세스로 돌아가 다음 기록 설정과 통제를 고친다(05). 이 그림은 설명용 모델이며, 실제 기록 종류와 기본 설정은 사업자와 서비스마다 다르다.

### 1.2 클라우드에서 달라지는 것

| 일반 보안 운영 | 클라우드에서 | 운영에 미치는 영향 |
|--------------|------------|------------------|
| 서버·네트워크 장비가 로그를 남김 | 사업자가 관리 평면의 주요 관리 작업 기록을 제공하고, 데이터 접근 기록은 서비스·데이터 유형에 따라 기본 활성화 여부가 다름 | 생성, 기본 저장, 외부 전달, 장기 보존은 서로 다른 단계. 생성되어도 전달되지 않거나 보존 기간(Retention Period)이 조사 요구보다 짧을 수 있고, 기록이 있어도 경보로 이어지지 않을 수 있음(01) |
| 침입은 호스트·네트워크에서 시작 | 침해가 호스트·네트워크뿐 아니라 정상 관리 API 호출, 신원·권한 변경, 데이터 접근으로도 나타남 | 탐지의 중심이 신원·관리 평면 기록으로 옮겨 감. 호출 성공만으로 악의성을 판별하기 어려워 맥락·기준선(Baseline) 비교가 필요(02) |
| 격리는 네트워크 차단·장비 분리 | 격리는 자격 증명 폐기, 세션 무효화, 정책으로 거부, 보안 그룹(Security Group) 변경 같은 API 작업. 스냅숏은 격리가 아니라 증거 보존 수단 | 대응 권한과 도구를 사고 전에 준비해야 하고, 대응 계정 자체도 보호 대상. 격리를 서두르면 휘발성 증거가 사라지고 보존을 우선하면 공격이 계속될 수 있어 둘을 병행하는 절차가 필요(03, 04) |
| 장비를 압수해 디스크 이미지 확보 | 사업자가 관리하는 물리 인프라와 내부 운영 계층에는 고객이 직접 접근할 수 없는 것이 일반적이고, 실행 자원은 짧게 사라지며, 증거가 여러 서비스의 기록에 흩어짐 | 고객이 접근할 수 있는 감사 로그·서비스 로그·스냅숏 중심으로 수집하고, 사업자 계층의 자료가 필요할 때만 사업자 지원 절차와 계약·법률상 근거를 확인. 디스크 스냅숏에는 메모리 상태가 없음(04) |
| 고정된 용량, 수작업 변경 | 자동 확장(Auto Scaling), 인프라 코드(IaC:Infrastructure as Code), 잦은 배포 | 변경·구성·용량 관리(Capacity Management)가 자동화 파이프라인과 사업자 할당량(Quota)을 함께 다뤄야 함(05) |
| 한 조직 안의 사고 | 사업자, 다른 고객, 연동 SaaS, 위탁 운영자가 얽힘 | 누가 누구에게 언제 알리는지를 계약과 절차로 미리 정함(03) |

### 1.3 운영의 책임 분담

| 영역 | 사업자 (일반적) | 고객 |
|------|---------------|------|
| 기록 생성 | 플랫폼 감사 기록(Audit Log, 관리 작업)과 서비스 로그 생성, 데이터 접근·자원 기록 기능 제공 | 선택 기록의 활성화, 애플리케이션·업무 이벤트 기록 |
| 기록 보존 | 기본 저장 기능과 기본 보존 기간(Retention Period, 서비스별), 전달 기능 | 외부 저장소로 전달, 장기 보존 기간 결정, 변경 방지 설정, 기록 저장소 접근 통제·무결성 |
| 탐지 | 위협 탐지(Threat Detection)·보안 상태 분석 기능 제공(제공 범위와 기본 활성화 여부는 서비스·계정·요금제별), 일부 관리형 서비스(Managed Service)에서 추가 분석·대응 지원 | 필요한 기능의 활성화와 범위 설정, 경보 전달·분류·우선순위, 조사·대응, 자체 탐지 규칙 |
| 사업자 계층 사고 | 자기 인프라·플랫폼의 사고 대응, 계약·약관에 따른 통지 | 통지 수신 경로 유지, 영향 평가 |
| 고객 계층 사고 | 기능·자료 제공, 지원 창구 | 사고 대응 전체(준비·격리·근절·복구·보고) |
| 포렌식 | 고객에게 제공하는 플랫폼 로그·진단 자료, 사업자 계층 자료는 지원 절차·계약·법적 절차에 따라 제공(범위 제한) | 고객이 접근할 수 있는 증거의 수집·보존·분석·인계, 사업자 협조 요청 근거 확보 |
| 운영 프로세스 | 플랫폼 운영, 자기 서비스의 변경·용량·가용성 관리와 서비스 수준 | 자기 계정·워크로드의 운영 프로세스, 사고 대응 계획·절차·훈련·개선, 사업자 공지 반영 |

- 대부분의 항목은 한쪽만 맡는 것이 아니라 양쪽이 함께 맡는 공동 책임(Shared Responsibility)이다. 예를 들어 탐지 기능을 활성화하는 것과 경보를 처리할 대응 체계를 갖추는 것은 별개다.
- 이 표는 여러 사업자에 공통으로 나타나는 경향을 이 지식베이스가 정리한 것이다. 실제 경계는 서비스 문서와 계약으로 확인한다 → [Shared Responsibility Model](../fundamentals/shared-responsibility-model.md)

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 보안 운영 기초 | [Security Operations Fundamentals](../../security-fundamentals/security-operations/security-operations-fundamentals.md) | SOC가 받는 클라우드 원천, 사업자 탐지 기능과의 역할 분담 |
| 로깅 | [Security Logging](../../security-fundamentals/security-operations/security-logging.md) | 클라우드 로그 원천과 활성화·전달·보존, 계정 간 중앙 수집, 이벤트 속성 |
| 수집·분석 | [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md) | 클라우드 기록의 수집 경로, 지연·누락, 비용과 용량 |
| 탐지 | [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md) | 신원·관리 평면 탐지 신호, 클라우드 관련 ATT&CK 플랫폼 커버리지 |
| 사고 대응·포렌식 | [Incident Response](../../security-fundamentals/security-operations/incident-response.md) | 클라우드 격리 수단, 사업자 협조, 클라우드 포렌식의 제약과 수집 방법 |
| 위협 인텔리전스 | [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md) | 클라우드 공격 기법·지표의 활용 |
| 취약점 관리(Vulnerability Management) | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) | 이 하위 영역에서 다시 다루지 않음(4. 범위 경계) |
| 업무 연속성 | [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud) | 연속성 관리를 서비스 관리 프로세스의 하나로 연결 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 Cloud 하위 영역의 탐지 원천

이 하위 영역의 탐지와 대응은 앞선 문서들이 정리한 계층별 신호를 모아 쓴다.

| 계층 | 신호와 대응 수단이 정리된 곳 |
|------|----------------------------|
| 관리 평면 | [Management Plane Security 5.1 감시할 관리 이벤트](../fundamentals/management-plane-security.md#51-감시할-관리-이벤트) |
| 클라우드 위협 전반 | [Cloud Threats & Risks 5.2 탐지](../fundamentals/cloud-threats-risks.md#52-탐지) |
| 신원·권한 | [Cloud IAM Attacks](../iam/cloud-iam-attacks.md), [Cloud Privileged Access](../iam/cloud-privileged-access.md) |
| 컨테이너 | [Container Security 3.7 컨테이너 단위 런타임 감시](../cloud-native/container-security.md#37-컨테이너-단위-런타임-감시) |
| Kubernetes | [Kubernetes Security 3.8 감사 로그와 클러스터 단위 탐지](../cloud-native/kubernetes-security.md#38-감사-로그와-클러스터-단위-탐지) |
| 함수 | [Serverless Security 3.8 관측성과 탐지](../cloud-native/serverless-security.md#38-관측성과-탐지) |
| 서비스 간 통신 | [Microservices & Service Mesh 3.6 내부 흐름의 관찰](../cloud-native/microservices-service-mesh.md#36-내부-흐름의-관찰) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Logging & Monitoring](cloud-logging-monitoring.md) | 클라우드 로그 원천(관리 작업·데이터 접근·자원·네트워크 흐름·워크로드·신원 공급자·SaaS), 기록의 생성·기본 저장·외부 전달·장기 보존 구분과 수집·저장·분석·대응으로 이어지는 흐름, 이벤트 출처 정의와 필요한 이벤트 속성(신원·주소·지리 위치·시간·요청 문맥), 계정·지역 간 중앙 수집, 기록 저장소의 접근 통제·무결성·변경 방지, 데이터 이벤트의 추적성과 책임추적성(Accountability), 수집·상관분석(Correlation Analysis)·패킷 수집(Packet Capture) 같은 감사 수단, 성능·용량 감시(네트워크·연산·저장·응답 시간), 기록 비용과 용량 | 핵심 |
| 02 | [Cloud Threat Detection](cloud-threat-detection.md) | 사업자 제공 탐지 기능과 자체 탐지 규칙의 역할 분담(기능 활성화·범위 설정, 경보 분류(Alert Triage), 조사·대응의 구분), 신원·관리 평면 중심 탐지 신호, 클라우드 관련 ATT&CK 플랫폼 기반 탐지 커버리지, 보안 통제(방화벽(Firewall)·침입 탐지·침입 방지·보안 그룹·유인 시스템(Honeypot))의 상태와 경보 감시, 기계 학습·AI 기반 이상 탐지의 쓰임과 한계, SIEM·위협 인텔리전스 연동, SOC가 받는 클라우드 원천 | 핵심 |
| 03 | [Cloud Incident Response](cloud-incident-response.md) | 클라우드 사고 대응 준비(대응 권한·계정·도구·기록 사전 배치, 시험), 클라우드 격리 수단과 부작용, 격리와 증거 보존의 병행, 대응 자동화(SOAR)의 범위와 승인 조건, 근절과 재배포 복구, 사업자 지원 요청과 통지, 관련자 소통(사업자·고객·파트너·규제기관·기타 이해관계자) | 핵심 |
| 04 | [Cloud Forensics](cloud-forensics.md) | 포렌식 준비도, 클라우드 포렌식의 제약(물리 접근 불가, 짧게 사는 자원, 멀티 테넌시, 데이터 위치와 관할, 여러 서비스에 흩어진 증거, 시간대·전달 지연·식별자 차이로 인한 순서 재구성), 사업자 내부 계층 자료와 고객이 조회할 수 있는 플랫폼 자료의 구분, 서비스 모델별 수집 가능 범위, 수집 방법(디스크 스냅숏·메모리·로그·관리 기록·사업자 제공 자료)과 증거 유형별 한계, 증거 관리·관리 연속성·부인방지, 증거의 무결성 확인, 포렌식 국제 표준(식별·수집·획득·보존, 조사 방법의 적합성 보증, 분석·해석, 조사 원칙과 절차)의 역할, 계약에 넣을 포렌식 요구 | 확장 |
| 05 | [Cloud Service Management](cloud-service-management.md) | 운영 프로세스·실무 영역(변경·구성·릴리스·배포·사고·문제·서비스 수준·가용성·용량·연속성·정보보안·지속 개선)의 클라우드 적용과 보안 접점, 사업자 공지·변경과 고객 프로세스의 연결, 운영 통제 프레임워크(NIST·ISO·CIS Controls 등)와의 관계 | 확장 |

- **핵심 과정(01~03)**: 기록을 켜고 모으는 일(01)을 먼저 하고, 그 기록에서 클라우드 고유의 공격을 찾고(02), 클라우드 수단으로 대응한다(03).
- 05의 운영 프로세스 목록은 이 지식베이스가 고른 대표 예이며 공식 표준 목록이 아니다. ITIL 4는 이를 프로세스가 아니라 Practice로 부르며 대부분 개념적으로 대응하고(변경 관리(Change Management)는 Change Enablement, 용량 관리는 용량·성능 관리에 해당), *ISO/IEC 20000-1*의 서비스 관리 체계 요구사항(Service management system requirements)과 연계해 적용할 수 있다.
- **확장 과정(04~05)**: 사고를 법적·계약적으로 다뤄야 하는 조직은 04, 운영 프로세스를 정비하는 조직은 05를 읽는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 로깅 일반과 클라우드 로깅 | [Security Logging](../../security-fundamentals/security-operations/security-logging.md)은 무엇을 기록하고 어떤 필드를 남기는지의 공통 원칙, 01은 클라우드 로그 원천과 활성화·전달·보존 |
| 계층별 탐지 신호 | 1.5의 각 문서는 그 계층의 신호, 02는 신호를 모아 탐지 규칙·커버리지·경보 처리로 운영하는 방법 |
| 사고 대응 일반과 클라우드 대응 | [Incident Response](../../security-fundamentals/security-operations/incident-response.md)는 *NIST SP 800-61 Rev. 3* 기반의 공통 흐름, 03은 클라우드 격리 수단·사업자 협조·소통 |
| 포렌식 | [Incident Response](../../security-fundamentals/security-operations/incident-response.md)는 증거 보존의 일반 원칙, 04는 클라우드에서 수집할 수 있는 범위와 방법·사업자 협조·표준 |
| 법적 보존(Legal Hold)과 전자 증거 개시 | 04는 사고 조사의 증거, [Cloud Posture & Compliance](../posture-compliance/README.md)는 전자 증거 개시(eDiscovery)·관할·법적 의무 |
| 변경·구성 관리(Configuration Management) | [Cloud Application Development](../cloud-native/cloud-application-development.md)는 인프라 코드와 설정 차이(Drift), 05는 변경·구성 관리를 서비스 관리 프로세스로 운영하는 관점 |
| 연속성 관리 | [Business Continuity](../../security-fundamentals/business-continuity/README.md)는 업무 영향 분석(BIA:Business Impact Analysis)·복구 전략(Recovery Strategy)·계획, 05는 연속성 관리를 운영 프로세스의 하나로 연결 |
| 취약점 평가(Vulnerability Assessment)·침투 시험(Penetration Testing) | 운영 측 취약점 관리는 [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), 클라우드 워크로드의 지속 점검은 [Cloud Posture & Compliance](../posture-compliance/README.md), 침투 시험은 [Cloud Security Assessment](../assessment/README.md) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>로깅·감시"] --> B["02<br>탐지"]
    B --> C["03<br>사고 대응"]
    A --> D["04<br>포렌식"]
    C --> D
    C --> E["05<br>서비스 관리"]
    A --> E
```

텍스트 설명: 01이 켜고 모은 기록이 02 탐지의 입력이고, 02의 경보가 03 사고 대응으로 이어진다. 04 포렌식은 01이 보존한 기록과 03 대응 중의 보존 조치에 의존한다. 05 서비스 관리는 03의 사고·문제 관리(Problem Management)와 01의 성능·용량 감시를 운영 프로세스로 묶는다.

### 권장 학습 우선순위

1. **무엇이 기록되고 누가 보관하는가** — 로그 원천, 활성화·전달·보존 (01)
2. **클라우드 고유의 공격을 어떻게 알아차리는가** — 신원·관리 평면 신호, 커버리지 (02)
3. **클라우드 수단으로 어떻게 대응하는가** — 준비, 격리, 사업자 협조, 소통 (03)
4. **필요에 따라** — 증거와 법적 대응이 중요하면 04, 운영 프로세스 정비는 05

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 사고 대응 | 지침 | *NIST SP 800-61 Rev. 3* — NIST CSF 2.0에 맞춘 사고 대응 권고와 고려 사항(Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile) | [03](cloud-incident-response.md) |
| 보안 프레임워크 | 지침 | NIST CSF 2.0 — Govern·Identify·Protect·Detect·Respond·Recover 기능 | [01](cloud-logging-monitoring.md)~[03](cloud-incident-response.md) |
| 로그 관리 | 지침 | *NIST SP 800-92* — 컴퓨터 보안 로그 관리의 기본 원칙과 실무 지침(정식판). 개정판 *NIST SP 800-92 Rev. 1* — 조직 차원의 사이버보안 로그 관리 계획 수립 지침(초안(Draft)) | [01](cloud-logging-monitoring.md) |
| 지속적 모니터링(Continuous Monitoring) | 지침 | *NIST SP 800-137* — 정보보호 지속적 모니터링 전략과 프로그램(Information Security Continuous Monitoring (ISCM) for Federal Information Systems and Organizations) | [01](cloud-logging-monitoring.md), [02](cloud-threat-detection.md) |
| 포렌식과 사고 대응 연계 | 지침 | *NIST SP 800-86* — 포렌식 기법을 사고 대응에 통합하는 지침(Guide to Integrating Forensic Techniques into Incident Response) | [04](cloud-forensics.md) |
| 클라우드 포렌식 과제 | 기관 보고서 | *NIST IR 8006* — 클라우드 컴퓨팅 포렌식의 과제 정리(NIST Cloud Computing Forensic Science Challenges) | [04](cloud-forensics.md) |
| 클라우드 포렌식 준비 | 지침 | *NIST SP 800-201* — 클라우드 컴퓨팅 포렌식 참조 아키텍처(NIST Cloud Computing Forensic Reference Architecture). 클라우드 시스템의 포렌식 준비 정도를 분석하는 방법 | [04](cloud-forensics.md) |
| 디지털 증거 | 국제표준 | *ISO/IEC 27037* — 디지털 증거의 식별·수집·획득·보존 지침(Guidelines for identification, collection, acquisition and preservation of digital evidence), *ISO/IEC 27041* — 사고 조사 방법의 적합성·충분성 보증 지침(Guidance on assuring suitability and adequacy of incident investigative method), *ISO/IEC 27042* — 디지털 증거의 분석·해석 지침(Guidelines for the analysis and interpretation of digital evidence), *ISO/IEC 27043* — 사고 조사 원칙과 절차(Incident investigation principles and processes) | [04](cloud-forensics.md) |
| 사고 관리 | 국제표준 | *ISO/IEC 27035* 계열 — 정보보안 사고 관리(Information Security Incident Management)의 원칙과 프로세스, 사고 대응 계획·준비, 사고 대응 운영 | [03](cloud-incident-response.md) |
| 서비스 관리 | 국제표준·업계 자료 | *ISO/IEC 20000-1* — 서비스 관리 체계 요구사항, ITIL(Information Technology Infrastructure Library) — 서비스 관리 실무 프레임워크와 Practice 체계(인증 가능한 관리 체계 요구사항 표준과는 성격이 다름) | [05](cloud-service-management.md) |
| 통제 기준 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1 — 세 영역(Logging and Monitoring / Security Incident Management, E-Discovery, and Cloud Forensics / Change Control and Configuration Management)의 통제와 책임 안내 | [01](cloud-logging-monitoring.md)~[05](cloud-service-management.md) |
| 클라우드 보안 지침 | 업계 자료 | CSA Security Guidance — 사고 대응과 복원력(Incident Response & Resilience) 영역(준비, 탐지·분석, 격리·근절·복구, 사후 분석, 사업자와 고객의 협력) | [03](cloud-incident-response.md), [04](cloud-forensics.md) |
| 공격 지식 | 업계 지식베이스 | MITRE ATT&CK Enterprise — 클라우드 관련 플랫폼(Office Suite·Identity Provider·SaaS·IaaS:Infrastructure as a Service)과 Containers 플랫폼의 기법 | [02](cloud-threat-detection.md), [03](cloud-incident-response.md) |

- 성격 열의 구분: **지침**은 정부 기관의 권고, **기관 보고서**는 정부 기관의 조사·정리 자료, **국제표준**은 ISO/IEC 표준, **업계 지침**·**업계 자료**·**업계 지식베이스**는 업계 단체의 자료다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- ISO/IEC 표준은 유료 문서이므로 명칭·역할만 인용하고 원문을 옮기지 않는다.
- 로그 종류, 기본 보존 기간, 탐지 기능, 포렌식 지원 범위는 사업자와 서비스마다 다르다. 문서는 여러 사업자에 공통으로 나타나는 구조를 바탕으로 쓰고, 일반화한 문장은 조건을 붙인다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)와 [Security Operations 3. 기준 표준](../../security-fundamentals/security-operations/README.md#3-기준-표준)에 있다.

---

## 4. 범위 경계

- **SOC·로깅·SIEM·탐지·사고 대응·위협 인텔리전스의 공통 개념** → [Security Operations](../../security-fundamentals/security-operations/README.md)
- **계층별 공격 원리와 그 계층의 탐지 신호** → 1.5의 각 문서
- **운영 측 취약점·패치 관리** → [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md)
- **클라우드 워크로드의 지속 점검과 설정 기준선** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **침투 시험과 위험 평가(Risk Assessment)** → [Cloud Security Assessment](../assessment/README.md)
- **전자 증거 개시·관할·법적 의무** → [Cloud Posture & Compliance](../posture-compliance/README.md)
- **업무 영향 분석·복구 전략·연속성 계획** → [Business Continuity](../../security-fundamentals/business-continuity/README.md)
- **흐름 기록(Flow Log) 외의 네트워크 통제(보안 그룹·방화벽·트래픽 미러링(Traffic Mirroring) 배치)** → [Cloud Network Security](../network-security/README.md)
- **백업·보존 정책과 객체 잠금(Object Lock)** → [Data Protection](../data-protection/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 클라우드 보안 운영 주제 |
|------|-------------------------------|
| 5G | 5G 코어 망 기능(NF:Network Function)을 클라우드에 배치하면 플랫폼 기록과 탐지는 이 하위 영역의 방식을 따르고, 시그널링 이상 탐지 같은 5G 고유의 감시는 5G 문서에서 다룬다 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | AI 서비스의 호출·도구 사용 기록과 오남용 탐지, 기계 학습 기반 탐지 도구의 한계 → [AI Security](../../ai-security/README.md) |
| 업무 연속성 | 사업자 장애와 고객 사고의 구분, 지역 장애 시 복구 → [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud) |
