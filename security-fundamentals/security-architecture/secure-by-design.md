# Secure by Design

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, CISA=미국 사이버보안·인프라보안청, NSA=미국 국가안보국, ETSI=유럽전기통신표준협회, EU=유럽연합

## 1. 개요 (What)

Secure by Design은 **보안을 제품이 완성된 뒤 고객이 덧붙이는 것이 아니라, 제품을 설계하고 만드는 단계에서 제조사가 책임지고 넣는 것**이라는 원칙이다.
함께 쓰이는 Secure by Default는 **제품을 처음 설치한 상태 그대로가 안전한 상태**여야 한다는 원칙이다. 출고 상태(Out-of-the-box State)에서 일반적인 공격 기법에 대응할 수 있고, 고객이 설정을 거의 바꾸지 않아도 안전해야 한다.

자동차에 비유하면 안전벨트와 에어백이 기본으로 달려 나오는 것이다. 운전자가 따로 사서 달아야 한다면 많은 차가 안전장치 없이 달린다.
소프트웨어도 마찬가지다. 기본 비밀번호(Default Password)가 같은 장비, MFA(Multi-Factor Authentication)를 유료 옵션으로 파는 서비스, 보안 로그를 비싼 등급에서만 주는 제품은 그 부담을 모든 고객에게 넘긴다.

