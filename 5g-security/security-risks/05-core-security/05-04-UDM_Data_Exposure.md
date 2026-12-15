# 05-04. UDM Data Exposure (가입자 데이터 노출)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

UDM Data Exposure(가입자 데이터 노출)는 홈망(Home Network)의 가입 데이터 관리 기능(UDM:Unified Data Management)과 그 데이터를 저장하는 저장소(UDR:Unified Data Repository)에 있는 **가입자 식별자, 가입 정보, 등록 위치, 인증 관련 정보가 허가되지 않은 주체에게 드러나거나 바뀌는** 위협이다. UDM은 영구 식별자(SUPI:Subscription Permanent Identifier)와 가입 정보를 다루고, 은폐된 식별자(SUCI:Subscription Concealed Identifier)를 복원하는 기능(SIDF:Subscription Identifier De-concealing Function)과 인증 자격 증명(Credential)을 다루는 기능(ARPF:Authentication credential Repository and Processing Function)이 UDM 쪽 구조에 포함된다. 두 기능의 책임은 다르다. SIDF는 SUCI에서 SUPI를 복원하고, ARPF는 장기 인증 키(Long-term Key)로 인증 벡터(AV:Authentication Vector)와 인증 관련 키를 만든다. 그래서 이곳의 노출은 개별 망 기능(NF:Network Function)의 장애가 아니라 **많은 가입자의 프라이버시와 인증 기반**에 영향을 준다.

