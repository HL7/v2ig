#!/usr/bin/env python3
"""Carry each V2 table's metadata on its own ValueSet, as THO extensions.

THO's `CodeSystem/v2-tables` holds facts about every V2 table (table OID,
type, steward, binding realm, version introduced, concept domain) as concept
properties of one big index. The project lead wants those facts on each
table's own ValueSet, so that `v2-tables` can eventually be retired. A
ValueSet is the closer stand-in for a table than a CodeSystem: every table
with content has one, and 26 tables have no CodeSystem of ours at all.

This step runs after `write_v2_tables` and does four things:

1. Writes six extension definitions (StructureDefinitions) and two small
   vocabularies (`v2-table-type` and `v2-binding-realm`, each a CodeSystem
   with a ValueSet) into `v291-fhir/extensions/`.
2. Adds the extensions to every ValueSet the IG writes in
   `v291-fhir/utg/valueSets/`, reading the values from the `v2-tables` rows
   `write_v2_tables` just produced. That keeps one set of field rules.
3. Retires the CodeSystem and ValueSet of tables outside Chapter 2C that the
   UTG submission retires (only 0012), writing them into
   `v291-fhir/utg-only/`.
4. Writes `v291-fhir/table-extensions-report.json`: what each ValueSet got,
   what was left off and why, and the CodeSystems that could carry the table
   OID later (Jira J38).

Which field goes where (project lead, 2026-12-08 and 2026-12-09)
-----------------------------------------------------------------

  v2-table-oid            ext-v2-table-oid on the ValueSet (valueOid).
  v2-table-type           ext-v2-table-type (valueCode from v2-table-type).
                          Left off where the type is "no longer used".
  v2-binding              ext-v2-binding-realm (valueCode from
                          v2-binding-realm).
  v2-version-tbl-         ext-v2-version-introduced (valueCode from table
  introduced              0104, Version ID).
  vocab-domain            ext-concept-domain (valueCoding from
                          conceptdomains), on the ValueSet only, and
                          repeatable. Left off where the code is not in
                          conceptdomains.
  steward                 The core `structuredefinition-wg` extension, with
                          the same work group as the table's CodeSystem; a
                          ValueSet with no CodeSystem uses Chapter 2C's
                          steward.
  v2-where-used           ext-v2-where-used is defined but not populated:
                          the current values are known to be wrong.
  dropped                 v2-cs-version, v2-version-csvs-introduced, v2-cld.
  already native          The four OID/URL properties (url, identifier).

ValueSets left alone
--------------------

A ValueSet whose version did not move in this IG (only 0657, which the IG
leaves exactly as THO has it, Jira J29) gets no extensions: adding them would
be a change without a version increment.

Usage:
    python3 tooling/scripts/write_table_extensions.py
"""

import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tho_versioning_policy import next_version  # noqa: E402
from utg_xml import Node, node_from_element, render_document  # noqa: E402
from write_utg_xml import (  # noqa: E402
    CONTACT_EMAIL, CONTACT_URL, COPYRIGHT, PUBLISHER, UTG_BASELINE_COMMIT,
    UTG_V2_SUBPATH, export_utg_baseline)
from write_v2_tables import (  # noqa: E402
    OUTSIDE_CHAPTER_RETIREMENTS, load_chapter, load_domain_codes, steward_code)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FHIR_DIR = PROJECT_ROOT / "v291-fhir"
GENERATED_DIR = FHIR_DIR / "utg"
WRITE_REPORT = FHIR_DIR / "utg-write-report.json"
V2_TABLES_XML = FHIR_DIR / "v2-tables.xml"
EXTENSIONS_DIR = FHIR_DIR / "extensions"
UTG_ONLY_DIR = FHIR_DIR / "utg-only"
REPORT_PATH = FHIR_DIR / "table-extensions-report.json"

FHIR_NS = {"f": "http://hl7.org/fhir"}
THO = "http://terminology.hl7.org"
EXTENSION_BASE = f"{THO}/StructureDefinition/"
WORK_GROUP_URL = "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
CONCEPT_DOMAINS_URL = f"{THO}/CodeSystem/conceptdomains"
VERSION_VALUE_SET = f"{THO}/ValueSet/v2-0104"

