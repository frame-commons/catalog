"""fc-catalog: check a steam-frame.yml, or rebuild the catalog.

  fc-catalog check [FILE ...]          check manifests (default ./steam-frame.yml); exit 1 on problems
  fc-catalog build [--root DIR]        scan GitHub, write catalog.json, README tables, COMPAT.md, PROBLEMS.md
  fc-catalog render [--root DIR]       rewrite the README tables, COMPAT.md, PROBLEMS.md from catalog.json only
  fc-catalog reports add ISSUES.json   check issue reports (`gh issue list -l compat-report --json number,body,createdAt`)
                                       and add the good ones to data/compat-reports.json; exit 1 if any were refused
  fc-catalog reports check ISSUES.json the same checks, writes nothing
"""

import argparse
import datetime
import json
import os
import sys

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


def _write(root, records, catalog_text=None, now=None):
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
    curated = scan.load_curated(os.path.join(root, "data", "projects.yml"))
    excluded = scan.load_excluded(os.path.join(root, "data", "excluded.yml"))
    records = scan.scan(curated, excluded, log=lambda m: print(m, file=sys.stderr))
    new = render.catalog_json(records)
    try:  # keep the old file (and its "generated" time) when nothing changed, so idle weeks make no commit
        with open(os.path.join(root, "catalog.json")) as f:
            if json.load(f)["projects"] == json.loads(new)["projects"]:
                new = None
    except (OSError, ValueError, KeyError):
        pass
    _write(root, records, new)
    return 0


def cmd_render(args):
    with open(os.path.join(args.root, "catalog.json")) as f:
        data = json.load(f)
    # marks count from the scan's date, so a re-render shows what the scan saw
    now = None
    if data.get("generated"):
        now = datetime.datetime.strptime(data["generated"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    _write(args.root, data["projects"], now=now)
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
