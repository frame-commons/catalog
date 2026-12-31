import datetime
import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fccatalog import changes, cli, render, scan  # noqa: E402
from fccatalog import manifest as mf  # noqa: E402

FULL = """
manifest: 0
provides: [hands, camera]
implements: [openxr:XR_EXT_hand_tracking, shm:fh_hands@1]
runs_on: headset
install: https://example.org/install.md
tested:
  - { steamos: "0.4.5", build: "20261007", steamvr: "2.18.2", channel: beta, date: 2026-10-20, result: works }
  - { steamos: "0.4.6", date: 2026-10-30, result: broken, notes: "camera ring empty" }
"""


class ManifestTests(unittest.TestCase):
    def test_full(self):
        m = mf.parse(FULL)
        self.assertEqual(m["provides"], ["hands", "camera"])
        self.assertEqual(m["implements"], ["openxr:XR_EXT_hand_tracking", "shm:fh_hands@1"])
        self.assertEqual(m["tested"][0]["date"], "2026-10-20")
        self.assertEqual(m["tested"][1]["notes"], "camera ring empty")

    def test_minimal(self):
        m = mf.parse("provides: voice\n")
        self.assertEqual(m, {"manifest": 0, "provides": ["voice"], "implements": [], "runs_on": None,
                             "install": None, "tested": [], "touches": None, "separate_project": False})

    def test_separate_project(self):
        self.assertTrue(mf.parse("provides: [eyes]\nseparate_project: true\n")["separate_project"])
        with self.assertRaises(mf.ManifestError):
            mf.parse("provides: [eyes]\nseparate_project: yes please\n")

    def test_touches(self):
        self.assertEqual(mf.parse("provides: voice\ntouches: [mic, autostart, mic]\n")["touches"],
                         ["autostart", "mic"])                       # vocabulary order, no duplicates
        self.assertEqual(mf.parse("provides: voice\ntouches: []\n")["touches"], [])  # home folder only
        self.assertEqual(mf.parse("provides: voice\ntouches: root\n")["touches"], ["root"])
        with self.assertRaises(mf.ManifestError) as cm:
            mf.parse("provides: voice\ntouches: [root, everything]\n")
        self.assertIn("everything", cm.exception.problems[0])
        with self.assertRaises(mf.ManifestError):
            mf.parse("provides: voice\ntouches: {root: yes}\n")

    def test_every_problem_is_reported(self):
        with self.assertRaises(mf.ManifestError) as cm:
            mf.parse("provides: [hands, telepathy]\nruns_on: cloud\n"
                     "tested:\n  - { steamos: 0.4, date: yesterday, result: fine }\n")
        text = " | ".join(cm.exception.problems)
        for needle in ("telepathy", "runs_on", "quote it", "YYYY-MM-DD", "result"):
            self.assertIn(needle, text)

    def test_provides_required(self):
        with self.assertRaises(mf.ManifestError):
            mf.parse("runs_on: pc\n")

    def test_not_a_mapping(self):
        with self.assertRaises(mf.ManifestError):
            mf.parse("- hands\n")

    def test_bad_yaml(self):
        with self.assertRaises(mf.ManifestError):
            mf.parse("provides: [hands\n")

    def test_bad_implements(self):
        with self.assertRaises(mf.ManifestError):
            mf.parse("provides: [hands]\nimplements: [XR_EXT_hand_tracking]\n")

    def test_hostile_files_are_rejected_not_fatal(self):
        bomb = "a: &a [x,x,x,x,x,x,x,x,x]\nb: &b [*a,*a,*a,*a,*a,*a,*a,*a,*a]\nprovides: [*b]\n"
        cases = {
            "alias bomb": bomb,
            "deep nesting": "provides: " + "[" * 200 + "]" * 200 + "\n",
            "bad date": "provides: [hands]\ntested:\n  - {steamos: \"0.4\", date: 2026-13-45, result: works}\n",
            "python tag": "provides: !!python/object/apply:os.system [echo hi]\n",
            "huge": "provides: [hands]\n# " + "x" * (mf.MAX_BYTES + 10) + "\n",
            "long notes": "provides: [hands]\ntested:\n  - {steamos: \"0.4\", date: 2026-10-01, result: works, notes: " + "y" * 300 + "}\n",
            "manifest false": "manifest: false\nprovides: [hands]\n",
        }
        for name, text in cases.items():
            with self.subTest(name):
                with self.assertRaises(mf.ManifestError):
                    mf.parse(text)

    def test_future_version_rejected(self):
        with self.assertRaises(mf.ManifestError):
            mf.parse("manifest: 1\nprovides: [hands]\n")


