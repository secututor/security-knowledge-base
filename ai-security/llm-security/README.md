# LLM Security (LLM 애플리케이션 보안)

> 약어: OWASP=Open Worldwide Application Security Project, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard, ASVS=Application Security Verification Standard

LLM(Large Language Model)을 쓰는 애플리케이션에서 **공격이 어디로 들어오고, 모델을 거쳐 어디로 퍼지며, 어떻게 막는지**를 다루는 하위 영역이다.
LLM 애플리케이션의 위험 대부분은 "신뢰할 수 없는 글이 지시처럼 동작하거나", "모델이 본 것과 만든 것이 검증 없이 밖으로 나가거나", "모델에 필요 이상의 권한과 자원을 주는" 데서 생긴다. 개별 위험을 외우기보다 요청과 컨텍스트가 지나는 경로와 신뢰 경계(Trust Boundary)로 묶어 이해하고, OWASP Top 10 for LLM Applications 2026은 그 지도 위에 겹쳐 읽는다.

> **구분 주의**: 이 영역은 **LLM 애플리케이션 위험의 원리와 방어 구조**를 다룬다. 토큰·컨텍스트·RAG(Retrieval-Augmented Generation)·에이전트의 동작 원리는 [AI Security Fundamentals](../fundamentals/README.md), 위협 분류의 전체 지도는 [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)에 있다.
> 모델 자체를 노리는 적대적 머신러닝(Adversarial Machine Learning) 공격(회피·추출·추론(Inference))의 일반 원리는 [ML Security](../ml-security/README.md), 서빙·플랫폼·공급망(Supply Chain) 인프라의 통제는 [AI Infrastructure Security](../ai-infrastructure-security/README.md), 레드팀(Red Teaming)과 점검 절차는 [AI Security Assessment](../ai-security-assessment/README.md)에 있다. LLM 출력이 웹 취약점(Vulnerability)으로 이어지는 부분은 [Web & Application Security](../../security-fundamentals/web-app-security/README.md)와 연결된다.

---

## 1. LLM 보안 지도

### 1.1 요청과 컨텍스트가 지나는 경로

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자 입력"] --> C["컨텍스트 조립<br>지시·이력·문서"]
    K["지식 저장소<br>RAG·벡터 DB"] --> C
    C --> M["모델<br>공급망·학습"]
    M --> O["출력 처리<br>화면·질의·명령"]
    M --> T["도구·에이전트<br>외부 시스템"]
    T --> C
    O --> P["사용자·후속 시스템"]
