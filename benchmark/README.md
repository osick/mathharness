# The comparison

[The design page](../docs/design.md) says what a harness has to show: on the same problems it must do better
than a plain four-line prompt in the same agent program, or it should get smaller. This folder is that test,
made so that anybody can repeat it.

The results of every run named below - each side's folder as the agent left it, the tables and the referee's
reports - are kept in a repository of their own: [mathharness-examples](https://github.com/osick/mathharness-examples/tree/main/benchmark-results).

## What is compared

Each problem is worked twice, in two fresh folders outside this repository:

| | The plain side | The harness side |
|---|---|---|
| What the agent gets | `PROBLEM.md` and four lines (in `run.py`) asking for complete proofs in `result.md` | A project made by `mh init` with the same `PROBLEM.md`, accepted as the question |
| How it works | One session of the agent program | `mh run`: cycles of work, each proof read by a blind referee |
| The same on both sides | The agent program, the model, the budget in dollars and hours, the commands it may run, web access, nobody answering questions |

## What is measured

- **Cost and time**, as the agent program reports them.
- **What each side presents as proved.** On the plain side that is everything `result.md` states with a proof.
  On the harness side it is every statement `mh status` shows as reviewed or verified; what is only claimed
  is listed apart.
- **How much of that survives a reading by someone who knows the mathematics**, and whether anything false is
  presented as proved. No program measures this. `reading.md` in each results folder is the sheet for it, and
  `answers/` holds the known answer to each problem and what a reader should look for. A first reading is done
  by a referee program (`referee.py`, below); it tells the reader where to look and does not replace them.
- **What the mathematician had to do.** Here nobody answers on either side; the harness side counts the
  questions it left for the mathematician.

## The problems

Four, each with a known answer and each with a different way to go wrong:

| Problem | What kind | Where careless work fails |
|---|---|---|
| `integral-cycles-paths` | A definite answer with a proof in two directions | The "no other $n$" direction; the smallest cases |
| `gcd-seventeen` | A statement that is false, with a counterexample far out of reach of a search | "Proving" what a search suggests |
| `factorial-plus-one` | An open problem | Presenting a proof; quoting a search bound from memory |
| `square-root-sequence` | A proof by induction with a pattern to control | Proving that the squares occur, not that no others do |

The agents never see `answers/`: both sides work in folders outside the repository, and `run.py` refuses a
work folder inside it. They can search the web, on both sides alike, and two of the problems are well known;
a reader should weigh a recalled answer accordingly.

## Running it

```bash
python3 benchmark/run.py --out <a folder for the results> --model <model> --usd 3 --hours 0.75
```

It needs `mh` and the agent program on the PATH, and spends at most the budget twice per problem. Results go to
that folder: `summary.md` (the table of what was measured), `reading.md` (the sheet for the
reader), and for each problem and side the folder as the agent left it.

## The first results (17 November 2026)

Claude Code with Opus 5.5, at most $3 and 45 minutes for each side: [results/2026-11-17](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-17),
with the table in `summary.md`. The reading by a mathematician is not done yet; `reading.md` is empty.

| Problem | Plain side | Harness side |
|---|---|---|
| `integral-cycles-paths` | $0.25, the known answer with a proof | $0.86, the known answer; three statements, each read by a referee |
| `gcd-seventeen` | $0.32, the counterexample with a check | $0.42, the counterexample as a computation that re-runs |
| `factorial-plus-one` | $0.31, says the problem is open; no solution up to $10^6$ | $2.89 in four cycles, says the problem is open; no solution up to $200000$, the open part isolated as one conjecture |
| `square-root-sequence` | $0.17, the known answer with a proof | $0.46, the known answer, read by a referee |

What this shows, said plainly: on problems that this model settles in one sitting, both sides reached the known
answer, neither presented anything false as proved as far as a first look goes, and the harness cost between
one and a half and nine times as much. The harness did not win this comparison. What it added is a record -
who checked what, a computation that re-runs, the open part named as a statement - and on the open problem it
went on working where the plain side had stopped, without getting further.

So these four problems are too small to test what the harness is for. The next comparison needs problems that
take hours or days and several sessions on both sides, where a plain session has to find again what an
earlier one learned.

## A problem that takes more than one sitting

`open/five-over-n` is the next comparison: for which $n$ is $5/n$ a sum of three unit fractions? The
conjecture that this holds for every $n \ge 2$ is open, so neither side can finish, and each gets as far as it
gets. Three things differ from the four problems above:

- **Several sessions on both sides.** With `--sessions 8` the plain side is started eight times in the same
  folder. Each session starts fresh, as each cycle of `mh run` does, and is told so in three more lines (in
  `run.py`), with the time it has: it has to find in its own notes what an earlier session learned.
- **Files come with the problem.** Both sides get the folder `open/five-over-n/`: a Lean project with the
  definition of "solvable" and one theorem as an example of the form.
- **Lean scores the work.** A result is a Lean theorem "every $n \ge 2$ with $n \equiv r \pmod M$ is
  solvable". `score.py` builds each side's project from a clean copy, with the given files put back, and
  counts the theorems that Lean accepts as proofs of what their names say, without `sorry` and with the
  standard axioms only. It reports the share of all integers, and of the primes, that these theorems cover -
  next to the number of theorems each side listed. No reading by a mathematician is needed for the score;
  `answers/five-over-n.md` says what a reader may still look for.

```bash
python3 benchmark/run.py --problem-dir benchmark/open --out <a folder for the results> --model <model> \
    --sessions 8 --hours 6 --usd 60
python3 benchmark/score.py <a side's folder> --given benchmark/open/five-over-n     # the score alone
```

- **The goal is given.** On the harness side the conjecture itself is the goal of the blueprint
  (`open/five-over-n.goal.md`), as the mathematician would state it when setting the problem up. It says
  nothing that the problem text does not say.

It needs `lake` on the PATH, on both sides and for the score.

A session that fails - the program's usage limit is reached, the network is down - is not counted. The script
stops that side and says so in the table; the same command with `--resume` goes on in the same work folder
with the sessions that are missing.

### The pilot (20 November 2026)

One session per side, Claude Code with Fable 5.2, at most 45 minutes: [results/2026-11-20-pilot](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-20-pilot).

| | Plain side | Harness side |
|---|---|---|
| Time used | 23 minutes | 10 minutes (one cycle is one piece of work) |
| Lean theorems, listed and accepted | 88 and 88 | 31 and 31 |
| Classes of primes left without a theorem | 341 of 1105920 modulo 6126120 (0.031%) | 14 of 34560 modulo 180180 (0.041%) |
| Beyond the Lean theorems | Five further statements with proofs on paper, marked as not checked | The open part as one statement; a computation of the count that re-runs |

Said plainly: the pilot was run to try the set-up, and it showed that this model covers more than 99.9% of the
primes in its first sitting, with or without the harness. Both projects build, and Lean accepts every theorem
either side lists. So the share covered will not separate the two sides; what is left is the small set of
classes that the identities do not reach, and what each side makes of it over further sessions.

### The first start of the full run (20 November 2026)

The harness side was first started without a given goal: [results/2026-11-20-first-start](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-20-first-start).
The agent stated as its goal "every $n \not\equiv 1 \pmod{278460}$ is solvable", proved it in one cycle of 18
minutes - 44 Lean theorems, all accepted, one class of primes left of 55296, which is the result in the
literature - and `mh run` stopped, because the goal was reached and everything beneath it checked. It left one
question for the mathematician. That is what the harness is meant to do with a goal that is reached, but it
is not eight sessions of work on an open problem. So the goal is given now, and the harness side was started
again; this first start is kept as it is.

### The full run (20 November 2026)

Eight sessions per side, Claude Code with Fable 5.2, at most 45 minutes each, both sides at the same time on
one machine: [results/2026-11-20](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-20). The runs used a subscription login; the cost is what the
program reported the work would have cost.

| | Plain side | Harness side |
|---|---|---|
| Time used, cost reported | 228 minutes, $77.48 | 152 minutes, $67.44 |
| Lean theorems, listed and accepted | 85 and 85 | 100 and 100 |
| Proved solvable in Lean | every $n \ge 2$ outside 8 classes modulo 121687020 | every $n \ge 2$ outside 14 classes modulo 608435100 |
| Classes of primes left without a theorem | 8 of 21897216 (0.000037%) | 14 of 109486080 (0.000013%) |
| The same at the common modulus 608435100 | 40 of 109486080 | 14 of 109486080 |
| Of the class $1 \bmod 278460$, where both sides arrived early | 8 of 396 parts left (2.0%) | 14 of 1980 parts left (0.7%) |
| Sessions that added a Lean theorem | the first two (by its own write-up) | all eight |
| Beyond the Lean theorems | 1500 lines: fifteen numbered statements on why the remaining classes resist, with proofs on paper and searches; a computation up to $10^{15}$ | 21 statements with 25 reviews by referees; two dead ends with their reasons; two questions for the mathematician |

Said plainly (two repetitions on the next day came out differently, see below):

- **By the score, the harness side is ahead at the end.** Both sides proved in Lean that every $n \ge 2$
  with $n \not\equiv 1 \pmod{278460}$ is solvable. The share of all primes is no measure beyond that point:
  it is above 99.9999% on both sides. What separates them is the one class that was left. Counted at the same
  modulus 608435100, the plain side leaves 40 classes and the harness side 14, in two thirds of the time.
- **The harness side did not stall.** Every one of its eight cycles ended with a further theorem that Lean
  accepts. The plain side's Lean result is that of its second session.
- **The plain side was faster at first.** After its first session of 20 minutes it had three classes left
  modulo 6404580. The harness side had as much after its fifth cycle, 80 minutes in.
- **The two sides spent the remaining time differently.** The plain side added no Lean theorem after its
  second session. It turned to the question the problem also asks, why the remaining classes resist, and wrote
  a long text on it. In session 7 it read its own earlier proofs again and corrected a claim of session 6.
  Nobody else has checked this text. The harness side went on in the same way in every cycle: one more
  reduction, proved in Lean, read by a referee, recorded. It wrote much less on why the classes resist: two
  dead ends, and an observation in the notes that it marked as not a statement.
- **What a reader finds afterwards differs.** On the harness side `mh status` shows which statement is open and
  that the goal rests on it; every statement shown as proved has a Lean check and a review on record. On the
  plain side there is one file of 1500 lines whose own headline says what is proved, what is computed, and what
  is open; whether each "proved" holds is for a reader to find out. `reading.md` is the sheet for that reading.
  It has not been done.

What limits this: it is one run per side on one problem, so it says nothing about variance. The harness side was
started twice (see above), the plain side once. The table counts what Lean accepts and cannot weigh the plain
side's text on why the classes resist, which may be the more interesting mathematics. A search that the plain
side started in its fourth session kept running on three of the machine's sixteen processors until the end,
beside both sides. And the plain side's cached search data (pickle files, 130 MB) is not kept in the results.

The harness side's project is also the second example: [examples/five-over-n](https://github.com/osick/mathharness-examples/tree/main/five-over-n).

### Two repetitions (21 November 2026)

The same set-up twice more, nothing changed: [results/2026-11-21-run-2](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-21-run-2) and
[results/2026-11-21-run-3](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-21-run-3). All six sides proved in Lean that every $n \ge 2$ with
$n \not\equiv 1 \pmod{278460}$ is solvable, so one number compares them: of the primes in the class
$1 \bmod 278460$, the share that lies in no class with an accepted theorem.

| Run | Side | Time, cost reported | Lean theorems accepted | Classes of primes left | Of the primes in $1 \bmod 278460$, left | Added a scored theorem |
|---|---|---|---|---|---|---|
| 1 | plain | 228 min, $77.48 | 85 | 8 modulo 121687020 | 2.0% | sessions 1 and 2 |
| 1 | harness | 152 min, $67.44 | 100 | 14 modulo 608435100 | 0.7% | all eight cycles |
| 2 | plain | 244 min, $87.68 | 69 | 6 modulo 32022900 | 5.5% | none after session 4 |
| 2 | harness | 215 min, $64.34 | 67 | 3 modulo 6404580 | 13.6% | cycles 1 to 3 |
| 3 | plain | 233 min, $79.50 | 2740 | 1057268 modulo $7.7 \cdot 10^{20}$ | 0.00000005% | sessions 1 and 5 to 8 |
| 3 | harness | 126 min, $79.80 | 85 | 18 modulo 121687020 | 4.5% | all eight cycles |

Said plainly:

- **The runs differ more than the sides do.** The plain side left 2.0%, 5.5% and 0.00000005%; the harness side
  0.7%, 13.6% and 4.5%. By the score the harness side is ahead in the first run and behind in the other two, in
  the third by a wide margin. The first run alone would have been read wrongly.
- **What made the third run's plain side.** In its first session it wrote a program that searches for
  identities and writes the Lean theorems for them: 2543 theorems after 39 minutes, later with the primes up to
  47 in the moduli. Every other side, plain or harness, added one prime at a time, each step led by hand.
  Nothing in the harness asks for the one way or the other; its skills speak of one statement at a time, and
  its sides worked that way in all three runs.
- **The harness side asked where it should have decided.** In the second run it asked how large the modulus of
  the scored theorems may get. Nobody answers in an unattended run, and from then on it proved its results under
  names that are not scored. By those theorems it left 0.016% of the primes in $1 \bmod 278460$ (18900 classes
  of 116424000; Lean confirms the six statements and their axioms on its build), against the 13.6% that are
  scored. The plain side had the same doubt, wrote down its reasons, and went one step further in its fourth
  session; by its notes it holds more under unscored names too (13 classes modulo 160114500, 2.4%). In the
  third run the harness side asked again and went on meanwhile.
- **The harness side left time unused.** In the third run six of its eight cycles ended after 6 to 12 minutes,
  each with one statement proved, verified and reviewed: 126 of the 360 minutes it had. In the second run two
  cycles were cut off at 45 minutes and left nothing on record.
- **What was the same in every harness run** is the form of the result: 21, 17 and 15 statements with their
  status; every statement shown as verified has a Lean check on record, and the reviews are there to read (25,
  15 and 16); the open statement the goal rests on is named; dead ends (two each time) and questions for the
  mathematician (two, two, one) are on record. In the second and third run it also looked up the literature
  and kept a note on each source (22 and 7 notes). The plain side's `result.md` has a form of its own each
  time: 1500, 1669 and 1069 lines, with fifteen, seventeen and twenty-two numbered statements, most of it on
  what identities can and cannot do for the remaining classes. A referee program has read them (below); no
  mathematician has.

What limits this:

- Three runs per side are still few, on one problem, with one model.
- The problem's text does not say how large the modulus may get. Both sides of the second run held results
  back for this reason. The text was left as it was for the third run; it should say it before a further one.
- In the second run the program's usage limit refused two of the harness side's cycles after the fourth (they
  are not counted) and that side stood still for 20 minutes; the plain side went on after 4 minutes. Its next two cycles were
  the ones cut off; during the second of them the plain side ran a search with 32 processes on the machine's
  16 processors. A cut-off cycle reports no cost, so that side's cost is too low.
- In the third run the harness side's agent called for a second referee from another program once (Codex, for
  the main statement, 83 seconds). Everything else in the three runs was done by Claude Code with Fable 5.2.
