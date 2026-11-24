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

There are **4 open items** below, plus **0 general questions** that have a working answer already applied. Everything this guide has *settled* is on the [evidence page](evidence.html) instead, so that this page stays a list of things somebody still has to do.

**7 questions have since been answered** and moved to the evidence page: [1. Does reordering a code system's concepts count as a change?](evidence.html#gq-does-reordering-a-code-system), [2. The concept status `B`, and where these letters should be defined](evidence.html#gq-the-concept-status-b-and), [3. Table 0560 — a code system the chapter says does not exist](evidence.html#gq-table-0560-a-code-system), [4. Three OIDs where one number would end up naming two artifacts](evidence.html#gq-three-oids-where-one-number), [5. Two descriptions where THO says more than the chapter](evidence.html#gq-two-descriptions-where-tho-says), [6. Chapter 2C gives every table its own OID, and we publish it nowhere](evidence.html#gq-chapter-2c-gives-every-table), [7. Table 0292 — published against the chapter's own flag, pending a ruling](evidence.html#gq-table-0292-published-against-the).

### For V2 Management / TSMG

#### Open items <span class="ri-count">&mdash; 3 items</span>

<div class="ri-blurb">Defects in the published Chapter 2C, in THO, or in both. None of these is this project's to resolve, and each needs a committee answer. They are listed first because a representation decision can be revisited at any time, whereas getting an item onto an agenda has a lead time.</div>

<div class="ri-item ri-escalate">
  <div class="ri-key">0956</div>
  <p><b>Table 0956's value set exists only in a withdrawn FHIR draft and a code repository being decommissioned</b></p><p><code>0956</code> <i>Job Supervisory Level or Pay Grade</i> declares the code system <code>PHOccupationalDataForHealthODH</code> and gives its content logical definition as &ldquo;unspecified&rdquo;, which is not a shape this guide can build. THO publishes no <code>ValueSet/v2-0956</code> and no obvious equivalent. <b>Two candidate value sets exist and neither is a durable home.</b> One is <code>valueset-supervisory-level-odh-us</code>, published in <b>FHIR 3.3 (2018May)</b> &mdash; a draft ballot snapshot, not a released FHIR version, and not a canonical anything should be bound to today. The other is a PHIN VADS value set at OID <code>2.16.840.1.114222.4.11.7613</code>; <b>PHIN VADS is being decommissioned by the CDC</b>, so everything hosted there is of uncertain future. Pointing this guide at either would be binding V2.9.1 content to a location that is known in advance to be going away. That is worse than publishing nothing, because a dead pointer in a published IG is harder to retract than an acknowledged gap.</p><p class="ask"><b>The ask:</b> <b>Something needs to happen for 0956 and nobody yet knows what.</b> This item exists to keep that fact from being lost, which is the whole of its present purpose. The question for V2 Management and TSMG is where the supervisory level / pay grade codes should live once PHIN VADS is gone: a THO value set created for the purpose, an external code system record pointing at whatever the CDC designates as the successor, or a decision that the table is not viable and should become concept domain only. <b>In the meantime this guide publishes no CodeSystem and no ValueSet for 0956</b>, by decision rather than by omission. Its concept domain <code>JobSupervisoryLevelorPayGrade</code> is published in <code>CodeSystem/conceptdomains</code> and is unaffected, so a binding to the domain remains expressible while the terminology question is settled.</p>
  <div class="ri-who">Goes to: V2 Management + TSMG</div>
</div>
<div class="ri-item ri-escalate">
  <div class="ri-key">0466, 0468, 0469, 0470</div>
  <p><b>Four more GP2 tables look like CMS I/OCE content and are published as though HL7 owned them</b></p><p>Between 2026-11-05 and 2026-11-06 four tables in the GP1/GP2 pair were realigned as CMS Integrated Outpatient Code Editor content: <code>0458</code>, <code>0459</code>, <code>0460</code> and <code>0467</code>. Each now publishes a value set over an external code system record CMS owns, and <code>0460</code> stopped minting a v2 CodeSystem it never should have had. <b>A sweep of the corpus for I/OCE and APC references found four more tables in the same segment that were not part of that batch</b>, all stewarded by FM, all <code>Type: User</code>, all with <code>all codes</code> content logical definitions over canonicals this guide or UTG constructed: <code>0466</code> <i>Ambulatory Payment Classification Code</i> (GP2-7), <code>0468</code> <i>Payment Adjustment Code</i> (GP2-9), <code>0469</code> <i>Packaging Status Code</i> (GP2-10) and <code>0470</code> <i>Reimbursement Type Code</i> (GP2-12). <b>The evidence is not equally strong across the four.</b> <code>0468</code>'s own code displays name I/OCE return-buffer concepts &mdash; &ldquo;payment adjustment applies to APC (status indicator G)&rdquo;, &ldquo;(status indicator H)&rdquo;, &ldquo;(status indicator J)&rdquo;, and &ldquo;specific list of HCPCS codes&rdquo;. <code>0470</code>'s codes are APC payment categories outright: <code>OPPS</code>, <code>Pckg</code>, <code>Lab</code>, <code>Thrpy</code>, <code>Mamm</code>, <code>PartH</code>. <code>0466</code> is APC by name and its description says &ldquo;the derived Ambulatory Payment Classification (APC) code&rdquo;. <code>0469</code> is the weakest: the inference is field adjacency rather than content, and nothing in its own text names CMS or the I/OCE. <b>For comparison, the precedent that makes this worth asking:</b> <code>0460</code>'s code system description had said the codes specify &ldquo;the OCE status of the line item&rdquo; all along, and the table was still being published with a freshly minted HL7 canonical. The same mistake, if it is one, would not announce itself in these four either.</p><p class="ask"><b>The ask:</b> <b>This is a question for the Financial Management Work Group</b>, which stewards both this vocabulary and the GP1/GP2 segments that use it, rather than for V2 Management. For each of the four: are the codes CMS's, published in the I/OCE specification, in the way 0458, 0459, 0460 and 0467's are? If so each needs an external code system record in THO and a value set composing over it, and this guide should stop publishing a CodeSystem for it &mdash; the same treatment the other four just received. If the codes are genuinely HL7's, nothing changes and this item closes with that on the record. <b>Nothing is being changed for these four in the meantime.</b> They continue to publish a CodeSystem and a ValueSet at their existing canonicals exactly as before, so no answer is urgent and no artifact is at risk while the question is open.</p>
  <div class="ri-who">Goes to: Financial Management WG</div>
</div>
<div class="ri-item ri-escalate">
  <div class="ri-key">0065, 0066, 0074, 0076, 0131, 0175, 0191, 0211, 0223</div>
  <p><b>Codes THO carries that Chapter 2C does not list: should they be retired?</b></p><p>Each of these nine tables has codes in THO, flagged <code>v2-table-deprecated</code> 2.9, that Chapter 2C does not list at all. It is hard to believe that, for example, <code>0074</code>'s IMG, PAR, PAT and URN really should be missing. Table <code>0191</code> raises a larger question: its text says it was replaced by IANA MIME types after v2.6, so the whole code system and value set may be candidates for retirement. In <code>0223</code>, D <i>Spouse dependent</i> duplicates S <i>Spouse Dependent</i> apart from capitalisation. The question has been sent to V2 Management with the attachment <code>v291-extracted/absent-concepts-v2mgmt-2026-11-24.html</code>.</p><p class="ask"><b>The ask:</b> For each code: should it really be missing from Chapter 2C, and if so, is it retired and inactive in THO? For 0191: should the code system and value set be retired? <b>What this guide publishes meanwhile</b> (the project lead's interim rule, 2026-11-20): where THO says <code>active</code>, the guide publishes <code>deprecated</code>, which is still active; where THO already says <code>deprecated</code>, the guide publishes <code>retired</code> with <code>inactive</code> true. Leaving them deprecated is the easy path, but retiring them is not hard and is a viable option.</p>
  <div class="ri-who">Goes to: V2 Management</div>
