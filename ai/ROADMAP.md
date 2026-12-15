# 로드맵 (ROADMAP)

Security Knowledge Base의 큰그림이다. 왜 만들고, 최종적으로 어떤 모습이 되며, 어떤 순서로 가는지를 정한다.
하위영역 안의 문서 순서·파일명은 `ai/CURRICULUM.md`, 진행 기록과 검증 근거는 `ai/PROGRESS.md`, 작업 교훈은 `ai/LESSONS.md`에 둔다.
방향이 바뀌면 이 파일을 먼저 고친다.

---

## 1. 목표

- **주목표: 보안 전문가 포트폴리오.** 이 지식베이스로 보안 전 분야를 이만큼 다뤘고 지금도 넓혀 가고 있다는 것을 보여준다.
  최종 형태는 GitHub Pages 포트폴리오에서 GitBook 사이트로 연결하는 것이다.
- 지식베이스 자체의 성격(`ai/PROGRESS.md` 1절): ① 보안 기술 백과사전 ② 실무 점검 기준 ③ 보안 컨설팅 포트폴리오.
- **부목표: 자격증 취득 (CISSP → CCSP → ISC2 AI Security).** 자격증 공부는 지식베이스를 넓히는 일정표로 쓴다. 시험 대비 자체는 공개 대상이 아니다.

## 2. 원칙

1. **자격증 범위 = 지식베이스 확장 범위.** 자격증 Outline에서 지식베이스에 없는 일반 보안 지식을 찾아 해당 영역의 하위영역으로 쓴다.
   하위영역 이름·내용은 일반 보안 지식으로 쓰고 자격증 이름을 붙이지 않는다(다른 자격증·실무에서도 재사용).
2. **자격증 맵은 따로 둔다.** 자격증 도메인별로 "이 도메인에 어떤 내용이 있고, 지식베이스 어디서 다루는지"를 보여주는 페이지를 `certifications/`에 둔다(4절).
3. **시험 대비 자료는 저장소에 넣지 않는다.** 유료 강의·교재와 그 파생물(요약·노트·문제)은 저장소 밖 개인 폴더에만 둔다. 공개 문서의 근거는 1차 자료와 공식 공개 문서(Exam Outline)다.
4. **5G가 차별점이다.** 한국어로 3GPP·ENISA·NIST를 교차 정리한 5G 보안 자료는 드물다. 다만 순서는 자격증 범위(CISSP·CCSP·AI Security) 확장 뒤 **마지막 단계**로 두고, 그때 스텁을 다 채우기보다 대표 문서를 먼저 완성도 높게 쓴다.
5. **공개는 준비된 뒤에.** 지금은 비공개(GitBook Private)로 진행하고, 6절 공개 조건을 채우면 공개한다. 기준을 미리 정해 두어 공개가 한없이 밀리지 않게 한다.
6. 기존 작성·검증 방식(steering 규칙, 1차 자료, 외부 검증, `kb_check`)은 모든 영역에 그대로 적용한다.

## 3. 목표 구조

범례: ✅ 완료 / 🟡 진행 중 / ⬜ 구조만(스텁) / ➕ 신규 / 🔒 사이트 목차에 없음

```text
security-knowledge-base/
├── README.md · SUMMARY.md                사이트 첫 페이지·목차 (공개 전 개편)
├── security-fundamentals/                ── 공통 기초 (CISSP 범위의 중심)
│   ├── 01 cryptography/                  ✅
│   ├── 02 pki-identity/                  ✅
│   ├── 03 access-control/                ✅
│   ├── 04 threat-modeling/               ✅
│   ├── 05 security-architecture/         ✅
│   ├── 06 secure-development/            ✅
│   ├── 07 security-operations/           ✅
│   ├── 08 web-app-security/              ✅
│   ├── 09 governance-risk-compliance/    ✅ 거버넌스·정책 체계·법·규제·프라이버시·인적 보안·인식 교육·감사
│   ├── 10 asset-data-security/           ✅ 자산·데이터 분류, 데이터 수명주기·역할, 데이터 보안 통제, 매체 관리
│   ├── 11 business-continuity/           ✅ BIA, BC 계획, DR 전략·복구 사이트·절차·시험
│   ├── 12 network-security/              ✅ 네트워크 모델·프로토콜, 장비·구성요소, 접속 통제, 보안 통신, 무선, 가상 네트워크, 공격·운영
│   ├── 13 physical-security/             ✅ 시설 설계, 출입 통제, 전원·환경·화재, 비상 관리·사람의 안전, 물리 보안 운영
│   └── references/                       ✅ 공통 표준 정의집
├── 5g-security/                          ── 차별점
│   ├── fundamentals/                     ✅ 문서 8건 작성·검증 완료
│   ├── security-risks/01~10/             ✅ 이슈 100건 카탈로그 표 + 상세 문서 47편(모든 이슈 연결)
│   └── references/                       ✅ 정의집 정리(옛 참조 코드 폐기)
├── cloud-security/                       ── CCSP 범위의 중심 (9개 하위영역 + references)   ✅ 문서 작성·검증 완료 (국내 인증 항목만 보류)
├── ai-security/                          ── 7개 하위영역 + references   ✅ 문서 작성·검증 완료
├── pqc-security/                         ── 양자 전환 (6개 하위영역 + references)   🟡 영역 README 큰그림, 하위영역 스텁
├── certifications/                       ➕ 자격증 맵
│   ├── README.md                         자격증 맵 개요
│   ├── cissp/                            README + 도메인 8개 페이지
│   ├── ccsp/                             README + 도메인 6개 페이지 ✅ 설명 완료(D1~D6 검증 반영)
│   └── isc2-ai-security/                 README + 도메인 6개 페이지 ✅ 설명 완료(파일럿판 기준, 정식판 공개 시 재대조)
├── about/                                ➕ 포트폴리오용
│   ├── methodology.md                    작성·검증 방법론 (1차 자료, 외부 검증, 자동 점검)
│   └── roadmap.md                        공개용 진행 현황·계획 (이 파일의 공개 요약)
├── ai/ · subject/ · .kiro/               🔒 작업 메모·원천 자료·규칙·도구
└── .gitbook/assets/                      이미지
```

