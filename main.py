#!/usr/bin/env python3
"""Emit the one-sentence instant noodle upgrade for the make.fun harness."""

from pathlib import Path

LINE = (
    "Bloom the seasoning packet in a spoonful of sizzling chili crisp, "
    "then toss the hot noodles until every springy strand glistens with "
    "garlicky, tingling heat and crunchy chile."
)
LIMIT = 180


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the sentence must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("the upgrade must be exactly one sentence")
    if "chili crisp" not in cleaned or "noodles" not in cleaned:
        raise ValueError("the chili crisp bloom went missing")
    if "springy strand" not in cleaned:
        raise ValueError("the texture beat went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