이 문서는 네 가지를 다룬다.
- 기본 보안 설정(Secure by Default)을 어떻게 만드는가 ([3.1 기본 보안 설정](#31-기본-보안-설정))
- 공격 표면(Attack Surface)을 어떻게 줄이는가 ([3.2 공격 표면 축소](#32-공격-표면-축소))
- CISA Secure by Design 원칙이 무엇을 요구하는가 ([3.3 CISA Secure by Design 원칙](#33-cisa-secure-by-design-원칙))
- 제조사 책임을 어떻게 보여 주는가 ([3.4 제조사 책임과 투명성](#34-제조사-책임과-투명성))

개발 주기(Development Lifecycle) 안의 보안 활동(SAST:Static Application Security Testing·DAST:Dynamic Application Security Testing·SCA:Software Composition Analysis 등)은 [Secure Development](../secure-development/README.md)에서 다룬다. 이 문서는 그 활동이 지향하는 **설계 원칙과 책임 구조**를 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 제조사의 책임인가

같은 결함이 수많은 고객에게 반복되는 구조에서, 고객 한 명 한 명이 막는 것보다 제조사가 한 번 고치는 편이 훨씬 효율적이다.

| 고객에게 넘어가는 부담 | 결과 |
|------------------------|------|
| 출고 시 공통 기본 비밀번호 | 인터넷에 노출된 장비가 대량으로 같은 비밀번호로 장악된다 |
| 보안 기능이 기본으로 꺼져 있음 | 대부분의 고객이 켜지 않은 채 운영한다 |
| 두꺼운 보안 강화(Hardening) 가이드 | 수십 쪽의 설정을 모두 적용하는 고객은 드물다 |
| MFA·SSO(Single Sign-On)·보안 로그가 상위 요금제에만 | 작은 조직일수록 기본 보안이 없다 |
| 같은 유형의 취약점(Vulnerability)이 반복 | 고객은 매번 긴급 패치를 적용해야 한다 |

Secure by Design은 이 부담을 **만드는 쪽으로 옮기는** 것이다. 고객의 보안 운영(Security Operations)이 필요 없어진다는 뜻이 아니라, 고객이 기본 상태에서 출발해도 안전하도록 만든다는 뜻이다.

### 2.2 세 가지 개념의 구분

비슷한 이름의 개념이 섞여 쓰인다.

| 개념 | 의미 | 주체 |
|------|------|------|
| Secure by Design | 설계·개발 단계에서 취약점 유형(Vulnerability Class)을 없애고 보안을 기본 기능으로 넣는다 | 제조사 |
| Secure by Default | 출고·설치 상태에서 최소한의 설정 변경만으로 안전하다. 보안을 낮추는 쪽이 오히려 별도 조치가 필요하다 | 제조사 |
| 안전한 기본값(Fail-safe Defaults) | 명시적으로 허용한 것만 허용한다는 접근 판단 원칙 | 설계자 |

- 안전한 기본값은 접근 판단의 원칙이고, Secure by Default는 제품의 초기 설정 전반에 대한 더 넓은 원칙이다. 둘의 관계는 [Security Architecture 1.3 설계 원칙](README.md#13-설계-원칙)에 정리되어 있다.
- 고객 쪽에서 설정을 강화하는 일(보안 설정 기준 적용)은 여전히 필요하다. Secure by Default는 그 출발점을 안전한 쪽에 둔다.

### 2.3 강화 가이드에서 완화 가이드로

전통적으로 제조사는 제품과 함께 **강화 가이드(Hardening Guide)**(이 설정을 켜야 안전하다)를 제공했다. CISA는 이 방향을 뒤집어, 기본값을 안전하게 하고 대신 **완화 가이드(Loosening Guide)**(이 설정을 끄면 이런 위험이 생긴다)를 제공하라고 권한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["제조사<br>설계·개발"] --- N1(["취약점 유형 제거<br>보안 기능 기본 포함"]) --> B["출고 상태<br>기본 보안 설정"]
    B --- N2(["완화 가이드<br>낮출 때 위험 고지"]) --> C["고객<br>운영"]
    C --- N3(["사고·취약점 정보<br>투명하게 공유"]) --> A
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N1,N2,N3 aux
```

텍스트 설명: 제조사는 설계와 개발 단계에서 취약점 유형을 없애고 보안 기능을 기본으로 넣어, 출고 상태가 기본 보안 설정이 되게 한다.
고객이 업무상 이유로 보안 설정을 낮추려 할 때는 완화 가이드가 그 위험을 알려 준다. 운영 중 드러난 사고와 취약점 정보는 투명하게 공유되어 다시 제조사의 설계 개선으로 돌아간다.

## 3. 상세 (Details)

### 3.1 기본 보안 설정

출고 상태에서 갖춰야 할 대표적인 항목은 다음과 같다.

| 항목 | 기본 보안 설정 | 피해야 할 기본값 |
|------|---------------|------------------|
| 초기 자격 증명(Credential) | 장비·계정마다 고유한 초기 비밀번호, 또는 첫 설정 시 강제로 만들게 함 | 모든 제품에 같은 기본 비밀번호 |
| 관리자 인증 | MFA 기본 적용, 가능하면 피싱 저항(Phishing-Resistant) 방식 지원 | MFA가 선택 사항이거나 유료 기능 |
| 외부 노출 | 관리 인터페이스는 기본적으로 외부에서 접근 불가 | 설치 즉시 관리 화면이 인터넷에 열림 |
| 통신 | 암호화된 프로토콜만 기본 사용 | 평문 프로토콜 기본 사용, 암호화는 별도 설정 |
| 기능 | 필요한 기능만 켜고 나머지는 꺼 둠 | 모든 기능·예제·디버그 기능이 켜진 채 출고 |
| 로그 | 보안 관련 로그를 추가 비용 없이 기본 제공 | 감사 로그가 상위 요금제에서만 제공 |
| 저장 데이터 | 공개 범위는 비공개가 기본, 저장 시 암호화(Encryption at Rest) 기본 | 새 저장소가 공개 상태로 생성 |
| 업데이트 | 보안 업데이트 자동 적용 또는 쉽게 적용 | 업데이트 경로가 복잡하거나 유료 계약 필요 |

- 기본값은 **가장 많은 고객이 실제로 쓰는 상태**다. 문서에 "권장 설정"으로 적는 것보다 기본값을 바꾸는 편이 훨씬 많은 고객을 보호한다.
- 보안을 낮추는 설정을 허용할 때는 그 위험을 화면과 문서에서 분명히 알리고, 낮춘 상태를 관리자가 확인할 수 있게 한다.

### 3.2 공격 표면 축소

공격 표면(Attack Surface)은 공격자가 입력을 넣거나 접근을 시도할 수 있는 지점의 합이다. 개념은 [Threat Modeling Fundamentals 3.5 공격 표면](../threat-modeling/threat-modeling-fundamentals.md#35-공격-표면)에 있다.
제품 설계에서 공격 표면을 줄이는 방법은 다음과 같다.

| 방법 | 예 |
|------|----|
| 기능 최소화(Least Functionality) | 쓰지 않는 서비스·프로토콜·포트를 기본으로 끄고, 필요한 고객만 켜게 한다 |
| 진입점(Entry Point) 축소 | 공개 API(Application Programming Interface)를 필요한 것만 두고, 내부용 API는 외부에 노출하지 않는다 |
| 개발용 기능 제거 | 디버그 엔드포인트, 테스트 계정, 예제 애플리케이션을 출고본에서 제거한다 |
| 권한 축소 | 서비스가 관리자 권한 없이 실행되게 하고, 기능별로 권한을 나눈다 |
| 의존성 축소 | 필요 없는 라이브러리·구성요소를 넣지 않는다. 들어간 구성요소는 목록으로 관리한다 |
| 입력 경로 정리 | 같은 기능에 여러 입력 경로가 있으면 하나로 모아 검증을 한곳에서 한다 |
| 취약점 유형 제거 | 메모리 안전 언어(Memory-Safe Language), 매개변수화된 질의(Parameterized Query), 안전한 템플릿처럼 특정 유형의 취약점이 구조적으로 생기지 않는 방법을 쓴다 |

- 가장 효과가 큰 것은 **취약점 유형 자체를 없애는 것**이다. 개별 취약점을 찾아 고치는 것보다, 그 유형이 생길 수 없는 언어·라이브러리·설계를 기본으로 쓰는 편이 반복을 끊는다.
- 예: 문자열을 이어 붙여 SQL(Structured Query Language) 질의를 만들지 못하게 하는 데이터 접근 계층을 기본으로 제공하면, 개발자가 주의하지 않아도 SQL Injection이 생기기 어렵다.

### 3.3 CISA Secure by Design 원칙

CISA는 여러 나라의 사이버보안 기관과 함께 낸 Secure by Design 지침에서 소프트웨어 제조사를 위한 세 가지 원칙을 제시한다.

| 원칙 | 의미 | 실천 예 |
|------|------|---------|
| 고객의 보안 결과에 대한 책임(Take Ownership of Customer Security Outcomes) | 고객이 안전한지까지 제조사가 책임진다 | 기본 보안 설정, 보안 기능을 추가 비용 없이 제공, 취약점 유형 제거, 완화 가이드 |
| 철저한 투명성(Transparency)과 책임성 | 보안 관련 사실을 공개하고 스스로 책임을 진다 | 취약점 공개 정책(Vulnerability Disclosure Policy), 완전하고 정확한 CVE(Common Vulnerabilities and Exposures) 기록(근본 원인(Root Cause)인 취약점 유형을 함께 기재), 구성요소 목록 공개 |
| 목표 달성을 위한 조직 구조와 리더십(흔히 "Lead from the top"으로 요약) | 보안을 경영진이 책임지는 사업 목표로 두고, 그에 맞는 조직 구조를 만든다 | 경영진 수준의 보안 책임자, 보안 목표를 사업 지표로 관리, 조직 구조와 자원 배분 |

- 핵심 메시지는 **보안 부담의 이동(Shifting the Balance of Cybersecurity Risk)**이다. 고객이 보안 설정을 찾아 켜고 패치를 서두르는 구조에서, 제조사가 처음부터 안전하게 만드는 구조로 옮긴다.
- 지침과 별도로, CISA는 **기업용 소프트웨어 제품·서비스** 제조사가 자발적으로 참여하는 Secure by Design 서약(Pledge)을 운영한다. 법적 구속력은 없다.
  서약은 일곱 가지 목표를 담는다. MFA, 기본 비밀번호, 취약점 유형 전체의 감소(Reducing Entire Classes of Vulnerability), 보안 패치, 취약점 공개 정책, CVE 투명성, 침해 증거(로그)다.
  MFA 목표는 모든 제품에 일괄 강제하는 것이 아니라 제품 전반에서 MFA 사용을 측정 가능하게 늘리는 것이고, 기본 비밀번호 목표는 제품별 고유 초기 자격 증명 같은 더 안전한 방식으로 바꾸는 것을 포함한다.
- Secure by Design이 제조사의 책임을 강조한다면, CISA의 Secure by Demand 지침은 구매자가 조달·평가 과정에서 제조사의 실천 수준을 확인하고 요구하는 방법을 다룬다.

### 3.4 제조사 책임과 투명성

제조사의 책임은 출고 이후에도 이어진다.

| 책임 | 내용 |
|------|------|
| 취약점 접수 | 외부 연구자가 취약점을 신고할 수 있는 공개 정책과 창구를 둔다. 선의의 연구(Good-faith Security Research)를 법적으로 위협하지 않는다 |
| 취약점 공개 | CVE를 정확히 발행하고, CVE 기록에 근본 원인이 되는 취약점 유형(CWE:Common Weakness Enumeration)을 연결해 기재한다 |
| 원인 분석(Root Cause Analysis) | 같은 유형이 반복되면 개별 수정이 아니라 그 유형을 없애는 설계 변경을 한다 |
| 보안 업데이트 | 지원 기간(Support Period) 동안 보안 업데이트를 제공하고, 지원 기간을 미리 알린다 |
| 구성요소 목록 | 제품에 들어간 소프트웨어 구성요소 목록(SBOM:Software Bill of Materials)을 관리하고 필요하면 제공한다 |
| 사고 증거 | 고객이 침해를 조사할 수 있도록 충분한 로그를 기본으로 남긴다 |

- 투명성은 고객이 제품을 **비교하고 고를 수 있게** 한다. CVE에 원인 유형이 적혀 있어야 "이 제조사는 같은 유형을 계속 만드는가"를 판단할 수 있다.
- 공급망(Supply Chain) 관점의 SBOM과 구성요소 관리는 [Secure Development](../secure-development/README.md)에서 더 다룬다.

### 3.5 조직 안의 Secure by Design

제품을 파는 회사가 아니더라도, 사내 시스템을 만드는 조직은 그 시스템의 **제조사**다. 사내 플랫폼팀이 다른 개발팀에게 제공하는 공통 구성요소에 같은 원칙을 적용한다.

| 사내 적용 | 예 |
|-----------|----|
| 안전한 기본 템플릿 | 새 서비스를 만들 때 인증·인가(Authorization)·로깅·암호화가 기본 포함된 템플릿 제공 |
| 안전한 공통 라이브러리 | 직접 구현하지 않아도 되는 검증된 인증·토큰 검증·입력 처리 라이브러리 |
| 안전한 인프라 기본값 | 새 클라우드 계정·저장소·네트워크가 비공개·암호화·로그 활성 상태로 생성 |
| 위험한 선택에 마찰 | 공개 저장소, 넓은 권한, 평문 통신을 쓰려면 별도 승인과 기록이 필요 |

- 이 방식은 [Security Architecture Fundamentals 3.2 설계 원칙의 현대적 해석](security-architecture-fundamentals.md#32-설계-원칙의-현대적-해석)의 심리적 수용성 원칙(안전한 방법이 가장 쉬운 방법)을 조직 차원에서 구현한 것이다.

### 3.6 어디에 쓰이는가

| 영역 | Secure by Design 적용 |
|------|------------------------|
| 소프트웨어·SaaS(Software as a Service) | MFA·SSO·감사 로그를 기본 요금제에 포함, 안전한 기본 권한, 취약점 유형 제거 |
| 네트워크 장비·IoT(Internet of Things) | 장비별 고유 초기 비밀번호, 관리 인터페이스 외부 비노출 기본값, 보안 업데이트 지원 기간 고지 |
| Cloud | 새 자원의 비공개·암호화 기본값, 위험한 설정에 대한 경고와 제한 정책 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 장비 제조사의 기본 계정·불필요 서비스 제거, 보안 기능 기본 활성화, 장비 보안 보증(Security Assurance) 체계 → [5G Security](../../5g-security/README.md) |
| AI | 모델·에이전트 기능의 최소 권한(Least Privilege) 기본값, 도구 실행 권한을 기본으로 제한, 사용자 데이터의 학습 사용 여부를 명시적으로 선택하게 함 |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 모든 제품에 같은 기본 비밀번호 | 대량 장악, 봇넷 | 고유 초기 자격 증명 또는 첫 설정 시 강제 생성 |
| 보안 기능을 유료 옵션으로만 제공 | 작은 고객일수록 무방비 | MFA·SSO·보안 로그를 기본 포함 |
| 강화 가이드에만 의존 | 대부분의 고객이 위험한 기본값으로 운영 | 기본값을 안전하게, 완화 가이드 제공 |
| 개발·디버그 기능이 출고본에 남음 | 숨은 진입점이 공격 경로 | 출고 빌드 점검, 기능 최소화 |
| 같은 유형의 취약점을 반복해 개별 수정 | 끝없는 긴급 패치 | 원인 유형 분석과 유형 제거 설계 |
| 취약점 공개를 피함 | 고객이 위험을 모르고, 신뢰 하락 | 공개 정책, 정확한 CVE·CWE 표기 |
| 보안 로그가 부족 | 침해 조사 불가 | 보안 로그 기본 제공, 보존 기간(Retention Period) 안내 |
| 지원 기간을 알리지 않음 | 지원이 끝난 제품이 계속 운영 | 지원 기간 사전 고지, 종료 안내 |
| 사내 플랫폼이 위험한 기본값 제공 | 모든 팀이 같은 실수를 반복 | 안전한 템플릿과 위험한 선택에 대한 승인 절차 |

점검 시 확인할 것: 초기 자격 증명 방식, 관리자 MFA 기본 적용 여부, 출고 상태의 외부 노출 서비스, 기본 활성 기능 목록, 보안 로그 제공 범위와 비용, 완화 가이드 존재, 취약점 공개 정책과 CVE·CWE 표기 이력, 반복 취약점 유형과 원인 분석, SBOM 관리, 보안 업데이트 지원 기간.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 CISA 지침이 제시하는 Secure by Default 실천

CISA의 Secure by Design 지침은 원칙과 함께 구체적인 실천을 제시한다. 아키텍처 점검에 자주 쓰이는 것을 정리하면 다음과 같다.

| 구분 | 실천 |
|------|------|
| 개발 | 메모리 안전 언어 사용 또는 전환 계획, 매개변수화된 질의, 안전한 구성요소 사용, 코드 검토와 정적 분석(Static Analysis), 결함 원인 분석 |
| 기본값 | 기본 비밀번호 제거, 관리자 MFA 기본 적용, SSO를 기본 제품에 포함, 보안 로그 추가 비용 없이 제공, 완화 가이드 |
| 투명성 | 취약점 공개 정책, 근본 원인(CWE)을 담은 CVE 기록, SBOM, 보안 목표와 진척의 공개 |

- 메모리 안전 언어 전환에 대해서는 CISA와 NSA 등이 메모리 안전 로드맵(Memory Safe Roadmap)을 수립·공개하라고 권고한 공동 자료가 있다. 기존 코드를 한꺼번에 다시 쓰라는 것이 아니라, 새 프로젝트·새 코드에 메모리 안전 언어를 우선 적용하면서 메모리 취약점 위험이 큰 기존 구성요소를 골라 단계적으로 전환하고, 그 계획과 진척을 공개하라는 취지다.

### 5.2 개발 보안 프레임워크와의 관계

*NIST SP 800-218* (SSDF:Secure Software Development Framework)은 안전한 소프트웨어 개발 실천을 네 묶음(Four Practice Groups)으로 정리한다.

| 묶음 | 내용 |
|------|------|
| PO(Prepare the Organization) | 조직의 준비: 역할, 정책, 도구, 보안 요구사항(Security Requirements) |
| PS(Protect the Software) | 소프트웨어 보호: 코드와 산출물의 무결성(Integrity), 출고본 보관 |
| PW(Produce Well-Secured Software) | 안전한 소프트웨어 생산: 설계 검토, 코드 검토와 테스트, 기본 설정이 안전하도록 구성하는 실천 |
| RV(Respond to Vulnerabilities) | 취약점 대응: 접수, 분석, 수정, 원인 분석 |

- 네 묶음은 각각 여러 세부 실천(Practices)을 포함한다. Secure by Default에 해당하는 "기본 설정을 안전하게 구성"하는 실천은 PW 묶음 안의 세부 실천 하나다.
- Secure by Design이 "무엇을 지향하는가(원칙과 책임)"라면, SSDF는 "개발 조직이 무엇을 하는가(실천)"에 가깝다. 두 자료는 서로를 보완한다. SSDF의 구조와 성숙도 모델은 [SSDF & Maturity Models](../secure-development/ssdf-maturity-models.md)에 있다.
- *NIST SP 800-160 Vol. 1 Rev. 1*의 시스템 보안 공학 관점은 [Security Architecture Fundamentals 5.1 시스템 보안 공학 관점](security-architecture-fundamentals.md#51-시스템-보안-공학-관점)에 있다.

### 5.3 규제와 표준으로의 확산

Secure by Design의 생각은 권고를 넘어 규제와 표준에도 반영되고 있다.

| 자료 | 내용 |
|------|------|
| EU 사이버 복원력법(Cyber Resilience Act) | EU 시장에 출시되는 디지털 요소가 있는 제품(Products with Digital Elements)의 제조사에게 설계 단계부터의 보안, 안전한 기본 설정, 알려진 악용 가능 취약점 없는 출시, 취약점 처리와 보안 업데이트, 적극적으로 악용되는 취약점(Actively Exploited Vulnerabilities)과 심각한 보안 사고(Security Incident)의 보고 같은 의무를 부과한다. 의무는 단계적으로 적용되어, 보고 의무는 2026년 9월부터, 주요 제품 보안 의무는 2027년 12월부터 적용된다 |
| *ETSI EN 303 645* | 소비자 IoT 기기(Consumer IoT Devices)의 보안 기준선(Baseline Requirements)을 정한 유럽 표준. 공통 기본 비밀번호 금지(기기별 고유 초기 비밀번호 또는 사용자 설정), 공개된 취약점 공개 정책, 안전하고 시기적절한 소프트웨어 업데이트 등을 담는다. 그 자체가 법률은 아니다 |

- 규제의 세부 의무와 적용 범위는 원문과 해당 국가의 시행 자료로 확인한다. 이 문서는 설계 원칙의 확산 흐름을 보여 주는 데 그친다.

### 5.4 공격 표면 측정

공격 표면을 줄이려면 먼저 측정해야 한다. Pratyusa K. Manadhata와 Jeannette M. Wing의 연구는 공격 표면을 세 종류의 자원으로 나눈다.

| 자원 | 의미 | 예 |
|------|------|----|
| 메서드(Methods) | 진입점과 출구점(Entry Points and Exit Points) | API, 메서드 |
| 채널(Channels) | 시스템과 외부 환경 사이의 통신 수단 | TCP(Transmission Control Protocol)·UDP(User Datagram Protocol) 소켓, RPC(Remote Procedure Call), 명명된 파이프(Named Pipe) |
| 신뢰할 수 없는 데이터 항목(Untrusted Data Items) | 진입점이 읽거나 출구점이 쓰는 영속 데이터(Persistent Data) | 파일, 쿠키, DB 레코드, 레지스트리 항목 |

각 자원의 기여도는 **피해 가능성(Damage Potential)과 공격자 노력(Effort)의 비율**로 평가한다. 피해 가능성은 그 자원으로 공격자가 줄 수 있는 피해 수준, 노력은 그 자원을 쓰는 데 필요한 접근 권한을 얻는 데 드는 노력이다.
자원별 비율을 메서드·채널·데이터 항목별로 합산해 공격 표면을 세 값의 묶음으로 나타낸다. 단순히 진입점의 **개수**를 세는 것이 아니라 각 자원의 위험 기여도를 정량화하는 모델이다.

실무에서는 이 생각을 단순화해 다음 목록을 릴리스마다 비교한다.

| 목록 | 확인 |
|------|------|
| 열린 포트·서비스 | 새로 열린 것이 있는가, 기본으로 켜져야 하는가 |
| 외부 API·엔드포인트 | 새 엔드포인트의 인증·인가가 있는가 |
| 권한 | 서비스 실행 권한이 늘었는가 |
| 구성요소 | 새 라이브러리·이미지가 늘었는가 |
| 기본 계정·설정 | 새 기본 계정이나 위험한 기본값이 생겼는가 |

- 릴리스 사이에 공격 표면이 늘었다면, 그 증가가 의도된 것인지 설계 검토에서 확인한다.

## 관련 문서

- 이전: [Network Segmentation](network-segmentation.md)
- 다음: [Identity-Centric Architecture](identity-centric-architecture.md)
- 설계 원칙: [Security Architecture Fundamentals](security-architecture-fundamentals.md)
- 공격 표면 식별: [Threat Modeling Fundamentals](../threat-modeling/threat-modeling-fundamentals.md)
- 개발 주기 안의 보안 활동: [Secure Development](../secure-development/README.md)
- 로드맵: [Security Architecture](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| CISA 등, *Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software* | 세 가지 원칙, Secure by Default, 완화 가이드, 실천 목록 |
| CISA Secure by Design Pledge | 서약 목표 |
| CISA Secure by Demand 지침 | 구매자 관점 |
| CISA·NSA 등, *The Case for Memory Safe Roadmaps* | 메모리 안전 언어 전환 |
| *NIST SP 800-218* | SSDF 네 묶음 |
| EU Cyber Resilience Act, *ETSI EN 303 645* | 규제·표준으로의 확산 |
| Manadhata·Wing, 공격 표면 측정(Attack Surface Measurement) 연구 | 공격 표면 자원 분류와 피해 가능성–노력 비율 |

- 그 외 내용은 Secure by Design의 일반 원리를 재구성한 해설이다.