# Every new artifact here is a first publication, so 1.0.0 (THO policy).
NEW_VERSION = "1.0.0"
NEW_DATE = "2026-12-09"
# V2 Management is the steward of the table-type and binding-realm
# vocabularies (project lead, 2026-12-10).
OWNING_WORK_GROUP = "v2"


# --------------------------------------------------------------------------
# The two vocabularies the extensions are bound to
# --------------------------------------------------------------------------
#
# The definitions are drafted from Chapter 2's rules for changing and
# deprecating tables (2.7.2 f, 2.7.3 i and k, 2.7.6 c, 2.10.6 a). Chapter
# 2C's own introduction, which defines these terms, was not available when
# they were written; the project lead reviews them.

TABLE_TYPE = {
    "id": "v2-table-type",
    "name": "V2TableType",
    "title": "V2 Table Type",
    "description": (
        "The kinds of table the HL7 Version 2 (V2) standard defines. Every "
        "V2 table has exactly one type, printed in the table's metadata in "
        "Chapter 2C (Code Tables) of the V2 standard. The type says who "
        "defines and maintains the table's values and how much freedom an "
        "implementation has to use other values. It describes the V2 table, "
        "not the individual codes in it. Used by the extension "
        "ext-v2-table-type on the ValueSet that represents a V2 table."),
    # (code, display, definition, the word v2-tables and Chapter 2C use)
    "concepts": [
        ("hl7", "HL7 defined",
         "HL7 defines and maintains the values, and publishes them in "
         "Chapter 2C of the V2 standard. An implementation uses these "
         "values. HL7 may deprecate individual values (Chapter 2, "
         "2.7.3 j).",
         "HL7"),
        ("hl7-ext", "HL7 defined, not in the V2 standard",
         "The table is defined by HL7, but its values did not originate in "
         "the V2 standard and Chapter 2C does not print them: they are HL7 "
         "terminology from elsewhere, for example a code system or value "
         "set that another HL7 product family maintains in HL7 Terminology "
         "(THO). For governance and ownership such a table is no different "
         "from an HL7 defined table: HL7 defines and maintains its values. "
         "The \"-EXT\" says only that they come from outside the V2 "
         "standard. Chapter 2 allows an HL7 defined table to become one of "
         "these (2.7.2 f 3).",
         "HL7-EXT"),
        ("user", "User-defined",
         "HL7 may publish suggested values, but a site may redefine them and "
         "use its own local values (Chapter 2, 2.10.6 a). Some user-defined "
         "tables have no suggested values at all.",
         "User"),
        ("external", "Externally defined",
         "An organization other than HL7 defines and maintains the values. "
         "The V2 standard refers to that organization's code system rather "
         "than publishing the values itself (Chapter 2, 2.7.3 i: "
         "\"reference to external tables\").",
         "External"),
        ("imported", "Imported external",
         "An organization other than HL7 defines the values, and the V2 "
         "standard prints a copy of them in Chapter 2C. HL7 does not "
         "deprecate entries in such a table (Chapter 2, 2.7.3 k); correcting "
         "a transcription error in it is a technical correction (2.7.6 c).",
         "Imported"),
    ],
}

BINDING_REALM = {
    "id": "v2-binding-realm",
    "name": "V2BindingRealm",
    "title": "V2 Binding Realm",
    "description": (
        "The binding realm Chapter 2C (Code Tables) of the HL7 Version 2 "
        "(V2) standard states for a V2 table. It says where, and how "
        "firmly, the values HL7 publishes for the table are meant to apply. "
        "It describes the V2 table as a whole, not the individual codes in "
        "it. Used by the extension ext-v2-binding-realm on the ValueSet "
        "that represents a V2 table."),
    "concepts": [
        ("universal", "Universal",
         "The published values apply in every realm.",
         "universal"),
        ("representative", "Representative",
         "The published values are representative of what is used. A realm "
         "or an implementation may use other values that serve the same "
         "purpose.",
         "representative"),
        ("example", "Example",
         "The published values are examples only. They show the kind of "
         "values the table holds and carry no expectation that they are "
         "used.",
         "example"),
        ("us-realm", "US realm",
         "The published values apply in the United States realm.",
         "US realm"),
        ("unspecified", "Unspecified",
         "Chapter 2C states no binding realm for the table.",
         "unspecified"),
    ],
}

