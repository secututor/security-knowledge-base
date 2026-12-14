---
name: kb-write-doc
description: Security Knowledge Base 하위영역 README 큰그림, 서브페이지 문서 1건, 또는 자격증 도메인 페이지 1건을 작성하고 README·SUMMARY·교차 링크를 연결한 뒤 외부 검증 요청문을 만든다. "다음 진행", "다음 문서", "큰그림 작성" 요청 시 사용
---
# 문서 작성 (kb-write-doc)

대상(비어 있으면 `ai/CURRICULUM.md`의 "← 현재" 하위영역에서 다음 ⬜ 문서):

$ARGUMENTS

규칙은 `.kiro/steering/`(rules-authoring·rules-diagrams·rules-privacy·rules-git)이 기준이다. 이 스킬은 **절차**만 정한다.
steering은 상시 요약이고, 세부 규칙 원문은 이 스킬의 `references/`에 있다: `references/structure-templates.md`(구조·파일명·템플릿·SUMMARY), `references/style-sources.md`(스타일·출처), `references/diagrams.md`(그림). 문서를 쓰기 전에 앞의 두 파일을, 그림을 그리기 전에 diagrams.md를 읽는다.
규칙과 이 스킬이 다르면 steering을 따른다.

## 0. 먼저 읽기

1. `ai/ROADMAP.md` — 현재 단계와 방향 (새 하위영역·영역을 시작할 때). `ai/CURRICULUM.md` — 다음 문서, 파일명, 범위, 문서별 메모
2. `ai/LESSONS.md` — 검증에서 반복 지적된 표현을 처음부터 피한다
3. `ai/PROGRESS.md`의 해당 하위영역 절 — 이미 확정된 사실·검증값
4. 대상 하위영역 `README.md` — 2. 문서 목록 표(범위 경계), 3. 기준 표준, 4. 범위 경계
5. 같은 하위영역의 완성 문서 1건 — 형식 샘플 (헤딩, 약어 줄, 관련 문서·출처 형식)

## A. 하위영역 README 큰그림 (새 하위영역 시작 시)

1. 구성: 제목 + `> 약어:` 줄 + 도입 2~3문장 → `## 1. {하위영역} 지도` → `## 2. 문서 목록` → `## 3. 기준 표준` → `## 4. 범위 경계` → `## 5. 연결`.
2. 문서 목록 표: `| 순서 | 문서 | 핵심 내용 | 과정 |`. 미작성 문서는 링크 없이 `이름 (작성 예정)` 평문. 핵심/확장 과정 구분, 의존 관계 Mermaid + 텍스트 설명, 권장 학습 우선순위.
3. 기준 표준 표는 번호·명칭·지위(Final/Draft)만 쓴다(메타데이터 최소화).
4. `SUMMARY.md`에는 README 항목만 추가한다(서브페이지는 작성될 때 추가).
5. 다른 문서에 이 README를 가리키는 링크 + "(작성 예정)"이 있으면 제거한다 → 아래 C-3 방법.
6. `ai/CURRICULUM.md`에 파일명·범위 표를 확정해 적는다.
7. 출처(OWASP Top 10 등)별 "지도·색인" 문서나 폴더를 따로 만들지 않는다. 항목 → 문서 대응표는 README 1절에 두고, 출처 정의는 `references/`에 둔다.
   지도 성격의 문서를 계획하면 README 대응표·기존 문서와 중복되는지 먼저 확인한다(`ai/LESSONS.md` 2절).

## B. 서브페이지 1건

