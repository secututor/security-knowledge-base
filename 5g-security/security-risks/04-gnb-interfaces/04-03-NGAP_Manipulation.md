# 04-03. NGAP Manipulation (기지국 인터페이스 메시지 변조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, RFC=Request for Comments, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

NGAP Manipulation(기지국 인터페이스 메시지 변조)은 기지국(gNB:next generation NodeB)과 AMF(Access and Mobility Management Function) 사이 제어 프로토콜인 NGAP(NG Application Protocol)이나 기지국 사이 프로토콜인 XnAP(Xn Application Protocol)의 메시지를 **도청·변조·삽입하거나, 정상 지위의 장비가 거짓 내용을 보내** 단말 문맥(UE Context)·보안 설정·이동을 바꾸려는 위협이다. 이 두 프로토콜은 접속 계층 키(AS Keys), 단말 보안 능력(UE Security Capabilities), 사용자 평면(User Plane) 보안 정책(Security Policy), 이동·위치 정보처럼 보안에 직접 쓰이는 정보를 실어 나른다.

- 이 위협의 성립은 **구간 보호와 종단 장비의 신뢰**에 달려 있다. 구간에 암호 보호와 상호 인증(Mutual Authentication)이 적용되어 있으면 중간 위치의 공격자는 메시지를 읽거나 바꾸기 어렵다. 이때 남는 경로는 보호가 끝나는 종단 장비, 곧 침해된 기지국(Compromised gNB)이나 AMF다.
- 이 문서는 04-03 NGAP Manipulation과 함께 04-04 XnAP Attack(기지국 사이 시그널링 공격)을 다룬다. 두 이슈는 **기지국이 망 쪽과 주고받는 제어 메시지의 내용을 공격하는 위협**이라는 점이 같다.
- 정상 기지국으로 위장해 연결을 얻는 것은 [04-01 gNB Impersonation](04-01-gNB_Impersonation.md), 메시지의 양으로 처리 자원을 고갈시키는 것은 [04-02 NGAP Flooding](04-02-NGAP_Flooding.md), 기지국 내부 분리 구조의 인터페이스는 [04-06 F1-C Attack](04-06-F1-C_Attack.md)에서 다룬다.
- 인터페이스별 보호 구조는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호(NDS:Network Domain Security)](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에, 이동 때 키가 전달되는 방식은 [5G Key Hierarchy 3.5 이동 시 키 연쇄](../../fundamentals/key-hierarchy.md#35-이동-시-키-연쇄)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 변조가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 초기 문맥 설정(NGAP) | 기지국용 키(K_gNB), 단말 보안 능력 | AMF가 기지국에 단말의 접속 계층 보안(Access Stratum (AS) Security)에 필요한 정보를 보낸다 |
| PDU 세션 자원 설정(NGAP) | 사용자 평면 보안 정책, 터널 정보 | 세션별 사용자 평면 암호화·무결성(Integrity) 정책과 사용자 평면 연결 정보 |
| NAS 메시지 전달(NGAP) | 단말과 AMF 사이 NAS(Non-Access Stratum) 메시지 | NGAP은 NAS 메시지를 감싸 나르며, NAS 보안이 활성화된 뒤의 NAS 메시지는 NAS 보호를 따로 받는다 |
| 이동·위치·추적 관련 절차(NGAP) | 핸드오버, 경로 전환(Path Switch), 위치 보고(Location Reporting), 추적 지시(Trace Activation) | 단말의 이동 결정과 위치 관련 정보 |
| 경보 방송(Warning Message Broadcast) 절차(NGAP) | 재난 경보 메시지의 방송 지시 | AMF가 기지국에 경보 방송을 지시한다 |
| 이동 준비(XnAP) | 대상 기지국(Target gNB)용 키(K_NG-RAN*)와 NCC(Next hop Chaining Counter), 단말 보안 능력, 사용자 평면 보안 정책 | Xn 핸드오버에서 출발 기지국(Source gNB)이 대상 기지국에 단말 문맥을 넘긴다 |
| 이웃 기지국(Neighbour gNB) 협력(XnAP) | 이동 설정 협상(Mobility Settings Change), 자원 상태(Resource Status), 이중 연결(Dual Connectivity) | 이웃 기지국 사이의 설정 조정 |

- 핵심 표면은 **보안에 쓰이는 정보를 실어 나르는 메시지**와 **그 메시지를 정상 지위로 만드는 종단 장비**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 프로토콜 자체의 보호 부재 | NGAP·XnAP 자체에는 메시지 단위의 암호화·무결성 보호 기능이 정의되어 있지 않고, 시그널링 보호는 전송(SCTP:Stream Control Transmission Protocol) 아래의 전송 구간 보안(IPsec, 해당 인터페이스의 DTLS)에 의존한다 | 프로토콜 설계와 표준 구조 | 구간 보호가 적용되지 않은 구간에 도달 |
| 구간 보호의 적용 | *3GPP TS 33.501*은 N2·Xn에 기밀성(Confidentiality)·무결성·재생 방지(Replay Protection) 보호 요구와 IPsec(Internet Protocol Security) 구현·인증서 기반 인증(Certificate-based Authentication)·DTLS(Datagram Transport Layer Security) 지원 같은 요구를 정의하고, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책, 물리적 보호 환경에 따라 정해진다. 보호가 적용되지 않은 구간에서는 전송망(Transport Network) 위치의 공격자가 메시지를 읽거나 바꿀 수 있다 | 사업자 설정(Operator Configuration)과 표준이 허용한 선택 | 전송망 위치 확보, 해당 구간에 암호 보호가 없음 |
| 전송 계층의 한계 | SCTP는 연결마다 검증 태그(Verification Tag)를 써서 그 연결과 무관한 경로 밖(Off-path) 위조 패킷의 수용을 제한한다. 검증 태그는 암호학적 송신자 인증이 아니므로, 유효한 태그와 연결 상태를 관찰할 수 있는 경로 위(On-path) 공격자의 변조·삽입을 태그만으로 막지는 못한다 | 표준 구조 | 경로 위의 관찰·삽입 위치 |
| 키의 구간 전달 | 초기 문맥 설정은 K_gNB를, Xn 핸드오버는 출발 기지국이 계산한 대상 기지국용 키를 전달한다. 보호가 없는 구간에서 이 키가 드러나면, 그 키와 관련 파생 정보로 접속 계층 키를 계산할 수 있는 공격자가 해당 단말의 RRC·사용자 평면 보호를 무력화할 가능성이 있다. 내용을 해독하려면 무선 구간 관찰도 필요하다. NAS 암호화·무결성 키는 NAS 보호 전용이며 기지국에 전달되지 않는다 | 표준 구조(구간 보호에 의존) | 구간 도청 위치와 무선 구간 관찰 능력, 해당 키가 쓰이는 동안 |
| 종단 장비의 신뢰 | 기지국과 AMF는 구간 보호의 종단이다. 침해되면 정상 지위로 거짓 내용을 담은 메시지를 보낸다. 상호 인증은 침해된 종단을 막지 못한다 | 구현·운영 | 기지국·AMF 장비나 관리 접근의 침해([04-01](04-01-gNB_Impersonation.md)) |
| 수신 측 검증의 범위 | 수신 측은 절차·상태·정책에 맞는지 확인하지만, 상대가 보고한 위치·측정·능력 같은 값이 사실인지까지 모두 확인할 수는 없다 | 구조적 특성과 구현 | 거짓 값을 보낼 수 있는 정상 지위 |
| 처리 결함 | 비정상 메시지의 처리 오류로 장비가 오동작하거나 멈춘다 | 구현 결함(Implementation Flaw) | 해당 결함과 메시지를 보낼 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 프로토콜이 하위 계층 보호에 의존하는 것은 표준 구조이고, 위험을 가르는 것은 구간 보호의 실제 적용과 종단 장비의 보호다.
- 보안 정보의 변조에는 규격이 정한 검증 장치가 있다. Xn 핸드오버 뒤 대상 기지국은 출발 기지국에서 받은 단말 보안 능력을 경로 전환 요청에 담아 AMF(Access and Mobility Management Function)에 보내고, AMF가 이를 저장된 값과 비교해 다르면 저장된 값을 경로 전환 응답으로 대상 기지국에 보낸다. 사용자 평면 보안 정책도 대상 기지국이 경로 전환 절차로 SMF(Session Management Function)에 보내고, SMF가 저장된 정책과 비교해 다르면 저장된 정책을 돌려준다. 대상 기지국은 돌려받은 값으로 접속 계층 보안 문맥(AS Security Context)과 사용자 평면 보호 설정을 갱신한다. 그래서 출발 기지국 쪽의 변조만으로 낮은 보호 설정이 계속 유지되지는 않는다. 다만 검증은 경로 전환 단계에서 이뤄지므로 그 전까지는 받은 값이 적용될 수 있으며, 이 구간의 실제 위험은 검증 시점, 정책 적용 시점, 구간 보호 상태를 함께 보고 판단해야 한다.
- NGAP이 나르는 NAS 메시지는 NAS 보안이 활성화된 뒤에는 단말과 AMF 사이에서 따로 보호되므로, 구간이나 기지국을 장악해도 그 내용을 바꾸면 무결성 검증에 실패한다.

**4G와의 차이.** 4G의 기지국–MME 인터페이스(S1-MME)와 기지국 사이 인터페이스(X2)도 같은 방식으로 망 도메인 보호에 의존하고, 키와 보안 능력을 실어 나른다. 5G는 사용자 평면 보안 정책처럼 기지국 인터페이스로 전달되는 보안 정보가 늘었고, 경로 전환 단계에서 SMF가 이 정책을 검증한다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 보호 없는 구간의 키 도청 | 기지국–AMF 또는 기지국 사이 전송망의 경로 위치와 대상 셀의 무선 관찰 능력 | 해당 구간에 암호 보호가 없음, 키가 쓰이는 동안 무선 구간 관찰 | 해당 단말의 무선 구간 보호를 풀 수 있음. 이후 키가 새로 파생되면 영향이 줄어든다 |
| B. 보호 없는 구간의 메시지 변조 | 경로 위의 삽입·변조 위치 | 암호 보호가 없음, 변조한 값이 수신 측의 절차·정책 확인을 통과 | 보안 능력·보안 정책·이동·해제 관련 값의 변경. 보안 능력은 AMF가, 사용자 평면 보안 정책은 SMF가 경로 전환 단계에서 검증해 바로잡을 수 있다 |
| C. 침해된 기지국의 거짓 보고 | 정상 N2·Xn 연결을 가진 기지국의 침해 | 침해된 기지국의 연결이 유지됨 | 거짓 위치 보고, 불필요한 문맥 해제 요청, 이동 결정 왜곡. 그 기지국이 다루는 단말에 한정된다 |
| D. 침해된 이웃 기지국의 이동 준비 조작 | Xn 연결을 가진 침해된 출발 기지국 | 대상 기지국이 받은 단말 문맥을 적용 | 대상 기지국에 낮은 보호 설정 전달. 경로 전환 단계의 AMF·SMF 검증으로 바로잡힐 수 있다. Xn 핸드오버에서는 출발 기지국이 원래 대상 기지국용 키를 계산하는 위치다 |
| E. 침해된 AMF 쪽의 메시지 | AMF 또는 AMF 쪽 구간의 침해 | 기지국이 받은 지시를 따름 | 문맥 설정·해제(Context Setup and Release), 경보 방송 지시의 오용. AMF 침해는 코어 문제와 겹친다 → [05. Core](../05-core-security/README.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as 출발 기지국
    participant T as 대상 기지국
    participant A as AMF
    S->>T: 이동 준비 (단말 문맥, 보안 능력·정책)
    Note over S,T: 구간 보호가 없거나 출발 기지국이 침해되면<br/>변조된 값이 전달될 수 있음
    T-->>S: 준비 응답
    Note over T: 이동 완료, 받은 값으로 보호 적용
    T->>A: 경로 전환 요청 (받은 보안 능력·정책)
    Note over A: AMF는 보안 능력, SMF는 사용자 평면<br/>보안 정책을 저장된 값과 비교
    A-->>T: 경로 전환 응답 (불일치 시 저장된 값)
    Note over T: 돌려받은 값으로 보호 설정 갱신
```

텍스트 설명: Xn 핸드오버에서 출발 기지국은 단말 문맥과 보안 능력·사용자 평면 보안 정책을 대상 기지국에 보낸다. 구간 보호가 없거나 출발 기지국이 침해되었으면 이 값이 변조되어 전달될 수 있고, 대상 기지국은 이동을 마친 뒤 받은 값으로 보호를 적용한다. 이어 대상 기지국은 경로 전환 요청에 받은 값을 담아 보내고, AMF는 단말 보안 능력을, SMF는 사용자 평면 보안 정책을 각자 저장된 값과 비교한다. 다르면 저장된 값이 경로 전환 응답으로 돌아오고 대상 기지국은 그 값으로 보호 설정을 갱신한다. 그래서 변조의 효과는 경로 전환 전까지로 줄어든다. 그림은 SMF와의 상호작용을 AMF 쪽에 묶어 단순화했다. 이 그림은 설명용 모델이며 실제 처리와 기록 방식은 규격과 구현에 따른다.

- 시나리오 A·B는 **보호가 없는 구간의 전송망 위치**를, C~E는 **종단 장비의 침해**를 전제로 한다.
- 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 구간에서 키가 드러나면 해당 단말의 무선 구간 보호가 풀릴 수 있다 | 보호 없는 구간의 도청과 무선 구간 관찰이 함께 있는 경우. NAS 키는 기지국 인터페이스로 전달되지 않는다 |
| 무결성(Integrity) | 보안 능력·정책·이동·해제 관련 값이 바뀐다 | 보호 없는 구간이거나 종단 장비 침해. 보안 능력과 사용자 평면 보안 정책은 경로 전환 단계의 AMF·SMF 검증으로 바로잡힐 수 있다 |
| 가용성(Availability) | 불필요한 문맥 해제, 이동 실패, 잘못된 경보 방송 | 거짓 지시를 보낼 수 있는 위치 |
| 프라이버시(Privacy) | 위치 보고와 단말 관련 정보의 노출·왜곡 | 보호 없는 구간이거나 종단 장비 침해 |

- 영향의 크기는 **구간 보호의 적용 여부와 어느 종단이 침해되었는지**에 달려 있다. NAS로 보호된 내용과 단말–AMF 사이 보안 컨텍스트는 이 위협만으로 바뀌지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| N2·Xn 구간 보호와 상호 인증(IPsec, 해당 인터페이스의 DTLS) | 표준이 정의한 요구와 사업자 보안 정책에 따른 적용 | 시나리오 A·B를 막는다. 물리적 보호 환경을 근거로 할 때는 연결 노드와 주변 링크까지 포함하는지 확인한다. 침해된 종단 장비는 막지 못한다 → [04-01](04-01-gNB_Impersonation.md) |
| 경로 전환 단계의 검증(보안 능력은 AMF, 사용자 평면 보안 정책은 SMF) | 표준의 규범 요구(Normative Requirement) | 시나리오 B·D의 보호 낮춤을 경로 전환 단계에서 바로잡는다. 그 전까지의 구간은 남고, AMF·SMF의 비교와 대상 기지국의 반환 값 반영이 구현에서 제대로 동작하는지 시험해야 한다 |
| AMF 경유 핸드오버(N2 Handover)와 다음 홉 키 | 표준 구조, 이동 방식 선택은 사업자 구성 | AMF를 거치는(N2) 핸드오버에서는 대상 기지국이 AMF가 준 새 다음 홉 키(NH:Next Hop)와 NCC로 대상 키를 파생하므로 출발 기지국이 대상 키를 계산할 수 없다. Xn 핸드오버에서는 출발 기지국이 대상 키를 직접 계산해 넘기므로 핸드오버 직후에는 키 분리(Key Separation)가 이뤄지지 않고, 경로 전환 뒤 AMF가 준 새 NH를 후속 파생에 쓰면서 이뤄진다 → [5G Key Hierarchy](../../fundamentals/key-hierarchy.md) |
| 기지국·AMF 장비와 관리 접근 보호 | 표준 요구(일부)와 사업자 운영 | 시나리오 C~E를 줄인다 |
| 수신 측의 절차·상태 확인과 이상 값 거부 | 구현 | 상태에 맞지 않는 메시지를 거부한다. 정상 지위의 거짓 값은 다 걸러내지 못한다 |
| 경보 방송 경로의 보호와 승인 | 사업자 운영과 경보 체계 | 잘못된 경보 방송 지시를 줄인다 |

### 6.2 탐지

- AMF·SMF의 경로 전환 단계 보안 능력·정책 불일치 기록을 모은다. 특정 출발 기지국에서 반복되면 그 기지국의 변조·침해를 의심한다.
- 기지국별 위치 보고, 문맥 해제 요청, 이동 실패의 분포가 평소와 다른지 본다.
- N2·Xn 구간에서 보호되지 않은 연결과 알 수 없는 상대를 찾는다.

### 6.3 점검

- N2·Xn 구간의 실제 보호 방식과 상호 인증, 경로 전환 뒤 비교 동작, 핸드오버 방식 구성, 기지국·AMF 관리 접근을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격의 구현·지원 요구**와 **실제 보호 적용(규격 요구와 사업자 보안 정책에 따름)**을 나눠 적고, 종단 장비 침해의 경로는 따로 본다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.413* | NGAP 절차(초기 문맥 설정, PDU 세션 자원, 경로 전환, 위치 보고, 경보 방송) |
| 3GPP | *3GPP TS 38.423* | XnAP 절차(이동 준비, 이웃 기지국 협력) |
| 3GPP | *3GPP TS 33.501* | 망 도메인 보호, 이동 시 키 처리, 경로 전환 뒤 비교 |
| 3GPP | *3GPP TS 33.210*, *3GPP TS 33.310* | IP 계층 망 도메인 보안, 인증서 프로파일 |
| IETF | *RFC 9260* | SCTP 검증 태그 |
| 미국 | NIST CSWP 36, CISA·NSA 5G 자료 | 5G 보안 기능 개요, 5G 인프라 위협 벡터 |
| 유럽 | ENISA 5G 규격 보안(ENISA Security in 5G Specifications), ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 3GPP 통제의 적용 범위, 기지국 인터페이스 위협 |
| 논문 | P1 | 5G SA 공격 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 인터페이스별 보호
- [5G Key Hierarchy](../../fundamentals/key-hierarchy.md) — 이동 시 키 연쇄
- [04-01 gNB Impersonation](04-01-gNB_Impersonation.md) — 기지국 가장
- [04-02 NGAP Flooding](04-02-NGAP_Flooding.md) — 시그널링 폭주
- [04-06 F1-C Attack](04-06-F1-C_Attack.md) — 기지국 내부 인터페이스
- [Security Risks 04. gNB Interfaces](README.md)

## 출처

- 3GPP, *TS 38.413*, *TS 38.423*, *TS 33.501*, *TS 33.210*, *TS 33.310*. IETF, *RFC 9260*.
- NIST CSWP 36, CISA·NSA 5G 자료, ENISA 5G 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
