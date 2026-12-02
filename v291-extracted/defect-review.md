# Chapter 2C defects, grouped for decision

Review list for V2 Management — 3 open findings.

This document replaces the blanket policy question `esc-retain-known-errors`. V2 Management ruled on 2026-10-08 that There is no one-size-fits-all answer to reproduce-or-correct. It has to be decided per class of defect and possibly case by case, with individual issues reviewed for decision.

Findings are grouped by class and ordered so the classes needing the cheapest answer come first. Each entry says what the chapter publishes, what this guide currently publishes, and the decision needed. Nothing here requires a general rule before an instance can be decided.

---

## Wrong or missing identifiers (2)

The chapter names the wrong thing, or omits a name it needs. A URI that points at the wrong code system is not a typographic matter — it resolves, and it resolves to something else.

**Cost of granting the class:** Correct the identifier. Mechanical, but it changes a normative value, so it needs confirming rather than just fixing.

### Four more GP2 tables look like CMS I/OCE content and are published as though HL7 owned them

**Tables:** 0466, 0468, 0469, 0470  
**Goes to:** Financial Management WG  
**Register id:** `esc-gp2-oce-siblings`

*Why this class: Four GP2 tables publishing CMS I/OCE content, if that is what it is, at HL7 canonicals. The same shape as 0460, which was realigned once somebody read its own description.*

Between 2026-11-05 and 2026-11-06 four tables in the GP1/GP2 pair were realigned as CMS Integrated Outpatient Code Editor content: 0458, 0459, 0460 and 0467. Each now publishes a value set over an external code system record CMS owns, and 0460 stopped minting a v2 CodeSystem it never should have had. A sweep of the corpus for I/OCE and APC references found four more tables in the same segment that were not part of that batch, all stewarded by FM, all Type: User, all with all codes content logical definitions over canonicals this guide or UTG constructed: 0466 Ambulatory Payment Classification Code (GP2-7), 0468 Payment Adjustment Code (GP2-9), 0469 Packaging Status Code (GP2-10) and 0470 Reimbursement Type Code (GP2-12). The evidence is not equally strong across the four. 0468's own code displays name I/OCE return-buffer concepts — “payment adjustment applies to APC (status indicator G)”, “(status indicator H)”, “(status indicator J)”, and “specific list of HCPCS codes”. 0470's codes are APC payment categories outright: OPPS, Pckg, Lab, Thrpy, Mamm, PartH. 0466 is APC by name and its description says “the derived Ambulatory Payment Classification (APC) code”. 0469 is the weakest: the inference is field adjacency rather than content, and nothing in its own text names CMS or the I/OCE. For comparison, the precedent that makes this worth asking: 0460's code system description had said the codes specify “the OCE status of the line item” all along, and the table was still being published with a freshly minted HL7 canonical. The same mistake, if it is one, would not announce itself in these four either.

**What this guide publishes today:**