# The v2-tables word for a table type that is a status, not a type. A table
# with it gets no table-type extension (project lead, 2026-12-09).
NO_LONGER_USED = "no longer used"


def words_to_codes(vocabulary):
    """Map the word v2-tables uses to the code in *vocabulary*."""
    return {word: code for code, _, _, word in vocabulary["concepts"]}


# --------------------------------------------------------------------------
# The extension definitions
# --------------------------------------------------------------------------
#
# Each simple extension is described by a dict; ext-v2-where-used is complex
# and built by its own function.

SIMPLE_EXTENSIONS = [
    {
        "id": "ext-v2-table-oid",
        "name": "V2TableOid",
        "title": "V2 Table OID",
        "description": (
            "The OID HL7 assigned to the HL7 Version 2 (V2) table this value "
            "set represents, for example 2.16.840.1.113883.12.1 for V2 table "
            "0001. It identifies the V2 table itself. It is not the value "
            "set's own OID (ValueSet.identifier) or the OID of any code "
            "system the value set draws on."),
        "max": "1",
        "type": "oid",
    },
    {
        "id": "ext-v2-table-type",
        "name": "V2TableType",
        "title": "V2 Table Type",
        "description": (
            "The type of the HL7 Version 2 (V2) table this value set "
            "represents, as Chapter 2C (Code Tables) of the V2 standard "
            "states it: who defines and maintains the table's values, and "
            "how much freedom an implementation has to use others."),
        "max": "1",
        "type": "code",
        "binding": f"{THO}/ValueSet/{TABLE_TYPE['id']}",
    },
    {
        "id": "ext-v2-binding-realm",
        "name": "V2BindingRealm",
        "title": "V2 Binding Realm",
        "description": (
            "The binding realm Chapter 2C (Code Tables) of the HL7 Version 2 "
            "(V2) standard states for the V2 table this value set "
            "represents: where, and how firmly, the published values apply."),
        "max": "1",
        "type": "code",
        "binding": f"{THO}/ValueSet/{BINDING_REALM['id']}",
    },
    {
        "id": "ext-v2-version-introduced",
        "name": "V2VersionIntroduced",
        "title": "V2 Version Introduced",
        "description": (
            "The version of the HL7 Version 2 (V2) standard in which the V2 "
            "table this value set represents first appeared, for example "
            "2.1 or 2.3.1. It is about the table, not the value set: the "
            "value set's own history is in its version."),
        "max": "1",
        "type": "code",
        "binding": VERSION_VALUE_SET,
    },
    {
        "id": "ext-concept-domain",
        "name": "ConceptDomain",
        "title": "Concept Domain",
        "description": (
            "A concept domain, from THO's conceptdomains code system, that "
            "this value set's codes belong to. A value set may belong to "
            "more than one concept domain, so the extension may repeat. "
            "Concept domains are not specific to HL7 Version 2."),
        "max": "*",
        "type": "Coding",
        "fixedSystem": CONCEPT_DOMAINS_URL,
    },
]

WHERE_USED = {
    "id": "ext-v2-where-used",
    "name": "V2WhereUsed",
    "title": "V2 Where Used",
    "description": (
        "Where, in one version of the HL7 Version 2 (V2) standard, the V2 "
        "table this value set represents is used. Repeat the extension once "
        "per version. Each location is a field, such as PID-8, a component "
        "of a field, such as MSH-9.2, or a data type component, such as "
        "CX.3. A location may also give the URL of its page in the V2+ "
        "publication, when it has one; a location that exists only in a "
        "PDF version of the standard has no URL."),
}


