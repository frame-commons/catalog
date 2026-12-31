"""What changed between two catalog builds: changes.json (the history), CHANGES.md and changes.xml (Atom).

Only facts the catalog already holds: a project arrived or left, was archived, moved section,
gained or lost many stars, or published its first steam-frame.yml. Builds in one ISO week
fold into that week; the newest KEEP_WEEKS weeks are kept. Stdlib only, no network.
"""

import datetime
import json
from xml.etree import ElementTree as ET

from .render import HEADINGS

KEEP_WEEKS = 12
STAR_JUMP = 10          # a star change is news when it is at least this many stars
STAR_SHARE = 0.25       # ... and at least this share of the count before (so +50 on 1,800 is not news)
SITE = "https://github.com/frame-commons/catalog"
FEED_SELF = "https://raw.githubusercontent.com/frame-commons/catalog/main/changes.xml"
TAG = "tag:github.com,2026-11-01:frame-commons/catalog/changes"
ATOM = "http://www.w3.org/2005/Atom"
UNSORTED = "Not sorted yet"


def _sections(provides):
    return [HEADINGS.get(p, p) for p in provides or []] or [UNSORTED]


def _stamp(now):
    return now.strftime("%Y-%m-%dT%H:%M:%SZ")


def diff(old, new, excluded=None):
    """Facts per repo between two lists of catalog projects: {repo_key: (record, [fact, ...])}.

    `excluded` maps lower-cased repo → the reason from data/excluded.yml, to say why one left."""
    excluded = excluded or {}
    old_by = {p["repo"].lower(): p for p in old}
    new_by = {p["repo"].lower(): p for p in new}
    out = {}
    for key, n in new_by.items():
        o = old_by.get(key)
        facts = []
        if o is None:
            facts.append({"kind": "added", "sections": _sections(n.get("provides")),
                          "what": n.get("note") or n.get("description") or "",
                          "manifest": n.get("source") == "manifest", "stars": n.get("stars", 0)})
        else:
            if n.get("archived") != o.get("archived"):
                facts.append({"kind": "archived" if n.get("archived") else "unarchived"})
            was, now = _sections(o.get("provides")), _sections(n.get("provides"))
            if was != now:
                facts.append({"kind": "sections", "from": was, "to": now})
            ds = n.get("stars", 0) - o.get("stars", 0)
            if abs(ds) >= max(STAR_JUMP, STAR_SHARE * o.get("stars", 0)):
                facts.append({"kind": "stars", "from": o.get("stars", 0), "to": n.get("stars", 0)})
            if n.get("source") == "manifest" and o.get("source") != "manifest":
                facts.append({"kind": "manifest"})
        if facts:
            out[key] = (n, facts)
    for key, o in old_by.items():
        if key not in new_by:
            fact = {"kind": "removed", "reason": "excluded" if key in excluded else "gone"}
            if excluded.get(key):
                fact["why"] = excluded[key]
            out[key] = (o, [fact])
    return out


def _merge(facts, fact):
    """Fold one more fact for a repo into this week's list: ranges keep their first start and newest end."""
    for i, f in enumerate(facts):
        if f["kind"] == fact["kind"] and f["kind"] in ("sections", "stars"):
            merged = dict(fact, **{"from": f["from"]})
            if merged["from"] == merged["to"]:
                del facts[i]
            else:
                facts[i] = merged
            return
        if f == fact:
            return
    facts.append(fact)


def record(history, found, now):
    """Add one build's diff to the history (a dict as stored in changes.json); returns the history."""
    history = history or {"started": _stamp(now), "weeks": []}
    if not found:
        return history
    year, week, _ = now.isocalendar()
    label = f"{year}-W{week:02d}"
    monday = (now - datetime.timedelta(days=now.weekday())).strftime("%Y-%m-%d")
    weeks = history["weeks"]
    wk = next((w for w in weeks if w["week"] == label), None)
    if wk is None:
        wk = {"week": label, "monday": monday, "entries": []}
        weeks.append(wk)
    by = {e["repo"].lower(): e for e in wk["entries"]}
    for key, (rec, facts) in sorted(found.items()):
        e = by.get(key)
        if e is None:
            e = {"repo": rec["repo"], "url": rec["url"], "facts": []}
            wk["entries"].append(e)
            by[key] = e
        before = list(e["facts"])
        for f in facts:
            _merge(e["facts"], f)
        if e["facts"] != before:
            e["updated"] = _stamp(now)
    wk["entries"] = sorted((e for e in wk["entries"] if e["facts"]), key=lambda e: e["repo"].lower())
    weeks.sort(key=lambda w: w["week"], reverse=True)
    history["weeks"] = [w for w in weeks if w["entries"]][:KEEP_WEEKS]
    return history


def to_json(history):
    return json.dumps(history, indent=1, ensure_ascii=False) + "\n"


# --- words -------------------------------------------------------------------------------------

def _plain(text):
    return " ".join((text or "").split())


