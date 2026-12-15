# ML Security in Practice

> 약어: ML=Machine Learning, AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, API=Application Programming Interface, DP=Differential Privacy, LLM=Large Language Model

앞선 문서에서 다룬 ML 공격과 방어를 **실제 ML 서비스에 어떻게 적용하고 점검하는지** 잇는 문서다. 새 공격을 더하기보다 ① 어떤 공격에 어떤 통제를 먼저 둘지 고르는 기준, ② 앞 문서에서 다루지 않은 **모델 보호(워터마킹·지문)** 와 **머신 언러닝**(Machine Unlearning), ③ Web·Cloud·5G·LLM과의 연결, ④ 점검 절차를 정리한다.

## 1. 개요 (What)

ML 보안은 공격이 달라도 통제가 **접근·정보·모델·운영** 네 겹으로 나뉜다. 어디에 먼저 투자할지는 공격 갈래가 아니라 **위협 모델**(누가, 무엇에 접근할 수 있는가)이 정한다.

| 질문 | 절 |
|------|:---:|
| 우리 ML 서비스에서 어떤 공격이 현실적이고 어떤 통제를 먼저 두는가? | [3.1](#31-방어-선택-지도) |
| 모델 소유권·출처를 어떻게 보호하고 한계는? | [3.2](#32-모델-보호-워터마킹과-지문) |
| 학습 데이터(Training Data)를 삭제해야 할 때 모델은 어떻게 하는가? | [3.3](#33-머신-언러닝) |
| Web·Cloud·5G·LLM에는 어떻게 적용하는가? | [3.4](#34-영역별-적용) |
| 어떤 순서로 점검하고 결과를 어떻게 정리하는가? | [3.5](#35-점검-절차와-발견사항-정리-예) |

## 2. 배경 / 원리 (Why & How)

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["위협 모델<br>누가 무엇에 접근"] --> B["접근 통제<br>데이터·질의·모델"]
    B --> C["정보 최소화<br>출력·데이터"]
    C --> D["모델 안 방어<br>학습·견고성"]
    D --> E["시험<br>적응형 포함"]
    E --> F["운영 감시<br>재평가"]
    F --> A
```

텍스트 설명: 위협 모델에서 출발해 접근 통제(Access Control), 정보 최소화, 모델 안 방어를 순서대로 두고, 시험과 운영 감시로 확인한 뒤 결과를 위협 모델에 되돌려 반영한다. 공격 표면(Attack Surface)과 정보 노출을 줄이는 접근·데이터 통제를 기본으로 적용하되, 공격 유형에 따라 모델 내부의 직접 방어와 독립 검증을 함께 적용한다. 각 통제는 보호하는 보안 속성과 적용 한계를 구분하며 어느 하나도 단독으로 완전한 방어를 보장하지 않는다는 것이 이 하위 영역의 공통 원칙이다.

- **접근 통제는 기본이다.** 학습 데이터에 쓸 수 없는 공격자는 포이즈닝을, 질의할 수 없는 공격자는 추출·추론(Inference)을 못 한다.
- **모델 안 방어는 가정에 의존하지만 필요하다.** 접근 통제만으로 막을 수 없는 공격(예: 정상 인증된 사용자의 조작 입력)에는 적대적 학습(Adversarial Training)·인증 견고성(Certified Robustness) 같은 직접 방어가 필요하다. 적대적 학습·강건한 집계(Robust Aggregation)·차등 프라이버시는 위협 모델이 가정한 공격자에게만 효과를 말할 수 있다.
- **시험은 방어를 아는 공격자를 가정한다.** 알려진 공격만으로 시험하면 방어를 과대평가한다 → [AI Security Testing](../ai-security-assessment/ai-security-testing.md).

## 3. 상세 (Details)

### 3.1 방어 선택 지도

| 공격 | 접근·정보 통제 | 기술 방어(모델 내부·집계·프라이버시) | 독립 검증·시험·감시 | 자세한 문서 |
|------|--------------|---------------------------------|-------------------|-----------|
| 데이터·레이블 포이즈닝, 백도어 | 데이터 원천(Data Source) 권한, 출처·변경 이력, 재학습 승격 통제 | 견고한 학습(Robust Training), 데이터 정제(은밀한 오염·트리거 기반 백도어는 놓칠 수 있음) | 오염 시험, 트리거 기반 백도어 시험, 하위 집단 평가, 버전 비교, 학습 데이터·모델 출처 재검증 | [Data Poisoning & Backdoors](ml-data-poisoning-backdoor.md) |
| 회피 | 입력 경로 통제, 질의 인증·한도(정상 인증된 사용자의 조작 입력은 막지 못함) | 적대적 학습, 인증 견고성(회피에 직접 대응하는 방어) | 독립 검증·영향 완화(정책 검증, 고위험 조치의 별도 승인), 적응형 적대적 시험, 반복 질의 감시 | [Evasion Attacks](evasion-attacks.md) |
| 모델 추출 | 질의 인증·한도·기록, 출력 최소화, 모델 접근 통제 | 출력 후처리(출력 최소화와 겹치며 일반적 방어 보장은 아님) | 추출 시험, 질의 패턴 감시 | [Model Extraction & Privacy Attacks](model-extraction-privacy-attacks.md) |
| 멤버십 추론(Membership Inference)·모델 반전(Model Inversion)·속성 추론(Attribute Inference) | 출력 최소화(라벨만으로도 가능한 연구가 있어 완전한 방어가 아님), 학습 데이터 최소화(Data Minimization) | 과적합(Overfitting) 줄이기(DP와 같은 수학적 보장이 아님), 차등 프라이버시 학습(보호 단위(Unit of Privacy)·인접 데이터셋(Neighboring Datasets)·ε·δ·회계를 명시할 때) | 멤버십 추론 시험, 모델 반전·민감 속성 재구성 시험, 속성 분포 추론(Property Inference) 시험, 출력 형태·권한별 노출 비교 | [Model Extraction & Privacy Attacks](model-extraction-privacy-attacks.md) |
| 연합 학습의 업데이트 공격 | 참여자 등록·인증, 업데이트 제한, 통신 보호 | 강건한 집계(무결성(Integrity)), 안전 집계(기밀성(Confidentiality)), DP(정보 노출 제한) — 목적이 서로 다름 | 악성 참여자 모의, 집계 결과 검증, 정보 노출 시험 | [Federated Learning Security](federated-learning-security.md) |
| 모델 파일 변조·유출 | 모델 저장소(Model Registry) 접근 통제, 서명·해시(악성 파일이 정상 서명으로 배포되는 경우는 막지 못함) | 해당 없음 | 접근 점검, 무결성(Integrity) 확인. 유출본·재배포본의 사후 식별(워터마킹·지문)은 예방이 아니라 사후 확인 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |

- 이 표는 이 하위 영역의 정리이며 표준의 공식 대응표가 아니다.
- **어떤 행을 먼저 고를지**는 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)의 위협 모델링과 [AI Threat Modeling](../ai-security-assessment/ai-threat-modeling.md)으로 정한다. API가 외부에 공개되는지, 내부 서비스인지, 재학습 순환이 있는가, 입력을 공격자가 만들 수 있는가가 선택을 좌우한다.

### 3.2 모델 보호: 워터마킹과 지문

모델은 학습 비용이 큰 자산이다. 추출·유출된 모델이나 무단 사본이 의심될 때 **소유권과 출처를 확인**하는 보조 수단이 있다.

| 기법 | 뜻 | 쓰임 |
|------|----|------|
| 모델 워터마킹(Model Watermarking) | 모델 내부(파라미터·내부 표현(Internal Representation))에 소유권 식별 신호를 심거나, 비밀 트리거 입력에 대한 고유한 응답으로 소유권을 입증 | 의심 모델이 우리 모델에서 나왔는지 확인 |
| 모델 지문(Model Fingerprinting) | 모델의 고유한 출력·행동 특성으로 모델을 식별(모델을 바꾸지 않는 방식도 있음). 미세 조정(Fine-tuning)·입력 분포·추론 설정에 따라 지문이 달라질 수 있어 불변 속성으로 단정하지 않음 | 사본·파생 모델 식별 |
| 출력 워터마킹(Output Watermarking) | 생성 콘텐츠에 출처 표시 신호를 넣음 | 생성물의 출처 표시. 모델 소유권 보호와는 목적이 다름 |

- **한계를 정확히 안다.** 모델을 미세 조정(Fine-tuning)·가지치기(Pruning)·증류하면 워터마크나 지문이 약해질 수 있다는 연구가 있고, 공격자가 알고 제거를 시도하면 더 그렇다. 약해지는 정도는 삽입 방식, 위치, 검증 방식, 변형의 강도에 따라 다르며 모든 워터마크가 취약한 것은 아니다. 워터마킹·지문의 용어와 범위는 연구마다 조금씩 달라, 위 구분은 이 지식베이스의 설명 체계다.
- **추출 자체를 막는 수단이 아니다.** 질의를 통한 모델 추출은 [Model Extraction & Privacy Attacks 5.1 예방](model-extraction-privacy-attacks.md#51-예방)의 질의·출력 통제로 막고, 워터마킹·지문은 **사후 확인**을 돕는다.
- **법적·계약적 효력은 별개다.** 소유권 입증이 소송이나 계약에서 어떻게 평가되는지는 관할과 사안에 따라 다르며, 기술 신호는 증거 가운데 하나다.
- 모델 서명·해시 같은 **무결성 확인**은 변조를 찾는 수단이고 출처 확인과 목적이 다르다 → [LLM Supply Chain 5.1 예방](../llm-security/llm-supply-chain.md#51-예방). 개요는 [AI Security vs Safety 3.4 모델 검증 기법](../fundamentals/ai-security-vs-safety.md#34-모델-검증-기법)에 있다.

### 3.3 머신 언러닝

**머신 언러닝(Machine Unlearning)** 은 이미 학습한 모델에서 **특정 학습 데이터의 영향을 제거**하려는 기법이다. 쓰이는 상황은 다음과 같다.

| 상황 | 이유 |
|------|------|
| 삭제 요청·동의 철회를 받은 개인 데이터 | 원천 데이터를 지워도 학습한 모델에 영향이 남을 수 있음 |
| 오염·백도어가 발견된 데이터 | 오염 샘플의 영향을 모델에서 빼야 함 |
| 저작권·사용 허가가 문제 된 데이터 | 학습에서 제외해야 함 |
| 모델 폐기·정리 | 남은 모델·사본의 정리 → [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기) |

| 접근 | 내용 | 비고 |
|------|------|------|
| 정확한 언러닝(Exact Unlearning) | 삭제 대상 데이터를 제외하고 원래 학습 알고리즘을 수행한 결과와 동등한 모델을 얻는 것이 목표. 전체 재학습 결과가 동등성을 판단하는 기준이며, 매번 전체 재학습을 해야 한다는 뜻은 아니다 | 가장 확실하지만 비용이 큼. 데이터를 조각(shard)으로 나눠 따로 학습하고 해당 조각만 재학습하는 설계(SISA 등)로 비용을 줄이는 연구가 있으나, 학습 알고리즘과 분할·집계 설계의 조건을 만족해야 정확하다고 할 수 있음 |
| 근사 언러닝(Approximate Unlearning) | 기존 모델의 파라미터·구조·동작을 직접 바꿔 영향을 줄임(특정 데이터의 학습 영향을 되돌리는 최적화, 파라미터 수정, 증류 등) | 비용이 적지만 정확한 재학습과 동등하다는 보장이 제한되고 정상 성능에 부작용이 있을 수 있음 |
| 출력 단계 억제 | 특정 정보를 출력하지 않도록 필터링 | 응답을 억제할 뿐 모델 내부의 학습 영향이 제거되었다는 증거가 아님. 언러닝의 완성된 형태로 쓰지 않음 |

- **검증이 어렵다.** 삭제 대상 정보의 영향이 충분히 제거되었는지 확인하는 방법도 완성되지 않았다. 멤버십 추론·데이터 재구성·삭제 전후 출력 비교 같은 시험은 영향이 남았는지에 대한 경험적 증거를 주지만, 공격이 성공하지 않았다는 사실이 정보의 완전한 제거를 증명하지는 않는다(공격이 약하거나, 정보가 파라미터에 남아도 질의에서 드러나지 않을 수 있다). 시험 결과를 실제 제거율로 읽지 않는다. 강한 보장을 주장하려면 적용한 학습·삭제 알고리즘, 데이터 처리 이력, 삭제 절차에 대한 감사 가능한 증거도 함께 검토한다 → [Model Extraction & Privacy Attacks 5.3 시험](model-extraction-privacy-attacks.md#53-시험).
- **설계에서 줄이는 것이 낫다.** 학습 전에 민감 데이터를 최소화하고, 데이터셋·모델 버전·학습 기록을 남겨 **어느 모델이 어느 데이터를 썼는지** 추적할 수 있게 하고, 재학습 계획을 미리 정해 둔다.
- **법적 의무와 기술은 별개다.** 삭제 요구가 모델에 어떻게 적용되는지는 관할·적용 법·사안에 따라 다르며, 언러닝 기법을 쓴다고 법적 의무가 자동으로 충족되지 않는다.

### 3.4 영역별 적용

| 영역 | 적용 | 연결 |
|------|------|------|
| Web·API | 모델 추론 API는 일반 API 통제(인증, 속도 제한(Rate Limiting), 입력 검증(Input Validation), 기록)에 ML 특화 통제(출력 정보 최소화, 반복 질의 감시)를 더한다 | [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
| Cloud | 관리형 ML 서비스의 데이터 저장소·모델 저장소·학습 환경 접근 통제, 서비스 신원(Service Identity), 로그 | [Cloud Security](../../cloud-security/README.md) |
| 보안 운영(Security Operations) | 보안 도구가 ML이면 회피를 가정하고 보조 탐지·재평가를 둔다 | [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md) |
| 5G·통신 | 망 운영·트래픽 분석 모델의 포이즈닝·회피와 학습 데이터 공급 경로 | [O-RAN AI/ML 모델 포이즈닝(Model Poisoning)](../../5g-security/security-risks/09-oran-security/README.md) |
| LLM | 같은 원리의 변형. 프롬프트 인젝션(Prompt Injection)·학습 데이터 오염·정보 노출·무제한 소비(Unbounded Consumption) | [LLM Security in Practice](../llm-security/llm-security-in-practice.md) |
| 인프라 | 모델 파일·가속기(Accelerator)·서빙의 통제 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |

### 3.5 점검 절차와 발견사항 정리 예

**점검 절차**

| 단계 | 할 일 | 산출물 |
|------|------|-------|
| 1. 범위 | 점검할 ML 모델·데이터·질의 경로·재학습 경로 목록 | 자산 목록(Asset Inventory) |
| 2. 위협 모델 | 공격자의 지식(Adversary Knowledge)·능력·접근, 가정한 공격 갈래 | 위협 모델 기록 → [Adversarial ML Fundamentals 3.3 ML 서비스의 위협 모델 작성](adversarial-ml-fundamentals.md#33-ml-서비스의-위협-모델-작성) |
| 3. 통제 확인 | 접근·정보·모델 안 방어가 가정과 맞게 적용되었는지 | 통제 확인표 → [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md) |
| 4. 시험 | 위협 모델별·적응형 시험 | 시험 기록 → [AI Security Testing](../ai-security-assessment/ai-security-testing.md) |
| 5. 평가·보고 | 위험 등급과 완화 우선순위 | 보고서 → [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md) |

**발견사항(Finding) 정리 예**(가상의 시스템, 실제 평가 결과가 아님)

| 영역 | 발견 | 근거 | 완화 |
|------|------|------|------|
| 질의 | 외부 API가 클래스별 확률을 모두 반환하고 질의 한도가 없음 | API 설정, 응답 샘플 | 필요한 정보로 축소, 질의 인증·한도, 요청자별 기록 |
| 데이터 | 사용자 피드백이 검증 없이 재학습에 쓰임 | 파이프라인 설정 | 재학습 승격 통제, 새 모델과 이전 모델 비교 |
| 시험 | 방어를 알고 우회하는 시험이 없고 알려진 공격만 시험 | 시험 기록 | 적응형 시험을 정기 시험에 추가 |
| 외부 모델 | 출처가 불명확한 사전 학습 모델(Pre-trained Model)을 직접 사용 | 모델 목록 | 출처·무결성 확인, 격리 환경 평가 |
| 삭제 | 삭제 요청 시 모델에 대한 대응 절차가 없음 | 절차 문서 | 학습 기록 추적, 재학습 계획 |

- 표현은 "통제가 없다"처럼 판정하기보다 **무엇을 확인했고 무엇은 확인하지 못했는지**를 함께 쓴다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 공격 갈래별로 통제를 따로 쌓음 | 중복·누락, 비용 증가 | 위협 모델에서 출발해 접근·정보 통제를 공통으로 둠 |
| 모델 안 방어만 믿음 | 방어를 아는 공격자에게 우회 | 접근·정보 통제와 독립 검증·영향 완화를 함께 둠 |
| 알려진 공격으로만 시험 | 방어 과대평가 | 적응형 시험, 위협 모델별 시험 |
| 워터마킹을 추출 방어로 착각 | 추출이 일어나도 막지 못함 | 질의·출력 통제로 예방, 워터마킹은 사후 확인 |
| 삭제 요청에 원천 데이터만 삭제 | 모델에 영향이 남음 | 학습 기록 추적, 재학습·언러닝 절차 |
| 질의·학습 데이터 기록이 없음 | 사고 때 원인 추적 불가 | 요청자별 질의 기록, 데이터·모델 버전 관리 |
| 연합 학습이라 데이터가 안전하다고 봄 | 업데이트 경로의 오염·추론 | 위협 모델에 참여자와 서버를 포함 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 질문 |
|------|---------|
| [Adversarial ML Fundamentals](adversarial-ml-fundamentals.md) | 위협마다 목표·단계·지식·필요 능력이 기록되어 있는가? |
| [Data Poisoning & Backdoors](ml-data-poisoning-backdoor.md) | 학습·재학습 데이터의 원천과 쓰기 권한자가 관리되고 승격 전 검사가 있는가? |
| [Evasion Attacks](evasion-attacks.md) | 오판의 피해를 줄이는 보조 통제가 있고 적응형 시험을 했는가? |
| [Model Extraction & Privacy Attacks](model-extraction-privacy-attacks.md) | 질의 한도·출력 최소화가 있고 DP 등 보호의 보호 단위와 설정이 기록되어 있는가? |
| [Federated Learning Security](federated-learning-security.md) | 악성 참여자 가정과 집계·안전 집계의 조합이 문서화되어 있는가? |
| 이 문서 | 모델 소유권 확인 수단과 삭제 요청 대응 절차가 있는가? |

### 5.2 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 분류와 방어·한계의 근거 |
| OWASP AISVS 1.01 | 학습 데이터·모델 수명주기·적대적 견고성(Adversarial Robustness)·모니터링 검증 요구사항(장 이름 수준) |
| OWASP ML Security Top 10 | 인식 문서(기준판 확인 후 인용) |
| MITRE ATLAS | AI 시스템 공격 기법(기준판을 함께 적음) |

## 관련 문서

- 상위: [ML Security](README.md)
- 이전: [Federated Learning Security](federated-learning-security.md)
- 점검: [AI Security Assessment](../ai-security-assessment/README.md)
- 위협 모델링: [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- LLM 적용: [LLM Security in Practice](../llm-security/llm-security-in-practice.md)
- 일반 보안: [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI 100-2 E2025* | 공격 분류와 방어의 한계에 대한 앞선 문서의 근거 |
| OWASP AISVS 1.01, OWASP ML Security Top 10, MITRE ATLAS | 검증 요구사항, 위험 인식, 공격 기법의 역할 |
| 모델 워터마킹·지문·머신 언러닝에 관한 공개 연구와 일반 기술 자료 | 기법의 개념 수준 설명과 한계 |

- 방어 선택 지도, 영역별 적용 표, 점검 절차와 발견사항 정리 예는 앞선 문서와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다.
