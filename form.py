#!/usr/bin/env python3
"""Form Filler: copy personal info fields to clipboard on demand."""

import argparse
import json
from pathlib import Path


# Load the JSON file and return it as a Python dictionary
def load_data() -> dict:
    data_path = Path(__file__).parent / "data.json"

    # Guard: tell the user clearly if the file is missing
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

    # Load the data and print it to confirm it works
    data = load_data()
    if not data:
        return

    print(data)


if __name__ == "__main__":
    main()