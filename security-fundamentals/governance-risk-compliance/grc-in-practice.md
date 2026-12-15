# Governance, Risk & Compliance in Practice

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, 3GPP=3세대 이동통신 표준화 기구, GSMA=세계이동통신사업자협회, EU=유럽연합

## 1. 개요 (What)

이 문서는 앞의 아홉 문서에서 다룬 거버넌스·위험·컴플라이언스를 **Web·Cloud·5G·AI 환경에 적용하는 방법**과, 그 체계가 실제로 돌아가는지 **점검하는 방법**을 정리한다. 새로운 개념보다 앞 문서들을 잇는 지도 역할을 한다.

| 질문 | 문서 |
|------|------|
| 누가 결정하고 누가 책임지는가? | [Security Governance Fundamentals](security-governance-fundamentals.md) |
| 무엇을 지키기로 약속했는가? | [Security Policy Framework](security-policy-framework.md) |
| 어떤 틀로 통제하는가? | [Control Frameworks](control-frameworks.md) |
| 감수할 위험을 어떻게 정하고 보고하는가? | [Risk Management Program](risk-management-program.md) |
| 밖에서 무엇을 요구하는가? | [Legal, Regulatory & Investigations](legal-regulatory-investigations.md) |
| 개인정보는 무엇이 다른가? | [Privacy](privacy.md) |
| 사람과 외부 조직을 어떻게 통제하는가? | [Personnel & Third-Party Security](personnel-third-party-security.md) |
| 구성원의 행동을 어떻게 바꾸는가? | [Security Awareness & Training](security-awareness-training.md) |
| 지켜지는지 어떻게 확인하고 증명하는가? | [Compliance & Audit](compliance-audit.md) |

