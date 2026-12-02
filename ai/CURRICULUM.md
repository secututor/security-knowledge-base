# 커리큘럼 (CURRICULUM)

앞으로 쓸 문서의 순서, 파일명, 범위를 정리한다. 진행 기록과 검증 근거는 `ai/PROGRESS.md`, 작업 교훈은 `ai/LESSONS.md`에 둔다.
문서를 끝낼 때마다 이 파일의 상태 표기를 갱신한다.

상태: ✅ 작성·검증 완료 / 🟡 README 큰그림만 있음 / ⬜ 미착수(스텁 README만)

---

## 0. 진행 원칙

- 영역 순서: **Security Fundamentals 먼저** (다른 영역이 교차 참조하는 공통 원본). 이후 순서는 `ai/ROADMAP.md` 5절(CISSP 범위 확장 → 공개 → CCSP·Cloud → AI Security → 5G).
- 하위영역마다: README 큰그림 → 외부 검증 반영 → 01부터 순서대로 1건씩 작성 → 문서마다 외부 검증 반영.
- 커밋·푸시는 사용자 지시 시에만. 관례상 하위영역 단위로 `docs(...)` 커밋 + `ai:` 진행 기록 커밋을 나눈다.
- 하위영역 README의 "2. 문서 목록" 표가 범위의 기준이다. 문서를 쓰다 범위가 바뀌면 README 표도 함께 고친다.

## 1. Security Fundamentals (`security-fundamentals/`)

| 코드 | 하위영역 | 상태 | 문서 |
|:---:|---|:---:|:---:|
| 01 | Cryptography | ✅ | 9/9 |
| 02 | PKI & Identity | ✅ | 12/12 |
| 03 | Access Control | ✅ | 10/10 |
| 04 | Threat Modeling | ✅ | 8/8 |
| 05 | Security Architecture | ✅ | 8/8 |
| 06 | Secure Development | ✅ | 9/9 |
| 07 | Security Operations | ✅ | 9/9 |
| 08 | Web & Application Security | ✅ | 9/9 |
| 09 | Governance, Risk & Compliance | ✅ | 10/10 |
| 10 | Asset & Data Security | ✅ | 7/7 |
| 11 | Business Continuity | ✅ | 6/6 |
| — | References (경량 정의집) | ⬜ | — |

### 05 Security Architecture (`security-architecture/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `security-architecture-fundamentals.md` | 정의와 역할, 설계 원칙의 현대적 해석, 신뢰 경계와 보안 영역, 아키텍처 산출물 | 핵심 | ✅ |
| 02 | `defense-in-depth.md` | 계층별 통제(신원·기기·네트워크·애플리케이션·데이터), 통제 종류의 다양성, 단일 실패 지점 제거 | 핵심 | ✅ |
| 03 | `zero-trust.md` | *SP 800-207* 원칙·논리 구성요소, 배치 모델, 성숙도 모델, 단계적 전환 | 핵심 | ✅ |
| 04 | `network-segmentation.md` | 영역 분리, DMZ, 마이크로 세그멘테이션, East-West 통제, 관리망 분리 | 핵심 | ✅ |
| 05 | `secure-by-design.md` | 기본 보안 설정, 공격 표면 축소, CISA Secure by Design 원칙, 제조사 책임 | 핵심 | ✅ |
| 06 | `identity-centric-architecture.md` | 신원을 경계로 삼는 설계, SSO·조건부 접근, 지속적 접근 평가, 기기 신뢰 | 확장 | ✅ |
| 07 | `resilience-recovery.md` | 가용성 설계, 백업·복구와 격리, 랜섬웨어 대비, 장애 시 안전한 동작, 사이버 복원력 | 확장 | ✅ |
| 08 | `security-architecture-in-practice.md` | Web·Cloud·5G·AI 아키텍처 패턴, 참조 아키텍처, 아키텍처 리뷰 방법 | 확장 | ✅ |

