---
name: gsoc-issue-hunter
description: Find viable GitHub contribution issues across labels and unlabeled discussions. Check claim history, assignments, linked PRs, overlapping work, scope, likely files and tests, and project signals that inform likely acceptance. Use after selecting target repos or when triaging a specific issue.
---

# GSoC issue hunter

1. **Find candidates.** Use the repo shortlist and the contributor's language, time, OS and tooling. Combine newcomer labels with unassigned bugs, docs gaps, reproducible reports, migration tasks, recent contributor discussions, and keywords from the ideas or release pages. Ask for no extra input if existing context supports a reasonable search.
2. **Collect ownership evidence.** Run the bundled collector against each promising public GitHub repo. Resolve the script path relative to this skill. It samples issue timelines and open PR references. For shortlisted candidates, open the entire relevant thread and the GitHub Development panel, verify recent claims or maintainer decisions, and search open/draft PR titles and diffs for the bug or component. An issue being unassigned proves only the absence of a formal assignee. If API reads are incomplete or inaccessible, verify with a connector or public project pages.
3. **Assess actual work.** Read acceptance criteria, recent maintainer comments, contributor and AI policies, and analogous merged or rejected patches. Locate the likely entry point and one existing test file or docs target using the repo tree at a named revision. Estimate scope and explain why the repo would accept this change, what might block it, and what could falsify the estimate. Use easy/medium/stretch with estimated hours and confidence. Avoid acceptance percentages.
4. **Make a recommendation.** Give the user up to the requested number of leads, sorted by evidence that the work is wanted, availability, fit, and validation effort. For each include the issue, state, assignee/claim/PR evidence, file links, likely failing test or docs validation, effort, first action and date checked. Show excluded candidates only when their exclusion changes the decision. Recommend one issue and one backup where the evidence supports each.
5. **Hand off.** Pass the canonical issue and repo URLs, base branch/revision, exact issue criteria, suspected paths, open questions, and claim rules to `gsoc-repo-intelligence`. On request, update the issue backlog keyed by canonical URL, preserving manual fields.

```sh
python scripts/issue_hunter.py --repo OWNER/REPO --keyword "windows" --keyword "documentation" --limit 8
python scripts/issue_hunter.py --repo OWNER/REPO --issue 123
```

The report contains heuristics for claim language and explicit PR references. Resolve stale or withdrawn claims and incidental mentions by reading context. Use the project’s process when an issue requires assignment. For security-related issues, keep work within defensive code review and remediation.
