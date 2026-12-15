# Security Operations (보안 운영)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청, MITRE=미국 비영리 연구기관(ATT&CK 운영), ISO/IEC=국제표준화기구/국제전기기술위원회, OASIS=구조화 정보 표준 발전 기구, FIRST=Forum of Incident Response and Security Teams

운영 중인 시스템에서 **공격과 이상 징후를 보고, 알아차리고, 대응하고, 회복하는** 활동을 다루는 하위 영역이다.
설계·개발 단계의 보안이 "결함을 덜 만드는 일"이라면, 보안 운영은 "그래도 일어나는 공격을 빨리 찾아 피해를 줄이는 일"이다.
로깅, SIEM(Security Information and Event Management), 탐지, 위협 인텔리전스(Threat Intelligence), 침해 사고 대응, 운영 측 취약점 관리(Vulnerability Management), 위협 헌팅(Threat Hunting)까지 하나의 흐름으로 정리한다.

> **구분 주의**: 이 영역은 **벤더·도메인에 중립인 공통 개념**을 다룬다. 클라우드 고유의 로그 원천(Log Source)과 탐지는 [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md), 5G·AI 고유의 모니터링은 각 영역에서 다룬다.
> 제품을 만드는 쪽의 취약점 대응(접수·CVE·보안 권고(Security Advisory))은 [Vulnerability Response](../secure-development/vulnerability-response.md)에 있고, 이 영역은 **시스템을 운영하는 쪽**의 대응을 다룬다.

---

## 1. 보안 운영 지도

### 1.1 보고 → 알아차리고 → 대응하고 → 배운다

