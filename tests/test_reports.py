import json
import os
import pathlib
import sys
import tempfile
import unittest

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from fccatalog import cli, render, reports  # noqa: E402

CATALOG = ["AstronautCheetah/frame-tweaks", "Frametop/frametop"]
DATE = "2026-12-10T21:04:11Z"


# Issue bodies as GitHub renders the compat.yml form. Synthetic: written for these tests, not real reports.
GOOD = """\
### Project

AstronautCheetah/frame-tweaks

### SteamOS version

0.5.8

### SteamOS build

20261106.6144341

### Update channel

beta

### SteamVR version (optional)

2.19.2

### Result

broken

### One-line note

0.7.0: overlay never shows after the update, dictation still ok

### Log link (optional)

https://github.com/user-attachments/files/123456/frame-tweaks.log

### Tested

- [X] I ran this project myself on a Steam Frame with this build.
"""

PASTED = """\
### Project

https://github.com/astronautcheetah/Frame-Tweaks

### SteamOS version

```
VERSION_ID="0.5.8"
```

### SteamOS build

BUILD_ID=20261106.6144341

### Update channel

not sure

### SteamVR version (optional)

_No response_

### Result

partly (some of it fails)

### One-line note

_No response_

### Log link (optional)

_No response_

### Tested

- [x] I ran this project myself on a Steam Frame with this build.
"""

SPAM = """\
### Project

cheap-pills/best-offers

### SteamOS version

3.6.19

### SteamOS build

latest

### Update channel

stable

### SteamVR version (optional)

_No response_

### Result

amazing!!!

### One-line note

Visit www.example-pills.com or mail deals@example.com, ping @someone from 203.0.113.7

### Log link (optional)

https://example-pills.com/free

### Tested

- [ ] I ran this project myself on a Steam Frame with this build.
"""
BODIES = {"good.md": GOOD, "pasted.md": PASTED, "spam.md": SPAM}


def body(name):
    return BODIES[name]


def problems_of(text, catalog=CATALOG, issue=7, date=DATE):
    with self_raises() as cm:
        reports.parse_body(text, issue, date, catalog)
    return " | ".join(cm.exception.problems)


class self_raises:
    """assertRaises outside a TestCase, for the helper above."""
    def __enter__(self):
        return self

    def __exit__(self, kind, value, tb):
        if kind is None:
            raise AssertionError("expected ReportError, the body was accepted")
        if not issubclass(kind, reports.ReportError):
            return False
        self.exception = value
        return True


class FormTests(unittest.TestCase):
    def test_parser_knows_every_label_in_the_form(self):
        form = yaml.safe_load((pathlib.Path(ROOT) / ".github" / "ISSUE_TEMPLATE" / "compat.yml").read_text())
        labels = {b["attributes"]["label"] for b in form["body"] if b["type"] != "markdown"}
        self.assertEqual(labels, set(reports.LABELS))
        self.assertIn("compat-report", form["labels"])
        result = next(b for b in form["body"] if b.get("id") == "result")["attributes"]["options"]
        for option in result:  # every dropdown choice maps onto the manifest's vocabulary
            self.assertIn(reports.RESULT_WORDS[option.split()[0]], ("works", "partial", "broken"))


