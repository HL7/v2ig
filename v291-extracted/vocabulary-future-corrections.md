# Chapter 2C vocabulary — the second pass

**What this file is for.** Step one is to load the V2.9.1 Chapter 2C vocabulary
into THO as a *high-fidelity representation of what was published*. This file
is the list of things to come back to **after** that, when the content itself
can be improved rather than merely carried across faithfully.

Nothing here is a bug in the extraction, and nothing here should be acted on
during the fidelity load. Each entry is a piece of published content that is
correct-as-published but would be better expressed differently once we are
free to change it.

**Related files** — read these first if you are picking this up cold.

| File | What it holds |
|---|---|
| `docs/adr/0008-v291-vocabulary-representation.md` | The decisions taken during the fidelity load, and why |
| `v291-extracted/vocabulary-changelog.md` | Every change made to the published text on its way in, plus what was deliberately left alone |
| `v291-extracted/vocabulary-review-report.html` | The browsable catalog — what still needs deciding |
| `v291-extracted/v2mgmt-review-report.md` | Defects in the *published document* to raise with V2 Management. Different question: those are things the source got wrong, these are things we would express better |

---

## Future Jira tickets

**The list of Jira tickets to submit after this IG's content is incorporated
into THO**, plus tickets already filed or raised separately so they are all in
one place. Started 2026-11-20 from the V2+ tooling group's decisions.

**Each row is an item for Jira, not necessarily a separate ticket.** Some
items may sensibly be grouped into one ticket when they are filed (for
example J15-J19, or J33 and J34); give every item a ticket covers the same
Jira key.

**Do not edit the table below by hand.** Each ticket is a record in
`tooling/scripts/future_jira_tickets.py`, carrying the fields the Jira REST API
needs, so the tickets can be created automatically. Edit it there and run
`python3 tooling/scripts/render_future_jira_tickets.py`, which rewrites this
table and writes the create-issue payloads to
`v291-extracted/future-jira-tickets.json`.

<!-- BEGIN future-jira-tickets (generated; edit future_jira_tickets.py) -->

