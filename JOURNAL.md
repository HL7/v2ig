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

## ACTIVE — 2026-12-04 (session 17: UTG submission under way; next is v2-tables.xml)

### Where things are

- **Baseline is THO 7.5.0**, which is what the UP-904 branch is (`tho-r5/` is
  `hl7.terminology.r5#7.5.0`; the old 7.3.0 copy is `tho-r5-7.3.0/`,
  gitignored). The build reads UTG from **`/workspace/UTG`** (the user's clone,
  `DEFAULT_UTG_REPO = PROJECT_ROOT.parent / "UTG"`). `v2ig/UTG` was deleted.
- **Commits.** v2ig `dev/v291-vocabulary-ig`: `bf740f63` (pushed), `c8064ca7`
  (NOT pushed). v2vocabIG `main`: `f46fb61` (pushed), `c36c8f3` (NOT pushed).
  **Ask before pushing.** J36 and this journal are in the handoff commit
  after `c8064ca7` (also not pushed).
- **UTG checkout (`/workspace/UTG`, branch UP-904): sync applied, NOT
  committed** (~833 paths: 811 overwritten, 9 new VS, 4 moved to `retired/`,
  manifests). Re-run `python3 tooling/scripts/sync_utg_branch.py` after any
  rebuild; `--check` first. **The user pushes to gitlab.hl7.org**; the
  container has no credentials. Commit on UP-904 only when asked.
  `/workspace/UTG/JOURNAL.md` is the user's own untracked file; leave it.
- Tests: 666 pass, 1 skip (before J36; the J36 tests pass).

### The first move: write `v2-tables.xml` (user's decisions, 2026-12-04, in full)

Build a generator (suggest `write_v2_tables.py` + tests + a register item
recording these decisions + a build-chain step after `write_utg_xml`). It
should read UTG's `v2/v2-tables.xml` via `utg_xml.node_from_element`,
change the following, write it to `v291-fhir/`, and have
`sync_utg_branch.py` copy it to `v2/v2-tables.xml`. Bump the CodeSystem
version 7.0.0 → 8.0.0. The vocab IG still does not publish v2-tables.

1. **Retired tables (0133, 0719, 0952, 0959):** add a `status` concept
   property (declare it with `http://hl7.org/fhir/concept-properties#status`,
   type code) = `retired`, **and** say so in `v2-codes-table-comment`. (Our
   code systems also pair `retired` with `inactive = true`; the user asked
   only for status, so ask before adding inactive.) The user is "not fussed".
2. **Superseded tables:** `v2-vs-uri` points at the retired v2 value set,
   *as long as it resolves to a page that says retired*. Checked: the THO
   canonical `http://terminology.hl7.org/ValueSet/v2-0719` resolves to
   `/7.5.0/en/ValueSet-v2-0719.html`, which shows "Retired as of
   2019-12-01". 0133, 0952 and 0959 will render the same way once published
   (they are in `retired-Rendering.xml`). The comment must name the
   replacement and its URL (0719: v3-ActInformationSensitivityPolicy;
   0952: v3-Confidentiality; 0959: v3-WorkClassificationODH; 0133: v2-0443).
3. **Add entries for 0820, 0823, 0955 and 0958**, which have published value
   sets but no row, filled from Chapter 2C and the IG. Add nothing for
   concept-domain-only tables (209 Ch2C tables have no row, 196 of them
   domain-only).