```

텍스트 설명: 사용자 입력과 지식 저장소(Knowledge base)에서 검색한 문서가 시스템 지시(System Prompt)·대화 이력과 함께 컨텍스트로 조립되어 모델에 들어간다. 모델은 외부에서 받은 모델·어댑터와 학습·미세 조정(Fine-tuning) 데이터로 만들어진다. 모델의 출력은 화면 표시·데이터베이스 질의·명령 실행 같은 처리를 거쳐 사용자와 후속 시스템으로 가거나, 도구 호출(Tool Calling)로 외부 시스템을 움직이고 그 결과가 다시 컨텍스트로 들어온다. 각 지점마다 다른 위험이 생긴다. 이 그림은 설명용 모델이며 애플리케이션마다 구성 요소가 다르다.

| 지점 | 무엇이 잘못되는가 | 대표 위험 | 문서 |
|------|------------------|-----------|:---:|
| 사용자 입력 | 입력 속 지시가 개발자의 의도를 바꿈, 안전 정책 우회 | 프롬프트 인젝션(Prompt Injection), 정책 우회(Jailbreak) | [01](prompt-injection.md) |
| 지식 저장소 | 검색 문서에 숨긴 지시, 권한 밖 문서 검색·테넌트 간 추론, 임베딩 공간을 이용한 검색 조작, 저장소의 장기 오염 | 간접 프롬프트 인젝션(Indirect Prompt Injection), 벡터·임베딩 약점(Vector and Embedding Weaknesses), 데이터 포이즈닝(Data Poisoning) | [01](prompt-injection.md), [05](vector-embedding-weaknesses.md), [08](data-model-poisoning.md) |
| 컨텍스트 | 숨겨 둔 시스템 제어 정보(시스템 지시·도구 스키마(Tool schema)·내부 정책)나 보호해야 할 데이터가 출력·로그·관찰 가능한 특성으로 새어 나감 | 숨은 컨텍스트 노출(Hidden Context Exposure), 민감 정보 노출(Sensitive Information Disclosure) | [03](sensitive-information-disclosure.md), [06](hidden-context-exposure.md) |
| 모델 | 외부 모델·어댑터·데이터셋의 변조, 학습·미세 조정 데이터 오염 | 공급망, 데이터·모델 포이즈닝(Data and Model Poisoning) | [07](llm-supply-chain.md), [08](data-model-poisoning.md) |
| 출력 처리 | 모델 출력이 검증 없이 HTML·질의·명령·경로로 들어감, 틀린 내용이 사실처럼 쓰임 | 부적절한 출력 처리(Improper Output Handling), 오정보(Misinformation) | [02](improper-output-handling.md), [10](misinformation.md) |
| 도구·에이전트 | 모델에 필요 이상의 기능·권한·자율성을 줌 | 과도한 권한(Excessive Permissions) 위임(Excessive Agency) | [04](excessive-agency.md) |
| 전체 | 요청·토큰·도구 호출을 제한 없이 쓰게 둠 | 제한 없는 자원 소비(Unbounded Consumption) | [09](unbounded-consumption.md) |

### 1.2 LLM 위험을 묶는 네 가지 질문

| 질문 | 깨지면 | 예 |
|------|--------|-----|
| 이 글은 **지시인가, 데이터인가**? | 신뢰할 수 없는 글이 모델 동작을 바꾼다 | 직접·간접 프롬프트 인젝션, 검색 문서 속 지시 |
| 모델이 **본 것과 만든 것은 어디로 가는가**? | 비밀이 새거나, 출력이 다른 시스템의 코드가 되거나, 틀린 내용이 결정에 쓰인다 | 민감 정보·숨은 컨텍스트 노출, 부적절한 출력 처리, 오정보 |
| 모델은 **무엇을 얼마나 할 수 있는가**? | 조작된 판단이 실제 행동과 비용으로 이어진다 | 과도한 권한 위임, 제한 없는 자원 소비 |
| 모델과 데이터를 **믿을 수 있는가**? | 만들어질 때부터 동작이 바뀌어 있다 | 공급망, 데이터·모델 포이즈닝, 벡터 저장소 오염 |

이 네 질문은 문서 사이를 잇는 설명 틀이며 OWASP의 공식 분류가 아니다.

### 1.3 OWASP Top 10 for LLM Applications 2026과 이 지식베이스

이 하위 영역은 OWASP GenAI Security Project의 OWASP Top 10 for LLM Applications 2026을 주요 위험 분류 기준으로 쓴다. OWASP Top 10 for LLM Applications는 LLM 애플리케이션의 대표적인 보안 위험, 공격 사례와 완화 방안을 제시하는 실무 가이드이며 모든 AI 보안 위협을 포괄하는 완전한 분류 체계는 아니다. AI 시스템의 검증 가능한 보안 요구사항(Security Requirements)과 시험 기준은 OWASP AISVS를 함께 쓴다. 아래 표의 순번은 OWASP의 공식 식별자이고, 문서 번호(01~11)는 이 지식베이스의 독립된 구성 번호다.

| 순번 | 위험 | 주로 다루는 문서 |
|:---:|------|-----------------|
| LLM01:2026 | Prompt Injection | [Prompt Injection](prompt-injection.md) |
| LLM02:2026 | Sensitive Information Disclosure | [Sensitive Information Disclosure](sensitive-information-disclosure.md) |
| LLM03:2026 | Excessive Agency | [Excessive Agency](excessive-agency.md), [Agentic AI Systems](../fundamentals/agentic-ai-systems.md) |
| LLM04:2026 | Supply Chain | [LLM Supply Chain](llm-supply-chain.md), [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md) |
| LLM05:2026 | Data and Model Poisoning | [Data & Model Poisoning](data-model-poisoning.md), [ML Security](../ml-security/README.md) |
| LLM06:2026 | Unbounded Consumption | [Unbounded Consumption](unbounded-consumption.md), [API Security 3.4 제한 없는 자원 소비](../../security-fundamentals/web-app-security/api-security.md#34-제한-없는-자원-소비) |
| LLM07:2026 | Misinformation | [Misinformation](misinformation.md), [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md), 존재하지 않는 패키지 이름을 선점하는 공격은 [LLM Supply Chain](llm-supply-chain.md) |
| LLM08:2026 | Hidden Context Exposure | [Hidden Context Exposure](hidden-context-exposure.md) |
| LLM09:2026 | Vector and Embedding Weaknesses | [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md) |
| LLM10:2026 | Improper Output Handling | [Improper Output Handling](improper-output-handling.md), [Injection](../../security-fundamentals/web-app-security/injection.md), [Cross-Site Scripting](../../security-fundamentals/web-app-security/cross-site-scripting.md) |

- 2026판은 2025판과 순번·명칭·범위가 다르다. 번호를 쓸 때는 항상 `:2026`까지 붙인다. 숨은 컨텍스트 노출(LLM08:2026)은 2025판의 System Prompt Leakage와 이어지지만 시스템 지시에 한정하지 않고 범위를 넓혔다.
- 서로 가까워 보이는 항목을 합치지 않는다. 기준은 **노출되거나 오염된 것이 무엇인가**다.
  - LLM02:2026은 보호해야 할 데이터(개인정보, 자격 증명(Credential), 학습 데이터(Training Data), 다른 세션의 데이터)의 노출을 학습 시점·추론 시점·파이프라인·관찰 가능한 특성(응답 시간·토큰 길이·로그 확률(Log probabilities) 등)에 걸쳐 다룬다. LLM08:2026은 사용자에게 공개하지 않는 시스템 제어 컨텍스트(시스템 지시, 개발자 지시, 도구 스키마, 내부 정책·필터링 기준·역할 정의·워크플로 규칙)의 무단 추출·추론·재구성을 다룬다. 시스템 지시에 넣은 API 키가 새면 두 항목에 모두 걸린다.
  - LLM04:2026은 제3자 모델·데이터셋·어댑터·아티팩트·변환·병합 파이프라인 같은 공급망 구성 요소의 신뢰성과 무결성(Integrity)을, LLM05:2026은 학습·미세 조정·임베딩 생성·RAG 같은 데이터 처리 과정에서 생기는 지속적인 데이터·모델 오염과 백도어(Backdoor)를 다룬다. 학습 데이터에 한정하지 않으며, RAG 지식 저장소의 지속적 오염과 저장된 벡터의 오염도 포함한다. 공급망을 통해 백도어 모델이 들어오면 두 항목에 모두 해당한다(LLM04는 유입 경로, LLM05는 지속적 오염). 공급망 침해 경로, 데이터·모델의 오염, 검색 메커니즘 악용, 틀린 답의 생성은 서로 다른 분석 관점이므로 하나의 항목으로 억지로 합치지 않는다.
  - LLM09:2026은 임베딩 공간과 유사도 검색(Similarity search) 메커니즘을 악용하는 공격(검색 권한 누락에 따른 테넌트 간 추론, 임베딩 역추적(Embedding Inversion), 색인 멤버십 추론(Membership Inference), 검색 방해, 특정 질의에 높은 유사도로 걸리게 만든 검색 시점 오염, 의미 캐시 오염)을 다룬다. 검색된 문서 속 악성 지시가 추론 시점에 모델 동작을 바꾸는 것은 LLM01:2026, 임베딩 모델의 학습 단계 오염과 RAG 지식 저장소·저장된 벡터의 지속적 오염은 LLM05:2026이다.
  - LLM05:2026과 LLM09:2026은 배타적이지 않다. 판단 기준은 "저장소에 문서를 넣었는가"가 아니라 **공격이 지속적인 데이터 오염을 일으키는가(LLM05), 임베딩 공간과 검색 메커니즘을 직접 악용하는가(LLM09)** 다. 특정 질의에 맞춰 최적화한 문서를 저장소에 계속 넣는 공격은 두 항목에 모두 해당한다.
- LLM01:2026은 직접 입력뿐 아니라 검색 콘텐츠, 도구 출력, 이미지·음성·영상, 중간 추론 내용, 대화 이력과 영구 메모리, 도구 서버 출력 같은 경로를 포함하며, 정책 우회를 모델의 안전 정책을 위반하게 만드는 직접 프롬프트 인젝션(Direct Prompt Injection)의 하위 유형으로 다룬다.
- LLM10:2026은 출력이 HTML·SQL·셸·파일 경로·요청 주소·터미널에 쓰일 때의 위험과 Markdown 이미지·링크 미리보기(Link preview)의 자동 외부 요청을 통한 반출을 다룬다. 외부 문서 속 지시가 모델에게 민감 정보를 이미지 주소에 넣게 하는 부분은 LLM01:2026, 그 출력을 클라이언트가 자동으로 렌더링해 요청을 보내는 부분은 LLM10:2026이다.
- LLM03:2026은 과도한 기능(Excessive Functionality)·권한·자율성이 원인이 되어 예상하지 못했거나 조작된 출력이 위험한 도구 실행·외부 시스템 동작으로 이어지는 문제를 다룬다. 제3자 도구 서버·도구 레지스트리 같은 에이전트 공급망(Agentic Supply Chain), 에이전트 간 통신(Inter-Agent Communication), 에이전트 영구 메모리 오염(Memory Poisoning) 같은 에이전트 고유 위험은 OWASP Top 10 for Agentic Applications와 함께 본다. 두 목록은 일대일로 대응하지 않으며, 한 사건이 여러 항목에 동시에 걸칠 수 있다.

| 이 하위 영역의 주제 | OWASP Top 10 for Agentic Applications의 관련 항목 |
|------------------|----------------------------------------------|
| 과도한 권한 위임(LLM03:2026)의 도구 오용 | ASI02 Tool Misuse and Exploitation |
| 과도한 권한 위임(LLM03:2026)의 신원·권한 남용, 사용자 권한 위임 | ASI03 Identity and Privilege Abuse |
| 공급망(LLM04:2026) 중 도구 서버·도구 레지스트리·외부 에이전트 | ASI04 Agentic Supply Chain Vulnerabilities |
| 데이터·모델 포이즈닝(LLM05:2026)과 이어지는 에이전트 메모리·컨텍스트 오염 | ASI06 Memory and Context Poisoning |
| 에이전트 간 통신의 인증·무결성·신뢰 | ASI07 Insecure Inter-Agent Communication |
- 제한 없는 자원 소비(LLM06:2026)는 서비스 가용성(Availability)뿐 아니라 지속하기 어려운 비용(Denial of Wallet)과 질의 기반 모델 복제를 다룬다. 오정보(LLM07:2026)는 환각(Hallucination) 자체보다 틀리거나 근거가 부족한 정보가 신뢰되어 결정·자동화·에이전트 행동에 영향을 주는 위험을 다룬다.

위험은 서로 이어진다. 원인과 결과가 다른 항목에 걸치는 대표적인 연결은 다음과 같다.

| 연결 | 앞 단계 | 뒤 단계 |
|------|--------|--------|
| LLM01 → LLM10 | 외부 문서 속 지시가 모델을 조작 | 생성된 Markdown 이미지 주소가 자동 렌더링되어 정보 반출 |
| LLM08 → LLM02 | 내부 정책·도구 스키마 노출 | 그 컨텍스트 속 API 키·개인정보 유출 |
| LLM04 → LLM05 | 변조된 제3자 모델이 공급망으로 들어옴 | 모델 속 백도어의 지속적인 악성 동작 |
| LLM09 ↔ LLM05 | 특정 질의에 맞춰 최적화한 문서로 검색 결과 조작(임베딩 공간 악용) | 그 문서가 지식 저장소에 남아 지속적 오염(두 항목 함께 적용) |
| LLM03 → LLM06 | 과도한 도구 권한과 자율성 | 반복 호출·도구 연쇄(Tool chaining)로 자원·비용 폭증 |
| LLM07 → LLM04 | 존재하지 않는 패키지 추천 | 공격자가 그 이름을 선점해 악성 패키지 배포 |
| LLM05·LLM09 → LLM07 | 지식 저장소 오염·검색 조작으로 틀린 근거가 검색됨 | 틀린 답이 신뢰되어 결정·행동으로 이어짐 |

### 1.4 다른 AI 하위 영역과의 관계

| 하위 영역 | LLM 보안과의 관계 |
|-----------|------------------|
| [AI Security Fundamentals](../fundamentals/README.md) | 토큰·컨텍스트·RAG·에이전트의 구조, 위협 분류와 위협 모델링(Threat Modeling), 보안과 안전의 구분 |
| [ML Security](../ml-security/README.md) | 포이즈닝·회피·모델 추출(Model Extraction)·멤버십 추론의 일반 원리와 방어 |
| [AI Infrastructure Security](../ai-infrastructure-security/README.md) | 모델 서빙·게이트웨이·가속기·모델 저장소(Model Registry)의 통제 |
| [AI Security Assessment](../ai-security-assessment/README.md) | LLM 애플리케이션 레드팀, AISVS 기반 점검 |
| [AI Governance & Risk](../ai-governance/README.md) | LLM 사용 정책, 위험 관리(Risk Management) 체계, 규제 |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | OWASP 2026 | 과정 |
|:---:|------|-----------|:---:|:---:|
| 01 | [Prompt Injection](prompt-injection.md) | 지시와 데이터가 섞이는 구조, 직접·간접(검색 콘텐츠·도구 출력·메모리)·멀티모달 인젝션, 직접 인젝션(Direct injection)의 하위 유형인 정책 우회, 입력 출처 표시·권한 분리·출력 검증 같은 여러 층의 방어, 시험 방법 | LLM01 | 핵심 |
| 02 | [Improper Output Handling](improper-output-handling.md) | 모델 출력이 HTML·SQL(Structured Query Language)·셸 명령·파일 경로·요청 주소·터미널에 쓰일 때의 XSS(Cross-Site Scripting)·주입·코드 실행·경로 조작(Path Traversal)·SSRF(Server-Side Request Forgery)·제어 문자(Control characters) 악용, Markdown 이미지·링크 미리보기를 통한 데이터 반출, 출력 문맥별 검증·인코딩 | LLM10 | 핵심 |
| 03 | [Sensitive Information Disclosure](sensitive-information-disclosure.md) | 개인정보·자격 증명·업무 데이터·학습 데이터의 노출을 네 시점으로 정리(학습 시점의 암기·추출, 추론 시점의 컨텍스트·다른 세션 데이터, 파이프라인의 파생 데이터·로그·관측 도구(Observability tools), 관찰 가능한 특성을 통한 추론), 단계별 보호 | LLM02 | 핵심 |
| 04 | [Excessive Agency](excessive-agency.md) | 과도한 기능·권한·자율성, 도구 연결(MCP:Model Context Protocol 등)의 과도한 권한과 사용자 권한 위임 문제(Confused Deputy 구조로 설명), 도구별 최소 권한(Least Privilege)·승인·격리. 도구 오용(ASI02)·신원과 권한 남용(ASI03)과 교차, 도구 서버 공급망(ASI04)·에이전트 간 통신(ASI07)·에이전트 메모리(ASI06)는 연결만 | LLM03 | 핵심 |
| 05 | [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md) | 검색 권한 누락과 테넌트 간 추론, 임베딩 역추적, 색인 멤버십 추론, 검색 방해, 임베딩 공간을 이용한 검색 시점 오염, 의미 캐시 오염, 다중 테넌트(Multi-tenant) 색인 분리. 검색 문서 속 지시는 01, 지식 저장소·벡터의 지속적 오염은 08(두 측면이 함께 있으면 둘 다) | LLM09 | 핵심 |
| 06 | [Hidden Context Exposure](hidden-context-exposure.md) | 사용자에게 공개하지 않는 시스템 제어 컨텍스트(시스템 지시·개발자 지시·도구 스키마·내부 정책·필터링 기준·워크플로 규칙)의 추출·추론·재구성, 노출을 전제로 한 설계. 데이터 자체의 유출은 03 | LLM08 | 확장 |
| 07 | [LLM Supply Chain](llm-supply-chain.md) | 사전 학습(Pre-training) 모델·어댑터·데이터셋·직렬화 파일·변환·병합 파이프라인·배포 플랫폼의 공급망, 출처·무결성 확인, 구성 요소 목록, 존재하지 않는 패키지 이름 선점(Package hallucination squatting). 동적으로 연결하는 도구 서버·에이전트 공급망은 ASI04 Agentic Supply Chain Vulnerabilities와 교차 | LLM04 | 확장 |
| 08 | [Data & Model Poisoning](data-model-poisoning.md) | 사전 학습·미세 조정·선호 학습·임베딩 모델·RAG 지식 저장소·저장된 벡터의 지속적 오염, 트리거 기반 백도어(Trigger-based backdoor), LLM 맥락의 탐지와 대응 | LLM05 | 확장 |
| 09 | [Unbounded Consumption](unbounded-consumption.md) | 가용성 저하, 지속하기 어려운 비용, 반복 호출·긴 입력·에이전트 반복·도구 연쇄에 의한 증폭, 질의 기반 모델 복제, 요청·토큰·비용 한도 | LLM06 | 확장 |
| 10 | [Misinformation](misinformation.md) | 틀리거나 근거가 부족한 정보가 결정·자동화·에이전트 행동에 미치는 피해, 과신, 존재하지 않는 패키지·인용, 에이전트 간 오정보 전파, 근거 확인과 사람 검토 | LLM07 | 확장 |
| 11 | [LLM Security in Practice](llm-security-in-practice.md) | 가드레일(Guardrail) 층 구성과 한계, LLM 애플리케이션 점검 방법, Web·Cloud·5G·업무 시스템 적용, 문서별 점검 질문 | — | 확장 |

- **핵심 과정(01~05)**: 지시와 데이터의 혼동(01), 출력이 코드가 되는 문제(02), 정보 노출(03), 권한(04), RAG(05)를 다룬다. LLM 애플리케이션 사고의 대부분이 이 다섯 갈래에서 시작한다.
- **확장 과정(06~11)**: 숨은 컨텍스트, 공급망과 포이즈닝, 자원 소비, 오정보, 실제 적용과 점검으로 넓힌다.
- 각 문서는 공격 유형 문서 형식(개요 → 공격 대상과 원리 → 유형과 시나리오 → 영향 → 예방·탐지·시험 → 심화)을 따르고, 일반 IT 실무자를 위한 본문과 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 프롬프트 인젝션과 정책 우회 | 01은 신뢰할 수 없는 입력이 동작을 바꾸는 문제와 정책 우회의 관계, 보안과 안전의 경계는 [AI Security vs Safety](../fundamentals/ai-security-vs-safety.md) |
| 민감 정보와 숨은 컨텍스트 | 03은 보호해야 할 데이터(사용자·업무·학습 데이터, 자격 증명)의 노출, 06은 시스템 제어 컨텍스트(지시·도구 스키마·내부 정책)의 노출. 기준은 노출된 것이 무엇인가 |
| 출력 처리와 웹 취약점 | 02는 모델 출력이 입력이 되는 경로와 LLM 고유 반출 경로, 주입·XSS의 원리와 인코딩 규칙은 [Injection](../../security-fundamentals/web-app-security/injection.md)·[Cross-Site Scripting](../../security-fundamentals/web-app-security/cross-site-scripting.md) |
| 에이전트 | 04는 권한·자율성의 위험과 통제, 구조와 프로토콜 구성은 [Agentic AI Systems](../fundamentals/agentic-ai-systems.md) |
| 에이전트 고유 위험 | 도구 서버·레지스트리 공급망, 에이전트 간 통신의 인증·무결성, 에이전트 영구 메모리 오염은 04·07·08에서 연결만 하고 OWASP Top 10 for Agentic Applications의 해당 항목(ASI04·ASI07·ASI06)과 함께 본다 |
| RAG | 05는 임베딩 공간·유사도 검색을 악용하는 공격(검색 시점 오염·검색 방해 포함), 검색 문서 속 지시는 01, 지식 저장소·벡터의 지속적 오염은 08. 질의에 맞춰 최적화한 문서를 저장소에 계속 넣는 공격은 05·08 모두. RAG 동작 원리는 [Generative AI & LLM Fundamentals 3.6 RAG와 벡터 데이터베이스](../fundamentals/generative-ai-llm-fundamentals.md#36-rag와-벡터-데이터베이스) |
| 포이즈닝·추출 | 08·09는 LLM 맥락의 모습과 대응, 공격 원리의 일반론은 [ML Security](../ml-security/README.md) |
| 공급망과 포이즈닝 | 07은 공급망 구성 요소의 출처·무결성, 08은 데이터·모델에 심긴 지속적 오염과 백도어(공급망으로 들어온 백도어는 둘 다). 07은 모델·데이터·어댑터·아티팩트, 소프트웨어 공급망 일반은 [Software Supply Chain Security](../../security-fundamentals/secure-development/software-supply-chain.md), 저장소·서빙 인프라 통제는 [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 오정보 | 10은 보안·업무 피해와 대응, 환각의 원인과 평가 방법은 [AI Reliability & Evaluation](../fundamentals/ai-reliability-evaluation.md) |
| 점검 | 11은 LLM 애플리케이션 점검의 범위와 연결, 레드팀 방법론과 보고는 [AI Security Assessment](../ai-security-assessment/README.md) |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>Prompt Injection"] --> B["02<br>출력 처리"]
    A --> C["03<br>민감 정보"]
    A --> D["04<br>과도한 권한"]
    A --> E["05<br>벡터·임베딩"]
    C --> F["06<br>숨은 컨텍스트"]
    G["07<br>공급망"] --> H["08<br>포이즈닝"]
    D --> I["09<br>자원 소비"]
    B --> J["10<br>오정보"]
    B --> K["11<br>실무 적용"]
    D --> K
    E --> K
    F --> K
    H --> K
    I --> K
    J --> K
```

