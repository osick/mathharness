# Notes for the next session (written in session 1, rewritten in session 2, extended in sessions 3, 4, 5, 6, 7, 8)

Read `result.md` first. This file is the working log: how things are produced, what to try next.

## Session 8 (the last planned one) in one paragraph (read this first)

**SESSION 8 FINAL state (installed 18:22, fully checked 18:24): 2740 theorems, 1057268 open
classes** (was 2665 / 1192837), same `L`, coprime uncovered share 9.8385e-15 (all classes
1.3646e-15). `lean/FiveOverN/Extra2.lean` has 195 theorems = the 120 of session 7 + 22 from the
scan of `m23·29·43` + 1 from `m23·37·43` (both scans had been run at the end of session 7) + 16
from `m23·29·41` + 36 from `m23·29·47` (both scanned in session 8, on the level files
`lev_29_41_s7.json`, `lev_29_47_s7.json` that session 7 had prepared; outputs
`lev_29_41_s8_out.json`, `lev_29_47_s8_out.json`, `…_s8_out16.json`). It is a copy of
`py/Extra2_s8d_test.lean`, rows in `py/rows_s8d.json`, made by

    python3 gen_extra2.py e_k16.json Extra2_s8d_test.lean rows_s8d.json lev_23_out.json \
      lev_31_out.json lev_23_37_out.json lev_23_43_out.json x_min.json lev_31_out16.json \
      lev_23_41_out.json lev_23_47_out.json lev_23_31_37_s7_out.json lev_29_37_s7_out.json \
      lev_29_43_s7_out.json lev_23_37_43_s7_out.json lev_29_41_s8_out.json lev_29_47_s8_out.json

Fallback copies of earlier installed files, each a fully checked state: `py/Extra2_s8b_test.lean`
(143 theorems, 2688 / 1110243, checked at 18:06 of session 8), `py/Extra2_s7b_test.lean` (120
theorems, 2665 / 1192837). The theorem set is: `e_k16.json` (2530 rows) + `rows_s8d.json` (195
rows) + 15 × `mod_p_0`. All checks on the final state are in the log at the end of this file.
`result.md` describes exactly this final state (`upd7.py` was run twice; `result_nums.json`
holds the final numbers; `py/result_s8_before_upd.md`, `py/result_s8_before_upd2.md` are the
texts just before each run).

**If there is ever a session 9:** nothing is pending — no scan output is waiting to be installed.
There is no state json of the final state (make one with `python3 mkstate.py e_k16.json
f_s8.json rows_s8d.json`; `uncovered_all.txt` is fresh). Levels scanned and exhausted: `m23`,
`m31`, `m23·p` for `p = 37, 41, 43, 47`, `m23·31·37`, `m23·29·37`, `m23·29·43`, `m23·37·43`,
`m23·29·41`, `m23·29·47` (twelve; list in `exhaust_all.py`). So all pairs of large primes with
`29` are done. Yields (residues covered / residues): `29·31` 902/6851, `29·37` 119/3881, `29·43`
317/3482, `29·41` 95/7952, `29·47` 342/7254, `31·37` 76/6045, `37·43` 10/3459 — pairs with 29
pay, the two pairs without it paid little, so the eight pairs not done (`31·41`, `31·43`,
`31·47`, `37·41`, `37·47`, `41·43`, `41·47`, `43·47`) are probably worth about 1 % each. A full
scan of one pair level costs 9–10 minutes on 12–15 processes (18432 divisors, cost is in
generating the classes, almost independent of the number of residues). Idea not tried: a
level with three large primes `m23·p·q·r` whose three pair levels are all exhausted (only
`29·37·43` qualifies now) needs only the divisors that contain `p·q·r` (4608 of 36864; I
estimate about 40 % of the full cost, i.e. about one pair-level scan); `step.py` has no such
option — it is one extra condition in the line `m0s = sorted(...)`.

## Session 7 in one paragraph (superseded by the session-8 paragraph above; its "head start" is used up)

**FINAL state of session 7: 2665 theorems, 1192837 open classes** (was 2608 / 1253704), same `L`,
coprime uncovered share 1.1100e-14 (all classes 1.5396e-15). `lean/FiveOverN/Extra2.lean` now has
120 theorems = the 63 of session 6 + the 19 that session 6 had prepared (the "FIRST THING TO DO"
below is DONE) + 23 from a scan of `m23·31·37` + 15 from a scan of `m23·29·37`. It is a copy of
`py/Extra2_s7b_test.lean`, rows in `py/rows_s7b.json`, made by

    python3 gen_extra2.py e_k16.json Extra2_s7b_test.lean rows_s7b.json lev_23_out.json \
      lev_31_out.json lev_23_37_out.json lev_23_43_out.json x_min.json lev_31_out16.json \
      lev_23_41_out.json lev_23_47_out.json lev_23_31_37_s7_out.json lev_29_37_s7_out.json

(append further scan outputs to this command; it reproduces the 120 and adds the new rows).
Fallback copies of the earlier installed files: `py/Extra2_s6_installed_63.lean`,
`py/Extra2_s7_installed_82.lean`, `py/Extra2_s7_installed_105.lean` (each was a fully checked
state: 2608 / 2627 / 2650 theorems, 1253704 / 1223481 / 1214648 open).
The theorem set is: `e_k16.json` (2530 rows) + `rows_s7b.json` (120 rows) + 15 × `mod_p_0`.
All checks on the final state are in the log at the end of this file.

Also done in session 7: **referee pass on Statement 21** by an independent sub-agent — it stands;
one illustration was wrong (the "necessity" example `2 mod 5`: that class lies entirely in
I1(1,1,2)); replaced by `6 mod 35` with a hand proof (result.md, remark after Statement 21);
three half-sentences added to the proof. The referee's scripts are `py/ref21_a.py`,
`py/ref21_b.py`. NOT refereed by anybody: `step.py`, `step16.py` (Statement 22(b), (d) rest on
them and on Statement 21).

**Head start for session 8 (scans started at 17:42, AFTER the final state; NOT installed, not
claimed in result.md).** `f_s7b.json` is the state json of the final theorem set (2650 rows,
1192837 open). Two scans on it were started one after the other with 15 processes:
`lev_29_43_s7.json` (`m23·29·43`, 3482 residues) → `lev_29_43_s7_out.json`, `…_out16.json`; then
`lev_23_37_43_s7.json` (`m23·37·43`, 3459 residues) → `lev_23_37_43_s7_out.json`, `…_out16.json`.
Check with `ls -la lev_29_43_s7_out*.json lev_23_37_43_s7_out*.json` which of them exist (see the
line "Seen before the session ended" below). An output file that exists is
complete (`step.py` writes it at the very end). To use them: append the existing `*_out.json`
and `*_out16.json` names to the `gen_extra2.py` command above (output `Extra2_s8_test.lean`,
`rows_s8.json`), `leanfile.py ../lean Extra2_s8_test.lean`, then the install cycle. Also
measured on `f_s7b.json` (residues): `29+41` 7952, `29+47` 7254, `23+37+47` 6506, `23+41+43`
7071 (level files `lev_29_41_s7.json` etc. exist, not scanned).

Seen before the session ended: **the first scan finished at 17:51:34** (9 minutes, 15
processes): `m23·29·43`: 31 classes with hits, 22 new theorems, covering 317 of the 3482
residues; `step16.py`: nothing. **`py/Extra2_s8_test.lean` (142 theorems = the 120 installed + these
22, rows in `rows_s8.json`) is generated and compiled with `leanfile.py` (rc 0, 15 s) at 17:53 —
NOT installed** (10 minutes were left, not enough for the install cycle plus the write-up with a
margin). So session 8 can start with: `cp Extra2_s8_test.lean ../lean/FiveOverN/Extra2.lean`
(after `leanfile.py ../lean Extra2_s8_test.lean` once more), `build.py ../lean`, the check cycle,
add `("lev_29_43_s7.json", "lev_29_43_s7_out.json", "lev_29_43_s7_out16.json")` to the list in
`exhaust_all.py`, `upd7.py`, hand edits. Expected: 2687 theorems, a few thousand open classes
fewer (not measured). **UPDATE 18:01: the second scan finished too** (`m23·37·43`: 1 class with
hits, 1 new theorem, 10 of 3459 residues; `step16.py`: nothing); `lev_23_37_43_s7_out.json` and
`…_out16.json` EXIST but are not yet in `Extra2_s8_test.lean` — rerun `gen_extra2.py` with
`lev_29_43_s7_out.json lev_23_37_43_s7_out.json` appended (expected 143 theorems) and test it.
(Older text:) The second scan (`lev_23_37_43_s7`) was still running at 17:53; if
`lev_23_37_43_s7_out.json` exists, append it and `…_out16.json` to the `gen_extra2.py` command
(with `lev_29_43_s7_out.json` before it) and use that output instead; if not, rerun
`python3 step.py lev_23_37_43_s7.json 1 lev_23_37_43_s7_out.json 1000000000000000 1 7` in the
background in the first minute of the session.

