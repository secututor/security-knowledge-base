# 커리큘럼 (CURRICULUM)

앞으로 쓸 문서의 순서, 파일명, 범위를 정리한다. 진행 기록과 검증 근거는 `ai/PROGRESS.md`, 작업 교훈은 `ai/LESSONS.md`에 둔다.
문서를 끝낼 때마다 이 파일의 상태 표기를 갱신한다.

상태: ✅ 작성·검증 완료 / 🟡 README 큰그림만 있음 / ⬜ 미착수(스텁 README만)

---

## 0. 진행 원칙

- 영역 순서: **Security Fundamentals 먼저** (다른 영역이 교차 참조하는 공통 원본). 이후 5G·Cloud·AI는 사용자와 정한다.
- 하위영역마다: README 큰그림 → 외부 검증 반영 → 01부터 순서대로 1건씩 작성 → 문서마다 외부 검증 반영.
- 커밋·푸시는 사용자 지시 시에만. 관례상 하위영역 단위로 `docs(...)` 커밋 + `ai:` 진행 기록 커밋을 나눈다.
- 하위영역 README의 "2. 문서 목록" 표가 범위의 기준이다. 문서를 쓰다 범위가 바뀌면 README 표도 함께 고친다.

## 1. Security Fundamentals (`security-fundamentals/`)

| 코드 | 하위영역 | 상태 | 문서 |
|:---:|---|:---:|:---:|
| 01 | Cryptography | ✅ | 9/9 |
| 02 | PKI & Identity | ✅ | 12/12 |
| 03 | Access Control | ✅ | 10/10 |
| 04 | Threat Modeling | ✅ | 8/8 |
| 05 | **Security Architecture** ← 현재 | 🟡 | 0/8 |
| 06 | Secure Development | ⬜ | — |
| 07 | Security Operations | ⬜ | — |
| 08 | Web & Application Security | ⬜ | — |
| — | References (경량 정의집) | ⬜ | — |

### 05 Security Architecture (`security-architecture/`)

| 순서 | 파일명 | 범위 (README 문서 목록 기준) | 과정 | 상태 |
|:---:|---|---|:---:|:---:|
| 01 | `security-architecture-fundamentals.md` | 정의와 역할, 설계 원칙의 현대적 해석, 신뢰 경계와 보안 영역, 아키텍처 산출물 | 핵심 | ⬜ |
| 02 | `defense-in-depth.md` | 계층별 통제(신원·기기·네트워크·애플리케이션·데이터), 통제 종류의 다양성, 단일 실패 지점 제거 | 핵심 | ⬜ |
| 03 | `zero-trust.md` | *SP 800-207* 원칙·논리 구성요소, 배치 모델, 성숙도 모델, 단계적 전환 | 핵심 | ⬜ |
| 04 | `network-segmentation.md` | 영역 분리, DMZ, 마이크로 세그멘테이션, East-West 통제, 관리망 분리 | 핵심 | ⬜ |
| 05 | `secure-by-design.md` | 기본 보안 설정, 공격 표면 축소, CISA Secure by Design 원칙, 제조사 책임 | 핵심 | ⬜ |
| 06 | `identity-centric-architecture.md` | 신원을 경계로 삼는 설계, SSO·조건부 접근, 지속적 접근 평가, 기기 신뢰 | 확장 | ⬜ |
| 07 | `resilience-recovery.md` | 가용성 설계, 백업·복구와 격리, 랜섬웨어 대비, 장애 시 안전한 동작, 사이버 복원력 | 확장 | ⬜ |
| 08 | `security-architecture-in-practice.md` | Web·Cloud·5G·AI 아키텍처 패턴, 참조 아키텍처, 아키텍처 리뷰 방법 | 확장 | ⬜ |

문서별 메모:
- 03: *SP 800-207A*는 정식 제목(Multi-Cloud 포함)으로 인용. CISA ZTMM 2.0.
- 04: *SP 800-41 Rev. 1*은 오래된 Final로 언급(최신 지침처럼 쓰지 않음).
- 07: *SP 800-34 Rev. 1*은 오래된 Final로 언급. *SP 800-160 Vol. 2 Rev. 1*(사이버 복원력).
- 01·02: 설계 원칙은 README 표의 출처 구분(Saltzer·Schroeder / 일반 원칙 / 복원력 공학)을 따른다. Fail-safe Defaults ≠ Secure by Default.
- 06: PKI & Identity(인증·세션)·Access Control(인가)과 중복 서술하지 않고 링크한다.