1. 템플릿은 문서 성격으로 고른다.
   - 개념 문서: `# 제목` → `> 약어:` 줄 → 도입 → `## 1. 개요 (What)` → `## 2. 배경 / 원리 (Why & How)` → `## 3. 상세 (Details)` → `## 4. 보안 관점 (Security Relevance)` → `## 5. 심화 (Advanced)` → `## 관련 문서` → `## 출처`.
   - 공격 유형 문서(예: Authorization Attacks, Web 03~08): structure-templates.md 3.1 "Security Fundamentals 적용 예" — 1 개요 / 2 공격 대상과 원리 / 3 공격 유형과 시나리오 / 4 영향 / 5 대응 방안(5.1 예방·5.2 탐지·5.3 시험) / 6 심화. 형식 샘플은 `access-control/authorization-attacks.md`.
   - 실무 적용 문서(`*-in-practice.md`): 개념 템플릿. 새 표준 사실을 늘리지 말고 앞선 문서를 Web·Cloud·5G·AI 적용과 점검 방법으로 잇는다. 1. 개요에 "질문 → 문서" 표, 3절에 점검 절차·발견사항 정리 예, 5. 심화에 문서별 핵심 점검 질문 표. 검증은 행·셀 단위로 요청하고 표 본문을 요청문에 붙인다.
   - 5G 위협 문서, 점검 문서는 structure-templates.md의 해당 템플릿을 쓴다.
2. 본문(1~4)은 일반 IT 실무자 수준. 규격 세부·파라미터·표준 체계는 5. 심화로 보내고 본문에서 링크한다.
3. 4. 보안 관점에는 "실수 → 결과 → 대응" 표를 둔다. 5G·Cloud·Web·AI 사용처를 연결한다.
4. 범위는 README 표의 "핵심 내용"을 넘지 않는다. 자격증 범위에서 출발한 하위영역이라도 본문에 자격증 이름을 쓰거나 `certifications/`를 링크하지 않는다(자격증 맵 → 문서의 한 방향 링크). 다른 문서 주제는 서술하지 말고 링크한다.
5. 그림은 Mermaid만, 공통 init 줄을 그대로 복사한다. 그림마다 본문 텍스트 설명을 붙인다.
6. 확신 없는 수치·명칭은 쓰지 않는다. 검증받을 기술 사실은 작성하면서 목록으로 모아 둔다(D 단계).

## B2. 자격증 도메인 페이지 1건 (`certifications/{cert}/domain-N-*.md`)

1. 범위 데이터: `ai/{cert}-outline.tsv`(공식 Exam Outline 현행판 기준). tsv가 현행판과 대조되지 않았으면 먼저 사용자에게 알린다.
2. 구성은 structure-templates.md 3.5. 목표는 `### N.M {영문 목표명}`, 세부 목표는 표 행 `| N.M.K {영문명} | 한 줄 설명 | 관련 문서 |`.
3. 설명은 직접 쓴 한국어 문장만 쓴다. 저장소 밖 개인 공부 자료(강의·교재·노트·문제)는 범위 확인에만 쓰고, 그 구성·표현·내용을 옮기지 않는다(style-sources.md 6.6).
4. 관련 문서는 지식베이스 문서로 링크한다. 없으면 `이름 (작성 예정)` 또는 페이지 안 짧은 설명("이 페이지에서 설명").
5. 커버리지 표를 본문과 맞춘다. 하위영역을 끝낼 때마다 해당 도메인 페이지의 연결·커버리지를 갱신한다.
6. `python .kiro/scripts/kb_check.py certifications` — 누락 번호 0.
7. `certifications/{cert}/README.md`의 도메인 표 상태("목표·문서 연결" / "설명 완료")를 갱신한다.

## C. 연결

1. 하위영역 README 표의 `이름 (작성 예정)` → `[이름](파일.md)`.
2. `SUMMARY.md`에서 하위영역 README 항목 아래 2칸 더 들여 자식 항목 추가(순서 유지, 루트 기준 전체 경로).
3. 저장소 전체에서 이 문서 이름의 "(작성 예정)" 평문을 찾아 링크로 바꾼다:
   `grep_search`로 `{문서 제목} \(작성 예정\)` 검색 → 각 파일 위치 기준 상대경로로 링크.
