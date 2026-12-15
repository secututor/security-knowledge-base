# 06-06. OAuth Token Abuse (접근 토큰 남용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, IETF=Internet Engineering Task Force, RFC=Request for Comments, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

OAuth Token Abuse(접근 토큰 남용)는 5G 코어의 망 기능(NF:Network Function)이 서비스를 호출할 때 쓰는 **접근 토큰(Access Token)을 탈취·위조·과다 발급받아 허가되지 않은 호출을 하거나, 토큰 검증이 약한 곳을 이용하는 위협**이다. 5G 코어는 호출 권한을 OAuth(Open Authorization) 2.0 기반의 접근 토큰으로 정할 수 있고 NRF(Network Repository Function)가 인가(Authorization) 서버 역할을 한다. 그래서 토큰의 발급·전달·검증 중 어느 한 곳이 약해지면 "허가받은 호출"의 의미가 흔들린다.

- 이 문서는 06-06을 다룬다. 호출하는 쪽(NF Service Consumer)을 가장하는 문제와 NF 사이 신뢰 관계(Trust Relationship)의 악용(06-10 Inter-NF Trust Abuse)은 [06-01 NF Impersonation](06-01-NF_Impersonation.md), NRF 자체의 오염·침해(05-08 NRF Attack 포함)는 [06-03 NRF Compromise](06-03-NRF_Compromise.md)에서 다룬다. 이 문서는 **토큰이라는 수단**에 집중하고, 토큰이 닿는 경로 중 위 이슈와 겹치는 부분은 링크로 잇는다.
- 토큰 기반 인가(Token-based Authorization)의 구조는 [SBA & Network Domain Security 3.2 토큰 기반 인가](../../fundamentals/sba-network-domain-security.md#32-토큰-기반-인가)에 있다. 이 문서는 그 구조가 **어디서 약해지는가**를 다룬다.
- OAuth와 토큰의 일반 원리는 [OAuth 2.0 & OIDC](../../../security-fundamentals/pki-identity/oauth2-oidc.md)와 [Token Security](../../../security-fundamentals/pki-identity/token-security.md)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 남용이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 접근 토큰 | 호출 권한의 증거 | NRF가 서명해 발급한 토큰. 발급자(issuer), 호출자(subject), 대상, 허용 범위, 만료 시각(expiration time) 같은 정보를 담는다 |
| 인가 서버(NRF)와 서명 키 | 토큰의 신뢰 | NRF가 토큰에 서명하고 제공하는 쪽(NF Service Producer)이 그 서명을 검증한다 |
| 서비스를 제공하는 NF | 토큰 검증 | 토큰의 서명·만료·대상·범위·호출자 정보를 확인해 요청을 인가한다 |
| 서비스를 호출하는 NF | 토큰 보관·전달 | 받은 토큰을 보관했다가 요청과 함께 보낸다 |
| NF의 자격 증명(Credential) | 토큰 요청 자격 | 호출하는 NF가 NRF에 자신을 증명하는 인증서·키 |
| 중계 기능과 로밍 경로 | 간접 통신(Indirect Communication)·로밍 중 토큰 | 중계 기능(SCP:Service Communication Proxy)과 사업자 사이 경로를 지나는 토큰 |

- 핵심 표면은 **토큰이 만들어지고 쓰이는 전 구간**이다. 토큰 자체의 형식(JWT:JSON Web Token)은 공개된 표준 구조이므로, 보안은 **누가 발급받고, 어디에 남고, 누가 어떻게 검증하는가**에 달려 있다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 제공하는 쪽의 검증 누락 | 무결성(Integrity, 서명 또는 MAC)·만료·대상·범위 중 일부만 확인하거나 아예 확인하지 않는다. 토큰의 호출자 식별 정보(subject)는 토큰에 담기며, 개별 호출자를 추가로 인증하는 수단(CCA:Client Credentials Assertion)은 선택적이고 사업자 정책에 따른다 | 구현·운영 | 공격자가 제공하는 NF의 서비스 인터페이스에 요청을 보낼 수 있음 |
| 토큰 없는 요청의 수용 | 토큰 기반 인가를 쓰지 않는 배포에서는 NRF와 제공하는 쪽의 로컬 인가 정책을 쓰는 정적 인가(Static Authorization)가 가능하다. 이 경우에도 제공하는 쪽은 호출 NF가 해당 서비스를 쓸 권한이 있는지 로컬 정책으로 확인해야 하며, 토큰이 없다는 이유로 자유롭게 허용되는 것은 아니다 | 표준이 허용한 구조, 사업자 설정 | 인가 정책이 느슨하거나 정책이 현재 호출 관계와 맞지 않음 |
| 넓은 범위·긴 유효기간 | 토큰의 허용 범위는 서비스 이름 수준이나 자원·연산(Resource·Operation) 수준으로 구성할 수 있고, 어느 수준을 요구할지는 제공하는 쪽의 로컬 설정에 따른다. 유효기간의 값은 표준이 일률로 정하지 않는다 | 사업자 설정 | 범위가 넓거나 유효기간이 긴 토큰이 발급되고 이후 노출됨 |
| 토큰의 노출 | 토큰이 로그, 오류 메시지, 덤프, 보호되지 않은 전송에 남는다. 전송 계층 보호가 없는 구간에서는 전달 중에도 노출될 수 있다 | 구현·운영 | 노출된 위치에 접근할 수 있음 |
| NRF 서명 키 관리(Key Management) | 서명 키가 침해되면 공격자가 유효해 보이는 토큰을 만들 수 있다. 토큰은 JSON Web Signature 기반 디지털 서명(Digital Signature)이나 MAC(Message Authentication Code)으로 보호할 수 있다. MAC은 허용되지만 쌍별 사전 공유 키의 배포·관리가 복잡해 권장되지 않는다 | 구현·운영 | NRF 서명 키 또는 서명 기능에 접근 |
| NF 자격 증명의 침해 | 호출하는 NF의 인증서·키가 유출되면 NRF가 그 NF에게 토큰을 발급한다. 토큰 자체의 결함이 아니라 호출자 신뢰의 문제다 | 구현·운영 | NF의 자격 증명 확보, NRF의 발급 정책이 해당 NF에게 요청 서비스를 허용 |
| 중계·로밍 경로의 가정 | 간접 통신에서 중계 기능(범위 정보 전달이나 토큰 요청에 관여할 수 있음)이 제공하는 쪽의 토큰 검증과 인가를 대신한다고 가정해 검증을 생략하거나, 구간별(hop-by-hop) 인증만으로 호출자와 제공자(NF Service Producer) 사이의 직접 상호 인증(Mutual Authentication)이 확보된다고 보거나, 로밍 중 호출자 PLMN(Public Land Mobile Network) 정보 대조를 하지 않는다 | 구현·운영 | 해당 경로를 지나는 요청에 도달 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 토큰 없는 요청 수용이나 넓은 범위는 표준이 허용한 구성에서도 나타날 수 있고, 위반이 되는 경우는 해당 규격의 요구를 원문으로 확인해야 한다.
- TLS 상호 인증은 상대가 누구인지에 답하고, 접근 토큰은 호출 권한에 답한다. 둘은 서로 다른 층이라 한쪽이 있다고 다른 쪽이 보장되지 않는다([SBA & Network Domain Security 5.1 보호 수단 비교](../../fundamentals/sba-network-domain-security.md#51-보호-수단-비교)).

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 토큰 재사용(Token Replay) | 로그·덤프·전송 구간 등에서 유효한 토큰을 확보 | 토큰이 유효기간 안에 있고, 제공하는 NF가 토큰을 받아들이며(호출자 확인을 하는 구성이면 그 확인도 통과), 공격자가 서비스 인터페이스에 요청을 보낼 수 있음 | 토큰의 허용 범위·대상 안에서 서비스 호출. 만료되거나 범위 밖이면 거부된다 |
| B. 검증이 약한 제공자 이용 | 서비스 인터페이스에 도달 | 제공하는 NF가 서명·만료·범위 중 일부를 확인하지 않음. 전송 계층 상호 인증이 있으면 이를 통과해야 한다 | 조작하거나 만료·범위 밖인 토큰이 받아들여질 수 있다 |
| C. 과다 범위 토큰 | 정상 호출 NF의 침해 또는 그 NF의 자격 증명 확보 | NRF가 해당 NF에게 넓은 범위·긴 유효기간의 토큰을 발급하도록 정책이 구성됨 | 침해 이후 토큰 범위 안에서 더 넓은 서비스 호출 |
| D. 서명 키 침해 | NRF의 서명 키나 서명 기능에 접근 | 제공하는 NF들이 그 키에 대응하는 검증 정보를 신뢰함 | 유효해 보이는 토큰을 만들 수 있다. 영향 범위는 해당 NRF를 신뢰하는 NF 전체로 넓다 |
| E. 자격 증명을 이용한 토큰 요청 | 호출하는 NF의 인증서·키 확보 | NRF가 인증서 검증을 통과시키고 발급 정책이 요청한 서비스를 허용 | 정상 NF처럼 토큰을 발급받는다(06-01) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant C as 호출하는 NF
    participant N as NRF
    participant P as 제공하는 NF
    participant X as 공격자
    C->>N: 토큰 요청
    N-->>C: 접근 토큰
    Note over X: 토큰 확보 또는 약한 검증 지점 발견
    X->>P: 토큰과 함께 서비스 요청
    alt 모든 검증 항목 적용
        Note over P: 서명·만료·대상·범위·호출자 확인
        P-->>X: 확인 실패 시 거부
    else 일부 항목 생략
        P-->>X: 조건이 맞으면 응답
    end
```

텍스트 설명: 호출하는 NF가 NRF에서 접근 토큰을 받는 것은 정상 절차다. 공격자가 토큰을 확보하거나 검증이 약한 제공자를 찾았을 때, 제공하는 NF가 서명·만료·대상·범위·호출자 확인을 모두 적용하면 확인 실패 시 거부된다. 일부 항목을 생략하는 구성이면 조건이 맞을 때 응답이 나간다. 이 그림은 설명용 모델이며 실제 검증 항목과 거부 방식은 규격과 구성에 따라 다르다.

- 토큰을 가졌다는 사실만으로 호출이 성공하는 것은 아니다. 대상 서비스, 범위, 유효기간, 호출자 확인, 전송 계층의 상호 인증이 모두 조건이다.
- 이 문서는 토큰 구성·위조 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 인가(Authorization) | 허용되지 않은 NF나 공격자가 토큰의 범위 안에서 서비스를 호출할 수 있다 | 토큰이 받아들여지는 경우에 한한다. 호출 가능한 서비스는 토큰의 범위와 제공하는 NF의 서비스 종류에 따라 다르다 |
| 기밀성(Confidentiality) | 호출 가능한 서비스가 가입 데이터·정책 같은 정보를 반환하면 정보가 노출될 수 있다 | 해당 서비스가 범위에 포함되고 제공하는 NF가 다른 접근 통제(Access Control) 없이 응답하는 경우 |
| 무결성(Integrity) | 상태를 바꾸는 서비스를 호출하면 데이터·정책이 변경될 수 있다 | 범위에 쓰기·변경 작업이 포함된 경우 |
| 가용성(Availability) | 토큰을 쓴 호출이 자원을 소모시키거나 세션·등록 상태를 바꿀 수 있다 | 범위 안에서 그런 서비스가 호출 가능한 경우 |
| 신뢰의 확산 | NRF 서명 키 침해(시나리오 D)는 그 NRF를 신뢰하는 NF 전체의 인가 판단에 영향을 준다 | NRF 서명 키에 접근한 경우 |

- 영향의 크기는 **토큰이 어떤 서비스에, 얼마나 넓은 범위로, 얼마 동안** 유효한지에 달려 있다. 짧은 유효기간과 좁은 범위는 한 토큰의 피해를 줄이지만, 검증을 생략하는 제공자에게는 도움이 되지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 제공하는 쪽의 전체 검증(무결성·만료·대상·범위, 토큰의 호출자 식별 정보 확인) | 표준이 정의한 수단 | 제공하는 쪽이 항목을 빠짐없이 구현·적용해야 한다. 한 항목이라도 생략하면 그 부분의 통제가 약해진다 |
| 토큰 범위와 유효기간의 최소화 | 사업자 운영(보안 권고) | 탈취·오용의 피해를 줄인다. 표준이 값을 일률로 정하지 않으므로 사업자가 기준을 정한다 |
| NRF의 발급 정책(어떤 NF가 어떤 서비스의 토큰을 받을 수 있는가) | 사업자 운영 | 시나리오 C·E의 영향 범위를 줄인다. 정책이 현재 호출 관계와 맞는지 주기적으로 대조해야 한다 |
| NRF 서명 키 보호와 교체 | 사업자 운영 | 시나리오 D를 줄인다. 키 관리가 약하면 효과가 없다 |
| NF 자격 증명의 수명주기 관리(발급·갱신·폐기 확인), 키 보호 | 사업자 운영 | 시나리오 E를 줄인다 → [PKI & Certificates](../../../security-fundamentals/pki-identity/pki-certificates.md) |
| 토큰의 로그·오류 메시지·덤프 노출 방지 | 구현·운영 | 시나리오 A의 공급원을 줄인다 |
| 전송 계층 보호(TLS:Transport Layer Security)와 상호 인증 적용 | 표준이 정의한 수단 | 전달 중 노출과 호출자 위조를 줄인다. 호출 권한은 별도 통제다 → [TLS Overview](../../../security-fundamentals/cryptography/tls-overview.md) |
| 개별 호출자 신원의 추가 인증(CCA) 적용 검토 | 표준이 정의한 선택 수단, 사업자 정책 | 특정 호출 NF 인스턴스만 허용해야 하거나 간접 통신의 구간별 인증만으로 부족할 때 시나리오 A·E를 줄인다. 적용은 선택적이며 사업자 정책에 따른다 |
| 간접 통신·로밍 경로에서 누가 무엇을 검증하는지 명확화 | 사업자 운영 | 중계 기능이 제공하는 쪽 검증을 대신한다고 가정하지 않는다 |

### 6.2 탐지

- 토큰 검증 실패(서명 불일치, 만료, 범위 밖, 대상 불일치)의 급증과 반복 시도를 기록하고 본다.
- 평소 호출하지 않던 NF가 새로 토큰을 요청하거나 호출하는지 본다.
- 같은 토큰이 서로 다른 출발지에서 쓰이는지, 발급량과 사용량이 어긋나는지 비교한다.
- NRF의 발급 정책·서명 키·등록 정보 변경 이력을 감사한다.

### 6.3 점검

- 제공하는 NF가 어느 검증 항목을 실제로 적용하는지, 토큰 없이 받아들이는 서비스가 있는지, 발급되는 토큰의 범위와 유효기간이 필요 수준인지, 토큰이 로그에 남는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **토큰 기반 인가를 쓰는 서비스**와 **정적 인가(로컬 정책)로 받는 서비스**를 나눠 적는다. 토큰이 없는 호출 자체를 표준 위반으로 보고하지 않으며(정적 인가에서도 제공하는 쪽의 로컬 정책 확인은 필요), 해당 서비스의 적용 인가 방식과 정책이 맞는지로 판단한다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 토큰 기반 인가, 서비스 기반 인터페이스(SBI:Service-Based Interface) 보안 |
| 3GPP | *3GPP TS 29.510* | NRF 서비스(접근 토큰 발급) |
| 3GPP | *3GPP TS 29.500* | 서비스 기반 인터페이스 일반 사항 |
| IETF | *RFC 6749*, *RFC 7519*, *RFC 7515* | OAuth 2.0, JSON Web Token, JSON Web Signature |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) 자료 | 5G 규격의 보안 기능 정리 |
| 논문 | P3 | SBA 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 토큰 기반 인가와 NRF의 역할
- [Token Security](../../../security-fundamentals/pki-identity/token-security.md) — 토큰 일반 위협
- [06-01 NF Impersonation](06-01-NF_Impersonation.md) — 망 기능 가장과 신뢰 남용
- [06-03 NRF Compromise](06-03-NRF_Compromise.md) — 탐색·저장소 기능 오염과 침해
- [Security Risks 06. SBA](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 29.510*, *TS 29.500*.
- IETF, *RFC 6749*, *RFC 7519*, *RFC 7515*.
- NIST CSWP 36E, ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
