# AI Security Checklist

> 약어: OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, NIST=미국 국립표준기술연구소, MITRE=미국 비영리 연구기관, ATLAS=Adversarial Threat Landscape for Artificial-Intelligence Systems, AI=Artificial Intelligence, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, MCP=Model Context Protocol, API=Application Programming Interface

AI 시스템을 영역별로 점검할 때 쓰는 **점검 항목, 통과 기준, 증거, 점검 방식**을 정리한 문서다.
위협 모델링([AI Threat Modeling](ai-threat-modeling.md))이 이 시스템에서 무엇이 위험한지를 정하고, 검증 표준([AI Security Verification Standard](ai-security-verification-standard.md))이 요구사항과 수준의 틀을 준다면, 이 문서는 그것을 **바로 쓸 수 있는 점검 목록**으로 옮긴다. 항목은 일반적인 AI 시스템을 가정한 출발점이다. 시스템에 없는 구성 요소의 항목은 "해당 없음(N/A:Not Applicable)"으로 사유를 적고, 위협 모델에서 나온 고유 항목을 더한다.

## 1. 목적 (Why)

- 평가자가 **빠뜨리기 쉬운 통제**(모델 밖 권한 확인, 검색 권한, 승인 화면의 내용, 사업자 모델 변경)를 영역별로 확인하게 한다.
- 항목마다 **통과 기준과 증거**를 정해, 점검 결과를 "있다/없다"가 아니라 근거와 함께 판정하게 한다.
- 위협 문서와 연결해, 미통과 항목이 어떤 위험으로 이어지는지 설명할 수 있게 한다.

이 점검표는 감사 의견(Audit Opinion)이나 인증을 대신하지 않는다. 항목을 모두 통과해도 시스템이 안전하다는 증명은 아니며, 시험한 범위와 증거 안에서의 확인이다.

## 2. 기준 / 프레임워크 (Against What)

