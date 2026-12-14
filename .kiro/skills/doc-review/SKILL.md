---
name: doc-review
description: Security Knowledge Base 문서(전 영역·자격증 맵)를 steering 규칙 기준으로 리뷰하고 위반만 보고한다. 파일은 고치지 않는다
---
# 문서 리뷰 (Doc Review)

Security Knowledge Base 문서를 `.kiro/steering/`의 규칙 기준으로 검수한다.
검토 대상(파일/하위영역/영역/전체)은 아래에 지정된다:

$ARGUMENTS

(대상이 비어 있으면 `git status`로 이번에 바뀐 공개 문서와 `SUMMARY.md`를 검토한다.)

## 리뷰 절차

1. **자동 점검 먼저**: `python .kiro/scripts/kb_check.py {대상}` (출력 한글이 깨지면 앞에 `$env:PYTHONIOENCODING='utf-8'; [Console]::OutputEncoding=[Text.Encoding]::UTF8;`).
   링크·앵커·SUMMARY·금지 패턴·Mermaid init·이탤릭 누락·자격증 맵 누락은 스크립트 결과를 그대로 옮긴다. 아래 항목에서 다시 보지 않는다.
세부 규칙은 `.kiro/skills/kb-write-doc/references/`의 structure-templates.md·style-sources.md·diagrams.md에 있고, 점검 항목 원문은 `references/checklist.md`에 있다. 리뷰를 시작할 때 이 파일들을 읽는다.

2. 대상 문서의 **타입**을 정한다(`.kiro/skills/kb-write-doc/references/structure-templates.md` 1절 콘텐츠 타입): 5G 위협 / Fundamentals 공격 유형 / 개념(in-practice 포함) / 참조 / 점검 / 자격증 맵 / 일반 페이지(README).
3. 공통 항목과 해당 타입 항목을 사람이 점검한다.
4. **파일을 수정하지 않고** 위반 사항만 보고한다. 사용자가 수정을 요청하면 그때 고친다.

## 공통 항목

### A. 근거·출처
- [ ] 수치·명칭·표준 지위를 지어내지 않았는가. 기억에 의존한 것으로 보이는 단정이 있으면 지적한다
- [ ] "최초·유일·항상" 같은 과한 단정, 배타적 비교표, 표준 정의와 구현의 혼동이 없는가 (`ai/LESSONS.md` 1절)
- [ ] 원문 요약과 작성자 해설이 구분되는가, 원문 복사·번역만 한 부분이 없는가
- [ ] 메타데이터(발행일·Errata·릴리스)가 필요 이상으로 들어가지 않았는가

### B. 문체·용어
- [ ] 약어가 문서 첫 등장에서 풀어 쓰였는가 (표준 기관 약어는 `> 약어:` 줄)
- [ ] 표준 문서명 이탤릭, "공격자" 통일, 통용 영어 용어 유지
- [ ] 공개 문서에 내부 메모(규칙 참조, 콘텐츠 타입 표기, 작성 지침, 작업 날짜, 확인 경위)가 없는가

### C. 범위
- [ ] 하위영역 README "문서 목록"의 핵심 내용 범위를 넘지 않는가, 다른 문서 주제를 다시 서술하지 않고 링크하는가
- [ ] README "겹치기 쉬운 주제의 분리" 표와 맞는가

### D. 다이어그램
- [ ] 그림마다 본문에 텍스트 설명이 있는가, 색만으로 의미를 구분하지 않는가
- [ ] 노드가 너무 많아 GitBook에서 글자가 작아질 그림이 없는가

## 타입별 항목

### 5G 위협 (`5g-security/security-risks/`)
- [ ] 위협 템플릿 7개 섹션(개요·공격 대상·취약점·시나리오·영향·대응·관련 표준·자료)이 순서대로, 핵심 섹션(2~6)이 해설로 채워졌는가
- [ ] 참조 코드(US-N/EU-N/P-N/TS·TR)가 `subject/subject-list.md` 정의와 일치하는가
- [ ] 관점 교차(ENISA=위협 지형 / NIST=구현·검증 / CISA·NSA=위협·안보 / 3GPP=표준)가 반영되었는가
- [ ] 영향이 C-I-A + 프라이버시 관점으로 정리되었는가

### Fundamentals 공격 유형
- [ ] structure-templates.md 3.1 "Security Fundamentals 적용 예"의 절 구성을 따르는가
- [ ] 대응 방안에 예방·탐지·시험이 모두 있는가, 심화에 분류 대응표가 있는가

### 개념 (in-practice 포함)
- [ ] 본문(1~4)이 일반 IT 실무자 수준, 규격 세부는 5. 심화
- [ ] 4. 보안 관점에 실수·결과·대응 표, Web·Cloud·5G·AI 사용처 연결
- [ ] in-practice 문서는 새 표준 사실을 늘리지 않고 앞선 문서를 잇는가

### 참조
- [ ] 번호·명칭·지위(Final/Draft)만, 코드가 해당 영역 정의와 일치

### 자격증 맵 (`certifications/`)
- [ ] 도메인 페이지 구성(structure-templates.md 3.5)을 따르는가
- [ ] 설명이 직접 쓴 문장이고 교재·강의의 구성·표현, 시험 요령·문제가 없는가 (style-sources.md 6.6)
- [ ] 커버리지 표 수치가 본문 세부 목표 표와 맞는가

### 일반 페이지 (README)
- [ ] 하위영역 README 구성: 지도 → 문서 목록 → 기준 표준 → 범위 경계 → 연결 (kb-write-doc A절)
- [ ] 출처별 대응표(OWASP 등)를 별도 폴더·지도 문서로 빼지 않고 README에 두었는가

## 리포트 형식

```
### {파일 경로}  ({타입})
- [심각도] 항목코드: 위반 내용 및 근거
```

- 심각도: **높음**(근거 없는 단정·지어낸 참조, kb_check ERROR, 저작권 위반) / **중간**(범위 중복, 해설 부실, 출처 표기 누락) / **낮음**(문체·용어·사소한 불일치)
- 위반이 없으면 "✅ 이상 없음".
- 마지막에 전체 요약(검토 문서 수, kb_check ERROR·WARN 수, 심각도별 건수).
