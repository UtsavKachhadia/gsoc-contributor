#!/usr/bin/env python3
"""Collect public GSoC archive and GitHub repository evidence as JSON."""

import argparse
import json
import os
import re
import statistics
import sys
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

ARCHIVE = "https://summerofcode.withgoogle.com"
GITHUB = "https://api.github.com"
REPO_PATTERN = r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+"
MAINTAINER_ASSOCIATIONS = {"OWNER", "MEMBER", "COLLABORATOR"}


def fetch(url):
    request = Request(url, headers={"User-Agent": "gsoc-contributor-org-scout"})
    if url.startswith(GITHUB + "/"):
        request.add_header("Accept", "application/vnd.github+json")
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if token:
            request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def read(url, errors):
    try:
        return fetch(url)
    except (OSError, ValueError) as error:
        if isinstance(error, HTTPError):
            detail = f"HTTP {error.code}"
            if error.code in {403, 429} and error.headers.get("x-ratelimit-remaining") == "0":
                detail += " (rate limit exhausted)"
        elif isinstance(error, URLError):
            detail = f"network error: {error.reason}"
        else:
            detail = str(error)
        errors.append({"url": url, "error": detail})
        return None


def normalized(text):
    return re.sub(r"[^a-z0-9+#]+", "", text.casefold())


def archived_organizations(years, languages, names):
    errors = []
    checked_years = []
    organizations = {}
    for year in dict.fromkeys(years):
        url = f"{ARCHIVE}/api/archive/programs/{year}/organizations/"
        rows = read(url, errors)
        if not isinstance(rows, list) or not rows:
            if rows is not None:
                errors.append({"url": url, "error": "archive returned no organization list"})
            continue
        checked_years.append(year)
        for row in rows:
            slug = row["slug"]
            organizations.setdefault(slug, []).append({
                "year": year,
                "name": row["name"],
                "technologies": row.get("tech_tags") or [],
                "topics": row.get("topic_tags") or [],
                "official_url": f"{ARCHIVE}/programs/{year}/organizations/{quote(slug)}",
                "website_url": row.get("website_url"),
                "ideas_url": row.get("ideas_list_url"),
            })

    matches = []
    for slug, history in organizations.items():
        tags = {normalized(tag) for entry in history for tag in entry["technologies"]}
        terms = [normalized(slug)] + [normalized(entry["name"]) for entry in history]
        if languages and not any(normalized(lang) in tags for lang in languages):
            continue
        if names and not any(normalized(name) in term for name in names for term in terms):
            continue
        recent_first = sorted(history, key=lambda entry: entry["year"], reverse=True)
        matches.append({"slug": slug, "name": recent_first[0]["name"], "history": recent_first})
    matches.sort(key=lambda entry: (-len(entry["history"]), entry["name"].casefold()))
    return {"checked_years": sorted(checked_years), "matches": matches, "errors": errors}


def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def bot(actor):
    return actor.get("type") == "Bot" or actor.get("login", "").endswith("[bot]")


def first_response(pr, events):
    created = timestamp(pr["created_at"])
    author = (pr.get("user") or {}).get("login")
    eligible = []
    for event in events:
        actor = event.get("user") or {}
        instant = event.get("submitted_at") or event.get("created_at")
        if (
            instant
            and actor.get("login") not in {None, author}
            and not bot(actor)
            and event.get("author_association") in MAINTAINER_ASSOCIATIONS
            and timestamp(instant) >= created
        ):
            eligible.append((timestamp(instant), event.get("html_url")))
    if not eligible:
        return None
    instant, source = min(eligible, key=lambda response: response[0])
    return {"at": instant.isoformat(), "hours": round((instant - created).total_seconds() / 3600, 1),
            "url": source}


