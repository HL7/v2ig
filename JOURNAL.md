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

## ACTIVE — 2026-12-10 (session 19 done: table-metadata extensions and 0012 retirement pushed in UP-904)

### Where things are

- **Pushed (2026-12-10):** v2ig `dev/v291-vocabulary-ig` at `eb8b4296`; UTG
  UP-904 at `fe7d3583b` (three commits on the branch now: `3b7cf4b1e`,
  `375e9e745`, `fe7d3583b`). No merge request opened for UP-904 yet.
- **v2vocabIG `main`:** `5a55c82` is committed but NOT pushed (the project
  lead said not to push the IG or trigger auto-IG yet). The latest sync
  (3 pages: deferred-jira-items, evidence, table-ledger) is NOT committed
  either. Commit and push both together when the project lead says so.
- **Baseline is THO 7.5.0.** `write_utg_xml` reads UTG at the pinned commit
  `828b71365`, exported to `.cache/utg-baseline/<sha>/`; never the working
  tree.
- After any rebuild: `sync_utg_branch.py --check`, then the sync, then
  commit on UP-904. Ask before each push. `/workspace/UTG/JOURNAL.md` is the
  user's file; leave it untracked.
- Tests: 724 pass, 1 skip (`pytest tooling/scripts`, ~2 min).

### The first move

Ask the project lead what they want next. Candidates:
1. **Push v2vocabIG** (and so run auto-IG) once they say the tranche is
   complete.
2. ~~Jess/Marc on the extensions~~: **TSMG formally accepted** the six
   extensions and two vocabularies for THO (2026-12-11; recorded in register
   item `esc-table-metadata-extensions`).
3. **Review of the table-type and binding-realm definitions** in
   `write_table_extensions.py` (`TABLE_TYPE`, `BINDING_REALM`). Deliberately
   left open by the project lead. The binding-realm definitions are my own
   reading of the words; Chapter 2C's introduction, which defines both, is
   not in any local repo.
4. **User-defined tables vs example bindings** (0657 question). Review aid:
   `v291-extracted/user-defined-table-bindings.md`. The project lead leans
   towards calling 0657 HL7-defined with an example binding; nothing changed
   yet, and 0657 is untouched by this IG anyway (J29).
5. Open the merge request for UP-904.

### Also open

- For Marc Duteau (UTG technical curator): why 0350, 0351, 0456 and 0895
  are in `v2-Rendering` but not `v2-Publishing`; the v2-tables `date`
  (2025-02-24) and stale description. Note that tables 0350, 0351, 0456 and
  0895 lost their external CodeSystem records in UTG commit `d18d8d1fb4`
  (2025-10-31); the THO proxy now redirects those canonicals to the 6.5.0
  pages (the project lead is filing that behaviour as a ticket).
- The IG Publisher / FHIR validator has never been run on the new extension
  definitions (no Java in the container). Offered, not done.
- `render_field_mapping.py` still reads the UTG working tree (not in the
  build chain).

### Standing reminders

1. **Name uniqueness (J26): settled, stop asking.**
2. **Don't bring up** the 0567, 0568, 0725 and notAllCodes-0399 rulings
   again until this IG is done.
3. **Known problems are not blockers:** record them as Jira items in
   `future_jira_tickets.py` (now J1-J42; rendered to the IG page "Deferred
   to Jira" and to `vocabulary-future-corrections.md` by
   `render_future_jira_tickets.py`, which is a build step). Write each item
   so a reader can reconstruct the whole issue without this project's
   history (project lead, 2026-12-09).

### Decisions still with the user

