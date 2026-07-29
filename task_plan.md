# Task Plan

Working task graph for the current phase. Rewritten at the start of each phase by that phase's owner; completed phases are summarized at the bottom rather than deleted.

**Run ID:** `phase-01-2026-07-28-a`
**Phase:** 01 — Workspace, Repository, and Project Memory
**Phase owner:** Atlas Orchestrator (Phase 01)
**Date:** 2026-07-28

---

## Objective

Create the standalone repository, canonical memory files, protected boundaries, and repeatable local setup.

Measurable form — the five pass conditions:

| # | Pass condition | How it is proven |
|---|---|---|
| PC-1 | Project exists outside Rough-Draft-Builders-Club | Absolute path check of the project root against the RDBC path |
| PC-2 | Git initialized and private remote plan documented | `git rev-parse` succeeds; remote plan written and unexecuted |
| PC-3 | Installed tool versions recorded | Verbatim command output captured in a handoff and summarized in `README.md` |
| PC-4 | No secrets committed | `.gitignore` present before first commit; committed file list inspected; secret-pattern scan over tracked content |
| PC-5 | Baseline validation passes | Named mechanical checks run with recorded commands and actual output |

## Prerequisite gate

Phase 00 — Decision Lock and Scope Control: **PASS**, recorded by the Project Owner 2026-07-28, no conditions.
Evidence: `agent_runs/phase-00/PHASE_GATE_REPORT.md` § "Gate decision". Phase 01's prerequisite is satisfied.

---

## Input classification

Per `00_MASTER_START_HERE.md`, material inputs are classified `CONFIRMED / INFERRED / PROPOSED / UNRESOLVED / BLOCKED`.

### CONFIRMED

| Input | Source |
|---|---|
| Project root is `C:\Users\crone\Projects\agent-atlas-growth-department`, standalone from the RDBC app repo | `D-012`; `user-guide/USER_INSTRUCTIONS.md` |
| Read-permitted / write-prohibited asymmetry toward `Rough-Draft-Builders-Club` | `D-013`; `user-guide/USER_INSTRUCTIONS.md` |
| The 10 architecture rules | `README.md` |
| The capability maturity ladder, no stage skipped | `D-010` |
| The nine approval-gated categories stay human-approved regardless of owner workload | `D-011`, `D-020` |
| *Automate aggressively within the gates, never through them* | `D-019a` + `D-020`, owner-confirmed |
| Organic only; no paid spend authorized | `D-016`, `NG-001` |
| Solo operator, low time/review budget | `D-019` |
| Secrets pattern: `.env` local, `.env.example` placeholders only, Secret Manager for production | `user-guide/USER_INSTRUCTIONS.md` |
| Rubric "Security" threshold is satisfied by the Permissions category | `D-028` |
| Git was **not** initialized at phase start | Direct inspection — `git status` returned `fatal: not a git repository` |
| Git identity is configured globally; `gh` CLI 2.96.0 present | Direct inspection — `git config --global user.name` / `user.email` / `gh --version` |

### INFERRED

| Input | Basis | Risk if wrong |
|---|---|---|
| The organic-only hold persists until an explicit owner decision | `D-016a` — fail-closed reading of the owner's "for now" | Low for Phase 01; nothing here spends |
| The private remote should be GitHub | The architecture names "GitHub/Markdown as the machine-readable source of truth" (`README.md`) and `gh` is installed | Recorded as a plan requiring owner execution, not performed — see `D-030` |

### UNRESOLVED

Nine open questions carry into this phase: `Q-001`, `Q-002`, `Q-003`, `Q-005`, `Q-006`, `Q-007`, `Q-008`, `Q-009` and — as `BLOCKED` — `Q-004`.

**None block Phase 01.** Two shape it defensively:

- `Q-007` / `D-026` — no RDBC file has been approved as a source, so `docs/PROJECT_BOUNDARIES.md` records the read pathway as granted-in-principle but empty in practice.
- `Q-009` — data-privacy handling for lead/contact data is undecided, so `.gitignore` excludes `data/private/` pre-emptively rather than waiting for the answer.

