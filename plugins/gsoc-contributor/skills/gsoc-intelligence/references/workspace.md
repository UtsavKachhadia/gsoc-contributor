# Private workspace and handoff

Reuse the user's active tracker. To create a starter workspace, resolve the bundled script relative to this skill folder:

```sh
python scripts/init_workspace.py /path/to/private-gsoc-workspace
```

The script seeds the four Markdown trackers, a dated-report folder, a handoff and a monitor watchlist. It only creates missing files, including when run on an existing v2 workspace. Use a persistent private path accessible from later sessions.

| File | Key for updates |
| --- | --- |
| `organizations.md` | Official org URL plus canonical subproject repo |
| `issues.md` | Canonical issue URL |
| `contacts.md` | Verified person or channel link and project |
| `pull-requests.md` | Canonical PR URL, or repo and branch until published |
| `handoff.md` | Current goal, last verified decision, evidence links, next exact action and open question |
| `watchlist.json` | Configured by the contributor; pair with a stable private SQLite state path |

Preserve user notes and state. When updating the handoff, link to the original artifact, commit or discussion and date the observation. Keep one short explanation of why the next action follows. Leave older snapshots in reports when they still matter. Omit private notes from any public contribution.
