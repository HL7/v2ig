#!/usr/bin/env python3
"""Tests for the concept domains generator's handling of THO's narrative.

THO's `conceptdomains` carries a narrative generated from THO's version of the
code system, with `text.status = generated`. We add concepts, so that
narrative is stale, and the IG Publisher rejects a supplied narrative that
claims to be generated. The generator drops it so the publisher generates a
correct one. These tests pin that.

Run:
    python3 -m pytest tooling/scripts/test_generate_concept_domains.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_concept_domains as gen  # noqa: E402


def test_inherited_narrative_is_removed():
    resource = {"resourceType": "CodeSystem",
                "text": {"status": "generated", "div": "<div>THO's table</div>"}}

    assert gen.drop_inherited_narrative(resource) is True
    assert "text" not in resource


def test_a_resource_without_narrative_is_left_alone():
    resource = {"resourceType": "CodeSystem", "id": "conceptdomains"}

    assert gen.drop_inherited_narrative(resource) is False
    assert resource == {"resourceType": "CodeSystem", "id": "conceptdomains"}


def test_the_built_resource_has_no_narrative_and_records_why():
    """The whole build path drops the narrative and reports it as a divergence."""
    tho = {"resourceType": "CodeSystem", "id": "conceptdomains", "version": "3.0.0",
           "text": {"status": "generated", "div": "<div>stale</div>"}, "concept": []}

    resource, divergences, _ = gen.build(tho, {}, {})

    assert "text" not in resource
    assert [d["kind"] for d in divergences].count("inherited_narrative_dropped") == 1


def test_the_description_typo_is_corrected_and_recorded():
    tho = {"resourceType": "CodeSystem", "id": "conceptdomains", "version": "3.0.0",
           "description": "Concept Domains - includes both v2 abd v3 concept domains",
           "concept": []}

    resource, divergences, _ = gen.build(tho, {}, {})

    assert resource["description"] == (
        "Concept Domains - includes both v2 and v3 concept domains")
    assert "inherited_metadata_corrected" in [d["kind"] for d in divergences]
