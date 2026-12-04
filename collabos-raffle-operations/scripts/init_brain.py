#!/usr/bin/env python3
"""Create missing private Brain files without replacing existing memory."""
import argparse
from pathlib import Path


def initialize(destination):
    skill_root = Path(__file__).resolve().parents[1]
    destination = Path(destination).expanduser().resolve()
    if destination == skill_root or skill_root in destination.parents:
        raise ValueError("Choose a private persistent location outside the installed skill.")
    destination.mkdir(parents=True, exist_ok=True)
    result = {}
    for name in ("AGENTS.md", "me.md", "ignore.md", "brief.md"):
        content = (skill_root / "assets" / "brain" / name).read_text(encoding="utf-8")
        try:
            with (destination / name).open("x", encoding="utf-8") as output:
                output.write(content)
            result[name] = "created"
        except FileExistsError:
            if not (destination / name).is_file():
                raise ValueError(f"Expected a memory file: {destination / name}")
            result[name] = "preserved"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", help="Absolute path to a private persistent Brain folder")
    args = parser.parse_args()
    try:
        for name, status in initialize(args.destination).items():
            print(f"{name}: {status}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Brain setup failed: {error}\n")