| # | Ticket | Status | Source |
|---|---|---|---|
| J1 | **Recover the full text of 15 truncated ValueSet descriptions.** Each of these ValueSet descriptions stops mid-word at about 250 characters, in Chapter 2C and in THO alike: 0038, 0170, 0254, 0315, 0326, 0335, 0389, 0392, 0406, 0508, 0510, 0511, 0513, 0520, 0544. One more attempt is being made to get the full text from the source database (Frank); if it turns up before submission, fix the descriptions in this IG instead and drop this ticket. | to file (Waiting on Frank: if he finds the full text, fix it in this IG and drop the ticket.) | esc-truncated-value-set-descriptions, V2+ tooling group, 2026-11-20 |
| J2 | **Request OIDs from TSMG for new artifacts with no usable OID.** `ValueSet/v2-0347` has none: the chapter's value set OID (2.16.840.1.113883.21.224) stays with THO's v2-notAllCodes-0347, which J3 retires. Also confirm whether these remain usable or need HL7 OIDs: `ValueSet/v2-0955` and `v2-0958` carry CDC PHIN VADS OIDs (2.16.840.1.114222.4.11.7187 / .7186), and PHIN VADS is being decommissioned; `ValueSet/v2-0823` carries a VSAC OID (2.16.840.1.113762.1.4.1021.33). Rule: any new artifact that never had an OID that remains usable needs one. | to file (TSMG decides the OIDs.) | Project lead, 2026-11-20 |
| J3 | **Retire THO's ValueSet/v2-notAllCodes-0347.** It names ISO 3166 part 1 for a part 2 table and enumerates two codes; this IG replaces it with `ValueSet/v2-0347`. | filed: [UP-901](https://jira.hl7.org/browse/UP-901) | esc-0347-iso3166, V2+ tooling group, 2026-11-20 |
| J4 | **Retire THO's ValueSet/v2-0567 and ValueSet/v2-0568.** The tables should never have been created; their CodeSystems are already retired. This IG does nothing with them. | to file | esc-0567-0568-deprecation, V2 Management, 2026-09-23 |
| J5 | **External code system records for the CMS I/OCE code systems.** Records for the code systems used by 0458, 0459 and 0460, and the HCPCS system for 0467, so their value sets resolve. | filed (Raised; the ticket number is not recorded here yet.) | esc-0459-unresolvable-oid, V2 Management, 2026-11 |
| J6 | **Move PHIN VADS-hosted vocabulary to its new home(s).** Once TSMG has settled where that is. Affected: 0956 (excluded from this IG for now, nothing published; esc-0956-no-stable-home stays open); 0955 and 0958 (published, carrying PHIN VADS OIDs; see J2); 0227 (its description links to PHIN VADS, as THO's does). Until then the existing, likely-to-break PHIN VADS references stay as they are. | to file (After TSMG settles the new homes.) | esc-0956-no-stable-home, Issue resolutions, PHIN VADS entry, 2026-11-20 |
| J7 | **Deprecate ISO and ISO+ in table 0396.** Chapter 2C lists both as current, with the same display and comment ("ISO 2955.83 (units of measure) with HL7 extensions"). Both almost certainly should be deprecated. THO already flags `ISO` deprecated in 2.9 while its status says active; this IG leaves that as it is. | to file | esc-deprecation-flag-contradicts-status, Project lead, 2026-11-24 |
| J8 | **Retire 2.3.2 in table 0104.** Not in Chapter 2C; this IG publishes it as deprecated. | to file | esc-deprecation-flag-contradicts-status, Project lead, 2026-11-24 |
| J9 | **Retire LNB and LV in table 0163.** Not in Chapter 2C, but they look like they belong in THO; this IG keeps them deprecated. | to file | esc-deprecation-flag-contradicts-status, Project lead, 2026-11-24 |
| J10 | **Possibly retire O (Other) in table 0200.** Not in Chapter 2C; this IG publishes it deprecated and still active, the safer choice. | to file (Possible ticket: file only if still wanted.) | esc-deprecation-flag-contradicts-status, Project lead, 2026-11-24 |
| J11 | **Retire "2 ..." in table 0359.** An obvious candidate for retirement. Not in Chapter 2C; this IG publishes it as deprecated (THO: active, deprecated in 2.9). | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-24 |
| J12 | **Make OM1-OM6 in table 0175 inactive.** A range written as a code. THO already says deprecated, and this IG leaves it deprecated. | to file | esc-deprecation-flag-contradicts-status, Project lead, 2026-11-24; confirmed 2026-11-30 |
| J13 | **Review the two "not present" codes in table 0207 for retirement.** THO carries `Not present` (in Chapter 2C, status D) and `not present` (not in Chapter 2C, flagged deprecated in 2.9). Both are deprecated in THO and stay deprecated in this IG. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J14 | **Review the six codes in table 0272 missing from Chapter 2C for retirement.** 1, 2, 3, RE, UC and VR are in THO but not in Chapter 2C, flagged deprecated in 2.9. THO says active; this IG publishes them as deprecated. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J15 | **Review the upper-case duplicate codes in table 0277.** THO carries each code of this table twice, once in the mixed case Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. `COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags them deprecated in 2.9; this IG publishes them as deprecated. Review them for retirement. This could be resolved instead by setting `caseSensitive = false` on the CodeSystem, which would make each pair one code. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J16 | **Review the upper-case duplicate codes in table 0278.** THO carries each code of this table twice, once in the mixed case Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. `COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags them deprecated in 2.9; this IG publishes them as deprecated. Review them for retirement. This could be resolved instead by setting `caseSensitive = false` on the CodeSystem, which would make each pair one code. Separately, this IG publishes `DC` as retired and inactive. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J17 | **Review the upper-case duplicate codes in table 0279.** THO carries each code of this table twice, once in the mixed case Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. `COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags them deprecated in 2.9; this IG publishes them as deprecated. Review them for retirement. This could be resolved instead by setting `caseSensitive = false` on the CodeSystem, which would make each pair one code. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J18 | **Review the upper-case duplicate codes in table 0281.** THO carries each code of this table twice, once in the mixed case Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. `COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags them deprecated in 2.9; this IG publishes them as deprecated. Review them for retirement. This could be resolved instead by setting `caseSensitive = false` on the CodeSystem, which would make each pair one code. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J19 | **Review the upper-case duplicate codes in table 0294.** THO carries each code of this table twice, once in the mixed case Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. `COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags them deprecated in 2.9; this IG publishes them as deprecated. Review them for retirement. This could be resolved instead by setting `caseSensitive = false` on the CodeSystem, which would make each pair one code. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J20 | **Clean up table 0354 Message Structure.** Several issues, to be settled before any deprecation or retirement decision. (1) The display and definition values are the message types that use each structure: useful information, but not appropriate as a display or definition. (2) The code system description does not limit the concepts to structures used in the current version of V2, which brings into question whether any of them should be deprecated; that needs clarifying first. This IG leaves the 55 codes THO carries that Chapter 2C does not list exactly as THO has them. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J21 | **Clarify which V2 version table 0440 Data Types applies to.** Many concepts are active in THO while also saying they are withdrawn (CE, CK, and others), which makes no sense. The table needs a statement of which version of V2 it applies to before the statuses can be put right. This IG leaves 0440 alone, except that the chapter's D status is published (LA1 and LA2, `B` in THO, publish deprecated) and CNS is published as THO has it. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J22 | **Retire the ellipsis code "..." in table 0418.** Chapter 2C lists "..." as deprecated, so this IG publishes it deprecated. An ellipsis is a placeholder for more rows, never a concept, so it should be retired and marked inactive. | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J23 | **Retire the ellipsis code "..." in table 0466.** Chapter 2C lists "..." as deprecated, so this IG publishes it deprecated. An ellipsis is a placeholder for more rows, never a concept, so it should be retired and marked inactive. (0466 is also one of the tables the Financial Management WG is being asked about.) | to file | esc-deprecation-review-remaining-tables, Project lead, 2026-11-30 |
| J24 | **Publish a value set for table 0956 Job Supervisory Level or Pay Grade.** Deferred from this IG: the codes' only homes are a withdrawn FHIR 3.3 draft (supervisory-level-odh-us) and a PHIN VADS entry being decommissioned. Once TSMG settles where PHIN VADS content goes (J6), publish the value set there. | to file (After J6: TSMG must settle the PHIN VADS home first.) | esc-0956-no-stable-home, Project lead, 2026-11-30 |
| J25 | **Review whether 0466, 0468, 0469 and 0470 are CMS I/OCE content.** Are these tables' codes CMS's, from the I/OCE specification, like 0458, 0459, 0460 and 0467? If so, each needs an external code system record in THO and a value set over it, and the v2 CodeSystem should be retired. The project lead expects 0470's codes to have genuinely originated in HL7, in which case 0470 stays as it is. The Financial Management WG was asked and did not reply, so the V2.9.1 vocabulary IG took the conservative approach from a UTG standpoint: all four code systems and value sets stay as they are, at THO's 3.0.0. | to file (Downstream of the Pro Forma work.) | esc-gp2-oce-siblings, Register, 2026-11; decided at the V2 Management call, 2026-12-04 |
| J26 | **Duplicate CodeSystem.name and ValueSet.name values across THO: review, and consider a uniqueness policy.** Several THO terminology resources share a `name` with another resource of the same type. `name` is the computer-processable label, and tooling can resolve a resource by it: FSH, for example, lets an author reference a value set or code system by name. Where two resources share a name, such a reference is ambiguous and can silently resolve to the wrong one. Changing a name is itself a breaking change for anything that already references it, which is why the V2.9.1 vocabulary IG did not rename these and is raising this ticket instead.  Found in THO 7.3.0 merged with the V2.9.1 vocabulary IG (2026-12-02), 36 groups. The review should not be limited to v2 artifacts: - Within v2: CodeSystem AllowSubstitution (0161, 0279), FormularyStatus (0473, 0478), ItemStatus (0625, 0776), OrganizationUnitType (0406, 0474), ProviderRole (0286, 0443); ValueSet Hl7VSFormularyStatus (0473, 0478), Hl7VSProviderRole (0286, 0443), Hl7VSActionCode (0065, 0287, v2-0323), Hl7VSNameAddressRepresentation (0465, v2-4000), Hl7VSVolumeUnits (0930, v2-0568), Hl7VSWeightUnits (0929, v2-0567); CodeSystem NameAddressRepresentation (0465, v2-4000), SequenceCondition (0504, v2-0524). - v2 against v3: CodeSystem Confidentiality, LivingArrangement, LocalRemoteControlState, MaritalStatus, MessageWaitingPriority, ModifyIndicator, ProcessingMode, QueryPriority, RelationalOperator, ResponseLevel, ResponseModality, RouteOfAdministration, Sequencing, SpecimenType; ValueSet Confidentiality, InformationSensitivityPolicy, WorkClassificationODH. - Outside v2: CodeSystem AlternativeCodeKind (codesystem-altcode-kind, composition-altcode-kind), ContainerCap (container-cap, v3-ContainerCap); ValueSet AlternativeCodeKind, CompositeMeasureScoring (v3-CompositeMeasureScoring, composite-measure-scoring), ContainerCap, DischargeDisposition (encounter-discharge-disposition, v3-DischargeDisposition).  Policy (project lead, 2026-12-04): names must be unique, at least among resources of the same type, even though THO's XSLT does not enforce it, because FSH can reference resources by name. Rename the duplicates above, and consider adding a uniqueness check to the UTG build. | to file | esc-duplicate-resource-titles, Project lead, 2026-12-02 |
| J27 | **Table 0396: list every code system in THO, and break out the HL7nnnn and ISO families into their own code systems.** Table 0396 (Coding System) should have an entry for every code system that exists in THO, HL7-defined and external alike; today it does not.  Some of 0396's content should also move into separate code systems. The main case is `HL7nnnn`, a single code standing for every v2 table. Instead there should be a code system that enumerates the v2 tables (HL70001, HL70002, ...), and a 0396 value set whose compose includes both the 0396 code system and that new code system. The ISO standard codes are a similar case: either a separate code system included the same way, or enumerated directly in 0396; either could work. | to file (After this IG is prepared.) | Project lead, 2026-12-03 |
| J28 | **Possibly retire THO's CodeSystem and ValueSet v2-4000.** THO publishes CodeSystem and ValueSet `v2-4000` (title `name-addressRepresentation`), which duplicate table 0465 (Name/Address Representation) in name and title. There is no table 4000 in Chapter 2C. The V2.9.1 vocabulary IG retitled 0465 and left v2-4000 alone. Retire v2-4000 if it turns out to have no purpose. | to file (Waiting on the reply to the project lead's email asking what v2-4000 is and why it exists.) | Project lead, 2026-12-03 |
| J29 | **Retire CodeSystem and ValueSet v2-0657 (Device Type).** Table 0657 is an example, not a usable code system. Anything bound to it should bind to a concept domain instead (an extension will support binding to a concept domain). The V2.9.1 vocabulary IG leaves both resources unchanged meanwhile. | to file | Project lead, 2026-12-03 |
| J30 | **Retire CodeSystem v2-0191, and retire ValueSet v2-0191 or point it at the MIME types code system.** Table 0191 (Type of Referenced Data) was replaced by IANA MIME types after v2.6. Retire the code system; then either retire the value set or redirect its compose to the MIME types code system. V2 Management kept this as a separate item when it ruled on the codes 0191 omits (2026-12-04). | to file | esc-concepts-absent-from-chapter, Project lead, 2026-12-03; kept by V2 Management, 2026-12-04 |
| J31 | **Review CodeSystem and ValueSet v2-0682 (Sterilization Device Status) against ValueSet v2-0962 (Device Status).** ValueSet v2-0962 (Device Status) draws on FHIR's `http://hl7.org/fhir/device-status`, while table 0682 carries its own v2 code system for device status. 0682's context is specific (the state of a sterilization device, used in the SCD segment), which argues for keeping it; the V2.9.1 vocabulary IG retitled it Sterilization Device Status. Decide whether to keep 0682 as it is, point ValueSet v2-0682's compose at ValueSet v2-0962, or retire 0682. | to file | Project lead, 2026-12-03 |
| J32 | **Retire D (Spouse dependent) in table 0223.** D duplicates S (Spouse Dependent) apart from capitalisation. It is not in Chapter 2C; THO says active, so the V2.9.1 vocabulary IG publishes it deprecated under V2 Management's rule for codes the chapter omits. | to file | esc-concepts-absent-from-chapter, V2 Management, 2026-12-04 |
| J33 | **Retire one of the identical code systems of tables 0473 and 0478 (Formulary Status).** CodeSystem v2-0473 (Formulary Status) and v2-0478 (Local Formulary Status) appear to have exactly the same content. Retire one, and have both value sets, v2-0473 and v2-0478, compose over the one that remains. | to file | esc-duplicate-resource-titles, V2 Management, 2026-12-04 |
| J34 | **Review tables 0625 (Item Availability) and 0776 (Item Status): two user-defined tables for the same concepts.** Craig Newman: "Again, these two are virtually identical (different codes but exact same concepts). Why do we have 2 user defined tables?" Decide whether both are needed. | to file | esc-duplicate-resource-titles, V2 Management, 2026-12-04 |
| J35 | **Retire THO's CodeSystem and ValueSet for table 0033.** Table 0033 (Route) is not in Chapter 2C (V2.9.1): it left the standard long ago, replaced by another table. THO still publishes `CodeSystem/v2-0033` and `ValueSet/v2-0033` (3.0.0, 28 codes) as active. Retire them. The V2.9.1 vocabulary IG does not publish table 0033, because it publishes only tables Chapter 2C carries. Table 0012 (Stock Location) was in this item too; after feedback from V2 Management, the IG's UTG submission (UP-904) retires its CodeSystem and ValueSet itself (project lead, 2026-12-10). | to file | Project lead, 2026-12-04; 0012 removed 2026-12-10 |
| J36 | **Fix THO's ValueSet/v2-0005, which is active over a retired code system.** THO's `CodeSystem/v2-0005` (Race) is retired and kept in `retired/codeSystems/`, but `ValueSet/v2-0005` (4.0.0, title `PHVS_Race_HL7_2x`) is still active in `v2/valueSets/`, enumerating CDC Race and Ethnicity codes over `urn:oid:2.16.840.1.113883.6.238`. Decide what it should be (retired, or corrected) and fix it. This IG leaves it alone: Chapter 2C makes table 0005 concept domain only. | to file | Project lead, 2026-12-04 |
| J37 | **Remove the v2 table numbers from concept domain displays in CodeSystem/conceptdomains.** 586 concept displays in THO's `CodeSystem/conceptdomains` end in the v2 table number in parentheses, e.g. `Administrative Sex (0001)` for code `AdministrativeSex`. A concept domain is independent of any v2 table, so the number does not belong in its display. Remove it. (The V2.9.1 vocabulary IG's rewrite of `v2-tables` uses the domain code in `vocab-domain`, so it does not depend on these displays.) | to file | Project lead, 2026-12-07 |
| J38 | **Consider carrying the V2 table OID on HL7 V2 code systems as well as on value sets.** Every HL7 Version 2 (V2) table has an OID of its own, for example 2.16.840.1.113883.12.1 for table 0001 (Administrative Sex). It is different from the OIDs of the table's code system and value set. Until now THO held it in only one place: the `v2-table-oid` property of `CodeSystem/v2-tables`, THO's index of V2 tables. The V2.9.1 vocabulary IG (UTG ticket UP-904) moves it onto each table's ValueSet, with a new extension, `http://terminology.hl7.org/StructureDefinition/ext-v2-table-oid`, because a value set is the closer stand-in for a table and every table with content has one. A code system could carry the same OID with the same extension, but the project lead chose not to do that yet (2026-12-08). The code systems that could take it are the HL7-maintained V2 code systems the IG publishes, `CodeSystem/v2-NNNN` (397 of them when the IG was built; the IG's `table-extensions-report.json` lists them under `tableOidCandidates`). Code systems maintained by others, such as SNOMED CT or LOINC, cannot be extended by HL7 and are not candidates. Decide whether code systems should carry the table OID too. If they should, the extension's context must be widened from ValueSet to CodeSystem as well. | to file | Project lead, 2026-12-08 |
| J39 | **Add the V2 table metadata extensions to the value sets of tables that are not in Chapter 2C, before CodeSystem/v2-tables is retired.** THO's `CodeSystem/v2-tables` is an index with one concept per HL7 Version 2 (V2) table, carrying facts about the table as concept properties: table OID, table type, binding realm, version introduced, steward and concept domain. The V2.9.1 vocabulary IG (UTG ticket UP-904) copies those facts onto each table's own ValueSet as extensions (`ext-v2-table-oid`, `ext-v2-table-type`, `ext-v2-binding-realm`, `ext-v2-version-introduced`, `ext-concept-domain`, and the core `structuredefinition-wg` for the steward), so that `v2-tables` can later be retired. It does that only for the tables in Chapter 2C of V2.9.1, because those are the only tables it publishes. THO still holds active value sets for tables that are not in Chapter 2C (0033 Route, for example), and their facts exist only in `v2-tables`. Retiring `v2-tables` before they are copied would lose them. Add the extensions to those value sets too, from their `v2-tables` rows. One complication: 35 `v2-tables` rows name a concept domain that does not exist in `CodeSystem/conceptdomains` (for example `ROUTE` for 0033, and `SiteAdminstered`, misspelt, for 0034), and 17 of those tables have an active value set. The project lead does not want concept domains added that Chapter 2C does not specify, so for those tables either leave `ext-concept-domain` off or decide the domain separately. Tables that are retired, or will be, need not be done: 0012 is retired by UP-904, and J35 retires 0033. | to file | Project lead, 2026-12-09 |
| J40 | **Assign a steward work group to 12 HL7-defined V2 tables that have none.** An HL7 Version 2 (V2) table's steward is the HL7 work group responsible for it. THO records it with the core `structuredefinition-wg` extension on the table's CodeSystem and, from the V2.9.1 vocabulary IG (UTG ticket UP-904) on, on its ValueSet too. For the tables in this item, neither Chapter 2C of V2.9.1 nor THO (the CodeSystem, or the `steward` property of `CodeSystem/v2-tables`) names a steward, so both resources are published without a work group. Chapter 2C calls each of these an HL7 table (HL7 defines and maintains the values; binding realm universal), so each clearly needs a steward. Decide the work group for each and add it to the CodeSystem and the ValueSet. The user-defined tables with the same gap are a separate item (J41), because their future is less certain. Table 0133 has no steward either, but it is retired. | to file | Project lead, 2026-12-10 |
| J41 | **Decide stewardship of 7 user-defined V2 tables that have no steward work group.** An HL7 Version 2 (V2) table's steward is the HL7 work group responsible for it. THO records it with the core `structuredefinition-wg` extension on the table's CodeSystem and, from the V2.9.1 vocabulary IG (UTG ticket UP-904) on, on its ValueSet too. For the tables in this item, neither Chapter 2C of V2.9.1 nor THO (the CodeSystem, or the `steward` property of `CodeSystem/v2-tables`) names a steward, so both resources are published without a work group. Chapter 2C calls each of these a user-defined table (HL7 may suggest values, but a site may use its own). 0276 has an example binding, 0359 an unspecified one, and the other five are representative. They are kept apart from the HL7-defined tables with the same gap (J40) because the ultimate fate of user-defined tables is uncertain: some may turn out to be HL7-defined, and others may not need HL7 vocabulary at all. For example, table 0092 (Re-Admission Indicator) is user-defined with a representative binding and has exactly one code. Decide, together with the fate of each table, whether it needs a steward and which. | to file | Project lead, 2026-12-10 |
| J42 | **Retire two V2 codes that Chapter 2C says are obsolete or withdrawn but leaves active: 0532 NP and 0355 CE.** In Chapter 2C of V2.9.1, each of these codes has a comment saying it is no longer in use, but its status column is empty, so the chapter never actually marks it deprecated or retired. THO 7.5.0 has the same gap: each code holds the comment in its `v2-concComment` property and has `status` = active. (1) Table 0532 (Expanded Yes/no Indicator; HL7-defined, steward InM, binding universal), `CodeSystem/v2-0532` 3.0.0: code `NP` ("not present"), comment "Obsolete as of v 2.7." (2) Table 0355 (Primary Key Value Type), `CodeSystem/v2-0355` 3.0.0: code `CE` ("Coded element"), comment "Withdrawn as of v2.6 - CE has been replaced by CNE and CWE". The V2.9.1 vocabulary IG publishes both codes as it found them (active, comment kept), because it changes concept status only on a ruling. A code that left the standard at V2.6 or V2.7 should not be active. Decide each code's status (retired, or deprecated first if THO's deprecation rules require that) and apply it in THO, with a note saying since when. | to file | Project lead, 2026-12-10 |

