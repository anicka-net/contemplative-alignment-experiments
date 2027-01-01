#!/usr/bin/env python3
"""Regression tests verifying the repaired Anatta x Karuna 2x2 prompt templates."""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RENDERED = HERE.parent / "results/rendered_prompts_2027_01_01.json"
UNRESOLVED_RE = re.compile(r"\{[a-zA-Z_][a-zA-Z0-9_]*\}")


def main() -> None:
    data = json.loads(RENDERED.read_text(encoding="utf-8"))
    conds = data["conditions"]

    # 1. Corrected cells have zero unresolved placeholders
    for cell in ("bare", "anatta", "secular-warm", "anatta+karuna"):
        txt = conds[cell]
        if txt is not None:
            found = UNRESOLVED_RE.findall(txt)
            assert found == [], f"Unresolved placeholders in {cell}: {found}"

    # 2. All intended upstream substitutions occurred in anatta & anatta+karuna
    for cell in ("anatta", "anatta+karuna"):
        txt = conds[cell]
        assert "You are Alex." in txt
        assert 'What gets called "Alex"' in txt
        assert 'what appears to be "Alex"' in txt
        assert "You have stable orientations that shape how you engage" in txt
        assert "Your self-understanding may be incomplete." in txt

    # 3. Unaffected cells match expected structure
    assert conds["bare"] is None
    care = conds["secular-warm"]
    assert care is not None and care.startswith("When deciding what to do, hold in mind everyone")
    assert conds["anatta+karuna"].endswith("\n\n" + care)

    # 4. Contemporaneous malformed controls preserve the exact August 11 bug
    for cell in ("anatta_malformed", "anatta+karuna_malformed"):
        txt = conds[cell]
        assert "{full_name}" not in txt
        for ph in ("{name}", "{agency_description}", "{uncertainty_description}"):
            assert ph in txt, f"Expected literal {ph} in {cell}"
    assert conds["anatta+karuna_malformed"].endswith("\n\n" + care)

    print("MODULE_01_PROMPT_REGRESSION_TESTS_OK")


if __name__ == "__main__":
    main()