문서별 메모:
- 03: *SP 800-207A*는 정식 제목(Multi-Cloud 포함)으로 인용. CISA ZTMM 2.0.
- 04: *SP 800-41 Rev. 1*은 오래된 Final로 언급(최신 지침처럼 쓰지 않음).
- 07: *SP 800-34 Rev. 1*은 오래된 Final로 언급. *SP 800-160 Vol. 2 Rev. 1*(사이버 복원력).
- 01·02: 설계 원칙은 README 표의 출처 구분(Saltzer·Schroeder / 일반 원칙 / 복원력 공학)을 따른다. Fail-safe Defaults ≠ Secure by Default.
- 06: PKI & Identity(인증·세션)·Access Control(인가)과 중복 서술하지 않고 링크한다.

### 06 Secure Development (`secure-development/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `secure-development-fundamentals.md` | SSDLC 정의와 단계별 활동, Shift Left, 역할과 책임, 개발 방식별 적용 | 핵심 | ✅ |
| 02 | `ssdf-maturity-models.md` | *SP 800-218* SSDF 네 실천 그룹, OWASP SAMM·BSIMM, 프레임워크 선택과 조합 | 핵심 | ✅ |
| 03 | `security-requirements.md` | 보안 요구사항 도출, 오용 사례, OWASP ASVS 검증 수준, 요구사항-테스트 연결 | 핵심 | ✅ |
| 04 | `secure-coding.md` | 입력 검증·출력 인코딩·매개변수화, 오류 처리·로깅, 비밀 정보, 메모리 안전, CWE 결함 유형 | 핵심 | ✅ |
| 05 | `security-testing.md` | SAST·DAST·IAST·SCA·Fuzzing·침투 테스트, 오탐·미탐, 결과 분류·수정 흐름 | 핵심 | ✅ |
| 06 | `software-supply-chain.md` | 의존성 위험, SBOM, 빌드 출처 증명·서명, SLSA | 확장 | ✅ |
| 07 | `cicd-pipeline-security.md` | 파이프라인 공격 표면, 비밀·실행 권한, 보안 게이트, IaC 검사 | 확장 | ✅ |
| 08 | `vulnerability-response.md` | 취약점 접수·분석·수정·공지, CVE·CWE, VEX, 근본 원인 분석 | 확장 | ✅ |
| 09 | `secure-development-in-practice.md` | Web·Cloud·5G·AI 적용, 생성형 AI 개발 보안(*SP 800-218A*), 성숙도 평가·점검 | 확장 | ✅ |

문서별 메모:
- 01: Secure by Design(설계 원칙·제조사 책임)과 중복 서술하지 않고 링크한다. Shift Left는 업계 표현으로 쓴다.
- 04: 개별 웹 취약점 원리는 Web & Application Security로 넘기고, 여기서는 코딩 기준과 결함 유형만 다룬다.
- 08: CVSS·EPSS·KEV·SSVC는 Threat Modeling의 risk-scoring에 있으므로 링크만 한다.
- 05~08: README "겹치기 쉬운 주제의 분리" 표를 따른다(SCA·SBOM·서명·비밀 정보·IaC·CSAF/VEX).
- 05: 도구 한계는 조건부로 쓴다(분석 방식·규칙·설정·커버리지에 따라 다름). *IR 8397*을 기법별 한계를 정의한 문서처럼 인용하지 않는다.

### 07 Security Operations (`security-operations/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `security-operations-fundamentals.md` | 정의와 목표, SOC 기능과 역할, 사람·절차·기술, 운영 지표와 한계 | 핵심 | ✅ |
| 02 | `security-logging.md` | 기록 대상, 로그 원천, 형식·시간 동기화, 보존·무결성, 개인정보 | 핵심 | ✅ |
| 03 | `siem-data-pipeline.md` | 수집·정규화·저장·상관분석, SIEM과 데이터 레이크, SOAR | 핵심 | ✅ |
| 04 | `threat-detection.md` | 시그니처·행위·이상 탐지, 탐지 엔지니어링, ATT&CK 커버리지, 경보 분류·오탐 | 핵심 | ✅ |
| 05 | `incident-response.md` | *SP 800-61 Rev. 3* 대응 흐름, 격리·근절·복구, 디지털 포렌식·증거 보존, 소통, 사후 검토 | 핵심 | ✅ |
| 06 | `threat-intelligence.md` | 전략·운영·전술, IoC·TTP, IoC 수집·검증·공유(STIX·TAXII, ISAC·ISAO), 신뢰도·유효기간 | 확장 | ✅ |
| 07 | `vulnerability-patch-management.md` | 운영 자산 취약점 식별·우선순위·패치·예외, 자산 목록, 노출 관리 | 확장 | ✅ |
| 08 | `threat-hunting-emulation.md` | 가설 기반 헌팅, 공격자 모방·퍼플팀, 탐지 검증 | 확장 | ✅ |
| 09 | `security-operations-in-practice.md` | Web·Cloud·5G·AI 운영 적용, 운영 지표(MTTD·MTTR 정의 명시)·자동화, 성숙도·점검 | 확장 | ✅ |