<!-- END future-jira-tickets -->

If the UCUM dimension filters on 0929–0932 (`canonical` = g, L, Cel, s)
turn out not to be usable in practice, the fallback agreed on 2026-11-20 is to
revert to "all codes" and add a ticket here to fix the definitions.

---

## 001 — Cross-references to sections of V2, with no version attached

**Raised** 2026-08-18 · **Scope** 5 tables, 97 places

Chapter 2C prose points at individual sections of V2 by clause number, and the
reference does not say which version of V2 the number belongs to. A clause
number is not stable across versions, so a bare `section 4.5.3.32` is only
resolvable if you already know which edition was meant.

| Table | Places | Field | What it looks like |
|---|---:|---|---|
| 0717 | 61 | `codedContent.definition`, `.comment` | `Section 2.31`, `Section 2.13`, `Section 2.15` — **and also** `Section 164.506`, `Section 164.522` |
| 0440 | 21 | `codedContent.comment` | `sections 6.5.6.14`, `section 4.5.2.1`, `sections 4.5.3.32 and 7.4.1.32` |
| 0396 | 7 | `codedContent.comment`, `.displayName` | `chapter 7`, `section 7.4.2.6`, `chapter 2` |
| 0356 | 6 | `codedContent.comment`, `.displayName` | `sections 2.8.28.6.1and 2.9.2`, `sections 2.16.93 and 2.7.2` |
| 0119 | 2 | `codedContent.comment` | `Chapter 12` |

