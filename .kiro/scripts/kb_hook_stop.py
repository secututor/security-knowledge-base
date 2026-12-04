#!/usr/bin/env python3
"""Kiro Stop 훅 — 턴이 끝날 때 바뀐 공개 문서를 점검한다.

대상: git 기준으로 바뀌었거나 새로 생긴 공개 문서(.md)
      (security-fundamentals/, 5g-security/, cloud-security/, ai-security/, pqc-security/, certifications/, README.md, SUMMARY.md)
점검: kb_check.py — ERROR 전부, 그리고 용어 WARN(영어 병기 누락·이형 표기)
결과: 문제가 있으면 stderr에 요약을 쓰고 exit 1 → 에이전트가 한 번 더 작업한다(턴당 1회).
      문제가 없거나 바뀐 공개 문서가 없으면 exit 0, 출력 없음.

파일은 고치지 않는다. 수정은 문맥을 보고 에이전트가 한다(kb_terms.py --apply, kb_terms_consistency.py apply).

단독 실행(같은 점검을 직접 보기):
  python .kiro/scripts/kb_hook_stop.py --print
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC_DIRS = ("security-fundamentals/", "5g-security/", "cloud-security/", "ai-security/", "pqc-security/", "certifications/")
PUBLIC_FILES = ("README.md", "SUMMARY.md")
TERM_MARKS = ("영어 병기 누락", "이형 표기")
MAX_LINES = 40


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")


def changed_public_docs(staged_only: bool = False) -> list[str]:
    if staged_only:
        out = run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]).stdout.splitlines()
    else:
        out = []
        for line in run(["git", "status", "--porcelain", "--untracked-files=all"]).stdout.splitlines():
            if line[:2].strip() == "D" or len(line) < 4:
                continue
            path = line[3:].split(" -> ")[-1].strip().strip('"')
            out.append(path)
    docs = []
    for p in out:
        p = p.replace("\\", "/")
        if p.endswith(".md") and (p.startswith(PUBLIC_DIRS) or p in PUBLIC_FILES) and (ROOT / p).exists():
            docs.append(p)
    return sorted(set(docs))


def check(paths: list[str]) -> tuple[list[str], list[str]]:
    """(ERROR 줄, 용어 WARN 줄)"""
    if not paths:
        return [], []
    r = run([sys.executable, str(ROOT / ".kiro" / "scripts" / "kb_check.py"), *paths])
    errors, terms = [], []
    for line in r.stdout.splitlines():
        if line.startswith("ERROR"):
            errors.append(line)
        elif line.startswith("WARN") and any(m in line for m in TERM_MARKS):
            terms.append(line)
    return errors, terms


def report(errors: list[str], terms: list[str]) -> str:
    out = [f"공개 문서 점검: ERROR {len(errors)}건, 용어 WARN {len(terms)}건"]
    out += errors[:MAX_LINES]
    room = MAX_LINES - min(len(errors), MAX_LINES)
    out += terms[:room]
    if len(errors) + len(terms) > MAX_LINES:
        out.append(f"... 외 {len(errors) + len(terms) - MAX_LINES}건 (python .kiro/scripts/kb_check.py 로 전체 확인)")
    out.append("조치: 문맥을 확인해 고친다. 영어 병기는 kb_terms.py {파일} --apply, 이형 표기는 기준 용어로 바꾸되 "
               "ai/term-variants.tsv의 '구분해서 유지' 예외(완전성·권한 부여·법령 표기 등)는 바꾸지 않는다. "
               "목록이 틀렸으면 용어집·이형표를 고친다(kb-terms 스킬).")
    return "\n".join(out)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    try:
        sys.stdin.read()  # 훅 입력(JSON)은 쓰지 않는다
    except Exception:
        pass
    try:
        docs = changed_public_docs()
        errors, terms = check(docs)
    except Exception as e:  # 점검 도구 자체 문제로 작업을 막지 않는다
        if "--print" in sys.argv:
            print(f"점검 실패: {e}")
        return 0
    if "--print" in sys.argv:
        print(f"바뀐 공개 문서 {len(docs)}개")
        print(report(errors, terms) if (errors or terms) else "문제 없음")
        return 0
    if errors or terms:
        print(report(errors, terms), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
