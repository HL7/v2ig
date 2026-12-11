# V2.9.1 Chapter 2C vocabulary: items for V2 Management and TSMG

Findings from building a FHIR IG that carries the Chapter 2C
vocabulary as CodeSystems and ValueSets. Each is a defect in the
published chapter, in `hl7.terminology.r5`, or in both, and none of
them is the IG project's to resolve.

The IG's governing requirement is fidelity -- it publishes exactly
what Chapter 2C publishes -- so where an item below is left
unanswered, the current behaviour is to reproduce the defect and
record it. The first item asks whether that is the right default.

Generated from `tooling/scripts/vocabulary_escalations.py`; the same
register appears at the top of
`v291-extracted/vocabulary-review-report.html`. Edit the module, not
this file.

---

## Contents


---

---

## Answered

Items ruled on since this register was opened &mdash; by a
committee, or, where the ask said the question was the
project's to settle, by the project.
They are no longer counted above. The finding and the original
ask are kept so the record shows what was asked as well as what
came back.

<a id="esc-retain-known-errors"></a>

### Does “publish V2.9.1 as published” extend to publishing content that is known to be wrong?

**Tables:** policy  
**Answered by:** V2 Management — V2 Management (the meeting is not recorded in the project files), 2026-10-08

**Ruling:** There is no one-size-fits-all answer to reproduce-or-correct. It has to be decided per class of defect and possibly case by case, with individual issues reviewed for decision.

**Effect here:** No blanket rule is applied. The defects this question covered are listed individually, grouped into seven classes, in `defect-review.md`, each with its own decision to take; every one remains an open item on this guide's “What needs an answer” page. Until a class or instance is decided, this guide continues to reproduce the chapter and record the defect.

The governing requirement for this IG is fidelity: it carries exactly what Chapter 2C publishes. That is easy to hold while the divergences are typographic. It becomes a real question when the published content is not merely untidy but wrong — and two of the items below are exactly that. Table 0560 publishes time units under the name Quantity Units, and table 0931 publishes an invalid UCUM code alongside a valid one that means the same thing. There is already a precedent pointing the other way: for 0931, **THO chose to correct rather than reproduce**. Its `ValueSet/v2-0931` drops the bad code and records the history in the display text of the good one. So the two bodies have, at least once, answered this question differently. **HL7's own errata guidance gives a usable test.** A technical correction is defined there as “a non-controversial change that alters a document so that it says what the WG intended to say”, typically repairing changes to normative content “that were not made, were incorrectly made, or were inconsistently made during the editing process”. That cleanly separates the items on this list into two kinds. The editing-process defects — table 0821's grid emptied in publication, table 0411's canonical printed for a resource that does not exist, the links to rendered pages where canonical URLs belong, the missing spaces after a period — are technical corrections on that definition. The content defects — 0931's invalid UCUM code, 0560's time units — change what the standard _means_, and for normative content the same guidance requires any substantive change to be balloted.

<a id="esc-0560-content"></a>

### Table 0560 _Quantity Units_ publishes time units, and THO carries the same error

**Tables:** 0560  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. This guide publishes THO's 0560 CodeSystem and ValueSet, carrying the chapter's five codes (ADR-0010). Whether the table's content is right is a question for a later Jira ticket, not this load.

**Effect here:** None. The published pair already matches THO.

The table is named Quantity Units, its concept domain is “the domain of possible values that specify the adjustment quantity”, and it is bound to `ADJ-6`. The five codes it publishes are `FL` Units, `HS` Hours, `DY` Days, `MN` Month and `YY` Years. Four of the five are units of _time_. This is not a difference between the chapter and THO: `CodeSystem/v2-0560` in `hl7.terminology.r5` v3.0.0 publishes those same five concepts. Both are wrong in the same way, so correcting one without the other would fork them. The chapter also contradicts itself here — the table metadata says `Type: User` and “No suggested values”, and then lists five values. **There is a second, sharper problem.** Chapter 2C's code system block for 0560 is the `noObject` / `noDescription` placeholder — the chapter does not declare a code system for this table at all. THO nevertheless publishes both `CodeSystem/v2-0560` and `ValueSet/v2-0560`, and so does the UTG repository. So THO has minted a code system for a table whose source declares none. Of the tables this project treats as concept domain only, **0560 is the only one where THO carries resources**; 0910 carries the identical placeholder and THO has nothing for it, which is the treatment that looks correct.

<a id="esc-0821-blank-grid"></a>

### Table 0821 _Gender Identity_ publishes its coded content grid completely blank

**Tables:** 0821  
**Answered by:** Project lead — Review of the open-items list, 2026-11-20

**Ruling:** The blank grid is a defect in Chapter 2C only. This IG cares about what goes into THO, and for 0821 that was settled by the ruling to use THO's ValueSet/gender-identity.

**Effect here:** No change. ValueSet/v2-0821 remains withheld (RULED_SUPPRESSIONS, esc-served-by-existing-tho-value-sets); THO's ValueSet/gender-identity serves.

The grid is six rows by five columns and _every cell is empty_, while the section around it is fully populated: three code systems (SNOMED CT, FHIR DataAbsentReason, V3 NullFlavor), three code system versions, and a value set. Both extraction pipelines independently find zero codes, so this is the document rather than the tooling. The row count is the tell. Six rows is a header plus **five** code rows, and THO's `ValueSet/gender-identity` — whose OID `2.16.840.1.113883.4.642.3.3291` is exactly the one Chapter 2C prints for this value set — holds exactly **five** concepts: three SNOMED CT gender identities, `asked-declined`, and `UNK`. The grid was meant to carry those five and lost them somewhere in publication. Compare table 0823 Sexual Orientation, built the same way, which prints its codes. Minor, in the same section: the value set description runs two sentences together with no space — “…within their community.Used in HL7 Version 2.x messages”.

<a id="esc-0931-temperature"></a>

### Table 0931 _Temperature Units_ publishes three codes, two of which are the same unit, and one of which is invalid

**Tables:** 0931  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** Express the intended units with a filter in ValueSet.compose.include rather than reproducing the chapter's list or including all of UCUM. If no usable filter exists, leave all codes and add it to the future Jira list.

**Effect here:** A usable filter exists: UCUM's canonical filter. ValueSet/v2-0931 now includes every UCUM unit comparable to Cel, i.e. every temperature unit. The invalid degF code question disappears with the enumeration.

The three codes are `degF` (status `D`, comment “typo”), `[degF]`, and `Cel`. `degF` is not a valid UCUM code — UCUM requires the square brackets — so the table publishes a known-invalid code and its correction side by side, with two of the three entries meaning Degrees Fahrenheit. There is no Kelvin and no Rankine, so it is not a complete set of temperature units either. **THO has already dealt with this.** Its `ValueSet/v2-0931` v2.0.0 includes only `[degF]` and `Cel`, and folds the history into the display text: “Degrees Fahrenheit (note that V2 has erroneously published this for many years without the square brackets)”. Also in this table: the Code System Version block gives the UCUM version as `2`, which is not a UCUM version.

<a id="esc-ucum-full-name"></a>

### All six UCUM-backed tables name the code system “Donation Duration Units Code System”

**Tables:** 0567, 0568, 0929, 0930, 0931, 0932  
**Answered by:** Project lead — Review of the open-items list, 2026-11-20

**Ruling:** Obviously wrong in Chapter 2C, already discussed, and dropped: it changes nothing that goes into THO.

**Effect here:** Verified 2026-11-20: no resource this guide publishes contains the name “Donation Duration Units Code System”. UCUM is external, so these tables produce value sets only, and 0567/0568 are withheld by ruling.

Every table in Chapter 2C backed by UCUM carries the same Code System Identification block — OID `2.16.840.1.113883.6.8`, symbolic name `ucum`, URI `http://unitsofmeasure.org` — with `Full Name: Donation Duration Units Code System`. Only 0932 is about donation duration; the name was copy-pasted across Weight Units, Volume Units and Temperature Units, twice over, since 0567/0568 duplicate 0929/0930. The name is wrong even on 0932. The code system being identified is UCUM, so its full name is the Unified Code for Units of Measure, not the name of whichever table happens to point at it.

<a id="esc-full-name-copy-paste"></a>

### The copy-pasted Full Name is not confined to the UCUM tables

**Tables:** 0001, 0125, 0180, 0203, 0458, 0820 and others  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: this is a defect in Chapter 2C's text only and changes no published resource. This guide cares about what goes into THO, not Chapter 2C as a document (stance of 2026-11-20).

**Effect here:** None. Resource names and titles come from symbolic names, not the chapter's Full Name, so no published resource carries the copied text.

Checking the UCUM finding against the whole chapter turned up the same defect elsewhere. **412 of the 444 Code System Identification blocks follow the pattern `<Table Name> Code System` exactly**, which makes the exceptions easy to see. Some are legitimate — a table pointing at SNOMED CT or ISO 3166 should name that system, not itself. Others are the UCUM defect again, a name carried over from a different table: 0001 _Administrative Sex_ is named “Jurisdiction Gender Code System”, 0125 _Value Type_ is “Data Types”, 0180 _Masterfile Action Code_ is “Record-level Event Code”, 0203 _Identifier Type_ is “Practitioner ID Number Type”, 0458 _OCE Edit Code_ is “Reimbursement Action Code”, 0820 _Gender Harmony Concepts_ is “Personal Pronouns”. One more, 0232, begins with a stray hyphen: `- Insurance Company Contact Reason Code System`. Like the UCUM case, none of this reaches a generated resource; the emitted name and title come from the symbolic name.

<a id="esc-placeholder-metadata"></a>

### Two tables publish literal placeholder text — `noObject` and `noDescription`

**Tables:** 0560, 0910  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. This guide follows THO on both tables, publishing 0560's pair and nothing for 0910. The placeholder text itself reaches no resource.

**Effect here:** None.

Tables 0560 (Quantity Units) and 0910 (Acquisition Modality) each carry a Code System Identification block reading OID `-`, symbolic name `noObject`, description `noDescription`, and — again copy-pasted from somewhere else — `Full Name: Name Representation Code System`. These are not values; they are a tool's way of saying the field was left blank, and they were published. Worth noting that this placeholder appears in exactly these two sections and nowhere else in Chapter 2C, and that both are tables with no genuine code system. The placeholder is a reliable marker of the condition, not random noise. **The two tables have then been treated completely differently downstream, and that is the finding.** They present identically in the chapter: same placeholder block, same absence of a code system, both declaring a concept domain and a value set. **For 0910, THO has nothing** — no CodeSystem, no ValueSet, and neither does the UTG repository. The chapter declares no code system, so none was minted. That is the treatment that follows from the source. **For 0560, THO publishes both** `CodeSystem/v2-0560` and `ValueSet/v2-0560` at version 3.0.0, and so does UTG. The CodeSystem is `content: complete` and carries five concepts — `FL` Units, `DY` Days, `HS` Hours, `MN` Month, `YY` Years — under the title _Quantity Units_ and the description “HL7-defined code system of concepts specifying the adjustment quantity”. Four of the five are units of time. So a code system was minted at an HL7 canonical for a table whose source declares none, and the content it was filled with is the same content flagged as wrong elsewhere on this list. **Since 2026-09-17 this project publishes both 0560 resources (ADR-0010) and still writes nothing for 0910.** The two are separated on evidence rather than by name: the placeholder is overridden only where the chapter lists codes under it, THO publishes a code system at the table's own canonical, and the chapter declares a value set. 0560 is the only table in the corpus that meets all three; 0910 meets none. The placeholders themselves remain a defect in the published chapter either way.

<a id="esc-0347-iso3166"></a>

### Table 0347 _State/Province_ gives ISO 3166 part 1's URI for a part 2 code system, and calls a partial value set “all codes”

**Tables:** 0347  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** THO's v2-notAllCodes-0347 is wrong; a separate ticket, UP-901, retires it. This guide creates a new ValueSet/v2-0347 with the correct system and a content logical definition of all codes from ISO 3166-2, using THO's existing external code system record for ISO 3166-2.

**Effect here:** Written as ValueSet/v2-0347 (RULED_CANONICALS and RULED_RECLASSIFICATIONS) composing over urn:iso:std:iso:3166:-2, the identifier of THO's NamingSystem/ISO3166Part2. It carries no OID: the chapter's value set OID is still on the artifact being retired, and a new one is to be requested from TSMG (future Jira list).

The Code System Identification block correctly identifies ISO 3166-2 — OID `1.0.3166.2`, symbolic name `iso3166-2`, described as “ISO 3166 Part 2 Country Subdivision Codes” — and then gives the URI as `urn:iso:std:iso:3166`, which is part 1. THO's `NamingSystem/ISO3166Part2` carries both identifiers for this system and uses `urn:iso:std:iso:3166:-2`. Separately, the Value Set block gives its Content Logical Definition as “all codes” while its own URI points at `ValueSet-v2-notAllCodes-0347`, and THO's value set of that name enumerates two example concepts (`CA-AB`, `US-MI`). The published definition contradicts both its own URI and THO. The Full Name is wrong in the same way as the UCUM tables: “State/Province Code System” names the table, not the code system, which is ISO 3166-2.

<a id="esc-cld-inconsistent"></a>

### “All codes” is used where a value set enumerates a handful of UCUM codes

**Tables:** 0929, 0930, 0931, 0932  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** For the UCUM tables, define the value sets by filtering UCUM to the relevant units rather than by the chapter's inconsistent wording.

**Effect here:** 0929-0932 are each defined by UCUM's canonical filter: units comparable to g (mass), L (volume), Cel (temperature) and s (time). See UCUM_DIMENSION_FILTERS in write_utg_xml.py.

Tables 0929 and 0930 give their Content Logical Definition as “enumerated per table content”, which is accurate. Tables 0931 and 0932 say “all codes” while doing exactly the same thing — listing two or three UCUM codes. Read literally, “all codes” against UCUM would be every unit of measure in existence. THO reads all four the same way and enumerates in every case.

<a id="esc-duplicate-tables"></a>

### Two pairs of tables are duplicates of each other

**Tables:** 0567 / 0929, 0568 / 0930  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled by `esc-0567-0568-deprecation` (2026-09-23). 0567 and 0568 should never have been created; THO retires their value sets by a separate Jira ticket, and this guide does nothing with them.

**Effect here:** None beyond that ruling: 0567 and 0568 are withheld.

Table 0567 and table 0929 are both named Weight Units, declare the concept domain `WeightUnits`, and publish the same four UCUM codes. Table 0568 and table 0930 are both Volume Units with the same three codes. In both pairs the older table's value set URI already points at the newer table's value set (`ValueSet/v2-0929`, `ValueSet/v2-0930`), so the chapter appears to know they are the same thing.

<a id="esc-conflicting-descriptions"></a>

### Five concept domains are given two different descriptions within Chapter 2C

**Tables:** 5 concept domains  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: this is a defect in Chapter 2C's text only and changes no published resource. This guide cares about what goes into THO, not Chapter 2C as a document (stance of 2026-11-20).

**Effect here:** None. THO's wording is published for all five concept domains.

