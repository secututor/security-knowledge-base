# 03-10. MAC CE Abuse (MAC 제어 요소·HARQ 악용)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

MAC CE Abuse(MAC 제어 요소 악용)는 단말과 기지국 사이 MAC(Medium Access Control) 계층의 제어 요소(MAC CE:MAC Control Element)나 재전송 제어(HARQ:Hybrid Automatic Repeat Request)를 **위조하거나 방해해 단말의 무선 동작을 바꾸거나 전송 성능을 떨어뜨리려는** 위협이다. MAC CE는 상향 전송 시점 조정(Timing Advance), 수신 휴지(DRX:Discontinuous Reception) 진입, 보조 셀 활성·비활성(SCell Activation/Deactivation), 경쟁 해결 확인(Contention Resolution)처럼 짧은 주기로 바뀌는 무선 동작을 지시한다. 접속 계층(AS:Access Stratum) 보안의 암호화와 무결성(Integrity) 보호는 PDCP(Packet Data Convergence Protocol) 계층에서 적용되므로, 그 아래 MAC 계층의 MAC CE와, 물리 계층 제어 정보로 전달되는 HARQ 피드백은 **보안이 활성화된 뒤에도 PDCP 보호의 대상이 아니다**. 보호 범위 밖이라는 것은 암호 보호가 없다는 뜻이며, 물리 계층의 오류 검출(CRC:Cyclic Redundancy Check)이나 RLC(Radio Link Control)의 재전송 같은 다른 기능까지 없다는 뜻은 아니다.

