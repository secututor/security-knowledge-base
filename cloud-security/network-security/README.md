# Cloud Network Security (클라우드 네트워크 보안)

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, IETF=인터넷 표준화 기구(Internet Engineering Task Force), RFC=IETF 표준 문서(Request for Comments), ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CIS=Center for Internet Security, OWASP=Open Worldwide Application Security Project

클라우드의 **가상 네트워크를 어떻게 나누고, 어떤 경로로 연결하고, 어디서 트래픽을 걸러 내고 검사하는가**를 다루는 하위 영역이다.
클라우드에서 네트워크는 장비를 설치해서가 아니라 관리 API와 설정으로 만들어지고 바뀐다. 그래서 같은 설계 원칙(분리, 최소 허용, 경계 검사)이라도 **구성 요소의 이름·평가 방식·기본값이 사업자마다 다르고**, 잘못된 규칙 하나가 곧바로 인터넷 노출이 된다.
중심 질문은 **어떤 자원이 어떤 네트워크에 놓이고, 누가 어떤 경로로 접근하며, 그 경로를 어느 통제가 막거나 기록하는가**다.

> 네트워크의 일반 개념(계층 모델, 프로토콜, 방화벽(Firewall) 종류, 분리 기술, 공격 유형)은 [Network Security](../../security-fundamentals/network-security/README.md)에 있다. 영역 분리 설계 원칙은 [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md)이 다룬다. 이 하위 영역은 그 개념이 **클라우드의 가상 구성 요소로 어떻게 구현되고, 사업자와 고객의 경계에서 무엇이 달라지는가**를 다룬다.

---

## 1. 클라우드 네트워크 보안 지도

### 1.1 구조를 만들고 → 통제를 걸고 → 가시성을 확보한다

| 활동 | 질문 | 대표 구성 요소 | 문서 |
|------|------|----------------|:---:|
| 구조 (Architecture) | 자원을 어떤 네트워크에 두고 어떻게 연결하는가? | 가상 사설 네트워크, 서브넷, 라우팅, 피어링, 전송 허브(Transit Hub), 사설 엔드포인트(Private Endpoint), DHCP 옵션, DNS, 사업자 VPN, 전용 회선(Dedicated Connection) | [01](cloud-network-architecture.md) |
| 통제 (Controls) | 어떤 트래픽을 허용·차단·검사하는가? | 보안 그룹(Security Group), 네트워크 ACL(Access Control List), 클라우드 방화벽, 트래픽 미러링(Traffic Mirroring), 인라인 검사(Inline Inspection), 지오펜싱(Geofencing), 점프 서버(Jump Server), 관리형 WAF(Web Application Firewall), 부하 분산기(Load Balancer), API 게이트웨이, DDoS(Distributed Denial of Service) 방어 | [02](cloud-network-controls.md) |
| 가시성 (Visibility) | 무엇이 흘렀고 누가 변경했는가? | 흐름 기록(Flow Log), 관리 평면(Management Plane) 감사 기록(Audit Log), 탐지 규칙(Detection Rule) | [Cloud Security Operations](../cloud-security-operations/README.md) |

- 구조 안에서도 **분할(주소·서브넷), 라우팅(경로), 트래픽 필터링(허용·차단), 사설 연결, 트래픽 가시성(기록·복제)** 은 서로 다른 통제 영역이다. 한 구성 요소가 여러 영역에 걸쳐도 각각의 효과와 한계를 따로 확인한다.
- 두 활동은 이 지식베이스가 문서 배치를 위해 나눈 관점이며 특정 표준의 공식 단계가 아니다. 실제로는 구조가 통제의 위치를 정하고(예: 서브넷 경계가 네트워크 ACL의 적용 범위), 통제의 한계가 구조를 바꾼다(예: 검사 장비를 지나가게 경로를 다시 설계).

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    I["인터넷<br>사용자·공격자"] --> E["엣지<br>DDoS 방어·WAF<br>LB·API 게이트웨이"]
    E --> V["가상 사설 네트워크<br>서브넷·라우팅"]
    V --> W["워크로드<br>보안 그룹·ACL"]
    O["온프레미스<br>사업자 VPN·전용 회선"] --> V
    W --> M["관리형 서비스<br>사설 엔드포인트"]
    V --> X["다른 네트워크<br>피어링·전송 허브"]
