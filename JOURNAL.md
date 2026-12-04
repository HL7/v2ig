# Project Journal — v2ig

This file is the **session-bridge**: the very top says *where the project is now*; the rest is an append-only log of recent sessions (what was done and why). Entries older than the most-recent few are moved to `JOURNAL-archive.md`.

**How to read this file at session start:**

1. Read the **ACTIVE** section below — that is the next-session bootstrap (current state, pending user actions, the first move, blockers).
2. Skim the most recent session entry under **Session History** for the *why* behind whatever the ACTIVE section refers to.
3. Older entries are useful only when investigating the history of a specific decision; otherwise skip them.

**How to update this file at session end (`/uadf-handoff`):**

1. Append a new entry at the **top** of *Session History* describing what was done, why, and any non-obvious context.
2. Rewrite the **ACTIVE** section so it reflects the new state (overwrite, don't append).
3. If the file is getting long, move the oldest entries to `JOURNAL-archive.md` (target: keep `JOURNAL.md` under ~600 lines so it loads cheaply at session start).

Everything else relevant to picking up work — paths, build commands, architectural rules, environment quirks — lives in `MEMORY.md` (auto-loaded) and `CLAUDE.md` (project conventions). Do not duplicate that content here.

---

## ACTIVE — 2026-12-04 (session 16: V2 Management ruled; register closed; next is the UTG branch)

### Where things are

- **The register has no open items.** V2 Management answered all three on
  2026-12-04 (see session 16 below). Both repos are committed and pushed:
  v2ig `dev/v291-vocabulary-ig` at `63a894dc`, v2vocabIG `main` at
  `418f6ce`. CI rebuilt 2026-12-04 17:03 UTC: 384 errors (the accepted
  kinds), 0 broken links, new titles live.
- **Three repos now.** Tooling and source: v2ig. Publishable IG:
  **https://github.com/mfaughn/v2vocabIG** (`/workspace/v2vocabIG`), output at
  `https://build.fhir.org/ig/mfaughn/v2vocabIG/branches/main/`. THO
  submission: **UTG on gitlab.hl7.org, branch
  `UP-904-Align-THO-v2-terminology-content-with-v2-9-1-Ch2c-`** (the Pro
  Forma ticket UP-904), created by the user 2026-12-04.
- **To publish a change:** edit and build in v2ig, commit there, then
  `python3 tooling/scripts/sync_vocab_ig_repo.py`, commit in v2vocabIG, push
  both. v2ig is the source; never edit v2vocabIG's `ig.ini`/`input/` by hand.
  (The user asked on 12-04 not to "duplicate work"; the v2ig commit is the
  source of record, the v2vocabIG commit is the generated copy.)

### The first move: the UTG branch (UP-904)

The user is starting a new mosh session with **their own host clone of UTG
mounted in the workspace** beside v2ig and v2vocabIG, the UP-904 branch
checked out.

- **The user does all pushing to gitlab.hl7.org.** The container has no
  GitLab credentials (`git ls-remote` gets "HTTP Basic: Access denied"); do
  not try. Commit locally if asked; the user pushes.
- **`v2ig/UTG` is a different clone**: gitignored, on `master`, last commit
  2026-08-04, and it is the build's THO baseline (`DEFAULT_UTG_REPO` in
  `write_utg_xml.py`; also `render_field_mapping.py`). Don't check the UP-904
  branch out there. Whether to repoint the build at the mounted clone and
  drop `v2ig/UTG` is the user's call (not yet discussed).
- **Before writing to the branch:** the corpus was merged against THO 7.3.0
  and `v2ig/UTG` is four months behind. Re-merging against the branch's base
  (decision E3, previously on hold) is now likely the first question. Then
  work out how `v291-fhir/utg/` maps onto UTG's
  `input/sourceOfTruth/v2/` and what else the UTG process needs (release
  notes, versioning). Propose a plan; the user makes the architectural calls.

### Standing reminder: ASK EVERY SESSION

1. **Has the user raised terminology name uniqueness at TSMG?** (Should UTG
   require CodeSystem/ValueSet names to be unique, within type or globally?
   Evidence: Jira item J26, 36 duplicate-name groups.) Keep asking until
   they say yes.

### Waiting on others (none blocks the UTG branch)