- 보호가 없다는 사실만으로 공격이 성립하지는 않는다. 연결 중인 단말에 MAC CE를 넣으려면 공격자가 그 셀의 시간·주파수에 맞춰 신호를 보내고, 단말의 무선 식별자(RNTI:Radio Network Temporary Identifier)와 스케줄링을 알아야 하며, 정상 기지국의 신호보다 단말에 우선 수신되어야 한다. 또는 단말이 공격자의 기지국에 연결되어 있거나, 정상 기지국의 MAC을 처리하는 장비가 침해되어야 한다.
- 이 문서는 03-10 MAC CE Abuse와 함께 03-11 HARQ Manipulation(재전송 제어 방해)을 다룬다. 두 이슈는 **암호 보호 밖에 있는 MAC 계층의 제어 정보를 악용하는 위협**이라는 점이 같다.
- RRC(Radio Resource Control) 메시지의 위조·악용은 [03-07 RRC Manipulation](03-07-RRC_Manipulation.md), 랜덤 액세스 단계의 자원 고갈은 [03-05 PRACH Attack](03-05-PRACH_Attack.md), 신호를 정상 신호처럼 겹쳐 보내는 물리 계층 위조 일반은 [03-12 Timing Attack](03-12-Timing_Attack.md), 전파 방해(Radio Jamming)는 [03-01 RF Jamming](03-01-RF_Jamming.md)에서 다룬다.
- 접속 계층 보호가 적용되는 구간은 [NAS & Access Stratum Security 2.1 보호 구간](../../fundamentals/nas-access-stratum-security.md#21-보호-구간)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 악용이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 상향 전송 시점 조정(Timing Advance 명령) | 단말의 상향 송신 시점 | 기지국이 단말과의 거리에 맞춰 상향 신호 도착 시점을 맞추도록 지시한다 |
| 수신 휴지 명령(DRX 명령) | 단말의 하향 수신 시점 | MAC 절차에 따라 DRX 관련 타이머와 동작을 제어해 단말이 수신을 쉬게 한다 |
| 보조 셀 활성·비활성 | 반송파 묶음(Carrier Aggregation)의 사용 셀 | RRC로 미리 설정된 보조 셀 가운데 무엇을 쓸지 바꾼다 |
| 경쟁 해결 확인 | 랜덤 액세스의 경쟁 해결 | 어느 단말의 접근이 받아들여졌는지 알린다 |
| 빔·전송 설정의 활성화(TCI State Activation) | 하향 빔과 전송 설정 선택 | RRC로 설정된 후보 가운데 사용할 설정을 고른다 |
| HARQ 피드백과 재전송 지시 | 전송 성공·실패 판단과 재전송 | 하향 데이터에 대한 단말의 수신 확인, 상향 데이터에 대한 기지국의 재전송 지시 |
| 기지국 분산 부분(DU) | MAC·HARQ를 처리하는 장비 | 분리형 기지국(Split gNB)에서 MAC은 DU(Distributed Unit)가, PDCP·RRC는 CU(Central Unit)가 처리한다 |

- 핵심 표면은 **암호 보호 없이 단말이 따르는 MAC 계층의 제어 정보**와 **그 정보를 정상 지위로 만드는 기지국 분산 부분**이다.
- 일부 MAC CE(보조 셀 활성·비활성, 빔·전송 설정 활성화 등)는 RRC가 보호된 메시지로 미리 설정한 자원·설정을 활성화하거나 비활성화한다. 이 경우 MAC CE 위조로 바뀌는 것은 설정 범위 안의 선택이며, 새로운 설정을 만들어 넣는 것은 아니다. 수신 휴지 명령과 전송 시점 조정 명령(Timing Advance Command)은 각각 정의된 MAC 절차에 따라 단말의 동작 상태와 상향 시간 정렬(Time Alignment)을 제어하므로, 모든 MAC CE의 효과가 RRC 설정 범위로 한정된다고 볼 수는 없다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 암호 보호 밖의 계층 | 접속 계층의 암호화·무결성은 PDCP에서 적용된다. RLC·MAC 헤더와 MAC CE는 그 아래 계층에서, HARQ 피드백은 물리 계층 제어 정보로 처리되어 PDCP 보호 대상이 아니다 | 표준 구조 | 공격자가 단말이나 기지국에 MAC 계층 신호를 전달할 수 있는 위치 |
| 연결 중 단말에 대한 신호 주입 | 정상 기지국과 연결된 단말에 제어 정보를 넣으려면 공격자의 신호가 정상 신호와 같은 시간·주파수 자원에 겹쳐 단말에 먼저 해독되어야 한다. 연구 문헌은 LTE(Long Term Evolution)·NR(New Radio)에서 이런 신호 겹쳐 보내기(Signal Overshadowing)를 분석했다 | 무선 매체의 특성과 연구 문헌의 분석 | 셀과의 정밀한 동기, 단말의 무선 식별자와 스케줄링 정보의 파악, 정상 신호보다 유리한 수신 세기. 모든 환경에서 성립한다는 뜻은 아니다 |
| 무선 식별자의 노출 | 단말의 셀 안 무선 식별자(C-RNTI:Cell Radio Network Temporary Identifier)는 무선 구간에서 암호화되는 식별자가 아니며 랜덤 액세스와 제어 채널 스케줄링에 쓰인다. 그래서 해당 셀의 제어 채널을 관찰하고 복호화할 수 있는 공격자는 C-RNTI를 식별할 수 있다 | 표준 구조 | 해당 셀의 제어 채널을 수신·복호화할 수 있는 위치와 능력. 모든 관찰자가 언제나 식별할 수 있는 것은 아니며, 식별자는 셀 안에서만 쓰이고 바뀔 수 있다 |
| 공격자 기지국에 연결된 단말 | 단말이 가짜 기지국(False Base Station)에 연결되어 있으면 그 기지국이 MAC 계층 전체를 통제한다 | 표준 구조(가짜 기지국의 전제) | 단말을 가짜 기지국으로 끌어오는 경로([01-05](../01-ue-privacy/01-05-False_Base_Station.md)) |
| HARQ 피드백의 무보호 | 수신 확인(ACK:Acknowledgement)·재전송 요청(NACK:Negative Acknowledgement) 피드백과 재전송 지시는 암호 보호가 없다. 위조·방해되면 불필요한 재전송, 전송 지연, 전달 실패가 생길 수 있다. RLC 확인 모드(AM:RLC Acknowledged Mode)의 재전송은 HARQ 뒤에도 남은 손실을 따로 복구하는 수단이며, HARQ 피드백 공격을 직접 막는 기능은 아니다 | 표준 구조 | 피드백 자원의 위치·시점을 알고 신호를 겹쳐 보낼 수 있음, 또는 해당 채널의 방해 |
| 분산 부분의 침해 | 분리형 기지국의 DU는 MAC·HARQ·스케줄링을 처리하는 신뢰된 장비다. 침해되면 정상 지위로 MAC CE를 보내고 재전송을 조작할 수 있다. PDCP 보호는 CU에서 끝나므로 DU 침해만으로 보호된 내용을 풀거나 바꾸지는 못하지만, 그 전달을 막거나 늦추고 무선 자원(Radio Resource) 배정을 방해할 수는 있다 | 구현·운영 | DU 장비·관리 접근의 침해, F1 구간의 침해([04. gNB Interfaces](../04-gnb-interfaces/README.md)) |
| 비정상 값 처리 결함 | 단말이 설정 범위 밖이거나 앞뒤가 맞지 않는 MAC CE를 규격대로 처리하지 않아 오동작하거나 연결이 끊긴다 | 구현 결함(Implementation Flaw) | 해당 결함과, MAC CE를 전달할 수 있는 위치 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. MAC CE와 HARQ에 암호 보호가 없는 것은 짧은 지연과 잦은 제어를 위한 표준 구조이고, 위반은 규격 밖의 값을 잘못 처리하는 구현이다.
- 연결 중인 단말에 대한 주입(신호 겹쳐 보내기)은 공격자가 정상 기지국과 경쟁해야 하므로, 단말을 가짜 기지국에 연결시키는 경우보다 조건이 까다롭다. 반면 성공하면 정상 연결을 유지한 채 무선 동작만 바꾸므로 사용자가 알아채기 어렵다.

**4G와의 차이.** LTE에서도 MAC CE와 HARQ 피드백은 PDCP 보호 밖에 있다. NR은 빔·전송 설정 활성화처럼 MAC CE로 바꾸는 항목이 늘었다. LTE는 상향 HARQ 결과를 전용 하향 채널(PHICH:Physical Hybrid-ARQ Indicator Channel)로 알렸으나, NR은 PHICH를 쓰지 않고 하향 제어 채널(PDCCH:Physical Downlink Control Channel)로 전달되는 제어 정보(DCI:Downlink Control Information)의 상향 자원 배정(Uplink Grant)과 새 데이터 표시(NDI:New Data Indicator) 등으로 상향 재전송을 제어한다. NDI가 이전 전송과 달라지면 새 전송, 같으면 같은 HARQ 프로세스의 재전송으로 판단한다. 보호 구조의 성격은 같고, 영향을 받을 수 있는 항목의 범위가 다르다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 전송 시점 조정 위조 | 셀과 동기하고 신호를 겹쳐 보낼 수 있는 장비 | 단말의 무선 식별자·스케줄링 파악, 위조 신호가 단말에 먼저 해독됨 | 단말의 상향 송신 시점이 어긋나 상향 수신 실패. 시간 정렬 타이머(Time Alignment Timer)가 만료되면 단말은 상향 제어 자원(PUCCH:Uplink Control Resources)과 설정된 자원 배정(Configured Grant)을 해제하고 정렬 상태를 유지하지 않으며, 이후 상향 전송이 필요할 때 랜덤 액세스 등으로 정렬을 다시 확보한다 |
| B. 수신 휴지·보조 셀 비활성 위조 | 시나리오 A와 같은 능력 | 같은 조건. 보조 셀 비활성은 RRC가 설정한 셀 범위 안의 선택이고, 수신 휴지 명령은 MAC 절차에 따른 동작 제어 | 수신 지연, 처리량 감소 |
| C. 경쟁 해결 방해 | 랜덤 액세스 시점을 노려 신호를 보낼 수 있는 장비 | 경쟁 기반 랜덤 액세스 중인 단말 | 특정 단말의 접속 지연·실패 → [03-05](03-05-PRACH_Attack.md) |
| D. HARQ 피드백 방해·위조 | 피드백 자원에 신호를 겹쳐 보내거나 방해할 수 있는 장비 | 피드백 자원의 위치·시점 파악 | 재전송 증가, 전송 지연, 전달 실패, 처리량 감소. 남은 손실은 RLC 확인 모드 재전송이 따로 복구할 수 있다 |
| E. 가짜 기지국에서의 MAC 통제 | 단말을 연결시킨 가짜 기지국 | 단말이 가짜 기지국에 연결 | MAC 동작 전체의 통제. 영향은 가짜 기지국 문제의 일부다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| F. 침해된 분산 부분의 악용 | DU 장비·관리 접근 침해 | 침해된 DU가 정상 지위로 동작 | 그 DU가 서비스하는 단말의 스케줄링·재전송·MAC 동작 조작, 데이터 전달의 차단·지연. PDCP로 보호된 내용은 드러나지 않는다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant G as 정상 기지국
    participant U as 단말
    participant X as 공격 장비
    Note over G,U: 보안 활성화 이후 연결 유지
    X->>X: 셀 동기, 무선 식별자·스케줄링 관찰
    G->>U: 정상 하향 전송
    X->>U: 같은 자원에 위조 MAC CE 겹쳐 보냄
    Note over U: 위조 신호가 먼저 해독되면<br/>MAC CE를 따름 (PDCP 보호 대상 아님)
    U->>G: 어긋난 시점의 상향 전송
    Note over G: 상향 수신 실패
```

텍스트 설명: 단말은 정상 기지국과 보안이 활성화된 연결을 유지하고 있다. 공격 장비는 셀에 동기하고 단말의 무선 식별자와 스케줄링을 관찰한 뒤, 정상 하향 전송과 같은 자원에 위조 MAC CE를 겹쳐 보낸다. 위조 신호가 단말에 먼저 해독되면 단말은 그 MAC CE를 따른다. MAC CE는 PDCP 보호 대상이 아니기 때문이다. 예를 들어 전송 시점 조정이 위조되면 단말의 상향 전송 시점이 어긋나 기지국이 수신하지 못한다. 시간 정렬을 다시 확보하는 절차는 그 뒤의 별도 동작이다. 이 그림은 설명용 모델이며 실제 성립 여부는 동기 정밀도, 수신 세기, 단말 구현에 따른다.

- 외부 공격자의 시나리오(A~D)는 **셀과의 정밀한 동기와 신호 겹쳐 보내기 능력**을 전제로 한다. 전파 사용은 각국 전파법의 규제를 받는다.
- 이 문서는 신호 생성·주입 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 상향 수신 실패, 수신 지연, 처리량 감소, 재전송 증가, 접속 지연 | 주입이 성공하는 동안. 시간 정렬 재확보와 RLC 재전송 같은 정상 절차가 피해를 줄이지만 공격을 막는 기능은 아니다 |
| 무결성(Integrity) | 단말의 무선 동작(보조 셀·빔 설정의 선택, 수신 휴지, 상향 시간 정렬)이 바뀐다 | 사용자 데이터와 RRC 메시지는 PDCP 보호를 받으므로 그 내용이 바뀌지는 않는다(무결성 보호가 꺼진 사용자 평면(User Plane)은 별도 문제) |
| 기밀성(Confidentiality) | 이 위협만으로 보호된 내용이 드러나지는 않는다 | MAC CE·HARQ는 내용 보호와 무관하다 |
| 프라이버시(Privacy) | 전송 시점 조정 값은 상향 전파 지연과 관련되므로, 연구 환경에서는 단말–기지국 거리나 위치를 추정하는 단서로 쓰였다. 표준이 위치 측정 기능으로 정의한 값은 아니다 | 무선 식별자와 단말의 연결, 관찰 위치. 값의 양자화 간격, 시간 동기(Time Synchronization) 오차, 전파 환경 때문에 정확도가 제한된다 |

- 영향은 대개 **해당 단말·셀의 성능 저하와 일시적 서비스 방해**에 그친다. 영향의 크기는 주입의 지속 시간과 정밀도, 단말이 비정상 값을 어떻게 처리하는지에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| RRC가 설정한 자원·설정만 활성화하는 MAC CE의 규격 처리 | 표준 구조와 단말 구현 | 보조 셀·빔 설정 같은 항목의 변경을 보호된 설정 범위로 제한한다. 수신 휴지·전송 시점 조정 명령에는 해당하지 않으며, MAC CE 자체의 위조는 막지 못한다. 단말이 규격 밖 값을 거부하는지 시험해야 한다 |
| RLC 확인 모드 재전송과 시간 정렬 재확보 | 표준 구조 | HARQ 방해·시점 조정 위조 뒤 남은 손실과 정렬 상실을 복구한다. 공격을 막는 기능은 아니며 지속 공격에는 성능 저하가 남는다 |
| 가짜 기지국 대응 | 운영 통제와 연구 단계 방안 | 시나리오 E의 전제를 줄인다 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| 분산 부분과 F1 구간 보호, 관리 접근 통제(Access Control) | 표준이 정의한 수단(F1 보호 지원)과 사업자 운영 | 시나리오 F를 줄인다. F1 보호의 실제 적용은 규격 요구와 사업자 보안 정책(Security Policy)에 따른다 → [04-01](../04-gnb-interfaces/04-01-gNB_Impersonation.md) |
| 간섭·이상 신호 탐지와 규제 집행 협조 | 사업자 운영과 당국 | 주입 장비의 위치를 찾아 제거한다. 집행 권한은 당국에 있다 |

- MAC CE의 암호 보호는 *3GPP TS 33.501 V19.7.0 (Release 19)*가 정의한 기능이 아니다. 보호 방안을 다룬 연구 제안은 있으나 표준 기능으로 쓰지 않는다.

### 6.2 탐지

- 셀·단말별 상향 시간 정렬 상실, 정렬 재확보를 위한 랜덤 액세스, HARQ 재전송률, 블록 오류율(BLER:Block Error Rate)이 특정 지역·시간에 몰리는지 본다.
- 기지국이 보낸 MAC CE와 단말의 이후 동작이 맞지 않는 경우(보내지 않은 비활성·휴지 동작)가 반복되면 주입을 의심한다.

### 6.3 점검

- 단말이 설정 범위 밖이거나 앞뒤가 맞지 않는 MAC CE를 규격대로 처리하는지, DU와 F1 구간의 보호·관리 접근 통제가 적용되는지, 무선 품질 지표의 이상 감시가 있는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(MAC 계층의 무보호)**와 **구현 결함·침해**를 나눠 적는다. MAC CE에 암호 보호가 없는 것 자체를 장비의 결함으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.321* | MAC 제어 요소, HARQ, 전송 시점 조정 |
| 3GPP | *3GPP TS 38.213* | 물리 계층의 HARQ 피드백과 전송 시점 절차 |
| 3GPP | *3GPP TS 38.331* | MAC CE가 활성·선택하는 RRC 설정 |
| 3GPP | *3GPP TS 33.501* | 접속 계층 보안의 적용 계층 |
| 3GPP | *3GPP TS 38.401* | 분리형 기지국의 계층 배치 |
| 미국 | NIST CSWP 36 | 5G 보안 기능 개요 |
| 미국 | CISA·NSA 5G 자료 | 무선 구간 위협 벡터 |
| 유럽 | ENISA 5G 규격 보안(ENISA Security in 5G Specifications), ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 3GPP 통제의 적용 범위, 무선 구간 위협 |
| 논문 | P1 | 5G SA 공격 조사(RAN 공격 포함) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [NAS & Access Stratum Security](../../fundamentals/nas-access-stratum-security.md) — 접속 계층 보호 구간
- [03-07 RRC Manipulation](03-07-RRC_Manipulation.md) — RRC 메시지 악용
- [03-12 Timing Attack](03-12-Timing_Attack.md) — 동기·물리 계층 위조
- [03-05 PRACH Attack](03-05-PRACH_Attack.md) — 접속 단계 자원 고갈
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 가짜 기지국
- [Security Risks 03. RAN](README.md)

## 출처

- 3GPP, *TS 38.321*, *TS 38.213*, *TS 38.331*, *TS 33.501*, *TS 38.401*.
- NIST CSWP 36, CISA·NSA 5G 자료, ENISA 5G 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
