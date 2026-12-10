#!/usr/bin/env python3
"""Check a public GSoC watchlist and emit changes since the last successful read."""

import argparse
import json
import os
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

API = "https://api.github.com"
REPO = r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+"
KEYS = {"repositories", "issues", "pull_requests", "announcement_feeds"}
MAX_FEED_BYTES = 2_000_000


def github(path, **query):
    url = API + path + ("?" + urlencode(query) if query else "")
    request = Request(url, headers={"User-Agent": "gsoc-contributor-monitor",
                                  "Accept": "application/vnd.github+json"})
    token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=15) as response:
        return json.load(response), 'rel="next"' in response.headers.get("Link", "")


def paginated(path):
    records = []
    for page in range(1, 6):
        batch, more = github(path, per_page=100, page=page)
        records.extend(batch)
        if not more:
            return records
    raise ValueError(f"more than 500 records at {path}; source state kept")


def event(kind, record, label, created_at):
    return {"id": f"{kind}:{record['id']}", "kind": kind, "text": label,
            "at": created_at, "url": record["html_url"]}


def repository(repo):
    path = "/repos/" + quote(repo, safe="/")
    info, _ = github(path)
    if info["private"]:
        raise ValueError("watchlists support public repositories")
    issues, _ = github(path + "/issues", state="all", sort="created", direction="desc", per_page=100)
    releases, _ = github(path + "/releases", per_page=30)
    items = [event("new-issue", issue, issue["title"], issue["created_at"])
             for issue in issues if "pull_request" not in issue]
    items += [event("release", release, release["name"] or release["tag_name"], release["published_at"])
              for release in releases if not release["draft"]]
    summary = {key: info[key] for key in ("archived", "default_branch", "pushed_at")}
    return summary, items


def thread(target, pull_request):
    repo, number = target.split("#")
    path = f"/repos/{quote(repo, safe='/')}"
    info, _ = github(path)
    if info["private"]:
        raise ValueError("watchlists support public repositories")
    resource = "pulls" if pull_request else "issues"
    info, _ = github(f"{path}/{resource}/{number}")
    if not pull_request and "pull_request" in info:
        raise ValueError("move this target under pull_requests")
    comments = paginated(f"{path}/issues/{number}/comments")
    items = [event("comment", comment, (comment.get("user") or {}).get("login"), comment["created_at"])
             for comment in comments]
    summary = {key: info.get(key) for key in ("state", "title")}
    summary["assignees"] = sorted(person["login"] for person in info.get("assignees", []))
    if pull_request:
        reviews = paginated(f"{path}/pulls/{number}/reviews")
        items += [event("review", review, review["state"], review["submitted_at"])
                  for review in reviews if review.get("submitted_at")]
        summary.update({key: info.get(key) for key in ("draft", "merged_at", "review_comments")})
    return summary, items


def public_feed(url):
    request = Request(url, headers={"User-Agent": "gsoc-contributor-monitor"})
    with urlopen(request, timeout=15) as response:
        raw = response.read(MAX_FEED_BYTES + 1)
        source_url = response.geturl()
    if len(raw) > MAX_FEED_BYTES:
        raise ValueError("feed exceeds 2 MB")
    root = ElementTree.fromstring(raw)
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    if root.tag not in {"rss", "feed"}:
        raise ValueError("expected an RSS or Atom feed")
    items = []
    for entry in (root.findall("channel/item") or root.findall("entry"))[:100]:
        anchor = next((node for node in entry.findall("link") if node.get("rel", "alternate") == "alternate"), None)
        href = (anchor.get("href") or anchor.text) if anchor is not None else None
        link = urljoin(source_url, href) if href else None
        identity = entry.findtext("guid") or entry.findtext("id") or link
        if identity:
            items.append({"id": identity, "kind": "announcement", "text": entry.findtext("title"),
                          "at": entry.findtext("published") or entry.findtext("updated") or entry.findtext("pubDate"),
                          "url": link if link and urlsplit(link).scheme == "https" else url})
    return {}, items


