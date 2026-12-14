#!/usr/bin/env python3
"""용어집 후보 수집 — 다른 문서에서는 영어를 병기했는데 이 문서에서는 빠진 용어 찾기 (rules-authoring 5절).

`kb_terms.py`는 `ai/term-glossary.tsv`에 있는 용어만 본다. 새 하위영역을 쓰는 동안 용어집을 늘리지 않으면
그 영역의 고유 용어가 점검 밖에 남는다. 이 스크립트는 공개 문서에 이미 있는 `한글(English)` 쌍을 모아,
용어집에 없는 용어 가운데 **어떤 문서에는 영어가 있고 어떤 문서에는 없는 것**을 후보로 보여 준다.

후보는 자동으로 넣지 않는다. 문맥을 읽고(뜻이 여럿인 말, 음역어, 법령 용어는 제외) 확정한 것만
`ai/term-glossary.tsv`에 추가한 뒤 `kb_terms.py` dry-run → `--apply` 한다(kb-terms 스킬 A).

사용 예:
  python .kiro/scripts/kb_terms_harvest.py cloud-security                 # 이 범위 문서의 누락 후보
  python .kiro/scripts/kb_terms_harvest.py ai-security --source all       # 병기 쌍은 저장소 전체에서 수집
  python .kiro/scripts/kb_terms_harvest.py cloud-security --min-pairs 3   # 병기 사례가 3번 이상인 것만
  python .kiro/scripts/kb_terms_harvest.py cloud-security --show 5        # 후보마다 누락 문서 5개까지

출력 열: 누락 문서 수 / 병기 문서 수 / 한글 / 가장 많이 쓴 영어 / 누락 문서 예.
한계: 병기 쌍은 정규식으로 잡으므로 앞말이 붙은 구(예: "시스템의 접근 통제")는 뒷부분 1~3어절로 나눠
후보를 만든다. 한 어절 일반어(관리·정책·영역)가 함께 나오면 무시한다.
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_terms as K  # noqa: E402

ROOT = K.ROOT
PAIR = re.compile(
    r"([\uac00-\ud7a3]+(?: [\uac00-\ud7a3]+){0,3})"          # 한글 1~4어절
    r"\((?:[A-Z][A-Za-z0-9]*:)?([A-Za-z][A-Za-z0-9\-' /&.]+?)(?:\([^)]*\))?[,)]"  # (English ...) 또는 (ABBR:English)
)
ABBR_ONLY = re.compile(r"[A-Z0-9\-&.]{1,8}")
# 한 어절 일반어 — 앞말과 함께 잡혀 후보가 되기 쉬운 말
GENERIC = {
    "관리", "정책", "영역", "대상", "위험", "설정", "접근", "검증", "포함", "감사", "분리", "목록", "인프라", "역할",
    "기록", "데이터", "암호화", "기준", "서비스", "계정", "분류", "시험", "처리", "관계", "사고", "경계", "주체",
    "안전", "흐름", "삭제", "기법", "평가", "모델", "보존", "저장", "규칙", "탐지", "폐기", "인증서", "관리자",
    "검사", "가능성", "권한", "대응", "암호", "추적", "서버", "소유자", "차이", "교체", "비밀", "제외", "연산",
    "코드", "탈취", "분산", "학습", "발견", "프로그램", "강화", "기간", "방어", "거부", "프레임워크", "공급자",
    "모니터링", "통제", "이동", "제어", "확장", "가장", "엔드포인트", "잠금", "전략", "모드", "요구사항",
    "그룹", "보고서", "엔진", "교환", "계산", "증명", "연속성", "조정", "컴퓨팅", "추출", "평면", "탈출",
    "등록부", "수용", "표면", "수임", "허브", "대입", "위생", "복합", "컴퓨터", "인젝션", "테넌시", "준비도",
}


def public_files(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        q = ROOT / raw
        out += sorted(q.rglob("*.md")) if q.is_dir() else [q]
    return [p for p in out if p.exists()]


def read(p: Path) -> str:
    return p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")


def collect_pairs(files: list[Path]) -> dict[str, collections.Counter]:
    cand: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for p in files:
        for _, line in K.body_lines(read(p)):
            for m in PAIR.finditer(line):
                en = m.group(2).strip()
                if ABBR_ONLY.fullmatch(en):
                    continue  # 약어만 있는 괄호는 약어 풀이 규칙 대상
                words = m.group(1).split(" ")
                for k in range(1, min(3, len(words)) + 1):
                    ko = " ".join(words[-k:])
                    if len(ko.replace(" ", "")) < 2 or ko in GENERIC:
                        continue
                    cand[ko][en] += 1
    return cand


def term_regex(ko: str) -> re.Pattern:
    return re.compile(
        r"(?<![\uac00-\ud7a3])" + re.escape(ko)
        + r"(?:(?![\uac00-\ud7a3])|(?=" + "|".join(K.PARTICLES) + "))"
    )


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description="용어집 후보 수집 (병기 불일치 용어)")
    ap.add_argument("paths", nargs="+", help="점검할 공개 문서 폴더·파일 (예: cloud-security)")
    ap.add_argument("--source", choices=["scope", "all"], default="scope",
                    help="병기 쌍을 모을 범위: scope=점검 범위, all=공개 문서 전체 (기본 scope)")
    ap.add_argument("--min-pairs", type=int, default=2, help="같은 영어로 병기된 사례 최소 수 (기본 2)")
    ap.add_argument("--show", type=int, default=3, help="후보마다 보여 줄 누락 문서 수 (기본 3)")
    a = ap.parse_args()

    scope = public_files(a.paths)
    source = scope if a.source == "scope" else public_files(K.PUBLIC_DIRS + K.PUBLIC_FILES)
    glossary = {ko for ko, _, _ in K.load_glossary()}
    texts = {p: read(p) for p in scope}
    bodies = {p: K.mask("\n".join(l for _, l in K.body_lines(t))) for p, t in texts.items()}

    rows = []
    for ko, counter in collect_pairs(source).items():
        if ko in glossary:
            continue
        en, n = counter.most_common(1)[0]
        if n < a.min_pairs:
            continue
        rx = term_regex(ko)
        have, miss = 0, []
        for p, body in bodies.items():
            if not rx.search(body):
                continue
            if en.lower() in texts[p].lower():
                have += 1
            else:
                miss.append(p.relative_to(ROOT).as_posix())
        if miss and have:
            rows.append((len(miss), have, ko, en, miss))

    rows.sort(key=lambda r: (-r[0], -r[1], r[2]))
    for nmiss, nhave, ko, en, miss in rows:
        more = f" 외 {nmiss - a.show}" if nmiss > a.show else ""
        print(f"{nmiss}\t{nhave}\t{ko}\t{en}\t{', '.join(miss[:a.show])}{more}")
    print(f"\n후보 {len(rows)}개 (누락 문서 수 / 병기 문서 수 / 한글 / 영어 / 누락 문서)")
    print("문맥을 확인해 확정한 것만 ai/term-glossary.tsv에 추가 → kb_terms.py dry-run → --apply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