### 06~08, References — README 큰그림 작성 시 파일명 확정

| 하위영역 | 다룰 범위 (상위 README 기준) | 주요 기준 |
|---|---|---|
| 06 Secure Development | SSDLC, Secure Coding, SAST/DAST/SCA | *SP 800-218* (SSDF), OWASP SAMM·ASVS |
| 07 Security Operations | 로깅·SIEM·탐지·IR **공통 개념** (영역 특화는 각 영역) | *SP 800-61 Rev. 3*, *SP 800-92*, MITRE ATT&CK |
| 08 Web & Application Security | HTTP·Web·API 보안, `owasp/top-10`, `owasp/api-security-top-10` | OWASP Top 10:2025, API Security Top 10 2023 |
| References | NIST SP·FIPS·OWASP 등 공통 표준 정의집 | 각 하위영역 "기준 표준" 표에서 모음 |

(주요 기준 열은 후보다. README 작성 시 외부 검증으로 확정한다.)

### 완료 하위영역 파일 (교차 링크용)

- Cryptography: cryptography-overview, symmetric-encryption, hashing-mac, asymmetric-encryption, digital-signature, key-exchange, key-management, tls-overview, cryptography-in-practice
- PKI & Identity: identity-fundamentals, authentication-methods, fido2-webauthn-passkey, pki-certificates, oauth2-oidc, token-security, federation-sso, enterprise-identity, workload-identity, session-token-lifecycle, identity-attacks, digital-credentials
- Access Control: access-control-fundamentals, dac-mac, rbac, abac-pbac, rebac, policy-engines, least-privilege, pam, authorization-attacks, access-control-in-practice
- Threat Modeling: threat-modeling-fundamentals, stride, attack-trees, threat-modeling-methodologies, risk-assessment, risk-scoring, risk-treatment, threat-modeling-in-practice

## 2. 5G Security (`5g-security/`)

- 상태: 위협 문서 3/100 완성, 97개 스텁(제목+개요 한 줄+참조 코드). Fundamentals 1건(5G Key Hierarchy).
- 원천: `subject/subject-list.md` (참조 코드), `subject/5G_Security.md`. 템플릿: 10항목 위협 템플릿.
- 완성 샘플: `01-01-SUPI_Exposure.md`, `01-05-False_Base_Station.md`, `02-01-5G-AKA_Attack_Surface.md`.
- 순서: 미정 (Security Fundamentals 완료 후 사용자와 결정).

## 3. Cloud Security (`cloud-security/`) — ⬜

로드맵(README 5. 콘텐츠 로드맵): Fundamentals → References → IAM → Cloud Native → Cloud Security Operations → Posture & Compliance → Assessment → Network / Data Protection 심화.

## 4. AI Security (`ai-security/`) — ⬜

로드맵(README 5. 콘텐츠 로드맵): Phase 1 Fundamentals → 2 LLM Security(OWASP LLM Top 10 2026) → 3 AI Security Assessment(AISVS 1.01) → 4 AI Governance & Risk → 5 ML Security & AI Infrastructure → 6 Telecom AI Security.

## 5. 정리·결정 대기 (영역 공통)

| 항목 | 상태 |
|---|---|
| `security-fundamentals/README.md` "3. 콘텐츠 로드맵"이 Security Architecture(4)·Threat Modeling(5) 순서로 남아 있음 (실제 진행은 코드 순서 04 TM → 05 SA) | 수정 여부 결정 필요 |
| 같은 페이지 앵커 ~23개를 GitBook `#id-…` 형식으로 바꿀지 (GitHub에선 동작 안 함) | 사용자 결정 대기 |
| Mermaid 스타일 옵션(1/2/3) | 사용자 결정 대기 |
| `ai-security/README.md`, `ai-security/references/README.md`의 "확인 예정" 4곳 (kb_check ERROR) | 해당 영역 작업 시 정리 |
| `cryptography/tls-overview.md` 굵게 처리된 *SP 800-52* 이탤릭 누락 (kb_check WARN) | 소규모 수정 |
| GitBook 자동 커밋 `81793ac` author PII — 이력 재작성·force push 필요 | 별도 승인 전 보류 |
| `git config credential.username secututor` | 사용자 실행 필요 |
| Access Control·Threat Modeling·Security Architecture 다이어그램의 GitBook 라이트/다크 표시 | 사용자 확인 필요 |
