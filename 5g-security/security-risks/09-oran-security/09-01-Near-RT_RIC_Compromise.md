# 09-01. Near-RT RIC Compromise (준실시간 RIC·xApp 침해)

> 약어: 3GPP=3rd Generation Partnership Project, O-RAN=Open RAN, WG=Working Group, ENISA=유럽연합 사이버보안청, NIST=미국 국립표준기술연구소

## 1. 개요 (What)

Near-RT RIC Compromise(준실시간 RIC 침해)는 개방형 RAN(O-RAN:Open RAN)의 준실시간 RAN 지능형 제어기(Near-RT RIC:Near-Real-Time RAN Intelligent Controller)나 그 위에서 실행되는 xApp을 공격자가 장악하거나 악용해 **무선 접속망(RAN:Radio Access Network)의 동작에 개입하는** 위협이다. Near-RT RIC는 E2 인터페이스로 RAN 노드의 상태를 수집하고 제어하며, 제어 로직은 사업자 자체 개발 또는 외부 공급자가 개발·제공한 xApp 형태로 올라갈 수 있다. 그래서 RIC 플랫폼과 xApp이 **RAN 제어 권한이 모이는 지점**이 된다.

- 이 문서는 09-01 Near-RT RIC Compromise와 09-02 Malicious xApp(악성 xApp 설치)을 함께 다룬다. 둘 다 **RIC가 가진 제어 권한을 얻는 위협**이고, 플랫폼을 장악하는 경우(09-01)와 응용을 올리는 경우(09-02)의 대응이 겹친다.
- E2·A1 인터페이스 자체의 공격은 [09-03 E2 Interface Attack](09-03-E2_Interface_Attack.md)과 [09-04 A1 Interface Attack](09-03-E2_Interface_Attack.md), RAN 최적화 모델의 오염은 [09-05 AI/ML Model Poisoning](09-05-AI_ML_Model_Poisoning.md)에서 다룬다. 이 문서는 RIC와 xApp이 **침해되었을 때의 영향과 그 경로**에 집중한다. 모델·데이터 보안은 [Telecom AI Security](../../../ai-security/telecom-ai-security/README.md)와 함께 본다.
- O-RAN의 구조는 [Slicing, Virtualization & O-RAN Security 3.6 O-RAN 구조](../../fundamentals/slicing-virtualization-oran-security.md#36-o-ran-구조)와 [3.7 O-RAN의 보안 질문](../../fundamentals/slicing-virtualization-oran-security.md#37-o-ran의-보안-질문)에 있다. 이 문서는 그 구조가 **어디서 약해지는가**를 다룬다.
- O-RAN의 보안 요구와 위협 분석은 3GPP가 아니라 O-RAN Alliance의 보안 규격이 다룬다. 인터페이스·구성요소별 구체 요구는 해당 규격에서 확인하며, 이 문서는 구조와 위협의 경로를 정리한다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 침해가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| Near-RT RIC 플랫폼 | RIC의 실행 환경과 xApp 지원 기능 | E2 연결 관리, xApp 사이의 중개, 데이터 공유 같은 플랫폼 기능 |
| xApp | RAN 제어·최적화 로직 | RIC 위에서 실행되는 응용. 사업자 자체 개발 또는 외부 공급자의 개발·제공이 가능하다 |
| E2 연결 | RAN 노드와의 정보 수집·제어 경로 | RIC가 RAN 노드의 상태를 받고 제어를 요청하는 경로 |
| 관리·배포 경로 | xApp 등록·배포·설정 | 서비스 관리·오케스트레이션(SMO:Service Management and Orchestration)이나 플랫폼 관리 기능을 통한 xApp 설치와 설정 |
| RIC가 처리하는 정보 | RAN 측정·상태 정보 | 셀·단말 관련 측정 정보. 포함 범위는 구성과 서비스 모델(E2 Service Model)에 따른다 |
| RIC의 실행 기반 | 가상화·클라우드 기반(O-Cloud) | RIC가 실행되는 공유 기반 → [08-01 VM Escape](../08-nfv-cloud/08-01-VM_Escape.md) |

- 핵심 표면은 **RIC에 xApp이 올라가는 경로와 xApp이 RIC 플랫폼을 통해 얻는 권한**이다. RIC는 코어망이 아니라 RAN의 제어 계층이므로 영향은 먼저 무선 접속의 동작과 관측 정보에 나타난다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| xApp 검증·권한 통제의 부족 | O-RAN 보안 요구사항(Security Requirements)은 xApp 등록 시 식별자와 인증 자격 증명(Credential)의 연결, 플랫폼 API와의 상호 인증(Mutual Authentication), 데이터 접근 인가(Authorization), 최소 권한(Least Privilege) 통제, 패키지 서명·검증을 요구하지만, 구체적인 허용·승인 정책은 사업자 정책과 구현에 따른다. 외부 공급자가 만든 xApp을 이런 통제와 검증 없이 올리면 위험이 커진다 | 사업자 운영과 O-RAN 구성 | xApp을 등록·배포할 수 있는 경로 또는 권한 |
| xApp 권한의 과다 | xApp이 필요 이상으로 많은 RAN 노드·셀·기능을 제어하거나 많은 정보에 접근할 수 있다 | 구현·정책 | xApp이 RIC 플랫폼에서 넓은 권한을 부여받음 |
| xApp 사이 간섭 | 여러 xApp이 같은 대상을 서로 다른 목적으로 제어해 충돌하거나, 한 xApp의 오동작이 다른 xApp에 영향을 준다. 충돌 완화(Conflict Mitigation) 방식은 구현마다 다르다 | 구조와 구현 | 같은 자원을 대상으로 하는 xApp이 함께 실행됨 |
| RIC 플랫폼의 취약점 | RIC 플랫폼 소프트웨어, 의존하는 오픈소스, 설정의 취약점(Vulnerability) | 구현·운영 | 플랫폼 인터페이스나 실행 환경에 접근할 수 있음 |
| 관리·배포 경로의 침해 | xApp 패키지 저장소, 배포 도구, 관리 자격 증명(Credential)이 침해된다 | 구현·운영 | 해당 경로나 자격 증명에 접근 |
| 개방 인터페이스의 보호 | E2·A1·O1 같은 개방 인터페이스의 인증·보호가 구성에서 약하다. 인터페이스마다 규격이 정한 보호 수단과 요구 수준이 다르다 | 사업자 설정과 규격 선택 | 해당 인터페이스에 도달할 수 있음 |
| RAN 노드 쪽 제어 검증 | E2 노드는 E2AP와 해당 E2 서비스 모델이 정한 제어 요청(RIC Control Request) 처리 절차와 오류 조건(알 수 없는 기능, 미지원 제어, 유효하지 않은 요청 등에 대한 실패 응답(Failure Response))을 따른다. 다만 제어 동작의 구체적인 허용 범위, 사업자 정책에 따른 제한, 무선 자원 보호 로직은 서비스 모델 정의와 구현·운영 정책에 따른다 | 구현 | 비정상 제어 요청이 RAN 노드에 도달 |
| 실행 기반의 공유 | RIC와 xApp이 다른 구성요소와 가상화 기반을 공유한다 | 사업자 구성 | 같은 기반의 다른 워크로드를 침해 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. O-RAN의 인터페이스별 보안 요구 수준과 xApp 보안 요구(등록·인증·인가·패키지 서명 포함)는 O-RAN Alliance 규격 원문으로 확인해야 하며, 요구가 있는 부분과 사업자 정책에 맡겨진 부분을 구분해 읽는다.
- 3GPP가 정의하는 NG·Xn·F1·E1과 O-RAN이 정의하는 E2·A1·O1·O2·개방 프런트홀(Open Fronthaul)은 규격의 출처가 다르다. 둘을 구분해서 읽어야 한다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 악성 xApp 설치 | xApp 배포 경로에 접근하거나 개발·공급 주체를 침해 | 검증·승인 절차가 없거나 우회됨. 설치된 xApp이 RIC에서 실행 권한을 얻음 | xApp에 부여된 권한 범위에서 RAN 정보 수집과 제어 요청 |
| B. 정상 xApp의 오용·침해 | 기존 xApp의 취약점 또는 그 xApp의 개발·운영 접근 | xApp이 외부 입력이나 관리 접근을 통해 변조 가능하고, 기존에 넓은 권한을 가짐 | 해당 xApp의 권한으로 제어·정보 접근 |
| C. RIC 플랫폼 장악(RIC Platform Takeover) | RIC 플랫폼 인터페이스 또는 실행 환경에서 코드 실행 | 플랫폼 취약점 또는 설정 오류. 플랫폼 권한이 xApp 격리 경계를 넘음 | 여러 xApp과 E2 연결에 대한 영향. 범위는 플랫폼이 관리하는 RAN 노드에 한정 |
| D. 정상 관리 권한의 악용(Abuse of Legitimate Administrative Privileges) | RIC 관리·배포 자격 증명 확보 | 관리 접근이 넓고 감사가 약함 | 위조 없이 정상 지위로 xApp 설치·설정 변경 |
| E. 제어 요청의 남용(Control Request Abuse) | 이미 제어 권한을 가진 xApp·RIC | RAN 노드가 해당 제어 요청을 제한 없이 수락함 | 셀·단말 관련 동작에 개입하는 제어 요청(영향은 서비스 모델과 RAN 구현이 허용하는 제어 범위에 한한다) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    X["공격자"]
    S["xApp 배포·관리 경로"]
    R["Near-RT RIC 플랫폼<br>xApp 실행"]
    N["RAN 노드<br>(E2 노드)"]
    X -->|"악성 xApp 설치 또는 관리 권한 악용"| S
    S --> R
    X -->|"플랫폼 취약점"| R
    R -->|"E2 제어·수집"| N
    N -.->|"검증·제한이 있으면 일부 차단"| R
```

텍스트 설명: 공격자는 xApp 배포·관리 경로로 악성 xApp을 올리거나 관리 권한을 악용하고, 또는 RIC 플랫폼의 취약점을 이용해 RIC에서 코드를 실행한다. RIC는 E2로 RAN 노드를 제어·수집하므로 RIC가 가진 권한 범위에서 RAN 동작에 영향을 줄 수 있다. RAN 노드가 제어 요청을 확인·제한하는 구현이면 일부 요청은 거부된다. 이 그림은 설명용 모델이며 실제 구성요소와 거부 방식은 구현에 따라 다르다.

- 모든 시나리오는 공격자가 **RIC의 xApp 경로, 플랫폼, 관리 권한 중 하나**에 접근하는 것을 전제로 한다. 이 접근 없이 RAN 노드의 동작에 개입하는 것은 다른 위협([09-03 E2 Interface Attack](09-03-E2_Interface_Attack.md), [04. gNB Interfaces](../04-gnb-interfaces/README.md))이다.
- RIC는 RAN을 제어하는 계층이며 5G 코어의 가입자 인증 정보를 직접 다루는 지점이 아니다. 영향을 코어 장악으로 확대해 쓰지 않는다.
- 이 문서는 xApp 제작이나 제어 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 부적절한 제어로 셀·무선 자원의 성능이 떨어지거나 일부 서비스 품질이 낮아질 수 있다 | xApp·RIC가 해당 제어 요청을 보낼 수 있고 RAN 노드가 수락하는 경우에 한한다 |
| 무결성(Integrity) | RAN 최적화 결과와 제어 정책이 왜곡될 수 있다 | 제어 권한이 있는 xApp·RIC가 침해된 경우 |
| 기밀성(Confidentiality) | RAN 측정·상태 정보나 단말 관련 정보가 외부로 새어 나갈 수 있다. E2로 전달되는 정보의 범위는 서비스 모델, 측정 항목, 구독·조회 설정, E2 노드의 지원 범위에 따라 달라지며 단말 관련 식별자나 측정 정보가 포함되면 접근 통제(Access Control)가 필요하다 | xApp이 해당 정보에 접근할 권한이 있고 외부 전송 경로가 있는 경우 |
| 프라이버시(Privacy) | 위치·이동·사용 패턴 같은 정보가 관찰될 수 있다 | RIC가 처리하는 정보에 그런 내용이 포함된 구성인 경우 |
| 신뢰 확산 | 여러 xApp이나 여러 RAN 노드에 영향이 번질 수 있다 | 플랫폼 장악이거나 xApp이 여러 노드를 제어하는 경우 |

- 영향은 **xApp·RIC가 어떤 RAN 노드를 어떤 서비스 모델로 제어하는지**에 달려 있다. RIC와의 연결이 끊겼을 때 E2 노드가 유지하는 기능과 서비스 수준은 RAN 노드 구현과 RIC 의존 기능의 설계에 따라 다르며, 규격이 모든 E2 노드에 같은 독립 동작을 보장하는 것은 아니다. RIC에 의존하는 제어·최적화 기능은 중단되거나 제한될 수 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| xApp의 식별자·인증 자격 증명 연결, 플랫폼 API 상호 인증, 데이터 접근 인가, 패키지 서명·검증과 사업자 온보딩 확인 | O-RAN 보안 요구사항에 규정된 요구(`shall` 수준 항목 포함, 원문 확인), 허용 정책은 사업자 | 시나리오 A·B를 줄인다. 별도 수동 승인 절차가 모든 구현에 일률로 강제되는 것은 아니며, 승인 이후의 취약점이나 업데이트로 변하는 동작은 별도 점검이 필요하다 |
| xApp별 최소 권한(Least Privilege, 제어·접근 가능한 RAN 노드·셀·정보 범위 제한) | 사업자 운영·구현 | 침해된 xApp의 피해를 줄인다. 플랫폼이 권한을 실제로 강제해야 한다 |
| xApp 사이 격리와 충돌 완화 | 구현 | 한 xApp의 오동작·침해가 다른 xApp으로 번지는 것을 줄인다. 방식은 구현마다 다르다 |
| RIC 플랫폼의 강화(RIC Platform Hardening)·보안 갱신·접근 통제(Access Control) | 사업자 운영 | 시나리오 C를 줄인다 |
| 배포·관리 경로의 접근 통제·자격 증명 보호·변경 감사 | 사업자 운영 | 시나리오 A·D를 줄인다 |
| 개방 인터페이스(E2·A1·O1·O2)별 규격이 정한 인증·보호의 적용 | O-RAN 규격이 정한 수단, 실제 적용은 사업자 구성 | 인터페이스마다 수단과 요구 수준이 다르다(예: E2는 기밀성·무결성·재전송 방지(Anti-replay Protection)·출처 인증(Origin Authentication) 지원과 IPsec 지원, A1은 API 인증·인가와 TLS 등, O2는 관리 서비스 제공자·소비자 사이 TLS 보호). 종단 구성요소가 침해되면 효과가 없다 |
| RAN 노드 쪽 제어 요청의 처리·오류 검증과 범위·빈도 제한(Rate Limiting) | 규격이 정한 오류 처리(E2AP), 구체적 허용 범위는 구현·정책 | 시나리오 E의 영향을 줄인다. 제한이 지나치면 정상 제어도 막는다 |
| RIC 실행 기반의 격리·강화 | 사업자 운영 | [08-01 VM Escape](../08-nfv-cloud/08-01-VM_Escape.md)의 통제와 함께 적용한다 |

### 6.2 탐지

- xApp의 설치·삭제·권한 변경, RIC 관리 접근 이력을 감사한다.
- xApp별 제어 요청의 양·종류가 평소와 다른지, 특정 셀의 성능 지표(KPI:Key Performance Indicator)가 제어 이후 급변하는지 본다.
- RIC에서 외부로 향하는 예상하지 못한 통신과 xApp의 비정상 자원 사용을 감시한다.

### 6.3 점검

- 어떤 xApp이 어떤 경로로 올라왔는지, 각 xApp에 부여된 권한이 필요한 만큼인지, 개방 인터페이스별로 실제 어떤 인증·보호가 적용되는지, RAN 노드가 제어 요청을 어디까지 확인하는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **O-RAN 규격이 요구하는 것**과 **사업자 구성·구현이 정하는 것**을 나눠 적는다. xApp이 제3자 개발이라는 사실 자체를 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| O-RAN | O-RAN Alliance WG2·WG11 규격 | RIC·xApp 구조와 보안 요구·위협 분석 |
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처 |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 개방형 RAN 위협 정리 |
| 논문 | P8 | O-RAN 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Slicing, Virtualization & O-RAN Security](../../fundamentals/slicing-virtualization-oran-security.md) — O-RAN 구조와 보안 질문
- [Telecom AI Security](../../../ai-security/telecom-ai-security/README.md) — 통신망 AI·자동화의 모델·데이터 보안
- [08-01 VM Escape](../08-nfv-cloud/08-01-VM_Escape.md) — RIC 실행 기반의 격리
- [09-03 E2 Interface Attack](09-03-E2_Interface_Attack.md), [09-04 A1 Interface Attack](09-03-E2_Interface_Attack.md), [09-05 AI/ML Model Poisoning](09-05-AI_ML_Model_Poisoning.md) — E2·A1 인터페이스 공격, RAN 제어 모델 오염
- [Security Risks 09. O-RAN](README.md)

## 출처

- O-RAN Alliance 보안 규격, 3GPP, *TS 38.401*.
- NIST CSWP 36E, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