```

텍스트 설명: 인터넷에서 들어오는 트래픽은 먼저 엣지(DDoS 방어, WAF, 부하 분산기, API 게이트웨이)에서 걸러진 뒤 가상 사설 네트워크의 서브넷과 라우팅을 따라 워크로드에 닿는다. 워크로드 앞에는 보안 그룹과 네트워크 ACL이 있다. 온프레미스(On-premises)는 사업자 VPN이나 전용 회선으로 가상 사설 네트워크에 붙고, 다른 네트워크와는 피어링이나 전송 허브로 이어진다. 워크로드가 관리형 서비스(Managed Service)에 접근하는 경로는 사설 엔드포인트로 좁힐 수 있다. 이 그림은 설명용 모델이며 모든 사업자의 구성 이름과 같지 않다.

### 1.2 클라우드에서 달라지는 것

| 일반 환경 | 클라우드에서 | 보안에 미치는 영향 |
|---------|------------|-------------------|
| 네트워크는 장비를 설치·배선해 구성 | 가상 네트워크·라우팅·규칙이 관리 API와 코드로 만들어지고 몇 분 안에 바뀜 | 변경 권한이 곧 네트워크 통제 권한. 네트워크 구성을 코드로 관리하고 변경을 검증 → [Cloud IAM](../iam/README.md) |
| 경계는 물리 방화벽 한두 곳 | 경계가 서브넷·워크로드·서비스마다 분산된 규칙으로 존재 | 규칙이 흩어져 전체 허용 범위를 파악하기 어려움. 규칙 목록과 실제 노출 경로를 함께 확인 |
| 인터넷 연결은 별도 설비와 승인이 필요 | 설정 한 줄(공인 주소(Public IP Address) 부여, 경로 추가, 규칙 허용)로 인터넷에 노출될 수 있음 | 공개 노출의 기본값과 차단 수단을 서비스마다 확인 |
| 서버 간 통신은 같은 망 안에서 대체로 허용 | 같은 가상 네트워크 안에서도 규칙으로 통신을 따로 허용할 수 있고, 기본 허용 여부는 사업자와 구성 요소마다 다름. 경로가 있다(라우팅 가능)는 사실과 보안 규칙이 허용한다는 사실은 별개이며, 규칙의 적용 여부와 기본 규칙 변경 여부에 따라 결과가 달라짐 | 기본값을 가정하지 말고 라우팅 가능성과 허용 규칙을 나눠 명시적으로 확인 |
| 서비스는 사설 망 안의 서버 | 저장소·데이터베이스·메시지 큐 같은 관리형 서비스는 공인 주소의 서비스 엔드포인트로 제공되는 경우가 많음(사설 연결 방식을 지원하는 서비스도 있음) | 관리형 서비스 접근 경로를 따로 설계. 엔드포인트의 주소 유형(공인·사설), 실제 라우팅 경로(인터넷 경유·사업자 내부망·사설 연결), 접근 통제(방화벽·서비스 측 접근 제한·신원(Identity) 정책)를 나눠 확인. 공인 주소라고 해서 반드시 공용 인터넷 경로를 지나는 것은 아니며, 사업자 내부망을 지난다고 해서 접근이 안전해지는 것도 아님 |
| 패킷을 거울로 떠서 분석 | 사업자 가상화 계층의 구현에 따라 패킷 미러링·검사 삽입 기능의 제공 여부와 방식이 다름 | 패킷 미러링(사본 전달)은 원본 경로를 차단하거나 검사 장비를 통과시키지 않으며, 검사 삽입(경로에 보안 장비를 배치)은 별도의 라우팅·서비스 설계가 필요함. 지원 대상과 제약은 사업자·트래픽 유형마다 다르므로 흐름 기록·미러링·검사 장비·에이전트의 한계를 따로 확인 → [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |
| 경계 방어는 조직이 구축·운영 | DDoS 방어·WAF 같은 경계 서비스를 관리형으로 쓸 수 있으나 적용 범위·설정은 고객 몫인 경우가 많음 | 서비스를 켠 것과 적절히 설정한 것을 구분 |

### 1.3 책임 나눔

공동 책임의 일반 원칙은 [Shared Responsibility Model](../fundamentals/shared-responsibility-model.md)에 있다. 네트워크에서 자주 갈리는 지점은 아래와 같다. 서비스와 사업자에 따라 다르므로 아래는 일반적인 경향이다.

| 구성 요소 | 사업자가 주로 맡는 부분 | 고객이 주로 맡는 부분 |
|---------|---------------------|---------------------|
| 물리 네트워크·가상화 계층 | 물리 장비, 가상 네트워크 구현, 테넌트 간 격리 | 격리가 기대대로 동작한다는 사업자 보증 자료 검토 → [Cloud Assurance & Certifications](../posture-compliance/cloud-assurance-certifications.md) |
| 가상 사설 네트워크·서브넷 | 구성 요소 제공과 기본 동작 | 주소 공간(Address Space) 설계, 서브넷 배치, 연결 허용 범위 |
| 라우팅 | 관리형 네트워크 기능의 기반 운영 | 경로 표(Route Table), 경로 광고(Route Advertisement), 연결 구성 |
| 보안 그룹·ACL·방화벽 규칙 | 규칙 평가 엔진의 동작 | 규칙의 내용·우선순위·충돌 확인, 적용 대상, 변경 관리(Change Management) |
| 관리형 엣지 서비스(DDoS 방어·WAF·부하 분산기) | 서비스 운영과 인프라 용량 | 적용 대상 지정, 규칙·인증서·정책 설정, 로그 확인 |
| 사업자 VPN·전용 회선 | 사업자 측 종단 장비와 회선 구간. 관리형 게이트웨이를 쓰더라도 기반 운영만 맡는 경우가 많음 | 고객 측 장비·터널·인증·라우팅 설정, 암호화 요구사항과 사용 여부, 경로 광고 범위 |
| 서비스 내부(사업자 소유 서비스 간 통신) | 대부분 사업자 | 고객 설정으로 접근 경로를 좁힐 수 있는 부분 |

- 이 표는 공통적인 책임 분담의 경향이며 사업자별 계약상 책임을 그대로 나타내지 않는다. 관리형 VPN·방화벽·전송 허브·부하 분산기는 서비스마다 책임 경계가 다르다.
- 구성 요소를 사업자가 제공한다고 해서 안전하게 설정되는 것은 아니다. 기본 허용 범위와 켜는 방법은 서비스마다 다르다.
- 서비스 모델(IaaS·PaaS·SaaS)이 올라갈수록 고객이 직접 만지는 네트워크 계층은 줄어들지만, 접근 경로와 노출 설정의 책임은 남는다.

### 1.4 Security Fundamentals와의 관계

| 일반 개념 | 기본 설명 | 이 하위 영역에서 더하는 것 |
|-----------|-----------|---------------------------|
| 네트워크 모델과 흐름 | [Network Security Fundamentals](../../security-fundamentals/network-security/network-security-fundamentals.md) | 가상 네트워크에서의 North-South·East-West 흐름 |
| 보안 프로토콜 | [Secure Network Protocols](../../security-fundamentals/network-security/secure-network-protocols.md) | 사업자 VPN·전용 회선·사설 연결에서 암호화가 적용되는 구간 |
| 장비와 방화벽 종류 | [Network Components & Devices](../../security-fundamentals/network-security/network-components.md) | 규칙 기반 가상 방화벽과 관리형 방화벽·WAF·부하 분산기의 위치 |
| 원격 접근 | [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md) | 점프 서버·원격 접속 경로의 클라우드 구성 |
| 가상화·엣지 | [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md) | 가상 사설 네트워크의 구체적 구성 요소와 규칙 평가 방식의 차이 |
| 영역 분리 설계 | [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md) | 분리 원칙을 서브넷·규칙·계정으로 옮기는 방법 |
| 네트워크 공격 | [Network Attacks](../../security-fundamentals/network-security/network-attacks.md) | 클라우드 구성 오류가 만드는 노출과 DDoS의 클라우드 대응 |
| API·웹 | [API Security](../../security-fundamentals/web-app-security/api-security.md) | 관리형 게이트웨이와 WAF의 배치 |

- 일반 개념은 다시 설명하지 않고 링크한다.

### 1.5 다른 Cloud 하위 영역과의 관계

| 하위 영역 | 관계 |
|---------|------|
| [Cloud Security Fundamentals](../fundamentals/README.md) | 클라우드 인프라 구성요소·공동 책임·관리 평면이 네트워크 구성의 전제 → [Cloud Infrastructure Components](../fundamentals/cloud-infrastructure-components.md) |
| [Cloud IAM](../iam/README.md) | 네트워크 규칙 변경 권한과 교차 계정(Cross-account) 연결 승인이 IAM 정책으로 정해짐 |
| [Cloud Native Security](../cloud-native/README.md) | 컨테이너·Kubernetes·서비스 메시의 네트워크 정책과 게이트웨이 → [Microservices & Service Mesh](../cloud-native/microservices-service-mesh.md) |
| [Data Protection](../data-protection/README.md) | 관리형 저장소로 가는 접근 경로와 전송 중 암호화(Encryption in Transit) |
| [Cloud Security Operations](../cloud-security-operations/README.md) | 흐름 기록·관리 평면 기록·탐지·격리 대응 |
| [Cloud Posture & Compliance](../posture-compliance/README.md) | 네트워크 설정 기준선(Baseline)과 지속 점검 → [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |

---

## 2. 문서 목록

| 순서 | 문서 | 핵심 내용 | 과정 |
|:---:|------|-----------|:---:|
| 01 | [Cloud Network Architecture](cloud-network-architecture.md) | 가상 사설 네트워크와 서브넷 설계, 주소 계획, 라우팅과 경로 통제, 피어링·전송 허브 같은 네트워크 간 연결과 전이 연결(Transitive Routing)의 한계, 사설 엔드포인트와 서비스 엔드포인트, DHCP 옵션과 DNS의 보안 영향, 사업자 VPN·전용 회선의 암호화와 경로 광고, 구성 오류가 만드는 노출 | 핵심 |
| 02 | [Cloud Network Controls](cloud-network-controls.md) | 보안 그룹과 네트워크 ACL의 역할 차이와 규칙 평가 방식을 확인할 질문, 클라우드 방화벽과 인라인 검사, 트래픽 미러링, 지오펜싱(Geofencing), 점프 서버·관리 접근 경로, 관리형 WAF·부하 분산기·API 게이트웨이·데이터베이스 활동 모니터링(DAM:Database Activity Monitoring)·XML 방화벽의 배치와 한계, DDoS 방어 | 핵심 |

- **01**: 자원을 어디에 두고 어떻게 연결하는가를 먼저 정한다. 02의 통제는 01이 정한 경계와 경로 위에 얹힌다.
- **02**: 허용·차단·검사 수단의 위치와 한계를 다룬다. 01 없이 읽으면 규칙의 적용 범위를 가늠하기 어렵다.
- 각 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉜다.

### 겹치기 쉬운 주제의 분리

| 주제 | 나누는 기준 |
|------|------------|
| 가상 네트워크 일반 개념 | [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md)는 VPC·SDN 등 일반 개념, 01은 클라우드 구성 요소의 설계와 구성 오류 |
| 영역 분리 설계 | [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md)은 설계 원칙, 01은 분리를 클라우드에서 구현하는 구성 선택 |
| 방화벽 종류와 정책 원칙 | [Network Components & Devices](../../security-fundamentals/network-security/network-components.md)는 종류와 동작, 02는 클라우드 규칙·관리형 서비스의 위치와 한계 |
| 원격 접근 | [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md)는 VPN·ZTNA 일반, 02는 클라우드 관리 접근 경로(점프 서버 등) |
| API 취약점(Vulnerability) | [API Security](../../security-fundamentals/web-app-security/api-security.md)는 취약점과 대응, 02는 관리형 게이트웨이·WAF의 배치와 한계 |
| 서비스 메시·쿠버네티스 네트워크 정책 | [Microservices & Service Mesh](../cloud-native/microservices-service-mesh.md)·[Kubernetes Security](../cloud-native/kubernetes-security.md)가 다룸. 01·02는 클라우드 가상 네트워크 수준 |
| 흐름 기록·탐지 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md)·[Cloud Threat Detection](../cloud-security-operations/cloud-threat-detection.md)가 다룸. 01·02는 기록을 남기는 구성 위치만 |

### 문서 간 의존 관계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["01<br>구조"] --> B["02<br>통제"]
```

