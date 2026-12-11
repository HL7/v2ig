#!/usr/bin/env python3
"""Rewrite THO's `CodeSystem/v2-tables` to agree with this IG and Chapter 2C.

`v2-tables` is THO's index of V2 tables: one concept per table, carrying the
table's OIDs, canonical URLs, type, steward, binding and concept domain as
concept properties. This IG changes many of those facts (new canonicals,
retired and superseded tables, OIDs), so the index has to change with it.
The vocab IG itself does not publish `v2-tables`; this file goes to UTG only,
copied there by `sync_utg_branch.py` to `v2/v2-tables.xml`.

Input
-----

The starting point is the THO 7.5.0 snapshot (`tho-r5/CodeSystem-v2-tables.json`),
not UTG's `v2/v2-tables.xml`. The two had identical content on 2026-12-07, but
the sync step overwrites UTG's file with this script's output, so reading it
would make every run start from the previous run's result. The snapshot is
pinned and never written to.

What changes (project lead's decisions, 2026-12-04 and 2026-12-07)
------------------------------------------------------------------

Neither THO nor Chapter 2C is the definitive source for every entry, so each
field has its own source:

  display            The IG's ValueSet.title, without a trailing " (v2)".
                     THO's display stays where the IG writes no value set,
                     for retired tables, and for 0657 (KEEP_THO_DISPLAY).
  OIDs and URLs      From the IG's resource where the IG writes one, else
                     THO's. For a value-set-only table, `v2-cs-uri` is the
                     system(s) the value set composes over.
  v2-cs-uri,         Stay type `code`, rendered as plain text. Retyping them
  v2-vs-uri          `string` would make the publisher link them, but a URL
                     it resolves is shown as the resource's title instead of
                     the URL, and the URL must be shown (project lead,
                     2026-12-08). So no hyperlinks.
  v2-table-type      Chapter 2C's type ("External", not "Externally defined").
                     Where the chapter says "undefined" (only 0133), THO's
                     value stays. 0458 is "External" whatever the chapter
                     says (TABLE_TYPE_OVERRIDES).
  v2-cld             THO's values stay; the description now says what the
                     numbers mean. New rows get theirs from NEW_ROW_CLD.
  v2-binding         Chapter 2C's binding realm as words ("universal",
                     "example", ...) rather than THO's numeric code. Rows the
                     chapter does not cover get the words for THO's code.
  vocab-domain       The concept domain's CODE in `conceptdomains` (e.g.
                     "AdministrativeSex"), never its display. THO's value
                     stays where it is a conceptdomains code; otherwise
                     Chapter 2C's symbolic name, if conceptdomains has it.
  v2-cs-version      Removed, declaration and values (it was 10 on 625 rows
                     and meant nothing).
  steward,           THO's values stay. `v2-where-used` is known to hold wrong
  v2-where-used,     values; fixing them is out of scope.
  definition
  retired tables     Get a `status` property of `retired`, and a comment
                     saying so and naming the replacement. No `inactive`
                     property is added (project lead, 2026-12-07). The
                     same goes for tables outside Chapter 2C that the UTG
                     submission retires (OUTSIDE_CHAPTER_RETIREMENTS).
  new rows           0820, 0823, 0955 and 0958 have published value sets but
                     no row in THO; they get one, filled from Chapter 2C and
                     the IG. Concept-domain-only tables get no row.

Also fixed: four rows (0078, 0725, 0952, 0959) carry the misspelled,
undeclared property code `v2cs-uri`; it becomes `v2-cs-uri`. The steward
property declaration had its extension after `code`, which FHIR XML does not
allow; elements are written in FHIR order.

The CodeSystem's version goes from 7.0.0 to 8.0.0 and its `date` becomes
NEW_DATE (project lead, 2026-12-11). Its stale description ("the URIs do not
resolve") is left alone.

Usage:
    python3 tooling/scripts/write_v2_tables.py
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from utg_xml import Node, render_document  # noqa: E402
from write_utg_xml import work_group_code  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
THO_V2_TABLES = PROJECT_ROOT / "tho-r5" / "CodeSystem-v2-tables.json"
VOCAB_DIR = PROJECT_ROOT / "v291-extracted" / "vocabulary"
GENERATED_DIR = PROJECT_ROOT / "v291-fhir" / "utg"
WRITE_REPORT = PROJECT_ROOT / "v291-fhir" / "utg-write-report.json"
CONCEPT_DOMAINS_JSON = PROJECT_ROOT / "v291-fhir" / "CodeSystem-conceptdomains.json"
OUTPUT_PATH = PROJECT_ROOT / "v291-fhir" / "v2-tables.xml"
CHANGES_PATH = PROJECT_ROOT / "v291-fhir" / "v2-tables-changes.json"

NEW_VERSION = "8.0.0"
NEW_DATE = "2026-12-11"

# Tables with a published value set but no row in THO's v2-tables.
NEW_ROWS = ("0820", "0823", "0955", "0958")

# THO's numeric v2-binding codes, and the Chapter 2C realm each stands for.
# Inferred from 400+ tables where both are present and agree.
BINDING_REALMS = {
    "0": "unspecified",
    "1": "example",
    "2": "representative",
    "3": "universal",
    "4": "US realm",
}

REMOVED_PROPERTIES = ("v2-cs-version",)
MISSPELLED_PROPERTIES = {"v2cs-uri": "v2-cs-uri"}

STATUS_PROPERTY = {
    "code": "status",
    "uri": "http://hl7.org/fhir/concept-properties#status",
    "description": "Status of the table",
    "type": "code",
}
BINDING_DESCRIPTION = "V2 Binding Realm"

# The meaning of v2-cld's numbers (project lead, 2026-12-07). THO's
# description was just "V2 VS CLD Type".
CLD_DESCRIPTION = (
    "Categorization of Content Logical Definition for the V2 value set "
    "informing the table, as printed in the V2 ballot. 0=no expansion, "
    "1=all codes, 2=enumerated, 3=V3 value set definition, 4=unique "
    "intensional definition, 5=non-HL7 value set definition, 6=FHIR value "
    "set definition.")

# v2-cld for the new rows, read off each IG value set's compose: one that
# includes whole code systems is "all codes", one that lists concepts is
# "enumerated". Chapter 2C agrees for 0820, 0955 and 0958; for 0823 its
# Content Logical Definition column holds "HL7-EXT", which is not a CLD.
NEW_ROW_CLD = {"0820": "2", "0823": "2", "0955": "1", "0958": "1"}

# Table types where Chapter 2C is wrong and its type is not used.
TABLE_TYPE_OVERRIDES = {
    "0458": ("External", "Project lead, 2026-12-07: 0458 (OCE Edit Code) is "
                         "externally defined; Chapter 2C's \"User\" is wrong."),
}
COMMENT_PROPERTY = "v2-codes-table-comment"

# Tables outside Chapter 2C whose THO CodeSystem and ValueSet the UTG
# submission retires, with the comment their row gets. The IG does not
# publish these tables; write_table_extensions.py writes the retired UTG
# files. 0012: project lead, 2026-12-10, after V2 Management feedback.
OUTSIDE_CHAPTER_RETIREMENTS = {
    "0012": "Retired. Not used after version 2.2 of the Standard, and not "
            "in Chapter 2C (V2.9.1).",
}

# Tables whose IG ValueSet.title is not usable as a display, so THO's stays.
# Retired tables keep THO's display too (see update_row): a retired value
# set's title can be a bare name such as "InformationSensitivityPolicy".
KEEP_THO_DISPLAY = {
    "0657": "The IG leaves THO's ValueSet/v2-0657 unchanged (Jira J29), and "
            "its title is the symbolic name hl7VS-deviceType.",
}

# Chapter 2C stewards that write_utg_xml's work group map does not cover.
EXTRA_STEWARDS = {"PH": "pher"}

# The order a new row's properties are written in (THO's usual order).
NEW_ROW_ORDER = (
    "v2-table-oid", "v2-cs-oid", "v2-cs-uri", "v2-vs-oid", "v2-vs-uri",
    "v2-cld", "v2-table-type", "steward", "v2-where-used", "v2-binding",
    "v2-version-tbl-introduced", "v2-version-csvs-introduced", "vocab-domain",
)

OID_PREFIX = "urn:oid:"
FHIR_NS = {"f": "http://hl7.org/fhir"}
VERSION_SUFFIX_RE = re.compile(r"\s*\(v2\)$")


# --------------------------------------------------------------------------
# Reading the inputs
# --------------------------------------------------------------------------

def read_resource_facts(path):
    """Read url, OID, title, status and compose systems from an IG XML file."""
    root = ET.parse(path).getroot()

    def value(element_path):
        element = root.find(element_path, FHIR_NS)
        return element.get("value") if element is not None else None

    oid = None
    for identifier in root.findall("f:identifier", FHIR_NS):
        found = identifier.find("f:value", FHIR_NS)
        if found is not None and found.get("value", "").startswith(OID_PREFIX):
            oid = found.get("value")[len(OID_PREFIX):]
            break

    systems = []
    for system in root.findall("f:compose/f:include/f:system", FHIR_NS):
        if system.get("value") not in systems:
            systems.append(system.get("value"))

    return {
        "url": value("f:url"),
        "oid": oid,
        "title": value("f:title"),
        "description": value("f:description"),
        "status": value("f:status"),
        "systems": systems,
    }


def load_ig_tables(report_path=WRITE_REPORT, generated_dir=GENERATED_DIR):
    """Map each table to what the IG writes for it.

    Returns ``{table: {"action", "cs", "vs", "retired", "replacement"}}`` for
    every table the write report lists, where ``cs`` and ``vs`` are the facts
    of the written CodeSystem and ValueSet (or None).
    """
    report = json.loads(report_path.read_text(encoding="utf-8"))
    replacements = report.get("ruledSupersessions", {}).get("replacements", {})
    tables = {}
    for entry in report["tables"]:
        written = {"cs": None, "vs": None}
        for relative in entry.get("written", []):
            facts = read_resource_facts(generated_dir / relative)
            kind = "cs" if relative.startswith("codeSystems/") else "vs"
            written[kind] = facts
        action = entry["action"]
        tables[entry["table"]] = {
            "action": action,
            "cs": written["cs"],
            "vs": written["vs"],
            "retired": action in ("retired-by-ruling", "superseded-by-ruling"),
            "replacement": replacements.get(entry["table"]),
            "retirement": entry.get("ruledRetirement"),
        }
    return tables


def load_chapter(table, vocab_dir=VOCAB_DIR):
    """The Chapter 2C record for a table, or None if the chapter lacks it."""
    path = vocab_dir / f"{table}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def load_domain_codes(path=CONCEPT_DOMAINS_JSON):
    """Every concept code in the IG's conceptdomains CodeSystem."""
    codes = set()

    def walk(concepts):
        for concept in concepts:
            codes.add(concept["code"])
            walk(concept.get("concept", []))

    walk(json.loads(path.read_text(encoding="utf-8"))["concept"])
    return codes


