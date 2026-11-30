#!/usr/bin/env python3
"""Render the future Jira ticket list from `future_jira_tickets.py`.

Writes two things:

* the markdown table in `v291-extracted/vocabulary-future-corrections.md`,
  replacing whatever is between the BEGIN and END markers, and
* `v291-extracted/future-jira-tickets.json`, the Jira create-issue payloads
  for every ticket whose status is "to file".

Usage:
    python3 tooling/scripts/render_future_jira_tickets.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import future_jira_tickets  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MARKDOWN = PROJECT_ROOT / "v291-extracted" / "vocabulary-future-corrections.md"
PAYLOADS = PROJECT_ROOT / "v291-extracted" / "future-jira-tickets.json"

BEGIN = "<!-- BEGIN future-jira-tickets (generated; edit future_jira_tickets.py) -->"
END = "<!-- END future-jira-tickets -->"


def cell(text):
    """Make text safe inside a markdown table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ")


def status_text(ticket):
    """The status column: status, Jira link once filed, and any condition."""
    text = ticket["status"]
    if ticket["jira_key"]:
        key = ticket["jira_key"]
        text += f": [{key}](https://jira.hl7.org/browse/{key})"
    if ticket["condition"]:
        text += f" ({ticket['condition']})"
    return text


def markdown_table():
    """The ticket table as markdown lines, markers included."""
    lines = [BEGIN, "",
             "| # | Ticket | Status | Source |",
             "|---|---|---|---|"]
    for ticket in future_jira_tickets.TICKETS:
        source = ticket["source"]
        if ticket["register_item"]:
            source = f"{ticket['register_item']}, {source}"
        lines.append(
            f"| {ticket['id']} | **{cell(ticket['summary'])}.** "
            f"{cell(ticket['description'])} | {cell(status_text(ticket))} | "
            f"{cell(source)} |")
    lines += ["", END]
    return lines


def replace_between_markers(text, new_block):
    """Swap the generated block into the document."""
    start = text.index(BEGIN)
    end = text.index(END) + len(END)
    return text[:start] + new_block + text[end:]


def main():
    """Write the markdown table and the payload file."""
    block = "\n".join(markdown_table())
    text = MARKDOWN.read_text(encoding="utf-8")
    MARKDOWN.write_text(replace_between_markers(text, block), encoding="utf-8")

    payloads = [future_jira_tickets.jira_payload(ticket)
                for ticket in future_jira_tickets.TICKETS
                if ticket["status"] == "to file"]
    PAYLOADS.write_text(json.dumps(payloads, indent=2, ensure_ascii=False)
                        + "\n", encoding="utf-8")
    print(f"wrote {MARKDOWN.relative_to(PROJECT_ROOT)} "
          f"({len(future_jira_tickets.TICKETS)} tickets) and "
          f"{PAYLOADS.relative_to(PROJECT_ROOT)} ({len(payloads)} to file)")


if __name__ == "__main__":
    main()
