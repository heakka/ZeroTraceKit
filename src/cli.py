"""Lightweight CLI for Midnight Signal Forge."""

from argparse import ArgumentParser
from datetime import datetime
from pathlib import Path

from .historian import entry_count, last_entry
from .idea_generator import IdeaGenerator

LOG_PATH = Path("notes/idea_log.md")


def record_variant(text: str) -> None:
    """Append a nicely formatted entry to the idea log."""

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.utcnow().isoformat()
    with LOG_PATH.open("a", encoding="utf-8") as log_file:
        log_file.write(f"\n## {timestamp}\n{text}\n")


def main() -> None:
    parser = ArgumentParser("Midnight Signal Forge")
    parser.add_argument("command", choices=["forge", "preview", "last", "stats"], nargs="?", default="forge")
    parser.add_argument("--dry-run", action="store_true", help="Show the draft without logging it.")
    args = parser.parse_args()

    if args.command == "last":
        print(last_entry())
        return

    if args.command == "stats":
        print(f"{entry_count()} drafts logged so far.")
        return

    generator = IdeaGenerator()
    variant = generator.spin()
    formatted = generator.format_variant(variant)

    if args.command == "preview" or args.dry_run:
        print(formatted)
        return

    record_variant(formatted)
    print("Saved new signal draft.")
