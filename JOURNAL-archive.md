# Project Journal — Archive

Older session entries, moved out of `JOURNAL.md` to keep session-start context lean. Append-only; read on demand only — not loaded at session start.

The split moves as `JOURNAL.md` grows past ~600 lines. It last moved on **2026-12-11**, when Session 17 came across (appended at the bottom in date order, as the previous moves did). The active `JOURNAL.md` now keeps the three newest sessions (18 to 20).

---

## 2026-09-22 — The first ruling, and somewhere to put the next one

Two commits. The session had one piece of new information in it and spent the
rest of its time on what that information exposed.

### The ruling confirmed the code and changed the argument

The reviewer came back from the Rockville plenary with one decision: **TSMG,
via its members at the Terminology Infrastructure WG meeting, ruled that
reordering a code system's concepts is not a change and does not increment the
version.**

Checking before writing anything was the right order. `concepts_changed` has
compared concepts as a map keyed by code since the merge was written, with a
docstring saying why, and `_canonical_compose` sorts both sides; two tests
already locked both in. **So the ruling moved nothing.** No artifact changed,
no version number changed, and the 32 affected tables were already keeping
THO's version.

What it changed is the standing of the rule. The guide had been saying this was
"the one rule behind the version numbers that rests on a judgement rather than
a fact". It is now a fact, and the 32 tables keep THO's version on the policy
owner's authority rather than on our reading of the policy. That is worth more
than a code change would have been.

**The authority and the room are different things, and the record has to say
both.** The question was tagged TSMG in both registers; the briefing was
presented to the TI WG. Asking the reviewer which to record produced the
detail that settles it — TSMG members were in the room — and that distinction
is now a field rather than a footnote: `who` is the body with the authority,
`forum` is where it was given.

### There was nowhere to put an answer

Nothing had ever been answered, so nothing in the pipeline could represent an
answer. The question was being asked in four places and the merge report in a
fifth, all of them phrased as open.

The fix used a split the review pages already have. `render_review_pages` asks
one question of every section — *is this asking me for something, or showing me
what was decided?* — and routes on it. An answered question asks for nothing,
so it crosses that line on the strength of one key. `resolution` carries who,
forum, date, ruling and effect; all five are required, because an answer with
no attribution is not usable six months later, and `effect` is required
separately because "the committee agreed with what we were already doing" is a
different and more reassuring fact than "the committee has not been asked".

Items keep their number and their original text. The register is circulated,
and an item that vanished between two circulations reads as dropped rather
than settled.

**Two latent bugs surfaced, both of the kind that only fire once.**
`question_anchor()` returned `open-items.html#<id>` unconditionally — correct
while nothing had ever been answered, and wrong for every cross-link in the
guide the moment something was. And the page intro hard-coded "one is for TSMG,
the rest for V2 Management", which is wrong the morning after any meeting.
Both are computed now, and an audience with nothing open says so and links to
the answer rather than leaving a heading that reads as a dropped question.

### The briefing refresh turned into a numbers audit

With the V2 Management meeting the next day, the briefing was still dated
28 August and still described the resources as newly generated.

Re-dating it was the small part. The useful part was checking its numbers
against the build instead of carrying them forward, which found three wrong —
and one of them was not in the briefing at all but in the guide:

- **The guide's TSMG preamble said 23 value sets increment and 392 hold. It is
  22 and 393.** ADR-0012 removed an increment trigger in September and the
  authored sentence did not follow. It now points at the computed version table
  on `tho-merge` rather than restating it, which removes the drift permanently.
  The eleven description-only increments the same paragraph names were checked
  against the write report and are exact, each with `triggers: ['description']`
  and nothing else.
- **"355 tables with no code system block" is 362.**
- `5,540` codes is exactly right.

Those now have tests that read `tho-fill-report.json` and the extraction, so
the next drift fails a test instead of reaching a committee.

### Applying September's lesson to the other room

The TI meeting's lesson was that an ask with no route to the evidence fails on
a projector. The V2 Management briefing had the same gap, so both blockers and
the design question now carry their affected tables as chips and named links
into the pages holding the detail — in the HTML and in the Markdown twin, which
is what gets pasted into an agenda.

The link helpers moved down into `render_v2mgmt_briefing`, which
`render_ti_briefing` already imports from, rather than being copied. The TI
briefing's output was hashed before and after and is byte-identical, which
matters because it is a document that has already been presented.

**The link test earned itself immediately.** Four of the eleven tables behind
the concept-domain blocker have no ledger section — the merge found nothing to
report against them — and the first draft linked all eleven. Chips now resolve
against the ledger and render plain, with a note, when there is no section to
reach. A link into a section that does not exist drops the reader at the top of
a very long page, which is worse than no link at all.

### Noticed and deliberately not fixed

`render_ti_briefing.py`'s reordering ask has its conditional inverted — it says
answering *no* moves artifacts to "incremented", when *no* is what the build
does and changes nothing. The general-questions module has it the right way
round, and the room answered correctly regardless. It is left alone because the
briefing is dated and was presented, and editing it rewrites the record of what
was shown.


## 2026-09-21 — The ledger stops asking questions it already knows the answer to

Worked from the HL7 Plenary in Rockville in short stretches around the
Terminology Infrastructure WG meeting. Six commits, two builds, both clean.

### The reviewer read the ledger and found it was shouting

The report said 489 "Differences from THO", each row framed as something a
committee might have to adjudicate. Reading it in anger, the reviewer noticed
rows that "amount only to capitalization changes in the display value", and
then that the same applied to status `N` becoming `active`.

Counting bore it out, and the numbers were worse than the complaint: **287 of
489 were never questions.** 211 were THO carrying the V2 status letter where
this guide carries the FHIR status it maps to; 76 were the same words styled
differently. Only 202 were real, and they were being crowded out.

**Two things were wrong underneath the presentation, and neither was visible
from the page.**

The status ruling *already existed*. `INHERITED_STATUS_CORRECTIONS` has said
`N` reads as `active` since the merge was written, with a docstring explaining
why. But it is reached only by `correct_inherited_status`, which handles
concepts taken wholesale from THO — **one record in the corpus**. The 209
concepts both sides carry went through generic property comparison and came out
as unexplained differences. The same fact got two treatments depending on which
code path found it, and nothing anywhere said so.

And `is_editorial()` never reached concept level. It was recorded on
description, purpose and name — 14 records — while concept display and
properties got nothing. Worse, because `words()` lowercases, capitalisation
*would* have been swallowed into "punctuation" had the flag reached them,
losing the one distinction that turned out to matter.

So the fix was not a new idea, it was applying two existing ones consistently
and giving case a direction.

### The carve-out, and why it is not symmetrical

The reviewer chose to **publish THO's capitalisation** where THO is the more
capitalised side, rather than only reclassifying. That is a genuine exception
to chapter-wins and is recorded as **ADR-0012**. It is defensible because the
words are identical — the chapter loses nothing — and re-lower-casing a display
THO had tidied would make the artifact worse for no reason. Five displays,
tables 0203 and 0396. **No version moved**; both were already incrementing.

The reverse is deliberately *not* symmetrical, and this is the part worth
remembering. `tho-dropped` is ambiguous in a way `tho-added` is not: the one
real instance is THO correctly lower-casing "for" in *Sex Parameter For
Clinical Use*, which is an improvement — but the identical signature would be
produced by THO losing a proper noun. Only a person can tell those apart, so
they are surfaced rather than absorbed in either direction.

**Looking at the data kept the carve-out honest twice.** The seven case-only
differences were not all displays: one is a resource `name`,
`Hl7VSStateProvince` against `Hl7VsStateProvince`, where *ours* is arguably
right because VS abbreviates ValueSet. `name` is identity-adjacent and had to
be excluded. The reviewer then asked a sharper question — whether the casing
was the *only* thing driving that artifact's version — and the write report
answered it outright: table 0347 increments on `compose.include`, `name` **and**
`title`. Three triggers, so the condition did not bind and nothing changed.

### Then the briefing failed in the way documents do

The reviewer, holding the briefing in a meeting: the asks name a problem but
give no way to get to the evidence. That gap is invisible while writing and
expensive in the room — you read the question out, somebody asks "which
tables?", and you are hunting through 799 sections on a projector.

Every ask now carries its affected tables as links straight into the ledger.
The numbers are derived from the merge report rather than the prose:
0350/0351/0456/0895 for the value sets THO cannot expand, 0001 and 0719 for the
only two OID disagreements in the corpus, 0227 and 0719 for the descriptions,
0440 for the one concept carrying status `B`. A test resolves every link
against the built IG, fragment included.

### The orchestrator, and the snapshot it grew

`build_vocab_ig.py` replaced the build-order note that had been accumulating
constraints in this file for four sessions. The order is data — each step
declares what it produces and consumes, and `check_order()` refuses to run if
a step's inputs come from later. Re-deriving those dependencies from the
scripts rather than the note found the note incomplete: `render_review_pages.py`
needs the writer report as well as the divergences.

Two things fell out of it. **The chain takes 11 seconds** — the expense of a
build was always the publisher alone, and four sessions of caution about
running generators were misplaced. And running it end to end **reproduced the
committed tree with zero diff**, which is a stronger property than it was
written for.

That led to the snapshot. The publisher wipes `output/` on startup, so for
twenty minutes there is no readable IG, and after an interrupted run there is
none at all — the state this session opened in. `--publish` now refreshes
`output-snapshot/` **after a run that exits 0**, never before: snapshot-before
would happily preserve a half-finished build. It ran for real during the second
build, kept the IG readable throughout, and refreshed in 27.7 s.

### Two traps

`pgrep -f "http.server"` reported a server running when nothing was listening —
it matched the Bash tool's own wrapper. MEMORY documents this for the java build
check; the lesson is the pattern, not the command, and ACTIVE now says so.

And a near miss: the first cut of the ledger fix interpolated the count into a
heading. That number would have landed in the generated anchor and broken the
inbound link the first time it moved. Caught by reasoning about the anchor, not
by a test — and there is still no test that would catch the next one.

### Not done

The TI WG's actual feedback is not written down anywhere. That is the first job
next session and the only perishable one.

---

## 2026-09-20 — Built, verified, and briefed for Rockville

Three commits. The IG went from dark to built-and-checked, the last big
session-3 item closed, and the Terminology Infrastructure WG briefing is
written. Session ran against an airport clock throughout.

### The build answered every question the last handoff asked

Four checks were set, and the reason they were set is that the previous session
changed the *page set* rather than the content of a page. All four passed, and
two of them passed in a way worth recording.

**The error count fell by exactly 191** — 3479 → 3288 — against a prediction of
"~191" derived from the number of `conceptdomains` narrative links rewritten in
`3a6b1acd`. An exact match on a number derived independently is the strongest
evidence available that the fix reaches the published resource and is not
merely present in the source.

**The cross-links land on the right questions.** Broken links stayed at 0 across
625,068, but 0 broken links only proves the anchors *exist* — `question_anchor()`
raises on an unknown id, so a dangling link was already near-impossible. The
open risk was a link that resolves to the *wrong* question. Checked
positionally: the table-OID paragraph reaches question 6 and the reordering
paragraph reaches question 1, as specified.

Incidentally established: the question anchors render as `<a name="...">`, the
older form, which is why the link checker accepts them.

### S3-03: both numbers were right, which is why it survived three sessions

The item read "the two 'needs a second look' computations still disagree — table
index says 21 rows; the ledger says 97 changed + 73 register-named". The first
finding was that **those numbers were stale**; the tree said 20 and
96 / 101 / 14. The second finding was that the framing was wrong. They are not
two computations of one quantity that disagree. They are two different
quantities:

- the **index** counts *coverage* — does the right KIND of artifact exist at
  all (4 kinds: new to THO, in THO not here, dangling in THO, nothing anywhere);
- the **ledger** counts *content and governance* — does it differ from THO, does
  a register item name it, is someone still deciding.

Neither is a subset of the other: 15 of the 20 are in the ledger's union, 5 are
not, and 150 ledger tables are not in the 20. So there was nothing to
reconcile and no recompute to do. The defect was that both sections were titled
"tables that need a second look", so a reader met 20 and 165 and concluded a
page was broken.

Retitled both, each stating its own count, each pointing at the other's
*question*. Two details are worth more than the fix:

- **The index heading interpolated its count** (`The 20 rows...`). That number
  would have landed in the generated anchor, so the ledger's new inbound link
  would have broken the first time the count moved. Caught before shipping; the
  heading is now static and the count sits below it. Generalised into the ACTIVE
  section: never interpolate a count into a heading.
- **The cross-links deliberately do not quote each other's number.**
  `generate_table_index.py` cannot see the register or difference data, so
  quoting the ledger's total would have meant a new cross-script dependency and
  a figure maintained in two places — which is precisely the failure being
  repaired. Each page owns its own count.

Both links use authored anchors rather than publisher-generated heading slugs,
matching every other cross-page link in the guide. That pattern was chosen
before the build and confirmed by it: `<a id="tbl-0001">` survives verbatim.

### The briefing, and what was left out of it

`ec2df186` writes the Terminology Infrastructure WG briefing for the Monday
morning meeting, following the established pattern — authored in
`render_ti_briefing.py`, rendered to HTML with a Markdown twin, sharing
`briefing_style`.

The room already knows what a FHIR IG is and why this one exists, so there is no
background section. It makes three claims and shows where each is backed:
THO-additive, issues surfaced as classes, and an auditable record of both kinds
of imperfection.

**The walkthrough order is the one editorial argument worth defending.** The
merge page comes second, immediately after Home, because the per-table pages
only make sense once the reader accepts that we write into THO's *canonicals*.
Until then "96 tables differ from THO" reads as a fork rather than a merge.

**The asks are filtered rather than reprinted.** The guide carries 57 open items
and 7 general questions; the briefing argues five, plus one item that is not in
the register at all — **four THO value sets that compose from a code system THO
does not publish and therefore cannot expand**. That is a live defect in THO,
found by this work, not ours to fix, and this is the only room where raising it
is useful. Tables 0560 and 0292 are named but not argued: they are about what
Chapter 2C says and belong to V2 Management.

**Every figure is transcribed, not computed**, and the briefing says so in its
footer and states that the guide wins any disagreement. Authored prose goes
stale, and a committee document that quietly contradicts the IG three weeks
later is worse than no document.

### Two traps, one old and one new

`pgrep -f "http.server"` reported a server running when nothing was listening —
it matched the Bash tool's own wrapper. MEMORY documents this trap for the java
build check; the lesson generalises to any `-f`/command-line match, and the
ACTIVE section now says so rather than naming one command.

The second is the heading-interpolation bug above. It is recorded because it was
caught by reasoning about the anchor rather than by a test, and there is still
no test that would catch the next instance of it.

### The orchestrator, finally, and what it turned up

`build_vocab_ig.py` runs the seven preprocessing steps. The part worth keeping
is that the order is **data, not a comment**: each step declares what it
`produces` and what it `consumes`, and `check_order()` verifies every step's
inputs come from an earlier step. Get the order wrong and it refuses to start,
naming the input that would not exist yet — rather than failing seventeen
minutes into a publisher run, or, worse, succeeding by silently reading last
run's file.

The dependencies were re-derived from the scripts rather than copied from the
note, which was the right call: the note said `render_review_pages.py` needs
`generate_concept_domains.py`, and it does, but it also needs
`write_utg_xml.py`'s writer report, which the note never said. The hardest edge
is that `generate_table_index.py` reads `table-ledger.md` through
`load_ledger_anchors()`, so the ledger must precede the index. That specific
swap has its own test.

**Two things fell out of building it.**

The chain takes **11 seconds**. It had been treated as part of an expensive
build for four sessions; the expense was always the publisher alone. Nothing
was ever gained by hand-running a subset.

Running it end to end regenerated the committed tree with **zero diff**, which
makes the whole pipeline byte-for-byte reproducible from the corpus. That was
not previously known — it is a stronger property than the orchestrator was
written to deliver, and it is the thing that makes `--from` safe to trust.

A sizing note that briefly looked like a discrepancy: the generators report
**characters** and `ls` reports **bytes**. For `evidence.md` that is 1,787,012
against 1,790,805 — 3,793 bytes of multibyte UTF-8, not a change.

### Not done

The **orchestrator script** was deferred for three sessions and then written
at the end of this one — see the entry above it.

`cac6c77e` has not been through the publisher.

## 2026-09-10 → 2026-09-16 — The vocabulary IG builds: 821 resources, no canonical collisions

### Completed

**The IG exists and can be looked at.** `vocab-ig/` is a build root for this
workstream, separate from the v2+ structural IG at the repository root. The two
share the repository, the Apptainer image and `input-cache/publisher.jar`, and
nothing else. First full build: **821 resources in 31m19s, exit 0**, 4,932 HTML
pages, peak 4 GB.

**Zero canonical collisions.** The build loaded `hl7.terminology.r5#7.3.0` —
THO itself — alongside 821 resources authored at THO canonicals and produced no
duplicate-canonical errors at all. That was the premise the whole smoke test was
built to probe, and it now holds at full scale rather than across seven
resources. Commit `330d7c34`. 243 tests pass.

**The handoff understated what "run a full build" required.** It read as though
the config just needed copying from `smoke-test/`. There was no IG definition
covering the corpus at all: `smoke.xml` is named `hl7.v2plus.smoke`, marked
experimental, and points `path-resource` at a directory of seven hand-copied
files. Authoring the real definition was the task.

**Resources are staged, not authored.** `tooling/scripts/stage_vocab_ig.py`
copies the writer's output out of `v291-fhir/` into leaf directories under
`vocab-ig/input/resources/`. The copy is not incidental: `path-resource` is not
recursive *and* treats every file in a named directory as a resource, so
pointing it at `v291-fhir/` would feed the publisher `utg-write-report.json` and
`conceptdomains-divergences.json`. Staging does a full replace of each
directory, so a resource deleted upstream cannot survive and quietly reappear.

**Three pages were written, not just a stub**: Home (what the guide is, the
six-route table, the conceptdomains explanation), Provenance (what is
authoritative and what is deliberately not done), and Known Issues — which
exists so a reviewer can tell a pipeline defect from a defect we already know
about, including the ones reproduced from the chapter on purpose.

### Two defects fixed that would both have failed on postproc-g

**The rsync exclude `'utg'` was unanchored.** rsync matches a slashless pattern
against the basename at *any* depth, so it caught `v291-fhir/utg` — the entire
820-resource corpus. Verified with a dry run. The build would have **succeeded**
and published an IG containing only conceptdomains, with nothing anywhere
reporting a problem. That is the worst failure shape available. Now anchored to
`/utg`, with a comment at the array saying why.

**`-tx n/a` kills this build.** It is what the v2+ builds use, because
`tx.fhir.org` is unreachable from NIST, so it was the natural thing to carry
over — and it was carried over, and it broke the first attempt. This corpus is
value sets: `ValueSetRenderer.genInclude` dereferences the terminology client
while generating narratives, and with `-tx n/a` that client is null. NPE at
"Generating Narratives", ~57 seconds in. Removed from `vocab` mode. If NIST
blocks terminology, the fallback is to populate `input-cache/txcache` on a
networked machine and let rsync carry it up.

### The findings worth carrying

**Of 216 errors, 197 are not content.** 192 are one root cause — the
`conceptdomains` narrative linking to v3 code system pages this guide does not
contain (ActClass 97, RoleClass 60, EntityClass 26, ActMood 4, ParticipationType
3, ActCode 1) — and 5 are `tx.fhir.org` `validate-code: timeout` on UCUM and
LOINC codes. **The timeout messages read "The code 'x' is not valid in the
system"** and only the parenthetical distinguishes them from real defects; do
not report them as content without reading to the end of the line.

**`L&I` is unknown in THO's `v2-0203` v5.0.0**, referenced from ValueSet
`v2-0338`. This is the punctuation-code problem already open for UTG, now with
build evidence rather than inspection. It is also the single broken link in the
guide — the anchor `#v2-0203-L.38I` has nothing to point at.

**`EXP` is unknown in THO's `v3-ActMood`**, from ValueSet `v2-0725` — and this
may reopen a closed item. 0725 was registered last session as *already correct
by OID resolution*, changing no output. The build says one of its codes does not
exist in the code system that OID resolved to. The resolution may still be right
and the chapter's code list wrong, but "already correct" can no longer be
asserted without checking.

### Corrections taken during the session

- Added `-tx n/a` to the first build attempt on the assumption it matched
  postproc-g. The proven smoke-test command has no such flag; adding it
  introduced a variable the working configuration never had, and cost a build.
- Budgeted "an hour, and treat the real figure as unknown" for the build. It
  was 31 minutes at 4 GB peak, so **postproc-g is not needed for this IG** —
  which is the opposite of the conclusion the estimate was steering toward.
