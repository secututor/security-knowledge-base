# Domain 5. Cloud Security Operations

> 약어: ISC2=정보보호 전문 자격을 운영하는 국제 비영리 기관, CCSP=Certified Cloud Security Professional

ISC2 CCSP 시험 Domain 5의 목표를 빠짐없이 나열하고, 목표마다 그 내용을 다루는 지식베이스 문서를 연결한다. 출제 비중은 17%다.
세부 목표 번호(N.M.K)는 공식 Outline이 글머리표로 나열한 항목에 이 지식베이스가 순서대로 붙인 편의 번호다.

> 지금은 목표 목록과 관련 문서 연결까지 정리되어 있다. 도메인 지도, 목표별 설명, 다른 도메인과의 연결은 작성 예정이다.

---

## 1. 도메인 지도

작성 예정.

## 2. 목표별 내용

### 5.1 Build and implement physical and logical infrastructure for cloud environment

관련 문서: [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md), [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md), [Key Management (키 관리)](../../security-fundamentals/cryptography/key-management.md), [Secure by Design](../../security-fundamentals/security-architecture/secure-by-design.md), [Cloud Native Security (클라우드 네이티브 보안)](../../cloud-security/cloud-native/README.md)

- 5.1.1 Hardware specific security configuration requirements (e.g., Hardware Security Module (HSM) and Trusted Platform Module (TPM)) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.1.2 Secure by default → [Cloud Secure Configuration 3.1 안전한 기본 설정](../../cloud-security/posture-compliance/cloud-secure-configuration.md#31-안전한-기본-설정), [Secure by Design 3.1 기본 보안 설정](../../security-fundamentals/security-architecture/secure-by-design.md#31-기본-보안-설정)
- 5.1.3 Installation and configuration of management plane tools → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)
- 5.1.4 Virtual hardware specific security configuration requirements (e.g., network, storage, memory, Central Processing Unit (CPU), Hypervisor type 1 and 2) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.1.5 Installation of guest Operating System (OS) virtualization toolsets → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)

### 5.2 Operate and maintain physical and logical infrastructure for cloud environment

