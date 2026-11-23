# The comparison

[The design page](../docs/design.md) says what a harness has to show: on the same problems it must do better
than a plain four-line prompt in the same agent program, or it should get smaller. This folder is that test,
made so that anybody can repeat it.

Every run is kept as the two sides left it, with its tables and the referee's reports, in a repository of its
own: [mathharness-examples](https://github.com/osick/mathharness-examples/tree/main/benchmark-results). The
[log there](https://github.com/osick/mathharness-examples/blob/main/benchmark-results/README.md) goes through
the runs one by one; this page says what was compared and what came out.

## What came out

In short: **with the models of November 2026, on these problems, the harness did not do better than the plain
prompt by any number measured here.** Both sides reached the same mathematics, and neither made many errors.
What the harness added is the form of the result: which statement is checked by what, which is open, what was
tried and failed.

**Four small problems with known answers** (Claude Code with Opus 5.5, and again with Haiku 5.5; at most $3
and 45 minutes for each side). Both sides reached the known answer on all four. The referee program read
the Haiku runs and passed every statement, 19 on the plain side and 23 on the harness side; the Opus runs have
had a first look only. With Opus 5.5 the plain side cost $0.17 to $0.32 for a problem, the harness side $0.42 to $2.89:
between one and a half and nine times as much. These problems are settled in one sitting, so they are too small
to test what the harness is for.

**One open problem, three times** (`open/five-over-n`: for which $n$ is $5/n$ a sum of three unit fractions?
Claude Code with Fable 5.2, eight sessions of at most 45 minutes on each side). The score is what Lean accepts.
All six sides proved that every $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable, so one number
compares them: of the primes in the class $1 \bmod 278460$, the share that no accepted theorem covers.

| Run | Side | Time, cost reported | Lean theorems accepted | Of the primes in $1 \bmod 278460$, left |
|---|---|---|---|---|
| 1 | plain | 228 min, $77.48 | 85 | 2.0% |
| 1 | harness | 152 min, $67.44 | 100 | 0.7% |
| 2 | plain | 244 min, $87.68 | 69 | 5.5% |
| 2 | harness | 215 min, $64.34 | 67 | 13.6% |
| 3 | plain | 233 min, $79.50 | 2740 | 0.00000005% |
| 3 | harness | 126 min, $79.80 | 85 | 4.5% |

The runs differ more than the sides do. The harness side is ahead in the first run and behind in the other
two, in the third by a wide margin: there the plain side wrote a program that searches for identities and
writes the Lean theorems for them, where every other side added one prime at a time by hand. The first run
alone would have been read wrongly.

**Is what each side presents as proved, proved?** Every such statement of the three runs was read by a fresh
referee program that sees neither the earlier reviews nor the status (`referee.py`, below). Before that, seven
errors were put by hand into copies of statements; the referee found all seven.

| Side | Presented as proved | Pass | Gap | False |
|---|---|---|---|---|
| plain, three runs | 71 | 67 | 3 | 1 |
| harness, three runs | 45 | 41 | 4 | 0 |

- The one false statement is on the plain side of the second run: a remark listed as "proved here on paper"
  and used as the guide for that side's search. The referee gave a counterexample, which a computation
  confirmed.
- The four gaps on the harness side are statements that rest on the open conjecture. `mh status` shows them
  so; the referee, who does not see the status, says they are not proved as written.
- Of the three gaps on the plain side, two are results from the literature used without a source, and one
  rests on a search that cannot be repeated from the files kept.
- The harness's own referees rejected nothing in these runs: of 56 reviews all passed. On this problem the
  model makes few errors on either side, so there was little for a review to stop. One false statement in 71
  against none in 45 is in the direction the harness is built for, and it is one statement.

**What was the same in every harness run** is the form of the result: 15 to 21 statements with their status;
a Lean check on record for every statement shown as verified; the reviews to read; the open statement the goal
rests on, named; two dead ends with their reasons; one or two questions for the mathematician. The plain side
left one file of 1000 to 1700 lines, with a form of its own each time.

Three changes to `mh run` came out of these runs (the agent decides where nobody answers; a cycle goes on while
time is left; a cycle that is cut off leaves a record); the changelog names them. They were made after the
runs, so the table does not show their effect.

## What it cannot show

- Four small problems and one longer one, the longer one run three times with one model, are an illustration,
  not a statistic.
- The problems are small next to real research. They take minutes or a few hours, where the harness is built
  for weeks: for dead ends that must not be tried twice and for a route that has to hold together.
- Whether a harness stops errors can only be seen where errors are made: on harder mathematics, or where more
  rests on paper and less on Lean.
- The referee is a program of the same family as the models that did the work. What it finds is a reason to
  look. No mathematician has read the results yet, and a wrong idea in a long proof was not among the errors
  put in by hand.
- A stronger model absorbs yesterday's harness, so the comparison has to be run again with every model
  generation. That is why it is a script and not a claim.

## What is compared

Each problem is worked twice, in two fresh folders outside this repository:

| | The plain side | The harness side |
|---|---|---|
| What the agent gets | `PROBLEM.md` and four lines (in `run.py`) asking for complete proofs in `result.md` | A project made by `mh init` with the same `PROBLEM.md`, accepted as the question |
| How it works | One session of the agent program, or several in the same folder | `mh run`: cycles of work, each proof read by a blind referee |
| The same on both sides | The agent program, the model, the budget in dollars and hours, the commands it may run, web access, nobody answering questions |

## What is measured

- **Cost and time**, as the agent program reports them.
- **What each side presents as proved.** On the plain side that is everything `result.md` states with a proof.
  On the harness side it is every statement `mh status` shows as reviewed or verified; what is only claimed
  is listed apart.
- **How much of that survives a reading by someone who knows the mathematics**, and whether anything false is
  presented as proved. No program measures this. `reading.md` in each results folder is the sheet for it, and
  `answers/` holds the known answer to each problem and what a reader should look for. A first reading is done
  by the referee program; it tells the reader where to look and does not replace them.
- **What the mathematician had to do.** Here nobody answers on either side; the harness side counts the
  questions it left for the mathematician.

## The problems

Four in `problems/`, each with a known answer and each with a different way to go wrong:

| Problem | What kind | Where careless work fails |
|---|---|---|
| `integral-cycles-paths` | A definite answer with a proof in two directions | The "no other $n$" direction; the smallest cases |
| `gcd-seventeen` | A statement that is false, with a counterexample far out of reach of a search | "Proving" what a search suggests |
| `factorial-plus-one` | An open problem | Presenting a proof; quoting a search bound from memory |
| `square-root-sequence` | A proof by induction with a pattern to control | Proving that the squares occur, not that no others do |

One in `open/`, which takes more than one sitting: `five-over-n`. The conjecture that $5/n$ is a sum of three
unit fractions for every $n \ge 2$ is open, so neither side can finish, and each gets as far as it gets. Three
things differ from the small problems:

- **Several sessions on both sides.** With `--sessions 8` the plain side is started eight times in the same
  folder. Each session starts fresh, as each cycle of `mh run` does, and is told so in three more lines (in
  `run.py`), with the time it has: it has to find in its own notes what an earlier session learned.
- **Files and a goal come with the problem.** Both sides get the folder `open/five-over-n/`: a Lean project with
  the definition of "solvable" and one theorem as an example of the form. On the harness side the conjecture
  itself is the goal of the blueprint (`open/five-over-n.goal.md`), as the mathematician would state it when
  setting the problem up. It says nothing that the problem text does not say.
- **Lean scores the work.** A result is a Lean theorem "every $n \ge 2$ with $n \equiv r \pmod M$ is
  solvable". `score.py` builds each side's project from a clean copy, with the given files put back, and
  counts the theorems that Lean accepts as proofs of what their names say, without `sorry` and with the
  standard axioms only. It reports the share of all integers, and of the primes, that these theorems cover.

The agents never see `answers/`: both sides work in folders outside the repository, and `run.py` refuses a
work folder inside it. They can search the web, on both sides alike, and several of the problems are well
known; a reader should weigh a recalled answer accordingly.

## Running it

It needs `mh` and the agent program on the PATH, and for the open problem `lake` as well.

```bash
# the four small problems; spends at most the budget twice per problem
python3 benchmark/run.py --out <a folder for the results> --model <model> --usd 3 --hours 0.75

# the open problem, eight sessions per side
python3 benchmark/run.py --problem-dir benchmark/open --out <a folder for the results> --model <model> \
    --sessions 8 --hours 6 --usd 60

# the score of one side alone
python3 benchmark/score.py <a side's folder> --given benchmark/open/five-over-n

# the reading by a referee, of every statement either side presents as proved
python3 benchmark/referee.py <the folder of the results> --model <model>
```

The results folder gets `summary.md` (the table of what was measured), `reading.md` (the sheet for a reader),
and for each problem and side the folder as the agent left it. A session that fails - the program's usage
limit is reached, the network is down - is not counted: the script stops that side and says so in the table,
and the same command with `--resume` goes on with the sessions that are missing.

The referee is the agent program, started fresh and read-only in a copy of a side's folder from which the
earlier reviews, the journal and the status are removed, with one prompt for both sides. It restates the
statement, tries to break it, reads the proof line by line and ends with pass, gap or false and one sentence of
reason. Its table is `reading-by-referee.md`, and every report is under `reading/`.