# --------------------------------------------------------------------------
# Field rules
# --------------------------------------------------------------------------

def clean_title(title):
    """A ValueSet title as a v2-tables display: no trailing " (v2)"."""
    return VERSION_SUFFIX_RE.sub("", title) if title else title


def binding_realm(chapter, tho_code):
    """The binding realm in words: Chapter 2C's, else the words for THO's code."""
    if chapter:
        realms = [b.get("Realm") for b in chapter.get("bindings", [])
                  if b.get("Realm")]
        if realms:
            return realms[0]
    return BINDING_REALMS.get(tho_code, tho_code)


def table_type(chapter, tho_type, table=None):
    """Chapter 2C's table type, except where the chapter says "undefined".

    TABLE_TYPE_OVERRIDES wins over both sources.
    """
    if table in TABLE_TYPE_OVERRIDES:
        return TABLE_TYPE_OVERRIDES[table][0]
    chapter_type = ((chapter or {}).get("tableMetadata") or {}).get("Type")
    if chapter_type and chapter_type != "undefined":
        return chapter_type
    return tho_type


def domain_code(chapter, tho_domain, domain_codes):
    """The concept domain code for a row.

    THO's value stays when it is already a conceptdomains code. Chapter 2C's
    symbolic name is not always the same concept: for 0003 the chapter says
    "Event", a different domain from THO's "EventType" (0003). The chapter's
    name is used only to fill a row whose THO value is missing or resolves to
    nothing.
    """
    if tho_domain and tho_domain in domain_codes:
        return tho_domain
    symbolic = ((chapter or {}).get("conceptDomain") or {}).get("SymbolicName")
    if symbolic and symbolic in domain_codes:
        return symbolic
    return tho_domain