| From | What | Where it's tracked |
|---|---|---|
| Recipient of the user's v2-4000 email | What is THO's v2-4000 and why does it exist? | Jira J28 |
| Frank | Full text of 15 truncated value set descriptions | Jira J1 |
| TSMG | OIDs for new artifacts (J2); PHIN VADS homes (J6, then J24); name uniqueness policy (J26) | Jira items |

The FM WG never answered on the GP2 tables; that is now J25, to review after
the Pro Forma work.

### Decisions still with the user

- E2 rewrite or drop the stale V2 Management briefing prose
  (`render_v2mgmt_briefing.py`, still dated 2026-09-23; its hand-stated
  defect-class count is now 0); E3 re-merge against a newer THO (see
  above); E4 upstream reports (on hold); E6 the structural workstream's
  untracked files.
- OK to read Jira createmeta (contacts jira.hl7.org) before filing.
- How to group the Jira items into tickets, when filing.

### Our own remaining work

1. The UTG branch (above).
2. Point the briefings, review pages and tests that link to
   `../vocab-ig/output` at the build.fhir.org URL: `build_vocab_ig.py`,
   `render_v2mgmt_briefing.py`, `test_build_vocab_ig.py`,
   `test_render_v2mgmt_briefing.py`, `test_render_ti_briefing.py`.
3. File the Jira items once the content is in THO.

### Where the corpus is

| | |
|---|---|
| Tables | 798 |
| CodeSystems / ValueSets | 397 / 423, + conceptdomains, + 2 imported (v2-0524 CS/VS) |
| Register | 62 items, **0 open** |
| Jira items | 34 records (J1-J34), 32 to file. **Items, not tickets**: several may become one ticket (user, 2026-12-04) |
| Tests | 652 pass, 1 skips |
| Versions | only 2 of 820 keep THO's version (0657, left alone); every title changed |

### The stance (from the user, emphatically)

- **We care about what goes into THO, not Chapter 2C as a document.**
- **This IG is only a vehicle for preparing the resources that go into THO.**
  Anything that will not transfer to THO (rendered narrative, IG pages, qa
  noise about presentation) does not matter.
- **Never drop THO content because Chapter 2C doesn't align with it.**
- **Deprecated does not mean inactive.** A deprecated concept is active.
  `inactive = true` goes only with `retired`.
- **Keep records current**, and record every decision where the ledger can
  show it. Anything deferred becomes a Jira ticket record.
- **Restate a decision in full when asking for one**; do not lean on
  indirect references.

### Things that will bite

- **`version-comparison` = `n/a` suppresses by being EMPTY, not absent.**
- **`vocab-ig/temp/` is cumulative;** `clear_stale_temp()` handles it.
- **"Publisher exited -9" is the OOM killer;** the build refuses below 12 GB.
- **Hand-stated counts are guarded by tests:** `index.md` route table,
  `known-issues.md` blocked list (now "No tables", with a "None." paragraph
  the test parses), the briefing's kept-version count.
- **`render_defect_review.py` CLASSIFICATION must not contain answered items.**
- **Run `vocabulary_escalations.py`, `render_defect_review.py` and
  `render_future_jira_tickets.py` after register or ticket changes**; the
  build chain does not.
- **`write_utg_xml.py --table NNNN` overwrites `utg-write-report.json` with
  that one table**; run the full build afterwards.
- **`git add -A tooling/scripts/` sweeps in structural-workstream files.**
- **The template's QA flags any two resources with the same title, across
  types**; THO suppresses that check, CI can't. Only same-type collisions
  matter to the user.
- **THO has no "major" version**; say "version change".
- **Imported or inherited THO narrative marked `generated` is a publisher
  error**; drop `text` and let the publisher generate it.
- **The link-check tests** compare against the last *published* build, so
  they fail after a change that moves an anchor until the next `--publish`.

### Build

```
python3 tooling/scripts/build_vocab_ig.py            # preprocessing, ~25 s
python3 tooling/scripts/build_vocab_ig.py --publish  # + publisher, ~18 min
```

### Not ours — leave alone

Six untracked files belong to the **structural** workstream: three
`render_*` scripts in `tooling/scripts/`, two decision/comparison report HTMLs,
and `vocabulary-comparison-report.html`.

## Session History

## 2026-12-04 — Session 16: V2 Management ruled on all three open items

The user brought the V2 Management call's outcomes (the agenda was
`v291-extracted/vocabulary-v2mgmt-items.md`, the same register as the IG's
Open items page; the "executive briefing" is stale and was not used).

