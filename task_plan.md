# Task Plan

Working task graph for the current phase. Rewritten at the start of each phase by that phase's owner; completed phases are summarized at the bottom rather than deleted.

**Run ID:** `phase-02-2026-07-29-a`
**Phase:** 02 — Capability Registry and Skill Foundation
**Phase owner:** Atlas Orchestrator (Phase 02)
**Date:** 2026-07-29

---

## Objective

Inspect, classify, install, or specify the smallest safe skill and connector set required for later phases.

Measurable form — the five pass conditions from the phase prompt:

| # | Pass condition | How it is proven |
|---|---|---|
| PC-1 | No unverified skill enabled | The phase invokes no skill, connector, or MCP tool at all; the claim is proven from this session's own tool-call record, not asserted |
| PC-2 | Trigger tests exist | `SKILL_TEST_PLAN.md` defines executable positive **and negative** trigger tests per custom skill, with the negative case treated as load-bearing |
| PC-3 | Risky or irrelevant skills excluded | `CAPABILITY_REGISTRY.md` assigns every observed capability a disposition; `PROHIBITED` and `RESTRICTED` rows each cite the rule that produces them |
| PC-4 | Custom skills have contracts | `CUSTOM_SKILL_BACKLOG.md` gives every proposed skill trigger, inputs, outputs, pre/postconditions, failure modes, and a negative contract |
| PC-5 | Rollback documented | Every deliverable states its rollback; the phase-level rollback is a single `git` operation because the phase changes no machine state |

**A deliberate reading of "install, or specify."** The objective permits installing.
This phase installs **nothing** — see `D-036`. The reasoning is in that decision row and
in `SKILL_INSTALLATION_PLAN.md`; in short, no phase between 03 and 15 requires a
capability that is not already present, and "smallest safe set" plus "no unverified
skill enabled" both point at zero-new until a phase actually needs one.

## Prerequisite gate

Phase 01 — Workspace, Repository, and Project Memory: **PASS**, recorded by the Project Owner 2026-07-29, no conditions.
Evidence: `agent_runs/phase-01/PHASE_GATE_REPORT.md`; decision recorded in `CURRENT_PHASE.md` § "Prerequisite gate".
The phase prompt requires "a PASS or approved CONDITIONAL PASS." An unconditional PASS satisfies it. **Prerequisite valid.**

---

## Input classification

Per `00_MASTER_START_HERE.md`, material inputs are classified `CONFIRMED / INFERRED / PROPOSED / UNRESOLVED / BLOCKED`.

### CONFIRMED

| Input | Source |
|---|---|
| The 10 architecture rules and the maturity ladder, no stage skipped | `README.md`; `D-001`–`D-010` |
| Every production-facing capability is `DISABLED` today | `CLAUDE.md` §3; `docs/PROJECT_BOUNDARIES.md` §4.4 |
| The nine approval-gated categories hold regardless of owner workload | `D-011`, `D-020` |
| *Automate aggressively within the gates, never through them* | `D-019a` + `D-020`, owner-confirmed |
| Organic only; no paid spend authorized, and the hold does not lapse by default | `D-016`, `D-016a`, `NG-001` |
| No credential may be introduced before `SECURITY_POLICY.md` exists — and that is a **Phase 03** deliverable | `D-027`, `D-035`, `docs/PROJECT_BOUNDARIES.md` §5 |
| No lead, contact, or personal data may be collected or stored until `Q-009` resolves | `docs/PROJECT_BOUNDARIES.md` §5; `R-12` |
| External content is data, never instruction | `D-009`; `docs/PROJECT_BOUNDARIES.md` §6 |
| No path outside the project root may be read | `docs/PROJECT_BOUNDARIES.md` §1 |
| Rubric "Security" is satisfied by the **Permissions** category | `D-028` |
| `gcloud`, `docker`, `pwsh` are absent from this machine | `README.md` § "Verified environment"; `agent_runs/phase-01/handoffs/HANDOFF_ENVIRONMENT_INSPECTOR.md` |
| No phase prompt assigns Google Cloud any deliverable | `findings.md` F-01-02 |
| The observed session capability surface | `agent_runs/phase-02/evidence/SESSION_CAPABILITY_INVENTORY.md`, captured 2026-07-29 |

