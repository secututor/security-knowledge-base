# Cloud Security References

> 약어: NIST=National Institute of Standards and Technology, SP=Special Publication, FIPS=Federal Information Processing Standards, ISO/IEC=International Organization for Standardization / International Electrotechnical Commission, ANSI=American National Standards Institute, TIA=Telecommunications Industry Association, CSA=Cloud Security Alliance, CIS=Center for Internet Security, MITRE=미국 비영리 연구기관, AICPA=American Institute of Certified Public Accountants, TCG=Trusted Computing Group, CISA=Cybersecurity and Infrastructure Security Agency, KISA=한국인터넷진흥원

Cloud Security의 문서들이 인용하는 통제 기준·설정 기준·지침·국제표준·보증 체계·국내 인증을 모은 정의집입니다. 자료마다 역할, 지위, 이 영역에서 주로 인용하는 문서, 공식 링크를 정리했습니다.
여러 영역이 함께 쓰는 일반 표준(*NIST SP 800-53 Rev. 5*, *ISO/IEC 27001* 등)의 정의는 [Security Fundamentals References](../../security-fundamentals/references/README.md)에 있고, 여기서는 클라우드에서 쓰는 방식만 적습니다.

## 1. 기준판

| 프레임워크 | 기준판 | 공식 출처 |
|-----------|--------|-----------|
| CSA CCM(Cloud Controls Matrix) | 4.1 | [CSA](https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1) |
| *ISO/IEC 27017* | 2026 | [ISO](https://www.iso.org/standard/27017) |
| *ISO/IEC 27018* | — | [ISO](https://www.iso.org/standard/76559.html) |
| *NIST SP 800-53* | Rev. 5 | [NIST](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) |
| CIS Benchmarks | — | [CIS](https://www.cisecurity.org/cis-benchmarks) |
| MITRE ATT&CK(Adversarial Tactics, Techniques, and Common Knowledge) | — | [MITRE](https://attack.mitre.org/matrices/enterprise/cloud/) |
| ISMS-P(정보보호 및 개인정보보호 관리체계) | — | [KISA](https://www.isms-p.or.kr/) |
| CSAP(Cloud Security Assurance Program, 클라우드 보안인증) | — | [KISA](https://www.isms-p.or.kr/) |

- 기준판은 문서 사이의 일관성을 위해 정한 판이며 최신판을 뜻하지 않는다. 정식 발표판만 기준으로 삼는다.
- "—"는 판을 고정하지 않는다는 뜻이며, 이때는 각 문서가 인용한 판을 그 문서에 적는다. CIS Benchmarks처럼 대상 제품·서비스마다 따로 발행되는 기준은 문서마다 대상과 판을 적는다.
- 기준판이 바뀌면 그 기준을 인용한 문서를 함께 검토한다.

## 2. 자료별 정의

자료를 읽을 때 세 가지를 구분한다.

- **프레임워크와 인증 제도는 다르다.** CCM, CIS Controls, ATT&CK는 통제 설계와 위협 분석에 쓰는 자료이고, *ISO/IEC 27001* 인증·ISMS-P·CSAP는 정해진 절차와 기준에 따른 적합성 평가(Conformity Assessment)다.
- **자가 평가(Self-Assessment)와 제3자 검증은 근거의 성격이 다르다.** 사업자의 CAIQ 답변, 조직의 Benchmark 자체 점검, SOC 2 보고서, 인증서는 각각 누가 무엇을 확인했는지가 다르다.
- **매핑은 동등성이나 자동 충족을 뜻하지 않는다.** CCM과 다른 표준의 매핑, CIS Benchmarks와 CIS Controls의 매핑은 대응 관계를 찾는 데 쓰며, 한쪽을 충족했다고 다른 쪽의 요구가 모두 충족되지는 않는다.

### 2.1 CSA 자료

| 자료 | 역할 | 지위 | 주요 인용 문서 | 공식 링크 |
|------|------|------|----------------|-----------|
| CSA CCM | 클라우드용 통제 프레임워크(Control Framework). 보안 통제(Security Control)를 도메인으로 묶고, 통제마다 사업자·고객 사이의 역할과 책임 분담 안내(SSRM:Shared Security Responsibility Model), 다른 표준·규제와의 매핑, 구현 지침(Implementation Guidelines)을 둔다. 구현 지침은 주로 사업자가 할 일을 다루고, 일부 통제에서는 고객에게도 지침을 준다 | 기준판 4.1 | Shared Responsibility Model · Management Plane Security | [CSA](https://cloudsecurityalliance.org/research/cloud-controls-matrix) |
| CAIQ(Consensus Assessments Initiative Questionnaire) | CCM 통제를 평가하는 질문서. 예·아니오로 답하는 질문에 설명과 추가 정보를 덧붙이는 구조이며, 사업자가 통제 이행 상태를 스스로 평가·기술해 고객·평가자에게 제공하는 데 쓴다. CCM과 함께 배포되는 참조용 질문서와 STAR 등록부(STAR Registry) 제출용 질문서는 구분된다 | CCM과 함께 발행 | [Cloud Posture & Compliance](../posture-compliance/README.md) | [CSA](https://cloudsecurityalliance.org/research/cloud-controls-matrix) |
| CSA STAR(Security, Trust, Assurance and Risk) | 클라우드 서비스의 보안·개인정보 보호 수준을 공개하고 보증하는 프로그램과 등록부. Level 1은 CAIQ 기반 자가 평가다. Level 2는 제3자 검증으로, *ISO/IEC 27001* 인증 범위에 CCM을 포함하는 인증(Certification) 경로와 SOC 2 같은 제3자 보증 보고서(Assurance Report)에 CCM을 결합하는 보증(Attestation) 경로가 있다 | 지속 운영 | [Cloud Posture & Compliance](../posture-compliance/README.md) | [CSA](https://cloudsecurityalliance.org/star) |
| CSA *Security Guidance for Critical Areas of Focus in Cloud Computing* | 클라우드 보안의 영역별 지침. 관리 평면, 인프라, 가상화, 데이터 보호 같은 주제를 클라우드 관점에서 해설 | 판 고정 안 함 | Fundamentals 01·03~07 | [CSA](https://cloudsecurityalliance.org/research/guidance) |
| CSA Top Threats | 클라우드 보안 위협을 조사해 정리한 보고서 | 판마다 항목과 순서가 다름. 판 고정 안 함 | Cloud Threats & Risks | [CSA](https://cloudsecurityalliance.org/research/working-groups/top-threats) |
| CSA Enterprise Architecture | 클라우드 환경의 비즈니스 운영·기술·운영 지원·보안을 잇는 엔터프라이즈 아키텍처 프레임워크이자 방법론. 비즈니스 운영 지원(BOSS:Business Operation Support Services), IT 운영·지원(ITOS:Information Technology Operation and Support), 기술 솔루션 서비스(TSS:Technology Solution Services), 보안·위험 관리(SRM:Security and Risk Management) 도메인으로 구성된다. 보안 설계만을 위한 기술 아키텍처가 아니다 | Reference Guide로 공개 | Secure Cloud Design | [CSA](https://cloudsecurityalliance.org/artifacts) (Enterprise Architecture Reference Guide로 검색) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    CCM["CCM<br>통제 기준"] --> CAIQ["CAIQ<br>질문서"]
    CAIQ --> S1["STAR Level 1<br>자가 평가"]
    CCM --> S2["STAR Level 2<br>제3자 인증·보증"]
    EXT["27001 인증<br>SOC 2 보고서"] --> S2
    CCM --> MAP["다른 표준과의<br>매핑"]
```

텍스트 설명: CCM이 통제 기준이 되고, CAIQ는 그 통제를 질문서로 옮긴 것이다. 사업자가 CAIQ에 스스로 답해 공개하면 STAR Level 1 자가 평가가 된다. Level 2는 *ISO/IEC 27001* 인증이나 SOC 2 보고서 같은 제3자 검증에 CCM을 결합한 것이다. CCM의 매핑은 같은 통제가 다른 표준·규제의 어느 요구와 대응하는지 알려 주지만, 동등하다거나 자동으로 충족된다는 뜻은 아니다. 자가 평가도 고객의 공급자 위험 평가(Risk Assessment)와 사전 실사(Due Diligence) 자료로 쓸 수 있지만, 사업자의 자기 진술이므로 제3자 검증과는 근거의 성격과 신뢰 수준이 다르다.

### 2.2 설정 기준과 공격 지식

| 자료 | 역할 | 지위 | 주요 인용 문서 | 공식 링크 |
|------|------|------|----------------|-----------|
| CIS Benchmarks | 특정 제품·서비스(클라우드 서비스, Kubernetes, 운영체제 등)의 안전한 설정 권고. 보안 전문가 커뮤니티의 합의 과정(Consensus Process)으로 만든다. 권고를 프로필로 나누며, Level 1은 운영 영향과 균형을 맞춘 기본 강화 권고(제품의 기본 설정을 뜻하지 않음), Level 2는 더 높은 보안 수준을 위한 강화 권고다. 일부 Benchmark는 STIG(Security Technical Implementation Guide) 프로필을 따로 둔다. 모든 Benchmark가 모든 프로필을 제공하지는 않는다 | 대상별 발행, 판 고정 안 함 | [Cloud Posture & Compliance](../posture-compliance/README.md) | [CIS](https://www.cisecurity.org/cis-benchmarks) |
| MITRE ATT&CK (Enterprise) | 실제 관찰된 공격자 행동의 전술·기법(Tactics·Techniques) 지식베이스. 클라우드 관련 기법은 Office Suite, Identity Provider, SaaS(Software as a Service), IaaS(Infrastructure as a Service) 플랫폼에 있고, Cloud Matrix는 이 네 플랫폼의 전술·기법을 모아 보여 주는 보기이며, 클라우드 공격 기법 전체를 빠짐없이 분류한 별도 체계가 아니다. 컨테이너 관련 기법은 Cloud Matrix 밖의 Enterprise 플랫폼인 Containers에 있다 | 지속 갱신 | Management Plane Security · Cloud Threats & Risks | [MITRE](https://attack.mitre.org/matrices/enterprise/cloud/) |

- CIS Benchmarks는 대상별 설정 권고이고, 같은 기관의 CIS Controls는 조직이 갖출 보호 조치(Safeguards)를 우선순위로 묶은 별개의 자료다. Benchmarks는 Controls와 매핑되어 통제 이행을 기술 설정 수준에서 뒷받침하지만, 둘을 같은 것으로 인용하지 않는다.
- 같은 서비스라도 Benchmark 판에 따라 권고 항목이 바뀌므로, 점검 결과에는 대상 서비스와 Benchmark 판을 함께 적는다.

### 2.3 NIST 지침

| 자료 | 명칭 | 지위 | 주요 인용 문서 | 공식 링크 |
|------|------|------|----------------|-----------|
| *NIST SP 800-145* | The NIST Definition of Cloud Computing | Final | Cloud Computing Concepts · Cloud Infrastructure Components | [DOI](https://doi.org/10.6028/NIST.SP.800-145) |
| *NIST SP 500-292* | NIST Cloud Computing Reference Architecture | Final | Cloud Computing Concepts · Cloud Infrastructure Components · Secure Cloud Design | [DOI](https://doi.org/10.6028/NIST.SP.500-292) |
| *NIST SP 800-144* | Guidelines on Security and Privacy in Public Cloud Computing | Final | Shared Responsibility Model · Cloud Threats & Risks · Secure Cloud Design | [DOI](https://doi.org/10.6028/NIST.SP.800-144) |
| *NIST SP 800-210* | General Access Control Guidance for Cloud Systems | Final | Shared Responsibility Model · Management Plane Security | [DOI](https://doi.org/10.6028/NIST.SP.800-210) |
| *NIST SP 800-125* | Guide to Security for Full Virtualization Technologies | Final | Virtualization Security | [DOI](https://doi.org/10.6028/NIST.SP.800-125) |
| *NIST SP 800-125A Rev. 1* | Security Recommendations for Server-based Hypervisor Platforms | Final | Virtualization Security | [DOI](https://doi.org/10.6028/NIST.SP.800-125Ar1) |
| *NIST SP 800-125B* | Secure Virtual Network Configuration for Virtual Machine (VM) Protection | Final | Virtualization Security | [DOI](https://doi.org/10.6028/NIST.SP.800-125B) |

- *NIST SP 800-53 Rev. 5*(보안 통제), *NIST SP 800-37 Rev. 2*(위험 관리(Risk Management) 프레임워크), *NIST SP 800-160 Vol. 1 Rev. 1*(보안 요구의 구분), *FIPS 140-3*(암호 모듈(Cryptographic Module))은 [Security Fundamentals References](../../security-fundamentals/references/README.md)에 정의되어 있다.

### 2.4 ISO/IEC 표준

| 자료 | 역할 | 지위 | 주요 인용 문서 | 공식 링크 |
|------|------|------|----------------|-----------|
| *ISO/IEC 27017* | 클라우드 서비스의 정보보안 통제 지침. 고객과 사업자를 모두 대상으로 통제와 구현 지침을 두며, 통제마다 적용 주체와 책임이 다를 수 있다 | 국제표준(유료), 기준판 2026 | Shared Responsibility Model · Management Plane Security | [ISO](https://www.iso.org/standard/27017) |
| *ISO/IEC 27018* | 퍼블릭 클라우드에서 개인정보(PII:Personally Identifiable Information) 처리자(PII Processor) 역할을 하는 사업자의 개인정보 보호 지침. 역할과 관계없이 모든 사업자에게 같은 방식으로 적용되는 표준이 아니다 | 국제표준(유료) | [Cloud Posture & Compliance](../posture-compliance/README.md) | [ISO](https://www.iso.org/standard/76559.html) |
| *ISO/IEC 22123* 시리즈 | Part 1 용어, Part 2 개념, Part 3 참조 아키텍처(역할·하위 역할·활동·기능 구성요소(Functional Components)). Part 1이 *ISO/IEC 17788*을, Part 3이 *ISO/IEC 17789*를 대체 | 국제표준(유료) | Cloud Computing Concepts · Cloud Infrastructure Components · Secure Cloud Design | [ISO](https://www.iso.org/search.html?q=22123) |
| *ISO/IEC 19941-1* | 클라우드 컴퓨팅의 상호 운용성(Interoperability)과 이식성(Portability)의 개요·용어·개념 | 국제표준(유료) | Secure Cloud Design | [ISO](https://www.iso.org/search.html?q=19941) |
| *ISO/IEC 19086* 시리즈 | 클라우드 서비스 수준 계약(SLA:Service Level Agreement)의 개념, 측정 지표 모델(Metric Model), 핵심 적합성 요구(Core Conformance Requirements), 보안·개인정보 보호 구성요소. 모든 서비스에 공통 SLA 구조나 특정 지표 집합을 강제하지 않는다 | 국제표준(유료) | Secure Cloud Design | [ISO](https://www.iso.org/search.html?q=19086) |
| *ISO/IEC 22237* 시리즈, *ANSI/TIA-942* | 데이터센터 시설과 기반 인프라 | 국제표준·미국 표준(유료) | Cloud Infrastructure Components | [ISO](https://www.iso.org/search.html?q=22237) |

- *ISO/IEC 27017*·*ISO/IEC 27018*은 클라우드 보안·개인정보 보호 통제의 구현 지침으로, *ISO/IEC 27001* 같은 관리체계 요구사항 표준과 성격이 다르다. 실무에서는 *ISO/IEC 27001* 인증 범위에 이 지침의 통제를 반영하거나 별도 보증 프로그램과 연계하는 경우가 많으므로, 인증서와 보고서에서 적용 범위와 반영된 지침을 확인한다.
- 유료 표준은 원문을 옮기지 않고 명칭·역할·공개 요약·공식 링크만 둔다.

### 2.5 보증 보고서와 하드웨어 신뢰

| 자료 | 역할 | 주요 인용 문서 | 공식 링크 |
|------|------|----------------|-----------|
| AICPA SOC(System and Organization Controls) 2 | 서비스 조직(Service Organization)의 통제 설계와 운영 효과(Design and Operating Effectiveness of Controls)에 대한 독립 감사인(Independent Auditor)의 의견을 담은 보증 보고서이며 인증서가 아니다. 범위(대상 시스템·서비스·기간·적용 Trust Services Criteria), 하위 서비스 조직(Subservice Organization)을 포함(Inclusive)했는지 제외(Carve-out)했는지, 고객이 실제로 이행해야 하는 보완 통제(CUEC:Complementary User Entity Controls)를 확인한다. 제외된 하위 서비스 조직의 위험이 없어지는 것은 아니다 → [Personnel & Third-Party Security 5.3 SOC 2 보고서를 읽는 법](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md#53-soc-2-보고서를-읽는-법) | Shared Responsibility Model · Cloud Infrastructure Components | [AICPA](https://www.aicpa-cima.com/) |
| TCG *TPM 2.0 Library* 규격 | TPM(Trusted Platform Module)의 기능(키 보관·측정·증명(Key Storage·Measurement·Attestation)) | Virtualization Security | [TCG](https://trustedcomputinggroup.org/resources/documents/tpm-library-specification) |

### 2.6 국내 인증

| 자료 | 역할 | 주요 인용 문서 | 공식 링크 |
|------|------|----------------|-----------|
| ISMS-P | 국내 정보보호 및 개인정보보호 관리체계 인증. KISA가 제도를 운영하고, 지정된 인증기관·심사기관 체계에 따라 인증 심사가 이루어진다 → [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md) | [Cloud Posture & Compliance](../posture-compliance/README.md) | [KISA](https://www.isms-p.or.kr/) |
| CSAP | 국내 클라우드 서비스 보안인증. 과학기술정보통신부가 정책을, KISA가 인증기관 역할을 맡고, 지정 평가기관이 평가를 수행한다. 공공기관 등이 이용할 클라우드 서비스가 보안 기준을 충족하는지 평가·인증한다 | [Cloud Posture & Compliance](../posture-compliance/README.md) | [KISA](https://www.isms-p.or.kr/) |

- 클라우드 이용 조직이 받는 관리체계 인증과 사업자의 서비스가 받는 클라우드 인증은 대상이 다르다. ISMS-P는 조직의 관리체계를, CSAP는 사업자가 제공하는 특정 클라우드 서비스를 평가한다. 사업자가 인증을 받았다고 해서 그 서비스를 이용하는 조직의 인증 요구가 자동으로 충족되지는 않는다. 다만 사업자 인증은 이용 조직의 공급자 평가와 위험 평가에서 근거로 쓸 수 있다.

## 3. 다른 정의집

| 정의집 | 다루는 자료 |
|--------|-------------|
| [Security Fundamentals References](../../security-fundamentals/references/README.md) | NIST SP·FIPS·IETF RFC·ISO/IEC 관리체계 표준, OWASP·MITRE·FIRST·CISA 자료 |
| [AI Security References](../../ai-security/references/README.md) | OWASP LLM Top 10·AISVS, MITRE ATLAS, *NIST AI RMF*, *ISO/IEC 42001* |
| [5G Security References](../../5g-security/references/README.md) | 3GPP·O-RAN 규격, ENISA, NIST·CISA 지침, 논문 |

## 4. 공식 검색 경로

문서별 링크가 바뀌면 아래 공식 목록에서 번호나 이름으로 찾는다.

- CSA: [Research Artifacts](https://cloudsecurityalliance.org/artifacts)
- CIS: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- NIST: [CSRC Publications](https://csrc.nist.gov/publications)
- MITRE ATT&CK: [Enterprise Matrix](https://attack.mitre.org/matrices/enterprise/)
- ISO/IEC: [ISO Online Browsing Platform](https://www.iso.org/obp/ui)
- KISA: [ISMS-P 인증](https://www.isms-p.or.kr/)
