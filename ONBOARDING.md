# Agent Atlas Onboarding

This is the safe first-run path for a fresh clone.

## Quick start

```powershell
python tools/onboard.py
```

Other modes:

```powershell
python tools/onboard.py --check
python tools/onboard.py --dry-run
python tools/onboard.py --reset
```

`--check` validates without creating `.env`. `--dry-run` also avoids creating `.env`. `--reset` removes only the generated onboarding status report; it never deletes credentials or configuration.

## What onboarding does

- checks Python, Git, required governance files, and deterministic controls
- runs policy regression checks and their deliberate negative controls
- validates custom-skill contracts, capability-registry vocabulary, and generated permission-matrix reproducibility
- creates `.env` from `.env.example` only when an example exists and normal onboarding is requested
- inventories configuration by variable **name only**; secret values are never copied into the report
- writes `ONBOARDING_STATUS.md` as `READY`, `NEEDS HUMAN`, or `BLOCKED`

## What onboarding deliberately does not do

It does **not** send messages, publish content, deploy production systems, purchase anything, start subscriptions, create production accounts, change credentials, or promote agent autonomy. Those remain governed by the repository policies and human approval gates.

## Reading the result

- **READY** — deterministic onboarding checks passed and no setup warning remains.
- **NEEDS HUMAN** — controls passed, but configuration or another operator task remains.
- **BLOCKED** — a required file/runtime/control failed. Do not bypass the failed guardrail; diagnose it.

Read `HUMAN_INSTRUCTIONS.md` before enabling consequential capabilities.
