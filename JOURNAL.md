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

## ACTIVE — 2026-12-08 (session 18 done: v2-tables pushed in UP-904; next is extensions)

### Where things are

- **Everything is pushed (2026-12-08):** v2ig `dev/v291-vocabulary-ig`,
  v2vocabIG `main` at `36cedef`, UTG UP-904 at `3b7cf4b1e` (author Michael
  Faughn; identity set repo-locally in `/workspace/UTG`). **The container can
  push to gitlab.hl7.org.** No merge request opened for UP-904 yet.
- **Baseline is THO 7.5.0.** `tho-r5/` is `hl7.terminology.r5#7.5.0`.
  `write_utg_xml` reads UTG at the pinned commit `828b71365` (UP-904's base),
  exported to `.cache/utg-baseline/<sha>/`; never the working tree. Keep the
  pin: UP-904's HEAD now holds our own output.
- After any rebuild: `sync_utg_branch.py --check`, then the sync, then commit
  on UP-904 (the user has authorized pushes there for this work, but ask
  before each push). `/workspace/UTG/JOURNAL.md` is the user's file; leave it.
- Tests: 696 pass, 1 skip.

### The first move: design the v2-tables extensions

The user wants v2-tables' information (table OID, type, steward, binding
realm, where-used, CLD, concept domain, versions introduced, comment) carried
on each table's own resources, as **new** extensions: THO's whitelist of
allowed extensions has nothing that fits (user, 2026-12-08). Then
`v2-tables` can be retired (long-term proposal, user to decide).

Start by asking the user two open questions:
1. **ValueSet, CodeSystem or both?** The user's first guess is ValueSet.
   For: every table with content has a VS, but 24 tables have no CS of ours
   (their codes are SNOMED, LOINC etc., which we can't extend), and most
   facts describe the table, not the codes. CS identity (url, OID) is
   already native.
2. **Where do the 354 concept-domain-only tables' facts go?** They have no
   VS or CS. Options: properties on their `conceptdomains` concept, or keep
   `v2-tables` for those rows.

Then: list the fields, propose an extension shape (one complex extension
with sub-extensions vs. one per field), and present options with a
recommendation; the user makes the call.

### Also open

- For Marc Duteau (UTG technical curator; handles Provenance, `utg.xml`,
  `Changes.xml`): why 0350, 0351, 0456 and 0895 are in `v2-Rendering` but not
  `v2-Publishing`; and the v2-tables `date` (left at 2025-02-24) and its stale
  description ("URIs do not resolve").
- The IG Publisher has not been run on UTG with UP-904; THO's CI may raise
  warnings needing `ignoreWarnings.txt` entries.
- `render_field_mapping.py` still reads the UTG working tree (not in the
  build chain; unchanged).

### Standing reminder: ASK EVERY SESSION

1. **Name uniqueness (J26): settled, stop asking.** User, 2026-12-04: names
   must be unique, at least among resources of the same type, even though
   THO's XSLT doesn't enforce it, because FSH can reference resources by
   name and duplicates are potentially bad.
2. **Don't bring up** the 0567, 0568, 0725 and notAllCodes-0399 rulings again
   until this IG is done (user, 2026-12-04: they are correct).

### Deferred to future Jira tickets (NOT blockers, user 2026-12-04)

A known problem doesn't block this IG. Leave it as it is and record it as
a Jira item for later. None of these items gate finishing the IG:

- J28 v2-4000: already decided. 0465 is retitled and v2-4000 is left alone.
  The email reply only affects the future ticket.
- J1 truncated VS descriptions: stay exactly as they are.
- J2, J6, J24 (TSMG: OIDs, PHIN VADS homes): deferred.
- J26 name uniqueness: settled, see above.

### Decisions still with the user

E2 (stale V2 Management briefing; its counts were updated on 12-04 to keep
its tests passing), E4 (upstream reports), E6 (structural workstream's
untracked files). Also: Jira grouping when filing; OK to read Jira
createmeta. `docs/Franks_HL7v2_vocabulary_changes_20250806.xlsx` appeared
untracked on 12-04 and is not ours; don't stage it.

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
- The build now needs `/workspace/UTG` present (for the pinned baseline export).

### Where the corpus is

| | |
|---|---|
| CodeSystems / ValueSets (IG) | 398 / 425, + conceptdomains 4.0.0, + 2 imported |
| Routes | 397 CS+VS, 354 domain only, 24 VS only, 17 withheld, 3 superseded, 1 retired (0133), 2 nothing |
| Jira items | J1-J37 (J36: fix VS 0005; J37: table numbers in conceptdomains displays) |

### Build

```
python3 tooling/scripts/build_vocab_ig.py            # ~30 s; reads the pinned UTG baseline
python3 tooling/scripts/sync_vocab_ig_repo.py --skip-build
python3 tooling/scripts/sync_utg_branch.py [--check]
```

## Session History

## Session Handoff — 2026-12-08 18:40 (Session 18: v2-tables written, UP-904 pushed)

### Completed This Session
- **`write_v2_tables.py`** (+ `test_write_v2_tables.py`, a build-chain step
  after `write_utg_xml`) rewrites THO's `CodeSystem/v2-tables` 7.0.0 → 8.0.0
  from the THO 7.5.0 snapshot. Every field rule is in its docstring and in
  register item `esc-v2tables-utg-rewrite`. 632 rows (4 added: 0820, 0823,
  0955, 0958). `sync_utg_branch.py` copies it to `v2/v2-tables.xml`.
  Commit `1ec348e6`.
- **Pinned UTG baseline** for `write_utg_xml` (`UTG_BASELINE_COMMIT`), same
  commit. Jira J37 added (table numbers in conceptdomains displays); J26 now
  states the name-uniqueness policy.
- **UTG UP-904 committed and pushed**: `3b7cf4b1e`, 829 files (811 updated,
  9 new VS, 0133 pair and 0952/0959 VS moved to `retired/`, manifests,
  conceptdomains, v2-tables). v2vocabIG `36cedef` (synced pages). Journal
  commits `6aa84d66`, `6005b679`. All pushed.

### Current State
- Branch: `dev/v291-vocabulary-ig`, in sync with origin.
- Left uncommitted on purpose: untracked files that are not this
  workstream's (Frank's xlsx, the structural workstream's render scripts and
  HTML reports; decision E6).
