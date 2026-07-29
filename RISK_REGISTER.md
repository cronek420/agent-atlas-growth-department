# Risk Register

**Project:** agent-atlas-growth-department (marketing operations build package for Rough Draft Builders Club)
**Phase:** 00 — Decision Lock and Scope Control; amended by Phase 01
**Owner of this file:** Risk Analyst (specialist), integrated by Phase 00 Owner; amended by the Phase 01 Owner
**Status as of:** 2026-07-29

> **Phase 01 amendment (2026-07-29).** `R-14` and `R-19` were written at day zero, when no Git repository existed, and asserted that as a `CONFIRMED` present-tense fact. Phase 01 initialized the repository, which made both descriptions **false** while they still read as confirmed. Both are now reframed rather than closed: local recovery exists, but no off-machine copy does. Neither is marked `MITIGATED` — that requires the private remote (`D-030`), an owner action.
>
> This amendment was missed during Phase 01's own integration and caught only when the Project Owner questioned the working-tree state afterward. `findings.md` **F-01-09** records why: the phase wrote a *finding* saying the register should be updated, and never updated the register.

## Purpose and scope

This register identifies risks visible at Phase 00 (day zero: no git repository, no code, no external integrations, no accounts created). It is forward-looking and does not assert that any incident, test, or account status has occurred — none has, because nothing has launched. Risks are grounded in:

- The confirmed project context in `README.md` and `MASTER_LINEAR_BUILD_PLAN.md`.
- Owner-confirmed facts from the Phase 00 intake (see "Basis" column).
- General, well-established knowledge about platform policy regimes (e.g., "Meta enforces commerce/business-messaging policies," "WhatsApp requires opt-in for business messaging"). No specific account, clause citation, or enforcement outcome is asserted.

Where a risk's mitigation depends on a file or phase that does not exist yet, this is marked explicitly rather than assumed complete.

## How to read this table

| Field | Meaning |
|---|---|
| ID | Stable identifier, `R-##`, referenced by other Phase 00 deliverables |
| Description | The risk in plain language |
| Category | One of: Solo-Operator Bandwidth, Platform/Account, Automation/LLM, Compliance, Security, Process, Scope/Dependency, Data-Loss |
| Likelihood | Qualitative: Low / Medium / High, given current (pre-launch) project state |
| Impact | Qualitative: Low / Medium / High / Critical if realized |
| Basis | CONFIRMED (owner-stated or repo fact) or GENERAL (established platform-policy knowledge) — never invented specifics |
| Mitigation (planned) | Documentation-only plan; no mitigation has been implemented yet |
| Owner | Who is accountable for the mitigation (role, since no individuals beyond the solo operator exist yet) |
| Status | OPEN / MONITORING / MITIGATED / ACCEPTED |

No risk below is marked MITIGATED, because no phase past 00 has executed and no code or integration work has been performed in this phase.

---

