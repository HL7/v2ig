"""Tests for the sync from v2ig into the standalone vocabulary IG repository."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sync_vocab_ig_repo as sync_module  # noqa: E402


def make_source(root: Path) -> Path:
    """Build a minimal staged input tree and return its path."""
    source = root / "input"
    (source / "pagecontent").mkdir(parents=True)
    (source / "vocabulary.xml").write_text("<ImplementationGuide/>")
    (source / "pagecontent" / "index.md").write_text("index")
    for name in sync_module.REQUIRED_RESOURCE_DIRS:
        directory = source / "resources" / name
        directory.mkdir(parents=True)
        (directory / f"{name}.xml").write_text(name)
    return source


def test_sync_copies_input_and_writes_ig_ini(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "target"
    target.mkdir()

    sync_module.sync(source, target, check_only=False)

    assert (target / "input" / "vocabulary.xml").read_text() == "<ImplementationGuide/>"
    assert (target / "input" / "resources" / "valueSets" / "valueSets.xml").exists()
    assert (target / "ig.ini").read_text() == sync_module.TARGET_IG_INI


def test_a_file_deleted_upstream_does_not_survive(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "target"
    stale = target / "input" / "resources" / "valueSets" / "gone.xml"
    stale.parent.mkdir(parents=True)
    stale.write_text("old")

    differences = sync_module.sync(source, target, check_only=False)

    assert not stale.exists()
    assert Path("resources/valueSets/gone.xml") in differences["removed"]


def test_files_outside_ig_ini_and_input_are_left_alone(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "target"
    (target / ".git").mkdir(parents=True)
    (target / ".git" / "HEAD").write_text("ref")
    (target / "README.md").write_text("mine")

    sync_module.sync(source, target, check_only=False)

    assert (target / ".git" / "HEAD").read_text() == "ref"
    assert (target / "README.md").read_text() == "mine"


def test_check_only_changes_nothing(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "target"
    target.mkdir()

    differences = sync_module.sync(source, target, check_only=True)

    assert not (target / "input").exists()
    assert not (target / "ig.ini").exists()
    assert differences["ig_ini_changed"]
    assert len(differences["added"]) == 5


def test_changed_files_are_reported(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "target"
    target.mkdir()
    sync_module.sync(source, target, check_only=False)
    (source / "pagecontent" / "index.md").write_text("new index")

    differences = sync_module.sync(source, target, check_only=True)

    assert differences["changed"] == [Path("pagecontent/index.md")]
    assert not differences["ig_ini_changed"]


def test_an_unstaged_source_is_refused(tmp_path):
    source = make_source(tmp_path / "src")
    for path in (source / "resources" / "valueSets").iterdir():
        path.unlink()

    problems = sync_module.check_source(source)

    assert any("valueSets" in problem for problem in problems)


def test_the_target_ig_ini_matches_the_source_guide_and_template():
    """The ig.ini written to the target names the same guide file and the same
    template as vocab-ig/ig.ini, so a template change in one cannot drift from
    the other."""
    source_ini = (sync_module.PROJECT_ROOT / "vocab-ig" / "ig.ini").read_text()

    def setting(text, key):
        lines = [line for line in text.splitlines() if line.startswith(f"{key} =")]
        assert len(lines) == 1, (key, lines)
        return lines[0]

    for key in ("ig", "template"):
        assert setting(sync_module.TARGET_IG_INI, key) == setting(source_ini, key)
