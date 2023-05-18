"""Simple notebook view over the idea log."""

from collections import Counter
from typing import Iterable

from .historian import read_entries


class Notebook:
    """Loosely groups entries so I can see recurring patterns."""

    def __init__(self) -> None:
        self.entries = read_entries()

    def recent_entries(self, limit: int = 3) -> Iterable[str]:
        return self.entries[-limit:]

    def recurring_themes(self) -> Counter:
        themes = Counter()
        for entry in self.entries:
            if "Idea:" in entry:
                themes.update([entry.split("Idea:", 1)[1].strip().split()[0]])
        return themes

    def summary(self) -> str:
        count = len(self.entries)
        themes = ", ".join(f"{theme}({cnt})" for theme, cnt in self.recurring_themes().most_common(3))
        return f"{count} saved drafts; top themes: {themes}" if themes else f"{count} saved drafts"