- Started an HTTP server to present the output without first checking that the
  container's ports are mapped or that `/workspace` is a bind mount of the
  project directory (it is, via virtiofs). Verified afterwards that the output
  has no XHR, no root-relative links and no ES modules, so `file://` loses
  nothing. *[Superseded 2026-09-16: the ports were unmapped then, but the
  meta-harness has since been changed to publish `$MOSH_PORTS`. Serving over
  HTTP now works — see the ACTIVE section. Do not re-derive "ports are not
  mapped" from this entry.]*
- Wrote a `pgrep`-based wait loop whose own command line contained the pattern
  it searched for. It matched itself, could never exit, and reported a finished
  build as "still running".

### Not done

The UTG briefing was not rewritten — it is the top of the next session's list
and now has one more piece of evidence behind it. The five structural-workstream
files remain uncommitted, untouched, and not ours.

---

## 2026-08-27 → 2026-09-10 — The canonical section was wrong; six findings registered

### Completed

**The reviewer walked the "tables needing a new canonical URL" list and
rejected almost all of it — correctly.** The section was computed by one crude
subtraction in `render_vocabulary_review_html.py`: a table that listed codes
and had no `CodeSystem-v2-<its own number>` in THO was declared to need a
canonical minted. That test only ever looks for a code system filed under the
table's *own* number, so **every table whose codes live in another authority's
code system tripped it**. It reported 18; the true figure is **2** (0411 and
0460), which matches the independent count reached on 2026-08-20.

**The writer already had this right for 16 of the 18.** The section no longer
recomputes anything — it reads `v291-fhir/utg-write-report.json`, so the report
and the generated resources cannot disagree. It now shows six routes with
counts (396 reuse their own THO canonical, 24 defer to another authority, 2
mint, 14 unsettled, 360 concept-domain-only, 19 THO code systems with no
chapter table) plus two detail tables giving, for each table, which code system
it resolved to and how.

**Six items added to the V2 Management register**, five previously unrecorded.
Register is now 24 items. Commit `6b01350c`. 243 tests pass.

### The findings worth carrying

**0567/0568 is a deprecation question, not a canonical question.** The
reviewer's framing, and it replaced mine: Chapter 2C deprecates both tables in
prose, but THO publishes `ValueSet/v2-0567` and `v2-0568` as live resources
with no deprecation marker, so **a consumer cannot tell that two of the four
are superseded**. The ask is whether a concomitant deprecation belongs in THO.
Secondary: both tables print the *replacement's* canonical as their own URI
(0567→`v2-0929`, 0568→`v2-0930`), and only the "THO's existing canonical wins"
rule stopped two pairs of resources claiming the same URL.

**0725 was already correct, by OID resolution.** The chapter omits the URI
entirely and gives only OID `2.16.840.1.113883.5.1001`, which THO resolves to
`CodeSystem/v3-ActMood` — the same URL the reviewer found independently in
THO's CLD. Registered as a technical correction that changes no output.

**0460/0411/0093 is the sharpest management item.** All three are `Type: User`
and the chapter treats them three different ways: 0411 and 0460 get minted
resources, 0093 is declared concept-domain-only and gets nothing. Nothing in
the chapter explains the difference. That contrast is the frame for the
user-defined-table question the reviewer did not know how to answer.

**0340's code grid holds code system identifiers, not concepts** — `CPTM` and
`HPC`, with citations to AMA and CMS. The table is concept-domain-only so
nothing is written, but the chapter is using the code grid for two
incompatible purposes.

**0459 is a hard stop**: code system given only as OID
`2.16.840.1.113883.6.301.9`, which nothing in THO or FHIR core resolves.

### Corrections taken during the session

- Claimed the 24 deferring tables were "each previously reported as needing a
  new canonical". Only 11 were — the old test also required enumerated codes,
  so it never saw the 13 that reference their codes intensionally. Caught and
  fixed before the final render.
- Asserted the reason for that as "THO publishes no same-numbered code system
  for them". Wrong reason for a right number.

### Out-of-scope discussion worth not losing

A long thread on V2 delimiter/escape corner cases (whether `MSH-2` may declare
`F`, `S`, `T`… as separators). Two **CH02 document defects** surfaced that are
recorded nowhere and belong to the structural workstream, not this one:

1. **The chapter calls the segment `FSH` in places** — not a typo but
   systematic: the field heading at §2.13.3 is literally "FSH-15 Security
   Classification Tag", and `BHS-15`'s conditionality predicate reads "any
   contained FSH-16 or FSH-17".
2. **Those same predicates invert the containment hierarchy.** A batch contains
   messages; a *file* contains batches. `BHS-15` referring to "any contained
   FSH/FHS" is backwards; `FHS-15` reaches for "any contained MSH-26" and skips
   the BHS level.

Also established, if it recurs: **no rule anywhere in CH02 requires the six
delimiters to be distinct from one another**, so `MSHFzzzzzF` is not
prohibited by any text — searched and confirmed.

## 2026-08-20 → 2026-08-24 — D17–D19; both committees briefed; the 18-canonical count corrected

### Completed

**D17 — the missing spaces after a period, ten of twelve restored.** D16 had
built the detector and repaired nothing, on the grounds that no authority in
the chapter licensed inserting a character. The user supplied that authority
directly. **The two dotted identifiers were deliberately not repaired** —
`Observation.Code` in 0396 and `…Reason.PurposeOfUse` in 0717, where a space
corrupts the name. They stay as published and the detector goes on reporting
them, because nothing in the text tells an identifier from a sentence boundary
and a detector that filtered would hide the next real one. Report went to **0
to decide, 0 to confirm**; tests 124 → 138; agreement held at 740/799.

One case worth remembering: **table 0719's site sits past one of the 14 known
LLM truncations**, so that correction fires in python-docx only. It created no
new pipeline disagreement because the value already disagreed. The other nine
fragments were verified in both corpuses first.

**D18 — what the IG actually is, which changed several answers.** The user
explained the framing: this is a *workspace* whose only destination is
integration into THO, establishing a corrected **v2 baseline** there because
THO's existing v2 content is more error-ridden than what we are preparing.

That reversed a recommendation made an hour earlier. I had argued against
authoring at `terminology.hl7.org` on namespace-squatting grounds; with the
destination known, that objection is void and authoring at the destination
canonical is strictly better — no interim URL, no migration, no mapping table.

Three consequences went into the ADR, two of which nothing in the code implies:
the output is **not** scoped to V2.9.1 (so no `2.9.1` in `version`, and "HL7
Version Introduced" becomes a property), and **"THO already publishes it" is no
longer an argument by itself**. That last one has teeth — it is the stated or
implied rationale in D1's tie-break and in D8 and D11's reuse decisions. Those
hold on their own evidence, but the reasoning does not generalise, and D18 says
so explicitly so a later decision cannot lean on it.

**The 18-canonical count was wrong and is now corrected.** The long-carried
note said 18 tables "need minting". Checked against `tho-r5/`: THO has no
CodeSystem for any of the 18 but **does have a ValueSet for 10**, and each
one's `compose` names the real system. So the real scope is **2 new
CodeSystems** (0411, 0460), 3 ValueSet-only, 10 authored at an existing THO
canonical, 3 escalations. This also confirmed D11's rule generalises further
than expected — it covers not just external systems but tables borrowing
another v2 table's code system (0125→v2-0440, 0136→v2-0532, 0338→v2-0203).

Along the way: **0411 is a dangling canonical in a published HL7 standard** —
Chapter 2C prints `http://terminology.hl7.org/CodeSystem/v2-0411`, THO has no
such resource.

**Two committee briefings, both generated rather than hand-written.** The user
asked for HTML over Markdown for anything they read or share, and to be able to
find the important parts without digging. Both are authored in Python modules
sharing `briefing_style.py`, each emitting HTML plus a Markdown twin.

- **UTG** (`render_utg_briefing.py`) — item-by-item, four asks, an "if you read
  one thing" card at the top carrying every ask as a one-liner with jump links.
- **V2 Management** (`render_v2mgmt_briefing.py`) — a different shape for a
  different audience: minutes rather than an hour, and they own the *chapter*,
  so it is organised by **class of defect with counts**.

**D19 — three register items closed, and a process fix.** The user pushed back
on the V2 Management draft, correctly. Two of its three blockers were not
blockers: "all codes" in a CLD is ordinary FHIR, and the duplicate table pairs
are a deprecated/current pair each. A third item was wrong in the other
direction — 0093/0340/0451 are **conforming**, because the V3 requirements for
declaring a concept domain call for example codes.

Both of the false blockers were genuine register items carried from earlier
sessions; the error was *promoting* them without re-testing them. D19 records
the test: **an item is a blocker only if generation cannot proceed without the
answer AND the answer is not already determined by something we know.** The
register is where a question waits; a briefing is where a question has been
checked.

In their place, the briefing now carries the **five concept domains declared by
more than one table with a different definition each time**, with table numbers
and competing wordings inline rather than by reference. Pulling that data
surfaced two things nobody had noticed: **`Modality`'s emitted definition is
0259's, which says the table was removed from the standard as of 2.7** — we are
publishing a withdrawn table's wording as the live definition — and
**`VolumeUnits` is declared by three tables**, two of which are the
deprecated/current pair.

### Meeting outcomes

**UTG subcommittee (2026-08-20).** Receptive. Canonicals and merge route
agreed. **Their curator said clean diffs are not something they rely on** —
the repo is already messy when anyone submits. That drops the byte-exact
round-trip test from a hard gate to optional and takes real work off the
critical path.

**V2 Management (2026-08-21).** Short. The briefing was corrected before it
went in; the two surviving blockers are still owed.

### Why the specific shapes

**Items that came off the blocker list stay visible for one meeting.** A
question that silently disappears between drafts reads as a question that was
dropped, and anyone who saw the earlier version will look for it.

**The briefings are two documents, not one with two views.** UTG owns
resources and had an hour; V2 Management owns the chapter and had minutes. The
same material genuinely needs different organisation, and trying to
parameterise one document would have served neither.

**`MISSING_SPACE_CORRECTIONS` is a separate table from `MANUAL_CORRECTIONS`**
rather than more entries in it, so each change reports under the decision that
authorised it instead of inheriting D14's. Table 0396 now carries corrections
from both and demonstrates it.

### Corrections taken during the session

- Argued against THO canonicals on squatting grounds before knowing the IG's
  destination; reversed once the user explained it.
- Promoted two non-blockers into a committee briefing. "All codes" should not
  have survived my own review — composing a whole code system in a CLD is
  bread-and-butter FHIR, and I carried the register's phrasing forward instead
  of checking it.
- Had the concept-domain-only tables backwards: treated example codes as a
  contradiction when the V3 requirements call for them.

### Commits this session

`4b9d22e1` D17 · `a3a003f8` D18 · `d8fb247d` `a618538d` UTG briefing (Markdown,
then superseded) · `1fb0be47` UTG briefing as HTML · `a817a61c` V2 Management
briefing + shared stylesheet · `87b4bf3f` D19 and the blocker cut.

### Still uncommitted, untouched, and not mine

Five files from the structural workstream — two renderers and three HTML
reports. They belong to `dev/framework`, not this branch. Left alone across
five sessions now.

---

---

## 2026-08-19 → 2026-08-20 — CH02C decision queue emptied (D10–D16); V2 Management register opened

### Completed

**Worked the reviewer's entire remaining queue over three rounds**, as ADR-0008
D10 through D16, and emptied it. The session began with 8 decide groups and 55
confirm groups; it ends with one new group nobody has seen yet and nothing else
outstanding.

**D11 — the seven empty-grid tables.** The user had analysed these in a lost
session and re-supplied their conclusions. Checking each against the source and
against THO turned up more than the grids: four tables need no CodeSystem at
all because their code system is external and Chapter 2C's own OID and URI
match a THO `NamingSystem` exactly (0347 → `ISO3166Part2`; 0929/0930/0932 →
`v3-ucum`), which is D8's MVX shape again and resolves five of Batch D's 26
tables. Two are concept domain only (0560, 0910). One, 0821, is a ValueSet over
three external systems where THO's `ValueSet/gender-identity` carries the exact
OID Chapter 2C prints.

**Three of the user's observations came out larger than stated, and the
evidence is worth keeping:**

- The wrong UCUM code system Full Name is not just 0930 — **all six**
  UCUM-backed tables carry `Donation Duration Units Code System`, and it is
  wrong in kind even on 0932, since the code system is UCUM.
- The `noObject`/`noDescription` placeholder is in **0560 as well as 0910**,
  and in **no other section of Chapter 2C**. Both are tables with no real code
  system, so the placeholder is a reliable marker of the condition — which is
  most of the argument for treating both as concept domain only.
- **Table 0821's blank grid is 6 rows × 5 columns, and THO's value set holds
  exactly five concepts.** A header plus five code rows. The grid was meant to
  carry those five and lost them in publication. That is a much stronger
  finding for V2 Management than "it is empty".

**D13 — the escalation register**, 12 items, five of them out of D11. Item 1 is
the one that matters: does publishing V2.9.1 "as published" extend to
publishing known errors? Table 0560 publishes time units under the name
Quantity Units and THO carries the same error; table 0931 publishes an invalid
UCUM code beside the valid one. **THO has already answered this question once,
by correcting rather than reproducing** — its `ValueSet/v2-0931` drops the bad
code and puts the history in the display text. So the two bodies have diverged
on the principle at least once, which is the concrete hook for the discussion.

**D12 — the 55 "invalid" symbolic names were never invalid.** The user was
right: the FHIR `code` type admits every character in them. Recorded with no
change to output, precisely because nothing changed and the false alarm would
otherwise be raised again.

**D15 — the non-ASCII character question, closed with evidence.** The user
asked what made me think German umlauts, `®` and `©` were problems. Fair: they
were already marked informational, but the section rendered under *Decide*
because two rows were unresolved, so the whole inventory read as a complaint.
Their test — do these appear in THO? — closed the two unresolved ones as well.
**All 14 characters in the corpus appear in THO**, and for `Ø` and the
non-breaking hyphen THO carries the identical text, not just the character.
The check is now automatic and only flags a character THO lacks.

**D10 and D14 — the text corrections.** D10 deletes a non-breaking space
against closing punctuation rather than spacing it out, clearing the `(M49) .`
D7 had introduced. D14 adds `MANUAL_CORRECTIONS` for 18 values the reviewer
decided one at a time, because the 14-change/5-leave split they drew is not a
pattern. Space before closing punctuation is now **20 → 0**.

**D16 — a detector for the missing space after a period**, the mirror image.
12 places, 7 tables, reported and never repaired.

**Two report fixes, both caused by the review itself:**

- **A change made under a recorded decision now renders as Decided.** The user
  pointed out that the report was asking for the same judgement twice — 1,469
  values' worth. `Confirm` now means changed-but-unreviewed and is empty.
- **Outstanding groups mark the site still in question.** The user twice
  decided about a defect visible in the *As published* column that a rule had
  already fixed — 0440's double space before a hyphen and 0952's double space
  between `elements` and `in`. Both cost a round trip. The mark makes the
  question unambiguous.

### Why it was done this way

**The register is authored once and rendered twice.** A committee will not open
a 1.6 MB HTML file, and a second hand-written copy would drift within a month.
`vocabulary_escalations.py` holds the data; the HTML report and
`vocabulary-v2mgmt-items.md` both come from it.

**Corrections match a text fragment inside a named table, never a location
path.** The two pipelines index coded content differently — the corrected value
in 0003 is row 348 to python-docx and 347 to the LLM — so a location key would
have corrected one corpus and silently missed the other. That is the same
failure D6, D7 and D10 each produced from a different direction.

**D10's failure was fixed in the comparison, not the rule**, and that is the
new part of the lesson. Deleting the non-breaking space on the python-docx side
moved table 0827 into the `content` bucket, which means "the two extractions
genuinely disagree". Widening the rule to ordinary spaces would have swept in
19 places nobody had decided about. The right answer was that the comparison's
notion of "same" was too narrow: whether a space sits against closing
punctuation is a spacing question by definition.

### Non-obvious context

- **Table 0440's `CNN` row publishes the same passage as its `NDL` row, in
  corrected form, but keeps `7.4.1.32-(OBR-32)` tight.** The user asked for
  spaces around that hyphen. Applied as instructed and recorded in the ADR,
  because it makes NDL internally consistent while diverging from its sibling —
  one line to reverse.
- **Table 0440 has other missing-space defects the corrections did not touch**:
  `OBX-5Observation`, `OM2-6.3and`, `and8.8.4.8`. Nobody has raised them.
- **0717's two entries are two different codes**, HIPAANOPP and HIPAAPsyNotes,
  each carrying the defect once — the user asked whether they were missing
  something, and they were not.
- **A correction fragment must be verified against the post-policy corpus.**
  Checking against the raw extraction says the 0440 fragment matches
  python-docx and not the LLM, which is wrong: D5 and D7 make them identical
  before corrections run.

---

## 2026-08-18 — CH02C text fidelity: six reviewer decisions applied as a shared rule chain

### Completed

**Walked the review report with the user and applied six text-correction decisions**, 1,092 values across 1,295 places. Each was the user's call on a specific group, not a rule the extractor invented; each is recorded per value and individually reversible.

- **D3, spaces after a period** (890 values, 1,089 places) in descriptive fields — the four `Description` fields plus `definition`, `comment` and `displayName`.
- **D4, three further collapses** — sentence ends where a closing quote or bracket sits between the period and the spaces (6), spaces after a comma (10), and every repeated-space run in `displayName` wherever it sits (66).
- **D5, dash spacing** (16 values) — a separator dash gets one space each side.
- **D6, the missing comma after `e.g.` and `i.e.`** (60 values), including the capitalised sentence-initial forms.

**Built `tooling/scripts/vocabulary_text_policy.py` as an ordered rule chain**, with 74 tests. Each rule reports its own count and its own before/after, so a change is attributed to the decision that authorized it rather than several rules landing in one undifferentiated bucket.

**Opened `v291-extracted/vocabulary-changelog.md`** as the durable ledger — one numbered entry per decision with its rule, scope, per-field counts, examples, downstream effects, and an appendix listing every affected table. Needed a `.gitignore` exception; it is authored content, not regenerable.

**Relabelled the review report's text groups** as "Text changed" versus "Text outstanding", so it answers what has been done and what is still open without the reader decoding rule names.

### Why the specific shapes

- **The policy is a shared module, not extractor code.** The python-docx-vs-LLM comparison has to apply the same rules to both corpuses; otherwise our own deliberate normalization is reported as a pipeline disagreement. Cross-pipeline agreement held at 739/799 through all six changes precisely because of this. The absorbed count (982 values equal only after the policy) is stated in the comparison report rather than dropped.

- **The dash rule adjusts spacing and never inserts it.** The user asked whether "a single space before and after every dash" was ever inadvisable. It is: 1,843 of the 2,516 dashes in Chapter 2C prose have no space on either side and are inside `HL7-defined` (387×), `ICD-10`, `UB-04`, `OBR-32` and URL path segments. Even the narrower "where a space already exists on one side" version breaks negative temperatures (`-16 to -20`), the German suspended hyphen `Operationen- und` (15×), `+/- 2 degrees`, and dashes dangling before a line break. The user chose the one-sided version with hand-built exclusions after seeing the evidence, and a seventh exclusion was added after the first run showed `not -conformant` and `Emergency -stop` becoming worse, not better. Every exclusion is structural rather than a list of table numbers, so it survives a source change.

- **`displayName` gets every run collapsed; descriptions do not.** A display name is a short label, so no run of repeated spaces in one can be meaningful. That argument does not extend to a multi-sentence description, where a double space between two words may be evidence of something a reviewer should see — which is why 143 values remain outstanding, all in prose fields.

- **Rule order encodes attribution.** The period, sentence-close and comma rules run before the display-name sweep, so a change lands under the most specific decision that authorized it. That is why the display-name rule reports 66 rather than 74.

### The finding worth carrying forward

**D6 is the first rule that edits prose rather than whitespace, and it immediately broke a comparison the whitespace rules never touched.** Inserting a comma made 6 concept domains differ from THO by nothing but that comma, inflating `definition_differs_from_tho` from 5 to 11. Fixed by applying the shared policy to THO's text before comparing — the same both-sides principle the cross-pipeline comparison already used. `CodeSystem-conceptdomains.json` came out byte-identical to before.

The general lesson, recorded in ADR-0008 D6: whitespace-only rules are forgiving because most comparisons already fold whitespace. Character-level rules are not. Every comparison in this project now has to be asked whether the other side is subject to the same policy.

### Corrections taken during the session

Two scope questions were resolved by asking rather than guessing, and both changed the work: "description elements" turned out to mean all prose fields including `definition`, and the dash rule needed narrowing from the literal instruction. A third judgement — including the 13 capitalised `E.g.`/`I.e.` sites — was made without asking, since leaving them would have produced an obvious inconsistency within the same sentences.

### Commits this session

On `dev/framework`, **pushed to origin** (`2b38100a..4dd40dbc`):
- `88933379` — Collapse spaces after a period in Chapter 2C descriptive text
- `4dd40dbc` — Add five more Chapter 2C text corrections; restructure policy as a rule chain

The five previously-unpushed commits from the prior session went up with them.

### Still uncommitted, untouched, and not mine

`tooling/scripts/render_message_structures_html.py`, `tooling/scripts/render_three_way_html.py`, `v291-extracted/message-structures-decision-report.html`, `v291-review/three-way-comparison-report.html`, `vocabulary-comparison-report.html` — all dated 2026-06-19, predating this workstream. Flagged to the user three times now; left alone.

---

## 2026-08-17 → 2026-08-18 — CH02C vocabulary: dual-pipeline extraction, concept domains, ADR-0008

### Completed

**Staged THO as the canonical-URL reference.** Downloaded `hl7.terminology.r5` v7.3.0. Confirmed the user's `terminology.hl7.org/hl7.terminology.r5.tgz` link and `packages.fhir.org` resolve to the same artifact. Coverage against CH02C: 397 of the 415 code-bearing tables can reuse a published THO canonical; 18 need minting; 19 THO v2 CodeSystems have no CH02C table.

**Hardened the python-docx vocabulary extractor.** Made the fidelity policy explicit and enforced: strip leading/trailing whitespace and record it, preserve everything else and report it. Recovered three classes of silently-dropped data — Code System Version blocks headed `Version` rather than `Effective Date` (10 tables), a Table Metadata block headed `Table OID` (0227), and table 0827 whose heading uses an en dash. Fixed three latent data-loss bugs that were not yet firing: coded content now appends instead of overwrites, duplicate metadata blocks merge and report the collision, and code rows with content but no value are reported rather than discarded. Added `prune_stale_outputs()` after finding the corpus held 800 files for 799 sections.

**Built LLM vocabulary extraction and cross-validated the whole chapter.** CH02C has no caption styles, so the unit of extraction is the section, not the table — 799 calls instead of 3,791. Metadata blocks are modelled as ordered key/value lists so one-off keys like `THO URL` survive. Ran all 799 concurrently behind a warmed prompt cache in ~20 minutes for ~$11.60. Result: 739 tables identical in every compared field, 5,540 codes on both sides.

**Found a defect in the published document.** Tables 0685 and 0767 carry `Normal`-styled headings, which also drops them from the document's own table of contents. Both were absent from the corpus entirely and their content was being merged into 0684 and 0766, so those two tables were silently publishing the wrong OID, symbolic name and `where used`. The cross-validation surfaced it: the two pipelines disagreed on 0684 because python-docx's merge let the later block win while the LLM kept the first.

**Characterized the LLM's fidelity limits precisely.** Two systematic infidelities, both one-directional: typographic substitution (211 values) and intermittent truncation at a literal double quote (14 values, 53 of 71 quote-bearing cells came through fine). Both are LLM-side; python-docx is correct in every case.

**Built the HTML review catalog.** The user asked for HTML over Markdown and for issues to be categorized. `render_vocabulary_review_html.py` pulls the deviation ledger, the cross-check and the per-table `sourceIssues` into one page, grouped by what is being asked of the reader.

**Generated the concept domains CodeSystem.** 1,522 concepts at THO's canonical URL, version 4.0.0.

**Opened ADR-0008** with D1 and D2 decided and the remaining questions split into four dependency-ordered batches.

### Why

- **Dual-pipeline over single-pipeline** (user choice): the governing requirement is fidelity, and a single extractor's blind spots are invisible from inside it. It paid for itself immediately by exposing the 0685/0767 defect.
- **Preserve internal double spaces, strip only surrounding whitespace**: "obvious typo" is a narrow licence. Stripping surrounding whitespace cannot change meaning; collapsing an internal double space in a display name changes a published value. The conservative default is reversible; silent normalization is not.
- **Group deviations by kind and field** (user request): 375 identical double spaces in one field is one decision, not 375. The report counts decision groups and affected values separately for the same reason.
- **Superset, never subset, at THO's canonical URL**: shipping fewer concepts than THO at THO's URL would make concepts vanish for anyone loading both packages.
- **THO's definitions win on conflict**: 577 of 582 shared definitions already match Chapter 2C exactly, so deferring to THO costs almost nothing and keeps one coherent code system. All 5 exceptions are recorded and individually reversible.
- **Sectioned the LLM calls rather than tabled them**: CH02C's 3,791 tables are small and clustered under 799 headings; per-section calls cut cost roughly fivefold and give the model the context to classify sub-tables.

### Corrections taken from the user

Two claims in an earlier summary were wrong and have been fixed in the artifacts: a CodeSystem **supplement cannot add concepts** (only properties and designations), and the version bump is **routine major-version practice**, not a coordination dependency. The user is a UTG maintainer and TSMG member with the authority to extend this code system.

### Commits this session

On `dev/framework`, not pushed: `42ba81fd` (dual-pipeline extraction + fidelity ledger), `05aa5b2e` (HTML review catalog), `8c686d5e` (concept domains CodeSystem + stale-output pruning), `cfd4a6af` (ADR-0008), plus the correction commit.

### Still uncommitted, untouched, and not mine

`tooling/scripts/render_message_structures_html.py`, `tooling/scripts/render_three_way_html.py`, `v291-extracted/message-structures-decision-report.html`, `v291-review/three-way-comparison-report.html` — all dated 2026-06-19, predating this session. Flagged to the user twice; left alone.

---

## 2026-06-11 → 2026-06-12 — Full V2.9.1 three-way extraction + FHIR-vs-docx review registry

### Completed

**Pushed the 3 pending commits** — the prior session's PAT-rejection blocker was resolved; `dev/framework` is back in sync with origin through `2cbff521`.

**Extracted CH04A_Orders, then batch-extracted the remaining 13 chapters via LLM.** CH04A first as a high-value single test (28 tables, $1.19) — came back clean, validating last session's harmony-row fix on the doubled `Chapter|Chapter` columns. Then batched CH04, CH05, CH06, CH08, CH09, CH10, CH11, CH12, CH13, CH14, CH15, CH16, CH17 (the structural chapters; skipped CH01 intro + CH02C vocabulary). All exit 0, zero errors, batch cost ~$8.31, cumulative full-corpus LLM cost ~$13. The LLM corpus now covers all 17 chapters: 424 msg structures, 191 segments, 83 data types — matching python-docx counts.

**Built `tooling/scripts/compare_three_way.py`** — neutral peer comparison of python-docx | LLM | FHIR StructureDefinitions. Reuses the existing FHIR extractors (`extract_fhir_fields`, `extract_fhir_components`). Per element/dimension it classifies the agreement *configuration* (agree / 2-vs-1 split / 3-way split / coverage gap) without declaring any source authoritative; a 2-vs-1 split names the outlier as the one to **examine against source `.docx`**, explicitly not "the wrong one." Uniform normalization across all three (notably binding zero-padding `00104`≡`104`, which initially produced 3109 false segment splits — fixed via `norm_binding`).

**Built `tooling/scripts/review_registry.py`** — the systematic FHIR-vs-docx delta tracker the user asked for. Subcommands: `build` (reconcile `registry.json` from the comparison, idempotent — preserves authored decisions, refreshes observed values, marks vanished deltas stale, keeps resolved), `worklist` (group findings into walkable decision blocks), `ingest` (parse user decisions back, expand group→per-field, require rationale), `apply [--write]` (auto-apply `fix-fhir`/`fix-both` resolutions to the SDs, stamp `implemented_in`), `changelog` (deviations-only ledger sectioned by direction). Registry has 222 findings → 37 worklist groups. Round-trip TESTED end-to-end: filled BPX group → ingest (22 resolved) → apply --write (placeholders `BPX-1`→`Set ID – BPX` etc.) → changelog → rebuild correctly recognized the fix and did not re-flag. Reverted the BPX test edit afterward (it was a smoke test, not a user-authorized decision).

**Dominant finding:** 18 segments (SAC, BPX, INV, BTX, TCC, BUI, TCD, CNS, EQU, ECD, EQP, NDS, SID, CNN, ECR, ISD, DST + QPD partial) have FHIR field `short` set to a positional placeholder (`BPX-1`) instead of the real field name. Both extraction pipelines independently carry the real names — strong corroboration this is a fix-fhir defect, not a source ambiguity. This collapses ~191 raw `name` splits into ~18 group decisions.

### Why

- **docx as source, not authority** (user's framing): a 2-vs-1 split where two pipelines agree could still be two pipelines sharing a blind spot; and FHIR-vs-docx differences can be the SD *correcting* a docx error, since the SDs are the next standard iteration. So the registry records direction + rationale per resolution rather than presupposing which side is right, and the change ledger doubles as a record of docx defects for the next iteration.
- **Group-level worklist over per-finding**: 222 individual decisions would be unusable; 37 groups (structure+dimension+outlier) make it walkable. The 18-segment placeholder issue is one pattern, not 191 judgments.
- **registry.json tracked, worklist/apply-report ignored**: registry.json is authored content (decisions + rationale) — must survive in git. The worklist and apply-report are regenerable views. The change ledger is durable output, tracked.
- **Auto-apply on resolve** (user choice): resolving a `fix-fhir` entry feeds straight into `apply --write`, which patches the SD and stamps provenance — fast throughput, with the dry-run default and the changelog as the audit trail.
- **Deferred normative-prose capture** (user choice): descriptive prose below tables doesn't affect structural identity, so it's pinned for after the structural review.

### Commits this session

On `dev/framework` (pushed): the 3 previously-pending commits (`a6ac6ebf`, `877b19e8`, `2cbff521`) — now on origin.
Uncommitted at handoff: `compare_three_way.py`, `review_registry.py`, `three-way-comparison-report.md`, `registry.json`, regenerated `comparison-report.md`, `.gitignore` update. See ACTIVE for the list. Tooling/data only — none needs to reach `main`/`build` until SD edits are applied.

### Relevant context for next session

- **The `v291-extracted/` and `v291-llm/` corpora on disk are the post-full-extraction versions** (gitignored). Re-running either extractor regenerates them; the comparison reads them directly.
- **`apply` only handles name / data_type / optionality** so far. length / conf_length live in nested FHIR extensions — `_apply_to_element` returns None for those (they'll show as `no_op` and need a manual pass or a future extension to the applier). Only a handful of findings are in those dimensions.
- **The registry reconciles by deterministic finding id** (`SEG-BPX-001-name`). Re-extracting a chapter and re-running `build` updates values without churning ids or losing decisions.
- **Two trackers, complementary**: `v291-review/registry.json` = element-level (segment fields, data-type components); `v291-extracted/v2mgmt-review-report.md` = message-structure-level + policy questions. Don't merge them.

---


## Project Started - 2026-02-25

**Initial Goal:** Transition the HL7 V2 standard from Word documents to a computable FHIR IG representation, with AsciiDoc as a transitional authoring layer and Ruby-based preprocessing.

**Key Decisions Made:**
- Ruby for preprocessing pipeline (developer's primary language)
- AsciiDoc as transitional authoring format (easier for non-technical editors than HTML/Markdown)
- FHIR R5 StructureDefinitions as the target representation
- Standard (unmodified) FHIR IG Publisher for final publication
- Domain-centric content organization replacing legacy chapter structure
- GitHub for content management and editor workflow
- Existing FHIR resources (~1,779 JSON files) are the starting point — not re-converting from Word
- Custom AsciiDoc editor application deferred; GitHub's built-in editors for now

- Editor-friendly navigation structure shorthand is deferred — `v2plus.xml` page definitions are sufficient for now; will backfill when a roadblock arises
- AsciiDoc front matter attributes already indicate FHIR resource mapping targets for many files
- AsciiDoc-to-destination mapping is typically 1:1 but must support 1:many (reusable snippets)
- `website/v2plus-navigation.adoc` is an editor aid for finding content, NOT the publication structure definition

**Initial State:**
- Repo contains initial conversion of V2 data structures to FHIR resources
- AsciiDoc content exists in `website/` directory
- Ruby tooling exists in `tooling/` directory
- Custom IG Publisher template in `template/`
- IG Publisher wrapper scripts (`_genonce.sh`, etc.) are standard/unmodified
- IG does not yet successfully build end-to-end

---

## Terminology Placeholder Replacement - 2026-02-25

Replaced all 1,110 `file:///` Word document references across 211 FHIR JSON files with `{{v2-table:XXXX:Name}}` placeholders (ADR-0003). Zero references remaining. Script at `tooling/scripts/replace_word_refs.py`.

These placeholders will be batch-replaced with real terminology URLs once the V2 table reorganization (value sets, code systems, concept domains) is finalized by the terminology team.

---

## Legacy Content Audit Results - 2026-02-25

**Key findings from `docs/legacy-content-audit.md`:**

| Issue | Scope | Action Needed |
|-------|-------|---------------|
| `file:///` Word paths | 1,070 in 211 files (segments + complex data types) | Automatable cleanup — need to decide replacement format |
| FIXME descriptions | 727 in 713 files (696 in messages alone) | Content gap — need descriptions from V2 spec |
| Null definitions | 195 in 194 files (segment-level) | Content gap — need segment descriptions |
| `[tabset]` blocks | 259 in 255 files (technical specs) | Toolchain dependency — processor needs real implementation |
| `[message_structure]` blocks | 15 in 3 files | Minor — only used in queries examples |

**Decisions:**
- The `file:///` references all point to V2 Chapter 2C Code Tables. Most reference table anchors like `#HL70127`. The replacement should convert these to proper IG cross-references to the published terminology.
- The 696 FIXME message descriptions are a known content gap, not a tooling bug.
- The `[tabset]` processor is critical — 255 technical spec pages depend on it for message structure rendering.

---

## First Successful IG Publisher Build - 2026-02-25

**Milestone:** End-to-end pipeline working. Data types subset builds successfully.

**Build stats:** 1,985 output files, 5 min 54 sec, 8,446 QA errors (expected — missing value sets and broken cross-refs due to subset).

**Environment setup (user-local, no root):**
```bash
export PATH="/home/claude/bin:/home/claude/jdk/bin:/home/claude/ruby/arm64/bin:$PATH"
export JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
export LD_LIBRARY_PATH="/home/claude/ruby/arm64/lib:$LD_LIBRARY_PATH"
export RUBYLIB="/home/claude/ruby/arm64/lib/ruby/3.1.0:/home/claude/ruby/arm64/lib/ruby/3.1.0/aarch64-linux"
export GEM_HOME="/home/claude/.gems"
export GEM_PATH="/home/claude/.gems:/home/claude/ruby/arm64/lib/ruby/gems/3.1.0"
```

**Versions:**
- OpenJDK 17.0.9 (Eclipse Temurin, aarch64)
- IG Publisher v2.1.1 (updated from v1.6.18)
- Ruby 3.1.4, Jekyll 4.4.1

---

## Session Handoff - 2026-02-25

### Completed This Session
- **UADF initialization:** Created all project files (CLAUDE.md, spec.md, blueprint.md, TASKS.md, JOURNAL.md, ARCHITECTURE.md, ADRs)
- **TASK-001 (COMPLETED):** Audited all 24 Ruby files in `tooling/`. Created `docs/tooling-audit.md`. Fixed critical bugs. Created Gemfile. Replaced ER7 block processor with literal blocks (ADR-0002, 351 blocks across 53 files).
- **TASK-002 (COMPLETED):** Defined representative resource subset (74 files) around ADT^A01. See `docs/representative-subset.md`.
- **TASK-003 (COMPLETED):** Installed Java 17, Ruby 3.1.4, Jekyll 4.4.1. Updated IG Publisher to v2.1.1. First successful build: 1,985 output files in ~6 min. 8,446 QA errors (expected — subset).
- **TASK-004 (COMPLETED):** Documented pipeline flow in `docs/pipeline-flow.md`. Identified key gaps.
- **Legacy content audit (team task):** Documented in `docs/legacy-content-audit.md`. Found 1,070 Word file references, 727 FIXME placeholders, 195 null definitions, 259 tabset block dependencies.

### Current State
- Branch: `main` (all work is planning/documentation so far)
- Build: Working end-to-end (data types subset)
- Blueprint: Approved (7 phases, 36 tasks)
- Phase 1: COMPLETE (all 4 tasks done)
- Team mode: ENABLED

### Next Steps
1. **Phase 2:** Begin AsciiDoc processing completeness (TASK-005 through TASK-008)
2. **Phase 3:** Cross-reference resolution / auto-linker (TASK-009 through TASK-016)
3. Decide on replacement format for `file:///` Word references in FHIR definitions
4. Implement real tabset block processor (255 technical spec pages depend on it)

### Open Questions / Blockers
- What format should `file:///` Word references be replaced with? (e.g., IG cross-reference syntax, plain text, anchor-only?)
- Tabset block processor needs real implementation — 255 pages depend on it
- 696 message descriptions are FIXME — is there source content to populate these from?
- Strategy for enabling more resource types in builds (uncommenting paths in v2plus.xml will include ALL resources of that type)

### Relevant Context
- Java, Ruby, Jekyll are installed in user-local paths (see environment setup in JOURNAL.md above)
- IG Publisher v2.1.1 is current
- The local template at `template/` requires Jekyll for HTML generation
- Build QA report at `output/qa.html`

---

## Session 2 Progress - 2026-02-25

### Phase 2 Research Completed

**TASK-005 (COMPLETED):** Mapped all 814 AsciiDoc files to IG output destinations. See `docs/content-mapping.md`.
- 512 files → StructureDefinition injection (72 data types + 440 components via `[datatype-definition]` blocks)
- ~290 files → pagecontent (257 technical specs + 6 domain pages + 24 subdomain pages)
- ~3 files → includes
- 10 gaps identified (missing primitive sources, undefined tabset rendering, etc.)

**TASK-008 (COMPLETED):** Documented safe AsciiDoc features. See `docs/asciidoc-features-guide.md`.
- Categorized all features as Safe/Build-only/Avoid
- 4 custom Ruby extensions identified (CaretPreprocessor, TabSetBlockProcessor, SectnumoffsetTreeprocessor, message-structure)
- None work in Asciidoctor.js

**TASK-009 (COMPLETED):** Surveyed all cross-reference patterns. See `docs/xref-patterns-report.md`.
- 366 working xrefs, 159+7 broken file:/// and Windows path references, 13 broken Word bookmark anchors
- ~4,393 unlinkable V2 construct mentions in prose (segments, fields, data types, message types)
- Prioritized recommendations for strip-and-relink strategy

### AsciiDoc Word References Eliminated

Replaced all 167 broken `file:///` and bare Windows path references across 146 AsciiDoc files:
- 159 automated via `tooling/scripts/replace_adoc_word_refs.py` (same `{{v2-table:XXXX:Name}}` convention as ADR-0003)
- 2 manual fixes for ISO table references (MOP-3, MO-2)
- 6 manual fixes for broken segment links in I19.adoc, I22.adoc (from German author's machine)
- Zero `file:///` references remaining in `website/` directory

### Phase 2 Complete

**TASK-006 (COMPLETED):** StructureDefinition injection pipeline. Script at `tooling/scripts/inject_definitions.py`. 17 tests passing. Extracts `[datatype-definition]` blocks, maps via `:code:` and component numbering. Handles the `"defintion"` typo in JSON. Pipeline ready for future use (existing JSON already has content from Word).

**TASK-007 (COMPLETED):** Pagecontent conversion pipeline. Script at `tooling/scripts/generate_pagecontent.py`. Discovers 286 pages from `website/domains/`. Generates XHTML in IG Publisher format. Basic Python converter — full fidelity needs Asciidoctor Ruby.

### AsciiDoc Word References Eliminated (continued from TASK-009)

Also cleaned up remaining broken references:
- Replaced 159 `file:///` refs in AsciiDoc with `{{v2-table:XXXX:Name}}` placeholders
- Fixed 2 ISO table references (MOP-3.adoc, MO-2.adoc)
- Fixed 6 broken segment links from German author's machine (I19.adoc, I22.adoc)
- Zero `file:///` or bare Windows path references remaining in `website/`

### SD Injection Mechanics Understood

Analyzed CWE.adoc ↔ CWE.json mapping:
- Root element uses `"definition"` (correctly spelled) — 71 files
- Component elements use `"defintion"` (typo, missing 'i') — 440 occurrences across 69 files
- AsciiDoc `:code:` attribute → JSON filename (lowercased)
- Component numbering: `CWE-1.adoc` → `element.id == "CWE.1"` in JSON
- `[datatype-definition]` block text maps to element's definition field

## Session 3 — Phase 3 Complete (Cross-Reference Resolution)

### Phase 3 Results (TASK-011 through TASK-016)

**TASK-011 (COMPLETED):** V2 Construct Registry. Script at `tooling/scripts/build_registry.py`. Output at `tooling/registry.json` with 8,017 entries: 12 primitive types, 71 complex types + 448 components, 192 segments + 5,824 field entries (dual format: PID.3 and PID-3), 696 messages, 419 message structures, 355 events. One collision handled: PCE exists as both segment and event (segment wins). 26 tests.

**TASK-012 (COMPLETED):** Pattern Matcher. Script at `tooling/scripts/pattern_matcher.py`. Registry-backed matcher with `find_matches()` for plain text and `find_in_asciidoc()` for full AsciiDoc files. Skips ER7 blocks, code blocks, directives, headings, inline ER7 lines. False positive list of 33 codes for common English words (IS, DR, ST, ID, DT, RP, etc.). 42 tests.

**TASK-013 (COMPLETED):** Auto-Linker. Script at `tooling/scripts/auto_linker.py`. Replaces V2 references with `link:StructureDefinition-{id}.html[CODE]` format. Fully idempotent — second run produces zero changes. Preserves existing links/xrefs and `{{v2-table:...}}` placeholders. Dry run: 3,874 links across 394 files. 22 tests.

**TASK-014 (COMPLETED):** Edge Cases. False positive list expanded to 33 codes. All block types skipped. Slash-separated refs (PID-3/MRG-1) match both sides. Italic refs match. PCE collision resolved. 7 edge case tests added.

**TASK-015 (COMPLETED):** Unresolved Reference Report. Script at `tooling/scripts/unresolved_report.py`. Output at `tooling/unresolved_references.md`. Found: 17 unresolved field refs (withdrawn QRD/QRF segments, component self-references), 31 unresolved messages (legacy ORM/ORR + Z-examples), 98 v2-table placeholders (161 occurrences).

**TASK-016 (COMPLETED):** Validation. 250 links correctly added across 6 representative files. Idempotency verified. 107 total tests passing. Published output verification deferred to TASK-024.

### Test Suite: 107 Tests Passing
- `test/test_build_registry.py`: 26 tests
- `test/test_pattern_matcher.py`: 42 tests
- `test/test_auto_linker.py`: 22 tests
- `test/test_inject_definitions.py`: 17 tests

### Current State
- Branch: `feature/006-sd-injection` (uncommitted work spanning TASK-006 through TASK-016)
- All Phase 1, 2, 3 tasks COMPLETE (16/16)
- Next: Phase 4 (FHIR Resource Completeness) — TASK-017 through TASK-022
- Auto-linker has NOT been applied to content yet (only dry-run tested)

---

## Session 4 — V2.9.1 Content Extraction - 2026-02-26

### Objective

Extract structured, machine-readable content from V2.9.1 Word documents to fill gaps in the existing FHIR resources (missing segment field names, empty data element definitions, data quality issues).

### What Was Done

**1. Extraction Planning** (`v291-extraction-briefing.md`)
- Documented extraction targets, output format, and technical approach
- Established three critical rules: never deduplicate (capture every instance separately), include provenance metadata on everything, preserve all associations between structures
- Word documents located at `/workspace/v2plus_docx/` (19 .docx files, chapters 1-17)

**2. Document Structure Analysis**
- Analyzed all Word documents using python-docx to identify table formats and heading styles
- Identified 5 distinct table types: segment field tables (9 cols), message structure tables (4 cols), acknowledgment choreography tables (4-6 cols), data type component tables (9 cols), query parameter tables (13 cols)
- Noted header inconsistencies (e.g., `ITEM#` vs `ITEM #` vs `ITEM  #`, `RP/#` vs `R P/#`)

**3. Extraction Script** (`tooling/scripts/extract_v291.py`)
- Built comprehensive Python extraction script processing 17 Word documents (skipping CH01_Intro and CH02C_Tables)
- Fuzzy header matching handles column name variations
- Dual representation for message structures: raw rows + parsed tree
- Full provenance metadata on every extracted item (sourceFile, chapter, sectionHeading, tableIndex, captionText)

**4. Extraction Results** (output in `/workspace/v291-extracted/`, gitignored)

| Category | Files | Details |
|----------|-------|---------|
| Segments | 175 | 2,806 fields with names (the critical missing data) |
| Message Structures | 389 | 179 unique IDs, 35 with multiple occurrences |
| Events | 143 | With acknowledgment choreography |
| Data Types (complex) | 71 | 450 components |
| Query Parameters | 24 | From CH03 and CH05 |
| **Total** | **802** | |

**5. Bracket Normalization** (`tooling/scripts/normalize_message_structures.py`)
- Normalized all bracket notation whitespace across 389 message structure files (2,220 normalizations)
- Fixed 7 malformed brackets: `[  OH3  }` → `[ OH3 ]`, `[ { PRT ] }` → `[{ PRT }]`, `[REL}` → `[ REL ]`, `{[ARV}]` → `[{ ARV }]`, `[SGT}` → `[ SGT ]`
- Standard form: `[ CODE ]` (optional), `{ CODE }` (repeating), `[{ CODE }]` (optional+repeating)

**6. Message Structure Discrepancy Analysis** (`v291-extracted/message-structure-discrepancies.md`)
- After normalization, 17 structure IDs have real discrepancies (225 field-level differences)
- Key findings:
  - **NMD_N02**: Two completely different structures (17 rows vs 5 rows) sharing same ID in CH14_AppMngmt.docx
  - **ACK ERR inconsistency**: CH05 defines ERR as `[ ERR ]` (optional, non-repeating) while all other chapters use `[{ ERR }]` (optional, repeating)
  - **Typo**: "Patient Advers Reaction" in ADT_A01 occurrence #1 (CH03, table 14)
  - **OH3 optionality**: `[ OH3 ]` vs `[{ OH3 }]` across ADT_A01 occurrences in CH03
  - **26 UNKNOWN structures**: Tables with event ranges (e.g., `C01-C08`) or template placeholders (`Znn`) that couldn't be assigned structure IDs
  - **Chapter reference granularity**: CH05 uses specific refs ("2.15.9") while others use generic ("2")

**7. Documentation and Tooling**
- `/workspace/v291-extracted/GUIDE.md` — comprehensive reference for JSON schemas, search patterns, cross-references (674 lines)
- `/workspace/v291-extracted/QUICK_START.md` — fast onboarding guide
- `/workspace/.claude/commands/search-v291.md` — `/search-v291` skill for natural language queries against extracted data
- `/workspace/v291-extracted/message-structure-discrepancies.md` — full discrepancy report with source locations

### Key Decisions

- **Model selection**: Opus orchestrates, Sonnet agents do heavy extraction work (cost optimization)
- **CH02C_Tables.docx skipped**: 3,791 tables / 9,317 paragraphs — value set extraction deferred to later session
- **CH04 and CH04A treated as separate chapters**
- **Bracket whitespace is not a discrepancy** — normalized to standard form
- **Malformed brackets fixed in extracted data** (not in source Word docs — those are errors in the standard)
- **Extraction output gitignored** — intermediate data, not checked into the repo

### Files Created/Modified This Session

**New files:**
- `tooling/scripts/extract_v291.py` — main extraction script
- `tooling/scripts/normalize_message_structures.py` — bracket normalization
- `v291-extracted/` — all output (802 JSON files + reports + documentation)
- `.claude/commands/search-v291.md` — search skill
- `v291-extraction-briefing.md` — extraction planning document

**Modified files:**
- `.gitignore` — added `/v291-extracted/` and `/v2plus_docx/`

### Not Yet Done

- **CH02C_Tables.docx** — value set / code table extraction (3,791 tables, deferred)
- **Cross-referencing** extracted data against existing FHIR resources in `input/sourceOfTruth/`
- **Injecting segment field names** into the existing FHIR StructureDefinition JSON files
- **Resolving the 26 UNKNOWN structures** — need to handle event range captions
- **Primitive data type extraction** — CH02A only has complex types; primitives may need different handling
- **Narrative text extraction** — field definitions, usage notes, chapter prose

### How to Resume

1. Read `v291-extraction-briefing.md` for extraction rules and context
2. Read `v291-extracted/GUIDE.md` for understanding the extracted data format
3. Read `v291-extracted/message-structure-discrepancies.md` for known issues
4. Use `/search-v291` skill to query the extracted data
5. The extraction script can be re-run: `python3 tooling/scripts/extract_v291.py`
6. Branch: `feature/006-sd-injection` (same branch as sessions 2-3)

---

## Session 5 — Primitives to Logical Models - 2026-03-03

### Objective

Convert V2+ primitive data types from FHIR primitive constraints to logical models, fixing IG Publisher hyperlinking and aligning with stakeholder feedback that the primary use case is publishing/maintaining the standard (not carrying V2 data in FHIR).

### Background / Stakeholder Input

User met with HL7 V2 Management Group. Key takeaway: interest in FHIR resources that could carry V2 messages, BUT this hinges on primitives being real FHIR primitive types in StructureDefinitions. Since IG Publisher doesn't handle V2+ primitives-as-constraints-on-FHIR-primitives well (no hyperlinking in tables), and the actual requirement is publishing/maintaining the standard rather than carrying data, the decision was made to represent V2+ primitives as logical models instead.

### What Was Done

**1. Backed up original primitives**
- All 12 original primitive-as-FHIR-constraint definitions saved to `/workspace/reference/primitives-as-fhir-constraints/`
- These are outside the `input/` tree so IG Publisher won't process them
- Available for future reference if the "carry data" use case ever becomes a priority

**2. Created abstract base type**
- New file: `input/sourceOfTruth/data-type/primitive/primitive-data-type.json`
- Analogous to `complex-data-type.json` — abstract logical model derived from `Base`
- URL: `http://hl7.org/v2/StructureDefinition/primitive-data-type`

**3. Updated profile**
- Modified: `input/sourceOfTruth/data-type/primitive/primitive-data-type-profile.json`
- Now enforces `kind: "logical"`, `derivation: "specialization"`, `baseDefinition` pointing to new abstract base

**4. Rewrote all 12 primitives as logical models**

| Type | Short Name | Key Constraint Preserved |
|------|-----------|-------------------------|
| ST | String | No leading whitespace, at least one non-WS char |
| NM | Numeric | 1-16 chars, optional +/-, digits with optional decimal |
| DT | Date | Format YYYY[MM[DD]] |
| DTM | Date/Time | Format YYYY[MM[DD[HH[MM[SS[.SSSS]]]]]][+/-ZZZZ] |
| FT | Formatted Text | May contain escape-sequence formatting commands |
| GTS | General Timing Specification | HL7 V3 GTS syntax |
| ID | Coded Value (HL7 Tables) | Must match HL7-defined code system |
| IS | Coded Value (User Tables) | Should match user-defined code system |
| SI | Sequence ID | Non-negative integer, 0-9999 |
| SNM | String of Telephone Number Digits | Optional '+' followed by digits only |
| TM | Time | Format HH[MM[SS[.SSSS]]][+/-ZZZZ] |
| TX | Text Data | Leading whitespace is significant (unlike ST) |

- All use `kind: "logical"`, `derivation: "specialization"`, self-referencing `type` URL
- All `FIXME` descriptions replaced with actual V2 standard descriptions
- Constraints from original files preserved in `description` and `definition` text
- `FIXME.DataTypes` category extension dropped (was a placeholder)
- All JSON validated with Python `json.load()`

### What Was NOT Done

- **Build not tested** — Java is not installed in this container instance (different from Sessions 1-3 which had Java at `/home/claude/jdk/bin/java`). User has 16GB Podman VM now. Needs to install Java or run build on Mac.
- **AsciiDoc content integration** — Was the other planned work item for this session but didn't get to it. Next session priority.
- **Segment type references not updated** — Segments reference primitives as `"code": "ST"` (short form). Complex types reference as `"code": "http://hl7.org/v2/StructureDefinition/NM"` (full URL). Both should continue to resolve correctly since the `id` values haven't changed. Needs build verification.

### Current State

- Branch: `feature/006-sd-injection` (same branch as sessions 2-4)
- No build test possible (no Java in container)
- All 14 JSON files validated
- Backup at `reference/primitives-as-fhir-constraints/`

### Next Steps (Priority Order)

1. **Install Java / test build** — Verify the logical model primitives work with IG Publisher. Check that segment tables hyperlink to primitive type pages.
2. **AsciiDoc content integration** — The main remaining work:
   - 814 .adoc files in `website/` with real domain content
   - Existing Ruby tooling converts .adoc → HTML locally
   - Gap: no pipeline connects website/ content → IG pages
   - `[tabset]` blocks are stubs — need real implementation
   - Script at `tooling/scripts/generate_pagecontent.py` generates XHTML but needs Asciidoctor Ruby for full fidelity
3. **Fix systematic data quality issues** across all source files (not just subset):
   - `valueInteger: false/true` → `0/1` in all 192 segment files and 419 message structures
   - Extension URL namespace: `http://hl7.org/fhir/StructureDefinition/optionality` → `http://hl7.org/v2/StructureDefinition/optionality`

### How to Resume

1. Read this journal entry
2. Read `SESSION-HANDOFF.md` for overall project context
3. Check if Java is available: `find / -name "java" -type f 2>/dev/null`
4. If Java available, test build: `PATH="/home/claude/bin:/home/claude/jdk/bin:$PATH" java -Xmx4g -jar input-cache/publisher.jar -ig . -tx n/a`
5. Branch: `feature/006-sd-injection`

---

## Session 6 — Data Quality Verification + AsciiDoc Integration Planning - 2026-03-03/05

### Data Quality Fixes — Already Done

Dispatched two Sonnet agents to fix the two known systematic issues:

1. **`valueInteger` booleans** (`false`/`true` → `0`/`1`): Scanned 693 files (192 segments + 418 message structures + 71 complex + 12 primitives). **Zero instances found.** Already fixed by prior sessions.

2. **Extension URL namespace** (`http://hl7.org/fhir/StructureDefinition/optionality` → `http://hl7.org/v2/StructureDefinition/optionality`): Scanned 1,801 JSON files. **Zero instances found.** All URLs already using correct `v2` namespace.

Both scripts saved for future use:
- `tooling/scripts/fix_value_integer.py` — with tests
- `tooling/scripts/fix_extension_urls.py`

### AsciiDoc Integration — Research and Planning

Did thorough research of the current integration state:

**Environment verified:**
- Ruby 3.2.10 works at `/home/claude/ruby/arm64/bin/ruby` (needs env vars)
- Asciidoctor 2.0.26 available (with `rainbow` gem)
- Java 17.0.18 available at `/home/claude/jdk/bin/java`
- Successfully tested `do.rb` on `A01.adoc` → produced 32KB HTML file

**Required Ruby environment variables:**
```bash
export LD_LIBRARY_PATH="/home/claude/ruby/arm64/lib:$LD_LIBRARY_PATH"
export GEM_HOME="/home/claude/.gems"
export GEM_PATH="/home/claude/.gems:/home/claude/ruby/arm64/lib/ruby/gems/3.2.0"
```
Note: Previous sessions used Ruby 3.1 paths (`3.1.0`). This container has Ruby 3.2 (`3.2.0`). The correct RUBYLIB path should use `3.2.0`.

**Key finding from research — AsciiDoc files fall into 4 categories:**

| Category | File Count | Destination | Action |
|----------|-----------|-------------|--------|
| Data type definitions | 72 | StructureDefinition injection (resource `description`/`definition`) | Already handled by TASK-006 inject_definitions.py |
| Data type components | 440 | StructureDefinition injection (element `definition`) | Already handled by TASK-006 |
| Domain/subdomain pages | ~32 | Pagecontent (standalone IG pages) | Need pipeline |
| Technical specs | ~257 | **UNDECIDED** — could be pagecontent OR resource injection | Blocked on IG template understanding |
| Include-only files | ~13 | Included by other .adoc files, NOT standalone pages | No action |
| Navigation/editorial | ~4 | Not published | No action |

**The critical open question:** Where do the ~257 technical spec .adoc files go?

Each tech spec (e.g., `A01.adoc`) describes a message event. There are also 356 FHIR event resources (e.g., `events/A01.json`). The IG Publisher auto-generates a page for each FHIR resource (`StructureDefinition-A01.html`). The question is:

1. Does the .adoc prose become a **standalone pagecontent page** (separate from the resource page)?
2. Does it get **injected into the FHIR resource** so the IG Publisher renders it on the resource page?
3. Some combination?

This depends on understanding the **IG Publisher template** — specifically how the template controls what appears on resource pages and how to inject narrative content. The user created a new Claude Skill about IG templates (in a separate session) that should help answer this.

### What Was NOT Done

- AsciiDoc content was NOT integrated — blocked on the template question
- No builds were run
- No commits made
- Plan was drafted but not approved/executed

### Current State

- Branch: `feature/006-sd-injection` (same branch as sessions 2-5)
- No new commits since Session 5
- Generated test file: `website/domains/administration/registration/technical_specs/A01.html` (from do.rb test — should be cleaned up or .gitignored)

### Next Steps (Priority Order)

1. **Use the IG template skill** the user created to understand where content maps in the IG Publisher output. Specifically:
   - How does the custom template (`template/`) control resource page layout?
   - Can narrative text be injected into resources so it appears on the auto-generated pages?
   - What's the right approach for technical spec content?

2. **Build the AsciiDoc→Pagecontent pipeline** for the ~32 domain/subdomain overview pages (these are definitely standalone pages regardless of the tech spec decision)

3. **Register pages in v2plus.xml** — auto-generate the `<page>` hierarchy

4. **Subset build test** — verify pages render correctly (data types + a few domain pages only)

5. **Handle technical specs** based on what the IG template research reveals

### How to Resume

1. Read this journal entry and SESSION-HANDOFF.md
2. The user has created an IG template skill — find it and use it to understand template mechanics
3. Key files:
   - `docs/content-mapping.md` — comprehensive mapping of all 814 .adoc files to destinations
   - `docs/pipeline-flow.md` — pipeline architecture
   - `tooling/scripts/generate_pagecontent.py` — existing (but incomplete) pagecontent generator
   - `tooling/asciidoctor/do.rb` — working Ruby Asciidoctor converter
   - `template/` — custom IG Publisher template (controls page layout)
4. Branch: `feature/006-sd-injection`

---

## Session 7 — Classic Tabs in Formal Views + Event Narrative - 2026-03-13

### Completed This Session

**1. Classic V2 Bracket Notation Tab in Formal Views** (commit `9d79e0e`)
- Built `render_classic_structure()` in `generate_message_pages.py` that converts FHIR cardinality back to V2 bracket notation (`1..1`→no brackets, `0..1`→`[ ]`, `0..*`→`[{ }]`, `1..*`→`{ }`)
- Created `local-template/content/assets/js/v2-classic-tabs.js` — discovers hidden content divs and injects them as tabs in the Formal Views jQuery UI tab set
- Tab order: Key Elements | Differential | Snapshot | Message Structure | ACK Choreography | Statistics/References
- Removed the "All" tab from Formal Views
- Subset build verified — tabs render correctly on ADT-A01 page

**2. ACK Choreography Tab** (commit `9d79e0e`)
- Moved ACK choreography content from inline on page into a Formal Views tab
- Modified `render_ack_table()` to wrap content in hidden div `#v2-ack-content`

**3. Event Narrative + Structure Link + MessageStructure Intros** (commit `baaa59d`)
- Added hyperlink at top of Message Structure tab: "The full structure definition for [name] is available on its own page."
- Integrated Asciidoctor to render event narrative content from `website/` .adoc files into message pages
- Added `render_structure_intro()` and generation loop for MessageStructure pages (e.g., ADT_A01-A)
- Fixed Asciidoctor UTF-8 encoding with `-E utf-8:utf-8` flag and explicit encoding in File.read
- Installed asciidoctor gem to `/tmp/gems` (writable location)

**4. Segment Definition Table Analysis** (saved to memory)
- User uploaded `Scratch/ABS_Segment_example.html` from NIST v2plusDemo as reference
- Analyzed segment JSON structure and extension metadata for building custom "HL7 Attribute Table"
- Saved full analysis to `memory/segment-table-planning.md`

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `baaa59d` — Add event narrative, structure link, ACK tab, and structure page intros
- Tests: Not applicable (no test suite for this work yet)
- Subset builds: ~19-20 minutes

### Next Steps
1. **Segment Definition Table**: Build custom "HL7 Attribute Table" tab for segment pages (see `memory/segment-table-planning.md`)
   - Reference: `Scratch/ABS_Segment_example.html`
   - Same pattern: Python generator reads segment JSON → renders table HTML in hidden div → JS injects as tab
   - Columns: Seq#, Data Element Name, DataType, Usage, Vocabulary, Cardinality, Item#, Length, C.LEN, Flags
   - Below table: per-field definitions (ABS-1, ABS-2, etc.)
2. **Two-pass IG Publisher build**: User's preferred approach for showing real FHIR rendering of message structures on message pages
3. **Data type page improvements**: Similar classic tab treatment

### Open Questions / Blockers
- How to show the message structure's FHIR rendering on the Message page (two-pass build, JS fetch, proxy, or link) — user prefers two-pass but hasn't confirmed
- Asciidoctor gem install to `/tmp/gems` is ephemeral — needs to be in `.claude-dev/provision.sh` or equivalent

### Relevant Context
- `template/` is regenerated every build — all customizations must go in `local-template/`
- IG Publisher strips `<script>` blocks from `-intro.xml` — use external JS only
- Asciidoctor needs `RUBY_ENV` with `GEM_HOME=/tmp/gems`, `GEM_PATH=/tmp/gems`, and `-E utf-8:utf-8` flag
- Build command: `export PATH="/home/claude/bin:/home/claude/jdk/bin:/home/claude/ruby/arm64/bin:$PATH" && export JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8" && ./_genonce.sh -tx n/a`

---

<!--
SESSION HANDOFF TEMPLATE (copy this for each handoff):

## Session Handoff - [DATE] [TIME]

### Completed This Session
- [What was accomplished]
...
-->

## Session Handoff - 2026-03-13 01:10 UTC

### Completed This Session
- Created `tooling/scripts/v2_utils.py` — shared utilities extracted from generate_message_pages.py (load_json, escape_xml, html5_to_xhtml, convert_adoc_to_html, write_xml_file, AnomalyLog, path constants)
- Refactored `tooling/scripts/generate_message_pages.py` to import from v2_utils
- Created `tooling/scripts/generate_segment_pages.py` — generates HL7 Attribute Table (Seq, Name, DataType, Usage, Cardinality, Vocabulary, Item#, Length, C.LEN, Flags) as a hidden div injected as a Formal Views tab
- Updated `local-template/content/assets/js/v2-classic-tabs.js` — added segment tab injection
- Updated `local-template/content/assets/css/v2plus.css` — added segment table styling (monospace columns, withdrawn field muting)
- Ran subset IG build and verified: PID and MSH segment pages render the HL7 Attribute Table tab correctly with all columns, links, and withdrawn field styling
- Committed: `c143dc3 Add HL7 Attribute Table tab for segment pages`
- Copied `output/` to `output-subset/` (2,718 files) per user request
- Ran `generate_domain_pages.py` which regenerated 31 domain/subdomain pages (modified but uncommitted)
- Updated SESSION-HANDOFF.md with full build procedure

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `c143dc3 Add HL7 Attribute Table tab for segment pages`
- Tests: Not run (no test infrastructure yet)
- Uncommitted changes: 31 regenerated domain pages from generate_domain_pages.py run, plus many untracked scratch/screenshot files
- **Not pushed** — no SSH key in container. Needs manual `git push origin feature/006-sd-injection`

### Next Steps
1. **Push the branch** (needs SSH key or manual push)
2. **Run full preprocessing** — `generate_segment_pages.py` (no --subset) for all 192 segments, `generate_message_pages.py` (no --subset) for all messages
3. **Run full IG build** — `java -jar input-cache/publisher.jar -ig ig.ini -no-sushi` (v2plus.xml is already the full config)
4. **Diagnose full build errors** — subset had 11,682 validation errors, many from missing cross-references that full build should resolve
5. **Testing infrastructure** — Set up pytest for v2_utils.py, generate_segment_pages.py, generate_message_pages.py

### Open Questions / Blockers
- No SSH key in container — cannot push to GitHub
- Full build duration unknown (subset takes ~18.5 min with ~83 resources; full has ~1,700)
- ORU-R01 has an illegal `<script>` tag in its intro that IG Publisher flags — needs investigation

### Relevant Context
- `v2plus.xml` and `v2plus-full.xml` are identical — the IG is already configured for full build, no file swap needed
- Data quality fixes (valueInteger booleans, extension URL namespace) already applied to ALL source files, not just subset
- `template/` is gitignored and regenerated every build from `fhir.base.template` + `local-template/` overlay — never edit template/ directly
- Asciidoctor gem needs reinstall on fresh container: `GEM_HOME=/tmp/gems /home/claude/ruby/arm64/bin/gem install asciidoctor`
- The `generate_message_pages.py` needs Asciidoctor for AsciiDoc narrative conversion; `generate_segment_pages.py` does not need it

## Session Handoff - 2026-03-13 09:15 UTC

### Completed This Session
- Fixed `v2plus.xml` to point to full resource directories (was pointing to `-subset` dirs)
- Fixed `Varies.json` id from `"..."` to `"Varies"` (caused Jekyll build failure)
- Ran full IG build with 8GB heap (`-Xmx8g`):
  - All phases completed: resource loading (14 min), template/HTML (2h 8min), spreadsheets (1h 8min)
  - Jekyll failed due to `...` in filenames from Varies.json — re-ran manually after deleting offending files
  - Final output: 26,236 files (16,005 HTML pages) in `/workspace/output/`
- Verified all custom tabs render correctly in full build:
  - PID segment: HL7 Attribute Table tab with all 40 fields
  - ADT-A01 message: Message Structure tab with bracket notation and segment hyperlinks
- Previous session work (already committed as `c143dc3`):
  - Created `v2_utils.py` shared utilities module
  - Created `generate_segment_pages.py` for HL7 Attribute Table generation
  - Updated `generate_message_pages.py` to import from `v2_utils`
  - Added segment tab to `v2-classic-tabs.js` and CSS to `v2plus.css`

### Current State
- Branch: `feature/006-sd-injection`
- Last commit: `85246d7 Fix full build: v2plus.xml directories, Varies.json id, domain pages`
- All changes committed and pushed to `origin/feature/006-sd-injection`
- Tests: Not run (no test infrastructure yet)
- Full build output in `/workspace/output/` (26,236 files)

### Next Steps
1. Commit and push uncommitted changes (v2plus.xml, Varies.json)
2. Set up pytest infrastructure for v2_utils.py, generate_segment_pages.py, generate_message_pages.py
3. Analyze full build validation errors (need to re-run with QA report preserved)
4. Review "FIXME" placeholders on message pages
5. Cross-reference verification in full build output

### Open Questions / Blockers
- QA report (qa.json, qa.html) lost when Jekyll re-runs manually — need to copy from temp before Jekyll or re-run full build cleanly
- Some message pages show "FIXME" text — need to investigate source
- GitHub auth workaround applied: credential helper script + SSH→HTTPS remote conversion (see `docs/moshpit-github-auth.md`)

### Relevant Context
- **CRITICAL CORRECTION**: Previous handoff stated "v2plus.xml and v2plus-full.xml are identical" — this was WRONG. Both pointed to `-subset` directories. Fixed now.
- Full build REQUIRES `-Xmx8g` Java heap flag — default 3-4GB causes OOM during spreadsheet generation
- Varies.json had `"id": "..."` which generated files with literal `...` in filenames, breaking Jekyll's Liquid include syntax
- Jekyll can be re-run manually: `cd temp/pages && jekyll build --destination /workspace/output`
- Full build takes ~3.5 hours (vs 18.5 min for subset)

## Session 2026-03-13 — Session continuity redesign, message page simplification, build safety
Restructured UADF session handoff protocol (SESSION-HANDOFF.md overwritten, JOURNAL.md append-only archive). Removed Message Structure and Key Elements tabs from message page Formal Views per stakeholder decision; added prominent structure link in intro text. Changed IG version to "2026". Created subset/full build separation: `ig.ini` defaults to subset (safe), `ig-full.ini` for full builds. Branch: `feature/006-sd-injection`. No commits (changes uncommitted).

## Session 2026-03-30 — V2 Vocabulary Extraction and Comparison

### Objective
Three-way comparison of V2 terminology: CH02C Word doc (published standard) vs Frank Oemig's terminology IG vs UTG/THO. Standards-level audit to identify gaps and path for merging good content into THO.

### Completed
1. **CH02C Vocabulary Extraction** — Built `tooling/scripts/extract_v291_vocabulary.py`. Extracted all 797 code tables from CH02C_Tables.docx. Each table includes concept domain, code system (OID/name), value set (OID/URI), table metadata, and coded content. Output: `v291-extracted/vocabulary/` (797 JSON files) + `v291-extracted/vocabulary-index.json`. Stats: 415 tables with codes, 5,540 total codes, 437 with code system OIDs.

2. **Colleague IG Analysis** — Cloned `frankoemig/hl7.v2.terminology.v291` to `/workspace/hl7.v2.terminology.v291/`. Contains 374 CodeSystems + 378 ValueSets. Table numbers in `codesystem-tableNo` extension. URL pattern: `http://terminology.hl7.org/v2plusvocab/CodeSystem/{id}`. Known issues: placeholder version history, German designations, 27 codes added beyond V2.9.1 (mostly German coding systems).

3. **Two-Way Comparison** — Built `tooling/scripts/compare_vocabulary.py` with status normalization (D↔inactive, B↔backward, N↔new, R↔retired are equivalent). Reports at `v291-extracted/vocabulary-comparison-report.{json,md}`. Key findings:
   - Colleague's 374 tables are a perfect subset of CH02C's 797
   - 41 tables with coded content missing from colleague (notable: 0125 Value Type/78 codes, 0203 Identifier Type/140 codes)
   - 382 missing tables expected (concept-domain-only, external)
   - 340 codes in CH02C not in colleague (49 tables)
   - 174 codes in colleague not in CH02C (8 tables, mostly German additions in 0396)
   - 29 real display name differences, 52 truncations
   - Zero genuine status mismatches after normalization

### Not Completed
- **UTG/THO integration** — UTG repo symlink didn't work in container (host path). User restarting container with proper bind mount. Script is ready: `python3 tooling/scripts/compare_vocabulary.py --utg /workspace/utg`
- **No commits made** — extraction scripts and comparison output are untracked

### Installed Packages
- `python-docx` (pip, --break-system-packages) — needed for CH02C extraction
- `lxml` — installed as dependency of python-docx

### How to Resume
1. Read `SESSION-HANDOFF.md` — has full context on what to do next
2. Verify UTG is accessible: `ls /workspace/utg/input/sourceOfTruth/v2/codeSystems/`
3. Run three-way comparison: `python3 tooling/scripts/compare_vocabulary.py --utg /workspace/utg`
4. If UTG path structure differs, adjust `load_utg_data()` in compare_vocabulary.py

---

## Session Handoff - 2026-03-31 14:12 UTC

### Completed This Session

- **Three-way vocabulary comparison (UTG integration)**: Updated `compare_vocabulary.py` to parse UTG's XML CodeSystem and ValueSet files (the script previously only handled JSON). Also added parsing of `v2-tables.xml` — the master catalog of 628 V2 tables known to UTG.
- **Full three-way comparison run**: CH02C (797 tables) vs Frank Oemig's IG (374 CodeSystems) vs UTG (416 CodeSystems). Key findings: 367 tables in all three sources, 7 in CH02C+Frank but not UTG, 31 in CH02C+UTG but not Frank, 18 UTG-only, 1237 code-level differences across 123 tables.
- **Multi-view HTML report** (`generate_html_report.py`): Built a standalone HTML report with three views:
  - **View A: By Problem Type** — status disagreements (123), missing codes (consolidated three-way presence table with 1059 discrepancies), display name differences, metadata differences
  - **View B: By Table** — index with color-coded issue badges, per-table detail sections
  - **View C: By Source Gap** — UTG gaps (7 missing tables, 181 missing codes), Frank's gaps (41 tables), Frank's additions, UTG-only content
- **Live hyperlinks**: Table numbers link to published versions on `terminology.hl7.org` (THO) and `build.fhir.org/ig/frankoemig/hl7.v2.terminology.v291/` (Frank's IG)
- **Methodology annex**: Describes table matching, code comparison, status normalization, display name comparison, and metadata comparison methods. Section headers link to relevant methodology descriptions.
- **Concept domain analysis**: Identifies 356 concept-domain-only tables in CH02C, flags 1 (table 0133) that has a CodeSystem in UTG despite being concept-domain-only.
- No commits made — all output is in gitignored `v291-extracted/` directory and untracked scripts

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `3e92d55` — Remove Message Structure tab, add structure link, version 2026, subset/full build separation
- Tests: Not applicable (analysis/reporting scripts)
- Uncommitted/untracked: comparison scripts in `tooling/scripts/`, extraction output in `v291-extracted/` (gitignored), Frank's cloned IG in `hl7.v2.terminology.v291/`

### Key Files
| File | Purpose |
|------|---------|
| `tooling/scripts/compare_vocabulary.py` | Three-way comparison engine (CH02C vs Frank vs UTG) |
| `tooling/scripts/generate_html_report.py` | Multi-view HTML report generator |
| `tooling/scripts/extract_v291_vocabulary.py` | CH02C Word doc → JSON extraction |
| `v291-extracted/vocabulary-comparison-report.html` | The HTML report (1.75 MB, standalone) |
| `v291-extracted/vocabulary-comparison-report.json` | Machine-readable comparison data |
| `v291-extracted/vocabulary-index.json` | CH02C extraction index (797 tables) |

### Next Steps
1. **User review of HTML report** — iterate on presentation, accuracy, and content based on feedback
2. **Commit analysis scripts** — `tooling/scripts/compare_vocabulary.py`, `generate_html_report.py`, and `extract_v291_vocabulary.py` should be committed once stable
3. **Investigate v3-/FHIR-prefixed code systems** — some CH02C tables reference `v3-*` or FHIR code systems rather than `v2-*` patterns; need to verify these are properly handled in the comparison
4. **UTG concept domains CodeSystem** — located at `http://terminology.hl7.org/CodeSystem/conceptdomains` in `/workspace/utg/input/sourceOfTruth/unified/codeSystems/conceptdomains.xml`; could be cross-referenced with CH02C concept-domain-only tables
5. **Community-facing report** — once the user is satisfied with the content, finalize for presentation to V2 Management Group and Terminology Services Management Group

### Open Questions / Blockers
- Some CH02C tables reference v3- or FHIR-prefixed code systems (e.g., table 0823 references `v3-NullFlavor`). The comparison currently only matches `v2-XXXX` patterns — these cross-references are captured in CH02C extraction but not yet used for matching UTG artifacts
- The `frank_v2_vocab_291` directory at `/workspace/frank_v2_vocab_291/` exists but its relationship to `/workspace/v2ig/hl7.v2.terminology.v291/` is unclear — may be a duplicate or different version
- Status disagreements where UTG marks codes as `active` while CH02C says `D` (deprecated) — 32 instances; these need committee review to determine authoritative status

### Relevant Context
- **Audience**: V2 Management Group and Terminology Services Management Group — all domain experts
- **User role**: Project lead for V2+ IG publication; will present the report to the groups
- The report is iterative — expect multiple rounds of refinement
- "Frank" = Frank Oemig, maintains the V2.9.1 terminology IG
- THO = terminology.hl7.org, UTG = the repo that builds THO (Unified Terminology Governance)
- The end goal is getting good content from Frank's IG into THO

---

## Session Handoff - 2026-04-02

### Completed This Session

- **Apptainer container for remote IG Publisher builds**: Created `apptainer/ig-publisher.def` (Debian 12, Java 17, Ruby 3.2.6 from source, Jekyll, Asciidoctor). Fixed `getcwd` error by adding `cd /` before `rm -rf /tmp/ruby-build`. Image built and tested on NIST postproc-g.nist.gov.
- **Remote build script**: `apptainer/remote-build.sh` — one-command rsync + build + fetch for subset and full builds. Uses `--delete` on rsync and `-tx n/a` to skip terminology server.
- **Fixed IG Publisher duplicate resource scanning**: IG Publisher does NOT recurse into subdirectories for `path-resource`. Both `v2plus.xml` and `v2plus-subset.xml` had parent AND child paths listed, causing double-loading. Moved 24 parent-level JSON files (profiles, CodeSystems, ValueSets) to `input/sourceOfTruth/meta-resources/` and updated both XML files to list only leaf directories + meta-resources.
- **Full build completed on postproc-g**: 28,215 files, 16,021 HTML pages, 8,805 StructureDefinition pages, 2.4GB output. Dramatically faster than 3.5-hour container build.
- **SSH key infrastructure**: Added `.ssh-keys/` to `.gitignore`, updated `provision.sh` to auto-install keys from `.ssh-keys/` directory. Not needed for postproc-g (uses Kerberos) but available for future use.

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `dc8c44b` — Add session handoff: test infrastructure for persistent tooling
- Tests: Not run (infrastructure changes)
- **UNCOMMITTED**: .gitignore, v2plus.xml, v2plus-subset.xml, 24 moved JSON files, apptainer/ directory, provision.sh updates

### Next Steps
1. **Commit build infrastructure changes** — the meta-resources move and XML updates are critical, they fix a build-breaking bug
2. **Time the full build on postproc-g** — need a measurement
3. **Test subset build locally** — verify v2plus-subset.xml changes work in container
4. **Continue vocabulary comparison work** — report review, committee presentation prep

### Open Questions / Blockers
- postproc-g uses Kerberos auth — remote builds must run from Mac host, not from container
- IG Publisher `path-resource` behavior: confirmed non-recursive, each leaf directory must be listed explicitly
- Missing domain pages (patient-administration, observation, order-entry) in output — need AsciiDoc preprocessing step

### Relevant Context
- postproc-g.nist.gov: 128-core AMD EPYC 7H12, 1TB RAM, 100Gbps — NIST HPC resource
- Apptainer (not Docker/Podman) required on postproc-g — no sudo access
- Container image already built at `~/ig-publisher.sif` on postproc-g
- The `--delete` flag in rsync means stale files get cleaned up automatically on sync

---

## Session Handoff — 2026-04-01

### Completed This Session
- Established test infrastructure for V2 IG persistent tooling (Python + Ruby)
- Created `test/test_helpers.py` with shared path setup and `load_fixture()` helper
- Created JSON fixtures: `test/fixtures/segments/MSH.json` (3 fields with length, conformance-length, vocabulary) and `test/fixtures/segments/PID-minimal.json` (5 fields, 2 withdrawn)
- Wrote 116 Python tests across 4 files:
  - `test_v2_utils.py` (25 tests): `escape_xml`, `html5_to_xhtml`, `AnomalyLog`
  - `test_generate_segment_pages.py` (45 tests): `get_extension`, `get_sub_extension`, `parse_segment_fields`, `format_*`, `render_segment_table`
  - `test_generate_message_pages.py` (24 tests): `structure_ref_to_file_id`, `_bracket_wrap`, `_parse_elements`, `render_ack_table`
  - `test_generate_pagecontent.py` (22 tests): `extract_title`, `extract_front_matter`, `basic_adoc_to_html`
- Wrote 18 Ruby minitest tests in `tooling/test/test_helpers_module.rb` for `is_hl7_er7`, `has_er7?`, `has_message_identifier?`
- Created `tooling/test/test_helper.rb` (minitest setup), `tooling/test/Rakefile` (rake runner)
- Created `run_tests.sh` top-level runner (Python + Ruby, gracefully skips Ruby if not installed)
- Commit: `a2fa1e7` — "Add test infrastructure for V2 IG persistent tooling"

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `a2fa1e7` — Add test infrastructure for V2 IG persistent tooling
- Tests: All 116 new Python tests passing; 18 Ruby tests written but Ruby not installed in container; 2 pre-existing failures in `test_build_registry` and `test_pattern_matcher` (unrelated to this work)

### Next Steps
1. **Tier 2 tests** — Add tests requiring filesystem I/O: `generate_domain_pages.py`, `unresolved_report.py`, `convert_adoc_to_html` (integration test with Ruby subprocess)
2. **Fix pre-existing test failures** — `test_build_registry.test_message_structures_present` (419 vs 418 count drift) and `test_pattern_matcher.test_master_files_skips_er7` (2 ER7 matches leaking)
3. **Install Ruby in container** — Add to `.claude-dev/provision.sh` so Ruby minitest tests run in CI
4. **Add more Ruby tests** — Cover `caret_pre_processor.rb`, `tabset_block_processor.rb`, `data_types.rb`
5. **CI integration** — Wire `run_tests.sh` into GitHub Actions

### Open Questions / Blockers
- Ruby is not installed in the current container and we lack root access to `apt-get install` — Ruby tests are written and correct but cannot be verified until Ruby is available
- The `conformance-length` URL guard in `parse_segment_fields` uses `'conformance' not in url` — this works today but is fragile if new extensions are added with 'conformance' in the URL
- Pre-existing test count drift in `test_build_registry` suggests a new message structure JSON was added without updating the expected count

### Relevant Context
- Fixture URLs use the real V2 pattern `http://hl7.org/v2/StructureDefinition/...` (NOT the FHIR `http://hl7.org/fhir/StructureDefinition/v2-...` pattern that appears in some documentation)
- The `_bracket_wrap` and `_parse_elements` functions have leading underscores (private convention) — tests import them directly since they contain the core logic
- `max_card == '0'` in the real data means "unbounded repeating" and renders as `*` in segment tables — the PID fixture uses this pattern for PID.3 and PID.5
- The plan called for `generate_domain_pages.py` tests but that was explicitly deferred to Tier 2

---

## Session Handoff - 2026-04-07

### Completed This Session

1. **Segment AsciiDoc source-of-truth layer** — Created 3,104 AsciiDoc files (192 root + 2,912 field files) in `website/data_structures/segments/`, mirroring the existing data type pattern. Backfilled 2,787 field definitions and 756 comments from FHIR JSON. Root definitions (all null) and 125 missing field definitions get `// TODO:` placeholders.

2. **Backfill script** — `tooling/scripts/backfill_segment_adoc.py`: one-time JSON→AsciiDoc generator. Handles withdrawn fields, zero-field segments (Hxx, Varies), mixed-case IDs, and `[segment-comment]` blocks.

3. **Injection script** — `tooling/scripts/inject_segment_definitions.py`: ongoing AsciiDoc→JSON pipeline. Extracts `[segment-definition]` and `[segment-comment]` blocks, injects into FHIR JSON `definition` and `comment` fields. Idempotent — round-trip verified: 0 changes across all 192 segments.

4. **Tests** — 41 tests in `test/test_inject_segment_definitions.py` covering extraction, backfill generators, round-trip on real data (PID, MSH, DG1, Hxx), and edit detection.

5. **Committed accumulated infrastructure** — 86 files from sessions 2-7 that were never committed (tooling scripts, test suites, docs, subset resources, reference backups).

6. **Updated .gitignore** — Added coverage for screenshots, build logs, output-subset, __pycache__, scratch/, external repos.

7. **Committed generated pagecontent** — 1,039 StructureDefinition-*-intro.xml files.

**Commits:**
- `81cfee3` — Add accumulated project infrastructure from sessions 2-7
- `97f83d8` — Add segment AsciiDoc source-of-truth layer with injection pipeline
- `09cfdb1` — Add generated StructureDefinition intro pages for segments and messages

All pushed to `origin/feature/006-sd-injection`.

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `09cfdb1` — Add generated StructureDefinition intro pages
- Tests: 41 new tests passing; 107 pre-existing tests (2 with known drift)
- Working tree: clean, all pushed

### Next Steps
1. **Review earlier V2+ publication** — User is restarting container with bind mounts to an earlier incarnation of the V2+ publication (different workflow/tools). Look at its styling and layout for ideas to incorporate into current IG output.
2. **Populate root definitions** — 192 segments have `// TODO:` root definitions that need real content
3. **Populate missing field definitions** — 125 fields across 34 segments need definitions (potentially from Word docs, but user wants to review any Word-sourced content before injection)
4. **`short` field name injection** — Needs team discussion on approach (didn't work in a previous attempt)
5. **Domain pages** — patient-administration, observation, order-entry still missing from output

### Open Questions / Blockers
- The `short` (field name) injection pattern needs team input — user explicitly deferred this
- Any Word-doc-sourced field definitions need a review list before injection (user concerned about data quality issues like sequence/clause number mismatches)
- No SSH key in container — pushes require the `GITHUB_PERSONAL_ACCESS_TOKEN` env var (currently set, remote configured)

### Relevant Context
- **Segment AsciiDoc pattern**: `website/data_structures/segments/{SEG}.adoc` + `{SEG}-fields/{SEG}-{N}.adoc` with `[segment-definition]` and `[segment-comment]` block markers — same conventions as data type `[datatype-definition]` blocks
- **Key difference from data types**: Segment JSON uses correctly-spelled `definition` (not the `defintion` typo in data type components)
- **Audit findings**: All 2,912 field names (`short`) already match V2.9.1 extracted data — zero field-level mismatches. 33 root-level name mismatches are cosmetic (en-dash vs hyphen, case, "Segment" suffix)
- **Earlier V2+ publication**: User is bind-mounting this into the container for next session — expect to analyze its styling/layout and adapt ideas to the current IG template

---

## Session Handoff - 2026-04-07/08

### Completed This Session

1. **Homepage layered architecture diagram** — Rewrote `index.xml` with the v2plusDemo-style diagram showing 7 levels (Foundation, Vocabulary, Building Blocks, Domains, Conformance, Tech Spec, Core Profiles). Domain hierarchy matches `website/domains/` directory structure (Administration, Clinical, Financial, Technical, ERP). All 45 links verified against existing pagecontent files. All 11 icon images verified. Vocabulary section links to THO (CodeSystems, ValueSets, Concept Domains).

2. **Diagram CSS** — Added flexbox-based box layout CSS to `v2plus.css` from v2plusDemo's `modules.css`. Removed `max-width` constraint so diagram fills page width.

3. **Data types page with search** — Replaced Jekyll `{% include %}` lists with static tables showing Code + Name for all 12 primitives and 71 complex types. Names sourced from v291 extracted data. Added per-column filter inputs.

4. **Segments page with search** — Replaced demo subset table with full listing of all 191 segments (code + name). Added per-column filter.

5. **Message structures page with search** — Replaced demo subset with full listing of all 418 message structures. Added filter.

6. **Table filter JS** — Created `v2-table-filter.js` adapted from THO's `table.js`. Supports multiple filtered tables per page. Included via `_append.fragment-css.html` on all pages.

7. **Terminology page** — Expanded with links to THO CodeSystems and ValueSets pages, plus TODO for governance details.

8. **Preprocessing pipeline on postproc-g** — Moved all preprocessing (segment pages, message pages, domain pages) to run remotely inside Apptainer container. Created standalone `tooling/preprocess.sh` for future CI/CD portability. Build script now does: sync → preprocess on remote → IG Publisher → fetch output.

9. **Build script improvements** — Subset output goes to `output-subset/`, full to `output/`. Added `fetch-subset`, `fetch-full`, `preprocess` commands. Removed verbose rsync output, added `--info=progress2`. Added section headers for preprocessing steps.

10. **Ruby/gem path fixes** — Changed hardcoded `/home/claude/ruby/` paths to `shutil.which('ruby')` with fallback. Fixed `generate_domain_pages.py` to pass `GEM_HOME`/`GEM_PATH` to subprocess for Asciidoctor. Fixed `RUBY_ENV` in `v2_utils.py` to inherit environment.

11. **XHTML fixes** — Replaced broken sup/sub tag overlap fix with complete strip of `<sub>`/`<sup>` tags (artifacts of ER7 `^`/`~` in AsciiDoc prose). Added XML validation in `xhtml_wrapper()` — invalid XML from AsciiDoc conversion gets stripped, keeping only machine-generated content (event tables).

12. **Version** — Changed IG version from `2026` to `2026.0.0` in both `v2plus.xml` and `v2plus-subset.xml`.

13. **Quieted preprocessing output** — Removed per-file progress lines from all three generator scripts. Only section headers and summary counts printed.

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `fa5652e6` (prior session) — changes from this session uncommitted
- Tests: Not run (infrastructure and content changes)
- Full build: **completed successfully** on postproc-g (~54 min)
- Working tree: 48 modified files + 2 new files, uncommitted

### Next Steps
1. **Review the full build output** — Check index page diagram, data types/segments/message structures tables with filters, domain pages with AsciiDoc content
2. **Commit this session's work** — 50 files spanning index page, listing pages, preprocessing pipeline, build script, XHTML fixes
3. **Fix AsciiDoc content quality** — 15 domain .adoc files have ER7 examples outside code blocks (carets/tildes interpreted as markup). These pages currently render without their AsciiDoc prose (fallback to event table only). Fix by wrapping ER7 in code blocks.
4. **Push to origin**
5. **Continue styling work** — Further align with v2plusDemo look and feel

### Open Questions / Blockers
- The `*.png` rsync exclude prevents images from reaching postproc-g on a fresh clone. Images are currently there from prior syncs. Would need to handle this for a clean CI/CD setup.
- 15 domain pages have AsciiDoc content stripped due to ER7 carets producing invalid XML. The content exists in the .adoc files but doesn't render. Need to wrap ER7 examples in code blocks.
- IG Publisher validation produces thousands of `could not be resolved` errors for message cross-references — these are pre-existing and not caused by this session's changes.
- `generate_domain_pages.py` updates `v2plus.xml` (full build config) but NOT `v2plus-subset.xml`. If domain structure changes, subset config needs manual update.

### Relevant Context
- **THO search widget**: terminology.hl7.org uses a custom `table.js` with `.filtered-table` class, `.filter-input` inputs, `.data-row` rows, and `.table-filter-summary` count. We adapted this pattern. No DataTables dependency.
- **Preprocessing runs on postproc-g**: No Ruby/Python needed on local Mac. The Apptainer container has Python 3, Ruby 3.2.6, Asciidoctor, and Jekyll.
- **`tooling/preprocess.sh`** is the standalone entry point for preprocessing. Designed for CI/CD portability. Has `--skip-domain-pages` flag for environments without Ruby.
- **Build times**: Full build ~54 min on postproc-g (128-core AMD EPYC). Subset ~20 min.
- **rsync progress**: Uses `--info=progress2` which requires rsync 3.1+. User installed rsync 3.4 via Homebrew on Mac.

---

## Session Handoff - 2026-04-09

### Completed This Session

**Commit `2f458aef` — Fix blue hyperlinks, clause numbering, image sizing, and add favicon:**
- Fixed blue hyperlink issue (30 pages): IG Publisher XSLT generates self-closing `<a name="1"/>` anchors; Bootstrap styles all `<a>` blue. Added CSS `a:not([href]) { color: inherit; text-decoration: inherit; }`
- Fixed heading shift from +2 to +1 in `generate_domain_pages.py` — AsciiDoc `==` now maps to h3 (matching IG Publisher's expected pagecontent level)
- Extended heading shift regex from `h[1-3]` to `h[1-6]` in both `generate_domain_pages.py` and `v2_utils.py`
- Removed "(N events)" from subdomain page titles in both `v2plus.xml` and `v2plus-subset.xml`; script now maintains both configs
- Added `copy_domain_images()` — copies 29 domain images to `input/images/`; strips bad width/height from AsciiDoc HTML; added CSS max-width
- Created V2+ favicon and Apple touch icons from `hl7-v2plus.gif`
- Wrapped 2 inline message structures in literal blocks (registration, queries)
- Fixed `blood_bank.adoc` `extracted-media/` path artifact

**Commit `769457d5` — Add events listing page, fix favicon, fix logo sizing, update control page:**
- Created `events.xml` — searchable table of all 356 trigger events (code, message, description) with per-column filters
- Fixed favicon: `local-template/content/assets/ico/` is NOT merged by IG Publisher; placed favicon in `images/` dir and overrode via `_append.fragment-css.html` link tag
- Fixed logo sizing: scoped image CSS to `#segment-content` only (was making header logo huge)
- Removed "demo build" / "representative subset" text from `control.xml`; replaced inline event table with link to events page

**Research:**
- Investigated FHIR auto-ig-builder for CI/CD: no branch filtering, only `[A-Za-z0-9_-]` branch names supported, builds every branch with `ig.ini`. User considering a build-branch strategy with `ig.ini` only on the build branch.
- Used Playwright to inspect registration.html heading structure via CSS counters and accessibility snapshot

### Current State
- Branch: `feature/006-sd-injection`
- Last checkpoint: `769457d5` — Add events listing page, fix favicon, fix logo sizing, update control page
- Tests: 263 passing, 2 pre-existing failures (message structure count drift, ER7 match leak)
- Working tree: clean, all pushed

### Next Steps
1. **Run build** — All fixes need a rebuild to verify (heading numbering, favicon, images, events page, logo sizing)
2. **Heading depth limitation** — HTML only has h1-h6. Registration page has 5 AsciiDoc nesting levels; the deepest cap at h6, creating sibling numbering where there should be parent-child. Options: flatten AsciiDoc heading levels (editorial), accept the limitation, or use JS-based numbering
3. **Image quality review** — After next build, verify images render at correct aspect ratio with the CSS max-width approach (bad AsciiDoc dimensions are now stripped)
4. **Populate segment root definitions** — 192 segments have `// TODO:` root definitions
5. **Continue styling** — Compare with v2plusDemo for further alignment
6. **CI/CD setup** — When ready, implement build-branch strategy for FHIR auto-ig-builder

### Open Questions / Blockers
- **h6 ceiling**: Sections at AsciiDoc level `=====` and `======` both map to h6 after the +1 shift. The registration page has ~11 h6 siblings under "Definitions" that should have parent-child relationships. This is a fundamental HTML limitation. Need to decide: flatten the AsciiDoc, or accept the deep numbering
- **Favicon mechanism**: The `local-template/content/assets/ico/` directory is NOT merged by IG Publisher (only includes are merged via `_append`/`_replace`). Workaround: place favicon in `images/` dir and override the `<link>` tag via `_append.fragment-css.html`. Needs build verification.
- **Auto-ig-builder branch naming**: Current branch uses `/` (`feature/006-sd-injection`), which is incompatible. Would need flat names (`feature-006-sd-injection`) or the build-branch strategy

### Relevant Context
- **IG Publisher CSS counters**: Section numbers are generated by CSS `counter-increment` on `::before` pseudo-elements, defined in a `<style>` block in each page. Not hardcoded in HTML. The `--heading-prefix` CSS variable is set per page (e.g., "2.1.1" for registration).
- **Image dimension stripping**: The `html5_to_xhtml()` function now strips `width="..."` and `height="..."` from all `<img>` tags because the AsciiDoc values (inherited from Word) are wrong for the actual PNGs. CSS `#segment-content img { max-width: 100%; height: auto; }` handles sizing instead.
- **`generate_domain_pages.py` now maintains both XML configs**: `update_v2plus_xml()` accepts an optional `xml_path` parameter. `main()` calls it for both `v2plus.xml` and `v2plus-subset.xml`.

---

## Session Handoff - 2026-04-09

### Completed This Session

1. **Created `build` branch for auto-ig-builder CI/CD** — Branch with `ig.ini` (full build, `v2plus.xml`) force-added past `.gitignore`. Auto-ig-builder will trigger builds on this branch only.
   - Commit `2e5f7cf0` — Add ig.ini for auto-ig-builder on build branch
   - Commit `99182522` — Run full preprocessing for auto-ig-builder

2. **Ran full preprocessing** on the build branch — all three scripts generated complete output:
   - 190 segment intro pages, 368 message intros, 417 message structure intros, 31 domain pages, 31 images
   - Committed and pushed to `origin/build`

3. **Created `push-to-build.sh`** — turnkey script that merges current branch → build, runs preprocessing (locally or on postproc-g via `--remote`), commits, and pushes. Supports `--branch`, `--remote`, `--no-preprocess` flags.

4. **Added `preprocess-fetch` mode to `remote-build.sh`** — syncs to postproc-g, preprocesses there, fetches generated files (pagecontent, includes, images, XML configs) back to local.

5. **Merged `feature/006-sd-injection` into `main`** — fast-forward merge, all sessions 2-9 work now on `main`. Rollback point: `9b99f931`.

6. **Created `dev/framework` branch** — new development branch from `main` for ongoing framework/tooling work. Pushed and tracking.

### Current State
- Branch: `dev/framework` (created from `main` at `057d968d`)
- Last checkpoint: `057d968d` — Add push-to-build.sh and remote preprocess-fetch mode
- Tests: Not run this session
- Working tree: clean (2 untracked .tiff files in `input/images/`)
- `build` branch pushed with full preprocessed content — auto-ig-builder should be building

### Next Steps
1. **Check auto-ig-builder results** — monitor `https://build.fhir.org/ig/HL7/v2ig/branches/build/` for build completion or timeout
2. **Run a rebuild on postproc-g** to verify latest fixes (heading numbering, favicon, images, events page, logo sizing)
3. **Review heading depth** — h6 ceiling affects deeply nested AsciiDoc content (5+ levels)
4. **Continue styling** — compare with v2plusDemo for further alignment
5. **Populate segment root definitions** — 192 segments with `// TODO:` placeholders
6. **Clean up old branches** — `feature/006-sd-injection` is now merged into `main`; could be deleted

### Open Questions / Blockers
- **Auto-ig-builder timeout risk** — full build (~1,700 resources) may exceed FHIR CI time limits. First build will tell us.
- **h6 ceiling** — still unresolved from prior session
- **Untracked .tiff files** — `input/images/merge.tiff` and `pharmacy_transaction_flow.tiff` appeared from domain page preprocessing. May need to be gitignored or converted to PNG.

### Relevant Context
- **Branch topology**: `main` = `dev/framework` = `057d968d`. `build` = `99182522` (2 commits ahead: ig.ini + preprocessed content). `feature/006-sd-injection` = same as `main` (can be safely deleted).
- **`push-to-build.sh` workflow**: Run from any branch. Checks clean tree → switches to `build` → merges source → preprocesses → commits → pushes → switches back. Use `--remote` for postproc-g preprocessing.
- **`ig.ini` is gitignored** on all branches except `build` — prevents accidental auto-ig-builder triggers.

---

## Session Handoff - 2026-04-10

### Completed This Session

1. **Auto-ig-builder diagnosis**: Build at `build.fhir.org` failed because `.js` files in `local-template/` are rejected by the template trust policy. Fixed by inlining JS into HTML fragments (ADR-0004). Also inlined `v2-table-filter.js`.

2. **Message structure title fix**: All 418 message structure JSON files had title "Segment Definition" — changed to "Message Structure".

3. **Restored classic bracket notation tab**: Re-added `addTab('v2-classic-content', ...)` for message structure pages (not message pages). This was removed in a prior session but should be present on message structure pages.

4. **v2plusDemo-style HL7 Attribute Table**: Updated CSS to match v2plusDemo — alternating row banding (#EEE/white), Verdana font, proper padding. Column order: Seq#, Data Element Name, DataType, Usage, Vocabulary, Cardinality, Item#, Length, C.LEN, Flags. Item# links to IG Publisher Detailed Descriptions tab.

5. **CamelCase element IDs**: Renamed 2,912 element IDs across 190 segments from `OBX.1` to `OBX.1-setId` format so IG Publisher differential/snapshot tables show meaningful names. Updated `generate_segment_pages.py`, `inject_segment_definitions.py`, `extract_field_names.py` to handle new format. IG Publisher has 64-char limit on name portion — OM1.56 was the only offender (manually shortened).

6. **Build branch cleanup**: Removed 5,283 development files from `build` branch tracking. Only IG Publisher essentials remain: `ig.ini`, `input/`, `local-template/`, IG scripts.

7. **Reworked `push-to-build.sh`**: No longer merges — uses `git checkout main -- <paths>` to copy only IG-relevant files. Always pulls from `main`. Enforces workflow: dev branch → main → build.

**Commits (on `dev/framework`):**
- `e12892fb` — Fix message structure titles, inline JS, restore classic tab
- `85214c63` — Add camelCase element IDs, v2plusDemo-style attribute table, definitions links
- `7c52569c` — Rework push-to-build.sh: copy from main instead of merge
- `274339cb` — Fix OM1.56 element ID exceeding 64-char limit
- `cf63fd70` — Improve 64-char truncation to cut at camelCase word boundary

**Commits (on `build`):**
- `58dbdb23` — Clean build branch: remove development files

### Current State
- Branch: `dev/framework` (5 commits ahead of origin, not pushed)
- `build` branch: cleaned up, user kicked off a postproc-g build to test
- Tests: 86 segment page tests + 41 injection tests passing (127 total)
- Working tree: clean (2 untracked .tiff files)
- **Not yet merged to main** — dev/framework has all the new work

### Next Steps
1. **Check postproc-g build results** — verify the OM1.56 fix resolved the snapshot error and the full build completes
2. **Review build output** — check camelCase names render correctly in IG Publisher differential/snapshot tables, verify attribute table styling, verify message structure classic tab appears
3. **Merge dev/framework → main** — once build is verified
4. **Push to auto-ig-builder** — run `./push-to-build.sh` (from main) to trigger build.fhir.org build, verify the inlined JS workaround resolves the trust rejection
5. **Continue styling work** — heading depth (h6 ceiling), further v2plusDemo alignment
6. **Populate segment root definitions** — 192 segments with `// TODO:` placeholders
7. **Clean up old branches** — `feature/006-sd-injection` can be deleted

### Open Questions / Blockers
- **Auto-ig-builder timeout** — full build may exceed CI time limits; first successful build will tell us
- **h6 ceiling** — deeply nested AsciiDoc content (5+ levels) still caps at h6
- **User reverted some files** — CSS, test, and several scripts were modified externally (reverted to pre-styling versions in some cases). The committed code should be authoritative; check if regeneration is needed after merge.
- **Untracked .tiff files** — `input/images/merge.tiff` and `pharmacy_transaction_flow.tiff` still untracked

### Relevant Context
- **Branch topology**: `dev/framework` = `cf63fd70` (5 ahead of origin). `build` = `58dbdb23` (cleaned). `main` = `057d968d` (behind dev/framework).
- **`push-to-build.sh` workflow**: Always pulls from `main` → `build`. No `--branch` flag. Dev work must be merged to main first.
- **JS inlining**: Both `v2-classic-tabs.js` and `v2-table-filter.js` are inlined in HTML fragments. If auto-ig-builder trust policy changes, reverse per ADR-0004.
- **Element ID format**: `{SEG}.{seq}-{camelCase}` (e.g., `OBX.1-setId`). 64-char max on portion after the dot. Only OM1.56 needed manual shortening.
- **User indicated** that some files were externally modified (CSS reverted to simpler version, test assertions reverted, inject script reverted). These were noted as intentional. Next session should verify the committed state matches expectations.

---

## Session Handoff - 2026-04-13

### Completed This Session

1. **Segment field fidelity audit**: Built `tooling/scripts/compare_segments.py` comparing all 192 FHIR segment JSON files against 175 V2.9.1 extractions across 9 dimensions (cardinality, data type, optionality, item#, field name, length, conformance length, vocabulary). Produces JSON + navigable HTML + Markdown reports with provenance, severity badges, and sidebar navigation.

2. **Fixed 1,109 data quality issues** across 145 segment JSON files using `tooling/scripts/fix_segment_fields.py`:
   - 494 active fields with `max: 0` → fixed to `max: "*"` (or specific repeat count)
   - 36 B fields → restored original cardinality, added `standards-status: deprecated`
   - 104 W fields → set `max: 0`, added `standards-status: withdrawn`
   - 6 W fields with data types elided per ADR-0005
   - 320 conformance length `=`/`#` flag corrections
   - 39 length corrections, ~23 min cardinality corrections

3. **ADR-0005**: Documented decision to elide data types from 6 withdrawn fields (5 XTN phone + 1 SI) for uniform W field treatment. May be revisited if historical types are recovered.

4. **W vs B rendering distinction**: W fields get strikethrough (`v2-field-withdrawn`), B fields get italic/muted (`v2-field-deprecated`, no strikethrough). CSS and `generate_segment_pages.py` updated.

5. **Seq# links**: HL7 Attribute Table Seq# column now links to Detailed Descriptions tab anchors.

6. **V291 extraction gap identified**: BPX, BTX, BUI segments missing because CH04 uses multi-column tables (18/13 cols), not the 9-col format the extraction script expects.

7. **Test suite**: 68 comparison tests + 45 segment page tests, all passing.

### Current State
- Branch: `dev/framework` (6 prior commits ahead of origin + new uncommitted changes)
- Tests: 113 passing
- Post-fix comparison: 12 remaining discrepancies (all expected/intentional)
- All changes uncommitted

### Next Steps
1. **Commit and push** all changes from this session
2. **Comprehensive structural analysis**: Compare FHIR artifact counts vs V291 extraction across ALL artifact types (segments, data types, messages, message structures, events, data elements). Generate gap lists.
3. **Audit V291 extraction script**: Fix systematic blind spots (multi-column tables, inconsistent formatting). Word doc formatting is NOT consistent — need multiple heuristics beyond column count.
4. **Run build** to verify fixes render correctly (especially W strikethrough vs B deprecated styling)

### Open Questions / Blockers
- V291 extraction handles only 9-column segment tables. Multi-column comparison tables (18, 13 cols) in CH04 are silently skipped. Other chapters may have similar issues.
- Some V291 source data has malformed length/confLength values (quirks in the Word doc, not extraction bugs)
- `standards-status` extension URL: `http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status`

### Key Files Created This Session
| File | Purpose |
|------|---------|
| `tooling/scripts/compare_segments.py` | Segment field comparison engine |
| `tooling/scripts/fix_segment_fields.py` | Applies FHIR JSON corrections from V291 data |
| `test/test_compare_segments.py` | 68 tests for comparison logic |
| `test/fixtures/segments/OBX-v291.json` | V291 format test fixture |
| `docs/adr/0005-withdrawn-field-data-type-elision.md` | W field data type decision |
| `v291-extracted/segment-comparison-report.html` | Navigable HTML comparison report |
| `v291-extracted/segment-comparison-report.json` | Machine-readable comparison data |

---

---

## 2026-04-27 → 2026-04-30 — Hxx invariants dropped, tx.fhir.org chase, ADR-0004 reversal blocked on template trust

### Completed

**Dropped both Hxx FHIRPath invariants.** postproc-g full build (kicked off after the previous session) failed at
`StructureDefinitionValidator.validateElementDefinitionInvariant` →
`Unable to find http://hl7.org/v2/StructureDefinition/MFN_Znn#MFN_Znn.5-MF_SITE_DEFINED.2-Hxx`. Two compounding root causes diagnosed: (a) the FHIRPath type-checker can't walk a recursive `contentReference` at validation time (snapshot doesn't yet exist when invariants are checked), and (b) the MSH-exclusion expression `segment.type.first().code.endsWith('/MSH')` cannot be type-checked against the abstract `Segment` base, which is `kind: logical` with **zero differential elements** — there is no `.type` field to walk. Severity (`error` vs `warning`) is irrelevant: the type-check is unconditional and the failure is `java.lang.Error`, not a validation outcome. Stripped `v2-hxx-xor` and `v2-hxx-no-control` from `Hxx.json` and the 15 inlined message-structure sites. Updated `tooling/scripts/inline_hxx_pattern.py` to be self-healing — detect already-inlined parents, strip leftover constraints, refresh stale "slot-level invariant" wording in child definitions. Per-site `definition` now appended with "Per Hxx semantics (StructureDefinition/Hxx, ADR-0007): each occurrence carries exactly one segment OR one nested group, not both; MSH and transmission-control segments (BHS, BTS, FHS, FTS, DSC) are excluded." Added ADR-0007 follow-up listing four candidate paths to re-introduce machine-checkable enforcement (slicing, profile-level Constraint, custom validator, value-set binding on `.segment`). Commit `46ddaf80`.

**Confirmed Hxx recursive BackboneElement pattern works.** After the constraint-drop push (commit `865ecd74` to build), auto-IG ran for 67 minutes and got past TX init, snapshot generation, validation, output generation — no Hxx-related errors anywhere. The recursive `contentReference: #<parent-id>` in the `.group` child resolves correctly when the parent is the same SD. Pattern is validated end-to-end.

**tx.fhir.org outage chased and ruled out.** Two consecutive auto-IG runs on 2026-04-28 (17:19 UTC, 19:31 UTC) failed at TX init with `SocketTimeoutException` reading `https://tx.fhir.org/r5/metadata` (TLS handshake succeeded, then hung). Initial diagnosis was widespread tx.fhir.org outage, then revised when user found a Zulip thread confirming only-yesterday outage. Web research confirmed no IG-side parameter overrides the auto-IG-hardcoded `-tx http://tx.fhir.org` flag (verified against `Publisher.java#setTxServerValue`). By 2026-04-29 morning, tx.fhir.org was healthy — an MVP IG (orphan branch `mvp-test`) built within 2 minutes of push and got past TX init cleanly.

**Reversed ADR-0004 (extracted JS back to .js files), blocked by trust catch-22.** With Hxx working and tx healthy, the next failure surfaced: auto-IG's HTML scanner rejected the inline `<script>` blocks in 15,033 generated `*-testing.html` files with "put the script in a `.js` file in a trusted template (if it is justified and needed)." Source: `local-template/includes/_append.fragment-css.html` injects the `v2-table-filter` IIFE into every page's CSS fragment, and `local-template/includes/fragment-pageend.html` injects `v2-classic-tabs` (under `{% if v2classictabs %}`). Both extracted to standalone files at `local-template/content/assets/js/v2-table-filter.js` and `v2-classic-tabs.js`; replaced the inline blocks with `<script src="assets/js/...">`. Pushed to build (commit `865ecd74`); auto-IG rejected within **5 seconds** with the exact original ADR-0004 error: `Unable to execute 'onLoad' in script 'scripts/ant.xml' as the template '#local-template' is not trusted (reason: Template has file extensions: [.js])`. **Catch-22 confirmed and unresolvable from our side.** ADR-0004 marked "Reversed 2026-04-29" with the new failure quoted; the reversal stays in place because inline is no longer fallback-able (the HTML scanner check would fire again). User to file template-whitelist request to HL7 — only real fix.

**Created `mvp-test` orphan branch as auto-IG probe.** Bare-minimum IG (1 ImplementationGuide, 1 trivial CodeSystem with two concepts, 1 page, default `fhir.base.template`). Pushed at 2026-04-29 20:37 UTC; auto-IG picked it up in <2 min. Failed for two unrelated reasons: missing `input/includes/menu.xml` (template default expects it; Jekyll Liquid Exception during HTML generation), and R5 parameter-format warning ("property code is a class JsonPrimitive looking for an object" — R5 IG `parameter.code` is Coding `{system, code}`, not the R4-style string). Branch left in place as a known-good test article for future "is auto-IG infrastructure working?" probes — fix the two issues next time it's needed.

**Installed `gh` CLI to /home/claude/gh/** (no sudo, no write perm to `/home/claude/bin`). Added to `.claude-dev/provision.sh` so fresh containers restore it. User authenticated as `mfaughn`; confirmed `write` perm on HL7/v2ig but not `admin`, so webhook-listing endpoints return 404. Cannot diagnose webhook delivery from this side. The token in chat scrollback (`ghp_rDDr...`) is 7-day; revoke at session-end if not already done.

### Why

- **Drop invariants over fix invariants**: the FHIRPath engine genuinely cannot type-check recursive contentReferences before snapshot generation. Even rewriting the expressions wouldn't help; the engine throws `java.lang.Error` from the path-walking code, not from semantic validation. Narrative documentation in `definition` text + the structural shape (BackboneElement with segment/group children) preserves what the invariants encoded; machine-checkable re-introduction is now an ADR-0007 follow-up.
- **mvp-test branch over content bisection**: when auto-IG was silent on the build branch, the question was "is auto-IG broken, or is our IG broken?" Bisecting our IG content can't help (the failure mode in question is at TX init, before any content matters). A fresh orphan branch was the cleanest test: if it builds, auto-IG is fine and our build branch is being throttled. It built (got past TX init), proving auto-IG is alive — the build branch was on per-branch backoff.
- **Reverse ADR-0004 over leave-it-inline**: the new HTML-scanner check made inline non-viable. We were going to be blocked either way; the `.js` form at least leaves a clean state for the moment whitelisting happens.

### Commits this session

On `dev/framework` (with origin):
- `46ddaf80` — Drop Hxx FHIRPath invariants, document semantics narratively
- `0cd8fd83` — Add gh CLI to provision.sh for fresh container restore
- `7a7de99a` — Reverse ADR-0004: extract inline scripts back to .js files

On `main` / pushed to `build`:
- `1f8bf2d5` — Merge dev/framework: reverse ADR-0004 (re-externalize JS) (origin/main)
- `865ecd74` — Update from main (origin/build) — currently rejected by auto-IG trust check

On `mvp-test` (orphan, single commit):
- MVP IG pushed at 2026-04-29 20:37 UTC; broken on Jekyll/menu.xml (low priority follow-up)

### Relevant context for next session

- **Whitelisting is the gating action.** The `local-template/content/assets/js/{v2-table-filter,v2-classic-tabs}.js` files are the artifacts the whitelist would cover. Both are <100 lines, minimally adapted from THO's `table.js` pattern, and have no external dependencies beyond jQuery (which is already loaded by the base template via `tabs.js` infrastructure).
- **The base template (`fhir.base.template`) carries a security warning** in the build log: "This content depends on fhir.base.template which is no longer considered secure to use" (link: `https://www.fhir.org/guides/security-notices/2026-03-npm-dependencies.html`). Not blocking yet but worth following up on after whitelist; we may need to migrate to a different base template.
- **Auto-IG output URL** when whitelisting lands: `https://build.fhir.org/ig/HL7/v2ig/branches/build/`. Expected runtime ~70 min for our full IG (the 2026-04-29 19:56 UTC run was 67 min). Per-branch backoff means the first attempt after whitelisting may take 1–2 hours to start.
- **The `mvp-test` branch is left as-is** — orphan, broken on Jekyll/R5-parameter format. If we need the probe again, fix `input/includes/menu.xml` (stub will do) and convert IG `definition.parameter[].code` from string to `{system, code}` Coding form.
- **Per-branch backoff observed**: 18:48 UTC push → auto-IG processed at 19:56 UTC (~70 min delay). New branches process fast (~2 min). Empty commits don't reset the backoff window.
- **The 2026-04-29 19:56 UTC build log is the most informative artifact from this session.** It contains the proof that Hxx works structurally (it built past validation), the snapshot-generation timing (~5 min for the full IG), and the exact form of the HTML-scanner rejection. If diagnosing future builds, that log is worth pulling.
- **postproc-g full build remains the reliable structural verifier** when auto-IG is unavailable — runs in <1 hour with `-tx n/a`. Use `./apptainer/remote-build.sh full` (per MEMORY.md Build Rules).

---

### Completed

**V2 management report Sections 9 + 16 rewritten.** User pasted three V2.9.1 source clauses (CH01 §1.12 errata, CH04 §4.2.2.4 "Order detail segment", CH12 §12.3 "Note"). The §1.12 errata is the smoking gun: it explicitly states the future-direction intent that `Hxx` is the formal representation for the open-ended `etc.` / `...` placeholder. Folded the verbatim clauses into Section 9 as a "Source clauses from V2.9.1" subsection; Section 16 (the unification action log) updated with a "Note on equivalence" that defers to Section 9 and adds a new question about whether the MSH/transmission-control exclusion should be encoded as an enforceable invariant. The "is `...` ≡ `Hxx`?" question (was Section 16 Q1) is now answered "yes" per the standard's own stated direction.

**ADR-0007 written and revised mid-session.** Initial draft proposed centralized `Hxx.json` as a recursive logical model with `contentReference: "#Hxx"` referenced via `type` from each consuming SD. User correctly flagged that contentReference is StructureDefinition-scoped — when `Hxx` is composed into a consuming SD via type reference, the `#Hxx` fragment doesn't get rewritten to point to the local Hxx slot. Decision revised to **inline duplication at each of the 15 consuming sites**, with the `.group` element's `contentReference` pointing to the local Hxx slot (always same-SD, always unambiguous). The ADR now documents inline as the decision and centralized-via-type as the rejected alternative, with the contentReference scoping rationale explained.

**`Hxx.json` rewritten** as a recursive BackboneElement-shaped logical model (segment + group children, XOR + transmission-control invariants). `baseDefinition` shifted from `Segment` to `Base`, `meta.profile` reference to `Segment-Profile` removed — Hxx is no longer a segment; it is a sibling structural pattern. Kept in place at `input/sourceOfTruth/segment/segments/Hxx.json` even though it no longer belongs in `segments/` semantically — moving it deferred to ADR-0007's open follow-ups.

**`tooling/scripts/inline_hxx_pattern.py` written + applied to 15 sites.** Idempotent, has `--dry-run`. Walks all message-structure JSON files, finds elements typed as `http://hl7.org/v2/StructureDefinition/Hxx`, replaces each with three elements: the parent BackboneElement (preserving the original `short`/`definition` so per-site semantics stay tailored, dropping the `v2-segment-status: A` extension since the slot is no longer typed as a segment), the `.segment` child (typed as Segment), and the `.group` child (contentReference to the local parent Hxx slot id). Both invariants set to `severity: error` per user direction (the §1.12 wording "*does not limit your choice...except for MSH and other transmission control segments*" is normative, not advisory). The 15 sites cover the 11 from Section 16 (CH05 query patterns + CH08 MFN_Znn) plus the 4 CH12 ORDER_DETAIL CHOICE sites (PGL_PC6, PPG_PCG, PPP_PCB, PPR_PC1).

**Pushed to build.** `dev/framework` (`6040b245`) → `main` (`a61efd82`) → `build` (`35228d93`) via `./push-to-build.sh --no-preprocess` (FHIR-only change, no asciidoc to re-process). The build branch diff was unexpectedly large (795 files) — that's the cumulative carryover of files deleted on main (e.g., the unreferenced `StructureDefinition-ACK-*-intro.xml` files from the 2026-04-23 ACK collapse) finally reaching the build branch now that `push-to-build.sh` properly wipes synced trees before re-checkout. Auto-IG result pending at session-end.

### Why

- **Inline over centralized**: `contentReference` is SD-scoped. When the IG Publisher composes a logical model (Hxx) into a consuming SD via the `type` mechanism, it does not perform the fragment rewrite that would be needed to retarget `#Hxx` from the source SD to the consuming SD's local Hxx slot. The duplication cost (15 sites × ~30 lines of JSON each) is mitigated by an idempotent script and by retaining `Hxx.json` as the canonical reference definition. Centralized would have been cleaner architecturally; inline is the only thing that actually works.
- **Recursive BackboneElement over flat or parallel-array alternatives**: V2.9.1 §1.12 admits both segments AND segment groups in the placeholder, and V2 message order is significant. A flat `Reference(Segment)` cannot represent groups. Parallel typed arrays (`segments[]` + `groups[]`) silently lose the interleaving order between segments and groups in mixed sequences. The single repeating BackboneElement with XOR-per-occurrence (each occurrence is one segment OR one group, the slot itself repeats to express ordered sequences) is the only shape that captures both semantics.
- **Wrapper layer accepted as price of admission**: the BackboneElement adds a structural layer at FHIR-instance time (`{"segment": {...PID...}}`) that doesn't exist in V2 ER7 wire format (just `PID|...`). The wrapper does real work — it's the unit at which "segment XOR group" is decided per occurrence. ADR-0007 documents this explicitly.
- **Severity = error, not warning**: V2.9.1 §1.12 wording "*does not limit your choice of segment or segment groups, except for MSH and other transmission control segments*" is normative — putting MSH in an Hxx slot is forbidden by the standard, not merely discouraged. If the IG Publisher's FHIRPath engine can't validate the expression as written, fall back to warning (documented in JOURNAL ACTIVE as the rollback plan).

### Commits this session

On `dev/framework` (and pushed to origin):
- `43261b5c` — Redefine Hxx as recursive BackboneElement placeholder (ADR-0007) [first version, centralized design]
- `6040b245` — Inline Hxx recursive BackboneElement pattern at 15 sites (ADR-0007 revised) [revised to inline after user feedback]

On `main` / pushed to `build`:
- `a61efd82` — Merge dev/framework: Hxx recursive BackboneElement (ADR-0007)
- `35228d93` — Update from main (origin/build, pushed via `--no-preprocess`)

### Relevant context for next session

- **Auto-IG pending**: result drives next steps. The `.group`-element `contentReference` to local parent Hxx slot is the most novel structural feature in this push — never exercised before in this project. If IG Publisher snapshot generation handles it cleanly, the pattern is validated. If not, fall back is documented in ACTIVE.
- **Why the build-branch diff was 795 files**: not a problem with this push, just a one-time catch-up of file deletions on main (mostly the 113 unreferenced `ACK-*` files from the 2026-04-23 collapse, plus other earlier deletions) finally propagating because `push-to-build.sh` now properly `git rm -rf` synced trees before re-checkout. Future pushes should be small again.
- **The `v2-segment-status` extension on Hxx slots was removed by the inline script** — no consumers in the project enumerate elements by this extension that I'm aware of, but worth keeping in mind if downstream tooling complains.
- **Hxx is no longer a segment by ADR-0007**: it remains in `input/sourceOfTruth/segment/segments/Hxx.json` for now (moving deferred). Tooling that walks `segments/segments/` and assumes segment conformance should either tolerate Hxx's new baseDefinition or filter it out explicitly. The `Hxx` entry in the segments CodeSystem (`meta-resources/segment--v2-cs-segments.json`) is now arguably stale per ADR-0007's open follow-ups; not removed in this session.
- **`fix_dots_placeholder.py` from yesterday is still useful** — it remains the canonical fix for any future literal-`...` instances that surface (e.g., in event or choreography files we haven't grepped yet). `inline_hxx_pattern.py` only handles message-structure files and only converts existing Hxx-typed elements; it does not fix raw `...` literals.

---

## 2026-04-24 — `...` placeholder cleanup + LLM extraction prototype scaffolded

### Completed

**Auto-IG build chase, second pass.** Yesterday's session ended with one `...`-placeholder bug fixed (MFN_Znn) and a push to build. That build failed with the **same class of bug** in `QBP_Q11-A`. A grep across `input/sourceOfTruth/message-structure/message_structures/` found 10 more instances of the same pattern (CH05 query patterns). Wrote `tooling/scripts/fix_dots_placeholder.py` — idempotent with `--dry-run` — to do the substitution across all of them in one batch, plus remove a dangling `StructureDefinition/...` reference in `control-manifests/segments.json`. Cardinality was deliberately **not** changed on these 10 (descriptions are weaker than MFN_Znn's "one or more" rationale; per-file review needed). Section 16 of the V2 mgmt review report rewritten to cover the full set of 11 structures + 6 specific questions for the WG. Commits: `5c4d6d82` (MFN_Znn solo) → `02049383` (10 more + script) → merged to main as `fd4693e2` → pushed to build as `e62ee15c`.

**ADR-0006 Phase 1 prototype scaffolded.** Two new scripts on `dev/framework` (commit `e003713e`, tooling-only — not on main yet, doesn't need to go to build):
- `tooling/scripts/extract_v291_llm.py` — walks a chapter docx via python-docx, identifies candidate tables by **caption-style detection** (`Msg Table Caption` / `Attribute Table Caption`), computes clause numbers from Heading 2/3+ counters (mirrors python-docx extractor logic), renders tables as Markdown, calls Claude Sonnet 4.6 with prompt caching on the static system prompt, validates output with Pydantic models (`MessageStructureRecord`, `SegmentRecord`, `NotExtractable` discriminated union), writes one file per occurrence to `v291-llm/{message-structures,segments}/`. Has `--dry-run`, `--limit N`, `--include-unknown` flags. Reports token usage + cost estimate at end.
- `tooling/scripts/compare_python_vs_llm.py` — Phase 1 stretch goal. Per-occurrence diff between `v291-llm/message-structures/` and `v291-extracted/message-structures/`. Normalizes group-marker quirks (python-docx encodes `[{` and `}]` as `type:"segment"` with empty/`}]` codes — different from how the LLM emits them, so we strip both for fair comparison). Bucket classification: fully_agree / agree_with_metadata_diff / disagree_raw_only / disagree_parsed_only / disagree_both. Writes `v291-llm/comparison-report.md`.

**Dry-run validated the doc-walker.** CH03_PatientAdmin.docx gives 129 candidate tables (108 message_structure, 21 segment). Captions correctly attributed (ADT_A01 → caption "ADT^A01^ADT_A01: ADT Message" at clause 3.3.1, table_idx 2 — matches python-docx output exactly). Filename naming convention also matches (`<structureId>_<chapter>_<tableIndex>.json`).

**Memory + workflow updates.**
- `MEMORY.md` Build Rules updated: "**DEFAULT VERIFICATION PATH IS PUSH-TO-BUILD, not local builds.**" User explicitly retired routine subset builds 2026-04-23 — postproc-g full builds run in <1hr, that's the local fallback when push-to-build can't tell us what we need. Don't propose subset builds as routine.
- New feedback memory `feedback_merge_push_authority.md` — Claude is authorized to do `git checkout main && git merge dev/framework && git push origin main && ./push-to-build.sh` after committing build-relevant work, without asking each time. Still confirm before force-push, before bypassing main, or before merging multi-session work the user hasn't seen.

### Why

- **`...` cleanup**: same bug class kept biting us because the python-docx extractor faithfully copied the literal `...` from V2.9.1, but FHIR element-id semantics use `.` as a path separator. One unified script + a single review-report section is cheaper to maintain than chasing each instance separately.
- **Caption-style detection over heading-text matching**: the V2.9.1 docs put the actual table captions (`ADT^A01^ADT_A01: ADT Message`) in dedicated styles (`Msg Table Caption`, `Attribute Table Caption`), separate from numbered headings (`Heading 3` says "ADT/ACK - Admit/Visit Notification (Event A01)"). Detecting on style is far more reliable than regex-matching the heading text.
- **Per-table LLM call vs per-chapter**: per-table makes each extraction independently auditable + lets us iterate on prompts cheaply. Loses some cross-table context but for the V2 schema that doesn't matter much.
- **Sonnet 4.6 + prompt caching, no thinking**: extraction is a structured table-parsing task — adaptive thinking would be overkill and expensive. Strict JSON via Pydantic gives us schema enforcement without prompt-engineering work.

### Commits this session

On `dev/framework` (with origin):
- `5c4d6d82` — Replace literal '...' segment placeholder with Hxx in MFN_Znn
- `02049383` — Replace literal '...' segment placeholder with Hxx in 10 more message structures
- `e003713e` — Add LLM-mediated V2.9.1 extraction scripts (ADR-0006 Phase 1 prototype)

On `main` / pushed to `build`:
- `fd4693e2` — Merge dev/framework: '...' placeholder fix in 10 more message structures (origin/main)
- `e62ee15c` — Update from main (origin/build)

### Relevant context for next session

- **Background process still running**: `bash_id: bk1o7t4t3` runs `/tmp/build-poller.sh` (3-min poll interval, logs `/tmp/build-status.log`). Either kill it (`kill $(pgrep -f build-poller)`) or just leave it — it's lightweight. The script is at `/tmp/build-poller.sh` (also lightweight, regenerated next session if needed).
- **Pip packages installed this session**: `anthropic==0.97.0`, `pydantic==2.13.3`, plus their deps (httpx, anyio, etc.). Already added to `.claude-dev/provision.sh` so fresh containers will pick them up automatically.
- **Sonnet 4.6 model ID**: `claude-sonnet-4-6` — explicit per the user's request (the `claude-api` skill defaults to Opus 4.7 unless the user names a different model; user named Sonnet 4.6 in CLAUDE.md / JOURNAL hint).
- **The `extract_v291_llm.py` heuristic pre-filter** uses caption styles (`Msg Table Caption` / `Attribute Table Caption`). For chapters where these don't apply (e.g. CH02C vocabulary, CH02A data types may have a different style), pass `--include-unknown` to send all tables to the LLM and let it classify. More expensive but more thorough.
- **The Pydantic discriminated union** in the script (`ExtractionResult` with `classification` field) lets the LLM choose between three shapes per table: `message_structure`, `segment`, or `not_extractable`. The "not_extractable" branch with a one-line reason is intentional — it lets us audit *why* the LLM skipped a table (e.g. "introductory matrix", "vocabulary listing") without pretending we extracted nothing.
- **Lesson on the build-failure pattern**: when an IG Publisher snapshot-gen error mentions `"Unable to find parent path X.Y.Z..."` with double-dot at the end, that's almost certainly the literal-`...` bug. Grep for `StructureDefinition/...` first; that finds it instantly.
- **Lesson on the "set env var across messages" pattern**: a regular `Bash` tool call to `export VAR=value` only sets it in that subshell — it doesn't persist. The user-side `! export VAR=value` form works because the runtime treats it as a session-level command. Tell the user to use the `!` prefix when they need to set an env var that I'll consume later.

---

## 2026-04-23 — ACK collapse, V2 mgmt report sections, push-to-build CI fix, ADR-0006

### Completed

**CI build failure diagnosed and fixed.** Auto-ig-builder rejected the `build` branch with `Template has file extensions: [.js]` — the JS-inlining cleanup from ADR-0004 had landed on `main` but never propagated to `build`. Root cause: `git checkout <ref> -- <path>` only adds/updates files; it does not delete files that exist on the destination but no longer exist on the source. Fix in commit `76a75c5c` — `push-to-build.sh` now `git rm -rf` the synced trees before the cross-branch checkout, producing a faithful mirror of main.

**ACK collapse (commit `418b6b19`).** 115 enumerated `ACK-*` StructureDefinitions reduced to 2: `ACK` (canonical, used by 279 messages) and `ACK-Scheduling` (provisional name for the UAC-repeating outlier covering `ACK^S12-S24, S26, S27`, used by 15 messages). Touchpoints updated: 294 message-file `targetProfile` refs, listing page (`input/pagecontent/message-structures.xml`), CodeSystem (`input/sourceOfTruth/meta-resources/message-structure--v2-cs-message-structures.json`), control manifest. The 113 unreferenced ACK files were moved to `_archive/unreferenced-ack-structures/` (gitignored — present locally, never published, never propagated to main/build). Reusable script: `tooling/scripts/collapse_ack_structures.py` (idempotent, has `--dry-run`). Tag `pre-ack-collapse` marks the pre-state.

**V2 management report grew sections 13–15.** `v291-extracted/v2mgmt-review-report.md` now covers ACK collapse with caption-variant exemplars, NTE description form in MDM_T01/T02, and `GUARANTOR_INSURANCE` group name. The renderer (`render_review_report.py`) was fixed so code spans are extracted to placeholders before the underscore-italic substitution — `` `GUARANTOR_INSURANCE` `` was rendering as `GUARANTOR<em>INSURANCE</em>`.

**V291 review report trimmed.** `v291-canonical/v291-review-report.html` no longer dumps the per-ACK-message table (was 115 rows). Replaced with a "Caption-Description Variants" summary that lists only the non-canonical phrasings with exemplar clauses. The per-structure "Occurrences in V2.9.1" table now collapses to count + first/last clause when there are >20 occurrences (ACK was the trigger; other future high-occurrence structures get the same treatment automatically).

**ADR-0006 written: multi-corpus V2.9.1 extraction.** Captures the rationale for adding two new extraction corpuses (LLM-mediated + pandoc-redo) targeting the same JSON schema as `v291-extracted/`, with a 4-way consensus diagram and a bucket-classification framework for the resulting comparison report. Explicitly notes the LLM corpus is a *validator*, not a *generator* — FHIR resources remain the published artifact.

**Project doc reorganization.** Dropped `SESSION-HANDOFF.md` (had drifted out of sync — its "overwritten each session" header was no longer true). Restructured `JOURNAL.md` with an ACTIVE header at the top (current state, overwritten each handoff) plus a Session History below; older entries (everything before 2026-04-15) moved to `JOURNAL-archive.md`. Updated `MEMORY.md` and `CLAUDE.md` to describe the new file layout.

### Why

- **CI**: a silent staleness was hiding from us that build had never received the JS cleanup. Without the `git rm -rf`, we'd keep republishing yesterday's content even after merging to main.
- **ACK**: 115 near-duplicates were noise in the source-of-truth tree. Collapsing them lets us be *precise* about the one real distinction (UAC repetition in scheduling) and surface it for V2 Management review.
- **Reports**: the V2 mgmt discussion document is for humans to reason over, not for machines to consume. Exhaustive 115-row tables push the actual decisions off-screen.
- **ADR-0006**: two corpuses share parsing blind spots. The only way to establish fidelity at the level this project requires is independent multi-pipeline consensus.
- **Doc reorg**: 1,291-line `JOURNAL.md` was being read at every `/uadf-start` for the marginal value of ~150 lines of recent context. Plus `SESSION-HANDOFF.md` had drifted into a misleading state.

### Commits this session (all on `dev/framework`)

- `76a75c5c` — Fix push-to-build.sh to delete files removed on main
- `418b6b19` — Collapse 115 ACK structures into ACK + ACK-Scheduling
- `0f2c2644` — Reorganize JOURNAL.md, drop SESSION-HANDOFF.md, add ADR-0006
- `3a4eae4b` — Fix collapse_ack_structures.py to rewrite name/title/type fields (caught by post-merge build failure)

The `0f2c2644` commit was originally made on `main` by mistake (the user had merged `dev/framework` → `main` mid-session, leaving HEAD on `main` after the next `git checkout`). It was cherry-picked to `dev/framework` and `main` was reset back to `origin/main` — no force-push occurred and main never had the wrong commit pushed.

### Relevant context for next session

- The `_archive/` directory pattern is now a reusable convention: add to `.gitignore`, move stuff there for "in directory tree but not part of the IG and not committed". Useful for future similar collapses.
- Tag `pre-ack-collapse` is on commit `f6b8c074` — fully recoverable if the collapse turns out to be wrong.
- `apply_canonical_to_fhir.py`'s position-based element matching (with segment-code sanity check) is the right pattern for any FHIR-side bulk-edit script — copy that approach for similar tooling.
- The `claude-api` skill should be triggered when implementing the LLM extraction (it provides current Anthropic SDK guidance and prompt-caching patterns).
- The 4-way consensus framework in ADR-0006 explicitly says LLM hallucinations are a real risk — never trust LLM output as a sole source; only as one of N for consensus.
- **Lesson from the ACK-Scheduling build failure**: when renaming a FHIR StructureDefinition, the IG Publisher validates that differential paths start with the value of `type` (or the structure's logical name). Always rewrite all of: `id`, `url`, `name`, `title`, `type`, plus differential `id`/`path` fields. Missing any of these will fail validation at IG Publisher time, not at file-write time. Run a build (or at least a `validator.jar` pass) after any FHIR resource rename.
- **Lesson from accidentally committing to `main`**: `push-to-build.sh` and similar cross-branch operations leave HEAD wherever they finished. Always `git rev-parse --abbrev-ref HEAD` before committing in a session that has touched multiple branches.

---

## Session Handoff - 2026-04-22

### Completed This Session

**FHIR vs V291 canonical comparison + apply pipeline:**
- Added `--canonical` flag to `compare_message_structures.py` (writes suffixed reports). Confirmed FHIR vs raw = 916 diffs, FHIR vs canonical = 1316 — the +400 represents V291 fixes not yet propagated to FHIR.
- Built `tooling/scripts/apply_canonical_to_fhir.py` to shuttle canonical V291 fixes into FHIR message structure JSON. Filters to canonical-only diffs (raw vs canonical key includes v291_value) so we only propagate fixes we actually made, not pre-existing FHIR/V291 disagreements.
- Applied 581 fixes across 320 message structure files: 538 description (e.g. "Software Segment"→"Software", PRT/OBX qualifier names), 40 optionality (R→O on NTE/PRT/ROL), 3 repetition. Group renames intentionally deferred — they require rewriting element IDs and BackboneElements.
- Post-apply: FHIR vs canonical drops from 1316 → 735 discrepancies (cosmetic 619→140, structural 697→595).
- HTML traceability report at `v291-canonical/fhir-apply-report.html`.

**Build infrastructure:**
- Fixed malformed XML in `input/v2plus.xml` line 244 — the `data-type/` `path-resource` block was missing its `<code>` wrapper and `<system>` element, leaving an orphan `</code>`. IG Publisher rejected the file before it could try R4 vs R5 parsing.
- Full build on postproc-g succeeded (~54 min). qa.html: errors=63189, warn=34776, broken-links=16573 — proportional to subset (8446 errors), all known content gaps (FIXME placeholders, missing value sets, `{{v2-table:XXXX}}` placeholders).
- Added safety guards to `push-to-build.sh`: warns if local main is behind origin/main, and warns if the current branch has IG-relevant commits not yet in main. Triggered today by a push-to-build that succeeded against stale main and silently republished prior content.

**SSH/rsync transient failure investigation:**
- Initial postproc-g connection failed with rsync code 255. Diagnosis sequence: interactive ssh worked but `ssh -t` and rsync both hung. After session was killed via `~.`, retries succeeded. `.bashrc`/`.bash_profile` clean. Concluded transient server-side issue, no fix needed.

**Commits on dev/framework:**
- `20d7802f` — Apply V291 canonical fixes to FHIR message structures (319 files, +7188/-660)
- `f100e596` — Fix malformed path-resource parameter in v2plus.xml
- `6e3fd599` — Add safety guards to push-to-build.sh

**Cross-branch:**
- Merged dev/framework → main (user did this manually). origin/main now at `f100e596`.
- Ran push-to-build.sh after the merge. origin/build at `34bc7ca5` ("Update from main") with latest content.
- Auto-ig-builder kicked off — should be building at `https://build.fhir.org/ig/HL7/v2ig/branches/build/`.

### Current State (at end of 2026-04-22)
- Branch: `dev/framework` (1 commit ahead of origin — the push-to-build.sh guards)
- Last checkpoint: `6e3fd599` — Add safety guards to push-to-build.sh
- Tests: 84 message-structure comparison tests pass; 3 pre-existing failures unchanged (registry drift × 2, ER7 leak)
- Working tree: clean (2 untracked .tiff files still hanging around)

### Relevant Context (carried into 2026-04-23)
- **Canonical-only filter**: `apply_canonical_to_fhir.py`'s `_disc_key()` includes `v291_value` so that "we changed V291 from X to Y here" is treated as a fix-to-shuttle even if raw V291 also disagreed with FHIR. If V291 didn't change between raw and canonical, the disc is filtered out — it's an open FHIR/V291 disagreement, not a fix we made.
- **Position-based element matching**: The apply script finds FHIR elements by 1-indexed position from `extract_fhir_segments()`, then sanity-checks that the segment code matches before patching. This avoids brittleness from element-ID assumptions.
- **Why XML fix happened**: The malformed `path-resource` block on line 244 was a hand-edit error — only one block in the file was bad, all others were well-formed. v2plus-subset.xml unaffected. Not a generator bug.
- **push-to-build.sh stale-main bug**: The script's docstring is explicit ("Always pulls from main"), but the user's mental model was "the script handles everything". The new guards prompt for confirmation if main is behind or if the current branch has unmerged IG content.
- **Auto-ig-builder branch naming**: Still constrained to `[A-Za-z0-9_-]`. We're on `build` (flat name), so this is fine.

---

## Session Handoff - 2026-04-16

### Completed This Session
- **V291 reconciliation**: reduced 94 multi-occurrence differences to 35 (83 fixes in fixes.json)
- **Broken extraction investigation**: QBP_Q11 clause 5.3.3.3 is Word parsing artifact (hidden columns); NMD_N02 second table is ACK^N02^ACK mislabeled by caption reuse
- **Cosmetic fixes**: "Segment" suffix removal (313 changes), dash normalization (81), group names (COMPONENT→COMPONENTS), singular/plural alignment
- **PRT/OBX description audit**: 7 typos, 33 segment-code replacements (ORC→Common Order, RXO→Pharmacy/Treatment Order, etc.), 21 qualified observation group fixes (Patient Observation, Specimen Observation, etc.)
- **Review report**: `v291-canonical/v291-review-report.html` — ACK section with 116 messages, yellow-highlighted non-standard captions, per-structure provenance with events, cardinality recommendations
- **New scripts**: `audit_prt_descriptions.py` (clause refs on every finding), `generate_v291_review_report.py`
- Commits: `148c826a`, `7b982c1a`, `285950ba` (3 ahead of origin)

### Current State (at end of 2026-04-16)
- Branch: `dev/framework` (3 commits ahead of origin)
- Last checkpoint: `285950ba` — Fix qualified observation group PRT descriptions
- 83 fixes total, 35 remaining multi-occurrence differences

---

## Session Handoff - 2026-04-15 20:30 UTC

### Completed This Session

**Message Structure Comparison (FHIR vs V291):**
- Built `tooling/scripts/compare_message_structures.py` — compares 418 FHIR structures against V291, categorizes diffs as structural vs cosmetic, generates JSON/Markdown/HTML reports
- 84 tests in `test/test_compare_message_structures.py`, all passing
- Commit: `c2757bd1`

**V291 Extraction Fixes:**
- Split table continuation: CCM_I21 (5→152 rows), CCR_I16 (35→185), CCU_I20 (11→162) — gender harmony insertions split Word tables
- Choice group markers (`<`, `>`, `|`) now parsed in 22+ structures across CH11/12/16/17
- Clause numbers computed from Word heading hierarchy, replacing internal table indices in all provenance
- Commits: `92bd8482`, `385d0074`

**V291 Internal Consistency Report:**
- Built `tooling/scripts/compare_v291_occurrences.py` — compares multiple occurrences of the same structure ID within V291
- Fine-grained classification: bracket_malformed, cardinality, desc_typo, desc_cosmetic, desc_meaningful, etc.
- `--canonical` flag runs against fixed data so resolved issues drop off
- Commit: `898a88c9`, `15fd3232`

**V291 Canonical Pipeline:**
- `v291-canonical/fixes.json` — declarative manifest of all fixes with traceability (35 entries)
- `tooling/scripts/apply_v291_fixes.py` — clones raw → applies fixes → writes canonical + HTML report
- Supports: bulk bracket normalization, description_titleize, description_replace (with segment_filter), pending_review items
- Commits: `f7ddc5f7`, `01e6b391`, `ad83e520`

**ACK Structure Reconciliation (foundational for the 2026-04-23 collapse):**
- Fixed all ACK descriptions: MSH→"Message Header", MSA→"Message Acknowledgment", SFT→"Software", UAC→"User Authentication Credential", ERR→"Error"
- Fixed ERR cardinality in clauses 5.4.4-5.4.7: `[ ERR ]` → `[{ ERR }]`
- **114 of 115 ACK structures now identical** — ready to collapse into single canonical structure
- 1 outlier (clause 10.4, UAC repeating) flagged as REVIEW-0001 for V2 Management

**FHIR Resource Fixes:**
- Varies: moved from segment/segments/ to data-type/ as abstract data type derived from Base
- Hxx: updated description as "any segment or segment group" placeholder
- I12-I15: created 4 event StructureDefinitions (Patient Referral, CH11)
- V2 mgmt review report expanded to 12 sections (Varies, Hxx, QPD, choice groups, O59, message structure findings)
- Commits: `8d7a54fe`, `69f2024c`

**Remaining V291 consistency (after fixes):** 16 structures, 94 differences (down from 24/311)

### Current State (at end of 2026-04-15)
- Branch: `dev/framework` (up to date with origin, 14 commits this session)
- Last checkpoint: `ad83e520` — Fix ACK descriptions, ERR cardinality, add pending review support
- Tests: 84 message structure comparison tests passing; other test suites not re-run
- Working tree: clean (2 untracked .tiff files)

## 2026-05-01 — LLM extraction switched to Vertex AI, blocked on GCP org policy

### Completed

**Switched `tooling/scripts/extract_v291_llm.py` from direct Anthropic API to Vertex AI** (commit `a0b4b04b`). Replaced `anthropic.Anthropic()` with `AnthropicVertex()` (constructor reads `ANTHROPIC_VERTEX_PROJECT_ID` + `CLOUD_ML_REGION` from env automatically). Removed the `ANTHROPIC_API_KEY` check. Updated model ID to `claude-sonnet-4-6@default` to match the user's convention from `ANTHROPIC_DEFAULT_SONNET_MODEL`. Updated `.claude-dev/provision.sh` to install `anthropic[vertex]` (which pulls `google-auth`) instead of bare `anthropic`. Verified `~/.config/gcloud/application_default_credentials.json` is in place from the user's Claude Code Vertex auth.

**Discovered GCP org policy gate on `structured_outputs` feature.** The 3-table sanity check (`--limit 3` on CH03_PatientAdmin.docx) fails at the first call with `Organization Policy constraint constraints/vertexai.allowedPartnerModelFeatures violated for projects/370789798156 attempting to use a disallowed feature structured_outputs for Partner model claude-sonnet-4-6`. The remaining two calls fail at the schema layer with `output_config.format: Extra inputs are not permitted` — same root cause: the SDK's `messages.parse()` helper sends `output_config.format` to enforce structured output, which is exactly what the org policy gates. Three workarounds documented in JOURNAL ACTIVE; user to choose between requesting org policy expansion (zero code change) and refactoring to manual JSON parsing with client-side Pydantic validation (~30 min).

### Why

- **Vertex over direct API**: user has no Anthropic API key but already authenticates to Anthropic via Vertex (it's how Claude Code itself reaches the model). All the env vars (`ANTHROPIC_VERTEX_PROJECT_ID=nist-gcp-itl-hit`, `CLOUD_ML_REGION=global`) and ADC were already in place — switching the SDK class was the only real change. Pricing on global endpoints matches direct API rates ($3/$15 per M tokens for Sonnet 4.6, no Vertex premium), so the cost-estimate math in the script stays correct.
- **`@default` suffix on model ID**: matches the user's existing convention (`ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-6@default`); Anthropic Vertex docs confirm bare `claude-sonnet-4-6` would also work but `@default` is more explicit about routing intent.
- **Stop and hand off rather than refactor**: the manual-JSON-parsing refactor is ~30 min of work plus a second sanity check, and the user signaled an imminent context clear. Better to commit the partial progress (Vertex switch is genuinely useful regardless of which workaround we pick) and let the next session decide between the two paths fresh.

### Commits this session

On `dev/framework`:
- `a0b4b04b` — Switch LLM extraction to Vertex AI client (1 ahead of origin; not pushed)

### Relevant context for next session

- **`messages.parse()` is the gated call**, not `messages.create()`. If we go the manual-JSON-parsing route, the script structure stays the same except the LLM call wraps `client.messages.create()` and we parse `response.content[0].text` ourselves. The `SYSTEM_PROMPT` constant already contains the JSON shape examples — would need to add a "respond with JSON only, no preamble" instruction at the end and swap the Pydantic schema-injection for a textual schema description.
- **Prompt caching still works on Vertex** for plain `messages.create()` — `cache_control: {"type": "ephemeral"}` is wire-compatible. The system-prompt cache savings the script was designed around survive the refactor.
- **Org policy URL**: `https://docs.cloud.google.com/vertex-ai/generative-ai/docs/control-model-access` (from the error message). The specific allowlist entry to request: `publishers/anthropic/models/claude-sonnet-4-6:structured_outputs`. If pursued, may also need entries for other models we plan to use later (Opus 4.7, Haiku 4.5).
- **GCP project number** in the error message is `370789798156`, which corresponds to `ANTHROPIC_VERTEX_PROJECT_ID=nist-gcp-itl-hit`. Useful for the org policy ask if the admin needs the numeric project ID.
- **Both blockers are independent.** The HL7 template-trust whitelist (auto-IG publication) and the GCP `structured_outputs` policy (LLM extraction) can be pursued in parallel — they touch different systems and different stakeholders.

---

---

## 2026-05-07 → 2026-05-15 — Both blockers moved: Vertex unblocked, HL7 template trust path identified + submission in flight

### Completed

**Researched and documented the HL7 IG template trust submission process.** Prior memory framed it as "request inclusion at fhir.org/templates" — that turned out to be a *catalog*, not the trust gate. The actual gate is hardcoded in `HL7/fhir-ig-publisher` → `org.hl7.fhir.publisher.core/src/main/java/org/hl7/fhir/igtools/templates/TemplateManager.java` → `checkTemplateId()` method (~lines 355-373). The PR shape (per merged PRs #889, #1001, #1265) is a one-line addition to the trusted-package-ID array, and the code comment states "changes to this list require discussion with the FHIR Product Director first" — that's Grahame Grieve (`@grahamegrieve`), who has merged every recent template-trust PR. Discussion happens on **#IG creation** stream on chat.fhir.org. Not FHIR-I work group, not Lloyd McKenzie — this is tooling, not spec governance. Memory file `project_template_whitelisting.md` rewritten with the now-known process.

**User extracted the v2plus template into its own GitHub repo and posted in Zulip.** The `local-template/` directory was copied out into `ig-template-v2plus/` (gitignored in this repo via `.gitignore` addition), then pushed to its own GitHub repo. User posted in #IG creation on FHIR Zulip asking how to proceed before opening the PR — the Zulip-first move is the cheapest first step (introduces the template, lets reviewers flag anything to fix before the PR).

**Built `tooling/scripts/probe_structured_outputs.py` (multi-model + raw-error-body version).** Tests `messages.parse()` across Sonnet 4.6, Sonnet 4.5, Haiku 4.5, Opus 4.7, Opus 4.1 (with and without `@default` suffix). Dumps full HTTP status, request_id, and response body for every call so the output can be shown verbatim to GCP/IaaS administrators. Initial uncommitted version of the script (from a prior session) summarized errors as `BLOCKED by org policy` / `NOT FOUND` / `OTHER ERROR`; rewrote to expose the raw error envelope after the user's IaaS team gave a "curious response" suggesting they wanted hard evidence.

**Confirmed Vertex `structured_outputs` policy expansion landed.** User reported on 2026-05-14 that the org policy had been updated; re-ran the probe and confirmed both `claude-sonnet-4-6@default` and `claude-opus-4-7@default` now return `Result: SUCCESS` with valid Pydantic-validated output. Sonnet 4.6 returned `color='ocean blue', reason='...'` (207 input / 34 output tokens); Opus 4.7 returned `color='teal', reason='...'` (265 input / 53 output tokens). The fix the IaaS team applied was adding two values to `constraints/vertexai.allowedPartnerModelFeatures`: `publishers/anthropic/models/claude-sonnet-4-6:structured_outputs` and `publishers/anthropic/models/claude-opus-4-7:structured_outputs` — exactly what the original error message had named.

**Updated memory.** `project_vertex_structured_outputs_block.md` rewritten — was framed as an active blocker, now framed as historical context + a "what to do if it returns" guide pointing at the probe. `project_template_whitelisting.md` rewritten with the concrete TemplateManager.java + Grahame + #IG creation Zulip path. `MEMORY.md` "External Blockers" section renamed to "External State" since neither item is a blocker any more — Vertex is done, HL7 trust is in process.

### Why

- **Probe rewrite over relying on the existing summarizer**: the prior probe printed `BLOCKED by org policy` for the org-policy errors, which is informative for us but not enough to satisfy a skeptical IaaS team. The full GCP error envelope (`{"error":{"code":400,"status":"FAILED_PRECONDITION","message":"Organization Policy constraint constraints/vertexai.allowedPartnerModelFeatures violated for projects/370789798156 attempting to use a disallowed feature structured_outputs..."}}`) is unmistakable — it's GCP's standard error format (not Anthropic's), names the constraint by ID, names the project by number, and even tells the admin exactly what value to add. Letting the IaaS team see that verbatim removed the question of "is this really a GCP-side issue."
- **Zulip-first over PR-first for template trust**: the trust-list change is a one-line PR, but the criteria for what gets accepted are not fully written down — the code comment says "discussion with the FHIR Product Director first." Posting in #IG creation up front is the lowest-cost way to discover whether the template is in shape to be PR'd, or whether something needs to be fixed first. PR feedback would surface the same info but with more wasted work.
- **Memory framing shift "blockers → state"**: the prior framing locked us into thinking of these as walls. With both moving forward — one resolved, one in flight — the right framing is "state to track" so future sessions don't treat them as still-blocking.

### Commits this session

On `dev/framework`:
- (probe + JOURNAL + .gitignore commits below — see "Final state" in handoff)

On `main` / pushed to `build`:
- None (no IG content changed; tooling-only)

### Relevant context for next session

- **Probe script (`tooling/scripts/probe_structured_outputs.py`) is now committed** as a permanent verification tool. Re-run it any time `messages.parse()` starts failing on Vertex — the GCP error envelope is unmistakable and immediately tells you which feature/model needs to be added to the allow list.
- **The current probe still has a couple of cosmetic warts**: (1) older models without the `@default` suffix return Anthropic-format errors saying "output_config: Extra inputs are not permitted" — that's the older models not supporting structured_outputs at all, unrelated to org policy and won't change; (2) older models *with* `@default` return 404 — that's just Vertex not accepting the alias, also unrelated. These aren't bugs in the probe; they're legitimate state of those models on Vertex. If we add a future model (e.g. Sonnet 4.7), add it to the `MODELS` list.
- **The template trust submission has not been opened yet** — waiting on Zulip reply. If the reply lands as "go ahead and PR it", the next concrete step is adding the v2plus template's package ID to the array in `org.hl7.fhir.publisher.core/src/main/java/org/hl7/fhir/igtools/templates/TemplateManager.java` (HL7/fhir-ig-publisher repo) and opening a PR with Grahame as reviewer.
- **The Vertex switch in `extract_v291_llm.py` is from 2026-05-01** — that work is unchanged. With the policy now expanded, the script should run end-to-end. The 3-table sanity check is the natural next-session first move.
- **No build was attempted this session** — auto-IG is still rejected by template-trust on the build branch. That branch's state is unchanged (`origin/build` at `865ecd74`). Don't try push-to-build until the template trust PR lands; it'll just fail in the same way.

---

---

## 2026-06-02 → 2026-06-04 — LLM extraction end-to-end on CH03, 98% cross-corpus agreement

### Completed

**Hit a new Vertex `structured_outputs` failure mode and fixed it by splitting the schema by hint.** The 3-table sanity check the prior handoff prescribed failed with `Schema is too complex.` (1 call) and `Grammar compilation timed out.` (2 calls) — different from the org-policy block, this time the structured-decoding grammar compiler rejecting our Pydantic schema. Root cause: `ExtractionResult` was a discriminated union with three `Optional[NestedModel]` fields, which Pydantic generates as `oneOf: [null, $ref]` per optional. The grammar compiler has to enumerate all combinations of which optionals are present × all nested shapes; with three independent optionals + several nested types it timed out. Refactored `extract_v291_llm.py` to drop the discriminated union: the `likely_extractable` heuristic already classifies CH03 tables with 100% coverage (108 msg_structure + 21 segment, 0 unknown), so the client picks the schema (`MessageStructureRecord` or `SegmentRecord`) per call. Each schema is now flat with required fields and small defaults; both compile cleanly. System prompt rewritten from "classify into one of three categories" to "extract per the mode the client picked" while preserving the cached prefix. Added `--offset N` flag to allow targeted segment-table validation (CH03's first segment is candidate 109, so without `--offset` we'd burn 108 message-structure calls to reach it).

**Full CH03 extraction succeeded.** 129/129 tables, 0 errors, $2.31, ~30 minutes. Cache reads dominated after warmup (260k cache_read vs 36k cache_creation). Effective per-table cost dropped from the sanity check's ~$0.04/table to ~$0.018/table on the full run.

**Found and fixed two bugs in `compare_python_vs_llm.py`.**
1. The initial run reported 50/106 disagree_parsed_only and only 55/106 fully_agree. Investigation showed `is_pydocx_group_marker` used substring matching: `"end" in elem.get("description", "")`. "Person Gender and Sex" contains "end" because "Gender" contains "end" as a substring (G-E-N-D-E-R). The heuristic stripped 20 legitimate segments from python-docx and 12 from the LLM corpus, manufacturing fake disagreements at every position after the GSP/GSR row block. Replaced with `desc.startswith("--- ")` — the actual python-docx convention for group markers.
2. The script joined corpuses by filename, but python-docx names files by `enumerate()` index while the LLM names by `tableIndex` — the filenames diverge even when the underlying data is identical. Joined 0 files by filename. Replaced with `(structureId, clause, tableIndex)` from provenance as the join key.

After both fixes: **104/106 fully agreeing (98%)**. The 2 remaining diffs are minor (whitespace + 1-element length).

### Why

- **Per-hint schemas over manual JSON parsing**: the alternative was dropping `messages.parse()` and parsing JSON on our side with client-side Pydantic validation (the workaround weighed back in the 2026-05-01 session). Splitting schemas was both cheaper to implement (~15 lines changed) AND preserves wire-level schema enforcement, which is the whole point of using `structured_outputs` in the first place. The cost paid is that the LLM can no longer override the heuristic to bail out as "not_extractable" — but the heuristic was already 100% on CH03, so this is paying nothing in practice. The "not_extractable" escape hatch can be added back in a future schema-extension if we hit a chapter where it matters.
- **`startswith("--- ")` over substring match**: the python-docx convention is precise — group markers always start with `--- ` (three dashes + space) and have either empty code or `}]`. The substring match was lazy; `startswith` is what the code should have been all along.
- **Provenance-based join over filename-based**: filename should be considered a presentation concern, not the canonical identifier. The provenance triple `(structureId, clause, tableIndex)` is what makes a table-occurrence unique in the source document and is what both extractors agree on.

### Commits this session

On `dev/framework` (local — gh auth lapsed, 3 ahead of origin):
- `3e3317f7` — Split LLM extraction schema by heuristic hint, add --offset flag
- `12e31fd7` — Fix compare_python_vs_llm.py false positives and join key
- `bfb565b2` — Add CH03 cross-validation report, gitignore v291-llm/

On `main` / pushed to `build`:
- None (no IG content changed; tooling-only).

### Relevant context for next session

- **Auth is the immediate blocker on push.** `gh auth status` reports "not logged into any GitHub hosts" — the 7-day PAT from the 2026-04-30 `gh` install lapsed. User refreshes auth → next session pushes. No commits will be lost in the meantime.
- **The "Schema is too complex" failure mode is a Vertex `structured_outputs` constraint, not a Claude limit.** If we add more deeply-nested Pydantic schemas in future tooling, hit it again, the same split-by-classification pattern applies. Worth remembering that complex discriminated unions are the killer; flat schemas with small defaults compile fine.
- **Cache warmup pays off.** First few calls in a run pay full `cache_creation_input_tokens` cost; thereafter `cache_read_input_tokens` dominates. Don't size cost estimates from a `--limit 3` sanity check — it overstates by ~2× compared to a full chapter run.
- **The 2 remaining CH03 diffs are worth glancing at before broader rollout but neither is a script bug.** ADT_A01_03_4 row 12: LLM has "Usual Work /" (the Word cell has two paragraphs; `render_table_as_markdown` joins them with `" / "`), python-docx strips the trailing slash. ADT_A44_03_80: 1-element parsed length difference; not investigated in detail. Both are noise relative to the 98% agreement signal, but they are real signals about edge cases in Word cell handling.
- **The comparison script is now message-structure-only.** CH03 produced 21 LLM-extracted segments at `v291-llm/segments/` (EVN, PID, PV1, ..., GSC) that have no diff counterpart. Adding the segment-side comparison is the natural next tooling extension.
- **Cost calibration for future chapters.** CH03 at $2.31 for 129 tables. CH02_Control is probably similar (control-field tables + vocabulary). The full V2.9.1 corpus has ~696 messages + ~192 segments across 17 chapters; ballpark a $15-25 total LLM cost to extract everything once.
- **`v291-llm/` is gitignored except `comparison-report.md`.** Parallel to how `v291-extracted/*` works. Re-runs locally regenerate the corpus; only the report is the trackable artifact.

---

---

## 2026-06-08 — LLM extraction extended to data types; CH02 + CH02A + CH07 cross-validated

### Completed

**Added a `data_type` extraction mode to `extract_v291_llm.py`.** Third Pydantic schema alongside `MessageStructureRecord` and `SegmentRecord`: `DataTypeRecord` with a `DataTypeOccurrence` carrying a list of `DataTypeComponent` (9 attrs — sequence, length, confLength, dataType, optionality, tableBinding, name, comments, sectionRef — distinct from segment's 9 by swapping repetition+itemNumber for comments+sectionRef). New caption-style constant `COMPONENT_CAPTION_STYLE = "Component Table Caption"` extends the `likely_extractable` heuristic. System prompt gained a new "# Mode: data_type" section with the column shape and an explicit `comments`/`sectionRef` rules subsection. Also factored out `_flush_registry` as a shared helper between segments and data types, deduping appended occurrences by `(clause, tableIndex)` so re-runs of the same chapter are idempotent (closes the duplicate-provenance follow-up surfaced in the 2026-06-04 segment work).

**Fixed a chapter-suffix regex bug in `extract_v291_llm.py`.** `re.match(r"CH(\d+)", ...)` was dropping the letter suffix on `CH02A_DataTypes.docx` → chapter `"02"` / clause prefix `"2."`, but python-docx uses `"02A"` / `"2A."`. The comparison join would have silently failed for every data type. Changed to `r"CH(\d+[A-Z]?)"`. Same fix prepares the ground for CH04A, CH04B.

**Added a parallel data-type section to `compare_python_vs_llm.py`.** Indexes by `(code, clause, tableIndex)`, compares the 9 component attributes, buckets as `fully_agree` / `agree_with_metadata_diff` / `disagree_components`, surfaces duplicate provenance keys. Mirrors the segment section's shape (one report file, three sections now).

**Fixed `is_pydocx_group_marker` to recognize bracket-only code variants.** CH07's CSU_C09 had two undescribed group markers (`{code: ']', desc: ''}` and `{code: '}', desc: ''}`) that the explicit allowlist `code in ("", "}]")` missed. Slipped markers caused cascading false diffs after position 20. Replaced with a structural check: any code with no alphanumeric chars is bracket-only and therefore a marker. Real segment codes always have alphanums; `ROL|` and similar choice-suffix segments have alphanums in the prefix. ADT_A44_03_80 now correctly buckets as `fully_agree` (was the second residual diff from the 2026-06-04 CH03 work).

**Extracted CH02A_DataTypes (83 tables, $0.74), CH07_Observations (37 tables, $1.38), CH02_Control (16 tables, $0.18).** Total $2.30 for this session, ~$4.60 cumulative across all 4 chapters. Cache reads dominate at scale — CH02A landed at ~$0.009/table (cheaper than CH03's $0.018/table because more table-level homogeneity).

**Restored push capability.** The 2026-04-30 PAT had lapsed (7-day expiry on the `gh` install token); user generated a new PAT and added it to zshenv as `GITHUB_PERSONAL_ACCESS_TOKEN` plus a `GH_TOKEN` alias for `gh`. The initial push attempt failed because the git remote URL had the OLD token baked in (`https://x-access-token:ghp_OLD@github.com/...`) — `git push` uses the URL-embedded credentials, bypassing both env vars and the credential helper. Fix: `git remote set-url origin https://github.com/HL7/v2ig.git` to strip the embedded token, after which `/home/claude/.git-credential-helper` reads `GITHUB_PERSONAL_ACCESS_TOKEN` at each invocation. All 7 commits pushed; branch in sync with origin.

### Results (cumulative across CH02 + CH02A + CH03 + CH07)

| Section | Common | Fully agree | Disagreements |
|---------|--------|-------------|---------------|
| Message structures | 125 | 109 (87%) | 16 = CH07 chapter-column-only (pydocx bug) |
| Segments | 52 | 51 (98%) | 1 = CH03 GSR extra row (LLM, prior session) |
| Complex data types | 71 | 70 (99%) | 1 = curly-vs-straight apostrophe (DLN) |

Plus three "LLM-only" findings worth carrying forward:
- **12 primitive data types** (DT, DTM, FT, GTS, ID, IS, NM, SI, SNM, ST, TM, TX) — python-docx's 9-column filter rejects them entirely; LLM captures them naturally
- **5 ACK structure variants** (ACK_A03, ACK_A33, ACK_R01, ACK_R30, ACK_R31) — LLM picks per-event structureIds while pydocx uses the third caption token (`ACK`) consistently
- **0 false coverage gaps from pydocx** — every pydocx-only entry is accounted for

### Why

- **Per-chapter data_type schema over a generic component schema**: data types and segments have overlapping but distinct 9-attribute shapes. Folding both into one schema (with all 11 attributes as optional) would have produced messier validation and likely confused the LLM about which fields apply. Three flat schemas (one per heuristic hint) keeps each one tight and compiles cleanly through Vertex `structured_outputs` (no repeat of the "schema too complex" failure from 2026-06-04).
- **Idempotent `_flush_registry` over write-each-call**: the segment-side flush was append-only, and the 2026-06-04 handoff flagged that re-running CH03 would have duplicated every segment occurrence. Adding dedupe by `(clause, tableIndex)` while extracting `_flush_registry` for the new data-types code path was the right time to make it idempotent. Cost: ~15 LOC.
- **Group-marker heuristic: structural over allowlist**: maintaining a growing list of bracket variants (`""`, `"}]"`, `"]"`, `"}"`, possibly `">"`, ...) is brittle. The structural rule "no alphanumerics = bracket-only = marker" generalizes cleanly and won't need updating when a new variant appears.
- **Stop signal triggered + investigated, not blindly proceeded**: when CH07 dropped to 17% agreement vs CH03's 98%, the user's "stop if any of them have significant issues" criterion fired. Investigation found the disagreements were all caused by python-docx bugs, not LLM regressions, so proceeding to CH02 was the right call. The handoff documents both findings so the next session knows the LLM corpus is the more reliable source on these points.

### Commits this session

On `dev/framework` (all pushed to origin):
- `27b4f71d` — Add data_type mode to LLM extraction and comparison scripts
- `4a3a76ae` — Extend pydocx group-marker heuristic, add CH02/CH02A/CH07 results

Plus 5 commits inherited from the 2026-06-04 session that were finally pushed this session (`3e3317f7`, `12e31fd7`, `bfb565b2`, `8c1c7a9b`, `f08f9356`).

On `main` / pushed to `build`: none (tooling-only).

### Relevant context for next session

- **Git remote URL no longer carries an embedded token.** Future PAT rotations only need updating `GITHUB_PERSONAL_ACCESS_TOKEN` in zshenv — the credential helper picks up the new value automatically. The lesson: don't bake tokens into remote URLs (they bypass the credential helper and silently expire). If a fresh container re-bakes the URL via some provisioning script, the same `git remote set-url origin https://github.com/HL7/v2ig.git` strips it again.
- **`gh` needs `GH_TOKEN` or `GITHUB_TOKEN`, not `GITHUB_PERSONAL_ACCESS_TOKEN`.** User's zshenv now exports both. If `gh auth status` reports "not logged into any GitHub hosts" in a future session, that's the cause — either re-source the env or re-run `gh auth login --with-token` against `$GITHUB_TOKEN`.
- **The python-docx chapter-column bug is reproducible.** Any chapter that imports GSP/GSR/GSC (or other harmony segments) will show "disagree_both" in the comparison report, all chapter-only. Future-chapter false alarms aside, the fix is in `extract_v291.py` — same Word table-continuation logic that needed CCM_I21/CCR_I16/CCU_I20 splitting on 2026-04-15.
- **CH02A primitives are real data, not LLM hallucination.** Spot-checked DT (`{length: "4..8", confLength: "8", name: "Date"}`) and SI (`{length: "1..4", confLength: "4=", name: "Sequence ID"}`) — both extract correctly from the narrow source tables. The empty `dataType`/`optionality`/`sectionRef` fields aren't missing — primitives genuinely don't have those attributes in the source.
- **Cost calibration update.** Per-chapter LLM cost was: CH02A $0.74 (83 tables), CH07 $1.38 (37 tables but more output tokens — message structures are bigger), CH02 $0.18 (16 tables, mostly small segments). The output-token cost dominates on segment/message work; cache-reads dominate on data types (more schema reuse). Full V2.9.1 should still land under $15 total.
- **`v291-llm/` directory is large now**: 197 message-structure files, 52 segment files, 83 data-type files. All gitignored except `comparison-report.md`. Re-runs locally regenerate; only the report is tracked.

---

---

## 2026-06-08 (later) — Three known bugs fixed before scaling LLM extraction further

### Completed

**Fixed the python-docx chapter-column drop on harmony-inserted rows.** Inspected `parse_message_structure_table` in `extract_v291.py` and confirmed it reads `chapter_col = row[3].strip()` unconditionally. Then traced the actual Word cell shape for CH07's ORU_R30 table (`python3 -c "from docx import Document; ..."`): standard rows are 5-cell `['MSH', 'Message Header', '', '2', '2']` with chapter at index 3; harmony rows are 6-cell `['[{GSP}]', 'Person Gender and Sex', '', '', '3', '3']` with an extra empty cell at index 3 and chapter shifted to index 4. Factored out a new `_extract_msg_struct_cols` helper that detects the 6-cell variant — if `row[3]` is empty AND there's a non-empty cell at index 4+, walk forward to find the real chapter. Both `parse_message_structure_table` and `_parse_table_no_header_skip` (the continuation-table variant) now route through this helper, so the fix covers split tables too. Eliminates all 16 false `disagree_both` entries on CH07 from the comparison report.

**Fixed the python-docx primitive-type column filter.** The handoff's framing was "9-column requirement excludes primitives" — that turned out to be wrong. Primitive tables ARE 9-column; the actual bug was the `if not row[0].strip(): continue` filter in `parse_data_type_components_table`. Primitives have empty `SEQ` cells (they're not subdivided into components) but carry real data in length/conf_length/name columns, so the row was being thrown away. Fix: change the empty-row filter to `if not any(cell.strip() for cell in row): continue` — only skip rows where every cell is empty. After re-running extraction, pydocx data type count went from 71 → 83 (added all 12 primitives: DT, DTM, FT, GTS, ID, IS, NM, SI, SNM, ST, TM, TX). All 12 cross-validate cleanly against the LLM extractions that already had them.

**Tightened the LLM structureId prompt rule.** Changed the in-prompt comment from "from the section heading 'ADT^A01^ADT_A01: ...'" (ambiguous; LLM had been synthesizing per-event IDs like `ACK_A03` for legacy ACK captions) to "third caret-separated token of the caption, verbatim". Added an explicit follow-up paragraph with the ACK example: `ACK^R30^ACK` yields `ACK`, NOT `ACK_R30`. The 5 existing stale `ACK_xxx` LLM-only entries remain in place — would need a re-run to validate the prompt fix in practice. Not done this session (cost ~$2.30 for CH03 alone, not worth burning until there's another reason to re-run).

**Re-ran pydocx extraction on the full corpus to verify the two pydocx fixes.** Took ~1 minute. Output counts: 191 segments (unchanged), 427 message structures (unchanged), 83 data types (+12 primitives), 517 events. No warnings, no errors. Spot-checked DT.json (new file, matches the LLM extraction exactly) and ORU_R30_07_233.json (harmony rows now have `chapter: '3'`).

**Regenerated `v291-llm/comparison-report.md`.** New totals: 124/125 msg structures (99%), 51/52 segments (98%), 82/83 data types (98%). All remaining diffs are minor known quirks (1 paragraph-join, 1 GSR row, 1 DLN apostrophe) plus 5 stale ACK_xxx entries from before the prompt tweak.

### Why fix before scaling

The choice was: extract more chapters (potentially uncover more bugs) vs fix the known bugs first. Fixed first because:
- The two known pydocx bugs would have polluted every future comparison report with the same false positives. Distinguishing new genuine findings from known noise on each new chapter is more expensive than fixing the bugs once.
- The 12 primitive types were single-source (LLM-only). Fixing pydocx promoted them to cross-validated — confidence gain on data we already paid for.
- Re-validating the fix on the existing 4 chapters cost $0 (LLM corpus on disk, only re-run pydocx + comparison). Cheaper than any new chapter run.
- Bugs aren't self-correcting; discovering them on more chapters doesn't solve them, just produces more reports with the same noise.

### Why the specific code shapes

- **`_extract_msg_struct_cols` helper over inline branching**: the same row-shape logic is needed in two call sites (`parse_message_structure_table` and `_parse_table_no_header_skip`). Pulling it out avoids drift and gives the bug + fix a clear, named home.
- **Forward-walk for chapter cell over special-casing harmony segments**: the original instinct was to hardcode `GSP/GSR/GSC → chapter '3'`, but that's a maintenance trap — every new harmony segment would need an addition. The structural rule (the 6-cell variant always has the real chapter at index 4 or 5 with empty index 3) generalizes to any future harmony insertions without code changes.
- **`not any(cell.strip() for cell in row)` over a primitive-detection branch**: the alternative was adding a parallel "primitive table" code path. But primitive tables and complex-type tables have the *same shape* (9 columns, same headers) — they only differ in which cells happen to be empty. The right fix is to be less aggressive about row filtering, not to add a parallel branch.
- **Prompt tweak + paragraph over schema change**: could have added a Pydantic validator that rejects synthesized IDs, but that would push the failure to API-call time (rejection + retry burn). Clarifying the prompt prevents the failure upstream and is cheaper.

### Why NOT re-running LLM to validate the ACK prompt tweak

Cost is the issue. Re-extracting CH03 alone (the chapter with multiple ACK captions) is ~$2.30. The tweak is small, the model is being asked to do something simpler than before (verbatim copy vs synthesize), and the existing pattern for non-ACK structures (verbatim copy of the third token) is already what the LLM does correctly. High confidence the tweak works; the only thing we lose by deferring is the empirical confirmation. Will pick up naturally on the next CH03/CH07 re-run.

### Commits this session

On `dev/framework` (NOT pushed — auth blocked, see ACTIVE pending user actions):
- `877b19e8` — Fix pydocx harmony chapter-column drop and primitive-type filter; tweak LLM ACK structureId rule

Branch is now 2 commits ahead of origin (this session's commit + last session's `a6ac6ebf` JOURNAL update).

### Relevant context for next session

- **The `v291-extracted/` corpus on disk is now the post-fix version.** It's gitignored, so the commit doesn't capture it — but any tooling that re-reads it will pick up the fixed data. If a future session inadvertently re-runs `extract_v291.py` against an older version of the script, the fixed data would regress.
- **The 6-cell harmony row pattern is documented in `_extract_msg_struct_cols`'s docstring.** If a future chapter run surfaces a 7-cell or 8-cell variant (more extra empty cells from a different Word artifact), the forward-walk logic handles it automatically — only the docstring needs updating.
- **Comparison report header counts: msg structures common is still 125** — the LLM corpus's 5 stale `ACK_xxx` entries remain as "LLM-only" rather than rejoining "common". The 5 will disappear if/when CH03 + CH07 are re-extracted with the new prompt.
- **The remaining ADT_A01 "Usual Work /" diff is a `render_table_as_markdown` quirk in the LLM script, NOT a pydocx bug**: the Word cell has two paragraphs, the LLM script joins with " / ", pydocx walks raw cell text and gets just "Usual Work". Could be fixed by changing the markdown renderer to use `"\n"` instead of `" / "`, but that'd ripple through cached prompt tokens. Low priority.
- **Push auth root cause**: the credential helper is being invoked correctly (verified via `GIT_TRACE=1`) — it just receives a PAT value that GitHub rejects. Either the value in `$GITHUB_PERSONAL_ACCESS_TOKEN` is expired/revoked, or the env var was unset when the bash session started. Worth checking `echo "$GITHUB_PERSONAL_ACCESS_TOKEN" | head -c 10` after the user refreshes the PAT to confirm the value is what they expect.
Read on demand only.

## 2026-08-18 → 2026-08-19 — CH02C text fidelity closed (D7–D9); vocabulary work moved to its own branch

### Completed

**Applied the reviewer's whole remaining "decide" queue in one pass**, as
ADR-0008 D7, D8 and D9. The user went through the report field by field and
gave per-field instructions; those became six new rules plus two
representation decisions.

**D7 — six rules.** Three repair characters that should not be in the document
at all: a stray `Â` left by a doubly-encoded non-breaking space (0301),
Symbol-font glyphs from the Unicode private use area (0964), and runs of
non-breaking spaces in prose (0301, 0827). Three deal with the space runs D3–D6
did not claim: an indent at the start of a line is *kept* at two spaces, every
other run collapses, and a run held between two quote marks is preserved
because there the spaces are the value. 148 values changed. The outstanding
double-space group went from 143 values to **zero**.

**D8 — table 0227 (MVX) maps to an external metadata record.** The user was
right that THO already has one: `NamingSystem/MVX` plus `ValueSet/v2-0227`,
which composes from `http://hl7.org/fhir/sid/mvx`. The published URI is
retained. Three separate open findings about 0227 collapse into this one
decision.

**D9 — THO's `MasterfileActionCode` wins** over Chapter 2C's spaced spelling
for table 0180.

**Rebuilt how the review report presents itself**, because three of the user's
observations were really complaints about the report rather than the data:

- **Truncation removed.** Values were cut at 300 characters, which hid the very
  thing being reviewed — table 0952's difference from THO is ~900 characters
  in, and 0078's double space is at ~684. Cells now scroll instead.
- **Word-level diff highlighting**, with a similarity floor. 0952 shows its
  three real differences; the other four THO disagreements say "these are two
  unrelated definitions rather than two versions of one" and highlight nothing,
  which is what the user asked for.
- **A "Decided" class.** A settled group moves out of *Decide* and carries the
  reasoning with it, so the report answers both "what is left" and "what did we
  conclude". Eight groups are now decided; eight remain.
- **A character inventory.** Every non-ASCII character in the emitted corpus,
  counted, with a verdict — the user asked for a scan for more oddities like
  the `Â`, and making it permanent means the next one is found by the report
  rather than by eye.

**Opened `v291-extracted/vocabulary-future-corrections.md`**, the backlog for
the pass *after* the fidelity load. Seeded with eight entries; the user's own
was 001, cross-references into V2 with no version attached.

**Split the workstream onto its own branch** at the user's request (2026-08-19).

### Why the specific shapes

- **Two non-prose fields joined the collapse rule and nothing else.**
  `tableMetadata.where used` and `valueSet.Content Logical Definition` each
  have exactly one run in the whole chapter and the user decided both. They are
  deliberately *not* added to `DESCRIPTIVE_FIELDS`, because the prose rules —
  the comma after `e.g.`, dash spacing — must not reach a reference list or a
  value set expression. The rule chain already supported per-rule field sets,
  so this cost one line.
- **An indent is kept, not collapsed.** A run of spaces at the start of a line
  is doing something: 0396 uses it to indent a list of NCPDP code sets. Two
  spaces is the same judgement D3 made about the space after a period — the
  shape is meaningful, the exact width is not. Only two values in the corpus
  have one, both in 0396, both published at three spaces.
- **A no-op is not a change.** `re.subn` counts a replacement even when the
  result is identical, so an indent already two spaces wide would have been
  logged as changed. The indent rule counts real changes only; a change log
  full of no-op entries makes the real ones harder to find.
- **The report distinguishes three ways a non-breaking space can leave.** Six
  of the eight were leading or trailing and had been removed by D2's strip all
  along — the report was showing them as `preserved` with a note that the four
  in `codeSystem.URL` were "the ones that matter". They were the ones that did
  not. Only two needed a new rule.

### The findings worth carrying forward

**D6's lesson bit a second time, in a new way.** The `Â` rule originally
matched `Â` followed by a non-breaking space — correct for python-docx. The LLM
substitutes an ASCII space there, so the rule repaired one corpus and not the
other, and the comparison reported our own rule as a pipeline disagreement. Now
matches either. **Any rule that edits characters has to be checked against both
corpuses**, not just the one it was written from.

**Rule order silently moved five changes between decisions.** Placing the
general collapse before dash spacing absorbed five of D5's changes into D7's
count. Nothing was wrong in the output; the attribution was wrong. It was
caught only because every rule reports its own count and D5's fell from 16 to
11. This is the argument for per-rule counts, restated: they are not
bookkeeping, they are the regression test on the chain's order.

**Table 0821 looks like a hole in the published standard.** Its coded content
grid is six rows by five columns, entirely blank, in a section that declares
three code systems and a value set. Both pipelines agree. This was found while
answering the user's question about the empty tables and is the most
substantive thing to come out of it.

**A discussion the user remembered is not in the record.** They asked for a
note in the report about the empty tables, recalling a long conversation. It is
in no artifact and no retained transcript. The lesson is narrow and practical:
**a decision that only exists in chat does not exist.** The report now has a
"Still open" note class for exactly this — context recorded against a section
that has not been settled, so the next round starts from what is known rather
than from nothing.

### Branch split

The user asked that every commit for the terminology IG live on its own branch.
Nine commits, contiguous at the tip of `dev/framework` and none on `main`, so
they split cleanly:

- `dev/v291-vocabulary-ig` created at `34459a3d` and pushed. Holds all nine.
- `dev/framework` reset to `2b38100a` and **force-pushed** (with the user's
  explicit approval — eight of the nine were already on origin). It now carries
  only the structural-review workstream.
- One follow-up commit on `dev/framework` adds a **branch map** to the top of
  its copy of `JOURNAL.md`. This file is per-branch, so without it a session
  starting on `dev/framework` would read a June ACTIVE section and never learn
  the vocabulary workstream exists.

### Commits this session

On `dev/v291-vocabulary-ig` (pushed): `34459a3d` — Clear the remaining Chapter
2C space runs and repair corrupt characters.
On `dev/framework` (pushed): `a2419452` — Add a branch map to JOURNAL.

### Still uncommitted, untouched, and not mine

`tooling/scripts/render_message_structures_html.py`,
`tooling/scripts/render_three_way_html.py`,
`v291-extracted/message-structures-decision-report.html`,
`v291-review/three-way-comparison-report.html`,
`vocabulary-comparison-report.html` — all dated 2026-06-19, predating this
workstream. Flagged to the user four times now; left alone. They belong to the
structural workstream, so they will follow `dev/framework` rather than this
branch.

---

---

## Rolled off JOURNAL.md 2026-09-17

## 2026-08-25 → 2026-08-27 — The field mapping, THO's canonicals, and the briefing brought current

### Completed

**Built the field-mapping document**, which the reviewer commissioned after
noticing that the Code System *Full Name* appears nowhere in the output. It
does not, and it is one of **24 fields out of 43 that reach no resource at
all**. Two of them carry a value on all 799 tables: the table-level
`Description` and `Type`. The largest single hole is the whole **Code System
Version block** — version, effective date, HL7 version introduced — none of
which is read. For `Effective Date` the chapter has *better* information than
what we publish, since `CodeSystem.date` comes from UTG where 414 of 416
resources carry the same bulk-load date.

The document is `v291-extracted/vocabulary-field-mapping.html` plus a Markdown
twin, authored in `field_mapping_spec.py` and joined to the corpus by
`render_field_mapping.py`. **The split is the point**: the mapping is authored
so a field can be recorded as *unmapped* — a question — rather than merely
described as unmapped, which is all a derived mapping could ever say. A
completeness check fails if extraction produces a field the spec does not
cover, so the document cannot quietly go stale.

**Writing it out found a real defect.** The writer never read `valueSets.URI`
and constructed `ValueSet.url` from the table number. That agreed with THO for
412 of 429 tables and put **0291, 0347, 0399 and 0834** at canonicals neither
THO nor UTG publishes. The user's ruling settled it: *a canonical URL is an
identifier; where one already exists it is the one to use, and any meaning it
appears to carry is coincidental.* The writer now takes THO's canonical where
there is one.

**Flagged every punctuation-only code**, 23 across 17 tables, scanning both the
chapter and THO's v2 code systems. Three groups: four genuine symbol codes
(`*`, `#`, `%`) with real definitions; eighteen ellipsis placeholders minted as
concepts; and one `??`. **Five tables carry the placeholder twice**, as `...`
and as `…`, with identical display text.

**Brought the V2 Management briefing current** for the 28 August meeting. It
still described the 21 August state.

### The findings worth carrying

**THO is not a recovery source for the truncated descriptions.** All 16 tables
have a ValueSet in THO, all 16 carry a description, and **15 are truncated at
exactly the same character** once whitespace and our own text policy are
normalised on both sides. The same clipped field fed both documents. **0227 is
the exception and the proof**: THO's continues 171 characters past the cut,
completing the very word the chapter breaks in the middle of — `may be acce`
becomes `may be accessed via` plus the PHIN VADS link.

**The punctuation codes are overwhelmingly THO's, not the chapter's.** Sixteen
of the 23 exist only in THO, and *every* duplicate `...`/`…` pair is THO-only.
The chapter has largely stopped publishing them and THO has gone on carrying
them — the exact drift this baseline exercise exists to correct.

**`CodeSystem.valueSet` means the value set containing the *entire* code
system**, so it must be absent where the value set leaves a code out. UTG omits
it on exactly two of its 416 code systems — 0291 and 0834 — and we were
emitting it on both. Now mirrored.

**Getting a canonical right has three consequences, not one.** The resource
`id` is the canonical's last segment; the output file must keep UTG's own name,
which is *not* derivable (three of the four are filed under the canonical and
0834 under its table number); and version inheritance keys off the file name,
so the parser reading `notAllCodes-0291` as a table number had been silently
defaulting those tables. 0347 was emitting 1.0.0 where UTG publishes 2.0.0.

### Why the specific shapes

**The mapping spec is authored and the counts are computed.** Either half alone
is useless: a hand-written document drifts, and a generated one cannot say that
something *should* be carried and is not.

**`usedDefaultVersion` is now reported per resource, not per table.** A table
can inherit a version for its CodeSystem and not for its ValueSet, and three
do — which is precisely how the `notAllCodes` cluster stayed hidden. The
per-table flag was reporting 16 tables including five where nothing was
written, and missing 0291 entirely. It is now 12 tables / 14 resources, and
after the canonical fix, 10 tables / 12 resources.

**Blockers stayed at two in the briefing**, per the D19 rule. Nothing found
this week meets the bar — generation proceeds without any of it. Padding the
blocker list is how a short meeting produces nothing.

**Blocker 1 now carries the errata-guidance test**, so V2 Management can give
the narrow answer (*may we treat editing-process defects as technical
corrections?*) instead of ruling on the whole reproduce-vs-correct principle in
the time available.

### Corrections taken during the session

- Framed the canonical question as "should we honour the URI the chapter
  prints". Wrong question — the chapter's copy of the identifier is wrong for
  14 tables. The user's rule needs nothing from the chapter at all.
- Stated the punctuation groups as "six genuine codes" and "eleven
  placeholders" from a source count rather than a code count. Four and
  eighteen.
- Claimed 25 unmapped fields in the document lede when the computed figure was
  24, and carried three other counts from a presence scan instead of a
  non-empty scan.
- `git add -A tooling/scripts` staged the two `dev/framework` scripts. Caught
  before committing, twice.

### Commits this session

`ea7da354` the field mapping, the truncation cross-check, 0954's
`notSelectable` note and version 1.0.0 · `e1bf2046` THO's canonicals and the
punctuation codes · `9b77181d` the briefing.

### Still uncommitted, untouched, and not mine

The same five files from the structural workstream. They belong to
`dev/framework`. Untouched across seven sessions now.

---

## 2026-08-25 — The XML writer, and the build questions answered

### Completed

**Built the XML writer**, which is what the whole workstream was for. A
serializer that reproduces UTG's house style and a generator that classifies
every table and emits only what the chapter clearly supports. 398 CodeSystems,
422 ValueSets, 63 new tests.

The classification came out right by two independent checks: the only new
CodeSystems are 0411 and 0460, matching a count reached a different way five
days earlier, and 328 of 406 ValueSets are byte-identical to UTG's own with no
tuning.

**Smoke-tested against a real IG Publisher build** and answered the question
open since D18. The canonical collision is a non-issue — with
`hl7.terminology.r5#7.3.0` loaded our resources win and render with our
content. What fired was `RESOURCE_CANONICAL_MISMATCH`, and my first fix was
`special-url`, which the user correctly rejected. **The right answer is to give
the IG THO's own canonical base**, exactly as `hl7.terminology` does; then the
resources are native to it and no special URLs are involved. Version
propagation is `apply-version`, and finding it surfaced that the base template
defaults **seven** `apply-*` parameters to true, silently overwriting
publisher, contact, copyright and work group as well.

**Took needs-decision from 21 to 14** across two rounds. The largest single
cause was tables printing a rendered page URL where a canonical belongs — and
every one of them also prints a correct OID, so one fallback resolved seven
tables. Filter-shaped logical definitions are now built rather than reported,
copying THO's pattern rather than inventing one: 1,423 of its 1,432 filtered
ValueSets use `concept is-a`, and all three subtrees Chapter 2C asks for
already exist there. 0227 resolved through `NamingSystem/MVX` once the user
confirmed THO has no CodeSystem for MVX and should not have one.

**Five new register items**, four of them found while answering the user's
questions rather than by looking for them.

### Corrections taken during the session

- Reported that a `special-url` parameter was the fix for the canonical
  mismatch. The user pushed back on using special URLs at all and was right;
  the IG's own canonical base was the real answer and is strictly better.
- My page-URL detector only matched `terminology.hl7.org`, so table 0962 was
  quietly composing over `http://hl7.org/fhir/codesystem-device-status.html`.
  Found only because the user asked whether the foreign systems had metadata
  records.
- Staged two files belonging to `dev/framework` while committing. Caught before
  the commit; they have now been left alone for six sessions.

### The findings worth remembering

**Sixteen ValueSet descriptions are truncated mid-word** between 242 and 252
characters. Found by reading one generated resource, not by a scan. It is a
length cap in the publication toolchain: Code System descriptions in the same
tables run past 500 characters and end in complete sentences, and the tables'
own metadata descriptions are complete. This is the only defect of the session
that reaches the emitted output.

**0560 and 0910 are the same case handled two opposite ways.** Identical in the
chapter — the `noObject` placeholder, no code system — and THO publishes a
complete five-concept CodeSystem plus ValueSet for one and nothing for the
other. So a code system was minted at an HL7 canonical for a table whose source
declares none, filled with content flagged as wrong elsewhere in the register.

**The errata guidance is a usable test**, and the user supplying it changed the
shape of the reproduce-vs-correct question. Its definition of a technical
correction — a change that makes the document say what the WG intended,
repairing content not made or inconsistently made during editing — separates
the editing-process defects from the substantive ones. The register now asks
the narrow question rather than the abstract one.

**A user instruction worth not losing:** do not back-fill `definition` from
`display`. The publisher warns about it corpus-wide; `definition` is optional
and the warning is accepted.

### Commits this session

`57e4ac47` the writer · `bf9f49a9` the smoke test · `50164f82` six tables
resolved, special-url and version propagation dropped · `55a4b8fa` 0227, five
register items, Batch A.

### Still uncommitted, untouched, and not mine

The same five files from the structural workstream, now dated across six
sessions. They belong to `dev/framework`.

---

## 2026-09-20 — One product: the report becomes two pages of the guide

Short session, ended for a flight. Three commits, no build.

### The reviewer overruled yesterday's URL decision, and was right

`935153b0` had reasoned carefully to the wrong answer: THO's page URL returns
200 directly while the canonical 302s to a version-pinned page, so the page URL
avoided a redirect hop. The reviewer's answer — the HL7 proxy redirects the
canonical to the rendered page, so the hop is free — makes the hop a
non-argument, and what is left is that the canonical is the identifier we
actually mean. Worth recording because the earlier reasoning was sound and
still reached the wrong place: it optimised the mechanism and never asked what
the link was *for*.

The rewrite proves each target against the THO snapshot before writing it,
rather than pattern-matching `CodeSystem-X.html` into a canonical. That is not
defensive dressing: the pattern would happily mint a plausible URL for a code
system THO does not publish, and nothing downstream would catch it.

### Asking a question turned up work nobody had counted

The reviewer asked what else was left. Answering it honestly meant checking the
tracker rather than quoting it — and the session-2 status column had never been
updated, so fourteen rows read `todo` for work that shipped in `6a896e44`.
Reconciling it surfaced **three items that were in no session's plan**: S2-15,
S2-16 and S2-20. S2-16, property-instance suppression, is real work.

The general lesson is the boring one: a status column that is written once and
never reconciled is worse than no status column, because it reads as current.

### The fold, and the choice not to keep three pages

Offered three shapes for `general-questions.md`; the reviewer took the most
invasive one — absorb it. That is the right call for "one product" and it is
also the one that risks mangling 371 lines of their own prose, so the lift was
done **programmatically**, splitting the file on its own headings and writing
the parts out as literals. Git reports the result as a rename of the page into
the module, which is the evidence that nothing was retyped.

One structural thing worth keeping: **the split between the two pages is by the
ACTION class the report already assigns.** The alternative — deciding
page-by-page what counts as an ask — would have been a second classification
that could drift from the first. As built, re-classing a group moves it, and an
action class with no page assignment stops the run rather than dropping the
group quietly. That last case is the one that would never have been noticed.

Rows became blocks rather than table rows, because the findings carry
paragraphs and nested evidence tables that a Markdown table cannot hold. The
standalone report gets away with a grid because it is a catalog; an agenda of
sixty items is a list.

### Two things that cost time and should not cost it again

**`grep -c $'\x00'` reports every line as a hit.** Bash cannot put a NUL in a
string, so the pattern is empty. It looked exactly like having reintroduced the
NUL-byte bug from session 1 — 653 and 11,490 of them. There were zero. Check
binary content in Python.

**`git add` of a path list is not the same as staging a directory.** Kept to
explicit paths throughout, per the standing note, and the three
structural-workstream files stayed untracked.

### Left dark

A build was started and killed a minute in at the reviewer's request, and the
publisher wipes `output/` on startup. The IG does not exist on disk right now.
Everything this session did to the page set — a deleted page, two new ones, a
changed navbar and a changed page registration — is therefore unverified, and
the first job next session is to build and check the four things the ACTIVE
section lists.

---

## 2026-09-19 — The plane review: presentation, then the rulings

A 40-item review written while travelling, triaged into four sessions and
tracked item by item in `v291-review/review-20260918-tracker.md`. Two sessions
landed. What is worth knowing that the commits do not say:

### Three defects found by going after something else

**The ugly characters in the table index were NUL bytes.** `PAGE_STYLE` is a
non-raw Python string, so the middle-dot escape `"\00b7"` was read as octal and
two U+0000 went into the page. That also explains why `table-index.html` was
the one page the publisher gave no `--heading-prefix`: the NULs broke it. Both
fixed by one backslash.

**Section numbering was broken on every page, not the two where it was
noticed.** The template numbers with CSS counters and `h2:before` prints only
`var(--heading-prefix)` with no counter, so every `h2` on a page rendered the
same digit. `tho-merge` looked fine only because its single `h3` picked up
`counter(sub-section)`. The template already emits the page title as `h2`, so
each page's own sections were colliding with it. Every page now starts at `h3`.

**Table 0821 had no ledger section at all** — `needs-decision` with no merge
observations, so it fell to a bare list at the foot of the page, along with 24
others, and the "open register item" jump list was quietly showing 57 of 73.
Found by an agent asked to give 0821 stronger flagging, which is the sort of
thing that only surfaces when someone tries to do the small task.

### The carve-out was not where the policy was

Removing the description carve-out looked like a one-file change to
`tho_versioning_policy.py`. It was not: `tho_merge.py` enforced it and never
imported the policy module, so the obvious change would have moved zero version
numbers while looking correct. The agent that had the policy file said so and
stopped rather than reaching outside its brief.

Kept the punctuation-only *information* while removing its version consequence.
Eleven artifacts now increment for a comma; a reader who wants to know that can
see it on the ledger row.

### 0292, and an argument with an accepted ADR

The reviewer ruled 0292 should be treated tentatively as a real table. Nothing
in the pipeline could express that: the register changes no output, and
ADR-0010's evidence gate is permanent and explicitly forbids keying an override
by table number.

ADR-0011 (**Proposed**) argues the prohibition does not reach this case. What is
asserted for 0292 is not a rule but a provisional judgement about one table
awaiting a named committee's answer — the table number is the actual scope of
the claim, not an impoverished stand-in for a rule, and writing it as a general
condition would imply a generality nobody has established. The general form was
tried: it fits three tables, of which one is a placeholder section and one is
already routed correctly, which is a table number wearing a disguise.

Two things stop it rotting: every override must name a register item that
exists, enforced by a test, and the un-ruled count is computed every run.

The writer agent implemented the classification and then found the artifact
still was not written — the chapter prints no Value Set block for a table it
calls domain-only, so `process()` refused. It stopped rather than opening the
gate. Scoped the fix to the override itself: an override authorises its own
write and nothing else does. Honouring a classification while refusing to write
makes the override ceremonial.

### One ruling that covered two different cases

"Keep the THO version" for the two descriptions where THO says more read as one
decision and was two. 0227's chapter text stops mid-word and THO's continues —
the chapter is incomplete. 0719's is a complete sentence to which THO *appended*
a note recording its own error — something the register itself says Chapter 2C
should not inherit. The reviewer confirmed: 0227 only.

Written as a condition rather than a table number — a prefix that stops
mid-sentence — which reaches exactly 0227 and deliberately not 0719. Measured:
exactly two descriptions in the chapter are a prefix of THO's, and the terminal
-punctuation test separates them. Recovering the words removes the difference,
so 0227 falls back to THO's 4.0.0.

### Agents correcting the brief

Worth recording as a pattern, because it happened five times and every
correction was right. The register agent found the deprecation-flag counts were
our output and not THO's (37/246 against the snapshot, and the exclusion of
`v2-0005` is exactly what makes "none of the 36" true); that 0227 is typed
`Imported`, not `External`; and that the 0005 question was posed wrongly, since
`ValueSet/v2-0005` does not draw on the retired code system at all. The
truncation sweep came back a clean negative — no cohort of truncated CodeSystem
descriptions exists, so the reviewer's "~21" was a misremembering of the 16
ValueSet ones. **Brief an agent with the evidence and ask it to spot-check, not
to trust.**


## 2026-09-18 — The per-table ledger, and what the OID question actually was

### Completed

**The per-table ledger** — item 4 and the last of the 2026-09-17 plan.
`tooling/scripts/render_table_ledger.py` → `table-ledger.md`, 449 sections,
registered in `vocabulary.xml` and linked from `index.md`. 16 tests.

The design question was what to list and what to count. Differences from THO
(~700) are listed individually because each is a decision somebody may want to
challenge; fills (7,575) are counted, because every one of them is the
*absence* of a change and nobody will read seven thousand rows. The column that
makes the page worth having is **Also affects**: each difference says how many
other tables the same class reaches, so a reader can tell "this table has a
typo" from "this is a policy nobody has ruled on yet".

`tho-merge.html` keeps the class view and the two pages now link to each other
rather than duplicating. Its per-item lists stayed — they are the consolidated
"needs a person" view, which the ledger scatters across 449 sections — but
every table number in them now links into the ledger.

### The OID question, which was asked as one question and was three

The reviewer asked whether the conflicting OIDs were for the *tables* or for
the code systems and value sets, and suspected a nuance. There was one.

**Chapter 2C carries three OIDs per table**, in three separate metadata blocks:
a Table OID in the `.12` arc (798 of 799 tables), a Code System OID in `.18`
(435), a Value Set OID in `.21` (438). Only the last two were known about.

1. **The comparison was sound.** THO uses the same two latter arcs for the same
   two resource types, so it is like for like. Recomputed independently of the
   merge code as a check: 395 of 396 code systems and 411 of 412 value sets
   agree, and the two known conflicts are the only two.
2. **The table OID is published nowhere** — verified directly, no authored
   resource contains a `.12.` OID. Not a decision: a V2 table becomes a code
   system *and* a value set, and neither of them *is* the table, so a
   one-to-one identifier meeting a one-to-two split lands nowhere by default.
   Registered as `esc-table-oid-unpublished`, question 9 on General questions.
   The argument that it matters is THO's own: its description of table 0227
   resolves the code system by the `.12.227` table OID.
3. **Neither conflict is a transcription error**, which the register implied.
   0001's chapter block is titled *Jurisdiction Gender Code System* and its OID
   resolves to nothing in THO. 0719's two OIDs are both live **v3** value set
   OIDs for *different* value sets, and THO's `v2-0719` shares one of them with
   THO's own `v3-InformationSensitivityPolicy` — which is exactly the error THO
   documents in that artifact's own description.

The reviewer's suggestion of **carrying both OIDs as identifiers** is recorded
as a third option rather than applied. It is mechanically available
(`identifier` is `0..*`) and defensible for 0001, where the two may be one code
system under two registrations. It is misleading for 0719, where the second OID
names a different artifact THO also publishes. **The ask went out per artifact
rather than as a blanket policy.**

### Three things found while checking, worth not rediscovering

- **The page's own arithmetic was wrong** — 449 sections against 799 tables and
  368 remaining, which sums to 817. 18 of the sections are `v2-NNNN` canonicals
  THO publishes that Chapter 2C has **no section for at all**. They belong on
  the page but not in the 799. They now have their own section and the counts
  read 431 + 368 = 799, with a test that holds the arithmetic.
- **`<small>` is rejected by the IG Publisher's HTML checker** and warns on
  every use. It was already doing this on `tho-merge.html` before this session.
  Both pages now use `<span class="tl-note">` with the class in the page's own
  `<style>` — the vocabulary IG uses the stock base template, so there is no
  shared stylesheet. Warnings 137 → 135.
- **Two factual errors in hand-written text.** `general-questions.md` gave
  0719's OIDs in the `.21` arc when they are `.1.11`; the register claimed 412
  of 413 value sets agree when it is 411 of 412. Both are the hazard of
  hand-authored numbers next to computed ones — the register text now states
  its basis so the figure can be rechecked.

### State

Branch `dev/v291-vocabulary-ig`, commit `e5b31e9a`. 403 tests pass. Build is
exit 0, 17m53s, **0 broken links**, 449 sections rendered; errors 3,478 (the
settled terminology-server baseline, unchanged), warnings 135.

### Next

The 2026-09-17 plan is complete, so nothing is half-finished. Rockville is the
week of 2026-09-21 — reading the 34-item register and the 9 General questions
end to end, as a committee member would, is probably what is worth doing next.

## 2026-09-17 — The merge with THO, versions computed from the policy, and table 0560

### Completed

**This guide no longer deletes THO's content.** Publishing at THO's canonicals
means publishing *that artifact*, so everything our output left out was being
removed from the thing the URL names. The merge is now additive: where THO has
content and Chapter 2C has no opinion, THO's survives; where both have
something and they differ, the chapter wins and the disagreement is recorded.
7,575 fills — 4,855 concept definitions, 1,276 comments-as-published, 1,061
translations, 211 codes, 122 usage notes, 40 deprecation markers.

The user's ruling widened the original plan: *"We should retain everything that
THO carries. If both carry something and there is a discrepancy, we need to
call that out. We also need to call out situations where there are either codes
that THO has but Ch2C doesn't or vice versa."* So the stance is not a list of
three elements — it is every kind of content THO holds, with four kinds of
observation recorded per instance (fill, discrepancy, addition, omission).

**Version numbers are computed, not inherited.** The TSMG element tables are
transcribed into `tho_versioning_policy.py` and the version is re-derived every
run by comparing the merged artifact against THO's. **742 of 822 artifacts now
keep the version THO already published**, against 383 of 396 code systems that
would have had to increment before. The two problems were one problem: most of
the bumps were the cost of the deletions.

Transcribed rather than parsed because the PDFs are Confluence exports that are
not checked in — a parser would only work on one machine. Reading them needs
`pypdf`'s `extraction_mode="layout"`, or the four columns collapse and there is
no telling which one each `x` sits in.

**Table 0560 is published as the chapter publishes it** (ADR-0010). The chapter
gives it a `noObject` code system block — and underneath it, five codes, the
value set's OID, and a `all codes` definition; and THO already publishes both
artifacts with those same five codes at an OID in the v2 arc. Four signals
agree and only the marker disagrees. The rule is written on that evidence
rather than on the table number: the placeholder is overridden only when the
chapter lists codes, THO publishes a code system at the table's own canonical,
and the chapter declares a value set. 0560 is the only table that qualifies;
0910 has the same marker, no codes and no THO code system, and is untouched.

**Two ADRs**, kept separate at the user's earlier choice: **ADR-0009** for the
additive stance and the computed versions, **ADR-0010** for 0560.

**A General questions page** (`general-questions.html`), hand-written, carrying
the judgement calls with what rides on each. Four for TSMG, four for V2
Management. This is where the user asked concept ordering and the punctuation
question to live.

### Three judgement calls, and what the user decided

- **Whitespace is not a difference** — confirmed. 358 of 396 descriptions
  differed from THO only in line wrapping.
- **Concept order is not a change** — the user agreed, and asked that it be
  noted and asked about rather than assumed. It is question 1 on the new page;
  32 tables ride on it.
- **A punctuation-only description difference does not increment, but stays
  traceable, and the grammar gets fixed.** Implemented as `is_editorial()`:
  same words in the same order means only punctuation moved. Chapter 2C's text
  is the better one in all 12 cases (ours has the comma in `e.g.,`; ours has
  `code system.` against THO's `code system .`), so publishing the chapter's is
  the grammar fix.

That last one needed splitting, which the original 14 "waivable" items hid: 12
are punctuation and 2 are not. `ValueSet/v2-0227`'s THO description carries a
PHIN VADS source URL ours drops, and `ValueSet/v2-0719`'s ends *"this resource
was created in THO in error due to an oversight in the import processing."*
Those two still increment and are listed for a decision.

### Where `N` comes from

Asked directly, and worth recording because the answer is "nowhere useful".
Chapter 2C's own Status Codes legend defines `N` as **"new in this release"**
and `B` as "backwards-compatible use only". The property is FHIR's `status`
(`http://hl7.org/fhir/concept-properties#status`), whose definition names
active, experimental, deprecated and retired as the typical values. `N` and `B`
are in no code system, no value set and no property definition; across all of
THO they appear only in v2 tables (210 `N`, 6 `B`).

`N` is worse than undefined because it decays — nothing updates "this release"
afterwards — which is exactly why **205 of the 261 status disagreements** are
THO still saying `N` where the 2.9.1 chapter says nothing and we write `active`.

### Two bugs found by looking at the output rather than the tests

- **266 phantom additions.** The merge guarded on `ours is not None` where a
  chapter row carries `""` for an unfilled column, so 266 empty strings were
  reported as content this guide contributes. Both sides now test with
  `is_absent`. No version numbers were affected — those are computed from
  values, which never changed — but the report and the page were wrong.
- **THO placeholders were being copied in.** All five of table 0560's concepts
  are defined in THO as the literal string `"no definition"`, and the merge was
  publishing it as a definition. A fill now requires THO's value to be real
  content. `None` was briefly caught by the same net and had to be taken back
  out: seven THO concepts have the display `None` and the definition `None`,
  where None is the answer.

### The build

The first verification build came back with **3,479 errors against the previous
216**, which needed running down rather than shipping. Every one of the new
ones is `designation.language`: FHIR binds it to `all-languages`, which includes
`urn:ietf:bcp:47`, which no package defines, so the validator asks
`tx.fhir.org/r5` — and that answers with a cache error on every request. Three
errors per designation, 1,061 designations.

The suppression file did not work on the first try, and that is worth
recording: the publisher read **every line of it, comments included**, as a
pattern, and `%regex%` — which I had assumed was the syntax — is not supported
at all. qa.html prints each pattern with a use count, which is how the failure
became visible: 35 entries, every one at "(0 uses)". Nothing unintended was
suppressed, but nothing intended was either. The real format is in
`PublisherIGLoader` and `SuppressedMessageInformation` inside the publisher
jar: a `== Suppressed Messages ==` header, `#` lines as reasons, and `%` as the
wildcard. The file now matches that and **is still unverified** — the next
build settles it.

Dropping the designations instead would have meant deleting the content the
merge exists to keep, so suppression is the only route while the terminology
server is down.

### Non-obvious context for next time

- **`stage_vocab_ig.py` self-checks the resource counts quoted on `index.md`.**
  It caught 398/422 going stale at 399/423 when 0560 arrived. Believe it.
- **`build_code_system` and `build_value_set` are now thin wrappers.** The work
  is in `plan_*` (settle every value, merge, compute the version) and
  `render_*` (build the XML once). Merging on a node tree would have been
  unreadable, and the split is what let the existing 290 tests keep passing
  untouched — the builders still work with no THO snapshot on disk, which is
  the path every one of those tests takes.
- **`--no-tho-merge`** writes what Chapter 2C says and nothing else, if the
  chapter-only output is ever needed for comparison.
- The fill report is 1.8 MB and rewritten every run. That is in line with what
  `v291-extracted/` already carries, and it is the thing the per-table ledger
  will read.

## 2026-09-16 → 2026-09-17 — A table index, and what comparing against THO actually found

### Completed

**The guide has a table index.** One row per Chapter 2C table, keyed by table
number, resolving each to the artifacts that represent it — in this guide, in
THO, or nowhere. Published as `table-index.html`, linked from the home page,
generated by `tooling/scripts/generate_table_index.py` with 40 tests.

The link rule the user specified: visible text is always the THO canonical
because that is the identifier, but the link resolves **into this guide** where
we author the artifact, falling through to THO only where we do not. A marker
says which. That is right for a review draft — a reviewer clicking a canonical
should land on the thing under review.

**The comparison against `tho-r5/` is the real output of the session.** 383 of
396 code systems differ from THO; only 13 are byte-equivalent. 388 of 413 value
sets *are* byte-equivalent, because 408 of 422 have a bare "all codes" include
and have nothing to diverge on. The user predicted that asymmetry before it was
measured.

**Five register items**, all found by putting the two corpora side by side
rather than by inspection: four THO value sets that cannot expand, 35
`vocab-domain` values that resolve to nothing, the `SiteAdminstered`
misspelling, 0133's three mutually contradictory self-descriptions, and two OID
conflicts. Register is at 29.

**Concept domain codes lost their spaces.** Four had them; squishing fixed 0180
for free, since `Masterfile Action Code` squishes to a code THO already
publishes.

### The finding that changes the plan

**4,855 concept definitions exist in THO and are absent from our output.** Not
missing codes — missing *definitions*, across 382 code systems. It follows from
the settled rule that `definition` is never back-filled from `display`, which is
correct about inventing definitions and has the unintended consequence of
stripping text THO already wrote, at THO's own canonical.

The user's response was to take an **additive stance** pending a definitive
answer at Rockville: the point of this work is to *add* Chapter 2C's information
to THO, and that does not require removing anything. A computable record of
every fill is wanted; a human-readable description of each *class* of fill is
enough, because enumerating 4,855 is not useful to anyone.

### Corrections taken during the session

Five, three of which would have shipped something wrong:

- **Reported that the corpus policy was "inherit THO's version unchanged" and
  argued `conceptdomains` should drop to 3.0.0 to match.** The facts were right
  and the conclusion inverted: under UTG policy those 383 artifacts are all
  *wrong* and `conceptdomains` is the only one right. Compounded by a script bug
  — an ElementTree element with no children is falsy, so `(elem or {}).get()`
  returned `None` for every version and reported "0 match THO".
- **Claimed `AdministratableDrugForm` was an undocumented duplicate.** It is a
  deliberate CDA R2 backwards-compatibility synonym, carries `synonymCode` and
  `openIssue` properties, and is `source: cda` — out of scope entirely. The
  error was truncating both definitions to 90 characters, seeing them match, and
  calling them identical; the misspelled one has an extra paragraph explaining
  itself.
- **Rendered invented canonicals as fact.** Constructed `CodeSystem/v2-0010` as
  a lookup key so the THO check had something to test, then printed it in the
  cell as though it described an artifact. The user caught it.
- **Killed a shell wrapper instead of a JVM**, so two publishers wrote the same
  output directory concurrently. Neither would have announced the collision.
- **Stamped `new in 4.0.0` on 204 rows**, asserting a version THO has never
  issued. Removed; rows now say only whether a concept is in THO.

Also reported "37 of 624 `vocab-domain` values are missing" as though those rows
were in the index. They are not — all 35 remaining are among 39 tables Chapter
2C no longer carries, so no row of the guide is affected.

### Not done

None of the agreed plan. The additive merge, the computed version bumps, 0560,
the per-table ledger and the two ADRs are all next session's work.

## 2026-09-29 — Session 7: the briefing's own claims, checked

### Completed

**Committed session 6's uncommitted briefing work as `4e81c91d` — after
checking it.** An interrupted session left a substantial diff in the tree. The
reviewer asked for it to be reviewed and committed; reviewing it turned out to
be the point.

**Its central claim holds, and was verified rather than trusted.** The guide
was never choosing between competing concept domain definitions by document
order — all five multiply-declared domains publish THO's definition, checked
against the published `conceptdomains` resource rather than the report about
it. The V2 Management item genuinely drops from a ruling to a confirmation,
and the blocking count from two to one.

**Two claims in it were wrong.**

The first was an overstatement: *"there is no case anywhere in the corpus of a
domain declared by several tables with no THO definition to fall back on"*.
There are 20. The claim the argument needs is narrower — every domain whose
tables describe it **differently** has a THO definition — and that one is
true. In all 20 the tables agree with each other, so nothing is being chosen.
The page now gives both numbers, because the absolute version invites an
objection it cannot survive, in front of a committee.

The second was a misclassification, and it was a **pipeline defect rather
than a prose defect**. `Confidentiality` was listed as a substantive
disagreement with THO; the two texts are word-for-word identical and differ by
THO's `*Usage Note:*` emphasis and a trailing full stop.
`generate_concept_domains.py` was comparing definitions without the
punctuation carve-out the THO merge applies everywhere else, so a formatting
difference read as the two bodies disagreeing about what a domain means. It
now uses `tho_merge.is_editorial`, the project's existing canonical test, and
reports such cases as `definition_differs_from_tho_editorially`. Four
substantive disagreements, not five — and now computed correctly wherever the
number appears, rather than corrected in one document.

Fixing it in the pipeline rather than the prose was the whole point: the same
number appears in the briefing, the review report and the divergences JSON,
and patching the sentence would have left the other two wrong.

### Also

- **`question_link()` verified.** Session 6 built it to stop briefing links
  dying when a question moves page on being answered. It works: the answered
  reordering question resolves to `evidence.html`, the open ones to
  `open-items.html`. All 67 briefing→IG links resolve against the built IG.
- One incidental catch: the new review-page entry first got the action value
  `"note"`, which is not in `ACTION_ORDER` and would have raised `KeyError` at
  render time. It is `"informational"`.
- **Two stale items were cleared from the handoff, both my error.** It was
  still asking what to do with the versioning-policy PDFs — already decided and
  already executed, on the orphan branch `reference/policy-snapshots`
  (`bd2f96b7`, 20 September), which shares no history with anything and cannot
  be merged by accident. And it carried "the V2 Management meeting of
  2026-08-28 is still unrecorded" across six handoffs; searching both JOURNAL
  files found **no record of what those minutes were ever wanted for** — no
  register item cites them and no decision waits on them. It was surviving on
  momentum. Dropped.

**The general lesson, now five instances across two sessions:** a number in a
briefing is a claim about the build, and the build can be asked. Absolute
claims — "there is no case where…" — are the dangerous ones.

### State

Branch `dev/v291-vocabulary-ig`, commit `4e81c91d`. **562 tests pass.** Working
tree clean apart from the five `dev/framework` files. No build was run this
session — nothing touched the resources, only the reports and briefings that
describe them.

### Next

**Capture the 2026-09-23 V2 Management meeting.** It has happened, the briefing
was prepared for it, and nothing from it is recorded. That is the largest
un-captured thing in the project.

---

## 2026-10-14 — Session 8: ten rulings, and a finding of ours that was wrong

Four commits, no build. The reviewer answered ten questions across two V2
Management calls, writing them into `docs/issue_resolutions.md` as prose, and
asked to batch the rebuild until the rulings stop arriving. The last of the
ten withdrew a finding of ours rather than settling anything in the chapter.

### What the rulings changed

Five tables stopped being published as they were. **0567, 0568 and 0078 are
withheld**; **0411** dropped to concept-domain-only, taking its CodeSystem and
ValueSet with it; **0350 and 0351** went the other way and are now published
where the guide previously wrote nothing. **0010 and 0188** were withdrawn
outright, which changed nothing here — both already routed `nothing-to-write`
— but creates binding-removal work in the structural workstream. **0133** got
a bolded discontinuation warning. **0005** was settled as needing nothing.

The 0567/0568 one is the pattern worth remembering: *"this IG will simply not
do anything with these VS"* sounded like a no-op and was not. The guide was
publishing both at 4.0.0 against THO's 3.0.0 — an increment earned honestly,
by adding display text to codes THO leaves bare — so it was minting new
versions of two artifacts a committee had just said to leave alone, and would
have gone on doing it every run.

### Three mechanisms, and why not two

ADR-0013 added `RULED_SUPPRESSIONS` and this session added
`RULED_RECLASSIFICATIONS`, neither of which could fold into ADR-0011's
tentative overrides. That table is for deviations *awaiting* a ruling; its
entries must name an **open** register item and their count is published as
the guide's un-ruled-deviation debt. Filing a settled ruling there would break
the invariant and inflate a debt figure with something that is not debt. So
the two new tables carry the mirror invariant — their items must be
**answered** — and a test checks all three are disjoint.

Suppression and reclassification then split from each other for a different
reason: **a suppression removes output and needs only a table number, while a
reclassification adds output** and so must say what to publish and over which
code system. That cannot be read from the chapter, because the chapter being
wrong is the premise.

### One ruling's premise did not hold, and one of mine did not either

**0567/0568** said *"the CS in THO have already been retired."* There are no
CodeSystems for 0567, 0568, 0929 or 0930 at all — only four ValueSets, all
active, all composing from UCUM directly. Shown this, the reviewer confirmed
the slip. The ruling's substance was unaffected.

**0350/0351 is the one worth reading.** The ruling said the value set CLDs
needed repointing at the appropriate external code system. I reported back
that there was no such code system to point at: THO publishes no
`CodeSystem/v2-0350` or `v2-0351`, yet its NamingSystems map the NUBC OIDs to
exactly those canonicals. I published the tables composing over what I
believed was a dangling pointer, flagged them as unable to expand, and wired
a warning into every run.

**That was wrong.** The reviewer pointed at THO's
[external code systems page](https://terminology.hl7.org/en/external_code_systems.html):
`http://terminology.hl7.org/CodeSystem/v2-0350` and `.../v2-0351` are the
**HL7-endorsed URIs for the two NUBC code systems**, listed there with dashes
in both the Fragment and Complete Code System columns. THO mints a canonical
under its own hostname for a code system whose content belongs elsewhere,
registers it as a NamingSystem with `responsible: NUBC`, and publishes no
content. The CLDs were already correct. The classification half of the ruling
stands on its own evidence — `v2-tables` types both tables `Externally
defined` — so the tables are published, unchanged from THO, and complete.

**And the error was older than this session.** `esc-tho-dangling-value-sets`
had claimed four unexpandable THO value sets since the merge was first run.
All four are NUBC systems of exactly this kind. The finding is now withdrawn
rather than deleted, carrying why it was wrong, because it was circulated and
because anybody re-deriving it would make the same mistake: the comparison
asked whether a `CodeSystem-*.json` existed at the compose target, which is
the right test for an HL7-owned code system and the wrong one for an
externally-owned system under an HL7-endorsed URI. Re-tested correctly,
**one** unresolvable target exists across every v2 value set THO publishes —
the already-known `v2-0962` → `http://hl7.org/fhir/device-status`.

The loop is the part to remember. A wrong finding in the register became the
premise of a ruling, which came back as an instruction to fix something that
was not broken. **The register is evidence to whoever reads it**, so a bad
finding does not stay contained.

### The blanket ask is gone

`esc-retain-known-errors` asked V2 Management for one rule covering every
defect in the chapter. The answer was that no single rule applies — per class,
sometimes per instance, with individual issues reviewed. That makes the ask
unusable and the defects no less real, so `render_defect_review.py` replaces
it: 34 open findings in 6 classes, ordered cheapest-answer-first, each
carrying what the chapter says, what THO says, **what the guide publishes
today read from the build report**, and the decision needed.

The item stays **open and unresolved**. A `resolution` would claim an answer
nobody gave, and the mechanism should not be used to record "they declined to
generalise."

### Splitting, not closing

Seven of the ten answered items were split out of a larger finding, because a
committee names two tables of a four-table item. The invariants force this:
both new mechanisms refuse a register item with no `resolution`, which is what
a part-answered parent still looks like. The register grew from 38 items to 44
while going from 1 answered to 10 — growth is the expected shape here.

Where a ruling bears on its former siblings, that is said in both directions.
0411 leaving `esc-0460-user-defined-mint` makes **0460 the only minted
canonical in the corpus** — a sharper question, not a smaller one.

### Six drifted numbers, four of them uncovered

`7,580` THO-only values is 7,588 and `731 of 817` is 733 of 819, both caught
by existing tests. `824 artifacts generated` and `8 classes of chapter defect`
were found by reading the metrics strip *after* the covered ones failed, and
two index.md counts by the staging self-check. **Every number on that strip is
now under a test**, including the blocking-question count — which the page had
already contradicted, saying one while listing two blockers, the second
downgraded in its own prose without the number following.

### Two latent bugs that only surfaced now

**The ledger listed answered items as "Open issues."** Latent because the only
previously answered item was scoped to "32 tables", which matches no table
number and so never reached a table section. This session's rulings were the
first with real numbers. Answered items now render under their own heading
with the ruling attached.

**`vs-v2-0962.xml` is an orphan** — tracked, staged and published, for a table
that became `needs-decision` and whose file nothing prunes. Pre-existing and
unrelated to any ruling; confirmed by re-running the writer on a clean tree.
Left in place: the writer now reports any file a full run did not write rather
than deleting it, because `--table` runs cannot know what is stale.

### An invented question, struck

The handoff had carried "is `Evidence` the right navbar name, and does the
evidence page want splitting?" as a reviewer question from session 5 for three
sessions. `git log -S` puts its first appearance in session 6's handoff. There
is no session 5 entry containing it and no tracker row. An agent invented it,
labelled it a reviewer question, and three handoffs copied it forward. The
reviewer's response: nobody human ever raised it.

Same failure as session 7's "no case in the corpus" — a confident unverifiable
claim propagating. The difference is that one was about the build and could be
computed; this one was about a person, and the check was `git log -S`.

### Also

- `conceptdomains-divergences.json`'s `generated` date is gone. Nothing read
  it; it made the file differ across a day boundary with no content change.
  Verified byte-identical across two runs, so `--from` is trustworthy now.
- Answered the reviewer's question about IG Publisher and retired resources by
  searching the publisher's rendering phrases: there is
  `CODESYSTEM_DEPRECATED` for concepts and `RES_REND_RET` for a resource, but
  no banner. Status renders as one metadata row. Hence the markdown approach
  for 0133.
- Suppressing 0411 shifted concept element ids in `cs-v2-0460.xml` by two.
  Ids come from one counter allocated in table order. Benign, verified, and
  alarming in a diff.
- THO 7.4.0 was released; staying on 7.3.0 on the reviewer's judgement that no
  v2 content changed.

### Not done

No build. 587 tests pass and the preprocessing chain runs clean apart from the
two expected warnings, but **the IG on disk is from 2026-09-23** and predates
every ruling in this session.

---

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

---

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

---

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