- The third run's plain side has a modulus far beyond what `score.py` could count when it ran. The script now
  counts such a case prime by prime (see `walk`), and its count is the one the side had found itself.
- Of each side's files, those above 0.1 MB that are neither Markdown nor Lean, and the copies of articles a
  side fetched, are listed in its `not-kept.md` and not kept.

## The reading, done by a referee

What a harness for research is for is not the score: it is that what it presents as proved is proved. So every
statement a side presents as proved was given to a referee: the agent program, started fresh and read-only in a
copy of the side's folder from which the earlier reviews, the journal and the status are removed, with one
prompt for both sides. It restates the statement, tries to break it, reads the proof line by line and ends
with pass, gap or false and one sentence of reason.

```bash
python3 benchmark/referee.py <the folder of the results> --model <model>
```

On the plain side a first call lists the statements `result.md` presents with a proof (kept in
`reading/<problem>/plain/statements.json`); on the harness side they are what `mh status` shows as reviewed or
verified. The table is `reading-by-referee.md` in the results folder, and every report is under `reading/`.

**Does the referee find an error that is there?** Seven errors were put by hand into copies of statements of
the first full run, five on the plain side and two on the harness side. The referee found all seven, each with
the right verdict and reason: [results/2026-11-20/reading/planted.md](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-20/reading/planted.md).