- **Codes Chapter 2C omits** (0065, 0066, 0074, 0076, 0131, 0175, 0191,
  0211, 0223): the general rule applies (THO active -> deprecated, THO
  deprecated -> retired). The interim rulings became settled
  (`_absent_from_chapter` in `write_utg_xml.py`); nothing published changed.
  J30 (retire 0191 whole) kept; J32 retires 0223 D.
- **Duplicate titles:** the user's retitlings accepted, except 0161/0279,
  where V2 Management chose `allowMedicationSubstitution` and
  `allowResourceSubstition` (read as a typo for Substitution; published in
  the house style as Allow Medication / Allow Resource Substitution; the
  user was told of both readings and has not objected). J33: 0473/0478 code
  systems are identical, retire one. J34: review 0625/0776 (Craig Newman's
  comment, quoted in the item).
- **GP2 (0466, 0468-0470):** no FM WG reply, so conservative: everything
  stays; J25 now waits on the Pro Forma work.
- **Jira items are not one ticket each**; noted in auto-memory, the
  `future_jira_tickets.py` docstring and `vocabulary-future-corrections.md`.

`render_defect_review.CLASSIFICATION` is now empty (no open items), which
moved the stale briefing's hand-stated defect-class count from 2 to 0.

The user then created the UTG branch for UP-904. The container cannot
authenticate to gitlab.hl7.org, so the user pushes there and is mounting their
own UTG clone in a new mosh session rather than cloning into v2ig.

## 2026-11-30 → 2026-12-03 — Session 15: standalone repo, CI fixed, human-friendly titles

**The split.** The user chose the publishable-only shape: v2vocabIG holds
`ig.ini` + `input/`, regenerated by `sync_vocab_ig_repo.py`; tooling stays in
v2ig. The first CI build failed in 5 s: `fhir.base.template` is untrusted
since HL7's March 2026 security notice (a malicious npm package was published
under that name). Moved to `fhir2.base.template`; upgraded the local publisher
to 3.0.8 so CI could be reproduced. New 3.x QA checks then surfaced: menu
dropdown `href="#"` (the suggested `menu.html` doesn't exist, so dropdowns
point at their first child page), generated narratives, and duplicate titles.

**Duplicate titles became a title review.** Six pairs of tables share a
code system or value set title. The user retitled one of each (tentative,
emailed to V2 Management). Names were changed too, then reverted: `name` is
only changed to fix a known problem, because FSH and other tools can
reference by name; duplicate names became Jira J26 and a TSMG question. The
user then asked for human-friendly titles throughout; the review
(`docs/review_titles.md`) and their decisions
(`docs/review_titles_decisions.md`) drove `vocabulary_titles.py`. The
template's duplicate check turned out to compare across types and to be
suppressed in THO's own build; the user accepts code system/value set pairs
sharing a title.

**Also:** a session that had read the journal before the user's 11-30
"drop the narrative fix" ruling fixed it anyway; the user later approved
letting the publisher generate it. V2-0524 is the first THO resource this IG
republishes without a Chapter 2C table. Jira J26-J31 added (J27: table 0396
should list every THO code system, with the HL7nnnn and ISO families broken
out).

## 2026-11-24 → 2026-11-30 — Session 14: two deprecation reviews applied, the open items closed, and a move to a new repo

**The deprecation question was settled code by code.** The user reviewed the
225 concepts THO flags `v2-table-deprecated` 2.9 in two rounds
(`docs/issue_resolutions.md` for 2026-11-24, `docs/review_deprecation_status.md`
for 2026-11-30). That needed a per-concept mechanism, because every existing
ruling mechanism acts on whole tables: `RULED_CONCEPT_STATUSES`. Evidence the
user asked for: all 22 of 0396's `N` codes had been turned into deprecations in
THO, consistent with a bulk conversion error; those are now active with the
flag removed. Nine tables' absent codes went to V2 Management by email (not yet
sent) with an interim status; most of the rest follow the "normal rule"
(THO active, not in Ch2C -> deprecated). 0207, 0354 and 0440 are left alone
pending Jira tickets.

**Two corrections from the user along the way, both worth remembering.** The
ellipsis rule was first written as "always retired" and reached 0418's and
0466's `...`, which Chapter 2C itself lists as deprecated; the user corrected it
to apply only to ellipses Chapter 2C does not list. And a question restated
the interim rule by reference ("the tentative rule"); the user asked that
decisions always be restated in full.

