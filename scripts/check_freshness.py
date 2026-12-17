#!/usr/bin/env python3
"""Flag guides whose product screen has changed since the guide was written.

Each entry in scripts/freshness-baseline.json ties a guide to the source file
of the screen it describes (World Hub or Poker Arena) and that file's git blob
at the time the guide was checked. This script compares those blobs with the
repositories' current main branches.

  python3 scripts/check_freshness.py            print changed and missing screens
  python3 scripts/check_freshness.py --issue    also open, update or close the
                                                "guides-freshness" issue (CI)
  python3 scripts/check_freshness.py --accept   after reviewing the listed guides,
                                                record the current blobs as checked

Why: on 2026-12-17 about ten guides described screens that were paused at the
time (for example training tournament registration). Dead links are caught by
check_guides.py; a guide that quietly drifts from its screen was not caught by
anything. This closes that gap. Guides with no mapped source file are listed
in the report as untracked rather than silently assumed fresh.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASELINE = os.path.join(HERE, "freshness-baseline.json")
GUIDES = os.path.normpath(os.path.join(HERE, "..", "guides"))
LABEL = "guides-freshness"
TITLE = "Guides whose screens have changed"


def _get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "guides-freshness"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


def blobs(repo, paths):
    """Current blob SHA of each path, read one directory at a time.

    A recursive tree of the whole repository is too large for the Poker Arena
    repo: GitHub truncates it, and the first run of this check failed on that
    (2026-12-17). Listing only the directories the guides point at stays far
    below every limit. A directory listing that hits GitHub's 1,000-entry cap
    is an error, not a partial answer.
    """
    out = {}
    for directory in sorted({os.path.dirname(p) for p in paths}):
        quoted = urllib.parse.quote(directory)
        entries = _get(f"https://api.github.com/repos/{repo}/contents/{quoted}")
        if len(entries) >= 1000:
            raise RuntimeError(f"{repo}:{directory} lists 1,000 entries or more; listing may be incomplete")
        for e in entries:
            if e.get("type") == "file":
                out[e["path"]] = e["sha"]
    return out


def main():
    baseline = json.load(open(BASELINE))
    trees, unreadable = {}, []
    for repo in sorted({v["repo"] for v in baseline.values()}):
        try:
            trees[repo] = blobs(repo, [v["path"] for v in baseline.values() if v["repo"] == repo])
        except Exception as exc:  # an unreadable repo is reported, never read as "fresh"
            unreadable.append(f"{repo}: {exc}")
    changed, missing = [], []
    for guide, src in sorted(baseline.items()):
        if src["repo"] not in trees:
            continue
        if not os.path.exists(os.path.join(GUIDES, guide)):
            missing.append((guide, "guide file no longer exists"))
            continue
        current = trees[src["repo"]].get(src["path"])
        if current is None:
            missing.append((guide, f"{src['repo']}:{src['path']} was removed or moved"))
        elif current != src["blob"]:
            changed.append((guide, f"{src['repo']}:{src['path']}"))

    all_guides = []
    for root, _, files in os.walk(GUIDES):
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), GUIDES)
            if rel.startswith(("features/", "tools/")) and name.endswith(".md") and name != "README.md":
                all_guides.append(rel)
    untracked = sorted(set(all_guides) - set(baseline))

    if "--accept" in sys.argv:
        if unreadable:
            raise SystemExit("cannot accept while a repository is unreadable:\n" + "\n".join(unreadable))
        for guide, src in baseline.items():
            current = trees[src["repo"]].get(src["path"])
            if current:
                src["blob"] = current
        json.dump(dict(sorted(baseline.items())), open(BASELINE, "w"), indent=1)
        open(BASELINE, "a").write("\n")
        print(f"recorded current blobs for {len(baseline)} guides")
        return 0

    lines = [f"Tracked guides: {len(baseline)}. Untracked (no mapped screen): {len(untracked)}.", ""]
    if unreadable:
        lines += ["## Could not read a product repository (its guides were not checked)", ""] + [f"- {u}" for u in unreadable] + [""]
    if changed:
        lines += ["## Screen changed since the guide was checked", ""] + [f"- `{g}`: {s}" for g, s in changed] + [""]
    if missing:
        lines += ["## Screen or guide missing", ""] + [f"- `{g}`: {s}" for g, s in missing] + [""]
    lines += ["Review each guide against its screen, fix the guide if needed, then run "
              "`python3 scripts/check_freshness.py --accept` and commit the baseline."]
    report = "\n".join(lines)
    print(report)

    if "--issue" in sys.argv:
        repo = os.environ["GITHUB_REPOSITORY"]
        found = subprocess.run(["gh", "issue", "list", "--repo", repo, "--label", LABEL, "--state", "open",
                                "--json", "number", "--jq", ".[0].number"], capture_output=True, text=True).stdout.strip()
        if changed or missing or unreadable:
            if found:
                subprocess.run(["gh", "issue", "edit", found, "--repo", repo, "--body", report], check=True)
            else:
                subprocess.run(["gh", "label", "create", LABEL, "--repo", repo, "--force", "--color", "d4c5f9"], check=False)
                subprocess.run(["gh", "issue", "create", "--repo", repo, "--title", TITLE, "--label", LABEL, "--body", report], check=True)
        elif found:
            subprocess.run(["gh", "issue", "close", found, "--repo", repo, "--comment", "Every tracked guide matches its screen again."], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