**What to do next (session 8, the last one).** The score is saturated for practical purposes;
each further scan gains about 1–2 % of the open share (session 7: 82 → 120 theorems gave
1223481 → 1192837, −2.5 %). Scans cost about 15 minutes on 7 processes for 18432 divisors ×
4000–6000 residues, so at most two or three fit into a session, started in the first minutes:

    python3 mkstate.py e_k16.json f_s8.json rows_s7b.json     # needs a fresh uncovered_all.txt
    python3 lowlevel.py f_s8.json 23+31+41 lev_X.json          # prints the number of residues
    python3 step.py lev_X.json 1 lev_X_out.json 1000000000000000 1 7      # background
    python3 step16.py lev_X.json lev_X_out16.json 1000000000000000 1 1    # background, fast

Residue counts measured in session 7 (state with 2627 theorems): `23+31` 1734 (inside `m31`,
done), `23+31+37` 6045 (DONE), `29+37` 3881 (DONE), `23+37+41` 8064, `23+31+41` 14069,
`23+31+47` 11502, `23+41+47` 14025. Not done and probably the best remaining ones: `23+37+41`,
`29+41`, `29+43`, `29+47`, `23+37+43`, `23+37+47` (run `lowlevel.py` to see the sizes first). Then
the install cycle exactly as in the log below (test with `leanfile.py`, `cp` to
`../lean/FiveOverN/Extra2.lean`, `build.py`, `score3.py ../lean --no-axioms --all`,
`stmt_check.py`, `ax_check.py`, `solve_all.py 8`, `verify_all.py`, `simulate_scorer.py`,
`exhaust_all.py` (add the new level to its list), `compose.py`, `images.py`, then `upd7.py` with
the new numbers and the hand edits in result.md: header, summary bullet on Statement 22,
Statement 22(c) (scan list, families of the N, largest modulus, "remove … of the 1404129"),
22(d) (residue counts), Section 6 last bullet). Do NOT run two check cycles at the same time
(`ax_check.py`/`stmt_check.py` use one temp file in `py/`, `score3.py --all` rewrites
`uncovered_all.txt` which `verify_all.py` reads). If there is no time for all of that, do not
install: the present state is consistent and fully checked.

New tools (session 7): `mkstate.py BASE.json OUT.json ROWS…` writes a state json of the PRESENT
theorem set (`found` = base + rows, `todo` = `uncovered_all.txt`), so `lowlevel.py`/`step.py`/
`step16.py` work on the present state — `f_s7.json` is that state for the 2627 theorems;
`exhaust31.py [LEVEL.json OUT.json OUT16.json]` checks that the residues of the present open
classes at a scanned level are all in the `todo` of the scan outputs (= the level is exhausted);
`upd7.py` + `result_nums.json` update the state numbers in `result.md` (the json holds the numbers
that are in `result.md` now; give the new ones as arguments; history sentences are protected by
the KEEP list in the script); `result_s6_backup.md` is `result.md` as session 6 left it.
The `16 ∥ k` scans (`step16.py`) on `lev_23_37/43/41/47.json`: nothing (1536 moduli each).
`exhaust31.py` on the levels 23, 31, 23+37, 23+43, 23+41, 23+47: all exhausted on the present
state (235, 5947, 983, 874, 2089, 1793 residues left, none in a scanned family class).

## Session 6 in one paragraph (read this first)

**Two things: a completeness theorem (result.md Statement 21, paper proof) and a new way to find
missed classes that it suggests (Statement 22), which gave 63 new scored theorems in the NEW file
`lean/FiveOverN/Extra2.lean`** (generated by `py/gen_extra2.py`, imported by `FiveOverN.lean` —
keep the line `import FiveOverN.Extra2`). **State now: 2608 theorems, 1253704 open classes** (was
2545 / 1404129), same `L`, coprime uncovered share 1.1666e-14. All checks were run on this final
state (log at the end of this file).

**FIRST THING TO DO next session (2 minutes of work, was found too late to install):**
`lev_31_out16.json` (output of `step16.py lev_31.json lev_31_out16.json 1000000000000000 1 14`)
contains two more classes, `7572425701` and `9552455221 mod 25410378840` (I-cdk with `16 ∥ k`).
Add them: `python3 gen_extra2.py e_k16.json Extra2_test.lean rows_s6.json lev_23_out.json
lev_31_out.json lev_23_37_out.json lev_23_43_out.json x_min.json lev_31_out16.json`, then
`python3 leanfile.py ../lean Extra2_test.lean`, then the same `gen_extra2.py` command with
`../lean/FiveOverN/Extra2.lean` as output, `build.py`, `stmt_check.py`, `ax_check.py`,
`score3.py ../lean --no-axioms --all`, `solve_all.py 14`, `verify_all.py`, `simulate_scorer.py`,
and update the numbers in result.md (header, summary, Section 4, Statements 12, 17, 19 remark,
22(c)(d), Sections 6, 7; `upd_result.py` did this for the step 2545 → 2608 and would have to be
adapted: its old strings are the session-5 numbers). The gain is tiny: the two classes contain
64 of the 1253704 open classes (`python3 hits.py 25410378840 7572425701 9552455221`); the point
is rather that Statement 22(d) then reads "level 31 exhausted" without an exception.
**Also ready and NOT installed** (scans finished at 17:18, too late): `lev_23_41_out.json`
(sub-product `23+41`: 20 classes with hits, 14 chosen; they cover 94 of 2186 residues) and
`lev_23_47_out.json` (`23+47`: 12 with hits, 11 chosen, covering 84 of 1879 residues); 8 of these
25 are among the 63 installed ones. Append both file names to the `gen_extra2.py` command above.
**This was already done as a test: `py/Extra2_next_test.lean` (82 theorems = the 63 installed +
2 + 17 new, rows in `rows_next.json`) compiled with `leanfile.py` (rc 0, 5 s) at 17:18.** So the
next session can start with: Read and copy that file's content to
`../lean/FiveOverN/Extra2.lean` (or rerun `gen_extra2.py` with that output path and
`rows_next.json` as ROWS), `build.py`, then all the checks and the number updates. Expected gain:
a few per cent of the open classes (not measured).
They are projections of the OLD state `e_k16.json`, so a few of the new theorems may be redundant
with the 63 installed ones (harmless). Then scan what is not yet done: `31+37`, `23+37+43`, …
(build a state json of the present state first, see below), and `step16.py` on `lev_23_37.json`,
`lev_23_43.json`, `lev_23_41.json`, `lev_23_47.json`. There is
no current state json: `e_k16.json` + `rows_s6.json` (the 63 new rows) is the theorem set, and
`uncovered_all.txt` (from `score3.py --all`) is the open set; a small script that writes
`{L, todo, found}` from these two would make `lowlevel.py` work on the present state.

*Statement 21*: a polynomial solution on a class `r mod M`, `gcd(r, M) = 1`, with whatever
rational parameters, covers among the odd `n` only what ONE integer family set covers. So for the
classes coprime to an even `L` the enumeration of `step.py` (+ `step16.py`) is complete; idea (a)
of session 5 is closed (nothing to gain from non-integer parameters). What the search still cuts
off is only BOUND and MINHITS. `check21.py 2000 150 5` is the numeric test (0 violations).

