# Privacy

> 약어: NIST=미국 국립표준기술연구소, NIST IR=NIST 내부·기관 보고서, ISO/IEC=국제표준화기구/국제전기기술위원회, EU=유럽연합, OECD=경제협력개발기구, NIST SP=NIST 특별 간행물, AICPA=미국공인회계사협회

## 1. 개요 (What)

개인정보 보호(Privacy)는 **개인에 관한 정보가 정해진 목적과 범위 안에서, 본인이 예상할 수 있는 방식으로 처리되게 하는 것**이다.
개인정보(Personal Data / Personal Information)는 일반적으로 식별되었거나 식별 가능한 자연인에 관한 정보다. 이름·연락처 같은 직접 식별 정보뿐 아니라 기기 식별자, 위치, 구매 이력, 로그처럼 다른 정보와 결합해 사람을 특정할 수 있는 정보도 포함될 수 있다. 식별 가능성의 판단 기준과 보호 대상은 법마다 다르다. 예를 들어 한국 법은 살아 있는 개인의 정보로 한정하고, 남아공 POPIA는 법인에 관한 정보도 보호 대상에 넣는다.

| 구분 | 정보보안 (Security) | 개인정보 보호 (Privacy) |
|------|--------------------|------------------------|
| 주로 묻는 것 | 권한 없는 접근·변경·중단을 막았는가? | 권한 있는 처리라도 목적·범위·방식이 적절한가? |
| 피해자 | 주로 조직(자산·업무) | 주로 정보 주체(Data Subject, 개인) |
| 대표 위험 | 유출, 변조, 서비스 중단 | 과도한 수집, 목적 외 이용, 추적·프로파일링, 투명성(Transparency) 부족, 본인 권리 무시 |

- 두 영역은 겹치지만 같지 않다. 보안이 완벽해도 필요 이상으로 모으거나 알리지 않은 목적으로 쓰면 개인정보 보호 문제다. 반대로 개인정보 보호는 보안 통제(Security Control, 접근 통제(Access Control)·암호화·로그)가 없으면 지킬 수 없다.
- 이 문서는 원칙, 주요 법의 구조, 처리 주체의 역할, 영향 평가, Privacy by Design, NIST Privacy Framework를 다룬다. 법·규제 전반과 조사는 [Legal, Regulatory & Investigations](legal-regulatory-investigations.md), 데이터 분류(Data Classification)와 수명주기 관리는 [Asset & Data Security](../asset-data-security/README.md)에서 다룬다.
- 법률은 국가와 개정 시점에 따라 다르다. 이 문서는 구조 설명이며 법률 자문을 대신하지 않는다.

## 2. 배경 / 원리 (Why & How)

### 2.1 개인정보 위험은 정상 처리에서도 생긴다

보안 위험은 주로 공격자나 실수에서 나온다. 개인정보 위험은 **조직이 허가된 업무를 하는 중에도** 생긴다.

| 처리 | 정보 주체에게 생길 수 있는 문제 |
|------|-------------------------------|
| 회원 가입에 필요 없는 항목까지 수집 | 유출 시 피해 확대, 본인이 예상하지 못한 정보 보유 |
| 배송용 주소로 마케팅 분석 | 알리지 않은 목적의 이용 |
| 여러 서비스의 이용 기록 결합 | 개인의 행동·성향을 추정하는 프로파일 생성 |
| 탈퇴 후에도 데이터 보관 | 보관 필요가 없는 정보가 계속 위험에 노출 |
| 자동화된 결정(Automated Decision-making)으로 대출 거절 | 이유를 알 수 없고 이의를 제기하기 어려움 |

- NIST는 개인에게 부정적 영향을 줄 수 있는 처리를 **문제 있는 데이터 처리(Problematic Data Action)** 로 설명한다(*NIST IR 8062*에서 출발해 NIST Privacy Framework에 반영). Privacy Framework는 개인정보 위험(Privacy Risk)을 "데이터 처리로 인해 개인이 문제를 겪을 가능성과 그 문제가 생겼을 때의 영향"으로 다룬다. 조직의 자산 손실이 아니라 개인에게 생기는 문제를 중심으로 보므로, 보안 위험 평가(Risk Assessment)만으로는 이 위험이 잡히지 않는다.

### 2.2 개인정보 수명주기

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    C["수집<br>목적·근거·최소화"] --> U["이용<br>목적 안에서"]
    U --> S["제공·위탁<br>계약·통제"]
    U --> K["보관<br>기간·보호"]
    S --> K
    K --> D["파기<br>복구 불가하게"]
