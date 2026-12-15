# Security Governance Fundamentals

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISACA=정보시스템 감사·통제 전문가 단체(COBIT 관리), ISO/IEC=국제표준화기구/국제전기기술위원회

## 1. 개요 (What)

보안 거버넌스(Security Governance)는 **조직의 보안이 무엇을 위해 존재하고, 누가 결정하고 책임지며, 그 결과를 누가 감독하는가**를 정하는 체계다.
방화벽(Firewall)이나 암호화처럼 직접 위험을 막는 통제가 아니라, 그런 통제를 어디에 얼마나 쓸지 정하고 제대로 쓰이는지 확인하는 **결정과 책임의 구조**다.

| 층 | 묻는 질문 | 예 |
|----|----------|-----|
| 거버넌스 | 무엇을 위해, 누가 책임지고, 잘 되고 있는가? | "고객 데이터 보호는 경영 목표다. 책임자는 ○○이고, 분기마다 이사회에 보고한다" |
| 관리 | 그 방향을 어떻게 실행할 것인가? | 정책 제정, 통제 프레임워크(Control Framework) 선택, 예산·인력 배분 |
| 운영 | 실제로 무엇을 하는가? | 권한 검토, 패치, 로그 감시 |

- 거버넌스와 관리의 구분은 COBIT이 쓰는 구분에 기댄 것이다. 운영을 세 번째 층으로 둔 것은 이해를 돕기 위한 이 지식베이스의 설명 모델이다 → [Governance, Risk & Compliance 1.2 거버넌스, 관리, 운영의 구분](README.md#12-거버넌스-관리-운영의-구분)
- 이 문서는 거버넌스의 구성요소, 사업 목표와의 정렬, 역할과 책임, 보안 위원회(Security Steering Committee), 조직 변화, Due Care·Due Diligence를 다룬다. 정책 문서 체계는 [Security Policy Framework](security-policy-framework.md), 위험 관리 체계는 [Risk Management Program](risk-management-program.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 거버넌스가 필요한가

기술 통제가 잘 갖춰져 있어도 다음 문제는 기술로 풀리지 않는다.

| 문제 | 거버넌스가 없을 때 | 거버넌스가 하는 일 |
|------|-------------------|-------------------|
| 책임 공백 | 사고가 나면 "보안팀 일", "개발팀 일"로 떠넘긴다 | 자산·위험·통제마다 책임자를 정한다 |
| 사업과의 불일치 | 보안팀은 막고 사업팀은 우회한다 | 보안 목표를 사업 목표에서 끌어낸다 |
| 우선순위 부재 | 목소리 큰 요청부터 처리하거나 모든 것을 똑같이 보호한다 | 감수할 위험 수준과 투자 우선순위를 경영진이 정한다 |
| 감독 부재 | 정책은 있지만 지켜지는지 아무도 모른다 | 지표·보고·감사로 결과를 확인한다 |
| 일관성 부족 | 부서·자회사마다 기준이 다르다 | 조직 전체에 같은 기준과 예외 절차를 둔다 |

### 2.2 거버넌스의 구성요소

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    E["평가<br>현재 상태·요구"] --> D["지시<br>방향·우선순위·책임"]
    D --> M["관리·운영<br>계획·실행"]
    M --> O["감시<br>지표·보고·감사"]
    O --> E
```

텍스트 설명: 거버넌스는 현재 상태와 이해관계자의 요구를 평가하고, 방향·우선순위·책임을 지시하며, 관리·운영 결과를 지표·보고·감사로 감시한다. 감시 결과는 다음 평가로 이어진다.
평가·지시·감시의 세 활동은 COBIT의 거버넌스 정의(EDM:Evaluate, Direct and Monitor)를 따른 것이고, 관리·운영과 이어지는 순환은 설명을 위한 그림이다.

| 구성요소 | 내용 |
|----------|------|
| 방향 설정 | 보안 목표와 원칙, 감수할 위험 수준(위험 성향(Risk Appetite))을 정한다 |
| 책임 부여 | 누가 결정하고(Accountable), 누가 실행하는지(Responsible) 정한다 |
| 자원 배분 | 예산·인력·도구를 우선순위에 맞게 배분한다 |
| 정책 승인 | 조직 전체에 적용할 정책과 예외 기준을 승인한다 |
| 감독 | 지표·보고·감사로 목표 달성 여부와 위험 변화를 확인한다 |

- **책임(Accountability)과 실행(Responsibility)을 구분한다.** Responsibility는 특정 업무를 수행할 의무와 역할이고, Accountability는 결정과 결과에 대해 설명하고 답할 책무다. 업무 수행은 위임할 수 있지만, 위임한 사람의 감독·설명 책임이나 법적 책임이 그것만으로 사라지지는 않는다. 위험 수용(Risk Acceptance)은 조직의 위험 관리 정책과 권한 위임 체계가 지정한 승인권자가 결정한다.
- 역할별로 누가 실행·책임·협의·보고를 맡는지 표로 정리하는 RACI(Responsible, Accountable, Consulted, Informed) 매트릭스가 실무에서 자주 쓰인다. 표준이 의무화한 도구가 아니라 널리 쓰이는 역할 배분 기법이다.

## 3. 상세 (Details)

### 3.1 사업 목표와의 정렬

보안 목표는 보안팀이 혼자 정하는 것이 아니라 **조직의 전략·목표·사명과 이해관계자의 요구에서 끌어낸다.** NIST CSF 2.0의 Govern 기능도 조직의 사명을 이해하고 그것을 사이버보안 위험 관리에 반영하는 것을 결과로 제시한다.

| 사업 쪽 | 보안 목표로 옮기면 |
|---------|-------------------|
| 사명: "고객이 믿고 쓰는 금융 서비스" | 고객 자산·데이터의 기밀성(Confidentiality)과 무결성(Integrity)이 최우선 |
| 목표: "해외 시장 진출" | 진출 국가의 개인정보·데이터 이전 규제 대응 |
| 전략: "클라우드 전환" | 클라우드 공동 책임 범위 정의, 신원(Identity) 중심 접근 통제(Access Control) |
| 목표: "24시간 서비스" | 가용성(Availability)·복구 목표, 서비스 거부(DoS:Denial of Service) 대응 |

- 정렬이 되어 있으면 보안 투자를 "사업 목표 달성에 필요한 비용"으로 설명할 수 있다. 정렬이 없으면 보안은 사업을 막는 비용으로만 보인다.
- 보안 전략은 사업 전략이 바뀔 때 함께 검토한다. 인수·합병(M&A:Mergers and Acquisitions), 신규 시장, 새 기술 도입이 대표적인 계기다.

### 3.2 역할과 책임

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    B["이사회·최고경영진<br>방향·위험 성향·감독"] --> C["보안 위원회<br>조정·승인"]
    C --> S["CISO·보안 조직<br>정책·프로그램"]
    C --> R["위험 소유자·업무 책임자<br>위험 결정"]
    R --> O["데이터·시스템 소유자<br>분류·접근 승인"]
    O --> K["관리 담당자<br>통제 수행"]
    K --> U["사용자<br>정책 준수"]
    A["감사<br>독립적 확인"] --> B
```

텍스트 설명: 이사회와 최고경영진이 방향과 위험 성향을 정하고 결과를 감독한다. 보안 위원회가 부서 간 조정과 주요 승인을 맡고, CISO와 보안 조직이 정책과 보안 프로그램을 만든다.
위험 소유자(Risk Owner)·업무 책임자가 위험에 대해 결정하고, 데이터·시스템 소유자(System Owner)가 분류와 접근 승인을 맡으며, 관리 담당자(관리자·운영자)가 통제를 수행하고 사용자는 정책을 지킨다. 감사는 이 구조와 독립적으로 결과를 확인해 이사회·경영진에 보고한다. 실제 조직의 보고선과 명칭은 규모·업종·규제에 따라 다르다.

| 역할 | 주로 하는 일 | 흔한 혼동 |
|------|-------------|-----------|
| 이사회·최고경영진 | 보안 방향과 위험 성향·허용 수준 결정, 자원 승인, 결과 감독. 개별 위험을 모두 직접 승인하지는 않는다 | 보안을 보안팀에 위임했으니 책임도 넘어갔다고 생각 |
| CISO(Chief Information Security Officer) | 보안 전략·정책·프로그램 수립, 경영진 보고, 보안 조직 운영 | 모든 위험을 CISO가 결정한다고 생각 — 업무 위험의 수용은 보통 업무 쪽 승인권자가 결정한다. 조직에 따라 CISO에게 일부 수용 권한이 위임되기도 한다 |
| 위험 소유자 (Risk Owner) | 맡은 위험의 처리 방안 결정과 관리. 잔여 위험(Residual Risk)의 수용은 위임 체계에 따라 위험 소유자 또는 별도 승인권자가 한다 | 보안팀이 위험 소유자라고 생각, 위험 소유자가 언제나 수용 권한을 가진다고 생각 → [Risk Treatment 3.4 잔여 위험과 수용 승인](../threat-modeling/risk-treatment.md#34-잔여-위험과-수용-승인) |
| 데이터 소유자 (Data Owner) | 데이터 분류(Data Classification) 등급 결정, 접근 승인 기준 | IT 부서가 데이터의 주인이라고 생각 — 데이터의 업무적 가치·목적·보호 요구를 책임지는 업무 책임자가 맡는다. 단순히 데이터를 쓰는 부서와도 다르다 |
| 시스템 소유자 (System Owner) | 시스템의 조달·개발·운영·유지보수 전 수명주기 책임, 보안 요구 충족. 보안 통제(Security Control)·변경의 승인 권한은 조직의 위임에 따라 다른 역할과 나뉜다 | 데이터 소유자와 같은 사람이라고 가정 |
| 관리 담당자 (Custodian) | 조직이 정한 권한에 따라 백업·접근 권한 설정·패치 같은 일상 통제 수행 | 운영자가 권한 부여 여부를 스스로 결정 — 권한 부여 결정과 설정을 나누는 것이 바람직한 직무 분리(SoD:Separation of Duties) 설계다 |
| 사용자 | 정책 준수, 이상 징후 보고 | 보안은 사용자와 무관하다고 생각 |
| 감사 (내부·외부) | 통제가 설계·운영되는지 독립적으로 확인 | 감사인이 통제를 운영하거나 설계 결정을 대신 |

- 같은 사람이 여러 역할을 맡을 수 있지만, **통제를 수행하는 사람과 그 통제를 확인하는 사람**은 분리한다. 직무 분리와 독립성의 원칙이다. 인력이 적은 조직은 모든 통제에 별도 인력을 두기 어려우므로 기록 검토·외부 점검 같은 보완 통제(Compensating Control)를 쓴다 → [Least Privilege](../access-control/least-privilege.md)
- 미국 연방 시스템의 RMF(Risk Management Framework)처럼 표준이 역할을 따로 정하기도 한다. *NIST SP 800-37 Rev. 2*의 Authorizing Official은 시스템 운영이나 공통 통제(Common Control) 사용에 따른 보안·개인정보 위험을 **공식적으로 수용할 권한**을 가진 고위 책임자이고, System Owner·Information Owner or Steward·Control Assessor 같은 역할도 정의된다. 이런 표준 역할은 일반 기업의 위험 소유자·데이터 소유자 같은 직책과 비슷한 기능을 하더라도 같은 역할로 보지 않는다.

### 3.3 보안 위원회와 의사결정

보안 위원회(Security Steering Committee)는 보안 결정이 한 부서의 일이 아니라 **조직 전체의 결정**이 되게 하는 장치다.

| 항목 | 내용 |
|------|------|
| 구성 | 경영진 대표, CISO, 주요 업무 부서장, IT·법무·인사·개인정보 담당. 감사는 독립성을 위해 참관하거나 별도 보고선 유지 |
| 다루는 일 | 보안 전략·정책의 승인 또는 경영진 승인 지원, 위험 처리 우선순위 조정, 예외 승인 체계 운영, 투자 우선순위, 주요 사고의 경영진 보고. 위험 성향을 넘는 위험은 위원회가 위임받은 범위에서 결정하고, 그 밖에는 승인권자에게 올려 권고한다 |
| 보고 | 위원회 결정과 주요 위험 현황을 이사회·최고경영진에 정기 보고 |
| 기록 | 안건·결정·책임자·기한을 회의록으로 남긴다. 감사의 핵심 증거가 된다 |

- 위원회가 형식적이면 "모두가 승인했지만 아무도 책임지지 않는" 구조가 된다. 결정마다 실행 책임자와 기한을 정하고 다음 회의에서 진척을 확인한다.
- 작은 조직은 별도 위원회 없이 경영 회의 안건으로 다룰 수 있다. 중요한 것은 형식보다 결정·책임·기록이 남는 것이다.

### 3.4 조직 변화와 보안

인수·합병·분할 같은 조직 변화는 보안 위험이 한꺼번에 바뀌는 시점이다.

| 변화 | 확인할 것 |
|------|----------|
| 인수 (Acquisition) | 인수 전: 대상 조직의 보안 수준, 진행 중인 사고·취약점(Vulnerability), 규제 위반 이력, 계약상 의무. 인수 후: 네트워크·계정 연결 전 격리, 신원 체계 통합, 정책 적용 일정 |
| 합병 (Merger) | 두 조직의 정책·통제 기준 중 무엇을 택할지, 통합 기간의 예외 관리, 중복 권한 정리 |
| 분할·매각 (Divestiture) | 넘길 데이터와 남길 데이터 분리, 분리된 조직의 접근 권한 회수, 공유 시스템·계약의 분리, 일정 기간 서비스를 계속 제공하는 계약의 보안 조건 |
| 외주 전환 | 업무를 넘겨도 책임은 남는다. 계약에 보안 요구·감사 권한·사고 통지 의무를 넣는다 → [Personnel & Third-Party Security](personnel-third-party-security.md) |

- 인수 대상 조직의 네트워크를 바로 연결하면, 그 환경에 잠복해 있던 공격자나 악성코드가 신뢰 관계(Trust Relationship)·계정·연결 경로를 통해 인수한 조직의 환경으로 퍼질 수 있다. 연결 전에 보안 실사와 침해 징후 확인을 하고, 접근 범위와 신뢰 관계를 제한한 상태에서 단계적으로 통합한다.
- 조직 변화 중에는 퇴사·이동이 몰려 계정 정리가 밀리기 쉽다 → [Enterprise Identity](../pki-identity/enterprise-identity.md)

### 3.5 Due Care와 Due Diligence

두 용어는 조직이 보안에 대해 **합리적인 주의를 기울였는가**를 따질 때 쓰인다. 법률·감사 맥락에서 자주 나오며, 자료마다 정의가 조금씩 다르다.

| 용어 | 설명 (ISACA 용어집의 정의를 요약) | 예 |
|------|---------------------|-----|
| Due Diligence | 위험과 의무를 파악하기 위해 관련 정보를 **철저하고 객관적으로 조사·검토·분석하는 노력** | 취약점 평가(Vulnerability Assessment), 공급자 보안 평가, 인수 전 보안 실사, 규제 요구 확인 |
| Due Care | 비슷한 상황의 합리적인 사람·조직에게 기대되는 수준의 **주의를 기울이고 적절한 조치를 하는 것** | 패치 적용, 정책 시행, 접근 권한 회수, 발견된 위험의 처리 |

- 둘은 짝을 이룬다. 조사만 하고 조치하지 않거나, 조사 없이 아무 조치나 하는 것은 둘 다 부족하다. 다만 Due Care가 언제나 조사 다음에 오는 단계라는 뜻은 아니다. 일상적인 주의 의무 자체를 가리키기도 한다.
- 사고가 나면 조직이 "합리적인 수준의 조사와 조치를 했는가"가 법적·계약적 책임이나 과실 여부를 판단할 때 고려될 수 있다. 실제 판단은 관할 법률, 계약, 산업 규제, 구체적 사실관계에 따라 달라지며, 두 개념만으로 책임이 정해지지는 않는다. 그래서 위험 평가(Risk Assessment), 결정, 조치의 **기록**이 중요하다.
- 구체적인 법적 의미는 관할과 법률 분야에 따라 다르다. 이 문서는 보안 실무 관점의 설명이며 법률 자문이 아니다.

### 3.6 어디에 쓰이는가

| 영역 | 거버넌스의 모습 |
|------|----------------|
| Web·제품 | 제품별 보안 책임자, 출시 전 보안 승인 기준, 예외 승인 절차 → [Secure Development Fundamentals](../secure-development/secure-development-fundamentals.md) |
| Cloud | 공동 책임 모델(Shared Responsibility Model)에서 사업자와 고객의 통제 책임을 나누고, 계정·조직 구조로 책임 경계를 정함 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 통신 사업자의 망 보안 책임, 장비 공급자와의 책임 분담, 규제기관 보고 체계 → [5G Security](../../5g-security/README.md) |
| AI | AI 시스템의 위험 소유자 지정, 사용 승인 기준, 사람의 감독 범위 결정 → [AI Governance](../../ai-security/ai-governance/README.md) |
| 보안 운영 | 사고 대응(Incident Response)의 의사결정 권한과 보고 체계 → [Security Operations Fundamentals](../security-operations/security-operations-fundamentals.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 보안 책임을 보안팀에만 둠 | 업무 부서가 위험을 모른 채 결정, 사고 시 책임 공방 | 위험 소유자를 업무 부서에 지정, 위험 수용은 서면 승인 |
| 경영진 보고가 기술 지표뿐 | 경영진이 위험 수준을 판단하지 못해 투자·결정 지연 | 사업 영향과 위험 성향 대비 현황으로 보고 |
| 데이터 소유자 미지정 | 분류 등급·접근 승인 기준 없음, 과도한 권한 | 주요 데이터마다 소유자 지정, 정기 접근 검토 |
| 통제 수행자가 스스로 확인 | 문제를 숨기거나 놓침 | 수행과 확인 분리, 독립 감사 |
| 위원회 결정에 책임자·기한 없음 | 결정이 실행되지 않음 | 결정마다 실행 책임자·기한, 다음 회의에서 확인 |
| 인수한 조직을 바로 연결 | 기존 침해가 본사로 확산 | 연결 전 보안 실사·침해 확인, 단계적 통합 |
| 외주했으니 책임도 넘어갔다고 봄 | 공급자 사고가 그대로 조직 피해 | 계약 보안 조항, 감사 권한, 사고 통지 의무 |
| 조사·결정 기록 없음 | 사고 후 합리적 주의를 입증하지 못함 | 위험 평가·결정·조치 기록 보관 |

점검 시 확인할 것: 보안 전략과 사업 목표의 연결 근거, 역할·책임 정의(RACI 포함)와 실제 담당자, 위험 성향의 공식 승인 기록, 보안 위원회 회의록(결정·책임자·기한·진척), 경영진·이사회 보고 자료, 주요 데이터·시스템의 소유자 목록, 수행과 확인의 분리, 조직 변화 때의 보안 검토 기록.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST CSF 2.0 Govern 기능의 범주

NIST CSF(Cybersecurity Framework) 2.0의 Govern 기능은 아래 여섯 범주로 이루어진다. 범주 이름은 원문을 그대로 쓰고, 설명은 이 지식베이스의 요약이다.

| 범주 | 다루는 것 (요약) | 관련 문서 |
|------|-----------------|-----------|
| Organizational Context | 사명, 이해관계자 기대, 의존성, 법·규제·계약 요구 이해 | [3.1 사업 목표와의 정렬](#31-사업-목표와의-정렬) |
| Risk Management Strategy | 위험 관리 목표, 위험 성향·허용 수준, 우선순위와 위험 대응 방향 | [Risk Management Program](risk-management-program.md) |
| Roles, Responsibilities, and Authorities | 역할·책임·권한 설정, 필요한 자원과 인력 역량 확보 | [3.2 역할과 책임](#32-역할과-책임) |
| Policies, Processes, and Procedures | 정책과 그것을 실행할 프로세스·절차의 수립·전달·시행·검토 | [Security Policy Framework](security-policy-framework.md) |
| Oversight | 위험 관리 전략과 성과를 검토하고 전략·위험 변화에 맞춰 조정 | [3.3 보안 위원회와 의사결정](#33-보안-위원회와-의사결정) |
| Cybersecurity Supply Chain Risk Management | 공급자·제3자·공급망 위험의 식별·평가·관리와 관계 수명주기 전반의 감독 | [Personnel & Third-Party Security](personnel-third-party-security.md) |

- CSF Core는 기능(Function)·범주(Category)·하위 범주(Subcategory)로 이루어진 결과(Outcome) 중심 분류 체계다. 달성할 결과(무엇)를 제시하지만 구현 방법(어떻게)은 강제하지 않는다. 구현 예시(Implementation Examples)와 Informative References는 결과 달성을 돕는 참고 자료로 따로 제공된다.

### 5.2 COBIT의 거버넌스·관리 목적 구조

COBIT 2019는 거버넌스 영역 1개와 관리 영역 4개, 모두 다섯 영역에 40개의 거버넌스·관리 목표(Governance and Management Objectives)를 배치한다. 영역 이름은 원문을 그대로 쓴다.

| 구분 | 영역 | 다루는 것 (요약) |
|------|------|-----------------|
| 거버넌스 | EDM — Evaluate, Direct and Monitor | 거버넌스 체계, 가치 전달(Benefits Delivery), 위험 최적화(Risk Optimization), 자원 최적화(Resource Optimization), 이해관계자 참여(Stakeholder Engagement) |
| 관리 | APO — Align, Plan and Organize | 전략, 조직, 위험·보안 관리 등 계획과 조직화 |
| 관리 | BAI — Build, Acquire and Implement | 솔루션 구축·도입, 변경 관리(Change Management) |
| 관리 | DSS — Deliver, Service and Support | 운영, 서비스 요청·사고, 보안 서비스, 업무 연속성(BC:Business Continuity) |
| 관리 | MEA — Monitor, Evaluate and Assess | 성과·통제 체계·외부 요구 준수의 감시와 평가 |

- COBIT은 정보·기술 전반의 거버넌스·관리 프레임워크이며 보안 전용 프레임워크가 아니다. 보안 통제의 세부는 *ISO/IEC 27002*나 *NIST SP 800-53 Rev. 5* 같은 통제 목록과 함께 쓴다 → [Control Frameworks](control-frameworks.md)
- 위 구조는 COBIT 2019 기준이다. ISACA는 새 판 COBIT 7을 발표했다. COBIT 7도 다섯 영역과 40개 목표로 소개되지만, 영역 명칭과 세부 목표가 2019판과 같은지는 COBIT 7 공식 프레임워크 문서로 따로 확인해야 한다. 2019판의 영역 명칭과 목표를 COBIT 7에 그대로 적용하지 않는다.

### 5.3 점검 증거

| 영역 | 요청할 증거 | 부족한 신호 |
|------|------------|-------------|
| 정렬 | 보안 전략 문서와 사업 계획의 연결, 연간 보안 목표 | 보안 계획이 사업 계획과 무관하게 작성됨 |
| 책임 | 역할 정의서, RACI, 위험·데이터·시스템 소유자 목록 | 소유자 칸이 "IT팀"으로 일괄 기재 |
| 위험 성향 | 경영진·이사회가 승인한 위험 성향 문서 | 보안팀이 작성했지만 승인 기록 없음 |
| 위원회 | 회의록, 결정 추적표 | 보고만 있고 결정·책임자·기한 없음 |
| 보고 | 경영진·이사회 보고 자료와 주기 | 사고가 난 뒤에만 보고 |
| 독립성 | 감사 보고선, 수행·확인 분리 기록 | 운영 담당자가 자기 통제를 점검 |
| 조직 변화 | 인수·분할 시 보안 실사·통합 계획 | 연결 후에 보안 검토 |

## 관련 문서

- 다음: [Security Policy Framework](security-policy-framework.md)
- 위험 처리와 수용 승인: [Risk Treatment](../threat-modeling/risk-treatment.md)
- 직무 분리와 최소 권한: [Least Privilege](../access-control/least-privilege.md)
- 보안 설계 원칙: [Security Architecture Fundamentals](../security-architecture/security-architecture-fundamentals.md)
- 로드맵: [Governance, Risk & Compliance](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NIST CSF 2.0 | Govern 기능과 범주 |
| ISACA COBIT 2019, COBIT 7 공식 소개 자료 | 거버넌스(EDM)와 관리 영역 구분, 새 판 발표 |
| ISACA 용어집 | Due Care·Due Diligence 정의 |
| *NIST SP 800-37 Rev. 2* | 표준이 정한 역할(Authorizing Official 등) |

- 그 외 내용은 보안 거버넌스의 일반 원리와 실무 관행을 재구성한 해설이다. 역할 구성과 위원회 운영은 조직에 따라 다르다.
