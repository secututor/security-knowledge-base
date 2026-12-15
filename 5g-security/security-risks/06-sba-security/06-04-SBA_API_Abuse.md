# 06-04. SBA API Abuse (서비스 API 권한 악용과 입력 조작)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

SBA API Abuse(서비스 API 권한 악용)는 5G 코어의 서비스 기반 인터페이스(SBI:Service-Based Interface)에서 **인증·인가(Authorization)를 통과한 호출자(NF Service Consumer)가 허용된 API를 의도 밖으로 쓰거나, API 입력값을 조작해 제공하는 쪽(NF Service Producer)의 처리를 흔드는 위협**이다. 서비스 기반 인터페이스의 API는 HTTP 위의 자원·연산(Resource·Operation)과 JSON 본문으로 정의되므로, 일반 웹 API의 인가 결함과 입력 처리 결함이 망 기능(NF:Network Function) 사이 호출에도 그대로 나타날 수 있다.

- 호출자는 세 부류다. 코어 안의 다른 망 기능, 로밍 상대 사업자의 망 기능(경계 보호 기능(SEPP:Security Edge Protection Proxy) 경유), 노출 기능(NEF:Network Exposure Function)을 거치는 외부 응용 기능(AF:Application Function)이다.
- 이 문서는 06-04 SBA API Abuse와 함께 06-05 API Parameter Manipulation(API 입력값 조작)을 다룬다. 두 이슈는 **정상 호출 경로 위에서 API의 허용 범위와 입력 처리를 공격하는 위협**이라는 점이 같다.
- 접근 토큰(Access Token) 자체의 탈취·위조·과다 발급은 [06-06 OAuth Token Abuse](06-06-OAuth_Token_Abuse.md), 남의 신원(Identity)으로 호출하는 가장은 [06-01 NF Impersonation](06-01-NF_Impersonation.md), 요청량과 프로토콜 상태를 이용한 자원 고갈(Resource Exhaustion)은 [06-07 HTTP/2 DoS](06-07-HTTP2_DoS.md), 가입자 데이터 저장 지점의 노출은 [05-04 UDM Data Exposure](../05-core-security/05-04-UDM_Data_Exposure.md), 정책 요청의 악용은 [05-07 PCF Manipulation](../05-core-security/05-07-PCF_Manipulation.md)에서 다룬다.
- 한 번의 호출이 묻는 보호 질문은 [SBA & Network Domain Security 2.2 한 번의 호출이 묻는 네 가지](../../fundamentals/sba-network-domain-security.md#22-한-번의-호출이-묻는-네-가지)에 있다. 이 문서는 그 가운데 **인가의 세분화와 요청 내용 자체**를 다룬다. 일반 API의 인가 결함 유형은 [API Security](../../../security-fundamentals/web-app-security/api-security.md)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 공격이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 망 기능 서비스 API | 가입 정보 조회, 세션 관리(Session Management), 정책 요청 같은 연산 | 3GPP는 서비스 API를 OpenAPI 명세로 정의하고, 자원·연산 설계 원칙을 *3GPP TS 29.501*에 둔다 |
| 가입자·세션을 가리키는 자원 | 가입자 식별자, 세션 식별자를 담은 자원 경로(resource URI) | 같은 API로 여러 가입자의 자원에 접근할 수 있다 |
| 요청 본문과 매개변수 | JSON 본문, 질의 매개변수(Query parameter), 헤더 | 일부 서비스는 NAS·NGAP 메시지 같은 이진 데이터를 다중 부분 본문(multipart body)에 함께 싣는다 |
| 구독과 알림(Subscribe/Notify) | 상태 변화 구독, 알림을 받을 주소 | 제공하는 쪽이 구독 요청에 담긴 주소로 알림을 보낸다 |
| 노출 API(Exposure API) | 외부 응용 기능에 개방된 단말 상태·이벤트, 품질·경로 영향 요청 | NEF가 외부 응용 기능의 요청을 인증·인가해 내부 망 기능으로 전달한다 |
| 로밍 경계의 요청 | 방문망(Visited Network) 망 기능이 홈망(Home Network)에 보내는 요청 | 사업자 사이 요청은 SEPP를 지난다 |

- 핵심 표면은 **인가를 통과한 뒤에 남는 판단**, 즉 이 호출자가 이 가입자의 이 자원에 이 연산을 해도 되는지, 그리고 요청 값이 처리해도 안전한지다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 서비스 수준 인가와 개별 요청 | 접근 토큰의 허용 범위는 서비스 이름만으로 접근을 허용하는 방식과, 서비스 이름에 특정 자원·연산을 더해 지정하는 방식으로 구성할 수 있고, 어느 수준을 요구할지는 제공하는 쪽의 로컬 설정에 따른다. 서비스를 호출할 권한이 있다는 것이 **특정 가입자·자원에 대한 개별 요청의 정당성**까지 자동으로 보장하지는 않으므로, 제공하는 쪽이 API의 목적에 따라 가입자 문맥(현재 서빙 관계 등)과 요청 대상을 따로 확인해야 한다 | 표준 구조와 구현 | 해당 서비스를 호출할 권한을 가진 망 기능의 침해, 제공하는 쪽의 요청 단위 확인 미흡 |
| 넓은 인가 설정 | 토큰 범위(Token scope)나 정적 인가 정책(static authorization policy)이 필요 이상의 호출자·연산을 허용한다 | 사업자 설정 | 넓은 인가 설정과 호출자 침해 → [06-06](06-06-OAuth_Token_Abuse.md) |
| 노출 기능의 허용 범위 | NEF는 외부 응용 기능을 인증하고 요청을 인가하며, API에 따라 외부 식별자(External Identifier)와 내부 식별자를 대응시키고, 사업자 정책에 따라 망 기능·가입자 정보와 내부 구성 정보를 제한적으로 노출한다. 모든 API가 같은 식별자 변환을 거치는 것은 아니다. 응용 기능별로 어떤 단말·단말 집단(UE group), 어떤 API와 정보 범위를 허용할지는 사업자 정책과 응용 기능별 권한 설정에 따른다 | 표준 구조와 사업자 설정 | 응용 기능의 침해나 오남용, 필요 이상의 허용 범위 |
| 입력 검증(Input Validation) 미흡 | OpenAPI 명세가 형식·범위를 정의하지만, 제공하는 쪽이 형식·길이·범위·알 수 없는 필드·다른 자원 참조를 실제로 검증하는지는 구현에 달려 있다 | 구현 결함 | 해당 API에 요청을 보낼 수 있는 위치 |
| 알림 주소(notification URI)의 신뢰 | 구독 요청의 알림 주소를 호출자 신원이나 허용 목록(Allowlist)과 대조하지 않으면, 알림이 의도하지 않은 곳으로 가거나 제공하는 쪽이 내부 주소로 요청을 보내는 위험(SSRF:Server-Side Request Forgery와 비슷한 위험)이 생길 수 있다. 알림 주소를 쓰는 구조 자체가 취약점(Vulnerability)은 아니며, 위험은 주소 검증과 허용 범위 제한이 부족할 때 생긴다. 알림을 보낼 때 받는 쪽의 TLS(Transport Layer Security) 서버 인증서를 검증하면 상대 신원 확인에 도움이 되지만, 신뢰된 인증서를 가진 내부 서비스 주소나 이름 해석(Name Resolution)을 바꾸는 우회가 있을 수 있어 주소 검증, DNS(Domain Name System)·IP 주소 필터링, 내보내기(egress) 통제를 대체하지는 않는다 | 구현·사업자 설정 | 구독 생성 권한, 알림 주소 검증·송신 범위 제한 미흡 |
| 이진 컨테이너와 복합 본문 처리 | 다중 부분 본문 안의 이진 메시지는 별도 해석기(Parser)를 거친다. 해석기의 결함은 HTTP·JSON 계층의 검증으로 걸러지지 않는다 | 구현 결함 | 해당 결함과 요청을 보낼 수 있는 위치 |
| 로밍 상대가 보낸 값 | SEPP는 메시지 보호·검증과 정책을 적용하지만, 홈망 제공자(NF Service Producer)가 방문망 요청의 내용(가입자, 요청 범위)이 업무상 정당한지까지 SEPP에 맡길 수는 없다 | 사업자 설정과 파트너 정책 | 로밍 상대 쪽의 침해나 오남용 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 서비스 수준 인가와 OpenAPI 기반 명세는 표준 구조이고, 위험을 가르는 것은 인가의 세분화, 제공하는 쪽의 요청 단위 확인, 입력 검증, 노출 범위 설정이다.
- 이 문서는 세 단계를 나눠 본다. 망 기능 인증은 호출자가 누구인지, 서비스 접근 인가는 그 호출자가 이 서비스·API를 써도 되는지, 요청별 인가는 이 가입자·세션·자원에 대한 이번 요청이 정당한지를 확인한다. 앞의 두 단계를 통과해도 세 번째 단계가 자동으로 충족되지는 않는다. 요청별 확인의 구체적인 항목은 모든 망 기능에 하나로 정해져 있지 않으며 서비스별 절차와 API에 따른다.
- 요청 내용의 검증과 API 남용 방지는 5G 표준의 보호 구조 밖에 있는 구현·운영 통제(Security Control)다([SBA & Network Domain Security 3.7 남는 한계](../../fundamentals/sba-network-domain-security.md#37-남는-한계)).

**4G와의 차이.** 4G 코어의 망 요소(Network Element)는 정해진 인터페이스에서 Diameter 메시지의 속성 값(AVP)을 주고받았고, 외부 개방(Network exposure)은 SCEF(Service Capability Exposure Function)가 맡았고, 5G의 NEF가 이를 이어받아 서비스 기반 구조에 맞게 확장했다. 속성 값 조작과 넓은 허용은 4G에도 있던 문제다. 5G는 망 기능 사이 호출이 HTTP 기반 API로 바뀌면서, 객체 수준 인가 결함(BOLA:Broken Object Level Authorization)이나 입력 검증 결함 같은 **일반 웹 API의 결함 유형과 그 시험 방법**이 코어 안에도 적용되게 되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 다른 가입자 자원 조회 | 조회 권한을 가진 망 기능의 침해 | 제공하는 쪽이 서비스 수준 인가만 확인하고 가입자 문맥을 확인하지 않음 | 여러 가입자의 가입 정보·상태 → [05-04](../05-core-security/05-04-UDM_Data_Exposure.md) |
| B. 허용 밖 연산 호출 | 같은 서비스의 조회 권한만 필요한 망 기능의 침해 | 범위가 서비스 수준이고 제공하는 쪽이 연산별 권한을 나누지 않음 | 변경·삭제 연산 실행, 가입자·세션 상태 변경 |
| C. 노출 API 과다 사용 | 외부 응용 기능의 침해나 악의적 협약 상대 | NEF의 응용 기능별 허용 대상·API·한도가 넓음 | 많은 단말의 상태·이벤트 수집, 품질·경로 요청 → [05-07](../05-core-security/05-07-PCF_Manipulation.md) |
| D. 입력값 조작 | 해당 API에 요청을 보낼 수 있는 위치(인증·인가 통과 또는 보호 미적용 구성) | 제공하는 쪽의 입력 검증이나 해석기에 결함이 있음 | 잘못된 상태 처리, 망 기능 장애 → [06-07](06-07-HTTP2_DoS.md) |
| E. 알림 주소 조작 | 구독 생성 권한을 가진 망 기능의 침해 | 알림 주소 검증과 송신 범위 제한(DNS·IP 주소 필터링, 내보내기 통제)이 약함 | 다른 가입자의 상태 알림 수신, 내부 주소로의 요청 유발 |
| F. 로밍 경로의 과다 요청 | 로밍 상대 쪽의 침해나 오남용 | SEPP 정책과 홈망 제공자의 요청 단위 확인이 약함 | 홈망 가입자 정보 조회, 홈망 처리 부담 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 침해된 호출 NF
    participant P as 제공하는 NF
    X->>P: TLS 연결 + 접근 토큰 (서비스 범위)
    X->>P: 가입자 B의 자원 조회 요청
    Note over P: 1. 토큰 서명·대상·범위 확인 → 통과
    Note over P: 2. 가입자 B와 호출자의 관계 확인<br/>생략하면 응답
    P-->>X: 가입자 B의 정보 또는 거부
```

텍스트 설명: 침해된 망 기능이 정상 TLS 연결과 유효한 접근 토큰으로 제공하는 쪽에 다른 가입자 B의 자원을 요청한다. 제공하는 쪽의 첫 확인(토큰의 서명·대상·범위)은 통과한다. 토큰은 서비스를 호출할 권한을 보여 줄 뿐이므로, 제공하는 쪽이 두 번째 확인으로 가입자 B와 호출자의 관계(예: 호출자가 그 가입자를 현재 서빙하는지)를 보지 않으면 요청에 응답하게 된다. 이 그림은 설명용 모델이며 실제 확인 항목은 서비스와 구현에 따라 다르다.

- 시나리오 A·B·E는 **인가를 통과한 망 기능의 침해**를, C는 **외부 응용 기능 지위**를, D는 **API에 요청을 보낼 수 있는 위치**를, F는 **로밍 상대 쪽 위치**를 전제로 한다. 인증·인가가 적용되지 않은 구성에서는 D의 출발점이 넓어진다.
- 이 문서는 요청 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 가입자의 가입 정보·위치·상태 노출 | 시나리오 A·C·E·F에서 요청 단위 확인이나 노출 범위 제한이 약한 경우 |
| 무결성(Integrity) | 가입자·세션·정책 상태의 부당한 변경 | 시나리오 B·D에서 연산별 권한이나 입력 검증이 약한 경우 |
| 가용성(Availability) | 처리 결함에 따른 망 기능 장애 | 시나리오 D에서 해석기·처리 로직의 결함을 건드린 경우 |
| 영향 범위 | 침해된 호출자가 쓸 수 있는 API와 그 API가 닿는 가입자 | 인가 세분화와 제공하는 쪽 확인 수준에 따라 다르다 |

- 영향의 크기는 **호출자가 가진 인가 범위, 제공하는 쪽이 요청 단위로 무엇을 더 확인하는가, 입력 처리의 견고성(Robustness)**에 달려 있다. API가 제공하지 않는 기능은 이 위협만으로 얻을 수 없다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 서비스 기반 인터페이스의 상호 인증(Mutual Authentication)·전송 보호와 서비스 인가 | 표준이 정의한 수단, 적용은 사업자 설정 | 알 수 없는 호출자를 막는다. 인가를 통과한 침해된 호출자는 막지 못한다 → [06-06](06-06-OAuth_Token_Abuse.md) |
| 인가 범위 세분화(지원하는 서비스에서 자원·연산 수준 범위), 정적 인가 정책 최소화 | 표준이 정의한 선택과 사업자 설정 | 시나리오 B의 범위를 줄인다. 세분화 수준은 제공하는 쪽 설정에 따른다 |
| 제공하는 쪽의 요청 단위 확인(가입자 문맥, 현재 서빙 관계, 연산별 조건) | 구현과 사업자 설정 | 시나리오 A·E를 줄인다. 확인 기준과 범위는 서비스와 구현에 따라 다르다 |
| 노출 기능의 응용 기능별 허용 대상·API·한도 최소화, 외부 식별자 사용 | 표준이 정의한 구조, 허용 범위는 사업자 설정과 협약 | 시나리오 C를 줄인다. 허용된 범위 안의 악의적 요청은 남는다 |
| 명세 기반 입력 검증(형식·길이·범위·알 수 없는 필드 처리)과 이진 컨테이너 해석기 강화 | 구현 | 시나리오 D를 줄인다. 형식상 정상인 악의적 값은 업무 규칙 검증이 따로 필요하다 |
| 알림 주소 검증(호출자 신원·허용 목록 대조), DNS·IP 주소 필터링(사설·루프백·링크 로컬 주소 우회 차단), 내보내기 통제, 알림 전송 시 받는 쪽 인증 | 구현·사업자 설정 | 시나리오 E를 줄인다. 받는 쪽 인증서 검증만으로는 내부 주소 접근을 막지 못한다 |
| 로밍 경계 정책과 홈망 제공자의 요청 단위 확인 | 표준이 정의한 SEPP 기능, 정책은 사업자와 파트너 협약 | 시나리오 F를 줄인다. SEPP 정책이 업무상 정당성 판단을 대신하지는 않는다 |
| 제품 보안 보증(Security Assurance)의 견고성·퍼징 시험 | 표준이 정의한 공통 시험 항목, 실제 시험 범위와 대상은 제품 유형과 해당 제품 보안 보증 규격에 따름 | 출시 전 입력 처리 결함을 줄인다. 모든 API의 모든 입력을 시험한다는 뜻은 아니며, 시험 범위 밖의 결함은 남는다 → [5G Security in Practice 3.1 제품 보안 보증](../../fundamentals/5g-security-in-practice.md#31-제품-보안-보증) |

### 6.2 탐지

- 호출자별로 조회한 가입자 수, 연산 종류, 요청 실패율을 기준선(Baseline)과 비교한다. 서빙 관계가 없는 가입자에 대한 요청이 늘면 시나리오 A를 의심한다.
- 입력 검증 실패와 해석 오류를 기록하고, 특정 호출자에 몰리는지 본다.
- 구독의 알림 주소가 등록된 망 기능 주소와 다르거나 자주 바뀌는지 본다.
- 노출 기능에서 응용 기능별 요청량과 대상 단말 수를 감시한다.

### 6.3 점검

- 서비스별 인가 범위, 제공하는 쪽의 요청 단위 확인, 입력 검증, 알림 주소 검증, 노출 허용 범위, 로밍 경계 정책을 점검한다. 두 호출자로 서로의 가입자 자원을 요청해 보는 방식은 [API Security 5.3 시험](../../../security-fundamentals/web-app-security/api-security.md#53-시험)의 객체 수준 인가 시험과 같다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(서비스 수준 인가, OpenAPI 명세)**와 **구현·사업자 설정(세분화, 요청 단위 확인, 입력 검증, 노출 범위)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 29.500* | 서비스 기반 인터페이스의 기술 구현(HTTP 사용, 다중 부분 본문, 구독·알림) |
| 3GPP | *3GPP TS 29.501* | 서비스 API 설계 원칙과 OpenAPI 명세 |
| 3GPP | *3GPP TS 33.501* | 서비스 기반 인터페이스 보호, 토큰 기반 인가, 노출 기능 보안, SEPP |
| 3GPP | *3GPP TS 23.501*, *3GPP TS 29.522* | 노출 기능 구조와 노출 API |
| 3GPP | *3GPP TS 33.117* | 제품 보안 보증의 공통 시험(견고성·퍼징 포함) |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(5G Security Controls Matrix) | API 보호 통제 |
| 논문 | P3 | SBA 위협 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 호출 보호와 남는 한계
- [API Security](../../../security-fundamentals/web-app-security/api-security.md) — 일반 API의 인가·입력 결함
- [06-06 OAuth Token Abuse](06-06-OAuth_Token_Abuse.md) — 접근 토큰 남용
- [06-01 NF Impersonation](06-01-NF_Impersonation.md) — 망 기능 가장
- [06-07 HTTP/2 DoS](06-07-HTTP2_DoS.md) — 서비스 기반 인터페이스 서비스 거부
- [05-04 UDM Data Exposure](../05-core-security/05-04-UDM_Data_Exposure.md), [05-07 PCF Manipulation](../05-core-security/05-07-PCF_Manipulation.md) — API 악용이 닿는 대표 기능
- [Security Risks 06. SBA](README.md)

## 출처

- 3GPP, *TS 29.500*, *TS 29.501*, *TS 33.501*, *TS 23.501*, *TS 29.522*, *TS 33.117*.
- NIST CSWP 36E, ENISA 5G 통제 매트릭스 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