텍스트 설명: 01이 가상 네트워크의 구조와 연결 경로를 정하고, 02의 통제는 그 경로 위에서 허용·차단·검사 지점을 둔다.

### 권장 학습 우선순위

1. **어디에 어떻게 두는가** — 가상 사설 네트워크, 서브넷, 라우팅, 연결 (01)
2. **무엇을 걸러 내는가** — 규칙, 검사, 엣지 서비스 (02)

---

## 3. 기준 표준

| 영역 | 성격 | 표준·자료 | 문서 |
|------|:---:|-----------|:---:|
| 가상 네트워크 구성 | 지침 | *NIST SP 800-125B* — 가상 머신(VM:Virtual Machine) 보호를 위한 가상 네트워크 구성(Secure Virtual Network Configuration for Virtual Machine (VM) Protection) | [01](cloud-network-architecture.md) |
| 방화벽 | 지침 | *NIST SP 800-41 Rev. 1* — 방화벽과 방화벽 정책 지침(Guidelines on Firewalls and Firewall Policy) | [02](cloud-network-controls.md) |
| 제로 트러스트(Zero Trust) | 지침 | *NIST SP 800-207* — 제로 트러스트 아키텍처 | [01](cloud-network-architecture.md), [02](cloud-network-controls.md) |
| 사설 주소 | 표준 | *RFC 1918* — 사설 IPv4 주소 공간(Address Allocation for Private Internets) (BCP 5) | [01](cloud-network-architecture.md) |
| IPsec | 표준 | *RFC 4301* — IP 보안 구조(Security Architecture for the Internet Protocol) | [01](cloud-network-architecture.md) |
| 클라우드 보안 일반 | 국제표준 | *ISO/IEC 27017* — 클라우드 서비스 정보보안 통제 지침(Code of practice for information security controls based on *ISO/IEC 27002* for cloud services) | [01](cloud-network-architecture.md), [02](cloud-network-controls.md) |
| 클라우드 통제 | 업계 지침 | CSA CCM(Cloud Controls Matrix) 4.1 — 네트워크 관련 통제는 인프라·접근 통제·암호화·운영 보안 등 여러 도메인에 걸쳐 있음 | [01](cloud-network-architecture.md), [02](cloud-network-controls.md) |
| 설정 기준 | 업계 지침 | CIS Benchmarks — 서비스별 네트워크 설정 권고 | [01](cloud-network-architecture.md), [02](cloud-network-controls.md) |
| 공격 기법 | 업계 지식베이스 | MITRE ATT&CK — 클라우드 관련 플랫폼의 전술·기법(Tactics and Techniques) 지식베이스. 모든 공격을 담은 완전한 목록은 아님 | [01](cloud-network-architecture.md), [02](cloud-network-controls.md) |
| API 보안 | 업계 지침 | OWASP API Security Top 10:2023 — API 보안 위험의 분류·인식 문서. 모든 API 취약점의 완전한 목록이나 인증 표준은 아님 | [02](cloud-network-controls.md) |

