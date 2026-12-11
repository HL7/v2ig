#!/usr/bin/env python3
"""The Jira tickets to file after this IG's content is loaded into THO.

Why this is a module and not a markdown table
---------------------------------------------

The list began as a hand-edited table in
`v291-extracted/vocabulary-future-corrections.md`. The project lead wants
these tickets created through the Jira REST API when the time comes, so each
one is held here as a record with the fields that API needs, plus the fields
that tie it back to this guide (tables, codes, register item). Tests check the
cross-references, so a ticket cannot name a code that does not exist or a
register item that was renamed.

`render_future_jira_tickets.py` turns this list into:

* the markdown table in `vocabulary-future-corrections.md`, between the
  `BEGIN/END future-jira-tickets` markers (do not edit that table by hand),
* `v291-extracted/future-jira-tickets.json`, one Jira create-issue payload per
  ticket still to be filed.

Edit tickets here, then run the renderer.

Each record is an item for Jira, not necessarily a ticket of its own
---------------------------------------------------------------------

Several records may sensibly be grouped into one Jira ticket when they are
filed: for example the upper-case duplicate reviews J15-J19, or the
near-duplicate tables J33 and J34 (project lead, 2026-12-04). The ids below
number the items; when filing, decide the grouping and record the same
`jira_key` on every item a ticket covers.

Fields of a ticket
------------------

  id            "J1", "J2", ... -- this guide's own number, never reused
  summary       one line; becomes the Jira summary (Jira caps it at 255)
  description   the body, in plain text with light markdown
  status        "to file", "filed" or "done"
  jira_key      the Jira issue key once filed, e.g. "UP-901"; else None
  tables        the v2 table numbers the ticket is about
  codes         (table, code) pairs, where the ticket is about single codes
  register_item the register item behind it, or None
  source        who asked for it and when, in words
  condition     None, or a sentence saying what must happen before filing
                (e.g. waiting on TSMG, or "possible" tickets)
"""

# What a create-issue payload needs that this guide cannot know yet. The
# project key is the one UP-901 was filed in. HL7's Jira projects have their
# own required custom fields; read them from
# GET /rest/api/2/issue/createmeta?projectKeys=UP&expand=projects.issuetypes.fields
# when the tickets are about to be filed, and fill these in.
JIRA_PROJECT = "UP"
JIRA_ISSUE_TYPE = None   # unknown until createmeta is read
JIRA_LABELS = ["v2-vocabulary", "v291-chapter-2c"]

STATUSES = ("to file", "filed", "done")

DEPRECATION_ITEM = "esc-deprecation-flag-contradicts-status"

# The shared opening of J40 and J41 (V2 tables with no steward).
STEWARD_GAP_INTRO = (
    "An HL7 Version 2 (V2) table's steward is the HL7 work group responsible "
    "for it. THO records it with the core `structuredefinition-wg` extension "
    "on the table's CodeSystem and, from the V2.9.1 vocabulary IG (UTG "
    "ticket UP-904) on, on its ValueSet too. For the tables in this item, "
    "neither Chapter 2C of V2.9.1 nor THO (the CodeSystem, or the `steward` "
    "property of `CodeSystem/v2-tables`) names a steward, so both resources "
    "are published without a work group. ")
REVIEW_ITEM = "esc-deprecation-review-remaining-tables"

CASE_DUPLICATE_TEXT = (
    "THO carries each code of this table twice, once in the mixed case "
    "Chapter 2C prints (e.g. `Complete`) and once in upper case (e.g. "
    "`COMPLETE`). The upper-case copies are not in Chapter 2C and THO flags "
    "them deprecated in 2.9; this IG publishes them as deprecated. Review "
    "them for retirement. This could be resolved instead by setting "
    "`caseSensitive = false` on the CodeSystem, which would make each pair "
    "one code."
)


def _ticket(id, summary, description, *, status="to file", jira_key=None,
            tables=(), codes=(), register_item=None, source="",
            condition=None):
    """Build one ticket record. A function so every record has every field."""
    return {
        "id": id,
        "summary": summary,
        "description": description,
        "status": status,
        "jira_key": jira_key,
        "tables": list(tables),
        "codes": [list(pair) for pair in codes],
        "register_item": register_item,
        "source": source,
        "condition": condition,
    }


