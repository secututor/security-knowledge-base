# Domain 7. Security Operations

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CISSP=Certified Information Systems Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물

ISC2 CISSP 시험 Domain 7의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 13%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **운영 중인 시스템을 어떻게 지켜보고, 사고와 중단이 일어나면 어떻게 대응·복구하며, 그 일을 받치는 운영 통제를 어떻게 유지하는가**를 다룬다. 다른 도메인에서 설계하고 고른 통제가 실제 운영에서 계속 동작하는지를 확인하는 도메인이다.
지식베이스에서는 [Security Operations](../../security-fundamentals/security-operations/README.md)가 로깅·탐지·사고 대응(Incident Response)·패치 관리(Patch Management)를, [Business Continuity](../../security-fundamentals/business-continuity/README.md)가 복구 전략(Recovery Strategy)·재해 복구(DR:Disaster Recovery)·시험을, [Physical Security](../../security-fundamentals/physical-security/README.md)가 시설과 인원 안전을 다룬다. 조사와 증거는 [Legal, Regulatory & Investigations](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md), 운영의 기초 원칙은 [Access Control](../../security-fundamentals/access-control/README.md)과 [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md), 탐지·예방 장비는 [Network Security](../../security-fundamentals/network-security/README.md), 매체와 데이터 보호는 [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)가 이어서 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    A["7.4 기초 원칙<br>최소 권한·직무 분리"] --> B["7.3·7.8·7.9<br>구성·패치·변경"]
    A --> C["7.5 자원 보호<br>매체·데이터 상태"]
    B --> D["7.7 탐지·예방 수단<br>방화벽·IPS·단말"]
    D --> E["7.2 로깅·모니터링<br>SIEM·위협 인텔리전스"]
    L["7.14·7.15 물리·인원<br>시설·안전"] --> E
    E --> F["7.6 사고 관리<br>탐지에서 교훈까지"]
    F --> G["7.1 조사<br>증거·포렌식"]
    F --> I["7.11 재해 복구<br>발동·복원"]
    K["7.13 업무 연속성<br>계획·연습"] --> H["7.10 복구 전략<br>백업·대체 사이트"]
    H --> I
    I --> J["7.12 DR 시험<br>문서 검토~전면 중단"]
    J --> K