def add_metadata(root, artifact, *, with_work_group):
    """The metadata every new artifact here carries, in FHIR element order.

    `with_work_group` is False for StructureDefinitions only because THO's
    existing extension definitions carry none; CodeSystems and ValueSets do.
    """
    root.add_value("id", artifact["id"])
    if with_work_group:
        extension = root.add(Node("extension", url=WORK_GROUP_URL))
        extension.add_value("valueCode", OWNING_WORK_GROUP)
    resource_type = root.name
    root.add_value("url", f"{THO}/{resource_type}/{artifact['id']}")
    root.add_value("version", NEW_VERSION)
    root.add_value("name", artifact["name"])
    root.add_value("title", artifact["title"])
    root.add_value("status", "active")
    root.add_value("experimental", "false")
    root.add_value("date", NEW_DATE)
    root.add_value("publisher", PUBLISHER)
    contact = root.add(Node("contact"))
    for system, value in (("url", CONTACT_URL), ("email", CONTACT_EMAIL)):
        telecom = contact.add(Node("telecom"))
        telecom.add_value("system", system)
        telecom.add_value("value", value)
    root.add_value("description", artifact["description"])


def element(path, element_id=None, **values):
    """One differential `<element>`; values are added in the order given."""
    node = Node("element", id=element_id or path)
    node.add_value("path", path)
    for name, value in values.items():
        if name == "sliceName":
            node.add_value("sliceName", value)
        elif name in ("short", "definition", "min", "max"):
            node.add_value(name, value)
    return node


def add_type(node, code):
    """Give an element a single type."""
    node.add(Node("type")).add_value("code", code)


def add_binding(node, value_set):
    """Bind an element (required) to *value_set*."""
    binding = node.add(Node("binding"))
    binding.add_value("strength", "required")
    binding.add_value("valueSet", value_set)


def structure_definition(spec):
    """The StructureDefinition shell: metadata, context and type."""
    root = Node("StructureDefinition")
    add_metadata(root, spec, with_work_group=False)
    root.add_value("fhirVersion", "5.0.0")
    root.add_value("kind", "complex-type")
    root.add_value("abstract", "false")
    context = root.add(Node("context"))
    context.add_value("type", "element")
    context.add_value("expression", "ValueSet")
    root.add_value("type", "Extension")
    root.add_value("baseDefinition",
                   "http://hl7.org/fhir/StructureDefinition/Extension")
    root.add_value("derivation", "constraint")
    return root


def simple_extension(spec):
    """A StructureDefinition for an extension with one value."""
    root = structure_definition(spec)
    differential = root.add(Node("differential"))
    differential.add(element("Extension", short=spec["title"],
                             definition=spec["description"], max=spec["max"]))
    differential.add(element("Extension.extension", max="0"))
    url = differential.add(element("Extension.url"))
    url.add_value("fixedUri", EXTENSION_BASE + spec["id"])
    value = differential.add(element("Extension.value[x]", min="1"))
    add_type(value, spec["type"])
    if spec.get("binding"):
        add_binding(value, spec["binding"])
    if spec.get("fixedSystem"):
        system = differential.add(element("Extension.value[x].system",
                                          min="1"))
        system.add_value("fixedUri", spec["fixedSystem"])
    return root


def sub_extension(differential, parent, slice_name, *, min_, max_, short,
                  value_type=None, binding=None, children=None):
    """Add one named sub-extension slice under *parent* (an element id).

    With *value_type* the slice is simple and carries that value. Without
    it the slice is complex, and *children*, a function taking the slice's
    element id, adds its sub-extensions. They are added before the slice's
    own `url` and `value[x]`, because a differential must list elements in
    the order the snapshot does: extension, then url, then value[x].
    """
    slice_id = f"{parent}.extension:{slice_name}"
    differential.add(element(f"{path_of(parent)}.extension", slice_id,
                             sliceName=slice_name, short=short,
                             min=min_, max=max_))
    if value_type is not None:
        differential.add(element(f"{path_of(parent)}.extension.extension",
                                 f"{slice_id}.extension", max="0"))
    elif children is not None:
        children(slice_id)
    url = differential.add(element(f"{path_of(parent)}.extension.url",
                                   f"{slice_id}.url"))
    url.add_value("fixedUri", slice_name)
    value = differential.add(element(
        f"{path_of(parent)}.extension.value[x]", f"{slice_id}.value[x]",
        **({"min": "1"} if value_type else {"max": "0"})))
    if value_type is not None:
        add_type(value, value_type)
        if binding:
            add_binding(value, binding)
    return slice_id