def steward_code(chapter):
    """Chapter 2C's steward as an hl7-work-group code, or None."""
    steward = ((chapter or {}).get("tableMetadata") or {}).get("Steward", "")
    first = steward.split("/")[0].strip().upper()
    return work_group_code(steward) or EXTRA_STEWARDS.get(first)


def identity(ig, tho_values):
    """The four OID/URL properties for a table, as ``{code: [values]}``.

    The IG's resource wins where it writes one. A table with no IG CodeSystem
    keeps THO's `v2-cs-oid`, and its `v2-cs-uri` is the system(s) its value
    set composes over.
    """
    result = {code: list(tho_values.get(code, []))
              for code in ("v2-cs-oid", "v2-cs-uri", "v2-vs-oid", "v2-vs-uri")}
    if ig is None:
        return result
    if ig["cs"]:
        result["v2-cs-uri"] = [ig["cs"]["url"]]
        if ig["cs"]["oid"]:
            result["v2-cs-oid"] = [ig["cs"]["oid"]]
    elif ig["vs"] and ig["vs"]["systems"]:
        result["v2-cs-uri"] = list(ig["vs"]["systems"])
    if ig["vs"]:
        result["v2-vs-uri"] = [ig["vs"]["url"]]
        if ig["vs"]["oid"]:
            result["v2-vs-oid"] = [ig["vs"]["oid"]]
    return result


