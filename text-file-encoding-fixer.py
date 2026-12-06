#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""text-file-encoding-fixer: convert text files to UTF-8.

Problem: a text file saved in an old encoding (like Windows-1252)
shows broken characters (mojibake) when you open it in a modern editor.
"""

import argparse
import sys

CANDIDATES = ("utf-8", "windows-1252", "iso-8859-1")


def detect(raw):
    """Return (encoding, decoded text) for the first encoding that works."""
    for encoding in CANDIDATES:
        try:
            return encoding, raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    # iso-8859-1 never fails, so this is unreachable, but stay safe.
    return "iso-8859-1", raw.decode("iso-8859-1", errors="replace")


def main():
    parser = argparse.ArgumentParser(
        description="Convert text files to UTF-8.")
    parser.add_argument("files", nargs="+", help="text file(s) to convert")
    parser.add_argument("--in-place", action="store_true",
                        help="overwrite the original file (default: write "
                             "a new .utf8.txt file next to it)")
    args = parser.parse_args()

    failed = 0
    for path in args.files:
        try:
            with open(path, "rb") as f:
                raw = f.read()
        except FileNotFoundError:
            print(f"Error: file not found: {path}", file=sys.stderr)
            failed += 1
            continue
        encoding, text = detect(raw)
        if encoding == "utf-8":
            print(f"{path}: already UTF-8, nothing to do.")
            continue
        target = path if args.in_place else path + ".utf8.txt"
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"{path}: {encoding} -> UTF-8 ({target})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