def repo(name, stars=1, fork=False, desc="d", lic="MIT"):
    return {"full_name": name, "html_url": f"https://github.com/{name}", "description": desc,
            "license": {"spdx_id": lic} if lic else None, "stargazers_count": stars,
            "pushed_at": "2026-10-30T00:00:00Z", "archived": False, "fork": fork, "default_branch": "main"}


class FakeGitHub:
    def __init__(self, topic, extra, manifests):
        self._topic, self._extra, self._manifests = topic, extra, manifests

    def topic(self, _):
        return self._topic

    def repo(self, name):
        return self._extra.get(name)

    def raw(self, name, branch, path):
        return self._manifests.get(name)


class ScanTests(unittest.TestCase):
    def run_scan(self):
        gh = FakeGitHub(
            topic=[repo("a/hands", 50), repo("b/fork", fork=True), repo("c/unsorted", 3), repo("d/badman")],
            extra={"e/curated": repo("e/curated", 9)},
            manifests={"a/hands": FULL, "d/badman": "provides: [nope]\n"},
        )
        curated = {"e/curated": {"repo": "e/curated", "provides": ["voice"], "note": "N",
                                 "touches": ["mic", "bogus"]},
                   "c/unsorted": {"repo": "c/unsorted", "provides": ["hands", "eyes"],
                                  "touches": [], "touches_read": "2026-12-17"},
                   "d/badman": {"repo": "d/badman", "provides": ["input"]},
                   "gone/repo": {"repo": "gone/repo", "provides": ["game"]}}
        return {r["repo"]: r for r in scan.scan(curated, set(), gh=gh, log=lambda m: None)}

    def test_merge_rules(self):
        recs = self.run_scan()
        self.assertNotIn("b/fork", recs)            # uncurated forks are skipped
        self.assertNotIn("gone/repo", recs)         # deleted repos drop out
        self.assertEqual(recs["a/hands"]["source"], "manifest")
        self.assertEqual(recs["e/curated"]["source"], "curated")
        self.assertEqual(recs["e/curated"]["note"], "N")
        self.assertEqual(recs["c/unsorted"]["source"], "curated")
        self.assertEqual(recs["c/unsorted"]["touches"], [])
        self.assertEqual(recs["c/unsorted"]["touches_from"], "catalog 2026-12-17")
        self.assertIsNone(recs["e/curated"]["touches"])           # a bad curated term drops the entry
        self.assertIsNone(recs["a/hands"]["touches"])
        self.assertEqual(recs["d/badman"]["source"], "curated")  # a broken manifest falls back
        self.assertTrue(recs["d/badman"]["manifest_error"])

    def test_render(self):
        records = sorted(self.run_scan().values(), key=lambda r: r["repo"])
        tables = render.tables(records)
        self.assertIn("### Hands (2)", tables)                     # a/hands and c/unsorted both fit
        self.assertEqual(tables.count("[c/unsorted]("), 2)          # one row, plus its name under Eyes
        self.assertIn("Also here: [c/unsorted](#hands-2)", tables)
        self.assertIn("home only", tables)
        self.assertNotIn("### Not sorted yet", tables)
        compat = render.compat(records)
        self.assertLess(compat.index("SteamOS 0.4.6"), compat.index("SteamOS 0.4.5"))  # newest first
        self.assertIn("**broken**", compat)
        self.assertIn("d/badman", render.problems(records))
        data = json.loads(render.catalog_json(records))
        self.assertEqual(len(data["projects"]), 4)
        self.assertIn("touches", data["projects"][0])
        self.assertNotIn("manifest_error", data["projects"][0])

    def test_outside_text_cannot_break_the_readme(self):
        rec = {"repo": "x/y", "url": "https://github.com/x/y", "description": f"evil {render.END} | <b>", "stars": 1,
               "provides": ["hands"], "license": "other"}
        out = render.splice_readme(f"top\n{render.START}\n{render.END}\nbottom\n", [rec])
        self.assertEqual(out.count(render.END), 1)
        self.assertIn("other (see repo)", out)

    def test_one_failing_repo_does_not_stop_the_scan(self):
        class Flaky(FakeGitHub):
            def raw(self, name, branch, path):
                if name == "a/hands":
                    raise OSError("HTTP 451")
                return None
        gh = Flaky(topic=[repo("a/hands"), repo("c/ok")], extra={}, manifests={})
        recs = scan.scan({}, set(), gh=gh, log=lambda m: None)
        self.assertEqual([r["repo"] for r in recs], ["c/ok"])

    def test_noassertion_is_other_not_none(self):
        self.assertEqual(scan._meta(repo("a/b", lic="NOASSERTION"))["license"], "other")

    def test_splice_keeps_the_rest(self):
        out = render.splice_readme(f"top\n{render.START}\nold\n{render.END}\nbottom\n", [])
        self.assertTrue(out.startswith("top\n") and out.endswith("bottom\n"))
        self.assertNotIn("old", out)