def retirement_comment(table, ig, chapter):
    """The comment for a retired table, naming its replacement and URL."""
    if ig["replacement"]:
        name = ig["replacement"].rsplit("/", 1)[-1]
        return (f"Retired. Superseded by value set {name}, "
                f"{ig['replacement']}.")
    # 0133 is retired outright; Chapter 2C says table 0443 replaced it.
    if table == "0133":
        return ("Retired. Discontinued as of v2.6 and replaced by table 0443, "
                "http://terminology.hl7.org/ValueSet/v2-0443.")
    return "Retired."


# --------------------------------------------------------------------------
# Building rows
# --------------------------------------------------------------------------

def property_values(concept):
    """THO's concept properties as an ordered ``{code: [values]}`` dict."""
    values = {}
    for prop in concept.get("property", []):
        code = MISSPELLED_PROPERTIES.get(prop["code"], prop["code"])
        value = next(v for k, v in prop.items() if k.startswith("value"))
        values.setdefault(code, []).append(value)
    return values


def update_row(table, concept, ig, chapter, domain_codes):
    """Apply the field rules to one THO row.

    Returns ``(display, definition, {code: [values]})`` with properties in
    THO's order, followed by any added ones.
    """
    values = property_values(concept)
    for code in REMOVED_PROPERTIES:
        values.pop(code, None)

    values.update({code: v for code, v in identity(ig, values).items() if v})

    tho_type = values.get("v2-table-type", [None])[0]
    new_type = table_type(chapter, tho_type, table)
    if new_type:
        values["v2-table-type"] = [new_type]

    tho_binding = values.get("v2-binding", [None])[0]
    realm = binding_realm(chapter, tho_binding)
    if realm:
        values["v2-binding"] = [realm]

    tho_domain = values.get("vocab-domain", [None])[0]
    domain = domain_code(chapter, tho_domain, domain_codes)
    if domain:
        values["vocab-domain"] = [domain]

    if ig and ig["retired"]:
        comment = retirement_comment(table, ig, chapter)
        existing = values.get(COMMENT_PROPERTY, [])
        values[COMMENT_PROPERTY] = [comment] + existing
        values["status"] = ["retired"]
    elif table in OUTSIDE_CHAPTER_RETIREMENTS:
        existing = values.get(COMMENT_PROPERTY, [])
        values[COMMENT_PROPERTY] = [OUTSIDE_CHAPTER_RETIREMENTS[table]] + existing
        values["status"] = ["retired"]

    display = concept.get("display")
    if (ig and ig["vs"] and ig["vs"]["title"] and not ig["retired"]
            and table not in KEEP_THO_DISPLAY):
        display = clean_title(ig["vs"]["title"])

    return display, concept.get("definition"), values


