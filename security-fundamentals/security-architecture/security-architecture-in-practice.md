# Security Architecture in Practice (보안 아키텍처 실무 적용)

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

이 문서는 [Security Architecture Fundamentals](security-architecture-fundamentals.md)부터 [Resilience & Recovery](resilience-recovery.md)까지의 원칙과 패턴을 **실제 시스템에 어떻게 조합하는가**, 그리고 **완성된 설계를 어떻게 검토하는가**를 다룬다.
새로운 원칙을 더하기보다, 앞 문서들의 내용을 Web·Cloud·5G·AI 시스템 위에 겹쳐 보는 지도 역할을 한다.

건축으로 치면 앞의 문서들이 구조 원리, 방화 구획, 출입 통제, 비상 설비를 각각 설명했다면, 이 문서는 사무동·병원·공장 같은 건물 유형마다 그것들을 어떻게 배치하는지, 그리고 준공 전에 도면을 어떻게 검토하는지를 정리한다.

이 문서는 세 가지를 다룬다.
- 영역별 아키텍처 패턴 ([3.1 Web·API](#31-webapi)부터 [3.4 AI 시스템](#34-ai-시스템)까지)
- 참조 아키텍처(Reference Architecture)를 쓰는 방법 ([3.5 참조 아키텍처 활용](#35-참조-아키텍처-활용))
- 아키텍처 리뷰 방법 ([3.6 아키텍처 리뷰 절차](#36-아키텍처-리뷰-절차), [3.7 리뷰 질문](#37-리뷰-질문))

## 2. 배경 / 원리 (Why & How)

### 2.1 원칙에서 패턴으로

앞 문서들의 핵심을 한 표로 묶으면 다음과 같다. 영역별 패턴은 모두 이 표의 조합이다.

| 질문 | 원칙·패턴 | 문서 |
|------|-----------|------|
| 무엇을 지키고, 무엇을 나누는가 | 보안 요구사항(Security Requirements), 보안 영역(Security Zone)과 신뢰 경계(Trust Boundary), 통제 매핑 | [01](security-architecture-fundamentals.md) |
| 한 겹이 뚫리면 무엇이 남는가 | 서로 다른 종류의 통제 여러 겹, 계층 간 독립성, 단일 실패 지점(SPOF:Single Point of Failure) 제거 | [02](defense-in-depth.md) |
| 무엇을 근거로 접근을 허용하는가 | 위치가 아닌 신원(Identity)·기기·맥락, 자원·세션 단위 판단, PEP(Policy Enforcement Point)·PDP(Policy Decision Point) 배치 | [03](zero-trust.md) |
| 침해가 어디까지 번지는가 | 영역 분리, DMZ(Demilitarized Zone), 마이크로 세그멘테이션, 관리망 분리 | [04](network-segmentation.md) |
| 처음부터 안전하게 만들었는가 | 기본 보안 설정(Secure by Default), 공격 표면(Attack Surface) 축소, 취약점(Vulnerability) 유형 제거 | [05](secure-by-design.md) |
| 신원 체계는 튼튼한가 | SSO(Single Sign-On), 조건부 접근, 지속적 접근 평가(Continuous Access Evaluation), 기기 신뢰(Device Trust), 신원 평면 보호 | [06](identity-centric-architecture.md) |
| 막지 못하면 어떻게 되돌아오는가 | 이중화(Redundancy), 격리 백업, 신뢰 기반 우선 복구, 장애 시 동작 | [07](resilience-recovery.md) |

### 2.2 리뷰는 언제 하는가

아키텍처 리뷰는 설계가 굳기 전에 해야 효과가 크다. 구조를 바꾸는 비용은 시간이 지날수록 커진다.

| 시점 | 리뷰의 초점 |
|------|-------------|
| 개념 설계(Conceptual Design) | 보안 요구사항, 영역 구분, 신원·데이터 흐름의 큰 그림 |
| 상세 설계(Detailed Design) | 경계별 통제, PEP 위치, 키·비밀 관리(Secrets Management), 장애 시 동작, 백업·복구 |
| 출시 전 | 설계와 실제 구성의 일치, 기본값, 공격 표면, 로그 |
| 큰 변경 시 | 새 외부 연결, 새 데이터 유형, 새 배포 환경, 신원 체계 변경 |
| 사고 후 | 사고가 지나간 경로에 어떤 구조적 빈틈이 있었는가 |

- 리뷰는 [Threat Modeling](../threat-modeling/README.md)과 짝을 이룬다. 위협 모델링이 "무엇이 잘못될 수 있는가"를 찾는다면, 아키텍처 리뷰는 "구조가 그것을 견디는가"를 확인한다.

## 3. 상세 (Details)

### 3.1 Web·API

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["사용자"] --> E["공개 접점<br>WAF·게이트웨이"]
    IDP["IdP"] --> E
    E --> S["서비스<br>객체 인가"]
    S --> D[("데이터<br>암호화")]
    S --> L["로그<br>별도 영역"]
    B["백업<br>별도 영역"] --- D
```

텍스트 설명: 사용자 요청은 공개 접점의 웹 애플리케이션 방화벽(WAF:Web Application Firewall)과 게이트웨이를 지나며, 게이트웨이는 IdP가 발급한 토큰을 확인한다.
각 서비스는 자기 자원에 대해 객체 단위 인가(Object-Level Authorization)를 다시 판단하고, 데이터는 저장 시 암호화(Encryption at Rest)된다. 로그는 서비스와 분리된 영역으로 보내고, 백업도 별도 영역에 둔다.

| 결정 | 패턴 | 흔한 빈틈 |
|------|------|-----------|
| 인증 | 외부 IdP와 SSO, 게이트웨이에서 토큰 검증 | 서비스가 게이트웨이의 검증만 믿고 토큰을 다시 보지 않음 |
| 인가 | 게이트웨이는 거친 판단(Coarse-grained Authorization), 서비스는 객체 단위 판단 | 객체 소유 확인 누락(남의 주문 ID로 조회) |
| 영역 | 공개 접점 → 서비스 → 데이터, 관리 API는 별도 경로 | 관리 API가 공개 API와 같은 엔드포인트·접근 경로를 쓰면서 별도의 인증·인가, 네트워크 접근 제한이 없음 |
| 데이터 | 저장 시 암호화, 키는 키 관리(Key Management) 서비스, DB 계정 최소 권한(Least Privilege) | 애플리케이션 계정이 DB 관리자 권한 |
| 기본값 | 디버그 기능 제거, 보안 헤더(Security Headers), 안전한 오류 메시지 | 오류 응답에 내부 정보 노출 |
| 복원력 | 요청 제한(Rate Limiting), 이중화, 격리 백업 | 백업이 운영 계정으로 삭제 가능 |

- 게이트웨이가 검증한 사용자 정보를 헤더로 넘기는 구조라면, 서비스는 그 헤더를 무조건 믿지 않는다. 게이트웨이를 거치지 않는 경로를 막고, 서비스까지의 통신 경로와 전달된 인증 정보의 무결성(Integrity, 위변조 방지)을 확인한다.
- 인가 구조의 세부는 [Access Control in Practice 3.1 Web·API](../access-control/access-control-in-practice.md#31-webapi)에 있다.

### 3.2 Cloud

| 결정 | 패턴 | 흔한 빈틈 |
|------|------|-----------|
| 계정 구조 | 업무·환경(운영·개발)·보안 기능별 계정 분리, 조직 수준 제한 정책 | 하나의 계정에 모든 환경 |
| 신원 | 사람의 콘솔 접근은 중앙 IdP 연합을 기본으로 하고 비상 접근(Break-glass Access) 계정은 별도 통제·감사, 워크로드는 플랫폼 발급 신원 | 장기 접근 키(Long-lived Access Key)가 코드·CI에 저장 |
| 네트워크 | 공개·비공개 서브넷(Public and Private Subnets), 관리형 서비스(Managed Service) 비공개 연결, Egress 통제 | 관리 포트가 0.0.0.0/0에 공개 |
| 데이터 | 저장소 기본 비공개, 암호화 기본, 자원 정책으로 접근 주체 제한 | 공개 저장소, 넓은 자원 정책 |
| 관리 평면(Management Plane) | 관리 API에 조건부 접근, 특권 역할(Privileged Role)의 JIT(Just-In-Time) 사용 | 상시 관리자 역할(Standing Admin Role) |
| 관찰 | 관리 API 로그를 별도 보안 계정에 수집, 설정 변경 탐지 | 로그가 같은 계정에 있어 삭제 가능 |
| 복원력 | 여러 가용 영역(Availability Zone), 별도 계정의 백업과 백업 삭제 권한 분리, 변경 불가 백업, 복구 권한 통제, IaC(Infrastructure as Code)로 재구축 | 백업이 같은 계정·같은 관리자 |

- 클라우드에서는 네트워크 위치만으로 신뢰를 판단하지 않으며, **계정 경계와 사용자·워크로드 신원(Workload Identity)이 핵심적인 통제 경계**로 작동한다. 네트워크 경계도 여전히 한 겹으로 중요하지만, 네트워크 분리(Network Segmentation)만 보고 계정·역할 경계를 놓치기 쉽다.
- 클라우드 영역 세부는 [Cloud Security](../../cloud-security/README.md)에서 다룬다.

### 3.3 5G

| 결정 | 패턴 | 관련 위험 |
|------|------|-----------|
| 무선 구간(Radio Interface) | UE(User Equipment)–gNB(next generation Node B, 5G 기지국) 구간의 AS(Access Stratum) 보안, UE–AMF(Access and Mobility Management Function) 사이의 NAS(Non-Access Stratum) 보안 | [UE & Privacy Security](../../5g-security/security-risks/01-ue-privacy/README.md), [Authentication & NAS Security](../../5g-security/security-risks/02-auth-nas/README.md) |
| RAN–Core 연결 | 전송망(Transport Network)과 RAN(Radio Access Network)–Core 인터페이스(N2 등) 보호, 기지국 신원 확인. 인터페이스마다 보호 방식(IPsec, DTLS:Datagram Transport Layer Security 등)과 적용 조건이 다르다 | [gNB Interfaces & Protocols](../../5g-security/security-risks/04-gnb-interfaces/README.md) |
| 코어 내부 | SBA(Service Based Architecture)에서 NF(Network Function) 간 TLS(Transport Layer Security)로 채널을 보호하고 상호 인증(Mutual Authentication)으로 상대 NF의 신원을 확인하며, OAuth 2.0 액세스 토큰으로 서비스 접근 권한을 판단. NF 등록·탐색(NF Registration/Discovery)을 맡는 NRF(Network Repository Function) 보호 | [SBA & Service Security](../../5g-security/security-risks/06-sba-security/README.md) |
| 사업자 간 연결(Inter-PLMN Interconnection) | 로밍 연결을 사업자 경계의 SEPP(Security Edge Protection Proxy)로 한정하고 메시지를 필터링·보호. SEPP 하나로 끝나지 않고 사업자 간 인터페이스(N32) 보호와 사업자 간 보안 정책(Security Policy)을 함께 둔다 | [Core Network Security](../../5g-security/security-risks/05-core-security/README.md) |
| 영역 | RAN·전송·코어·운영관리(OAM:Operations, Administration and Maintenance)망 분리, 슬라이스 격리(Network Slice Isolation). 슬라이스는 논리적으로 분리된 서비스이며 물리 자원까지 항상 분리되지는 않으므로 격리 수준을 따로 확인한다 | [Network Slicing Security](../../5g-security/security-risks/07-network-slicing/README.md) |
| 클라우드 기반 | 가상화·컨테이너 플랫폼 위의 NF 격리, 플랫폼 관리 평면 보호 | [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md) |
| 복원력 | 코어 NF 지역 이중화, 장애 시 서비스 지속 | — |

- 5G 표준은 AS·NAS·SBA·사업자 간 연결 등에 필요한 보안 기능과 절차를 정의한다. 반면 NF의 물리적·논리적 배치, 망 분리 수준, 관리 경로, 슬라이스 격리의 구체적인 구현 방식은 **사업자의 아키텍처와 운영 정책**이 정한다. 리뷰는 표준 기능의 구현 여부와 배치 구조를 따로 본다.
- 5G 보안 구조의 기준은 *3GPP TS 33.501 V19.7.0 (Release 19)* 이다.

### 3.4 AI 시스템

| 결정 | 패턴 | 흔한 빈틈 |
|------|------|-----------|
| 신뢰 경계 | 사용자 입력, 시스템 지시(System Prompt), 검색 문서(Retrieved Documents), 도구 응답을 서로 다른 신뢰 수준으로 구분 | 외부 문서를 시스템 지시처럼 처리 |
| 신원 | 에이전트 고유 신원, 위임 사용자 권한과 함께 판단, 위임 시 권한 축소 | 에이전트가 사용자보다 넓은 서비스 계정(Service Account) 권한 |
| 도구 실행 | 도구 호출마다 모델 바깥의 PEP에서 사용자 권한으로 인가, 위험한 작업은 사람 승인 | 모델이 요청하면 그대로 실행 |
| 데이터 | 검색 결과를 모델에 넘긴 뒤가 아니라 **검색 단계(Retrieval Stage)에서** 사용자 권한으로 문서 필터, 학습·검색 데이터의 출처 관리(Provenance Tracking) | 권한 없는 문서가 답변에 섞임 |
| 출력 | 모델 출력을 신뢰하지 않는 입력으로 다루고, 렌더링·실행 전에 검증 | 출력에 포함된 링크·스크립트로 정보 유출 |
| 실행 환경 | 코드 실행·브라우징 도구를 격리 환경에서, 외부 출구 제한(Egress Restriction) | 도구 환경에서 내부 자원·메타데이터 엔드포인트 접근 |
| 복원력 | 모델·설정·데이터 버전 관리, 이전 버전으로 되돌리기, 외부 모델 장애 시 기능 축소 | 오염된 모델을 되돌릴 방법이 없음 |

- 모델의 안전 장치(가드레일(Guardrail))는 [Defense in Depth](defense-in-depth.md)의 한 겹일 뿐이다. 권한과 데이터 접근은 모델 바깥에서 판단한다.
- AI 시스템의 위협 식별은 [Threat Modeling in Practice 3.4 AI 시스템](../threat-modeling/threat-modeling-in-practice.md#34-ai-시스템)에, 인가 구조는 [Access Control in Practice 3.5 AI 에이전트와 RAG](../access-control/access-control-in-practice.md#35-ai-에이전트와-rag)에 있다.

### 3.5 참조 아키텍처 활용

참조 아키텍처(Reference Architecture)는 특정 유형의 시스템을 위해 검증된 구성요소와 배치를 정리한 **본보기 설계**다. 표준 기관, 클라우드 사업자, 제조사, 조직 내부 아키텍처팀이 만든다.

| 쓰는 법 | 주의점 |
|---------|--------|
| 출발점으로 쓴다 | 그대로 복사하지 않는다. 우리 시스템의 요구사항·위험과 다른 가정이 있을 수 있다 |
| 빠진 구성요소를 찾는 체크리스트로 쓴다 | 구성요소가 있다는 것과 올바르게 설정되었다는 것은 다르다 |
| 조직 표준으로 만든다 | 사내 참조 아키텍처와 안전한 템플릿을 함께 제공하면 팀마다 같은 결정을 반복하지 않는다([Secure by Design 3.5 조직 안의 Secure by Design](secure-by-design.md#35-조직-안의-secure-by-design)) |
| 차이를 기록한다 | 참조 아키텍처와 다르게 설계한 부분은 이유와 보완 통제(Compensating Control)를 설계 결정 기록(Architecture Decision Record)에 남긴다 |

- 제품 조합 구현 사례(예: *NIST SP 1800-35*)는 규제 의무를 정하는 표준이 아니라 실무 구현 가이드(Practice Guide)이며, 특정 제품의 추천이 아니라 **역할 분담과 통합 지점을 비교하는 참고**로 쓴다([Zero Trust 5.3 NIST SP 1800-35 — 구현 실증](zero-trust.md#53-nist-sp-1800-35--구현-실증)).

### 3.6 아키텍처 리뷰 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["1 준비<br>범위·자료"] --> B["2 이해<br>구조 설명"]
    B --> C["3 분석<br>질문·경로"]
    C --> D["4 확인<br>실제 구성"]
    D --> E["5 정리<br>발견·권고"]
    E --> F["6 추적<br>조치·재검토"]
```

아래 6단계는 특정 표준이 정한 고정 절차가 아니라 실무 적용을 위한 리뷰 절차다.

텍스트 설명: 리뷰는 범위와 자료를 준비하고, 설계자에게 구조를 설명받고, 질문과 공격 경로로 분석한 뒤, 실제 구성과 대조해 확인하고, 발견사항(Findings)과 권고를 정리하고, 조치를 추적하는 여섯 단계로 진행한다.

| 단계 | 내용 | 산출물 |
|------|------|--------|
| 1 준비 | 범위, 보안 요구사항, 기존 위협 모델, 관련 규제를 확인하고 설계 자료를 받는다 | 리뷰 범위서, 자료 목록 |
| 2 이해 | 설계자가 맥락도(Context Diagram)·영역 경계도·데이터 흐름·신원 흐름을 설명한다 | 리뷰어가 다시 그린 구조도 |
| 3 분석 | [3.7 리뷰 질문](#37-리뷰-질문)과 대표 공격 경로(외부 침투, 내부 이동(Lateral Movement), 관리 권한 탈취, 백업 제거)를 구조 위에서 따라간다 | 질문·답변 기록, 경로별 통과 겹 목록 |
| 4 확인 | 설계 문서와 실제 구성(인프라 설정, 방화벽·정책, 신원 설정)을 대조한다 | 차이 목록 |
| 5 정리 | 발견사항을 위험 수준과 함께 정리하고 권고를 낸다 | 리뷰 보고서 |
| 6 추적 | 조치를 작업 항목으로 연결하고, 수용한 위험은 승인을 받으며, 재검토 시점을 정한다 | 조치 계획, 위험 수용(Risk Acceptance) 기록 |

- **4단계를 건너뛰지 않는다.** 설계 문서만 보는 리뷰는 존재하지 않는 시스템을 검토하는 셈이다. 설계와 실제의 차이가 가장 흔한 발견사항이다.
- 발견사항의 위험 평가와 처리 결정은 [Risk Assessment](../threat-modeling/risk-assessment.md)와 [Risk Treatment](../threat-modeling/risk-treatment.md)를 따른다.

### 3.7 리뷰 질문

문서별 핵심 질문을 모은 목록이다. 모든 질문에 답할 필요는 없고, 시스템의 위험에 맞춰 고른다.

| 영역 | 질문 |
|------|------|
| 요구사항·영역 (01) | 보안 요구사항이 검증 가능한 문장으로 있는가, 영역과 신뢰 경계가 그려져 있는가, 요구사항이 통제·구성요소로 매핑되는가 |
| 겹 (02) | 주요 공격 경로마다 서로 다른 종류의 통제가 둘 이상 있는가, 겹들이 같은 자격 증명(Credential)·관리 콘솔·키를 공유하지 않는가, 단일 실패 지점 목록이 있는가 |
| 접근 판단 (03) | 네트워크 위치가 허용 근거로 남은 경로가 있는가, 모든 자원 접근이 PEP를 지나는가, PDP 장애 시 동작이 정해져 있는가 |
| 분리 (04) | 영역 간 허용 흐름이 목록으로 있는가, 넓은 허용 규칙이나 Egress 무제한이 있는가, 관리 경로와 백업 영역이 분리되어 있는가 |
| 기본값 (05) | 출고·배포 상태가 안전한가, 기본 계정·디버그 기능이 남아 있지 않은가, 공격 표면이 지난 릴리스보다 늘었는가 |
| 신원 (06) | 모든 애플리케이션이 SSO 뒤에 있는가, 조건부 접근 예외는 좁고 기한이 있는가, 신원 평면(IdP 관리·서명 키·연합 설정)이 분리·감시되는가 |
| 복원력 (07) | 업무별 RTO(Recovery Time Objective)·RPO(Recovery Point Objective)가 정해져 있는가, 백업이 운영 계정으로 지워지지 않는가, 복원 시험 기록이 있는가 |

### 3.8 결과 정리

리뷰 결과는 **구조의 문제**와 **구성의 문제**를 나눠 정리하면 조치 담당과 일정이 분명해진다.

| 구분 | 예 | 조치 |
|------|----|------|
| 구조의 문제 | 관리 경로가 사용자 경로와 같은 영역, 인가를 게이트웨이에서만 판단 | 설계 변경. 시간이 걸리므로 임시 보완 통제와 일정 필요 |
| 구성의 문제 | 넓은 방화벽 규칙, 공개 저장소, MFA(Multi-Factor Authentication) 예외 과다 | 설정 수정. 비교적 빠르게 조치 |
| 운영의 문제 | 복원 시험 없음, 로그를 아무도 보지 않음 | 절차·담당 지정 |

- 발견사항마다 근거(어떤 질문·경로에서 발견했는가), 영향, 권고, 담당, 기한을 적는다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 출시 직전에 처음 리뷰 | 구조 문제를 고칠 시간이 없어 대부분 위험 수용 | 개념·상세 설계 단계부터 리뷰 |
| 설계 문서만 보고 실제 구성은 확인하지 않음 | 문서와 다른 실제 시스템의 빈틈을 놓침 | 실제 구성과 대조하는 확인 단계 |
| 체크리스트 항목만 확인 | 항목은 있지만 구조적으로 우회되는 경로를 놓침 | 대표 공격 경로를 구조 위에서 따라가기 |
| 참조 아키텍처를 그대로 복사 | 우리 시스템과 다른 가정이 숨어 있음 | 요구사항·위험과 대조, 차이 기록 |
| 영역별 특성을 무시하고 같은 패턴 적용 | 클라우드 계정 경계, 5G 사업자 연결, AI 도구 실행 같은 고유 경계 누락 | 영역별 패턴과 질문 사용 |
| 발견사항을 보고서에만 남김 | 조치되지 않음 | 작업 항목 연결, 위험 수용 승인, 재검토 |
| 한 번 리뷰하고 끝 | 변경이 쌓이며 구조가 바뀜 | 큰 변경·사고 후 재리뷰 |

점검 시 확인할 것: 리뷰 시점과 범위, 구조도와 실제 구성의 일치, 대표 공격 경로별 통과 겹, 문서별 질문에 대한 답과 근거, 발견사항의 구조·구성·운영 구분, 조치 추적과 위험 수용 기록, 재리뷰 계기.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 리뷰 보고서 구성

```markdown
# {시스템명} 보안 아키텍처 리뷰

## 1. 범위와 전제
- 대상 구성요소, 제외 범위, 검토 자료, 리뷰 시점(개념·상세·출시 전·변경)

## 2. 시스템 개요
- 맥락도, 영역·신뢰 경계도, 주요 데이터·신원 흐름 (리뷰어가 다시 그린 그림)

## 3. 요약
- 전체 판단, 가장 중요한 발견 3~5개, 출시·운영 조건

## 4. 발견사항
| ID | 구분(구조/구성/운영) | 내용 | 근거(질문·경로) | 영향 | 위험 수준 | 권고 | 담당 | 기한 |

## 5. 공격 경로 분석
- 경로별로 지나는 겹과 각 겹의 실제 동작 여부

## 6. 설계와 실제 구성의 차이

## 7. 수용한 위험
- 위험, 사유, 보완 통제, 승인자, 재검토 시점

## 8. 재리뷰 조건
```

- 위협 모델 문서 템플릿([Threat Modeling in Practice 5.1 위협 모델 문서 템플릿](../threat-modeling/threat-modeling-in-practice.md#51-위협-모델-문서-템플릿))과 같은 구조도·자산 목록(Asset Inventory)을 공유하면 두 산출물을 함께 관리하기 쉽다.

### 5.2 요구사항에서 구성요소까지의 추적

리뷰의 근거를 분명히 하려면 비즈니스 요구 → 보안 요구사항 → 통제 → 구성요소 → 실제 설정까지 한 줄로 이어 본다.

| 비즈니스 요구 | 보안 요구사항 | 통제 | 구성요소 | 확인한 설정 | 증거 |
|---------------|---------------|------|----------|-------------|------|
| 고객 정보 유출 방지 | 고객 데이터는 해당 고객과 권한 있는 상담원만 조회 | 객체 단위 인가 | 주문 서비스 인가 모듈 | 다른 고객 ID 요청 시 거부 | 시험 결과 기록 |
| 관리 권한 탈취 방지 | 관리 작업은 피싱 저항 인증(Phishing-Resistant Authentication)과 관리 전용 기기에서만 | 조건부 접근 | IdP 정책 | 정책 설정과 예외 목록 | 정책 내보내기, 인증 로그 |
| 랜섬웨어 후 복구 | 주문 데이터 RPO 15분, RTO 4시간 | 격리 백업, 복원 절차 | 백업 시스템 | 보존 정책, 삭제 권한 | 최근 복원 시험 소요 시간 |

- 이 추적은 SABSA의 계층 간 추적성(Traceability), *ISO/IEC/IEEE 42010*의 관심사–뷰 대응(Concern-View Correspondence)과 같은 목적을 가진다([Security Architecture Fundamentals 5.2 아키텍처 기술 방법](security-architecture-fundamentals.md#52-아키텍처-기술-방법), [5.3 SABSA의 계층 구조](security-architecture-fundamentals.md#53-sabsa의-계층-구조)).
- 줄이 중간에 끊기는 곳이 발견사항이 되며, 끊기는 위치에 따라 유형이 다르다.

| 끊기는 위치 | 유형 |
|-------------|------|
| 요구사항은 있는데 통제가 없음 | 설계 누락 |
| 통제는 정했는데 담당 구성요소가 없음 | 구현 누락 |
| 구성요소는 있는데 설정이 잘못됨 | 구성 오류(Misconfiguration) |
| 설정은 맞는데 운영되지 않음(경보를 아무도 보지 않음 등) | 운영 문제 |
| 설정은 있는데 증거가 없음 | 검증·증적 부족 |

- 발견사항에는 심각도, 영향 범위, 위험 수준, 담당, 완료 예정일, 재검증 결과까지 기록한다. 통제가 문서에만 있는지 실제로 구현·운영되는지를 증거로 확인하는 방식은 *NIST SP 800-53A Rev. 5*의 통제 평가(Control Assessment) 방법과 같은 방향이다.

### 5.3 클라우드 사업자의 아키텍처 원칙

주요 클라우드 사업자는 Well-Architected 같은 이름으로 보안 설계 원칙과 점검 질문을 공개한다. 세부 구성과 용어는 사업자마다 다르지만, 강한 신원 기반 접근 통제, 심층 방어, 보안 활동의 추적 가능성, 보안 통제(Security Control) 자동화, 데이터 보호, 보안 사고(Security Incident) 대응(Incident Response)과 복구 준비 같은 공통 방향을 강조한다.
사람이 민감 데이터에 직접 접근하는 일의 최소화처럼, 어떤 원칙은 특정 사업자(예: AWS의 보안 설계 원칙)에서 더 명시적으로 드러난다. 한 사업자의 원칙 목록을 모든 사업자의 공통 목록으로 쓰지 않는다.

- 사업자 자료는 해당 플랫폼의 구현 방법을 구체적으로 보여 주는 장점이 있지만, 그 사업자의 서비스를 전제로 한다. 리뷰에서는 이 문서의 원칙·질문을 기준으로 두고, 사업자 자료는 플랫폼별 확인 방법으로 쓴다.

### 5.4 컨설팅 산출물 구성

| 산출물 | 내용 | 대상 |
|--------|------|------|
| 현황 구조도 | 실제 구성 기준으로 다시 그린 영역·경계·흐름 | 아키텍트, 운영 |
| 리뷰 보고서 | [5.1 리뷰 보고서 구성](#51-리뷰-보고서-구성)의 형식 | 보안 책임자, 개발 책임자 |
| 목표 아키텍처(Target Architecture) | 권고를 반영한 목표 구조와 단계별 전환 순서 | 경영진, 아키텍트 |
| 추적표(Traceability Matrix) | [5.2 요구사항에서 구성요소까지의 추적](#52-요구사항에서-구성요소까지의-추적)의 표 | 감사, 점검자 |
| 성숙도 판정 | 기둥별 현재·목표 단계([Zero Trust 3.5 성숙도 모델](zero-trust.md#35-성숙도-모델)) | 경영진 |

## 관련 문서

- 이전: [Resilience & Recovery](resilience-recovery.md)
- 하위 영역 전체: [Security Architecture](README.md)
- 위협 식별과 함께 쓰기: [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md)
- 인가 구조 적용: [Access Control in Practice](../access-control/access-control-in-practice.md)
- 암호 적용: [Cryptography in Practice](../cryptography/cryptography-in-practice.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 1800-35* | 구현 실증을 참조 사례로 쓰는 방법 |
| *NIST SP 800-53A Rev. 5* | 통제의 구현·운영을 증거로 평가하는 방향 |
| OWASP API Security Top 10 | 객체 단위 인가 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 보안 구조의 기준 |
| AWS·Microsoft Azure·Google Cloud의 아키텍처 프레임워크 보안 원칙 | 공통 방향과 플랫폼별 확인 방법 |

- 이 문서는 [Security Architecture](README.md) 01~07 문서의 내용을 영역별로 다시 묶고 리뷰 방법을 덧붙인 해설이다. 각 표준의 근거는 해당 문서의 출처에 있다.
