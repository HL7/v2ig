#!/usr/bin/env python3
"""Generate the concept domains CodeSystem for the V2.9.1 vocabulary IG.

Chapter 2C gives every code table a Concept Domain block. Most of those domains
are already published by THO in `CodeSystem/conceptdomains`; a substantial
minority are not. This script produces a single CodeSystem that carries both.

Approach (chosen 2026-08-18): EXTEND the THO CodeSystem rather than replace or
subset it. The output keeps THO's canonical URL, so it must be a superset of
THO's content -- shipping fewer concepts at the same canonical URL would
destructively redefine a code system we do not own. Concretely:

  * Every THO concept is carried through unchanged, with its hierarchy,
    definition and properties intact.
  * Concept domains that appear in Chapter 2C but not in THO are appended as
    new top-level concepts, marked `source: v2` -- which is THO's own
    convention for v2-derived domains, and accurate here.
  * Where Chapter 2C and THO describe the same domain differently, THO's
    definition is kept and the difference is RECORDED rather than silently
    resolved.
  * The major version is incremented (3.0.0 -> 4.0.0), because adding concepts
    changes the code system.

Nothing is normalized quietly. Every place the output differs from what
Chapter 2C literally says is written to the divergence report, because the
governing requirement for this IG is fidelity to the published chapter.

Outputs:
    v291-fhir/CodeSystem-conceptdomains.json     the resource
    v291-fhir/conceptdomains-divergences.json    everything to review

Usage:
    python3 tooling/scripts/generate_concept_domains.py
    python3 tooling/scripts/generate_concept_domains.py --dry-run
"""

import argparse
import copy
import glob
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vocabulary_text_policy import apply_text_policy  # noqa: E402
import write_utg_xml  # noqa: E402  (for EXCLUDED_SECTIONS)
from tho_merge import is_editorial  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
VOCAB_DIR = PROJECT_ROOT / "v291-extracted" / "vocabulary"
THO_SNAPSHOT_DIR = PROJECT_ROOT / "tho-r5"
THO_CONCEPT_DOMAINS = THO_SNAPSHOT_DIR / "CodeSystem-conceptdomains.json"
OUTPUT_DIR = PROJECT_ROOT / "v291-fhir"
RESOURCE_PATH = OUTPUT_DIR / "CodeSystem-conceptdomains.json"
DIVERGENCES_PATH = OUTPUT_DIR / "conceptdomains-divergences.json"

# A concept code that a reader would consider a plain token. Codes outside this
# shape are still emitted verbatim -- fidelity wins -- but they are reported.
CLEAN_CODE_RE = re.compile(r"[A-Za-z0-9\-\.]+")


def load_tho():
    """Load THO's concept domains CodeSystem and index its concepts by code."""
    resource = json.loads(THO_CONCEPT_DOMAINS.read_text())
    index = {}

    def walk(concepts, parent=None):
        for concept in concepts:
            index[concept["code"]] = {"concept": concept, "parent": parent}
            walk(concept.get("concept", []), concept["code"])

    walk(resource.get("concept", []))
    return resource, index


def squish_spaces(symbolic_name):
    """Remove internal whitespace from a concept domain symbolic name.

    THO's own concept codes carry no spaces, and the IG Publisher drops spaces
    when it builds a page anchor, so a spaced code is unreachable by link and
    inconsistent with every neighbouring concept. Conforming is the right call
    for now.

    It is worth recording that THO's rendering of these codes elides the spaces
    rather than preserving them for display -- which it arguably did not need
    to do, and which makes the codes harder to read
    (`JobSupervisoryLevelorPayGrade`). Conforming to the pattern is a decision
    to match THO, not an endorsement of it. See
    `v291-extracted/vocabulary-future-corrections.md`.
    """
    return re.sub(r"\s+", "", symbolic_name)