*The low-level scan* (this is the method to continue with): `lowlevel.py STATE.json PMAX OUT.json`
reduces the open classes of a state modulo the level of the primes `≤ PMAX`; then
`step.py OUT.json 1 RES.json 1000000000000000 1 14` scans ALL divisors of that level as family
moduli (no bound) against the few residues. Level 23: 4608 moduli, 241 residues, 25 s — 4 new
classes (moduli 3303720 and 3347190, just above the old bound `m/Q ≤ 10⁶`), covering 6 of the 241
residues = 14552 open classes mod `L` (1.04 %). `step16.py OUT.json RES16.json 1000000000000000 1 2`
for the `16 ∥ k` classes: none. Hence at level 23 nothing more can be found (Statement 22(b)).
Level 31 (`lowlevel.py e_k16.json 31 lev_31.json`): 18432 moduli, 6851 residues, about 10 min on
14 processes (with two other scans running): 66 classes with hits, 46 theorems, 900 residues
covered. Sub-products `lowlevel.py e_k16.json 23+37 …` and `23+43` (PMAX plus extra primes;
9216 divisors, 3–4 min each on 7 processes): 8 and 5 classes, 36 of 1020 and 21 of 900 residues.
The cost grows by a factor 4 per prime (level 37 would be about half an hour). Also measured: the clean-up at the full `L` with moduli `≤ 10⁶` and
MINHITS 1 (`step.py e_k16.json 1 x_min.json 1000000 1 14`, 4 minutes) finds only 12 classes
covering 172 open classes — the MINHITS thresholds of session 2 lost almost nothing; what was
lost is behind the BOUND.

How the new file is made: `python3 gen_extra2.py e_k16.json OUT.lean ROWS.json NEW1.json [NEW2.json …]`
writes the theorems of the rows that the `NEW*.json` (outputs of `step.py`) have in addition to
`e_k16.json`. Test with `leanfile.py ../lean OUT.lean` first, then write to
`../lean/FiveOverN/Extra2.lean`. The WARNINGS of session 5 below apply to `Extra2.lean` in the same
way (never regenerate `Classes*.lean` from a json that contains these rows without deleting
`Extra*.lean`; `Sieve.lean`/`Stewart.lean` do not know the new theorems, their statements stay
true). `compose.py e_k16.json ROWS.json` counts the theorems by family (for result.md Section 4);
`images.py` counts the residues of the open classes at each level.

Assessment after session 6: at this `L` the score can still be moved by a few per cent of the
open share with more scans of this kind (each sub-product gave between 0.5 % and 13 % of its
residues), not by orders of magnitude; orders of magnitude need new primes (decision record of
sessions 3–5 below: not worth it). Mathematically the picture is now closed in one respect: what
polynomial identities can do at a given even modulus is exactly what the integer families do
(Statement 21), and at the levels 23 and 31 that has been carried out to the end (Statement 22).
Still open and worth a session: a referee pass on the proof of Statement 21 (it was written and
re-read by one author in one sitting, and tested numerically, but not refereed independently).

## Session 5 in one paragraph

**The scored theorem set changed: 2545 theorems, 1404129 open classes** (was 2543 / 1406251), same
`L`; coprime uncovered share 1.3066e-14. The two new theorems `mod_785400_378421` and
`mod_43141560_24053401` are in the NEW file `lean/FiveOverN/Extra.lean` (generated by
`python3 gen_extra.py d_37_31_3_41.json e_k16.json ../lean/FiveOverN/Extra.lean`, imported by
`FiveOverN.lean` — keep the line `import FiveOverN.Extra`). They come from a gap in `step.py`
(result.md Statement 20): family I-cdk with `16 ∥ k` has period `5cdk/2`, which can divide `L`,
but `step.py` files the class under `5cdk` (contains `2⁴`, never divides `L`). `step16.py PREV.json
OUT.json [BOUND] [MINHITS] [NPROC]` generates exactly these classes (1 minute for BOUND 2·10⁸: 6174
moduli, two classes with hits, 1836 and 286). `e_k16.json` = `d_37_31_3_41.json` + the two rows, with
the new `todo`.

**WARNINGS.** (1) `gen.py e_k16.json …` would write the two theorems into `Classes*.lean` as well
and the build would BREAK (duplicate names with `Extra.lean`). Either keep regenerating `Classes*`
from `d_37_31_3_41.json` (the current state), or use `e_k16.json` and then delete `Extra.lean` and
its import line. (2) `gen_sieve.py`/`gen_stewart.py` read only `Classes*.lean` + `Results.lean`, so
`Sieve.lean`/`Stewart.lean` (not regenerated in session 5) do not know the two new theorems; their
statements stay true, the lists `open_m` of the last three levels are no longer minimal (95, 210,
258 entries; with `mod_785400_378421` the true counts are 93, 207, 254). If you regenerate them
after moving the new theorems into `Classes*`, the name `solvable_below_1920538621` and the list
sizes in result.md Statement 18 may change. (3) If the theorem set changes, redo Statement 17:
`score3.py ../lean --no-axioms --all`, `solve_all.py 14`, `verify_all.py` (done in session 5 for the
new set: `COMPLETE`, 1404128 residues, largest `a` 159).

New checks (session 5), all run on the final state: `stmt_check.py ../lean` (asks Lean, for every
theorem named `mod_M_r`, whether it proves exactly `∀ n, 2 ≤ n → n % M = r → Solvable n`; also
`r < M`, distinct names, single `namespace FiveOverN`; prints `STATEMENTS OK`; 30 s) — nobody had
checked the statements against the names before; `ax_check.py ../lean` (like the axiom check of
`score3.py` but writes its temporary file into `py/`, not into `lean/`: a stray `AxCheck.lean` in
`lean/` at the moment a session is killed would be a file that `FiveOverN.lean` does not import; use
this one and `score3.py --no-axioms`); `build.py ../lean` (`lake build`, rc and time);
`leanfile.py ../lean FILE` (`lake env lean FILE`, to test a generated file outside the project
before installing it); `check20.py` (numeric check of Statement 20(a)); `one_open.py ../lean KMAX`
(open classes of the multiples `278460·k`: none but `k = 1` has a single open class; pipe through
`tail -17`, it prints one line per `k`).

How to change the theorem set without risk when a session can be killed at any time: test the new
file with `leanfile.py` from `py/` first, install it as ONE new small file plus one import line (the
build is then broken for seconds at most, not minutes), `build.py`, then the checks. Never leave
`gen.py` half-run near the end of a session.

Decision record on more factors (sessions 3, 4, 5 agree): not worth it. One more prime gains a
factor 5–7 in a share of 1.3e-14 and multiplies the open classes by about 10 (14 million; `step.py`
and any exact scorer get slow); `5³` gains a factor 1.7 for 3 times the open classes. What paid in
session 5 was looking for classes MISSED at the same `L` (no growth). Ideas of that kind still
open: (a) polynomial solutions whose parameters have non-integer rational coefficients (result.md
Section 6; Statement 14(a) allows them, `step.py` does not generate them — example `2 mod 5` with
`d = (t+1)/2`; I do not know whether this can happen on a class coprime to `L`); (b) the BOUND of
`step.py` is applied to `5cdk` although for `8 ∥ k` the period is `5cdk/4` and for `4 ∥ k` it is
`5cdk/2` (only matters for moduli just above BOUND); (c) classes dropped by MINHITS (3, 4, 4, 30 at
the steps 37, 31, 3, 41): a `Q = 1` run of `step.py` on the final state with a lower MINHITS would
add many theorems for a few per cent of the open classes.

## Session 4 in one paragraph

(Numbers in the paragraphs below are those of sessions 2–4, before the two theorems of session 5.)
The scored theorems `mod_M_r` were NOT changed (still the session-2 state: 2543 theorems, 1406251 open
classes, coprime uncovered share 1.3086e-14). Session 4 added two GENERATED Lean files that make the
counting Lean-checked (they do not count for the score; no theorem in them is named `mod_M_r`):

- `lean/FiveOverN/Stewart.lean` (from `py/gen_stewart.py ../lean`, builds in 5 s):
  `solvable_of_mod_278460_ne_one : ∀ n, 2 ≤ n → n % 278460 ≠ 1 → Solvable n`.