class ParseTests(unittest.TestCase):
    def test_good(self):
        r = reports.parse_body(body("good.md"), 12, DATE, CATALOG)
        self.assertEqual(r, {
            "issue": 12, "repo": "AstronautCheetah/frame-tweaks", "steamos": "0.5.8", "build": "20261106.6144341",
            "steamvr": "2.19.2", "channel": "beta", "date": "2026-12-10", "result": "broken",
            "notes": "0.7.0: overlay never shows after the update, dictation still ok",
            "log": "https://github.com/user-attachments/files/123456/frame-tweaks.log", "status": "reported"})

    def test_pasted_forms_are_cleaned(self):
        # repo as a URL in the wrong case, os-release lines pasted with quotes and a code fence, "not sure"
        r = reports.parse_body(body("pasted.md"), 13, "2026-12-01", CATALOG)
        self.assertEqual(r["repo"], "AstronautCheetah/frame-tweaks")   # the catalog's spelling
        self.assertEqual((r["steamos"], r["build"], r["result"]), ("0.5.8", "20261106.6144341", "partial"))
        for absent in ("channel", "steamvr", "notes", "log"):
            self.assertNotIn(absent, r)

    def test_spam_gets_every_problem_listed(self):
        text = problems_of(body("spam.md"))
        for needle in ("not in the catalog", "desktop SteamOS version", "not a build ID", "pick works",
                       "no links", "email", "IP address", "@mentions", "Log link", "tick the box"):
            self.assertIn(needle, text)

    def test_no_personal_data_is_kept(self):
        r = reports.parse_body(body("good.md"), 12, DATE, CATALOG)
        self.assertEqual(set(r), {"issue", "repo", "steamos", "build", "steamvr", "channel", "date", "result",
                                  "notes", "log", "status"})

    def test_junk_is_refused_not_fatal(self):
        good = body("good.md")
        cases = {
            "empty": "",
            "not text": None,
            "free prose": "hey it doesn't work on my frame pls fix",
            "only unknown headings": "### Hello\n\nworld\n",
            "huge": good + "x" * (reports.MAX_BODY + 1),
            "no tick": good.replace("- [X]", "- [ ]"),
            "repeated heading": good + "\n### Result\n\nworks\n",
            "missing build": good.replace("20261106.6144341", "_No response_"),
            "unquoted-looking version": good.replace("0.5.8", "zero point five"),
            "path traversal repo": good.replace("AstronautCheetah/frame-tweaks", "../../etc/passwd"),
            "repo with spaces": good.replace("AstronautCheetah/frame-tweaks", "Astronaut Cheetah/frame tweaks"),
            "markdown link in note": good.replace("dictation still ok", "[click](https://x.y)"),
            "html in note": good.replace("dictation still ok", '<a href="https://x.y">x</a>'),
            "MAC in note": good.replace("dictation still ok", "wifi 3c:22:fb:12:34:56 drops"),
            "multi-line note": good.replace("dictation still ok", "line one\nline two"),
            "long note": good.replace("dictation still ok", "y" * 300),
            "javascript log": good.replace("https://github.com/user-attachments/files/123456/frame-tweaks.log",
                                           "javascript:alert(1)"),
            "log on another host": good.replace("https://github.com/", "https://github.com.evil.io/"),
            "log escaping markdown": good.replace("frame-tweaks.log", "a.log)](https://evil.io"),
            "log dot-dot": good.replace("files/123456", "files/../../evil"),
            "bad channel": good.replace("\nbeta\n", "\nnightly\n"),
            "bad steamvr": good.replace("2.19.2", "the newest"),
        }
        for name, text in cases.items():
            with self.subTest(name):
                with self.assertRaises(reports.ReportError):
                    reports.parse_body(text, 9, DATE, CATALOG)

    def test_bad_issue_metadata(self):
        for issue, date in ((0, DATE), ("12", DATE), (True, DATE), (12, "yesterday"), (12, "2026-13-45"), (12, None)):
            with self.subTest(issue=issue, date=date):
                with self.assertRaises(reports.ReportError):
                    reports.parse_body(body("good.md"), issue, date, CATALOG)

    def test_one_message_per_field(self):
        text = problems_of(body("good.md").replace("20261106.6144341", "_No response_"))
        self.assertEqual(text.count("SteamOS build"), 1)

    def test_catalog_check_can_be_skipped(self):
        r = reports.parse_body(body("good.md").replace("AstronautCheetah", "someone-new"), 3, DATE, None)
        self.assertEqual(r["repo"], "someone-new/frame-tweaks")


