# Network Security in Practice (네트워크 보안 실무 적용)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, 3GPP=3세대 이동통신 표준화 기구

## 1. 개요 (What)

이 문서는 [Network Security Fundamentals](network-security-fundamentals.md)부터 [Network Monitoring & Operations](network-monitoring-operations.md)까지의 내용을 **실제 시스템의 네트워크에 어떻게 겹쳐 보고, 어떻게 점검하는가**를 다룬다.
새로운 기술 사실을 더하지 않고, 앞 문서들을 Web·Cloud·5G·AI 환경과 점검 절차로 잇는 지도 역할을 한다.

도시에 비유하면 앞 문서들이 도로 구조, 신호 체계, 검문소, 출입 통제, 외부 도로, 무선 통신, 가상 차선, 범죄 유형, 관제 센터를 하나씩 설명했다면, 이 문서는 주거지·공항·항만·연구 단지마다 그것들을 어떻게 배치하는지, 그리고 정기 안전 점검을 어떤 순서로 하는지를 정리한다.

| 질문 | 먼저 볼 문서 |
|------|-------------|
| 이 시스템의 데이터는 어떤 계층·평면·흐름으로 오가는가? | [01 Network Security Fundamentals](network-security-fundamentals.md) |
| 각 구간은 어떤 프로토콜로 보호되고, 보호는 어디서 끝나는가? | [02 Secure Network Protocols](secure-network-protocols.md) |
| 흐름을 통제하는 장비는 어디에 있고, 우회 경로는 없는가? | [03 Network Components & Devices](network-components.md) |
| 누가 어떤 기기로 붙는가? | [04 Network Access Control & Endpoint Security](network-access-control.md) |
| 원격·외부·제3자 경로는 무엇이 있는가? | [05 Secure Communication Channels](secure-communication-channels.md) |
| 무선 구간은 어떻게 보호되는가? | [06 Wireless & Mobile Network Security](wireless-security.md) |
| 가상 네트워크와 엣지는 어떻게 나뉘었는가? | [07 Network Virtualization & Edge](network-virtualization-edge.md) |
| 어떤 공격에 노출되어 있는가? | [08 Network Attacks](network-attacks.md) |
| 이상한 흐름과 구성 변화가 보이는가? | [09 Network Monitoring & Operations](network-monitoring-operations.md) |

- 영역 나누기의 설계 원칙은 [Network Segmentation](../security-architecture/network-segmentation.md)에, 아키텍처 전체의 리뷰 방법은 [Security Architecture in Practice](../security-architecture/security-architecture-in-practice.md)에 있다. 이 문서의 점검은 그 리뷰의 네트워크 부분을 자세히 본다.

## 2. 배경 / 원리 (Why & How)

### 2.1 다섯 가지 묶음

앞 문서들의 질문은 다섯 묶음으로 줄일 수 있다. 영역별 적용과 점검은 모두 이 묶음의 조합이다.

| 묶음 | 핵심 질문 | 문서 |
|------|-----------|:---:|
| 흐름 | 무엇이 어디서 어디로 흐르고, 어떤 흐름만 허용되는가 | [01](network-security-fundamentals.md), [07](network-virtualization-edge.md) |
| 보호 | 각 구간은 암호화·무결성(Integrity)·상대 인증(Peer Authentication)으로 보호되고, 보호가 끝나는 지점은 어디인가 | [02](secure-network-protocols.md), [05](secure-communication-channels.md), [06](wireless-security.md) |
| 통제 지점 | 흐름을 판단하는 장비·정책은 어디에 있고, 우회 경로는 없는가 | [03](network-components.md), [04](network-access-control.md), [07](network-virtualization-edge.md) |
| 위협 | 어떤 공격이 가능하고, 그 조건을 없앴는가 | [08](network-attacks.md) |
| 관찰·유지 | 흐름과 구성 변화가 보이고, 의도한 상태가 유지되는가 | [09](network-monitoring-operations.md) |

### 2.2 점검은 언제 하는가

