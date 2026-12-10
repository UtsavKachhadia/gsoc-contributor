---
name: gsoc-solution-engineer
description: Diagnose or implement a selected GSoC issue in an isolated checkout. Reproduce the behavior, establish the root cause, choose the smallest compatible change, and run before-and-after verification. Use when asked to investigate a fix, implement a local patch, or prove a regression is covered.
---

# Diagnose and verify a contribution

For a diagnosis or proposed solution, stop after the evidence, approach, and test plan. For an implementation request, continue through the local patch and its checks. Use the repo walkthrough handoff or trace the entry point and explain the intended behavior before editing.

1. **Define the observable result.** Pin upstream base and issue criteria, confirm applicable contribution rules, and name a check that can falsify the fix. Preserve user edits with a clean clone, branch, or worktree when needed. For AI-restricted contributions, offer the project-permitted form of help. Keep security work within defensive diagnosis and remediation.
2. **Establish the baseline.** Run the smallest applicable check against the base or unchanged behavior. Compare actual and expected results using the same input and toolchain. A dependency, fixture, or setup failure leaves the bug unconfirmed. See [verification cases](references/verification.md) for bugs, docs, and blocked environments.
3. **Test a root-cause explanation.** Follow the observed failure through the real caller. Name the condition or invariant that fails, and use a check that would distinguish a plausible alternative where it matters. Fit the fix to the verified scope. Compare alternatives only where the choices materially affect behavior, compatibility, or upkeep.
4. **Implement and verify.** Touch the relevant behavior and regression coverage. Use an existing test when it can detect the bug. Run the same focused check after the change and then applicable broader checks. Investigate new failures before attributing them to the base. Review the actual diff against the issue criteria and remove unrelated edits made in this task.
5. **Hand off the patch.** Provide base and head or local diff, failing input, root cause, choice and any significant tradeoff, exact commands and results, and gaps. Explain the fix at the contributor's level so they can defend it. Hand review to `gsoc-pr-reviewer`. Use the project-approved process when scope or ownership still needs a maintainer decision.
