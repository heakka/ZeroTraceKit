"""Generate quick todo items from the latest idea."""

from textwrap import indent

from src.historian import last_entry
from src.idea_generator import IdeaGenerator


def build_tasks(variant_text: str) -> str:
    snippet = variant_text.splitlines()[1] if variant_text else "no idea yet"
    tasks = [
        "Outline a personal proof of concept",
        "Note how I might demo it to friends",
        "Sketch the simplest MVP I could build",
    ]
    return "\n".join(f"- {task}" for task in tasks)


def main() -> None:
    generator = IdeaGenerator()
    variant = generator.spin()
    formatted = generator.format_variant(variant)
    tasks = build_tasks(formatted)

    note = f"Tasks for: {formatted.splitlines()[0]}\n{tasks}" if formatted else ""
    print(note)


if __name__ == "__main__":
    main()
