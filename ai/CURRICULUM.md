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
| 12 | Network Security | ✅ | 10/10 |
| 13 | Physical Security | ✅ | 8/8 |
| — | References (경량 정의집) | ✅ | 1/1 |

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

### 12 Network Security (`network-security/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `network-security-fundamentals.md` | OSI·TCP/IP, IPv4·IPv6·전달 방식, 공통 서비스, 데이터·제어·관리 평면, N-S·E-W 흐름, 성능 지표 | 핵심 | ✅ |
| 02 | `secure-network-protocols.md` | 다층 프로토콜·캡슐화, IPsec, SSH, TLS 위치, DNS 보안, 라우팅 보안, 시간 보안, 관리 프로토콜, 레거시 대체 | 핵심 | ✅ |
| 03 | `network-components.md` | Network Components & Devices: 스위치·라우터·방화벽 종류·프록시·LB, IDS·IPS 배치, Cut-through·Store-and-forward, 매체 물리 보호·신호 품질, 장비 운영·EOL, 장비 강화·관리 평면 | 핵심 | ✅ |
| 04 | `network-access-control.md` | Network Access Control & Endpoint Security: 802.1X·EAP, RADIUS·TACACS+, NAC, 기기 상태, 호스트 방화벽·허용/차단 목록·악성코드 방지 | 핵심 | ✅ |
| 05 | `secure-communication-channels.md` | 원격 접속(VPN·ZTNA·점프 서버)·관리 원격 접근, 음성·영상·협업, 백홀·위성, 제3자 연결 | 핵심 | ✅ |
| 06 | `wireless-security.md` | Wireless & Mobile Network Security: Wi-Fi(WPA2·WPA3), 무선 공격, Bluetooth·Zigbee, 위성, Li-Fi, 셀룰러 개요 | 핵심 | ✅ |
| 07 | `network-virtualization-edge.md` | 물리 분리(In-band·OOB·Air-gap)·논리 분리(VLAN·VPN·VRF·가상 도메인), 오버레이, 분산 방화벽, SDN·SD-WAN·NFV, VPC, CDN, 엣지, 융합 프로토콜 | 핵심 | ✅ |
| 08 | `network-attacks.md` | 정찰, 도청, 스푸핑, MITM, 세션 가로채기, DoS·DDoS·증폭, 라우팅 공격, 2계층 공격. 공격 유형 템플릿 | 핵심 | ✅ |
| 09 | `network-monitoring-operations.md` | 흐름·패킷·DNS 가시성, IDS·IPS 운영, 허니팟, 샌드박스 연계, 외부 보안 서비스, 트래픽 제어·용량·장애, 구성 관리 | 핵심 || ✅ |
| 10 | `network-security-in-practice.md` | Web·Cloud·5G·AI 적용, 점검 | 확장 || ✅ |

문서별 메모:
- 범위는 CISSP D4 전체(4.1~4.3), D7 7.7(방화벽·IDS/IPS·허용/차단 목록·제3자 보안 서비스·샌드박스·허니팟·악성코드 방지 — ML 도구는 Threat Detection 링크), D5 AAA 프로토콜. 지식베이스 문서에는 자격증 이름을 쓰지 않는다.
- Network Segmentation(SA 04)과 중복 서술하지 않는다: 영역 설계 원칙·DMZ·마이크로 세그멘테이션·관리망 분리는 링크, 07은 구현 기술. 방화벽 종류·정책 원칙은 SA 04 5.1, 03은 동작·배치·운영.
- Cloud Network Security(cloud-security/network-security)는 사업자별 구성 상세. 07은 VPC 일반 개념만.
- 06 셀룰러는 구조 개요만, 5G 위협·3GPP 기능은 5g-security 링크(TS 33.501 V19.7.0 기준판).
- 4.2.2 매체 물리 보호는 03, 시설 통제는 13 Physical.
- 03 방화벽: *SP 800-41 Rev. 1*이 다루는 기술(패킷 필터링·상태 추적·애플리케이션 방화벽·애플리케이션 프록시·전용 프록시·VPN·NAC·UTM·WAF·가상 인프라 방화벽, 별도로 호스트 기반·개인용 방화벽)을 기준으로. Circuit-Level Gateway를 이 문서의 분류처럼 쓰지 않는다. NGFW는 제품 범주. 04의 호스트 방화벽과 경계 유지.
- RFC 지위(Standards Track/Informational/BCP) 구분. NIST SP는 연방 배치 지침, 프로토콜 동작은 RFC·IEEE 기준.

### 13 Physical Security (`physical-security/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `physical-security-fundamentals.md` | 목표·인명 안전 우선, 물리 위협 분류, 통제 기능(억제·지연·탐지·평가·대응), 계층 방어, 물리 접근의 논리 통제 우회, 물리·정보 보안 결합 | 핵심 | ✅ |
| 02 | `site-facility-design.md` | 입지 선정, CPTED, 구역·동선, 건물 구조 약점, 배선실·IDF, 서버실·데이터센터, 매체 보관, 증거 보관, 제한·근무 구역 | 핵심 | ✅ |
| 03 | `perimeter-internal-controls.md` | 외곽 통제, 출입 통제 시스템·자격 증명, 보안 출입실·Tailgating, 방문자, 잠금장치·열쇠, Fail-safe·Fail-secure, 침입 탐지·영상 감시, 근무 구역 보안 | 핵심 | ✅ |
| 04 | `power-environmental-controls.md` | 전원 이상 종류, UPS·발전기·이중 급전·PDU, 비상 전원 차단, HVAC·온습도·정전기·냉각, 누수·수해, 자연·인위적 재해, 설비 감시 | 핵심 | ✅ |
| 05 | `fire-protection.md` | 화재 요소·예방, 감지기·경보, 화재 등급, 스프링클러 4방식, 가스계 소화와 사람의 안전, 장비 피해 최소화, 국가별 소방 기준 | 핵심 | ✅ |
| 06 | `personnel-safety-emergency.md` | 비상 관리(계획·대피·인원 확인·연락·훈련), Duress, 출장·여행 보안, 근무자 안전, 교육 연결(내부자·소셜 미디어·MFA 피로) | 핵심 | ✅ |
| 07 | `physical-security-operations.md` | 출입 기록 검토, 경보 감시·대응, 출입 수단 발급·회수, 설비 점검·시험, 승인된 물리 침투 시험, 물리 사고 대응, 공동 시설·시설 공급자 | 핵심 | ✅ |
| 08 | `physical-security-in-practice.md` | 사무실·데이터센터·클라우드·5G 기지국/엣지·AI 연산 시설 적용, 점검 | 확장 | ✅ |

문서별 메모:
- 범위는 CISSP D3 3.8·3.9(3.9.1~3.9.9), D7 7.14(7.14.1~2)·7.15(7.15.1~4, 7.15.2 교육은 GRC Security Awareness & Training 링크), D5 5.1.4 Facilities. CCSP D3 3.2·3.4.1과도 연결. 지식베이스 문서에는 자격증 이름을 쓰지 않는다.
- 인명 안전 최우선. Fail-safe(전원 상실 시 풀림)·Fail-secure(잠김) 출입문은 Saltzer·Schroeder의 Fail-safe Defaults와 다른 개념임을 03에서 밝힌다(LESSONS 1절).
- 통제 기능(억제·지연·탐지·평가·대응)은 개념 모델이며 표준 분류 아님. Control Frameworks의 통제 기능(예방·탐지·교정·억제·복구·보완·지시)과 섞지 않는다.
- 화재·인명 안전 코드(NFPA)는 미국 코드, 국내는 소방 법령·화재안전기준 우선. 설치 수치는 쓰지 않거나 국가·코드를 밝힌다. 법률 자문 아님.
- 데이터센터 등급 체계는 규격·인증 기관마다 다르다. 특정 사업자의 등급 명칭을 일반 표준처럼 쓰지 않는다.
- 매체 삭제는 Media Sanitization, 증거 수집·관리 연속성은 Incident Response 3.7, 연속성 계획은 BC. README "겹치기 쉬운 주제의 분리" 표를 따른다.
- 제조사·제품명 없이 일반화한다.
- README 검증 반영 메모: 01 탐지 후 남은 지연 시간 > 대응 시간(탐지 위치·경보 전달·평가·출동 포함, 개념적 설계 관계). 03 Fail-safe/Fail-secure와 피난 방향 탈출 가능성은 별도 검토(Fail-secure라도 내부에서 기계식 해제 가능). 04 전력 품질 분류는 IEEE 1159 계열 관점, Surge(과도)≠Swell(지속 상승). 05 준비작동식 단일·이중 인터록, 감지기 세부(공기흡입형·빔형·정온식·차동식·UV/IR). 07 Recommended≠Allowable. ISMS-P 항목명은 공식 안내서 명칭으로 쓴다.

### References — 하위영역 작성 시 파일명 확정

| 하위영역 | 다룰 범위 | 주요 기준 |
|---|---|---|
| References | NIST SP·FIPS·OWASP 등 공통 표준 정의집 | 각 하위영역 "기준 표준" 표에서 모음 |

### 완료 하위영역 파일 (교차 링크용)

- Cryptography: cryptography-overview, symmetric-encryption, hashing-mac, asymmetric-encryption, digital-signature, key-exchange, key-management, tls-overview, cryptography-in-practice
- PKI & Identity: identity-fundamentals, authentication-methods, fido2-webauthn-passkey, pki-certificates, oauth2-oidc, token-security, federation-sso, enterprise-identity, workload-identity, session-token-lifecycle, identity-attacks, digital-credentials
- Access Control: access-control-fundamentals, dac-mac, rbac, abac-pbac, rebac, policy-engines, least-privilege, pam, authorization-attacks, access-control-in-practice
- Threat Modeling: threat-modeling-fundamentals, stride, attack-trees, threat-modeling-methodologies, risk-assessment, risk-scoring, risk-treatment, threat-modeling-in-practice

## 2. 5G Security (`5g-security/`) — ✅ (5단계 완료)