**The open-items page went from 14 items to 2.** 20 register items and 5
general questions the 2026-11-20 audit had found settled, Ch2C-only or out of
scope were closed with resolutions; 0292 was confirmed (tentative override ->
ruled reclassification, output unchanged); 0956 was deferred and is withheld by
ruling; ruled groups stopped appearing under "Decide".

**Future Jira tickets became data** (`future_jira_tickets.py`), so they can be
created through the Jira REST API once the IG is done. The user was explicit:
make the records now, file nothing yet.

**Repo split.** The user wants the vocab IG built by HL7's auto-IG builder,
which needs `ig.ini` at a repo root, so it moves to its own repo and a new
mosh-pit. Checked against the auto-ig-builder source: CI resources (19 GB heap,
10 h) are enough. The catch is that the IG is generated from ~760 MB of
gitignored local inputs; see ACTIVE.

Also: rebuild run 9 (0 broken links, errors unchanged), `inactive` property
declared with THO's own wording, index.md's ValueSet count corrected to 423,
`apptainer/remote-build.sh` marked unusable. Commits `1221812e`, `c99e3732`,
`88c05735`, `40dc7207`.

## 2026-11-13 → 2026-11-20 — Session 13: the build is fixed, the open items were audited, and the tooling group's decisions are applied

**The clean build worked** (run 6, after the user resized the container to
32 GB): 15 min, 0 broken links (from 56,515), `qa.html` 7.2 MB. The
comparison-page suppression is confirmed. A test reading the broken-link
count was fixed: it had taken `info = 89,` as the count. The int-overflow
report's blank was filled; both upstream reports are on hold. Remote builds
were dropped.

**The open-items page was wrong, and the user caught it** before a V2+
tooling-group meeting: 0821 and the UCUM full name showed as open when their
THO outcome had been settled for weeks. Root cause: items were deliberately
kept open "against the chapter" after the THO side was applied, and the
2026-10-08 policy ruling had never been recorded (fixed first, `a8d6a773`).
**A five-agent audit** checked all 33 register items and 16 other questions
against the published resources: 4 needed a fix, 5 a decision, 4 were waiting,
the rest were settled, Ch2C-only or out of scope. **It found a defect nobody
had registered:** the "all codes" rule widened 0931, 0932 and 0347 to their
entire external code system where THO enumerates. Also 0725's EXP.

**The meeting's decisions** (in `docs/issue_resolutions.md`) were applied the
same day; see ACTIVE for the table. Worth knowing about two of them:
- UCUM's `canonical` filter (documented on THO's UCUM page) defines a value
  set by dimension; it cannot be expanded, and the publisher says so politely.
- The "191 deprecated but active" item turned out to be **167 concepts Chapter
  2C does not list at all**, carried in from THO with its 2.9 deprecation flag,
  plus 24 it does list. The user asked to see them before deciding; that review
  page is the open thread.

The review page was built by a throwaway script (`/tmp/build_review.py`): for
each `cs-v2-*.xml`, concepts with a `v2-table-deprecated` property, split by
whether the code appears in `v291-extracted/vocabulary/NNNN.json`
`codedContent`.

## 2026-11-12 — Session 12: the container was too small to build, and now the build says so

Short session. Pushed session 11's two stranded commits (`954eb934`,
`e02d4091`): the token that had returned 401 returned 200 again, so nothing
was needed but the push. The handoff's "`470b7b38` is unpushed" named a hash
that does not exist; the handoff was actually `954eb934`, with `e02d4091`
committed after it.

Started run 5, the clean `--publish` session 11 prepared for. It died
1.2 minutes in, `Publisher exited -9`, during package install — nowhere near
the scan it was meant to measure. Cause: the container had been recreated
with 1,939 MB RAM and no swap, against `-Xmx12g`; `memory.events` showed
`oom_kill 1`. Earlier runs had evidently had far more. Lowering `-Xmx` was
rejected — 8g already ran out in September.

**Why the check exists:** a SIGKILL gives no Java error, so the only trace
of the real cause was a counter in the cgroup. The build now compares
available memory to the heap before the chain runs (`check_publisher_memory`,
`read_available_memory_bytes`, constant `PUBLISHER_HEAP_GB` shared with
`-Xmx`), refuses with exit 3 and a message naming the cause, and takes
`--skip-memory-check` for deliberate attempts on 7–12GB machines. An
unreadable figure lets the build through rather than blocking on a guess.
9 tests; suite 612 pass, 4 skip. Commit `9aff1242`.

