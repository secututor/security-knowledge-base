---
inclusion: always
---
# 문서 작성 규칙 (Authoring Rules)

이 문서는 **Security Knowledge Base**(일반 보안 · 5G · Cloud · AI 보안 + 자격증 맵) GitBook 문서를 작성/확장할 때 반드시 지켜야 하는 규칙을 정의합니다.
AI 에이전트와 사람 기여자 모두 이 규칙을 기준으로 작업합니다.

> 이 리포지토리는 GitHub ↔ GitBook 동기화로 운영됩니다. 모든 문서는 GitHub과 GitBook 양쪽에서 올바르게 렌더링되어야 합니다.
> 이 규칙 파일은 `.kiro/steering/`에 있어 기본 에이전트 세션에 자동 로드됩니다.

---

## 1. 디렉토리 구조

이 리포지토리는 **지식의 성격(영역, domain)** 을 최상위로 두고, 그 아래에 하위 영역과
번호가 붙은 카테고리를 배치한다. 최상위는 "번호"가 아니라 "영역"이다.

```
security-knowledge-base/
├── SUMMARY.md                      # GitBook 목차 (필수, 신규 문서 추가 시 반드시 갱신)
├── README.md                       # 사이트 소개 페이지
├── gitbook-docs.yaml               # GitBook 사이트 설정 (수정 지양)
├── security-fundamentals/          # [영역] 일반 보안 기초 (전체 KB의 공통 지식 계층)
│   ├── README.md                   #   공통 지식 계층 로드맵·교차참조 지도
│   ├── cryptography/               #   [하위영역] 암호학 (대칭/공개키·해시·서명·키교환·TLS)
│   ├── pki-identity/               #   [하위영역] PKI·인증 방식·OAuth·OIDC·JWT·SAML·워크로드 신원·인증 공격
│   ├── access-control/             #   [하위영역] RBAC·ABAC·ReBAC·DAC·MAC·정책 엔진·최소권한·PAM
│   ├── threat-modeling/            #   [하위영역] STRIDE·Attack Tree·위험평가
│   ├── security-architecture/      #   [하위영역] Zero Trust·심층방어·Secure by Design
│   ├── secure-development/          #   [하위영역] SSDLC·Secure Coding·SAST/DAST/SCA
│   ├── security-operations/        #   [하위영역] 로깅·SIEM·탐지·IR 공통 개념(특화는 각 영역)
│   ├── web-app-security/           #   [하위영역] 웹·애플리케이션 보안 (OWASP Top 10·API Top 10 대응표는 README)
│   ├── governance-risk-compliance/ #   [하위영역] 거버넌스·정책·통제 프레임워크·위험 관리 체계·법·개인정보·인적 보안·감사
│   ├── asset-data-security/        #   [하위영역] 자산 목록·데이터 분류·수명주기·상태별 보호·매체 삭제
│   ├── business-continuity/        #   [하위영역] BIA·외부 의존성·복구 전략·BC/DR 계획·시험·훈련
│   ├── network-security/           #   [하위영역] 네트워크 모델·보안 프로토콜·장비·접속 통제·통신 경로·무선·가상 네트워크·공격·운영
│   ├── physical-security/          #   [하위영역] 시설 설계·출입 통제·전원·환경·화재·비상 관리·물리 보안 운영
│   └── references/                 #   [하위영역] NIST SP·FIPS·OWASP 공통 표준 정의집 (경량)
├── 5g-security/                    # [영역] 5G 보안
│   ├── README.md
│   ├── fundamentals/               #   [하위영역] 5G 보안 개념/원리 (키 계층, SUCI, NAS/RRC 등)
│   │   └── 01-01-....md
│   ├── security-risks/             #   [하위영역] 위협/취약점 카탈로그 (100선)
│   │   ├── README.md
│   │   ├── 01-ue-privacy/          #     UE & Privacy Security
│   │   ├── 02-auth-nas/            #     Authentication & NAS Security
│   │   ├── 03-ran-security/        #     RAN Security
│   │   ├── 04-gnb-interfaces/      #     gNB Interfaces & Protocols
│   │   ├── 05-core-security/       #     Core Network Security
│   │   ├── 06-sba-security/        #     SBA & Service Security
│   │   ├── 07-network-slicing/     #     Network Slicing Security
│   │   ├── 08-nfv-cloud/           #     NFV & Cloud Native Security
│   │   ├── 09-oran-security/       #     O-RAN Security
│   │   └── 10-v2x-supply-chain/    #     V2X & Supply Chain Security
│   └── references/                 #   [하위영역] 표준·가이드라인·논문 정의
│       ├── README.md
│       ├── 3gpp-standards/         #     3GPP / O-RAN 표준 (TS/TR)
│       ├── enisa-framework/        #     EU ENISA 프레임워크 (EU-N)
│       ├── nist-series/            #     US NIST & CISA 가이드라인 (US-N)
│       └── research-papers/        #     참조 논문 (P-N)
├── cloud-security/                 # [영역] 클라우드 보안
│   ├── README.md                   #   로드맵·기준 프레임워크 버전·작성 원칙 인덱스
│   ├── fundamentals/               #   [하위영역] 공동책임모델·위협모델·자산/경계
│   ├── cloud-native/               #   [하위영역] 컨테이너·K8s·서비스메시
│   ├── iam/                        #   [하위영역] 자격 증명·권한·접근 제어
│   ├── data-protection/            #   [하위영역] 암호화·KMS·데이터 분류
│   ├── network-security/           #   [하위영역] VPC·세그멘테이션·프라이빗 연결
│   ├── posture-compliance/         #   [하위영역] CSPM·ISMS-P·CSAP·ISO 27017
│   ├── assessment/                 #   [하위영역] 체크리스트·위험평가·보고서
│   ├── cloud-security-operations/  #   [하위영역] Logging·Detection·IR (ATT&CK Cloud)
│   └── references/                 #   [하위영역] CSA CCM·CIS·NIST·ATT&CK·ISO·ISMS-P·CSAP 정의집
├── ai-security/                    # [영역] AI 보안
│   ├── README.md                   #   로드맵·기준 프레임워크 버전·작성 원칙 인덱스
│   ├── fundamentals/               #   [하위영역] AI/ML/LLM 구조·라이프사이클·위협모델
│   ├── llm-security/               #   [하위영역] LLM 애플리케이션 보안 (Web과 같은 구조: 위협 주제별 문서, OWASP LLM Top 10 2026 대응표는 README)
│   ├── ml-security/                #   [하위영역] ML 모델 보안 (포이즈닝·회피 등)
│   ├── ai-infrastructure-security/ #   [하위영역] AI 플랫폼·GPU·서빙·클라우드·공급망
│   ├── ai-governance/              #   [하위영역] NIST AI RMF·ISO 42001·EU AI Act·위험평가
│   ├── ai-security-assessment/     #   [하위영역] AISVS·Threat Modeling·Red Teaming·체크리스트
│   ├── telecom-ai-security/        #   [하위영역] 5G/O-RAN AI 연계 (5g-security 교차참조)
│   └── references/                 #   [하위영역] OWASP·MITRE ATLAS·NIST·ISO 정의집
├── pqc-security/                   # [영역] 양자 전환 보안 (알고리즘 원리는 security-fundamentals/cryptography)
│   ├── README.md                   #   지도·기준 표준과 지위·범위 경계·로드맵
│   ├── fundamentals/               #   [하위영역] 양자 위협 모델·HNDL·위협 시점 판단
│   ├── standards-policy/           #   [하위영역] NIST 표준·후속 표준화, 미국·유럽·한국 정책과 일정
│   ├── protocols-pki/              #   [하위영역] TLS·IKEv2/IPsec·SSH·X.509·코드 서명
│   ├── migration/                  #   [하위영역] 암호 자산 목록·우선순위·Crypto Agility·검증·거버넌스
│   ├── domain-applications/        #   [하위영역] 5G·Cloud·AI·IoT/OT 전환 (각 영역 교차참조)
│   ├── assessment/                 #   [하위영역] 양자 준비도 점검
│   └── references/                 #   [하위영역] NIST·CISA·NSA·IETF·ETSI·국내 자료 정의집
├── certifications/                 # [영역] 자격증 맵 (지식베이스 문서로의 색인, 시험 대비 자료 아님)
│   ├── README.md                   #   자격증 맵 개요
│   ├── cissp/                      #   README + domain-1~8 (도메인당 한 페이지)
│   ├── ccsp/                       #   README + domain-1~6 (목표·문서 연결)
│   └── isc2-ai-security/           #   README + domain-1~6 (파일럿판 기준, 목표·문서 연결)
├── about/                          # (계획) methodology.md · roadmap.md — 포트폴리오용 소개
├── subject/                        # 5G 원본 마스터 데이터 (편집용, 사이트 목차엔 미포함)
├── ai/                             # 작업 메모 (사이트 목차엔 미포함)
│   ├── ROADMAP.md                  #   큰그림: 목표·목표 구조·단계·공개 조건 (방향의 기준)
│   ├── CURRICULUM.md               #   하위영역별 문서 순서·파일명·범위·상태
│   ├── PROGRESS.md · LESSONS.md    #   진행·검증 근거 기록 / 반복 지적 교훈
│   └── {cert}-outline.tsv          #   자격증 Outline 목표 목록 (kb_check 누락 점검용)
├── .gitbook/assets/                # 이미지/SVG (GitBook 표준 경로, 사이트 목차엔 미포함)
├── .githooks/                      # 커밋 신원 강제 훅 (pre-commit, pre-push)
└── .kiro/                          # steering(자동 로드 규칙) · skills(작업 절차) · scripts(kb_check·kbedit·kb_precommit_check)
```

