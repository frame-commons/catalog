"""Compatibility reports filed as GitHub issues (.github/ISSUE_TEMPLATE/compat.yml) -> data/compat-reports.json.

An issue body is a stranger's text: everything here is bounded, and a body that fails any check is
rejected whole with every problem listed, never half-kept. The record is the manifest's test record
(manifest.check_test_record) plus the project, the issue number and an optional log link. Who filed it
is not kept: the issue number is enough to find it, and the issue stays wherever GitHub keeps it.
"""

import datetime
import json
import re

from . import manifest as mf

MAX_BODY = 16 * 1024
NO_RESPONSE = "_No response_"
# Form label -> record field. The form's own labels, so a renamed label fails loudly in the tests.
LABELS = {
    "Project": "repo",
    "SteamOS version": "steamos",
    "SteamOS build": "build",
    "Update channel": "channel",
    "SteamVR version (optional)": "steamvr",
    "Result": "result",
    "One-line note": "note",
    "Log link (optional)": "log",
    "Tested": "tested",
}
RECORD_LABEL = {"steamos": "SteamOS version", "build": "SteamOS build", "steamvr": "SteamVR version",
                "channel": "Update channel", "result": "Result", "notes": "One-line note"}
REQUIRED = ("repo", "steamos", "build", "result", "tested")
RESULT_WORDS = {"works": "works", "partly": "partial", "partial": "partial", "broken": "broken"}
REPO_RE = re.compile(r"^(?:https://github\.com/)?([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))/([A-Za-z0-9._-]{1,100}?)(?:\.git)?/?$")
STEAMOS_RE = re.compile(r"^0\.\d{1,3}(?:\.\d{1,3}){0,2}$")      # the headset's own 0.x line
BUILD_RE = re.compile(r"^\d{8}(?:\.\d{1,10})?$")                 # BUILD_ID, e.g. 20261106.6144341
STEAMVR_RE = re.compile(r"^\d{1,2}\.\d{1,3}(?:\.\d{1,4}){0,2}$")
LOG_RE = re.compile(r"^https://(?:gist\.github\.com|github\.com)/[A-Za-z0-9._~%/-]{1,300}(?:#[A-Za-z0-9_-]{1,80})?$")
# Things that must not sit in a one-line note: links (spam), and personal data the form asks people to leave out.
NOTE_BANNED = (
    (re.compile(r"(?i)\b(?:https?://|www\.)|\]\(|<a\s"), "no links in the note (use the log link field)"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "looks like an email address; leave it out"),
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "looks like an IP address; leave it out"),
    (re.compile(r"(?i)\b[0-9a-f]{2}(?::[0-9a-f]{2}){5}\b"), "looks like a MAC address; leave it out"),
    (re.compile(r"@[A-Za-z0-9-]{1,39}\b"), "no @mentions in the note"),
)


class ReportError(ValueError):
    def __init__(self, problems):
        super().__init__("; ".join(problems))
        self.problems = problems


def sections(body):
    """Split an issue-form body into {label: text}. Unknown headings are ignored; a repeated one is a problem."""
    out, problems, current, buf = {}, [], None, []

    def flush():
        if current is not None:
            if current in out:
                problems.append(f"{current}: appears more than once")
            out[current] = "\n".join(buf).strip()

    for line in body.replace("\r\n", "\n").split("\n"):
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            flush()
            current, buf = m.group(1), []
        elif current is not None:
            buf.append(line)
    flush()
    return out, problems


def _value(text):
    text = (text or "").strip()
    if text in ("", NO_RESPONSE):
        return None
    text = re.sub(r"^```\w*\n?|\n?```$", "", text).strip()      # someone pasted inside a code fence
    text = text.strip("`").strip()
    m = re.match(r"^(?:VERSION_ID|BUILD_ID)=(.*)$", text)        # pasted the os-release line itself
    if m:
        text = m.group(1).strip()
    return text.strip("\"'").strip() or None