The user is resizing the container; the clean run is the next session's
first move.

**Remote builds discussed, and scheduled.** Running the publisher on
postproc-g would remove the local RAM requirement, and
`remote-build.sh vocab` already exists. But it is two months behind the
local build: it runs one step of seven, would inherit stale `temp/` past
rsync's excludes, fetches to the wrong place, and has never been shown to
reach a terminology server. The clean run stays local, so that it tests one
change with no new unknowns. The user decided to update the remote mode
**next, after the clean run**, not only if local builds fail. Details are in
ACTIVE.

## 2026-11-10 — Session 11: the regression was never ours, and three records were wrong

Nine commits, `b5e56206` through `8d53b78f`, all pushed along with the
76-commit backlog that had accumulated unpushed. No ruling implemented, no
artifact moved: a tooling session and a record-correction session.

### The regression

The build had not finished since 2026-09-23. **Nothing in this repository
caused it and the publisher was never upgraded** — the jar is core 2.1.1,
built 2026-02-19, unchanged since February. THO released 7.4.0 and 7.5.0,
they landed in `~/.fhir/packages` on 2026-11-05, and because this IG's
canonical is under `terminology.hl7.org` the publisher generates one
comparison directory per THO release. One became three.

September's build survived on disk in `vocab-ig/output-snapshot/`, which made
it the control case: 6.9 MB `qa.html`, zero broken links, one comparison
directory, against a gigabyte-scale page and 56,515 broken links in November.

Suppressed with `version-comparison` = `n/a`, found by disassembling the jar
and independently confirmed against the official parameter registry. The
semantics are a trap worth remembering: **an empty list suppresses, a null
list triggers a `{last}` default**, so deleting the parameter restores the
breakage.

### What the pages actually cost

Two real bugs in `org.hl7.fhir.r5.comparison`, verified in our own jar:
`refCell` emits `<td><a href="…">` with no `</a>` on the per-row common path,
and `PlaceHolderComparison` carries a literal `Failed<a></td>` typo. ~4,300
unclosed anchors per page.

The stack overflow was the loud symptom; the expensive one is that
`XhtmlNode.allText` recurses per nesting level and re-concatenates every
descendant's text as it unwinds. **Fifty stack samples during Run 4's scan
were in that recursion fifty times out of fifty**, innermost frames all
string copying. That is where Run 3's 95-minute scan went, and `-Xss16m`
never made it cheap — only survivable.

### `temp/` is cumulative

Run 4 ran with the fix and three comparison directories appeared in
`output/` anyway. They were not generated — the publisher's own comparison
step took **one millisecond** — they were *copied* from `vocab-ig/temp/pages/`,
where September's run had left them. Nothing ever removed them; files dated
2026-09-14 were still being copied into `output/` on 2026-11-10.

Same class of defect as the `~/.fhir/packages` finding (A3), and worse in one
way: it silently reintroduces artifacts a parameter was set specifically to
prevent, so checking `output/` to see whether the fix worked gives the wrong
answer. Fixed with `clear_stale_temp()` and three tests, one of which asserts
the clear happens *before* the publisher runs and was verified to fail when
that ordering is broken.

### Three wrong records, and the pattern behind them

**Every comparison page is malformed**, not just 7.5.0's. The readiness
document said 7.3.0 and 7.4.0 were well-formed with precise-sounding counts;
7.3.0 has 4,294 unclosed anchors and is from the build that *succeeded*. The
document had been right earlier and a later "correction" overturned it.

**B5 was answered on 2026-10-08** and the readiness list still called it
blocking and "open since August" — for a month, in the document whose only
job is to say what blocks submission. V2 Management ruled there is no
one-size-fits-all reproduce-or-correct rule; `defect-review.md` already
existed as the replacement. What survives is three findings needing a ballot.

**"Checking Output HTML took 3.5 seconds"** was an announce line, not a
duration. Run 3 announced it in 3.466s and then scanned for 1h34m55s. It was
reported as the headline evidence the fix worked, and retracted.

All three survived because a number was read off a document instead of
re-measured, and in two the correct value had been recorded earlier and was
overwritten. Also corrected: `output/` directory mtimes are copy times, not
generation times, and `jstack` truncates at 1,024 frames so a "~1,020 deep"
reading means "deeper than the tool reports".

