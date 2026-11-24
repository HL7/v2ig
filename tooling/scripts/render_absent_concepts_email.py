#!/usr/bin/env python3
"""Render the V2 Management email attachment on codes absent from Chapter 2C.

What this is for
----------------

THO carries codes in nine v2 code systems that Chapter 2C (V2.9.1) does not
list at all, each flagged `v2-table-deprecated` 2.9. The project lead is
asking V2 Management, by email, whether those codes really should be missing
and, if so, whether they are retired and inactive in THO. This script writes
the HTML file that goes with that email. See the register item
`esc-concepts-absent-from-chapter`.

Where the numbers come from
---------------------------

* The codes, displays and THO statuses come from the local THO snapshot
  (`tho-r5/`).
* What Chapter 2C lists comes from the extracted corpus
  (`v291-extracted/vocabulary/NNNN.json`).
* The interim status this guide publishes comes from
  `write_utg_xml.RULED_CONCEPT_STATUSES`, so the attachment cannot say
  something different from what the build does.

Usage:
    python3 tooling/scripts/render_absent_concepts_email.py
"""

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import write_utg_xml  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
THO_DIR = PROJECT_ROOT / "tho-r5"
CORPUS_DIR = PROJECT_ROOT / "v291-extracted" / "vocabulary"
OUTPUT = (PROJECT_ROOT / "v291-extracted"
          / "absent-concepts-v2mgmt-2026-11-24.html")

TABLES = ["0065", "0066", "0074", "0076", "0131", "0175", "0191", "0211",
          "0223"]

# Notes the project lead asked to have called out, per table. Authored text,
# so it carries markup and is not escaped.
TABLE_NOTES = {
    "0175": "<b>OM1-OM6</b> is a range written as a code. It should be made "
            "inactive, and that will be done by a separate Jira ticket, so "
            "its status is not changed here.",
    "0191": "<b>Should this whole code system and its value set be "
            "retired?</b> THO's own description says the table was used in "
            "v2.5.1 and earlier, and was replaced by the IANA media types "
            "after V2.6 (table 0834, value set hl7VS-mimeTypes).",
    "0223": "<b>D</b> <i>Spouse dependent</i> duplicates <b>S</b> <i>Spouse "
            "Dependent</i>, which Chapter 2C lists; only the capitalisation "
            "differs. Deprecation may still be enough, though the case for "
            "retiring D is a little stronger than for the other codes here.",
}


