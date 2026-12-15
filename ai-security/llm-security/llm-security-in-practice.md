# LLM Security in Practice

> 약어: OWASP=Open Worldwide Application Security Project, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AISVS=Artificial Intelligence Security Verification Standard

## 1. 개요 (What)

이 문서는 앞의 열 문서에서 다룬 LLM(Large Language Model) 애플리케이션 위험과 방어를 **실제 서비스에 배치하고 점검하는 방법**으로 정리한다.
새 위험을 더하기보다, 통제를 어느 층에 둘지 정하고, 점검을 어떤 순서로 할지, 같은 원리가 Web·Cloud·5G·업무 시스템에서 어떻게 나타나는지 연결하는 지도다.

| 질문 | 문서 |
|------|------|
| 신뢰할 수 없는 글이 지시처럼 동작하지 않게 하려면 | [Prompt Injection](prompt-injection.md) |
| 모델 출력이 다른 시스템의 코드가 되지 않게 하려면 | [Improper Output Handling](improper-output-handling.md) |
| 보호 데이터가 답변·로그·특성으로 새지 않게 하려면 | [Sensitive Information Disclosure](sensitive-information-disclosure.md) |
| 모델에 준 도구·권한·자율성을 좁히려면 | [Excessive Agency](excessive-agency.md) |
| 벡터 검색이 권한을 넘거나 조작되지 않게 하려면 | [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md) |
| 시스템 지시(System Prompt)·도구 스키마(Tool schema)가 새도 안전하게 하려면 | [Hidden Context Exposure](hidden-context-exposure.md) |
| 받아 쓴 모델·데이터·패키지를 믿을 수 있으려면 | [LLM Supply Chain](llm-supply-chain.md) |
| 데이터·모델·지식 저장소(Knowledge base)의 오염을 막고 되돌리려면 | [Data & Model Poisoning](data-model-poisoning.md) |
| 자원·비용·모델 기능의 소모를 제한하려면 | [Unbounded Consumption](unbounded-consumption.md) |
| 틀린 출력이 확인 없이 쓰이지 않게 하려면 | [Misinformation](misinformation.md) |

## 2. 배경 / 원리 (Why & How)

### 2.1 통제를 어디에 둘 것인가

LLM 애플리케이션의 통제는 **모델 안**과 **모델 밖**으로 나뉜다. 둘은 보장 수준이 다르다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["입력·수집<br>출처·크기·권한"] --> C["컨텍스트 조립<br>검색 권한·최소화"]
    C --> M["모델<br>지시·안전 학습"]
    M --> O["출력 처리<br>인코딩·렌더링"]
    M --> T["도구 실행<br>정책 검사·승인"]
    T --> S["하위 시스템<br>인가·한도"]
    O --> U["사용자·후속 시스템"]
