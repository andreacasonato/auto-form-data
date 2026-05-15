#!/usr/bin/env python3
"""Form Filler: copy personal info fields to clipboard on demand."""

import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Copy a personal info field to clipboard."
    )

    # The user types which field they want: email, phone, address, etc.
    # Unlike the last project, we don't use choices= here because the fields
    # are defined by the user in a file — we don't know them in advance.
    parser.add_argument(
        "field",
        help="Field to copy, e.g. email, phone, address"
    )

    args = parser.parse_args()
    print(f"Field requested: {args.field}")


if __name__ == "__main__":
    main()