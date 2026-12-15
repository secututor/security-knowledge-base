#!/usr/bin/env python3
"""Security Knowledge Base 정적 점검 스크립트.

공개 문서(security-fundamentals/, 5g-security/, cloud-security/, ai-security/, pqc-security/, certifications/, README.md, SUMMARY.md)를
대상으로 아래를 점검한다. 파일은 수정하지 않는다.

  ERROR  링크 대상 파일 없음, 앵커 없음, 대소문자 불일치, %20 링크, SUMMARY 대상 없음,
         금지 패턴(조항 번호·확인 예정·내부 메모·작업 날짜·적대자), U+FFFD, Mermaid init 누락,
         자격증 맵 누락(ai/{cert}-outline.tsv의 목표·세부 목표 번호가 도메인 페이지에 없음)
  (WARN) 자격증 맵 명칭 불일치(번호 뒤 영문 명칭이 Outline 목록과 다름)
  WARN   SUMMARY 미등록 문서, 내용이 있는 문서 링크 뒤에 남은 "(작성 예정)"(준비 중 스텁 링크는 정상),
         GitBook 전용 #id- 앵커,
         Mermaid 간격·스타일 규칙, 표준 문서명 이탤릭 누락(--no-style 로 끔),
         한글 보안 용어 첫 등장의 영어 병기 누락(ai/term-glossary.tsv 기준, kb_terms.py --apply 로 삽입),
         기준 용어가 아닌 이형 표기(ai/term-variants.tsv 기준, kb_terms_consistency.py apply 로 치환),
         약어 병기 중첩 괄호 한글(ABBR(Full)) (→ 한글(ABBR:Full))
  INFO   --todo: "(작성 예정)" 위치 목록

사용 예:
  python .kiro/scripts/kb_check.py                                  # 전체
  python .kiro/scripts/kb_check.py security-fundamentals/security-architecture
  python .kiro/scripts/kb_check.py path/to/doc.md --todo --no-style

종료 코드: ERROR가 있으면 1, 없으면 0.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import kb_terms  # noqa: E402
    _GLOSS = kb_terms.load_glossary()
except Exception:  # 용어집이 없으면 이 점검만 건너뜀
    kb_terms, _GLOSS = None, []
try:
    import kb_terms_consistency  # noqa: E402
    _VARS = sorted(((v, c) for c, vs in kb_terms_consistency.load_variants() for v in vs), key=lambda t: -len(t[0]))
except Exception:
    _VARS = []
PUBLIC_DIRS = ["security-fundamentals", "5g-security", "cloud-security", "ai-security", "pqc-security", "certifications"]
PUBLIC_FILES = ["README.md", "SUMMARY.md"]

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK_RE = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_ANCHOR_RE = re.compile(r"<a\s+[^>]*(?:id|name)=\"([^\"]+)\"", re.I)
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
TODO_MARK = "(작성 예정)"

# (정규식, 메시지) — 공개 문서 전체 줄에 적용
BANNED = [
    (re.compile(r"§"), "§ 기호 금지 (절 번호+제목 링크 또는 조항 번호 삭제)"),
    (re.compile(r"\bSection \d"), "조항 번호(Section N) 금지"),
    (re.compile(r"\bAnnex\b"), "조항 번호(Annex) 금지"),
    (re.compile(r"\bAppendix\b"), "조항 번호(Appendix) 금지"),
    (re.compile(r"확인 예정"), "'확인 예정' 금지 (확인 못 한 값은 적지 않음)"),
    (re.compile(r"적대자"), "용어 통일: '적대자' 대신 '공격자'"),
    (re.compile(r"rules-(authoring|diagrams|git|privacy)|\.kiro/|subject/"), "내부 작성 메모(규칙·설정·마스터 데이터 경로) 금지"),
    (re.compile(r"환각 금지|중복 서술 금지|SUMMARY\.md를 갱신"), "내부 작성 지침 문구 금지"),
    (re.compile(r"확인일|작성일|최종 갱신|사용자 확인값"), "작업 날짜·확인 경위 기재 금지"),
]

# 이탤릭 대상 표준 문서명 (시작 위치만 검사)
STD_RE = re.compile(
    r"(?<![\w/.-])(?:NIST\s+)?(?:SP\s+800-\d+|SP\s+1800-\d+|FIPS\s+\d{3}|RFC\s+\d{3,5}|"
    r"(?:3GPP\s+)?T[SR]\s+\d{2}\.\d{3}|ISO/IEC\s+\d{4,5})"
)

# 지식베이스 문서는 자격증을 언급·링크하지 않는다 (자격증 맵 → 문서의 한 방향 링크)
CERT_MENTION_RE = re.compile(r"\bCISSP\b|\bCCSP\b|certifications/", re.I)

MERMAID_TYPES = ("sequenceDiagram", "flowchart", "graph", "stateDiagram-v2", "classDiagram", "erDiagram")
LABELED_EDGE_RE = re.compile(r"(--+>?|==+>?|-\.-+>?)\s*\|")


class Report:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, int, str]] = []

    def add(self, level: str, path: Path, line: int, msg: str) -> None:
        self.items.append((level, rel(path), line, msg))

    def count(self, level: str) -> int:
        return sum(1 for i in self.items if i[0] == level)


def rel(p: Path) -> str:
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return p.name


def read_text(p: Path) -> str:
    return p.read_bytes().decode("utf-8-sig", errors="replace")


def split_lines(text: str):
    """(줄번호, 줄, 코드펜스 안 여부, 펜스 언어) 를 돌려준다."""
    in_fence, marker, lang = False, "", ""
    for n, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        m = FENCE_RE.match(line)
        if m:
            tick = m.group(1)
            if not in_fence:
                in_fence, marker, lang = True, tick[0] * len(tick), m.group(2).strip()
                yield n, line, True, "@open:" + lang
                continue
            if tick.startswith(marker) and not m.group(2).strip():
                in_fence = False
                yield n, line, True, "@close:" + lang
                continue
        yield n, line, in_fence, lang if in_fence else ""


def slugify(heading: str) -> str:
    """GitHub 헤딩 앵커 규칙 근사: 링크는 텍스트만, 소문자, 문자·숫자·공백·-·_ 만 유지, 공백→-."""
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.strip().lower()
    h = "".join(ch for ch in h if ch.isalnum() or ch in " -_")
    return h.replace(" ", "-")


STUB_LINES = 20  # 제목 제외 본문 줄 수가 이보다 적으면 준비 중(스텁) 페이지로 본다
_content_cache: dict[Path, int] = {}


def content_lines(p: Path) -> int:
    p = p.resolve()
    if p not in _content_cache:
        _content_cache[p] = sum(
            1 for l in read_text(p).splitlines() if l.strip() and not l.lstrip().startswith("#")
        )
    return _content_cache[p]


_anchor_cache: dict[Path, set[str]] = {}


def anchors_of(p: Path) -> set[str]:
    p = p.resolve()
    if p in _anchor_cache:
        return _anchor_cache[p]
    seen: dict[str, int] = {}
    out: set[str] = set()
    for _, line, fenced, _lang in split_lines(read_text(p)):
        if fenced:
            continue
        for a in HTML_ANCHOR_RE.findall(line):
            out.add(a)
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = slugify(m.group(2))
        k = seen.get(base, 0)
        out.add(base if k == 0 else f"{base}-{k}")
        seen[base] = k + 1
    _anchor_cache[p] = out
    return out


def exists_case_sensitive(p: Path) -> bool:
    """Windows에서도 GitHub처럼 대소문자까지 일치하는지 확인."""
    try:
        # resolve()는 Windows에서 실제 대소문자로 바꿔 버리므로 normpath만 쓴다
        r = Path(os.path.normpath(os.path.abspath(p))).relative_to(ROOT)
    except ValueError:
        return p.exists()
    cur = ROOT
    for part in r.parts:
        try:
            names = os.listdir(cur)
        except OSError:
            return False
        if part not in names:
            return False
        cur = cur / part
    return True


def strip_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)


def check_links(p: Path, n: int, line: str, rep: Report) -> None:
    for m in LINK_RE.finditer(strip_inline_code(line)):
        target = m.group(3)
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):  # http:, mailto: 등
            continue
        if "%20" in target or " " in target:
            rep.add("ERROR", p, n, f"링크에 공백/%20: {target}")
        path_part, _, anchor = target.partition("#")
        dest = p if not path_part else (p.parent / path_part)
        if path_part:
            if not exists_case_sensitive(dest):
                rep.add("ERROR", p, n, f"링크 대상 없음(또는 대소문자 불일치): {target}")
                continue
            if dest.is_dir():
                rep.add("ERROR", p, n, f"링크가 폴더를 가리킴(README.md 지정 필요): {target}")
                continue
            after = line[m.end():m.end() + 20]
            if after.lstrip().startswith(TODO_MARK) and dest.suffix.lower() == ".md" \
                    and content_lines(dest) >= STUB_LINES:
                rep.add("WARN", p, n, f"내용이 있는 문서인데 '(작성 예정)' 표시: {target}")
        if anchor:
            if anchor.startswith("id-"):
                rep.add("WARN", p, n, f"GitBook 전용 앵커(GitHub에서 동작 안 함): #{anchor}")
                continue
            if dest.suffix.lower() == ".md" and anchor not in anchors_of(dest):
                rep.add("ERROR", p, n, f"앵커 없음: {target}")


def check_style(p: Path, n: int, line: str, rep: Report) -> None:
    s = line.strip()
    if not s or s.startswith("#") or s.startswith("> 약어"):
        return
    work = strip_inline_code(line)
    # 앵커 링크의 텍스트는 대상 헤딩 제목을 옮긴 것이므로 제외
    work = re.sub(r"\[[^\]]*\]\([^)]*#[^)]*\)", lambda m: " " * len(m.group(0)), work)
    work = re.sub(r"\]\([^)]*\)", lambda m: " " * len(m.group(0)), work)  # 링크 URL
    work = re.sub(r"https?://\S+", lambda m: " " * len(m.group(0)), work)
    flat = work.replace("**", "\0\0")
    for m in STD_RE.finditer(flat):
        stars = flat[:m.start()].count("*")
        if stars % 2 == 0:
            rep.add("WARN", p, n, f"표준 문서명 이탤릭 누락 의심: {m.group(0)}")
    # 한글(ABBR(Full)) 중첩 괄호 금지 → 한글(ABBR:Full)
    for m in NESTED_ABBR_RE.finditer(work):
        rep.add("WARN", p, n, f"약어 병기 중첩 괄호: {m.group(0)} → 한글(ABBR:Full) 형식")


NESTED_ABBR_RE = re.compile(r"[가-힣]\((?=[a-z0-9\-]*[A-Z])[A-Za-z0-9][A-Za-z0-9/&\-.+']*\([^()\n]*[a-z][^()\n]*\)\)")

def check_mermaid(p: Path, start: int, body: list[str], rep: Report) -> None:
    lines = [l for l in body if l.strip()]
    if not lines or not lines[0].lstrip().startswith("%%{init:"):
        rep.add("ERROR", p, start, "Mermaid 첫 줄에 공통 init 설정 없음")
        return
    init = lines[0]
    if '"theme": "base"' not in init:
        rep.add("ERROR", p, start, 'Mermaid init에 "theme": "base" 없음')
    if "edgeLabelBackground" not in init:
        rep.add("WARN", p, start, "Mermaid init에 edgeLabelBackground 없음 (구판 설정)")
    kind = lines[1].split()[0] if len(lines) > 1 else ""
    if kind not in MERMAID_TYPES:
        rep.add("WARN", p, start, f"권장 외 Mermaid 타입: {kind}")
    if kind in ("flowchart", "graph"):
        text = "\n".join(lines[1:])
        labeled = bool(LABELED_EDGE_RE.search(text))
        m = re.search(r'"rankSpacing":\s*(\d+)', init)
        rs = int(m.group(1)) if m else None
        if labeled and rs != 60:
            rep.add("WARN", p, start, f"화살표 라벨이 있는 flowchart는 rankSpacing 60 (현재 {rs})")
        if not labeled and rs == 60:
            rep.add("WARN", p, start, "화살표 라벨 없는 flowchart는 rankSpacing 30")
    for i, l in enumerate(body):
        t = l.strip()
        if t.startswith("style "):
            rep.add("WARN", p, start + 1 + i, "노드별 style 사용 (aux classDef만 허용)")
        if t.startswith("classDef ") and not t.startswith("classDef aux "):
            rep.add("WARN", p, start + 1 + i, "aux 외 classDef 사용")


def check_file(p: Path, rep: Report, style: bool, todo: bool) -> None:
    text = read_text(p)
    if "\ufffd" in text:
        rep.add("ERROR", p, 0, "U+FFFD(깨진 문자) 포함")
    relp = rel(p)
    in_cert = relp.startswith("certifications/")
    mer_start, mer_body = 0, None
    for n, line, fenced, lang in split_lines(text):
        for rx, msg in BANNED:
            if rx.search(line):
                rep.add("ERROR", p, n, msg)
        if not in_cert and relp != "SUMMARY.md" and CERT_MENTION_RE.search(line):
            rep.add("ERROR", p, n, "지식베이스 문서에서 자격증 언급·링크 금지 (자격증 맵에서만 문서를 링크)")
        if lang.startswith("@open:"):
            if lang[6:].strip().lower() == "mermaid":
                mer_start, mer_body = n, []
            continue
        if lang.startswith("@close:"):
            if mer_body is not None:
                check_mermaid(p, mer_start, mer_body, rep)
            mer_body = None
            continue
        if fenced:
            if mer_body is not None:
                mer_body.append(line)
            continue
        check_links(p, n, line, rep)
        if style:
            check_style(p, n, line, rep)
        if todo and TODO_MARK in line:
            rep.add("INFO", p, n, "작성 예정: " + line.strip()[:120])
    if style and _GLOSS and relp != "SUMMARY.md":
        for i, _k, ko, en, ab in kb_terms.scan(text.replace("\r\n", "\n"), _GLOSS):
            rep.add("WARN", p, i + 1, f"영어 병기 누락: {ko} → {en}")
    if style and _VARS and relp != "SUMMARY.md":
        for i, line in kb_terms.body_lines(text.replace("\r\n", "\n")):
            if kb_terms_consistency.excepted(line):
                continue
            masked = kb_terms.mask(line)
            for v, c in _VARS:
                if kb_terms.find_term(masked, v) >= 0:
                    rep.add("WARN", p, i + 1, f"이형 표기: {v} → {c} (ai/term-variants.tsv)")


def public_docs() -> list[Path]:
    out = [ROOT / f for f in PUBLIC_FILES if (ROOT / f).exists()]
    for d in PUBLIC_DIRS:
        out += sorted((ROOT / d).rglob("*.md"))
    return out


def check_summary(rep: Report) -> None:
    summ = ROOT / "SUMMARY.md"
    if not summ.exists():
        rep.add("ERROR", summ, 0, "SUMMARY.md 없음")
        return
    listed: set[Path] = set()
    for n, line, fenced, _ in split_lines(read_text(summ)):
        if fenced:
            continue
        for m in LINK_RE.finditer(line):
            t = m.group(3).partition("#")[0]
            if not t or re.match(r"^[a-z]+:", t, re.I):
                continue
            dest = ROOT / t
            listed.add(dest.resolve())
            if not exists_case_sensitive(dest):
                rep.add("ERROR", summ, n, f"SUMMARY 대상 없음: {t}")
    for p in public_docs():
        if p.name == "SUMMARY.md" or p.parent == ROOT:
            continue
        if p.resolve() not in listed:
            rep.add("WARN", p, 0, "SUMMARY.md에 등록되지 않은 문서")


def check_cert_maps(rep: Report) -> int:
    """ai/{cert}-outline.tsv의 모든 목표·세부 목표 번호가 certifications/{cert}/domain-{n}-*.md에 있는지 확인.

    목표는 `### N.M ...` 헤딩, 세부 목표는 `- N.M.K ...` 목록 또는 `| N.M.K ...` 표 행으로 찾는다.
    점검한 번호 수를 돌려준다.
    """
    checked = 0
    for tsv in sorted((ROOT / "ai").glob("*-outline.tsv")):
        cert = tsv.name[: -len("-outline.tsv")]
        cdir = ROOT / "certifications" / cert
        if not cdir.is_dir():
            rep.add("ERROR", tsv, 0, f"자격증 맵 폴더 없음: certifications/{cert}/")
            continue
        pages: dict[str, str] = {}
        domain = ""
        for n, raw in enumerate(read_text(tsv).splitlines(), 1):
            if not raw.strip() or raw.startswith("#"):
                continue
            cols = raw.split("\t")
            code = cols[0].strip()
            name = cols[1].strip() if len(cols) > 1 else ""
            if code.startswith("D"):
                domain = code[1:]
                found = sorted(cdir.glob(f"domain-{domain}-*.md"))
                if not found:
                    rep.add("ERROR", tsv, n, f"도메인 페이지 없음: certifications/{cert}/domain-{domain}-*.md")
                    pages[domain] = ""
                else:
                    body = [l for _, l, fenced, _ in split_lines(read_text(found[0])) if not fenced]
                    pages[domain] = "\n".join(body)
                    pages[domain + "@path"] = str(found[0])
                continue
            domain = code.split(".", 1)[0]  # 번호의 첫 자리로 도메인 페이지를 고른다
            if not pages.get(domain):
                continue
            checked += 1
            if code.count(".") == 1:
                rx = re.compile(rf"(?m)^###\s+{re.escape(code)}\s")
                kind = "목표 헤딩"
            else:
                rx = re.compile(rf"(?m)^(?:-\s+|\|\s*){re.escape(code)}\s")
                kind = "세부 목표"
            if not rx.search(pages[domain]):
                rep.add("ERROR", Path(pages[domain + "@path"]), 0, f"자격증 맵 누락({kind}): {code} ({tsv.name})")
            elif name:
                # 번호 뒤 명칭이 Outline 목록과 글자 그대로 같은지 (공백만 정규화)
                nm = re.escape(re.sub(r"\s+", " ", name)).replace(r"\ ", r"\s+")
                if code.count(".") == 1:
                    rx2 = re.compile(rf"(?m)^###\s+{re.escape(code)}\s+{nm}\s*$")
                else:
                    rx2 = re.compile(rf"(?m)^(?:-\s+|\|\s*){re.escape(code)}\s+{nm}\s*(?:\||→|$)")
                if not rx2.search(pages[domain]):
                    rep.add("WARN", Path(pages[domain + "@path"]), 0, f"자격증 맵 명칭 불일치({kind}): {code} — Outline: {name[:80]} ({tsv.name})")
    return checked


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description="Security KB 정적 점검")
    ap.add_argument("paths", nargs="*", help="점검할 파일/폴더 (생략 시 공개 문서 전체)")
    ap.add_argument("--no-style", action="store_true", help="표준 문서명 이탤릭 점검 끄기")
    ap.add_argument("--no-summary", action="store_true", help="SUMMARY.md 점검 끄기")
    ap.add_argument("--todo", action="store_true", help="'(작성 예정)' 위치 나열")
    ap.add_argument("--errors-only", action="store_true", help="ERROR만 출력")
    ap.add_argument("--no-cert", action="store_true", help="자격증 맵 누락 점검 끄기")
    a = ap.parse_args()

    files: list[Path] = []
    if a.paths:
        for raw in a.paths:
            q = (ROOT / raw) if not os.path.isabs(raw) else Path(raw)
            files += sorted(q.rglob("*.md")) if q.is_dir() else [q]
    else:
        files = public_docs()

    rep = Report()
    for f in files:
        if f.exists():
            check_file(f, rep, style=not a.no_style, todo=a.todo)
        else:
            rep.add("ERROR", f, 0, "파일 없음")
    if not a.no_summary:
        check_summary(rep)
        if a.paths:  # 범위 지정 시 SUMMARY 미등록 경고도 범위 안으로 제한
            scope = {rel(f) for f in files}
            rep.items = [i for i in rep.items if not (i[3].startswith("SUMMARY.md에 등록") and i[1] not in scope)]

    cert_checked = 0
    if not a.no_cert and (not a.paths or any("certifications" in Path(r).as_posix() for r in a.paths)):
        cert_checked = check_cert_maps(rep)

    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    for level, path, line, msg in sorted(rep.items, key=lambda i: (order[i[0]], i[1], i[2])):
        if a.errors_only and level != "ERROR":
            continue
        loc = f"{path}:{line}" if line else path
        print(f"{level:5} {loc}: {msg}")
    if cert_checked:
        print(f"\n자격증 맵 번호 {cert_checked}개 점검")
    print(f"\n검사 파일 {len(files)}개 | ERROR {rep.count('ERROR')} | WARN {rep.count('WARN')} | INFO {rep.count('INFO')}")
    return 1 if rep.count("ERROR") else 0


if __name__ == "__main__":
    sys.exit(main())
