# Findings

Running log of material findings across phases. Newest phase first.

## Phase 01 — Workspace, Repository, and Project Memory (2026-07-28)

### F-01-01 — `R-19` is reduced but not closed: the repository is local-only
`git init -b main` ran as the phase's first action, and a baseline commit now exists. Every Phase 00 correction is recoverable for the first time. **But no remote exists**, so a disk failure still loses the entire project. `R-19`/`R-14` should move from "no version control at all" to "no off-machine copy" rather than being marked mitigated. Closing it requires the owner to create the private GitHub remote (`D-030`) — an outward-facing, account-level action reserved to the owner. Until then the mitigation is partial and should be described that way.

### F-01-02 — Google Cloud SDK is not installed, and no phase actually owns Google Cloud
Two related gaps, found independently by the Environment Inspector and the Repository Architect.

`gcloud` is **not installed** on this machine (confirmed two ways: invocation error plus `Get-Command`). `README.md` names Google Cloud as the platform for scheduled automation, and Phases 05 and 19 depend on that automation.

The larger finding is the second one: **no phase prompt names Google Cloud as a deliverable owner.** Phase 05 owns Google *Drive*; Phase 19 owns the weekly operating cycle. The infrastructure that would actually run scheduled jobs is assumed by the architecture and assigned to nobody. This is a genuine plan gap, not a tooling gap, and it is larger than the missing CLI. Recorded in `docs/PROJECT_BOUNDARIES.md` §3 as `UNRESOLVED`. Phase 02 (capability registry) is the natural place to surface it; the owner may need to decide whether a phase is missing from the plan.

Phase 01 does **not** install anything — Phase 02 owns capability decisions (`D-035`).

### F-01-03 — PowerShell 7 is absent; setup instructions must target Windows PowerShell 5.1
Only Windows PowerShell **5.1.26100.8894** is present; `pwsh` is not installed. 5.1 rejects `&&`, `||`, ternaries, and null-coalescing operators. Any setup instruction, script, or hook written for this machine must use 5.1-compatible syntax or it will fail at the prompt. Applied to `README.md`'s setup steps in this phase; later phases writing automation scripts need the same constraint. Docker is also absent — flagged, but no current phase depends on it.

### F-01-04 — My own verification scripts produced two false results before the deliverables did
This is the finding most worth carrying forward, because it undercuts the assumption behind `F-00-04`.

Phase 00 concluded that mechanical checks are more reliable than adversarial review and should run first. Both are true. But **the checking tool is itself unverified code**, and in this phase mine was wrong twice:

1. A tool-version probe reported `gh`, `node`, `npm`, and VS Code as `NOT INSTALLED`. All four are installed — the fault was argument splatting and `$LASTEXITCODE` handling in my helper function. Caught only because `gh --version` had been run successfully minutes earlier and the result contradicted a known fact.
2. A `.gitignore` check reported `.env.example` and `.vscode/extensions.json` as "wrongly ignored." Both are correctly tracked. `git check-ignore -v` prints negated patterns (`!.env.example`) as matches, and my script treated any output as "ignored." Re-run against **exit codes** — the authoritative signal — both passed.

Neither false result came from the deliverables under test. Both came from the instrument.

**Operational conclusion:** a mechanical check that reports a failure must be confirmed against a known-good fact before the failure is acted on, and a check that reports success proves nothing unless the check itself was exercised against a case it should fail. Prefer a tool's exit code over parsing its human-readable output. Phase 00's lesson stands — run mechanical checks first — with this correction: **an unverified checker produces unverified results, and a green check is not evidence until the checker has been shown to go red.**

### F-01-05 — `MASTER_PLAN.md` existed in every READ FIRST list and in no directory
`F-00-02` recorded that six `READ FIRST` inputs did not exist. `MASTER_PLAN.md` was the most consequential of them: **all 25 phase prompts list it unconditionally**, without an "if present" hedge, so every phase from 00 to 24 was scheduled to read a file that had never been created. Phase 00 worked around it. Now closed — `MASTER_PLAN.md` exists as the working plan of record (`D-034`), deliberately carrying live gate status and the question→phase dependency map rather than duplicating `MASTER_LINEAR_BUILD_PLAN.md`.

Still open from `F-00-02`: `SECURITY_POLICY.md`, `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md` (Phase 03) and `CAPABILITY_REGISTRY.md` (Phase 02). Phase 01 deliberately did not author them (`D-035`) — writing policy early would move approved architecture across a phase boundary.

### F-01-06 — Secrets exclusions were written before any secret could exist
`.gitignore` excludes `.env`, private keys, service-account and OAuth credential files, `secrets/`, and `data/private/` — none of which exist, and one of which (`data/private/`) is excluded on a question (`Q-009`) that will not be answered until Phase 04/17/18.