def fact_text(f, lead=True):
    """One fact as a sentence; lead=False drops the "New:" a heading already says."""
    k = f["kind"]
    if k == "added":
        bits = [_plain(f["what"]).rstrip(".")] if f.get("what") else []
        bits.append("in " + ", ".join(f["sections"]))
        if f.get("manifest"):
            bits.append("has a steam-frame.yml")
        text = "; ".join(bits) + "."
        return "New: " + text if lead else text[0].upper() + text[1:]
    if k == "removed":
        if f["reason"] == "excluded":
            return "Left the catalog: excluded" + (f" ({_plain(f['why'])})." if f.get("why") else ".")
        return "Left the catalog: no longer found on GitHub (deleted, renamed, made private or untagged)."
    if k == "archived":
        return "Archived by its owner."
    if k == "unarchived":
        return "No longer archived."
    if k == "sections":
        gained = [s for s in f["to"] if s not in f["from"]]
        lost = [s for s in f["from"] if s not in f["to"]]
        parts = ([f"now in {', '.join(gained)}"] if gained else []) + ([f"out of {', '.join(lost)}"] if lost else [])
        return "Sections: " + "; ".join(parts) + "."
    if k == "stars":
        d = f["to"] - f["from"]
        return f"Stars: {f['from']} → {f['to']} ({d:+d})."
    if k == "manifest":
        return "Published its first steam-frame.yml; the catalog now reads its own description of itself."
    return k


def entry_title(e):
    """The repo and its biggest news: new > left > archived > first manifest > section > stars."""
    by = {f["kind"]: f for f in e["facts"]}
    if "added" in by:
        word = "new in " + ", ".join(by["added"]["sections"])
    elif "removed" in by:
        word = "left the catalog"
    elif "archived" in by or "unarchived" in by:
        word = "archived" if "archived" in by else "no longer archived"
    elif "manifest" in by:
        word = "first steam-frame.yml"
    elif "sections" in by:
        gained = [s for s in by["sections"]["to"] if s not in by["sections"]["from"]]
        word = "moved to " + ", ".join(gained) if gained else "left " + ", ".join(by["sections"]["from"])
    elif "stars" in by:
        word = f"{by['stars']['to'] - by['stars']['from']:+d} stars"
    else:
        word = "changed"
    return f"{e['repo']}: {word}"


GROUPS = (("added", "New"), ("removed", "Left the catalog"), ("archived", "Archived"),
          ("unarchived", "No longer archived"), ("manifest", "First steam-frame.yml"),
          ("sections", "Moved section"), ("stars", "Big star changes"))


def _md(text):
    return _plain(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def markdown(history):
    lines = ["# What changed in the catalog", "",
             "Each build of the catalog compares itself with the build before: projects that arrived or left,"
             " were archived, moved section, published their first `steam-frame.yml`, or moved by"
             f" at least {STAR_JUMP} stars and {STAR_SHARE:.0%} of their count. Newest week first; the last {KEEP_WEEKS} weeks are kept.", "",
             "The same as an Atom feed: [changes.xml](changes.xml). As data: [changes.json](changes.json).", ""]
    weeks = (history or {}).get("weeks", [])
    if not weeks:
        lines.append("Nothing recorded yet: the first entries appear after the next build that changes something.")
    for w in weeks:
        lines += [f"## Week of {w['monday']} ({w['week']})", ""]
        for kind, heading in GROUPS:
            rows = [(e, f) for e in w["entries"] for f in e["facts"] if f["kind"] == kind]
            if not rows:
                continue
            lines += [f"### {heading} ({len(rows)})", ""]
            lines += [f"- [{_md(e['repo'])}]({e['url']}): {_md(fact_text(f, lead=False))}" for e, f in rows]
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def atom(history):
    history = history or {}
    weeks = history.get("weeks", [])
    entries = [(w, e) for w in weeks for e in w["entries"]]
    updated = max([e.get("updated", "") for _, e in entries] + [history.get("started", "")]) or "1970-01-01T00:00:00Z"
    ET.register_namespace("", ATOM)
    q = lambda tag: f"{{{ATOM}}}{tag}"  # noqa: E731
    feed = ET.Element(q("feed"))
    ET.SubElement(feed, q("id")).text = TAG
    ET.SubElement(feed, q("title")).text = "Steam Frame community software catalog: what changed"
    ET.SubElement(feed, q("subtitle")).text = ("Projects that arrived, left, were archived, moved section, "
                                              "published a steam-frame.yml, or moved by many stars.")
    ET.SubElement(feed, q("updated")).text = updated
    ET.SubElement(feed, q("link"), href=f"{SITE}/blob/main/CHANGES.md", rel="alternate", type="text/html")
    ET.SubElement(feed, q("link"), href=FEED_SELF, rel="self", type="application/atom+xml")
    ET.SubElement(ET.SubElement(feed, q("author")), q("name")).text = "frame-commons catalog"
    ET.SubElement(feed, q("rights")).text = "CC0 1.0"
    for w, e in sorted(entries, key=lambda we: (we[1].get("updated", ""), we[0]["week"], we[1]["repo"].lower()),
                       reverse=True):
        x = ET.SubElement(feed, q("entry"))
        ET.SubElement(x, q("id")).text = f"{TAG}/{w['week']}/{e['repo'].lower()}"
        ET.SubElement(x, q("title")).text = entry_title(e)
        ET.SubElement(x, q("updated")).text = e.get("updated") or updated
        ET.SubElement(x, q("link"), href=e["url"], rel="alternate")
        ET.SubElement(x, q("summary"), type="text").text = (
            f"Week of {w['monday']}. " + " ".join(fact_text(f) for f in e["facts"]))
    ET.indent(feed, space=" ")
    return '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(feed, encoding="unicode") + "\n"
