#!/usr/bin/env python3
"""Copy the vocabulary IG's resources into a UTG checkout, for a UTG ticket.

The CodeSystems and ValueSets are generated here, in v2ig, by the build chain
(`build_vocab_ig.py`, whose `write_utg_xml` step writes UTG-style XML into
`v291-fhir/utg/`). This script puts them where UTG keeps them, in the user's
UTG checkout (by default `../UTG`, next to this repository), on whatever
branch is checked out there -- for the V2.9.1 alignment, UP-904.

Where each file goes
--------------------

UTG keeps resources by status and family, so a file's destination is decided
by where UTG already holds the same canonical URL, not by its name:

  * A retired resource goes to `retired/codeSystems/` or `retired/valueSets/`,
    where UTG keeps every retired resource. If UTG held it somewhere else
    (under `v2/`), that copy is removed, so the file moves.
  * Any other resource UTG already holds is overwritten in place.
  * A resource UTG does not hold yet goes to `v2/codeSystems/` or
    `v2/valueSets/`.

`conceptdomains` is generated as JSON and written as UTG-style XML to
`unified/codeSystems/conceptdomains.xml`, without `date` (UTG's source file
has none; the publisher stamps it).

`v2-tables` (THO's index of V2 tables, rewritten by `write_v2_tables.py`) is
copied as it is to `v2/v2-tables.xml`. Its manifest entries do not change.

`write_table_extensions.py` writes three more kinds of file, synced too:

  * The extension definitions (StructureDefinitions) go to UTG's
    `input/resources/`, beside THO's other extension definitions. No
    control manifest lists those.
  * The two vocabularies the extensions are bound to (`v2-table-type`,
    `v2-binding-realm`, a CodeSystem and a ValueSet each) are placed like
    any other resource. Being new, they go under `v2/`, and their manifest
    entries are appended at the end, since they are not tables.
  * The UTG-only retirements (0012's CodeSystem and ValueSet) move to
    `retired/`, like any other retired resource.

Control manifests
-----------------

  * A resource new to UTG is added to `v2-Rendering.xml`, `v2-Publishing.xml`
    and `allHL7-Rendering.xml`, in the order each file keeps (a resource
    that is not a table goes at the end of the two v2 manifests).
  * A resource that becomes retired is removed from those three and appended
    to `retired-Rendering.xml`.

What it does not do
-------------------

It never deletes a resource UTG holds that this IG does not write: THO
content is never dropped because Chapter 2C is silent about it. It does not
touch the history bundles, `utg.xml` or `Changes.xml`; the UTG curator
maintains those when publishing (project lead, 2026-12-04). It does not
commit, and nothing here talks to gitlab.hl7.org.

Usage:
    python3 tooling/scripts/sync_utg_branch.py            # write into ../UTG
    python3 tooling/scripts/sync_utg_branch.py --check    # report, change nothing
    python3 tooling/scripts/sync_utg_branch.py --utg /some/other/UTG
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from utg_xml import node_from_json, render_document  # noqa: E402
from write_utg_xml import DEFAULT_UTG_REPO  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = PROJECT_ROOT / "v291-fhir" / "utg"
CONCEPT_DOMAINS_JSON = PROJECT_ROOT / "v291-fhir" / "CodeSystem-conceptdomains.json"
V2_TABLES_XML = PROJECT_ROOT / "v291-fhir" / "v2-tables.xml"
WRITE_REPORT = PROJECT_ROOT / "v291-fhir" / "utg-write-report.json"
# Written by write_table_extensions.py: extension definitions and their two
# vocabularies, and the UTG-only retirements (0012).
EXTENSIONS_DIR = PROJECT_ROOT / "v291-fhir" / "extensions"
UTG_ONLY_DIR = PROJECT_ROOT / "v291-fhir" / "utg-only"
STRUCTURE_DEFINITIONS_TARGET = Path("input") / "resources"

SOURCE_OF_TRUTH = Path("input") / "sourceOfTruth"
CONCEPT_DOMAINS_TARGET = Path("unified") / "codeSystems" / "conceptdomains.xml"
V2_TABLES_TARGET = Path("v2") / "v2-tables.xml"
MANIFEST_DIR = Path("control-manifests")

# Folders under sourceOfTruth that hold no resources to match URLs against.
NOT_RESOURCES = ("history", "control-manifests", "release-tracking")

FOLDER_BY_TYPE = {"CodeSystem": "codeSystems", "ValueSet": "valueSets"}

# The manifests a live v2 resource is listed in, and the one for retired ones.
LIVE_MANIFESTS = ("v2-Rendering.xml", "v2-Publishing.xml",
                  "allHL7-Rendering.xml")
RETIRED_MANIFEST = "retired-Rendering.xml"

URL_RE = re.compile(r'<url value="([^"]+)"/>')
STATUS_RE = re.compile(r'<status value="([^"]+)"/>')
ROOT_RE = re.compile(r"<(CodeSystem|ValueSet) xmlns=")
ENTRY_RE = re.compile(r"[ \t]*<entry>\s*<item>\s*<reference value=\"([^\"]+)\"/>"
                      r".*?</entry>[ \t]*\n", re.S)


# --------------------------------------------------------------------------
# Reading
# --------------------------------------------------------------------------

def resource_facts(text):
    """Return ``(resource_type, url, status)`` read from one XML resource.

    The first `<url value=.../>` in a UTG resource is the canonical: it comes
    straight after `<id>`, before any element that could carry another one.
    """
    root = ROOT_RE.search(text)
    url = URL_RE.search(text)
    status = STATUS_RE.search(text)
    if not (root and url and status):
        raise ValueError("not a CodeSystem or ValueSet with url and status")
    return root.group(1), url.group(1), status.group(1)


def index_utg(source_of_truth):
    """Map each canonical URL UTG holds to its paths relative to sourceOfTruth.

    A list, because UTG holds a few URLs twice (for example
    `CodeSystem/operation-outcome`, under `fhir/` and `fhir/codeSystems/`).
    That only matters for a URL this IG writes; `plan_resources` refuses it.
    """
    index = {}
    for path in sorted(source_of_truth.rglob("*.xml")):
        relative = path.relative_to(source_of_truth)
        if relative.parts[0] in NOT_RESOURCES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        root = ROOT_RE.search(text[:2000])
        url = URL_RE.search(text[:4000])
        if not (root and url):
            continue
        index.setdefault(url.group(1), []).append(relative)
    return index


def table_numbers(report_path=WRITE_REPORT):
    """Map each generated file name to its v2 table number, from the report.

    Needed for files whose name carries no table number, such as
    `vs-gender-harmony-attributes.xml` (table 0820).
    """
    report = json.loads(report_path.read_text(encoding="utf-8"))
    numbers = {}
    for table in report["tables"]:
        for written in table.get("written", []):
            numbers[Path(written).name] = table["table"]
    return numbers


# --------------------------------------------------------------------------
# Planning
# --------------------------------------------------------------------------

def plan_resources(generated_dir, utg_index, numbers, paths=None):
    """Decide where each generated file goes.

    The files are every `*/*.xml` under *generated_dir*, or *paths* if given.

    Returns a list of dicts, one per file, with:
        source     the generated file
        target     destination relative to sourceOfTruth
        reference  `ResourceType/id`, as manifests write it
        table      the v2 table number
        previous   where UTG held it before, or None
        retired    whether the resource is retired
    """
    plans = []
    if paths is None:
        paths = sorted(generated_dir.glob("*/*.xml"))
    for path in paths:
        resource_type, url, status = resource_facts(
            path.read_text(encoding="utf-8"))
        held = utg_index.get(url, [])
        if len(held) > 1:
            raise ValueError(f"{url} is held more than once in UTG: "
                             f"{[str(p) for p in held]}")
        previous = held[0] if held else None
        retired = status == "retired"
        folder = FOLDER_BY_TYPE[resource_type]
        if retired:
            target = Path("retired") / folder / path.name
        elif previous is not None:
            if previous.parts[0] == "retired":
                raise ValueError(f"{url} is active here but retired in UTG "
                                 f"({previous}); un-retiring needs a ruling")
            target = previous
        else:
            target = Path("v2") / folder / path.name
        plans.append({
            "source": path,
            "target": target,
            "reference": f"{resource_type}/{url.rsplit('/', 1)[1]}",
            "table": numbers.get(path.name),
            "previous": previous,
            "retired": retired,
        })
    return plans


# --------------------------------------------------------------------------
# Manifests
# --------------------------------------------------------------------------

def entry_block(reference):
    """The manifest entry for *reference*, in the house shape."""
    resource_type = reference.split("/", 1)[0]
    return ("  <entry>\n"
            "    <item>\n"
            f"      <reference value=\"{reference}\"/>\n"
            f"      <type value=\"{resource_type}\"/>\n"
            "    </item>\n"
            "  </entry>\n")


def v2_order_key(reference, table):
    """Sort key for the v2 manifests: table number, then CodeSystem first."""
    resource_type = reference.split("/", 1)[0]
    return (table or "", 0 if resource_type == "CodeSystem" else 1)


def table_of_reference(reference):
    """The table number in a `ValueSet/v2-0001`-style reference, or None."""
    match = re.search(r"v2-(?:notAllCodes-)?(\d{4})$", reference)
    return match.group(1) if match else None


def insert_entry(text, reference, key_of, new_key):
    """Insert *reference*'s entry after the last entry whose key is smaller.

    `key_of(existing_reference)` gives an existing entry's key, or None to
    ignore that entry when choosing the position. If no entry qualifies, the
    new one goes after the last entry.
    """
    if f'<reference value="{reference}"/>' in text:
        return text
    insert_at = None
    for match in ENTRY_RE.finditer(text):
        key = key_of(match.group(1))
        if key is not None and key < new_key:
            insert_at = match.end()
    if insert_at is None:
        entries = list(ENTRY_RE.finditer(text))
        insert_at = entries[-1].end() if entries else text.rindex("</List>")
    return text[:insert_at] + entry_block(reference) + text[insert_at:]


def remove_entry(text, reference):
    """Remove *reference*'s entry, if present."""
    for match in ENTRY_RE.finditer(text):
        if match.group(1) == reference:
            return text[:match.start()] + text[match.end():]
    return text


