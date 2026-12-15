# Security Operations in Practice

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청, MITRE=미국 비영리 연구기관(ATT&CK 운영), OWASP=Open Worldwide Application Security Project, 3GPP=3세대 이동통신 표준화 기구, GSMA=세계이동통신사업자협회

## 1. 개요 (What)

이 문서는 앞의 여덟 문서에서 다룬 보안 운영 활동을 **Web·Cloud·5G·AI 환경에 실제로 적용하는 방법**과, 보안 운영이 잘 되고 있는지 **재고 점검하는 방법**을 정리한다. 새로운 개념보다 앞 문서들을 잇는 지도 역할을 한다.

| 활동 | 문서 |
|------|------|
| 구성·역할·지표 개념 | [Security Operations Fundamentals](security-operations-fundamentals.md) |
| 무엇을 기록할지 | [Security Logging](security-logging.md) |
| 모으고 처리하기 | [SIEM & Security Data Pipeline](siem-data-pipeline.md) |
| 찾기 | [Threat Detection](threat-detection.md) |
| 대응하기 | [Incident Response](incident-response.md) |
| 무엇을 찾을지 알기 | [Threat Intelligence](threat-intelligence.md) |
| 틈 줄이기 | [Vulnerability & Patch Management](vulnerability-patch-management.md) |
| 먼저 찾고 검증하기 | [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md) |