def path_of(element_id):
    """An element's path is its id with the slice names taken out."""
    return ".".join(part.split(":")[0] for part in element_id.split("."))


def where_used_extension():
    """ext-v2-where-used: one instance per V2 version.

        version     1..1  code from table 0104
        location    1..*  one place the table is used
          identifier  1..1  string, e.g. "PID-8", "MSH-9.2", "CX.3"
          link        0..1  url of the location's V2+ page
    """
    root = structure_definition(WHERE_USED)
    differential = root.add(Node("differential"))
    differential.add(element("Extension", short=WHERE_USED["title"],
                             definition=WHERE_USED["description"], max="*"))
    sub_extension(differential, "Extension", "version", min_="1", max_="1",
                  short="The V2 version these locations are in",
                  value_type="code", binding=VERSION_VALUE_SET)

    def location_parts(location):
        sub_extension(differential, location, "identifier", min_="1",
                      max_="1",
                      short="The field, field component or data type "
                            "component, e.g. PID-8, MSH-9.2, CX.3",
                      value_type="string")
        sub_extension(differential, location, "link", min_="0", max_="1",
                      short="The location's page in the V2+ publication, if "
                            "it has one",
                      value_type="url")

    sub_extension(differential, "Extension", "location", min_="1", max_="*",
                  short="One place the table is used in that version",
                  children=location_parts)
    url = differential.add(element("Extension.url"))
    url.add_value("fixedUri", EXTENSION_BASE + WHERE_USED["id"])
    differential.add(element("Extension.value[x]", max="0"))
    return root


def vocabulary_code_system(vocabulary):
    """The CodeSystem for one of the two vocabularies."""
    root = Node("CodeSystem")
    add_metadata(root, vocabulary, with_work_group=True)
    root.add_value("copyright", COPYRIGHT)
    root.add_value("caseSensitive", "true")
    root.add_value("valueSet", f"{THO}/ValueSet/{vocabulary['id']}")
    root.add_value("content", "complete")
    for code, display, definition, _ in vocabulary["concepts"]:
        concept = root.add(Node("concept"))
        concept.add_value("code", code)
        concept.add_value("display", display)
        concept.add_value("definition", definition)
    return root


def vocabulary_value_set(vocabulary):
    """The ValueSet holding all of one vocabulary's codes."""
    value_set = dict(vocabulary)
    value_set["description"] = (
        f"All codes from the {vocabulary['title']} code system. "
        + vocabulary["description"])
    root = Node("ValueSet")
    add_metadata(root, value_set, with_work_group=True)
    root.add_value("copyright", COPYRIGHT)
    include = root.add(Node("compose")).add(Node("include"))
    include.add_value("system", f"{THO}/CodeSystem/{vocabulary['id']}")
    return root


def definition_documents():
    """Every new artifact, as ``{relative path: XML text}``."""
    documents = {}
    for spec in SIMPLE_EXTENSIONS:
        documents[f"structureDefinitions/StructureDefinition-{spec['id']}.xml"] = \
            render_document(simple_extension(spec))
    documents[f"structureDefinitions/StructureDefinition-{WHERE_USED['id']}.xml"] = \
        render_document(where_used_extension())
    for vocabulary in (TABLE_TYPE, BINDING_REALM):
        documents[f"codeSystems/cs-{vocabulary['id']}.xml"] = \
            render_document(vocabulary_code_system(vocabulary))
        documents[f"valueSets/vs-{vocabulary['id']}.xml"] = \
            render_document(vocabulary_value_set(vocabulary))
    return documents


# --------------------------------------------------------------------------
# Reading the inputs
# --------------------------------------------------------------------------