A concept domain has one description by definition, so a domain described two different ways in the same chapter is a source defect rather than something this project can adjudicate. The generator emits the first description in document order, which keeps the output deterministic; the alternatives are recorded in the concept domain section of this report.

<a id="esc-tho-definition-differences"></a>

### Five concept domain definitions differ between Chapter 2C and THO

**Tables:** 0952, 0967, 0675, 0066, 0626  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: this is a defect in Chapter 2C's text only and changes no published resource. This guide cares about what goes into THO, not Chapter 2C as a document (stance of 2026-11-20).

**Effect here:** None. THO's wording is published for all five concept domains.

For 577 of the 582 shared concept domains, Chapter 2C and THO agree word for word. These five do not. Only 0952 is close enough for a word-level comparison to be meaningful — it differs by formatting and a stray space. The other four are wholly different texts, which usually means the two bodies have attached different meanings to the same domain rather than phrasing one meaning two ways. Under ADR-0008 D1 THO's wording is currently the one published.

<a id="esc-truncated-value-set-descriptions"></a>

### Sixteen Value Set descriptions stop mid-word, all at about 250 characters

**Tables:** 0038, 0170, 0227, 0254, 0315, 0326, 0335, 0389, 0392, 0406, 0508, 0510, 0511, 0513, 0520, 0544  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** Leave the descriptions as they are for now. One more attempt will be made to recover the full text from the source database; failing that, fixing them goes on the list of Jira tickets to submit after this IG's content is incorporated into THO.

**Effect here:** No change to the published descriptions, which match THO. Added to the future Jira list in vocabulary-future-corrections.md.

Found while checking a generated resource rather than by looking for it. Table 0227's value set description ends “… the code system may be acce”. Sweeping the corpus for the same shape found **sixteen Value Set descriptions that end without terminal punctuation, every one of them between 242 and 252 characters long**. Nothing else in the chapter behaves this way: Code System descriptions run to 500 and 800 characters and end in complete sentences, and the same tables' own table-level descriptions are complete — 0227's runs to 582 characters and finishes cleanly. So this is not extraction loss and not an authoring habit; it is **a length cap of roughly 250 characters applied to one field** somewhere in the publication toolchain. **This one does reach the output.** Unlike the Full Name defects, the Value Set Description becomes `ValueSet.description`, so sixteen generated ValueSets currently carry a sentence that stops mid-word. **THO was checked as a recovery source and is not one.** All sixteen tables have a ValueSet in `hl7.terminology.r5`, all sixteen carry a description, and **fifteen of them are truncated at exactly the same point** — identical text once whitespace and this project's own text policy are normalized on both sides. So the defect did not originate in this extraction and it did not originate in the chapter's rendering: the same clipped field fed both documents, and the truncated text is already published in THO. **The single exception is table 0227, and it is the proof.** THO's `ValueSet/v2-0227` continues past the cut with 171 more characters, completing the very word the chapter stops in the middle of — “may be acce” becomes “may be accessed via” followed by the PHIN VADS link for the MVX code system. One table's full text therefore survives somewhere, which is good evidence the other fifteen do too.

<a id="esc-punctuation-codes"></a>

### Twenty-three concepts have a code that is nothing but punctuation

**Tables:** 0005, 0066, 0093, 0200, 0255, 0291, 0359, 0365, 0366, 0367, 0418, 0466, 0487, 0492, 0505, 0523, 0544  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. THO's status for these codes is published, and the ellipsis placeholders are deprecated there. Where a placeholder was reviewed code by code (0066 and 0200 `...`), the outcome is recorded on `esc-deprecation-flag-contradicts-status` and `esc-concepts-absent-from-chapter`. Any further retirement is for a later Jira ticket.

**Effect here:** None beyond those rulings.

Noticed in table 0291, whose code system carries a concept whose code is a single ellipsis character. Sweeping both Chapter 2C and THO's v2 code systems for the same shape — a code with no letter and no digit anywhere in it — found **23 concepts across 17 tables**. They are not one problem but three, and only the first is defensible. **Four are genuine codes and should be left alone.** `*` in 0255 and 0505, `#` in 0505 and `%` in 0523 all carry real definitions — _Indicates a percent change_, _The first service request in a cyclic group_. A single-character symbol is an awkward code but it is a code, and all four are in both sources. **Eighteen are an ellipsis placeholder masquerading as a concept** — 13 written as three full stops and 5 as the single ellipsis character. Their display text gives them away: _No suggested values defined_, _user-defined codes_, _see chapter 3_. These are rows that said “nothing to see here” in a printed table and were then loaded as though they were content. Nobody can send `...` in a message and mean anything by it. **Five tables carry the same placeholder twice.** 0291, 0365, 0366, 0367 and 0418 each have `...` (three full stops) _and_ `…` (one ellipsis character) as two separate concepts, with identical display text where they have any. That is one placeholder encoded two ways and minted as two codes. In 0418 the ellipsis concept has **no display text at all**. **This is overwhelmingly a THO problem rather than a chapter problem.** Sixteen of the 23 exist only in THO, six are in both, and one — 0093's `...` — is only in Chapter 2C. Every duplicate pair is THO-only. So the chapter has largely stopped publishing these and THO has gone on carrying them, which is the pattern this whole baseline exercise exists to correct. One further oddity: 0492's code is `??`, displayed _Inappropriate due to ..._ — a display that is itself truncated, beside a code that looks like a data-entry artefact.

<a id="esc-0954-0957-duplicate-of-v3"></a>

### Tables 0954 and 0957 would have duplicated value sets THO already publishes

**Tables:** 0954, 0957  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** This guide should not create value sets for 0954 or 0957. Correct value sets already exist in THO — `v3-WorkScheduleODH` and `v3-employmentStatusODH` — and those are the ones to use.

**Effect here:** Both value sets are withheld through `RULED_SUPPRESSIONS`, so two first publications stop being written and two duplicate OID assignments never reach the field. This follows the precedent set for 0078 on 2026-10-14: where a correct value set already exists under another canonical, the guide lets it serve rather than minting a v2 twin.

Both tables name, in their own Value Set URI field, a value set THO already publishes under a v3 canonical: 0954 points at `ValueSet/v3-WorkScheduleODH` and 0957 at `ValueSet/v3-employmentStatusODH`, both active at 3.0.0. This guide was nonetheless writing `ValueSet/v2-0954` and `ValueSet/v2-0957` as first publications. **Each carried the OID of the value set it duplicated.** 0954's `2.16.840.1.113883.1.11.20561` is the identifier on `v3-WorkScheduleODH`, and 0957's `…20562` on `v3-employmentStatusODH` — so publishing either put one OID on two artifacts, the breach `esc-oid-conflicts` records elsewhere, in the one form this project could still prevent: by not creating the second artifact. **The two were not equally harmless.** 0957's compose was structurally identical to THO's — same `is-a _EmploymentStatus` filter, same exclude of the abstract grouper — so it duplicated an artifact without contradicting it. 0954's was not: the chapter's content logical definition omits the _Exclude codes where code = `_WorkSchedule`_ clause that THO's value set carries, so `v2-0954` would have been a second artifact on a live OID _and_ disagreed with the first about whether an abstract grouper is in the value set. That divergence is the subject of `esc-0954-cld-exclude`, which this ruling makes moot here while leaving it standing against the chapter.

<a id="esc-0963-served-by-fhir-core"></a>

### Table 0963 Device Safety names a code system that was “not yet approved by HTA”

**Tables:** 0963  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** The value set published in FHIR core is correct. HTA has approved the NCI Thesaurus and it is an external code system in THO. Nothing to add to THO. For future reference, v2+ vocabulary bindings to this table manifest as bindings to the FHIR core value set.

**Effect here:** Table 0963 is withheld through RULED_SUPPRESSIONS, the same treatment as 0960: nothing is written, and the ledger points at FHIR core's ValueSet/device-safety.

Chapter 2C's Code System URI for table 0963 is the text _Not yet approved by HTA_, so the writer could not build a value set and published nothing. The chapter's Value Set URI is FHIR core's `http://hl7.org/fhir/ValueSet/device-safety`.

<a id="esc-0895-wrong-system-url"></a>

### THO's ValueSet/v2-0895 composes over the wrong code system URL, and THO's own records say so

**Tables:** 0895  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** THO's value set is wrong about the system URL. The correct one is the CMS coding page, which the external code systems page carries with the v2 code system URL as an additional identifier and the same OID as Chapter 2C. This IG fixes the THO artifact. No CodeSystem is created, because THO's record is already correct.

**Effect here:** 0895 stops routing `needs-decision` and now publishes `ValueSet/v2-0895` composing over the CMS code system URL, through `RULED_RECLASSIFICATIONS`. It had been blocked for a reason the ruling dissolves: the writer saw a table owning its own code system with no codes listed, so it could not build a complete CodeSystem. The code system is not ours and the content already exists at CMS, so there was never a CodeSystem to build. **This also corrects a claim made to the reviewer on 2026-10-14**, that 0895 needed nothing on the dangling-value-sets account and remained blocked for an unrelated CLD reason. The CLD is _all codes_, which this guide builds routinely; the obstacle was the system URL all along.

THO publishes `ValueSet/v2-0895` composing over `http://terminology.hl7.org/CodeSystem/v2-0895`, a canonical with no CodeSystem behind it. **The correct system URL is the CMS Present on Admission coding page**, `https://www.cms.gov/Medicare/Medicare-Fee-for-Service-Payment/HospitalAcqCond/Coding`, and THO's own records establish this without anything needing to be inferred: `NamingSystem/presentOnAdmission` carries that CMS URL as its _preferred_ URI and lists the v2 canonical among its other identifiers, commented “The v2 table of present on admission indicators”. Both it and Chapter 2C carry the same OID, `2.16.840.1.113883.6.301.11`. **THO contradicts itself on this table.** It publishes `CodeSystem/presentOnAdmission` at the CMS URL, `content: complete` with five concepts — `Y`, `N`, `U`, `W` and `1` — and its own `ValueSet/POAIndicators` composes over that CMS URL. Only `ValueSet/v2-0895` points at the empty v2 canonical. **Two NamingSystems register the same OID, and the wrong one wins.** `NamingSystem/v2-0895` maps `…6.301.11` to the v2 canonical; `NamingSystem/presentOnAdmission` maps it to the CMS URL. This project's OID index loads NamingSystems in filename order and lets the last one win, so `v2-0895` overwrites `presentOnAdmission` and the OID resolves to the empty canonical. That is why the correct URL has to be stated by ruling rather than derived — the evidence is in THO, but not in the field the resolver reads. **This table is distinct from 0350, 0351 and 0456.** Those three are externally-owned NUBC systems under HL7-endorsed URIs with no content published anywhere, which is THO's documented convention and not a defect. 0895 has real content published at a real URL, and the v2 value set simply points somewhere else.

<a id="esc-0719-superseded-by-v3"></a>

### Table 0719's value set is superseded by a v3 one, and this guide was republishing it as active

**Tables:** 0719  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** The correct value set is `v3-ActInformationSensitivityPolicy`. The v2 value set stays retired, and the only thing to do with it is update its text to point at the v3 one.

**Effect here:** `ValueSet/v2-0719` is now written `retired`, which corrects a live defect — the guide had been publishing it active against THO's retired — and its description is prefixed with a version-less link to `v3-ActInformationSensitivityPolicy`. This is the first use of `RULED_SUPERSESSIONS` (ADR-0014). **The OID collision recorded in `esc-oid-conflicts` is moot for 0719**: the identifier is on a published, retired artifact and cannot be changed.

Chapter 2C gives table 0719's Value Set URI as `ValueSet-v3-ActInformationSensitivityPolicy.html` — a v3 value set, not a v2 canonical. **THO already publishes `ValueSet/v2-0719` with `status: retired`, and this guide was writing it back out as `active`.** It is the only artifact in the corpus where this guide's status disagreed with THO's. The cause is structural rather than specific to 0719: `status` sits in `COMPARED_VALUE_SET_FIELDS` and not in `FILLABLE_VALUE_SET_FIELDS`, so a difference against THO was reported and bumped the version — the 4.0.0 increment names `status` among its triggers — but never filled. Everywhere else that is the right behaviour, because the chapter is the authority on content. For a retirement it is not, because retirement is a statement about the artifact rather than about its content. **The shared OID is not repairable and is recorded only so nobody re-opens it.** THO's retired `v2-0719` carries `2.16.840.1.113883.1.11.20428`, which is also the identifier on THO's `v3-InformationSensitivityPolicy` — the _parent_ of the value set the chapter names. An identifier on a published artifact cannot be changed or removed under the THO versioning policy, and this one is on an artifact that is already retired. There is nothing to decide.

<a id="esc-0719-content-logical-definition"></a>

### Table 0719's retired value set carries the chapter's content logical definition, not THO's

**Tables:** 0719  
**Answered by:** Project lead — Review of the UTG submission plan, 2026-12-04

**Ruling:** The chapter's CLD for 0719 is “Include codes from htp://terminology.hl7.org/CodeSystem/v3-ActCode where concept is-a _ActInformationSensitivityPolicy”. Make changes that reflect this accurately, including in the CLD of the value set.

**Effect here:** Nothing changes in the output: `ValueSet/v2-0719` already composes over `v3-ActCode` with `concept is-a _ActInformationSensitivityPolicy`, unpinned, and stays `retired` with the pointer to the v3 value set. This records that the compose change is decided rather than a side effect of the supersession.

Found while planning the UTG submission (UP-904). `esc-0719-superseded-by-v3` ruled that the only thing to do with `ValueSet/v2-0719` is update its text to point at `v3-ActInformationSensitivityPolicy`. But this guide also writes the chapter's content logical definition into it, and that differs from THO's. **THO's compose includes the whole of `CodeSystem/v3-ActCode`, pinned to version 2.139.0.** Chapter 2C's CLD is “Include codes from http://terminology.hl7.org/CodeSystem/v3-ActCode where concept is-a _ActInformationSensitivityPolicy” (the chapter prints the scheme as `htp://`), which this guide writes as an `is-a` filter with no version pin. So the published value set went further than the ruling's wording.

<a id="esc-0952-0959-superseded-by-v3"></a>

### Tables 0952 and 0959 duplicate v3 value sets that already exist, and their OIDs say so

**Tables:** 0952, 0959  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** The v3 URI for the code system is correct and the v3 resource should be used for the value set too. The v2 value sets have to be kept, because they already exist in THO, but they are to be retired with a note at the top of the description naming the correct v3 value set and linking to it — a link that will keep resolving in future versions of THO, so not a version-specific one.

**Effect here:** Both value sets are now written `retired`, with the pointer note prefixed to their descriptions, through `RULED_SUPERSESSIONS` (ADR-0014). The version-less requirement is an invariant of that mechanism rather than a convention, enforced by a test: a replacement URL containing a version segment is refused.