Also unresolved and inherited: `D-027` — no `SECURITY_POLICY.md`, `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md`, or `CAPABILITY_REGISTRY.md` exists. Phases 02–03 own these. Phase 01 must not author them; it may only record that a secrets policy is required before any credential is introduced.

### BLOCKED

`Q-004` / `D-023` — Google Drive folder location and access. The project's only blocked item. Gates Phase 05, **not** this gate.

### Blocking questions for Phase 01

**None.** Every Phase 01 deliverable can be completed from confirmed inputs plus direct inspection of this machine. No question was escalated as gate-blocking.

---

## Task graph

Dependency-aware. Edges are real data dependencies, not sequencing preferences.

```
T-01 git init (phase owner) ──────────────┐
                                          │
T-02 Environment Inspector ───────┐        │
  (tool versions)                 │        │
                                  ├──► T-04 Windows Setup Specialist
T-03 Repository Architect ────────┘        │     (.env.example, README setup)
  (.gitignore, CLAUDE.md,                  │              │
   MASTER_PLAN.md,                         │              │
   docs/PROJECT_BOUNDARIES.md)             │              │
        │                                  │              │
        └──────────────┬───────────────────┴──────────────┘
                       ▼
              T-05 Central integration (phase owner)
              task_plan.md, findings.md, progress.md,
              DECISIONS.md, CURRENT_PHASE.md
                       │
                       ▼
              T-06 Baseline commit (phase owner)
                       │
                       ▼
              T-07 Mechanical validation (phase owner)
                       │
                       ▼
              T-08 Independent Setup Reviewer
                       │
                       ▼
              T-09 Address findings (phase owner)
                       │
                       ▼
              T-10 Checklist + rubric + PHASE_GATE_REPORT.md
                       │
                       ▼
                     STOP
```

### Parallelism justification

`T-02` and `T-03` run concurrently. They are genuinely independent: the Environment Inspector reads only the machine and writes one handoff; the Repository Architect reads only Phase 00 documents and writes four project files. Neither reads the other's output and neither cites the other's identifiers.

`T-04` is **not** parallelized with `T-02`, because `.env.example` and the README setup instructions depend on the Inspector's actual version findings. In Phase 00 dependent outputs were parallelized and a defect propagated (`F-00-07`, Architecture Rule 5 violation, Agent separation scored 3). That is the specific error this graph is shaped to avoid.

`T-01` precedes `T-06` but not `T-03`: initializing Git stages nothing, so the repository can exist before `.gitignore` does. The ordering that actually matters is **`.gitignore` must exist before the first `git add`** — otherwise the first commit is where secrets would enter history. That edge is `T-03 → T-06`.

---

## File ownership

Exactly one owner per file (`D-004`).

| File | Owner | Status |
|---|---|---|
| `.gitignore` | Repository Architect | Required deliverable |
| `CLAUDE.md` | Repository Architect | Required deliverable — new |
| `MASTER_PLAN.md` | Repository Architect | Required deliverable — new |
| `docs/PROJECT_BOUNDARIES.md` | Repository Architect | Required deliverable — new |
| `.env.example` | Windows Setup Specialist | Required deliverable — new |
| `README.md` | Windows Setup Specialist | Required deliverable — **extends** the existing draft-package README |
| `task_plan.md` | Phase owner | Required deliverable — this file |
| `findings.md` | Phase owner | Required deliverable — **extends** Phase 00 |
| `progress.md` | Phase owner | Required deliverable — **extends** Phase 00 |
| `DECISIONS.md` | Phase owner | Required deliverable — **extends** Phase 00 |
| `CURRENT_PHASE.md` | Phase owner | Bookkeeping, not a listed deliverable |
| `agent_runs/phase-01/handoffs/*` | Each authoring specialist | One handoff per specialist |
| `agent_runs/phase-01/REVIEW_REPORT.md` | Independent Setup Reviewer | Review evidence |
| `agent_runs/phase-01/PHASE_GATE_REPORT.md` | Phase owner | Gate evidence |

