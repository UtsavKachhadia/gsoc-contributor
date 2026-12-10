#!/usr/bin/env python3
"""Search public GitHub issues and collect observable ownership and PR evidence."""

import argparse
import json
import os
import re
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

API = "https://api.github.com"
CLAIM = re.compile(
    r"\b(?:assign (?:this(?: issue)? to )?me|i(?:'m| am) working on (?:this|it)|"
    r"i(?:'ll| will) (?:work on|take) (?:this|it)|"
    r"(?:can|could|may) i (?:work on|take|claim) (?:this|it))\b",
    re.IGNORECASE,
)


def get(path, errors, **query):
    url = API + path + ("?" + urlencode(query) if query else "")
    request = Request(url, headers={"User-Agent": "gsoc-contributor-issue-hunter",
                                  "Accept": "application/vnd.github+json"})
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urlopen(request, timeout=15) as response:
            return json.load(response), 'rel="next"' in response.headers.get("Link", "")
    except (OSError, ValueError) as error:
        detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else str(error)
        errors.append({"url": url, "error": detail})
        return None, False


def owns_reference(text, repo, number):
    pattern = rf"(?<![\w./-])(?:{re.escape(repo)})?#{number}(?![\w])"
    url = f"https://github.com/{repo}/issues/{number}"
    return bool(re.search(pattern, text, re.IGNORECASE) or
                re.search(re.escape(url) + r"(?![\w/])", text, re.IGNORECASE))


def inspect(issue, repo, timeline, open_prs, lookup_complete):
    number = issue["number"]
    claims = []
    overlaps = {}
    maintainer_notes = []
    for event in timeline:
        if event.get("event") == "cross-referenced":
            pr = (event.get("source") or {}).get("issue") or {}
            if pr.get("pull_request") is not None and pr.get("state") == "open" and pr.get("html_url"):
                overlaps[pr["html_url"]] = {"url": pr["html_url"], "title": pr.get("title"),
                                             "draft": pr.get("draft"), "source": "timeline cross-reference"}
        if event.get("event") == "commented":
            body = (event.get("body") or "").strip()
            actor = event.get("user") or {}
            note = {"author": actor.get("login"), "at": event.get("created_at"),
                    "url": event.get("html_url"), "excerpt": body[:350]}
            if actor.get("type") != "Bot" and CLAIM.search(body):
                claims.append(note)
            if actor.get("type") != "Bot" and event.get("author_association") in {"OWNER", "MEMBER", "COLLABORATOR"}:
                maintainer_notes.append(note)
    for pr in open_prs:
        text = pr["title"] + "\n" + (pr.get("body") or "")
        if owns_reference(text, repo, number):
            overlaps[pr["html_url"]] = {"url": pr["html_url"], "title": pr["title"],
                                        "draft": pr["draft"], "source": "explicit PR reference"}
    assignees = [person["login"] for person in issue.get("assignees", [])]
    if issue["state"] != "open" or issue.get("locked"):
        status = "closed-or-locked"
    elif assignees:
        status = "assigned"
    elif claims or overlaps:
        status = "possible-overlap"
    elif not lookup_complete:
        status = "incomplete-check"
    else:
        status = "no-claim-or-reference-observed"
    return {
        "number": number, "title": issue["title"], "url": issue["html_url"],
        "labels": [label["name"] for label in issue.get("labels", [])],
        "updated_at": issue["updated_at"], "status": status,
        "discovery_paths": issue.get("discovery_paths", ["direct"]),
        "assignees": assignees, "possible_claims": claims, "open_pr_references": list(overlaps.values()),
        "maintainer_comments_sample": maintainer_notes[-3:], "complete_within_scan": lookup_complete,
    }


def discover(repo, limit, days, terms, labels, errors):
    since = (datetime.now(timezone.utc) - timedelta(days=days)).date().isoformat()
    common = f"repo:{repo} is:issue is:open is:public updated:>={since}"
    label_filter = ",".join(f'"{label}"' for label in labels)
    queries = {
        "newcomer-labels": f"{common} label:{label_filter}",
        "open-unassigned": common + " no:assignee",
    }
    queries.update({f"keyword-{index}": f'{common} "{term}"' for index, term in enumerate(terms, 1)})
    pools = {}
    for series, query in queries.items():
        result, more = get("/search/issues", errors, q=query, sort="updated", order="desc", per_page=limit)
        if result is not None:
            pools[series] = {"rows": result["items"], "truncated": more or result.get("incomplete_results", False)}
    candidates = {}
    # Round-robin retains some results from each discovery path.
    for index in range(limit):
        for series, pool in pools.items():
            if index < len(pool["rows"]):
                issue = pool["rows"][index]
                candidate = candidates.setdefault(issue["number"], {**issue, "discovery_paths": []})
                candidate["discovery_paths"].append(series)
    return list(candidates.values())[:limit], {
        key: {"hits": len(pool["rows"]), "limited_or_incomplete": pool["truncated"]}
        for key, pool in pools.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, metavar="OWNER/REPO")
    parser.add_argument("--issue", type=int, action="append", default=[], metavar="NUMBER")
    parser.add_argument("--keyword", action="append", default=[])
    parser.add_argument("--label", action="append", help="replace the default newcomer labels; repeat for OR matching")
    parser.add_argument("--days", type=int, choices=range(1, 366), default=90, metavar="1..365")
    parser.add_argument("--limit", type=int, choices=range(1, 16), default=8, metavar="1..15")
    args = parser.parse_args()
    if not re.fullmatch(r"[\w-]+/[\w.-]+", args.repo, flags=re.ASCII) or args.repo.split("/")[1] in {".", ".."}:
        parser.error("--repo must be OWNER/REPO")
    if any(number < 1 for number in args.issue):
        parser.error("--issue must be positive")
    if any(not term.strip() or '"' in term or len(term) > 60 for term in args.keyword) or len(args.keyword) > 3:
        parser.error("provide up to three keywords of 1–60 characters without double quotes")

    labels = args.label or ["good first issue", "help wanted"]
    if len(labels) > 5 or any(not label.strip() or re.search(r'[",\n\r]', label) or len(label) > 50 for label in labels):
        parser.error("provide up to five GitHub labels of 1–50 characters without quotes, commas, or newlines")

    errors = []
    repo = args.repo
    base = "/repos/" + quote(repo, safe="/")
    result = {"repo": repo, "checked_at": datetime.now(timezone.utc).isoformat(), "errors": errors, "issues": []}
    metadata, _ = get(base, errors)
    if metadata is None or metadata["private"] or metadata["archived"]:
        result["skipped"] = "Repository unavailable, private, or archived"
        print(json.dumps(result, indent=2))
        return 1
    if args.issue:
        candidates = []
        for number in dict.fromkeys(args.issue):
            issue, _ = get(f"{base}/issues/{number}", errors)
            if issue is not None and "pull_request" not in issue:
                candidates.append(issue)
            elif issue is not None:
                errors.append({"url": issue["html_url"], "error": "requested number is a pull request"})
    else:
        candidates, result["discovery"] = discover(repo, args.limit, args.days, args.keyword, labels, errors)
    if candidates:
        prs, more_prs = get(f"{base}/pulls", errors, state="open", per_page=100)
        result["open_prs_scanned"] = len(prs or [])
        for issue in candidates:
            events, more_events = get(f"{base}/issues/{issue['number']}/timeline", errors, per_page=100)
            complete = prs is not None and events is not None and not more_prs and not more_events
            result["issues"].append(inspect(issue, repo, events or [], prs or [], complete))
    print(json.dumps(result, indent=2))
    return 0 if candidates or not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