| 단계 | 질문 | 대표 활동 | 문서 |
|------|------|-----------|:---:|
| 보기 (Visibility) | 무엇이 일어나고 있는지 기록되는가? | 로그 원천 선정, 수집, 시간 동기화, 보존 | [02](security-logging.md), [03](siem-data-pipeline.md) |
| 알아차리기 (Detection) | 공격을 구별해 낼 수 있는가? | 탐지 규칙(Detection Rule), 이상 탐지(Anomaly Detection), 위협 인텔리전스, 위협 헌팅 | [04](threat-detection.md), [06](threat-intelligence.md), [08](threat-hunting-emulation.md) |
| 대응하기 (Response) | 확인하고 막고 없애고 되살릴 수 있는가? | 분류, 격리, 근절, 복구, 증거 보존(Evidence Preservation) | [05](incident-response.md) |
| 줄이기 (Exposure Reduction) | 같은 일이 덜 일어나게 하는가? | 운영 측 취약점·패치 관리(Patch Management), 노출 축소 | [07](vulnerability-patch-management.md) |
| 배우기 (Lessons Learned) | 다음에는 더 빨리 찾고 막는가? | 사후 검토, 탐지 개선, 훈련 | [05](incident-response.md), [08](threat-hunting-emulation.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    L["로그·텔레메트리"] --> S["수집·저장<br>SIEM"]
    S --> D["탐지<br>규칙·이상·헌팅"]
    D --> R["사고 대응"]
    R --- P(["사후 검토<br>탐지·통제 개선"]) --> L
    T["위협 인텔리전스"] --> D
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class P aux
```

텍스트 설명: 시스템이 남기는 로그·텔레메트리를 수집·저장하고, 그 위에서 탐지 규칙·이상 탐지·위협 헌팅으로 공격을 찾는다. 위협 인텔리전스는 무엇을 찾아야 하는지 알려 준다.
탐지가 사고 대응으로 이어지고, 사후 검토에서 드러난 빈틈은 어떤 로그를 더 모으고 어떤 탐지·통제를 고칠지로 되돌아간다.

### 1.2 사람·절차·기술

보안 운영은 도구만으로 되지 않는다.

| 요소 | 내용 | 흔한 빈틈 |
|------|------|----------|
| 사람 | 분석가, 사고 대응 담당, 탐지 엔지니어(Detection Engineer), 헌터, 시스템 담당자와의 연락 체계 | 경보를 볼 사람이 없음, 야간·휴일 공백 |
| 절차 | 경보 분류(Alert Triage) 기준, 대응 절차서(Playbook), 보고·연락 체계, 사후 검토 | 절차서가 있지만 훈련하지 않음 |
| 기술 | 로그 수집, SIEM, EDR(Endpoint Detection and Response), 자동화 도구 | 도구는 있지만 로그 원천이 빠져 있음 |

- SOC(Security Operations Center)는 조직의 보안 운영과 네트워크 방어를 맡아 지속적인 모니터링·탐지·분석·대응을 하는 조직 기능이다. 물리적 장소와 같은 말이 아니다. 별도 시설을 갖춘 형태뿐 아니라, 분산된 내부 인력이나 외부 관리형 보안 서비스(MSSP:Managed Security Service Provider)를 결합한 형태로도 운영한다.

### 1.3 보안 운영과 다른 하위 영역

| 하위 영역 | 보안 운영과의 관계 |
|-----------|-------------------|
| [Threat Modeling](../threat-modeling/README.md) | 무엇을 막아야 하는지 → 무엇을 탐지해야 하는지 |
| [Security Architecture](../security-architecture/README.md) | 통제와 로그를 어디에 둘지, 복원력과 복구 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| [Secure Development](../secure-development/README.md) | 애플리케이션이 남기는 보안 로그, 파이프라인 감사 로그(Audit Log), 제품 취약점 대응 |
| [PKI & Identity](../pki-identity/README.md) | 신원 기반 공격의 탐지 신호 → [Identity Attacks](../pki-identity/identity-attacks.md) |
| [Access Control](../access-control/README.md) | 권한 변경·특권 사용의 기록과 감시 → [PAM](../access-control/pam.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Security Operations Fundamentals](security-operations-fundamentals.md) | 보안 운영의 정의와 목표, SOC·CSIRT 기능과 역할, 사람·절차·기술(People, Process, Technology), 운영 지표의 개념 | 핵심 |
| 02 | [Security Logging](security-logging.md) | 무엇을 기록할지, 로그 원천, 형식과 시간 동기화, 보존과 무결성(Integrity), 로그와 개인정보 | 핵심 |
| 03 | [SIEM & Security Data Pipeline](siem-data-pipeline.md) | 수집·정규화(Normalization)·저장·상관분석(Correlation), SIEM과 데이터 레이크, 자동화(SOAR:Security Orchestration, Automation and Response) | 핵심 |
| 04 | [Threat Detection](threat-detection.md) | 시그니처·행위·이상 탐지, 탐지 엔지니어링(Detection Engineering)과 규칙 관리, MITRE ATT&CK 기반 커버리지, 경보 분류와 오탐(False Positive) 관리 | 핵심 |
| 05 | [Incident Response](incident-response.md) | *NIST SP 800-61 Rev. 3* 기반 대응 흐름, 준비·탐지·분석·격리·근절·복구, 디지털 포렌식(Digital Forensics)과 증거 보존과 관리 연속성(Chain of Custody), 소통, 사후 검토와 재발 방지 | 핵심 |
| 06 | [Threat Intelligence](threat-intelligence.md) | 전략·운영·전술 인텔리전스(Strategic, Operational, and Tactical Intelligence), IoC(Indicator of Compromise)와 TTP(Tactics, Techniques, and Procedures), IoC의 수집·검증·공유(STIX·TAXII, ISAC:Information Sharing and Analysis Center·ISAO:Information Sharing and Analysis Organization), 정보의 신뢰도·유효기간·배포 범위 | 확장 |
| 07 | [Vulnerability & Patch Management](vulnerability-patch-management.md) | 운영 자산의 취약점 식별·우선순위·패치·예외, 자산 목록(Asset Inventory), 노출 관리(Exposure Management) | 확장 |
| 08 | [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md) | 가설 기반 헌팅(Hypothesis-driven Hunting), 공격자 모방과 퍼플팀, 탐지 검증 | 확장 |
| 09 | [Security Operations in Practice](security-operations-in-practice.md) | Web·Cloud·5G·AI 운영 적용, 운영 지표와 성과 측정(MTTD:Mean Time to Detect·MTTR:Mean Time to Respond·Recover 등, 조직마다 정의가 다름 등의 정의와 한계), 운영 자동화, 운영 성숙도와 점검 방법 | 확장 |

- **핵심 과정(01~05)**: 기록하고, 모으고, 찾고, 대응하는 기본 흐름이다.
- **확장 과정(06~09)**: 무엇을 찾을지 알려 주는 인텔리전스, 노출을 줄이는 운영 관리, 능동적 탐색, 실제 적용으로 넓힌다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 로깅과 데이터 파이프라인 | 02는 무엇을 남기고 얼마나 보존할지(로그 관리(Log Management) 정책과 수명주기), 03은 수집·전송·처리·저장 구조 |
| 탐지와 헌팅 | 04는 미리 정의한 규칙과 경보, 08은 분석가가 가설을 세워 알려지지 않은 위협을 능동적으로 찾는 활동 |
| 사고 대응과 취약점 관리 | 05는 실제 사고의 처리, 07은 취약점의 식별·우선순위·패치·완화. 악용이 확인되면 둘이 이어진다 |
| 위협 인텔리전스와 탐지 | 06은 위협 정보의 수집·분석·공유, 04는 그것을 탐지 규칙과 분석에 활용 |
| 운영 지표 | 01은 개념, 09는 지표 정의·측정·해석 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>기초"] --> B["02<br>로깅"]
    B --> C["03<br>SIEM"]
    C --> D["04<br>탐지"]
    D --> E["05<br>사고 대응"]
    F["06<br>위협 인텔리전스"] --> D
    A --> G["07<br>취약점·패치"]
    D --> H["08<br>헌팅·모방"]
    E --> I["09<br>실무 적용"]
    G --> I
    H --> I
```

텍스트 설명: 01 기초에서 보안 운영의 구성과 역할을 잡고, 로깅(02) → 수집·저장(03) → 탐지(04) → 사고 대응(05)의 기본 흐름을 따른다.
위협 인텔리전스(06)는 탐지에 무엇을 찾을지 알려 주고, 헌팅·공격자 모방(08)은 탐지를 능동적으로 넓히고 검증한다. 운영 측 취약점·패치 관리(07)는 노출을 줄인다. 모두 실무 적용(09)에서 합쳐진다.

### 권장 학습 우선순위

1. **보안 운영의 구성과 지표** — 무엇을 위해 누가 무엇을 하는가 (01)
2. **로깅과 수집** — 보이지 않으면 탐지도 대응도 없다 (02, 03)
3. **탐지와 사고 대응** — 찾고, 확인하고, 막고, 되살린다 (04, 05)
4. **취약점·패치 관리** — 공격이 들어올 틈을 줄인다 (07)
5. **위협 인텔리전스와 헌팅** — 무엇을 찾을지 알고 먼저 찾아 나선다 (06, 08)
6. **실무 적용** — 영역별 운영과 점검 (09)

---

## 3. 기준 표준

각 문서가 인용할 표준과 자료다.

| 영역 | 표준·자료 | 문서 |
|------|-----------|:---:|
| 사고 대응 | *NIST SP 800-61 Rev. 3* (CSF 2.0 Community Profile 형식의 사고 대응 권고) | [01](security-operations-fundamentals.md), [05](incident-response.md) |
| 보안 프레임워크 | NIST CSF(Cybersecurity Framework) 2.0. Detect·Respond·Recover는 탐지·대응·복구와 직접 연결되고, Govern·Identify·Protect는 보안 운영과 사고 대응 준비의 기반이 된다 | [01](security-operations-fundamentals.md), [05](incident-response.md) |
| 로그 관리 | *NIST SP 800-92* (보안 로그 관리, 정식판). 개정판 *NIST SP 800-92 Rev. 1* (로그 관리 계획 지침)은 초안(Draft) | [02](security-logging.md) |
| 지속적 모니터링 | *NIST SP 800-137* (정보보호 지속적 모니터링(ISCM:Information Security Continuous Monitoring) 전략·프로그램) | [01](security-operations-fundamentals.md), [07](vulnerability-patch-management.md) |
| 포렌식과 사고 대응 연계 | *NIST SP 800-86* (포렌식 기법을 사고 대응에 통합하는 지침) | [05](incident-response.md) |
| 공격자 행동 | MITRE ATT&CK — 실제 관찰된 공격자 행동을 전술·기법·하위 기법·절차(Tactics, Techniques, Sub-techniques, and Procedures)로 체계화한 지식베이스 | [04](threat-detection.md), [06](threat-intelligence.md), [08](threat-hunting-emulation.md) |
| 방어 대응책(Defensive Countermeasures) | MITRE D3FEND — 사이버 방어 대응책의 기술 개념과 관계를 체계화한 지식 그래프(방어책을 처방하거나 효과를 보장하지는 않음) | [04](threat-detection.md) |
| 탐지 규칙 형식 | Sigma — 특정 SIEM에 종속되지 않는 개방형 탐지 규칙 형식(변환 도구로 제품별 질의로 바꾸며, 모든 제품에서 똑같이 동작하지는 않음) | [04](threat-detection.md) |
| 인텔리전스 공유 | STIX(Structured Threat Information Expression, 위협 정보의 표현·직렬화 형식), TAXII(Trusted Automated eXchange of Intelligence Information, 위협 정보 교환 프로토콜). OASIS CTI(Cyber Threat Intelligence) TC(Technical Committee)가 관리 | [06](threat-intelligence.md) |
| 사고 관리(Incident Management) | *ISO/IEC 27035* | [05](incident-response.md) |
| CSIRT 서비스 | FIRST CSIRT(Computer Security Incident Response Team) Services Framework — CSIRT가 제공할 수 있는 서비스와 기능의 구조(모든 서비스를 제공하라는 요구는 아님) | [01](security-operations-fundamentals.md), [05](incident-response.md) |
| 운영 측 취약점 대응 | CISA KEV(Known Exploited Vulnerabilities) 목록, CISA *Federal Government Cybersecurity Incident and Vulnerability Response Playbooks* (연방 민간 기관용 표준 절차, 일반 조직은 참고용) | [05](incident-response.md), [07](vulnerability-patch-management.md) |
| 애플리케이션 로깅 | OWASP(Open Worldwide Application Security Project) Logging Cheat Sheet | [02](security-logging.md) |

- 공통 표준의 정의는 [Security Fundamentals References](../references/README.md)에도 정리되어 있다.

---

## 4. 범위 경계

- **클라우드 고유의 로그 원천·탐지·대응** → [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md)
- **5G·AI 고유의 모니터링과 위협** → [5G Security](../../5g-security/README.md), [AI Security](../../ai-security/README.md)
- **제품 제조사의 취약점 대응(접수·CVE·보안 권고·VEX)** → [Vulnerability Response](../secure-development/vulnerability-response.md)
- **취약점 점수와 우선순위 신호(CVSS·EPSS·KEV·SSVC)의 동작** → [Risk Scoring](../threat-modeling/risk-scoring.md)
- **코드 안에서 로그를 안전하게 남기는 방법** → [Secure Coding 3.4 오류 처리와 로깅](../secure-development/secure-coding.md#34-오류-처리와-로깅)
- **CI/CD 파이프라인의 감사 로그** → [CI/CD Pipeline Security 3.8 로깅과 감사](../secure-development/cicd-pipeline-security.md#38-로깅과-감사)
- **백업·복구 설계와 복원력** → [Resilience & Recovery](../security-architecture/resilience-recovery.md)
- **신원 공격의 원리** → [Identity Attacks](../pki-identity/identity-attacks.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 보안 운영 개념 |
|------|------------------------|
| PKI & Identity | 로그인 실패·이상 위치·토큰 재사용(Token Replay) 탐지, 세션 무효화(Session Invalidation)를 대응 수단으로 → [Session & Token Lifecycle](../pki-identity/session-token-lifecycle.md) |
| Security Architecture | 로그 수집 지점과 신뢰 경계(Trust Boundary), 침해를 전제로 한 복구 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| Secure Development | 애플리케이션 보안 이벤트 기록, 파이프라인 이상 탐지, 운영에서 드러난 취약점을 개발로 되돌림 → [Vulnerability Response](../secure-development/vulnerability-response.md) |
| Cloud | 관리 평면(Management Plane) 로그, 계정·역할 기반 탐지, 클라우드 사고 대응 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 시그널링 이상 탐지, 사업자 간 연결(Interconnect) 감시, 사업자 보안 운영 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | AI 시스템의 프롬프트·도구 호출(Tool Calling) 기록, 오남용 탐지, AI를 쓰는 탐지 도구의 한계 → [AI Security](../../ai-security/README.md) |