- 방침(사용자 확정): ① 위협 이슈 **100건 전체를 유지**한다(원천 `subject/subject-list.md`의 규격·자료 매핑). 이슈마다 파일을 만들지 않고 카테고리 README의 **이슈 카탈로그 표**(번호·이슈·설명·규격·자료·상세 문서)로 보여 주며, 상세 문서는 대표 이슈부터 단계적으로 쓴다. 옛 스텁 98건은 삭제(원천 데이터는 subject에 보존), 외부 링크 100곳은 카테고리 README로 재지정했다. ② **Fundamentals 먼저**(8건), 그다음 카테고리당 대표 상세 문서 1건(01은 2건, 총 11건). ③ 기존 완성 3건(SUPI Exposure, False Base Station, 5G-AKA Attack Surface)은 새 템플릿으로 재작성. ④ PQC는 5G Fundamentals 완료 후.
- 기준판: *3GPP TS 33.501 V19.7.0 (Release 19)*. 원천: `subject/subject-list.md`, `subject/5G_Security.md`(참조 코드 US-N·EU-N·P-N은 옛 방식 — 새 문서는 표준·자료·출처 등급 방식).
- 상태: 문서 작성·검증 완료 — Fundamentals 8/8, 위협 상세 문서 47편(대표 11 + 전체 상세화 36, 카탈로그 100건 모두 연결), References 정리. README 큰그림(영역·Fundamentals·Security Risks)과 카테고리 README 정비는 외부 검증 기록 없음(필요 시 검증 요청).

### Fundamentals 8건 (`5g-security/fundamentals/`, 파일명 kebab-case — `NN-MM-`은 위협 전용)

| 순서 | 파일 | 범위 | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `5g-security-architecture.md` | 시스템 구성, SBA·사용자 평면, 보안 영역 6구분, 신뢰 경계, 4G 대비 | 핵심 | ✅ (검증 반영) |
| 02 | `subscriber-identity-privacy.md` | SUPI·SUCI·5G-GUTI, SUCI 보호 방식, 홈망 복원, 임시 식별자 갱신, 한계 | 핵심 | ✅ (검증 반영) |
| 03 | `authentication.md` | 5G-AKA, EAP-AKA', 홈망 제어, 인증 결과 확인, 2차 인증 개요 | 핵심 | ✅ (검증 반영) |
| 04 | `key-hierarchy.md` | 키 계층·파생·갱신, 이동 시 키 연쇄 (기존 `01-01-5G_Key_Hierarchy.md` 재작성·개명 완료, 인바운드 링크 재지정 완료) | 핵심 | ✅ (검증 반영) |
| 05 | `nas-access-stratum-security.md` | NAS 보안 모드·알고리즘 협상, RRC·사용자 평면 보호, UP 무결성 지원/활성화 구분 | 핵심 | ✅ (검증 반영) |
| 06 | `sba-network-domain-security.md` | SBI 전송 보호·인가, 토큰, NRF, SEPP·로밍, 코어 구간 보호 | 확장 | ✅ (검증 반영) |
| 07 | `slicing-virtualization-oran-security.md` | 슬라이스 격리·2차 인증, 가상화 기반 신뢰, O-RAN 보안 구조 개요 | 확장 | ✅ (검증 반영) |
| 08 | `5g-security-in-practice.md` | SCAS·NESAS, 점검 방법, 위협 문서 연결, Web·Cloud·AI 적용 | 확장 | ✅ (검증 반영) |

### 위협 상세 문서 (`security-risks/NN-*/NN-MM-Issue_Name.md`, 카탈로그 100건 중 문서화 대상)

대표(★) 문서 11편(01 카테고리는 2편)을 먼저 쓴다. 상세 문서는 이슈 번호·이름 파일명(`NN-MM-Issue_Name.md`)을 쓰고, 원인·대응이 같은 이슈는 한 문서에서 함께 다룰 수 있다(카탈로그 행의 "상세 문서" 열이 같은 문서를 가리킨다). 첫 문서 이름 후보:

| 카테고리 | 대표 문서 | 함께 다룰 수 있는 이슈 |
|---|---|---|
| 01 UE & Privacy | ★`01-01-SUPI_Exposure` ✅(재작성·검증 반영) | `01-05-False_Base_Station`(01-02 IMSI/SUPI Catching 함께; 01-06 Rogue gNB 중 망 연결형은 04-01과 함께) ✅(재작성·검증 반영) |
| 02 Auth & NAS | ★`02-01-5G-AKA_Attack_Surface` ✅(재작성·검증 반영) | |
| 03 RAN | ★`03-01-RF_Jamming` ✅(검증 반영) | 03-02~03-04 채널별 재밍 |
| 04 gNB Interfaces | ★`04-01-gNB_Impersonation` ✅(검증 반영) | 01-06 Rogue gNB 중 망 연결형 |
| 05 Core | ★`05-09-GTP-U_Spoofing` ✅(검증 반영) | 05-10 PFCP Manipulation |
| 06 SBA | ★`06-06-OAuth_Token_Abuse`(인바운드 링크 최다) ✅(검증 반영) | |
| 07 Slicing | ★`07-03-Slice_Isolation_Failure` ✅(검증 반영) | 07-01·02·08 |
| 08 NFV & Cloud | ★`08-01-VM_Escape` ✅(검증 반영) | 08-02 Container Escape, 08-03 Hypervisor |
| 09 O-RAN | ★`09-01-Near-RT_RIC_Compromise` ✅(검증 반영) | 09-02 Malicious xApp |
| 10 V2X & Supply Chain | ★`10-04-Supply_Chain_Compromise` ✅(검증 반영) | |

### 전체 상세화 묶음 계획 (사용자 확정: 100건 전부 상세화, 3편씩 묶음 작성·검증)

남은 78건을 원인·대응 기준으로 36편에 배정한다. 파일명은 대표 이슈 번호·이름. 01-03·01-04는 기존 01-01에서 다룸(카탈로그 연결만), 01-15는 10-05에서, 05-08은 06-03에서 다룸.

| 회차 | 문서(다루는 이슈) |
|---|---|
| 1 ✅(검증 반영) | `01-07-Temporary_Identity_Tracking`(01-07·08·14), `01-09-SUPI-based_Paging`(01-09·10), `01-11-Initial_NAS_Information_Exposure`(01-11) |
| 2 ✅(검증 반영) | `01-12-NAS_Message_Tampering`(01-12·13), `02-02-EAP-AKA_prime_Attack`(02-02), `02-03-Authentication_DoS`(02-03·08·10) |
| 3 ✅(검증 반영) | `02-04-Authentication_Relay`(02-04), `02-05-Authentication_Context_Exposure`(02-05·06), `02-07-NAS_Security_Downgrade`(02-07) |
| 4 ✅(검증 반영) | `02-09-Deregistration_Abuse`(02-09), `03-05-PRACH_Attack`(03-05·06·15), `03-07-RRC_Manipulation`(03-07·08·09) |
| 5 ✅(검증 반영) | `03-10-MAC_CE_Abuse`(03-10·11), `03-12-Timing_Attack`(03-12·13·14), `04-02-NGAP_Flooding`(04-02·05·10) |
| 6 ✅(검증 반영) | `04-03-NGAP_Manipulation`(04-03·04), `04-06-F1-C_Attack`(04-06·07·08), `04-09-RAN_Configuration_Tampering`(04-09) |
| 7 ✅(검증 반영) | `05-01-AMF_DoS`(05-01·02·03), `05-04-UDM_Data_Exposure`(05-04·05), `05-06-AUSF_Attack`(05-06) |
| 8 ✅(검증 반영) | `05-07-PCF_Manipulation`(05-07), `06-01-NF_Impersonation`(06-01·10), `06-03-NRF_Compromise`(06-02·03·05-08) |
| 9 ✅(검증 반영) | `06-04-SBA_API_Abuse`(06-04·05), `06-07-HTTP2_DoS`(06-07·08·09), `07-04-Cross-Slice_DoS`(07-04·09) |
| 10 ✅(검증 반영) | `07-05-Slice_Configuration_Tampering`(07-05·06·07·10), `08-04-Container_Image_Tampering`(08-04·05), `08-06-Multi-Tenant_Isolation_Failure`(08-06·07) |
| 11 ✅(검증 반영) | `08-08-Orchestrator_Compromise`(08-08·09), `08-10-Hardware_Platform_Integrity_Failure`(08-10), `09-03-E2_Interface_Attack`(09-03·04) |
| 12 ✅(검증 반영) | `09-05-AI_ML_Model_Poisoning`(09-05), `10-01-V2X_Message_Spoofing`(10-01·02·03), `10-05-5G_Security_Misconfiguration`(10-05·01-15) |

- 문서가 생기면 카테고리 README의 "상세 문서" 열 `—`를 링크로 바꾸고, SUMMARY에 추가하고, 그 이슈를 가리키는 외부 링크(현재 카테고리 README 지정분)를 문서로 재지정한다.
- References 정리 ✅(US-N·EU-N·P-N 코드 방식 폐기, 카탈로그의 자료 약칭과 정합, 4개 하위 README 재작성, 검증 반영). 외부 영역 링크 정합 ✅(5G References에 다른 정의집 표).
- 순서: README 큰그림 검증 → Fundamentals 01~08 → 대표 상세 문서 11건(기존 3건 재작성 포함) → 나머지 이슈를 카탈로그 순서로 문서화.

## 3. Cloud Security (`cloud-security/`) — 🟡 (3단계, CCSP 범위)

로드맵(README 4. 콘텐츠 로드맵): Fundamentals → References → IAM → Cloud Native → Cloud Security Operations → Posture & Compliance → Assessment → Data Protection · Network Security.
범위 근거: CCSP Outline 세부 목표 184개 갭 분석(D1·D2 C13/P34/G13, D3·D4 C21/P25/G2, D5·D6 C18/P48/G10). C=기존 문서로 충분, P=일반 개념만 있고 클라우드 내용 없음, G=없음. 공개 문서에는 자격증 이름을 쓰지 않는다.
원칙: 일반 개념은 Security Fundamentals로 링크, 클라우드 문서는 "클라우드에서 달라지는 것 + 책임 주체"만. 사업자 이름 대신 일반화한 기능 이름. 국내 인증(ISMS-P·CSAP) 클라우드 항목은 나중에 추가(사용자 결정).

