# Persistent GSoC watchlist

Keep your watchlist and SQLite state in the same private project workspace across runs. Choose the repo and item URLs from the user's active targets. GitHub targets use `OWNER/REPO` and `OWNER/REPO#NUMBER`. Each key is optional.

```json
{
  "repositories": ["OWNER/REPO"],
  "issues": ["OWNER/REPO#123"],
  "pull_requests": ["OWNER/REPO#456"],
  "announcement_feeds": ["https://example.org/project/announcements.atom"]
}
```

```sh
python /path/to/gsoc-monitor/scripts/monitor.py --watchlist watchlist.json --state monitor.sqlite
```

Add `--preview` to read changes against the current snapshot without advancing it. If state has never been created, a preview reports the sources that would be baselined and leaves the state file absent.

Start with the active targets. Resolve the script path relative to the installed skill. The collector records observed sources on the first check and emits changes on later runs. An HTTP or parse failure leaves that source's baseline intact. A check that starts before another check of the same source cannot overwrite a newer saved snapshot. Exit status 1 flags one or more sources that failed. Consider those errors even if other sources succeeded.

Repository watches look at the latest 100 GitHub issue records (the API mixes in PRs), recent releases and repository metadata. Comment and review collections have a 500-record per endpoint bound. An excessive gap between checks or a very busy repository can leave activity outside the scanned window. Use a connector or official pages for deeper lookbacks. The public API optionally uses `GH_TOKEN` or `GITHUB_TOKEN` and the collector makes no GitHub writes.