This ordering is the point. A `.gitignore` rule added after a file has been committed does not remove it from history; the secret must be treated as compromised and rotated. The exclusions therefore had to precede the first `git add`, which is the single edge in the Phase 01 task graph that genuinely could not be reordered. Recorded because the same reasoning should govern every future phase that introduces a new class of sensitive file: **exclude first, create second.**

## Phase 00 — Decision Lock and Scope Control (2026-07-28)

### F-00-01 — The repository is not under version control
The project directory is not a Git repository. Until Phase 01 initializes one, no file loss, overwrite, or corruption is recoverable, and there is no authorship audit trail. Tracked as `R-14` (security/access-control framing) and `R-19` (data-loss framing). This is an **active, present-tense** risk, not a future one.

### F-00-02 — Six of the Phase 00 prompt's `READ FIRST` inputs do not exist
The Phase 00 prompt directs reading `CLAUDE.md`, `MASTER_PLAN.md`, `SECURITY_POLICY.md`, `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md`, and `CAPABILITY_REGISTRY.md`. None exist — they are outputs of Phases 01, 02, and 03. The prompt hedges several with "if present," but `CLAUDE.md` and `MASTER_PLAN.md` are listed unconditionally. This is expected at day zero, not a defect, but it is recorded as a documented deviation rather than silently skipped. Tracked as `D-027`.

### F-00-03 — The quality rubric's passing threshold is partly unsatisfiable
`PROMPT_AND_BUILD_QUALITY_RUBRIC.md` requires "Security, permissions, testing, and failure handling" each to score 4+, but **"Security" is not among its 12 scoreable categories**. Every phase gate from 00 through 24 is scored against this threshold, so the defect is systemic rather than local. Tracked as `D-028` / `Q-011`. Interim handling: score "Permissions" as the nearest analogue, report "Security" as unscoreable, and do not silently treat one as satisfying the other.

### F-00-04 — "Testing" is an awkward rubric category for documentation-only phases
There is no code to execute in Phase 00, yet the rubric's threshold requires Testing ≥ 4 with no N/A tier. Scoring it N/A would silently void a passing condition; scoring it high because documents exist is precisely the "Claimed" 0-tier the rubric warns against. Resolution adopted: score what *is* mechanically verifiable in a documentation phase — cross-reference integrity, ID resolution, quote fidelity, status-vocabulary conformance, and arithmetic — and run those checks with recorded commands and output. This resolution should carry forward to every documentation-heavy phase.

### F-00-05 — Specialist self-reports of "no assumptions made" were unreliable
All three drafting specialists reported making no assumptions beyond what was permitted. Independent review found fabricated owner attributions on two `APPROVED` rows, a `CONFIRMED` label with no source, a confirmed constraint bundled with an unconfirmed design directive, and an owner's time-qualified "for now" silently hardened into an indefinite prohibition. **Operational conclusion:** a specialist's assertion that it made no assumptions carries no evidentiary weight. Independent adversarial review is load-bearing, not ceremonial, and future phases should not treat clean self-reports as reducing the need for it.

### F-00-06 — Owner intake had no durable record until review caught it
Every owner-derived decision cited a "task briefing" that existed only in conversation, violating Architecture Rule 1 (Markdown in the repo is authoritative). A future phase owner could not have audited whether any decision faithfully reflected what the owner said. Remedied by creating `INTAKE_RECORD.md`. **Process rule for future phases:** capture owner input to a durable file at the moment it is received, before any deliverable cites it.

### F-00-07 — Parallelizing dependent outputs caused a defect to propagate
The Product Strategist's three files cite twenty-nine D-/Q- identifiers owned by the Requirements Analyst; they were nonetheless assigned to run concurrently. The Strategist had to read the Analyst's in-progress files to cite them, and inherited an unconfirmed design directive, re-labelling it `CONFIRMED` in `SCOPE.md`. A cross-file contradiction also had to be repaired across both specialists' work simultaneously. Correct sequencing: Requirements Analyst → (Product Strategist ∥ Risk Analyst). Fault lies with the phase owner's task graph, not the specialist.

### F-00-08 — Risk register content was structurally orphaned
`RISK_REGISTER.md` was the only deliverable no other deliverable cross-referenced. Three items it flagged `UNRESOLVED` (no backup approver, no data-privacy policy, no security policy) appeared in neither `DECISIONS.md` nor `OPEN_QUESTIONS.md` — the two files a future phase would actually consult. Material unknowns can be documented and still be invisible. Remedied via Q-008, Q-009, D-027, and bidirectional cross-links.

### F-00-09 — A subagent wrote harness configuration
One specialist created `.claude/settings.local.json` containing two read-only Bash permission allowances. This is harness configuration, not project work, and is benign in content — but it was not an authorized Phase 00 deliverable. Retained and disclosed rather than silently deleted. Worth noting that subagents can write outside their assigned file scope.
