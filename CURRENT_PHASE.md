# Current Phase

**Phase number:** 01
**Phase name:** Workspace, Repository, and Project Memory
**Status:** ⏸️ NOT STARTED — awaiting the owner to paste the Phase 01 prompt
**Last updated:** 2026-07-28

## Prerequisite gate

**Phase 00 — Decision Lock and Scope Control: ✅ PASS**, recorded by the Project Owner on 2026-07-28. No conditions attached.

Phase 01's prerequisite ("Phase 00 must have a PASS or approved CONDITIONAL PASS") is therefore satisfied.

Full evidence: `agent_runs/phase-00/PHASE_GATE_REPORT.md`.

## How to start Phase 01

Paste `phase-prompts/PHASE_01_WORKSPACE_REPOSITORY_AND_PROJECT_MEMORY.md` after the master start prompt. Nothing has been started automatically (Architecture Rule 7 / `D-007`).

### Phase 01 objective

Create the standalone repository, canonical memory files, protected boundaries, and repeatable local setup.

### Phase 01 required deliverables

`CLAUDE.md`, `README.md`, `MASTER_PLAN.md`, `task_plan.md`, `findings.md`, `progress.md`, `DECISIONS.md`, `.gitignore`, `.env.example`, `docs/PROJECT_BOUNDARIES.md`.

Note that `findings.md`, `progress.md`, and `DECISIONS.md` already exist from Phase 00 — Phase 01 extends them rather than overwriting. `README.md` also already exists as part of the draft build package.

### First action when Phase 01 starts

**`git init` plus a baseline commit.** `R-19` is an active, present-tense data-loss risk: nothing produced in Phase 00 is currently recoverable, and there is no authorship trail for any of it.

## Standing constraints carried forward from Phase 00

| Constraint | Source |
|---|---|
| **Automate aggressively *within* the gates, never through them** — the governing design rule | `D-019a` + `D-020` (owner-confirmed) |
| All nine approval-gated categories stay human-approved regardless of owner workload | `D-011` |
| Organic-only; no paid spend authorized | `D-016`, `NG-001` |
| Solo operator, low time/review budget | `D-019` |
| Facebook, Instagram, WhatsApp, TikTok are candidate platforms only — not a locked rollout | `D-017`, `D-018` |
| 90-day objective priority remains unranked | `D-014`, `Q-001` |
| No numeric KPIs defined | `D-021`, `Q-003` |
| May read *explicitly approved* files from `Rough-Draft-Builders-Club`; must never modify it. No file has been approved yet | `D-013`, `Q-007` |
| Rubric scoring: "Security" is satisfied by the **Permissions** category; elevated bar is Permissions / Testing / Failure handling ≥ 4 | `D-028` |
| Sequence specialists by dependency — do not parallelize dependent outputs | `findings.md` F-00-07 |

## Open questions carried into Phase 01

Nine remain. None block Phase 01 from starting.

| ID | Question | Blocks |
|---|---|---|
| Q-001 | 90-day objective priority ranking | Phase 09, 10, 12, 19 |
| Q-002 | Final platform rollout order | Phase 10, 11, 12, 13, 16 |
| Q-003 | Numeric KPIs/targets | Phase 18, 19 |
| **Q-004** | **Google Drive folder location/access — `BLOCKED`** | **Phase 05, 15, 19** |
| Q-005 | Existing social account status | Phase 10, 11, 16 |
| Q-006 | Brand asset source location | Phase 07, 13 |
| Q-007 | Which Rough-Draft-Builders-Club files are approved fact sources | Phase 06 |
| Q-008 | Backup approver / accept single-approver SPOF | Phase 03, 15, 21 |
| Q-009 | Data-privacy handling for lead/contact data | Phase 04, 17, 18 |

`Q-004` is the project's only `BLOCKED` item and needs owner action before Phase 05. `Q-001` should be answered before Phase 09.

## Phase 00 deliverables (complete, gate passed)

`DECISIONS.md` · `OPEN_QUESTIONS.md` · `SCOPE.md` · `NON_GOALS.md` · `ACCEPTANCE_CRITERIA.md` · `RISK_REGISTER.md` · `INTAKE_RECORD.md` · `findings.md` · `progress.md` · `agent_runs/phase-00/PHASE_GATE_REPORT.md` · `agent_runs/phase-00/handoffs/HANDOFFS.md`