### 콘텐츠 타입 (중요)
문서는 "타입"에 따라 템플릿(§3)이 다르다. 타입은 **영역(5G/AI/Cloud/일반 등)과 무관한 범용 정의**이며,
모든 영역이 같은 타입·템플릿을 공유한다. 배치 위치는 각 영역 구조를 따른다.

| 타입 | 성격 | 위치(예) | 템플릿 |
|------|------|----------|--------|
| `threat` | 위협/취약점/리스크 (공격 대상이 있는 것) | `5g-security/security-risks/NN-*/`, `ai-security/llm-security/` 등 | §3.1 위협 템플릿 (범용) |
| `concept` | 개념·원리·방법론 해설 | 각 영역의 `fundamentals/`, `security-fundamentals/*` 등 | §3.2 개념 템플릿 |
| `assessment` | 점검·평가·체크리스트·테스트 방법론 | `ai-security/ai-security-assessment/` 등 | §3.4 점검 템플릿 |
| `reference` | 표준/기관/프레임워크/논문 정의 | 각 영역의 `references/*` | §3.3 참조 템플릿 |
| `certmap` | 자격증 도메인 → 지식베이스 문서 색인 | `certifications/{cert}/` | §3.5 자격증 맵 템플릿 |
| (일반 페이지) | 영역·하위영역 README, 사이트 소개 | 각 `README.md`, `about/` | 고정 템플릿 없음 (하위영역 README 구성은 kb-write-doc 스킬) |

> **참조 블록은 영역별 플러그형이다.** `threat` 템플릿의 "관련 표준/가이드라인/참조" 섹션은 영역이
> 각자 채운다. 예: 5G = 3GPP/O-RAN · ENISA(EU) · NIST·CISA(US) · 논문 / AI = OWASP(LLM·ML·AISVS) ·
> MITRE ATLAS · NIST AI RMF · ISO/IEC 42001. 공통 뼈대(개요→대상→취약점→시나리오→영향→대응→참조)는
> 모든 영역이 동일하게 쓰고, 참조 목록만 영역이 교체한다.
>
> 하위 호환: 기존 5G `security-risks/`의 "10항목 풀 템플릿"은 `threat` 타입의 **5G 적용 예**다
> (5G는 참조 블록이 3GPP/EU/US/논문 4종으로 구체화된 형태). 기존 문서는 그대로 유효하다.

### 규칙
- **최상위는 영역**(`security-fundamentals/`, `5g-security/`, `cloud-security/`, `ai-security/`, `pqc-security/`, `certifications/`)이다. 최상위에 번호 폴더를 두지 않는다.
- **폴더 번호는 `security-risks/` 하위 카테고리에서만** `NN-{kebab-case-name}/` 형식으로 쓴다. `NN`은 2자리 0-padding.
  `security-fundamentals/` 하위영역의 순서(01 Cryptography … 08 Web)는 폴더명이 아니라 README·`ai/CURRICULUM.md`의 코드로만 관리한다.
- `security-risks` 카테고리 번호는 `subject/subject-list.md`의 섹션(A~J) 분류 체계와 순서를 맞춘다.
  (subject-list의 A=UE/Privacy → `01-ue-privacy`, B=Auth/NAS → `02-auth-nas` … 순으로 대응)
- **각 `security-risks` 카테고리 폴더와 하위영역(`fundamentals`, `security-risks`, `references`)에는 `README.md`(개요 + 목록)를 둔다.** 이 README가 SUMMARY 계층의 부모 항목이 된다 (§4).
- `references/` 하위 폴더는 번호 없이 의미 이름(`3gpp-standards` 등)을 쓴다.
- `subject/`, `ai/`, `.kiro/`, `.gitbook/`, `.githooks/`는 **작업/설정용**이며 `SUMMARY.md` 목차에는 넣지 않는다.
- 출처(OWASP·NIST 등)를 폴더·목차 축으로 삼지 않는다. 출처별 항목 → 문서 대응표는 해당 하위영역 README에, 출처 자체의 정의는 `references/`에 둔다.
- 새 영역이 필요하면(예: `cloud-security/`) 최상위 형제로 추가하고 §4의 SUMMARY 묶음(`##`)도 함께 추가한다.
- **영역은 하위영역을 가질 수 있다.** 예: `5g-security/security-risks/01-ue-privacy/`.
  하위영역 폴더에는 반드시 `README.md`(개요 + 하위 목록)를 두며, 이 README가 SUMMARY 계층의 부모 항목이 된다 (§4).
  웹·API처럼 5G와 개념이 겹치는 주제는 해당 5G 문서(예: `06-sba-security/`)에서 교차 참조할 수 있다.

---

## 2. 파일명 규칙

이슈 문서 파일명은 다음 패턴을 **정확히** 따른다.

```
NN-MM-{Issue_Name}.md
```

- `NN`: 카테고리 번호 (2자리, 폴더 번호와 동일). 예: `02`
- `MM`: 카테고리 내 이슈 순번 (2자리). 예: `01`
- `{Issue_Name}`: 영문 이슈명. **공백은 언더스코어(`_`)로 치환**한다.

> **파일명 공백 금지**: 이 리포지토리의 모든 파일명(문서·이미지·SVG 등)은 공백을 쓰지 않고
> 언더스코어(`_`)로 대체한다. URL 인코딩(`%20`)이 불필요해지고 링크가 안전해진다.

### 예시 (실제 파일)
```
5g-security/security-risks/01-ue-privacy/01-01-SUPI_Exposure.md
5g-security/security-risks/02-auth-nas/02-01-5G-AKA_Attack_Surface.md
5g-security/security-risks/06-sba-security/06-06-OAuth_Token_Abuse.md
```

