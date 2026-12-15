# 5G Key Hierarchy (5G 키 계층)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, IETF=Internet Engineering Task Force, RFC=Request for Comments

## 1. 개요 (What)

5G는 인증에 성공하면 **하나의 키에서 용도별 키를 단계적으로 만들어 쓴다.** 이 구조가 키 계층(Key Hierarchy)이다. 가입자의 장기 비밀(Long-term Key) `K`는 USIM과 홈망(Home Network)에만 있고 무선 구간이나 서빙망(Serving Network)으로 나가지 않는다. 인증 결과로 만든 앵커 키(Anchor Key)에서 NAS 보호 키, 기지국용 키, 무선 구간 보호 키가 차례로 파생된다. *3GPP TS 33.501*이 정의하며, 기준판은 *3GPP TS 33.501 V19.7.0 (Release 19)*이다.

건물 마스터키 체계에 비유하면 이렇다. 본사 금고(`K`)의 열쇠는 밖으로 나가지 않고, 거기서 만든 층별 열쇠를 각 층 관리자(AMF, 기지국)에게 나눠 준다. 층별 열쇠로 아래층 열쇠는 만들 수 있지만, 아래층 열쇠로 위층 열쇠를 거꾸로 만들 수는 없다. 한 층의 열쇠가 새어도 다른 층과 본사 금고는 직접 위험하지 않다.

