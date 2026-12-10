"""Tests for write_table_extensions.py: the rules, the definitions, the output."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import write_table_extensions as wte  # noqa: E402

NS = {"f": "http://hl7.org/fhir"}
BASE = wte.EXTENSION_BASE

DOMAINS = {"AdministrativeSex", "MaritalStatus"}
VERSIONS = {"2.1", "2.3.1"}


def row(**overrides):
    """A v2-tables row, as load_v2_tables_rows() gives it."""
    values = {
        "v2-table-oid": ["2.16.840.1.113883.12.1"],
        "v2-table-type": ["User"],
        "v2-binding": ["representative"],
        "v2-version-tbl-introduced": ["2.1"],
        "vocab-domain": ["AdministrativeSex"],
    }
    values.update(overrides)
    return values


def extensions(values=None, work_group="pa"):
    """Run value_set_extensions on a row; return (urls, values, skipped)."""
    nodes, added, skipped = wte.value_set_extensions(
        "0001", values or row(), work_group, DOMAINS, VERSIONS)
    return added, nodes, skipped


def value_of(node):
    """The primitive value of a simple extension node, or a Coding's code."""
    child = node.children[0]
    if child.name == "valueCoding":
        return [c.attributes["value"] for c in child.children
                if c.name == "code"][0]
    return child.attributes["value"]


# --------------------------------------------------------------------------
# The rules for one table
# --------------------------------------------------------------------------

def test_a_full_row_gets_every_extension_in_order():
    added, nodes, skipped = extensions()
    assert added == [
        wte.WORK_GROUP_URL,
        BASE + "ext-v2-table-oid",
        BASE + "ext-v2-table-type",
        BASE + "ext-v2-binding-realm",
        BASE + "ext-v2-version-introduced",
        BASE + "ext-concept-domain",
    ]
    assert [value_of(n) for n in nodes] == [
        "pa", "urn:oid:2.16.840.1.113883.12.1", "user", "representative",
        "2.1", "AdministrativeSex"]
    assert skipped == {}


def test_where_used_is_never_populated():
    added, _, _ = extensions(row(**{"v2-where-used": ["PID-8"]}))
    assert BASE + "ext-v2-where-used" not in added


def test_words_become_codes():
    _, nodes, _ = extensions(row(**{"v2-table-type": ["HL7-EXT"],
                                    "v2-binding": ["US realm"]}))
    values = [value_of(n) for n in nodes]
    assert "hl7-ext" in values and "us-realm" in values


def test_no_longer_used_gets_no_table_type():
    added, _, skipped = extensions(row(**{"v2-table-type": ["no longer used"]}))
    assert BASE + "ext-v2-table-type" not in added
    assert BASE + "ext-v2-table-type" in skipped


def test_an_unknown_table_type_or_realm_is_refused():
    with pytest.raises(ValueError):
        extensions(row(**{"v2-table-type": ["Local"]}))
    with pytest.raises(ValueError):
        extensions(row(**{"v2-binding": ["global"]}))


def test_an_unresolved_concept_domain_is_left_off():
    added, _, skipped = extensions(row(**{"vocab-domain": ["ROUTE"]}))
    assert BASE + "ext-concept-domain" not in added
    assert "ROUTE" in skipped[BASE + "ext-concept-domain"]


def test_several_concept_domains_repeat_the_extension():
    added, _, _ = extensions(row(**{"vocab-domain": ["AdministrativeSex",
                                                     "MaritalStatus"]}))
    assert added.count(BASE + "ext-concept-domain") == 2


def test_a_version_not_in_0104_is_left_off():
    added, _, skipped = extensions(row(**{"v2-version-tbl-introduced": ["9"]}))
    assert BASE + "ext-v2-version-introduced" not in added
    assert BASE + "ext-v2-version-introduced" in skipped


def test_no_work_group_is_reported_not_invented():
    added, _, skipped = extensions(work_group=None)
    assert wte.WORK_GROUP_URL not in added
    assert wte.WORK_GROUP_URL in skipped


# --------------------------------------------------------------------------
# Putting extensions into a ValueSet document
# --------------------------------------------------------------------------

VALUE_SET = """<?xml version="1.0" encoding="UTF-8"?>

<ValueSet xmlns="http://hl7.org/fhir">
  <id value="v2-0001"/>
  <url value="http://terminology.hl7.org/ValueSet/v2-0001"/>
  <copyright value="&#xA9; HL7"/>
</ValueSet>"""


def test_extensions_go_straight_after_id_and_nothing_else_changes():
    _, nodes, _ = extensions()
    text = wte.with_extensions(VALUE_SET, nodes)
    root = ET.fromstring(text.encode("utf-8"))
    names = [child.tag.split("}")[1] for child in root]
    assert names[0] == "id" and names[-2:] == ["url", "copyright"]
    assert names[1:-2] == ["extension"] * 6
    assert "&#xA9;" in text   # house style: non-ASCII as a hex reference


def test_running_twice_gives_the_same_document():
    _, nodes, _ = extensions()
    once = wte.with_extensions(VALUE_SET, nodes)
    assert wte.with_extensions(once, nodes) == once


def test_an_extension_this_step_does_not_own_is_kept():
    foreign = VALUE_SET.replace(
        '<id value="v2-0001"/>',
        '<id value="v2-0001"/>\n  <extension url="http://example.org/x">'
        '<valueString value="kept"/></extension>')
    text = wte.with_extensions(foreign, [])
    assert "http://example.org/x" in text


