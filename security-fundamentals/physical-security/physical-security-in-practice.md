# Physical Security in Practice

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구·국제전기기술위원회

앞선 01~07 문서의 물리 보안 개념을 **사무실, 데이터센터와 클라우드, 5G 기지국과 엣지 사이트, AI 연산 시설**에 적용하고, 물리 보안을 점검하는 순서를 정리한다. 새 개념을 더하지 않고 앞 문서를 실제 환경에 잇는 연결 지도다.

> 이 문서의 환경별 비교와 점검 질문은 일반적인 위험 특성과 적용 방향을 설명하기 위한 것이다. 시설의 규모·운영 방식·자산 중요도·위험 평가(Risk Assessment)에 따라 적용 수준은 달라지며, 각 질문이 모든 환경에 같은 표준상 의무를 뜻하지는 않는다. 실제 설계와 운영은 적용 법규, 관련 표준, 시설의 위험 평가, 조직의 보안 정책(Security Policy)을 함께 고려한다.

## 1. 개요 (What)

물리 보안을 실무에 적용한다는 것은 **그 환경에서 무엇이 가장 중요하고, 누가 어디까지 들어올 수 있으며, 설비가 멈추면 어떻게 되고, 그 통제가 실제로 동작하는지**를 차례로 묻는 일이다.

도시의 건물 점검에 비유하면, 같은 소방 점검이라도 사무실 빌딩, 병원, 변전소, 무인 중계소는 보는 곳이 다르다. 사무실은 사람이 많고 출입이 잦으며, 변전소는 설비가 핵심이고, 무인 중계소는 사람이 없어 누가 왔는지를 원격으로 알아야 한다. 원리는 같고 우선순위가 다르다.

| 질문 | 문서 |
|------|------|
| 무엇을 무엇으로부터 지키고, 통제는 어떻게 작용하는가? | [Physical Security Fundamentals](physical-security-fundamentals.md) |
| 시설을 어디에, 어떤 구조로 두는가? | [Site & Facility Design](site-facility-design.md) |
| 누가 어디까지 들어오는가? | [Perimeter & Internal Controls](perimeter-internal-controls.md) |
| 전원과 냉각이 멈추면 어떻게 되는가? | [Power & Environmental Controls](power-environmental-controls.md) |
| 불을 어떻게 막고, 알고, 끄는가? | [Fire Protection](fire-protection.md) |
| 비상·위협 상황에서 사람을 어떻게 지키는가? | [Personnel Safety & Emergency Management](personnel-safety-emergency.md) |
| 통제가 계속 동작하는가? | [Physical Security Operations](physical-security-operations.md) |

## 2. 배경 / 원리 (Why & How)

### 2.1 환경마다 달라지는 우선순위

| 환경 | 사람 | 출입 | 설비 의존 | 현장 대응 | 주된 질문 |
|------|------|------|------|------|------|
| 사무실 | 많음 | 잦음, 방문자 많음 | 낮음~중간(규모·업무 중요도에 따라 높을 수 있음) | 현장 인력 대응 | 사람과 출입이 섞이는 곳에서 정보·단말을 어떻게 지키는가 |
| 데이터센터 | 시설 규모 대비 적은 편 | 적고 통제됨 | 매우 높음 | 상주 인력 또는 원격 관제·출동 | 설비가 멈추지 않고, 출입이 모두 기록되는가 |
| 클라우드(고객 관점) | 고객 인력의 시설 상주 없음 | 퍼블릭 클라우드에서는 일반적으로 고객이 사업자 시설에 직접 출입하지 않음 | 사업자 인프라와 서비스에 의존 | 사업자 대응 체계에 의존 | 사업자 통제를 무엇으로 확인하고, 고객 책임은 어디까지인가 |
| 5G 기지국·엣지 사이트 | 없거나 적음 | 드묾, 외부 작업자 중심 | 높음 | 원격 관제 중심, 현장 출동은 늦어질 수 있음 | 누가 왔는지 원격으로 알고, 장비가 스스로 보호·복구할 수 있는가 |
| AI 연산 시설 | 시설 규모와 운영 형태에 따라 다름 | 통제됨 | 전력·냉각 의존이 매우 높을 수 있음 | 상주 또는 원격 관제·출동 | 설비 용량과 고가치 자산(장비·모델·데이터)의 유출을 어떻게 막는가. 매체·장비 반출뿐 아니라 네트워크를 통한 유출도 함께 본다 |

