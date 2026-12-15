# Secure Development in Practice

> 약어: NIST=미국 국립표준기술연구소, SP=NIST 특별 간행물, OWASP=Open Worldwide Application Security Project, 3GPP=3세대 이동통신 표준화 기구, GSMA=세계이동통신사업자협회

## 1. 개요 (What)

이 문서는 앞의 여덟 문서에서 다룬 개발 보안 활동을 **Web·Cloud·5G·AI 개발에 실제로 적용하는 방법**과, 조직의 개발 보안 수준을 **점검하는 방법**을 정리한다.
새로운 개념을 더하기보다, 같은 활동이 영역마다 어디에 무게를 두는지 보여 주는 지도다.

| 활동 | 문서 |
|------|------|
| 개발 주기 전체와 게이트 | [Secure Development Fundamentals](secure-development-fundamentals.md) |
| 조직 기준과 성숙도 | [SSDF & Maturity Models](ssdf-maturity-models.md) |
| 무엇을 지킬지 | [Security Requirements](security-requirements.md) |
| 어떻게 만들지 | [Secure Coding](secure-coding.md) |
| 어떻게 확인할지 | [Security Testing](security-testing.md) |
| 가져다 쓴 것 | [Software Supply Chain Security](software-supply-chain.md) |
| 만드는 과정 | [CI/CD Pipeline Security](cicd-pipeline-security.md) |
| 출시 후 | [Vulnerability Response](vulnerability-response.md) |

## 2. 배경 / 원리 (Why & How)

### 2.1 공통 뼈대, 다른 무게

활동의 목록은 영역과 관계없이 같다. 달라지는 것은 **무엇을 신뢰 경계(Trust Boundary)로 보고, 무엇을 산출물로 관리하며, 어떻게 배포하는가**다.

| 구분 | Web·API | Cloud-native | 5G 네트워크 기능(Network Function) | AI 시스템 |
|------|---------|--------------|------------------|-----------|
| 주요 신뢰 경계 | 사용자 요청·API(Application Programming Interface) 호출, 서비스 간 호출, 데이터베이스·외부 API 연동 | 계정·워크로드·관리 API, 제어 평면(Control Plane) | NF(Network Function) 간 인터페이스(SBA:Service Based Architecture 포함), 사업자 간 연결, RAN(Radio Access Network)·Core 연동, 관리·운영 인터페이스, 프로토콜 메시지 | 사용자 입력·검색 문서·모델 출력·도구 호출(Tool Calling) |
| 관리할 산출물 | 코드, 의존성 | 코드, IaC(Infrastructure as Code), 컨테이너 이미지, 오케스트레이션 설정 | 장비 소프트웨어·펌웨어 이미지, NF 배포 패키지, 설정, 인증서·키 | 코드, 데이터셋, 학습·평가 파이프라인, 모델 가중치(Weight)·설정, 모델 저장소(Model Registry), 버전 관리되는 시스템 프롬프트·프롬프트 템플릿 |
| 배포 방식 | 잦은 배포 | CI/CD(Continuous Integration/Continuous Delivery) 파이프라인을 통한 자동화·단계적 배포 | 사업자 검증 후 배포, 긴 지원 기간 | 모델 버전 교체·재학습(Retraining)·미세 조정(Fine-tuning), 프롬프트와 시스템 설정 변경 |
| 특히 무거운 활동 | 인가(Authorization) 테스트, 입력 처리 | 파이프라인·IaC 검사, 서명 검증 | 프로토콜 Fuzzing, 메모리 안전(Memory Safety), 제조사 절차 보증 | 입력·출력의 신뢰 경계 설계, 데이터·모델 출처 관리, 레드팀(Red Teaming) 테스트 |

- 위 표는 경향을 정리한 것이다. 실제 무게는 시스템의 위협 모델에 따라 정한다 → [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md).
- 영역은 서로 겹친다. 예를 들어 가상화된 5G 코어 NF는 Cloud-native 구성요소로 배포되므로 Cloud-native 열의 활동도 함께 적용된다. 모든 Web 시스템이 잦은 배포를, 모든 NF가 같은 배포 구조를 갖는 것도 아니다.

