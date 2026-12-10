#!/usr/bin/env python3
"""Create a private GSoC tracking workspace while preserving existing files."""

import argparse
import json
from pathlib import Path


def template(heading, columns):
    labels = "| " + " | ".join(columns) + " |"
    separators = "| " + " | ".join("---" for _ in columns) + " |"
    return f"# {heading}\n\n{labels}\n{separators}\n"


TRACKERS = {
    "organizations.md": ("Organization shortlist", [
        "Official org URL", "Project / repository", "Program status", "Fit",
        "Decision", "Checked", "Evidence and notes",
    ]),
    "issues.md": ("Issue backlog", [
        "Issue URL", "Status", "Ownership and overlap", "Paths",
        "Next step", "Checked", "Evidence and notes",
    ]),
    "contacts.md": ("Project contacts", [
        "Person or channel URL", "Project", "Role", "Verified",
        "Evidence and notes", "Outreach status",
    ]),
    "pull-requests.md": ("Pull request tracker", [
        "PR URL or local branch", "Issue", "Base and head", "Status",
        "Checks", "Next action", "Checked",
    ]),
}


def initialize(root):
    root.mkdir(parents=True, exist_ok=True)
    (root / "reports").mkdir(exist_ok=True)
    files = {name: template(*table) for name, table in TRACKERS.items()}
    files["handoff.md"] = """# Contribution handoff

## Current goal and stage

## Last verified decision and date

## Evidence links

## Next action

## Blockers or unresolved questions
"""
    files["watchlist.json"] = json.dumps({
        "repositories": [], "issues": [], "pull_requests": [], "announcement_feeds": [],
    }, indent=2) + "\n"
    result = {"directory": str(root.resolve()), "created": [], "existing": []}
    for name, content in files.items():
        try:
            with (root / name).open("x", encoding="utf-8") as output:
                output.write(content)
            result["created"].append(name)
        except FileExistsError:
            result["existing"].append(name)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(initialize(args.directory), indent=2))


if __name__ == "__main__":
    main()
