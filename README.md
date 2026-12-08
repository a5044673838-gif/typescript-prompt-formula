# typescript-prompt-formula

[![u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/a5044673838-gif/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/a5044673838-gif/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot. Fill the `[brackets]`, paste it as-is. It sets the agent's role, bans every typing escape hatch, demands explicit error handling and tests, and ends with a verification loop: four commands must pass with zero warnings, and the agent must show proof before calling the app shipped.

The formula:

```
ONE-SHOT TYPESCRIPT FORMULA - fill [brackets], paste as-is.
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
```

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the formula to `out/entry.txt` (or `/output/entry.txt` by default).