Both tables have a v2 value set published in THO — `ValueSet/v2-0952` and `ValueSet/v2-0959`, both active at 3.0.0 — and both carry the OID of a _different_ THO value set. 0952's `2.16.840.1.113883.1.11.10228` is the identifier on `v3-Confidentiality`, and 0959's `…20560` on `v3-WorkClassificationODH`. The v3 artifacts are the real ones; the v2 pair duplicates them. **0952's chapter entry is additionally malformed, and it is worth seeing exactly how.** Its _Code System_ URI field contains `http://terminology.hl7.org/ValueSet-v2-0952.html` — a ValueSet page URL sitting where a code system canonical belongs. This guide produces correct output anyway, by falling back to the code system OID `2.16.840.1.113883.5.25`, which resolves through THO to `v3-Confidentiality`. So the right answer is reached despite the input, which is worth knowing because it means the defect is invisible in the output and would survive any check that only read what was published. **0959 does not have that defect** — its Code System URI is a proper code system page link. Its only problem is the duplication. **Neither can be suppressed.** Suppression works only before first publication: it stops an artifact being created. These two exist in THO already, so withholding them would not unpublish anything — it would only remove this guide's ability to say anything about them, leaving two live duplicates in the field with nothing pointing at the replacements.

<a id="esc-served-by-existing-tho-value-sets"></a>

### Seven tables are already served by a value set THO publishes, and this guide was about to write a second one

**Tables:** 0399, 0821, 0822, 0824, 0827, 0828, 0953  
**Answered by:** V2 Management — Written review, 2026-11-05

**Ruling:** For each of these tables the correct value set already exists in THO and should be used. No new value set and no code system is to be created. There is nothing this guide is using them _instead of_, so nothing needs to be retired or pointed away from — the artifacts simply are not written.

**Effect here:** All seven are withheld through `RULED_SUPPRESSIONS`, each entry naming the value set that serves the table. Seven tables leave the needs-decision list without a single artifact being published. **A note on 0953, because the mistake is instructive.** The ruling as first written named `v3-WorkScheduleODH` for 0953. That is table 0954's value set; 0953 is _Security Label Handling Instructions_ and its OID resolves to `v3-SecurityControlObservationValue`. The misattribution was caught before implementation and confirmed with the reviewer. Its cause is worth recording: in this guide's own table ledger the 0953 entry sits between the 0952/0959 supersession note and the 0954 ruling, with `v3-WorkScheduleODH` about fifteen lines from the 0953 anchor. Adjacent rulings about different tables are easy to misread as being about the table between them.

Each of these seven tables names, in its own Value Set URI field or its content logical definition, a value set that already exists — and in six of the seven the identifier proves it rather than merely suggesting it. **The value set OID Chapter 2C prints for the table is the identifier on the THO artifact**: 0399's `2.16.840.1.113883.21.266` is on `ValueSet/v2-notAllCodes-0399`, 0821's `…4.642.3.3291` on `ValueSet/gender-identity`, 0822's `…4.642.3.3290` on `ValueSet/pronouns`, 0824's `…4.642.3.3289` on `ValueSet/recorded-sex-or-gender-type`, 0828's `…4.642.3.3181` on `ValueSet/sex-parameter-for-clinical-use`, and 0953's `2.16.840.1.113883.1.11.20471` on `ValueSet/v3-SecurityControlObservationValue`. 0827 is the one exception: its OID `2.16.840.1.113883.21.485` is on nothing in the snapshot, but its Value Set URI field names the jurisdiction value set outright. **None of the seven has a v2 artifact in THO to compete with**, so nothing has to be retired — the correct outcome is simply that this guide writes nothing and the existing value set serves. Each table's concept domain is unaffected and continues to be published in `CodeSystem/conceptdomains`. **Two of the seven were blocked for reasons the ruling dissolves rather than answers.** 0821 _Gender Identity_ was blocked because its coded content grid is published blank (`esc-0821-blank-grid`); its content logical definition is “as defined in the linked value set”, and the linked value set carries the five codes the grid lost, so pointing at it is both what the chapter asks for and the repair. 0953 was blocked on which of its two declared code systems the value set draws from — a question that does not arise once the value set is THO's, which composes from five other value sets and needs nothing from this guide.

<a id="esc-0820-gender-harmony-canonical"></a>

### Table 0820's value set is real content, published at a canonical built from the table number

**Tables:** 0820  
**Answered by:** V2 Management — Written review, 2026-11-05

**Ruling:** Create the value set, with no code system, since the codes are LOINC's. Publish it at `http://terminology.hl7.org/ValueSet/gender-harmony-attributes` and carry Chapter 2C's value set OID `2.16.840.1.113883.21.480` on it.

**Effect here:** The value set moves off the table-number canonical to `ValueSet/gender-harmony-attributes`, keeping the chapter's OID and its three LOINC codes. `vs-v2-0820.xml` is deleted and `vs-gender-harmony-attributes.xml` written in its place. Nothing in THO is displaced: the new canonical is unoccupied in the 7.3.0 snapshot, as is the OID.

`0820` _Gender Harmony Concepts_ is the one table in this group that needs an artifact rather than a pointer. It enumerates three LOINC codes — `76691-5` Gender Identity, `76690-7` Sexual Orientation and `90778-2` Personal pronouns - Reported — and **THO publishes nothing for it**: no `ValueSet/v2-0820`, and nothing anywhere carrying its value set OID `2.16.840.1.113883.21.480`. So this is a genuine first publication. The question the ruling settles is not _whether_ to publish but _where_. This guide had been writing it to `ValueSet/v2-0820`, a canonical constructed from the table number because nothing else was available. The codes are LOINC's, so no CodeSystem is involved either way. A related defect is recorded separately in `esc-full-name-copy-paste`: the chapter's Full Name for this table's code system reads “Personal Pronouns Code System”, copied from table 0822.

<a id="esc-0823-multi-system-compose"></a>

### Table 0823's value set draws on three code systems, and the chapter says which code comes from which

**Tables:** 0823  
**Answered by:** V2 Management — Written review, 2026-11-05

**Ruling:** The content logical definition correctly pulls codes from three code systems and this is fine. A value set is not restricted to one code system.

**Effect here:** 0823 stops routing `needs-decision` and publishes `ValueSet/v2-0823` as a first publication at 1.0.0, composing over all three declared systems with each of the five codes placed under the system its own comment names. No CodeSystem is written: all three systems belong to other authorities.

`0823` _Sexual Orientation_ declares three code systems — SNOMED CT, FHIR `DataAbsentReason` and V3 `NullFlavor` — and prints five codes. This guide was emitting nothing, on the grounds that the chapter does not state which system each code belongs to. **That reading was wrong, and this item replaces it.** Drawing a value set from several code systems is ordinary FHIR and this guide builds multi-system composes elsewhere. Nor is the attribution actually missing: each of the five rows carries it in its own comment. Three SNOMED codes say “the HL70396 code for this code is ‘SCT’”; `asked-declined` says it is drawn from FHIR DataAbsentReason and names the canonical; `UNK` says it is drawn from V3 NullFlavor and names that canonical. The information the writer said was absent was in the grid it had already read. The sister item `esc-0823-not-in-tho` records the separate observation that THO publishes no `ValueSet/v2-0823`; that remains true, and is why this is a first publication.

<a id="esc-0467-oce-modifier-edit"></a>

### Table 0467's code system is an OCE arc OID that THO does not yet register

**Tables:** 0467  
**Answered by:** V2 Management — Written review, 2026-11-05

**Ruling:** A Jira ticket has been raised to create an external code system record for this code system. Its URL and OID will be the ones Chapter 2C already lists. Publish the value set over that canonical with a content logical definition of all codes from the system.

**Effect here:** 0467 stops routing `needs-decision` and publishes `ValueSet/v2-0467` as a first publication at 1.0.0, composing over all codes from `CodeSystem/v2-0467`, with the chapter's own description. **The reviewer offered a fuller description** — “The CMS I/OCE edit codes reported against a HCPCS or CPT modifier on a claim line, as listed in the _Modifier edit return buffer_ row of the Edit Return Buffer Table in the I/OCE Specifications for the applicable release” — which is more informative than the chapter's “Value Set of codes that specify the edits of the modifiers for each line or HCPCS/CPT.” **The chapter's text is kept for now**, because this guide carries Chapter 2C's descriptions as published and replacing one is a deviation that needs its own decision. The offered text is recorded here so adopting it is a one-line change if that is wanted. **No CodeSystem is written** — the content is CMS's. Until the THO record is created the value set composes over a canonical that does not yet resolve, which is a known and accepted interim state rather than a defect.

`0467` _Modifier Edit Code_ declares the code system `cms-OCEModifierEditCode-cs` at `http://terminology.hl7.org/CodeSystem/v2-0467` with OID `2.16.840.1.113883.6.301.10`, publishes no codes, and gives its content logical definition as “all codes”. The writer reported it blocked because a table that owns its code system but lists no codes cannot yield a complete CodeSystem. **The table does not own that code system.** The OID sits in the same CMS Outpatient Code Editor arc as 0458's `…6.301.9`, and the codes are CMS's, published in the I/OCE specification rather than in Chapter 2C. Neither OID resolves to a canonical in the THO 7.3.0 snapshot. The difference from 0458 and 0459 is that a Jira ticket has been raised to create the external code system record for this one, and it will carry the URL and OID Chapter 2C already prints — so the canonical this guide composes over is known in advance and will resolve once the record lands.

<a id="esc-0956-no-stable-home"></a>

### Table 0956's value set exists only in a withdrawn FHIR draft and a code repository being decommissioned

**Tables:** 0956  
**Answered by:** Project lead — Review of the outstanding issues, 2026-11-30

**Ruling:** Defer 0956. It is not part of this IG; record it for a future Jira ticket.

**Effect here:** 0956 is withheld by ruling (`RULED_SUPPRESSIONS`) instead of sitting as the guide's only needs-decision table. Jira J24 publishes its value set once TSMG settles where PHIN VADS content goes (see also J6).

`0956` _Job Supervisory Level or Pay Grade_ declares the code system `PHOccupationalDataForHealthODH` and gives its content logical definition as “unspecified”, which is not a shape this guide can build. THO publishes no `ValueSet/v2-0956` and no obvious equivalent. **Two candidate value sets exist and neither is a durable home.** One is `valueset-supervisory-level-odh-us`, published in **FHIR 3.3 (2018May)** — a draft ballot snapshot, not a released FHIR version, and not a canonical anything should be bound to today. The other is a PHIN VADS value set at OID `2.16.840.1.114222.4.11.7613`; **PHIN VADS is being decommissioned by the CDC**, so everything hosted there is of uncertain future. Pointing this guide at either would be binding V2.9.1 content to a location that is known in advance to be going away. That is worse than publishing nothing, because a dead pointer in a published IG is harder to retract than an acknowledged gap.

<a id="esc-0962-already-in-tho"></a>

### Table 0962 resolved itself when a cached package appeared, which is a reproducibility problem rather than a ruling

**Tables:** 0962  
**Answered by:** This project — Build reproducibility work, readiness item A3, 2026-11-10

**Ruling:** Yes. The FHIR core package is pinned and vendored. It was never a question for a committee — the ask said so — and it is recorded here because the finding was raised here.

**Effect here:** The 448 `CodeSystem-*.json` files of `hl7.fhir.r5.core#5.0.0` are vendored in `fhir-r5-core/` with the package manifest beside them, and `code_system_directories` reads that copy instead of `~/.fhir/packages`. There is deliberately **no fallback** to the cache: a fallback would restore the same silent drift the first time the vendored copy went missing. The package name, version and date now appear as `fhirCore` in `tho-fill-report.json`, so a change of input shows up as a change in the report rather than as an unexplained change in the corpus. Five tests hold it: that the vendored copy is read, that the publisher's cache is not, that THO still outranks it, that the version is recorded, and that a missing copy is reported rather than assumed. Verified neutral — all 821 XML files are byte-identical across the change, and `0962` keeps publishing `ValueSet/v2-0962`, now because a pinned input says so rather than because a build happened to download something.

`0962` _Device Status_ routes `needs-decision` because its code system block gives a FHIR core _page_ URL, `http://hl7.org/fhir/codesystem-device-status.html`, and an OID `2.16.840.1.113883.4.642.1.200` that nothing in THO or FHIR core resolves. So the writer cannot say what the value set composes over and emits nothing. **THO nevertheless publishes `ValueSet/v2-0962`**, active at 3.0.0, carrying this table's value set OID `2.16.840.1.113883.4.642.3.209` and composing over `http://hl7.org/fhir/device-status` — the real canonical the chapter's page link was pointing at. The artifact exists, it is correct, and nothing about it is in doubt. **There is a loose end in this repository because of it.** `vs-v2-0962.xml` is tracked and staged from an earlier run, when the table still routed to an artifact. It is byte-equivalent in substance to THO's. Nothing prunes it, because the prune deliberately removes only the exact paths of suppressed tables — a broader sweep would be wrong under `--table`. So the writer warns about it on every run, and it is the only artifact in the IG that no route accounts for.

<a id="esc-gp2-oce-siblings"></a>

### Four more GP2 tables look like CMS I/OCE content and are published as though HL7 owned them

**Tables:** 0466, 0468, 0469, 0470  
**Answered by:** Project lead — V2 Management call, 2026-12-04

**Ruling:** No reply from the Financial Management WG, so the conservative approach from a UTG standpoint: the code systems and value sets of 0466, 0468, 0469 and 0470 stay as they are, and a Jira item reviews them downstream of the Pro Forma work.

**Effect here:** Nothing published changes. Jira item J25.

Between 2026-11-05 and 2026-11-06 four tables in the GP1/GP2 pair were realigned as CMS Integrated Outpatient Code Editor content: `0458`, `0459`, `0460` and `0467`. Each now publishes a value set over an external code system record CMS owns, and `0460` stopped minting a v2 CodeSystem it never should have had. **A sweep of the corpus for I/OCE and APC references found four more tables in the same segment that were not part of that batch**, all stewarded by FM, all `Type: User`, all with `all codes` content logical definitions over canonicals this guide or UTG constructed: `0466` _Ambulatory Payment Classification Code_ (GP2-7), `0468` _Payment Adjustment Code_ (GP2-9), `0469` _Packaging Status Code_ (GP2-10) and `0470` _Reimbursement Type Code_ (GP2-12). **The evidence is not equally strong across the four.** `0468`'s own code displays name I/OCE return-buffer concepts — “payment adjustment applies to APC (status indicator G)”, “(status indicator H)”, “(status indicator J)”, and “specific list of HCPCS codes”. `0470`'s codes are APC payment categories outright: `OPPS`, `Pckg`, `Lab`, `Thrpy`, `Mamm`, `PartH`. `0466` is APC by name and its description says “the derived Ambulatory Payment Classification (APC) code”. `0469` is the weakest: the inference is field adjacency rather than content, and nothing in its own text names CMS or the I/OCE. **For comparison, the precedent that makes this worth asking:** `0460`'s code system description had said the codes specify “the OCE status of the line item” all along, and the table was still being published with a freshly minted HL7 canonical. The same mistake, if it is one, would not announce itself in these four either.