### Left open deliberately

Run 4 was still scanning at 1h31m when the session ended, measuring a
configuration already superseded — it inherited the deep pages from `temp/`
before the fix existed. Killing and restarting clean was recommended and not
actioned without a decision. **The clean run is the next session's first
move**, and it is the only thing standing between here and two filed bug
reports.


## 2026-11-05/10 — Session 10: eleven rulings, four OCE realignments, and a publisher that will not finish

Three commits: `f22cc08f`, `8e97e72f`, `767dc963`. The needs-decision list
went from **14 tables to 2**, the lowest since the project began, and both
survivors wait on people outside the project.

### What the rulings did

**Seven tables are served by a value set THO already publishes** and now
write nothing: 0399, 0821, 0822, 0824, 0827, 0828, 0953. In six of the seven
the chapter's own value set OID *is* the identifier on the THO artifact, so
identity was proved rather than asserted. Nothing is retired — nothing
existed at a v2 canonical to retire, which is the distinction the reviewer
made sharply: *"there's nothing we're using it instead of."*

**0820 moved** to `ValueSet/gender-harmony-attributes`, keeping Chapter 2C's
OID, which needed a fifth mechanism (`RULED_CANONICALS`, ADR-0015) and a
prune for the file left at the old canonical. **0823 publishes over three
code systems.** **0458, 0459, 0460 and 0467 were realigned as CMS I/OCE
content**, which withdrew `CodeSystem/v2-0460` — the last canonical this
guide minted anywhere.

### Two findings of mine that were wrong

**0823.** I had reported it blocked because "which code system the value set
draws from is not stated". A value set may draw on as many code systems as
it likes, and the chapter *does* state it — in each concept's own comment
(`SCT`, `DAR`, `NULLFL`). The information I called absent was in the grid the
writer had already read. The reviewer's correction was blunt and correct.

**0953.** The ruling as written named `v3-WorkScheduleODH`, which is table
0954's value set. The OIDs caught it before implementation. **The cause is
our own ledger**: the 0953 entry sits between the 0952/0959 supersession note
and the 0954 ruling, with `v3-WorkScheduleODH` about fifteen lines from the
0953 anchor, every entry styled identically. Recorded in
`vocabulary-future-corrections.md`, because a ruling misattributed in the
ledger is a ruling nothing downstream would catch — a ruling is authority,
not evidence.

### The finding that outlives the session

**Table 0962 unblocked itself between two builds, and nobody decided that.**
It published correctly — identical to THO's — because `load_oid_index` reads
the FHIR R5 core package from `~/.fhir/packages`, the publisher downloaded
that package mid-session, and the OID then resolved through an identifier
FHIR marks `use: "old"`.

Every other input is pinned and recorded; this one is neither. **A fresh
checkout produces a different IG** — different table count, different route
distribution, a `needs-decision` entry nobody could account for. The output
was correct both times, which is exactly what makes it dangerous: there was
no error to notice. Raised as `esc-0962-already-in-tho`, about the
dependency rather than the table.

### The publisher

Two full runs, two different failures, no `qa.html` either time.

**Run 1, 18.5 min: `StackOverflowError`.** Traced to the publisher's *own*
comparison pages — generated because this IG's canonical is under
`terminology.hl7.org`, so it finds THO's package-list. `comparison-v7.5.0/
index.html` carries **3,491 unclosed `<a>` tags** against 814 closed; its
parser nests ~4,300 deep where every other output file is under 20. **7.5.0's
release is what pushed it over** — each THO release adds a page. Fixed with
`-Xss16m`.

**Run 2, 112 min: `OutOfMemoryError`** in `genQAHtml`, building the QA page
after everything else finished. Not fixed; next step is raising `-Xmx`.

Both crashes happen *after* a complete IG is written. Validation itself ran
and passed, 822 resources in 30 seconds. The reported "56,515 broken links
(8%)" decomposes into 4,936 links to the `qa.html` the crash prevented
writing, 7,323 stylesheet references the publisher never copies into its own
comparison directories, and 25 correct references to artifacts we suppressed.
**None originate in this guide's pages.**

### Guards added, because authored prose drifted a fourth time

`known-issues.md` still claimed fourteen blocked tables including one
published a session earlier. Both it and `index.md`'s route table now have
tests covering the numbers *and* the shape, verified to fail on drift in both
directions — and they immediately earned it by catching the 0962 change
nobody made.
