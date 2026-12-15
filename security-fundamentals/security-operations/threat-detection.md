# Threat Detection

> 약어: MITRE=미국 비영리 연구기관(ATT&CK·D3FEND·ATLAS 운영), RFC=IETF 표준 문서(Request for Comments), IETF=인터넷 표준화 기구(Internet Engineering Task Force)

## 1. 개요 (What)

위협 탐지(Threat Detection)는 **수집한 로그와 텔레메트리에서 공격이나 그 징후를 골라내, 사람이 확인해야 할 경보로 만드는 일**이다.
탐지 엔지니어링(Detection Engineering)은 탐지를 **요구 정의 → 작성 → 시험 → 배포 → 운영 → 개선·폐기**의 수명주기로 다루는 실무 분야다. 탐지 규칙(Detection Rule)을 소프트웨어처럼 설계하고, 검증하고, 버전을 관리한다.

화재 감지기에 비유하면, 연기 감지기·열 감지기·가스 감지기는 각각 다른 신호를 본다. 너무 예민하면 요리할 때마다 울려 사람들이 감지기를 떼어 버리고, 너무 둔하면 불이 번진 뒤에야 울린다. 감지기를 단 뒤 실제로 울리는지 시험하지 않으면, 달려 있다는 사실만으로는 안전을 말할 수 없다.

