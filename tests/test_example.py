"""The shipped example projects stay consistent with the packaged agent files."""

import shutil
from pathlib import Path

import pytest

from mathharness import project as projmod
from mathharness import scaffold
from mathharness.check import check

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


@pytest.fixture(params=["erdos-straus", "five-over-n"])
def copy(request, tmp_path):
    dest = tmp_path / request.param
    shutil.copytree(EXAMPLES / request.param, dest, symlinks=True)
    return dest


def test_the_examples_agent_files_are_identical_to_the_packaged_ones(copy):
    p = projmod.load(copy)
    assert scaffold.write_agent_files(copy, p.name, p.problem_title()) == []


def test_the_example_record_is_consistent(copy):
    p = projmod.load(copy)
    assert [f for f in check(p) if f.level == "error"] == []
