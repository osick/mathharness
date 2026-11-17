
from mathharness import frontmatter, journal


def test_add_creates_a_dated_markdown_file_with_header_and_body(project):
    e = journal.add(project, "note", "A finding about the grid", "Some detail.")
    assert e.path.parent == project.journal_dir and e.path.name.endswith("-a-finding-about-the-grid.md")
    meta, body = frontmatter.parse(e.path.read_text())
    assert meta["kind"] == "note" and meta["title"] == "A finding about the grid" and body.strip() == "Some detail."


def test_load_returns_entries_oldest_first(project, monkeypatch):
    times = iter(["2030-01-02T00:00:00Z", "2030-01-01T00:00:00Z", "2030-01-03T00:00:00Z"])
    monkeypatch.setattr(journal, "now", lambda: next(times))
    journal.add(project, "note", "second")
    journal.add(project, "note", "first")
    journal.add(project, "note", "third")
    assert [e.title for e in journal.load(project)] == ["first", "second", "third"]


def test_load_of_a_project_without_journal_folder_is_empty(project):
    project.journal_dir.rmdir() if project.journal_dir.exists() and not any(project.journal_dir.iterdir()) else None
    assert journal.load(project) == []


def test_entry_without_body_has_only_a_header(project):
    e = journal.add(project, "note", "Just a title")
    assert e.path.read_text().endswith("---\n") and journal.load(project)[0].body == ""


def test_extra_fields_are_stored_and_empty_ones_dropped(project):
    e = journal.add(project, "dead-end", "Tried the thing", why="it diverges", reopen_if="", nodes=["a", "b"])
    entry = journal.load(project)[0]
    assert entry.meta["why"] == "it diverges" and "reopen_if" not in entry.meta and entry.nodes == ["a", "b"] and e.id == entry.id


def test_slug_rules():
    assert journal.slug("Hello, World! It's 2030") == "hello-world-it-s-2030"
    assert journal.slug("???") == "entry"
    assert len(journal.slug("x" * 200)) <= 48
    assert not journal.slug("a" * 47 + " b").endswith("-")


def test_two_entries_with_the_same_title_on_the_same_day_do_not_collide(project):
    a = journal.add(project, "note", "Same title")
    b = journal.add(project, "note", "Same title")
    c = journal.add(project, "note", "Same title")
    assert len({a.path, b.path, c.path}) == 3
    assert b.path.name.endswith("-same-title-2.md") and c.path.name.endswith("-same-title-3.md")
    assert len(journal.load(project)) == 3


def test_titles_that_slug_to_the_same_name_do_not_collide(project):
    a = journal.add(project, "note", "Why? Because!")
    b = journal.add(project, "note", "why because")
    assert a.path != b.path


def test_a_question_is_open_until_answered(project):
    q = journal.add(project, "question", "Should we restrict to square grids?", "context", blocking=True)
    assert journal.load(project)[0].open and journal.load(project)[0].meta["blocking"] is True
    journal.answer(project, q, "Yes, square only.", "human:alice")
    e = journal.load(project)[0]
    assert not e.open and e.meta["answered_by"] == "human:alice" and e.meta["answered"]
    assert "## Answer\nYes, square only." in e.body and "context" in e.body


def test_only_questions_can_be_open(project):
    journal.add(project, "note", "A note")
    journal.add(project, "dead-end", "A dead end", why="x")
    assert not any(e.open for e in journal.load(project))


def test_answering_a_question_without_context_keeps_it_readable(project):
    q = journal.add(project, "question", "Short question")
    journal.answer(project, q, "Short answer.", "human:alice")
    e = journal.load(project)[0]
    assert e.body.strip() == "## Answer\nShort answer." and e.title == "Short question"


def test_find_by_exact_id_by_unique_substring_and_not_by_ambiguous_substring(project):
    a = journal.add(project, "question", "Grid shape?")
    journal.add(project, "question", "Weights on edges?")
    journal.add(project, "question", "Weights on vertices?")
    assert journal.find(project, a.id).id == a.id
    assert journal.find(project, "grid").id == a.id
    assert journal.find(project, "weights") is None
    assert journal.find(project, "nothing-like-it") is None


def test_unreadable_journal_files_are_skipped(project):
    journal.add(project, "note", "good")
    (project.journal_dir / "bad.md").write_text("---\nnot a pair\n---\n")
    (project.journal_dir / "notes.txt").write_text("ignored")
    assert [e.title for e in journal.load(project)] == ["good"]


def test_entry_without_kind_is_a_note(project):
    (project.journal_dir / "x.md").write_text("---\ntitle: T\nat: 2030-01-01T00:00:00Z\n---\nbody\n")
    assert journal.load(project)[0].kind == "note"


def test_a_multi_line_question_is_still_there_after_it_is_written(project):
    journal.add(project, "question", "First line of the question\nsecond line", "ctx")
    (entry,) = journal.load(project)
    assert entry.open and "second line" in entry.title


def test_a_multi_line_dead_end_reason_is_kept_on_one_line(project):
    journal.add(project, "dead-end", "Tried induction", why="reason one\nreason two")
    assert journal.load(project)[0].meta["why"] == "reason one reason two"
