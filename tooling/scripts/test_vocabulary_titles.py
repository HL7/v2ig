"""Tests for the human-friendly title rules in vocabulary_titles.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import vocabulary_titles as titles  # noqa: E402
import import_tho_resources as importer  # noqa: E402


def test_title_case_handles_acronyms_small_words_and_slashes():
    words = titles.table_name_words("DRG status of patient/guarantor id")
    assert titles.title_case(words) == "DRG Status of Patient/Guarantor ID"


def test_the_default_keeps_the_current_code_ending():
    assert titles.default_title("9999", "Visit Priority Code", "visitPriority") == "Visit Priority"
    assert titles.default_title("9999", "Visit Priority Code", "hl7VS-visitPriorityCode") == "Visit Priority Code"


def test_plural_and_no_code_tables_override_the_ending():
    assert titles.default_title("0008", "Acknowledgment code", "hl7VS-acknowledgmentCode") == "Acknowledgment Codes"
    assert titles.default_title("0201", "Telecommunication Use Code", "hl7VS-telecommunicationUseCode") == "Telecommunication Use"


def test_overrides_suffix_and_left_alone():
    assert titles.resource_title("0150", "CodeSystem", "x", "x") == "Certification Patient Type"
    assert titles.resource_title("0150", "ValueSet", "x", "x") == "Precertification Patient Type"
    assert titles.resource_title("0002", "ValueSet", "Marital Status", "hl7VS-maritalStatus") == "Marital Status (v2)"
    assert titles.resource_title("0657", "ValueSet", "Device Type", "hl7VS-deviceType") is None


def test_the_rule_sets_do_not_overlap():
    """A table cannot be both plural and code-less, and an override makes its
    ending rule irrelevant -- a table in both would be a decision recorded
    twice, and the two could drift apart."""
    assert not titles.PLURAL_CODES_TABLES & titles.NO_CODE_TABLES
    overridden = {table for table, _ in titles.TITLE_OVERRIDES}
    assert (titles.PLURAL_CODES_TABLES | titles.NO_CODE_TABLES) & overridden == {"0270", "0468"}, (
        "only 0270 and 0468 are deliberately in both, with the same answer")


def test_an_import_changes_only_title_version_and_narrative():
    tho = {"resourceType": "CodeSystem", "id": "v2-0524", "name": "SequenceCondition",
           "title": "sequenceCondition", "version": "3.0.0", "status": "active",
           "text": {"status": "generated", "div": "<div>stale</div>"}}
    resource, note = importer.import_resource(tho, "Order Sequence Condition")
    assert resource["title"] == "Order Sequence Condition"
    assert resource["name"] == "SequenceCondition"
    assert resource["version"] != "3.0.0" and note["incremented"]
    assert "text" not in resource
    assert {k: v for k, v in resource.items() if k not in ("title", "version")} == {
        k: v for k, v in tho.items() if k not in ("title", "version", "text")}