def load_v2_tables_rows(path=V2_TABLES_XML):
    """The rows of the generated v2-tables, as ``{table: {property: [values]}}``."""
    rows = {}
    root = ET.parse(path).getroot()
    for concept in root.findall("f:concept", FHIR_NS):
        values = {}
        for prop in concept.findall("f:property", FHIR_NS):
            code = prop.find("f:code", FHIR_NS).get("value")
            value = [child for child in prop
                     if not child.tag.endswith("}code")][0].get("value")
            values.setdefault(code, []).append(value)
        rows[concept.find("f:code", FHIR_NS).get("value")] = values
    return rows


def load_version_codes(generated_dir=GENERATED_DIR):
    """The codes of table 0104 (Version ID), from the IG's own CodeSystem."""
    root = ET.parse(generated_dir / "codeSystems" / "cs-v2-0104.xml").getroot()
    return {code.get("value")
            for code in root.findall("f:concept/f:code", FHIR_NS)}


def work_group_of(path):
    """The structuredefinition-wg code on a generated resource, or None."""
    root = ET.parse(path).getroot()
    for extension in root.findall("f:extension", FHIR_NS):
        if extension.get("url") == WORK_GROUP_URL:
            return extension.find("f:valueCode", FHIR_NS).get("value")
    return None


def tables_with_value_sets(report_path=WRITE_REPORT):
    """The write report's tables that have a ValueSet file, with its facts.

    Returns a list of dicts: table, valueSet (relative path), codeSystem
    (relative path or None) and versionMoved (False only for a ValueSet that
    keeps THO's version unchanged).
    """
    report = json.loads(report_path.read_text(encoding="utf-8"))
    tables = []
    for entry in report["tables"]:
        written = entry.get("written", [])
        value_sets = [p for p in written if p.startswith("valueSets/")]
        if not value_sets:
            continue
        code_systems = [p for p in written if p.startswith("codeSystems/")]
        version = entry.get("valueSetVersion") or {}
        first_publication = "first publication" in version.get("reason", "")
        tables.append({
            "table": entry["table"],
            "valueSet": value_sets[0],
            "codeSystem": code_systems[0] if code_systems else None,
            "versionMoved": bool(version.get("incremented"))
                            or first_publication,
        })
    return tables


# --------------------------------------------------------------------------
# The extensions for one table
# --------------------------------------------------------------------------

def value_set_extensions(table, row, work_group, domain_codes, version_codes):
    """The extension nodes for one table's ValueSet, and what was left off.

    Returns ``(nodes, added, skipped)``: the nodes in the order they are
    written, the URLs added, and ``{url: reason}`` for anything left off.
    """
    nodes, added, skipped = [], [], {}

    def add(url, value_name, value):
        node = Node("extension", url=url)
        if value_name == "valueCoding":
            coding = node.add(Node("valueCoding"))
            coding.add_value("system", CONCEPT_DOMAINS_URL)
            coding.add_value("code", value)
        else:
            node.add_value(value_name, value)
        nodes.append(node)
        added.append(url)

    def first(prop):
        values = row.get(prop) or []
        return values[0] if values else None

    if work_group:
        add(WORK_GROUP_URL, "valueCode", work_group)
    else:
        skipped[WORK_GROUP_URL] = "no work group on the CodeSystem or in Chapter 2C"

    oid = first("v2-table-oid")
    if oid:
        add(EXTENSION_BASE + "ext-v2-table-oid", "valueOid", f"urn:oid:{oid}")
    else:
        skipped[EXTENSION_BASE + "ext-v2-table-oid"] = "no table OID in v2-tables"

    table_type = first("v2-table-type")
    type_codes = words_to_codes(TABLE_TYPE)
    if table_type in type_codes:
        add(EXTENSION_BASE + "ext-v2-table-type", "valueCode",
            type_codes[table_type])
    elif table_type == NO_LONGER_USED:
        skipped[EXTENSION_BASE + "ext-v2-table-type"] = \
            "\"no longer used\" is a status, not a table type"
    else:
        raise ValueError(f"table {table}: unknown table type {table_type!r}")

    realm = first("v2-binding")
    realm_codes = words_to_codes(BINDING_REALM)
    if realm in realm_codes:
        add(EXTENSION_BASE + "ext-v2-binding-realm", "valueCode",
            realm_codes[realm])
    else:
        raise ValueError(f"table {table}: unknown binding realm {realm!r}")

    introduced = first("v2-version-tbl-introduced")
    if introduced in version_codes:
        add(EXTENSION_BASE + "ext-v2-version-introduced", "valueCode",
            introduced)
    else:
        skipped[EXTENSION_BASE + "ext-v2-version-introduced"] = \
            f"{introduced!r} is not a code in table 0104"

    domains = row.get("vocab-domain") or []
    unresolved = [d for d in domains if d not in domain_codes]
    for domain in domains:
        if domain in domain_codes:
            add(EXTENSION_BASE + "ext-concept-domain", "valueCoding", domain)
    if unresolved or not domains:
        skipped[EXTENSION_BASE + "ext-concept-domain"] = (
            f"not in conceptdomains: {', '.join(unresolved)}" if unresolved
            else "no concept domain in v2-tables")
    return nodes, added, skipped


