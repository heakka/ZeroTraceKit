"""Backbone for combining tactics and domains."""

TACTICS = ["tool", "bot", "data", "script", "signal", "forge"]
DOMAINS = ["web", "trade", "scientific", "ai", "bot", "learning"]

class IdeaGenerator:
    """Simplest structure until real logic is added."""

    def __init__(self):
        self.tactics = TACTICS
        self.domains = DOMAINS

    def next_pair(self):
        return self.tactics[0], self.domains[0]
