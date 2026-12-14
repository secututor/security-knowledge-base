#!/usr/bin/env python3
"""용어 일관성 점검: 같은 영어 명칭에 서로 다른 한글 표기가 붙은 곳을 찾는다.

공개 문서 본문에서 `한글(English…)` 형태의 쌍을 모아, 영어 명칭별로 한글 표기가 2개 이상이면 보고한다.
또 `ai/term-variants.tsv`(기준 용어 \\t 이형 표기들)에 정의한 이형 표기가 본문에 쓰인 곳을 나열한다.

사용 예:
  python .kiro/scripts/kb_terms_consistency.py pairs        # 영어 기준 한글 표기 불일치 (앞말 제거·약어 제외)
  python .kiro/scripts/kb_terms_consistency.py pairs --raw  # 정규화 없이 캡처 그대로
  python .kiro/scripts/kb_terms_consistency.py variants     # 이형 표기 사용 위치
  python .kiro/scripts/kb_terms_consistency.py apply        # 이형 표기를 기준 용어로 치환 (헤딩은 보고만)
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_terms  # noqa: E402

ROOT = kb_terms.ROOT
VARIANTS = ROOT / "ai" / "term-variants.tsv"
PAIR_RE = re.compile(r"((?:[\uac00-\ud7a3]+[ ·]?){1,4})\(\s*(?:[A-Z]{2,}[a-z]?(?:\(|:))?([A-Z][A-Za-z\- ]{2,40}?)\)?[,)]")
ACRONYM_RE = re.compile(r"^[A-Z]{2,}[a-z]?$")  # 괄호 안이 약어뿐이면 병기 쌍이 아니다 (예: 속성(ABAC))
# 앞말(조사·어미로 끝나는 어절)을 떼어 낼 때 쓰는 끝 글자
LEAD_END = set("은는이가을를의에로과와도만서고며면어여지다게해한된될된던든요")


def known_terms() -> set[str]:
    """용어집·이형표에 있는 한글 용어 (기준 용어와 이형 표기 모두)."""
    out: set[str] = set()
    gl = ROOT / "ai" / "term-glossary.tsv"
    for path, cols in ((gl, (0,)), (VARIANTS, (0, 1))):
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            if not raw.strip() or raw.startswith("#"):
                continue
            c = raw.split("\t")
            for k in cols:
                if k < len(c):
                    out.update(v.strip() for v in c[k].split("|") if v.strip())
    return out


def normalize_ko(ko: str, known: set[str]) -> str:
    """캡처된 한글에서 앞말을 떼고 용어 부분만 남긴다.

    1) 어절 단위로 가장 긴 '알려진 용어' 접미부가 있으면 그것을 쓴다
    2) 가운뎃점 나열의 마지막 항목이 알려진 용어면 그것을 쓴다 (인증·접근 통제 → 접근 통제).
       알려진 용어가 아니면 가운뎃점은 유지한다 (탐지·대응 같은 복합 용어)
    3) 그래도 없으면 조사·어미로 끝나는 마지막 앞 어절까지 떼고, 최대 3어절만 남긴다
       (수 있는 구조 → 구조, 휴대폰 같은 인증기 → 인증기)
    """
    def known_suffix(s: str) -> str | None:
        ws = s.split()
        for k in range(len(ws)):
            cand = " ".join(ws[k:])
            if cand in known:
                return cand
        return None

    hit = known_suffix(ko) or known_suffix(ko.split("·")[-1].strip())
    if hit:
        return hit
    words = ko.split()
    cut = 0
    for k, w in enumerate(words[:-1]):
        if w[-1] in LEAD_END:
            cut = k + 1
    words = words[cut:]
    return " ".join(words[-3:])


def docs():
    return kb_terms.targets([], False)


def pairs() -> int:
    raw_mode = "--raw" in sys.argv  # 정규화 없이 예전 방식으로 보기
    known = known_terms()
    by_en: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for p in docs():
        text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
        for i, line in kb_terms.body_lines(text):
            for m in PAIR_RE.finditer(kb_terms.mask(line)):
                ko = m.group(1).strip(" ·")
                en_raw = m.group(2).strip()
                if not raw_mode:
                    if ACRONYM_RE.match(en_raw):
                        continue
                    ko = normalize_ko(ko, known)
                en = en_raw.lower()
                by_en[en][ko].append(f"{p.relative_to(ROOT).as_posix()}:{i + 1}")
    n = 0
    for en in sorted(by_en):
        kos = by_en[en]
        if len(kos) < 2:
            continue
        n += 1
        print(f"\n[{en}]")
        for ko, locs in sorted(kos.items(), key=lambda kv: -len(kv[1])):
            print(f"  {len(locs):3} {ko}   e.g. {locs[0]}")
    print(f"\n불일치 후보 {n}건")
    return 0


def load_variants():
    rows = []
    for raw in VARIANTS.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        cols = [c.strip() for c in raw.split("\t")]
        rows.append((cols[0], [v for v in cols[1].split("|") if v]))
        if len(cols) > 4 and cols[4]:
            EXCEPT.update(e for e in cols[4].split("|") if e)
    return rows


EXCEPT: set[str] = set()  # 5번째 열: 이 문구가 있는 줄은 이형 표기 점검·치환에서 뺀다


def excepted(line: str) -> bool:
    return any(e in line for e in EXCEPT)


def has_batchim(s: str) -> bool:
    c = s[-1]
    return "\uac00" <= c <= "\ud7a3" and (ord(c) - 0xAC00) % 28 != 0


def apply_variants() -> int:
    rows = load_variants()
    pairs_ = sorted(((v, c) for c, vs in rows for v in vs), key=lambda t: -len(t[0]))
    total = 0
    for p in docs():
        with kb_terms.edit(p) as d:
            lines = d.text.split("\n")
            body = dict(kb_terms.body_lines(d.text))
            for i, line in enumerate(lines):
                s = line.lstrip()
                if i not in body:
                    if s.startswith("#"):
                        for v, c in pairs_:
                            if kb_terms.find_term(line, v) >= 0:
                                print(f"헤딩(수동): {p.relative_to(ROOT).as_posix()}:{i + 1}: {v} → {c}")
                    continue
                if excepted(line):
                    continue
                masked = kb_terms.mask(line)
                hits = []
                for v, c in pairs_:
                    start = 0
                    while True:
                        k = kb_terms.find_term(masked[start:], v)
                        if k < 0:
                            break
                        k += start
                        if not any(a < k + len(v) and k < b for a, b, _ in hits):
                            hits.append((k, k + len(v), c))
                        start = k + len(v)
                for a, b, c in sorted(hits, reverse=True):
                    if has_batchim(line[a:b]) != has_batchim(c):
                        print(f"조사 확인: {p.relative_to(ROOT).as_posix()}:{i + 1}: {line[a:b]} → {c} | {line[b:b + 12]}")
                    line = line[:a] + c + line[b:]
                if hits:
                    lines[i] = line
                    d.changes += len(hits)
                    total += len(hits)
            d.text = "\n".join(lines)
    print(f"\n치환 {total}건")
    return 0


def variants() -> int:
    rows = load_variants()
    total = 0
    for p in docs():
        text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
        for i, line in kb_terms.body_lines(text):
            if excepted(line):
                continue
            masked = kb_terms.mask(line)
            for canon, vs in rows:
                for v in vs:
                    if kb_terms.find_term(masked, v) >= 0:
                        total += 1
                        print(f"{p.relative_to(ROOT).as_posix()}:{i + 1}: {v} → {canon} | {line.strip()[:140]}")
    print(f"\n이형 표기 {total}건")
    return 0


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    cmd = sys.argv[1] if len(sys.argv) > 1 else "pairs"
    sys.exit({"pairs": pairs, "variants": variants, "apply": apply_variants}[cmd]())
