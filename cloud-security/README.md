# Cloud Security (클라우드 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CIS=Center for Internet Security, MITRE=미국 비영리 연구기관, KISA=한국인터넷진흥원

클라우드 환경의 보안을 다루는 **최상위 영역**이다. 클라우드에서는 시설과 하드웨어, 가상화 계층, 관리 기능을 사업자가 운영하고, 고객은 그 위에 올린 구성·신원(Identity)·데이터·애플리케이션을 책임진다. 이 책임의 경계가 서비스마다 달라서, 같은 보안 개념도 "누가, 어느 계층에서, 어떤 수단으로" 적용하는지가 클라우드 보안의 중심 질문이 된다.
이 영역은 기술 설명에 그치지 않고 **통제 기준 → 기술적 설정 → 공격 시나리오 → 점검 방법 → 평가 보고서**로 이어지는 실무형 구조를 지향한다.

> 암호·신원·접근 통제(Access Control)·로깅·위험 관리(Risk Management) 같은 일반 개념은 [Security Fundamentals](../security-fundamentals/README.md)에 있고, 이 영역은 그 개념이 **클라우드에서 어떻게 달라지는가**를 다룬다.
> 5G의 NFV(Network Functions Virtualization)·클라우드 네이티브 위협은 [5G Security — NFV & Cloud](../5g-security/security-risks/08-nfv-cloud/README.md)에서 다룬다.
> 특정 사업자에 묶이지 않는 설명을 기본으로 하며, 사업자마다 다른 기능 이름과 세부 동작은 일반화해서 쓰고 실제 적용 시 각 사업자 문서로 확인한다.

---

## 1. 클라우드 보안 지도

### 1.1 하위 영역

| 코드 | 하위 영역 | 질문 | 다루는 내용 |
|:---:|-----------|------|-------------|
| 00 | **[Cloud Security Fundamentals](fundamentals/README.md)** | 클라우드는 무엇이고, 책임은 어떻게 나뉘는가? | 정의·필수 특성(Essential Characteristics)·역할, 서비스 범주(Cloud Service Categories)·배포 모델(Deployment Models), 공동 책임 모델(Shared Responsibility Model), 인프라·가상화·관리 평면(Management Plane), 클라우드 위협, 설계 고려사항 |
| 01 | **[Cloud Native Security](cloud-native/README.md)** | 클라우드에 맞게 만든 애플리케이션을 어떻게 지키는가? | 클라우드 개발 기초와 흔한 실수, 컨테이너·Kubernetes, 서버리스, 마이크로서비스·서비스 메시, 샌드박스 |
| 02 | **[Identity & Access Management](iam/README.md)** | 누가 클라우드 자원을 무엇으로 움직이는가? | 클라우드 신원 유형, 계정·조직 구조, 정책 모델, 연합과 워크로드 신원(Workload Identity), 특권·관리 접근, 권한 상승(Privilege Escalation) 경로 |
| 03 | **[Data Protection](data-protection/README.md)** | 클라우드에 둔 데이터를 어떻게 지키는가? | 저장소 유형과 위협, 암호화와 키 관리(Key Management) 방식, 비밀·인증서 관리, 클라우드 데이터 거버넌스, 백업·보관·삭제 |
| 04 | **[Cloud Network Security](network-security/README.md)** | 가상 네트워크를 어떻게 나누고 검사하는가? | 가상 사설 네트워크 구조, 사설 연결, 보안 그룹(Security Group)과 네트워크 ACL(Access Control List), 트래픽 검사, 관리형 보안 구성요소 |
| 05 | **[Cloud Posture & Compliance](posture-compliance/README.md)** | 설정이 기준대로이고, 사업자를 믿을 근거가 있는가? | 안전한 설정(Secure Configuration)과 기준선(Baseline), 지속적 설정 점검, 사업자 보증·인증, 클라우드 감사, 법·개인정보, 계약·공급자 관리(Contracts and Vendor Management) |
| 06 | **[Cloud Security Assessment](assessment/README.md)** | 실제로 점검하고 평가하려면 어떻게 하는가? | 클라우드 위험 평가(Risk Assessment), 점검 체크리스트, 침투 시험(Penetration Testing), 보고서 양식 |
| 07 | **[Cloud Security Operations](cloud-security-operations/README.md)** | 클라우드에서 무엇을 보고, 어떻게 대응하는가? | 로그 원천(Log Sources)과 감시, 탐지, 사고 대응(Incident Response), 포렌식, 서비스 관리 프로세스 |
| — | **[Cloud Security References](references/README.md)** | 어떤 기준을 인용하는가? | CSA CCM(Cloud Controls Matrix) · CIS Benchmarks · NIST · MITRE ATT&CK · ISO/IEC · 국내 인증 정의집 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    F["00 기초<br>책임·구조·위협"] --> I["02 IAM"]
    F --> N["04 네트워크"]
    F --> D["03 데이터"]
    F --> C["01 클라우드 네이티브"]
    I --> P["05 태세·컴플라이언스"]
    N --> P
    D --> P
    C --> P
    I --> O["07 보안 운영"]
    N --> O
    C --> O
    P --> A["06 점검·평가"]
    O --> A
