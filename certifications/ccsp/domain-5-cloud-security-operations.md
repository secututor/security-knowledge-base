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
- 5.1.2 Secure by default
- 5.1.3 Installation and configuration of management plane tools → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)
- 5.1.4 Virtual hardware specific security configuration requirements (e.g., network, storage, memory, Central Processing Unit (CPU), Hypervisor type 1 and 2) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.1.5 Installation of guest Operating System (OS) virtualization toolsets → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)

### 5.2 Operate and maintain physical and logical infrastructure for cloud environment

관련 문서: [Network Segmentation (네트워크 분리)](../../security-fundamentals/security-architecture/network-segmentation.md), [PAM (특권 접근 관리)](../../security-fundamentals/access-control/pam.md), [Vulnerability & Patch Management](../../security-fundamentals/security-operations/vulnerability-patch-management.md), [Resilience & Recovery (복원력과 복구)](../../security-fundamentals/security-architecture/resilience-recovery.md), [Network Security (네트워크 보안)](../../security-fundamentals/network-security/README.md), [Secure Communication Channels](../../security-fundamentals/network-security/secure-communication-channels.md), [Network Virtualization & Edge](../../security-fundamentals/network-security/network-virtualization-edge.md), [Network Monitoring & Operations](../../security-fundamentals/network-security/network-monitoring-operations.md), [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md), [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)

- 5.2.1 Access controls for local and remote access (e.g., Remote Desktop Protocol (RDP), secure terminal access, Secure Shell (SSH), console-based access mechanisms, jumpboxes, virtual client, Single Sign-On (SSO)) → [Cloud Privileged Access](../../cloud-security/iam/cloud-privileged-access.md)
- 5.2.2 Secure network configuration (e.g., Virtual Local Area Networks (VLAN), Transport Layer Security (TLS), Dynamic Host Configuration Protocol (DHCP), Domain Name System Security Extensions (DNSSEC), Virtual Private Network (VPN))
- 5.2.3 Network security controls (e.g., firewalls, Intrusion Detection Systems (IDS), Intrusion Prevention Systems (IPS), honeypots, vulnerability assessments, network security groups, bastion host, segmentation)
- 5.2.4 Operating System (OS) hardening through the application of baselines, monitoring and remediation (e.g., Windows, Linux, VMware)
- 5.2.5 Patch management
- 5.2.6 Availability of clustered hosts (e.g., distributed resource scheduling, dynamic optimization, storage clusters, maintenance mode, High Availability (HA)) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.7 Availability of guest Operating System (OS) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.8 Performance and capacity monitoring (e.g., network, compute, storage, response time)
- 5.2.9 Hardware monitoring (e.g., disk, Central Processing Unit (CPU), fan speed, temperature) → [Virtualization Security](../../cloud-security/fundamentals/virtualization-security.md)
- 5.2.10 Configuration of host and guest Operating System (OS) backup and restore functions
- 5.2.11 Management plane (e.g., scheduling, orchestration, maintenance) → [Management Plane Security](../../cloud-security/fundamentals/management-plane-security.md)

### 5.3 Implement operational controls and standards (e.g., National Institute Of Standards And Technology (NIST), International Organization For Standardization (ISO), Health Insurance Portability and Accountability Act (HIPPA), Control Objectives For Information And Related Technology (COBIT), Center For Internet Security (CIS) Controls, Comittee Of Sponsoring Organizations (COSO), Information Technology Infrastructure Library (ITIL) International Organization For Standardization/International Electrotechnical Commission (ISO/IEC) 20000-1)

관련 문서: [Control Frameworks](../../security-fundamentals/governance-risk-compliance/control-frameworks.md), [Security Operations Fundamentals](../../security-fundamentals/security-operations/security-operations-fundamentals.md)

- 5.3.1 Change management
- 5.3.2 Continuity management
- 5.3.3 Information security management
- 5.3.4 Continual service improvement management
- 5.3.5 Incident management
- 5.3.6 Problem management
- 5.3.7 Release management
- 5.3.8 Deployment management
- 5.3.9 Configuration Management (CM)
- 5.3.10 Service-level management
- 5.3.11 Availability management
- 5.3.12 Capacity management

### 5.4 Support digital forensics

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md)

- 5.4.1 Forensic data collection methodologies
- 5.4.2 Evidence management
- 5.4.3 Collecting, acquiring, and preserving digital evidence

### 5.5 Manage communication with relevant parties

관련 문서: [Incident Response](../../security-fundamentals/security-operations/incident-response.md), [Personnel & Third-Party Security](../../security-fundamentals/governance-risk-compliance/personnel-third-party-security.md)

- 5.5.1 Vendors
- 5.5.2 Customers
- 5.5.3 Partners
- 5.5.4 Regulators
- 5.5.5 Other stakeholders

### 5.6 Manage security operations

관련 문서: [Security Operations (보안 운영)](../../security-fundamentals/security-operations/README.md), [SIEM & Security Data Pipeline](../../security-fundamentals/security-operations/siem-data-pipeline.md), [Threat Intelligence](../../security-fundamentals/security-operations/threat-intelligence.md), [Security Testing](../../security-fundamentals/secure-development/security-testing.md), [Network Monitoring & Operations](../../security-fundamentals/network-security/network-monitoring-operations.md), [Cloud Security Operations (클라우드 보안 운영)](../../cloud-security/cloud-security-operations/README.md) (작성 예정)

- 5.6.1 Security Operations Center (SOC)
- 5.6.2 Intelligent monitoring of security controls (e.g., firewalls, Intrusion Detection Systems (IDS), Intrusion Prevention Systems (IPS), honeypots, network security groups, Artificial Intelligence (AI))
- 5.6.3 Log capture and analysis (e.g., Security Information and Event Management (SIEM), log management, threat intelligence)
- 5.6.4 Incident Response (IR)
- 5.6.5 Vulnerability assessments
- 5.6.6 Penetration testing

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
| 5.6 | 6 | 연결 + 보강 예정 |
| 합계 | 42 | |

## 관련 문서

- [CCSP](README.md) — 도메인 목록과 맵 읽는 법

## 출처

- ISC2, CCSP Certification Exam Outline — 목표 번호와 영문 명칭. 문서 연결은 이 지식베이스가 직접 작성했다.
