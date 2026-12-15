# Physical Security (물리 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, FIPS=미국 연방 정보 처리 표준, ISO=국제표준화기구, ISO/IEC=국제표준화기구·국제전기기술위원회, ANSI=미국 국가표준협회, TIA=미국 통신산업협회(Telecommunications Industry Association), NFPA=미국 화재예방협회(National Fire Protection Association), ASHRAE=미국 냉난방공조학회(American Society of Heating, Refrigerating and Air-Conditioning Engineers)

사람과 시설, 장비가 있는 **물리 공간을 어떻게 설계하고, 누가 어디까지 들어올 수 있게 하며, 전원·공조·화재 같은 환경 위험과 비상 상황에서 사람과 자산을 어떻게 지키는지**를 다루는 하위 영역이다.
서버실에 들어갈 수 있는 사람은 장비를 가져가거나, 콘솔에 직접 붙거나, 케이블에 장치를 끼울 수 있다. 물리 접근이 뚫리면 암호화·접근 통제(Access Control) 같은 논리 통제(Logical Controls)의 상당수를 우회할 수 있고, 전원이나 냉각이 멈추면 공격이 없어도 서비스가 멈춘다.
중심 질문은 **사람의 안전이 먼저 확보되고, 시설이 위험을 줄이는 위치와 구조를 가지며, 허가된 사람만 필요한 구역에 들어가고, 설비와 비상 대응이 실제로 동작하는가**다.

> **구분 주의**: 이 영역의 최우선 목표는 인명 안전(Life Safety)이다. 출입 통제와 시설 보호는 사람이 위험에서 빠져나가는 것을 막지 않는 범위에서 설계한다.
> 저장 매체의 삭제·파기는 [Media Sanitization](../asset-data-security/media-sanitization.md)에, 비상 상황 이후 업무를 이어 가는 계획은 [Business Continuity](../business-continuity/README.md)에 있다. 이 영역은 시설과 공간, 설비, 현장의 사람을 다룬다.

---

## 1. 물리 보안 지도