- 이 표는 환경별 일반적인 경향이며, 실제 특성은 시설 규모·운영 방식·위험 평가에 따라 다르다. 코로케이션·전용 시설처럼 고객이 시설에 들어가는 형태는 클라우드 행이 아니라 데이터센터 행에 가깝다. 사무실 안의 서버실은 데이터센터의 성격을, 고객 구내의 엣지 서버는 사무실과 엣지 사이트의 성격을 함께 갖는다.
- 인명 안전은 모든 환경에서 최우선이다 → [Physical Security Fundamentals 2.1 인명 안전이 먼저다](physical-security-fundamentals.md#21-인명-안전이-먼저다)

### 2.2 점검을 묶는 다섯 질문

| 묶음 | 질문 | 주로 보는 문서 |
|------|------|------|
| 위험 | 무엇이 가장 중요하고, 어떤 위협이 현실적인가? | [01](physical-security-fundamentals.md), [02](site-facility-design.md) |
| 경계 | 모든 진입·우회 경로가 식별되고, 자산 중요도에 맞는 수준으로 통제되는가? | [02](site-facility-design.md), [03](perimeter-internal-controls.md) |
| 설비 | 전원·냉각·화재 대비가 한 지점의 고장으로 무너지지 않는가? | [04](power-environmental-controls.md), [05](fire-protection.md) |
| 사람 | 비상시 사람이 안전하게 나가고, 위협 상황에서 보호되는가? | [03](perimeter-internal-controls.md), [06](personnel-safety-emergency.md) |
| 운영 | 기록·경보·권한·시험이 실제로 돌아가는가? | [07](physical-security-operations.md) |

## 3. 상세 (Details)

### 3.1 사무실

| 점검 대상 | 확인할 것 | 문서 |
|------|------|------|
| 출입 | 직원·방문자 구분, 방문자 동행, 뒤따라 들어오기(Tailgating) 방지, 퇴사자 카드 회수 | [03 3.3](perimeter-internal-controls.md#33-보안-출입실과-뒤따라-들어오기-방지), [03 3.4](perimeter-internal-controls.md#34-방문자-관리), [07 3.3](physical-security-operations.md#33-출입-수단의-발급변경회수) |
| 근무 구역 | 클린 데스크·화면 잠금, 출력물 회수, 화면 노출 | [03 3.8](perimeter-internal-controls.md#38-근무-구역-보안) |
| 서버실·배선실 | 전용 공간, 잠금과 출입 기록, 창·천장 위·물 배관 | [02 3.4](site-facility-design.md#34-배선실과-중간-분배-시설), [02 3.5](site-facility-design.md#35-서버실과-데이터센터) |
| 설비 | 서버실 전용 공조, 무정전 전원 장치(UPS:Uninterruptible Power Supply)의 배터리 상태, 정전 시 안전 종료 | [04 3.2](power-environmental-controls.md#32-무정전-전원-장치와-발전기), [04 3.5](power-environmental-controls.md#35-공조와-온습도) |
| 비상 | 대피 계획과 훈련, 방문자 포함 인원 확인 | [06 3.1](personnel-safety-emergency.md#31-비상-계획과-역할), [06 3.3](personnel-safety-emergency.md#33-인원-확인과-비상-연락) |
| 공용 건물 | 건물 관리 주체와의 책임 분담, 공용 설비실 출입 | [07 3.7](physical-security-operations.md#37-공동-사용-시설과-시설-공급자) |

- 사무실의 물리 보안은 사람의 습관에 많이 의존한다. 통제를 둔 것만큼 순회 점검과 교육이 중요하다 → [07 3.1](physical-security-operations.md#31-출입-기록-검토와-이상-징후)
- 원격 근무와 출장 단말은 사무실 밖의 물리 보안이다 → [06 3.6](personnel-safety-emergency.md#36-출장여행-중-보안)

### 3.2 데이터센터와 클라우드

| 점검 대상 | 확인할 것 | 문서 |
|------|------|------|
| 입지·구조 | 재해 위험, 전원·통신 인입 경로, 보안 구역의 벽 구조 | [02 3.1](site-facility-design.md#31-입지-선정), [02 3.3](site-facility-design.md#33-건물-구조의-약점) |
| 출입 | 보안 출입실(Access Control Vestibule, Mantrap), 다중 인증(MFA:Multi-Factor Authentication), 모든 출입 기록, 케이지·랙 잠금 | [03 3.2](perimeter-internal-controls.md#32-출입-통제-시스템과-출입-자격-증명), [03 3.3](perimeter-internal-controls.md#33-보안-출입실과-뒤따라-들어오기-방지) |
| 전원 | A/B 경로의 단일 경로 감당 능력, 공통 원인 고장(Common Cause Failure), 발전기 부하 시험 | [04 2.2](power-environmental-controls.md#22-이중화와-단일-실패-지점), [04 3.3](power-environmental-controls.md#33-이중-급전과-전력-분배) |
| 냉각 | 랙 흡입구 온도, 정전 시 냉각 공백, 누수 감지 | [04 3.5](power-environmental-controls.md#35-공조와-온습도), [04 3.6](power-environmental-controls.md#36-누수와-수해) |
| 화재 | 공기 흐름을 고려한 감지기 배치, 준비작동식·가스계 설비, 공간 기밀 | [05 3.2](fire-protection.md#32-감지기와-경보), [05 3.5](fire-protection.md#35-가스계-소화-설비와-사람의-안전) |
| 운영 | 통합 시험(Integrated Systems Test), 장비 반입·반출 기록, 유지보수 작업 승인 | [07 3.4](physical-security-operations.md#34-설비-점검유지보수시험) |

- **퍼블릭 클라우드 고객은 일반적으로 사업자 시설에 직접 들어가지 않는다.** 사업자의 물리 통제는 감사 보고서·인증 같은 보증 자료로 확인하며, 보고서의 평가 범위·기간·제외 항목·하위 서비스 제공자(Subservice Organization)·고객 측 보완 통제를 함께 읽는다. 시설·지역 단위 장애에는 가용 영역(Availability Zone)과 지역을 활용한 이중화·백업·복구를 설계하고, 실제로 복구되는지 시험한다. 영역을 나누는 것만으로 장애가 자동으로 막히지는 않는다 → [Compliance & Audit](../governance-risk-compliance/compliance-audit.md), [Cloud Security](../../cloud-security/README.md)
- **코로케이션은 책임을 나눈다.** 케이지 출입 승인·회수, 출입 기록과 영상의 보존·제공 범위, 사고 통지, 고객 장비의 반입·반출, 계약 종료 시 장비 반환·데이터 삭제·폐기 책임, 사고 시 고객의 조사 참여와 증거 확보, 하위 서비스 제공자·외주 인력의 출입 통제 책임을 계약으로 정한다 → [07 3.7](physical-security-operations.md#37-공동-사용-시설과-시설-공급자)
- 설계 등급이나 인증은 실제 운영 상태를 보장하지 않는다 → [02 5.1](site-facility-design.md#51-데이터센터-기준과-등급-체계)

### 3.3 5G 기지국과 엣지 사이트

| 점검 대상 | 확인할 것 | 문서 |
|------|------|------|
| 설치 환경 | 옥외 함체·무인 국사·통신사 국사·고객 구내 등 유형별 위험 | [02 3.1](site-facility-design.md#31-입지-선정) |
| 접근 | 함체 잠금, 개방 감지, 현장 작업자의 출입 승인과 기록 | [03 3.5](perimeter-internal-controls.md#35-잠금장치와-열쇠-관리), [07 3.3](physical-security-operations.md#33-출입-수단의-발급변경회수) |
| 시간 관계 | 원격지라 대응이 늦을 때 탐지를 앞당기고 장비 쪽 보호를 강화하는가 | [01 3.3](physical-security-fundamentals.md#33-탐지지연대응의-시간-관계) |
| 장비 보호 | 물리 접근이 콘솔·저장 매체·키로 이어지지 않게 하는 기술적 보호 | [01 2.2](physical-security-fundamentals.md#22-물리-접근은-논리-통제를-우회한다) |
| 전원·환경 | 배터리·발전기, 함체 온도, 배터리 화재 위험 | [04 3.2](power-environmental-controls.md#32-무정전-전원-장치와-발전기), [05 3.1](fire-protection.md#31-화재-예방) |
| 작업자 안전 | 혼자 작업·현장 작업의 연락 확인 | [06 3.7](personnel-safety-emergency.md#37-근무자-안전) |

- 무인 사이트는 현장 인력이 없거나 적어 현장 대응 시간이 길어질 수 있다. 그래서 원격 감시와 경보, 침입을 늦추는 물리적 보호, 장비 자체의 도난·변조 방지, 장애 후 안전한 복구 기능을 함께 설계하고, 탐지 이후 확보되는 지연 시간이 예상 대응 시간보다 충분히 긴지를 위험과 운영 여건으로 평가한다 → [Physical Security Fundamentals 3.3](physical-security-fundamentals.md#33-탐지지연대응의-시간-관계)
- 기지국과 RAN(Radio Access Network) 장비의 위협과 표준 보안 기능은 [5G Security](../../5g-security/README.md)에 있다.

### 3.4 AI 연산 시설

| 점검 대상 | 확인할 것 | 문서 |
|------|------|------|
| 전력·냉각 용량 | 고밀도 연산 장비의 전력·냉각 여유, 확장 계획 | [04 3.3](power-environmental-controls.md#33-이중-급전과-전력-분배), [04 3.5](power-environmental-controls.md#35-공조와-온습도) |
| 액체 냉각 | 냉각수 누수 감지와 차단, 냉각수 공급 이중화 | [04 3.6](power-environmental-controls.md#36-누수와-수해) |
| 화재 | 대용량 배터리·고밀도 장비의 화재 위험, 통로 밀폐(Aisle Containment) 안쪽 감지 | [05 3.1](fire-protection.md#31-화재-예방), [05 3.2](fire-protection.md#32-감지기와-경보) |
| 고가치 자산 | 모델 가중치(Weight)·학습 데이터(Training Data) 매체의 반출 기록과 폐기 | [02 3.6](site-facility-design.md#36-매체-보관-시설), [07 3.4](physical-security-operations.md#34-설비-점검유지보수시험) |
| 출입 | 연산 구역의 출입 제한과 기록 | [03 3.2](perimeter-internal-controls.md#32-출입-통제-시스템과-출입-자격-증명) |

- 연산 장비가 클라우드에 있으면 3.2의 클라우드 관점이 적용되고, 자체 시설이면 데이터센터 관점이 적용된다.
- AI 플랫폼과 인프라 보안은 [AI Security](../../ai-security/README.md)에서 다룬다.

### 3.5 점검 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1 범위·승인"] --> B["2 자료 검토"]
    B --> C["3 현장 확인"]
    C --> D["4 기록 대조"]
    D --> E["5 시험"]
    E --> F["6 발견사항"]
    F --> G["7 재점검"]
```

텍스트 설명: 범위와 승인을 정한 뒤 도면·계획·기록 같은 자료를 검토하고, 현장에서 구조와 통제를 직접 확인한다. 출입·경보·점검 기록을 서로 대조하고, 필요하면 설비 시험이나 승인된 침투 시험(Penetration Testing)을 한다. 발견사항을 근거와 판단으로 나눠 정리하고, 조치 후 다시 확인한다. 이 순서는 설명용이며 조직과 점검 목적에 따라 바뀐다.

| 단계 | 하는 일 | 문서 |
|------|------|------|
| 1 범위·승인 | 대상 시설·구역, 공용 건물·제3자 자산 포함 여부, 현장 출입 승인, 안전 제한 | [07 3.5](physical-security-operations.md#35-승인된-물리-침투-시험) |
| 2 자료 검토 | 위험 평가(Risk Assessment), 구역 도면, 전원 단선도(Single-line Diagram), 비상 계획, 계약·보증 보고서(Assurance Report) | [01](physical-security-fundamentals.md), [02](site-facility-design.md), [04](power-environmental-controls.md), [06](personnel-safety-emergency.md), [07](physical-security-operations.md) |
| 3 현장 확인 | 진입 경로(천장 위·이중 마루(Raised Floor)·적재장(Loading Dock)·비상구), 잠금·센서·카메라, 설비 상태 | [02](site-facility-design.md), [03](perimeter-internal-controls.md), [04](power-environmental-controls.md), [05](fire-protection.md) |
| 4 기록 대조 | 권한 목록과 인사 기록, 출입 기록과 영상, 경보 처리 기록, 점검·시험 기록 | [07](physical-security-operations.md) |
| 5 시험 | 설비 시험·통합 시험, 승인된 물리 침투 시험 | [04](power-environmental-controls.md), [07](physical-security-operations.md) |
| 6 발견사항 | 근거(본 것·기록)와 판단(위험·영향 가능성)을 나눠 기록, 권고 | — |
| 7 재점검 | 조치 결과 확인, 같은 경로가 막혔는지 확인 | [07](physical-security-operations.md) |

- 현장 확인은 인명 안전을 우선하고 시설 담당의 승인과 안전 절차에 따라 한다. 동행만으로 안전이 보장되지는 않는다. 가스계 소화 구역은 약제 방출 여부와 내부 공기 상태를 확인한 뒤 들어가고, 고압 전기실은 자격과 권한이 있는 인원의 통제 아래 접근하며, 배터리실은 환기·가스·전기·화학적 위험을 확인하고 필요한 보호 조치를 한다.
- 점검 중 얻은 영상·출입 기록·직원 정보는 필요한 범위만 쓰고 보고서 접근을 제한한다.

### 3.6 발견사항 정리 예

아래는 설명을 위한 가상의 예다. 영향은 가능성으로 쓰고, 실제 영향은 환경에 따라 다르다.

| 번호 | 근거 | 판단 | 권고 |
|------|------|------|------|
| P-01 | 서버실 칸막이벽이 천장판까지만 있고 천장 위 공간이 옆 회의실과 이어져 있음(현장 확인) | 천장 위 공간을 통해 보안 경계(Security Perimeter)를 우회하고 출입 기록 없이 서버실 장비에 접근할 가능성 | 벽을 구조 바닥판(위층 바닥판·지붕 구조체)까지 올리거나, 천장 위 공간에 물리적 차단과 접근 감지를 둔다(감지가 차단을 대신하지 않음) → 02 3.3 |
| P-02 | 퇴사자 3명의 출입 카드가 퇴사 후에도 유효(권한 목록과 인사 기록 대조) | 해당 카드가 쓰이면 퇴사자가 건물·보안 구역에 무단으로 들어올 수 있는 상태(실제 사용 여부는 출입 기록으로 따로 확인) | 인사 퇴사 절차와 출입 권한 회수 연동, 퇴사 시점부터 비활성화까지의 시간을 지표로 관리 → 07 3.3 |
| P-03 | 무정전 전원 장치 배터리의 교체·상태 점검·용량 시험 기록을 확인할 수 없음(점검 기록 검토) | 정전 시 실제 버티는 시간이 설계·표시 시간에 못 미치는지 확인할 수 없음(기록 부재가 성능 저하를 뜻하지는 않음) | 배터리 상태 점검(전압·내부 저항·온도 등)과 용량 시험, 결과에 근거한 교체 계획 → 04 3.2 |
| P-04 | 가스계 소화 구역의 케이블·배관 관통부가 공사 후 막히지 않음(현장 확인) | 약제가 새어 설계 농도(Design Concentration)나 유지 시간(Hold Time)을 확보하지 못할 가능성(실제 결과는 누출 면적·공간 체적·약제량에 따라 다름) | 관통부를 적절히 막고, 공간 변경을 반영해 필요하면 공간 기밀 시험(Enclosure Integrity Test) → 05 3.5 |
| P-05 | 대피 훈련에서 방문자 1명이 인원 확인 명단에 없었음(훈련 기록) | 실제 비상 때 그 방문자의 대피 여부를 확인하지 못할 가능성. 원인(명단 작성 누락·등록 방식·확인 누락)은 따로 확인 | 방문자 등록이 인원 확인 명단에 반영되게 하고, 안내 직원의 대피 확인 책임 지정 → 06 3.3 |

- 근거에는 본 것과 확인한 기록만 쓰고, 판단에는 그로 인해 생길 수 있는 일을 쓴다. 근거 없이 "침입 가능", "전체 정지"처럼 단정하지 않는다.

## 4. 보안 관점 (Security Relevance)

| 흔한 실수 | 결과 | 대응 |
|------|------|------|
| 모든 환경을 같은 점검 목록으로 봄 | 무인 사이트의 원격 감시, 데이터센터의 설비 같은 핵심을 놓침 | 환경별 우선순위(2.1)로 목록 조정 |
| 도면과 정책만 검토하고 현장을 보지 않음 | 천장 위·관통부·받쳐 둔 문을 놓침 | 현장 확인 단계 필수 |
| 클라우드 사업자 인증만 보고 끝냄 | 보고서 범위 밖·고객 책임 영역 누락 | 범위·제외 항목·고객 보완 통제 확인 |
| 통제가 있는지만 보고 동작을 보지 않음 | 꺼진 센서, 노후 배터리, 유효한 퇴사자 카드 | 기록 대조와 시험 |
| 설비를 개별로만 시험 | 정전 시 전체 동작 실패 | 통합 시험 |
| 점검 중 인명 안전을 무시 | 점검자·재실자 위험 | 위험 구역은 시설 담당과 동행, 안전 제한 |
| 발견사항에 근거와 판단을 섞음 | 과장·반발, 조치 우선순위 왜곡 | 근거·판단·권고 분리 |
| 조치 후 재점검 없음 | 같은 경로가 다시 열려 있음 | 재점검과 지표 |

## 5. 심화 (Advanced)

### 5.1 문서별 핵심 점검 질문

아래 질문은 앞선 문서와 관련 표준·원칙을 바탕으로 만든 실무 점검 질문이며, 모든 시설에 같은 수준으로 적용되는 규범적 요구가 아니다. 적용 여부와 점검 수준은 시설의 위험·업무 중요도·법규·조직 정책에 따라 정한다.

| 문서 | 핵심 점검 질문 |
|------|------|
| [01 Fundamentals](physical-security-fundamentals.md) | 인명 안전을 다른 보안 통제(Security Control)보다 우선하는가? 침입 탐지 후 보호 대상까지 남은 유효 지연 시간이 예상 대응 시간(경보 전달·확인·출동·조치)과 안전 여유를 확보하는가? 보안 경계가 층·천장·바닥·관통부까지 이어지고 우회 경로가 통제되는가? 물리 보안 시스템도 정보 시스템으로서 접근 통제(Access Control)·망 분리·로그·취약점 관리(Vulnerability Management)를 받는가? |
| [02 Site & Facility Design](site-facility-design.md) | 입지 위험을 검토했는가? 보안 구역의 모든 진입·우회 경로가 식별되고 자산 중요도에 맞는 수준으로 통제되는가? 배선실·서버실·매체·증거 보관 시설이 용도와 위험에 맞는 요구를 갖췄는가? |
| [03 Perimeter & Internal Controls](perimeter-internal-controls.md) | 피난 경로(Means of Egress)의 안쪽 개방이 보장되면서 바깥에서의 무단 진입이 통제되는가? 카드 인증 방식이 복제·위조에 적절히 대응하고, 판독기·컨트롤러에서도 그 기능이 실제로 설정되어 있는가(구형 호환 모드 포함)? 뒤따라 들어오기·방문자·열쇠·출입 권한 회수가 관리되는가? |
| [04 Power & Environmental Controls](power-environmental-controls.md) | 한 전원 경로 장애 시 남은 경로가 최대·순간 부하를 포함한 중요 부하 전체를 감당하는가? 이중화 경로에 공통 원인 고장이 없는가? 정전 시 무정전 전원 장치·발전기·냉각 설비 전환 사이의 열적 공백을 분석했는가? 랙 흡입구 온도와 누수가 적절한 위치에서 감시되는가? |
| [05 Fire Protection](fire-protection.md) | 감지기가 공조·환기 흐름, 천장 높이, 공간 구조를 고려해 배치되었는가? 소화 방식과 약제 농도·방출 절차가 공간의 화재 위험과 재실자 안전에 맞는가? 가스계 소화 구역의 관통부·개구부가 관리되고 설계 농도와 유지 시간을 확보할 공간 기밀이 확인되었는가? |
| [06 Personnel Safety & Emergency Management](personnel-safety-emergency.md) | 화재·외부 위험·폭력 위협 등 상황별 행동(대피·현장 대기(Shelter-in-Place)·봉쇄)이 구분되는가? 방문자와 이동 지원이 필요한 사람의 대피·인원 확인 절차가 있는가? 강도·폭력·협박 등 위협 유형별 대응과, 출장 중 기기 분실·국경 검사·숙소 보안 절차가 있는가? |
| [07 Physical Security Operations](physical-security-operations.md) | 출입 기록이 정기적으로 검토되고, 필요한 범위에서(목적·접근 권한·보존 기간(Retention Period)·개인정보 처리 근거를 정해) 시스템 로그와 상관분석(Correlation)되는가? 경보 발생부터 확인·대응·종료까지 기록되는가? 출입 권한 회수와 카드·열쇠 재고 대조가 되는가? 개별 설비 시험과 함께 설비 통합 시험, 출입 통제·감지·영상·관제·현장 대응이 이어지는 시나리오 시험이 있는가? |

### 5.2 점검 자료 요청 목록

| 자료 | 확인 목적 | 문서 |
|------|------|------|
| 시설·구역별 위험 평가와 구역 등급 도면 | 보호 수준의 근거 | [01](physical-security-fundamentals.md), [02](site-facility-design.md) |
| 동선 도면과 진입 경로 목록 | 우회 경로 | [02](site-facility-design.md) |
| 구역별 출입 권한 목록, 정기 검토 기록 | 최소 권한(Least Privilege), 회수 | [03](perimeter-internal-controls.md), [07](physical-security-operations.md) |
| 출입 기록·경보 처리 기록·영상 보존 정책 | 기록 검토와 대응 | [03](perimeter-internal-controls.md), [07](physical-security-operations.md) |
| 전원 단선도, 경로별 부하, 배터리·발전기 시험 기록 | 이중화와 실제 동작 | [04](power-environmental-controls.md) |
| 온습도·누수 감시 기록과 경보 기준 | 환경 감시 | [04](power-environmental-controls.md) |
| 감지기 배치도, 소화 설비 점검·기밀 시험 기록 | 화재 보호 | [05](fire-protection.md) |
| 비상 계획, 훈련 기록, 협박·출장 절차 | 사람의 안전 | [06](personnel-safety-emergency.md) |
| 침투 시험 승인서와 보고서, 개선 조치 | 시험과 개선 | [07](physical-security-operations.md) |
| 시설 공급자 계약·보증 보고서 | 제3자 책임 | [07](physical-security-operations.md) |

## 관련 문서

- 이전: [Physical Security Operations](physical-security-operations.md)
- 로드맵: [Physical Security](README.md)
- 위험 평가: [Risk Assessment](../threat-modeling/risk-assessment.md)
- 감사와 보증 보고서: [Compliance & Audit](../governance-risk-compliance/compliance-audit.md)
- 업무 연속성: [Business Continuity](../business-continuity/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| 이 하위 영역의 [01](physical-security-fundamentals.md)~[07](physical-security-operations.md) 문서 | 각 표의 점검 항목과 근거 |
| *NIST SP 800-53 Rev. 5*, *ISO/IEC 27002:2022* | 물리·환경 통제의 범위(01~07 문서에서 인용) |

- 환경별 우선순위 표, 다섯 질문 표, 환경별 점검 표, 점검 절차 그림과 표, 발견사항 예, 실수 표, 문서별 점검 질문 표, 자료 요청 목록은 앞선 문서를 재구성한 해설이며 새 표준 사실을 더하지 않는다.