이 문서는 네 가지를 다룬다.
- 영역별 운영 적용 ([3.1 Web·API 운영](#31-webapi-운영)부터 [3.4 AI 시스템 운영](#34-ai-시스템-운영)까지)
- 운영 지표의 정의와 해석 ([3.5 운영 지표의 정의](#35-운영-지표의-정의))
- 운영 자동화의 범위와 안전장치 ([3.6 운영 자동화](#36-운영-자동화))
- 성숙도와 점검 방법 ([3.7 운영 성숙도와 점검](#37-운영-성숙도와-점검))

클라우드 고유의 로그 원천·탐지·대응의 상세는 [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md), 5G·AI 고유 위협의 상세는 각 영역 문서에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 공통 뼈대, 다른 무게

기록 → 수집 → 탐지 → 대응 → 개선의 흐름은 영역과 관계없이 같다. 달라지는 것은 **어떤 로그가 핵심인지, 무엇이 주요 공격 경로인지, 어떤 대응 수단을 쓸 수 있는지, 어떤 제약이 있는지**다.

| 구분 | Web·API | Cloud | 5G | AI |
|------|---------|-------|----|----|
| 핵심 로그 | 인증·인가(Authorization) 결과, 웹·API 게이트웨이 요청 로그, WAF(Web Application Firewall), 애플리케이션 감사 로그(Audit Log) | 관리 평면(Management Plane) 감사 로그, 신원(Identity)·역할 변경과 사용, 데이터 접근, 네트워크 흐름, 워크로드 | 망 기능(NF:Network Function)·시그널링, 사업자 간 연결(Interconnect) 지점, 관리 인터페이스, 가상화 인프라(Virtualization Infrastructure) | 프롬프트·응답의 보안 메타데이터, 검색 문서 식별 정보, 도구 호출(Tool Calling)·권한, 모델·설정 버전, 안전장치 판정 |
| 주요 공격 경로 | Password Spraying·Credential Stuffing, 계정·세션 탈취(Session Hijacking), API 권한 오남용, 업무 논리 악용(Business Logic Abuse) | 탈취한 자격 증명·역할 세션, 권한 상승(Privilege Escalation), 잘못된 설정(공개 저장소), 로그 설정 변경 | 인증·등록 절차 악용, 시그널링 폭주(Signaling Storm), 사업자 간 연결 악용, 관리망 침투, 가상화 인프라 공격 | 프롬프트 인젝션(Prompt Injection), 민감 정보 유출(Sensitive Information Disclosure), RAG(Retrieval-Augmented Generation) 검색 데이터 오염(학습 데이터(Training Data) 오염과 구분), 과도한 도구 권한(Excessive Agency)·도구 남용(Tool Misuse) |
| 대표 대응 수단 | 세션·토큰 폐기, 강제 재인증(Forced Re-authentication), 요청 차단, 고위험 기능의 임시 제한·중단 | 키 폐기, 역할 세션 무효화, 정책 복구, 자원 격리, 증거 보존(Evidence Preservation) | 사업자 간 연결 필터링·속도 제한(Rate Limiting), 서비스 영향·이중화(Redundancy) 검토 후 망 기능 격리, 단계적 복구 | 도구 권한 회수, 승인 절차 강화, 모델·설정 되돌리기, 검색 데이터 격리 |
| 제약 | 잦은 배포, 고객 영향, 서비스 간 요청 연결 | 공동 책임(Shared Responsibility) 경계, 서비스별 로그 범위·기본 설정 차이 | 가용성(Availability)·서비스 연속성 요구가 매우 높아 보안 조치의 서비스·안전 영향을 따져야 함, 사업자 간 로그 공유 제약, 다중 공급자·가상화 계층 | 출력의 비결정성(Non-determinism), 외부 모델 사업자 내부의 가시성 부족, 로그 속 민감 정보 |

- 위 표는 경향이다. 영역은 서로 겹치며, 실제 배포 구조에 따라 함께 볼 로그가 정해진다.
  - 5G 코어는 물리 장비 기반과 가상화·Cloud-native 기반이 공존한다. 가상화·Cloud-native로 배포된 망 기능에는 클라우드·컨테이너·가상화 인프라의 운영 원칙도 적용되므로, 5G 시그널링·망 기능 로그와 함께 관리 평면, 컨테이너 런타임, 오케스트레이션, 호스트 로그를 함께 분석한다.
  - 상용 AI 서비스는 Web API와 클라우드 위에서 운영되는 경우가 많아, AI 고유 로그와 함께 API 인증·인가 로그와 클라우드 로그를 통합해 본다. 온프레미스·엣지·단말 내장·폐쇄망 AI는 그 배포 구조에 맞는 관측 체계가 따로 필요하다.
- 로그는 수집 대상만이 아니라 **누가 만들고, 누가 모으고, 어디서 상관분석하는가**까지 정해야 쓸모가 있다.

### 2.2 무엇을 재야 하는가

운영 지표는 **보는가(가시성), 찾는가(탐지), 막고 되살리는가(대응), 나아지는가(개선)** 에 답해야 한다. 개념은 [Security Operations Fundamentals 3.6 운영 지표의 개념](security-operations-fundamentals.md#36-운영-지표의-개념)에 있고, 이 문서는 지표를 **정의하고 측정하는 방법**을 다룬다.

## 3. 상세 (Details)

### 3.1 Web·API 운영

| 활동 | 적용 |
|------|------|
| 로깅 | 인증 성공·실패, 인가 거부, 관리 기능 사용을 구조화 로그로. 요청 ID로 서비스 간 연결. 토큰·비밀번호는 기록 금지 → [Security Logging 3.1 무엇을 기록하는가](security-logging.md#31-무엇을-기록하는가) |
| 탐지 | 인증 공격(무차별 대입(Brute Force), Password Spraying, Credential Stuffing), 이상 위치·단말 로그인, 같은 세션의 짧은 시간 내 대량 조회, API 호출 패턴 이상 |
| 대응 | 계정 잠금, 서버 측 세션·갱신 토큰 폐기, 강제 재인증, 필요 시 API 키·서비스 계정(Service Account) 자격 증명 교체, 출발지 차단, 취약 기능 임시 중단 → [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md) |
| 취약점 | 외부 노출 서비스·프레임워크 우선 패치, 가상 패치로 시간 확보 |
| 헌팅·검증 | 계정 탈취(Account Takeover) 시나리오 재현, 정상 계정의 이례적 API 사용 헌팅 |

- 인증 공격은 셋을 구분한다. **무차별 대입(Brute Force)** 은 한 계정에 많은 비밀번호를, **Password Spraying**은 많은 계정에 소수의 흔한 비밀번호를, **Credential Stuffing**은 다른 서비스에서 유출된 실제 계정·비밀번호 조합을 시도한다. 탐지 조건이 각각 다르다 → [Identity Attacks](../pki-identity/identity-attacks.md).
- 비밀번호 변경만으로 모든 세션이 끊긴다고 가정하지 않는다. 자체 검증형 접근 토큰(JWT:JSON Web Token, JSON=JavaScript Object Notation 등)은 설계에 따라 만료 전까지 유효할 수 있으므로, 짧은 수명과 폐기 방식(폐기 목록, 토큰 버전 확인)을 미리 설계한다.

### 3.2 Cloud 운영

| 활동 | 적용 |
|------|------|
| 로깅 | 조직 안의 모든 계정·구독·프로젝트와 사용 중인 지역에서 관리 평면 감사 로그를 켜고, 운영 계정과 분리된 중앙 저장소로 모아 수정·삭제 권한을 최소화하고 무결성(Integrity)을 확인. 서비스별 데이터 접근 로그, 네트워크·워크로드 로그는 기본으로 꺼져 있는 경우가 있어 위험과 요구에 따라 추가로 켬 |
| 탐지 | 감사 로그 비활성화·설정 변경, 권한·신뢰 정책 변경, 비정상 계정·시간·사용 패턴의 새 접근 키, 처음 보는 지역·서비스 사용(그 자체로 악성은 아님, 출장·운영·프록시 고려), 저장소 공개 전환 |
| 대응 | 노출된 키 폐기·교체, 역할 세션 무효화(사업자별 방식 확인), 자원 격리, 증거용 스냅숏 보존(원본 변경 최소화, 생성 시각·소유자·무결성·접근 권한 기록), 사업자 지원 요청 |
| 취약점·노출 | 설정 점검(CSPM:Cloud Security Posture Management), 이미지 재빌드, 사용자 책임 범위 구분 |
| 헌팅·검증 | 관리 평면 활동에서 비정상 역할 사용·지속성 흔적 헌팅, 클라우드 기법 재현 |

- 클라우드에서는 고객 책임 영역과 사업자 책임 영역의 경계에 따라 **로그 가시성과 대응 권한이 달라진다.** 고객은 자기가 관리하는 계정·자원·워크로드의 로그는 폭넓게 모을 수 있지만, 사업자가 관리하는 물리 인프라·내부 운영 영역의 상세 로그와 포렌식에는 직접 접근할 수 없는 경우가 있다. 계약상 보안 책임, 사고 통지, 증거 제공, 공동 대응 절차를 미리 확인한다 → [Cloud Security](../../cloud-security/README.md).

### 3.3 5G 망 운영

| 활동 | 적용 |
|------|------|
| 로깅 | 망 기능 간 시그널링(SBI:Service Based Interface 등 제어 평면(Control Plane) 활동), 사업자 간 연결 지점(SEPP:Security Edge Protection Proxy의 상호 인증(Mutual Authentication)·메시지 검증 결과), 관리 인터페이스 접근·구성 변경, 가상화 인프라 로그. 모든 메시지 본문을 저장하라는 뜻은 아니며, 가입자 식별 정보·통신 내용이 섞이므로 개인정보·통신비밀 보호, 보존 기간(Retention Period), 가명 처리(Pseudonymization), 접근 통제(Access Control)를 함께 정함 |
| 탐지 | 비정상 등록·인증 요청 폭주(가입자·장비·망 기능별 빈도와 실패율), 사업자 간 연결로 들어오는 비정상 메시지(검증 실패, 비정상 구조, 과도한 요청), 관리망의 이례적 접근 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| 대응 | 사업자 간 연결 필터링(SEPP 정책, 메시지 검증, 요청 속도 제한), 망 기능 격리(이중화와 제어·사용자 평면(User Plane) 관계를 먼저 검토), 영향 분석 → 제한·격리 → 복구 → 정상화 확인의 단계적 조치, 규제 보고와 사업자 간 협력 |
| 취약점 | 제조사 패치 일정 관리, 짧은 정비 시간, 시험망에서의 사전 검증 |
| 헌팅·검증 | 시그널링 이상 헌팅, 시험망에서의 공격 재현 |

- 망 기능의 보안 요구와 제품 보안 시험은 *3GPP TS 33.501 V19.7.0 (Release 19)*, 일반 보안 보증 요구를 정한 *3GPP TS 33.117*, 제품 유형별 SCAS(Security Assurance Specification)와 이어진다. GSMA NESAS(Network Equipment Security Assurance Scheme)는 이 요구를 써서 장비 공급자의 개발·수명주기 절차와 네트워크 장비 제품을 평가하는 보증 체계다 → [Secure Development in Practice](../secure-development/secure-development-in-practice.md).
- **NESAS는 사업자의 운영 보안을 다루지 않는다.** 사업자 망의 실제 배치·구성, 트래픽 모니터링과 운영 보안, 위협 분석, 사업자의 침투 시험(Penetration Testing), 클라우드·가상화 보안, 사업자 조직의 보안 관리는 범위 밖이다. NESAS 평가를 받은 장비를 써도 이 문서의 운영 통제는 따로 필요하다.
- 가용성·서비스 연속성 요구가 매우 높아 **격리·차단의 영향 판단**이 다른 영역보다 무겁다. 기밀성(Confidentiality)·무결성이 덜 중요하다는 뜻은 아니다. 대응 절차서에 단계적 조치와 승인자를 미리 적는다.

### 3.4 AI 시스템 운영

| 활동 | 적용 |
|------|------|
| 로깅 | 프롬프트·응답(원문 보관 여부는 정책으로 정하고 최소 수집·마스킹), 검색한 문서의 ID·버전·출처·검색 점수·접근 권한, 도구 호출(도구·인자·실행 주체·권한·결과·외부 전송 여부), 모델 식별자·배포 버전·시스템 프롬프트·템플릿 버전·파라미터, 안전장치 판정(차단·허용·사람 검토)과 사유 |
| 탐지 | 프롬프트 인젝션 시도, 권한 밖 도구 호출, 비정상 대량 조회·유출 시도, 이용 패턴 이상 |
| 대응 | 도구 권한 회수, 문제 버전 되돌리기, 오염 의심 데이터 격리, 영향받은 응답의 범위 파악 |
| 취약점 | 모델 서빙·추론(Inference) 프레임워크·라이브러리 갱신, 모델 파일 형식의 안전성 |
| 헌팅·검증 | AI 레드팀(Red Teaming), AI 대상 기법 재현 → [AI Security](../../ai-security/README.md) |

- 생성형 AI(Generative AI)는 같은 프롬프트에도 출력이 달라질 수 있다. 두 원인을 나눠 본다. **비결정성**은 같은 입력과 비슷한 실행 조건에서도 출력이 달라지는 모델의 특성이고, **재현성(Reproducibility) 부족**은 모델 버전·프롬프트·검색 문서·외부 도구·파라미터·실행 시점의 상태가 남지 않아 당시 결과를 되살릴 수 없는 운영의 문제다. 뒤의 것은 기록으로 줄일 수 있으므로, 실행 당시의 모델·설정 버전, 검색 문서 식별 정보, 도구 호출, 실행 시각을 함께 남긴다.
- 프롬프트와 응답에는 개인정보와 기밀이 섞이기 쉽다. 보안상 중요한 메타데이터와 도구 사용 패턴은 남기되 비밀 정보와 불필요한 민감 내용은 남기지 않고, 보존·접근 통제를 일반 애플리케이션 로그보다 엄격히 둔다 → [Security Logging 3.8 로그와 개인정보](security-logging.md#38-로그와-개인정보).

### 3.5 운영 지표의 정의

지표는 **정의서**가 먼저다. 같은 이름이라도 정의가 다르면 비교할 수 없다.

| 지표 | 시작 | 종료 | 주의 |
|------|------|------|------|
| MTTD(Mean Time to Detect) | 실제 침해 활동 시작(사후 조사로 확인) | 탐지(자동·수동, 경보·제보) | 시작 시점이 확인되지 않은 사건은 표시하거나 제외. "로그로 확인되는 최초 악성 활동부터"를 재는 변형은 이름을 따로 붙임 |
| 분류 소요 시간 | 경보 생성 | 판정(정탐·오탐(False Positive)) | 규칙별로 보면 맥락 부족 규칙을 찾을 수 있음 |
| MTTR(Mean Time to Respond) | 사고의 공식 탐지·선언 | 최초 유효 대응 조치(예: 확산을 실제로 제한한 격리) | 경보 생성·분석가 확인·사고 선언·대응 시작·확산 제한은 서로 다른 시점이므로 어느 것인지 정의 |
| MTTR(Mean Time to Recover) | 실제 사고 시작 | 서비스·업무의 정상 운영 복귀 | 업무 담당자 확인 기준. 서비스 복구와 사고 해결(근본 원인(Root Cause) 제거, 잔존 위협 제거, 후속 조치 완료)은 다름 |
| 조치 소요 시간(취약점) | 식별 또는 공개 | 검증된 조치 | 등급별로 따로 |

- MTTR의 R은 Respond·Recover·Resolve·Repair·Restore 등으로 쓰인다. 지표 정의서에 **확장형, 측정 대상, 시작·종료 시점, 업무시간 기준 여부**를 적는다.
- **평균만 보지 않는다.** 중앙값, 90번째 백분위수(Percentile) 같은 분포, 심각도별 값을 함께 본다. 소수의 오래 걸린 중대 사고가 평균에 묻힌다.
- **표본 수(Sample Size)를 함께 적는다.** 사고가 적은 조직에서 분기 평균은 한두 건에 크게 흔들린다. 측정할 수 없었던 사건 수와 제외한 사건 수·제외 사유도 함께 적는다.
- 미국 연방 기관 보고용 지표(CISA의 FISMA(Federal Information Security Modernization Act) 지표)는 MTTD를 사고를 발견·탐지하는 데 걸린 평균 시간으로, MTTR(Recover)을 사고 시작부터 정상 운영으로 완전히 복구되기까지의 평균 시간으로 정의한 예가 있다. 위 표는 이와 같은 방향으로 정했다.
- **지표가 목표가 되면 왜곡된다.** 분류 시간을 줄이라고 하면 분석 없이 닫는 경보가 늘고, 사고 수를 줄이라고 하면 사고 선언을 미룬다. 속도 지표는 품질 지표(정탐률, 재발, 사후 검토 과제 완료율)와 함께 본다.
- 가시성(로그 수집 커버리지), 탐지 범위(검증된 기법 비율), 개선(과제 완료율)은 속도보다 먼저 볼 지표다. 보지 못하는 것은 빨리 찾을 수도 없다.

### 3.6 운영 자동화

| 자동화하기 좋은 일 | 안전장치를 두고 자동화할 일 | 사람이 판단할 일 |
|------------------|---------------------------|----------------|
| 경보에 자산·사용자·위협 정보 붙이기 | 확인된 악성 지표 차단 | 사고 선언 |
| 사례 생성·배정, 알림 | 단일 단말 격리(사전 승인된 일반 사용자 단말, 핵심 자산 제외), 단일 계정 세션 폐기(중요 서비스 계정은 별도 승인) | 업무를 멈추는 대규모 격리 |
| 수집 중단·파싱 실패 감시 | 악성 메일 일괄 격리 | 외부 보고·대외 소통 |
| 탐지 규칙(Detection Rule) 시험(회귀 시험) | 패치 배포(사전 검증된 일반 IT 자산의 단계적 배포) | 위험 수용(Risk Acceptance), 예외 승인 |
| 지표 수집·보고 | 사용자에게 본인 활동 확인 요청 | 증거 보존 범위·우선순위·법적 처리 여부의 판단 |

- 자동화 여부의 기준은 작업 단위의 크기가 아니라 **오탐 가능성, 업무 영향, 되돌릴 수 있는가, 사전 승인 범위**다.
- **단일 단말 격리**는 사전 승인된 일반 사용자 단말에 한해 자동화한다. 5G 핵심 망 기능, OT(Operational Technology) 제어 시스템, 의료·안전 시스템 같은 중요 자산은 자동 격리 대상에서 빼거나 승인 절차를 둔다. 실행 전 자산 중요도·업무 영향을 자동 확인하고, 되돌릴 수 있는 방식으로 하며, 격리·해제 이력을 남긴다. 영향이 불분명하면 담당자 승인으로 넘긴다.
- **패치 배포**의 자동화 범위는 환경마다 다르다.

| 환경 | 자동화 범위 | 필요한 조건 |
|------|------|------|
| 일반 사무용 PC | 비교적 넓음 | 사전 검증, 배포 그룹, 실패 시 되돌리기 |
| 일반 웹·애플리케이션 서버 | 단계적 자동 배포 | 스테이징 검증, 상태 확인, 자동 되돌리기 |
| 클라우드 워크로드 | 정책 기반 자동 배포 | 이미지 검증, 카나리 배포, 장애 감지 |
| 5G 코어 | 제한적 | 공급자 검증, 망 영향 분석, 정비 시간, 운영 승인 |
| OT·산업 제어 시스템 | 매우 제한적 | 오프라인 시험, 생산·안전 영향 평가, 운영자 승인, 대체 통제 |

  OT 환경에서는 패치가 제어 기능을 손상시키거나 생산·안전 위험을 키울 수 있어 공급자 검증이나 오프라인 시험이 먼저다(*NIST SP 800-82 Rev. 3*).
- **증거 보존**은 실행과 판단을 나눈다. 미리 정한 로그·증거의 보존, 무결성 확인, 보존 정책 적용은 자동화할 수 있지만, 무엇을 증거로 남길지, 추가 수집이 필요한지, 개인정보·법적 제한을 어떻게 적용할지는 사람이 정한다.
- 탐지 규칙의 회귀 시험은 운영 시스템에서 공격을 무조건 실행한다는 뜻이 아니라 시험 데이터·모의 실행·승인된 시험 환경을 쓴다는 뜻이다.
- 안전장치: 실행 범위와 한도(한 번에 몇 대·몇 계정까지), 승인된 대상에만 적용, 핵심 자산 제외 목록, 실행 전 영향 확인, 중단 조건, 승인 단계, 실행 기록, 되돌리기, 실패하면 안전한 상태로 멈춤 → [SIEM & Security Data Pipeline 3.8 SOAR](siem-data-pipeline.md#38-soar).
- AI를 쓰는 분석 보조 도구도 결과를 **사람이 검증한 뒤** 대응으로 이어지게 한다. 요약·분류 결과가 틀릴 수 있고, 로그·메일·웹 페이지·첨부 파일 안에 공격자가 심은 지시문이 도구의 동작을 바꿀 수 있다(간접 프롬프트 인젝션(Indirect Prompt Injection)). 외부 데이터와 시스템 지시를 분리하고, 도구 권한을 최소화하고, 정보 반출(Data Exfiltration)·계정 변경·차단처럼 영향이 큰 작업은 사람 승인을 요구한다. **AI 분석 결과만으로 핵심 시스템의 격리·삭제·권한 변경을 자동 실행하지 않는다.** → OWASP LLM Prompt Injection Prevention Cheat Sheet

### 3.7 운영 성숙도와 점검

**점검 순서**

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["문서 검토<br>정책·절차·지표 정의"] --> B["면담<br>역할·실제 운영"]
    B --> C["기록 표본<br>경보·사고·예외"]
    C --> D["기술 확인<br>수집 상태·공격 재현"]
    D --> E["결과 정리<br>빈틈·개선 과제"]
```

텍스트 설명: 정책·절차·지표 정의 같은 문서를 먼저 검토하고, 담당자 면담으로 실제 운영 방식을 확인한다. 경보·사고·예외 기록을 표본으로 뽑아 문서대로 운영되는지 보고, 로그 수집 상태와 공격 재현으로 기술적으로 확인한 뒤, 빈틈과 개선 과제를 정리한다.

- 이 순서는 *NIST SP 800-53A Rev. 5*가 정의한 세 평가 방법, 즉 검토(Examine: 문서·기록·설정), 면담(Interview), 시험(Test: 실제 동작 확인)을 실무 절차로 엮은 것이다. NIST가 정한 의무 순서는 아니며, 위험이 높거나 사고 직후라면 시스템·로그 확인을 먼저 할 수 있다.
- **문서와 실제의 차이**가 점검의 핵심이다. 문서상 요구, 담당자가 설명하는 실제 업무, 기록·시스템의 객관적 증거를 교차 확인한다. 절차서가 있어도 기록 표본에서 절차가 지켜지지 않았다면 문서가 아니라 기록이 보여 주는 운영을 기준으로 판단하되, 기록 자체의 출처·작성 시점·완전성도 확인한다. 어느 한 증거를 자동으로 우선하지 않는다.
- 기술 확인은 가능하면 공격 재현으로 한다. "탐지된다"는 진술을 실제 로그·경보·대응 기록으로 확인한다 → [Threat Hunting & Adversary Emulation 3.5 퍼플팀과 탐지 검증](threat-hunting-emulation.md#35-퍼플팀과-탐지-검증).

**영역별 확인 질문**

| 영역 | 핵심 질문 | 근거 문서 |
|------|----------|----------|
| 조직 | 역할·권한·운영 시간·연락 체계가 정해져 있는가 | [Security Operations Fundamentals](security-operations-fundamentals.md) |
| 로깅 | 핵심 자산의 로그가 수집되고, 보호되고, 충분히 보존되는가 | [Security Logging](security-logging.md) |
| 파이프라인 | 수집 누락·파싱 실패를 알 수 있는가 | [SIEM & Security Data Pipeline](siem-data-pipeline.md) |
| 탐지 | 우선순위 기법의 탐지가 검증되었는가 | [Threat Detection](threat-detection.md) |
| 대응 | 절차서·훈련·사후 검토가 실제로 돌아가는가 | [Incident Response](incident-response.md) |
| 인텔리전스 | 위협 정보가 탐지·우선순위 결정을 바꾸는가 | [Threat Intelligence](threat-intelligence.md) |
| 취약점 | 악용 중인 취약점을 기한 안에 조치하고 확인하는가 | [Vulnerability & Patch Management](vulnerability-patch-management.md) |
| 헌팅·검증 | 헌팅과 공격 재현의 결과가 탐지 개선으로 이어지는가 | [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 모든 영역에 같은 로그·탐지 목록을 그대로 적용 | 영역 고유 공격 경로를 놓침 | 영역별 핵심 로그·공격 경로·대응 수단을 따로 정의 |
| 클라우드 사업자 로그의 범위를 확인하지 않음 | 사고 때 필요한 기록이 없음 | 사업자 제공 로그·지원 범위를 사전 확인 |
| 5G 망에서 일반 IT처럼 즉시 차단 | 대규모 서비스 장애 | 단계적 조치와 승인자를 절차서에 |
| AI 로그에 모델·설정 버전이 없음 | 사고 재현·원인 분석 불가 | 버전·검색 결과·도구 호출 함께 기록 |
| 지표 정의서 없이 MTTD·MTTR 보고 | 비교 불가, 해석 왜곡 | 확장형·시작·종료·대상·업무시간 정의 |
| 평균만 보고 | 중대 사고가 가려짐 | 분포·심각도별·표본 수 |
| 속도 지표만 목표로 둠 | 분석 없이 닫는 경보, 사고 선언 지연 | 품질·가시성·개선 지표와 함께 |
| 업무 중단 조치를 무조건 자동화 | 오탐 하나로 대규모 장애 | 실행 한도·중단 조건·승인 |
| AI 분석 결과를 검증 없이 대응에 사용 | 잘못된 판단, 공격자 입력에 조작 | 사람 검증, 도구 권한 제한 |
| 문서만 보고 점검 종료 | 실제 운영 수준을 모름 | 기록 표본과 공격 재현으로 확인 |

점검 시 확인할 것: 영역별(Web·Cloud·5G·AI) 핵심 로그·탐지·대응 수단의 정의, 클라우드 사업자 로그·지원 범위, 5G 망의 단계적 대응 절차, AI 시스템의 버전·도구 호출 기록, 지표 정의서와 분포·표본 수를 포함한 보고, 자동화 조치의 한도·중단 조건·승인, 점검 결과의 개선 과제 추적.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 지표 정의서 양식

| 항목 | 예 |
|------|----|
| 지표 이름 | MTTR(Mean Time to Respond) |
| 목적 | 사고 확산을 얼마나 빨리 막는가 |
| 대상 | 심각도 높음 이상의 선언된 사고 |
| 시작 시점 | 사고 선언 시각(사례 관리 도구 기록) |
| 종료 시점 | 최초 유효 대응 조치(확산을 실제로 제한한 격리) 완료 시각 |
| 시간 기준 | 경과 시간(업무시간 아님) |
| 집계 | 중앙값과 90번째 백분위수, 분기별·심각도별, 표본 수와 제외 건수·사유 병기 |
| 함께 볼 지표 | 재발 건수, 사후 검토 과제 완료율 |
| 데이터 원천 | 사례 관리 도구 |
| 책임자 | 보안 운영 책임자 |

### 5.2 성숙도 평가에 쓰이는 자료

| 자료 | 성격 |
|------|------|
| NIST CSF 2.0 Implementation Tier | 조직의 사이버보안 위험 거버넌스·위험 관리(Risk Management) 관행의 엄격성을 Partial·Risk Informed·Repeatable·Adaptive의 네 단계로 설명. 성숙도 점수라기보다 관행의 특성이며, SOC 전용 모델이나 필수 인증 단계가 아님. 조직의 현재·목표 Profile을 이해하는 데 활용 |
| SOC-CMM(SOC Capability Maturity Model) | SOC의 Business·People·Process·Technology·Services 다섯 영역을 자가 평가하는 공개 모델. 성숙도를 0~5 수준으로 평가하고, Technology와 Services는 역량(Capability)도 따로 평가. 평가 항목 수는 모델 버전에 따라 다름 |
| SIM3(Security Incident Management Maturity Model) | Open CSIRT Foundation이 관리하는 사고 관리 성숙도 모델. Organization·Human·Tools·Processes의 네 영역을 문서화·공식화·실제 검토 여부 등으로 평가. CSIRT 중심으로 만들어졌지만 SOC 같은 유사 사고 관리 조직에도 적용 가능 |
| MITRE *11 Strategies of a World-Class Cybersecurity Operations Center* | SOC의 임무·권한·구조·인력·사고 대응 우선순위·위협 인텔리전스·데이터 수집·도구·소통·성과 측정·역량 확장을 다루는 실무 전략 가이드. 점수를 매기는 정량적 성숙도 평가 모델이 아님 |
| HMM(Hunting Maturity Model) | 헌팅 역량 성숙도 → [Threat Hunting & Adversary Emulation 5.1 헌팅 프레임워크와 성숙도](threat-hunting-emulation.md#51-헌팅-프레임워크와-성숙도) |

- 성격을 구분한다. CSF Tier는 위험 관리 관행의 특성, SOC-CMM·SIM3는 성숙도 평가 모델, MITRE 11 Strategies는 운영 전략 가이드다. 대부분 업계·공동체 모델이며 인증 기준이 아니다. 점수보다 **영역별 빈틈과 개선 순서**를 찾는 도구로 쓴다.
- 성숙도 점수를 조직 간에 비교할 때는 같은 모델·같은 버전·같은 평가 방식인지 확인한다.

### 5.3 점검 결과 정리 양식

| 항목 | 내용 |
|------|------|
| 발견사항(Finding) | 무엇이 빠져 있거나 동작하지 않는가 |
| 근거 | 문서·면담·기록 표본·기술 확인 중 무엇으로 확인했는가 |
| 영향 | 어떤 공격을 놓치거나 대응이 늦어지는가 |
| 위험 등급 | 조직의 위험 평가 기준 → [Risk Assessment](../threat-modeling/risk-assessment.md) |
| 개선 권고 | 구체적 조치와 우선순위 |
| 관련 문서 | 이 하위영역의 해당 문서 |

## 관련 문서

- 이전: [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md)
- 개발 쪽 실무 적용: [Secure Development in Practice](../secure-development/secure-development-in-practice.md)
- 설계 쪽 실무 적용: [Security Architecture in Practice](../security-architecture/security-architecture-in-practice.md)
- 로드맵: [Security Operations](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NIST CSF 2.0 | Implementation Tier |
| *NIST SP 800-53A Rev. 5* | 검토·면담·시험 평가 방법 |
| *NIST SP 800-82 Rev. 3* | OT 환경 패치의 위험 |
| CISA FISMA 지표 | MTTD·MTTR(Recover) 정의의 예 |
| OWASP Credential Stuffing Prevention Cheat Sheet, OWASP LLM Prompt Injection Prevention Cheat Sheet | 인증 공격 구분, AI 로그·간접 프롬프트 인젝션 |
| *3GPP TS 33.501 V19.7.0 (Release 19)*, *3GPP TS 33.117*, GSMA NESAS | 5G 망 기능 보안 요구와 장비 보증의 범위 |
| SOC-CMM, SIM3(Open CSIRT Foundation) 공개 자료 | 성숙도 모델의 예 |
| MITRE *11 Strategies of a World-Class Cybersecurity Operations Center* | SOC 운영 전략 |
| 이 하위영역의 [01](security-operations-fundamentals.md)~[08](threat-hunting-emulation.md) 문서 | 영역별 적용과 점검 질문 |
