---
name: gsoc-pr-reviewer
description: Review a GSoC contribution diff or pull request from the maintainer's perspective. Check issue scope, behavior, regression evidence and submission policy, report actionable findings, and prepare an approval-ready PR draft. Use after a patch exists or when reviewing upstream feedback.
---

# Review a contribution before submitting

Review the exact base, head and issue scope. Keep a review request read-only. For a local patch, identify whether staged, unstaged and relevant untracked files are included. For a remote PR, verify the diff, checks and existing reviews at the current head.

1. **Check delivery requirements.** Read upstream templates, targeted branch, assignment and AI policy, CLA or DCO, and required checks. Link the applicable rule and name the action it calls for. A project attestation belongs to the contributor.
2. **Tie changes back to intent.** Map changed paths to the issue behavior, regression coverage or required documentation. Spot unrelated formatting, dependency changes, public API edits, migration changes, and CI toggles. Identify what to retain, justify, or split. Inspect normal callers and boundary cases that could regress.
3. **Verify the verification.** Read the assertion and check the actual result at the reviewed revision. Where feasible, run the focused check or confirm CI attached to that head. Distinguish green, failing, unrun, and unavailable. A passing check with no assertion on the changed behavior is weak evidence. Use the [review rubric](references/review.md) for ambiguous findings or broad patches.
4. **Return findings first.** Include severity, file and line, concrete trigger or impact, and a focused correction. Call out a required policy or verification gap before recommending approval. Give a verdict of **changes requested** or **ready for contributor review**, with any uncertainty. Draft a title and body from the upstream template with an issue link, scope and check results. Preserve comments and draft state unless asked to act.

If the user explicitly asks to open or update the PR, follow the [publishing checks](references/review.md#publishing-checks). For comment or reviewer requests, use the exact external action the user authorized. Work on security findings defensively.
