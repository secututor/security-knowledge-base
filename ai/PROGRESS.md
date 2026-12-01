# 작업 진행 메모 (PROGRESS)

> **이어서 작업할 때**: 이 파일을 먼저 읽는다. `.kiro/steering/`의 규칙 4종은 세션에 자동 로드되므로
> 따로 읽지 않아도 적용된다. 다국어 전략은 `ai/i18n-strategy.md` 참조.
> 큰그림(목표·구조·단계·공개 조건)은 `ai/ROADMAP.md`, 앞으로 쓸 문서 순서·파일명은 `ai/CURRICULUM.md`, 작업 교훈은 `ai/LESSONS.md`.
> 반복 절차는 스킬(`.kiro/skills/kb-write-doc`, `kb-apply-verification`, `kb-commit-push`)과
> 스크립트(`.kiro/scripts/kb_check.py`, `kbedit.py`, `kb_precommit_check.py`)로 수행한다.

---

## 1. 이 프로젝트가 뭔가

- **Security Knowledge Base** — 보안 지식을 한국어로 연결·재구성하는 GitBook 공개 사이트.
- 목적 3가지: ① 보안 기술 백과사전 ② 실무 점검 기준 ③ 보안 컨설팅 포트폴리오.
- GitHub ↔ GitBook 동기화. 최종 목표는 **GitHub Pages 포트폴리오에서 각 영역 GitBook으로 링크**.
- 저장소: `github.com/secututor/security-knowledge-base`
- GitBook 공개 주소: `https://security-world.gitbook.io/knowledge-base` (현재 Private)
- 로컬: 저장소 클론 폴더 `security-knowledge-base`

## 2. 전체 구조와 진행 상태

| 영역 | 구조 | 내용 완성도 |
|------|------|-------------|
| `security-fundamentals/` 일반 보안 (공통 지식) | ✅ 8하위영역 + references | 🟡 Cryptography **9/9**, PKI & Identity **12/12**, Access Control **10/10** 완성, 나머지 하위영역 준비중 |
| `5g-security/` 5G 보안 | ✅ 완성 | 🟡 **3개 완성 / 97개 스텁** |
| `cloud-security/` 클라우드 | ✅ 8하위영역 + references | ⬜ 준비중 |
| `ai-security/` AI 보안 | ✅ 7하위영역 + references | ⬜ 준비중 |

### Cryptography 진행 (`security-fundamentals/cryptography/`, 로드맵은 README §3)
| 순서 | 문서 | 상태 |
|:---:|---|---|
| 01 | `cryptography-overview.md` | ✅ |
| 02 | `symmetric-encryption.md` | ✅ |
| 03 | `hashing-mac.md` | ✅ |
| 04 | `asymmetric-encryption.md` (RSA·ECC·KEM·PQC 지형도) | ✅ |
| 05 | `digital-signature.md` (ML-DSA·SLH-DSA 상세 포함) | ✅ |
| 06 | `key-exchange.md` (ML-KEM·하이브리드) | ✅ |
| 07 | `key-management.md` | ✅ |
| 08 | `tls-overview.md` | ✅ |
| 09 | `cryptography-in-practice.md` | ✅ 01~08 연결 지도 (새 표준 사실 없음) |

- 04 범위 결정: 서명 상세는 05, 키 교환·ML-KEM 상세는 06, PKI·CA는 `pki-identity`로 링크(중복 금지).
- 작성된 문서 중 **공식 확인 필요**: 5G SUCI ECIES Profile A/B = TS 33.501 Annex C,
  보안 강도 대응(128bit ≈ RSA 3072 ≈ ECC 256), TLS 1.3 RSA 키 전송 제거.

### Access Control 진행 (`security-fundamentals/access-control/`)
- README 큰그림 작성: 1. 접근 통제 지도(PEP·PDP·PIP·PAP, 모델 비교, 설계 원칙) / 2. 문서 목록 01~10 / 3. 기준 표준 / 4. 범위 경계 / 5. 연결.
- 문서 진행: 01 `access-control-fundamentals.md` ✅(검증 반영) / 02 `dac-mac.md` ✅(검증 반영, Biba Invocation은 표준 정의 유지) / 03 `rbac.md` ✅(검증 반영. Limited 계층 방향은 원문 확인 전까지 서술 안 함 — ANSI 정의는 "직접 하위 역할 하나"(역트리)로 기억, 검증 의견은 "직접 상위 하나") / 04 `abac-pbac.md` ✅(검증 반영) / 05 rebac.md ✅(검증 반영) / 06 policy-engines.md ✅(검증 반영) / 07 least-privilege.md ✅(검증 반영. 공개 문서엔 통제 번호 미기재 — 근거 위치: SP 800-53 AC-6(1)(2)(7)(9), ISO/IEC 27002:2022 5.15·5.18·8.2·8.3) / 08 pam.md ✅(검증 반영. ISO 근거 위치: 27002:2022 8.2·5.17·8.18 — 공개 문서 미기재) / 09 authorization-attacks.md ✅(검증 반영) / 10 access-control-in-practice.md ✅ (Access Control 01~10 완료) (README·본문에 링크 없이 `이름 (작성 예정)` 텍스트로 표시 — 없는 파일 링크는 404. 작성 시 링크로 바꾸고 SUMMARY에 추가).
- 기준 표준 표는 **번호·명칭만** (메타데이터 최소화 원칙, rules-authoring 3.3). 외부 검증은 기술적 사실에만 요청.

### Threat Modeling 진행 (`security-fundamentals/threat-modeling/`)
- README 큰그림 작성 ✅(검증 반영): 1. 지도(네 가지 질문, 유사 활동 차이, 방법론 비교, 핵심 용어) / 2. 문서 목록 01~08 / 3. 기준 표준 / 4. 범위 경계 / 5. 연결.
- 문서 진행: 01 threat-modeling-fundamentals.md ✅(검증 반영: DFD 표기는 관례로 한정, Context Diagram=Level 0은 "자료에 따라", SP 800-154 4단계 원문 제목 기준 보강, 도구 자동 생성은 "후보 제안", SAST 한계 완화). / 02 stride.md ✅(검증 반영: Data Store 기본 T·I·D, 감사 로그 R은 확장 검토로 분리, per-interaction 정의 보완, Threat Composer는 구조만, CWE-862⊂A01, TLS 범위 명확화, 대응은 출발점). / 03 attack-trees.md ✅(검증 반영: 금고 4번째 가지, FTA와 동일 기법 아님, 기술 수준 전파는 확장·동일 공격자 가정, OR 비용 최솟값 vs 성공 확률 구분, 독립 깨짐 시 조건부 확률, Attack Graph 정의 보완·권한 경로 그래프 구분, AND/OR 원칙은 모델 완전성 전제). / 04 threat-modeling-methodologies.md ✅(검증 반영: LINDDUN 현행·초기 명칭 구분, GO·PRO·MAESTRO(Enriched System Model), Non-repudiation은 과도·부적절한 귀속, PASTA 책은 "대표 저서", Allegro 컨테이너 3종(원문 가이드 직접 대조는 미완), Procedure=사용 사례, T1078 다전술, FiGHT Theoretical/PoC/Observed, CAPEC 범위 한정 X, Kill Chain은 선형 흐름의 한계). / 05 risk-assessment.md ✅(검증 반영: 취약점·선행 조건 분리, 가능성·위험 결합은 곱셈 고정 X, 수용은 처리 선택지, Tier 2=Mission/Business Process, ARO 연평균, FAIR v3.0 Susceptibility(이전 판 Vulnerability), 순서형 점수 해석 주의, 27001은 일관·유효·비교 가능 요구 — 근거 조항 27001:2022 6.1.2(b), 공개 문서 미기재). / 06 risk-scoring.md ✅(검증 반영: E에 X, Supplemental 약어(AU 등), 9.3 명시, Temporal RL·RC 제거, KEV 조치 방법 표현, BOD 26-04 추가(검토자 제시, 에이전트 독자 확인 불가), SSVC Mission Prevalence·Public Well-being 분리(합성값 Mission & Well-being 유지), OWASP RR 사업 영향 표현, DREAD Discoverability는 일부 가이드 제안, Cox 4가지 한계. 미반영: OWASP RR 높음×높음=Critical 유지 — 공식 매트릭스는 Note/Low/Medium/High/Critical 5등급으로 기억, 검토자는 최고 High라 주장 → 사용자 확인 대기. EPSS 점수 운영사명 미기재). / 07 risk-treatment.md ✅(검증 반영: 27005는 기회 추구 선택지 제외, SP 800-39 5유형(sharing·transfer 분리), SoA 필수 항목(구현 상태 포함, 근거 27001:2022 6.1.3 d) — 공개 문서 미기재), 승인 패키지 Executive Summary, 승인 결정 4유형(ATO·공통 통제·ATU·거부, 근거 SP 800-37 Rev. 2 Appendix F — 미기재), 통제 두 분류 기준 차이, 잔여 위험 현재/예상 구분, 보험 약관 표현 완화). / 08 threat-modeling-in-practice.md ✅(검증 반영: IMDSv2 토큰 강제 + 토큰 발급 PUT 응답 홉 제한은 추가 계층, OIDC sub·aud·워크플로 제한과 sub 형식 변경, NRF 역할(등록·탐색은 TS 23.502/29.510, OAuth 인가 서버는 TS 33.501) 구분, 상호 인증 vs 토큰 인가, RAG 권한 필터·출력 렌더링 유출, SAMM Design>Threat Assessment, MS TMT Windows 데스크톱). Threat Modeling 01~08 완료.
- 추가 확인 결과: BOD 26-04 실존 확인(2026-06 발행, 19-02·22-01 통합) → 문구 보강 / OWASP RR High×High=Critical 공식 표 확인 → 유지 / OCTAVE Allegro 컨테이너(Technical·Physical·People, CMU/SEI-2007-TR-012) 확인 → 유지 / Biba Invocation(I(s2)≤I(s1)) 확인 → 유지 / COSE: 공개 문서는 -8 EdDSA와 RFC 9864 식별자 존재만 기술, 9864 번호 미기재라 조치 불필요(종결) / RBAC Limited 방향 확정: 직접 상위 여러 개, 직접 하위 하나(근거: NIST 2000 표준 제안 문서 "Towards a Unified Standard" — 현행 INCITS 359-2012(R2022) 원문 직접 대조는 아님) → rbac.md 반영 / Access Control 10 행 단위 대조 완료·반영(K8s 인가 모듈 단락 평가·No Opinion 거부, Role 우선 표현 삭제, 클라우드 제한 정책 차이(AWS SCP·RCP·Boundary), 5G NRF/Producer 역할 분리·claim, AI 위임 표현·원본 API 재확인, 태그 ABAC 조건, 5.1 동일 요청 비교·장애·성능). 검증 대기 항목 없음.
- 예정 파일명: 01 threat-modeling-fundamentals.md / 02 stride.md / 03 attack-trees.md / 04 threat-modeling-methodologies.md / 05 risk-assessment.md / 06 risk-scoring.md / 07 risk-treatment.md / 08 threat-modeling-in-practice.md.
- 검증 메모: DREAD 첫 D = Damage Potential. OCTAVE 개발 주체는 CMU SEI(CERT 표기 X). Schneier는 Attack Tree "대중화"(최초 발명 단정 X). SP 800-154는 Initial Public Draft(최종 발행 계획 공지만 있음). SP 800-30은 Rev. 1이 현행 Final. EPSS는 FIRST SIG 관리, 점수 생성은 외부 운영 주체. FAIR 모델과 Open FAIR 표준(O-RT·O-RA) 구분. PASTA 단계 명칭은 자료마다 차이. LINDDUN = Linkability·Identifiability·Non-repudiation·Detectability·Disclosure of information·Unawareness·Non-compliance.