4. **Field sources** ("Neither THO nor Ch2C is the definitive source of truth
   for all entries; fix typos and whatever needs fixing"):
   - **OIDs and URLs** come from the IG's resource where the IG writes one,
     else from THO. Value-set-only tables: `v2-cs-uri` = the system the VS
     composes over (0347 → `urn:iso:std:iso:3166:-2`, 0458/0459/0460 → the
     `oce-*` URLs, 0895 → the CMS URL, 0961 → SNOMED). Expected identity
     changes: 0347, 0458, 0459, 0460, 0467, 0895, 0961, plus the retired and
     new tables.
   - **Display** comes from `ValueSet.title` (IG). Proposed, not yet agreed:
     strip the " (v2)" suffix, and keep the existing display where the IG
     writes no VS. That fixes typos like 0232 "- Insurance Company Contact
     Reason".
   - **vocab-domain** = the display of the matching concept in
     `conceptdomains` (e.g. "Administrative Sex (0001)"). Proposed: match on
     the display's trailing "(NNNN)" and strip that suffix. 35 rows name
     domains not in conceptdomains (`esc-v2tables-domain-gaps`); leave those.
   - **v2-table-type:** Chapter 2C is the source of truth ("External", not
     "Externally defined"). Only 0133 is Ch2C "undefined"; keep THO's value
     there.
   - **steward:** keep THO's.
   - **v2-binding:** write what Chapter 2C says (its `bindings[].Realm`)
     instead of a code. Inferred code meanings, agreeing across 400+ tables:
     0 unspecified (or none), 1 example, 2 representative, 3 universal,
     4 US realm. Use these for rows Ch2C doesn't cover. Change the property
     description from "V2 Binding Code" accordingly; keep the code
     `v2-binding`.
   - **v2-where-used:** known to hold many wrong values; out of scope, leave.
   - **v2-cs-version:** **remove the property** declaration and every value
     (it is 10 on 625 rows and meaningless).
   - Flag to the user rather than fixing: the CodeSystem description still
     says the "URIs do not resolve" (stale).

### Then

- Re-run the build, `sync_vocab_ig_repo.py` and `sync_utg_branch.py`; run
  the tests; ask about pushing; commit on UP-904 when the user says so.
- Open for Marc Duteau (UTG technical curator, who handles Provenance,
  `utg.xml` version and `Changes.xml`): why 0350, 0351, 0456 and 0895 are in
  `v2-Rendering` but not `v2-Publishing`. The 9 new VS were added to both.
- **Long-term (proposal for the user to decide):** retire `v2-tables`. Move
  its 15 properties onto the CS/VS resources themselves (extensions; some may
  not exist yet), readable on each page, and/or write a standalone page on v2
  terminology and the table → CS/VS transformation.

### Standing reminder: ASK EVERY SESSION

1. **Has the user raised terminology name uniqueness at TSMG?** (Jira J26.)
   Not answered on 12-04.
2. **Don't bring up** the 0567, 0568, 0725 and notAllCodes-0399 rulings again
   until this IG is done (user, 2026-12-04: they are correct).

### Waiting on others

| From | What | Where |
|---|---|---|
| Recipient of the user's v2-4000 email | What THO's v2-4000 is | Jira J28 |
| Frank | Full text of 15 truncated VS descriptions | J1 |
| TSMG | OIDs (J2); PHIN VADS homes (J6, J24); name uniqueness (J26) | Jira items |

### Decisions still with the user

E2 (stale V2 Management briefing; its counts were updated on 12-04 to keep
its tests passing), E4 (upstream reports), E6 (structural workstream's
untracked files). Also: Jira grouping when filing; OK to read Jira
createmeta. `docs/Franks_HL7v2_vocabulary_changes_20250806.xlsx` appeared
untracked on 12-04 and is not ours; don't stage it.

### Where the corpus is

| | |
|---|---|
| CodeSystems / ValueSets (IG) | 398 / 425, + conceptdomains 4.0.0, + 2 imported |
| Routes | 397 CS+VS, 354 domain only, 24 VS only, 17 withheld, 3 superseded, 1 retired (0133), 2 nothing |
| Jira items | J1-J36 (J35: retire 0012/0033; J36: fix VS 0005) |

### The stance, and things that will bite

Unchanged from session 16 (see Session History / the archive): THO content,
not Chapter 2C as a document; never drop THO content; deprecated is not
inactive; record every decision as a register item (`resolution` with who,
forum, date, ruling, effect); restate decisions in full. New this session:
- **UTG XML writes every non-ASCII character and every CR/LF/tab as a hex
  character reference** (`&#xA9;`, `&#xA;`), per the user.
- **UTG keeps retired resources only under `retired/`** and in
  `retired-Rendering.xml`; `sync_utg_branch.py` moves them there.
- **New route `retired-by-ruling`** (`RULED_RETIREMENTS`): any page that maps
  route names needs an entry (`generate_table_index`, `render_table_ledger`,
  `render_defect_review`, `test_build_vocab_ig`, the index.md route table).
- Hand-stated counts guarded by tests also live in
  `render_v2mgmt_briefing.py` (artifact count, THO-only values, kept
  versions) and on index.md line 2 (CS/VS totals).
- The build now needs `/workspace/UTG` present.

### Build

```
python3 tooling/scripts/build_vocab_ig.py            # ~25 s
python3 tooling/scripts/sync_vocab_ig_repo.py --skip-build
python3 tooling/scripts/sync_utg_branch.py [--check]
```

## Session History

## 2026-12-04 — Session 17: re-merged on 7.5.0, rulings for the UTG plan, branch sync

- **E3 done:** the UP-904 branch is THO 7.5.0. Swapped `tho-r5` to 7.5.0 and
  pointed the build at `/workspace/UTG`. The merge was unchanged: between
  7.3.0 and 7.5.0 the v2 resources differ only in narrative, and UTG's
  `sourceOfTruth/v2` was byte-identical. Pushed (`bf740f63`); deleted
  `v2ig/UTG` at the user's request.
- **Plan review (user's rulings, each now a register item):** 0456 is a VS
  over the external `CodeSystem/v2-0456` (`esc-0456-not-domain-only`); 0133's
  CS and VS are retired (`esc-0133-retire`, new `RULED_RETIREMENTS`, which
  rewrites THO's files from the UTG checkout: status, title, version, note);
  0719 keeps Ch2C's is-a CLD (`esc-0719-content-logical-definition`). J35
  (retire 0012/0033) and J36 (VS 0005) queued. notAllCodes-0347 was already
  J3/UP-901. No Provenance, `utg.xml` version or `Changes.xml` from us: Marc
  Duteau, the UTG curator, does those. Entities instead of UTF-8.
- **`sync_utg_branch.py`** (with tests) places files by where UTG holds each
  canonical (retired → `retired/`, new → `v2/`), writes conceptdomains as
  XML without `date`, and edits the v2/allHL7/retired manifests. Applied to
  `/workspace/UTG`, not committed.
- **v2-tables decisions** were made at the end, with no time left to
  implement them: see ACTIVE. The handoff was forced by context size.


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
