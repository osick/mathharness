"""CI: the built packages hold the harness, its data and its docs, and no file that only lay in the folder."""

import sys
import tarfile
import zipfile
from pathlib import Path

dist = Path(sys.argv[1])
sdist = next(dist.glob("*.tar.gz"))
wheel = next(dist.glob("*.whl"))

TOP = {"src", "tests", "docs", "site", "examples", "benchmark", ".github", "README.md", "CHANGELOG.md", "LICENSE", "AGENTS.md", "CLAUDE.md",
       "CONTRIBUTING.md", "SECURITY.md", "CITATION.cff", "pyproject.toml", "PKG-INFO", ".gitignore"}
with tarfile.open(sdist) as t:
    top = {name.split("/")[1] for name in t.getnames() if "/" in name}
extra = sorted(top - TOP)
if extra:
    sys.exit(f"the source package holds files that do not belong in it: {', '.join(extra)}")

with zipfile.ZipFile(wheel) as z:
    names = set(z.namelist())
    meta = z.read(next(n for n in names if n.endswith("METADATA"))).decode()
for needed in ("mathharness/cli.py", "mathharness/data/skills/mh-work/SKILL.md", "mathharness/data/agents/mh-referee.md",
               "mathharness/data/templates/mh.toml", "mathharness/data/katex/katex.min.js", "mathharness/data/katex/LICENSE"):
    if needed not in names:
        sys.exit(f"the wheel lacks {needed}")
if 'src="docs/' in meta or "](docs/" in meta or "](benchmark)" in meta:
    sys.exit("the README on PyPI would have pictures or links that lead nowhere")
print(f"{sdist.name} and {wheel.name} are in order")
