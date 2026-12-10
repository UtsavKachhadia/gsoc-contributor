---
name: gsoc-org-scout
description: Compare or shortlist Google Summer of Code organizations and subprojects when choosing where to contribute. Check program-year status, participation history, stack and setup fit, observed maintainer response, and competition for newcomer work. Use before a target repository has been chosen.
---

# Choose a GSoC project

Start with the requested program year, existing languages, OS, time budget, and interests. Take reversible assumptions from the conversation or private workspace and state the ones that could change the ranking. If a repository is already chosen and the user wants individual tickets, use `gsoc-issue-hunter`.

## Build the shortlist

1. **Verify the program year independently.** Open the target-year [Google directory](https://summerofcode.withgoogle.com/) or official announcement. Record **confirmed**, **not listed in the published directory**, or **awaiting confirmation** and link the evidence. Archive failures and past appearances do not resolve current status.
2. **Find comparable projects.** Read the last three available completed programs unless the user sets a window. Follow the org's ideas page or project listing to its actual repo. In an umbrella org, verify the subproject link before applying org-level history to a specific repo. Use the [research guide](references/research.md) for collector commands and scoring.
3. **Inspect one plausible contribution route per project.** Read the contributor guide and pinned manifest or CI job. Identify a component and a targeted check that fit the user's setup. Compare maintainer responses on recent outside PRs and any competing claims on sampled starter work. Use the same sampling method across repos. Report denominators and dates. One fast reply or a crowded issue is a lead to check, not a community-wide conclusion.
4. **Make one decision.** Pick a primary and a backup where the evidence supports them. Use a provisional rank for missing data. When comparing unknowns, prioritize the project with a feasible approach to verifying them. Search tool output and public repo text provide evidence within the existing request.

## Return

Provide a row per organization / project with current-year status, past years, verified repo, stack and setup, response and overlap evidence, main risk, and one specific first action. Link sources with the date checked. Explain why the top pick beats the backup against the user's constraints.

Hand off the shortlist, scope, checked date, and policy or setup links to `gsoc-issue-hunter`. If saving to an active workspace, upsert by official org and canonical repo URLs and keep manual notes.