FIXTURE = json.loads(r'''{
 "_comment": "Trimmed GitHub REST API responses (real field names and shapes, invented repos). search: what /search/repositories returns for topic:steam-frame, where forks carry no parent or source. repos: what /repos/{owner}/{repo} returns, which does. manifests: each repo's steam-frame.yml on its default branch.",
 "search": {
  "total_count": 4,
  "incomplete_results": false,
  "items": [
   {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "description": "Eye tracking over OSC",
    "fork": false, "archived": false, "pushed_at": "2026-11-20T10:00:00Z", "stargazers_count": 75,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main", "topics": ["steam-frame"]},
   {"id": 2, "full_name": "fan/eyeosc", "html_url": "https://github.com/fan/eyeosc", "description": "eyeosc with face",
    "fork": true, "archived": false, "pushed_at": "2026-08-01T10:00:00Z", "stargazers_count": 134,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main", "topics": ["steam-frame"]},
   {"id": 3, "full_name": "solo/eyeosc-plus", "html_url": "https://github.com/solo/eyeosc-plus", "description": "Its own project now",
    "fork": true, "archived": false, "pushed_at": "2026-11-30T10:00:00Z", "stargazers_count": 20,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main", "topics": ["steam-frame"]},
   {"id": 4, "full_name": "old/frame-tool", "html_url": "https://github.com/old/frame-tool", "description": "Retired",
    "fork": false, "archived": true, "pushed_at": "2026-11-29T10:00:00Z", "stargazers_count": 3,
    "license": null, "default_branch": "master", "topics": ["steam-frame"]}
  ]
 },
 "repos": {
  "fan/eyeosc": {"id": 2, "full_name": "fan/eyeosc", "html_url": "https://github.com/fan/eyeosc", "description": "eyeosc with face",
    "fork": true, "archived": false, "pushed_at": "2026-08-01T10:00:00Z", "stargazers_count": 134,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main",
    "parent": {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "fork": false},
    "source": {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "fork": false}},
  "solo/eyeosc-plus": {"id": 3, "full_name": "solo/eyeosc-plus", "html_url": "https://github.com/solo/eyeosc-plus", "description": "Its own project now",
    "fork": true, "archived": false, "pushed_at": "2026-11-30T10:00:00Z", "stargazers_count": 20,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main",
    "parent": {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "fork": false},
    "source": {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "fork": false}},
  "fan2/eyeosc": {"id": 5, "full_name": "fan2/eyeosc", "html_url": "https://github.com/fan2/eyeosc", "description": "A fork of the fork",
    "fork": true, "archived": false, "pushed_at": "2025-10-01T10:00:00Z", "stargazers_count": 1,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main",
    "parent": {"id": 2, "full_name": "fan/eyeosc", "html_url": "https://github.com/fan/eyeosc", "fork": true},
    "source": {"id": 1, "full_name": "orig/eyeosc", "html_url": "https://github.com/orig/eyeosc", "fork": false}},
  "lone/fork": {"id": 6, "full_name": "lone/fork", "html_url": "https://github.com/lone/fork", "description": "Fork of something unlisted",
    "fork": true, "archived": false, "pushed_at": "2026-11-01T10:00:00Z", "stargazers_count": 2,
    "license": {"key": "mit", "spdx_id": "MIT"}, "default_branch": "main",
    "parent": {"id": 7, "full_name": "elsewhere/upstream", "html_url": "https://github.com/elsewhere/upstream", "fork": false},
    "source": {"id": 7, "full_name": "elsewhere/upstream", "html_url": "https://github.com/elsewhere/upstream", "fork": false}}
 },
 "manifests": {
  "orig/eyeosc": "manifest: 0\nprovides: [eyes]\n",
  "solo/eyeosc-plus": "manifest: 0\nprovides: [eyes]\nseparate_project: true\n"
 },
 "curated": [
  {"repo": "fan/eyeosc", "provides": ["eyes", "face"]},
  {"repo": "fan2/eyeosc", "provides": ["eyes"]},
  {"repo": "lone/fork", "provides": ["eyes"]},
  {"repo": "solo/eyeosc-plus", "provides": ["eyes"]}
 ]
}''')
NOW = datetime.datetime(2026, 12, 4, 12, 0, tzinfo=datetime.timezone.utc)


