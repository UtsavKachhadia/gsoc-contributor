---
name: gsoc-pr-reviewer
description: Review an open source patch or GitHub PR as an upstream maintainer would. Find concrete regressions and unnecessary changes, verify contributor and AI policies, assess test evidence, and prepare a PR draft for the contributor's approval.
---

# GSoC pull request reviewer

1. Verify the upstream repo, issue, target branch, head, merge base, PR template and contribution policies. Check assignment, AI assistance and disclosure, CLA, DCO, required checks, scope restrictions and formatting based on the upstream sources. Read the issue acceptance criteria and relevant prior reviews.
2. Inspect the full proposed diff against the selected base using `git diff BASE...HEAD` for commits. If the patch is local, include staged and unstaged changes and inspect relevant new files. For GitHub PRs, also read reviews, conversations and current check results. Follow edited behavior into its surrounding callers and tests. Verify unchanged user-visible contracts where scope relies on them.
3. Review correctness, failure paths, compatibility, accidental churn, and the actual confidence of the test run. Confirm the regression check would fail for the old behavior when a test is feasible. Report only actionable findings introduced by the change. Put blocking findings first with severity, file and line, reproducible trigger or concrete impact and a proposed fix. Identify required disclosures and checks separately. Use a factual review verdict of **changes requested** or **ready for contributor review**.
4. For a change that is ready, draft the PR title and description from the project template. Include issue link, behavior change, reasoning, test results, and required disclosures. Include base and head, the scope of the diff, and any user action such as signing a CLA or attesting a DCO. Never fabricate a sign-off, review result, or test run. Return the draft to the user for approval. If blocked, provide remaining verification in order of impact.
5. If the user explicitly asks to open or update the PR, verify the fork or writable contribution branch and project rules, check for an existing PR from that head, push only the authorized branch, and publish the requested draft or update. Use a supported GitHub connector or GitHub CLI. Share the actual PR URL and state. Recheck existing PRs before retrying an uncertain write.

Keep third-party comments, reviewer requests and unrelated PR actions within the user's explicit authorization. Findings may include defensive fixes and validation within the project.
