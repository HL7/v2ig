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

## ACTIVE — 2026-11-20 (session 13: build fixed, open items audited, tooling-group decisions applied)

**Branch: `dev/v291-vocabulary-ig`. All vocabulary work is on this branch and
nowhere else;** `dev/framework` carries only the structural-review workstream.
**Everything through `9c44a0cd` is pushed** (2026-11-20). Check
`git status -sb` for anything after that, and ask the user before pushing.

### First thing next session

**The user will add more entries to `docs/issue_resolutions.md`.** Read the
diff (`git diff docs/issue_resolutions.md`), ask about anything ambiguous,
then apply each through the writer's ruling mechanisms and record it as an
answered register item. Today's entries are under "decisions from November
20, 2026" at the end of that file and are all applied, except the 191-concepts
entry (below).

**Also pending the user:**

1. **Their review of `v291-extracted/deprecated-concepts-review-2026-11-20.html`**
   (local, gitignored; regenerate with the script logic in the session 13
   entry if lost). It holds the one decision from 2026-11-20 not yet applied,
   `esc-deprecation-flag-contradicts-status`, split in two:
   - **Part A, 24 concepts listed in Chapter 2C as current** (22 `N` in 0396:
     German ICD-10-GM/OPS/Alpha-ID/GMDC 2009-2016; 0396 ISO; 0916 FNA) that THO
     flags `v2-table-deprecated` 2.9. Deprecated or active?
   - **Part B, 201 concepts in 35 tables that are not in Chapter 2C at all**
     (167 active, 34 already deprecated), all carrying THO's 2.9 deprecation
     flag: the table 0006 single-letter pattern. The user's direction is
     `inactive = true` (concept property from
     hl7.org/fhir/codesystem-concept-properties.html); **the status to pair
     with it is still to be decided** (recommended: `retired`).
   - Part C lists the example codes added to concept domains, for review.
   - 10 concepts absent from Chapter 2C carry **no** deprecation flag (0201
     DSM; 0203 ETIN, IRISTEM, L&I, NIIH, PAYERID, UCID, UMB; 0396 CMSHCC,
     NCIT). They look like post-2.9.1 THO additions; left alone.
2. **A rebuild** (`--publish`, ~17 min) when the user asks. The built IG is
   run 8, which predates the 0963 ruling's page text. No resource differs.
3. **Waiting on outside replies:** the 0725 EXP email (moot for the build:
   0725 is now withheld); the Financial Management WG co-chairs email on
   0466/0468/0469/0470, where the user expects **0470's codes genuinely
   originated in HL7** and so to stay as is; Frank on the 15 truncated
   descriptions (J1); TSMG on PHIN VADS homes (J6) and OIDs (J2).

### The stance (from the user, emphatically)

- **We care about what goes into THO, not Chapter 2C as a document.** A defect
  only in Chapter 2C's text, changing no published resource, is not an open
  item. The IG is a best effort to put as much of Ch2C into THO as possible;
  where we change something in THO it must be consistent with Ch2C; an
  intractable table may simply be left out of this IG (0725 was).
- **Never drop THO content because Chapter 2C doesn't align with it.** Saved as
  a memory.
- **Keep records current.** The open-items page had drifted badly: items stayed
  open "against the chapter" after their THO outcome was applied. When a
  ruling is applied, record the `resolution` on the register item in the same
  change.

### Applied 2026-11-20 (commits `752e5606`, `9c44a0cd`)

