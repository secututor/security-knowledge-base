# Telecom AI Security in Practice

> 약어: AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, RAN=Radio Access Network, O-RAN=Open RAN, RIC=RAN Intelligent Controller, NWDAF=Network Data Analytics Function, MDA=Management Data Analytics, NF=Network Function, KPI=Key Performance Indicator, 3GPP=3rd Generation Partnership Project, NSA=미국 국가안보국, CISA=미국 사이버보안·인프라보안국

Telecom AI Security 하위 영역의 앞선 네 문서를 **실제 통신망 점검에 어떻게 쓰는가**로 잇는 문서다. 새로운 표준 사실을 더하지 않고, 위치·경계([Telecom AI Fundamentals](telecom-ai-fundamentals.md)), RAN([RAN AI/ML Security](ran-ai-ml-security.md)), 코어 분석·자동화([Network Analytics & Automation Security](network-analytics-automation-security.md)), 운영·관제([AI in Network Operations & Security](ai-network-operations-security.md))의 내용을 역할별 점검과 발견사항(Finding) 정리로 묶는다. 점검 방법론 일반은 [AI Security Assessment](../ai-security-assessment/README.md)에, AI 인프라 쪽 점검은 [AI Infrastructure in Practice](../ai-infrastructure-security/ai-infrastructure-in-practice.md)에 있다.

## 1. 개요 (What)

통신망 AI 점검은 "모델이 안전한가"보다 **"모델이 틀리거나 조작되거나 멈출 때 망이 어떻게 되는가"**를 먼저 묻는다. 같은 모델이라도 권고만 내는지 자동 실행되는지, 어떤 입력을 믿는지, 누가 갱신하는지에 따라 위험이 크게 달라지기 때문이다.

