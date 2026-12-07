"""reel-idea-engine — rule-based reel ideas from trend mechanics.

Takes the mechanic of each trend (the shape, not the subject) and
makes exactly 5 unique ideas. No LLM, no API key: the mechanics and
presentations come from verified trend research, and every twist
changes the meaning, the ending, or the presentation. Pure Python,
no dependencies, no network.
"""

from .ideas import (
    IDEA_TEMPLATES,
    MECHANICS,
    PRESENTATIONS,
    describe_mechanic,
    make_ideas,
    pick_best,
    pick_by_number,
)

__all__ = [
    "IDEA_TEMPLATES",
    "MECHANICS",
    "PRESENTATIONS",
    "describe_mechanic",
    "make_ideas",
    "pick_best",
    "pick_by_number",
]

__version__ = "0.1.0"
