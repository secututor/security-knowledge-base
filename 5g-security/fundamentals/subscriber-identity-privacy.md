# Subscriber Identity & Privacy (가입자 식별자와 프라이버시)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, TR=Technical Report, NIST=미국 국립표준기술연구소, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

이동통신 가입자는 망에 접속할 때마다 "나는 누구다"를 밝혀야 한다. 문제는 이 식별자가 **무선 구간에서 누구나 들을 수 있는 신호**로 오간다는 점이다. 식별자가 그대로 노출되면 누가 어디에 있는지, 언제 접속하는지를 추적할 수 있다. 5G는 이를 막기 위해 **영구 식별자(Permanent Identifier)는 숨기고, 평소에는 임시 식별자(Temporary Identifier)를 쓰도록** 설계했다.

주민등록번호와 임시 번호표로 비유하면 이렇다. 주민등록번호(영구 식별자)는 꼭 필요한 창구에서만 봉투에 넣어 보여 주고, 평소에는 번호표(임시 식별자)로 부르며, 번호표도 자주 바꿔서 같은 사람이라는 것을 눈치채지 못하게 한다.

| 질문 | 이 문서에서 |
|------|-----------|
| 5G에는 어떤 식별자가 있는가? | [2.1 식별자 세 종류](#21-식별자-세-종류) |
| 영구 식별자는 어떻게 숨기고 복원하는가? | [2.2 SUCI 만들기와 복원](#22-suci-만들기와-복원), [3.1 SUCI의 구성](#31-suci의-구성) |
| 숨기는 방식은 어떻게 고르는가? | [3.2 보호 방식(Protection Scheme)](#32-보호-방식) |
| 서빙망(Serving Network)은 영구 식별자를 언제 알게 되는가? | [3.3 서빙망이 영구 식별자를 알게 되는 시점](#33-서빙망이-영구-식별자를-알게-되는-시점) |
| 임시 식별자는 어떻게 쓰고 바꾸는가? | [3.4 임시 식별자와 갱신](#34-임시-식별자와-갱신) |
| 페이징과 초기 메시지는 어떻게 되는가? | [3.5 페이징과 초기 NAS 메시지(Initial NAS Message)](#35-페이징과-초기-nas-메시지) |
| 그래도 남는 약점은? | [3.6 남는 한계](#36-남는-한계) |

- 이 문서는 식별자 보호의 구조를 다룬다. 이 구조가 설정·구현·절차 때문에 약해지는 과정은 [01. UE & Privacy](../security-risks/01-ue-privacy/README.md)에서 다룬다. 인증 절차 자체는 [5G Authentication](authentication.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 식별자 세 종류

| 식별자 | 성격 | 누가 만들고 쓰는가 | 무선 구간 노출 |
|--------|------|-------------------|---------------|
| SUPI(Subscription Permanent Identifier) | 가입자에게 할당되는 전역적으로 고유한 영구 식별자. 5G 시스템에서 가입자를 식별하는 데 쓰며 가입자 한 명에 하나가 할당된다 | 홈망(Home Network)이 할당하고 UDM·UDR에 저장한다. IMSI 형식 SUPI는 USIM에도 저장된다 | 무선 구간으로 평문 전송하지 않는 것이 설계 목표이며, Null 방식(Null Scheme) 같은 예외 조건이 있다 |
| SUCI(Subscription Concealed Identifier) | SUPI를 보호 방식에 따라 은폐한 식별자 | 단말이 USIM 또는 ME에서 만들어 보내고 홈망의 SIDF(Subscription Identifier De-concealing Function)가 SUPI로 복원 | 초기 등록(Initial Registration)에서 쓸 수 있는 유효한 5G-GUTI가 없을 때 SUPI 대신 전송하고, 망이 식별 절차(Identification Procedure)로 요청할 때도 제공한다. Null 방식에서는 은폐되지 않는다 |
| 5G-GUTI(5G Globally Unique Temporary Identifier) | 영구 식별자 노출을 줄이는 임시 식별자. 최초 등록(Initial Registration)과 이동 등록 갱신(Mobility Registration Update)에서는 새로 할당하고, 주기적 등록 갱신(Periodic Registration Update)에서는 새 할당을 권고한다 | 접속·이동성 관리 기능(AMF)이 할당하고 단말과 AMF가 등록·이동성 관리 절차에서 쓴다 | 유효한 5G-GUTI가 있으면 후속 등록 절차에서 SUCI 대신 쓸 수 있다 |

- SUPI는 4G의 IMSI에 대응하는 개념이다. 4G에서는 IMSI가 평문으로 노출될 수 있는 상황이 있었다. 5G는 접속 때 SUPI 대신 SUCI를 보내도록 한다. SUPI에는 IMSI 형식 외에 여러 유형이 있다([5.1 SUPI 형식](#51-supi-형식)).
- 5G-S-TMSI는 5G-GUTI를 짧게 줄인 형태로, 페이징과 서비스 요청(Service Request) 같은 무선 절차에서 쓰인다.
- 5G 페이징(단말을 불러 깨우는 신호)은 영구 식별자가 아니라 임시 식별자(5G-S-TMSI)를 쓴다([3.5 페이징과 초기 NAS 메시지](#35-페이징과-초기-nas-메시지)).

### 2.2 SUCI 만들기와 복원

SUCI의 핵심 아이디어는 **홈망의 공개키로 SUPI의 핵심 부분을 암호화해 보내고, 홈망의 개인키로만 복원하게 하는 것**이다. 공개키 암호(Public-Key Cryptography)의 일반 원리는 [Asymmetric Encryption](../../security-fundamentals/cryptography/asymmetric-encryption.md)에 있다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말 UE
    participant A as AMF·SEAF
    participant H as 홈망 AUSF·UDM
    Note over U: 홈망 공개키로 SUPI의 가입자 부분을 은폐해 SUCI 생성
    U->>A: 등록 요청 (SUCI)
    A->>H: 인증 요청 (SUCI)
    Note over H: UDM의 SIDF가 홈망 개인키로 SUCI에서 SUPI 복원
    H->>H: 복원한 SUPI로 인증 자격 증명 조회
    H-->>A: 인증 진행
    Note over A,H: 인증이 성공한 뒤 SUPI를 서빙망에 전달
```

텍스트 설명: 단말은 홈망 공개키(Home Network Public Key)로 SUPI의 가입자 부분을 은폐해 SUCI를 만들고, 등록 요청에 SUCI를 담아 보낸다. 서빙망의 AMF는 이 SUCI를 홈망으로 전달한다. 홈망 UDM의 SIDF가 홈망 개인키로 SUCI에서 SUPI를 복원하고, 복원한 SUPI로 가입자의 인증 자격 증명(Credential)을 찾아 인증을 진행한다. 서빙망은 인증이 성공한 뒤에야 SUPI를 받는다. 이 그림은 설명용 모델이며 실제 메시지 구성은 *3GPP TS 33.501*의 절차에 따른다.

- SUCI를 새로 만들 때는 계산마다 새로 만든 임시 키(Ephemeral Key)를 써서 같은 SUPI의 반복 전송을 서로 연결하기 어렵게 한다. 다만 규격은 SUCI를 다시 만드는 빈도를 제한하고, 관련 타이머가 실행 중이면 저장해 둔 SUCI를 다시 쓸 수 있다. 따라서 모든 전송에서 SUCI가 반드시 달라지는 것은 아니다.
- SUCI를 만드는 계산은 USIM 또는 단말 장비(ME)가 수행할 수 있다. 계산 주체는 홈망 사업자의 결정으로 정해지며, ME가 계산하는 경우 홈망 사업자는 USIM에 허용하는 보호 방식의 우선순위 목록(Priority List)을 설정하고 ME는 자신이 지원하는 방식 중 우선순위가 가장 높은 것을 고른다.

## 3. 상세 (Details)

### 3.1 SUCI의 구성

SUCI는 하나의 값이 아니라 여러 필드를 묶은 것이다. 아래는 IMSI 형식 SUPI를 기준으로 한 개념 정리다.

| 필드 | 은폐 여부 | 용도 |
|------|-----------|------|
| SUPI 유형(SUPI Type) | 평문 | SUPI가 IMSI 형식인지 다른 형식인지 |
| 홈망 식별자(MCC·MNC) | 평문 | 이 SUCI를 어느 홈망으로 보낼지 정하는 라우팅 |
| 라우팅 지시자(Routing Indicator) | 평문 | 홈망 사업자가 정해 USIM에 설정하는 1~4자리 값. 홈망 식별자와 함께 SUCI를 맞는 AUSF·UDM 인스턴스로 보내는 데 쓴다 |
| 보호 방식 식별자(Protection Scheme Identifier) | 평문 | 어떤 방식으로 은폐했는지 |
| 홈망 공개키 식별자(Home Network Public Key Identifier) | 평문 | 어떤 공개키를 썼는지(키 교체(Key Rotation) 대비) |
| 방식 출력(Scheme Output) | 보호 방식에 따라 다름 | 가입자 고유 부분(IMSI라면 MSIN)을 보호 방식에 입력한 결과. 비-Null 방식에서는 암호화된 출력이고, Null 방식에서는 해당 부분이 평문으로 들어간다 |

- NAI 형식 SUPI는 구조가 달라서 영역(realm) 부분은 남기고 사용자 이름(username) 부분을 은폐한다.
- 홈망 식별자는 라우팅에 반드시 필요하므로 평문으로 남는다. 은폐되는 것은 **가입자를 구별하는 부분**이다. 그래서 SUCI만 봐도 "어느 사업자의 가입자인지"는 알 수 있지만 "누구인지"는 알 수 없다.
- 필드의 비트 구성과 인코딩은 *3GPP TS 23.003*에 있고, 은폐·복원 절차는 *3GPP TS 33.501*에 있다.

### 3.2 보호 방식

| 방식 | 내용 | 비고 |
|------|------|------|
| Null 방식 | 가입자 식별 부분을 암호화하지 않고 방식 출력에 평문으로 넣는다 | SUPI 기밀성(Confidentiality)이 제공되지 않는다. 홈망이 Null 방식을 설정한 경우, 홈망 공개키가 프로비저닝되지 않은 경우, 선택한 PLMN에 대한 5G-GUTI가 없는 비인증 긴급 세션(Unauthenticated Emergency Session)처럼 규격이 정한 조건에서 쓰인다 |
| Profile A | 타원 곡선 공개키 방식(ECIES) 기반. Curve25519 도메인 파라미터와 X25519 키 합의 연산을 쓴다 | 규격이 정의한 표준 방식 |
| Profile B | ECIES 기반. secp256r1 도메인 파라미터와 타원 곡선 Cofactor Diffie-Hellman 연산을 쓴다 | 규격이 정의한 표준 방식 |
| 사업자 정의 방식(Operator-specific Protection Scheme) | 홈망 사업자가 별도로 정의한 방식 | SUCI를 만드는 UE 측 구성요소(USIM 또는 ME)와 홈망 SIDF가 같은 방식과 관련 파라미터를 지원해야 한다. 어느 쪽이 계산하는지는 홈망 사업자의 설정에 따른다 |

- ECIES(Elliptic Curve Integrated Encryption Scheme)는 공개키 기반 키 합의와 대칭 암호화·메시지 인증을 묶은 구조다. 일반 원리는 [Key Exchange](../../security-fundamentals/cryptography/key-exchange.md)에 있다.
- Null 방식이 선택지로 있다는 사실은 중요하다. 표준이 식별자 은폐 구조를 정의했다고 해서 모든 망과 가입자에게 은폐가 적용되는 것은 아니다. 어떤 방식을 쓰는지는 홈망 사업자의 가입자 프로파일 설정에 달려 있다([4. 보안 관점](#4-보안-관점-security-relevance)).

### 3.3 서빙망이 영구 식별자를 알게 되는 시점

단말이 서빙망에서 접속할 때 서빙망은 처음에는 SUCI만 받는다. SUPI 복원은 홈망 UDM의 SIDF만 할 수 있고, SIDF의 이용은 홈망의 망 요소로 한정된다. 홈망은 인증을 진행하는 동안 복원한 SUPI를 처리하지만, 서빙망의 SEAF(AMF를 통해 제공되는 기능)는 홈망이 인증 성공을 알려 줄 때 SUPI를 받는다.

- 의미: 인증이 성공하기 전에는 서빙망이 가입자의 영구 식별자를 알지 못한다. 가짜 기지국(False Base Station)이나 가짜 서빙망은 SUCI를 얻을 수는 있어도 SUPI를 얻지 못한다.
- 한계: 이 보장은 은폐 방식이 실제로 쓰이고 있을 때만 성립한다. Null 방식이 쓰이면 SUCI 안에 평문이 들어 있다.

### 3.4 임시 식별자와 갱신

첫 등록 이후에는 단말이 매번 SUCI를 계산하는 대신 AMF가 부여한 5G-GUTI를 쓴다. 5G-GUTI는 AMF를 가리키는 부분과 단말을 가리키는 임시 번호로 이루어진다.

- 5G-GUTI가 오래 같은 값으로 유지되면 이 값 자체가 추적 수단이 된다. 그래서 규격은 AMF가 새 5G-GUTI를 할당하는 시점(최초 등록, 이동에 따른 등록 갱신, 페이징에 응답한 서비스 요청 등)을 정한다. 주기적 등록 갱신 때 새로 할당하는 것은 권고 수준이다. 새 값은 NAS 보안이 성공적으로 활성화된 뒤 단말에 전달된다.
- 단말이 쓸 수 있는 임시 식별자가 없거나 서빙망이 기존 5G-GUTI로 가입자를 알아보지 못하면, 서빙망이 식별 절차를 시작하고 단말이 신원 응답(Identity Response)으로 SUCI를 제공한다. 자동으로 무조건 SUCI를 다시 보내는 것은 아니다.
- 규격이 정한 시점보다 더 자주 새 값을 할당할지는 구현에 맡겨져 있다.
- 규격이 요구하는 시점에 재할당(Reallocation)이 이뤄지지 않으면 임시 식별자의 의미가 없어진다. 규격 준수 여부는 AMF 구현과 설정을 점검해 확인한다.

### 3.5 페이징과 초기 NAS 메시지

**페이징.** 망이 쉬고 있는 단말에 데이터나 호가 도착했음을 알릴 때 쓰는 신호가 페이징이다. 5G 페이징은 영구 식별자가 아닌 임시 식별자(5G-S-TMSI:5G S-Temporary Mobile Subscription Identifier)를 쓴다. 영구 식별자로 불러 주면 그 식별자가 무선으로 퍼지기 때문이다. 그래도 페이징 패턴 자체가 특정 단말의 존재와 위치를 드러낼 수 있다([3.6 남는 한계](#36-남는-한계)).

**초기 NAS 메시지.** 단말이 처음 보내는 NAS 메시지(등록 요청 등)는 보안 컨텍스트(Security Context)가 있는지에 따라 달라진다. 보안 컨텍스트가 없으면 규격이 허용한 평문 정보 요소(Cleartext Information Elements)만 담으며, 여기에 SUCI 같은 가입자 식별 정보와 단말 보안 능력(UE Security Capability) 정보가 들어갈 수 있다. 기존 NAS 보안 컨텍스트가 있으면 평문 정보 요소 외에 메시지 전체를 암호화된 NAS Container에 담고 무결성(Integrity) 보호를 적용한다. 인증과 NAS 보안 활성화 뒤의 메시지에는 암호화와 무결성 보호가 적용된다. NAS 보호는 [NAS & Access Stratum Security](nas-access-stratum-security.md)에서 다룬다.

### 3.6 남는 한계

SUCI는 영구 식별자의 기밀성을 높이는 기능이다. 무선 환경에서 생기는 위치 추적, 트래픽 분석(Traffic Analysis), 페이징 패턴 분석을 모두 해결하는 기능은 아니다.

| 한계 | 왜 남는가 | 영향 | 대응 방향 |
|------|-----------|------|-----------|
| Null 방식·키 설정 오류 | Null 방식은 규격이 허용하며 홈망 설정이나 공개키 미프로비저닝으로 쓰일 수 있다. 잘못된 키·프로파일 설정은 복원 오류를 일으킬 수 있다 | Null 방식에서는 가입자 식별 부분이 평문 노출된다. 키·프로파일 불일치에서는 SUCI 복원이나 인증·등록이 실패할 수 있다(평문 노출과는 다른 결과) | 일반 상용 가입자의 Null 방식 사용 정책 점검, 공개키·키 식별자·보호 방식 프로비저닝 검증 |
| 임시 식별자 미갱신 | 규격은 최초 등록·이동 등록 갱신·페이징 응답 등에서 새 5G-GUTI 할당을 요구하고(shall), 주기적 등록 갱신에서는 권고한다(should). 이보다 자주 바꾸는 것은 구현 선택이다 | 재할당이 이뤄지지 않아 같은 임시 식별자가 오래 쓰이면 무선 구간에서 활동을 연결·추적할 가능성이 커진다 | 필수 재할당 절차 준수와 주기적 갱신 처리 점검, 추가 재할당은 운영 정책으로 검토 |
| 인증 전 단계 | 보안 컨텍스트가 없는 초기 NAS 메시지에는 규격이 허용한 평문 정보 요소가 담길 수 있다(기존 보안 컨텍스트가 있는 경우는 다르다) | 무선 구간에서 평문 정보 요소가 관찰될 수 있음 | 초기 메시지에 넣는 정보 최소화 |
| 페이징·무선 메타데이터 | 임시 식별자를 써도 페이징의 발생 시점·반복 패턴과 셀·무선 환경에서 관측되는 정보가 남을 수 있다 | 이를 결합해 단말의 존재와 이동·활동 패턴을 추정할 수 있다 | 페이징 식별자 재사용·재할당 정책 점검, 관측 가능한 정보 최소화(표준이 모든 사업자에 패턴 은폐를 의무화하는 것은 아니며 운영·설계 방향이다) |
| 평문 필드 | 홈망 식별자와 라우팅 지시자는 라우팅에 필요해 평문이다 | IMSI 형식에서는 가입자의 소속 홈망을 알 수 있고, 라우팅 지시자로 홈망 내부 라우팅 정보가 드러난다 | 노출되는 필드의 최소화 |
| 4G 접속 | 단말이 4G로 접속하면 5G의 SUCI가 아니라 4G의 IMSI·GUTI 체계가 적용된다. 4G도 GUTI로 영구 식별자 노출을 줄이지만, 서빙망이 GUTI로 가입자를 식별하거나 IMSI를 복원할 수 없으면 MME가 IMSI를 요청하고 단말의 응답에 IMSI가 평문으로 담기는 절차가 있다 | 영구 식별자 노출 가능성 | 4G 연동 구성 점검 |
| 가짜 기지국 | 초기 무선 접속 단계에서 단말은 개별 물리 기지국의 신원을 직접 확인하지 않는다. 단말은 5G AKA 등으로 서빙망 식별자(Serving Network Identity)를 인증하고, 액세스망(Access Network)에 대한 신뢰는 액세스망 보안 수립으로 보장된다. 이 둘은 구분해야 한다 | 인증·보안 수립 전에는 접속 방해나 식별자 수집 시도가 가능하다. 비-Null SUCI는 가입자 식별 부분을 직접 드러내지 않는다 | 가짜 기지국 대응 연구(Study on 5G Security Enhancements against False Base Stations)·운영 통제([*TR 33.809*](../references/3gpp-standards/README.md)) |

- 이 표는 이 지식베이스가 정리한 한계 목록이며 표준의 공식 분류가 아니다.

## 4. 보안 관점 (Security Relevance)

| 실수·상황 | 결과 | 대응 |
|-----------|------|------|
| 상용 가입자 프로파일에 Null 방식을 설정한다 | SUPI의 가입자 식별 부분(MSIN 등)이 SUCI의 방식 출력에 평문으로 포함되어 무선 구간에서 노출될 수 있음 | 일반 상용 가입자의 Null 방식 사용 제한, Profile A·B 등 비-Null 방식 프로비저닝 점검 → [01. UE & Privacy](../security-risks/01-ue-privacy/README.md)의 SUCI Null Scheme, SUCI Misconfiguration |
| 홈망 공개키를 USIM·단말에 올바르게 배포하지 않는다 | 공개키가 프로비저닝되지 않으면 단말이 Null 방식을 쓸 수 있어 평문 노출이 가능하다. 잘못된 공개키·키 식별자가 배포되면 SUCI 복원 실패와 인증·등록 실패가 생길 수 있다 | 공개키·키 식별자·보호 방식의 일관성 검증, 키 교체·배포 절차 점검, 단말과 SIDF의 프로파일 호환성 확인 |
| 규격이 새 5G-GUTI 할당을 요구하는 절차(최초 등록·이동 등록·페이징 응답 등)에서 AMF가 할당하지 않는다 | 같은 임시 식별자의 장기 사용으로 무선 구간에서 활동을 연결·추적할 가능성이 커진다 | 필수 재할당 절차와 주기적 갱신 권고 이행 점검, 추가 재할당 정책 검토 → Temporary Identity Tracking, GUTI Reallocation Failure |
| 가짜 기지국이 식별자를 요청한다 | Null 방식으로 SUCI를 만들면 가입자 식별 부분이 평문으로 노출될 수 있다. LTE/EPC 접속에서도 유효한 GUTI로 가입자를 식별하지 못해 MME가 IMSI를 요청하면 IMSI가 평문으로 노출될 수 있다 | 일반 상용 가입자의 Null 방식 설정 점검, LTE/EPC 연동과 IMSI 요청 절차 점검, 가짜 기지국 탐지·대응 체계 검토 → False Base Station |
| 영구 식별자를 로그·분석 시스템에 평문으로 쌓는다 | 업무상 필요하지 않은 로그·분석 시스템에 SUPI가 복제되면 내부자 오남용, 로그 유출, 활동 추적 위험이 커진다(코어의 표준 절차에서 SUPI를 처리하는 것 자체는 정상이다) | 로그 수집 단계의 식별정보 최소화, 접근 통제(Access Control), 보유 기간 제한, 마스킹·가명 처리(Pseudonymization, [Asset & Data Security](../../security-fundamentals/asset-data-security/README.md)) |

- 식별자 보호에 쓰이는 ECIES는 공개키 암호이므로 양자 컴퓨터(Quantum Computer)의 영향을 받는다. 양자 내성 방식으로의 전환은 [PQC Security](../../pqc-security/README.md)에서 다룬다. 이 문서는 현행 규격의 방식을 설명한다.
- NIST의 5G 사이버보안 시리즈(*NIST CSWP 36* 계열)는 SUCI, 임시 식별자 재할당, SUPI 기반 페이징 방지를 다루는 별도 백서를 둔다.

## 5. 심화 (Advanced)

### 5.1 SUPI 형식

| 형식 | 내용 | 쓰임 |
|------|------|------|
| IMSI 형식 | MCC, MNC, MSIN으로 구성 | 3GPP 이동통신 가입자의 대표적인 SUPI 형식 |
| 망 접속 식별자(NAI) 형식 | 사용자 이름과 영역(realm) 형태(username@realm). 사설망용 망 특정 식별자(Network-Specific Identifier), GLI, GCI가 이 형식으로 표현된다 | 사설망 가입자 식별과 유선 접속(Wireline Access)의 회선 식별자(Line Identifier) 표현에 쓰인다. 특정 접속 유형 전용 형식은 아니다 |
| 유선 접속용 형식(GLI·GCI) | GLI는 유선 접속망의 가입자 장비와 5G 시스템을 잇는 회선을, GCI는 케이블 회선을 식별한다. 둘 다 NAI 형식으로 표현되는 SUPI 유형 | 유선 접속망에 연결된 가입자 장비의 회선 식별. 모든 유선 가입자에게 일반 적용되는 형식은 아니다 |

- 형식 정의는 *3GPP TS 23.003*에 있다. SUCI에서 은폐되는 범위는 SUPI 형식에 따라 다르며, 위 3.1절의 표는 IMSI 형식 기준이다.

### 5.2 SUCI 방식 출력의 구성

표준 ECIES 방식(Profile A·B)의 방식 출력은 단말이 이번 계산에 쓴 임시 공개키(Ephemeral Public Key), 은폐한 가입자 부분의 암호문, 메시지 인증 값(MAC Tag)으로 구성된다. SUCI 재생성 빈도의 제한과 저장된 SUCI의 재사용은 단말의 NAS 타이머(T3519)와 관련된다. 홈망은 자신의 개인키와 단말의 임시 공개키로 같은 암호 키를 만들어 복호화하고, 인증 값으로 변조 여부를 확인한다. 세부 파라미터와 알고리즘 선택은 *3GPP TS 33.501*에서 확인한다.

### 5.3 기준 문서

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 가입자 식별자 프라이버시(Subscription Identifier Privacy), SUCI 은폐·복원, 보호 방식, 임시 식별자 갱신 |
| *3GPP TS 23.003* | SUPI·SUCI·5G-GUTI의 형식과 구성 |
| *3GPP TS 24.501* | NAS 메시지에서의 식별자 교환 |
| *3GPP TR 33.809* | 가짜 기지국 위협 연구(Study on 5G Security Enhancements against False Base Stations) |
| NIST *CSWP 36* 시리즈 | SUCI·임시 식별자·페이징 관련 구현 지침 |
| ENISA의 5G 위협 지형(Threat Landscape) 자료 | 가입자 식별자 노출·추적 위협 |

## 관련 문서

- [5G Security Architecture](5g-security-architecture.md)
- [5G Key Hierarchy](key-hierarchy.md)
- [SUPI Exposure](../security-risks/01-ue-privacy/01-01-SUPI_Exposure.md) — 식별자 노출 위협
- [False Base Station](../security-risks/01-ue-privacy/01-05-False_Base_Station.md)
- [Security Risks 01. UE & Privacy](../security-risks/01-ue-privacy/README.md) — 이슈 카탈로그

## 출처

- 3GPP, *TS 33.501*, *TS 23.003*, *TS 24.501*, *TR 33.809*.
- 위 규격의 내용을 한국어로 재구성했고, 3.6의 한계 목록과 4의 실수·대응 표는 이 지식베이스의 설명 모델이다.
