# ISO/IEC 42001 AI Management System

> 약어: AI=Artificial Intelligence, ISO=국제표준화기구, IEC=국제전기기술위원회, NIST=미국 국립표준기술연구소, AIMS=AI Management System, PDCA=Plan-Do-Check-Act, IT=Information Technology

*ISO/IEC 42001*이 **무엇을 요구하는 표준이고, 인증은 무엇을 증명하며, 다른 AI 거버넌스 자료와 어떻게 함께 쓰는지**를 설명하는 문서다. *ISO/IEC* 표준은 유료이므로 이 문서는 **표준의 명칭·역할·공개된 성격**만 다루고 요구사항 원문이나 부속서의 통제 항목을 옮기지 않는다. 틀의 역할 구분은 [AI Governance & Risk 1.2 틀의 역할 구분](README.md#12-틀의-역할-구분)에 있고, 위험 관리 프레임워크는 [NIST AI Risk Management Framework](nist-ai-rmf.md)에 있다.

## 1. 개요 (What)

*ISO/IEC 42001*은 조직이 **AI 관리체계(AIMS:AI Management System)** 를 수립·실행·유지하고 지속적으로 개선하기 위한 요구사항을 정한 국제표준이다. AI를 개발하거나 제공하거나 사용하는 조직이 대상이며, 독립된 인증기관(Certification Body)을 통한 **인증이 가능**하다. 인증은 의무가 아니다.

비유하면 **품질 인증을 받는 공장**이다. 제품 하나가 좋다는 것이 아니라, 좋은 제품을 계속 만들 수 있는 **체계**(책임자, 절차, 점검, 개선)가 있다는 것을 독립 심사로 확인한다. 한 번 인증받았다고 모든 제품이 안전하다는 뜻은 아니며, 체계가 정해진 범위 안에서 운영되고 있다는 뜻이다.

| 질문 | 절 |
|------|:---:|
| 관리체계 표준은 무엇이 다른가? | [2.1](#21-관리체계-표준이란) |
| 다른 AI 거버넌스 자료와 어떻게 다른가? | [2.2](#22-관련-자료와의-관계) |
| 표준은 어떤 구조로 요구하는가? | [3.1](#31-관리체계의-구조) |
| AI에 고유한 요구는 어떤 방향인가? | [3.2](#32-ai-고유-요구의-방향) |
| 인증은 어떻게 진행되고 무엇을 뜻하는가? | [3.4](#34-인증-절차와-그-의미) |
| 흔한 오해는? | [4](#4-보안-관점-security-relevance) |

## 2. 배경 / 원리 (Why & How)

### 2.1 관리체계 표준이란

| 구분 | 설명 |
|------|------|
| 관리체계(Management System) | 조직이 방침을 정하고 목표를 세워 달성하는 데 쓰는 역할·절차·자원·점검·개선의 묶음 |
| 요구사항 표준 | "무엇을 갖춰야 하는가"를 정함. 구체적 기술 통제의 선택은 조직의 위험에 따라 다름 |
| 인증 가능 | 독립 인증기관이 요구사항 충족 여부를 심사해 인증서를 발급할 수 있음 |
| 지속적 개선(Continual Improvement) | 한 번 만들고 끝이 아니라 점검·시정·개선을 반복(PDCA:Plan-Do-Check-Act 관점) |

- 관리체계 표준은 **체계의 존재와 운영**을 요구한다. 특정 모델이 얼마나 정확한지, 특정 공격을 막는지를 직접 보증하지 않는다. 그런 기술 통제는 [AI Security Assessment](../ai-security-assessment/README.md)와 [LLM Security](../llm-security/README.md)·[ML Security](../ml-security/README.md)가 다룬다.
- 일반 정보보안 관리체계(Information Security Management System)와 같은 계열의 구조를 따른다. 일반 통제 프레임워크는 [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), 감사·인증 체계는 [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)에 있다.

### 2.2 관련 자료와의 관계

*ISO/IEC 42001*은 AI 거버넌스 자료 가운데 하나이며 서로 대체하지 않는다. 역할이 다르다.

| 자료 | 역할 | *ISO/IEC 42001*과의 관계 |
|------|------|-----------------------|
| *ISO/IEC 42001* | AI 관리체계 요구사항(인증 가능) | 이 문서의 대상 |
| *ISO/IEC 42006* | *ISO/IEC 42001*에 따른 AI 관리체계 심사·인증을 수행하는 기관의 추가 요구사항 | 조직이 아니라 인증기관이 따르는 표준 |
| *ISO/IEC 23894* | AI 위험 관리 지침 | 관리체계 안에서 위험을 관리하는 방법의 참고 |
| *ISO/IEC 22989* | AI 개념·용어 | 공통 용어 |
| *ISO/IEC 38507* | 조직 통치기구(Governing Body)의 AI 활용 감독 지침 | 관리체계의 경영진·통치기구 관점의 참고 |
| *ISO/IEC 5338* | AI 시스템 수명주기 프로세스(Life Cycle Processes) | 관리체계가 요구하는 바를 개발·운영 프로세스로 연결 |
| *NIST AI RMF 1.0* | 자발적 위험 관리 프레임워크, 자체 인증 제도 없음 | 위험 관리 활동의 틀로 함께 쓸 수 있음 → [NIST AI Risk Management Framework 5.1 비교](nist-ai-rmf.md#51-nist-ai-rmf-isoiec-23894-isoiec-42001의-비교) |
| 법·규제 | 관할·적용 대상·의무 주체가 정해진 법적 의무 | 인증이 법 준수를 자동으로 의미하지 않음 → [AI Regulation Landscape](ai-regulation-landscape.md) |
| OWASP AISVS | 기술 보안 통제(Security Control)의 검증 요구사항 | 인증 범위 밖의 기술 검증에 사용 → [AI Security Verification Standard](../ai-security-assessment/ai-security-verification-standard.md) |

## 3. 상세 (Details)

### 3.1 관리체계의 구조

관리체계 표준은 ISO 경영시스템 표준(Management System Standard)의 조화된 구조(Harmonized Structure)에 맞춘 같은 틀(상위 구조(High-Level Structure))을 공유한다. 이 틀의 구성은 공개된 일반 구조이며, 각 영역의 AI 고유 요구는 표준 원문에서 확인한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["조직 상황<br>범위"] --> B["리더십<br>방침·역할"]
    B --> C["기획<br>위험·목표"]
    C --> D["지원<br>자원·역량"]
    D --> E["운영<br>수명주기 통제"]
    E --> F["성과 평가<br>감사·검토"]
    F --> G["개선<br>시정"]
    G --> A
```

텍스트 설명: 조직 상황(Context of the Organization)과 관리체계의 범위를 정하고, 리더십이 방침과 역할을 세운다. 이어 위험과 목표를 기획하고, 자원·역량을 지원하며, 실제 운영에서 AI 시스템 수명주기를 통제한다. 성과 평가(내부 감사(Internal Audit)·경영 검토(Management Review))로 확인하고 개선하며, 그 결과가 다시 조직 상황과 범위에 반영된다.

| 영역 | 묻는 것 | AI 거버넌스 문서 |
|------|--------|---------------|
| 조직 상황·범위 | 조직이 AI와 어떤 관계인가(개발·제공·사용)? 이해관계자의 요구는? 관리체계의 범위는? | [AI Governance Fundamentals](ai-governance-fundamentals.md) |
| 리더십 | 경영진의 방침, 역할·책임·권한이 정해졌는가? | [AI Governance Fundamentals 3.3 조직 역할과 책임](ai-governance-fundamentals.md#33-조직-역할과-책임) |
| 기획 | AI 위험과 영향을 평가하고 처리 계획과 목표가 있는가? | [AI Risk & Impact Assessment](ai-risk-impact-assessment.md) |
| 지원 | 자원·역량·인식·의사소통·문서화된 정보(Documented Information)가 있는가? | [AI Governance in Practice](ai-governance-in-practice.md) |
| 운영 | 수명주기 전반에서 계획한 통제가 실행되는가? | [LLM Security](../llm-security/README.md), [AI Infrastructure Security](../ai-infrastructure-security/README.md) |
| 성과 평가 | 모니터링·측정·내부 감사·경영 검토가 이루어지는가? | [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) |
| 개선 | 부적합(Nonconformity)과 시정, 지속적 개선이 있는가? | 위 문서 전체 |

### 3.2 AI 고유 요구의 방향

*ISO/IEC 42001*은 일반 관리체계 틀 위에 AI 시스템의 특성을 반영한 요구를 더한다. 요구의 상세 내용은 원문에서 확인하되, 방향은 다음과 같이 이해할 수 있다.

| 방향 | 설명 | 관련 문서 |
|------|------|---------|
| AI 위험의 평가와 처리 | 조직과 AI 시스템의 위험을 식별·평가·처리 | [AI Risk & Impact Assessment](ai-risk-impact-assessment.md), [NIST AI Risk Management Framework](nist-ai-rmf.md) |
| AI 시스템의 영향 평가 | 개인·집단·사회에 미치는 영향을 파악 | [AI Risk & Impact Assessment](ai-risk-impact-assessment.md) |
| 수명주기 전반의 통제 | 설계·개발·검증·배포·운영·폐기 | *ISO/IEC 5338*과 연결 |
| 데이터 관리 | 학습·참조 데이터의 출처·품질·사용 | [AI Data, Privacy & IP Governance](ai-data-privacy-ip-governance.md) |
| 제3자 관리 | 외부 모델·서비스·공급자 | [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md) |
| 투명성과 이해관계자 정보 | 사용자·영향 대상에 대한 정보 제공 | [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) |
| AI 시스템의 책임 있는 사용 | 사용 목적에 맞는 사용과 감독 | [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) |

- 이 표는 표준의 공개된 성격을 바탕으로 이 지식베이스가 정리한 주제별 요약이며, 표준의 공식 조항·통제 분류가 아니고 항목을 옮긴 것도 아니다. 영향 평가의 세부 방법을 모두 이 표준이 규정한다고 읽지 않는다(영향 평가 지침은 별도 표준이 있다). 인증이나 내부 설계에서는 반드시 표준 원문과 조직이 정한 적용 범위로 판단한다.

### 3.3 통제와 적용 범위

- 표준에는 요구사항 본문 외에 AI 관련 **참조 통제 목표(Reference Control Objectives)·통제**와 그 **구현 지침(Implementation Guidance)**이 부속서로 함께 제공된다. 조직은 AI 위험 평가(Risk Assessment)·위험 처리(Risk Treatment), 조직의 요구사항, 적용되는 법적·계약상 요구를 고려해 필요한 통제를 정한다. 참조 통제를 모두 일률적으로 적용해야 하는 것은 아니며, 필요하면 자체 통제를 추가할 수 있다. 어떤 통제를 적용했는지와 제외한 통제의 사유는 **적용성 선언서(Statement of Applicability)** 같은 문서로 설명한다. 통제의 항목은 원문을 구입해 확인한다.
- **적용 범위(Scope)** 가 인증의 핵심이다. 조직 전체 또는 식별 가능한 일부 활동·사업·부서만 범위로 정할 수 있고, 범위는 인증서에 명시된다. 다만 범위는 실제 AI 관련 책임과 운영 경계, 외부 인터페이스를 반영해야 하며, 핵심 활동이나 책임을 임의로 빼기 위한 수단이 아니다.
- 범위를 정할 때는 조직의 **역할**(AI를 개발·제공하는가, 외부 AI를 사용하는가)과 **이해관계자 요구**(고객 계약, 규제)를 근거로 한다.

### 3.4 인증 절차와 그 의미

| 단계 | 내용 |
|------|------|
| 1. 범위·역할 정의 | 관리체계 범위, 적용 가능한 통제 |
| 2. 갭 분석(준비 활동) | 현재 체계와 요구사항의 차이 파악. 인증기관이 요구하는 독립된 공식 단계가 아니라 인증 준비 과정 |
| 3. 구축·운영 | 방침·역할·절차·통제를 정하고 일정 기간 운영해 증거 축적 |
| 4. 내부 감사·경영 검토 | 인증 심사(Certification Audit) 전 스스로 점검하고 경영진이 검토 |
| 5. 인증 심사 | 독립 인증기관의 심사(문서 검토와 현장·운영 확인) |
| 6. 인증서 발급 | 범위·표준이 명시된 인증서 |
| 7. 사후·갱신 심사(Surveillance and Recertification Audits) | 정해진 주기에 따른 유지 확인과 재인증 |

- 인증 심사를 수행하는 기관에 대한 추가 요구사항은 *ISO/IEC 42006*에 따로 있다. **인증(Certification)** 은 인증기관이 조직의 관리체계가 요구사항에 적합한지 평가해 인증서를 발급하는 활동이고, **인정(Accreditation)** 은 인정기관(Accreditation Body)이 인증기관의 역량·공정성·운영 체계를 평가하는 활동이다. 인증기관이 인정을 받았는지, 인정 범위에 해당 표준이 포함되는지를 확인하는 것은 인증의 신뢰성을 따질 때 중요하다. 다만 모든 국가·상황에서 인정이 법적으로 필수 조건이라고 일반화하지 않는다.
- **인증이 증명하는 것**: 정해진 범위에서 관리체계가 표준의 요구사항을 충족하고 운영되고 있다는 독립 심사 의견.
- **인증이 증명하지 않는 것**: 개별 AI 시스템이 안전하거나 정확하다는 보증, 범위 밖 시스템의 상태, 법적 의무의 충족, 사고가 없을 것이라는 약속.
- 인증은 의무가 아니다. 법이 인증을 직접 요구하지 않아도 고객·조달 요건으로 요구되는 경우가 있어 관할·계약에 따라 다르다.

### 3.5 정보보안 관리체계와의 통합

관리체계 표준들은 구조가 비슷해 문서화된 정보, 내부 감사, 경영 검토, 시정 조치(Corrective Action)를 **공통 프로세스로 통합**할 수 있다. AI 시스템이 정보보안 관리체계 범위의 정보 자산을 다루는 조직은 두 체계를 따로 운영하기보다 연결하는 편이 중복을 줄인다. 다만 각 표준의 적용 범위와 고유 요구사항은 별도로 충족해야 하고, 두 표준의 요구사항과 통제는 서로 다르므로 한쪽의 인증이 다른 쪽의 요구를 자동으로 충족하지 않는다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 인증을 법 준수나 안전 보증으로 오해 | 법적·기술적 위험이 방치됨 | 인증은 관리체계에 대한 독립 심사 의견이며, 법적 의무와 기술 검증은 따로 확인 |
| 범위를 좁게 잡고 조직 전체가 인증된 것처럼 홍보 | 이해관계자 오인 | 인증서의 범위를 정확히 표시하고 범위 밖 시스템의 위험을 별도로 관리 |
| 문서만 만들고 운영 증거가 없음 | 심사에서 부적합, 실제 통제 부재 | 일정 기간 운영해 기록·증거 축적, 내부 감사 |
| 적용하지 않는 통제의 사유를 남기지 않음 | 심사·감사에서 근거 부족 | 위험 평가 결과와 연결해 적용·미적용 사유 문서화 |
| 인증기관의 자격·인정을 확인하지 않음 | 인증의 신뢰성 저하 | *ISO/IEC 42006* 요구와 인정 여부 확인 |
| 관리체계 표준과 기술 보안 검증을 혼동 | 모델·인프라의 취약점(Vulnerability) 점검 누락 | AISVS·시험·레드팀(Red Teaming)을 병행 |
| 한 번 인증받고 방치 | 모델·데이터·용도 변경 후 체계 부실 | 변경 관리(Change Management)와 재평가 계기를 관리체계에 연결, 사후·갱신 심사 대비 |
| 정보보안 관리체계와 중복·충돌 운영 | 비효율과 불일치 | 공통 프로세스를 통합하되 요구사항을 별도로 대응 |

**어디에 쓰이는가**

- 조직 AI 거버넌스 체계 구축의 골격 → [AI Governance Fundamentals](ai-governance-fundamentals.md).
- 고객·조달 요건 대응: AI 제공 조직이 관리체계 인증을 근거로 신뢰를 설명하는 경우가 있다. 법적 의무 충족과는 별도로 다룬다.
- 보안 검증과의 분업: 관리체계는 체계를, [AI Security Assessment](../ai-security-assessment/README.md)는 기술 통제와 시험을 확인한다.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 인증 준비 시 확인할 증거 예(가상)

| 영역 | 증거 |
|------|------|
| 범위 | 관리체계 범위 문서, 조직·역할 정의, 이해관계자와 요구 목록 |
| 리더십 | 승인된 AI 방침, 역할·권한 정의, 경영진 검토 기록 |
| 기획 | 위험 평가·처리 계획, 영향 평가 결과, 목표와 달성 계획 |
| 지원 | 역량 기록, 교육, 문서 관리 |
| 운영 | AI 시스템 수명주기 기록(설계·검증·배포·변경), 데이터 관리, 제3자 평가 |
| 성과 평가 | 모니터링·측정 결과, 내부 감사 보고, 경영 검토 회의록 |
| 개선 | 부적합·시정 조치 이력 |
| 통제 적용 | 적용 가능한 통제와 적용·미적용 사유 |

### 5.2 점검 질문

| 영역 | 질문 |
|------|------|
| 범위 | 인증·평가 범위가 명확하고 조직의 역할과 이해관계자 요구에 근거하는가? |
| 방침 | AI 방침이 경영진 승인을 받고 역할·권한이 정의되어 있는가? |
| 위험 | AI 위험과 영향이 평가·처리되고 통제의 적용·미적용 사유가 남는가? |
| 운영 | 수명주기 통제가 일정 기간 운영된 증거가 있는가? |
| 감사 | 내부 감사와 경영 검토가 인증 심사 전에 수행되는가? |
| 인증기관 | 인증기관의 자격과 인정을 확인했는가? |
| 오해 방지 | 인증을 법 준수·개별 시스템 안전의 보증처럼 표현하지 않는가? |
| 통합 | 정보보안 관리체계와 공통 프로세스를 통합하되 요구사항을 따로 대응하는가? |

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *ISO/IEC 42001* | 이 문서의 대상(유료 표준, 명칭·역할만 인용) |
| *ISO/IEC 42006* | 인증기관 요구사항(유료 표준) |
| *ISO/IEC 23894*, *ISO/IEC 22989*, *ISO/IEC 38507*, *ISO/IEC 5338* | 관련 자료의 역할(유료 표준은 명칭·역할만 인용) |
| *NIST AI RMF 1.0* | 함께 쓸 수 있는 위험 관리 프레임워크 |

## 관련 문서

- 상위: [AI Governance & Risk](README.md)
- 이전: [NIST AI Risk Management Framework](nist-ai-rmf.md)
- 다음: [AI Regulation Landscape](ai-regulation-landscape.md)
- 일반 거버넌스: [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)
- 기술 검증: [AI Security Assessment](../ai-security-assessment/README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *ISO/IEC 42001* | 관리체계 표준의 성격, 인증 가능성(공개된 개요와 일반 관리체계 구조만) |
| *ISO/IEC 42006*, *ISO/IEC 23894*, *ISO/IEC 22989*, *ISO/IEC 38507*, *ISO/IEC 5338* | 관련 자료의 명칭과 역할 |
| *NIST AI RMF 1.0* | 비교 대상 |
| 관리체계 표준과 인증에 관한 일반 자료 | 관리체계 구조, 인증 절차, 인증이 증명하는 범위 |

- 관리체계 구조 그림, 영역별 질문과 문서 연결, AI 고유 요구의 방향 표, 인증 절차 표, 증거 예, 점검 질문은 위 자료와 일반 개념 설명을 바탕으로 이 지식베이스가 재구성한 해설이다. 표준의 요구사항·통제 항목 원문은 옮기지 않았다.
