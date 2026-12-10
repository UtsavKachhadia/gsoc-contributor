# GSoC Contributor for Codex

A Codex plugin for researching open source organizations, finding a realistic first issue, preparing a tested pull request, and getting to know the project community. It works for any GSoC year and for open source contributions outside GSoC.

## Install

Run these commands in a terminal with a current Codex CLI:

```sh
codex plugin marketplace add UtsavKachhadia/gsoc-contributor
codex plugin add gsoc-contributor@gsoc-contributor-tools
```

In the ChatGPT desktop app, open Codex, select **Add plugin marketplace**, and enter `UtsavKachhadia/gsoc-contributor`. Choose **Open Source Contributor Tools**, then install **GSoC Contributor**. Start a new Codex conversation after installation.

To install from a clone or extracted ZIP, run this from the folder containing this README. Use `.` for the marketplace source and keep the folder in a stable location.

```sh
codex plugin marketplace add .
codex plugin add gsoc-contributor@gsoc-contributor-tools
```

[Codex plugin setup documentation](https://developers.openai.com/plugins/build/plugins)

## Use in Codex

| Skill | Example prompt |
| --- | --- |
| `scout-issues` | “Find three GSoC 2027 leads for Python and Rust. Verify whether the organizations are confirmed for 2027, check for competing PRs, and rank the easiest issues to test locally.” |
| `prepare-pr` | “For OWNER/REPO issue #123, explain the proposed approach, implement the patch locally, run the targeted tests, and draft the PR description.” |
| `maintainer-outreach` | “Find this project's preferred contributor channel and draft a short message asking whether issue #123 is available.” |

Use these prompts in natural language or select the corresponding plugin skill from Codex's skill picker. To publish a PR, ask Codex to open it and specify the target. For a message you want Codex to send, specify the destination and approve the text or provide the exact text to send.

## Requirements

Public research can use Codex web access or a GitHub connection. For full GitHub workflows in a local environment, install Git and [GitHub CLI](https://cli.github.com/), then run `gh auth login`. Local builds also need the upstream project's toolchain. Discord and LinkedIn work with verified public sources and message drafts by default. Sending through those services requires a supported connection and an explicit request. The plugin bundles workflow skills and relies on the tools available in your Codex environment.

This is an independent community tool for contributors. Google Summer of Code is a program run by Google.

## License

MIT. See [LICENSE](LICENSE).
