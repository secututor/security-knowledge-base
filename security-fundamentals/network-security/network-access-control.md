# Network Access Control & Endpoint Security

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers)

## 1. 개요 (What)

네트워크 접근 통제(Network Access Control)는 **기기가 네트워크에 붙는 순간 누가, 어떤 기기로, 어떤 상태에서 붙는지 확인하고, 그 결과에 따라 붙일지, 어디까지 붙일지 정하는 일**이다. 단말 보안(Endpoint Security)은 붙은 기기 자체가 공격의 발판이 되지 않도록 그 기기 안에서 흐름과 실행을 통제하는 일이다.
둘은 짝을 이룬다. 접속 통제는 네트워크 입구에서 판단하고, 단말 보안은 입구를 지난 뒤에도 기기 안에서 계속 지킨다.

건물에 비유하면, 접속 통제는 출입 게이트에서 사원증과 소지품을 확인하고 층별 출입 권한을 주는 것이고, 단말 보안은 각 사무실 안의 잠금장치와 경보기다. 게이트를 통과했다고 모든 방을 열어 주지 않고, 게이트를 지나 들어온 사람이 엉뚱한 행동을 하면 방 안에서 막는다.

| 질문 | 이 문서에서 |
|------|-----------|
| 왜 포트에서 확인하는가? | [2.1 포트에 붙는 순간의 판단](#21-포트에-붙는-순간의-판단) |
| 판단 결과로 무엇을 하는가? | [2.2 판단 결과의 적용](#22-판단-결과의-적용) |
| 포트 기반 접근 통제(Port-Based Network Access Control)는 어떻게 동작하는가? | [3.1 포트 기반 접근 통제](#31-포트-기반-접근-통제) |
| 어떤 인증 방식(EAP Method)을 쓰는가? | [3.2 EAP 인증 방식](#32-eap-인증-방식) |
| AAA 프로토콜은 무엇이 다른가? | [3.3 AAA 프로토콜](#33-aaa-프로토콜) |
| 802.1X를 못 쓰는 기기는? | [3.4 802.1X를 쓰지 못하는 기기](#34-8021x를-쓰지-못하는-기기) |
| NAC는 무엇을 더 하는가? | [3.5 NAC](#35-nac) |
| 링크 구간은 어떻게 암호화하는가? | [3.6 링크 계층 암호화](#36-링크-계층-암호화) |
| 기기 안에서는 무엇으로 지키는가? | [3.7 호스트 기반 통제(Host-based Controls)](#37-호스트-기반-통제) |

- 사용자 인증 수단 자체는 [Authentication Methods](../pki-identity/authentication-methods.md)에, 기기 인증서(Device Certificate)는 [PKI & Certificates](../pki-identity/pki-certificates.md)에, 신원·기기 상태·맥락으로 접근을 판단하는 설계는 [Zero Trust](../security-architecture/zero-trust.md)와 [Identity-Centric Architecture](../security-architecture/identity-centric-architecture.md)에 있다. 무선 접속은 [Wireless & Mobile Network Security](wireless-security.md)에서 이 문서의 인증 구조를 다시 쓴다.

## 2. 배경 / 원리 (Why & How)

### 2.1 포트에 붙는 순간의 판단

사무실 벽의 네트워크 포트나 회의실 무선망에 아무 기기나 붙을 수 있으면, 방문객 노트북, 개인 기기, 공격자가 몰래 설치한 소형 장비가 내부망 한가운데에 놓인다. 외곽 방화벽(Perimeter Firewall)은 이 흐름을 보지 못한다. 이미 안쪽에 있기 때문이다.

| 접속 통제가 없을 때 | 접속 통제가 있을 때 |
|---------------------|---------------------|
| 포트에 꽂기만 하면 사용자망 전체에 닿는다 | 인증하지 않은 기기는 아무 곳에도 닿지 못하거나 손님망(Guest Network)으로만 간다 |
| 누가 어느 포트에 붙었는지 모른다 | 사용자·기기·포트·시각이 기록된다 |
| 패치가 안 된 기기도 그대로 붙는다 | 상태가 기준에 못 미치면 격리 영역(Quarantine Zone)으로 보낸다 |
| 퇴사자 노트북도 계속 붙는다 | 계정·기기 인증서를 회수하면 바로 막힌다 |

- 접속 통제는 [Network Segmentation](../security-architecture/network-segmentation.md)의 영역 분리를 **사람과 기기 단위로 자동 적용하는 수단**이기도 하다. 판단 결과에 따라 어느 영역(VLAN:Virtual Local Area Network)에 넣을지 정할 수 있다.

### 2.2 판단 결과의 적용

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["기기 접속"] --> A["인증<br>사용자·기기"]
    A --> P["상태 확인<br>패치·보안 도구"]
    P --> R1["업무 영역"]
    P --> R2["격리 영역<br>치료 후 재확인"]
    A --> R3["손님 영역<br>인터넷만"]
    A --> R4["차단"]
```

텍스트 설명: 기기가 접속하면 먼저 사용자나 기기를 인증하고, 필요하면 기기의 패치·보안 도구 상태를 확인한다. 결과에 따라 업무 영역에 넣거나, 상태가 부족하면 치료만 할 수 있는 격리 영역으로 보낸 뒤 다시 확인하고, 인증하지 못한 방문객은 인터넷만 되는 손님 영역에 두거나 차단한다. 이 그림은 설명용 모델이며, 실제 정책과 단계는 조직과 제품마다 다르다.

- 판단 결과는 보통 **VLAN 지정(VLAN Assignment), 접근 목록(Access Control List) 적용, 접속 차단** 같은 형태로 스위치·무선 장비에 전달된다. 예를 들어 RADIUS 서버는 인증 성공 응답(Access-Accept)에 VLAN 지정 속성을 담을 수 있다(*RFC 3580*). 장비가 그 속성을 지원하고 그렇게 설정되어 있어야 적용되며, 802.1X 자체가 VLAN 변경을 요구하는 것은 아니다. 어떤 형태를 쓸 수 있는지는 장비와 NAC 제품에 따라 다르다.
- 접속 시점 판단으로 끝내지 않고 접속 중에도 다시 확인할 수 있다. 상태가 나빠지거나 계정이 회수되면 세션을 다시 인증하게 하거나 끊는다.

## 3. 상세 (Details)

### 3.1 포트 기반 접근 통제

*IEEE 802.1X*는 **포트(유선 스위치 포트나 무선 연결)의 일반 데이터 통신을 인증 전에는 막아 두고, 인증에 성공한 뒤 허용하는** 포트 기반 접근 통제 프레임워크다. 인증 전에도 인증 메시지(EAPOL:EAP over LAN)는 오갈 수 있다. 표준은 이를 일반 데이터용 통제 포트(Controlled Port)와 인증용 비통제 포트(Uncontrolled Port)로 나눠 설명한다. 802.1X 자체는 데이터를 암호화하지 않는다.

| 역할 | 하는 일 | 예 |
|------|---------|----|
| 신청자 (Supplicant) | 접속하려는 기기의 인증 프로그램 | 노트북·전화기의 802.1X 클라이언트 |
| 인증자 (Authenticator) | 포트를 열고 닫는 네트워크 장비. 인증 메시지를 중계 | 스위치, 무선 접속점(Wireless Access Point) |
| 인증 서버 (Authentication Server) | 자격 증명(Credential)을 확인하고 결과와 정책을 돌려줌 | RADIUS 서버 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as 신청자
    participant A as 인증자 스위치
    participant R as 인증 서버
    S->>A: 접속 (포트는 인증 트래픽만 허용)
    A->>S: 신원 요청
    S->>A: EAP 응답
    A->>R: RADIUS로 EAP 중계
    R-->>S: EAP 인증 교환 (인증자 경유)
    R->>A: 성공 + 정책 (VLAN 등)
    A->>S: 포트 열림
```

텍스트 설명: 기기가 포트에 붙으면 스위치는 인증 메시지 외의 일반 데이터 트래픽을 막는다. 스위치가 신원을 요청하면 기기는 EAP(Extensible Authentication Protocol) 메시지로 답하고, 스위치는 이 메시지를 RADIUS로 감싸 인증 서버에 넘긴다. 인증 교환이 끝나 서버가 성공과 함께 정책을 돌려주면 스위치가 포트를 열고 정책을 적용한다.

- RADIUS를 쓰는 일반 구성에서 스위치는 EAP 메시지를 RADIUS의 EAP-Message 속성에 넣어 그대로 넘기는 중계(pass-through) 역할을 한다. 인증 방식의 처리(TLS, 인증서 검증)는 단말과 인증 서버가 한다. 그래서 인증 방식을 바꿔도 스위치를 바꿀 필요가 없는 경우가 많다. 다만 장비가 자체(로컬) 인증을 하는 구성도 있다.
- 포트 하나 뒤에 허브나 작은 스위치를 두고 여러 기기를 붙이는 경우, 장비를 "한 기기 인증으로 포트 전체 허용" 모드로 두면 다른 기기가 따라 들어온다. 이는 표준의 필수 동작이 아니라 장비의 호스트 인증 모드 설정이다. 기기별 통제가 필요하면 장비가 지원하는 기기(링크 주소)별 인증 모드를 쓴다.

### 3.2 EAP 인증 방식

EAP는 여러 인증 방식을 담는 **틀**이다. 실제 보안 수준은 어떤 방식을 쓰고, 서버 인증서를 제대로 검증하는가에 달려 있다.

| 방식 | 인증 수단 | 특징 | 주의 |
|------|-----------|------|------|
| EAP-TLS | 서버 인증서(필수)와, 일반적으로 기기·사용자 인증서 | 클라이언트 인증서까지 쓰면 양쪽이 인증서로 서로 인증하고 비밀번호가 오가지 않음. 클라이언트 인증서는 구성에 따라 다름 | 인증서 발급·폐기 체계가 필요 |
| 터널형(Tunneled EAP Method) (PEAP·EAP-TTLS·TEAP 등) | 서버 인증서로 TLS 터널을 만든 뒤 안에서 비밀번호 등으로 사용자 인증. PEAP는 널리 구현되지만 IETF 표준이 아닌 제조사 방식이고, EAP-TTLS는 *RFC 5281*(Informational)이다 | 기존 계정·비밀번호를 그대로 쓸 수 있음 | 클라이언트가 서버 인증서를 검증하지 않으면 가짜 인증 서버(Rogue Authentication Server)에 연결될 수 있음 |
| 이동통신 기반 (EAP-AKA' 등) | 3GPP 이동통신 가입자 자격 증명(Subscriber Credential) | 이동통신 가입자 인증을 다른 접속망(Access Network)에 씀 | 5G의 인증 구조와 연결 → [5G Security](../../5g-security/README.md) |

- 터널형 방식에서 **서버 인증서 검증을 끄거나, 아무 인증서나 받아들이게 두는 설정**이 가장 흔한 결함이다. 공격자가 같은 이름의 가짜 무선망(Rogue Wireless Network)과 인증 서버를 세우면, 내부 인증 방식(Inner Authentication Method)에 따라 자격 증명이나 그 계산값이 노출되거나 인증 시도가 중계될 수 있다. 신뢰할 인증 기관(CA:Certificate Authority)과 서버 이름을 단말 설정에 고정한다.
- 비밀번호를 쓰는 방식은 그 비밀번호의 강도와 피싱 위험을 그대로 물려받는다. 가능하면 인증서 기반을 쓴다.

### 3.3 AAA 프로토콜

AAA(Authentication, Authorization, Accounting)는 **인증, 인가, 사용 기록**을 중앙에서 처리하는 구조다. 네트워크에서는 주로 두 프로토콜을 쓴다.

| 구분 | RADIUS(Remote Authentication Dial-In User Service) | TACACS+(Terminal Access Controller Access-Control System Plus) |
|------|---------------------------|---------------------------|
| 주 용도 (경향) | 사용자·기기의 **네트워크 접속** AAA, 접속 정책 전달 | 네트워크 **장비 관리자** 접속의 AAA, 명령 단위 인가(Command Authorization), 명령 기록(Command Accounting) |
| 전송 | 전통적으로 UDP(인증 1812, 기록 1813) | TCP(49) |
| 인증·인가 | 인증 응답(Access-Accept)에 인가 속성(Authorization Attributes)을 함께 담을 수 있음. 기록은 별도 요청·응답 | 인증·인가·기록을 별도 절차로 나눠 처리 |
| 기본 보호 | 비밀번호 속성(User-Password Attribute) 등 일부만 공유 비밀(Shared Secret)로 숨기고, 나머지 속성은 평문 | 공유 비밀로 본문을 난독화(obfuscation)할 뿐이라 의미 있는 기밀성(Confidentiality)·무결성(Integrity)·재전송 방지를 주지 못한다(*RFC 8907*도 이에 의존하지 말라고 함). *RFC 9887*은 TLS 1.3으로 상호 인증(Mutual Authentication)·암호화하고 기존 난독화를 쓰지 않으며, TLS 실패 시 평문으로 자동 전환하지 않도록 한다 |
| 규격 | *RFC 2865*(인증·인가), *RFC 2866*(기록, Informational) | *RFC 8907* (Informational), *RFC 9887* (Standards Track) |

- 두 프로토콜 모두 **공유 비밀(Shared Secret)** 에 보호를 기대는 부분이 크다. 공유 비밀은 길고 장비마다 다르게 정하고, 인증 서버와 장비 사이 구간은 관리망 분리, IPsec이나 TLS로 보호한다.
- 장비 관리 로그인에는 명령 단위 인가와 기록이 되는 방식을 쓰고, 중앙 서버가 응답하지 않을 때 쓸 비상용 로컬 계정은 따로 보관·감시한다([Network Components & Devices 3.7 장비 강화와 관리 평면 보호](network-components.md#37-장비-강화와-관리-평면-보호)).

### 3.4 802.1X를 쓰지 못하는 기기

프린터, 카메라, 출입 통제 장치, 의료기기, 산업용 장비처럼 802.1X 클라이언트가 없는 기기도 많다.

| 방식 | 동작 | 한계 |
|------|------|------|
| MAC 주소 기반 우회(MAB:MAC Authentication Bypass) | 기기의 링크 주소를 목록과 비교해 허용 | 링크 주소는 쉽게 바꿀 수 있어 신원 증명이 아니다. 같은 주소로 위조한 기기가 대신 붙을 수 있다 |
| 기기 식별(프로파일링) | 접속 때의 통신 특징(주소 배정 요청, 통신 상대, 제조사 정보)으로 기기 종류를 추정 | 추정일 뿐이고 위조할 수 있다 |
| 웹 인증 화면(Captive Portal) | 브라우저로 로그인해야 인터넷에 나가게 함 | 주로 손님망용. 인증 뒤 같은 기기라는 보장이 약함 |

- 이런 기기는 **인증이 약하다는 것을 전제로** 접근 범위를 좁힌다. 기기 종류별 전용 영역에 넣고, 그 영역에서는 필요한 서버와 포트만 허용하며, 평소와 다른 통신을 감시한다.

### 3.5 NAC

NAC는 하나의 표준 프로토콜이 아니라, 802.1X·RADIUS·MAB·주소 배정 정보·에이전트·디렉터리·탐지 도구 등을 묶어 **기기 상태 확인, 정책 판단, 접속 중 재확인, 가시성(Visibility)**을 제공하는 솔루션 범주다. 아래 기능을 모든 제품이 다 제공하지는 않는다.

| 기능 | 내용 |
|------|------|
| 접속 전 확인 (Pre-admission) | 접속을 허용하기 전에 인증과 기기 상태(운영체제 패치, 디스크 암호화(Disk Encryption), 보안 도구 동작, 회사 관리 기기 여부)를 확인 |
| 접속 후 확인 (Post-admission) | 접속 중에도 상태와 행위를 보고, 기준을 벗어나면 격리·재인증(Reauthentication) |
| 정책 적용 | 사용자·기기·상태·시간·위치에 따라 VLAN·접근 목록·차단을 정함 |
| 가시성 | 어떤 기기가 어느 포트·접속점에 붙어 있는지 목록화 |
| 물리·가상 형태 | 전용 장비, 가상 장비, 클라우드 서비스 형태로 제공 |

- 기기 상태 중 일부는 **기기에 설치한 에이전트가 보고**한 값이고, 네트워크 관찰·디렉터리·인증서·단말 관리(MDM:Mobile Device Management)·탐지 도구 연동 정보도 쓰인다. 침해된 기기는 에이전트 보고값을 거짓으로 꾸밀 수 있으므로 다른 정보원과 교차 확인한다. 상태 확인은 관리되는 기기를 걸러 내는 데 유용하지만, 침해 여부를 증명하지는 않는다.
- 상태 확인 결과는 [Zero Trust](../security-architecture/zero-trust.md)가 접근 판단에 쓰는 기기 신호와 같은 정보다. 네트워크 입구에서 쓰면 NAC, 애플리케이션 접근에서 쓰면 조건부 접근이 된다.

### 3.6 링크 계층 암호화

*IEEE 802.1AE*의 MACsec(Media Access Control Security)은 **이더넷 링크 한 구간의 프레임을 암호화하고 무결성(Integrity)을 보호**한다. 키 협상·관리는 *IEEE 802.1X*에 정의된 MKA(MACsec Key Agreement)가 맡으며 802.1X 인증과 연계할 수 있다. 802.1X 인증을 한다고 MACsec이 자동으로 켜지지는 않는다.

- 보호 범위는 이웃한 두 장비 사이다. 각 장비에서 풀렸다가 다음 구간에서 다시 암호화되므로, 장비 안에서는 평문이다([Secure Network Protocols 2.1 보호를 두는 계층](secure-network-protocols.md#21-보호를-두는-계층)).
- 물리 보호가 어려운 구간(건물 사이 회선, 공용 배선 경로)이나 데이터센터 사이 연결, 단말과 스위치 사이의 도청 방지에 쓴다. 장비가 지원해야 하고 처리 성능을 확인해야 한다.

### 3.7 호스트 기반 통제

네트워크에 붙은 뒤에는 기기 자체가 마지막 방어선(Last Line of Defense)이다.

| 통제 | 하는 일 | 한계 |
|------|---------|------|
| 호스트 방화벽 | 그 기기로 들어오고 나가는 흐름을 프로그램·포트 단위로 통제 | 관리자 권한을 얻은 공격자는 끌 수 있다. 중앙에서 정책을 배포하고 변경을 감시 |
| 허용 목록 (Allowlist) | 승인한 프로그램만 실행 | 관리 부담. 허용된 프로그램의 취약점(Vulnerability)·기능 악용, 스크립트·매크로는 별도 통제 필요 |
| 차단 목록 (Denylist) | 알려진 악성 프로그램·주소를 막음 | 처음 보는 공격은 못 막음 |
| 악성코드 방지 (Anti-malware) | 시그니처·행위 분석(Behavioral Analysis)으로 악성 실행을 탐지·차단 | 우회 기법이 계속 나온다. 탐지 도구 하나에 의존하지 않음 |
| 단말 탐지·대응 (EDR:Endpoint Detection and Response) | 프로세스·파일·네트워크 활동을 기록하고 분석해 침해를 탐지·대응. NIST 지침이 정의한 기술이 아니라 제품 범주 | 운영 인력과 탐지 규칙(Detection Rule)이 필요, 센서 비활성화·탐지 우회·정책 오설정 위험 → [Threat Detection](../security-operations/threat-detection.md) |
| 기기 구성 기준 | 불필요 서비스 제거, 관리자 권한 최소화, 디스크 암호화, 패치 | 기준과 실제의 차이를 계속 확인해야 함 → [Vulnerability & Patch Management](../security-operations/vulnerability-patch-management.md) |

- 허용 목록과 차단 목록은 서로 대신하지 않는다. 서버처럼 실행할 프로그램이 정해진 기기에는 허용 목록이 잘 맞고, 사용자 단말처럼 다양한 프로그램을 쓰는 곳은 차단 목록과 행위 탐지(Behavioral Detection)를 함께 쓰는 경우가 많다.
- 단말 통제를 끄거나 바꿀 수 있는 사람(관리자 권한)이 많을수록 효과가 떨어진다. 사용자 계정에서 관리자 권한을 빼는 것이 단말 보안의 기본이다([Least Privilege](../access-control/least-privilege.md)).

### 3.8 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 개발자 단말과 빌드 서버의 단말 통제, 관리 화면 접근 전 기기 상태 확인 → [Secure Development](../secure-development/README.md) |
| Cloud | 물리 포트 대신 클라우드 관리 콘솔·가상 데스크톱 접근에 기기 상태를 조건으로 거는 방식, 클라우드 워크로드의 호스트 방화벽·탐지 도구 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 단말이 망에 붙을 때의 가입자 인증과 EAP 기반 인증 방식, 기지국·코어 장비 관리자 접속의 AAA, 운영관리망 단말 통제 → [5G Security](../../5g-security/README.md) |
| AI | 학습·추론(Inference) 서버의 허용 목록과 호스트 방화벽, 모델·데이터에 접근하는 개발 단말의 상태 확인 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

접속 통제는 **약한 고리 하나가 전체를 연다.** 한 포트, 한 예외 목록, 한 설정만 비어 있어도 공격자는 그곳으로 들어온다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 터널형 EAP에서 서버 인증서 검증을 끔 | 가짜 무선망·인증 서버에 사용자 자격 증명이 넘어감 | 신뢰할 인증 기관과 서버 이름을 단말 설정에 고정, 가능하면 EAP-TLS |
| 링크 주소 목록만으로 기기를 허용 | 주소를 위조한 기기가 프린터·카메라 자리에 붙음 | 약한 인증 기기는 전용 영역에 두고 허용 흐름을 좁힘, 이상 통신 감시 |
| 포트 하나의 인증으로 여러 기기를 통과시킴 | 인증된 기기 뒤에 숨은 장비가 함께 들어옴 | 기기별 인증 모드, 포트당 기기 수 제한 |
| 인증 서버 장애 시 모든 포트를 열도록 설정 | 장애나 서버 공격 때 통제가 사라짐 | 장애 시 정책을 업무 중요도에 따라 정하고 시험, 인증 서버 이중화 |
| 사용하지 않는 포트를 열어 둠 | 회의실·복도 포트에 아무 기기나 붙음 | 미사용 포트 비활성화, 손님 영역 기본 지정 |
| 기기 상태 보고를 침해 증거처럼 믿음 | 침해된 기기가 정상 상태로 보고하고 통과 | 상태 확인은 관리 기준 확인으로만 쓰고 탐지 도구·행위 감시와 함께 운영 |
| RADIUS·TACACS+ 공유 비밀을 짧게, 모든 장비에 같게 | 한 장비에서 비밀이 새면 전체 인증 통신이 위험 | 장비별 긴 공유 비밀, 인증 구간 보호(관리망, IPsec·TLS) |
| 장비 관리 로그인을 장비 로컬 계정으로만 운영 | 퇴사자 계정이 남고 누가 무엇을 바꿨는지 모름 | 중앙 AAA, 명령 단위 인가·기록, 비상 계정(Break-glass) 별도 관리 |
| 사용자에게 단말 관리자 권한 부여 | 사용자나 악성코드가 호스트 방화벽·보안 도구를 끔 | 관리자 권한 제거, 보안 도구 변경 감시 |
| 차단 목록만으로 단말 보호 | 처음 보는 악성코드와 정상 도구 악용을 놓침 | 행위 탐지와 허용 목록(서버), 기록 수집 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 802.1X와 EAP 규격

| 규격 | 내용 |
|------|------|
| *IEEE 802.1X* | 포트 기반 네트워크 접근 통제. 신청자·인증자·인증 서버의 역할과 LAN(Local Area Network) 위 EAP 전달(EAPOL:EAP over LAN) |
| *RFC 3748* | EAP 틀 |
| *RFC 3579* (Informational) | RADIUS의 EAP 지원 |
| *RFC 5216* | EAP-TLS. TLS 1.3 적용은 *RFC 9190* |
| *RFC 9427* | EAP-TLS 이외의 TLS 기반 EAP 방식(PEAP·EAP-TTLS 등)이 TLS 1.3을 쓸 때 필요한 변경(키 파생(Key Derivation) 등) |
| *RFC 5281* (Informational) | EAP-TTLS |
| *RFC 3580* (Informational) | 802.1X용 RADIUS 사용 지침, VLAN 지정 속성 |
| *RFC 9048* | EAP-AKA' |
| *IEEE 802.1AE* | MACsec |

- 무선망의 기업용 인증(WPA2·WPA3 Enterprise)도 같은 802.1X·EAP·RADIUS 구조를 쓰고, 무선 접속점이 인증자가 된다. 무선 링크 암호화와 키 관리(Key Management)는 802.1X가 아니라 WPA2·WPA3 보안 방식이 맡는다. 무선 고유의 내용은 [Wireless & Mobile Network Security](wireless-security.md)에 있다.

### 5.2 RADIUS 보안 고려

| 항목 | 내용 | 점검에서 볼 점 |
|------|------|---------------|
| 공유 비밀 | 응답 인증(Response Authenticator)과 비밀번호 속성 숨김에 쓰임 | 길이, 장비별 분리, 교체 이력 |
| 메시지 무결성 | HMAC-MD5 기반 Message-Authenticator 속성. EAP-Message가 든 패킷에는 필수(*RFC 3579*) | EAP 패킷뿐 아니라 가능한 모든 Access-Request에 이 속성을 요구하도록 장비·서버를 설정했는가 |
| 전송 보호 | 기본 RADIUS는 대부분 속성이 평문 | 관리망 전용 경로, IPsec, 또는 TLS로 RADIUS를 보호하는 구성(*RFC 6614*, Experimental) |
| 기록 | 접속 시작·종료·사용량 기록 (*RFC 2866*, Informational) | 기록 서버 전송과 보존 |

- RADIUS는 속성 은닉(Attribute Hiding) 외에 암호화를 제공하지 않고, MD5 기반 응답 인증의 약점도 있다. 2024년 공개된 응답 위조(Response Forgery) 취약점(Blast-RADIUS, CVE-2024-3596)은 Message-Authenticator를 쓰지 않는 환경에서 특히 위험하다. Message-Authenticator만으로 RADIUS 보안이 완성되지는 않으므로, 전송 구간을 신뢰할 수 없는 망에 평문으로 노출하지 않고 IPsec이나 TLS 기반 전송을 함께 검토한다. 세부 대응은 장비 제조사의 권고를 따른다.

### 5.3 호스트 기반 통제 규격·지침

- 악성코드 사고 예방과 대응 지침(Guide to Malware Incident Prevention and Handling): *NIST SP 800-83 Rev. 1*
- 승인된 프로그램만 실행하게 하는 허용 목록 지침(Guide to Application Whitelisting): *NIST SP 800-167*
- 원격 접속·개인 기기 사용 지침(Guide to Enterprise Telework, Remote Access, and BYOD Security): *NIST SP 800-46 Rev. 2* ([Secure Communication Channels](secure-communication-channels.md)에서 다룬다)
- 위 지침은 미국 연방 기관을 주요 대상으로 하지만 일반 조직도 참고할 수 있다.

### 5.4 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 포트 통제 | 스위치·무선 장비의 802.1X 적용 범위, 미사용 포트 상태, 기기별 인증 모드 | 일부 층·회의실 미적용, 미사용 포트 열림 |
| 인증 방식 | 사용 중인 EAP 방식, 단말의 서버 인증서 검증 설정 | 검증 끔, 비밀번호 방식만 |
| 예외 기기 | 링크 주소 허용 목록, 예외 기기 전용 영역과 허용 흐름 | 예외 기기가 업무 영역에 섞임 |
| 장애 시 정책 | 인증 서버 장애 때 포트 동작 설정과 시험 기록 | 전체 개방 |
| AAA | 공유 비밀 관리(Secrets Management), Message-Authenticator 요구, 인증 구간 보호, 장비 관리 명령 기록 | 공통 비밀, 평문 구간 |
| NAC | 상태 확인 기준, 격리 영역의 허용 범위, 접속 중 재확인 설정 | 격리 영역에서 업무 서버 접근 가능 |
| 단말 통제 | 호스트 방화벽 정책 배포, 보안 도구 설치·동작률, 관리자 권한 보유 현황 | 일부 기기 미설치, 사용자 관리자 권한 |

## 관련 문서

- 이전: [Network Components & Devices](network-components.md)
- 다음: [Secure Communication Channels](secure-communication-channels.md)
- 사용자 인증 수단: [Authentication Methods](../pki-identity/authentication-methods.md)
- 기기 인증서: [PKI & Certificates](../pki-identity/pki-certificates.md)
- 기기 상태를 조건으로 쓰는 접근 판단: [Zero Trust](../security-architecture/zero-trust.md)
- 단말 탐지와 경보: [Threat Detection](../security-operations/threat-detection.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *IEEE 802.1X*, *IEEE 802.1AE* | 포트 기반 접근 통제, MACsec |
| *RFC 3748*, *RFC 3579*, *RFC 3580*, *RFC 5216*, *RFC 9190*, *RFC 9427*, *RFC 5281*, *RFC 9048* | EAP 틀과 방식, 802.1X용 RADIUS |
| *RFC 2865*, *RFC 2866*, *RFC 6614* | RADIUS 인증·인가, 기록, TLS 보호 |
| *RFC 8907*, *RFC 9887* | TACACS+와 그 TLS 1.3 보호 |
| *NIST SP 800-83 Rev. 1*, *NIST SP 800-167*, *NIST SP 800-46 Rev. 2* | 악성코드 대응, 허용 목록, 원격 접속 |

- 질문 표, 접속 통제 전후 비교 표, 판단 결과 그림, 802.1X 역할 표·절차 그림, EAP 방식 표, AAA 비교 표, 예외 기기 표, NAC 기능 표, 호스트 통제 표, 실수 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
