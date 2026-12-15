# Model & Data Asset Protection

> 약어: AI=Artificial Intelligence, LLM=Large Language Model, KMS=Key Management Service, HSM=Hardware Security Module, KEK=Key Encryption Key, DEK=Data Encryption Key, TLS=Transport Layer Security, TEE=Trusted Execution Environment, DLP=Data Loss Prevention, RAG=Retrieval-Augmented Generation, NIST=미국 국립표준기술연구소, SP=Special Publication, OWASP=Open Worldwide Application Security Project, AISVS=Artificial Intelligence Security Verification Standard, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ISO=국제표준화기구, IEC=국제전기기술위원회

**모델 가중치(Weight)와 학습·참조 데이터**를 기밀성(Confidentiality)·무결성(Integrity)·가용성(Availability) 관점에서 어떻게 보호하는지 설명하는 문서다. 암호화·키 관리·비밀 관리(Secrets Management)의 일반 개념은 [Key Management](../../security-fundamentals/cryptography/key-management.md)와 [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md)에, 외부 모델·데이터셋의 변조·위장 **공격**은 [LLM Supply Chain](../llm-security/llm-supply-chain.md)에, 질의로 모델을 복제하는 **공격**은 [Unbounded Consumption](../llm-security/unbounded-consumption.md)과 [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md)에 있다. 이 문서는 그 위에서 **저장소·키·접근 통제(Access Control)·서명·삭제 같은 자산 보호 통제**를 AI 자산에 적용하는 방법을 다룬다. 개요 지도는 [AI Infrastructure Security](README.md)에 있다.

## 1. 개요 (What)

AI 시스템의 자산은 소스 코드만이 아니다. **모델 가중치(Weights), 체크포인트, 어댑터, 데이터셋, 임베딩·벡터 색인(Vector Index), 프롬프트·시스템 지시(System Instruction), 평가 세트(Evaluation Set), 자격 증명(Credential)**이 모두 보호 대상이다. 이 자산들은 비용이 많이 들고(학습에 쓰인 가속기 시간, 수집·정제한 데이터), 복제하기 쉬우며(파일 하나), 동작을 직접 결정한다(변조되면 모델의 행동이 바뀐다).

비유하면 **은행 금고와 귀중품 관리**다. 귀중품의 목록을 만들고, 금고에 넣고(암호화), 열쇠를 따로 관리하고(키 관리), 출입을 기록하고(접근 로그), 봉인이 뜯겼는지 확인하고(무결성), 폐기할 때는 흔적이 남지 않게 한다. 금고가 튼튼해도 열쇠를 관리하지 않거나 사본이 방치되면 소용이 없다.

