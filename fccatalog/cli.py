"""fc-catalog: check a steam-frame.yml, or rebuild the catalog.

  fc-catalog check [FILE ...]          check manifests (default ./steam-frame.yml); exit 1 on problems
  fc-catalog build [--root DIR]        scan GitHub, write catalog.json, README tables, COMPAT.md, PROBLEMS.md,
                                       and what changed since the last catalog.json: changes.json, CHANGES.md, changes.xml
  fc-catalog render [--root DIR]       rewrite the README tables, COMPAT.md, PROBLEMS.md from catalog.json,
                                       and CHANGES.md, changes.xml from changes.json; no network
  fc-catalog reports add ISSUES.json   check issue reports (`gh issue list -l compat-report --json number,body,createdAt`)
                                       and add the good ones to data/compat-reports.json; exit 1 if any were refused
  fc-catalog reports check ISSUES.json the same checks, writes nothing
"""

import argparse
import datetime
import json
import os
import sys

from . import changes
from . import manifest as mf
from . import render, reports, scan


def cmd_check(args):
    status = 0
    for path in args.files or ["steam-frame.yml"]:
        try:
            with open(path, "rb") as f:
                m = mf.parse(f.read(mf.MAX_BYTES + 1).decode("utf-8", "replace"))
        except FileNotFoundError:
            print(f"{path}: not found")
            status = 1
            continue
        except mf.ManifestError as e:
            print(f"{path}: {len(e.problems)} problem(s)")
            for p in e.problems:
                print(f"  - {p}")
            status = 1
            continue
        print(f"{path}: ok — provides {', '.join(m['provides'])}; {len(m['tested'])} test record(s)")
    return status


def _write(root, records, catalog_text=None, now=None, history=None):
    if catalog_text is not None:
        with open(os.path.join(root, "catalog.json"), "w") as f:
            f.write(catalog_text)
    readme_path = os.path.join(root, "README.md")
    with open(readme_path) as f:
        readme = f.read()
    with open(readme_path, "w") as f:
        f.write(render.splice_readme(readme, records, now))
    with open(os.path.join(root, "COMPAT.md"), "w") as f:
        f.write(render.compat(records, reports=reports.load(os.path.join(root, REPORTS))))
    with open(os.path.join(root, "PROBLEMS.md"), "w") as f:
        f.write(render.problems(records))
    if history is not None:
        with open(os.path.join(root, "changes.json"), "w") as f:
            f.write(changes.to_json(history))
    with open(os.path.join(root, "CHANGES.md"), "w") as f:
        f.write(changes.markdown(history))
    with open(os.path.join(root, "changes.xml"), "w") as f:
        f.write(changes.atom(history))


def _generated(data):
    """When the catalog.json was built, or None for a file without the stamp."""
    try:
        return datetime.datetime.strptime(data["generated"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except (KeyError, TypeError, ValueError):
        return None


def _load(root, name, key=None):
    try:
        with open(os.path.join(root, name)) as f:
            data = json.load(f)
        return data[key] if key else data
    except (OSError, ValueError, KeyError, TypeError):
        return None


REPORTS = os.path.join("data", "compat-reports.json")


def cmd_reports(args):
    """Check issue reports against the catalog; on `add`, merge the good ones into data/compat-reports.json."""
    with open(os.path.join(args.root, "catalog.json")) as f:
        names = [p["repo"] for p in json.load(f)["projects"]]
    try:
        with open(args.issues, "rb") as f:
            issues = json.loads(f.read(4 * 1024 * 1024 + 1)[: 4 * 1024 * 1024])
    except (OSError, ValueError) as e:
        print(f"{args.issues}: could not read it as JSON: {e}", file=sys.stderr)
        return 1
    if isinstance(issues, dict):
        issues = [issues]
    if not isinstance(issues, list):
        print(f"{args.issues}: expected an issue object or a list of them", file=sys.stderr)
        return 1
    path = os.path.join(args.root, REPORTS)
    old = reports.load(path)
    merged, rejected = reports.merge(old, issues, names)
    for number, problems in rejected:
        print(f"#{number}: refused, {len(problems)} problem(s)")
        for p in problems:
            print(f"  - {p}")
    n_ok = len(issues) - len(rejected)
    print(f"{n_ok} report(s) ok, {len(rejected)} refused")
    if args.action == "add":
        with open(path, "w") as f:
            f.write(reports.dump(merged))
        print(f"wrote {path} ({len(merged)} report(s)); run `fc-catalog render` to update COMPAT.md")
    return 1 if rejected else 0


def cmd_build(args):
    root = args.root
    now = datetime.datetime.now(datetime.timezone.utc)
    curated = scan.load_curated(os.path.join(root, "data", "projects.yml"))
    excluded = scan.load_excluded_reasons(os.path.join(root, "data", "excluded.yml"))
    skipped = set()
    records = scan.scan(curated, set(excluded), log=lambda m: print(m, file=sys.stderr), skipped=skipped)
    old = _load(root, "catalog.json", "projects")
    if old and skipped:  # a repo that failed to fetch this time keeps its last entry instead of vanishing for a week
        have = {r["repo"].lower() for r in records}
        carried = [p for p in old if p["repo"].lower() in skipped - have]
        records = sorted(records + carried, key=lambda r: r["repo"].lower())
    new = render.catalog_json(records, now)
    new_projects = json.loads(new)["projects"]
    history = _load(root, "changes.json")
    shown = now
    if old == new_projects:  # keep the old file (and its "generated" time) so idle weeks make no commit
        new = None
        shown = _generated(_load(root, "catalog.json")) or now  # nor a README that differs only in its date
    elif old is not None:  # no previous catalog: nothing to compare with, so no "everything is new" week
        history = changes.record(history, changes.diff(old, new_projects, excluded), now)
    _write(root, records, new, shown, history or changes.record(None, {}, now))
    return 0


def cmd_render(args):
    with open(os.path.join(args.root, "catalog.json")) as f:
        data = json.load(f)
    # marks count from the scan's date, so a re-render shows what the scan saw
    _write(args.root, data["projects"], now=_generated(data), history=_load(args.root, "changes.json"))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="fc-catalog", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check", help="check steam-frame.yml files")
    p.add_argument("files", nargs="*")
    p.set_defaults(fn=cmd_check)
    for name, fn in (("build", cmd_build), ("render", cmd_render)):
        p = sub.add_parser(name)
        p.add_argument("--root", default=".")
        p.set_defaults(fn=fn)
    p = sub.add_parser("reports", help="check or add compatibility reports filed as issues")
    p.add_argument("action", choices=("check", "add"))
    p.add_argument("issues", help="JSON from `gh issue list/view --json number,body,createdAt`")
    p.add_argument("--root", default=".")
    p.set_defaults(fn=cmd_reports)
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