| 코드 | 하위영역 | 상태 | 문서 |
|:---:|---|:---:|:---:|
| 00 | Fundamentals | ✅ | 7/7 |
| — | References | ✅ | 1/1 (검증 반영) |
| 02 | IAM | ✅ | 4/4 |
| 01 | Cloud Native | ✅ | 5/5 |
| 07 | Cloud Security Operations | ✅ | 5/5 (검증 반영) |
| 05 | Posture & Compliance | ✅ | 6/6 (검증 반영) |
| 06 | Assessment | ✅ | 4/4 (검증 반영) |
| 03 | Data Protection | ✅ 작성·검증 반영 완료 (README·01~05) | 5/5 |
| 04 | Network Security | ✅ 작성·검증 반영 완료 (README·01~02) | 2/2 |

### 00 Fundamentals (`cloud-security/fundamentals/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|:---:|---|---|---|:---:|
| 01 | `cloud-computing-concepts.md` | 정의·필수 특성·멀티 테넌시, 역할, 활동·기능 유형, 서비스 범주, 배포 모델, 구성 기술 | 1.1.1~1.1.4, 1.2.1~1.2.4 | ✅ 검증 반영 |
| 02 | `shared-responsibility-model.md` | 범주별 책임 분담과 한계, 서비스·계약으로 경계 확인, 상속 통제·고객 통제, 운영 책임 vs 확인 책임 | 1.4.5, 1.1.2 보강 | ✅ 검증 반영 |
| 03 | `cloud-infrastructure-components.md` | 지역·가용 영역, 사업자 시설, 연산·저장·네트워크 구성요소, 테넌트 분리, 사업자 데이터센터 확인 | 3.1.1~3.1.5, 3.2.1 | ✅ 검증 반영 |
| 04 | `virtualization-security.md` | 하이퍼바이저 1·2형, VM 탈출, 가상 하드웨어 격리, 게스트 도구, 임시 연산, HSM·TPM·vTPM 경계, 클러스터 HA·자원 재배치·유지보수 모드, 게스트 가용성, 하드웨어 감시 | 1.3.5(일부), 3.1.4, 5.1.1, 5.1.4, 5.1.5, 5.2.6, 5.2.7, 5.2.9 | ✅ 검증 반영 |
| 05 | `management-plane-security.md` | 관리 평면 구성, 일정·오케스트레이션·유지보수, 관리 도구 설치·구성, 위협, 보호 원칙 | 3.1.6, 5.1.3, 5.2.11 | ✅ 검증 반영 |
| 06 | `cloud-threats-risks.md` (공격 유형 템플릿) | 클라우드 고유 위험(공유 기술·사업자 내부자·가시성·관할), 대표 공격 유형과 시나리오, 대응 | 1.3.6, 3.3.2, 4.3.1 | ✅ 검증 반영 |
| 07 | `secure-cloud-design.md` | 공통 고려사항, 기능적 보안 요구·종속, 설계 원칙·참조 아키텍처·아키텍처 프레임워크, 관련 기술 영향, 비용·편익(CBA·ROI) | 1.2.5, 1.2.6, 1.4.3, 1.4.4, 1.4.6 | ✅ 검증 반영 |

문서별 메모:
- 01: *NIST SP 800-145*(5 특성·3 서비스 모델·4 배포 모델)과 *ISO/IEC 22123*(멀티 테넌시 포함, 역할·활동·기능 유형) 분류를 구분해 쓴다. 멀티 클라우드는 정의 밖 용어. *NIST SP 500-292* 행위자 5종.
- 04: *SP 800-125*, *SP 800-125A Rev. 1*, *SP 800-125B*.
- 07: 사업자 아키텍처 프레임워크(Well-Architected 계열)는 일반화. SANS 원칙·CSA Enterprise Architecture는 명칭만.

### 02 IAM (`cloud-security/iam/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|:---:|---|---|---|:---:|
| 01 | `cloud-iam-fundamentals.md` | 신원 유형(사람·그룹·역할·서비스 신원·사업자 서비스 신원), 장기·임시 자격 증명, 계정·조직 구조·관리 계정, 정책 유형(신원·자원·조직 상한·권한 경계·세션)과 조건, 평가 논리, 식별·인증·인가, 책임 분담 | 1.3.2, 3.4.3 | ✅ 검증 반영 |
| 02 | `cloud-federation-workload-identity.md` | IdP 연합(SAML·OIDC), SSO·MFA 적용 위치, 프로비저닝·회수(SCIM), SaaS 테넌트 신원 연동, 교차 계정 위임·외부 식별자, 실행 환경 서비스 신원·메타데이터, 외부 워크로드 토큰 교환 | 4.7.1~4.7.4(클라우드 보강), 1.3.2(서비스 접근) | ✅ 검증 반영 |
| 03 | `cloud-privileged-access.md` | 최고 권한 계정, 관리 접근 경로(콘솔·API·RDP·SSH·직렬 콘솔·세션 관리·점프 서버·가상 클라이언트), 필요 시점 권한·승인, 비상 접근, 세션 기록 | 5.2.1, 3.1.6(접근), 1.3.2(특권 접근) | ✅ 검증 반영 |
| 04 | `cloud-iam-attacks.md` (공격 유형 템플릿) | 권한 상승 경로, 장기 키 유출, 메타데이터 악용, Confused Deputy, 교차 계정 신뢰 오용, 연합 신뢰 변조, 백도어 신원 지속성, 예방·탐지·시험 | 1.3.2, 3.4.3 | ✅ 검증 반영 |

문서별 메모:
- 정책 언어·평가 논리는 사업자별 정의(공통 표준 없음) → 여러 사업자에 공통인 형태로 일반화, 사업자 동작은 예시로만. 기존 SF 문서(rbac 3.x·access-control-in-practice 3.3)에 AWS 예시가 있으므로 그 문장과 충돌하지 않게.
- 4.7.5 CASB는 `asset-data-security/data-protection-technologies.md` 3.3, 4.7.6은 Data Protection(비밀·키·인증서).
- 04 ATT&CK은 기법명만(ID는 PROGRESS).

### 01 Cloud Native (`cloud-security/cloud-native/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|:---:|---|---|---|:---:|
| 01 | `cloud-application-development.md` | 클라우드 개발 기초, 흔한 실수, 인프라 코드·구성 관리·버전, 설정 차이(드리프트), CI/CD 기능·비기능 시험, 외부 소프트웨어(마켓플레이스 이미지·템플릿·SaaS 연동) 관리 | 4.1.1, 4.1.2, 4.3.5, 4.4.1, 4.5.3 | ✅ 검증 반영 |
| 02 | `container-security.md` | OCI 규격 역할, 이미지·기반 이미지·검사·서명, 레지스트리·배포 시점 확인, 이미지 안 비밀 값, 컨테이너 격리·권한 축소, 컨테이너 탈출, 샌드박스, 호스트 강화, 컨테이너 단위 런타임 감시, 불변 인프라 | 1.3.5, 1.3.7(불변·강화), 4.6.3, 4.6.4 | ✅ 검증 반영 |
| 03 | `kubernetes-security.md` | 제어 평면·API 서버 접근, 인증·클러스터 RBAC, 서비스 계정·클라우드 IAM 연결, 어드미션 제어·Pod 보안 기준, 네트워크 정책, Secret, 노드, 감사 로그, 클러스터 단위 런타임 탐지, 관리형 K8s 책임 분담(서비스 모드별)·두 관리 영역(사업자 API·K8s API)과 IAM 연동 | 4.6.4 | ✅ 검증 반영 |
| 04 | `serverless-security.md` | 함수 실행 모델·책임, 이벤트 입력, 함수 권한, 실행 환경 재사용·상태 잔존, 의존성·계층, 실행 시간·동시성, 비용 남용, 관측성 | 1.3.5(서버리스) | ✅ 검증 반영 |
| 05 | `microservices-service-mesh.md` | 마이크로서비스 위험, 서비스 신원·mTLS, 서비스 간 인가, 게이트웨이 vs 메시, 프록시 배치, 메시 제어 평면(인증서 발급·갱신·정책 배포·권한·변경 감시), 내부 흐름 관찰 | 4.6.4(마이크로서비스) | ✅ 검증 반영 |

문서별 메모:
- 제품명(컨테이너 엔진·런타임·메시·샌드박스 구현) 미기재, Kubernetes는 오픈소스 프로젝트 자체 개념으로. 관리형 K8s 차이는 책임 분담으로만 일반화(rules-authoring 5절 사업자·제품 중립).
- 기준: SP 800-190, 800-204·204A·204B·204C·204D, 800-218, NSA·CISA Kubernetes Hardening Guide, OCI 규격, Pod Security Standards, CIS, CCM 4.1, CNCF 백서, ATT&CK Containers.
- 5G 08-nfv-cloud(위협 문서)와 중복 서술 없이 링크.
- 배치(README 검증 반영): 이미지 빌드=01 파이프라인, 검사·서명·레지스트리·배포 시점 확인=02, 런타임 감시 02 컨테이너/03 클러스터.