def append_entry(text, reference):
    """Append *reference*'s entry just before `</List>`, if not present."""
    if f'<reference value="{reference}"/>' in text:
        return text
    end = text.rindex("</List>")
    return text[:end] + entry_block(reference) + text[end:]


def update_manifests(manifests, plans):
    """Apply the manifest changes for *plans* to *manifests* (name -> text).

    Returns the updated dict and a list of human-readable changes.
    """
    manifests = dict(manifests)
    changes = []
    for plan in plans:
        reference = plan["reference"]
        newly_retired = plan["retired"] and (
            plan["previous"] is None or plan["previous"].parts[0] != "retired")
        is_new = plan["previous"] is None and not plan["retired"]
        if is_new:
            for name in LIVE_MANIFESTS:
                before = manifests[name]
                if name.startswith("allHL7"):
                    prefix = reference.split("/", 1)[0] + "/v2-"

                    def key_of(existing, prefix=prefix):
                        return existing if existing.startswith(prefix) else None
                    manifests[name] = insert_entry(before, reference, key_of,
                                                   reference)
                elif plan["table"] is None:
                    # A resource that is not a table (the vocabularies the
                    # table-metadata extensions use) goes at the end.
                    manifests[name] = append_entry(before, reference)
                else:
                    def key_of(existing):
                        # Entries whose table cannot be read from the name
                        # (gender-harmony-attributes) are skipped when
                        # choosing a position, rather than sorting first.
                        if existing == "CodeSystem/v2-tables":
                            return ("", -1)
                        table = table_of_reference(existing)
                        if table is None:
                            return None
                        return v2_order_key(existing, table)
                    manifests[name] = insert_entry(
                        before, reference, key_of,
                        v2_order_key(reference, plan["table"]))
                if manifests[name] != before:
                    changes.append(f"{name}: added {reference}")
        if newly_retired:
            for name in LIVE_MANIFESTS:
                before = manifests[name]
                manifests[name] = remove_entry(before, reference)
                if manifests[name] != before:
                    changes.append(f"{name}: removed {reference}")
            before = manifests[RETIRED_MANIFEST]
            manifests[RETIRED_MANIFEST] = append_entry(before, reference)
            if manifests[RETIRED_MANIFEST] != before:
                changes.append(f"{RETIRED_MANIFEST}: added {reference}")
    return manifests, changes


