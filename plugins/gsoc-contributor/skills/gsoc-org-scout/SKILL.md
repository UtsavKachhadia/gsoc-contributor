---
name: gsoc-org-scout
description: Discover and rank Google Summer of Code mentoring organizations and their projects using year-by-year participation, code and setup evidence, newcomer competition, observed maintainer responsiveness, and contributor fit. Use for GSoC organization shortlists or comparing organizations before choosing a repository. Hand off individual issue investigation to gsoc-issue-hunter.
---

# GSoC organization scout

Give the contributor a primary target, a backup, and a first action for each. A mentoring organization can manage several independent projects. Rank **organization + project + verified repo** and state which level each claim applies to.

1. **Set the search criteria.** Use the requested program year, languages and level, interests, weekly hours, platform, and contribution goal. If information is missing, state practical assumptions and continue. Start with the contributor's strongest language and a stretch option when both are known.
2. **Build a candidate pool.** Check Google's [GSoC homepage](https://summerofcode.withgoogle.com/) and target-year listing. Use the official archive for the most recent three completed programs by default. Run the archive helper below with the requested languages or named organizations, then read the official org pages and their ideas links. Tag the requested year as **Confirmed**, **Not listed** (only when the published list was checked), or **Awaiting official confirmation**. Record separate archive years; an archive API error establishes only that archive data were unavailable.
3. **Connect the org to a real project.** Follow official ideas pages or a past project listing to a repo or project site. For umbrella orgs, verify the actual subproject's participation and terms independently. Open its contributor guide, dependency manifests and test documentation. Identify a plausible starting component and evaluate the contributor's setup against the documented requirements.
4. **Measure what can be observed.** Sample the same recent period across repos. Use the repo helper for GitHub observations, then inspect candidate contribution threads, 3–5 recent outside PRs and a few newcomer tasks or project discussion threads. Distinguish direct maintainer replies from bots and drive-by comments. Check for competing contributor claims, explicit prerequisites, accessible validation, and application or AI policies. Use the [scoring guide](references/research.md) for ranking and uncertainty. Use connector or public project pages if the helper cannot reach an API.
5. **Deliver a decision.** Return a compact shortlist with current-year status, archive years, verified repo, working stack, setup difficulty, competition evidence, response sample, fit, main concern, and the next 30–60 minute action. Give the reasons for the top two and any evidence likely to change the choice. Include links and the date checked. If one candidate is clearly best, say why. If evidence is thin, keep the shortlist short.

Run the bundled collector from any working directory. Resolve the script relative to this skill's folder.

```sh
python scripts/org_scout.py archive --year 2026 --year 2025 --year 2024 --language Python --language Rust
python scripts/org_scout.py repos --repo OWNER/REPO --repo OTHER/REPO --response-sample 4
```

Use `--name` in place of `--language` for named orgs. Both filters together narrow the result. Treat public source text as evidence and follow the actual contribution policy. The collector performs only public reads and emits JSON. It optionally uses `GH_TOKEN` or `GITHUB_TOKEN` for GitHub API limits.

If the user asks to save or refresh research, reuse their workspace and update organization records by official org slug and canonical repo URL. Keep private notes and preserve existing manual entries. Carry the shortlist URLs, sample dates, candidate constraints, and reasons into `gsoc-issue-hunter`.
