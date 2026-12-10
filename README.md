# GSoC Intelligence for Codex

Eight specialized skills for choosing a Google Summer of Code organization, making a contribution you understand, and following up with its community. Use `$gsoc-intelligence` to coordinate the workflow or invoke each skill independently.

## Install

Run in a terminal with a current Codex CLI:

```sh
codex plugin marketplace add UtsavKachhadia/gsoc-contributor
codex plugin add gsoc-contributor@gsoc-contributor-tools
```

In Codex desktop, choose **Add plugin marketplace**, enter `UtsavKachhadia/gsoc-contributor`, and install **GSoC Intelligence** from **Open Source Contributor Tools**. Start a new conversation.

For an existing install, refresh the Git marketplace and install the updated package:

```sh
codex plugin marketplace upgrade gsoc-contributor-tools
codex plugin add gsoc-contributor@gsoc-contributor-tools
```

[Codex plugin documentation](https://developers.openai.com/plugins/build/plugins)

## Skills

| Skill | Result |
| --- | --- |
| `$gsoc-org-scout` | Primary and backup targets based on GSoC history, repo activity, observed response time, complexity and fit. |
| `$gsoc-issue-hunter` | Ranked issues with ownership checks, open PR references, likely files and a validation plan. |
| `$gsoc-repo-intelligence` | Code walkthrough at a pinned revision, contribution policies and exact test commands. |
| `$gsoc-solution-engineer` | Reproduction, root cause, local patch and before/after tests. |
| `$gsoc-pr-reviewer` | Maintainer-style findings and a PR draft ready for your approval. |
| `$gsoc-community-intelligence` | Verified maintainers, historical mentors, and official project channels. |
| `$gsoc-networking` | Useful threads to join and a personalized draft tied to real technical work. |
| `$gsoc-monitor` | Changes to watched issues, PRs, releases, repository activity and announcement feeds. |

Example prompt: “Use `$gsoc-org-scout` to compare three projects for GSoC 2027. I'm stronger in Python and learning Rust. Give me a primary and backup, verify historical participation, and tell me which checkout I could realistically test this weekend.”

Use `$gsoc-intelligence` to initialize a private project workspace and retain org, issue, contact, PR, and research records. The workspace handoff records the last verified decision and next action. The monitor seeds a local baseline and reports changes between checks. Ask for a preview to check updates without advancing that baseline. Background monitoring requires an available scheduler and shared access to that state. Specify a cadence and notification conditions to request a recurring check.

### Requirements

The collectors use Python 3 and public GSoC and GitHub endpoints. GitHub collectors can use an optional `GH_TOKEN` or `GITHUB_TOKEN` to raise API limits. The workflow also supports the GitHub tools available in Codex. Local builds need Git and the upstream toolchain. External posting and PR publication require the user's explicit request and a supported authenticated connection.

## Development

Run the collector regression checks with `python -m unittest discover -s tests -v`. Use [the evaluation scenarios](evals/scenarios.json) to test skill selection and output in fresh Codex conversations. [Design notes](docs/design-notes.md) explain the sources and how their patterns were applied.

This is an independent community tool. Google Summer of Code is a program run by Google.

MIT. See [LICENSE](LICENSE).