OUR_EXTENSION_URLS = (
    {WORK_GROUP_URL}
    | {EXTENSION_BASE + spec["id"] for spec in SIMPLE_EXTENSIONS}
    | {EXTENSION_BASE + WHERE_USED["id"]})


def with_extensions(document_text, nodes):
    """Return a ValueSet document with *nodes* as its extensions.

    Any extension this step owns is removed first, so running the step twice
    gives the same file. FHIR puts `extension` after `id` (and after `meta`,
    `text` or `contained`, which the IG's ValueSets do not carry).
    """
    root = node_from_element(ET.fromstring(document_text.encode("utf-8")))
    root.attributes.pop("xmlns", None)
    root.children = [
        child for child in root.children
        if not (child.name == "extension"
                and child.attributes.get("url") in OUR_EXTENSION_URLS)]
    names = [child.name for child in root.children]
    if names[0] != "id" or any(n in names for n in ("meta", "text", "contained")):
        raise ValueError("unexpected ValueSet shape: extensions need a place "
                         "straight after id")
    root.children[1:1] = nodes
    return render_document(root)


# --------------------------------------------------------------------------
# Tables outside Chapter 2C that the UTG submission retires
# --------------------------------------------------------------------------
#
# The IG does not publish these tables, so their files are THO's own (from
# the pinned UTG baseline), changed only as stated here and written to
# `v291-fhir/utg-only/` for the sync. Which tables: OUTSIDE_CHAPTER_RETIREMENTS
# in write_v2_tables.py, which also marks their v2-tables rows retired.
#
# 0012 (project lead): on 2026-12-09 its ValueSet's description gained the
# CodeSystem's "not used after version 2.2" note, because a ValueSet is the
# closer stand-in for a table; on 2026-12-10, after V2 Management feedback,
# both resources are retired.
RETIRED_DESCRIPTIONS = {
    ("ValueSet", "0012"): (
        "Value Set of codes that specify a stock location for older Version "
        "2 messaging systems; not used after version 2.2 of the Standard."),
}
FILE_PREFIX = {"CodeSystem": "cs", "ValueSet": "vs"}
FOLDER = {"CodeSystem": "codeSystems", "ValueSet": "valueSets"}


def retired_document(baseline_root, resource_type, table):
    """THO's resource for *table*, retired. Returns ``(document, version, changed)``.

    Status becomes `retired`, and the description changes where
    RETIRED_DESCRIPTIONS says so. Each is a version increment under THO
    policy, and one release increments once however many elements changed.
    """
    path = (Path(baseline_root) / "v2" / FOLDER[resource_type]
            / f"{FILE_PREFIX[resource_type]}-v2-{table}.xml")
    root = node_from_element(ET.parse(path).getroot())
    root.attributes.pop("xmlns", None)
    children = {child.name: child for child in root.children}
    changed = []
    if children["status"].attributes["value"] != "retired":
        children["status"].attributes["value"] = "retired"
        changed.append("status")
    description = RETIRED_DESCRIPTIONS.get((resource_type, table))
    if description and children["description"].attributes["value"] != description:
        children["description"].attributes["value"] = description
        changed.append("description")
    version = next_version(resource_type,
                           children["version"].attributes["value"],
                           changed)["version"]
    children["version"].attributes["value"] = version
    return render_document(root), version, changed