<a id="esc-0460-oce-realignment"></a>

### Table 0460's codes are CMS I/OCE content, and this guide was minting an HL7 code system for them

**Tables:** 0460  
**Answered by:** V2 Management — Written review, 2026-11-06

**Ruling:** Align 0460 with the other I/OCE tables. The codes are CMS's Line-item Denial or Rejection Flag. The external metadata record URL is `CodeSystem/oce-denial-or-rejection-flag`. Publish the value set over that canonical with the supplied description, and stop minting a v2 CodeSystem.

**Effect here:** `CodeSystem/v2-0460` is withdrawn and its file pruned, so **this guide now mints no CodeSystem canonical anywhere in the corpus**. `ValueSet/v2-0460` is rewritten to compose over the CMS canonical, carrying the description supplied with the ruling. The chapter's three codes — 0, 1 and 2 — are no longer published as HL7 concepts. Like 0458 and 0459, the canonical does not resolve until THO creates the record, which is waived in a test that must be deleted when it lands. This answers the 0460 half of `esc-0460-user-defined-mint`; the principle that item asks about is untouched and stays open against 0093.

`0460` _Denial or Rejection Code_ was the **last table in the corpus for which this guide minted a brand-new CodeSystem canonical**. The chapter names a code system, `denialOrRejectionType`, and gives an OID but no URI, so the writer fell back to constructing `CodeSystem/v2-0460` and publishing the chapter's three codes under it as HL7 content. **The evidence that they are not HL7's was in the chapter the whole time.** Its own code system description reads “Code system of concepts specifying the **OCE status of the line item**. Used in HL7 Version 2.x messaging in the GP2 segment.” The codes are the CMS Integrated Outpatient Code Editor's Line-item Denial or Rejection Flag, published in the I/OCE specification with each quarterly release. The table sits at GP2-5, among the I/OCE siblings 0458, 0459 and 0467. This is the same shape as `esc-0895-wrong-system-url` and the 0458/0459 pair: a code system belonging to another authority, reached through an identifier the chapter printed without a URL, and a fallback that quietly asserted HL7 ownership instead of reporting that it could not tell.

<a id="esc-0960-duplicate-of-fhir-core"></a>

### Table 0960 would have duplicated the FHIR core data-absent-reason value set

**Tables:** 0960  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** This guide should not create a value set for 0960. Chapter 2C says the correct value set is FHIR core's `data-absent-reason`, and that is correct.

**Effect here:** `ValueSet/v2-0960` is withheld through `RULED_SUPPRESSIONS`. Nothing else changes: the concept domain is unaffected and the chapter's own pointer to the core value set now stands unopposed.

Chapter 2C gives table 0960's Value Set URI as `http://hl7.org/fhir/ValueSet/data-absent-reason` — FHIR core's own value set, not a v2 canonical. This guide was nonetheless writing `ValueSet/v2-0960` as a first publication at 1.0.0, composing over `CodeSystem/data-absent-reason`: the same code system the core value set draws on, at a canonical the chapter never asks for. **Unlike 0954 and 0957 there is no identifier collision forcing the issue** — nothing in the THO snapshot carries 0960's value set OID `2.16.840.1.113883.4.642.3.5`. The reason not to publish is simply that the chapter names the right value set and a second one would compete with it.

<a id="esc-0954-cld-exclude"></a>

### Table 0954's logical definition would include an abstract concept THO's equivalent excludes

**Tables:** 0954, 0957  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled by `esc-0954-0957-duplicate-of-v3` (2026-10-15). THO's `v3-WorkScheduleODH` is used, so this guide writes no 0954 value set whose definition could lack the exclusion.

**Effect here:** None. No 0954 value set is written.

Both tables define their value set as a subtree of `v3-ObservationValue`. 0957 _Employment Status_ says it in two clauses — _Include codes … where concept is-a `_EmploymentStatus`_, then _Exclude codes where code = `_EmploymentStatus`_. That second clause matters: in FHIR, an `is-a` filter includes the concept it is rooted at, and `_EmploymentStatus` is an abstract grouper that should never be sent in a message. The exclusion is what makes the value set mean “the actual statuses”. **0954 _Work Schedule_ has the include clause and no exclude clause**, so read literally its value set contains the abstract `_WorkSchedule` grouper. THO's own `ValueSet/v3-WorkScheduleODH` **does** exclude it, and is otherwise identical to 0957's shape. So either the chapter dropped a clause from 0954, or the two tables genuinely differ — and nothing in the text says which. This project builds what the chapter says, so **the generated `ValueSet/v2-0954` currently has no exclude** and differs from THO on exactly this point. **There is a second line of defence, and it is the reason this is worth stating carefully rather than simply fixing.** Both groupers carry `notSelectable = true` as a concept property in THO's `CodeSystem/v3-ObservationValue` — verified on both `_WorkSchedule` and `_EmploymentStatus`. A terminology server that honours that property will keep the abstract concept out of the expansion whether or not the value set excludes it, which makes the exclude clause _optional_ rather than load-bearing. But `notSelectable` is an advisory property, and honouring it in expansion is a matter of server implementation rather than something the value set can require. An explicit exclude does not depend on any server behaviour; relying on the property does.

<a id="esc-domain-example-codes"></a>

### Where should a concept domain’s example codes live?

**Tables:** 0093, 0340, 0451  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** Yes, concept domains should carry their example codes, in the definition, the way ActAppointmentType's definition lists its examples. Codes with definitions are fine. Collate every case in one place for review.

**Effect here:** The example codes Chapter 2C prints for concept-domain-only tables are appended to the concept domain's definition under an Examples heading, in ActAppointmentType's format. The cases are listed together for review.

These three tables are declared _Concept Domain Only_ and yet each publishes a small set of codes — three, two and one respectively. That is not a contradiction: the V3 requirements for declaring a concept domain **call for example codes**, so the tables are conforming. It does leave the codes with nowhere obvious to go. A concept domain is not a code system, so the examples cannot be concepts; and a domain is bound with an extension on the binding rather than through a value set, so there is no value set to put them in either. **No CodeSystem and no ValueSet is minted for any of the three**, and nothing in THO or UTG carries one today, so nothing has to be unpicked whichever way this goes.

<a id="esc-tables-that-should-be-domains"></a>

### Table 9999 is a placeholder occupying a table number

**Tables:** 9999  
**Answered by:** V2 Management — V2 Management call, 2026-10-15

**Ruling:** Do not put 9999 in this IG at all.

**Effect here:** 9999 is excluded at the corpus boundary through `EXCLUDED_SECTIONS`, so it reaches no page rather than being routed `nothing-to-write` and mentioned on several. **It had been reaching the published IG three times over** — the table index, the ledger and the open-items register — because the writer reported it as a table with nothing to write rather than as something that is not a table. Excluding it at the boundary is what makes the ruling hold for pages added later. **The condition the ruling depended on was checked first.** Nothing in the V2.9.1 standard binds to 9999: a scan of every `tableBinding` in the extracted segments and data types found 1,187 bound fields across 731 distinct tables and no reference to it. The same scan finds 7 bindings to withdrawn table 0010 and 1 to 0188, so it does detect bindings to dead tables where they exist. The placeholder remains a defect in the published chapter, which is a matter for Chapter 2C rather than for this guide.

**This item covered three tables. 0010 and 0188 have both since been withdrawn — see `esc-0010-withdrawn` and `esc-0188-withdrawn` — leaving only 9999. What follows is the original finding, which measured all three together.** Of the 799 sections in Chapter 2C, exactly three declare no concept domain, no code system, no value set and no codes. `0010` _Physician ID_ and `0188` _Operator ID_ are User tables whose descriptions end “No suggested values” — they are site-defined identifiers, and were arguably never code tables. **One measurement turns that judgement into a fact.** Of the 799 sections only **three** carry no concept domain block at all, and of the **149** tables whose description says “No suggested values”, **147 carry one**. The two that do not are 0010 and 0188. The chapter supplies a concept domain for every peer of these two and omitted it for exactly these two, so the omission is an outlier rather than the house style for site-defined identifiers. `9999` _Placeholder Table Representation_ is not a table at all: it carries the literal placeholder strings `noObject` and `noDescription`, the same markers that appear in the two concept-domain-only tables. **Checked against both THO and the UTG repository: there is no CodeSystem and no ValueSet for any of the three.** Nothing has been minted for them and nothing needs to be withdrawn.

<a id="esc-0010-withdrawn"></a>

### Table 0010 _Physician ID_ carries no terminology and is withdrawn

**Tables:** 0010  
**Answered by:** V2 Management — V2 Management call, 2026-10-09

**Ruling:** Table 10 goes away, and any terminology bindings to table 10 will be removed as v2+ is prepared.

**Effect here:** Nothing changes in the vocabulary IG: this guide already writes no artifact for 0010 and routes it `nothing-to-write`, so there is nothing to suppress and no artifact to withdraw. **The work the ruling creates is in the v2+ IG, not here** — removing the bindings that name table 0010 in `input/sourceOfTruth/segment/` and the segment intros that document them. That is the structural workstream's to do, and it is recorded here because this register is where the ruling arrived. The companion finding for **0188**, the only other table of this shape, is **not** answered by this ruling and stays open as `esc-tables-that-should-be-domains`.

Table 0010 is one of three sections in Chapter 2C that declare no concept domain, no code system, no value set and no codes. It is a `User` table whose description ends “No suggested values” — a site-defined identifier that was arguably never a code table. The omission is an outlier rather than house style: of the 149 tables whose description says “No suggested values”, **147 carry a concept domain block**. The two that do not are 0010 and 0188. Neither THO nor the UTG repository has a CodeSystem or a ValueSet for it, so nothing was ever minted and nothing needs withdrawing from THO. **What it does have is bindings.** Fields across several segments — PV1, IN3, SCD and others — still name table 0010 in the source of truth, and those bindings point at a table that is about to stop existing.

<a id="esc-0188-withdrawn"></a>

### Table 0188 _Operator ID_ carries no terminology and is withdrawn

**Tables:** 0188  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** Same situation as table 0010: the table goes away, and terminology bindings to it are removed as v2+ is prepared.

**Effect here:** Nothing changes in the vocabulary IG. This guide already writes no artifact for 0188 and routes it `nothing-to-write`, so there is nothing to suppress and no artifact to withdraw. **The work is in the v2+ IG**, removing the bindings that name table 0188, and belongs to the structural workstream exactly as 0010's does. `esc-tables-that-should-be-domains` now covers only 9999, which was never a table and is not answered by either ruling.

The companion of `esc-0010-withdrawn`, and ruled on the same way. 0188 is one of three sections in Chapter 2C that declare no concept domain, no code system, no value set and no codes. It is a `User` table whose description ends “No suggested values” — a site-defined identifier that was arguably never a code table. The omission is an outlier rather than house style: of the 149 tables whose description says “No suggested values”, **147 carry a concept domain block**. The two that do not are 0010 and 0188. Neither THO nor the UTG repository has a CodeSystem or a ValueSet for it, so nothing was ever minted and nothing needs withdrawing from THO. **As with 0010, what it does have is bindings** that name the table in the source of truth and will point at a table that no longer exists.

<a id="esc-0292-cdo-contradiction"></a>

### Table 0292 _Vaccines Administered_ is flagged concept domain only and names a code system in the same section

**Tables:** 0292  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Confirmed. 0292 is a real table, routed value set only, its value set composing over `http://hl7.org/fhir/sid/cvx`, consistent with 0227. The `Concept Domain Only: yes` flag is the error. No `CodeSystem/v2-0292` is minted.

**Effect here:** The tentative override (ADR-0011) becomes a ruled reclassification: 0292 moves from `TENTATIVE_OVERRIDES` to `RULED_RECLASSIFICATIONS`. The published value set does not change. This guide no longer has any un-ruled deviations.

The concept domain block sets `Concept Domain Only: yes`. The table metadata grid a few lines further down gives `Full Name: Vaccines Administered Code System` and `URI: http://hl7.org/fhir/sid/cvx`. Both are in the published section and they cannot both be acted on: a concept domain has no code system and no value set, and a table that prints a code system canonical is not a concept domain. **Four independent signals say the grid is right and the flag is wrong** — and that the code system belongs to the CDC rather than to HL7. **One:** THO publishes `ValueSet/v2-0292`, `status: active`, and its entire compose is a single bare include of `http://hl7.org/fhir/sid/cvx` — exactly the canonical the chapter prints. **Two:** `NamingSystem/CVX` registers table 0292's own table OID, `2.16.840.1.113883.12.292`, against that URI, and calls the URI the “official canonical URL going forward”. THO's own registry ties the table OID and the CDC code system together. **Three: the sibling table is answered the other way.** `0227` _Manufacturers of Vaccines (MVX)_ is the other half of the same CDC vaccine pair — same steward (OO), the same PHIN VADS prose in its description, the same `Full Name`-plus-`URI` shape in its table grid — and it is flagged `Concept Domain Only: no`. It is published, as a value set over `http://hl7.org/fhir/sid/mvx` resolved through `NamingSystem/MVX`, which is ADR-0008 D8. Two halves of one pair should not be classified differently. (The chapter also types 0227 _Imported_ and 0292 _External_, which is a further inconsistency between them rather than a reason for the difference.) **Four:** of the 14 tables Chapter 2C types `External`, **not one** resolves to a code system of its own. Setting 0292 aside, six are concept domain only, three cannot be settled mechanically, and every one of the four this guide writes a resource for — 0820, 0952, 0955, 0958 — is value set only over somebody else's system. 0292 fits that shape exactly.

<a id="esc-0567-0568-deprecation"></a>

### Chapter 2C deprecates tables 0567 and 0568 — does anything in THO get deprecated with them?

**Tables:** 0567, 0568  
**Answered by:** V2 Management — V2 Management call, 2026-09-23

**Ruling:** Tables 0567 and 0568 should never have been created. Their value sets will be retired, but not by this IG and not as part of this load: a separate Jira ticket will be raised against THO to retire `ValueSet/v2-0567` and `ValueSet/v2-0568`. This IG is to do nothing with them.

**Effect here:** This guide stops publishing both value sets. It had been publishing them at 4.0.0 against THO's 3.0.0 — an increment earned only by adding display text to codes THO leaves bare — so the guide was minting a new version of two artifacts it has now been told to leave alone. Suppression is recorded in `write_utg_xml.py`'s `RULED_SUPPRESSIONS` and the two tables are reported as `suppressed-by-ruling`, so the guide says why they are absent rather than being silently short of two artifacts. **Question (2) of the ask is not answered and survives this ruling:** whether the enumerated subset is intended, or whether these should be an intensional reference to the UCUM units for the quantity. It applies to the live replacements 0929 and 0930, which this guide does publish — carrying byte-identical code lists to the two tables being retired. It is now asked against those two tables as its own item.

