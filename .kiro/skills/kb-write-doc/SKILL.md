---
name: kb-write-doc
description: Security Knowledge Base 하위영역 README 큰그림 또는 서브페이지 문서 1건을 작성하고 README·SUMMARY·교차 링크를 연결한 뒤 외부 검증 요청문을 만든다. "다음 진행", "다음 문서", "큰그림 작성" 요청 시 사용
---
# 문서 작성 (kb-write-doc)

대상(비어 있으면 `ai/CURRICULUM.md`의 "← 현재" 하위영역에서 다음 ⬜ 문서):

$ARGUMENTS

규칙은 `.kiro/steering/`(rules-authoring·rules-diagrams·rules-privacy·rules-git)이 기준이다. 이 스킬은 **절차**만 정한다.
규칙과 이 스킬이 다르면 steering을 따른다.

## 0. 먼저 읽기

1. `ai/CURRICULUM.md` — 다음 문서, 파일명, 범위, 문서별 메모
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

## B. 서브페이지 1건

1. 템플릿(개념 문서): `# 제목` → `> 약어:` 줄 → 도입 → `## 1. 개요 (What)` → `## 2. 배경 / 원리 (Why & How)` → `## 3. 상세 (Details)` → `## 4. 보안 관점 (Security Relevance)` → `## 5. 심화 (Advanced)` → `## 관련 문서` → `## 출처`.
   점검 문서·위협 문서는 rules-authoring의 해당 템플릿을 쓴다.
2. 본문(1~4)은 일반 IT 실무자 수준. 규격 세부·파라미터·표준 체계는 5. 심화로 보내고 본문에서 링크한다.
3. 4. 보안 관점에는 "실수 → 결과 → 대응" 표를 둔다. 5G·Cloud·Web·AI 사용처를 연결한다.
4. 범위는 README 표의 "핵심 내용"을 넘지 않는다. 다른 문서 주제는 서술하지 말고 링크한다.
5. 그림은 Mermaid만, 공통 init 줄을 그대로 복사한다. 그림마다 본문 텍스트 설명을 붙인다.
6. 확신 없는 수치·명칭은 쓰지 않는다. 검증받을 기술 사실은 작성하면서 목록으로 모아 둔다(D 단계).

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
2. 링크·앵커·SUMMARY·금지 패턴·Mermaid init·이탤릭 누락은 스크립트가 본다. 스크립트가 못 보는 것은 직접 확인:
   - 약어 첫 등장 풀네임 병기 (표준 기관 약어는 `> 약어:` 줄)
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