관련 문서: [Network Segmentation (네트워크 분리)](../../security-fundamentals/security-architecture/network-segmentation.md), [PAM (특권 접근 관리)](../../security-fundamentals/access-control/pam.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [Network Security (네트워크 보안)](../../security-fundamentals/network-security/README.md), [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md), [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md), [Network Monitoring & Operations](../../security-fundamentals/network-security/network-monitoring-operations.md), [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md), [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)

- 5.2.1 Access controls for local and remote access (e.g., Remote Desktop Protocol (RDP), secure terminal access, Secure Shell (SSH), console-based access mechanisms, jumpboxes, virtual client, Single Sign-On (SSO)) → [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md)
- 5.2.2 Secure network configuration (e.g., Virtual Local Area Networks (VLAN), Transport Layer Security (TLS), Dynamic Host Configuration Protocol (DHCP), Domain Name System Security Extensions (DNSSEC), Virtual Private Network (VPN)) → [Cloud Network Architecture 3.6 DHCP 옵션과 DNS](../../cloud-security/network-security/cloud-network-architecture.md#36-dhcp-옵션과-dns), [3.7 사업자 VPN과 전용 회선](../../cloud-security/network-security/cloud-network-architecture.md#37-사업자-vpn과-전용-회선), [3.3 라우팅과 경로 통제](../../cloud-security/network-security/cloud-network-architecture.md#33-라우팅과-경로-통제)
- 5.2.3 Network security controls (e.g., firewalls, Intrusion Detection Systems (IDS), Intrusion Prevention Systems (IPS), honeypots, vulnerability assessments, network security groups, bastion host, segmentation) → [Cloud Network Controls 3.1 보안 그룹과 네트워크 ACL](../../cloud-security/network-security/cloud-network-controls.md#31-보안-그룹과-네트워크-acl), [3.2 클라우드 방화벽과 인라인 검사](../../cloud-security/network-security/cloud-network-controls.md#32-클라우드-방화벽과-인라인-검사), [3.5 점프 서버와 관리 접근 경로](../../cloud-security/network-security/cloud-network-controls.md#35-점프-서버와-관리-접근-경로), [3.10 DDoS 방어](../../cloud-security/network-security/cloud-network-controls.md#310-ddos-방어)
- 5.2.4 Operating System (OS) hardening through the application of baselines, monitoring and remediation (e.g., Windows, Linux, VMware) → [Cloud Secure Configuration 3.3 운영체제·호스트 강화 기준선](../../cloud-security/posture-compliance/cloud-secure-configuration.md#33-운영체제호스트-강화-기준선)
- 5.2.5 Patch management
- 5.2.6 Availability of clustered hosts (e.g., distributed resource scheduling, dynamic optimization, storage clusters, maintenance mode, High Availability (HA)) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.7 Availability of guest Operating System (OS) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.8 Performance and capacity monitoring (e.g., network, compute, storage, response time) → [Cloud Logging & Monitoring 3.7 성능·용량 감시](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md#37-성능용량-감시)
- 5.2.9 Hardware monitoring (e.g., disk, Central Processing Unit (CPU), fan speed, temperature) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.10 Configuration of host and guest Operating System (OS) backup and restore functions → [Cloud Backup, Archive & Retention 3.1 백업 대상과 방식](../../cloud-security/data-protection/cloud-backup-archive-retention.md#31-백업-대상과-방식)
- 5.2.11 Management plane (e.g., scheduling, orchestration, maintenance) → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)

### 5.3 Implement operational controls and standards (e.g., National Institute Of Standards And Technology (NIST), International Organization For Standardization (ISO), Health Insurance Portability and Accountability Act (HIPPA), Control Objectives For Information And Related Technology (COBIT), Center For Internet Security (CIS) Controls, Comittee Of Sponsoring Organizations (COSO), Information Technology Infrastructure Library (ITIL) International Organization For Standardization/International Electrotechnical Commission (ISO/IEC) 20000-1)

관련 문서: [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), [Cloud Service Management 3.9 운영 통제 프레임워크와의 관계](../../cloud-security/cloud-security-operations/cloud-service-management.md#39-운영-통제-프레임워크와의-관계), [Security Operations Fundamentals](../../security-fundamentals/security-operations/security-operations-fundamentals.md)

- 5.3.1 Change management → [Cloud Service Management 3.1 변경 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#31-변경-관리)
- 5.3.2 Continuity management → [Cloud Service Management 3.6 연속성과 정보보안 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#36-연속성과-정보보안-관리)
- 5.3.3 Information security management → [Cloud Service Management 3.6 연속성과 정보보안 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#36-연속성과-정보보안-관리)
- 5.3.4 Continual service improvement management → [Cloud Service Management 3.7 지속 개선](../../cloud-security/cloud-security-operations/cloud-service-management.md#37-지속-개선)
- 5.3.5 Incident management → [Cloud Incident Response](../../cloud-security/cloud-security-operations/cloud-incident-response.md), [Cloud Service Management 3.4 사고와 문제 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#34-사고와-문제-관리)
- 5.3.6 Problem management → [Cloud Service Management 3.4 사고와 문제 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#34-사고와-문제-관리)
- 5.3.7 Release management → [Cloud Service Management 3.2 릴리스와 배포 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#32-릴리스와-배포-관리)
- 5.3.8 Deployment management → [Cloud Service Management 3.2 릴리스와 배포 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#32-릴리스와-배포-관리)
- 5.3.9 Configuration Management (CM) → [Cloud Service Management 3.3 구성 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#33-구성-관리)
- 5.3.10 Service-level management → [Cloud Service Management 3.5 서비스 수준·가용성·용량 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#35-서비스-수준가용성용량-관리)
- 5.3.11 Availability management → [Cloud Service Management 3.5 서비스 수준·가용성·용량 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#35-서비스-수준가용성용량-관리)
- 5.3.12 Capacity management → [Cloud Service Management 3.5 서비스 수준·가용성·용량 관리](../../cloud-security/cloud-security-operations/cloud-service-management.md#35-서비스-수준가용성용량-관리)

### 5.4 Support digital forensics

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 5.4.1 Forensic data collection methodologies → [Cloud Forensics 3.2 수집 방법과 증거 유형별 한계](../../cloud-security/cloud-security-operations/cloud-forensics.md#32-수집-방법과-증거-유형별-한계), [2.3 서비스 모델별 수집 범위](../../cloud-security/cloud-security-operations/cloud-forensics.md#23-서비스-모델별-수집-범위)
- 5.4.2 Evidence management → [Cloud Forensics 3.4 증거 관리와 관리 연속성](../../cloud-security/cloud-security-operations/cloud-forensics.md#34-증거-관리와-관리-연속성)
- 5.4.3 Collecting, acquiring, and preserving digital evidence → [Cloud Forensics 3.3 수집 순서와 시간 재구성](../../cloud-security/cloud-security-operations/cloud-forensics.md#33-수집-순서와-시간-재구성), [3.1 포렌식 준비도](../../cloud-security/cloud-security-operations/cloud-forensics.md#31-포렌식-준비도)

### 5.5 Manage communication with relevant parties

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md)

- 5.5.1 Vendors → [Cloud Incident Response 3.7 관련자 소통](../../cloud-security/cloud-security-operations/cloud-incident-response.md#37-관련자-소통)
- 5.5.2 Customers → [Cloud Incident Response 3.7 관련자 소통](../../cloud-security/cloud-security-operations/cloud-incident-response.md#37-관련자-소통)
- 5.5.3 Partners → [Cloud Incident Response 3.7 관련자 소통](../../cloud-security/cloud-security-operations/cloud-incident-response.md#37-관련자-소통)
- 5.5.4 Regulators → [Cloud Incident Response 3.7 관련자 소통](../../cloud-security/cloud-security-operations/cloud-incident-response.md#37-관련자-소통)
- 5.5.5 Other stakeholders → [Cloud Incident Response 3.7 관련자 소통](../../cloud-security/cloud-security-operations/cloud-incident-response.md#37-관련자-소통)

### 5.6 Manage security operations

관련 문서: [Security Operations (보안 운영)](../../security-fundamentals/security-operations/README.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md), [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Network Monitoring & Operations](../../security-fundamentals/network-security/network-monitoring-operations.md), [Cloud Security Operations (클라우드 보안 운영)](../../cloud-security/cloud-security-operations/README.md)

- 5.6.1 Security Operations Center (SOC) → [Cloud Threat Detection 3.8 SOC와 클라우드 경보의 처리](../../cloud-security/cloud-security-operations/cloud-threat-detection.md#38-soc와-클라우드-경보의-처리)
- 5.6.2 Intelligent monitoring of security controls (e.g., firewalls, Intrusion Detection Systems (IDS), Intrusion Prevention Systems (IPS), honeypots, network security groups, Artificial Intelligence (AI)) → [Cloud Threat Detection 3.5 보안 통제의 상태와 경보 감시](../../cloud-security/cloud-security-operations/cloud-threat-detection.md#35-보안-통제의-상태와-경보-감시), [3.6 기계 학습·AI 기반 탐지의 쓰임과 한계](../../cloud-security/cloud-security-operations/cloud-threat-detection.md#36-기계-학습ai-기반-탐지의-쓰임과-한계)
- 5.6.3 Log capture and analysis (e.g., Security Information and Event Management (SIEM), log management, threat intelligence) → [Cloud Logging & Monitoring](../../cloud-security/cloud-security-operations/cloud-logging-monitoring.md), [Cloud Threat Detection 3.7 SIEM·위협 인텔리전스 연동](../../cloud-security/cloud-security-operations/cloud-threat-detection.md#37-siem위협-인텔리전스-연동)
- 5.6.4 Incident Response (IR) → [Cloud Incident Response](../../cloud-security/cloud-security-operations/cloud-incident-response.md)
- 5.6.5 Vulnerability assessments → [CSPM & Continuous Compliance 3.3 워크로드 취약점 평가](../../cloud-security/posture-compliance/cspm-continuous-compliance.md#33-워크로드-취약점-평가), [3.4 발견사항의 우선순위](../../cloud-security/posture-compliance/cspm-continuous-compliance.md#34-발견사항의-우선순위)
- 5.6.6 Penetration testing → [Cloud Penetration Testing 3.3 사업자 시험 정책](../../cloud-security/assessment/cloud-penetration-testing.md#33-사업자-시험-정책), [3.4 시험 계획과 교전 규칙](../../cloud-security/assessment/cloud-penetration-testing.md#34-시험-계획과-교전-규칙), [3.5 클라우드 공격 경로 시험](../../cloud-security/assessment/cloud-penetration-testing.md#35-클라우드-공격-경로-시험)

## 3. 다른 도메인과의 연결

작성 예정.

## 4. 커버리지

목표 단위 연결 상태다. "연결"은 지식베이스에 관련 문서가 있다는 뜻이고, "보강 예정"은 일부 내용이 작성 예정 문서로 채워진다는 뜻이다.

| 목표 | 세부 목표 수 | 상태 |
|---|---:|---|
| 5.1 | 5 | 연결 + 보강 예정 |
| 5.2 | 11 | 연결 + 보강 예정 |
| 5.3 | 12 | 연결 |
| 5.4 | 3 | 연결 |
| 5.5 | 5 | 연결 |
| 5.6 | 6 | 연결 |
| 합계 | 42 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