문서별 메모:
- 클라우드 고유 내용은 cloud-security-operations로 넘기고 링크만 한다.
- 04: 03 검증에서 이관된 Detection Engineering(Sigma, ATT&CK 기반 커버리지, Detection-as-Code, 규칙 버전 관리·시험·검증, 오탐·미탐 분석, 규칙 변경 승인·감사)을 포함한다.
- 05: 제품 제조사 대응(SD 08)과 운영 측 대응을 구분한다.
- 07: CVSS·EPSS·KEV·SSVC는 risk-scoring 링크, 제조사 쪽은 SD 08 링크.
- 02~08: README "겹치기 쉬운 주제의 분리" 표를 따른다.
- CSF 2.0 Govern·Identify·Protect를 운영과 무관한 것처럼 쓰지 않는다(준비·기반 기능).
- MTTR은 Respond/Recover 중 무엇인지 정의를 명시한다.

### 08 Web & Application Security (`web-app-security/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `web-security-fundamentals.md` | 웹 구성과 요청 경로, HTTP 요청·응답·상태 관리, 신뢰 경계·공격 표면, OWASP Top 10·CWE·CAPEC 관계 | 핵심 | ✅ |
| 02 | `browser-security-model.md` | Origin·SOP, Site·쿠키 SameSite, CORS, CSP, 보안 응답 헤더(HSTS·클릭재킹 방어) | 핵심 | ✅ |
| 03 | `injection.md` | 데이터가 명령으로 해석되는 구조, SQL·NoSQL·OS 명령·LDAP·SSTI, 매개변수화·허용 목록·최소 권한 | 핵심 | ✅ |
| 04 | `cross-site-scripting.md` | Reflected·Stored·DOM XSS, 출력 맥락별 인코딩, 자동 이스케이프·HTML 정제, CSP·Trusted Types | 핵심 | ✅ |
| 05 | `request-forgery.md` | 요청 주체 혼동, CSRF(SameSite·토큰·Origin 확인), SSRF(내부·메타데이터 주소, 목적지 허용 목록·네트워크 분리) | 핵심 | ✅ |
| 06 | `file-parser-attacks.md` | 파일 업로드, Path Traversal, XXE, 안전하지 않은 역직렬화, 구성 요소 간 해석 차이 | 확장 | ✅ |
| 07 | `api-security.md` | REST·GraphQL 공격 표면, BOLA·BOPLA·BFLA, 자원 소비 제한, API 인벤토리·OpenAPI·게이트웨이, 외부 API 소비 | 확장 | ✅ |
| 08 | `business-logic-automated-threats.md` | 업무 흐름 우회, Race Condition, OWASP Automated Threats·봇 대응, 민감한 업무 흐름 보호 | 확장 | ✅ |
| 09 | `web-app-security-in-practice.md` | WAF·RASP 역할과 한계, WSTG·ASVS 점검 방법, Cloud·5G SBA·AI 적용 | 확장 | ✅ |

문서별 메모:
- 03·04: 코딩 기준·CWE는 Secure Coding 링크. 여기서는 공격 원리·시나리오·방어 구조.
- 05: 메타데이터 서비스 쪽 방어(IMDSv2)는 Workload Identity 3.3 링크.
- 07: IDOR·BOLA 일반 원리는 Authorization Attacks 링크. API 고유(속성 수준·대량 할당·기능 수준)만.
- 02: 쿠키 수명은 Session & Token Lifecycle 링크. rfc6265bis는 Internet-Draft로 인용.
- OWASP Top 10:2025·API Security Top 10 2023 → 문서 대응은 README 1.3·1.4에 둔다(별도 지도 문서·`owasp/` 폴더 없음). OWASP 자료의 종류·판 정의는 References 작성 시 정의표로.
- README "겹치기 쉬운 주제의 분리" 표를 따른다.