# --------------------------------------------------------------------------
# Writing
# --------------------------------------------------------------------------

def concept_domains_xml(json_path=CONCEPT_DOMAINS_JSON):
    """The conceptdomains CodeSystem as UTG-style XML, without `date`."""
    resource = json.loads(json_path.read_text(encoding="utf-8"))
    resource.pop("date", None)
    return render_document(node_from_json(resource["resourceType"], resource))


def extra_resource_paths(extensions_dir=EXTENSIONS_DIR,
                         utg_only_dir=UTG_ONLY_DIR):
    """The CodeSystems and ValueSets synced besides the IG's own corpus.

    These are the two vocabularies the table-metadata extensions are bound
    to, and the UTG-only retirements of tables outside Chapter 2C (0012). They are placed exactly
    like the corpus: overwritten where UTG holds them, else under `v2/`.
    """
    paths = []
    for directory in (extensions_dir, utg_only_dir):
        for folder in ("codeSystems", "valueSets"):
            paths.extend(sorted(Path(directory).glob(f"{folder}/*.xml")))
    return paths


def sync(utg_root, check=False, generated_dir=GENERATED_DIR,
         report_path=WRITE_REPORT, concept_domains=CONCEPT_DOMAINS_JSON,
         v2_tables=V2_TABLES_XML, extensions_dir=EXTENSIONS_DIR,
         utg_only_dir=UTG_ONLY_DIR):
    """Plan and (unless *check*) apply the sync. Returns a summary dict."""
    source_of_truth = Path(utg_root) / SOURCE_OF_TRUTH
    if not source_of_truth.is_dir():
        raise FileNotFoundError(f"{source_of_truth} is not a UTG checkout")

    utg_index = index_utg(source_of_truth)
    numbers = table_numbers(report_path)
    plans = plan_resources(generated_dir, utg_index, numbers)
    plans += plan_resources(None, utg_index, numbers,
                            paths=extra_resource_paths(extensions_dir,
                                                       utg_only_dir))
    manifest_dir = source_of_truth / MANIFEST_DIR
    manifests = {name: (manifest_dir / name).read_text(encoding="utf-8")
                 for name in LIVE_MANIFESTS + (RETIRED_MANIFEST,)}
    new_manifests, manifest_changes = update_manifests(manifests, plans)

    summary = {"overwritten": [], "unchanged": [], "added": [], "moved": [],
               "manifests": manifest_changes}
    writes = {}
    for plan in plans:
        document = plan["source"].read_text(encoding="utf-8")
        target = source_of_truth / plan["target"]
        if plan["previous"] is None:
            summary["added"].append(str(plan["target"]))
        elif plan["previous"] != plan["target"]:
            summary["moved"].append(f"{plan['previous']} -> {plan['target']}")
        elif target.read_text(encoding="utf-8") == document:
            summary["unchanged"].append(str(plan["target"]))
            continue
        else:
            summary["overwritten"].append(str(plan["target"]))
        writes[target] = document

    concept_target = source_of_truth / CONCEPT_DOMAINS_TARGET
    concept_document = concept_domains_xml(concept_domains)
    if concept_target.read_text(encoding="utf-8") != concept_document:
        writes[concept_target] = concept_document
        summary["overwritten"].append(str(CONCEPT_DOMAINS_TARGET))

    v2_tables_target = source_of_truth / V2_TABLES_TARGET
    v2_tables_document = Path(v2_tables).read_text(encoding="utf-8")
    if v2_tables_target.read_text(encoding="utf-8") != v2_tables_document:
        writes[v2_tables_target] = v2_tables_document
        summary["overwritten"].append(str(V2_TABLES_TARGET))

    # Extension definitions live outside sourceOfTruth, in input/resources/,
    # with THO's other StructureDefinitions. No manifest lists them.
    for path in sorted(Path(extensions_dir).glob("structureDefinitions/*.xml")):
        relative = STRUCTURE_DEFINITIONS_TARGET / path.name
        target = Path(utg_root) / relative
        document = path.read_text(encoding="utf-8")
        if not target.exists():
            summary["added"].append(str(relative))
        elif target.read_text(encoding="utf-8") == document:
            summary["unchanged"].append(str(relative))
            continue
        else:
            summary["overwritten"].append(str(relative))
        writes[target] = document

    if not check:
        for target, document in writes.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(document, encoding="utf-8")
        for plan in plans:
            previous = plan["previous"]
            if previous is not None and previous != plan["target"]:
                (source_of_truth / previous).unlink()
        for name, text in new_manifests.items():
            if text != manifests[name]:
                (manifest_dir / name).write_text(text, encoding="utf-8")
    return summary


def main():
    """Command-line entry point."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--utg", default=str(DEFAULT_UTG_REPO),
                        help="UTG checkout to write into (default: ../UTG)")
    parser.add_argument("--check", action="store_true",
                        help="report what would change, change nothing")
    args = parser.parse_args()

    summary = sync(args.utg, check=args.check)
    verb = "Would change" if args.check else "Changed"
    print(f"{verb} in {args.utg}:")
    for key in ("overwritten", "added", "moved", "unchanged"):
        print(f"  {key:12} {len(summary[key])}")
    for line in summary["added"] + summary["moved"]:
        print(f"    {line}")
    print(f"  manifests    {len(summary['manifests'])} entry changes")
    for line in summary["manifests"]:
        print(f"    {line}")
    if not args.check:
        print("Review with `git status` in the UTG checkout, and commit there.")


if __name__ == "__main__":
    main()
