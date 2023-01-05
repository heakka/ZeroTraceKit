# Running Midnight Signal Forge

Mind the fact that this tool is meant for late-night idea capture. The CLI exposes a couple of useful commands:
- `forge` (default) generates a fresh idea, formats it nicely, and appends it to `notes/idea_log.md`.
- `preview` prints the formatted idea to the console without touching the log.
- `last` replays the last recorded idea draft so you can check tone or wording.
- `stats` reports how many drafts are stored so far.

There is also a `--dry-run` flag that works alongside `forge` if you want to verify an idea before committing it to the log. Each entry is stamped with UTC time so the log traces a realistic solo timeline.
