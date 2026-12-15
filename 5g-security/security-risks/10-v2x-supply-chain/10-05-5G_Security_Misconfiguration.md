# 10-05. 5G Security Misconfiguration (5G 보안 기능 설정 오류)

> 약어: 3GPP=3rd Generation Partnership Project, TS=Technical Specification, NIST=미국 국립표준기술연구소, GSMA=GSM Association, CISA=미국 사이버보안·인프라보안국, NSA=미국 국가안보국, ENISA=유럽연합 사이버보안청

## 1. 개요 (What)

5G Security Misconfiguration(보안 기능 설정 오류)은 **표준에 보안 기능이 있고 제품도 그 기능을 지원하지만, 실제 망에서 그 기능을 켜지 않거나 약한 선택지를 고르거나 잘못 설정해서 보호가 기대만큼 작동하지 않는** 문제다. 5G 규격은 많은 보호를 "지원 요구(Mandatory to Support)"와 "사업자 정책에 따른 적용"으로 나눠 두므로, 같은 규격을 따르는 두 망의 실제 보호 수준이 크게 다를 수 있다.

- 이 문서는 10-05 5G Security Misconfiguration과 함께 01-15 UE Privacy Configuration Error(단말 프라이버시 기능의 설정 오류)를 다룬다. 두 이슈는 **있는 보안 기능이 운영에서 쓰이지 않거나 약하게 쓰이는 문제**라는 점이 같다.
- 각 기능의 세부 위협은 해당 문서가 다룬다. 이 문서는 **설정 오류가 생기는 공통 원인과 영역별 대표 항목, 그리고 이를 찾고 줄이는 운영 절차**를 정리하고 세부는 링크로 잇는다.
- 제품이나 갱신 자체가 오염되어 오는 것은 [10-04 Supply Chain Compromise](10-04-Supply_Chain_Compromise.md)에서 다룬다. 공급망 침해는 **제품이 오염되어 오는 것**이고 설정 오류는 **정상 제품을 약하게 운영하는 것**이다. 공격자가 관리 권한으로 설정을 일부러 바꾸는 것은 [04-09 RAN Configuration Tampering](../04-gnb-interfaces/04-09-RAN_Configuration_Tampering.md), [07-05 Slice Configuration Tampering](../07-network-slicing/07-05-Slice_Configuration_Tampering.md), [08-08 Orchestrator Compromise](../08-nfv-cloud/08-08-Orchestrator_Compromise.md)에서 다룬다.
- 제품 보안 보증(Product Security Assurance)과 점검 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.