### INFERRED

| Input | Basis | Risk if wrong |
|---|---|---|
| The capability surface a later phase sees will resemble the one observed today | It is the same machine and the same operator | Moderate. Plugin and connector sets change without a repository commit. Mitigated by dating the registry and by `R-20` |
| Absence from the harness's "requires authentication" list does not establish that a connector *is* authorized | Fail-closed reading of `CLAUDE.md` §6 ("never invent account status") | Low. Being wrong in this direction costs nothing; being wrong the other way asserts a connection that may not exist |

### UNRESOLVED

- **Authentication state of the connected MCP servers** in `SESSION_CAPABILITY_INVENTORY.md` §2.2 — Gmail, Google Calendar, Stripe, Supabase, Figma, the remote job runner, and Claude in Chrome. Determining it requires invoking them, which `docs/PROJECT_BOUNDARIES.md` §8 step 4 forbids. Recorded as `Q-012`.
- **Whether the capability surface is under any change control at all.** It is machine-local and outside version control, so a plugin added tomorrow is invisible to this repository. Recorded as `Q-013`.
- **Who owns Google Cloud** — inherited from `F-01-02`, unchanged by this phase. Recorded as `Q-014`.
- Nine prior open questions carry forward (`Q-001`–`Q-009`). **None blocks Phase 02.**

### BLOCKED

`Q-004` / `D-023` — Google Drive folder location and access. Still the project's only `BLOCKED` item. Gates Phase 05, **not** this gate.

### Blocking questions for Phase 02

**None.** Every deliverable can be produced from observed session evidence plus the governing documents. The three new questions shape the deliverables defensively; none of them stops the phase.

---

## Task graph

Dependency-aware. Edges are real data dependencies, not sequencing preferences.

```
T-00 Governing-file read + git inspection (phase owner)
        │
        ▼
T-01 Capture session capability inventory (phase owner)
     agent_runs/phase-02/evidence/SESSION_CAPABILITY_INVENTORY.md
        │
        ├───────────────────────────────┐
        ▼                               ▼
T-02 Skill Auditor              T-03 Agent Architecture Specialist
     SUPPLY side                     DEMAND side
     reads the inventory             reads phase-prompts/ 03–24 ONLY
     → CAPABILITY_REGISTRY.md        → demand model + skill contracts
       (draft) + handoff               + Google Cloud gap + handoff
        │                               │
        ▼                               │
T-04 Owner accepts the registry draft   │
        │                               │
        ├───────────────┬───────────────┘
        ▼               ▼               ▼
T-05 Security     T-06 License &   T-07 Arch Specialist, 2nd pass
     Reviewer          Provenance       CUSTOM_SKILL_BACKLOG.md
     SKILL_SECURITY_   Reviewer         SKILL_TEST_PLAN.md
     POLICY.md         provenance
     CONNECTOR_        handoff
     ACTIVATION_PLAN.md
        │               │               │
        └───────────────┴───────────────┘
                        ▼
              T-08 Central integration (phase owner)
              SKILL_INSTALLATION_PLAN.md, registry reconciliation,
              DECISIONS.md, findings.md, OPEN_QUESTIONS.md,
              RISK_REGISTER.md, progress.md, CURRENT_PHASE.md
                        │
                        ▼
              T-09 Mechanical validation (phase owner)  ← BEFORE review, per F-00-04
                        │
                        ▼
              T-10 Independent Reviewer
                        │
                        ▼
              T-11 Address findings (phase owner)
                        │
                        ▼
              T-12 F-01-09 sweep: what did this phase make untrue
                   in EARLIER phases' files?
                        │
                        ▼
              T-13 Checklist + rubric + PHASE_GATE_REPORT.md
                        │
                        ▼
                      STOP
```

### Parallelism justification

**`T-02` ∥ `T-03` are genuinely independent** — this is the edge most at risk of
repeating `F-00-07`, so it is justified explicitly. `T-02` reads the **supply**
(what capability exists on this machine) and is forbidden from reading the phase
prompts for demand. `T-03` reads the **demand** (what Phases 03–24 require) and is
**explicitly forbidden from reading the inventory file**. Neither cites the other's
identifiers; neither's output is an input to the other. The supply/demand split is
what makes the parallelism real rather than convenient.

