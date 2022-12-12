"""Helpers for reading the idea log that Midnight Signal Forge keeps."""

from pathlib import Path
from typing import List

LOG_PATH = Path("notes/idea_log.md")


def read_entries() -> List[str]:
    """Return each entry starting with its header line."""

    if not LOG_PATH.exists():
        return []

    raw = LOG_PATH.read_text(encoding="utf-8").splitlines()
    grouped: List[str] = []
    current: List[str] = []

    for line in raw:
        if line.startswith("## "):
            if current:
                grouped.append("\n".join(current))
            current = [line]
        elif current:
            current.append(line)
    if current:
        grouped.append("\n".join(current))
    return grouped


def last_entry() -> str:
    entries = read_entries()
    return entries[-1] if entries else "No idea drafts yet."


def entry_count() -> int:
    return len(read_entries())
