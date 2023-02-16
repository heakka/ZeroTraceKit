"""Lightweight tool to turn the latest draft into a follow-up note."""

from textwrap import dedent

from src.historian import last_entry


def render_note(entry: str) -> str:
    lines = entry.splitlines()
    summary = lines[1] if len(lines) > 1 else entry
    return dedent(
        f"""
        Subject: Thinking about {summary}

        Hi self,

        I captured this idea while tinkering late tonight:
        {entry}

        Next step: sketch a micro-prototype or stack proof.
        """
    ).strip()


if __name__ == "__main__":
    note = render_note(last_entry())
    print(note)