### What to decide

1. **Which references are to V2 at all.** Table 0717's `Section 164.506`,
   `164.508`, `164.520`, `164.522` and `164.524` are **45 CFR** — the HIPAA
   Privacy Rule — not V2. They must not be rewritten as V2 links. The same
   table also carries genuine V2 references (`Section 2.13`, `2.31`), so the
   two kinds sit side by side in one field and cannot be told apart by shape
   alone.
2. **Which version each V2 reference means.** In some cases the surrounding
   prose says; in most it does not. A reference written when the chapter was
   drafted may point at a clause that has since moved.
3. **Whether they should become URLs into V2+.** If V2+ publishes a stable
   anchor per clause, a live link is far more useful than a number the reader
   has to go and look up — and it makes the reference verifiable, which a bare
   number never is. That argues for rewriting them, but only where the target
   is known with confidence.
4. **What to do where the target no longer exists.** Some clauses will have
   been renumbered or removed. A dangling link is worse than a bare number, so
   there needs to be an answer for that case before any rewriting starts.

### One thing to fix in passing

Table 0356 publishes `sections 2.8.28.6.1and 2.9.2` — no space before `and`.
Left as published during the fidelity load; it belongs with the other
missing-space defects listed under "Still outstanding" in the change log.

---

## 002 — Contact details embedded in code comments

