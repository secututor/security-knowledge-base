# Threat Intelligence

> 약어: OASIS=구조화 정보 표준 발전 기구, FIRST=Forum of Incident Response and Security Teams, CISA=미국 사이버보안·인프라보안청, MITRE=미국 비영리 연구기관(ATT&CK 운영), RFC=IETF 표준 문서(Request for Comments), IETF=인터넷 표준화 기구(Internet Engineering Task Force)

## 1. 개요 (What)

위협 인텔리전스(Threat Intelligence)는 **공격자와 공격에 관한 정보를 모으고 검증하고 분석해, 조직이 무엇을 막고 무엇을 찾아야 할지 결정하는 데 쓸 수 있게 만든 지식**이다.
정보(Information)와 인텔리전스의 차이는 **맥락과 쓸모**다. "이 IP(Internet Protocol) 주소가 악성이다"는 정보이고, "우리 업종을 노리는 이 그룹이 이 주소를 써서 이 방식으로 침투하고 있으니, 이 로그를 보고 이 규칙을 추가하라"는 인텔리전스다.

일기예보에 비유하면, 기온과 기압 수치만 나열한 자료는 정보이고, "내일 오후 이 지역에 폭우가 오니 배수로를 점검하라"는 예보가 인텔리전스다. 예보는 지역(우리 조직)에 맞춰야 하고, 시간이 지나면 낡는다.