### 07 Cloud Security Operations (`cloud-security/cloud-security-operations/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|---|---|---|---|---|
| 01 | `cloud-logging-monitoring.md` | 로그 원천 7종, 생성·활성화·전달·보존 구분, 이벤트 출처·속성(신원·주소·지리 위치·시간·요청 문맥), 계정·지역 간 중앙 수집, 저장소 접근 통제·무결성·변경 방지, 데이터 이벤트 추적성·책임 추적성, 감사 수단(수집·상관분석·패킷 수집), 성능·용량 감시, 기록 비용·용량 | 2.8.1, 2.8.2, 3.4.4, 5.2.8, 5.6.3 | ✅ 검증 반영 |
| 02 | `cloud-threat-detection.md` | 사업자 탐지 기능 vs 자체 규칙, 신원·관리 평면 탐지 신호, ATT&CK 클라우드 플랫폼 커버리지, 보안 통제 상태·경보 감시(방화벽·IDS·IPS·보안 그룹·유인 시스템), ML·AI 이상 탐지 쓰임과 한계, SIEM·위협 인텔리전스 연동, SOC 클라우드 원천 | 1.6.1, 5.6.1, 5.6.2, 5.6.3 | ✅ 검증 반영 |
| 03 | `cloud-incident-response.md` | 준비(대응 권한·계정·도구·기록 사전 배치·시험), 격리 수단과 부작용·격리와 증거 보존 병행(스냅숏은 보존 수단), SOAR 범위·승인 조건, 근절·재배포 복구, 사업자 지원·통지, 관련자 소통 5종 | 1.6.3, 5.3.5, 5.5.1~5.5.5, 5.6.4 | ✅ 검증 반영 |
| 04 | `cloud-forensics.md` | 포렌식 준비도(SP 800-201), 제약(물리 접근·휘발성·멀티 테넌시·관할·분산 증거·시간 정보), 사업자 내부 자료 vs 고객 조회 가능 플랫폼 자료, 증거 유형별 한계(스냅숏=메모리 없음), 서비스 모델별 수집 범위, 수집 방법(스냅숏·메모리·로그·관리 기록·사업자 자료), 증거 관리·관리 연속성·부인방지·무결성, 27037/27041/27042/27043 역할, CSA, 계약상 포렌식 요구 | 2.8.3, 5.4.1~5.4.3, 6.1.5 | ✅(검증 반영) |
| 05 | `cloud-service-management.md` | 서비스 관리 12 프로세스의 클라우드 적용·보안 접점, 사업자 공지·변경 연결, 운영 통제 프레임워크(NIST·ISO·CIS Controls·COBIT·COSO·HIPAA 예·ITIL·20000-1) 관계 | 5.3, 5.3.1~5.3.12 | ✅(검증 반영) |

- 기준: SP 800-61r3, CSF 2.0, 800-92(+r1 Draft), 800-137, 800-86, NIST IR 8006, SP 800-201, ISO/IEC 27037·27041·27042·27043·27035, 20000-1, ITIL, CCM 4.1, CSA Security Guidance, ATT&CK.
- 5.6.5 취약점 평가 → Posture & Compliance(cspm), 5.6.6 침투 시험 → Assessment. eDiscovery·관할 → Posture & Compliance(cloud-legal-privacy).
- 계층별 탐지 신호는 앞선 문서(관리 평면 5.1, 위협 5.2, IAM 04, CN 02 3.7·03 3.8·04 3.8·05 3.6)에 있으므로 02는 모아 운영하는 방법만.

### 05 Posture & Compliance (`cloud-security/posture-compliance/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|---|---|---|---|---|
| 01 | `cloud-secure-configuration.md` | 안전한 기본 설정·서비스 기본값 확인, 보안 위생(패치·기준선·불변·강화), OS·컨테이너 호스트·가상화 호스트 강화 기준선과 감시·시정, 골든 이미지, 예방·탐지 가드레일, 설정 기준 자료 선택·적용, 예외·갱신 | 1.3.7, 5.1.2, 5.2.4 | ✅(검증 반영) |
| 02 | `cspm-continuous-compliance.md` | CSPM 개념·한계, 점검 범위, 발견사항 우선순위·시정·자동 시정 조건, 워크로드 취약점 평가(에이전트·스냅숏·이미지), 예외·위험 수용, 지속적 모니터링·증거 | 5.6.5 | ✅(검증 반영) |
| 03 | `cloud-assurance-certifications.md` | 평가 기준 대조, 보증 자료 종류(인증·보증 보고서·자가 평가), STAR·CAIQ, 27017·27018과 인증 범위, CC·FIPS 140 의미와 한계, 보고서 범위 제한, 지속 확인 | 1.5.1, 1.5.2 | ✅(검증 반영) |
| 04 | `cloud-audit.md` | 감사 요구 영향, 감사 권리 제약·보고서 활용, 가상화·클라우드 보증 과제, 갭 분석·RCSA, 감사 계획, 내부 ISMS·내부 통제, 정책 계층, 이해관계자, 규제 산업(NERC CIP·HIPAA·HITECH·PCI 예), 분산 IT | 6.3.1~6.3.13 | ✅(검증 반영) |
| 05 | `cloud-legal-privacy.md` | 법 충돌·데이터 위치, 클라우드 고유 법적 위험, eDiscovery(27050·CSA)·법적 보존, 개인정보 기준(27018·GAPP·GDPR)·사업자 역할, 투명성 요구(침해 통지·SOX·GDPR)·사업자 통지 연계 | 6.1.1, 6.1.2, 6.1.4, 6.2.4, 6.4.3 | ✅(검증 반영) |
| 06 | `cloud-contracts-vendor-management.md` | SLA·MSA·SOW·서비스 수준 정의(19086), 공급자 평가·종속·존속·에스크로, 계약 조항 11종, 공급망·하위 처리자(27036), 위험 환경 평가 | 6.4.7, 6.5.1~6.5.4 | ✅(검증 반영) |

- 기준: CIS Benchmarks·Controls, SP 800-70 Rev. 5·800-128·800-40 Rev. 4·800-137·800-144, CCM 4.1·CAIQ·STAR, 27017·27018·27001·15408·FIPS 140-3, SSAE·SOC·ISAE 3000/3402, 27050, GAPP, 19086, 27036.
- 국내 인증(ISMS-P·CSAP) 클라우드 항목은 나중에 추가(사용자 결정) — README 3절에 '작성 예정'으로 표시.
- SF 보강(compliance-audit 6.3.4~6.3.7, legal 6.1.4·6.3.12·6.4.3, personnel-third-party 6.5.1~6.5.3)과 중복되지 않게 클라우드 고유 내용만.

### 06 Assessment (`cloud-security/assessment/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|---|---|---|---|---|
| 01 | `cloud-risk-assessment.md` | 범위·입력(공동 책임·보증 자료·가시성 한계·위협), 위험 식별·분석, 처리 전략(회피·완화·전가·공유·수용)과 클라우드 선택(출구·다중 지역·계약·고객 통제), 사업자 위험 관리 프로그램 평가(통제·방법론·정책·위험 프로파일·위험 성향) | 3.3.1, 3.3.3, 6.4.1 | ✅(검증 반영) |
| 02 | `cloud-security-checklist.md` | 영역별 점검 항목·통과 기준, CCM·CIS·ATT&CK 연결, 증거 유형, 자동/수동 구분 (점검 템플릿) | — | ✅(검증 반영) |
| 03 | `cloud-penetration-testing.md` | 범위(관리 평면·신원·워크로드·서비스 설정·SaaS), 사업자 시험 정책·허용/금지 활동, 계획·교전 규칙, 공격 경로 시험, 탐지 검증, 결과·자격 증명 처리 | 5.6.6 | ✅(검증 반영) |
| 04 | `cloud-assessment-report.md` | 보고서 구성, 발견사항 양식, 위험 등급, 공동 책임 표시, 시정 추적·재평가, 보고 대상별 정리 (점검 템플릿) | — | ✅(검증 반영) |

- 기준: SP 800-30 Rev. 1, 27005, SP 800-161 Rev. 1, CCM 4.1·CAIQ, CIS Benchmarks, SP 800-53A Rev. 5, SP 800-115, ATT&CK, OWASP WSTG.
- 일반 방법(SF risk-assessment·risk-scoring·risk-treatment·security-testing)과 P&C(기준선·CSPM 취약점 평가·보증 자료·감사·계약 위험 환경)는 링크로만. 5.6.5는 P&C 02.
- 사업자 침투 시험 정책은 사업자별 이용 조건 — 기능명·정책명 없이 '허용·금지 활동·사전 승인 여부는 사업자·서비스별'로 쓴다.

### 03 Data Protection (`cloud-security/data-protection/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 대상 세부 목표 | 상태 |
|---|---|---|---|---|
| 01 | `cloud-storage-security.md` | 저장소 유형(객체·볼륨·파일·DB·임시·장기·원시)과 유형별 위협, 공개 설정·접근 경로(정책·서명 기반 접근 주소), 스냅숏·복제본 노출, 임시 저장소 잔존, 데이터 분산의 보안 영향, 서비스 모델별 책임 | 2.2.1, 2.2.2, 2.1.2, 3.1.5, 3.4.2 | ✅ 검증 반영 |
| 02 | `cloud-encryption-key-management.md` | 저장·전송 중 암호화, 서버 측·클라이언트 측, 키 통제 방식(사업자 관리·고객 관리·외부 키 저장소·BYOK), 키 관리 서비스·클라우드 HSM 책임 경계, 키 권한 분리·회전·폐기·암호 삭제, 해시 무결성 쓰임, 한계 | 1.3.1, 2.3.1, 2.3.2, 3.4.2 | ✅ 검증 반영 |
| 03 | `cloud-secrets-certificates.md` | 비밀 종류·유출 경로, 관리 서비스·주입·회전·단기 자격 증명, 코드·이미지·IaC·로그의 비밀, 인증서 발급·갱신·폐기·자동화·만료 장애, 사설 CA | 2.3.6, 4.7.6, 2.6.2 | ✅ 검증 반영 |
| 04 | `cloud-data-governance.md` | 수명주기 단계별 통제, 위치·지역·계정 간 흐름, 구조·반정형·비정형 발견, 매핑·태깅, 마스킹·토큰화·DLP 배치, SaaS 문서 권한(IRM) | 1.4.1, 2.1.3, 2.3.3~2.3.5, 2.4.3, 2.5.2, 2.6.1 | ✅ 검증 반영 |
| 05 | `cloud-backup-archive-retention.md` | 백업·스냅숏·복제·아카이브 구분, 보존·수명주기 규칙, 변경 불가 저장·객체 잠금, 계정·키 분리 백업, 법적 보존 구현, 복구 시험, 호스트·게스트 OS 백업·복구, 삭제·잔존 사본 | 2.7.3, 2.7.4, 5.2.10 | ✅ 검증 반영 |

