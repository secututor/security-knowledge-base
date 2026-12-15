# AI Attack Surface & Threat Model

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, ATT&CK=Adversarial Tactics, Techniques, and Common Knowledge, AISVS=Artificial Intelligence Security Verification Standard, AI=Artificial Intelligence, ML=Machine Learning, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, API=Application Programming Interface

AI(Artificial Intelligence) 시스템에서 **공격자가 어디로 들어와 무엇을 바꾸거나 빼낼 수 있는지(공격 표면), 그리고 누가 어떤 목적과 능력으로 그렇게 할지(위협 모델(Threat Model))** 를 정리하는 문서다.
앞선 문서들은 AI 시스템의 구성 요소를 설명했다. [AI & ML Fundamentals](ai-ml-fundamentals.md)는 데이터와 모델, [Generative AI & LLM Fundamentals](generative-ai-llm-fundamentals.md)는 컨텍스트와 RAG(Retrieval-Augmented Generation), [Agentic AI Systems](agentic-ai-systems.md)는 도구와 메모리, [AI System Architecture & Lifecycle](ai-system-architecture-lifecycle.md)은 수명주기를 다뤘다. 이 문서는 그 구성 요소를 **공격자의 눈으로 다시 보고**, 흩어진 위협을 하나의 지도로 묶는다.
위협 모델링의 일반 방법론은 [Threat Modeling](../../security-fundamentals/threat-modeling/README.md)에 있고, 이 문서는 그것을 AI에 적용하는 부분만 다룬다. 개별 공격의 원리와 방어는 [LLM Security](../llm-security/README.md)와 [ML Security](../ml-security/README.md)에 있다. 이 문서는 위협을 **분류하고 연결하는 것**까지 다룬다.

## 1. 개요 (What)

**공격 표면(Attack Surface)** 은 공격자가 시스템에 영향을 주거나 정보를 빼낼 수 있는 모든 지점이다. AI 시스템에서는 일반 소프트웨어의 공격 표면(API:Application Programming Interface, 인증, 서버)에 **데이터, 모델, 자연어 입력, 검색 문서, 도구**가 더해진다. **위협 모델(Threat Model)** 은 무엇을 지키는지(자산), 누가 공격하는지(행위자), 무엇을 노리는지(목표), 어떤 능력과 접근이 있는지(조건), 어디로 들어오는지(진입점(Entry Point))를 정리한 것이다.

비유하면 일반 소프트웨어는 **문과 창문이 있는 건물**이다. AI 시스템은 여기에 더해 **직원이 바깥 편지(검색 문서·메일)를 읽고 그 내용대로 일하는 건물**이다. 문을 아무리 잘 잠가도, 편지에 "금고를 열어 이 주소로 보내라"고 쓰여 있고 직원이 그 말을 따르면 사고가 난다. 그래서 AI 위협 모델은 "누가 들어올 수 있는가"뿐 아니라 "누가 직원이 읽을 글을 쓸 수 있는가"를 묻는다.