def load_chapter_domains():
    """Collect the concept domains declared in Chapter 2C.

    Returns a dict keyed by symbolic name. A domain can be declared by more
    than one table -- `VolumeUnits` is used by 0568, 0777 and 0930 -- so every
    declaring table is kept, in table order.
    """
    domains = defaultdict(lambda: {"tables": [], "descriptions": [],
                                   "examples": []})
    for path in sorted(VOCAB_DIR.glob("*.json")):
        record = json.loads(path.read_text())
        if record.get("tableNumber") in write_utg_xml.EXCLUDED_SECTIONS:
            continue
        block = record.get("conceptDomain") or {}
        symbolic_name = squish_spaces((block.get("SymbolicName") or "").strip())
        if not symbolic_name:
            continue
        entry = domains[symbolic_name]
        entry["tables"].append({
            "tableNumber": record.get("tableNumber", path.stem),
            "tableName": record.get("tableName", ""),
            "conceptDomainOnly": block.get("Concept Domain Only", ""),
            "domainName": block.get("Concept Domain Name", ""),
            "hasCodes": bool(record.get("codedContent")),
        })
        description = (block.get("Description") or "").strip()
        if description not in entry["descriptions"]:
            entry["descriptions"].append(description)
        # A concept-domain-only table publishes no code system, so any codes
        # its grid prints can only be examples of the domain. Ruled
        # 2026-11-20 (esc-domain-example-codes): carry them in the domain's
        # definition. Placeholder rows such as "..." are not codes.
        if (block.get("Concept Domain Only") or "").strip().lower() == "yes":
            for row in record.get("codedContent") or []:
                code = (row.get("value") or "").strip()
                if not code or not any(ch.isalnum() for ch in code):
                    continue
                entry["examples"].append({
                    "table": record.get("tableNumber", path.stem),
                    "code": code,
                    "display": (row.get("displayName") or "").strip(),
                    "definition": (row.get("definition") or "").strip(),
                })
    return dict(domains)


def examples_markdown(examples):
    """Format example codes the way THO's ActAppointmentType lists examples.

    That concept's definition ends with a bold ``Examples:`` heading and a
    bulleted list, which is the pattern the 2026-11-20 ruling points at.
    """
    lines = []
    for example in examples:
        text = example["code"]
        if example["display"]:
            text += f": {example['display']}"
        if example["definition"]:
            text += f" -- {example['definition']}"
        lines.append(f" *  {text}")
    return "**Examples:**\r\n\r\n" + "\r\n".join(lines)


def with_examples(definition, examples):
    """Append the examples block to a definition, unless it is already there."""
    block = examples_markdown(examples)
    if not definition:
        return block
    if block in definition:
        return definition
    return f"{definition}\r\n\r\n{block}"


def index_concepts(concepts, index=None):
    """Index a CodeSystem's concepts by code, including nested ones."""
    index = {} if index is None else index
    for concept in concepts:
        index[concept["code"]] = concept
        index_concepts(concept.get("concept", []), index)
    return index


def next_major_version(version):
    """Increment the major version, resetting minor and patch to zero.

    Adding concepts is a change to the code system, so "3.0.0" becomes "4.0.0".
    A version that is not in major.minor.patch form is returned unchanged --
    guessing at an unfamiliar scheme would be worse than leaving it alone.
    """
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version or "")
    if not match:
        return version
    return f"{int(match.group(1)) + 1}.0.0"