| Decision | Mechanism | Effect |
|---|---|---|
| 0725 | `RULED_SUPPRESSIONS` | Not written; THO's v2-0725 3.0.0 stands, EXP dropped |
| 0347 | `RULED_CANONICALS` (new `replaces_tho`, `withhold_oid` fields) + `RULED_RECLASSIFICATIONS` | New `ValueSet/v2-0347` 1.0.0, all codes of `urn:iso:std:iso:3166:-2` (THO's `NamingSystem/ISO3166Part2`), no OID; THO's v2-notAllCodes-0347 retired by UP-901 |
| 0929-0932 | new `UCUM_DIMENSION_FILTERS` in `chapter_compose` | UCUM `canonical` filter = g / L / Cel / s; IG shows "No Expansion", which is expected |
| Status B | `STATUS_MAP` | `deprecated` (0003 O57; 0357 204-206) |
| Example codes | `generate_concept_domains.py` | Appended to definitions as `**Examples:**` bullets (ReleaseInformation, ProcedureCodeModifier, SubstanceIdentifier) |
| 0963 | `RULED_SUPPRESSIONS` + new `esc-0963-served-by-fhir-core` | Served by FHIR core `ValueSet/device-safety`; v2+ bindings to 0963 bind to it |
| Date default, truncated descriptions | none | Kept as is, knowingly |
| 0821, UCUM full name | register only | Answered: Ch2C-only defects |

**Future Jira list** now exists: top section of
`v291-extracted/vocabulary-future-corrections.md`, entries J1-J6 (truncated
descriptions; OID requests to TSMG for new artifacts with no usable OID,
incl. 0347 and a question on the PHIN VADS / VSAC OIDs of 0955/0958/0823;
UP-901; 0567/0568 retirement; OCE records; PHIN VADS moves). Keep statuses
current.

### What is really still open (audit of 2026-11-20)

The audit page `v291-extracted/real-issues-2026-11-20.html` (local) is now
partly superseded by the applied decisions. Remaining real items:
the 191/225 deprecated concepts (above); 0956 (PHIN VADS home, TSMG);
the FM WG tables; the OCE code system records. Of the 23 open register items,
most are Chapter 2C-only or out of scope (v2-tables, table OIDs) per the audit
and could be closed with a resolution if the user agrees; **0292** is published
under a tentative override that only needs confirming.

### Where the corpus is

| | |
|---|---|
| Tables | 798 |
| CodeSystems / ValueSets | 397 / 423 |
| Needs-decision | **1**: `0956` |
| Withheld on a ruling | 16 |
| Register | 58 items: 23 open, 35 answered |
| Tests | **615 pass**, 1 skips (the low-memory refusal test) |
| Last build | run 8, 2026-11-20: 17.5 min, 0 broken links, 3,290 errors (all but ~25 are the suppressed `designation.language` errors) |

### Things that will bite

- **`version-comparison` = `n/a` suppresses by being EMPTY, not absent.** Do
  not "tidy" it out of `vocabulary.xml`.
- **`vocab-ig/temp/` is cumulative;** `clear_stale_temp()` clears it before
  each `--publish`. If output contains something no step produced, suspect
  `temp/`.
- **"Publisher exited -9" is the OOM killer.** The build refuses below 12 GB
  available; the container is now 32 GB. Peak heap in run 8 was 3 GB.
- **Hand-stated counts are guarded by tests and drift with every ruling:**
  `index.md` route table, `known-issues.md` blocked list, the V2 Management
  briefing's numbers. Update them when a ruling moves a table.
- **`render_defect_review.py` CLASSIFICATION must not contain answered items**
  (test). Remove an item there when it gets a resolution.
- **The vocabulary register markdown and defect-review list are not
  regenerated by the build chain**: run `vocabulary_escalations.py` and
  `render_defect_review.py` after register changes.
- **`render_v2mgmt_briefing.py` prose is stale** (still says the
  reproduce-or-correct ruling is outstanding); only its counts were updated.
- **`git add -A tooling/scripts/` sweeps in structural-workstream files.**
  Stage vocabulary files explicitly.
- A background `cmd > log; echo exit=$? >> log` reports exit 0 regardless;
  read the log's `exit=` line.

### On hold, by the user

- **Remote builds** (`apptainer/remote-build.sh vocab`): dropped; it is out of
  date and must not be used as is.
- **Upstream reports** in `v291-extracted/upstream-reports/`: complete, not to
  be filed until the user asks (filing needs a reproduction procedure).
- **THO version:** staying on 7.3.0 (B4).

### Build

```
python3 tooling/scripts/build_vocab_ig.py            # preprocessing, ~25 s
python3 tooling/scripts/build_vocab_ig.py --publish  # + publisher, ~17 min
```

### Not ours — leave alone

Six untracked files belong to the **structural** workstream: three
`render_*` scripts in `tooling/scripts/`, two decision/comparison report HTMLs,
and `vocabulary-comparison-report.html`. **`render_metrics_summary.py` is
still undecided.**

## Session History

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

## 2026-10-15 — Session 9: six rulings, a fourth mechanism, and a status field nothing could write

One commit, `fb605979`, no build. Six new entries in
`docs/issue_resolutions.md` at session start; eleven more arrived while the
first six were being implemented and are **still uncommitted and unactioned**
— they are the next session's first job.

### What the rulings changed

Three tables stopped being published and three changed standing. **0954,
0957 and 0960 are suppressed** — all three were about to mint duplicates of
value sets that already exist, and 0954 and 0957 each carried the OID of the
artifact they duplicated. **0719, 0952 and 0959 are retired and point at
their replacements**, which needed a mechanism that did not exist. **0895 is
published** against the chapter, composing over the CMS coding page.
**9999 is excluded from the IG entirely**, taking the table count from 799
to 798.

### Why a fourth mechanism, and the distinction it turns on

The ruling covering 0954/0957/0960 and the one covering 0719/0952/0959 read
almost identically — *a correct value set already exists, use that* — and
they need opposite machinery.

For the first three the guide had not yet published anything, so not writing
the artifact closes the question. For the second three **THO already
publishes the value set**. Suppressing those would unpublish nothing; it
would only stop this guide saying anything about them, leaving three live
artifacts in the field with nothing pointing at their replacements. So
`RULED_SUPERSESSIONS` (ADR-0014) keeps the artifact, sets it `retired`, and
prefixes a version-less markdown pointer to its description.

**Version-less is an invariant with a test, not a style note.** The reviewer
cited `terminology.hl7.org/7.4.0/en/ValueSet-...` — the natural thing to
paste from a browser, and a link that rots at the next THO release, which is
exactly the failure the pointer exists to prevent. The test refuses a URL
with a version segment and refuses a rendered `.html` page.

### The defect found on the way, and why it was invisible

**THO has `ValueSet/v2-0719` retired, and this guide was writing it back out
as active.** The only artifact in the corpus whose status disagreed with
THO's, and the disagreement ran in the most damaging direction available:
un-retiring something a terminology authority had retired.

Two causes compounded. `status` sits in `COMPARED_VALUE_SET_FIELDS` and not
in `FILLABLE_VALUE_SET_FIELDS`, so a difference against THO was reported and
bumped the version — **the 4.0.0 increment on that artifact names `status`
among its triggers** — but never filled. And `add_common_metadata`
hard-coded `DEFAULT_STATUS`, so even a status settled in the plan could not
reach the XML. The pipeline noticed the problem every single run and had
nowhere to put the answer.

That is the part worth remembering: *the detection worked and the correction
was unreachable.* A reported difference that cannot be acted on looks
identical to one nobody has looked at.

### 0895, and being wrong in the record

I reported to the reviewer on 2026-10-14 that 0895 was blocked for a CLD
shape the guide does not build. **That was wrong.** The CLD is *all codes*,
which the guide builds routinely; the obstacle was the system URL all along.
The reviewer corrected it, and was right in more detail than I had found.

THO's `NamingSystem/presentOnAdmission` carries the CMS coding page as its
**preferred** URI and lists `CodeSystem/v2-0895` as a secondary identifier,
on the same OID Chapter 2C gives, with `CodeSystem/presentOnAdmission`
published complete with five concepts at the CMS URL — and THO's own
`ValueSet/POAIndicators` composing over it. Only `ValueSet/v2-0895` points
at the empty v2 canonical.

**Why this could not be derived:** two NamingSystems register that OID, and
`load_oid_index` loads them in sorted filename order letting the last win.
`NamingSystem-v2-0895.json` sorts after `NamingSystem-presentOnAdmission.json`
and overwrote it. The evidence was in THO and not in the field the resolver
reads — the same shape of trap as session 8's dangling-value-sets mistake,
where the distinction lived in a NamingSystem nobody was reading.

### 9999, and how a table reaches a page three ways

The ruling was "do not put 9999 in this IG at all", conditional on nothing
binding to it. Checked first: **1,187 bound fields across 731 distinct
tables** in the extracted segments and data types, no reference to 9999. The
same scan finds 7 bindings to withdrawn 0010 and 1 to 0188, so it does
detect bindings to dead tables where they exist.

Excluding it took three filters, which is the finding. It reached the
published IG through the write report, through the ledger's **own join
against the register** — its new resolution put it straight back — and
through the ledger's chapter index read from `vocabulary-index.json`.
`EXCLUDED_SECTIONS` now lives in `write_utg_xml.py` with the other modules
importing it, and a test checks no page carries an excluded section.

### Drift, again

Four authored numbers were wrong: `artifacts generated` (820 against a real
818), the kept-version count (819 → 817), and two on `index.md`. Two were
caught by the tests added in session 8. **The `index.md` ones were not** —
its route table had been authored with five routes and there are now seven,
so a new route adds a row no test knows to expect. That is the fourth
consecutive session in which authored numbers have rotted.