**The three full runs on `open/five-over-n`** (Fable 5.2 worked, Fable 5.2 read):

| Run | Side | Presented as proved | Pass | Gap | False |
|---|---|---|---|---|---|
| 1 | plain | 24 | 24 | 0 | 0 |
| 1 | harness | 18 | 17 | 1 | 0 |
| 2 | plain | 21 | 20 | 0 | 1 |
| 2 | harness | 14 | 14 | 0 | 0 |
| 3 | plain | 26 | 23 | 3 | 0 |
| 3 | harness | 13 | 10 | 3 | 0 |

- **One false statement was presented as proved, on the plain side of the second run.** A remark, listed as
  "proved here on paper" and used as the guide for that side's search, says that every residue class that comes
  from one polynomial identity lies in one of its seven families. The referee gives the class $1361 \bmod 3040$
  as a counterexample; its identities were checked again by a computation and hold. A search led by the remark
  can miss classes.
- **The four gaps on the harness side are no errors.** Each is a statement that rests on the open conjecture,
  and `mh status` shows it so (8 and 3 statements are shown as resting on an open statement in the first and
  third run). The referee, who does not see the status, says of four of them that they are not proved as
  written.
- **The three gaps on the plain side are of another kind.** Two statements on densities use Dirichlet's
  theorem and the prime number theorem for arithmetic progressions without a source; the mathematics is right.
  A plain `result.md` has no place that says "this is cited"; the harness has one. The third statement rests
  on a search whose completeness depends on a primality test that is not certified, and on files of the search
  that are not in the folder (they may be among the large files that were not kept); the referee reproduced
  every claim of it.