### Security Architecture 진행 (`security-fundamentals/security-architecture/`)
- README 큰그림 작성 ✅(검증 반영: 경계 vs ZT 표를 경향 비교로 완화·상호 배타 아님, ZT=위치 기반 암묵 신뢰 제거, 설계 원칙 표에 출처 열(Saltzer·Schroeder 5 / 일반 원칙 / 복원력) + 권한 분리 추가, Fail-safe≠Secure by Default, SABSA 역사적 풀이 표기. 표준 지위: SP 800-160 V1R1·V2R1·207·207A(정식 제목 Multi-Cloud)·1800-35·800-63-4·CSF 2.0 Final, CISA ZTMM 2.0, 800-41R1·800-34R1은 오래된 Final): 1. 지도(원칙→패턴→통제, 경계 중심 vs Zero Trust, 설계 원칙) / 2. 문서 목록 01~08 / 3. 기준 표준 / 4. 범위 경계 / 5. 연결.
- 문서 진행: 01 security-architecture-fundamentals.md ✅(검증 반영: Fail-safe Defaults=허용 근거로 판단·기본 거부, fail-closed/open은 별도 장애 정책으로 분리(README 1.3·AC Fundamentals 5.1 표도 정정), Least Common Mechanism=공통 의존 메커니즘·정보 경로 최소화, Psychological Acceptability 보완, 충돌표는 실무적 정리 명시·fail-open도 제한 허용·캐시 무효화·Break-glass 통제 목록, SP 800-160 창발·Compositional Trustworthiness·15288 기반 SSE 통합, 42010 Viewpoint=표현 규칙, SABSA 6계층 Contextual~Operational(Operational이 다른 계층에 걸친 Service Management 관점 — 근거는 2차 설명 자료, SABSA 원문 미대조), 62443 Zone·Conduit 논리적 그룹, SL-T는 Zone과 Conduit 모두, SL-C·SL-A 추가(근거: 62443-1-1·3-2·3-3), TS 33.501 V19.7.0 보안 영역 6구분 확인·완전 독립 경계 아님, CSF 2.0=성과 프레임워크 vs 27002=통제·구현 지침(근거 위치: 27002:2022 8.27 — 공개 문서 미기재)).
- 02 defense-in-depth.md ✅(검증 반영: NIST 용어집 정의 확인·variable barriers 설명, 사람·기술·운영은 NSA가 아니라 DoD 정보 보증 전략으로 주체 수정, Swiss Cheese 구멍=계층의 약점·latent/active는 관련 유형(완전 양분 아님)·일직선 정렬은 비유, Cyber Defense Matrix=CSF 1.1 5기능×5자산 원래 구조(Govern 없음), CSF 2.0 Govern 역할·여섯 기능 비순차(근거: CSWP 29), D3FEND 일부 관계 추론·처방·우선순위·효과 평가 아님(온톨로지 판 번호는 메타데이터라 미기재), 통제 분류는 일반 분류·Recovery는 교정에 포함하는 자료도 있음·Compensating 정의 보강과 동등 효과 단정 금지(근거: CISA CRR), 5G NAS=UE–AMF 논리적 종단 간·gNB 경유, NDS 명시, TLS 상호 인증과 토큰 인가 별개 겹(근거 위치: 검증자는 TS 33.501 V19.5.0 13.1로 확인, V19.7.0 직접 대조 아님 — 공개 문서 미기재), SPOF 이중화만으로 부족·공통 원인·영향은 캐시·장애 정책에 따라 다름).
- 03 zero-trust.md ✅(검증 반영: 7원칙 확인·재평가는 고정 주기 아님, PA 토큰 생성은 가능 기능(필수 아님)·PE/PA/PEP 논리 구성요소, 제어 평면=PE·PA·PEP 간 제어 통신, PE 입력 목록을 원문 기준(CDM·위협 정보·활동 로그·데이터 접근 정책·신원 관리·주체/자산 DB·자원 요구사항)으로 교체하고 PKI·SIEM은 연계 시스템으로 분리, 배치 모델 주의점은 설계상 주의점(포털 우회 직접 접근, 샌드박스 밖 통신), Contextual≠ML, ZTMM 단계 특징 보강·인증 기준 아님, 전환 흐름 앞에 기반 목록화·뒤에 평가 추가, NPE에 AI 에이전트는 원문에도 언급(작성자 확장 아님), 207A 두 계층 함께·게이트웨이·사이드카가 PEP·SPIFFE, 1800-35 구축·시연·문서화했으나 추천·인증 아님·EIG·SDP·마이크로 세그멘테이션·SASE(19 builds는 수치 변동 가능성으로 미기재). 근거 위치: 800-207 2.1(원칙)·3(구성요소)·3.1(접근)·3.2.1~3.2.4(배치)·3.3(입력)·3.3.1(신뢰 알고리즘)·5.1~5.7(위협)·7.2~7.3(전환), ZTMM 2.0 Section 5·Tables 2~7 — 공개 문서 미기재).
- 04 network-segmentation.md ✅(검증 반영: 800-41R1 기술 4종 외 다른 기술도 다룸 명시·명시 허용 외 인/아웃바운드 모두 차단, 800-215 확인, NGFW는 NIST 용어집·800-215에도 쓰이는 제품 범주 용어·단일 규격 아님, DMZ는 주로 입구·일부 로직 배치 가능·핵심은 내부 접근 최소화·단일 방화벽 방식의 장단점, 마이크로 세그멘테이션 3유형은 실무 분류(800-207 공식 분류 아님)·호스트 침해 시 정책 무력화 위험·라벨 변경 통제, K8s 방향별 독립 격리·합집합·송신+수신 모두 허용 필요·기본 거부는 운영 권고, 클라우드 AWS 대표 사례(NACL 번호 순서 평가), PCI DSS 분리 의무 아님·효과 미입증 시 범위 포함·최소 12개월마다·변경 시 침투 테스트·독립 테스터(근거 위치: PCI DSS v4.0.1 Req. 11.4.5, FAQ 1115·1135 — 공개 문서 미기재), 관리망 권고는 여러 지침 종합 관행(근거: NSA·CISA Cloud IAM 권고, CISA CPG, SP 800-53 AC-2·AC-6·AC-17·AU-2·AU-12·IA-2 — 미기재), 암호화 트래픽 관찰에 DNS·TLS 메타데이터·메시 텔레메트리·ECH 한계 추가. 800-41 Sections 2.1·3·3.1·3.3·4.5, 800-207 3.1.2 — 미기재. 발행일(800-41R1 2009, 800-215 2022) 미기재).
- 05 secure-by-design.md ✅(검증 반영: 세 번째 원칙 공식 명칭 Build Organizational Structure and Leadership to Achieve These Goals, Secure by Default는 최소한의 설정 변경(little to no configuration changes), CVE 기록에 근본 원인 CWE 연결, Pledge=기업용 소프트웨어·비구속·7목표·MFA는 측정 가능한 확대·고유 초기 자격 증명, Secure by Demand=구매자 조달·평가, 메모리 안전=신규 코드 우선+기존 고위험 구성요소 단계적 전환·계획 공개, SSDF 기본 설정 안전 구성은 PW 내 세부 실천(근거 위치: PW.9 — 공개 문서 미기재), CRA 제조사 의무 보강·보고 의무 2026-09-11·주요 의무 2027-12-11 적용(내용상 날짜라 기재), ETSI EN 303 645는 법률 아닌 기준선(근거 위치: 5.1·5.2·5.3 — 미기재), Manadhata·Wing 자원 3종·Damage Potential–Effort Ratio·튜플. 거절: 지침 2023-04/2023-10 판, ETSI V3.1.3 판 번호(메타데이터)).
- 06 identity-centric-architecture.md ✅(검증 반영: EIG 확인·기기·환경 요소는 추가 영향, "신원이 새로운 경계"는 업계 비유·대체 아님, 조건부 접근은 표준 아님·제한 허용은 세션 제어·앱 권한 연계, 레거시 인증 차단 절차, SSF·CAEP·RISC는 전달·표현만·수신 측 조치, SET 전달, CAEP 이벤트 6종(Token Claims·Risk Level 추가, Assurance Level Change는 인증 방법 변화 포함), RISC 이벤트 예·단일 Account Compromised 없음(Account Disabled 사유 hijacking), TPM 증명 한계(측정 체인·기준값·검증), IAL/AAL/FAL 비대체·민감도 표는 설계 예시·기기 조건은 AAL 정의 밖·AAL3 요구, ZTMM 신원 4기능·접근 관리 단계, 신원 평면 영향은 설정에 따라 다름·연합 설정 감사 항목, AI 에이전트 고유 신원·Attenuation·상시 권한 배제·JIT(근거: NIST Cybersecurity Insights 블로그 "Design Tenets for Agent Identity Management Systems" — 검토자 제시, 에이전트 독자 확인 불가). 근거 위치: 800-207 3.1.1 — 미기재. 보류: AAL 풀네임 — 검토자는 SP 800-63-4가 "Authentication Assurance Level"이라 함. 기존 KB(identity-fundamentals·session-token-lifecycle·이 문서)는 "Authenticator Assurance Level"(63-3 명칭) → 63-4 용어집 원문 확인 후 3곳 일괄 수정, 사용자 확인 대기).
- 07 resilience-recovery.md ✅(검증 반영: 800-160V2R1 정의 원문 표현, 목표4·목적8·기법14·구현 접근 방법 약 50·설계 원칙이 별도 구성요소·순차 단계 아님·선택 적용, 800-34R1 7단계 확인·가용성 중단 중심(사이버 사고도 일부), MTD=업무 프로세스·RTO=시스템 자원·RPO=복구 기준 시점, 3-2-1은 업계 관행(CISA Data Backup Options 소개), #StopRansomware Golden Image·IaC 버전 관리·소통 계획·출력본, 복구 순서는 고정 아님·IdP 침해 시 재구축, 전자식 잠금의 잠금 기능 상태와 비상 탈출은 별개, IR 8374 Rev. 1(CSF 2.0 Community Profile)이 현행·초판 대체(검토자 제시, 에이전트 독자 확인 불가), RPO≠실제 복구 지점(감염 안 되고 무결성 검증된 최신 백업), 유출 대응 항목. 근거 위치: 800-34R1 Section 3.2·Appendix A — 미기재. 거절: 3-2-1-1-0(표준 아님, 불필요), 발행일(800-34R1 2010-11-11, IR 8374R1 철회일) 미기재).
- 08 security-architecture-in-practice.md ✅(검증 반영: 관리 API 동일 엔드포인트 자체가 아니라 별도 통제 부재가 문제, 게이트웨이 전달 헤더 신뢰·무결성, 콘솔은 IdP 연합 기본+비상 계정 통제, 백업 삭제 권한 분리·변경 불가·복구 권한, 계정·신원이 핵심 경계·네트워크 경계도 한 겹, N2 등 인터페이스별 보호 방식(IPsec·DTLS)·조건 다름, TLS·상호 인증·OAuth 토큰·NRF 역할 구분, SEPP+N32 보호+사업자 정책, 슬라이스 논리적 분리≠물리 분리, 표준 기능 vs 사업자 구현 문장 교체, RAG 검색 단계 필터 강조, 1800-35는 규제 아닌 실무 가이드, 리뷰 6단계는 실무 절차(표준 아님), 추적표 증거 열·끊김 위치별 유형 5종·발견사항 기록 항목·800-53A 방향, Well-Architected 공통 방향·사람 데이터 접근 최소화는 AWS에서 명시적·한 사업자 목록을 공통으로 쓰지 않음. 근거: OWASP API Top 10 API1, RFC 9700, AWS·Azure 프레임워크, OWASP Excessive Agency. 거절: 1800-35 발행일·24개 기관·19 builds 수치). Security Architecture 01~08 완료.
- AAL 풀네임 통일: Authenticator → Authentication Assurance Level (검토자 제시: SP 800-63-4 용어집·63A-4 약어 목록·63-4 본문). 대상 4건: pki-identity/authentication-methods.md, identity-fundamentals.md, session-token-lifecycle.md, security-architecture/identity-centric-architecture.md.

### Secure Development
- README 큰그림 ✅(검증 반영: SSDLC=기존 SDLC 단계·활동에 보안 실천 통합하는 접근, SSDF 4그룹 확인, *SP 800-218* Version 1.1 Final·Rev. 1(Version 1.2) Draft 병기(검토자 제시), 800-218A Final·Community Profile 확인, IR 8397 제목 확인·여러 기법 조합 권고(기법별 한계를 정의한 문서 아님), 약어 10개 확인, 29147 공개/30111 처리 확인, CWE Top 25 명칭 확인, SEI CERT는 언어·플랫폼별 표준 모음, 테스트 기법 한계 표를 조건부 표현으로 교체·분석 방식·설정·커버리지 의존 명시, Shift Left 업계 접근·Shift Everywhere 보완, 06/07/08 등 겹치는 주제 분리 표 추가. 거절: OWASP Top 10 CI/CD의 Lab Project 분류(프로젝트 성숙도 단계, 메타데이터)): 9개 문서(핵심 01~05, 확장 06~09). 기존 '(작성 예정)' 링크 6곳 해제(secure-by-design 3, SA README, TM README, TM in practice).
- 01 secure-development-fundamentals.md ✅(검증 반영: SSDF 목표 3종 확인, 실천·작업·구현 예시·참조 구성과 구현 예시 비필수·유일하지 않음("결과 중심"은 이 문서의 요약, NIST 공식 분류명 아님), References는 실천별 선택적 매핑(ASVS·IEC 62443-4-1·ISO 27034·30111 포함), Attestation은 CISA 양식을 연방기관에 제출·적용 대상·제외·POA&M·OMB 연장/면제·제3자 평가 대체(검토자 제시), Flaw/Bug는 표준 통일 정의 아님·도구도 일부 설계 문제 탐지 가능·SSDF의 원인 범위(신뢰 가정·설정·위험 분석), Microsoft SDL 내부 적용 후 공개, SAMM 자체 평가·로드맵 / BSIMM 관찰·벤치마킹, DevSecOps 정착된 접근·고정 절차 아님, Security Champion 공식 직책 아님, 위험 승인=정책이 지정한 위험 소유자·승인 권한자(제품 책임자 고정 아님)·27005 위험 소유자 정의·RMF AO 명시적 수용 위임 불가, NESAS=개발·생명주기 감사+제품 평가·제품 평가는 해당 SCAS 기준, 결함 비용 배수 문구 정교화(SEI 정량 연구 존재·보편 배수 아님). 근거 위치: SP 800-218 Section 2·Table 1, GSMA FS.15·FS.16·FS.47 — 공개 문서 미기재. 미기재: Attestation 적용 기준일(2022-09-14), SDL 연혁 연도. 연쇄 수정: threat-modeling/risk-assessment.md 위험 소유자 고정 표현 완화)
- 02 ssdf-maturity-models.md ✅(검증 반영: SSDF 실천 PO5·PS3·PW8·RV3=19 확인, SSDF는 성숙도 단계·점수 체계 자체 미정의, SAMM v2 기능5·실천15·흐름2·단계1~3·Toolbox 확인·Secure Architecture 명칭 정정, SAMM 처방형/BSIMM 기술형은 각 프로젝트 자기 설명·처방형≠동일 구현 강제, BSIMM 영역4·실천12 확인·Level 1~3=관찰 빈도(순차 성숙도 아님)·판별 갱신이나 구조가 매번 바뀌진 않음, SSDL 풀네임 유지(BSIMM 용어집은 Secure SDL), Satellite=분산된 여러 역할·Security Champions로 불림, 62443-4-1은 개발자·유지보수자 대상, DSOMM 확인, SSDF References는 작업별 참조·1:1 동등성 아님. 거절: DSOMM Lab Project 분류(메타데이터). 보류 해제: PW 실천 순서·명칭은 현 문서 유지 — 사용자가 SP 800-218 v1.1 Table 1로 확인(PW.1·2·4·5·6·7·8·9, PW.3은 v1.1에서 PW.4로 이동, "Create and maintain well-secured software"는 PW.4.2 작업 문구이지 실천명 아님, 기본 보안 설정=PW.9). 1차 검증 의견 오류. Table 1 나열 순서는 구현 순서·중요도 아님 문장 추가. 근거 위치: SP 800-218 Table 1 — 공개 문서 미기재)
- 03 security-requirements.md ✅(검증 반영: ASVS 5.0 수준 정의 원문 취지로 교체·L1도 외부 침투 테스트만으로 검증 보장 안 됨(4.0 블랙박스 설명은 5.0에 안 맞음), 누적 구조·부분 상향은 조직 맞춤화로 구분, 17개 장 명칭 확인, 판 포함 식별자 v5.0.0-x.y.z 권고·판 없는 식별자=최신판, ASVS 용도 확장, MASVS 확인·MASTG 언급, Misuse Case=Sindre·Opdahl 체계화 / Abuse Case=McGraw·Hope 등 적용·소개(창시 단정 안 함)·혼용, SQUARE 9단계 전체 절차, 27034 ONF·ANF·증거 기록, 800-160 제목·보호 필요→이해관계자 요구사항→시스템 요구사항, 5G SCAS 제품 유형별·TS 33.117 일반 카탈로그, "대부분의 취약점" 단정 제거·원인 다양, 재설정 수용 기준을 Forgot Password Cheat Sheet 기준으로 교체(세션 무효화는 정책·침해 의심 시 필수, 감사 로그는 Cheat Sheet 직접 권고 아님). 미기재: ASVS 요구사항 수 약 350, 논문 연도). 기준: OWASP ASVS 5.0
- 04 secure-coding.md ✅(검증 반영: Top 25=CVE 근본 원인 CWE 매핑의 빈도×평균 CVSS·매핑 보정 포함, Weakness 추상화 4수준 설명·모든 약점이 4단계 아님·Category/View는 추상화 단계 아님, 매핑 지침 Base·Variant 우선(억지 하위 선택 금지), CWE 19개 번호·이름 확인·정식명 예·862/863·117/209 구분, 정규화→검증 후 재디코딩 금지·XXE는 파서 설정(DTD 비활성화·외부 엔티티/DTD 차단), 매개변수화는 인가 오류 못 막음, CSS는 직접 삽입 금지·고정 속성+허용 목록, URL은 파라미터 값 인코딩, DOMPurify·Sanitize 후 수정 금지, OS 명령은 실행 회피 우선·인자별 검증·Argument Injection, 역직렬화는 JSON도 스키마·크기·깊이 검증·pickle 예, 로그 금지 항목 확장·해시/가명·CR/LF 정제, 메모리 안전 언어 예 확인·보장 범위 차이·완화 기법(Stack Canary·ASLR·실행 불가 스택·CFI) 우회 사례, 환경 변수는 비밀 저장소 대체 아님, Quick Reference Guide 보관→OWASP Developer Guide로 교체, MISRA Critical Systems 설명, Package Hallucination·Slopsquatting(USENIX 연구). 미기재: MISRA C:2025·C++:2023 판, 연구·자료 연도)
- 05 security-testing.md ✅(검증 반영: IR 8397 11개 기법 순서·명칭 정교화(언어 제공 검사·보호=하드웨어·OS 완화 포함, 코드 기반 테스트, 포함된 소프트웨어 구성요소 확인), Taint=Source→Propagation→Sink·Sink 문맥에 맞는 처리 여부·Prepared Statement 예·도구별 정의 차이, IAST/RASP 목적 구분·같은 에이전트 기술 다른 모드 가능, Fuzzing 세 방식 비배타·libFuzzer·AFL++·ASan+UBSan, OSS-Fuzz 무료 지속 Fuzzing·개발자 보고, SCA Reachable≠악용 가능·복사 코드는 매니페스트 기반이 놓칠 수 있음(일부 도구는 지문·바이너리 분석), 화이트박스 효율은 SP 800-115 설명 인용·발견 수 단정 제거, Benchmark 실행 가능 시험 앱·CWE·기대 결과·TPR/FPR 수식·Accuracy Score(Youden), SARIF 현행 2.1.0·2.2 초안, SP 800-115 공식 대체 문서 없음·IR 8397·SP 800-218로 보완, PTES 7단계·업계 공개 프레임워크, DAST 인증 검사는 인증 필요 기능 조건·Spidering/Active Scan 데이터 영향·Passive Scan. 13번(OWASP DevSecOps Guideline)은 검증자가 근거로 인용해 유지. 근거 위치: SP 800-115 Appendix C, IR 8397 Sections 2.1~2.11 — 공개 문서 미기재. 미기재: IR 8397·SP 800-115 발행 연월, SARIF Errata 01, SARIF 2.2 공개 검토 시점)
- 06 software-supply-chain.md ✅(검증 반영: NTIA 3묶음·7필드 확인, CISA 최소 요소 갱신판은 공개 의견수렴 초안(Supplier→Software Producer, 해시·라이선스·도구명·생성 맥락 추가)·정식 아님(검토자 제시), CISA SBOM 6종 확인·Build SBOM 우위 단정 완화·Analyzed와 상호 대조, SPDX 2.x가 ISO/IEC 5962·3.0은 별도 ISO 아님, CycloneDX ML 모델·암호 구성요소, PURL ECMA-427, SLSA 기준 v1.2(Build·Source Track 정식)·레벨 공식명·L3 임시 환경·캐시 오염 방지·서명 비밀 보호, in-toto Statement 위 SLSA predicate, Sigstore Fulcio(CT 로그)/Rekor/Cosign/TUF 역할 구분, Dependency Confusion 출처 강제·우선순위만으로 부족, Log4Shell JNDI·xz 배포 파일 백도어·SolarWinds Orion, Scorecard 휴리스틱·오탐·미탐, S2C2F 8실천·4단계, 서명=무결성·신원 확인이지 안전 보증 아님, AI BOM은 단일 표준 아님. 미기재: NTIA 2021·CISA 2025-08 공개일, ECMA-424 제2판·CycloneDX v1.7, SPDX 3.0 판, CVE 번호·CVSS 10.0, xz 영향 버전)
- 07 cicd-pipeline-security.md ✅(검증 반영: OWASP CI/CD Top 10 명칭·순서 확인·한 줄 설명 정교화, PPE 3유형·Public PPE=3PE는 상황 구분, OIDC는 작업이 명시적으로 요청(id-token: write)·aud/sub 검증·사업자별 명칭 차이, 외부 포크 pull_request는 기본으로 비밀 미전달·읽기 전용 토큰, pull_request_target 자체가 아니라 외부 PR 코드 실행이 위험(pwn request), 공개 저장소 Self-hosted 러너 회피·지속 침해, 전체 길이 SHA 고정·워크플로 의존성 잠금 파일(검토자 제시, 에이전트 독자 확인 불가)·일반화 표현으로 기재, 마스킹은 문자열 일치·변환값 별도 등록, 필수 상태 검사+CODEOWNERS+우회 권한·skipped 통제, Terraform sensitive는 state에서 값 제거 안 함, NSA·CISA 문서=공동 CSI, Admission Controller는 구현 방법 중 하나(VAP·Gatekeeper·Kyverno). 미기재: SP 800-204D·CSI 발행 연월, Terraform 1.10 ephemeral)
- 08 vulnerability-response.md ✅(검증 반영: CVD는 수정 후 공개가 필수 아님·악용/무응답 시 앞당김, RFC 9116 Informational·/.well-known·Contact 필수·절차/법적 보호 아님, CNA 승인 Scope 내 발급, CVE 레코드 CWE·CVSS 선택·CVE Program vs NVD 구분, VEX 4상태·Not Affected 근거 SHOULD/없으면 impact statement MUST·Affected action statement MUST·근거 식별자 5개, CSAF VEX 프로필·CycloneDX·OpenVEX(커뮤니티), CSAF 2.0 OASIS Standard·2.1 공개(검토자 제시), FIRST 프레임워크 구조·운영 모델, RV 3실천 확인, CRA 악용 취약점 보고 2026-09부터·24h/72h/수정 후 14일·대상 한정(검토자 제시, 날짜는 내용상 기재), 공개 기한 45·90일 예·기계적 적용 아님, VDP vs 버그 바운티, Safe Harbor 한계, 변형 분석=근본 원인 일반화·CodeQL·후보 검증, CERT 역사적 약어·상표·CERT/CC. 근거 위치: CRA Article 14 — 공개 문서 미기재. 미기재: CSAF 2.0 승인일, RFC 9116 발행 연월·저자, CRA 일반 적용일 2027-12-11·오픈소스 관리 주체 의무(이 문서 범위 밖, SbD에 기재))
- 09 secure-development-in-practice.md ✅(검증 반영: 800-218A 제목·SSDF 보강(augment)·800-218과 함께 사용·독자 3종 확인, 상위 그룹 분류만 공유(세부는 추가), 범위=데이터 수집·설계·학습·미세 조정·평가·통합, AI 시스템 배포·운영은 범위 밖, 주제는 문서 요약이며 원문 목차 아님·보호 대상에 모델·가중치·파이프라인 포함, 2.1 표 보강(Web 서비스 간·외부 API, Cloud 제어면·오케스트레이션 설정, AI 파이프라인·모델 저장소, 5G 가상화 NF와 Cloud-native 중첩), 5G 지원 기간·배포 일반화 완화, NESAS 제품 평가=해당 유형 SCAS, safetensors 우선이나 설정·토크나이저·사용자 코드·로딩 라이브러리 별도 검증, RAG 검색 시점 사용자 권한·모델에 권한 판단 맡기지 않음, 출력 검증·인코딩, 릴리스 추적·위험 기반 표본은 실무 관행(표준 절차 아님), 5.2 표 한 활동이 여러 그룹에 걸침. 2.1·5.2 표 셀 단위 재검증 반영: 5G 신뢰 경계(SBA·RAN·Core·관리 인터페이스)·산출물(펌웨어·NF 패키지·인증서·키), Cloud 배포 자동화·단계적, AI 배포(버전 교체·미세 조정·설정 변경)·프롬프트는 버전 관리 대상 템플릿으로 한정, PO Web·Cloud는 조직 준비 활동으로 표현, RV Web 모니터링·평가·수정, RV AI 접수·평가·우선순위·대응. PS·PW 행 유지. 근거 위치: SP 800-218A PO.3.3·PO.5·PS.1, SP 800-218 PO.3.3 — 공개 문서 미기재. 미기재: 800-218A 발행일, OWASP LLM Top 10 항목 번호). Secure Development 01~09 완료.

### Security Operations
- security-fundamentals/README 로드맵 순서를 코드 번호(07 SecOps → 08 Web)에 맞춤.
- README 큰그림 ✅(검증 반영: SP 800-61r3 CSF 2.0 Community Profile·Final, CSF 6기능 모두 사고 대응에 관여·GIP는 준비·기반, SP 800-92 Final·Rev. 1(로그 관리 계획 지침) Draft, SP 800-137 ISCM·800-86 확인, ATT&CK=관찰 기반 지식베이스·D3FEND=대응책 지식 그래프(처방 아님), Sigma 변환·제품별 차이, TAXII 공식 표기 eXchange·STIX 형식/TAXII 프로토콜·OASIS CTI TC, FIRST 모든 서비스 요구 아님, SOC=조직 기능·MSSP 결합, CISA Playbooks 정식명·FCEB용, 문서 목록에 포렌식(05)·IoC 공유·신뢰도(06)·운영 지표(09) 명시, 주제 분리 표 추가. 근거 위치: SP 800-53 Rev. 5 IR-5(14) — 공개 문서 미기재): 9개 문서(핵심 01~05, 확장 06~09).
- 01 security-operations-fundamentals.md ✅(검증 반영: CSF 여섯 기능 모두 사고 대응에 필요, 800-61r3 Community Profile·Rev. 2 생명주기 대비 위험 관리 통합 확인, 사고 정의에 '적법한 권한 없이'·법률·보안 정책·절차·허용 사용 정책, Event=관찰 가능한 모든 발생·Adverse Event=원인 무관 부정적 결과(정전·자연재해 포함)·세 용어는 개념적 구분이며 필수 승격 단계 아님, CSF 범주명 8개 확인, Improvement는 개선 기회·교훈 반영이며 개선이 그 범주에만 한정되지 않음, FIRST 5개 서비스 영역 확인·Event Management를 SOC가 맡을 수 있음·SOC/CSIRT 인터페이스, SOC·CSIRT 중첩·통합 명시, Tier 1·2·3 전형 역할·표준 강제 아님, Playbook/Runbook 실무 구분·같은 뜻으로 쓰는 공식 가이드 있음(검토자 제시: NCSC·AWS), MTTR 확장형 Repair·Restore 추가·측정 정의 4요소, MDR 범위는 계약에 따름, CERT 고유 명칭 주의, ISCM 6단계 확인·대응=Mitigate/Accept/Transfer·Share/Avoid·Reject 관리 활동, ISCM과 SOC 관계. 근거 위치: CSF 2.0 Appendix A Table 1(DE.CM·DE.AE·RS.MA·RS.AN·RS.CO·RS.MI·RC.RP·RC.CO, ID.IM), SP 800-61r3 Introduction 정의, SP 800-137 Figure 1 — 공개 문서 미기재)
- 02 security-logging.md ✅(검증 반영: 800-92 정책·프로세스·인프라 구축·운영, Rev. 1 제목 Cybersecurity Log Management Planning Guide·플레이북·IPD 초안, 수명주기는 개념 모델·Rev. 1 정의=생성·전송·저장·접근·폐기, OWASP 기록 대상·금지 데이터 확인·삭제·마스킹·정제·해시·암호화 권고·세션 ID 해시, 4요소는 실무 요약, 성공 로그+맥락 필드로 구별, 로깅 설정 변경/기능 중단/삭제·변조 구분, RFC 5424·5425·5426·3164 지위 확인·MSG 선택, PRI=Facility×8+Severity·Facility 0~23, RFC 3339 시각·3164 `Mmm dd hh:mm:ss`, UDP 손실 탐지·강한 송신자 인증·위조 방지·기밀성 없음·비신뢰망 비권장·IPsec, event_time/collected_time은 운영 권고, 4688은 프로세스 생성 감사 필요·명령줄 정책명·민감정보 주의, Linux 경로 배포판별·auditd 커널 감사·journald 수집 범위, 해시 체인 끝 잘라내기→외부 체크포인트·서명, WORM 구현별 차이, 무결성 기법은 보호 체계 편입 이후, 개인정보 해당은 결합 가능성·맥락 판단(한국 개인정보 보호법 정의 반영, 조문 번호 미기재), 가명처리 vs 마스킹·가명정보도 법 적용, Legal Hold=조직 법무·컴플라이언스 절차·보호 의무 유지, 수집기·전송·저장소 장애 감시, 로그 접근 감사, 보존 정책 항목. 거절: SP 800-92 발행 연도(메타데이터). 근거 위치: 개인정보 보호법 제2조 — 공개 문서 미기재)
- 03 siem-data-pipeline.md ✅(검증 반영: SIEM 정의에 정규화·탐지·제품별 차이, SIEM·레이크 병렬 수신·SOAR 독립형/통합형, ACSC 'SIEM을 전체 로그 저장소로 쓰지 말 것', OCSF(Category·Event Class·Attribute·Object·Profile·Extension)와 ECS(event.kind·category·type·outcome) 구조 구분·정규화 예, UEBA=기준선 기반 이상 행위 탐지·점수 방식 제품별, SOAR Response=조사·격리·차단·복구·사례 관리·Human-in-the-loop, XDR 신원 영역·단일 표준 없음, exactly-once는 구성 요소 내부 vs end-to-end·중복 제거·멱등성·트랜잭션, Backpressure 정의와 실패 결과, ACSC 3문서(Executive·Practitioner·Priority Logs)·우선순위는 출발점·수집 누락 감시·수집 정책 기준선과 변경 승인, SIEM vs 레이크는 역할 경향·대체 관계 아님·원본 무조건 보관 아님, 보강 시점 장단점 보완·Schema-on-write/read 혼합, 위험 기반 표본 추출·전체 수집 대상 로그 예, 원본 보관은 비용·개인정보 고려, SOAR 연동 권한 탈취 시 악용 예·Vault·단기 토큰·하드코딩 금지, 탐지 기능 변경 감사 대상·기록 항목. 거절: 지침 공개일·참여 기관 전체 목록(메타데이터), Kafka 등 제품명 근거는 일반화해 미기재. 범위 이관: Detection Engineering(Sigma·ATT&CK 커버리지·Detection-as-Code·규칙 시험) → 04)
- 04 threat-detection.md ✅(검증 반영: Pyramid of Pain David Bianco 귀속·RFC 9424(Informational)·단계별 영문 등급·경향이며 절대 법칙 아님, Benign True Positive 비표준·Positive 정의에 따라 판정 달라짐, ATT&CK 풀네임·Enterprise에 SaaS·네트워크 장비, v18 탐지 구조 Detection Strategy(DET)·Analytic(AN)·Data Component(DC)·Data Source deprecated(검토자 제시), ATT&CK ID≠STIX ID·도메인 간 중복 가능, D3FEND 우선순위 미지정, Sigma 필수=title·logsource·detection·id 선택(UUID 권장)·SigmaHQ 저장소 관례 구분·logsource 3필드 선택 조합·pySigma·변환 파이프라인, status≠level, YARA 문자열·바이너리 패턴(파일·메모리)·Snort/Suricata 조건, Atomic Red Team YAML·허가 후 실행, Navigator 색칠≠검증, 커버리지 5단계는 실무 모델·운영 중도 품질 보장 아님. 보류 후 사용자 확인으로 반영: ATT&CK v19 전술 개편(Defense Evasion → Stealth TA0005 + Defense Impairment TA0112, Enterprise 15개 전술), T1070.001 → T1685.005(Disable or Modify Tools 하위, Defense Impairment), T1070 Indicator Removal 유지(stride.md 영향 없음), Sigma 태그 attack.defense-impairment·attack.t1685.005, 이전 ID 재매핑·기준 버전 명시 안내. 거절: Pyramid 블로그 발표 연도, ATT&CK 릴리스 월(메타데이터))
- 05 incident-response.md ✅(검증 반영: GIP는 준비만이 아니라 예방·피해 감소·개선 지원, Respond에 보고·통지·소통, Rev. 3 세 층(준비/사고 대응/Improvement 통한 교훈·지속적 개선)·교훈은 여섯 기능 전반, Rev. 2 철회·Rev. 3가 재구성, Rev. 3 기능·범주·하위 범주 행 단위·R/C/N 구분, SP 800-86 4단계=포렌식 절차(생명주기 아님)·단계별 설명, RFC 3227 제목·BCP 55·예시 순서·수집 우선·단계 기록·종료 전 휘발성 확보·연결 해제가 삭제 장치 작동 가능, 네트워크 토폴로지, 27035 시리즈 Part 1~3 역할, 역할은 고정 직책 아님·겸임·외부 위탁, 격리 판단 요소(Rev. 2 기준)·진행 중이면 증거와 격리 병행·부분 격리 장단·'진행 중 아님'≠지연 허용·샌드박스 유도 위험, 자격 증명은 영향 범위로 식별·인증서 폐지, 교체 시점 예외(즉시 차단 시 병행), krbtgt 2회 재설정·기본 티켓 수명 기준 최소 10시간 간격·복제 상태 검토(검토자 제시), 백업 무결성·복원 가능성·백업 시스템 침해 여부, 의존성 고려 단계적 복구, Chain of Custody NIST 정의·해시는 보완 기록, CISA Playbooks EO 14028·FCEB·민간 의무 아님, Blameless는 실무 원칙(표준 의무 아님)·과제 추적 필드도 관리 방법. 거절: Rev. 3 발표일, RFC 3227 발행일, ISO 판 연도·검토 상태(메타데이터). 근거 위치: SP 800-61r3 Figure 2, CSF 2.0 RS.AN-06·RS.AN-07 — 공개 문서 미기재)
- 06 threat-intelligence.md ✅(검증 반영: 미국 정보공동체 6단계(Planning~Evaluation)·피드백=Evaluation, PIR 군사·정보 기원과 CTI 응용, 4수준은 실무 분류·산출물은 여러 수준 혼합, RFC 9424 제목·내용(정밀도·취약성·수명 종료), ISAC 기원(중요 기반시설 분야별)·ISAO·배타 유형 아님, TLP 2.0 네 색+AMBER+STRICT·RED=특정 교환·회의·대화 참여자·AMBER+STRICT 고객 불가·TLP는 정보 취급 표시(기술 통제 아님), STIX JSON·TAXII RESTful API·독립 표준, SDO 전체 18종·SCO 별도 목록, valid_from 필수·valid_until 선택, confidence 0~100 작성자 판단, object_marking_refs·granular_markings, TAXII 계층·권한 단위, Admiralty A~F/1~6 표(대표 설명·기관별 차이·사이버 표준 아님) 5.3 신설, Kill Chain 보편 모델 아님, Diamond Pivot 예, MISP 이름 유래·현재 범위·TIP 일반 명칭, 공유 IP(클라우드·프록시·VPN·CGNAT·침해 정상 서버)·단독 판단 금지·차단 절대 금지 아님, 만료는 지표 종류로 고정하지 않음(해시는 쉽게 무력화, IP·도메인이 더 오래 갈 수 있음) — 기존 '해시 길게·주소 짧게' 서술 수정, Attribution 어려움 근거·기업 실무 우선순위·확신도 표기. 거절: RFC 9424 발행일(메타데이터). 미기재: PDD-63 명칭(본문은 '미국 중요 기반시설 분야별 도입'으로 일반화))
- 07 vulnerability-patch-management.md ✅(검증 반영: 800-40r4 패치 관리 정의(식별·우선순위·확보·설치·검증)·예방 정비·공동 전략·OT/IoT/모바일/클라우드/VM/컨테이너 포함, 위험 대응 4종 세부 예, 4개 시나리오(정기 패치·긴급 패치·긴급 완화·패치 불가), Maintenance Group, 구매 시 지원 기간 확인, 지표는 전체 패치율만으론 부족, 공통 기한 미규정≠조직 기한 불요, CIS 자산·소프트웨어 목록은 의존 관계(순차 의무 아님)·인증+비인증 스캔, 비인증은 적게 찾는 경향, 에이전트 장단·세 방식 비배타, Backport 오탐·배포판 권고·OVAL, VEX 상태 4종·제품·버전·구성 한정, BOD 26-04 현행(FCEB)·22-01 폐지·대체·노출·자동화·기술 영향 반영·민간 권고, 악용 중 취약점 IoC 검색·행위 분석·CISA Playbooks, 가상 패치 한계·제거 조건, 불변 인프라 한정·호스트·커널·런타임 별도, CTEM Gartner 5단계, EASM 대상, 기한 예시는 FCEB 의무와 구분. risk-scoring.md BOD 22-01 서술 과거형·폐지 명시로 정합. 거절: BOD 발표일, CIS Safeguard 번호(공개 문서 미기재), 예시 기한 숫자 구체화(예시는 '수일·수주' 유지). 근거 위치: SP 800-40r4 2.1, CIS Safeguard 7.5(1.1·2.1·4.1 선행) — 공개 문서 미기재)
- 08 threat-hunting-emulation.md ✅(검증 반영: 헌팅 정의를 '놓쳤을 수 있는 악성 활동·의심 행위'로·결과가 침해 발견일 필요 없음(SANS), 비교표는 경향·출발점에 기준선·이상 징후, 4유형은 실무 분류·PEAK 3유형·TaHiTI와 대비·지표 검색 헌팅 여부는 목적·깊이, Stacking vs Long-tail 구분·Grouping/Clustering 분리·Pivot=조사 전략·같은 역할 자산끼리 비교·시간 동기화, Hunting Loop Sqrrl 귀속·표준 아님, HMM David Bianco·수준명 5개·헌팅 역량만 평가, PEAK Splunk SURGe·3단계·Knowledge는 전 단계·M-ATH·순서 조정 가능, TaHiTI 네덜란드 금융권·Initiate/Hunt/Finalize, 활동 구분표 차원 차이(레드팀≠모방, 퍼플팀=협업 방식, 침투 테스트 공유 수준 다양, BAS는 대체 아님), 평가표는 예방·로그 생성·수집·탐지·경보 전달·조사·대응 개별 기록, RoE SP 800-115 정의·침해 발견 시 보고·사고 대응 개시·해당 시스템 시험 중단·재개는 사고 대응 책임자와 승인권자, CTID 라이브러리(Full·Micro Emulation, 계획 모음)·CALDERA(플랫폼, 별개)·Atomic Red Team(Red Canary), TIBER-EU ECB·통제 팀·다른 산업 적용 가능·각국 채택·DORA TLPT 기준에 맞춰 갱신. 거절: TIBER-EU 갱신 시점·SANS 연구 연도(메타데이터). 미기재: DNB ART Purple Team Guide(검토자 제시))
- 09 security-operations-in-practice.md ✅(검증 반영: 5G 코어 물리·가상화 공존·가상화 시 클라우드·컨테이너·오케스트레이션·호스트 로그 함께 분석, 상용 AI는 Web·Cloud가 많음·온프레미스·엣지·단말·폐쇄망 별도, 로그 생성·수집·상관분석 주체, Brute Force/Password Spraying/Credential Stuffing 구분(기존 '자격 증명 대입=많은 계정에 소수 비밀번호' 오류 수정), 세션·갱신 토큰 폐기·API 키 교체·JWT 만료 전 유효, 클라우드 관리 평면 감사 로그(계정·구독·프로젝트·사용 지역)·데이터 접근 로그 기본 꺼짐 가능·중앙 저장·무결성, 처음 보는 지역 단독 악성 아님, 증거 스냅숏 기록, 책임 경계별 가시성·사업자 영역 포렌식 한계, 5G 로깅 SBI·SEPP·본문 전체 저장 아님·통신비밀, 탐지·대응 세부(SEPP 정책·메시지 검증·속도 제한, 이중화·평면 관계, 단계), TS 33.501·33.117·SCAS·NESAS=공급자·제품 평가·사업자 운영 보안 범위 밖, AI 검색 문서는 ID·버전·출처·점수·권한, 도구 호출 세부, 비결정성 vs 재현성 부족, MTTD 시작 미확인 사건 처리·변형 명칭, MTTR(Respond) 시점 정의, MTTR(Recover) 시작=실제 사고 시작·복구≠해결, 제외 건수·사유, CISA FISMA 지표 정의 예, 자동화 안전장치(승인 대상·영향 확인·fail-safe), 간접 프롬프트 주입·데이터/지시 분리·AI 결과만으로 핵심 조치 자동 실행 금지, 점검 순서=SP 800-53A Examine·Interview·Test 실무 구성·순서 조정 가능·교차 확인, CSF Implementation Tier 성격·SOC 전용·인증 아님, SOC-CMM 5영역·0~5·Capability, SIM3 Open CSIRT Foundation·4영역·SOC 적용, MITRE 11 Strategies=전략 가이드. 거절: SOC-CMM·SIM3 버전 번호, MITRE 간행 연도, NIST AI 800-4·ITU-T X.1814/X.1818(본문 근거로 미사용, 검토자 제시). 셀 단위 재검증 반영: 2.1 핵심 로그 전부 맞음, Cloud '탈취한 자격 증명·역할 세션', AI 'RAG 검색 데이터 오염(학습 데이터와 구분)', Web '고위험 기능의 임시 제한·중단', 5G '서비스 영향·이중화 검토 후 망 기능 격리', 5G '가용성·서비스 연속성 요구가 매우 높음'(기밀성·무결성 경시 아님), 3.6 단일 단말 격리=사전 승인 일반 단말·핵심 자산 제외 조건·단일 계정 세션 폐기 중요 서비스 계정 별도 승인, 패치 배포 환경별 자동화 범위 표(사무 PC·웹 서버·클라우드·5G 코어·OT, SP 800-82r3), 증거 보존 실행/판단 분리, 자동화 기준=오탐·업무 영향·복구 가능성·사전 승인, 회귀 시험은 시험 데이터·승인 환경. vulnerability-patch-management.md '가용성이 최우선' 표현도 정합. 미기재: AWS Security Incident Response 격리 기능(검토자 제시, 제품 사례). Security Operations 01~09 완료.)
- 예정 파일명: 01 security-architecture-fundamentals.md / 02 defense-in-depth.md / 03 zero-trust.md / 04 network-segmentation.md / 05 secure-by-design.md / 06 identity-centric-architecture.md / 07 resilience-recovery.md / 08 security-architecture-in-practice.md.
- 다른 영역에서 Security Architecture README를 가리키던 "(작성 예정)" 12곳 제거(README에 내용 생김).

### Web & Application Security (`security-fundamentals/web-app-security/`)
- README 큰그림 ✅(검증 반영: Top 10:2025 A01~A10 순서·명칭 확인, '2021판 대체' → '최신 정식판'(identity-attacks.md·top-10 스텁도 정합), SSRF→A01·XSS→A05 확인, Top 10=awareness·위험 식별·교육·우선순위에도 사용, 매핑 범위 구체화(A03 의존성·빌드·배포 인프라, A06 위협 모델링·보안 설계·아키텍처·업무 논리, A08 아티팩트 무결성·역직렬화·공급망과 연결, A10 예외 처리·Fail-open), API Top 10 2023 확인·API4 명칭 Unrestricted Resource Consumption, ASVS 5.0 안정판, WSTG 안정판 4.2·5.0 개발 중 제외, OAT는 정상 기능 자동화 악용 포함, RFC 9110 Internet Standard·6454·6797·6265 Proposed Standard·rfc6265bis Internet-Draft·Fetch Living Standard·CSP3 Working Draft 확인, CWE/CAPEC 확인, 약어 확인·IDOR(취약점 패턴)/BOLA(위험 범주) 관계, 5G SBI는 제어 평면 NF 서비스·HTTP/2+JSON RESTful은 TS 29.500·보안은 TS 33.501로 역할 분리, LLM 출력 처리는 문맥별 검증·인코딩 누락이 전제·LLM10:2026 Improper Output Handling(검토자 제시, 2025판은 LLM05) 기준판 명시·기준 표준에 OWASP LLM Top 10 2026 추가. 거절: ASVS 5.0.0 공개일, CSP3·rfc6265bis 상태 기준일, TS 29.500/33.501 ETSI 공개일(메타데이터).): 1. 지도(요청 경로 6지점, 세 질문 설명 틀, OWASP Top 10:2025 → 문서 매핑, 다른 하위영역 관계) / 2. 문서 목록 01~09(핵심 01~05, 확장 06~09) / 3. 기준 표준 / 4. 범위 경계 / 5. 연결.
- `ai-security/llm-security/README.md`: 문서 기준은 OWASP Top 10 for LLM Applications 2026으로 표시되어 있으나, 예정 주제 목록은 2025판의 항목 순서 및 명칭을 따르는 것으로 보임. AI Security 영역 작업 시 2026 정식판의 항목명·순서·범위와 대조하고 README 및 하위 문서 링크의 일관성을 확인할 것. 현재 검증 범위에서는 수정하지 않음.
  - 확인 1 기준 버전: OWASP Top 10 for LLM Applications 2026 정식판인지
  - 확인 2 예정 주제 목록: 2025판의 항목 순서·명칭이 남아 있는지
  - 확인 3 문서 간 일관성: README 설명, 하위 문서 링크, 예정 주제 목록이 모두 2026판 기준과 일치하는지
- 01 web-security-fundamentals.md ✅(검증 반영: RFC 9110 공통 의미·9110~9112 Internet Standard·9113/9114 Proposed Standard 확인, stateless=요청 의미가 연결 상태에 기대지 않음(세션 불가 아님), Safe=상태 변경 요청 안 함·부수 효과 허용, 멱등=의도한 효과·내부 로그 제외, PATCH 특정 요청은 멱등 설계 가능, 모든 OPTIONS가 preflight 아님, XFF=비표준·Forwarded RFC 7239·신뢰 경계 밖 값 불신·신뢰 프록시가 추가·정규화한 값만, Host 헤더 공격 확인, Fetch 금지 요청 헤더 예시 구체화·브라우저 제한을 서버 신뢰 근거로 삼지 않음, Smuggling 구현 의존·방어(파싱 일관성·모호 메시지 거부·연결 재사용), Cache Poisoning 확인, Method Override 우회는 미들웨어 순서 의존·실행 메서드 기준 인가, 토큰 CSRF 위험은 자동 전송 여부로 판단(쿠키 저장·Basic 인증 예외)·XSS로 토큰 없이 요청 가능, HttpOnly는 XSS 자체 차단 아님·Secure는 HTTPS 강제 아님(HSTS), CVE=개별 취약점 식별자(분류 체계 아님)·CWE↔CAPEC 다대다, CWE/CAPEC 번호·명칭 확인(89/66, 79/63, 352/62, 918/664, 22/126, 502/586), IDOR CAPEC '직접 대응 단일 항목 지정 안 함', Top 10은 범주별 CWE 목록으로 판단·CWE-23/CAPEC-139 세분 항목, CWE·CAPEC=MITRE 관리·CVE=CVE Program(MITRE 약어 설명 정정, secure-development README·secure-coding·vulnerability-response 약어 줄도 정합), TRACE·XST 역사적 맥락, SBI 확인. 유지: Path Traversal=A01(검증자 '확인 필요'만 제시, 반대 근거 없음 — 범주는 공식 CWE 매핑 목록 대조 원칙을 본문에 명시). 거절: CVE Program 후원 기관명(운영 주체 메타데이터). 근거 위치: RFC 9110 3.3·9.2.1·9.2.2·9.3.8, RFC 5789 2, RFC 7239 7.1·8.1, TS 29.500 5.1·5.2 — 공개 문서 미기재)
- 02 browser-security-model.md ✅(검증 반영: Origin·opaque null·SOP 읽기 차단 확인, 끼워 넣기≠읽기·이미지 등 제한적 정보 노출, postMessage 메시지 구조 검증, Site=스킴+등록 가능 도메인 확인, Strict 첫 진입 쿠키 누락·Lax=교차 사이트 최상위 탐색 중 안전한 메서드·POST/iframe 미전송, SameSite 생략 기본값은 초안 Lax·적용 브라우저 있음·호환성 예외 구분(검증자는 '현대 브라우저 일반적으로 Lax'라 했으나 브라우저별 차이 기억 → '적용한 브라우저도 있다'로 범위 한정), Domain·접두사 확인, CORS≠접근 통제 확인, preflight 조건(safelisted 헤더 값 형식·길이 제한, application/json·Authorization 예), Allow-Credentials 정확히 true, Vary: Origin은 Origin별 동적 응답일 때, CSP3 Working Draft 확인, nonce CSPRNG·응답마다·CSP2+는 nonce/hash 있으면 unsafe-inline 무시, strict-dynamic 신뢰 전파 위험·로더 주소 검증, frame-ancestors meta 불가·Report-Only meta 불가·보고 수신처 필요, frame-ancestors가 XFO보다 우선·충돌 예, RFC 7034 Informational, HSTS hard fail 확인, preload=브라우저 제조사 목록·includeSubDomains·해제 지연, nosniff·X-XSS-Protection 확인, COOP(브라우징 맥락 그룹 분리)/CORP(제공자 허용 범위 선언)/COEP(불러오는 쪽 명시적 허용 요구, CORS 자원은 CORS 규칙)·격리 추가 조건, 5G SBI는 브라우저 모델 비적용이나 TLS·OAuth·입력 검증 필요, LLM Markdown 이미지 유출과 img-src 한계. 거절: CSP3 개정일(메타데이터). 근거 위치: CSP3 3.2·6.4.2·8.2, RFC 6797 8.3·8.4, Fetch 3.6 — 공개 문서 미기재)
- 03 injection.md ✅(위협형 구성: Authorization Attacks와 같은 1 개요~5 대응·6 심화. 검증 반영: 정의를 '입력이 문법 구조에 영향'으로, 세 조건은 설명 틀(필요충분조건 아님·NoSQL 타입 예), 저장 프로시저·ORM·이스케이프·식별자 허용 목록·LIKE 확인, WSTG 분류 계층(In-band/Inferential/Out-of-band 아래 세부 기법), 피해 범위=권한·DBMS 기능·설정·네트워크(항상 RCE 아님), 2차 주입은 실행 시점마다 매개변수화, 이진 탐색 요청 수=⌈log₂M⌉, NoSQL 방어=서버가 질의 구조 생성·허용 필드·연산자·$where/$function/$expr 제한·서버 JS 비활성화·$ 키 거부는 보조, 셸별 메타문자 차이, -- 미지원 프로그램·인자 의미 잔존, LDAP RFC 4515 특수 문자·DN 이스케이프 별개·Search→Bind는 흔한 방식·RFC 4513 빈 비밀번호 unauthenticated bind·서버 기본 거부 권고, SSTI 영향은 엔진·환경 의존·샌드박스는 추가 계층, CSTI≠XSS(이어질 수 있음, WSTG 별도 항목), CRLF 차단은 일반적 경향, CSV 탭·CR·LF·구분자·따옴표, LLM01:2026 Prompt Injection·방어 계층, T1190 적용 조건, CWE-74 Class·Discouraged, CWE-1336/917 별개, CAPEC 1:1 아님. 반영(검토자 제시): CAPEC-676 NoSQL Injection, CAPEC-83 XPath Injection, CAPEC-137 Parameter Injection(관련 패턴). 미반영: CAPEC-1221 Template Injection — CAPEC 번호 체계상 존재 여부 의심(기억상 CAPEC ID는 1000번대 항목이 뷰·범주 위주) → 공식 목록 확인 전까지 '—' 유지. 거절: T1190 버전·수정일(메타데이터). 근거 위치: RFC 4515 3, RFC 4513 5.1.2·5.1.3, WSTG-CLNT-15 — 공개 문서 미기재)
- 04 cross-site-scripting.md ✅(위협형 구성. 검증 반영: XSS는 SOP 우회가 아니라 SOP가 신뢰하는 Origin 안에서 실행, CSRF 토큰은 스크립트 접근 가능한 위치일 때, A05 포함 확인, Reflected/Stored=전달·저장 방식·DOM=브라우저 DOM 처리·Server/Client XSS=처리 위치·비배타, 해시는 별도 요청으로 보내면 관찰 가능, Blind XSS 관리자 화면 한정 아님, URL 속성 겹친 맥락(구성 요소 URL 인코딩 후 속성 인코딩), type=application/json은 </script> 종료 태그 처리 못 바꿈(기존 서술 오류 수정)·직렬화기 이스케이프 또는 별도 응답+JSON.parse, 원본 저장·출력 시 처리 확인, Source/Sink 예 확인·src/href는 스킴·목적지 따라·localStorage는 신뢰할 수 없는 데이터일 때·setAttribute 실행 속성·script 요소의 textContent 예외·postMessage 검증, DOMPurify·mXSS 확인, Markdown 원문 HTML 끄기·스킴 허용 목록·정제, 프레임워크 기본 보호 한계, javascript: URL: React 19 href·src 차단(OWASP Cheat Sheet 설명, 검토자 제시)·Angular 자동 정제·Vue 백엔드 정제 권고, Trusted Types 자동 정제 아님·W3C Working Draft·구형 브라우저 미지원 가능, CSP 보고는 정책 위반 신호일 뿐, CWE-79·CAPEC-63/591/592/588 확인. 거절: Trusted Types WD 날짜, MDN 지원 표시 시점(메타데이터))
- 05 request-forgery.md ✅(위협형 구성. 검증 반영: Confused Deputy는 공통 설명 모델·대리인 차이(브라우저/서버)·CWE-441이 352·918 대체 아님, A01에 CWE-352·918(·441) 확인·API7:2023 확인, CSRF 조건은 전형 조건(필요충분 아님)·파라미터는 예측·제어 가능하면 됨, XSS 우회 확인, 폼 단순 형식 3종·text/plain JSON 파싱 조건·엄격 Content-Type은 유효하나 단독 아님, 로그인 CSRF pre-session·로그인 후 세션 폐기·재발급, 방어 우선순위(프레임워크 내장→토큰→Fetch Metadata→Origin/Referer 보완→SameSite·재인증), same-site≠same-origin, 상수 시간 비교는 서명된 Double-Submit HMAC 비교에 명시·누락·형식 오류 거부, SSRF 대상 확인, 주소 대체 표기는 파서별, userinfo 표준 문법(allowed.example은 사용자 정보)과 파서 차이 구분, gopher·ftp 스킴, 전체 URL 대신 식별자·도메인, 허용 목록은 목적지 특정 가능할 때 우선, IPv4·IPv6 모두 확인·검증 IP로 연결 고정·Host·SNI·인증서는 원래 호스트 이름, 재시도·대체 연결 재검증, '같은 파서'보다 검증 결과=실제 목적지, IMDSv2 PUT 토큰·HttpTokens=required·Hop Limit·토큰 응답 읽기 가능 시 위험, 0.0.0.0/8·0.0.0.0/32 IANA 의미·localhost 동일 아님, ::ffff:0:0/96 정규화, 클라우드별 메타데이터 헤더(AWS 토큰, Azure Metadata: true, GCP Metadata-Flavor: Google·metadata.google.internal), GuardDuty InstanceCredentialExfiltration.OutsideAWS는 후속 징후(검토자 제시), CWE-352·918·441·CAPEC-62·664 확인)
- 06 file-parser-attacks.md ✅(위협형 구성. 검증 반영: A01 CWE-22·A08 CWE-502 확인, .htaccess는 Apache 디렉터리 설정 허용 조건, 같은 Origin 활성 콘텐츠, 확장자 정책(이중·다중), 파일 서명은 보조, 재인코딩 한계·이미지 파서 공격 표면, 별도 등록 가능 도메인(하위 도메인 분리 한계)·attachment·nosniff는 보조, 압축 해제 처리 시간 제한, os.path.join·Path.resolve 절대 경로 확인, 경로 구성 요소 단위 비교·검사한 경로를 열기·TOCTOU·openat2 RESOLVE_BENEATH·Go os.Root(검토자 제시)·realpath만으로 불충분, 압축 링크 항목, CWE-98 정식 명칭·LFI/RFI·allow_url_include, CWE-23은 CWE-22 하위, Billion Laughs는 내부 엔티티만으로 발생·별도 방어, XML 취약 여부=처리 중 파싱·설정, DOCTYPE 거부·외부 파라미터 엔티티·XInclude·스키마/스타일시트 외부 자원·설정 실패 처리, 역직렬화=복원 중 생성자·콜백·속성 복원(모든 형식이 클래스명 담진 않음)·readObject·__reduce__·부작용 되돌릴 수 없음, 서명=무결성 보완(안전성 아님)·역직렬화 전 검증, JEP 290 필터 한계, yaml.safe_load·사용자 정의 생성자, BinaryFormatter 안전하게 만들 수 없음·.NET 9 기본 구현 예외(검토자 제시), System.Text.Json 다형성 명시 등록, JSON 다형성 위험, h2c·다운그레이드, 경로 정규화 변형은 서버별·Java 세미콜론 경로 매개변수, 정규화된 라우팅 경로 기준 인가·중복 파라미터 거부, RFC 8259 이름 고유 SHOULD 확인, CWE·CAPEC 12개 명칭 확인. 근거 위치: RFC 8259 4 — 공개 문서 미기재)
- 07 api-security.md ✅(위협형 구성. 검증 반영: API Top 10 2023 명칭·순서 확인, BOPLA=2019 API3+API6 통합·읽기/쓰기 따로, API9 확인, API10 타임아웃 추가, API4 자원 예를 공식 표현(CPU·메모리·대역폭·실행 시간·작업 수·반환 레코드 수·제3자 지출)으로·중첩 깊이는 GraphQL, UUID·DTO·BFLA·게이트웨이 확인, API 키=식별·사용량 통제·인증 요소로도 쓰이나 사용자 신원·권한 보장 불가, 속도 제한 IP 배제 아님·Retry-After 의미 RFC 9110, GraphQL 작업 수·객체 수·민감 작업 계정 단위 한도, Introspection은 공개 여부에 따라 비활성화 또는 인증 제한·필드 추측·추천 노출, Persisted Query≠Safelisting(APQ 캐싱만으로 허용 목록 아님), 리졸버는 중앙 업무 계층 인가를 호출, CSWSH 쿠키 자동 전송·핸드셰이크 Origin 허용 목록, 스캐너 한계(역할·업무 규칙)·다중 권한 계정 시험, CWE 표를 OWASP 페이지 References 그대로로 교정(API1 285·639, API3 213·915, API4 770·400·799, API5 285, API9 1059, API10 20·200·319)·862/863은 개별 분류용으로 분리. 거절: 'RFC 6585는 Proposed Standard가 아니라 Standards Track' — Proposed Standard는 Standards Track 안의 성숙도 단계라 배타 관계 아님(검증자 표현 오류), 문서는 지위를 적지 않아 변경 없음)
- 08 business-logic-automated-threats.md ✅(위협형 구성. 검증 반영: A06·API6 보완 관계, API6 흐름 예·방어 확인·Tor/프록시는 위험 기반, 업무 논리/경쟁 조건/자동화 세 개념 구분 문단 추가, Limit overrun·Single-packet attack(HTTP/2 요청 끝을 한 TCP 패킷에, 검토자 제시), 멱등 키는 원자적 갱신·트랜잭션 대체 아님·키 등록 원자성, 분산 잠금 소유권 변경, 프로세스 내 잠금 단독 방어 불가, 다중 테이블·외부 시스템 일관성, Idempotency-Key Internet-Draft 확인, 콜백 상태 재조회·중복 콜백 멱등, 금액=통화별 최소 단위·고정 정밀도 십진수·자릿수·반올림 규칙, OAT 9개 번호·명칭·21개 확인, Cracking/Stuffing 구분 확인, 봇 회피 수단은 일부·복합 신호, CAPTCHA OAT-009 풀이 대행·W3C 접근성·비대화형 방식 프라이버시 대가·무효 아님, 핑거프린팅 개인정보 해당 여부는 판단 사항, WSTG 4.2 업무 논리 9개 확인·개발판 결제 기능 항목 추가, CWE-840 Grouping(Category 아님, 기존 서술 오류 수정)·매핑 불가, CWE-799는 API6 References에 없음(관련 항목으로 표기 변경)·837 상위, 367은 362 계열. 거절: Idempotency-Key 초안 판 번호, OAT-003 명칭 변경 이력(문서에서 미사용), W3C Note 연도(메타데이터). 근거 위치: WSTG 4.2 4.10.1~4.10.9 — 공개 문서 미기재)
- 다른 문서의 Web README "(작성 예정)" 17곳(15개 파일) 제거.
- 09 web-app-security-in-practice.md ✅(작성, 검증 대기): 계층별 역할(브라우저·경계·RASP·코드·운영), WAF 탐지 방식·CRS·가상 패치·한계, RASP vs WAF, PCI DSS v4.0.1 자동화 솔루션 요구, ASVS(무엇)·WSTG(어떻게)·Top 10(우선순위) 역할, 점검 절차(실무 관행), 발견사항 예, Cloud·5G SBA·AI 적용, WAF 운영 점검, WSTG 4.2 12범주↔문서, 문서별 점검 질문. 검증 요청: CRS 점수 방식 기본·Paranoia Level, SP 800-53 Rev. 5 RASP 통제 강화(근거 위치: SI-7(17) — 공개 문서 미기재), PCI DSS v4.0.1 요구(근거 위치: Requirement 6.4.2 — 공개 문서 미기재), WSTG 4.2 범주 12개 명칭, SEPP·NRF 역할, 3GPP API 명세 기반 검증.
- **구조 정리: `web-app-security/owasp/` 폴더(스텁 3개)와 예정 문서 10·11 삭제.** 이유: 10은 README 1.3 Top 10 대응표와, 11은 `api-security.md`와 중복. OWASP는 목차 축이 아니라 출처. 대신 README 1.4 "OWASP API Security Top 10 2023과 이 지식베이스" 대응표 추가(기존 1.4 → 1.5). OWASP 자료 종류·판 정의는 References 작성 시. 링크 전환: identity-attacks 2, oauth2-oidc 2, token-security 2, authorization-attacks 1, secure-development README 1, api-security 2, references README 1, llm-security README 1(경로 언급), SUMMARY 3줄 삭제, rules-authoring 트리·예시(steering). 기각한 대안: KB 전체를 OWASP 9개 영역 분류로 재구성(최상위는 이미 영역 기준, 약 90개 문서 링크 파손), owasp-top-10.md 평탄화, 폴더 유지+README 축소.

### Certification Maps (`certifications/`) — ROADMAP 5절 1단계 ①
- 뼈대 ✅(작성, 검증 대기): `certifications/README.md`, `certifications/cissp/README.md`, 도메인 페이지 8개. SUMMARY에 `## Certification Maps` 묶음 추가.
- 목표 데이터: `ai/cissp-outline.tsv` (목표 62 · 세부 목표 277). 원천은 ISC2 CISSP Certification Exam Outline(목표 번호·영문 명칭·출제 비중). **현행 Outline과 대조 전** — 대조 후 차이가 있으면 tsv와 페이지를 함께 고친다. 출제 비중(16/10/13/13/13/12/13/10)도 같은 원천.
- D5 IAM = 샘플(설명 완료): 도메인 지도·목표별 설명·세부 목표 표·다른 도메인 연결·커버리지. 직접 설명 1건(5.4.2 Rule based), 작성 예정 1건(5.1.4 → Physical Security), 보강 예정(RADIUS·TACACS+ → Network Security).
- D1~D4·D6~D8 = 목표 목록 + 목표 단위 관련 문서 연결만. 설명은 해당 하위영역 진행에 맞춰 채운다.
- 검증 요청 대상(D5): JIT 두 의미(연합 첫 로그인 계정 생성·기한부 특권), Rule-based 정의(주체 무관 일괄 규칙), AAA=Authentication·Authorization·Accounting, RADIUS·TACACS+ 풀네임, 5.6 세부 목표 없음, Outline 문서 명칭 "CISSP Certification Exam Outline".
- 누락 점검: 도메인 페이지에 tsv의 모든 번호가 있는지 임시 스크립트로 확인(339/339). `kb_check.py` 확장 완료: `certifications/`를 공개 문서 범위에 추가, `ai/*-outline.tsv`의 모든 번호가 도메인 페이지(목표=`### N.M`, 세부=`- N.M.K` 또는 표 `| N.M.K`)에 있는지 ERROR로 점검(번호 첫 자리로 페이지 선택, `--no-cert`로 끔). 현재 339/339, 누락 주입 시험으로 탐지 확인.
- 규칙 개정 완료(ROADMAP 7절 4): rules-authoring에 트리 갱신(certifications·ai 파일·계획 하위영역 09~13), `certmap` 타입·3.5 템플릿, 3.1 Fundamentals 공격 유형 변형, 4절 SUMMARY 영역별 묶음(현재 5 + About 예정), 6.1.1 Outline 목표 번호 예외, 6.6 시험 대비 자료·파생물 저장소 금지, 출처를 폴더 축으로 쓰지 않음, `NN-MM-`는 5G 위협 전용, '확인 예정' 허용 문구 2곳 제거(kb_check 금지 패턴과 일치), 8절 체크리스트 타입별. 스킬: doc-review 전 영역·타입별로 재작성(자동 점검은 kb_check에 위임), kb-write-doc에 공격 유형·in-practice 템플릿, B2 자격증 도메인 페이지 절차, 지도 문서 중복 확인 추가. rules-privacy는 신원 결정(ROADMAP 7절 1) 전까지 유지.

### 메타데이터 최소화 전수 적용 (Cryptography·PKI & Identity·references·Cloud README)
- 제거: 발행·승인·게시·정정일, Errata 날짜, CNCF 졸업일, ATT&CK v20.1, CA/B BR v2.3.1, TS 33.220/33.310 판, "확인 예정" 셀(→ `—`).
- 유지(내용에 영향): Final/Draft/Internet-Draft/BCP 지위, 명칭에 포함된 판(Rev. 5, Level 3, :2025, 1.0 등), TS 33.501 V19.7.0,
  내용상 날짜(FIPS 140-2 Historical 전환, CA/B 인증서 수명 단축 일정, eIDAS 지갑 기한, RC4 폐기 일정, GitHub OIDC 주체 형식 변경, K8s v1.24/v1.27), 사고·논문 연도, CVE 번호.
- 이전 보류 항목(RFC 9852·10015 제목, RFC 9150·9525 지위, TS 33.210·33.310 판)은 메타데이터라 더 이상 검증 대상 아님.

- 5G 완성 문서(참고 샘플): `5g-security/security-risks/01-ue-privacy/01-01-SUPI_Exposure.md`,
  `.../01-05-False_Base_Station.md`, `.../02-auth-nas/02-01-5G-AKA_Attack_Surface.md`
- 5G 스텁 97개: 제목+개요 한 줄+참조코드만 있는 상태. `subject/subject-list.md`가 설계 원천.

## 3. 핵심 결정사항 (규칙·설계)

- **문서 타입(범용, rules-authoring §1·§3)**: `threat` / `concept` / `assessment` / `reference`.
  - 참조 블록은 **영역별 플러그형**: 5G=3GPP/ENISA/NIST/논문, AI=OWASP/ATLAS/NIST/ISO, Cloud=CCM/CIS/NIST/ATT&CK/ISO/ISMS-P·CSAP.
  - 5G 기존 "10항목 템플릿"은 threat의 5G 적용 예(하위호환 유지).
- **중복 금지 + 교차참조**: 도메인 특화는 각 영역, 공통 개념은 security-fundamentals에 원본.
- **작성 규칙 추가분 (rules-authoring §3.2·§3.3·§5)**:
  - 약어는 문서마다 첫 등장 시 풀네임 병기 (기존 README 일부는 소급 미적용).
  - 작업 날짜 기재 금지. 규격 연도·발행일·개정일은 허용.
  - 공개 문서에 내부 작성 메모(규칙 참조·콘텐츠 타입·작성 지침·"사용자 확인값" 등 확인 경위) 금지.
  - 개념 문서는 Why/How/Where 세 관점, 보안 관점은 실수→결과→대응 표.
  - 기준 버전 관리 규칙은 §3.3으로 이관.
- **다이어그램 (rules-diagrams)**:
  - Mermaid 가로(LR) + 짧은 두 줄 라벨(`<br>`) + `%%{init: fontSize 20px, nodeSpacing 25, rankSpacing 30}%%` 로 확정 (GitBook에서 가장 잘 보임).
  - **신규 SVG 보류**: GitBook에서 새로 추가한 SVG가 "Could not load image"로 안 뜨고(링크로는 열림),
    기존 SVG도 내용 변경이 반영되지 않음. 원인 미확인 → SVG는 모두 제거하고 Mermaid로 통일.
- **기준 프레임워크 버전(공식 확인값)**:
  - AI: OWASP LLM Top 10 **2026**, OWASP AISVS **1.01**(1.02 dev 구분)
  - Cloud: CSA CCM **4.1**(207통제/17영역), ISO/IEC **27017:2026**(2판), CSAP **2026 해설서**
  - Fundamentals: NIST SP 800-207(2020), 800-63-**4**(2025), 800-218(v1.1 Final/v1.2 Draft),
    FIPS 197(2023)/180-4/186-5(2023)/202, FIPS 203/204/205(2024-08-13), FIPS 206 개발 중, HQC 2025-03 선정
  - 5G: TS 33.501 **V19.7.0 (Release 19)로 전체 통일** (128-NEA2=AES-CTR §5.11.1.1, 128-NIA2=AES-CMAC §5.11.1.2, KDF 입력 Annex A,
    SBA 토큰 §13.4.1.0, SUCI Annex C.3.4.1/C.3.4.2, 키 계층 §6.2), TS 33.220 V19.1.0 (Release 19) Annex B(범용 KDF)
  - 원문 대조 대기: TS 33.501 V19.7.0의 §13.4.1.0 / Annex C.3.4.x / §5.11.1.x / Annex A (Rel-18 기준으로만 대조됨,
    Rel-20 V20.3.0과 혼용 금지), TS 33.220 V19.1.0 Annex B. 공개 문서에서는 조항 번호를 모두 제거했으므로(규칙 §6.1.1),
    조항 위치는 이 메모에만 남긴다.
  - 공개 문서에서 제거한 기타 조항 위치(검증 근거): SP 800-57 Pt1 Rev5 §5.2, §5.3~5.3.6 Table 1, §5.6.1.1 Table 2, §5.6.1.2 Table 3,
    §5.6.2, §5.6.3 Table 4, §7 Figure 3 / FIPS 186-5 §6.3.2, App. A.3.3 / RFC 6979 §3.2 / FIPS 204·205 Table 2 / FIPS 203 §8 Table 3 /
    RFC 10024 §4.1~4.3 / RFC 9954 §3.3 / RFC 9846 App. F.10 / TS 33.501 §6.2.1~6.2.3.3, §6.12, Annex C.2·C.3 / TS 23.003 §2.2, §28.3.
  - 문서 간 참조는 GitHub 헤딩 앵커로 연결함. GitBook 앵커 규칙이 다르면 링크가 페이지 상단으로만 이동할 수 있음 → GitBook 확인 필요.
  - TLS Overview(08) 외부 검증값: RFC 9846(2026-07)이 RFC 8446·5246 대체 / RFC 5246 Proposed Std, Obsoleted / RFC 8996·9325 BCP 195 /
    RFC 9852·10015(2026-07)가 RFC 9325 갱신 (공식 제목 미확인) / RFC 6066·6797 Proposed Std / TLS 1.3 기본 스위트 5개 = RFC 9846 App. B.4 Table 5,
    구현 요구는 §9.1 (AES-128-GCM MUST, AES-256-GCM·ChaCha20 SHOULD) / RFC 9150 인증·무결성 전용 스위트(지위 미확인) /
    NIST SP 800-52 Rev.2 Final(2019-08), 2026-11-19 개정 결정·후속판 미발행 /
    5G SBA TLS: TS 33.501 §13.1.0 (검증자는 V19.4.0으로 확인, 공개 문서는 기준판 V19.7.0 표기 → V19.7.0 대조 필요),
    TLS 프로파일 TS 33.210 §6.2(.2 TLS 1.3/.3 TLS 1.2), 인증서 프로파일 TS 33.310 §6.1.3c (두 규격 판 미확인).
  - PKI & Identity 01~06 설계 검토 반영 메모(외부 검토):
    - 04: 서명 검증 vs 유효성 검증, 체인 구축·신뢰 앵커, SAN·호스트 이름, 폐기 vs 만료, OCSP 신뢰성·지연. TLS 08은 절차, 04는 원리로 역할 분리.
      인증서 수명 단축 기간은 CA/Browser Forum Baseline Requirements 현행판 확인 후에만 기재.
    - 02: 강도 순이 아니라 공격 저항성 기준 비교(Password·SMS OTP·TOTP·Push·FIDO2·인증서). 패스워드 정책은 SP 800-63B-4(2025-07 Final) 기준.
    - 03: "FIDO2 = WebAuthn + CTAP"는 개념적 표현으로만. Passkey는 동기화·기기 간 이동성 포함, 동기화/기기 고정 구분 유지.
    - 05: OAuth=권한 위임, OIDC=인증, Access Token≠로그인 증거. RFC 9700(2025-01 BCP) 기준.
    - 06: HS256은 MAC(서명 아님), 서명형 JWT는 암호화가 아님(JWE와 구분), DPoP·mTLS 바인딩은 sender-constrained token으로 설명.
    - NIST SP 800-63-4/63A-4/63B-4/63C-4: 모두 2025-07 Final 확인.
  - 04 PKI 외부 검증값: RFC 2986 Informational / 8555 Proposed Std / 6962 Experimental·Obsoleted by 9162 / 9162 Experimental /
    RFC 9525 §1.3 (CN 대신 SAN, 지위 미확인) / CA/B BR v2.3.1 (2026-10-04), 유효기간 398→200(2026-03-15)→100(2027-03-15)→47(2029-03-15)일 /
    TS 33.310 V19.5.0 Rel-19 (2026-01) §6.1.1 인증서 공통 규칙 (최신판 여부 미확인) / Chrome 77 EV 표시 Page Info 이동 / Chrome CT 정책·Mozilla Root CA Program CT 요구.
  - 02·03 외부 검증 반영 완료. 검증값:
    SP 800-63B-4: 단일 15자 SHALL / MFA 8자 SHALL / 64자 SHOULD / ASCII·공백·Unicode SHOULD / 조합·주기 변경 SHALL NOT / 침해 시 변경·차단목록·관리자 허용·Rate limit SHALL /
    힌트·KBA SHALL NOT / 붙여넣기 SHOULD / code point 단위 길이, NFC 권고 / PSTN Restricted(위험 평가·수용, 비제한 대안 제공, 사용자 고지) /
    이메일 OOB 불가 / AAL2 피싱 저항 옵션 제공 SHALL·Syncable AAL2 / AAL3 두 요소+피싱 저항 공개키+Non-exportable / 피싱 저항 = Channel·Verifier Name Binding.
    RFC 4226·6238 Informational, TOTP 30초 기본값, RFC 4226 6~8자리 권고. FIPS 201-3 (2022-01, 201-2 대체).
    WebAuthn L3 Rec 2026-08-25: authData 고정 37B, AT는 등록 시만, BE 불변·BS 가변, BE=0/BS=1 불허, signCount 감소는 의심 신호일 뿐,
    COSE -7/-8/-257, EdDSA는 Ed25519·Ed448 포괄, Resident Key 구 명칭(API 필드 잔존), Conditional Mediation은 WebAuthn L3 기준,
    Hybrid는 CTAP 2.2 도입·BLE는 근접 증명(데이터는 터널 등 별도 채널), AAGUID 128비트·단독으로 진위 증명 불가, CTAP 2.3이 CTAP1/U2F 지원 권고.
  - 05 외부 검증 반영 완료. 검증값: RFC 6749/6750/7636 PS / RFC 9700 BCP 240 / RFC 8252 BCP 212 / RFC 10017 (Browser-Based Apps, 2026-08) BCP 212 /
    8628·8414·8707·8693·9126·9207·9396·7523 PS / OAuth 2.1 draft-17 (2026-10-30) / OIDC Core·Discovery 1.0 incorporating errata set 2 Final.
    RFC 9700 수준: redirect 정확 일치 MUST, PKCE public MUST·confidential RECOMMENDED·S256 SHOULD, 인가 응답 토큰 발급 SHOULD NOT, ROPC MUST NOT,
    AT 송신자 제한·대상 제한 SHOULD, public RT 송신자 제한/Rotation MUST, Mix-up MUST, 열린 리다이렉터 MUST NOT.
    TS 33.501 V19.7.0 §13.4.1.1.1(역할)·§13.4.1.1.2(Client Credentials, JWT, JWS 또는 MAC). RFC 8628 §5.4 Remote Phishing.
    OIDC: azp SHOULD(aud 복수), auth_time은 max_age 시 필수, alg=none 예외(인가 엔드포인트에서 ID Token 미반환 + 등록 시 요청).
  - 06 외부 검증 반영 완료. 검증값: RFC 7515~7519 PS / RFC 8725 BCP 225 / 8725bis-10 (2026-08-21) IESG 승인·RFC Editor 대기 /
    RFC 9068·7009·7662·9449·8705·8037·8471~8473 PS / RFC 9864 PS 2025-10(EdDSA Deprecated, Ed25519·Ed448, 9053도 갱신, JOSE 구현 Optional) / RFC 9701 PS 2025-01.
    RFC 8725 수준표(§3.1~3.12, kid 주입은 소문자 should, jku SSRF SHOULD, typ RECOMMENDED, 상호 배타 MUST). RSA1_5(암호화)≠RS256(서명).
    RFC 9068: typ at+jwt SHOULD(application/at+jwt 허용), 기타 거부 MUST, 서명 필수·RS256 MUST·비대칭 RECOMMENDED.
    DPoP: Authorization: DPoP + DPoP 헤더, htu는 query·fragment 제외, ath=b64url(SHA-256(ASCII AT)). x5t#S256=b64url(SHA-256(DER)) 패딩 제거.
    Token Binding: Chrome 정식 출시 전 제거, Firefox·Safari 미지원, 구 Edge 지원 이력.
    TS 33.501 V19.7.0 §13.4.1.1.2: JWS 서명 또는 MAC, Claim(iss NRF ID, sub Consumer ID, aud Producer Type/ID, scope, exp, iat 선택, additional scope), sub↔TLS 인증서 SAN 대조, 토큰 폐기 미지원.
    03 COSE: RFC 9864의 COSE Ed25519·Ed448 번호(-19/-53?)는 공개 문서에 미기재, 확인 예정.
  - 07 외부 검증 반영 완료. 검증값: SAML 2.0 승인 2005-03-01·발행 2005-03-15, Errata 05 승인 2012-05-01, Errata Composite는 통합 참고본(신규 표준 아님) /
    XML Signature 1.1·XML Encryption 1.1 Rec 2013-04-11 / SP 800-63C-4 2025-07-31 Final.
    SAML Profiles §4.1.4.5: POST 바인딩 Assertion 서명 필수·Assertion ID 재사용 방지 / §4.1.5: IdP 시작은 InResponseTo 없음 / Core §5.3 Signature Inheritance.
    NameID 주석: Duo 2017-12 발견, 2018-02-27 CERT/CC 공개, CVE-2017-11427~11430, CVE-2018-0489, CVE-2018-5387 / 2026 authentik GHSA-9wj8-xv4r-qwrp, GHSA-35v6-hv2g-6992.
    XSW: USENIX Security 2012 (14개 중 11개). Golden SAML: CyberArk 2017-11, SolarWinds 2020 (Microsoft 2020-12-28 보고, CISA).
    FAL(800-63C-4 Table 1): FAL1 서명 필수·주입 방지 SHOULD / FAL2 주입 방지·RP 시작 필수·단일 RP / FAL3 HoK 또는 Bound Authenticator. 구판 63C-3의 FAL2=암호화는 폐기된 설명.
  - 08 외부 검증 반영 완료. 검증값: RFC 4120 PS(4537·5021·5896·6111~6113·6649·6806·7751·8062·8129·8429·8553 갱신) / RFC 4510~4519 / RFC 7642 Info, 7643·7644 PS /
    RFC 3961·3962 / RFC 4757 Historic / RFC 8429 BCP 218. 키 대응(TGS-REP enc-part=TGT 세션 키 또는 서브세션 키). PAC는 MS-KILE/MS-PAC 확장, 서비스 티켓 예외 가능.
    시계 오차: RFC 4120 예시 5분, Windows SkewTime 기본 5분. krbtgt 2회 재설정·기본 10시간 간격(MS 포리스트 복구 가이드).
    NTLM: 2024-12 NTLMv1 제거(Win11 24H2·WS2025), NTLMv2 Deprecated / 2026-01-29 로드맵: 다음 주요 WS에서 네트워크 NTLM 기본 비활성화(재활성화 가능).
    RC4: 2022-11-08 AES 기본, 2026-01 감사, 2026-04 AES 전환+롤백, 2026-07 Enforcement. Tier 모델 유지, EAM으로 확장(Tier0=Control Plane 등).
    Protected Users: NTLM 불가, DES·RC4 불가, 위임 불가, 캐시 제한, TGT 4시간. Windows LAPS(Legacy LAPS Deprecated, Win11 23H2 이후), DSRM. 클라우드 관리자 Cloud-native 권고.
    Certified Pre-Owned (SpecterOps 2021-06-17) ESC1. ATT&CK v20.0(2026-10-13), v20.1(2026-11-05), 기법 ID 7종 확인. SCIM 인증 비강제(RFC 7644).
  - 09 외부 검증 반영 완료. 검증값: SPIFFE Graduated 2022-08-23·SPIRE 2022-08-22(CNCF 공지 2022-09-20), 핵심 사양 Stable·Filesystem Delivery Incubating /
    X.509-SVID URI SAN 정확히 1개 MUST, cA=false·keyCertSign/cRLSign 금지 검증 MUST / JWT-SVID sub·aud·exp MUST, aud 단일 권고 / Workload API는 gRPC, SPIRE는 UDS /
    Federation 번들-Trust Domain 연결 유지, 병합 금지. K8s: TokenRequest·Projected, UID 결합, LegacyServiceAccountTokenNoAutoGeneration v1.24 Beta→v1.27 GA,
    Issuer Discovery·JWKS, TokenReview로 객체 상태 확인. IMDSv2 PUT 토큰 1초~6시간, XFF PUT 거부, Hop Limit 1, 완전 방어 아님. Capital One 2019(IMDSv1 시기).
    WIF: AWS AssumeRoleWithWebIdentity / GCP STS(RFC 8693 모델) / Entra Federated Credential. GitHub 공유 발급자, immutable sub 2026-07-15. OWASP API Key=클라이언트 인증.
    TS 33.501 V19.7.0 §13.4.1.1.2 직접 통신 sub↔TLS SAN NF Instance ID 대조.
  - 10 Session & Token Lifecycle 작성·외부 검증 반영 완료.
    800-63B-4 AAL 재인증: AAL1 30일 SHOULD/유휴 MAY, AAL2 24h·1h SHOULD, AAL3 12h SHALL·15분 SHOULD. AAL2 유휴 초과 시 세션 비밀+비밀번호 또는 생체 MAY. AAL3 동일 수준 재인증.
    RFC 6265 PS 2011-04. 6265bis-22 RFC Editor Blocked: Final Approval Pending. __Host- 4.1.3.2. SameSite 미지정=Lax 동등.
    OIDC Logout 3종 Final 2022-09-12, Back-Channel Errata Set 1 2023-12-15. id_token_hint RECOMMENDED, post_logout_redirect_uri OPTIONAL·등록·정확일치 MUST, 힌트 없으면 MUST NOT. Logout Token iss/aud/iat/exp/jti/events REQUIRED, sub|sid MUST, nonce MUST NOT, 서명 MUST, jti 중복검사 OPTIONAL.
    SSF/CAEP/RISC 1.0 Final 2025-08-29(공지 2025-09-02). DBSC FPWD 2025-08-21, ED 2026-11-09, Chrome 145 Win / 147 macOS. OWASP 64비트 엔트로피, 직접 설계 128비트. TS 33.501 §13.4.1.1.2 token revocation not supported.
  - 11 Identity Attacks 작성·외부 검증 반영 완료.
    ATT&CK v20.1(2026-11-05) 기법 ID 전부 유효. AiTM=T1566→T1557→T1539→T1550.004, Device Code=T1566.002(기법 설명에 device code phishing 명시)→T1528→T1078.004, 동의 피싱=T1566.002+T1528(독립 기법 없음), SIM Card Swap=Mobile T1451, 헬프데스크=T1656/T1566.004 검토(이름 미확정), Replay 독립 기법 없음.
    800-63B-4 §3.2.2 속도 제한 SHALL, 인증자별 연속 실패 100회 상한 SHALL+비활성화, 낮은 한도 MAY, 공동 사용 인증자 비활성화 SHALL·rebind, 봇 탐지 챌린지·점진 지연·위험 기반 MAY. §3.1.3.3 PSTN 위험 지표(device swap, SIM change, porting) SHOULD, 대체 인증자 SHALL.
    OWASP Top 10:2025 Final(2025-11-06 공개 일정), A07:2025 Authentication Failures. API2:2023. Auth Cheat Sheet 잠금 DoS 경고. CISA Number Matching 2022-10 차선책.
    Kerberoasting: AES만으로 불충분, dMSA(WS2025). Golden SAML: IdP 로그 '전혀 없음' 단정 삭제. RFC 8628 PS 2019-08. Uber 2022(공식+CISA), MGM 2023(공시는 침해만, 경로는 보도).
  - 12 Digital Credentials 작성·외부 검증 반영 완료. PKI & Identity 01~12 전 문서 작성·검증 완료.
    W3C: VC-JOSE-COSE Rec 2026-10-13, Bitstring Status List/VC DI 1.0/ECDSA/EdDSA Rec 2025-05-15, BBS CRD 2026-09-10, VCDM 2.1 WD, DID 1.1 CR Snapshot 2026-03-05 이후 미발행(완료 예상 2027 Q1), DC API WD(2026-11-25).
    IETF: RFC 9901 PS 2025-11. sd-jwt-vc-27(2026-11-16) IESG AD Followup, typ dc+sd-jwt, vct. status-list-21(2026-06-21) RFC Editor Second Edit.
    RFC 9901: _sd_alg 최상위·기본 sha-256 MUST 지원, Salt 독립 MUST·128비트 RECOMMENDED(§9.3), 중복 digest MUST NOT/거부 MUST, 미연결 Disclosure 거부 MUST, KB 요구 시 부재 거부 MUST, KB-JWT typ kb+jwt·alg≠none·iat/aud/nonce/sd_hash REQUIRED, §10.1 unlinkability·Batch·시각 반올림, Issuer/Verifier 공모 불가.
    OpenID4VCI Final 2025-09-16(App. D Key Attestation, App. E Wallet Attestation), OpenID4VP Final 2025-07-10(문서 07-09).
    ISO 18013-5:2021 90.92 개정 대상·DIS 진행, TS 18013-7:2025 Ed.2(2025-05-29), 2024 Ed.1 철회. mdoc random ≥16B, DeviceSignature COSE_Sign1/DeviceMac COSE_Mac0.
    eIDAS 2024/1183 서명 2024-04-11, OJ 2024-04-30, 발효 2024-05-20(Art.2). Art.5a(1) 시행규칙 발효(2024-12-24)+24개월=2026-12-24. WUA=2024/2979 Art.6, WIA=2026/1731. RP 등록 Art.5b, ARF Access/Registration Certificate.
    DC API: Chrome 141 제시/155 발급, Edge 제시, Safari 26 제시(18013-7 Annex C mdoc), Firefox 개발 중.
  - 작업 방식: 사용자가 PKI 01~06을 다 쓴 뒤 마지막에 한 번에 커밋 예정. 문서마다 커밋 여부를 묻지 말 것(커밋은 여전히 사용자 지시 시에만).
  - **[보류 작업] GitBook 같은 페이지 앵커 일괄 수정** (사용자 지시: 나중에 한 번에 처리)
    - 확인됨: 같은 페이지 링크는 GitBook 오른쪽 목차 앵커 형식만 동작. `asymmetric-encryption.md` 53행 `[3.4 …](#id-3.4)`로 시험 → 이동 성공 (커밋 ad9b9fb).
    - 동작 안 함: `#34-양자-컴퓨터의-영향`, `asymmetric-encryption.md#34-…` (GitHub 슬러그 형식, 같은 페이지일 때).
    - 다른 페이지 링크(`key-exchange.md#34-…`)는 GitBook에서 이동함. 단, 해당 절까지 내려가는지는 미확인.
    - 남은 일: 같은 페이지 링크 23개(asymmetric 4, digital-signature 5, key-exchange 5, key-management 9)를 `#id-…`로 변경.
      헤딩별 실제 값은 GitBook 목차에서 복사해 확인할 것(한글은 빠지는 것으로 보이나 영문 섞인 헤딩 형식 미확인). 추측 금지.
    - `#id-…`는 GitHub에서 동작하지 않음 → GitBook 우선 여부 사용자 결정 필요. 결정 후 rules-authoring §5 앵커 규칙 수정.
    - Mermaid 선 색(#8a8a8a) 시험 적용은 asymmetric-encryption 그림 4개만. 라이트/다크 확인 후 전체·rules-diagrams 반영.
  - PKI 표준 상태(외부 검증값): CTAP 2.3 PS(2026-02-26)·2.3.1 WD, SPIFFE 사양군(단일 버전 없음), DID 1.0 Rec / 1.1 CR Snapshot,
    VC DM 2.0 Rec(2025-05-15), RFC 8725 유효 + rfc8725bis-10 I-D.
  - (해결) VC JOSE/COSE Rec 2026-10-13 확정, SD-JWT=RFC 9901, SD-JWT VC=draft-27 (12번 검증).
  - "확인 예정": OWASP ML Top 10, MITRE ATLAS, ATT&CK Cloud, ISO 27018, ISMS-P 고시.

## 4. 환경·작업 규칙 (중요)

- **커밋/푸시는 매번 명시 승인 후에만** (rules-git). 이전 승인 재사용 금지.
- 커밋 신원 **`secututor <secututor@users.noreply.github.com>`** 고정 (`.githooks`가 강제).
  - GitHub 계정 선택 프롬프트에서는 secututor 계정(숫자 ID + secututor 표시)만 선택. 다른 계정은 고르지 말 것.
- **push 403**: 자격증명 관리자에 다른 계정이 저장돼 `git push`가 거부될 수 있음 → 아래로 우회:
  `git push https://secututor@github.com/secututor/security-knowledge-base.git main`
  (영구 해결은 사용자가 `git config credential.username secututor` 실행 — 에이전트는 git config 변경 안 함)
- **버전·표준 발표일은 추측 금지**. 에이전트는 웹 접근 불가 → 사용자가 확인한 값만 기재.
- 파일명 공백 금지(언더스코어). PII 노출 금지(rules-privacy).

## 5. GitBook 쪽 사용자 확인 사항 (에이전트가 못 하는 것)

- 공개 주소 slug/도메인, Private→Public 전환.
- SVG 문제 원인 조사 시: GitHub 렌더링 비교, Git Sync 로그 확인.
  GitBook 웹 업로드로 시험할 경우 GitBook 자동 커밋 author에 실명·이메일이 남지 않도록 설정 먼저 확인.
- GitBook 자동 커밋 `81793ac`의 author에 PII 남아 있음 → 이력 정리는 파괴적 작업이라 별도 승인 필요(보류).

## 6. 다음 할 일 후보

1. **Cryptography 05 `digital-signature.md`** 작성 (바로 가능).
2. 06~09 작성 (위 확인 필요 항목을 사용자에게 받은 뒤).
3. 기존 README 약어 규칙 소급 적용.
4. 각 영역 references 세부 정의 문서.
5. 포트폴리오 사이트(`secututor.github.io`) → 4개 영역 GitBook 링크.
6. 다국어는 번역 착수 시 GitBook Site Variants 1순위(`ai/i18n-strategy.md`).
