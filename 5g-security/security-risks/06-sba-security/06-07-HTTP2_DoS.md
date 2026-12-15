# 06-07. HTTP/2 DoS (서비스 기반 인터페이스 서비스 거부)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, IETF=Internet Engineering Task Force, RFC=Request for Comments, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

HTTP/2 DoS(서비스 기반 인터페이스 서비스 거부)는 5G 코어의 서비스 기반 인터페이스(SBI:Service-Based Interface)가 쓰는 **HTTP/2의 연결·스트림·헤더 처리 상태나 특정 서비스 API의 처리 비용을 이용해, 망 기능(NF:Network Function)의 자원을 고갈시키는 위협**이다. 서비스 기반 인터페이스는 응용 계층 프로토콜로 HTTP/2를 쓰므로, 일반 HTTP/2 구현에서 공개된 서비스 거부(DoS:Denial of Service) 결함과 API 대량 호출이 망 기능 사이 호출에도 적용될 수 있다.

- 이 문서는 06-07 HTTP/2 DoS와 함께 06-08 HTTP/2 Stream Multiplexing Attack(스트림 다중화 악용), 06-09 NF Service Flooding(특정 망 기능 서비스 대량 호출)을 다룬다. 세 이슈는 **서비스 기반 인터페이스 계층의 처리 자원을 고갈시키는 위협**이라는 점이 같다.
- 코어 망 기능의 처리 용량과 절차 수준의 과부하(NAS·NGAP·사용자 평면(User Plane) 출발점 포함)는 [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md), 요청 하나의 입력값으로 처리 결함을 건드리는 문제는 [06-04 SBA API Abuse](06-04-SBA_API_Abuse.md), NRF를 멈추게 하는 문제는 [06-03 NRF Compromise](06-03-NRF_Compromise.md), 슬라이스 사이 자원 고갈은 [07-04 Cross-Slice DoS](../07-network-slicing/07-04-Cross-Slice_DoS.md)에서 다룬다.
- 서비스 기반 인터페이스의 전송 보호는 [SBA & Network Domain Security 3.1 상호 인증과 전송 보호](../../fundamentals/sba-network-domain-security.md#31-상호-인증과-전송-보호)에, 서비스 거부의 일반 원리는 [Network Attacks 3.6 서비스 거부와 증폭](../../../security-fundamentals/network-security/network-attacks.md#36-서비스-거부와-증폭)에 있다.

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
| 연결 수립 | TCP 연결과 TLS(Transport Layer Security) 핸드셰이크 처리 | 상호 인증(Mutual Authentication)을 쓰는 구성에서는 인증서 검증까지 끝나야 HTTP/2 통신이 시작된다 |
| HTTP/2 연결 상태 | 동시 스트림(Concurrent streams), 헤더 압축(HPACK:Header Compression) 상태, 흐름 제어 창(Flow-control window), 설정·확인 프레임(SETTINGS·PING frames) | 연결 하나가 많은 요청을 동시에 실어 나른다 |
| 응용 처리 | 요청마다 드는 처리·조회·하위 호출 | 넓은 탐색, 대량 데이터 조회처럼 비용이 큰 API가 있다 |
| 중계·경계 기능 | 중계 기능(SCP:Service Communication Proxy), 경계 보호 기능(SEPP:Security Edge Protection Proxy) | 여러 호출 흐름이 모이므로 과부하가 넓게 번진다 |
| 노출 기능 | 노출 기능(NEF:Network Exposure Function)의 외부 API | 외부 응용 기능(AF:Application Function)이 닿는 서비스 API다 |
| 호출하는 쪽(NF Service Consumer)의 재시도 | 시간 초과·실패 뒤 재요청 | 재시도가 부하를 키울 수 있다 |

- 핵심 표면은 **요청 하나에 드는 비용과 연결 하나가 만들 수 있는 상태의 크기**다. HTTP/2는 연결을 재사용해 효율을 높이지만, 그만큼 연결 하나가 서버에 남기는 상태가 크다.

## 3. 취약점 (Why possible)

| 경로 | 원인 | 성격 | 성립에 필요한 조건 |
|------|------|------|---------------------|
| 스트림 다중화 | 연결 하나에 여러 스트림을 동시에 열 수 있다. 서버는 동시 스트림 수 한도를 알리고 상대가 이를 지켜야 한다. 취소된 스트림은 닫힌 상태가 되어 동시 스트림 수 계산에서 빠지므로, 상대는 한도를 지키면서도 스트림을 열고 바로 취소하는 일을 빠르게 반복할 수 있다. 서버가 이미 요청 처리에 자원을 썼다면 반복마다 처리 비용이 생긴다. 이 방식으로 여러 구현의 처리 자원을 고갈시킨 사례가 HTTP/2 Rapid Reset(CVE-2023-44487)으로 공개되었다. 한도를 위반하는 공격이 아니라 한도 안에서 생성·취소를 반복하는 공격이다 | 구조적 특성과 구현 결함 | HTTP/2 연결을 맺을 수 있는 위치, 취소 빈도를 제한하지 않는 구현 |
| 헤더 처리 | 헤더 압축(HPACK)은 동적 테이블(Dynamic Table)을 포함한 연결별 압축 상태를 유지하고, 큰 헤더 블록(Header Block)은 첫 헤더 프레임 뒤 여러 CONTINUATION 프레임으로 나눠 보낼 수 있다. 동적 테이블 크기는 설정으로 제한하지만, 헤더 블록 누적 크기·이어 보내기(CONTINUATION frame) 프레임 수·처리 시간·버퍼 사용량을 구현이 제한하지 않으면 메모리·처리 자원이 고갈될 수 있다 | 구현 결함 | 같은 위치, 헤더 한도 미설정 |
| 흐름 제어와 느린 읽기(Slow Read) | 받는 쪽이 흐름 제어 창을 작게 유지하거나 느리게 읽으면 보내는 쪽이 응답을 오래 쥐고 있어야 한다. 작은 단위 전송을 유도하는 결함(Data Dribble)과 내부 버퍼 과다 누적(Internal Data Buffering) 결함이 공개된 사례다 | 구조적 특성과 구현 | 같은 위치, 유휴·느린 연결의 시간 제한 미설정 |
| 제어 프레임(Control frame) 폭주 | 확인 응답(ACK)이 필요한 프레임(PING·SETTINGS 등), 스트림 취소(RST_STREAM), 빈 프레임(Empty frames)을 대량으로 보내면 처리·응답 대기열이 커진다. 여러 구현에서 이런 유형의 결함이 한 묶음(CVE-2019-9511~9518)으로 공개되었으며, 묶음 안의 결함은 유형이 서로 다르다 | 구현 결함 | 같은 위치, 프레임 종류별 빈도 제한 미설정 |
| 응용 수준 요청 비용 | 인가(Authorization)를 통과한 정상 형식의 요청도 처리 비용이 크면 대량 호출로 대상 기능을 늦출 수 있다 | 구조적 특성 | 해당 서비스를 호출할 권한을 가진 망 기능의 침해, 호출자(NF Service Consumer)별 제한 없음 |
| 도달 가능성과 인증 순서 | 상호 TLS(Mutual TLS)를 필수로 적용하는 구성에서는 클라이언트 인증서 검증이 TLS 핸드셰이크에서 이뤄지므로, 유효한 인증서가 없는 공격자는 일반적으로 HTTP/2 응용 계층 요청 단계까지 가지 못한다. 다만 TCP 연결과 TLS 핸드셰이크 단계의 자원 고갈은 따로 남는다. TLS 대신 IP 계층 망 도메인 보안(NDS/IP:Network Domain Security for IP)이나 물리적 보안을 쓰는 구성에서는 IPsec 정책·방화벽(Firewall)·망 접근 통제(Access Control)에 따라 HTTP/2 프레임을 보낼 수 있는 범위가 정해진다 | 표준이 허용한 구조와 사업자 설정 | 침해된 망 기능·컨테이너(유효한 자격 증명(Credential) 보유), 또는 보호 미적용 구간 도달 |
| 재시도와 중계 집중 | 호출하는 쪽이 짧은 간격으로 재시도하면 부하가 늘고, 중계·경계 기능은 많은 흐름이 모이는 지점이다 | 구현·사업자 설계 | 재시도 정책, 중계 기능의 용량 |
| 과부하 대응 미적용 | 서비스 기반 인터페이스의 부하·과부하 제어(Load Control·Overload Control)와 메시지 우선순위(Message Priority)가 규격에 정의되어 있지만, 쓰지 않거나 기준이 느슨할 수 있다 | 사업자 설정 | 해당 수단이 꺼져 있거나 침해된 호출자가 따르지 않음 |

- 위 표는 위협의 경로를 나눈 것이며, 각 경로가 곧 표준 위반이라는 뜻은 아니다. 스트림 다중화와 연결 재사용은 HTTP/2의 설계이고, 위험을 가르는 것은 구현의 한도 설정과 결함 수정, 상호 인증에 따른 도달 범위, 호출자별 제한, 과부하 대응이다.
- HTTP/2 규격이 정한 동작(스트림 다중화·취소, 흐름 제어, 헤더 압축)과, 그 동작을 비정상적인 빈도·크기로 쓸 때 자원을 제한하지 못한 구현의 결함을 구분한다. 위 표의 공개 사례는 뒤의 것이다.
- 망 접근은 네 단계로 나눠 본다. 네트워크 도달(TCP 연결 시도), TLS 핸드셰이크와 클라이언트 인증, HTTP/2 교환, 서비스 API 요청과 인가는 서로 다른 단계이며, 앞 단계에 닿을 수 있다는 것이 뒤 단계까지 갈 수 있다는 뜻은 아니다.
- 여러 망 기능이 같은 HTTP/2 라이브러리를 쓰면 공개된 결함 하나가 여러 기능에 함께 적용될 수 있다.

**4G와의 차이.** 4G 코어의 Diameter 시그널링에도 과부하 문제가 있었고, Diameter 과부하 지시 전달(*RFC 7683*) 같은 수단이 정의되었다(실제 적용은 Diameter 응용과 사업자 구성에 따른다). 5G는 망 기능 사이 호출이 HTTP/2로 바뀌면서 **일반 웹 기반 시설과 같은 HTTP/2 구현 결함**이 코어에도 영향을 줄 수 있게 되었고, 과부하 대응도 서비스 기반 인터페이스의 부하·과부하 제어로 다시 정의되었다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 공격자 위치·능력 | 성립 조건 | 얻는 것 |
|----------|-----------------|-----------|---------|
| A. 스트림 생성·취소 반복 | 대상 망 기능과 HTTP/2 연결을 맺을 수 있는 위치(상호 TLS 구성에서는 유효한 클라이언트 인증서, 그 밖의 구성에서는 망 접근 통제를 통과한 위치) | 구현이 취소 빈도를 제한하지 않거나 공개된 결함이 고쳐지지 않음 | 대상 기능의 처리 자원 고갈 |
| B. 헤더·제어 프레임 폭주 | 시나리오 A와 같은 위치 | 헤더 크기·이어 보내기·제어 프레임 빈도 한도가 없음 | 메모리·처리 자원 고갈 |
| C. 느린 연결 유지 | 시나리오 A와 같은 위치 | 유휴·느린 연결의 시간 제한과 연결 수 한도가 없음 | 연결·버퍼 자원 점유 |
| D. 특정 서비스 대량 호출 | 해당 서비스를 호출할 권한을 가진 망 기능의 침해 | 호출자별 요청 제한이 없고 과부하 대응이 약함 | 대상 기능과 호출 체인의 지연 → [05-01](../05-core-security/05-01-AMF_DoS.md) |
| E. 노출 API 폭주 | 외부 응용 기능의 침해, 또는 노출 API에 도달할 수 있는 위치 | NEF의 응용 기능별 한도가 없음 | NEF 과부하. NEF가 한도를 두면 그 뒤의 내부 기능은 보호된다 |
| F. 로밍 상대발 폭주 | 로밍 상대 쪽의 침해나 오남용 | SEPP의 속도 제한이 약함 | 홈망(Home Network) SEPP와 그 뒤 기능의 과부하 |
| G. 연결 수립 폭주 | 서비스 포트에 도달할 수 있는 위치(인증서 불필요) | 연결 수·수립 속도 제한이 없음 | TCP 연결과 TLS 핸드셰이크 처리 부담 증가 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant X as 연결을 맺은 공격자
    participant P as 제공하는 NF
    X->>P: 요청 스트림 열기
    X->>P: 즉시 취소
    X->>P: 요청 스트림 열기
    X->>P: 즉시 취소
    Note over P: 취소된 스트림은 닫혀 동시 스트림 수에서 빠짐<br/>한도는 지켜지지만 요청 처리는 이미 시작됨
    Note over X,P: 취소 빈도 제한이 없으면 반복으로 처리 자원 고갈
```

텍스트 설명: 연결을 맺은 공격자가 요청 스트림을 열자마자 취소하는 일을 반복한다. 취소된 스트림은 닫힌 상태가 되어 서버가 알린 동시 스트림 수 계산에서 바로 빠지므로, 공격자는 한도를 지키면서 이 반복을 이어 갈 수 있다. 반면 서버는 스트림을 받는 순간 요청 처리를 시작했을 수 있어, 취소 빈도를 제한하지 않는 구현에서는 반복만으로 처리 자원이 고갈된다. 상호 인증을 쓰는 구성에서는 이 연결을 맺으려면 유효한 클라이언트 인증서가 필요하다. 이 그림은 설명용 모델이며 실제 영향은 구현과 설정에 따른다.

- 시나리오 A~C는 **HTTP/2 연결을 맺을 수 있는 위치**를, D는 **인가를 통과한 망 기능의 침해**를, E·F는 **외부 응용 기능이나 로밍 상대 쪽 위치**를, G는 **서비스 포트 도달**을 전제로 한다.
- 이 문서는 요청 생성 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 가용성(Availability) | 대상 망 기능의 응답 지연·실패, 호출 체인 전체의 지연 | 부하가 구현의 한도와 과부하 대응 효과를 넘는 경우 |
| 영향 범위 | 대상 기능 하나부터, 같은 라이브러리를 쓰는 여러 기능이나 중계·경계 기능 뒤의 기능까지 | 결함의 공통성과 중계·경계 기능의 위치에 따라 다르다 |
| 기밀성(Confidentiality)·무결성(Integrity) | 이 위협만으로 가입자 정보가 드러나거나 바뀌지는 않는다 | 처리 자원 고갈이므로 |

- 영향의 크기는 **구현의 한도 설정과 결함 수정 상태, 상호 인증에 따른 도달 범위, 호출자별 제한과 과부하 대응, 중복 구성**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| HTTP/2 구현의 결함 수정과 한도 설정(동시 스트림 수, 헤더 목록 크기, 취소·제어 프레임 빈도, 유휴·느린 연결 시간) | 구현과 사업자 운영 | 시나리오 A~C를 줄인다. 공개된 결함 정보를 따라 라이브러리를 갱신해야 하며, 구성요소 목록(SBOM)이 있어야 영향을 빨리 파악한다 → [10-04 Supply Chain Compromise](../10-v2x-supply-chain/10-04-Supply_Chain_Compromise.md) |
| 서비스 기반 인터페이스의 상호 인증 | 표준이 정의한 수단, 적용은 사업자 설정 | HTTP/2 응용 계층 요청을 보낼 수 있는 출발점을 유효한 자격 증명 보유자로 좁힌다. TCP·TLS 핸드셰이크 단계의 자원 고갈과 침해된 망 기능은 막지 못한다 |
| 연결 수·수립 속도 제한 | 사업자 운영 | 시나리오 G를 줄인다 |
| 호출자별 요청 제한과 이상 호출자 차단 | 구현·사업자 운영 | 시나리오 D의 영향을 한 호출자로 가둔다. 정상 순간 부하와 구별하는 기준이 필요하다 |
| 서비스 기반 인터페이스의 부하·과부하 제어와 메시지 우선순위 | 표준이 정의한 수단, 적용은 구현·사업자 설정 | 과부하 때 중요한 요청을 먼저 처리하고 호출하는 쪽이 요청을 줄이게 한다. 침해된 호출자는 따르지 않을 수 있다 |
| 재시도 간격 증가와 재시도 횟수 제한 | 구현·사업자 설계 | 장애가 재시도로 커지는 것을 줄인다 |
| SCP·SEPP의 용량 계획(Capacity Planning)과 속도 제한 | 표준이 정의한 SEPP 기능, 기준은 사업자 설정 | 시나리오 F와 중계 집중의 영향을 줄인다 |
| 노출 기능의 응용 기능별 요청 한도 | 사업자 설정과 협약 | 시나리오 E를 줄인다 |

### 6.2 탐지

- 연결별 스트림 생성·취소 비율, 프레임 종류별 빈도, 헤더 크기, 유휴 연결 수를 감시한다. 취소 비율이 정상 호출자 기준선(Baseline)을 크게 넘으면 시나리오 A를 의심한다.
- 호출자별·서비스별 요청량과 처리 지연, 과부하 정보 발생 빈도를 감시하고 급변을 경보한다.
- SCP·SEPP·NEF에서 출발지별 요청량을 본다.

### 6.3 점검

- HTTP/2 라이브러리 버전과 공개 결함 수정 여부, 한도 설정, 상호 인증 적용 구간, 연결·호출자별 제한, 부하·과부하 제어 설정, 재시도 정책, SCP·SEPP·NEF 한도를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 점검은 **표준 구조(HTTP/2 사용, 부하·과부하 제어 정의)**와 **구현·사업자 설정(결함 수정, 한도, 제한, 용량)**을 나눠 적고, 공격자 없는 순간 부하에 대한 대비를 함께 본다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 29.500* | HTTP/2 사용, 부하·과부하 제어, 메시지 우선순위 |
| 3GPP | *3GPP TS 33.501* | 서비스 기반 인터페이스 보호, SEPP 기능 |
| IETF | *RFC 9113*, *RFC 7541* | HTTP/2, 헤더 압축(HPACK) |
| IETF | *RFC 7683* | Diameter 과부하 지시 전달(4G 비교) |
| 미국 | CISA·NSA 5G 자료 | 5G 코어 위협 |
| 유럽 | ENISA 위협 지형(Threat Landscape) | 서비스 거부 위협 |
| 논문 | P3, P4 | SBA 위협, 5G 코어 제어 평면(Control Plane) 보안 과제 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [SBA & Network Domain Security](../../fundamentals/sba-network-domain-security.md) — 서비스 기반 인터페이스 보호
- [05-01 AMF DoS](../05-core-security/05-01-AMF_DoS.md) — 코어 망 기능 서비스 거부
- [06-04 SBA API Abuse](06-04-SBA_API_Abuse.md) — 서비스 API 권한 악용과 입력 조작
- [06-03 NRF Compromise](06-03-NRF_Compromise.md) — NRF 서비스 거부 포함
- [Network Attacks](../../../security-fundamentals/network-security/network-attacks.md) — 서비스 거부의 일반 원리
- [Security Risks 06. SBA](README.md)

## 출처

- 3GPP, *TS 29.500*, *TS 33.501*.
- IETF, *RFC 9113*, *RFC 7541*, *RFC 7683*.
- CISA·NSA 5G 자료, ENISA 5G 위협 지형 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 경로 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
