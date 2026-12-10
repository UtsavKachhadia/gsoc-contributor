# Choose the check that proves the change

| Change | Establish before editing | Verify after editing |
| --- | --- | --- |
| Bug with executable path | Existing test or a small regression case fails for the reported behavior | Same case passes, expected result is asserted, related tests still pass |
| New behavior | Acceptance example plus a compatibility case where relevant | Both behave as expected through the normal entry point |
| Docs or examples | Pin the inaccurate text and verify source behavior | Run the project-supported docs build, link check, or example where applicable |
| Local setup blocked | Record failed command, exit status, and missing tool or service | Run an independent lower-cost check if it tests the claim, and describe the untested part |

Keep the command, working directory, platform, exit code, and decisive output with the handoff. A check that fails during import or setup cannot establish the reported runtime behavior. For flaky behavior, record how many baseline and patched runs reproduced it. For an unrelated failure, compare the same command on the base before calling it pre-existing.
