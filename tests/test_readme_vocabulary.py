from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

PRIVATE_VOCAB_RE = re.compile(
    r"\b("
    r"eisv|basins?|coherence|propriocept\w*|dialectic|cirs|ode_fallback|void|"
    r"verdicts?|residents?"
    r")\b",
    re.IGNORECASE,
)


def test_readme_keeps_front_door_plain_vocabulary() -> None:
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    hits = [
        (idx, match.group(0), line.strip())
        for idx, line in enumerate(readme.splitlines(), start=1)
        if (match := PRIVATE_VOCAB_RE.search(line))
    ]
    assert hits == [], f"README.md leaked private UNITARES vocabulary: {hits}"
