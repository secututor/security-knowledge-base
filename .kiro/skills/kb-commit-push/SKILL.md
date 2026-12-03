---
name: kb-commit-push
description: Security Knowledge Base 변경을 PII·신원 점검 후 커밋하고 GitHub에 푸시한다. 사용자가 이번 턴에 "커밋해줘", "푸시해줘", "커밋하고 푸시"를 명시했을 때만 실행 단계로 간다
---
# 커밋·푸시 (kb-commit-push)

요청:

$ARGUMENTS

rules-git·rules-privacy가 기준이다. 이 스킬은 절차와 이 저장소 환경의 특이점만 정한다.

## 0. 승인 확인

- 사용자가 **이번 턴에** 커밋(또는 커밋+푸시)을 명시했는가? 아니면 1~3단계만 하고 "커밋/푸시할까요?"로 끝낸다.
- 커밋만 요청했으면 푸시하지 않는다. 이전 턴의 승인은 재사용하지 않는다.
- 금지: `--no-verify`, `--amend`, force push, rebase, `git config` 변경. 필요해 보이면 위험을 설명하고 별도 승인을 받는다.

## 1. 변경 파악

```powershell
git status -sb
git diff --stat
```
- 의도한 변경만 있는지 확인한다. 모르는 변경(사용자 작업 등)은 스테이징하지 않고 알린다.
- 비밀정보 의심 파일(.env, 키, 자격 증명)은 스테이징 전 사용자에게 확인한다.

## 2. 점검

```powershell
$env:PYTHONIOENCODING='utf-8'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
python .kiro/scripts/kb_check.py --errors-only        # 공개 문서 ERROR 0
git add {파일 경로를 하나씩}                            # git add . / -A 금지
python .kiro/scripts/kb_precommit_check.py --message "{제안 커밋 메시지}"
```
- `kb_check` ERROR가 이번 변경과 무관한 기존 항목뿐이면 그 사실을 보고하고 진행할 수 있다.
- `kb_precommit_check`가 NG면 커밋하지 않는다. 발견 값은 마스킹된 형태로만 언급한다.
- `kb_precommit_check`는 스테이징한 공개 문서의 `kb_check`도 돌린다. ERROR는 NG, 용어 WARN(영어 병기 누락·이형 표기)은 [WARN]으로 보고되며, 남기는 경우 이유를 사용자에게 알린다.

## 3. 커밋 메시지 (관례)

- 문서: `docs({하위영역}): {무엇을} — 예: docs(security-architecture): 01~08 추가, 검증 반영 및 링크 연결`
- 진행 기록: `ai: {하위영역} 진행 상황과 검증 근거 기록` — `ai/` 파일은 문서와 **별도 커밋**
- 규칙·도구: `rules: …`, `chore(kiro): …`
- 한국어, 한 줄 요약 70자 안팎. 메시지에 PII·작업 날짜를 넣지 않는다.

승인 전이면 여기서 변경 요약(파일·이유) + 제안 메시지를 보여주고 묻는다.

## 4. 커밋

```powershell
git commit -m "{메시지}"
```
- pre-commit 훅이 막으면 신원 문제다. 값을 출력하지 말고 사용자에게 알린다(에이전트는 git config를 바꾸지 않는다).
- 여러 커밋이면 순서: docs → ai.

## 5. 푸시 (푸시 승인이 있을 때만)

```powershell
python .kiro/scripts/kb_precommit_check.py --range origin/main..HEAD
git push https://secututor@github.com/secututor/security-knowledge-base.git main
git fetch origin; git status -sb
```
- 일반 `git push`는 다른 계정 자격 증명 때문에 403이 날 수 있어 URL을 명시한다.
- PowerShell이 NativeCommandError나 exit 1을 보여도 성공했을 수 있다. 판단 기준은 `git status -sb`가 `## main...origin/main`(ahead 없음)인지다.
- non-fast-forward 거부면 원격에 새 커밋(GitBook 자동 커밋 등)이 있다는 뜻이다. pull·rebase를 임의로 하지 말고 상황을 보고하고 묻는다.

## 6. 보고

커밋 해시·메시지, 푸시 범위(`old..new`), 최종 `git status -sb` 한 줄. PII 점검 결과는 "문제 없음" 또는 마스킹된 지적만.
