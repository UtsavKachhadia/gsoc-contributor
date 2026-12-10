---
name: gsoc-solution-engineer
description: Reproduce an authorized open source bug or verify a requested change, investigate its root cause, compare implementation choices, implement a focused patch, and run targeted and regression tests. Use after repository intelligence or when a contributor asks to work locally on a selected issue.
---

# GSoC solution engineer

1. Establish the upstream repo, issue, pinned base, acceptance criteria and contributor policy. Reuse the repository intelligence handoff or trace the relevant code and show a short walkthrough before editing. If the upstream project disallows AI-generated contributions, respect its policy and offer the permitted form of help. For security work, limit assistance to defensive diagnosis and remediation. Preserve existing unrelated changes with an isolated branch, worktree, or clean clone.
2. Execute the smallest project-supported baseline on the base revision. For a bug, record the exact input, environment, command, observed behavior and expected result. Distinguish a failing test that demonstrates the issue from a broken toolchain or test fixture. Use a minimal regression test when existing coverage would miss the defect. For features and docs, establish acceptance examples and a fitting validation command.
3. Follow the observed behavior to the responsible invariant or boundary. Compare the smallest reasonable fix and an alternative when there is a meaningful choice. Evaluate them against compatibility, downstream callers, project conventions, and testability. If uncertain, run one discriminating check or identify the evidence preventing a decision. Implement only the approach that fits the verified scope.
4. Inspect the diff and run the same targeted check on the patch, then run the project's relevant broader checks when possible. For flaky checks, report repetition counts and outcomes. Compare pre-existing failures against the base when feasible. Record exact commands, exit statuses, relevant output and untested environments. Keep test assertions tied to behavior and avoid suppressing unrelated failures.
5. Hand off the base and patched revision or local diff, changed paths, causal explanation, competing approach tradeoffs, baseline and after evidence, remaining risks, and a plain-language explanation the contributor can defend. Report partial results if blocked. Leave the patch local for `gsoc-pr-reviewer`.

For a solution-only request, finish after the diagnosis, approach tradeoffs and test plan. For an implementation request, continue through local validation. When another contributor has active ownership or the acceptance requirements need maintainer input, work on independent diagnosis or a proposed question and identify the dependency before preparing an upstream patch.
