# Security Operations Fundamentals

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, FIRST=Forum of Incident Response and Security Teams

## 1. 개요 (What)

보안 운영(Security Operations)은 **운영 중인 시스템을 지속적으로 지켜보면서 공격과 이상 징후를 찾아내고, 확인하고, 피해를 줄이고, 회복하고, 그 경험으로 방어를 고쳐 나가는 활동**이다.
설계·개발 단계의 보안이 결함과 공격 기회를 줄이는 일이라면, 보안 운영은 그래도 일어나는 공격을 빨리 찾아 피해를 줄이는 일이다.

건물에 비유하면 잠금장치와 방화벽(Firewall, 벽)은 설계·시공의 몫이고, 보안 운영은 CCTV를 보는 관제실, 순찰, 화재 경보 대응, 사고 후 원인 조사에 해당한다.
잠금장치가 좋아도 관제실이 화면을 보지 않거나, 경보가 울려도 누가 출동할지 정해져 있지 않으면 피해는 커진다.

NIST CSF(Cybersecurity Framework) 2.0의 여섯 기능으로 보면, 보안 운영은 Detect(탐지)·Respond(대응)·Recover(복구)와 직접 이어진다.
Govern(거버넌스)·Identify(식별)·Protect(보호)는 무엇을 지킬지, 누가 결정할지, 어떤 통제를 두었는지를 정해 운영의 기반이 된다. 여섯 기능 모두 사고 대응에 필요하며, 기반 기능이 비어 있으면 탐지·대응·복구도 제대로 돌지 않는다.

