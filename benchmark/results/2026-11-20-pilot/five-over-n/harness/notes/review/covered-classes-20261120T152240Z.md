# Referee report: `covered-classes` (Thirty-one residue classes solved by polynomial identities)

Reviewed blind from `mh packet covered-classes`, the Lean sources in `lean/`, `code/gen.py` and
`code/identities.json`. I did not read `notes/` (other than my own files below), `journal/`, the git history or
any earlier review.

My scratch files (read-only checks, they write nothing):

- `notes/review/covered-classes-20261120T152240Z-check.py` - my own parser and polynomial arithmetic
- `notes/review/covered-classes-20261120T152240Z-axioms.lean` - the 31 statements written out by hand, the
  definition unfolded, the axioms

## Lean statement, read back

Read before the proof in words.

**The definition.** `FiveOverN.Solvable : Nat → Prop`, and by `Solvable.eq_1`

    Solvable n = ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)

In plain words: `n` is a natural number, and `Solvable n` says there are natural numbers `x, y, z`, each
strictly positive, with `((5·x)·y)·z = n·(y·z + x·z + x·y)` in `Nat`. Edge cases of the types:

- Only `*` and `+` on `Nat` occur. There is no subtraction (nothing truncates), no division, no `%` in the
  definition. So the `Nat` equation is the same as the equation over the integers.
- `x, y, z` are bound by `∃` over `Nat`, which is inhabited, and each is forced `> 0`; the degenerate solution
  `x = y = z = 0` (which would make the bare equation trivially true) is excluded.
- `Solvable 0` is false (the left side is positive, the right side 0) and plays no role: `n ≥ 2` below.
- I checked in Lean that the definition unfolds to exactly this by `Iff.rfl`, and that the numerals and
  operations are the ordinary ones (`(5:Nat)*2*5*70 = 3500` and `7*(5*70+2*70+2*5) = 3500` by `decide`).
  `Solvable.lean` has no notation, instance, macro or attribute; nor do `Results.lean` or `Classes.lean`.

**The 31 theorems.** Each one has the form

    FiveOverN.mod_M_r : ∀ (n : Nat), 2 ≤ n → n % M = r → FiveOverN.Solvable n

with literal numerals `M`, `r`. In plain words: for every natural number `n` with `n ≥ 2` whose remainder on
division by `M` is `r`, `Solvable n` holds. Edge cases:

- `%` on `Nat` with a literal `M ∈ {2,3,5,7,11,13,15,20,35,45,55,65,70,110,130,195,390}`, never `0`, so
  `x % 0 = x` does not arise. In all 31 theorems `0 ≤ r < M`, so `n % M = r` is exactly `n ≡ r (mod M)` for a
  natural `n`; no hypothesis is unsatisfiable through `r ≥ M`.
- Not vacuous: each class contains members `≥ 2` (for `r = 0` the number `M`; for `r ≠ 0` the number `r ≥ 2`
  itself). I instantiated four of them in Lean (`mod_5_2 2`, `mod_70_11 11`, `mod_390_331 331`, `mod_13_0 13`,
  the two hypotheses by `decide`) and got `Solvable 2`, `Solvable 11`, `Solvable 331`, `Solvable 13`.
- The universal quantifier is over all of `Nat`: no bound on `n`, nothing enumerated.
- No definition is used whose text is not shown: the only non-core name in the statements is `Solvable`.

**Comparison with the words.** The statement in words quantifies over "integer `n ≥ 2` with
`n ≡ r (mod M)`": such an `n` is a natural number and, since `0 ≤ r < M`, the congruence is `n % M = r`. The
definition `solvable` in words (positive integers `x, y, z` with `5xyz = n(yz + xz + xy)`) is the Lean
definition literally. The 31 pairs of the statement are exactly the 31 `(M, r)` of the Lean names and of
their hypotheses (checked by script: same set, name agrees with hypothesis in each theorem). I see no
difference between the Lean statements and the statement in words.

**What I ran.**

- `lake build` in `lean/`: "Build completed successfully (6 jobs)". In addition I elaborated the three
  sources directly, `lake env lean FiveOverN/Solvable.lean`, `.../Results.lean`, `.../Classes.lean`: no error,
  no warning (so the result does not rest on a stale build cache).
- `lake env lean ../notes/review/covered-classes-20261120T152240Z-axioms.lean`: all 31
  `example : ∀ (n : Nat), 2 ≤ n → n % M = r → FiveOverN.Solvable n := FiveOverN.mod_M_r` are accepted, and
  `#print axioms` gives for each of the 31 theorems exactly `[propext, Classical.choice, Quot.sound]`. No
  `sorryAx`, no `Lean.ofReduceBool` (no `native_decide`).
