# NAS & Access Stratum Security (NAS·접속 계층 보호)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report

## 1. 개요 (What)

인증과 키 합의(Key Agreement)가 끝나면 단말과 망은 같은 키를 갖는다. 이 키로 **실제 메시지와 데이터를 어떻게 보호하는가**가 이 문서의 주제다. 5G는 보호를 두 층으로 나눈다.

- **NAS(Non-Access Stratum) 보호**: 단말과 AMF 사이의 시그널링(등록, 세션 설정 등)을 보호한다. 기지국은 NAS 보안의 종단점(Termination Point)이 아니며 이 메시지를 AMF로 중계한다.
- **접속 계층(AS:Access Stratum) 보호**: 단말과 기지국 사이의 무선 구간을 보호한다. 제어 신호(RRC)와 사용자 데이터가 대상이다.

*3GPP TS 33.501*이 정의하며, 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)*이다. 우편에 비유하면 NAS 보호는 **발신인(단말)과 수신 부서(AMF)만 열어 볼 수 있는 봉투**이고, AS 보호는 **우체국 구간(무선)에서 쓰는 별도 봉인**이다. 두 봉인은 서로 다른 키를 쓴다.

| 질문 | 이 문서에서 |
|------|-----------|
| 보호의 범위와 구간은 어떻게 나뉘는가? | [2.1 보호 구간](#21-보호-구간), [2.2 보호의 세 가지 효과](#22-보호의-세-가지-효과) |
| 어떤 알고리즘이 있는가? | [3.1 알고리즘](#31-알고리즘) |
| NAS 보호는 어떻게 시작되는가? | [3.2 NAS 보안 모드 절차(NAS Security Mode Command Procedure)](#32-nas-보안-모드-절차) |
| 알고리즘 협상(Algorithm Negotiation)을 공격자가 낮추지 못하게 하는 방법은? | [3.3 협상과 낮춤 방지(Negotiation and Bidding-down Prevention)](#33-협상과-낮춤-방지) |
| 무선 구간 보호는 어떻게 시작되는가? | [3.4 접속 계층 보안 모드 절차(AS Security Mode Command Procedure)](#34-접속-계층-보안-모드-절차) |
| 사용자 데이터 보호는 언제 켜지는가? | [3.5 사용자 평면 보호(User Plane Security)](#35-사용자-평면-보호) |
| 보호가 시작되기 전의 메시지는? | [3.6 보호 전 구간과 초기 메시지(Initial NAS Message)](#36-보호-전-구간과-초기-메시지) |
| 그래도 남는 약점은? | [3.7 남는 한계](#37-남는-한계) |

- 이 문서는 보호의 **적용 방식**을 다룬다. 키가 어떻게 만들어지는지는 [5G Key Hierarchy](key-hierarchy.md), 인증은 [5G Authentication](authentication.md)에 있다. 이 보호가 우회되거나 낮춰지는 공격은 [02. Authentication & NAS](../security-risks/02-auth-nas/README.md)와 [03. RAN Security](../security-risks/03-ran-security/README.md)에서 다룬다.
- 암호화와 무결성(Integrity) 알고리즘의 일반 원리는 [Symmetric Encryption](../../security-fundamentals/cryptography/symmetric-encryption.md)과 [Hashing & MAC](../../security-fundamentals/cryptography/hashing-mac.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 보호 구간

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    U["단말 UE"] -->|"RRC 보호<br>사용자 평면 보호"| G["기지국 gNB"]
    G -->|"사용자 데이터<br>(N3, 별도 구간)"| P["UPF"]
    U -.->|"NAS 보호 (종단 간)"| A["AMF"]
    G -->|"NAS를 전달만 함<br>(N2, 별도 구간)"| A
```

텍스트 설명: 단말과 기지국 사이 무선 구간은 RRC 시그널링과 사용자 데이터를 접속 계층 키로 보호한다. NAS 메시지는 단말에서 AMF까지 하나의 보호로 이어지며, 기지국은 이를 중계만 하고 NAS 키를 갖지 않는다. 기지국과 코어 사이(N2, N3) 구간은 NAS·AS 보호와 별개의 구간 보호 대상이다. 실선은 메시지가 지나는 경로, 점선은 보호가 종단 간(End-to-end)으로 이어짐을 뜻한다. 이 그림은 설명용 모델이다.

| 구분 | 보호 구간 | 쓰는 키 | 대상 |
|------|-----------|---------|------|
| NAS 보호 | 단말 – AMF | K_NASint, K_NASenc | 등록, 세션 관리(Session Management), 이동성 관련 시그널링 |
| RRC 보호 | 단말 – 기지국 | K_RRCint, K_RRCenc | 무선 자원 제어(Radio Resource Control) 시그널링 |
| 사용자 평면 보호 | 단말 – 기지국 | K_UPint, K_UPenc | 사용자 데이터 |

- 이 표의 사용자 평면 보호는 단말–기지국 무선 구간의 보호다. 기지국 이후 N3 구간은 별도의 전송 구간 보안으로 보호하며, 규격은 N3 사용자 데이터에 대한 무결성·기밀성(Confidentiality)·재생 방지를 요구하고 IPsec ESP와 IKEv2 인증 기능의 구현을 규정한다. UPF 이후의 데이터 경로와 응용 종단 간 보호(예: TLS)는 별도 보안 설계 대상이다([5G Security Architecture 3.3 구간별 보호 지도](5g-security-architecture.md#33-구간별-보호-지도)).
- NAS와 AS는 키가 분리되어 있어, 기지국 키가 노출되어도 NAS 키가 직접 드러나지 않는 구조다([5G Key Hierarchy 3.7 노출 영향 범위](key-hierarchy.md#37-노출-영향-범위)).

### 2.2 보호의 세 가지 효과

| 효과 | 설명 | 무엇으로 이루는가 |
|------|------|-------------------|
| 기밀성(Confidentiality) | 내용을 엿볼 수 없게 한다 | 암호화(Encryption) 알고리즘과 암호화 키 |
| 무결성(Integrity) | 내용이 바뀌거나 위조되지 않았음을 확인한다 | 무결성 알고리즘으로 만든 메시지 인증 값(Message Authentication Code)과 무결성 키 |
| 재생 방지(Replay Protection) | 예전에 받아들인 메시지를 다시 보내는 공격을 막는다 | NAS에서는 NAS COUNT, 접속 계층에서는 PDCP COUNT를 보호 계산에 포함하고 수신 측이 이미 수락한 COUNT를 다시 수락하지 않는다 |

- 무결성 보호는 메시지가 해당 보안 컨텍스트의 키를 아는 주체가 만들었고 전송 중 변조되지 않았는지를 검증한다. 메시지마다 개별 송신자의 신원(Identity)을 독립적으로 증명하는 디지털 서명(Digital Signature)과는 다르다. 암호화만으로는 메시지 변조를 탐지할 수 없다.
- COUNT는 키와 별개의 입력이다. 같은 키를 써도 COUNT가 다르면 암호화·무결성 계산의 입력이 달라진다. 재생 방지는 이미 수락한 COUNT를 다시 수락하지 않는 방식이며, 프로토콜 수준의 모든 재전송을 막는다는 뜻은 아니다.
- NAS COUNT는 상향·하향을 따로 관리하고 3GPP 접속과 비3GPP 접속(Non-3GPP Access)별로 구분하며, 내부 표현은 8비트 순서 번호(Sequence Number)와 16비트 오버플로 카운터(Overflow Counter)로 구성된다. PDCP COUNT는 무선 베어러(Radio Bearer)·방향별로 관리한다.

## 3. 상세 (Details)

### 3.1 알고리즘

5G는 암호화 알고리즘(NEA:NR Encryption Algorithm)과 무결성 알고리즘(NIA:NR Integrity Algorithm)을 이름으로 구분한다.

| 이름 | 종류 | 기반 | 비고 |
|------|------|------|------|
| NEA0 | 암호화 | 암호화 없음(Null) | 구현은 요구된다. 미인증 긴급 세션(Unauthenticated Emergency Session)에서 쓰이는 것이 규격에 명시되어 있다. 일반 세션에서 쓸지는 허용 목록(Allowlist)과 우선순위 구성의 문제다 |
| 128-NEA1 | 암호화 | SNOW 3G | 128비트 키 |
| 128-NEA2 | 암호화 | AES 카운터 모드 | 128비트 키 |
| 128-NEA3 | 암호화 | ZUC | 128비트 키 |
| NIA0 | 무결성 | 보호 없음(Null) | NAS·RRC 신호 무결성에서 미인증 긴급 세션에만 허용된다. 사용자 평면 무결성을 적용할 때는 쓰지 않는다 |
| 128-NIA1 | 무결성 | SNOW 3G | 128비트 키 |
| 128-NIA2 | 무결성 | AES-CMAC | 128비트 키 |
| 128-NIA3 | 무결성 | ZUC | 128비트 키 |

- 구현 요구: 단말과 AMF는 NAS에 대해 NEA0, 128-NEA1, 128-NEA2와 NIA0, 128-NIA1, 128-NIA2를 지원해야 하고, 기지국도 해당 접속 계층 알고리즘을 지원해야 한다. NEA3와 NIA3는 선택 구현이다. 구현 의무와 실제 사용은 다르며 사업자가 허용 목록과 우선순위를 구성한다. NIA0은 미인증 긴급 세션이 규제상 요구되지 않는 배포에서는 AMF·기지국에서 비활성화하도록 규정되어 있다.
- 사용자 평면 무결성을 쓰지 않는 상태와 NIA0을 선택한 상태는 다르다.
- 규범 수준이 보호마다 다르다. NAS와 RRC의 무결성 보호는 원칙적으로 필수이고, NAS 암호화는 선택적으로 쓸 수 있으나 적용이 권고되며, RRC 암호화와 사용자 평면 암호화·무결성은 선택적으로 쓴다. 따라서 "5G는 모든 메시지를 암호화한다"고 쓰면 틀린다.
- 널 알고리즘(NEA0·NIA0)은 보호를 하지 않는다는 뜻이다. 상용 가입자의 일반 세션에서 보호 없음으로 협상되면 보호 효과가 없다. 일반 세션의 암호화를 보장하려는 운영자는 NEA0을 허용 목록에서 제외하거나 우선순위를 조정할 수 있다(이는 구현 의무와 별개의 운영 구성이다)([4. 보안 관점](#4-보안-관점-security-relevance)).
- 키는 알고리즘 종류와 식별자를 파생 입력으로 쓰므로, 알고리즘이 바뀌면 키도 달라진다([5G Key Hierarchy 3.2 K_AMF와 NAS 키](key-hierarchy.md#32-k_amf와-nas-키)).

### 3.2 NAS 보안 모드 절차

NAS 보안 모드 절차(NAS Security Mode Command)는 AMF가 시작해 단말과 NAS 보호 알고리즘을 정하고 보호를 켜는 절차다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말 UE
    participant A as AMF
    U->>A: 등록 요청 (단말 보안 능력 포함)
    Note over A: 인증 성공 후 K_AMF 확보, 우선순위 목록에서 알고리즘 선택
    A->>U: 보안 모드 명령 (선택 알고리즘, 단말 보안 능력 되돌려 보냄, 무결성 보호)
    Note over U: 키 파생, 무결성 값 확인, 되돌려 온 보안 능력이 보낸 값과 같은지 확인
    U-->>A: 보안 모드 완료 (무결성 보호 + 암호화)
    Note over U,A: 이후 NAS 메시지는 선택한 알고리즘으로 보호
```

텍스트 설명: 단말은 등록 요청에 자신이 지원하는 보안 알고리즘 목록(단말 보안 능력(UE Security Capabilities))을 담아 보낸다. 인증이 끝난 AMF는 자신이 가진 알고리즘 우선순위 목록(Algorithm Priority List)과 단말 능력을 비교해 알고리즘을 고르고, 보안 모드 명령(Security Mode Command)으로 이를 알린다. 이 명령에는 단말이 보낸 보안 능력이 그대로 되돌려져 들어 있고, 새 NAS 무결성 키로 무결성 보호가 걸려 있다. 단말은 키를 만들어 무결성 값을 검증하고 되돌려 온 능력이 자신이 보낸 값과 같은지 확인한 뒤, 무결성 보호와 암호화가 걸린 완료 메시지로 답한다. 이후 NAS 메시지는 선택한 알고리즘으로 보호된다. 이 그림은 설명용 모델이며 실제 메시지 구성은 *3GPP TS 24.501*과 *3GPP TS 33.501*의 절차에 따른다.

- **알고리즘 선택 주체는 AMF다.** AMF는 단말이 지원하는 알고리즘 중 자신의 우선순위 목록에서 가장 높은 것을 고른다. 우선순위는 사업자가 구성한다.
- 보안 모드 명령은 암호화되지 않고 무결성만 보호되어 있다. 단말이 아직 키와 알고리즘을 확정하기 전에 보내는 메시지이기 때문이다. 단말이 무결성 값을 확인하고 나서야 이후 메시지에 암호화가 적용된다.
- 보안 모드 절차는 처음 인증 후뿐 아니라 키나 알고리즘을 바꿀 때도 쓰인다.

### 3.3 협상과 낮춤 방지

협상 단계에서는 보호가 아직 시작되지 않았으므로, 중간 공격자(Man-in-the-Middle Attacker)가 단말의 보안 능력 목록을 바꿔 약한 알고리즘만 남기려 할 수 있다(Bidding Down). 5G는 이를 이렇게 막는다.

- 단말이 처음 보낸 보안 능력은 보호 전에 오가지만, AMF는 이를 되돌려 **무결성 보호가 걸린 보안 모드 명령에 담는다.**
- 단말은 되돌려 받은 값이 자신이 보낸 값과 같은지 확인한다. 중간에서 바뀌었다면 값이 달라져 이를 알아챌 수 있다.
- 인증이 성공해 NAS 무결성 키가 만들어진 뒤의 메시지이므로, 인증을 거치지 않은 공격자는 이 무결성 값을 만들 수 없다.

- 이 방지는 **능력 목록의 변조**를 잡는 장치다. AMF 자신이 약한 알고리즘을 우선하도록 구성되어 있거나 허용 목록(Allowlist)에 널 알고리즘이 들어 있으면 협상 자체가 약한 결과를 낼 수 있다. 이는 운영 구성의 문제다.
- ABBA(Anti-Bidding down Between Architectures)는 5G 시스템 보안 기능의 낮춤 공격(Bidding-down Attack)을 막기 위한 파라미터로, 단말과 망이 K_AMF 파생 입력으로 쓰고 NAS 인증·보안 모드 절차로 전달한다. 5G와 4G 사이의 구조 간 낮춤 방지와 향후 추가될 보안 기능의 낮춤 방지를 함께 고려한 값이다([5G Key Hierarchy 3.2](key-hierarchy.md#32-k_amf와-nas-키)). 관련 위협은 [02-07 NAS Security Downgrade](../security-risks/02-auth-nas/02-07-NAS_Security_Downgrade.md)에서 다룬다.

### 3.4 접속 계층 보안 모드 절차

기지국과 단말 사이에서도 비슷한 절차를 수행한다. 기지국이 시작한다.

- AMF가 기지국에 단말의 보안 능력을 전달하면, 기지국이 단말이 지원하는 알고리즘과 자신의 알고리즘 우선순위 목록을 비교해 RRC와 사용자 평면 알고리즘을 정한다. K_gNB는 알고리즘 선택의 입력이 아니라, 선택된 알고리즘에 쓸 접속 계층 키를 파생하는 기반이다.
- RRC 보안 모드 명령과 완료 메시지는 모두 무결성 보호만 적용되고 암호화되지 않는다. 이후 RRC 메시지부터 암호화와 무결성 보호가 적용된다. NAS 보안 모드의 완료 메시지가 암호화되는 것과 다르다.
- 암호화 시작 시점: 기지국은 RRC 보안 모드 명령을 보낸 뒤 하향 RRC 암호화를 시작하고, 단말은 명령의 무결성을 검증한 뒤 하향 복호화를 시작한다. 단말은 완료 메시지를 보낸 뒤 상향 암호화를 시작하고, 기지국은 완료 메시지를 수신·검증한 뒤 상향 복호화를 시작한다. NAS는 AMF가 NAS 보안 모드 완료를 수신·검증한 뒤 하향 암호화를 시작한다.
- 사용자 평면 보호는 이 절차가 아니라 사용자 평면 정책에 따라 DRB 추가 절차(DRB Addition Procedure)의 RRC 재설정(RRC Reconfiguration)으로 DRB별로 활성화된다. 사용자 평면 알고리즘은 이 절차에서 협상된다([3.5 사용자 평면 보호](#35-사용자-평면-보호)).
- 보호는 PDCP 계층에서 적용된다. 단말과 기지국은 각각 접속 계층 키로 암호화와 무결성 값을 처리한다.

### 3.5 사용자 평면 보호

사용자 데이터의 암호화와 무결성은 세션 단위의 정책으로 정해진다.

| 정책 값 | 의미 | 기지국 동작 |
|---------|------|-------------|
| 필수(Required) | 이 보호를 반드시 적용해야 한다 | 적용한다. 적용할 수 없으면 해당 세션의 사용자 평면 자원 설정(PDU Session Resource Setup)을 거부하고 거부 원인(Cause Value)을 SMF에 알린다 |
| 선호(Preferred) | 가능하면 적용한다 | 적용 여부가 고정되지 않는다. 특히 핸드오버 뒤 사용자 평면 무결성 활성화 상태가 바뀔 수 있다. 규격은 선택 기준을 수치로 정하지 않는다 |
| 불필요(Not Needed) | 적용하지 않아도 된다 | SMF 정책을 임의로 바꾸지 않고 적용하지 않는다(단말이 요청해도 켜는 것은 아니다) |

- 정책은 SMF가 PDU 세션 단위로 정해 기지국에 알리고, 실제 활성화는 기지국이 DRB별로 한다. 선호로 둔 경우 활성화 여부가 상황에 따라(예: 핸드오버 뒤) 바뀔 수 있다.
- 암호화와 무결성은 각각 별도 정책이다. 암호화만 켜고 무결성은 선호·불필요로 둘 수 있다.
- 단말은 자신이 지원하는 최대 데이터 속도(Maximum Data Rate)까지 사용자 평면 무결성을 지원해야 한다. 그 속도 범위가 단말의 지원 범위다. 5G 코어를 쓰는 ng-eNB 접속에서는 단말이 사용자 평면 무결성 지원을 별도 능력 정보로 표시한다. 세부는 규격에서 확인한다.
- **키 파생(Key Derivation)과 활성화는 다르다.** K_UPint가 만들어졌어도 정책이 선호·불필요이거나 지원이 부족하면 무결성 보호는 켜지지 않는다. 확인할 것은 "정책이 어떻게 설정되어 있고 실제로 켜졌는가"다.
- 사용자 평면 보호는 무선 구간까지이며, 응용 데이터의 종단 간 보호를 대신하지 않는다.

### 3.6 보호 전 구간과 초기 메시지

보호는 보안 모드 절차가 끝난 뒤에 시작되므로 그 이전 구간은 보호되지 않는다.

| 시점 | 보호 상태 | 노출될 수 있는 것 |
|------|-----------|-------------------|
| 시스템 정보(MIB·SIB) 방송 | 일반적인 단말별 접속 계층 보호 없음 | 셀·망 식별과 접속·셀 선택(Cell Selection) 관련 방송 정보 |
| 페이징 | 일반적인 단말별 접속 계층 보호 없음 | 페이징 식별자(5G-S-TMSI)와 페이징 시점·패턴 |
| RRCSetupRequest·RRCSetup | 접속 계층 보안 활성화 전 | 5G-S-TMSI 일부 또는 임의 값, 접속 원인(Establishment Cause), 연결 설정 정보 |
| RRCSetupComplete | 접속 계층 보안 활성화 전. NAS 보호는 별도로 적용될 수 있다 | NAS 등록 요청. 기존 NAS 컨텍스트가 없으면 규격이 허용한 평문 정보 요소(Information Element) |
| 접속 계층 보안 활성화 이후 | RRC 보호 적용(규격이 정한 예외 메시지 제외) | 보호 대상 RRC 메시지 |

- 기존 NAS 보안 컨텍스트가 있으면 단말은 평문으로 허용된 초기 NAS 정보 요소와 함께 전체 초기 NAS 메시지(Initial NAS Message)를 암호화된 NAS 컨테이너에 담아 보낼 수 있다. 초기 메시지가 보호되지 않았거나 AMF가 기존 컨텍스트로 확인·복호화하지 못하면 AMF가 NAS 보안 모드 절차에서 전체 초기 NAS 메시지의 재전송을 요청할 수 있고, 이때 단말은 전체 메시지를 NAS 보안 모드 완료 메시지의 NAS 컨테이너에 담는다. 완료 메시지는 암호화와 무결성 보호가 적용된다(시스템 정보·페이징의 메시지별 예외는 *3GPP TS 38.331*에서 확인한다)([Subscriber Identity & Privacy 3.5 페이징과 초기 NAS 메시지](subscriber-identity-privacy.md#35-페이징과-초기-nas-메시지)).
- 가짜 기지국은 보호 전 구간을 이용한다. 접속 방해, 식별 정보 수집, 협상 방해 등이 이 구간에서 일어나며, 단말이 개별 물리 기지국을 인증 이전에 직접 확인하지 않는다는 구조와 이어진다([False Base Station](../security-risks/01-ue-privacy/01-05-False_Base_Station.md)).
- 보호 전 구간에 담기는 정보를 줄이는 것이 표준과 운영의 공통 방향이다. 어떤 정보가 평문으로 허용되는지는 규격이 정한다.

### 3.7 남는 한계

| 한계 | 왜 남는가 | 영향 | 대응 방향 |
|------|-----------|------|-----------|
| 보호 전 구간 | 키가 생성되기 전 또는 해당 계층의 보안이 활성화되기 전 메시지는 그 계층의 보호를 받을 수 없다. 다만 기존 NAS 컨텍스트가 있으면 접속 계층 보안 활성화 전에도 NAS 보호는 가능하다 | 평문 정보 관찰, 접속 방해 | 초기 메시지 정보 최소화, 가짜 기지국 대응 |
| 널 알고리즘 허용 | NIA0은 신호 무결성에서 규격 예외(미인증 긴급 세션, 유선 접속 게이트웨이(Wireline Access Gateway Function)·5G-RG가 다른 장치를 대신하는 경우)에만 허용되고, NEA0은 구현이 요구되는 무암호화 알고리즘이다. NIA0이 선택되면 재생 방지도 활성화되지 않는다 | 일반 세션에서 보호 없는 협상 | 일반 세션에서 NEA0을 쓰지 않도록 허용 목록·우선순위 구성, NIA0은 긴급 세션 요구가 없는 배포에서 비활성화 |
| 사용자 평면 무결성 미적용 | 정책이 선호·불필요이거나 단말·ng-eNB 접속의 지원 능력 표시가 부족하면 꺼진다. 필수인데 적용할 수 없으면 자원 설정이 거부된다 | 사용자 데이터 변조 가능성 | 세션 정책 점검, 필수 설정 검토 |
| 알고리즘 우선순위 구성 | 우선순위는 사업자가 구성한다 | 약한 알고리즘 우선 선택 | 우선순위·허용 목록 점검 |
| 구간 끝점(Termination Points) | 단말–기지국, 단말–AMF의 보호와 N2·N3 같은 전송 구간 보호는 별개 계층이다 | 전송 구간 보호가 없거나 약하면 그 구간에서 노출·변조 | N2·N3 구간 보호(규격이 보호 요구를 둔다)를 적용 |
| 시그널링 메타데이터 | 메시지 크기, 시점은 암호화해도 남는다 | 활동 패턴 추정 | 메타데이터 최소화 설계 |

- 이 표는 이 지식베이스가 정리한 한계 목록이며 표준의 공식 분류가 아니다.

## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 허용 목록에 NEA0을 일반 세션용으로 남기거나 긴급 세션 요구가 없는데 NIA0을 켜 둔다 | 협상에 따라 보호 없는 연결 | NEA0 허용 목록·우선순위 점검, 긴급 세션 요구가 없는 배포에서 NIA0 비활성화 → [02-07 NAS Security Downgrade](../security-risks/02-auth-nas/02-07-NAS_Security_Downgrade.md) |
| 약한 알고리즘을 우선순위 상위에 둔다 | 필요 이상으로 약한 보호 선택 | 우선순위·허용 목록 점검 |
| 사용자 평면 무결성 정책을 선호·불필요로 두고 켜졌다고 가정한다 | 데이터 변조 방어가 실제로는 꺼짐 | 세션 정책과 실제 활성화 확인 → [03. RAN Security](../security-risks/03-ran-security/README.md) |
| 보안 활성화 전 메시지에 민감 정보를 의존한다(접속 계층과 NAS는 활성화 시점이 다르다) | 보호 전 구간 노출 | 초기 메시지 정보 최소화 |
| 기지국–코어 구간(N2·N3)에 단말–기지국·단말–AMF 보호가 이어진다고 보고 별도 보호를 두지 않는다 | N2·N3 구간에서 노출·변조 | 구간별 전송 보호 적용(규격이 보호 요구를 둔다) → [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md) |
| 장비 설정에서 NAS·AS 보호 기능을 시험 목적으로 끄고 운영에 둔다 | 운영 망에서 보호 약화 | 설정 점검, 장비 보증 → [10-05 5G Security Misconfiguration](../security-risks/10-v2x-supply-chain/10-05-5G_Security_Misconfiguration.md) |
| NAS 보안 모드 거부(Security Mode Reject), RRC 보안 모드 실패(RRC Security Mode Failure), 보안 모드 재전송·타이머 만료를 관측하지 않는다 | 보안 모드 설정 실패와 반복 중단을 놓쳐 협상 조작이나 전송 장애의 징후를 발견하지 못한다 | NAS 거부 원인 값, RRC 실패 발생, 재전송·타이머 만료, 단말 보안 능력 불일치 로그를 함께 분석한다(실패 자체를 공격 증거로 단정하지 않는다) |

- 무선 구간의 일반 위협은 [Wireless & Mobile Network Security](../../security-fundamentals/network-security/wireless-security.md)에서 다룬다.

## 5. 심화 (Advanced)

### 5.1 NAS와 접속 계층 비교

| 비교 항목 | NAS | RRC | 사용자 평면 |
|-----------|-----|-----|-------------|
| 보호 구간 | 단말 – AMF | 단말 – 기지국 | 단말 – 기지국 |
| 시작 절차 | NAS 보안 모드 | RRC 보안 모드 | 정책에 따라 DRB 추가 절차의 RRC 재설정으로 활성화(알고리즘은 RRC 보안 모드에서 협상) |
| 알고리즘 선택 주체 | AMF | 기지국 | 기지국(알고리즘은 RRC 보안 모드에서 협상, 정책은 SMF) |
| 암호화 | 선택적 사용(권고) | 선택적 사용 | 정책에 따름 |
| 무결성 | 원칙적으로 필수 | 원칙적으로 필수 | 선택적 사용(정책과 지원에 따름, NIA0 불가) |
| 보안 모드 명령 | 무결성만 | 무결성만 | 해당 없음 |
| 보안 모드 완료 | 무결성 + 암호화 | 무결성만(암호화 없음) | 해당 없음 |
| 키 | K_NASint, K_NASenc | K_RRCint, K_RRCenc | K_UPint, K_UPenc |
| 키 근원(Key Root) | K_AMF | K_gNB | K_gNB |

### 5.2 비3GPP 접속

비3GPP 접속(N3IWF를 통한 접속)에서는 단말과 N3IWF 사이에 IPsec 보안 연관(SA)을 설정한다. 단말과 AMF가 K_AMF에서 N3IWF용 키(K_N3IWF)를 파생하고, 이 키가 IPsec SA 설정 절차(IKE)에서 키 재료(Keying Material)로 쓰인다. K_N3IWF와 IPsec SA의 키는 같은 것이 아니다. NAS 보호는 단말과 AMF 사이에서 동일하게 적용된다. 세부 절차는 *3GPP TS 33.501*에서 확인한다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | NAS·AS 보호 절차, 알고리즘, 사용자 평면 보호 정책 |
| *3GPP TS 24.501* | NAS 메시지와 보안 모드 절차 |
| *3GPP TS 38.331* | RRC 메시지와 접속 계층 보안 모드 |
| *3GPP TS 38.323* | PDCP 계층의 암호화·무결성 처리 |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [5G Authentication](authentication.md)
- [5G Key Hierarchy](key-hierarchy.md)
- [Subscriber Identity & Privacy](subscriber-identity-privacy.md)
- [Security Risks 02. Authentication & NAS](../security-risks/02-auth-nas/README.md) — 이슈 카탈로그
- [Security Risks 03. RAN Security](../security-risks/03-ran-security/README.md) — 이슈 카탈로그

## 출처

- 3GPP, *TS 33.501*, *TS 24.501*, *TS 38.331*, *TS 38.323*.
- 위 규격의 내용을 한국어로 재구성했고, 2.1의 구간 표, 3.6의 보호 상태 표, 3.7의 한계 목록, 4의 실수·대응 표는 이 지식베이스의 설명 모델이다.