def _codes(table, codes):
    """(table, code) pairs for several codes in one table."""
    return [(table, code) for code in codes]


TICKETS = [
    _ticket(
        "J1", "Recover the full text of 15 truncated ValueSet descriptions",
        "Each of these ValueSet descriptions stops mid-word at about 250 "
        "characters, in Chapter 2C and in THO alike: 0038, 0170, 0254, 0315, "
        "0326, 0335, 0389, 0392, 0406, 0508, 0510, 0511, 0513, 0520, 0544. "
        "One more attempt is being made to get the full text from the source "
        "database (Frank); if it turns up before submission, fix the "
        "descriptions in this IG instead and drop this ticket.",
        tables=["0038", "0170", "0254", "0315", "0326", "0335", "0389",
                "0392", "0406", "0508", "0510", "0511", "0513", "0520",
                "0544"],
        register_item="esc-truncated-value-set-descriptions",
        source="V2+ tooling group, 2026-11-20",
        condition="Waiting on Frank: if he finds the full text, fix it in "
                  "this IG and drop the ticket."),
    _ticket(
        "J2", "Request OIDs from TSMG for new artifacts with no usable OID",
        "`ValueSet/v2-0347` has none: the chapter's value set OID "
        "(2.16.840.1.113883.21.224) stays with THO's v2-notAllCodes-0347, "
        "which J3 retires. Also confirm whether these remain usable or need "
        "HL7 OIDs: `ValueSet/v2-0955` and `v2-0958` carry CDC PHIN VADS OIDs "
        "(2.16.840.1.114222.4.11.7187 / .7186), and PHIN VADS is being "
        "decommissioned; `ValueSet/v2-0823` carries a VSAC OID "
        "(2.16.840.1.113762.1.4.1021.33). Rule: any new artifact that never "
        "had an OID that remains usable needs one.",
        tables=["0347", "0955", "0958", "0823"],
        source="Project lead, 2026-11-20",
        condition="TSMG decides the OIDs."),
    _ticket(
        "J3", "Retire THO's ValueSet/v2-notAllCodes-0347",
        "It names ISO 3166 part 1 for a part 2 table and enumerates two "
        "codes; this IG replaces it with `ValueSet/v2-0347`.",
        status="filed", jira_key="UP-901", tables=["0347"],
        register_item="esc-0347-iso3166",
        source="V2+ tooling group, 2026-11-20"),
    _ticket(
        "J4", "Retire THO's ValueSet/v2-0567 and ValueSet/v2-0568",
        "The tables should never have been created; their CodeSystems are "
        "already retired. This IG does nothing with them.",
        tables=["0567", "0568"],
        register_item="esc-0567-0568-deprecation",
        source="V2 Management, 2026-09-23"),
    _ticket(
        "J5", "External code system records for the CMS I/OCE code systems",
        "Records for the code systems used by 0458, 0459 and 0460, and the "
        "HCPCS system for 0467, so their value sets resolve.",
        status="filed", tables=["0458", "0459", "0460", "0467"],
        register_item="esc-0459-unresolvable-oid",
        source="V2 Management, 2026-11",
        condition="Raised; the ticket number is not recorded here yet."),
    _ticket(
        "J6", "Move PHIN VADS-hosted vocabulary to its new home(s)",
        "Once TSMG has settled where that is. Affected: 0956 (excluded from "
        "this IG for now, nothing published; esc-0956-no-stable-home stays "
        "open); 0955 and 0958 (published, carrying PHIN VADS OIDs; see J2); "
        "0227 (its description links to PHIN VADS, as THO's does). Until "
        "then the existing, likely-to-break PHIN VADS references stay as "
        "they are.",
        tables=["0956", "0955", "0958", "0227"],
        register_item="esc-0956-no-stable-home",
        source="Issue resolutions, PHIN VADS entry, 2026-11-20",
        condition="After TSMG settles the new homes."),
    _ticket(
        "J7", "Deprecate ISO and ISO+ in table 0396",
        "Chapter 2C lists both as current, with the same display and comment "
        "(\"ISO 2955.83 (units of measure) with HL7 extensions\"). Both "
        "almost certainly should be deprecated. THO already flags `ISO` "
        "deprecated in 2.9 while its status says active; this IG leaves that "
        "as it is.",
        tables=["0396"], codes=_codes("0396", ["ISO", "ISO+"]),
        register_item=DEPRECATION_ITEM, source="Project lead, 2026-11-24"),
    _ticket(
        "J8", "Retire 2.3.2 in table 0104",
        "Not in Chapter 2C; this IG publishes it as deprecated.",
        tables=["0104"], codes=[("0104", "2.3.2")],
        register_item=DEPRECATION_ITEM, source="Project lead, 2026-11-24"),
    _ticket(
        "J9", "Retire LNB and LV in table 0163",
        "Not in Chapter 2C, but they look like they belong in THO; this IG "
        "keeps them deprecated.",
        tables=["0163"], codes=_codes("0163", ["LNB", "LV"]),
        register_item=DEPRECATION_ITEM, source="Project lead, 2026-11-24"),
    _ticket(
        "J10", "Possibly retire O (Other) in table 0200",
        "Not in Chapter 2C; this IG publishes it deprecated and still "
        "active, the safer choice.",
        tables=["0200"], codes=[("0200", "O")],
        register_item=DEPRECATION_ITEM, source="Project lead, 2026-11-24",
        condition="Possible ticket: file only if still wanted."),
    _ticket(
        "J11", "Retire \"2 ...\" in table 0359",
        "An obvious candidate for retirement. Not in Chapter 2C; this IG "
        "publishes it as deprecated (THO: active, deprecated in 2.9).",
        tables=["0359"], codes=[("0359", "2 ...")],
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-24"),
    _ticket(
        "J12", "Make OM1-OM6 in table 0175 inactive",
        "A range written as a code. THO already says deprecated, and this "
        "IG leaves it deprecated.",
        tables=["0175"], codes=[("0175", "OM1-OM6")],
        register_item=DEPRECATION_ITEM,
        source="Project lead, 2026-11-24; confirmed 2026-11-30"),
    _ticket(
        "J13", "Review the two \"not present\" codes in table 0207 for "
               "retirement",
        "THO carries `Not present` (in Chapter 2C, status D) and `not "
        "present` (not in Chapter 2C, flagged deprecated in 2.9). Both are "
        "deprecated in THO and stay deprecated in this IG.",
        tables=["0207"], codes=_codes("0207", ["Not present", "not present"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J14", "Review the six codes in table 0272 missing from Chapter 2C "
               "for retirement",
        "1, 2, 3, RE, UC and VR are in THO but not in Chapter 2C, flagged "
        "deprecated in 2.9. THO says active; this IG publishes them as "
        "deprecated.",
        tables=["0272"],
        codes=_codes("0272", ["1", "2", "3", "RE", "UC", "VR"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J15", "Review the upper-case duplicate codes in table 0277",
        CASE_DUPLICATE_TEXT,
        tables=["0277"],
        codes=_codes("0277", ["COMPLETE", "NORMAL", "TENTATIVE"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J16", "Review the upper-case duplicate codes in table 0278",
        CASE_DUPLICATE_TEXT + " Separately, this IG publishes `DC` as "
        "retired and inactive.",
        tables=["0278"],
        codes=_codes("0278", ["BLOCKED", "BOOKED", "CANCELLED", "COMPLETE",
                              "DELETED", "OVERBOOK", "PENDING", "STARTED",
                              "WAITLIST"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J17", "Review the upper-case duplicate codes in table 0279",
        CASE_DUPLICATE_TEXT,
        tables=["0279"],
        codes=_codes("0279", ["CONFIRM", "NO", "NOTIFY", "YES"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J18", "Review the upper-case duplicate codes in table 0281",
        CASE_DUPLICATE_TEXT,
        tables=["0281"],
        codes=_codes("0281", ["HOM", "LAB", "MED", "PSY", "RAD", "SKN"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J19", "Review the upper-case duplicate codes in table 0294",
        CASE_DUPLICATE_TEXT,
        tables=["0294"],
        codes=_codes("0294", ["PREFSTART", "PREFEND", "MON", "TUE", "WED",
                              "THU", "FRI", "SAT", "SUN"]),
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J20", "Clean up table 0354 Message Structure",
        "Several issues, to be settled before any deprecation or retirement "
        "decision. (1) The display and definition values are the message "
        "types that use each structure: useful information, but not "
        "appropriate as a display or definition. (2) The code system "
        "description does not limit the concepts to structures used in the "
        "current version of V2, which brings into question whether any of "
        "them should be deprecated; that needs clarifying first. This IG "
        "leaves the 55 codes THO carries that Chapter 2C does not list "
        "exactly as THO has them.",
        tables=["0354"], register_item=REVIEW_ITEM,
        source="Project lead, 2026-11-30"),
    _ticket(
        "J21", "Clarify which V2 version table 0440 Data Types applies to",
        "Many concepts are active in THO while also saying they are "
        "withdrawn (CE, CK, and others), which makes no sense. The table "
        "needs a statement of which version of V2 it applies to before the "
        "statuses can be put right. This IG leaves 0440 alone, except that "
        "the chapter's D status is published (LA1 and LA2, `B` in THO, "
        "publish deprecated) and CNS is published as THO has it.",
        tables=["0440"], register_item=REVIEW_ITEM,
        source="Project lead, 2026-11-30"),
    _ticket(
        "J22", "Retire the ellipsis code \"...\" in table 0418",
        "Chapter 2C lists \"...\" as deprecated, so this IG publishes it "
        "deprecated. An ellipsis is a placeholder for more rows, never a "
        "concept, so it should be retired and marked inactive.",
        tables=["0418"], codes=[("0418", "...")],
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J23", "Retire the ellipsis code \"...\" in table 0466",
        "Chapter 2C lists \"...\" as deprecated, so this IG publishes it "
        "deprecated. An ellipsis is a placeholder for more rows, never a "
        "concept, so it should be retired and marked inactive. (0466 is also "
        "one of the tables the Financial Management WG is being asked "
        "about.)",
        tables=["0466"], codes=[("0466", "...")],
        register_item=REVIEW_ITEM, source="Project lead, 2026-11-30"),
    _ticket(
        "J24", "Publish a value set for table 0956 Job Supervisory Level or "
               "Pay Grade",
        "Deferred from this IG: the codes' only homes are a withdrawn FHIR "
        "3.3 draft (supervisory-level-odh-us) and a PHIN VADS entry being "
        "decommissioned. Once TSMG settles where PHIN VADS content goes "
        "(J6), publish the value set there.",
        tables=["0956"], register_item="esc-0956-no-stable-home",
        source="Project lead, 2026-11-30",
        condition="After J6: TSMG must settle the PHIN VADS home first."),
    _ticket(
        "J25", "Review whether 0466, 0468, 0469 and 0470 are CMS I/OCE "
               "content",
        "Are these tables' codes CMS's, from the I/OCE specification, like "
        "0458, 0459, 0460 and 0467? If so, each needs an external code "
        "system record in THO and a value set over it, and the v2 "
        "CodeSystem should be retired. The project lead expects 0470's codes "
        "to have genuinely originated in HL7, in which case 0470 stays as it "
        "is. The Financial Management WG was asked and did not reply, so "
        "the V2.9.1 vocabulary IG took the conservative approach from a UTG "
        "standpoint: all four code systems and value sets stay as they are, "
        "at THO's 3.0.0.",
        tables=["0466", "0468", "0469", "0470"],
        register_item="esc-gp2-oce-siblings",
        source="Register, 2026-11; decided at the V2 Management call, "
               "2026-12-04",
        condition="Downstream of the Pro Forma work."),
    _ticket(
        "J26",
        "Duplicate CodeSystem.name and ValueSet.name values across THO: "
        "review, and consider a uniqueness policy",
        "Several THO terminology resources share a `name` with another "
        "resource of the same type. `name` is the computer-processable "
        "label, and tooling can resolve a resource by it: FSH, for example, "
        "lets an author reference a value set or code system by name. Where "
        "two resources share a name, such a reference is ambiguous and can "
        "silently resolve to the wrong one. Changing a name is itself a "
        "breaking change for anything that already references it, which is "
        "why the V2.9.1 vocabulary IG did not rename these and is raising "
        "this ticket instead.\n\n"
        "Found in THO 7.3.0 merged with the V2.9.1 vocabulary IG (2026-12-02), "
        "36 groups. The review should not be limited to v2 artifacts:\n"
        "- Within v2: CodeSystem AllowSubstitution (0161, 0279), "
        "FormularyStatus (0473, 0478), ItemStatus (0625, 0776), "
        "OrganizationUnitType (0406, 0474), ProviderRole (0286, 0443); "
        "ValueSet Hl7VSFormularyStatus (0473, 0478), Hl7VSProviderRole "
        "(0286, 0443), Hl7VSActionCode (0065, 0287, v2-0323), "
        "Hl7VSNameAddressRepresentation (0465, v2-4000), Hl7VSVolumeUnits "
        "(0930, v2-0568), Hl7VSWeightUnits (0929, v2-0567); CodeSystem "
        "NameAddressRepresentation (0465, v2-4000), SequenceCondition (0504, "
        "v2-0524).\n"
        "- v2 against v3: CodeSystem Confidentiality, LivingArrangement, "
        "LocalRemoteControlState, MaritalStatus, MessageWaitingPriority, "
        "ModifyIndicator, ProcessingMode, QueryPriority, RelationalOperator, "
        "ResponseLevel, ResponseModality, RouteOfAdministration, Sequencing, "
        "SpecimenType; ValueSet Confidentiality, InformationSensitivityPolicy, "
        "WorkClassificationODH.\n"
        "- Outside v2: CodeSystem AlternativeCodeKind "
        "(codesystem-altcode-kind, composition-altcode-kind), ContainerCap "
        "(container-cap, v3-ContainerCap); ValueSet AlternativeCodeKind, "
        "CompositeMeasureScoring (v3-CompositeMeasureScoring, "
        "composite-measure-scoring), ContainerCap, DischargeDisposition "
        "(encounter-discharge-disposition, v3-DischargeDisposition).\n\n"
        "Policy (project lead, 2026-12-04): names must be unique, at least "
        "among resources of the same type, even though THO's XSLT does not "
        "enforce it, because FSH can reference resources by name. Rename the "
        "duplicates above, and consider adding a uniqueness check to the "
        "UTG build.",
        tables=["0002", "0065", "0091", "0161", "0162", "0179", "0207", "0209",
                "0220", "0279", "0286", "0287", "0366", "0394", "0395", "0397",
                "0406", "0443", "0465", "0473", "0474", "0478", "0487", "0504",
                "0520", "0625", "0719", "0776", "0907", "0929", "0930", "0952",
                "0959"],
        register_item="esc-duplicate-resource-titles",
        source="Project lead, 2026-12-02"),
    _ticket(
        "J27",
        "Table 0396: list every code system in THO, and break out the HL7nnnn "
        "and ISO families into their own code systems",
        "Table 0396 (Coding System) should have an entry for every code "
        "system that exists in THO, HL7-defined and external alike; today it "
        "does not.\n\n"
        "Some of 0396's content should also move into separate code systems. "
        "The main case is `HL7nnnn`, a single code standing for every v2 "
        "table. Instead there should be a code system that enumerates the v2 "
        "tables (HL70001, HL70002, ...), and a 0396 value set whose "
        "compose includes both the 0396 code system and that new code "
        "system. The ISO standard codes are a similar case: either a "
        "separate code system included the same way, or enumerated directly "
        "in 0396; either could work.",
        tables=["0396"],
        source="Project lead, 2026-12-03",
        condition="After this IG is prepared."),
    _ticket(
        "J28",
        "Possibly retire THO's CodeSystem and ValueSet v2-4000",
        "THO publishes CodeSystem and ValueSet `v2-4000` (title "
        "`name-addressRepresentation`), which duplicate table 0465 "
        "(Name/Address Representation) in name and title. There is no table "
        "4000 in Chapter 2C. The V2.9.1 vocabulary IG retitled 0465 and left "
        "v2-4000 alone. Retire v2-4000 if it turns out to have no purpose.",
        tables=["0465"],
        source="Project lead, 2026-12-03",
        condition="Waiting on the reply to the project lead's email asking "
                  "what v2-4000 is and why it exists."),
    _ticket(
        "J29",
        "Retire CodeSystem and ValueSet v2-0657 (Device Type)",
        "Table 0657 is an example, not a usable code system. Anything bound "
        "to it should bind to a concept domain instead (an extension will "
        "support binding to a concept domain). The V2.9.1 vocabulary IG "
        "leaves both resources unchanged meanwhile.",
        tables=["0657"],
        source="Project lead, 2026-12-03"),
    _ticket(
        "J30",
        "Retire CodeSystem v2-0191, and retire ValueSet v2-0191 or point it "
        "at the MIME types code system",
        "Table 0191 (Type of Referenced Data) was replaced by IANA MIME types "
        "after v2.6. Retire the code system; then either retire the value "
        "set or redirect its compose to the MIME types code system. V2 "
        "Management kept this as a separate item when it ruled on the codes "
        "0191 omits (2026-12-04).",
        tables=["0191"],
        register_item="esc-concepts-absent-from-chapter",
        source="Project lead, 2026-12-03; kept by V2 Management, "
               "2026-12-04"),
    _ticket(
        "J31",
        "Review CodeSystem and ValueSet v2-0682 (Sterilization Device "
        "Status) against ValueSet v2-0962 (Device Status)",
        "ValueSet v2-0962 (Device Status) draws on FHIR's "
        "`http://hl7.org/fhir/device-status`, while table 0682 carries its "
        "own v2 code system for device status. 0682's context is specific "
        "(the state of a sterilization device, used in the SCD segment), "
        "which argues for keeping it; the V2.9.1 vocabulary IG retitled it "
        "Sterilization Device Status. Decide whether to keep 0682 as it is, "
        "point ValueSet v2-0682's compose at ValueSet v2-0962, or retire "
        "0682.",
        tables=["0682", "0962"],
        source="Project lead, 2026-12-03"),
    _ticket(
        "J32",
        "Retire D (Spouse dependent) in table 0223",
        "D duplicates S (Spouse Dependent) apart from capitalisation. It is "
        "not in Chapter 2C; THO says active, so the V2.9.1 vocabulary IG "
        "publishes it deprecated under V2 Management's rule for codes the "
        "chapter omits.",
        tables=["0223"], codes=[("0223", "D")],
        register_item="esc-concepts-absent-from-chapter",
        source="V2 Management, 2026-12-04"),
    _ticket(
        "J33",
        "Retire one of the identical code systems of tables 0473 and 0478 "
        "(Formulary Status)",
        "CodeSystem v2-0473 (Formulary Status) and v2-0478 (Local Formulary "
        "Status) appear to have exactly the same content. Retire one, and "
        "have both value sets, v2-0473 and v2-0478, compose over the one "
        "that remains.",
        tables=["0473", "0478"],
        register_item="esc-duplicate-resource-titles",
        source="V2 Management, 2026-12-04"),
    _ticket(
        "J34",
        "Review tables 0625 (Item Availability) and 0776 (Item Status): "
        "two user-defined tables for the same concepts",
        "Craig Newman: \"Again, these two are virtually identical (different "
        "codes but exact same concepts). Why do we have 2 user defined "
        "tables?\" Decide whether both are needed.",
        tables=["0625", "0776"],
        register_item="esc-duplicate-resource-titles",
        source="V2 Management, 2026-12-04"),
    _ticket(
        "J35",
        "Retire THO's CodeSystem and ValueSet for table 0033",
        "Table 0033 (Route) is not in Chapter 2C (V2.9.1): it left the "
        "standard long ago, replaced by another table. THO still publishes "
        "`CodeSystem/v2-0033` and `ValueSet/v2-0033` (3.0.0, 28 codes) as "
        "active. Retire them. The V2.9.1 vocabulary IG does not publish "
        "table 0033, because it publishes only tables Chapter 2C carries. "
        "Table 0012 (Stock Location) was in this item too; after feedback "
        "from V2 Management, the IG's UTG submission (UP-904) retires its "
        "CodeSystem and ValueSet itself (project lead, 2026-12-10).",
        tables=["0033"],
        source="Project lead, 2026-12-04; 0012 removed 2026-12-10"),
    _ticket(
        "J36",
        "Fix THO's ValueSet/v2-0005, which is active over a retired code "
        "system",
        "THO's `CodeSystem/v2-0005` (Race) is retired and kept in "
        "`retired/codeSystems/`, but `ValueSet/v2-0005` (4.0.0, title "
        "`PHVS_Race_HL7_2x`) is still active in `v2/valueSets/`, "
        "enumerating CDC Race and Ethnicity codes over "
        "`urn:oid:2.16.840.1.113883.6.238`. Decide what it should be "
        "(retired, or corrected) and fix it. This IG leaves it alone: "
        "Chapter 2C makes table 0005 concept domain only.",
        tables=["0005"],
        source="Project lead, 2026-12-04"),
    _ticket(
        "J37",
        "Remove the v2 table numbers from concept domain displays in "
        "CodeSystem/conceptdomains",
        "586 concept displays in THO's `CodeSystem/conceptdomains` end in "
        "the v2 table number in parentheses, e.g. `Administrative Sex "
        "(0001)` for code `AdministrativeSex`. A concept domain is "
        "independent of any v2 table, so the number does not belong in its "
        "display. Remove it. (The V2.9.1 vocabulary IG's rewrite of "
        "`v2-tables` uses the domain code in `vocab-domain`, so it does not "
        "depend on these displays.)",
        source="Project lead, 2026-12-07"),
    _ticket(
        "J38",
        "Consider carrying the V2 table OID on HL7 V2 code systems as well "
        "as on value sets",
        "Every HL7 Version 2 (V2) table has an OID of its own, for example "
        "2.16.840.1.113883.12.1 for table 0001 (Administrative Sex). It is "
        "different from the OIDs of the table's code system and value set. "
        "Until now THO held it in only one place: the `v2-table-oid` "
        "property of `CodeSystem/v2-tables`, THO's index of V2 tables. The "
        "V2.9.1 vocabulary IG (UTG ticket UP-904) moves it onto each table's "
        "ValueSet, with a new extension, "
        "`http://terminology.hl7.org/StructureDefinition/ext-v2-table-oid`, "
        "because a value set is the closer stand-in for a table and every "
        "table with content has one. A code system could carry the same "
        "OID with the same extension, but the project lead chose not to do "
        "that yet (2026-12-08). The code systems that could take it are the "
        "HL7-maintained V2 code systems the IG publishes, "
        "`CodeSystem/v2-NNNN` (397 of them when the IG was built; the IG's "
        "`table-extensions-report.json` lists them under "
        "`tableOidCandidates`). Code systems maintained by others, such as "
        "SNOMED CT or LOINC, cannot be extended by HL7 and are not "
        "candidates. Decide whether code systems should carry the table OID "
        "too. If they should, the extension's context must be widened from "
        "ValueSet to CodeSystem as well.",
        source="Project lead, 2026-12-08"),
    _ticket(
        "J39",
        "Add the V2 table metadata extensions to the value sets of tables "
        "that are not in Chapter 2C, before CodeSystem/v2-tables is retired",
        "THO's `CodeSystem/v2-tables` is an index with one concept per HL7 "
        "Version 2 (V2) table, carrying facts about the table as concept "
        "properties: table OID, table type, binding realm, version "
        "introduced, steward and concept domain. The V2.9.1 vocabulary IG "
        "(UTG ticket UP-904) copies those facts onto each table's own "
        "ValueSet as extensions (`ext-v2-table-oid`, `ext-v2-table-type`, "
        "`ext-v2-binding-realm`, `ext-v2-version-introduced`, "
        "`ext-concept-domain`, and the core `structuredefinition-wg` for the "
        "steward), so that `v2-tables` can later be retired. It does that "
        "only for the tables in Chapter 2C of V2.9.1, because those are the "
        "only tables it publishes. THO still holds active value sets for "
        "tables that are not in Chapter 2C (0033 Route, for example), and "
        "their facts exist only in `v2-tables`. Retiring `v2-tables` before "
        "they are copied would lose them. Add the extensions to those value "
        "sets too, from their `v2-tables` rows. One complication: 35 "
        "`v2-tables` rows name a concept domain that does not exist in "
        "`CodeSystem/conceptdomains` (for example `ROUTE` for 0033, and "
        "`SiteAdminstered`, misspelt, for 0034), and 17 of those tables have "
        "an active value set. The project lead does not want concept "
        "domains added that Chapter 2C does not specify, so for those "
        "tables either leave `ext-concept-domain` off or decide the domain "
        "separately. Tables that are retired, or will be, need not be "
        "done: 0012 is retired by UP-904, and J35 retires 0033.",
        source="Project lead, 2026-12-09"),
    _ticket(
        "J40",
        "Assign a steward work group to 12 HL7-defined V2 tables that have "
        "none",
        STEWARD_GAP_INTRO +
        "Chapter 2C calls each of these an HL7 table (HL7 defines and "
        "maintains the values; binding realm universal), so each clearly "
        "needs a steward. Decide the work group for each and add it to the "
        "CodeSystem and the ValueSet. The user-defined tables with the same "
        "gap are a separate item (J41), because their future is less "
        "certain. Table 0133 has no steward either, but it is retired.",
        tables=["0119", "0121", "0291", "0299", "0384", "0487", "0936",
                "0937", "0938", "0939", "0940", "0942"],
        source="Project lead, 2026-12-10"),
    _ticket(
        "J41",
        "Decide stewardship of 7 user-defined V2 tables that have no "
        "steward work group",
        STEWARD_GAP_INTRO +
        "Chapter 2C calls each of these a user-defined table (HL7 may "
        "suggest values, but a site may use its own). 0276 has an example "
        "binding, 0359 an unspecified one, and the other five are "
        "representative. They are kept apart from the HL7-defined tables "
        "with the same gap (J40) because the ultimate fate of user-defined "
        "tables is uncertain: some may turn out to be HL7-defined, and "
        "others may not need HL7 vocabulary at all. For example, table 0092 "
        "(Re-Admission Indicator) is user-defined with a representative "
        "binding and has exactly one code. Decide, together with the fate "
        "of each table, whether it needs a steward and which.",
        tables=["0092", "0276", "0277", "0278", "0279", "0359", "0948"],
        source="Project lead, 2026-12-10"),
    _ticket(
        "J42",
        "Retire two V2 codes that Chapter 2C says are obsolete or withdrawn "
        "but leaves active: 0532 NP and 0355 CE",
        "In Chapter 2C of V2.9.1, each of these codes has a comment saying "
        "it is no longer in use, but its status column is empty, so the "
        "chapter never actually marks it deprecated or retired. THO 7.5.0 "
        "has the same gap: each code holds the comment in its "
        "`v2-concComment` property and has `status` = active. (1) Table "
        "0532 (Expanded Yes/no Indicator; HL7-defined, steward InM, binding "
        "universal), `CodeSystem/v2-0532` 3.0.0: code `NP` (\"not "
        "present\"), comment \"Obsolete as of v 2.7.\" (2) Table 0355 "
        "(Primary Key Value Type), `CodeSystem/v2-0355` 3.0.0: code `CE` (\"Coded "
        "element\"), comment \"Withdrawn as of v2.6 - CE has been replaced "
        "by CNE and CWE\". The V2.9.1 vocabulary IG publishes both codes as "
        "it found them (active, comment kept), because it changes concept "
        "status only on a ruling. A code that left the standard at V2.6 or "
        "V2.7 should not be active. Decide each code's status (retired, or "
        "deprecated first if THO's deprecation rules require that) and "
        "apply it in THO, with a note saying since when.",
        codes=[("0532", "NP"), ("0355", "CE")],
        tables=["0532", "0355"],
        source="Project lead, 2026-12-10"),
]


def tickets_by_table():
    """Ticket ids keyed by table number, for pages that list them per table."""
    index = {}
    for ticket in TICKETS:
        for table in ticket["tables"]:
            index.setdefault(table, []).append(ticket)
    return index


def jira_payload(ticket):
    """The Jira REST create-issue body for one ticket.

    `missing` lists the fields still unknown (see JIRA_ISSUE_TYPE), so a
    filing script can refuse to send an incomplete payload.
    """
    description = ticket["description"]
    if ticket["codes"]:
        listed = ", ".join(f"{table} {code}" for table, code in ticket["codes"])
        description += f"\n\nCodes: {listed}"
    if ticket["tables"]:
        description += f"\nTables: {', '.join(ticket['tables'])}"
    description += (f"\n\nRaised by the V2.9.1 vocabulary IG as {ticket['id']}"
                    f" ({ticket['source']}).")
    fields = {
        "project": {"key": JIRA_PROJECT},
        "summary": ticket["summary"],
        "description": description,
        "issuetype": {"name": JIRA_ISSUE_TYPE},
        "labels": list(JIRA_LABELS),
    }
    missing = [name for name, value in (("issuetype", JIRA_ISSUE_TYPE),)
               if value is None]
    return {"id": ticket["id"], "condition": ticket["condition"],
            "missing": missing, "fields": fields}
