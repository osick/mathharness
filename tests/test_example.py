"""The shipped example project stays consistent with the packaged agent files."""

import shutil
from pathlib import Path

import pytest

from mathharness import project as projmod
from mathharness import scaffold
from mathharness.check import check

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "erdos-straus"
pytestmark = pytest.mark.skipif(not EXAMPLE.is_dir(), reason="examples/erdos-straus does not exist yet")


@pytest.fixture
def copy(tmp_path):
    dest = tmp_path / "erdos-straus"
    shutil.copytree(EXAMPLE, dest, symlinks=True)
    return dest


def test_the_examples_agent_files_are_identical_to_the_packaged_ones(copy):
    p = projmod.load(copy)
    assert scaffold.write_agent_files(copy, p.name, p.problem_title()) == []


def test_the_example_record_is_consistent(copy):
    p = projmod.load(copy)
    assert [f for f in check(p) if f.level == "error"] == []
