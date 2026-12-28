#!/usr/bin/env python3
"""Game intro — collect and confirm a player's starting profile.

Asks for the player's age, name, and experience level (the original
three questions), validates each answer, and prints a confirmed
profile card with a suggested starting difficulty. Answers can also be
passed as command-line flags for scripting or testing.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

LEVELS = ("beginner", "intermediate", "advanced", "expert")
MIN_AGE = 1
MAX_AGE = 120
MAX_NAME_LENGTH = 60

# Suggested starting difficulty per experience level.
_DIFFICULTY = {
    "beginner": "Easy",
    "intermediate": "Normal",
    "advanced": "Hard",
    "expert": "Nightmare",
}


@dataclass(frozen=True)
class PlayerProfile:
    """A validated player profile."""

    name: str
    age: int
    level: str

    @property
    def suggested_difficulty(self) -> str:
        return _DIFFICULTY[self.level]

    def card(self) -> str:
        return "\n".join(
            [
                "--- Player Profile ---",
                f"Name  : {self.name}",
                f"Age   : {self.age}",
                f"Level : {self.level.capitalize()}",
                f"Suggested difficulty: {self.suggested_difficulty}",
                "Your information has been confirmed.",
            ]
        )


def validate_name(raw: str) -> str:
    """Return the trimmed name, or raise ValueError if it is unusable."""
    name = " ".join(str(raw).split())
    if not name:
        raise ValueError("name must not be empty")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(f"name must be at most {MAX_NAME_LENGTH} characters")
    return name


def validate_age(raw: str | int) -> int:
    """Return the age as an int, or raise ValueError if out of range."""
    try:
        age = int(str(raw).strip())
    except ValueError:
        raise ValueError(f"age must be a whole number, got {raw!r}") from None
    if not MIN_AGE <= age <= MAX_AGE:
        raise ValueError(f"age must be between {MIN_AGE} and {MAX_AGE}, got {age}")
    return age


def normalize_level(raw: str) -> str:
    """Return the canonical level name, or raise ValueError if unknown."""
    level = str(raw).strip().lower()
    if level not in LEVELS:
        raise ValueError(f"level must be one of {', '.join(LEVELS)}, got {raw!r}")
    return level


def build_profile(name: str, age: str | int, level: str) -> PlayerProfile:
    """Validate raw answers and build a :class:`PlayerProfile`."""
    return PlayerProfile(
        name=validate_name(name),
        age=validate_age(age),
        level=normalize_level(level),
    )


def _prompt_until_valid(question: str, validate, attempts: int = 3):
    """Prompt up to *attempts* times until *validate* accepts the answer."""
    for attempt in range(attempts):
        answer = input(question)
        try:
            return validate(answer)
        except ValueError as exc:
            print(f"  {exc}")
            if attempt == attempts - 1:
                raise
    raise AssertionError("unreachable")  # pragma: no cover


def collect_profile_interactively() -> PlayerProfile:
    """Ask the three original questions, re-prompting on bad input."""
    print("Welcome! Let's set up your player profile.")
    age = _prompt_until_valid("Enter your age: ", validate_age)
    name = _prompt_until_valid("Enter your name: ", validate_name)
    level = _prompt_until_valid(
        f"Enter your level ({'/'.join(LEVELS)}): ", normalize_level
    )
    return PlayerProfile(name=name, age=age, level=level)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Collect and confirm a player's starting profile."
    )
    parser.add_argument("--name", help="player name")
    parser.add_argument("--age", help="player age (whole number)")
    parser.add_argument("--level", help=f"one of: {', '.join(LEVELS)}")
    args = parser.parse_args(argv)

    try:
        if args.name is None and args.age is None and args.level is None:
            profile = collect_profile_interactively()
        elif None in (args.name, args.age, args.level):
            parser.error("--name, --age, and --level must be given together")
        else:
            profile = build_profile(args.name, args.age, args.level)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except EOFError:
        print("error: input ended before the profile was complete", file=sys.stderr)
        return 2

    print(profile.card())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