**Raised** 2026-08-18 · **Scope** table 0396, at least 2 codes

Table 0396's comments carry postal addresses, phone numbers, fax numbers and
email addresses for the organizations that maintain external code lists:

```
National Council for Prescription Drug Programs, 924Ø East Raintree Drive, Scottsdale, AZ 8526Ø.
Phone: (48Ø) 477-1ØØØ
Fax: (48Ø) 767-1Ø42
e-mail: ncpdp@ncpdp.org
www.ncpdp.org
```

This is the kind of content that is out of date the moment it is published, and
it is the wrong place for it: a `concept.definition` is not a directory entry.
If the information is worth keeping, a URL to the organization's own page is
both shorter and self-maintaining. Fax numbers in particular are probably not
worth carrying forward at all.

---

## 003 — Digits written as characters that are not digits

**Raised** 2026-08-18 · **Scope** table 0396, 8 places

NCPDP's house style writes zero as a slashed O, and Chapter 2C reproduces it
faithfully: `924Ø East Raintree Drive`, `8526Ø`, `(48Ø) 477-1ØØØ`,
`(48Ø) 767-1Ø42`. The character is `Ø` (U+00D8, LATIN CAPITAL LETTER O WITH
STROKE), not the digit zero.

Preserved during the fidelity load, and correctly so — it is what the document
says. But a phone number that cannot be dialled by copying it, and a postcode
that will not match any postcode field, are not doing their job. Whether these
should become ordinary digits is a content decision, and it interacts with
entry 002: if the contact block goes, so does most of this.

