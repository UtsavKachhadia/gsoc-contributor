---
name: gsoc-repo-intelligence
description: Map an upstream repository at a known revision and teach the code behind a selected GSoC issue. Find contribution rules, onboarding and test commands, entry points, neighboring modules and tests. Use before implementation or when learning an unfamiliar codebase.
---

# GSoC repository intelligence

1. Identify the upstream repo, revision, issue and contributor's platform. In a checkout run `git status --short` and `git rev-parse HEAD`. For a remote repo, pin the paths to a verified commit or ref. Distinguish the repository root, language workspace or package root, and target module.
2. Read applicable repository guidance, CONTRIBUTING files, pull request template, AI policy, contributor agreement or DCO, and scope or issue-claim rules. Check directories between root and the target file for scoped instructions. Return the exact policy source and a concrete implication for this issue. State absent or ambiguous conditions as unknown.
3. Find the normal entry point. Search the issue's error, symbol, option or API route using `rg`. Follow one actual execution path from entry to the decision or state transition under discussion, then to the next caller or externally visible result. Trace callers and a relevant existing test before guessing the cause. For cross-language bindings, identify the binding boundary and which side owns the behavior.
4. Teach the path at the user's level with small excerpts, clickable source references, a concrete input and expected output, and where state changes. Explain one key invariant and how the existing test exercises it. Include likely edit locations and unresolved alternatives without editing the upstream checkout.
5. Derive the smallest project-supported check from a test manifest, CI workflow, task runner or contributor instructions. State the exact working directory, setup prerequisites, command, what success looks like, and likely setup blocker. Identify a documented broader check for the proposed change. A read-only code walkthrough can finish without executing setup or tests. If the user requests a baseline run, inspect the command and record actual output and exit status.

## Handoff

Return a repository map, a three-to-six-step code trace, applicable policy links, one focused test command, a broader check and the pinned revision. Add expected behavior and the suspected invariant to the issue backlog when a workspace is active. Point `gsoc-solution-engineer` at that handoff. Where evidence is missing, give the exact file, symbol or command that would settle it.
