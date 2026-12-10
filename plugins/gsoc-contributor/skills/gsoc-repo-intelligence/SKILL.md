---
name: gsoc-repo-intelligence
description: Teach the repository and execution path behind a GSoC issue before editing. Find scoped contribution rules, follow the real entry point to the relevant behavior and tests, and derive exact setup and test commands. Use for code walkthroughs, architecture maps, and preparing to implement a selected issue.
---

# Understand the code behind an issue

Inspect the supplied checkout or upstream repo without editing it. Resolve the target behavior, upstream repo, pinned commit and user's platform. Use the issue-hunter handoff where available. For an architecture-only question, choose one representative flow and name the scope.

1. **Find the nearest helpful artifacts.** Read root and scoped contributor rules, the target package manifest, test configuration and current CI job. Record the policy's concrete effect on the contribution. Use verified paths. If the repo has multiple packages, identify the exact command directory.
2. **Trace one real example.** Search for the observable error, option, endpoint, or type, then work through the normal entry point, dispatch and state or return value. Validate each jump against code. Find a nearby test that calls the same path or name the closest coverage gap. For cross-language bindings, identify which layer owns the behavior. Use narrowly scoped Git history if the current code doesn't establish why a surprising decision exists.
3. **Teach the trace.** Show how one input moves through the code and what the user sees. Link the relevant lines at the pinned revision. Name one invariant and an assumption a maintainer could challenge. Provide a small concept explanation where the user's recent questions suggest it would help. For a deeper trace or baseline check, use the [walkthrough recipe](references/walkthrough.md).
4. **Derive the smallest usable check.** Give its working directory, prerequisites, exact command, expected signal, and source. Mark it as derived until it actually runs. Execute a requested baseline only after inspecting the upstream commands and prerequisites, then record the exact result.

Return a compact component map, the trace, applicable policy, one focused check and a broader check if relevant. Hand off the base revision, invariant, target paths, and test evidence or gap to `gsoc-solution-engineer`.
