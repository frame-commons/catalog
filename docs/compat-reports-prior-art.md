# Compatibility reports: prior art and the plan

Version 0, 2026-12-11. How other projects collect "does X work on Y" reports from strangers, what goes wrong
for them, and how this catalog's [compatibility form](../.github/ISSUE_TEMPLATE/compat.yml) uses that. Sources
are linked; a few pages could not be read directly and are marked.

## How others do it

**ProtonDB** (Proton on Linux and Steam Deck). Reporting needs a Steam sign-in and, per
[secondary sources from 2021](https://simpler-website.pages.dev/html/2021/1/protondb/), Steam's system
information pasted into the profile. Only games you own can be reported
([protondb-data#41](https://github.com/bdefore/protondb-data/issues/41)). A contributor's newer report on a
game supersedes their older ones ([#17](https://github.com/bdefore/protondb-data/issues/17)). The summary API
returns an all-time tier, a *trending* tier, the best tier seen and a confidence level
([example](https://www.protondb.com/api/v1/reports/summaries/1238810.json)); the formulas are not published.
Problems: the all-time medal stays Gold through months of broken reports
([thread](https://lemmy.world/post/28926619)); there is no self-delete or flagging, only deletion by a
moderator on request ([#17](https://github.com/bdefore/protondb-data/issues/17),
[#37](https://github.com/bdefore/protondb-data/issues/37)).

**AreWeAntiCheatYet** (anti-cheat on Linux). Two GitHub issue forms; every status change needs a *proof*
link to a reputable source, reproducible by anyone
([templates](https://github.com/AreWeAntiCheatYet/AreWeAntiCheatYet/tree/master/.github/ISSUE_TEMPLATE),
[policy](https://github.com/Starz0r/AreWeAntiCheatYet/issues/15#issuecomment-1140423344)). Maintainers edit one
`games.json`, each entry with a dated history of changes and a reference per change; CI validates the file.
The cost is a review backlog (138 open issues and PRs as of 2026-12-11).

**WineHQ AppDB.** Test results with OS, Wine version (from a list of recent releases), installs / runs /
workaround, a rating from Platinum to Garbage ([definitions](https://wiki.winehq.org/AppDB_Rating_Definitions)),
and what works / doesn't. Each application's maintainer approves results; results are rejected for too little
detail or a rating that doesn't match the definitions
([guidelines](https://wiki.winehq.org/AppDB_Test_Results_Guidelines)). Old results carry a "very old" banner.
Per its FAQ (read through a search result, not directly), maintainers who leave reports waiting 7 days are
removed.

**Steam Deck Verified feedback.** Valve asks in the client, after 10 minutes of play, "Does this match your
experience?" and on a No asks for a reason
([GamingOnLinux, 2026](https://www.gamingonlinux.com/2026/04/valve-make-steps-to-improve-steam-deck-verification-giving-developers-more-performance-data/)).
Nothing to type, so little to abuse; also nothing a third party can reuse.

**Emulator lists on GitHub,** the nearest relatives of this design.
[Citron](https://github.com/citron-neo/Citron-Compatability) opens a prefilled issue form from the emulator;
a maintainer adds a `verified` label, and a script in GitHub Actions parses issue bodies by their `### `
headings into a JSON list. Its script reads the issue's *current* text, so (reading the code) a report edited
after it was verified changes what is published.
[Azahar](https://github.com/azahar-emu/compatibility-list/blob/master/CONTRIBUTING.md) accepts a report only
after a second user corroborates it, and closes repeat reports at the same rating.
[Box86/Box64](https://github.com/ptitSeb/box86-compatibility-list) keeps one issue per app with the status as
a label. Valve's own [Proton report form](https://github.com/ValveSoftware/Proton/tree/proton_10.0/.github/ISSUE_TEMPLATE)
asks for a log and a "no existing report" tick, and turns off blank issues.

**Lutris** moderates every installer before publishing; with one moderator, people waited months and hosted
scripts elsewhere ([forum](https://forums.lutris.net/t/my-installers-are-still-awaiting-moderation-is-there-anything-i-can-do-to-speed-this-up/12477)).

## What goes wrong, and what we take

None of these projects documents brigading, vote manipulation or spam waves; that was searched for and not
found. What they do document:

| Problem | Seen at | What this catalog does |
|---|---|---|
| A summary that lags reality after an update | ProtonDB's all-time tier | No summary. Every report sits under its own SteamOS build, newest first, so a new build starts empty. |
| Free-form versions nobody can compare | AppDB (fixed with a list), ProtonDB | Build must be a headset `BUILD_ID`; a desktop 3.x version is refused with a note. |
| Joke or low-effort reports | AppDB, Citron | Every field checked; anything off and the whole report is refused, with the reasons. |
| Text edited after review | Citron (from its code) | A confirmed report whose issue changes goes back to *reported*. |
| No way to take a report back | ProtonDB | Closing the issue will withdraw it (rung 2). |
| Unverifiable "works" | AWACY, AppDB | Marked *reported* until a maintainer confirms (rung 3); optional log link. |
| Reviewer backlog | AppDB, AWACY, Lutris | Reports appear without waiting for review, labelled as unreviewed. Review adds a mark, it doesn't gate. |
| Link spam | (general GitHub issue spam) | Only catalogued projects; no links in the note; log links only to github.com or gist.github.com. |

GitHub's issue forms check almost nothing themselves: `required` is the only check on an input, it is
enforced only on public repositories, and there is no format check
([form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema)).
So the parser treats every body as untrusted text: size-capped, every field checked, refused whole.

Not taken, on purpose: a sign-in or ownership check (ProtonDB), which needs an account system we don't want;
a proof link for every report (AWACY), which suits a few hundred curated entries, not "it broke on my
headset this morning"; corroboration before publishing (Azahar), which would hide most reports while the
community is small. Corroboration can come back as a mark ("seen by 3 people") once there are enough reports.

Not verified: ProtonDB's current submit flow and tier formulas (its FAQ renders only in a browser), the AppDB
FAQ text and whether it needs an account (the page blocked automated reading).

## The record

One report is one issue filed with the [compatibility form](../.github/ISSUE_TEMPLATE/compat.yml) (label
`compat-report`). `fc-catalog reports` turns it into one entry of `data/compat-reports.json`:

| Field | Required | From the form | Checked |
|---|---|---|---|
| `repo` | yes | Project, as `owner/repo` or its GitHub URL | Must already be in the catalog; stored in the catalog's spelling |
| `steamos` | yes | SteamOS version (`VERSION_ID`) | The headset's own `0.x` line; a desktop `3.x` version is refused with a note saying why |
| `build` | yes | SteamOS build (`BUILD_ID`) | `YYYYMMDD` or `YYYYMMDD.NNNNNNN`, e.g. `20261106.6144341` |
| `channel` | no | stable / beta / preview / not sure | The manifest's vocabulary; "not sure" is left out |
| `steamvr` | no | SteamVR version | A dotted version |
| `result` | yes | works / partly / broken | Stored as the manifest's `works` / `partial` / `broken` |
| `notes` | no | One-line note | One line, 200 characters; no links, @mentions, email, IP or MAC addresses |
| `log` | no | Log link | `https://github.com/…` (an issue attachment) or `https://gist.github.com/…` only |
| `date` | yes | The issue's creation date | YYYY-MM-DD |
| `issue` | yes | The issue number | Positive integer |
| `status` | yes | – | `reported`; rung 3 adds `confirmed` |

A required tick box ("I ran this project myself on a Steam Frame with this build") must be ticked.

**How someone finds the build:** in a terminal on the headset, or over ssh,
`grep -E '^(VERSION_ID|BUILD_ID)=' /etc/os-release`. The parser accepts the value alone, the whole
`BUILD_ID=…` line, quoted or inside a code block. This is the same file charge-watch's report reads.
The spec's test-record table says the build is also in the headset's Settings → System; that has not been
checked on a headset, so the form gives only the terminal route.

**No personal data.** The issue's author is never read or stored: the issue number is enough to find the
report, and the issue itself stays on GitHub under GitHub's own rules. The note is refused if it looks like it
holds an email, IP or MAC address, and the form tells people the issue is public.

**One set of rules.** After its own checks, the parser runs the record through
`manifest.check_test_record`, the same function that checks a project's `tested:` lines, so a report and a
maintainer's record can never disagree on what a valid version, date, channel or result is. COMPAT.md shows both
under the same heading, with a *From* column: `manifest` for the maintainer's own record, `#12 reported` for an
issue.

**A refused report is refused whole,** with every problem listed in the form's own words ("SteamOS build:
'latest' is not a build ID like 20261106.6144341"), so the reply in rung 2 can paste them back to the person.

## Rungs

1. **Done: the form, the parser and the page.** `.github/ISSUE_TEMPLATE/compat.yml`, `fccatalog/reports.py`,
   `fc-catalog reports check|add ISSUES.json`, and COMPAT.md showing reports beside manifest records with a
   *From* column. A maintainer runs it by hand with the JSON from `gh issue list`. Tested on synthetic issue
   bodies only: a good one, a pasted one and a spam one, plus 22 kinds of junk (`tests/test_reports.py`).
2. **A workflow that reads labelled issues weekly.** Inside the existing weekly build: list every issue labelled
   `compat-report` with `gh` (read-only token), run `fc-catalog reports add`, commit `data/compat-reports.json`.
   It must also drop reports whose issue is closed as *not planned* or labelled `spam`, which rung 1's merge
   does not do yet. On a refused report, reply once on the issue with the problem list (the only write it
   needs: `issues: write`). Bound it: at most N new reports per author per week, counted at run time and never
   stored.
3. **Maintainer confirm.** A maintainer adds a `confirmed` label (or the project's own maintainer, matched by
   repo ownership); the workflow sets `status: confirmed`, and the page shows *confirmed* instead of *reported*.
   An edit after confirmation drops it back (already in rung 1's merge).
4. **A per-build "what broke" page.** For each SteamOS build, the projects with a `broken` or `partial` report
   that had a `works` on the build before: the page someone reads before taking an update. Later, a "seen by N"
   count once there are enough reports.