- 기준: SP 800-57 Pt1 Rev. 5, FIPS 140-3, 27040, SP 800-209, 27017, 27018, CCM 4.1(CEK·DSP·BCR), SP 800-88 Rev. 2, SP 800-34 Rev. 1, RFC 5280·8555, ATT&CK.
- 2.8(데이터 이벤트 추적성)은 CSO 01, 2.7.1·2.7.2 일반은 SF retention·sanitization, 2.9(AI·ML 데이터)는 AI 4단계, 2.4.1·2.4.2·2.4.4·2.5.1·2.5.3은 SF data-protection-technologies·data-classification(+04에서 클라우드 적용).
- 사업자 기능명(키 서비스명·잠금 모드명) 미기재. 고객 관리 키·암호 삭제·보존 잠금의 효과는 조건부로(rules-authoring 5절).

### 이후 하위영역 계획 (README 큰그림 때 확정)

| 하위영역 | 계획 문서 | 대상 세부 목표 |
|---|---|---|
| References | `references/README.md` 경량 정의집 | — |
| IAM | `cloud-iam-fundamentals` (신원 유형·계정·조직 구조·정책 모델·평가 논리), `cloud-federation-workload-identity` (인력 연합·교차 계정 위임·워크로드 연합), `cloud-privileged-access` (최고 권한 계정·관리 접근 경로·점프 서버·세션 관리·직렬 콘솔·비상 접근), `cloud-iam-attacks` (권한 상승·키 유출·Confused Deputy·교차 계정 신뢰 오용) | 1.3.2, 3.4.3, 5.2.1, 3.1.6(접근) |
| Cloud Native | `cloud-application-development` (개발 기초·흔한 실수·IaC·아티팩트 버전·드리프트·CI/CD 기능·비기능 시험·마켓플레이스·SaaS 연동), `container-security` (이미지·레지스트리·런타임·샌드박스·불변 인프라), `kubernetes-security`, `serverless-security`, `microservices-service-mesh` | 4.1.1, 4.1.2, 4.3.5, 4.4.1, 4.5.3, 4.6.3, 4.6.4, 1.3.5, 1.3.7(불변) |
| Cloud Security Operations | `cloud-logging-monitoring` (로그 원천·이벤트 속성·수집·보관·분석·성능·용량), `cloud-threat-detection` (네이티브 탐지·ML·SOC 원천·ATT&CK Cloud), `cloud-incident-response` (격리 수단·SOAR·사업자·고객·파트너·규제기관 소통), `cloud-forensics` (수집·증거 관리·스냅숏·메모리·27037/27041/27042/27043·CSA), `cloud-service-management` (ITIL·*ISO/IEC 20000-1* 12개 프로세스의 클라우드 적용) | 1.6.1, 1.6.3, 2.8.1~2.8.3, 3.4.4, 5.2.8, 5.3.x, 5.4.x, 5.5.1~5.5.3, 5.6.1~5.6.4, 6.1.5 |
| Posture & Compliance | `cloud-secure-configuration` (기본 보안 설정·가드레일·기준선·골든 이미지·드리프트·CIS), `cspm-continuous-compliance` (지속 점검·워크로드 취약점 평가), `cloud-assurance-certifications` (기준 대조·CSA STAR·CAIQ·27017·27018·CC·FIPS 140·보고서 종류·범위 제한), `cloud-audit` (감사 요구 영향·감사 권리 제약·갭 분석·RCSA·감사 계획·클라우드 정책·분산 IT·규제 산업), `cloud-legal-privacy` (관할 충돌·법적 위험·eDiscovery(27050)·27018·통지 연계), `cloud-contracts-vendor-management` (SLA·MSA·SOW·종속·존속 가능성·에스크로·계약 조항·위험 환경) | 1.3.7, 1.5.x, 5.1.2, 5.2.4, 5.6.5, 6.1.1, 6.1.2, 6.1.4, 6.2.4, 6.3.2~6.3.7, 6.3.10, 6.3.12, 6.3.13, 6.4.3, 6.4.7, 6.5.1~6.5.3 |
| Assessment | `cloud-risk-assessment` (공동 책임·보증 자료·가시성 반영, 처리·출구 전략, 사업자 위험 프로그램 평가), `cloud-security-checklist`, `cloud-penetration-testing` (사업자 정책·범위), `cloud-assessment-report` | 3.3.1, 3.3.3, 5.6.6, 6.4.1 |
| Data Protection | `cloud-storage-security` (저장소 유형·위협·분산·공개 설정·스냅숏), `cloud-encryption-key-management` (서버·클라이언트 측 암호화·사업자/고객 관리 키·BYOK·HYOK·키 관리 서비스·클라우드 HSM), `cloud-secrets-certificates`, `cloud-data-governance` (단계별 통제·지역·계정 간 흐름·반정형 데이터 발견·데이터 매핑·SaaS IRM), `cloud-backup-archive-retention` (스냅숏·이미지 백업·아카이브 계층·객체 잠금·법적 보존) | 1.3.1, 1.4.1, 2.1.2, 2.1.3, 2.2.x, 2.3.1, 2.3.6, 2.4.3, 2.5.2, 2.6.x, 2.7.3, 2.7.4, 3.1.5, 3.4.2, 4.7.6, 5.2.10 |
| Network Security | `cloud-network-architecture` (가상 사설 네트워크·서브넷·라우팅·피어링·전송 허브·사설 엔드포인트·DHCP 옵션·DNS·사업자 VPN·전용 회선), `cloud-network-controls` (보안 그룹·네트워크 ACL·클라우드 방화벽·트래픽 미러링·인라인 검사·지오펜싱·점프 서버·관리형 WAF·LB·API 게이트웨이·DAM·XML 방화벽·DDoS 방어) | 1.3.4, 3.1.2, 4.6.1, 5.2.2, 5.2.3 |
| AI Security (4단계) | ML 데이터·모델 보호, AI 윤리·규제 — CCSP 맵은 4단계 전까지 페이지 안 짧은 설명 | 1.6.2, 1.6.4, 1.6.5, 2.9.1, 2.9.2 |

### Security Fundamentals 보강 (클라우드와 무관한 일반 공백)

| 대상 문서 | 보강 내용 | 세부 목표 |
|---|---|---|
| `secure-development/secure-development-fundamentals.md` | 폭포수와 애자일 방법론 비교 | 4.2.2 |
| `threat-modeling/threat-modeling-methodologies.md` | ATASM | 4.3.2 |
| `secure-development/secure-coding.md` | SAFECode 실천 지침 | 4.3.4 |
| `secure-development/security-testing.md` | QA와 보안 검증의 관계 | 4.4.3 |
| `network-security/network-components.md` | DAM·XML 방화벽(일반 개념) | 4.6.1 |
| `governance-risk-compliance/privacy.md` | 계약상·규제상 개인정보 구분(PHI·PII), FERPA·PIPEDA·HIPAA·DPDP, GAPP | 6.2.1, 6.2.2, 6.2.4 |
| `governance-risk-compliance/compliance-audit.md` | 감사 계획, SSAE·ISAE 보고서 체계, 갭 분석·RCSA | 6.3.4~6.3.7 |
| `governance-risk-compliance/legal-regulatory-investigations.md` | SOX, *ISO/IEC 27050*, 27041·27042·27043, 규제 산업(NERC CIP·HITECH) | 6.1.4, 6.1.5, 6.3.12, 6.4.3 |
| `governance-risk-compliance/personnel-third-party-security.md` | MSA·SOW, 종속·존속 가능성·에스크로, 사이버 보험 | 6.5.1~6.5.3 |

처리 결과 (✅ 검증 반영):
- 이미 있음 → 닫음: 폭포수·애자일(secure-development-fundamentals 3.3), QA(secure-development-fundamentals 3.1·3.5, security-requirements 3.6, security-testing 3.8 — D4 4.4.3이 연결), DAM·XML 방화벽(data-protection-technologies, cloud-network-controls 3.8·3.9 — 일반 개념으로 서술됨).
- 클라우드 문서가 일반 수준으로 다룸 → 관련 문서 링크만 추가: legal-regulatory-investigations(SOX·27050·27037~27043·NERC CIP·HITECH → cloud-legal-privacy·cloud-audit 3.8·cloud-forensics 5.1), personnel-third-party-security(MSA·SOW·종속·에스크로·보험 → cloud-contracts-vendor-management).
- 새로 보강 ✅: threat-modeling-methodologies 3.8 ATASM(기존 3.8 → 3.9, 개요·선택 표·출처 행), secure-coding 5.3 SAFECode 행·출처, privacy 3.1 GAPP·3.3 PIPEDA·DPDP 행·FERPA·규제 대상 vs 계약상 데이터(PHI·PII·PCI DSS)·출처, compliance-audit 3.2 갭 분석·RCSA·5.4 SSAE·ISAE 3000/3402·출처. CCSP D4 4.3.2·4.3.4, D6 6.2.4·6.3.6 연결과 D6 커버리지 문구 갱신.

- 보강은 해당 클라우드 하위영역을 쓸 때 함께 한다(클라우드 문서가 링크할 일반 개념을 먼저 채움).

## 4. AI Security (`ai-security/`) — 🟡 (4단계, Fundamentals ✅ 7/7, LLM Security ✅ 11/11, AI Security Assessment ✅ 7/7 문서 작성, ML Security ✅ README·01~06 검증 반영, AI Governance & Risk 🟡 README·01~04)

로드맵(README 5. 콘텐츠 로드맵): Phase 1 Fundamentals → 2 LLM Security(OWASP LLM Top 10 2026) → 3 AI Security Assessment(AISVS 1.01) → 4 AI Governance & Risk → 5 ML Security & AI Infrastructure → 6 Telecom AI Security.

### 00 Fundamentals (`ai-security/fundamentals/`)