SUMMARY 최상위 묶음: `Security Fundamentals` / `Cloud Security` / `AI Security` / `5G Security` / `Certification Maps`➕ / `About`➕

경계 메모:
- `security-fundamentals/network-security`(일반) ↔ `cloud-security/network-security`(클라우드 고유): 링크로 연결.
- `business-continuity`(BIA·계획·DR 절차·시험) ↔ `security-architecture/resilience-recovery.md`(복원력 설계): 중복 서술하지 않는다.
- 09~13 폴더명 확정 (13 = `physical-security/`).

## 4. 자격증 맵 (`certifications/`)

한 도메인 = 한 페이지. 도메인 페이지만 읽어도 그 도메인에 어떤 내용이 있는지 **빠짐없이** 보이고, 깊은 설명은 지식베이스 문서로 링크한다.

도메인 페이지 구성:

```text
# Domain N. {도메인 명칭}
> 약어: ...
도입 — 이 도메인이 다루는 질문, 출제 비중, 주로 연결되는 지식베이스 영역

## 1. 도메인 지도        목표들의 묶음과 관계 (Mermaid + 텍스트 설명)
## 2. 목표별 내용        목표마다 2~4문장 설명 + 세부 목표 표
                         | 세부 목표 | 핵심 내용 (한 줄) | 관련 문서 |
## 3. 다른 도메인과의 연결
## 4. 커버리지           세부 목표 N개 중 문서 연결 M개, 작성 예정 목록
```

규칙:
- 범위 기준은 **공식 Exam Outline 현행판**(CISSP: 2024-04-15 시행, 다음 개정판 2027-04-15 적용 공지 — 그 전에 개정판 대조 계획 필요). 모든 목표·세부 목표를 빠짐없이 싣는다. 세부 번호(N.M.K)는 편의 번호. 목표 명칭은 영문 유지, 설명은 직접 쓴 한국어.
- 설명은 직접 쓴 문장만. 교재·강의의 구성·표현을 따르지 않는다. 시험 요령·문제·해설은 넣지 않는다.
- 연결할 지식베이스 문서가 없는 목표(시험 고유 항목: 윤리 강령, 조사 유형, DR 시험 유형 등)는 도메인 페이지에 짧은 설명을 직접 쓴다. 길어지면 작은 문서로 뺀다.
- 한 줄 요약이 문단으로 길어지면 지식베이스 문서로 옮길 신호다.
- 아직 없는 문서는 `이름 (작성 예정)`으로 표시한다(기존 규칙).
- 점검: Outline 세부 목표 목록을 데이터로 두고, 도메인 페이지에 모든 번호가 있는지 스크립트로 확인한다(`kb_check.py` 확장).
- 작업 초안: 저장소 밖 개인 폴더의 CISSP 갭 맵(목표별 지식베이스 문서 대응·분류). 공개 페이지에는 지식베이스 문서 열만 옮긴다.

## 5. 단계

