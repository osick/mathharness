# Several people on one blueprint

A project is a git repository of text files, so several people - each with their own agents - work on it the
way they would on a paper in git: everyone on a branch, merged through pull requests. This page says what
merges cleanly, what a merge does to the status, and how to have every pull request checked.

## What merges without trouble

- **Statements** are one file each. Two people who work on different statements never meet.
- **Checks** are one file each, named by the moment they were made. Two referees of the same statement leave
  two records; both are kept.
- **The journal** is one file per note, dead end, decision and question.
- **The cost ledger** `journal/runs.jsonl` gets a line per run. `mh init` tells git to keep both sides' lines
  (`journal/runs.jsonl merge=union` in `.gitattributes`); in an older project add that line yourself.

What does conflict is what should: two people editing the same statement or the same proof. Settle it as you
would in a paper, and expect the reviews of that statement to be void afterwards - the text changed.

## What a merge does to the status

Nothing is stored, so nothing can go stale. After a merge `mh status` computes every status again from the
merged text and the merged checks:

- You reviewed a theorem on your branch; meanwhile a colleague changed the *statement* of a lemma it uses.
  After the merge your review no longer counts, and the theorem shows as claimed again: the referee read a
  different lemma.
- A colleague changed only the lemma's *proof*. Your theorem is untouched; it relied on the statement.
- Two branches each made the goal solid along different routes. Both routes are in the graph; `mh.toml` names
  the goal, and the route is whatever the goal's proof now uses.

## Who has the last word

`mh sign` records a signature under the name git knows you by (`git config user.name`), and every signature
is its own record: the page shows who signed what, and when. A signature stands above an agent's review
whoever gave it, so agree early who signs what - usually the person whose field a statement belongs to.

The question is one file with one fingerprint. If `PROBLEM.md` has to change, one person changes it and runs
`mh problem accept --reason "..."`; everybody else merges that.

## Check every pull request

`mh check` needs no model and no key, so it can run wherever your repository is hosted. On GitHub, as
`.github/workflows/blueprint.yml` in the project:

```yaml
name: blueprint
on: [pull_request]
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v5
      - run: uv tool install git+https://github.com/osick/mathharness
      - name: the record is well-formed
        run: mh check --strict
      - name: what this pull request would make of the research
        run: |
          echo '```' >> "$GITHUB_STEP_SUMMARY"
          mh status --all >> "$GITHUB_STEP_SUMMARY"
          echo '```' >> "$GITHUB_STEP_SUMMARY"
```

The first step fails a pull request whose record is broken: a statement that uses one that does not exist, a
circular argument, a question that changed without being accepted, a file under `checks/` that `mh` did not
write. The second puts the status the merge would give on the pull
request's page, so a reviewer sees at once whether the goal's route gained or lost a solid statement.

The machine checks can run there too - `mh verify --all` re-runs every computation and every Lean build from
the clean checkout - if the runner has what they need (Python packages, a Lean toolchain; with Mathlib,
`lake exe cache get` first). That takes minutes instead of seconds, so most projects run it on the main
branch only.

## Showing the work to others

`mh view --single-file` writes the whole research as one HTML file that can be mailed, attached or put on any
web server. It needs nothing to be installed by the reader.
