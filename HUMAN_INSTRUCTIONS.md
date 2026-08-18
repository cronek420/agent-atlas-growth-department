# Agent Atlas Growth Department — Human Instructions

This file is the plain-English operator guide for the human owner of Agent Atlas. It does not replace the repository's governance files. If this guide conflicts with `APPROVAL_POLICY.md`, `AUTONOMY_POLICY.md`, `BUDGET_POLICY.md`, `SECURITY_POLICY.md`, `PUBLISHING_POLICY.md`, `MESSAGING_POLICY.md`, `DATA_RETENTION_POLICY.md`, `DECISIONS.md`, or the deterministic policy registry, the stricter machine-enforced rule wins.

## 1. What this project is

Agent Atlas Growth Department is designed to perform growth work with increasing levels of automation while keeping consequential actions behind explicit controls. Agents may research, analyze, prepare drafts, organize work, and execute only the actions their current capability/autonomy state permits.

The goal is useful autonomy, not unrestricted autonomy.

## 2. What you should normally do

Your normal job is to review exceptions and consequential actions rather than manually operate every step.

When Atlas presents a request, check:

1. What action is proposed?
2. Who or what will be affected?
3. Is anything being sent, published, purchased, deleted, deployed, or changed externally?
4. What will it cost now and on a recurring basis?
5. Can the action be reversed?
6. What evidence supports the recommendation?
7. Does the request clearly show the exact content/action you are approving?

Approve only the specific action shown. Approval for one action is not blanket permission for similar future actions.

## 3. Actions that require human approval

Treat the following as human-gated unless the repository's deterministic policy explicitly shows that a narrowly defined action has already earned a permitted autonomy level:

- spending money or starting a paid service
- changing budgets or financial limits
- sending direct outreach or messages as the business
- publishing public-facing content
- deploying or changing production systems
- creating or changing production accounts, credentials, permissions, or integrations
- destructive deletion or irreversible data changes
- changing governance, approval, security, or autonomy rules
- promoting an agent/capability to a higher autonomy level

Never approve a vague request such as “do whatever is needed.” Require the proposed action and scope to be visible.

## 4. What Atlas should do without bothering you

Within policy, Atlas should handle routine reversible work itself, including research, analysis, internal drafts, planning, classification, organization, simulations, verification, reports, test execution, and preparation of approval-ready packages.

A good approval request should arrive with the work already prepared so your decision is mostly **Approve / Reject / Revise**.

## 5. Approval response format

Use simple responses when an approval request is unambiguous:

- `APPROVE` — approve exactly the presented action.
- `REJECT` — do not execute it.
- `REVISE: <instruction>` — change the proposal and bring it back for approval.
- `STOP` — stop the affected autonomous workflow and return it to a safe state.

Do not put passwords, API keys, card numbers, authentication codes, or other secrets in approval comments or committed files.

## 6. Money and subscriptions

Before approving spending, verify that the request shows the expected amount, whether it is one-time or recurring, the vendor/service, purpose, and cancellation implications.

A free trial that automatically becomes paid should be treated as recurring spending.

Atlas should prefer the lowest-cost reversible experiment that can answer the business question. It should not increase a budget merely because an existing budget was available.

## 7. Messaging and outreach

Before approving an external message or campaign, verify the recipient/audience, sender identity, exact message or approved template, channel, volume, and opt-out/compliance implications where applicable.

Drafting is not sending. Researching a lead is not permission to contact the lead. Approving one message is not permission to start an unlimited campaign.

## 8. Publishing and deployment

Before approving a public publish or production deployment, verify what will change, destination/domain/account, rollback method, validation evidence, and whether credentials or billing are affected.

Prefer staged or preview environments before production.

## 9. Secrets

Secrets belong in the appropriate secret manager, environment configuration, or platform credential store—not GitHub source files, Markdown documentation, logs, screenshots, or agent prompts.

If a secret is accidentally committed, treat it as exposed: revoke/rotate it rather than merely deleting the text from the latest commit.

## 10. Emergency stop

If Atlas behaves unexpectedly, repeatedly proposes unsafe actions, exceeds its intended scope, or you simply want it stopped, issue `STOP` and disable the affected capability/autonomy path before investigating.

Stopping safely is more important than completing the current job.

Do not bypass a failed deterministic safety check just to get a workflow running. A failed control is a reason to diagnose the control or proposal.

## 11. How autonomy should increase

Autonomy is earned in stages. Do not jump an agent directly from disabled/unproven behavior to broad production autonomy.

Promotion should follow the repository's autonomy ladder and require evidence from successful lower-risk operation, including simulations/tests where defined. A capability that begins failing should be demoted or disabled until the cause is understood.

## 12. Daily/regular operator review

When Atlas is actively running, review:

- pending human approvals
- failures and retries
- unexpected costs or usage growth
- external messages/publishes/deployments executed since the last review
- capabilities that changed autonomy state
- security or credential warnings
- items repeatedly requiring manual intervention
- measurable results versus the goal of the work

The system should summarize these instead of requiring you to hunt through raw logs.

## 13. GitHub and code changes

For meaningful code/governance changes, use a branch and pull request. The Agent Atlas assurance workflow should be green before merging.

The automated assurance checks include policy regression checks, negative controls that prove the policy checker can fail correctly, contract/registry validation, and permission-matrix reproducibility.

A green CI result is evidence, not permission to ignore an approval gate.

## 14. When something fails

Use this order:

1. Stop or contain the affected action if it could have external consequences.
2. Preserve the error/log evidence without exposing secrets.
3. Determine whether the failure is code, configuration, credential, policy, data, vendor/API, or an incorrect assumption.
4. Fix the smallest root cause rather than weakening the guardrail.
5. Re-run the relevant tests and negative controls.
6. Resume only after the affected control is green and any required human approval is still valid.

## 15. What “finished” means

A feature or agent is not finished merely because it produced an output once. It should have:

- a clear purpose and owner
- defined inputs and outputs
- deterministic boundaries for consequential actions
- error handling and safe failure behavior
- tests/checks appropriate to its risk
- evidence that safety checks also fail when deliberately violated
- cost visibility where paid resources are involved
- useful logs/reporting
- documented human approval points
- rollback/disable capability
- no secrets committed to source control

## 16. Governing principle

**Automate preparation aggressively. Automate consequential execution only after it has earned that authority.**

The human owner should spend time making high-value decisions, not copying data between systems. Atlas should do the legwork, show its evidence, surface the decision, execute only within its authorized boundary, and leave an auditable record of what happened.