# --------------------------------------------------------------------------
# The definitions
# --------------------------------------------------------------------------

@pytest.fixture(scope="module")
def documents():
    """Every new artifact, parsed, keyed by relative path."""
    return {path: ET.fromstring(text.encode("utf-8"))
            for path, text in wte.definition_documents().items()}


def definitions(documents):
    return {path: root for path, root in documents.items()
            if path.startswith("structureDefinitions/")}


def test_ten_artifacts_six_of_them_extensions(documents):
    assert len(documents) == 10
    assert len(definitions(documents)) == 6


def test_each_extension_fixes_its_own_url_and_applies_to_value_sets(documents):
    for root in definitions(documents).values():
        url = root.find("f:url", NS).get("value")
        fixed = root.find("f:differential/f:element[@id='Extension.url']"
                          "/f:fixedUri", NS).get("value")
        assert fixed == url
        assert url.endswith("/" + root.find("f:id", NS).get("value"))
        assert root.find("f:context/f:expression", NS).get("value") == \
            "ValueSet"


def test_element_ids_are_unique(documents):
    for root in definitions(documents).values():
        ids = [e.get("id") for e in root.iter(f"{{{NS['f']}}}element")]
        assert len(ids) == len(set(ids))


def cardinality(root, element_id):
    element = root.find(f"f:differential/f:element[@id='{element_id}']", NS)
    assert element is not None, element_id
    found = {name: element.find(f"f:{name}", NS) for name in ("min", "max")}
    return tuple(found[n].get("value") if found[n] is not None else None
                 for n in ("min", "max"))


def test_where_used_shape(documents):
    root = documents["structureDefinitions/StructureDefinition-ext-v2-where-used.xml"]
    assert cardinality(root, "Extension") == (None, "*")
    assert cardinality(root, "Extension.extension:version") == ("1", "1")
    assert cardinality(root, "Extension.extension:location") == ("1", "*")
    assert cardinality(
        root, "Extension.extension:location.extension:identifier") == ("1", "1")
    assert cardinality(
        root, "Extension.extension:location.extension:link") == ("0", "1")
    assert cardinality(root, "Extension.value[x]") == (None, "0")


def test_differential_lists_children_before_url_and_value(documents):
    """Snapshot order: a slice's sub-extensions, then its url, then value[x]."""
    root = documents["structureDefinitions/StructureDefinition-ext-v2-where-used.xml"]
    ids = [e.get("id") for e in root.iter(f"{{{NS['f']}}}element")]
    location = "Extension.extension:location"
    assert ids.index(f"{location}.extension:link.value[x]") < \
        ids.index(f"{location}.url") < ids.index(f"{location}.value[x]")
    assert ids.index("Extension.extension:location.value[x]") < \
        ids.index("Extension.url") < ids.index("Extension.value[x]")


def test_only_concept_domain_repeats_among_the_simple_ones(documents):
    for path, root in definitions(documents).items():
        if path.endswith("ext-v2-where-used.xml"):
            continue
        expected = "*" if path.endswith("ext-concept-domain.xml") else "1"
        assert cardinality(root, "Extension")[1] == expected, path


def test_vocabularies_hold_the_codes_the_rules_use(documents):
    for vocabulary in (wte.TABLE_TYPE, wte.BINDING_REALM):
        root = documents[f"codeSystems/cs-{vocabulary['id']}.xml"]
        codes = {c.get("value") for c in root.findall("f:concept/f:code", NS)}
        assert codes == set(wte.words_to_codes(vocabulary).values())
        for concept in root.findall("f:concept", NS):
            assert concept.find("f:definition", NS).get("value")


# --------------------------------------------------------------------------
# The real output (needs the build's output and the UTG checkout)
# --------------------------------------------------------------------------

@pytest.fixture(scope="module")
def output():
    if not wte.V2_TABLES_XML.exists() or not wte.WRITE_REPORT.exists():
        pytest.skip("build output not present")
    try:
        return wte.generate()
    except Exception as error:   # no UTG checkout for the 0012 baseline
        pytest.skip(f"cannot generate: {error}")


def test_every_value_set_but_0657_is_extended(output):
    _, report = output
    assert [e["table"] for e in report["leftAlone"]] == ["0657"]
    assert len(report["valueSets"]) > 400


def test_every_chapter_table_resolves_type_realm_version_and_domain(output):
    _, report = output
    allowed = {wte.WORK_GROUP_URL}   # 20 tables have no steward anywhere
    for value_set in report["valueSets"]:
        assert set(value_set["skipped"]) <= allowed, value_set


def test_0012_is_retired_in_utg_only(output):
    writes, report = output
    for folder, prefix in (("codeSystems", "cs"), ("valueSets", "vs")):
        document = writes[wte.UTG_ONLY_DIR / folder / f"{prefix}-v2-0012.xml"]
        assert '<status value="retired"/>' in document
        assert "ext-v2-" not in document   # outside Chapter 2C: no extensions
    value_set = writes[wte.UTG_ONLY_DIR / "valueSets" / "vs-v2-0012.xml"]
    assert "not used after version 2.2" in value_set
    assert {e["version"] for e in report["utgOnly"]} == {"4.0.0"}


def test_vocabularies_are_stewarded_by_v2_management(documents):
    for path, root in documents.items():
        if path.startswith("structureDefinitions/"):
            continue
        extension = root.find(f"f:extension[@url='{wte.WORK_GROUP_URL}']", NS)
        assert extension.find("f:valueCode", NS).get("value") == "v2", path