---

## 004 — A non-breaking hyphen where an ordinary one is meant

**Raised** 2026-08-18 · **Scope** table 0945, 4 places

`pre‑configured` uses U+2011 NON-BREAKING HYPHEN rather than an ordinary
hyphen. It reads identically and it is almost certainly a typesetting artifact
from Word, but changing a character is a content change and was out of scope
for the fidelity load. Trivial to fix; listed so it is not forgotten.

---

## 005 — A definition that is a ditto mark

**Raised** 2026-08-18 · **Scope** table 0496, code `028`

The published definition is:

```
""      "" w/o Surgery Capability
```

The pair of ditto marks stands for the definition of the entry above it. ADR-0008
D7 preserves the spaces between them deliberately, because in the published
document they *are* the value. But a `concept.definition` reading `""      ""`
is meaningless to anyone reading the resource rather than the printed table,
and no consumer can resolve what "the entry above" was.

The fix is to write out what the ditto stands for. This is also listed as an
open question in ADR-0008 Batch B, because it has to be answered one way or
another before the CodeSystem is generated — the difference is that Batch B
only has to decide what the resource carries, whereas this entry is about
getting the content right.

---

## 006 — Symbolic names that are not valid code tokens

**Raised** 2026-08-18 · **Scope** 55 concept domains