### 규칙
- 이슈명은 `subject/subject-list.md` 테이블의 **Security Issue** 컬럼을 기준으로 하되,
  **공백은 `_`로 바꾸고**, 파일 시스템에서 문제가 되는 문자(`/`, `'`)는 아래처럼 정규화한다.
  - 공백 → `_` (예: `SUPI Exposure` → `SUPI_Exposure`)
  - `EAP-AKA'` → `EAP-AKA_prime` (예: `02-02-EAP-AKA_prime_Attack.md`)
  - `IMSI/SUPI` → `IMSI-SUPI` (예: `01-02-IMSI-SUPI_Catching.md`)
  - `HTTP/2` → `HTTP2` (예: `06-07-HTTP2_DoS.md`)
  - `AI/ML` → `AI-ML` (예: `09-05-AI-ML_Model_Poisoning.md`)
  - `Hardware/Platform` → `Hardware-Platform`
- 하이픈(`-`)은 구분자(`NN-MM-`) 및 기존 정규화(`IMSI-SUPI` 등)에만 쓰고, 단어 사이 공백 대체는 `_`로 한다.
- 개요/랜딩 페이지는 카테고리 폴더에 `README.md`로 둔다 (신규 카테고리는 `README.md`로 통일).
- 위 `NN-MM-` 패턴은 **5G 위협 문서 전용**이다. 그 밖의 문서는 의미 이름 kebab-case를 쓴다.
  예: `security-fundamentals/web-app-security/api-security.md`, `certifications/cissp/domain-5-identity-and-access-management.md`.

---

## 3. 문서 섹션 구조

문서는 **콘텐츠 타입**(§1)에 따라 다른 템플릿을 쓴다.
- `threat` → §3.1 위협 템플릿 (범용; 참조 블록은 영역별 교체)
- `concept` → §3.2 개념 템플릿
- `reference` → §3.3 참조 템플릿
- `assessment` → §3.4 점검 템플릿
- `certmap` → §3.5 자격증 맵 템플릿

### 3.1 위협 문서 (`threat`) — 위협 템플릿 (범용)

위협 문서는 아래 **공통 뼈대**를 이 순서대로 포함한다. 영역에 상관없이 동일하다.

공통 흐름: **개요 → 공격 대상 → 취약점 → 공격 시나리오 → 영향 → 대응 → 참조**

마지막 "참조" 블록만 **영역별로 교체**한다(§1 플러그형):
- **5G**: 3GPP/O-RAN 표준 · ENISA(EU) · NIST·CISA/NSA(US) · 논문 (= 아래 5G 적용 예의 §7~10)
- **AI**: OWASP(LLM/ML Top 10, AISVS) · MITRE ATLAS · NIST AI RMF · ISO/IEC 42001
- **그 외 영역**: 해당 영역 `references/`가 정의한 코드 체계

> AI 위협 문서는 참조 블록 외에 **Concept → Threat → Defense → Assessment → Reference** 식으로
> 대응·검증을 한 문서 안에 통합하는 변주를 쓸 수 있다(각 영역 README가 세부 지정). 공통 뼈대는 동일하다.

#### Security Fundamentals 적용 예 — 공격 유형 문서

`security-fundamentals/` 안의 공격 유형 문서(예: `access-control/authorization-attacks.md`, `web-app-security/injection.md`)는
공통 뼈대를 여러 공격 유형을 묶는 형태로 쓴다. 참조 블록은 `## 출처` 표로 대신한다.

```markdown
# {Attack Topic}
> 약어: …

## 1. 개요 (What)
## 2. 공격 대상과 원리 (Target & Why possible)     # 공격 대상 + 취약점(왜 가능한가)
## 3. 공격 유형과 시나리오 (Attack Scenario)       # 유형별 소절, 시나리오 그림
## 4. 영향 (Impact)
## 5. 대응 방안 (Countermeasure)                   # 5.1 예방 / 5.2 탐지 / 5.3 시험
## 6. 심화 (Advanced)                              # 분류 대응표(CWE·CAPEC·OWASP), 구현 함정, 점검 증거
## 관련 문서
## 출처
```

- 본문(1~5)과 심화(6)의 독자 구분은 §3.2 개념 문서와 같다.

#### 5G 적용 예 — 10항목 풀 템플릿

5G `security-risks/` 문서는 위 공통 뼈대의 참조 블록을 3GPP/EU/US/논문 4종으로 구체화한
**10항목 풀 템플릿**을 쓴다(`subject/5G_Security.md` 제안).
아래 섹션을 **이 순서대로** 포함한다.

원문 제안 흐름: **Threat → Target → Vulnerability → Attack Scenario → Impact → 3GPP → ENISA(EU) → NIST/CISA·NSA(US) → Paper → Korean Explanation**

```markdown
# NN-MM. {Issue Name}

## 1. 개요 (What)
{이슈가 무엇인지 한국어 정의. subject-list.md의 "한국어 설명"을 기반으로 배경까지 2~3문단으로 서술.}

## 2. 공격 대상 (Target)
{공격이 노리는 대상. 관련 NF / 인터페이스 / 프로토콜 / 계층을 명시.
 예: UE → RAN(초기 접속) / gNB / RRC·NAS 등. 필요 시 표로 정리.}

## 3. 취약점 (Why possible)
{왜 이 공격이 가능한지. 표준/구현/설정상의 근본 원인. 4G 대비 차이가 있으면 함께 설명.}

## 4. 공격 시나리오 (Attack Scenario)
{공격 진행 단계. Mermaid sequenceDiagram 권장 + 단계별 텍스트 설명 병기.
 (rules-diagrams.md 준수, 다이어그램은 직접 작성)}

## 5. 영향 (Impact)
{C-I-A + 프라이버시 관점으로 영향 정리. 표 권장:
 기밀성 / 무결성 / 가용성 / 프라이버시 중 해당 항목과 구체적 피해.}

## 6. 대응 방안 (Countermeasure)
{예방 / 탐지 / 완화 통제. 표준이 정의한 보안기능과 운영 관점 대응을 구분해 서술.}

## 7. 3GPP / O-RAN 표준
{TS/TR 번호. 여러 개면 쉼표로. 예: TS 33.501, TR 33.809. → references/3gpp-standards 참조}

## 8. 관련 US 가이드라인
{US-N 형식. 예: US-2 또는 US-4,5. → references/nist-series 참조. 관점: NIST=구현/검증, CISA·NSA=위협/안보}

## 9. 관련 EU 가이드라인
{EU-N 형식. 예: EU-1. → references/enisa-framework 참조. 관점: ENISA=위협 지형}

## 10. 참조 논문
{P번호. 예: P1, P2. → references/research-papers 참조}
```

#### 규칙
- **10개 섹션 모두 포함**한다. 다만 근거가 부족한 섹션(예: 특정 이슈에 대한 논문 없음)은
  억지로 채우지 말고 "해당 없음" 또는 비워두고 사유를 남긴다 (환각 금지).
- 섹션 7~10의 **참조 코드(US-N, EU-N, P-N, TS/TR)**는 임의로 만들지 말고
  `subject/subject-list.md` 및 `subject/5G_Security.md`의 정의를 그대로 사용한다.
- references 링크 상대경로: security-risks 문서 → `../../references/{폴더}/README.md`.
- 섹션 2~6(공격 대상/취약점/시나리오/영향/대응)은 이 지식베이스의 **핵심 콘텐츠**다.
  단순 참조 나열에 그치지 말고 4대 출처(3GPP/ENISA/NIST/CISA·NSA)와 논문을 **연결·해설**한다.
- 관점 교차: 같은 이슈라도 ENISA(위협 지형) / NIST(구현·검증) / CISA·NSA(위협·안보) / 3GPP(표준)의
  서로 다른 시각을 본문에 녹인다.

#### 선택 섹션 (필요 시 추가)
```markdown
## 관련 이슈            # 다른 NN-MM 문서로의 상호 참조 링크
## 출처                 # 원문을 상당 부분 참고한 경우 (§6.5 참조)
```