| 이 문서에서 | 위치 |
|-------------|------|
| 무엇이 대상인가 | [2. 공격 대상](#2-공격-대상-target) |
| 왜 설정 오류가 생기는가 | [3. 취약점](#3-취약점-why-possible) |
| 어떤 조건에서 위험이 되는가 | [4. 공격 시나리오](#4-공격-시나리오-attack-scenario) |
| 무엇이 영향을 받는가 | [5. 영향](#5-영향-impact) |
| 어떻게 줄이고 확인하는가 | [6. 대응 방안](#6-대응-방안-countermeasure) |

## 2. 공격 대상 (Target)

| 설정 영역 | 대표 항목 | 세부 문서 |
|-----------|-----------|-----------|
| 단말 프라이버시 | SUCI 보호 방식(Protection Scheme)과 홈망 공개키(Home Network Public Key) 프로비저닝, 임시 식별자 재할당(5G-GUTI Reallocation) | [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md), [01-07 Temporary Identity Tracking](../01-ue-privacy/01-07-Temporary_Identity_Tracking.md) |
| 접속 계층 보안(AS:Access Stratum Security) | 암호화·무결성(Integrity) 알고리즘 우선순위(Algorithm Priority List), 사용자 평면 보안 정책(Security Policy) | [04-09 RAN Configuration Tampering](../04-gnb-interfaces/04-09-RAN_Configuration_Tampering.md), [02-07 NAS Security Downgrade](../02-auth-nas/02-07-NAS_Security_Downgrade.md) |
| 기지국·코어 구간 | N2·N3·Xn·F1 구간 보호의 실제 적용 | [04-01 gNB Impersonation](../04-gnb-interfaces/04-01-gNB_Impersonation.md), [05-09 GTP-U Spoofing](../05-core-security/05-09-GTP-U_Spoofing.md) |
| 서비스 기반 인터페이스(SBI:Service-Based Interface) | 전송 보호·상호 인증(Mutual Authentication), 토큰 검증, NRF 등록·탐색(NF Registration·NF Discovery) 권한 | [06-06 OAuth Token Abuse](../06-sba-security/06-06-OAuth_Token_Abuse.md), [06-03 NRF Compromise](../06-sba-security/06-03-NRF_Compromise.md) |
| 로밍 경계 | SEPP 보호 방식과 파트너별 정책 | [SBA & Network Domain Security 3.5 로밍 경계 SEPP](../../fundamentals/sba-network-domain-security.md#35-로밍-경계-sepp) |
| 슬라이스 | 슬라이스 접근 정책, 추가 인증(NSSAA:Network Slice-Specific Authentication and Authorization) 요구, 자원 몫 | [07-03 Slice Isolation Failure](../07-network-slicing/07-03-Slice_Isolation_Failure.md), [07-04 Cross-Slice DoS](../07-network-slicing/07-04-Cross-Slice_DoS.md) |
| 관리·가상화 기반 | 기본 자격 증명(Credential), 관리 인터페이스 노출, 컨테이너 권한, 네트워크 정책 | [08-01 VM Escape](../08-nfv-cloud/08-01-VM_Escape.md), [08-06 Multi-Tenant Isolation Failure](../08-nfv-cloud/08-06-Multi-Tenant_Isolation_Failure.md) |
| 기록과 감시 | 보안 이벤트 기록, 감사 기록(Audit Log) 보존 | [Security Logging](../../../security-fundamentals/security-operations/security-logging.md) |

- 핵심 표면은 **표준이 "지원"까지만 요구하고 "적용"을 사업자에게 맡긴 지점**과 **제품 기본값이 그대로 운영에 쓰이는 지점**이다.

## 3. 취약점 (Why possible)

| 원인 | 설명 | 성격 | 위험이 되는 조건 |
|------|------|------|------------------|
| 지원 요구와 적용의 분리 | 규격은 보안 기능마다 지원 의무, 활성화 조건, 실제 사용의 선택 여부, 예외 허용 조건을 따로 정한다. 예를 들어 사용자 평면 무결성 보호(User Plane Integrity Protection)는 기지국 지원이 요구되지만 실제 사용은 SMF가 정하는 보안 정책에 따른 선택이다. 그래서 어떤 보호가 꺼져 있다는 사실만으로 규격 위반이라고 판단할 수 없고, 기능별 조건을 따로 확인해야 한다 | 표준 구조 | 배치 환경의 위협에 비해 약한 정책 선택 |
| 약한 기본값(Weak Defaults) | 제품 기본 설정이 호환성·성능 위주이거나 시험용 값이 남는다 | 구현·운영 | 기본값 검토 없이 운영 |
| 정의된 Null 방식(Null Scheme)의 무검토 적용 | SUCI의 Null 방식, 무보호 암호화 알고리즘(Null Ciphering Algorithm) NEA0, 무보호 무결성 알고리즘(Null Integrity Protection Algorithm) NIA0은 모두 규격에 정의되어 있지만 사용 조건이 서로 다르다. Null 방식은 SUPI 보호를 주지 않아 일반 가입자에 쓰면 프라이버시 보호가 약해지고, NEA0은 암호화 보호가 없는 상태이므로 실제 사용 조건과 정책을 확인해야 하며, NIA0은 사용자 평면 무결성 보호에 쓸 수 없고 규격이 허용한 시그널링 예외와 구분해야 한다. 이를 위험 평가(Risk Assessment) 없이 고르면 문제가 된다 | 사업자 설정 | 선택의 근거와 범위가 기록되지 않음 |
| 단계적 도입 뒤 미복구 | 연동 시험·장애 대응 때 보호를 끄고 다시 켜지 않는다 | 운영 | 예외의 만료·재검토 절차 없음 |
| 여러 제조사 사이 불일치 | 같은 정책이 제조사마다 다른 이름·기본값으로 설정되어 한쪽만 약하다 | 운영 | 제조사별 설정 대조 없음 |
| 구성 표류(Configuration Drift) | 승인된 기준과 실제 설정이 시간이 지나며 어긋난다 | 운영 | 주기적 대조 없음 |
| 제품 보증 범위 | 제품 보안 보증(SCAS·NESAS)은 제품의 보안 요구와 시험, 제조사의 개발·제품 수명주기 보안 절차를 평가하며, 사업자가 망에 배치한 뒤의 설정·정책·운영 절차·유지보수 상태는 보증하지 않는다. NESAS는 제품이나 제조사를 인증하는 제도가 아니다 | 보증 체계의 범위 | 보증 결과를 운영 설정의 근거로 씀 |
| 점검 범위 누락 | 단말 쪽 설정(홈망 공개키 등), 로밍 파트너 정책처럼 사업자 한 부서가 보지 않는 영역이 빠진다 | 운영 | 영역별 책임 미지정 |

- 위 표는 원인을 나눈 것이며, 설정 오류가 곧 규격 위반이라는 뜻은 아니다. 발견사항은 세 가지로 나눠 쓴다. 이 분류는 3GPP의 공식 분류가 아니라 이 지식베이스의 점검용 분류이며, 각 항목은 해당 기능의 지원·활성화·사용 조건을 확인한 뒤 판정한다.
  - **① 필수 요구 미준수**: 규격이 요구하는 기능·절차를 이행하지 않음. 예: 규격이 정한 절차에서의 5G-GUTI 재할당 누락, 사용자 평면 무결성 보호에 NIA0 사용, 허용된 예외 밖의 NIA0 사용.
  - **② 선택적 보안 기능의 미활성화**: 지원은 요구되지만 사용이 선택인 기능을 켜지 않음. 예: 사용자 평면 무결성 보호 미활성, 사용자 평면 암호화 미적용.
  - **③ 보안 권고·운영 정책 이탈**: 규격상 고를 수 있는 설정이지만 규격의 권고나 사업자 정책에 맞지 않음. 예: 일반 가입자에 대한 Null 방식 SUCI, 주기적 등록 갱신(Periodic Registration Update) 때 재할당 권고 미이행, 사업자가 추가로 정한 재할당 정책 미이행. 규격이 요구하는 시점보다 더 자주 재할당하는 것은 구현 선택이다.
- 01-15의 가입자 식별자 프라이버시는 하나의 설정값이 아니라 두 쪽의 동작이 함께 정한다. 홈망은 USIM에 저장되는 SUCI 보호 관련 정보(홈망 공개키·키 식별자(Home Network Public Key Identifier)·보호 방식 식별자(Protection Scheme Identifier))의 프로비저닝·갱신과 정책을 관리하고, 서빙망(Serving Network)은 규격이 정한 임시 식별자 할당·재할당과 페이징 절차를 따라야 한다. 단말 기기 자체의 사용자 설정을 뜻하지 않는다.
- NIST CSWP 36A·36C·36D는 각각 SUCI 보호, 임시 식별자 재할당, SUPI 기반 페이징 방지를 실제 5G 환경에 적용하고 검증하는 방법을 설명하는 구현 가이드다. 해당 기능이 모든 상용망에서 자동으로 켜져 있다는 뜻이 아니다.

**4G와의 차이.** 4G에서도 암호화 비활성화, 로밍 시그널링 무여과, 기본 자격 증명 같은 설정 문제가 있었다. 5G는 SUCI, 서비스 기반 인터페이스 보호, 토큰 기반 인가(Authorization), SEPP, 슬라이스 접근 통제(Access Control)처럼 **선택·정책에 따라 켜는 보호 기능이 늘어**, 같은 규격을 따르면서도 설정에 따라 보호 수준이 달라지는 지점이 많아졌다.

## 4. 공격 시나리오 (Attack Scenario)

| 시나리오 | 설정 상태 | 공격자에게 필요한 것 | 결과 |
|----------|-----------|----------------------|------|
| A. 영구 식별자(Permanent Identifier) 노출 | 일반 가입자에 Null 방식, 또는 홈망 공개키 미프로비저닝(분류 ③) | 무선 관찰이나 가짜 기지국(False Base Station) | SUCI 안의 가입자 식별 부분 관찰 → [01-01](../01-ue-privacy/01-01-SUPI_Exposure.md) |
| B. 임시 식별자 추적 | 규격이 정한 절차의 재할당 누락(분류 ①), 또는 주기적 등록 갱신 때 재할당 미적용(분류 ③) | 무선 관찰 | 장기간 같은 임시 식별자로 단말 추적 → [01-07](../01-ue-privacy/01-07-Temporary_Identity_Tracking.md) |
| C. 무선 구간 암호화 미적용 | 무보호 암호화 알고리즘을 높은 우선순위로 설정, 단말도 지원(분류 ②·③, 사용 조건 확인 필요) | 무선 구간 관찰 | 내용이 드러나는 연결 → [04-09](../04-gnb-interfaces/04-09-RAN_Configuration_Tampering.md) |
| D. 사용자 평면 무결성 미활성 | 사용자 평면 보안 정책이 무결성을 요구하지 않음(분류 ②) | 무선 구간 개입 능력 | 조건에 따른 사용자 데이터 변조 위험 → [02-04](../02-auth-nas/02-04-Authentication_Relay.md) |
| E. 코어 구간 보호 미적용 | 서비스 기반 인터페이스 전송 보호·토큰 검증 미적용 | 코어 망 도달 | 호출 위조·관찰 → [06-01](../06-sba-security/06-01-NF_Impersonation.md), [06-06](../06-sba-security/06-06-OAuth_Token_Abuse.md) |
| F. 관리·가상화 기본값 | 기본 자격 증명, 노출된 관리 인터페이스, 넓은 컨테이너 권한 | 관리망·인터페이스 도달 | 관리 권한 획득, 실행 기반 침해 → [08-08](../08-nfv-cloud/08-08-Orchestrator_Compromise.md) |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 60, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    S["표준 보안 기능<br>(지원 요구)"]
    P["제품 구현<br>(제품 보안 보증 범위)"]
    C["사업자 설정<br>(정책·기본값·예외)"]
    R["실제 보호 수준"]
    S --> P --> C --> R
    G["설정 기준선과 주기적 대조"] -.->|"표류·미복구 발견"| C
```

텍스트 설명: 표준은 보안 기능의 지원을 요구하고, 제품은 그 기능을 구현하며, 제품 보안 보증은 이 구현 단계까지를 다룬다. 실제 보호 수준은 사업자가 정책, 기본값, 예외를 어떻게 설정했는지에 따라 마지막으로 정해진다. 그래서 설정 기준선(Baseline)을 정하고 실제 설정과 주기적으로 대조해야 표류와 미복구된 예외를 찾을 수 있다. 이 그림은 설명용 모델이며 단계별 책임 구분은 사업자 구성에 따라 다르다.

- 모든 시나리오는 **설정 상태와 그 약점을 이용할 수 있는 공격자 위치가 함께 있어야** 위험이 된다. 설정 오류만으로 피해가 생기는 것은 아니다.
- 이 문서는 설정 약점을 찾는 공격 방법을 다루지 않는다.

## 5. 영향 (Impact)

| 관점 | 영향 | 조건 |
|------|------|------|
| 프라이버시(Privacy) | 가입자 식별·추적 | 단말 프라이버시 설정이 약하고 관찰 위치가 있는 경우 |
| 기밀성(Confidentiality) | 무선·구간 통신 내용 노출 | 암호화·구간 보호가 적용되지 않고 관찰 위치가 있는 경우 |
| 무결성(Integrity) | 사용자 데이터·시그널링 변조 위험 | 무결성 보호가 적용되지 않고 개입 능력이 있는 경우 |
| 신뢰 | 규격·보증을 근거로 한 보호 기대와 실제 운영의 어긋남 | 보증 결과를 운영 설정의 근거로 쓴 경우 |
| 영향 범위 | 같은 설정을 쓰는 모든 장비·가입자 | 설정이 일괄 배포된 경우 |

- 영향의 크기는 **어떤 보호가 꺼졌는지, 그 약점을 이용할 위치가 얼마나 쉽게 얻어지는지, 설정이 얼마나 넓게 적용되었는지**에 달려 있다.

## 6. 대응 방안 (Countermeasure)

### 6.1 예방

| 통제 | 구분 | 효과가 성립하는 조건과 한계 |
|------|------|------------------------------|
| 영역별 보안 설정 기준선 정의(단말 프로비저닝·접속 계층·구간·서비스 기반 인터페이스·로밍·슬라이스·관리·가상화) | 사업자 운영 | 기준이 있어야 점검할 수 있다. 표준이 허용한 선택을 고를 때는 근거와 범위를 기준선에 적는다 |
| 제품 기본값 검토와 도입 전 설정 시험 | 사업자 운영 | 약한 기본값이 운영에 들어가는 것을 줄인다 |
| 예외 등록과 만료·재검토 | 사업자 운영 | 연동·장애 대응 때 끈 보호가 남는 것을 줄인다 |
| 여러 제조사 설정의 정책 단위 대조 | 사업자 운영 | 같은 정책이 한쪽에서만 약한 것을 찾는다 |
| 변경 관리(Change Management)와 설정 원천의 보호 | 사업자 운영 | 의도하지 않은 변경을 줄인다 → [08-08](../08-nfv-cloud/08-08-Orchestrator_Compromise.md) |
| 제품 보안 보증 결과와 운영 설정 점검의 분리 | 사업자 운영 | 보증은 제품 기능의 근거이고 운영 설정은 따로 확인한다 → [5G Security in Practice 3.1 제품 보안 보증](../../fundamentals/5g-security-in-practice.md#31-제품-보안-보증) |
| 영역별 책임 지정(단말 프로비저닝, 로밍 파트너 정책 포함) | 사업자 운영 | 점검 범위 누락을 줄인다 |

### 6.2 탐지

- 실제 설정을 기준선과 주기적으로 자동 대조하고 차이를 경보한다.
- 망 쪽 관측으로 설정의 실제 적용 상태를 확인한다. 이 지표들은 규격 준수를 직접 판정하는 값이 아니라 설정 효과를 보는 간접 지표다.
  - Null 방식 SUCI 비율: 가입자·단말 조건과 긴급 등록(Emergency Registration) 같은 예외를 나눠 본다.
  - 5G-GUTI 재할당: 횟수보다 규격이 요구한 상황별 이행률을 본다.
  - 암호화·무결성 알고리즘 사용 분포: NEA0·NIA0의 사용 조건과 예외를 나눠 본다.
  - 사용자 평면 무결성 활성 세션 비율: 지원 여부와 활성화를 나누고 세션 유형·정책별로 집계한다.
  - 접근 토큰(Access Token) 없이 처리된 서비스 요청: 해당 서비스가 토큰 기반 인가를 요구하는지, 정적 인가(Static Authorization) 같은 다른 방식이 적용되는지 함께 확인한다.

### 6.3 점검

- 영역별 기준선 대비 실제 설정, 허용된 선택의 근거 기록, 예외 목록과 만료, 제조사별 대조, 망 쪽 관측 결과를 점검한다. 방법은 [5G Security in Practice](../../fundamentals/5g-security-in-practice.md)에 있다.
- 발견사항은 3절의 세 분류(필수 요구 미준수 / 선택적 보안 기능의 미활성화 / 보안 권고·운영 정책 이탈)로 나눠 적고, 각각 그 약점을 이용할 공격자 위치를 함께 적는다.

## 7. 관련 표준·자료

| 구분 | 자료 | 이 문서에서의 쓰임 |
|------|------|--------------------|
| 3GPP | *3GPP TS 33.501* | 5G 보안 기능과 그 적용 조건 |
| 3GPP | *3GPP TS 33.117* | 제품 보안 보증(범위 비교) |
| 미국 | NIST CSWP 36A·36C·36D | SUCI 보호·임시 식별자 재할당·SUPI 기반 페이징 방지의 적용·검증 가이드 |
| 미국 | CISA·NSA 5G 자료 | 5G 운영 위협과 통제 |
| 유럽 | ENISA 위협 지형(ENISA Threat Landscape for 5G Networks), ENISA 통제 매트릭스(ENISA 5G Security Controls Matrix), ENISA 5G 규격 보안(ENISA Security in 5G Specifications), ENISA NFV 보안(ENISA NFV Security in 5G - Challenges and Best Practices) | 5G 위협·통제와 규격의 선택 기능 |
| 산업 | GSMA NESAS | 제품 보안 보증 체계(범위 비교) |
| 논문 | P1 | 5G 보안 조사 |

- 자료의 정의와 접근 경로는 [3GPP 규격](../../references/3gpp-standards/README.md), [NIST·CISA 자료](../../references/nist-series/README.md), [ENISA 자료](../../references/enisa-framework/README.md), [논문](../../references/research-papers/README.md)에 있다.

## 관련 문서

- [5G Security in Practice](../../fundamentals/5g-security-in-practice.md) — 제품 보안 보증과 점검 방법
- [10-04 Supply Chain Compromise](10-04-Supply_Chain_Compromise.md) — 공급망 침해와의 경계
- [01-01 SUPI Exposure](../01-ue-privacy/01-01-SUPI_Exposure.md), [01-07 Temporary Identity Tracking](../01-ue-privacy/01-07-Temporary_Identity_Tracking.md) — 단말 프라이버시 설정
- [04-09 RAN Configuration Tampering](../04-gnb-interfaces/04-09-RAN_Configuration_Tampering.md) — 기지국 설정 변조
- [Security Risks 10. V2X & Supply Chain](README.md)

## 출처

- 3GPP, *TS 33.501*, *TS 33.117*. NIST CSWP 36 시리즈. GSMA NESAS.
- CISA·NSA 5G 자료, ENISA 5G 위협·통제·규격 보안·NFV 보안 자료.
- 위 자료의 내용을 한국어로 재구성했고, 2의 대상 표, 3의 원인 표, 4의 시나리오 표, 5의 영향 표, 6의 통제 표는 이 지식베이스의 설명 모델이다.
