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

    # Look up the requested field in the dictionary
    # .get() returns None if the key doesn't exist, instead of crashing
    # .lower() so "Email" and "email" both work
    value = data.get(args.field.lower())

    # If field doesn't exist, tell the user clearly
    if value is None:
        print(f"Field '{args.field}' not found in data.json.")
        return

    # Copy the value to clipboard
    pyperclip.copy(value)
    print(f"Copied {args.field}: {value}")


if __name__ == "__main__":
    main()