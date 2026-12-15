# 04-02. NGAP Flooding (기지국 인터페이스 시그널링 폭주)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, RFC=Request for Comments, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

NGAP Flooding(NGAP 시그널링 폭주)은 기지국(gNB:next generation NodeB)과 코어의 AMF(Access and Mobility Management Function) 사이 제어 프로토콜인 NGAP(NG Application Protocol)이나 기지국 사이 프로토콜인 XnAP(Xn Application Protocol)에 **처리 용량을 넘는 시그널링을 보내 상대 장비의 처리를 방해하는** 위협이다. 폭주의 출발점은 세 가지로 나뉜다. 많은 단말이 동시에 접속·재접속하는 경우, 망에 연결된 기지국이 침해되거나 오동작하는 경우, 전송망(Transport Network)에 접근한 공격자가 인터페이스를 직접 겨냥하는 경우다.

- 폭주가 모두 공격은 아니다. 정전·장애 뒤 동시 재접속, 같은 시각에 깨어나는 대량 사물 단말(Massive IoT Devices), 잘못된 설정처럼 악의 없이 생기는 시그널링 폭주(Signaling Storm)도 같은 자원을 고갈시킨다. 대응도 상당 부분 같다.
- 이 문서는 04-02 NGAP Flooding과 함께 04-05 Xn Interface DoS(기지국 사이 인터페이스 자원 고갈), 04-10 RAN Signaling Storm(무선 접속망 시그널링 폭주)을 다룬다. 세 이슈는 **기지국이 주고받는 제어 시그널링의 양으로 상대 장비의 처리 자원을 고갈시키는 위협**이라는 점이 같다.
- 단말 쪽 NAS(Non-Access Stratum) 절차(등록·인증·서비스 요청(Service Request))의 반복은 [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md), 무선 접속 단계의 자원 고갈은 [03-05 PRACH Attack](../03-ran-security/03-05-PRACH_Attack.md), 정상 기지국으로 위장하는 접속 자체는 [04-01 gNB Impersonation](04-01-gNB_Impersonation.md), 메시지 내용의 변조는 [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md), AMF 자체의 서비스 거부는 [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md)에서 다룬다.
- 인터페이스별 보호 구조는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호(NDS:Network Domain Security)](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 폭주가 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 기지국–AMF 제어 인터페이스(N2, NGAP) | AMF의 시그널링 처리 용량 | 단말 관련 절차(초기 메시지(Initial UE Message), 문맥 설정·해제(Context Setup and Release), 이동, 페이징)와 비단말 절차(연결 설정(NG Setup), 구성 갱신(Configuration Update)) |
| 기지국 사이 제어 인터페이스(Xn-C, XnAP) | 이웃 기지국(Neighbour gNB)의 처리 용량과 예약 자원 | 이동(핸드오버) 준비(Handover Preparation), 이중 연결(Dual Connectivity), 단말 문맥 조회(Retrieve UE Context) |
| 시그널링 전송 계층(SCTP:Stream Control Transmission Protocol) | 연결 수립과 유지 | NGAP·XnAP를 실어 나르는 전송 프로토콜 |
| 기지국의 제어 처리 | 연결 설정·해제, 페이징 전달 | 무선 쪽 폭주와 코어 쪽 폭주가 만나는 지점 |
| 정상 단말의 서비스 | 접속, 이동, 착신 | 피해의 대상 |

- 핵심 표면은 **신뢰된 상대(정상 기지국·AMF)로 받아들여진 연결 위로 오는 시그널링의 양**과 **그 연결을 수립하기 전 전송 계층의 처리**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 단말 수의 증폭 | 단말 하나의 접속·이동·해제마다 NGAP 절차가 생기므로, 많은 단말이 동시에 움직이면 기지국–AMF 시그널링이 함께 늘어난다 | 표준 구조 | 동시 재접속, 대량 사물 단말의 같은 주기 동작, 다수 감염 단말 |
| 신뢰된 연결의 처리 의무 | AMF와 이웃 기지국은 연결이 수립된 상대의 메시지를 처리해야 한다. 연결 수립 뒤의 메시지 양 자체를 인증으로 막을 수는 없다 | 표준 구조 | 정상 연결을 가진 기지국의 침해·오동작 |
| 이동 준비의 자원 예약 | 대상 기지국(Target gNB)은 이동 준비 요청을 받으면 단말을 받을 자원을 준비하고, 준비에 실패하면 실패 응답을 보낸다. 출발 기지국(Source gNB)의 준비 타이머(Handover Preparation Timer) 만료 등으로 이동이 취소되면 출발 기지국이 시작하는 취소 절차(Handover Cancel Procedure)에 따라 대상 기지국이 준비 자원을 정리한다. 구체적인 해제 시점은 절차와 구현에 따르며, 그동안 자원이 묶인다 | 표준 구조와 구현 | Xn 연결을 가진 침해된 이웃 기지국, 또는 Xn 위장 접속([04-01](04-01-gNB_Impersonation.md)) |
| 인터페이스의 노출 | N2·Xn이 접근 가능한 전송망에 있고 보호·접근 통제(Access Control)가 약하면 외부에서 연결 수립 시도를 보낼 수 있다. *3GPP TS 33.501*은 N2·Xn에 IPsec 구현, 인증서 기반 인증(Certificate-based Authentication), DTLS(Datagram Transport Layer Security) 지원 같은 요구를 정의하고, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책(Security Policy)에 따라 정해진다 | 사업자 설정(Operator Configuration) | 전송망 위치 확보 |
| 연결 수립 단계의 부하 | SCTP는 4단계 연결 수립(Four-way Handshake)에서 서버가 상태 쿠키(State Cookie)를 응답에 담아 보내고, 유효한 쿠키가 되돌아오기 전에는 새 연결의 상태 자원을 할당하지 않는다. 이 설계는 위조 출발지 주소(Spoofed Source Address)로 초기 연결 상태를 고갈시키는 공격을 완화하지만, 상대 노드의 신원(Identity)을 인증하지 않으며 연결 수립 이후의 공격은 막지 못한다. 수립 시도의 처리량 자체도 소모된다 | 표준 구조와 구현 | 대량의 수립 시도를 보낼 수 있는 위치 |
| 부하 제어(Overload Control)의 미설정 | AMF의 과부하 지시(Overload Indication), 접속 제한(Access Barring), 거부 대기 시간(Reject Wait Time) 같은 수단이 설정되지 않거나 기준이 느슨하다 | 사업자 설정 | 해당 수단이 꺼져 있거나 늦게 동작 |
| 처리 결함 | 비정상·반복 메시지를 처리하다 장비가 과도한 자원을 쓰거나 멈춘다 | 구현 결함(Implementation Flaw) | 해당 결함과 메시지를 보낼 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 단말 수에 비례하는 시그널링과 신뢰된 연결의 처리 의무는 표준 구조이고, 줄이는 것은 부하 제어 설정·용량 계획(Capacity Planning)·인터페이스 보호의 몫이다.
- 인터페이스의 암호 보호와 상호 인증(Mutual Authentication)은 **알 수 없는 상대의 연결을 막지만, 연결을 가진 침해된 기지국(Compromised gNB)의 폭주는 막지 못한다**.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 다수 단말을 통한 증폭 | 감염되거나 공격자가 통제하는 다수 가입 단말 | 단말의 접속·해제 반복이 접속 제한과 혼잡 제어(Congestion Control)로 충분히 줄지 않음 | 기지국–AMF 시그널링 증가, AMF 과부하 → [02-03](../02-auth-nas/02-03-Authentication_DoS.md) |
| B. 침해된 기지국의 NGAP 폭주 | 정상 N2 연결을 가진 기지국의 침해 | 침해된 기지국의 연결과 보안 연결(Security Association)이 유지됨 | 해당 AMF의 처리 부담 증가. AMF는 그 기지국의 메시지를 처리해야 한다 |
| C. 이웃 기지국에 대한 이동 준비 폭주 | Xn 연결을 가진 침해된 기지국, 또는 Xn 위장 접속 | 대상 기지국이 요청마다 자원을 준비하고, 실패 응답이나 취소 절차로 정리되기 전까지 자원이 묶임 | 대상 기지국의 이동 수용 능력 저하, 정상 단말의 이동 실패 |
| D. 노출된 인터페이스의 연결 수립 폭주 | N2·Xn에 도달하는 전송망 위치 | 인터페이스 보호·접근 통제가 없거나 약함 | 연결 수립 처리량 소모. 연결 수립과 NG Setup 수락에는 04-01의 조건이 추가로 필요하다 |
| E. 악의 없는 시그널링 폭주 | 공격자 없음(대량 단말의 동시 동작, 장애 복구, 설정 오류) | 부하 제어·접속 분산이 대비되지 않음 | 시나리오 A와 비슷한 고갈 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 다수 단말
    participant G as 기지국
    participant A as AMF
    U->>G: 동시 접속·재접속
    G->>A: 단말별 NGAP 절차 증가
    Note over A: 처리 용량 접근
    A-->>G: 과부하 지시
    Note over G: 지시된 과부하 동작에 따라 요청 제한
    G-->>U: 거부·대기 지시, 접속 제한
    Note over U: 규격을 따르는 단말은 재시도 지연<br/>따르지 않는 장비의 부담은 남음
```

텍스트 설명: 많은 단말이 동시에 접속하거나 재접속하면 기지국이 AMF로 보내는 단말별 NGAP 절차가 함께 늘어난다. AMF가 처리 용량에 가까워지면 기지국에 과부하를 알리고, 기지국은 지시에 담긴 과부하 동작(Overload Action)에 따라 신규 연결·시그널링 요청을 제한하거나 일부 유형(긴급 통신 등)만 허용한다. 단말에는 거부·대기 지시와 접속 제한이 전달되어 규격을 따르는 단말의 재시도가 늦춰진다. 규격 동작을 따르지 않는 공격 장비의 부담은 무선 구간과 기지국에 남는다. 이 그림은 설명용 모델이며 실제 거부 기준과 동작은 사업자 설정과 장비 구현에 따른다.

- 시나리오 B·C는 **정상 연결을 가진 기지국의 침해**를, D는 **전송망 위치**를, A는 **다수 단말의 통제**를 전제로 한다. E는 공격자 없이도 생긴다.
- 이 문서는 메시지 생성·전송 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | AMF·기지국의 처리 지연과 거부, 정상 단말의 접속·이동·착신 실패 | 시그널링 양이 처리 용량과 부하 제어 효과를 넘는 경우 |
| 영향 범위 | 기지국 하나, 그 기지국이 연결된 AMF, AMF를 공유하는 다른 기지국의 단말 | AMF 구성(중복, 부하 분산(Load Balancing))과 폭주의 출발점에 따라 다르다 |
| 무결성(Integrity)·기밀성(Confidentiality) | 폭주만으로 메시지 내용이 바뀌거나 드러나지는 않는다 | 내용의 변조는 04-03의 범위 |
| 운영 | 과부하 제어로 정상 요청까지 거부되는 부수 피해 | 거부 기준이 출발점을 구분하지 못하는 경우 |

- 영향의 크기는 **폭주의 출발점과 규모, AMF의 중복·부하 분산 구성, 부하 제어의 설정**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| AMF 과부하 제어(NGAP 과부하 시작·종료 지시) | 표준이 정의한 수단, 적용 기준은 사업자 설정 | 기지국이 해당 AMF로 보내는 시그널링을 줄이게 한다. 무엇을 제한하고 허용할지는 지시된 과부하 동작에 따른다. 정상 요청도 함께 줄 수 있고, 침해된 기지국은 지시를 따르지 않을 수 있다 |
| AMF 부하 분산(기지국에 알리는 AMF 상대 용량(Relative AMF Capacity), AMF 집합(AMF Set) 구성) | 표준이 정의한 수단과 사업자 설계 | 새 단말을 여러 AMF로 나눈다. 상대 용량은 AMF 사이의 상대적 처리 용량 지표이며 실시간 부하율이 아니다. 전체 용량을 늘리지는 않는다 |
| 접속 제한(UAC:Unified Access Control), 연결 거부(RRC Reject) 대기 시간, NAS 혼잡 제어 | 표준이 정의한 수단, 적용은 사업자 설정 | 규격을 따르는 단말의 재시도를 줄여 시나리오 A·E를 줄인다. 따르지 않는 장비는 막지 못한다 → [03-05](../03-ran-security/03-05-PRACH_Attack.md), [02-03](../02-auth-nas/02-03-Authentication_DoS.md) |
| 인터페이스 암호 보호·상호 인증과 허용 상대 목록 | 표준이 정의한 요구(IPsec 구현, 인증, DTLS 지원)와 사업자 보안 정책에 따른 적용 | 허가되지 않은 상대의 접속을 제한해 시나리오 D와 위장 접속을 막는다. 인증된 침해 기지국의 과부하 공격은 막지 못한다 → [04-01](04-01-gNB_Impersonation.md) |
| 상대별 시그널링 양 제한과 이상 상대의 연결 해제(RRC Release) | 구현·사업자 운영 | 시나리오 B·C의 영향을 한 상대로 가둔다. 정상 기지국의 순간 부하와 구별하는 기준이 필요하다 |
| 이동 준비 자원의 빠른 정리 | 구현·운영 | 시나리오 C의 자원 점유 시간을 줄인다. 정상 이동의 준비 시간과 균형이 필요하다 |
| 용량 계획과 대량 단말의 접속 분산 | 사업자 운영 | 시나리오 E의 여유를 늘린다. 사물 단말의 같은 주기 동작을 흩어 놓는 설계가 함께 필요하다 |

### 6.2 탐지

- 기지국별·AMF별 NGAP 절차 수, 과부하 지시 빈도, 연결 설정 실패율을 보고 급변을 감시한다.
- 특정 기지국에서만 단말 관련 절차나 이동 준비 요청이 몰리고 완료 비율이 낮으면 그 기지국의 침해·오동작을 의심한다.
- 인터페이스의 연결 수립 시도와 거부 기록에서 알 수 없는 상대를 본다.

### 6.3 점검

- 과부하 제어와 부하 분산 설정, 접속 제한·거부 대기 기준, 인터페이스 보호와 허용 상대 목록, 상대별 시그널링 제한, 이동 준비 자원의 정리 방식을 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(단말 수에 비례하는 시그널링, 신뢰된 연결의 처리 의무)**와 **사업자 설정·구현(부하 제어, 보호, 제한)**을 나눠 적고, 악의 없는 폭주에 대한 대비를 함께 본다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.413* | NGAP 절차, 과부하 시작·종료 |
| 3GPP | *3GPP TS 38.423* | XnAP 절차, 이동 준비와 취소 |
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처 |
| 3GPP | *3GPP TS 23.501* | AMF 과부하 제어와 부하 분산 |
| 3GPP | *3GPP TS 33.501* | N2·Xn 망 도메인 보호 |
| IETF | *RFC 9260* | SCTP 연결 수립과 상태 쿠키 |
| 미국 | CISA·NSA 5G 자료, NIST CSWP 36E | 5G 인프라 서비스 거부 위협, 망 보안 설계 원칙 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 시그널링 폭주 위협 |
| 논문 | P1, P4 | 5G SA 공격 조사, 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 인터페이스별 보호
- [04-01 gNB Impersonation](04-01-gNB_Impersonation.md) — 기지국 가장
- [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md) — 단말 쪽 NAS 폭주
- [03-05 PRACH Attack](../03-ran-security/03-05-PRACH_Attack.md) — 무선 접속 단계 자원 고갈
- [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md) — 메시지 변조
- [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md) — 코어 망 기능(NF:Network Function) 서비스 거부
- [Security Risks 04. gNB Interfaces](README.md)

## 출처

- 3GPP, *TS 38.413*, *TS 38.423*, *TS 38.401*, *TS 23.501*, *TS 33.501*. IETF, *RFC 9260*.
- CISA·NSA 5G 자료, NIST CSWP 36E, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