class MergeAndRenderTests(unittest.TestCase):
    def issues(self):
        return [{"number": 12, "body": body("good.md"), "createdAt": DATE},
                {"number": 13, "body": body("pasted.md"), "createdAt": "2026-12-01T10:00:00Z"},
                {"number": 14, "body": body("spam.md"), "createdAt": DATE},
                "not an issue"]

    def test_merge_keeps_good_refuses_bad(self):
        merged, rejected = reports.merge([], self.issues(), CATALOG)
        self.assertEqual(sorted(r["issue"] for r in merged), [12, 13])
        self.assertEqual([n for n, _ in rejected], [14, None])

    def test_edit_after_confirm_drops_the_confirmation(self):
        merged, _ = reports.merge([], self.issues()[:1], CATALOG)
        merged[0]["status"] = "confirmed"
        edited = {"number": 12, "body": body("good.md").replace("\nbroken\n", "\nworks\n"), "createdAt": DATE}
        again, _ = reports.merge(merged, [edited], CATALOG)
        self.assertEqual(len(again), 1)
        # edited after a maintainer confirmed it: the new text stands, but only as "reported" (Citron's hole)
        self.assertEqual((again[0]["result"], again[0]["status"]), ("works", "reported"))
        same, _ = reports.merge(merged, self.issues()[:1], CATALOG)
        self.assertEqual(same[0]["status"], "confirmed")                # an unchanged re-read keeps it

    def test_render_marks_reports(self):
        merged, _ = reports.merge([], self.issues(), CATALOG)
        records = [{"repo": "AstronautCheetah/frame-tweaks", "url": "https://github.com/AstronautCheetah/frame-tweaks",
                    "tested": [{"steamos": "0.5.8", "build": "20261106.6144341", "channel": "beta",
                                "date": "2026-11-20", "result": "works", "notes": "maintainer: ok"}]}]
        out = render.compat(records, reports=merged)
        group = out.split("## SteamOS 0.5.8, build 20261106.6144341 (beta)")[1].split("##")[0]
        self.assertIn("| manifest |", group)                        # the maintainer's record and the report share a heading
        self.assertIn("[#12](https://github.com/frame-commons/catalog/issues/12) *reported*", group)
        self.assertIn("**broken**", group)
        self.assertIn("([log](https://github.com/user-attachments/files/123456/frame-tweaks.log))", group)
        self.assertIn("## SteamOS 0.5.8, build 20261106.6144341\n", out)   # #13 had no channel
        self.assertNotIn("pills", out)

    def test_render_without_reports_is_unchanged_in_shape(self):
        self.assertIn("No test records yet.", render.compat([], reports=[]))


class CliTests(unittest.TestCase):
    def test_reports_add_and_render(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "data").mkdir()
            projects = [{"repo": r, "url": f"https://github.com/{r}", "provides": ["tooling"]} for r in CATALOG]
            (pathlib.Path(d) / "catalog.json").write_text(json.dumps({"projects": projects}))
            (pathlib.Path(d) / "README.md").write_text(f"x\n{render.START}\n{render.END}\n")
            issues = pathlib.Path(d) / "issues.json"
            issues.write_text(json.dumps([{"number": 12, "body": body("good.md"), "createdAt": DATE},
                                          {"number": 14, "body": body("spam.md"), "createdAt": DATE}]))
            self.assertEqual(cli.main(["reports", "check", str(issues), "--root", d]), 1)
            self.assertFalse((pathlib.Path(d) / "data" / "compat-reports.json").exists())   # check writes nothing
            self.assertEqual(cli.main(["reports", "add", str(issues), "--root", d]), 1)       # 1: one was refused
            saved = json.loads((pathlib.Path(d) / "data" / "compat-reports.json").read_text())
            self.assertEqual([r["issue"] for r in saved["reports"]], [12])
            self.assertEqual(cli.main(["render", "--root", d]), 0)
            self.assertIn("*reported*", (pathlib.Path(d) / "COMPAT.md").read_text())
            issues.write_text("{not json")
            self.assertEqual(cli.main(["reports", "add", str(issues), "--root", d]), 1)

    def test_shipped_reports_file_is_valid(self):
        data = json.loads((pathlib.Path(ROOT) / "data" / "compat-reports.json").read_text())
        self.assertEqual(data["license"], "CC0-1.0")
        self.assertIsInstance(data["reports"], list)


if __name__ == "__main__":
    unittest.main()