# --------------------------------------------------------------------------
# Running it
# --------------------------------------------------------------------------

def generate(generated_dir=GENERATED_DIR, report_path=WRITE_REPORT,
             v2_tables=V2_TABLES_XML, baseline_root=None, vocab_dir=None):
    """Work out every file this step writes. Returns ``(writes, report)``.

    `writes` maps absolute paths to document text. Nothing is written here,
    so tests can call this without touching the repository.
    """
    rows = load_v2_tables_rows(v2_tables)
    domain_codes = load_domain_codes()
    version_codes = load_version_codes(generated_dir)
    chapter_kwargs = {"vocab_dir": vocab_dir} if vocab_dir else {}

    writes = {}
    for relative, document in definition_documents().items():
        writes[EXTENSIONS_DIR / relative] = document

    report = {"valueSets": [], "leftAlone": [], "tableOidCandidates": []}
    for entry in tables_with_value_sets(report_path):
        table = entry["table"]
        if not entry["versionMoved"]:
            report["leftAlone"].append({
                "table": table,
                "reason": "the ValueSet keeps THO's version, so it is not "
                          "changed here"})
            continue
        if table not in rows:
            raise ValueError(f"table {table} has a ValueSet but no v2-tables row")
        work_group = None
        if entry["codeSystem"]:
            work_group = work_group_of(generated_dir / entry["codeSystem"])
            report["tableOidCandidates"].append(
                {"table": table, "codeSystem": Path(entry["codeSystem"]).name})
        if work_group is None:
            work_group = steward_code(load_chapter(table, **chapter_kwargs))
        nodes, added, skipped = value_set_extensions(
            table, rows[table], work_group, domain_codes, version_codes)
        path = generated_dir / entry["valueSet"]
        writes[path] = with_extensions(path.read_text(encoding="utf-8"), nodes)
        report["valueSets"].append({"table": table, "file": entry["valueSet"],
                                    "added": added, "skipped": skipped})

    baseline_root = baseline_root or (
        export_utg_baseline() / UTG_V2_SUBPATH.parent)
    report["utgOnly"] = []
    for table in OUTSIDE_CHAPTER_RETIREMENTS:
        for resource_type in ("CodeSystem", "ValueSet"):
            document, version, changed = retired_document(
                baseline_root, resource_type, table)
            relative = (f"{FOLDER[resource_type]}/"
                        f"{FILE_PREFIX[resource_type]}-v2-{table}.xml")
            writes[UTG_ONLY_DIR / relative] = document
            report["utgOnly"].append({
                "file": relative, "version": version, "changed": changed,
                "baselineCommit": UTG_BASELINE_COMMIT})
    return writes, report


def main():
    """Write the definitions, the extended ValueSets, the retirements, the report."""
    writes, report = generate()
    for path, document in writes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(document, encoding="utf-8", newline="\n")
    REPORT_PATH.write_text(json.dumps(report, indent=1) + "\n",
                           encoding="utf-8")
    skipped = sum(1 for vs in report["valueSets"] if vs["skipped"])
    print(f"Extended {len(report['valueSets'])} ValueSets "
          f"({skipped} with something left off; see {REPORT_PATH.name}).")
    print(f"Left alone: {', '.join(e['table'] for e in report['leftAlone'])}")
    print(f"Wrote {len(definition_documents())} definitions to "
          f"{EXTENSIONS_DIR.relative_to(PROJECT_ROOT)}/ and "
          f"{len(report['utgOnly'])} retired resources to "
          f"{UTG_ONLY_DIR.relative_to(PROJECT_ROOT)}/.")


if __name__ == "__main__":
    main()