def new_row(table, ig, chapter, domain_codes):
    """Build a row for a table THO has no row for, from Chapter 2C and the IG."""
    metadata = chapter.get("tableMetadata") or {}
    values = {code: v for code, v in identity(ig, {}).items() if v}
    values["v2-table-oid"] = [metadata.get("Table OID")]
    values["v2-cld"] = [NEW_ROW_CLD[table]]
    values["v2-table-type"] = [table_type(chapter, None, table)]
    values["steward"] = [steward_code(chapter)]
    values["v2-where-used"] = [metadata.get("where used")]
    values["v2-binding"] = [binding_realm(chapter, None)]
    values["v2-version-tbl-introduced"] = [metadata.get("HL7 Version Introduced")]
    introduced = [v.get("HL7 Version Introduced")
                  for v in chapter.get("codeSystemVersions", [])]
    values["v2-version-csvs-introduced"] = [min(introduced) if introduced else None]
    values["vocab-domain"] = [domain_code(chapter, None, domain_codes)]

    ordered = {code: values[code] for code in NEW_ROW_ORDER
               if code in values and all(values[code])}

    # The chapter's description is "tbd" for some tables; use the IG's.
    definition = metadata.get("Description")
    if not definition or definition.lower() == "tbd":
        definition = ig["vs"]["description"]
    return clean_title(ig["vs"]["title"]), definition, ordered


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def property_declarations(tho_properties):
    """THO's property declarations, changed as the module docstring says."""
    declarations = []
    for prop in tho_properties:
        if prop["code"] in REMOVED_PROPERTIES:
            continue
        prop = dict(prop)
        if prop["code"] == "v2-binding":
            prop["description"] = BINDING_DESCRIPTION
        if prop["code"] == "v2-cld":
            prop["description"] = CLD_DESCRIPTION
        declarations.append(prop)
    declarations.append(dict(STATUS_PROPERTY))
    return declarations


def declaration_node(prop):
    """One `<property>` declaration, in FHIR element order."""
    node = Node("property")
    for extension in prop.get("extension", []):
        ext = node.add(Node("extension", url=extension["url"]))
        for key, value in extension.items():
            if key.startswith("value"):
                ext.add_value(key, value)
    for key in ("code", "uri", "description", "type"):
        node.add_value(key, prop.get(key))
    return node


def value_element(declared_type):
    """The `value[x]` element name for a declared property type."""
    return "value" + declared_type[0].upper() + declared_type[1:]