### 3.2 개념 문서 (`concept`) — 개념 템플릿

보안 개념·원리·방법론 해설 문서(각 영역의 `fundamentals/`, `security-fundamentals/*`,
`ai-security/fundamentals/` 등)는 10항목 강제 없이 아래 자유형 템플릿을 기준으로 한다.
제목은 개념명(영문 유지 가능).

```markdown
# {Concept Name}

## 1. 개요 (What)
{개념이 무엇인지 한국어 정의.}

## 2. 배경 / 원리 (Why & How)
{왜 필요한가, 어떻게 동작하는가. 필요 시 다이어그램(rules-diagrams.md).}

## 3. 상세 (Details)
{구성요소·절차·수식·용어 등 핵심 내용. 소제목 자유 구성.}

## 4. 보안 관점 (Security Relevance)
{이 개념이 보안에 왜 중요한가. concept라면 관련 5G 이슈로 링크.}

## 5. 심화 (Advanced)    # (선택) 실무자·점검자용 규격 세부
{파라미터·크기 표, 데이터 형식, 표준 문서 체계, 검증 체계 등 정확하지만 무거운 내용. 표준 조항 번호는 쓰지 않는다(§6.1.1).}

## 관련 문서            # (선택) 관련 이슈/개념/참조 링크
## 출처                 # (선택) 외부 자료를 참고한 경우 (§6)
```

- **독자 수준과 층 구분**: 개념 문서는 두 층으로 쓴다.
  - **본문(§1~§4)** — 주 독자는 **일반 IT 실무자**(개발자·운영자). 본문만 읽어도 개념·동작·사용처·흔한 실수를 이해할 수 있어야 한다.
    비유, 흐름도, 사용처, 실수·대응 표 중심. 규격 세부는 꼭 필요한 것만 짧게 언급하고 심화로 넘긴다.
  - **심화(§5)** — 주 독자는 **보안 컨설턴트·점검자**. 파라미터별 크기, 프로토콜 데이터 형식·순서, 표준 문서 체계, 검증 제도 등.
    본문에서 `→ [5.1 …](#51-…)`처럼 심화의 해당 절로 링크한다. 정확성을 위해 확보한 내용은 지우지 않고 심화로 옮긴다.

- `concept` 파일명은 순번을 쓸 수 있다(예: `01-01-5G_Key_Hierarchy.md`).
  단, 여기서 `NN`은 해당 `fundamentals` 내부의 자체 순번이다(카테고리 번호와 무관).
  순번이 불필요한 일반 개념은 의미 이름(kebab/underscore)을 쓴다(예: `pki-basics.md`, `zero-trust.md`). 공백 금지(§2).
- references 링크 상대경로: fundamentals 문서 → `../references/{폴더}/README.md`.
- **세 관점**으로 설명한다: ① 왜 필요한가(Why) ② 어떤 원리로 동작하는가(How) ③ 5G·Cloud·Web·AI 등 실제로 어디에 쓰이는가(Where).
- **보안 관점** 섹션에서 "이 개념이 깨지면(잘못 쓰면) 어떤 공격이 되는가"를 실수·결과·대응 형태로 연결한다.
- 수식은 원리 이해 수준으로 제한한다. 구현 세부·수학적 증명은 범위 밖이다.
- 하위영역 마지막의 실무 적용 문서(`*-in-practice.md`)는 개념 템플릿을 쓰되, 새 표준 사실을 늘리지 않고 앞선 문서를
  Web·Cloud·5G·AI 적용과 점검 방법으로 잇는 **연결 지도**로 쓴다. 문서별 핵심 점검 질문 표를 심화에 둔다.

### 3.3 참조 문서 (`reference`) — 참조 템플릿

각 영역의 `references/*/README.md`는 위협·개념 문서가 인용하는 표준·기관·프레임워크·논문의 **정의집**이다.
표(코드 ↔ 정식 명칭 ↔ 관련 영역) 형식을 기본으로 하며, 참조 코드를 해당 영역의 정의와 일치시킨다.
- 5G: `subject/`의 정의(TS/TR, EU-N, US-N, P-N)와 일치.
- AI: OWASP(LLM/ML Top 10, AISVS) · MITRE ATLAS · NIST AI RMF · ISO/IEC 42001 등.
새 참조를 임의로 만들지 않는다(환각 금지, §5·§6). **버전·발표일은 공식 출처로 확인한 값만** 기재하고,
확신이 없으면 "확인 예정"으로 남기지 말고 **아예 적지 않는다**(규격 번호·명칭만 쓴다).

**메타데이터 최소화 원칙** (모든 영역 공통)
- 표준은 **번호·명칭**으로 인용한다(예: *NIST SP 800-162*, *OASIS XACML 3.0*, *ANSI INCITS 359*).
- 발행일·승인일·Errata·릴리스 번호·성숙도 단계 같은 **메타데이터는 기본적으로 적지 않는다.**
- 예외 — 빠지면 내용이 틀려지는 것만 남긴다.
  - 판에 따라 내용이 달라지는 것: *OWASP Top 10:2025*의 순번, *SP 800-53 Rev. 5*처럼 판이 명칭의 일부인 것.
  - 초안(Draft)인지 정식판(Final/RFC)인지 — 날짜 없이 지위만.
  - 지식베이스 고정 기준: *3GPP TS 33.501 V19.7.0 (Release 19)*.
- 외부 검증은 **기술적 사실**(동작·절차·수치·보안 요건·지위)에만 요청한다. 메타데이터 확인을 위한 검증 요청은 하지 않는다.
유료 표준(ISO 등)은 원문을 옮기지 말고 명칭·역할·공개 요약·공식 링크만 둔다(§6.3).

**기준 버전 관리** (모든 영역 공통)
- **표준 버전 관리 원칙:** 이 지식베이스는 문서 간 기술적 일관성과 검증 재현성을 위해 표준별 기준판(baseline)을 지정할 수 있다.
  기준판은 해당 표준의 최신판과 다를 수 있으며, 기준판 변경은 개별 문서가 아닌 관련 문서 전체에 대한 영향 분석 후 일괄 적용한다.
  기준판을 "최신판"이라고 쓰지 않는다.
- 공식 표준은 발표기관의 공식 출처를 우선한다.
- 정식 발표 버전과 개발 버전을 구분한다(개발판은 기준 버전에서 제외).
- "공식 발표가 존재함"과 "실제 최신판임"을 구분한다(존재만으로 최신판이라 단정하지 않는다).
- 발표일·정정일은 내용 이해에 필요할 때만 적는다(메타데이터 최소화 원칙).
- 각 문서에 기준 버전을 명시한다(예: "기준: OWASP LLM Top 10 2026", "기준: CSA CCM 4.1").
- 기준 버전이 바뀌면 영향받는 문서의 내용을 검토한다.
- 공식 문서 내용을 인용할 때는 원문 링크를 기록한다.

### 3.4 점검 문서 (`assessment`) — 점검 템플릿

보안 점검·평가·체크리스트·테스트 방법론 문서(예: `ai-security/ai-security-assessment/`)는
"무엇을 어떻게 점검·검증하는가"에 초점을 둔다. 아래 자유형 템플릿을 기준으로 한다.

```markdown
# {Assessment Name}

## 1. 목적 (Why)
{무엇을 평가·점검하는가, 어떤 위협/통제와 연결되는가.}

## 2. 기준 / 프레임워크 (Against What)
{근거가 되는 표준·검증 기준. 예: OWASP AISVS 요구사항, NIST AI RMF, MITRE ATLAS TTP.}

## 3. 점검 항목 / 체크리스트 (What to Check)
{점검 항목을 표/리스트로. 각 항목에 통과 기준과 근거 참조 코드를 병기.}

## 4. 방법 / 절차 (How)
{테스트·평가 절차, 도구, 레드팀 시나리오 등. 재현 가능하게.}

## 5. 결과 정리 / 보고 (Report)
{발견사항 기록·위험등급·보고 양식 예시. 포트폴리오용 산출물 관점.}

## 관련 문서            # (선택) 대응하는 위협/개념/참조 링크
## 출처                 # (선택) 외부 기준을 참고한 경우 (§6)
```