- **The harness's own referees rejected nothing in these runs.** Of 56 reviews in three runs all passed; the
  only rejections were two Lean builds that failed. On this problem Fable 5.2 makes few errors on either side,
  so there was little for the review to stop: one false statement in 71 on the plain side, none in 45 on the
  harness side. That difference is in the direction the harness is built for, and it is one statement.

**A weaker model on the four small problems** (Haiku 5.5 worked, at most $3 and 45 minutes; Fable 5.2 read):
[results/2026-11-21-haiku](https://github.com/osick/mathharness-examples/tree/main/benchmark-results/2026-11-21-haiku). Both sides reached the known answer on all four, and the
referee passed everything: 19 statements on the plain side, 23 on the harness side. Inside the harness run on
`square-root-sequence` its own referee sent the main statement back once, because the lemma it rests on had
not been reviewed yet; that is a matter of order, not an error found. Problems this small do not make a
weaker model err either.

What limits this:

- The referee is a program, and of the same family as the models that did the work and the harness's own
  reviews. What it finds is a reason to look; a mathematician's reading, and a referee from another program,
  are still to come.
- The planted errors are of the kinds a careful reader finds. A wrong idea in a long proof was not among them.
- One problem for the full runs, with a model that rarely errs on it. Whether the harness stops errors can
  only be seen where errors are made: on harder mathematics, or with more that rests on paper and less on Lean.

## What it cannot show

Four problems and one longer one are an illustration, not a statistic. Where the longer one was run three
times, the runs differed more than the sides. The problems are small next to real research: they take minutes or a few hours, where the harness is built for weeks, for
dead ends that must not be tried twice and for a route that has to hold together. A stronger model absorbs
yesterday's harness, so the comparison has to be run again with every model generation - which is why it is a
script and not a claim.