Both table descriptions say so outright: _“Note this table has been deprecated and is replacaced by table 0929”_ for Weight Units, and the same sentence naming 0930 for Volume Units. (The misspelling is the chapter's.) But the deprecation was recorded in prose only, and nothing downstream reflects it. **The value sets were not deprecated.** THO publishes `ValueSet/v2-0567` and `ValueSet/v2-0568` as live resources alongside `v2-0929` and `v2-0930`, none of them carrying a deprecation marker, and this project reproduces all four. So a consumer reading THO cannot tell that two of the four are superseded. **The chapter contradicts itself on identity.** Table 0567 prints its own value set URI as `http://terminology.hl7.org/ValueSet/v2-0929` and 0568 prints `…/v2-0930` — the replacement's canonical, not its own. Under the rule that a canonical URL is an identifier and THO's existing one wins, this project publishes them at `v2-0567` and `v2-0568`, which is why no collision occurred. Had the chapter's printed URI been honoured, two pairs of resources would have claimed the same canonical. **Separately, the contents do not match the description.** 0568's concept domain is “the domain of possible values of units of measure that are used to specify volume” and its code system is UCUM, but it enumerates three codes; 0567 enumerates four. These are a small subset of the UCUM units for the quantity, so the CLD and the description promise a great deal more than the value set delivers.

<a id="esc-0567-0568-representation"></a>

### Deprecating a V2 value set in THO has no established representation, and would be a first

**Tables:** 0005, 0567, 0568, 0929, 0930  
**Answered by:** V2 Management — V2 Management call, 2026-09-23

**Ruling:** Both halves are settled, and neither lands on this IG. The 0567/0568 retirement goes to THO as a separate Jira ticket, so no deprecation needs representing here. For table 0005, the value set stays and the code system is correctly retired already; this IG will not link the value set and should not inform any change to it.

**Effect here:** Nothing is published differently on account of 0005 — the guide was already neither altering nor linking `ValueSet/v2-0005`. What changes is that this is now a decision rather than an omission. The representation question the item was really about — whether marking a THO value set deprecated would need `standards-status = deprecated`, the first use of that code in THO's history, plus a `relatedArtifact` successor pointer — is **not answered, only avoided**. The Jira ticket that retires 0567 and 0568 will meet it again, because `retired` still says something stronger than the facts: the UCUM codes in those value sets remain valid and are still sent. **Recorded here because the next person to need it should not have to rediscover it.** So are the two findings about THO's own records that no ruling touched: `CodeSystem/v2-tables` carries the replacements' canonicals as 0567's and 0568's own `v2-vs-uri`, and the value set OIDs `…21.452` and `…21.453` each sit on two artifacts at once.

The item above asks whether THO should deprecate the two tables Chapter 2C deprecates. This one is about what that would actually require, because the mechanism is not sitting there ready to be used. **There is no CodeSystem to mark.** None of the four tables in this family — 0567 and 0568 and their replacements 0929 and 0930 — has a CodeSystem in THO or here. All four are value sets enumerating a handful of codes from UCUM, which belongs to somebody else. So `ValueSet.status` is the only status the artifact has, and FHIR's `PublicationStatus` offers exactly `draft`, `active`, `retired` and `unknown`. There is no `deprecated` in it. `retired` is available but says something stronger and different: the codes in these value sets are valid UCUM units and are still sent. **THO's one artifact-level mechanism has never carried this value.** The `structuredefinition-standards-status` extension appears **53 times** in the snapshot, on 53 different resources, and every single one of them says `trial-use`. The `deprecated` code is defined in `CodeSystem/standards-status` and is perfectly bindable — it has simply never been used. So the representation that matches the facts here — `standards-status = deprecated` with `.status` left `active`, because the codes remain valid — would be the **first use of that code in THO's history**. That is a precedent, not a data entry. **A successor pointer needs a third element again.** R5's ValueSet has no `replacedBy`. The available shape is `relatedArtifact` with `type = successor` aimed at `v2-0929` and `v2-0930`, and nothing in the snapshot does that for a v2 value set either. **Worth recording: the replacement-canonical confusion is inside THO as well, not only in the chapter.** The item above notes that Chapter 2C prints the replacement's canonical as 0567's own URI. THO's `CodeSystem/v2-tables` does the same thing: entry `0567` carries `v2-vs-uri` = `http://terminology.hl7.org/ValueSet/v2-0929` and entry `0568` carries `…/v2-0930`, while both also carry the comment “replaced by 0929” and “replaced by 0930”. The index knows the tables were replaced and has overwritten their identity with their replacements' instead of recording the relationship. The value set OIDs are shared outright: `2.16.840.1.113883.21.452` is the identifier on both `ValueSet/v2-0567` and `ValueSet/v2-0929`, and `…21.453` on both `v2-0568` and `v2-0930` — two more instances of one OID on two artifacts.

<a id="esc-0929-0930-enumerated-subset"></a>

### Do the UCUM weight and volume value sets mean the handful of codes they list, or the UCUM units for the quantity?

**Tables:** 0929, 0930  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** No, the short lists are wrong. The value sets should filter UCUM for the intended units.

**Effect here:** ValueSet/v2-0929 is every UCUM unit comparable to g, and ValueSet/v2-0930 every unit comparable to L, replacing the short enumerations.

This is the half of the 0567/0568 question that the 2026-09-23 ruling did not reach. That ruling retires 0567 and 0568, which removes them from this guide — but it leaves the same question standing against their live replacements, which this guide does publish. **The replacements carry byte-identical code lists to the tables being retired.** 0929 enumerates the same four codes as 0567 — `[lb_av]`, `[oz_av]`, `kg`, `g` — and 0930 the same three as 0568: `l`, `[pt_us]`, `ml`. So retiring the old pair does not retire the question; it moves it. **The description promises more than the value set delivers.** 0930's concept domain is “the domain of possible values of units of measure that are used to specify volume” and its code system is UCUM, which has a great many volume units. Three are enumerated. A sender needing centilitres, fluid ounces or cubic centimetres finds them absent from a value set whose description says it covers the quantity. Whether that is a deliberate interoperability constraint — a short list implementers can actually support — or an accident of how the table was first populated is not something this project can determine from the chapter.

<a id="esc-0823-not-in-tho"></a>

### Table 0823 _Sexual Orientation_ draws on three code systems and has no value set in THO

**Tables:** 0823  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled by `esc-0823-multi-system-compose` (2026-11-05). 0823 is a live commitment, and its value set is published as a first publication composing from its three code systems.

**Effect here:** None beyond that ruling.

The table is `Type: HL7-EXT`, stewarded by PA, and declares three code systems — SNOMED CT, `DataAbsentReason` and `NullFlavor`. Drawing a value set from three code systems is perfectly normal, and the table does print its five codes. **What is missing is the value set itself: THO publishes no `ValueSet/v2-0823`.** The writer cannot proceed because the chapter does not state which of the three declared systems each code belongs to, so it emits nothing. The pattern is worth noting: this is the sister table to `0821` _Gender Identity_, built the same way and recorded above for having its grid emptied in publication. Both are Gender Harmony Project material. The plausible reading is that both were entered into Chapter 2C in anticipation of a V2 implementation that was subsequently not carried through — which would explain why one lost its codes and the other never got a value set in THO.

<a id="esc-0459-unresolvable-oid"></a>

### Tables 0458 and 0459 name a CMS code system by an OID that THO does not yet register

**Tables:** 0458, 0459  
**Answered by:** V2 Management — Written review, 2026-11-06

**Ruling:** The codes for both tables come from the CMS Integrated Outpatient Code Editor specification, which CMS defines and maintains. Jira tickets have been raised to create external code system records in THO: `CodeSystem/oce-edit-codes` for 0458, and `CodeSystem/oce-reimbursement-action-codes` for 0459. Publish a value set for each over its canonical, with the supplied description. Create no CodeSystem for either, and extract nothing from the I/OCE specification PDF — the canonical from the THO record is all that is needed.

**Effect here:** Both tables stop routing `needs-decision` and publish `ValueSet/v2-0458` and `ValueSet/v2-0459` as first publications at 1.0.0, each composing over all codes from its own external canonical. Both carry a description supplied with the ruling rather than the chapter's, naming the I/OCE table the codes come from — a stated deviation from fidelity, because a value set that enumerates nothing has only its description to tell a reader what is in it. **Both compose over canonicals that do not resolve yet**, which is recorded on each entry and waived in a test that has to be deleted when the THO records land. The four codes Chapter 2C lists for 0459 are not written into the compose: 'all codes' of an external system is the whole system.

`0458` _OCE Edit Code_ and `0459` _Reimbursement Action Code_ both declare the code system `cms-OCEEditCode-cs`, identified solely by OID `2.16.840.1.113883.6.301.9` with no URI. 0459 is an External table stewarded by FM and prints four codes; 0458 prints none. **Neither THO nor the FHIR core packages resolve that OID to a canonical URL**, so there is no way to say what code system the four codes belong to. The writer therefore emits nothing for either table — not a CodeSystem, not a ValueSet. Note the reviewer's separate reading that this table may be better modelled as a concept domain, which would dissolve the question rather than answer it.

<a id="esc-0460-user-defined-mint"></a>

### What should a user-defined table produce? Three of them were treated three different ways

**Tables:** 0093  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. Both minted canonicals are gone (0411 by `esc-0411-concept-domain-only`, 0460 by `esc-0460-oce-realignment`), and the remaining case, 0093's Y and N, is covered by `esc-domain-example-codes` (2026-11-20): they are carried as examples in the ReleaseInformation concept domain.

**Effect here:** None. This guide mints no CodeSystem canonical anywhere.

`0460` _Denial or Rejection Code_ and `0411` _Supplemental Service Information Values_ are the **only two tables in the whole chapter** for which this project mints a new CodeSystem canonical — every other code-bearing table either reuses a THO canonical or draws on another authority's code system. Both are `Type: User`. A user-defined table is by definition a set of suggested values that an implementation is expected to replace, so minting `CodeSystem/v2-0460` publishes suggestions with the authority of a standard code system. **The chapter is not consistent about this.** Compare `0093` _Release Information_, also `Type: User`, which is declared concept-domain-only and so produces no code system and no value set at all — even though it lists `Y` and `N` in its grid. Three user tables, three outcomes: 0460 and 0411 get minted resources, 0093 gets nothing. Nothing in the chapter explains the difference. 0411 additionally has the defect already recorded above — the chapter prints a canonical for a resource that does not exist — and is a mess independent of this question.

<a id="esc-0411-concept-domain-only"></a>

### Table 0411 _Supplemental Service Information Values_ is concept domain only

**Tables:** 0411  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** Table 0411 should be concept domain only, so no code system and no value set.

**Effect here:** Both `CodeSystem/v2-0411` and `ValueSet/v2-0411` are withheld. This removes one of the two minted canonicals, and with it the defect that the chapter prints a canonical for a resource that does not exist — it now does not exist here either, deliberately. **The chapter's two codes, `NDBS` and `CG`, are no longer published as concepts anywhere.** That is what the ruling asks for and it is worth stating plainly, because it is content the chapter prints and this guide now does not. The concept domain is unaffected. **0460 and 0093 are not answered by this ruling** and stay open on `esc-0460-user-defined-mint`. The original finding asked for the three to be treated alike; this ruling moves 0411 to the same outcome as 0093, which leaves **0460 as the only minted canonical in the corpus** and makes it more of an outlier than it was, not less.

Split from `esc-0460-user-defined-mint`, which asks what a user-defined table should produce across three tables; 0411 has been answered and 0460 and 0093 have not. 0411 was one of only **two** tables in the whole chapter for which this guide minted a new CodeSystem canonical — every other code-bearing table either reuses a THO canonical or draws on another authority's code system. THO has no CodeSystem and no ValueSet for it, so both resources were first publications. The table is `Type: User` and lists two codes, `NDBS` and `CG`. It also carries the defect recorded under `esc-retain-known-errors`: the chapter prints a canonical for a code system resource that does not exist.

<a id="esc-0725-missing-uri"></a>

### Table 0725 _Mood Codes_ omits the URI of the v3 code system it draws from

**Tables:** 0725  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** THO's current ValueSet/v2-0725 is correct as it stands and is left as is. This guide includes no update to table 0725, which jettisons the code EXP. The goal is to fix what can be fixed; an intractable item may simply be left out of this IG.

**Effect here:** ValueSet/v2-0725 is withheld through RULED_SUPPRESSIONS, so THO's 3.0.0 stands, with EXPEC and the correct v3-ActMood system URI. The chapter's missing URI is a Chapter 2C defect only.

The table's code system block gives a symbolic name `actMood`, a description of `tbd`, and OID `2.16.840.1.113883.5.1001` — and **no URI field at all**. The codes are v3 ActMood codes, not v2 codes; THO's own `ValueSet/v2-0725` draws them from `http://terminology.hl7.org/CodeSystem/v3-ActMood`. **The output is already correct**, because the OID the chapter does print resolves through THO to exactly that URL, so the writer emits a value set only and points it at the v3 code system. Recorded because the defect is in the published chapter and will mislead anyone reading it directly: a reader sees a code system with no URI and a description of `tbd`, with nothing to indicate the codes are v3. It also means the correct result here depends entirely on OID resolution succeeding.

<a id="esc-0340-code-grid-misuse"></a>

### Table 0340's code grid lists code systems, not codes

**Tables:** 0340  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: this is a defect in Chapter 2C's text only and changes no published resource. This guide cares about what goes into THO, not Chapter 2C as a document (stance of 2026-11-20).

**Effect here:** None. 0340 is concept-domain-only; its two rows are carried as examples in the ProcedureCodeModifier concept domain under `esc-domain-example-codes`.

`0340` _Procedure Code Modifier_ is declared concept-domain-only, so this project writes nothing for it and nothing is blocked. But its code grid is not empty: it holds two rows, `CPTM` “CPT Modifier Code” and `HPC` “CMS (formerly HCFA) Procedure Codes (HCPCS)”, both with long comments citing the publishing body. **These are identifiers of external code systems, not concepts in a code system of the table's own.** The chapter is using the code grid for two incompatible purposes without distinguishing them, which is a trap for anyone generating resources from it mechanically — a naive reading mints a code system whose concepts are the names of other code systems. If the intent is that a procedure code modifier is drawn from CPT or HCPCS, those are external code systems that may warrant external code system records in THO.

<a id="esc-heading-styles"></a>

### Two table headings are styled `Normal` instead of `Heading 3`

**Tables:** 0685, 0767  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: this is a defect in Chapter 2C's text only and changes no published resource. This guide cares about what goes into THO, not Chapter 2C as a document (stance of 2026-11-20).

**Effect here:** None.

Both tables are consequently absent from the document's own table of contents, and both were invisible to extraction until they were special-cased. Their content is complete and is extracted in full; the defect is in the styling of the published document. Recorded here for completeness — it is the smallest item on this list and needs nothing from this project.

<a id="esc-tho-dangling-value-sets"></a>

### Withdrawn — the “dangling” value sets are not dangling

**Tables:** 0456, 0895  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** The current content logical definitions are right. THO does publish the URIs of these external code systems as `http://terminology.hl7.org/CodeSystem/v2-0350` and `…/v2-0351`, per its external code systems page.

**Effect here:** Nothing is published differently and nothing needed repairing. What changes is the record: this finding claimed four unexpandable value sets and there are none. The writer's `RULED_RECLASSIFICATIONS` entries for 0350 and 0351 carried an `unresolved` note warning that the two value sets could not expand, printed on every run; that note is removed, and the field is kept for a case that genuinely has one.

**This finding was wrong and is withdrawn. It is kept rather than deleted because it was circulated, and because the mistake is one anybody re-deriving it would make again.** It reported that four THO value sets — `v2-0350`, `v2-0351`, `v2-0456`, `v2-0895` — compose over `CodeSystem/v2-NNNN` canonicals that THO does not publish, so that an expansion has nothing to draw from. The second half of that is false. **A canonical under `http://terminology.hl7.org/CodeSystem/` does not have to have a CodeSystem resource behind it.** THO mints endorsed URIs for code systems whose content belongs to somebody else and registers them as NamingSystems with a `responsible` party, publishing no content at all. Its _external code systems_ page lists them; all four of these appear there as NUBC systems, with dashes in both the Fragment and Complete Code System columns. `NamingSystem/v2-0350` carries `responsible: NUBC` and the same URI the value set composes over. **All four value sets compose over exactly the right identity.** Testing the whole snapshot again with the correct rule — a compose target resolves if THO publishes a CodeSystem at it _or_ registers it as an external code system — leaves **one** unresolvable target in every v2 value set THO publishes: `ValueSet/v2-0962` composing over `http://hl7.org/fhir/device-status`, a FHIR core canonical rather than a THO one, which is the known outlier TSMG has already discussed. **How the error happened, since it is reproducible.** The comparison asked whether a `CodeSystem-*.json` existed at the compose target and treated absence as a defect. That is the right test for an HL7-owned code system and the wrong one for an externally-owned system under an HL7-endorsed URI, and nothing in the value set distinguishes the two — the distinction lives in the NamingSystem.

<a id="esc-0350-0351-not-domain-only"></a>

### Tables 0350 and 0351 are not concept domain only

**Tables:** 0350, 0351  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** 0350 and 0351 are **not** concept domain only. The value sets exist in THO, which makes them v2 content and therefore fair game for revision in this IG. This corrects the error in Chapter 2C that declares the tables concept domain only.

**Effect here:** Both tables are reclassified `value-set-only` and this guide now publishes `ValueSet/v2-0350` and `ValueSet/v2-0351` where it previously wrote nothing. They carry THO's identity, description, compose and version unchanged, so neither increments. Recorded in `write_utg_xml.py`'s `RULED_RECLASSIFICATIONS` — a third mechanism beside the tentative overrides and the suppressions, because a reclassification adds output and so has to say what to publish and over what. **The content logical definitions needed no repair.** The ruling anticipated fixing them, on the assumption that composing over `CodeSystem/v2-0350` was a dangling pointer. It is not: that is the HL7-endorsed URI for the NUBC code system, and THO deliberately publishes no content at it. Both value sets already compose over exactly the right identity.

Split from `esc-tho-dangling-value-sets`, which has since been withdrawn as a mistaken finding — see below. **The chapter and THO disagree about what these tables are.** Chapter 2C flags both `Concept Domain Only: yes` and prints no code system block, no value set block and no codes. THO's own `CodeSystem/v2-tables` types both `Externally defined` and records a code system OID, a value set OID and a content-logical-definition flag for each — none of which a concept-domain-only table carries. The chapter contradicts itself in the same section: its table descriptions name the National Uniform Billing Committee and print the code system OIDs `2.16.840.1.113883.6.301.7` and `….301.8`. **THO publishes both value sets as active resources**, composing over `http://terminology.hl7.org/CodeSystem/v2-0350` and `…/v2-0351`. Those are the HL7-endorsed URIs for the two NUBC code systems, registered as `NamingSystem/v2-0350` and `NamingSystem/v2-0351` with `responsible: NUBC` and listed on THO's _external code systems_ page. **THO mints a canonical under its own hostname for a code system whose content belongs to somebody else, and publishes no content at it.** The value sets are correct as they stand.

<a id="esc-0456-not-domain-only"></a>

### Table 0456 is not concept domain only

**Tables:** 0456  
**Answered by:** Project lead — Review of the UTG submission plan, 2026-12-04

**Ruling:** 0456 is not just a concept domain. It is a value set backed by an external code system, whose URL is `http://terminology.hl7.org/CodeSystem/v2-0456` (as weird as that seems).

**Effect here:** Table 0456 is reclassified `value-set-only` over that URL in `RULED_RECLASSIFICATIONS`, as 0350 and 0351 were, and this guide now publishes `ValueSet/v2-0456`, carrying THO's identity, description and compose. Its title becomes _Revenue Code_ in the house style, which changes its version from 3.0.0 to 4.0.0. The concept domain stays in `CodeSystem/conceptdomains`.

The same shape as 0350 and 0351, found while planning the UTG submission (UP-904). Chapter 2C flags table 0456 _Revenue code_ `Concept Domain Only: yes` and prints no code system block, no value set block and no codes, so this guide wrote nothing for it and left THO's `ValueSet/v2-0456` untouched. But the chapter's own table description cites the NUBC revenue code system by OID, `2.16.840.1.113883.6.301.3`. THO registers that OID in `NamingSystem/v2-0456` (responsible: NUBC) together with the URI `http://terminology.hl7.org/CodeSystem/v2-0456`, and publishes `ValueSet/v2-0456` as active, composing over that URI, with the value set OID `2.16.840.1.113883.21.476`. `CodeSystem/v2-tables` records a code system OID, a value set OID and a CLD flag for the table. `esc-tho-dangling-value-sets` had already found that this value set composes over the right identity; it did not ask whether the table is concept domain only.

<a id="esc-v2tables-domain-gaps"></a>

### THO's `v2-tables` names 35 concept domains that `conceptdomains` does not define

**Tables:** 35 tables in v2-tables, none of them in Chapter 2C 2.9.1  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed as out of scope: this guide does not publish `CodeSystem/v2-tables`, so nothing it publishes can change the answer.

**Effect here:** None.

`CodeSystem/v2-tables` is THO's own index of V2 tables — 628 entries, each carrying properties including `vocab-domain`, the concept domain the table names. 624 entries carry a domain, and **37 of those name a concept that THO's own `conceptdomains` 3.0.0 does not contain**. This project's proposed additions happen to cover two of them (`DangerCode`, `Location`), leaving 35. **The gap is confined to tables the chapter has dropped.** All 35 sit among the 39 `v2-tables` entries that Chapter 2C 2.9.1 no longer carries at all, so no row of this guide is affected and nothing here is blocked. That also suggests the cause: when a table left the chapter its concept domain stopped being maintained, but its `vocab-domain` property stayed behind. Only three of the 39 are typed _no longer used_; the rest are still typed _HL7_ or _User_, so the index does not mark them as retired. **One caveat on how hard to push this.** `vocab-domain` is declared as type `string` rather than `code`, so it is not formally a reference into `conceptdomains` and nothing validates it. But 587 of 624 values do resolve, which makes the 37 look like drift rather than design.

<a id="esc-v2tables-siteadministered"></a>

### `v2-tables` misspells the concept domain for table 0034 as `SiteAdminstered`

**Tables:** 0034  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed as out of scope: this guide does not publish `CodeSystem/v2-tables`, so nothing it publishes can change the answer.

**Effect here:** None.

`CodeSystem/v2-tables` gives table 0034 the `vocab-domain` `SiteAdminstered`, missing the second _i_ of _Administered_. The same entry's display is **SITE ADMINISTERED**, spelled correctly, which settles that this is a typo rather than a deliberate name. Neither `SiteAdminstered` nor a correctly spelled `SiteAdministered` exists in `conceptdomains`, so the property also resolves to nothing — it is one of the 35 gaps in `esc-v2tables-domain-gaps`. **This one is cheaper to fix than it looks, and it is worth being precise about why.** `v2-tables` is a convenience index that makes V2 table metadata available in THO. Nobody sends `SiteAdminstered` in a message and no instance data binds to it, so correcting the string breaks no implementation. That makes it a technical correction rather than a substantive change. **A typo in a real code, in a real code system, is a different problem entirely** — there the code is an identifier that implementations have already sent and stored, and the remedy is deprecation plus a correctly spelled replacement, not an edit. Nothing in that harder category has been found in the v2 tables so far; this item is deliberately not making that claim.

<a id="esc-v2tables-retirement"></a>

### Should `CodeSystem/v2-tables` be retired?

**Tables:** v2-tables, all 628 entries  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed as out of scope: this guide does not publish `CodeSystem/v2-tables`, so nothing it publishes can change the answer.

**Effect here:** None.

`CodeSystem/v2-tables` is not a code system in the sense the rest of THO uses the term. Its 628 concepts are _table numbers_: the code is the number, the display is the table's name, and the content is a dozen properties carrying the table's OIDs, type, steward, binding strength and concept domain. Nobody sends `0005` in a V2 message meaning “table 5”. It is an index of metadata that was given a code system's shape because that was the container available. **THO's own description concedes that the index does not work.** Under the title line it reads: _“Please note that V2 Code System and Value Set URIs are present, but the URIs do not resolve. The addition of the appropriate THO artifacts for these are in progress.”_ The index's substance is pointers, and the description says the pointers are broken. Two items above are instances of exactly that: the `vocab-domain` property names 35 concept domains `conceptdomains` does not define, and one of those names is a typo. **Nothing depends on it definitionally.** Checked across all 4,177 files in the `hl7.terminology.r5` snapshot: **no ValueSet composes from it, no CodeSystem supplements it, and nothing binds to it.** Outside its own file the only references are three packaging entries — the `hl7.terminology` ImplementationGuide manifest, `List/v2-Publishing` and `List/v2-rendering` — and the UTG change-history bundles, which record edits made to it rather than use it. **The one real coupling argues for retirement rather than against it.** Fourteen properties in `CodeSystem/utg-concept-properties` carry the comment _“used only in v2-tables.xml”_: `v2-table-oid`, `v2-cs-oid`, `v2-cs-uri`, `v2-vs-oid`, `v2-vs-uri`, `v2-cs-version`, `v2-table-type`, `v2-table-deprecated`, `v2TblStatus`, `v2-binding`, `v2-where-used`, `v2-version-tbl-introduced`, `v2-version-csvs-introduced` and `vocab-domain`. Retiring `v2-tables` orphans all fourteen — which is another way of saying that fourteen property definitions exist to serve one artifact that nothing else reads. (`v2-table-deprecated` is the exception, and it is a problem in its own right; see the item below.) The case for keeping it is that a machine-readable index of V2 table metadata is genuinely useful — this guide had to rebuild most of the same information from the chapter. That is an argument for the index existing, not for it being a CodeSystem.

<a id="esc-0133-contradictory"></a>

### Table 0133 says three incompatible things about itself, and THO publishes nine codes for it

**Tables:** 0133  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** Manipulate the markdown description so it jumps out that this is a discontinued code system as of v2.6 that was replaced.

**Effect here:** The table description now carries a bolded statement ahead of the chapter's own sentence — _“This table was discontinued as of v2.6 and replaced by table 0443, used in the ROL segment.”_ — as markdown, which the publisher renders as bold. It is recorded in `vocabulary_text_policy.py` under a new `EMPHASIS_ADDED` table rather than among the corrections, because adding emphasis on a committee's instruction is a different act from repairing a typo and the change log should not conflate them. The chapter's original sentence is kept after the added one, so nothing published is removed and the two can be compared. **What the ruling does not change:** the table is still `Concept Domain Only: yes`, so this guide publishes no code system and no value set for it, and THO still publishes nine active concepts at `CodeSystem/v2-0133` with `content: complete`. The contradiction between the two bodies is unresolved — the description now warns a reader about it. Whether THO's pair should be retired is a TSMG question that has not been put to them.

Table 0133 _Procedure practitioner identifier code type_ carries three statements that cannot all hold. **One:** its concept domain block sets `Concept Domain Only: yes`, and it publishes no code system, no value set and no codes — so this project writes nothing for it, which is the correct reading of that flag. **Two:** its own table metadata describes it as a code set: “HL7-defined table of concepts which specify the different types of practitioners associated with this procedure. _This set of codes is known to be incomplete._” A table that is concept-domain-only has no set of codes to be incomplete. **Three:** the same description says the table is obsolete — “as of v2.6, this table and the field(s) it was used in was replaced by table 443 used in the ROL segment” — yet its `Type` is `undefined` rather than anything marking it withdrawn, and it is still published in 2.9.1. **Meanwhile THO publishes `CodeSystem/v2-0133` with nine codes, `content: complete` and `status: active`,** plus a matching value set. So the chapter says there are no codes, says the codes are incomplete, and says the table was superseded in v2.6, while THO says there are nine active ones. **To be clear about what is not anomalous here, so this does not read as a fourth contradiction:** a CodeSystem holding the concepts plus a ValueSet whose compose is a single bare include of it is THO's _standard_ pair shape for a v2 table that owns its codes, and this guide generates the same pair for 399 tables. The pair is not the problem. The problem is that THO has anything at all for a table the chapter flags concept domain only and says 0443 replaced in v2.6, and that both resources are `active` with `content: complete`. This is why 0133 shows as _In THO, not here_ on the table index: the divergence is real and is not ours to resolve.

<a id="esc-0133-retire"></a>

### Retire THO's code system and value set for table 0133

**Tables:** 0133  
**Answered by:** Project lead — Review of the UTG submission plan, 2026-12-04

**Ruling:** 0133 CS and VS get retired.

**Effect here:** This guide now writes `CodeSystem/v2-0133` and `ValueSet/v2-0133` with `status: retired`, by a new mechanism, `RULED_RETIREMENTS` in `write_utg_xml.py`: THO's resources are taken from the UTG checkout and changed only in status, title (house style), version (3.0.0 to 4.0.0) and a markdown note at the front of each description pointing at `v2-0443`. The nine concepts are left as THO has them. In the UTG submission both files move to `retired/`, where UTG keeps retired resources.

`esc-0133-contradictory` (answered 2026-10-14) put a warning at the front of table 0133's description but left THO's `CodeSystem/v2-0133` (nine concepts, `content: complete`) and `ValueSet/v2-0133` active at 3.0.0, recording whether to retire them as a question nobody had been asked. Chapter 2C flags the table `Concept Domain Only: yes`, publishes no codes, and says it was discontinued as of v2.6 and replaced by table 0443. The question came up again while planning the UTG submission (UP-904).

<a id="esc-0078-alias-of-v3"></a>

### Table 0078 _Interpretation Codes_ duplicates an existing THO value set under a new URL

**Tables:** 0078  
**Answered by:** V2 Management — V2 Management call, 2026-10-14

**Ruling:** The value set already exists, just at a different URL: `ValueSet-v3-ObservationInterpretation`. That value set is allowed to serve and no new one is created. The situation is noted in the ledger. This keeps fidelity to Chapter 2C in as much as the guide is simply not adding something, rather than doing something different.

**Effect here:** `ValueSet/v2-0078` is no longer written. It had been a first publication at 1.0.0 carrying the chapter's OID, so dropping it removes the second artifact that the OID collision was about — resolving that third of `esc-oid-conflicts` without having to choose between two identifiers. The register's option **(c)** for this table, which the identical compose was said to support. **0001 and 0719 are not answered by this ruling** and stay open on `esc-oid-conflicts`: those are genuine conflicts between two existing artifacts, where this one was avoidable by not creating the second.

Split from `esc-oid-conflicts`, which asked about three OIDs; this third of it has been answered and the other two are still open. Chapter 2C prints the canonical `http://terminology.hl7.org/ValueSet/v2-0078` and the value set OID `2.16.840.1.113883.1.11.78`. THO publishes nothing at that canonical, so writing it would be a first publication rather than a disagreement — but the OID is not free. THO's `ValueSet/v3-ObservationInterpretation` already carries it, on a value set whose content logical definition is _byte-identical_ to the one this guide would write: a single bare include of `CodeSystem/v3-ObservationInterpretation`, no filter, no enumerated concepts. It is the only ValueSet in the snapshot with either that OID or that compose. Publishing `v2-0078` would therefore put **one OID on two artifacts** — the policy breach `esc-oid-conflicts` records for 0719.

<a id="esc-oid-conflicts"></a>

### Three artifacts where one OID would end up naming two things, which versioning cannot reconcile

**Tables:** 0001, 0719  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. 0001 publishes THO's OID, since an identifier is identity and the canonical is THO's. 0719 is retired and pointed at `v3-ActInformationSensitivityPolicy` (`esc-0719-superseded-by-v3`), and 0078 is no longer written (`esc-0078-alias-of-v3`). Which OID is registered for 0001 is a Chapter 2C question.

**Effect here:** None. The published identifiers already match THO.

Two artifacts carry a different `identifier` OID in Chapter 2C than the one THO publishes at the same canonical URL, and a third would create the same breach from the other direction. **`CodeSystem/v2-0001` _Administrative Sex_:** the chapter gives `2.16.840.1.113883.18.458`, THO publishes `2.16.840.1.113883.18.2`. Both sit in the HL7 v2 code system arc, so neither is obviously a stray. This is the most widely implemented table in V2. The chapter's block is titled _Jurisdiction Gender Code System_, not _Administrative Sex_, and `...18.458` resolves to nothing anywhere in THO — so this may be a disagreement about _which code system_ the table points at rather than a mistyped digit. **`ValueSet/v2-0719`:** the chapter gives `2.16.840.1.113883.1.11.20429`, THO publishes `...20428`. These are adjacent but they are not near-misses: both are **v3** value set OIDs and both are in use, `...20428` for `ActInformationSensitivityPolicy`'s parent `InformationSensitivityPolicy` and `...20429` for `ActInformationSensitivityPolicy` itself. THO's `ValueSet/v2-0719` **shares** `...20428` with THO's own `v3-InformationSensitivityPolicy` — one OID on two artifacts — which fits THO's own description of 0719, that it “was created in THO in error due to an oversight in the import processing”. So the question is which v3 value set table 0719 corresponds to, not which digit is a typo. **`ValueSet/v2-0078` _Interpretation Codes_ is different in kind, and the difference is the point: _we_ create this one, THO does not.** Chapter 2C prints the canonical `http://terminology.hl7.org/ValueSet/v2-0078` for the table and the value set OID `2.16.840.1.113883.1.11.78`. THO publishes nothing at that canonical, so this is a first publication rather than a disagreement with an existing artifact. But `…1.11.78` is not free. THO's `ValueSet/v3-ObservationInterpretation` already carries it, on a value set whose content logical definition is _byte-identical_ to the one we would write: a single bare include of `CodeSystem/v3-ObservationInterpretation`, no filter, no enumerated concepts. It is the only ValueSet in the snapshot with either that OID or that compose. So publishing `v2-0078` at the chapter's canonical with the chapter's identifier puts **one OID on two artifacts** — the same policy breach this item already records for 0719. **Why this is not a versioning question.** The THO artifact versioning policy treats every other divergence found in this comparison as something a version increment covers. Identifiers are the exception: the policy states that an identifier cannot be changed or removed, that adding one makes it immutable, and that an identifier change requires a _new_ artifact rather than a new version — “extreme care must be taken with identifiers”. Publishing our OID at THO's canonical would therefore be a policy violation, not a bump. Every other artifact agrees. Counting the tables where Chapter 2C and THO _both_ give an OID for the same resource type: **395 of 396** code systems and **411 of 412** value sets carry identical identifiers. (0078 is not in that count: THO publishes no artifact at that canonical to compare against.)

<a id="esc-table-oid-unpublished"></a>

### Chapter 2C gives every table its own OID, and this guide publishes it nowhere

**Tables:** 798 tables  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed as out of scope: THO itself puts no table OID on v2 resources, and this guide does not publish `CodeSystem/v2-tables`.

**Effect here:** None. Table OIDs stay unpublished, now as a decision.

Chapter 2C carries **three** OIDs per table, in three separate metadata blocks, and they identify three different things: a **Table OID** in the `2.16.840.1.113883.12.*` arc (798 of 799 tables), a **Code System OID** in `...113883.18.*` (435 tables), and a **Value Set OID** in `...113883.21.*` (438 tables). THO uses the same two latter arcs for the same two resource types, so the code system and value set OIDs have an obvious home and are written to `CodeSystem.identifier` and `ValueSet.identifier`. **The table OID has no home.** In V2 the table is the thing with an identity; in FHIR that table becomes a code system _and_ a value set, and neither of them _is_ the table. So the `.12` OID is carried by no resource this guide publishes. That is not a decision anyone took — it is what happens by default when a one-to-one identifier meets a one-to-two split, and it means 798 published identifiers from the chapter appear in no output. Worth knowing before ruling: 50 of the 798 are not identifiers at all but the bare arc root `2.16.840.1.113883.1` with no leaf, on the 50 tables the chapter types _undefined_; and the table OID is not dead elsewhere — THO's own description of table 0227 cites PHIN VADS by the `.12.227` table OID, so implementers do resolve these.

<a id="esc-status-n-b-undefined"></a>

### The concept statuses `N` and `B` are defined nowhere; `N` is now mapped, `B` is not

**Tables:** 0003, 0125, 0357 for B; 25 tables, 261 concepts for N  
**Answered by:** V2 Management (V2+ tooling group) — V2+ tooling group meeting, 2026-11-20

**Ruling:** The value B may safely be interpreted as deprecated. (N had already been mapped to active.)

**Effect here:** STATUS_MAP maps B to deprecated, so the four concepts that carried it (0003 O57; 0357 204, 205, 206) now publish status deprecated, a legal value of the property.

Chapter 2C carries its own legend for the status column: blank means an active code, `B` means “backwards-compatible use only”, `D` means “deprecated or inactive”, `R` means “retired”, and `N` means **“new in this release”**. Blank, `D` and `R` have unambiguous FHIR equivalents and are written as `active`, `deprecated` and `retired`. `N` and `B` do not. **Neither is defined anywhere.** The property they are written to is `status`, defined by FHIR at `http://hl7.org/fhir/concept-properties#status`, whose own definition reads “a code that indicates the status of the concept. Typical values are active, experimental, deprecated, and retired.” Neither `N` nor `B` is among them. They are not in `utg-concept-properties` either, and no value set enumerates them. Across the whole of `hl7.terminology.r5` they appear _only_ in v2 code systems — 210 concepts carry `N` and 6 carry `B`. **`N` is worse than undefined, because it decays.** “New in this release” was a statement about whichever release first printed it, and nothing updates it afterwards. That is visible in the data: THO still marks 210 concepts `N` from past releases while the 2.9.1 chapter marks only 70, and **205 of the 261 status disagreements between the chapter and THO are exactly this** — THO saying `N` where the current chapter says nothing, so this project publishes `active`. **`N` is now mapped to `active`, as a technical correction.** The reviewer ruled on this half on 2026-09-19, and the three findings above are the grounds taken together: “new in this release” is not a status but a provenance note; it expires with nothing to update it, so a value printed in 2.9.1 is already a claim about some earlier release; and it is not a legal value of the standard FHIR property this guide writes it into, whose own definition enumerates active, experimental, deprecated and retired. A code marked `N` is in every case an active code, so writing `active` says what the chapter means and says it in the same vocabulary `D` and `R` already use. On the errata test in the first item of this register that is a change that makes the document say what the work group intended, not a change to what the standard means. **`B` is deferred, deliberately.** “Backwards-compatible use only” is a real statement about a code and it has no obvious FHIR equivalent: not `deprecated`, because the code is still correct for existing senders; not `retired`; and not plainly `active` either, because the restriction is real. It is also small enough to take one at a time — **five concepts in three tables**: `0003` _Event_ code `O57` (OMQ — General Order Message with Document Payload), `0125` _Value Type_ code `IS` (Coded value for user-defined tables), and `0357` _Message Error Condition Codes_ `204`, `205` and `206` (Unknown key identifier, Duplicate key identifier, Application record locked). Five concepts is a review, not a policy.

<a id="esc-deprecation-flag-contradicts-status"></a>

### 191 concepts say they are active and deprecated as of 2.9 at the same time

**Tables:** 0003, 0006, 0065, 0066, 0074, 0076, 0104, 0131, 0163, 0175, 0191, 0200, 0211, 0223, 0396, 0916  
**Answered by:** V2 Management (V2+ tooling group); project lead — V2+ tooling group meeting (2026-11-20); project lead's review of the deprecated-concepts list (2026-11-24), 2026-11-24

**Ruling:** In general, a concept Chapter 2C calls deprecated carries `status: deprecated`, and stays active. **Deprecated does not mean inactive.** Code by code, after reviewing the list: **Listed in Chapter 2C as current:** the 22 German code systems Chapter 2C flags `N` in `0396` are active, and THO should not say they were deprecated in 2.9; the deprecation looks like a bulk conversion error that turned every `N` into a deprecation. `0916` `FNA` is a regular active code. `0396` `ISO` and `ISO+` should probably be deprecated, but by a later Jira ticket, not here. **Not in Chapter 2C:** `0003` `varies`, the single-letter codes in `0006` and `0006` `QUA` are retired and inactive. `0104` `2.3.2` and `0163` `LNB`/`LV` stay deprecated, each with a Jira note to retire them. `0200` `O` is deprecated (still active); `0200` `...` is retired and inactive. The codes in nine more tables go to V2 Management: see `esc-concepts-absent-from-chapter`.

**Effect here:** New mechanism `RULED_CONCEPT_STATUSES` in `write_utg_xml.py`, applied after the THO merge. 0396's 22 codes and 0916 FNA publish `active` with THO's `v2-table-deprecated` removed. 0003 varies, 0006 (10 codes) and 0200 ... publish `retired` plus the FHIR `inactive` property set to true. 0104 2.3.2 and 0200 O move from active to `deprecated`; 0163 LNB/LV were already deprecated. ISO is unchanged. THO declares no `deprecated` concept property on any v2 code system, so the instruction to replace it with `status` had nothing to act on. Future Jira entries added for ISO/ISO+, 0104, 0163, 0200 O, 0359 `2 ...` and 0175 OM1-OM6.

**The contradiction.** **241 concepts across 36 code systems** carry the concept property `v2-table-deprecated` with the value `2.9`. Of those, **191 carry a concept `status` that is neither `deprecated` nor `retired`** — 169 say `active` and 22 say `N`. (`N` is now mapped to `active`, per the item above, so all 191 read `active`.) The other 50 do say `deprecated`, which is what the flag implies. So the two properties agree on 50 concepts and contradict each other on 191, and both values are the chapter's, reproduced faithfully. **The property is defined twice, at one URI, to mean two different things.** `CodeSystem/utg-concept-properties` defines `v2-table-deprecated` as a _table-level_ assertion — “Indicates that although still being published in the V2 international standard, **the table** has been deprecated in favor of alternative codes, and will be withdrawn in the future” — with the comment “used only in v2-tables.xml”. THO's individual v2 CodeSystems declare the same code at that same URI, `…utg-concept-properties#v2-table-deprecated`, describe it as “**Version of HL7** in which **the code** was deprecated”, and use it on concepts. Two definitions, one identifier. **The data settles which definition the values follow.** All 241 values are the string `2.9`, which is a version and not a yes. And `v2-tables` itself — the file the first definition says is the property's only user — carries it on **zero** of its 628 entries. The concept-level reading is the one in use; the table-level definition is the stale one. **What this does not say, because it bounds the ask.** **None of the 36 code systems has all of its concepts flagged.** It is 241 concepts out of the 2,230 those 36 contain, or 10.8%; the most affected is `0272` _Document Confidentiality Status_ at 6 of 9, the least `0487` _Specimen Type_ at 2 of 315. So this is a claim about individual codes, and `CodeSystem.status = active` is correct on all 36. Nothing here generalises to 0567 and 0568, where the whole table is deprecated and a different mechanism is needed.

<a id="esc-concepts-absent-from-chapter"></a>

### Codes THO carries that Chapter 2C does not list: should they be retired?

**Tables:** 0065, 0066, 0074, 0076, 0131, 0175, 0191, 0211, 0223  
**Answered by:** V2 Management — V2 Management call, 2026-12-04

**Ruling:** For now the general rule for these situations applies: a code THO says is `active` and Chapter 2C does not list becomes `deprecated` (still active); a code THO says is `deprecated` and Chapter 2C does not list becomes `retired` and inactive. The interim rule becomes the ruling. Retiring 0191's code system and value set in their entirety stays a separate Jira item, and so does retiring 0223's D _Spouse dependent_.

**Effect here:** The concept rulings in `RULED_CONCEPT_STATUSES` (`write_utg_xml.py`) are no longer tentative; nothing published changes. Jira items J30 (0191) and J32 (0223 D).

Each of these nine tables has codes in THO, flagged `v2-table-deprecated` 2.9, that Chapter 2C does not list at all. It is hard to believe that, for example, `0074`'s IMG, PAR, PAT and URN really should be missing. Table `0191` raises a larger question: its text says it was replaced by IANA MIME types after v2.6, so the whole code system and value set may be candidates for retirement. In `0223`, D _Spouse dependent_ duplicates S _Spouse Dependent_ apart from capitalisation. The question has been sent to V2 Management with the attachment `v291-extracted/absent-concepts-v2mgmt-2026-11-24.html`.

<a id="esc-duplicate-resource-titles"></a>

### Code systems and value sets that share a title: confirm the tentative renames

**Tables:** 0065, 0161, 0279, 0286, 0287, 0406, 0443, 0473, 0474, 0478, 0625, 0776  
**Answered by:** V2 Management (feedback from at least one member) — V2 Management call, 2026-12-04

**Ruling:** The project lead's retitlings are accepted for 0065/0287, 0286/0443, 0473/0478, 0625/0776 and 0406/0474. For 0161/0279 both tables are retitled: 0161 `allowMedicationSubstitution` and 0279 `allowResourceSubstitution`, published in this guide's title style as Allow Medication Substitution and Allow Resource Substitution. Two Jira items follow: 0473 and 0478's code systems have the same content, so one should be retired and both value sets should compose over the other; and 0625 and 0776 should be reviewed, after Craig Newman's comment: “Again, these two are virtually identical (different codes but exact same concepts). Why do we have 2 user defined tables?”

**Effect here:** `RULED_RESOURCE_TITLES` in `write_utg_xml.py`: settled, with 0161 added and 0279 retitled. Jira items J33 (0473/0478) and J34 (0625/0776).

Chapter 2C, and THO after it, give the same title to the code systems or value sets of two different tables: `hl7VS-actionCode` (0065, 0287), `allowSubstitution` (0161, 0279), `formularyStatus` (0473, 0478), `providerRole` (0286, 0443), `itemStatus` (0625, 0776) and `organizationUnitType` (0406, 0474). The stock IG template's QA rejects duplicate titles as an error (THO's own build suppresses that check). The project lead retitled one of each pair on 2026-12-01, tentatively: value sets 0065 `hl7VS-specimenAction` and 0287 `hl7VS-problem-goalAction`; and code system and value set together for 0279 `allowAppointmentSubstitution`, 0443 `providerInvolvementRole`, 0478 `localFormularyStatus`, 0625 `itemAvailability`, 0406 `participantOrganizationUnitType` and 0474 `practitionerOrganizationUnitType`. Only titles change: `name` stays as it was, because tooling can reference a resource by name (2026-12-02); duplicate names are Jira ticket J26. The question went to V2 Management by email on 2026-12-01. The renames are `RULED_RESOURCE_TITLES` in `write_utg_xml.py`.

