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

# The maintained mark: a fact about the last push, not a judgement of the project.
# Days since GitHub's pushed_at (a push to any branch), counted from the build date:
#   active   pushed within ACTIVE_DAYS
#   quiet    pushed within QUIET_DAYS, but not ACTIVE_DAYS
#   dormant  no push for more than QUIET_DAYS
#   archived the owner set GitHub's archived flag (wins over the push date)
# Change the two numbers here and nowhere else; README "Activity" describes them.
ACTIVE_DAYS = 60
QUIET_DAYS = 365
MAINTAINED = ("active", "quiet", "dormant", "archived")


def _today(now):
    return (now or datetime.datetime.now(datetime.timezone.utc)).date()


def maintained(r, now=None):
    """active | quiet | dormant | archived, or None when GitHub gave no push date."""
    if r.get("archived"):
        return "archived"
    try:
        pushed = datetime.date.fromisoformat((r.get("pushed_at") or "")[:10])
    except ValueError:
        return None
    days = (_today(now) - pushed).days
    if days <= ACTIVE_DAYS:
        return "active"
    if days <= QUIET_DAYS:
        return "quiet"
    return "dormant"


def fork_heads(records):
    """Map each listed project (lower-case repo) to the listed project it sits under, or None.

    A fork sits under its parent when the parent is listed, else under the root of its fork
    network when that is listed; chains collapse to the top listed project. A fork whose own
    manifest says separate_project: true always gets its own row. When the top project is archived
    and a fork of it is not, the unarchived fork with the most stars leads, and the archived
    original and the other forks sit under it."""
    by_key = {r["repo"].lower(): r for r in records}

    def head(key, seen):
        r = by_key[key]
        if not r.get("fork") or r.get("separate_project") or key in seen:
            return key
        for up in (r.get("fork_of"), r.get("fork_source")):
            if up and up.lower() in by_key and up.lower() != key:
                return head(up.lower(), seen | {key})
        return key

    top = {key: head(key, frozenset()) for key in by_key}
    lead = {}
    for h in set(top.values()):
        alive = [k for k in by_key if top[k] == h and not by_key[k].get("archived")]
        lead[h] = min(alive, key=lambda k: (-by_key[k].get("stars", 0), k)) if by_key[h].get("archived") and alive else h
    return {key: None if lead[h] == key else lead[h] for key, h in top.items()}


def catalog_json(records, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    keep = ("repo", "url", "description", "note", "license", "stars", "pushed_at", "archived",
            "provides", "implements", "runs_on", "install", "tested", "touches", "touches_from", "source",
            # added 2026-12: new keys only, so older readers keep working
            "fork", "fork_of", "fork_source", "separate_project")
    heads = fork_heads(records)
    names = {r["repo"].lower(): r["repo"] for r in records}
    projects = []
    for r in records:
        p = {k: r.get(k) for k in keep}
        p["maintained"] = maintained(r, now)
        p["listed_under"] = names.get(heads.get(r["repo"].lower()))
        projects.append(p)
    return json.dumps({
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "manifest_spec": 0,
        "license": "CC0-1.0",
        "vocabulary": list(VOCABULARY),
        "touches_vocabulary": list(TOUCHES),
        "maintained_days": {"active": ACTIVE_DAYS, "quiet": QUIET_DAYS},
        "projects": projects,
    }, indent=1, ensure_ascii=False) + "\n"


def _cell(text, limit=140):
    text = re.sub(r"\s+", " ", text or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _link(name):
    return f"[{name}](https://github.com/{name})"


def _row(r, now=None, primary=None, counts=None, under=None):
    """One table row. under: the listed project this one is drawn beneath, if any."""
    name = f"[{r['repo']}]({r['url']})"
    up = r.get("fork_of") or r.get("fork_source")
    if under is not None:
        if not r.get("fork"):
            name = f"&emsp;↳ original: {name}"
        else:
            name = "&emsp;↳ fork" + ("" if (up or "").lower() == under["repo"].lower() else f" of {up}") + f": {name}"
    elif r.get("fork") and up and not r.get("separate_project"):
        name += f" (fork of {_link(up)})"
    what = _cell(r.get("note") or r.get("description"), 120)
    counts = counts or {}
    also = ", ".join(f"[{t}](#{_anchor(t, counts[t])})" if t in counts else t
                     for t in r.get("provides", []) if t != primary)
    mark = "yes" if r.get("source") == "manifest" else ""
    activity = " · ".join(x for x in (maintained(r, now), r.get("pushed_at")) if x)
    return (f"| {name} | {what} | {also} | {r.get('runs_on') or ''} | {_touches(r.get('touches'))} "
            f"| {_licence(r.get('license'))} | {r.get('stars', 0)} | {activity} | {mark} |")


def _touches(touches):
    if touches is None:
        return ""
    return ", ".join(touches) if touches else "home only"


def _anchor(term, n):
    """The GitHub anchor of a section heading: '### Camera access (5)' -> camera-access-5."""
    return re.sub(r"[^a-z0-9 -]", "", f"{HEADINGS[term]} ({n})".lower()).replace(" ", "-")


def _licence(lic):
    return {None: "none found", "other": "other (see repo)"}.get(lic, lic)


TABLE_HEAD = ("| Project | What it does | Also in | Runs on | Touches | Licence | Stars | Activity | Manifest |\n"
              "|---|---|---|---|---|---|---|---|---|")


def _primary(r):
    """Each project is listed once, under the first term it provides; its other terms go in 'Also in'."""
    return (r.get("provides") or [None])[0]


def _table_rows(rows, heads, now, primary=None, counts=None):
    """Rows in star order, each project with a head (fork_heads) drawn right under it when that head is
    in the same table; otherwise it keeps its own row."""
    here = {r["repo"].lower(): r for r in rows}
    kids = {}
    for r in rows:
        h = heads.get(r["repo"].lower())
        if h in here:
            kids.setdefault(h, []).append(r)
    out = []
    for r in rows:
        if heads.get(r["repo"].lower()) in here:
            continue
        out.append(_row(r, now, primary, counts))
        out += [_row(k, now, primary, counts, under=r) for k in kids.get(r["repo"].lower(), [])]
    return out


def tables(records, now=None):
    by_stars = sorted(records, key=lambda r: (-r.get("stars", 0), r["repo"].lower()))
    heads = fork_heads(records)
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
            out += [TABLE_HEAD] + _table_rows(rows, heads, now, term, counts) + [""]
        if elsewhere:
            names = ", ".join(f"[{r['repo']}](#{_anchor(_primary(r), counts[_primary(r)])})" for r in elsewhere)
            out += [f"Also here: {names}", ""]
    if unsorted:
        out += [f"### Not sorted yet ({len(unsorted)})", "",
                "Tagged `steam-frame` on GitHub, with no manifest and no curated entry yet.", "",
                TABLE_HEAD] + _table_rows(unsorted, heads, now, None, counts) + [""]
    n_manifest = sum(r.get("source") == "manifest" for r in records)
    n_touch = sum(r.get("touches") is not None for r in records)
    marks = [maintained(r, now) for r in records]
    tally = ", ".join(f"{marks.count(m)} {m}" for m in MAINTAINED if marks.count(m))
    out.append(f"{len(records)} projects, {n_manifest} with a `steam-frame.yml`, {n_touch} with a *Touches* entry"
               + (f"; {tally} as of {_today(now).isoformat()}." if tally else "."))
    return "\n".join(out)


def splice_readme(readme, records, now=None):
    if START not in readme or END not in readme:
        raise ValueError(f"README needs the markers {START} and {END}")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{tables(records, now)}\n{END}{tail}"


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