E2 (stale V2 Management briefing), E4 (upstream reports), E6 (structural
workstream's untracked files: Frank's xlsx, the render scripts and HTML
reports; don't stage them). Jira grouping when filing.

### The stance, and things that will bite

Unchanged from sessions 16-18: THO content, not Chapter 2C as a document;
never drop THO content; deprecated is not inactive; record every decision
as a register item; UTG XML writes non-ASCII and CR/LF/tab as hex
references; retired resources live only under `retired/`. New this session:
- `write_table_extensions.py` (after `write_v2_tables`) **rewrites the
  generated ValueSet files in place**, adding the extensions. It strips its
  own extensions first, so re-running is safe. It must run before staging.
- Tables outside Chapter 2C that UP-904 retires are listed once, in
  `write_v2_tables.OUTSIDE_CHAPTER_RETIREMENTS` (0012 only). That marks the
  v2-tables row retired; `write_table_extensions` writes the retired UTG
  files to `v291-fhir/utg-only/`. Adding 0033 later is one line (but J35
  is its Jira item today).
- `v291-fhir/extensions/`, `v291-fhir/utg-only/` and
  `v291-fhir/table-extensions-report.json` are gitignored like
  `v2-tables.xml`; the build regenerates them and the UTG copies are the
  deliverable.

### Where the corpus is

| | |
|---|---|
| CodeSystems / ValueSets (IG) | 398 / 425, + conceptdomains 4.0.0, + 2 imported, + 10 extension artifacts (6 StructureDefinitions, 2 CS, 2 VS) |
| Extended ValueSets | 424 (all but 0657); 20 have no work group (J40/J41) |
| Jira items | J1-J42 (J42: retire 0532 NP and 0355 CE) |

### Build

```
python3 tooling/scripts/build_vocab_ig.py            # ~30 s, 11 steps
python3 tooling/scripts/sync_vocab_ig_repo.py --skip-build
python3 tooling/scripts/sync_utg_branch.py [--check]
```

## Session History

## Session Handoff — 2026-12-10 17:28 (Session 19: v2-tables facts move onto ValueSets; 0012 retired)

### Completed This Session
- **Table-metadata extensions** (v2ig `64e3fd36`, UTG `375e9e745`). The
  project lead mapped every `v2-tables` property (register item
  `esc-table-metadata-extensions` has the full ruling). New build step
  `write_table_extensions.py` writes six extension definitions,
  `ext-v2-table-oid`, `ext-v2-table-type`, `ext-v2-binding-realm`,
  `ext-v2-version-introduced`, `ext-concept-domain` (repeatable, ValueSet
  only) and `ext-v2-where-used` (defined, not populated), plus two
  vocabularies, `v2-table-type` and `v2-binding-realm` (CodeSystem +
  ValueSet each, work group `v2`, V2 Management). It adds them, and the core
  `structuredefinition-wg`, to 424 ValueSets, reading values from the
  generated v2-tables rows. 0657 is skipped (the IG keeps THO's version of it,
  so a change would need a version bump). Dropped: `v2-cs-version`,
  `v2-version-csvs-introduced`, `v2-cld`. `v2-binding` kept.
- **Where-used shape:** one extension instance per V2 version, with a
  `version` (code from 0104) and 1..* `location`, each with one
  `identifier` (PID-8, MSH-9.2, CX.3) and optional `link` (url of a V2+
  page; a location only in a PDF has none).
- **Sync and staging:** definitions go to UTG `input/resources/`;
  vocabularies to `v2/` with manifest entries appended at the end of the v2
  manifests; vocab IG stages them into `input/resources/extensions`.
- **IG page "Deferred to Jira"** (menu: For review) lists every Jira item,
  generated by `render_future_jira_tickets.py`, now a build step.
- **0012 retired** (v2ig `eb8b4296`, UTG `fe7d3583b`). On 12-09 the
  ValueSet's description gained the CodeSystem's "not used after version
  2.2" note; on 12-10, after V2 Management feedback, both resources are
  retired (3.0.0 -> 4.0.0, moved to `retired/`), and the v2-tables row is
  marked retired. J35 now covers 0033 only.
- **Jira items:** J38 (table OID on CodeSystems too, not yet), J39
  (extensions for tables outside Chapter 2C before retiring v2-tables), J40
  (12 HL7-defined tables with no steward: 0119, 0121, 0291, 0299, 0384,
  0487, 0936-0940, 0942), J41 (7 user-defined: 0092, 0276-0279, 0359,
  0948). 0133 also lacks a steward but is retired.
- **Review aid:** `render_user_table_bindings.py` writes
  `v291-extracted/user-defined-table-bindings.md`: user-defined tables
  grouped by binding realm, concept-domain-only tables excluded (135
  example, 90 representative, 14 unspecified, 1 US realm, 3 none stated),
  plus the 8 HL7/HL7-EXT tables with an example binding.

### Current State
- Branch `dev/v291-vocabulary-ig`, last work commit `eb8b4296`, pushed.
  UTG UP-904 at `fe7d3583b`, pushed.
- Left uncommitted: v2vocabIG's latest sync (not to be pushed yet; see
  ACTIVE); the structural workstream's untracked files (decision E6).
- Verification: 724 tests pass, 1 skip. A fresh build followed by
  `sync_utg_branch.py --check` reports 0 changes, so UTG matches the build
  byte for byte. All changed UTG XML parses. The FHIR validator / IG
  Publisher was NOT run.

### Next Steps
1. Ask the project lead which of the ACTIVE "first move" items to take.

### Open Questions / Blockers
- No blockers. Open: Jess/Marc on the extensions; definitions review;
  0657 / user-defined question; v2vocabIG push timing.

### Things Worth Not Rediscovering
- **Steward on ValueSets:** none of THO's v2 ValueSets had a work group
  before this; 378 of 415 CodeSystems do. The ValueSet now copies its
  CodeSystem's work group, else Chapter 2C's steward. The 20 left without one
  have no steward in Chapter 2C, in THO's CodeSystem or in v2-tables, and
  all 20 do have an HL7 CodeSystem (checked against the write report).
- **The 35 unresolved concept domains are all tables outside Chapter 2C**
  (register item `esc-v2tables-domain-gaps`); 17 have an active THO ValueSet
  (not 18; I miscounted once). Fixing the `SiteAdminstered` typo would not
  resolve it: neither spelling is in conceptdomains.
- **Only 0657 kept THO's ValueSet version** (every other IG ValueSet was
  already incremented in UP-904), which is why adding extensions caused no
  extra version bumps. THO policy treats an element it does not list as an
  increment (`tho_versioning_policy.disposition`).
- **THO's "allowed extensions" list is not a file in UTG**; it's a TSMG
  matter (asked of Jess and Marc).
- **HL7 work group code for V2 Management is `v2`** (THO `hl7-work-group`).
- **Differential order:** in a complex extension, a slice's sub-extensions
  must come before its own `url` and `value[x]`; there's a test for it.
- **Chapter 2C table types vs binding realms:** user-defined does not imply
  an example binding (only 135 of 243 non-domain-only user tables are
  example), and 8 HL7/HL7-EXT tables do have example bindings.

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
