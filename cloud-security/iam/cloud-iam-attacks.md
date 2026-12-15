# Cloud IAM Attacks

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, CSA=Cloud Security Alliance, MITRE=미국 비영리 연구기관

클라우드 신원(Identity)과 권한을 노리는 공격이 **어디서 자격 증명(Credential)을 얻고, 어떤 경로로 권한을 넓히며, 어떻게 접근을 유지하는지**를 다루는 문서다.
클라우드 환경에서는 공격자가 취약점(Vulnerability)을 악용하지 않고도, 이미 확보한 권한으로 정상적인 IAM(Identity and Access Management) 관리 API를 호출해 정책·역할·자격 증명·신뢰 관계(Trust Relationship)를 바꿀 수 있다. 이런 호출은 관리자의 일상 업무와 같은 API 경로를 쓰므로, 호출이 성공했다는 사실만으로 악의성을 판별하기 어렵다. 그래서 공격 경로를 미리 알고 그 작업을 좁히고 감시하는 것이 대응의 중심이 된다.

## 1. 개요 (What)

클라우드 IAM 공격은 **신원과 권한 구성을 이용해 의도하지 않은 접근을 얻거나 넓히거나 유지하는 공격**이다. 이 문서는 설명을 위해 흐름을 세 단계로 나눈다. 이 지식베이스의 분석 모델이며 ATT&CK의 분류가 아니다. 실제 공격은 단계를 건너뛰거나 반복하고, 확대와 유지가 동시에 일어나기도 한다.

- **획득**: 장기 키(Long-lived Key) 유출, 피싱·세션 탈취(Session Hijacking), 메타데이터 서비스(Metadata Service) 악용, 서드파티 연동 침해로 첫 자격 증명(Credential)을 얻는다.
- **확대**: 얻은 권한의 조합으로 정책을 고치거나, 더 강한 역할을 맡거나, 강한 신원을 붙인 자원을 만들어 권한을 넓힌다(권한 상승(Privilege Escalation)). 교차 계정(Cross-account) 신뢰와 연합 신뢰를 따라 다른 계정으로 옮긴다.
- **유지**: 새 키·새 사용자·새 신뢰 관계·외부 IdP(Identity Provider)·앱 연동 같은 백도어(Backdoor) 신원을 남겨, 원래 자격 증명을 회수해도 접근이 남게 한다.