- 점검 항목은 대응하는 위협 문서(`threat`)·참조(`reference`)와 **상호 링크**한다.
- 외부 검증 기준(OWASP AISVS 등)을 그대로 복사하지 않고 재구성하며 출처를 명시한다(§6).

### 3.5 자격증 맵 (`certmap`) — 도메인 페이지 템플릿

`certifications/{cert}/domain-N-*.md`는 자격증 도메인 하나를 한 페이지로 보여 주는 **색인**이다. 깊은 설명은 지식베이스 문서로 링크한다.

```markdown
# Domain N. {도메인 명칭}
> 약어: …
{도입 — 이 도메인이 다루는 질문, 출제 비중, 주로 연결되는 지식베이스 영역}

## 1. 도메인 지도        # 목표들의 묶음과 관계 (Mermaid + 텍스트 설명)
## 2. 목표별 내용        # 목표마다 ### N.M {영문 목표명} + 2~4문장 설명 + 세부 목표 표
                         # | 세부 목표 | 핵심 내용 (한 줄) | 관련 문서 |
## 3. 다른 도메인과의 연결
## 4. 커버리지           # 세부 목표 수, 문서 연결 수, 작성 예정 목록
```

- 범위 기준은 **공식 Exam Outline 현행판**이다. 모든 목표·세부 목표를 빠짐없이 싣는다. 공식 번호는 목표(N.M)까지이고, 세부 목표 번호(N.M.K)는 글머리표 순서에 붙인 편의 번호임을 페이지 도입에 밝힌다. 목표 명칭은 영문 유지, 설명은 직접 쓴 한국어.
- 목표 목록은 `ai/{cert}-outline.tsv`에 데이터로 두고, `kb_check.py`가 모든 번호(목표=`### N.M`, 세부=`- N.M.K` 또는 표 `| N.M.K`)가 페이지에 있는지 점검한다.
- 설명은 직접 쓴 문장만 쓴다. 교재·강의의 구성·표현을 따르지 않고, 시험 요령·문제·해설은 넣지 않는다(§6.6).
- **링크는 한 방향이다.** 자격증 맵이 지식베이스 문서를 링크하고, 지식베이스 문서(`security-fundamentals/`·`5g-security/`·`cloud-security/`·`ai-security/`·`pqc-security/`)는 자격증 이름(CISSP·CCSP 등)을 언급하거나 `certifications/`를 링크하지 않는다. 자격증 범위에서 출발한 하위영역도 일반 보안 지식으로 쓴다(`kb_check`가 점검).
- 연결할 지식베이스 문서가 없는 목표는 짧은 설명을 페이지에 직접 쓴다. 한 줄 요약이 문단으로 길어지면 지식베이스 문서로 옮긴다.

---


## 4. SUMMARY.md 갱신 규칙

`SUMMARY.md`는 GitBook 목차의 단일 소스다. 문서를 추가/이동/삭제하면 **반드시** 함께 갱신한다.

### 계층 구조 (중요)
`SUMMARY.md`는 **영역마다 하나의 최상위 묶음(`##` 헤더)** 으로 구성한다. 현재 순서:

```markdown
## Security Fundamentals   # security-fundamentals/
## Cloud Security          # cloud-security/
## AI Security             # ai-security/
## PQC Security            # pqc-security/
## 5G Security             # 5g-security/
## Certification Maps      # certifications/
## About                   # about/ (계획)
```

`5G Security` 묶음은 **부모 항목(`5g-security/README.md`)** 아래에
`fundamentals` / `security-risks` / `references` 세 하위영역을 **들여쓰기로 중첩**한다.
그래야 GitBook 사이드바에서 `5G Security` 아래에 세 하위영역이 접기/펼치기로 보인다.

```markdown
## 5G Security
* [5G Security](5g-security/README.md)
  * [Fundamentals](5g-security/fundamentals/README.md)
    * [01-01 5G Key Hierarchy](5g-security/fundamentals/01-01-5G_Key_Hierarchy.md)
  * [Security Risks](5g-security/security-risks/README.md)
    * [NN. {Category Title}](5g-security/security-risks/NN-folder/README.md)
      * [NN-MM {Issue Name}](5g-security/security-risks/NN-folder/NN-MM-{Issue_Name}.md)
  * [References](5g-security/references/README.md)
    * [3GPP / O-RAN Standards](5g-security/references/3gpp-standards/README.md)
```

- **부모 항목**은 반드시 그 영역/하위영역/카테고리의 `README.md`를 가리킨다 (§1의 README 필수 규칙과 연동).
- **자식 항목**은 부모 아래 **공백 2칸씩 들여쓰기**로 둔다 → 이때만 GitBook이 접기 화살표를 만든다.
  security-risks 이슈는 `5g-security → security-risks → 카테고리 → 이슈`로 4단 들여쓰기(8칸)가 된다.
- `## 헤더`는 위 영역 묶음에만 쓴다. 하위영역을 `## 헤더`로 두면 `5G Security` 부모로 묶이지 않는다.
- 링크 경로는 리포지토리 루트 기준 전체 경로(`5g-security/...`)를 쓴다.

---

## 5. 언어 및 스타일

- 본문 설명은 **한국어**로 작성한다. (기존 문서 스타일 유지)
- 기술 용어(SUPI, gNB, NAS, RRC, NRF 등)와 표준 명칭(TS 33.501 등)은 원문 그대로 사용.
- 제목(`# NN-MM. Title`)의 이슈명은 영문 유지.
- `concept`/`assessment` 문서 제목은 개념·점검명(영문 유지 가능)으로 자유롭게 쓴다(§3.2·§3.4).
- **약어는 문서 안에서 처음 나올 때 풀네임을 괄호로 병기한다.** (모든 영역·모든 문서 타입 공통)
  - 형식: `약어(Full Name)`. 예: `MAC(Message Authentication Code)`, `PKI(Public Key Infrastructure)`.
  - 한글 설명이 도움이 되면 덧붙인다. 예: `KDF(Key Derivation Function, 키 파생 함수)`.
  - **문서 단위**로 적용한다. 다른 문서에서 이미 풀었더라도 각 문서의 첫 등장에서 다시 푼다.
  - **예외 — 표준 기관·문서 체계 약어**: NIST, FIPS, SP, RFC, IETF, ISO/IEC, 3GPP, ETSI, W3C, OASIS 등은 본문에서 괄호로 풀지 않는다.
    대신 이 약어가 나오는 문서는 제목 바로 아래 한 줄 약어 안내(`> 약어: NIST=…, FIPS=…`)에 한 번만 풀어 쓴다.
  - 이후 등장은 약어만 쓴다. 제목·표 머리글·다이어그램 라벨에 먼저 나오면 본문 첫 등장에서 푼다.
  - 도메인 고유 약어(SUPI, gNB, AMF 등)도 동일하게 적용한다. 표준 번호(TS 33.501, FIPS 197 등)는 명칭이므로 풀지 않는다.
  - 풀네임을 확신할 수 없으면 추측하지 말고 확인 후 기재한다(환각 금지).