- `0466` Ambulatory Payment Classification Code: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0468` Payment Adjustment Code: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0469` Packaging Status Code: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0470` Reimbursement Type Code: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)

**Decision needed:** This is a question for the Financial Management Work Group, which stewards both this vocabulary and the GP1/GP2 segments that use it, rather than for V2 Management. For each of the four: are the codes CMS's, published in the I/OCE specification, in the way 0458, 0459, 0460 and 0467's are? If so each needs an external code system record in THO and a value set composing over it, and this guide should stop publishing a CodeSystem for it — the same treatment the other four just received. If the codes are genuinely HL7's, nothing changes and this item closes with that on the record. Nothing is being changed for these four in the meantime. They continue to publish a CodeSystem and a ValueSet at their existing canonicals exactly as before, so no answer is urgent and no artifact is at risk while the question is open.

---

### Code systems and value sets that share a title: confirm the tentative renames

**Tables:** 0065, 0161, 0279, 0286, 0287, 0406, 0443, 0473, 0474, 0478, 0625, 0776  
**Goes to:** V2 Management  
**Register id:** `esc-duplicate-resource-titles`

*Why this class: Six pairs of tables whose code systems or value sets share a title and name. The chapter omits the name that tells them apart; the guide publishes tentative renames meanwhile.*

Chapter 2C, and THO after it, give the same title to the code systems or value sets of two different tables: hl7VS-actionCode (0065, 0287), allowSubstitution (0161, 0279), formularyStatus (0473, 0478), providerRole (0286, 0443), itemStatus (0625, 0776) and organizationUnitType (0406, 0474). The stock IG template's QA rejects duplicate titles as an error (THO's own build suppresses that check). The project lead retitled one of each pair on 2026-12-01, tentatively: value sets 0065 hl7VS-specimenAction and 0287 hl7VS-problem-goalAction; and code system and value set together for 0279 allowAppointmentSubstitution, 0443 providerInvolvementRole, 0478 localFormularyStatus, 0625 itemAvailability, 0406 participantOrganizationUnitType and 0474 practitionerOrganizationUnitType. Only titles change: name stays as it was, because tooling can reference a resource by name (2026-12-02); duplicate names are Jira ticket J26. The question went to V2 Management by email on 2026-12-01. The renames are RULED_RESOURCE_TITLES in write_utg_xml.py.

**What this guide publishes today:**

- `0065` Specimen Action Code: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0161` Allow Substitution: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0279` Allow Substitution Codes: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0286` Provider Role: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0287` Problem/Goal Action Code: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0406` Participant Organization Unit Type: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0443` Provider Role: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0473` Formulary Status: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)
- `0474` Practitioner Organization Unit Type: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0478` Formulary Status: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0625` Item Status Codes: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0776` Item Status: CodeSystem + ValueSet published — CS 3.0.0 (held) VS 3.0.0 (held)

**Decision needed:** Confirm each retitling or suggest a better title. 0161 and 0279 most need a view: 0279 as allowAppointmentSubstitution is a guess from its description.

---

## Where this guide and THO disagree (1)

Both bodies publish something, and they differ. Whatever is decided has to be decided for both, or the two fork.

**Cost of granting the class:** Coordination between V2 Management and TSMG. No unilateral fix is available.

### Codes THO carries that Chapter 2C does not list: should they be retired?

**Tables:** 0065, 0066, 0074, 0076, 0131, 0175, 0191, 0211, 0223  
**Goes to:** V2 Management  
**Register id:** `esc-concepts-absent-from-chapter`

*Why this class: Codes THO carries that Chapter 2C does not list, in nine tables. Whether they are retired decides what both bodies publish; the guide applies an interim status meanwhile.*

Each of these nine tables has codes in THO, flagged v2-table-deprecated 2.9, that Chapter 2C does not list at all. It is hard to believe that, for example, 0074's IMG, PAR, PAT and URN really should be missing. Table 0191 raises a larger question: its text says it was replaced by IANA MIME types after v2.6, so the whole code system and value set may be candidates for retirement. In 0223, D Spouse dependent duplicates S Spouse Dependent apart from capitalisation. The question has been sent to V2 Management with the attachment v291-extracted/absent-concepts-v2mgmt-2026-11-24.html.

**What this guide publishes today:**

- `0065` Specimen Action Code: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 4.0.0 (incremented)
- `0066` Employment Status: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0074` Diagnostic Service Section ID: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0076` Message Type: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0131` Contact Role: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0175` Master File Identifier Code: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0191` Type of Referenced Data: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0211` Alternate Character Sets: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)
- `0223` Living Dependency: CodeSystem + ValueSet published — CS 4.0.0 (incremented) VS 3.0.0 (held)

**Decision needed:** For each code: should it really be missing from Chapter 2C, and if so, is it retired and inactive in THO? For 0191: should the code system and value set be retired? What this guide publishes meanwhile (the project lead's interim rule, 2026-11-20): where THO says active, the guide publishes deprecated, which is still active; where THO already says deprecated, the guide publishes retired with inactive true. Leaving them deprecated is the easy path, but retiring them is not hard and is a viable option.

---

