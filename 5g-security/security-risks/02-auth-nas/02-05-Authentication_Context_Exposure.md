# 02-05. Authentication Context Exposure (인증·보안 컨텍스트 노출과 불일치)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

Authentication Context Exposure(인증 컨텍스트 노출)는 인증이 끝난 뒤 망 기능(NF:Network Function)과 단말이 보관하는 **보안 컨텍스트(앵커 키, NAS 키, 키 집합 식별자(ngKSI:Key Set Identifier), COUNT 등)가 허가되지 않은 쪽에 드러나거나, 단말과 망의 컨텍스트가 서로 어긋나는** 위협이다. 인증 절차 자체가 안전해도 그 결과물을 어디에 얼마나 오래 두는지, AMF가 바뀔 때 어떻게 넘기는지, 어긋났을 때 어떻게 복구하는지가 약하면 보호가 그 지점에서 무너진다.

- 이 문서는 02-05 Authentication Context Exposure와 02-06 Security Context Desynchronization(보안 컨텍스트 불일치)을 함께 다룬다. 앞의 것은 **컨텍스트가 새는 문제**, 뒤의 것은 **컨텍스트가 어긋나는 문제**이며 둘 다 인증 뒤의 상태 관리에서 생긴다.
- 인증 순서 값(SQN:Authentication Sequence Number)의 동기화 실패(재동기화 절차(Resynchronisation Procedure))는 [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md)의 시나리오 E에서, 보안 협상을 약하게 만드는 공격은 [02-07 NAS Security Downgrade](02-07-NAS_Security_Downgrade.md)에서 다룬다.
- 키 계층과 컨텍스트의 구조는 [5G Key Hierarchy](../../fundamentals/key-hierarchy.md)에 있다. 이 문서는 그 결과물이 **어디서 새고 어긋나는가**를 다룬다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 노출·불일치가 생기는가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 성립하는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 대상 | 영향받는 것 | 설명 |
|------|-------------|------|
| 홈망(Home Network)의 인증 결과 | AUSF가 보관할 수 있는 중간 키(Intermediate Key) | AUSF(Authentication Server Function)가 홈망 정책에 따라 중간 키를 저장할 수 있다 |
| 서빙망(Serving Network)의 앵커 키 | SEAF(Security Anchor Function)가 받은 앵커 키 | 서빙망 키 계층의 출발점 |
| AMF(Access and Mobility Management Function)의 NAS 보안 컨텍스트 | NAS 키, 선택 알고리즘(Selected Algorithm), COUNT, 키 집합 식별자 | 이후 NAS 보호의 기준 |
| AMF 사이 컨텍스트 이전(Context Transfer) | AMF가 바뀔 때 넘기는 컨텍스트 | 새 AMF가 이전 AMF에서 컨텍스트를 받는다 |
| 단말 쪽 컨텍스트 | 단말이 저장한 NAS 보안 컨텍스트 | 다음 접속에서 다시 쓰인다 |
| 운영 데이터 | 로그, 덤프, 진단 출력 | 키 값이 섞일 수 있는 곳 |

