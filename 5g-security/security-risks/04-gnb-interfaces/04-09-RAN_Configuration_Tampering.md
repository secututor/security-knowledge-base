# 04-09. RAN Configuration Tampering (기지국 설정 변조)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, O-RAN=Open Radio Access Network, GSMA=GSM Association

## 1. 개요 (What)

RAN Configuration Tampering(기지국 설정 변조)은 공격자가 기지국(gNB:next generation NodeB)의 **설정값이나 소프트웨어를 허가 없이 바꿔** 보안 수준을 낮추거나, 서비스를 방해하거나, 단말 정보를 의도하지 않은 곳으로 보내게 하는 위협이다. 기지국의 동작은 운영 관리 체계(OAM:Operations, Administration and Maintenance)가 내려보내는 설정에 크게 의존한다. 접속 계층 알고리즘의 우선순위(AS Algorithm Priority List), 인터페이스 보호 설정, 셀·이웃 관계(Neighbour Relation)·이동 파라미터(Mobility Parameters), 추적·측정 수집(Trace and Measurement Collection) 설정이 모두 설정으로 정해진다.

- 이 위협의 출발점은 무선 구간이나 시그널링이 아니라 **관리 경로**다. 관리 시스템·관리 계정·현장 유지보수 접속·소프트웨어 공급 경로 가운데 하나가 침해되면, 공격자는 정상 관리 권한으로 설정을 바꾼다. 그래서 바뀐 설정은 정상 절차로 적용되고, 인터페이스의 암호 보호나 상호 인증(Mutual Authentication)으로는 막히지 않는다.
- 이 문서는 04-09 RAN Configuration Tampering을 다룬다. 관리·자동화 계층에서 기지국을 제어하는 O-RAN 구성요소(RIC:RAN Intelligent Controller·xApp·rApp)의 침해는 [09-01 Near-RT RIC Compromise](../09-oran-security/09-01-Near-RT_RIC_Compromise.md), 가상화·오케스트레이션 계층의 침해는 [08. NFV & Cloud](../08-nfv-cloud/README.md), 장비·소프트웨어 공급망(Software Supply Chain)은 [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md), 망 전체의 보안 설정 오류는 [10-05 5G Security Misconfiguration](../10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md)에서 다룬다.
- 기지국 관리 보안의 표준 요구는 [04-01 gNB Impersonation 3. 취약점](04-01-gNB_Impersonation.md#3-취약점-why-possible)의 장비 침해 행과, 제품 보안 보증(Product Security Assurance)은 [5G Security in Practice 3.1 제품 보안 보증](../../fundamentals/5g-security-in-practice.md#31-제품-보안-보증)에 있다.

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
| 접속 계층 보안(Access Stratum (AS) Security) 설정 | 암호화·무결성(Integrity) 알고리즘의 우선순위 목록, 무보호 알고리즘(Null Algorithm)의 허용 | 기지국은 관리 체계가 설정한 우선순위 목록과 단말 보안 능력(UE Security Capabilities)으로 알고리즘을 고른다 |
| 인터페이스 보호 설정 | N2·N3·Xn·F1·E1의 IPsec(Internet Protocol Security)·DTLS(Datagram Transport Layer Security) 설정, 인증서와 신뢰 설정 | 구간 보호를 켜고 끄거나 상대 검증 기준을 바꾼다 |
| 셀·무선 파라미터 | 셀 차단(Cell Barring), 송신 출력(Transmit Power), 주파수·시분할 구성(TDD Configuration), 접속 제한(Access Barring) | 셀의 가용성(Availability)과 이웃 셀 간섭에 직접 영향을 준다 |
| 이웃 관계와 이동 파라미터 | 이웃 셀 목록, 물리 셀 식별자(PCI:Physical Cell Identity), 핸드오버 기준 | 단말이 어느 셀로 이동하는지 정한다 |
| 추적·측정 수집 설정 | 추적 기능(Trace Function)과 측정 수집(MDT:Minimization of Drive Tests)의 활성화, 수집 대상과 전달처 | 단말 관련 측정·위치 정보를 모아 보낸다 |
| 소프트웨어와 설정 파일 | 기지국 소프트웨어, 설정 백업·적용 파일 | 설정 변경과 지속성의 수단 |
| 관리 경로 | 관리 시스템, 관리 계정, 현장 유지보수 접속, 자동 설정 기능 | 변조의 진입점 |

- 핵심 표면은 **기지국이 정상 절차로 받아들이는 관리 지시**와 **그 지시를 보낼 수 있는 관리 경로의 신뢰**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 관리 시스템·계정의 침해 | 관리 시스템이나 관리 계정이 침해되면 공격자는 정상 권한으로 설정을 바꾼다. *3GPP TS 33.501*은 관리 시스템에 의한 기지국 설정의 인증·인가(Authorization), 관리 통신의 기밀성(Confidentiality)·무결성·재생 방지(Replay Protection) 보호 같은 요구를 정의하지만, 인증된 관리 주체가 침해되면 이 요구로 막지 못한다 | 구현·운영 | 관리 시스템·계정·자격 증명(Credential)의 침해 |
| 넓은 관리 권한 | 관리 계정 하나가 많은 기지국과 모든 설정 항목을 바꿀 수 있으면, 계정 하나의 침해가 넓은 범위로 퍼진다 | 사업자 설계·운영 | 역할별 권한 분리가 없음 |
| 현장 유지보수 접속 | 기지국 사이트(Cell Site)의 현장 접속 단자나 기본 계정(Default Account)으로 설정에 접근할 수 있다 | 구현·운영 | 사이트 물리 접근, 현장 접속의 인증·비활성화 미비 |
| 소프트웨어·설정 파일의 무결성 | 승인되지 않은 소프트웨어나 바뀐 설정 파일이 적용된다. 규격은 승인된 소프트웨어 사용과 업데이트의 설치 전 검증을 요구하지만, 서명 키(Signing Key)나 빌드·배포 경로가 침해되면 검증을 통과한다 | 구현·운영 | 배포 경로·서명 키의 침해, 또는 검증 미적용 |
| 보안 약화가 가능한 설정 항목 | 무보호 암호화 알고리즘(Null Ciphering Algorithm)을 높은 우선순위로 두거나, 구간 보호를 끄거나, 인증서 검증을 느슨하게 하는 설정이 정상 절차로 적용된다. 무보호 암호화 알고리즘(NEA0)과 무보호 무결성 알고리즘(NIA0)은 따로 봐야 한다. NEA0은 기밀성 보호를 쓰지 않는 선택으로, 우선순위가 높고 단말도 지원하면 무선 구간 암호화가 적용되지 않을 수 있다. NIA0은 RRC와 사용자 평면(User Plane)의 일반 무결성 보호에 쓸 수 없고 미인증 긴급 세션(Unauthenticated Emergency Session) 예외에서만 허용되며, 그 지원이 규제상 필요하지 않은 배포에서는 기지국에서 비활성화해야 한다. 이 범위 밖에서 NIA0이 쓰이게 하는 설정은 규격을 벗어난다 | 표준이 허용한 설정 선택과 그 범위 밖의 구성 | 설정 변경 권한과 변경 검토의 부재 |
| 자동 설정 기능 | 자동 이웃 관계(ANR:Automatic Neighbour Relation) 기능은 단말의 이웃 셀 측정 보고(물리 셀 식별자)와 필요 시 요청하는 전역 셀 식별자(CGI:Cell Global Identifier) 보고로 이웃 관계를 자동 관리한다. 가짜 셀 신호가 단말 측정에 영향을 주면 입력이 오염될 가능성이 있으나, 그것이 실제 이웃 설정에 반영되는지는 CGI 확인, 망의 검증, 구현별 정책에 따라 다르며 공격 가능성은 연구 문헌과 실험 환경에서 확인할 문제다 | 구현과 사업자 설정(Operator Configuration), 연구 문헌 수준의 공격 가설 | 자동 설정의 입력을 조작할 수 있는 위치(예: 가짜 셀 신호), 자동 변경의 검토 부재 |
| 변경 감지의 부재 | 기준 설정(Baseline Configuration)과의 차이, 변경 이력, 변경 주체를 감시하지 않으면 변조가 오래 남는다 | 운영 | 설정 기준과 감사 기록(Audit Log)이 없음 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 알고리즘 우선순위나 보호 설정을 관리 체계가 정하는 것은 표준 구조이고, 위험을 가르는 것은 관리 경로의 보호와 변경 통제다.
- 설정 변조는 다른 위협의 **준비 단계**가 되는 경우가 많다. 구간 보호를 끄면 [04-03](04-03-NGAP_Manipulation.md)의 도청·변조가, 무선 파라미터를 바꾸면 [03-12](../03-ran-security/03-12-Timing_Attack.md)의 간섭이, 이웃 관계를 바꾸면 이동 왜곡이 쉬워진다.

**4G와의 차이.** 4G 기지국도 관리 체계의 설정에 의존하고 같은 위협이 있다. 5G는 기지국 분리 구조(Split Architecture), 가상화 기반(NFVI:NFV Infrastructure), O-RAN의 관리·자동화 인터페이스처럼 설정을 바꿀 수 있는 경로와 주체가 늘어난 구성이 가능하다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 접속 계층 보안 약화 | 관리 권한 확보 | 무보호 암호화 알고리즘(NEA0)의 우선순위를 높일 수 있고 변경 검토가 없음, 단말도 NEA0을 지원 | 해당 기지국에서 무선 구간 암호화가 적용되지 않는 연결. 무선 구간 관찰이 함께 있어야 내용이 드러난다 |
| B. 인터페이스 보호 해제 | 관리 권한 확보 | 구간 보호·인증서 검증 설정을 바꿀 수 있음 | 구간 도청·변조의 전제를 만듦 → [04-03](04-03-NGAP_Manipulation.md), [04-06](04-06-F1-C_Attack.md) |
| C. 셀·무선 파라미터 변경 | 관리 권한 또는 현장 접속 | 셀 차단·출력·시분할 구성을 바꿀 수 있음 | 서비스 중단, 이웃 셀 간섭 |
| D. 이웃 관계·이동 파라미터 왜곡 | 관리 권한, 또는 자동 설정의 입력 조작(연구 문헌 수준) | 바뀐 값이 CGI 확인·망 검증·검토 없이 적용 | 이동 실패, 특정 셀(가짜 셀 포함)로의 유도 보조 → [01-05](../01-ue-privacy/01-05-False_Base_Station.md) |
| E. 추적·측정 수집 설정 오용 | 관리 권한 확보 | 수집 대상·전달처를 바꿀 수 있고, MDT의 사용자 동의(User Consent) 확인 같은 규격의 수집 조건을 우회할 수 있음 | 단말 측정·위치 관련 정보의 의도하지 않은 수집·전달 |
| F. 변조된 소프트웨어·설정의 지속 | 배포 경로·서명 키 또는 현장 접속 | 검증을 통과하거나 검증이 적용되지 않음 | 재시작 뒤에도 남는 변경 → [10-04](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격자
    participant M as 관리 시스템
    participant G as 기지국
    participant U as 단말
    X->>M: 관리 계정 침해
    M->>G: 설정 변경 (인증된 관리 통신)
    Note over G: 정상 절차로 적용<br/>예: 알고리즘 우선순위 변경
    G->>U: 바뀐 설정에 따른 보안 모드
    Note over M,G: 기준 설정 비교·변경 감사로 탐지
```

텍스트 설명: 공격자가 관리 계정을 침해하면 관리 시스템은 인증된 관리 통신으로 기지국에 설정 변경을 보낸다. 기지국은 이를 정상 관리 지시로 받아 적용하며, 예를 들어 알고리즘 우선순위가 바뀌면 이후 단말과의 보안 모드 절차(Security Mode Command Procedure)에 그 설정이 반영된다. 관리 통신의 암호 보호와 인증은 정상이므로 이 경로에서 변조를 막지 못하고, 기준 설정과의 비교와 변경 감사로 찾아내야 한다. 이 그림은 설명용 모델이며 실제 관리 구조와 적용 방식은 사업자와 장비 구현에 따른다.

- 모든 시나리오는 **관리 경로(시스템·계정·현장 접속·배포 경로)의 침해**나 **자동 설정 입력의 조작**을 전제로 한다.
- 이 문서는 설정 변경 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 무선 구간·인터페이스 구간 보호의 약화, 측정·위치 관련 정보의 의도하지 않은 전달 | 보안 설정이 바뀌고 해당 구간을 관찰할 수 있는 경우, 또는 수집 설정이 바뀐 경우 |
| 무결성(Integrity) | 기지국 동작과 이동 결정의 왜곡 | 바뀐 설정이 적용되는 동안 |
| 가용성(Availability) | 셀 중단, 간섭, 이동 실패 | 셀·무선 파라미터가 바뀐 경우 |
| 영향 범위 | 침해된 관리 권한이 닿는 기지국 전체 | 권한 분리와 변경 범위 제한에 따라 다르다 |

- 영향의 크기는 **침해된 관리 권한의 범위와 변경이 탐지되기까지의 시간**에 달려 있다. NAS(Non-Access Stratum)로 보호된 내용과 코어의 가입자 정보는 기지국 설정 변조만으로 바뀌지 않는다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 관리 통신의 보호와 관리 주체의 인증·인가 | 표준 요구와 사업자 운영 | 관리 경로 밖의 변조를 막는다. 관리 주체가 침해되면 막지 못한다 |
| 역할별 관리 권한 분리, 다단계 승인, 변경 범위 제한 | 사업자 운영 | 계정 하나의 침해가 퍼지는 범위를 줄인다 → [PAM](../../../security-fundamentals/access-control/pam.md) |
| 보안 설정의 허용 범위 고정(무보호 알고리즘·보호 해제 설정의 제한) | 사업자 정책과 장비 기능 | 시나리오 A·B의 효과를 줄인다. 장비가 이런 제한을 지원해야 한다 |
| 현장 유지보수 접속의 인증·비활성화와 기본 계정 제거 | 사업자 운영과 장비 구현 | 사이트 물리 접근만으로 설정을 바꾸지 못하게 한다 |
| 소프트웨어·설정 파일의 서명 검증과 배포 경로 보호 | 표준 요구(설치 전 검증)와 사업자 운영 | 시나리오 F를 줄인다. 서명 키·빌드 경로가 침해되면 검증을 통과한다 |
| 자동 설정 변경의 검토와 범위 제한 | 사업자 설정 | 조작된 입력으로 인한 자동 변경을 줄인다. 자동화의 이점과 균형이 필요하다 |
| 제품 보안 보증(SCAS:Security Assurance Specification·NESAS:Network Equipment Security Assurance Scheme) | 표준·업계 평가 체계 | SCAS(gNB는 *3GPP TS 33.511*)는 제품군의 보안 보증 요구를, NESAS는 제조사의 개발·제품 수명주기 절차(Vendor Development and Product Lifecycle Processes) 평가와 제품 평가를 다룬다. 조달 단계에서 장비의 관리 보안 기능을 확인하지만, 운영망의 설정 무결성이나 운영 중 보안 상태를 지속적으로 보장하지 않으므로 관리 접근 통제(Access Control)와 변경 감사가 따로 필요하다 |

### 6.2 탐지

- 기지국 설정을 기준 설정과 주기적으로 비교하고, 보안 관련 항목(알고리즘 우선순위, 보호 설정, 추적·수집 설정)의 차이를 우선 경보한다.
- 관리 계정별 변경 이력과 변경 범위를 감사하고, 평소와 다른 시간·대상·규모의 변경을 찾는다.
- 기지국에서 무보호 알고리즘이 선택된 연결, 보호되지 않은 인터페이스 연결이 새로 나타나는지 본다.

### 6.3 점검

- 관리 권한 분리와 승인 절차, 현장 접속 통제, 소프트웨어·설정 무결성 검증, 보안 설정의 허용 범위, 기준 설정 비교와 변경 감사를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(관리 체계가 설정을 정함)**와 **관리 경로의 보호·변경 통제(사업자 운영)**를 나눠 적고, 설정 항목 자체의 안전 여부는 사업자 보안 기준과 대조한다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처 |
| 3GPP | *3GPP TS 33.501* | 기지국 설정·관리 보안 요구, 알고리즘 우선순위 설정 |
| 3GPP | *3GPP TS 33.117*, *3GPP TS 33.511* | 일반 보안 보증 요구(Catalogue of General Security Assurance Requirements), 기지국 제품의 보안 보증(SCAS for the gNodeB Network Product Class) |
| 업계 | GSMA NESAS | 장비 보안 평가 체계 |
| O-RAN | O-RAN WG11 | 관리 인터페이스 보안 요구 |
| 미국 | NIST CSWP 36E, CISA·NSA 5G 자료 | 5G 망 보안 설계 원칙, 인프라 위협 벡터 |
| 유럽 | ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix) | 관리·설정 통제 |
| 논문 | P1 | 5G SA 공격 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Security in Practice](../../fundamentals/5g-security-in-practice.md) — 제품 보안 보증과 점검
- [04-01 gNB Impersonation](04-01-gNB_Impersonation.md) — 기지국 장비 침해
- [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md), [04-06 F1-C Attack](04-06-F1-C_Attack.md) — 보호 해제 뒤의 구간 공격
- [09-01 Near-RT RIC Compromise](../09-oran-security/09-01-Near-RT_RIC_Compromise.md) — O-RAN 제어 계층
- [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) — 공급망
- [Security Risks 04. gNB Interfaces](README.md)

## 출처

- 3GPP, *TS 38.401*, *TS 33.501*, *TS 33.117*, *TS 33.511*. GSMA NESAS. O-RAN WG11 보안 규격.
- NIST CSWP 36E, CISA·NSA 5G 자료, ENISA 5G 통제 매트릭스.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
