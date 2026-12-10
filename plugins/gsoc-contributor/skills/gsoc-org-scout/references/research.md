# Organization research and scoring

## Evidence to collect

| Evidence | Primary source | How to interpret it |
| --- | --- | --- |
| Target-year status | Official Google organization directory for the requested year | Match the organization name and identity. Verify subproject participation separately. |
| History | Official org pages and project listings for completed years | Record each observed year and the themes of related projects. Public completed-project totals are different from application or acceptance counts. |
| Stack and complexity | Repo manifests, CI, contributor guide, examples and tests | Rate a specific component. Include toolchain, OS, hardware, service requirements, and time to a targeted local check when known. |
| Maintainer response | Dated comments and reviews from repo maintainers | For GitHub, the helper uses OWNER, MEMBER and COLLABORATOR as observable role proxies and excludes bots and self-replies. Report the number checked, number responded to, elapsed hours and links. |
| Competition | Recent open contribution threads, explicit claims, newcomer events, draft PRs | Note how many distinct claims or overlapping changes were observed in the small sample. Repo stars and PR volume give context. |
| Access and fit | Contributor policy, current ideas, repo setup and user's constraints | Check required prior contributions, assignment rules, CLA/DCO, AI disclosure and whether the contributor can explain and verify a small change. |

The helper takes the latest 30 PRs by creation date, filters to the last 90 days and to outside authors, and checks a configurable subset across distinct authors for human response. The median includes observed replies to completely fetched threads. Unanswered threads are visible separately in the sample. A cutoff, private data, missing policies, or failed calls need visible uncertainty. In non-GitHub projects, apply the same definitions manually with upstream evidence.

## Rank eligible candidates

Score each dimension from 0 to 2 using evidence, with 2 as strong fit or well-supported positive evidence. Mark unavailable dimensions unknown. Report points out of the observed maximum and the number of dimensions measured, and prefer comparable evidence when ranking. Thin coverage warrants a provisional rank. Break ties by learning fit and whether a first contribution can be validated on the user's machine.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Fit | Major language or domain gap | One realistic skill gap | Primary stack and learning goal fit |
| Setup | No workable local path | Setup is possible with a concrete dependency | Documented setup and focused tests fit constraints |
| Response | Several sufficiently old contributions remain unanswered | Some human responses with uneven latency or limited sample | Recent repeatable maintainer responses to outside contributors |
| Room for contribution | Sampled starter work is reserved or crowded | Some competition or assignment required | Multiple observed onboarding paths with low visible overlap |
| Continuity | No recent relevant completed participation found | One recent relevant cycle | Repeated participation with related subproject work |

Keep target-year confirmation separate from the score. Avoid selection odds unless an official source publishes a denominator and relevant cohort. Archived or inaccessible repos belong outside the actionable shortlist. A restrictive contribution policy may still allow the user to contribute independently. Identify that path only when the source supports it.