이 문서는 다섯 가지를 다룬다.
- 탐지 방식에는 무엇이 있는가 ([3.1 탐지 방식](#31-탐지-방식))
- 무엇을 탐지할지 어떻게 정하고 범위를 재는가 ([3.2 무엇을 탐지할지 정하기](#32-무엇을-탐지할지-정하기), [3.3 탐지 커버리지(Detection Coverage)](#33-탐지-커버리지))
- 탐지를 어떻게 만들고 관리하는가 ([3.4 탐지 엔지니어링 수명주기](#34-탐지-엔지니어링-수명주기), [3.5 Detection-as-Code와 Sigma](#35-detection-as-code와-sigma))
- 경보의 품질과 오탐(False Positive)을 어떻게 관리하는가 ([3.6 경보 품질과 오탐 관리](#36-경보-품질과-오탐-관리))
- 경보를 어떻게 분류하는가 ([3.7 경보 분류(Alert Triage)](#37-경보-분류))

로그 수집과 상관분석의 구조는 [SIEM & Security Data Pipeline](siem-data-pipeline.md), 경보가 사고로 이어진 뒤의 대응은 [Incident Response](incident-response.md), 분석가가 가설을 세워 능동적으로 찾는 활동은 [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 탐지가 어려운 이유

- **공격자도 정상 도구를 쓴다.** 운영체제에 기본으로 있는 관리 도구, 원격 접속 도구, 정상 계정을 쓰는 공격(Living off the Land)은 악성 파일이 없어 시그니처로 잡히지 않는다. 같은 명령을 관리자가 쓰면 정상이고 공격자가 쓰면 공격이다.
- **정상 활동이 압도적으로 많다.** 공격 이벤트는 전체 로그 중 극히 일부다. 조금만 넓게 잡아도 경보가 넘친다.
- **공격자는 바꿀 수 있는 것부터 바꾼다.** 파일 해시나 IP(Internet Protocol) 주소는 쉽게 바꾸지만, 공격 목표를 이루는 행동 방식은 바꾸기 어렵다.
- **환경이 계속 바뀐다.** 로그 원천의 형식 변경, 새 시스템 도입, 업무 방식 변화가 탐지를 조용히 무력화하거나 오탐을 늘린다.

Pyramid of Pain은 David Bianco가 제시한 개념으로, 탐지·차단된 지표를 공격자가 바꾸는 데 드는 상대적 노력을 6단계로 나타낸다. *RFC 9424*도 지표 유형을 설명하며 이 개념을 다룬다. 일반적으로 위쪽 지표일수록 공격자의 변경 부담이 커서, 그 수준에서 탐지하면 공격자에게 주는 비용이 크다.

| 수준 | 예 | 공격자가 바꾸기 |
|------|----|----------------|
| TTP(Tactics, Techniques, and Procedures) | 자격 증명(Credential) 덤프 후 원격 실행으로 내부 이동(Lateral Movement) | 매우 어려움(Tough) |
| 도구 | 특정 공격 도구 | 어려움(Challenging) |
| 네트워크·호스트 흔적(Network/Host Artifacts) | 특이한 User-Agent, 레지스트리 키, 파일 경로 | 번거로움(Annoying) |
| 도메인 이름 | 명령·제어(Command and Control) 도메인 | 간단함(Simple) |
| IP 주소 | 명령·제어 서버 주소 | 쉬움(Easy) |
| 해시 값 | 악성 파일 해시 | 매우 쉬움(Trivial) |

- 이 순서는 일반적인 경향이며 절대 법칙은 아니다. 공격자가 다른 도구·기법을 이미 갖추고 있으면 위쪽 수준도 쉽게 바꿀 수 있다.
- 아래 수준의 지표도 쓸모가 있다. 이미 알려진 공격을 빠르고 확실하게 잡는다. 다만 **그것만으로는 변형된 공격을 놓친다.** 그래서 행동(TTP) 기반 탐지를 함께 둔다.

### 2.2 오탐과 미탐

| 실제 \ 경보 | 경보 있음 | 경보 없음 |
|------------|----------|----------|
| 공격 | 정탐(True Positive) | 미탐(False Negative) |
| 공격 아님 | 오탐(False Positive) | 정상(True Negative) |

- 실무에서는 **규칙은 맞게 동작했지만 승인된 정상 활동이라 대응이 필요 없는 경보**(예: 승인된 관리 작업)를 따로 구분하기도 한다. 이런 경보는 규칙을 고치기보다 맥락(승인된 작업 목록)을 보강한다.
- 이런 경보를 부르는 판정 이름은 표준화되어 있지 않다. 무엇을 "Positive"로 정의했는가(규칙이 노린 행위인가, 악의적 행위인가)에 따라 같은 경보를 정탐으로도 오탐으로도 분류할 수 있으므로, 조직이 판정 분류를 정의해 두고 일관되게 쓴다.
- 오탐과 미탐은 서로 당긴다. 조건을 좁히면 오탐은 줄지만 미탐이 늘고, 넓히면 반대가 된다. **어느 쪽을 감수할지는 대상의 중요도로 정한다.** 핵심 자산의 특권 계정 활동은 오탐을 감수하고 넓게, 일반 업무 시스템의 잡음 많은 이벤트는 좁게 잡는다.
- 미탐은 경보가 없으니 보이지 않는다. 그래서 공격 재현과 헌팅으로 **일부러 찾아야** 드러난다([5.3 탐지 시험](#53-탐지-시험)).

## 3. 상세 (Details)

### 3.1 탐지 방식

| 방식 | 원리 | 강점 | 약점 |
|------|------|------|------|
| 시그니처·지표 일치 | 알려진 악성 해시·주소·도메인·패턴과 비교 | 확실하고 빠름, 오탐 적음 | 변형·신규 공격을 놓침, 지표가 빨리 낡음 |
| 행위(TTP) 기반 규칙 | 공격 기법이 남기는 행동 패턴을 조건으로 정의 | 도구가 바뀌어도 잡을 수 있음 | 정상 관리 행위와 구별하기 어려워 조정 필요 |
| 이상 탐지(Anomaly Detection) | 사용자·시스템의 평소 행동 기준선(Baseline)에서 벗어남을 찾음 | 알려지지 않은 공격 가능성 | 기준선 품질에 의존, 오탐이 많고 이유 설명이 어려울 수 있음 |
| 위협 인텔리전스(Threat Intelligence) 기반 | 최근 위협 정보의 지표·기법을 탐지에 반영 | 지금 활동하는 위협에 집중 | 정보의 신뢰도·유효기간 관리 필요 |

- 한 방식으로 충분한 경우는 드물다. 알려진 위협은 지표로 빠르게, 기법은 행위 규칙으로, 남은 빈틈은 이상 탐지와 헌팅으로 메운다.
- 기계 학습(ML:Machine Learning)을 쓰는 탐지도 결국 이상 탐지나 분류의 한 형태다. 탐지 품질은 기준선과 학습 데이터(Training Data)의 정확성·완전성(Completeness)·최신성·대표성에 달려 있다. 대표성이 없거나 편향·오염된 데이터, 이미 침해된 상태에서 만든 기준선은 오탐과 미탐을 늘린다. 결과를 분석가가 이해하고 검증할 수 있어야 대응으로 이어진다.
- 위협 정보의 수집·검증·유효기간 관리는 [Threat Intelligence](threat-intelligence.md)에서 다룬다.

### 3.2 무엇을 탐지할지 정하기

탐지는 "규칙을 많이 만드는 것"이 아니라 **우려하는 공격을 정하고 거꾸로 내려오는 것**이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    T["위협 모델<br>위협 정보"] --> P["우선순위<br>공격 기법"]
    P --> D["필요한 로그<br>원천·필드"]
    D --> R["탐지 작성<br>규칙·분석"]
    R --> V["시험·검증"]
    D --- G(["로그 없음<br>수집 요청"]) --> L["로깅·수집 보강"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class G aux
```

텍스트 설명: 위협 모델(Threat Model)과 위협 정보에서 우리 조직이 우려하는 공격 기법의 우선순위를 정하고, 그 기법을 보려면 어떤 로그 원천과 필드가 필요한지 확인한다. 로그가 있으면 탐지를 작성하고 시험한다.
필요한 로그가 없으면 탐지를 만들 수 없으므로, 로깅·수집을 보강하는 요청으로 돌아간다.

- 우선순위 근거: 조직의 위협 모델([Threat Modeling](../threat-modeling/README.md)), 같은 업종을 노린 공격의 기법, 최근 사고와 훈련 결과, 핵심 자산으로 가는 공격 경로(Attack Path).
- MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge)은 실제로 관찰된 공격자 행동을 **전술(Tactic, 왜) → 기법(Technique, 어떻게) → 하위 기법(Sub-technique) → 절차(Procedure, 구체적 구현)** 로 정리한 지식베이스다. 탐지 대상을 공통 언어로 말하고, 기법별로 어떤 데이터로 탐지할 수 있는지 참고하는 데 쓴다. 구조는 [5.1 ATT&CK의 구조](#51-attck의-구조)에 있다.
- ATT&CK은 체크리스트가 아니다. 모든 기법을 같은 무게로 다룰 필요는 없고, 조직에 의미 있는 기법부터 깊게 다룬다.

### 3.3 탐지 커버리지

탐지 커버리지는 우려하는 기법 중 **실제로 탐지할 수 있는 비율**이다. ATT&CK 기법 표에 색을 칠해 보여 주는 방식(히트맵)이 흔하지만, 칠하는 기준이 중요하다.

| 수준 | 의미 |
|------|------|
| 없음 | 필요한 로그도 규칙도 없음 |
| 데이터만 있음 | 로그는 수집되지만 규칙이 없음. 헌팅·조사에는 쓸 수 있음 |
| 규칙 있음 | 규칙이 있지만 실제 공격으로 시험하지 않음 |
| 검증됨 | 공격 재현으로 경보가 나는 것을 확인함 |
| 운영 중 | 검증됐고, 오탐 수준이 감당 가능하며, 경보 처리 절차가 있음 |

- 이 5단계는 실무에서 쓰는 성숙도 모델(Maturity Model)이며 MITRE·NIST·Sigma가 정한 단계가 아니다. "운영 중"도 품질을 보장하지 않는다. 운영 중에도 오탐·미탐, 데이터 누락, 규칙 노후화가 생긴다.
- **"기법에 규칙이 하나 있다"는 "그 기법을 탐지한다"와 다르다.** 한 기법도 구현 방법(절차)이 여러 가지라, 규칙 하나는 그중 일부만 잡는 경우가 많다.
- 커버리지는 넓이(기법 수)만이 아니라 **깊이(절차 변형, 우회 내성)** 와 **신뢰(시험 여부)** 로 본다.
- MITRE D3FEND는 방어 대응책(Defensive Countermeasures)의 기술 개념과, 그것이 공격 기법·디지털 자산(Digital Artifact)과 맺는 관계를 정리한 지식 그래프(Knowledge Graph)다. 탐지·격리 같은 대응책이 어떤 기법과 관련되는지 살펴보는 데 참고할 수 있다. 특정 대응책을 처방하거나, 우선순위를 정하거나, 효과를 보장하지는 않는다.

### 3.4 탐지 엔지니어링 수명주기

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    Q["요구 정의<br>기법·가설"] --> W["작성<br>규칙·대응 안내"]
    W --> X["시험<br>표본·재현·과거 데이터"]
    X --> Y["배포<br>관찰 모드부터"]
    Y --> Z["운영·조정<br>지표·오탐"]
    Z --- U(["원천 변경·성능 저하<br>재검토·폐기"]) --> Q
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class U aux
```

텍스트 설명: 탐지할 기법이나 가설을 정하고, 규칙과 함께 경보를 받은 분석가가 볼 대응 안내를 작성한다. 표본 로그, 공격 재현, 과거 데이터로 시험한 뒤, 처음에는 경보를 분석가에게 보내지 않는 관찰 모드로 배포해 경보량과 오탐을 확인한다.
운영 중에는 규칙별 지표를 보며 조정하고, 로그 원천이 바뀌거나 성능이 떨어진 규칙은 다시 요구 정의로 돌아가 고치거나 폐기한다.

이 흐름은 실무에서 쓰는 개념 모델이며 표준이 정한 단계는 아니다. 단계마다 남길 것:

| 단계 | 남길 것 |
|------|--------|
| 요구 정의 | 어떤 기법·위협을 왜 탐지하는가, 필요한 로그 원천 |
| 작성 | 규칙, 탐지 논리(Detection Logic) 설명, 알려진 오탐 원인, 심각도, 분석가용 대응 안내 |
| 시험 | 시험 방법과 결과(정탐·오탐 사례) |
| 배포 | 승인자, 배포 시각, 버전 |
| 운영 | 경보량, 정탐률, 조정 이력, 마지막 시험일 |
| 폐기 | 폐기 사유, 대체 탐지 |

### 3.5 Detection-as-Code와 Sigma

Detection-as-Code는 탐지 규칙을 **코드처럼** 다루는 실무 방식이다.

| 실천 | 내용 |
|------|------|
| 버전 관리(Version Control) | 규칙을 저장소에 두고 변경 이력·작성자·사유를 남김 |
| 리뷰 | 다른 엔지니어가 논리·오탐 가능성·성능을 검토한 뒤 병합 |
| 자동 시험(Automated Testing) | 변경마다 표본 로그로 정탐·오탐 시험, 문법·필드 검사 |
| 자동 배포 | 승인된 버전만 파이프라인으로 SIEM에 배포 |
| 되돌리기(Rollback) | 문제가 생긴 규칙을 이전 버전으로 복구 |

- 이렇게 하면 "누가 언제 왜 이 규칙을 껐는가"가 기록으로 남는다. 탐지 기능의 변경은 감사 대상이다([SIEM & Security Data Pipeline 3.9 파이프라인 자체의 보안](siem-data-pipeline.md#39-파이프라인-자체의-보안)).
- 규칙 저장소와 배포 파이프라인은 탐지를 끌 수 있는 권한이 모인 곳이므로, [CI/CD Pipeline Security](../secure-development/cicd-pipeline-security.md)와 같은 수준으로 보호한다.

**Sigma**는 특정 SIEM에 묶이지 않는 개방형 탐지 규칙 형식이다. 로그 원천과 탐지 조건을 YAML(YAML Ain't Markup Language)로 쓰고, pySigma 같은 변환 도구로 각 SIEM·검색 엔진의 질의 형식으로 바꾼다.

```yaml
title: Security Audit Log Cleared
id: 00000000-0000-0000-0000-000000000000   # 예시용 값. 실제로는 고유 UUID
status: experimental
description: Windows 보안 감사 로그가 삭제됨
logsource:
  product: windows
  service: security
detection:
  selection:
    EventID: 1102
  condition: selection
falsepositives:
  - 승인된 로그 정리 작업
level: high
tags:
  - attack.defense-impairment
  - attack.t1685.005
```

위 규칙은 Windows 보안 감사 로그 삭제 이벤트(1102)를 찾는다. `logsource`는 어떤 로그를 볼지, `detection`은 조건을, `falsepositives`는 알려진 오탐 원인을, `tags`는 연결된 ATT&CK 전술·기법을 적는다.

- 변환 결과가 모든 제품에서 똑같이 동작하지는 않는다. 대상 제품의 필드 구조, 데이터 매핑, 변환 파이프라인(Processing Pipeline)에 따라 실제 탐지 결과가 달라지므로, 변환 후에도 대상 환경에서 시험한다.
- 다른 목적의 규칙 형식도 함께 쓰인다. 파일·프로세스 메모리의 문자열·바이너리 패턴과 조건은 YARA, 네트워크 트래픽의 프로토콜·주소·포트·페이로드 조건은 Snort·Suricata 규칙이 대표적이다.

### 3.6 경보 품질과 오탐 관리

좋은 경보는 **분석가가 받자마자 무엇을 확인할지 아는 경보**다.

| 경보에 담을 것 | 예 |
|---------------|----|
| 무엇이 탐지되었나 | 규칙 이름, 탐지 논리 요약, 관련 ATT&CK 기법 |
| 누구·무엇이 관련되었나 | 사용자, 호스트, 자산 중요도, 관련 프로세스·주소 |
| 왜 의심스러운가 | 조건에 맞은 근거 값, 평소와의 차이 |
| 얼마나 급한가 | 심각도와 신뢰도 |
| 다음에 무엇을 하나 | 확인 절차·Runbook 링크, 에스컬레이션 기준 |

**오탐을 줄이는 방법과 함정**

| 방법 | 주의 |
|------|------|
| 조건 정교화 | 너무 좁히면 변형을 놓침. 조정 후 재시험 |
| 예외(허용 목록(Allowlist)) | 넓은 예외는 공격자가 숨는 곳이 됨. 범위를 좁히고(계정+호스트+명령), 사유·승인자·만료일을 두고 주기적으로 검토 |
| 맥락 보강 | 승인된 관리 작업, 정기 배치 작업 정보를 붙여 분석가가 빨리 닫게 함 |
| 묶기·중복 억제 | 같은 원인의 경보 여러 건을 하나로. 억제 기간 동안 새 정보가 묻히지 않게 |
| 심각도 조정 | 오탐이 많은 규칙은 바로 끄지 말고 낮은 등급·위험 점수(Risk Score) 누적용으로 돌리는 방법도 있음 |

- **규칙을 끄는 것은 마지막 수단이다.** 끄기 전에 그 규칙만 보던 기법이 무엇인지, 대체 탐지가 있는지 확인하고 기록한다.
- 경보 피로(Alert Fatigue)는 분석가 탓이 아니라 탐지 설계의 문제다. 규칙별 경보량과 정탐률을 보고, 하루 처리 가능한 양을 넘는 규칙부터 고친다.

### 3.7 경보 분류

경보 분류(Triage)는 경보가 진짜 위협인지, 얼마나 급한지를 빠르게 판단해 처리 경로를 정하는 일이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TD
    A["경보 확인"] --> B["맥락 수집<br>자산·사용자·전후 활동"]
    B --> C{"판단"}
    C -->|"오탐"| D["종료·사유 기록<br>규칙 조정 요청"]
    C -->|"승인된 정상 활동"| E["종료·사유 기록<br>맥락 보강"]
    C -->|"정탐·불확실"| F["에스컬레이션<br>사고 대응"]
```

텍스트 설명: 분석가는 경보를 확인하고 자산·사용자 정보와 전후 활동을 모아 판단한다. 오탐이면 사유를 기록해 종료하고 규칙 조정을 요청한다.
규칙은 맞게 동작했지만 승인된 정상 활동이면 사유를 기록해 종료하고 승인된 작업 목록 같은 맥락을 보강한다. 정탐이거나 확신할 수 없으면 에스컬레이션해 사고 대응으로 넘긴다.

- **종료 사유를 반드시 남긴다.** 사유 없이 닫힌 경보는 규칙 개선에도, 나중의 조사에도 쓸 수 없다.
- 확신할 수 없으면 닫지 말고 올린다. 분류 단계의 목표는 완전한 조사가 아니라 **놓치지 않는 것**이다.
- 같은 사용자·호스트의 다른 경보를 함께 본다. 약한 경보 여러 개가 한 공격의 조각일 수 있다.
- 사고 선언 기준과 이후 절차는 [Incident Response](incident-response.md)에 있다.

### 3.8 어디에 쓰이는가

| 영역 | 탐지 적용 |
|------|----------|
| Web·API | 자격 증명 대입(Credential Stuffing), 비정상 API 호출 패턴, 계정 탈취(Account Takeover) 후 행위, 업무 논리 악용(Business Logic Abuse) → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 관리 평면(Management Plane)의 권한 변경·로그 비활성화, 비정상 자원 생성, 키 사용 이상. ATT&CK에도 클라우드 플랫폼 기법이 있다 → [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md) |
| 5G | 시그널링 이상(비정상 등록·인증 요청 폭주), 사업자 간 연결(Interconnect)의 이상 메시지, 가상화 인프라(Virtualization Infrastructure) 침해 징후 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | 프롬프트 인젝션(Prompt Injection) 시도, 비정상 도구 호출(Tool Calling), 모델 남용(Model Abuse). AI 시스템 대상 기법은 MITRE ATLAS(Adversarial Threat Landscape for Artificial-Intelligence Systems)가 정리한다 → [AI Security](../../ai-security/README.md) |
| 신원 | 이상 위치 로그인, 토큰 재사용(Token Replay), 다중 인증 피로 공격(MFA Fatigue Attack) → [Identity Attacks](../pki-identity/identity-attacks.md) |
| 특권 접근 | 특권 계정의 이례적 사용, 권한 부여 직후 민감 작업 → [PAM](../access-control/pam.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 해시·IP 같은 지표만으로 탐지 | 도구·인프라를 바꾼 공격을 놓침 | 행위(TTP) 기반 규칙 병행 |
| 우려하는 공격 없이 규칙부터 늘림 | 경보는 많지만 중요한 공격은 빈틈 | 위협 모델에서 우선순위 기법을 정하고 거꾸로 설계 |
| 규칙이 있으면 탐지된다고 간주 | 실제로는 경보가 안 나는 규칙이 쌓임 | 공격 재현으로 검증, 커버리지에 시험 여부 표시 |
| 시험 없이 바로 운영 배포 | 경보 폭주 또는 무반응 | 표본·재현 시험, 관찰 모드 배포 |
| 넓고 만료 없는 예외 | 공격자가 예외 조건 안에 숨음 | 좁은 예외, 사유·승인·만료·주기 검토 |
| 오탐 많은 규칙을 기록 없이 끔 | 그 기법이 사각지대가 됨 | 끄기 전 영향 확인, 대체 탐지, 기록 |
| 로그 원천 형식 변경 후 재시험 안 함 | 규칙이 조용히 무력화 | 원천 변경 시 관련 규칙 재시험, 장기간 경보 없는 규칙 점검 |
| 경보에 맥락·대응 안내가 없음 | 분류가 느리고 판단이 사람마다 다름 | 경보 필드 표준화, Runbook 연결 |
| 종료 사유를 남기지 않음 | 규칙 개선 불가, 조사 근거 없음 | 판정 분류와 사유 필수 기록 |
| 규칙 저장소·배포 권한 관리 소홀 | 탐지 무력화가 정상 변경처럼 보임 | 리뷰·승인·변경 감사, 파이프라인 보호 |

점검 시 확인할 것: 탐지 우선순위의 근거(위협 모델·위협 정보), 우선순위 기법별 커버리지와 시험 여부, 규칙 목록과 각 규칙의 목적·필요 로그·오탐 원인·대응 안내, 규칙 변경의 리뷰·승인·이력, 예외 목록과 만료·검토 기록, 규칙별 경보량·정탐률·마지막 시험일, 장기간 경보가 없는 규칙의 점검 여부, 경보 종료 사유 기록, 원천 변경 시 재시험 절차.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 ATT&CK의 구조

| 요소 | 내용 | 식별자 예 |
|------|------|----------|
| 매트릭스 | Enterprise(Windows·macOS·Linux·클라우드·SaaS:Software as a Service·네트워크 장비·컨테이너 등), Mobile, ICS(Industrial Control Systems) | — |
| 전술 | 공격자의 목표(왜) | `TA0112` Defense Impairment |
| 기법 | 목표를 이루는 방법(어떻게) | `T1685` Disable or Modify Tools |
| 하위 기법 | 기법의 구체적 변형 | `T1685.005` Clear Windows Event Logs |
| 절차 | 특정 공격자·도구가 기법을 실제로 구현한 사례 | — |
| 공격자 그룹(Groups)·소프트웨어·캠페인 | 관찰된 그룹, 사용된 도구, 특정 기간의 활동 | `G`, `S`, `C`로 시작 |
| 완화책(Mitigations) | 기법을 막거나 줄이는 방어 조치 | `M`으로 시작 |

- Enterprise 매트릭스의 전술은 15개다: Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact.
- v19에서 기존 Defense Evasion 전술이 둘로 나뉘었다. Stealth(`TA0005`, 기존 Defense Evasion의 ID를 이어 씀)는 공격자의 존재와 행위를 숨겨 정상 활동처럼 보이게 하는 목표이고, Defense Impairment(`TA0112`)는 보안 도구·로그·탐지 체계를 손상시키는 목표다.
- 이 개편으로 기법 분류도 바뀌었다. 예를 들어 Windows 이벤트 로그 삭제는 이전 체계의 `T1070.001`(Indicator Removal 하위, Defense Evasion)에서 `T1685.005`(Disable or Modify Tools 하위, Defense Impairment)로 옮겨졌다. `T1070` Indicator Removal 자체는 남아 있다.
- 이 문서의 식별자는 개편 이후의 현행 체계를 따른다. 기존 규칙·보고서·커버리지 표에 이전 ID와 `attack.defense-evasion` 태그가 남아 있으면 현행 ID로 다시 매핑한다. 전술·식별자가 판에 따라 바뀌므로, 커버리지 표와 규칙 태그에는 기준 ATT&CK 버전을 함께 적는다.
- ATT&CK은 기법별로 탐지에 쓸 데이터와 탐지 방법에 관한 정보를 제공하며, 그 구성 방식은 버전에 따라 바뀌어 왔다. 초기에는 기법별 탐지 설명을, 이후 데이터 원천(Data Source)과 데이터 구성요소(Data Component) 체계를 썼다. v18부터는 탐지 정보를 다음 구조로 정리하고, 기존 Data Source는 더 이상 쓰지 않는 것(deprecated)으로 바뀌었다.

| 구성 요소 | 식별자 접두어 | 역할 |
|------|------|------|
| Detection Strategy | `DET` | 특정 기법을 탐지하는 상위 접근법 |
| Analytic | `AN` | 플랫폼별로 구현할 수 있는 구체적 탐지 분석 |
| Data Component | `DC` | 탐지에 필요한 구체적 데이터 요소. 어떤 로그 원천·채널에서 나오는지 연결됨 |

- ATT&CK ID는 사람이 읽기 위한 식별자로, STIX(Structured Threat Information Expression) 객체의 고유 ID와 다르다. 도메인(Enterprise·Mobile·ICS) 사이에 같은 ID가 있을 수 있어 프로그램에서 전역 고유 키로 쓰지 않는다.
- 기법 표에 커버리지를 표시하고 레드팀(Red Teaming)·블루팀 계획을 세우는 데 ATT&CK Navigator 같은 시각화 도구가 쓰인다. Navigator에 색을 칠한 것은 표시일 뿐, 탐지 능력이 검증되었다는 뜻이 아니다.

### 5.2 Sigma 규칙의 구성

| 필드 | 내용 |
|------|------|
| `title`, `id`, `description` | 규칙 이름, 고유 식별자(UUID:Universally Unique Identifier), 설명 |
| `status` | 규칙의 성숙도(`stable`, `test`, `experimental`, `deprecated`, `unsupported`). 경보 중요도인 `level`과 다른 개념 |
| `logsource` | 대상 로그(`category`, `product`, `service`) |
| `detection` | 선택 조건(selection)과 이를 조합하는 `condition` |
| `falsepositives` | 알려진 오탐 원인 |
| `level` | 심각도(`informational`, `low`, `medium`, `high`, `critical`) |
| `tags` | ATT&CK 전술·기법 등 분류 |

- Sigma 명세에서 필수 필드는 `title`, `logsource`, `detection`이고, `id`는 선택이며 UUID를 권장한다. SigmaHQ 공개 규칙 저장소는 기여 규칙에 `id`, `status`, `description`, `references`, `author`, `tags`, `falsepositives`, `level` 등을 더 요구하는 작성 관례(Rule Conventions)를 둔다. 명세와 저장소 관례를 구분한다.
- `logsource`의 `category`(논리적 로그 유형), `product`(운영체제·제품), `service`(제품 안의 서비스·로그 채널)는 각각 선택적으로 쓰고 조합할 수 있다.
- 변환 단계에서는 Sigma의 일반 필드 이름을 조직의 스키마로 바꾸는 매핑이 필요하다. 매핑이 틀리면 규칙이 문법상 맞아도 아무것도 찾지 못한다.

### 5.3 탐지 시험

| 방법 | 내용 | 확인하는 것 |
|------|------|------------|
| 표본 로그 시험 | 공격·정상 표본 로그를 규칙에 넣어 결과 확인 | 논리와 필드 매핑 |
| 공격 재현 | 시험 환경이나 승인된 운영 환경에서 기법을 실제로 실행(예: ATT&CK 기법별 시험과 정리 절차를 YAML로 정의한 Atomic Red Team 같은 공개 시험 라이브러리. 환경 소유자의 허가를 받은 뒤 실행) | 로그 생성부터 경보까지 전체 경로 |
| 과거 데이터 적용 | 새 규칙을 과거 로그에 돌려 봄 | 예상 경보량과 오탐 |
| 회귀 시험(Regression Testing) | 원천·파서·규칙 변경 후 기존 시험을 다시 실행 | 조용한 무력화 |

- 공격 재현은 로그 수집 누락, 파싱 실패, 필드 매핑 오류까지 한 번에 드러낸다. 운영 환경에서 할 때는 범위·시간·중단 기준을 사전에 승인받는다. 공격자 모방과 퍼플팀은 [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md)에서 다룬다.

### 5.4 규칙별 운영 지표

| 지표 | 보는 것 | 신호 |
|------|--------|------|
| 경보량 | 규칙별 일·주 경보 수 | 급증은 환경 변화나 공격, 급감은 수집 장애 |
| 정탐률 | 판정된 경보 중 정탐 비율(승인된 정상 활동 경보는 따로 집계) | 낮으면 조정 필요 |
| 분류 소요 시간 | 경보 생성부터 판정까지 | 길면 맥락·안내 부족 |
| 마지막 경보일 | 규칙이 마지막으로 경보를 낸 날 | 오래 없으면 시험으로 동작 확인 |
| 마지막 시험일 | 공격 재현·회귀 시험 시점 | 오래되면 재시험 |
| 예외 수 | 규칙에 걸린 예외의 수와 만료 상태 | 예외가 계속 늘면 설계 재검토 |

- 오래 경보가 없는 규칙은 공격이 없어서인지 규칙이 고장 나서인지 구별되지 않는다. **시험으로만 구별된다.**

### 5.5 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 우선순위 | 우선순위 기법 목록과 근거 | 근거 없이 제품 기본 규칙만 사용 |
| 커버리지 | 기법별 커버리지 표(시험 여부 포함) | 칠해진 칸 대부분이 미시험 |
| 규칙 관리 | 규칙 저장소, 리뷰·승인 기록 | 콘솔에서 직접 수정, 이력 없음 |
| 시험 | 시험 결과, 회귀 시험 기록 | 배포 후 한 번도 시험하지 않음 |
| 예외 | 예외 목록, 사유·승인·만료 | 만료 없는 넓은 예외 |
| 경보 품질 | 규칙별 경보량·정탐률 | 소수 규칙이 경보 대부분을 차지 |
| 분류 | 경보 판정·종료 사유 기록 | 사유 없이 일괄 종료 |

## 관련 문서

- 이전: [SIEM & Security Data Pipeline](siem-data-pipeline.md)
- 다음: [Incident Response](incident-response.md)
- 탐지 대상 도출: [Threat Modeling Fundamentals](../threat-modeling/threat-modeling-fundamentals.md), [Attack Trees](../threat-modeling/attack-trees.md)
- 신원 공격의 탐지 신호: [Identity Attacks](../pki-identity/identity-attacks.md)
- 로드맵: [Security Operations](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| MITRE ATT&CK | 전술·기법·하위 기법·절차 구조, Enterprise 전술, 식별자 |
| MITRE D3FEND | 방어 대응책 지식 그래프의 성격 |
| Sigma 규칙 명세, SigmaHQ 규칙 저장소 관례 | 규칙 형식, 필수·선택 필드, status·level 값 |
| David Bianco, Pyramid of Pain, *RFC 9424* (Informational) | 지표 수준별 공격자 부담 |
| Atomic Red Team, ATT&CK Navigator 공개 문서 | 탐지 시험과 커버리지 시각화 |
