# Domain 3. Cloud Platform and Infrastructure Security

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional, NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, ISO=국제표준화기구

ISC2 CCSP 시험 Domain 3의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.
이 도메인은 **클라우드를 이루는 물리·가상 구성요소가 무엇이고 누가 운영하는지, 그 위에서 데이터센터와 테넌트 분리(Tenant Partitioning)를 어떻게 설계하는지, 위험을 어떻게 분석·처리하고 통제를 어디에 두며, 장애와 재해에서 어떻게 복구하는지**를 다룬다. 고객이 직접 볼 수 없는 사업자 계층은 보증 자료와 계약으로, 고객 계층은 설정과 시험으로 확인한다.
지식베이스에서는 구성요소와 관리 평면(Management Plane)을 [Cloud Security Fundamentals](../../cloud-security/fundamentals/README.md)가, 시설·설비를 [Physical Security](../../security-fundamentals/physical-security/README.md)가, 위험 평가(Risk Assessment)를 [Cloud Security Assessment](../../cloud-security/assessment/README.md)·[Threat Modeling](../../security-fundamentals/threat-modeling/README.md)이, 통제를 [IAM](../../cloud-security/iam/README.md)·[Cloud Network Security](../../cloud-security/network-security/README.md)·[Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md)가, 연속성과 복구를 [Business Continuity](../../security-fundamentals/business-continuity/README.md)가 다룬다.

---

## 1. 도메인 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["3.1 구성요소<br>물리·가상·관리 평면"] --> B["3.2 데이터센터 설계<br>논리·물리·환경"]
    A --> C["3.3 위험 분석<br>식별·분석·처리"]
    B --> C
    C --> D["3.4 보안 통제<br>보호·신원·감사"]
    C --> E["3.5 연속성·복구<br>전략·목표·계획"]
    D --> E