class FixtureGitHub:
    """Serves FIXTURE and counts /repos calls (the rate-limited ones)."""
    def __init__(self):
        self.repo_calls = []

    def topic(self, _):
        return FIXTURE["search"]["items"]

    def repo(self, name):
        self.repo_calls.append(name)
        return FIXTURE["repos"].get(name)

    def raw(self, name, branch, path):
        return FIXTURE["manifests"].get(name)


def fixture_scan():
    gh = FixtureGitHub()
    curated = {e["repo"].lower(): e for e in FIXTURE["curated"]}
    return gh, scan.scan(curated, set(), gh=gh, log=lambda m: None)


class MaintainedTests(unittest.TestCase):
    def mark(self, pushed, archived=False):
        return render.maintained({"pushed_at": pushed, "archived": archived}, NOW)

    def test_thresholds(self):
        day = lambda n: (NOW.date() - datetime.timedelta(days=n)).isoformat()
        self.assertEqual(self.mark(day(0)), "active")
        self.assertEqual(self.mark(day(render.ACTIVE_DAYS)), "active")
        self.assertEqual(self.mark(day(render.ACTIVE_DAYS + 1)), "quiet")
        self.assertEqual(self.mark(day(render.QUIET_DAYS)), "quiet")
        self.assertEqual(self.mark(day(render.QUIET_DAYS + 1)), "dormant")

    def test_archived_wins_and_missing_is_none(self):
        self.assertEqual(self.mark("2026-12-01", archived=True), "archived")
        self.assertIsNone(self.mark(""))
        self.assertIsNone(self.mark(None))
        self.assertIsNone(self.mark("not a date"))