def load_json(path):
    """Read a JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def property_value(concept, code):
    """The value of one concept property, or None."""
    for prop in concept.get("property") or []:
        if prop.get("code") == code:
            for key, value in prop.items():
                if key.startswith("value"):
                    return value
    return None


def interim_status(table, code, tho_status):
    """What this guide publishes for the code while the question is out."""
    ruling = write_utg_xml.RULED_CONCEPT_STATUSES.get((table, code))
    if ruling is None:
        return f"{tho_status} (unchanged)"
    if ruling.inactive:
        return f"{ruling.status}, inactive"
    return f"{ruling.status} (still active)"


def table_section(table):
    """The HTML for one table: the absent codes and what Chapter 2C lists."""
    tho = load_json(THO_DIR / f"CodeSystem-v2-{table}.json")
    chapter = load_json(CORPUS_DIR / f"{table}.json")
    listed = [(e.get("value") or "", e.get("displayName") or "")
              for e in chapter.get("codedContent") or []]
    listed_codes = {code for code, _display in listed}

    rows = []
    for concept in tho.get("concept") or []:
        code = concept.get("code")
        if code in listed_codes:
            continue
        if property_value(concept, "v2-table-deprecated") is None:
            continue
        tho_status = property_value(concept, "status") or "active"
        rows.append(
            "<tr>"
            f"<td><code>{html.escape(code)}</code></td>"
            f"<td>{html.escape(concept.get('display') or '')}</td>"
            f"<td>{html.escape(tho_status)}</td>"
            f"<td>{html.escape(interim_status(table, code, tho_status))}</td>"
            "</tr>")

    title = html.escape(tho.get("title") or tho.get("name") or "")
    note = TABLE_NOTES.get(table)
    note_html = f'<p class="note">{note}</p>' if note else ""
    listed_html = "".join(
        f"<li><code>{html.escape(code)}</code> {html.escape(display)}</li>"
        for code, display in listed)
    return (
        f'<section id="t{table}">'
        f"<h2>Table {table} <span class=\"sub\">{title}</span></h2>"
        f"{note_html}"
        '<div class="wrap"><table>'
        "<tr><th>Code</th><th>Display (THO)</th><th>THO status today</th>"
        "<th>Interim status in this guide</th></tr>"
        f"{''.join(rows)}</table></div>"
        f"<details><summary>The {len(listed)} codes Chapter 2C does list "
        f"for table {table}</summary><ul>{listed_html}</ul></details>"
        "</section>")


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Codes Missing From 2C</title>
<style>
:root{{--bg:#fff;--fg:#1f2328;--muted:#59636e;--line:#d1d9e0;--card:#f6f8fa;
--acc:#0969da;--note:#fff8c5}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{
--bg:#0d1117;--fg:#e6edf3;--muted:#9198a1;--line:#3d444d;--card:#151b23;
--acc:#58a6ff;--note:#3b2e00}}}}
:root[data-theme="dark"]{{--bg:#0d1117;--fg:#e6edf3;--muted:#9198a1;
--line:#3d444d;--card:#151b23;--acc:#58a6ff;--note:#3b2e00}}
body{{background:var(--bg);color:var(--fg);margin:0;
font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}}
main{{max-width:960px;margin:0 auto;padding:24px 16px 64px}}
a{{color:var(--acc)}}
h1{{font-size:1.5rem;margin:0 0 8px}}
h2{{font-size:1.1rem;margin:32px 0 8px;border-bottom:2px solid var(--line);
padding-bottom:4px}}
.sub{{color:var(--muted);font-weight:normal}}
.box{{background:var(--card);border:1px solid var(--line);border-radius:6px;
padding:10px 14px}}
.note{{background:var(--note);border-radius:6px;padding:8px 12px}}
.wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:.92rem}}
td,th{{text-align:left;vertical-align:top;padding:4px 8px;
border-bottom:1px solid var(--line)}}
code{{font-family:ui-monospace,Menlo,monospace;font-size:.9em}}
details{{margin-top:8px;font-size:.9rem}}
summary{{cursor:pointer;color:var(--acc)}}
ul{{columns:2;column-gap:24px}}
@media (max-width:600px){{ul{{columns:1}}}}
</style>
</head>
<body>
<main>
<h1>Codes in THO that Chapter 2C does not list</h1>
<p class="sub">For V2 Management. Prepared {date} for the V2.9.1 vocabulary
load into HL7 Terminology (THO).</p>

<div class="box">
<p><b>The question.</b> THO carries the codes below in nine v2 code systems.
Chapter 2C of V2.9.1 does not list them at all, and THO flags each one as
deprecated in V2.9 (<code>v2-table-deprecated</code> = 2.9). For each code:</p>
<ol>
<li>Should it really be missing from Chapter 2C?</li>
<li>If so, is it <b>retired</b> (and marked inactive) in THO, or should it
stay <b>deprecated</b>?</li>
</ol>
<p>Leaving these codes deprecated in THO is the easy path. Retiring them is
not hard either, and is a viable option.</p>
<p><b>What the guide publishes meanwhile.</b> Until we hear back:</p>
<ul style="columns:1">
<li>where THO says <b>active</b>, the guide publishes <b>deprecated</b>
(deprecated codes remain active and valid);</li>
<li>where THO already says <b>deprecated</b>, the guide publishes
<b>retired</b>, marked inactive.</li>
</ul>
<p>The last column of each table shows that interim status.</p>
</div>

<p>Tables: {toc}</p>

{sections}
</main>
</body>
</html>
"""


def main():
    """Write the attachment and say where it went."""
    toc = ", ".join(f'<a href="#t{t}">{t}</a>' for t in TABLES)
    sections = "\n".join(table_section(t) for t in TABLES)
    OUTPUT.write_text(PAGE.format(date="2026-11-24", toc=toc,
                                  sections=sections), encoding="utf-8")
    print(f"wrote {OUTPUT.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
