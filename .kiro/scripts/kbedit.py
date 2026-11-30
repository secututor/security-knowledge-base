#!/usr/bin/env python3
"""Security KB 문서 편집 헬퍼 (개행·BOM 보존 + 정확 일치 치환).

- 기존 파일: BOM과 개행(CRLF/LF)을 감지해 그대로 유지한다. 내부에서는 LF로 다룬다.
- 새 파일: BOM 없는 UTF-8, LF.
- 치환은 old가 정확히 count번(기본 1) 나올 때만 수행하고, 아니면 예외를 낸다.
- 저장 전 U+FFFD(깨진 문자)가 있으면 저장하지 않는다.

모듈 사용 (임시 스크립트를 $env:TEMP에 만들어 실행):

    import sys; sys.path.insert(0, r"<repo>/.kiro/scripts")
    from kbedit import edit, write_new

    with edit("security-fundamentals/security-architecture/README.md") as d:
        d.E("| 01 | Security Architecture Fundamentals (작성 예정) |",
            "| 01 | [Security Architecture Fundamentals](security-architecture-fundamentals.md) |")
        d.insert_after("    * [Security Architecture](security-fundamentals/security-architecture/README.md)\n",
                       "      * [...](...)\n")   # SUMMARY 등

    write_new("path/new-doc.md", text)

CLI 사용 (JSON 배치):

    python .kiro/scripts/kbedit.py edits.json
    # edits.json: [{"file": "...", "old": "...", "new": "...", "count": 1}, ...]

경로는 저장소 루트 기준 상대경로 또는 절대경로.
"""
from __future__ import annotations

import json
import sys
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOM = b"\xef\xbb\xbf"


def _path(p: str | Path) -> Path:
    q = Path(p)
    return q if q.is_absolute() else ROOT / q


class Doc:
    def __init__(self, path: str | Path):
        self.path = _path(path)
        raw = self.path.read_bytes()
        self.bom = raw.startswith(BOM)
        text = raw.decode("utf-8-sig")
        self.crlf = "\r\n" in text
        self.text = text.replace("\r\n", "\n")
        self._orig = self.text
        self.changes = 0

    @staticmethod
    def _n(s: str) -> str:
        return s.replace("\r\n", "\n")

    def E(self, old: str, new: str, count: int = 1) -> "Doc":
        old, new = self._n(old), self._n(new)
        found = self.text.count(old)
        if found != count:
            raise AssertionError(f"{self.rel}: 기대 {count}회, 실제 {found}회 → {old[:80]!r}")
        self.text = self.text.replace(old, new)
        self.changes += count
        return self

    def insert_after(self, anchor: str, add: str) -> "Doc":
        return self.E(anchor, self._n(anchor) + self._n(add))

    def insert_before(self, anchor: str, add: str) -> "Doc":
        return self.E(anchor, self._n(add) + self._n(anchor))

    def has(self, s: str) -> int:
        return self.text.count(self._n(s))

    @property
    def rel(self) -> str:
        try:
            return self.path.relative_to(ROOT).as_posix()
        except ValueError:
            return self.path.name

    def save(self) -> None:
        if "\ufffd" in self.text:
            raise ValueError(f"{self.rel}: U+FFFD 포함 — 저장하지 않음")
        if self.text == self._orig:
            print(f"(변경 없음) {self.rel}")
            return
        out = self.text.replace("\n", "\r\n") if self.crlf else self.text
        data = out.encode("utf-8")
        self.path.write_bytes((BOM + data) if self.bom else data)
        print(f"저장 {self.rel}: 치환 {self.changes}건 ({'CRLF' if self.crlf else 'LF'}{', BOM' if self.bom else ''})")


@contextmanager
def edit(path: str | Path):
    """with 블록이 예외 없이 끝나면 저장한다. 중간 실패 시 파일은 그대로."""
    d = Doc(path)
    yield d
    d.save()


def write_new(path: str | Path, text: str, overwrite: bool = False) -> None:
    p = _path(path)
    if p.exists() and not overwrite:
        raise FileExistsError(f"{p.name} 이미 있음 (overwrite=True로 덮어쓰기)")
    text = text.replace("\r\n", "\n")
    if "\ufffd" in text:
        raise ValueError("U+FFFD 포함 — 저장하지 않음")
    if not text.endswith("\n"):
        text += "\n"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    print(f"생성 {p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else p.name}")


def main(argv: list[str]) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    if len(argv) != 2:
        print(__doc__)
        return 2
    edits = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    docs: dict[Path, Doc] = {}
    for e in edits:  # 모두 검증한 뒤 한꺼번에 저장 (부분 적용 방지)
        p = _path(e["file"])
        d = docs.setdefault(p, Doc(p))
        d.E(e["old"], e["new"], e.get("count", 1))
    for d in docs.values():
        d.save()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