README 큰그림 ✅(검증 반영), 문서 01~07 ✅(검증 반영), 하위영역 마무리 harvest ✅. ISC2 AI Security 도메인 1(1.1~1.7) 범위를 AI 보안 기초로 배치. 지식베이스 문서에는 자격증 이름을 쓰지 않는다.

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `ai-ml-fundamentals.md` | AI 유형·발전·생태계, ML 학습 방식, 딥러닝·진화적 계산, 신경망(CNN·RNN·트랜스포머), 학습과 추론 | 핵심 | ✅ |
| 02 | `generative-ai-llm-fundamentals.md` | 생성형·언어·멀티모달 모델, NLP 구성 요소, 토큰, 임베딩·컨텍스트 윈도우, 프롬프트, RAG·벡터 DB, 미세 조정(LoRA·PEFT) | 핵심 | ✅ |
| 03 | `agentic-ai-systems.md` | 에이전트, 도구 호출, 메모리·세션, 에이전트 간 통신, 자율성 수준·사람 개입 | 확장 | ✅ |
| 04 | `ai-system-architecture-lifecycle.md` | 시스템 아키텍처, 데이터 유형·수명주기·품질·출처, 학습·배포·운영, 드리프트, AI 하드웨어 | 핵심 | ✅ |
| 05 | `ai-reliability-evaluation.md` | 환각·비결정성·불확실성, 드리프트·모델 붕괴, 지표·벤치마크, HITL | 확장 | ✅ |
| 06 | `ai-attack-surface-threat-model.md` | 공격 표면, 위협 모델, 적대적 위협 개관, OWASP·NIST·ATLAS 역할, AI 제로 트러스트 | 핵심 | ✅ |
| 07 | `ai-security-vs-safety.md` | 보안/안전 구분, Responsible AI 원칙, 가드레일, 모델 검증, 환경 격리 개관 | 핵심 | ✅ |

문서별 메모:
- 개별 공격·방어는 LLM/ML Security, 하드웨어·서빙 통제는 AI Infrastructure, 규제·체계는 AI Governance, 점검은 Assessment로 링크(README 4절).
- 개인정보 보호 기법(토큰화·k-익명성·마스킹·합성 데이터)은 Asset & Data Security 링크, 04는 학습 데이터 맥락만.
- 검증 때 확인: NIST AI 600-1·AI 100-2 지위, ISO/IEC 22989 명칭, OWASP LLM Top 10 2026·AISVS 1.01 기준판.

### 01 LLM Security (`ai-security/llm-security/`)

README 큰그림 ✅(검증 반영). Web & Application Security와 같은 구조: 위협 주제별 문서를 폴더에 평면 배치, OWASP Top 10 for LLM Applications 2026 대응표는 README 1.3(번호를 파일명·목차에 쓰지 않음). 기존 `risks/` 스텁은 삭제. 문서 형식은 공격 유형 문서(개요 → 공격 대상과 원리 → 유형과 시나리오 → 영향 → 예방·탐지·시험 → 심화).

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | OWASP 2026 | 과정 | 상태 |
|:---:|---|---|:---:|:---:|:---:|
| 01 | `prompt-injection.md` | 지시·데이터 혼동, 직접·간접·멀티모달, 정책 우회 관계, 여러 층 방어, 시험 | LLM01 | 핵심 | ✅ |
| 02 | `improper-output-handling.md` | 출력→HTML·SQL·셸·경로·URL, XSS·주입·SSRF, Markdown 이미지 반출, 문맥별 검증·인코딩 | LLM10 | 핵심 | ✅ |
| 03 | `sensitive-information-disclosure.md` | 개인정보·자격 증명·업무 데이터 노출, 암기·추출, 컨텍스트·로그·피드백 유출 | LLM02 | 핵심 | ✅ |
| 04 | `excessive-agency.md` | 기능·권한·자율성 과다, MCP·에이전트 간 통신, Confused Deputy, 도구별 최소 권한·승인·격리 | LLM03 | 핵심 | ✅ |
| 05 | `vector-embedding-weaknesses.md` | 검색 권한·테넌트 간 추론, 임베딩 역추적, 색인 멤버십 추론, 검색 시점 오염, 검색 방해, 의미 캐시 오염, 다중 테넌트 색인 분리 (검색 문서 속 지시는 01, 지식 저장소·벡터의 지속적 오염은 08, 질의 최적화 문서의 지속 삽입은 둘 다) | LLM09 | 핵심 | ✅ |
| 06 | `hidden-context-exposure.md` | 시스템 제어 컨텍스트(시스템·개발자 지시, 도구 스키마, 내부 정책·필터링 기준·역할 정의·워크플로 규칙)의 추출·추론·재구성, 노출 전제 설계 (보호 데이터는 03) | LLM08 | 확장 | ✅ |
| 07 | `llm-supply-chain.md` | 모델·어댑터·데이터셋·모델 파일·로더·변환·병합·배포 플랫폼, 이름 재사용, 출처·무결성, 구성 요소 목록, 존재하지 않는 패키지 이름 선점 (도구 서버 공급망은 ASI04 연결) | LLM04 | 확장 | ✅ |
| 08 | `data-model-poisoning.md` | 사전 학습·미세 조정·선호·피드백 데이터 오염, 트리거 백도어, 임베딩 모델 오염, RAG 지식 저장소·저장된 벡터의 지속적 오염, 모델 직접 변조, 복구 (검색 메커니즘 악용은 05와 함께) | LLM05 | 확장 | ✅ |
| 09 | `unbounded-consumption.md` | 입력·출력 증폭, 에이전트·도구 연쇄, 지속하기 어려운 비용(무료 계정·유출 키·자동 확장), 질의 기반 모델 복제, 토큰·비용 기준 한도·차단 장치 | LLM06 | 확장 | ✅ |
| 10 | `misinformation.md` | 틀린 출력이 확인 없이 쓰이는 구조, 오정보 유형(실무 분류), 의도적 오정보(원인은 01·05·07·09), 에이전트 간 전파, 보안 피해 경우, 근거·확인·사람 확정, 영향도별 통제 | LLM07 | 확장 | ✅ |
| 11 | `llm-security-in-practice.md` | 통제 위치(모델 안·밖, 층별 강제 여부), 공통 원칙 5개, 점검 기준·절차 7단계·발견사항 정리 예, Web·Cloud·5G·업무 적용, 문서별 점검 질문 | — | 확장 | ✅ |

문서별 메모:
- OWASP 2026 목록(LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling)은 사용자가 공식 목록으로 확인(2026/final). 번호는 항상 `:2026`까지.
- 02·03·06, 07·08은 서로 합치지 않는다(검증자 주의: LLM02≠LLM08, LLM04≠LLM05). LLM06은 가용성+비용+모델 복제, LLM07은 환각 자체보다 오정보의 피해.
- 일반 원리는 Fundamentals·ML Security·Web으로 링크하고 LLM 맥락만 쓴다.
- 각 문서에 'OWASP 범위', '관련 위험과의 경계', '교차 참조'를 일관되게 둔다(검증자 권고). 경계 기준은 README 1.3 bullet과 연결 표를 따른다.
- 04·07·08은 OWASP Top 10 for Agentic Applications를 교차 참조. 사용자 확인 식별자: ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication. ASI01·ASI08 등 나머지는 공식 대조 전이라 쓰지 않는다. 두 목록은 일대일 대응 아님.

### AI Security Assessment (`ai-security/ai-security-assessment/`)

README 큰그림 ✅(작성, 검증 대기). Cloud Assessment(위험 평가·점검·침투 시험·보고)의 구성을 AI에 맞게 확장해 7문서. 형식은 점검 템플릿(목적·기준·점검 항목·방법·보고)을 기준으로 하되 개념 문서(본문·심화)로 쓴다. AISVS 요구사항 식별자는 장 수준까지만 연결하고 개별 ID는 쓰지 않는다(PROGRESS 결정).

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | ISC2 대상 | 과정 | 상태 |
|:---:|---|---|---|:---:|:---:|
| 01 | `ai-security-assessment-fundamentals.md` | 평가 활동 구분, 범위·책임 경계, 접근 수준·모델 수준 vs 시스템 수준, 보안·안전·성능 평가 구분, 증거·비결정적 결과 기록, 재평가 트리거, 안전한 수행 | 2.3.5, 6.4.1, 6.5.4 | 핵심 | ✅(작성, 검증 대기) |
| 02 | `ai-threat-modeling.md` | 구성 패턴별 데이터 흐름도, 도출 기법 선택(STRIDE·공격 트리·ATLAS·MAESTRO·LINDDUN), 성립 조건·우선순위, 위협→점검 항목·시험 시나리오 | 6.1.1, 4.1.2 | 핵심 | ✅(작성, 검증 대기) |
| 03 | `ai-security-verification-standard.md` | AISVS 구조(요구사항 영역·검증 수준), 위험에 맞는 수준 선택, 요구사항→점검 항목·증거, 프레임워크 대응 | 6.5.3 | 핵심 | ✅(작성, 검증 대기) |
| 04 | `ai-security-testing.md` | 기능·성능·부하·스트레스·예외 처리 시험, 가드레일 시험, 적대적 시험, 반복·회귀 시험, 자동화 도구 | 4.4.3, 4.4.4, 6.4.2, 6.6.4 | 확장 | ✅(작성, 검증 대기) |
| 05 | `ai-red-teaming.md` | 범위·목표·교전 규칙, 모델 수준·시스템 수준, 시나리오(ATLAS), 팀 구성, AI 보조 도구, 사업자 정책 | 6.4.3, 6.4.4 | 확장 | ✅(작성, 검증 대기) |
| 06 | `ai-security-checklist.md` | 영역별 점검 항목·통과 기준, AISVS·OWASP·ATLAS 연결, 증거 유형, 자동·수동 구분 | — | 핵심 | ✅(작성, 검증 대기) |
| 07 | `ai-assessment-report.md` | 보고서 구성, 발견사항 양식, 심각도·악용 가능성·재현성·업무 영향 분류, 보안 취약점 vs 모델 한계, 프레임워크 대응, 증거·재현, 완화 검증, 보고 대상별 소통 | 6.5.1~6.5.5, 6.6.3~6.6.5 | 핵심 | ✅(작성, 검증 대기) |