| 시점 | 점검의 초점 |
|------|-------------|
| 설계 | 영역 분리, 외부 연결 목록, 보호 구간, 관리 경로 |
| 도입·변경 | 새 장비·새 외부 연결·새 무선망·새 클라우드 연결의 구성과 기본값 |
| 정기 | 규칙 정리, 노출 서비스, 예외 만료, 제3자 연결, 장비 수명주기(Lifecycle)와 패치 |
| 사고 후 | 공격이 지나간 경로, 보이지 않았던 구간, 탐지되지 않은 이유 |

## 3. 상세 (Details)

### 3.1 Web·API

| 볼 곳 | 확인할 것 | 문서 |
|-------|-----------|------|
| 공개 접점 | CDN(Content Delivery Network)·WAF(Web Application Firewall) 뒤의 원본 서버(Origin Server)가 직접 노출되지 않는가 | [07 3.9 CDN](network-virtualization-edge.md#39-cdn) |
| 부하 분산기(Load Balancer)·프록시 | TLS(Transport Layer Security)가 끝나는 지점 뒤의 구간은 누가 보호하는가, 출발지 정보 헤더를 믿는 범위는 맞는가 | [03 3.2 프록시와 부하 분산기](network-components.md#32-프록시와-부하-분산기), [02 3.3 TLS의 위치와 한계](secure-network-protocols.md#33-tls의-위치와-한계) |
| 서비스 사이 | 서버·서비스 사이의 East-West 흐름이 필요한 것만 허용되는가 | [07 3.4 분산 방화벽](network-virtualization-edge.md#34-분산-방화벽) |
| 관리 | 관리 화면과 배포 경로가 일반 경로와 분리되었는가 | [05 3.4 관리 기능의 원격 접근](secure-communication-channels.md#34-관리-기능의-원격-접근) |
| 가용성(Availability) | 서비스 거부(DoS:Denial of Service) 대비가 있는가, 외부 방어 서비스로 전환하는 방식(이름 해석(Name Resolution) 변경·경로 우회 등)과 전환 권한·연락 체계가 정해져 있는가 | [08 3.6 서비스 거부와 증폭](network-attacks.md#36-서비스-거부와-증폭), [09 3.6 외부 보안 서비스](network-monitoring-operations.md#36-외부-보안-서비스) |

- HTTP·API 수준의 공격과 WAF 규칙은 [Web & Application Security](../web-app-security/README.md)에 있다.

### 3.2 Cloud

| 볼 곳 | 확인할 것 | 문서 |
|-------|-----------|------|
| 가상 네트워크 | 비공개 서브넷(Private Subnet)이라는 이름과 달리 인터넷 경로(주소 변환(Address Translation)·게이트웨이·프록시, IPv6(Internet Protocol version 6) 경로 포함)가 없는가, 접근 규칙에 전체 대역·과도한 포트 허용이 없는가 | [07 3.8 VPC](network-virtualization-edge.md#38-vpc) |
| 연결 | 사내망·다른 VPC(Virtual Private Cloud)·다른 클라우드와의 연결 목록, 연결 방식에 맞는 터널 보호·경로 필터링(Route Filtering), 연결된 영역의 범위 | [05 3.2 VPN](secure-communication-channels.md#32-vpn), [07 3.10 엣지 네트워크](network-virtualization-edge.md#310-엣지-네트워크) |
| 관리 | 관리 콘솔·API는 계정·인증·권한·다중 인증(MFA:Multi-Factor Authentication)이 주 통제임을 반영했는가. 관리 경로를 전용 경로·VPN(Virtual Private Network)·ZTNA(Zero Trust Network Access)로 제한하는 네트워크 통제는 보조로 유효하지만, 네트워크 위치만으로 관리 권한을 주지 않는가 | [05 3.4 관리 기능의 원격 접근](secure-communication-channels.md#34-관리-기능의-원격-접근) |
| 출구 | 서버의 외부 목적지가 제한되는가 | [07 3.10 엣지 네트워크](network-virtualization-edge.md#310-엣지-네트워크) |
| 가시성 | 흐름 기록(Flow Log)이 켜져 있고 중앙에 모이는가 | [09 3.1 가시성 데이터 원천](network-monitoring-operations.md#31-가시성-데이터-원천) |

- 사업자별 구성 상세는 [Cloud Network Security](../../cloud-security/network-security/README.md)에 있다.

### 3.3 5G

| 볼 곳 | 확인할 것 | 문서 |
|-------|-----------|------|
| 무선 구간 | 셀룰러 세대별 보호와 그 한계를 이해하고, 업무 단말의 망 설정을 관리하는가 | [06 3.8 셀룰러 네트워크](wireless-security.md#38-셀룰러-네트워크) |
| 기지국–코어 구간 | 규격의 보호 구현 요구와 실제 적용 설정을 구분해 확인했는가 | [05 3.6 데이터 통신 회선](secure-communication-channels.md#36-데이터-통신-회선), [05 5.3 보호가 끝나는 지점](secure-communication-channels.md#53-보호가-끝나는-지점) |
| 가상화 코어 | NFV(Network Functions Virtualization) 관리·오케스트레이션과 가상화 계층의 보호, 기능 배치 기준 | [07 3.7 NFV](network-virtualization-edge.md#37-nfv) |
| 운영관리망 | 장비 관리 경로의 분리, 대역 외 관리(Out-of-band Management), 제조사 원격 유지보수 경로 | [07 3.1 물리 분리](network-virtualization-edge.md#31-물리-분리), [05 3.7 제3자 연결](secure-communication-channels.md#37-제3자-연결) |
| 사업자 간 연결 | 경로 필터링, RPKI(Resource Public Key Infrastructure) 출발지 검증(Route Origin Validation), 위조 출발지 주소 검증(비대칭 경로(Asymmetric Routing)에서 엄격한 검증(Strict uRPF)이 정상 트래픽을 버리지 않는지 포함) | [08 3.7 라우팅 공격](network-attacks.md#37-라우팅-공격) |

- 5G 고유의 위협과 3GPP 보안 기능은 [5G Security](../../5g-security/README.md)에 있다. 기준 규격은 *3GPP TS 33.501 V19.7.0 (Release 19)* 이다.

### 3.4 AI

| 볼 곳 | 확인할 것 | 문서 |
|-------|-----------|------|
| 학습·추론(Inference) 클러스터 | 고속 연결망(RDMA:Remote Direct Memory Access 등)이 업무망과 분리되었는가 | [07 3.11 융합 프로토콜](network-virtualization-edge.md#311-융합-프로토콜) |
| 추론 엔드포인트(Inference Endpoint) | 공개 범위, 인증·요청량 제한, 대량 요청 대비, CDN·게이트웨이 뒤 추론 서버의 직접 노출 방지 | [07 3.9 CDN](network-virtualization-edge.md#39-cdn), [08 3.6 서비스 거부와 증폭](network-attacks.md#36-서비스-거부와-증폭) |
| 모델·데이터 저장소 | 모델 가중치(Weight)·체크포인트·학습 데이터(Training Data) 저장소에 닿는 네트워크 경로와 외부 반출 경로가 제한되는가 | [07 3.10 엣지 네트워크](network-virtualization-edge.md#310-엣지-네트워크), [AI Security](../../ai-security/README.md) |
| 외부 모델 API | 나가는 흐름의 목적지 제한과 기록 | [07 3.10 엣지 네트워크](network-virtualization-edge.md#310-엣지-네트워크), [09 3.1 가시성 데이터 원천](network-monitoring-operations.md#31-가시성-데이터-원천) |
| 데이터·모델 공급자 | 데이터·모델 공급자의 연결 경로와 범위 | [05 3.7 제3자 연결](secure-communication-channels.md#37-제3자-연결) |

- AI 시스템 고유의 위협은 [AI Security](../../ai-security/README.md)에 있다.

### 3.5 네트워크 보안 점검 절차

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["1 범위·승인"] --> I["2 자료 수집<br>구성도·장비·연결 목록"]
    I --> E["3 노출 확인<br>외부·내부"]
    E --> C["4 통제별 점검<br>01~09 질문"]
    C --> T["5 시험<br>승인 범위 안"]
    T --> F["6 발견사항 정리"]
    F --> R["7 조치 확인<br>재점검"]
```

텍스트 설명: 점검은 범위를 정하고 서면 승인을 받는 데서 시작한다. 구성도·장비 목록·외부 연결 목록 같은 자료를 모으고, 외부와 내부에서 실제로 노출된 서비스와 경로를 확인한 뒤, 문서별 질문으로 통제를 하나씩 점검한다. 필요한 부분은 승인된 범위에서 시험하고, 발견사항(Findings)을 근거·위험·권고와 함께 정리하며, 조치 뒤 재점검(Retest)으로 닫는다. 이 그림은 설명용 절차이며, 조직과 점검 목적에 따라 단계를 줄이거나 나눈다.

| 단계 | 할 일 | 산출물 |
|------|-------|--------|
| 1 범위·승인 | 대상 주소 대역·도메인·장비·클라우드 계정, 제외 대상, 허용·금지 시험 기법, 시험 시간과 중단 조건, 운영 영향 시 연락 절차, 사업자·클라우드 같은 제3자 자산의 별도 승인 | 서면 승인서(Written Authorization), 범위 문서 |
| 2 자료 수집 | 네트워크 구성도, 장비·회선 목록, 외부·제3자 연결 목록, 방화벽 정책, 무선망 목록 | 자료 목록과 누락 표시 |
| 3 노출 확인 | 외부 스캔, 내부 영역 간 도달 가능성(Reachability) 확인, 문서에 없는 경로 찾기 | 실제 노출 목록, 문서와의 차이 |
| 4 통제별 점검 | [5.1 문서별 핵심 점검 질문](#51-문서별-핵심-점검-질문)을 기준으로 구성과 증거 확인 | 점검표 |
| 5 시험 | 2계층 공격 방지, 영역 간 차단, 원격 접속 범위, 탐지 경보 발생 여부를 시험 | 시험 기록 |
| 6 발견사항 정리 | 근거·영향·가능성·권고·관련 통제 | 발견사항 목록 |
| 7 조치 확인(Remediation Verification) | 권고 조치 뒤 같은 방법으로 다시 확인 | 재점검 결과 |

- 시험의 승인과 범위는 [Network Attacks 5.3 시험](network-attacks.md#53-시험)의 원칙을 따른다. 위험 등급을 매기는 방법은 [Threat Modeling](../threat-modeling/README.md)의 위험 평가(Risk Assessment)를 쓴다.
- 구성도와 실제가 다르다는 사실 자체가 중요한 발견이다. 문서에 없는 경로가 공격 경로가 되는 경우가 많다.

### 3.6 발견사항 정리 예

아래는 형식을 보이기 위한 가상의 예다.

| ID | 발견 | 근거 | 영향 | 권고 | 관련 문서 |
|----|------|------|------|------|-----------|
| N-01 | 사용자망에서 서버망 관리 포트(원격 관리)로 직접 접속 가능 | 영역 간 도달성 시험 결과, 방화벽 규칙 번호 | 사용자 단말이 침해되면 관리 서비스의 취약점(Vulnerability) 악용이나 관리 계정 탈취(Account Takeover)를 거쳐 서버 관리 권한으로 번질 가능성 | 관리 접근을 승인된 점프 서버(Jump Server)나 전용 관리망 경유로 제한하고, 사용자망에서 관리 포트로 가는 불필요한 규칙 제거. 관리 계정에 다중 인증과 접근 기록 적용 | [05 3.4](secure-communication-channels.md#34-관리-기능의-원격-접근), [Network Segmentation](../security-architecture/network-segmentation.md) |
| N-02 | 회의실 유선 포트가 인증 없이 사용자망에 연결 | 포트 접속 시험, 스위치 설정 | 포트가 연결된 영역의 통제 수준에 따라 외부인 기기가 내부 자원에 접근할 위험 | 업무용 유선 포트에 *IEEE 802.1X* 기반 사용자·기기 인증 적용, 인증이 어려운 예외 기기는 별도 제한 영역과 접근 정책으로 격리, 미사용 포트 비활성화 | [04 3.1](network-access-control.md#31-포트-기반-접근-통제) |
| N-03 | 유지보수 업체 VPN 계정이 쓰지 않는 기간에도 활성, 업체 공용 계정 사용, 접속 출발지 제한 없음 | VPN 계정 목록, 접속 기록 | 업체 계정이 탈취되면 지속적인 무단 접근 경로가 될 수 있고, 공용 계정이라 행위자 추적이 어려움 | 작업 승인·유지보수 일정에 연동한 기한부 활성화, 기술자 개인 계정·다중 인증, 접속 출발지·대상 시스템·허용 시간 제한, 세션·작업 기록 보관 | [05 3.7](secure-communication-channels.md#37-제3자-연결) |
| N-04 | 서버망에서 인터넷으로 나가는 흐름 전체 허용 | 출구 방화벽 규칙, 흐름 기록 | 서버가 침해되면 명령 서버(Command and Control Server) 통신·데이터 유출·외부 스캔에 악용될 수 있음 | 서버의 업무 목적에 필요한 외부 목적지·포트·프로토콜만 허용, 가능한 웹 통신은 승인된 프록시·보안 게이트웨이 경유, 직접 인터넷 접속과 우회 경로 점검, 예외 규칙은 승인·기록 | [07 3.10](network-virtualization-edge.md#310-엣지-네트워크) |
| N-05 | 핵심 스위치 경보가 장비에만 남고 수집되지 않음 | 수집 대상 목록, 장비 설정 | 비정상 주소 이동·인증 실패·스패닝 트리 변화 같은 신호의 탐지와 사후 분석이 늦어짐 | 필요한 장비 기록·알림·인증 이벤트를 중앙 수집하고 시간 동기화, 경보 규칙과 담당자 지정 | [09 3.1](network-monitoring-operations.md#31-가시성-데이터-원천), [08 3.8](network-attacks.md#38-2계층-공격) |

- 발견사항은 **관찰한 사실(근거)과 판단(영향·권고)을 나눠** 쓴다. 근거에는 재현할 수 있는 정보(시험 방법, 설정 위치, 기록)를 남긴다.
- 권고는 "보안 강화" 같은 일반론 대신 바꿀 설정과 확인 방법을 적는다.
- 점검 질문의 "적용되는가"는 기능의 지원 여부, 활성화 상태, 적용 범위, 예외 설정, 실제 동작을 모두 확인한다는 뜻이다. "모든 포트"처럼 일률적인 요구 대신, 예외가 있으면 승인·범위 제한·보완 통제(Compensating Control)·정기 검토가 있는지 본다.
- 영향은 점검에서 확인한 가능성으로 쓴다. "침해 발생", "내부망 장악"처럼 실제로 일어난 일처럼 단정하지 않고, 상시 연결이나 포트 변화 같은 사실 하나만으로 결함이라 판단하지 않는다(그 상태가 업무상 승인되었는지, 다른 통제가 있는지 함께 본다).

## 4. 보안 관점 (Security Relevance)

네트워크 점검에서 반복되는 결함은 기술보다 **목록과 예외의 관리 실패**에서 나온다.

| 실수 | 결과 | 대응 |
|------|------|------|
| 구성도와 연결 목록을 갱신하지 않음 | 문서에 없는 경로가 점검과 감시에서 빠짐 | 변경 관리(Change Management)에 구성도·목록 갱신 포함, 노출 확인으로 대조 |
| 점검 범위를 인터넷 경계로 한정 | 내부 이동(Lateral Movement)과 내부 영역 간 노출을 놓침 | 내부 영역 간 도달성 시험을 점검 범위에 포함 |
| 예외 규칙·예외 계정에 만료일이 없음 | 임시 예외가 영구 경로가 됨 | 예외마다 담당자·사유·만료일, 정기 검토 |
| 보호 기능 이름만 확인하고 설정은 확인하지 않음 | "WPA3", "IPsec 적용"이라는 이름 뒤의 실제 설정이 약함 | 실제 설정값과 보호가 끝나는 지점을 확인 |
| 표준의 구현 요구를 실제 적용으로 간주 | 보호되지 않는 구간을 보호된 것으로 보고 | 세 단계를 나눠 확인: 규격·제품 사양(구현·지원 요구) → 실제 구성(활성화·적용 대상·예외) → 운영 검증(실제 트래픽·시험 결과로 의도한 보호가 동작하는지) |
| 제3자 연결을 점검에서 제외 | 가장 넓은 외부 경로가 빠짐 | 제3자 연결 목록과 계약을 점검 자료에 포함 |
| 발견사항을 조치하고 재점검하지 않음 | 조치가 실제로 효과가 있는지 모름 | 같은 방법으로 재점검, 결과 기록 |
| 탐지가 되는지 시험하지 않음 | 경보가 실제로 나지 않는 것을 사고 때 앎 | 점검 시험 때 경보 발생 여부도 함께 확인 |

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 점검 질문 |
|------|---------------|
| [01 Network Security Fundamentals](network-security-fundamentals.md) | IPv6가 쓰이는 구간과 주소 배정·경로·방화벽 정책을 파악하고 있으며, IPv4(Internet Protocol version 4)와 일관된 수준의 접근 통제와 감시가 적용되는가? 해당 구조의 데이터·제어·관리 평면(Management Plane)이 적절히 분리·보호되는가? East-West와 Egress 흐름과 그 통제 지점이 정의되어 있는가? |
| [02 Secure Network Protocols](secure-network-protocols.md) | 평문 관리·파일 전송 프로토콜이 불필요하게 쓰이지 않는가? 불가피한 예외는 접근 제한·전용망·보완 암호화로 보호되는가? 각 보호가 끝나는 지점 뒤의 구간은 따로 보호되는가? DNS·시간 동기화·라우팅마다 해당 보안 설정이 적용되고 검증되는가? |
| [03 Network Components & Devices](network-components.md) | 통제 장비를 우회하는 경로가 없는가? 방화벽·IPS(Intrusion Prevention System)·인증 시스템 같은 주요 통제의 장애 시 동작(fail-open·fail-closed)을 기능·트래픽별로 정하고, 승인된 시험 범위와 복구 계획에 따라 가용성과 보안 영향을 검증했는가? 지원이 끝난 장비는 보완 통제와 교체 계획이 관리되는가? 기본 계정과 관리 평면의 불필요한 노출이 없는가? |
| [04 Network Access Control & Endpoint Security](network-access-control.md) | 사용자 유선 포트와 무선 접속에 적절한 인증·접근 통제가 적용되는가? 802.1X 적용이 어려운 예외 기기는 별도 제한 영역과 보완 통제로 관리되는가? EAP(Extensible Authentication Protocol) 인증에서 단말이 인증 서버 인증서를 검증하고, AAA 통신 구간은 보호되는가? |
| [05 Secure Communication Channels](secure-communication-channels.md) | 원격 접속은 개인 계정·다중 인증과 좁은 범위로 제한되는가? 관리 접근은 전용 경로로만 되는가? 제3자 연결 목록과 기한부 활성화가 있는가? |
| [06 Wireless & Mobile Network Security](wireless-security.md) | 업무용 무선망이 기업용 인증(802.1X·EAP)을 쓰고, 단말이 EAP 인증에서 인증 서버 인증서(신뢰할 인증 기관·서버 이름)를 올바르게 검증하는가? 적용 대상 무선망에서 관리 프레임 보호가 정책대로 켜져 실제로 협상되는가? 손님·IoT(Internet of Things) 망이 업무망과 분리되었는가? 불법·가짜 접속점을 탐지하고 대응하는가? |
| [07 Network Virtualization & Edge](network-virtualization-edge.md) | VLAN(Virtual Local Area Network) 사이 흐름이 최소 허용으로 통제되는가? 오버레이·언더레이와 가상화 관리 도구가 보호되는가? 비공개 서브넷과 CDN 뒤 원본 서버에 인터넷에서 직접 닿지 않고 승인된 경로로만 접근되는가? Egress가 업무 목적에 따라 제한되는가? |
| [08 Network Attacks](network-attacks.md) | 스푸핑·2계층 공격 방지 기능(DHCP 응답 제한, ARP 검사, 포트당 주소 제한 등)이 네트워크 구조·포트 역할·위험에 맞게 적용되고, 신뢰 포트(Trusted Port) 같은 예외 설정이 맞는가? 조직의 공개 서비스가 반사·증폭 공격에 쓰일 수 있는 설정(외부에 불필요하게 열린 DNS 재귀 질의(Recursive DNS Query) 등)을 갖고 있지 않은가? 나가는 트래픽에 출발지 주소 검증을 적용하는가? 경로 정보를 받고 보내는 범위의 필터링과 RPKI 출발지 검증이 구성되어 있는가? |
| [09 Network Monitoring & Operations](network-monitoring-operations.md) | 보안상 중요한 내부 구간까지 흐름 기록이 위험에 맞는 범위로 수집·보존되는가? 주요 경보가 중앙에 모여 담당자에게 전달·처리되는가? 구성 백업·변경 승인·기준 구성(Baseline Configuration)과의 차이 탐지가 운영되는가? |

### 5.2 점검 자료 요청 목록

| 자료 | 쓰임 |
|------|------|
| 네트워크 구성도(물리·논리), 영역 정의 | 흐름·영역 확인, 실제와의 차이 확인 |
| 장비·회선 목록(제조사·모델·펌웨어·지원 상태) | 수명주기·패치·이중화 확인 |
| 방화벽·접근 목록 정책과 변경 기록 | 허용 흐름, 넓은 규칙, 예외 만료 확인 |
| 외부·제3자 연결 목록과 계약 | 원격·제3자 경로 범위 확인 |
| 원격 접속·VPN 계정 목록과 인증 설정 | 계정·다중 인증·범위 확인 |
| 무선망 목록과 보안 설정 | 보안 방식·인증·분리 확인 |
| 클라우드 가상 네트워크 구성(서브넷·경로·접근 규칙·연결) | 노출·출구·연결 확인 |
| 로그·흐름 기록 수집 대상과 보존 정책, 경보 규칙 | 가시성·탐지 확인 |
| 구성 기준과 차이 탐지 결과 | 구성 관리(Configuration Management) 확인 |
| 이전 점검·사고 보고서와 조치 결과 | 반복 결함, 조치 효과 확인 |

## 관련 문서

- 이전: [Network Monitoring & Operations](network-monitoring-operations.md)
- 영역 분리 설계: [Network Segmentation](../security-architecture/network-segmentation.md)
- 아키텍처 리뷰: [Security Architecture in Practice](../security-architecture/security-architecture-in-practice.md)
- 위험 평가: [Threat Modeling](../threat-modeling/README.md)
- 로드맵: [Network Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-41 Rev. 1*, *NIST SP 800-94*, *NIST SP 800-215* | 통제 장비·탐지·기업망 관점의 점검 항목 |
| *NIST SP 800-46 Rev. 2*, *NIST SP 800-189*, *NIST SP 800-128* | 원격 접속, 라우팅, 구성 관리 점검 항목 |
| *3GPP TS 33.501 V19.7.0 (Release 19)* | 5G 적용의 기준 규격 |

- 질문→문서 표, 다섯 묶음 표, 점검 시점 표, 영역별 점검 표, 점검 절차 그림·표, 발견사항 예, 실수 표, 문서별 점검 질문 표, 자료 요청 목록은 이 하위 영역의 01~09 문서를 재구성한 해설이다. 개별 기술 사실의 근거는 각 문서의 출처에 있다.
