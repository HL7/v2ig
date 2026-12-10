"""Tests for the future Jira ticket records (future_jira_tickets.py)."""

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import future_jira_tickets as jira  # noqa: E402
import render_future_jira_tickets as render  # noqa: E402
import tho_merge  # noqa: E402
import vocabulary_escalations  # noqa: E402


def test_ids_are_unique_and_numbered():
    ids = [ticket["id"] for ticket in jira.TICKETS]
    assert len(ids) == len(set(ids)), "a ticket id was reused"
    assert all(re.fullmatch(r"J\d+", i) for i in ids)


def test_every_ticket_has_what_the_jira_api_needs():
    for ticket in jira.TICKETS:
        assert ticket["summary"].strip(), ticket["id"]
        assert len(ticket["summary"]) <= 255, ticket["id"]
        assert ticket["description"].strip(), ticket["id"]
        assert ticket["status"] in jira.STATUSES, ticket["id"]


def test_a_jira_key_means_the_ticket_was_filed():
    for ticket in jira.TICKETS:
        if ticket["jira_key"]:
            assert ticket["status"] in ("filed", "done"), ticket["id"]
            assert re.fullmatch(r"[A-Z]+-\d+", ticket["jira_key"])
        elif ticket["status"] != "to file":
            assert ticket["condition"], (
                f"{ticket['id']} is {ticket['status']} with no Jira key and "
                f"no note saying why")


def test_register_items_exist():
    registered = {item["id"] for item in vocabulary_escalations.ESCALATIONS}
    missing = {t["id"]: t["register_item"] for t in jira.TICKETS
               if t["register_item"] and t["register_item"] not in registered}
    assert not missing, missing


def test_tables_are_table_numbers_and_cover_the_codes():
    for ticket in jira.TICKETS:
        assert all(re.fullmatch(r"\d{4}", t) for t in ticket["tables"])
        for table, _code in ticket["codes"]:
            assert table in ticket["tables"], ticket["id"]


def test_every_code_exists_in_tho():
    snapshot = tho_merge.ThoSnapshot()
    if not snapshot.available:
        pytest.skip("no THO snapshot on disk")
    missing = []
    for ticket in jira.TICKETS:
        for table, code in ticket["codes"]:
            resource = snapshot.code_system(table) or {}
            if code not in {c.get("code") for c in resource.get("concept") or []}:
                missing.append((ticket["id"], table, code))
    assert not missing, missing


def test_payloads_say_what_is_still_unknown():
    payload = jira.jira_payload(jira.TICKETS[0])
    assert payload["fields"]["project"]["key"] == jira.JIRA_PROJECT
    if jira.JIRA_ISSUE_TYPE is None:
        assert "issuetype" in payload["missing"]


def test_the_markdown_table_is_up_to_date():
    """The table is generated; a hand edit, or a ticket edit without a
    re-render, shows up here."""
    text = render.MARKDOWN.read_text(encoding="utf-8")
    start = text.index(render.BEGIN)
    end = text.index(render.END) + len(render.END)
    assert text[start:end] == "\n".join(render.markdown_table()), (
        "run tooling/scripts/render_future_jira_tickets.py")


def test_the_ig_page_is_up_to_date():
    """The IG page is generated too; re-render after editing a ticket."""
    assert render.IG_PAGE.read_text(encoding="utf-8") == \
        render.page_markdown(), (
        "run tooling/scripts/render_future_jira_tickets.py")


def test_the_ig_page_has_a_section_per_item():
    page = render.page_markdown()
    for ticket in jira.TICKETS:
        assert f"### {ticket['id']}: " in page
