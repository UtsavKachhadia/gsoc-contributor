# GitHub research and ranking

Search verified organization repositories before a federation-wide search. Look beyond issue labels by checking onboarding pages and project-specific terms. Try each label independently so overlapping qualifiers do not accidentally require several labels on one issue. Include open, public, nonarchived targets by default.

Example requests with the GitHub CLI. Replace the example repo and issue terms with verified targets.

```bash
gh search issues --repo OWNER/REPO --state open --archived=false --label "good first issue" --sort updated --limit 20 --json number,title,url,updatedAt,assignees,labels
gh search issues --repo OWNER/REPO --state open --archived=false --label "help wanted" --sort updated --limit 20 --json number,title,url,updatedAt,assignees,labels
gh issue view 123 --repo OWNER/REPO --comments
gh search prs "distinctive issue title or feature terms" --repo OWNER/REPO --state open --limit 20 --json number,title,url,isDraft
```

Also inspect GitHub's issue timeline or Development section for cross-references. If the search returns no linked PR, report it as a finding from the sources you checked. Quote relevant dates, since repos can rename labels or reopen work between runs.

## Rank candidates

Exclude closed issues, archived repos, confirmed competing implementations, work explicitly reserved for someone else, and work outside the user-authorized scope. Ask first when the guide requires assignment or there is a possible stale claim. If candidate checks are incomplete, mark the uncertainty and rank complete candidates ahead of comparable incomplete ones.

Score each verified candidate 0–2 on each dimension using one sentence of evidence per candidate covering the deciding factors.

| Dimension | 2 points | 1 point | 0 points |
| --- | --- | --- | --- |
| Skill fit | Matches the contributor's language and level | Needs one learnable skill or tool | Requires substantial unfamiliar expertise |
| Scope | Clear deliverable and bounded change | One scope question remains | Requirements are broad or unclear |
| Validation | A documented, focused check fits the time budget | Validation seems possible with setup work | Validation is unknown or impractical |
| Maintainer activity | Recent relevant reviews, merges, or maintainer replies | Some project activity with limited newcomer evidence | Little observable review activity |
| Availability | Open and no observed claim, assignment, or competing PR | Maintainer approval or clarification needed | Availability cannot be established |

For ties, prefer a clear reproducer and the project's documented first-contribution path. Mention code or docs contribution types directly and use the effort estimate as a range after checking setup.