이 문서는 네 가지를 다룬다.
- 영역별 적용 ([3.1 Web·애플리케이션](#31-web애플리케이션)부터 [3.4 AI](#34-ai)까지)
- GRC(Governance, Risk & Compliance) 도구와 자동화의 역할과 한계 ([3.5 GRC 도구와 자동화](#35-grc-도구와-자동화))
- 성숙도 평가 ([3.6 성숙도 평가](#36-성숙도-평가))
- 점검 절차와 결과 정리 ([3.7 점검 절차](#37-점검-절차))

이 문서는 법률 자문을 대신하지 않는다. 법의 적용 여부와 세부 요건은 해당 국가의 현행 법령으로 확인한다.

## 2. 배경 / 원리 (Why & How)

### 2.1 공통 뼈대, 다른 무게

방향 → 기준 → 의무 → 통제 → 확인의 순환은 영역과 관계없이 같다. 달라지는 것은 **누가 책임을 나눠 갖는지, 어떤 외부 의무가 걸리는지, 무엇을 증거로 내놓는지**다.

| 구분 | Web·애플리케이션 | Cloud | 5G | AI |
|------|-----------------|-------|----|----|
| 책임 분담의 특징 | 개발·운영·사업 부서가 함께 책임, 외주 개발(맡겨도 발주 조직의 위험 관리 책임은 남음) | 사업자와 고객의 공동 책임(서비스 유형·구성에 따라 경계가 다름) | 통신 사업자, 장비 공급자, 유지보수 업체, 사업자 간 연결 상대 | 모델 개발·제공자, AI 서비스 제공자, 도입·이용 조직 등. 한 조직이 여러 역할을 겸할 수 있고 실제 책임은 제공 방식·데이터 처리·운영·적용 법령에 따라 정해짐 |
| 대표 외부 의무 | 개인정보 보호법, 결제 카드 산업 표준(법률이 아니라 결제 생태계의 표준·검증 체계), 고객 계약 | 고객 계약, 개인정보 국외 이전, 공공기관 이용 시 해당 공공 부문 보안 인증(국내는 CSAP(Cloud Security Assurance Program) 등) | 통신 관련 법·규제, 망 보안 요구, 장비 보안 보증(Network Equipment Security Assurance) | AI 관련 법(적용 대상과 조건을 구분), 개인정보 보호법, 저작권·라이선스 |
| 대표 증거 | 보안 요구사항(Security Requirements)·시험 기록, 개인정보 처리 기록(Records of Processing Activities) | 사업자 인증서·보증 보고서(Assurance Report), 고객 책임 통제 기록 | 장비 보안 평가 결과, 운영 보안 기록 | 모델·데이터 출처와 버전, 평가·레드팀(Red Teaming) 결과, 배포 승인·변경 이력, 사람의 감독 기록, 운영 중 성능·오류 모니터링, 위험 평가(Risk Assessment), 관리체계 인증(개별 모델 시험 결과를 대체하지 않음) |
| 흔한 빈틈 | 개발 보안 예외가 위험 수용(Risk Acceptance) 없이 쌓임 | 사업자 인증을 고객 통제로 착각 | 장비 평가를 운영 보안으로 착각 | AI 도입이 기존 위험·개인정보 절차를 거치지 않음(승인되지 않은 AI 사용, 민감 데이터 입력) |
| 공급망(Supply Chain)·집중 위험(Concentration Risk) | 오픈소스 라이브러리, CI/CD(Continuous Integration/Continuous Delivery) 도구, 패키지 저장소, 개발 외주 | 특정 사업자·지역·하위 서비스 조직·관리 도구 의존 | 특정 장비 제조사·핵심 부품·소프트웨어 공급자·유지보수 업체 집중 | 특정 모델·API 사업자, 모델 호스팅, 학습 데이터(Training Data), 추론(Inference) 인프라 의존 |

- 위 표는 경향이다. 영역은 겹친다. AI 서비스는 Web API(Application Programming Interface)와 클라우드 위에서 돌고, 5G 코어는 가상화·클라우드 기반으로 배포되기도 한다. 실제 배포 구조에 따라 함께 볼 의무와 통제가 정해진다.
- 공급자를 여러 곳 두어도 그들이 같은 클라우드·부품·소프트웨어·지역에 의존하면 집중 위험은 남는다 → [Personnel & Third-Party Security 3.8 지속 모니터링과 종료](personnel-third-party-security.md#38-지속-모니터링과-종료)
- "법이 있다"와 "우리 조직에 그 의무가 적용된다"는 다르다. 의무 목록에는 출처, 적용 대상 조직·서비스, 적용 조건, 의무 내용, 담당 부서, 준수 증거, 미준수 시 영향, 재검토 주기를 함께 둔다.

### 2.2 하나의 통제, 여러 의무

조직은 보통 여러 의무를 동시에 받는다. 의무마다 통제를 따로 만들면 일이 늘고 증거가 어긋난다. 그래서 **내부 통제 목록 하나에 의무를 연결**하는 방식이 실무의 기본이다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    L["법·규제"] --> C["내부 통제<br>예: 퇴사자 계정 회수"]
    K["고객 계약"] --> C
    S["인증 기준"] --> C
    C --> E["증거 하나<br>회수 기록·대조 결과"]
    E --> A1["내부 감사"]
    E --> A2["인증 심사"]
    E --> A3["고객 질문서"]
```

텍스트 설명: 법·규제, 고객 계약, 인증 기준이 각각 계정 관리를 요구하면, 조직은 퇴사자 계정 회수라는 내부 통제 하나에 세 의무를 연결한다. 통제를 운영하며 남긴 회수 기록과 인사 기록 대조 결과가 내부 감사(Internal Audit), 인증 심사, 고객 질문서에 함께 쓰인다. 이 그림은 설명용 모델이다.
- 하나의 증거를 여러 평가에 낼 수 있다는 것과, 그 증거가 각 평가의 요구를 충족한다는 것은 다르다. 매핑은 대응 관계일 뿐 동등성이 아니며, 평가마다 범위·기간·표본·증거 형식과 상세도가 다를 수 있어 차이를 따로 관리한다 → [Control Frameworks 3.6 프레임워크 매핑과 선택](control-frameworks.md#36-프레임워크-매핑과-선택)

- 신규 서비스·기술 도입, 조직·공급자 변경, 데이터 처리 방식 변경, 법률·계약 변경이 생기면 기존 위험 평가·통제 매핑(Control Mapping)·증거 요구의 영향을 검토하고 필요하면 다시 평가한다.

## 3. 상세 (Details)

### 3.1 Web·애플리케이션

| 활동 | 적용 |
|------|------|
| 거버넌스 | 서비스별 책임자(데이터·시스템 소유자) 지정, 개발 보안 예외의 승인권자 → [Security Governance Fundamentals 3.2 역할과 책임](security-governance-fundamentals.md#32-역할과-책임) |
| 정책·기준 | 개발 보안 정책, 보안 요구사항 기준, 배포 전 보안 게이트(Security Gate) → [Security Requirements](../secure-development/security-requirements.md) |
| 위험 | 신규 기능의 위협 모델링(Threat Modeling) 결과를 위험 등록부(Risk Register)로 연결, 미해결 취약점(Vulnerability)의 위험 수용 → [Risk Treatment](../threat-modeling/risk-treatment.md) |
| 외부 의무 | 개인정보 처리(수집 최소화, 권리 요청 기능), 카드 결제 환경의 산업 표준, 고객 계약의 보안 요구 → [Privacy 3.4 정보 주체의 권리](privacy.md#34-정보-주체의-권리) |
| 사람·제3자 | 외주 개발사의 저장소·배포 권한, 계약 종료 시 비밀 값 교체, 개발자 교육 → [Personnel & Third-Party Security 3.9 어디에 쓰이는가](personnel-third-party-security.md#39-어디에-쓰이는가) |
| 확인 | 개발 보안 활동의 증거(리뷰·시험 기록), 배포 파이프라인 설정의 지속적 점검 |

- 개발 보안 예외가 위험 수용 없이 쌓이는 것이 흔한 빈틈이다. 예외에는 기한과 승인자를 두고, 만료된 예외를 정기적으로 본다 → [Security Policy Framework](security-policy-framework.md)

### 3.2 Cloud

| 활동 | 적용 |
|------|------|
| 거버넌스 | 클라우드 계정·구독의 소유자 지정, 신규 서비스 도입 승인 절차 |
| 정책·기준 | 클라우드 보안 기준선(Security Baseline, 설정 기준), 데이터 위치·암호화·키 관리(Key Management) 기준 → [Security Policy Framework 5.2 기준선의 출처](security-policy-framework.md#52-기준선의-출처) |
| 위험 | 사업자 의존·집중 위험, 공동 책임 경계의 빈틈 |
| 외부 의무 | 개인정보 국외 이전, 고객 계약의 데이터 위치 조건, 공공 부문 인증 → [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](legal-regulatory-investigations.md#34-국경-간-데이터-이전) |
| 사람·제3자 | 사업자 실사(Due Diligence, 인증 범위, 보증 보고서의 예외와 고객 책임 통제), SaaS(Software as a Service) 도입 평가 |
| 확인 | 사업자 보고서로 물려받는 통제 확인, 고객 책임 통제의 자체 평가, 설정의 지속적 점검 |

- **사업자의 인증·보증 보고서는 고객의 실제 설정을 대신 보증하지 않는다.** 보고서는 그 범위와 전제조건에 따라 사업자 통제와, 고객이 갖춰야 할 보완 통제(CUEC:Complementary User Entity Controls)나 하위 서비스 조직의 통제 포함 여부를 설명한다. 고객이 맡은 계정·권한·데이터·서비스 설정 통제는 고객이 운영하고 증명한다. 공통 통제의 상속(Common Control Inheritance)은 서비스 범위, 책임 분담, 고객 측 보완 통제의 이행을 확인한 뒤 인정한다 → [Control Frameworks 3.3 NIST SP 800-53 Rev. 5](control-frameworks.md#33-nist-sp-800-53-rev-5)
- 클라우드 고유의 컴플라이언스(설정 점검, 국내 클라우드 보안 인증, 클라우드 보안 통제(Security Control) 표준) → [Cloud Security](../../cloud-security/README.md)

### 3.3 5G

| 활동 | 적용 |
|------|------|
| 거버넌스 | 망 기능(NF:Network Function)·관리망·사업자 간 연결의 책임자 지정, 공급자 다변화 같은 전략적 결정의 이사회·경영진 보고 |
| 정책·기준 | 망 보안 기준(관리 접근, 구성 변경, 사업자 간 연결 정책), 원격 유지보수 정책 |
| 위험 | 가용성(Availability)·서비스 연속성의 높은 비중(기밀성(Confidentiality)·무결성(Integrity)·개인정보 위험도 함께), 장비 공급자 집중 위험, 사업자 간 연결 위험 |
| 법 집행 협조 | 감청·통신자료 제공 같은 협조는 보안 통제가 아니라 법률이 정한 권한·요건·절차에 따른 법적 의무. 요청의 적법성 확인, 처리 권한자, 기록을 절차로 관리하며, 운영자의 임의 접근이나 상시 감청 권한을 뜻하지 않음 |
| 외부 의무 | 통신 관련 법·규제의 망 보안·사고 보고 요구(사업자 유형·서비스·사고 유형에 따라 적용 법령, 신고 대상·기한이 달라 구체 법령별로 매핑), 통신 내용의 비밀 보호, 가입자·이용자 정보 보호(개인정보 보호법과 통신 관련 법) → [Legal, Regulatory & Investigations](legal-regulatory-investigations.md) |
| 사람·제3자 | 공급자 원격 유지보수 접근(개인별 계정, 승인·시간 제한, 세션 기록(Session Recording)), 장비 보안 보증 결과의 범위·버전·구성 확인 → [Personnel & Third-Party Security](personnel-third-party-security.md) |
| 확인 | 관리체계 인증, 장비 보안 평가 결과의 확인, 운영 보안 기록 |

- GSMA NESAS(Network Equipment Security Assurance Scheme)는 제조사의 개발·생산 프로세스 평가와, 3GPP SCAS(Security Assurance Specification) 기반 시험을 쓰는 제품 평가로 구성된 보증 체계이며 제조사나 장비를 인증하는 제도가 아니다. 통신사업자의 망 구성·접근 통제(Access Control)·운영·사고 대응(Incident Response) 같은 실제 운영 보안도 대신 평가하지 않으므로, 평가받은 장비를 써도 운영 통제와 그 증거는 따로 필요하다 → [Compliance & Audit 3.8 어디에 쓰이는가](compliance-audit.md#38-어디에-쓰이는가)
- 5G 표준의 보안 요구는 *3GPP TS 33.501 V19.7.0 (Release 19)* 를 기준으로 인용한다 → [5G Security](../../5g-security/README.md)

### 3.4 AI

| 활동 | 적용 |
|------|------|
| 거버넌스 | AI 도입·사용의 승인 체계(목적·데이터 민감도·영향·외부 의존에 따른 승인 수준), 모델·서비스·데이터별 책임자 지정, 고위험 용도는 위임 권한과 법적 요건에 따른 상위 의사결정 |
| 정책·기준 | 생성형 AI(Generative AI) 사용 정책(입력 정보 제한, 출력 검증), AI 개발·조달 기준 → [Security Awareness & Training 3.6 주기적 내용 갱신](security-awareness-training.md#36-주기적-내용-갱신) |
| 위험 | AI 위험은 시스템·모델·데이터·사용 맥락별로 식별·평가하고, 결과를 전사 위험 등록부(Enterprise Risk Register)와 경영 위험 관리(ERM:Enterprise Risk Management) 보고에 연결. AI 고유의 위험·통제·평가 증거는 따로 추적 → [Risk Management Program 3.4 경영 위험 관리(ERM)와의 연결](risk-management-program.md#34-경영-위험-관리erm와의-연결) |
| 외부 의무 | AI 관련 법(예: 한국 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」은 AI 사업자, 고영향 AI, 생성형 AI 등 대상과 조건에 따라 의무가 다르며, AI 사업자의 의무와 AI를 도입해 쓰는 조직의 의무를 같다고 보지 않음), 개인정보 보호법(학습·입력·출력 데이터의 처리, 국외 이전, 자동화된 결정), 저작권·라이선스 → [Privacy 3.6 영향 평가](privacy.md#36-영향-평가) |
| 사람·제3자 | 외부 모델·API 사업자의 데이터 조건(입력·출력 보관, 학습 사용, 재위탁, 국외 처리, 로그·지원 인력 접근, 삭제, 사고 통지), 데이터 라벨링 외주 통제 |
| 확인 | AI 관리체계 인증, 모델·데이터 기록과 위험 평가를 증거로 관리 |

- AI 관리체계 인증(*ISO/IEC 42001*)은 독립 인증기관이 조직의 AI 관리체계가 표준 요구에 맞는지 평가하는 것이며, 특정 AI 모델·제품의 안전성·공정성(Fairness)·보안성·정확성 전체를 보증하는 제품 인증이 아니다.
- AI 위험 관리 프레임워크와 규제의 상세 → [AI Security](../../ai-security/README.md)

### 3.5 GRC 도구와 자동화

GRC 도구는 의무·통제·위험·증거·발견사항을 **한 곳에서 연결해 관리**하는 소프트웨어다. 스프레드시트로 시작한 관리가 커지면 도구를 쓰게 된다.

| 기능 | 하는 일 | 한계 |
|------|--------|------|
| 의무·통제 목록 | 의무와 내부 통제의 매핑, 소유자 지정 | 매핑의 정확성은 사람이 검토 |
| 위험 등록부 | 위험 기록, 처리 계획, 수용 승인 추적 | 위험 평가의 질은 입력에 달림 |
| 증거 수집 | 시스템 연동으로 설정·기록 자동 수집 | 연동 밖 자산·수동 통제는 못 봄 |
| 지속적 점검 | 설정·적용률의 자동 점검, 경보 | 규칙이 틀리면 결과도 틀림 |
| 발견사항·예외 추적 | 담당자·기한·상태 관리, 만료 알림, 연장 사유·재승인자·연장 횟수·잔여 위험(Residual Risk)·보완 통제 기록 | 기한 연장이 반복돼도 도구는 막지 않음 |
| 보고 | 대시보드, 경영진·감사 보고서 | 숫자가 해석을 대신하지 않음. 지표의 분모·집계 기준·기간·누락 범위를 함께 봄 |
| 제3자 관리 | 공급자 목록·등급, 질문서 발송·회수 | 질문서 답변의 검증은 사람 몫. 인증·보증 보고서, 계약상 감사권, 사고 이력, 재위탁 구조와 교차 확인 |

- **도구는 체계를 만들지 않는다.** 책임자, 위험 성향(Risk Appetite), 승인 권한이 정해지지 않은 조직에 도구를 들이면 빈 칸이 많은 데이터베이스가 된다. 체계를 먼저 정하고 도구로 옮긴다.
- **자동화하기 좋은 것과 사람이 판단할 것을 나눈다.**

| 자동화하기 좋은 일 | 사람이 판단할 일 |
|------------------|----------------|
| 기술 통제 설정의 수집·점검 | 위험 수용, 예외 승인 |
| 증거 수집과 보관, 만료 알림 | 통제 설계가 위험에 맞는지 |
| 매핑표의 변경 영향 표시 | 매핑이 실제로 같은 요구를 충족하는지 |
| 지표 집계 | 지표의 해석과 경영진 보고의 결론 |
| 질문서 발송·회수 | 공급자 답변의 검증과 등급 결정 |

- 둘은 완전히 나뉘지 않는다. 위험 수용은 사람이 결정하지만 도구가 수용 권한자 확인, 위험 수준별 승인 경로, 보완 통제 입력 요구, 만료 알림, 재평가 이력을 지원할 수 있다. 반대로 자동 점검 결과도 사람이 표본 확인하고 통제 목적과 맞는지 판단한다. 최종 감사 결론은 책임 있는 담당자가 검토·승인한다.

- 정책을 기계가 평가할 수 있는 규칙으로 표현하는 방식(Policy as Code)은 정책과 실제의 차이를 줄인다. 효과를 내려면 배포 파이프라인, 클라우드 자원 생성, 운영 중 모니터링 같은 집행 지점(Policy Enforcement Point)에 연결해야 한다. 모든 위반을 차단할 필요는 없고, 위험도와 가용성 영향에 따라 차단·경고·승인 요청·사후 시정을 나눈다. 정책 코드 자체의 정확성·시험·변경·예외도 관리한다 → [Security Policy Framework 3.4 정책과 실제의 차이 줄이기](security-policy-framework.md#34-정책과-실제의-차이-줄이기)
- 자동 수집한 증거도 감사인은 수집 범위와 완전성을 확인한다. 도구가 보지 않는 자산과 통제를 목록으로 둔다 → [Compliance & Audit 3.5 지속적 모니터링](compliance-audit.md#35-지속적-모니터링)
- GRC 도구에는 위험·취약점·발견사항·개인정보 처리 내역이 모인다. 그 자체가 공격자에게 가치 있는 지도이므로 다른 핵심 시스템과 같은 수준으로 보호한다. 예: 역할 기반 최소 권한(Least Privilege), 관리자 MFA(Multi-Factor Authentication), 조회·내보내기를 포함한 감사 로그, 증거 파일 무결성, 암호화와 복구 시험을 거친 백업, 연동 계정·API 토큰 보호. 외부 SaaS 도구라면 사업자를 제3자 위험(Third-Party Risk) 평가 대상으로 보고 테넌트 분리와 데이터 보관·삭제 조건을 확인한다.

### 3.6 성숙도 평가

성숙도 평가는 "지금 어느 수준이고 다음에 무엇을 갖출지"를 보는 도구다.

| 자료 | 성격 | 쓰는 법 |
|------|------|--------|
| NIST CSF(Cybersecurity Framework) 2.0 Tier | 사이버보안 위험 거버넌스·관리 관행의 엄격성을 설명하는 정성적 단계(Partial → Risk Informed → Repeatable → Adaptive). 특정 통제의 점수나 인증 등급이 아님 | 현재·목표 Profile과 함께 관행의 특성을 설명 → [Control Frameworks 3.2 NIST CSF 2.0](control-frameworks.md#32-nist-csf-20) |
| CSF Profile | 현재 상태와 목표 상태를 CSF 결과로 표현 | 차이로 개선 계획 수립 |
| COBIT 평가 모델 | COBIT 2019의 성과 관리(Performance Management)는 거버넌스·관리 목표에 연결된 프로세스의 역량 수준(Capability Level, 0~5)과 중점 영역(Focus Area)의 성숙도 수준(Maturity Level)을 평가. 목표 자체를 단일 점수로 매기는 방식이 아님 | IT 거버넌스 전반을 볼 때. COBIT 5는 *ISO/IEC 15504* 계열 프로세스 평가 모델(Process Assessment Model), COBIT 2019는 CMMI(Capability Maturity Model Integration) 기반 체계를 써서 서로 다르므로 판을 구분 |
| 위험 관리 프로그램 성숙도 | 공개 모델 또는 조직 자체 모델 | 단계 정의를 문서로 정하고 단계 상승 자체를 목표로 삼지 않음 → [Risk Management Program 3.6 성숙도와 개선](risk-management-program.md#36-성숙도와-개선) |
| 개발 보안 성숙도 모델 | 개발 조직의 보안 활동 수준 | [SSDF & Maturity Models](../secure-development/ssdf-maturity-models.md) |

- **인증 취득은 성숙도가 아니다.** 인증은 정해진 범위에서 특정 기준의 요구를 충족하는지 평가하고, 성숙도 평가는 관행과 프로세스의 관리 수준, 반복 가능성, 측정·개선 능력을 본다. 인증 취득만으로 조직 전체의 성숙도나 범위 밖 통제의 효과가 입증되지 않는다. 다만 인증도 사후 심사와 지속적 개선을 포함하고 성숙도 평가도 범위가 한정될 수 있어, 둘이 대립하는 개념은 아니다.
- 성숙도 결과는 점수보다 **영역별 빈틈과 개선 순서**로 읽는다. 조직 간 비교에는 같은 모델·판·평가 척도와 비교 가능한 범위·기간·증거 수준, 평가자의 독립성이 필요하다. 조건이 같아도 사업·위험·규제 환경이 다르면 점수 순위만으로 우열을 판단하지 않는다.

### 3.7 점검 절차

**점검 순서**

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["범위 정하기<br>조직·서비스·의무"] --> B["문서 검토<br>정책·역할·위험 성향"]
    B --> C["면담<br>결정·승인의 실제"]
    C --> D["기록 표본<br>승인·예외·시정"]
    D --> E["기술 확인<br>설정·자동 점검"]
    E --> F["결과 정리<br>빈틈·개선 과제"]
```

텍스트 설명: 먼저 점검할 조직·서비스와 적용 의무로 범위를 정한다. 정책, 역할·책임, 위험 성향 같은 문서를 검토하고, 경영진·통제 소유자 면담으로 결정과 승인이 실제로 어떻게 이뤄지는지 확인한다.
위험 수용·예외·발견사항 시정 기록을 표본으로 뽑아 문서대로 운영되는지 보고, 기술 통제는 설정과 자동 점검 결과로 확인한 뒤, 빈틈과 개선 과제를 정리한다. 이 순서는 검토·면담·시험의 평가 방법을 실무 절차로 엮은 설명용 모델이며 고정된 순서가 아니다. 증거의 성격에 따라 기술 확인을 먼저 하거나 문서 검토와 면담을 반복할 수 있다 → [Compliance & Audit 3.2 통제 평가](compliance-audit.md#32-통제-평가)

- **결정이 기록으로 남는지가 거버넌스 점검의 핵심이다.** 위험 수용, 예외 승인, 정책 승인, 공급자 등급 결정이 권한 있는 사람의 이름과 근거로 남아 있는지 본다. 위험 수용은 발견사항을 닫는 행정 절차가 아니라 거버넌스 결정이므로 위험 소유자(Risk Owner)와 승인 권한자, 근거와 유효기간, 보완 통제, 잔여 위험, 재평가 조건, 허용 수준 초과 시 상위 보고를 확인한다.
- **같은 대상을 여러 방향에서 대조한다.** 문서, 담당자 설명, 운영 기록, 기술 설정이 서로 다르면 어느 하나를 자동으로 우선하지 않는다. 기록도 누락·사후 작성·형식적 승인일 수 있으므로, 증거의 출처·작성 시점·완전성·무결성을 확인하고 관찰·재수행·독립 기록 대사로 차이의 원인을 검증한다.
- 표본은 모집단(Population)의 정의·완전성·정확성을 확인한 뒤 뽑는다. 피평가자가 준 목록을 검증 없이 쓰지 말고, 인사 시스템·계정 관리 시스템·서비스 계정(Service Account) 목록·운영 기록 같은 원천과 대사한다. 인사 시스템도 완전하다는 보장이 없어 계약직·파견·외주 인력의 종료 정보는 따로 확인한다 → [Compliance & Audit 3.4 감사 증거](compliance-audit.md#34-감사-증거)

**발견사항 정리 예**

| 항목 | 예 |
|------|-----|
| 발견사항 | 개발 보안 예외 37건 중 12건이 승인 기한을 넘겨 열려 있고, 그중 5건은 위험 수용 승인 기록이 없음 |
| 기준 | 개발 보안 정책의 예외 절차(기한·승인자·재검토) |
| 근거 | 예외 관리 대장 전수 검토, 담당자 면담, 승인 기록 대조 |
| 영향 | 고위험 취약점이 공식 결정 없이 운영 환경에 남음 |
| 원인 | 예외 만료 알림 없음, 승인권자 위임 기준 불명확 |
| 위험 등급 | 조직의 위험 평가 기준에 따름 → [Risk Assessment](../threat-modeling/risk-assessment.md) |
| 개선 권고 | 만료 예외의 재승인 또는 시정, 만료 알림 자동화, 위험 수용 권한 위임 기준 명시 |
| 관련 문서 | [Security Policy Framework](security-policy-framework.md), [Risk Treatment](../threat-modeling/risk-treatment.md) |

- 위 수치는 설명용 예시다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 영역마다 의무·통제를 따로 관리 | 중복 작업, 증거 불일치, 빈틈 | 내부 통제 목록 하나에 의무 매핑 |
| 사업자 인증을 고객 통제로 착각 (Cloud) | 고객 책임 통제의 공백 | 물려받는 통제와 고객 통제 구분 |
| 장비 보안 평가를 운영 보안으로 착각 (5G) | 운영 통제와 증거 누락 | 장비 보증과 사업자 운영 보안을 따로 관리 |
| AI 도입이 기존 위험·개인정보 절차를 우회 | 평가 없는 고위험 사용, 데이터 유출 | AI를 기존 위험 등록부·영향 평가에 포함 |
| 체계 없이 GRC 도구부터 도입 | 빈 칸 많은 데이터베이스 | 책임자·위험 성향·승인 권한부터 정의 |
| 자동 점검 결과를 그대로 증거로 사용 | 도구 범위 밖 자산·통제 누락 | 수집 범위와 완전성 확인, 미연동 목록 |
| GRC 도구의 보안을 소홀히 함 | 위험·취약점 지도가 공격자에게 노출 | 핵심 시스템 수준의 접근 통제·로그 |
| 인증 취득을 성숙도로 봄 | 범위 밖·관행의 빈틈을 못 봄 | 성숙도는 관행의 반복·측정·개선으로 평가 |
| 결정을 기록하지 않음 | 누가 위험을 받아들였는지 모름 | 위험 수용·예외·승인의 기록 |
| 변경 후 매핑·위험을 재검토하지 않음 | 새 서비스·공급자·법 변경이 기존 통제 밖에 남음 | 변경 시 영향 검토와 재평가 |
| 기록을 자동으로 최우선 증거로 취급 | 사후 작성·누락 기록에 속음 | 출처·시점·완전성 확인, 교차 검증 |
| 문서만 보고 점검 종료 | 실제 운영 수준을 모름 | 면담·기록 표본·기술 확인으로 대조 |

점검 시 확인할 것: 영역별(Web·Cloud·5G·AI) 책임자와 적용 의무 목록, 내부 통제와 의무의 매핑, 공동 책임·공급자 의존의 경계, AI 도입의 위험·영향 평가 연결, GRC 도구의 범위·미연동 목록·자체 보안, 성숙도 평가의 모델·판·방법, 위험 수용·예외·승인 기록, 점검 결과의 개선 과제 추적.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 점검 질문 | 확인할 증거 |
|------|--------------|------------|
| [Security Governance Fundamentals](security-governance-fundamentals.md) | 보안 목표가 사업 목표에서 나오고, 위험 수용 권한이 위임 체계로 정해져 있는가 | 역할·책임 문서, 위원회 회의록, 위임 기준, 위험 수용 한도와 보고 기준 |
| [Security Policy Framework](security-policy-framework.md) | 정책이 승인·배포·검토되고, 예외에 기한과 승인자가 있는가 | 정책 승인·변경 이력, 검토 기록, 구성원 전달·인지 증거, 예외 대장(만료일·재검토 조건) |
| [Control Frameworks](control-frameworks.md) | 통제 목록이 위험 평가와 연결되고, 제외한 통제에 사유가 있는가 | 통제 목록(요구사항 출처·소유자·구현 상태), 적용성 보고서(SoA:Statement of Applicability), 매핑표 |
| [Risk Management Program](risk-management-program.md) | 위험 성향·허용 수준이 정해지고, 위험 보고가 경영 결정으로 이어지는가 | 위험 성향·허용 수준 문서, 위험 등록부(잔여 위험, 수용 만료일, 처리 계획 진행), 경영진 보고 |
| [Legal, Regulatory & Investigations](legal-regulatory-investigations.md) | 적용 법·규제·계약 의무를 알고, 신고 의무와 조사 절차가 준비되어 있는가 | 의무 목록과 법 변경 검토 책임자, 신고 기한·보고 책임자, 법적 보존(Legal Hold)·증거 보존(Evidence Preservation) 절차, 규제기관 대응 책임자 |
| [Privacy](privacy.md) | 처리 주체 역할·법적 근거·국외 이전 경로가 정해지고, 영향 평가를 하는가 | 처리 기록, 영향 평가 결과, 이전 근거, 위탁·재위탁 정보, 권리 요청·보유 기간·파기 기록, 유출 통지 절차 |
| [Personnel & Third-Party Security](personnel-third-party-security.md) | 이동·퇴사 시 권한이 회수되고, 공급자가 등급에 맞게 평가·모니터링되는가 | 인사 기록·계정 대조, 공급자 목록·실사 결과, 재위탁 변경, 계약 종료 시 계정·API 키·VPN(Virtual Private Network) 회수 기록 |
| [Security Awareness & Training](security-awareness-training.md) | 교육이 역할·위험에 맞고, 행동·결과 지표로 효과를 보는가 | 교육 계획, 이수 기록과 미이수 예외, 모의 훈련 결과·신고율·신고 시간의 추세 |
| [Compliance & Audit](compliance-audit.md) | 감사자가 대상 통제의 운영 책임에서 독립되고, 범위·기준·표본 근거가 기록되며, 발견사항이 원인 분석과 함께 시정되고 효과가 확인되는가 | 감사 계획·보고서, 표본 선정 근거, 발견사항 추적·종료 증거, 경영진 검토 |

### 5.2 점검 결과 정리 양식

| 항목 | 내용 |
|------|------|
| 발견사항 | 무엇이 빠져 있거나 지켜지지 않는가 |
| 기준 | 어떤 의무·정책·표준 요구에 비추어 보았는가 |
| 근거 | 문서·면담·기록 표본·기술 확인 중 무엇으로 확인했는가 |
| 영향 | 어떤 위험이 공식 결정 없이 남는가 |
| 원인 | 절차·도구·책임·자원 중 어디의 문제인가 |
| 위험 등급 | 조직의 위험 평가 기준 |
| 개선 권고 | 구체적 조치, 담당, 우선순위 |
| 관련 문서 | 이 하위영역의 해당 문서 |

## 관련 문서

- 이전: [Compliance & Audit](compliance-audit.md)
- 운영 쪽 실무 적용: [Security Operations in Practice](../security-operations/security-operations-in-practice.md)
- 개발 쪽 실무 적용: [Secure Development in Practice](../secure-development/secure-development-in-practice.md)
- 위험 평가 실무 적용: [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md)
- 로드맵: [Governance, Risk & Compliance](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NIST CSF 2.0 | Tier와 Profile |
| *ISO/IEC 42001* | AI 관리체계 인증의 성격 |
| COBIT 2019 성과 관리 | 역량·성숙도 수준 평가 |
| 한국 인공지능 기본법, 전기통신사업법·통신비밀보호법 | AI·통신 영역 의무의 구분 |
| GSMA NESAS, 3GPP SCAS, *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 장비 보증의 범위 |
| 이 하위영역의 [01](security-governance-fundamentals.md)~[09](compliance-audit.md) 문서 | 영역별 적용, 점검 질문 |

- 영역별 비교표, 통제 매핑 그림, 도구 기능 표, 점검 순서 그림, 발견사항 예, 실수 표는 위 자료와 앞선 문서를 재구성한 해설이다.
