"""Tests for sync_utg_branch.py, on a miniature UTG checkout in tmp_path."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sync_utg_branch as sync  # noqa: E402


def resource(resource_type, rid, status="active", title="T"):
    """A minimal UTG-style resource document."""
    kind = "CodeSystem" if resource_type == "CodeSystem" else "ValueSet"
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n\n'
            f'<{kind} xmlns="http://hl7.org/fhir">\n'
            f'  <id value="{rid}"/>\n'
            f'  <url value="http://terminology.hl7.org/{kind}/{rid}"/>\n'
            f'  <title value="{title}"/>\n'
            f'  <status value="{status}"/>\n'
            f'</{kind}>')


def manifest(*references):
    """A control manifest listing *references* in the house shape."""
    body = "".join(sync.entry_block(r) for r in references)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n\n'
            '<List xmlns="http://hl7.org/fhir">\n'
            '  <id value="m"/>\n' + body + '</List>')


@pytest.fixture
def world(tmp_path):
    """A UTG checkout plus a generated tree, report and conceptdomains."""
    utg = tmp_path / "UTG"
    sot = utg / sync.SOURCE_OF_TRUTH
    files = {
        "v2/codeSystems/cs-v2-0001.xml": resource("CodeSystem", "v2-0001"),
        "v2/valueSets/vs-v2-0001.xml": resource("ValueSet", "v2-0001"),
        "v2/valueSets/vs-v2-0952.xml": resource("ValueSet", "v2-0952"),
        "v2/valueSets/vs-v2-0999.xml": resource("ValueSet", "v2-0999"),
        "retired/valueSets/vs-v2-0719.xml": resource(
            "ValueSet", "v2-0719", "retired"),
        "unified/codeSystems/conceptdomains.xml": resource(
            "CodeSystem", "conceptdomains"),
        "v2/v2-tables.xml": resource("CodeSystem", "v2-tables"),
    }
    for relative, text in files.items():
        (sot / relative).parent.mkdir(parents=True, exist_ok=True)
        (sot / relative).write_text(text, encoding="utf-8")
    live = ("CodeSystem/v2-tables", "CodeSystem/v2-0001", "ValueSet/v2-0001",
            "ValueSet/v2-0952", "ValueSet/v2-0999")
    manifests = sot / sync.MANIFEST_DIR
    manifests.mkdir(parents=True)
    for name in sync.LIVE_MANIFESTS:
        (manifests / name).write_text(manifest(*live), encoding="utf-8")
    (manifests / sync.RETIRED_MANIFEST).write_text(
        manifest("ValueSet/v2-0719"), encoding="utf-8")

    generated = tmp_path / "gen"
    outputs = {
        "codeSystems/cs-v2-0001.xml": resource("CodeSystem", "v2-0001",
                                               title="New"),
        "valueSets/vs-v2-0001.xml": resource("ValueSet", "v2-0001"),
        "valueSets/vs-v2-0952.xml": resource("ValueSet", "v2-0952",
                                             "retired"),
        "valueSets/vs-v2-0719.xml": resource("ValueSet", "v2-0719",
                                             "retired", title="New"),
        "valueSets/vs-v2-0500.xml": resource("ValueSet", "v2-0500"),
        "valueSets/vs-gender-harmony-attributes.xml": resource(
            "ValueSet", "gender-harmony-attributes"),
    }
    for relative, text in outputs.items():
        (generated / relative).parent.mkdir(parents=True, exist_ok=True)
        (generated / relative).write_text(text, encoding="utf-8")
    report = tmp_path / "report.json"
    report.write_text(json.dumps({"tables": [
        {"table": "0001", "written": ["codeSystems/cs-v2-0001.xml",
                                      "valueSets/vs-v2-0001.xml"]},
        {"table": "0952", "written": ["valueSets/vs-v2-0952.xml"]},
        {"table": "0719", "written": ["valueSets/vs-v2-0719.xml"]},
        {"table": "0500", "written": ["valueSets/vs-v2-0500.xml"]},
        {"table": "0820",
         "written": ["valueSets/vs-gender-harmony-attributes.xml"]},
    ]}), encoding="utf-8")
    concept = tmp_path / "cd.json"
    concept.write_text(json.dumps({
        "resourceType": "CodeSystem", "id": "conceptdomains",
        "url": "http://terminology.hl7.org/CodeSystem/conceptdomains",
        "version": "4.0.0", "date": "2026-10-27", "status": "active",
        "caseSensitive": True}), encoding="utf-8")

    v2_tables = tmp_path / "v2-tables.xml"
    v2_tables.write_text(resource("CodeSystem", "v2-tables", title="New"),
                         encoding="utf-8")

    # What write_table_extensions.py writes: an extension definition, one
    # of its vocabularies, and a UTG-only edit to a table UTG already holds.
    extensions = tmp_path / "extensions"
    utg_only = tmp_path / "utg-only"
    extra = {
        extensions / "structureDefinitions" / "StructureDefinition-ext-x.xml":
            "<StructureDefinition/>",
        extensions / "codeSystems" / "cs-v2-table-type.xml":
            resource("CodeSystem", "v2-table-type"),
        utg_only / "valueSets" / "vs-v2-0999.xml":
            resource("ValueSet", "v2-0999", title="Edited"),
    }
    for path, text in extra.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run(check=False):
        return sync.sync(utg, check=check, generated_dir=generated,
                         report_path=report, concept_domains=concept,
                         v2_tables=v2_tables, extensions_dir=extensions,
                         utg_only_dir=utg_only)
    return {"sot": sot, "utg": utg, "run": run}


def refs(path):
    """References listed in a manifest file, in order."""
    return [m.group(1) for m in sync.ENTRY_RE.finditer(
        path.read_text(encoding="utf-8"))]


def test_check_changes_nothing(world):
    before = {p: p.read_bytes() for p in world["sot"].rglob("*") if p.is_file()}
    summary = world["run"](check=True)
    after = {p: p.read_bytes() for p in world["sot"].rglob("*") if p.is_file()}
    assert before == after
    assert summary["added"]


def test_existing_files_are_overwritten_in_place(world):
    world["run"]()
    text = (world["sot"] / "v2/codeSystems/cs-v2-0001.xml").read_text()
    assert '<title value="New"/>' in text


def test_unchanged_files_are_reported_unchanged(world):
    summary = world["run"]()
    assert "v2/valueSets/vs-v2-0001.xml" in summary["unchanged"]


def test_a_retired_resource_moves_to_retired(world):
    summary = world["run"]()
    sot = world["sot"]
    assert not (sot / "v2/valueSets/vs-v2-0952.xml").exists()
    assert (sot / "retired/valueSets/vs-v2-0952.xml").exists()
    assert ("v2/valueSets/vs-v2-0952.xml -> retired/valueSets/vs-v2-0952.xml"
            in summary["moved"])
    for name in sync.LIVE_MANIFESTS:
        assert "ValueSet/v2-0952" not in refs(sot / sync.MANIFEST_DIR / name)
    retired = refs(sot / sync.MANIFEST_DIR / sync.RETIRED_MANIFEST)
    assert retired == ["ValueSet/v2-0719", "ValueSet/v2-0952"]


def test_an_already_retired_resource_stays_put(world):
    world["run"]()
    sot = world["sot"]
    assert '<title value="New"/>' in (
        sot / "retired/valueSets/vs-v2-0719.xml").read_text()
    assert refs(sot / sync.MANIFEST_DIR / sync.RETIRED_MANIFEST).count(
        "ValueSet/v2-0719") == 1


def test_new_resources_go_to_v2_in_table_order(world):
    world["run"]()
    sot = world["sot"]
    assert (sot / "v2/valueSets/vs-v2-0500.xml").exists()
    assert (sot / "v2/valueSets/vs-gender-harmony-attributes.xml").exists()
    order = refs(sot / sync.MANIFEST_DIR / "v2-Rendering.xml")
    assert order == ["CodeSystem/v2-tables", "CodeSystem/v2-0001",
                     "ValueSet/v2-0001", "ValueSet/v2-0500",
                     "ValueSet/gender-harmony-attributes", "ValueSet/v2-0999",
                     "CodeSystem/v2-table-type"]


def test_resources_utg_holds_and_we_do_not_write_are_kept(world):
    world["run"]()
    assert (world["sot"] / "v2/valueSets/vs-v2-0999.xml").exists()


def test_conceptdomains_is_written_as_xml_without_date(world):
    world["run"]()
    text = (world["sot"] / "unified/codeSystems/conceptdomains.xml").read_text()
    assert '<version value="4.0.0"/>' in text
    assert "<date" not in text
    assert '<caseSensitive value="true"/>' in text


def test_v2_tables_is_copied_in_place(world):
    summary = world["run"]()
    text = (world["sot"] / "v2/v2-tables.xml").read_text()
    assert '<title value="New"/>' in text
    assert "v2/v2-tables.xml" in summary["overwritten"]


def test_un_retiring_is_refused(world):
    generated = Path(world["sot"]).parents[2] / "gen"
    (generated / "valueSets/vs-v2-0719.xml").write_text(
        resource("ValueSet", "v2-0719", "active"), encoding="utf-8")
    with pytest.raises(ValueError, match="un-retiring"):
        world["run"](check=True)


def test_running_twice_changes_nothing_more(world):
    world["run"]()
    sot = world["sot"]
    before = {p: p.read_bytes() for p in sot.rglob("*") if p.is_file()}
    summary = world["run"]()
    after = {p: p.read_bytes() for p in sot.rglob("*") if p.is_file()}
    assert before == after
    assert not summary["manifests"]


def test_extension_definitions_go_to_input_resources(world):
    summary = world["run"]()
    target = world["utg"] / "input" / "resources" / "StructureDefinition-ext-x.xml"
    assert target.read_text(encoding="utf-8") == "<StructureDefinition/>"
    assert "input/resources/StructureDefinition-ext-x.xml" in summary["added"]
    for name in sync.LIVE_MANIFESTS:
        manifest_refs = refs(world["sot"] / sync.MANIFEST_DIR / name)
        assert not any("ext-x" in r for r in manifest_refs)


def test_a_new_vocabulary_goes_to_v2_and_the_end_of_the_manifests(world):
    world["run"]()
    assert (world["sot"] / "v2/codeSystems/cs-v2-table-type.xml").exists()
    for name in ("v2-Rendering.xml", "v2-Publishing.xml"):
        assert refs(world["sot"] / sync.MANIFEST_DIR / name)[-1] == \
            "CodeSystem/v2-table-type"
    assert "CodeSystem/v2-table-type" in refs(
        world["sot"] / sync.MANIFEST_DIR / "allHL7-Rendering.xml")


def test_a_utg_only_edit_overwrites_in_place(world):
    summary = world["run"]()
    text = (world["sot"] / "v2/valueSets/vs-v2-0999.xml").read_text(
        encoding="utf-8")
    assert 'title value="Edited"' in text
    assert "v2/valueSets/vs-v2-0999.xml" in summary["overwritten"]