```

3.1에서 물리 환경·네트워크·연산·가상화·저장·관리 평면이 누구의 운영 영역인지 정하면, 3.2에서 그 구성요소를 담는 데이터센터와 테넌트 분리를 설계하고, 3.3에서 구성과 책임 분담에서 생기는 위험을 식별·분석해 처리 방법을 고른다. 처리 결과는 3.4의 물리·시스템·신원(Identity)·감사 통제와 3.5의 연속성·재해 복구(DR:Disaster Recovery) 전략·계획으로 구현된다. 감사 통제의 기록은 복구 시 증거와 재검토의 입력이 된다.
이 그림은 목표 사이의 관계를 설명하기 위한 모델이며, Outline이 정한 순서나 구조가 아니다.

## 2. 목표별 내용

### 3.1 Comprehend cloud infrastructure components

클라우드를 이루는 구성요소와 그 운영 주체를 이해하는 목표다. 퍼블릭 클라우드에서 물리 계층은 사업자가 운영하고 고객은 지역 선택과 보증 자료로만 다루며, 가상 네트워크·연산·저장의 설정은 고객이 한다. 모든 구성요소가 API로 제어되므로 관리 평면이 가장 중요한 공통 경계가 된다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.1.1 Physical environment | 퍼블릭 클라우드에서는 입지, 구축 방식(자체 건설·임차·코로케이션), 전원, 공조, 통신 경로, 출입 통제를 사업자가 설계·운영하며, 고객은 지역·가용 영역(Availability Zone) 설계에 대한 사업자 설명과 보증 자료의 물리·환경 통제 범위로 확인한다. 자체 데이터센터·코로케이션·퍼블릭 클라우드는 조직이 직접 통제하는 범위와 확인해야 하는 대상이 다르다(자체 데이터센터는 시설을 직접 통제하고, 코로케이션은 건물·설비를 사업자가, 케이지·랙·장비와 그 접근은 계약에 따라 고객이 맡는다) | [Cloud Infrastructure Components 3.1 물리 환경과 사업자 시설](../../cloud-security/fundamentals/cloud-infrastructure-components.md#31-물리-환경과-사업자-시설), [2.2 지역과 가용 영역](../../cloud-security/fundamentals/cloud-infrastructure-components.md#22-지역과-가용-영역) |
| 3.1.2 Network and communications | 물리 네트워크와 관리 통신은 사업자가, 가상 네트워크·인터넷 경계는 고객이 설정하고 사업자가 구현하며, 사설 연결은 고객·사업자·통신 사업자가 함께 맡는다. 가상 네트워크의 경계는 설정 값이라 규칙 한 줄로 내부 자원이 열릴 수 있고, 공인 주소(Public IP Address)를 쓴다고 트래픽이 반드시 공용 인터넷을 지나는 것은 아니며 사설 주소(Private IP Address)라고 자동으로 안전하지도 않다 | [Cloud Infrastructure Components 3.2 네트워크와 통신](../../cloud-security/fundamentals/cloud-infrastructure-components.md#32-네트워크와-통신), [Cloud Network Architecture](../../cloud-security/network-security/cloud-network-architecture.md), [Cloud Network Controls](../../cloud-security/network-security/cloud-network-controls.md) |
| 3.1.3 Compute | 가상 머신(VM:Virtual Machine), 전용 호스트·베어메탈, 컨테이너, 서버리스는 강도 순위가 아니라 서로 다른 격리 모델이며 고객이 관리하는 범위도 다르다. 짧게 생겼다 사라지는 임시 연산(Ephemeral Computing)은 로그를 밖으로 내보내고 생성 시점에 점검해야 흔적이 남는다. 인스턴스 메타데이터 서비스(IMDS:Instance Metadata Service)는 서버 측 요청 위조(SSRF:Server-Side Request Forgery) 취약점(Vulnerability)과 보호 부족이 겹치면 자격 증명(Credential)이 새는 공격 표면(Attack Surface)이 되어, 강화된 접근 방식과 워크로드 최소 권한(Least Privilege), 애플리케이션 방어를 함께 쓴다 | [Cloud Infrastructure Components 3.3 연산](../../cloud-security/fundamentals/cloud-infrastructure-components.md#33-연산), [Cloud Native Security](../../cloud-security/cloud-native/README.md) |
| 3.1.4 Virtualization | 하이퍼바이저는 구조에 따라 1형(하드웨어 위에서 직접 실행)과 2형(호스트 운영체제 위에서 실행)으로 나뉘지만 유형 명칭만으로 격리 수준이 정해지지는 않는다. 격리는 하이퍼바이저 취약점, 관리 계층 침해, 잘못된 가상 장치·가상 네트워크·게스트 도구(Guest Tools) 설정에서 깨질 수 있고, 공유 하드웨어의 부채널(Side Channel)은 특정 하드웨어·공유 조건에서 검토할 위험이다. 하드웨어 기반 보호(신뢰 부팅·원격 증명(Remote Attestation)·기밀 컴퓨팅(Confidential Computing))는 지원하는 위협 모델과 검증 주체(Verifier)를 확인해 쓴다 | [Virtualization Security 2.1 하이퍼바이저의 두 유형](../../cloud-security/fundamentals/virtualization-security.md#21-하이퍼바이저의-두-유형), [2.2 격리는 어디서 깨지는가](../../cloud-security/fundamentals/virtualization-security.md#22-격리는-어디서-깨지는가), [3.4 하드웨어 기반 보호](../../cloud-security/fundamentals/virtualization-security.md#34-하드웨어-기반-보호) |
| 3.1.5 Storage | 블록·파일·객체는 접근 방식에 따른 구분이고 임시·장기 보관은 수명과 접근 빈도에 따른 구분이다. 클라우드 저장소의 사고는 대부분 공개 설정과 원본과 다른 권한으로 남은 사본에서 생기며, 사업자 내부의 복제·배치는 고객이 직접 보지 못해 삭제와 매체 처리를 계약과 보증 자료로 확인한다 | [Cloud Infrastructure Components 3.4 저장](../../cloud-security/fundamentals/cloud-infrastructure-components.md#34-저장), [Cloud Storage Security](../../cloud-security/data-protection/cloud-storage-security.md) |
| 3.1.6 Management plane | 관리 평면은 자원을 만들고 바꾸고 지우는 관리 API와 콘솔로, 이 권한을 얻으면 데이터 평면(Data Plane)의 통제를 바꿀 수 있어 핵심 신뢰 경계(Trust Boundary)가 된다. 최고 권한 계정 보호, 장기 키 제거, 피싱 저항 인증(Phishing-resistant Authentication), 상시 특권(Standing Privileges) 제거, 조직 수준 상한 정책(적용 범위와 예외는 사업자·정책 유형마다 다름), 감사 로그의 분리 보관, 위험 작업의 삭제 보호(Deletion Protection)와 다중 승인(Multi-party Approval)을 겹쳐 쓴다 | [Management Plane Security 2.2 왜 핵심 신뢰 경계인가](../../cloud-security/fundamentals/management-plane-security.md#22-왜-핵심-신뢰-경계인가), [3.5 보호 원칙](../../cloud-security/fundamentals/management-plane-security.md#35-보호-원칙), [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md) |

### 3.2 Design a secure data center

데이터센터를 논리·물리·환경·복원력의 네 측면으로 설계하는 목표다. 퍼블릭 클라우드 고객은 시설을 직접 설계하지 않지만, 자체 데이터센터·프라이빗 클라우드를 운영하거나 코로케이션을 고를 때, 그리고 사업자의 설계를 평가할 때 같은 기준을 쓴다. 설계 등급이나 인증은 실제 운영 상태를 보장하지 않는다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.2.1 Logical design (e.g., tenant partitioning, access control) | 테넌트 분리는 계정·조직, 신원·접근, 가상화, 네트워크, 데이터의 여러 계층에서 겹쳐 나눠 한 계층이 깨져도 다른 계층이 막게 설계한다. 계정·구독·프로젝트는 자원·권한·정책·비용을 나누는 핵심 관리 경계지만 상위 조직 권한과 공유 연동이 있어 완전한 보안 격리를 보장하지 않는다. 직접 SaaS를 만들 때는 테넌트별 자원 분리와 공유 자원 위 테넌트 식별자 구분 등을 고르며, 공유 자원을 테넌트 식별자로 나눠 쓰는 구조에서는 애플리케이션의 테넌트 인가(Authorization)가 핵심 통제가 되지만, 데이터 저장소·캐시·검색 색인·메시지 대기열(Message Queue) 같은 하위 계층에서도 테넌트 구분을 강제한다 | [Cloud Infrastructure Components 3.5 테넌트 분리 설계](../../cloud-security/fundamentals/cloud-infrastructure-components.md#35-테넌트-분리-설계), [Management Plane Security 3.5 보호 원칙](../../cloud-security/fundamentals/management-plane-security.md#35-보호-원칙), [Access Control in Practice 3.3 클라우드](../../security-fundamentals/access-control/access-control-in-practice.md#33-클라우드) |
| 3.2.2 Physical design (e.g., location, buy or build) | 입지는 자연재해 위험, 기반 설비(전력 공급 경로·통신 사업자와 인입 경로의 다양성), 주변의 인위적 위험(Man-made Hazards), 비상 출동과 접근성을 보고 정하고, 구역 설계와 동선으로 공용 구역에서 서버실까지 단계적으로 통제를 강화한다. 직접 짓는 것(build)과 코로케이션·클라우드를 쓰는 것(buy)은 비용 문제만이 아니라 통제 범위와 확인 방법의 선택이며, buy에서는 시설 운영자의 보증 자료와 계약상 설비 수준을 확인한다 | [Site & Facility Design 3.1 입지 선정](../../security-fundamentals/physical-security/site-facility-design.md#31-입지-선정), [3.5 서버실과 데이터센터](../../security-fundamentals/physical-security/site-facility-design.md#35-서버실과-데이터센터), [Cloud Infrastructure Components 3.1 물리 환경과 사업자 시설](../../cloud-security/fundamentals/cloud-infrastructure-components.md#31-물리-환경과-사업자-시설) |
| 3.2.3 Environmental design (e.g., Heating, Ventilation, and Air Conditioning (HVAC), multi-vendor pathway connectivity) | 공조는 냉각 용량과 이중화(Redundancy), 랙 흡입구 기준의 온습도 감시, 정전 시 냉각 공백, 누수 감지로 설계한다. Outline의 multi-vendor pathway connectivity는 이 지식베이스에서 두 요소로 나눠 읽는다. 여러 통신 사업자로 한 사업자의 장애 의존을 줄이는 사업자 다양성(Carrier Diversity)과, 관로·건물 인입점(Building Entrance Facility)·통신실(Telecommunications Room)·케이블 경로를 분리하는 물리 경로 다양성(Physical Path Diversity)이다. 사업자가 달라도 같은 관로·인입점·중간 설비를 공유하면 공통 원인 장애가 남고, 경로가 달라도 같은 사업자나 상위 백본에 의존하면 사업자 장애에 함께 영향받으므로 두 다양성을 따로 확인한다 | [Power & Environmental Controls 3.5 공조와 온습도](../../security-fundamentals/physical-security/power-environmental-controls.md#35-공조와-온습도), [3.6 누수와 수해](../../security-fundamentals/physical-security/power-environmental-controls.md#36-누수와-수해), [Site & Facility Design 3.1 입지 선정](../../security-fundamentals/physical-security/site-facility-design.md#31-입지-선정), [Cloud Infrastructure Components 3.1 물리 환경과 사업자 시설](../../cloud-security/fundamentals/cloud-infrastructure-components.md#31-물리-환경과-사업자-시설) |
| 3.2.4 Design resilience (e.g., power, Heating, Ventilation, and Air Conditioning (HVAC), connectivity) | 복원력 설계의 핵심은 단일 실패 지점(SPOF:Single Point of Failure)을 없애는 것으로, 전원은 무정전 전원 장치(UPS:Uninterruptible Power Supply)·발전기·이중 급전(2N처럼 경로마다 전체 부하를 맡도록 설계했다면 A/B 각 경로가 단독으로 설계 부하를 감당하는가. 구성요소 하나를 여분으로 두는 N+1은 이와 다르다), 공조는 냉각 이중화, 연결은 분리된 경로로 이중화한다. 이중화된 설비도 같은 원인(공통 분전반, 같은 제어 시스템)에 함께 멈출 수 있어 공통 원인 고장을 전원 계통도·물리 경로 검토로 따로 점검하고, 경로별 부하 시험(Load Testing)과 장애 전환 시험(Failover Testing)으로 실제 능력을 확인한다. 클라우드 고객은 시설 단위 장애를 가용 영역·지역 분산과 복구 시험으로 대비한다 | [Power & Environmental Controls 2.2 이중화와 단일 실패 지점](../../security-fundamentals/physical-security/power-environmental-controls.md#22-이중화와-단일-실패-지점), [3.3 이중 급전과 전력 분배](../../security-fundamentals/physical-security/power-environmental-controls.md#33-이중-급전과-전력-분배), [Physical Security in Practice 3.2 데이터센터와 클라우드](../../security-fundamentals/physical-security/physical-security-in-practice.md#32-데이터센터와-클라우드), [Cloud Infrastructure Components 5.1 장애 영역](../../cloud-security/fundamentals/cloud-infrastructure-components.md#51-장애-영역) |

### 3.3 Analyze risks associated with cloud infrastructure and platforms

클라우드 인프라와 플랫폼의 위험을 식별·분석하고 처리 방법을 고르는 목표다. 위험마다 통제할 수 있는 주체(고객·사업자·공동)를 함께 적어야 고객이 할 일과 사업자에게 확인할 일이 나뉜다. 사업자 계층의 위험은 고객이 가능성을 낮출 수단이 제한적이어서 영향을 줄이는 처리와 보증 자료 확인으로 다룬다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.3.1 Risk assessment (e.g., identification, analysis) | 위험 식별은 자산 목록(Asset Inventory)과 데이터 흐름, 책임 분담 기록, 클라우드 위협 목록, 위협 모델, 설정 점검·취약점 평가(Vulnerability Assessment) 결과, 사업자 보증 자료, 계약 검토, 업무 영향 분석(BIA:Business Impact Analysis, 주로 업무 중요도와 복구 목표를 정하는 연속성 분석이지만 위험 식별의 입력으로도 씀)을 함께 써서 "무엇이 무엇 때문에 어떤 피해를" 형식으로 적는다. 분석은 가능성을 높이는 조건(장기 키·공개 자원·넓은 권한)과 영향을 키우는 조건(한 계정에 모인 환경·같은 계정의 백업)을 보고, 근거의 출처와 확신 정도를 함께 기록한다(*ISO/IEC 27005*는 위험 평가를 식별·분석·평가의 세 과정으로 본다) | [Cloud Risk Assessment 3.2 위험 식별](../../cloud-security/assessment/cloud-risk-assessment.md#32-위험-식별), [3.3 위험 분석](../../cloud-security/assessment/cloud-risk-assessment.md#33-위험-분석), [Risk Assessment](../../security-fundamentals/threat-modeling/risk-assessment.md) |
| 3.3.2 Cloud vulnerabilities, threats and attacks | 설정 오류(Misconfiguration) 악용, 자격 증명 탈취(Credential Theft)와 관리 평면 악용, 메타데이터 서비스 악용, 테넌트 경계 공격(Cross-tenant Attack), 자원 남용(Resource Abuse)과 서비스 거부(DoS:Denial of Service), 공급망(Supply Chain)과 제3자 경로가 대표 유형이며, 공격은 단일 취약점이나 자격 증명 탈취만으로도, 노출된 설정·과도한 권한·보호되지 않은 경로 같은 조건의 결합으로도 성립한다. 위협 유형은 위험 식별의 입력이고, 고객이 크게 줄일 수 있는 위험과 직접 없애지 못해 잔여 위험(Residual Risk)으로 다룰 부분을 나눈다. 직접 통제하기 어려운 위험도 계약·보증 자료·모니터링으로 관리할 책임은 고객에게 남는다 | [Cloud Threats & Risks 2.1 클라우드 고유 위험](../../cloud-security/fundamentals/cloud-threats-risks.md#21-클라우드-고유-위험), [3. 공격 유형과 시나리오](../../cloud-security/fundamentals/cloud-threats-risks.md#3-공격-유형과-시나리오-attack-scenario), [6.2 위험 평가의 입력으로 쓰기](../../cloud-security/fundamentals/cloud-threats-risks.md#62-위험-평가의-입력으로-쓰기) |
| 3.3.3 Risk treatment strategies | 회피, 감소, 공유, 전가, 수용(Avoid, Mitigate, Share, Transfer, Accept)이 흔히 쓰는 구분이며 표준마다 이름과 묶는 방식이 다르다(*NIST SP 800-39*는 위험 책임의 일부를 나누는 공유와 전체를 넘기는 전가를 별도 대응 유형(Risk Response Types)으로 두고, *ISO/IEC 27005*는 전가를 공유의 한 형태로 본다). 관리형 서비스(Managed Service)나 보험·계약으로 운영 책임이나 금전적 결과를 나누거나 넘겨도 사고 가능성과 피해 자체는 줄지 않고 고객의 통제 영역은 남으며, 법률이 특정 조직에 부과한 의무도 계약으로 자동 소멸하지 않는다. 출구 계획·다중 지역(Multi-Region)·계약 조항·고객 측 통제는 각각 한계가 있고, 남은 위험은 위험 소유자(Risk Owner)가 근거·기간·재검토 조건과 함께 승인한다 | [Cloud Risk Assessment 3.4 위험 처리 전략](../../cloud-security/assessment/cloud-risk-assessment.md#34-위험-처리-전략), [3.5 잔여 위험과 수용](../../cloud-security/assessment/cloud-risk-assessment.md#35-잔여-위험과-수용), [Risk Treatment](../../security-fundamentals/threat-modeling/risk-treatment.md) |

### 3.4 Plan and implementation of security controls

위험 처리 결과를 물리·시스템·신원·감사 통제로 구현하는 목표다. 퍼블릭 클라우드에서는 물리 통제를 사업자가 하고 고객은 보증 자료로 확인하지만, 시스템·신원·감사 통제의 상당 부분은 고객의 설정에 달려 있다. 통제는 하나로 충분하지 않아 여러 층으로 겹쳐 둔다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.4.1 Physical and environmental protection (e.g., on-premises) | 자체 데이터센터나 프라이빗 클라우드처럼 조직이 시설을 운영하면 외곽 통제(Perimeter Controls), 출입 통제 시스템과 출입 자격 증명, 뒤따라 들어오기(Tailgating) 방지, 방문자 관리, 침입 탐지와 영상 감시, 전원·공조·누수·화재 설비, 장비 반입·반출 기록을 직접 갖춘다. 퍼블릭 클라우드 고객은 사업자 시설에 들어가지 않으므로 보증 보고서(Assurance Report)의 범위·기간·예외·하위 서비스 제공자(Subservice Organizations)를 읽고, 코로케이션에서는 케이지 출입과 기록 제공 범위를 계약으로 정한다 | [Perimeter & Internal Controls](../../security-fundamentals/physical-security/perimeter-internal-controls.md), [Power & Environmental Controls](../../security-fundamentals/physical-security/power-environmental-controls.md), [Physical Security in Practice 3.2 데이터센터와 클라우드](../../security-fundamentals/physical-security/physical-security-in-practice.md#32-데이터센터와-클라우드) |
| 3.4.2 System, storage and communication protection | 시스템은 기준 이미지·강화·패치와 관리 평면 보호로, 저장소는 공개 차단·최소 권한·사설 접근·사본 통제와 저장 시 암호화(Encryption at Rest)로, 통신은 가상 네트워크 분리(Network Segmentation)·접근 규칙·전송 중 암호화(Encryption in Transit)·사설 연결로 보호한다. 각 통제는 지원하는 서비스와 설정 범위에서만 작동하므로 한 층만으로 안전하다고 단정하지 않는다 | [Cloud Secure Configuration 3.2 보안 위생](../../cloud-security/posture-compliance/cloud-secure-configuration.md#32-보안-위생), [Cloud Storage Security 3.2 공개 설정과 접근 경로](../../cloud-security/data-protection/cloud-storage-security.md#32-공개-설정과-접근-경로), [Cloud Encryption & Key Management 3.1 암호화를 적용하는 위치](../../cloud-security/data-protection/cloud-encryption-key-management.md#31-암호화를-적용하는-위치), [3.7 전송 중 암호화](../../cloud-security/data-protection/cloud-encryption-key-management.md#37-전송-중-암호화), [Cloud Network Controls](../../cloud-security/network-security/cloud-network-controls.md) |
| 3.4.3 Identification, authentication and authorization in cloud environments | 요청은 고유 식별자로 요청자를 식별하고, 자격 증명으로 인증한 뒤, 신원·자원·조직 정책을 모아 평가해 인가하며, 인증 실패·정책 거부·자원 접근 같은 이벤트는 각 단계에서 기록될 수 있다. 대표적인 구성 공백은 공용 계정, 콘솔에만 다중 인증(MFA:Multi-Factor Authentication)을 걸고 장기 키는 그대로 둔 구성, 정책 하나만 보고 실제 허용 범위를 놓치는 판단이다. 강한 인증을 거친 신원도 정책이 넓으면 할 수 있는 일이 넓으므로 인증과 인가를 따로 본다 | [Cloud IAM Fundamentals 2.2 요청 하나가 처리되는 흐름](../../cloud-security/iam/cloud-iam-fundamentals.md#22-요청-하나가-처리되는-흐름), [3.5 정책 평가 논리](../../cloud-security/iam/cloud-iam-fundamentals.md#35-정책-평가-논리), [Cloud Federation & Workload Identity](../../cloud-security/iam/cloud-federation-workload-identity.md) |
| 3.4.4 Audit mechanisms (e.g., log collection, correlation, packet capture) | 기록 수집은 켜지 않은 기록을 사후에 만들 수 없어 출처 목록을 먼저 정하고, 상관분석(Correlation)은 신원 공급자(IdP:Identity Provider) 로그인 → 역할 수임(Role Assumption) → 관리 작업 → 데이터 접근을 신원·세션·요청 식별자로 잇는다. 패킷 수집(Packet Capture)은 사업자가 지원하는 트래픽 미러링(Traffic Mirroring)이나 에이전트로 하며 지원 자원 유형에 제약이 있고 서버리스·관리형 서비스에서는 어려울 수 있다. 흐름 기록(Flow Log)·패킷 미러링·감사 기록(Audit Log)은 서로 다른 기록이므로 흐름 기록으로 범위를 좁힌 뒤 필요한 구간에 패킷 수집을 한정한다 | [Cloud Logging & Monitoring 3.6 감사 수단: 상관분석과 패킷 수집](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#36-감사-수단-상관분석과-패킷-수집), [3.4 중앙 수집](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#34-중앙-수집) |

### 3.5 Plan Business Continuity (BC) and Disaster Recovery (DR)

업무 요구에서 복구 목표를 정하고 전략·계획·시험으로 실제 복구 능력을 만드는 목표다. 클라우드에서는 사업자가 계약된 범위의 기반을, 고객이 자기 구성·데이터·계정과 업무 복구 전략(Recovery Strategy)을 맡으며, 여러 가용 영역·지역 배치만으로 구성 오류나 계정 침해는 해결되지 않는다. 계획은 시험해야 실제 능력을 안다.

| 세부 목표 | 핵심 내용 | 관련 문서 |
|---|---|---|
| 3.5.1 Business Continuity (BC) / Disaster Recovery (DR) strategy | 전략은 업무 영향 분석의 목표·등급·필요 자원에서 후보를 모아 목표 충족, 비용, 주 환경과 같은 원인에 함께 당하지 않는지, 대체 환경에도 신원·키·네트워크·인력이 있는지로 비교해 고르고 남는 위험과 함께 승인받는다. 대체 시설(Alternate Site)은 준비 정도에 따라 나뉘며(*NIST SP 800-34 Rev. 1*은 Cold·Warm·Hot을 대표 유형으로, Mobile·Mirrored를 변형으로 설명하고, Mirrored의 높은 가용성도 무중단·무손실 보장을 뜻하지는 않는다), 클라우드에서는 사업자들이 백업·복원부터 여러 지역 동시 운영(Multi-site Active-Active)까지 비용과 복구 시간에 따라 단계를 나눈 전략 패턴을 쓴다(이름과 세부는 사업자마다 다름). 백업은 운영 계정과 분리된 계정·지역에 두고 삭제 방지와 복원 시험을 한다 | [Recovery Strategies 2.2 전략을 고르는 기준](../../security-fundamentals/business-continuity/recovery-strategies.md#22-전략을-고르는-기준), [3.3 대체 시설](../../security-fundamentals/business-continuity/recovery-strategies.md#33-대체-시설), [Business Continuity in Practice 3.2 Cloud](../../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud), [Cloud Backup, Archive & Retention 3.2 백업 분리](../../cloud-security/data-protection/cloud-backup-archive-retention.md#32-백업-분리) |
| 3.5.2 Business requirements (e.g., Recovery Time Objective (RTO), Recovery Point Objective (RPO), recovery service level) | RTO는 시스템 자원을 복구해야 하는 목표 시간이고 RPO는 데이터를 복구해야 하는 기준 시점(허용 데이터 손실을 시간으로 표현한 값)이며, 둘 다 기술이 아니라 업무가 업무 영향 분석으로 정한다. Outline의 recovery service level은 Outline이 따로 정의하지 않아, 이 지식베이스는 복구 기간에 제공해야 하는 기능·용량·성능 같은 서비스 수준 요구(축소 운영(Degraded-mode Operation)으로 어디까지 서비스할 것인가)로 읽는다. 랜섬웨어에서는 실제 복구 지점이 가장 최근 백업이 아니라 무결성(Integrity)과 안전성이 검증된 가장 최근의 복구 가능 시점이 되고 복원한 환경의 자격 증명·설정·연결 경로·악성 지속성(Persistence)도 다시 확인하며, 사업자 SLA(Service Level Agreement)의 가용성(Availability) 수치와 재해 복구 보장 범위는 다르다 | [Resilience & Recovery 2.3 목표 시간과 목표 시점](../../security-fundamentals/security-architecture/resilience-recovery.md#23-목표-시간과-목표-시점), [Business Impact Analysis 3.4 중단 한계와 복구 목표 도출](../../security-fundamentals/business-continuity/business-impact-analysis.md#34-중단-한계와-복구-목표-도출) |
| 3.5.3 Creation, implementation and testing of plan | 계획에는 구성, 발동과 선언(Activation and Disaster Declaration), 대응 조직과 인원, 소통, 피해 평가(Damage Assessment), 복구와 원래 환경으로의 복귀(Reconstitution, Failback), 교육, 교훈과 유지 관리를 담고, 클라우드에서는 관리 콘솔·신원 서비스·DNS(Domain Name System)·키 관리 서비스(KMS:Key Management Service)가 멈추거나 침해됐을 때 전환 작업을 할 독립 경로(비상 관리자 계정(Break-glass Administrator Account)·사전 준비한 자동화·별도 연락망)를 넣는다. 시험은 문서 검토, 토론형 훈련(Tabletop Exercise), 모의 훈련(기능 훈련), 병행 시험(Parallel Test), 전면 중단 시험(Full Interruption Test) 등으로 구성할 수 있고, 현실성과 운영 영향은 방법뿐 아니라 범위에 따라 달라지므로 고정된 순서나 표준이 정한 단계로 보지 않는다. 보통 영향이 작은 방법에서 빈틈을 고친 뒤 범위를 넓힌다. 다른 지역으로의 전환과 복귀를 정기적으로 시험해 측정 복구 시간과 데이터 손실을 기록한다 | [BC & DR Plans 3.1 계획의 구성](../../security-fundamentals/business-continuity/bc-dr-plans.md#31-계획의-구성), [3.6 복구와 원래 환경으로의 복귀](../../security-fundamentals/business-continuity/bc-dr-plans.md#36-복구와-원래-환경으로의-복귀), [BC & DR Testing & Exercises 3.1 시험 방법의 분류](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#31-시험-방법의-분류), [3.2 방법별 특징](../../security-fundamentals/business-continuity/bc-dr-testing-exercises.md#32-방법별-특징) |

## 3. 다른 도메인과의 연결

세부 번호(예: 3.1.1, 3.5.3)는 이 지식베이스의 편의 번호이며, 공식 Outline의 번호는 목표(N.M)까지다. 아래 연결은 현행판 Outline(2026-08-01 시행) 기준이며, 직접 연계와 보충 연계를 함께 싣는다.

| 이 도메인 | 연결 도메인 | 연결되는 내용 |
|---|---|---|
| 3.1 구성요소 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.1 클라우드 개념, 1.3 보안 개념 | 구성 기술과 가상화·네트워크 보안 개념 |
| 3.1.5 저장 | [Domain 2](domain-2-cloud-data-security.md) 2.2 저장 구조, 2.3 데이터 보안 기술, 2.7 보존·삭제·보관 | 저장소 유형별 위협과 사본, 암호화와 보존·삭제 |
| 3.1.6 관리 평면 | [Domain 5](domain-5-cloud-security-operations.md) 5.1 인프라 구축, 5.2 인프라 운영 | 관리 도구 설치·운영과 접근 통제 |
| 3.2.1 논리 설계 | [Domain 4](domain-4-cloud-application-security.md) 4.7 IAM 설계, [Domain 2](domain-2-cloud-data-security.md) 2.2 저장 구조, 2.5 데이터 분류(Data Classification) | 테넌트 분리와 접근 통제, 데이터 계층의 테넌트 구분과 분류 태그 기반 정책 |
| 3.2.2~3.2.4 물리·환경·복원력 설계 | [Domain 5](domain-5-cloud-security-operations.md) 5.1 인프라 구축, 5.2 인프라 운영 | 물리·논리 인프라 구축, 설비 감시·유지보수 |
| 3.3 위험 분석 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.2 참조 아키텍처, [Domain 6](domain-6-legal-risk-and-compliance.md) 6.4 전사 위험 관리(Enterprise Risk Management), 6.5 외부 위탁·계약 | 배포 형태별 위험, 위험 관리 체계와 수용, 사업자 의존 위험의 계약 관리 |
| 3.3.3 위험 처리 | [Domain 6](domain-6-legal-risk-and-compliance.md) 6.4 전사 위험 관리, 6.5 외부 위탁·계약 | 위험 처리 결정과 수용, 계약 조항과 출구 계획 |
| 3.4.1 물리 보호 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.5 사업자 평가 | 보증 자료로 확인하는 사업자 시설 통제 |
| 3.4.2 시스템·저장·통신 보호 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.3 보안 개념, [Domain 2](domain-2-cloud-data-security.md) 2.3 데이터 보안 기술, [Domain 5](domain-5-cloud-security-operations.md) 5.2 인프라 운영 | 네트워크 보안 개념, 암호화·키 관리와 설정 기준선(Baseline) 운영 |
| 3.4.3 식별·인증·인가 | [Domain 4](domain-4-cloud-application-security.md) 4.7 IAM 설계 | 연합·서비스 신원(Service Identity)·정책 평가 |
| 3.4.4 감사 수단 | [Domain 2](domain-2-cloud-data-security.md) 2.8 데이터 이벤트 감사, [Domain 5](domain-5-cloud-security-operations.md) 5.4 디지털 포렌식(Digital Forensics), 5.6 보안 운영 | 기록 수집·상관분석과 증거 |
| 3.5 연속성·복구 | [Domain 1](domain-1-cloud-concepts-architecture-and-design.md) 1.4 설계 원칙, [Domain 2](domain-2-cloud-data-security.md) 2.7 보존·삭제·보관, [Domain 5](domain-5-cloud-security-operations.md) 5.2 인프라 운영 | 클라우드 BC·DR 설계와 업무 영향 분석, 백업 보존, 백업·복원·가용성 운영 |
| 3.5.3 계획과 시험 | [Domain 5](domain-5-cloud-security-operations.md) 5.5 관련자 소통(Communication with Relevant Parties), 5.6 보안 운영 | 사업자 통지·고객 소통, 사고 대응(Incident Response)과의 연계 |

## 4. 커버리지

| 목표 | 세부 목표 수 | 지식베이스 문서 연결 | 이 페이지에서 설명 | 작성 예정 |
|---|---:|---:|---:|---:|
| 3.1 | 6 | 6 | 0 | 0 |
| 3.2 | 4 | 4 | 0 | 0 |
| 3.3 | 3 | 3 | 0 | 0 |
| 3.4 | 4 | 4 | 0 | 0 |
| 3.5 | 3 | 3 | 0 | 0 |
| 합계 | 20 | 20 | 0 | 0 |

모든 세부 목표가 지식베이스 문서로 연결된다. 이전에 목표 단위로만 연결되어 있던 3.1.1, 3.1.3, 3.2.1, 3.5.1~3.5.3은 해당 문서의 절로 연결했다. Outline의 multi-vendor pathway connectivity와 recovery service level은 이 페이지에서 뜻을 정한 뒤 가장 가까운 문서의 절로 연결했다.

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법
- [Cloud Security Fundamentals](../../cloud-security/fundamentals/README.md), [Physical Security](../../security-fundamentals/physical-security/README.md), [Business Continuity](../../security-fundamentals/business-continuity/README.md)

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 설명과 문서 연결은 이 지식베이스가 직접 작성했다.
