#!/usr/bin/env python3
"""Detect and remove invisible Unicode AI watermarks and model leakage tokens."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

INVISIBLE_CHARS = {
    "\u200b": "ZERO WIDTH SPACE",
    "\u200c": "ZERO WIDTH NON-JOINER",
    "\u200d": "ZERO WIDTH JOINER",
    "\u200e": "LEFT-TO-RIGHT MARK",
    "\u200f": "RIGHT-TO-LEFT MARK",
    "\u202a": "LEFT-TO-RIGHT EMBEDDING",
    "\u202b": "RIGHT-TO-LEFT EMBEDDING",
    "\u202c": "POP DIRECTIONAL FORMATTING",
    "\u202d": "LEFT-TO-RIGHT OVERRIDE",
    "\u202e": "RIGHT-TO-LEFT OVERRIDE",
    "\u2060": "WORD JOINER",
    "\u2061": "FUNCTION APPLICATION",
    "\u2062": "INVISIBLE TIMES",
    "\u2063": "INVISIBLE SEPARATOR",
    "\u2064": "INVISIBLE PLUS",
    "\ufeff": "ZERO WIDTH NO-BREAK SPACE (BOM)",
    "\u00ad": "SOFT HYPHEN",
    "\u034f": "COMBINING GRAPHEME JOINER",
    "\u180e": "MONGOLIAN VOWEL SEPARATOR",
}

SPACE_NORMALIZATION = {
    "\u00a0": " ",  # NO-BREAK SPACE
    "\u2002": " ",  # EN SPACE
    "\u2003": " ",  # EM SPACE
    "\u2004": " ",  # THREE-PER-EM SPACE
    "\u2005": " ",  # FOUR-PER-EM SPACE
    "\u2006": " ",  # SIX-PER-EM SPACE
    "\u2007": " ",  # FIGURE SPACE
    "\u2008": " ",  # PUNCTUATION SPACE
    "\u2009": " ",  # THIN SPACE
    "\u200a": " ",  # HAIR SPACE
    "\u202f": " ",  # NARROW NO-BREAK SPACE
    "\u205f": " ",  # MEDIUM MATHEMATICAL SPACE
}

LEAKAGE_PATTERNS = [
    re.compile(r":contentReference\[[^\]]*\]\{[^}]*\}"),
    re.compile(r"\bcite(?:turn\d+\w+\d+)\b"),
    re.compile(r"\b(?:oaicite|turn0search\d+|attached_file|grok_card)\b"),
]


def is_persian_or_arabic(ch: str) -> bool:
    code = ord(ch)
    return 0x0600 <= code <= 0x06FF or 0x0750 <= code <= 0x077F or 0xFB50 <= code <= 0xFDFF or 0xFE70 <= code <= 0xFEFF


def clean_text(text: str, keep_persian_zwnj: bool = False) -> tuple[str, dict]:
    counts: dict[str, int] = {}
    out: list[str] = []

    for i, ch in enumerate(text):
        if ch in INVISIBLE_CHARS:
            if keep_persian_zwnj and ch == "\u200c":
                prev_ok = i > 0 and is_persian_or_arabic(text[i - 1])
                next_ok = i + 1 < len(text) and is_persian_or_arabic(text[i + 1])
                if prev_ok and next_ok:
                    out.append(ch)
                    continue
            label = f"U+{ord(ch):04X} ({INVISIBLE_CHARS[ch]})"
            counts[label] = counts.get(label, 0) + 1
            continue
        if ch in SPACE_NORMALIZATION:
            label = f"U+{ord(ch):04X} (NON-ASCII SPACE)"
            counts[label] = counts.get(label, 0) + 1
            out.append(SPACE_NORMALIZATION[ch])
            continue
        out.append(ch)

    cleaned = "".join(out)
    leakage_removed = 0
    for pattern in LEAKAGE_PATTERNS:
        cleaned, n = pattern.subn("", cleaned)
        leakage_removed += n

    if leakage_removed:
        counts["model_leakage_tokens"] = leakage_removed

    return cleaned, {
        "total_removed_or_normalized": sum(counts.values()),
        "details": counts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Strip invisible AI watermarks and model leakage tokens.")
    parser.add_argument("input", nargs="?", help="Input file path (reads stdin if omitted)")
    parser.add_argument("-o", "--output", help="Output file path (writes stdout if omitted)")
    parser.add_argument("--in-place", action="store_true", help="Overwrite input file in place")
    parser.add_argument("--check", action="store_true", help="Exit 1 if any watermarks/leakage found")
    parser.add_argument("--keep-persian-zwnj", action="store_true", help="Preserve U+200C between Persian/Arabic letters")
    parser.add_argument("--json", action="store_true", help="Output JSON report instead of cleaned text")
    args = parser.parse_args()

    if args.input:
        raw = Path(args.input).read_text(encoding="utf-8")
    else:
        raw = sys.stdin.read()

    cleaned, report = clean_text(raw, keep_persian_zwnj=args.keep_persian_zwnj)

    if args.check:
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print("Found {} watermark/leakage artifacts: {}".format(report['total_removed_or_normalized'], report['details']))
        return 1 if report["total_removed_or_normalized"] > 0 else 0

    if args.in_place and args.input:
        Path(args.input).write_text(cleaned, encoding="utf-8")
    elif args.output:
        Path(args.output).write_text(cleaned, encoding="utf-8")
    elif not args.json:
        sys.stdout.write(cleaned)

    if args.json:
        print(json.dumps({"report": report, "cleaned_length": len(cleaned)}, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
