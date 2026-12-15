# 05-07. PCF Manipulation (정책 조작)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

PCF Manipulation(정책 조작)은 정책 제어 기능(PCF:Policy Control Function)이 만드는 정책이나 그 입력을 **허가 없이 바꿔 가입자의 서비스 품질(QoS)·접근 범위·트래픽 경로·과금 근거를 바꾸려는** 위협이다. PCF는 이동성 관리 기능(AMF:Access and Mobility Management Function)에 접속·이동성 정책(Access and Mobility Policy)을, 세션 관리 기능(SMF:Session Management Function)에 세션 정책(품질·과금·차단 규칙)을, AMF를 거쳐 단말에 경로 선택 정책(URSP:UE Route Selection Policy)을 내려보낸다(AMF는 단말 정책(UE Policy)의 내용을 해석하지 않고 전달한다). 정책 결정에는 가입 정보 저장소(UDR:Unified Data Repository)의 정책 데이터(Policy Data)와 응용 기능(AF:Application Function)의 요청 외에도 단말 위치, 다른 망 기능(NF:Network Function)의 정보, 분석 결과(NWDAF Analytics), 과금 관련 정보 등이 입력으로 쓰일 수 있다.

- 이 위협은 **정책을 만드는 쪽과 정책에 영향을 주는 입력**을 노린다. 단말과 망 사이에서 정책 메시지를 바꾸는 것은 그 경로의 보호(NAS 보호, 서비스 기반 인터페이스(SBI:Service-Based Interface) 보호)를 넘어야 하므로, 현실적인 경로는 PCF 자체나 입력 쪽(AF, 노출 기능(NEF:Network Exposure Function), 정책 데이터 저장소)의 침해·오남용이다.
- 사용자 평면(User Plane)의 암호화·무결성(Integrity) 적용을 정하는 사용자 평면 보안 정책(Security Policy)은 SMF가 세션별로 관리해 기지국에 전달하며, 가입 정보와 사업자 로컬 정책 등을 고려해 정해진다. 로밍에서는 방문망(Visited Network) SMF가 로컬 정책·로밍 협약·규제 요구에 따라 일부 값을 바꿀 수 있다. 이 정책은 PCF가 SMF에 주는 일반적인 품질·과금 정책과는 목적과 절차가 다른 보안 정책이다. 이 문서는 PCF가 다루는 품질·접근·경로·과금 관련 정책에 초점을 둔다.
- 이 문서는 05-07 PCF Manipulation을 다룬다. 가입 데이터 저장소의 노출·변경은 [05-04 UDM Data Exposure](05-04-UDM_Data_Exposure.md), 망 기능 사이 호출의 인가(Authorization) 우회는 [06-06 OAuth Token Abuse](../06-sba-security/06-06-OAuth_Token_Abuse.md), 외부 응용(AF)에 대한 망 기능 개방(Network Exposure)의 악용은 [06-04 SBA API Abuse](../06-sba-security/06-04-SBA_API_Abuse.md), SMF–UPF 사이 처리 규칙(packet handling rules) 조작은 [05-09 GTP-U Spoofing](05-09-GTP-U_Spoofing.md), 슬라이스 설정의 변조는 [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md)에서 다룬다.
- 서비스 기반 인터페이스의 보호 구조는 [SBA & Network Domain Security 2.2 한 번의 호출이 묻는 네 가지](../../fundamentals/sba-network-domain-security.md#22-한-번의-호출이-묻는-네-가지)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 조작이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 세션 정책(PCF→SMF) | 서비스 품질, 과금 근거, 트래픽 허용·차단 | SMF가 받아 사용자 평면 처리 규칙으로 바꾼다 |
| 접속·이동성 정책(PCF→AMF) | 서비스 영역 제한(Service Area Restriction), 무선 자원 관리(Radio Resource Management)에 쓰이는 지표(RFSP Index:RAT/Frequency Selection Priority Index), 단말 단위 속도 한도(UE-AMBR) 등 | 단말의 접속·이동 범위와 무선 자원 관리에 영향을 준다 |
| 단말 경로 선택 정책(URSP:UE Route Selection Policy, PCF→AMF→단말) | 응용 트래픽을 어떤 세션(데이터망(DN:Data Network)·슬라이스)으로 보낼지 | 단말이 트래픽과 세션을 연결하는 규칙이며 IP 패킷의 실제 망 경로를 지정하는 라우팅 표(Routing Table)는 아니다. 단말에 NAS(Non-Access Stratum) 메시지로 전달되며, NAS 보안이 활성화된 상태에서는 그 메시지 보호를 받는다(정책 자체의 별도 서명은 아니다) |
| 응용 기능의 정책 요청 | 특정 흐름의 품질 요청, 트래픽 경로 영향 | 사업자가 신뢰하는 응용은 PCF와 직접 상호작용할 수 있고, 신뢰하지 않는 응용은 망 노출 기능(NEF:Network Exposure Function)을 거쳐 요청한다 |
| 정책 데이터 | 가입자별·서비스별 정책 입력 | UDR에 저장된다 |
| PCF | 정책 결정 | 침해되면 정상 지위로 정책을 내보낸다 |

- 핵심 표면은 **정책 결정 지점(PCF)**과 **정책에 영향을 주는 입력 경로(응용 기능 요청, 정책 데이터)**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 정책 결정 지점의 신뢰 | AMF·SMF와 단말은 PCF가 보낸 정책을 정상 정책으로 적용한다. 침해된 PCF의 정책은 보호된 경로로 정상 전달된다 | 표준 구조 | PCF 실행 환경·관리 접근의 침해 |
| 응용 기능 요청의 영향 | 응용 기능은 특정 흐름의 품질이나 트래픽 경로에 영향을 주는 요청을 보낼 수 있다. 신뢰하지 않는 응용의 요청은 NEF가 인증·인가한 뒤 전달하지만, 허용 범위가 넓거나 응용 기능이 침해되면 정상 지위의 요청이 된다 | 표준 구조와 사업자 설정 | 응용 기능의 침해, 노출 기능의 넓은 허용 범위, 신뢰된 응용의 넓은 직접 접근 |
| 정책 데이터의 변경 | UDR의 정책 데이터가 바뀌면 PCF는 바뀐 입력으로 정책을 만든다 | 구현·운영 | UDR 쓰기 권한이나 저장소 직접 접근 → [05-04](05-04-UDM_Data_Exposure.md) |
| 서비스 인가 설정 | 정책 서비스를 호출할 수 있는 망 기능·응용의 범위가 넓으면, 다른 기능의 침해가 정책 요청으로 이어진다 | 사업자 설정 | 넓은 인가 설정과 호출자(NF Service Consumer) 침해 → [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| 정책 값의 검증 범위 | 받는 쪽(SMF·AMF)은 정책의 형식과 절차를 확인하지만, 정책 내용이 사업자 의도에 맞는지까지 판단하지는 못한다 | 구조적 특성 | 정상 지위의 정책 발신 |
| 처리 결함 | 비정상 정책 요청을 처리하다 PCF가 잘못된 정책을 만들거나 멈춘다 | 구현 결함 | 해당 결함과 요청을 보낼 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 응용 기능이 정책에 영향을 주는 것은 표준이 의도한 기능이고, 위험을 가르는 것은 허용 범위, 입력 검증(Input Validation), PCF와 정책 데이터의 보호다.
- 단말 경로 선택 정책은 NAS 보호를 받아 전달되므로, 무선 구간이나 기지국에서 그 내용을 바꾸면 무결성 검증에 실패한다. 이 정책의 위조는 PCF나 그 입력 쪽에서만 성립한다.

**4G와의 차이.** 4G의 정책·과금 규칙 기능(PCRF:Policy and Charging Rules Function)도 Diameter로 게이트웨이에 정책을 내려보냈고, 응용 기능이 품질 요청을 보낼 수 있었다. 5G PCF는 이 세션 정책 제어를 이어받으면서 접속·이동성 정책과 URSP 같은 단말 정책까지 한 정책 체계로 다루도록 확장되었고(4G에도 접속·이동성 관련 제어가 없던 것은 아니다), 외부 응용의 요청을 노출 기능이 중개하는 구조와 서비스 기반 인터페이스의 인가가 추가되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 침해된 응용 기능의 품질·경로 요청 | 정책 요청 권한을 가진 응용 기능의 침해 | 노출 기능·PCF의 허용 범위가 요청을 받아들임 | 특정 흐름의 품질 상향·하향, 트래픽 경로 변경. 허용 범위 안에 한정된다 |
| B. 넓은 노출 허용의 악용 | 외부 응용 기능 지위 | NEF가 응용 기능에 필요 이상의 대상·기능을 허용 | 다른 가입자·흐름에 대한 정책 영향 → [06-04](../06-sba-security/06-04-SBA_API_Abuse.md) |
| C. 정책 데이터 변경 | UDR 쓰기 권한·저장소 접근 | 정책 데이터 변경이 검토 없이 반영됨 | 가입자 단위의 품질·접근 범위 변경 |
| D. PCF 침해 | PCF 실행 환경·관리 접근의 침해 | 침해된 PCF가 정상 지위를 유지 | 그 PCF가 다루는 가입자의 세션·접속·경로 정책 조작 |
| E. 단말 경로 선택 정책 오용 | PCF 또는 그 입력 쪽 침해 | 단말이 받은 정책을 적용 | 단말 트래픽을 다른 데이터망·슬라이스로 보냄. 그 경로의 접근 통제(Access Control)를 통과해야 효과가 있다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant F as 응용 기능
    participant E as NEF
    participant P as PCF
    participant S as SMF
    F->>E: 흐름 품질 요청
    Note over E: 응용 기능 인증·인가<br/>허용 대상·기능 확인
    E->>P: 정책 요청 전달
    Note over P: 가입 정책·사업자 정책과 대조
    P->>S: 세션 정책 갱신
    S->>S: 사용자 평면 처리 규칙에 반영
```

텍스트 설명: 사업자가 신뢰하지 않는 응용 기능이 특정 흐름의 품질을 요청하면 NEF가 응용 기능을 인증·인가하고 허용된 대상과 기능인지 확인한 뒤 PCF에 전달한다. PCF는 가입 정책과 사업자 정책에 대조해 세션 정책을 만들고 SMF에 내려보내며, SMF는 이를 사용자 평면 처리 규칙에 반영한다. 응용 기능이 침해되었거나 NEF의 허용 범위가 넓으면, 이 정상 흐름을 통해 공격자가 원하는 정책이 반영될 수 있다. 이 그림은 설명용 모델이며 사업자가 신뢰하는 응용은 NEF를 거치지 않고 PCF와 직접 상호작용할 수 있다.

- 시나리오 A·B는 **응용 기능 지위의 침해·오남용**을, C는 **정책 데이터 저장소 접근**을, D·E는 **PCF나 그 입력 쪽의 침해**를 전제로 한다.
- 이 문서는 요청 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 무결성(Integrity) | 서비스 품질·접근 범위·트래픽 경로가 사업자 의도와 달라진다 | 조작된 정책이 적용되는 동안 |
| 가용성(Availability) | 특정 흐름의 차단·품질 저하, 정상 가입자의 서비스 제한 | 차단·품질 규칙이 바뀐 경우 |
| 과금·정책 정확성 | 과금 근거와 실제 사용이 어긋난다 | 과금 관련 규칙이 바뀐 경우 |
| 기밀성(Confidentiality) | 트래픽이 다른 경로로 가면 그 경로에서 노출될 수 있다 | 경로 변경이 반영되고 그 경로에 도달할 수 있는 경우 |

- 영향의 크기는 **조작 경로가 응용 기능 요청인지, 정책 데이터인지, PCF 자체인지**에 따라 다르다. 응용 기능 요청은 허용 범위 안에 한정되고, PCF 침해는 그 PCF가 다루는 가입자 전체에 미친다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 신뢰하지 않는 응용 기능의 노출 기능 경유, 응용 기능 인증·인가 | 표준이 정의한 구조, 허용 범위는 사업자 설정 | 알 수 없는 응용의 요청을 막는다. 허용된 응용 기능이 침해되면 허용 범위 안의 요청은 남는다 |
| 응용 기능별 허용 대상·기능·한도 최소화 | 사업자 설정 | 시나리오 A·B의 범위를 줄인다 |
| 서비스 기반 인터페이스의 상호 인증(Mutual Authentication)·전송 보호와 서비스 인가 | 표준이 정의한 수단, 적용은 사업자 설정 | 호출자 가장과 넓은 인가를 줄인다 → [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| PCF의 요청 검증(가입 정책·사업자 정책과의 대조, 값 범위 제한) | 구현과 사업자 정책 | 범위를 벗어난 요청을 거부한다. 범위 안의 악의적 요청은 막지 못한다 |
| 정책 데이터의 변경 통제와 감사 | 사업자 운영 | 시나리오 C를 줄인다 |
| PCF 실행 환경과 관리 접근 보호 | 사업자 운영 | 시나리오 D·E를 줄인다 → [08. NFV & Cloud](../08-nfv-cloud/README.md) |

### 6.2 탐지

- 응용 기능별 정책 요청량과 대상 가입자·흐름을 기록하고, 평소와 다른 대상·규모의 요청을 찾는다.
- 정책 데이터와 사업자 정책 기준을 주기적으로 대조한다.
- 세션 품질·차단 규칙과 실제 트래픽 처리가 가입 정책과 맞지 않는 세션을 찾는다.

### 6.3 점검

- 응용 기능의 경유 구조와 허용 범위, 서비스 인가 설정, PCF의 요청 검증, 정책 데이터의 변경 통제, PCF 실행 환경을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(응용 기능이 정책에 영향을 주는 기능)**와 **사업자 설정·운영(허용 범위, 검증, 보호)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 23.503* | 정책·과금 제어 구조 |
| 3GPP | *3GPP TS 29.507*, *3GPP TS 29.512* | 접속·이동성 정책 제어, 세션 정책 제어 서비스 |
| 3GPP | *3GPP TS 29.514*, *3GPP TS 29.525* | 응용 기능의 정책 요청 서비스, 단말 정책 제어 서비스 |
| 3GPP | *3GPP TS 33.501* | SBA 인가, 노출 기능과 응용 기능의 보안 |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(5G Security Controls Matrix) | 정책 기능 보호 통제 |
| 논문 | P4 | 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 서비스 인가
- [05-04 UDM Data Exposure](05-04-UDM_Data_Exposure.md) — 가입·정책 데이터 저장소
- [05-09 GTP-U Spoofing](05-09-GTP-U_Spoofing.md) — 사용자 평면 처리 규칙 조작
- [06-06 OAuth Token Abuse](../06-sba-security/06-06-OAuth_Token_Abuse.md) — 접근 토큰(Access Token) 남용
- [06-04 SBA API Abuse](../06-sba-security/06-04-SBA_API_Abuse.md) — 서비스 API 권한 악용
- [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md) — 슬라이스 관리·설정 변조
- [Security Risks 05. Core](README.md)

## 출처

- 3GPP, *TS 23.503*, *TS 29.507*, *TS 29.512*, *TS 29.514*, *TS 29.525*, *TS 33.501*.
- NIST CSWP 36E, ENISA 5G 통제 매트릭스.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
