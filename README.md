# Security Knowledge Base

> 약어: NIST=미국 국립표준기술연구소, IETF=인터넷 표준화 기구, ISO/IEC=국제표준화기구/국제전기기술위원회, 3GPP=3세대 이동통신 표준화 기구, OWASP=Open Worldwide Application Security Project, CSA=Cloud Security Alliance, ENISA=유럽연합 사이버보안청, CISA=미국 사이버보안·인프라보안청, PQC=양자내성 암호(Post-Quantum Cryptography)

보안 지식을 영역별로 정리한 한국어 지식베이스입니다.
모든 영역의 바탕이 되는 일반 보안 기초 위에 클라우드·AI·양자 전환(PQC)·5G 보안을 쌓고,
NIST·IETF·ISO/IEC·3GPP 같은 표준과 OWASP·CSA·ENISA 등의 지침, 연구 논문을 **연결·재구성**해
개념이 왜 필요한지, 어떻게 동작하는지, 실제로 어디서 깨지고 어떻게 점검하는지까지 설명합니다.

## 구성

- **[Security Fundamentals](security-fundamentals/README.md)** — 모든 영역의 공통 지식 (암호, PKI·신원(Identity), 접근 통제(Access Control), 위협 모델링(Threat Modeling), 보안 아키텍처, 개발·운영 보안, 거버넌스·위험·컴플라이언스, 네트워크·물리 보안 등)
  - **[Web & Application Security](security-fundamentals/web-app-security/README.md)** — 웹·API 보안 (OWASP Top 10, API Security Top 10 등)
- **[Cloud Security](cloud-security/README.md)** — 클라우드 보안 (공동 책임 모델(Shared Responsibility Model), IAM, 클라우드 네이티브, 데이터·네트워크 보호, 태세·컴플라이언스, 운영)
- **[AI Security](ai-security/README.md)** — AI 보안 (LLM 보안, ML 보안, AI 거버넌스)
- **[PQC Security](pqc-security/README.md)** — 양자 전환 보안 (양자 위협과 시점 판단, 표준·정책, 프로토콜·PKI 적용, 전환 실무, 영역별 적용, 준비도 점검)
- **[5G Security](5g-security/README.md)** — 5G 이동통신망 보안 (3GPP 표준·ENISA·NIST·CISA·논문 교차 정리)
  - **[Fundamentals](5g-security/fundamentals/README.md)** — 5G 보안 개념/원리 (키 계층(Key Hierarchy), SUCI, NAS/RRC 등)
  - **[Security Risks](5g-security/security-risks/README.md)** — 위협/취약점(Vulnerability) 카탈로그 (UE·인증·RAN·코어·SBA·슬라이싱·NFV·O-RAN·V2X 등)
  - **[References](5g-security/references/README.md)** — 표준·기관 가이드라인·논문 정의 (3GPP/O-RAN, ENISA, NIST·CISA, Papers)

## 특징

- 개념 문서는 일반 IT 실무자를 위한 본문과, 보안 컨설턴트·점검자를 위한 "심화" 절로 나뉩니다.
- 위협 문서는 **개요 → 공격 대상 → 취약점 → 공격 시나리오 → 영향 → 대응 방안** 순서로 쓰고,
  여러 기관·표준의 서로 다른 관점을 연결해 해설합니다.
- 일반 개념은 Security Fundamentals에 한 번 쓰고, 각 영역 문서는 그 개념이 해당 영역에서 어떻게 달라지는지를 다룹니다.
- 다이어그램은 Mermaid/SVG로 직접 작성하며, 외부 자료는 그대로 복사하지 않고 재구성합니다.
- 왼쪽 사이드바(목차)에서 영역 → 하위 영역 → 카테고리 → 개별 문서 순으로 탐색할 수 있습니다.

## 참고

- 본 문서는 외부 공개 자료를 기반으로 재구성한 것이며, 인용한 내용에는 출처를 표기합니다.
- 특정 기관의 공식 입장이 아니라, 여러 출처를 연결한 학습·참조용 정리입니다.