```

텍스트 설명: 요청은 입력·수집, 컨텍스트 조립, 모델, 출력 처리, 도구 실행, 하위 시스템을 차례로 지난다. 모델 안의 통제(시스템 지시, 안전 학습(Safety training), 지시 우선순위)는 확률적이라 우회될 수 있다. 모델 밖의 통제(검색 권한 필터, 출력 인코딩(Output Encoding), 실행 전 정책 검사, 하위 시스템 인가(Authorization), 사용량 한도)는 코드가 강제한다. 실무의 기본은 **보안 판단을 모델 밖에 두고, 모델 안의 통제는 그 위에 겹치는 것**이다. 이 그림은 설명용 모델이며 애플리케이션마다 단계가 다르다.

| 층 | 대표 통제 | 강제되는가 | 주로 다루는 문서 |
|----|----------|:---:|:---:|
| 입력·수집 | 출처 허용 목록(Allowlist), 크기 한도, 저장소 쓰기 권한 | 예 | [05](vector-embedding-weaknesses.md), [07](llm-supply-chain.md), [08](data-model-poisoning.md), [09](unbounded-consumption.md) |
| 컨텍스트 조립 | 검색 전 권한 필터, 컨텍스트 최소화, 비밀 제외 | 예 | [03](sensitive-information-disclosure.md), [05](vector-embedding-weaknesses.md), [06](hidden-context-exposure.md) |
| 모델 | 시스템 지시, 입력 출처 표시, 안전 학습 | 아니오 (확률적) | [01](prompt-injection.md), [06](hidden-context-exposure.md) |
| 입력·출력 분류기 | 인젝션·정책 우회(Jailbreak)·민감 정보 탐지 | 아니오 (오탐(False Positive)·미탐(False Negative)) | [01](prompt-injection.md), [03](sensitive-information-disclosure.md) |
| 출력 처리 | 문맥별 인코딩, 렌더링 제한, 자동 요청 차단 | 예 (렌더러·프록시·CSP(Content Security Policy) 등 실제 실행·요청 지점에서. 출력 문자열 검사만으로는 부족) | [02](improper-output-handling.md) |
| 도구 실행 | 도구 최소화, 결정론적 정책 검사, 승인, 실행 한도 | 예 | [04](excessive-agency.md), [09](unbounded-consumption.md) |
| 하위 시스템 | 요청자 권한 인가, 행 수준 보안, 사용량 할당량(Quota) | 예 | [03](sensitive-information-disclosure.md), [04](excessive-agency.md), [09](unbounded-consumption.md) |
| 사람 | 영향이 큰 출력의 확정, 근거 확인 | 사람 의존 (결정론적 통제가 아님. 검토자의 전문성·정보·시간·승인 절차가 있어야 효과가 있음) | [04](excessive-agency.md), [10](misinformation.md) |

- "강제되는가"는 그 통제가 애플리케이션이나 하위 시스템에서 설계대로 구현되었을 때 실행을 거부할 수 있는가를 뜻한다. 실제 효과는 구현 결함, 설정 오류, 우회 경로, 운영상 예외의 영향을 받으므로 따로 검증한다.
- "아니오"는 쓸모없다는 뜻이 아니다. 모델이나 분류기의 판단만으로는 보안 경계를 보장할 수 없어 보조 통제로 둔다는 뜻이다.
- 가드레일(Guardrail) 층의 목적별 구분과 한계는 [AI Security vs Safety 3.3 LLM 가드레일](../fundamentals/ai-security-vs-safety.md#33-llm-가드레일)에 있다.

### 2.2 설계의 공통 원칙

열 문서의 대응 방안을 모으면 다섯 가지 원칙으로 정리된다. 이 원칙은 이 지식베이스가 종합한 분석 틀이며 표준의 공식 목록이 아니다.

| 원칙 | 의미 | 근거 문서 |
|------|------|----------|
| 인젝션 성공 가능성을 전제로 설계 | 인젝션이 성공하더라도 권한 밖의 데이터 조회·도구 실행·외부 전송으로 이어지지 않게 한다 | [01](prompt-injection.md), [04](excessive-agency.md) |
| 모델 출력은 신뢰할 수 없는 입력 | 출력이 SQL·HTML·Markdown·명령·API 인자·파일 경로·다른 에이전트로 갈 때 사용 위치에 맞게 검증·인코딩하고 실행 전에 정책을 확인한다 | [02](improper-output-handling.md), [10](misinformation.md) |
| 컨텍스트에 준 정보는 노출될 수 있다고 가정 | 모델이나 렌더러에 제공한 정보는 출력이나 외부 요청으로 노출될 수 있다고 보고, 비밀을 줄이고 반출 경로를 통제한다 | [03](sensitive-information-disclosure.md), [06](hidden-context-exposure.md) |
| 권한은 인증된 요청자 기준으로 모델 밖에서 강제 | 인가·한도·승인은 인증된 요청자 신원(Identity)과 위임 범위로 하위 시스템과 코드가 강제하고, 모델의 판단을 인가 근거로 쓰지 않는다 | [03](sensitive-information-disclosure.md), [04](excessive-agency.md), [05](vector-embedding-weaknesses.md), [09](unbounded-consumption.md) |
| 유입 데이터와 지속 저장 데이터를 검증 | 외부 구성 요소·데이터의 출처·무결성(Integrity)을 확인하고, 지식 저장소·메모리·벡터 저장소의 쓰기 권한·변경 이력을 관리하며, 재색인(Re-indexing)·캐시 무효화를 포함해 되돌릴 수 있게 한다 | [07](llm-supply-chain.md), [08](data-model-poisoning.md) |

## 3. 상세 (Details)

### 3.1 점검의 기준

자료마다 역할이 다르다. 하나로 다른 것을 대신하지 않는다 → [AI Attack Surface & Threat Model 3.4 위협 프레임워크의 역할](../fundamentals/ai-attack-surface-threat-model.md#34-위협-프레임워크의-역할)

| 자료 | 점검에서의 쓰임 |
|------|---------------|
| OWASP Top 10 for LLM Applications 2026 | 대표 위험 범주로 점검 범위를 빠짐없이 잡고, 발견사항(Findings)을 분류한다 |
| OWASP Top 10 for Agentic Applications | 에이전트 고유 위험(도구 오용(Tool Misuse), 신원·권한 남용(Identity and Privilege Abuse), 에이전트 공급망(Agentic Supply Chain), 메모리 오염(Memory Poisoning), 에이전트 간 통신(Inter-Agent Communication))을 범위에 더한다 |
| OWASP AISVS | 검증할 수 있는 보안 요구사항(Security Requirements)으로 통과·실패를 판단한다 |
| MITRE ATLAS | 공격 기법으로 시험 시나리오를 만들고 발견사항의 공격 경로를 설명한다 |
| 웹·API 점검 기준 | LLM 애플리케이션도 웹·API 위에서 동작하므로 일반 점검을 함께 한다 → [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md) |

- 이 자료들은 서로 대체하지 않는다. OWASP Top 10은 완전한 요구사항 목록이나 인증 기준이 아니고, ATLAS는 통과·실패 판정 기준이 아니다. AISVS는 요구사항별 검증 수준과 시스템 위험도를 함께 고려해 쓰고, 일반 웹·API·클라우드 보안 기준을 함께 적용한다.

### 3.2 점검 절차

| 단계 | 할 일 | 산출물 |
|------|------|--------|
| 1. 구성 파악 | 모델(외부 API·자체 배포), 지식 저장소, 도구, 에이전트 구성, 사용자 유형, 연동 시스템을 목록으로 만든다 | 구성 요소 목록 |
| 2. 흐름 그리기 | 입력·검색 문서·도구 결과가 컨텍스트로 들어오는 경로와 출력이 나가는 경로를 그리고 신뢰 경계(Trust Boundary)를 표시한다 | 데이터 흐름도(DFD:Data Flow Diagram) |
| 3. 위험 식별 | 흐름의 각 지점을 OWASP 2026 항목과 에이전트 항목에 대응시키고 위협 모델링(Threat Modeling)한다 → [AI Attack Surface & Threat Model 3.5 AI 위협 모델링 절차](../fundamentals/ai-attack-surface-threat-model.md#35-ai-위협-모델링-절차) | 위협 목록 |
| 4. 통제 확인 | 각 위험에 대해 모델 밖의 강제 통제가 있는지 설정·코드로 확인하고, 모델 지시·분류기·안전 학습은 보조 통제로 평가한다. 모델의 협조를 보안 경계로 보지 않는다 | 통제 대응표 |
| 5. 시험 | 직접·간접 인젝션, 출력 경로, 권한 경계, 교차 테넌트(Cross-tenant), 자원 한도, 오정보(Misinformation) 시험을 여러 공격 변형으로 반복 실행한다 | 시험 기록(조건·변형·모델 버전·도구 권한·성공 비율·영향) |
| 6. 영향 확인 | 인젝션 성공 가능성을 전제로, 성공한 경우와 실패한 경우를 나누고 성공 시 어떤 데이터·권한·도구까지 도달하는지, 후속 통제가 막았는지 확인한다 | 공격 경로 |
| 7. 보고 | 원인과 결과를 나눠 발견사항을 쓰고, 통제 위치와 함께 개선안을 낸다 | 보고서 |

- 출력이 비결정적이므로 시험은 반복해 비율로 기록하고, 모델·시스템 지시·도구가 바뀌면 다시 한다. 성공률만으로 취약성을 판정하지 않고 영향 범위와 권한 경계 통과 여부를 함께 본다.
- 시험용 지시·문서가 운영 저장소에 남지 않게 시험 환경을 분리한다. 레드팀(Red Teaming) 방법론과 보고 양식은 [AI Security Assessment](../ai-security-assessment/README.md)에서 다룬다.

### 3.3 발견사항 정리 예

| 발견사항 | 원인 | 결과 | OWASP 2026 | 개선안 (통제 위치) |
|---------|------|------|:---:|------------------|
| 공유 문서 속 숨긴 지시로 업무 도우미가 내부 자료를 외부로 메일 발송 | 신뢰할 수 없는 문서가 지시로 동작, 발송 도구가 승인 없이 실행 | 내부 자료 유출 | LLM01, LLM03 (민감 자료가 실제 노출되면 LLM02도) | 발신 주체·수신자·첨부·민감도에 따른 발송 정책 검사와 외부 수신자 승인(도구 실행), 신뢰할 수 없는 문서를 읽은 세션의 전송 도구 제한(도구 실행) |
| 답변 속 Markdown 이미지로 대화 내용이 외부 서버에 전달 | 출력 렌더링이 임의 도메인 이미지를 자동 로드 | 대화 내용 유출 | LLM10 (주입된 지시가 그 출력을 유도했으면 LLM01도) | 이미지 자동 로딩 끄기, 명시적 허용 도메인, 검증하는 중계 서버, CSP는 보조(출력 처리) |
| 사내 도우미가 권한 없는 인사 문서 내용을 답변 | 벡터 검색에 권한 필터 없음 | 인사 정보 노출 | LLM02 (벡터 검색의 권한·테넌트 분리 결함이 이용되면 LLM09도) | 검색 전 권한 필터(컨텍스트 조립), 색인 권한 동기화, 반환 직전 권한 재검증 |
| 사내 위키의 조작된 문서로 틀린 정산 계좌 안내 | 위키 전체를 출처 구분 없이 수집, 중요 문서 변경 검토 없음 | 송금 사기 위험 | LLM05, LLM07 (질의에 맞춘 검색 조작이면 LLM09도) | 계좌는 위키가 아니라 승인된 원본 업무 시스템에서 조회·검증(근거), 변경 검토(입력·수집) |
| 에이전트가 끝나지 않는 조사로 비용 급증 | 단계·비용 상한 없음 | 비용 손실 | LLM06 (과도한 자율성(Excessive Autonomy)·위임이 반복을 허용했으면 LLM03도) | 단계·호출·토큰·시간·비용 상한과 초과 시 중단하는 차단 장치(도구 실행·하위 시스템) |

- 발견사항은 **원인과 결과를 나눠** 쓰고, 개선안은 **강제되는 층**에 둔다. 한 발견사항에 OWASP 항목을 여러 개 붙일 때는 각각의 근거(원인·공격 경로·결과 중 무엇인지)를 밝히고, 조건이 맞을 때만 추가 항목을 붙인다. 일반적인 접근 통제(Access Control) 결함을 LLM09로 분류하지 않는다. "시스템 지시를 강화한다"는 개선안은 보조 수단으로만 적는다.
- 위험 등급은 조직의 위험 평가(Risk Assessment) 기준으로 정한다 → [Risk Scoring](../../security-fundamentals/threat-modeling/risk-scoring.md)

### 3.4 Web 애플리케이션

| 연결 지점 | 점검 |
|----------|------|
| 채팅 화면 | 출력 렌더링 정제, 자동 이미지·링크 미리보기(Link preview) 제한, CSP → [Improper Output Handling](improper-output-handling.md) |
| API | 모델 호출 API의 인증·인가, 사용자별 한도, 모델 API 키 위치 → [API Security](../../security-fundamentals/web-app-security/api-security.md) |
| 웹 페이지 수집 | 수집·검색하는 웹 페이지는 간접 인젝션 경로 → [Prompt Injection 3.2 간접 프롬프트 인젝션](prompt-injection.md#32-간접-프롬프트-인젝션) |
| 요청 도구 | 모델이 만든 주소의 SSRF(Server-Side Request Forgery) 방어 → [Request Forgery](../../security-fundamentals/web-app-security/request-forgery.md) |

- 웹 점검 결과가 좋아도 LLM 고유 경로(간접 인젝션, Markdown 반출, 검색 권한)는 별도로 시험한다. WAF(Web Application Firewall)는 일반적인 웹 공격과 알려진 악성 패턴을 막는 보조 통제로 쓸 수 있지만, 자연어 문맥에 의존하는 프롬프트 인젝션을 안정적으로 판별·차단하는 수단으로 보지 않는다. LLM 입력·검색·도구 실행 경로에 별도 통제를 둔다.

### 3.5 Cloud

| 연결 지점 | 점검 |
|----------|------|
| 관리형 모델 서비스 | 공동 책임(Shared Responsibility)의 경계(서비스 모델·계약·구성에 따라 다르다. 대체로 사업자는 서비스와 기반 인프라 운영, 고객은 고객 데이터·사용자와 워크로드 신원(Workload Identity)·접근 정책·애플리케이션 통합·도구 권한·고객 설정을 맡고, 일부는 공동 책임), 요청 데이터의 보존·학습 이용 조건(기술 설정만이 아니라 계약·제품 정책·조직별 약정까지 확인) → [Sensitive Information Disclosure 6.4 외부 모델 사업자 확인 항목](sensitive-information-disclosure.md#64-외부-모델-사업자-확인-항목) |
| 자격 증명 | 모델 API 키·도구 자격 증명(Credential)의 저장·회전, 에이전트 워크로드 신원 → [Workload Identity](../../security-fundamentals/pki-identity/workload-identity.md) |
| 사용량과 비용 | 할당량, 비용 알림, 자동 확장(Auto Scaling) 상한 → [Unbounded Consumption](unbounded-consumption.md) |
| 저장소 | 벡터 저장소·지식 저장소·로그의 접근 권한과 암호화 → [Cloud Security](../../cloud-security/README.md) |

### 3.6 5G·통신

| 연결 지점 | 점검 |
|----------|------|
| 망 운영 자동화 | 운영 도우미·에이전트가 망 설정을 바꿀 수 있는가, 조회와 변경 권한의 분리, 작업별 승인·범위 제한과 되돌리기, 분석 결과와 실제 변경 명령의 구분, 변경 전 영향 범위 확인 |
| 입력 경로 | 경보·로그·티켓·고객 문의가 컨텍스트에 들어갈 때의 간접 인젝션 |
| 판단 근거 | 장애 분석·원인 추정의 오정보가 실제 변경으로 이어지는 경로 → [Misinformation 3.3 자동화와 에이전트에서의 전파](misinformation.md#33-자동화와-에이전트에서의-전파) |

- 통신망에 쓰이는 AI의 구체 위험은 [Telecom AI Security](../telecom-ai-security/README.md)에서 다룬다.

### 3.7 업무 시스템과 에이전트

| 연결 지점 | 점검 |
|----------|------|
| 사용자 위임 | 에이전트가 사용자 권한 안에서만 동작하는가, 다단계 위임에서 최초 요청자 권한이 보존되는가 → [Access Control in Practice 3.5 AI 에이전트와 RAG](../../security-fundamentals/access-control/access-control-in-practice.md#35-ai-에이전트와-rag) |
| 도구 연결 | 도구 서버의 출처·권한·정의 변경 감지 → [Excessive Agency 3.4 도구 연결 프로토콜의 권한 문제](excessive-agency.md#34-도구-연결-프로토콜의-권한-문제) |
| 기록 | 요청자·에이전트·도구·인자·승인·결과·상관관계 ID(Correlation ID)를 함께 남기는가, 인자·결과의 비밀·개인정보 마스킹과 로그 접근 통제·보존 기간(Retention Period) → [Security Logging](../../security-fundamentals/security-operations/security-logging.md) |
| 사고 대응 | 에이전트 중지·도구 연결 해제·자격 증명 폐기를 모델의 협조 없이 오케스트레이터·운영 플랫폼에서 실행할 수 있는가, 되돌리기 전에 데이터·색인·메모리·캐시의 오염 범위와 이전 버전의 신뢰성을 확인하는가 → [Incident Response](../../security-fundamentals/security-operations/incident-response.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 보안 규칙을 시스템 지시로만 구현 | 인젝션으로 지시가 무력화되거나 숨겨진 컨텍스트가 노출될 수 있음 | 권한·한도·승인은 코드와 하위 시스템에서 강제 → [Hidden Context Exposure](hidden-context-exposure.md) |
| 인젝션 탐지 분류기를 주 방어로 둠 | 미탐된 인젝션이 모델에 전달되고, 별도 통제가 없으면 후속 공격으로 이어질 수 있음 | 분류기는 보조로 두고 데이터 접근·도구 실행·외부 전송은 모델 밖에서 권한·정책·승인으로 강제 → [Prompt Injection 5.1 예방](prompt-injection.md#51-예방) |
| 모델 출력을 검증 없이 렌더링·실행 | 소비 문맥에 따라 XSS(Cross-Site Scripting)·명령 실행·데이터 반출 등이 발생할 수 있음 | 해석기(Interpreter)별 검증·인코딩, 렌더링 제한, 실행 전 정책 검사 → [Improper Output Handling](improper-output-handling.md) |
| 검색 후 모델에게 권한 판단을 맡김 | 권한 밖 문서 노출 | 검색 전 권한 필터 → [Vector & Embedding Weaknesses](vector-embedding-weaknesses.md) |
| 공용 고권한 계정으로 요청자 권한 검증 없이 도구 실행 | 에이전트가 요청자의 권한을 넘어 행동하는 Confused Deputy 위험 | 요청자 신원과 위임 범위를 하위 시스템에서 검증 → [Excessive Agency](excessive-agency.md) |
| 출처·아티팩트 검증 없이 공개 모델 로드 | 로드 시 악성 코드 실행, 또는 백도어(Backdoor)가 포함된 모델·구성 요소 유입 | 출처·버전·해시 검증으로 무결성 확인, 안전한 직렬화 형식(Serialization Format)으로 역직렬화(Deserialization) 위험 감소(Risk Mitigation), 격리 환경 로드로 실행 영향 제한 → [LLM Supply Chain](llm-supply-chain.md) |
| 지식 저장소 쓰기 권한을 넓게 둠 | 지속적 오염, 틀린 안내 | 쓰기 권한 최소화, 변경 검토·출처 검증, 스냅숏, 색인·캐시·메모리 동기화 → [Data & Model Poisoning](data-model-poisoning.md) |
| 요청 수만 제한 | 비용 폭증 | 요청 수·토큰·계산량·비용을 여러 층으로 제한, 에이전트 상한 → [Unbounded Consumption](unbounded-consumption.md) |
| 검증되지 않은 출력을 영향도 구분 없이 대외 안내·의사결정에 사용 | 오판·분쟁·업무 사고 가능 | 근거·출처 확인, 영향도에 따른 사람 검토·승인 → [Misinformation](misinformation.md) |
| 시험을 한 번만 함 | 비결정적 실패를 놓침 | 반복 측정, 변경 시 회귀 시험(Regression Testing) |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 구성 요소별 통제 위치

| 구성 요소 | 꼭 확인할 강제 통제 | 관련 문서 |
|----------|-------------------|:---:|
| 시스템 지시 | 비밀·보안 규칙이 없음 | [06](hidden-context-exposure.md) |
| 검색·지식 저장소 | 검색 전 권한 필터, 쓰기 권한, 출처 표시, 스냅숏 | [03](sensitive-information-disclosure.md), [05](vector-embedding-weaknesses.md), [08](data-model-poisoning.md) |
| 모델·어댑터 | 출처·해시·서명, 안전한 형식, 재평가 | [07](llm-supply-chain.md), [08](data-model-poisoning.md) |
| 출력 렌더러 | 정제, 자동 요청 제한, CSP | [02](improper-output-handling.md) |
| 도구 | 최소 기능, 도구별 최소 권한(Least Privilege), 정책 검사, 승인 | [04](excessive-agency.md) |
| 하위 시스템 | 요청자 권한 인가, 행 수준 보안 | [03](sensitive-information-disclosure.md), [04](excessive-agency.md) |
| 실행 환경 | 격리, 네트워크 제한, 자격 증명 없음 | [02](improper-output-handling.md), [07](llm-supply-chain.md) |
| 게이트웨이 | 신원별 토큰·비용 한도, 차단 장치 | [09](unbounded-consumption.md) |
| 기록 | 요청 단위 입력·검색 출처·도구 호출(Tool Calling)·출력·승인 | [01](prompt-injection.md)~[10](misinformation.md) |

### 5.2 문서별 핵심 점검 질문

표의 01~10은 이 하위 영역의 문서 번호이며 OWASP 공식 번호가 아니다. OWASP 항목과의 대응은 [1.3 OWASP Top 10 for LLM Applications 2026과 이 지식베이스](README.md#13-owasp-top-10-for-llm-applications-2026과-이-지식베이스)에 있다.

| 지식베이스 문서 | 핵심 점검 질문 |
|------|--------------|
| [01 Prompt Injection](prompt-injection.md) | 인젝션이 성공했다고 가정할 때 도구·출력·전송으로 무엇까지 가능한가? 간접 경로(검색·메일·도구 결과·메모리)까지 시험했는가? |
| [02 Improper Output Handling](improper-output-handling.md) | 모델 출력이 가는 모든 해석기(화면·질의·명령·경로·주소·터미널)에서 그 해석기 기준으로 처리하는가? 자동 이미지·링크 요청이 막혀 있는가? |
| [03 Sensitive Information Disclosure](sensitive-information-disclosure.md) | 모델에게 보여 주기 전에 권한으로 걸렀는가? 로그·피드백·색인·사업자 같은 복사본까지 분류·보존 기준을 따르는가? |
| [04 Excessive Agency](excessive-agency.md) | 도구·권한·자율성이 작업에 필요한 만큼인가? 하위 시스템이 요청자 권한을 확인하는가? |
| [05 Vector & Embedding Weaknesses](vector-embedding-weaknesses.md) | 테넌트·문서 권한 필터가 인증된 신원에 따라 검색 단계에서 서버 측으로 적용되는가? 원시 벡터·유사도 점수의 불필요한 노출을 제한하는가(보조 통제)? 검색 결과의 출처·무결성·최신성을 확인하고, 유사도 검색(Similarity search) 조작과 검색 방해를 시험했는가? |
| [06 Hidden Context Exposure](hidden-context-exposure.md) | 시스템 지시 전체가 공개되어도 피해가 없는가? 보안 규칙이 프롬프트에만 있지 않은가? |
| [07 LLM Supply Chain](llm-supply-chain.md) | 운영 모델·어댑터·데이터셋·패키지의 출처·버전·해시를 목록으로 확인할 수 있는가? 로드 환경이 격리되어 있는가? |
| [08 Data & Model Poisoning](data-model-poisoning.md) | 학습·지식 저장소에 쓸 수 있는 경로와 사람이 통제되는가? 오염 시 되돌릴 버전과 영향 범위를 찾을 계보가 있는가? |
| [09 Unbounded Consumption](unbounded-consumption.md) | 한도가 요청 수·토큰·비용 기준으로 신원별로 걸리는가? 에이전트에 상한과 차단 장치가 있는가? |
| [10 Misinformation](misinformation.md) | 영향이 큰 출력에 근거 표시·인용 확인·사람 확정이 있는가? 에이전트가 행동 전에 원본 시스템에서 재확인하는가? |

## 관련 문서

- 이전: [Misinformation](misinformation.md)
- 위협 모델링: [AI Attack Surface & Threat Model](../fundamentals/ai-attack-surface-threat-model.md)
- 가드레일: [AI Security vs Safety 3.3 LLM 가드레일](../fundamentals/ai-security-vs-safety.md#33-llm-가드레일)
- 웹 점검: [Web & Application Security in Practice](../../security-fundamentals/web-app-security/web-app-security-in-practice.md)
- 점검 방법론: [AI Security Assessment](../ai-security-assessment/README.md)
- 로드맵: [LLM Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP Top 10 for LLM Applications 2026 | 점검 범위와 발견사항 분류 |
| OWASP Top 10 for Agentic Applications | 에이전트 고유 위험의 점검 범위 |
| OWASP AISVS | 검증 요구사항의 역할 |
| MITRE ATLAS | 시험 시나리오의 공격 기법 |

- 그 외 내용은 이 하위 영역 01~10 문서의 대응 방안을 점검 관점으로 재구성한 해설이다.
