# 05-06. AUSF Attack (인증 서버 기능 공격)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

AUSF Attack(인증 서버 기능 공격)은 홈망(Home Network)에서 가입자 인증을 처리하는 인증 서버 기능(AUSF:Authentication Server Function)을 **과부하시키거나, 침해해 키를 얻거나, 그 보호 서비스를 허가 없이 쓰려는** 위협이다. AUSF는 서빙망(Serving Network)의 인증 요청을 받아 가입 데이터 관리 기능(UDM:Unified Data Management)에서 인증 정보를 받고, 단말의 응답을 확인한 뒤 서빙망에 앵커 키(K_SEAF)를 넘긴다. 또 인증 결과로 만든 홈망 키(K_AUSF)를 보관하고, 이 키로 홈망이 단말에 보내는 일부 정보의 무결성(Integrity) 값을 만든다.

- AUSF는 **홈망이 인증 결과를 통제하는 지점**이다. 서빙망이 인증을 시작해도 성공 여부를 확정하고 앵커 키를 내주는 것은 홈망 AUSF다. 그래서 AUSF의 침해·오남용은 인증 결과와 키의 신뢰를 흔든다.
- 이 문서는 05-06 AUSF Attack을 다룬다. 인증 절차 전반의 공격 표면은 [02-01 5G-AKA Attack Surface](../02-auth-nas/02-01-5G-AKA_Attack_Surface.md)와 [02-02 EAP-AKA' Attack](../02-auth-nas/02-02-EAP-AKA_prime_Attack.md), 단말 쪽에서 시작하는 인증 폭주는 [02-03 Authentication DoS](../02-auth-nas/02-03-Authentication_DoS.md), 인증 뒤 키·컨텍스트의 노출은 [02-05 Authentication Context Exposure](../02-auth-nas/02-05-Authentication_Context_Exposure.md), UDM 쪽 인증 정보와 장기 비밀의 노출은 [05-04 UDM Data Exposure](05-04-UDM_Data_Exposure.md)에서 다룬다.
- 인증 흐름과 홈망 통제(home control)는 [5G Authentication 3.3 두 단계 응답 확인과 홈망 통제](../../fundamentals/authentication.md#33-두-단계-응답-확인과-홈망-통제)에, 앵커 키는 [5G Key Hierarchy 3.1 앵커 키 K_AUSF·K_SEAF](../../fundamentals/key-hierarchy.md#31-앵커-키-k_ausfk_seaf)에 있다.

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
| 단말 인증 서비스(Nausf_UEAuthentication service) | 인증 요청 처리, 응답 확인, 결과 확정 | 서빙망의 보안 앵커 기능(SEAF:Security Anchor Function, AMF:Access and Mobility Management Function와 같은 위치)이 호출한다 |
| 서빙망 이름(Serving Network Name) 확인 | 요청한 서빙망이 그 이름을 쓸 자격이 있는지 | AUSF는 인증 요청의 서빙망 이름을 요청한 서빙망과 대조한다 |
| 앵커 키 K_SEAF | 서빙망에 넘기는 키 | 서빙망의 NAS(Non-Access Stratum)·접속 계층 키의 기반 |
| 홈망 키 K_AUSF | AUSF와 단말에만 있는 키 | 홈망이 단말에 보내는 정보(SoR:Steering of Roaming·UPU:UE Parameters Update)의 보호와 응용 인증(AKMA:Authentication and Key Management for Applications) 키 계층에 쓰인다. 이런 기능을 지원하면 AUSF가 K_AUSF를 보관한다. AKMA에서는 K_AUSF에서 K_AKMA를 파생하고, K_AKMA에서 응용별 키(K_AF)를 다시 파생하므로 K_AUSF가 곧 응용 키는 아니다 |
| 홈망 정보 보호 서비스(Nausf_SoRProtection·Nausf_UPUProtection services) | 로밍 서빙망 선택 정보(Steering of Roaming)와 단말 파라미터 갱신(UE Parameters Update)의 무결성 값 계산 | UDM이 호출하며, 단말은 이 값으로 정보의 출처를 확인한다 |
| 인증 결과 통지(Authentication Result Confirmation) | 인증 결과를 UDM에 알리는 처리 | 홈망이 이후 절차에서 인증 이력을 활용하는 근거 |

- 핵심 표면은 **인증 결과를 확정하고 키를 내주는 처리**와 **K_AUSF로 무결성 값을 만들어 주는 서비스**다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 인증 요청의 처리 부담 | 인증 요청마다 UDM 조회, 응답 확인, 키 계산이 일어난다. SUCI(Subscription Concealed Identifier) 복원이 함께 필요하면 홈망 부담이 더 커진다 | 표준 구조 | 많은 인증 요청을 만들 수 있는 출발점(다수 단말, 침해된 서빙망 기능, 로밍 파트너) |
| 서빙망 쪽 호출자(NF Service Consumer)의 신뢰 | AUSF는 서빙망의 인증 요청을 처리해야 한다. 로밍 중에는 방문망(Visited Network)의 요청이 홈망 경계(SEPP:Security Edge Protection Proxy)를 거쳐 온다 | 표준 구조 | 서빙망 기능이나 로밍 파트너의 침해·오남용 |
| 서빙망 이름 확인의 구현 | 규격은 AUSF가 요청한 서빙망이 그 서빙망 이름을 쓸 자격이 있는지 확인하도록 한다. 확인이 약하면 다른 서빙망 이름으로 인증을 진행해 그 이름에 결합된 키를 얻을 위험이 커진다 | 표준 요구와 구현 | 확인 구현의 미흡과 요청을 보낼 수 있는 위치 |
| 보관 키의 노출 | AUSF는 K_AUSF와 인증 중간값을 다룬다. 메모리·저장소·로그에 남거나 실행 환경이 침해되면 드러난다 | 구현·운영 | AUSF 실행 환경·관리 접근의 침해 |
| 보호 서비스의 오남용 | 홈망 정보 보호 서비스는 UDM이 요청한 SoR·UPU 데이터에 가입자별 K_AUSF로 무결성 값을 계산해 준다. 이 서비스의 접근 권한이 탈취되거나 가입자별 요청 확인이 우회되면 허가되지 않은 보호 값을 만들어 단말 파라미터 변경을 시도할 위험이 있다. 실제 성공 여부는 망 기능 인증·인가, 가입자별 권한 확인, UPU 카운터(재생 방지(Replay Protection)), 단말 쪽 확인·처리 절차에 달려 있다 | 사업자 설정과 구현 | 서비스 인가(Authorization) 설정이 넓거나 호출자(UDM 등)의 침해 |
| 인증 결과 처리의 결함 | 응답 확인 전에 성공을 확정하거나 키를 넘기는 구현은 규격을 벗어난다 | 구현 결함 | 해당 결함 → [02-01](../02-auth-nas/02-01-5G-AKA_Attack_Surface.md) |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 서빙망의 인증 요청을 처리하고 키를 넘기는 것은 표준 구조이고, 위험을 가르는 것은 호출자 인가, 서빙망 이름 확인, 실행 환경과 키의 보호다.
- 서비스 기반 인터페이스(SBI:Service-Based Interface)의 상호 인증(Mutual Authentication)과 서비스 인가는 알 수 없는 호출자를 막지만, **인가를 받은 침해된 호출자**는 막지 못한다.

**4G와의 차이.** 4G에서는 홈망의 가입자 데이터베이스(HSS:Home Subscriber Server)가 인증 벡터(앵커 키 포함)를 서빙망(MME:Mobility Management Entity)에 넘기고, MME가 단말 응답을 기대 응답(Expected Response)과 비교해 인증을 끝냈다. 5G-AKA는 SEAF의 1차 확인(SEAF's HRES*/HXRES* check) 뒤 홈망 AUSF가 응답을 직접 비교해 최종 결과를 정하고, 성공한 뒤에야 앵커 키를 넘기도록 해 홈망 통제를 강화했다. 그만큼 AUSF가 인증의 신뢰 지점이 되고, 그 가용성(Availability)과 보호가 인증 전체에 영향을 준다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 인증 요청 폭주 | 다수 단말, 침해된 서빙망 기능, 또는 로밍 파트너 쪽 | 요청 제한·과부하 제어(Overload Control)가 약함 | AUSF·UDM 과부하, 정상 가입자의 인증 실패 → [02-03](../02-auth-nas/02-03-Authentication_DoS.md), [05-01](05-01-AMF_DoS.md) |
| B. 다른 서빙망 이름으로 인증 진행 | 서빙망 쪽 기능이나 로밍 경로의 침해 | AUSF의 서빙망 이름 확인이 약함 | 다른 서빙망 이름에 결합된 키를 얻을 위험. 정상 구현에서는 확인에 실패한다 |
| C. AUSF 침해 | AUSF 실행 환경·관리 접근의 침해 | 침해된 AUSF가 정상 지위를 유지 | 인증 결과 조작, 앵커 키와 K_AUSF 노출. 해당 AUSF가 처리하는 가입자에 한정된다 |
| D. 홈망 정보 보호 서비스 오남용 | 보호 서비스를 호출할 수 있는 지위(침해된 UDM 등) | 서비스 인가가 넓거나 호출자가 침해됨 | 허가되지 않은 로밍 선택 정보·단말 파라미터 보호 값의 생성 시도. 단말이 받아들이는지는 카운터와 단말 쪽 확인에 따른다 |
| E. 인증 결과 처리 결함 악용 | 서빙망 쪽 위치 | AUSF 구현의 결과 처리 결함 | 응답 확인 없이 성공 확정·키 획득 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as 서빙망 SEAF
    participant A as AUSF
    participant U as UDM
    S->>A: 인증 요청 (식별자, 서빙망 이름)
    Note over A: 요청 서빙망이 그 이름을<br/>쓸 자격이 있는지 확인
    A->>U: 인증 정보 요청
    U-->>A: 인증 정보
    A-->>S: 인증 챌린지
    S->>A: 단말 응답
    Note over A: 응답 확인 후 결과 확정
    A-->>S: 성공 결과와 앵커 키
    A->>U: 인증 결과 통지
```

텍스트 설명: 서빙망의 SEAF가 식별자와 서빙망 이름을 담아 인증을 요청하면, AUSF는 요청한 서빙망이 그 이름을 쓸 자격이 있는지 확인한 뒤 UDM에서 인증 정보를 받아 챌린지를 돌려준다. 단말 응답이 오면 SEAF가 먼저 응답의 해시를 AUSF가 준 값과 비교하는 1차 확인을 하고, AUSF가 응답을 홈망이 보관한 기대 응답과 비교해 결과를 확정한 뒤에야 성공 결과와 앵커 키를 서빙망에 넘기고, 인증 결과를 UDM에 알린다. 서빙망 이름 확인이 약하거나 AUSF가 침해되면 이 흐름의 통제가 흔들리고, 요청이 몰리면 AUSF와 UDM이 함께 과부하된다. 이 그림은 5G-AKA를 기준으로 단순화한 설명용 모델이며, 메시지 이름과 세부 흐름은 인증 방식에 따라 다르다.

- 시나리오 A는 **많은 요청을 만들 수 있는 위치**를, B·D·E는 **인가를 받은 호출자 지위와 구현 결함**을, C는 **AUSF 자체의 침해**를 전제로 한다.
- 이 문서는 요청 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 정상 가입자의 인증 실패, 등록 실패 | 요청량이 AUSF·UDM 처리 용량과 제한 효과를 넘는 경우 |
| 기밀성(Confidentiality) | 앵커 키·K_AUSF 노출 시 그 가입자의 서빙망 키와 홈망 보호 값의 신뢰 상실 | AUSF 침해나 키 노출. 새 인증으로 새 키를 만들면 영향이 줄어든다 |
| 무결성(Integrity) | 인증 결과의 조작, 단말이 받아들이는 홈망 정보의 위조 | AUSF 침해, 결과 처리 결함, 보호 서비스 오남용 |
| 영향 범위 | 해당 AUSF가 처리하는 가입자 | AUSF 인스턴스 구성과 침해 범위에 따라 다르다 |

- 영향의 크기는 **공격이 과부하인지, 키 노출인지, 결과·정보의 위조인지**에 따라 다르다. 장기 인증 키(Long-term Key)는 AUSF가 아니라 UDM 쪽(ARPF:Authentication credential Repository and Processing Function)의 보안 환경에서 처리되므로, AUSF 침해만으로 장기 키가 자동으로 드러나지는 않는다. 다만 K_AUSF가 드러나면 그 가입자의 홈망 보호 값과 AKMA 관련 보안에 영향이 있고, 이 영향은 새 인증으로 K_AUSF가 바뀔 때까지 이어질 수 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 서빙망 이름과 요청 서빙망의 대조 | 표준의 규범 요구(Normative Requirement) | 시나리오 B를 막는다. 구현이 대조를 제대로 하는지 시험해야 한다 |
| 응답 확인 뒤 결과 확정·키 전달 | 표준의 규범 요구 | 시나리오 E를 막는다. 구현 시험이 필요하다 → [02-01](../02-auth-nas/02-01-5G-AKA_Attack_Surface.md) |
| 서비스 기반 인터페이스의 상호 인증·전송 보호와 서비스 인가(보호 서비스는 허가된 호출자로 제한) | 표준이 정의한 수단, 적용은 사업자 설정 | 알 수 없는 호출자와 넓은 인가를 막아 시나리오 D를 줄인다. 침해된 정상 호출자는 막지 못한다 |
| 로밍 경계 정책과 파트너별 요청 제한 | 표준이 정의한 수단(SEPP)과 사업자 운영 | 로밍 경로의 폭주·오남용을 줄인다 |
| 요청 제한과 과부하 제어, 인스턴스 중복 | 표준이 정의한 수단과 사업자 설계 | 시나리오 A의 영향을 줄인다 → [05-01](05-01-AMF_DoS.md) |
| AUSF 실행 환경과 키 처리의 보호(메모리·로그에 키 남기지 않기, 관리 접근 통제(Access Control)) | 구현·사업자 운영 | 시나리오 C를 줄인다 → [08. NFV & Cloud](../08-nfv-cloud/README.md) |

### 6.2 탐지

- 서빙망·로밍 파트너별 인증 요청량, 실패율, 서빙망 이름 불일치 기록을 감시한다.
- 홈망 정보 보호 서비스의 호출자와 호출량을 기록하고, 예상하지 않은 호출자나 내용을 찾는다.
- 인증 결과 통지와 실제 등록 결과가 맞지 않는 사례를 대조한다.

### 6.3 점검

- 서빙망 이름 대조, 응답 확인 뒤 결과 확정, 보호 서비스의 인가 범위, 로밍 경계 정책, 요청 제한과 중복 구성, AUSF 실행 환경과 키 처리를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준의 규범 요구(이름 대조, 결과 확정 순서)**와 **사업자 설정·운영(인가, 제한, 실행 환경)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 인증 절차, 서빙망 이름 확인, 앵커 키, 홈망 정보 보호 |
| 3GPP | *3GPP TS 29.509* | AUSF 서비스(인증, 홈망 정보 보호) |
| 3GPP | *3GPP TS 29.503* | UDM의 인증 정보·결과 통지 서비스 |
| 미국 | NIST CSWP 36 | 5G 보안 기능 개요 |
| 유럽 | ENISA 5G 규격 보안(Security in 5G Specifications) | 3GPP 인증 통제의 해설 |
| 논문 | P1, P4 | 5G SA 공격 조사, 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Authentication](../../fundamentals/authentication.md) — 인증 흐름과 홈망 통제
- [5G Key Hierarchy](../../fundamentals/key-hierarchy.md) — 앵커 키
- [02-01 5G-AKA Attack Surface](../02-auth-nas/02-01-5G-AKA_Attack_Surface.md) — 인증 절차의 공격 표면
- [02-05 Authentication Context Exposure](../02-auth-nas/02-05-Authentication_Context_Exposure.md) — 인증 뒤 키 노출
- [05-04 UDM Data Exposure](05-04-UDM_Data_Exposure.md) — 가입자 데이터 노출
- [Security Risks 05. Core](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 29.509*, *TS 29.503*.
- NIST CSWP 36, ENISA 5G 규격 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