- `lean/FiveOverN/Sieve.lean` (from `py/gen_sieve.py ../lean 23`, builds in 8–10 s, 1.2 GB peak):
  generic lemma `Sieve.step` and, for the nine levels `m = 8, 216, …, 281097016200` (prime powers of
  `L` up to 23), `open_m : List Nat` (given in chunks `open_m_k` of 32 entries) and
  `Sieve.sieve_level_m : ∀ n, 2 ≤ n → memB open_m (n % m) = false → Solvable n`; plus
  `Sieve.solvable_below_1920538621 : ∀ n, 2 ≤ n → n < 1920538621 → Solvable n`.
  The finite checks are `decide +kernel` (kernel evaluation, NO `native_decide`); axioms of the three
  headline theorems printed with `lake env lean ../py/axioms_stewart.lean`: only the allowed three.
  PMAX = 29 also works (1216 open, `solvable_below_4483206001`) but costs 41 s and 2–5 GB peak memory
  (5 GB with one big check, 1.9 GB with chunks of 32, 2.8 GB with chunks of 8: the memory is NOT
  released between declarations); PMAX = 31 compiled without error in 9 min 57 s (7086 open). I
  installed PMAX = 23 on purpose: these theorems do not count, so they must not endanger the build
  (a `Classes` file needs 0.6 GB, `Stewart.lean` 1.06 GB; measure with `py/mem_time.py`).
- `result.md`: Statement 18 (these Lean theorems, with the proof idea), Statement 19 (density zero,
  paper proof from Statement 15), summary/open sections updated.

**WARNING for whoever changes the theorem set:** both files refer to the theorems `mod_M_r` by name
(all those with modulus dividing `278460` resp. `281097016200`). If `gen.py` is run with another
`.json` and one of these theorems disappears, the BUILD BREAKS and nothing counts. After every
`gen.py` run: `python3 gen_stewart.py ../lean`, `python3 gen_sieve.py ../lean 23`, `lake build`, then
`python3 simulate_scorer.py` (or delete the two files and their two import lines in `FiveOverN.lean`).
`FiveOverN.lean` must keep the lines `import FiveOverN.Families`, `import FiveOverN.Stewart`,
`import FiveOverN.Sieve` (every file has to be imported).

New scripts (session 4): `gen_stewart.py`, `gen_sieve.py LEAN PMAX [OUTFILE]`, `sieve_info.py ../lean`
(sizes, φ, smallest entries of the lists `open_m`), `simulate_scorer.py` (copies `lean/` without
`.lake` to a temp dir, restores the three given files from git, `lake build` from scratch, checks that
every `.lean` file was built: 83 s wall on 16 cores, 0 warnings).

Kernel speed facts (Lean 4.33.1): `decide +kernel` on a structurally recursive `Bool` function costs
about 30 µs per test `Nat.beq (r % M) ρ || …` (no sharing: the argument `o + m * j` is substituted
unevaluated into every test). 13923 iterations × ~9 tests: 4 s. A loop over all 278460 residues × ≤ 44
tests ran into the heartbeat limit after 2.5 min (hence the reduction to `n ≡ 1 mod 20` in
`Stewart.lean`). Sieve level 29 (7482 lifts × ≤ 92 tests, plus a linear `memB` scan of 1216 entries for
each open lift): 35 s. Level 31 (37696 lifts × ≤ 227 tests, `memB` over 7086 entries): about 9 min
(tested outside the project with `gen_sieve.py ../lean 31 ../py/Test.lean`, then
`lake env lean ../py/Test.lean`; the test files were deleted). To go further
one would need: (1) the open lifts given per `o` as a sorted list of `j` (no quadratic `memB`),
(2) theorems ordered by hit frequency, one bit mask per modulus (`Nat.testBit`) instead of one test
per theorem, (3) one file per level or per chunk so that lake checks them in parallel and each
process stays small (the `chk_m_k` lemmas are independent of each other), (4) finding out why the
kernel keeps the memory. `rcases` with 40 alternatives + `omega` on 13-digit literals is no problem.
Harness facts: `bash script.sh`, `sed -i … && …`, `/usr/bin/time … | grep` and long heredocs are
refused; Python scripts written with the file tool and run as `python3 ../py/x.py args` always work.
The Write tool refuses to overwrite a file that a script has changed since it was last read (read it
again first) — I lost one test run to that (the old generator ran).

## Session 3 in one paragraph (read this first)

The Lean residue-class theorems were NOT changed in session 3 (still the session-2 state below: 2543
theorems, 1406251 open classes, coprime uncovered share 1.3086e-14; `lake build` and `score3.py` with the
axiom check were run again at the start: ok, `bad: 0`). I decided not to add factors: one more factor
gains a factor 2–7 in a share that is already 1 − 1.3·10⁻¹⁴ and multiplies the number of open classes
(and the load on the unknown official scorer) by 3–10. Instead the session went into mathematics and
checks, all in `result.md` Section 5:

- Statement 14 (new, full proof): a polynomial solution on a class `r mod M`, `gcd(r, M) = 1`, has
  polynomial parameters (one of the seven families) and is valid down to `n = r`; so NO polynomial
  identity exists on any class `1 mod M`. This closes "idea 5(a)" below. An independent referee pass
  (sub-agent) was requested on Statements 10, 11, 14–16; see the log for what it found.
- Statement 15 (new, full proof): `n + 1` has a divisor `≡ 4 (mod 5)` ⇒ `n` solvable; hence the provable
  share tends to 1 (Dirichlet). Closes "idea 5(b)" in a weak (slow) form.
- Statement 16 (new): prime `n ≠ 5` solvable ⇔ `5abcd = a + b + cn` or `5abcd = c + (a + b)n` solvable.
- Statement 17 (new, computation): every `2 ≤ n ≤ L = 774761126061499176600` is solvable: all 1406250
  open residues `r > 1` have explicit solutions (`a = 5x − r ≤ 159`), verified independently.
- `lean/FiveOverN/Families.lean` (new, hand-written, imported by `FiveOverN.lean`): `typeII`, `typeI`,
  `famII3`, `solvable_of_dvd_succ`, `famI1`, `famIIabe`, `famIIbde`, `famIk`, `famI2`,
  `not_solvable_one`. None is named `mod_M_r`, so they do not count for the score; they make
  Statements 5–9 (all seven families in general form), 15(a), 16 ("if") Lean-checked. With them a class
  theorem could be a one-liner (`exact famII3 n b c d (by omega) … (by omega)`), which might build
  faster than the explicit polynomial witnesses that `gen.py` writes — not tried.
  `gen.py` does not touch this file (it only rewrites `Classes*.lean`); `FiveOverN.lean` must keep the
  line `import FiveOverN.Families`. Axioms checked with `lake env lean ../py/axioms_families.lean`.

New scripts in `py/` (session 3):

- `score3.py ../lean --no-axioms --all` — additionally writes `uncovered_all.txt` (all open residues,
  sorted, 30 MB).
- `solve_all.py [NPROC] [LIMIT]` — explicit solution for every open residue `> 1` → `all_solutions.txt.gz`
  (lines `r a d1 d2`, 21 MB); 30 s on 14 cores. `verify_all.py` — independent check of that file against
  `uncovered_all.txt` (15 s); must print `COMPLETE`.
- `solve_small.py`, `verify_small.py ../lean` — the same for the 2000 smallest (`uncovered.txt`), with full
  factorisation (Miller–Rabin + Pollard rho) and a random spot check that numbers outside the list are
  covered by a theorem (60000 samples, 0 failures).
- `check14.py`, `check16.py` — numeric sanity checks for Statements 14–16.
- If the theorem set changes, Statement 17 has to be redone: `score3.py --all`, `solve_all.py`,
  `verify_all.py` (one minute in total), and the numbers in `result.md` updated.

Harness facts learned: long heredoc commands and commands with `( … )` groups are rejected; write
scripts with the file tool and run them as plain commands. `date` showed that tool calls are fast; the
whole session took far less wall time than it felt.

## State at the end of session 2 (installed in `lean/`, built, axiom-checked, counted)

- Source: `py/d_37_31_3_41.json` (chain `1,4,3,3,7,13,17,23,19,43,29,5,7,11,47,2,1,37,31,3,41`).
- `L = 774761126061499176600 = 2³·3³·5²·7²·11·13·17·19·23·29·31·37·41·43·47`, `φ(L) = 107462538999889920000`.
- 2543 theorems (`Classes01..22.lean` + `mod_5_0`), `lake build` 42 s wall on 16 cores (about 5 min CPU).
- `score3.py ../lean`: `theorems: 2543, axiom lines: 2543, bad: 0, lean rc: 0`; open classes 1406251, all
  coprime to `L`; uncovered fraction `1.8151e-15` of all classes, `1.3086e-14` of the coprime classes.