## 3. 상세 (Details)

### 3.1 Web·API 개발

| 단계 | 적용 |
|------|------|
| 요구사항 | OWASP ASVS(Application Security Verification Standard) 수준을 기준선(Baseline)으로, 업무 논리(Business Logic) 위협은 오용 사례로 추가 |
| 구현 | 프레임워크의 자동 이스케이프·준비된 질의·공통 인증 구성요소 사용, 객체 단위 인가를 공통 계층에서 처리 |
| 테스트 | PR(Pull Request)마다 SAST(Static Application Security Testing)·비밀 검사, 로그인 상태 DAST(Dynamic Application Security Testing), API 명세 기반 검사, 역할을 바꿔 보는 인가 테스트 |
| 공급망 | 패키지 저장소 의존성 잠금, 사내 프록시 저장소 |
| 출시 후 | 공개 정책·`security.txt`, 보안 권고(Security Advisory) |

- Web 취약점이 반복되는 곳은 대개 인가와 입력 처리다. 이 두 가지를 공통 구성요소로 만들면 팀마다 같은 실수를 하지 않는다.
- 개별 취약점 유형은 [Web & Application Security](../web-app-security/README.md)에서 다룬다.

### 3.2 Cloud-native 개발

| 단계 | 적용 |
|------|------|
| 요구사항 | 저장소 비공개·저장 시 암호화(Encryption at Rest)·관리 API 접근 제한을 기본 요구사항으로 |
| 구현 | 애플리케이션에 장기 클라우드 키를 넣지 않고 워크로드 신원(Identity) 사용, 메타데이터 주소로의 SSRF(Server-Side Request Forgery) 차단 |
| 테스트 | IaC·컨테이너 이미지 검사를 PR 단계에, 같은 정책을 운영 설정 점검에도 사용 |
| 공급망 | 기본 이미지(Base Image)의 출처·서명 확인, 이미지 SBOM(Software Bill of Materials) |
| 파이프라인 | OIDC(OpenID Connect) 기반 단기 자격 증명(Short-lived Credential), 배포 시 서명 검증 |

- 클라우드에서는 코드의 결함만큼 **설정의 결함**이 문제가 된다. IaC로 설정을 코드처럼 리뷰·검사하면 개발 보안 활동을 그대로 적용할 수 있다.
- 클라우드 설정 기준과 공동 책임 모델(Shared Responsibility Model)은 [Cloud Security](../../cloud-security/README.md)에서 다룬다.

### 3.3 5G 네트워크 기능 개발

| 단계 | 적용 |
|------|------|
| 요구사항 | 제품 유형별 3GPP SCAS(Security Assurance Specification)의 보안 요구사항, 사업자의 조달 요구사항 |
| 구현 | 프로토콜 메시지 파서의 경계 검사, C·C++ 코드의 메모리 안전 대책, 기본 계정·불필요 서비스 제거 |
| 테스트 | 프로토콜 Fuzzing, SCAS 기준 시험 |
| 절차 보증 | GSMA NESAS(Network Equipment Security Assurance Scheme)는 제조사의 개발·제품 수명주기 절차 감사와 장비 제품의 보안 평가를 결합한다. 제품 평가는 해당 제품 유형의 SCAS 요구사항과 평가 기준을 쓴다 |
| 출시 후 | 장기 지원 버전(Long-Term Support Version)의 보안 수정(백포트), 사업자에게 취약점 정보 전달 |

