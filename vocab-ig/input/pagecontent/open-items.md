<style>
.ri-item { border-left: 3px solid #d0d7de; padding: 0.1rem 0 0.1rem 1rem;
           margin: 1.1rem 0; }
.ri-item > .ri-key { font-weight: 600; font-family: monospace; color: #24292f; }
.ri-item > .ri-who { color: #57606a; font-size: 0.9em; margin-top: 0.4rem; }
.ri-item p { margin: 0.45rem 0; }
.ri-item p.ask { background: #fff8e5; border-left: 2px solid #d4a72c;
                 padding: 0.35rem 0.6rem; }
.ri-escalate { border-left-color: #cf222e; }
.ri-decide   { border-left-color: #d4a72c; }
.ri-count { color: #57606a; font-weight: 400; }
.ri-group { margin-top: 1.6rem; }
.ri-blurb { color: #24292f; background: #f6f8fa; padding: 0.6rem 0.8rem;
            border-radius: 4px; }
.ri-ev table { font-size: 0.92em; }
.ri-ev td, .ri-ev th { vertical-align: top; padding: 0.2rem 0.5rem; }
.ri-scroll { max-height: 18rem; overflow: auto; }
.ri-answered { background: #eaf5ea; border-left: 3px solid #1a7f37;
               padding: 0.5rem 0.8rem; margin: 0.6rem 0 0.9rem; }
.ri-answered p { margin: 0.35rem 0; }
</style>

Questions this guide has had to answer in order to produce anything at all,
where the answer is a judgement rather than a fact, and where somebody other
than us should confirm it.

Each one says **what this build currently does**, so that a reader is never
guessing, and **what we would change** if the answer comes back differently.
None of them is blocking: every question below has a defensible working answer
already applied.

**Every general question has now been answered.** They are recorded, with who ruled and when, on the [evidence page](evidence.html).

There are **0 open items** below, plus **0 general questions** that have a working answer already applied. Everything this guide has *settled* is on the [evidence page](evidence.html) instead, so that this page stays a list of things somebody still has to do.

**7 questions have since been answered** and moved to the evidence page: [1. Does reordering a code system's concepts count as a change?](evidence.html#gq-does-reordering-a-code-system), [2. The concept status `B`, and where these letters should be defined](evidence.html#gq-the-concept-status-b-and), [3. Table 0560 — a code system the chapter says does not exist](evidence.html#gq-table-0560-a-code-system), [4. Three OIDs where one number would end up naming two artifacts](evidence.html#gq-three-oids-where-one-number), [5. Two descriptions where THO says more than the chapter](evidence.html#gq-two-descriptions-where-tho-says), [6. Chapter 2C gives every table its own OID, and we publish it nowhere](evidence.html#gq-chapter-2c-gives-every-table), [7. Table 0292 — published against the chapter's own flag, pending a ruling](evidence.html#gq-table-0292-published-against-the).

### For V2 Management / TSMG

#### Open items <span class="ri-count">&mdash; 0 items</span>

<div class="ri-blurb">Defects in the published Chapter 2C, in THO, or in both. None of these is this project's to resolve, and each needs a committee answer. They are listed first because a representation decision can be revisited at any time, whereas getting an item onto an agenda has a lead time.</div>



### For TSMG — the versioning policy

**Settled: a description difference is always a major increment.** The
published CodeSystem policy qualifies the rule — *"major unless only change is
improved clarity or perform editorial corrections"* — but that qualification
was left in the policy by error. There is no editorial exemption and no
improved-clarity exemption: every qualifying change increments. The CodeSystem
and ValueSet policies agree with each other on this, and the absence of the
qualification from the ValueSet policy is not an asymmetry to be read into.

**What that costs here: eleven artifacts increment for this reason alone**, all
`3.0.0` → `4.0.0` — CodeSystems 0083, 0367, 0389 and 0434, and ValueSets 0083,
0367, 0389, 0434, 0496, 0952 and 0959. All but one turn on a comma, almost
always `(i.e.` becoming `(i.e.,`. The exception is value set 0952, where the
whole difference is whitespace: a space before a full stop, and a doubled space
mid-sentence. The per-table ledger marks each one, saying that the two texts
contain the same words in the same order and differ only in punctuation, and
that it increments regardless.

The same rule applies without qualification to concept definitions and concept
displays, which the policy already lists unqualified, so nothing about them is
now exceptional.

**Version outcomes across the corpus** are computed from the merge and
published as a table on [what this guide keeps from THO](tho-merge.html). They
are deliberately not repeated here: this paragraph carried them for a while and
was a value set out of date within a month of being written, because a single
concept display losing its increment moves one of the totals.

**Nothing is open for TSMG.** The question put to them ([question 1](evidence.html#gq-does-reordering-a-code-system)) was answered; the ruling and what it changed are recorded on the evidence page.

### For V2 Management — what the chapter says

**Nothing is open for V2 Management.** The questions put to them ([question 2](evidence.html#gq-the-concept-status-b-and), [question 3](evidence.html#gq-table-0560-a-code-system), [question 4](evidence.html#gq-three-oids-where-one-number), [question 5](evidence.html#gq-two-descriptions-where-tho-says), [question 6](evidence.html#gq-chapter-2c-gives-every-table), [question 7](evidence.html#gq-table-0292-published-against-the)) were answered; the ruling and what it changed are recorded on the evidence page.

### Where the rest of the detail is

- **[What this guide keeps from THO](tho-merge.html)** — the full class-by-class
  account of the merge, and what it does to version numbers.
- **[Known issues in this build](known-issues.html)** — defects in the build
  itself, as opposed to open questions about the content.
- **[Per-table ledger](table-ledger.html)** — one section per table: every
  difference from what THO publishes, and which open question touches it.
- **[Table index](table-index.html)** — per-table, which artifacts exist where.