- `check_small.py ../lean`: 44 theorems with modulus | 278460, only residue 1 uncovered mod 278460.

Smaller verified states to fall back on (same pipeline: `gen.py X.json ../lean/FiveOverN/Classes.lean`,
`lake build`, `score3.py ../lean`): `d_37_31_3.json` (L = 18896612830768272600, 263521 open, 1634 thms,
coprime uncovered 9.8e-14), `d_37_31.json` (185043 open), `d_37.json` (46081 open),
`c_clean.json` (session-1 modulus L = 5491605007488600, 15217 open, 605 thms), `b_47_2.json` (session 1
final: 21547 open, 552 thms), `found.json` (L = 278460, 1 open, 44 thms).

RISK (unchanged, cannot be resolved from inside): the official scorer has to compute the share modulo
`L = lcm` of all moduli. If it enumerates naively it cannot handle any of the states beyond `found.json`;
if it refines level by level testing every lift against every modulus (like the old `score2.py`) it is slow
already for a few 10⁵ open classes × 10³ moduli. I assumed a scorer that is exact and efficient or that
samples. More factors make `L`, the number of theorems and the number of open classes bigger.

## Layout

- `lean/FiveOverN/Key.lean` — hand-written general lemmas `key`, `keyI`, `keyII` (Statements 1–3).
- `lean/FiveOverN/Classes.lean` + `ClassesNN.lean` — GENERATED by `py/gen.py` (120 theorems per part file so
  that lake builds in parallel; `Classes.lean` only imports the parts; `gen.py` deletes stale parts).
- `lean/FiveOverN/Results.lean` — given example `mod_5_0` (kept; `gen.py` skips `mod_5_0`).
- `lean/FiveOverN/Families.lean` — hand-written (session 3): the seven families in general form.
- `lean/FiveOverN/Stewart.lean`, `lean/FiveOverN/Sieve.lean` — GENERATED (session 4) by
  `py/gen_stewart.py`, `py/gen_sieve.py`; they depend on the names of the theorems in `Classes*.lean`
  (see the WARNING in the session-4 paragraph).
- `py/step.py PREV.json Q OUT.json [BOUND] [MINHITS] [NPROC]` — **the search to use** (session 2). Adds the
  factor `Q` (a prime, new or already in `L`; `Q = 1` = clean-up at the same `L`). It GENERATES all classes
  `(m, rho)` of the seven families for every modulus `m | L·Q` that contains the full `Q`-part and has
  `m/Q ≤ BOUND`, and finds the open lifts they hit through a dictionary of the open residues mod `m/Q`.
  A class becomes a theorem if it covers at least MINHITS not yet covered lifts. Cost: (number of open
  classes) × (number of such moduli, about 2000–10000) dictionary operations, parallel over the moduli.
  Timings (14 processes): 15217 open → 4 s; 46081 → 10 s; 263521 open, 10555 moduli → 80 s.
- `py/explore3.py PREV.json BOUND MINHITS q1,q2,...` — ratio table for candidate next factors (runs `step.py`
  for each, output `x_try.json` is overwritten). Prints rho = open/lifts, growth of the number of open
  classes, and eff = log(1/rho)/log(growth).
- `py/score3.py ../lean [--no-axioms] [--nproc N]` — exact independent scorer (reads theorem names only,
  refines prime by prime with dictionaries, parallel) + `#print axioms` on every theorem (must print
  `bad: 0`). 30 s for the current state without axioms, 90 s with. Writes `py/uncovered.txt` (the 2000
  smallest open residues when there are more than 50000).
- `py/gen.py X.json ../lean/FiveOverN/Classes.lean` — writes the Lean theorems, plus `mod_p_0` for every
  prime `p | L` (from a brute-force solution of `5/p`).
- `py/check_small.py ../lean` — checks the `278460` claim by enumeration; solves the smallest open residues.
- Session-1 tools, superseded: `search.py`, `search2.py`, `search3.py` (per-class search, slow),
  `score.py`, `score2.py` (slow for many open classes; `score3.py` imports its reader and axiom check),
  `explore.py`, `explore2.py`.

Pipeline for one more factor `q` (run the steps one by one; this harness refuses many compound shell
commands, loops with variables, subshells; `cd` into `lean`/`py` in a separate plain command):

    cd py
    python3 explore3.py d_37_31_3_41.json 300000 30 5,67,59,53      # optional, slow at this size
    python3 step.py d_37_31_3_41.json 5 e_5.json 1000000 30 14
    python3 gen.py e_5.json ../lean/FiveOverN/Classes.lean
    cd ../lean ; lake build
    cd ../py ; python3 score3.py ../lean
    python3 check_small.py ../lean

Lean facts (4.33.1, no Mathlib): `omega` proves the linear side conditions; `grind` proves the
polynomial identities (degree 2 in `t`, also for the quadratic family I-cdk). About 120 ms per theorem.
No numpy/sympy on this machine (pure Python only); 16 cores, 62 GB.

## Mathematical notes

Two solution shapes for prime `n` (result.md Statement 10, now with full proof) and exactly seven
polynomial families (Statement 11, proof by degree counting):

- II3    `(b,c,d)` fixed: `n ≡ -b/c (mod 5bcd-1)`                      (modulus ≡ 4 mod 5, not divisible by 5)
- II-abe `(a,b,e)` fixed, `e | a+b`: `n ≡ -e (mod 5ab)`                  K kinds (0,a),(0,b), a_K = e
- II-bde `(b,d,e)` fixed: `n ≡ -e - 5b²d (mod 5bde)`                     K kinds (0,b),(2,bd), a_K = e
- I1     `(a,b,e)` fixed, `e | a+b`: `n ≡ -1/e (mod 5ab)`
- I2     `(b,d,e)` fixed, `e | 5b²d+1`: `n ≡ -1/e (mod 5bd)`
- I-bck  `(b,c,k)` fixed: `n ≡ -k (mod 5bc)`, `n ≡ -c/b (mod k)`          K kinds (0,c),(1,b), a_K = k
- I-cdk  `(c,d,k)` fixed: `n ≡ -k (mod 5cd)`, `n² ≡ -5c²d (mod k)`        K kinds (0,c),(3,cd), a_K = k
  (the only family that is quadratic in `n`; session 1 did not have it as a family, only through the
  constant-`a` search with `a < AMAX`).

"K kinds" refers to `gen.theorem(M, r, a, k1, e1, k2, e2)`: divisor kinds 0..3 = `e`, `e·n`, `x/e`,
`(x/e)·n` of `n·x`, `x = (n + a)/5`. `step.py classes(m)` is the single place where the families are
enumerated; `gen.py` asserts the divisibility conditions again and Lean checks everything.

Why `1 mod L` resists: Statement 13. A theorem `mod_M_1` would need an argument that fails at `n = 1`;
by Statement 11 there is no further polynomial family of type I/II to try.

Session 1 missed many classes because its per-class search had limits (AMAX etc.); generating the
families by modulus is complete up to BOUND/MINHITS: the clean-up alone (`Q = 1`, BOUND 3·10⁶) reduced the
session-1 state from 21547 to 15217 open classes with 53 theorems.

Ratios measured in session 2 (rho = share of lifts staying open; growth = factor in the number of open
classes; eff = log(1/rho)/log(growth); BOUND 300000):

    base c_clean.json (15217 open), MINHITS 3
    q:     37    31    41    67    59    53    89    61    79    139   149   71    109
    rho:   .089  .169  .160  .193  .208  .228  .245  .322  .384  .398  .428  .429  .430
    eff:   2.08  1.10  0.99  0.65  0.63  0.60  0.46  0.38  0.28  0.23  0.20  0.25  0.22
    prime powers:  3: .588 (eff .93)   5: .568 (.54)   13: .690   11: .785   19: .889   23: .896
                   2: .926   29: .931   17: .948   7: .962

    base d_37_31_3.json (263521 open), MINHITS 6
    q:     41    67    59    53    5     13    11    3     2
    rho:   .143  .155  .177  .196  .593  .703  .790  .918  .945
    growth 5.7   10.2  10.3  10.2  3.0   9.1   8.7   2.8   1.9

