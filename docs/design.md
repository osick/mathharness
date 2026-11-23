# Why it is built this way

mathharness is small on purpose. This page says what each part is for, and what was deliberately left out.

## What goes wrong without a harness

Agents left alone on an open problem are enthusiastic and have no memory. Three things happen, reliably:

- **Lemmas pile up; no route appears.** Proving an easy statement feels like progress, so the easy statements
  get proved, and nothing says how the goal would follow from them.
- **"Proved" means "written".** An agent's own confidence in its proof is not evidence, and a review that is
  not sent back to the author changes nothing.
- **Failures are forgotten.** A dead approach is tried again by the next fresh context, at full price.

Each part of the design answers one of these.

## The design

**One object: the statement.** A Markdown file with a statement and a proof, linked to what it uses. The
links form a graph that ends in the goal. Everything the harness tells you - what is next, what is solid, how
far the goal is - is read off that graph. This is the form the Lean community's blueprints gave to large
collaborative proofs, used here for research that is still open.

**The goal is in the graph.** The harness proposes work only on what the goal rests on, and shows the rest as
off the route. An open statement on the route is a plan; the hardest is the crux; the method says crux first.

**Status is computed, never written.** Seven words, each with one meaning, derived from the checks on record. A
check carries the fingerprint of exactly the text it read, so it cannot outlive a change - to the proof, or
to the statement of anything the proof uses.

**Review is a loop.** The author's session starts a blind referee, reads the verdict, repairs the proof and
starts a new referee for the new text. A review that finds nothing costs minutes; one that finds a gap gets it
fixed in the same hour.

**Dead ends are kept and read.** Every session starts with them.

**It lives inside the agent program.** The harness is instructions - skills, subagent definitions, two hooks -
and one command that does only what must be code. Running agents, their permissions, their sandbox and their
parallelism are the agent program's job, and it does them well.

## What it deliberately does not do

- **It does not orchestrate agents from outside.** No scheduler, no job queue, no containers of its own. An
  unattended run is one loop that starts your agent program and counts the money.
- **It never calls a model.** The harness cannot be argued with, because it is not listening.
- **It has no knowledge base.** What the research takes from the literature is in the blueprint as cited
  statements, checked against their sources like everything else. Papers are files in `refs/`.
- **It has no server and no database.** The record is text in git; the page is a file.
- **It does not judge mathematics.** Whether a proof is correct is a referee's verdict, a Lean build or your
  signature - recorded, attributed, and bound to the text.

## What it cannot guarantee

An agent that set out to forge a review record could: the harness does not sandbox the agents. What stands
against that is that every check is bound to the text it read, the record is in git, a hook keeps agents from
editing the question and the check records, a referee is a different context from the author, and you can
ask another model family (`mh review --via`) or read the proof yourself (`mh sign`). The failure this design
is built against is sloppiness, not forgery.

A referee is a model and can be wrong. *Reviewed* means a blind, adversarial reading found nothing - not that
the statement is true. For the statements that carry the result, use Lean, a second model family, or your own
reading.

## The test of a harness

The same problems, with the harness and with a plain four-line prompt in the same agent program: cost,
statements that survive an expert's reading, and how many messages the mathematician had to write. A harness
that does not win that comparison should get smaller. It has to be run again with each model generation,
because a stronger model absorbs yesterday's harness.

[benchmark/](../benchmark) holds that comparison as a script, with its problems, its protocol and what came out
so far: by the numbers the harness has not won it yet, and the page says so.
