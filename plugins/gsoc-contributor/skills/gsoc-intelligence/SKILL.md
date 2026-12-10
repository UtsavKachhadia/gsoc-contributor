---
name: gsoc-intelligence
description: Coordinate the full GSoC contribution workflow across organization research, issue selection, repository learning, implementation, review, community, networking and monitoring. Use when planning a contribution campaign or when the contributor asks to initialize, resume or update a private GSoC workspace.
---

# GSoC Intelligence

Read the contributor's goal, constraints and existing artifacts. Use only the skills needed for the immediate objective. Each specialist can also run independently.

| Decision | Skill | Handoff |
| --- | --- | --- |
| Choose a project | `gsoc-org-scout` | Verified organization, repo and project links, fit and risks |
| Choose an issue | `gsoc-issue-hunter` | Availability evidence, issue criteria and suspected files |
| Understand the target | `gsoc-repo-intelligence` | Pinned revision, walkthrough, policies and test command |
| Prepare the patch | `gsoc-solution-engineer` | Local diff, cause and before/after checks |
| Review the contribution | `gsoc-pr-reviewer` | Findings, readiness and approval-ready PR draft |
| Understand the community | `gsoc-community-intelligence` | Verified roles, channels and rules |
| Join the conversation | `gsoc-networking` | Recommended thread and personalized draft |
| Track progress | `gsoc-monitor` | Source-linked changes and priorities |

Carry concrete evidence between stages and recheck volatile facts before acting: issue status, assignments, project policy, head and base, CI, and recent replies. Read the relevant installed skill instructions for each stage. Work sequentially when a stage depends on its predecessor. If the user explicitly requests parallel agent research and the environment supports it, delegate independent read-only tasks and reconcile their evidence before deciding. Publishing patches or messages requires the corresponding explicit request.

## Private workspace

Reuse the user's existing tracker. If they request a new workspace, resolve the path to this skill's bundled script and run:

```sh
python scripts/init_workspace.py /path/to/private-gsoc-workspace
```

The starter holds an org shortlist, issue backlog, contact directory, pull request tracker, dated reports and a monitor watchlist. Keep it in storage the user can access in later sessions. Upsert records by canonical source links, preserve manual notes and update the checked date only on successful verification. Use a stable adjacent state path for monitoring. Keep evidence links with each record and omit private notes from upstream posts.
