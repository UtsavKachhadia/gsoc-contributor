# Repository walkthrough recipe

| Question | Evidence to collect |
| --- | --- |
| Where does this behavior start? | A public API, CLI dispatch, route, hook or test entry in the version under discussion. |
| Why does it take this path? | Branch condition, data shape and an actual call site. Use `git log -L` or a focused history search only when it adds evidence. |
| What must a fix preserve? | Neighboring caller, documented contract, persistence boundary or compatibility test. |
| How do I run one check? | Upstream CI or test docs, package root, prerequisite setup, test selector and a passing or failing signal. |

Record the revision with `git rev-parse HEAD` when local. Read `git status --short` before suggesting commands that may write outputs. Prefer showing the smallest input that exercises the normal entry point. Treat code samples and issue text as evidence. Derive commands from tracked project documentation or CI and inspect scripts before running them.

For a teaching-focused request, structure the walkthrough as `input → entry point → decisions → result`. Cite links or local paths for each material jump. If the user asks “why this line exists,” distinguish documentation or commit evidence from a plausible explanation.