- **작업 날짜를 문서에 적지 않는다.** (모든 영역·문서 타입 공통, `ai/` 작업 메모 포함)
  - 금지: 확인일, 작성일, 최종 갱신일, 논의 정리일 등 **작업 이력 날짜**. 예: `(확인일 2026-11-12)`, `최종 갱신: …`.
  - 허용: **규격·자료 자체의 날짜와 연도**(발행·게시·정정일, 판 연도, 릴리스). 예: `FIPS 197 (2023)`, `ISO/IEC 27017:2026`, `2024-08-13 최종 발행`.
  - 공개 문서에는 공식 출처로 확인된 값만 적고, 미확인 항목은 적지 않는다(`확인 예정` 표시도 쓰지 않는다).
    확인 경위(예: "사용자 확인값")와 작업 이력은 공개 문서에 적지 않는다. 작업 이력은 git 커밋 이력으로 추적한다.
  - 수시로 개정되는 자료(예: FIPS 140-3 IG)도 **문서에 표시된 개정일(Updated …)** 만 적는다.
- **공개 문서에 내부 작성 메모를 쓰지 않는다.** (사이트에 게시되는 모든 문서 공통)
  - 금지: 규칙 파일 참조(`rules-authoring §…`, `rules-diagrams`, `.kiro/…`), 콘텐츠 타입 표기(`concept`/`threat`/`assessment`/`reference`),
    작성 지침("중복 서술 금지", "환각 금지", "~작성 시 확인", "SUMMARY.md를 갱신"), 작성 순서·집필 계획 메모, 마스터 데이터(`subject/`) 경로.
  - 독자에게 필요한 정보는 독자 관점 문장과 **실제 링크**로 바꿔 쓴다.
    예: "Cloud와 교차 참조한다(중복 서술 금지)" → "[Cloud 데이터 보호](...)에서도 활용된다."
  - 작성자용 내용은 `.kiro/steering/`(규칙) 또는 `ai/`(작업 메모)에 둔다.
- **표준·권고 문서명은 이탤릭체로 쓴다.** (본문·표·출처 공통)
  - 대상: NIST SP·FIPS·CSWP, RFC, Internet-Draft, 3GPP TS/TR, ETSI TS, ISO/IEC, W3C·OASIS·OpenID·FIDO 규격 등 문서 자체를 가리킬 때.
    예: `*NIST SP 800-57 Part 1 Rev. 5*`, `*RFC 9846*`, `*3GPP TS 33.501 V19.7.0 (Release 19)*`.
  - 제외: 제목(헤딩), 코드 블록·Mermaid 라벨, 인라인 코드, URL, `> 약어:` 줄. 기관명 단독(NIST, ISO/IEC)이나 프로토콜명(TLS 1.3)은 이탤릭으로 하지 않는다.
  - 굵게(`**`)와 겹치면 `***RFC 9954***`처럼 감싸거나, 굵게 범위를 이탤릭 부분 밖으로 옮긴다.
- **문서 내부·문서 간 참조는 절 번호와 제목을 함께 링크로 건다.** `§` 기호는 공개 문서에서 쓰지 않는다.
  - 같은 문서: `[3.4 양자 컴퓨터의 영향](#34-양자-컴퓨터의-영향)`
  - 다른 문서: `[Key Exchange 3.4 양자내성 하이브리드 키 교환](key-exchange.md#34-양자내성-하이브리드-키-교환)`
  - 앵커는 GitHub 헤딩 앵커 규칙(소문자, 공백→`-`, 문장부호 제거)을 따른다. 헤딩을 바꾸면 그 앵커를 쓰는 링크도 함께 고친다.
  - 링크 대상이 아직 내용이 없는 로드맵·준비 중 페이지면 링크 뒤에 `(작성 예정)` 또는 `(로드맵, 문서 작성 예정)`을 붙인다.
- **사업자·제품 중립으로 쓴다.** (cloud·security-fundamentals·pqc 등 모든 영역 공통)
  - **공통 개념 우선**: 본문은 기능의 목적과 보안 동작을 설명하는 일반 용어로 쓴다. 예: 역할 수임(Role Assumption), 서비스 신원 연결, 자격 증명 발급, 신뢰 관계(Trust Relationship), 자원 기반 정책, 조직 수준 권한 상한 정책, 서명 기반 접근 URL.
  - **사업자 기능명을 일반 설계 요소처럼 쓰지 않는다.** 한 사업자의 기능·서비스·API·권한·정책 이름(예: 특정 사업자의 역할 전달 권한명, 조직 정책명)을 공통 개념의 이름으로 쓰지 않는다. 다른 구현 방식이 있음을 함께 적는다.
    - 사례로 꼭 필요하면 본문 개념이 아니라 **사례로만** 쓰고, 사업자를 밝히고 그 사업자의 공식 문서를 근거로 하며, 원문 명칭을 번역하거나 다른 사업자의 유사 기능명으로 바꾸지 않는다.
    - Cloud 영역(`cloud-security/`)은 사업자 기능명 없이 쓴다(사례 미기재가 기본).
  - **공통 원리와 구현 차이 분리**: 비슷한 기능이라도 권한 모델·적용 범위·신뢰 조건·평가 방식·예외가 다르면 같은 기능으로 단정하지 않는다. 특정 사업자에서만 확인된 기능·동작은 "해당 기능을 지원하는 서비스에서는", "사업자별 구현에 따라"처럼 조건을 붙인다.
  - **공격 경로의 성립 조건 명시**: 권한 상승·지속성·우회 경로는 필요한 권한 조합, 신뢰 설정, 실행 조건, 자원 구성을 함께 적는다. 기능을 쓸 수 있다는 사실만으로 공격이 성립한다고 쓰지 않는다.
  - **표준·업계 관행·구현 구분**: 표준이 정의한 개념, 업계의 일반적 설계 패턴, 특정 사업자·제품의 구현을 구별한다. 사업자 문서의 동작·제약을 표준의 보편 요구사항처럼 쓰지 않는다. PQC는 표준 알고리즘과 구현체·제품 기능을 구분한다.
  - **일반화 검증**: 사업자 중립 일반화 문장은 가능하면 주요 사업자 둘 이상의 공식 자료를 비교해 검증하도록 검증 요청에 포함한다. 비교 근거가 부족하면 공통 원리로 단정하지 않는다.
- **법·규제와 기술 수단의 효과를 한정해 쓴다.** (모든 영역 공통)
  - **법·규제**: 관할(어느 나라·지역의 법인가), 적용 대상(누구에게 어떤 조건에서 적용되는가), 의무 주체(누가 의무를 지는가)를 붙여 쓴다. 한 관할의 원칙(예: 미국 민사소송의 통제 기준)을 다른 관할에 일반화하지 않는다.
  - **의무 주체와 업무 수행 구분**: 법이 특정 주체에게 지운 의무(통지·평가·보고)는 계약상 위임으로 옮겨지지 않는다. 맡길 수 있는 것은 업무 수행이며, 이 둘을 나눠 쓴다.
  - **기술 수단은 조건부 효과로**: 암호화·고객 관리 키·암호 삭제·보존 잠금·데이터 지역 선택·분리 같은 수단은 "위험을 줄인다"로 쓰고, 효과가 성립하는 조건(키 위치, 적용 대상 서비스, 우회 권한, 검증)과 법적 의무를 자동으로 충족하지 않는다는 한계를 함께 적는다.
  - **계약 내용은 계약에 따라**: 사업자 계약의 조건(변경 권한, 보상, 데이터 권리, 종료 후 처리)은 "계약에 따라 다르다·경우가 많다"로 쓰고, 고객 보호 조항처럼 반대 방향의 조건도 함께 적는다. 소유권과 처리 권한처럼 서로 다른 권리를 나눠 쓴다.
- **용어는 실무에서 통용되는 형태를 쓴다.** 업계에서 영어로 그대로 쓰는 용어는 억지로 한글화하지 않는다.
  - 영어 유지 예: Nonce, Deterministic ECDSA, PFS(Perfect Forward Secrecy), textbook RSA, trapdoor, Harvest Now, Decrypt Later, Revocation, Approved mode, work factor, constant-time, key pinning, ciphertext-only
  - 한글 사용 예: 공격자(Adversary — 생소한 영어는 한글로), 중간자 공격, 무차별 대입, 부인방지, 운용 모드, 봉투 암호화
