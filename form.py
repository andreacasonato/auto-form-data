#!/usr/bin/env python3
"""Form Filler: copy personal info fields to clipboard on demand."""

import argparse
import json
from pathlib import Path
import pyperclip


def load_data() -> dict:
    data_path = Path(__file__).parent / "data.json"
    if not data_path.exists():
        print("Error: data.json not found. Create it first.")
        return {}
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(
        description="Copy a personal info field to clipboard."
    )
    parser.add_argument(
        "field",
        help="Field to copy, e.g. email, phone, address"
    )
    args = parser.parse_args()

    data = load_data()
    if not data:
        return

    value = data.get(args.field.lower())

    if value is None:
        # Show available fields instead of a generic error
        available = ", ".join(data.keys())
        print(f"Field '{args.field}' not found.")
        print(f"Available fields: {available}")
        return

    pyperclip.copy(value)
    print(f"Copied {args.field}: {value}")


if __name__ == "__main__":
    main()