def repository_snapshot(repo, now, sample_size=4):
    errors = []
    base = f"{GITHUB}/repos/{quote(repo, safe='/')}"
    info = read(base, errors)
    report = {"repository": repo, "checked_at": now.isoformat(), "errors": errors}
    if info is None or info.get("private"):
        if info is not None:
            errors.append({"url": base, "error": "repository is private; public scouting skipped"})
        return report
    report.update({
        "repository": info["full_name"],
        "url": info["html_url"],
        "archived": info["archived"],
        "fork": info["fork"],
        "default_branch": info["default_branch"],
        "last_push": info.get("pushed_at"),
        "primary_language": info.get("language"),
    })
    if info["archived"]:
        return report
    languages = read(f"{base}/languages", errors)
    report["language_bytes"] = languages
    query = urlencode({"state": "all", "sort": "created", "direction": "desc", "per_page": 30})
    prs = read(f"{base}/pulls?{query}", errors)
    if prs is None:
        return report
    since = now - timedelta(days=90)
    external = [pr for pr in prs if not bot(pr.get("user") or {})
                and pr.get("author_association") not in MAINTAINER_ASSOCIATIONS
                and timestamp(pr["created_at"]) >= since]
    distinct_authors = {}
    for pr in external:
        actor = (pr.get("user") or {}).get("login") or pr["html_url"]
        distinct_authors.setdefault(actor, pr)
    sample = []
    for pr in list(distinct_authors.values())[:sample_size]:
        number = pr["number"]
        reviews = read(f"{base}/pulls/{number}/reviews?per_page=100", errors)
        comments = read(f"{base}/issues/{number}/comments?per_page=100", errors)
        complete = reviews is not None and comments is not None and len(reviews) < 100 and len(comments) < 100
        response = first_response(pr, (reviews or []) + (comments or []))
        sample.append({
            "url": pr["html_url"],
            "created_at": pr["created_at"],
            "state": "merged" if pr.get("merged_at") else pr["state"],
            "draft": pr.get("draft"),
            "first_observed_maintainer_response": response,
            "response_check_complete": complete,
        })
    observed = [pr["first_observed_maintainer_response"]["hours"] for pr in sample
                if pr["response_check_complete"] and pr["first_observed_maintainer_response"]]
    report["recent_pr_sample"] = {
        "created_since": since.isoformat(),
        "all_prs_examined": len(prs),
        "external_prs_examined": len(external),
        "distinct_external_authors": len(distinct_authors),
        "oldest_pr_examined": prs[-1]["created_at"] if prs else None,
        "open_nondraft_external_prs": sum(pr["state"] == "open" and not pr.get("draft") for pr in external),
        "merged_external_prs": sum(bool(pr.get("merged_at")) for pr in external),
        "median_first_observed_response_hours": statistics.median(observed) if observed else None,
        "responses_in_median": len(observed),
        "response_sample": sample,
    }
    return report


def repo_name(value):
    if not re.fullmatch(REPO_PATTERN, value) or value.split("/")[1] in {".", ".."}:
        raise argparse.ArgumentTypeError("use OWNER/REPO")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    archive = commands.add_parser("archive", help="find organizations in official archive data")
    archive.add_argument("--year", type=int, action="append", required=True)
    archive.add_argument("--language", action="append", default=[], help="repeat for OR matching")
    archive.add_argument("--name", action="append", default=[], help="repeat for OR matching")
    archive.add_argument("--limit", type=int, choices=range(1, 201), default=25, metavar="1..200")
    repos = commands.add_parser("repos", help="sample activity and maintainer responses in verified repos")
    repos.add_argument("--repo", type=repo_name, action="append", required=True)
    repos.add_argument("--response-sample", type=int, choices=range(0, 7), default=4, metavar="0..6")
    args = parser.parse_args()
    if args.command == "archive":
        data = archived_organizations(args.year, args.language, args.name)
        data["total_matches"] = len(data["matches"])
        data["matches"] = data["matches"][:args.limit]
        success = bool(data["checked_years"])
    else:
        now = datetime.now(timezone.utc)
        data = {"repositories": [repository_snapshot(repo, now, args.response_sample)
                                 for repo in dict.fromkeys(args.repo)]}
        success = any("url" in repo for repo in data["repositories"])
    json.dump(data, sys.stdout, indent=2, ensure_ascii=True)
    print()
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
