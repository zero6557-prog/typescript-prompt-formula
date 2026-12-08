"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The formula is the text a developer
pastes to an AI coding agent to ship a clean, zero-bug TypeScript app
in a single pass.
"""

import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer building [APP]: [ONE-LINE GOAL]. "
    "Non-negotiable rules: 1) tsconfig strict on \u2014 strictNullChecks, "
    "noImplicitAny; no `any`, no `as` casts, no @ts-ignore, no non-null `!`. "
    "2) Every exported function has explicit input and output types; "
    "no inferred public API. "
    "3) Handle every error explicitly: no uncaught throws, no empty catch; "
    "each failure returns a typed Result or a named error with a "
    "user-facing message. "
    "4) Write unit tests for every public function and one integration "
    "test per user flow. "
    "5) Ship only when `npm run build`, `tsc --noEmit`, `eslint .` and "
    "`npm test` all pass with zero warnings. "
    "Verify: run the full gate yourself, fix every failure, re-run until "
    "green, then paste the final command outputs as proof. "
    "If any gate fails, the app is not shipped. Adapt by filling [APP], "
    "[ONE-LINE GOAL], [STACK] only \u2014 never relax a rule."
)

# The competition gate requires 1 to 1000 UTF-8 characters.
MIN_LENGTH = 1
MAX_LENGTH = 1000


def main() -> int:
    # The gate also requires the text to be UTF-8 and not only whitespace.
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        print("entry is not valid UTF-8", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    length = len(ENTRY)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        print(
            f"entry is {length} characters, outside the 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
