---
name: gsoc-issue-hunter
description: Find or vet a first contribution issue in a selected GitHub repository. Search labeled and unlabeled work, check ownership and matching PRs, then estimate scope, file locations, testing effort, and maintainer support. Use for choosing a ticket or asking whether a specific issue is still worth working on.
---

# Find a contribution-sized issue

Start with the canonical repo, contributor's level, and time budget. When the user only has an organization shortlist, resolve its project repos or use `gsoc-org-scout`. For a supplied issue URL, go straight to verification.

1. **Discover across paths.** Try repo-specific newcomer labels, recent unassigned issues, and keywords from releases, missing docs, or recurring support questions. Use the [GitHub collection recipe](references/collection.md) for repeatable scans. Keep a small candidate pool so there is time to inspect individual evidence.
2. **Verify ownership.** Read the linked issue, maintainer decisions, recent claim and release comments, current assignees, and Development links. Check open and draft PRs for overlaps in behavior or files even if the issue number is missing. A comment can be tentative or withdrawn, and a PR link can be an incidental reference. Record the specific evidence and status **available on checked evidence**, **ask first**, **in progress**, or **unknown**.
3. **Verify that the change is wanted and testable.** Find a project-endorsed expected behavior or a comparable recent decision. Follow the symptoms to a likely file and check, using source links pinned to a ref. Distinguish paths you inspected from leads. Estimate effort including setup, and name the evidence that would change the estimate. Use likely acceptance signals such as maintainer agreement, a recent analogous merge, and a narrow testable change. Avoid acceptance odds.
4. **Recommend one issue and a backup when justified.** An issue needs a viable approach, an availability check, and a focused validation path to enter the actionable shortlist. If none meet that bar, name the most promising unanswered question and where to verify it.

Return the issue URL, checked date, scope, ownership evidence, acceptance signals, likely paths, check, effort range, and first action. Pass the chosen URL, verified branch or ref, target behavior, and outstanding questions to `gsoc-repo-intelligence`. Save backlog updates only in the user's active workspace. For security work, keep the analysis within defensive review and remediation.
