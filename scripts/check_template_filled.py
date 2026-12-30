#!/usr/bin/env python3
"""Scan a repo for leftover template placeholders (stdlib only).

Prints ``file:line: TOKEN`` for every hit and exits 1 if there is any, else 0.
The template itself is EXPECTED to fail this check.

Usage: python scripts/check_template_filled.py [ROOT]
"""
import os
import sys

# Tokens required by the template spec.
REQUIRED_TOKENS = (
    "APP_NAME",
    "APP_SLUG",
    "ONE_LINE_PITCH_EN",
    "ONE_LINE_PITCH_ES",
    "PAYPAL_URL",
    "KOFI_URL",
    "SPONSORS_URL",
    "PLACEHOLDER",
)
# Extra tokens that also mean "not filled in yet".
EXTRA_TOKENS = (
    "PLATFORMS",
    "SHA256_OF_FILE",
    "INSTALL_COMMAND_OR_ONE_SENTENCE",
    "FEATURE_ONE",
    "FEATURE_TWO",
    "FEATURE_THREE",
    "OS_VERSION",
    "ALPHA | BETA",
)
ALL_TOKENS = REQUIRED_TOKENS + EXTRA_TOKENS

# Paths (relative to ROOT, "/" separated) that legitimately mention the tokens.
EXCLUDED_FILES = {
    "scripts/check_template_filled.py",
    "docs/LAUNCH_CHECKLIST.md",
    "docs/FUNDING.yml.example",
    "docs/SUPPORT_LINKS.md",
}
EXCLUDED_DIRS = {".git"}


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if rel not in EXCLUDED_FILES:
                yield full, rel


def scan_text(text, tokens=ALL_TOKENS):
    """Return [(line_number, token), ...] for a text."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for token in tokens:
            if token in line:
                hits.append((number, token))
    return hits


def scan(root):
    """Return [(relpath, line_number, token), ...] for the whole tree."""
    results = []
    for full, rel in iter_files(root):
        try:
            with open(full, "rb") as handle:
                data = handle.read()
        except OSError:
            continue
        if b"\0" in data:  # binary file
            continue
        text = data.decode("utf-8", errors="replace")
        for number, token in scan_text(text):
            results.append((rel, number, token))
    return results


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = argv[0] if argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    root = os.path.normpath(root)
    hits = scan(root)
    for rel, number, token in hits:
        print("%s:%d: %s" % (rel, number, token))
    if hits:
        print("FAIL: %d leftover placeholder(s) found." % len(hits))
        return 1
    print("OK: no leftover placeholders.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