- The sources contain no `sorry`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `set_option`, `macro`,
  `notation`, `instance`, `attribute`. `lakefile.toml` has no options; toolchain `leanprover/lean4:v4.33.1`,
  no dependencies (`lake-manifest.json`: `"packages": []`).
- `Results.lean` holds one theorem (`mod_5_0`), `Classes.lean` thirty; `FiveOverN.lean` imports both.

## Statement in my words

There is a fixed list of 31 pairs `(M, r)` with `0 ≤ r < M`: six with `r = 0` (`M = 5, 2, 3, 7, 11, 13`) and
25 with `r ≠ 0`. Claim: for each pair of the list, and for **every** integer `n ≥ 2` with `n ≡ r (mod M)`,
there exist positive integers `x, y, z` (not necessarily distinct) with `5xyz = n(yz + xz + xy)`, that is, with
`5/n = 1/x + 1/y + 1/z`. Quantifiers: for all pairs in the list, for all `n ≥ 2` in the class, there exist
`x, y, z > 0`. Nothing is claimed about `n` outside these classes, and nothing about `n = 0, 1`.

## Attempts to break it

1. **Independent brute force, not using the table.** For every `n` in `2..700` lying in at least one of the
   31 classes (this happens to be all 699 of them) I searched for `x ≤ y ≤ z` with `5/n = 1/x + 1/y + 1/z`
   by the standard bounds (`n/5 < x ≤ 3n/5`, then `b/a < y ≤ 2b/a` for the remainder `a/b`). Outcome: a
   solution for every one; none without. No counterexample.
2. **Smallest member of every class (degenerate `q = 0`, `k = 1`).** For `r ≠ 0` the least `n ≥ 2` of the
   class is `n = r` (`q = 0`), where `x, y, z` are the constant terms; for `r = 0` it is `n = M` (`k = 1`).
   By hand: `(5,2)`: `n = 2`, `(x,y,z) = (1,2,1)`, `1 + 1/2 + 1 = 5/2`. `(5,4)`: `n = 4`, `(2,4,2)`,
   `1/2 + 1/4 + 1/2 = 5/4`. `(70,11)`: `n = 11`, `(5,4,220)`, `44/220 + 55/220 + 1/220 = 100/220 = 5/11`.
   By script, exactly with fractions, for all 31 rows and `q = 0..399` (`k = 1..399`). Outcome: all hold.
3. **Is a class entered with a wrong parametrisation?** A row with `r < 2` and `r ≠ 0` (i.e. `r = 1`) would
   make `q = 0` give `n = 1 < 2`, harmless, but a row whose `n`-column were not `Mq + r`, or with `r ≥ M`,
   would prove a different class. Checked for all rows: `n`-column is exactly `Mq + r` (resp. `Mk`), and
   `2 ≤ r < M` whenever `r ≠ 0`. Also checked for `n` up to 5000 that every `n ≥ 2` of each class is hit by an
   admissible `q ≥ 0` (`k ≥ 1`). Outcome: nothing missing.
4. **Does the table differ from what Lean proved?** A transcription error in the table (sign, coefficient,
   swapped `y`/`z`) would leave the Lean theorems true and the written proof false. I parsed the 31 table
   rows from the Markdown and the 31 witness triples from the Lean sources with two separate parsers and
   compared coefficient by coefficient. Outcome: identical in all 31 rows, same order as the list of pairs.
5. **Zero or negative values hidden in the polynomials.** A negative coefficient or a zero constant term would
   break positivity at `q = 0` (and in `Nat` would truncate). Outcome: every coefficient in the table is
   `≥ 0`, every constant term is `> 0` (rows with `r ≠ 0`), and in the rows with `r = 0` the coefficients of
   `k` are `≥ 1`. The Lean terms contain no `-`, `/` or `%` in the witnesses.
6. **Vacuity / trick in the Lean statement.** See the read-back above: not vacuous, no truncating operation,
   only the three standard axioms.

## The proof, step by step