### 1.1 기초 → 시설 설계 → 출입 통제 → 설비 → 사람과 운영

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 기초 (Fundamentals) | 물리 공간에서 무엇을 무엇으로부터 지키는가? | 인명 안전 우선, 물리 위협의 분류(자연·인위적·기술적 원인, 의도적·우발적), 통제 기능(억제·지연·탐지·평가·대응), 동심원 형태의 계층 방어, 물리 보안과 정보 보안의 결합 | [01](physical-security-fundamentals.md) |
| 시설 설계 (Site & Facility Design) | 어디에, 어떤 구조로 지을 것인가? | 입지 선정, 환경 설계를 통한 범죄 예방(CPTED:Crime Prevention Through Environmental Design), 구역 설계와 동선, 배선실·서버실·데이터센터·매체 보관 시설·증거 보관 시설·제한 구역과 근무 구역의 요구 | [02](site-facility-design.md) |
| 출입 통제 (Perimeter & Internal Controls) | 누가 어디까지 들어오는가? | 외곽 통제(울타리·차량 장벽(Vehicle Barrier)·조명·경비), 출입 통제 시스템(카드·PIN(Personal Identification Number)·생체), 보안 출입실(Access Control Vestibule, Mantrap), 뒤따라 들어오기(Tailgating) 방지, 방문자 관리, 잠금장치와 열쇠 관리, 침입 탐지·영상 감시, 근무 구역 보안 | [03](perimeter-internal-controls.md) |
| 전원·환경 (Power & Environmental Controls) | 설비가 멈추거나 환경이 바뀌면 어떻게 되는가? | 전원 이상의 종류, 무정전 전원 장치(UPS:Uninterruptible Power Supply)·발전기·이중 급전, 공조(HVAC:Heating, Ventilation, and Air Conditioning)와 온습도, 누수·수해, 자연재해와 인위적 재해 대비 | [04](power-environmental-controls.md) |
| 화재 (Fire Protection) | 불을 어떻게 막고, 알고, 끄는가? | 화재 예방, 감지기 종류와 경보, 스프링클러 방식, 가스계 소화 설비, 소화와 장비·사람의 안전 사이의 균형 | [05](fire-protection.md) |
| 사람의 안전 (Personnel Safety) | 비상·위협 상황에서 사람을 어떻게 지키는가? | 비상 관리(대피·인원 확인·비상 연락·훈련), 협박 상황(Duress) 대응, 출장·여행 중 보안, 근무자 안전과 관련 교육의 연결 | [06](personnel-safety-emergency.md) |
| 운영 (Operations) | 통제가 실제로 동작하는가? | 출입 기록 검토, 경보 감시·대응, 출입 수단의 발급·회수, 설비 점검과 시험, 승인된 물리 침투 시험(Penetration Testing), 물리 보안 사고(Security Incident) 대응, 시설 공급자 관리 | [07](physical-security-operations.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    O["부지 외곽"] --- A(["울타리·조명<br>차량 장벽 03"]) --> B["건물 출입구"]
    B --- C(["출입 통제<br>방문자 관리 03"]) --> I["내부 구역<br>근무 구역"]
    I --- D(["보안 출입실<br>구역 권한 03"]) --> S["서버실·보관실<br>배선실 02"]
    S --> R["랙·장비·매체"]
    U["전원·공조<br>화재 설비 04·05"] --> S
    P["사람의 안전<br>비상 관리 06"] --- E(["대피 경로<br>확보"]) --> B
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A,C,D,E aux
```

텍스트 설명: 부지 외곽에서 건물 출입구, 내부 근무 구역, 서버실·보관실 같은 보안 구역, 랙과 장비로 들어갈수록 통제가 겹겹이 늘어난다(02·03). 바깥 층은 접근을 억제하고 늦추며, 안쪽 층은 출입 권한을 더 좁게 확인한다.
보안 구역은 전원·공조·화재 설비에 의존한다(04·05). 비상시에는 사람이 안전하게 빠져나가는 경로가 출입 통제보다 먼저이며(06), 이 모든 통제가 실제로 동작하는지는 운영에서 확인한다(07). 이 그림은 설명을 위한 단순화된 모델이며, 실제 층의 수와 배치는 시설마다 다르다.

### 1.2 통제 기능

물리 보호 설계(Physical Protection System Design)에서는 통제가 공격자에게 어떤 작용을 하는지로 기능을 나눠 보는 경우가 많다. 아래는 설명을 위한 개념 모델이며 표준이 고정한 분류가 아니다. 자료에 따라 접근 거부(Deny)를 따로 두거나, 평가를 별도 기능으로 두지 않고 탐지 과정에 포함하기도 한다.

| 기능 | 의미 | 예 | 문서 |
|------|------|-----|:---:|
| 억제 (Deter) | 시도할 마음을 줄인다 | 조명, 경고 표지, 눈에 보이는 경비와 카메라 | [02](site-facility-design.md), [03](perimeter-internal-controls.md) |
| 지연 (Delay) | 목표에 닿기까지 시간을 늘린다 | 울타리, 잠긴 문, 보안 출입실, 잠긴 랙 | [03](perimeter-internal-controls.md) |
| 탐지 (Detect) | 침입이나 이상을 알아챈다 | 출입문 개방 감지, 동작 감지 센서, 영상 감시, 연기·누수 감지 | [03](perimeter-internal-controls.md), [04](power-environmental-controls.md), [05](fire-protection.md) |
| 평가 (Assess) | 경보가 실제 위협인지 확인한다 | 영상 확인, 현장 확인, 출입 기록 대조 | [03](perimeter-internal-controls.md), [07](physical-security-operations.md) |
| 대응 (Respond) | 피해를 막고 줄인다 | 경비 출동, 신고, 대피, 소화 | [05](fire-protection.md), [06](personnel-safety-emergency.md), [07](physical-security-operations.md) |

- 탐지·지연·평가·대응은 함께 설계한다. 탐지 뒤 경보 전달·상황 평가·출동·조치가 끝나기 전에 공격자가 보호 대상에 닿을 수 있으면, 탐지가 일렀더라도 보호는 실패한다. 이때는 탐지 위치, 지연 수단, 경보 전달, 대응 시간을 함께 다시 본다. 탐지 이후 남은 지연 시간이 대응 시간보다 길어야 한다는 설계 관계는 [Physical Security Fundamentals 3.3 탐지·지연·대응의 시간 관계](physical-security-fundamentals.md#33-탐지지연대응의-시간-관계)에 있다.
- 같은 장치가 여러 기능을 한다. 눈에 보이는 카메라는 억제와 탐지를, 잠긴 문은 지연과 기록을 함께 맡는다.
- 통제 유형(예방·탐지·교정(Preventive·Detective·Corrective))과 관리적·기술적·물리적 통제(Administrative·Technical·Physical Controls)의 구분은 [Control Frameworks](../governance-risk-compliance/control-frameworks.md)에 있다.

### 1.3 다른 하위 영역과의 관계

| 하위 영역 | 물리 보안과의 관계 |
|-----------|--------------------|
| [Security Architecture](../security-architecture/README.md) | 겹겹의 통제와 단일 실패 지점(SPOF:Single Point of Failure) 제거 → [Defense in Depth](../security-architecture/defense-in-depth.md), 설비 이중화와 가용성(Availability) 설계 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| [Access Control](../access-control/README.md) | 출입 권한도 최소 권한(Least Privilege)과 업무상 알 필요(Need to Know)를 따른다 → [Access Control Fundamentals](../access-control/access-control-fundamentals.md), [Least Privilege](../access-control/least-privilege.md) |
| [PKI & Identity](../pki-identity/README.md) | 출입 카드·생체 인증의 원리와 약점 → [Authentication Methods](../pki-identity/authentication-methods.md) |
| [Asset & Data Security](../asset-data-security/README.md) | 장비·매체의 목록과 취급, 매체 삭제 → [Asset & Data Fundamentals](../asset-data-security/asset-data-fundamentals.md), [Media Sanitization](../asset-data-security/media-sanitization.md) |
| [Network Security](../network-security/README.md) | 전송 매체와 네트워크 장비 자체의 물리 보호 → [Network Components & Devices 3.5 전송 매체](../network-security/network-components.md#35-전송-매체) |
| [Security Operations](../security-operations/README.md) | 출입·경보 기록의 수집과 상관분석(Correlation) → [Security Logging](../security-operations/security-logging.md), 증거 수집과 관리 연속성(Chain of Custody) → [Incident Response 3.7 디지털 포렌식과 증거 보존](../security-operations/incident-response.md#37-디지털-포렌식과-증거-보존) |
| [Governance, Risk & Compliance](../governance-risk-compliance/README.md) | 채용·퇴직 시 출입 권한 부여·회수 → [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md), 사회공학(Social Engineering)·내부자 위협 교육 → [Security Awareness & Training](../governance-risk-compliance/security-awareness-training.md) |
| [Business Continuity](../business-continuity/README.md) | 시설 장애가 업무에 미치는 영향 → [Business Impact Analysis](../business-continuity/business-impact-analysis.md), 대체 시설(Alternate Site)과 복구 사이트 → [Recovery Strategies](../business-continuity/recovery-strategies.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Physical Security Fundamentals](physical-security-fundamentals.md) | 물리 보안의 목표와 인명 안전 우선, 물리 위협의 분류(자연·인위적·기술적, 의도적·우발적), 통제 기능(억제·지연·탐지·평가·대응), 계층 방어, 물리 접근이 논리 통제를 우회하는 방식, 물리 보안과 정보 보안의 결합 | 핵심 |
| 02 | [Site & Facility Design](site-facility-design.md) | 입지 선정(재해 위험·기반 설비·주변 환경·접근성), CPTED 원리, 구역 설계와 동선, 건물 구조의 약점(천장 위 공간·이중 마루(Raised Floor)·창), 시설 유형별 요구: 배선실과 중간 분배 시설(IDF:Intermediate Distribution Frame), 서버실·데이터센터, 매체 보관 시설, 증거 보관 시설, 제한 구역과 근무 구역 | 핵심 |
| 03 | [Perimeter & Internal Controls](perimeter-internal-controls.md) | 외곽 통제(울타리·차량 장벽·조명·출입문·경비), 출입 통제 시스템과 출입 자격 증명(Credential, 카드·PIN·생체), 보안 출입실과 뒤따라 들어오기 방지, 방문자 관리, 잠금장치·열쇠 관리, 출입문의 전원 상실 시 동작(Fail-safe=잠금 해제, Fail-secure=잠금 유지)과, 이와 별도로 검토하는 피난 방향의 탈출 가능성, 침입 탐지 센서·영상 감시·경보, 근무 구역 보안(클린 데스크·화면 잠금) | 핵심 |
| 04 | [Power & Environmental Controls](power-environmental-controls.md) | 전력 품질(Power Quality) 문제의 종류(정전·전압 저하(Dip:Sag)·전압 상승(Swell)·과도 현상(Transient)·고조파(Harmonics)·잡음·주파수 변동), UPS·발전기·이중 급전·전력 분배, 비상 전원 차단(EPO:Emergency Power Off), 공조와 온습도·정전기, 냉각 구조, 누수 감지와 수해 대비, 자연재해·인위적 재해 대비, 설비 감시 | 핵심 |
| 05 | [Fire Protection](fire-protection.md) | 화재의 요소와 예방, 감지기의 기본 유형(연기·열·불꽃)과 세부 유형, 경보, 화재 등급(Fire Class)과 소화 원리, 스프링클러의 대표 방식(습식·건식·준비작동식·일제살수식(Wet Pipe·Dry Pipe·Preaction·Deluge)), 가스계 소화 설비와 사람의 안전, 장비 피해를 줄이는 설계, 국가별 소방 기준과의 관계 | 핵심 |
| 06 | [Personnel Safety & Emergency Management](personnel-safety-emergency.md) | 비상 관리(비상 계획·대피·인원 확인·비상 연락·훈련), 협박 상황 대응(협박 신호·무음 경보(Silent Alarm)), 출장·여행 중 보안(기기 최소화·공용 네트워크·기기 검사·분실 대응), 근무자 안전, 내부자 위협·소셜 미디어·다중 인증(MFA:Multi-Factor Authentication) 피로 공격(MFA Fatigue Attack) 교육의 연결 | 핵심 |
| 07 | [Physical Security Operations](physical-security-operations.md) | 출입 기록 검토와 이상 징후, 경보 감시와 대응, 출입 수단의 발급·변경·회수, 설비 점검·유지보수·시험(UPS·발전기·감지기·소화 설비), 승인된 물리 침투 시험, 물리 보안 사고 대응(도난·분실·무단 출입), 공동 사용 시설과 시설 공급자 관리 | 핵심 |
| 08 | [Physical Security in Practice](physical-security-in-practice.md) | 사무실·데이터센터·클라우드·5G 기지국과 엣지 사이트·AI 연산 시설의 물리 보안 적용, 점검 방법 | 확장 |

- **핵심 과정(01~07)**: 무엇을 지키는지 정하고, 시설을 설계하고, 출입을 통제하고, 설비와 화재 위험을 관리한 뒤, 비상시의 사람과 일상 운영으로 확인하는 흐름을 다룬다.
- **확장 과정(08)**: 영역별 적용과 점검으로 잇는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 매체 | [Media Sanitization](../asset-data-security/media-sanitization.md)은 매체 삭제·파기 방법과 검증, [Data Lifecycle & States](../asset-data-security/data-lifecycle-states.md)는 데이터 상태별 보호, 02는 매체 보관 시설의 위치·구조·출입 요구 |
| 전송 매체·네트워크 장비 | [Network Components & Devices 3.5 전송 매체](../network-security/network-components.md#35-전송-매체)는 매체 자체의 물리 보호와 신호 품질, 장비 전원 이중화, 02는 배선실·서버실이라는 공간의 설계와 출입 |
| 증거 | [Incident Response 3.7 디지털 포렌식과 증거 보존](../security-operations/incident-response.md#37-디지털-포렌식과-증거-보존)은 증거 수집 절차와 관리 연속성 기록, [Legal, Regulatory & Investigations](../governance-risk-compliance/legal-regulatory-investigations.md)는 조사 유형과 법적 보존(Legal Hold), 02는 증거 보관 시설의 물리 요구(출입 제한·기록·환경) |
| 출입 권한 | [Access Control Fundamentals](../access-control/access-control-fundamentals.md)는 권한 모델 일반, [Authentication Methods](../pki-identity/authentication-methods.md)는 인증 수단의 원리, 03은 문·출입실·출입 자격 증명 같은 물리 출입 장치와 그 우회 |
| 비상 대응과 업무 지속 | 06은 대피·인원 확인·현장 비상 절차와 근무자 안전, [Business Continuity](../business-continuity/README.md)는 안전 확보 이후의 업무 지속·복구와 비상 대응에서 업무 재개로 넘어가는 연계 |
| 이중화와 복구 | [Resilience & Recovery](../security-architecture/resilience-recovery.md)는 가용성 설계 패턴, [Recovery Strategies](../business-continuity/recovery-strategies.md)는 복구 사이트 선택, 04는 시설 단위의 전원·냉각 공급 구조 |
| 교육 | [Security Awareness & Training](../governance-risk-compliance/security-awareness-training.md)은 교육 프로그램과 사회공학 유형 일반, 06은 출장·비상·협박 상황에서 지킬 행동 기준 |
| 인원 보안 | [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)는 채용·이동·퇴직 절차와 외부 인력 계약, 07은 그 절차에 따른 출입 수단의 발급·회수 운영 |
| 시험 | [BC & DR Testing & Exercises](../business-continuity/bc-dr-testing-exercises.md)는 연속성 계획의 시험과 훈련, 06은 대피 훈련, 07은 설비 시험과 물리 침투 시험 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>시설 설계"]
    B --> C["03<br>출입 통제"]
    B --> D["04<br>전원·환경"]
    B --> E["05<br>화재"]
    A --> F["06<br>사람의 안전"]
    E --> F
    C --> G["07<br>운영"]
    D --> G
    F --> G
    G --> H["08<br>실무 적용"]
```

텍스트 설명: 01의 위협 분류와 통제 기능이 모든 문서의 바탕이 된다. 02의 입지·구역 설계 위에서 03의 출입 통제와 04·05의 설비 보호가 배치된다. 06은 01의 인명 안전 우선 원칙과 05의 화재 대응을 사람의 행동과 비상 절차로 잇는다.
07은 03·04·06의 통제가 실제로 동작하는지 기록·점검·시험으로 확인하고, 08에서 영역별 적용과 점검으로 합쳐진다.

### 권장 학습 우선순위

1. **목표와 위협** — 인명 안전, 물리 위협, 통제 기능 (01)
2. **공간 설계** — 입지, 구역, 시설 유형별 요구 (02)
3. **누가 들어오는가** — 외곽·내부 출입 통제 (03)
4. **설비가 멈추면** — 전원·공조·수해·화재 (04, 05)
5. **사람과 비상** — 비상 관리, 협박 상황, 출장 (06)
6. **동작 확인** — 기록·점검·시험·사고 대응 (07)
7. **실제 적용** — 영역별 적용과 점검 (08)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 통제 목록 | 지침 | *NIST SP 800-53 Rev. 5* — 물리·환경 보호(PE:Physical and Environmental Protection) 통제 계열. 물리 접근 권한(Physical Access Authorizations)·통제·감시, 방문자 기록(Visitor Access Records), 비상 전원·조명·전원 차단, 화재·수해 보호(Water Damage Protection), 온습도 통제(Temperature and Humidity Controls), 대체 작업 장소(Alternate Work Site) 등 | [01](physical-security-fundamentals.md), [03](perimeter-internal-controls.md), [04](power-environmental-controls.md), [05](fire-protection.md), [07](physical-security-operations.md) |
| 통제 목록 | 지침 | *ISO/IEC 27002:2022* — 통제를 조직·인적·물리·기술 네 주제로 나눈다. 물리 주제의 14개 통제는 보안 경계(Physical Security Perimeter), 출입, 사무실·시설 보호, 물리 보안 감시(Physical Security Monitoring), 물리·환경 위협 대비, 보안 구역 작업(Working in Secure Areas), 클린 데스크와 화면 잠금, 장비 배치(Equipment Siting and Protection), 외부 반출 자산(Security of Assets Off-premises), 저장 매체, 지원 설비(Supporting Utilities), 케이블, 장비 유지보수, 장비의 안전한 폐기·재사용을 다룬다 | [01](physical-security-fundamentals.md)~[07](physical-security-operations.md) |
| 출입 자격 증명 | 규격·지침 | *FIPS 201-3* — 연방 직원·계약자의 PIV(Personal Identity Verification) 자격 증명, *NIST SP 800-116 Rev. 1* — PIV 자격 증명을 물리 출입 통제 시스템에 쓰는 지침 | [03](perimeter-internal-controls.md) |
| 환경 설계 | 지침 | *ISO 22341* — 환경 설계를 통한 범죄 예방(CPTED) 지침. 시공 기준이 아니라 조직이 CPTED 전략과 대응책을 세우도록 돕는 지침이다 | [02](site-facility-design.md) |
| 데이터센터 | 규격 | *ANSI/TIA-942* — 통신 인프라를 포함해 전력·냉각·건축·화재 방호·물리 보안 등 데이터센터 기반 인프라의 요구사항과 등급 체계, *ISO/IEC 22237* 시리즈 — 데이터센터 시설과 기반 인프라. Part마다 국제표준(IS)과 기술 시방서(TS)로 문서 유형이 다르다 | [02](site-facility-design.md), [04](power-environmental-controls.md) |
| 환경 조건 | 업계 지침 | ASHRAE TC 9.9, *Thermal Guidelines for Data Processing Environments* — 정보기술 장비 등급(Equipment Class)별 온습도 범위. 권장(Recommended) 범위와 허용(Allowable) 범위를 구분하며, 허용 범위가 최적 운영 조건을 뜻하지는 않는다 | [04](power-environmental-controls.md) |
| 화재 | 규격(코드) | *NFPA 75* — 정보기술 장비의 화재 보호, *NFPA 72* — 화재 경보와 신호, *NFPA 13* — 스프링클러 설비 설치, *NFPA 2001* — 청정 소화약제(Clean Agent) 소화 설비, *NFPA 101* — 인명 안전 코드(Life Safety Code) | [05](fire-protection.md), [06](personnel-safety-emergency.md) |
| 비상 관리 | 지침 | *ISO 22320* — 비상 관리 분야의 사고 관리(Incident Management) 지침. 사고 관리의 원칙, 역할·책임, 자원 관리, 지휘와 조직 간 협력을 다룬다 | [06](personnel-safety-emergency.md) |

- 성격 열의 구분: **지침**은 통제 목록·설계·운영에 관한 권고, **규격**은 설비·시설·자격 증명의 기술 요구, **규격(코드)**은 화재·인명 안전 설비의 설치·성능 요구를 정한 문서, **업계 지침**은 학회·업계 단체의 기술 권고다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- NFPA 코드는 그 자체로 법령이 아니다. 관할기관이 법령·규정에 채택하거나 인용한 범위에서 법적 강제력을 가질 수 있고, 계약·발주 요건으로 준수 의무가 생기기도 한다. 국내 시설에는 소방 관계 법령과 화재안전기준(화재안전성능기준(NFPC:National Fire Performance Code)·화재안전기술기준(NFTC:National Fire Technical Code))이 적용되므로, 문서에서는 소화·감지 원리를 설명할 때 NFPA를 참고하고 설치 기준은 각 나라의 법령이 우선한다는 점을 밝힌다. 이 지식베이스의 설명은 법률 자문이 아니다.
- NIST SP와 FIPS는 미국 연방 기관을 주요 대상으로 하지만 민간 기업과 일반 조직도 참고할 수 있다. PIV는 미국 연방 체계이며, 민간 출입 카드가 같은 방식을 쓴다고 가정하지 않는다.
- 데이터센터 등급 체계는 발행 기관마다 분류 기준·설계 요구·평가 범위·인증 방식이 다르다. 등급 명칭이나 숫자가 비슷해도 같은 수준으로 보지 않으며, 등급이나 인증을 받았다는 사실이 실제 운영 상태의 가용성과 보안을 보장하지는 않는다.
- 국내 [ISMS-P](../governance-risk-compliance/compliance-audit.md) 인증 기준에도 보호구역 지정, 출입 통제, 정보시스템과 보호 설비, 보호구역 내 작업, 반출입 기기 통제, 업무 환경 보안을 다루는 물리 보안 분야가 있다.
- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.
- 표준이 통제를 정의하고 설비가 기능을 갖췄다고 해서 보호가 끝난 것은 아니다. 설계·설치와 함께 시험·점검·유지보수로 실제 동작을 확인한다(07).

---

## 4. 범위 경계

- **저장 매체의 삭제·파기 방법과 검증** → [Media Sanitization](../asset-data-security/media-sanitization.md)
- **자산 목록(Asset Inventory)과 소유자, 데이터 분류(Data Classification)** → [Asset & Data Security](../asset-data-security/README.md)
- **전송 매체와 네트워크 장비 자체의 물리 보호, 장비 전원 이중화** → [Network Components & Devices](../network-security/network-components.md)
- **증거 수집 절차와 관리 연속성 기록, 법적 보존** → [Incident Response](../security-operations/incident-response.md), [Legal, Regulatory & Investigations](../governance-risk-compliance/legal-regulatory-investigations.md)
- **업무 영향 분석, 복구 전략(Recovery Strategy)과 복구 사이트, 연속성 계획과 시험** → [Business Continuity](../business-continuity/README.md)
- **채용·퇴직 절차, 외부 인력 계약, 보안 인식 교육(Security Awareness Training) 프로그램** → [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md), [Security Awareness & Training](../governance-risk-compliance/security-awareness-training.md)
- **인증 수단의 원리와 권한 모델** → [Authentication Methods](../pki-identity/authentication-methods.md), [Access Control](../access-control/README.md)
- **하드웨어 변조·위조 부품 같은 공급망(Supply Chain) 위험** → [Personnel & Third-Party Security](../governance-risk-compliance/personnel-third-party-security.md)
- **클라우드 사업자별 데이터센터 운영과 보증 보고서(Assurance Report)의 상세** → [Cloud Security](../../cloud-security/README.md)
- **5G 기지국·RAN 장비의 위협과 3GPP 보안 기능** → [5G Security](../../5g-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 물리 보안 개념 |
|------|------------------------|
| Cloud | 퍼블릭 클라우드에서는 일반적으로 사업자가 데이터센터 시설과 물리 기반 인프라의 보안을 맡는다. 고객은 서비스 모델과 계약에 따라 감사 보고서·인증 같은 보증 자료로 사업자 통제를 확인하되, 보고서의 평가 범위·기간·제외 항목·고객 측 보완 통제를 함께 읽는다. 계정·접근 권한·단말·사무실·고객 소유 연결 장비는 고객 책임이며, 코로케이션·엣지처럼 시설을 나눠 쓰는 형태에서는 물리 보안 책임 분담을 계약과 서비스 구조로 따로 확인한다 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 기지국·엣지 장비는 옥외 함체, 실내 통신실, 무인 국사, 통신사 국사, 고객 구내 등 설치 환경이 다양하다. 원격지·무인 시설의 장비는 현장 대응이 늦을 수 있어 위험 수준에 따라 함체 잠금·개방 감지·원격 감시·전원 장애 대비를 둔다. 현장 장비의 물리 접근은 콘솔·디버그 인터페이스, 저장 매체, 초기화 기능, 키 보호와 이어질 수 있으며, 실제 영향은 보안 부팅(Secure Boot)·키 보호 하드웨어 같은 기술적 보호에 따라 다르다 → [5G Security](../../5g-security/README.md) |
| AI | 고밀도 연산 장비는 전력과 냉각 요구가 커서 설비 용량과 이중화가 가용성을 좌우한다. 모델 가중치(Weight)와 학습 데이터(Training Data)를 담은 장비·매체의 반출 통제도 물리 보안의 대상이다 → [AI Security](../../ai-security/README.md) |
| 사무실·원격 근무 | 근무 구역의 클린 데스크와 화면 잠금, 출력물과 이동식 매체, 집·공용 장소에서 쓰는 단말의 분실·엿보기(Shoulder Surfing) → [Network Security](../network-security/README.md), [Asset & Data Security](../asset-data-security/README.md) |