Actual steps taken: 37 (BOUND 10⁶, MINHITS 3): 15217 → 46081 open (+349 thms); 31 (MINHITS 4): → 185043
(+599); 3 (MINHITS 4): → 263521 (+79); 41 (MINHITS 30): → 1406251 (+908).

## Ideas for the next sessions

1. More factors with `step.py`. Candidates from the table: 5 (growth 3, rho .59), then 67, 59, 53
   (rho .15–.2 but growth 10 → 14 million open classes: too many for pure Python lists; the dictionaries
   of 14 workers on 1.4 million open classes already need several GB). Each step multiplies the uncovered
   share by rho only, so the gain per step is a factor 2–7; decide first whether that is worth the risk
   with the unknown scorer (see RISK above).
2. Primes 73..137 were measured at the very end of session 2 on `c_clean.json` (BOUND 300000, MINHITS 3)
   and none is exceptional like 37 (eff 2.08):
       q:    73    83    97    101   103   107   113   127   131   137
       rho:  .237  .225  .360  .443  .371  .290  .418  .341  .552  .517
       eff:  .51   .51   .29   .22   .27   .36   .23   .29   .14   .16
   So the best remaining new primes are 67, 59, 53, 83, 73 (rho about 0.15–0.24), each at the price of a
   factor 10–18 in the number of open classes.
3. Estimate ratios for a big base on a random sample of the open classes (hits are per class, so the
   sample ratio is unbiased) instead of the full `explore3.py`.
4. Fewer theorems for the same coverage: the greedy selection in `step.py` sorts by hit count once; a real
   greedy set cover, or a higher MINHITS at the early levels, would shrink the 2543 theorems.
5. Mathematics: (a) DONE in session 3 (Statement 14). (b) DONE in a weak form (Statement 15: the share
   tends to 1, but along the slow chain of the primes `≡ 4 mod 5`; a quantitative rate for the real
   chain is not attempted). (c) still nothing for a whole class `n ≡ 1 (mod L)`; by Statement 14 it
   cannot come from polynomial identities. Still open and possibly nice: (d) the exact list of classes
   `r mod M` with a polynomial solution (guess: finite unions of subclasses lying in family classes —
   note the example `n ≡ 2 (mod 5)`: `((n+3)/5, n(n+3)/10, n(n+3)/5)` is ONE polynomial solution on the
   whole class although the II-abe class of `(a,b,e) = (1,2,3)` is only `n ≡ 7 (mod 10)`);
   (e) extending Statement 17 beyond `L`: each further block `(k−1)L < n ≤ kL` needs 1406251 more
   explicit solutions = 30 s and 21 MB (`solve_all.py` would need an offset parameter; not done).
7. Every open residue `r > 1` has a solution with `a = 5x − r ≤ 159` and smooth divisors. So each open
   class is "locally easy"; what is missing for a class theorem is only that the family modulus (which
   contains `a` and the divisors used) divides `L`. A cleverer choice of the next factors could use the
   moduli that occur most often among these 1.4 million individual solutions (statistics not done).
6. A parametric Lean theorem per family (e.g. `∀ b c d, (c*n + b) % (5*b*c*d - 1) = 0 → Solvable n`) would
   make each class theorem a one-liner and is a nicer mathematical statement, but does not change the score.
   (DONE in session 3 as `Families.lean`; the one-liner rewrite of the class theorems was not tried.)
8. (Session 4) The Lean-checked count (`Sieve.lean`) stops at the prime 23. To push it to 29, 31, …
   without build risk it needs the speed-ups listed in the session-4 paragraph at the top (sorted
   lists of open `j` per class instead of `memB`, bit masks per modulus, one small file per chunk).
   Only worth it for the write-up; it does not change the score. A cheap variant that IS possible
   now: `gen_sieve.py ../lean 29` (41 s, about 2 GB) if one decides that this build cost is harmless.
9. (Session 4) My view of the score after four sessions: it is saturated for practical purposes
   (uncovered coprime share 1.3e-14; each further prime gains a factor 2–7 and multiplies the open
   classes by 3–10, see RISK). Sessions 3 and 4 therefore went into proofs and checks. Things still
   worth doing: idea 5(d); a Lean proof of Statement 10 (the classification for prime `n` needs
   gcd/prime lemmas that core Lean without Mathlib does not have ready-made — expect work);
   a referee pass on Statements 18–19 of `result.md` (19 is short; 18 is Lean).

## Log

### Session 1 (2026-11-21, 14:34 to about 15:12)

- Built lemmas, search (`search*.py`), generator, scorers. Reproduced "all n ≢ 1 mod 278460" (44 theorems).
- Extended the chain to `L = 5491605007488600` (`b_47_2.json`): 21547 open classes, 552 theorems,
  coprime uncovered share 2.6e-11.

### Session 2 (2026-11-21, 15:13 to about 15:40)

- Verified the session-1 state (build ok).
- Wrote `step.py` (generate all seven families by modulus), `explore3.py`, `score3.py`; `gen.py` now splits
  the output into part files.
- Clean-up at the session-1 modulus: 21547 → 15217 open. Then factors 37, 31, 3, 41 (numbers above).
- Final: `d_37_31_3_41.json` installed; `lake build` ok (29 jobs, 42 s); `score3.py`:
  `theorems: 2543, axiom lines: 2543, bad: 0, lean rc: 0`, 1406251 open, coprime uncovered 1.3086e-14.
- `result.md` rewritten: new Statements 9 (four K sub-families), 10 (classification for prime n, full
  proof), 11 (exactly seven polynomial families, full proof), 12 (coverage), 13 (class of 1).
- `c_59.json` (59 on top of `c_clean.json`: 183995 open) was a test and is not part of the chain used.

### Session 3 (2026-11-21, 15:35 to about 16:00)

- Start: `lake build` ok; `score3.py ../lean`: `theorems: 2543, axiom lines: 2543, bad: 0, lean rc: 0`,
  1406251 open (same as session 2).
- Added `lean/FiveOverN/Families.lean` (7 general lemmas), build ok (30 jobs), axioms ok.
- `result.md`: new Section 5 (Lemma A, Lemma B, Statements 14–17), summary and "open" updated.
- Statement 17 computation: `solve_all.py`: `residues > 1: 1406250, solved: 1406250, failed: 0, largest a
  used: 159, fallback used: 0`; `verify_all.py`: `COMPLETE`.
- No change to `Classes*.lean`, no new factor (see the paragraph at the top for the reason).
- Referee pass by a sub-agent on Statements 10, 11, 14, 15, 16 (by hand, it could not run code): no
  real error in the chain. Its points were all applied to `result.md`: "prime `n ≠ 5`" in the sentence
  after Statement 10 and in the summary; `5bcd − 1 ≠ 0` in Statement 11 (II); 14(c) for any
  representative `r ≡ 1`; the parameters of 14(a) are integers only on an infinite set (example
  `n = 5t + 2`, `d = (t+1)/2`); "positive divisor" in 15(a); the periodicity sentence in 15(b).
- After the three extra lemmas (`famIIbde`, `famIk`, `famI2`): `lake build` ok (30 jobs), axioms of all
  ten lemmas in `Families.lean` are the three allowed ones. `lake clean` + `lake build` from scratch was
  run once in this session (ok, no warnings).
- End of session 3 at about 15:58; about 20 minutes of the 45 were left unused on purpose (nothing
  left that was worth the risk; see "Ideas" 5(d), 5(e), 7 for what could be done next).

### Session 4 (2026-11-21, 15:57 to about 16:27)

- Start: `lake build` ok (cached). No change to `Classes*.lean`, `Key.lean`, `Families.lean`.
- `Stewart.lean`: first attempt (kernel loop over all 278460 residues) hit the kernel heartbeat limit
  after 2.5 min; with the reduction to `n ≡ 1 (mod 20)` (13923 residues) it builds in 5 s.
