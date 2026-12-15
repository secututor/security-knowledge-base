# MLOps & LLMOps Pipeline Security

> 약어: AI=Artificial Intelligence, ML=Machine Learning, MLOps=Machine Learning Operations, LLMOps=Large Language Model Operations, LLM=Large Language Model, CI/CD=Continuous Integration/Continuous Delivery, RAG=Retrieval-Augmented Generation, IaC=Infrastructure as Code, NIST=미국 국립표준기술연구소, SP=Special Publication, SSDF=Secure Software Development Framework, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

데이터를 모으고, 모델을 학습·평가하고, 승인하고, 배포하는 **AI 개발·운영 파이프라인**의 보안을 설명하는 문서다. 일반 CI/CD(Continuous Integration/Continuous Delivery) 파이프라인의 보안 원리는 [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md)에, 외부 모델·데이터셋의 변조·위장 공격은 [LLM Supply Chain](../llm-security/llm-supply-chain.md)에, 학습 데이터(Training Data) 오염 공격은 [Data & Model Poisoning](../llm-security/data-model-poisoning.md)에 있다. 이 문서는 그 위에서 **AI 파이프라인의 단계별 통제, 모델 저장소(Model Registry)와 승급, 평가·검증 게이트, 배포·롤백**을 이어 준다. 개요 지도는 [AI Infrastructure Security](README.md)에 있고, 구성과 신뢰 경계(Trust Boundary)는 [AI Infrastructure Fundamentals](ai-infrastructure-fundamentals.md)에 있다.

## 1. 개요 (What)

**MLOps(Machine Learning Operations)** 는 머신러닝 모델을 만들고 배포하고 운영하는 과정을 자동화·표준화하는 실무이고, **LLMOps(Large Language Model Operations)** 는 이를 대규모 언어 모델 기반 애플리케이션(프롬프트, 검색 증강(RAG), 도구 연동, 외부 모델 호출)으로 넓힌 실무 용어다. 둘 다 업계에서 쓰는 실무 용어이며 조직과 플랫폼에 따라 범위와 구성요소가 다르다. 모든 구현에 공통인 단일 표준 정의나 필수 단계 목록을 뜻하지 않는다.

AI 파이프라인은 일반 소프트웨어 파이프라인과 닮았지만 **코드뿐 아니라 데이터와 모델 아티팩트가 산출물과 동작을 결정**하고, **고가의 가속기와 대용량 데이터에 대한 권한이 모이며**, **실험 환경의 자유로운 코드 실행이 운영 경로와 이어진다.**

비유하면 **약품 제조 공정**이다. 원료(데이터)를 들이고, 배합(학습)하고, 품질 검사(평가)를 하고, 출하 승인을 받고, 배송(배포)한다. 원료가 오염되거나, 검사 단계가 생략되거나, 출하 승인 권한이 한 사람에게 있거나, 배송 경로가 뚫리면 최종 제품이 위험해진다.

