# Review rubric

| Check | Evidence that supports a finding |
| --- | --- |
| Behavior | A named caller or input that breaks an existing contract, linked to exact changed lines |
| Scope | A changed file or dependency with no clear relationship to acceptance criteria, required tests, or required docs |
| Regression coverage | A bug scenario the tests never assert, a false-green check, or a test result tied to an older head |
| Compatibility | A real existing output, stored state, API, platform or integration that the new behavior no longer supports |
| Upstream requirements | A current policy, template, or required check and the specific missing step |

A review finding needs evidence of actual impact. Record a risk as an open question if the available diff or environment cannot settle it. Existing issues outside the patch do not belong in its blocking findings. Give an independently runnable command where it could settle a dispute.

## Publishing checks

Confirm the intended upstream base and exact fork or writable branch. Inspect the outgoing diff and satisfy upstream rules, then look for a PR already using that head. Verify authorization covers the requested write. Use a supported authenticated GitHub connector or GitHub CLI, publish only the requested branch and PR action, and return the actual URL and state. Re-read the remote state before retrying a timed-out write. Sign-offs and CLA attestations must reflect the contributor's own action.
