"""Tests for write_v2_tables.py: the field rules, then the real output."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import write_v2_tables as v2t  # noqa: E402

NS = {"f": "http://hl7.org/fhir"}


def chapter(type_="User", realm=None, domain=None, steward="PA"):
    """A minimal Chapter 2C record."""
    return {
        "tableMetadata": {"Type": type_, "Steward": steward},
        "bindings": [{"Realm": realm}] if realm else [],
        "conceptDomain": {"SymbolicName": domain} if domain else None,
    }


def ig(cs=None, vs=None, action="code-system-and-value-set", replacement=None):
    """What the IG writes for one table, shaped like load_ig_tables()."""
    return {"action": action, "cs": cs, "vs": vs,
            "retired": action in ("retired-by-ruling", "superseded-by-ruling"),
            "replacement": replacement, "retirement": None}


def facts(url, oid=None, title=None, systems=()):
    """Facts of one IG resource, shaped like read_resource_facts()."""
    return {"url": url, "oid": oid, "title": title, "description": None,
            "status": "active", "systems": list(systems)}


# --------------------------------------------------------------------------
# Field rules
# --------------------------------------------------------------------------

def test_clean_title_strips_only_a_trailing_v2_suffix():
    assert v2t.clean_title("Work Classification ODH (v2)") == \
        "Work Classification ODH"
    assert v2t.clean_title("Version ID for HL7 v2") == "Version ID for HL7 v2"


def test_binding_uses_chapter_realm_over_tho_code():
    assert v2t.binding_realm(chapter(realm="example"), "0") == "example"


def test_binding_falls_back_to_words_for_tho_code():
    assert v2t.binding_realm(chapter(), "3") == "universal"
    assert v2t.binding_realm(None, "4") == "US realm"
    assert v2t.binding_realm(None, "0") == "unspecified"


def test_table_type_comes_from_chapter_except_undefined():
    assert v2t.table_type(chapter("External"), "Externally defined") == \
        "External"
    assert v2t.table_type(chapter("undefined"), "User") == "User"
    assert v2t.table_type(None, "HL7") == "HL7"


def test_table_type_override_beats_chapter():
    assert v2t.table_type(chapter("User"), "Externally defined", "0458") == \
        "External"


def test_domain_keeps_a_tho_value_that_resolves():
    # 0003: the chapter says "Event", a different domain from THO's EventType.
    codes = {"EventType", "Event"}
    assert v2t.domain_code(chapter(domain="Event"), "EventType", codes) == \
        "EventType"


def test_domain_fills_from_chapter_when_tho_does_not_resolve():
    codes = {"ProcedurePractitionerIdentifierCodeType"}
    record = chapter(domain="ProcedurePractitionerIdentifierCodeType")
    assert v2t.domain_code(record, None, codes) == \
        "ProcedurePractitionerIdentifierCodeType"
    assert v2t.domain_code(chapter(domain="Nope"), "Gone", codes) == "Gone"


def test_steward_maps_public_health():
    assert v2t.steward_code(chapter(steward="PH")) == "pher"
    assert v2t.steward_code(chapter(steward="PA")) == "pa"


def test_identity_takes_cs_and_vs_from_the_ig():
    written = ig(cs=facts("http://x/CodeSystem/a", "1.2"),
                 vs=facts("http://x/ValueSet/a", "3.4"))
    tho = {"v2-cs-oid": ["9"], "v2-cs-uri": ["old"]}
    assert v2t.identity(written, tho) == {
        "v2-cs-oid": ["1.2"], "v2-cs-uri": ["http://x/CodeSystem/a"],
        "v2-vs-oid": ["3.4"], "v2-vs-uri": ["http://x/ValueSet/a"]}


def test_identity_of_value_set_only_uses_compose_systems():
    written = ig(vs=facts("http://x/ValueSet/a", None,
                          systems=["http://snomed.info/sct", "http://y"]),
                 action="value-set-only")
    result = v2t.identity(written, {"v2-cs-oid": ["9"], "v2-vs-oid": ["8"]})
    assert result["v2-cs-uri"] == ["http://snomed.info/sct", "http://y"]
    assert result["v2-cs-oid"] == ["9"]   # no IG CodeSystem: THO's stays
    assert result["v2-vs-oid"] == ["8"]   # IG VS has no OID: THO's stays


def test_identity_without_ig_keeps_tho():
    tho = {"v2-cs-uri": ["a"], "v2-vs-uri": ["b"]}
    assert v2t.identity(None, tho)["v2-cs-uri"] == ["a"]


# --------------------------------------------------------------------------
# Rows
# --------------------------------------------------------------------------

THO_ROW = {
    "code": "0719",
    "display": "Access Restriction Reason Code",
    "property": [
        {"code": "v2-cs-uri", "valueCode": "http://old/cs"},
        {"code": "v2-cs-version", "valueInteger": 10},
        {"code": "v2-binding", "valueString": "1"},
    ],
}


def superseded():
    return ig(vs=facts("http://terminology.hl7.org/ValueSet/v2-0719",
                       title="InformationSensitivityPolicy"),
              action="superseded-by-ruling",
              replacement="http://terminology.hl7.org/ValueSet/v3-X")


def test_retired_row_gets_status_and_comment_but_no_inactive():
    _, _, values = v2t.update_row("0719", THO_ROW, superseded(), None, set())
    assert values["status"] == ["retired"]
    assert "inactive" not in values
    assert values["v2-codes-table-comment"] == [
        "Retired. Superseded by value set v3-X, "
        "http://terminology.hl7.org/ValueSet/v3-X."]


def test_retired_row_keeps_tho_display():
    display, _, _ = v2t.update_row("0719", THO_ROW, superseded(), None, set())
    assert display == "Access Restriction Reason Code"


def test_live_row_takes_cleaned_value_set_title():
    written = ig(vs=facts("http://v", title="Better Name (v2)"))
    display, _, _ = v2t.update_row("0719", THO_ROW, written, None, set())
    assert display == "Better Name"


def test_cs_version_is_removed_and_misspelling_fixed():
    row = {"code": "0078", "property": [
        {"code": "v2cs-uri", "valueCode": "http://a"},
        {"code": "v2-cs-version", "valueInteger": 10}]}
    _, _, values = v2t.update_row("0078", row, None, None, set())
    assert values["v2-cs-uri"] == ["http://a"]
    assert "v2-cs-version" not in values and "v2cs-uri" not in values


def test_declarations_keep_url_types_and_add_status():
    tho = [{"code": "v2-cs-uri", "type": "code"},
           {"code": "v2-cs-version", "type": "integer"},
           {"code": "v2-binding", "type": "string",
            "description": "V2 Binding Code"}]
    declared = {p["code"]: p for p in v2t.property_declarations(tho)}
    assert declared["v2-cs-uri"]["type"] == "code"
    assert "v2-cs-version" not in declared
    assert declared["v2-binding"]["description"] == "V2 Binding Realm"
    assert declared["status"]["type"] == "code"


def test_build_refuses_an_undeclared_property():
    tho = {"id": "v2-tables", "contact": []}
    rows = [("0001", "A", None, {"mystery": ["x"]})]
    with pytest.raises(ValueError, match="undeclared"):
        v2t.build(tho, rows, [])


# --------------------------------------------------------------------------
# The real output
# --------------------------------------------------------------------------

INPUTS = (v2t.THO_V2_TABLES, v2t.WRITE_REPORT, v2t.CONCEPT_DOMAINS_JSON)


@pytest.fixture(scope="module")
def output():
    """The generated document, parsed, with rows keyed by table."""
    if not all(path.exists() for path in INPUTS):
        pytest.skip("build outputs not present; run the build chain first")
    text, changes = v2t.generate()
    root = ET.fromstring(text)
    rows = {}
    for concept in root.findall("f:concept", NS):
        props = {}
        for prop in concept.findall("f:property", NS):
            code = prop.find("f:code", NS).get("value")
            value = [e for e in prop if not e.tag.endswith("}code")][0]
            props.setdefault(code, []).append(
                (value.tag.split("}")[1], value.get("value")))
        display = concept.find("f:display", NS)
        rows[concept.find("f:code", NS).get("value")] = {
            "display": display.get("value") if display is not None else None,
            "props": props}
    return {"text": text, "root": root, "rows": rows, "changes": changes}


def test_version_is_bumped(output):
    assert output["root"].find("f:version", NS).get("value") == "8.0.0"


def test_date_is_updated(output):
    assert output["root"].find("f:date", NS).get("value") == "2026-12-11"


def test_new_rows_are_added_in_order(output):
    codes = list(output["rows"])
    assert codes == sorted(codes)
    assert len(codes) == 632
    for table in v2t.NEW_ROWS:
        assert table in output["rows"]
    assert output["rows"]["0820"]["props"]["v2-vs-uri"] == [
        ("valueCode",
         "http://terminology.hl7.org/ValueSet/gender-harmony-attributes")]


def test_removed_and_misspelled_properties_are_gone(output):
    text = output["text"]
    assert "v2-cs-version" not in text
    assert "v2cs-uri" not in text
    assert '"inactive"' not in text


def test_url_properties_stay_codes(output):
    # A string URL would render as the resource's title, not the URL.
    for row in output["rows"].values():
        for code in ("v2-cs-uri", "v2-vs-uri"):
            for kind, _ in row["props"].get(code, []):
                assert kind == "valueCode"


def test_retired_tables(output):
    for table in ("0133", "0719", "0952", "0959"):
        props = output["rows"][table]["props"]
        assert props["status"] == [("valueCode", "retired")], table
        assert props["v2-codes-table-comment"][0][1].startswith("Retired."), \
            table
    assert output["rows"]["0719"]["props"]["v2-vs-uri"] == [
        ("valueCode", "http://terminology.hl7.org/ValueSet/v2-0719")]


def test_binding_is_words(output):
    allowed = set(v2t.BINDING_REALMS.values())
    for table, row in output["rows"].items():
        for _, value in row["props"]["v2-binding"]:
            assert value in allowed, (table, value)


def test_display_typo_fixed(output):
    assert output["rows"]["0232"]["display"] == \
        "Insurance Company Contact Reason"
    assert not any(row["display"].endswith(" (v2)")
                   for row in output["rows"].values())


def test_vocab_domain_holds_codes_not_displays(output):
    codes = v2t.load_domain_codes()
    unresolved = [table for table, row in output["rows"].items()
                  for _, value in row["props"].get("vocab-domain", [])
                  if value not in codes]
    # The rows THO names with domains conceptdomains lacks
    # (esc-v2tables-domain-gaps), left as they are.
    assert len(unresolved) == 35
    assert all(table not in unresolved for table in v2t.NEW_ROWS)
    assert output["rows"]["0001"]["props"]["vocab-domain"] == [
        ("valueString", "AdministrativeSex")]


def test_new_rows_have_cld_and_cld_is_described(output):
    for table, cld in v2t.NEW_ROW_CLD.items():
        assert output["rows"][table]["props"]["v2-cld"] == [("valueString", cld)]
    assert "5=non-HL7 value set definition" in output["text"]


def test_0458_is_external(output):
    assert output["rows"]["0458"]["props"]["v2-table-type"] == [
        ("valueCode", "External")]