| 단계 | 내용 | 끝 기준 |
|---|---|---|
| **0. Fundamentals 1차 완성** ✅ | 08 Web & Application Security 완료 | 08 전 문서 ✅ |
| **1. CISSP 범위 확장** ✅ | ① `certifications/` 뼈대 + CISSP README + 샘플 도메인 페이지(D5 IAM) ② 09 Governance·Risk·Compliance ③ 10 Asset & Data ④ 11 Business Continuity ⑤ 12 Network ⑥ 13 Physical. 하위영역이 끝날 때마다 해당 도메인 페이지 연결 갱신 | CISSP 도메인 페이지 8개, 커버리지 표에서 "작성 예정" 0 |
| **2. 공개 준비·공개** | 사이트 정리(스텁 묶음/숨김), 첫 페이지 개편, `about/` 작성, 6절 공개 조건 확인 → GitBook 공개, 포트폴리오에서 링크 | 공개 |
| **3. CCSP 범위 확장** 🟡 | ① Cloud Security 영역 README·Fundamentals README 큰그림 ✅ ② Fundamentals 7/7 ✅ ③ References ✅ ④ IAM 4/4 ✅ ⑤ Cloud Native 5/5 ✅ ⑥ Cloud SecOps 5/5 ✅ ⑦ Posture & Compliance 6/6 ✅ ⑧ Assessment 4/4 ✅ ⑨ Data Protection 5/5·Network 2/2 ✅. 남은 일: CCSP 도메인 페이지 6개 설명 완성 ✅(D1~D6 설명 완료·검증 반영), Fundamentals 일반 공백 보강 ✅(`ai/CURRICULUM.md` 3절, 새 보강 4건 검증 반영), 국내 인증(ISMS-P·CSAP) 항목(사용자 결정 대기), AI 관련 목표(1.6.2·1.6.4·1.6.5·2.9.x) AI 문서로 연결 ✅ | CCSP 도메인 페이지 6개 설명 완료, "작성 예정" 0 |
| **4. AI Security 범위 확장** ✅ | ① README 큰그림 ✅ ② Fundamentals 7/7 ✅ ③ LLM Security 11/11 ✅ ④ AI Security Assessment ✅ ⑤ AI Governance ✅ ⑥ ML Security ✅·AI Infrastructure ✅ ⑦ Telecom AI ✅ ⑧ References ✅. `certifications/isc2-ai-security/` 6개 도메인 설명 완료(D1~D6 검증 반영). Outline 정식판 공개 여부는 웹 확인이 안 되어 파일럿판 기준 유지 — 정식판 공개 시 tsv 재대조(사용자 확인) | AI Security 도메인 페이지 6개 |
| **4-P. PQC Security** 🟡 | ① 영역 README 큰그림 + 하위영역 스텁 🟡 검증 대기 ② Fundamentals ③ Standards & Policy · References ④ Protocols & PKI ⑤ Migration ⑥ Domain Applications ⑦ Assessment. 세부 순서·시작 시점은 사용자 결정(3단계 Cloud와의 순서) | 하위영역 README·문서 완성 |
| **5. 5G** ✅ | ① README 큰그림(영역·Fundamentals·위협 카테고리) ✅(외부 검증 기록 없음) ② Fundamentals 8/8 ✅ ③ 대표 위협 11편 ✅(기존 3건 재작성 포함) ④ References 정리 ✅ ⑤ 나머지 위협 문서 36편 ✅(카탈로그 100건 모두 연결). 위협 이슈 100건은 카테고리별 카탈로그 표로 유지하고 상세 문서는 단계적으로(CURRICULUM 2절). PQC는 ②가 끝난 뒤 | Fundamentals 8건 + 대표 문서 10건 ✅ |
| **6. 확장** | 영어판(`ai/i18n-strategy.md`) | — |

순서 원칙: 출제 비중과 갭 크기가 큰 것부터. 각 하위영역은 기존 절차(README 큰그림 → 외부 검증 → 문서 1건씩 → 문서마다 검증)를 따른다.

## 6. 공개 조건

| 항목 | 조건 |
|---|---|
| Security Fundamentals | 01~08 완료 + 09 Governance·Risk·Compliance 완료 |
| 자격증 맵 | CISSP 도메인 페이지 8개 (연결 안 된 목표는 "작성 예정" 허용) |
| 5G / Cloud / AI | 영역 README 큰그림. 스텁은 목차에서 "준비 중"으로 묶음 (5G 대표 문서는 5단계로 이동) |
| 사이트 | 첫 페이지 개편, `about/methodology.md`, `about/roadmap.md` |
| 점검 | `kb_check` ERROR 0, `kb_precommit_check` 통과 |
| 신원 | 7절 1번 결정 완료 |

## 7. 결정 대기

1. **신원 연결 방식**: 지식베이스는 `secututor`로 유지하고 실명 포트폴리오에서 링크만 할지, 저자를 공개할지. 결정에 따라 rules-privacy 개정 범위가 달라진다.
2. **GitHub 저장소 공개 상태**: GitBook은 Private이지만 저장소가 public이면 지금도 내용이 보인다. 공개 시점을 통제하려면 저장소 공개 상태를 확인한다.
3. **공개 시 `ai/`·`subject/`·`.kiro/` 처리**: 사이트 목차에는 없지만 저장소에는 있다. 그대로 둘지(작업 방식 공개 = 방법론 홍보), 정리할지.
4. ~~규칙 개정~~ → 반영 완료: rules-authoring 1절 트리·콘텐츠 타입(`certmap`, 일반 페이지), 3.1 Fundamentals 공격 유형 변형, 3.5 자격증 맵 템플릿, 4절 SUMMARY 영역별 묶음, 6.1.1 Outline 목표 번호 예외, 6.6 시험 대비 자료 금지, 8절 체크리스트 타입별 분리.
5. ~~09~13 하위영역 폴더명·번호 확정~~ → 완료 (13 = `physical-security/`).
6. 기존 대기 항목은 `ai/CURRICULUM.md` 5절.
