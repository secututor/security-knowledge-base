# Security Fundamentals References

> 약어: NIST=National Institute of Standards and Technology, FIPS=Federal Information Processing Standards, SP=Special Publication, IR=Interagency or Internal Report, CSWP=Cybersecurity White Paper, IETF=Internet Engineering Task Force, RFC=Request for Comments, BCP=Best Current Practice, ISO/IEC=International Organization for Standardization / International Electrotechnical Commission, 3GPP=3rd Generation Partnership Project, W3C=World Wide Web Consortium, OASIS=Organization for the Advancement of Structured Information Standards, IEEE=Institute of Electrical and Electronics Engineers

Security Fundamentals의 여러 하위영역이 함께 인용하는 표준·자료를 모은 정의집입니다. 표준마다 정식 명칭, 문서 지위, 공식 링크를 한 줄로 정리했습니다.
한 하위영역에서만 쓰는 전문 표준은 각 하위영역 README의 기준 표준 절에 있습니다([3. 하위영역별 기준 표준](#3-하위영역별-기준-표준)).

## 1. 문서 체계와 지위

같은 "표준"이라도 발행 기관과 지위에 따라 무게가 다르다. 이 지식베이스는 아래 구분으로 지위를 적는다.

| 발행 체계 | 문서 종류 | 지위 표기 | 읽는 법 |
|-----------|-----------|-----------|---------|
| NIST | FIPS, SP, IR, CSWP | Final / Draft(Initial Public Draft 등) | FIPS는 NIST가 개발하고 미국 상무부 장관이 승인하는 연방 정보처리 표준(Federal Information Processing Standards)이다. 모든 FIPS가 모든 연방 기관에 의무인 것은 아니며, 적용 범위와 의무 여부는 각 FIPS의 적용 조항(Applicability section)을 따른다(국가안보시스템(NSS:National Security Systems)은 별도 체계). SP는 NIST의 기술 지침·권고·연구 문서 시리즈로 FIPS와 구별되지만, 법률·정책·계약이 특정 SP의 적용을 요구할 수 있다. 민간 조직도 참고한다. Draft는 최종판이 아니다 |
| IETF | RFC, Internet-Draft | Standards Track(Proposed Standard·Internet Standard), Informational, Experimental, BCP, Historic | 발행된 RFC라고 모두 표준은 아니다. Standards Track의 성숙도(Maturity Level)는 *RFC 6410*에 따라 Proposed Standard와 Internet Standard 두 단계다. Informational·Experimental은 RFC로 정식 발행될 수 있는 비표준 트랙 문서(Non-Standards-Track Document)이며 그 자체로 Internet Standard 지위를 갖지 않는다. Internet-Draft는 RFC 발행 전의 작업 문서로 정식 RFC가 아니며 바뀌거나 철회될 수 있다 |
| ISO/IEC | 국제표준(IS), 기술 시방서(TS) | 판 연도(예: `:2022`) | 유료 표준이다. 판에 따라 통제 구조가 달라지면 판을 함께 적는다 |
| 3GPP | TS, TR | Release·Version | 이 지식베이스는 *3GPP TS 33.501 V19.7.0 (Release 19)*를 기준판으로 쓴다. 기준판은 최신판과 다를 수 있다 |
| W3C·OASIS·OpenID·FIDO | Recommendation·Standard·Final, Working Draft·Candidate Recommendation | 발행 기관의 성숙도 단계 | W3C Working Draft는 검토와 개발이 진행 중인 초안이고, Candidate Recommendation은 기술적 완성도를 갖추고 폭넓은 검토와 구현 경험을 모으는 후보 단계다. 두 단계 모두 W3C Recommendation으로 최종 승인된 상태는 아니다. 공식 기관이 공개한 문서라도 초안·후보 단계면 최종 표준과 지위가 다르다 |
| OWASP·MITRE·FIRST·CISA | 위험 목록, 검증 기준, 지식베이스, 점수 체계(Scoring System), 권고 | 판(예: Top 10:2025) 또는 지속 갱신 | 공식 표준 기구의 표준이 아니라 공동체·기관의 자료다. 판에 따라 항목 번호가 달라지면 판을 함께 적는다 |

- 표준이 기능을 정의한다고 해서 모든 제품과 서비스가 그 기능을 쓰는 것은 아니다. 각 문서는 표준의 정의와 실제 구현을 구분한다.
- 표준의 강제력은 관할 법령, 계약, 인증 제도, 조직의 채택에 따라 달라진다. 지침도 법률·정책·계약이 요구하면 의무가 되므로, 문서 종류만 보고 강제력을 판단하지 않는다.

## 2. 공통 표준

### 2.1 프레임워크와 위험 관리

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| NIST CSF 2.0 (*NIST CSWP 29*) | The NIST Cybersecurity Framework (CSF) 2.0 | Final | Governance, Risk & Compliance · Security Architecture · Security Operations · Business Continuity | [DOI](https://doi.org/10.6028/NIST.CSWP.29) |
| *NIST SP 800-53 Rev. 5* | Security and Privacy Controls for Information Systems and Organizations | Final | Access Control · Governance, Risk & Compliance · Physical Security | [DOI](https://doi.org/10.6028/NIST.SP.800-53r5) |
| *NIST SP 800-53A Rev. 5* | Assessing Security and Privacy Controls in Information Systems and Organizations | Final | Governance, Risk & Compliance | [DOI](https://doi.org/10.6028/NIST.SP.800-53Ar5) |
| *NIST SP 800-37 Rev. 2* | Risk Management Framework for Information Systems and Organizations | Final | Threat Modeling · Governance, Risk & Compliance | [DOI](https://doi.org/10.6028/NIST.SP.800-37r2) |
| *NIST SP 800-39* | Managing Information Security Risk | Final | Threat Modeling · Governance, Risk & Compliance | [DOI](https://doi.org/10.6028/NIST.SP.800-39) |
| *NIST SP 800-30 Rev. 1* | Guide for Conducting Risk Assessments | Final | Threat Modeling · Physical Security | [DOI](https://doi.org/10.6028/NIST.SP.800-30r1) |
| *NIST SP 800-161 Rev. 1* | Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations | Final | Secure Development · Governance, Risk & Compliance | [DOI](https://doi.org/10.6028/NIST.SP.800-161r1) |
| *ISO/IEC 27001:2022* | Information security management systems — Requirements | 국제표준(유료). ISMS 요구사항으로 인증 기준이 됨 | Governance, Risk & Compliance · Security Architecture | [ISO](https://www.iso.org/standard/27001) |
| *ISO/IEC 27002:2022* | Information security controls | 국제표준(유료). 통제 지침이며 그 자체로 인증 기준은 아님 | Access Control · Governance, Risk & Compliance · Asset & Data Security · Business Continuity · Physical Security | [ISO](https://www.iso.org/standard/75652.html) |
| *ISO/IEC 27005* | Guidance on managing information security risks | 국제표준(유료) | Threat Modeling · Governance, Risk & Compliance | [ISO](https://www.iso.org/standard/80585.html) |
| *ISO 31000* | Risk management — Guidelines | 국제표준(유료). 위험 관리 지침으로 인증 목적에 쓰지 않음 | Threat Modeling · Governance, Risk & Compliance | [ISO](https://www.iso.org/standard/31000) |
| *ISO 22301* | Business continuity management systems — Requirements | 국제표준(유료). BCMS(Business Continuity Management System) 요구사항으로 인증 기준이 됨 | Business Continuity | [ISO](https://www.iso.org/standard/22301) |

- 요구사항을 정하는 표준과 지침을 주는 표준은 다르다. ISO는 조직을 직접 인증하지 않으며, 독립 인증기관(Independent Certification Body)이 *ISO/IEC 27001*·*ISO 22301* 같은 요구사항 표준을 기준으로 적합성(Conformity)을 평가하고 인증서를 발급한다.

### 2.2 아키텍처·신원·운영 지침 (NIST SP)

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| *NIST SP 800-207* | Zero Trust Architecture | Final | Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-207) |
| *NIST SP 800-160 Vol. 1 Rev. 1* | Engineering Trustworthy Secure Systems | Final | Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-160v1r1) |
| *NIST SP 800-63-4* | Digital Identity Guidelines | Final | PKI & Identity · Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-63-4) |
| *NIST SP 800-218* | Secure Software Development Framework (SSDF) Version 1.1 | Final. 개정판 *SP 800-218 Rev. 1*(Version 1.2)은 Draft | Secure Development | [DOI](https://doi.org/10.6028/NIST.SP.800-218) |
| *NIST SP 800-41 Rev. 1* | Guidelines on Firewalls and Firewall Policy | Final | Network Security · Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-41r1) |
| *NIST SP 800-215* | Guide to a Secure Enterprise Network Landscape | Final | Network Security · Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-215) |
| *NIST SP 800-61 Rev. 3* | Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile | Final | Security Operations | [DOI](https://doi.org/10.6028/NIST.SP.800-61r3) |
| *NIST SP 800-92* | Guide to Computer Security Log Management | Final. 개정판 *SP 800-92 Rev. 1*은 Draft | Security Operations | [DOI](https://doi.org/10.6028/NIST.SP.800-92) |
| *NIST SP 800-137* | Information Security Continuous Monitoring (ISCM) for Federal Information Systems and Organizations | Final | Security Operations | [DOI](https://doi.org/10.6028/NIST.SP.800-137) |
| *NIST SP 800-34 Rev. 1* | Contingency Planning Guide for Federal Information Systems | Final | Business Continuity · Security Architecture | [DOI](https://doi.org/10.6028/NIST.SP.800-34r1) |
| *NIST SP 800-88 Rev. 2* | Guidelines for Media Sanitization | Final | Asset & Data Security · Physical Security | [DOI](https://doi.org/10.6028/NIST.SP.800-88r2) |
| *NIST SP 800-50 Rev. 1* | Building a Cybersecurity and Privacy Learning Program | Final | Governance, Risk & Compliance | [DOI](https://doi.org/10.6028/NIST.SP.800-50r1) |

### 2.3 암호·신원 표준 (FIPS·SP)

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| *FIPS 197* | Advanced Encryption Standard (AES) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.197-upd1) |
| *FIPS 180-4* | Secure Hash Standard (SHS) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.180-4) |
| *FIPS 202* | SHA-3 Standard | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.202) |
| *FIPS 186-5* | Digital Signature Standard (DSS) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.186-5) |
| *FIPS 203* | Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.203) |
| *FIPS 204* | Module-Lattice-Based Digital Signature Standard (ML-DSA) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.204) |
| *FIPS 205* | Stateless Hash-Based Digital Signature Standard (SLH-DSA) | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.205) |
| *FIPS 140-3* | Security Requirements for Cryptographic Modules | Final | Cryptography | [DOI](https://doi.org/10.6028/NIST.FIPS.140-3) |
| *NIST SP 800-57 Part 1 Rev. 5* | Recommendation for Key Management: Part 1 – General | Final. 개정판 Rev. 6은 Initial Public Draft | Cryptography | [DOI](https://doi.org/10.6028/NIST.SP.800-57pt1r5) |
| *FIPS 199* | Standards for Security Categorization of Federal Information and Information Systems | Final | Asset & Data Security | [DOI](https://doi.org/10.6028/NIST.FIPS.199) |
| *FIPS 201-3* | Personal Identity Verification (PIV) of Federal Employees and Contractors | Final | Physical Security | [DOI](https://doi.org/10.6028/NIST.FIPS.201-3) |

### 2.4 인터넷·웹 규격 (IETF RFC)

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| *RFC 9846* | The Transport Layer Security (TLS) Protocol Version 1.3 (*RFC 8446*·*RFC 5246* 대체) | Standards Track — Proposed Standard | Cryptography · Network Security | [RFC Editor](https://www.rfc-editor.org/rfc/rfc9846) |
| *RFC 5280* | Internet X.509 Public Key Infrastructure Certificate and Certificate Revocation List (CRL) Profile | Standards Track — Proposed Standard | PKI & Identity · Cryptography | [RFC Editor](https://www.rfc-editor.org/rfc/rfc5280) |
| *RFC 6749* | The OAuth 2.0 Authorization Framework | Standards Track — Proposed Standard | PKI & Identity | [RFC Editor](https://www.rfc-editor.org/rfc/rfc6749) |
| *RFC 9700* | Best Current Practice for OAuth 2.0 Security | BCP 240 | PKI & Identity | [RFC Editor](https://www.rfc-editor.org/rfc/rfc9700) |
| *RFC 7519* | JSON Web Token (JWT) | Standards Track — Proposed Standard | PKI & Identity | [RFC Editor](https://www.rfc-editor.org/rfc/rfc7519) |
| *RFC 9110* | HTTP Semantics | Internet Standard (STD 97) | Web & Application Security | [RFC Editor](https://www.rfc-editor.org/rfc/rfc9110) |
| *RFC 6265* | HTTP State Management Mechanism (쿠키) | Standards Track — Proposed Standard. 개정안 rfc6265bis는 Internet-Draft | Web & Application Security · PKI & Identity | [RFC Editor](https://www.rfc-editor.org/rfc/rfc6265) |
| *RFC 6797* | HTTP Strict Transport Security (HSTS) | Standards Track — Proposed Standard | Web & Application Security · Cryptography | [RFC Editor](https://www.rfc-editor.org/rfc/rfc6797) |

### 2.5 이동통신

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | Security architecture and procedures for 5G system | 이 지식베이스의 기준판 | Cryptography · Access Control · Security Architecture | [3GPP](https://www.3gpp.org/dynareport/33501.htm) |

- 5G 규격 전반은 [5G Security References](../../5g-security/references/README.md)에 있다.

### 2.6 위험 목록·지식베이스·점수 체계

| 코드 | 명칭 | 지위 | 주요 인용 하위영역 | 공식 링크 |
|------|------|------|--------------------|-----------|
| OWASP Top 10:2025 | 웹 애플리케이션 보안 위험 목록 | 정식판 | Web & Application Security · Access Control · PKI & Identity | [OWASP](https://top10.owasp.org/2025/) |
| OWASP API Security Top 10 2023 | API 보안 위험 목록 | 정식판 | Web & Application Security · Access Control · PKI & Identity | [OWASP](https://api-security.owasp.org/editions/2023/en/0x00-header/) |
| OWASP ASVS | Application Security Verification Standard | 5.0 안정판(Stable Release) | Web & Application Security · Secure Development | [OWASP](https://asvs.owasp.org/) |
| OWASP WSTG | Web Security Testing Guide | 4.2 안정판(5.0은 개발 중) | Web & Application Security · Secure Development | [OWASP](https://owasp.org/projects/web-security-testing-guide) |
| OWASP Cheat Sheet Series | 주제별 방어 구현 지침 모음 | 지속 갱신 | Web & Application Security · Secure Development · Security Operations | [OWASP](https://cheatsheetseries.owasp.org/) |
| OWASP SAMM | Software Assurance Maturity Model | — | Secure Development | [OWASP](https://owaspsamm.org/) |
| MITRE ATT&CK | 실제 관찰된 공격자 행동의 전술·기법(Tactics and Techniques) 지식베이스 | 지속 갱신 | Threat Modeling · Security Operations · Access Control · PKI & Identity | [MITRE](https://attack.mitre.org/) |
| MITRE CWE | Common Weakness Enumeration (소프트웨어·하드웨어 결함 유형(Weakness Type)) | 지속 갱신 | Secure Development · Web & Application Security | [MITRE](https://cwe.mitre.org/) |
| MITRE CAPEC | Common Attack Pattern Enumeration and Classification (공격 패턴) | 지속 갱신 | Threat Modeling · Web & Application Security | [MITRE](https://capec.mitre.org/) |
| MITRE D3FEND | 사이버 방어 기술·대응 기법과 공격 기법의 관계를 구조화한 대응책 지식 그래프(Countermeasure Knowledge Graph). 대응책을 처방하거나 효과·우선순위를 평가하지 않음 | 지속 갱신 | Security Operations | [MITRE](https://d3fend.mitre.org/) |
| MITRE ATLAS | AI 시스템 대상 공격 전술·기법 지식베이스 | 지속 갱신 | Threat Modeling | [MITRE](https://atlas.mitre.org/) |
| FIRST CVSS v4.0 | Common Vulnerability Scoring System (취약점 심각도) | v4.0 | Threat Modeling | [FIRST](https://www.first.org/cvss/v4.0/) |
| FIRST EPSS | Exploit Prediction Scoring System. 공개된 CVE(Common Vulnerabilities and Exposures)가 앞으로 30일 안에 실제 환경에서(in the wild) 악용될 확률을 0~1로 추정하는 데이터 기반 예측 모델(악용 가능성(Exploitability) 예측). 자산 중요도·잠재 피해·보완 통제(Compensating Control)를 반영한 종합 위험 점수가 아님 | 매일 갱신 | Threat Modeling | [FIRST](https://www.first.org/epss/) |
| CISA KEV | Known Exploited Vulnerabilities Catalog (실제 악용 확인 취약점 목록) | 지속 갱신 | Threat Modeling · Security Operations | [CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| CISA Secure by Design | 제조사 책임 중심의 안전한 설계 원칙 | — | Secure Development · Security Architecture | [CISA](https://www.cisa.gov/securebydesign) |

- 웹·API 위험 항목과 문서의 대응은 [Web & Application Security 1.3 OWASP Top 10:2025와 이 지식베이스](../web-app-security/README.md#13-owasp-top-102025와-이-지식베이스), [1.4 OWASP API Security Top 10 2023과 이 지식베이스](../web-app-security/README.md#14-owasp-api-security-top-10-2023과-이-지식베이스)에 있다.
- AI 보안 프레임워크(OWASP LLM Top 10, AISVS, NIST AI RMF 등)는 [AI Security References](../../ai-security/references/README.md)에 있다.

## 3. 하위영역별 기준 표준

한 하위영역에서만 쓰는 전문 표준(예: PKI의 OAuth·OIDC·W3C 규격, Network의 IPsec·SSH·DNS RFC, Physical의 NFPA 코드)과 각 표준을 어느 문서가 인용하는지는 아래 절에 있다.

| 하위영역 | 기준 표준 절 |
|----------|--------------|
| Cryptography | [2. 기준 표준](../cryptography/README.md#2-기준-표준) |
| PKI & Identity | [3. 기준 표준](../pki-identity/README.md#3-기준-표준) |
| Access Control | [3. 기준 표준](../access-control/README.md#3-기준-표준) |
| Threat Modeling | [3. 기준 표준](../threat-modeling/README.md#3-기준-표준) |
| Security Architecture | [3. 기준 표준](../security-architecture/README.md#3-기준-표준) |
| Secure Development | [3. 기준 표준](../secure-development/README.md#3-기준-표준) |
| Security Operations | [3. 기준 표준](../security-operations/README.md#3-기준-표준) |
| Web & Application Security | [3. 기준 표준](../web-app-security/README.md#3-기준-표준) |
| Governance, Risk & Compliance | [3. 기준 표준](../governance-risk-compliance/README.md#3-기준-표준) |
| Asset & Data Security | [3. 기준 표준](../asset-data-security/README.md#3-기준-표준) |
| Business Continuity | [3. 기준 표준](../business-continuity/README.md#3-기준-표준) |
| Network Security | [3. 기준 표준](../network-security/README.md#3-기준-표준) |
| Physical Security | [3. 기준 표준](../physical-security/README.md#3-기준-표준) |

## 4. 공식 검색 경로

문서별 링크가 바뀌면 아래 공식 목록에서 번호로 찾는다.

- NIST: [CSRC Publications](https://csrc.nist.gov/publications)
- IETF: [RFC Editor](https://www.rfc-editor.org/)
- ISO/IEC: [ISO Online Browsing Platform](https://www.iso.org/obp/ui)
- 3GPP: [Specifications Search](https://www.3gpp.org/specifications-technologies/specifications-search)
- OWASP: [OWASP Projects](https://owasp.org/projects/)
