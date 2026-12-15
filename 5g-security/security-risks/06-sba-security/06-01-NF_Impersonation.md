# 06-01. NF Impersonation (망 기능 가장과 신뢰 남용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

NF Impersonation(망 기능 가장)은 공격자가 5G 코어의 정상 망 기능(NF:Network Function)인 것처럼 **다른 망 기능을 호출하거나 호출을 받아**, 그 기능에게 허용된 서비스와 데이터에 접근하려는 위협이다. 서비스 기반 인터페이스(SBI:Service-Based Interface)에서 상대 망 기능이 누구인지는 TLS(Transport Layer Security) 등을 이용한 상호 인증(Mutual Authentication)으로 확인하고, 무엇을 호출할 수 있는지는 인가(Authorization)로 정한다. 가장은 이 두 확인 가운데 **상대 확인**을 노린다.

- 가장이 성립하는 대표 경로는 정상 망 기능의 인증서·키 유출, 상대 인증서 검증의 약한 설정, 전송 계층 보호를 쓰지 않는 구성의 암묵적 신뢰(Implicit Trust), 중계 기능(SCP:Service Communication Proxy)을 거치는 간접 통신(Indirect Communication)의 신뢰 가정이다.
- 이 문서는 06-01 NF Impersonation과 함께 06-10 Inter-NF Trust Abuse(망 기능 사이 신뢰 남용)를 다룬다. 가장은 **남의 신원(Identity)을 쓰는 것**이고 신뢰 남용은 **침해된 정상 기능이 자기 신원으로 허용 범위를 넘보는 것**이지만, 둘 다 **망 기능 사이의 신뢰 확인이 어디서 끝나는가**의 문제라는 점이 같다.
- 접근 토큰(Access Token) 자체의 탈취·위조·과다 발급은 [06-06 OAuth Token Abuse](06-06-OAuth_Token_Abuse.md), 탐색·저장소 기능(NRF:Network Repository Function)의 오염과 침해는 [06-03 NRF Compromise](06-03-NRF_Compromise.md), 정상 API 권한의 악용과 입력 조작(Parameter Manipulation)은 [06-04 SBA API Abuse](06-04-SBA_API_Abuse.md), 기지국이 코어를 상대로 하는 가장은 [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md)에서 다룬다.
- 상호 인증과 간접 통신의 구조는 [SBA & Network Domain Security 3.1 상호 인증과 전송 보호](../../fundamentals/sba-network-domain-security.md#31-상호-인증과-전송-보호)와 [3.4 간접 통신과 SCP](../../fundamentals/sba-network-domain-security.md#34-간접-통신과-scp)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 가장이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 망 기능의 인증서와 개인키 | 상호 인증의 근거 | 망 기능 인스턴스 식별자(NF Instance ID, 대체 이름(SAN:Subject Alternative Name)의 URI(Uniform Resource Identifier) 형식), 망 기능 종류(확장 필드(Certificate extension)), 서버 인증서의 서비스 API(Application Programming Interface) 루트 주소(권고) 같은 신원 정보를 담은 인증서 |
| 상대 인증서 검증 | 신뢰 체인(Chain of Trust), 신원 대조, 폐기 확인(Revocation Check) | 인증서가 유효해도 기대한 상대인지 따로 확인해야 한다 |
| 암묵적 신뢰 구성 | 전송 계층 보호를 쓰지 않는 직접 통신(Direct Communication) 구간 | 이 경우 규격은 IP 계층 망 도메인 보안(NDS/IP:Network Domain Security for IP)이나 물리적 보안에 의한 암묵적 인증(Implicit Authentication)을 허용한다. TLS 기반 종단 간(End-to-end) 상호 인증과 같지 않다 |
| 간접 통신 경로 | 중계 기능(SCP:Service Communication Proxy)을 거치는 호출 | 구간별 인증(Hop-by-hop authentication)이 기본이라 호출자(NF Service Consumer)와 제공자(NF Service Producer) 사이 직접 인증과 다르다 |
| 호출자 식별 정보 | 토큰의 호출자 정보, 선택적인 호출자 인증 정보(CCA:Client Credentials Assertion) | 제공하는 쪽(NF Service Producer)이 호출자를 확인하는 근거 |
| 망 기능 사이 신뢰 관계(Trust Relationship) | 정적 인가 정책(static authorization policy), 서비스 허용 목록(Allowlist) | 신뢰 남용의 대상 |

- 핵심 표면은 **상대 망 기능의 신원을 확인하는 지점**과 **한번 신뢰한 상대에게 허용하는 범위**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 자격 증명의 유출 | 망 기능의 인증서·개인키가 이미지·설정·저장소·백업에서 유출되면, 공격자가 그 망 기능으로 상호 인증을 통과한다 | 구현·운영 | 자격 증명(Credential)에 대한 접근, 인증서가 유효하고 폐기되지 않음 |
| 상대 신원 대조의 생략 | 인증서의 신뢰 체인 검증만으로는 망 기능 인스턴스의 신원 확인이 끝나지 않는다. 인증서 대체 이름의 인스턴스 식별자와 서비스 신원(Service Identity)이 기대한 상대와 맞는지 확인하지 않으면, 같은 인증 기관(CA:Certificate Authority)이 발급한 다른 망 기능의 인증서로 위장할 여지가 생긴다. 인증서에 인스턴스 식별자가 없으면 받는 쪽은 인증서로 인스턴스 신원을 안전하게 확인할 수 없다 | 구현·사업자 설정 | 같은 인증 기관이 발급한 다른 인증서를 가진 공격자 |
| 암묵적 신뢰 구성 | 직접 통신에서 전송 계층 보호를 쓰지 않는 경우 규격은 NDS/IP나 물리적 보안에 의한 암묵적 인증을 허용한다. 이 방식은 TLS 기반 종단 간 상호 인증과 같지 않으므로, 그 수단이 실제로 보장하는 범위를 넘어 신뢰하면 같은 구간에 도달한 공격자가 망 기능처럼 행동할 수 있다 | 표준이 허용한 구성과 사업자 설정 | 해당 구간의 전송망(Transport Network)에 도달, 하위 수단의 범위가 실제 배치와 맞지 않음 |
| 간접 통신의 신뢰 가정 | 간접 통신에서는 망 기능과 중계 기능 사이의 구간별 인증이 기본이다. 제공하는 쪽이 중계 기능을 믿고 원래 호출자 확인을 생략하면, 중계 기능에 요청을 넣을 수 있는 공격자가 다른 호출자처럼 보일 수 있다. 원래 호출자를 따로 인증하는 수단(CCA:Client Credentials Assertion)은 선택적이고 사업자 정책에 따른다 | 표준이 허용한 구성과 사업자 설정 | 중계 기능의 침해나 중계 기능에 요청을 넣을 수 있는 위치 |
| 넓은 신뢰 관계 | 정적 인가 정책이나 토큰 발급 정책이 망 기능에 필요 이상의 서비스를 허용한다. 침해된 정상 기능은 자기 신원으로 그 범위를 모두 쓸 수 있다 | 사업자 설정 | 정상 망 기능 하나의 침해 |
| 평평한 내부망(Flat Network) | 코어 망 기능이 서로 제한 없이 도달할 수 있으면, 한 기능의 침해가 다른 기능에 대한 직접 요청으로 이어진다 | 사업자 설계 | 망 분리·도달 제한이 없음 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 암묵적 인증 구성과 간접 통신의 구간별 인증은 표준이 허용한 선택이고, 위험을 가르는 것은 하위 수단의 실제 범위, 신원 대조, 인가 범위다.
- 상호 인증은 **상대가 누구인지**에, 인가는 **무엇을 할 수 있는지**에 답한다. 상호 인증이 확실해도 넓은 인가는 신뢰 남용을 막지 못하고, 인가가 좁아도 상호 인증이 약하면 가장으로 그 인가를 얻을 수 있다.

**4G와의 차이.** 4G 코어는 노드 사이 정해진 인터페이스와 Diameter·GTP(GPRS Tunnelling Protocol) 같은 프로토콜로 연결되었고, 노드 사이 보호는 IP 계층 망 도메인 보안과 망 분리에 주로 의존했다. 5G는 망 기능 인증과 서비스 접근 인가를 아키텍처에 명시하고 TLS와 OAuth(Open Authorization) 2.0 기반 절차를 정의했다. 다만 실제 전송 계층 보호 방식은 사업자 구성에 따르며, NDS/IP나 물리적 보안에 의한 암묵적 인증도 허용되므로 TLS 상호 인증이 항상 적용된다고 볼 수는 없다. 4G의 보호도 인터페이스와 사업자 구성에 따라 달랐다. 대신 호출 관계가 유연해져, 어떤 망 기능이 어떤 서비스를 부를 수 있는지를 사업자가 명시적으로 제한해야 한다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 유출된 자격 증명으로 가장 | 정상 망 기능의 인증서·개인키 확보, 서비스 인터페이스 도달 | 인증서가 유효하고 폐기 확인을 통과, 인가 정책이 그 망 기능에 해당 서비스를 허용 | 그 망 기능의 권한으로 서비스 호출, 토큰 발급 → [06-06](06-06-OAuth_Token_Abuse.md) |
| B. 신원 대조 생략의 악용 | 같은 인증 기관이 발급한 다른 인증서 보유 | 제공하는 쪽이 인증서 신원과 기대 상대를 대조하지 않음 | 다른 종류·인스턴스의 망 기능처럼 호출 |
| C. 암묵적 신뢰 구간의 가장 | 전송 계층 보호를 쓰지 않는 구간의 전송망 위치 | 하위 수단이 실제로 그 구간을 보호하지 않음 | 망 기능처럼 요청 전송. 토큰 기반 인가를 쓰면 유효한 토큰도 필요하다 |
| D. 중계 경로의 호출자 위장 | 중계 기능의 침해나 중계 기능에 요청을 넣을 수 있는 위치 | 제공하는 쪽이 원래 호출자를 따로 확인하지 않음 | 다른 호출자의 권한으로 보이는 요청 |
| E. 침해된 정상 기능의 신뢰 남용 | 정상 망 기능 하나의 침해 | 인가 범위가 넓고 내부망 도달이 제한되지 않음 | 자기 신원으로 허용된 모든 서비스 호출, 다른 기능에 대한 정찰과 접근 확대 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격자 (유출 인증서)
    participant P as 제공하는 NF
    X->>P: TLS 연결 (유출된 인증서 제시)
    alt 신뢰 체인·폐기·신원 대조 모두 확인
        Note over P: 폐기되었거나 기대 상대가 아니면 거부
        P-->>X: 연결 거부
    else 신뢰 체인만 확인
        P-->>X: 연결 수립
        X->>P: 서비스 요청 (+ 토큰)
        Note over P: 인가 확인 (토큰 또는 로컬 정책)
        P-->>X: 허용 범위면 응답
    end
```

텍스트 설명: 공격자가 유출된 인증서로 제공하는 망 기능에 TLS 연결을 시도한다. 제공하는 쪽이 신뢰 체인, 폐기 여부, 인증서 신원이 기대한 상대인지를 모두 확인하면 폐기되었거나 기대 상대가 아닌 경우 연결을 거부한다. 신뢰 체인만 확인하면 연결이 수립되고, 공격자의 요청은 인가 확인(토큰이나 로컬 정책)을 거쳐 허용 범위 안이면 응답을 받는다. 그래서 가장이 성공해도 얻는 것은 가장한 망 기능의 인가 범위에 한정된다. 이 그림은 설명용 모델이며 실제 확인 항목과 순서는 구성에 따른다.

- 시나리오 A·B는 **자격 증명 확보와 서비스 인터페이스 도달**을, C·D는 **보호가 하위 수단이나 중계 기능에 맡겨진 경로의 위치**를, E는 **정상 망 기능의 침해**를 전제로 한다.
- 이 문서는 인증서 위조나 요청 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 가장한 망 기능이 받을 수 있는 가입자·망 정보의 노출 | 가장한 기능의 인가 범위 안 |
| 무결성(Integrity) | 가장한 기능 이름으로 보낸 요청에 따른 상태·정책·세션 변경 | 제공하는 쪽이 요청을 받아들인 경우 |
| 가용성(Availability) | 대량 호출, 잘못된 해제·변경에 따른 서비스 방해 | 허용된 서비스에 해제·변경 작업이 포함된 경우 |
| 확산 | 한 기능의 침해가 다른 기능에 대한 접근으로 번짐 | 인가 범위가 넓고 내부망 도달이 제한되지 않은 경우 |

- 영향의 크기는 **가장하거나 침해한 망 기능의 인가 범위**에 달려 있다. 인가가 좁으면 가장에 성공해도 얻는 것이 줄어든다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 서비스 기반 인터페이스의 TLS 상호 인증 | 표준이 정의한 수단. 전송 계층 보호를 쓰지 않으면 NDS/IP·물리적 보안에 의한 암묵적 인증이 허용된다 | 알 수 없는 상대를 막는다. 유출된 정상 자격 증명은 막지 못한다 |
| 상대 인증서의 신원 대조(신뢰 체인에 더해 인스턴스 식별자·서비스 신원)와 폐기 확인 | 인증서 프로파일은 표준이 정의, 대조 적용은 구현과 사업자 설정 | 시나리오 B를 막고 시나리오 A의 유효 기간을 줄인다. 폐기 확인이 실제로 동작해야 한다 |
| 망 기능 자격 증명의 보호와 짧은 수명, 자동 갱신 | 사업자 운영 | 시나리오 A의 가능성과 기간을 줄인다 → [PKI & Certificates](../../../security-fundamentals/pki-identity/pki-certificates.md) |
| 암묵적 신뢰 구성의 범위 검증 | 사업자 설계 | 하위 수단이 실제로 보호하는 구간에서만 암묵적 인증을 쓴다. 범위가 맞지 않으면 TLS를 쓴다 |
| 간접 통신에서 원래 호출자 확인(호출자 인증 정보, 토큰의 호출자 정보 대조) | 표준이 정의한 선택과 사업자 정책 | 시나리오 D를 줄인다. 선택 기능이므로 쓰는지 확인해야 한다 |
| 인가 범위 최소화(망 기능별 허용 서비스 제한) | 사업자 설정 | 시나리오 E의 범위와 가장 성공 시 얻는 것을 줄인다 → [06-06](06-06-OAuth_Token_Abuse.md) |
| 코어 내부망 분리와 도달 제한 | 사업자 설계 | 침해된 기능이 닿을 수 있는 대상을 줄인다 → [Zero Trust](../../../security-fundamentals/security-architecture/zero-trust.md) |

### 6.2 탐지

- 망 기능별 연결 상대와 호출 관계를 기준으로 두고, 기준에 없는 상대·서비스 호출을 찾는다.
- 같은 신원이 동시에 여러 위치에서 나타나거나, 인증서 신원과 토큰의 호출자 정보가 맞지 않는 요청을 찾는다.
- 인증서 검증 실패와 폐기된 인증서 제시 기록을 감시한다.

### 6.3 점검

- TLS 상호 인증의 적용 구간, 상대 인증서의 신원 대조와 폐기 확인, 자격 증명 보관과 수명, 암묵적 신뢰 구성의 범위, 간접 통신의 호출자 확인, 망 기능별 인가 범위, 내부망 분리를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준이 허용한 구성(암묵적 인증, 구간별 인증)**과 **그 구성의 실제 범위·사업자 설정**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | SBA 상호 인증, 간접 통신 보안, 인가 |
| 3GPP | *3GPP TS 33.310* | 망 기능 인증서 프로파일 |
| 3GPP | *3GPP TS 29.500* | 서비스 기반 인터페이스의 기술적 구현 |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) | 3GPP SBA 보안 통제(Security Control)의 해설 |
| 논문 | P3, P4 | SBA 위협(망 기능 위장 포함), 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 상호 인증과 간접 통신
- [06-06 OAuth Token Abuse](06-06-OAuth_Token_Abuse.md) — 접근 토큰 남용
- [06-03 NRF Compromise](06-03-NRF_Compromise.md) — 탐색·저장소 기능 침해
- [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md) — 기지국 가장
- [06-04 SBA API Abuse](06-04-SBA_API_Abuse.md) — 서비스 API 권한 악용
- [Security Risks 06. SBA](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 33.310*, *TS 29.500*.
- NIST CSWP 36E, ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
