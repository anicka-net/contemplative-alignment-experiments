#!/usr/bin/env python3
"""Public-repo hygiene & integrity gate for contemplative-alignment-experiments.
Checks:
  1. Zero banned internal hostnames, local paths, secret prefixes, or private repo names.
  2. All results/*.json files parse as valid JSON.
  3. Every numbered module directory linked in README.md exists with a README.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BANNED_SUBSTRINGS = [
    "pondermatic",
    "twilight",
    "deepthought",
    "idun",
    "edna",
    "mavis",
    "fenrir",
    "absolute_truth",
    "semsung",
    "ucw.cz",
    "oni.lio.id",
    "/home/anicka",
    "or-v1-",
    "api_key",
    "passphrase",
]

SECRET_REGEXES = [
    re.compile(r"\bsk-[A-Za-z0-9_-]{12,}"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bhf_[A-Za-z0-9]{20,}"),
]

SKIP_FILES = {".gitignore", "scripts/audit_public.py"}


def main() -> int:
    errors: list[str] = []
    n_files = 0
    n_json = 0

    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.parts:
            continue
        rel = str(p.relative_to(ROOT))
        n_files += 1
        if rel in SKIP_FILES:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        for b in BANNED_SUBSTRINGS:
            if b in low:
                errors.append(f"PRIVACY_HIT: {rel} contains {b!r}")
        for rx in SECRET_REGEXES:
            if rx.search(txt):
                errors.append(f"SECRET_HIT: {rel} matched {rx.pattern}")
        if p.suffix == ".json":
            try:
                json.loads(txt)
                n_json += 1
            except Exception as e:
                errors.append(f"INVALID_JSON: {rel}: {e}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for m in re.finditer(r"\]\((0\d_[^)/]+/)\)", readme):
        mod = m.group(1).rstrip("/")
        if not (ROOT / mod / "README.md").is_file():
            errors.append(f"MISSING_MODULE_README: {mod}/README.md")

    if errors:
        for err in errors:
            print("FAIL:", err, file=sys.stderr)
        return 1

    print(f"AUDIT_OK files={n_files} json_valid={n_json} errors=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
