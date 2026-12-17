#!/usr/bin/env python3
"""Guards for the Smarter.Poker guides collection.

Run: python3 scripts/check_guides.py            (structure checks, no network)
     python3 scripts/check_guides.py --external (also requests every external URL)

Fails with a non-zero exit code and a list of problems. These checks exist so a
broken link, an orphaned article or a style regression is caught before merge.
"""
import os, re, sys, glob, subprocess
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guides")
ROOT = os.path.normpath(ROOT)
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
BANNED = [(re.compile(r"\u2014"), "em dash"),
          (re.compile(r"\bhorses\b|\bhorse (brain|table|player|opponent|club)s?\b", re.I), "internal term 'horse'"),
          (re.compile(r"\bbots?\b", re.I), "internal term 'bot'"),
          (re.compile(r"real[- ]money (poker|gambling|games?|play|tables?)", re.I), "real-money wording")]
# Folders where every article must be reachable from its own index and from the A-Z index.
INDEXED = ["tools", "features"]
problems = []


def slug(h):
    h = h.strip().lower().replace("\u2019", "")
    h = re.sub(r"[^a-z0-9 \-]", "", h)
    return h.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        seen, out = {}, set()
        for h in re.findall(r"^#{1,6} (.+)$", open(path, encoding="utf-8").read(), re.M):
            s = slug(h)
            n = seen.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            seen[s] = n + 1
        cache[path] = out
    return cache[path]


files = sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True))
external = {}
for f in files:
    rel = os.path.relpath(f, ROOT)
    text = open(f, encoding="utf-8").read()
    if not text.startswith("# "):
        problems.append(f"{rel}: first line is not a level-one heading")
    if len(re.findall(r"^# ", text, re.M)) != 1:
        problems.append(f"{rel}: expected exactly one level-one heading")
    for rx, name in BANNED:
        if rx.search(text):
            problems.append(f"{rel}: contains {name}")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://")):
            external.setdefault(target, rel)
            continue
        if target.startswith("mailto:"):
            continue
        path, _, frag = target.partition("#")
        dest = f if not path else os.path.normpath(os.path.join(os.path.dirname(f), path))
        if not os.path.exists(dest):
            problems.append(f"{rel}: broken link {target}")
        elif frag and dest.endswith(".md") and frag not in anchors(dest):
            problems.append(f"{rel}: missing anchor {target}")

# Every indexed article is listed in its folder index and in the A-Z index; titles are unique.
# The A-Z index is split into one page per letter (topics/<letter>.md) so no
# single page is too large to load; an entry there links one level up.
topics = open(os.path.join(ROOT, "topics.md"), encoding="utf-8").read()
for letter_page in sorted(glob.glob(os.path.join(ROOT, "topics", "*.md"))):
    topics += open(letter_page, encoding="utf-8").read().replace("](../", "](")
titles = {}
for folder in INDEXED:
    base = os.path.join(ROOT, folder)
    if not os.path.isdir(base):
        continue
    for f in sorted(glob.glob(os.path.join(base, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        if os.path.basename(f) == "README.md":
            continue
        idx = os.path.join(os.path.dirname(f), "README.md")
        name = os.path.basename(f)
        if not os.path.exists(idx) or f"]({name})" not in open(idx, encoding="utf-8").read():
            problems.append(f"{rel}: not listed in its folder index")
        if f"]({rel})" not in topics:
            problems.append(f"{rel}: not listed in topics.md")
        title = open(f, encoding="utf-8").readline().strip()
        if title in titles:
            problems.append(f"{rel}: duplicate title with {titles[title]}")
        titles[title] = rel
        words = len(open(f, encoding="utf-8").read().split())
        if words < 120:
            problems.append(f"{rel}: only {words} words")

# Translations: every translated article is in its folder index and has an
# English original at the same path, so the language switch never dead-ends.
for f in sorted(glob.glob(os.path.join(ROOT, "es", "**", "*.md"), recursive=True)):
    rel = os.path.relpath(f, ROOT)
    if os.path.basename(f) == "README.md":
        continue
    idx = os.path.join(os.path.dirname(f), "README.md")
    if not os.path.exists(idx) or f"]({os.path.basename(f)})" not in open(idx, encoding="utf-8").read():
        problems.append(f"{rel}: not listed in its folder index")
    if not os.path.exists(os.path.join(ROOT, rel[3:])):
        problems.append(f"{rel}: no English original at {rel[3:]}")

if "--external" in sys.argv:
    def status(url):
        for _ in range(2):
            r = subprocess.run(["curl", "-s", "-L", "-o", "/dev/null", "-w", "%{http_code}", "-m", "30",
                                "-A", "Mozilla/5.0 (guides-link-check)", url], capture_output=True, text=True)
            if r.stdout.strip() == "200":
                return url, "200"
        return url, r.stdout.strip()
    urls = [u for u in external if "smarter.poker" in u]
    with ThreadPoolExecutor(8) as ex:
        for url, code in ex.map(status, urls):
            if code != "200":
                problems.append(f"{external[url]}: {url} returned {code}")
    print(f"checked {len(urls)} external URLs")

print(f"checked {len(files)} files")
if problems:
    print("\n".join(problems))
    sys.exit(1)
print("ok")