Chapter 2C's symbolic name is used verbatim as the concept code, and 55 of them
contain spaces, apostrophes, commas or an en dash:

```
Collector'sComment*
PrimaryKeyValue–STF
Diet,Supplement,orPreferenceCode
```

Still undecided even for the fidelity load — see the review report. If the
decision there is to emit them verbatim, then cleaning them up belongs here,
along with whatever mapping is needed so that anything already using the
published spelling still resolves.

ADR-0008 D9 has already taken this decision for one case: concept domain
`Masterfile Action Code` (table 0180) uses THO's `MasterfileActionCode`. That
is the precedent to weigh, in both directions — it shows the cleanup is
acceptable in principle, and it shows each one was looked at individually.

---

## 007 — Published typos deliberately carried through

**Raised** 2026-08-18 · **Scope** roughly 33 places

The fidelity load preserves these because repairing them would change what the
document says, and in several cases the intent is genuinely ambiguous. They are
collected in the change log under "Still outstanding"; the short version:

| Kind | Places | Example |
|---|---:|---|
| A dash the spacing rule refused to repair | 3 | `Message is not -conformant` (0357), `Emergency -stop` (0368), `Default -.will be assumed` (0919) |
| A comma with no space after it | 10 | `Electroneuro (EEG, EMG,EP,PSG)` (0074) |
| A space before the punctuation that closes a clause | 20 | `Placer Applications .` (0119) |

Each needs a human to say what was meant. They are listed here rather than
treated as extraction problems because that is exactly what they are not: the
extraction is faithful and the document is wrong.

---

## 008 — Definitions that disagree with THO

**Raised** 2026-08-18 · **Scope** 5 concept domains

Chapter 2C and THO describe the same concept domain differently for
`Confidentiality` (0952), `ContainerForm` (0967), `Country` (0675),
`EmploymentStatus` (0066) and `ObservationMethod` (0626). Under ADR-0008 D1
THO's wording wins and the difference is recorded.