```

텍스트 설명: 개인정보는 목적과 법적 근거를 정해 필요한 만큼만 수집하고, 알린 목적 안에서 이용한다. 제3자 제공이나 처리 위탁은 계약과 통제를 붙여 하며, 보관 중에는 정한 기간 동안 보호한다. 보관 목적이 끝나면 복구할 수 없게 파기한다.
단계마다 정보 주체의 권리(열람·정정·삭제 등) 요청이 들어올 수 있고, 보안 통제는 모든 단계에 걸쳐 적용된다. 단계 이름과 구분은 법과 자료마다 다르며, 이 그림은 설명용 모델이다.

## 3. 상세 (Details)

### 3.1 개인정보 보호 원칙

여러 나라 법의 원칙은 *OECD Privacy Guidelines*의 8원칙과 비슷한 뿌리를 가진다. GDPR은 이를 처리 원칙으로 정리했다.

| OECD 원칙 | 뜻 (요약) | GDPR 처리 원칙의 대응 (요약) |
|-----------|----------|---------------------------|
| 수집 제한 (Collection Limitation) | 적법·공정한 수단으로, 필요하면 본인이 알거나 동의한 상태에서 수집 | 적법성·공정성(Fairness)·투명성, 데이터 최소화(Data Minimization) |
| 정보 정확성 (Data Quality) | 목적에 맞고 정확·완전·최신일 것 | 정확성 |
| 목적 명확화 (Purpose Specification) | 수집 때 목적을 밝힘 | 목적 제한(Purpose Limitation) |
| 이용 제한 (Use Limitation) | 밝힌 목적 밖 이용·공개 금지(동의·법적 근거 예외) | 목적 제한 |
| 안전성 확보 (Security Safeguards) | 분실·무단 접근·파괴·변경·공개에 대한 보호 | 무결성(Integrity)·기밀성(Confidentiality) |
| 공개 (Openness) | 처리 방침과 관행을 공개 | 투명성 |
| 개인 참여 (Individual Participation) | 본인 정보의 확인·열람·이의 제기 | 정보 주체의 권리(별도 장) |
| 책임 (Accountability) | 처리 주체가 원칙 준수에 책임 | 책임성 — 준수를 **입증**할 수 있어야 함 |

- GDPR은 여기에 **보관 기간 제한(Storage Limitation)** 을 별도 원칙으로 둔다.
- 대응 관계는 이해를 돕는 정리이며, 두 체계의 원칙이 일대일로 같지는 않다.
- 원칙을 개인정보 관리 프로그램의 점검 틀로 정리한 업계 자료로 GAPP(Generally Accepted Privacy Principles)가 있다. AICPA와 당시 캐나다 공인회계사회(CICA:Canadian Institute of Chartered Accountants, 현재 CPA Canada)가 만든 10개 원칙의 관리·평가 프레임워크로, 조직의 개인정보 정책·절차와 관리 수준을 점검하는 데 쓸 수 있으며 법적 의무나 강제 인증 기준이 아니다. AICPA는 GAPP를 갱신한 Privacy Management Framework를 냈으므로, 현재 AICPA의 프레임워크를 말할 때는 이를 기준으로 하고 GAPP는 이전 프레임워크로 구분한다. 클라우드 적용은 [Cloud Legal & Privacy 5.4 GAPP 원칙](../../cloud-security/posture-compliance/cloud-legal-privacy.md#54-gapp-원칙)에 있다.

### 3.2 처리 주체의 역할

| 역할 (GDPR 용어) | 하는 일 | 한국 개인정보 보호법의 대응 (요약) |
|------------------|--------|-------------------------------|
| 정보 주체 (Data Subject) | 정보가 가리키는 개인 | 정보주체 |
| 컨트롤러 (Controller) | 처리의 목적과 수단을 결정 | 개인정보처리자 (비슷하지만 완전히 같은 법적 개념은 아님) |
| 공동 컨트롤러 (Joint Controller) | 둘 이상이 목적·수단을 함께 결정 | GDPR과 같은 독립된 공동 처리 역할·책임 배분 제도는 없다. 공동 처리 상황은 생길 수 있으며, 각자가 개인정보처리자인지, 제3자 제공인지 위탁인지를 실제 관계로 판단 |
| 프로세서 (Processor) | 컨트롤러를 대신해 처리 | 수탁자 (업무 위탁을 받은 자) |
| 하위 프로세서 (Sub-processor) | 프로세서가 다시 맡긴 프로세서 | 재수탁자 |
| 개인정보 보호책임자 | 처리의 감독·자문 | GDPR의 DPO(Data Protection Officer)는 공공기관, 대규모 정기적·체계적 감시(Regular and Systematic Monitoring), 대규모 특수 범주 정보(Special Categories of Personal Data) 처리 같은 조건에서 지정 의무. 한국은 개인정보처리자에게 개인정보 보호책임자 지정 의무. 두 역할의 요건과 업무는 같지 않다 |

- 역할은 계약서의 이름이 아니라 **실제로 누가 목적과 수단을 정하는가**로 판단한다. 클라우드 사업자는 고객 지시에 따라 저장·백업·전송하면 보통 프로세서지만, 자기의 독립된 목적(광고, 자체 분석 등)으로 데이터를 쓰면 그 처리는 컨트롤러 역할이 문제될 수 있다. "서비스 개선" 같은 이름이 아니라 실제 목적·수단과 독립적 결정 권한으로 판단한다.
- 위탁해도 컨트롤러의 책임은 남는다. 수탁자 선정·계약·관리·감독 의무가 생긴다 → [Risk Treatment 3.8 공유·전가의 함정](../threat-modeling/risk-treatment.md#38-공유전가의-함정)
- 법마다 용어가 다르다. 미국 캘리포니아주 법은 Business·Service Provider·Contractor·Third Party, 남아공 POPIA는 Responsible Party(목적·수단 결정)·Operator(대신 처리)라는 용어를 쓴다. 중국 PIPL의 영문 용어 Personal Information Processor는 처리 목적과 방법을 결정하는 주체로 GDPR의 Controller에 가깝다. GDPR의 Processor와 혼동하지 않는다.

### 3.3 주요 법의 구조

| 법 | 적용 범위 (요약) | 특징 (요약) |
|----|----------------|------------|
| EU GDPR(General Data Protection Regulation) | EU 안 사업장의 활동과 관련된 처리(실제 처리가 EU 밖이어도), EU 밖 사업자가 EU에 있는 정보 주체에게 재화·서비스를 제공하거나 EU 안의 행동을 감시하는 처리. EU에서 접근할 수 있다는 사실만으로는 부족하고 EU를 대상으로 제공하려는 의도가 중요하다 | 처리에 법적 근거 필요, 강한 정보 주체 권리, 고위험 처리의 DPIA, 국외 이전 제한, 위반 유형별로 다른 과징금(일부 위반은 2천만 유로 또는 전 세계 연 매출 4% 중 높은 금액까지) |
| 미국 캘리포니아주 CCPA(California Consumer Privacy Act) — CPRA(California Privacy Rights Act)로 개정 | 캘리포니아 소비자의 개인정보를 처리하는 영리 사업자 중 세 기준(물가 연동되는 연 매출 기준, 연간 10만 명 이상 소비자·가구 정보의 구매·판매·공유, 매출의 50% 이상을 개인정보 판매·공유에서 얻음) 중 하나 이상을 충족하는 사업자 | CPRA는 별도 법이 아니라 CCPA를 개정해 권리·의무를 넓히고 감독기관을 세운 법. 알 권리(Right to Know)·삭제·정정, 판매·공유 거부(Opt-out), 민감 정보 이용 제한(Right to Limit Use of Sensitive Personal Information), 권리 행사에 따른 차별 금지(Non-discrimination), 감독기관 CPPA(California Privacy Protection Agency) |
| 중국 PIPL(Personal Information Protection Law of the People's Republic of China) | 중국 안의 처리, 중국 밖에서 중국 안의 개인에게 상품·서비스를 제공하거나 행동을 분석·평가하는 처리 등 | 민감 정보 처리의 별도 동의(Separate Consent)와 엄격한 보호 조치, 개인정보 보호 영향 평가(Personal Information Protection Impact Assessment), 국외 이전 시 보안 평가(Security Assessment)·인증·표준 계약 같은 경로와 별도 동의·고지(별개 요건). 하위 규정에 일정 유형의 면제·간소화 기준이 있어 모든 이전이 세 절차를 거치는 것은 아니다 |
| 남아공 POPIA(Protection of Personal Information Act) | 남아공에 주소를 둔 Responsible Party의 처리, 남아공 밖의 Responsible Party라도 남아공 안의 처리 수단을 쓰는 처리(단순 통과는 예외) | 적법 처리의 8개 조건(Conditions for Lawful Processing), 살아 있는 자연인과 기존 법인의 정보 모두 보호, 감독기관 Information Regulator |
| 캐나다 PIPEDA(Personal Information Protection and Electronic Documents Act) | 상업 활동에서 처리되는 개인정보에 적용되는 연방 민간 부문 법. 실질적으로 유사하다고 인정된 주 법이 있으면 그 주 안의 민간 활동에는 주 법이 적용될 수 있지만, 연방 규제 사업과 주·국경을 넘는 상업 활동에는 PIPEDA가 계속 적용된다 | 캐나다 표준협회 모델 코드(CSA Model Code for the Protection of Personal Information)에서 온 10개 공정 정보 원칙(책임성, 목적 식별(Identifying Purposes), 동의, 수집 제한, 이용·공개·보유 제한, 정확성, 보호 조치, 개방성, 개인 접근, 준수 이의 제기(Challenging Compliance)), 의미 있는 동의(수집·이용·공개의 성격·목적·결과를 이해할 수 있어야 함), 준수 감독과 민원 조사는 캐나다 개인정보보호위원회(Office of the Privacy Commissioner of Canada) |
| 인도 DPDP Act(Digital Personal Data Protection Act, 2023) | 인도 안에서 디지털 형태로 수집되거나 비디지털로 수집된 뒤 디지털화된 개인정보의 처리, 인도 밖의 처리라도 인도 안의 정보 주체(Data Principal)에게 재화·서비스를 제공하는 활동과 관련된 처리. 개인적·가정적 목적의 처리 등 적용 제외가 있다 | 동의와 법이 정한 특정 정당한 이용(Certain Legitimate Uses — GDPR의 정당한 이익(Legitimate Interests)과 같은 근거가 아님)을 처리 근거로 둠, Data Fiduciary(단독 또는 공동으로 목적·수단 결정)·Data Processor(Data Fiduciary를 대신해 처리) 용어, 감독기관 Data Protection Board of India. 2025년 11월 시행 통지에 따라 조항별로 단계 시행되며 처리 의무의 상당 부분은 2027년 5월 시행 예정 |
| 한국 개인정보 보호법(PIPA:Personal Information Protection Act) | 업무를 목적으로 개인정보파일을 운용하기 위해 개인정보를 처리하는 공공기관·법인·단체·개인 | 수집·이용·제공의 법적 근거(동의 외 근거 포함), 위탁 관리·감독, 가명정보, 개인정보 보호책임자, 국외 이전 요건, 유출 통지·신고, 감독기관 개인정보보호위원회 |

- 미국에는 민간 부문의 개인정보 처리를 전반적으로 규율하는 단일 연방 포괄법이 없고, HIPAA(Health Insurance Portability and Accountability Act, 의료)·GLBA(Gramm-Leach-Bliley Act, 금융)·COPPA(Children's Online Privacy Protection Act, 아동)·FERPA(Family Educational Rights and Privacy Act, 교육 — 미국 연방 교육부가 운영하는 프로그램의 자금을 받는 교육기관이 보유한, 법이 정의한 교육 기록과 학생·보호자의 권리) 같은 분야별 연방법과 여러 주의 개인정보 보호법이 함께 적용된다. 캘리포니아주 법은 대표적인 주법이다.
- 보호 의무는 법에서도, 계약에서도 생긴다. 규제 대상 개인정보는 법이 보호 의무를 정한 데이터다. 예를 들어 HIPAA의 PHI(Protected Health Information)는 대상 기관(Covered Entity)이나 업무 수탁자(Business Associate)가 다루는 개인 식별 가능한 건강 정보 중 법이 정의한 범위로, 전자·비전자 매체를 모두 포함하지만 FERPA가 보호하는 교육 기록, 대상 기관이 고용주로서 보유한 고용 기록 같은 법정 제외가 있다. PII(Personally Identifiable Information)는 개인을 식별하거나 연결할 수 있는 정보를 가리키는 정보보호 용어(*NIST SP 800-122* 등)이며, 법마다 범위와 이름(개인정보, Personal Data)이 다르다. 계약상 보호 데이터는 고객·위탁 계약, 비밀 유지 약정, 카드 브랜드·매입사와의 계약으로 적용되는 *PCI DSS*(Payment Card Industry Data Security Standard) 같은 산업 표준(법률이 아님)이 의무를 만든다. 같은 데이터에 두 의무가 겹칠 수 있어 의무 목록에 근거를 함께 적는다 → [Legal, Regulatory & Investigations 3.5 계약과 산업 표준 요구](legal-regulatory-investigations.md#35-계약과-산업-표준-요구)
- 같은 서비스가 여러 법에 동시에 걸릴 수 있다. 적용 여부는 사업장 위치보다 **누구의 정보를, 어디서, 어떤 목적으로 처리하는가**에 따라 정해지는 경우가 많다.
- 법별 세부 요건(적용 기준, 동의 방식, 과징금 산정)은 현행 법령으로 확인한다.

### 3.4 정보 주체의 권리

| 권리 | 내용 (요약) | 시스템에 필요한 것 |
|------|-----------|------------------|
| 열람 (Access) | 내 정보를 보고 사본을 받음 | 개인별 데이터 위치 파악, 본인 확인(Identity Verification) |
| 정정 (Rectification) | 틀린 정보 수정 | 원본과 사본(분석 DB 등) 동기화 |
| 삭제 (Erasure) | 정보 삭제 요구 (법적 보존(Legal Hold) 의무 등 예외) | 백업·로그·위탁사 포함한 삭제 범위, 예외 판단 |
| 처리 제한·정지 (Restriction) | 처리를 멈추게 함 | 데이터에 처리 정지 표시 |
| 이동 (Portability) | 일정 조건의 정보를 기계가 읽을 수 있는 형식으로 받거나 다른 곳으로 전송. GDPR은 본인이 제공하고 동의·계약을 근거로 자동 처리되는 정보 등으로 한정하고, 한국의 전송요구권도 대상 정보·수령자·적용 대상 개인정보처리자 요건이 있다 | 표준 형식 내보내기 |
| 반대·거부 (Objection / Opt-out) | 특정 처리(마케팅, 판매·공유 등)를 거부 | 동의·거부 상태 관리, 하위 시스템 전파 |
| 자동화된 결정 관련 | 완전히 자동화된 결정이 권리·의무에 중대한 영향을 줄 때 거부·설명·사람의 검토 요구(GDPR, 한국 법 모두 이런 조건과 예외를 둠) | 결정 근거 기록, 사람 검토 경로 |

- 권리의 이름·범위·예외·응답 기한은 법마다 다르다. 위 표는 여러 법에서 보이는 권리의 묶음이며, 이동권·자동화된 결정 관련 권리·판매·공유 거부권은 모든 법에 같은 형태로 있지 않다.
- 처리 주체는 요청자가 본인이나 적법한 대리인(Authorized Agent)인지 적절히 확인한다. 확인이 약하면 권리 요청이 남의 정보를 빼내는 공격 경로가 된다. 반대로 확인 절차가 권리 행사를 과도하게 막거나, 확인을 이유로 불필요한 정보를 더 모으면 안 된다. GDPR도 신원(Identity)에 합리적 의심이 있을 때 추가 정보를 요청할 수 있게 한다.

### 3.5 국외 이전

개인정보를 다른 나라로 보내거나 다른 나라에서 접근하게 할 때는 내보내는 나라의 이전 요건을 확인한다.

| 경로의 예 | 내용 (요약) |
|----------|-----------|
| 적정성 인정 | 이전받는 나라의 보호 수준이 충분하다고 인정된 경우 (GDPR의 적정성 결정 등) |
| 표준 계약 조항 | 감독기관이 정한 계약 조항으로 보호 의무를 계약화 (GDPR의 SCC(Standard Contractual Clauses), 중국의 표준 계약 등) |
| 기업 내부 규칙 | 다국적 그룹 내부 이전을 위한 승인된 규칙 (GDPR의 BCR(Binding Corporate Rules)) |
| 인증 | 법이 인정하는 인증 제도와 요건에 따라 이전 (GDPR 인증, 중국 개인정보 보호 인증 등) |
| 정부 평가 | 일정 조건에서 정부 기관의 보안 평가 (중국 PIPL의 경로 중 하나) |
| 정보 주체 동의·예외 | 본인 동의나 법이 정한 예외 |

- 어떤 경로를 인정하는지, 적용 대상과 추가 보호 조치는 법마다 다르다. 동의만으로 모든 이전 요건이 충족되는 것도 아니다. 중국 PIPL은 이전 경로와 별도 동의를 각각 요구하는 구조이고, 한국 개인정보 보호법은 별도 동의, 법률·조약상 근거, 계약 이행을 위한 일정한 처리 위탁·보관, 인증, 보호 수준이 실질적으로 동등하다는 개인정보보호위원회의 인정 같은 자체 허용 요건을 둔다.
- 무엇이 이전인지도 법마다 기준이 있다. GDPR에 대해 EDPB(European Data Protection Board) 지침은 GDPR이 적용되는 컨트롤러·프로세서가 제3국(Third Country)의 다른 컨트롤러·프로세서에게 개인정보를 공개하거나 이용 가능하게 하는 경우를 이전으로 보며, 같은 컨트롤러 직원이 해외 출장 중 내부 시스템에 접근하는 경우는 이전으로 보지 않는 예를 든다.
- 이전 경로를 갖춰도 수령 국가의 정부 접근 같은 위험은 남을 수 있어, 암호화·키 관리(Key Management) 같은 보완 조치(Supplementary Measures)를 함께 검토한다 → [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](legal-regulatory-investigations.md#34-국경-간-데이터-이전)

### 3.6 영향 평가

새 서비스나 처리 방식을 도입하기 전에 개인정보 위험을 미리 평가한다.

| 이름 | 성격 (요약) |
|------|-----------|
| PIA(Privacy Impact Assessment) | 개인정보 처리의 영향과 위험을 평가하는 일반 개념. 모든 PIA가 같은 표준 절차를 따르지 않으며 조직·국가마다 범위와 절차가 다름 |
| DPIA(Data Protection Impact Assessment) | GDPR이 정한 평가. 처리가 개인의 권리·자유에 높은 위험을 초래할 가능성이 있을 때 처리 전에 수행. 위험을 충분히 줄이지 못하면 감독기관과 사전 협의(Prior Consultation) |
| 개인정보 영향평가 (한국) | 개인정보 보호법에 따른 평가. 일정 기준(정보 주체 수, 민감·고유식별정보 여부, 다른 파일과의 연계 등)에 해당하는 개인정보파일을 운용하는 공공기관에 법정 의무. 민간에는 같은 법정 의무가 일반적으로 없고 자율 PIA로 수행 |
| 개인정보 보호 영향 평가 (중국 PIPL) | 민감 정보 처리, 자동화된 의사결정, 처리 위탁·제공·공개, 국외 제공, 개인의 권리·이익에 중대한 영향을 주는 처리 등 법이 정한 경우에 사전 수행 |

평가에 공통으로 들어가는 실무 구조(법정 필수 항목의 이름을 그대로 옮긴 것은 아님):

| 항목 | 질문 |
|------|------|
| 처리 설명 | 무엇을, 왜, 어떻게, 누구와, 얼마나 오래 처리하는가? |
| 필요성·비례성(Necessity and Proportionality) | 목적에 꼭 필요한 정보와 처리인가? 덜 침해적인 방법은 없는가? |
| 위험 식별 | 정보 주체에게 어떤 문제가 생길 수 있는가? (유출뿐 아니라 목적 외 이용, 추적, 차별) |
| 대응 조치 | 최소화, 가명 처리(Pseudonymization), 접근 통제, 보관 기간 단축, 투명성 강화 |
| 잔여 위험(Residual Risk)과 승인 | 남은 위험은 무엇이고 누가 승인하는가? |

- 개인정보 위협을 체계적으로 찾는 방법으로 LINDDUN이 있다 → [Threat Modeling Methodologies 3.2 LINDDUN](../threat-modeling/threat-modeling-methodologies.md#32-linddun)
- 영향 평가는 한 번 하고 끝나지 않는다. 처리 목적·범위·기술이 바뀌면 다시 본다.

### 3.7 Privacy by Design과 기본 설정

**Privacy by Design**은 개인정보 보호를 나중에 덧붙이지 않고 **설계 단계부터 넣는** 접근이다. GDPR은 이를 "설계·기본 설정에 의한 데이터 보호(Data Protection by Design and by Default)"로 의무화했다.

| 설계 원칙 | 예 |
|----------|-----|
| 수집 최소화 | 생년월일 대신 "성인 여부"만 확인 |
| 기본값 보호 (Privacy by Default) | 공개 범위 기본값을 "나만 보기", 선택 항목은 기본 해제 |
| 목적별 분리 | 마케팅용 데이터와 서비스 운영 데이터를 분리 저장 |
| 보관 기간 자동화 | 기간이 지나면 자동 파기·익명 처리(Anonymization) |
| 투명성 | 수집 시점에 쉬운 말로 목적과 기간 안내 |
| 가명·익명 처리 | 분석에는 식별자를 뺀 데이터 사용 |

- 원래 7가지 기본 원칙으로 제시되었다 → [5.2 Privacy by Design의 7원칙](#52-privacy-by-design의-7원칙)
- 보안 요구사항과 함께 도출하면 개발 비용이 가장 적다 → [Security Requirements](../secure-development/security-requirements.md)

### 3.8 가명 처리, 익명 처리, 개인정보 보호 강화 기술

| 기법 | 내용 | 법적 지위 (일반적) |
|------|------|-------------------|
| 가명 처리 (Pseudonymization) | 추가 정보(대응표·키) 없이는 특정 개인을 알아볼 수 없게 처리하고, 추가 정보는 분리해 보호 | 추가 정보로 다시 식별할 수 있어 **여전히 개인정보**로 본다 (GDPR, 한국 가명정보). 다만 한국 법처럼 가명정보에 일부 권리·통지 규정의 적용을 배제하는 법도 있어, 개인정보라는 것과 모든 규정이 똑같이 적용된다는 것은 다르다 |
| 익명 처리 (Anonymization) | 합리적으로 쓰일 가능성이 있는 수단(시간·비용·기술 고려)으로도 다시 식별할 수 없게 처리 | 해당 법의 익명 처리 기준(GDPR, 한국 개인정보 보호법 등)을 충족하면 적용 대상에서 벗어날 수 있다. 재식별(Re-identification) 가능성이 남으면 익명이 아니다 |
| 토큰화 (Tokenization) | 원래 값을 의미 없는 대체값으로 바꾸고 원래 값은 별도 보관 | 대응 관계가 남아 있으면 가명 처리에 가깝다 |
| 차등 프라이버시 (Differential Privacy) | 개인의 데이터 포함 여부가 분석 결과에 미치는 영향을 수학적으로 제한. 잡음 추가가 대표 방식이지만 잡음만으로 보장되지는 않고, 알고리즘과 파라미터(Privacy Budget ε·δ)가 정의된 조건을 충족해야 한다 | 기법이며 그 자체가 법적 지위를 정하지 않음 |

- 이름만 지운 데이터도 나이·우편번호·성별 같은 준식별자(Quasi-identifier)를 결합하면 다시 식별될 수 있다. 익명 처리 여부는 결합 가능한 다른 데이터까지 고려해 판단한다.
- 가명 처리에 쓴 키·대응표는 별도로 분리해 보호한다 → [Key Management](../cryptography/key-management.md)

### 3.9 개인정보 유출 대응

개인정보 유출은 보안 사고(Security Incident)이면서 개인정보 보호법상 통지·신고 의무가 걸리는 사건이다.

| 확인할 것 | 질문 |
|----------|------|
| 대상 | 어떤 정보가, 몇 명분, 어느 나라 정보 주체의 것인가? |
| 위험 | 정보 주체에게 어떤 피해가 생길 수 있는가? (민감 정보, 인증 정보, 금융 정보 여부) |
| 통지 | 정보 주체에게 무엇을, 언제, 어떻게 알리는가? |
| 신고 | 감독기관에 신고해야 하는가, 기한은? |
| 위탁 관계 | 수탁자에서 났다면 계약상 통지 기한과 책임은? |

- 기한과 요건은 법마다 다르다.
  - GDPR: 정보 주체의 권리·자유에 위험을 초래할 가능성이 있으면 감독기관에 지체 없이, 가능하면 인지 후 72시간 이내 통지한다. 정보 주체 통지는 높은 위험이 예상될 때 별도로 한다.
  - 한국 개인정보 보호법: 유출을 알게 되면 원칙적으로 72시간 이내 정보주체에게 통지한다(긴급한 확산 방지 조치 등 부득이한 사유가 있으면 해소 후 즉시). 1천 명 이상 유출, 민감정보·고유식별정보 유출, 외부의 불법적인 접근에 따른 유출 중 하나에 해당하면 72시간 이내 개인정보보호위원회 또는 전문기관에 신고한다. 통지와 신고는 대상과 조건이 다르다.
  - 침해사고 전반의 신고 의무 → [Legal, Regulatory & Investigations 5.2 침해 신고 의무의 예](legal-regulatory-investigations.md#52-침해-신고-의무의-예)
- 대응 절차는 [Incident Response](../security-operations/incident-response.md)를 따른다.

### 3.10 어디에 쓰이는가

| 영역 | 개인정보 보호 적용 |
|------|------------------|
| Web·개발 | 수집 항목 최소화, 동의·거부 상태 관리, 권리 요청 처리 기능, 로그·분석 도구로의 개인정보 유입 차단 → [Security Requirements](../secure-development/security-requirements.md) |
| Cloud | 사업자와의 처리 위탁 계약, 데이터 저장 지역과 국외 이전, 삭제 요청의 백업·복제본 반영 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 가입자 식별자(SUPI:Subscription Permanent Identifier) 보호, 위치 정보, 단말 추적 방지 → [5G UE & Privacy Security](../../5g-security/security-risks/01-ue-privacy/README.md) |
| AI | 학습 데이터(Training Data)의 개인정보, 모델을 통한 정보 노출, 자동화된 결정의 설명 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| "혹시 쓸지 몰라" 필요 없는 항목까지 수집 | 유출 시 피해 확대, 목적 외 수집 위반 | 항목별 목적·근거 확인, 최소 수집 |
| 개인정보가 디버그 로그·분석 도구로 흘러감 | 통제 밖 사본 증가, 보관 기간 위반 | 로그 마스킹, 수집 단계 필터, 데이터 흐름도(DFD:Data Flow Diagram) |
| 보관 기간을 정하지 않음 | 탈퇴·목적 종료 후에도 보관 | 항목별 보관 기간, 자동 파기 |
| 삭제 요청을 운영 DB에만 반영 | 백업·복제본·위탁사에 남음 | 삭제 범위 정의, 백업 만료 정책, 위탁사 전파 |
| 권리 요청의 본인 확인이 약함 | 남의 정보를 열람 요청으로 빼냄 | 기존 인증 수단 기반 확인, 고위험 요청 추가 확인 |
| 이름만 지우고 익명이라고 판단 | 준식별자 결합으로 재식별 | 재식별 위험 평가, 가명 정보로 관리 |
| 가명 처리 키를 데이터와 같이 보관 | 가명 처리가 무력화 | 키·대응표 분리 보관과 접근 통제 |
| 위탁 후 관리·감독 없음 | 수탁자 사고가 위탁자 책임으로 | 위탁 계약 조항, 정기 점검, 재위탁 통제 |
| 영향 평가를 출시 직전에 형식적으로 | 설계 변경이 불가능해 위험 수용(Risk Acceptance)만 남음 | 설계 단계 평가, 변경 시 재평가 |
| 국외 사업자 도구를 이전 검토 없이 도입 | 국외 이전 요건 위반 | 도입 전 데이터 흐름·이전 경로 검토 |

점검 시 확인할 것: 개인정보 처리 목록(무엇을·왜·근거·보관 기간·제공처·위탁처), 수집 항목의 최소화 근거, 처리 방침의 공개와 실제 처리의 일치, 동의·거부 상태 관리, 권리 요청 처리 절차와 본인 확인, 보관 기간과 파기 기록, 위탁 계약과 수탁자 점검, 국외 이전 경로, 영향 평가 수행과 조치 이행, 가명·익명 처리 기준, 유출 대응 절차와 통지·신고 기준, 개인정보 보호책임자 지정.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 GDPR 처리의 법적 근거

GDPR에서 개인정보 처리는 아래 근거 중 하나 이상이 있어야 적법하다.

| 근거 | 예 |
|------|-----|
| 동의 (Consent) | 마케팅 수신 동의. 자유롭고 구체적이며 충분히 안내받은, 명확한 의사 표시여야 하고 철회할 수 있어야 함(철회 전 처리의 적법성에는 영향 없음) |
| 계약 (Contract) | 주문한 상품 배송을 위한 주소 처리 |
| 법적 의무 (Legal Obligation) | 세법에 따른 거래 기록 보관 |
| 생명에 관한 이익 (Vital Interests) | 응급 상황의 의료 정보 처리 |
| 공익 업무·공적 권한 (Public Task) | 공공기관의 법정 업무 |
| 정당한 이익 (Legitimate Interests) | 부정 거래 탐지. 정보 주체의 이익·권리와 비교 형량(Balancing Test)이 필요 |

- 동의는 여러 근거 중 하나일 뿐이다. 계약 이행에 필요한 처리를 "동의"로 받으면 철회 시 서비스를 할 수 없는 모순이 생긴다.
- 특수 범주 정보(인종·민족, 정치적 견해, 종교·신념, 노동조합 가입, 유전 정보, 개인을 고유하게 식별하기 위해 처리하는 생체 정보, 건강, 성생활·성적 지향)는 위 근거와 함께 별도의 추가 조건을 충족해야 한다. 동의를 근거로 하면 명시적 동의(Explicit Consent)가 필요할 수 있다.
- 한국 개인정보 보호법도 동의 외에 법률상 근거, 계약 이행, 정당한 이익 등 수집·이용·제공의 근거를 따로 정한다. 항목·문언·요건이 GDPR과 같지 않아 그대로 대입하지 않는다.

### 5.2 Privacy by Design의 7원칙

Privacy by Design은 Ann Cavoukian(당시 캐나다 온타리오주 정보·프라이버시 커미셔너)이 7가지 기본 원칙으로 제시했다.

| 원칙 | 뜻 (요약) |
|------|----------|
| 사후 대응이 아닌 사전 예방 (Proactive not Reactive; Preventative not Remedial) | 문제가 생기기 전에 예방 |
| 기본 설정으로서의 프라이버시 (Privacy as the Default Setting) | 사용자가 아무것도 하지 않아도 보호됨 |
| 설계에 내재된 프라이버시 (Privacy Embedded into Design) | 덧붙이지 않고 설계 일부로 |
| 완전한 기능 — 제로섬이 아닌 포지티브섬 (Full Functionality — Positive-Sum, not Zero-Sum) | 보호와 기능을 맞바꾸지 않음 |
| 처음부터 끝까지 보안 — 전 수명주기 보호 (End-to-End Security — Full Lifecycle Protection) | 수집부터 파기까지 보호 |
| 가시성과 투명성 (Visibility and Transparency) | 처리 방식을 확인할 수 있게 |
| 사용자 프라이버시 존중 (Respect for User Privacy) | 사용자 중심 |

- GDPR의 "설계·기본 설정에 의한 데이터 보호"는 이 개념을 법적 의무로 옮긴 것이지만, 7원칙 자체를 조문으로 옮긴 것은 아니다.

### 5.3 NIST Privacy Framework

NIST Privacy Framework는 개인정보 위험을 관리하는 자발적 프레임워크다. 1.0이 정식판이고, NIST CSF 2.0과 구조를 맞춘 1.1은 초안이다. 아래는 1.0 기준이다.

| 기능 (Function) | 다루는 것 (요약) |
|----------------|-----------------|
| Identify-P | 처리 목록·데이터 흐름, 사업 환경, 개인정보 위험 평가 |
| Govern-P | 개인정보 위험 관리(Risk Management)의 정책·역할·책임·감독·위험 관리 전략 |
| Control-P | 개인과 조직이 데이터를 관리할 수 있게 하는 처리 관리(처리 정책, 데이터 관리, 비식별(De-identification)·분리 처리 등) |
| Communicate-P | 처리 방식에 대한 투명성과 소통 |
| Protect-P | 데이터 처리 보호 조치(접근 통제, 인증, 데이터 보안, 보호 기술 등) |

- 표의 설명은 대표 내용의 요약이며 하위 범주 전체가 아니다.
- CSF와 같이 Core·Profile·Implementation Tier 구조를 쓴다. Profile로 현재·목표 상태를 비교하고, Tier는 점수가 아니라 개인정보 위험 관리의 거버넌스·운영 특성을 설명한다 → [Control Frameworks 3.2 NIST CSF 2.0](control-frameworks.md#32-nist-csf-20)
- Privacy Framework는 CSF와 함께 쓸 수 있게 설계되었고, Protect-P는 두 위험이 겹치는 영역을 주로 다룬다. 다만 두 프레임워크가 같은 위험을 다루는 것은 아니다. 적법한 권한으로 처리해도 목적이 불명확하거나 과도하게 수집하면 사이버보안 사고 없이도 개인정보 위험이 생긴다.

### 5.4 NIST 개인정보 공학 목표

*NIST IR 8062*는 개인정보 공학(Privacy Engineering)의 설계 목표를 셋으로 제시한다. 보안의 기밀성·무결성·가용성(Availability)과 일대일로 대응하는 개념이 아니라, 정보보안과 보완적으로 적용하는 별도의 목표다.

| 목표 | 뜻 (요약) | 설계 예 |
|------|----------|--------|
| 예측 가능성 (Predictability) | 개인·운영자·소유자가 처리에 대해 신뢰할 수 있는 예상을 가질 수 있음 | 알린 목적대로만 처리, 변경 시 고지 |
| 관리 가능성 (Manageability) | 정보를 세밀하게 관리(변경·삭제·선택적 공개)할 수 있음 | 항목별 정정·삭제, 동의 범위 관리 |
| 분리 가능성 (Disassociability) | 시스템 운영에 필요한 수준을 넘어 개인이나 기기와 연결되지 않게 처리 | 가명 처리, 집계 통계, 식별자 분리 |

### 5.5 ISO/IEC 27701

*ISO/IEC 27701:2025*는 개인정보 관리체계(PIMS:Privacy Information Management System)를 수립·구현·유지·개선하기 위한 요구사항과 지침을 정한다.

- PII 컨트롤러와 프로세서를 모두 대상으로 한다.
- 2025판은 독립적인 관리체계 표준이다. 이전 판(2019)은 *ISO/IEC 27001*·*ISO/IEC 27002*를 확장하는 구조였다. 2025판도 *ISO/IEC 27001*과 통합해 운영할 수 있지만 27001을 전제로 하지 않는다.
- 인증 심사의 기준으로 쓸 수 있다.
- 유료 표준이라 원문을 옮기지 않는다.

### 5.6 점검 증거

| 영역 | 요청할 증거 | 부족한 신호 |
|------|------------|-------------|
| 처리 목록 | 개인정보 처리 목록, 데이터 흐름도 | 시스템별 보유 항목을 모름 |
| 근거·최소화 | 항목별 목적·법적 근거·필수/선택 구분 | "향후 활용"이 목적 |
| 고지 | 처리 방침, 수집 시 안내 문구, 실제 처리와의 대조 | 방침과 실제가 다름 |
| 권리 | 권리 요청 처리 절차·기록, 본인 확인 방법, 처리 기한 준수 | 요청 기록 없음 |
| 보관·파기 | 보관 기간 표, 파기 기록, 백업 만료 정책 | 기간 없음, 파기 기록 없음 |
| 위탁·제공 | 위탁·제공 목록, 계약 조항, 수탁자 점검 결과 | 계약만 있고 점검 없음 |
| 국외 이전 | 이전 대상·국가·경로 | 해외 SaaS 사용을 모름 |
| 영향 평가 | 평가 보고서, 조치 이행, 재평가 기록 | 출시 후 평가 |
| 가명·익명 | 처리 기준, 재식별 위험 검토, 키 분리 보관 | 이름만 삭제 |
| 유출 대응 | 유출 대응 절차, 통지·신고 기준표, 훈련 기록 | 통지 기한 모름 |

## 관련 문서

- 이전: [Legal, Regulatory & Investigations](legal-regulatory-investigations.md)
- 다음: [Personnel & Third-Party Security](personnel-third-party-security.md)
- 개인정보 위협 모델링: [Threat Modeling Methodologies](../threat-modeling/threat-modeling-methodologies.md)
- 5G 가입자 프라이버시: [5G UE & Privacy Security](../../5g-security/security-risks/01-ue-privacy/README.md)
- 로드맵: [Governance, Risk & Compliance](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *OECD Privacy Guidelines* | 8원칙 |
| GDPR | 처리 원칙, 역할, 법적 근거, 정보 주체 권리, DPIA, 국외 이전, 설계·기본 설정에 의한 보호, 유출 통지 |
| 미국 캘리포니아주 CCPA(CPRA 개정), CPPA 안내 | 적용 기준, 소비자 권리, 사업자 역할 용어 |
| 중국 PIPL | 민감 정보 동의, 영향 평가, 국외 이전 경로 |
| 남아공 POPIA | 적법 처리 조건, 역할 용어 |
| 캐나다 PIPEDA, 인도 *Digital Personal Data Protection Act, 2023*과 시행 통지 | 적용 범위, 원칙·처리 근거, 단계 시행 |
| 미국 HIPAA(PHI 정의)·FERPA, *NIST SP 800-122* | 규제 대상 데이터와 PII 용어 |
| AICPA·CICA, GAPP와 Privacy Management Framework | 개인정보 원칙 프레임워크 |
| 한국 개인정보 보호법 | 역할, 가명정보, 영향평가, 유출 통지·신고 |
| NIST Privacy Framework | 기능 구조, 개인정보 위험 |
| *NIST IR 8062* | 개인정보 공학 목표, 문제 있는 데이터 처리 |
| *ISO/IEC 27701:2025* | 개인정보 관리체계 |
| Ann Cavoukian, *Privacy by Design: The 7 Foundational Principles* | 7원칙 |

- 보안과 개인정보 보호의 비교, 수명주기 그림, 법 비교표, 실수 표는 위 자료를 재구성한 해설이며 법률 자문이 아니다.
