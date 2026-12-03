#!/usr/bin/env python3
"""Republish selected THO resources that Chapter 2C does not carry.

Everything else in this IG comes from Chapter 2C, merged with THO. A few THO
resources need a change this IG makes even though Chapter 2C (v2.9.1) has no
table for them. They are listed in RULED_IMPORTS: each is copied from the THO
snapshot unchanged except for what the ruling names, and given a new version
under the TSMG versioning policy, since any change is a version change.

Output: `v291-fhir/imported/<ResourceType>-<id>.json`, which
`stage_vocab_ig.py` copies into the IG. The directory is replaced on every
run, so a ruling that is removed takes its resources out with it.

Usage:
    python3 tooling/scripts/import_tho_resources.py
"""

import copy
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import tho_versioning_policy as versioning  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
THO_SNAPSHOT_DIR = PROJECT_ROOT / "tho-r5"
OUTPUT_DIR = PROJECT_ROOT / "v291-fhir" / "imported"

# Keyed by THO resource id. Each ruling lists the resource types to import and
# the new title. Only `title` changes; `name` stays, because tooling can
# reference a resource by name.
RULED_IMPORTS = {
    "v2-0524": {
        "resource_types": ("CodeSystem", "ValueSet"),
        "title": "Order Sequence Condition",
        "why": "Table 0524 is not in Chapter 2C v2.9.1, but its THO title "
               "(sequenceCondition) collides with table 0504's Sequence "
               "Condition. Retitled Order Sequence Condition (project lead, "
               "2026-12-03).",
    },
}


def import_resource(tho_resource, title):
    """Return a copy of *tho_resource* with the new title, its new version and
    no narrative (the publisher generates one).

    Returns:
        A ``(resource, version_note)`` pair; ``version_note`` is what
        `tho_versioning_policy.next_version` decided.
    """
    resource = copy.deepcopy(tho_resource)
    changed = ["title"] if resource.get("title") != title else []
    resource["title"] = title
    # THO's narrative was generated from THO's resource and is marked
    # `generated`; the publisher rejects a supplied narrative that claims to
    # be generated, and this one would describe the old title. Dropping it
    # lets the publisher generate a correct one; narrative is not versioned.
    resource.pop("text", None)
    note = versioning.next_version(resource["resourceType"],
                                   tho_resource.get("version"), changed)
    resource["version"] = note["version"]
    return resource, note


def main():
    """Write every ruled import into OUTPUT_DIR."""
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)

    print("=== Importing ruled THO resources ===")
    for resource_id, ruling in RULED_IMPORTS.items():
        for resource_type in ruling["resource_types"]:
            source = THO_SNAPSHOT_DIR / f"{resource_type}-{resource_id}.json"
            if not source.is_file():
                sys.exit(f"ERROR: THO snapshot has no {source.name}")
            resource, note = import_resource(json.loads(source.read_text()),
                                             ruling["title"])
            target = OUTPUT_DIR / source.name
            target.write_text(json.dumps(resource, indent=2,
                                         ensure_ascii=False) + "\n")
            print(f"  {source.name:32} '{resource['title']}' "
                  f"{resource['version']} ({note['reason']})")


if __name__ == "__main__":
    main()
