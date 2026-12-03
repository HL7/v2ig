#!/usr/bin/env python3
"""Human-friendly titles for the vocabulary IG's CodeSystems and ValueSets.

`title` is meant to be read by people, so this IG gives every resource a
title with proper capitalization and spacing, whatever Chapter 2C or THO
says (project lead, 2026-12-02/03). The review that settled the rules and
every individual choice is `docs/review_titles.md`, with the decisions in
`docs/review_titles_decisions.md`.

Only `title` is affected. `name` is never changed here: tooling such as FSH
can reference a resource by name, so changing it can break things.

How a title is worked out (`resource_title`):

1. Resources in LEFT_ALONE keep whatever title they have.
2. An entry in TITLE_OVERRIDES wins outright.
3. Otherwise the title is the Chapter 2C table name, title-cased
   (`title_case`), with its trailing "Code"/"Codes" replaced by the ending
   the resource's current title has -- unless the table is in
   PLURAL_CODES_TABLES (always "Codes") or NO_CODE_TABLES (no ending).
   The table name is used for the wording because it keeps the punctuation
   the symbolic names lost: "Yes/No Indicator", "Patient's Relationship to
   Insured", "Re-Admission Indicator".
4. Resources in V2_SUFFIX get " (v2)" appended, because their title would
   otherwise match a v3 (or other non-v2) resource of the same type in THO.

A code system and a value set may share a title; only two resources of the
same type sharing one is treated as a problem.
"""

import re

REGISTER_ITEM = "esc-human-friendly-titles"
REASON = ("Human-friendly title: proper capitalization and spacing, no "
          "hl7VS- prefix (project lead, 2026-12-03; docs/review_titles.md).")

# Lowercase in a title unless they are its first word.
SMALL_WORDS = {"of", "to", "and", "or", "for", "in", "on", "at", "by", "the",
               "a", "an", "with", "per", "from", "as"}

# Written this way wherever they appear as a whole word.
ACRONYMS = {
    "apc": "APC", "bp": "BP", "ccl": "CCL", "cms": "CMS", "cp": "CP",
    "cpt": "CPT", "cwe": "CWE", "dicom": "DICOM", "drg": "DRG",
    "fhir": "FHIR", "hcpcs": "HCPCS", "hl7": "HL7", "iana": "IANA",
    "icd": "ICD", "id": "ID", "ip": "IP", "iso": "ISO", "loinc": "LOINC",
    "mfn": "MFN", "mime": "MIME", "ndc": "NDC", "obr": "OBR", "oce": "OCE",
    "oid": "OID", "pca": "PCA", "poa": "POA", "rx": "Rx", "snomed": "SNOMED",
    "tq": "TQ", "ub": "UB", "uom": "UOM", "uri": "URI", "url": "URL",
    "us": "US",
}

CODE_SYSTEM = "CodeSystem"
VALUE_SET = "ValueSet"
BOTH = "*"

# Left exactly as they are. 0657 is to be retired (Jira J29); 0719 is a
# retired value set superseded by a v3 one, republished only for its note.
LEFT_ALONE = {
    ("0657", CODE_SYSTEM), ("0657", VALUE_SET),
    ("0719", VALUE_SET),
}

# Section 4 of the review: titles that end in plural "Codes" ...
PLURAL_CODES_TABLES = {
    "0008", "0130", "0177", "0339", "0350", "0433", "0458", "0460", "0467",
    "0468", "0540", "0553",
}

# ... and titles with no "Code"/"Codes" ending.
NO_CODE_TABLES = {
    "0175", "0180", "0201", "0214", "0216", "0217", "0270", "0398", "0417",
    "0421", "0423", "0424", "0426", "0427", "0428", "0429", "0432", "0434",
    "0435", "0436", "0445", "0457", "0459", "0466", "0469", "0470", "0504",
    "0564", "0565", "0570", "0615", "0921", "0922",
}