문서별 메모:
- 02: Fundamentals 06의 3.5 절차·5.2 STRIDE 적용·5.3 기록 양식과 중복 서술하지 않는다(링크).
- 01·06·07은 LLM Security in Practice 3.2·3.3(LLM 애플리케이션 점검 절차·발견사항 예)을 AI 시스템 일반으로 넓히되 중복하지 않는다.
- 03: AISVS 장·수준 명칭은 공식 프로젝트 원문 대조 전에는 기억으로 쓰지 않고 검증 요청에 넣는다. 요구사항 개별 ID 미표기.
- 05: 외부 모델 사업자의 시험·레드팀 정책은 사업자별 이용 조건 — 사업자·제품명 없이 일반화(rules-authoring 5절).
- 07: 보안 취약점과 모델 한계(환각 등) 구분은 Misinformation 3.4·Fundamentals 07과 연결.
- 점검 템플릿 문서(06·07)는 rules-authoring 3.4 구성(목적·기준·점검 항목·방법·보고)을 따른다.

### ML Security (`ai-security/ml-security/`)

README 큰그림 ✅ 검증 반영. LLM 문서가 "일반 원리는 ML Security"로 링크하는 기반. 판별형 ML 중심의 일반 원리·방어를 다루고 LLM 변형은 LLM Security로 링크. 공격 유형 문서 형식(개요 → 공격 대상과 원리 → 유형과 시나리오 → 영향 → 예방·탐지·시험 → 심화).

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | ISC2 대상 | 과정 | 상태 |
|:---:|---|---|---|:---:|:---:|
| 01 | `adversarial-ml-fundamentals.md` | 정의, *NIST AI 100-2 E2025* 분류 축(목표·단계·지식·능력), 파이프라인 단계별 공격 지도, 위협 모델 질문, 방어 원칙과 한계(적응형 공격자), OWASP ML Top 10 관계 | 6.1.3 | 핵심 | ✅ 검증 반영 |
| 02 | `ml-data-poisoning-backdoor.md` | 레이블 오염·샘플 삽입·백도어·모델 포이즈닝·재학습 순환, 공격자 능력, 예방·탐지·시험·방어의 한계 | 3.3.1~3.3.4, 6.6.1 | 핵심 | ✅ 검증 반영 |
| 03 | `evasion-attacks.md` | 적대적 예제, 화이트박스·블랙박스·전이성, 물리 세계·특징 공간 공격, 적대적 학습·인증 견고성·입력 변환·탐지와 한계 | 6.1.3, 6.6.1 | 핵심 | ✅ 검증 반영 |
| 04 | `model-extraction-privacy-attacks.md` | 모델 추출, 멤버십 추론, 모델 반전, 속성 추론, 학습 데이터 추출, 질의 한도·출력 최소화·차분 프라이버시 | 3.2.2, 3.6.2, 2.9.1 | 핵심 | ✅ 검증 반영 |
| 05 | `federated-learning-security.md` | 분산 학습 구조, 참여자 포이즈닝, 업데이트 추론, 안전 집계·강건한 집계 | 6.1.3 | 확장 | ✅ 검증 반영 |
| 06 | `ml-security-in-practice.md` | 방어 선택 지도, 모델 보호(워터마킹·지문)·머신 언러닝, 적용·점검 | 3.6.3, 4.3.5, 5.7.5 | 확장 | ✅ 검증 반영 |

문서별 메모:
- 02·LLM Data & Model Poisoning: 일반 원리는 02, LLM 단계별 오염·RAG 오염은 LLM 문서.
- 04: 질의 폭증·비용은 Unbounded Consumption, 민감 정보 노출 경로는 Sensitive Information Disclosure로 링크.
- 오염 비율과 효과의 일반 수치는 쓰지 않는다(연구 조건 의존).
- OWASP ML Top 10은 판을 고정하지 않으므로 항목 번호·이름을 쓰지 않거나 판을 함께 적는다.

### AI Governance & Risk (`ai-security/ai-governance/`)

README 큰그림 ✅ 검증 반영. 문서 10개 계획(핵심 7·확장 3). ISC2 AI Security Domain 2(2.1~2.7)의 목표를 문서로 나눈다. Responsible AI 원칙의 개념은 Fundamentals `ai-security-vs-safety.md`, 일반 GRC는 Security Fundamentals 09를 기반으로 링크하고 AI 고유 차이만 쓴다. 법·규제 문서는 관할·적용 대상·의무 주체를 먼저 정리하고, 지침(*NIST AI RMF*)·표준(*ISO/IEC 42001*)을 법적 의무처럼 쓰지 않는다. 유료 표준은 명칭·역할·공개 요약만.

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | ISC2 대상 | 과정 | 상태 |
|:---:|---|---|---|:---:|:---:|
| 01 | `ai-governance-fundamentals.md` | AI 거버넌스와 일반 IT 거버넌스의 차이(별개 체계가 아닌 확장), 조직 통치기구의 AI 감독(*ISO/IEC 38507*), 정책·표준·절차, AI 사용 사례 목록, 조직 역할, 그림자 AI | 2.1.2~2.1.5, 2.6.3 | 핵심 | ✅(검증 반영) |
| 02 | `nist-ai-rmf.md` | *NIST AI RMF 1.0* Govern·Map·Measure·Manage, *NIST AI 600-1* 프로파일, 적용과 한계 | 2.1.1, 2.3.1 | 핵심 | ✅(검증 반영) |
| 03 | `iso-iec-42001-ai-management-system.md` | 관리체계 요구 구조, 인증과 인증기관 요구사항(*ISO/IEC 42006*), *ISO/IEC 23894*·*22989* 관계, AI 시스템 수명주기 프로세스(*ISO/IEC 5338*) 연결, *ISO/IEC 27001* 통합 | 2.1.1 | 핵심 | ✅(검증 반영) |
| 04 | `ai-regulation-landscape.md` | EU AI Act 위험 기반 구조·적용 범위(역외 적용 조건)·의무 주체, 계약상 의무 배분의 한계(제공자 지위 예외·GDPR 컨트롤러/프로세서), 조화표준과 적합성 추정, 대한민국 인공지능기본법 사례를 포함한 관할별 접근 유형 | 2.1.1 | 핵심 | ✅(검증 반영) |
| 05 | `ai-risk-impact-assessment.md` | 사용 사례 위험 등급, 영향 평가(*ISO/IEC 42005*·EU AI Act 기본권 영향 평가·GDPR 개인정보 영향 평가는 서로 다른 제도), 위험 정량화·매핑, 처리, 재평가 계기 | 2.3.1~2.3.5 | 핵심 | ✅(검증 반영) |
| 06 | `responsible-ai-fairness-transparency.md` | 편향·공정성 완화, 설명 가능성, 모델·데이터 문서, 시스템 영향, 합성 콘텐츠 표시 | 2.2.2~2.2.4, 2.6.5 | 핵심 | ✅(검증 반영) |
| 07 | `human-oversight-accountability-audit.md` | HITL·HOTL, 개입·승인 권한, 거버넌스 산출물, 내부·외부 감사 | 2.6.1, 2.6.2, 2.6.4, 2.6.6 | 핵심 | ✅(검증 반영) |
| 08 | `ai-data-privacy-ip-governance.md` | 규제·민감 데이터, 학습 데이터 지식재산, 파생 데이터, 데이터 수명주기·품질(*ISO/IEC 8183*·*5259*), 보존·삭제, 동의 | 2.4.1~2.4.5 | 확장 | ✅(검증 반영) |
| 09 | `ai-third-party-supply-chain-governance.md` | 외부 AI 실사, 구매 통제·SLA·사고 통지, AIBOM, 공동 책임, 기밀 컴퓨팅 | 2.5.1~2.5.5 | 확장 | ✅(검증 반영) |
| 10 | `ai-governance-in-practice.md` | 정책 운영, 교육·역량, 점검 절차, 발견사항 정리 | 2.7.1~2.7.3 | 확장 | ✅(검증 반영) |

문서별 메모:
- 04: EU AI Act의 적용 시점·세부 의무와 각국 법은 공식 출처로 확인한 값만 쓰고, 확인되지 않으면 쓰지 않는다. 관할 비교는 한 관할의 원칙을 다른 관할에 일반화하지 않는다.
- 03: *ISO/IEC* 원문을 옮기지 않는다. 인증이 법적 적합성을 의미하지 않는다.
- 05: 일반 위험 평가는 Security Fundamentals 링크, AI 고유(등급·영향 평가·재평가 계기)만 쓴다. CVSS 한계는 risk-scoring 링크.
- 06: 원칙 목록·개념은 `ai-security-vs-safety.md` 3.2에 있으므로 중복하지 않는다.
- 08·06: 머신 언러닝 기술은 ML Security in Practice 3.3 링크, 법적 효과는 관할별로 한정.
- 10: 점검 항목·보고서 양식은 AI Security Assessment 링크, 교육 일반은 `security-awareness-training.md` 링크.
### AI Infrastructure Security (`ai-security/ai-infrastructure-security/`)