이 문서는 다섯 가지를 다룬다.
- 보안 운영이 무엇을 목표로 하는가 ([2.1 왜 필요한가](#21-왜-필요한가), [2.2 보안 운영의 기본 순환](#22-보안-운영의-기본-순환))
- SOC와 CSIRT는 무엇이 다른가 ([3.1 SOC와 CSIRT](#31-soc와-csirt))
- 어떤 기능과 역할로 구성되는가 ([3.2 보안 운영의 기능](#32-보안-운영의-기능), [3.3 역할](#33-역할))
- 이벤트·경보·사고를 어떻게 구분하는가 ([3.5 이벤트 경보 사고](#35-이벤트-경보-사고))
- 운영을 무엇으로 재는가 ([3.6 운영 지표의 개념](#36-운영-지표의-개념))

로그·SIEM·탐지·사고 대응의 세부는 이어지는 [Security Logging](security-logging.md), [SIEM & Security Data Pipeline](siem-data-pipeline.md), [Threat Detection](threat-detection.md), [Incident Response](incident-response.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 필요한가

- **예방은 완벽하지 않다.** 패치되지 않은 취약점(Vulnerability), 탈취된 자격 증명(Credential), 내부자, 공급망(Supply Chain)을 통한 침투처럼 예방 통제(Preventive Control)를 지나는 경로는 늘 남는다. 침해가 일어날 수 있다고 전제하고 설계하는 접근은 [Zero Trust](../security-architecture/zero-trust.md)와 [Resilience & Recovery](../security-architecture/resilience-recovery.md)에서도 다룬다.
- **늦게 찾을수록 피해가 커진다.** 공격자가 내부에 머무는 시간이 길수록 권한 상승(Privilege Escalation), 내부 이동(Lateral Movement), 데이터 유출, 백업 파괴까지 진행될 시간이 생긴다.
- **기록이 없으면 대응할 수 없다.** 무엇이 언제 어디서 일어났는지 알 수 없으면 피해 범위를 정할 수 없고, 격리·복구 판단도, 외부 보고도 근거가 없다.
- **사고 보고와 설명 의무가 있다.** 업종과 국가에 따라 규제기관·고객·계약 상대방에게 정해진 기한 안에 사고를 알려야 하는 경우가 있다. 기한과 대상은 법령·계약마다 다르므로 조직이 적용 대상을 확인해 둔다.

### 2.2 보안 운영의 기본 순환

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    M["감시<br>로그·텔레메트리"] --> T["분류<br>경보 Triage"]
    T --> A["분석<br>범위·영향"]
    A --> R["대응<br>격리·근절·복구"]
    R --- I(["사후 검토<br>탐지·통제 개선"]) --> M
    T --- C(["오탐<br>규칙 조정"]) --> M
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class I,C aux
```

텍스트 설명: 시스템이 남기는 로그와 텔레메트리를 감시하다가 경보가 나오면 먼저 분류(Triage)한다. 진짜 위협으로 보이면 영향 범위를 분석하고 격리·근절·복구로 대응한다.
사후 검토에서 드러난 빈틈은 어떤 로그를 더 모으고 어떤 탐지·통제를 고칠지로 되돌아간다. 오탐(False Positive)으로 판정된 경보도 그대로 닫지 않고 규칙 조정(Rule Tuning)으로 되돌려야 같은 오탐이 반복되지 않는다.

- 이 순환에서 가장 자주 끊기는 곳은 **마지막 화살표**다. 사고를 처리하고 끝내면 같은 유형의 공격을 다음에도 같은 속도로만 찾게 된다.
- 순환이 돌려면 **무엇을 지키는지**가 먼저 정해져야 한다. 자산 목록(Asset Inventory), 중요도, 정상 동작의 기준이 없으면 무엇이 이상한지도 판단할 수 없다.

### 2.3 CSF 2.0 기능과 보안 운영

| CSF 2.0 기능 | 보안 운영과의 관계 | 예 |
|-------------|------------------|----|
| Govern | 운영의 권한과 책임, 위험 허용 수준(Risk Tolerance), 보고 체계를 정한다 | 사고 선언(Incident Declaration) 권한, 외부 보고 책임자 |
| Identify | 무엇을 지킬지, 어떤 취약점이 있는지, 무엇을 개선할지 안다 | 자산 목록, 취약점 관리(Vulnerability Management), 사후 검토 결과 반영 |
| Protect | 공격을 막고 기록을 남길 기반을 둔다 | 접근 통제(Access Control), 로그 설정, 백업 |
| Detect | 공격과 이상 징후를 찾고 분석한다 | 지속적 모니터링(Continuous Monitoring), 경보 분석 |
| Respond | 확인된 사고를 관리하고 피해를 줄인다 | 분석, 격리, 내외부 소통 |
| Recover | 영향받은 자산과 운영을 되살린다 | 복구 계획 실행, 복구 상황 소통 |

- *NIST SP 800-61 Rev. 3*는 사고 대응 권고를 CSF 2.0의 기능에 맞춘 Community Profile 형식으로 정리한다. 이전 판의 단계형 수명주기보다, 사고 대응이 조직의 위험 관리(Risk Management) 전체와 이어진다는 점을 강조한다. 상세는 [Incident Response](incident-response.md)에서 다룬다.

## 3. 상세 (Details)

### 3.1 SOC와 CSIRT

SOC(Security Operations Center)와 CSIRT(Computer Security Incident Response Team)는 함께 쓰이지만 초점이 다르다.

| 구분 | SOC | CSIRT |
|------|-----|-------|
| 초점 | 지속적인 감시·탐지·분석 | 사고의 처리와 조정 |
| 시간 | 상시 운영(조직에 따라 24시간) | 사고 발생 시 집중, 평시에는 준비·훈련 |
| 대표 활동 | 경보 분류(Alert Triage), 탐지 규칙(Detection Rule) 운영, 1차 분석 | 사고 선언, 대응 지휘, 내외부 연락, 사후 검토 |
| 함께 일하는 대상 | 시스템 운영 팀, 로그 플랫폼 담당 | 경영진, 법무, 홍보, 외부 기관, 다른 CSIRT |

- 위 표는 이해를 돕는 대표적인 역할 모델이며 엄격한 경계가 아니다. 두 기능은 조직의 규모와 운영 모델에 따라 통합되거나 역할이 겹친다. 작은 조직은 한 팀이 둘 다 맡고, SOC가 사고 대응의 초기 조치와 완화를 수행하거나 CSIRT가 탐지 서비스를 제공하기도 한다.
- FIRST CSIRT Services Framework도 이벤트 관리(Event Management) 서비스를 큰 조직에서는 SOC가 전부 또는 일부 맡을 수 있다고 보며, 두 기능 사이의 인계 지점(인터페이스)을 분명히 하는 것을 중요하게 본다. NIST나 FIRST가 모든 조직에 하나의 고정된 조직 구조를 요구하지는 않는다.
- SOC는 물리적 관제실이 아니라 **조직 기능**이다. 분산된 내부 인력이나 외부 서비스로도 운영한다.
- 비슷한 이름과 구분한다.
  - PSIRT(Product Security Incident Response Team)는 **자사 제품**의 취약점을 접수·처리·공지한다 → [Vulnerability Response](../secure-development/vulnerability-response.md).
  - NOC(Network Operations Center)는 네트워크의 **가용성(Availability)·성능**을 운영한다. 장애와 공격의 징후가 겹치는 일이 많아 SOC와 연락 체계를 둔다.
  - 국가·분야 단위의 CSIRT(예: 국가 CERT, 분야별 정보 공유 조직, CERT=Computer Emergency Response Team)는 조직 간 조정과 정보 공유를 맡는다. CERT는 CSIRT와 비슷한 뜻으로 쓰이지만, 특정 조직의 고유 명칭으로도 쓰여 이름만으로 조직 형태나 권한이 같다고 볼 수는 없다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["SOC<br>감시·분류·분석"] --- E(["사고로 판단<br>에스컬레이션"]) --> C["CSIRT<br>사고 처리·조정"]
    C --- O(["격리·복구 요청"]) --> SYS["시스템 담당<br>운영 팀"]
    C --- X(["보고·연락"]) --> EXT["경영진·법무<br>외부 기관"]
    C --- F(["사후 검토 결과"]) --> S
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class E,O,X,F aux
```

텍스트 설명: SOC가 경보를 분류·분석하다 사고로 판단하면 CSIRT로 에스컬레이션한다. CSIRT는 시스템 담당 팀에 격리·복구를 요청하고, 경영진·법무·외부 기관과의 보고와 연락을 맡는다.
사후 검토 결과는 SOC로 돌아가 탐지 규칙과 분류 기준을 고친다. 한 팀이 두 기능을 모두 맡는 조직에서도 이 흐름은 같다.

### 3.2 보안 운영의 기능

| 기능 | 하는 일 | 관련 문서 |
|------|---------|-----------|
| 로그 수집과 플랫폼 운영 | 로그 원천(Log Source) 연결, 수집 누락 감시, 저장·검색 성능 유지 | [Security Logging](security-logging.md), [SIEM & Security Data Pipeline](siem-data-pipeline.md) |
| 모니터링과 경보 분류 | 경보 확인, 오탐 판정, 우선순위 지정, 에스컬레이션 | [Threat Detection](threat-detection.md) |
| 탐지 엔지니어링(Detection Engineering) | 탐지 규칙 작성·시험·조정·폐기, 탐지 커버리지(Detection Coverage) 관리 | [Threat Detection](threat-detection.md) |
| 사고 대응 | 분석, 격리, 근절, 복구, 증거 보존(Evidence Preservation), 소통, 사후 검토 | [Incident Response](incident-response.md) |
| 위협 인텔리전스 | 위협 정보 수집·검증·공유, 탐지와 우선순위에 반영 | [Threat Intelligence](threat-intelligence.md) |
| 운영 측 취약점 관리 | 운영 자산의 취약점 식별·우선순위·패치 추적 | [Vulnerability & Patch Management](vulnerability-patch-management.md) |
| 위협 헌팅과 탐지 검증 | 가설 기반 탐색, 공격자 모방으로 탐지 확인 | [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md) |
| 보고와 개선 | 운영 지표, 경영진 보고, 개선 과제 추적 | [Security Operations in Practice](security-operations-in-practice.md) |

- 모든 조직이 모든 기능을 내부에서 갖출 필요는 없다. FIRST CSIRT Services Framework도 CSIRT가 **제공할 수 있는** 서비스를 정리한 것이며 모두 제공하라는 요구는 아니다.
- 기능을 외부에 맡겨도 **결정 권한은 조직에 남는다.** 업무 중단을 수반하는 격리, 외부 보고, 위험 수용(Risk Acceptance)은 업무 맥락을 아는 내부 책임자가 결정한다.

### 3.3 역할

| 역할 | 책임 | 흔한 문제 |
|------|------|-----------|
| 보안 분석가 | 경보 분류, 1차 분석, 에스컬레이션 | 경보 과다로 피로, 맥락 정보 부족 |
| 사고 대응 담당 | 심층 분석, 대응 지휘, 증거 보존 | 평시에 훈련 기회가 없음 |
| 탐지 엔지니어 | 탐지 규칙 개발·시험·유지 | 규칙을 만들기만 하고 성능을 보지 않음 |
| 위협 헌터 | 가설 기반 탐색, 새 탐지 제안 | 분석가 업무에 밀려 헌팅 시간이 없음 |
| 로그·플랫폼 엔지니어 | 수집 파이프라인, 저장소, 연동 | 수집 누락을 아무도 모름 |
| 보안 운영 책임자 | 운영 범위·인력·지표·예산, 보고 | 지표가 경보 처리 건수에만 머묾 |
| 시스템·서비스 담당자 | 정상 동작 설명, 격리·복구 실행 | 연락처가 오래되어 사고 때 연결 안 됨 |
| 법무·개인정보·홍보 | 법적 판단, 개인정보 침해 판단, 대외 소통 | 사고가 커진 뒤에야 참여 |

- 분석가를 숙련도에 따라 1·2·3단계(Tier)로 나누는 계층형 업무 분담은 업계에서 널리 쓰는 운영 모델이며 표준이 강제하는 구조는 아니다. 흔히 Tier 1은 경보 감시·초기 분류·에스컬레이션, Tier 2는 심층 분석·범위 파악·대응 조치, Tier 3은 고급 분석·탐지 엔지니어링·헌팅을 맡는다. 단계 사이의 인계가 많아지면 분석이 끊기므로, 경보 유형별로 한 사람이 끝까지 맡거나 자동화로 1차 분류를 줄이는 방식도 쓴다.
- 사람이 적은 조직일수록 **시스템 담당자와의 연락 체계**가 중요하다. 격리·복구는 대부분 보안 팀이 아니라 그 시스템을 운영하는 팀이 실행한다.

### 3.4 운영 모델과 사람·절차·기술

**운영 모델**

| 모델 | 특징 | 주의 |
|------|------|------|
| 내부 운영 | 업무 맥락을 잘 알고 대응 결정이 빠름 | 상시 운영 인력과 숙련도 확보가 어려움 |
| 외부 위탁 | MSSP(Managed Security Service Provider)·MDR(Managed Detection and Response) 서비스로 상시 감시 확보. 포함되는 탐지·조사·대응 범위는 계약과 서비스 수준에 따라 다름 | 외부는 업무 맥락을 모름. 경보 인계 기준, 대응 범위, 로그 접근 권한, 계약상 응답 시간을 명확히 |
| 혼합 | 상시 감시는 외부, 분석·대응 결정은 내부 등 | 책임이 넘어가는 지점이 빈틈이 되기 쉬움 |

**사람·절차·기술**

| 요소 | 최소한 갖출 것 |
|------|---------------|
| 사람 | 경보를 보는 사람과 시간대, 사고 선언 권한자, 야간·휴일 연락 체계 |
| 절차 | 경보 분류 기준, 에스컬레이션 기준, 대응 절차서, 보고·연락 목록, 사후 검토 절차 |
| 기술 | 핵심 로그 원천의 수집, 검색·상관분석 도구(SIEM:Security Information and Event Management), 단말 탐지·대응(EDR:Endpoint Detection and Response), 사례 관리 도구(Case Management Tool) |

- 대응 절차서는 실무에서 흔히 두 수준으로 나눈다. Playbook은 사고 유형별 **판단·의사결정·대응 흐름**을, Runbook은 개별 작업의 **실행 절차·명령·체크리스트**를 강조한다. 예를 들어 랜섬웨어 Playbook은 분류·격리 여부·보고 기준을, 단말 격리 Runbook은 EDR에서 수행할 작업 순서를 담는다. 다만 표준이 정한 고정 정의는 없고, 두 용어를 같은 뜻으로 쓰거나 Playbook에 기술 절차까지 담는 공식 가이드도 있다.
- 도구를 먼저 사고 나중에 로그 원천과 절차를 맞추면, 도구는 있지만 정작 중요한 시스템의 로그가 빠진 상태가 되기 쉽다. **지킬 자산과 탐지할 위협에서 출발해** 필요한 로그와 도구를 정한다.
- 자동화 도구(SOAR:Security Orchestration, Automation and Response)는 반복 작업을 줄이지만, 업무를 중단시키는 조치(계정 정지·시스템 격리)는 자동화 범위와 승인 조건을 미리 정한다.

### 3.5 이벤트 경보 사고

운영에서 가장 먼저 맞춰야 할 것은 용어다.

| 용어 | 의미 | 예 |
|------|------|----|
| 이벤트(Event) | 컴퓨팅 자산과 관련해 관찰할 수 있는 모든 발생 | 로그인, 소프트웨어 업데이트, 트랜잭션 처리 |
| 이상 이벤트(Adverse Event) | 원인과 관계없이 부정적 결과와 연관된 이벤트. 사이버 공격만이 아니라 정전·자연재해도 포함된다 | 악성코드 실행, 정전 |
| 경보(Alert) | 탐지 규칙이나 분석이 사람의 확인이 필요하다고 표시한 것 | "한 계정이 처음 보는 국가에서 로그인" |
| 사고(Cybersecurity Incident) | 적법한 권한 없이 정보나 정보시스템의 기밀성(Confidentiality)·무결성(Integrity)·가용성을 실제로 또는 임박하게 위협하는 일, 또는 법률·보안 정책(Security Policy)·보안 절차·허용 가능한 사용 정책을 위반하거나 위반이 임박한 일 | 무단 접근, 데이터 유출, 악성코드 감염 |

- 세 용어는 **개념적 구분**이며, 모든 이벤트가 이 순서로 승격되는 필수 단계가 아니다. 이상 이벤트가 모두 보안 사고인 것도 아니다. 추가 분석으로 정보·시스템에 대한 실제·임박한 위협이나 정책 위반이 확인될 때 사고로 판단한다.
- **경보가 곧 사고는 아니다.** 대부분의 경보는 분류 단계에서 오탐이나 무해한 활동으로 닫힌다. 반대로 경보 없이 제보·외부 통보로 사고를 알게 되는 경우도 있다.
- **사고 선언의 기준과 권한**을 미리 정한다. 선언 시점에 따라 대응 체계 가동, 증거 보존, 외부 보고 기한 계산이 달라진다.
- 사고의 **심각도 등급**은 영향받은 자산의 중요도, 데이터 민감도, 영향 범위, 업무 중단 정도로 정한다. 등급 체계는 조직이 정하며, 등급마다 연락 대상과 응답 시간을 묶어 둔다.

### 3.6 운영 지표의 개념

지표는 보안 운영이 **제대로 보고 있는지, 제때 대응하는지, 나아지고 있는지**를 판단하는 수단이다.

| 지표 유형 | 보는 것 | 예 |
|----------|---------|----|
| 가시성(Visibility) | 지켜야 할 자산과 로그가 실제로 수집되는가 | 핵심 자산 중 로그 수집 비율, 수집 중단 건수 |
| 탐지 범위 | 우려하는 공격 기법을 탐지할 수 있는가 | 우선순위 공격 기법 중 검증된 탐지 규칙이 있는 비율 |
| 경보 품질 | 경보가 쓸모 있는가 | 오탐 비율, 규칙별 경보량 |
| 속도 | 얼마나 빨리 찾고 대응하는가 | MTTD(Mean Time to Detect), MTTR(Mean Time to Respond·Recover 등) |
| 개선 | 배운 것이 반영되는가 | 사후 검토 개선 과제의 완료율, 같은 유형 사고의 재발 |

- MTTR의 R은 조직과 측정 문맥에 따라 대응(Respond)·복구(Recover)·해결(Resolve)·수리(Repair)·복원(Restore) 등으로 다르게 쓰인다. 경보부터 대응 완료까지를 재는 MTTR과 서비스 장애부터 정상화까지를 재는 MTTR은 이름이 같아도 다른 지표다.
- 그래서 지표를 정할 때 최소한 네 가지를 적는다: ① 약어의 확장형과 측정 대상(사고·장애·취약점) ② 시작 시점(최초 발생·탐지·경보 생성·담당자 인지) ③ 종료 시점(최초 대응·격리·해결·정상화) ④ 업무시간만 세는지 경과 시간을 세는지. 정의가 다르면 조직 간은 물론 같은 조직의 기간 간에도 직접 비교할 수 없다.
- **처리 건수 자체는 성과가 아니다.** 경보 처리 건수를 목표로 삼으면 분석 없이 닫는 경보가 늘고, 오탐을 줄이려는 노력이 오히려 실적을 깎는 것처럼 보인다.
- 평균은 오래 걸린 소수의 중대 사고를 가린다. 중앙값·분포, 심각도별 값을 함께 본다.
- 지표의 정의·측정·해석은 [Security Operations in Practice](security-operations-in-practice.md)에서 다룬다.

### 3.7 어디에 쓰이는가

| 영역 | 보안 운영 적용 |
|------|---------------|
| Web·API | 인증 실패·비정상 요청 패턴 감시, WAF(Web Application Firewall)·애플리케이션 로그 연계, 계정 탈취(Account Takeover) 대응 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 관리 평면(Management Plane) 로그와 계정·역할 활동 감시, 공동 책임(Shared Responsibility)에 따른 사업자와의 대응 분담 → [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md) |
| 5G | 시그널링 이상 감시, 사업자 간 연결(로밍) 감시, 가상화된 망 기능(Virtualized Network Function)과 관리 인터페이스 감시 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | 프롬프트·도구 호출(Tool Calling) 기록, 오남용 탐지, AI를 쓰는 분석 도구 결과의 사람 검증 → [AI Security](../../ai-security/README.md) |
| 신원 | 로그인 이상·토큰 재사용(Token Replay) 탐지, 세션 무효화(Session Invalidation)를 대응 수단으로 → [Identity Attacks](../pki-identity/identity-attacks.md), [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md) |
| 특권 접근 | 특권 계정(Privileged Account) 사용과 권한 변경 감시 → [PAM](../access-control/pam.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 자산 목록 없이 도구부터 도입 | 중요한 시스템의 로그가 빠져 공격이 보이지 않음 | 자산 중요도에서 출발해 로그 원천·탐지 우선순위 결정 |
| 로그 수집 중단을 감시하지 않음 | 공격자가 로그를 끄거나 수집이 멈춰도 모름 | 원천별 수집 상태 감시와 중단 경보 |
| 경보를 볼 사람과 시간대가 정해지지 않음 | 야간·휴일 경보가 다음 날 확인됨 | 운영 시간대·당번·외부 위탁 범위 명시 |
| 오탐을 닫기만 하고 규칙을 고치지 않음 | 경보 피로(Alert Fatigue), 진짜 경보를 놓침 | 오탐 판정을 규칙 조정으로 되돌림 |
| 사고 선언 기준과 권한이 없음 | 대응 지연, 외부 보고 기한 놓침 | 선언 기준·권한자·대리자 지정 |
| 외부 위탁 후 인계 기준이 모호 | 외부는 알렸다고, 내부는 못 받았다고 함 | 경보 인계 기준·대응 범위·응답 시간을 계약과 절차에 명시 |
| 업무 중단 조치를 아무 조건 없이 자동화 | 오탐 하나로 서비스 중단 | 자동화 범위와 승인 조건 사전 정의 |
| 시스템 담당자 연락처가 오래됨 | 격리·복구가 늦어짐 | 연락 목록 정기 점검, 훈련으로 확인 |
| 사후 검토를 하지 않거나 과제를 추적하지 않음 | 같은 사고가 반복 | 사후 검토 과제의 책임자·기한·완료 추적 |
| 처리 건수만 지표로 삼음 | 분석 없이 닫는 경보 증가 | 가시성·탐지 범위·품질·개선 지표를 함께 봄 |

점검 시 확인할 것: 보안 운영의 범위와 대상 자산, SOC·CSIRT 역할과 경계, 운영 시간대와 연락 체계, 경보 분류·에스컬레이션·사고 선언 기준, 대응 절차서와 훈련 기록, 외부 위탁 시 인계 기준과 계약상 응답 시간, 로그 수집 상태 감시, 자동화 조치의 승인 조건, 운영 지표의 정의, 사후 검토 과제의 추적 기록.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 CSF 2.0의 탐지·대응·복구 범주

CSF 2.0은 각 기능을 범주(Category)로 나눈다. 보안 운영과 직접 이어지는 범주는 다음과 같다.

| 기능 | 범주 | 보안 운영에서의 의미 |
|------|------|---------------------|
| Detect | Continuous Monitoring | 자산을 지속적으로 감시해 이상과 침해 징후를 찾는다 |
| Detect | Adverse Event Analysis | 이상 이벤트를 분석해 공격과 사고를 판단한다 |
| Respond | Incident Management | 사고 대응을 관리한다 |
| Respond | Incident Analysis | 사고를 조사해 원인과 범위를 파악한다 |
| Respond | Incident Response Reporting and Communication | 내외부 이해관계자와 대응 상황을 소통한다 |
| Respond | Incident Mitigation | 사고의 확산을 막고 영향을 줄인다 |
| Recover | Incident Recovery Plan Execution | 복구 활동을 수행한다 |
| Recover | Incident Recovery Communication | 복구 상황을 소통한다 |

- Identify 기능의 Improvement 범주는 개선 기회를 식별하고, 평가 결과와 사고·훈련의 교훈을 조직의 위험 관리와 보안 활동 개선에 반영한다. *NIST SP 800-61 Rev. 3*도 사고 대응 경험을 조직 전체의 사이버 위험 관리에 반영하도록 강조한다.
- 따라서 사후 검토는 사고가 끝난 뒤 한 번 하는 별도 단계라기보다, 대응 중에도 교훈을 지속적으로 개선에 반영하는 활동이다. 이 개선이 Improvement 범주 하나에만 한정되는 것은 아니며, 교훈은 거버넌스·보호 통제·탐지·대응 절차 어디로든 돌아갈 수 있다.

### 5.2 FIRST CSIRT Services Framework의 서비스 영역

FIRST CSIRT Services Framework는 CSIRT 서비스를 다섯 영역으로 정리한다.

| 서비스 영역 | 내용 |
|------------|------|
| Information Security Event Management | 이벤트 감시·탐지·분석 |
| Information Security Incident Management | 사고 접수·분석·완화·복구·조정 |
| Vulnerability Management | 취약점 정보의 발견·분석·조정·공개 |
| Situational Awareness | 내부·외부 상황 정보의 수집·분석·전파 |
| Knowledge Transfer | 교육, 훈련, 자문, 인식 제고 |

- 조직은 이 구조로 **어떤 서비스를 누구에게 제공하는지**를 정의하고, 제공하지 않는 서비스는 누가 맡는지(외부 위탁·상위 CSIRT)를 밝힌다.

### 5.3 지속적 모니터링 프로그램

*NIST SP 800-137*은 ISCM(Information Security Continuous Monitoring)을 조직 위험 관리를 위한 지속적 인식(Ongoing Awareness)으로 보고, 다음 순환으로 운영하도록 권고한다.

1. 전략 정의(Define ISCM Strategy): 무엇을 왜 감시할지, 위험 허용 수준과 연결
2. 프로그램 수립(Establish ISCM Program): 지표, 감시 주기, 평가 방법
3. 구현: 수집과 분석
4. 분석과 보고: 결과를 의사결정자에게 전달
5. 대응: 발견사항에 대한 기술적·관리적·운영적 위험 대응. 위험 완화(Mitigate), 수용(Accept), 이전·공유(Transfer/Share), 회피·거부(Avoid/Reject)
6. 검토와 갱신(Review and Update): 전략과 프로그램 조정

- 여기서 대응은 분석가가 경보에 대응하는 행위가 아니라, ISCM 결과를 바탕으로 조직이 위험 처리(Risk Treatment) 방식을 결정하고 실행하는 관리 활동이다.
- ISCM은 자산·위협·취약점·보안 통제(Security Control) 효과에 대한 가시성을 확보해 위험 상태를 지속적으로 보는 관리 프로그램이며, SOC의 실시간 위협 탐지와 겹치지만 같지는 않다. SOC 활동과 데이터는 ISCM의 일부로 쓰일 수 있고, 둘을 연결하면 탐지 결과가 통제 개선과 위험 판단으로 이어진다.

### 5.4 보안 운영 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 범위 | 운영 대상 자산 목록과 중요도 | 자산 목록과 로그 수집 대상이 일치하지 않음 |
| 조직 | SOC·CSIRT 역할 정의, 에스컬레이션 경로 | 사고 선언 권한자가 정해지지 않음 |
| 가시성 | 로그 원천별 수집 현황, 수집 중단 경보 기록 | 수집 중단을 사후에야 발견 |
| 탐지 | 탐지 규칙 목록과 시험·조정 기록 | 오래 경보가 없는 규칙이 검증 없이 유지됨 |
| 대응 | 대응 절차서, 사례 기록, 훈련 결과 | 절차서 갱신 기록이 없음 |
| 외부 위탁 | 계약상 범위·응답 시간, 인계 기록 | 인계 후 처리 결과가 추적되지 않음 |
| 개선 | 사후 검토 보고서와 과제 추적 | 같은 원인의 사고가 반복됨 |
| 지표 | 지표 정의서, 보고 기록 | MTTD·MTTR의 시작·종료 시점 정의가 없음 |

## 관련 문서

- 다음: [Security Logging](security-logging.md)
- 침해 전제(Assume Breach)와 복구 설계: [Resilience & Recovery](../security-architecture/resilience-recovery.md), [Zero Trust](../security-architecture/zero-trust.md)
- 제품 제조사의 취약점 대응: [Vulnerability Response](../secure-development/vulnerability-response.md)
- 위험 판단과 우선순위: [Risk Assessment](../threat-modeling/risk-assessment.md), [Risk Scoring](../threat-modeling/risk-scoring.md)
- 로드맵: [Security Operations](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NIST CSF 2.0 | 여섯 기능, 탐지·대응·복구 범주, Improvement 범주 |
| *NIST SP 800-61 Rev. 3* | CSF 2.0 기반 사고 대응, 이벤트·이상 이벤트·사고의 정의 |
| *NIST SP 800-137* | ISCM의 정의와 운영 순환 |
| FIRST CSIRT Services Framework | CSIRT 서비스 영역과 선택적 제공, SOC와의 역할 분담 |
