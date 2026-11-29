from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MARKDOWN_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")

PRIVATE_VOCAB_RE = re.compile(
    r"\b("
    r"eisv|basins?|coherence|coherent|propriocept\w*|dialectic\w*|cirs|"
    r"ode_fallback|void|verdicts?|residents?"
    r")\b",
    re.IGNORECASE,
)


def _visible_prose(markdown: str) -> str:
    cleaned = FENCED_CODE_RE.sub(
        lambda m: "\n" * m.group(0).count("\n"),
        markdown,
    )
    cleaned = INLINE_CODE_RE.sub("", cleaned)
    return MARKDOWN_LINK_RE.sub(r"\1", cleaned)


def test_readme_keeps_front_door_plain_vocabulary() -> None:
    readme = _visible_prose((REPO_ROOT / "README.md").read_text(encoding="utf-8"))
    hits = [
        (idx, match.group(0), line.strip())
        for idx, line in enumerate(readme.splitlines(), start=1)
        if (match := PRIVATE_VOCAB_RE.search(line))
    ]
    assert hits == [], f"README.md leaked private UNITARES vocabulary: {hits}"