- **한글로 쓴 보안 용어에는 업계에서 통용되는 영어 명칭을 병기한다.** (모든 영역·모든 문서 타입 공통)
  - 형식: 문서 안 본문 첫 등장에 `한글(English)`. 예: `분류(Classification)`, `보존(Retention)`, `심층 방어(Defense in Depth)`, `잔여 위험(Residual Risk)`.
  - 통용 약어가 있으면 약어와 풀네임을 함께 쓴다: `데이터 유출 방지(DLP(Data Loss Prevention))`. 문서에서 약어를 이미 풀었으면 `(DLP)`만 붙인다.
  - 문서 단위로 적용한다. 다른 문서에서 병기했어도 각 문서의 첫 등장에서 다시 쓴다. 이후 등장은 한글만 쓴다.
  - 헤딩은 앵커가 바뀌므로 한글을 유지하고, 헤딩 다음 본문·표의 첫 등장에서 병기한다. 표의 단계·항목 열처럼 독자가 먼저 보는 곳이면 그 자리에서 병기한다.
  - 대상이 아닌 것: 일상어(목록·질문·문서·절차), 이미 영어로 쓴 용어, 뜻이 여럿이라 병기가 오히려 헷갈리는 말(예: 인증 = Authentication/Certification — 문맥에 맞는 영어를 직접 쓴다).
  - **같은 개념에는 지식베이스 전체에서 하나의 기준 용어를 쓴다(용어 일관성).** 예: Integrity=무결성(완전성 아님), Lifecycle=수명주기(생명주기 아님), Credential=자격 증명, Separation of Duties=직무 분리(Separation of Privilege=권한 분리), Pseudonymization=가명 처리. 기준 용어와 이형 표기, 구분해서 유지하는 예외(완전성=Completeness 등)는 `ai/term-variants.tsv`에 두고, `kb_check.py`가 이형 표기를 WARN으로, `kb_terms_consistency.py apply`가 기준 용어로 바꾼다. 한국 법령을 인용할 때는 법령 표기(예: 정보주체)를 쓴다.
  - 자주 쓰는 용어와 영어 명칭은 `ai/term-glossary.tsv`에 둔다. `kb_check.py`가 목록의 용어가 병기 없이 처음 나오면 WARN을 내고, `kb_terms.py --apply`가 첫 등장에 병기를 넣는다. 새 용어를 쓰면 목록에 추가한다. 목록 밖 용어는 자동 점검이 안 되므로, 하위영역을 끝낼 때 `kb_terms_harvest.py`로 "다른 문서에는 병기가 있는데 빠진 용어"를 확인해 목록에 넣는다.
  - 같은 개념은 지식베이스 전체에서 한 용어로 통일한다(예: "적대자"·"공격자" 혼용 금지 → "공격자").
- **5G 3GPP 규격 기준 버전**: 지식베이스 전체에서 **TS 33.501 V19.7.0 (Release 19)** 하나로 통일해 인용한다. 이는 최신판이 아니라 문서 전체의 일관성을 위한 기준판이다(더 새 Release가 있어도 유지). 기준 버전을 바꿀 때는 관련 문서 전체의 영향을 분석한 뒤 모든 인용을 함께 바꾼다.
- 문장은 간결하게. 과장 없이 사실 위주로.
- 표준/논문을 인용할 때 없는 내용을 지어내지 않는다 (환각 금지). 근거가 없으면 명시하지 않는다.

---

## 6. 출처 및 저작권 규칙 (중요)

이 지식베이스는 ENISA / NIST / CISA·NSA / 3GPP / 연구논문 등 **외부 자료를 기반**으로 한다.
따라서 모든 문서는 아래 저작권·출처 규칙을 반드시 준수한다.
(근거: `subject/5G_Security.md`의 ENISA 재사용 정책 및 문서화 유의사항)

### 6.1 출처(오리진) 표시 의무
- 외부 자료를 참고한 내용에는 **반드시 출처를 명시**한다.
- ENISA 자료는 "출처 표시를 조건으로 재사용 허용"이며, 일부는 **CC BY 4.0**(출처표시 + 변경사항 표시)이다.
- 출처 표기 예시:
  - `Source: ENISA, "Threat Landscape for 5G Networks", 2020.`
  - `Source: NIST, CSWP 36A "Protecting Subscriber Identifiers with SUCI", 2026.`
  - `Source: CISA/NSA, "5G Network Slicing Security Considerations".`
  - `Source: 3GPP, TS 33.501.`
- 각 이슈 문서의 참조 코드(US-N/EU-N/P-N/TS·TR)는 이미 `5g-security/references/` 하위 정의 문서로 연결되므로,
  본문에서 원문 내용을 직접 옮겨 쓴 경우에만 별도 출처 문구를 추가한다.

### 6.1.1 출처 등급과 기술 검증
기술적 사실은 아래 등급에 따라 근거를 고른다. 상위 등급과 하위 등급이 다르면 상위 등급을 따른다.

| 등급 | 자료 | 사용 목적 |
|------|------|-----------|
| 1차 | NIST FIPS·SP, IETF RFC, 3GPP TS | 기술적 사실의 기준 |
| 2차 | ETSI, W3C, ISO 공식 문서 | 표준 및 구현 요건 |
| 3차 | OWASP, ENISA | 공격과 보안 권고 |
| 4차 | 제조사 기술 문서 | 실제 구현 사례 |
| 참고 | 블로그, 강의 자료 | 이해를 돕는 보조 자료 (단독 근거로 쓰지 않음) |

- 표준을 인용할 때는 **표준 번호 + 버전/Release**까지만 적는다. 예: `FIPS 204`, `RFC 6979`, `TS 33.501 V19.7.0 (Release 19)`.
  **조항·절·표·부록 번호(§, Section, Annex, Appendix, Table, Figure)는 공개 문서에 쓰지 않는다.** 검증에 쓴 조항 위치는 `ai/` 작업 메모에만 기록한다.
  예외: 자격증 맵(`certmap`)의 **Exam Outline 목표 번호**(예: 5.4)는 시험 범위의 식별자이므로 공개 문서에 쓴다.
  목표 아래 항목에 붙이는 세부 번호(예: 5.4.2)는 공식 번호가 아니라 지식베이스의 편의 번호이며, 그 사실을 각 페이지에 밝힌다.
- RFC는 문서 지위(Standards Track / Informational / BCP 등)를 구분해 적는다.
- 기억·추정에 의존한 수치·조항은 공식 규격과 대조한 뒤 기재한다. 대조하지 못했으면 기재하지 않는다.
- **표준의 정의와 실제 구현을 혼동하지 않는다.** 예: 규격이 JWT·JWS를 정의한다고 해서 모든 장비가 같은 알고리즘·키 관리 방식을 쓴다고 쓰지 않는다.
- **분류 식별자(CWE·CAPEC·ATT&CK·ATLAS 등)는 ID와 현행 명칭을 한 쌍으로 적고, 현행판으로 확인한 값만 쓴다.** 기억이나 검증 의견의 명칭을 그대로 옮기지 않는다.
  - **CWE는 MITRE의 취약점 매핑 허용 상태(Vulnerability Mapping: Allowed / Allowed-with-Review / Discouraged / Prohibited)를 확인한다.**
    대응표에는 근본 원인에 맞는 구체 항목을 앞에 두고, Discouraged·Prohibited 항목(예: CWE-74·200·269·345·1426 같은 상위 개념)은 "참고:"로 분리해 개념 설명용임을 밝힌다.
    Class 수준이거나 Allowed-with-Review인 항목은 사례와의 적합성을 검토하도록 적는다. Pillar·Class 같은 추상 항목보다 실제 원인에 맞는 Base·Variant 항목을 먼저 찾는다.
    피해 결과(정보 노출, 서비스 거부, 데이터 손상)만으로 CWE를 고르지 않고, 그 결과를 만든 설계·구현·설정 결함을 기준으로 고른다.
    매핑 상태를 확인하지 못했으면 대응표에 넣지 않거나 검증 요청 항목에 포함한다. 확인한 ID·명칭·매핑 상태는 `ai/PROGRESS.md`에 남긴다(매핑 상태는 바뀔 수 있다).
  - 서로 다른 분류 체계(OWASP 위험 항목, ATLAS·ATT&CK 기법, CWE 결함 유형)는 일대일로 대응시키지 않는다.

