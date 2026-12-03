#!/usr/bin/env python3
"""Kiro PostFileSave 훅 — 저장한 공개 문서 1개만 kb_check로 점검해 결과를 알린다.

입력: 훅 JSON(stdin). 저장한 파일 경로를 JSON 안의 문자열 값에서 찾는다(`.md`로 끝나는 값).
      인자로 경로를 주면 그것을 쓴다: python .kiro/scripts/kb_hook_save.py path/to/doc.md
출력: 문제가 있으면 요약을 stdout에 쓴다(알림). 문제가 없으면 출력 없음. 항상 exit 0 — 작업을 막지 않는다.
파일은 고치지 않는다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_hook_stop  # noqa: E402

ROOT = kb_hook_stop.ROOT


def md_paths(obj) -> list[str]:
    out: list[str] = []
    if isinstance(obj, dict):
        for v in obj.values():
            out += md_paths(v)
    elif isinstance(obj, list):
        for v in obj:
            out += md_paths(v)
    elif isinstance(obj, str) and obj.lower().endswith(".md"):
        out.append(obj)
    return out


def to_public(p: str) -> str | None:
    q = Path(p)
    if q.is_absolute():
        try:
            q = q.resolve().relative_to(ROOT.resolve())
        except ValueError:
            return None
    r = q.as_posix()
    if (r.startswith(kb_hook_stop.PUBLIC_DIRS) or r in kb_hook_stop.PUBLIC_FILES) and (ROOT / r).exists():
        return r
    return None


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    try:
        cands = sys.argv[1:]
        if not cands:
            raw = sys.stdin.read()
            cands = md_paths(json.loads(raw)) if raw.strip() else []
        docs = sorted({d for d in (to_public(c) for c in cands) if d})
        if not docs:
            return 0
        errors, terms = kb_hook_stop.check(docs)
        if errors or terms:
            print(kb_hook_stop.report(errors, terms).replace("공개 문서 점검", "저장한 문서 점검 (" + ", ".join(docs) + ")", 1))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