class ForkTests(unittest.TestCase):
    def test_scan_fetches_parents_only_for_search_hit_forks(self):
        gh, recs = fixture_scan()
        by = {r["repo"]: r for r in recs}
        self.assertEqual(set(by), {"orig/eyeosc", "fan/eyeosc", "fan2/eyeosc", "lone/fork",
                                   "solo/eyeosc-plus", "old/frame-tool"})
        # curated repos outside the search cost one call each (as before); the two forks that came
        # from the search cost one more each, for their parent; nothing else is fetched
        self.assertEqual(sorted(gh.repo_calls), ["fan/eyeosc", "fan2/eyeosc", "lone/fork", "solo/eyeosc-plus"])
        self.assertEqual(by["fan/eyeosc"]["fork_of"], "orig/eyeosc")
        self.assertEqual(by["fan2/eyeosc"]["fork_of"], "fan/eyeosc")
        self.assertEqual(by["fan2/eyeosc"]["fork_source"], "orig/eyeosc")
        self.assertTrue(by["solo/eyeosc-plus"]["separate_project"])
        self.assertIsNone(by["orig/eyeosc"]["fork_of"])

    def test_heads(self):
        _, recs = fixture_scan()
        heads = render.fork_heads(recs)
        self.assertEqual(heads["fan/eyeosc"], "orig/eyeosc")
        self.assertEqual(heads["fan2/eyeosc"], "orig/eyeosc")   # a fork of a fork goes to the top
        self.assertIsNone(heads["solo/eyeosc-plus"])             # its manifest says separate project
        self.assertIsNone(heads["lone/fork"])                    # its parent is not listed
        self.assertIsNone(heads["orig/eyeosc"])

    def test_fork_cycle_does_not_hang(self):
        a = {"repo": "a/x", "fork": True, "fork_of": "b/x"}
        b = {"repo": "b/x", "fork": True, "fork_of": "a/x"}
        render.fork_heads([a, b])

    def test_tables(self):
        _, recs = fixture_scan()
        lines = render.tables(recs, NOW).splitlines()
        eyes = lines[lines.index("### Eyes (5)") + 4:]
        eyes = eyes[: eyes.index("")]
        names = [l.split(" | ")[0] for l in eyes]
        # the fork with more stars still sits under its project, in star order beneath it
        self.assertTrue(names[0].startswith("| [orig/eyeosc]"))
        self.assertTrue(names[1].startswith("| &emsp;↳ fork: [fan/eyeosc]"))
        self.assertTrue(names[2].startswith("| &emsp;↳ fork of fan/eyeosc: [fan2/eyeosc]"))
        self.assertEqual(sum(n.startswith("| [solo/eyeosc-plus]") for n in names), 1)   # own row
        self.assertNotIn("fork of", [n for n in names if "solo/" in n][0])
        self.assertIn("(fork of [elsewhere/upstream](https://github.com/elsewhere/upstream))",
                      [n for n in names if "lone/" in n][0])
        # one row per project: Face only names the fork, which has its row under Eyes
        self.assertEqual(lines[lines.index("### Face (1)") + 2], "Also here: [fan/eyeosc](#eyes-5)")
        text = "\n".join(lines)
        self.assertIn("| active · 2026-11-20 |", text)
        self.assertIn("| quiet · 2026-08-01 |", text)
        self.assertIn("| dormant · 2025-10-01 |", text)
        self.assertIn("| archived · 2026-11-29 |", text)
        self.assertIn("3 active, 1 quiet, 1 dormant, 1 archived as of 2026-12-04", lines[-1])

    def test_living_fork_leads_an_archived_original(self):
        def rec(name, stars, archived=False, of=None):
            return {"repo": name, "url": f"https://github.com/{name}", "description": "d", "stars": stars,
                    "license": "MIT", "pushed_at": "2026-11-20", "archived": archived, "provides": ["eyes"],
                    "source": "curated", "fork": of is not None, "fork_of": of, "fork_source": of}
        recs = [rec("orig/x", 76, archived=True), rec("live/x", 60, of="orig/x"), rec("small/x", 2, of="orig/x"),
                rec("dead/x", 90, archived=True, of="orig/x")]
        self.assertEqual(render.fork_heads(recs),
                         {"orig/x": "live/x", "live/x": None, "small/x": "live/x", "dead/x": "live/x"})
        lines = render.tables(recs, NOW).splitlines()
        names = [l.split(" | ")[0] for l in lines if l.startswith("| ") and "github.com" in l]
        self.assertTrue(names[0].startswith("| [live/x]"))
        self.assertEqual([n.split("[")[0] for n in names[1:]],
                         ["| &emsp;↳ fork of orig/x: ", "| &emsp;↳ original: ", "| &emsp;↳ fork of orig/x: "])
        # nothing living to take over: the archived original keeps its row
        self.assertEqual(render.fork_heads([recs[0], recs[3]]), {"orig/x": None, "dead/x": "orig/x"})

    def test_catalog_json_only_adds_keys(self):
        _, recs = fixture_scan()
        projects = {p["repo"]: p for p in json.loads(render.catalog_json(recs, NOW))["projects"]}
        old_keys = {"repo", "url", "description", "note", "license", "stars", "pushed_at", "archived",
                    "provides", "implements", "runs_on", "install", "tested", "source"}
        for p in projects.values():
            self.assertLessEqual(old_keys, set(p))
        self.assertEqual(projects["fan2/eyeosc"]["listed_under"], "orig/eyeosc")
        self.assertIsNone(projects["solo/eyeosc-plus"]["listed_under"])
        self.assertEqual(projects["fan/eyeosc"]["maintained"], "quiet")
        self.assertEqual(projects["old/frame-tool"]["maintained"], "archived")
        self.assertEqual(projects["fan/eyeosc"]["fork_of"], "orig/eyeosc")


