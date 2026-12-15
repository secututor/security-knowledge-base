# References (참조 자료)

5G Security 문서가 인용하는 표준·가이드라인·논문의 **정의집**이다. 위협 문서의 "관련 표준·자료"와 이슈 카탈로그의 "주요 자료" 열에 쓰이는 자료 약칭(예: NIST CSWP 36A, ENISA 위협 지형(Threat Landscape), CISA·NSA 5G 자료, 논문 P1)이 실제로 무엇인지 여기서 정의한다.

| 자료 묶음 | 약칭 예 | 정의 |
|-----------|---------|------|
| [3GPP / O-RAN Standards](3gpp-standards/README.md) | *TS 33.501*, *TR 33.809*, O-RAN WG11 | 3GPP 규격(TS·TR)과 O-RAN Alliance 규격 |
| [EU Framework (ENISA)](enisa-framework/README.md) | ENISA 위협 지형, ENISA 통제 매트릭스(Security Controls Matrix), ENISA 5G 규격 보안(Security in 5G Specifications), ENISA NFV 보안(NFV Security in 5G) | 유럽연합 사이버보안청의 5G 자료 |
| [US Guidelines (NIST & CISA)](nist-series/README.md) | NIST CSWP 36~36F, CISA·NSA 5G 자료 | 미국 NIST 백서 시리즈와 CISA·NSA 자료 |
| [Research Papers](research-papers/README.md) | 논문 P1~P6, P8, P9 | 위협 조사에 쓰는 학술 논문 |

- 자료 유형을 섞지 않는다. 3GPP TS는 규범 규격(요구 수준 구분), TR은 연구 보고서(Technical Report), O-RAN 규격은 워킹그룹별 요구, ENISA 보고서는 분석·권고, NIST CSWP는 적용·확인 방법, CISA·NSA 자료는 권고·모범 사례, 논문은 연구 결과다.
- 자료 약칭은 [Security Risks 3. 기준 자료](../security-risks/README.md#3-기준-자료)의 표와 같다.
- 자료의 출처 등급은 1차(NIST FIPS·SP, IETF RFC, 3GPP TS) > 2차(ETSI·W3C·ISO) > 3차(OWASP·ENISA) > 제조사 > 블로그 순이다. 같은 내용에서 자료가 다르면 상위 등급을 따른다.
- 원문을 복사하지 않고 한국어로 재구성하며, 원문 요약과 작성자 해설을 구분한다.

## 다른 정의집

5G 문서가 함께 인용하는 일반 표준(TLS·OAuth 2.0 같은 IETF RFC, NIST SP, 약점·공격 분류 체계)은 다른 영역의 정의집에 정의되어 있다.

| 정의집 | 다루는 자료 |
|--------|-------------|
| [Security Fundamentals References](../../security-fundamentals/references/README.md) | NIST SP·FIPS·IETF RFC·ISO/IEC 관리체계 표준, OWASP·MITRE·FIRST·CISA 자료 |
| [Cloud Security References](../../cloud-security/references/README.md) | 클라우드 통제·설정 기준(CSA CCM, CIS Benchmarks), 가상화 지침, 보증 체계·국내 인증 |
| [AI Security References](../../ai-security/references/README.md) | OWASP LLM Top 10·AISVS, MITRE ATLAS, *NIST AI RMF*, *ISO/IEC 42001* |