- Verification: 696 tests pass, 1 skip (`pytest tooling/scripts`). A plain
  `build_vocab_ig.py` run, with synced output sitting in UTG's working tree,
  reproduced the committed resources byte for byte (`git status` showed no
  changes under `v291-fhir/utg`). All 829 changed UTG files parse as XML.
  The IG Publisher was NOT run (neither vocab IG nor UTG).

### Next Steps
1. Ask the user the two extension questions in ACTIVE ("The first move"),
   then propose extension designs.

### Open Questions / Blockers
- No blockers. Open: extension placement; where concept-domain-only tables'
  facts go; Marc's manifest question; v2-tables `date`.

### Things Worth Not Rediscovering
- **The publisher will not show a URL as link text.** In the R5
  `CodeSystemRenderer`, a concept property of type `string` holding an
  absolute URL is linked, but if the publisher knows the resource the link
  text is its title. Checked in the source on GitHub (hapifhir
  org.hl7.fhir.core, `CodeSystemRenderer.java`), not in a build. Type `code`
  renders plain text. The user chose plain URLs.
- **Reading the UTG working tree is circular.** The sync writes our output
  there; a rebuild then crashed on the moved 0133 files, and a fallback
  showed drift (0133 reported "unchanged"; a new 0201 concept id 55006 →
  55044). A `git archive` export of the pinned commit reproduced the outputs
  exactly. Hence the pin.
- **Chapter 2C's domain name can be a different domain:** for 0003 the
  chapter says `Event`, but THO's `EventType` is the "Event Type (0003)"
  domain. THO's value wins when it resolves.
- **Some IG value set titles are bare names** (`InformationSensitivityPolicy`
  for 0719, `hl7VS-deviceType` for 0657), so those rows keep THO's display.
- **User rulings this session:** 0458 is externally defined, Chapter 2C's
  "User" is wrong. v2-cld: 0=no expansion, 1=all codes, 2=enumerated, 3=V3 VS
  definition, 4=unique intensional, 5=non-HL7 VS definition, 6=FHIR VS
  definition. Steward PH = `pher`. vocab-domain values outside conceptdomains
  are fine (the property is a string). 0823 CLD is 2 (enumerated, even though
  the codes are external).
- Python here is 3.11.2: `tarfile` has no `filter=`, so the baseline export
  pipes `git archive` into system `tar`.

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