- 성격 열의 구분은 [Cloud Posture & Compliance 3. 기준 표준](../posture-compliance/README.md#3-기준-표준)과 같다. 지침의 권고를 법적 의무처럼 쓰지 않는다.
- 보안 그룹·ACL·사설 엔드포인트·전송 허브 같은 구성 요소의 이름과 동작은 **NIST·IETF가 모든 클라우드에 공통으로 규정한 것이 아니라 사업자의 구현**이다. 사설 엔드포인트처럼 개념은 일반적이어도 구현과 지원 범위가 다르고, 전송 허브처럼 일반 네트워크 개념으로 설명할 수 있어도 특정 제품과 동일시하지 않는다. 비슷한 기능이라도 규칙 평가 방식·상태 추적(Stateful Inspection)·적용 범위·지원 기능이 다를 수 있다. 이 하위 영역은 구성 요소의 목적을 일반 용어로 설명하고, 사업자마다 달라지는 규칙 평가 방식·기본값·제약은 "확인할 질문"으로 쓴다.
- 공통 표준의 정의는 [Cloud Security References](../references/README.md)에 있다.

---

## 4. 범위 경계

- **네트워크 계층 모델, 프로토콜, 방화벽 종류, 분리 기술의 일반 개념** → [Network Security](../../security-fundamentals/network-security/README.md)
- **영역 분리 설계 원칙, 마이크로 세그멘테이션** → [Network Segmentation](../../security-fundamentals/security-architecture/network-segmentation.md)
- **네트워크 공격의 원리** → [Network Attacks](../../security-fundamentals/network-security/network-attacks.md)
- **클라우드 인프라 구성요소·관리 평면** → [Cloud Security Fundamentals](../fundamentals/README.md)
- **네트워크 규칙 변경 권한, 교차 계정 신뢰** → [Cloud IAM](../iam/README.md)
- **컨테이너·Kubernetes·서비스 메시의 네트워크 정책** → [Cloud Native Security](../cloud-native/README.md)
- **저장소 접근 권한과 데이터 암호화** → [Data Protection](../data-protection/README.md)
- **흐름 기록·탐지·사고 대응(Incident Response) 운영** → [Cloud Security Operations](../cloud-security-operations/README.md)
- **네트워크 설정 기준선과 지속 점검** → [Cloud Posture & Compliance](../posture-compliance/README.md)

## 5. 다른 영역과의 연결

| 영역 | 연결되는 네트워크 주제 |
|------|--------------------|
| 5G | 클라우드에 배치한 5G 망 기능(NF:Network Function)의 네트워크 분리와 인터페이스 보호 → [NFV & Cloud Native Security](../../5g-security/security-risks/08-nfv-cloud/README.md) |
| AI | 클라우드 AI 서비스의 호출 경로와 사설 접근 → [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md) |
| PQC | 사업자 VPN·전용 회선·TLS 구간의 암호 사용 현황 → [PQC Protocols & PKI](../../pqc-security/protocols-pki/README.md) |
