"""Simple smoke tests for the idea generator."""

from src.idea_generator import IdeaGenerator


def test_spin_returns_variant():
    generator = IdeaGenerator()
    variant = generator.spin()

    assert variant.tactic in generator.tactics
    assert variant.domain in generator.domains
    assert len(variant.stack) == 3
    assert isinstance(variant.hook, str)
    assert isinstance(variant.vibe, str)