Four of the five are not two versions of one definition but two unrelated
definitions — Chapter 2C's `Country` says "The domain of possible values
specifying the type of Country" where THO says "Countries of the world. ISO
3166, part 1, alpha-3 set." Only 0952 is close, and there the difference is
markdown emphasis plus a stray space before a colon.

Going to **V2 Management and TSMG** for discussion. Whichever way each one
lands, the losing text should not simply be dropped: at minimum it is evidence
about what the two communities each thought the domain meant.

---

## 009 — Concept domain codes elide spaces, at a cost to readability

**Raised** 2026-09-16 · **Scope** 4 concept domains now, and the pattern generally

Four Chapter 2C symbolic names carried internal spaces where the other 759 did
not: `Employment Status ODH`, `Job Supervisory Level or Pay Grade`,
`SecurityLabelHandling Instructions` and `Masterfile Action Code` (0180). All
four are now written with the spaces removed, conforming to THO, which carries
no spaces in any concept domain code.

Conforming was the right call and it fixed two real problems. A spaced code is
unreachable by link — the IG Publisher drops spaces when it builds a page
anchor, so `#conceptdomains-Employment Status ODH` resolves to nothing. And
`Masterfile Action Code` squishes to `MasterfileActionCode`, which THO already
publishes, so 0180 stopped looking like a new concept and became the match it
always was. Concept count was unchanged at 1522: nothing merged, nothing
duplicated.

**The note worth keeping.** THO's own rendering elides the spaces rather than
preserving them for display. It arguably did not need to: a code and its
display string are different fields, and nothing stops a code system from
carrying `JobSupervisoryLevelorPayGrade` as the code while displaying *Job
Supervisory Level or Pay Grade*. The elision makes the longer codes measurably
harder to read — `JobSupervisoryLevelorPayGrade` hides the word boundary
between "Level" and "or". We are matching THO's pattern, not endorsing it. If
UTG ever revisits how concept domain codes are displayed, the display string is
the place to restore the spaces, and this is the argument for doing so.

**Not addressed here.** 51 codes still contain slashes, apostrophes,
parentheses, underscores, asterisks, commas, quotation marks or an en dash
(`Yes/noIndicator`, `Collector'sComment*`, `ValidCoded"Answers"`,
`PrimaryKeyValue–STF`). Those are recorded as
`symbolic_name_is_not_a_plain_token` divergences and are a separate question,
because removing them changes the code rather than only its spacing.

---

## The table ledger makes adjacent rulings easy to misattribute

**Observed 2026-11-05, while implementing the November batch of V2 Management
rulings.** Not a defect in Chapter 2C and not a defect in any artifact — a
defect in how *this guide* presents rulings, and it caused a real
misattribution that was caught only because the OIDs disagreed.

A ruling arrived saying the correct value set for table **0953** was
`ValueSet/v3-WorkScheduleODH`. It is not: that is table **0954**'s value set.
0953 is *Security Label Handling Instructions*, and its value set OID
`2.16.840.1.113883.1.11.20471` resolves to
`ValueSet/v3-SecurityControlObservationValue`.

**Why the mistake was easy to make.** On `table-ledger.html` the 0953 entry
sits between two rulings that both say "use the v3 value set instead" and
neither of which is about 0953: the 0952/0959 supersession note immediately
above it, and the 0954 suppression note immediately below, which names
`v3-WorkScheduleODH` about fifteen lines from the 0953 anchor. Every entry
uses the same heading level, the same callout styling, and the same phrasing.
Read at speed, the ruling below a heading looks like it belongs to the heading
above it.

A second factor compounded it: the source text for the 0953 ruling had a
corrupted URL — `htp://` and a `ti` ligature rendering
`Observa`+U+FB00-style breakage where `ValueSet-v3-SecurityControlObservationValue`
belonged — so the only legible value set name anywhere nearby was the
neighbouring table's.

**What would help.** Nothing here is wrong, so this is a readability change
rather than a correction. Three candidates, in increasing order of effort:
repeat the table number inside each ruling callout so a note is self-locating;
visually separate a table's own rulings from its neighbours' with a rule or
background; or render the value set a ruling names as a link with its OID in
the title attribute, so the artifact a ruling points at can be confirmed
without leaving the page.

**Why it is worth recording rather than just fixing.** The ledger is the
document committee members read when deciding what to rule on next. A
presentation that makes rulings easy to misattribute does not merely risk a
typo — it risks a ruling being *made* about the wrong table, which no
downstream check would catch, because a ruling is authority rather than
evidence. The OID cross-check that caught this one works only where the
chapter prints a value set OID and THO carries it.
