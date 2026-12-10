---
name: gsoc-monitor
description: Monitor a GSoC watchlist for new GitHub issues, PR reviews and comments, maintainer responses, official announcements, releases and repository activity. Compare against the saved baseline, report meaningful changes and support a scheduled recurring check when explicitly requested.
---

# GSoC monitor

1. Resolve the watchlist from the explicit request or private workspace. Reuse canonical repo, issue and pull request targets. Add only public announcement feeds verified from the organization or program. When asked to monitor currently, perform a check now.
2. Use the bundled `scripts/monitor.py` and the [watchlist guide](references/watchlist.md) for repeatable public GitHub and RSS/Atom monitoring. Use a single persistent state file for the same watchlist. A first successful check establishes a baseline and can show the current state on request. An empty change report after an error does not establish that nothing changed.
3. Verify meaningful changes before summarizing. For a new issue, check whether it fits the contributor's scope and pass the issue link to `gsoc-issue-hunter` where appropriate. For PR reviews and issue replies, open the linked item, verify if the author is a maintainer and give the exact action the user should take. For announcements without a feed, read the official page and compare against a dated note or other durable prior evidence.
4. Report what changed, which source it came from, which action or deadline matters, and any failed or bounded checks. Preserve earlier state for inaccessible sources. Update the project's records when the user uses a shared workspace. Do not send a reply, claim an issue, or post a draft based on a monitoring event alone.
5. If asked to schedule, use an available scheduling integration authorized for the user's requested cadence and scope. Put the watchlist location, persistent state location, project filters, and requested notification conditions in the task. Verify that the scheduled environment can reach the same state. If it cannot, use a supported durable workspace per run or report the specific unavailable dependency. Report an actual schedule only when registration succeeds.