# Individual titles, keyed by (table, resource type); BOTH means the code
# system and the value set. From sections 2 and 3 of the review.
TITLE_OVERRIDES = {
    ("0006", BOTH): "Religion",
    ("0085", BOTH): "Observation Result Status Codes Interpretation",
    ("0100", BOTH): "Invocation Event",
    ("0104", BOTH): "Version ID for HL7 v2",
    ("0123", BOTH): "Observation Result Status",
    ("0127", BOTH): "Allergy Type",
    ("0131", BOTH): "Contact Role",
    ("0148", BOTH): "Money or Percentage Indicator",
    ("0150", CODE_SYSTEM): "Certification Patient Type",
    ("0150", VALUE_SET): "Precertification Patient Type",
    ("0159", BOTH): "Diet Code Specification Type",
    ("0163", BOTH): "Body Site",
    ("0178", BOTH): "File-Level Event",
    ("0181", BOTH): "MFN Record-Level Error Return",
    ("0185", BOTH): "Preferred Method of Contact",
    ("0191", BOTH): "Type of Referenced Data",
    ("0200", BOTH): "Name Type",
    ("0206", BOTH): "Segment Action Code",
    ("0215", BOTH): "Publicity Level",
    ("0223", BOTH): "Living Dependency",
    ("0227", VALUE_SET): "Manufacturers of Vaccines (MVX)",
    ("0242", BOTH): "Primary Observer's Qualification",
    ("0247", BOTH): "Status of Evaluation",
    ("0270", BOTH): "Document Type",
    ("0272", BOTH): "Document Confidentiality Status",
    ("0292", VALUE_SET): "Vaccines Administered (CVX)",
    ("0298", BOTH): "CP Range Type",
    ("0324", BOTH): "Location Characteristic",
    ("0325", BOTH): "Location Relationship",
    ("0332", BOTH): "Network Source Type",
    ("0334", BOTH): "Disabled Person Indicator",
    ("0376", BOTH): "Special Handling Considerations",
    ("0377", BOTH): "Other Environmental Factors",
    ("0415", BOTH): "DRG Transfer Type",
    ("0422", BOTH): "Triage Category",
    ("0425", BOTH): "Newborn Type",
    ("0430", BOTH): "Mode of Arrival",
    ("0431", BOTH): "Recreational Drug Use",
    ("0437", BOTH): "Allergy Alert Device",
    ("0442", BOTH): "Location Service Type",
    ("0468", BOTH): "Payment Adjustment Codes",
    ("0489", BOTH): "Specimen Risk",
    ("0517", BOTH): "Inform Person Codes",
    ("0534", BOTH): "Notify Clergy",
    ("0535", BOTH): "Signature Type",
    ("0618", BOTH): "Address Protection Codes",
    ("0682", BOTH): "Sterilization Device Status",
    ("0739", BOTH): "DRG Status Patient",
    ("0755", BOTH): "DRG Status Weight at Birth",
    ("0757", BOTH): "DRG Status Respiration Minutes",
    ("0759", BOTH): "DRG Status Admission",
    ("0820", VALUE_SET): "Gender Harmony Concepts",
    ("0895", BOTH): "Present on Admission (POA) Indicator",
    ("0906", BOTH): "Act Priority",
    ("0916", BOTH): "Relevant Clinical Information",
    ("0936", BOTH): "Observation Type",
    ("0937", BOTH): "Observation Subtype",
    ("0938", BOTH): "Collection Event/Process Step Limit",
    ("0939", BOTH): "Communication Location for OMC",
    ("0940", BOTH): "Limitation Type",
    ("0942", BOTH): "Equipment State Indicator",
    ("0948", BOTH): "Relationship Type",
    ("0952", VALUE_SET): "Confidentiality Classification",
    ("0955", VALUE_SET): "Industry (CDC Census 2010)",
    ("0958", VALUE_SET): "Occupation (CDC Census 2010)",
    ("0961", VALUE_SET): "Device Type",
    ("0962", VALUE_SET): "Device Status",
}