</div>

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

### Decisions still to take

Judgements this guide cannot make for itself. Each one has a working answer applied, so none of them blocks a build; each is here because the answer is somebody else's to give.

#### For V2 Management / TSMG &mdash; Tables the XML writer will not guess at <span class="ri-count">&mdash; 1 item</span>

<div class="ri-blurb">The writer produces a CodeSystem or ValueSet only where the chapter says clearly enough what it should be. These tables it leaves alone, and each group below is one decision rather than one per table. Nothing here is a defect in the tooling; each is a place the published chapter is ambiguous, incomplete, or points somewhere that does not resolve.</div>

<div class="ri-item ri-decide">
  <div class="ri-key">1</div>
  <p>The Content Logical Definition is not one of the shapes we build -- all codes, enumerated per table content, or an is-a filter: &#x27;unspecified&#x27;.</p><p class="ask">0956 <i>Job Supervisory Level or Pay Grade</i></p>
</div>

### Where the rest of the detail is

- **[What this guide keeps from THO](tho-merge.html)** — the full class-by-class
  account of the merge, and what it does to version numbers.
- **[Known issues in this build](known-issues.html)** — defects in the build
  itself, as opposed to open questions about the content.
- **[Per-table ledger](table-ledger.html)** — one section per table: every
  difference from what THO publishes, and which open question touches it.
- **[Table index](table-index.html)** — per-table, which artifacts exist where.