**Parametrisation.** `r = 0`: `M | n` and `n ≥ 2 > 0` give `n = Mk` with `k ≥ 1`. Correct. `r ≠ 0`: the
proof asserts `2 ≤ r < M` for every pair of the list: checked, true for all 25. It then writes `n = Mq + r`
with `q = (n - r)/M ≥ 0`. `q` is an integer because `n ≡ r (mod M)`. `q ≥ 0` is stated without its one-line
reason: if `q ≤ -1` then `n = Mq + r ≤ r - M < 0`, contradicting `n ≥ 2`. This is immediate from `r < M`,
which the proof has just stated; I count it as a terse but justified step, not a gap. (In Lean:
`⟨(n - r) / M, by omega⟩`, where truncated subtraction is harmless because `omega` proves
`n = M * ((n - r) / M) + r` from `n % M = r`, and this forces `n ≥ r`.)

**The table.** 31 rows, one per pair, in the order of the list. For each row I verified that the `n`-column
is `Mk` or `Mq + r`.

**Positivity.** `r = 0`: `x, y, z` are `c·k` with `c ≥ 1` and `k ≥ 1`, so positive. `r ≠ 0`: a polynomial
with coefficients `≥ 0` and constant term `> 0` is `> 0` at every integer `q ≥ 0`. The premise holds in all
25 rows (checked). Correct.

**The identity.** `5xyz = n(yz + xz + xy)` as an identity of integer polynomials in `k` resp. `q`. This is a
finite computation, and the proof rests it on two machine checks. I did not take either on trust:

- My own expansion (dictionary polynomials, written for this review, sharing no code with `code/gen.py`):
  both sides agree coefficient by coefficient in all 31 rows. Degrees are consistent, e.g. in row `(70,11)`
  with `deg z = 4`: left `1 + 2 + 4 = 7`, right `1 + 6 = 7`.
- By hand for one row, `(5,2)`: `z = (q+1)(2q+1)`, `y = (5q+2)(2q+1)`, so
  `1/x + 1/z = (2q+2)/((q+1)(2q+1)) = 2/(2q+1)` and
  `2/(2q+1) + 1/((5q+2)(2q+1)) = (10q+5)/((5q+2)(2q+1)) = 5/(5q+2)`.
- The six numerical identities for `r = 0`, by hand: `(5;2,3,6)`: `180 = 5·36`. `(2;1,1,2)`: `10 = 2·5`.
  `(3;1,2,6)`: `60 = 3·20`. `(7;2,5,70)`: `3500 = 7·500`. `(11;3,9,99)`: `13365 = 11·1215`.
  `(13;3,20,780)`: `234000 = 13·18000`. Multiplying by `k^3` is right: the left side is `5x_0y_0z_0·k^3`,
  the right side `pk·(…)k^2`.
- The two checks the proof names: Lean - confirmed above (builds, each theorem "substitutes the
  parametrisation and gives exactly the `x, y, z` of its row": confirmed by comparing sources with table).
  `python3 code/gen.py` - I read it instead of running it, because it rewrites `lean/FiveOverN/Classes.lean`
  and `notes/table.md`; it does expand both sides for each of the entries of `code/identities.json` and
  asserts equality, positivity and `r0 % M == r`. I checked read-only that `identities.json` has 25 entries
  and that each one appears verbatim as a theorem of `Classes.lean`, with `r0 = r`. The description in the
  proof is accurate.

**Conclusion.** Positive integers `x, y, z` with `5xyz = n(yz + xz + xy)` for the given `n`: this is the
definition `solvable` as stated, used within its hypothesis (`n ≥ 1`). Correct.

**Scope.** The proof is by polynomial identities valid for all `q ≥ 0` (all `k ≥ 1`), and the
parametrisation reaches every `n ≥ 2` of the class; the Lean theorems quantify over all `n : Nat`. Nothing is
only enumerated: the brute force and the numerical ranges above are my refutation attempts, not part of the
proof. The statement uses only [[solvable]], a definition.

**Remarks that are not gaps.**

- The reason for `q ≥ 0` (namely `n > 0` and `r < M`) could be written out in half a line.
- "the theorems `FiveOverN.mod_M_r` named in the header" refers to the `lean:` list of the statement file; it
  matches the 31 pairs.
- `code/gen.py` checks with `assert` (switched off under `python3 -O`) and overwrites its outputs when run;
  as a second check it is real but it is the generator of the Lean file, so it is not independent of the
  table's origin. My own expansion above is.

## Verdict

pass - I tried to break it in six ways (independent brute force for all n in 2..700, least members of every
class, parametrisation and range of r, table against Lean sources, positivity, vacuity of the Lean statement)
and could not; every step of the proof is justified, the Lean statements say what the statement in words
says, they build from source on Lean 4.33.1 and use only `propext`, `Classical.choice`, `Quot.sound`.