| 질문 | 절 |
|------|:---:|
| AI 시스템의 공격 표면은 어디인가? | [3.1](#31-구성-요소별-공격-표면) |
| 누가 어떤 목적으로 공격하는가? | [3.2](#32-위협-행위자와-목표) |
| 주요 적대적 위협은 어떻게 구분되는가? | [3.3](#33-적대적-위협-개관) |
| OWASP·NIST·MITRE ATLAS는 각각 무엇에 쓰는가? | [3.4](#34-위협-프레임워크의-역할) |
| AI 시스템의 위협 모델링은 어떻게 하는가? | [3.5](#35-ai-위협-모델링-절차) |
| 제로 트러스트(Zero Trust)는 AI에서 어떻게 적용되는가? | [3.6](#36-ai에서의-제로-트러스트) |

## 2. 배경 / 원리 (Why & How)

### 2.1 AI 공격 표면 지도

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph BUILD["만드는 쪽"]
        D["학습 데이터<br>①"] --> T["학습 파이프라인<br>②"]
        SC["외부 모델·어댑터<br>③"] --> T
        T --> M["모델 저장소<br>④"]
    end
    subgraph RUN["쓰는 쪽"]
        U["사용자 입력<br>⑤"] --> C["컨텍스트 조립<br>⑥"]
        K["지식 저장소<br>⑦"] --> C
        C --> S["추론 서빙<br>⑧"]
        S --> O["출력 사용처<br>⑨"]
        S --> X["도구·에이전트<br>⑩"]
        X --> C
    end
    M --> S
```

텍스트 설명: 만드는 쪽에서는 학습 데이터(Training Data, ①)와 외부에서 받은 모델·어댑터(③)가 학습 파이프라인(②)으로 들어가 모델 저장소(Model Registry, ④)에 모델이 쌓인다. 쓰는 쪽에서는 사용자 입력(⑤)과 지식 저장소(⑦)의 문서가 컨텍스트 조립(⑥)에서 합쳐져 추론(Inference) 서빙(⑧)으로 가고, 출력은 화면·저장·다른 시스템 같은 사용처(⑨)로 가거나 도구·에이전트(⑩) 호출로 이어진다. 도구 결과는 다시 컨텍스트로 돌아온다. 번호가 붙은 칸이 모두 진입점이거나 공격 대상이다. 이 그림은 설명용 모델이며, 외부 모델 API를 쓰는 조직은 만드는 쪽의 상당 부분을 사업자가 맡는다. 이 그림 밑에는 인프라(가속기·스토리지·네트워크)와 사람(운영자·레이블 작업자(Labeler, Annotator))이라는 공격 표면이 더 있다.

### 2.2 AI에서 새로 생기는 공격 표면

| 일반 소프트웨어 | AI 시스템에서 더해지는 것 |
|---------------|------------------------|
| 코드가 동작을 정함 | 데이터와 가중치(Weight)가 동작을 정함 → 데이터·모델이 "코드처럼" 공격 대상 |
| 입력은 정해진 형식 | 자연어·이미지 같은 자유 형식 입력이 지시를 담을 수 있음 |
| 외부 데이터는 처리 대상 | 검색 문서·도구 결과·메일이 모델 동작에 영향을 주는 입력이 됨 |
| 결과는 결정적 | 확률적 출력이라 공격이 가끔만 성공해도 반복으로 성공 가능 |
| 공급망(Supply Chain)은 패키지 | 데이터셋·사전 학습 모델·어댑터·직렬화 파일이 공급망에 더해짐 |
| 기능은 정해진 범위 | 에이전트는 모델의 판단으로 도구를 골라 실행 |

## 3. 상세 (Details)

### 3.1 구성 요소별 공격 표면

아래 표는 [2.1](#21-ai-공격-표면-지도) 그림의 번호와 대응한다. 공격이 성립하려면 "필요한 접근" 열의 조건이 갖춰져야 한다.

| 구성 요소 | 진입점·공격 대상 | 필요한 접근(예) | 주요 위협 |
|-----------|----------------|---------------|----------|
| ① 학습 데이터 | 수집 원천, 레이블 작업, 공개 데이터셋 | 수집 대상 웹 페이지 편집, 레이블 작업 참여, 저장소 쓰기 권한 | 데이터 포이즈닝(Data Poisoning), 백도어(Backdoor) 삽입 |
| ② 학습 파이프라인 | 학습 코드·설정·환경 | 저장소·파이프라인 권한, 의존성 공급망 | 학습 과정 변조, 자격 증명(Credential) 탈취 |
| ③ 외부 모델·어댑터 | 모델 허브, 직렬화 파일 | 공개 저장소에 게시, 이름 위장(Name Squatting) | 숨은 동작이 있는 모델, 로드 시 코드 실행 |
| ④ 모델 저장소 | 모델 파일·버전·승격 | 저장소 쓰기·승격 권한 | 모델 바꿔치기(Model Substitution), 가중치 유출 |
| ⑤ 사용자 입력 | 프롬프트, 업로드 파일, 이미지·음성 | 서비스 사용 권한(일반 사용자도 해당) | 직접 프롬프트 인젝션(Prompt Injection), 정책 우회(Jailbreak), 회피, 자원 소모(Resource Exhaustion) |
| ⑥ 컨텍스트 조립 | 시스템 지시(System Prompt), 이력, 역할 표시 | 애플리케이션 코드·설정 접근 또는 입력을 통한 간접 영향 | 지시 유출(System Prompt Leakage), 역할 혼동 |
| ⑦ 지식 저장소 | 검색 문서, 벡터 데이터베이스(Vector Database) | 문서 등록 권한, 수집 대상 콘텐츠 작성 | 간접 프롬프트 인젝션(Indirect Prompt Injection), 지식 오염(Knowledge Poisoning), 권한 밖 문서 노출 |
| ⑧ 추론 서빙 | 추론 API, 출력 확률값 | 질의 권한(Query Access) | 모델 추출(Model Extraction), 멤버십 추론(Membership Inference), 모델 반전(Model Inversion), 서비스 거부(DoS:Denial of Service) |
| ⑨ 출력 사용처 | 화면 표시, 데이터베이스, 명령 실행, 사람의 판단 | 출력에 영향을 줄 수 있는 모든 입력 경로 | 출력을 통한 인젝션, 오정보(Misinformation) 전파 |
| ⑩ 도구·에이전트 | 도구 정의, 도구 결과, 메모리, 다른 에이전트 | 도구 서버 게시, 도구가 읽는 콘텐츠 작성 | 도구 오용(Tool Misuse), 데이터 유출, 메모리 오염(Memory Poisoning), 권한 혼동(Confused Deputy) |
| 인프라 | 가속기, 스토리지, 네트워크, 관리 평면(Management Plane) | 공유 자원 사용, 관리 권한 | 메모리 잔류 데이터, 격리 실패, 관리 계정 탈취(Account Takeover) |
| 사람 | 운영자, 개발자, 레이블 작업자, 사용자 | 사회공학(Social Engineering), 내부 권한 | 승인 악용, 과신, 내부자 위협(Insider Threat) |

- **외부 사용자 입력**(⑤)과 **외부 콘텐츠를 모델이 읽는 경로**(⑦ 검색 문서, ⑩ 도구 결과)는 주요 공격 표면이다. 인증된 사용자만 서비스를 쓸 수 있어도, 모델이 읽는 웹 페이지·메일·문서는 외부인이 쓸 수 있다. 다만 AI 시스템의 공격 표면은 모델·데이터 공급망, 학습·배포 파이프라인, API, 도구 연결, 메모리, 인프라까지 포함하므로 어느 것이 가장 큰지는 시스템 구조와 노출 조건에 따라 다르다.
- 외부 모델 API를 쓰면 ①~④의 상당 부분이 사업자 쪽에 있다. 그래도 입력이 외부로 나가는 경로와 사업자의 모델 변경은 조직이 다뤄야 할 공격 표면이다.

### 3.2 위협 행위자와 목표

| 행위자 | 설명 | 흔한 진입점 |
|--------|------|-----------|
| 외부 사용자 | 서비스를 정상적으로 쓸 수 있는 사람 | 사용자 입력, 추론 API |
| 콘텐츠 작성자 | 모델이 읽을 웹 페이지·메일·문서를 쓸 수 있는 사람(서비스 사용자가 아니어도 됨) | 지식 저장소, 도구 결과 |
| 공급망 참여자 | 데이터셋·모델·어댑터·도구 서버를 게시하는 사람 | 외부 모델, 공개 데이터셋, 도구 정의 |
| 내부자 | 데이터·파이프라인·저장소·운영 권한을 가진 사람(악의 또는 침해된 계정) | 학습 데이터, 모델 저장소, 설정 |
| 경쟁자·정보 수집자 | 모델 자체나 학습 데이터를 얻으려는 행위자 | 추론 API(추출·반전) |
| 사람이 아닌 행위자 | 자동화된 봇, 다른 AI 에이전트, 침해된 서비스 계정(Service Account) | 추론 API, 에이전트 간 통신 |

- 이 행위자 구분은 이 지식베이스의 실무 분류이며 NIST의 공식 행위자 분류가 아니다. 침해된 서비스 계정처럼 공격 의도를 가진 주체라기보다 공격자가 악용한 신원(Identity)·실행 주체인 경우가 있어, 위협 모델에는 의도를 가진 행위자와 그가 이용한 수단을 나눠 적는다.

공격 목표는 보안 속성으로 정리할 수 있다. *NIST AI 100-2 E2025*는 예측형 AI(PredAI)의 공격 목표를 가용성(Availability) 저해, 무결성(Integrity) 침해, 프라이버시 침해(Privacy Compromise)로 나누고, 생성형 AI(GenAI)에는 오용 유도(Misuse Enablement, 시스템 소유자가 둔 기술적 제한을 우회해 해로운 사용을 가능하게 함)를 더한다. 아래 표는 이 AI 유형별 구분을 바탕으로 한 정리다. 표의 목표는 공격이 노리는 결과이고, 회피·자원 소모 같은 공격 유형·기법과는 층위가 다르다.

| 목표 | 뜻 | 예 |
|------|----|----|
| 가용성 저해(Availability Breakdown) | 서비스를 못 쓰게 하거나 성능을 떨어뜨림 | 자원 소모 요청, 전체 성능을 떨어뜨리는 포이즈닝 |
| 무결성 침해(Integrity Violation) | 모델이 공격자가 원하는 대로 틀리게 동작하게 함 | 회피, 표적 포이즈닝(Targeted Poisoning), 백도어, 프롬프트 인젝션으로 동작 변경 |
| 프라이버시 침해 | 학습 데이터·모델·사용자 정보를 알아냄 | 멤버십 추론, 모델 반전, 학습 데이터 추출(Training Data Extraction), 모델 추출, 시스템 지시 유출 |
| 오용 유도 | 모델이 막도록 설계된 해로운 출력·행동을 하게 함 | 정책 우회로 금지된 내용 생성, 에이전트로 악성 작업 수행 |

- 하나의 공격이 여러 목표에 걸친다. 간접 프롬프트 인젝션은 동작을 바꾸고(무결성), 그 결과로 데이터를 빼낼 수 있다(기밀성(Confidentiality)·프라이버시).

### 3.3 적대적 위협 개관

아래는 대표적인 적대적 위협을 **무엇을 노리고, 언제, 어떤 접근으로 성립하는가**로 정리한 것이다. 원리와 방어의 상세는 각 하위 영역 문서에 있다.

| 위협 | 무엇인가 | 주로 노리는 속성 | 시점 | 필요한 접근 | 상세 |
|------|---------|---------------|------|-----------|------|
| 직접 프롬프트 인젝션 | 사용자가 입력에 지시를 넣어 모델 동작을 개발자의 의도와 다르게 바꿈 | 무결성, 기밀성 | 추론 | 서비스 사용 | [Prompt Injection](../llm-security/prompt-injection.md) |
| 간접 프롬프트 인젝션 | 모델이 읽는 외부 콘텐츠(문서·웹·메일·도구 결과·이미지·음성·메모리)에 지시를 숨겨 동작이나 도구 사용을 바꿈 | 무결성, 기밀성 | 추론 | 모델이 읽을 콘텐츠 작성 | [Prompt Injection](../llm-security/prompt-injection.md) |
| 정책 우회(Jailbreak) | 모델의 안전 학습·정책을 우회해 금지된 출력을 끌어냄 | 오용(안전) | 추론 | 서비스 사용 | [Prompt Injection](../llm-security/prompt-injection.md) |
| 회피(Evasion) | 분류·탐지 모델이 틀리게 판단하도록 입력을 조작 | 무결성 | 추론 | 모델에 입력 전달 | [ML Security](../ml-security/README.md) |
| 데이터 유출(Exfiltration) | 출력·도구 호출(Tool Calling)을 통해 민감 정보를 밖으로 내보냄 | 기밀성 | 추론 | 입력 또는 콘텐츠 작성 + 반출 경로 | [Prompt Injection](../llm-security/prompt-injection.md), [Improper Output Handling](../llm-security/improper-output-handling.md) |
| 모델 반전 | 모델 출력이나 내부 정보로 학습 데이터의 특징이나 대표적인 샘플을 추론·재구성(학습 원문 그대로 복원한다는 뜻은 아님) | 프라이버시 | 추론 | 질의 접근(출력 정보의 양에 따라 달라짐) | [ML Security](../ml-security/README.md) |
| 멤버십 추론 | 특정 기록이 학습에 쓰였는지 알아냄 | 프라이버시 | 추론 | 질의 접근 | [ML Security](../ml-security/README.md) |
| 모델 추출 | 질의 응답이나 다른 관측 정보(부채널(Side Channel) 등)로 모델의 기능적 동작을 복제하거나, 경우에 따라 구조·파라미터를 복원 | 기밀성(지식재산) | 추론 | 대량 질의 접근(공개 API의 블랙박스(Black-box) 질의만으로 기능적 복제가 가능한 경우가 있음) | [ML Security](../ml-security/README.md) |
| 데이터 포이즈닝 | 학습·미세 조정(Fine-tuning)·재학습 데이터를 오염시켜 모델 동작을 바꿈 | 무결성, 가용성 | 학습·운영(재학습) | 데이터 원천·레이블·저장소 접근 | [ML Security](../ml-security/README.md) |
| 백도어 | 특정 신호가 있을 때만 공격자가 원하는 동작을 하게 심음 | 무결성 | 학습·공급망 | 학습 데이터 포이즈닝, 외부 모델·데이터셋, 연합 학습(Federated Learning)의 악성 업데이트 등 | [ML Security](../ml-security/README.md) |
| 지식 저장소 오염(Knowledge Base Poisoning) | RAG 지식 저장소·에이전트 메모리의 문서를 넣거나 바꿔 검색 결과와 답을 조작(학습 데이터 포이즈닝과 달리 모델 가중치는 그대로) | 무결성 | 운영 | 문서 등록 권한, 수집 대상 콘텐츠 작성 | [LLM Security](../llm-security/README.md) |
| 모델 공급망 공격 | 변조된 모델·어댑터·직렬화 파일 배포 | 무결성, 기밀성 | 개발·배포 | 공개 저장소 게시 | [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 자원 소모 | 긴 입력·출력, 반복 호출, 계산을 키우는 입력, 에이전트의 반복 작업 유도로 지연·중단·비용 증가 | 가용성, 경제적 손실(비용 증가가 늘 가용성 저하로 이어지지는 않으므로 구분) | 추론 | 서비스 사용 | [LLM Security](../llm-security/README.md) |

- **프롬프트 인젝션과 정책 우회는 초점이 다르다.** 프롬프트 인젝션은 신뢰할 수 없는 입력이나 콘텐츠가 모델 동작을 개발자의 의도와 다르게 바꾸는 공격이고, 정책 우회는 모델의 안전 제한이나 거부 정책을 피하려는 공격이다. 둘은 서로 배타적이지 않고 겹칠 수 있다. 프롬프트 인젝션에는 입력 출처·신뢰 경계(Trust Boundary)·도구 권한 통제가, 정책 우회에는 모델 안전성 평가와 출력 제한이 특히 중요하다. 정책 우회 대응도 모델 안의 안전 학습만으로 끝나지 않으므로 실행 권한 통제와 함께 쓴다.
- **모델 반전·멤버십 추론·학습 데이터 추출은 모두 학습 데이터 프라이버시를 노리지만** 알아내는 것이 다르다. 멤버십 추론은 특정 기록이 "학습에 있었는가", 모델 반전은 학습 데이터의 특징이나 대표적인 샘플, 학습 데이터 추출은 모델이 기억한 데이터를 "원래 형태 그대로" 노린다. 개별 기록의 민감 속성을 알아내는 속성 추론(Attribute Inference)과 데이터셋 전체의 성질을 알아내는 성질 추론(Property Inference)은 모델 반전과 별개로 다룬다.
- 이 표는 이 지식베이스의 정리이며 표준의 분류가 아니다. 같은 위협도 자료마다 이름과 범위가 다르다. 지식 저장소 오염은 학습 데이터 포이즈닝과 기술적으로 다르며(가중치를 바꾸지 않음), 간접 프롬프트 인젝션의 수단이 되기도 한다. *NIST AI 100-2 E2025*는 생성형 AI가 실행 중 가져오는 외부 문서·웹 페이지에 대한 공격자의 통제를 자원 통제(Resource Control)로 다룬다.

### 3.4 위협 프레임워크의 역할

AI 위협을 다루는 자료는 목적이 서로 다르다. 한 자료가 다른 자료를 대신하지 않는다.

| 자료 | 성격 | 이 지식베이스에서 쓰는 곳 |
|------|------|------------------------|
| OWASP LLM Top 10 2026 | LLM 애플리케이션의 대표 위험을 순위로 정리한 인식 문서(Awareness Document) | 위험 우선순위 소통, 위협 목록의 출발점 |
| OWASP AISVS 1.01 | AI 시스템 보안 검증 요구사항(Verification Requirements) | 점검 항목과 통과 기준 → [AI Security Assessment](../ai-security-assessment/README.md) |
| *NIST AI 100-2 E2025* | 적대적 머신러닝(Adversarial Machine Learning) 공격·완화의 분류와 용어(A Taxonomy and Terminology of Attacks and Mitigations) | 위협 분류 축(목표·시점·지식·능력)과 공통 용어 |
| *NIST AI RMF 1.0*, *NIST AI 600-1* | AI 위험 관리(Risk Management) 틀과 생성형 AI 프로파일(Generative Artificial Intelligence Profile) | 조직의 위험 관리 체계 → [AI Governance & Risk](../ai-governance/README.md) |
| MITRE ATLAS | AI 시스템을 노린 공격 전술·기법(Tactics·Techniques)·사례 지식베이스(MITRE ATT&CK과 비슷한 구조) | 공격 단계 기술, 레드팀(Red Teaming) 시나리오, 탐지 설계 |

| 질문 | 먼저 볼 자료 |
|------|------------|
| 우리 LLM 서비스의 대표 위험은 무엇인가? | OWASP LLM Top 10 2026 |
| 이 공격을 어떤 용어와 분류로 부를까? | *NIST AI 100-2 E2025* |
| 공격자는 어떤 단계와 기법으로 진행하는가? | MITRE ATLAS |
| 무엇을 어떤 기준으로 점검하는가? | OWASP AISVS 1.01 |
| 조직의 위험 관리는 어떻게 하는가? | *NIST AI RMF 1.0* |

- OWASP Top 10은 **완전한 목록이 아니다.** 대표 위험의 인식 문서이므로 위협 모델링의 대체물로 쓰지 않는다. AISVS의 검증 요구사항도 일반 애플리케이션 보안 통제(Security Control)를 모두 대신하지 않는다.
- MITRE ATLAS의 전술·기법과 식별자는 판에 따라 바뀔 수 있다. 식별자를 쓸 때는 기준판을 함께 기록한다.
- 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다.

### 3.5 AI 위협 모델링 절차

일반 위협 모델링 절차(→ [Threat Modeling Fundamentals](../../security-fundamentals/threat-modeling/threat-modeling-fundamentals.md))를 AI 시스템에 적용할 때 달라지는 점을 단계별로 정리한다. 아래 단계는 이 지식베이스의 설명 모델이다.

| 단계 | 하는 일 | AI에서 더 볼 것 |
|------|--------|---------------|
| 1. 범위와 구성 | 데이터 흐름도(DFD:Data Flow Diagram)와 신뢰 경계 작성 | 컨텍스트에 들어가는 모든 출처, 도구, 메모리, 모델 공급망, 외부 모델 API |
| 2. 자산 | 보호 대상 정리 | 학습·평가 데이터, 가중치, 시스템 지시, 지식 저장소, 임베딩, 도구 자격 증명, 대화 기록 |
| 3. 진입점 | 공격자가 영향을 줄 수 있는 지점 | 사용자 입력 외에 "모델이 읽는 콘텐츠를 누가 쓸 수 있는가" |
| 4. 위협 도출 | 요소별 위협 나열 | 일반 분류(STRIDE:Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege 등)에 AI 위협([3.3](#33-적대적-위협-개관))을 더함 → [5.2](#52-stride의-ai-적용) |
| 5. 성립 조건 | 위협마다 필요한 접근·능력 | 질의 권한만으로 되는가, 데이터 접근이 필요한가, 출력이 어디로 가는가 |
| 6. 통제 | 위협별 통제 선택 | 모델 밖에서 강제되는 통제를 우선(권한·검증·격리), 모델 안 통제(지시·안전 학습)는 보조 |
| 7. 검증 | 통제가 실제로 작동하는지 확인 | 반복 시험(비결정성(Non-determinism)), 레드팀 → [AI Security Assessment](../ai-security-assessment/README.md) |

- 에이전트가 여러 개 협력하는 시스템을 위해 에이전트 계층별로 위협을 보는 위협 모델링 틀(예: MAESTRO — 파운데이션 모델(Foundation Model)·데이터 운영·에이전트 프레임워크·배포 인프라·평가와 관찰·보안과 컴플라이언스·에이전트 생태계(Data Operations·Agent Frameworks·Deployment and Infrastructure·Evaluation and Observability·Security and Compliance·Agent Ecosystem)의 7계층)도 제안되어 있다. 공식 표준이 아니라 에이전틱 AI 위협 모델링을 위한 제안 프레임워크다. 방법론 비교는 [Threat Modeling Methodologies](../../security-fundamentals/threat-modeling/threat-modeling-methodologies.md)에 있다.
- 위협 모델은 한 번 만들고 끝나지 않는다. 모델·도구·데이터 원천·외부 모델 버전이 바뀌면 다시 본다.

### 3.6 AI에서의 제로 트러스트

제로 트러스트(Zero Trust)는 **네트워크 위치나 한 번의 인증으로 신뢰를 주지 않고, 요청마다 신원·맥락·정책으로 판단하며, 침해를 전제로 피해를 줄이는** 원칙이다(→ [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md)). AI 시스템에서는 사람과 서비스뿐 아니라 **모델의 출력과 판단**도 신뢰를 주지 않는 대상이 된다. 아래 표는 *NIST SP 800-207*의 자원 중심 접근 통제(Access Control)와 지속적인 접근 판단 원칙을 AI 시스템에 적용한 설계 권고이며, *NIST SP 800-207*이 AI 전용 통제를 직접 규정한 것은 아니다.

| 원칙 | AI에서의 적용 |
|------|-------------|
| 명시적으로 확인 | 모델 엔드포인트·벡터 데이터베이스·도구 서버·에이전트 사이 호출을 모두 인증·인가(Authorization) |
| 최소 권한(Least Privilege) | 에이전트·도구마다 작업에 필요한 권한만, 짧은 수명의 자격 증명 |
| 침해 전제(Assume Breach) | AI 위협 모델링을 반영해 프롬프트 인젝션이 성공했다고 가정하고 그때의 피해 범위를 설계(도구 권한, 반출 경로 제한). 침해 전제는 제로 트러스트의 일반 관점이고, 인젝션 성공 가정은 그 AI 적용임 |
| 모델 출력 불신 | 모델이 낸 도구 호출·인자·코드·판단을 실행 전에 모델 밖에서 검증 |
| 요청마다 판단 | 세션 전체가 아니라 도구 호출·데이터 접근마다 사용자 권한과 맥락으로 판단 |
| 분리와 감시 | 학습·운영·실행 환경 분리, 모델 입력·출력·도구 호출 기록과 이상 탐지 |

- 제로 트러스트는 특정 제품이 아니라 설계 원칙이다. AI 구성 요소에 같은 원칙을 적용하는 것이지 새로운 원칙이 생기는 것은 아니다.

## 4. 보안 관점 (Security Relevance)

AI 위협 모델의 핵심은 **"모델이 잘못 판단해도 피해가 이 범위를 넘지 않는가"** 를 확인하는 것이다. 모델 안의 통제(시스템 지시, 안전 학습)는 우회될 수 있으므로, 모델 밖에서 강제되는 통제(권한, 검증, 격리, 기록)가 경계를 만든다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 사용자 입력만 진입점으로 봄 | 검색 문서·메일·도구 결과를 통한 간접 공격을 놓침 | 모델이 읽는 모든 콘텐츠의 작성자를 진입점으로 식별 |
| OWASP Top 10을 위협 모델 대신 사용 | 목록 밖 위협, 조직 고유 구성의 위협을 놓침 | Top 10은 출발점, 구성 요소별 위협 모델링을 별도로 수행 |
| 프롬프트 인젝션과 정책 우회를 같은 통제로 대응 | 안전 필터만 두고 권한 경계를 설계하지 않음 | 인젝션은 입력 출처 표시·권한·검증·격리로, 정책 우회는 안전성 평가·출력 제한에 실행 권한 통제를 더해 대응 |
| 모델을 신뢰 경계 안쪽에 둠 | 모델 출력이 검증 없이 실행·저장됨 | 모델을 신뢰할 수 없는 구성 요소로 보고 출력 검증 |
| 공격 성립 조건을 쓰지 않음 | 위험을 과대·과소평가, 우선순위 오류 | 위협마다 필요한 접근·능력·반출 경로를 기록 |
| 학습 단계 위협을 외부 모델 사용 시 무시 | 외부 모델의 변경·공급망 위험을 놓침 | 외부 모델·어댑터·데이터셋의 출처와 변경을 위협 모델에 포함 |
| 위협 모델을 한 번 만들고 갱신하지 않음 | 새 도구·데이터 원천·모델 버전의 위협을 놓침 | 구성 변경 시 재검토 |
| 사람(운영자·레이블 작업자)을 빼고 모델링 | 승인 악용, 내부자 오염을 놓침 | 사람과 운영 절차를 구성 요소에 포함 |

## 5. 심화 (Advanced)

### 5.1 공격자 지식과 능력

*NIST AI 100-2 E2025*는 공격을 공격자의 지식과 능력(Attacker Knowledge and Capabilities)으로도 분류한다. 지식은 화이트박스(White-box)·블랙박스·그레이박스(Gray-box)로 나누고, 능력은 AI 유형에 따라 다르게 제시한다. 위협 모델의 "필요한 접근" 열을 채울 때 쓴다.

| 축 | 구분 | 뜻 |
|----|------|----|
| 지식 | 화이트박스(White-box) | 모델 구조·가중치·학습 데이터 등을 앎 |
| 지식 | 블랙박스(Black-box) | 질의와 출력만 볼 수 있음 |
| 지식 | 그레이박스(Gray-box) | 일부(구조, 학습 데이터의 일부 등)를 앎 |
| 능력(예측형 AI) | 학습 데이터·시험 데이터·레이블 통제, 모델 통제(Model Control), 소스 코드 통제(Source Code Control), 질의 접근 | 학습·시험 데이터나 레이블을 넣거나 바꿈, 모델 파라미터·학습 과정·코드에 손댐, 입력을 보내고 출력을 받음 |
| 능력(생성형 AI) | 학습 데이터 통제(Training Data Control), 모델 통제, 질의 접근, 자원 통제 | 자원 통제는 모델이 실행 중 가져오는 외부 문서·웹 페이지 같은 자원에 공격자가 내용을 넣을 수 있는 것(간접 프롬프트 인젝션의 조건) |

- 같은 공격도 공격자의 지식·능력에 따라 난이도와 효과가 다르다. 블랙박스 질의 접근만으로 가능한 공격(모델 추출, 멤버십 추론의 일부)은 공개 서비스에서 특히 중요하다.
- 분류의 세부 항목과 이름은 기준판의 원문을 따른다.

### 5.2 STRIDE의 AI 적용

| STRIDE 범주 | AI 구성 요소에서의 예 |
|-------------|--------------------|
| 위장(Spoofing) | 다른 에이전트·도구 서버를 사칭, 신뢰된 문서 출처로 위장한 문서 |
| 변조(Tampering) | 학습 데이터 포이즈닝, 모델 파일 바꿔치기, 지식 저장소 문서 변조, 메모리 오염 |
| 부인(Repudiation) | 도구 호출·승인 기록이 없어 누가 무엇을 시켰는지 추적 불가 |
| 정보 노출(Information Disclosure) | 시스템 지시 유출, 학습 데이터 추출, 권한 밖 검색 문서 노출, 도구를 통한 반출 |
| 서비스 거부(Denial of Service) | 자원 소모 요청, 성능을 떨어뜨리는 포이즈닝 |
| 권한 상승(Elevation of Privilege) | 프롬프트 인젝션으로 에이전트의 넓은 권한을 사용, Confused Deputy |

- STRIDE는 구체적인 위협을 찾기 위한 질문 틀이며 모든 AI 위험을 빠짐없이 분류하는 완전한 분류 체계가 아니다. 한 위협이 여러 범주에 걸치기도 하고, 정책 우회처럼 시스템 구성과 결과에 따라 오용·정보 노출·권한 상승 등 여러 범주에 걸치거나 한 칸에 맞지 않는 위협도 있다. 방법론은 [STRIDE](../../security-fundamentals/threat-modeling/stride.md)에 있다.

### 5.3 위협 모델 기록 양식

| 항목 | 예 |
|------|----|
| 위협 | 지식 저장소 문서를 통한 간접 프롬프트 인젝션 |
| 대상 구성 요소 | ⑦ 지식 저장소 → ⑥ 컨텍스트 조립 → ⑩ 도구 |
| 행위자 | 공유 문서 공간에 문서를 올릴 수 있는 사용자 |
| 목표 | 무결성(동작 변경), 기밀성(데이터 반출) |
| 성립 조건 | 문서 등록 권한, 에이전트가 그 문서를 검색, 외부 전송 도구 사용 가능, 수신처 제한 없음 |
| 기존 통제 | 문서 등록 권한 관리, 외부 전송 전 승인 |
| 남은 위험 | 승인자가 내용을 보지 않고 승인할 가능성 |
| 추가 통제 | 수신처 허용 목록(Allowlist), 승인 화면에 전송 내용 표시, 도구 호출 기록 감시 |
| 검증 방법 | 악성 지시를 넣은 시험 문서로 반복 시험 |

### 5.4 점검 질문

| 영역 | 질문 |
|------|------|
| 구성 | 컨텍스트에 들어가는 모든 출처와 도구·메모리·외부 모델이 데이터 흐름도에 있는가? |
| 진입점 | 모델이 읽는 콘텐츠를 누가 쓸 수 있는지 식별했는가? |
| 자산 | 가중치·시스템 지시·지식 저장소·임베딩·도구 자격 증명이 자산 목록(Asset Inventory)에 있는가? |
| 위협 | 직접·간접 프롬프트 인젝션, 정책 우회, 데이터 유출, 포이즈닝, 추출·추론 공격, 공급망, 자원 소모를 검토했는가? |
| 조건 | 위협마다 성립 조건(접근·능력·반출 경로)이 기록되어 있는가? |
| 통제 | 핵심 통제가 모델 밖에서 강제되는가? |
| 프레임워크 | 위협을 OWASP·NIST·MITRE ATLAS의 용어와 대응해 기록했는가(기준판 명시)? |
| 제로 트러스트 | 구성 요소 사이 호출이 모두 인증·인가되고, 모델 출력이 실행 전 검증되는가? |
| 갱신 | 구성 변경 시 위협 모델을 다시 보는 절차가 있는가? |

### 5.5 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI 100-2 E2025* | 적대적 머신러닝 공격의 목표·시점·지식·능력 분류와 완화, 공통 용어 |
| OWASP LLM Top 10 2026 | LLM 애플리케이션 보안 위험의 분류·인식 문서. 모든 위험의 완전한 목록은 아님 |
| OWASP AISVS 1.01 | AI 시스템 보안 검증 요구사항 |
| MITRE ATLAS | AI 시스템에 대한 공격 전술·기법·사례 지식베이스. 완전한 목록이 아님 |
| *NIST AI RMF 1.0*, *NIST AI 600-1* | AI 위험 관리와 생성형 AI 프로파일 |
| *NIST SP 800-207* | 제로 트러스트 아키텍처 |

- 공격 이름과 분류는 자료마다 다르다. 이 문서는 *NIST AI 100-2 E2025*의 용어를 기본으로 하고, 업계에서 통용되는 이름(Jailbreak 등)을 함께 쓴다.

## 관련 문서

- 상위: [AI Security Fundamentals](README.md)
- 이전: [AI Reliability & Evaluation](ai-reliability-evaluation.md)
- 다음: [AI Security vs Safety](ai-security-vs-safety.md)
- 구성 요소: [Generative AI & LLM Fundamentals](generative-ai-llm-fundamentals.md), [Agentic AI Systems](agentic-ai-systems.md), [AI System Architecture & Lifecycle](ai-system-architecture-lifecycle.md)
- 위협 상세: [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md), [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- 점검: [AI Security Assessment](../ai-security-assessment/README.md)
- 일반 보안 개념: [Threat Modeling](../../security-fundamentals/threat-modeling/README.md), [STRIDE](../../security-fundamentals/threat-modeling/stride.md), [Zero Trust](../../security-fundamentals/security-architecture/zero-trust.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI 100-2 E2025* | 공격자 목표·지식·능력 분류, 공격 용어 |
| OWASP LLM Top 10 2026, OWASP AISVS 1.01, MITRE ATLAS | 자료별 역할 구분 |
| *NIST AI RMF 1.0*, *NIST AI 600-1*, *NIST SP 800-207* | 위험 관리 틀, 생성형 AI 위험, 제로 트러스트 원칙 |
| 적대적 머신러닝·LLM 보안에 관한 공개 연구와 일반 기술 자료 | 위협별 개념 수준 설명 |

- 공격 표면 지도, 구성 요소별 공격 표면 표, 행위자 표, 적대적 위협 개관 표, 위협 모델링 절차, AI 제로 트러스트 적용 표, STRIDE 적용 예와 기록 양식은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다.