| 질문 | 절 |
|------|:---:|
| 공격은 무엇을 노리고, 왜 가능한가? | [2](#2-공격-대상과-원리-target--why-possible) |
| 첫 자격 증명은 어디서 얻는가? | [3.1](#31-자격-증명-획득) |
| 권한은 어떻게 넓어지는가? | [3.2](#32-권한-상승-경로) |
| 다른 계정으로는 어떻게 옮기는가? | [3.3](#33-교차-계정-신뢰-오용) |
| 연합 신뢰는 어떻게 악용되는가? | [3.4](#34-연합-신뢰-변조) |
| 접근은 어떻게 유지되는가? | [3.5](#35-백도어-신원과-지속성) |
| 어떻게 막고, 찾고, 시험하는가? | [5](#5-대응-방안-countermeasure) |

- 클라우드 위협 전체의 지도와 설정 오류·자원 남용·공급망(Supply Chain) 경로는 [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md)에, 피싱·MFA(Multi-Factor Authentication) 우회·세션 탈취 같은 신원 공격 일반은 [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md)에, 인가 공격 일반은 [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md)에 있다. 이 문서는 클라우드 IAM 구성에서 생기는 경로를 다룬다.

## 2. 공격 대상과 원리 (Target & Why possible)

### 2.1 공격 대상

| 대상 | 공격자가 얻으려는 것 | 관련 문서 |
|------|-------------------|----------|
| 장기 자격 증명(Long-lived Credentials) | 지울 때까지 유효한 접근 키, 서비스 키 | [Cloud IAM Fundamentals 3.2 자격 증명: 장기와 임시](cloud-iam-fundamentals.md#32-자격-증명-장기와-임시) |
| 임시 자격 증명(Temporary Credentials)·세션 | 유효 시간 안의 역할 세션, 콘솔 세션, 실행 환경 자격 증명 | [Cloud Federation & Workload Identity 3.6 실행 환경의 서비스 신원](cloud-federation-workload-identity.md#36-실행-환경의-서비스-신원) |
| 정책과 할당 | 자기에게 권한을 주는 능력 | [Cloud IAM Fundamentals 3.4 정책 유형](cloud-iam-fundamentals.md#34-정책-유형) |
| 신뢰 관계 | 다른 계정·역할로 옮겨 가는 통로 | [Cloud Federation & Workload Identity 3.5 교차 계정 위임](cloud-federation-workload-identity.md#35-교차-계정-위임) |
| 연합 설정·IdP | 조직 전체 사용자로 위장하는 능력 | [Cloud Federation & Workload Identity 3.1 인력 연합(Workforce Identity Federation)](cloud-federation-workload-identity.md#31-인력-연합) |
| 최고 권한 계정·비상 계정(Break-glass) | 정책 제한 밖의 권한 | [Cloud Privileged Access 3.1 최고 권한 계정](cloud-privileged-access.md#31-최고-권한-계정) |

### 2.2 왜 가능한가

- **권한은 조합으로 생긴다.** 정책 수정, 역할 수임(Role Assumption), 신원 연결, 자원 생성, 코드 실행 같은 작업은 하나씩은 평범해 보여도 모이면 더 강한 권한에 닿는다. 역할 이름만 보고 권한을 판단하면 이 조합을 놓친다.
- **실제 권한이 잘 보이지 않는다.** 유효 권한(Effective Permission)은 신원 정책·그룹·상속된 할당·자원 정책·신뢰 관계·세션 조건의 조합으로 결정된다. 그래서 역할 이름이나 정책 하나, 단일 화면만으로는 "결국 무엇을 할 수 있는가"를 알기 어렵다.
- **장기 자격 증명이 남아 있다.** 코드·설정 파일·파이프라인 변수·단말에 남은 장기 키는 유출되어도 알아채기 어렵고 지울 때까지 유효하다.
- **신뢰가 넓게 열려 있다.** 다른 계정 전체, 발급자(Issuer) 전체, 사업자 서비스 전체를 믿는 신뢰 관계는 의도하지 않은 주체에게 통로가 된다.
- **공격 행위가 정상 작업과 같다.** 정책 변경과 키 생성은 관리자도 매일 하는 작업이라, 기록이 있어도 맥락 없이 보면 정상으로 보인다.

## 3. 공격 유형과 시나리오 (Attack Scenario)

### 3.1 자격 증명 획득

| 출처 | 흐름 | 주된 대응 |
|------|------|----------|
| 코드 저장소·설정 파일 | 공개·내부 저장소, 컨테이너 이미지, 인프라 코드(IaC:Infrastructure as Code) 상태 파일(State File)에 남은 장기 키를 자동 검색으로 찾음 | 장기 키 제거, 비밀 검사(Secret Scanning), 유출 키 즉시 폐기 |
| 파이프라인 | 빌드 로그·환경 변수·러너에 남은 자격 증명, 파이프라인 설정 변경으로 배포 신원 탈취 | 워크로드 연합, 파이프라인 신원 분리, 저장소 보호 규칙 → [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| 관리 단말 | 명령줄 도구의 자격 증명 파일·캐시, 브라우저 세션 | 연합 로그인과 짧은 세션, 관리 단말 분리 |
| 피싱·세션 탈취 | 실시간 중계 피싱(AiTM (Adversary-in-the-Middle) Phishing)으로 콘솔 세션 쿠키 탈취, 연합 인증 토큰·세션 탈취 | 피싱 저항 인증(Phishing-resistant Authentication), 세션 수명 제한 → [Identity Attacks 3.2 피싱과 AiTM 피싱](../../security-fundamentals/pki-identity/identity-attacks.md#32-피싱과-aitm-피싱) |
| 동의 피싱 | 자격 증명을 훔치는 대신, 사용자가 공격자 앱에 권한을 주도록 유도(동의 피싱(Consent Phishing))해 앱 토큰으로 접근 | 앱 동의 통제, 관리자 승인 |
| 메타데이터 서비스 | SSRF(Server-Side Request Forgery)로, 또는 이미 침해한 실행 자원 안에서 직접 메타데이터 서비스를 호출해 서비스 신원(Service Identity) 자격 증명 획득 | 메타데이터 접근 강화, SSRF 방어, 서비스 신원 최소 권한(Least Privilege) → [Cloud Threats & Risks 3.3 메타데이터 서비스 악용](../fundamentals/cloud-threats-risks.md#33-메타데이터-서비스-악용) |
| 실행 자원 침해 | 침해한 가상 머신(VM:Virtual Machine)·컨테이너·함수에서 붙어 있는 서비스 신원의 자격 증명 사용 | 신원 분리, 자격 증명 사용 감시 |
| 서드파티 연동 | 관리 권한을 위임받은 외부 서비스나 연동 토큰의 침해 | 위임 범위 최소화, 연동 목록 검토, 고객별 식별 조건 |

- 출처는 성격에 따라 네 가지로 묶인다. **저장된 비밀 탈취**(저장소·이미지·상태 파일·파이프라인·단말), **인증·인가 흐름 악용**(중계 피싱·동의 피싱·토큰·세션 탈취), **실행 환경의 신원 확보**(메타데이터 서비스·침해된 실행 자원), **외부 신뢰 경로 악용**(서드파티·위탁 관리·SaaS 연동).

### 3.2 권한 상승 경로

권한 상승은 대개 **얻은 신원이 가진 작업의 조합**으로 일어난다. 아래 경로는 여러 사업자에 공통으로 나타나는 형태를 일반화한 것이다. 작업 이름과 필요한 권한의 조합은 사업자와 서비스마다 다르다. 각 경로는 해당 서비스가 그 기능(정책 판 관리, 태그 기반 정책, 자원 정책 등)을 지원하고, 공격자에게 그 작업 권한과 보호 설정을 넘을 조건이 있을 때만 성립한다.

| 경로 | 필요한 권한 (일반화) | 결과 |
|------|-------------------|------|
| 자기 정책 수정 | 자신이나 자기 그룹·역할의 정책을 만들거나 바꾸거나 붙이는 권한, 정책 판 관리를 지원하는 서비스라면 이전 판을 기본 판으로 지정하는 권한 | 원하는 권한을 스스로 부여 |
| 그룹·할당 변경 | 그룹에 자신을 넣거나, 자신에게 역할을 할당하는 권한 | 강한 그룹·역할의 권한 획득 |
| 다른 신원의 자격 증명 생성 | 다른 사용자·서비스 신원의 접근 키·로그인 비밀번호·인증 수단을 만들거나 바꾸는 권한. 가능한 작업은 신원 유형(클라우드 사용자·서비스 신원·SaaS 사용자·IdP 계정)과 관리자 권한에 따라 다름 | 더 강한 신원으로 위장 |
| 신뢰 관계 변경 | 강한 역할의 신뢰 관계에 자신을 추가하는 권한 | 그 역할을 맡음 |
| 강한 역할 수임 | 신뢰 관계가 의도보다 넓은 주체를 허용하고 조건이 허술한 역할을 맡는 권한 | 단계적으로 더 강한 역할로 이동 |
| 서비스 신원 가장(Service Identity Impersonation) | 다른 서비스 신원으로 토큰을 발급받거나 대신 행동하는 권한 | 그 서비스 신원의 권한 사용 |
| 신원을 붙인 자원 생성 | 실행 자원(가상 머신·함수·컨테이너 작업)을 만들고 강한 신원을 연결하고 그 안에서 코드를 실행하는 권한의 조합 | 실행 자원을 통해 연결한 신원의 권한 사용 |
| 기존 실행 자원 변경 | 이미 강한 신원이 붙은 함수 코드·시작 스크립트(Startup Script)·작업 정의를 바꾸는 권한, 원격 명령 실행(Remote Command Execution) 권한 | 그 자원의 신원으로 코드 실행 |
| 태그·속성 변경 | 태그 기반 정책을 쓰는 환경에서 자원이나 자신의 태그를 바꾸는 권한 | 조건을 만족시켜 권한 획득 → [ABAC & PBAC 5.4 클라우드 ABAC 예시](../../security-fundamentals/access-control/abac-pbac.md#54-클라우드-abac-예시) |
| 자원 정책 변경 | 자원 정책을 지원하는 서비스(저장소·키·대기열 등)에서 그 정책을 바꾸는 권한 | 자신이나 외부 계정에 직접 접근 허용 |
| 파이프라인·자동화 변경 | 배포 파이프라인 정의·인프라 코드·런북을 바꾸는 권한 | 강한 배포 신원으로 원하는 변경을 실행 |

- 경로는 결과의 성격으로도 나뉜다. 정책·할당을 바꿔 **신원에 권한을 계속 더하는 경로**와, 역할 수임·가장·실행 자원에 신원 연결로 **다른 신원의 권한을 일시적으로 쓰는 경로**는 흔적과 회수 방법이 다르다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
sequenceDiagram
    participant A as 공격자
    participant API as 관리 API
    participant F as 함수
    participant H as 강한 서비스 신원
    A->>API: 유출 키로 권한 확인
    API-->>A: 함수 생성·코드 배포·신원 연결 권한
    A->>API: 함수 생성, 강한 신원 연결
    API->>F: 함수 배포
    A->>F: 함수 호출
    F->>H: 신원의 임시 자격 증명 사용
    H->>API: 공격자에게 관리 권한 부여
```

텍스트 설명: "신원을 붙인 자원 생성" 경로의 예다.
1. 공격자가 유출된 개발자 키로 자기 권한을 확인한다. 관리 권한은 없지만 함수를 만들고 코드를 배포하는 권한과, 기존 서비스 신원을 함수에 연결하는 권한이 함께 있다.
2. 공격자는 함수를 만들면서 관리 권한이 있는 서비스 신원을 연결한다.
3. 함수를 호출하면 함수 코드가 그 신원의 임시 자격 증명으로 실행된다.
4. 함수 코드는 그 권한으로 공격자의 신원에 관리 권한을 주거나 새 접근 키를 만든다.

- 이 경로가 성립하려면 조건이 함께 맞아야 한다. 함수 생성·코드 배포 권한, 강한 서비스 신원을 연결할 권한, 사업자 서비스가 그 신원을 쓰도록 허용한 신뢰·실행 설정, 그리고 그 신원의 과도한 권한이다. 함수 생성 권한만으로는 부족하다. 또 함수가 실행된다고 자격 증명이 공격자에게 자동으로 넘어가는 것은 아니다. 공격자가 코드·입력·출력을 통제해 그 권한을 쓰게 하는 것이다.
- 이 경로는 개발자가 정상적으로 쓰는 작업만으로 이루어진다. 끊는 지점은 **신원을 연결하는 권한을 승인된 신원으로 제한**(2), **강한 서비스 신원 자체의 최소화**(3), **권한 부여·키 생성 경보**(4)다 → [Cloud Federation & Workload Identity 3.6 실행 환경의 서비스 신원](cloud-federation-workload-identity.md#36-실행-환경의-서비스-신원)
- 모든 권한 상승이 이 순서를 따르지는 않는다. 정책 하나를 고치는 것으로 끝나기도 하고, 여러 계정을 거치기도 한다.

### 3.3 교차 계정 신뢰 오용

| 방식 | 흐름 | 대응 |
|------|------|------|
| 넓은 신뢰 관계 | 다른 계정 전체를 믿고 주체·고객별 식별 조건 같은 추가 조건이 없는 역할을, 그 계정에서 권한을 얻은 공격자가 맡음 | 신뢰 대상을 특정 역할·신원으로, 조직 조건 |
| 위임 체인 | 개발 계정 → 공유 서비스 계정(Service Account) → 운영 계정처럼 단계마다 신뢰·위임이 이어진 경우, 그 신뢰를 따라 이동 | 다단계 신원 전환 경로 목록화, 운영 계정으로 들어오는 신뢰 최소화 |
| 제3자 서비스 대리 악용 (Confused Deputy) | 여러 고객을 대신하는 서비스가 호출 주체나 대상 자원을 충분히 검증하지 않을 때, 다른 고객이 피해 고객의 역할을 지정해 대리 접근 | 고객별 식별 조건, 서비스 쪽 요청 주체 검증 → [Authorization Attacks 6.4 교차 계정 위임의 Confused Deputy 방지](../../security-fundamentals/access-control/authorization-attacks.md#64-교차-계정-위임의-confused-deputy-방지) |
| 자원 정책의 외부 허용 | 외부 계정이나 공개 주체를 허용한 자원 정책으로 직접 접근. 공개 읽기 허용과 관리 작업 허용은 위험 수준(Risk Level)이 크게 다름 | 외부 접근 분석, 조직 밖 공유 차단 정책 |
| 공유 자원 경유 | 여러 계정이 함께 쓰는 로그·이미지·파이프라인 계정을 침해하고, 그 계정의 자격 증명·쓰기 권한·빌드 산출물(Build Artifacts)·배포 권한을 통해 각 계정으로 확산. 로그를 읽을 수 있는 것만으로 다른 계정의 권한을 얻지는 않음 | 공유 계정의 권한 분리와 강한 보호 |

- 다섯 방식은 서로 다른 유형이며, 각각 신뢰 정책(Trust Policy)·자원 정책·공유 설정·실행 권한 중 해당 조건이 성립해야 한다. 계정이 여럿이라는 이유만으로 경로가 생기지는 않는다.
- 교차 계정 이동(Cross-account Lateral Movement)은 계정을 나눈 효과를 무력화한다. 계정 분리 설계는 **어느 계정이 어느 계정을 믿는가**의 목록과 함께 있어야 한다 → [Cloud IAM Fundamentals 3.3 계정·조직 구조](cloud-iam-fundamentals.md#33-계정조직-구조)

### 3.4 연합 신뢰 변조

연합 신뢰 변조(Federation Trust Tampering)는 하나의 기법이 아니라 **클라우드가 믿는 외부 인증의 출처나 내용을 공격자가 통제하게 되는** 여러 시나리오를 묶은 이름이다. 크게 클라우드 쪽 **신뢰 구성 변경(Trust Modification)**(IdP 추가, 발급자·메타데이터·인증서·속성 매핑(Attribute Mapping) 변경)과 **IdP 자체 침해(IdP Compromise)**(서명 키 탈취, IdP 관리자 침해)로 나뉜다.

| 시나리오 | 유형 | 흐름 | 결과 |
|----------|------|------|------|
| 새 IdP 추가 | 신뢰 구성 변경 | 관리 권한을 얻은 공격자가 자기 IdP를 신뢰 목록에 추가 | 공격자가 원하는 사용자로 로그인 |
| 신뢰 설정 변경 | 신뢰 구성 변경 | 기존 연합 설정의 서명 인증서(Signing Certificate)·메타데이터·발급자·속성 매핑을 바꿈 | 공격자 키로 서명한 인증 결과가 통과 |
| 서명 키 탈취 | IdP 자체 침해 | 조직 IdP의 토큰 서명 키를 훔쳐 인증 결과(SAML Assertion 등)를 새로 위조 | 어떤 사용자로든 위장. IdP가 서명하는 인증 문맥(MFA 수행 여부 등)도 위조 결과에 넣을 수 있음 |
| IdP 관리자 침해 | IdP 자체 침해 | IdP 관리 계정을 침해해 그룹 구성원·속성을 바꿈 | 클라우드 쪽 역할 매핑(Role Mapping)으로 권한 획득 |
| 외부 워크로드 연합(External Workload Identity Federation) 조건 악용 | 신뢰 구성 약점 | 발급자는 확인하지만 대상·주체 조건(Subject Condition)이 충분히 제한되지 않은 워크로드 연합에 같은 발급자를 쓰는 다른 조직의 토큰을 제시 | 장기 키 없이 클라우드 자격 증명 획득 |

- IdP가 발급한 인증 결과를 신뢰하는 구조에서는 클라우드 쪽 MFA가 다시 수행되지 않을 수 있으므로, IdP 서명 키 침해는 MFA의 신뢰 경계(Trust Boundary)를 무너뜨릴 수 있다. 클라우드 쪽이 피싱 저항 MFA·인증 강도(Authentication Strength) 정책·세션 위험 평가(Risk Assessment)를 독립적으로 강제하는 환경이면 공격이 제한될 수 있다.
- 발급자 확인만으로 늘 취약한 것은 아니다. 대상·주체·서명 검증·속성 매핑·신뢰 조건이 함께 좁혀져 있지 않을 때 위험이 커진다.
- IdP의 서명 키를 최상위 자산으로 보호하고, 연합 신뢰 변경과 평소와 다른 연합 로그인(새로운 발급자, 평소 없던 속성 조합)을 감시한다 → [Federation & SSO](../../security-fundamentals/pki-identity/federation-sso.md), [Enterprise Identity](../../security-fundamentals/pki-identity/enterprise-identity.md)

### 3.5 백도어 신원과 지속성

아래 여덟 가지는 이 지식베이스가 회수 점검을 위해 나눈 분류다(ATT&CK의 분류가 아님). IAM 신원 자체가 아니라 토큰·앱 연동·자동화 실행 경로인 것도 있다.

| 백도어 | 예 | 회수할 때 놓치기 쉬운 점 |
|--------|----|------------------------|
| 새 자격 증명 | 기존 사용자·서비스 신원에 새 접근 키, 새 인증 수단 추가 | 원래 키만 폐기하고 추가된 키를 놓침 |
| 새 신원 | 관리 사용자·서비스 신원 생성, 정상처럼 보이는 이름 | 사용하지 않는 것처럼 보이는 신원 |
| 신뢰 관계 | 역할의 신뢰 관계에 외부 계정 추가 | 신뢰 관계는 신원 목록에 보이지 않음 |
| 연합 | 새 IdP·워크로드 연합 추가 | 연합 설정 목록을 확인하지 않음 |
| 앱 연동 | SaaS 테넌트에 넓은 권한의 앱 등록·동의 | 사용자 비밀번호 재설정으로 끊기지 않음 |
| 자원 정책 | 저장소·키에 외부 계정 접근 허용 | 신원이 아니라 자원 쪽에 있음 |
| 실행 자원 | 강한 신원이 붙은 가상 머신·함수·워크플로·예약 작업(Scheduled Task)·이벤트 트리거(Event Trigger) | 자원 목록이 아니라 신원 권한만 봄. 자원 생성 권한과 신원 연결 권한을 따로 봐야 함 |
| 공유 링크·토큰 | 장기 유효한 서명 링크(Signed URL), 개인 접근 토큰(Personal Access Token) | IAM 정책 밖에 있음. 둘은 권한 범위·만료·폐기 방식이 서로 다르고, 유효 기간이 길수록 위험이 커짐 |

- 회수는 **침해된 자격 증명 하나를 바꾸는 것으로 끝나지 않는다.** 침해 기간에 만들어지거나 바뀐 신원·자격 증명·신뢰·연합·앱·자원 정책·실행 자원을 감사 로그로 모두 찾아 되돌린다. 원래 자격 증명을 무효화해도 이미 발급된 토큰·세션이나 외부 앱의 위임 권한은 따로 남을 수 있으므로, 철회 기능을 쓰거나 재발급·폐기한다 → [Cloud Federation & Workload Identity 3.3 프로비저닝과 회수](cloud-federation-workload-identity.md#33-프로비저닝과-회수)
- 공격자는 흔적을 줄이려 감사 로그를 끄거나 보존 기간(Retention Period)을 줄이기도 한다. 로그가 공격자 권한 밖에 있어야 회수 범위를 확인할 수 있다 → [Management Plane Security 3.5 보호 원칙](../fundamentals/management-plane-security.md#35-보호-원칙)

## 4. 영향 (Impact)

| 관점 | 피해 |
|------|------|
| 기밀성(Confidentiality) | 넓어진 권한으로 저장소·데이터베이스·비밀 값 대량 접근, 외부 계정으로 복사 |
| 무결성(Integrity) | 정책·신뢰·연합·네트워크 규칙 변조, 파이프라인을 통한 악성 배포, 로그 변조 |
| 가용성(Availability) | 자원·백업·키 삭제, 정상 관리자의 권한 회수(잠금) |
| 비용 | 탈취한 권한으로 대량 자원 생성 |
| 범위 | 교차 계정·연합 신뢰를 따라 여러 계정과 SaaS 테넌트로 확산 |
| 대응 비용 | 백도어 신원 탐색과 회수, 침해 기간의 모든 변경 검토 |

## 5. 대응 방안 (Countermeasure)

### 5.1 예방

| 대상 | 예방 통제 |
|------|----------|
| 장기 자격 증명 | 사람은 연합 로그인과 임시 자격 증명, 워크로드는 실행 환경 자격 증명·외부 연합. 남은 장기 키는 목록화·교체·사용 감시 |
| 권한 변경 작업 | 정책·할당·신뢰·자격 증명 생성 같은 권한 변경 작업을 소수의 관리 신원으로 제한하고, 상위 정책으로 그 밖의 신원에서 막음 |
| 신원 연결 | 실행 자원에 연결할 수 있는 신원을 승인된 목록으로 제한, 강한 서비스 신원의 수 최소화 |
| 신뢰 관계 | 신뢰 대상을 특정 신원·조직으로, 고객별 식별 조건, 외부 계정 전체 신뢰 금지 |
| 연합 | 연합 설정 변경을 고위험 변경으로 승인, IdP 서명 키를 최상위 자산으로 보호, 워크로드 연합의 주체·대상 조건(Audience Condition) |
| 실제 권한 관리 | 권한 상승 경로 분석, 미사용 권한(Unused Permissions) 제거, 상위 정책으로 위험 작업 상한 |
| 특권 | 필요 시점 권한, 최고 권한 계정 보호 → [Cloud Privileged Access](cloud-privileged-access.md) |
| SaaS | 앱 동의 관리자 승인, 외부 공유 제한 |

### 5.2 탐지

| 신호 | 의미 | 함께 볼 후속 행위 | 어디서 보는가 |
|------|------|------------------|--------------|
| 정책 생성·변경·연결, 자기 권한 확대 | 권한 상승 시도 | 직후 새 역할 수임, 비밀 값·저장소 접근, 로그 설정 변경 | 관리 이벤트 감사 로그 |
| 다른 신원의 접근 키·인증 수단 생성, 로그인 비밀번호 변경 | 위장·지속성(Persistence) | 생성된 자격 증명의 첫 사용 위치·클라이언트·API 범위 | 관리 이벤트 감사 로그 |
| 신뢰 관계 변경, 새 IdP·워크로드 연합 추가, 연합 인증서 변경 | 연합·교차 계정 백도어 | 새 발급자·주체·속성의 로그인, 평소와 다른 테넌트 접근 | 관리 이벤트 감사 로그 |
| 강한 신원을 연결한 실행 자원 생성, 강한 신원이 붙은 자원의 코드 변경 | 신원 연결 경로 | 코드·이미지·시작 스크립트 변경, 실행 직후 평소 없던 API 호출 | 관리 이벤트 감사 로그 |
| 평소 없던 역할 수임 경로, 처음 보는 외부 계정의 역할 수임 | 교차 계정 이동 | 수임 주체·대상 계정·세션 이름·세션 속성 | 감사 로그의 역할 수임 기록 |
| 자격 증명이 평소와 다른 네트워크·지역·환경에서 사용 | 탈취된 자격 증명 사용 | 기존 사용 위치와의 시간·네트워크·장치·워크로드 차이 | 감사 로그의 출발지 정보, 사업자 위협 탐지(Threat Detection) 기능 |
| 권한 확인·목록 조회의 급증(신원·정책·역할 목록) | 탐색 단계(관리 도구·자산 목록(Asset Inventory)·정기 감사도 대량 조회를 일으킴) | 이후 권한 변경, 자원 탐색, 데이터 반출(Data Exfiltration) 시도 | 감사 로그 |
| 처음 보는 발급자·속성 조합의 연합 로그인 | 연합 신뢰 변조 | 그 세션의 권한 사용과 접근 자원 | IdP 로그, 클라우드 로그인 기록 |
| SaaS의 넓은 권한 앱 동의 | 동의 피싱·지속성 | 새 앱의 토큰 발급, 메일·파일·디렉터리 접근 | SaaS 감사 로그 |

- 각 신호는 단독으로 공격을 확정하지 않는다. 권한 변경은 관리자의 정상 작업이기도 하므로, **누가, 어떤 경로로(변경 관리(Change Management) 절차 밖인가), 어떤 신원에 대해** 했는지를 함께 보고, 평소 기준선(Baseline)과 비교한다.
- 감사 로그가 모든 자격 증명·세션·서비스 내부 동작을 같은 수준으로 기록하지는 않는다. 서비스별 로그 활성화 여부, 기록되는 이벤트 종류, 보존 기간, 세션 안의 실제 행위가 남는지도 점검 대상이다.
- 탐지 규칙(Detection Rule)의 설계와 대응 절차는 [Threat Detection](../../security-fundamentals/security-operations/threat-detection.md)과 [Cloud Security Operations](../cloud-security-operations/README.md)에서 다룬다.

### 5.3 시험

| 시험 | 내용 |
|------|------|
| 권한 상승 경로 분석 | 각 신원이 작업 조합으로 도달할 수 있는 최종 권한을 분석 도구와 수동 검토로 확인. 도구가 모든 서비스의 경로를 아는 것은 아니므로 핵심 서비스는 직접 확인 |
| 신뢰 관계 검토 | 교차 계정 신뢰·연합·워크로드 연합의 조건이 의도대로 좁은지 확인 |
| 탐지 시험 | 시험 계정에서 정책 변경, 다른 신원의 키 생성, 신뢰 추가, 강한 신원 연결을 재현해 경보 확인 |
| 회수 시험 | 침해를 가정하고 침해 기간의 변경을 찾아 되돌리는 절차를 연습 |
| 침투 시험(Penetration Testing) | 탈취 키를 가정한 권한 상승 시나리오. 대상 사업자의 현행 보안 시험 정책(Penetration Testing Policy)과 시험 규칙을 먼저 확인하고, 고객이 소유하거나 시험 권한을 명시적으로 위임받은 자원·신원·테넌트 범위에서 수행. 제3자가 수행하면 자원 소유자의 서면 승인(Written Authorization)이 필요할 수 있고, 사업자 관리 영역이나 다른 고객에게 영향을 줄 수 있는 시험은 별도 허가 여부를 확인. 허용 범위는 사업자마다 다름 |

## 6. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 6.1 공격 유형과 ATT&CK 연관 기법

아래는 이해를 돕는 예시다. 공격 유형과 기법은 일대일로 대응하지 않으며, 기법의 이름과 분류는 ATT&CK 판에 따라 바뀌므로 탐지 규칙을 만들 때는 현행판을 확인한다. Confused Deputy와 연합 신뢰 변조는 ATT&CK의 단일 기법명이 아니라 여러 기법·시나리오와 연관된 문제다. 하위 기법(Sub-technique)은 괄호에 상위 기법(Parent Technique)을 적었다. 기법은 하나 이상의 전술(Tactic)에 속하므로 단일 전술로 줄이지 않는다. ATT&CK 기법명은 공격 행위의 분류이며, 모든 사업자에서 같은 방식으로 구현된다는 뜻이 아니다.

| 공격 유형 | 연관 기법 (예) |
|----------|---------------|
| 자격 증명 획득 | Cloud Instance Metadata API (Unsecured Credentials), Steal Application Access Token, Steal Web Session Cookie, Cloud Accounts (Valid Accounts) |
| 탐색 | Cloud Account (Account Discovery), Cloud Groups (Permission Groups Discovery), Cloud Service Discovery |
| 권한 상승 | Additional Cloud Roles (Account Manipulation) — 신원에 권한 추가, Additional Cloud Credentials (Account Manipulation), Temporary Elevated Cloud Access (Abuse Elevation Control Mechanism) — 역할 수임·가장·자원에 신원 연결로 일시적 확대 |
| 교차 계정 이동 | Cloud Accounts (Valid Accounts), Temporary Elevated Cloud Access (Abuse Elevation Control Mechanism), Trusted Relationship — 제3자·위탁 관리 관계를 통한 진입 |
| 연합 신뢰 변조 | Trust Modification (Domain or Tenant Policy Modification) — 신뢰 구성 변경, SAML Tokens (Forge Web Credentials) — 서명 키로 새 토큰 위조 |
| 지속성 | Cloud Account (Create Account), Additional Cloud Credentials (Account Manipulation), Cloud Application Integration |
| 실행 자원 경유 | Cloud Administration Command, Serverless Execution |

- Trusted Relationship(제3자 관계를 통한 진입)과 Trust Modification(도메인·테넌트·연합 신뢰 구성 변경)은 관련은 있지만 다른 행위다. 토큰 탈취(Steal Application Access Token·Steal Web Session Cookie)와 SAML 토큰 위조(SAML Tokens)도 구분한다.

### 6.2 권한 상승 점검표

| 점검 | 확인할 증거 | 부족한 신호 |
|------|------------|------------|
| 권한 변경 작업을 가진 신원 | 정책·할당·신뢰·자격 증명 생성 권한 보유 신원 목록 | 개발자·자동화 신원 다수가 보유 |
| 신원 연결 권한 | 실행 자원에 신원을 연결할 수 있는 신원과 연결 가능한 신원 범위 | 모든 신원을 연결할 수 있음 |
| 강한 서비스 신원 | 관리 권한을 가진 서비스 신원과 연결된 자원 | 여러 자원이 관리 권한 신원을 공유 |
| 서비스 신원 가장 권한 | 다른 서비스 신원으로 토큰을 받을 수 있는 신원 | 넓게 부여됨 |
| 태그 변경 권한 | 태그 기반 정책을 쓰는 곳의 태그 변경 권한 | 태그 변경 미통제 |
| 신뢰 관계 | 교차 계정·연합·워크로드 연합 목록과 조건 | 외부 계정 전체 신뢰, 발급자만 확인 |
| 경보 | 6.1 유형별 탐지 규칙과 시험 기록 | 권한 변경 경보 없음 |
| 회수 절차 | 3.5의 백도어 목록을 포함한 회수 절차 | 키 교체(Key Rotation)만 있음 |

### 6.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| MITRE ATT&CK Enterprise | 클라우드 관련 플랫폼(Identity Provider·IaaS:Infrastructure as a Service·SaaS:Software as a Service)의 계정·자격 증명·권한 기법 분류. 사업자의 IAM 동작을 규정하는 표준은 아님 |
| *NIST SP 800-53 Rev. 5* | 계정 관리(Account Management), 접근 통제(Access Control), 최소 권한(Least Privilege), 식별·인증, 감사 기록(Audit Log), 구성 관리(Configuration Management), 사고 대응(Incident Response) 통제 |
| *NIST SP 800-210* | 클라우드 시스템의 접근 통제(Access Control) 지침, 서비스 모델(IaaS·PaaS:Platform as a Service·SaaS)별 차이 |
| CSA CCM 4.1 | 신원·접근 관리, 감사·로깅 영역의 통제와 책임 안내 |
| CSA Top Threats | 신원·자격 증명·접근 관리 약점을 클라우드 주요 위협으로 다루는 관점 (판을 고정하지 않음) |

## 관련 문서

- 이전: [Cloud Privileged Access](cloud-privileged-access.md)
- 클라우드 위협 지도: [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md)
- 신원 공격 일반: [Identity Attacks](../../security-fundamentals/pki-identity/identity-attacks.md)
- 인가 공격 일반: [Authorization Attacks](../../security-fundamentals/access-control/authorization-attacks.md)
- 로드맵: [Identity & Access Management](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| MITRE ATT&CK Enterprise (클라우드 관련 플랫폼) | 공격 기법 연관 |
| *NIST SP 800-53 Rev. 5*, *NIST SP 800-210* | 계정·권한·감사 통제, 클라우드 접근 통제 |
| CSA CCM 4.1, CSA Top Threats | 통제 영역, 위협 관점 |

- 공격 대상 표, 권한 상승 경로 표, 교차 계정·연합·백도어 표, 탐지 신호 표, 점검표는 위 자료와 여러 사업자에 공통으로 나타나는 IAM 구조를 바탕으로 이 지식베이스가 재구성한 해설이다. 작업 이름과 필요한 권한 조합은 사업자와 서비스마다 다르다.