<a id="esc-human-friendly-titles"></a>

### Human-friendly titles for every code system and value set

**Tables:** 0002, 0006, 0008, 0085, 0091, 0100, 0103, 0104, 0123, 0127, 0130, 0131, 0148, 0150, 0159, 0162, 0163, 0177, 0178, 0179, 0181, 0185, 0191, 0200, 0206, 0207, 0209, 0215, 0220, 0223, 0227, 0242, 0247, 0270, 0272, 0292, 0298, 0324, 0325, 0332, 0334, 0339, 0350, 0366, 0369, 0376, 0377, 0394, 0395, 0397, 0415, 0422, 0425, 0430, 0431, 0433, 0437, 0442, 0458, 0460, 0465, 0467, 0468, 0487, 0489, 0504, 0517, 0520, 0534, 0535, 0540, 0553, 0618, 0657, 0682, 0719, 0739, 0755, 0757, 0759, 0820, 0895, 0906, 0907, 0916, 0936, 0937, 0938, 0939, 0940, 0942, 0948, 0952, 0955, 0958, 0959, 0961, 0962  
**Answered by:** Project lead — Title review (docs/review_titles.md, decisions in docs/review_titles_decisions.md), 2026-12-03

**Ruling:** Every title gets proper capitalization and spacing, regardless of Chapter 2C, and value set titles drop the `hl7VS-` prefix. `name` never changes. A code system and value set may share a title; same-type collisions with non-v2 resources get a “(v2)” suffix. Twelve tables end in “Codes”, thirty-three drop “Code”; individual titles were chosen where the table name and symbolic name disagree. CodeSystem and ValueSet 0657 and ValueSet 0719 are left alone. THO's v2-0524, not in Chapter 2C, is republished as Order Sequence Condition so that 0504 can be Sequence Condition. Every changed title is a version change.