- 노출 경로는 크게 셋이다. 정상 서비스 인터페이스를 통한 과다 조회, UDM·UDR 자체나 저장소의 침해, 운영 데이터(백업·로그·덤프)의 유출이다.
- 이 문서는 05-04 UDM Data Exposure와 함께 05-05 UDR Data Exposure(가입자 데이터 저장소 공격)를 다룬다. 두 이슈는 **홈망의 가입자 데이터가 저장·제공되는 지점의 노출**이라는 점이 같다.
- 인증 처리 기능 자체의 공격은 [05-06 AUSF Attack](05-06-AUSF_Attack.md), 망 기능 사이 호출의 인가(Authorization) 우회와 가장은 [06-06 OAuth Token Abuse](../06-sba-security/06-06-OAuth_Token_Abuse.md)와 [06-01 NF Impersonation](../06-sba-security/06-01-NF_Impersonation.md), 외부 응용(AF:Application Function)에 대한 망 정보 개방(Network Exposure)은 [06-04 SBA API Abuse](../06-sba-security/06-04-SBA_API_Abuse.md), 무선 구간의 식별자 노출은 [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md)에서 다룬다.
- 식별자와 SUCI 복원의 구조는 [Subscriber Identity & Privacy 2.2 SUCI 만들기와 복원](../../fundamentals/subscriber-identity-privacy.md#22-suci-만들기와-복원)에, 키를 갖는 곳은 [5G Key Hierarchy 3.4 키를 갖는 곳](../../fundamentals/key-hierarchy.md#34-키를-갖는-곳)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 노출이 가능한가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 가입 정보 조회 서비스(Nudm_SubscriberDataManagement (SDM) service) | 가입 정보(허용 슬라이스(Allowed NSSAI)·데이터망(DN:Data Network), 속도 한도(subscribed AMBR) 등) | 서빙망(Serving Network)의 AMF(Access and Mobility Management Function)·SMF(Session Management Function) 등이 가입 정보를 받아 간다 |
| 등록 위치 관리 서비스(Nudm_UEContextManagement (UECM) service) | 단말을 서빙하는 AMF·SMF 정보 | 어느 망·기능이 단말을 맡고 있는지 알려 준다 |
| 인증 정보 서비스(Nudm_UEAuthentication service) | 인증 벡터, SUCI 복원 결과 | 인증 서버 기능(AUSF:Authentication Server Function)이 인증 과정에서 요청한다 |
| 장기 비밀 | 가입자별 장기 인증 키, SUCI 복원용 홈망 개인키(Home Network Private Key) | UDM 쪽 보안 환경(ARPF·SIDF)에서 다룬다. 장기 인증 키는 가입자 인증의, 홈망 개인키는 식별자 보호의 기반이다 |
| UDR | 가입 데이터, 정책 데이터(Policy Data), 외부 노출용 구조화 데이터(Structured Data for Exposure), 응용 데이터(Application Data) 등 | UDM·정책 기능(PCF:Policy Control Function)·망 노출 기능(NEF:Network Exposure Function) 등이 UDR 서비스로 조회·변경·변경 알림 구독(data change notification subscription)을 한다 |
| 운영 데이터 | 백업, 로그, 덤프, 관리 화면 | 서비스 인터페이스 밖의 노출 경로 |

- 핵심 표면은 **정상 호출자(NF Service Consumer)가 가입자 단위로 데이터를 받아 가는 서비스 인터페이스**와 **장기 비밀과 대량 가입자 데이터를 저장하는 곳**이다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 정상 호출자의 넓은 조회 | 망 기능 사이 호출의 인가는 접근 토큰(Access Token)으로 호출 권한을 제한하며, 토큰에 망 기능 유형(NF Type)·서비스·망·슬라이스 같은 권한 범위를 반영할 수 있다. 다만 이런 망 기능 수준의 호출 권한이 **특정 가입자에 대한 개별 요청의 정당성**까지 자동으로 보장하지는 않으므로, UDM 같은 데이터 제공 기능은 가입자의 등록 상태, 요청 기능과 가입자 문맥(UE Context)의 관계, 서비스별 접근 조건을 추가로 확인해야 한다 | 표준 구조와 구현 | 조회 권한을 가진 망 기능의 침해, 제공하는 쪽(NF Service Producer)의 가입자 단위 확인 미흡 |
| 인가 설정 | 접근 토큰의 허용 범위가 넓거나, 정적 인가 정책(static authorization policy)이 필요 이상의 호출자에게 조회를 허용한다 | 사업자 설정 | 넓은 인가 설정과 호출자 침해 → [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| 로밍 경계 | 방문망(Visited Network)의 망 기능도 홈망 UDM의 서비스를 쓴다. 사업자 사이 통신은 경계 보호 기능(SEPP:Security Edge Protection Proxy)의 메시지 보호·여과·정책을 거치지만, SEPP가 가입자별 접근 허용을 직접 판단하는 것은 아니며 실제 접근은 망 기능 인가와 UDM의 서비스별 확인에 따라 제한된다. 이 확인과 데이터 최소 제공 설정이 약하면 과다 조회가 가능하다 | 사업자 설정과 파트너 정책 | 로밍 파트너 쪽의 침해나 오남용 |
| 저장소 직접 접근 | UDR이나 그 아래 데이터베이스에 서비스 인터페이스를 거치지 않고 접근할 수 있으면 인가 통제를 우회한다 | 구현·운영 | 저장소 관리 경로·네트워크 경로의 노출 |
| 장기 비밀의 보관 | 규격은 장기 인증 키가 물리적 공격으로부터 보호되고 보호되지 않은 상태로 UDM·ARPF의 보안 환경을 벗어나지 않도록 요구한다. 다만 UDR에 저장되는 가입 자격 증명의 보호와 UDR–ARPF 사이 전달 보호의 구체적 방식은 구현에 맡겨져 있다. 보안 환경이나 관리 계정이 침해되면 이 요구로 막지 못한다 | 구현·운영 | 보관 환경·관리 계정·키 관리(Key Management) 체계의 침해 |
| 운영 데이터의 노출 | 백업·로그·덤프에 가입자 식별자나 비밀이 남고 보호가 약하다 | 구현·운영 | 해당 데이터에 대한 접근 |
| 처리 결함 | 비정상 요청 처리 오류로 다른 가입자의 데이터가 응답에 섞이거나 권한 확인이 건너뛰어진다 | 구현 결함 | 해당 결함과 호출 권한 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 인가된 망 기능에 가입 정보를 제공하는 것은 표준 구조이고, 위험을 가르는 것은 인가 범위, 가입자 단위 확인, 저장소와 비밀의 보호다.
- 서비스 인터페이스의 전송 보호와 상호 인증(Mutual Authentication)은 호출자 가장과 도청을 막지만, **인가를 통과한 침해된 호출자의 과다 조회**는 막지 못한다.

**4G와의 차이.** 4G의 가입자 데이터베이스(HSS:Home Subscriber Server)도 Diameter로 가입 정보와 인증 벡터를 이동성 관리 기능(MME:Mobility Management Entity)에 제공했고 응답 확인은 MME가 했으며, 로밍 경계의 시그널링 여과가 사업자 몫이었다. 5G는 UDM 앞단과 UDR 저장소를 나누고, 서비스 기반 인터페이스(SBI:Service-Based Interface)의 인가와 로밍 경계의 SEPP를 구조에 넣었다. 대신 UDR을 여러 기능이 함께 쓰므로 저장소 접근 통제(Access Control)의 범위가 넓어진다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 침해된 망 기능의 과다 조회 | 조회 권한을 가진 코어 망 기능의 침해 | 인가가 서비스 수준에 머물고 가입자 단위 확인이 약함 | 여러 가입자의 가입 정보·등록 위치 |
| B. 넓은 인가 설정의 악용 | 조회 권한이 필요 없는 망 기능의 침해 | 인가 설정이 그 기능에도 조회를 허용 | 가입 정보 조회 → [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| C. 로밍 경로의 과다 조회 | 로밍 파트너 쪽의 침해나 오남용 | 홈망 경계 정책·데이터 최소 제공이 약함 | 홈망 가입자의 가입 정보·등록 위치 |
| D. 저장소 직접 접근 | 저장소 관리 경로·네트워크 경로 접근 | 저장소가 서비스 인터페이스 밖에서 접근 가능 | 대량 가입 데이터, 데이터 변경 가능성 |
| E. 장기 비밀 유출 | 보관 환경·관리 계정·키 관리 체계의 침해 | 비밀이 보호된 환경 밖에서 접근 가능 | 장기 인증 키 유출 시 그 가입자의 인증 관련 값을 계산할 수 있어 인증 위장(Subscriber impersonation)과 파생 키 침해 위험. 홈망 개인키 유출 시 그 키에 대응하는 공개키로 만든 SUCI의 복원 위험 |
| F. 운영 데이터 유출 | 백업·로그 저장소 접근 | 보호·최소화 미흡 | 식별자·가입 정보 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 침해된 망 기능
    participant N as NRF
    participant U as UDM
    participant R as UDR
    X->>N: 접근 토큰 요청
    N-->>X: 서비스 수준 토큰 (인가 설정에 따름)
    X->>U: 가입자 A·B·C 가입 정보 조회
    Note over U: 토큰 검증 통과<br/>가입자 단위 정당성 확인이 약하면 응답
    U->>R: 데이터 조회
    R-->>U: 가입 정보
    U-->>X: 여러 가입자의 정보
```

텍스트 설명: 침해된 망 기능이 NRF(Network Repository Function)에서 접근 토큰을 받는다. 토큰은 인가 설정에 따른 서비스 수준의 권한을 나타낸다. 이 기능이 여러 가입자의 가입 정보를 UDM에 조회하면, UDM은 토큰 검증을 통과한 호출에 대해 UDR에서 데이터를 읽어 응답한다. 이때 각 조회가 그 가입자에 대해 정당한지(호출 기능이 실제로 그 가입자를 서빙하는지 등)를 확인하지 않으면 여러 가입자의 정보가 드러난다. 이 그림은 설명용 모델이며 실제 인가·확인 방식은 규격의 선택 사항과 구현에 따른다.

- 시나리오 A·B·C는 **인가를 받은 호출자 지위의 침해·오남용**을, D~F는 **저장소·비밀·운영 데이터에 대한 접근**을 전제로 한다.
- 이 문서는 조회 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 프라이버시(Privacy) | 영구 식별자, 가입 정보, 등록 위치(어느 망·기능이 서빙하는지)의 노출 | 조회나 저장소 접근이 성공한 범위 |
| 기밀성(Confidentiality) | 장기 인증 키 노출 시 인증 위장·파생 키 침해 위험, 홈망 개인키 노출 시 SUCI 복원 위험 | 장기 비밀이 드러난 경우. 장기 인증 키는 그 가입자에, 홈망 개인키는 그 키(키 식별자(Home Network Public Key Identifier))로 보호한 SUCI에 영향이 미친다. 실제 인증 위장은 순서 번호 동기화(SQN (Sequence Number) synchronization) 같은 인증 절차 조건과 함께 분석해야 한다 |
| 무결성(Integrity) | 가입 정보 변경에 따른 서비스 범위 변경 | 쓰기 권한이나 저장소 직접 접근이 있는 경우 |
| 영향 범위 | 개별 가입자부터 대량 가입자까지 | 노출 경로가 서비스 조회인지 저장소 접근인지에 따라 다르다 |

- 영향의 크기는 **노출 경로와 드러난 데이터의 종류**에 달려 있다. 가입 정보 조회와 장기 비밀 유출은 영향의 종류와 범위가 다르다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 서비스 기반 인터페이스의 상호 인증·전송 보호와 서비스 인가 | 표준이 정의한 수단, 적용은 사업자 설정 | 호출자 가장과 도청을 막는다. 인가를 통과한 침해된 호출자는 막지 못한다 |
| 인가 범위 최소화(호출자 유형·서비스·조건 제한) | 표준이 정의한 선택과 사업자 설정 | 시나리오 B의 범위를 줄인다 → [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| 제공하는 쪽의 가입자 단위 확인(현재 서빙 기능과 호출자의 대조 등) | 구현과 사업자 설정 | 시나리오 A의 과다 조회를 줄인다. 가입자 등록 상태, 요청 기능과 가입자 문맥의 관계, 서비스별 접근 조건을 확인한다. 확인 기준과 범위는 구현에 따라 다르다 |
| 로밍 경계 정책과 데이터 최소 제공 | 표준이 정의한 수단(SEPP)과 파트너 정책 | 시나리오 C를 줄인다. SEPP는 사업자 경계의 메시지 보호·여과를 맡고, 가입자별 접근은 UDM의 확인이 맡는다 |
| 저장소 접근 경로 제한과 저장 데이터 보호 | 사업자 운영 | 시나리오 D를 줄인다. 저장 시 암호화(Encryption at Rest)는 키 위치와 접근 권한에 따라 효과가 다르다 → [Data Protection](../../../cloud-security/data-protection/README.md) |
| 장기 비밀의 보호된 저장·처리(전용 보안 모듈 등)와 키 관리 | 표준 요구와 사업자 운영 | 시나리오 E를 줄인다. 관리 계정·키 관리 체계가 침해되면 효과가 줄어든다 |
| 운영 데이터 최소화(Data Minimization)와 보호(로그의 식별자 마스킹, 백업 암호화) | 사업자 운영 | 시나리오 F를 줄인다 |

### 6.2 탐지

- 호출자별 조회 가입자 수와 조회 유형을 기록하고, 평소보다 많은 가입자를 조회하거나 서빙하지 않는 가입자를 조회하는 호출자를 찾는다.
- 로밍 파트너별 조회량과 조회 대상을 감시한다.
- 저장소 직접 접근, 대량 내보내기, 장기 비밀을 다루는 환경의 관리 접근을 감사한다.

### 6.3 점검

- 인가 설정의 범위, 제공하는 쪽의 가입자 단위 확인, 로밍 경계 정책, 저장소 접근 경로, 장기 비밀 보관 환경, 운영 데이터의 최소화를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(인가된 호출자에 대한 데이터 제공)**와 **사업자 설정·운영(인가 범위, 가입자 단위 확인, 저장소·비밀 보호)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 29.503* | UDM 서비스(가입 정보·등록 위치·인증 정보) |
| 3GPP | *3GPP TS 29.504* | UDR 서비스 |
| 3GPP | *3GPP TS 33.501* | SBA 인가, 가입 자격 증명 보호, SUCI 복원 |
| 3GPP | *3GPP TS 23.501* | UDM·UDR 구조 |
| 미국 | NIST CSWP 36E | 5G 망 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(5G Security Controls Matrix) | 가입자 데이터 보호 통제 |
| 논문 | P4 | 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [Subscriber Identity & Privacy](../../fundamentals/subscriber-identity-privacy.md) — 식별자와 SUCI 복원
- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 서비스 인가와 로밍 경계
- [05-06 AUSF Attack](05-06-AUSF_Attack.md) — 인증 서버 공격
- [06-06 OAuth Token Abuse](../06-sba-security/06-06-OAuth_Token_Abuse.md) — 접근 토큰 남용
- [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md) — 무선 구간 식별자 노출
- [Security Risks 05. Core](README.md)

## 출처

- 3GPP, *TS 29.503*, *TS 29.504*, *TS 33.501*, *TS 23.501*.
- NIST CSWP 36E, ENISA 5G 통제 매트릭스.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