def parse_body(body, issue, date, catalog_repos=None):
    """One issue body -> a clean report dict, or raise ReportError listing every problem.

    issue: the issue number; date: when it was filed (YYYY-MM-DD or a GitHub ISO timestamp);
    catalog_repos: names in the catalog (any case). A report for a project not in the catalog is refused.
    """
    if not isinstance(body, str):
        raise ReportError(["the issue has no text"])
    if len(body.encode("utf-8", "replace")) > MAX_BODY:
        raise ReportError([f"the issue text is longer than {MAX_BODY // 1024} KB; this form is a few short lines"])
    if type(issue) is not int or issue < 1:
        raise ReportError([f"issue number {issue!r} is not a positive integer"])
    raw, problems = sections(body)
    fields = {LABELS[k]: v for k, v in raw.items() if k in LABELS}
    if not fields:
        raise ReportError(["this doesn't look like the compatibility form (none of its headings were found)"])
    values = {k: _value(v) for k, v in fields.items() if k != "tested"}
    for key in REQUIRED:
        if key != "tested" and not values.get(key):
            label = next(lbl for lbl, f in LABELS.items() if f == key)
            problems.append(f"{label}: required")
    if not re.search(r"(?im)^\s*-\s*\[[xX]\]", fields.get("tested") or ""):
        problems.append("Tested: tick the box that says you ran it yourself on a Steam Frame")

    out = {"issue": issue}
    repo = values.get("repo")
    if repo:
        m = REPO_RE.match(repo)
        if not m or m.group(2) in (".", ".."):
            problems.append(f"Project: {mf._short(repo)} is not owner/repo")
        else:
            name = f"{m.group(1)}/{m.group(2)}"
            if catalog_repos is not None:
                known = {r.lower(): r for r in catalog_repos}
                if name.lower() not in known:
                    problems.append(f"Project: {name} is not in the catalog (add it first, see the README)")
                else:
                    name = known[name.lower()]
            out["repo"] = name

    steamos = values.get("steamos")
    if steamos and not STEAMOS_RE.match(steamos):
        if re.match(r"^3\.\d", steamos):
            problems.append(f"SteamOS version: {mf._short(steamos)} is a desktop SteamOS version; "
                            "the headset's own is 0.x (VERSION_ID on the headset)")
        else:
            problems.append(f"SteamOS version: {mf._short(steamos)} is not a version like 0.5.8")
    build = values.get("build")
    if build and not BUILD_RE.match(build):
        problems.append(f"SteamOS build: {mf._short(build)} is not a build ID like 20261106.6144341")
    steamvr = values.get("steamvr")
    if steamvr and not STEAMVR_RE.match(steamvr):
        problems.append(f"SteamVR version: {mf._short(steamvr)} is not a version like 2.19.2")
    channel = values.get("channel")
    if channel == "not sure":
        channel = None

    result = values.get("result")
    if result:
        word = RESULT_WORDS.get(result.split()[0].lower())
        if not word:
            problems.append(f"Result: {mf._short(result)}; pick works, partly or broken")
        result = word

    note = values.get("note")
    if note is not None:
        if "\n" in note:
            problems.append("One-line note: one line only")
        for pattern, why in NOTE_BANNED:
            if pattern.search(note):
                problems.append(f"One-line note: {why}")

    log = values.get("log")
    if log is not None:
        log = log.strip("<>")
        if not LOG_RE.match(log) or ".." in log:
            problems.append("Log link: must be a github.com attachment or a gist.github.com link")
        else:
            out["log"] = log

    day = _day(date)
    if day is None:
        problems.append(f"date {mf._short(date)} is not a date")

    # The manifest's own rules for a test record: same vocabulary, same limits, same messages.
    rec = {"steamos": steamos, "build": build, "steamvr": steamvr, "channel": channel,
           "date": day, "result": result, "notes": note}
    rec_out, rec_problems = mf.check_test_record({k: v for k, v in rec.items() if v is not None})
    for p in rec_problems:   # one message per field: skip the manifest's if the form check already named it
        label = RECORD_LABEL.get(p.split(":")[0], p.split(":")[0])
        if not any(q.startswith(label) for q in problems):
            problems.append(f"{label}:{p.split(':', 1)[1]}" if ":" in p else p)
    if problems:
        raise ReportError(problems)
    out.update(rec_out)
    out["status"] = "reported"
    return out


def _day(value):
    if isinstance(value, datetime.date):
        return value.isoformat()[:10]
    if isinstance(value, str) and re.match(r"^\d{4}-\d{2}-\d{2}(?:T[\d:.]+Z?)?$", value):
        try:
            return datetime.date.fromisoformat(value[:10]).isoformat()
        except ValueError:
            return None
    return None


def parse_issue(issue, catalog_repos=None):
    """A `gh issue view/list --json number,body,createdAt` object -> report (or ReportError)."""
    if not isinstance(issue, dict):
        raise ReportError(["not an issue object"])
    return parse_body(issue.get("body"), issue.get("number"), issue.get("createdAt"), catalog_repos)


def _same(a, b):
    skip = ("status",)
    return {k: v for k, v in a.items() if k not in skip} == {k: v for k, v in b.items() if k not in skip}


def load(path):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    return data.get("reports", []) if isinstance(data, dict) else []


def dump(reports):
    reports = sorted(reports, key=lambda r: r["issue"])
    return json.dumps({"license": "CC0-1.0", "reports": reports}, indent=1, ensure_ascii=False) + "\n"


def merge(existing, issues, catalog_repos):
    """Add or replace reports by issue number. Returns (reports, [(issue number, problems)])."""
    by_issue = {r["issue"]: r for r in existing}
    rejected = []
    for issue in issues:
        try:
            rep = parse_issue(issue, catalog_repos)
        except ReportError as e:
            rejected.append((issue.get("number") if isinstance(issue, dict) else None, e.problems))
            continue
        old = by_issue.get(rep["issue"])
        if old and old.get("status") == "confirmed" and _same(old, rep):
            rep["status"] = "confirmed"   # an unchanged re-read keeps a maintainer's confirmation;
        by_issue[rep["issue"]] = rep      # an issue edited after it was confirmed goes back to "reported"
    return list(by_issue.values()), rejected