텍스트 설명: 프롬프트 인젝션(01)은 출력 처리(02)·민감 정보 노출(03)·과도한 권한(04)·벡터·임베딩(05) 위험의 출발점이 되는 경우가 많다. 민감 정보 노출(03)은 숨은 컨텍스트 노출(06)과 이어지고, 공급망(07)은 포이즈닝(08)의 유입 경로가 된다. 에이전트의 권한(04)은 자원 소비(09)와, 출력 처리(02)는 오정보(10)와 이어진다. 모두 실무 적용(11)에서 합쳐진다.

### 권장 학습 우선순위

1. **지시와 데이터의 혼동** — 왜 프롬프트 인젝션이 생기는가 (01)
2. **출력이 어디로 가는가** — 출력 처리와 정보 노출 (02, 03)
3. **모델에 준 권한** — 에이전트와 도구 (04)
4. **검색 경로** — RAG와 벡터 저장소 (05)
5. **필요에 따라** — 숨은 컨텍스트(06), 공급망·포이즈닝(07·08), 자원 소비(09), 오정보(10)
6. **실무 적용** — 가드레일의 한계와 점검 방법 (11). OWASP 목록과 문서의 대응은 [1.3](#13-owasp-top-10-for-llm-applications-2026과-이-지식베이스)

---

## 3. 기준 표준

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| LLM 위험 목록 | OWASP Top 10 for LLM Applications 2026 | 1.3, [01](prompt-injection.md)~[10](misinformation.md) |
| 검증 요구사항 | OWASP AISVS 1.01 | [11](llm-security-in-practice.md) |
| 적대적 머신러닝 분류 | *NIST AI 100-2 E2025* — 생성형 AI 공격(직접·간접 프롬프트 인젝션 등)의 분류와 용어 | [01](prompt-injection.md), [05](vector-embedding-weaknesses.md), [08](data-model-poisoning.md) |
| 생성형 AI 위험 | *NIST AI 600-1* — 생성형 AI 프로파일(Generative Artificial Intelligence Profile) | [03](sensitive-information-disclosure.md), [10](misinformation.md) |
| 공격 기법 | MITRE ATLAS — AI 시스템 공격 전술·기법·사례(Tactics, Techniques, and Case Studies) 지식베이스. 완전한 목록이 아님 | [01](prompt-injection.md)~[11](llm-security-in-practice.md) |
| 방어 구현 지침 | OWASP Cheat Sheet Series(주제별 방어 지침 모음) | [01](prompt-injection.md)~[05](vector-embedding-weaknesses.md) |
| 웹 출력 처리 | OWASP Top 10:2025, OWASP ASVS 5.0 | [02](improper-output-handling.md) |
| 에이전트 위험 목록 | OWASP Top 10 for Agentic Applications — 에이전트 고유 위험(도구 오용, 신원(Identity)·권한 남용, 에이전트 공급망, 메모리·컨텍스트 오염, 에이전트 간 통신 등) | [04](excessive-agency.md), [07](llm-supply-chain.md) |
| 도구 연결 | MCP 규격 — 개방형 규격이며 개정이 활발함 | [04](excessive-agency.md) |

- 각 프레임워크의 기준판은 [AI Security 3. 기준 프레임워크 버전](../README.md#3-기준-프레임워크-버전)을 따른다. 공통 정의는 [AI Security References](../references/README.md)에 있다.
- 자료마다 역할이 다르다. OWASP Top 10은 대표 위험·공격 사례·완화 방안의 실무 가이드, AISVS는 검증 요구사항, *NIST AI 100-2 E2025*는 분류와 용어, MITRE ATLAS는 공격 기법을 다룬다 → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할)

---

## 4. 범위 경계

- **토큰·컨텍스트·RAG·에이전트의 동작 원리** → [AI Security Fundamentals](../fundamentals/README.md)
- **AI 위협 분류 전체 지도와 위협 모델링 절차** → [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- **회피·모델 추출·멤버십 추론·포이즈닝의 일반 원리** → [ML Security](../ml-security/README.md)
- **모델 서빙·게이트웨이·가속기·모델 저장소의 보안 통제(Security Control)** → [AI Infrastructure Security](../ai-infrastructure-security/README.md)
- **레드팀 방법론·점검 보고** → [AI Security Assessment](../ai-security-assessment/README.md)
- **LLM 사용 정책·위험 관리 체계·규제** → [AI Governance & Risk](../ai-governance/README.md)
- **주입·XSS·SSRF의 일반 원리와 코딩 기준** → [Web & Application Security](../../security-fundamentals/web-app-security/README.md), [Secure Coding](../../security-fundamentals/secure-development/secure-coding.md)
- **사용자 위임·토큰·워크로드 신원(Workload Identity)** → [PKI & Identity](../../security-fundamentals/pki-identity/README.md)
- **5G·통신망의 AI 적용** → [Telecom AI Security](../telecom-ai-security/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 LLM 보안 개념 |
|------|----------------------|
| Web | 모델 출력을 HTML·질의·명령에 쓸 때의 XSS·주입, 도구 호출의 API 인가(Authorization), 웹 페이지를 통한 간접 인젝션 → [Web & Application Security](../../security-fundamentals/web-app-security/README.md) |
| Access Control | 사용자를 대신하는 에이전트의 위임 범위, RAG 검색의 문서 권한 → [Access Control in Practice 3.5 AI 에이전트와 RAG](../../security-fundamentals/access-control/access-control-in-practice.md#35-ai-에이전트와-rag) |
| Security Operations | 프롬프트·응답·도구 호출 기록, 오남용과 이상 사용량 탐지 → [Security Logging](../../security-fundamentals/security-operations/security-logging.md) |
| Cloud | 관리형 모델 서비스의 공동 책임(Shared Responsibility), 모델 API 자격 증명, 사용량 한도와 비용 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 망 운영 자동화에 쓰이는 LLM·에이전트의 권한과 입력 경로 → [Telecom AI Security](../telecom-ai-security/README.md) |