## 1. Solo-Operator Bandwidth Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Owner is a solo operator with a low time budget. The system design routes many actions through human approval (claims, pricing, discounts, testimonials, direct outreach, complaints, controversial topics, spending, paid advertising — per README success criteria). If approval volume exceeds available review time, an approval queue backlog forms, stalling content/outreach and creating pressure to bypass gates. | High | High | CONFIRMED (owner stated low time budget; README lists the approval-gated action categories) | Phase 15 (Approval Queue and Human Review Workflow) must design batching, digestible review packets, and explicit queue-age limits sized to a low-time-budget solo operator, not a team. "Approval throughput vs. owner availability" is recorded as an explicit constraint carried into Phase 15 sizing decisions. Directly related to `OPEN_QUESTIONS.md` **Q-010**, which asks the owner to confirm the precedence between the low-time-budget constraint (D-019) and the approval gates (D-011). | Project Owner (Q-010); Phase 15 Owner to design | OPEN |
| R-02 | Single point of failure: the solo operator is the only approver for every gated action category. Their unavailability (illness, travel, overload) halts all publishing, outreach, and spend decisions system-wide, with no documented backup approver or escalation path. | Medium | High | CONFIRMED (owner is sole operator; README mandates human approval for the listed categories with no alternate-approver mechanism described) | Now tracked as an owner decision in `OPEN_QUESTIONS.md` **Q-008**, which asks the owner to choose between naming a backup approver, requiring auto-pause on unavailability, or explicitly accepting the single point of failure. Phase 03 (Governance/Approval Policies) and Phase 21 (Alerts/Incident Response) implement whichever is chosen. *(Cross-link added per Reviewer Finding 6 — this was flagged UNRESOLVED here but appeared in no owner-facing question.)* | Project Owner (to decide, Q-008); Phase 03 / Phase 21 Owner (to implement) | OPEN |
| R-03 | Reviewer/approver fatigue from a 25-phase linear build plan plus ongoing operational approvals could lead to superficial ("rubber-stamp") reviews, undermining the human-approval safety mechanism the whole architecture relies on (Rule 6: independent review; Rule 10: capability autonomy ladder). | Medium | High | CONFIRMED (25-phase plan in MASTER_LINEAR_BUILD_PLAN.md; README architecture rule 6 requires independent review every phase; solo operator is the only available human) | Keep phase-gate reports and approval packets short and decision-focused; consider (in a later phase) minimum-information review templates so approvals are fast without being shallow. No implementation in Phase 00. | Phase Owner (each phase) | OPEN |

## 2. Platform / Account Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-04 | Candidate platforms Facebook, Instagram, and WhatsApp are all under Meta's policy umbrella; a policy violation, suspension, or enforcement action on one Meta-owned surface can cascade to linked business assets across others. | Low (pre-launch; no accounts exist yet) | High (if realized post-launch) | CONFIRMED directional platform list (owner-stated, non-locked) + GENERAL knowledge that Meta operates shared business-account infrastructure across FB/IG/WhatsApp | Platform-specific policy review belongs to Phase 10 (Platform Strategy and Rollout Selection) before any account creation; Phase 11 (Social Presence Launch Kits) should include a human verification checklist per platform. No accounts exist yet, so no exposure currently. | Phase 10 Owner (future) | MONITORING |
| R-05 | WhatsApp Business messaging has strict opt-in/consent and business-initiated-message rules; TikTok has its own content and commerce policies. Building outreach or content-producing capability (Phase 13+) without first encoding these constraints risks non-compliant messaging once publishing capability is enabled. | Low (pre-launch) | High (if realized) | GENERAL knowledge that WhatsApp Business Policy requires opt-in for business-initiated messages, and that TikTok enforces its own content/commerce rules — no specific clause or enforcement outcome asserted | Compliance constraints must be captured as explicit, testable rules no later than Phase 03 (Governance/Security/Approval/Autonomy Policies) and re-verified at Phase 10 platform selection, before any Phase 16 publishing adapter is built. | Phase 03 Owner / Phase 10 Owner (future) | OPEN |
| R-06 | Platform policies, APIs, and terms of service change over time. A rollout plan or adapter built against today's understanding of a platform's rules may be stale by the time later phases (13, 16, 17) reach implementation, given the length of the 25-phase linear plan. | Medium | Medium | GENERAL knowledge that social/messaging platforms revise APIs and policies periodically; CONFIRMED that the plan is long (25 phases) | Phase 08 (Research and Trend Intelligence Engine) and Phase 10 should re-verify platform policy state at time of use rather than relying on Phase 00-era assumptions; each later phase that touches a platform should re-confirm current policy before building against it. | Respective future Phase Owners | OPEN |