# Titles that would match a v3 (or other non-v2) resource of the same type in
# THO, ignoring case, spaces and punctuation. Section 2 of the review.
V2_SUFFIX = {
    ("0002", CODE_SYSTEM), ("0002", VALUE_SET),
    ("0091", CODE_SYSTEM), ("0091", VALUE_SET),
    ("0103", CODE_SYSTEM), ("0103", VALUE_SET),
    ("0162", CODE_SYSTEM), ("0162", VALUE_SET),
    ("0179", CODE_SYSTEM), ("0179", VALUE_SET),
    ("0207", CODE_SYSTEM), ("0207", VALUE_SET),
    ("0209", CODE_SYSTEM), ("0209", VALUE_SET),
    ("0220", CODE_SYSTEM), ("0220", VALUE_SET),
    ("0366", CODE_SYSTEM), ("0366", VALUE_SET),
    ("0369", VALUE_SET),
    ("0394", CODE_SYSTEM), ("0394", VALUE_SET),
    ("0395", CODE_SYSTEM), ("0395", VALUE_SET),
    ("0397", CODE_SYSTEM), ("0397", VALUE_SET),
    ("0487", CODE_SYSTEM),
    ("0520", CODE_SYSTEM), ("0520", VALUE_SET),
    ("0906", CODE_SYSTEM), ("0906", VALUE_SET),
    ("0907", CODE_SYSTEM), ("0907", VALUE_SET),
    ("0936", VALUE_SET),
    ("0959", VALUE_SET),
}


def title_case(words):
    """Join *words* into a title: capitalized, acronyms upper, small words lower."""
    result = []
    for position, word in enumerate(words):
        lower = word.lower()
        if lower in ACRONYMS:
            result.append(ACRONYMS[lower])
        elif word.isupper() and len(word) > 1:
            result.append(word)
        elif position > 0 and lower in SMALL_WORDS:
            result.append(lower)
        else:
            # Capitalize each part of a hyphenated word: "Re-Admission".
            result.append("-".join(part[:1].upper() + part[1:]
                                   for part in word.split("-")))
    return " ".join(result).replace(" / ", "/")


def table_name_words(table_name):
    """Split a Chapter 2C table name into words, keeping '/' as its own word."""
    return re.findall(r"[A-Za-z0-9']+(?:-[A-Za-z0-9']+)*|/", table_name or "")


def code_ending(title):
    """The 'Code'/'Codes' ending of a current (symbolic) title: ' Code', ' Codes' or ''."""
    title = re.sub(r"^hl7VS-", "", title or "")
    if title.endswith("Codes"):
        return " Codes"
    if title.endswith("Code"):
        return " Code"
    return ""


def default_title(table, table_name, current_title):
    """Step 3 of the module docstring: the title built from the table name."""
    base = title_case(table_name_words(table_name))
    base = re.sub(r"\s+Codes?$", "", base, flags=re.IGNORECASE)
    if table in PLURAL_CODES_TABLES:
        return base + " Codes"
    if table in NO_CODE_TABLES:
        return base
    return base + code_ending(current_title)


def resource_title(table, resource_type, table_name, current_title):
    """The human-friendly title for one resource, or None to leave it alone.

    Args:
        table: The v2 table number, e.g. "0008".
        resource_type: "CodeSystem" or "ValueSet".
        table_name: Chapter 2C's name for the table.
        current_title: The title the resource would otherwise carry.
    """
    if (table, resource_type) in LEFT_ALONE:
        return None
    title = (TITLE_OVERRIDES.get((table, resource_type))
             or TITLE_OVERRIDES.get((table, BOTH)))
    if title is None:
        if not table_name:
            return None
        title = default_title(table, table_name, current_title)
    if (table, resource_type) in V2_SUFFIX:
        title += " (v2)"
    return title