**Effect here:** `vocabulary_titles.py`, applied by `apply_human_title` in `write_utg_xml.py`; the 0524 import is `import_tho_resources.py`. Jira tickets J27-J31 added.

Chapter 2C's symbolic names, which THO uses as titles, are identifiers rather than titles: `hl7VS-acknowledgmentCode`, `religion2`, `PHVS_Industry_CDC_Census2010`, and several with typos. Some also collide with v3 resources of the same type in THO once spacing is ignored.

<a id="esc-deprecation-review-remaining-tables"></a>

### Codes not in Chapter 2C in the remaining tables, and ellipsis codes

**Tables:** 0066, 0200, 0207, 0272, 0277, 0278, 0279, 0281, 0291, 0294, 0354, 0359, 0365, 0366, 0367, 0391, 0396, 0418, 0440, 0466, 0474, 0487, 0492, 0544  
**Answered by:** Project lead — Review of the remaining deprecated concepts (docs/review_deprecation_status.md), 2026-11-30

**Ruling:** **Ellipses that THO carries and Chapter 2C does not list are retired**, and marked inactive. Where Chapter 2C lists an ellipsis (0418, 0466) it keeps the chapter’s status, deprecated, and a Jira ticket will retire it (corrected the same day). Otherwise the normal rule applies to a code THO says is active but flags deprecated in 2.9 and Chapter 2C does not list: it becomes `deprecated`, which is still active. Exceptions by table: 0207, 0354 and 0440 are left alone pending Jira tickets; 0278 DC, 0391's underscore duplicates and `etc`, and 0492 `??` are retired and inactive. Upper-case duplicates of mixed-case codes (0277, 0278, 0279, 0281, 0294) are deprecated, each with a Jira ticket to review them, noting that `caseSensitive = false` could resolve them.