4. 같은 하위영역에서 앞서 쓴 문서의 "관련 문서" 절에 새 문서 링크가 필요하면 추가한다.
5. 다중 치환은 `.kiro/scripts/kbedit.py`를 쓴다 (CRLF·BOM 보존, 정확히 1회 일치 확인):

   ```python
   import sys; sys.path.insert(0, r".kiro/scripts")   # 저장소 루트에서 실행
   from kbedit import edit, write_new
   with edit("SUMMARY.md") as d:
       d.insert_after("  * [Security Architecture](security-fundamentals/security-architecture/README.md)\n",
                      "    * [Security Architecture Fundamentals](security-fundamentals/security-architecture/security-architecture-fundamentals.md)\n")
   ```
   임시 스크립트는 `$env:TEMP`에 만들고 실행 후 삭제한다. 실행 시 앞에
   `$env:PYTHONIOENCODING='utf-8'; [Console]::OutputEncoding=[Text.Encoding]::UTF8;`를 붙인다.

## D. 점검

1. `python .kiro/scripts/kb_check.py {하위영역 폴더}` — ERROR 0이어야 한다. WARN은 검토 후 판단해 보고.
2. 링크·앵커·SUMMARY·금지 패턴·Mermaid init·이탤릭 누락·자격증 맵 번호 누락은 스크립트가 본다. 스크립트가 못 보는 것은 직접 확인:
   - 약어 첫 등장 풀네임 병기 (표준 기관 약어는 `> 약어:` 줄)
   - 한글 보안 용어 첫 등장 영어 병기: `kb_check` WARN "영어 병기 누락"이 나오면 `python .kiro/scripts/kb_terms.py {파일} --apply`. 용어집(`ai/term-glossary.tsv`)에 없는 용어와 표의 단계·항목 열 라벨은 직접 병기하고, 자주 쓰면 용어집에 추가. "이형 표기" WARN은 기준 용어로 바꾼다. 용어집·이형표 자체를 고칠 때는 `kb-terms` 스킬
   - **하위영역을 끝낼 때**(마지막 문서 작성 후) `python .kiro/scripts/kb_terms_harvest.py {하위영역 폴더} --source all`로 용어집 밖 병기 불일치 후보를 확인하고, 확정한 용어를 `kb-terms` 스킬 A로 용어집에 넣는다. 새 영역(Cloud·AI 등)을 쓰는 동안 용어집을 늘리지 않으면 그 영역 고유 용어가 자동 점검 밖에 남는다
   - 저장 훅(`kb-check-on-save`)이 저장한 파일의 문제를 알리고, 턴 종료 훅(`kb-quality-on-stop`)이 남은 ERROR·용어 WARN이 있으면 작업을 한 번 더 이어 가게 한다
   - 원문 요약과 작성자 해설 구분, 원문 복사 없음
   - 범위 중복 없음 (README 4. 범위 경계)

## E. 외부 검증 요청 (채팅에 `text` 블록으로 출력)

기술 사실만 요청한다. 발행일·판·Errata·운영 주체 같은 메타데이터 확인은 요청하지 않고 언급도 하지 않는다.

```text
[검증 요청] security-fundamentals/{하위영역}/{파일}.md — {문서 제목}

아래 기술적 사실이 공식 1차 자료(NIST·IETF·3GPP 등) 기준으로 맞는지 항목별로 확인해 주세요.
각 항목: 맞음 / 틀림(올바른 내용) / 표현 조정 필요 + 근거 문서명.

1. {문서 속 주장 그대로 인용} — {어느 표준·자료 기준인지}
2. ...

추가로, 단정이 지나치거나 표준 정의와 구현을 혼동한 문장이 있으면 지적해 주세요.
```

사용자가 파일 전문을 요청하면 4-backtick(````markdown) 블록으로 전체를 출력한다.

## F. 마무리

1. `ai/PROGRESS.md` 해당 절에 한 줄 추가: `NN 파일명 ✅(작성, 검증 대기)`. 검증 반영은 kb-apply-verification이 갱신한다.
2. `ai/CURRICULUM.md` 상태 표기 갱신.
3. 사용자에게: 작성 파일, 연결 변경(README·SUMMARY·링크 전환 수), kb_check 결과, 검증 요청 블록. 커밋은 묻지 않는다.