- 핵심 표면은 **컨텍스트가 저장·이전되는 모든 지점**이다. 무선 구간에서는 키가 오가지 않지만 망 안에서는 기능 사이에 키가 이전된다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 저장된 키의 노출 | 망 기능의 메모리·저장소·로그·덤프에 키가 남거나 보호 없이 보관된다 | 구현·운영 | 해당 저장소·로그에 대한 접근 |
| 망 기능 사이 이전 | AMF가 바뀌면 새 AMF가 이전 AMF에서 컨텍스트를 받는다. 이전 구간의 보호와 상대 확인이 약하면 노출된다 | 구현·운영(서비스 기반 인터페이스(SBI:Service-Based Interface) 보호에 의존) | 이전 구간에 대한 접근 또는 상대 가장(Peer Impersonation) → [06. SBA](../06-sba-security/README.md) |
| AMF 변경 시 새 키 파생(Key Derivation) | AMF가 바뀌면 새 AMF는 이전 AMF에서 단말 보안 컨텍스트를 받을 수 있다(AMF 서비스의 컨텍스트 이전). 이전 AMF는 사업자 로컬 정책(Local policy)에 따라 수평 K_AMF 파생(Horizontal K_AMF Derivation)을 할지 정하고, 하면 기존 K_AMF와 상향 NAS COUNT로 새 K_AMF(K_AMF')를 파생해 파생 사실을 알리는 표시와 함께 넘긴다. 새 AMF는 받은 키를 쓸지 자체 로컬 정책으로 정하며, 쓰지 않으면 재인증(Reauthentication)할 수 있다. 단말도 기존 K_AMF와 같은 NAS COUNT로 새 키를 파생한다. 이 수평 파생은 기지국 사이 이동(Inter-gNB Handover)의 수평 K_gNB 파생(Horizontal K_gNB Derivation)과 대상 키·계층이 다른 별개의 절차다. 정책상 기존 컨텍스트를 그대로 넘기면 이전 AMF가 침해되었을 때 새 AMF의 보호도 영향을 받는다. 컨텍스트 이전(서비스 절차)과 키 파생(키 관리(Key Management) 절차)은 서로 다른 절차다 | 표준이 정한 정책 기반 선택, 사업자 정책 | 이전 AMF의 침해 |
| 로밍 서빙망의 보관 | 로밍 중에는 방문망(Visited Network)의 SEAF(AMF와 같은 위치에 구현)가 홈망 AUSF에서 앵커 키(K_SEAF)를 받아 K_AMF를 파생하고 이후 K_SEAF를 삭제한다. AMF는 K_AMF로 NAS·접속 계층 하위 키를 만들고 필요한 키를 NG-RAN에 넘긴다. 방문망이 앵커 키까지 계속 보관하는 것은 아니며, 노출 대상은 방문망이 보유하는 K_AMF와 하위 키다 | 구조적 특성 | 방문망 기능의 침해·운영 결함 |
| COUNT·키 식별자 불일치 | 단말과 AMF의 NAS COUNT가 어긋나면 서로 다른 카운터로, 키 집합 식별자(ngKSI)가 어긋나면 서로 다른 키로 계산해 무결성(Integrity) 검증 실패가 생길 수 있다. 실패가 곧바로 재인증으로 이어지는 것은 아니며, 망은 절차와 컨텍스트 상태에 따라 메시지 폐기, 보안 컨텍스트 전환, 보안 모드 재수행, 재인증 중 하나로 처리한다. COUNT가 한계에 가까워질 때 새 인증으로 새 컨텍스트를 만드는 절차는 불일치 복구와 별개다 | 구현 결함과 정상 운영 상황 | 메시지 유실·재전송, 접속 유형별 상태 관리, 컨텍스트 전환, 장애 복구 |
| 불일치의 유도 | 공격자가 메시지를 차단하거나 재전송해 단말과 망이 서로 다른 컨텍스트를 갖게 만들려 한다 | 공격 시도(정상 구현은 복구 절차로 수렴) | 단말과 망 사이 중계·삽입 위치 |
| 복구 처리 결함 | 불일치 시 재인증·새 보안 모드로 복구하지 않고 오래된 컨텍스트를 계속 쓰거나, 반대로 복구가 반복되어 서비스가 지연된다 | 구현 결함 | 불일치가 생긴 상황 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 컨텍스트 이전과 정책 기반 수평 K_AMF 파생은 표준이 정한 구조이고, 위반은 키의 보호 없는 보관·전송, 복구 절차를 지키지 않는 처리다.
- 불일치는 정상 장애로도 생긴다. 불일치가 곧 공격의 증거는 아니다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 저장된 키 탈취 | 망 기능의 저장소·로그·덤프에 접근(내부자 또는 침해 후) | 키가 보호 없이 남아 있음 | 해당 컨텍스트의 NAS 보호 해제. 영향 범위는 얻은 키와 그 유효 기간에 한정 |
| B. 이전 구간 가로채기 | AMF 사이 이전 구간에 접근하거나 AMF를 가장 | 이전 구간의 보호·상대 확인이 약함 | 이전되는 컨텍스트. 서비스 기반 인터페이스 보호가 적용되면 성립하기 어렵다 |
| C. 침해된 AMF 이후의 영향 | 이전 AMF를 침해 | AMF가 바뀔 때 이전 AMF가 정책상 수평 K_AMF 파생을 하지 않고 기존 컨텍스트를 넘기며, 새 AMF도 재인증하지 않음 | 새 AMF의 보호에 대한 영향. 새 키 파생이나 재인증을 하면 이 영향이 줄어든다 |
| D. 불일치 유도 | 단말과 망 사이 중계·삽입 위치 | 메시지 차단·재전송으로 어긋남을 만들고, 복구 처리에 결함이 있음 | 재인증 반복, 서비스 지연. 정상 구현에서는 재인증·보안 모드로 수렴한다 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    H["홈망 AUSF<br>중간 키 보관 가능"]
    S["서빙망 SEAF·AMF<br>앵커 키·NAS 컨텍스트"]
    T["새 AMF<br>이전받은 컨텍스트"]
    U["단말<br>저장된 컨텍스트"]
    L["로그·덤프<br>(노출 지점)"]
    H -->|"인증 성공 시 앵커 키"| S
    S -->|"AMF 변경 시 이전"| T
    S -.->|"부적절한 보관"| L
    S <-->|"COUNT·키 식별자 일치 필요"| U
```

텍스트 설명: 인증이 성공하면 홈망 AUSF가 서빙망에 앵커 키를 넘기고, 서빙망의 AMF는 NAS 보안 컨텍스트를 만든다. AMF가 바뀌면 컨텍스트가 새 AMF로 이전되며, 단말과 AMF는 COUNT와 키 식별자가 서로 맞아야 보호를 이어 갈 수 있다. 컨텍스트가 로그·덤프에 남거나 이전 구간이 약하면 노출되고, 단말과 망의 값이 어긋나면 불일치가 생긴다. 이 그림은 설명용 모델이며 실제 이전·저장 방식은 구현과 규격 절차에 따른다.

- 시나리오 A~C는 **망 안쪽 접근**을 전제로 하고, D는 **무선 경로의 중계·삽입 위치**를 전제로 한다.
- 이 문서는 키 추출이나 메시지 조작 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 해당 컨텍스트로 보호된 NAS 메시지가 드러날 수 있다 | 키를 얻은 경우에 한하며 키의 유효 기간·범위에 한정된다 |
| 무결성(Integrity) | 해당 컨텍스트로 메시지를 위조할 수 있다 | 무결성 키를 얻은 경우 |
| 가용성(Availability) | 불일치로 재인증이 반복되거나 서비스가 지연된다 | 불일치가 생기고 복구가 반복되는 경우 |
| 키 계층 전체 | 상위 키(K_SEAF, K_AUSF, 가입자 비밀키(Subscriber Long-term Key) K)는 이 위협으로 드러나지 않는다 | 키 계층은 상위에서 하위로 일방향 파생(One-way Derivation)되도록 설계되어, 하위 키(K_AMF, K_gNB, NAS 키)가 노출되어도 표준 키 파생 함수(KDF:Key Derivation Function)로부터 상위 키를 실질적으로 역산할 수 없다 |

- 영향의 크기는 **어느 수준의 키가, 얼마 동안, 어디에서** 드러났는지에 달려 있다. 키 분리(Key Separation)와 재인증은 노출의 영향 시간을 줄인다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 키 값의 로그·덤프 제외와 보호된 저장 | 구현·운영 | 시나리오 A를 줄인다. 진단 기능·백업에도 적용해야 한다 |
| 망 기능 사이 이전 구간의 보호와 상호 인증(Mutual Authentication) | 표준이 정의한 수단 | 시나리오 B를 줄인다 → [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) |
| AMF 변경 시 정책 기반 수평 K_AMF 파생과 필요 시 재인증 | 표준이 정한 정책 기반 선택, 사업자 정책 | 시나리오 C의 영향을 줄인다 |
| 재인증·새 키 파생(Key Derivation)의 주기적 적용 | 사업자 정책 | 노출된 키의 유효 기간을 줄인다. 시그널링 부담이 따른다 |
| 불일치 시 규격의 복구 절차 준수 | 표준 요구와 구현 | 시나리오 D가 서비스 지연 이상으로 번지지 않게 한다 |

### 6.2 탐지

- 무결성 검증 실패, 키 집합 식별자 불일치, 재인증 반복을 가입자·기능 단위로 본다.
- 키가 포함될 수 있는 로그·덤프의 생성과 접근 이력을 감사한다.

### 6.3 점검

- 키가 로그·덤프·백업에 남는지, AMF 사이 이전 구간이 보호되는지, AMF 변경 시 이전 AMF의 수평 K_AMF 파생 정책과 새 AMF의 키 사용·재인증 정책이 어떻게 설정되어 있는지, 불일치 시 복구 동작이 규격대로인지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준의 정책 기반 선택(수평 K_AMF 파생 여부)**과 **구현 결함(보호 없는 보관, 복구 오류)**을 나눠 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 키 계층, 컨텍스트 이전과 키 분리, 복구 절차 |
| 3GPP | *3GPP TS 24.501* | NAS 보안 컨텍스트와 키 집합 식별자 |
| 3GPP | *3GPP TS 29.518* | AMF 사이 컨텍스트 이전 서비스 |
| 미국 | NIST CSWP 36E | 5G 보안 설계 원칙 |
| 유럽 | ENISA 통제 매트릭스(5G Security Controls Matrix) | 키 관리(Key Management) 통제 |
| 논문 | P1, P4 | 5G SA 공격 조사, 코어 제어 평면(Control Plane) |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Key Hierarchy](../../fundamentals/key-hierarchy.md) — 키 계층과 컨텍스트
- [02-01 5G-AKA Attack Surface](02-01-5G-AKA_Attack_Surface.md) — 순서 값 동기화 실패
- [02-07 NAS Security Downgrade](02-07-NAS_Security_Downgrade.md) — 보안 협상 약화
- [06. SBA](../06-sba-security/README.md) — 망 기능 사이 호출 보호
- [Security Risks 02. Authentication & NAS](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*, *TS 29.518*.
- NIST CSWP 36E, ENISA 5G 통제 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
