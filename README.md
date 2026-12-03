# Security Knowledge Base

보안 지식을 체계적으로 정리한 지식베이스입니다.
일반 보안 기초(암호·PKI·Zero Trust·OWASP 등)와 5G 네트워크 보안을 함께 다루며,
3GPP/O-RAN 표준, 글로벌 보안 가이드라인(EU ENISA, US NIST·CISA·NSA), 연구 논문을
한국어로 **연결·재구성**하여, 위협을 이해하고 대응하는 데 필요한 배경까지 함께 제공합니다.

## 구성

- **[Security Fundamentals](security-fundamentals/README.md)** — 5G에 국한되지 않는 일반 보안 기초 (암호, PKI, Zero Trust, 위협 모델링(Threat Modeling) 등)
  - **[Web & Application Security](security-fundamentals/web-app-security/README.md)** — 웹·API 보안 (OWASP Top 10, API Security Top 10 등)
- **[5G Security](5g-security/README.md)** — 5G 보안 영역(Security Zone)
  - **[Fundamentals](5g-security/fundamentals/README.md)** — 5G 보안 개념/원리 (키 계층, SUCI, NAS/RRC 등)
  - **[Security Risks](5g-security/security-risks/README.md)** — 위협/취약점(Vulnerability) 카탈로그 (UE·인증·RAN·코어·SBA·슬라이싱·NFV·O-RAN·V2X 등)
  - **[References](5g-security/references/README.md)** — 표준·기관 가이드라인·논문 정의 (3GPP/O-RAN, ENISA, NIST·CISA, Papers)
- **[Cloud Security](cloud-security/README.md)** — 클라우드 보안 (클라우드 네이티브, IAM, 데이터 보호)
- **[AI Security](ai-security/README.md)** — AI 보안 (LLM 보안, ML 보안, AI 거버넌스)

## 특징

- 각 위협 문서는 **개요 → 공격 대상 → 취약점 → 공격 시나리오 → 영향 → 대응 방안**과
  3GPP·ENISA·NIST·CISA·논문의 서로 다른 관점을 연결해 해설합니다.
- 다이어그램은 Mermaid/SVG로 직접 작성하며, 외부 자료는 그대로 복사하지 않고 재구성합니다.
- 왼쪽 사이드바(목차)에서 영역 → 하위 영역 → 카테고리 → 개별 문서 순으로 탐색할 수 있습니다.

## 참고

- 본 문서는 외부 공개 자료를 기반으로 재구성한 것이며, 인용한 내용에는 출처를 표기합니다.
- 특정 기관의 공식 입장이 아니라, 여러 출처를 연결한 학습·참조용 정리입니다.
