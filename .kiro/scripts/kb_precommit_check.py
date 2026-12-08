#!/usr/bin/env python3
"""커밋·푸시 전 PII·신원 점검 (rules-privacy, rules-git).

점검 항목
  1. 커밋 신원(author/committer)이 허용 신원인가 — 값은 출력하지 않고 OK/NG만
  2. core.hooksPath 가 .githooks 인가
  3. 대상 변경에 비밀정보 의심 파일명이 있는가 (.env, *.pem, *.key, id_rsa, credentials 등)
  4. 추가된 줄에 PII 의심 패턴이 있는가 — 이메일(허용 noreply·example 도메인·예약 TLD .example 제외),
     사용자 홈 경로(C:\\Users\\..., /Users/..., /home/...), 휴대전화 번호
  5. (선택) --message 로 받은 커밋 메시지에 같은 패턴이 있는가
  6. 스테이징된 공개 문서의 kb_check — ERROR는 문제(NG), 용어 WARN(영어 병기 누락·이형 표기)은 경고로 보고

발견 값은 마스킹해서만 출력한다 (예: s***@g***).

사용 예:
  python .kiro/scripts/kb_precommit_check.py                       # 스테이징된 변경
  python .kiro/scripts/kb_precommit_check.py --message "docs(x): ..."
  python .kiro/scripts/kb_precommit_check.py --range origin/main..HEAD   # 푸시 전 (커밋 신원 포함)
  python .kiro/scripts/kb_precommit_check.py --file a.md b.py           # 특정 파일 전체 내용

종료 코드: 문제가 있으면 1, 없으면 0.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ALLOWED_NAME = "secututor"
ALLOWED_EMAIL = "secututor@users.noreply.github.com"
ALLOWED_URL_USER = "secututor@github.com"  # push URL의 사용자 부분 (https://secututor@github.com/...)
# example.com/.org/.net, 예약 최상위 도메인 .example (문서 예시용, RFC 2606)
SAFE_EMAIL_DOMAINS = ("users.noreply.github.com", "example.com", "example.org", "example.net", ".example")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HOME_RE = re.compile(r"(?i)(?:[A-Z]:[\\/]+Users[\\/]+|/Users/|/home/)([A-Za-z0-9._-]+)")
PHONE_RE = re.compile(r"(?<!\d)01[016789][-. ]?\d{3,4}[-. ]?\d{4}(?!\d)")
SECRET_NAME_RE = re.compile(r"(?i)(^|/)(\.env(\..*)?|.*\.(pem|key|p12|pfx|jks)|id_(rsa|ed25519|ecdsa)|credentials(\.json)?|secrets?\.(json|ya?ml))$")
PLACEHOLDER_USERS = {"<user>", "user", "username", "<username>", "you", "name", "%username%", "$user"}


def git(*args: str) -> str:
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} 실패: {r.stderr.strip()[:200]}")
    return r.stdout


def mask(s: str) -> str:
    if "@" in s:
        u, d = s.split("@", 1)
        return f"{u[:1]}***@{d[:1]}***"
    return s[:1] + "***" if len(s) > 1 else "***"


def scan_text(label: str, text: str, problems: list[str]) -> None:
    for e in EMAIL_RE.findall(text):
        if e.lower() in (ALLOWED_EMAIL, ALLOWED_URL_USER) or e.lower().endswith(SAFE_EMAIL_DOMAINS):
            continue
        problems.append(f"{label}: 이메일 의심 {mask(e)}")
    for u in HOME_RE.findall(text):
        if u.lower() in PLACEHOLDER_USERS or u.startswith(("$", "%", "<", "{", ".")):
            continue
        problems.append(f"{label}: 사용자 홈 경로 의심 (계정명 {mask(u)})")
    for ph in PHONE_RE.findall(text):
        problems.append(f"{label}: 전화번호 의심 {ph[:3]}-****-****")


def ident_ok(ident: str) -> bool:
    # "Name <email> 1700000000 +0900"
    m = re.match(r"^(.*?) <([^>]*)>", ident.strip())
    return bool(m) and m.group(1) == ALLOWED_NAME and m.group(2) == ALLOWED_EMAIL


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description="커밋·푸시 전 PII·신원 점검")
    ap.add_argument("--message", help="제안 커밋 메시지도 점검")
    ap.add_argument("--range", help="커밋 범위 점검 (예: origin/main..HEAD). 생략 시 스테이징 변경")
    ap.add_argument("--file", nargs="+", help="지정 파일 전체 내용도 점검 (미추적 새 파일 사전 점검용)")
    a = ap.parse_args()

    problems: list[str] = []
    warnings: list[str] = []

    # 1. 현재 신원
    for kind in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        try:
            ok = ident_ok(git("var", kind))
        except RuntimeError:
            ok = False
        print(f"[{'OK' if ok else 'NG'}] {kind} = 허용 신원 여부")
        if not ok:
            problems.append(f"{kind}: 허용 신원이 아님 (값은 표시하지 않음)")

    # 2. 훅 경로
    try:
        hp = git("config", "--get", "core.hooksPath").strip()
    except RuntimeError:
        hp = ""
    print(f"[{'OK' if hp == '.githooks' else 'WARN'}] core.hooksPath = .githooks")
    if hp != ".githooks":
        warnings.append("core.hooksPath 미설정 — 사용자에게 `git config core.hooksPath .githooks` 실행 요청")

    # 3·4. 변경 내용
    if a.range:
        names = git("diff", "--name-only", a.range).split()
        diff = git("diff", "-U0", a.range)
        for line in git("log", "--format=%an <%ae>|%cn <%ce>", a.range).splitlines():
            au, co = line.split("|", 1)
            if not (ident_ok(au) and ident_ok(co)):
                problems.append("범위 안 커밋에 허용되지 않은 신원 있음 (값은 표시하지 않음)")
                break
        for msg in git("log", "--format=%B%x00", a.range).split("\x00"):
            scan_text("커밋 메시지", msg, problems)
    else:
        names = git("diff", "--cached", "--name-only").split()
        diff = git("diff", "--cached", "-U0")
        if not names:
            warnings.append("스테이징된 파일 없음")
    print(f"[INFO] 대상 파일 {len(names)}개")

    for n in names:
        if SECRET_NAME_RE.search(n):
            problems.append(f"비밀정보 의심 파일: {n}")

    cur = "?"
    for line in diff.splitlines():
        if line.startswith("+++ "):
            cur = line[6:] if line.startswith("+++ b/") else line[4:]
            continue
        if line.startswith("+") and not line.startswith("+++"):
            scan_text(cur, line[1:], problems)

    if a.message:
        scan_text("제안 커밋 메시지", a.message, problems)
    for f in a.file or []:
        if SECRET_NAME_RE.search(f.replace("\\", "/")):
            problems.append(f"비밀정보 의심 파일: {f}")
        with open(f, encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh, 1):
                scan_text(f"{f}:{i}", line, problems)

    # 6. 스테이징된 공개 문서 품질 (--range·--file 모드에서는 건너뜀)
    if not a.range and not a.file:
        try:
            import kb_hook_stop
            docs = kb_hook_stop.changed_public_docs(staged_only=True)
            errs, terms = kb_hook_stop.check(docs)
            print(f"[INFO] 공개 문서 점검 {len(docs)}개: ERROR {len(errs)}, 용어 WARN {len(terms)}")
            for e in errs:
                problems.append("kb_check " + e)
            for t in terms[:20]:
                warnings.append("kb_check " + t)
            if len(terms) > 20:
                warnings.append(f"kb_check 용어 WARN 외 {len(terms) - 20}건")
        except Exception as ex:
            warnings.append(f"공개 문서 점검 실행 실패: {ex}")

    for w in warnings:
        print(f"[WARN] {w}")
    for p in dict.fromkeys(problems):
        print(f"[NG] {p}")
    print("결과:", "문제 없음" if not problems else f"문제 {len(set(problems))}건 — 커밋/푸시 전에 사용자에게 알리고 정리")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
