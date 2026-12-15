# Software Supply Chain Security

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, NTIA=미국 국가통신정보청, CISA=미국 사이버보안·인프라보안청, OWASP=Open Worldwide Application Security Project, OpenSSF=Open Source Security Foundation, ISO/IEC=국제표준화기구/국제전기기술위원회, ECMA=Ecma International(정보통신 표준화 기구), ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

소프트웨어 공급망 보안은 **내가 만든 코드뿐 아니라, 가져다 쓴 구성요소와 그것을 빌드·배포하는 과정 전체를 믿을 수 있게 만드는 활동**이다.
현대 애플리케이션은 직접 작성한 코드보다 오픈소스 라이브러리·컨테이너 기본 이미지(Container Base Image)·빌드 도구가 훨씬 많은 경우가 흔하다. 그중 하나가 취약하거나 변조되면 내 제품도 함께 위험해진다.

식당에 비유하면, 주방 위생을 아무리 지켜도 납품받은 재료가 상했거나 배송 중에 누가 바꿔치기하면 손님이 탈이 난다. 그래서 재료의 원산지 표시(SBOM:Software Bill of Materials), 납품 과정의 봉인(서명), 생산 이력(출처 증명(Provenance))을 확인한다.

이 문서는 네 가지를 다룬다.
- 의존성에서 생기는 위험은 무엇인가 ([3.1 의존성 위험](#31-의존성-위험))
- 의존성을 어떻게 안전하게 가져다 쓰는가 ([3.2 안전한 의존성 사용](#32-안전한-의존성-사용))
- SBOM은 무엇이고 어떻게 관리하는가 ([3.3 SBOM](#33-sbom))
- 빌드 결과를 어떻게 믿게 하는가 ([3.4 출처 증명과 서명](#34-출처-증명과-서명), [3.5 SLSA](#35-slsa))

구성요소를 찾는 도구(SCA:Software Composition Analysis)의 동작은 [Security Testing 3.4 SCA](security-testing.md#34-sca), 파이프라인 안에서 SBOM 생성·서명을 실제로 배치하는 방법은 [CI/CD Pipeline Security](cicd-pipeline-security.md), 새로 공개된 취약점이 내 제품에 해당하는지 판단하고 알리는 일은 [Vulnerability Response](vulnerability-response.md)에서 다룬다.

## 2. 배경 / 원리 (Why & How)

### 2.1 공급망의 구성과 공격 지점

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["소스 저장소"] --> B["빌드"]
    D["외부 의존성"] --> B
    B --> A["산출물"]
    A --> R["배포 저장소"]
    R --> U["사용자"]
    X1(["계정 탈취<br>악성 커밋"]) --- S
    X2(["악성·취약<br>패키지"]) --- D
    X3(["빌드 환경<br>변조"]) --- B
    X4(["산출물<br>바꿔치기"]) --- R
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class X1,X2,X3,X4 aux
```

텍스트 설명: 소스 저장소의 코드와 외부 의존성이 빌드를 거쳐 산출물(Artifact)이 되고, 배포 저장소를 통해 사용자에게 간다.
공격 지점은 각 단계에 있다. 저장소 계정 탈취(Account Takeover)와 악성 커밋(Malicious Commit), 악성·취약 패키지, 빌드 환경 변조, 배포 저장소의 산출물 바꿔치기다. 점선 상자는 공격 지점을 나타낸다.

| 공격 지점 | 알려진 사례 유형 |
|-----------|-----------------|
| 취약한 구성요소 | Apache Log4j2의 JNDI(Java Naming and Directory Interface) 처리 취약점으로 원격 코드 실행이 가능했던 Log4Shell처럼, 한 구성요소의 결함이 수많은 제품에 동시에 영향 |
| 악성 패키지(Malicious Package) | 이름을 비슷하게 만든 패키지, 탈취된 관리자 계정으로 올린 악성 버전, 관리 권한을 넘겨받은 사람이 넣은 악성 코드 |
| 장기간의 신뢰 구축 후 백도어(Backdoor) | 오픈소스 압축 도구 xz Utils에서, 오랜 기여 활동으로 프로젝트 안의 신뢰를 얻은 공격자가 배포 파일에 백도어를 넣은 사례. 유지보수자(Maintainer) 신뢰와 릴리스 무결성(Integrity)의 중요성을 보여 준다 |
| 빌드 환경 침해 | SolarWinds Orion의 빌드 환경에 침입해 빌드 과정에 악성 코드를 넣고, 정상 코드 서명 인증서(Code Signing Certificate)로 서명된 업데이트가 고객에게 배포된 사례 |
| 배포·도구 변조 | 개발자가 내려받아 쓰는 스크립트·도구가 변조되어 비밀 정보가 유출된 사례 |

### 2.2 왜 어려운가

- **간접 의존성(Transitive Dependency)이 깊다.** 직접 고른 라이브러리 10개가 수백 개의 간접 의존성을 끌고 온다. 대부분은 누가 관리하는지 모른다.
- **신뢰가 자동으로 전이된다.** 패키지 관리자(Package Manager)는 이름과 버전만 맞으면 내려받아 설치하고, 설치 스크립트를 실행하기도 한다.
- **정상 서명이 안전을 보장하지 않는다.** 디지털 서명(Digital Signature)은 산출물이 서명 뒤로 바뀌지 않았다는 것과 서명 키·인증서에 연결된 신원(Identity)을 확인하게 해 줄 뿐, 산출물 안에 취약점이나 악성 코드가 없다는 것은 보장하지 않는다. 빌드 환경이 침해되면 악성 코드도 정식 서명을 달고 나간다.
- **책임이 나뉘어 있다.** 오픈소스 관리자는 대개 자원봉사자이고, 사용 조직의 검증 책임은 남는다.

## 3. 상세 (Details)

### 3.1 의존성 위험

| 위험 | 내용 | 대응 |
|------|------|------|
| 알려진 취약점 | 공개된 취약점이 있는 버전 사용 | SCA로 지속 확인, 업데이트 정책 |
| Typosquatting | 인기 패키지와 철자가 비슷한 이름의 악성 패키지 | 이름 확인, 허용 목록(Allowlist), 사내 프록시 저장소 |
| Dependency Confusion | 사내 전용 패키지와 같은 이름의 패키지를 공개 저장소에 더 높은 버전으로 올려, 패키지 관리자가 공개 쪽을 고르게 함 | 사내 패키지에 네임스페이스·범위(Scope) 사용, 사내 패키지는 사내 저장소에서만 받도록 출처 강제(외부 조회 차단), 공개 저장소에 이름 선점. 패키지 관리자에 따라 여러 저장소를 함께 조회하므로 우선순위 설정만으로는 부족할 수 있다 |
| 계정 탈취·악성 관리자 | 정상 패키지의 새 버전에 악성 코드 | 버전 고정(Version Pinning), 새 버전 즉시 도입 자제, 변경 내용 확인 |
| 설치 스크립트 | 설치 과정에서 임의 코드 실행 | 가능한 곳에서 설치 스크립트 비활성화, 격리된 빌드 환경 |
| 유지보수 중단 | 취약점이 나와도 고쳐지지 않음 | 관리 활동 확인, 대체 구성요소 계획 |
| 라이선스 | 사용 조건 위반 | SCA 라이선스 검사, 허용 라이선스 정책 |
| AI 추천 패키지 | 존재하지 않는 이름을 공격자가 선점(Slopsquatting) | 실재·배포자 확인 → [Secure Coding 3.8 코드 리뷰](secure-coding.md#38-코드-리뷰) |

### 3.2 안전한 의존성 사용

| 단계 | 할 일 |
|------|------|
| 들이기 전 | 꼭 필요한지 판단(작은 기능은 직접 구현이 나을 수 있음), 관리 활동·관리자 수·보안 정책(Security Policy) 확인, 사내 허용 목록과 대조 |
| 받아 오기 | 사내 프록시·미러 저장소를 거쳐 받기, 저장소 출처 고정 |
| 고정 | 잠금 파일(Lock File)로 정확한 버전과 해시 고정, 빌드는 잠금 파일 기준으로만 설치 |
| 검증 | 패키지 해시·서명 확인(지원하는 생태계에서) |
| 갱신 | 자동 업데이트 PR(Pull Request)로 갱신하되 테스트·리뷰 후 병합, 공개 직후의 새 버전은 일정 기간 지켜본 뒤 도입하는 조직도 있다 |
| 지속 확인 | 출시 후에도 SCA 재검사, 새 취약점 공개 시 영향 판단 |

- OpenSSF Scorecard는 오픈소스 프로젝트의 보안 관행(브랜치 보호(Branch Protection), 코드 리뷰, 의존성 고정(Pinned Dependencies), 서명된 릴리스(Signed Releases) 등)을 자동으로 점검해 점수로 보여 준다. 휴리스틱 기반 자동 점검이라 오탐(False Positive)·미탐(False Negative)이 있을 수 있다. 구성요소를 고를 때 참고 자료로 쓸 수 있지만, 점수가 높다고 취약점이 없다는 뜻은 아니다.
- OpenSSF S2C2F(Secure Supply Chain Consumption Framework)는 오픈소스를 **가져다 쓰는 쪽**의 실천을 8개 실천 영역과 4단계 성숙도로 정리한 프레임워크다.

### 3.3 SBOM

SBOM은 **소프트웨어에 포함된 구성요소와 그 관계를 기계가 읽을 수 있는 형식으로 정리한 목록**이다. 식품의 성분표에 해당한다.

**왜 필요한가**
- 새 취약점이 공개되었을 때 "우리 제품 중 어디에 이 구성요소가 들어 있나"를 빠르게 답할 수 있다.
- 고객·조달 담당자에게 제품 구성을 투명하게 보여 준다.
- 라이선스·유지보수 중단 구성요소를 관리한다.

**최소 요소(Minimum Elements)**

NTIA가 정리한 SBOM 최소 요소는 세 묶음이다.

| 묶음 | 내용 |
|------|------|
| 데이터 필드 | 공급자 이름(Supplier Name), 구성요소 이름(Component Name), 버전, 그 밖의 고유 식별자(Other Unique Identifiers), 의존 관계(Dependency Relationship), SBOM 작성자(Author of SBOM Data), 작성 시각(Timestamp) |
| 자동화 지원(Automation Support) | 기계가 읽고 처리할 수 있는 형식(SPDX:Software Package Data Exchange, CycloneDX 등) |
| 실천과 절차(Practices and Processes) | 생성 빈도(새 버전마다), 깊이, 알려지지 않은 부분의 표시(Known Unknowns), 배포·접근 방법(Distribution and Delivery / Access Control), 오류 수정(Accommodation of Mistakes) |

- CISA는 NTIA의 최소 요소를 발전시킨 갱신판을 공개 의견수렴 초안으로 내놓았다. 정식 확정본은 아니며, 일부 필드 이름을 바꾸고(예: 공급자 이름 → 소프트웨어 생산자(Software Producer)) 구성요소 해시·라이선스·SBOM 생성 도구·생성 맥락(Generation Context) 같은 필드를 더한다. 정식판이 나오면 위 표를 함께 검토한다.

**형식**

| 형식 | 성격 |
|------|------|
| SPDX | Linux Foundation 프로젝트에서 시작한 형식. SPDX 2.x 계열의 한 판이 *ISO/IEC 5962*로 국제 표준화되었다(그 뒤의 SPDX 3.0이 별도 ISO 표준이 된 것은 아니다) |
| CycloneDX | OWASP 프로젝트에서 시작한 형식. *ECMA-424*로 표준화되었다. 소프트웨어 외에 서비스·하드웨어·머신러닝(ML:Machine Learning) 모델·암호 구성요소와 취약점 정보(VEX:Vulnerability Exploitability eXchange)도 표현할 수 있다 |

- 구성요소 식별에는 패키지 식별자(PURL:Package URL, *ECMA-427*로도 표준화)나 CPE(Common Platform Enumeration)를 쓴다. 식별자가 정확해야 취약점 정보와 자동으로 대조된다.

**SBOM의 종류**

SBOM은 언제 만들었느냐에 따라 담긴 정보가 다르다. CISA는 생성 시점에 따라 설계(Design), 소스(Source), 빌드(Build), 분석(Analyzed), 배포(Deployed), 실행(Runtime) SBOM으로 나눈다.

- 빌드 SBOM은 빌드의 입력과 산출물 정보를 쓰므로 실제 빌드 구성요소를 추적하는 데 유리하다. 다만 빌드 데이터가 불완전하거나 생성 도구가 일부를 빠뜨리면 정확도가 떨어진다. 완성된 산출물을 분석한 분석(Analyzed) SBOM은 실제 포함 여부를 확인하는 데 유리하므로, 두 SBOM을 서로 대조하면 누락을 줄일 수 있다.

**SBOM의 한계**
- SBOM은 목록이지 안전 증명이 아니다. 목록에 있는 구성요소가 안전한지는 따로 확인한다.
- 목록에 있는 취약한 구성요소가 실제로 악용 가능한지는 SBOM만으로 알 수 없다. 이를 알리는 것이 VEX이며 [Vulnerability Response](vulnerability-response.md)에서 다룬다.
- 만들고 보관만 하면 의미가 없다. 새 취약점 공개 시 검색할 수 있게 관리한다.

### 3.4 출처 증명과 서명

| 개념 | 답하는 질문 | 예 |
|------|------------|----|
| 서명(Signature) | 이 산출물은 어느 키로 서명되었고, 그 뒤로 바뀌지 않았나? (키를 누가 통제했고 정당한 권한이 있었는지는 키 관리(Key Management)·인증서·빌더 신뢰에 달림) | 패키지·컨테이너 이미지 서명 |
| 출처 증명(Provenance) | 이 산출물은 어떤 소스·어떤 빌드 시스템·어떤 입력으로 만들어졌나? | 빌드 플랫폼(Build Platform)이 남기는 서명된 빌드 기록 |
| 증명(Attestation) | 산출물에 대해 누가 어떤 사실을 주장하는가? | 출처 증명, 테스트 통과, SBOM, 취약점 검사 결과를 서명된 문서로 첨부 |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant SRC as 소스 저장소
    participant BP as 빌드 플랫폼
    participant REG as 배포 저장소
    participant C as 사용 측
    SRC->>BP: 커밋 기준 빌드 시작
    BP->>BP: 빌드, 산출물 해시 계산
    BP->>REG: 산출물 + 서명된 출처 증명
    C->>REG: 산출물과 출처 증명 요청
    C->>C: 서명·빌드 플랫폼·소스·해시 확인
    Note over C: 기대와 다르면 배포 거부
```

텍스트 설명: 빌드 플랫폼은 특정 커밋을 기준으로 빌드하고, 산출물의 해시와 소스·빌드 정보를 담은 출처 증명을 서명해 산출물과 함께 배포 저장소에 올린다.
사용 측은 산출물을 쓰기 전에 출처 증명의 서명, 신뢰하는 빌드 플랫폼이 만들었는지, 기대한 소스 저장소·브랜치에서 나왔는지, 산출물 해시가 일치하는지 확인하고, 다르면 배포를 거부한다.

- **서명만으로는 부족하다.** 빌드 환경이 침해되면 악성 산출물도 정상 서명된다. 출처 증명은 "어디서 어떻게 만들었나"를 함께 확인하게 해, 승인되지 않은 빌드 환경이나 예상 밖의 소스에서 나온 산출물을 거를 수 있게 한다.
- **검증하지 않는 서명은 효과가 없다.** 서명·출처 증명은 배포·실행 전에 사용 측이 확인하는 절차(정책)가 있어야 의미가 있다.
- 서명 키 관리 부담을 줄이려고, 장기 서명 키 대신 단기 인증서(Short-lived Certificate)와 공개 투명성(Transparency) 로그를 쓰는 방식(Keyless Signing)도 널리 쓰인다. Sigstore가 대표적이다. 서명자는 OIDC(OpenID Connect) 신원 토큰으로 Fulcio에서 단기 코드 서명 인증서를 받고(발급 기록은 인증서 투명성 로그(Certificate Transparency Log)에 남는다), Cosign 같은 도구로 서명한 뒤 서명·증명 기록을 Rekor 투명성 로그에 남긴다. Sigstore 자체의 신뢰 루트(Root of Trust)는 TUF(The Update Framework)로 배포한다 → [Workload Identity](../pki-identity/workload-identity.md), [Digital Signature](../cryptography/digital-signature.md).
- 같은 소스에서 누가 빌드해도 비트 단위로 같은 결과가 나오게 하는 재현 가능한 빌드(Reproducible Build)는, 독립된 빌드로 산출물을 교차 확인할 수 있게 한다.

### 3.5 SLSA

SLSA(Supply-chain Levels for Software Artifacts)는 **산출물이 변조되지 않았고 기대한 소스·빌드 과정에서 나왔다는 것을 단계적으로 보장하는** 프레임워크다. OpenSSF 프로젝트다. 이 문서는 SLSA v1.2를 기준으로 한다. v1.2에는 빌드 트랙(Build Track)과 소스 트랙(Source Track)이 정식 트랙으로 있으며, 아래는 빌드 트랙이다.

| 수준 | 요구 | 막는 위협 |
|------|------|----------|
| Build L0 (No guarantees) | 보장 없음 | — |
| Build L1 (Provenance exists) | 출처 증명이 존재한다 | 실수, 빌드 과정의 불투명함 |
| Build L2 (Hosted build platform) | 호스팅된 빌드 플랫폼이 출처 증명을 만들고 서명한다 | 빌드 후 산출물 변조 |
| Build L3 (Hardened builds) | 빌드 플랫폼이 강화되어, 빌드마다 독립된 임시 환경과 빌드 간 격리(캐시 오염(Cache Poisoning) 같은 간섭 방지)를 제공하고, 사용자 빌드 단계가 출처 증명 서명용 비밀에 접근하지 못한다 | 빌드 중 변조, 다른 빌드의 간섭 |

- SLSA는 SSDF와 경쟁하지 않는다. SSDF가 개발 보안 전체의 실천 목록이라면, SLSA는 빌드·공급망 무결성에 특화된 프레임워크다 → [SSDF & Maturity Models](ssdf-maturity-models.md).
- SLSA 빌드 트랙 수준은 빌드 출처 증명과 빌드 과정의 무결성·신뢰성에 대한 보장이다. L3라도 소스 코드에 취약점이나 악성 코드가 없다는 보장은 아니다.

### 3.6 어디에 쓰이는가

| 영역 | 공급망 보안 적용 |
|------|-----------------|
| Web·SaaS(Software as a Service) | 패키지 저장소 의존성 관리, 사내 프록시 저장소, SBOM 제공 요청 대응 |
| Cloud | 컨테이너 기본 이미지의 출처·서명 확인, 배포 시 서명 검증 정책 → [Cloud Security](../../cloud-security/README.md) |
| 5G | 네트워크 장비 소프트웨어의 공급망 관리, 장비 제조사의 개발·수명주기 절차 보증 → [5G Security](../../5g-security/README.md) |
| AI | 사전 학습 모델(Pre-trained Model)·데이터셋·모델 파일 형식(역직렬화(Deserialization) 위험)의 출처 확인, 모델·데이터셋에도 SBOM 개념을 넓힌 AI BOM(단일 표준이 아니라 CycloneDX ML-BOM, SPDX 3.0 AI 프로필 같은 형식별 확장) → [AI Infrastructure Security](../../ai-security/ai-infrastructure-security/README.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 버전 범위로 의존성 선언, 잠금 파일 없음 | 빌드마다 다른 버전, 악성 새 버전 자동 유입 | 잠금 파일과 해시 고정 |
| 사내 패키지 이름을 네임스페이스 없이 사용 | Dependency Confusion | 네임스페이스·범위, 저장소 우선순위 고정, 이름 선점 |
| 공개 저장소에서 직접 내려받음 | 악성 패키지 즉시 유입 | 사내 프록시 저장소, 허용 목록 |
| 간접 의존성을 보지 않음 | 깊은 곳의 취약 구성요소 방치 | 간접 의존성까지 SCA·SBOM |
| SBOM을 만들고 보관만 함 | 새 취약점 공개 시 영향 범위를 모름 | 검색 가능한 SBOM 저장소, 취약점 정보와 자동 대조 |
| 서명만 확인하고 출처를 보지 않음 | 침해된 빌드 환경의 산출물을 신뢰 | 출처 증명으로 빌드 플랫폼·소스 확인 |
| 서명을 만들기만 하고 검증하지 않음 | 바꿔치기된 산출물 배포 | 배포·실행 전 서명 검증 정책 |
| 개발자 PC에서 출시본 빌드 | 빌드 환경 통제 불가 | 호스팅된 빌드 플랫폼, 빌드 격리 |
| 설치 스크립트를 무조건 실행 | 설치 시점의 코드 실행 | 설치 스크립트 비활성화, 격리 환경 |
| 유지보수 중단 구성요소 방치 | 취약점이 나와도 수정 불가 | 관리 상태 점검, 대체 계획 |

점검 시 확인할 것: 의존성 도입 기준과 허용 목록, 잠금 파일과 해시 고정, 사내 프록시 저장소와 저장소 우선순위, 사내 패키지의 네임스페이스, 간접 의존성 포함 SCA 범위, SBOM 생성 시점·형식·최소 요소·보관·검색 방법, 산출물 서명과 검증 정책, 출처 증명과 SLSA 수준, 빌드 환경의 격리, 오픈소스 관리 상태 점검 방법.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 관련 표준과 지침

| 자료 | 내용 |
|------|------|
| *NIST SP 800-161 Rev. 1* | 조직 차원의 사이버보안 공급망 위험 관리(C-SCRM:Cybersecurity Supply Chain Risk Management). 소프트웨어만이 아니라 하드웨어·서비스 공급자까지 다룬다 |
| *NIST SP 800-218* | SSDF의 코드·산출물 보호(PS)와 포함된 구성요소 관련 실천 |
| *NIST SP 800-204D* | 클라우드 네이티브 CI/CD(Continuous Integration/Continuous Delivery) 파이프라인에 공급망 보안을 통합하는 전략 → [CI/CD Pipeline Security](cicd-pipeline-security.md) |
| NTIA SBOM 최소 요소 | SBOM의 데이터 필드·자동화 지원·실천과 절차 |
| CISA SBOM 자료 | SBOM 종류, 공유 방법, 최소 요소 갱신 작업 |
| SLSA | 빌드 출처 증명과 빌드 플랫폼 강화 수준 |
| in-toto | 공급망 각 단계가 남기는 증명(Attestation)의 형식과 검증 틀. SLSA 출처 증명은 in-toto Attestation Framework의 Statement 구조(대상 산출물(Subject)·증명 유형(Predicate Type)·증명 내용) 위에 SLSA 전용 증명 유형으로 정의된다 |
| OpenSSF Scorecard, S2C2F | 오픈소스 프로젝트 보안 관행 점검, 오픈소스 사용 측 실천 |

### 5.2 출처 증명에서 확인할 항목

| 항목 | 확인 |
|------|------|
| 빌드 플랫폼 | 신뢰하는 빌드 플랫폼(조직이 허용한 것)이 만들었는가 |
| 소스 | 기대한 저장소·브랜치·태그·커밋인가 |
| 빌드 정의(Build Definition) | 기대한 빌드 설정 파일·진입점인가 |
| 외부 매개변수(External Parameters) | 빌드 시 주입된 매개변수가 예상 범위인가 |
| 산출물 해시 | 배포하려는 산출물의 해시와 일치하는가 |
| 서명 | 서명이 유효하고 서명자가 빌드 플랫폼의 신원인가 |

- 이 확인을 사람이 아니라 배포 단계의 정책 엔진이 자동으로 하게 만들어야 꾸준히 지켜진다. 정책 엔진의 개념은 [Policy Engines](../access-control/policy-engines.md)에 있다.

### 5.3 SBOM 운영 점검

| 질문 | 확인 |
|------|------|
| 언제 만드는가 | 출시 버전마다 빌드 과정에서 생성되는가 |
| 무엇을 담는가 | 간접 의존성, 컨테이너 기본 이미지 구성요소까지 포함하는가 |
| 정확한가 | 고유 식별자(PURL 등)가 있어 취약점 정보와 대조되는가 |
| 어디에 두는가 | 제품·버전별로 검색할 수 있는 곳에 보관하는가 |
| 어떻게 쓰는가 | 새 취약점 공개 시 영향 제품을 찾는 절차가 있는가 |
| 누구에게 주는가 | 고객 제공 시 접근 통제(Access Control)와 갱신 방법이 있는가 |

## 관련 문서

- 이전: [Security Testing](security-testing.md)
- 다음: [CI/CD Pipeline Security](cicd-pipeline-security.md)
- 구성요소 검사 도구: [Security Testing 3.4 SCA](security-testing.md#34-sca)
- 서명의 원리: [Digital Signature](../cryptography/digital-signature.md)
- 빌드 신원: [Workload Identity](../pki-identity/workload-identity.md)
- 제조사 투명성과 SBOM: [Secure by Design 3.4 제조사 책임과 투명성](../security-architecture/secure-by-design.md#34-제조사-책임과-투명성)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| NTIA, *The Minimum Elements For a Software Bill of Materials (SBOM)* | SBOM 최소 요소 |
| CISA, *Types of Software Bill of Material (SBOM) Documents* | SBOM 종류 |
| SPDX, *ISO/IEC 5962*, CycloneDX, *ECMA-424* | SBOM 형식 |
| SLSA v1.2 공식 명세 | 빌드 트랙 수준, 출처 증명 형식 |
| in-toto Attestation Framework, Sigstore 공식 자료 | 증명 형식과 서명 방식 |
| CISA, *2025 Minimum Elements for a Software Bill of Materials (SBOM)* (공개 의견수렴 초안) | SBOM 최소 요소 갱신 방향 |
| ENISA 패키지 관리자 보안 사용 권고 | Dependency Confusion 설명 |
| *NIST SP 800-161 Rev. 1*, *NIST SP 800-204D*, *NIST SP 800-218* | 공급망 위험 관리와 개발 실천 |
| OpenSSF Scorecard, S2C2F | 오픈소스 평가와 사용 측 실천 |
