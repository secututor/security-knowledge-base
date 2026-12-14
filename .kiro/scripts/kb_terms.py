#!/usr/bin/env python3
"""한글 보안 용어의 영어 명칭 병기 점검·삽입 (rules-authoring 5절).

`ai/term-glossary.tsv`(한글 \\t 영어 \\t 약어)의 용어가 문서 본문에 처음 나올 때
같은 줄이나 그 앞에 영어 명칭(또는 약어)이 없으면 "병기 누락"으로 본다.

제외: 코드 펜스(Mermaid 포함), 헤딩, `> 약어:` 줄, 인라인 코드, 링크 대상(URL·앵커).
경계: 용어 앞은 한글이 아니어야 하고, 뒤는 한글이 아니거나 조사·어미로 시작해야 한다(인증서 ≠ 인증).

사용 예:
  python .kiro/scripts/kb_terms.py security-fundamentals            # 누락 목록 (dry-run)
  python .kiro/scripts/kb_terms.py security-fundamentals --apply    # 첫 등장에 병기 삽입
  python .kiro/scripts/kb_terms.py --readme-only --apply            # README.md만

삽입 형식: 용어(English) / 약어가 있으면 용어(ABBR:English), 약어가 문서 앞쪽에 이미 있으면 용어(ABBR).
용어 바로 뒤에 괄호가 있으면 괄호 안 앞쪽에 넣는다: 용어(English, 기존 내용).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kbedit import edit  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = ROOT / "ai" / "term-glossary.tsv"
PUBLIC_DIRS = ["security-fundamentals", "5g-security", "cloud-security", "ai-security", "pqc-security", "certifications"]
PUBLIC_FILES = ["README.md"]

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
HANGUL = re.compile(r"[\uac00-\ud7a3]")
PARTICLES = (
    "으로써", "으로서", "으로", "에서", "에게", "까지", "부터", "처럼", "보다", "이나", "이며", "이고", "이다", "이라", "이란",
    "은", "는", "이", "가", "을", "를", "과", "와", "의", "에", "로", "도", "만", "나", "란", "라",
    "하", "한", "할", "함", "해", "했", "된", "되", "될", "됨", "적", "성", "상", "별",
)


def load_glossary() -> list[tuple[str, str, str]]:
    out = []
    for raw in GLOSSARY.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        cols = raw.split("\t")
        ko, en = cols[0].strip(), cols[1].strip()
        ab = cols[2].strip() if len(cols) > 2 else ""
        out.append((ko, en, ab))
    out.sort(key=lambda t: -len(t[0]))  # 긴 용어 우선 (데이터 분류 > 분류)
    return out


def mask(line: str) -> str:
    """인라인 코드·링크 대상·링크 글자를 같은 길이의 공백으로 가린다 (위치 보존).

    링크 글자는 대상 헤딩과 같아야 하므로 병기·치환 대상에서 뺀다. 첫 등장 판단도 링크 밖 본문 기준이다.
    """
    line = re.sub(r"(`+)(.+?)\1", lambda m: " " * len(m.group(0)), line)
    line = re.sub(r"\]\(([^)]*)\)", lambda m: "](" + " " * len(m.group(1)) + ")", line)
    line = re.sub(r"\[([^\]]*)\]\(", lambda m: "[" + " " * len(m.group(1)) + "](", line)
    line = re.sub(r"<[^>]+>", lambda m: " " * len(m.group(0)), line)
    return line


def body_lines(text: str):
    """(인덱스, 줄) — 본문 대상 줄만."""
    in_fence = False
    marker = ""
    for i, line in enumerate(text.split("\n")):
        m = FENCE_RE.match(line)
        if m:
            tick = m.group(1)
            if not in_fence:
                in_fence, marker = True, tick
            elif tick.startswith(marker[0] * len(marker)):
                in_fence = False
            continue
        if in_fence:
            continue
        s = line.lstrip()
        if s.startswith("#") or s.startswith("> 약어"):
            continue
        yield i, line


def find_term(masked: str, ko: str) -> int:
    start = 0
    while True:
        k = masked.find(ko, start)
        if k < 0:
            return -1
        before = masked[k - 1] if k > 0 else " "
        after = masked[k + len(ko):]
        ok_before = not HANGUL.match(before)
        ok_after = (not after) or (not HANGUL.match(after[0])) or after.startswith(PARTICLES)
        if ok_before and ok_after:
            return k
        start = k + 1


def has_en(seen: str, en: str, ab: str) -> bool:
    low = seen.lower()
    if en.lower() in low:
        return True
    return bool(ab) and re.search(rf"(?<![A-Za-z]){re.escape(ab)}(?![A-Za-z])", seen) is not None


def scan(text: str, gloss):
    """누락 목록: [(줄 인덱스, 위치, 한글, 영어, 약어)]. 같은 문서에서 용어당 첫 등장만."""
    lines = text.split("\n")
    seen_text = ""           # 지금까지의 본문(헤딩 포함 전체)을 영어 존재 판단에 씀
    done: set[str] = set()
    claimed: dict[int, list[tuple[int, int]]] = {}
    res = []
    body = dict(body_lines(text))
    for i, line in enumerate(lines):
        if i in body:
            masked = mask(line)
            for ko, en, ab in gloss:
                if ko in done:
                    continue
                k = find_term(masked, ko)
                if k < 0:
                    continue
                # 더 긴 용어가 이미 차지한 구간이면 건너뜀 (데이터 분류 안의 분류)
                if any(a <= k < b for a, b in claimed.get(i, [])):
                    continue
                done.add(ko)
                claimed.setdefault(i, []).append((k, k + len(ko)))
                if has_en(seen_text + "\n" + line, en, ab):
                    continue
                if re.match(r"\s?\(\s*[A-Za-z]", line[k + len(ko):]):
                    continue  # 용어 (English) 형태로 이미 병기됨
                res.append((i, k, ko, en, ab))
        seen_text += "\n" + line
    return res


def insertion(text_before: str, en: str, ab: str) -> str:
    if ab:
        if re.search(rf"(?<![A-Za-z]){re.escape(ab)}(?![A-Za-z])", text_before):
            return ab
        return f"{ab}:{en}"
    return en


def apply(text: str, gloss) -> tuple[str, int]:
    miss = scan(text, gloss)
    lines = text.split("\n")
    # 같은 줄에서 뒤쪽부터 넣어 앞 위치가 밀리지 않게
    miss.sort(key=lambda t: (t[0], -t[1]))
    for i, k, ko, en, ab in miss:
        line = lines[i]
        before_all = "\n".join(lines[:i]) + "\n" + line[:k]
        ins = insertion(before_all, en, ab)
        end = k + len(ko)
        # 굵게·이탤릭 표시가 바로 닫히면 그 뒤에 넣는다
        m = re.match(r"(\*{1,3}|_{1,3})", line[end:])
        if m and line[:k].endswith(m.group(1)):
            end += len(m.group(1))
        if line[end:end + 1] == "(":
            line = line[:end + 1] + ins + ", " + line[end + 1:]
        else:
            line = line[:end] + "(" + ins + ")" + line[end:]
        lines[i] = line
    out = "\n".join(lines)
    for _, en, ab in gloss:
        if ab:
            out = dedupe_expansion(out, ab, en)
    return out, len(miss)


def dedupe_expansion(text: str, ab: str, en: str) -> str:
    """약어 풀이(약어(풀네임) 또는 약어:풀네임)가 문서에 두 번 이상 있으면 첫 번째만 남기고 나머지는 약어만 둔다 (코드 펜스 밖)."""
    full_re = re.compile(re.escape(f"{ab}({en})") + "|" + re.escape(f"{ab}:{en}"))
    if len(full_re.findall(text)) < 2:
        return text
    lines = text.split("\n")
    body = {i for i, _ in body_lines(text)}
    first = True
    for i, line in enumerate(lines):
        if not full_re.search(line) or i not in body:
            continue

        def keep_first(m):
            nonlocal first
            if first:
                first = False
                return m.group(0)
            return ab

        lines[i] = full_re.sub(keep_first, line)
    return "\n".join(lines)


def targets(paths: list[str], readme_only: bool) -> list[Path]:
    out: list[Path] = []
    if paths:
        for raw in paths:
            q = ROOT / raw
            out += sorted(q.rglob("*.md")) if q.is_dir() else [q]
    else:
        out = [ROOT / f for f in PUBLIC_FILES]
        for d in PUBLIC_DIRS:
            out += sorted((ROOT / d).rglob("*.md"))
    if readme_only:
        out = [p for p in out if p.name == "README.md"]
    return [p for p in out if p.exists()]


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description="한글 보안 용어 영어 병기 점검·삽입")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--apply", action="store_true", help="첫 등장에 병기 삽입")
    ap.add_argument("--readme-only", action="store_true")
    a = ap.parse_args()
    gloss = load_glossary()
    total = 0
    for p in targets(a.paths, a.readme_only):
        relp = p.relative_to(ROOT).as_posix()
        if a.apply:
            with edit(p) as d:
                new, n = apply(d.text.replace("\r\n", "\n"), gloss)
                if new != d.text:
                    d.text = new
                    d.changes += max(n, 1)
            total += n
        else:
            text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
            for i, k, ko, en, ab in scan(text, gloss):
                total += 1
                print(f"{relp}:{i + 1}: {ko} → {ab + ' ' if ab else ''}{en}")
    print(f"\n병기 {'삽입' if a.apply else '누락'} {total}건")
    return 0


if __name__ == "__main__":
    sys.exit(main())