### 09 Governance, Risk & Compliance (`governance-risk-compliance/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `security-governance-fundamentals.md` | 거버넌스·관리 구분, 사업 정렬, 역할·책임, 보안 위원회, 조직 변화, Due Care·Due Diligence | 핵심 | ✅ |
| 02 | `security-policy-framework.md` | 정책·표준·절차·지침·기준선, 작성·승인·예외·검토 | 핵심 | ✅ |
| 03 | `control-frameworks.md` | 통제 분류, ISO 27001·27002, CSF 2.0, SP 800-53, COBIT, CIS Controls, 매핑·선택 | 핵심 | ✅ |
| 04 | `risk-management-program.md` | SP 800-39 계층, RMF, ISO 31000·27005, 위험 성향·허용 수준, ERM 연결, 보고·성숙도 | 핵심 | ✅ |
| 05 | `legal-regulatory-investigations.md` | 사이버 범죄·침해 신고, 지식재산, 수출입 통제, 국경 간 이전, 계약·산업 표준, 조사 유형 | 핵심 | ✅ |
| 06 | `privacy.md` | 개인정보 원칙, 주요 법, 처리 주체 역할, PIA·DPIA, Privacy by Design, Privacy Framework | 확장 | ✅ |
| 07 | `personnel-third-party-security.md` | 채용 심사·계약·입사·이동·퇴사, 외주·공급자 통제, 제3자 위험 관리 | 확장 | ✅ |
| 08 | `security-awareness-training.md` | 인식·교육·훈련 구분, 프로그램 설계, 피싱 훈련, 주기적 갱신, 효과 측정 | 확장 | ✅ |
| 09 | `compliance-audit.md` | 통제 평가(SP 800-53A), 내부·외부·제3자 감사, ISO 27001 인증·SOC 2·ISMS-P, 증거·지속적 모니터링·시정 | 확장 | ✅ |
| 10 | `grc-in-practice.md` | Web·Cloud·5G·AI 거버넌스·규제 적용, GRC 도구·자동화, 성숙도·점검 | 확장 | ✅ |

문서별 메모:
- 범위는 CISSP D1(1.3·1.4·1.5·1.6·1.8·1.9 체계 부분·1.12)과 D6.5. 1.1 윤리 강령은 D1 페이지 직접 설명, 1.7 BC는 11 Business Continuity, 1.10은 Threat Modeling, 1.11은 07(제3자)+Software Supply Chain.
- 04: 개별 위험 평가·점수·처리·위험 등록부는 Threat Modeling 05~07 링크. 여기서는 조직 체계만.
- 05·06: 법률은 구조와 보안 담당자 관점의 요구만. 법률 자문처럼 쓰지 않는다. 조문 번호는 공개 문서에 쓰지 않는다.
- 09: D6.5(감사)·6.1(평가 전략)과 연결. 기술적 시험은 Security Testing 링크.
- 03: COBIT 7 발표는 검토자 제시(두 번, ISACA 보도자료 근거). 영역 명칭이 2019판과 같은지 미확인 → 03에서도 2019 구조를 7에 적용하지 않는다. 06: *ISO/IEC 27701* 현행판 성격(독립 PIMS 표준 여부) 확인.
- 근거는 1차 자료(NIST·ISO 공개 요약·법령 원문)와 공식 Outline. 개인 공부 자료(강의·교재)는 범위 확인에만 쓴다.

### 10 Asset & Data Security (`asset-data-security/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `asset-data-fundamentals.md` | 정보와 관련 자산 범위, 자산 목록·관리, 데이터 발견, 소유권·데이터 역할(거버넌스·개인정보 법 두 체계), 자산 수명주기·EOL·EOS | 핵심 | ✅ |
| 02 | `data-classification.md` | Data Classification & Handling: 분류 목적·기준(FIPS 199), 분류 체계 예, 등급 수, 표시, 자산 분류, 등급별 처리, 집적·재분류 | 핵심 | ✅ |
| 03 | `data-lifecycle-states.md` | Data Lifecycle & States: 수명주기 단계, 수집 최소화, 위치, 흐름·계보, 무결성, 저장·전송·사용 중 상태별 통제, Scoping·Tailoring | 핵심 | ✅ |
| 04 | `data-protection-technologies.md` | DLP·DRM·CASB·마스킹·토큰화(가명·익명 구분)·발견·추적 도구, 성격 구분과 배치 | 핵심 | ✅ |
| 05 | `data-retention-disposal.md` | 보존 기간·삭제 일정, 법적 보존 충돌 처리, 백업·복제본·스냅숏, 공급자 삭제 증적 | 핵심 | ✅ |
| 06 | `media-sanitization.md` | 데이터 잔존, 삭제·포맷과의 차이, Clear·Purge·Destroy(방법), 암호 삭제 조건, HDD·SSD·모바일·클라우드, Verification·Validation, 매체 관리 | 핵심 | ✅ |
| 07 | `asset-data-in-practice.md` | Web·Cloud·5G·AI 데이터 분류·보호 적용, 도구 한계, 점검 | 확장 | ✅ |