- `Sieve.lean`: worked at once for the levels up to 49; PMAX 29 built in 41 s but needed 5 GB;
  chunked checks: 1.9 GB; installed PMAX 23 (10 s in `lake build`, 1.2 GB). PMAX 31 test: 9 min 57 s.
  The numbers of open classes found by the Lean kernel (2, 24, 14, 44, 111, 100, 95, 210, 258 and,
  in the tests, 1216 and 7086) are exactly the level counts of `score3.py`.
- Final state: `lake build` ok (32 jobs); `python3 simulate_scorer.py`: the three given files
  unchanged, from-scratch build `lake rc 0`, 48 s, `warnings: 0 errors: 0`, 29 source files = 29 built
  modules; `score3.py ../lean`: `theorems: 2543, axiom lines: 2543, bad: 0, lean rc: 0`, uncovered
  1406251 (1.8151e-15 of all, 1.3086e-14 of the coprime classes) — the same as in sessions 2 and 3;
  `lake env lean ../py/axioms_stewart.lean`: the three allowed axioms for
  `solvable_of_mod_278460_ne_one`, `Sieve.sieve_level_281097016200`,
  `Sieve.solvable_below_1920538621`, `Sieve.step`.
- `result.md`: Statements 18 and 19 added; intro, summary, the note after Statement 12 and Section 6
  updated. Statement 17 was NOT redone (the theorem set is unchanged, so it stands).
- Nothing was committed to git (nobody asked for it).

### Session 5 (2026-11-21, 16:25 to about 16:50)

- Start: `simulate_scorer.py` ok (48 s, 29 files), `score3.py --no-axioms`: 1406251 open (unchanged).
- New check `stmt_check.py`: all 2543 theorems have exactly the required statement (`STATEMENTS OK`).
- `one_open.py`: no multiple `278460*k` (k | L/278460, 1 < k <= 3000) with a single open class.
- Found the gap of `step.py` for family I-cdk with 16 || k (result.md Statement 20); `step16.py`:
  BOUND 3e5: 0 classes with hits; 5e6: 1 (785400, 378421; 1836 hits); 2e8: 2 (43141560, 24053401;
  286 hits). Installed both as `lean/FiveOverN/Extra.lean` (+ import line in `FiveOverN.lean`).
- Final state, all run AFTER the change: `build.py`: ok (33 jobs); `simulate_scorer.py`: three given
  files unchanged, `lake rc 0`, 51 s, `warnings: 0 errors: 0`, 30 source files = 30 built modules;
  `stmt_check.py`: `theorems named mod_M_r: 2545 distinct: 2545`, `STATEMENTS OK`; `ax_check.py`:
  `declarations asked: 2548, answers: 2548, bad: 0` (all three allowed axioms; includes the three
  headline theorems of `Stewart.lean`/`Sieve.lean`); `score3.py ../lean --no-axioms --all`:
  `theorems: 2545`, uncovered 1404129 (1.8123e-15 of all, 1.3066e-14 of the coprime classes), level
  counts 2, 24, 14, 44, 111, 100, 93, 207, 254, 1205, 7049, 21311, 139507, 335317, 1404129;
  smallest uncovered unchanged (1, 249614150385601, ...); `solve_all.py 14` + `verify_all.py`:
  `solutions verified: 1404128 of 1404128`, `COMPLETE`, largest `a` 159; `check20.py`: ok.
- `result.md`: header, summary, Section 4, Statements 12, 17, 18 (note), 19 (remark) updated to the
  new numbers; Statement 20 added; Section 6 has two new open points.
- `Sieve.lean`/`Stewart.lean` NOT regenerated (see WARNING (2) at the top). Nothing committed to git.
- Harness facts: `cmd; echo "rc $?"`, `sleep N; cmd` and heredocs containing braces next to quotes
  are refused too; small helper scripts (`build.py`, `leanfile.py`) avoid all of that.

### Session 6 (2026-11-21, 16:45 to about 17:25)

- Start: `simulate_scorer.py` on the session-5 state: ok (45 s, 30 source files = 30 built modules).
- Statement 21 (completeness; paper proof, all seven families) + `check21.py`: 13232 full classes
  found, 0 violations on odd `n`.
- Measurement at full `L`, moduli `≤ 10⁶`, MINHITS 1: 12 classes, 172 open classes (`x_min.json`).
- Low-level scan at level 23 (`lev_23.json`, `lev_23_out.json`): 4 new classes; installed as
  `lean/FiveOverN/Extra2.lean` (+ import line). INTERMEDIATE state, fully checked at 17:02:
  `build.py` ok (34 jobs); `stmt_check.py`: 2549 theorems, `STATEMENTS OK`; `ax_check.py`:
  `declarations asked: 2552, answers: 2552, bad: 0`; `score3.py ../lean --no-axioms --all`:
  `theorems: 2549`, uncovered 1389577 (1.7936e-15 of all, 1.2931e-14 of the coprime classes), level
  counts 2, 24, 14, 44, 111, 100, 93, 207, 248, 1186, 6973, 21029, 137668, 332196, 1389577.
- Scans at level 31, `23+37`, `23+43` (see the paragraph at the top). `Extra2.lean` regenerated at
  17:10 with 63 theorems (inputs `lev_23_out.json lev_31_out.json lev_23_37_out.json
  lev_23_43_out.json x_min.json`; the rows are in `rows_s6.json`).
- FINAL state, all run AFTER that change (17:10–17:12): `leanfile.py` on the test copy: rc 0;
  `build.py`: ok (34 jobs); `score3.py ../lean --no-axioms --all`: `theorems: 2608`, uncovered
  1253704 (1.6182e-15 of all, 1.1666e-14 of the coprime classes), level counts 2, 24, 14, 44, 111,
  100, 93, 207, 248, 1074, 6128, 18790, 123949, 300861, 1253704; smallest uncovered unchanged
  (1, 249614150385601, …); `stmt_check.py`: `theorems named mod_M_r: 2608 distinct: 2608`,
  `STATEMENTS OK`; `ax_check.py`: `declarations asked: 2611, answers: 2611, bad: 0` (the three
  allowed axioms); `compose.py e_k16.json rows_s6.json`: 324 II3, 157 I1, 865 I2, K 89/346/373/439,
  largest modulus 8815845720; `images.py`: 235 residues at level 23, 5949 at level 31;
  `solve_all.py 14` + `verify_all.py`: `solutions verified: 1253703 of 1253703`, `COMPLETE`,
  largest `a` 159; `simulate_scorer.py`: three given files unchanged, `lake rc 0`, 49 s,
  `warnings: 0 errors: 0`, 31 source files = 31 built modules.
- `step16.py` on `lev_31.json` (run at 17:11, after the final state): 2 classes NOT installed
  (see "FIRST THING TO DO" at the top).
- `result.md`: Statements 21, 22 added; header, summary, Section 4, Statements 12, 17, 18 (note),
  19 (remark), Sections 6, 7 updated to the new numbers (`upd_result.py`, then by hand).
- `Sieve.lean`/`Stewart.lean` NOT regenerated (their statements stay true; lists not minimal).
  Nothing committed to git.
- Harness facts: `python3 -c "import time; time.sleep(75)" && date` is accepted (a way to wait);
  several background scans at once oversubscribe the 16 cores and slow each other down.

### Session 7 (2026-11-21, 17:19 to about 17:45)

- Start: `build.py` ok on the session-6 state; `leanfile.py ../lean Extra2_next_test.lean`: rc 0.
- 17:21 installed the 82-theorem file (63 + 19 prepared by session 6). Fully checked state
  (2627 theorems, 1223481 open, 1.5792e-15 / 1.1385e-14; `stmt_check.py` `STATEMENTS OK`,
  `ax_check.py` `declarations asked: 2630, answers: 2630, bad: 0`, `verify_all.py` `solutions
  verified: 1223480 of 1223480`, `simulate_scorer.py` rc 0, 31 = 31).
- `step16.py` on `lev_23_37/43/41/47.json` (1536 moduli each): nothing.
- `mkstate.py e_k16.json f_s7.json rows_next.json`; `lowlevel.py f_s7.json 23+31+37 …` (6045
  residues) and `29+37` (3881 residues); `step.py … 1000000000000000 1 7` resp. `… 6`, both
  started 17:21:30: the first finished 17:36:13 (34 classes with hits, 23 theorems, 76 residues),
  the second 17:37:04 (17 classes with hits, 15 theorems, 119 residues); `step16.py` on both
  (3072 moduli each): nothing.
