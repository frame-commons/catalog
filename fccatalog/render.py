"""Turn catalog records into catalog.json, the README's tables and COMPAT.md. No network."""

import datetime
import json
import re

from .manifest import TOUCHES, VOCABULARY

HEADINGS = {
    "camera": "Camera access", "hands": "Hands", "eyes": "Eyes", "face": "Face",
    "passthrough": "Passthrough", "streaming": "Streaming", "input": "Input",
    "voice": "Voice", "desktop": "Desktop and windows", "overlay": "Overlays and HUDs", "media": "Media",
    "tooling": "Tooling", "compat-fix": "Compatibility fixes", "game": "Games and ports",
    "hardware": "Hardware",
}
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"
ISSUES = "https://github.com/frame-commons/catalog/issues"
REPORT_FORM = f"{ISSUES}/new?template=compat.yml"
RESULT_MARK = {"works": "works", "partial": "partial", "broken": "**broken**"}


def catalog_json(records, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    keep = ("repo", "url", "description", "note", "license", "stars", "pushed_at", "archived",
            "provides", "implements", "runs_on", "install", "tested", "touches", "touches_from", "source")
    return json.dumps({
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "manifest_spec": 0,
        "license": "CC0-1.0",
        "vocabulary": list(VOCABULARY),
        "touches_vocabulary": list(TOUCHES),
        "projects": [{k: r.get(k) for k in keep} for r in records],
    }, indent=1, ensure_ascii=False) + "\n"


def _cell(text, limit=140):
    text = re.sub(r"\s+", " ", text or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _row(r, primary=None, counts=None):
    name = f"[{r['repo']}]({r['url']})" + (" (archived)" if r.get("archived") else "")
    what = _cell(r.get("note") or r.get("description"), 120)
    counts = counts or {}
    also = ", ".join(f"[{t}](#{_anchor(t, counts[t])})" if t in counts else t
                     for t in r.get("provides", []) if t != primary)
    mark = "yes" if r.get("source") == "manifest" else ""
    return (f"| {name} | {what} | {also} | {r.get('runs_on') or ''} | {_touches(r.get('touches'))} "
            f"| {_licence(r.get('license'))} | {r.get('stars', 0)} | {r.get('pushed_at') or ''} | {mark} |")


def _touches(touches):
    if touches is None:
        return ""
    return ", ".join(touches) if touches else "home only"


def _anchor(term, n):
    """The GitHub anchor of a section heading: '### Camera access (5)' -> camera-access-5."""
    return re.sub(r"[^a-z0-9 -]", "", f"{HEADINGS[term]} ({n})".lower()).replace(" ", "-")


def _licence(lic):
    return {None: "none found", "other": "other (see repo)"}.get(lic, lic)


TABLE_HEAD = ("| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Last push | Manifest |\n"
              "|---|---|---|---|---|---|---|---|---|")


def _primary(r):
    """Each project is listed once, under the first term it provides; its other terms go in 'Also in'."""
    return (r.get("provides") or [None])[0]


def tables(records):
    by_stars = sorted(records, key=lambda r: (-r.get("stars", 0), r["repo"].lower()))
    fits = {t: [r for r in by_stars if t in r.get("provides", [])] for t in VOCABULARY}
    counts = {t: len(rows) for t, rows in fits.items() if rows}  # the heading counts every project that fits
    unsorted = [r for r in by_stars if not r.get("provides")]
    links = [f"[{HEADINGS[t]}](#{_anchor(t, n)}) ({n})" for t, n in counts.items()]
    if unsorted:
        links.append(f"[Not sorted yet](#not-sorted-yet-{len(unsorted)}) ({len(unsorted)})")
    out = ["Each project has one row, in the section of the first thing it provides. *Also in* names the other"
           " sections it fits, and each section ends with the projects listed elsewhere that also fit it.",
           "", " · ".join(links), ""]
    for term in counts:
        rows = [r for r in fits[term] if _primary(r) == term]
        elsewhere = [r for r in fits[term] if _primary(r) != term]
        out += [f"### {HEADINGS[term]} ({counts[term]})", ""]
        if rows:
            out += [TABLE_HEAD] + [_row(r, term, counts) for r in rows] + [""]
        if elsewhere:
            names = ", ".join(f"[{r['repo']}](#{_anchor(_primary(r), counts[_primary(r)])})" for r in elsewhere)
            out += [f"Also here: {names}", ""]
    if unsorted:
        out += [f"### Not sorted yet ({len(unsorted)})", "",
                "Tagged `steam-frame` on GitHub, with no manifest and no curated entry yet.", "",
                TABLE_HEAD] + [_row(r, None, counts) for r in unsorted] + [""]
    n_manifest = sum(r.get("source") == "manifest" for r in records)
    n_touch = sum(r.get("touches") is not None for r in records)
    out.append(f"{len(records)} projects, {n_manifest} with a `steam-frame.yml`, {n_touch} with a *Touches* entry.")
    return "\n".join(out)


def splice_readme(readme, records):
    if START not in readme or END not in readme:
        raise ValueError(f"README needs the markers {START} and {END}")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{tables(records)}\n{END}{tail}"


def _version_key(v):
    return [int(p) if p.isdigit() else -1 for p in re.split(r"[.\-]", v or "")]


def compat(records, now=None, reports=()):
    """COMPAT.md: manifest `tested:` records, plus issue reports (reports.py) marked as reported."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    urls = {r["repo"].lower(): r["url"] for r in records}
    groups = {}
    for r in records:
        for t in r.get("tested", []):
            groups.setdefault(_group(t), []).append((r["repo"], r["url"], t, "manifest"))
    for t in reports:
        url = urls.get(t["repo"].lower(), f"https://github.com/{t['repo']}")
        groups.setdefault(_group(t), []).append((t["repo"], url, t, _from(t)))
    lines = [
        "# Compatibility: what works on which headset update",
        "",
        "Built from the `tested:` records in each project's `steam-frame.yml`"
        " ([spec](spec/steam-frame-yml.md)) and from users' compatibility reports. Newest headset version first.",
        "Each line is one report. *From* says where it came from: the project's manifest, or an issue"
        " marked *reported* (checked by a script, not yet by a maintainer).",
        f"Add yours to the project's manifest, or [file a report]({REPORT_FORM}).",
        "",
        f"Generated {now.strftime('%Y-%m-%d')}.",
        "",
    ]
    if not groups:
        lines.append("No test records yet.")
    for key in sorted(groups, key=lambda k: (_version_key(k[0]), k[1]), reverse=True):
        steamos, build, channel = key
        title = f"## SteamOS {steamos}" + (f", build {build}" if build else "") + (f" ({channel})" if channel else "")
        lines += [title, "", "| Project | SteamVR | Result | Tested | Notes | From |", "|---|---|---|---|---|---|"]
        for repo, url, t, src in sorted(groups[key], key=lambda x: (x[0].lower(), x[2]["date"], x[2].get("issue", 0))):
            notes = _cell(t.get("notes"), 100) + (f" ([log]({t['log']}))" if t.get("log") else "")
            lines.append(f"| [{repo}]({url}) | {t.get('steamvr', '')} | {RESULT_MARK[t['result']]} "
                         f"| {t['date']} | {notes.strip()} | {src} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _group(t):
    return (t["steamos"], t.get("build", ""), t.get("channel", ""))


def _from(t):
    link = f"[#{t['issue']}]({ISSUES}/{t['issue']})"
    return f"{link} confirmed" if t.get("status") == "confirmed" else f"{link} *reported*"


def problems(records):
    bad = [r for r in records if r.get("manifest_error")]
    lines = ["# Manifests that did not parse", "",
             "These repositories carry a `steam-frame.yml` the checker rejected, so the catalog"
             " fell back to its curated entry. Run `fc-catalog check steam-frame.yml` to see the same list.", ""]
    if not bad:
        lines.append("None.")
    for r in bad:
        lines.append(f"- [{r['repo']}]({r['url']}): " + "; ".join(r["manifest_error"]))
    return "\n".join(lines) + "\n"