| 질문 | 절 |
|------|:---:|
| 보호할 AI 자산은 무엇이고 무엇을 지켜야 하는가? | [2.1](#21-ai-자산과-보호-속성) |
| 어떻게 목록과 분류를 만드는가? | [3.1](#31-자산-목록과-분류) |
| 누가 접근할 수 있게 하는가? | [3.2](#32-접근-통제) |
| 암호화와 키는 어떻게 관리하는가? | [3.3](#33-암호화와-키-관리) |
| 비밀과 자격 증명은 어떻게 관리하는가? | [3.4](#34-비밀-관리) |
| 변조는 어떻게 막고 확인하는가? | [3.5](#35-무결성-서명과-불변성) |
| 유출은 어떻게 억제하고 추적하는가? | [3.6](#36-유출-억제와-추적) |
| 백업과 삭제는 어떻게 하는가? | [3.7](#37-백업복구와-삭제) |
| 조직 밖에 배포된 모델은? | [3.8](#38-엣지와-조직-밖-배포) |

## 2. 배경 / 원리 (Why & How)

### 2.1 AI 자산과 보호 속성

| 자산 | 설명 | 주된 위험(조건부) |
|------|------|-----------------|
| 모델 가중치·체크포인트 | 학습으로 얻은 파라미터, 학습 중 저장본, 옵티마이저 상태 | 유출(지식재산 손실), 변조(동작 변경), 손실 |
| 어댑터·미세 조정(Fine-tuning) 산출물 | 기반 모델에 덧붙이는 가중치 | 변조, 출처 불명 |
| 데이터셋(원천·가공·라벨) | 학습·평가·참조용 데이터 | 유출(개인정보·기밀), 변조(오염), 삭제·손실 |
| 임베딩·벡터 색인 | 문서를 수치로 바꾼 표현과 색인 | 검색 시 접근 권한 필터 누락 같은 구현 문제, 그리고 조건에 따른 원문 일부 복원(Embedding Inversion) 가능성(서로 다른 두 위험) → [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 프롬프트·시스템 지시 | 동작을 정하는 지시문 | 노출, 변조 → [Hidden Context Exposure](../llm-security/hidden-context-exposure.md) |
| 평가 세트 | 회귀·보안 평가용 데이터 | 유출(학습에 섞임), 변조 |
| 실험·학습 기록 | 설정·결과·로그 | 민감 정보·비밀 포함 |
| 키·자격 증명 | 암호화 키, 토큰, API 키 | 탈취, 방치 |

- **기밀성**(가중치·민감 데이터가 새지 않음), **무결성**(자산이 몰래 바뀌지 않음), **가용성**(필요할 때 복구할 수 있음)을 함께 본다. 가중치는 유출되면 복제·재배포되고, 변조되면 모든 사용자에게 영향을 주며, 손실되면 재학습 비용이 크다.
- 파생물(체크포인트, 임베딩, 캐시)은 원본의 **민감도와 제약을 이어받을 수 있다.** 다만 법적·계약상 지위가 모든 파생물에 자동으로 같게 적용되지는 않으므로 재식별(Re-identification) 가능성·정보 노출 위험·계약상 지위를 별도로 평가한다 → [AI Data, Privacy & IP Governance 3.3 파생 데이터와 규제 오염](../ai-governance/ai-data-privacy-ip-governance.md#33-파생-데이터와-규제-오염).

### 2.2 자산의 상태와 보호 지점

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["저장<br>저장소·디스크"] --> B["전송<br>네트워크"]
    B --> C["사용 중<br>학습·서빙 메모리"]
    C --> D["백업·복제<br>보관"]
    D --> E["폐기<br>삭제·파기"]
    K["키 관리<br>생성·회전·파기"] --- A
    K --- B
    K --- D
    L["접근 통제·로그"] --- A
    L --- C
```

텍스트 설명: 자산은 저장소에 놓이고, 네트워크로 전송되고, 학습·서빙 메모리에서 사용 중이며, 백업·복제되다가, 마지막에 폐기된다. 키 관리는 저장·전송·백업에 걸쳐 암호화를 가능하게 하고, 접근 통제와 로그는 저장과 사용 중에 걸친다. 사용 중인 상태는 암호화가 풀린 평문으로 메모리에 있는 경우가 많아 별도의 접근 통제나 하드웨어 기반 보호가 필요하다. 이 그림은 이 지식베이스가 정리한 **개념 모델**이다.

- **저장·전송·사용 중**의 세 상태에서 보호가 다르다. 저장·전송은 암호화로 비교적 잘 다룬다. 사용 중은 서빙·학습 프로세스가 가중치를 복호화해 메모리에 올리므로 그 호스트에 접근하는 사람과 프로세스가 곧 접근자다 → [Data Lifecycle & States](../../security-fundamentals/asset-data-security/data-lifecycle-states.md).
- 단계가 바뀔 때 보호가 끊기기 쉽다. 학습 저장소에서 서빙으로, 운영에서 백업으로 옮길 때 암호화·접근 통제·라벨이 함께 넘어가는지 본다.

## 3. 상세 (Details)

### 3.1 자산 목록과 분류

| 항목 | 내용 |
|------|------|
| 목록 | 모델(버전별), 데이터셋(버전별), 색인, 프롬프트·지시, 평가 세트, 키·자격 증명을 소유자·위치·용도와 함께 기록 |
| 소유자 | 자산마다 책임자(데이터 소유자(Data Owner), 모델 소유자)를 지정 → [AI Governance Fundamentals 3.3 조직 역할과 책임](../ai-governance/ai-governance-fundamentals.md#33-조직-역할과-책임) |
| 분류 | 데이터 분류 라벨을 모델·색인·파생물에도 적용 → [Data Classification & Handling](../../security-fundamentals/asset-data-security/data-classification.md) |
| 상속 | 민감 데이터로 학습한 모델·체크포인트·임베딩은 원본의 등급 이상으로 다룸 |
| 위치 | 사본·백업·캐시·개발자 로컬 사본의 위치 파악 |

- 목록에 없는 사본(개발자 노트북의 체크포인트, 방치된 객체 저장소, 오래된 백업)이 흔한 유출 경로다. 위치를 주기적으로 탐색한다.
- 자산 목록(Asset Inventory)은 [AI Third-Party & Supply Chain Governance 3.3 구성요소 목록](../ai-governance/ai-third-party-supply-chain-governance.md#33-구성요소-목록)의 구성요소 목록과 연결해 관리한다.

### 3.2 접근 통제

| 통제 | 내용 |
|------|------|
| 최소 권한(Least Privilege) | 자산별·환경별로 필요한 사람·서비스에게만 읽기 권한 |
| 권한 분리 | 읽기·쓰기·삭제·승급 권한을 분리, 관리자가 모든 자산을 볼 수 있는 구조 지양 |
| 서비스 접근 | 사람 계정이 아닌 워크로드 신원으로 접근하고 작업별 단기 자격(Short-lived Credential) → [AI Workload Identity & Access](ai-workload-identity-access.md) |
| 관리자 권한자 범위 | 플랫폼 관리자가 가중치·데이터에 접근할 수 있는지, 있다면 어떤 승인으로 하는지 정의 |
| 네트워크 제한 | 자산 저장소를 필요한 영역에서만 접근되게 분리 → [Cloud Network Controls](../../cloud-security/network-security/cloud-network-controls.md) |
| 외부 공유 | 협력사·공개 공유는 승인된 경로·기간·범위로 제한, 공개 설정 점검 → [Cloud Storage Security](../../cloud-security/data-protection/cloud-storage-security.md) |
| 개발자 로컬 사본 | 가중치·민감 데이터의 로컬 내려받기를 제한하거나 통제 |
| 접근 로그 | 읽기·다운로드·삭제·권한 변경을 기록하고 이상 접근을 탐지 |

- 가중치와 민감 데이터에 접근할 수 있는 사람은 **운영자·관리자·개발자** 중에서 의외로 넓어지기 쉽다. 정기적인 접근 검토(Access Review)로 권한을 줄인다 → [Least Privilege](../../security-fundamentals/access-control/least-privilege.md).
- 대량 다운로드, 평소와 다른 위치·시간의 접근, 새 계정의 대형 파일 반출은 탐지 대상이다 → [AI Telemetry, Detection & Posture](ai-telemetry-detection-posture.md).
- 모델 저장소(Model Registry)에서 서빙으로 가져오는 경로의 접근은 서빙 서비스 신원(Service Identity)으로만 허용한다 → [Model Serving & Inference Security 3.6 서빙 중 모델 가중치 보호](model-serving-inference-security.md#36-서빙-중-모델-가중치-보호).

### 3.3 암호화와 키 관리

| 상태 | 보호 | 유의점 |
|------|------|--------|
| 저장 시 | 객체 저장소·디스크·체크포인트·백업 암호화 | 암호화 범위(모든 사본·스냅숏·복제본·백업 포함 여부)를 확인 |
| 전송 중 | TLS(Transport Layer Security) 등으로 저장소↔학습·서빙 구간 보호 | 내부 구간도 암호화, 분산 학습 통신은 보호 범위 확인 → [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md) |
| 사용 중 | 접근 통제, 필요 시 TEE(Trusted Execution Environment) 등 하드웨어 기반 보호 | 보호 범위·증명 검증·신뢰 조건에 따라 효과가 다름 → [AI Third-Party & Supply Chain Governance 3.5 인프라와 실행 환경](../ai-governance/ai-third-party-supply-chain-governance.md#35-인프라와-실행-환경) |

**키 관리**

| 통제 | 내용 |
|------|------|
| 키 계층(Key Hierarchy) | 데이터를 암호화하는 키(DEK)를 별도의 키 암호화 키(KEK)가 보호 → [Key Management 3.1 키 계층과 KEK/DEK](../../security-fundamentals/cryptography/key-management.md#31-키-계층과-kekdek) |
| 키 분리 | 모델·데이터셋·환경·테넌트별로 키를 나눠 한 키의 유출 영향 범위를 줄임 |
| 키 보관 | KMS(Key Management Service)·HSM(Hardware Security Module) 같은 전용 체계, 키가 코드·노트북·이미지에 들어가지 않게 → [Cloud Encryption & Key Management](../../cloud-security/data-protection/cloud-encryption-key-management.md) |
| 키 사용 권한 | 복호화를 요청할 수 있는 신원을 최소화하고 키 사용을 기록 |
| 고객 관리 키(Customer-Managed Key) | 서비스가 지원하면 조직이 키를 통제해 접근 철회나 암호 삭제(Cryptographic Erase)에 쓸 수 있음. 지원 범위와 우회 가능한 경로는 서비스·계약마다 다름 |
| 회전·회수 | 정기 회전, 유출 의심 시 회수, 재암호화 계획 |
| 백업 키 | 키 백업의 보호와 복구 시험(키를 잃으면 데이터도 잃음) |

- **암호화는 키에 접근할 수 있는 주체에게는 효과가 없다.** 서빙 서비스가 복호화 키를 쓸 수 있으면, 그 서비스나 키 접근 권한을 장악한 공격자는 조건에 따라 가중치를 읽을 수 있다(키 사용 조건·메모리 보호·격리·별도 승인이 추가 장벽이 될 수 있다). 암호화는 저장 매체·백업·권한 없는 접근자로부터의 보호이고, 키 권한자와 사용 중 상태는 별도로 통제한다.
- **고객 관리 키·암호화가 법적 의무를 자동으로 충족하지 않는다.** 효과는 키 위치, 적용 대상 서비스, 우회 권한, 검증에 달려 있다.
- 대용량 아티팩트의 암호화·복호화는 성능·비용을 늘린다. 위험 등급과 민감도에 따라 범위와 방식을 정하고 근거를 기록한다 → [AI Infrastructure Fundamentals 3.5 구조적 절충(Architectural Trade-off)](ai-infrastructure-fundamentals.md#35-구조적-절충).
- 장기 보관하는 가중치·데이터의 암호 전환(양자내성 암호 등)은 [PQC Security](../../pqc-security/README.md)에서 다룬다.

### 3.4 비밀 관리

파이프라인과 서빙은 데이터 저장소 자격, 모델 저장소 토큰, 외부 API 키 같은 **비밀**을 많이 쓴다.

| 통제 | 내용 |
|------|------|
| 전용 비밀 저장소 | 비밀을 코드·설정이 아닌 비밀 관리 체계에 보관하고 필요할 때 단기로 전달 → [Cloud Secrets & Certificates](../../cloud-security/data-protection/cloud-secrets-certificates.md) |
| 유입 방지 | 코드·노트북·컨테이너 이미지·실험 기록·체크포인트·로그에 비밀이 들어가지 않게 스캔 |
| 단기 자격 | 작업 단위 단기 토큰, 장기 키 최소화 |
| 범위 제한 | 한 비밀이 접근할 수 있는 자원을 제한 |
| 회전·회수 | 노출이 의심되면 빠르게 폐기하고 새로 발급 |
| 사용 기록 | 비밀 사용을 기록해 이상 사용을 탐지 |

- **노트북과 실험 기록**이 흔한 유입처다. 연구자가 셀에 붙여 넣은 토큰이 노트북 파일, 실험 추적(Experiment Tracking) 기록, 체크포인트의 환경 정보에 남아 공유된다.
- AI 서비스(외부 모델 API) 키는 탈취되면 **비용 누적과 데이터 유출**로 이어진다. 사용량 상한·알림을 함께 둔다 → [Model Serving & Inference Security 3.2 요청 제한과 가용성 통제](model-serving-inference-security.md#32-요청-제한과-가용성-통제).

### 3.5 무결성: 서명과 불변성

| 통제 | 내용 |
|------|------|
| 해시·서명 | 모델·데이터셋 파일의 해시를 기록하고 신뢰하는 주체가 서명 |
| 검증 지점 | 저장소 등록 시, 배포 시, 서빙 로드 시에 서명·해시를 확인(한 지점만 믿지 않음. 실무 아키텍처의 권장 지점이며 표준이 정한 필수 단계는 아님) |
| 변경 불가 저장(Immutable Storage) | 등록된 버전을 덮어쓸 수 없게 하고 필요 시 쓰기 방지(보존 잠금(Retention Lock)) 적용 |
| 버전 고정(Version Pinning) | 서빙·학습이 이름·별칭이 아닌 해시·고정 버전으로 자산을 참조 |
| 변경 탐지 | 자산 수정·삭제 이벤트를 기록하고 알림 |
| 서명 키 보호 | 서명 키의 보관·접근을 별도 통제(서명 키가 탈취되면 서명이 무의미) |

- **서명은 출처와 무변조를 확인하는 수단이지 모델이 안전하다는 보증이 아니다.** 서명된 모델도 학습 단계에서 이미 백도어(Backdoor)가 들어갔을 수 있다 → [LLM Supply Chain 5.1 예방](../llm-security/llm-supply-chain.md#51-예방).
- 보존 잠금 같은 변경 불가 저장은 **삭제 요구**와 충돌할 수 있어 보존 목적과 해제 절차를 정한다 → [3.7](#37-백업복구와-삭제).
- 무결성 값(해시)은 **자산과 다른 경로로** 보관·전달해야 의미가 있다. 파일과 같은 곳에 있고 같은 권한자가 바꿀 수 있으면 함께 바뀐다. 신뢰할 수 있는 별도 저장소, 서명된 매니페스트, 검증 가능한 증명 정보를 쓰는 것은 실무 권고이며 단일 표준의 요구사항은 아니다.

### 3.6 유출 억제와 추적

| 수단 | 설명 | 한계 |
|------|------|------|
| 접근 통제·권한 검토 | 가장 기본이고 효과가 큰 수단 | 권한자의 남용은 막기 어려움 |
| 다운로드·반출 탐지 | 대량 다운로드, 이상 위치·시간 접근 탐지 | 정상 대용량 이동과 구분 필요 |
| 송신 통제 | 서빙·학습 환경의 외부 송신 허용 목록(Allowlist), 데이터 반출(Data Exfiltration) 통제(DLP:Data Loss Prevention) | 암호화·분할 전송을 우회할 수 있음 |
| 직무 분리(SoD:Separation of Duties) | 한 사람이 가중치 접근과 외부 반출 수단을 모두 갖지 않게 함 | 소규모 팀에서는 보완 통제(Compensating Control) 필요 |
| 워터마킹·지문 | 유출·무단 사본이 의심될 때 출처·소유권을 확인하는 사후 보조 수단 | 예방 통제를 대체하지 않음. 미세 조정·가지치기(Pruning)·재학습·변환 등에 따라 검출 가능성이 낮아질 수 있어 방식별 강건성을 평가해야 함 → [ML Security in Practice 3.2 모델 보호: 워터마킹과 지문](../ml-security/ml-security-in-practice.md#32-모델-보호-워터마킹과-지문) |
| 질의 기반 복제(Query-based Model Extraction) 억제 | 쿼터·이상 질의 탐지 | 파일 유출과 다른 경로이며 완전한 차단이 아님 → [Model Serving & Inference Security 3.2](model-serving-inference-security.md#32-요청-제한과-가용성-통제) |

- **파일 유출과 질의 기반 복제는 접근 조건과 통제가 다르다.** API 쿼터를 강화해도 저장소에서의 파일 유출은 막지 못하고, 파일 암호화만으로 질의 기반 복제를 막지 못한다.
- 내부자 위협(Insider Threat)은 권한 있는 사람의 반출이다. 접근 로그, 권한 검토, 직무 분리, 퇴사·이동 시 회수가 핵심이다 → [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md).

### 3.7 백업·복구와 삭제

**백업·복구**

| 통제 | 내용 |
|------|------|
| 백업 대상 | 운영 모델과 이전 버전, 학습 체크포인트, 데이터셋 버전, 색인, 키 백업 |
| 백업 보호 | 백업의 암호화·접근 통제·격리(원본 침해가 백업에 번지지 않게) |
| 복구 시험 | 체크포인트·모델·색인을 실제로 복구해 보고 걸리는 시간 확인 |
| 복구 우선순위 | 어떤 자산이 먼저 필요한지(서빙 중단 허용 시간) 정의 |

- 백업이 **같은 권한과 같은 계정**으로 접근되면 랜섬웨어·침해 때 백업도 함께 잃는다 → [Resilience & Recovery](../../security-fundamentals/security-architecture/resilience-recovery.md).

**삭제·폐기**

| 대상 | 삭제 때 확인할 것 |
|------|-----------------|
| 원본 데이터 | 복제본·스냅숏·캐시·백업까지 삭제되었는가 |
| 파생물(임베딩·벡터 색인·체크포인트) | 원본 삭제와 함께 정리되는가 |
| 모델 | 영향 모델의 교체·폐기 기록 → [MLOps & LLMOps Pipeline Security 3.9 삭제 요구와 파이프라인](mlops-llmops-pipeline-security.md#39-삭제-요구와-파이프라인) |
| 매체 | 고밀도 저장소의 삭제 방법(덮어쓰기·암호 삭제·물리 파기(Physical Destruction)) → [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md) |

- **암호 삭제(Cryptographic Erase)** 는 데이터가 암호화되어 있고 복호화 키를 **모든 사본까지** 파기할 때 효과가 있다. *NIST SP 800-88 Rev. 2*는 이를 Purge 방법의 한 기법으로 다룬다. 효과가 성립하려면 데이터가 적절히 암호화되어 있고, 복호화에 필요한 키와 키 계층의 모든 사본(백업·복제본·래핑된 키)이 안전하게 제거되어야 하며, 이미 메모리에 적재된 키가 계속 쓰이지 않고 암호화 전 평문 사본이 없어야 한다. 이 중 하나라도 남으면 삭제 효과가 성립하지 않을 수 있다. 그 효과가 법적 삭제 의무를 자동으로 충족하지도 않는다 → [Media Sanitization 3.3 암호 삭제](../../security-fundamentals/asset-data-security/media-sanitization.md#33-암호-삭제), [AI Data, Privacy & IP Governance 3.4 보존과 삭제](../ai-governance/ai-data-privacy-ip-governance.md#34-보존과-삭제).
- 보존 의무·보존 잠금이 있는 자산은 삭제 시점과 충돌을 별도로 판단한다.

### 3.8 엣지와 조직 밖 배포

단말·현장 장비에 모델 파일을 배포하면 **조직이 물리적으로 통제하지 못하는 장비**에 가중치가 있다.

| 항목 | 확인할 것 |
|------|---------|
| 모델 파일 보호 | 저장 시 암호화(Encryption at Rest), 장치 바인딩(Device Binding), 키 보관 위치(장비 안의 키는 장비 접근자에게 노출될 수 있음) |
| 변조 | 업데이트 서명 검증, 롤백 방지(Anti-rollback Protection), 부팅·실행 환경의 무결성 |
| 추출 | 장비를 물리적으로 확보한 공격자가 파일·메모리에서 추출할 가능성 — 암호화와 난독화(Obfuscation)는 비용을 올릴 뿐 추출을 완전히 막지 못할 수 있음 |
| 업데이트 | 서명된 업데이트, 폐기 모델의 회수 |
| 분실·탈취 | 원격 삭제(Remote Wipe)·비활성화 수단과 한계 |

- 엣지 배포는 **어떤 모델을 어디까지 배포할지**부터 판단한다. 민감도가 높은 모델은 서버에서 서빙하고, 엣지에는 보호 요구가 낮은 모델을 두는 선택이 있다.
- 하드웨어 기반 보호(보안 요소(Secure Element), 신뢰 실행 환경)를 쓰면 추출 비용을 높일 수 있으나 물리적 공격으로부터 완전히 보호된다고 단정하지 않는다. 보호 범위는 CPU·GPU·메모리·버스·펌웨어·디버그 경로와 활성화한 설정에 따라 다르므로 제품·세대·구성·위협 모델에 따라 지원 범위를 검증한다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 자산 목록·사본 위치를 파악하지 않음 | 방치된 사본·백업·개발자 로컬 사본에서 유출 | 목록과 위치 탐색, 소유자 지정 |
| 관리자·개발자에게 모든 가중치·데이터 접근을 줌 | 내부 반출·오남용 | 최소 권한, 접근 검토, 직무 분리 |
| 모델에는 암호화를 하고 키를 같은 곳에 둠 | 암호화가 무력화됨 | 키 분리 보관, 키 사용 권한 최소화 |
| 암호화 = 안전하다고 믿음 | 키 권한자·서빙 침해로 사용 중 가중치 접근 | 사용 중 상태·키 권한자를 별도 통제 |
| 비밀을 노트북·실험 기록·이미지에 남김 | 탈취된 키로 데이터·저장소·외부 서비스 접근 | 비밀 저장소, 스캔, 단기 토큰 |
| 서명 검증을 한 지점에서만 수행 | 다른 경로로 들어온 변조 모델 | 등록·배포·로드에서 검증 |
| 해시를 자산과 같은 곳·같은 권한으로 보관 | 함께 바뀌어도 탐지 못함 | 별도 경로·권한으로 보관 |
| 서명된 모델을 안전한 모델로 간주 | 학습 단계의 백도어를 놓침 | 서명과 평가·시험을 함께 사용 |
| 파일 암호화로 질의 기반 복제도 막는다고 가정 | API 경로로 기능 복제 | 쿼터·탐지를 별도로 적용 |
| 백업을 원본과 같은 권한으로 접근 가능하게 둠 | 침해·랜섬웨어 때 백업도 손실 | 백업 격리, 복구 시험 |
| 원본만 삭제하고 파생물·백업·키를 정리하지 않음 | 삭제 요구를 이행했다고 오인 | 파생물·백업·키 사본까지 삭제 범위에 포함 |
| 엣지 배포를 암호화로 충분하다고 봄 | 장비 확보 후 추출 | 배포 범위 판단, 서명 업데이트, 위협 모델 확인 |
| 고객 관리 키를 법적 보호로 오해 | 키 위치·우회 권한을 확인하지 않음 | 효과의 조건·한계를 문서화 |

**어디에 쓰이는가**

- 자체 모델 개발 조직: 가중치·학습 데이터(Training Data)의 저장·키·서명 체계.
- 외부 모델 사용 조직: 호출 키·입력 데이터·로그·색인의 보호.
- 규제 대상 데이터: 암호화·접근·삭제의 증거 → [AI Data, Privacy & IP Governance](../ai-governance/ai-data-privacy-ip-governance.md).
- 사고 대응: 영향 자산 식별, 증거 보존(Evidence Preservation), 복구 → [AI Incident Response & Recovery](ai-incident-response-recovery.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 자산별 보호 기준 예(설명용)

| 자산 | 낮은 등급 | 중간 등급 | 높은 등급 |
|------|---------|---------|---------|
| 모델 가중치 | 접근 통제, 해시 기록 | 저장 시 암호화, 서명·검증 | 암호화+서명+로드 시 재검증, 관리자 접근 승인, 접근 로그 검토 |
| 학습 데이터(민감) | 접근 통제 | 암호화·반출 통제·접근 검토 | 분리된 영역, 키 분리, 반출 승인, 사용 중 보호 검토 |
| 체크포인트 | 정리 주기 | 접근 통제·보존 기한 | 암호화·민감도 상속·삭제 절차 |
| 색인·임베딩 | 접근 통제 | 문서 권한 유지·암호화 | 원문 등급 상속·재색인 통제 |
| 키·비밀 | 비밀 저장소 | 단기 자격·회전·사용 로그 | 전용 키 체계(HSM 등)·키 분리·접근 승인 |
| 백업 | 정기 백업 | 암호화·격리·복구 시험 | 불변 백업(Immutable Backup)·정기 복구 시험·독립 권한 |

- 낮은·중간·높은 등급은 이 지식베이스의 위험 기반 예시 분류이며 *ISO/IEC 27001*이나 NIST 문서가 AI 자산에 이 세 등급을 지정한 것이 아니다. 등급을 정할 때는 가중치의 지식재산 가치·추출 가능성·민감 정보 암기 가능성, 데이터의 개인정보·라이선스·보존 의무, 임베딩의 원문 복원 가능성·테넌트 분리, 엣지 모델의 물리적 탈취 가능성 등을 고려한다.
- 위 표는 **예시이며 조직마다 다르다.** 위험 등급과 데이터 분류를 기준으로 정한다 → [AI Risk & Impact Assessment](../ai-governance/ai-risk-impact-assessment.md).

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 목록 | 모델·데이터셋·색인·프롬프트·평가 세트·키의 목록과 소유자·위치가 있는가? 방치된 사본을 탐색하는가? |
| 분류 | 파생물(체크포인트·임베딩)이 원본의 분류를 상속하는가? |
| 접근 | 읽기·쓰기·삭제·승급 권한이 분리되고 정기 접근 검토가 있는가? 관리자가 가중치를 볼 수 있는 범위가 정의되어 있는가? |
| 암호화 | 저장·전송·백업이 암호화되고 모든 사본이 범위에 들어 있는가? |
| 키 | 키가 용도·환경별로 분리되고 보관·사용 권한·회전·회수·백업 시험이 있는가? |
| 비밀 | 코드·노트북·이미지·기록에 비밀이 없는지 스캔하고 단기 자격을 쓰는가? |
| 무결성 | 서명·해시를 등록·배포·로드에서 검증하고 해시가 자산과 다른 경로로 보관되는가? |
| 불변성 | 등록 버전이 덮어쓰기 불가이고 서빙이 고정 버전으로 참조하는가? |
| 유출 | 대량 다운로드·이상 접근이 탐지되고 송신이 통제되는가? |
| 복구 | 백업이 격리되고 복구가 시험되었는가? |
| 삭제 | 삭제 범위에 파생물·백업·키 사본이 포함되고 암호 삭제의 조건이 충족되는가? |
| 엣지 | 조직 밖 배포 모델의 서명 업데이트·추출 위험 판단·배포 범위 결정이 있는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST SP 800-57 Part 1 Rev. 5* | 키 관리의 일반 지침(키 수명주기(Key Lifecycle), 사용 기간(Cryptoperiod)) |
| *NIST SP 800-88 Rev. 2* | 매체 삭제(Clear·Purge·Destroy, 암호 삭제) |
| OWASP AISVS 1.01 | AI 시스템 보안 요구사항(Security Requirements) 카탈로그. 모델·데이터 보호 관련 요구는 원문 확인(장 구성은 원문 대조 후 인용) |
| CISA·NSA 등의 *AI Data Security: Best Practices for Securing Data Used to Train & Operate AI Systems* | AI 데이터 보안 모범 사례 지침(법적 의무 아님) |
| *NIST AI 100-2 E2025* | 모델 추출·데이터 유출 공격 분류의 용어 |
| *ISO/IEC 27001*·*27002* | 정보보호 관리체계(Information Security Management System)와 통제의 일반 틀(명칭·역할만 인용) |

## 관련 문서

- 상위: [AI Infrastructure Security](README.md)
- 이전: [MLOps & LLMOps Pipeline Security](mlops-llmops-pipeline-security.md)
- 다음: [AI Workload Identity & Access](ai-workload-identity-access.md)
- 위협: [LLM Supply Chain](../llm-security/llm-supply-chain.md), [Unbounded Consumption](../llm-security/unbounded-consumption.md), [Model Extraction & Privacy Attacks](../ml-security/model-extraction-privacy-attacks.md), [Sensitive Information Disclosure](../llm-security/sensitive-information-disclosure.md)
- 일반 키·데이터: [Key Management](../../security-fundamentals/cryptography/key-management.md), [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md), [Media Sanitization](../../security-fundamentals/asset-data-security/media-sanitization.md)
- 거버넌스: [AI Data, Privacy & IP Governance](../ai-governance/ai-data-privacy-ip-governance.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-57 Part 1 Rev. 5*, *NIST SP 800-88 Rev. 2* | 키 관리, 매체 삭제 |
| *NIST AI 100-2 E2025* | 공격 분류 용어 |
| OWASP AISVS 1.01 | 요구사항 카탈로그 참조 |
| CISA·NSA 등의 *AI Data Security* | AI 데이터 보안 지침 참조 |

- 자산 표, 상태·보호 지점 모델, 접근·암호화·키·비밀·무결성·유출·백업·삭제·엣지 통제 표, 자산별 보호 기준 예는 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준 조항 번호는 옮기지 않았다.