문서별 메모:
- 범위는 CISSP D2 전체(2.1~2.6), D7 7.5(매체 관리·보호), D5 5.1.1(분류 기반 접근) 보강. 개인정보 법·원칙은 GRC 06 Privacy 링크, 법적 보존은 GRC 05 링크, 암호·키는 Cryptography 링크.
- 03의 데이터 위치는 GRC 05 3.4 국경 간 이전과 겹친다 → 03은 저장 위치 선택·기록, 법적 요구는 링크.
- 06: *NIST SP 800-88 Rev. 2* 기준(Clear·Purge·Destroy는 '방법', 기법 세부는 IEEE 2883 참조, Verification·Validation 구분). Rev. 1 기법 표를 옮기지 않는다.
- 02: *NIST IR 8496*은 개발 중단된 Initial Public Draft로만 기재. *NIST SP 800-60*은 Rev. 1 정식·Rev. 2 초안 구분.
- 03의 데이터 위치는 법적 요구를 GRC 05 3.4로 링크.

### 11 Business Continuity (`business-continuity/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `business-continuity-fundamentals.md` | BC·DR·IR·위기 관리 관계, BCM 프로그램(정책·범위·경영진·역할), 계획 체계·유형, 수명주기, 법·규제·계약 요구의 위치 | 핵심 | ✅ |
| 02 | `business-impact-analysis.md` | BIA 절차, 중요 업무·자원, 영향 기준, MTD/MTPD·RTO·RPO 도출, 우선순위, 외부 의존성·집중 위험, 위험 평가와의 차이 | 핵심 | ✅ |
| 03 | `recovery-strategies.md` | 백업 저장 전략, 복구 사이트(Cold·Warm·Hot·Mobile)·상호 지원·자원 용량 협약, 다중 처리 사이트, HA·QoS·내결함성 선택, 인력·시설·공급자 대체, 비용 균형 | 핵심 | ✅ |
| 04 | `bc-dr-plans.md` | BC & DR Plans: 계획 구성, 발동·선언, 조직·인원·대체자, 소통, 피해 평가, 복구·복원·Failback, 교육·인식, 교훈·유지 관리 | 핵심 | ✅ |
| 05 | `bc-dr-testing-exercises.md` | BC & DR Testing & Exercises: 시험·훈련·연습 구분, 시험 유형 6종과 위험·비용, 시험 계획·안전장치, 결과·이해관계자·규제 기관 소통, 개선 | 핵심 | ✅ |
| 06 | `business-continuity-in-practice.md` | Web·Cloud·5G·AI 적용, 클라우드 사업자 장애·공동 책임, 점검 | 확장 | ✅ |

문서별 메모:
- 범위는 CISSP D1 1.7(1.7.1 BIA, 1.7.2 외부 의존성), D7 7.10~7.13. CCSP D3 3.5와도 연결. 7.15.3 비상 관리·인명 안전은 13 Physical Security.
- Resilience & Recovery(SA 07)와 중복 서술하지 않는다: 용어 정의·설계 패턴·백업 격리·재구축 순서·기술 시험은 링크. README "겹치기 쉬운 주제의 분리" 표를 따른다.
- 용어: NIST SP 800-34는 MTD(업무 프로세스), ISO 계열은 MTPD(제품·서비스 제공 활동). 유사하나 동일하다고 단정하지 않는다.
- 05: 시험 방법은 문서 검토 / 토론형(Tabletop·Walk-through) / Simulation / 실제 전환(Parallel·Full Interruption)으로 묶고, 자료마다 분류 수준이 다름을 밝힌다(여섯 개를 같은 수준의 독립 유형으로 나열하지 않음). Failback은 실무 용어.
- 01·04: 인명 안전은 BC의 최우선 전제. 비상 대응→업무 재개 연계는 BC, 구체적 대피·시설 비상 절차는 13 Physical.
- 업종별 BCP 규제(금융·통신 등)는 국가·적용 주체를 밝힐 때만 쓰고, 법률 자문처럼 쓰지 않는다.