이 문서는 다섯 가지를 다룬다.
- 인텔리전스의 수준과 독자 ([3.1 수준과 독자](#31-수준과-독자))
- 지표(IoC)와 행동(TTP)의 차이 ([3.2 IoC와 TTP](#32-ioc와-ttp))
- 어디서 얻고 어떻게 검증하는가 ([3.3 출처](#33-출처), [3.4 검증 신뢰도 유효기간](#34-검증-신뢰도-유효기간))
- 어떻게 공유하는가 ([3.5 공유와 배포 범위](#35-공유와-배포-범위))
- 탐지·대응·우선순위에 어떻게 쓰는가 ([3.6 활용](#36-활용))

인텔리전스를 탐지 규칙(Detection Rule)으로 바꾸는 방법은 [Threat Detection](threat-detection.md), 취약점의 악용 정보를 패치 우선순위에 쓰는 방법은 [Vulnerability & Patch Management](vulnerability-patch-management.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 왜 필요한가

- **모든 것을 막을 수 없다.** 인력과 예산은 한정되어 있다. 지금 우리를 노리는 위협이 무엇인지 알아야 우선순위를 정할 수 있다.
- **탐지에는 "무엇을 찾을지"가 필요하다.** 공격자가 실제로 쓰는 기법과 지표를 알아야 탐지 규칙과 헌팅 가설(Hunting Hypothesis)을 만들 수 있다.
- **남이 먼저 당한 공격에서 배울 수 있다.** 같은 업종·지역의 조직이 겪은 공격 정보는 우리에게 오기 전에 대비할 시간을 준다.
- **사고 대응의 속도를 높인다.** 발견한 지표가 알려진 공격 그룹·도구와 연결되면, 그들이 다음에 무엇을 하는지 미리 알고 찾을 수 있다.

### 2.2 인텔리전스 순환

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    R["요구 정의<br>무엇을 알아야 하나"] --> C["수집"]
    C --> P["처리<br>정리·정규화"]
    P --> A["분석<br>맥락·판단"]
    A --> D["배포<br>독자별 형태"]
    D --- F(["피드백<br>쓸모 있었나"]) --> R
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class F aux
```

텍스트 설명: 먼저 조직이 무엇을 알아야 하는지(요구)를 정하고, 그에 맞는 정보를 수집한다. 수집한 정보를 정리·정규화하고, 분석해 조직에 맞는 맥락과 판단을 붙인 뒤, 경영진·SOC(Security Operations Center)·시스템 담당자 등 독자별 형태로 배포한다.
배포한 인텔리전스가 실제로 쓸모 있었는지 피드백을 받아 다음 요구 정의(Requirements)에 반영한다.

- 이 순환은 정보기관의 인텔리전스 순환(Intelligence Cycle)에서 온 개념 모델로, 자료와 기관에 따라 단계 이름과 수가 다르다. 예를 들어 미국 정보공동체(Intelligence Community)는 Planning, Collection, Processing, Analysis, Dissemination, Evaluation의 6단계로 설명하며, 위 그림의 "피드백"은 Evaluation을 실무적으로 풀어 쓴 것이다.
- 가장 자주 빠지는 단계는 **요구 정의**다. 요구 없이 수집하면 피드(Feed)만 쌓이고 쓰이지 않는다. 조직이 꼭 답을 얻어야 하는 질문을 우선 정보 요구(PIR:Priority Intelligence Requirements)로 정해 두는 방식이 쓰인다. PIR은 원래 군사·정보 분야에서 지휘관의 의사결정에 필요한 우선순위 정보 요구를 뜻하는 용어이며, 사이버 위협 인텔리전스에서는 조직의 핵심 의사결정에 필요한 위협 질문을 정의하는 데 응용한다.

## 3. 상세 (Details)

### 3.1 수준과 독자

| 수준 | 질문 | 내용 예 | 주 독자 | 시간 범위 |
|------|------|--------|---------|----------|
| 전략(Strategic) | 어떤 위협이 우리 사업에 중요한가 | 업종을 노리는 위협 동향, 지정학적 요인, 규제 변화 | 경영진, 위험 관리(Risk Management) | 수개월~수년 |
| 운영(Operational) | 어떤 공격이 진행되거나 다가오는가 | 특정 캠페인, 공격 그룹의 목표와 일정, 대상 | 보안 책임자, 사고 대응 | 수일~수개월 |
| 전술(Tactical) | 공격자는 어떻게 하는가 | TTP(Tactics, Techniques, and Procedures), 공격 도구 사용 방식 | 탐지 엔지니어(Detection Engineer), 헌터, 설계자 | 수주~수개월 |
| 기술(Technical) | 무엇을 차단·검색하나 | IoC(Indicator of Compromise): 해시, 주소, 도메인 | SOC, 보안 장비 | 수시간~수주 |

- 네 수준은 활용 목적과 독자에 따른 실무적 분류이며 국제 표준의 분류 체계가 아니다. 이름, 시간 범위, 경계는 **자료마다 다르다.** 전술과 기술을 하나로 묶기도 하고, 운영과 전술의 경계를 다르게 긋기도 한다. 실제 인텔리전스 산출물은 여러 수준을 함께 담는 경우가 많다. 조직 안에서 정의를 정해 일관되게 쓴다.
- 같은 사건도 독자에 따라 다른 형태로 만든다. 경영진에게는 "이 랜섬웨어 그룹이 우리 업종을 노리고 있고 예상 피해는 이 정도"를, SOC에게는 지표 목록과 탐지 규칙을 준다.

### 3.2 IoC와 TTP

| 구분 | IoC | TTP |
|------|-----|-----|
| 무엇 | 침해를 나타내는 관찰 가능한 흔적 | 공격자가 목표를 이루는 행동 방식 |
| 예 | 악성 파일 해시, 명령·제어(Command and Control) 서버 주소·도메인, 악성 URL(Uniform Resource Locator) | 피싱 → 매크로 실행 → 자격 증명(Credential) 덤프 → 원격 실행으로 내부 이동(Lateral Movement) |
| 활용 | 차단 목록(Denylist), 과거 로그 검색, 경보 보강 | 행위 탐지 규칙, 헌팅 가설, 통제 설계 |
| 수명 | 짧음(공격자가 쉽게 바꿈) | 긺(바꾸는 데 비용이 큼) |
| 표현 | 개별 값 | MITRE ATT&CK 기법 등 |

- IoC는 빠르고 확실하지만 빨리 낡는다. TTP는 오래가지만 탐지로 바꾸는 데 분석과 조정이 필요하다. 지표 수준별 공격자 부담은 [Threat Detection 2.1 탐지가 어려운 이유](threat-detection.md#21-탐지가-어려운-이유)의 Pyramid of Pain에 있다.
- *RFC 9424* (*Indicators of Compromise (IoCs) and Their Role in Attack Defence*, Informational)는 IoC의 종류와 Pyramid of Pain, 발견·평가·공유·배포·탐지·대응·수명 종료(End of Life), 신뢰도·최신성(Freshness)·정밀도(Precision)·취약성(Fragility), 공유할 때 필요한 맥락과 오탐(False Positive)·미탐(False Negative)의 한계를 정리한다. IoC를 단순한 차단 목록이 아니라 분석·탐지·대응에 쓰는 관찰 지표로 본다.
- 같은 관찰 값이라도 맥락이 없으면 쓸모가 줄어든다. 지표에는 **무엇과 관련된 지표인지(공격 그룹·도구·캠페인), 언제 관찰되었는지, 어떤 단계에서 쓰였는지**를 함께 붙인다.

### 3.3 출처

| 출처 | 예 | 특징 |
|------|----|------|
| 내부 | 자체 사고·경보·헌팅 결과, 차단 기록 | 우리 환경에 가장 정확. 가장 먼저 쓸 출처 |
| 공개(OSINT:Open Source Intelligence) | 보안 업체 보고서, 연구자 공개 자료, 공개 피드 | 양이 많고 품질이 고르지 않음 |
| 상용 | 위협 인텔리전스 서비스 | 정리·맥락이 풍부하지만 비용, 공급자마다 범위 다름 |
| 정보 공유 조직 | ISAC(Information Sharing and Analysis Center)·ISAO(Information Sharing and Analysis Organization), 업계 협의체 | 같은 업종·지역의 실제 공격 정보 |
| 정부·공공 | 국가 CERT(Computer Emergency Response Team), CISA 등의 경보와 지표 | 신뢰도가 높은 편, 공개 범위 제한이 있을 수 있음 |
| 제품 내장 | 보안 제품이 제공하는 평판·지표 정보 | 편리하지만 내용과 근거를 확인하기 어려움 |

- ISAC은 미국에서 중요 기반시설(Critical Infrastructure) 분야별 정보 공유 조직으로 도입된 개념으로, 주로 특정 산업(금융, 에너지, 통신 등) 단위로 운영된다. ISAO는 특정 산업에 직접 묶이지 않고 지역·관심사 등 다양한 단위로 구성할 수 있는 정보 공유 조직 모델이다. 다만 ISAC도 다른 산업·정부와 공유하고, ISAO도 특정 산업 중심으로 운영될 수 있어 엄격히 배타적인 유형은 아니며, 설립 배경과 주된 참여 범위의 차이로 이해한다. 이름과 운영 방식은 국가와 조직마다 다르다.
- **피드를 많이 붙인다고 좋아지지 않는다.** 출처끼리 중복되고, 품질이 낮은 피드는 오탐만 늘린다. 출처별로 실제 정탐에 기여한 비율을 보고 유지 여부를 판단한다.

### 3.4 검증 신뢰도 유효기간

| 확인할 것 | 내용 | 예 |
|----------|------|----|
| 출처 신뢰도(Source Reliability) | 출처가 과거에 얼마나 정확했나 | 정탐 기여가 높은 공유 조직 vs 검증 안 된 공개 목록 |
| 정보 신뢰도(Information Credibility) | 이 정보 자체가 다른 근거로 확인되는가 | 여러 출처에서 독립적으로 확인됨 |
| 맥락 | 무엇·언제·어떤 단계의 지표인가 | 특정 캠페인의 2단계 명령·제어 서버 |
| 유효기간 | 아직 공격자가 쓰고 있는가 | 수주 전 보고된 주소, 지금은 다른 용도 |
| 오탐 가능성 | 정상 서비스와 겹치지 않는가 | 공용 클라우드·CDN(Content Delivery Network) 주소, 널리 쓰이는 정상 도메인 |

- **공유 인프라(Shared Infrastructure) 주소는 특히 조심한다.** IP 주소는 클라우드, 프록시, VPN(Virtual Private Network), 통신사 공유 주소 변환(Carrier-Grade NAT) 등으로 여러 시스템·사용자가 함께 쓸 수 있고, 공격자가 침해한 정상 서버를 쓰기도 한다. 그 주소와 통신했다는 사실만으로 악성이라고 단정할 수 없고, 차단하면 정상 서비스까지 막힐 수 있다.
  - IP 단독보다 관련 도메인·URL·TLS(Transport Layer Security) 인증서·통신 패턴과 함께 분석한다.
  - 신뢰도가 낮거나 공유 인프라에 해당하는 지표는 먼저 경보·모니터링·검색에 쓰고, 악성 연관성이 충분히 확인되면 차단을 검토한다.
  - 공유 인프라라고 절대 차단하지 말라는 뜻은 아니다. 근거가 충분하고 피해 확산 위험이 높으면 서비스 영향을 평가한 뒤 차단할 수 있다.
- 지표에는 **만료(Aging)** 를 둔다. 오래된 지표는 점수를 낮추거나 차단 목록에서 빼고, 검색용으로만 남긴다.
- 유효기간은 지표 종류만으로 고정하지 않는다. 출처 신뢰도, 최신성, 정밀도, 공격자가 바꾸기 쉬운 정도, 실제 관찰 시점, 공유 인프라 여부를 함께 보고 정한다. 예를 들어 파일 해시는 정밀도가 높지만 공격자가 파일을 조금만 바꿔도 달라져 쉽게 무력화되고, IP 주소·도메인은 인프라를 바꾸는 비용 때문에 더 오래 쓰이는 경우가 있다. 반면 공유 클라우드·CDN의 주소는 재할당되어 시간이 지나면 정밀도가 떨어진다. *RFC 9424*도 수명 종료를 초기 신뢰도·취약성·정밀도·공격자 TTP의 변화로 판단하고, 더 이상 유효하지 않은 IoC는 탐지에서 빼도록 권고한다.
- 출처의 신뢰도와 정보의 신뢰도를 나눠 등급을 매기는 방식이 인텔리전스 실무에서 쓰인다. 대표적인 것이 NATO·군사 정보 분야에서 써 온 Admiralty 계열 체계다([5.3 출처와 정보의 신뢰도 평가](#53-출처와-정보의-신뢰도-평가)). 이것은 STIX·TLP 같은 사이버 보안 표준이 아니라 정보 분석의 평가 방식이다. 어떤 체계를 쓰든 조직 안에서 기준을 정해 일관되게 붙인다.
- 위협 정보를 바로 차단에 쓰기 전에 **내부 영향을 확인**한다. 정상 업무 도메인이 목록에 섞여 있으면 차단 자동화가 장애를 만든다.

### 3.5 공유와 배포 범위

정보를 받기만 하는 조직보다 **주고받는 조직**이 더 많이 얻는다. 다만 공유에는 범위와 형식의 약속이 필요하다.

**TLP(Traffic Light Protocol)** 는 FIRST가 관리하는, 정보를 받은 사람이 **누구에게까지 다시 공유할 수 있는지** 표시하는 표기 체계다. 현행 *TLP 2.0*은 네 가지 색 라벨(RED, AMBER, GREEN, CLEAR)을 정의하고, AMBER+STRICT는 AMBER에 추가 제한을 붙인 표기다.

| 표기 | 다시 공유할 수 있는 범위 |
|------|----------------------|
| TLP:RED | 정보가 전달된 특정 교환·회의·대화의 참여자만. 회의에서 공유했다면 그 회의 참석자 |
| TLP:AMBER+STRICT | 받은 조직 안에서만. 고객에게는 공유할 수 없음 |
| TLP:AMBER | 받은 조직 안과, 보호를 위해 알아야 할 필요가 있는 그 조직의 고객 |
| TLP:GREEN | 같은 커뮤니티 안. 공개 채널에는 올리지 않음 |
| TLP:CLEAR | 제한 없음(공개 가능) |

- TLP는 공유 범위를 수신자에게 분명히 알리는 정보 취급 표시이지, 암호화·접근 통제(Access Control)·DLP(Data Loss Prevention) 같은 기술적 보호가 아니다. 범위를 지키려면 받은 조직이 별도의 기술적·관리적 통제를 둔다.
- 공유 전에 **민감 정보를 제거**한다. 내부 시스템 이름, 피해자 정보, 개인정보, 아직 공개되지 않은 취약점 세부가 섞여 나가지 않게 한다.

**기계 간 공유 형식**

| 표준 | 역할 |
|------|------|
| STIX(Structured Threat Information Expression) | 위협 정보(지표, 공격 그룹, 악성 프로그램, 공격 기법, 관계 등)를 객체·속성·관계·패턴으로 표현하는 언어와 직렬화 형식(JSON:JavaScript Object Notation) |
| TAXII(Trusted Automated eXchange of Intelligence Information) | 위협 정보를 HTTPS(Hypertext Transfer Protocol Secure) 기반 RESTful API(Application Programming Interface)로 주고받는 응용 계층 프로토콜 |

- STIX와 TAXII는 OASIS CTI(Cyber Threat Intelligence) TC(Technical Committee)가 관리한다. STIX는 "무엇을", TAXII는 "어떻게 주고받는가"를 정한다. 두 표준은 서로 보완하지만 독립적이어서, TAXII는 STIX 이외의 데이터도 나를 수 있고 STIX도 특정 전송 방식에 묶이지 않는다.
- MISP는 Malware Information Sharing Platform이라는 이름으로 시작했지만, 지금은 악성코드에 한정되지 않고 위협 정보의 수집·저장·분석·상관관계 분석(Correlation)·공유를 지원하는 오픈소스 위협 인텔리전스 플랫폼으로 발전했다. TIP(Threat Intelligence Platform)는 이런 기능을 하는 플랫폼의 일반 명칭이다. 많은 조직이 MISP나 상용 TIP로 지표를 모으고, 중복을 없애고, 점수를 매기고, SIEM(Security Information and Event Management)·차단 장비로 배포한다.

### 3.6 활용

| 활용처 | 방법 | 관련 문서 |
|-------|------|----------|
| 탐지 | 지표 일치 경보, TTP 기반 규칙 추가, 경보 보강 | [Threat Detection](threat-detection.md), [SIEM & Security Data Pipeline 3.3 보강](siem-data-pipeline.md#33-보강) |
| 과거 검색 | 새 지표로 과거 로그를 검색해 이미 침해되었는지 확인 | [Security Logging 3.6 보존](security-logging.md#36-보존) |
| 헌팅 | 공격 그룹의 TTP에서 가설 도출 | [Threat Hunting & Adversary Emulation](threat-hunting-emulation.md) |
| 사고 대응 | 발견한 지표를 공격 그룹·도구와 연결해 다음 행동 예측, 범위 확장 검색 | [Incident Response 3.3 분석과 범위 파악](incident-response.md#33-분석과-범위-파악) |
| 취약점 우선순위 | 실제 악용 정보(예: CISA KEV(Known Exploited Vulnerabilities))로 패치 순서 결정 | [Risk Scoring](../threat-modeling/risk-scoring.md) |
| 위협 모델링·설계 | 실제 공격 기법을 위협 모델과 통제 설계에 반영 | [Threat Modeling](../threat-modeling/README.md) |
| 경영진 보고 | 업종 위협 동향과 대비 상태 | — |

- 인텔리전스의 가치는 **결정을 바꿨는가**로 잰다. 수집한 지표 수가 아니라, 인텔리전스 덕분에 추가된 탐지, 앞당겨진 패치, 막아낸 공격으로 본다.
- 공격 주체를 특정하는 일(Attribution)은 TTP, 인프라 재사용, 악성코드 특성, 표적, 캠페인 간 연관성을 종합해야 하는 어려운 분석이다. 공격자가 남의 인프라를 침해해 쓰거나, VPN·프록시로 출처를 숨기거나, 도구를 공유·모방하거나, 다른 그룹으로 위장(False Flag)할 수 있어 틀리기 쉽다.
- 일반적인 기업 보안 운영에서는 주체를 단정하기보다 공격자의 TTP, 사용 인프라, 침해 범위, 대응에 필요한 행동을 파악하는 데 우선순위를 두는 것이 실용적이다. 이것은 실무적 우선순위이며, 국가기관·수사기관·전략 분석 조직에는 주체 특정 자체가 중요한 결정 요소일 수 있다. 귀속 판단을 할 때는 근거와 확신도를 밝히고 새 증거에 따라 갱신한다.

### 3.7 어디에 쓰이는가

| 영역 | 인텔리전스 적용 |
|------|---------------|
| Web·API | 자격 증명 대입에 쓰이는 주소·도구 정보, 유출 계정 정보로 선제 비밀번호 재설정 → [Identity Attacks](../pki-identity/identity-attacks.md) |
| Cloud | 클라우드 계정을 노리는 기법과 악용되는 서비스 정보 → [Cloud Security Operations](../../cloud-security/cloud-security-operations/README.md) |
| 5G | 이동통신 사업자 간 시그널링 공격 정보, 통신 분야 정보 공유 조직 → [5G Security Risks](../../5g-security/security-risks/README.md) |
| AI | AI 시스템 대상 공격 기법(MITRE ATLAS:Adversarial Threat Landscape for Artificial-Intelligence Systems), 악성 모델·데이터셋 정보 → [AI Security](../../ai-security/README.md) |
| 공급망 | 침해된 패키지·업데이트 서버 정보 → [Software Supply Chain Security](../secure-development/software-supply-chain.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 요구 정의 없이 피드만 수집 | 데이터는 쌓이지만 결정에 쓰이지 않음 | 우선 정보 요구를 정하고 그에 맞춰 수집 |
| 검증 없이 지표를 차단에 자동 반영 | 정상 서비스 차단, 장애 | 내부 영향 확인, 신뢰도 낮은 지표·공유 인프라 주소는 먼저 경보·검색용으로 |
| 지표에 만료가 없음 | 낡은 지표로 오탐 증가, 목록 비대화 | 신뢰도·최신성·정밀도·공유 인프라 여부에 따른 만료와 점수 감소 |
| 지표만 쓰고 TTP를 쓰지 않음 | 공격자가 인프라만 바꿔도 놓침 | TTP를 탐지·헌팅·설계에 반영 |
| 맥락 없는 지표 | 경보를 받아도 판단 불가 | 관련 그룹·캠페인·단계·관찰 시점 첨부 |
| 공유 시 민감 정보 포함 | 피해자·내부 구조 노출 | 공유 전 정제, 검토 절차 |
| TLP 범위 위반 | 공유 커뮤니티의 신뢰 상실, 정보 차단 | TLP 교육, 재배포 전 표기 확인 |
| 받기만 하고 주지 않음 | 공유 관계에서 얻는 정보가 줄어듦 | 정제된 내부 지표·사례 공유 |
| 피드별 효과를 측정하지 않음 | 품질 낮은 피드가 계속 오탐 유발 | 출처별 정탐 기여율 측정 |
| 공격 주체 단정 | 잘못된 대응 방향, 대외 혼란 | 주체보다 기법·대상 중심, 확신도 표기 |

점검 시 확인할 것: 우선 정보 요구의 정의와 갱신, 출처 목록과 출처별 효과 측정, 지표의 검증·신뢰도·만료 기준, 차단 자동화 전 영향 확인 절차, 공유 인프라 주소 처리 기준, 인텔리전스가 탐지·헌팅·패치 우선순위에 반영된 기록, 외부 공유 정책과 정제 절차, TLP 준수, 독자별 배포 형태와 피드백 기록.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 STIX의 구성

STIX는 위협 정보를 객체와 관계로 표현한다.

| 객체 분류 | 내용 | 예 |
|----------|------|----|
| STIX Domain Object(SDO) | 분석 수준의 위협 정보 개념 | Attack Pattern, Campaign, Course of Action, Grouping, Identity, Indicator, Infrastructure, Intrusion Set, Location, Malware, Malware Analysis, Note, Observed Data, Opinion, Report, Threat Actor, Tool, Vulnerability |
| STIX Cyber-observable Object(SCO) | 관찰된 사실(별도 목록으로 정의) | 파일, IP 주소, 도메인 이름, URL, 프로세스, 네트워크 트래픽 등 |
| STIX Relationship Object(SRO) | SDO·SCO 사이의 관계 | Relationship(예: Malware *uses* Attack Pattern), Sighting(어디서 관찰되었나) |

- Indicator 객체는 탐지 조건을 STIX 패턴 언어(Patterning Language)로 표현한다. 유효 시작 시점 `valid_from`은 필수이고, 종료 시점 `valid_until`은 선택이다. 만료 관리를 형식 안에서 표현할 수 있다.
- 공통 속성(Common Properties) `confidence`(0~100)는 작성자가 판단한 신뢰도이며, 대상이 실제로 악성일 확률을 객관적으로 보증하는 값이 아니다.
- 배포 표기(TLP 등)는 Marking Definition을 두고, 객체 전체에는 `object_marking_refs`, 특정 속성에는 `granular_markings`로 붙인다.

### 5.2 TAXII의 구성

| 요소 | 내용 |
|------|------|
| Discovery | 서버가 제공하는 API(Application Programming Interface) Root 목록을 알려 줌 |
| API Root | Collection과 관련 기능을 묶는 논리적 단위. 고유 URL을 가지며 신뢰 그룹(Trust Group)·접근 경계를 나눌 수 있음(예: 커뮤니티별) |
| Collection | 위협 정보 객체를 논리적으로 묶어 요청·응답 방식으로 주고받는 단위. 클라이언트가 가져오거나 올리며, 읽기·쓰기 권한을 따로 둘 수 있음 |

- 계층은 Discovery → API Root → Collection이다. 한 서버가 여러 API Root를, 한 API Root가 여러 Collection을 가질 수 있어, 신뢰 그룹·접근 권한을 API Root나 Collection 단위로 나눈다.
- TAXII는 HTTPS 위에서 동작하며, 서버 인증과 클라이언트 인증·인가(Authorization)는 구현과 배치에서 정한다. 공유 커뮤니티에 참여할 때는 인증 방식과 Collection별 읽기·쓰기 권한을 확인한다.

### 5.3 출처와 정보의 신뢰도 평가

Admiralty 계열 체계는 출처 신뢰도(Source Reliability)를 A~F, 정보 신뢰도(Information Credibility)를 1~6으로 따로 매긴다. 아래는 대표적인 설명이며, 세부 표현은 NATO·각국 기관마다 차이가 있다.

| 코드 | 출처 신뢰도 | 코드 | 정보 신뢰도 |
|:---:|------|:---:|------|
| A | 완전히 신뢰할 수 있음(Completely reliable) | 1 | 다른 출처로 확인됨(Confirmed by other sources) |
| B | 대체로 신뢰할 수 있음(Usually reliable) | 2 | 아마도 사실(Probably true) |
| C | 상당히 신뢰할 수 있음(Fairly reliable) | 3 | 사실일 가능성 있음(Possibly true) |
| D | 대체로 신뢰하기 어려움(Not usually reliable) | 4 | 의심스러움(Doubtful) |
| E | 신뢰할 수 없음(Unreliable) | 5 | 사실일 가능성이 낮음(Improbable) |
| F | 평가할 수 없음(Reliability cannot be judged) | 6 | 진위를 평가할 수 없음(Truth cannot be judged) |

- 예를 들어 `B2`는 대체로 신뢰할 수 있는 출처가 아마도 사실인 정보를 제공했다는 뜻이다. 두 축을 나누면 "믿을 만한 출처의 미확인 정보"와 "모르는 출처의 확인된 정보"를 구별할 수 있다.

### 5.4 분석 모델

| 모델 | 내용 | 쓰임 |
|------|------|------|
| Diamond Model | 침입 사건을 공격자(Adversary)·능력(Capability)·인프라(Infrastructure)·피해자(Victim)의 네 요소와 그 관계로 분석 | 하나의 요소에서 다른 요소로 확장(Pivot)해 연관 활동을 찾음(예: 공격 도메인 → 같은 인프라의 다른 도메인·악성코드·캠페인) |
| Cyber Kill Chain | Lockheed Martin이 제시한 침입 단계 모델(정찰 → 무기화(Weaponization) → 전달 → 악용 → 설치 → 명령·제어 → 목표 행동(Actions on Objectives)) | 어느 단계에서 끊을 수 있는지 방어 지점 분석. 모든 공격이 이 순서로 진행된다는 보편 모델은 아님 |
| MITRE ATT&CK | 관찰된 공격자 행동의 전술·기법 지식베이스 | TTP를 공통 언어로 기록·비교, 탐지 커버리지와 연결 |

- 모델들은 서로 대체 관계가 아니다. Kill Chain은 큰 단계를, ATT&CK은 단계 안의 구체적 기법을, Diamond Model은 한 사건의 요소 간 연결을 본다.
- ATT&CK의 전술·식별자는 판에 따라 바뀌므로 기준 버전을 적는다 → [Threat Detection 5.1 ATT&CK의 구조](threat-detection.md#51-attck의-구조).

### 5.5 인텔리전스 프로그램 지표

| 지표 | 보는 것 |
|------|--------|
| 요구 충족률 | 우선 정보 요구 중 답을 얻은 비율 |
| 출처별 정탐 기여 | 출처가 제공한 지표가 실제 정탐에 기여한 비율 |
| 반영 건수 | 인텔리전스로 추가·수정된 탐지 규칙, 앞당겨진 패치 |
| 반영 소요 시간 | 정보 수신부터 탐지·차단 반영까지 |
| 오탐 유발 | 인텔리전스 지표로 인한 오탐 비율 |
| 공유 기여 | 외부에 공유한 정제 지표·보고서 |

### 5.6 점검 증거

| 항목 | 요청할 증거 | 빈틈의 신호 |
|------|------------|------------|
| 요구 | 우선 정보 요구 목록과 갱신 기록 | 요구 없이 피드 목록만 있음 |
| 출처 | 출처 목록, 계약·참여 조직, 효과 측정 | 효과 측정 없이 피드 누적 |
| 처리 | 검증·점수·만료 기준 | 만료 없는 지표, 근거 없이 공유 인프라 주소 차단 |
| 반영 | 탐지·헌팅·패치 반영 기록 | 수집만 하고 반영 기록 없음 |
| 공유 | 공유 정책, 정제 절차, TLP 표기 | 정제 없이 원본 보고서 공유 |
| 배포 | 독자별 산출물, 피드백 | 경영진 보고 없음, 피드백 없음 |

## 관련 문서

- 이전: [Incident Response](incident-response.md)
- 다음: [Vulnerability & Patch Management](vulnerability-patch-management.md)
- 지표 수준과 탐지: [Threat Detection](threat-detection.md)
- 악용 정보와 우선순위: [Risk Scoring](../threat-modeling/risk-scoring.md)
- 로드맵: [Security Operations](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| OASIS STIX, TAXII 명세 | 위협 정보 표현 형식과 교환 프로토콜 |
| FIRST *TLP 2.0* | 배포 범위 표기 |
| *RFC 9424* (Informational) | IoC의 종류·수명·정밀도·취약성·공유 고려 사항, 공유 IP의 한계 |
| MITRE ATT&CK | TTP 표현 |
| *The Diamond Model of Intrusion Analysis*, Lockheed Martin Cyber Kill Chain 자료 | 분석 모델 |
| 미국 정보공동체 Intelligence Cycle 설명, CERT-EU *Cyber Threat Intelligence Framework* | 인텔리전스 순환, 귀속 판단의 근거·확신도 |
| MISP 프로젝트 공식 문서 | TIP의 예 |