README 큰그림 ✅(검증 반영). 문서 9개 작성·검증 반영(핵심 5·확장 4). ISC2 AI Security Domain 3(3.4~3.6)·4(4.1~4.7)·5(5.1~5.7)의 인프라·운영 목표를 문서로 나눈다. 일반 클라우드·컨테이너·IAM·로깅은 Cloud Security·Security Fundamentals로 링크하고 AI에서 달라지는 점만 쓴다. 공급망 공격·기술 통제는 `llm-supply-chain.md`, 공급자 실사·계약은 AI Governance 09, 질의 폭주는 `unbounded-consumption.md`, 에이전트 권한 위협은 `excessive-agency.md`로 링크한다. 사업자 기능명을 일반 개념처럼 쓰지 않는다.

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | ISC2 대상 | 과정 | 상태 |
|:---:|---|---|---|:---:|:---:|
| 01 | `ai-infrastructure-fundamentals.md` | 구성요소, 배포 형태(클라우드·온프렘·하이브리드, 호스팅형 vs 자체 운영), 공격 표면·신뢰 경계, 구조적 절충 | 4.1.1, 4.1.3, 4.1.4, 4.2.1 | 핵심 | ✅(작성, 검증 대기) |
| 02 | `gpu-accelerator-security.md` | 멀티테넌트 격리, 메모리 초기화·잔존 데이터 관리, 드라이버·펌웨어, 고속 상호 연결, 하드웨어 기반 보호, 전력·냉각 등 물리 환경 | 4.2.2(일부), 4.2.4, 4.2.5 | 확장 | ✅(검증 반영) |
| 03 | `model-serving-inference-security.md` | 서빙 스택, 추론 API 인증·권한·쿼터, 입력 한계, 워크로드 격리·샌드박스, 가용성 통제 | 4.2.2, 4.2.3, 3.6.5 | 핵심 | ✅(작성, 검증 대기) |
| 04 | `mlops-llmops-pipeline-security.md` | 데이터 수집·학습·평가·배포 파이프라인, 실험·노트북 환경, 모델 저장소·승인, 검증 게이트, 롤백, 계보 | 4.3.1~4.3.5, 3.5.2~3.5.4 | 핵심 | ✅(검증 반영) |
| 05 | `model-data-asset-protection.md` | 가중치·데이터셋 기밀성·무결성, 암호화·키 관리, 비밀 관리, 저장소 접근, 서명·버전, 삭제 | 3.4.3, 3.4.4, 3.4.6, 3.6.1, 3.6.3, 3.6.4, 4.5.5 | 핵심 | ✅(검증 반영) |
| 06 | `ai-workload-identity-access.md` | 비인간 신원, 기계 간 인증·토큰, 최소 권한·한시 권한, 실행 경계, 신원 목록·검토·감사 | 4.5.1~4.5.4, 4.6.1~4.6.4, 4.7.1~4.7.4 | 핵심 | ✅(검증 반영) |
| 07 | `ai-telemetry-detection-posture.md` | 텔레메트리 수집·마스킹, 이벤트 상관, 런타임 탐지, 취약점·패치·구성 변경, 노출·자산 목록 | 3.5.5, 3.5.6, 5.1.5, 5.2.1~5.2.5, 5.3.1~5.3.5, 5.4.1~5.4.5 | 확장 | ✅(검증 반영) |
| 08 | `ai-incident-response-recovery.md` | AI 사고 분류, 에스컬레이션, 격리 조치, 증거 보존, 포렌식, 근절, 복구·연속성, 폐기 | 5.1.2~5.1.4, 5.5.1~5.5.5, 5.6.1~5.6.5, 5.7.1~5.7.5 | 확장 | ✅(검증 반영) |
| 09 | `ai-infrastructure-in-practice.md` | 환경별 적용(Web·Cloud·5G·AI), 아키텍처 검토, 문서별 핵심 점검 질문 | (연결) | 확장 | ✅(검증 반영) |

문서별 메모:
- 02: 사업자·제품별 하드웨어 분할·기밀 컴퓨팅 기능명을 일반 개념처럼 쓰지 않는다. 효과는 위협 모델·증명·신뢰 범위 조건부로 쓴다.
- 03: 요청 폭주·모델 복제 위협은 `unbounded-consumption.md`에 있으므로 서빙 쪽 통제만 쓴다.
- 04: CI/CD 일반은 Security Fundamentals 링크, 데이터·모델 아티팩트 특성만 쓴다. 학습 데이터 오염 공격은 링크.
- 05: 변조·악성 모델 파일 공격은 `llm-supply-chain.md`에 링크하고 저장소·서명·키 인프라 통제만 쓴다.
- 06: 에이전트 권한 위협은 `excessive-agency.md`, 일반 워크로드 신원은 `workload-identity.md`·Cloud IAM 링크.
- 07: 로그에 남는 민감 정보 노출 경로는 `sensitive-information-disclosure.md`에 있으므로 수집·마스킹·보존 설계만 쓴다.
- 08: 일반 사고 대응은 `incident-response.md` 링크, AI 고유 격리(모델 롤백·킬 스위치)·증거(모델 상태·가중치·데이터 스냅숏)만 쓴다. 머신 언러닝은 ML Security in Practice 3.3 링크.
- 검증 때 확인: *NIST SP 800-218A*·CISA/NSA 공동 지침 두 건의 명칭·지위, AISVS 인프라 관련 장 구성(원문 대조 후에만 인용), GPU 메모리 잔존·공유 격리의 일반화 수준.

### Telecom AI Security (`ai-security/telecom-ai-security/`)

README 큰그림 ✅(검증 반영). 문서 5개 작성·검증 반영(핵심 3·확장 2), 하위영역 마무리 harvest ✅. ISC2 대상 목표 없음(통신 특화). 5G 망 요소 위협 본문은 `5g-security/security-risks/`(08·09·06·07·03·01), 일반 AI 공격 원리는 ML·LLM Security, 기반 통제는 AI Infrastructure로 링크하고 통신망 구조에서 달라지는 점만 쓴다. 5G 위협 문서는 현재 스텁이 많으므로 내용을 거기에 기대지 않고 링크만 한다. TR(연구)과 TS(규격), O-RAN과 3GPP, 표준 정의와 사업자 배치를 구분한다.

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `telecom-ai-fundamentals.md` | 사용 위치(RAN·코어 분석·관리 자동화·운영·보안), 제어 루프 시간 규모, 데이터 원천·흐름, 다중 공급자 신뢰 경계, 일반 AI와 다른 점 | 핵심 | ✅(검증 반영) |
| 02 | `ran-ai-ml-security.md` | RIC 플랫폼·xApp·rApp, 인터페이스의 데이터·정책·모델 흐름, 측정 데이터 위조·오염, 제어 모델 회피, 제3자 앱·모델 반입, 앱 간 충돌, 무선 접속 구간 AI | 핵심 | ✅(검증 반영) |
| 03 | `network-analytics-automation-security.md` | NWDAF·관리 분석, 분석 데이터 수집·인가, 분석 결과 오염, 가입자 정보 추론, 폐루프·의도 기반 관리 안전 장치, 슬라이스 관리 연계 | 핵심 | ✅(검증 반영) |
| 04 | `ai-network-operations-security.md` | 운영 자동화·LLM 운영 보조·에이전트 권한·승인, AI 기반 위협 탐지와 회피, 오탐·미탐 비용 | 확장 | ✅(검증 반영) |
| 05 | `telecom-ai-security-in-practice.md` | 운영자·공급자·앱 개발자별 점검, AI 문서·5G 위협 문서 연결, 규제 확인 질문, 문서별 점검 질문 | 확장 | ✅(검증 반영) |

문서별 메모:
- 02: RIC 장악·E2/A1 공격 자체는 5G 09 문서 링크, AI 관점(모델·학습 데이터·앱 반입·앱 간 충돌)만. xApp(준실시간 제어)과 rApp(장기 분석·정책·보강 정보, 직접 제어 아님)의 역할을 섞지 않는다. 인터페이스 보안과 앱 워크로드 권한을 구분한다. 인터페이스별 기능(E2·A1·O1·R1)은 O-RAN 원문 대조 후에만 세부 서술.
- 03: NWDAF 기능·서비스 이름은 *TS 23.288* 원문 대조 전에는 일반 서술. 분석 결과 소비자 인가는 *TS 33.501* 기반 서비스 접근 인가로 링크.
- 04: 에이전트 권한 위협은 `excessive-agency.md`, 탐지 일반은 `threat-detection.md` 링크. 망 운영 권한 맥락만.
- 05: 새 사실 없이 01~04와 AI·5G 문서를 잇는 지도. 규제는 관할·적용 대상·의무 주체를 붙인다.
- 검증 때 확인: O-RAN 제어 루프 시간 구분, *TS 28.104*·*28.105*·*TR 37.817*·*TR 38.843* 명칭·성격, NSA·CISA O-RAN 지침 명칭, O-RAN 규격의 AI/ML 작업 흐름 명칭.

### References (`ai-security/references/`)

README 한 페이지 정의집 ✅(검증 반영). 기준판 표(영역 README와 일치), 자료를 읽을 때의 구분(mermaid 역할 지도), 자료별 정의(OWASP·ATLAS·NIST·ISO/IEC·정부 기관 공동 지침·업계 프레임워크·법·통신 규격은 5G 참조로). 일반 표준은 Security Fundamentals References, 3GPP·O-RAN은 5G References로 링크. 내용은 각 하위영역 README 3절의 검증 반영 서술만 모음(새 사실 없음). 이전의 코드 열(OWASP-LLM 등)은 다른 문서에서 쓰지 않아 삭제.

## 4-P. PQC Security (`pqc-security/`) — 🟡

- 영역 README 큰그림 ✅(작성, 검증 대기), 하위영역 README 스텁 7개(fundamentals·standards-policy·protocols-pki·migration·domain-applications·assessment·references).
- 로드맵(README 5절): Fundamentals → Standards & Policy · References → Protocols & PKI → Migration → Domain Applications → Assessment. 하위영역 README·문서 목록은 해당 하위영역 시작 때 확정.
- 범위 경계: 알고리즘 원리·파라미터·하이브리드 키 교환 원리는 `security-fundamentals/cryptography/`(Asymmetric Encryption 3.4·3.5, Key Exchange 3.4, Digital Signature 3.3·5.3, Cryptography in Practice 3.6)에 두고 링크만 한다. QKD는 범위 밖.
- README 2절 지위는 외부 검증 반영 완료(PROGRESS PQC 절). 하위영역 문서 작성 때 다시 확인할 것: *SP 1800-38* 권별 지위, 복합(Composite) ML-DSA RFC 번호, CNSA 2.0 프로그램별 일정, 국내 정책 문서명.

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