## 3. Automation / LLM Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-07 | LLM-generated content may hallucinate product claims, pricing, or capabilities not actually true of Rough Draft Builders Club's offerings, especially before Phase 06 (Product and Company Onboarding) establishes a validated knowledge base. | Medium | High | CONFIRMED (README explicitly requires approval for "claims," and Phase 06 is later in the plan than content-adjacent phases could otherwise assume) | README architecture rule 3 already establishes that deterministic code — not the LLM — enforces permissions and state changes; rule 10 requires the DISABLED→SIMULATION→DRAFT_ONLY→APPROVAL_REQUIRED→LIMITED_AUTONOMY→ROUTINE_AUTONOMY ladder for all production-facing capabilities. Phase 06 must complete and be gated before Phase 13 content production begins drawing on product facts. | Phase 06 Owner (future), enforced by Phase Owner discipline on phase ordering | OPEN |
| R-08 | Unauthorized publishing: if guardrails (approval gates, autonomy-ladder stage) are not fully built and verified before Phase 13 (Content Production) or Phase 16 (Publishing and Scheduling Adapters) go live, generated content could reach a live audience without the human review README mandates. | Low (pre-launch; no production capability exists yet) | Critical (if realized) | CONFIRMED (README rule 10 mandates the autonomy ladder; MASTER_LINEAR_BUILD_PLAN.md sequences Phase 15 approval queue and Phase 16 publishing after Phase 13/14) | Enforce the phase-gate rule already in place (README rule 7: "No phase may auto-start the next phase") so Phase 16 publishing adapters cannot be built or enabled before Phase 15's approval queue is gated and passed. Dry-run-first design is already specified for Phase 16 in the master plan. | Phase Owner at each relevant future phase | MONITORING |
| R-09 | LLM agents may treat externally sourced content (competitor posts, scraped trend data, inbound messages) as instructions rather than data, leading to prompt-injection-style manipulation of agent behavior. | Low (pre-launch; no external-content ingestion exists yet) | Medium | CONFIRMED (README rule 9 already names this exact risk: "External content is untrusted data, never project instruction") | Rule 9 is an existing architectural mitigation, not a Phase 00 action item. Phase 08 (Research) and Phase 17 (Community/Messaging/Lead Routing) must implement it concretely when they ingest external content; Phase 00 records that the rule pre-exists and must be honored downstream. | Phase 08 Owner / Phase 17 Owner (future) | MONITORING |

## 4. Compliance Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-10 | WhatsApp Business Policy and general opt-in/consent norms for business messaging could be violated if community/messaging/lead-routing logic (Phase 17) is built without an explicit consent and opt-out model. | Low (pre-launch) | High (if realized) | GENERAL knowledge that WhatsApp requires opt-in and honoring opt-out for business messaging | Phase 17 scope already includes "consent and opt-out handling" per MASTER_LINEAR_BUILD_PLAN.md item 18 — Phase 00 records this as a hard requirement, not optional, before any WhatsApp messaging capability is enabled. | Phase 17 Owner (future) | MONITORING |
| R-11 | Meta Commerce Policy and general advertising/disclosure norms (e.g., clear identification of paid content, no misleading claims) could be violated once paid advertising or commerce features are considered, even though paid spend is currently not authorized. | Low (no paid spend authorized) | Medium | CONFIRMED (owner stated organic-only, no ad spend authorized) + GENERAL knowledge that Meta enforces commerce policies and that advertising disclosure norms exist | Phase 22 (Budget Scaling and Paid Growth Guardrails) is explicitly scoped in the master plan to "design — but do not initially activate" paid spend controls. No paid-spend work should occur before Phase 22, consistent with the owner's current organic-only posture. | Phase 22 Owner (future) | ACCEPTED (no spend authorized; risk currently dormant) |
| R-12 | Any lead or contact data collected (via forms, DMs, WhatsApp conversations) introduces data-privacy handling obligations (e.g., not proactively compiling personal information across sources, secure storage, retention/deletion expectations) that are not yet defined for this project. | Low (pre-launch; no data collection exists yet) | Medium | GENERAL knowledge that collecting personal/contact data creates privacy handling obligations; CONFIRMED no data model exists yet | Phase 04 (Data Contracts and State Model) must define lead/contact data handling, retention, and access rules before Phase 17 lead routing goes live. No data-privacy policy exists in the repo as of Phase 00; now tracked as an owner decision in `OPEN_QUESTIONS.md` **Q-009**. *(Cross-link added per Reviewer Finding 6.)* | Project Owner (to decide, Q-009); Phase 04 Owner (to implement) | OPEN |