- 이동통신망 장비는 장기간 운영되는 경우가 많고, 사업자의 상호 운용성(Interoperability)·안정성·보안 검증과 변경 관리(Change Management) 절차를 거쳐 배포된다. 그래서 수정이 운영망에 반영되기까지 검증 범위와 운영 조건에 따라 상당한 시간이 걸릴 수 있다. 지원 기간과 절차는 제조사·제품·계약·변경 유형(정기 업데이트, 긴급 보안 패치)마다 다르다. 이런 환경에서는 임시 완화책(Workaround)과 정확한 영향 버전 정보가 특히 중요하다.
- 5G 장비의 개발·수명주기 절차 보증은 [Secure Development Fundamentals 3.6 어디에 쓰이는가](secure-development-fundamentals.md#36-어디에-쓰이는가), 위협은 [5G Security](../../5g-security/README.md)에서 다룬다.

### 3.4 AI 시스템 개발

AI 시스템 개발은 두 층으로 나누어 보면 정리가 쉽다.

| 층 | 다루는 것 | 추가되는 개발 보안 활동 |
|----|----------|------------------------|
| 모델 개발 | 데이터 수집·정제, 학습·미세 조정, 평가, 모델 배포 | 학습·평가 데이터의 출처와 무결성(Integrity) 확인, 학습 파이프라인 보호, 모델 가중치 접근 통제(Access Control), 모델 파일 형식의 역직렬화(Deserialization) 위험 관리(Risk Management) |
| AI 응용 개발 | 모델을 호출하는 애플리케이션, 검색 증강(Retrieval-Augmented Generation), 에이전트·도구 연동 | 프롬프트 인젝션(Prompt Injection)을 전제로 한 신뢰 경계 설계, 모델 출력을 신뢰할 수 없는 입력으로 처리, 도구 실행 권한 최소화, AI 레드팀 테스트 |

| 단계 | AI 응용 개발 적용 |
|------|------------------|
| 요구사항 | 모델이 접근할 수 있는 데이터·도구의 범위, 사람 확인이 필요한 동작, 출력 검증 기준을 보안 요구사항으로 |
| 구현 | 모델 출력은 신뢰할 수 없는 입력으로 보고 질의·명령·HTML(HyperText Markup Language)로 그대로 쓰지 않으며 용도에 맞게 검증·인코딩, 도구 호출 인자 검증, 검색 시점에 실제 사용자 권한을 적용해 허용된 문서만 모델 맥락에 넣음(권한 판단을 모델에 맡기지 않음) |
| 테스트 | 기존 테스트에 더해 프롬프트 인젝션·정보 유출·과도한 권한(Excessive Agency) 시나리오를 시험 |
| 공급망 | 사전 학습 모델(Pre-trained Model)·데이터셋의 출처 확인과 버전 고정·해시·서명 검증, 모델 가중치는 pickle 기반 직렬화 형식보다 로딩 중 임의 코드 실행을 일으키지 않는 형식(예: safetensors) 우선, AI BOM. 가중치 형식이 안전해도 설정 파일·토크나이저·사용자 정의 코드·로딩 라이브러리는 따로 검증 |
| 출시 후 | 모델·프롬프트 변경도 릴리스로 관리, AI 관련 취약점의 접수 기준 |

- 생성형 AI(Generative AI)·기반 모델(Foundation Model) 개발에는 SSDF(Secure Software Development Framework)를 확장한 *NIST SP 800-218A*가 있다([5.1 NIST SP 800-218A](#51-nist-sp-800-218a)). 이 문서는 모델 개발 층을 직접 다루고, AI 시스템의 배포·운영은 범위 밖이다.
- AI 코딩 도구가 만든 코드와 추천 패키지는 [Secure Coding 3.8 코드 리뷰](secure-coding.md#38-코드-리뷰)의 기준을 따른다.
- AI 고유 위협(프롬프트 인젝션, 과도한 권한 등)의 상세는 [AI Security](../../ai-security/README.md)에서 다룬다.

### 3.5 개발 보안 점검 방법

조직의 개발 보안을 점검할 때는 "정책이 있는가"보다 **"실제 릴리스에서 활동이 수행되었는가"** 를 확인한다.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["범위·기준<br>선정"] --> D["문서·설정<br>확인"]
    D --> T["릴리스<br>추적"]
    T --> I["인터뷰"]
    I --> F["발견사항"]
    F --> R["개선<br>로드맵"]
    R --- N(["다음 점검에서<br>진척 확인"]) --> S
    classDef aux fill:transparent,stroke:#8a8a8a,stroke-dasharray:3 3,color:#8a8a8a,font-size:15px
    class N aux
```

텍스트 설명: 점검 범위와 기준 프레임워크를 정하고, 정책·절차 문서와 저장소·파이프라인 설정을 확인한다.
그다음 실제 릴리스 몇 건을 골라 요구사항부터 출시 후 대응까지 활동의 흔적을 따라가고, 담당자 인터뷰로 보완한다. 발견사항(Finding)을 정리해 개선 로드맵을 만들고, 다음 점검에서 진척을 확인한다.

| 단계 | 할 일 |
|------|------|
| 범위·기준 | 대상 제품·팀, 기준 프레임워크(SSDF 실천, SAMM(Software Assurance Maturity Model) 실천 등) |
| 문서·설정 확인 | 개발 보안 정책(Security Policy), 코딩 기준, 게이트·예외 절차, 보호 브랜치·필수 검사·러너·비밀 설정 |
| 릴리스 추적 | 최근 릴리스를 골라 보안 요구사항 → 위협 모델 → 리뷰 기록 → 테스트 결과 → 예외 승인 → SBOM·서명 → 출시 후 취약점 처리까지 추적 |
| 인터뷰 | 개발자·보안 담당·플랫폼 담당에게 실제 수행 방식과 막히는 지점 확인 |
| 발견사항 | 기준과 실제의 차이, 근거 증거, 위험, 권고 |
| 로드맵 | 위험이 크고 개선 비용이 낮은 것부터 단계별 계획 |

- **릴리스 추적이 핵심이다.** 문서와 설정은 "할 수 있다"를 보여 주고, 릴리스 기록은 "했다"를 보여 준다. 단계별로 요청할 증거는 [Secure Development Fundamentals 5.2 단계별 점검 증거](secure-development-fundamentals.md#52-단계별-점검-증거)에 있다.
- 점검 대상 릴리스는 위험 기반으로 고른다. 인증·인가·암호·외부 입력 처리·대규모 의존성 갱신·모델이나 학습 데이터(Training Data) 변경처럼 보안 영향이 큰 변경이 포함된 릴리스를 우선 보면, 무거운 활동의 빈틈이 잘 드러난다.
- 위 단계와 표본 선정은 실무 점검 관행이며, 특정 표준이 정한 의무 절차나 고정된 표본 추출 방법은 아니다. *NIST SP 800-218*도 보안 개발 활동의 증거가 되는 산출물을 남기도록 도구를 구성하라고 할 뿐, 점검 절차를 정하지는 않는다.

### 3.6 발견사항 정리 예

| 발견사항 | 근거 | 위험 | 권고 | 관련 문서 |
|----------|------|------|------|-----------|
| 보안 검사가 파이프라인 파일에만 정의되어 있음 | 저장소 설정에 필수 검사 없음, 최근 병합 중 검사 단계 삭제 사례 | 검사 우회 | 필수 상태 검사, 워크플로 파일 코드 소유자 리뷰 | [CI/CD Pipeline Security](cicd-pipeline-security.md) |
| 기한 없는 예외 다수 | 예외 목록에 만료 기한 없음 | 위험 영구 수용 | 만료 기한·보완 통제·승인자 필수 | [Secure Development Fundamentals](secure-development-fundamentals.md) |
| 출시 버전 SBOM 없음 | 최근 공개 취약점의 영향 제품 파악에 수일 소요 | 대응 지연 | 빌드 단계 SBOM 생성·보관 | [Software Supply Chain Security](software-supply-chain.md) |
| 같은 유형 취약점 반복 | 최근 보안 권고의 근본 원인 CWE(Common Weakness Enumeration)가 동일 | 재발 | 공통 구성요소·도구 규칙·회귀 테스트 | [Vulnerability Response](vulnerability-response.md) |
| 인증 없이 DAST 실행 | 검사 범위에 로그인 후 기능 없음 | 미탐(False Negative) | 역할별 테스트 계정으로 인증 검사 | [Security Testing](security-testing.md) |

- 위 표의 사례는 설명을 위한 예시다. 실제 점검에서는 조직의 기준과 증거에 맞춰 쓴다.

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 영역과 관계없이 같은 도구 세트만 적용 | 클라우드 설정·프로토콜 처리·AI 신뢰 경계 같은 고유 위험 누락 | 영역별로 무거운 활동 선정 |
| 클라우드 설정을 코드 밖에서 수동 변경 | 리뷰·검사를 거치지 않은 설정 결함 | IaC와 드리프트(Drift) 탐지 |
| 통신 장비에서 최신 버전만 수정 | 장기 지원 버전을 쓰는 사업자 노출 | 지원 버전 백포트, 정확한 영향 버전 |
| 모델 출력을 그대로 질의·명령에 사용 | 프롬프트 인젝션이 Injection·권한 남용으로 이어짐 | 출력을 신뢰할 수 없는 입력으로 처리 |
| 모델·데이터셋을 출처 확인 없이 사용 | 변조된 모델·악성 모델 파일 실행 | 출처 확인, 안전한 모델 파일 형식 |
| 프롬프트·모델 변경을 릴리스로 관리하지 않음 | 검증 없이 동작이 바뀜 | 변경 관리와 회귀 테스트 |
| 정책 문서만 보고 점검 종료 | 실제 미수행 활동을 놓침 | 릴리스 추적 점검 |
| 발견사항을 보고서로만 전달 | 개선되지 않음 | 로드맵·담당자·다음 점검에서 진척 확인 |

점검 시 확인할 것: 제품 영역별로 정한 핵심 활동, 최근 고위험 릴리스의 활동 흔적(요구사항~출시 후), 클라우드 설정의 IaC 관리와 드리프트 탐지, 통신 장비의 지원 버전 정책과 제조사 절차 보증, AI 시스템의 데이터·모델 출처 관리와 출력 처리 기준, 이전 점검 발견사항의 개선 진척.

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 NIST SP 800-218A

*NIST SP 800-218A* (Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile)는 SSDF를 생성형 AI 모델과 이중 용도 기반 모델 개발에 맞춰 확장한 Community Profile이다.

- SSDF를 대체하지 않고, 기존 실천·작업에 AI 모델 개발에 필요한 실천·작업·권고·고려사항을 더한다. *NIST SP 800-218*과 함께 쓰도록 되어 있다.
- 범위는 AI 모델의 데이터 수집, 설계, 학습·미세 조정, 평가, 다른 소프트웨어로의 통합이다. 모델을 쓰는 AI 시스템의 배포·운영은 직접 다루지 않는다.
- 독자는 AI 모델 생산자(AI Model Producer), 그 모델을 써서 AI 시스템을 개발·생산하는 조직, 그 AI 시스템을 구매하는 조직이다.
- 다루는 보안 고려사항의 예: 학습·평가·미세 조정 데이터의 출처와 무결성, 모델·가중치·학습 파이프라인 같은 산출물의 보호, AI 개발 환경의 보호, 모델 취약점의 식별과 대응. 이는 이 문서의 요약이며 원문의 목차나 작업 명칭을 그대로 옮긴 것은 아니다.
- 상위 실천 그룹(Practice Groups) 분류(PO·PS·PW·RV)를 SSDF와 공유한다. 세부 작업과 고려사항은 AI 개발에 맞춰 추가되어 있다 → [SSDF & Maturity Models](ssdf-maturity-models.md).

### 5.2 영역별 SSDF 실천 그룹 적용 예

| SSDF 그룹 | Web·API | Cloud-native | 5G 네트워크 기능 | AI 시스템 |
|-----------|---------|--------------|------------------|-----------|
| PO(조직 준비) | 조직 공통 인증·인가 표준과 재사용 정책 | 조직 공통 보안 IaC 템플릿·기준 마련 | 제품 보안 요구사항 체계 | 데이터·모델 관리 정책, AI 개발 환경 보호 |
| PS(코드·산출물 보호) | 패키지 서명·잠금 | 이미지 서명, 빌드 출처 증명(Provenance) | 장비 이미지 서명·무결성 | 모델·가중치·학습 파이프라인·데이터 저장소의 접근 통제·무결성 |
| PW(안전한 생산) | 입력 처리·인가 테스트 | IaC·이미지 검사 | 프로토콜 Fuzzing, 메모리 안전 | 학습 데이터 검증, 프롬프트 인젝션 시험, 출력 처리 |
| RV(취약점 대응) | 보안 권고·CVE(Common Vulnerabilities and Exposures) 모니터링, 취약점 평가(Vulnerability Assessment)·수정 | 클라우드 공지와 고객 조치 범위 | 사업자 대상 취약점 통지, 백포트 | 모델·AI 시스템 취약점의 접수·평가·우선순위·대응 기준 |

- 이 표는 이해를 돕는 예시다. SSDF가 영역별 적용을 이렇게 정한 것은 아니며, 칸마다 대표 활동 하나를 고른 것이다. 실제로는 한 활동이 여러 그룹에 걸친다. 예를 들어 학습 데이터의 무결성 검증은 PW, 데이터 저장소와 학습 파이프라인의 변조 방지는 PS, 발견된 문제의 수정과 원인 분석은 RV에 해당한다.

### 5.3 문서별 핵심 점검 질문

| 문서 | 핵심 질문 |
|------|----------|
| [Secure Development Fundamentals](secure-development-fundamentals.md) | 단계별 활동과 게이트·예외(만료 기한 포함) 절차가 있고 실제로 쓰이는가 |
| [SSDF & Maturity Models](ssdf-maturity-models.md) | 기준 프레임워크와 실천별 현재·목표 수준, 근거가 있는가 |
| [Security Requirements](security-requirements.md) | 요구사항에 출처·ID·검증 방법이 있고 추적되는가 |
| [Secure Coding](secure-coding.md) | 언어별 코딩 기준과 고위험 변경의 리뷰 기준이 있는가 |
| [Security Testing](security-testing.md) | 방법별 적용 범위, 결과 분류, 재검사 기록이 있는가 |
| [Software Supply Chain Security](software-supply-chain.md) | 의존성 고정, 프록시 저장소, SBOM, 서명·출처 검증이 있는가 |
| [CI/CD Pipeline Security](cicd-pipeline-security.md) | 비밀·권한·러너·게이트 강제·감사 로그가 통제되는가 |
| [Vulnerability Response](vulnerability-response.md) | 접수 창구, 처리 기한, VEX(Vulnerability Exploitability eXchange)·보안 권고, 근본 원인 분석(Root Cause Analysis)이 있는가 |

## 관련 문서

- 이전: [Vulnerability Response](vulnerability-response.md)
- 위협 모델에 따른 활동 선정: [Threat Modeling in Practice](../threat-modeling/threat-modeling-in-practice.md)
- 아키텍처 리뷰: [Security Architecture in Practice](../security-architecture/security-architecture-in-practice.md)
- 로드맵: [Secure Development](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST SP 800-218*, *NIST SP 800-218A* | SSDF와 생성형 AI Community Profile |
| OWASP ASVS, OWASP SAMM | Web 기준선, 점검 기준 |
| 3GPP SCAS, GSMA NESAS | 5G 장비 보안 보증 |
| 이 하위 영역의 [01](secure-development-fundamentals.md)~[08](vulnerability-response.md) 문서 | 영역별 적용과 점검 질문 |