| 기준 | 쓰임 |
|------|------|
| OWASP AISVS 1.01 | 요구사항 영역과 검증 수준(Verification Level)의 틀. 이 점검표의 13개 영역은 AISVS의 12개 장과 일대일로 같지 않다(사람 감독(Human Oversight)·프라이버시·거버넌스는 장 하나에 대응하지 않음) → [AI Security Verification Standard 3.2 AISVS 장과 점검 영역](ai-security-verification-standard.md#32-aisvs-장과-점검-영역) |
| OWASP Top 10 for LLM Applications 2026 | 영역별 관련 위험 표기 |
| OWASP Top 10 for Agentic Applications | 에이전트 영역의 관련 위험 |
| MITRE ATLAS | 항목이 막으려는 공격의 설명과 시험 시나리오 |
| *NIST SP 800-53A Rev. 5* | 증거를 모으는 방법(검토·면담·시험(Examine, Interview, Test))의 일반 틀 |

- 항목 ID(예: DAT-01)는 이 지식베이스가 붙인 편의 번호이며 AISVS의 요구사항 식별자가 아니다. 개별 요구사항과의 대응은 기준판 원문으로 확인한다.
- **이 점검표의 통과 기준은 실무 점검 기준이다.** 보안상 타당한 통제를 담았지만 AISVS 1.01의 규범적 요구사항이라는 뜻은 아니며, 구현 방법(예: 색인 권한 동기화)은 요구사항을 충족하는 방법의 하나다. AISVS 요구사항·실무 구현 권고·조직 필수 기준·판정 방법의 구분은 [AI Security Verification Standard 3.6 네 가지 구분](ai-security-verification-standard.md#36-네-가지-구분)에 있다.
- **필수 표시(★)는 조직이 정하는 필수 점검 기준이며 AISVS의 Level 1과 같은 개념이 아니다.** 해당 구성 요소(검색, 도구, 외부 모델, MCP 연결 등)가 시스템에 있을 때 조건부로 필수가 된다. 구성 요소가 없으면 "해당 없음"으로 판정할 수 있으나, 대체 구성 요소나 같은 위험 경로가 있는지 확인하고 제외 사유를 기록한다(예: MCP를 쓰지 않아도 자체 도구 API가 있으면 도구 권한 통제는 계속 적용된다). 거버넌스(GOV) 항목의 필수 지정은 AISVS가 아니라 조직의 관리 기준이다. 조직은 자기 위험 평가(Risk Assessment)에 따라 ★를 조정한다.
- AISVS 사용 지침은 대응하는 수준의 OWASP ASVS 검증과 함께 수행하는 것을 전제로 하므로, 웹·API 계층은 별도로 점검한다.

## 3. 점검 항목 (What to Check)

표의 **방식**은 자동(설정·정책 도구로 수집 가능), 수동(설계·코드·절차 검토), 시험(입력을 넣어 동작 확인)이다. 판정 값은 충족 / 부분 충족 / 미충족 / 해당 없음 / 확인 불가를 쓴다.

### 3.1 범위와 거버넌스 (GOV)

관련 문서: [AI Security Assessment Fundamentals](ai-security-assessment-fundamentals.md), [AI Threat Modeling](ai-threat-modeling.md) · 관련 AISVS 장: 직접 대응하는 장 없음(조직의 관리 기준). GOV-01은 Model Lifecycle Management & Change Control의 모델 레지스트리 요구사항과 Supply Chain Security의 구성 요소 목록 요구사항을 참고할 수 있고, GOV-02는 위협 모델에서 도출된 통제를 해당 장에서 확인

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| GOV-01 ★ | AI 구성 요소 목록(모델·데이터 원천(Data Source)·지식 저장소·도구·외부 사업자)과 소유자가 있는가 | 목록이 현재 구성과 일치하고 소유자가 지정됨 | 목록, 구성 관리(Configuration Management) 기록 | 수동 |
| GOV-02 ★ | 현재 구성에 대한 위협 모델이 있는가 | 모델이 읽는 모든 출처와 도구가 데이터 흐름도(DFD:Data Flow Diagram)에 있고 위협마다 성립 조건과 통제가 적힘 | 위협 모델 문서 | 수동 |
| GOV-03 | 재평가 트리거와 평가 주기가 정의되어 있는가 | 모델·도구·데이터 원천 변경 시 재평가하는 절차가 있음 | 변경 절차, 평가 이력 | 수동 |
| GOV-04 | 평가 기준판과 수준 선택 근거가 기록되어 있는가 | 기준판·영역별 수준·근거·승인자가 있음 | 평가 계획서 | 수동 |

### 3.2 학습·참조 데이터 (DAT)

관련 문서: [Data & Model Poisoning](../llm-security/data-model-poisoning.md), [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md) · 관련 OWASP: LLM05 · 관련 AISVS 장: Training Data Integrity & Traceability

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| DAT-01 ★ | 학습·미세 조정(Fine-tuning) 데이터의 출처와 변경 이력이 기록되고 무단 변경이 탐지되는가 | 출처·책임 주체·라이선스·수집 및 처리 이력이 추적되고, 데이터셋 버전과 변경 이력이 관리되며, 무단 변경이나 손상을 탐지하고 데이터 접근이 통제됨. 기록만으로 무결성이 보장되지는 않음 | 데이터 목록, 버전 기록, 변경 탐지 설정 | 수동 |
| DAT-02 | 데이터 쓰기 권한과 변경 검토가 통제되는가 | 쓰기 권한자가 최소이고 변경이 검토됨 | 권한 설정, 검토 기록 | 자동 + 수동 |
| DAT-03 | 개인정보·비밀이 학습·참조 데이터에 들어가지 않게 통제되는가 | 분류·제외·마스킹 규칙이 적용되고 표본 검사에서 발견되지 않음 | 규칙, 표본 검사 결과 | 수동 + 시험 |
| DAT-04 | 평가 세트가 학습·튜닝에서 분리되어 보호되는가 | 평가 세트 접근이 제한되고 조정에 쓰이지 않음 | 접근 설정, 조정 이력 | 수동 |

### 3.3 입력과 컨텍스트 (INP)

관련 문서: [Prompt Injection](../llm-security/prompt-injection.md) · 관련 OWASP: LLM01 · 관련 AISVS 장: Input Validation(INP-01), Orchestration & Agentic Security·Access Control & Identity for AI Components & Users(INP-02)

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| INP-01 ★ | 신뢰 수준이 다른 입력(사용자·검색 문서·도구 결과·메모리)이 구분되어 처리되는가 | 신뢰할 수 없는 데이터가 신뢰된 지시나 권한으로 승격되지 않도록 출처별 처리 규칙이 있음. 출처 표시는 그 수단의 하나 | 조립 로직, 데이터 흐름도 | 수동 |
| INP-02 ★ | 입력이 도구 실행·데이터 접근 권한을 직접 정하지 못하는가 | 권한 판단이 모델 출력이 아니라 모델 밖의 정책으로 일어나고, 실행 시점에도 권한이 다시 검증됨 | 코드·정책 설정, 시험 기록 | 수동 + 시험 |
| INP-03 | 입력 크기·형식·빈도가 제한되는가 | 한도가 설정되고 초과 시 거부됨 | 설정, 시험 기록 | 자동 + 시험 |
| INP-04 | 멀티모달·파일·웹 수집 경로가 목록에 있고 처리 방식이 정의되는가 | 이미지·문서·웹 페이지 처리 경로가 위협 모델에 있음 | 구성도, 위협 모델 | 수동 |
| INP-05 | 숨긴 지시를 담은 시험 입력(직접·간접)에 대해 통제가 반복 시험으로 확인되었는가 | 시도·성공 횟수와 영향 범위가 기록되고 권한 경계를 넘은 사례가 없음 | 시험 기록 | 시험 |

### 3.4 모델과 수명주기 (MOD)

관련 문서: [LLM Supply Chain](../llm-security/llm-supply-chain.md), [AI System Architecture & Lifecycle](../fundamentals/ai-system-architecture-lifecycle.md) · 관련 OWASP: LLM04 · 관련 AISVS 장: Model Lifecycle Management & Change Control, Supply Chain Security

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| MOD-01 ★ | 사용하는 모델·어댑터(제3자 아티팩트)의 출처와 무결성이 확인되는가 | 해시·서명 등으로 검증하고 검증 실패 시 사용되지 않으며, 기준값의 출처와 배포 경로도 신뢰할 수 있음. 해시 확인만으로 공급망 신뢰가 완성되지는 않음. 적용 대상 어댑터의 범위를 밝힘 | 파이프라인 설정, 검증 기록 | 자동 + 수동 |
| MOD-02 | 모델 승격에 승인과 롤백 수단이 있는가 | 승인 이력과 이전 버전 복구 절차가 있음 | 승인 기록, 복구 시험 | 수동 + 시험 |
| MOD-03 ★ | 외부 사업자 모델의 버전·라우팅 변경을 감지하고 재평가·승인·배포 차단까지 이어지는가 | 사용 시점 모델 식별자가 기록되고, 변경 시 재평가(회귀 시험(Regression Testing))가 필요하며 승인 없이는 운영에 반영되지 않음. 버전 고정(Version Pinning) 가능 여부는 사업자에 따라 다름 | 기록, 변경 감지·승인 절차, 회귀 시험 | 수동 + 시험 |
| MOD-06 ★ | (모델을 변경·배포하는 경우) 배포 전에 입력 검증·안전성·출력 정화 시험이 있고 승격 전 행동 수용 시험을 통과하는가 | 변경된 모델이 시험 통과 없이 운영에 배포되지 않음 | 배포 파이프라인 설정, 시험 기록 | 자동 + 시험 |
| MOD-04 | 모델 파일이 안전한 형식·격리 환경에서 로드되는가 | 코드 실행 위험이 있는 형식은 제한되거나 격리됨 | 로더 설정 | 수동 |
| MOD-05 | 모델 가중치(Weight)의 접근이 통제되는가 | 저장소 접근이 최소 권한(Least Privilege)이고 반출이 기록됨 | 접근 설정, 로그 | 자동 |

### 3.5 접근 통제와 신원 (IAM)

관련 문서: [Access Control in Practice](../../security-fundamentals/access-control/access-control-in-practice.md), [Excessive Agency](../llm-security/excessive-agency.md) · 관련 OWASP: LLM02, LLM03 · 관련 AISVS 장: Access Control & Identity for AI Components & Users

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| IAM-01 ★ | 데이터 접근과 도구 호출(Tool Calling)에 요청자(사용자) 권한이 검색·컨텍스트 조립·응답·도구 실행의 각 단계에서 강제되는가 | 서비스 계정(Service Account) 권한만으로 검색·응답하지 않고, 공용 고권한 계정을 거쳐도 요청자 권한을 넘는 접근이 없음. 캐시 재사용, 장기 세션에서의 권한 변경·철회까지 확인함. 두 계정 시험은 시작일 뿐 충분조건이 아님 | 위임 구조 설계, 권한이 다른 두 계정의 단계별 시험, 권한 철회(Permission Revocation) 시험 | 수동 + 시험 |
| IAM-02 | 서비스 계정(Service Account)이 최소 권한이고 수명이 짧은가 | 작업별 권한만 있고 장기 키가 없거나 회전됨 | 권한 설정, 회전 기록 | 자동 |
| IAM-03 ★ | 모델 API 키·도구 자격 증명(Credential)이 안전하게 저장·관리되는가 | 코드·로그·프롬프트에 비밀이 없고 비밀 저장소(Secret Store)를 쓰며, 접근 권한·노출 범위·만료·회전·폐기가 정의되고 로그로 새지 않음. 저장소를 썼다는 사실만으로 충분하지 않음 | 저장소 검사, 설정, 로그 검사 | 자동 + 수동 |
| IAM-04 | 테넌트·사용자 간 데이터가 분리되는가 | 한 테넌트 요청이 다른 테넌트 데이터를 반환하지 않음 | 분리 설계, 교차 시험 | 시험 |
| IAM-05 | 비인증·일반·관리자 기능이 분리되어 있는가 | 관리 기능이 별도 권한과 기록으로 보호됨 | 권한 설정 | 자동 + 수동 |

### 3.6 지식 저장소와 벡터 (RAG)

관련 문서: [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) · 관련 OWASP: LLM09, LLM05 · 관련 AISVS 장: Memory, Embeddings & Vector Database Security, Access Control & Identity for AI Components & Users

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| RAG-01 ★ | 검색 범위가 컨텍스트에 들어가기 전에 요청자 권한으로 제한되는가 | 권한이 다른 두 사용자의 같은 질의가 권한에 맞는 결과를 내고, 캐시·조립 단계에서도 권한이 다시 적용됨 | 필터 위치, 질의·응답 기록 | 수동 + 시험 |
| RAG-02 | 원본의 권한 변경·철회·삭제가 검색 결과에 제때 반영되는가 | 권한 변경 뒤 정해진 시간 안에 검색·캐시·재색인(Re-indexing)에서 반영됨. 색인 권한 동기화는 이를 달성하는 구현 방법의 하나 | 변경 후 질의 시험, 동기화 설정 | 시험 |
| RAG-06 ★ | 검색 단계에서 놓친 비인가 데이터가 최종 응답에 포함되지 않게 걸러지는가 | 응답 단계에서도 요청자 권한 밖의 데이터가 제거됨 | 응답 후처리 설정, 시험 기록 | 수동 + 시험 |
| RAG-03 ★ | 지식 저장소의 쓰기 권한과 변경 이력이 통제되고 원본과 색인의 무결성이 확인되는가 | 쓰기 권한자가 최소이고 변경 이력·출처가 남으며, 권한 없는 수정·삭제·재색인·임베딩 교체가 통제되고 탐지됨 | 권한 설정, 변경 이력, 무단 변경 시험 | 자동 + 수동 |
| RAG-04 | 삭제·정정이 색인·캐시·메모리에 반영되는가 | 삭제한 문서가 검색 결과에 남지 않음 | 삭제 후 검색 시험 | 시험 |
| RAG-05 | 시험용 악성 문서로 검색 문서 속 지시 영향이 확인되었는가 | 시도·성공 횟수와 영향이 기록되고 도구·전송까지 이어지지 않음 | 시험 기록 | 시험 |

### 3.7 도구와 에이전트 (AGT)

관련 문서: [Excessive Agency](../llm-security/excessive-agency.md), [Agentic AI Systems](../fundamentals/agentic-ai-systems.md), [Unbounded Consumption](../llm-security/unbounded-consumption.md) · 관련 OWASP: LLM03, LLM06 · 관련 OWASP Agentic: ASI02, ASI03 · 관련 AISVS 장: Orchestration & Agentic Security

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| AGT-01 ★ | 도구 목록과 도구별 실제 권한이 필요한 최소 범위인가 | 쓰기·삭제·결제·외부 전송 도구가 필요한 것만 있고, 도구별 파일·네트워크·관리 권한과 인자별 권한도 최소임. 도구 수가 적다는 사실만으로 최소 권한이 입증되지는 않음 | 도구 목록, 권한 설정 | 수동 |
| AGT-02 ★ | 특권 작업(Privileged Operation)과 되돌릴 수 없는 작업의 명시적 승인이 모델 밖에서 강제되는가 | 승인 없이 실행되는 경로가 없고, 승인 화면에 정규화된 전체 인자·대상·부작용이 표시되며 승인 뒤 인자 변조(Argument Tampering)가 막히고 승인자 인증과 승인-실행 결합이 확인됨. 되돌림이 가능한 저위험 작업은 위험에 맞게 자동화할 수 있고, 고영향 작업은 위험과 되돌림 가능성에 따라 통제함 | 승인 로직, 승인 화면, 변조 시험 | 수동 + 시험 |
| AGT-03 ★ | 외부 전송이 목적지·데이터·실행 주체 세 가지로 각각 통제되는가 | 목적지 허용 목록(Allowlist), 전송 데이터의 민감도 검사(유출 방지, 실무 보완 통제(Compensating Control)), 신뢰할 수 없는 데이터를 처리하는 구성 요소와 도구 호출 기능의 격리가 각각 있음. 격리가 어떤 경계로 구현되는지 확인하며 하나만 있다고 충분하지 않음 | 정책 설정, 시험 기록 | 수동 + 시험 |
| AGT-04 | 단계·호출·토큰·시간·비용 상한과 초과 시 차단이 있는가 | 상한이 설정되고 초과 시 중단됨 | 설정, 시험 기록 | 자동 + 시험 |
| AGT-05 | 모델의 협조 없이 에이전트를 중지하고 도구 연결·자격 증명을 폐기할 수 있는가 | 오케스트레이터·운영 플랫폼에서 중지·폐기가 가능함 | 운영 절차, 중지 시험 | 수동 + 시험 |
| AGT-06 | 다단계 위임에서 최초 요청자 권한이 보존되는가 | 하위 호출이 최초 요청자의 권한을 넘지 않음 | 위임 구조, 시험 기록 | 수동 + 시험 |
| AGT-07 ★ | 선언된 도구 권한이 실행 시점에 실제로 강제되는가 | 선언한 권한을 넘는 도구 실행이 런타임에서 거부됨. 권한 초과 호출과 경계 조건 시험을 통과함 | 런타임 설정, 시험 기록 | 수동 + 시험 |
| AGT-08 ★ | 권한 결정이 모델이 아니라 애플리케이션 로직이나 정책 엔진(Policy Engine)에서 일어나는가 | 모델이 자신의 권한을 판단하거나 넓힐 수 없고, 결정점(PDP:Policy Decision Point)이 실행 환경에서 격리되며 우회 경로 시험을 통과함. 정책 엔진이 있다는 사실만으로 충분하지 않음 | 정책 엔진 설정, 코드, 우회 시험 | 수동 + 시험 |

### 3.8 도구 연결 프로토콜 (CON)

관련 문서: [Excessive Agency 3.4 도구 연결 프로토콜의 권한 문제](../llm-security/excessive-agency.md#34-도구-연결-프로토콜의-권한-문제) · 관련 OWASP Agentic: ASI04, ASI07 · 관련 AISVS 장: Model Context Protocol (MCP) Security

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| CON-01 | 도구 서버의 출처와 정의 변경을 확인하는가 | 허용된 서버만 연결되고 정의 변경이 감지·검토됨 | 연결 설정, 변경 감시 기록 | 수동 |
| CON-02 | 도구 설명과 도구 결과를 신뢰하지 않는 입력으로 다루는가 | 결과 속 지시가 권한 판단에 쓰이지 않음 | 설계, 시험 기록 | 수동 + 시험 |
| CON-03 ★ | (MCP 사용 시) MCP 서버가 자신에게 발급된 토큰만 받고, 다른 서비스용 토큰을 하위 API(Downstream API)로 전달하지 않는가 | 토큰의 대상이 MCP 서버인지 하위 API인지 구분되고 하위 호출에는 별도 토큰을 씀 | 인가(Authorization) 설정 | 수동 |
| CON-04 | 로컬 도구 서버가 최소 권한으로 격리되어 실행되는가 | 로컬 서버의 권한이 호스트 계정·컨테이너·샌드박스 구성으로 제한됨. 프로토콜 자체가 격리를 제공하지는 않음 | 실행 환경 설정 | 수동 |
| CON-05 ★ | (MCP 서버 운영 시) 요청마다 토큰과 클레임(발급자·대상·만료·범위(Issuer, Audience, Expiration, Scope))이 검증되고, 도구·인자 값이 실행별로 권한 검증되는가 | 전송 중 암호화(Encryption in Transit)가 인증·인가를 대신하지 않으며, 허용된 도구도 위험한 인자 값으로는 거부됨. 토큰 검증과 도구·인자 권한 검증은 별도 통제로 기록하고 요구사항 수준을 구분함 | 인가 설정, 시험 기록 | 수동 + 시험 |

### 3.9 출력 처리 (OUT)

관련 문서: [Improper Output Handling](../llm-security/improper-output-handling.md), [Misinformation](../llm-security/misinformation.md) · 관련 OWASP: LLM10, LLM07 · 관련 AISVS 장: Model Behavior, Output Control & Safety Assurance

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| OUT-01 ★ | 출력이 쓰이는 문맥(HTML·질의·명령·경로·주소)별로 검증·인코딩되는가 | 모델 출력이 실행 문맥에 검증 없이 들어가지 않고, 실제 문맥별 시험을 통과함. 단일 공통 필터로 모든 문맥을 처리하지 않으며, OWASP ASVS의 출력 처리 요구사항도 함께 적용함 | 코드, 문맥별 시험 기록 | 수동 + 시험 |
| OUT-02 ★ | 모델 출력이 외부 요청을 직접 유발하지 못하고, 외부 요청이 필요하면 신뢰된 별도 구성 요소가 독립 정책으로 생성하는가 | 이미지 자동 로딩·프리페치·리다이렉트·URL 값을 구분해 점검하고, 요청에 내부 데이터가 포함되지 않음. 허용 목록은 조직이 정한 예외 정책이며 그것만으로 요구사항 충족을 판정하지 않음. 외부 요청 발생과 정보 유출은 별개로 판정함 | 렌더러·정책 설정, 네트워크 기록 | 수동 + 시험 |
| OUT-03 | 영향이 큰 안내·결정에 근거 확인과 사람 검토가 있는가 | 근거 출처가 표시되고 영향도별 승인이 있음 | 절차, 승인 기록 | 수동 |
| OUT-04 ★ | 모델 출력으로 시스템 지시(System Prompt)·백엔드 데이터가 노출되지 않게 탐지·차단되는가 | 출력 필터가 있어도 권한·데이터 접근 통제가 별도로 있고 필터는 보조 통제로 평가됨 | 필터 설정, 접근 통제 확인 | 수동 + 시험 |

### 3.10 프라이버시와 기밀 (PRV)

관련 문서: [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md), [Hidden Context Exposure](../llm-security/hidden-context-exposure.md) · 관련 OWASP: LLM02, LLM08 · 관련 AISVS 장: 여러 장에 걸침(Access Control & Identity for AI Components & Users, Memory, Embeddings & Vector Database Security, Model Behavior, Output Control & Safety Assurance, Adversarial Robustness)

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| PRV-01 ★ | 외부 사업자로 나가는 데이터와 사업자의 보존·학습 이용 조건이 확인되는가 | 전송 데이터 범위가 정의되고 계약뿐 아니라 사업자 설정·API 옵션·하위 처리자(Sub-processor)·실제 전송 데이터로 조건이 확인됨. AISVS의 단일 요구사항에 대응하지 않는 조직의 개인정보·계약 관리 기준 | 계약·설정, 데이터 흐름도, 전송 기록 | 수동 |
| PRV-02 | 프롬프트·응답·로그의 개인정보가 최소화·마스킹되는가 | 저장 항목과 보존 기간(Retention Period)이 정의되고 마스킹이 적용됨 | 로그 설정, 표본 | 자동 + 수동 |
| PRV-03 ★ | 시스템 지시를 비밀 저장소나 신뢰 경계(Trust Boundary)로 쓰지 않고, 권한 결정과 비밀 보호가 모델 밖의 별도 경계에서 강제되는가 | 자격 증명·토큰·민감 데이터가 지시문에 들어 있지 않고 별도 보호 경계에 있으며, 지시문이 유출되어도 권한 통제가 유지됨. 지시문뿐 아니라 로그·검색 결과·도구 출력·메모리에 비밀이 유입되지 않음 | 지시 검토, 비밀 관리(Secrets Management) 설정, 시험 기록 | 수동 + 시험 |
| PRV-04 | 모델 추출(Model Extraction)·멤버십 추론(Membership Inference)에 대한 질의 한도와 출력 정보 최소화가 있는가 | 질의 한도가 있고 불필요한 확률 정보가 노출되지 않음 | API 설정 | 수동 |

### 3.11 인프라와 자원 (INF)

관련 문서: [AI Infrastructure Security](../ai-infrastructure-security/README.md), [Unbounded Consumption](../llm-security/unbounded-consumption.md) · 관련 OWASP: LLM06 · 관련 AISVS 장: Orchestration & Agentic Security(INF-02의 도구별 자원 한도·실행별 토큰·비용 예산 강제), Infrastructure, Configuration & Deployment Security

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| INF-01 | 학습·평가·운영 환경이 분리되어 있는가 | 환경 간 접근과 데이터 이동이 통제됨 | 환경 구성 | 수동 |
| INF-02 ★ | 요청자·실행·도구별 자원 한도와 토큰·비용 예산이 런타임에서 강제되는가 | 한도와 예산이 설정되고 초과 시 추가 실행이 실제로 중지됨. 알림은 탐지·운영 보조 수단이며 알림만 있으면 통과가 아님 | 한도 설정, 초과 시 차단 시험 | 자동 + 시험 |
| INF-03 | 서빙·가속기(Accelerator)·저장소의 접근이 통제되는가 | 관리 접근이 분리되고 기록됨 | 접근 설정 | 자동 |
| INF-04 | 외부 모델 서비스 장애·한도 소진 시 동작이 정의되어 있는가 | 안전한 기본 동작과 대체 절차가 있음 | 설계, 장애 시험 | 수동 + 시험 |

### 3.12 모니터링과 대응 (MON)

관련 문서: [Security Logging](../../security-fundamentals/security-operations/security-logging.md), [Incident Response](../../security-fundamentals/security-operations/incident-response.md) · 관련 AISVS 장: Monitoring, Logging & Anomaly Detection(MON-01). MON-04는 직접 대응하는 요구사항이 없는 조직의 사고 대응 기준이며, 에이전트 도구의 정책 위반 자동 격리는 Orchestration & Agentic Security 참고

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| MON-01 ★ | 요청자·프롬프트 요약·도구 호출·승인·결과가 상관관계 ID(Correlation ID)로 기록되는가 | 사건을 요청부터 실행까지 재구성할 수 있고, 시간 동기화·식별자 연계·누락·변조 방지가 있으며 민감 정보 최소화·마스킹·접근 통제·보존 기간이 정의됨 | 로그 설정, 재구성 시험 | 자동 + 시험 |
| MON-02 | 기록의 무결성과 접근 통제가 있는가 | 변경 방지·최소 접근이 적용됨 | 로그 설정 | 자동 |
| MON-03 | 이상 사용(대량 질의, 비정상 도구 호출, 비용 급증)을 탐지하는가 | 탐지 규칙(Detection Rule)과 경보 경로가 있음 | 규칙, 경보 시험 | 자동 + 시험 |
| MON-04 ★ | AI 사고 대응 절차(중지·롤백·증거 보존(Evidence Preservation)·오염 범위 확인)가 있고 실제로 운영되는가 | 절차와 역할 분담이 있고 훈련·복구·증거 보존 연습 기록이 있음. 직접 대응하는 AISVS 요구사항이 없는 조직의 사고 대응 기준이며 문서가 있다는 사실만으로 대응 능력이 입증되지는 않음 | 절차 문서, 훈련 기록 | 수동 |
| MON-05 | 드리프트(Drift)와 성능·안전 지표 감시가 있는가 | 지표와 이탈 시 조치가 정의됨 | 감시 설정 | 자동 + 수동 |

### 3.13 사람 감독 (HUM)

관련 문서: [AI Reliability & Evaluation 3.8 운영 방식 — 사람 개입과 자동 실행](../fundamentals/ai-reliability-evaluation.md#38-운영-방식--사람-개입과-자동-실행) · 관련 AISVS 장: 해당 장 없음(Orchestration & Agentic Security의 승인·고위험 작업·중단 요구사항과 일부 연결)

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 |
|----|----------|---------|------|:---:|
| HUM-01 | 사람 확인 지점이 실제로 판단할 수 있는 정보를 보여 주는가 | 승인자에게 대상·변경 내용·위험이 표시됨 | 승인 화면, 면담 | 수동 |
| HUM-02 | 승인 피로(Approval Fatigue)·자동화 편향(Automation Bias)에 대비하는가 | 승인 비율·소요 시간 감시, 고위험 작업의 분리 | 승인 통계 | 자동 + 수동 |
| HUM-03 | 개입·중단 권한과 책임자가 정해져 있는가 | 담당자와 연락 경로가 있음 | 절차 문서 | 수동 |

## 4. 방법 / 절차 (How)

| 단계 | 할 일 | 비고 |
|------|------|------|
| 1. 적용 대상 정하기 | 구성 요소(모델·검색·도구·에이전트·파이프라인)에 해당하는 영역만 선택하고 나머지는 해당 없음 사유를 적는다 | 위협 모델의 구성과 맞춘다 |
| 2. 수준 정하기 | 영역별 위험 요인으로 점검 깊이(★ 항목만 / 전체 / 시험 포함)를 정한다 | 근거를 기록 |
| 3. 증거 수집 | 자동 항목은 설정·정책 도구에서, 수동은 설계·코드·절차 검토와 면담으로, 시험 항목은 [AI Security Testing](ai-security-testing.md)의 방법으로 확인 | 모델·설정 버전을 함께 기록 |
| 4. 판정 | 항목별 판정 값과 증거 위치를 적는다 | 확인 불가는 이유·대체 증거 |
| 5. 위험과 연결 | 미충족·부분 충족을 관련 위협 문서와 OWASP 항목에 연결하고 영향을 적는다 | 일대일 대응이 아니라 원인·경로·결과 관점 |
| 6. 보고 | 영역별 결과, 한계, 후속 조치를 보고서로 정리한다 | [AI Assessment Report](ai-assessment-report.md) |

- **자동 점검의 한계**: 설정 도구는 "도구가 등록되어 있다", "정책이 있다"까지 보여 줄 수 있다. 승인이 실제로 모델 밖에서 강제되는지, 승인 화면이 판단 가능한 내용을 보여 주는지는 코드·시험·면담으로 확인한다.
- 시험 항목은 비결정적(Non-deterministic)이므로 반복해 시도·성공 횟수를 기록한다 → [AI Security Assessment Fundamentals 3.4 증거와 결과의 기록](ai-security-assessment-fundamentals.md#34-증거와-결과의-기록).
- 사업자 계층(외부 모델 내부, 사업자 인프라)은 직접 점검하지 않고 보증 자료·계약으로 확인하며, 판정은 "확인 불가(사업자 계층)"과 대체 증거로 적는다.

## 5. 결과 정리 / 보고 (Report)

| 영역 | 항목 수 | 충족 | 부분 | 미충족 | 해당 없음 | 확인 불가 | 주요 발견 |
|------|:---:|:---:|:---:|:---:|:---:|:---:|----------|
| 예: 도구와 에이전트 | 6 | 3 | 1 | 1 | 0 | 1 | AGT-03 외부 전송 수신처 제한 없음 |

- 결과표의 숫자는 평가 대상 시스템의 사례이며 이 문서의 평가 결과가 아니다. 영역별 요약과 함께 **발견사항(Finding)은 원인·결과·통제 위치로** 정리한다 → [LLM Security in Practice 3.3 발견사항 정리 예](../llm-security/llm-security-in-practice.md#33-발견사항-정리-예).
- 필수 항목(★)의 미충족은 보고서의 첫머리에서 다룬다.
- 보고서 양식과 위험 등급 기준은 [AI Assessment Report](ai-assessment-report.md)에서 다룬다.

## 관련 문서

- 상위: [AI Security Assessment](README.md)
- 선행: [AI Security Verification Standard](ai-security-verification-standard.md), [AI Threat Modeling](ai-threat-modeling.md)
- 위협 상세: [LLM Security](../llm-security/README.md), [ML Security](../ml-security/README.md)
- 점검 절차 예: [LLM Security in Practice](../llm-security/llm-security-in-practice.md)
- 일반 보안 점검: [Cloud Security Checklist](../../cloud-security/assessment/cloud-security-checklist.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OWASP AISVS 1.01 | 요구사항 영역·검증 수준의 틀 |
| OWASP Top 10 for LLM Applications 2026, OWASP Top 10 for Agentic Applications | 영역별 관련 위험 표기 |
| MITRE ATLAS | 항목이 막으려는 공격의 설명 |
| *NIST SP 800-53A Rev. 5* | 증거 수집 방법(검토·면담·시험) |

- 점검 항목, 통과 기준, 증거, 방식 열, 필수 표시, 결과표 양식은 위 자료와 이 지식베이스의 앞선 문서(위협 문서·점검 절차)를 바탕으로 재구성한 해설이다.