| 질문 | 절 |
|------|:---:|
| 파이프라인의 어디가 공격 표면인가? | [3.1](#31-파이프라인-구성과-공격-표면) |
| 데이터 수집·변환의 무결성(Integrity)과 계보는 어떻게 지키는가? | [3.2](#32-데이터-수집변환의-무결성과-계보) |
| 학습·실험 환경은 어떻게 통제하는가? | [3.3](#33-학습실험-환경) |
| 평가·검증 게이트는 어떻게 설계하는가? | [3.4](#34-평가와-검증-게이트) |
| 모델 저장소와 승급은 어떻게 통제하는가? | [3.5](#35-모델-저장소와-승급) |
| 배포는 어떻게 지키고 되돌리는가? | [3.6](#36-배포-파이프라인) |
| 파이프라인의 비밀·권한은? | [3.7](#37-비밀자격-증명과-권한) |
| LLMOps에서 더 생기는 것은? | [3.8](#38-llmops에서-더해지는-요소) |

## 2. 배경 / 원리 (Why & How)

### 2.1 파이프라인이 노려지는 이유

아래는 일반 소프트웨어 파이프라인과 비교한 **경향**이다. 모든 조직이 같은 정도로 해당하지는 않는다.

| 이유 | 설명 |
|------|------|
| 권한이 모임 | 데이터 접근, 가속기 사용, 모델 저장소 쓰기, 배포 권한이 한 체계에 모이는 경우가 많음 |
| 산출물이 데이터에 의존 | 학습·참조 데이터의 변화가 모델 동작을 바꿈(데이터가 실행 코드라는 뜻은 아님) |
| 실험 환경의 자유도 | 연구자가 노트북·실험 서버에서 외부 패키지·모델을 받아 자유롭게 코드를 실행 |
| 장시간·고비용 작업 | 작업이 길고 비싸 중간에 검사하기 어렵고, 자원 남용의 영향이 큼 |
| 사람의 눈이 적음 | 자동으로 돌아가므로 이상 동작을 알아차리기 어려움 |
| 외부 아티팩트 반입 | 사전 학습 모델·데이터셋·패키지를 외부에서 받아 들임 |

### 2.2 파이프라인의 흐름과 게이트

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["수집<br>원천 승인"] --> B["정제·라벨<br>데이터셋 버전"]
    B --> C["학습<br>실험 환경"]
    C --> D["평가<br>검증 게이트"]
    D --> E["모델 저장소<br>등록"]
    E --> F["승급 승인<br>운영 상태"]
    F --> G["배포<br>서빙"]
    G --> H["운영 피드백<br>재학습 후보"]
    H --> A
```

텍스트 설명: 데이터는 승인된 원천에서 수집되어 정제·라벨링을 거쳐 버전이 고정된 데이터셋이 된다. 학습 환경에서 모델을 학습하고 평가·검증 게이트를 통과한 모델만 모델 저장소에 등록되며, 별도의 승급 승인을 받아 운영 상태가 된 뒤 서빙으로 배포된다. 운영에서 나온 피드백과 입력은 재학습 후보로 다시 수집 단계로 들어가며 이때도 승인이 필요하다. 이 흐름은 이 지식베이스가 정리한 **개념 모델**이며 조직마다 단계 이름과 구분이 다르다.

- **게이트는 되돌리기 어려워지는 지점 앞에 둔다.** 학습 전(데이터), 등록 전(평가), 운영 상태 전(승급), 배포 전(서명·구성)이 그런 지점이다.
- 운영 피드백이 재학습으로 돌아오는 **고리**는 오염이 운영 중에도 들어올 수 있는 경로다 → [AI System Architecture & Lifecycle 2.1 수명주기는 고리다](../fundamentals/ai-system-architecture-lifecycle.md#21-수명주기는-고리다).

## 3. 상세 (Details)

### 3.1 파이프라인 구성과 공격 표면

| 단계 | 입력 → 산출 | 위험(조건부) | 통제 방향 |
|------|-----------|-----------|---------|
| 수집 | 원천 → 원본 데이터 | 승인되지 않은 원천, 수집 작업 변조, 개인정보 과다 수집 | 원천 승인 목록, 수집 작업 권한, 최소 수집 |
| 정제·변환·라벨 | 원본 → 데이터셋 | 정제 코드 변조, 라벨 작업자 경로의 오염, 중간 산출물 노출 | 변환 코드 변경 통제, 라벨 품질 검수, 중간 산출물 접근 통제(Access Control) |
| 학습 | 데이터셋·코드·설정 → 모델 | 학습 환경 침해, 외부 모델·패키지 반입, 자격 증명(Credential) 노출 | 환경 격리, 반입 검증, 최소 권한(Least Privilege) |
| 평가 | 모델·평가 세트(Evaluation Set) → 결과 | 평가 세트 오염·유출, 결과 조작, 게이트 우회 | 평가 데이터 격리, 게이트 기준 변경 통제 |
| 등록 | 모델 → 저장소 항목 | 승인되지 않은 업로드, 메타데이터 위조 | 업로드 권한, 서명·해시, 불변 버전(Immutable Version) |
| 승급 | 등록 모델 → 운영 상태 | 단독 승급, 승인 우회 | 승급 권한 분리, 승인 기록 |
| 배포 | 운영 모델 → 서빙 | 배포 자격 증명 탈취, 이미지 변조, 구성 드리프트(Drift) | 단기 자격(Short-lived Credential), 이미지 서명(Image Signing)·스캔, 구성 코드화(Configuration as Code) |
| 피드백 | 운영 데이터 → 재학습 후보 | 점진적 오염(Gradual Poisoning), 개인정보의 재사용 | 재학습 데이터 승인, 목적 확인 |

- 단계별 **공격 기법의 설명**은 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)과 [ML Security](../ml-security/README.md)에 있고, 이 표는 파이프라인 **인프라 통제 위치**를 정리한 것이다. 공격이 성립하려면 필요한 접근·권한 조건이 있으므로 표의 위험은 조건부다.

### 3.2 데이터 수집·변환의 무결성과 계보

| 통제 | 내용 |
|------|------|
| 원천 승인 | 학습·참조에 쓸 수 있는 원천 목록과 승인 절차(출처 신뢰, 이용 권리) → [AI Data, Privacy & IP Governance 3.2 학습 데이터와 지식재산](../ai-governance/ai-data-privacy-ip-governance.md#32-학습-데이터와-지식재산) |
| 수집·변환 작업 권한 | 수집·정제 작업을 만들고 바꿀 수 있는 사람과 계정을 제한하고 변경을 기록 |
| 데이터셋 버전 고정(Version Pinning) | 학습에 쓰는 데이터셋을 버전·해시로 고정해 같은 이름의 내용이 몰래 바뀌지 않게 함 |
| 변환 일치 | 학습 시 변환과 운영 시 변환이 같은 코드·설정인지 확인 |
| 라벨 통제 | 라벨 작업자 권한, 품질 검수, 라벨 변경 기록 |
| 계보 기록 | 어떤 모델이 어떤 데이터셋 버전·코드·설정으로 학습되었는지 연결 → [AI System Architecture & Lifecycle 3.5 데이터 출처와 계보](../fundamentals/ai-system-architecture-lifecycle.md#35-데이터-출처와-계보) |
| 재학습 데이터 승인 | 운영 입력·사용자 피드백이 학습에 쓰이기 전 출처·품질·개인정보·목적 확인 |
| 중간 산출물 보호 | 정제·변환 중간 파일, 특징 저장소(Feature Store)의 접근 통제와 보존 기한 |

- 정제 규칙이 결과를 좌우하고 이상값 제거(Outlier Removal)가 공격 흔적을 지울 수 있으므로, 정제 규칙의 변경을 기록한다 → [AI System Architecture & Lifecycle 3.3 데이터 수명주기](../fundamentals/ai-system-architecture-lifecycle.md#33-데이터-수명주기).
- 데이터 오염의 예방·탐지·복구 비용은 [Data & Model Poisoning 5.1 예방](../llm-security/data-model-poisoning.md#51-예방)에 있다. 이 절의 통제는 그 예방 통제를 **파이프라인 구현으로 옮긴 것**이다.
- 계보가 있어야 문제 데이터가 발견되었을 때 **어떤 모델이 영향받는지** 찾는다 → [AI Data, Privacy & IP Governance 3.3 파생 데이터와 규제 오염](../ai-governance/ai-data-privacy-ip-governance.md#33-파생-데이터와-규제-오염).

### 3.3 학습·실험 환경

실험 환경은 자유가 필요한 곳이면서 가장 느슨해지기 쉬운 곳이다. 이곳에서 만든 모델이 운영으로 올라간다.

| 통제 | 내용 |
|------|------|
| 환경 분리 | 학습·실험 환경과 운영 서빙의 계정·네트워크·자격 증명 분리 → [AI Infrastructure Fundamentals 3.3 환경 분리와 제로 트러스트](ai-infrastructure-fundamentals.md#33-환경-분리와-제로-트러스트) |
| 데이터 접근 | 연구자별·작업별로 필요한 데이터셋만 읽기 권한, 민감 데이터 영역에서는 반출 통제 |
| 노트북·실험 서버 | 인터넷·넓은 내부망 노출 금지, 강한 인증, 세션 제한, 기본 하드닝 → [AI Infrastructure Fundamentals 3.4 기본 하드닝](ai-infrastructure-fundamentals.md#34-기본-하드닝) |
| 외부 패키지·모델 반입 | 신뢰하는 저장소에서만 받고, 낯선 모델 파일은 격리된 시험 환경에서 먼저 로드·평가 → [LLM Supply Chain](../llm-security/llm-supply-chain.md) |
| 송신 통제 | 학습 환경의 외부 송신 허용 목록(Allowlist), 데이터 대량 반출 탐지 |
| 자격 증명 | 코드·노트북·실험 기록에 비밀을 남기지 않음, 단기 자격 → [3.7](#37-비밀자격-증명과-권한) |
| 자원 쿼터 | 사용자·프로젝트별 가속기·저장소 쿼터와 비용 알림(남용 억제) |
| 실험 기록 | 학습 설정·결과·지표를 기록하되 민감 정보가 기록에 남지 않게 함 |
| 임시 자원 정리 | 종료된 작업의 체크포인트·캐시·임시 저장소·클러스터 정리 |

- 실험 환경을 운영 수준으로 막으면 연구가 막히므로 **실험 환경과 운영 경로를 구분**하고, 실험 결과가 운영으로 가는 지점(등록·승급)에 게이트를 두는 구조가 일반적이다. 어느 수준으로 열지는 데이터 민감도와 위험 등급에 따른다.

### 3.4 평가와 검증 게이트

게이트는 **통과 기준이 있고, 우회가 어렵고, 통과 기록이 남는** 검사 지점이다.

| 게이트 | 확인 내용 | 유의점 |
|--------|---------|--------|
| 데이터 검사 | 출처·무결성·이상 분포·개인정보·금지 데이터 | 검사 한계가 있어 통과가 오염 없음의 증거는 아님 |
| 재현성(Reproducibility) 기록 | 코드·데이터 버전·설정·환경이 기록되어 재현 가능 | 완전한 재현이 어려운 학습도 있어 한계 기록 |
| 성능 평가 | 정확도·견고성·지연 등 용도 기준 | 평가 세트가 학습에 섞이지 않게 격리 → [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |
| 보안 시험 | 백도어(Backdoor)·민감 정보 노출·공격 내성 시험 | 시험 조건 안에서의 결과임을 기록 → [AI Security Testing](../ai-security-assessment/ai-security-testing.md) |
| 공정성·안전 평가 | 집단별 결과, 유해 출력 | 모든 모델에 같은 지표를 쓰지 않고 사용 맥락과 영향에 따라 범위를 정함. 지표 선택 근거와 한계 → [Responsible AI: Fairness & Transparency](../ai-governance/responsible-ai-fairness-transparency.md) |
| 출처·서명 확인 | 외부 모델·구성요소의 출처, 서명·해시 | 서명은 출처·무변조 확인이며 안전성 보증이 아님 |
| 라이선스·권리 확인 | 데이터·모델의 이용 조건 | 확인하지 못한 항목은 잔여 위험(Residual Risk)으로 기록 |

- **게이트 기준을 바꿀 수 있는 사람과 모델을 통과시키는 사람을 분리**한다. 같은 사람이 기준을 낮추고 통과시키면 게이트가 의미를 잃는다. 이는 직무 분리(Separation of Duties) 원칙에 따른 권고이며 특정 AI 표준이 서로 다른 두 사람을 요구하는 것은 아니다. 소규모 조직은 독립적인 2차 승인, 변경 이력, 사후 검토 같은 보완 통제(Compensating Control)를 둔다.
- 게이트를 통과하지 못했을 때의 **예외 승인**은 기한과 보완 통제를 붙여 기록한다 → [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](../ai-governance/human-oversight-accountability-audit.md#33-개입승인중지-권한).
- 게이트의 엄격함은 위험 등급에 따라 다르게 둔다 → [AI Risk & Impact Assessment 3.6 등급과 통제의 연결](../ai-governance/ai-risk-impact-assessment.md#36-등급과-통제의-연결).
- 평가 결과의 일반 설계는 일반 소프트웨어의 보안 게이트와 같은 원칙이다 → [Secure Development Fundamentals 3.5 보안 게이트와 예외](../../security-fundamentals/secure-development/secure-development-fundamentals.md#35-보안-게이트와-예외).

### 3.5 모델 저장소와 승급

**모델 저장소(Model Registry)** 는 모델 파일, 버전, 상태, 메타데이터를 관리하는 곳이다. 서빙이 신뢰하는 아티팩트의 출처이므로 파이프라인의 핵심 통제 지점이다.

| 통제 | 내용 |
|------|------|
| 버전 불변성(Version Immutability) | 한 번 등록한 버전의 내용을 바꿀 수 없고, 수정은 새 버전으로 |
| 업로드 권한 | 누가 등록할 수 있는지 제한, 학습 작업의 서비스 신원(Service Identity)으로만 등록 |
| 승급 권한 | 개발→검증→승인→운영 같은 상태 전환을 별도 승인자가 수행(업로드 권한과 분리) |
| 메타데이터 | 용도·평가 결과·한계·데이터 버전·코드 버전·위험 등급(모델 카드(Model Card)) → [Responsible AI: Fairness & Transparency 3.3 모델·데이터 문서화](../ai-governance/responsible-ai-fairness-transparency.md#33-모델데이터-문서화) |
| 승인 시점 구성 기록 | 승인한 가중치(Weight) 해시, 토크나이저·설정·런타임, 평가 결과 → [5.1](#51-승인-시점-구성-기록-항목-예) |
| 서명·무결성 | 등록 시 서명·해시를 기록하고 배포·로드 때 검증 → [Model & Data Asset Protection](model-data-asset-protection.md) |
| 외부 모델 반입 경로 | 외부 모델은 격리 평가를 거쳐 내부 저장소에 별도 상태로 등록 |
| 폐기·사용 중지 | 취약·문제 발견 모델을 사용 중지 상태로 표시하고 서빙 참조를 차단 |
| 접근 로그 | 등록·승급·다운로드 기록과 이상 탐지 |

- 서빙 소프트웨어가 **저장소 이름이나 변경 가능한 별칭만 참조**하면 별칭이 가리키는 대상이 바뀌어도 모르고 다음 로드 때 의도하지 않은 버전을 가져올 수 있다(별칭을 이렇게 구현한 모델 저장소가 있으며, 모든 저장소가 같지는 않다). 운영 배포에서는 불변 버전 식별자나 아티팩트 해시를 기록·검증한다 → [LLM Supply Chain 5.1 예방](../llm-security/llm-supply-chain.md#51-예방).
- 승급 승인은 위험 등급과 연결해 높은 등급일수록 승인자와 증거 요구를 늘린다. 승인 기록은 [Human Oversight, Accountability & Audit 3.4 책임성과 거버넌스 산출물](../ai-governance/human-oversight-accountability-audit.md#34-책임성과-거버넌스-산출물)의 산출물로도 쓰인다.

### 3.6 배포 파이프라인

| 통제 | 내용 |
|------|------|
| 패키징·컨테이너화 | 최소 이미지(Minimal Image), 승인된 기반 이미지(Base Image), 이미지 서명·취약점(Vulnerability) 스캔 → [Container Security](../../cloud-security/cloud-native/container-security.md) |
| 구성의 코드화 | 서빙 구성을 IaC(Infrastructure as Code)·버전 관리로 두고 수동 변경과 구성 드리프트를 탐지 → [Cloud Secure Configuration](../../cloud-security/posture-compliance/cloud-secure-configuration.md) |
| 배포 자격 증명 | 단기·범위 제한 자격 증명, 배포 작업만 서빙을 바꿀 수 있음 |
| 승인된 모델만 배포 | 운영 상태가 아닌 모델의 배포 차단 |
| 환경별 승급 경로 | 시험 → 준운영(Staging) → 운영 단계, 환경 간 자격 증명 분리 |
| 단계적 롤아웃(Staged Rollout)·롤백 | 카나리, 지표 확인, 이전 버전 보존과 시험된 롤백 → [Model Serving & Inference Security 3.8 변경과 롤아웃](model-serving-inference-security.md#38-변경과-롤아웃) |
| 배포 기록 | 누가 언제 어떤 모델·구성을 올렸는지 기록하고 변경 알림 |

- 파이프라인 도구(CI/CD)의 권한과 시크릿, 러너, 서드파티 확장의 위험은 일반 CI/CD 보안과 같다 → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md).
- 학습 파이프라인과 배포 파이프라인이 **같은 서비스 계정(Service Account)이나 자격 증명을 공유**하고 그 계정이 운영 배포 권한까지 가지면 학습 환경 침해가 운영 모델 배포로 확산될 수 있다. 확산 여부는 계정 권한, 자격 증명 접근 가능성, 파이프라인 간 신뢰 관계(Trust Relationship), 배포 승인 통제에 달려 있다. 계정·자격 증명·권한을 분리하고 배포 승인 경계를 독립적으로 운영한다.

### 3.7 비밀·자격 증명과 권한

| 통제 | 내용 |
|------|------|
| 비밀 저장소 | 데이터 접근 자격, 모델 저장소 토큰, 외부 API 키를 전용 비밀 관리(Secrets Management) 체계에 보관 → [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md) |
| 하드코딩 금지 | 코드·노트북·이미지·설정·실험 기록에 비밀이 들어가지 않게 스캔 |
| 단기 자격 | 작업 단위로 발급하는 단기 토큰, 장기 키 최소화 |
| 작업별 최소 권한 | 학습 작업은 필요한 데이터만 읽고, 등록 외 쓰기를 하지 못함 |
| 워크로드 신원 | 파이프라인 작업·서비스가 사람 계정이 아닌 워크로드 신원으로 접근 → [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md), [AI Workload Identity & Access](ai-workload-identity-access.md) |
| 회전·회수 | 탈취가 의심될 때 토큰·키를 빠르게 회수 |
| 사람 접근 | 파이프라인 관리자 권한은 강한 인증과 감사 |

### 3.8 LLMOps에서 더해지는 요소

LLM 기반 애플리케이션에서는 모델 가중치 외에 **함께 배포되는 구성요소**가 동작을 바꾼다.

| 요소 | 통제 |
|------|------|
| 프롬프트·시스템 지시(System Instruction) | 버전 관리, 변경 승인, 변경 후 평가, 사용자 입력과 분리된 저장 |
| 검색 증강(RAG) 색인 | 색인에 들어갈 문서 승인, 재색인 권한, 문서별 접근 권한 유지 → [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 도구·에이전트 구성 | 연결된 도구와 권한 변경을 승인·기록 → [Excessive Agency](../llm-security/excessive-agency.md) |
| 외부 모델 호출 | 모델 버전·별칭의 변경 감지, 회귀 평가(Regression Evaluation) 세트로 정기 비교 → [AI Third-Party & Supply Chain Governance 3.6 지속 모니터링과 종료](../ai-governance/ai-third-party-supply-chain-governance.md#36-지속-모니터링과-종료) |
| 평가 세트 | 회귀 평가용 세트의 버전 고정과 유출 방지 |
| 미세 조정 데이터 | 미세 조정(Fine-tuning)·어댑터 학습용 데이터의 출처·권리·승인 |
| 가드레일(Guardrail) 설정 | 입력·출력 필터·정책 설정을 코드·승인 대상으로 관리 → [AI Security vs Safety 3.3 LLM 가드레일](../fundamentals/ai-security-vs-safety.md#33-llm-가드레일) |

- 프롬프트·검색 색인·도구 구성은 **모델 가중치 없이도 동작을 바꾸는 배포 아티팩트**다. 가중치와 같은 변경 관리(Change Management)·평가·롤백 대상으로 다룬다. 위 목록은 표준이 정한 아티팩트 분류가 아니라 LLMOps 실무 관점의 관리 대상 예시다.

### 3.9 삭제 요구와 파이프라인

원천 데이터 삭제나 권리 문제가 생겼을 때 파이프라인이 **영향받는 모델을 찾고 대응**할 수 있어야 한다.

| 단계 | 하는 일 |
|------|--------|
| 영향 식별 | 계보로 해당 데이터가 쓰인 데이터셋 버전과 모델을 찾고, 원본·파생 데이터·학습 세트·체크포인트·임베딩·캐시까지 영향 범위를 파악 |
| 처리 선택 | 이후 학습에서 제외, 머신 언러닝(Machine Unlearning), 출력 필터, 모델 교체·폐기 중 선택 → [ML Security in Practice 3.3 머신 언러닝](../ml-security/ml-security-in-practice.md#33-머신-언러닝), [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제) |
| 재학습·검증 | 제외한 데이터셋으로 재학습하고 게이트를 다시 통과 |
| 배포·기록 | 교체 모델을 배포하고, 이전 체크포인트·백업·캐시·색인의 보존·삭제 정책을 확인하고, 요청 근거·처리 결정·예외·검증 결과를 기록 |

- 네 처리는 **같은 수준의 삭제가 아니다.** 학습 제외는 이후 재학습 데이터에서 빼는 조치라 이미 학습된 모델의 영향을 지우지 않는다. 머신 언러닝은 특정 데이터가 모델에 미친 영향을 선택적으로 제거하려는 기법이라 정확성·완전성 검증이 필요하다. **출력 필터는 특정 정보가 나올 가능성을 낮추는 완화책이며 학습 데이터나 모델 내부 영향의 삭제가 아니다.** 모델 교체는 재학습·검증한 새 모델로 바꾸는 것이고 이전 모델·체크포인트·복제본 처리까지 필요하다.
- 어떤 처리가 법적 의무를 충족하는지는 관할과 사안에 따라 다르며, 출력 필터만으로 법률상 삭제 요구를 충족했다고 단정하지 않는다. 이 절은 **파이프라인이 처리를 지원하는 구조**만 다룬다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 데이터셋을 이름·경로로만 참조 | 같은 이름의 내용이 바뀌어도 모름 | 버전·해시 고정과 해시 검증, 변경 알림 |
| 학습 환경과 배포 파이프라인이 같은 서비스 계정·자격 증명을 쓰고 그 계정이 운영 배포 권한을 가짐 | 학습 환경 침해가 운영 모델 배포로 확산될 수 있음 | 계정·자격 증명·권한 분리, 배포 승인 경계 독립 운영 |
| 모델 저장소에 업로드한 사람이 승급도 함 | 독립 승인 통제가 없으면 한 사람이 검증되지 않은 모델을 운영에 올릴 수 있음 | 업로드·승급 권한 분리 |
| 게이트 기준을 통과시키는 사람이 바꿀 수 있음 | 기준 변경 권한이 집중되고 변경 이력·독립 검토가 없으면 게이트가 형식화되거나 우회될 수 있음 | 기준 변경 권한 분리와 기록 |
| 평가 세트가 학습에 섞임 | 평가 데이터 유출로 성능 추정이 낙관적이 되어 문제 모델이 통과할 수 있음 | 평가 데이터 격리, 분할 검증 |
| 노트북·실험 서버가 넓게 노출 | 인증·인가(Authorization)가 미흡하면 원격 코드 실행·데이터 접근·자격 증명 노출 위험이 커짐 | 접근 제한, 강한 인증 |
| 외부 모델·패키지를 실험 환경에서 바로 로드 | 일부 직렬화 형식·로더에서는 역직렬화(Deserialization)·초기화 중 임의 코드 실행이나 악성 동작이 생길 수 있음 | 격리 시험 환경에서 출처·무결성·파일 형식·실행 동작 검증, 안전 형식 |
| 비밀을 코드·노트북·실험 기록에 남김 | 탈취된 자격 증명으로 데이터·저장소 접근 | 비밀 저장소, 스캔, 단기 토큰 |
| 운영 피드백을 승인 없이 재학습에 사용 | 오염된 입력이나 민감 데이터가 포함되면 점진적 오염과 개인정보 재사용이 생길 수 있음 | 재학습 데이터 승인 게이트 |
| 서빙이 모델 별칭만 참조 | 변경 가능한 별칭의 대상이 바뀌면 의도하지 않은 버전이 로드될 수 있음 | 해시·고정 버전 참조 |
| 프롬프트·검색 색인 변경을 평가 없이 반영 | 동작이 바뀌어도 회귀를 못 봄 | 배포 아티팩트로 변경 관리·재평가 |
| 계보 기록이 없음 | 문제 데이터 발견(Data Discovery) 시 영향 모델 파악이 어려워질 수 있음 | 데이터-모델 계보와 승인 시점 구성 기록 |
| 종료된 실험 자원을 정리하지 않음 | 체크포인트·데이터 사본이 방치 | 자원 정리와 보존 기한 |

**어디에 쓰이는가**

- 자체 학습·미세 조정 조직: 학습·평가·승급 통제의 구현.
- 외부 모델 API만 쓰는 조직: LLMOps 요소(프롬프트·색인·도구·모델 변경 감지)가 파이프라인의 중심.
- 감사·점검: 승급·게이트·계보 기록이 감사 증거 → [Human Oversight, Accountability & Audit 3.5 AI 감사](../ai-governance/human-oversight-accountability-audit.md#35-ai-감사).
- 사고 대응: 영향 모델 식별과 롤백의 기반 → [AI Incident Response & Recovery](ai-incident-response-recovery.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 승인 시점 구성 기록 항목 예

| 항목 | 기록할 내용 |
|------|-----------|
| 모델 | 이름, 버전, 가중치 해시·서명, 변환·병합·미세 조정 이력 |
| 데이터 | 학습·평가 데이터셋 버전, 출처·이용 근거 요약 |
| 코드·설정 | 학습 코드 버전, 하이퍼파라미터, 환경(프레임워크·드라이버) |
| 부속 구성 | 토크나이저, 전처리·후처리, 프롬프트 템플릿, 검색 색인 버전 |
| 평가 | 성능·보안·공정성 평가 결과와 조건, 알려진 한계 |
| 승인 | 승인자, 승인 조건, 위험 등급, 재평가 계기 |
| 배포 | 배포 대상 환경, 롤백 대상 버전 |

- 위 항목은 이 지식베이스의 예시이며 표준이 정한 서식이 아니다. 롤백할 때 가중치만이 아니라 부속 구성의 호환성이 필요하므로 함께 기록한다 → [Model Serving & Inference Security 3.8 변경과 롤아웃](model-serving-inference-security.md#38-변경과-롤아웃).

### 5.2 등급별 게이트 설계 예

| 요소 | 낮은 등급 | 중간 등급 | 높은 등급 |
|------|---------|---------|---------|
| 데이터 검사 | 기본 형식·출처 확인 | 출처·분포·개인정보 검사 | 독립 검토를 포함한 검사 |
| 평가 | 기본 성능 | 성능+보안 시험 | 성능+보안+공정성+레드팀(Red Teaming) |
| 승급 승인 | 담당자 | 보안·개인정보 검토 후 승인 | 위원회 승인 |
| 서명·무결성 | 해시 기록 | 서명·검증 | 서명·검증+서빙 로드 때 재검증 |
| 롤백 시험 | 문서화 | 정기 시험 | 승급 전 시험 |
| 재학습 데이터 | 담당자 확인 | 승인 게이트 | 독립 검토 후 승인 |

- 위 표는 **예시이며 조직마다 다르다.**

### 5.3 점검 질문

| 영역 | 질문 |
|------|------|
| 흐름 | 파이프라인의 단계·입력·산출과 되돌리기 어려운 지점의 게이트가 정의되어 있는가? |
| 데이터 | 학습 원천이 승인되고 데이터셋이 버전·해시로 고정되며 변경이 기록되는가? |
| 계보 | 모델과 데이터셋·코드·설정의 계보가 연결되어 영향 모델을 찾을 수 있는가? |
| 피드백 | 운영 피드백·입력이 재학습에 쓰이기 전 승인 게이트가 있는가? |
| 환경 | 학습·실험 환경이 운영과 분리되고 노트북·실험 서버가 보호되는가? |
| 반입 | 외부 모델·패키지가 격리 시험을 거쳐 들어오는가? |
| 게이트 | 통과 기준·우회 방지·기록이 있고 기준을 바꾸는 사람과 통과시키는 사람이 분리되는가? |
| 저장소 | 버전 불변성, 업로드·승급 권한 분리, 서명·접근 로그가 있는가? |
| 배포 | 운영 상태 모델만 배포되고 이미지 서명·구성 코드화·롤백 시험이 있는가? |
| 비밀 | 비밀이 코드·노트북·기록에 없고 단기 자격·최소 권한이 적용되는가? |
| LLMOps | 프롬프트·색인·도구 구성이 배포 아티팩트로 변경 관리·재평가되는가? |
| 삭제 | 삭제·권리 문제에서 영향 모델을 식별하고 처리하는 절차가 있는가? |

### 5.4 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-218*(SSDF) | 안전한 소프트웨어 개발 실천(파이프라인 통제의 일반 틀) |
| *NIST SP 800-218A* | 생성형 AI(Generative AI)·이중 용도 파운데이션 모델(Dual-Use Foundation Model) 개발을 위한 SSDF 커뮤니티 프로파일 |
| OWASP AISVS 1.01 | AI 시스템 보안 요구사항(Security Requirements) 카탈로그. 학습·배포 관련 요구는 원문 확인(장 구성은 원문 대조 후 인용) |
| CISA·NSA 등의 *Deploying AI Systems Securely*, *AI Data Security* | 배포 환경·데이터 보안 모범 사례 지침(법적 의무 아님) |
| *NIST AI 100-2 E2025* | 학습·배포 단계 공격 분류의 용어 |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [Model Serving & Inference Security](model-serving-inference-security.md)
- 다음: [Model & Data Asset Protection](model-data-asset-protection.md)
- 위협: [Data & Model Poisoning](../llm-security/data-model-poisoning.md), [LLM Supply Chain](../llm-security/llm-supply-chain.md), [ML Data Poisoning & Backdoor](../ml-security/ml-data-poisoning-backdoor.md)
- 일반 CI/CD: [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md)
- 거버넌스: [AI Governance & Risk](../ai-governance/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-218*, *NIST SP 800-218A* | 안전한 개발 실천, 생성형 AI 개발 프로파일 |
| *NIST AI 100-2 E2025* | 공격 분류 용어 |
| OWASP AISVS 1.01 | 요구사항 카탈로그 참조 |
| CISA·NSA 등의 공동 지침 | 배포·데이터 보안 모범 사례 참조 |

- 파이프라인 흐름, 단계별 위험·통제 표, 게이트·저장소·배포·비밀·LLMOps 표, 승인 시점 구성 기록과 등급별 게이트 예는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
