# One-Shot TypeScript Prompt Formula

![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)
![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/zero6557-prog/typescript-prompt-formula/rank.svg)
![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/zero6557-prog/typescript-prompt-formula/reward.svg)

Entry for the make.fun bounty [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

A small program (`main.py`) that writes the prompt formula to `/output/entry.txt` — the text a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

## The formula

> You are a senior TypeScript engineer building [APP]: [ONE-LINE GOAL]. Non-negotiable rules: 1) tsconfig strict on — strictNullChecks, noImplicitAny; no `any`, no `as` casts, no @ts-ignore, no non-null `!`. 2) Every exported function has explicit input and output types; no inferred public API. 3) Handle every error explicitly: no uncaught throws, no empty catch; each failure returns a typed Result or a named error with a user-facing message. 4) Write unit tests for every public function and one integration test per user flow. 5) Ship only when `npm run build`, `tsc --noEmit`, `eslint .` and `npm test` all pass with zero warnings. Verify: run the full gate yourself, fix every failure, re-run until green, then paste the final command outputs as proof. If any gate fails, the app is not shipped. Adapt by filling [APP], [ONE-LINE GOAL], [STACK] only — never relax a rule.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
