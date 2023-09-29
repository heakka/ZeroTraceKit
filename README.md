# Midnight Signal Forge

Midnight Signal Forge is a solo-crafted CLI utility that helps me capture sparks of project ideas whenever inspiration hits during late-night programming sessions. It mixes deterministic scaffolding with random prompts to produce project briefs, tech stack pairings, and follow-up tasks so each idea feels deliberately built.

## Why this exists
- Capture fleeting ideas without losing momentum.
- Keep a log of idea variants that can later become full-blown prototypes.
- Encourage iterating on concepts at a human pace, acknowledging that solo work takes time.

## What’s inside
- A generator that combines tactics (e.g., `bot`, `data`, `tool`) with domains (`ai`, `science`, `web`, `trade`).
- A CLI for seeding a new idea, reviewing the last few drafts, and syncing with a lightweight notes file.
- Scripts that help prepare follow-up TODOs or share drafts via a pseudo-email template.

I’ll keep adding functionality to this repo one step at a time, committing like real-life hobby work: measured, deliberate, and sometimes late in the night. This README will grow with the project, too.

## CLI workflow

- `forge`: default command to generate an idea and append it to `notes/idea_log.md`.
- `preview`: format an idea without logging it.
- `last`: replay the last drafted entry when I need a reminder of the tone.
- `stats`: report how many drafts are stored.

## Supporting scripts

- `scripts/idea_mailer.py`: turns the latest entry into a follow-up-style note so I can read it as if I emailed myself.
- `scripts/todo_builder.py`: converts a drafted idea into a short task list that keeps me honest about next steps.

## Testing

- `tests/test_idea_generator.py` is a quick smoke test to ensure the generator keeps emitting structured variants as the data evolves.