- 17:36 installed 105 theorems (fully checked state: 2650 theorems, 1214648 open, 1.5678e-15 /
  1.1303e-14; all checks ok, `simulate_scorer.py` 47 s).
- 17:39 installed 120 theorems = FINAL state. All run AFTER that change (17:39–17:40):
  `leanfile.py` on the test copy: rc 0; `build.py`: ok (34 jobs); `score3.py ../lean --no-axioms
  --all`: `theorems: 2665`, uncovered 1192837 (1.5396e-15 of all, 1.1100e-14 of the coprime
  classes), level counts 2, 24, 14, 44, 111, 100, 93, 207, 248, 1074, 6126, 18101, 118392,
  289085, 1192837; smallest uncovered unchanged (1, 249614150385601, …); `stmt_check.py`:
  `theorems named mod_M_r: 2665 distinct: 2665`, `STATEMENTS OK`; `ax_check.py`: `declarations
  asked: 2668, answers: 2668, bad: 0` (the three allowed axioms); `solve_all.py 8` +
  `verify_all.py`: `solutions verified: 1192836 of 1192836`, `COMPLETE`, largest `a` 159;
  `simulate_scorer.py`: three given files unchanged, `lake rc 0`, 46 s, `warnings: 0 errors: 0`,
  31 source files = 31 built modules; `exhaust_all.py`: `ALL EXHAUSTED` (residues now 235, 5903,
  980, 873, 2089, 1793, 5950, 3761 at the eight scanned levels); `compose.py e_k16.json
  rows_s7b.json`: 325 II3, 158 I1, 874 I2, K 91/357/385/460, largest modulus 38705675580;
  `compose.py empty_state.json rows_s7b.json` (the 120 alone): 4 II3, 3 I1, 24 I2, K 3/24/26/36.
- Referee pass on Statement 21 (sub-agent, 7 minutes): stands; example replaced, three
  half-sentences added (see the paragraph at the top).
- `result.md`: header, summary, Section 4, Statements 12, 17, 18 (note), 19 (remark), 21 (remark,
  proof clarifications, referee note), 22(c), (d), Sections 6, 7 updated (`upd7.py`, `fill7.py`,
  then by hand). `result_s6_backup.md` in `py/` is the session-6 text.
- `Sieve.lean`/`Stewart.lean` NOT regenerated (their statements stay true; lists not minimal).
  Nothing committed to git.
- (Added in session 8.) Session 7 really ended at about 18:01, with the two extra scans described
  in its paragraph at the top finished and not installed.
- Harness facts: `cmd && grep -n "a\|b" file | cut …` and `cat F && date && ps …` were refused
  ("multiple operations"); `grep -n -e a -e b file | cut -c1-160` alone and
  `python3 x.py && python3 y.py | tail -3 && date` were accepted. Background jobs notify when
  they end; their output file can be read with `cat`.

### Session 8 (2026-11-21, 18:01 to 18:28)

- 18:02 `gen_extra2.py … lev_29_43_s7_out.json lev_23_37_43_s7_out.json` → `Extra2_s8b_test.lean`
  (143 theorems, rows `rows_s8b.json`); `leanfile.py`: rc 0, 13.8 s; installed as
  `../lean/FiveOverN/Extra2.lean`. All run AFTER that change (18:02–18:06): `build.py`: ok
  (34 jobs, 0 warnings); `score3.py ../lean --no-axioms --all`: `theorems: 2688`, uncovered
  1110243 (1.4330e-15 of all, 1.0331e-14 of the coprime classes), level counts 2, 24, 14, 44,
  111, 100, 93, 207, 248, 1074, 6126, 18101, 118392, 264541, 1110243; smallest uncovered
  unchanged (1, 249614150385601, …); `stmt_check.py`: `STATEMENTS OK`; `ax_check.py`:
  `declarations asked: 2691, answers: 2691, bad: 0` (the three allowed axioms); `solve_all.py 4`
  + `verify_all.py`: `solutions verified: 1110242 of 1110242`, `COMPLETE`, largest `a` 159;
  `simulate_scorer.py`: `lake rc 0`, 113 s (two scans were running), `warnings: 0 errors: 0`,
  31 source files = 31 built modules; `exhaust_all.py` (now ten levels): `ALL EXHAUSTED`
  (residues now 235, 5903, 980, 872, 2089, 1793, 5950, 3759, 3165, 3425); `compose.py e_k16.json
  rows_s8b.json`: 325 II3, 158 I1, 882 I2, K 91/360/389/468, largest modulus 38705675580;
  `compose.py empty_state.json rows_s8b.json` (the 143 alone): 4 II3, 3 I1, 32 I2, K 3/27/30/44.
- `result.md` updated to this state (`upd7.py` with new KEEP strings for the session-7 history
  sentences, then by hand; `py/result_s8_before_upd.md` is the text just before `upd7.py` ran).
  This 143-theorem state was an INTERMEDIATE one.
- 18:02 started `step.py lev_29_41_s7.json 1 lev_29_41_s8_out.json 1000000000000000 1 12`
  (finished 18:11:42: 22 classes with hits, 16 new theorems, 95 of 7952 residues) and after it
  the same for `lev_29_47_s7.json` (finished 18:21:38: 46 classes with hits, 36 new theorems,
  342 of 7254 residues); `step16.py` on both level files: nothing.
- 18:22 FINAL install: `Extra2_s8d_test.lean` (195 theorems; `leanfile.py`: rc 0, 12.4 s) copied
  to `../lean/FiveOverN/Extra2.lean`. All run AFTER that change (18:22–18:24): `build.py`: ok
  (34 jobs, `warnings: 0 errors: 0`); `score3.py ../lean --no-axioms --all`: `theorems: 2740`,
  uncovered 1057268 (1.3646e-15 of all, 9.8385e-15 of the coprime classes), level counts 2, 24,
  14, 44, 111, 100, 93, 207, 248, 1074, 6126, 18101, 116942, 260775, 1057268; smallest uncovered
  unchanged (1, 249614150385601, …); `stmt_check.py`: `STATEMENTS OK`; `ax_check.py`:
  `declarations asked: 2743, answers: 2743, bad: 0` (the three allowed axioms); `solve_all.py 14`
  + `verify_all.py`: `solutions verified: 1057267 of 1057267`, `COMPLETE`, largest `a` 159;
  `simulate_scorer.py`: `lake rc 0`, 48 s, `warnings: 0 errors: 0`, 31 source files = 31 built
  modules; `exhaust_all.py` (twelve levels): `ALL EXHAUSTED` (residues now 235, 5903, 980, 872,
  2080, 1774, 5948, 3759, 3165, 3425, 7853, 6907); `compose.py e_k16.json rows_s8d.json`: 325
  II3, 158 I1, 890 I2, K 94/374/400/484, largest modulus 103347047700; `compose.py
  empty_state.json rows_s8d.json` (the 195 alone): 4 II3, 3 I1, 40 I2, K 6/41/41/60.
- `result.md`: `upd7.py` a second time, then by hand (header, summary bullet on Statement 22,
  history line after Statement 12, Statement 22(c), (d), Section 6 last bullet, Section 7 first
  bullet, which also got a sentence on which pair levels paid).
- 18:26 once more, after the last edit of any file in `lean/`: `simulate_scorer.py`:
  `FiveOverN/Solvable.lean unchanged`, `lakefile.toml unchanged`, `lean-toolchain unchanged`,
  `lake rc 0`, 49 s, `warnings: 0 errors: 0`, `source files 31 built modules 31 not built: []`;
  `build.py`: ok; `Extra2.lean` has 195 theorems.
- Stopped at 18:28 with 17 minutes unused on purpose: one more pair-level scan would have ended
  at about 18:36 and left too little time for the install cycle and the write-up; the pairs
  left (all without the prime 29) are expected to give about 1 % each.
- Harness fact: `git -C .. status --short` was refused in this session ("requires approval"),
  alone and joined to `date`; `simulate_scorer.py` prints whether the three given files are
  unchanged, which is what the status was wanted for.
- `Sieve.lean`/`Stewart.lean` NOT regenerated (their statements stay true; lists not minimal).
  Nothing committed to git.
