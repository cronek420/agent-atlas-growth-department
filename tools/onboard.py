#!/usr/bin/env python3
"""Safe onboarding/check utility for Agent Atlas Growth Department.

No external messages, publishing, deployments, spending, account creation, or
credential mutation are performed here. The script validates the local clone,
runs deterministic controls, inventories configuration by variable NAME only,
and writes a local status report that is gitignored.
"""
from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "ONBOARDING_STATUS.md"
ENV = ROOT / ".env"
ENV_EXAMPLE = ROOT / ".env.example"

REQUIRED = [
    "AGENTS.md", "HUMAN_INSTRUCTIONS.md", "APPROVAL_POLICY.md",
    "AUTONOMY_POLICY.md", "BUDGET_POLICY.md", "SECURITY_POLICY.md",
    "PUBLISHING_POLICY.md", "MESSAGING_POLICY.md", "DATA_RETENTION_POLICY.md",
    "policy/action_registry.json", "tools/policy_check.py",
    "tools/policy_check_selftest.py",
]

CHECKS = [
    ("Policy regression", [sys.executable, "tools/policy_check.py"]),
    ("Policy negative controls", [sys.executable, "tools/policy_check_selftest.py"]),
    ("Contract integrity", [sys.executable, "tools/contractcheck.py", "CUSTOM_SKILL_BACKLOG.md", "SKILL_TEST_PLAN.md"]),
    ("Registry integrity", [sys.executable, "tools/regcheck.py", "CAPABILITY_REGISTRY.md"]),
    ("Permission matrix reproducibility", [sys.executable, "tools/render_permission_matrix.py", "--check"]),
]


def env_names(path: Path) -> set[str]:
    if not path.exists():
        return set()
    names = set()
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name = line.split("=", 1)[0].strip()
        if name:
            names.add(name)
    return names


def run_check(label: str, command: list[str]) -> tuple[bool, str]:
    proc = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    tail = (proc.stdout + "\n" + proc.stderr).strip().splitlines()[-5:]
    return proc.returncode == 0, "\n".join(tail)


def write_status(lines: list[str]) -> None:
    STATUS.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Safely onboard/check Agent Atlas")
    parser.add_argument("--check", action="store_true", help="non-interactive validation only")
    parser.add_argument("--dry-run", action="store_true", help="validate without creating .env")
    parser.add_argument("--reset", action="store_true", help="remove only generated ONBOARDING_STATUS.md")
    args = parser.parse_args()

    if args.reset:
        if STATUS.exists():
            STATUS.unlink()
        print("Reset complete. Secrets/configuration were not touched.")
        return 0

    blockers: list[str] = []
    warnings: list[str] = []
    passed: list[str] = []

    if sys.version_info < (3, 11):
        blockers.append(f"Python 3.11+ required; found {platform.python_version()}")
    else:
        passed.append(f"Python {platform.python_version()}")
    if not shutil.which("git"):
        blockers.append("Git is not available on PATH")
    else:
        passed.append("Git available")

    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    if missing:
        blockers.append("Missing required files: " + ", ".join(missing))
    else:
        passed.append("Required governance/control files present")

    if not ENV.exists() and ENV_EXAMPLE.exists() and not (args.check or args.dry_run):
        shutil.copyfile(ENV_EXAMPLE, ENV)
        warnings.append("Created local .env from .env.example; fill values locally and never commit it")
    elif not ENV.exists():
        warnings.append("No local .env found; no secrets were requested or created")

    expected = env_names(ENV_EXAMPLE)
    configured = env_names(ENV)
    missing_names = sorted(expected - configured)
    if missing_names:
        warnings.append("Configuration variable names not yet present: " + ", ".join(missing_names))

    if not blockers:
        for label, command in CHECKS:
            ok, detail = run_check(label, command)
            if ok:
                passed.append(label)
            else:
                blockers.append(f"{label} failed. Last output:\n{detail}")

    state = "READY" if not blockers else "BLOCKED"
    if not blockers and warnings:
        state = "NEEDS HUMAN"

    report = [
        "# Agent Atlas Onboarding Status", "", f"**State:** {state}", "",
        "This file is generated locally by `python tools/onboard.py` and must not contain secret values.", "",
        "## Passed", *([f"- {x}" for x in passed] or ["- None"]), "",
        "## Needs attention", *([f"- {x}" for x in warnings] or ["- None"]), "",
        "## Blockers", *([f"- {x}" for x in blockers] or ["- None"]), "",
        "## Safety defaults", "- External sending: not enabled by onboarding", "- Publishing: not enabled by onboarding",
        "- Production deployment: not enabled by onboarding", "- Spending/subscriptions: not enabled by onboarding",
        "- Credential/account mutation: not performed by onboarding", "",
        "Read `HUMAN_INSTRUCTIONS.md` before promoting any consequential capability.",
    ]
    write_status(report)
    print(f"Agent Atlas onboarding: {state}")
    print(f"Status: {STATUS}")
    return 1 if blockers else 0


if __name__ == "__main__":
    raise SystemExit(main())