### References — 하위영역 작성 시 파일명 확정

| 하위영역 | 다룰 범위 | 주요 기준 |
|---|---|---|
| References | NIST SP·FIPS·OWASP 등 공통 표준 정의집 | 각 하위영역 "기준 표준" 표에서 모음 |

### 완료 하위영역 파일 (교차 링크용)

- Cryptography: cryptography-overview, symmetric-encryption, hashing-mac, asymmetric-encryption, digital-signature, key-exchange, key-management, tls-overview, cryptography-in-practice
- PKI & Identity: identity-fundamentals, authentication-methods, fido2-webauthn-passkey, pki-certificates, oauth2-oidc, token-security, federation-sso, enterprise-identity, workload-identity, session-token-lifecycle, identity-attacks, digital-credentials
- Access Control: access-control-fundamentals, dac-mac, rbac, abac-pbac, rebac, policy-engines, least-privilege, pam, authorization-attacks, access-control-in-practice
- Threat Modeling: threat-modeling-fundamentals, stride, attack-trees, threat-modeling-methodologies, risk-assessment, risk-scoring, risk-treatment, threat-modeling-in-practice

## 2. 5G Security (`5g-security/`)

- 상태: 위협 문서 3/100 완성, 97개 스텁(제목+개요 한 줄+참조 코드). Fundamentals 1건(5G Key Hierarchy).
- 원천: `subject/subject-list.md` (참조 코드), `subject/5G_Security.md`. 템플릿: 10항목 위협 템플릿.
- 완성 샘플: `01-01-SUPI_Exposure.md`, `01-05-False_Base_Station.md`, `02-01-5G-AKA_Attack_Surface.md`.
- 순서: 로드맵 5단계(마지막). 대표 문서 → 나머지 스텁 순.

## 3. Cloud Security (`cloud-security/`) — ⬜

로드맵(README 5. 콘텐츠 로드맵): Fundamentals → References → IAM → Cloud Native → Cloud Security Operations → Posture & Compliance → Assessment → Network / Data Protection 심화.

## 4. AI Security (`ai-security/`) — ⬜

로드맵(README 5. 콘텐츠 로드맵): Phase 1 Fundamentals → 2 LLM Security(OWASP LLM Top 10 2026) → 3 AI Security Assessment(AISVS 1.01) → 4 AI Governance & Risk → 5 ML Security & AI Infrastructure → 6 Telecom AI Security.

## 5. 정리·결정 대기 (영역 공통)

| 항목 | 상태 |
|---|---|
| 같은 페이지 앵커 ~23개를 GitBook `#id-…` 형식으로 바꿀지 (GitHub에선 동작 안 함) | 사용자 결정 대기 |
| Mermaid 스타일 옵션(1/2/3) | 사용자 결정 대기 |
| `ai-security/README.md`, `ai-security/references/README.md`의 OWASP ML Top 10·MITRE ATLAS 기준 버전 — "확인 예정"을 `—`로 정리함(kb_check ERROR 해소). 기준 버전·상태는 공식 출처 확인 후 기재 | AI Security 작업 시 |
| `ai-security/llm-security/README.md` 예정 주제 목록이 2025판 순서·명칭으로 보임 — 2026 정식판과 항목명·순서·범위, README·하위 링크 일관성 대조 (세부는 PROGRESS Web 절) | AI Security 작업 시 |
| GitBook 자동 커밋 `81793ac` author PII — 이력 재작성·force push 필요 | 별도 승인 전 보류 |
| `git config credential.username secututor` | 사용자 실행 필요 |
| Access Control·Threat Modeling·Security Architecture 다이어그램의 GitBook 라이트/다크 표시 | 사용자 확인 필요 |
