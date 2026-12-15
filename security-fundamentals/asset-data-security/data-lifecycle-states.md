# Data Lifecycle & States

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, ISO/IEC=국제표준화기구/국제전기기술위원회, CSA=Cloud Security Alliance, CIS=Center for Internet Security

## 1. 개요 (What)

데이터는 한곳에 머물지 않는다. 만들어지거나 수집되고, 저장되고, 쓰이고, 다른 곳으로 보내지고, 보관되다가 결국 없어진다. 이 흐름을 **데이터 수명주기(Data Lifecycle)** 라 하고, 어느 순간 데이터가 놓인 모습 — 저장되어 있는가, 이동 중인가, 처리 중인가 — 을 **데이터 상태(Data State)** 라 한다.
[Data Classification & Handling](data-classification.md)이 "얼마나 중요한가"를 정한다면, 이 문서는 **그 등급의 보호가 수명주기의 모든 단계와 모든 상태에서 끊기지 않게 하는 방법**을 다룬다. 운영 데이터베이스는 잘 지키면서 내보낸 파일, 분석용 사본, 메모리 덤프에서 새는 경우가 흔하다.

| 질문 | 이 문서에서 |
|------|-----------|
| 데이터는 어떤 단계를 거치는가? | [2.1 수명주기 단계](#21-수명주기-단계) |
| 처음부터 덜 모을 수 없는가? | [3.1 수집 최소화](#31-수집-최소화) |
| 데이터는 어디에 있고 어디로 가는가? | [3.2 데이터 위치](#32-데이터-위치), [3.3 데이터 흐름(Data Flow)과 계보](#33-데이터-흐름과-계보) |
| 바뀌지 않았음을 어떻게 아는가? | [3.4 무결성(Integrity) 유지](#34-무결성-유지) |
| 상태마다 무엇으로 지키는가? | [3.5 저장 중 데이터(Data at Rest)](#35-저장-중-데이터), [3.6 전송 중 데이터(Data in Transit)](#36-전송-중-데이터), [3.7 사용 중 데이터(Data in Use)](#37-사용-중-데이터) |
| 통제 기준을 우리 환경에 어떻게 맞추는가? | [3.8 기준 선택(Baseline Selection)과 범위 지정·조정(Scoping·Tailoring)](#38-기준-선택과-범위-지정조정) |

- 수명주기의 끝인 보존 기간(Retention Period)과 삭제는 [Data Retention & Disposal](data-retention-disposal.md), 매체 삭제는 [Media Sanitization](media-sanitization.md), 데이터 유출 방지(DLP:Data Loss Prevention)·마스킹 같은 보호 기술은 [Data Protection Technologies](data-protection-technologies.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 수명주기 단계

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["생성·수집<br>분류·최소화"] --> B["저장<br>암호화·접근 통제"]
    B --> C["사용<br>권한·기록"]
    C --> D["전송·공유<br>채널·수신자"]
    D --> B
    C --> E["보관<br>장기 보존"]
    E --> F["폐기<br>삭제·확인"]
```

텍스트 설명: 데이터는 생성되거나 수집되는 시점에 분류하고 필요한 만큼만 모은다. 저장할 때는 등급에 맞는 암호화와 접근 통제(Access Control)를 적용하고, 사용할 때는 권한과 기록을 관리한다. 다른 시스템이나 외부로 보내면 받는 쪽에서 다시 저장 단계가 시작된다. 자주 쓰지 않지만 보존해야 하는 데이터는 보관 단계로 옮기고, 보존 기간이 끝나면 확인 가능한 방법으로 폐기한다. 이 그림은 설명용 모델이며, 단계 이름과 구분은 자료마다 다르다. 실제 데이터는 단계를 건너뛰거나 되돌아가고, 여러 사본이 서로 다른 단계에 동시에 있을 수 있다.

- 단계 구분은 자료마다 다르다. 예를 들어 CSA의 클라우드 보안 지침은 생성(Create)·저장(Store)·사용(Use)·공유(Share)·보관(Archive)·파기(Destroy)의 여섯 단계로 설명하며, 이를 필수 순서가 아니라 데이터가 단계 사이를 반복해 오가거나 일부 단계(예: 임시 데이터의 보관)를 건너뛸 수 있는 모델로 본다. 개인정보 분야는 수집·이용·제공·보관·파기처럼 처리 행위 중심으로 나눈다 → [Privacy 2.2 개인정보 수명주기](../governance-risk-compliance/privacy.md#22-개인정보-수명주기)
- 어떤 구분을 쓰든 핵심은 같다. **단계가 바뀔 때 보호가 끊기기 쉽다.** 운영 시스템에서 분석 플랫폼으로, 내부에서 협력사로, 활성 저장소에서 보관 저장소로 옮길 때 등급·라벨·접근 통제가 함께 넘어가는지 본다.

### 2.2 세 가지 상태

| 상태 | 뜻 | 예 | 주된 위험 |
|------|-----|-----|---------|
| 저장 중 (Data at Rest) | 저장 매체에 기록되어 있는 데이터 | 데이터베이스, 파일 서버, 노트북 디스크, 백업, 클라우드 객체 저장소 | 매체 분실·도난, 저장소 무단 접근, 잘못된 공개 설정, 백업 유출 |
| 전송 중 (Data in Transit, Data in Motion) | 네트워크나 버스를 통해 이동하는 데이터 | 웹 요청, 서비스 간 API(Application Programming Interface) 호출, 메일, 파일 전송, 복제 트래픽 | 도청, 변조, 중간자 공격(MITM:Man-in-the-Middle), 잘못된 수신자 |
| 사용 중 (Data in Use) | 메모리·CPU(Central Processing Unit)의 레지스터·캐시 등에서 처리되고 있는 데이터. 실무에서는 사용자에게 화면에 표시되어 활용되는 데이터도 함께 다룸 | 애플리케이션 메모리, 캐시, 화면, 클립보드 | 메모리 탈취, 화면 노출, 권한 있는 내부자·관리자의 접근, 처리 중 평문 노출 |

- 같은 데이터가 동시에 여러 상태에 있다. 고객 기록은 데이터베이스에 저장되어 있으면서, 조회 요청에 따라 네트워크로 전송되고, 상담원의 화면에서 사용된다. **세 상태 중 하나만 지키면 나머지가 빈틈이 된다.**
- 암호화는 저장 중·전송 중 보호의 대표 수단이다. 일반적인 컴퓨팅 환경에서는 처리 중인 데이터가 메모리에 평문으로 존재할 수 있으므로, 사용 중 데이터에는 접근 통제, 프로세스·메모리 격리, 실행 환경 보호, 화면·세션 통제 등을 적용하고, 메모리 암호화와 신뢰 실행 환경(TEE:Trusted Execution Environment)으로 보호를 강화할 수 있다 → [3.7 사용 중 데이터](#37-사용-중-데이터)
- **수명주기와 상태는 서로 다른 축이다.** 수명주기는 데이터가 거치는 과정이고, 상태는 어느 시점에 데이터가 놓인 모습이다. 공유 단계의 데이터는 전송 중일 수도, 받는 시스템에 저장된 상태일 수도 있다. 두 분류는 서로를 대체하지 않으므로 "어느 단계에서 어느 상태인가"의 조합으로 통제를 고른다.

## 3. 상세 (Details)

### 3.1 수집 최소화

가장 확실한 보호는 **애초에 모으지 않는 것**이다. 없는 데이터는 유출되지 않는다.

| 질문 | 예 |
|------|-----|
| 이 목적에 이 항목이 꼭 필요한가? | 연령 확인에 생년월일 전체 대신 성인 여부만 |
| 원본이 필요한가, 파생 값으로 충분한가? | 카드 번호 대신 결제 대행사의 토큰, 주소 대신 지역 코드 |
| 얼마나 자세해야 하는가? | 정확한 위치 대신 시·군·구 수준 |
| 언제까지 필요한가? | 목적을 달성하면 삭제·익명 처리(Anonymization) → [Data Retention & Disposal](data-retention-disposal.md) |
| 로그·분석에도 원본이 필요한가? | 로그에 비밀번호·토큰·주민등록번호를 남기지 않음 |

- 개인정보에는 이 원칙이 법적 의무로 걸린다. GDPR(General Data Protection Regulation)의 데이터 최소화(Data Minimization) 원칙은 수집에 그치지 않고 처리 전반에서 개인정보를 목적에 적절하고 관련 있으며 필요한 범위로 제한하게 하고, 한국 개인정보 보호법은 수집을 목적에 필요한 최소한으로 제한하면서 최소 수집이라는 입증 책임을 개인정보처리자에게 둔다 → [Privacy 3.1 개인정보 보호 원칙](../governance-risk-compliance/privacy.md#31-개인정보-보호-원칙). 개인정보가 아니어도 최소화는 공격 표면(Attack Surface)과 보호 비용을 줄이는 일반 원칙이다.
- 최소화는 수집 단계만의 문제가 아니다. 데이터를 다른 시스템에 넘길 때, 화면에 보여 줄 때, 로그에 남길 때마다 "이 항목이 꼭 필요한가"를 다시 묻는다. API가 필요한 필드만 반환하게 하는 것도 같은 원칙이다 → [API Security](../web-app-security/api-security.md)
- 수집 시점은 **분류하기 가장 좋은 때**다. 데이터를 만드는 시스템과 사람이 그 의미를 가장 잘 안다. 나중에 찾아서 분류하는 것보다 생성 시 라벨을 붙이는 것이 정확하고 싸다 → [Data Classification & Handling 3.4 표시와 라벨링](data-classification.md#34-표시와-라벨링)

### 3.2 데이터 위치

데이터가 **물리적·논리적으로 어디에 있는가**는 보호와 법적 의무 양쪽에 영향을 준다.

| 관점 | 확인할 것 |
|------|---------|
| 시스템·저장소 | 어느 데이터베이스·저장소·SaaS(Software as a Service)에 있는가, 사본은 어디에 있는가 |
| 클라우드 지역 | 어느 지역(Region)·가용 영역(Availability Zone)에 저장·복제·백업되는가 |
| 국가·관할 | 저장·처리·원격 접근이 어느 나라에서 일어나는가, 사업자는 어느 관할에 속하는가 |
| 기기 | 노트북·모바일·이동식 매체에 내려받은 사본이 있는가 |
| 제3자 | 협력사·위탁 사업자·하위 위탁 사업자가 보유한 사본이 있는가 |

- 위치는 자산 목록(Asset Inventory)의 속성으로 기록한다 → [Asset & Data Security Fundamentals 3.2 자산 목록](asset-data-fundamentals.md#32-자산-목록)
- **물리적 저장 위치만으로 관할 법과 규제 적용 범위가 정해지지는 않는다.** 국내 클라우드 지역에 저장된 데이터도 국외 사업자·인력의 원격 접근이나 처리 구조에 따라 국외 이전·제공 규제가 문제될 수 있고, 사업자와 관련된 외국 법의 적용 가능성도 관할권과 데이터 통제 관계 같은 구체적 사실관계로 따로 검토한다. 국내 저장이 외국 법 적용을 자동으로 배제하지도, 자동으로 불러오지도 않는다. 국외 이전 요건과 데이터 주권(Data Sovereignty)·현지화는 [Privacy 3.5 국외 이전](../governance-risk-compliance/privacy.md#35-국외-이전)과 [Legal, Regulatory & Investigations 3.4 국경 간 데이터 이전](../governance-risk-compliance/legal-regulatory-investigations.md#34-국경-간-데이터-이전)에 있다.
- 클라우드에서는 사업자의 복제·백업·장애 조치(Failover)가 데이터를 다른 지역으로 옮길 수 있다. 서비스 설정에서 지역을 제한할 수 있는지, 지원·운영 인력의 접근이 어느 나라에서 일어나는지를 계약과 설정으로 확인한다.

### 3.3 데이터 흐름과 계보

**데이터 흐름(Data Flow)** 은 데이터가 시스템과 조직 사이를 어떻게 이동하는가이고, **계보(Data Lineage)** 는 데이터가 원천에서 목적지까지 어떤 경로로 이동하고 어떤 처리·변환을 거쳤는지의 이력이다. 출처(Provenance)는 데이터의 기원과 생성·소유·위치·변경 이력에 초점을 둔다. 두 개념은 겹치며, 분야와 조직에 따라 용어의 범위가 다르다.

| 쓰임 | 흐름·계보가 답하는 질문 |
|------|---------------------|
| 보호 | 민감 데이터가 어느 경계를 넘는가, 각 구간에 어떤 통제가 있는가 |
| 분류 전파 | 원본의 등급이 파생 데이터·사본에도 적용되었는가, 결합으로 등급이 바뀌었는가 |
| 사고 대응(Incident Response) | 유출된 데이터가 어디서 왔고 어디로 더 퍼졌는가 |
| 삭제 | 삭제 요청을 받은 데이터의 모든 사본과 파생 데이터를 찾을 수 있는가 |
| 품질·신뢰 | 보고서·모델의 입력 데이터가 믿을 만한 원천에서 왔는가 |

- 데이터 흐름도(Data Flow Diagram)는 위협 모델링의 출발점이기도 하다. 신뢰 경계(Trust Boundary)를 넘는 흐름마다 위협과 통제를 따진다 → [Threat Modeling Fundamentals](../threat-modeling/threat-modeling-fundamentals.md)
- 흐름은 설계 문서만으로 알 수 없다. 연동 설정, 전송 기록, 데이터 발견(Data Discovery) 결과로 실제 흐름을 확인하고, 메일·메신저·수동 내보내기처럼 기록이 남지 않는 흐름을 따로 찾는다 → [Asset & Data Security Fundamentals 3.3 데이터 발견](asset-data-fundamentals.md#33-데이터-발견)
- 계보는 분석 플랫폼과 AI 학습 데이터(Training Data)에서 특히 중요하다. 여러 원천을 결합한 데이터셋은 집적(Aggregation)으로 등급이 바뀔 수 있고, 원천 하나에서 삭제·정정 요청이 오면 파생 데이터를 찾아야 한다 → [Data Classification & Handling 3.7 집적과 재분류](data-classification.md#37-집적과-재분류)

### 3.4 무결성 유지

데이터 보호는 기밀성(Confidentiality)만이 아니다. **허가 없이 바뀌지 않았고, 바뀌었다면 알 수 있어야** 한다.

| 통제 | 막거나 드러내는 것 | 예 |
|------|-----------------|-----|
| 접근 통제·직무 분리(SoD:Separation of Duties) | 허가되지 않은 변경 | 쓰기 권한 최소화, 중요 변경의 이중 승인 |
| 입력 검증(Input Validation) | 잘못되거나 악의적인 입력 | 형식·범위 검사, 업무 규칙 검사 → [Secure Coding 3.1 입력 검증](../secure-development/secure-coding.md#31-입력-검증) |
| 해시·MAC(Message Authentication Code)·디지털 서명 | 저장·전송 중 변조 | 파일 해시 대조, 메시지 인증, 배포 파일 서명 → [Hashing & MAC](../cryptography/hashing-mac.md), [Digital Signature](../cryptography/digital-signature.md) |
| 버전 관리·변경 기록 | 누가 언제 무엇을 바꿨는지 모름 | 변경 이력, 감사 로그 |
| 변경 불가 저장(Immutable Storage) | 기록 삭제·덮어쓰기 | 한 번 쓰면 수정·삭제할 수 없는 저장 설정, 로그의 별도 보관 |
| 백업과 복원 시험 | 변조·랜섬웨어 이후 복구 불가 | 오프라인·분리 백업, 복원 시험 → [Resilience & Recovery](../security-architecture/resilience-recovery.md) |
| 대사·검증 | 시스템 간 불일치 | 원장과 하위 시스템 대사, 복제 후 검증 |

- 해시만으로는 의도적인 변조를 막지 못한다. 공격자가 데이터와 해시를 함께 바꿀 수 있으면 대조해도 일치한다. 변조 탐지와 출처 확인이 목적이면 키가 있는 MAC이나 서명을 쓰거나, 해시를 원본과 독립된 보호 영역에 둔다. 이때 그 영역 자체의 무결성과 접근 통제가 보장되어야 하며, 단지 다른 파일·폴더에 두는 것으로는 부족하다 → [Hashing & MAC 3.1 MAC과 디지털 서명의 차이](../cryptography/hashing-mac.md#31-mac과-디지털-서명의-차이)
- 백업이 변조된 데이터를 그대로 복제하면 복구 수단이 되지 못한다. 백업 주기와 보존 세대를 정할 때 "언제부터 변조되었는지 모를 수 있다"를 고려한다.

### 3.5 저장 중 데이터

| 통제 | 막는 것 | 막지 못하는 것 |
|------|--------|-------------|
| 전체 디스크 암호화(FDE:Full Disk Encryption) | 전원이 꺼진 기기·분리된 디스크의 분실·도난 | 부팅 후 디스크가 잠금 해제된 상태의 운영체제·사용자·악성코드 접근(화면 잠금과 무관) |
| 저장소·데이터베이스 투명 암호화(TDE:Transparent Data Encryption) | 데이터베이스 파일·백업 파일의 직접 탈취 | 정상 인증된 데이터베이스 사용자·애플리케이션의 조회 결과 |
| 애플리케이션 수준(필드) 암호화 | 데이터베이스 관리자·저장소 침해자의 평문 필드 열람 | 복호화 권한과 키에 접근할 수 있는 애플리케이션이나 그 실행 환경의 침해 |
| 접근 통제 | 권한 없는 사용자·서비스의 조회 | 권한 있는 계정의 오남용, 탈취된 자격 증명(Credential) |
| 공개 설정 통제 | 저장소의 인터넷 공개 | 권한 있는 사용자의 내보내기 |

- **암호화 계층마다 지키는 위협이 다르다.** 전체 디스크 암호화는 기기 분실에는 효과적이지만, 부팅되어 디스크 키가 쓰이는 중인 시스템에 침입한 공격자에게는 화면이 잠겨 있어도 평문이 보인다. "암호화되어 있다"는 말만으로 보호 수준을 판단하지 말고, 어느 계층에서, 누가 키를 쓸 수 있는지를 확인한다.
- 암호화의 강도는 결국 **키 관리**가 정한다. 키가 데이터와 같은 곳에 있거나, 데이터에 접근할 수 있는 모든 사람이 키도 쓸 수 있으면 암호화의 의미가 줄어든다. 데이터 키를 별도의 키로 감싸 키 관리 시스템에서 통제하는 봉투 암호화(Envelope Encryption)가 흔히 쓰인다 → [Key Management 3.1 키 계층과 KEK/DEK](../cryptography/key-management.md#31-키-계층과-kekdek)
- 백업·스냅숏·복제본·캐시·내보낸 파일도 저장 중 데이터다. 원본과 같은 등급의 암호화·접근 통제를 적용한다. 이들은 원본과 다른 보존 기간을 가져 원본을 지워도 남을 수 있고, 백업을 복원하면 삭제한 데이터가 되살아날 수 있다 → [Data Retention & Disposal](data-retention-disposal.md)
- 알고리즘과 운용 모드(Mode of Operation)는 [Symmetric Encryption](../cryptography/symmetric-encryption.md)에 있다.

### 3.6 전송 중 데이터

| 구간 | 통제 (예) | 놓치기 쉬운 것 |
|------|---------|-------------|
| 사용자 ↔ 서비스 | TLS(Transport Layer Security), 인증서 검증 | 오래된 프로토콜 허용, 인증서 검증 끄기 |
| 서비스 ↔ 서비스 (내부) | TLS·mTLS(mutual TLS), 서비스 신원(Identity) 인증 | "내부망이니 평문"이라는 가정 |
| 사업장 ↔ 사업장, 원격 접속 | IPsec(Internet Protocol Security)·VPN(Virtual Private Network) | 접속 후 내부의 평문 구간 |
| 메일·파일 전송 | 전송 중 암호화(Encryption in Transit), 필요 시 내용 자체 암호화 | 중계 서버에서의 평문, 잘못된 수신자 |
| 이동식 매체 운반 | 매체 암호화, 운반 기록 | 분실·운반 중 사본 |

- 전송 중 암호화는 **구간이 끝나는 곳에서 평문이 된다.** 부하 분산기(Load Balancer)·프록시에서 TLS를 종료(TLS Termination)하면 그 뒤 구간은 따로 보호해야 한다. 종단 간 보호(End-to-End Protection)가 필요하면 내용 자체를 암호화하거나 구간마다 다시 암호화한다.
- 암호화만으로는 **잘못된 수신자에게 보내는 것**을 막지 못한다. 수신자 확인, 등급별 외부 전송 승인, 데이터 유출 방지 규칙이 함께 필요하다 → [Data Classification & Handling 3.6 등급별 처리 요구](data-classification.md#36-등급별-처리-요구)
- 경계 기반 신뢰를 줄이는 설계에서는 내부 통신도 인증하고 암호화한다 → [Zero Trust](../security-architecture/zero-trust.md). TLS의 동작과 구성은 [TLS Overview](../cryptography/tls-overview.md)에 있다.

### 3.7 사용 중 데이터

일반적인 환경에서 처리 중인 데이터는 메모리에 평문으로 존재할 수 있으므로, 사용 중 보호는 **누가 처리 환경에 접근할 수 있는가**와 **얼마나 노출되는가**를 줄이는 데 집중한다.

| 통제 | 내용 |
|------|------|
| 접근 통제·최소 권한 | 데이터를 처리하는 프로세스·사용자·관리자의 권한 최소화 → [Least Privilege](../access-control/least-privilege.md) |
| 표시 최소화 | 화면에 필요한 항목만 표시, 부분 가림(예: 카드 번호 뒤 4자리), 조회 사유 기록 |
| 격리 | 프로세스·컨테이너·가상 머신(VM:Virtual Machine) 격리, 민감 처리 전용 환경 |
| 메모리 취급 | 비밀 값을 쓴 뒤 지우기, 메모리 덤프·코어 덤프·스왑에 민감 데이터가 남지 않게 설정 |
| 단말·화면 통제 | 화면 잠금, 화면 캡처·클립보드·인쇄 제한, 공공장소 노출 주의 |
| 하드웨어 기반 격리 | 기밀 컴퓨팅(Confidential Computing): 하드웨어 기반의 증명 가능한 신뢰 실행 환경(TEE)에서 연산해, 호스트 운영체제·하이퍼바이저·다른 애플리케이션·운영자 같은 비인가 환경으로부터 내부의 코드와 데이터를 보호하도록 설계. 원격 증명(Attestation)으로 실행 환경의 신뢰 상태를 확인 |
| 입력을 드러내지 않는 연산 | 동형 암호(Homomorphic Encryption)는 암호화된 데이터에 연산하고 복호화하면 평문에 연산한 결과를 얻게 함. 다자간 연산(Secure Multi-Party Computation)은 여러 참여자가 각자의 비공개 입력을 드러내지 않고 함께 함수를 계산함. 둘 다 계산 결과 자체로 정보가 추론(Inference)될 수 있고, 위협 모델(공모 가정 등)·연산·통신 비용·구현 복잡성의 제약이 있음 |

- 기밀 컴퓨팅은 호스트 환경으로부터 신뢰 실행 환경 내부를 보호하는 경계를 주지만, 내부 애플리케이션의 취약점(Vulnerability), 잘못된 권한 설계, 부채널(Side Channel) 공격, 하드웨어·펌웨어 취약점, 가용성(Availability) 공격까지 모두 막는다고 보장하지는 않는다. 운영자를 보호 대상에 넣더라도 모든 운영자 공격·물리 공격을 막는다는 뜻은 아니다. 위협 모델에서 누구를 신뢰하지 않으려는지(클라우드 운영자, 호스트 관리자 등)를 먼저 정한다.
- 개발·시험 환경에서 운영 데이터를 쓰면 사용 중 노출이 크게 늘어난다. 마스킹·합성 데이터(Synthetic Data) 같은 대안은 [Data Protection Technologies](data-protection-technologies.md)에서 다룬다.

### 3.8 기준 선택과 범위 지정·조정

통제 목록(기준선, Baseline)은 출발점이다. 모든 시스템에 그대로 적용하면 맞지 않는 통제가 생기고, 빠진 위험이 남는다. 그래서 기준선을 고른 뒤 **범위 지정(Scoping)** 과 **조정(Tailoring)** 으로 환경에 맞춘다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["분류·범주화<br>영향 수준"] --> B["기준선 선택<br>통제 목록"]
    B --> C["범위 지정<br>적용 대상 판단"]
    C --> D["조정<br>값·보완·추가"]
    D --> E["구현·평가<br>근거 기록"]
```

텍스트 설명: 데이터 분류나 보안 범주화(Security Categorization)로 영향 수준(Impact Level)을 정하고, 그 수준에 맞는 통제 기준선을 고른다. 범위 지정에서는 기준선의 각 통제가 이 시스템과 환경에 적용되는지를 판단하고, 조정에서는 통제의 값을 정하고 대체·추가 통제를 더한다. 결정과 근거를 기록한 뒤 구현하고 평가한다. 이 그림은 설명용 모델이다. *NIST SP 800-53B*는 범위 지정을 조정(Tailoring) 안의 한 활동으로 다루며, 이해를 돕기 위해 따로 그렸다.

| 활동 | 뜻 | 예 |
|------|-----|-----|
| 기준선 선택 | 영향 수준·업종·규제에 맞는 통제 목록을 출발점으로 고름 | 영향 수준별 통제 기준선, CIS 벤치마크, 업종 규제 요구 → [Control Frameworks](../governance-risk-compliance/control-frameworks.md) |
| 범위 지정 (Scoping) | 기준선 통제의 적용 여부, 적용 대상 구성요소, 구현 방식을 시스템 환경과 위험에 따라 근거와 함께 판단 | 무선 기능이 없는 시스템에서 무선 통제 제외, 공통 통제로 상속받는 통제(Inherited Control) 구분 |
| 조정 (Tailoring) | 범위 지정을 포함해 기준선 전체를 조직의 요구와 위험에 맞게 고치는 과정 | 조직이 정할 값(비밀번호 길이, 로그 보존 기간) 지정, 대체 통제 선택, 위험이 큰 부분에 통제 추가 |
| 보완 통제 (Compensating Control) | 기준선의 특정 통제를 기술·운영·비용·업무상 이유로 그대로 구현하기 어려울 때 그 대신 적용해 동등하거나 비교 가능한 보호를 주는 통제. 구현할 수 없는 이유, 대체 통제의 적절성, 잔여 위험(Residual Risk)을 문서화하며 법·규제 요구를 피하는 수단이 아님 | 패치할 수 없는 장비에 네트워크 격리와 모니터링 |

- 범위 지정과 조정은 **통제를 빼는 핑계가 아니다.** 제외하거나 바꾼 이유와 대체 통제를 기록하고, 법·규제·정책이 요구하는 통제는 임의로 빼지 않는다. 적용 대상이 아니어서 빼는 것은 위험 수용(Risk Acceptance)이 아니며, 조정 뒤에도 잔여 위험이 남으면 권한 있는 책임자가 위험 평가(Risk Assessment)를 근거로 수용할지 추가로 대응할지 결정한다. 근거 없는 제외는 점검에서 가장 흔한 지적이다 → [Security Policy Framework 3.3 예외 관리](../governance-risk-compliance/security-policy-framework.md#33-예외-관리)
- 조정은 빼기만이 아니라 **더하기**도 한다. 기준선이 다루지 않는 위험(예: 특정 데이터의 집적, AI 학습 데이터 출처)이 있으면 통제를 추가한다.
- 데이터 등급과 상태가 조정의 입력이 된다. 같은 시스템이라도 극비 데이터를 다루는 부분에는 저장 중 필드 암호화와 접근 기록을 더하고, 공개 데이터만 다루는 부분에는 무결성·가용성 통제에 집중할 수 있다.

### 3.9 어디에 쓰이는가

| 영역 | 수명주기·상태별 적용 |
|------|-------------------|
| Web·개발 | API가 필요한 필드만 반환, 로그·오류 메시지·캐시에 민감 데이터를 남기지 않음, 내부 서비스 간 TLS, 개발 환경의 운영 데이터 사본 통제 → [Secure Development](../secure-development/README.md) |
| Cloud | 저장소·데이터베이스 기본 암호화와 고객 관리 키(Customer-Managed Key) 선택, 지역 제한과 복제 위치, 공개 설정 통제, 관리형 서비스(Managed Service)의 TLS 종료 지점 확인, 기밀 컴퓨팅 인스턴스 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 무선 구간과 망 내부 인터페이스의 암호화·무결성 보호, 가입자 식별자를 평문으로 보내지 않는 설계, 통신 기록·위치 데이터의 저장 위치와 접근 → [5G Security](../../5g-security/README.md) |
| AI | 학습 데이터의 수집 최소화와 계보, 프롬프트·응답 기록의 저장과 접근, 추론 중 데이터를 외부 모델 API로 보내는 흐름, 학습·추론 환경의 사용 중 데이터 보호 → [AI Security](../../ai-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| "혹시 쓸지 몰라" 모두 수집 | 유출 시 피해 확대, 법적 위반 | 목적별 필요 항목만 수집, 파생 값 사용 |
| 단계가 바뀔 때 등급·라벨이 사라짐 | 분석·보관 사본에서 통제 누락 | 이전 시 등급·라벨·접근 정책 함께 이전 |
| 데이터 흐름을 설계 문서로만 앎 | 기록 없는 흐름으로 유출 | 전송 기록·데이터 발견으로 실제 흐름 확인 |
| 계보 없음 | 삭제·정정 요청과 사고 시 사본을 못 찾음 | 파생 데이터와 원천의 관계 기록 |
| 저장 지역만 보고 관할 판단 | 원격 접근·사업자 관할 위험 누락 | 처리·접근 위치와 사업자 관할 함께 검토 |
| 해시만 같은 저장소에 둠 | 데이터와 해시를 함께 바꾸면 탐지 못 함 | MAC·서명, 해시 별도 보관 |
| 디스크 암호화로 충분하다고 봄 | 운영 중 침입 시 평문 노출 | 위협별 암호화 계층·접근 통제 조합 |
| 키를 데이터와 같은 곳에 둠 | 암호화 무력화 | 키 관리 시스템 분리, 키 사용 권한 분리 |
| 내부 통신을 평문으로 둠 | 내부 침입자의 도청·변조 | 내부 구간 TLS·mTLS |
| TLS 종료 뒤 구간을 잊음 | 프록시 이후 평문 | 종료 지점 파악, 재암호화 |
| 메모리 덤프·스왑에 민감 데이터 | 덤프 파일 유출 | 덤프 설정·접근 통제, 비밀 값 지우기 |
| 기준선을 그대로 적용하거나 근거 없이 제외 | 맞지 않는 통제, 빠진 위험 | 범위 지정·조정 근거와 승인 기록 |

점검 시 확인할 것: 데이터 유형별 수집 항목과 목적의 대응, 수명주기 단계 이전 시 등급·라벨 유지, 데이터 흐름도와 실제 전송 기록의 일치, 파생 데이터의 계보 기록, 저장·처리·접근 위치와 관할 검토, 무결성 통제(접근·MAC·서명·변경 기록·백업 복원 시험), 저장 시 암호화(Encryption at Rest) 계층과 키 사용 권한, 전송 구간별 암호화와 TLS 종료 지점, 사용 중 데이터의 표시·덤프·격리 통제, 기준선 범위 지정·조정 기록과 승인.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 표준별 요구

| 표준·자료 | 다루는 것 (요약) |
|-----------|-----------------|
| NIST CSF(Cybersecurity Framework) 2.0 Protect 기능 | 데이터 보안 범주(Data Security (PR.DS) Category) — 저장 중 데이터, 전송 중 데이터, 사용 중 데이터 각각의 기밀성·무결성·가용성 보호, 백업의 생성·보호·유지·시험 |
| *NIST SP 800-53 Rev. 5* | 시스템·통신 보호 통제군(Control Family)의 저장 중 정보 보호(Protection of Information at Rest)와 전송 기밀성·무결성(Transmission Confidentiality and Integrity), 시스템·정보 무결성 통제군의 소프트웨어·펌웨어·정보 무결성(Software, Firmware, and Information Integrity) 검증 |
| *NIST SP 800-53B* | 영향 수준별 통제 기준선과 조정 활동 |
| *ISO/IEC 27002:2022* | 정보 전송(Information Transfer), 암호 사용(Use of Cryptography), 기록 보호(Protection of Records), 개인정보 보호, 데이터 마스킹 등 수명주기 여러 단계에 걸친 통제 |
| CSA 클라우드 보안 지침 | 데이터 보안 수명주기(생성·저장·사용·공유·보관·파기)와 단계별 통제 위치 |

- CSF 2.0의 데이터 보안 범주는 특정 암호 기술을 지정하기보다 **각 상태에서 기밀성·무결성·가용성이 보호되는 결과**를 제시한다. 조직은 위험·데이터 민감도·환경을 보고 암호화, 접근 통제, 격리, 무결성 검증, 백업 같은 수단을 고른다. 다른 표준·법령·계약이 특정 수단(예: 암호화, 검증된 암호 모듈)을 직접 요구하면 그 요구를 따른다.
- 기밀성만 보고 암호화 중심으로 설계하면 무결성(MAC·서명·변경 기록)과 가용성(백업·복구·이중화(Redundancy)) 통제가 빠지기 쉽다. *NIST SP 800-53 Rev. 5*의 키 수립·관리(Cryptographic Key Establishment and Management), 암호 보호(Cryptographic Protection), 시스템 백업·복구, 매체 삭제 통제도 상태별 보호를 지원하지만, 세 상태와 일대일로 대응하지는 않는다.

### 5.2 NIST의 기준선 조정 활동

*NIST SP 800-53B*는 영향 수준별 기준선을 조직이 다음 활동으로 조정할 수 있게 한다. 고정된 수행 순서가 아니며, 법·규정·정책이 요구하는 통제는 그 요구의 적용 조건에 해당하지 않는다는 근거 없이 빼지 못한다.

| 활동 | 내용 |
|------|------|
| 공통 통제 식별·지정(Identifying and Designating Common Controls) | 여러 시스템이 상속받는 조직 공통 통제를 정함 |
| 범위 지정 고려(Scoping Considerations) 적용 | 기술·운영 환경, 이동성, 공공 접근 등에 따라 통제의 적용 여부를 판단 |
| 보완 통제 선택 | 기준선 통제 대신 동등한 보호를 주는 통제를 고름 |
| 조직 정의 매개변수(ODP:Organization-Defined Parameter) 값 지정 | 통제 안에서 조직이 정하도록 남겨 둔 값(기간·횟수·대상)을 정함 |
| 기준선 보완(Supplementing Baselines) | 위험 평가(Risk Assessment)에 따라 통제나 통제 강화(Enhancement)를 추가 |
| 구현 정보 제공(Providing Specification Information for Control Implementation) | 통제 구현에 필요한 세부 사항을 명시 |

- 조정 결정과 근거는 시스템 보안 계획(SSP:System Security Plan)에 기록하고, 권한 있는 책임자가 검토한다. *NIST SP 800-37 Rev. 2*의 위험 관리 체계(준비·범주화·선택·구현·평가·승인·모니터링)에서 통제 선택·조정·할당과 구현 계획 문서화는 범주화 다음의 선택(Select) 단계에서 한다. 다만 체계는 유연하게 운영할 수 있어, 시스템 개발 수명주기(SDLC:System Development Life Cycle)에 맞춰 점진적으로 하거나 일부 작업을 순서와 다르게 할 수 있다 → [Risk Management Program](../governance-risk-compliance/risk-management-program.md)
- 민간 조직도 같은 사고방식을 쓸 수 있다. 업계 기준선(CIS 벤치마크 등)을 고른 뒤 적용 범위, 값, 예외와 보완 통제를 문서로 정한다.

### 5.3 기밀 컴퓨팅

| 항목 | 내용 |
|------|------|
| 정의 | Confidential Computing Consortium은 하드웨어 기반의 증명 가능한 신뢰 실행 환경에서 연산을 수행해 사용 중 데이터를 보호하는 것으로 정의 |
| 보호 대상 | 신뢰 실행 환경은 내부 코드·데이터의 기밀성, 데이터 무결성, 코드 무결성을 일정 수준으로 보장하도록 설계됨. 상대는 호스트의 다른 애플리케이션·운영체제·하이퍼바이저·시스템 관리자·서비스 제공자·인프라 운영자 등 |
| 원격 증명 | 신뢰 실행 환경이 정상 하드웨어와 기대한 코드로 실행 중인지 외부에서 확인. 확인 결과에 따라 키를 내주는 방식으로 쓰임 |
| 구현 형태 | Confidential Computing Consortium 용어로 Confidential Process·Confidential Container·Confidential VM·Confidential Library 등. 격리 범위와 신뢰 경계는 구현 기술마다 다름 |
| 한계 | 내부 애플리케이션 취약점·권한 설계 오류, 부채널 공격, 구현·펌웨어·마이크로코드 취약점, 증명 이후의 구성 변경과 키 관리, 서비스 거부(DoS:Denial of Service), 성능·호환성 제약은 별도로 평가 |

- 기밀 컴퓨팅은 저장 중·전송 중 암호화(Encryption in Transit)를 대체하지 않고 보완한다. 세 상태를 함께 보호해야 데이터가 처리 환경 밖으로 평문으로 나가지 않는다.

### 5.4 점검 증거

| 영역 | 요청할 증거 | 부족한 신호 |
|------|------------|-------------|
| 수집 최소화 | 수집 항목과 목적 대응표, 로그 마스킹 설정 | 목적 없이 수집한 항목, 로그에 비밀 값 |
| 위치 | 저장·복제·백업 지역, 원격 접근 위치, 위탁 사업자 목록 | 백업·복제 지역 모름 |
| 흐름·계보 | 데이터 흐름도, 연동 목록, 파생 데이터 계보 | 설계 문서만 있고 실제 흐름과 다름 |
| 무결성 | 쓰기 권한, 변경 기록, 서명·MAC 적용, 백업 복원 시험 기록 | 복원 시험 없음, 해시를 데이터와 함께 보관 |
| 저장 중 | 암호화 계층, 키 위치와 사용 권한, 백업·스냅숏 암호화 | 키와 데이터 같은 위치, 백업 평문 |
| 전송 중 | 구간별 프로토콜·버전, TLS 종료 지점, 내부 통신 암호화 | 내부 평문, 인증서 검증 비활성 |
| 사용 중 | 화면 표시 정책, 덤프 설정, 관리자 접근 기록, 격리 방식 | 전체 값 표시, 덤프 파일 방치 |
| 기준선 조정 | 선택한 기준선, 범위 지정·조정 기록과 승인 | 근거 없는 제외, 승인 없음 |

## 관련 문서

- 이전: [Data Classification & Handling](data-classification.md)
- 다음: [Data Protection Technologies](data-protection-technologies.md)
- 암호화 적용 지점: [Cryptography in Practice](../cryptography/cryptography-in-practice.md)
- 개인정보 수명주기: [Privacy](../governance-risk-compliance/privacy.md)
- 로드맵: [Asset & Data Security](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NIST CSF 2.0 | 상태별 데이터 보안 결과, 백업 |
| *NIST SP 800-53 Rev. 5* | 저장 중·전송 중 보호, 무결성 통제 |
| *NIST SP 800-53B* | 통제 기준선과 조정 활동 |
| *NIST SP 800-37 Rev. 2* | 범주화 이후 통제 선택·조정 단계 |
| *ISO/IEC 27002:2022* | 정보 전송·암호 사용·기록 보호 통제 |
| CSA 클라우드 보안 지침 | 데이터 보안 수명주기 단계 |
| Confidential Computing Consortium | 기밀 컴퓨팅 정의·구현 형태 |
| GDPR, 한국 개인정보 보호법 | 데이터 최소화·최소 수집 원칙 |

- 수명주기 그림, 상태 표, 수집 최소화 질문, 위치 관점 표, 흐름·계보 쓰임 표, 무결성 통제 표, 상태별 통제 표, 기준 선택 그림과 활동 표, 실수 표는 위 자료를 재구성한 해설이다.