def normalize_for_match(text):
    """Reduce a symbolic name to letters and digits, for near-match detection."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def normalize_prose(text):
    """Reduce prose to a form in which two descriptions can be compared fairly.

    Two adjustments, both applied to BOTH sides of any comparison:

    Whitespace is folded, so spacing differences are not reported as editorial
    differences.

    The shared text policy is applied. The Chapter 2C corpus already has it
    baked in -- the extractor applies it -- and THO's text does not, so
    comparing raw would report our own normalization as a disagreement between
    the two bodies. Six concept domains differed from THO by nothing but a
    comma this rule had inserted on our side.

    This affects comparison only. Whatever text is emitted is emitted
    unchanged.
    """
    normalized, _ = apply_text_policy("Description", text or "")
    return re.sub(r"\s+", " ", normalized).strip()


def drop_inherited_narrative(resource):
    """Remove the narrative copied from THO, so the IG Publisher generates one.

    THO's narrative was generated from THO's version of this code system. We
    add concepts and bump the major version, so that narrative no longer
    describes the resource it sits in. It also keeps ``text.status =
    generated``, and the publisher rejects a supplied narrative that claims to
    be generated ("Resource has provided narrative, but the narrative
    indicates that it is generated"). Relabelling it ``additional`` would keep
    stale text; dropping it lets the publisher render the actual content.

    Returns:
        True if a narrative was present and removed, False otherwise.
    """
    return resource.pop("text", None) is not None


# Typos in THO's own metadata, corrected at the project lead's request
# (2026-12-01). Each is (field, THO's text, corrected text). A correction whose
# THO text is no longer there is skipped, so a fix THO makes upstream does not
# turn into a stale edit here.
METADATA_CORRECTIONS = (
    ("description",
     "Concept Domains - includes both v2 abd v3 concept domains",
     "Concept Domains - includes both v2 and v3 concept domains"),
)


def correct_metadata(resource):
    """Apply METADATA_CORRECTIONS to *resource*, returning the fields changed."""
    corrected = []
    for field, tho_text, fixed_text in METADATA_CORRECTIONS:
        if resource.get(field) == tho_text:
            resource[field] = fixed_text
            corrected.append(field)
    return corrected


def build(tho_resource, tho_index, chapter_domains):
    """Build the extended CodeSystem and the list of divergences.

    Returns:
        A ``(resource, divergences, additions)`` triple.
    """
    divergences = []

    def record(kind, symbolic_name, detail, chapter_value=None, tho_value=None, tables=None):
        entry = {"kind": kind, "conceptDomain": symbolic_name, "detail": detail}
        if chapter_value is not None:
            entry["chapter2C"] = chapter_value
        if tho_value is not None:
            entry["tho"] = tho_value
        if tables:
            entry["tables"] = tables
        divergences.append(entry)

    # Near-match index, so a Chapter 2C name that differs from THO's only by
    # punctuation or spacing is recognised as the same domain rather than
    # added a second time under a slightly different code.
    tho_by_normalized = defaultdict(list)
    for code in tho_index:
        tho_by_normalized[normalize_for_match(code)].append(code)

    resource = copy.deepcopy(tho_resource)

    if drop_inherited_narrative(resource):
        record("inherited_narrative_dropped", "text",
               "THO's generated narrative describes THO's version of this code "
               "system, not this one, and claims status 'generated'. Dropped "
               "so the IG Publisher generates a narrative from the actual "
               "content. Narrative takes no part in versioning.")

    for field in correct_metadata(resource):
        record("inherited_metadata_corrected", field,
               f"THO's {field} had a typo ('abd' for 'and'); corrected at "
               f"the project lead's request (2026-12-01).")

    # Adding concepts changes the code system, so the major version increments
    # and minor and patch reset -- standard terminology versioning practice.
    inherited_version = resource.get("version", "")
    resource["version"] = next_major_version(inherited_version)

    additions = []
    resource_concepts = index_concepts(resource.get("concept", []))

    for symbolic_name in sorted(chapter_domains):
        entry = chapter_domains[symbolic_name]
        tables = [t["tableNumber"] for t in entry["tables"]]
        description = entry["descriptions"][0] if entry["descriptions"] else ""

        if len(entry["tables"]) > 1:
            record("domain_declared_by_multiple_tables", symbolic_name,
                   "One concept domain is declared by several code tables, so the "
                   "table-to-domain relationship is not one to one.",
                   tables=tables)
        if len(entry["descriptions"]) > 1:
            record("conflicting_descriptions_within_chapter", symbolic_name,
                   "The tables declaring this domain describe it differently. "
                   "The first was used.",
                   chapter_value=entry["descriptions"], tables=tables)
        if not CLEAN_CODE_RE.fullmatch(symbolic_name):
            record("symbolic_name_is_not_a_plain_token", symbolic_name,
                   "Used verbatim as the concept code. Contains characters "
                   "unusual in a code, such as spaces, slashes or punctuation.",
                   chapter_value=symbolic_name, tables=tables)

        examples = entry.get("examples") or []
        if examples:
            record("example_codes_added", symbolic_name,
                   "Codes printed by a concept-domain-only table, added to the "
                   "domain's definition as examples (esc-domain-example-codes).",
                   # Code and display only, exactly as the definition
                   # carries them. The table is already on the record; a
                   # table number in front of a code reads as part of it.
                   chapter_value=[
                       e["code"] + (f": {e['display']}" if e["display"] else "")
                       for e in examples],
                   tables=tables)
            if symbolic_name in resource_concepts:
                target = resource_concepts[symbolic_name]
                target["definition"] = with_examples(
                    target.get("definition", ""), examples)

        if symbolic_name in tho_index:
            tho_concept = tho_index[symbolic_name]["concept"]
            tho_definition = tho_concept.get("definition", "")
            if normalize_prose(description) != normalize_prose(tho_definition):
                # Same words in the same order means only punctuation or
                # markup moved, and no reader learns anything different from
                # one than from the other. Reporting that as the two bodies
                # describing the domain differently sends a committee to
                # adjudicate a full stop: THO's `Confidentiality` differs from
                # the chapter's by nothing but `*Usage Note:*` emphasis and a
                # trailing period. `is_editorial` is the same test the THO
                # merge applies, so the two agree on what counts as a real
                # difference.
                kind = ("definition_differs_from_tho_editorially"
                        if is_editorial(description, tho_definition)
                        else "definition_differs_from_tho")
                detail = ("Chapter 2C and THO describe the same domain "
                          "differently. THO's definition was kept.")
                if kind.endswith("_editorially"):
                    detail = ("Chapter 2C and THO use the same words in the "
                              "same order; only punctuation or markup "
                              "differs. THO's definition was kept. Not a "
                              "disagreement about what the domain means.")
                record(kind, symbolic_name, detail,
                       chapter_value=description, tho_value=tho_definition,
                       tables=tables)
            continue

        near = [c for c in tho_by_normalized.get(normalize_for_match(symbolic_name), [])]
        if near:
            record("symbolic_name_near_match_in_tho", symbolic_name,
                   f"Treated as the existing THO concept {near[0]!r}; the Chapter 2C "
                   "spelling looks like a typo. No new concept was added.",
                   chapter_value=symbolic_name, tho_value=near[0], tables=tables)
            continue

        concept = {
            "code": symbolic_name,
            "display": symbolic_name,
            "property": [{"code": "source", "valueCode": "v2"}],
        }
        if description:
            concept["definition"] = description
        if examples:
            concept["definition"] = with_examples(
                concept.get("definition", ""), examples)
        additions.append(concept)
        record("added_from_chapter_2c", symbolic_name,
               "Declared in Chapter 2C, absent from THO. Added as a new concept.",
               chapter_value=description, tables=tables)

    resource.setdefault("concept", []).extend(additions)

    # THO v2-sourced domains that Chapter 2C does not declare. Not a defect --
    # THO covers more than one chapter's worth of history -- but worth seeing.
    chapter_names = set(chapter_domains)
    for code, info in sorted(tho_index.items()):
        sources = [p.get("valueCode") for p in info["concept"].get("property", [])
                   if p.get("code") == "source"]
        if "v2" in sources and code not in chapter_names:
            record("tho_v2_domain_absent_from_chapter_2c", code,
                   "THO marks this domain as v2-sourced but no Chapter 2C table "
                   "declares it. Retained unchanged.")

    # Things inherited from the THO resource that will matter when this is
    # published. Recorded rather than quietly patched -- editing content we did
    # not author is exactly the kind of silent change this project avoids.
    declared_properties = {p["code"] for p in resource.get("property", [])}
    used_properties = set()

    def collect_properties(concepts):
        for concept in concepts:
            for prop in concept.get("property", []):
                used_properties.add(prop["code"])
            collect_properties(concept.get("concept", []))

    collect_properties(resource.get("concept", []))
    for undeclared in sorted(used_properties - declared_properties):
        record("inherited_undeclared_property", undeclared,
               "A concept property used by THO's own content but not declared in "
               "its CodeSystem.property list. Left as-is; may draw a validator "
               "warning when published.")

    return resource, divergences, additions


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true",
                        help="Report what would be produced without writing files")
    args = parser.parse_args()

    tho_resource, tho_index = load_tho()
    chapter_domains = load_chapter_domains()
    resource, divergences, additions = build(tho_resource, tho_index, chapter_domains)

    def total(concepts):
        return sum(1 + total(c.get("concept", [])) for c in concepts)

    by_kind = defaultdict(int)
    for entry in divergences:
        by_kind[entry["kind"]] += 1

    print(f"THO concept domains in            : {total(tho_resource.get('concept', []))}")
    print(f"Chapter 2C distinct domains       : {len(chapter_domains)}")
    print(f"Added from Chapter 2C             : {len(additions)}")
    print(f"Concept domains out               : {total(resource.get('concept', []))}")
    print("\nDivergences to review:")
    for kind, count in sorted(by_kind.items(), key=lambda kv: -kv[1]):
        print(f"  {count:5d}  {kind}")

    if args.dry_run:
        print("\n(dry run — nothing written)")
        return 0

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    RESOURCE_PATH.write_text(json.dumps(resource, indent=2, ensure_ascii=False) + "\n")
    # No generated-at date. Nothing reads one, and a date stamp makes the
    # file differ across a day boundary when its content has not changed --
    # which is exactly the signal `--from` needs to be trustworthy: a clean
    # diff after a re-run should mean the step is reproducible.
    DIVERGENCES_PATH.write_text(json.dumps({
        "basedOn": {
            "package": "hl7.terminology.r5",
            "resource": "CodeSystem/conceptdomains",
            "version": tho_resource.get("version"),
        },
        "published": {
            "version": resource.get("version"),
        },
        "counts": dict(by_kind),
        "divergences": divergences,
    }, indent=2, ensure_ascii=False) + "\n")

    print(f"\nResource:    {RESOURCE_PATH}")
    print(f"Divergences: {DIVERGENCES_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