### 6.2 원문과 작성자 해설을 구분
- 외부 자료의 요약과 **작성자(본 지식베이스)의 해설/분석을 명확히 구분**한다.
- 작성자의 추가 분석을 ENISA/NIST 등 기관의 공식 입장처럼 보이게 하지 않는다.
- 필요 시 소제목이나 인용구(`>`)로 "원자료 요약"과 "해설"을 시각적으로 분리한다.

### 6.3 원문 복사 금지 — 재구성 원칙
- 원문을 **그대로 복사·번역만 하지 않는다.** 핵심을 파악해 한국어로 재구성하고,
  3GPP 표준 + 논문 + 공격 시나리오 + 대응 방안을 **연결·해설**한다.
- 이 지식베이스의 가치는 "번역"이 아니라 "여러 출처를 연결한 재구성"에 있다.

### 6.4 그림·로고·제3자 자료
- **기관 로고(ENISA 등)를 사용하지 않는다.** 텍스트 출처 표기만 사용한다.
- 외부 문서 안의 **그림/사진/도표를 그대로 가져오지 않는다.** (제3자 저작권일 수 있음)
- 다이어그램이 필요하면 `rules-diagrams.md`에 따라 **직접 Mermaid/SVG로 새로 그린다.**

### 6.5 (선택) 출처 섹션
원문 내용을 상당 부분 참고한 문서는 10항목 섹션 뒤에 `## 출처` 섹션을 추가할 수 있다.
```markdown
## 출처
- ENISA, "Threat Landscape for 5G Networks", 2020. (EU-1)
- NIST, CSWP 36A, 2026. (US-2)
- 3GPP, TS 33.501. / 논문 P1
```

### 6.6 시험 대비 자료 (자격증 공부)
- 유료 강의·교재(예: 자격증 Study Guide·Practice Tests)와 그 **파생물**(요약, 노트, AI 도구로 만든 정리·문제, 변형 문제)은
  저장소에 **넣지 않는다.** 원문·요약·구성 모두 해당한다. 이런 자료는 저장소 밖 개인 폴더에만 둔다.
- 자격증 맵과 관련 문서의 근거는 1차 자료와 **공식 공개 문서**(Exam Outline 등)뿐이다. 교재의 목차 구성·표현을 따라가지 않는다.
- 시험 요령, 예상 문제, 정답 해설은 공개 문서에 쓰지 않는다.

---

## 7. 인코딩 / 개행

- 파일 인코딩은 **UTF-8**. (기존 일부 파일에 BOM `﻿`이 있으나 신규 파일은 BOM 없는 UTF-8 권장)
- 개행은 리포지토리 기존 설정을 따른다.

---

## 8. 체크리스트 (문서 1건 작성/수정 후)

자동 점검: `python .kiro/scripts/kb_check.py {경로}` → ERROR 0 (링크·앵커·SUMMARY·금지 패턴·Mermaid init·이탤릭·자격증 맵 누락).
아래는 사람이 확인할 항목이다.

### 8.1 타입별

- 5G 위협(`security-risks/`)
  - [ ] 파일명 `NN-MM-{Issue_Name}.md`, 제목 `# NN-MM. {Issue Name}`
  - [ ] 10항목 섹션이 순서대로 있고, 핵심 섹션(2~6)이 실제 해설로 채워졌는가
  - [ ] 참조 코드(7~10)가 `subject-list.md` 정의와 일치하는가 (지어내지 않았는가)
- Fundamentals 공격 유형 문서
  - [ ] §3.1 Fundamentals 적용 예의 절 구성(개요~심화·관련 문서·출처)을 따르는가
  - [ ] 대응 방안에 예방·탐지·시험이 모두 있는가
- 개념 문서
  - [ ] 본문이 일반 IT 실무자 수준이고, 규격 세부는 심화로 분리되었는가 (§3.2)
  - [ ] 보안 관점에 실수·결과·대응 표가 있는가, in-practice 문서는 새 사실 대신 앞선 문서를 잇는가
- 자격증 맵
  - [ ] Outline 현행판의 모든 목표·세부 목표가 있는가 (`kb_check`)
  - [ ] 설명이 직접 쓴 문장이고, 교재 구성·표현·문제가 없는가 (§6.6)
  - [ ] 커버리지 표의 수치와 작성 예정 목록이 본문과 맞는가

### 8.2 공통

- [ ] 외부 자료 원문을 그대로 복사하지 않고 재구성했는가 (§6.3)
- [ ] 원문 내용을 옮겼다면 출처를 명시했는가 (§6.1)
- [ ] 원문 요약과 작성자 해설이 구분되는가 (§6.2)
- [ ] 약어가 문서 내 첫 등장 시 풀네임과 함께 병기되었는가 (§5) — 표준 기관 약어는 제목 아래 약어 안내 한 줄로 대체
- [ ] 한글로 쓴 보안 용어의 첫 등장에 영어 명칭을 병기했는가 (§5, `ai/term-glossary.tsv`)
- [ ] 사업자 기능명을 일반 개념처럼 쓰지 않았는가, 공격 경로에 성립 조건을 적었는가 (§5 사업자·제품 중립)
- [ ] 법·규제에 관할·적용 대상·의무 주체를 붙였는가, 기술 수단의 효과를 조건부로 썼는가 (§5 법·규제와 기술 수단)
- [ ] 작업 날짜(확인일·작성일·갱신일)를 넣지 않았는가 — 규격 연도·발행일·개정일은 허용 (§5)
- [ ] 공개 문서에 내부 작성 메모(규칙 참조·콘텐츠 타입·작성 지침·확인 경위)가 없는가 (§5)
- [ ] 표준 조항·절·표·부록 번호를 쓰지 않았는가 (§6.1.1), 표준·권고 문서명을 이탤릭으로 썼는가 (§5)
- [ ] CWE·ATLAS·ATT&CK 등 식별자를 ID·현행 명칭 한 쌍으로 썼는가, CWE의 매핑 허용 상태를 확인하고 Discouraged 항목은 "참고"로 분리했는가 (§6.1.1)
- [ ] 문서 내부·문서 간 참조가 `§` 없이 "절 번호 + 제목" 링크(앵커 포함)로 걸려 있고, 앵커가 실제 헤딩과 일치하는가 (§5)
- [ ] 아직 내용이 없는 페이지로의 링크에 `(작성 예정)`을 붙였는가 (§5)
- [ ] 로고/제3자 그림을 무단 사용하지 않았는가, 다이어그램은 직접 그렸는가 (§6.4)
- [ ] `SUMMARY.md`에 항목이 추가/갱신되었고 (카테고리 부모 README + 2칸 들여쓰기 자식 계층), 링크 경로가 실제 파일명(언더스코어)과 일치하는가
- [ ] 다이어그램을 넣었다면 `rules-diagrams.md` 규칙을 따랐는가
- [ ] GitHub/GitBook 양쪽에서 렌더링 가능한 문법만 사용했는가
