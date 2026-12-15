# Wireless & Mobile Network Security

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), IEEE=국제 전기전자공학자협회(Institute of Electrical and Electronics Engineers), 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

무선 네트워크 보안(Wireless Network Security)은 **전파나 빛처럼 눈에 보이지 않는 매체로 오가는 통신을, 그 신호가 닿는 범위 안의 누구라도 엿듣거나 흉내 낼 수 있다는 전제에서 보호하는 일**이다.
사무실 Wi-Fi, 이어폰과 센서를 잇는 Bluetooth·Zigbee, 외딴 곳을 잇는 위성, 휴대전화가 붙는 셀룰러 네트워크가 모두 여기에 든다.

유선망이 벽 안의 배관이라면 무선망은 **벽이 없는 방**이다. 신호는 건물 밖 주차장과 옆 건물까지 퍼지고, 그곳에 있는 사람은 선을 꽂지 않고도 듣고, 말을 걸고, 방해할 수 있다. 그래서 무선 보안은 "누가 들을 수 있는가"가 아니라 "들어도 알 수 없고, 흉내 내도 속지 않게 하는가"를 묻는다.

| 질문 | 이 문서에서 |
|------|-----------|
| 무선은 유선과 무엇이 다른가? | [2.1 무선은 무엇이 다른가](#21-무선은-무엇이-다른가) |
| 무선 접속에서 무엇을 보호하는가? | [2.2 무선 접속의 보호 지점](#22-무선-접속의-보호-지점) |
| WEP·WPA2·WPA3는 무엇이 다른가? | [3.1 Wi-Fi 보안 방식의 변화](#31-wi-fi-보안-방식의-변화) |
| 개인용(Personal)과 기업용(Enterprise)은 어떻게 고르는가? | [3.2 개인용과 기업용 인증](#32-개인용과-기업용-인증) |
| 접속 끊기(Deauthentication) 공격은 어떻게 막는가? | [3.3 관리 프레임 보호(Protected Management Frames)](#33-관리-프레임-보호) |
| 무선에서만 생기는 공격은? | [3.4 무선 고유의 공격](#34-무선-고유의-공격) |
| 무선망은 어떻게 나누고 운영하는가? | [3.5 무선망 설계와 운영](#35-무선망-설계와-운영) |
| Bluetooth·Zigbee는? | [3.6 근거리 무선](#36-근거리-무선) |
| 위성·Li-Fi는? | [3.7 위성과 기타 무선](#37-위성과-기타-무선) |
| 휴대전화 망은 어떻게 보호되는가? | [3.8 셀룰러 네트워크](#38-셀룰러-네트워크) |

- 기업용 무선 인증이 쓰는 *IEEE 802.1X*·EAP(Extensible Authentication Protocol)·RADIUS(Remote Authentication Dial-In User Service) 구조는 [Network Access Control & Endpoint Security](network-access-control.md)에, 5G의 위협과 표준 보안 기능은 [5G Security](../../5g-security/README.md)에, 위성 회선을 데이터 통신 경로로 쓸 때의 고려는 [Secure Communication Channels 3.6 데이터 통신 회선](secure-communication-channels.md#36-데이터-통신-회선)에 있다.

## 2. 배경 / 원리 (Why & How)

### 2.1 무선은 무엇이 다른가

| 항목 | 유선 | 무선 |
|------|------|------|
| 접근 조건 | 포트나 케이블에 물리적으로 닿아야 함 | 신호가 닿는 곳이면 어디서나. 고이득 안테나(High-gain Antenna)를 쓰면 더 멀리서도 |
| 도청 | 선로에 장비를 붙여야 함 | 수신만으로 가능하고 흔적이 남지 않음 |
| 위장 | 네트워크 장비를 몰래 설치해야 함 | 같은 이름의 가짜 접속점(Rogue Access Point)을 휴대용 장비로 띄울 수 있음 |
| 방해 | 선을 끊거나 장비를 공격 | 같은 주파수에 잡음을 쏘는 전파 방해(Jamming)로 통신 마비 |
| 경계 | 건물·배선실과 일치 | 건물 밖까지 번져 물리 경계와 맞지 않음 |

- 이 차이 때문에 무선에서는 **링크 암호화와 상호 인증(Mutual Authentication)이 선택이 아니라 기본**이다. 유선에서 물리 보호가 해 주던 일을 암호가 대신해야 한다.
- 전파 방해는 암호로 막을 수 없다. 무선에 의존하는 업무에는 유선 대체 경로나 다른 대역을 함께 둔다.

### 2.2 무선 접속의 보호 지점

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    D["망 찾기<br>이름 광고·탐색"] --- A1(["가짜 망 위장"]) --> AU["인증<br>단말·망 서로 확인"]
    AU --- A2(["비밀번호 추측<br>가짜 인증 서버"]) --> K["키 합의"]
    K --- A3(["핸드셰이크 수집"]) --> E["암호화 통신"]
    E --- A4(["엿듣기·접속 끊기<br>전파 방해"]) --> X["업무망"]
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class A1,A2,A3,A4 aux
```

텍스트 설명: 단말은 접속점이 광고하는 망 이름(SSID)을 보고 망을 찾고, 단말과 망이 서로를 인증한 뒤, 이번 연결에 쓸 키를 합의하고, 그 키로 암호화한 통신을 시작한다. 단계마다 공격 지점이 있다. 망을 찾을 때는 같은 이름의 가짜 망, 인증 때는 비밀번호 추측과 가짜 인증 서버, 키 합의 때는 주고받는 메시지를 모아 두었다가 오프라인으로 비밀번호를 추측하는 공격, 연결 뒤에는 엿듣기·강제 접속 끊기·전파 방해가 있다. 이 그림은 설명용 모델이며, 실제 절차는 보안 방식에 따라 다르다.

| 보호 지점 | 묻는 것 | 대표 수단 |
|-----------|---------|-----------|
| 상호 인증 | 단말은 진짜 망에 붙었는가, 망은 허용된 사용자·기기인가 | 기업용 인증의 서버 인증서 검증, WPA3의 SAE(Simultaneous Authentication of Equals) |
| 링크 암호화 | 엿들어도 내용을 알 수 없는가 | WPA2·WPA3의 암호화, 셀룰러의 무선 구간 암호화 |
| 관리 신호 보호 | 접속 끊기 같은 제어 메시지를 위조할 수 없는가 | 관리 프레임 보호 |
| 전파 관리 | 신호가 필요한 곳까지만 닿고, 이상한 신호가 보이는가 | 출력·안테나 배치, 무선 침입 탐지(Wireless Intrusion Detection) |

## 3. 상세 (Details)

### 3.1 Wi-Fi 보안 방식의 변화

Wi-Fi의 무선 규격은 *IEEE 802.11*이고, 일반적으로 보는 WPA2·WPA3라는 이름은 Wi-Fi Alliance의 보안 인증 프로그램 이름이다. *IEEE 802.11* 표준과 그 개정안(Amendment)이 무선 LAN(Local Area Network)의 보안 메커니즘을 규정하고, Wi-Fi Alliance는 상호 운용성(Interoperability)을 위해 그중 어떤 조합을 필수로 할지 인증 프로파일로 정한다.

| 방식 | 핵심 | 현재 판단 |
|------|------|-----------|
| WEP(Wired Equivalent Privacy) | 초기 암호화 방식 | 설계 결함으로 짧은 시간에 키를 알아낼 수 있다. 쓰지 않는다 |
| WPA(Wi-Fi Protected Access) | WEP 장비에서 돌아가도록 만든 임시 방식(TKIP:Temporal Key Integrity Protocol) | 쓰지 않는다 |
| WPA2 | AES(Advanced Encryption Standard) 기반 CCMP(Counter Mode Cipher Block Chaining Message Authentication Code Protocol)가 핵심 암호화 | 아직 널리 쓰인다. 구형 단말 호환 때문에 TKIP를 함께 허용하는 구성도 있어 실제 설정을 확인한다. 개인용은 비밀번호 강도에 보안이 달려 있다 |
| WPA3 | 인증 프로파일 요건: 개인용에 SAE, 기업용에 802.1X 기반 인증, 관리 프레임 보호 필수, 기업용에 선택적 192비트 보안 모드(192-bit Security Mode) | 새 망의 기본 선택 |
| Enhanced Open | 비밀번호 없는 공개 망(Open Network)에서도 단말마다 암호화(OWE:Opportunistic Wireless Encryption, *RFC 8110*) | 상대가 진짜 망인지 인증하지는 않는다. 손님망의 엿듣기 방지용 |

- 구형 단말 때문에 WPA2와 WPA3를 함께 허용하는 **전환 모드(Transition Mode)** 를 쓰는 경우가 많다. 이 모드에서 WPA2로 붙은 단말은 SAE의 보호를 받지 못하고, 공개 연구는 가짜 망으로 단말을 WPA2 쪽으로 유도해 사전 공격(Dictionary Attack) 재료를 얻는 공격을 보였다. 단말·접속점의 구성과 조건에 따라 성공 여부는 다르다. 가능하면 WPA3 전용 망을 따로 두고, 구형 단말은 범위가 좁은 별도 망으로 옮긴다.
- WPA2의 4단계 핸드셰이크(4-way Handshake)에서는 키 재설치 공격(KRACK:Key Reinstallation Attack)처럼 구현과 규격의 허점을 노린 공격이 발표되었고, WPA3의 SAE에도 부채널(Side Channel)·다운그레이드 공격이 발표되어 이후 규격과 구현이 보완되었다. 방식 이름만큼 **단말과 접속점의 펌웨어 갱신**이 중요하다.

### 3.2 개인용과 기업용 인증

| 구분 | 인증 방식 | 맞는 곳 | 약점 |
|------|-----------|---------|------|
| 개인용 (Personal) | 모든 사용자가 같은 비밀번호. WPA2는 사전 공유 키(PSK:Pre-Shared Key), WPA3는 SAE | 가정, 소규모 사무실, 일부 IoT(Internet of Things) 기기 | 비밀번호가 하나라 퇴사자·방문객에게 알려진 뒤 회수가 어렵고, 누가 접속했는지 구분하지 못함 |
| 기업용 (Enterprise) | 사용자·기기별 *IEEE 802.1X*·EAP 인증, RADIUS 서버 | 기업 업무망 | 서버 인증서 검증을 끄면 가짜 인증 서버에 자격 증명(Credential)이 넘어감 |

- WPA2 개인용에서는 접속 때 주고받는 핸드셰이크를 엿들어 저장한 뒤, 비밀번호를 **오프라인에서 무한히 추측**할 수 있다. 짧거나 흔한 비밀번호는 금방 풀린다. WPA3의 SAE는 엿들은 교환만으로 비밀번호 후보를 오프라인에서 반복 검증하기 어렵게 설계되어, 추측하려면 망과 실제로 교환해야 한다. 그래서 이런 오프라인 사전 공격(Dictionary Attack)에 강하지만, 약한 비밀번호에 대한 온라인 추측까지 막지는 못한다.
- 기업 업무망은 기업용 인증을 쓰고, 가능하면 인증서 기반 EAP-TLS를 쓴다. 터널형 EAP를 쓰면 단말에 신뢰할 인증 기관과 서버 이름을 고정한다([Network Access Control & Endpoint Security 3.2 EAP 인증 방식](network-access-control.md#32-eap-인증-방식)).
- 버튼이나 PIN(Personal Identification Number)으로 쉽게 접속하게 하는 WPS(Wi-Fi Protected Setup)의 PIN 방식은 설계상 짧은 시간에 추측할 수 있는 약점이 알려져 있다. 접속점에서 끈다.

### 3.3 관리 프레임 보호

Wi-Fi에는 데이터 외에 접속·해제·탐색을 다루는 **관리 프레임(Management Frame)** 이 있다. 예전 방식에서는 이 프레임이 보호되지 않아, 공격자가 접속점을 흉내 낸 "접속 해제(Deauthentication)" 프레임을 보내면 단말이 바로 끊어졌다.

- 이 인증 해제 공격(Deauthentication Attack)은 그 자체로 서비스 방해이고, 단말을 다시 접속하게 만들어 핸드셰이크를 수집하거나 가짜 망으로 유도하는 준비 단계로도 쓰인다.
- 관리 프레임 보호(PMF:Protected Management Frames, *IEEE 802.11w*로 도입)는 접속된 단말과 접속점 사이의 주요 관리 프레임에 무결성(Integrity) 보호를 더해 위조 해제 프레임을 걸러낸다. WPA3에서는 필수이고 WPA2에서는 선택이다.
- PMF가 있어도 전파 방해나 접속 전 단계(Pre-association)의 프레임 위조까지 막지는 못한다. 가용성(Availability)을 끝까지 보장하는 수단은 아니다.

### 3.4 무선 고유의 공격

| 공격 | 방법 | 대응 |
|------|------|------|
| 불법 접속점 (Rogue AP:Rogue Access Point) | 직원이나 공격자가 승인 없이 사내망에 무선 접속점을 연결 | 무선 침입 탐지로 승인 목록 밖 접속점 탐지, 유선 포트 접근 통제 |
| Evil Twin | 진짜 망과 같은 이름·설정의 가짜 접속점을 띄워 단말을 끌어들임 | 기업용 인증의 서버 인증서 검증, WPA3, 단말의 자동 접속 목록 정리 |
| 탐색 요청(Probe Request) 악용 | 단말이 예전에 붙었던 망 이름을 찾는 탐색 요청에 가짜 접속점이 "그게 나"라고 응답 | 단말의 저장된 공개 망 정리, 숨김 망(Hidden Network) 사용 지양 |
| 인증 해제 | 위조한 접속 해제 프레임으로 단말을 끊음 | 관리 프레임 보호 |
| 핸드셰이크 수집과 오프라인 추측(Offline Guessing) | WPA2 개인용의 핸드셰이크를 저장해 비밀번호 추측 | 긴 무작위 비밀번호, WPA3 SAE, 업무망은 기업용 인증 |
| WPS PIN 추측 | 짧은 시간에 PIN을 맞혀 망 비밀번호를 얻음 | WPS 끄기 |
| 전파 방해 | 같은 주파수에 잡음을 보내 통신 마비 | 탐지와 위치 추적, 유선·다른 대역 대체 경로 |
| 워드라이빙 (Wardriving) | 차량·도보로 돌며 주변 무선망을 수집 | 신호 범위 관리, 약한 방식 제거 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant U as 단말
    participant R as 진짜 접속점
    participant E as 가짜 접속점
    E->>U: 위조한 접속 해제 (PMF 없을 때)
    U->>E: 같은 이름의 더 강한 신호에 재접속
    E->>U: 가짜 로그인 화면 또는 가짜 인증 서버
    U->>E: 비밀번호·자격 증명 입력
    Note over U,E: 서버 인증서 검증이 있으면<br>이 단계에서 접속 거부
```

텍스트 설명: 공격자는 관리 프레임 보호가 없는 망에서 접속 해제 프레임을 위조해 단말을 끊는다. 단말이 다시 접속할 때 같은 이름에 신호가 더 강한 가짜 접속점을 고르면, 가짜 접속점은 로그인 화면이나 인증 서버를 흉내 내 비밀번호와 자격 증명을 받아 낸다. 단말이 기업용 인증의 서버 인증서를 검증하도록 설정되어 있으면 가짜 인증 서버를 알아보고 접속을 거부한다. 이 흐름은 설명용이며, 실제 공격은 단말의 자동 접속 설정과 보안 방식에 따라 달라진다.

### 3.5 무선망 설계와 운영

| 항목 | 내용 |
|------|------|
| 망 분리 | 업무용, 손님용, IoT·설비용 망 이름(SSID:Service Set Identifier)을 나누고, 각각을 별도 영역(VLAN:Virtual Local Area Network)에 연결. 손님망은 인터넷만, 손님끼리도 통신 차단(Client Isolation) |
| 신호 범위 | 접속점 위치·출력·안테나 방향을 조정해 건물 밖으로 새는 신호를 줄임. 현장 측정(Site Survey)으로 확인 |
| 접속점 관리 | 컨트롤러나 클라우드 관리 도구로 설정을 일괄 관리, 펌웨어 갱신, 관리 화면을 관리망으로만 |
| 무선 침입 탐지 | 승인 목록 밖 접속점, 진짜 망 이름을 쓰는 가짜 접속점, 대량 접속 해제 프레임, 전파 방해를 탐지(WIDS:Wireless Intrusion Detection System), 일부는 자동 차단(WIPS:Wireless Intrusion Prevention System) |
| 물리 보호 | 접속점을 손이 닿지 않는 곳에 두고, 접속점이 붙은 유선 포트도 접근 통제 |

- **망 이름 숨기기(SSID Hiding)와 링크 주소 필터링(MAC Address Filtering)은 강한 보안 통제(Security Control)가 아니다.** 망 이름 숨기기는 접속점의 광고(Beacon)에서 이름을 빼는 기능일 뿐이라, 탐색 요청·응답(Probe Request/Response)과 접속 과정에서 이름이 드러날 수 있다. 숨긴 망에 자동 접속하도록 설정된 단말은 망 이름을 담은 탐색 요청을 보낼 수 있어, 그 이름이 다른 장소에서도 노출된다. 링크 주소는 관찰하고 위조할 수 있으므로 인증 수단으로 쓰지 않는다.
- 많은 단말이 개인정보 보호를 위해 망마다 **임의의 링크 주소(MAC Randomization, MAC:Media Access Control)** 를 쓴다. 링크 주소로 기기를 식별하는 접근 통제나 자산 목록(Asset Inventory)은 이 동작을 고려해야 한다.
- 무선 침입 탐지의 자동 차단은 이웃 조직의 정상 망까지 끊을 수 있어 법적·운영상 문제가 될 수 있다. 차단 범위는 자기 망을 흉내 낸 경우로 한정한다.

### 3.6 근거리 무선

| 기술 | 쓰임 | 보안 구조 (요지) | 주의 |
|------|------|-----------------|------|
| Bluetooth (BR/EDR(Basic Rate/Enhanced Data Rate)·LE(Low Energy)) | 이어폰, 키보드, 차량, 의료·출입 기기 | 페어링으로 기기끼리 키를 만들고, 그 키로 링크를 암호화 | 확인 절차 없는 페어링 방식은 중간자 공격(MITM:Man-in-the-Middle)을 막지 못함, 구현 취약점(Vulnerability), 상시 검색 가능 상태(Discoverable Mode) |
| Zigbee | 조명·센서·스마트홈, 일부 산업·건물 설비 | *IEEE 802.15.4* 물리·링크 계층 위의 저전력 네트워크(메시 지원), AES-128 기반 보안, 키를 배포하는 신뢰 센터(Trust Center) 중심의 보안 모델. 망 구성원이 공유하는 네트워크 키(Network Key)와, 기기별 신뢰 센터 링크 키·애플리케이션 링크 키(Application Link Key)를 구분 | 중앙 집중형 보안 모델(Centralized Security Model)은 공개적으로 알려진 기본 전역 신뢰 센터 링크 키(Global Trust Center Link Key)를 지원하며, 이 키를 그대로 쓰는 구성이면 키를 아는 공격자가 가입 과정(Joining Process)의 키 전달(Key Transport)을 관찰해 네트워크 키를 얻을 위험이 있음. 설치 코드(Install Code) 기반 고유 링크 키나 기기별로 미리 넣은 신뢰 센터 링크 키를 쓰면 이 위험이 줄어듦 |
| NFC(Near Field Communication)·RFID(Radio Frequency Identification) | 출입 카드, 결제, 재고 태그 | 통신 거리가 짧고 보안 기능은 카드·태그 종류마다 다름 | 암호 없는 태그는 복제 가능, 중계 공격(Relay Attack)으로 거리를 늘릴 수 있음 |

- Bluetooth에서는 기기 사이 페어링 과정과 암호 키 협상의 약점을 노린 공격(키 길이를 줄이게 만드는 공격(Key Length Reduction Attack), 인증을 건너뛰는 사칭 공격(Impersonation Attack), 구현의 원격 코드 실행(Remote Code Execution) 취약점)이 여러 차례 발표되었다. 기기 펌웨어 갱신, 쓰지 않을 때 Bluetooth 끄기, 검색 가능 상태 최소화, 확인 절차가 있는 페어링 방식을 쓴다. 페어링 방식은 [5.2 Bluetooth 페어링 방식](#52-bluetooth-페어링-방식)에 있다.
- 근거리라는 이유로 안전하다고 보지 않는다. 지향성 안테나(Directional Antenna)를 쓰면 표준 사용 거리보다 훨씬 멀리서도 신호를 주고받을 수 있다.
- 이런 기기는 대부분 IoT 기기라 갱신이 어렵다. 별도 망에 두고 업무망과의 흐름을 좁힌다([Network Segmentation](../security-architecture/network-segmentation.md)).

### 3.7 위성과 기타 무선

| 기술 | 특징 | 보안 관점 |
|------|------|-----------|
| 위성 통신 | 정지궤도(GEO:Geostationary Earth Orbit)는 넓은 범위·긴 지연, 저궤도(LEO:Low Earth Orbit)는 짧은 지연·많은 위성 | 넓은 지역에 신호가 퍼져 엿듣기 쉬움, 단말·지상국·관리망이 공격 대상, 전파 방해 |
| 위성 위치 신호 (GNSS:Global Navigation Satellite System) | 위치와 시간 제공 | 신호가 약해 방해(Jamming)와 위조(Spoofing)에 취약. 시간 동기화를 위성 시간에 의존하는 장비는 영향을 받음 |
| Li-Fi | 가시광·적외선으로 통신. *IEEE 802.11bb*가 빛을 이용한 무선 LAN의 물리 계층과 MAC 동작을 정의하지만, 모든 Li-Fi 구현을 포괄하는 단일 표준은 아니다 | 빛이 벽을 지나지 않아 방 밖에서 엿듣기 어렵지만, 같은 공간이나 창문을 통한 수신은 가능. 시야가 막히면 끊김 |
| 마이크로파 점대점 링크(Point-to-Point Microwave Link) | 건물·지점 사이를 전파로 연결 | 지향성이 강해도 경로 근처에서 수신 가능. 링크 암호화 필요 |

- 위성 링크를 데이터 회선으로 쓸 때의 암호화와 대체 경로는 [Secure Communication Channels 3.6 데이터 통신 회선](secure-communication-channels.md#36-데이터-통신-회선)에 있다.
- 시간 동기화를 위성 위치 신호에만 의존하면 위조 신호로 시간이 틀어질 수 있다. 여러 시간원을 함께 쓰는 방법은 [Secure Network Protocols](secure-network-protocols.md)의 시간 동기화 보안에 있다.

### 3.8 셀룰러 네트워크

셀룰러 네트워크는 단말(UE:User Equipment), 기지국이 모인 무선 접속망(RAN:Radio Access Network), 가입자 인증과 이동성·세션을 관리하는 코어망(Core Network)으로 이루어진다. Wi-Fi와 달리 **가입자 식별 모듈(SIM:Subscriber Identity Module)에 든 장기 키(Long-term Key)**를 바탕으로 단말과 망이 서로를 인증한다.

| 세대 | 인증 | 무선 구간 보호 | 알려진 약점 |
|------|------|----------------|-------------|
| 2G | 망이 가입자만 인증(단방향(One-way Authentication)). 망 인증(Network Authentication)은 3G부터 도입 | 암호화. 오래된 알고리즘은 약함 | 단말이 망을 인증하지 않아 가짜 기지국(False Base Station)이 쉬움. 공격자가 상위 세대를 방해해 단말을 2G로 내리는 다운그레이드 공격 |
| 4G | 단말과 망의 상호 인증 | 제어 신호(NAS:Non-Access Stratum·RRC:Radio Resource Control)의 무결성·재전송 방지(원칙적 적용, 명시된 예외 있음), 제어 신호와 사용자 데이터의 암호화 기능 정의(적용은 사업자 정책) | 일반 사용자 평면(User Plane) 데이터에는 무결성 보호가 적용되지 않음(일부 후속 확장의 선택적 지원뿐). 암호화돼도 변조 탐지는 되지 않는다. 최초 접속(Initial Attach) 등 일부 절차에서 가입자 식별자(IMSI:International Mobile Subscriber Identity)의 가입자 부분(MSIN)이 평문으로 나갈 수 있음 |
| 5G | 상호 인증, 홈 망의 인증 확인 강화(Increased Home Control) | 4G 수준에 더해 사용자 데이터 무결성(User Plane Integrity Protection)·재전송 방지를 규격에 정의. 기지국은 지원해야 하지만 실제 활성화는 단말 능력(UE Security Capabilities)과, 망 정책·사업자 설정을 반영해 세션 관리 기능(SMF:Session Management Function)이 전달하는 세션별 보안 정책(Security Policy)에 따름 | 가입자 영구 식별자(SUPI:Subscription Permanent Identifier)를 숨겨 보내는 구조(SUCI:Subscription Concealed Identifier)가 있지만, 홈 망 공개키(Home Network Public Key)가 USIM(Universal Subscriber Identity Module)에 설정되지 않으면 보호가 없는 null scheme이 쓰여 SUPI가 보호되지 않을 수 있음 → [01-03 SUCI Null Scheme](../../5g-security/security-risks/01-ue-privacy/01-01-SUPI_Exposure.md). 가짜 기지국·전파 방해는 여전함 |

- 위 표는 세대별 경향을 단순화한 것이다. 기준 규격은 *3GPP TS 33.501 V19.7.0 (Release 19)* 이고, 세부 기능과 위협은 [5G Security](../../5g-security/README.md)에 있다. 가짜 기지국은 [01-05 False Base Station](../../5g-security/security-risks/01-ue-privacy/01-05-False_Base_Station.md), 식별자 수집(IMSI Catching)은 [01-02 IMSI-SUPI Catching](../../5g-security/security-risks/01-ue-privacy/01-05-False_Base_Station.md), 무선 방해는 [03-01 RF Jamming](../../5g-security/security-risks/03-ran-security/03-01-RF_Jamming.md)에 있다.
- 기업 관점에서는 셀룰러를 **외부 사업자 망**으로 본다. 휴대 기기의 업무 접근은 단말 관리(MDM:Mobile Device Management)와 원격 접속 통제로 보호하고, 업무 단말에서 2G 사용을 끌 수 있으면 끈다.
- 기업이 직접 운영하는 사설 이동통신망(Private 5G 등)은 기지국·코어 장비와 SIM 관리까지 조직의 책임이 된다. 장비 강화와 관리망 분리는 다른 네트워크 장비와 같다.

### 3.9 어디에 쓰이는가

| 영역 | 이 문서의 개념이 쓰이는 곳 |
|------|---------------------------|
| Web·개발 | 공용 Wi-Fi에서도 안전하도록 애플리케이션 통신을 TLS(Transport Layer Security)로 보호, 모바일 앱이 망을 믿지 않는 설계 → [Web & Application Security](../web-app-security/README.md) |
| Cloud | 무선 접속점·IoT 기기의 클라우드 관리 도구, 클라우드 기반 무선 인증 서비스, 지점 무선망의 중앙 관리 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 가입자 인증, 무선 구간 암호화·무결성, 가입자 식별자 보호, 가짜 기지국, 사설 5G → [5G Security](../../5g-security/README.md) |
| AI | 무선 센서·카메라에서 모은 학습 데이터(Training Data)의 무결성, 무선 신호 분석에 쓰는 탐지 모델, 엣지 추론(Inference) 기기의 무선 연결 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

무선에서는 **공격자가 건물에 들어올 필요가 없다.** 주차장, 옆 건물, 같은 카페에서 공격이 시작된다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 업무망에 WPA2 개인용과 짧은 공용 비밀번호 사용 | 핸드셰이크를 수집한 공격자가 오프라인으로 비밀번호를 풀어 업무망 접속 | 기업용 인증(EAP-TLS), 개인용이 불가피하면 WPA3와 긴 무작위 비밀번호 |
| 기업용 무선의 서버 인증서 검증을 끔 | Evil Twin의 가짜 인증 서버에 자격 증명 노출 | 신뢰할 인증 기관·서버 이름을 단말에 고정 |
| WEP·TKIP나 WPS를 켜 둠 | 짧은 시간에 키나 비밀번호가 풀림 | 구형 방식·WPS 끄기, 구형 기기는 교체나 격리 |
| WPA3 전환 모드를 업무망에 계속 사용 | 단말이 WPA2로 유도되어 보호가 약해짐 | WPA3 전용 망, 구형 단말은 별도 망 |
| 관리 프레임 보호를 끔 | 접속 해제 위조로 통신 방해와 가짜 망 유도 | PMF 사용(WPA3 필수) |
| 손님망을 업무망과 같은 영역에 연결 | 방문객 기기가 내부 서버에 닿음 | 손님망 분리, 인터넷만 허용, 손님끼리 차단 |
| 망 이름 숨기기·링크 주소 필터링을 보안 수단으로 믿음 | 쉽게 우회되고 관리 부담만 남음 | 암호화와 인증으로 보호, 필터링은 보조 수단으로만 |
| 무선 침입 탐지 없이 운영 | 불법 접속점·가짜 접속점을 모름 | 무선 침입 탐지, 정기 현장 점검 |
| IoT·Bluetooth 기기를 업무망에 붙임 | 갱신이 어려운 기기의 취약점이 업무망 발판이 됨 | IoT 전용 망, 필요한 흐름만 허용 |
| Bluetooth를 항상 검색 가능 상태로 둠 | 근처 공격자가 기기를 찾고 구현 취약점을 공격 | 검색 가능 상태 최소화, 펌웨어 갱신, 쓰지 않을 때 끄기 |
| 위성 위치 신호만으로 시간·위치를 판단 | 위조 신호로 시간이 틀어지고 인증서·로그 판단이 흔들림 | 여러 시간원, 이상 변화 감시 |
| 휴대 기기 업무 접근을 망 종류로 판단 | 사업자 망·공용 Wi-Fi에서 똑같이 위험 | 단말 관리와 원격 접속 통제, 애플리케이션 계층 암호화 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 Wi-Fi 키 구조와 핸드셰이크

| 키 | 만드는 방법 | 쓰임 |
|----|-------------|------|
| PMK(Pairwise Master Key) | WPA2 개인용은 비밀번호와 망 이름에서 PBKDF2(Password-Based Key Derivation Function 2)로 계산, 기업용은 EAP 인증 결과에서, WPA3 개인용은 SAE 교환 결과에서 얻음 | 아래 키를 만드는 바탕 |
| PTK(Pairwise Transient Key) | PMK와 양쪽이 보낸 임의값(Nonce), 양쪽 링크 주소로 계산 | 이 단말과 접속점 사이의 유니캐스트 암호화·무결성 |
| GTK(Group Temporal Key) | 접속점이 만들어 핸드셰이크 세 번째 메시지에 담아 전달. PTK에서 나온 키 암호화 키(KEK:Key Encryption Key)로 보호 | 브로드캐스트·멀티캐스트 프레임 보호 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant S as 단말
    participant A as 접속점
    Note over S,A: 양쪽이 같은 PMK를 가진 상태
    A->>S: 1. 접속점 임의값
    S->>A: 2. 단말 임의값 + 무결성 값
    A->>S: 3. GTK(암호화) + 무결성 값
    S->>A: 4. 확인
    Note over S,A: PTK·GTK로 암호화 통신 시작
```

텍스트 설명: 단말과 접속점은 이미 같은 PMK를 가진 상태에서 4단계 핸드셰이크를 한다. 접속점과 단말이 각자 임의값을 보내면 양쪽이 PMK와 두 임의값으로 같은 PTK를 계산하고, 메시지의 무결성 값(MIC)으로 상대가 같은 PMK를 가졌음을 확인한다. 세 번째 메시지에서 접속점이 그룹 키(GTK)를 암호화해 넘기고, 네 번째 메시지로 확인을 마친 뒤 암호화 통신을 시작한다.

- **오프라인 추측이 되는 이유**: WPA2 개인용에서는 PMK가 비밀번호와 망 이름만으로 정해진다. 공격자는 1·2번 메시지를 포함한 핸드셰이크(임의값과 무결성 값)를 엿들어 저장한 뒤, 비밀번호 후보마다 PMK·PTK·무결성 값(MIC:Message Integrity Code)을 계산해 맞는지 확인할 수 있다. 또 PMK 캐시를 식별하는 값(PMKID)이 일부 구현에서 접속 과정에 노출되어, 핸드셰이크 전체 없이도 추측 재료가 되기도 한다. PMKID가 모든 접속점의 특정 메시지에 항상 실리는 것은 아니다.
- SAE는 비밀번호 기반 키 교환(Password-Authenticated Key Exchange)이라 엿들은 교환만으로 비밀번호 후보를 반복 검증하기 어렵게 설계되었다. 실행마다 새 PMK를 만들어, 이전 세션의 키나 장기 비밀번호가 나중에 새도 과거 세션의 키를 되살리기 어렵다(전방향 안전성(Forward Secrecy)). 이 성질은 구현이 임시 비밀값과 세션 키를 제대로 폐기할 때 성립한다.
- 기업용에서는 일반적으로 PMK가 사용자·세션별 EAP 인증 결과에서 나오므로 같은 방식으로 다른 사용자의 통신을 풀 수 없다. 다만 PMK 캐싱과 빠른 로밍(Fast Roaming)에서 키가 공유되는 범위는 따로 확인한다. 개인용 WPA2에서는 같은 비밀번호를 아는 사람이 다른 단말의 핸드셰이크를 엿들으면 그 단말의 통신을 풀 수 있다.

### 5.2 Bluetooth 페어링 방식

Bluetooth의 현대 페어링(BR/EDR의 Secure Simple Pairing, LE의 LE Secure Connections)은 타원 곡선 디피-헬먼(ECDH:Elliptic Curve Diffie-Hellman) 키 합의를 쓰고, 기기 입출력 능력(IO Capabilities)에 따라 확인 방식(Association Model)을 고른다.

| 확인 방식 | 동작 | 중간자 공격 보호 |
|-----------|------|------------------|
| Numeric Comparison | 양쪽 화면에 같은 숫자가 뜨는지 사용자가 확인 | 있음 (사용자가 실제로 비교할 때) |
| Passkey Entry | 한쪽에 표시된 숫자를 다른 쪽에 입력 | 있음 |
| Just Works | 확인 없이 진행(화면·키 없는 기기) | 없음 |
| Out of Band | NFC 같은 다른 통로로 정보를 교환 | 그 다른 통로가 안전한 만큼 |

- 저전력 기기의 예전 방식(LE Legacy Pairing)은 ECDH를 쓰지 않아 엿듣기에 대한 방어가 없고, 임시 키(Temporary Key)가 없거나 짧은 사용자 입력값에 의존해 페어링을 엿들은 공격자가 키를 추측할 수 있다. 가능하면 Secure Connections만 허용하는 모드를 쓴다.
- 페어링 방식은 기기 둘 중 약한 쪽의 능력으로 정해진다. 화면이 없는 기기는 Just Works가 되기 쉬우므로, 페어링을 안전한 장소에서 하고 페어링 허용 시간을 짧게 둔다.

### 5.3 규격과 지침

| 문서 | 내용 |
|------|------|
| *IEEE 802.11* | 무선 LAN. 보안 기능(강건한 보안 네트워크(Robust Security Network), 관리 프레임 보호 등)이 개정판을 거쳐 본 규격에 통합됨 |
| WPA3 규격 (Wi-Fi Alliance) | WPA3 개인용·기업용, SAE, PMF 필수 등 인증 프로그램 요구 |
| *RFC 8110* (Informational) | OWE. Enhanced Open의 바탕 |
| *IEEE 802.1X* | 기업용 무선 인증의 포트 기반 접근 통제 |
| *IEEE 802.15.4* | 저전력 근거리 무선. Zigbee의 물리·링크 계층 |
| *IEEE 802.11bb* | 빛을 이용한 무선 통신(Li-Fi) |
| *NIST SP 800-153* | WLAN(Wireless Local Area Network) 보안 지침. 표준 구성, 정기 점검, 무선 모니터링 |
| *NIST SP 800-121 Rev. 2 Update 1* | Bluetooth 보안 지침(Guide to Bluetooth Security). 보안 모드, 페어링, 위협과 대응 |
| *NIST SP 800-94* | 무선 IDPS(Intrusion Detection and Prevention System)를 포함한 침입 탐지·차단 지침(Guide to Intrusion Detection and Prevention Systems) |
| *NIST SP 800-124 Rev. 2* | 기업 환경의 모바일 기기 보안 관리 지침(Guidelines for Managing the Security of Mobile Devices in the Enterprise) |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 보안 구조와 절차(Security architecture and procedures for 5G System). 4G는 *3GPP TS 33.401* |

- Wi-Fi Alliance 인증에서 6 GHz 대역을 쓰는 기기는 WPA3나 Enhanced Open을 써야 하고, WPA2 같은 구형 방식은 허용되지 않는다. 기업용의 192비트 보안 모드는 6 GHz에서도 선택 기능이다.
- WPA2·WPA3는 IEEE 규격이 아니라 인증 프로그램 이름이다. 점검 보고서에는 "WPA3"와 함께 실제 설정(SAE, PMF 필수 여부, 전환 모드 여부, 암호 묶음)을 적는다.

### 5.4 점검 증거

| 점검 항목 | 확인할 증거 | 흔한 결함 |
|-----------|------------|-----------|
| 보안 방식 | 망 이름별 보안 방식, 전환 모드, PMF 설정, WPS 상태 | 업무망 WPA2 개인용, WPS 켜짐, PMF 끔 |
| 인증 | 기업용 EAP 방식, 단말의 서버 인증서 검증 설정, 개인용 비밀번호 길이·교체 이력 | 검증 끔, 수년간 같은 공용 비밀번호 |
| 망 분리 | 망 이름과 영역(VLAN) 대응, 손님망 허용 흐름, 손님끼리 차단 | 손님망에서 내부 주소 접근 가능 |
| 신호 범위 | 현장 측정 결과, 건물 밖 신호 세기 | 주차장·인접 건물에서 업무망 접속 가능 |
| 무선 침입 탐지 | 승인 접속점 목록, 탐지 경보와 처리 기록 | 목록 없음, 경보 미처리 |
| 접속점 관리 | 펌웨어 판, 관리 화면 접근 경로, 관리 계정 | 기본 계정, 사용자망에서 관리 화면 접근 |
| 근거리 무선 | Bluetooth·Zigbee 기기 목록, 페어링 방식, 펌웨어, 망 분리 | IoT 기기가 업무망에 섞임, 공개 기본 키 사용 |
| 모바일 기기 | 단말 관리 적용률, 업무 접근 조건, 2G 비활성화 가능 여부 | 관리되지 않는 개인 기기의 업무 접근 |

## 관련 문서

- 이전: [Secure Communication Channels](secure-communication-channels.md)
- 다음: [Network Virtualization & Edge](network-virtualization-edge.md)
- 기업용 무선 인증 구조: [Network Access Control & Endpoint Security](network-access-control.md)
- 망 분리 설계: [Network Segmentation](../security-architecture/network-segmentation.md)
- 5G 위협과 보안 기능: [5G Security](../../5g-security/README.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *IEEE 802.11*, WPA3 규격(Wi-Fi Alliance), *RFC 8110* | Wi-Fi 보안 방식, SAE, 관리 프레임 보호, Enhanced Open |
| *IEEE 802.1X*, *IEEE 802.15.4*, *IEEE 802.11bb* | 기업용 인증, Zigbee 하위 계층, Li-Fi |
| *NIST SP 800-153*, *NIST SP 800-94* | 무선 LAN 보안, 무선 침입 탐지 |
| *NIST SP 800-121 Rev. 2 Update 1* | Bluetooth 페어링과 위협 |
| *NIST SP 800-124 Rev. 2* | 모바일 기기 관리 |
| *3GPP TS 33.501 V19.7.0 (Release 19)*, *3GPP TS 33.401* | 셀룰러 인증과 무선 구간 보호 |

- 질문 표, 유선·무선 비교 표, 보호 지점 그림·표, 보안 방식 변화 표, 개인용·기업용 표, 무선 공격 표와 Evil Twin 흐름, 설계·운영 표, 근거리 무선 표, 위성·기타 무선 표, 세대별 셀룰러 표, 실수 표, 키 구조 표와 핸드셰이크 그림, 페어링 방식 표, 점검 표는 위 자료와 업계 통용 개념을 재구성한 해설이다.
