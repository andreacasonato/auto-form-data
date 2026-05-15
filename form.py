#!/usr/bin/env python3
"""
Form Filler: copy personal info fields to clipboard on demand.

Usage:
    python3 form.py <field>
    python3 form.py --list

Examples:
    python3 form.py email
    python3 form.py phone
    python3 form.py --list
"""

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

    # nargs="?" makes field optional so --list can work without it
    parser.add_argument(
        "field",
        nargs="?",
        help="Field to copy, e.g. email, phone, address"
    )

    # --list flag to print all available fields
    parser.add_argument(
        "--list",
        action="store_true",
        help="Show all available fields"
    )

    args = parser.parse_args()

    data = load_data()
    if not data:
        return

    # If --list was passed, print all fields and exit
    if args.list:
        print("Available fields:")
        for key, value in data.items():
            print(f"  {key}: {value}")
        return

    # If no field was given and no --list flag, print usage hint
    if not args.field:
        print("Please provide a field name or use --list to see all fields.")
        return

    value = data.get(args.field.lower())

    if value is None:
        available = ", ".join(data.keys())
        print(f"Field '{args.field}' not found.")
        print(f"Available fields: {available}")
        return

    pyperclip.copy(value)
    print(f"Copied {args.field}: {value}")


if __name__ == "__main__":
    main()

