"""Core helpers for building idea permutations."""

from dataclasses import dataclass
from random import choice
from textwrap import dedent
from typing import List


@dataclass
class IdeaVariant:
    tactic: str
    domain: str
    stack: List[str]
    hook: str
    vibe: str


class IdeaGenerator:
    """Lightweight stateful generator for idea sparks."""

    def __init__(self):
        self.tactics = ["tool", "bot", "data", "signal", "forge", "script"]
        self.domains = ["web", "trade", "scientific", "ai", "bot", "learning"]
        self.stacks = [
            ["FastAPI", "Postgres", "Svelte"],
            ["Rust", "Tauri", "SQLite"],
            ["Python", "Cypress", "DuckDB"],
            ["TypeScript", "Supabase", "Tailwind"],
        ]
        self.hooks = [
            "turn late-night notes into focused micro-briefs",
            "score each draft for novelty and shareability",
            "bundle a quick proof-of-concept checklist",
            "blend storytelling with data to keep the idea human",
        ]
        self.vibes = ["cozy", "experimental", "practical", "exploratory"]

    def spin(self) -> IdeaVariant:
        """Generate a random idea variant for CLI or notes."""

        tactic = choice(self.tactics)
        domain = choice(self.domains)
        stack = choice(self.stacks)
        hook = choice(self.hooks)
        vibe = choice(self.vibes)
        return IdeaVariant(tactic=tactic, domain=domain, stack=stack, hook=hook, vibe=vibe)

    def format_variant(self, variant: IdeaVariant) -> str:
        stack_str = ", ".join(variant.stack)
        return dedent(
            f"""
            Idea: {variant.tactic.title()} Signal in {variant.domain.title()}
            Stack: {stack_str}
            Hook: {variant.hook}
            Mood: {variant.vibe}
            """
        ).strip()