```

텍스트 설명: 00 기초가 책임 분담, 인프라 구조, 위협을 정하고, 그 위에서 신원(02)·네트워크(04)·데이터(03)·클라우드 네이티브 워크로드(01)의 보호 통제가 배치된다. 05는 이 통제들이 기준대로 설정되어 있는지와 사업자 보증·법·계약 요구를 다루고, 07은 운영 중의 감시·탐지·대응을 다룬다. 06은 05와 07의 결과를 점검과 평가 보고로 묶는다.

### 1.2 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 영역에서 더하는 것 |
|-----------|-----------|----------------------|
| 접근 통제와 신원 | [Access Control](../security-fundamentals/access-control/README.md), [PKI & Identity](../security-fundamentals/pki-identity/README.md) | 클라우드 정책 모델, 계정 구조, 관리 평면 접근 |
| 암호와 키 관리 | [Cryptography](../security-fundamentals/cryptography/README.md) | 사업자 관리 키(Provider-Managed Key)와 고객 관리 키(Customer-Managed Key), 키 관리 서비스(KMS:Key Management Service)의 책임 경계 |
| 데이터 보호 | [Asset & Data Security](../security-fundamentals/asset-data-security/README.md) | 저장소 유형별 위협, 데이터 위치와 분산, 사업자 삭제의 확인 |
| 네트워크 | [Network Security](../security-fundamentals/network-security/README.md), [Network Virtualization & Edge](../security-fundamentals/network-security/network-virtualization-edge.md) | 가상 사설 네트워크, 보안 그룹, 사업자 흐름 기록(Flow Log) |
| 보안 운영 | [Security Operations](../security-fundamentals/security-operations/README.md) | 관리 평면 감사 로그, 클라우드 격리 조치, 사업자와의 협조 |
| 업무 연속성 | [Business Continuity in Practice 3.2 Cloud](../security-fundamentals/business-continuity/business-continuity-in-practice.md#32-cloud) | 지역·가용 영역(Availability Zone) 설계와 사업자 의존 (기본 내용은 이미 이 절에 있다) |
| 거버넌스·감사·법 | [Governance, Risk & Compliance](../security-fundamentals/governance-risk-compliance/README.md) | 사업자 보증 보고서(Assurance Report)의 범위, 감사 권리(Right to Audit)의 제약, 관할 충돌 |
| 개발 보안 | [Secure Development](../security-fundamentals/secure-development/README.md) | 인프라 코드(IaC:Infrastructure as Code), 클라우드 개발의 흔한 실수 |

- 일반 개념은 다시 설명하지 않고 링크한다. 이 영역의 문서는 "클라우드에서 무엇이 달라지는가"와 "누가 그 통제를 맡는가"에 집중한다.

---

## 2. 기준 프레임워크

### 2.1 역할 구분

| 프레임워크 | 역할 | 활용 |
|-----------|------|------|
| **CSA CCM** | 클라우드 보안 **통제·평가의 중심 기준** | CCM · CAIQ(Consensus Assessments Initiative Questionnaire, 통제 이행 평가 질문서) · 통제 매핑(Control Mapping) |
| **CIS Benchmarks** | 실제 시스템 설정·강화(Hardening) 기준 | 사업자별 클라우드 서비스 · Kubernetes · 운영체제 |
| **NIST** | 클라우드 정의, 보안 통제(Security Control)와 원칙 | *SP 800-145* · *SP 800-53 Rev. 5* · *SP 800-144* · *SP 800-210* |
| **MITRE ATT&CK** | 공격 시나리오·탐지·대응 연계 | Enterprise의 클라우드 관련 플랫폼(Office Suite · Identity Provider · SaaS(Software as a Service) · IaaS(Infrastructure as a Service)). Cloud Matrix는 이 네 플랫폼을 모아 보여 주는 보기다 |
| **ISO/IEC** | 클라우드 보안 관리체계·통제 지침 | *ISO/IEC 27017* · *ISO/IEC 27018* |
| **국내(KISA)** | 국내 인증·규제 대응 | ISMS-P(정보보호 및 개인정보보호 관리체계) · CSAP(클라우드 보안인증) |

> 역할 요약: CSA CCM=통제 기준선(Control Baseline) / CIS=설정 강화 / NIST=정의·통제 원칙 / ATT&CK=공격·탐지 / ISO=관리체계 / ISMS-P·CSAP=국내 인증.
> CSA CCM을 중심축으로 두고 다른 기준을 매핑한다.

### 2.2 기준판

| 프레임워크 | 기준판 | 공식 출처 |
|-----------|--------|-----------|
| CSA CCM | **4.1** | [https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1](https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1) |
| *ISO/IEC 27017* | **2026** | [https://www.iso.org/standard/27017](https://www.iso.org/standard/27017) |
| *ISO/IEC 27018* | — | [https://www.iso.org/standard/76559.html](https://www.iso.org/standard/76559.html) |
| *NIST SP 800-53* | **Rev. 5** | [https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) |
| CIS Benchmarks | — | [https://www.cisecurity.org/cis-benchmarks](https://www.cisecurity.org/cis-benchmarks) |
| MITRE ATT&CK (Cloud) | — | [https://attack.mitre.org/matrices/enterprise/cloud/](https://attack.mitre.org/matrices/enterprise/cloud/) |
| ISMS-P | — | [https://www.isms-p.or.kr/](https://www.isms-p.or.kr/) |
| CSAP | — | [https://www.isms-p.or.kr/](https://www.isms-p.or.kr/) |

> 기준판은 문서 사이의 일관성을 위해 정한 판이며 최신판을 뜻하지 않는다. 정식 발표판만 기준으로 삼는다.
> "—"는 판을 고정하지 않는다는 뜻이며, 이때는 각 문서가 인용한 판을 그 문서에 적는다. CIS Benchmarks처럼 대상 제품·서비스마다 따로 발행되는 기준은 문서마다 대상과 판을 적는다.
> 전체 정의는 [Cloud Security References](references/README.md)에 있다.

---

## 3. 문서 구성 원칙

- 주요 문서는 아래 흐름을 연결한다. 단순 기술 설명으로 끝내지 않는다.

  **통제 기준(CCM) → 기술적 설정(CIS) → 공격 시나리오(ATT&CK) → 점검 방법(Assessment) → 평가 보고서**

- 모든 통제에 **책임 주체**(사업자·고객·공동)를 함께 적는다. 공동 책임이면 양쪽이 각자 독립적으로 하는지, 한쪽이 사업자가 제공한 기능에 의존해 하는지(예: 사업자의 키 관리 기능을 고객이 설정해 씀)를 구분한다. 같은 통제라도 서비스 범주와 개별 서비스에 따라 책임이 달라진다.
- 사업자별 기능은 일반 이름으로 설명한다. 예: "조직 수준의 권한 상한 정책", "인스턴스 메타데이터 서비스(IMDS:Instance Metadata Service)", "흐름 기록". 특정 사업자의 기능을 예로 들 때는 예시임을 밝히고, 다른 사업자도 같다고 가정하지 않는다.
- 표준이 정의한 것과 사업자가 실제로 구현한 것을 구분한다. 표준·기준이 요구한다고 해서 모든 서비스가 같은 방식으로 제공하지는 않는다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

---

## 4. 콘텐츠 로드맵

| 순서 | 하위 영역 | 비고 |
|:---:|-----------|------|
| 1 | Fundamentals | 정의·책임 분담·인프라·관리 평면·위협·설계 고려사항. 다른 하위 영역의 공통 바탕 |
| 2 | References | CSA CCM·CIS·NIST·MITRE·ISO·국내 인증 정의집 (인용 체계 먼저) |
| 3 | IAM | 침해의 주요 경로(자격 증명(Credential)·권한)라 클라우드 네이티브보다 먼저 |
| 4 | Cloud Native | 개발 기초, 컨테이너·Kubernetes·서버리스·서비스 메시 |
| 5 | Cloud Security Operations | 로그·탐지·대응·포렌식(ATT&CK 연계), 서비스 관리 프로세스 |
| 6 | Posture & Compliance | 설정 기준과 지속 점검, 사업자 보증, 감사·법·계약 |
| 7 | Assessment | 위험 평가·체크리스트·침투 시험·보고서 양식 |
| 8 | Data Protection · Network Security | 저장소·키·비밀·데이터 거버넌스, 가상 네트워크 구조와 통제 |

- 하위 영역마다 README에서 문서 목록과 범위를 먼저 정하고, 문서를 순서대로 쓴다.

---

## 5. 다른 영역과의 연결

| 영역 | 연결되는 클라우드 보안 주제 |
|------|----------------------------|
| 5G | 클라우드 네이티브 망 기능(CNF:Cloud-native Network Function)은 컨테이너·Kubernetes 위에서 돌고, 사업자 망의 가상화 인프라도 같은 격리·관리 평면 문제를 가진다 → [5G Security](../5g-security/README.md) |
| AI | 모델 학습·서빙 플랫폼, 연산 자원(Compute Resources), 외부 모델 API는 대부분 클라우드 위에서 운영된다 → [AI Security](../ai-security/README.md) |
| Web·API | 관리형 API 게이트웨이·웹 애플리케이션 방화벽(WAF:Web Application Firewall), 서버리스 백엔드 → [Web & Application Security](../security-fundamentals/web-app-security/README.md) |

---

## 출처 / 저작권

- 공개 프레임워크(CSA·CIS·NIST·MITRE)는 출처를 표기하고 한국어로 재구성해 인용한다.
- **ISO/IEC 표준(27017·27018)은 유료**이므로 원문을 옮기지 않고 명칭·역할·공개 요약·공식 링크만 둔다.
- 국내 인증(ISMS-P·CSAP)은 KISA 공식 자료의 공개 범위에서 재구성하고 출처를 명시한다.
- 모든 인용은 원문 링크를 기록한다.