**Extends, never overwrites.** `findings.md`, `progress.md`, `DECISIONS.md`, and `README.md` already exist. Phase 01 appends and amends; it does not replace. Any Phase 00 content that Phase 01 changes must be recorded as a correction, not silently rewritten.

**No file has two owners.** Specialists were instructed explicitly not to write outside their assigned set, because in Phase 00 a subagent wrote `.claude/settings.local.json` outside its scope (`F-00-09`).

---

## Agent assignments

| Agent | Role | Independent of? |
|---|---|---|
| Atlas Orchestrator (Phase 01) | Phase owner — task graph, Git operations, central integration, gate report | — |
| Environment Inspector | Record actual installed tool versions with verbatim output | Yes — reads the machine only |
| Repository Architect | Author `.gitignore`, `CLAUDE.md`, `MASTER_PLAN.md`, `docs/PROJECT_BOUNDARIES.md` | Yes — reads Phase 00 docs only |
| Windows Setup Specialist | Author `.env.example` and the repeatable Windows setup path in `README.md` | No — depends on the Inspector |
| Independent Setup Reviewer | Adversarial review; authored none of the work under review | Must author nothing before reviewing |

The reviewer is not the phase owner and reviews nothing it wrote (`D-006`, phase prompt requirement).

---

## Validation plan

Documentation-and-setup phase: what is mechanically checkable gets checked, with recorded commands and actual output. Per `F-00-04`, these run **before** the reviewer, not after — in Phase 00 the mechanical checks were run last and caught defects the human-style review had missed.

| # | Check | Method | Proves |
|---|---|---|---|
| V-1 | Project root is outside RDBC | Path comparison of both absolute paths | PC-1 |
| V-2 | Git repository valid, on `main`, commit exists | `git rev-parse --show-toplevel`, `--abbrev-ref HEAD`, `git log --oneline` | PC-2 |
| V-3 | All 10 required deliverables exist and are non-empty | File existence + byte size | Deliverables |
| V-4 | `.gitignore` actually excludes secrets | `git check-ignore -v` against representative secret paths | PC-4 |
| V-5 | No secret-shaped content in tracked files | Pattern scan over `git ls-files` content for key/token/password patterns | PC-4 |
| V-6 | No `.env` or credential file is tracked | `git ls-files` inspected against the exclusion list | PC-4 |
| V-7 | Cross-reference integrity | Every `D-`/`Q-`/`F-`/`R-`/`NG-` ID cited in new files resolves to a real definition | Accuracy |
| V-8 | Referenced file paths exist | Every relative path referenced in new files is checked for existence | Accuracy |
| V-9 | Decision status vocabulary conformance | Status cells in `DECISIONS.md` are bare enum tokens | `D-001` machine-readability |
| V-10 | RDBC repo unmodified | Recursive last-write-time check; no write performed | `D-013` |

`V-5` is a **detection** check, not a guarantee: pattern scanning finds secret-shaped strings, and its passing means none were found, not that none could exist. Stated plainly here so the gate report does not overclaim.

---

## Out of scope for Phase 01

Named explicitly so scope creep is visible:

- Creating the GitHub remote or pushing (outward-facing; owner action — `D-030`)
- `SECURITY_POLICY.md`, `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md` — Phase 03 (`D-027`)
- `CAPABILITY_REGISTRY.md` — Phase 02 (`D-027`)
- Installing or upgrading any tool — Phase 02 owns capability decisions
- Any schema, state model, or code — Phase 04
- Anything touching Google Drive — Phase 05, and `BLOCKED` on `Q-004`
- Answering any of the nine open questions on the owner's behalf
- Starting Phase 02 (`D-007`)

---

## Completed phases

**Phase 00 — Decision Lock and Scope Control.** PASS (owner, 2026-07-28, unconditional). 12 files created, 30 decisions, 11 questions, 19 risks, 19 reviewer findings all addressed, rubric 4.00. Full record: `agent_runs/phase-00/PHASE_GATE_REPORT.md`.