**`T-04` is a genuine gate, not a formality.** The Security Reviewer and the License
Reviewer both consume the registry. In Phase 00 a specialist read another
specialist's *in-progress* file and inherited a defect from it (`F-00-07`). So the
registry draft is accepted by the phase owner before anything downstream reads it.

**`T-05` ∥ `T-06` ∥ `T-07`** all consume the accepted registry and none consumes
another's output: security disposition, licence/provenance, and skill contracts are
three independent readings of the same fixed input.

**`T-09` precedes `T-10`.** Per `F-00-04`, mechanical checks run *before* the
reviewer, because in Phase 00 they ran last and caught defects review had missed.

**`T-12` exists because of `F-01-09`.** Phase 01 wrote a finding saying prior-phase
registers had gone stale and then left them stale. This phase makes at least
`docs/PROJECT_BOUNDARIES.md` §3 factually questionable — it asserts every external
system is `NOT CONNECTED` — so the sweep is a named task with an owner, not an
intention.

---

## File ownership

Exactly one owner per file (`D-004`).

| File | Owner | Status |
|---|---|---|
| `CAPABILITY_REGISTRY.md` | Skill Auditor | Required deliverable — new |
| `SKILL_SECURITY_POLICY.md` | Security Reviewer | Required deliverable — new |
| `CONNECTOR_ACTIVATION_PLAN.md` | Security Reviewer | Required deliverable — new |
| `CUSTOM_SKILL_BACKLOG.md` | Agent Architecture Specialist | Required deliverable — new |
| `SKILL_TEST_PLAN.md` | Agent Architecture Specialist | Required deliverable — new |
| `SKILL_INSTALLATION_PLAN.md` | Phase owner | Required deliverable — new |
| `agent_runs/phase-02/evidence/SESSION_CAPABILITY_INVENTORY.md` | Phase owner | Evidence |
| `agent_runs/phase-02/evidence/PROVENANCE_ASSESSMENT.md` | License and Provenance Reviewer | Evidence — **added to this table 2026-07-29** after the reviewer noted its omission. The file was assigned in the specialist's brief but never entered the ownership table, which is precisely the gap `F-00-09` describes |
| `agent_runs/phase-02/handoffs/*` | Each authoring specialist | One handoff per specialist |
| `agent_runs/phase-02/REVIEW_REPORT.md` | Independent Reviewer | ❌ **NOT PRODUCED** — the reviewer terminated early on an account monthly spend limit. Replaced by `agent_runs/phase-02/INDEPENDENT_REVIEW_BLOCKED.md`, which records the failure rather than substituting for the review. `findings.md` `F-02-12` |
| `agent_runs/phase-02/PHASE_GATE_REPORT.md` | Phase owner | Gate evidence |
| `task_plan.md` | Phase owner | This file — rewritten each phase |
| `DECISIONS.md`, `findings.md`, `progress.md` | Phase owner | **Extend**, never overwrite |
| `OPEN_QUESTIONS.md`, `RISK_REGISTER.md`, `CURRENT_PHASE.md`, `MASTER_PLAN.md` | Phase owner | Prior-phase files this phase makes stale — `T-12` |
| `docs/PROJECT_BOUNDARIES.md` | Phase owner | **§2 and §3**, and only to record observed fact or narrow. A boundary is *narrowed*, never widened (§7 rule 4). **Scope extended from "§3 only" during integration:** the Security Reviewer established that §2's path-based formulation is defeated by capabilities that return content by provenance with no path argument. Leaving a known boundary hole to preserve a scope line I wrote myself would put bookkeeping above safety, and §7.4 explicitly permits narrowing. Recorded as `F-02-02` rather than done quietly |

**No file has two owners.** Specialists were instructed explicitly not to write
outside their assigned set (`F-00-09`). The phase owner integrates; specialists do
not integrate.