```

7.4의 최소 권한(Least Privilege)과 직무 분리(SoD:Segregation of Duties)는 운영 전체에 깔리는 원칙이며, 이 원칙 위에서 7.3·7.8·7.9가 시스템을 승인된 구성으로 유지하고 패치와 변경을 통제하고, 7.5가 매체와 데이터를 보호한다. 7.7의 탐지·예방 장비도 이 구성·패치·변경 통제 아래에서 운영되며, 이 장비와 7.14·7.15의 물리·인원 통제가 남기는 기록과 경보는 7.2의 로깅·모니터링으로 모이고, 사고로 판단되면 7.6의 사고 관리가 시작된다. 사고는 7.1의 조사로 이어지거나, 중단이 길어지면 7.11의 재해 복구 발동으로 이어진다. 재해 복구는 7.13의 업무 연속성 계획과 7.10의 복구 전략에서 정한 수단을 쓰고, 7.12의 시험 결과가 다시 계획을 고친다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 7.1 Understand and comply with investigations

사고나 위반을 조사할 때 증거를 법적으로 쓸 수 있게 다루고, 조사 과정과 결과를 기록·보고하는 목표다. 내부 조사로 시작한 일이 형사 수사나 민사 소송으로 바뀔 수 있으므로, 처음부터 증거 능력(Admissibility)을 잃지 않게 수집·보관한다. 조사 유형(Investigation Types)별 차이는 [Domain 1](domain-1-security-and-risk-management.md) 1.5에서 다루고, 이 목표는 운영 현장에서 증거를 다루는 방법에 초점을 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.1.1 Evidence collection and handling | 디지털 포렌식(Digital Forensics)의 증거는 메모리·네트워크 연결·실행 중 프로세스처럼 빨리 사라지는 것부터 수집하는 휘발성 순서(Order of Volatility)를 따르고, 원본 대신 사본으로 작업하며 원본과 사본의 해시를 기록한다. 누가 언제 무엇을 수집해 누구에게 넘겼는지 관리 연속성(Chain of Custody)을 끊김 없이 남기고, 수집 범위와 법적 근거는 법무와 확인한다 | [Incident Response 3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존), [5.3 관리 연속성 기록 항목](../../security-fundamentals/security-operations/incident-response.md#53-관리-연속성-기록-항목), [Legal, Regulatory & Investigations 3.7 증거와 법적 보존](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#37-증거와-법적-보존) |
| 7.1.2 Reporting and documentation | 조사 시작부터 관찰한 사실, 결정과 그 근거, 조치 내역을 시간순으로 기록하고, 확인된 사실과 추정을 구분한다. 포렌식 보고에는 결과와 함께 사용한 방법·도구와 권고를 담는다. 외부 보고·법적 대응·사후 검토가 모두 이 기록을 근거로 쓴다 | [Incident Response 3.2 사고 선언(Incident Declaration)과 지휘](../../security-fundamentals/security-operations/incident-response.md#32-사고-선언과-지휘), [3.8 소통과 보고](../../security-fundamentals/security-operations/incident-response.md#38-소통과-보고), [5.2 포렌식 절차와 휘발성 순서](../../security-fundamentals/security-operations/incident-response.md#52-포렌식-절차와-휘발성-순서) |
| 7.1.3 Investigative techniques | 인증·단말·네트워크 기록으로 최초 침투(Initial Access) 시점과 경로, 공격자의 행동, 확산 범위, 유출·변조 여부를 확인하고, 찾은 지표와 기법으로 전체 환경을 다시 검색해 범위를 넓힌다. 위협 인텔리전스(Threat Intelligence)로 지표를 공격 도구·캠페인과 연결하면 다음 행동을 예측하는 데 쓸 수 있다. 내부 조사·형사 수사·민사 조사·규제 조사는 입증해야 할 것과 결과가 달라 진행 방식도 달라진다 | [Incident Response 3.3 분석과 범위 파악](../../security-fundamentals/security-operations/incident-response.md#33-분석과-범위-파악), [Threat Intelligence 3.6 활용](../../security-fundamentals/security-operations/threat-intelligence.md#36-활용), [Legal, Regulatory & Investigations 3.6 조사의 유형](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#36-조사의-유형) |
| 7.1.4 Digital forensics tools, tactics, and procedures | *NIST SP 800-86*은 포렌식 절차를 수집·검사·분석·보고(Collection, Examination, Analysis, Reporting)의 네 단계로 설명한다. 실무에서는 메모리 수집 도구와 원격 수집 기능으로 메모리·실행 상태를 먼저 확보한 뒤 디스크 이미지로 넘어가는 경우가 많고, 사용한 도구와 버전을 기록한다. 클라우드에서는 디스크 스냅숏·관리 평면(Management Plane) 로그처럼 수집 방법과 접근 경로가 다르다 | [Incident Response 5.2 포렌식 절차와 휘발성 순서](../../security-fundamentals/security-operations/incident-response.md#52-포렌식-절차와-휘발성-순서), [3.7 디지털 포렌식과 증거 보존](../../security-fundamentals/security-operations/incident-response.md#37-디지털-포렌식과-증거-보존) |
| 7.1.5 Artifacts (e.g., data, computer, network, mobile device) | 아티팩트(Artifact)는 행위가 남긴 흔적으로, 파일·운영체제·네트워크 트래픽·애플리케이션·컴퓨터·모바일 기기 같은 데이터 원천마다 남는 종류와 주의점이 다르다. 휘발성이 큰 것부터 확보하는 것이 원칙이지만 실제 순서는 시스템 상태와 보존 필요에 따라 정한다. 모바일 기기는 확보 시 전원·잠금·네트워크 상태와 기기 정보를 기록하고, 원격 삭제(Remote Wipe)·동기화로 내용이 바뀔 위험을 따져 격리·수집 방법을 고른다. 모든 기기에 한 규칙(항상 끄기·항상 켜 두기)을 적용하지 않으며, 비행기 모드가 모든 무선을 끊는다고 단정하지 않는다. 임직원 개인 기기는 수집 권한과 개인정보 범위를 먼저 확인한다 | [Incident Response 3.7 디지털 포렌식과 증거 보존 — 아티팩트](../../security-fundamentals/security-operations/incident-response.md#아티팩트), [3.3 분석과 범위 파악](../../security-fundamentals/security-operations/incident-response.md#33-분석과-범위-파악), [Network Monitoring & Operations 3.1 가시성 데이터 원천](../../security-fundamentals/network-security/network-monitoring-operations.md#31-가시성-데이터-원천) |

### 7.2 Conduct logging and monitoring activities

보안 판단에 필요한 기록을 남기고 모아, 공격과 이상 징후를 찾아내는 목표다. 로그를 생성·전송·저장·보존하는 관리, 모은 데이터를 상관분석하는 SIEM(Security Information and Event Management), 침입 탐지·위협 인텔리전스·행위 분석 같은 탐지 수단, 그리고 탐지가 실제로 동작하도록 계속 조정하는 운영이 하나의 흐름으로 이어진다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.2.1 Intrusion detection and prevention (IDPS) | IDPS(Intrusion Detection and Prevention System)는 보는 위치에 따라 네트워크 기반·무선·네트워크 행위 분석(Network Behavior Analysis)·호스트 기반으로 나뉘고, 탐지 방식은 시그니처 기반(Signature-based)·이상 기반(Anomaly-based)·상태 기반 프로토콜 분석(Stateful Protocol Analysis)으로 나뉜다. 두 분류는 어디서 보는가와 어떻게 탐지하는가라는 서로 다른 축이다. 트래픽 경로 위에 두는 직렬 배치(Inline)는 그 자리에서 막을 수 있지만 오탐(False Positive)이 곧 서비스 장애가 된다. 수동 배치(Passive)는 네트워크 TAP 또는 스위치의 SPAN(Switched Port Analyzer, 포트 미러링)으로 받은 트래픽 복사본을 경로 밖(Out-of-band)에서 분석하며, 차단까지 하려면 일반적으로 직렬 배치가 필요하다 | [Network Components & Devices 3.3 IDS와 IPS의 배치](../../security-fundamentals/network-security/network-components.md#33-ids와-ips의-배치), [Network Monitoring & Operations 3.3 IDS·IPS 운영](../../security-fundamentals/network-security/network-monitoring-operations.md#33-idsips-운영) |
| 7.2.2 Security information and event management (SIEM) | SIEM은 여러 원천의 로그를 수집·정규화(Normalization)·보강하고, 조건·시간·대상으로 이벤트를 묶는 상관분석(Correlation)으로 의미 있는 경보를 만든다. 시간 동기화와 필드 정규화가 맞아야 이벤트가 묶인다. 반복 대응은 SOAR(Security Orchestration, Automation and Response)로 자동화할 수 있지만, 계정 정지·시스템 격리(Containment)처럼 업무 영향이 큰 조치는 사람의 승인을 거치게 설계한다 | [SIEM & Security Data Pipeline 3.6 상관분석](../../security-fundamentals/security-operations/siem-data-pipeline.md#36-상관분석), [3.8 SOAR](../../security-fundamentals/security-operations/siem-data-pipeline.md#38-soar) |
| 7.2.3 Continuous monitoring and tuning | 지속적 모니터링(Continuous Monitoring)은 자산·위협·취약점(Vulnerability)·통제 효과를 계속 보아 위험 상태를 파악하는 관리 프로그램으로, SOC(Security Operations Center)의 실시간 탐지와 겹치지만 같지는 않다. 조정(Tuning)은 규칙을 실제 자산에 맞추고, 반복 오탐의 원인을 고치고, 예외에 만료일을 두고, 알려진 공격을 재현해 미탐(False Negative)을 확인하는 일이다. 규칙을 끄는 것은 대체 탐지를 확인한 뒤의 마지막 수단이다 | [Security Operations Fundamentals 5.3 지속적 모니터링 프로그램](../../security-fundamentals/security-operations/security-operations-fundamentals.md#53-지속적-모니터링-프로그램), [Threat Detection 3.6 경보 품질과 오탐 관리](../../security-fundamentals/security-operations/threat-detection.md#36-경보-품질과-오탐-관리), [Network Monitoring & Operations 3.3 IDS·IPS 운영](../../security-fundamentals/network-security/network-monitoring-operations.md#33-idsips-운영) |
| 7.2.4 Egress monitoring | 조직 안에서 밖으로 나가는 흐름(Egress)을 감시·통제해 악성코드의 명령·제어(Command and Control) 통신과 데이터 유출을 찾는다. 서버의 외부 목적지를 필요한 곳으로 제한하고 프록시 경유를 강제하며, 외부 전송량과 데이터 유출 방지(DLP:Data Loss Prevention) 경보를 본다. 주된 데이터 원천은 방화벽(Firewall)·프록시 기록과 DNS(Domain Name System) 로그이고, 흐름 기록(NetFlow·IPFIX:IP Flow Information Export), 단말 탐지·대응(EDR:Endpoint Detection and Response) 텔레메트리, 클라우드 감사 로그, DLP 이벤트로 보완한다. 나가는 흐름을 모두 허용하면 침입 뒤의 통신과 유출을 막을 지점이 없다 | [Network Monitoring & Operations 3.1 가시성 데이터 원천](../../security-fundamentals/network-security/network-monitoring-operations.md#31-가시성-데이터-원천), [Network Virtualization & Edge 3.10 엣지 네트워크](../../security-fundamentals/network-security/network-virtualization-edge.md#310-엣지-네트워크), [Network Segmentation 3.1 영역 나누기](../../security-fundamentals/security-architecture/network-segmentation.md#31-영역-나누기), [Data Protection Technologies 3.1 DLP](../../security-fundamentals/asset-data-security/data-protection-technologies.md#31-dlp) |
| 7.2.5 Log management | 로그 관리는 무엇을 기록하고 무엇을 기록하지 않을지 정하는 조직의 정책에서 시작해 생성·전송·저장·보존·폐기로 이어진다. 기록할 필드, 시간 동기화, 로그 종류별 보존 기간(Retention Period), 위변조 방지와 접근 통제(Access Control), 로그에 쌓이는 개인정보를 함께 관리하고, 수집이 멈추면 담당자가 알 수 있게 한다 | [Security Logging 2.3 로그 관리 정책](../../security-fundamentals/security-operations/security-logging.md#23-로그-관리-정책), [3.6 보존](../../security-fundamentals/security-operations/security-logging.md#36-보존), [3.7 무결성과 접근 통제](../../security-fundamentals/security-operations/security-logging.md#37-무결성과-접근-통제) |
| 7.2.6 Threat intelligence (e.g., threat feeds, threat hunting) | 위협 인텔리전스는 IoC(Indicator of Compromise)와 공격자의 TTP(Tactics, Techniques, and Procedures)를 수집·검증해 탐지 규칙(Detection Rule), 과거 로그 검색, 패치 우선순위에 반영한다. IoC는 빠르지만 빨리 낡고, TTP는 오래가지만 탐지로 바꾸는 데 분석이 필요하다. 위협 헌팅(Threat Hunting)은 가설에서 출발해 탐지가 놓친 활동을 찾고, 찾은 방법을 탐지 규칙으로 바꾼다 | [Threat Intelligence 3.2 IoC와 TTP](../../security-fundamentals/security-operations/threat-intelligence.md#32-ioc와-ttp), [3.6 활용](../../security-fundamentals/security-operations/threat-intelligence.md#36-활용), [Threat Hunting & Adversary Emulation 2.1 탐지와 헌팅](../../security-fundamentals/security-operations/threat-hunting-emulation.md#21-탐지와-헌팅) |
| 7.2.7 User and Entity Behavior Analytics (UEBA) | UEBA는 사용자와 호스트·애플리케이션·서비스 계정(Service Account) 같은 개체(Entity)를 중심으로 로그인 시간·위치·접근 자원·데이터 사용량의 평소 기준선(Baseline)을 만들고, 벗어난 행동을 위험 점수(Risk Score)로 쌓는다. 개별 이벤트는 약해도 한 개체에 쌓이면 의미가 생긴다. 기준선 품질에 따라 오탐이 많을 수 있고, 점수 산정 방식은 제품마다 다르다 | [SIEM & Security Data Pipeline 3.6 상관분석](../../security-fundamentals/security-operations/siem-data-pipeline.md#36-상관분석), [Threat Detection 3.1 탐지 방식](../../security-fundamentals/security-operations/threat-detection.md#31-탐지-방식) |

### 7.3 Perform configuration management (CM) (e.g., provisioning, baselining, automation)

구성 관리(CM:Configuration Management)는 시스템을 승인된 상태로 배치하고, 그 상태를 유지하며, 벗어나면 알아차리는 목표다. Outline은 프로비저닝·기준선·자동화를 예로 든다. 자산 종류별로 승인된 구성 기준(Configuration Baseline)을 정해 그 기준으로 배치하고, 현재 설정을 백업해 변경 이력을 남기며, 실제 설정을 기준과 승인된 변경 이력에 자동으로 비교하는 차이 탐지(Drift Detection)로 승인 없는 변경을 찾는다. 기준선은 공개된 설정 기준을 가져와 환경에 맞게 조정하는 경우가 많고, 설정을 코드로 관리하면 검토·시험·이력이 쉬워지지만 저장소와 배포 파이프라인이 곧 강한 권한이 된다.

관련 문서: [Network Monitoring & Operations 3.9 구성 관리와 변경 검증](../../security-fundamentals/network-security/network-monitoring-operations.md#39-구성-관리와-변경-검증), [Security Policy Framework 5.2 기준선의 출처](../../security-fundamentals/governance-risk-compliance/security-policy-framework.md#52-기준선의-출처), [Network Access Control & Endpoint Security 3.7 호스트 기반 통제](../../security-fundamentals/network-security/network-access-control.md#37-호스트-기반-통제), [CI/CD Pipeline Security 3.6 IaC 검사](../../security-fundamentals/secure-development/cicd-pipeline-security.md#36-iac-검사), [Vulnerability & Patch Management 3.6 검증](../../security-fundamentals/security-operations/vulnerability-patch-management.md#36-검증)

### 7.4 Apply foundational security operations concepts

보안 운영 전반에 깔리는 원칙을 적용하는 목표다. 권한은 필요한 만큼만 주고, 위험한 권한 조합은 한 사람에게 모이지 않게 하며, 특권은 따로 통제하고, 사람에게 업무가 묶이지 않게 하고, 외부 서비스에는 기대 수준을 계약으로 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.4.1 Need-to-know/least privilege | 업무상 알 필요(Need to Know)는 등급과 권한이 있어도 그 업무에 필요한 정보만 보게 하는 원칙이고, 최소 권한은 사람·프로그램·서비스가 맡은 일에 필요한 권한만 필요한 동안 갖게 하는 원칙이다. 권한은 입사·이동·퇴사를 거치며 저절로 늘어나므로 정기 검토로 회수한다 | [Least Privilege 2.3 권한은 저절로 늘어난다 — 권한 누적](../../security-fundamentals/access-control/least-privilege.md#23-권한은-저절로-늘어난다--권한-누적), [3.3 권한 검토와 회수](../../security-fundamentals/access-control/least-privilege.md#33-권한-검토와-회수) |
| 7.4.2 Segregation of Duties (SoD) and responsibilities | 직무 분리(SoD)는 거래 생성과 승인, 계정 생성과 권한 부여, 시스템 변경과 감사 로그 삭제처럼 혼자 부정을 완결할 수 있는 권한 조합을 나눈다. RBAC(Role-Based Access Control)에서는 역할 배정 시점의 정적 제약(Static Separation of Duty Constraint)과 세션 활성화 시점의 동적 제약(Dynamic Separation of Duty Constraint)으로 강제한다. 작은 조직은 독립 검토·이중 승인(Dual Authorization) 같은 보완 통제(Compensating Control)를 쓴다 | [Least Privilege 5.3 직무 분리와의 관계 — 위험한 조합](../../security-fundamentals/access-control/least-privilege.md#53-직무-분리와의-관계--위험한-조합), [RBAC 2.4 직무 분리 제약](../../security-fundamentals/access-control/rbac.md#24-직무-분리-제약), [Personnel & Third-Party Security 3.3 재직 중 통제](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#33-재직-중-통제) |
| 7.4.3 Privileged account management | 특권 계정은 목록에 올려 자격 증명(Credential)을 금고에 보관하고, 승인을 받아 필요한 시간만 쓰게 하며(JIT:Just-In-Time), 세션을 기록하고 사용 후 교체해 평소에 특권을 두지 않는 것을 지향한다. 비상 계정(Break-glass)은 정상 인증·접근 경로를 쓸 수 없는 비상시를 위한 예외 접근으로, 자격 증명을 안전하게 보관하고 사용되면 즉시 경보·기록·사후 검토를 한다. 계정을 상시 활성으로 둘지 비상시에만 활성화할지는 위험과 정책으로 정한다 | [PAM 2.2 PAM의 구성 요소](../../security-fundamentals/access-control/pam.md#22-pam의-구성-요소), [2.3 목표 — 상시 특권(Standing Privilege) 없애기](../../security-fundamentals/access-control/pam.md#23-목표--상시-특권-없애기), [3.4 비상 계정 (Break-glass)](../../security-fundamentals/access-control/pam.md#34-비상-계정-break-glass) |
| 7.4.4 Job rotation | 직무 순환(Job Rotation)은 한 사람에게 업무가 오래 묶여 생기는 부정과 단일 인력 의존을 줄이고, 다른 사람이 업무를 넘겨받으며 이상을 발견할 기회를 만든다. 의무 휴가(Mandatory Vacation)와 함께 쓰이는 재직 중 통제이며, 규모가 작은 조직에서는 상위자 검토·로그 검토·이중 승인 같은 보완 통제를 쓴다 | [Personnel & Third-Party Security 3.3 재직 중 통제](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#33-재직-중-통제) |
| 7.4.5 Service-level agreements (SLA) | SLA(Service Level Agreement)는 외부 서비스의 가용성(Availability)·복구 시간과 위반 시 조치를 계약으로 정한다. 공급자의 계약상 복구 약정이 내 업무의 복구 목표보다 길면 그 차이를 다른 수단으로 메워야 한다. 계약상 수치가 실제 복구 능력을 자동으로 보장하지는 않으므로 복구 시험 결과·보증 보고서(Assurance Report)·장애 이력으로 확인한다 | [Personnel & Third-Party Security 3.7 계약상 보안 조항](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#37-계약상-보안-조항), [Legal, Regulatory & Investigations 3.5 계약과 산업 표준 요구](../../security-fundamentals/governance-risk-compliance/legal-regulatory-investigations.md#35-계약과-산업-표준-요구), [Business Impact Analysis 3.6 외부 의존성과 집중 위험](../../security-fundamentals/business-continuity/business-impact-analysis.md#36-외부-의존성과-집중-위험) |

### 7.5 Apply resource protection

정보를 담은 매체와 데이터를 저장·운반·폐기 과정에서 보호하는 목표다. 매체가 분실되면 그 안의 데이터에 건 다른 통제도 의미를 잃으므로, 사용부터 폐기까지 매체를 추적하고 데이터 상태에 맞는 암호화와 접근 통제를 함께 적용한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.5.1 Media management | 매체에 등급과 식별 번호를 표시하고, 등급에 맞게 잠금 보관하며, 목록으로 위치·담당자를 추적하고 정기적으로 재고를 확인한다. 폐기를 기다리는 매체가 가장 허술해지기 쉬우므로 폐기 대기 기간에도 원래 등급의 보호를 유지한다 | [Media Sanitization 3.6 매체 관리](../../security-fundamentals/asset-data-security/media-sanitization.md#36-매체-관리) |
| 7.5.2 Media protection techniques | 운반은 승인된 운반자·잠금 용기·매체 암호화·인수인계 기록으로 보호하고, 보관 중에는 접근 기록과 온도·습도·자기장 같은 환경을 관리한다. 재사용·폐기 전에는 매체 유형과 등급에 맞게 Clear·Purge·Destroy 중 하나로 삭제하고 결과를 검증·기록한다 | [Media Sanitization 3.6 매체 관리](../../security-fundamentals/asset-data-security/media-sanitization.md#36-매체-관리), [3.1 Clear·Purge·Destroy](../../security-fundamentals/asset-data-security/media-sanitization.md#31-clearpurgedestroy) |
| 7.5.3 Data at rest/data in transit | 저장 중 데이터는 전체 디스크(Full-Disk)·데이터베이스·필드 단위 암호화(Field-level Encryption)가 막는 위협이 서로 다르며, 부팅되어 키가 쓰이는 중인 시스템에 침입한 공격자에게는 디스크 암호화가 평문을 감추지 못한다. 전송 중 데이터는 TLS(Transport Layer Security)·VPN(Virtual Private Network) 같은 구간 암호화가 끝나는 지점에서 평문이 되므로 그 뒤 구간을 따로 보호한다. 어느 쪽이든 보호 강도는 키 관리(Key Management)가 정한다 | [Data Lifecycle & States 3.5 저장 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#35-저장-중-데이터), [3.6 전송 중 데이터](../../security-fundamentals/asset-data-security/data-lifecycle-states.md#36-전송-중-데이터), [Cryptography in Practice](../../security-fundamentals/cryptography/cryptography-in-practice.md) |

### 7.6 Conduct incident management

보안 사고(Security Incident)를 찾아 확인하고, 피해를 줄이고, 원인을 없애고, 정상으로 되돌리고, 다시 일어나지 않게 고치는 목표다. *NIST SP 800-61 Rev. 3*는 사고 대응을 Respond·Recover에 한정하지 않고 NIST CSF(Cybersecurity Framework) 2.0의 여섯 기능(Govern·Identify·Protect·Detect·Respond·Recover) 전체에 통합해 설명하며, 실제 사고에서는 분석·격리·근절(Eradication)이 여러 번 오가며 겹친다. 누가 사고를 선언하고 서비스 중단과 외부 보고를 누가 승인하는지는 사고 전에 정해 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.6.1 Detection | 경보를 받으면 자산·사용자 정보와 전후 활동을 모아 정탐(True Positive)과 오탐을 가른다. 규칙은 맞게 동작했지만 승인된 정상 활동이라 대응이 필요 없는 경보는 사유를 남겨 닫고, 정탐이거나 확신할 수 없으면 닫지 않고 사고 대응으로 올린다. 정해진 기준에 따라 사고를 선언하고 심각도 등급(Severity Level)에 맞춰 대응 체계를 가동한다 | [Threat Detection 3.7 경보 분류](../../security-fundamentals/security-operations/threat-detection.md#37-경보-분류), [Incident Response 3.2 사고 선언과 지휘](../../security-fundamentals/security-operations/incident-response.md#32-사고-선언과-지휘) |
| 7.6.2 Response | 사고 지휘자(Incident Commander)가 전체를 조율하고 기술 작업·소통·기록을 나눠 맡는다. 분석으로 무슨 일이 언제부터 어디까지 일어났는지 밝혀 격리와 근절의 범위를 정한다 | [Incident Response 3.2 사고 선언과 지휘](../../security-fundamentals/security-operations/incident-response.md#32-사고-선언과-지휘), [3.3 분석과 범위 파악](../../security-fundamentals/security-operations/incident-response.md#33-분석과-범위-파악) |
| 7.6.3 Mitigation | 격리로 시스템 분리, 계정 비활성화와 세션·토큰 폐기, 명령·제어 주소 차단 같은 조치를 해 피해 확산을 막는다. 피해가 진행 중이면 휘발성 증거(Volatile Evidence) 확보와 격리를 병행하고, 증거 수집 때문에 필요한 격리를 늦추지 않는다 | [Incident Response 3.4 격리](../../security-fundamentals/security-operations/incident-response.md#34-격리) |
| 7.6.4 Reporting | 경영진·임직원·고객·규제기관·수사기관·협력사마다 전할 내용과 경로가 다르다. 확인된 사실과 조사 중인 내용을 구분해 말하고, 신고·통지의 대상과 기한은 국가·업종·데이터 종류에 따라 다르므로 평소 법무와 정리해 둔다 | [Incident Response 3.8 소통과 보고](../../security-fundamentals/security-operations/incident-response.md#38-소통과-보고) |
| 7.6.5 Recovery | 침해 이전의 정상 시점이고 무결성(Integrity)이 확인된 백업으로, 서비스 중요도와 의존성에 따라 단계적으로 되돌린다. 재침투가 드러나기 쉬운 복구 직후에는 감시를 강화하고, 업무 담당자와 정상 동작을 확인한 뒤 사고 종료를 판단한다 | [Incident Response 3.6 복구](../../security-fundamentals/security-operations/incident-response.md#36-복구) |
| 7.6.6 Remediation | 공격자가 남긴 지속성(Persistence) 수단을 제거하고, 침투에 쓰인 취약점과 잘못된 설정을 고치며, 노출되었을 수 있는 자격 증명·키·인증서를 비활성화·폐기·교체한다. 깊게 감염된 시스템은 신뢰할 수 있는 이미지로 다시 구축한다 | [Incident Response 3.5 근절](../../security-fundamentals/security-operations/incident-response.md#35-근절) |
| 7.6.7 Lessons learned | 사건을 시간순으로 재구성하고 왜 들어왔고 왜 늦게 찾았는지를 분석해, 개선 과제에 책임자·목표일을 붙여 탐지 규칙·통제·Playbook에 반영한다. 개인을 탓하기보다 원인과 통제의 빈틈을 찾는 데 초점을 둔다 | [Incident Response 3.9 사후 검토와 재발 방지](../../security-fundamentals/security-operations/incident-response.md#39-사후-검토와-재발-방지) |

### 7.7 Operate and maintain detection and preventative measures

공격을 막고 찾아내는 장비와 서비스를 운영하고 유지하는 목표다. 도구를 들여놓는 것보다 규칙을 실제 환경에 맞추고, 오탐을 관리하고, 장애 시 동작을 정하고, 경보가 SIEM으로 모이게 하는 운영이 효과를 정한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.7.1 Firewalls (e.g., next generation, web application, network) | 방화벽은 패킷 필터링·상태 추적(Stateful Inspection)·애플리케이션 방화벽·프록시 게이트웨이 같은 기술의 묶음이다. 차세대 방화벽(NGFW:Next-Generation Firewall)은 애플리케이션·사용자 식별과 침입 방지를 통합한 제품 범주이고, 웹 애플리케이션 방화벽(WAF:Web Application Firewall)은 HTTP(Hypertext Transfer Protocol) 요청·응답을 검사한다. 정책은 기본 거부(Default Deny)와 최소 허용으로 세우고 정기적으로 검토한다 | [Network Components & Devices 3.1 방화벽 기술](../../security-fundamentals/network-security/network-components.md#31-방화벽-기술), [Network Segmentation 5.1 방화벽 종류와 정책](../../security-fundamentals/security-architecture/network-segmentation.md#51-방화벽-종류와-정책) |
| 7.7.2 Intrusion detection systems (IDS) and intrusion prevention systems (IPS) | IDS(Intrusion Detection System)는 관찰해 경보하고 IPS(Intrusion Prevention System)는 경로 위에서 차단한다. 새 규칙은 탐지 모드로 오탐을 확인한 뒤 신뢰도 높은 것부터 차단으로 바꾸는 것이 흔한 운영 관행이다. 직렬 IPS가 멈출 때 트래픽을 통과시킬지(fail-open) 끊을지(fail-closed)는 업무 중요도로 정해 시험한다 | [Network Components & Devices 3.3 IDS와 IPS의 배치](../../security-fundamentals/network-security/network-components.md#33-ids와-ips의-배치), [Network Monitoring & Operations 3.3 IDS·IPS 운영](../../security-fundamentals/network-security/network-monitoring-operations.md#33-idsips-운영) |
| 7.7.3 Whitelisting/blacklisting | 허용 목록(Allowlist)은 승인한 것만 허용하고, 차단 목록(Denylist)은 알려진 악성만 막는다. 애플리케이션 실행, IP 주소·대역, 도메인·URL(Uniform Resource Locator), 메일 발신자 등에 쓰이며, 영역마다 정책과 검사 방식이 따로 운영되므로 하나의 통제로 보지 않는다. 실행할 프로그램이 정해진 서버에는 애플리케이션 허용 목록이 잘 맞고, 다양한 프로그램을 쓰는 사용자 단말은 차단 목록과 행위 탐지를 함께 쓰는 경우가 많다. 탐지 규칙의 예외 목록은 범위를 좁히고 만료일을 둔다 | [Network Access Control & Endpoint Security 3.7 호스트 기반 통제](../../security-fundamentals/network-security/network-access-control.md#37-호스트-기반-통제), [Threat Detection 3.6 경보 품질과 오탐 관리](../../security-fundamentals/security-operations/threat-detection.md#36-경보-품질과-오탐-관리) |
| 7.7.4 Third-party provided security services | DDoS(Distributed Denial of Service) 방어, 관리형 보안 서비스(MSSP:Managed Security Service Provider), 관리형 탐지·대응(MDR:Managed Detection and Response) 같은 외부 서비스는 무엇을 감시하고 어디까지 대응하며 무엇을 언제 알리는지를 계약에 적는다. 외부 사업자는 조직의 데이터와 관리 권한에 접근하는 제3자로 관리한다 | [Network Monitoring & Operations 3.6 외부 보안 서비스](../../security-fundamentals/network-security/network-monitoring-operations.md#36-외부-보안-서비스) |
| 7.7.5 Sandboxing | 샌드박스(Sandbox)는 의심 파일·링크를 격리된 환경에서 실제로 실행해 행위를 본다. 시그니처가 없는 새 악성코드도 잡을 수 있지만, 분석 환경을 알아채거나 실행을 늦추는 악성코드도 있어 정상 판정이 안전을 보장하지는 않는다 | [Network Monitoring & Operations 3.5 샌드박스 연계](../../security-fundamentals/network-security/network-monitoring-operations.md#35-샌드박스-연계) |
| 7.7.6 Honeypots/honeynets | 허니팟(Honeypot)은 정상 업무에 쓰이지 않는 미끼 시스템(Decoy System)이라 예상하지 못한 접근 자체가 강한 신호가 되고, 허니넷(Honeynet)은 여러 허니팟으로 만든 미끼 네트워크다. 장악되면 공격 발판이 될 수 있어 격리 영역에 두고, 운영 목적과 범위는 법무 검토를 받는다 | [Network Monitoring & Operations 3.4 허니팟과 기만 기술(Deception Technology)](../../security-fundamentals/network-security/network-monitoring-operations.md#34-허니팟과-기만-기술) |
| 7.7.7 Anti-malware | 악성코드 방지(Anti-malware)는 시그니처와 행위 분석으로 악성 실행을 탐지·차단하지만 우회 기법이 계속 나온다. 탐지 도구 하나에 의존하지 않고 EDR, 허용 목록, 사용자 계정의 관리자 권한 제거와 함께 쓴다 | [Network Access Control & Endpoint Security 3.7 호스트 기반 통제](../../security-fundamentals/network-security/network-access-control.md#37-호스트-기반-통제) |
| 7.7.8 Machine learning and artificial intelligence (AI) based tools | ML(Machine Learning)·AI(Artificial Intelligence) 기반 탐지 도구도 이상 탐지나 분류의 한 형태로, 탐지 품질은 기준선과 학습 데이터(Training Data)의 정확성·완전성(Completeness)·최신성·대표성에 달려 있다. 대표성이 없거나 편향·오염된 데이터, 이미 침해된 상태에서 만든 기준선은 오탐과 미탐(False Negative)을 늘리고, 경보의 이유를 설명하기 어려울 수 있다. 결과를 분석가가 이해하고 검증할 수 있어야 대응으로 이어진다 | [Threat Detection 3.1 탐지 방식](../../security-fundamentals/security-operations/threat-detection.md#31-탐지-방식), [Network Monitoring & Operations 3.3 IDS·IPS 운영](../../security-fundamentals/network-security/network-monitoring-operations.md#33-idsips-운영) |

### 7.8 Implement and support patch and vulnerability management

자산의 취약점을 찾아 우선순위를 정하고, 패치·완화·예외로 조치한 뒤 실제 적용 여부를 확인하는 순환을 운영하는 목표다. 우선순위는 실제 악용 여부·외부 노출·자산 가치로 정하고, 정기 정비와 긴급 정비를 나눠 시험 환경에서 일부 운영 자산을 거쳐 전체로 단계적으로 배포한다. 기한 안에 고칠 수 없는 취약점은 보완 통제·승인자·만료일을 적은 예외로 다루며, 배포 도구의 성공 표시만 믿지 않고 재스캔으로 확인한다.

관련 문서: [Vulnerability & Patch Management 2.2 취약점 관리 순환](../../security-fundamentals/security-operations/vulnerability-patch-management.md#22-취약점-관리-순환), [3.4 조치 방법](../../security-fundamentals/security-operations/vulnerability-patch-management.md#34-조치-방법), [3.5 예외와 위험 수용](../../security-fundamentals/security-operations/vulnerability-patch-management.md#35-예외와-위험-수용), [3.6 검증](../../security-fundamentals/security-operations/vulnerability-patch-management.md#36-검증)

### 7.9 Understand and participate in change management processes

변경 관리(Change Management)는 운영 환경의 변경을 요청·위험 검토·승인·적용·검증의 절차로 통제해, 의도하지 않은 장애와 보안 약화를 막는 목표다. 변경마다 적용 시간과 되돌리기 계획(Rollback (Backout) Plan)을 정하고, 변경 전후의 경로·규칙·설정을 비교해 의도한 것만 바뀌었는지 확인한다. 악용 중인 취약점처럼 기다릴 수 없는 변경은 단축된 긴급 절차(Emergency Change Procedure)로 처리하고, 여러 장소에 같은 변경을 적용할 때는 한 곳씩 단계적으로 적용해 한 번의 잘못된 변경이 모든 곳을 멈추지 않게 한다. 코드 작성자가 운영 배포까지 혼자 승인하는 것처럼 변경 요청과 승인이 한 사람에게 모이면 직무 분리가 깨지며, 구성 관리의 차이 탐지는 승인 기록과 실제 설정을 대조해 절차를 거치지 않은 변경을 찾아낸다.

관련 문서: [Network Monitoring & Operations 3.9 구성 관리와 변경 검증](../../security-fundamentals/network-security/network-monitoring-operations.md#39-구성-관리와-변경-검증), [Vulnerability & Patch Management 3.4 조치 방법](../../security-fundamentals/security-operations/vulnerability-patch-management.md#34-조치-방법), [Recovery Strategies 3.5 다중 처리 사이트(Multiple Processing Sites)](../../security-fundamentals/business-continuity/recovery-strategies.md#35-다중-처리-사이트), [Least Privilege 5.3 직무 분리와의 관계 — 위험한 조합](../../security-fundamentals/access-control/least-privilege.md#53-직무-분리와의-관계--위험한-조합)

### 7.10 Implement recovery strategies

업무 영향 분석(BIA:Business Impact Analysis)에서 정한 복구 목표를 맞출 수단을 고르는 목표다. 복구 목표 시간(RTO:Recovery Time Objective)과 복구 목표 시점(RPO:Recovery Point Objective)이 짧을수록 비용이 커지므로, 백업·대체 시설(Alternate Site)·다중 처리 사이트·시스템 이중화 가운데 목표와 비용이 맞는 조합을 찾는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.10.1 Backup storage strategies (e.g., cloud storage, onsite, offsite) | 전체·증분·차등 백업(Full/Incremental/Differential Backup)과 스냅숏·복제는 백업 속도와 복원 경로가 다르고, 복제는 삭제·암호화·오염도 함께 옮긴다. 현장(Onsite)은 복원이 빠르지만 같은 재해에 함께 당하고, 원격지(Offsite)와 클라우드는 현장 재해와 분리되지만 운반·회선·계정 침해 위험이 있다. 최소 한 벌은 오프라인이나 변경 불가 저장소에 두고, 운영 환경과 다른 자격 증명으로 관리하며, 실제 복원을 시험한다 | [Recovery Strategies 3.1 백업 방식과 주기](../../security-fundamentals/business-continuity/recovery-strategies.md#31-백업-방식과-주기), [3.2 백업 저장 위치](../../security-fundamentals/business-continuity/recovery-strategies.md#32-백업-저장-위치), [Resilience & Recovery 3.2 백업과 격리](../../security-fundamentals/security-architecture/resilience-recovery.md#32-백업과-격리) |
| 7.10.2 Recovery site strategies (e.g., cold vs. hot, resource capacity agreements) | 대체 시설은 준비 정도에 따라 Cold·Warm·Hot Site로 나뉘고, 구현에 따라 실시간 또는 거의 실시간으로 주 시설과 동기화하는 Mirrored Site와 운반 가능한 Mobile Site도 있으며, 준비 정도에 따라 전환 시간과 비용이 달라진다. 유형 이름보다 무엇이 이미 갖춰져 있는지를 계약에 적는다. 상호 지원 협약(Reciprocal Agreement)·상업 복구 서비스·자원과 처리 용량 확보 협약은 실제 여유 용량·동시 발동 시 우선순위·공급 시간을 확인해야 의미가 있다 | [Recovery Strategies 3.3 대체 시설](../../security-fundamentals/business-continuity/recovery-strategies.md#33-대체-시설), [3.4 협약과 계약](../../security-fundamentals/business-continuity/recovery-strategies.md#34-협약과-계약) |
| 7.10.3 Multiple processing sites | 활성-대기(Active-Passive)는 장애 시 대기 쪽으로 전환하고, 활성-활성(Active-Active)은 여러 곳이 동시에 처리한다. 한 곳이 멈추면 남은 곳이 전체 부하를 감당할 용량이 있어야 하고, 같은 설정·관리 계정·배포를 공유하면 한 번의 잘못된 변경이나 공격이 모든 곳을 함께 멈출 수 있다 | [Recovery Strategies 3.5 다중 처리 사이트](../../security-fundamentals/business-continuity/recovery-strategies.md#35-다중-처리-사이트) |
| 7.10.4 System resilience, high availability (HA), Quality of Service (QoS), and fault tolerance | 고가용성(HA:High Availability)은 전환·재시작·중복 구성으로 중단 시간을 줄이고, 내결함성(Fault Tolerance)은 일부 구성요소가 고장 나도 기능을 계속한다. QoS(Quality of Service)는 지연·처리량·손실 같은 네트워크 성능 특성을 관리해 자원이 부족할 때 중요한 트래픽을 먼저 처리하게 하고, 시스템 복원력(System Resilience)은 장애를 견디고 줄어든 기능으로라도 계속하는 능력이다. 이중화(Redundancy)는 백업이 아니어서 삭제·암호화·오염은 모든 사본에 반영된다 | [Recovery Strategies 3.6 고가용성·내결함성·QoS](../../security-fundamentals/business-continuity/recovery-strategies.md#36-고가용성내결함성qos), [Resilience & Recovery 3.1 가용성 설계](../../security-fundamentals/security-architecture/resilience-recovery.md#31-가용성-설계) |

### 7.11 Implement disaster recovery (DR) processes

재해나 장기 중단이 일어났을 때 재해 복구(DR) 계획을 실행하는 목표다. 계획을 언제 누가 발동하는지, 누가 무엇을 하는지, 어떻게 알리는지, 피해를 어떻게 판단하는지, 어떤 순서로 복구하고 원래 환경으로 돌아가는지를 미리 정하고, 교육과 사후 검토로 계획을 최신으로 유지한다. 보안 사고에서 시작된 중단이면 사고 대응과 넘겨받는 지점을 맞춘다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.11.1 Response | 예상 중단 시간·영향 범위·시설 상태·보안 사고 같은 발동 기준(Activation Criteria)을 미리 정하고, 발동 권한자와 대체자를 지정한다. 경계·부분 발동·전면 발동처럼 단계로 나누면 과잉·과소 발동을 줄일 수 있고, 발동 시각·판단 근거·승인자를 기록한다 | [BC & DR Plans 3.2 발동과 선언](../../security-fundamentals/business-continuity/bc-dr-plans.md#32-발동과-선언) |
| 7.11.2 Personnel | 위기 관리(Crisis Management)·업무 연속성·기술 복구·피해 평가(Damage Assessment)·소통·사고 대응 같은 역할마다 책임자와 대체자를 정하고, 넓은 재해에 대비해 대체자를 둘 이상 둔다. 장기 대응에서는 교대·휴식·이동 같은 인력의 여건을 계획에 넣고, 비상 권한은 범위와 기간을 정해 사용을 기록한다 | [BC & DR Plans 3.3 대응 조직과 인원](../../security-fundamentals/business-continuity/bc-dr-plans.md#33-대응-조직과-인원) |
| 7.11.3 Communications (e.g., methods) | 대응 팀·직원·고객·공급자·감독 기관·언론마다 내용과 경로를 정한다. 비상 연락 체계(Call Tree)와 함께, 주 환경이 멈추거나 침해되었을 때 쓸 대체 연락 수단을 둘 이상 준비한다. 공지 서식과 대외 발표 승인자를 미리 정하고, 확인된 사실만 정해진 주기로 알린다 | [BC & DR Plans 3.4 소통](../../security-fundamentals/business-continuity/bc-dr-plans.md#34-소통) |
| 7.11.4 Assessment | 피해 평가(Damage Assessment)는 원인과 진행 상태, 영향 범위, 예상 중단 기간, 복구 가능성, 시설 기반을 확인해 발동 여부와 복구 방식을 정하는 근거를 만든다. 인명 안전이 먼저이고, 첫 평가는 빠르게 한 뒤 상황 변화에 따라 다시 평가한다 | [BC & DR Plans 3.5 피해 평가](../../security-fundamentals/business-continuity/bc-dr-plans.md#35-피해-평가) |
| 7.11.5 Restoration | 업무 영향 분석의 우선순위와 의존 관계에 따라 복구하고, 데이터 정합성과 보안 통제(Security Control) 동작을 검증한 뒤 복구를 선언한다. 원래 환경으로의 복귀(Failback)도 별도의 위험한 전환이므로 절차와 되돌리기 방법을 정하고, 끝나면 임시 계정·방화벽 예외 같은 비상 조치를 회수한다 | [BC & DR Plans 3.6 복구와 원래 환경으로의 복귀](../../security-fundamentals/business-continuity/bc-dr-plans.md#36-복구와-원래-환경으로의-복귀) |
| 7.11.6 Training and awareness | 전 직원은 비상 연락을 받는 방법과 대피·원격 근무 전환을, 역할 담당자는 자기 절차와 결정 권한을, 의사결정자는 발동 판단과 대외 소통 승인을 익힌다. 모의 훈련과 실습이 실제 역할 수행 능력을 검증하는 교육 수단이 된다 | [BC & DR Plans 3.7 교육과 인식](../../security-fundamentals/business-continuity/bc-dr-plans.md#37-교육과-인식), [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md) |
| 7.11.7 Lessons learned | 사고나 시험이 끝나면 실제 복구 시간·데이터 손실과 소통·역할 수행을 검토하고, 개선 조치에 담당자·기한을 붙여 이행을 추적한다. 조직·인력·시스템·공급자가 바뀌면 계획을 바로 고치고, 개정판을 배포해 이전 판을 회수한다 | [BC & DR Plans 3.8 교훈과 계획 유지 관리](../../security-fundamentals/business-continuity/bc-dr-plans.md#38-교훈과-계획-유지-관리) |

### 7.12 Test disaster recovery plans (DRP)

재해 복구 계획(DRP:Disaster Recovery Plan)이 실제로 동작하는지 확인하는 목표다. 시험 방법은 실제 운영에 얼마나 손을 대는가에 따라 나뉘며, 현실성이 높을수록 운영 영향·위험·비용도 대체로 커진다. 낮은 단계에서 계획의 빈틈을 고친 뒤 범위를 넓히는 것이 합리적이며, 시험 방법의 이름과 묶는 방식은 자료마다 다르다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.12.1 Read-through/tabletop | Read-through는 담당자가 계획 문서를 읽고 연락처·자원 목록·절차가 맞는지 점검하는 것이고, Tabletop은 진행자(Facilitator)가 제시한 가상 상황을 참여자가 회의실에서 토론하며 의사결정과 역할을 짚어 보는 것이다. 둘 다 운영에 영향이 없지만 실제 시스템과 시간은 확인하지 못한다 | [BC & DR Testing & Exercises 3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |
| 7.12.2 Walkthrough | 참여자가 계획의 단계별 절차를 순서대로 따라가며 역할·연락·인계 지점과 누락을 확인한다. 실제 운영 환경에서 복구하지는 않는다. 자료에 따라 Tabletop과 묶거나 구조화된 문서 검토(Structured Walkthrough)에 가깝게 설명하기도 한다 | [BC & DR Testing & Exercises 3.1 시험 방법의 분류](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#31-시험-방법의-분류), [3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |
| 7.12.3 Simulation | 실제 운영을 멈추지 않고 실제와 비슷한 상황을 만들어 정해진 범위에서 역할을 수행한다. 대체 장소 이동, 비상 연락 실행, 별도 환경에서의 복구 절차 수행으로 사람과 절차의 실행 능력을 본다 | [BC & DR Testing & Exercises 3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |
| 7.12.4 Parallel | 주 운영은 그대로 두고 대체 환경에서 복구와 업무 처리를 시험해, 결과를 운영 결과와 비교하고 복구 시간과 데이터 정합성을 확인한다. 시험 데이터나 통제된 업무 시나리오를 쓰고 운영과 충돌하거나 중복 처리되지 않게 설계하며, 실제 거래를 처리할지는 시험 설계에 따라 다르다. 대체 환경 가동 비용이 든다 | [BC & DR Testing & Exercises 3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |
| 7.12.5 Full interruption | 주 환경을 실제로 멈추고 대체 환경으로 전환해 운영한다. 실제 상황에 가장 가까운 시험이지만 실패하면 실제 중단이 되므로 경영진 승인, 영향 분석, 원래 상태로 되돌리는 계획, 영향이 작은 시간대, 사전 공지를 준비한다 | [BC & DR Testing & Exercises 3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |
| 7.12.6 Communications (e.g., stakeholders, test status, regulators) | 경영진·참여자·영향받는 부서·고객·공급자·감독 기관·감사인에게 시험 전·중·후에 알릴 내용을 정하고, 진행 중에는 시작·진행·중단·종료 같은 시험 상태를 정해진 채널로 공유한다. 감독 기관 보고 의무는 국가·업종·규정에 따라 다르며, 결과 보고서는 약점 정보를 담으므로 배포 범위를 정한다 | [BC & DR Testing & Exercises 3.6 이해관계자 소통](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#36-이해관계자-소통) |

### 7.13 Participate in Business Continuity (BC) planning and exercises

업무 연속성(BC:Business Continuity) 계획 수립과 연습에 참여하는 목표다. 업무 연속성은 계획 문서 한 권이 아니라 정책·범위·역할, 업무 영향 분석, 전략, 계획, 시험·훈련, 평가와 개선을 반복하는 프로그램이며, 보안 담당자는 정보 시스템의 복구 요구, 보안 사고 시나리오, 복구 과정의 보안 통제 같은 부분에서 기여한다. 랜섬웨어처럼 보안 사고에서 시작된 중단은 사고 대응·재해 복구·위기 관리가 넘겨받는 지점을 Tabletop 연습으로 미리 확인하기 좋다. 업무 연속성 요구를 식별·분석하는 일 자체는 [Domain 1](domain-1-security-and-risk-management.md) 1.7에서 다룬다.

관련 문서: [Business Continuity Fundamentals 3.2 업무 연속성 관리 프로그램](../../security-fundamentals/business-continuity/business-continuity-fundamentals.md#32-업무-연속성-관리-프로그램), [3.6 업무 연속성 관리의 수명주기](../../security-fundamentals/business-continuity/business-continuity-fundamentals.md#36-업무-연속성-관리의-수명주기), [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md), [BC & DR Testing & Exercises](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md), [Business Continuity in Practice 3.5 보안 사고에서 시작된 중단](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#35-보안-사고에서-시작된-중단)

### 7.14 Implement and manage physical security

시설과 장비에 대한 물리 접근을 통제하고 운영하는 목표다. 바깥쪽에서 탐지를 앞당겨 대응 시간을 벌고, 안쪽으로 갈수록 구역별로 출입을 좁힌다. 출입 기록과 경보를 실제로 검토·대응하는 운영이 있어야 설치한 통제가 약해지지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.14.1 Perimeter security controls | 울타리·출입문·차량 장벽(Vehicle Barrier)·조명·외곽 감지(Perimeter Intrusion Detection)·경비 순찰·표지로 경계를 표시하고 억제·지연(Deter, Delay)·이른 탐지를 한다. 외곽이 없는 도심 건물이나 임차 사무실은 조직이 통제할 수 있는 첫 층이 어디인지 확인하고, 그 앞의 통제는 계약으로 확인한다 | [Perimeter & Internal Controls 3.1 외곽 통제](../../security-fundamentals/physical-security/perimeter-internal-controls.md#31-외곽-통제) |
| 7.14.2 Internal security controls | 출입 통제 시스템(PACS:Physical Access Control System)은 카드·PIN(Personal Identification Number)·생체 같은 출입 자격 증명으로 구역별 출입을 판단하고, 보안 출입실(Mantrap)·회전문(Turnstile)으로 뒤따라 들어오기(Tailgating)를 막으며, 침입 감지 센서와 영상 감시(Video Surveillance)로 탐지·평가한다. 근무 구역에서는 클린 데스크와 화면 잠금을 적용하고, 출입 기록 검토·경보 대응·출입 수단의 발급과 회수를 운영으로 유지한다 | [Perimeter & Internal Controls 3.2 출입 통제 시스템과 출입 자격 증명](../../security-fundamentals/physical-security/perimeter-internal-controls.md#32-출입-통제-시스템과-출입-자격-증명), [3.3 보안 출입실과 뒤따라 들어오기 방지](../../security-fundamentals/physical-security/perimeter-internal-controls.md#33-보안-출입실과-뒤따라-들어오기-방지), [3.7 침입 탐지와 영상 감시](../../security-fundamentals/physical-security/perimeter-internal-controls.md#37-침입-탐지와-영상-감시), [3.8 근무 구역 보안](../../security-fundamentals/physical-security/perimeter-internal-controls.md#38-근무-구역-보안), [Physical Security Operations](../../security-fundamentals/physical-security/physical-security-operations.md) |

### 7.15 Address personnel safety and security concerns

사람의 안전을 보안 프로그램의 일부로 다루는 목표다. 인명 안전은 자산 보호보다 우선하며, 출장 중 위험, 사람을 노린 사회공학(Social Engineering), 비상 상황, 강요받는 상황까지 절차와 교육으로 대비한다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 7.15.1 Travel | 꼭 필요한 기기와 데이터만 가져가고, 기기 암호화·화면 잠금·원격 잠금을 설정하며, 공용 Wi-Fi에서는 조직의 VPN이나 신뢰할 수 있는 연결을 쓴다. 나라에 따라 국경에서 기기 검사나 잠금 해제 요구가 있을 수 있어 출장 전에 법무와 확인한다. 분실 시에는 비밀번호만이 아니라 세션·토큰도 폐기하고, 돌아온 뒤 변조가 의심되면 점검하고 자격 증명을 교체한다 | [Personnel Safety & Emergency Management 3.6 출장·여행 중 보안](../../security-fundamentals/physical-security/personnel-safety-emergency.md#36-출장여행-중-보안) |
| 7.15.2 Security training and awareness (e.g., insider threat, social media impacts, two-factor authentication (2FA) fatigue) | 내부자 위협(Insider Threat)은 출입 권한 남용과 협박·매수에 의한 협력을, 소셜 미디어는 출입증 사진·사무실 사진·출장 일정 공개가 사칭과 표적 공격(Targeted Attack)에 쓰이는 점을, 2FA(Two-Factor Authentication) 피로 공격(Fatigue Attack)은 반복 승인 요청으로 무심코 승인하게 하는 수법을 다룬다. 내가 요청하지 않은 승인은 거부하고 신고하도록 가르치고, 번호 일치(Number Matching)·피싱 저항 인증(Phishing-resistant Authentication) 같은 기술 통제를 함께 둔다 | [Personnel Safety & Emergency Management 3.8 보안 교육과의 연결](../../security-fundamentals/physical-security/personnel-safety-emergency.md#38-보안-교육과의-연결), [Security Awareness & Training 3.3 사회공학 유형과 교육 주제](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md#33-사회공학-유형과-교육-주제), [Identity Attacks 3.3 MFA 우회](../../security-fundamentals/pki-identity/identity-attacks.md#33-mfa-우회) |
| 7.15.3 Emergency management | 비상 계획은 화재·자연재해·무장 침입 같은 상황별로 대피·현장 대기(Shelter-in-Place)·봉쇄 중 무엇을 할지, 대피 경로와 집결지(Assembly Point), 층별 담당과 인원 확인, 도움이 필요한 사람의 지원, 재진입 판단을 정한다. 근무 시간 외에도 동작해야 하며, 업무 연속성·재해 복구 계획과 구분되는 계획이다 | [Personnel Safety & Emergency Management 3.1 비상 계획과 역할](../../security-fundamentals/physical-security/personnel-safety-emergency.md#31-비상-계획과-역할), [3.2 대피·현장 대기·봉쇄](../../security-fundamentals/physical-security/personnel-safety-emergency.md#32-대피현장-대기봉쇄) |
| 7.15.4 Duress | 협박 상황(Duress)에서는 협박 코드(Duress Code)·무음 경보(Silent Alarm)·신호 단어로 조용히 알리고, 2인 규칙(Two-Person Rule)과 시간 지연(Time Delay)으로 한 사람을 강요하는 것만으로는 목적을 이루기 어렵게 만든다. 근무자의 안전이 자산보다 먼저이며, 협박 코드는 근무자가 위험을 무릅쓰고 쓰게 하는 장치가 아니다 | [Personnel Safety & Emergency Management 3.5 협박 상황 대응](../../security-fundamentals/physical-security/personnel-safety-emergency.md#35-협박-상황-대응) |

## 3. 다른 도메인과의 연결

세부 번호(예: 7.4.2, 7.15.2)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행 Outline 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 7.1 조사 | [Domain 1](domain-1-security-and-risk-management.md) 1.5 조사 유형 | 내부·형사·민사·규제 조사마다 다른 주체·입증 대상·결과 |
| 7.1 조사 | [Domain 2](domain-2-asset-security.md) 2.4 데이터 수명주기 | 법적 보존(Legal Hold)이 보존 일정과 삭제를 멈추는 범위, 삭제·파기 증적 |
| 7.2 로깅·모니터링 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.3 보안 프로세스 데이터 수집(Collect Security Process Data) | 운영 로그와 지표가 통제 평가의 근거 데이터가 된다 |
| 7.7.3·7.7.7 허용 목록·악성코드 방지 | [Domain 4](domain-4-communication-and-network-security.md) 4.2.4 Endpoint security | 단말의 허용 목록·악성코드 방지·호스트 기반 통제 |
| 7.3·7.9 구성·변경 | [Domain 8](domain-8-software-development-security.md) 8.2 개발 생태계의 보안 통제(Security Controls in Software Development Ecosystems) | 설정 코드와 배포 파이프라인의 변경 통제 |
| 7.4.1·7.4.3 최소 권한·특권 | [Domain 5](domain-5-identity-and-access-management.md) 5.5 신원·접근 프로비저닝 수명주기(Identity and Access Provisioning Lifecycle) | 권한 부여·검토·회수와 특권 접근 |
| 7.4.2·7.4.4 직무 분리·순환 | [Domain 1](domain-1-security-and-risk-management.md) 1.8 인적 보안(Personnel Security) 정책 | 직무 분리·직무 순환·의무 휴가 같은 재직 중 통제 |
| 7.4.5 SLA | [Domain 1](domain-1-security-and-risk-management.md) 1.11 공급망(Supply Chain) 위험 관리(Risk Management) | 공급자에 대한 서비스 수준 요구 |
| 7.5 자원 보호 | [Domain 2](domain-2-asset-security.md) 2.4·2.6 데이터 수명주기·보호 통제 | 데이터 잔존(Data Remanence)과 매체 삭제, 데이터 상태별 통제 |
| 7.5.3 저장·전송 데이터 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.6 암호 솔루션(Cryptographic Solutions) | 저장 중·전송 중 암호화(Encryption in Transit)와 키 관리 |
| 7.8 패치·취약점 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.2 보안 통제 시험(Security Controls Testing) | 취약점 평가(Vulnerability Assessment) 결과가 조치 우선순위로 이어진다 |
| 7.8 패치·취약점 | [Domain 2](domain-2-asset-security.md) 2.5 자산 보존(Asset Retention) | 지원 종료 자산은 패치가 나오지 않아 보완 통제가 필요하다 |
| 7.10~7.13 복구·연속성 | [Domain 1](domain-1-security-and-risk-management.md) 1.7 업무 연속성 요구 | 업무 영향 분석에서 정한 복구 목표가 전략과 계획의 기준이 된다 |
| 7.12 DR 시험 | [Domain 6](domain-6-security-assessment-and-testing.md) 6.3 보안 프로세스 데이터 수집 | 재해 복구·업무 연속성 시험 결과가 평가 데이터가 된다 |
| 7.14 물리 보안 | [Domain 3](domain-3-security-architecture-and-engineering.md) 3.8·3.9 사이트·시설 설계(Site and Facility Design) | 설계 단계에서 정한 구역과 통제를 운영으로 유지 |
| 7.14.2 내부 통제 | [Domain 5](domain-5-identity-and-access-management.md) 5.1 자산 접근 통제(Control Physical and Logical Access to Assets) | 물리 접근 통제와 논리 접근 통제의 같은 원리 |
| 7.15.2 보안 교육 | [Domain 1](domain-1-security-and-risk-management.md) 1.12 보안 인식·교육 프로그램(Security Awareness, Education, and Training Program) | 교육 프로그램의 설계와 효과 측정 |
| 7.15.2 보안 교육 | [Domain 5](domain-5-identity-and-access-management.md) 5.6 인증 시스템(Authentication Systems) | MFA(Multi-Factor Authentication) 피로 공격과 피싱 저항 인증 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 7.1 | 5 | 5 | 0 | 0 |
| 7.2 | 7 | 7 | 0 | 0 |
| 7.3 | 0 | 목표 단위 연결 | 0 | 0 |
| 7.4 | 5 | 5 | 0 | 0 |
| 7.5 | 3 | 3 | 0 | 0 |
| 7.6 | 7 | 7 | 0 | 0 |
| 7.7 | 8 | 8 | 0 | 0 |
| 7.8 | 0 | 목표 단위 연결 | 0 | 0 |
| 7.9 | 0 | 목표 단위 연결 | 0 | 0 |
| 7.10 | 4 | 4 | 0 | 0 |
| 7.11 | 7 | 7 | 0 | 0 |
| 7.12 | 6 | 6 | 0 | 0 |
| 7.13 | 0 | 목표 단위 연결 | 0 | 0 |
| 7.14 | 2 | 2 | 0 | 0 |
| 7.15 | 4 | 4 | 0 | 0 |
| 합계 | 58 | 58 | 0 | 0 |

구성 관리(7.3)와 변경 관리(7.9)는 독립 문서 없이 여러 문서의 해당 절로 연결된다. 구성 관리는 네트워크 운영·보안 정책 체계의 기준선·단말 통제·CI/CD(Continuous Integration/Continuous Delivery) 파이프라인·패치 검증 문서로, 변경 관리는 네트워크 운영·패치 조치·다중 처리 사이트·직무 분리 문서로 이어진다. 클라우드 환경의 증거 수집과 로그 원천은 [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md)에서 보강한다.

## 관련 문서

- [CISSP](README.md) — 도메인 목록과 맵 읽는 법
- [Security Operations in Practice](../../security-fundamentals/security-operations/security-operations-in-practice.md), [Business Continuity in Practice](../../security-fundamentals/business-continuity/business-continuity-in-practice.md), [Physical Security in Practice](../../security-fundamentals/physical-security/physical-security-in-practice.md)

## 출처

- ISC2, CISSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