| 점검 질문 | 문서 |
|---------|------|
| 망 안에 어떤 AI 기능이 어디에 있고, 결과가 어디까지 자동으로 실행되는가? | [Telecom AI Fundamentals 3.1 사용 위치별 정리](telecom-ai-fundamentals.md#31-사용-위치별-정리), [3.2 조치 수준](telecom-ai-fundamentals.md#32-조치-수준) |
| 입력 데이터는 어디서 오고 얼마나 믿을 수 있는가? | [Telecom AI Fundamentals 3.3 데이터 원천과 신뢰 수준](telecom-ai-fundamentals.md#33-데이터-원천과-신뢰-수준) |
| RIC의 앱과 모델은 어떻게 반입되고 어떤 권한을 갖는가? | [RAN AI/ML Security 3.3 악성·취약한 앱과 모델의 반입](ran-ai-ml-security.md#33-악성취약한-앱과-모델의-반입), [3.4 앱 권한 남용과 데이터 노출](ran-ai-ml-security.md#34-앱-권한-남용과-데이터-노출) |
| 여러 앱·자동화가 서로 충돌하지 않는가? | [RAN AI/ML Security 3.5 앱 간 충돌과 조정 악용](ran-ai-ml-security.md#35-앱-간-충돌과-조정-악용) |
| 분석 결과는 누구에게 어떤 범위로 가는가? | [Network Analytics & Automation Security 2.1 분석·자동화의 흐름](network-analytics-automation-security.md#21-분석자동화의-흐름), [3.3 인가되지 않은 결과 조회와 가입자 정보 추론](network-analytics-automation-security.md#33-인가되지-않은-결과-조회와-가입자-정보-추론) |
| 분석이 자동 변경으로 이어질 때 안전 장치가 있는가? | [Network Analytics & Automation Security 3.6 폐루프 자동화의 악용](network-analytics-automation-security.md#36-폐루프-자동화의-악용) |
| 운영 보조·에이전트·탐지 모델은 무엇을 조심하는가? | [AI in Network Operations & Security](ai-network-operations-security.md) |
| AI 기능을 끄면 망은 어떻게 되는가? | [AI Incident Response & Recovery 3.7 복구와 업무 연속성](../ai-infrastructure-security/ai-incident-response-recovery.md#37-복구와-업무-연속성) |

## 2. 배경 / 원리 (Why & How)

### 2.1 점검의 공통 원칙

앞선 문서들에서 반복된 내용을 점검 원칙 다섯 가지로 정리한다. 이 지식베이스의 정리이며 표준이 정한 원칙 목록이 아니다.

| 원칙 | 의미 | 근거 문서 |
|------|------|---------|
| 표준 정의와 배치를 구분한다 | 규격이 기능을 정의한다는 것과 그 망에 배치·활성화되어 있다는 것은 다르다. 연구 보고서의 사용 사례는 배치된 기능이 아니다 | [01](telecom-ai-fundamentals.md) |
| 입력을 원천별로 평가한다 | 단말 보고에서 유래한 데이터·망 기능(NF:Network Function) 데이터·관리 데이터·외부 데이터의 신뢰도를 생성 주체, 전송 경로의 인증·무결성(Integrity), 수집 시점·신선도, 교차 확인으로 본다. 교차 확인하는 두 데이터가 같은 침해 노드에서 나왔으면 효과가 없으므로 원천 간 독립성도 본다 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md) |
| 결과와 실행을 분리해 본다 | 모델·분석의 결과를 만드는 것과 그 결과로 설정을 바꾸는 것을 나눠, 실행 쪽의 권한·한계값·승인·되돌림(Rollback)을 따로 점검한다 | [01](telecom-ai-fundamentals.md), [03](network-analytics-automation-security.md), [04](ai-network-operations-security.md) |
| 권한은 앱·에이전트 단위로 본다 | 플랫폼·운영 계정의 권한이 아니라 개별 앱·에이전트가 실제로 쓰는 권한을 본다. 서비스 계정(Service Account)·토큰의 소유 주체, 권한 위임·상속, 실행 시점 검증, 권한 회수, 다른 앱·에이전트와의 자격 증명(Credential) 공유 여부를 함께 본다 | [02](ran-ai-ml-security.md), [04](ai-network-operations-security.md) |
| 멈출 수 있어야 한다 | AI 기능을 중지하거나 이전 버전으로 되돌렸을 때 기본 망 기능이 안전한 대체 동작(Fallback)으로 유지되는지, 성능 저하·기능 제한이 예상 범위 안인지, 전환·복구 절차가 시험되었는지 본다(같은 성능 유지를 요구하는 것은 아님) | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md) |

### 2.2 역할별 점검의 관점

통신망 AI에는 여러 조직이 관여하므로 같은 통제라도 확인하는 주체와 증거가 다르다. 역할 구분은 [Telecom AI Fundamentals 3.4 신뢰 경계와 다중 공급자(Multi-vendor)](telecom-ai-fundamentals.md#34-신뢰-경계와-다중-공급자)를 따른다. 책임 분담은 계약에 따라 다르며, 아래 표는 확인할 질문을 나눈 것이지 책임을 고정하는 것이 아니다.

| 역할 | 주로 확인하는 것 | 확인 증거의 예 |
|------|-------------|-----------|
| 통신사업자(망 운영자) | AI 기능 목록, 기능별 조치 수준, 앱·에이전트 권한, 대체 동작, 분석 결과 소비자(Analytics Consumer) 인가(Authorization) | 기능 목록, 권한 설정, 승인 기록, 중지·되돌림 시험 기록 |
| 장비·플랫폼 공급자 | 내장 모델의 갱신 경로, 끄는 방법, 데이터 사용 범위, 모델 서명·무결성 확인, 갱신 실패 시 복구, 구성요소 추적 정보, 플랫폼의 앱 격리·충돌 완화(Conflict Mitigation) 지원 | 공급자 기술 문서, 보안 시험 결과, 갱신 절차 |
| 앱·모델 개발자 | 요구 권한의 최소화, 학습 데이터(Training Data)의 수집·사용 권한과 학습·검증·시험 데이터 분리, 오염 여부, 모델 버전과 학습 이력의 연결, 입력 검증(Input Validation), 출력 한계값, 모델 서명 | 앱 권한 선언, 학습 데이터 기록, 시험 결과 |
| 운영·보안 관제 조직 | 운영 AI 도구의 권한·승인, 탐지 모델의 회피 시험, 자동 대응 제한 | 도구 권한 설정, 회피 시험 결과, 자동 대응 기록 |

## 3. 상세 (Details)

### 3.1 점검 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1<br>AI 기능 목록"] --> B["2<br>조치 수준·영향 범위"]
    B --> C["3<br>입력·원천 평가"]
    C --> D["4<br>권한·반입 점검"]
    D --> E["5<br>실행 안전 장치"]
    E --> F["6<br>중지·대체 시험"]
    F --> G["7<br>발견사항 정리"]
```

텍스트 설명: 먼저 망 안의 AI 기능(장비 내장, RIC 앱, 분석 기능, 관리 자동화, 운영 도구)을 목록으로 만들고(1), 기능마다 조치 수준과 영향 범위를 정해 점검 우선순위를 잡는다(2). 우선순위가 높은 기능부터 입력 원천의 신뢰도(3), 앱·에이전트의 권한과 반입 경로(4), 결과가 실행으로 이어질 때의 한계값·승인·되돌림(5)을 확인하고, AI 기능을 끄거나 되돌렸을 때의 동작을 시험한 뒤(6), 발견사항을 정리한다(7). 이 지식베이스의 점검 모델이며 표준 절차가 아니다. 실제로는 앞 단계로 돌아가는 일이 많다(예: 권한 점검 중 목록에 없던 앱을 발견).

| 단계 | 확인할 것 | 증거 | 문서 |
|------|---------|------|:---:|
| 1. AI 기능 목록 | 위치, 공급자, 모델 버전, 데이터 원천, 결과 소비자 | 기능 목록, 구성 기록, 공급자 문서 | [01](telecom-ai-fundamentals.md) |
| 2. 조치 수준·영향 범위 | 관찰·권고·승인 후 실행·범위 제한 자동 실행·자동 실행 중 어디인가, 영향이 셀·지역·망 전체 중 어디까지인가 | 기능별 설정, 운영 정책 | [01](telecom-ai-fundamentals.md) |
| 3. 입력·원천 평가 | 원천별 인증·전달 보호·교차 확인, 학습 데이터 출처와 피드백 경로 | 수집 구성, 검증 규칙, 학습 데이터 기록 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md) |
| 4. 권한·반입 점검 | 앱·에이전트별 구독·제어·도구 권한, 반입 검증, 분석 결과 소비자 인가 | 권한 설정과 실제 행위 기록의 비교, 반입 승인 기록 | [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md), [04](ai-network-operations-security.md) |
| 5. 실행 안전 장치 | 출력 한계값, 변경 범위·빈도 제한, 고위험 변경 승인, 충돌 조정, 사후 KPI 확인 | 설정, 승인 기록, 충돌 조정 설정 | [02](ran-ai-ml-security.md), [03](network-analytics-automation-security.md), [04](ai-network-operations-security.md) |
| 6. 중지·대체 시험 | AI 기능을 끄거나 되돌렸을 때 기본 기능 유지, 전환 시간, 서비스 영향 | 시험 기록, 측정 결과 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md) |
| 7. 발견사항 정리 | 기준·관찰·영향(성립 조건)·원인·권고·잔여 위험(Residual Risk) | 발견사항 기록 | — |

- 이 표와 3.4의 기준은 조직 내부 기준·보안 설계 권고로 쓰는 점검 항목이다. 3GPP·O-RAN 규격에 관련 기능이나 보안 메커니즘이 정의되어 있다는 사실과, 여기 적은 구체적 점검 항목이 규격상 의무라는 사실은 다르다.
- 설정이 있다는 것과 그 설정이 작동한다는 것은 다르다. 4~6단계는 가능한 한 설정 확인에 더해 실제 행위 기록이나 시험 결과로 확인한다.
- 운영망 시험은 서비스 영향이 크므로 시험망·디지털 트윈 같은 분리 환경을 먼저 쓰고, 운영망 시험에는 범위·중단 기준을 엄격히 둔다.

### 3.2 영역별 적용

| 영역 | 우선 점검 대상 | 흔히 빠지는 것 | 문서 |
|------|------------|------------|:---:|
| RAN·O-RAN | 앱 반입·권한, 인터페이스 보호의 실제 활성화, 단말 측정 보고(Measurement Report)에서 유래한 데이터와 E2 측정 정보의 출처·무결성·구독 범위·지표 간 일관성. 앱 간 E2 구독·제어 충돌 조정은 망 안정성 기능으로 따로 확인(보안 통제(Security Control)를 대신하지 않음) | 장비 내장 AI 기능이 목록에 없음, 앱의 실제 구독 범위 미확인 | [02](ran-ai-ml-security.md) |
| 무선 접속 구간(Air Interface) 모델 | 단말 쪽(UE-side)·양측 모델의 식별·갱신·호환, 이전 동작으로 돌아가는 조건 | 모델 갱신 경로를 공급자 영역으로만 둠 | [01](telecom-ai-fundamentals.md), [02](ran-ai-ml-security.md) |
| 코어 분석 | 분석 결과 소비자별 인가(분석 유형·대상 단말·그룹 포함), 외부 노출 범위, 원천 데이터 교차 확인, 단말 관련 분석·모델 학습에 대한 사용자 동의(User Consent) 적용 여부와 철회 처리(관할·사업자 정책·분석 유형별) | 분석 결과를 민감하지 않은 통계로 취급 | [03](network-analytics-automation-security.md) |
| 관리 분석·자동화 | 자동 실행 대상과 범위 제한, 자동화 규칙·의도 변경의 승인, 되돌림 | 권고용으로 도입한 기능이 자동 실행으로 바뀐 것을 모름. 폐루프(Closed Loop) 활성화·자동 실행 범위·승인 정책의 변경 이력 미확인 | [03](network-analytics-automation-security.md) |
| 슬라이스 관리 | 슬라이스·테넌트별 분석 결과 접근 통제(Access Control), 슬라이스 간 데이터 격리, 자원 변경 자동화의 권한·영향 범위 제한(사업자 보안 정책(Security Policy)·구현 영역) | 슬라이스 단위 결과의 테넌트 분리(조회 권한, 저장·처리 영역 분리, 자원 변경 권한 분리를 함께 확인) | [03](network-analytics-automation-security.md) |
| 운영·보안 관제 | LLM 보조와 에이전트의 권한 분리, 고위험 작업 승인, 탐지 회피 시험, 자동 대응 제한 | 읽기 전용이어야 할 보조에 변경 권한, 운영자 계정 권한 상속, 외부 AI 서비스로의 데이터 전송 범위, 프롬프트·도구 호출(Tool Calling) 기록 보존, 운영자 승인과 에이전트 실행의 연결 기록 | [04](ai-network-operations-security.md) |
| 실행 기반 | RIC·분석 기능이 올라간 클라우드 네이티브 기반의 격리, 모델 파일 보호, 엣지 사이트 물리 보호 | 일반 클라우드 통제를 AI 기능에 적용하지 않음 | [AI Infrastructure in Practice 3.4 5G·통신망과 엣지](../ai-infrastructure-security/ai-infrastructure-in-practice.md#34-5g통신망과-엣지) |

### 3.3 규제 확인 질문

통신망 AI에는 AI 관련 규제와 개인정보 규제에 더해 통신·사이버보안·핵심 기반시설(Critical Infrastructure) 관련 의무가 적용될 수 있다. 어떤 의무가 적용되는지는 관할, 지정 여부, 사업자 지위, 기능에 따라 다르므로 이 문서는 법적 판단을 하지 않고 확인할 질문만 정리한다. 법적 판단은 법무와 해당 관할의 규제 해석에 따른다.

| 질문 | 왜 묻는가 | 관련 문서 |
|------|---------|---------|
| 이 망·사업자는 해당 관할에서 핵심 기반시설이나 통신 보안 의무의 대상인가? | 적용되는 보안 의무와 보고 의무가 달라진다 | [AI Regulation Landscape](../ai-governance/ai-regulation-landscape.md) |
| AI 기능이 처리하는 데이터에 가입자 위치·통신 관련 정보가 있는가? | 개인정보·통신 비밀 관련 법의 적용과 처리 근거·동의가 문제가 된다 | [Privacy](../../security-fundamentals/governance-risk-compliance/privacy.md) |
| AI 기능의 용도가 관할의 AI 규제에서 위험 등급 판단 대상인가? | 용도·기능에 따라 의무가 달라지며, 통신이라는 분야만으로 자동 결정되지 않는다 | [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md) |
| 외부 AI 서비스나 국외 위치의 처리가 있는가? | 데이터 이전·위탁 관련 의무와 계약 조건이 문제가 된다 | [AI Third-Party & Supply Chain Governance](../ai-governance/ai-third-party-supply-chain-governance.md) |
| AI 기능의 오작동이 사고 보고 기준에 해당할 수 있는가? | 보고 기준·기한은 관할과 의무 주체에 따라 다르다 | [AI Incident Response & Recovery](../ai-infrastructure-security/ai-incident-response-recovery.md) |

- 의무를 지는 주체와 실제 업무를 수행하는 주체는 다를 수 있다. 업무를 위탁해도 위탁자에게 법령상 부과된 관리·감독 등의 의무가 계약만으로 이전되거나 면제되지 않으며, 수탁자도 관련 법령에 따라 직접 의무를 질 수 있다. 어떤 의무가 누구에게 있는지는 관할 법령으로 확인한다.
- 통신 분야라는 이유만으로 모든 사업자·망이 핵심 기반시설 지정 대상이 되거나 모든 AI 기능이 AI 규제의 고위험으로 분류되는 것은 아니다. 지정 여부, 용도, 안전 관련 역할을 따로 확인한다.

### 3.4 발견사항 정리 예

아래는 발견사항을 정리하는 형식을 보이려고 만든 가상의 예다. 실제 점검 결과가 아니다.

**예 1. 부하 분산(Load Balancing) 앱의 입력 교차 확인 부재**

| 항목 | 내용 |
|------|------|
| 기준 | 제어에 쓰이는 단말 보고 입력은 셀 단위 지표와 교차 확인하고 제어 값에 한계값을 둔다(조직 내부 기준) |
| 관찰 | 부하 분산 xApp이 단말 측정 보고에서 유래한 정보(E2 Node가 E2로 제공)에 과도하게 의존해 대상 셀을 고르며, 셀 단위 부하 지표와의 교차 확인과 제어 변경 폭의 한계값이 없다 |
| 영향(성립 조건) | 공격자가 다수의 단말을 통제하거나 측정 입력에 영향을 줄 수 있고, 그 정보가 충분한 검증 없이 대상 셀 선택에 쓰이며, xApp의 제어가 자동으로 반영되면 특정 셀에 부하가 집중될 수 있다. 사후 KPI 확인과 되돌림이 없으면 영향이 지속·확대될 수 있다 → [RAN AI/ML Security 3.9 시나리오 예](ran-ai-ml-security.md#39-시나리오-예-다수-단말-보고를-이용한-부하-분산-교란) |
| 원인(가설) | 앱 반입 검토가 기능 시험 중심이었고 입력 신뢰 검토 항목이 없었다 |
| 권고 | 셀 단위 지표 교차 확인, 제어 값 한계값과 변경 빈도 제한, 사후 KPI 확인과 자동 되돌림 조건, 반입 검토 항목에 입력 신뢰 추가 |
| 잔여 위험 | 교차 확인 지표 자체가 침해된 노드에서 오면 효과가 줄어든다. 노드 인증·수집 경로 보호와 함께 본다 |

**예 2. 운영 에이전트의 운영자 권한 상속**

| 항목 | 내용 |
|------|------|
| 기준 | 운영 에이전트는 전용 신원(Identity)과 도구별 최소 권한(Least Privilege)으로 동작하고, 위험 기준으로 정한 고위험 작업은 실행 내용을 보여 주는 사람 승인을 거친다(조직 내부 기준) |
| 관찰 | 장애 대응 에이전트가 요청한 운영자의 계정 권한으로 모든 운영 도구를 호출하며, 재시작·일괄 설정 변경에 승인 단계가 없다 |
| 영향(성립 조건) | 에이전트가 읽는 티켓·로그에 외부 영향이 섞이고 에이전트가 그 문장을 지시로 따를 수 있을 때, 운영자 권한 범위의 변경이 실행될 수 있다. 공격이 없어도 에이전트의 잘못된 판단이 같은 범위로 퍼질 수 있다 |
| 원인(가설) | 도입 초기 편의를 위해 운영자 세션을 그대로 위임했다 |
| 권고 | 에이전트 전용 신원, 조회·변경 도구 분리, 작업 단위의 한시적 권한 부여, 고위험 작업 승인(실행 명령·대상·영향 범위 표시), 실행 기록(요청 운영자·실행 에이전트·사용 도구·명령·대상·승인자·결과)의 연결 |
| 잔여 위험 | 승인 피로로 형식적 승인이 될 수 있다. 승인 대상 작업을 위험 기준으로 좁히고 승인율·거부율·승인 소요 시간, 승인 후 변경 취소·되돌림 사례를 관찰한다(내부 운영 지표) |

- 발견사항 하나에 여러 위협 분류(OWASP 항목, ATLAS 기법 등)를 붙일 때는 각각이 원인·경로·결과 중 무엇에 해당하는지와 성립 조건을 함께 적는다. 보고서 양식은 [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md)에 있다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 점검을 RIC 앱에서만 시작함 | 장비 내장 AI·분석 기능·운영 도구가 점검 밖에 남음 | 망 전체 AI 기능 목록부터 만든다(3.1 1단계) |
| 기능의 조치 수준을 도입 시점 기준으로만 앎 | 권고용이 자동 실행으로 바뀐 것을 놓침 | 조치 수준 변경을 승인 대상으로 두고 주기적으로 재확인 |
| 권한을 플랫폼·운영 계정 단위로만 확인함 | 개별 앱·에이전트의 과도한 권한을 놓침 | 앱·에이전트별 권한과 실제 행위 기록 비교 |
| 설정 존재만 확인함 | 보호·한계값이 실제로는 꺼져 있거나 작동하지 않음 | 행위 기록·시험 결과로 확인 |
| 중지·대체를 문서로만 확인함 | 실제 장애 때 AI 기능을 끄면 서비스도 멈춤 | 분리 환경에서 중지·되돌림 시험, 운영망은 범위 제한 시험 |
| 규제 적용을 통신 분야라는 이유만으로 판단함 | 적용 의무를 넓게 또는 좁게 잘못 판단 | 관할·지정 여부·사업자 지위·기능별로 확인 질문을 거쳐 법무 판단 |
| 발견사항에 성립 조건을 쓰지 않음 | 위험이 과장되거나 축소되어 우선순위가 틀어짐 | 기준·관찰·영향(성립 조건)·원인·권고·잔여 위험 형식 |

다른 영역과의 연결:

- 5G: 망 요소(Network Element) 위협은 [5G Security Risks](../../5g-security/security-risks/README.md)에 있다.
- AI 공통: 점검 방법·보고는 [AI Security Assessment](../ai-security-assessment/README.md), 체크리스트는 [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md)에 있다.
- AI 인프라: 실행 기반·모델 파일·사고 대응의 점검은 [AI Infrastructure in Practice](../ai-infrastructure-security/ai-infrastructure-in-practice.md)에 있다.

## 5. 심화 (Advanced)

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 점검 질문 |
|------|-------------|
| [01 Telecom AI Fundamentals](telecom-ai-fundamentals.md) | 망 안의 AI 기능이 모두 목록에 있는가? 기능마다 조치 수준·데이터 원천·공급자·모델 버전이 적혀 있는가? 피드백 데이터가 학습에 들어가는 경로가 승인을 거치는가? AI 기능을 끄면 어떤 기본 동작으로 돌아가는가? |
| [02 RAN AI/ML Security](ran-ai-ml-security.md) | 앱 반입 때 출처·서명·요구 권한·시험 결과를 확인하는가? 앱별 구독·제어 권한이 세분되고 실제 행위와 맞는가? 인터페이스 보호가 실제로 활성화되고 올바르게 구성되었는가? 입력 교차 확인과 출력 한계값이 있는가? 앱 간 충돌 조정은 어떤 충돌을 다루는가? |
| [03 Network Analytics & Automation Security](network-analytics-automation-security.md) | 분석 결과 소비자의 인가가 분석 유형·대상 단위로 나뉘는가? 외부 노출 범위와 집계 수준이 정해져 있는가? 원천 교차 확인이 있는가? 자동 실행 대상과 범위·빈도 제한, 되돌림이 있는가? 자동화 규칙·의도 변경이 승인 대상인가? |
| [04 AI in Network Operations & Security](ai-network-operations-security.md) | LLM 보조와 에이전트의 권한이 분리되어 있는가? 에이전트 전용 신원과 도구별 최소 권한이 있는가? 고위험 작업 승인 화면이 실제 실행 내용과 같은가? 탐지 모델의 회피 시험과 정상 기준 변화 감시가 있는가? 자동 대응에 영향 범위·지속 시간 제한과 자동 해제가 있는가? |

### 5.2 점검 범위 정하기

| 상황 | 우선 범위 |
|------|---------|
| O-RAN 구조를 새로 도입 | 02 전체(앱 반입·권한, 인터페이스 보호), 01의 목록·조치 수준, 실행 기반(클라우드 기반) 격리 |
| 장비 내장 AI만 쓰는 망 | 01의 목록·대체 동작, 공급자 확인 질문(갱신 경로·끄는 방법·데이터 사용) |
| 코어 분석 결과를 외부에 제공 | 03의 소비자 인가·외부 노출·사용자 동의 적용 여부, 3.3 규제 질문 |
| 관리 자동화 확대 | 03의 자동화 안전 장치, 01의 조치 수준 변경 관리(Change Management) |
| 운영 조직에 LLM 보조·에이전트 도입 | 04 전체, 외부 AI 서비스 데이터 전송 범위와 위탁·국외 이전 여부 |

- 범위표는 이 지식베이스의 예시이며, 실제 범위는 위험 평가(Risk Assessment)와 점검 목적에 따라 정한다 → [AI Security Assessment Fundamentals](../ai-security-assessment/ai-security-assessment-fundamentals.md).

### 5.3 기준 자료

이 문서는 새 기준 자료를 더하지 않는다. 각 점검 항목의 근거는 앞선 문서의 기준 자료(3GPP 규격·연구 보고서, O-RAN Alliance 규격, NSA·CISA, *Open RAN Security Considerations*, *NIST AI 100-2 E2025*, OWASP Top 10 for LLM Applications 2026)를 따른다.

## 관련 문서

- 상위: [Telecom AI Security](README.md)
- 이전: [AI in Network Operations & Security](ai-network-operations-security.md)
- 같은 하위 영역: [Telecom AI Fundamentals](telecom-ai-fundamentals.md), [RAN AI/ML Security](ran-ai-ml-security.md), [Network Analytics & Automation Security](network-analytics-automation-security.md)
- 점검: [AI Security Assessment](../ai-security-assessment/README.md), [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md)
- AI 인프라: [AI Infrastructure in Practice](../ai-infrastructure-security/ai-infrastructure-in-practice.md)
- 5G: [5G Security](../../5g-security/README.md)

## 출처

- 이 문서는 같은 하위 영역 01~04 문서와 연결된 AI 하위 영역 문서를 바탕으로 이 지식베이스가 재구성한 점검 지도다. 점검 원칙, 역할별 관점, 절차, 영역별 적용, 규제 확인 질문, 발견사항 예, 범위표는 이 지식베이스의 정리이며 표준이 정한 목록·절차가 아니다. 표준 조항 번호는 옮기지 않았다.