| 질문 | 이 문서에서 |
|------|-----------|
| 키는 어떤 순서로 만들어지는가? | [2.1 계층 한눈에 보기](#21-계층-한눈에-보기) |
| 왜 한 키를 쓰지 않고 계층으로 나누는가? | [2.2 계층을 두는 이유](#22-계층을-두는-이유) |
| 앵커 키는 어떻게 만들어지는가? | [3.1 앵커 키 K_AUSF·K_SEAF](#31-앵커-키-k_ausfk_seaf) |
| NAS 키는 어떻게 만들어지는가? | [3.2 K_AMF와 NAS 키](#32-k_amf와-nas-키) |
| 기지국 키와 무선 구간 키는? | [3.3 K_gNB와 접속 계층(Access Stratum) 키](#33-k_gnb와-접속-계층-키) |
| 어느 노드가 어떤 키를 갖는가? | [3.4 키를 갖는 곳](#34-키를-갖는-곳) |
| 이동하거나 핸드오버하면 키는? | [3.5 이동 시 키 연쇄](#35-이동-시-키-연쇄) |
| 키는 언제 새로 만들어지는가? | [3.6 키가 새로 만들어지는 때](#36-키가-새로-만들어지는-때) |
| 키가 노출되면 어디까지 영향이 가는가? | [3.7 노출 영향 범위](#37-노출-영향-범위) |

- 이 문서는 키가 **어떻게 만들어지고 어디에 있는가**를 다룬다. 그 키로 NAS와 무선 구간을 어떻게 보호하는지는 [NAS & Access Stratum Security](nas-access-stratum-security.md)에서 다룬다. 인증 절차는 [5G Authentication](authentication.md)에 있다.
- 키 파생(Key Derivation) 함수와 키 관리의 일반 원리는 [Hashing & MAC](../../security-fundamentals/cryptography/hashing-mac.md)와 [Key Management](../../security-fundamentals/cryptography/key-management.md)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 계층 한눈에 보기

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    subgraph USIMHOME["USIM · 홈망"]
        K["K<br>장기 키"] --> CKIK["CK, IK"]
        CKIK --> KAUSF["K_AUSF"]
    end
    subgraph SERVING["서빙망"]
        KAUSF --> KSEAF["K_SEAF"]
        KSEAF --> KAMF["K_AMF"]
        KAMF --> NAS["K_NASint<br>K_NASenc"]
        KAMF --> KGNB["K_gNB"]
    end
    subgraph RAN["기지국"]
        KGNB --> AS["K_RRCint, K_RRCenc<br>K_UPint, K_UPenc"]
    end
```

텍스트 설명: 장기 키(Long-term Key) `K`에서 인증 계산으로 CK와 IK가 나오고, 여기서 홈망 앵커 키 K_AUSF가 파생된다. K_AUSF에서 서빙망 앵커 키 K_SEAF가 파생되어 서빙망으로 전달되고, 서빙망의 AMF가 K_SEAF에서 K_AMF를 파생한다. K_AMF에서 NAS 보호 키(무결성(Integrity)·암호화)와 기지국용 K_gNB가 나뉘고, 기지국은 K_gNB에서 RRC와 사용자 평면(User Plane) 보호 키를 파생한다. 단말도 같은 계산으로 같은 키를 만든다. 이 그림은 5G-AKA 기준의 설명용 모델이다. EAP-AKA'에서는 K_AUSF의 입력이 다르다.

| 키 | 파생 원천 | 쓰임 |
|----|-----------|------|
| `K` | (USIM과 홈망 가입자 저장소에 저장) | 인증 계산의 근원. 파생 체인의 시작 |
| CK, IK | `K`와 RAND | 인증 계산의 산출물. 앵커 키 파생의 입력 |
| K_AUSF | CK와 IK(5G-AKA) 또는 CK'·IK'로 만든 EAP 확장 마스터 세션 키(EAP-AKA') | 홈망의 앵커 키 |
| K_SEAF | K_AUSF | 서빙망의 앵커 키 |
| K_AMF | K_SEAF | AMF가 NAS와 기지국 키를 만드는 근원 |
| K_NASint, K_NASenc | K_AMF | 단말–AMF 사이 NAS 메시지의 무결성(Integrity)·암호화 |
| K_gNB | K_AMF | 기지국이 무선 구간 키를 만드는 근원 |
| K_RRCint, K_RRCenc | K_gNB | RRC 시그널링의 무결성·암호화 |
| K_UPint, K_UPenc | K_gNB | 사용자 평면 데이터의 무결성·암호화 |

- 이름 끝의 int는 무결성(Integrity), enc는 암호화(Encryption)를 뜻한다.

### 2.2 계층을 두는 이유

- **키 분리(Key Separation)**: 같은 `K`에서 용도별로 서로 다른 키가 나오므로 한 용도의 키가 다른 용도를 해치지 않는다. 키마다 파생 입력(용도 구분 값(FC:Function Code))이 달라 서로 다른 값이 된다.
- **노출 범위 제한**: 파생은 한 방향이다. 하위 키에서 상위 키를 알아낼 수 없도록 설계되어, 기지국에 있는 키가 유출되어도 장기 키나 앵커 키가 직접 드러나지 않는다.
- **홈망 통제(Home Network Control) 유지**: 홈망의 앵커 키(K_AUSF)는 홈망에 남고 서빙망에는 파생 키(K_SEAF)만 전달된다. 서빙망이 장기 키나 홈망 앵커 키를 얻을 필요가 없다.
- **재도출 단위의 분리**: 이동·핸드오버 때 기지국 쪽 키만 새로 만들거나 AMF가 바뀔 때 AMF 이하 키만 새로 만들 수 있어, 매번 `K` 기반 인증을 반복하지 않아도 된다.
- 이 구조는 4G의 키 계층을 확장한 것이다. 4G는 홈망 인증 뒤 단말과 MME 사이의 앵커 키(K_ASME)로 내려갔고, 5G는 홈망 앵커 키(K_AUSF)와 서빙망 앵커 키(K_SEAF)를 두어 홈망 쪽 근원이 한 단계 더 분리되어 있다.

## 3. 상세 (Details)

### 3.1 앵커 키 K_AUSF·K_SEAF

- **K_AUSF**: 인증이 성공하면 단말(ME)과 홈망이 각각 만든다. 홈망에서는 5G-AKA의 경우 ARPF가 만들어 AUSF에 제공하고, EAP-AKA'의 경우 AUSF가 만든다. 5G-AKA에서는 CK‖IK를 입력 키(Input Key)로, 서빙망 이름과 SQN⊕AK를 입력 파라미터(Input Parameter)로 파생한다. EAP-AKA'에서는 단말(ME)과 AUSF가 CK'·IK'로 EAP 확장 마스터 세션 키(EMSK)를 도출하고, EMSK의 최상위 256비트를 K_AUSF로 쓴다. K_AUSF는 홈망 AUSF와 단말에 있으며 서빙망에 전달되지 않는다.
- **K_SEAF**: K_AUSF와 서빙망 이름에서 파생한다. AUSF가 인증 성공을 확인한 뒤 SEAF에 전달하므로 서빙망은 인증이 성공했을 때만 이 키를 받는다([5G Authentication 3.3 두 단계 응답 확인과 홈망 통제](authentication.md#33-두-단계-응답-확인과-홈망-통제)).
- 서빙망 이름이 입력에 들어 있으므로 같은 인증 결과라도 서빙망이 다르면 키가 달라진다.
- K_AUSF는 홈망이 단말에 보내는 정보의 무결성 값을 만드는 데 쓰인다. 예로 로밍 중 서빙망 선택 정보 보호(Steering of Roaming)와 단말 파라미터 갱신 보호(UE Parameters Update)가 있다. 각각 K_AUSF를 입력으로 하는 별도 MAC 계산을 쓴다.

### 3.2 K_AMF와 NAS 키

- **K_AMF**: SEAF(AMF)가 K_SEAF에서 파생한다. 입력에 영구 식별자(SUPI)와 구조 다운그레이드(Bidding Down Between Architectures)를 막기 위한 값(ABBA)이 들어간다.
- **NAS 키**: K_AMF에서 NAS 무결성 키(K_NASint)와 암호화 키(K_NASenc)를 만든다. 파생 입력에 알고리즘 종류(Algorithm Type Distinguisher)와 식별자가 들어가므로, 협상된 알고리즘마다 다른 키가 나온다.
- 키 식별자(ngKSI)는 단말과 AMF가 보유한 NAS 보안 컨텍스트(NAS Security Context)의 키 세트(Key Set)를 가리키는 식별자다. 키 세트가 인증으로 만든 것(native)인지 다른 체계에서 매핑된 것(mapped)인지를 나타내는 유형과 키 세트를 구별하는 값으로 이루어진다. 두 쪽이 같은 키를 실제로 갖고 있음을 검증하는 값은 아니다.
- NAS 키는 AMF와 단말에만 있다. 이 키를 쓰는 보안 모드 절차(Security Mode Command Procedure)와 알고리즘 협상(Algorithm Negotiation)은 [NAS & Access Stratum Security](nas-access-stratum-security.md)에서 다룬다.

### 3.3 K_gNB와 접속 계층 키

- **K_gNB**: 256비트 K_AMF를 입력 키로, 상향 NAS 카운터(COUNT)와 접속 유형 구분 값(Access Type Distinguisher)을 입력 파라미터로 파생한다. 3GPP 접속의 K_gNB에는 3GPP 접속에 해당하는 구분 값이 쓰이고, 비3GPP 접속용 키(K_N3IWF 등)는 다른 구분 값을 쓴다. 상향 NAS COUNT(Uplink NAS COUNT)는 키 설정 절차가 정한 NAS 메시지의 값(예: NAS 보안 모드를 수행했다면 가장 최근 보안 모드 완료(Security Mode Complete) 메시지의 값)이다. AMF가 이 키를 기지국에 전달하고, 기지국은 이를 받아 무선 구간 보호 키를 만든다.
- **접속 계층 키**: 기지국이 K_gNB에서 RRC 무결성·암호화 키(K_RRCint, K_RRCenc)와 사용자 평면 무결성·암호화 키(K_UPint, K_UPenc)를 파생한다. 단말도 같은 계산으로 같은 키를 얻는다.
- 사용자 평면 무결성 키(K_UPint)가 실제로 쓰이는지는 세션별 보안 정책(Security Policy)에 달려 있다. 키가 파생된다고 해서 항상 그 보호가 켜지는 것은 아니다([5G Security Architecture 5.1 표준의 요구와 실제 적용](5g-security-architecture.md#51-표준의-요구와-실제-적용)).
- 기지국이 CU와 DU로 나뉜 구조에서는 접속 계층 키를 만들고 쓰는 곳이 구성에 따라 달라질 수 있다. 이 문서는 키의 계층을 설명하며 분리 구조의 배치는 다루지 않는다.

### 3.4 키를 갖는 곳

키를 **만드는 주체**, **전달받는 주체**, **저장하는 주체**는 다를 수 있다. 아래 표에서 "생성"은 계산하는 주체, "저장·보유"는 가지고 있는 주체를 뜻한다.

| 키 | USIM | 단말 장비(ME) | 홈망 | 서빙망 AMF | NG-RAN |
|----|------|---------------|------|-----------|--------|
| `K` | 저장 | 없음 | ARPF의 보안 환경(Secure Environment)에 저장 | 없음 | 없음 |
| CK, IK | 생성 후 ME에 전달 | 수신·사용(중간 키 재료) | ARPF가 인증 처리에 사용 | 없음 | 없음 |
| CK', IK'(EAP-AKA') | 해당 없음 | 생성·사용 | ARPF가 생성해 AUSF에 전달 | 없음 | 없음 |
| K_AUSF | 5G 파라미터 저장(USIM:Storage of 5G Parameters)을 지원하면 저장 | 생성 | 5G-AKA는 ARPF가 생성해 AUSF에 제공, EAP-AKA'는 AUSF가 생성. AUSF는 저장할 수 있다 | 없음 | 없음 |
| K_SEAF | 5G 파라미터 저장을 지원하면 저장 | 생성 | AUSF가 생성해 SEAF에 전달. 전달 뒤 AUSF의 보유 여부는 이 모델에서 규정하지 않는다 | SEAF가 수신하고 K_AMF 생성 뒤 삭제 | 없음 |
| K_AMF | 5G 파라미터 저장을 지원하면 저장 | 생성 | 없음 | SEAF가 생성해 AMF에 제공, AMF 보유 | 없음 |
| K_NASint, K_NASenc | 저장 대상에서 제외 | 생성·보유 | 없음 | 생성·보유 | 없음 |
| K_gNB | 없음 | 생성·보유 | 없음 | 생성해 NG-RAN에 전달, 보안 컨텍스트는 이동성·연결 상태에 필요한 만큼 관리 | 수신·보유 |
| NH | 없음 | 생성·보유 | 없음 | 생성·보유, NG-RAN에 전달 | 수신·보유 |
| K_RRCint, K_RRCenc | 없음 | 생성·보유 | 없음 | 생성하지 않음 | 생성·보유 |
| K_UPint, K_UPenc | 없음 | 생성·보유 | 없음 | 생성하지 않음 | 생성·보유 |
| K_N3IWF(비3GPP 접속) | 없음 | 생성·보유 | 없음 | 생성해 N3IWF에 전달 | NG-RAN이 아니라 N3IWF가 수신 |

- 이 표는 *3GPP TS 33.501*의 논리적 키 생성·전달·보유 관계를 기준으로 한 설명 모델이다. "5G 파라미터 저장 지원"은 USIM의 기능 조건이며, 지원하더라도 키를 **생성하는 주체**는 ME다. 저장 위치만 USIM과 ME 비휘발성 메모리 사이에서 달라진다. 실제 장비 내부의 저장소와 보안 실행 환경은 구현에 따라 다르다.
- USIM은 장기 키 `K`로 CK·IK 등 인증 키 재료를 만들어 ME에 넘긴다. ME는 인증 방식에 따라 K_AUSF를 만들고 이어서 K_SEAF, K_AMF, 이후 키를 만든다. USIM이 5G 파라미터 저장을 지원하면 K_AUSF, K_SEAF, K_AMF 등을 USIM에 저장할 수 있고, 지원하지 않으면 ME의 비휘발성 메모리에 저장한다. NAS 무결성·암호화 키는 USIM에 저장하는 5G NAS 보안 컨텍스트에서 제외되며, 저장된 K_AMF를 복원하면 ME가 NAS 키를 다시 파생한다.
- K_AMF는 논리적으로 SEAF가 만들고 AMF에 제공한다. SEAF는 AMF와 같은 위치에 배치되므로 "AMF가 만든다"고 단순화해 쓰기도 하지만, 기능 구분은 SEAF가 K_AMF를 만드는 것이다.
- 홈망 칸의 CK·IK는 5G-AKA에서 AUSF가 받는 값이 아니다. 5G-AKA에서는 ARPF가 K_AUSF를 만들어 AUSF에 주고, EAP-AKA'에서는 CK'·IK'를 AUSF에 전달해 AUSF가 K_AUSF를 만든다.
- NG-RAN 칸은 논리적 기지국(gNB·ng-eNB)을 기준으로 한다. CU와 DU로 나뉜 구조에서 어느 장치가 어떤 키를 갖는지는 논리적 기능 분할(CU-CP는 RRC, CU-UP는 사용자 평면 PDCP)에 따라 관련 위치가 달라질 수 있으나, 제조사 구현의 내부 키 저장 방식까지 규정하는 것은 아니다. 이 문서는 분리 구조 내부의 키 배치를 다루지 않는다.

다음 값은 키가 아니라 키 파생·식별에 쓰이는 파라미터다.

| 항목 | 성격 | 쓰임 |
|------|------|------|
| ABBA | 보안 파라미터 | K_AMF 파생 입력, 낮춤 방지(Bidding-down Prevention) |
| ngKSI | 키 세트 식별자(Key Set Identifier) | K_AMF와 보안 컨텍스트를 식별 |
| SUPI | 가입자 식별자 | K_AMF 파생 입력 |
| NCC | 카운터 | NH 체인 위치를 맞춤 |

### 3.5 이동 시 키 연쇄

단말이 움직이거나 상태가 바뀌면 접속하는 기지국과 AMF, 그리고 쓰는 키가 바뀐다. 아래는 상황별 키 처리다. "생성"과 "실제 사용 시작"은 다른 단계일 수 있다.

| 상황 | 키 처리 | 의도 |
|------|---------|------|
| 기지국 사이 핸드오버(Xn) | 소스 기지국이 현재 K_gNB 또는 NH, 타깃 셀 정보로 타깃용 키(K_NG-RAN*)를 만들어 타깃 기지국에 전달한다. 단말도 같은 파생을 한다 | 수평 파생(Horizontal Key Derivation)은 현재 K_gNB 기반이라 소스 기지국이 새 키를 계산한다. NH를 쓰는 수직 파생(Vertical Key Derivation)이어도 소스 기지국이 NH를 알고 직접 계산하므로 Xn에서는 소스 기지국이 타깃 키를 안다. 키 분리는 후속 NH가 전달된 뒤, 표준 설명으로는 두 번의 핸드오버 이후에 이뤄진다 |
| 기지국 사이 핸드오버(N2, AMF 경유) | AMF가 새 NH와 NCC를 만들어 타깃 쪽에 전달하고, 타깃 기지국과 단말이 NH로 K_NG-RAN*를 파생한다 | 소스 기지국은 새 NH를 받지 않으므로 타깃 키를 직접 계산하지 못하도록 설계되어 있다 |
| 다음 홉 키(NH) 체인 | AMF와 단말은 K_AMF를 기반으로 초기 K_gNB(NCC 0)와 최초 NH(NCC 1)를 만든다. 초기 접속 때 AMF는 NH를 기지국에 내려보내지 않고, 이후 핸드오버 절차에 따라 새 NH와 NCC를 NG-RAN에 전달한다 | NCC로 단말과 NG-RAN이 NH 체인의 위치를 맞추고, 이전 기지국이 후속 키를 계산할 수 있는 범위를 제한한다. NCC는 키가 아니라 체인 상태를 맞추는 값이다 |
| AMF 변경(이동 중 등록 갱신(Mobility Registration Update)) | source AMF가 로컬 정책에 따라 기존 5G 보안 컨텍스트를 전달하거나, 현재 K_AMF에서 수평 파생한 새 K_AMF'를 전달한다. 수평 파생에는 등록 요청의 상향 NAS COUNT가 쓰이고 새 ngKSI는 기존 키 세트의 유형·값을 유지한다. target AMF는 받은 키를 쓸지 재인증할지 정책에 따라 정한다 | 기존 보안 컨텍스트를 이어 쓰거나 새 키로 갱신한다. 새 NAS 키는 NAS 보안 모드 절차로 활성화한다 |
| 재인증 | 새 1차 인증이 성공하면 새 K_AUSF, K_SEAF, K_AMF와 NAS 키를 만든다. NAS 키는 NAS 보안 모드 절차로 활성화하고, 접속 계층 키는 AMF가 시작하는 재키잉(AS 보안 모드 또는 온더플라이 키 변경(Key Change on-the-fly))으로 새 K_gNB와 하위 키로 바꾼다 | 새 인증 결과로 키 계층을 갱신한다. 키가 만들어지는 시점과 실제로 쓰이기 시작하는 시점은 다르다 |
| 4G와의 이동 | 5GS→EPS는 K_AMF에서 K_ASME'를, EPS→5GS는 K_ASME에서 K_AMF'를 파생한다. 입력은 유휴 모드 이동(Idle Mode Mobility)은 NAS COUNT, 핸드오버는 5GS→EPS가 하향 NAS COUNT(Downlink NAS COUNT), EPS→5GS가 NH다. 만들어진 컨텍스트는 mapped로 구분한다 | 서로 다른 시스템의 보안 컨텍스트를 규격이 정한 방식으로 연결한다. native와 mapped는 키 식별자의 유형으로 구분하며, 이동 뒤에도 기존 native 컨텍스트가 남아 있으면 다시 활성화될 수 있다 |
| CM-IDLE → CM-CONNECTED | CM-IDLE로 갈 때 단말과 기지국은 무선 베어러(Radio Bearer)와 접속 계층 보안 컨텍스트를 삭제하고 NAS 보안 컨텍스트는 유지한다. 연결로 돌아올 때 K_AMF와 해당 절차의 상향 NAS COUNT로 새 K_gNB를 만들어 접속 계층 키를 다시 만든다 | NAS 컨텍스트는 이어 쓰되 새 무선 접속의 접속 계층 키를 새로 설정한다 |
| RRC_INACTIVE → RRC_CONNECTED | 단말과 마지막 서빙 기지국(Last Serving gNB)이 접속 계층 보안 컨텍스트를 유지한다. 다른 기지국으로 재개하면 소스 기지국이 단말 컨텍스트(UE Context)를 검증하고 NH/NCC 또는 기존 K_gNB로 새 K_NG-RAN*를 만들어 타깃에 제공한다 | 연결을 완전히 끊지 않고 접속 계층 보안 컨텍스트를 이어 간다 |
| 같은 AMF에서 보안 컨텍스트 갱신 | 사업자 정책이나 NAS COUNT 상태에 따라 기존 K_AMF 유지, 수평 K_AMF 파생, 재인증 중 하나를 쓴다. 새 NAS 키는 NAS 보안 모드 절차로 활성화한다 | COUNT 재사용을 막고 장기 컨텍스트의 키를 갱신한다 |
| 접속 계층 키 갱신 | COUNT 재사용을 막으려는 키 리프레시(기지국이 시작)와 새 보안 컨텍스트를 활성화하려는 키 재키잉(AMF가 시작)은 구분한다 | 기존 키의 사용 한계를 관리하고 새 컨텍스트를 안전하게 활성화한다 |

- 같은 기지국 안(gNB-CU 내부) 핸드오버에서는 정책에 따라 기존 K_gNB를 유지할 수도 있다. 이 표는 이동 절차마다의 수식과 입력을 풀지 않는다. 세부는 *3GPP TS 33.501 V19.7.0 (Release 19)*에서 확인한다.
- 4G와 5G 사이의 보안 컨텍스트 매핑은 구성에 따라 임의로 달라지는 것이 아니라 규격이 정의한다. 달라지는 것은 이동 시나리오(유휴 모드 이동인지 핸드오버인지), N26 인터페이스 지원 여부, 기존 native 컨텍스트의 존재 여부 같은 조건이다. 이 문서는 매핑 관계의 개념만 다룬다.
### 3.6 키가 새로 만들어지는 때

키에는 **생성(계산), 전달, 활성화(실제 보호에 적용), 기존 키 유지·재사용**이 있다. 키가 만들어졌다고 해서 그 순간 NAS나 무선 구간 보호에 쓰이는 것은 아니다.

| 때 | 새로 만들어지는 키 |
|----|-------------------|
| 성공한 1차 인증 | K_AUSF, K_SEAF, K_AMF를 새로 만든다. K_AMF에서 NAS 키와 접속 계층 키를 파생할 수 있고, NAS 키는 NAS 보안 모드 절차로, 접속 계층 키는 AS 보안 모드 또는 온더플라이 키 변경으로 각각 활성화한다. 비3GPP 접속이면 K_N3IWF도 K_AMF에서 파생한다 |
| NAS 보안 모드 절차 | 새 K_AMF에서 파생한 NAS 키 또는 기존 보안 컨텍스트의 NAS 키를 활성화한다. 이 절차가 항상 NAS 키를 새로 만드는 것은 아니다 |
| 초기 3GPP 무선 보안 설정 | K_AMF와 해당 절차의 상향 NAS COUNT로 초기 K_gNB를 파생한다. AMF가 기지국에 전달하고 기지국과 단말이 RRC·사용자 평면 키를 파생한다. 사용자 평면 보호는 별도 활성화 절차를 따른다 |
| 핸드오버 | Xn, N2, 같은 gNB-CU 안 이동 조건에 따라 K_NG-RAN*를 새로 파생하거나 기존 K_gNB를 유지한다 |
| CM-IDLE → CM-CONNECTED | 기존 NAS 보안 컨텍스트를 쓰고 새 초기 K_gNB를 파생해 접속 계층 보안 컨텍스트를 설정한다 |
| RRC_INACTIVE → RRC_CONNECTED | 저장된 접속 계층 보안 컨텍스트의 K_gNB 또는 NH에서 타깃용 K_NG-RAN*를 파생한다 |
| AMF 변경 | 기존 K_AMF를 전달하거나 정책에 따라 K_AMF'를 수평 파생한다. target AMF가 재인증하면 새 K_AMF가 생긴다 |
| 재인증 | 새 K_AUSF, K_SEAF, K_AMF를 만들고 NAS 키와 접속 계층 키를 순차적으로 재파생·활성화한다. 접속 계층 보안 컨텍스트가 있을 때 AMF가 재키잉을 시작한다 |
| NAS 키 갱신 | NAS COUNT가 한계에 가까워지거나 사업자 정책상 필요할 때 1차 인증 또는 수평 K_AMF 파생으로 새 K_AMF와 NAS 키를 만들고 NAS 보안 모드 절차로 활성화한다 |
| 접속 계층 키 리프레시 | PDCP COUNT 재사용을 막으려고 기지국이 시작해 K_gNB와 하위 키를 갱신한다 |
| 접속 계층 키 재키잉 | 현재와 다른 접속 계층 보안 컨텍스트를 활성화하려고 AMF가 시작해 새 K_gNB와 하위 키를 재파생·활성화한다 |
| 비3GPP 접속 설정 | 현재 K_AMF에서 K_N3IWF를 파생해 IPsec SA 설정에 쓴다. K_AMF가 바뀌면 새 K_N3IWF를 파생한다 |
| 5GS ↔ EPS 이동 | 이동 방향과 절차에 따라 K_AMF에서 K_ASME'를, 또는 K_ASME에서 K_AMF'를 파생한다. 매핑된 컨텍스트는 native와 구분한다 |
| 저장된 NAS 컨텍스트 복원 | 저장된 K_AMF에서 NAS 키를 다시 파생한다. 새 인증이 아니며 새 K_AMF를 만들지 않는다 |

- 키의 생성·전달·활성화 시점은 인증, NAS 보안 설정, 접속 계층 보안 설정, 핸드오버, 상태 전환 절차마다 다르다. NAS COUNT는 NAS 키·접속 계층 키 파생의 신선도 입력이며 NAS 보호의 재생 방지(Replay Protection)에 쓰이고, PDCP COUNT는 접속 계층 보호에서, NCC는 NH 체인 관리에 쓰인다. 이 표는 주요 사건을 개념적으로 정리한 것이며 세부 조건과 입력은 *3GPP TS 33.501 V19.7.0 (Release 19)*의 해당 절차를 따른다.
- NAS COUNT는 NAS 암호화·무결성 보호 계산의 입력이라, 같은 키를 쓰더라도 COUNT가 다르면 보호 값이 달라진다. 수신 측은 같은 보안 컨텍스트에서 이미 받아들인 NAS COUNT를 다시 받아들이지 않도록 재생 방지를 한다. 이는 프로토콜 수준의 메시지 재전송 처리와 구분해야 한다.
### 3.7 노출 영향 범위

하위 키를 **파생할 수 있다**는 사실과, 키가 노출된 공격자가 실제로 **재현할 수 있다**는 것은 다르다. 재현에는 각 단계의 파생 입력(식별자, 알고리즘 식별자(Algorithm Identity), COUNT, 접속 유형 등), 파생 당시의 보안 컨텍스트, 그 키가 아직 유효한지가 필요하다. 이 입력들은 대체로 비밀키가 아닌 식별자·프로토콜 상태 값이지만, SUPI처럼 개인정보인 값이 있어 모두 공개 값이라고 보면 안 된다.

| 노출된 키 | 이 키에서 파생·생성될 수 있는 키 또는 직접 영향 | 역산으로 알아낼 수 없는 상위 키 |
|-----------|-----------|-----------------------------|
| `K` | RAND와 AKA 입력이 주어지면 CK·IK 등 인증 키 재생성이 가능하다. 가입자 사칭과 인증 키 계층 전체에 광범위한 영향 | 이 키 계층의 상위 키 없음 |
| CK·IK | 5G-AKA의 K_AUSF 파생. EAP-AKA'에서는 CK'·IK' 파생 뒤 EMSK와 K_AUSF 생성 | `K` |
| K_AUSF | 서빙망 이름으로 K_SEAF를 파생한다. SUPI·ABBA 등 후속 입력을 확보하면 같은 인증에 속한 K_AMF와 하위 키를 파생할 수 있다. 서빙망 이름이 입력이므로 서빙망별로 묶여 있다. 홈망 제어 정보 보호 값(SoR·UPU 등)에도 영향 | `K`, CK·IK |
| K_SEAF | SUPI·ABBA로 K_AMF를 파생할 수 있다. K_SEAF는 K_AMF 생성 뒤 SEAF가 삭제해야 하는 키라서 보유 기간이 짧다 | K_AUSF, `K`, CK·IK |
| K_AMF | NAS 키, K_gNB, NH, K_N3IWF와 이동성 절차의 K_AMF'를 파생할 수 있다(각 절차의 COUNT·알고리즘 식별자·접속 유형 등 입력 필요). 이미 활성인 키뿐 아니라 그 K_AMF를 쓰는 동안 앞으로 파생되는 키도 영향을 받는다 | K_SEAF, K_AUSF, `K`, CK·IK |
| K_NASenc | 해당 NAS 암호화 컨텍스트의 기밀성(Confidentiality) 침해. 암호문과 필요한 COUNT 등 입력이 있으면 복호화 가능 | K_AMF 이상 |
| K_NASint | 해당 NAS 무결성 컨텍스트의 무결성 보호 침해, 위조 가능성 | K_AMF 이상 |
| K_gNB | RRC·사용자 평면 하위 키를 파생할 수 있다. 타깃 셀 정보가 주어지면 현재 K_gNB를 입력으로 하는 수평 파생 키와 후속 K_gNB도 재현할 수 있다. NH를 쓰는 수직 파생 키는 NH가 따로 노출되지 않으면 직접 재현할 수 없다 | K_AMF 이상 |
| NH | 그 NH를 이용한 수직 파생의 K_NG-RAN*와 타깃 K_gNB(타깃 셀 정보 필요) | K_AMF 이상 |
| K_N3IWF | 해당 비3GPP 접속의 IPsec 보안 연관(IPsec Security Association) 설정에 영향 | K_AMF 이상 |
| K_RRCenc / K_RRCint | 해당 RRC 암호화 또는 무결성 보호 침해 | K_gNB 이상 |
| K_UPenc / K_UPint | 해당 사용자 평면 암호화 또는 무결성 보호 침해 | K_gNB 이상 |

- "역산할 수 없다"는 키 파생 함수가 일방향으로 설계되어 있어 상위 키를 계산으로 되돌리기 어렵다는 뜻이며, 수학적 절대 불가능을 보장한다는 뜻은 아니다. 실제 영향은 키 수명, 이미 폐기된 키와 현재 활성 키의 구분, 핸드오버 경로(예: Xn 핸드오버에서 소스 기지국이 타깃 키를 계산해 전달할 수 있음)에 따라 달라진다. 구현에서 키가 평문으로 저장되거나 로그에 남으면 설계상 분리가 의미를 잃을 수 있다. 규격은 키의 생성·전달·삭제와 보유 관계를 정하며 모든 제품의 메모리·로그 처리까지 정하지는 않는다.
- 키 노출의 영향은 노출된 키의 계층, 그 키가 쓰인 기간, 갱신·재파생 방식, 공격자가 확보한 키 체인 상태에 따라 달라진다. 과거 트래픽은 공격자가 당시 암호문을 저장했다가 나중에 키를 얻으면 복호화할 수 있는 경우가 있고, 미래 트래픽은 그 키가 계속 활성이고 공격자가 쓸 수 있을 때 영향을 받는다.
- NH를 쓰는 수직 파생은 이전 기지국 키의 노출이 이후 기지국 키로 이어지는 것을 제한하려는 전방 보안(Forward Security) 장치다. 다만 모든 키 계층과 모든 핸드오버 경로에서 같은 수준의 전방 보안이 보장되는 것은 아니며, 5G가 후방 보안(Backward Secrecy)을 별도 보장 성질로 규정한다고 쓰면 안 된다.
- USIM에 저장되는 키는 별도 키 종류가 아니라 보유 위치의 문제이므로 [3.4 키를 갖는 곳](#34-키를-갖는-곳)에서 본다.
## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 장기 키 `K`를 제조·배포·저장 과정에서 관리하지 않는다 | 가입자 단말 사칭, 키 체인 재현 | 키 생성·전달·보관 통제 → [5G Authentication 4. 보안 관점](authentication.md#4-보안-관점-security-relevance) |
| 기지국·AMF에 키를 평문 로그나 디버그 출력으로 남긴다 | 하위 키 노출, 무선 구간 복호 | 키 로깅 금지, 접근 통제(Access Control) → [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md) |
| 기지국–코어 구간에서 K_gNB 전달을 보호하지 않는다 | 전달 중 키 노출 | 구간 보호 적용 → [04. gNB Interfaces](../security-risks/04-gnb-interfaces/README.md) |
| 인증을 생략하거나 이전 컨텍스트를 오래 재사용한다 | 한 번 노출된 키를 오래 이용당함 | 키 재도출 정책, 재인증 정책 점검 → [02. Authentication & NAS](../security-risks/02-auth-nas/README.md) |
| 코어 내부 키 보관 기능(AUSF·AMF)이 장악된다 | 해당 기능이 가진 키 이하 노출 | 코어 기능 접근 통제, 장비 보증 → [05. Core](../security-risks/05-core-security/README.md) |
| 키 파생·보관을 가상화·클라우드 기반에서 구현하며 격리를 믿는다 | 기반 장악 시 키 메모리 노출 | 격리·키 보호 모듈 사용 점검 → [08. NFV & Cloud](../security-risks/08-nfv-cloud/README.md) |

- 5G 키 계층은 암호 알고리즘의 안전성에 의존한다. 현행 키 파생과 합의의 공개키 구성요소(예: SUCI의 ECIES)는 양자 컴퓨터(Quantum Computer)의 영향을 받을 수 있고, 전환은 [PQC Security](../../pqc-security/README.md)에서 다룬다. 이 문서는 현행 규격의 구조를 설명한다.

## 5. 심화 (Advanced)

### 5.1 파생 함수와 입력 요약

| 키 | 입력 요약 |
|----|-----------|
| K_AUSF | 5G-AKA: 입력 키 CK‖IK, 입력 파라미터 서빙망 이름·SQN⊕AK. EAP-AKA': CK'·IK'로 도출한 EMSK의 최상위 256비트 |
| K_SEAF | K_AUSF, 서빙망 이름 |
| K_AMF | K_SEAF, SUPI, ABBA |
| NAS 키 | K_AMF, 알고리즘 종류 구분 값, 알고리즘 식별자 |
| K_gNB | 입력 키 K_AMF, 입력 파라미터 상향 NAS COUNT·접속 유형 구분 값(3GPP 접속) |
| 접속 계층 키 | K_gNB, 알고리즘 종류 구분 값, 알고리즘 식별자 |

- 파생 함수는 3GPP가 정의한 범용 키 파생 함수(Generic Key Derivation Function)이며 HMAC-SHA-256 기반이다(*3GPP TS 33.220*). 키마다 입력 구성(함수 코드(Function Code)와 파라미터)이 달라 서로 다른 키가 나온다. 정확한 파라미터 순서와 길이는 *3GPP TS 33.501*에서 확인한다.
- 파생 함수의 출력은 256비트이다. 알고리즘 키 길이가 128비트인 경우의 절단 규칙은 키마다 해당 파생 절차가 정하므로 일률적으로 적용되지 않는다.

### 5.2 앵커 키 외의 키 체인

5G 시스템에는 위 계층 외에도 별도의 키 체인이 있다. 비3GPP 접속(N3IWF)용 키(K_N3IWF)는 K_AMF에서 파생하고, 응용 계층 인증 키 합의(AKMA)의 키(K_AKMA, 그 아래 K_AF)는 K_AUSF에서 파생하므로 두 체인의 상위 키가 다르다. 근접 서비스(Proximity Services)용 키 등도 있다. 이 문서는 핵심 접속·NAS 키 계층만 다루며 각 체인은 해당 규격 절차(AKMA는 *3GPP TS 33.535*)에서 확인한다.

### 5.3 4G 키 계층과의 비교

| 비교 항목 | 4G | 5G |
|-----------|----|----|
| 인증 뒤 근원 키 | K_ASME(단말–MME 앵커 키) | K_AUSF(홈망)와 K_SEAF(서빙망) 두 단계 앵커 |
| NAS 키 근원 | K_ASME | K_AMF |
| 기지국 키 | K_eNB | K_gNB |
| 사용자 평면 무결성 키 | 없음 | K_UPint |

- 4G에도 홈망이 인증 벡터를 만든다. 5G의 차이는 홈망 앵커 키를 별도로 두어 홈망 쪽 근원이 서빙망에 전달되지 않게 한 점과 사용자 평면 무결성 키가 정의된 점이다.

### 5.4 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 키 계층, 파생 입력, 이동 시 키 처리 |
| *3GPP TS 33.220* | 범용 키 파생 함수 |
| *3GPP TS 33.401* | 4G 키 계층과의 비교 |
| *3GPP TS 33.535* | AKMA 키 체인 |
| IETF *RFC 9048* | EAP-AKA'의 키 생성 |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [Subscriber Identity & Privacy](subscriber-identity-privacy.md)
- [5G Authentication](authentication.md)
- [Security Risks 02. Authentication & NAS](../security-risks/02-auth-nas/README.md) — 이슈 카탈로그
- [Key Management](../../security-fundamentals/cryptography/key-management.md)

## 출처

- 3GPP, *TS 33.501*, *TS 33.220*, *TS 33.401*.
- IETF, *RFC 9048*.
- 위 규격의 내용을 한국어로 재구성했고, 3.4의 키 보유 표, 3.6의 키 생성 시점 표, 3.7의 노출 영향 표, 4의 실수·대응 표는 이 지식베이스의 설명 모델이다.