def concept_node(code, display, definition, values, types):
    """One `<concept>` row."""
    node = Node("concept")
    node.add_value("code", code)
    node.add_value("display", display)
    node.add_value("definition", definition)
    for prop_code, prop_values in values.items():
        element = value_element(types[prop_code])
        for value in prop_values:
            prop = node.add(Node("property"))
            prop.add_value("code", prop_code)
            prop.add_value(element, value)
    return node


HEADER_FIELDS = ("id", "url", "version", "name", "title", "status",
                 "experimental", "date", "publisher")
AFTER_CONTACT_FIELDS = ("description", "copyright", "caseSensitive",
                        "hierarchyMeaning", "compositional", "versionNeeded",
                        "content")


def build(tho, rows, declarations):
    """The whole CodeSystem as a Node tree."""
    root = Node("CodeSystem")
    for field in HEADER_FIELDS:
        if field == "version":
            value = NEW_VERSION
        elif field == "date":
            value = NEW_DATE
        else:
            value = tho.get(field)
        if isinstance(value, bool):
            value = "true" if value else "false"
        root.add_value(field, value)
    for contact in tho.get("contact", []):
        contact_node = root.add(Node("contact"))
        for telecom in contact.get("telecom", []):
            telecom_node = contact_node.add(Node("telecom"))
            telecom_node.add_value("system", telecom.get("system"))
            telecom_node.add_value("value", telecom.get("value"))
    for field in AFTER_CONTACT_FIELDS:
        value = tho.get(field)
        if isinstance(value, bool):
            value = "true" if value else "false"
        root.add_value(field, value)

    for prop in declarations:
        root.add(declaration_node(prop))
    types = {prop["code"]: prop["type"] for prop in declarations}
    for code, display, definition, values in rows:
        undeclared = set(values) - set(types)
        if undeclared:
            raise ValueError(f"row {code} uses undeclared {sorted(undeclared)}")
        root.add(concept_node(code, display, definition, values, types))
    return root


def changes_between(before, after):
    """Per-field differences between a THO row and its rewrite, for review."""
    changed = {}
    for field in sorted(set(before) | set(after)):
        if before.get(field) != after.get(field):
            changed[field] = {"from": before.get(field), "to": after.get(field)}
    return changed


def generate(tho_path=THO_V2_TABLES, report_path=WRITE_REPORT,
             generated_dir=GENERATED_DIR, vocab_dir=VOCAB_DIR,
             domains_path=CONCEPT_DOMAINS_JSON):
    """Build the rewritten v2-tables. Returns ``(xml_text, changes)``."""
    tho = json.loads(tho_path.read_text(encoding="utf-8"))
    ig_tables = load_ig_tables(report_path, generated_dir)
    domain_codes = load_domain_codes(domains_path)

    rows = []
    changes = {}
    for concept in tho["concept"]:
        table = concept["code"]
        chapter = load_chapter(table, vocab_dir)
        display, definition, values = update_row(
            table, concept, ig_tables.get(table), chapter, domain_codes)
        rows.append((table, display, definition, values))
        before = {"display": concept.get("display"), **property_values(concept)}
        diff = changes_between(before, {"display": display, **values})
        if diff:
            changes[table] = diff

    for table in NEW_ROWS:
        chapter = load_chapter(table, vocab_dir)
        display, definition, values = new_row(
            table, ig_tables[table], chapter, domain_codes)
        rows.append((table, display, definition, values))
        changes[table] = {"added": {"display": display, **values}}
    rows.sort(key=lambda row: row[0])

    root = build(tho, rows, property_declarations(tho["property"]))
    return render_document(root), changes


def main():
    """Write v2-tables.xml and a per-row change list next to it."""
    text, changes = generate()
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    CHANGES_PATH.write_text(json.dumps(changes, indent=1, ensure_ascii=False)
                            + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH.relative_to(PROJECT_ROOT)} "
          f"({text.count('<concept>')} tables, {len(changes)} changed or added)")
    print(f"Changes listed in {CHANGES_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
