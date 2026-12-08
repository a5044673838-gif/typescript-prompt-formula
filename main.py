#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

Stdlib only. The formula is a reusable prompt a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in a single pass.
"""

import os
import stat

FORMULA = """ONE-SHOT TYPESCRIPT FORMULA - fill [brackets], paste as-is.
You are a senior TypeScript engineer. Build [APP] with [FEATURES]. Stack: [STACK].
NON-NEGOTIABLE:
1. strict mode on. `any`, @ts-ignore, non-null `!`, `as` casts banned. Every value has a named type; validate unknown input at the edge.
2. Every fallible call returns Result<T,E> or throws a typed error. No silent catch, no TODO left in.
3. Tests for [CORE BEHAVIOUR]: one unit test per branch, one happy-path end-to-end test. No test, no done.
VERIFY before calling it shipped - all four must pass, zero warnings:
npm run typecheck && npm test && npm run lint && npm run build
If one fails, fix the code, never the check. Same error twice: stop, state the root cause in one paragraph, then the smallest fix.
PROOF: paste the four outputs, list tests run, and a 3-line summary of what was verified. No proof, no ship.
VARIANT: library? Swap the end-to-end test for a public-API type test.
"""

GATE_MIN = 1
GATE_MAX = 1000


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = FORMULA.encode("utf-8")
    text = data.decode("utf-8")
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"entry must be {GATE_MIN}-{GATE_MAX} chars, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Re-read and re-check the exact bytes on disk.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "bytes on disk differ from gated bytes"
    assert GATE_MIN <= len(written.decode("utf-8")) <= GATE_MAX
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode must be 0644, got {oct(mode)}"
    print(f"wrote {path} ({len(text)} chars, {len(data)} bytes)")


if __name__ == "__main__":
    main()
