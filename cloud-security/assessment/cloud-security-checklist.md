# Cloud Security Checklist

> 약어: NIST=미국 국립표준기술연구소, NIST SP=NIST 특별 간행물, CSA=Cloud Security Alliance, CIS=Center for Internet Security

클라우드 환경에서 **고객이 관리하는 통제가 기준대로 구현·운영되는지 영역별로 점검하는 항목과, 항목마다 무엇을 통과 기준(Pass Criteria)으로 삼고 어떤 증거로 확인하는가**를 정리한 점검 문서다.
이 체크리스트는 이 지식베이스가 앞선 문서의 내용을 점검 항목으로 묶은 것이다. CSA CCM(Cloud Controls Matrix)이나 CIS Benchmarks를 대신하지 않으며, 항목마다 근거가 되는 통제 기준과 지식베이스 문서를 연결한다. 실제 점검에서는 조직의 서비스 모델(Service Model), 데이터 등급, 규제 요구에 맞게 항목을 고르고 기준을 조정한다.
사업자 계층(물리·가상화·사업자 내부 운영)은 이 체크리스트의 직접 점검 대상이 아니며, 사업자 보증 자료로 확인한다 → [I. 사업자 관리](#i-사업자-관리)

## 1. 목적 (Why)

이 체크리스트는 다음 질문에 답하기 위해 쓴다.

| 질문 | 쓰임 |
|------|------|
| 고객 책임 범위의 통제가 기준대로 있는가? | 정기 점검, 감사 준비, 도입 전 검토 |
| 위험 평가에서 높게 나온 영역의 통제가 실제로 작동하는가? | [Cloud Risk Assessment](cloud-risk-assessment.md)의 결과로 점검 우선순위를 정함 |
| 자동 점검이 보지 못하는 관리 통제·절차가 운영되는가? | 지속 점검 결과를 보완 → [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md) |
| 발견사항(Findings)을 누가 고쳐야 하는가? | 항목마다 고객·공동 책임(Shared Responsibility)을 표시해 시정 담당을 정함 |

- 점검은 "통제가 있는가"를 본다. 그 통제를 뚫을 수 있는지는 [Cloud Security Assessment](README.md)의 침투 시험(Penetration Testing)에서, 위험의 크기는 [Cloud Risk Assessment](cloud-risk-assessment.md)에서 판단한다.

## 2. 기준 / 프레임워크 (Against What)

| 기준 | 이 체크리스트에서의 쓰임 |
|------|----------------------|
| CSA CCM 4.1 | 항목을 클라우드 통제 영역에 대응시키는 기준. 사업자·고객 책임 통제와 공유·의존 통제를 함께 다룬다. 고객 점검은 고객 책임 통제를 중심으로 하되, 공유·의존 통제는 사업자 이행 증거와 고객 쪽 책임을 함께 확인한다 |
| CIS Benchmarks | 서비스·운영체제별 세부 설정 기준. 사업자별·제품별로 따로 있어, 이 체크리스트의 항목을 실제 설정 값으로 구체화할 때 쓴다 |
| CIS Controls | 자산 목록(Asset Inventory)·안전한 구성·접근 관리·기록 같은 보호 조치(Safeguards)의 우선순위 |
| *NIST SP 800-53A Rev. 5* | 통제 평가(Control Assessment) 방법(검토·면담·시험(Examine, Interview, Test))과 평가 깊이(Assessment Depth)를 정하는 기준 |
| MITRE ATT&CK | 항목이 막거나 드러내는 공격 기법을 연결해 우선순위를 정하는 참고 |
| 조직 기준선 | 조직이 정한 클라우드 보안 기준선(Security Baseline)과 예외 → [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |

- 항목과 통제 기준의 대응은 일대일이 아니라 다대다일 수 있다. 매핑은 통제 목적(Control Objective)과 평가 범위로 하고, 번호가 대응한다는 사실을 같은 통제의 충족으로 보지 않는다. CIS Controls(조직 보호 조치의 우선순위)와 CIS Benchmarks(특정 기술의 설정 권고)도 목적이 다르다.
- 세부 설정 값은 사업자와 서비스마다 다르다. 이 체크리스트는 사업자 중립(Vendor-Neutral) 항목으로 쓰고, 설정 값은 해당 사업자의 기준 자료로 확인한다.

## 3. 점검 항목 / 체크리스트 (What to Check)

항목 번호는 이 지식베이스의 편의 번호다. 방식 열의 **자동**은 관리 API·설정 점검 도구로 수집할 수 있는 항목, **수동**은 문서 검토·면담·표본 확인(Sample Testing)이 필요한 항목, **혼합**은 둘을 함께 쓰는 항목이다.

### A. 조직 구조와 계정

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| A-1 | 계정 목록 | 조직의 모든 클라우드 계정·구독·프로젝트가 목록에 있고 소유자가 정해짐 | 조직 단위 계정 목록과 자산 목록의 대조, 비용·신원(Identity) 기록으로 찾은 미등록 계정 | 혼합 | [Cloud IAM Fundamentals](../iam/cloud-iam-fundamentals.md) |
| A-2 | 환경 분리 | 운영·개발·시험, 규제 대상 업무가 계정 또는 조직 단위로 분리됨 | 계정 구조도, 계정별 용도 기록 | 혼합 | [Secure Cloud Design](../fundamentals/secure-cloud-design.md) |
| A-3 | 조직 수준 가드레일(Guardrail) | 허용 지역, 공개 접근, 기록 비활성화 같은 핵심 금지 사항이 조직 정책으로 적용되고, 예외가 승인·기록됨 | 조직 정책 설정 내보내기, 예외 기록 | 자동 | [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |
| A-4 | 최상위 권한·비상 계정 보호 | 사업자 구조에 따른 최상위 권한 계정(계정 생성 시 만들어지는 계정, 조직 최상위 관리자, 비상 접근(Break-glass Access) 계정 등. 권한 범위와 구조는 사업자마다 다름)에 피싱 저항 인증(Phishing-resistant Authentication) 같은 강한 다중 인증(MFA:Multi-Factor Authentication)이 있고, 일반 업무 계정과 분리되어 비상·필수 관리 작업에만 쓰이며, 로그인·권한 변경·중요 작업이 경보되고 사용이 정기 검토됨 | 인증 설정, 최근 사용 기록, 경보 규칙, 사용 검토 기록 | 혼합 | [Cloud Privileged Access](../iam/cloud-privileged-access.md) |
| A-5 | 비용·사용량 이상 감시 | 예상 밖 자원 생성과 사용량 급증이 경보됨 | 경보 설정, 최근 경보 처리(Alert Triage) 기록 | 혼합 | [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md) |

### B. 신원과 접근

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| B-1 | 사람 신원(Human Identity)의 연동 | 사람 사용자(Human User)는 조직의 중앙 신원 공급자(IdP:Identity Provider)나 승인된 연합 신원(Federated Identity)으로 인증함. 클라우드 자체 사용자(비상 접근 계정처럼 연동 장애에 대비해 일부러 독립적으로 두는 계정 포함)는 필요성·권한·인증 강도(Authentication Strength)·용도·감시·정기 검토가 승인·관리되는 경우에만 허용. 서비스·자동화 계정은 B-6에서 따로 점검 | 연동 설정, 자체 사용자 목록과 승인 기록 | 자동 | [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md) |
| B-2 | 다중 인증 | 콘솔과 명령줄·API·인프라 코드(IaC:Infrastructure as Code) 도구를 통한 사람의 관리 접근에 다중 인증이 적용되고, 관리자에게는 피싱 저항 인증을 우선 적용(일회용 코드를 손으로 입력하는 방식은 피싱 저항 인증이 아님) | 인증 정책(Authentication Policy), 다중 인증 미적용 사용자 목록 | 자동 | [Cloud IAM Fundamentals](../iam/cloud-iam-fundamentals.md) |
| B-3 | 장기 자격 증명(Long-lived Credential) | 장기 자격 증명은 단기 토큰(Short-lived Token)·관리형 신원·연합 신원으로 대체할 수 없는 경우에만 예외 승인되고, 소유자·목적·만료일·마지막 사용 시점이 관리되며, 미사용·불필요·소유자 불명 자격 증명은 확인 후 비활성화·폐기됨. 교체 주기·미사용 기간 값은 조직 기준선(CIS Benchmarks를 쓰면 적용한 판의 값)을 따름 | 자격 증명 목록과 마지막 사용 시점, 예외 승인 | 자동 | [Cloud IAM Attacks](../iam/cloud-iam-attacks.md) |
| B-4 | 최소 권한 | 넓은 관리 권한과 와일드카드 권한이 필요한 신원에만 있고, 사용하지 않는 권한이 주기적으로 회수됨 | 권한 분석 결과, 권한 검토(Access Review) 기록 | 혼합 | [Least Privilege](../../security-fundamentals/access-control/least-privilege.md) |
| B-5 | 특권 접근 | 관리 권한은 필요할 때만 승인을 거쳐 일시적으로 얻고, 세션이 기록됨 | 특권 승인 기록, 세션 기록(Session Recording) | 혼합 | [Cloud Privileged Access](../iam/cloud-privileged-access.md) |
| B-6 | 워크로드 신원 | 워크로드는 가능한 경우 실행 환경에 연결된 관리형 신원이나 연합 신원으로 단기 자격 증명(Short-lived Credentials)을 얻고(발급·교환 주체와 방식은 플랫폼마다 다름), 신원마다 필요한 권한만 가짐. 장기 고정 키는 B-3의 예외로 관리 | 워크로드 신원 설정, 코드·설정의 키 검색 결과 | 혼합 | [Cloud Federation & Workload Identity](../iam/cloud-federation-workload-identity.md) |
| B-7 | 교차 계정(Cross-account) 신뢰 | 외부 계정·외부 신원(External Identity)에 대한 신뢰 관계(Trust Relationship)가 목록에 있고, 각 신뢰에 신뢰할 외부 주체의 식별자와 발급자(Issuer)·대상·속성 조건(외부 주체 식별, 출처 제한), 목적·소유자·승인 근거, 만료 또는 재검토 조건이 있음 | 신뢰 정책(Trust Policy) 목록, 승인 기록 | 혼합 | [Cloud IAM Attacks](../iam/cloud-iam-attacks.md) |
| B-8 | 접근 검토(Access Review) | 권한 검토가 정해진 주기로 수행되고, 퇴사·이동 시 회수가 확인됨 | 검토 기록, 퇴사자 표본의 회수 확인 | 수동 | [Access Control Fundamentals](../../security-fundamentals/access-control/access-control-fundamentals.md) |

### C. 네트워크

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| C-1 | 공개 노출 | 인터넷에 공개된 자원이 목록에 있고, 각각 공개 사유와 승인이 있음 | 공개 자원 목록, 승인 기록 | 자동 | [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md) |
| C-2 | 관리 포트 | 원격 관리 포트가 인터넷 전체(IPv4·IPv6 모두)에 열려 있지 않고, 허용 출처가 지나치게 넓지 않으며, 관리 접근은 승인된 관리 네트워크·관리 경로로만 이뤄짐. 관리 경로(점프 서버(Jump Server)·원격 접속 게이트웨이) 자체의 노출도 확인 | 네트워크 규칙 점검 결과, 관리 접근 경로 설계 | 자동 | [Cloud Privileged Access](../iam/cloud-privileged-access.md) |
| C-3 | 분리 | 등급이 다른 워크로드가 네트워크로 분리되고, 분리 사이의 허용 규칙에 사유가 있음 | 네트워크 구성도, 규칙 목록 | 혼합 | [Network Security](../network-security/README.md) |
| C-4 | 관리형 서비스(Managed Service) 접근 경로 | 민감 데이터를 다루는 관리형 서비스는 사설 연결이나 출처 제한으로 접근을 좁힘(지원하는 서비스에서) | 서비스 접근 설정 | 자동 | [Network Security](../network-security/README.md) |
| C-5 | 송신 통제(Egress Control) | 워크로드의 외부 송신이 필요한 목적지로 제한되거나, 제한하지 않는 이유가 기록됨 | 송신 규칙, 예외 기록 | 혼합 | [Network Security](../network-security/README.md) |
| C-6 | 네트워크 기록 | 등급이 높은 네트워크에 흐름 기록(Flow Log)이 켜져 있고 보존됨 | 기록 설정, 보존 설정 | 자동 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |

### D. 데이터 보호

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| D-1 | 데이터 위치와 분류 | 민감 데이터를 담은 저장소가 식별되고 분류 등급이 표시됨 | 데이터 발견(Data Discovery) 결과, 분류 표시(태그) 현황 | 혼합 | [Data Classification](../../security-fundamentals/asset-data-security/data-classification.md) |
| D-2 | 공개 저장소 | 저장소의 익명·공개 접근이 조직 정책으로 기본 차단됨. 공개가 필요한 저장소는 업무 목적·데이터 분류·공개 범위·소유자·승인·재검토 조건이 기록되고, 공개 전용 저장소로 민감 데이터와 분리됨. 차단 정책이 기존 공개 설정을 자동으로 없애지 않을 수 있어 기존 설정도 따로 확인 | 공개 접근 설정, 기존 공개 자원 목록, 예외 기록 | 자동 | [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |
| D-3 | 저장 시 암호화(Encryption at Rest) | 저장 데이터가 암호화되고, 등급이 높은 데이터는 조직이 정한 키 관리 방식(예: 고객 관리 키(Customer-Managed Key))을 씀 | 암호화 설정, 키 사용 현황 | 자동 | [Key Management](../../security-fundamentals/cryptography/key-management.md) |
| D-4 | 키 관리 권한 | 키 관리 권한과 데이터 사용 권한이 분리되고, 키 삭제·비활성화가 승인·경보됨 | 키 정책, 경보 규칙 | 혼합 | [Key Management](../../security-fundamentals/cryptography/key-management.md) |
| D-5 | 전송 중 암호화(Encryption in Transit) | 외부와 내부 서비스 간 통신에 조직이 정한 TLS(Transport Layer Security) 기준이 적용됨 | 엔드포인트 설정, 점검 결과 | 자동 | [TLS Overview](../../security-fundamentals/cryptography/tls-overview.md) |
| D-6 | 백업 분리와 복구 | 중요한 데이터의 백업이 별도 계정·보안 영역(Security Zone)에 있고, 운영 계정이나 그 관리자가 침해되어도 백업이 삭제·변경되지 않게 권한과 삭제 방지(Deletion Protection) 통제가 분리됨(조직 관리자가 백업 영역까지 통제하는지 확인). 키·키 접근 권한·키 복구를 포함한 실제 복구가 시험됨 | 백업 구성, 백업 영역 권한, 복구 시험 결과 | 혼합 | [Data Protection](../data-protection/README.md) |
| D-7 | 데이터 반출(Data Exfiltration)·공유 통제 | 민감 데이터의 외부 공유·교차 계정 공유·대량 내보내기가 승인된 경우로 제한되고, 민감 데이터 접근이 감시됨 | 공유 설정 목록, 공유 승인 기록, 접근 감시 규칙 | 혼합 | [Data Protection Technologies](../../security-fundamentals/asset-data-security/data-protection-technologies.md) |
| D-8 | 보존과 삭제 | 데이터 유형별 보존 기간(Retention Period)이 설정되고, 백업·사본을 포함한 만료 삭제와 계약 종료 시 데이터 회수·삭제 절차가 있음 | 보존 설정, 삭제 절차, 계약 조건 검토 | 혼합 | [Cloud Contracts & Vendor Management](../posture-compliance/cloud-contracts-vendor-management.md) |

### E. 기록과 탐지

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| E-1 | 관리 활동 기록 | 모든 계정·구독·프로젝트와 사용 중인 지역의 관리 활동 기록이 수집되고, 쓰지 않는 지역의 활동도 경보·차단 등으로 드러남. 새 계정·지역이 생기면 수집이 자동 적용됨. 기본으로 남는 기록의 범위와 보존 기간은 사업자마다 달라 장기 보존은 E-3에서 확인 | 기록 설정 점검 결과, 새 계정 적용 방식 | 자동 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |
| E-2 | 데이터 접근 기록(Data Access Logs) | 데이터 접근 기록과 서비스별 자원 기록이 데이터 민감도·위험·규제 요구에 따라 정한 범위에서 켜져 있음(기본으로 꺼져 있는 경우가 많음) | 기록 설정, 대상 저장소 목록 | 자동 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |
| E-3 | 중앙 보존 | 기록이 운영 계정과 분리된 중앙 저장소·보안 영역으로 전달되고, 기록 관리자와 운영 관리자의 권한이 분리되며, 보존 기간·삭제 권한·변경 불가능성(Immutability)·무결성(Integrity) 검증이 정책으로 관리됨 | 전달·보존 설정, 저장소 권한, 무결성 확인 방법 | 자동 | [Cloud Logging & Monitoring](../cloud-security-operations/cloud-logging-monitoring.md) |
| E-4 | 위협 탐지 | 사업자 위협 탐지 기능이나 조직 탐지 체계가 모든 계정·지역에서 동작하고, 결과가 대응 담당에게 전달됨 | 탐지 기능 활성화 현황, 경보 전달 경로 | 혼합 | [Cloud Threat Detection](../cloud-security-operations/cloud-threat-detection.md) |
| E-5 | 경보 처리 | 고위험 경보가 정한 시간 안에 분류·처리되고 기록됨 | 경보 처리 기록 표본 | 수동 | [Cloud Incident Response](../cloud-security-operations/cloud-incident-response.md) |

### F. 워크로드

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| F-1 | 기준 이미지(Golden Image)와 출처 | 가상 머신(VM:Virtual Machine)·컨테이너가 승인된 기준 이미지와 승인된 레지스트리에서 만들어지고, 지원하는 환경에서는 이미지 서명(Image Signing)·출처를 배포 전에 검증함 | 실행 자원의 이미지 출처, 레지스트리 설정, 배포 정책 | 자동 | [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md) |
| F-2 | 취약점(Vulnerability) 평가 범위 | 가상 머신·컨테이너 이미지·함수·외부 노출면이 취약점 평가(Vulnerability Assessment) 범위에 있음 | 평가 범위 보고, 평가에서 빠진 자원 목록 | 자동 | [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md) |
| F-3 | 패치 | 고위험 취약점이 정한 기한 안에 조치되거나 예외로 승인됨 | 조치 기한 준수 기록, 예외 | 혼합 | [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md) |
| F-4 | 메타데이터 서비스(Metadata Service) 보호 | 워크로드 메타데이터 서비스에 사업자가 제공하는 요청 보호(세션 토큰 요구, 특정 요청 헤더 요구, 전달된 요청 거부 등. 방식은 사업자마다 다름)가 적용되고, 컨테이너·프록시 환경에서 메타데이터에 닿을 수 있는 범위가 점검됨. 메타데이터 서비스는 비밀 저장소가 아님 | 인스턴스 설정, 컨테이너 네트워크 설정 | 자동 | [Cloud Threats & Risks](../fundamentals/cloud-threats-risks.md) |
| F-5 | 컨테이너·쿠버네티스 | 일반 애플리케이션 워크로드의 특권 컨테이너(Privileged Container)·권한 상승(Privilege Escalation)·호스트 네임스페이스 접근이 기본 차단되고, 특별 권한이 필요한 시스템 구성요소(네트워크·스토리지 드라이버, 감시 에이전트)는 소유자·목적·권한·범위가 승인된 예외로 관리됨. 클러스터 관리 권한이 최소화되고, 배포 시점 정책으로 위험한 배포가 막힘 | 클러스터 설정, 정책 목록, 예외 기록 | 자동 | [Kubernetes Security](../cloud-native/kubernetes-security.md) |
| F-6 | 서버리스 | 함수마다 필요한 권한만 있고, 비밀 정보가 환경 변수에 평문으로 있지 않음 | 함수 권한, 설정 검색 결과 | 자동 | [Serverless Security](../cloud-native/serverless-security.md) |

### G. 개발과 배포

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| G-1 | 인프라 코드 검사 | 인프라 코드가 배포 전에 정책 검사를 거침 | 파이프라인 설정, 검사 결과 | 자동 | [Cloud Application Development](../cloud-native/cloud-application-development.md) |
| G-2 | 파이프라인 신원 | 배포 파이프라인이 단기 자격 증명을 쓰고, 운영 환경 배포 권한이 승인 단계와 묶임 | 파이프라인 신원 설정, 승인 기록 | 혼합 | [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| G-3 | 코드 속 비밀 정보 | 저장소에 자격 증명이 없고, 발견 시 폐기·교체 절차가 있음 | 비밀 정보 검사 결과, 처리 기록 | 혼합 | [CI/CD Pipeline Security](../../security-fundamentals/secure-development/cicd-pipeline-security.md) |
| G-4 | 설정 차이(Drift) | 인프라 코드와 실제 상태의 차이가 감지되고 처리됨 | 차이 감지 결과, 처리 기록 | 자동 | [Cloud Application Development](../cloud-native/cloud-application-development.md) |

### H. 사고 대응과 복구

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| H-1 | 클라우드 대응 절차 | 자격 증명 유출·공개 저장소·자원 남용 같은 클라우드 사고 유형별 대응 절차가 있고 훈련됨 | 절차 문서, 훈련 기록 | 수동 | [Cloud Incident Response](../cloud-security-operations/cloud-incident-response.md) |
| H-2 | 포렌식 준비 | 증거 수집 권한·도구·보존 저장소가 미리 준비됨 | 준비 항목 점검 기록 | 수동 | [Cloud Forensics](../cloud-security-operations/cloud-forensics.md) |
| H-3 | 사업자 연락 경로 | 사업자 지원·사고 보고 경로와 사업자 통지를 받는 연락처가 최신임 | 연락처 목록, 시험 기록 | 수동 | [Cloud Incident Response](../cloud-security-operations/cloud-incident-response.md) |
| H-4 | 복구 시험 | 중요한 업무의 지역 장애·계정 침해 시나리오 복구가 시험됨 | 시험 계획과 결과 | 수동 | [BC & DR Plans](../../security-fundamentals/business-continuity/bc-dr-plans.md) |

### I. 사업자 관리

| ID | 점검 항목 | 통과 기준 | 증거 | 방식 | 관련 문서 |
|----|----------|----------|------|:---:|----------|
| I-1 | 보증 자료 검토 | 사용하는 서비스·지역이 사업자 보증 자료 범위에 있는지, 예외가 검토됨 | 보증 자료 검토 기록 | 수동 | [Cloud Assurance & Certifications](../posture-compliance/cloud-assurance-certifications.md) |
| I-2 | 고객 측 보완 통제(CUEC:Complementary User Entity Controls) | 보증 보고서(Assurance Report)가 요구하는 고객 측 보완 통제가 이행됨 | 보완 통제 대응표와 이행 증거 | 수동 | [Cloud Assurance & Certifications](../posture-compliance/cloud-assurance-certifications.md) |
| I-3 | 계약 조건 | 통지·감사·데이터 반환·삭제 조건이 업무 요구와 대조됨 | 계약 검토 기록 | 수동 | [Cloud Contracts & Vendor Management](../posture-compliance/cloud-contracts-vendor-management.md) |
| I-4 | 하위 처리자(Sub-processor) | 하위 처리자 변경 통지를 받고 검토함 | 변경 통지 처리 기록 | 수동 | [Cloud Contracts & Vendor Management](../posture-compliance/cloud-contracts-vendor-management.md) |
| I-5 | 출구 계획(Exit Plan) | 중요한 업무의 출구 계획이 있고 일부가 시험됨 | 출구 계획, 이전 시험 결과 | 수동 | [Cloud Contracts & Vendor Management](../posture-compliance/cloud-contracts-vendor-management.md) |

- 통과 기준의 "정한 기한", "정한 기간", "정한 주기"는 조직 기준선이 정한다. 이 체크리스트는 특정 값을 정하지 않는다.
- 표의 "(지원하는 서비스에서)", "(지원하는 경우)"가 붙은 항목은 서비스에 따라 기능이 없을 수 있다. 기능이 없으면 해당 없음(N/A:Not Applicable)이 아니라 대체 통제를 확인한다.

## 4. 방법 / 절차 (How)

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart TB
    S["범위 확정<br>계정·지역·서비스"] --> T["항목 맞춤<br>서비스 모델·데이터 등급"]
    T --> A["자동 수집<br>읽기 전용 신원"]
    T --> M["수동 확인<br>문서·면담·표본"]
    A --> J["판정"]
    M --> J
    J --> F["발견사항 기록<br>책임 표시"]
    F --> R["시정 후 재확인"]
```

텍스트 설명: 먼저 점검할 계정·지역·서비스를 확정하고, 서비스 모델과 데이터 등급에 맞게 항목과 통과 기준을 고른다. 설정 항목은 읽기 전용 점검 신원으로 자동 수집하고, 관리 통제·절차 항목은 문서 검토·면담·표본 확인으로 수동 확인한다. 항목마다 판정하고 발견사항을 책임 주체와 함께 기록한 뒤, 시정이 끝나면 다시 확인한다. 이 그림은 설명용 모델이다.

| 단계 | 하는 일 | 주의할 점 |
|------|--------|----------|
| 범위 확정 | 점검할 계정·지역·서비스 목록과 기준 시점을 정함 | 사용하지 않는 지역과 승인되지 않은 계정도 범위 판단에 넣음 |
| 항목 맞춤(Tailoring) | 서비스 모델(IaaS:Infrastructure as a Service·PaaS:Platform as a Service·SaaS:Software as a Service)과 데이터 등급에 맞게 항목을 고르고 기준을 조정 | 뺀 항목은 사유를 남김 |
| 자동 수집 | 읽기 전용 점검 신원으로 설정을 수집하고 기준과 대조 | 점검 신원의 권한 범위·사용 기간을 제한하고 점검 후 회수. 수집 결과에 빠진 계정·지역이 없는지 확인 |
| 수동 확인 | 절차 문서 검토, 담당자 면담, 기록 표본 확인 | 기준 시점의 모집단(Population) 목록을 확보하고 추출 시각·범위·필터·제외 조건을 기록한 뒤 표본을 뽑음. 모집단의 완전성을 확인하고, 고위험·변경이 잦은 자원은 위험 기반 표본(Risk-based Sampling)을 더할 수 있음 → [Compliance & Audit 3.4 감사 증거(Audit Evidence)](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#34-감사-증거) |
| 판정 | 항목별로 판정(아래 표) | 증거가 없으면 충족으로 보지 않음 |
| 발견사항 기록 | 기준·사실·차이·영향과 책임 주체를 기록 | 보고서 양식은 [Cloud Assessment Report](cloud-assessment-report.md) |
| 재확인 | 시정 증거를 확인하고 같은 방식으로 다시 점검 | 자동 점검 항목은 지속 점검 규칙으로 옮김 |

판정 값:

| 판정 | 뜻 |
|------|----|
| 충족 | 통과 기준을 만족하고 증거가 있음 |
| 부분 충족 | 일부 범위(계정·지역·자원)만 만족 |
| 미충족 | 통과 기준을 만족하지 못함 |
| 예외 승인 | 미충족이지만 승인된 예외와 보완 통제가 있음 |
| 해당 없음 | 범위 안에 대상이 없음(사유 기록) |
| 확인 불가 | 증거를 얻지 못함(사유 기록, 미충족과 구분) |

- **확인 불가와 미충족을 구분한다.** 권한·자료 부족으로 확인하지 못한 항목을 충족으로 처리하거나 빠뜨리면 점검 결과가 실제보다 좋아 보인다. 위 판정 값은 이 체크리스트의 내부 관리용이다. *NIST SP 800-53A Rev. 5* 방식으로 보고할 때는 평가 결과를 Satisfied와 Other than Satisfied로 나누며, 확인 불가는 Other than Satisfied에 들어갈 수 있다.
- 증거는 종류에 따라 신뢰도가 다르다. 직접 증거(실제 설정 값·API 응답·기록), 운영 증거(승인 이력·티켓·정기 검토 기록), 독립 보증 증거(보증 보고서·인증서), 사업자 설명(공개 문서·질문서 답변)을 구분하고, 사업자 설명만으로 고객 환경의 설정을 충족으로 판정하지 않는다.
- 통제 평가의 일반 방법(검토·면담·시험)은 [Compliance & Audit 3.2 통제 평가](../../security-fundamentals/governance-risk-compliance/compliance-audit.md#32-통제-평가)에 있다.

## 5. 결과 정리 / 보고 (Report)

영역별 집계 예:

| 영역 | 항목 수 | 충족 | 부분 충족 | 미충족 | 예외 승인 | 해당 없음 | 확인 불가 |
|------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| A. 조직 구조와 계정 | | | | | | | |
| B. 신원과 접근 | | | | | | | |
| … | | | | | | | |

발견사항 기록 예:

| 항목 | 기록할 내용 |
|------|-----------|
| ID와 항목 | 예: B-3 장기 자격 증명 |
| 기준 | 통과 기준과 근거 통제 |
| 사실 | 확인한 내용, 대상 범위(계정·지역·자원 수) |
| 증거 | 증거 파일·수집 시점(날짜·시각)·수집 방법·증거 종류 |
| 예외 | 승인자·사유·보완 통제·만료일 |
| 차이와 영향 | 기준과의 차이, 관련 공격 기법과 영향 |
| 책임 주체 | 고객·공동(사업자 쪽 원인이면 보증 자료·계약 확인 대상으로 표시) |
| 권고 | 시정 방법, 대체 통제 |
| 담당·기한 | 시정 담당자와 기한 |

- 집계 수치는 범위와 함께 보고한다. 일부 계정만 점검한 충족률은 전체 상태를 뜻하지 않는다.
- 발견사항의 위험 등급(Risk Rating), 보고 대상별 정리, 시정 추적(Remediation Tracking)은 [Cloud Assessment Report](cloud-assessment-report.md)에서 다룬다.

점검 증거의 품질:

| 확인 대상 | 좋은 증거 | 약한 증거 |
|----------|----------|----------|
| 설정 항목 | 수집 시점·범위가 적힌 설정 내보내기, 점검 도구 결과와 원본 대조 | 화면 캡처 한 장 |
| 절차 항목 | 절차 문서와 실제 수행 기록 표본 | 절차 문서만 |
| 예외 | 승인·보완 통제·만료일이 있는 예외 기록 | 담당자 설명 |
| 범위 | 점검한 계정·지역 목록과 빠진 대상 | "전 계정 점검" |
| 확인 불가 | 사유와 다음 확인 계획 | 표시 없음 |

## 관련 문서

- 이전: [Cloud Risk Assessment](cloud-risk-assessment.md)
- 다음: [Cloud Penetration Testing](cloud-penetration-testing.md)
- 설정 기준선: [Cloud Secure Configuration](../posture-compliance/cloud-secure-configuration.md)
- 지속 점검: [CSPM & Continuous Compliance](../posture-compliance/cspm-continuous-compliance.md)
- 통제 평가 일반: [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)
- 로드맵: [Cloud Security Assessment](README.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| CSA CCM 4.1 | 항목과 클라우드 통제 영역의 대응 |
| CIS Benchmarks, CIS Controls | 세부 설정 기준과 보호 조치 우선순위 |
| *NIST SP 800-53A Rev. 5* | 통제 평가 방법 |
| MITRE ATT&CK | 관련 공격 기법 |

- 점검 영역, 항목, 통과 기준, 증거, 방식 구분, 점검 절차, 판정 값, 집계·기록 양식, 증거 품질 표는 위 자료와 이 지식베이스의 앞선 문서를 바탕으로 재구성한 것이다. 외부 기준의 항목을 그대로 옮기지 않았다.
