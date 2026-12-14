---
name: kb-terms
description: Security Knowledge Base의 용어 관리 — 한글 보안 용어의 영어 병기와 기준 용어(용어 일관성)를 점검·정비한다. 새 용어 추가, 기준 용어 변경, 이형 표기 정리, "용어 전수검사", 병기 누락·이형 표기 WARN 처리 때 사용
---
# 용어 관리 (kb-terms)

요청:

$ARGUMENTS

규칙은 rules-authoring 3절 요약과 `.kiro/skills/kb-write-doc/references/style-sources.md` 5절(영어 명칭 병기, 같은 개념에는 하나의 기준 용어)이다. 이 스킬은 절차만 정한다.

## 데이터와 도구

| 파일 | 역할 |
|---|---|
| `ai/term-glossary.tsv` | 한글 용어 → 영어 명칭(·약어). 첫 등장 병기의 기준 |
| `ai/term-variants.tsv` | 기준 용어 ← 이형 표기, 메모, 예외 문구. 맨 위 주석에 "구분해서 유지" 목록 |
| `.kiro/scripts/kb_terms.py` | 병기 누락 점검, `--apply`로 첫 등장에 병기 삽입 (`--readme-only` 가능) |
| `.kiro/scripts/kb_terms_harvest.py` | 용어집 후보 수집: 다른 문서에는 `한글(English)` 병기가 있는데 이 범위 문서에는 빠진 용어(용어집 밖). `--source all`로 저장소 전체 병기 쌍 사용 |
| `.kiro/scripts/kb_terms_consistency.py` | `pairs`(같은 영어에 다른 한글), `variants`(이형 표기 위치), `apply`(치환, 헤딩은 보고만) |
| `.kiro/scripts/kb_check.py` | 위 두 가지를 WARN으로 보고 (`영어 병기 누락`, `이형 표기`) |
| `.kiro/scripts/kb_hook_stop.py` | Stop 훅. 턴 끝에 바뀐 공개 문서의 ERROR·용어 WARN이 있으면 작업을 한 번 더 이어 가게 함 |

실행 시 앞에 `$env:PYTHONIOENCODING='utf-8'; [Console]::OutputEncoding=[Text.Encoding]::UTF8;`를 붙인다. 출력을 파일로 남길 때는 `| Set-Content -Encoding UTF8`을 쓴다(PowerShell `>`는 UTF-16).

## A. 새 용어를 쓰거나 용어집에 추가할 때

0. 하위영역을 끝냈거나 "용어 전수검사" 요청이면 `kb_terms_harvest.py {범위}`로 후보를 먼저 뽑는다. 후보는 자동으로 넣지 않는다. 한 어절 일반어·음역어(스냅숏·하이퍼바이저·온프레미스)·법령 용어(개인정보 처리자)·뜻이 여럿인 구(데이터 출처, 설정 차이, 정책 코드)는 빼고, 남은 것으로 1~3을 진행한다. 후보를 넣은 임시 용어집으로 dry-run해 문맥을 읽으면 오삽입을 미리 걸러 낼 수 있다.
1. 지식베이스에서 이미 쓰는 표기를 먼저 센다(띄어쓰기 변형 포함). 다수 표기를 기준으로 삼는다. 법령 용어는 법령 표기를 따른다.
2. 뜻이 여럿인 말(인증, 인증 기관, 통제, 정책, 처리, 분류 등)은 용어집에 넣지 않는다. 문맥에 맞는 영어를 직접 쓴다.
3. `ai/term-glossary.tsv`에 추가 → `kb_terms.py`(dry-run)로 삽입 예정 위치 확인 → 문맥이 다른 위치가 있으면 용어집에서 빼거나 표현을 바꾼다 → `--apply`.
4. 약어는 지식베이스에서 실제로 쓰는 것만 넣는다(SecOps·IR·ATO처럼 쓰지 않는 약어는 넣지 않는다).

## B. 기준 용어를 정하거나 이형 표기를 정리할 때

1. `kb_terms_consistency.py variants`로 위치를 뽑아 **문맥을 읽는다.** 같은 글자라도 다른 개념이면 바꾸지 않는다.
   - 다른 개념이면 `term-variants.tsv` 주석의 "구분해서 유지"에 이유와 함께 적는다(예: 완전성=Completeness, 권한 부여=grant 행위).
   - 특정 문구만 예외면 5번째 열에 예외 문구를 적는다(예: `익명화 네트워크`).
2. `pairs`로 같은 영어에 붙은 다른 한글을 본다. 앞말까지 함께 잡혀 나오는 것(예: `취약점 관리 ← Vulnerability`)은 오탐이다.
3. 확정한 쌍만 `term-variants.tsv`에 넣고 `apply`. 출력의 "헤딩(수동)" 줄은 헤딩을 직접 고치고, 그 앵커를 쓰는 링크를 저장소 전체에서 함께 바꾼다.
4. 용어집(`term-glossary.tsv`)의 한글도 기준 용어로 맞춘 뒤 `kb_terms.py --apply`(기준 용어가 바뀌면 첫 등장 병기가 다시 필요할 수 있다).

## C. 마무리

1. `kb_check.py` → ERROR 0, 용어 WARN 0. 남는 WARN은 이유를 보고한다.
2. 표본 확인: 바뀐 줄 중 20~30줄을 직접 읽어 오삽입(괄호 중복, 다른 뜻에 병기)을 찾는다.
3. `ai/PROGRESS.md`의 "영어 명칭 병기 전수 정비" 절에 기준 결정과 예외를 한 줄로 남긴다.
4. 사용자에게: 통일한 표(영어 / 기준 / 바꾼 표기), 바꾸지 않은 예외와 이유, 한계. 커밋은 묻지 않는다.
