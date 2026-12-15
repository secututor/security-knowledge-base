# 04-01. gNB Impersonation (기지국 가장)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국

## 1. 개요 (What)

gNB Impersonation(기지국 가장)은 공격자가 정상 기지국(gNB:next generation NodeB)인 것처럼 **망 쪽 인터페이스**에 접속하는 위협이다. 코어망(AMF:Access and Mobility Management Function, UPF:User Plane Function)이나 이웃 기지국(Neighbour gNB)과 시그널링을 주고받는 지위를 얻으면, 단말이 아니라 망을 향해 메시지를 보낼 수 있다. 이것은 전파로 단말을 유인하는 [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md)과 다르다. 가짜 기지국은 **단말 쪽**을 속이고, 기지국 가장은 **망 쪽**을 속인다.

- 이 문서는 04-01 gNB Impersonation과 함께 01-06 Rogue gNB 중 **망에 연결된 악성·침해 기지국** 경우를 다룬다. 전파로 단말을 유인하는 경우는 01-05에 있다.
- 기지국의 인터페이스(N2·N3·Xn·F1·E1)에 대해 *3GPP TS 33.501*은 기밀성(Confidentiality)·무결성(Integrity)·재생 방지(Replay Protection) 보호 요구와 함께 IPsec 구현, 인증서 기반 인증(Certificate-based Authentication), 인터페이스별 DTLS(Datagram Transport Layer Security) 지원 같은 요구를 정의한다. 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책(Security Policy)에 따라 정해지며, 물리적으로 보호된 환경(Physically Secured Environment) 같은 다른 보호 수단도 고려된다. 그래서 인터페이스가 어떤 보호로 감싸이는지에 따라 가장의 난이도가 크게 달라진다.
- 인터페이스별 보호 구조는 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호(NDS:Network Domain Security)](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에 있고, 이 문서는 그 보호가 **어디서 약해지는가**를 다룬다.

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
| 기지국–AMF 인터페이스(N2) | 제어 신호(NGAP:NG Application Protocol) | 기지국이 코어에 자신을 등록하고 단말 관련 시그널링을 보낸다 |
| 기지국–UPF 인터페이스(N3) | 사용자 데이터(GTP-U:GPRS Tunnelling Protocol User Plane) | 사용자 평면 터널(User Plane Tunnel) |
| 기지국 사이 인터페이스(Xn) | 이동 중 단말 문맥(UE Context) 전달 | 이웃 기지국과의 시그널링 |
| 기지국 내부 분리 구조(F1·E1) | 중앙·분산 부분(Central Unit and Distributed Unit) 사이 연결 | 분리형 기지국(Split gNB)의 내부 인터페이스 |
| 기지국의 자격 증명(Credential)과 설정 | 인증서·키, 운영 관리(OAM:Operations, Administration and Maintenance) 접근 | 가장의 수단이 되는 자산 |
| 기지국 사이트(Cell Site)와 전송망(Transport Network) | 사이트 장비, 전송 회선 | 물리적으로 접근 가능한 위치 |

- 핵심 표면은 **기지국이 망에 연결되는 지점**이다. 공격자가 그 인터페이스에 접속할 수 있고, 망이 접속한 상대를 정상 기지국으로 받아들이는 조건이 맞을 때 가장이 성립한다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 폐쇄망 가정 | 기지국–코어 구간을 폐쇄망으로 믿고 암호 보호·상호 인증(Mutual Authentication) 없이 운영한다. 규격은 IPsec 구현과 인증서 기반 인증 등의 요구를 정의하고, 실제 보호 방식과 적용 구성은 그 요구와 사업자 보안 정책에 따라 정해진다. 다만 폐쇄망이라는 이유만으로 보호를 생략할 수 있는 것은 아니며 대체 근거(물리적 보호 환경)가 실제로 유효해야 한다 | 사업자 설정(Operator Configuration)과 표준이 허용한 선택. 그 자체를 표준 위반으로 단정할 수는 없다 | 공격자가 해당 인터페이스에 도달할 수 있는 전송망 위치를 확보 |
| 물리 보호 환경의 범위 | 물리적 보안을 근거로 보호를 생략할 때 그 환경은 해당 노드뿐 아니라 주변 노드와 링크까지 포함해야 한다. 소형 기지국(Small Cell)이나 외부 사이트는 이 가정이 약하다 | 배치 환경 | 사이트나 회선에 대한 물리적 접근 |
| 자격 증명의 노출 | 기지국 인증서·키가 장비·백업·설정에서 유출되거나 관리가 부실하다 | 구현·운영 | 해당 자격 증명에 대한 접근 |
| 인증서 검증 설정 | 상호 인증을 쓰더라도 상대 인증서의 검증·폐기 확인(Revocation Check)이 약하게 설정된다 | 구현·운영 | 유효해 보이는 인증서를 제시할 수 있음 |
| 기지국 장비의 침해 | 기지국 소프트웨어·운영 관리 접근이 침해되면 정상 기지국의 지위를 그대로 쓴다. 3GPP는 gNB의 운영 관리 시스템에 의한 설정·구성의 인증·인가(Authorization), 관리 통신 보호, 승인된 소프트웨어 사용, 소프트웨어 업데이트의 설치 전 검증, 키 보호, 보안 환경(Secure Environment) 같은 요구를 규정한다. 인증서 등록(Certificate Enrolment) 기능은 지원 대상이고 실제 사용 여부는 사업자 결정이다. 이런 요구가 있어도 장비나 관리 계정, 구현 취약점(Vulnerability)이 침해되면 막지 못한다 | 구현·운영 | 장비나 운영 관리 접근에 대한 침해 |
| 등록·허용 기준 | 망이 접속한 기지국의 신원(Identity)과 허용 여부를 느슨하게 확인한다. 연결 설정(Connection Setup) 시의 PLMN·추적 영역(TA:Tracking Area)·노드 식별정보(Node Identity) 검토와 인증서 기반 상호 인증은 서로 다른 확인이다 | 구현·설정 | 허용 목록(Allowlist)·연결 정책의 미비 |

인터페이스별 표준 요구와 실제 적용은 다음과 같이 구분한다. 표는 이 지식베이스의 요약이며 정확한 요구 수준은 *3GPP TS 33.501* 원문에서 확인한다.

| 인터페이스 | 규격의 구현·지원 요구 | 실제 적용 |
|------------|----------------|---------------------|
| N2 | IPsec 구현·지원, DTLS 지원 | 규격 요구와 사업자 보안 정책에 따른 적용. 물리적 보안 환경 등 대체 보호도 고려 |
| N3 | IPsec 구현·지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |
| Xn-C | IPsec·DTLS 지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |
| Xn-U | IPsec 지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |
| F1-C | IPsec 구현·지원, DTLS 지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |
| F1-U | IPsec 구현·지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |
| E1 | IPsec·DTLS 지원 | 규격 요구와 사업자 보안 정책에 따른 적용 |

- 물리적 보안 환경을 근거로 보호를 생략하려면 그 환경이 해당 노드뿐 아니라 연결된 다른 노드와 링크까지 포함해야 한다. 더 자세한 구분은 [SBA & Network Domain Security 3.6 코어 구간과 망 도메인 보호](../../fundamentals/sba-network-domain-security.md#36-코어-구간과-망-도메인-보호)에 있다.

**4G와의 차이.** 기지국–코어 구간 보호는 세대와 관계없이 사업자 구성에 달려 있다. 기지국은 구현에 따라 단일 노드나 CU·DU 분리 구조로 구성될 수 있고, 분리 구조에서는 F1 인터페이스가, CU 제어·사용자 부분(CU-CP/CU-UP:Control Plane and User Plane Parts)을 나누면 E1 인터페이스가 추가된다. 이 분리 구조는 내부 통신 경계와 보호해야 할 접속 지점을 늘리므로 인터페이스별 요구를 따로 검토해야 한다. 분리 구조를 쓰는지는 표준이 모든 사업자에게 요구하는 것이 아니라 구현 선택이다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 전송망에서의 가장 접속 | 기지국 사이트의 회선이나 공유 전송망(Shared Transport Network)에 접근 | 인터페이스에 암호 보호·상호 인증이 없거나 약함. 이어서 SCTP 연결과 NG Setup 절차가 수락되어야 하며 AMF의 PLMN·추적 영역·노드 식별 검토와 연결 정책을 통과해야 한다 | NG 연결 수립을 시도할 수 있고, 수락되면 허용된 NGAP 절차를 수행할 수 있다. 사용자 평면(N3)은 UPF 터널과 세션 문맥(Session Context)이 따로 필요해 NG Setup 성공만으로 접근이 보장되지 않는다 |
| B. 자격 증명 재사용(Credential Reuse) | 유출된 기지국 인증서와 대응 개인키(Private Key) 보유 | 인증서가 유효기간 안에 있고, 상대방이 발급 CA를 신뢰하며, 인증서의 노드 식별정보가 접속 정책과 일치하고, 폐기 확인을 하는 환경이라면 폐기되지 않았음 | 정상 기지국으로 상호 인증을 통과 |
| C. 침해된 기지국(Compromised gNB) 이용 | 기지국 장비·운영 관리에 대한 침해 | 침해된 장비의 유효한 인증서와 보안 연결(Security Association)·NG 연결이 정상 유지됨 | 해당 기지국의 권한 범위에서 NGAP·RAN 제어 시그널링을 악용(01-06 Rogue gNB). UE의 NAS 보안 컨텍스트(NAS Security Context)와 코어의 상태·정책 검증을 모두 우회한다는 뜻은 아니다 |
| D. 이웃 기지국 가장 | 이웃 기지국 간 연결에 접근 | Xn 보호가 약하거나 자격 증명 확보. 이어서 상대 기지국의 인증·인가와 Xn 연결 정책을 통과해야 한다 | 기지국 사이 시그널링에 참여 → [04-04 XnAP Attack](04-03-NGAP_Manipulation.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 공격자 장비
    participant A as AMF
    participant G as 정상 기지국
    Note over X: 전송망 위치 확보 또는 자격 증명 확보
    G->>A: 정상 NG 연결 (보호 방식은 구성에 따름)
    alt 암호 보호·상호 인증 적용
        X->>A: 접속 시도
        A-->>X: 인증서 검증 실패로 거부
    else 보호 없음 또는 자격 증명 확보
        X->>A: 기지국으로 접속 시도
        Note over A: SCTP 연결과 NG Setup 수락 조건 검토
        A-->>X: 수락되면 NG-C 연결 수립
        X->>A: 허용된 NGAP 절차
    end
```

텍스트 설명: 정상 기지국은 구성에 따른 보호 방식으로 AMF와 연결되어 있다. 공격자가 같은 전송 구간에 접근해 접속을 시도할 때, 암호 보호와 상호 인증이 적용되어 있으면 인증서 검증 실패로 거부된다. 보호가 없거나 공격자가 유효한 자격 증명을 가졌으면, AMF가 연결 설정과 NG Setup 절차(PLMN·추적 영역·노드 식별 검토와 연결 정책 포함)를 수락하는 조건이 맞을 때 허용된 NGAP 절차를 수행할 수 있다. 사용자 평면(N3)은 별도의 터널과 세션 문맥이 필요하다. 이 그림은 설명용 모델이며 실제 절차와 거부 방식은 구성에 따라 다르다.

- 모든 시나리오는 공격자가 **전송망이나 장비에 접근**하는 것을 전제로 한다. 무선 범위의 공격자(01-05)와 위치가 다르다.
- 가장에 성공했을 때 할 수 있는 일은 접속한 인터페이스의 프로토콜과 AMF·UPF의 검증·구성에 달려 있다. 이 문서는 메시지 구성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 기밀성(Confidentiality) | 인터페이스를 지나는 시그널링·사용자 데이터에 접근하거나 코어 정보를 얻을 수 있다 | 보호가 없거나 종단 장비를 장악한 경우에 한한다. 보호된 연결을 중간에서 관찰만 하는 것과 종단 장비를 장악하는 것은 다르다. 정상 기지국이 침해되면 그 장비가 처리하는 무선·사용자 평문에 접근할 위험이 있다 |
| 무결성(Integrity) | 가장에 성공한 기지국은 자신에게 허용된 NGAP 절차를 통해 단말 문맥, 이동성(Mobility), PDU 세션 자원(PDU Session Resource) 관련 제어 절차에 영향을 줄 수 있다 | NAS 메시지는 단말–AMF의 NAS 보호와 AMF의 상태·절차 검증을 받고, RRC는 단말–기지국의 접속 계층 보호를, N3 사용자 데이터는 N3 전송 보호와 터널 문맥의 영향을 받는다. 기지국 가장만으로 모든 가입자 인증이나 NAS 보안 컨텍스트를 임의로 바꿀 수는 없다 |
| 가용성(Availability) | 시그널링 폭주나 비정상 메시지로 AMF·UPF의 처리를 방해할 수 있다 → [04-02 NGAP Flooding](04-02-NGAP_Flooding.md) | 연결이 수립된 경우 |
| 프라이버시(Privacy) | 코어에서 단말 관련 정보를 얻거나 연결·이동 정보를 관찰할 수 있다 | 접근하는 정보의 범위에 따라 다르다 |

- 영향의 크기는 **어느 인터페이스에, 어떤 지위로** 접속했는지에 달려 있다. 기지국 하나의 지위를 얻는 것이 코어 전체의 장악은 아니지만, 코어를 향한 신뢰된 시그널링 경로를 얻는다는 점이 이 위협의 핵심이다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 인터페이스별 보호 요구에 따른 암호 보호·상호 인증 적용(IPsec ESP·IKEv2, 해당 인터페이스에서 지원되는 DTLS) | 표준이 정의한 요구(IPsec 구현, 인증서 기반 인증, DTLS 지원)와 사업자 보안 정책에 따른 적용 | 장비의 구현 지원 여부와 실제 보호 적용 여부를 구분하고, 물리적 보안 환경을 대체 수단으로 쓰면 연결 노드·회선·주변 링크까지 포함하는지 검증한다. 인증서 기반 인증은 신뢰 체인(Chain of Trust), 노드 식별정보, 개인키 보호, 폐기 정책을 점검한다. 인증서 관리가 약하거나 종단 장비가 침해되면 효과가 없다 |
| 인증서 수명주기 관리(발급·갱신·폐기 확인), 키 보호 | 사업자 운영 | 시나리오 B를 줄인다. 폐기 확인이 실제로 동작해야 한다 |
| 물리적 신뢰 환경의 범위 점검(사이트·회선·주변 노드 포함) | 사업자 운영 | 보호를 생략하는 근거가 유효한지 확인한다. 소형 기지국·외부 사이트는 특히 약하다 |
| 기지국 장비·운영 관리 접근 통제(Access Control)와 소프트웨어 검증 | 표준 요구(일부)와 사업자 운영 | 시나리오 C를 줄인다 |
| 허용 기지국 목록·전송망 분리·접속 정책 | 사업자 운영 | 알 수 없는 상대의 접속을 거부한다 → [Network Segmentation](../../../security-fundamentals/security-architecture/network-segmentation.md) |

### 6.2 탐지

- 새로 등록된 기지국, 예상하지 못한 연결, 인증서 검증 실패 기록을 모니터링한다.
- 기지국별 시그널링의 양·종류가 평소와 다른지 본다.
- 기지국 설정과 인증서의 변경 이력을 감사한다.

### 6.3 점검

- 인터페이스(N2·N3·Xn·F1·E1)별로 실제 어떤 보호가 쓰이는지, 상호 인증과 인증서 폐기(Certificate Revocation) 확인이 설정되어 있는지, 허용 기지국 목록이 있는지, 사이트의 물리 보호가 근거와 맞는지를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **규격의 구현·지원 요구**와 **실제 보호 적용(규격 요구와 사업자 보안 정책에 따름)**을 나눠 적는다. 지원을 요구하는 기능이 꺼져 있는 것 자체를 표준 위반으로 보고하지 않는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 38.401* | NG-RAN 아키텍처와 기지국 분리 구조 |
| 3GPP | *3GPP TS 33.501* | 망 도메인 보호와 기지국 보안 요구 |
| 3GPP | *3GPP TS 33.210*, *3GPP TS 33.310* | IP 계층 망 도메인 보안, 인증서 프로파일 |
| 미국 | CISA·NSA 5G 자료 | 5G 인프라 위협 벡터 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks) | 기지국 가장·Rogue 기지국 위협 정리 |
| 논문 | P1 | 5G SA 공격 표면(Attack Surface) 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Security Architecture](../../fundamentals/5g-security-architecture.md) — 구간별 보호 지도
- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 인터페이스별 IPsec·DTLS 요구
- [01-05 False Base Station](../01-ue-privacy/01-05-False_Base_Station.md) — 전파로 단말을 유인하는 위협
- [04-02 NGAP Flooding](04-02-NGAP_Flooding.md) — 시그널링 폭주
- [04-03 NGAP Manipulation](04-03-NGAP_Manipulation.md) — NGAP·XnAP 메시지 변조(04-04 포함)
- [04-06 F1-C Attack](04-06-F1-C_Attack.md), [04-09 RAN Configuration Tampering](04-09-RAN_Configuration_Tampering.md) — 분리 인터페이스, 설정 변조
- [Security Risks 04. gNB Interfaces](README.md)

## 출처

- 3GPP, *TS 38.401*, *TS 33.501*, *TS 33.210*, *TS 33.310*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