**Effect here:** New entries in `RULED_CONCEPT_STATUSES` and a general ellipsis rule (`concept_ruling`) in `write_utg_xml.py`. Each table's decision is recorded in `by_table` below and shown in the table ledger. Jira tickets J13-J21 added to `future_jira_tickets.py`.

After the 2026-11-24 decisions, 140 concepts in 21 tables were still in THO but not in Chapter 2C, flagged deprecated in 2.9, with no decision. Several published code systems also carry ellipsis codes (`...`, `…`), which are placeholders for more rows rather than concepts.

<a id="esc-concept-ordering"></a>

### Does reordering a code system's concepts count as a change for versioning?

**Tables:** 32 tables  
**Answered by:** TSMG — Terminology Infrastructure WG meeting, HL7 Plenary, Rockville, 2026-09-21

**Ruling:** Reordering a code system's concepts is not a change, and does not increment the version.

**Effect here:** None. The comparison already compared concepts as a set keyed by code, so no artifact moved and no version number changed. The 32 tables carrying exactly THO's codes in a different order keep THO's version on the policy owner's authority rather than on this project's reading of the policy.

This project compares its concepts against THO's as a set keyed by code, so a code system whose codes are identical to THO's but listed in a different order is treated as unchanged and keeps THO's version. The reasoning is that order is not information in a flat code system: a `CodeSystem` with `hierarchyMeaning` of `is-a` and no nesting says nothing by putting one code before another. **32 tables carry exactly THO's codes in a different order.** If order is a change under the artifact versioning policy, those 32 all increment — and they increment again every time the chapter is re-laid-out, which is a version number spent on typesetting.

<a id="esc-description-editorial-carveout"></a>

### How far does the description “editorial corrections” carve-out reach?

**Tables:** policy; 12 descriptions, 25 concepts  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled by TSMG. There is no editorial exemption: any changed description is a major version increment, on CodeSystem and ValueSet alike (see `tho_versioning_policy.py`).

**Effect here:** Already applied: the artifacts whose description changed publish at an incremented version.

The Code Systems versioning policy qualifies exactly one element: `CodeSystem.description` is “major unless only change is improved clarity or perform editorial corrections”. This project applies that where it can do so honestly — where our description and THO's contain exactly the same words in the same order, so that only punctuation or spacing moved. **12 descriptions across 7 tables** are waived on that basis, every one of them our `e.g.,` against THO's `e.g.`, or our `code system.` against THO's `code system .`. Three things about this need confirming. **First, the rule itself:** is a punctuation-only difference an editorial correction? **Second, the asymmetry it creates.** The carve-out is written against `description` alone, while `CodeSystem.concept (and all subelements)` is listed unqualified. So **4 concept definitions and 21 concept displays that differ from THO only in punctuation do increment**. A comma in a description is free; the same comma in a display costs a major version. This project has not smoothed that over, because guessing at an unwritten carve-out is how a pipeline quietly stops matching the rules it claims to follow — but it looks more like an oversight than a decision. **Third, the Value Sets policy has no equivalent carve-out at all**, so read literally it makes every description difference a major increment however trivial. This project treats `ValueSet.description` exactly as it treats `CodeSystem.description`, rather than encode an asymmetry believed to be a drafting slip.

<a id="esc-tho-descriptions-say-more"></a>

### Two THO descriptions carry text the chapter's do not, including THO documenting its own error

**Tables:** 0227, 0719  
**Answered by:** Project lead — Review of the open-items list, 2026-11-24

**Ruling:** Closed: settled. 0227 publishes THO 4.0.0's full description. 0719 is retired and points at `v3-ActInformationSensitivityPolicy` (`esc-0719-superseded-by-v3`).

**Effect here:** None beyond those rulings.

Of the description differences between this project's output and THO, all but two are punctuation. These two are not, and in both THO's text carries something the chapter's does not. **`ValueSet/v2-0227`:** THO's description ends with a link to the code system on PHIN VADS. The chapter's stops before it, so publishing the chapter's drops a working source reference for a code system HL7 does not itself maintain. **`ValueSet/v2-0719`:** THO's description ends “Note that this resource was created in THO in error due to an oversight in the import processing.” That is THO documenting its own mistake in the artifact's description. It is not something Chapter 2C should inherit, but it does say the artifact needs attention rather than a redraft — and 0719 is also one of the two artifacts with an OID conflict. This project publishes the chapter's description in both cases and increments the version. The merge fills an absent value from THO but never splices two pieces of prose together, because concatenating them would publish text neither source wrote.

<a id="esc-v2tables-utg-rewrite"></a>

### Rewrite `CodeSystem/v2-tables` for the UTG submission so it agrees with this guide

**Tables:** v2-tables, all 628 entries plus 0820, 0823, 0955, 0958  
**Answered by:** Project lead — Working session, 2026-12-07

**Ruling:** Display is the guide's ValueSet title without “ (v2)”. OIDs and URLs come from the guide's resource where it writes one, else THO. `v2-table-type` follows Chapter 2C (“External”). `v2-binding` holds the chapter's binding realm in words. `vocab-domain` holds the conceptdomains _code_, not its display. `v2-cs-version` is removed. Steward stays THO's; `v2-where-used` is out of scope. Retired tables get `status = retired` and a comment naming the replacement, and no `inactive` value. Entries are added for 0820, 0823, 0955 and 0958, and none for concept-domain-only tables. 0458 is External whatever Chapter 2C says. The URL properties stay `code`, not hyperlinks: as links the publisher would show titles instead of the URLs. Version 7.0.0 becomes 8.0.0.

**Effect here:** `write_v2_tables.py` implements this; its docstring lists every rule. The table numbers in conceptdomains displays are a separate future Jira item (J37).

This guide changes facts that THO's `v2-tables` index repeats: canonical URLs, OIDs, retired and superseded tables, titles. Earlier v2-tables items were closed as out of scope because the guide does not publish the index. It still does not, but the UTG submission (UP-904) has to carry a corrected copy, written by `write_v2_tables.py` and copied to `v2/v2-tables.xml` by `sync_utg_branch.py`. Neither THO nor Chapter 2C is the definitive source for every entry, so each field needs its own source.

<a id="esc-table-metadata-extensions"></a>

### Carry each table's `v2-tables` facts on its own value set, as new THO extensions

**Tables:** every table this guide writes a value set for, except 0657  
**Answered by:** Project lead — Working session, 2026-12-09

**Ruling:** One extension per field, all on the ValueSet: `ext-v2-table-oid` (valueOid), `ext-v2-table-type` and `ext-v2-binding-realm` (codes from two new THO vocabularies, `v2-table-type` and `v2-binding-realm`), `ext-v2-version-introduced` (a code from table 0104), `ext-concept-domain` (a Coding from conceptdomains, repeatable, on the value set only), and `ext-v2-where-used`, defined but not populated because the current values are wrong. Where-used repeats once per V2 version, with a `version` and one or more `location`s, each an `identifier` (PID-8, MSH-9.2, CX.3) and an optional `link` to its V2+ page. The steward goes in the core `structuredefinition-wg` extension, as on the code systems. `v2-binding` is kept. Dropped: `v2-cs-version`, `v2-version-csvs-introduced`, `v2-cld`. The OID and URL properties are already native. A type of “no longer used” gets no table-type extension. Table comments are handled by hand, not by an extension. Tables outside Chapter 2C get no extensions (Jira J39), and code systems do not carry the table OID yet (Jira J38).

**Effect here:** `write_table_extensions.py` writes the six definitions and the two vocabularies, and adds the extensions to 424 value sets. 0657 is left alone because the guide keeps THO's version of it (J29). 20 value sets get no work group, because neither Chapter 2C nor THO names a steward for them (all 20 have an HL7 code system, which has no work group either); Jira J40 (12 HL7-defined) and J41 (7 user-defined; 0133 is retired) cover them. The two vocabularies are stewarded by V2 Management (work group `v2`; project lead, 2026-12-10). HL7-EXT is described as HL7 defined but not originating in the V2 standard, no different from HL7 in governance (2026-12-10). The vocabulary definitions were drafted from Chapter 2's change rules; their review stays open. TSMG formally accepted the six extensions and their two vocabularies for inclusion in THO (reported by the project lead, 2026-12-11).

THO's `CodeSystem/v2-tables` holds facts about every V2 table as concept properties of one index: table OID, type, steward, binding realm, version introduced, concept domain, where used, CLD, comments. The project lead wants them on each table's own resources, so that `v2-tables` can eventually be retired. THO's list of allowed extensions has nothing that fits, so new extensions are needed. A value set is the closer stand-in for a table than a code system: every table with content has one, and 26 tables have no code system of ours. A code system is also the wrong home for a concept domain: its codes can belong to several domains, or only some of them to one, and a value set can draw on several code systems.

<a id="esc-0012-value-set-description"></a>

### Retire table 0012, which is not in Chapter 2C and was not used after V2.2

**Tables:** 0012  
**Answered by:** Project lead — Working session, 2026-12-09

**Ruling:** On 2026-12-09: copy the code system's note into the value set's description, because a value set is the closer stand-in for a table, and ask V2 Management about retirement. On 2026-12-10, after V2 Management's feedback: retire both the code system and the value set.

**Effect here:** The only change this guide makes to a table outside Chapter 2C, and in the UTG submission only (`v291-fhir/utg-only/`; the guide itself does not publish 0012). Both resources go from 3.0.0 to 4.0.0 and move to `retired/`, and the `v2-tables` row is marked retired. Jira J35 now covers 0033 only.

Table 0012 (Stock Location) is not in Chapter 2C. THO's `CodeSystem/v2-0012` says it is “not used after version 2.2 of the Standard”, but `ValueSet/v2-0012` says nothing of the kind, and both are active. Its absence from Chapter 2C reflects an intentional removal from the standard, so there is a good case for retiring it (Jira J35).