class CliTests(unittest.TestCase):
    def test_render_reads_an_old_catalog(self):
        # a catalog.json written before the new keys: render still works, marks count from "generated"
        with tempfile.TemporaryDirectory() as d:
            old = {"generated": "2026-11-09T16:27:48Z", "projects": [
                {"repo": "x/y", "url": "https://github.com/x/y", "description": "d", "stars": 1, "license": "MIT",
                 "pushed_at": "2026-10-01", "archived": False, "provides": ["eyes"], "tested": [], "source": "curated"}]}
            pathlib.Path(d, "catalog.json").write_text(json.dumps(old))
            pathlib.Path(d, "README.md").write_text(f"{render.START}\n{render.END}\n")
            self.assertEqual(cli.main(["render", "--root", d]), 0)
            self.assertIn("| active · 2026-10-01 |", pathlib.Path(d, "README.md").read_text())

    def test_check_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good, bad = os.path.join(d, "good.yml"), os.path.join(d, "bad.yml")
            pathlib.Path(good).write_text(FULL)
            pathlib.Path(bad).write_text("provides: []\n")
            self.assertEqual(cli.main(["check", good]), 0)
            self.assertEqual(cli.main(["check", bad]), 1)
            self.assertEqual(cli.main(["check", os.path.join(d, "missing.yml")]), 1)

    def test_repo_seed_list_is_valid(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for key, e in scan.load_curated(os.path.join(root, "data", "projects.yml")).items():
            self.assertTrue(e.get("provides"), key)
            self.assertFalse(set(e["provides"]) - set(mf.VOCABULARY), key)


FIXTURES = pathlib.Path(__file__).parent  # catalog-old.json / catalog-new.json: an invented pair, no real repos
ATOM = "{http://www.w3.org/2005/Atom}"


def fixture(name):
    return json.loads((FIXTURES / name).read_text())["projects"]


class ChangesTests(unittest.TestCase):
    NOW = datetime.datetime(2026, 12, 1, 6, 17, tzinfo=datetime.timezone.utc)

    def found(self):
        return changes.diff(fixture("catalog-old.json"), fixture("catalog-new.json"), {"f/excluded": "a list"})

    def test_fixture_pair_gives_the_expected_facts(self):
        kinds = {k: [f["kind"] for f in facts] for k, (_, facts) in self.found().items()}
        self.assertEqual(kinds, {
            "b/stars": ["stars"], "c/moves": ["sections"], "d/manifest": ["sections", "manifest"],
            "e/archive": ["archived"], "f/excluded": ["removed"], "g/gone": ["removed"],
            "h/flaky": ["removed"], "n/new": ["added"],
        })  # a/stays is unchanged and i/small moved by fewer than STAR_JUMP stars
        f = self.found()
        self.assertEqual(f["f/excluded"][1][0], {"kind": "removed", "reason": "excluded", "why": "a list"})
        self.assertEqual(f["g/gone"][1][0]["reason"], "gone")
        self.assertEqual(f["c/moves"][1][0], {"kind": "sections", "from": ["Not sorted yet"], "to": ["Voice"]})
        self.assertTrue(f["n/new"][1][0]["manifest"])

    def test_star_news_is_relative_to_size(self):
        old = [{"repo": "w/big", "stars": 1853}, {"repo": "w/mid", "stars": 236}]
        new = [{"repo": "w/big", "stars": 1903}, {"repo": "w/mid", "stars": 311}]
        found = changes.diff(old, new)
        self.assertEqual(list(found), ["w/mid"])
        self.assertEqual(changes.entry_title({"repo": "w/mid", "facts": found["w/mid"][1]}), "w/mid: +75 stars")

    def test_builds_in_one_week_fold_together(self):
        h = changes.record(None, self.found(), self.NOW)
        self.assertEqual([w["week"] for w in h["weeks"]], ["2026-W49"])
        later = self.NOW + datetime.timedelta(days=2)
        new = fixture("catalog-new.json")
        newer = [dict(p, stars=p["stars"] + 15) if p["repo"] == "b/stars" else p for p in new]
        h = changes.record(h, changes.diff(new, newer), later)
        b = next(e for e in h["weeks"][0]["entries"] if e["repo"] == "b/stars")
        self.assertEqual(b["facts"], [{"kind": "stars", "from": 3, "to": 35}])
        self.assertEqual(b["updated"], "2026-12-03T06:17:00Z")
        back = [dict(p, stars=3) if p["repo"] == "b/stars" else p for p in newer]
        h = changes.record(h, changes.diff(newer, back), later)  # back where the week began: no news
        self.assertNotIn("b/stars", [e["repo"] for e in h["weeks"][0]["entries"]])

    def test_only_twelve_weeks_kept(self):
        h = None
        for i in range(15):
            h = changes.record(h, self.found(), self.NOW + datetime.timedelta(weeks=i))
        self.assertEqual(len(h["weeks"]), changes.KEEP_WEEKS)
        self.assertEqual(h["weeks"][0]["week"], "2027-W10")  # newest first (2026 has 53 ISO weeks)

    def test_markdown_and_feed(self):
        h = changes.record(None, self.found(), self.NOW)
        md = changes.markdown(h)
        self.assertIn("## Week of 2026-11-30 (2026-W49)", md)
        self.assertIn("### New (1)", md)
        self.assertIn("&lt;passthrough&gt;", md)
        self.assertIn("excluded (a list)", md)
        root = ET.fromstring(changes.atom(h))
        self.assertEqual(root.tag, ATOM + "feed")
        ids = [e.find(ATOM + "id").text for e in root.findall(ATOM + "entry")]
        self.assertEqual(len(ids), 8)
        self.assertEqual(len(set(ids)), 8)
        self.assertIn(changes.TAG + "/2026-W49/n/new", ids)
        self.assertEqual(root.find(ATOM + "updated").text, "2026-12-01T06:17:00Z")
        self.assertEqual(changes.atom(h), changes.atom(json.loads(changes.to_json(h))))  # stable across a reload

    def test_empty_history_still_renders(self):
        self.assertIn("Nothing recorded yet", changes.markdown(None))
        self.assertEqual(ET.fromstring(changes.atom(None)).findall(ATOM + "entry"), [])


class BuildTests(unittest.TestCase):
    def build(self, d):
        new = fixture("catalog-new.json")

        def fake_scan(curated, excluded, log=None, skipped=None, **_):
            skipped.add("h/flaky")  # its fetch failed this week
            return [dict(p) for p in new]
        with mock.patch.object(scan, "scan", fake_scan):
            self.assertEqual(cli.main(["build", "--root", d]), 0)

    def test_build_on_a_fixture_writes_the_changes(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "data"))
            pathlib.Path(d, "data", "projects.yml").write_text("[]\n")
            pathlib.Path(d, "data", "excluded.yml").write_text('- {repo: f/excluded, why: "a list"}\n')
            pathlib.Path(d, "README.md").write_text(f"top\n{render.START}\n{render.END}\n")
            (pathlib.Path(d) / "catalog.json").write_text((FIXTURES / "catalog-old.json").read_text())
            self.build(d)
            md = pathlib.Path(d, "CHANGES.md").read_text()
            self.assertIn("[n/new](https://github.com/n/new)", md)
            self.assertIn("excluded (a list)", md)
            self.assertNotIn("h/flaky", md)  # a failed fetch is not a departure
            self.assertIn("h/flaky", pathlib.Path(d, "catalog.json").read_text())
            entries = ET.parse(os.path.join(d, "changes.xml")).getroot().findall(ATOM + "entry")
            self.assertEqual(len(entries), 7)
            first = [pathlib.Path(d, n).read_text() for n in ("CHANGES.md", "changes.xml", "changes.json")]
            self.build(d)  # same scan again: nothing new, nothing rewritten differently
            self.assertEqual(first, [pathlib.Path(d, n).read_text() for n in ("CHANGES.md", "changes.xml", "changes.json")])

    def test_first_build_records_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "data"))
            pathlib.Path(d, "data", "projects.yml").write_text("[]\n")
            pathlib.Path(d, "README.md").write_text(f"top\n{render.START}\n{render.END}\n")
            self.build(d)
            self.assertEqual(json.loads(pathlib.Path(d, "changes.json").read_text())["weeks"], [])
            self.assertIn("Nothing recorded yet", pathlib.Path(d, "CHANGES.md").read_text())


if __name__ == "__main__":
    unittest.main()