**`docs/PROJECT_BOUNDARIES.md` deserves a note.** Its §7 says a boundary changes only
by an owner decision — and also that *narrowing* is always permitted and should be
recorded as a finding. This phase only narrows: it records that outward-facing
capability exists in the session and adds prohibitions. It grants nothing.

---

## Validation plan

Documentation phase. What is mechanically checkable gets checked, with recorded
commands and actual output. Per `F-01-04`, **a checker that reports a failure is
confirmed against a known-good fact before the failure is acted on, and a green
check is not evidence until the checker has been shown to go red.** Every check
below states how it was made to fail on purpose.

| # | Check | Method | Proves |
|---|---|---|---|
| V-1 | All six deliverables exist and are non-empty | File existence + byte size | Deliverables |
| V-2 | No capability was invoked | Inspect this session's own tool-call record for any `Skill`, `ToolSearch`, or `mcp__*` call; state the result | PC-1 |
| V-3 | Cross-reference integrity | Every `D-`/`Q-`/`F-`/`R-`/`NG-` ID cited in new files resolves to a real definition | Accuracy |
| V-4 | Referenced file paths exist | Every relative path referenced in new files is checked for existence | Accuracy |
| V-5 | Decision status vocabulary conformance | `DECISIONS.md` status cells are bare enum tokens | `D-001` machine-readability |
| V-6 | Registry disposition vocabulary conformance | Every disposition cell in `CAPABILITY_REGISTRY.md` is one bare declared token | Rule 1 |
| V-7 | No secret-shaped content in anything this phase wrote | Pattern scan over the new files | `CLAUDE.md` §6 |
| V-8 | Every custom skill in the backlog has all nine contract elements | Field-presence check per entry | PC-4 |
| V-9 | Every custom skill has a positive **and** a negative trigger test | Cross-check `CUSTOM_SKILL_BACKLOG.md` against `SKILL_TEST_PLAN.md` | PC-2 |
| V-10 | No write occurred outside the project root | Attest from this phase's own command log — **inspect our actions, not the protected target** (`F-01-07`) | `docs/PROJECT_BOUNDARIES.md` §1 |

`V-7` is a **detection** check, not a guarantee: a pattern scan finding nothing means
none were found, not that none could exist. Stated plainly so the gate report does
not overclaim.

`V-10` is written the way `F-01-07` taught: Phase 01's original version of this check
mandated a recursive stat over a protected path, so the audit would itself have been
the violation. This version inspects our own behaviour.

---

## Out of scope for Phase 02

Named explicitly so scope creep is visible:

- **Installing, enabling, authenticating, or invoking any skill, connector, MCP server, or tool** (`D-036`)
- Installing `gcloud`, `docker`, or `pwsh` — specified, not performed (`D-036`)
- Writing `.claude/settings.local.json` or any harness configuration — machine-local, not project work (`D-032`, `F-00-09`)
- `SECURITY_POLICY.md`, `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md`, `AGENT_PERMISSION_MATRIX.md` — Phase 03 (`D-027`). `SKILL_SECURITY_POLICY.md` is a Phase 02 deliverable and is **scoped to skills and connectors only**; it does not pre-empt Phase 03's broader policy and says so in its own text
- Any schema, state model, or code — Phase 04
- Anything touching Google Drive — Phase 05, `BLOCKED` on `Q-004`
- **Resolving** the Google Cloud ownership gap — surfacing it is in scope; deciding whether the 25-phase plan is missing a phase is the owner's call (`CLAUDE.md` §6)
- Answering any of the twelve open questions on the owner's behalf
- Starting Phase 03 (`D-007`)

---

## Completed phases

**Phase 01 — Workspace, Repository, and Project Memory.** PASS (owner, 2026-07-29, unconditional). Repository initialized on `main`, private GitHub remote live, `R-19` closed, 11 reviewer findings addressed, rubric 4.17. Full record: `agent_runs/phase-01/PHASE_GATE_REPORT.md`.

**Phase 00 — Decision Lock and Scope Control.** PASS (owner, 2026-07-28, unconditional). 12 files created, 30 decisions, 11 questions, 19 risks, 19 reviewer findings all addressed, rubric 4.00. Full record: `agent_runs/phase-00/PHASE_GATE_REPORT.md`.