## 5. Security Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-13 | Secrets or credentials (API keys, platform tokens) could be committed to the repository or exposed in logs once integrations begin, especially given many future phases (10, 16, 17, 18) require external API access. | Low (pre-launch; no credentials exist yet) | Critical (if realized) | CONFIRMED — `user-guide/USER_INSTRUCTIONS.md` ("Never paste secrets into prompts") explicitly prescribes `.env` for local development, Google Secret Manager for production, and `.env.example` with placeholder names only; the Phase 00 mandate states "Never expose secrets." *(Source corrected per Reviewer Finding 13: originally miscited to README, which contains no such content, and used "implies" under a CONFIRMED label.)* | No SECURITY_POLICY.md exists yet in this repository as of Phase 00 — now tracked as `DECISIONS.md` D-027. An explicit secrets-handling policy (`.env.example` pattern, `.gitignore` rules, no secrets in Markdown/logs) must exist before any credential is introduced in Phase 02 (Capability Registry) or later. | Phase 03 Owner (future) | OPEN |
| R-14 | ~~Repository does not yet exist under version control~~ **UPDATED 2026-07-29:** a Git repository exists on `main` with an authorship trail, and a **private** GitHub remote now provides account-level access control. **What remains open:** no branch protection is configured (`main` accepts force-pushes — one was used to reconcile the auto-init stub), and no access-control policy exists to govern the repo. Distinct from R-19's data-loss framing. | Low | Medium | CONFIRMED (remote exists, `private=true`; no branch-protection ruleset configured) | **Partially mitigated.** `D-029` created the repository, `D-030` the private remote. **Not closed:** branch protection on `main` is unconfigured, and Phase 03 owns the access-control policy (`AGENT_PERMISSION_MATRIX.md`, `SECURITY_POLICY.md`). Single-approver SPOF (`Q-008`) also bears on who may approve changes. | Phase 03 Owner (policy); Project Owner (branch protection) | MONITORING |

## 6. Process Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-15 | A phase could auto-advance to the next phase without an explicit gate, or an agent could silently change previously approved architecture, producing contradictory decisions across phases as the 25-phase plan progresses. | Low | High | CONFIRMED (this exact risk is already named and countered by README rules 6 and 7: independent review + no auto-start of next phase) | Rules 6 and 7 are existing architectural mitigations already in place in README.md, not new work for Phase 00. This entry records the risk and confirms the mitigating rule exists; ongoing discipline (Phase Owner stopping after each gate report, as this phase's own instructions require) is the operative control. | Every future Phase Owner | MITIGATED (by existing README rules 6 and 7; contingent on consistent enforcement each phase) |
| R-16 | Decisions made in early phases (e.g., Phase 00 scope/goals) could be silently contradicted or re-litigated in later phases without a visible record, causing drift from what the owner actually approved. | Low | Medium | CONFIRMED (README rule 8: "Unknown values remain UNRESOLVED or BLOCKED"; this phase's own deliverable list includes DECISIONS.md as the system of record) | DECISIONS.md (a sibling Phase 00 deliverable, owned by the Requirements Analyst per this phase's task split) is the intended system of record; later phases should be required to check it before altering scope. No mechanism yet enforces this check automatically — noted as a candidate for Phase 03 governance rules. | Phase 03 Owner (future) | OPEN |

