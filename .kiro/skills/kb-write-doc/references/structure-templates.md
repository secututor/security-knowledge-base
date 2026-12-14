# 구조·파일명·템플릿·SUMMARY 규칙

> rules-authoring 원문에서 옮긴 세부 규칙이다. 상시 요약은 `.kiro/steering/rules-authoring.md`에 있으며, 둘이 다르면 이 파일의 세부 규칙이 기준이다.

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