def watchlist(config):
    if not isinstance(config, dict) or set(config) - KEYS:
        raise ValueError("expected a watchlist with repositories, issues, pull_requests, or announcement_feeds")
    for key, items in config.items():
        if not isinstance(items, list) or any(not isinstance(item, str) for item in items):
            raise ValueError(f"{key} must be a list of strings")
        for value in items:
            if key == "announcement_feeds":
                parsed = urlsplit(value)
                if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                    raise ValueError("announcement_feeds must use public HTTPS URLs without credentials")
            else:
                pattern = REPO if key == "repositories" else rf"{REPO}#[1-9][0-9]*"
                repo = value.split("#")[0]
                if not re.fullmatch(pattern, value) or repo.split("/")[-1] in {".", ".."}:
                    raise ValueError(f"{key} requires OWNER/REPO or OWNER/REPO#NUMBER as applicable")
                value = value.lower()
            yield key, value


def compare_sources(state, sampled, started_at, advance):
    output = {"baseline": [], "changes": []}
    for source, summary, items in sampled:
        previous = state.execute("SELECT checked_at, summary, seen FROM watched WHERE source = ?",
                                 (source,)).fetchone()
        if previous and previous[0] >= started_at:
            continue
        seen = set(json.loads(previous[2])) if previous else set()
        changes = []
        for item in items:
            if item["id"] not in seen:
                changes.append(item)
                seen.add(item["id"])
        if previous:
            earlier = json.loads(previous[1])
            changed_fields = {key: {"before": earlier.get(key), "after": summary[key]}
                              for key in summary if earlier.get(key) != summary[key]}
            if changed_fields or changes:
                output["changes"].append({"source": source, "fields": changed_fields, "events": changes})
        else:
            output["baseline"].append(source)
        if advance:
            state.execute("INSERT OR REPLACE INTO watched VALUES (?, ?, ?, ?)",
                          (source, started_at, json.dumps(summary), json.dumps(sorted(seen))))
    return output


def store_changes(database, sampled, started_at, preview=False):
    if preview:
        if not database.exists():
            return {"baseline": [source for source, _, _ in sampled], "changes": []}
        uri = database.resolve().as_uri() + "?mode=ro"
        with closing(sqlite3.connect(uri, uri=True, timeout=15)) as state:
            state.execute("BEGIN")
            return compare_sources(state, sampled, started_at, advance=False)

    with closing(sqlite3.connect(database, timeout=15)) as state, state:
        state.execute("""CREATE TABLE IF NOT EXISTS watched (
            source TEXT PRIMARY KEY, checked_at TEXT NOT NULL, summary TEXT NOT NULL, seen TEXT NOT NULL
        )""")
        state.execute("BEGIN IMMEDIATE")
        return compare_sources(state, sampled, started_at, advance=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watchlist", type=Path, required=True)
    parser.add_argument("--state", type=Path, required=True, help="persistent SQLite file")
    parser.add_argument("--preview", action="store_true", help="show changes without advancing saved state")
    args = parser.parse_args()
    try:
        targets = list(dict.fromkeys(watchlist(json.loads(args.watchlist.read_text(encoding="utf-8")))))
        if not targets:
            raise ValueError("add at least one source")
    except (OSError, ValueError) as error:
        parser.error(str(error))

    started = datetime.now(timezone.utc).isoformat()
    samples = []
    errors = []
    for kind, target in targets:
        source = f"{kind}:{target}"
        try:
            if kind == "repositories":
                summary, items = repository(target)
            elif kind == "announcement_feeds":
                summary, items = public_feed(target)
            else:
                summary, items = thread(target, kind == "pull_requests")
            samples.append((source, summary, items))
        except (OSError, ValueError, ElementTree.ParseError) as error:
            detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else str(error)
            errors.append({"source": source, "error": detail})
    try:
        result = (store_changes(args.state, samples, started, preview=args.preview)
                  if samples else {"baseline": [], "changes": []})
    except sqlite3.Error as error:
        parser.error(f"cannot update monitor state: {error}")
    mode = "preview" if args.preview else "record"
    print(json.dumps({"checked_at": started, "mode": mode, **result, "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