## 7. Scope-Creep / Dependency Risks

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-17 | The 25-phase linear build plan is long. Effort could expand within a phase beyond its stated objective (scope creep), or later phases could be started prematurely without their prerequisite phase gate passing. | Medium | Medium | CONFIRMED (MASTER_LINEAR_BUILD_PLAN.md's "Dependency rule": "Each phase depends on the prior phase gate") | SCOPE.md and NON_GOALS.md (sibling Phase 00 deliverables) exist specifically to bound this. The dependency rule already in MASTER_LINEAR_BUILD_PLAN.md is the structural mitigation; this Phase 00 register simply flags it as an ongoing risk to monitor across all 25 phases. | Phase Owner (each phase) | MONITORING |
| R-18 | Platform APIs, connectors, and MCP integrations selected or built in later phases (e.g., Phase 02 Capability Registry, Phase 16 Publishing Adapters, Phase 18 Analytics) may change, deprecate, or require re-authorization between the time they are chosen and the time they are used, given the plan's length. | Medium | Medium | GENERAL knowledge that third-party APIs and connectors change over time; CONFIRMED plan length (25 phases) | Each future phase that depends on an external API/connector should re-verify current availability and terms at time of use rather than relying on Phase 00/02-era assumptions. No action needed in Phase 00 beyond flagging this as a standing risk. | Respective future Phase Owners | OPEN |

## 8. Data-Loss Risk (Current State)

| ID | Description | Likelihood | Impact | Basis | Mitigation (planned) | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-19 | ~~The repository is not yet initialized under version control~~ ~~**REFRAMED 2026-07-29:** version control exists but there is no off-machine copy~~ **CLOSED 2026-07-29.** Version control exists (`git init -b main`, Phase 01's first action) **and an off-machine copy now exists**: all 6 commits are mirrored to the private GitHub remote `cronek420/agent-atlas-growth-department`. Disk failure, theft, ransomware, or folder deletion no longer lose the project or its history. | Low (residual only: work committed locally but not yet pushed) | High | CONFIRMED (verified 2026-07-29: local `HEAD` = remote `main` = `929bab5`; `git rev-list --count @{u}..HEAD` = 0; visibility `private`) | **MITIGATED.** Both recovery paths are proven rather than asserted: in-place recovery was demonstrated when an encoding bug corrupted 73 characters in `DECISIONS.md` and `git checkout --` restored it; off-machine recovery now exists via the remote. **Residual risk:** the mirror is only as current as the last `push`. Work committed locally and not pushed is still single-copy. Standing practice: push at every phase gate, at minimum. | Project Owner | **MITIGATED** |

---

## Summary counts

| Category | Open | Monitoring | Mitigated | Accepted |
|---|---|---|---|---|
| Solo-Operator Bandwidth | 3 | 0 | 0 | 0 |
| Platform/Account | 2 | 1 | 0 | 0 |
| Automation/LLM | 1 | 2 | 0 | 0 |
| Compliance | 1 | 1 | 0 | 1 |
| Security | 1 | 1 | 0 | 0 |
| Process | 1 | 0 | 1 | 0 |
| Scope/Dependency | 1 | 1 | 0 | 0 |
| Data-Loss | 0 | 0 | 1 | 0 |
| **Total** | **10** | **6** | **2** | **1** |

Total = 19, matching R-01 through R-19. *(Corrected by the Phase 00 Owner per Independent Reviewer Finding 11: Compliance Monitoring was overstated as 2 — R-10 is MONITORING, R-11 is ACCEPTED, R-12 is OPEN — which made the grand total sum to 20 against only 19 risks.)*

**Recount 2026-07-29 (Phase 01 close-out).** Two transitions, both driven by the private remote coming online (`D-030`):

| Risk | Was | Now | Why |
|---|---|---|---|
| `R-19` Data-Loss | OPEN | **MITIGATED** | An off-machine copy exists — 6 commits mirrored to the private GitHub remote. This risk was live and unmitigated for the entire span of Phases 00 and 01 |
| `R-14` Security | OPEN | **MONITORING** | Account-level access control now exists via the private remote; branch protection and the Phase 03 access-control policy do not |

Totals move `12/5/1/1` → `10/6/2/1`, still summing to 19. **`R-19` is the first risk this project has actually closed by building the control rather than by deciding not to do the risky thing.**

## Notes on classification discipline

- No risk in this register is marked MITIGATED unless the mitigating rule or control already exists in the repository today (README architecture rules 6/7 for R-15).
- No risk is marked ACCEPTED unless the owner has already made an explicit, confirmed decision that removes or defers it (R-11: organic-only posture confirmed, so paid-advertising compliance exposure is currently dormant by owner choice, not by control implementation).
- Every other risk that depends on a future phase's deliverable (SECURITY_POLICY.md, data-privacy rules, backup-approver policy, etc.) is left OPEN or MONITORING and explicitly names which future phase owns closing it. None of those future-phase deliverables exist yet as of Phase 00.
- This register does not assert any platform account exists, any test was executed, or any incident has occurred. All platform/compliance entries describe exposure that would arise **if and when** the corresponding capability is built and enabled, consistent with the project's current pre-launch, documentation-only state.
