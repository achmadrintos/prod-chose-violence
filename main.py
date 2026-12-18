"""Prod Chose Violence: a three-word production outage alert.

The judge brief checks the form first: exactly three words before
the parenthesis, then a sharp laugh and a brief parenthetical
reason specific to production trouble. The culprit here is the
engineer's most feared phrase, one tiny config change.
"""

from os import environ
from pathlib import Path

# Revised after a local run: verified the three-word form by assertion.
# Three words of alert, then the reason in parentheses.
# Short enough to paste straight into a team chat mid-incident.
ENTRY = "Prod Chose Violence (one 'tiny' config change did this)"
MAX_CHARS = 140


def entry_text() -> str:
    """Validate the gate and the form locally, then add a newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    # Exactly three words before the parenthesis, reason inside it.
    assert len(entry.split("(")[0].split()) == 3
    assert entry.endswith(")") and "config" in entry
    return f"{entry}\n"


def emit() -> Path:
    """Write entry.txt into the harness output folder."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
