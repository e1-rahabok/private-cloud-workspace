"""The mandatory core of CLAUDE.md stays short, and each of its rules names its check (the rules trim, R-WS-041).

    python tools/core_rules.py            # exit 1 when the core is too long or a rule has no check
    python tools/core_rules.py --print    # print the rules; the hook runs it at every prompt

Limits: at most 38 lines that are not blank, at most 818 words (the size of the core on 2026-12-05: a new rule means removing or merging one), and every numbered rule holds "Checked by:".
The limits are here so the core cannot grow back without a visible change to this file.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_LINES = 38
MAX_WORDS = 818
RULE = re.compile(r"^\d+\. ")


def problems(text: str) -> list[str]:
    out = []
    lines = [l for l in text.splitlines() if l.strip()]
    if len(lines) > MAX_LINES:
        out.append(f"CLAUDE.md has {len(lines)} lines that are not blank; the core allows {MAX_LINES}")
    words = len(text.split())
    if words > MAX_WORDS:
        out.append(f"CLAUDE.md has {words} words; the core allows {MAX_WORDS}")
    rules = [l for l in lines if RULE.match(l)]
    if not rules:
        out.append("CLAUDE.md has no numbered rule")
    out += [f"rule without 'Checked by:': {l[:60]}" for l in rules if "Checked by:" not in l]
    return out


def rules_text(text: str) -> str:
    return "\n".join(l for l in text.splitlines() if RULE.match(l))


def main(argv: list[str]) -> int:
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    if argv == ["--print"]:
        print("Mandatory rules of CLAUDE.md, read again at every prompt:\n" + rules_text(text))
        return 0
    found = problems(text)
    for p in found:
        print(f"FAIL {p}")
    print(f"core: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
