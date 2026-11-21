# Referee report: `covered-classes` (Every n not congruent to 1 modulo 278460 is solvable)

Referee, blind: I read the packet (`mh packet covered-classes`), the Lean sources in `lean/`, and nothing in
`journal/`, the git history, or other reviews. My scratch files are
`notes/review/scratch-covered-classes-20261121T095530Z-{brute.py,rows.py,random.py,axioms.lean}`.

## Lean statement, read back

Read before the prose, from "What Lean checked" only:

```lean
FiveOverN.not_mod_278460_1 : ∀ (n : Nat), 2 ≤ n → n % 278460 ≠ 1 → FiveOverN.Solvable n
FiveOverN.Solvable n = ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)
```

In plain words: for every natural number `n`, if `n` is at least 2 and the remainder of `n` on division by
278460 is not 1, then there are natural numbers `x, y, z`, each strictly positive, with
`5xyz = n(yz + xz + xy)` as an equation between natural numbers.

- Quantifiers: one universal `n : Nat`; three existentials `x y z : Nat` (the binder `∃ x y z` in `Solvable` is
  over `Nat`, as the source `lean/FiveOverN/Solvable.lean` line 16 writes out: `∃ x y z : Nat`).
- Edge cases of the types: the statement has no subtraction and no division, so nothing truncates and there is
  no `x / 0`. The only partial-looking operation is `n % 278460`, with a non-zero literal modulus; on `Nat` it is
  the ordinary remainder in `[0, 278460)`, so `n % 278460 ≠ 1` is exactly `n ≢ 1 (mod 278460)`.
- `0 < x ∧ 0 < y ∧ 0 < z` excludes the degenerate solutions with a zero (e.g. `x = y = 0`, which would satisfy
  the cleared equation for every `n`). With `n ≥ 2 > 0` and `x, y, z > 0` the equation is equivalent to
  `5/n = 1/x + 1/y + 1/z` (divide by `nxyz > 0`).
- Vacuity: no. The hypotheses are satisfiable (`n = 2`, `n = 278462`), `Nat` is inhabited, and the excluded
  class is a single residue class (`278461 % 278460 = 1`). I had Lean confirm these by `decide`.
- The name `Solvable` is the only non-core name in the statement and its definition is shown in the packet; I
  checked that it unfolds by `rfl` to the displayed existential, and that
  `FiveOverN.not_mod_278460_1` is accepted as a term of the fully unfolded type
  `∀ n : Nat, 2 ≤ n → n % 278460 ≠ 1 → ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5*x*y*z = n*(y*z + x*z + x*y)`.

Comparison with the statement in words ("every integer `n ≥ 2` with `n ≢ 1 (mod 278460)` is solvable in the
sense of [[solvable]]"): an integer `n ≥ 2` is a natural number; the congruence condition is the same; the
blueprint definition of *solvable* (positive integers `x, y, z` with `5xyz = n(yz + xz + xy)`) is word for word
the Lean definition. I find no difference. The side remark `278460 = 2^2·3^2·5·7·13·17` is true
(`4·9·5·7·13·17 = 180·1547 = 278460`; also checked by `decide`).

What I ran on the Lean side:

- `lake build` in `lean/`: "Build completed successfully (8 jobs)".
- `lake env lean` on each of `Solvable.lean`, `Basic.lean`, `Results.lean`, `Families.lean`, `Cover.lean`,
  `FiveOverN.lean` separately (re-elaboration from source): all exit 0, no messages.
- `#print axioms FiveOverN.not_mod_278460_1`: `[propext, Classical.choice, Quot.sound]`. No `sorryAx`, nothing
  from `native_decide`. Same three for `not_mod_60_1`, `solvable_type_one`, `solvable_type_two`,
  `mod_1190_421`, `mod_1190_701`.
- A text scan of the six source files for `sorry`, `native_decide`, `axiom`, `unsafe`, `implemented_by`,
  `extern`, `macro`, `syntax`, `elab`, `notation`, `set_option`, `instance`, `attribute`, `open`: no hit. So no
  tactic or notation is redefined locally. `lake-manifest.json` has no packages; toolchain `v4.33.1`, no Mathlib.
- `lean/FiveOverN/Solvable.lean` carries the definition exactly as `PROBLEM.md` gives it.

## Statement in my words

Let `n` be an integer with `n ≥ 2`. Suppose `n - 1` is not divisible by `278460 = 2^2·3^2·5·7·13·17`. Then there
exist positive integers `x, y, z` (not necessarily distinct) with `5xyz = n(yz + xz + xy)`, i.e. with
`5/n = 1/x + 1/y + 1/z`.

Quantifiers: for all such `n`, there exist `x, y, z`. Hypotheses: `n ≥ 2` and `n ≢ 1 (mod 278460)`. Nothing is
claimed about the class `n ≡ 1 (mod 278460)` (neither solvable nor unsolvable). The hypothesis `n ≥ 2` is
needed: `n = 0` is not `1` modulo 278460 and is not solvable (`5xyz = 0` has no solution in positive integers).
The title of the statement drops `n ≥ 2`; the statement itself has it. That is a wording matter, not a gap.

## Attempts to break it

1. **Brute force on small `n`, independent of the proof.** For every `n` in `[2, 2500]` I searched all
   `x ≤ y ≤ z` with `n/5 < x ≤ 3n/5`, `y ≤ 2nx/(5x - n)` for a solution of `5xyz = n(yz + xz + xy)`
   (`scratch-...-brute.py`). Outcome: no unsolved `n`. No counterexample (and none was to be expected from the
   small cases, since the conjecture itself holds there; this only rules out a slip such as an off-by-one in
   `n ≥ 2`).

2. **Degenerate and boundary cases.** `n = 0`: not solvable, but excluded by `n ≥ 2` (so the hypothesis is used
   and needed). `n = 1`: lies in the excluded class. `n = 2`: `5/2 = 1/1 + 1/1 + 1/2`. `k = 0` in every family
   (the smallest member `n = ρ` of each class): all 33 constant terms give valid parameters, see attempt 4.
   `a = 0` with `p = 9` (a case the proof has no row for): impossible, since then `3 | n` while `n ≡ 1 (mod 3)`.
   The first `n` at which each stage of the split is reached, with the witness the proof produces, each checked
   in `5xyz = n(yz + xz + xy)`: `n = 61` (`p = 7`, `a = 5`): `(2989, 98, 14)`; `n = 421` (`p = 13`):
   `(88, 3368, 4631)`; `n = 5461` (`p = 17`): `(151343330663, 176519, 1099)`; `n = 92821` (`p = 9`, `a = 4`):
   `(20627, 185642, 3829237534)`. Outcome: nothing breaks.

3. **Is the case split really exhaustive?** I typed the four tables in by hand from the packet (not from the
   project's generator) and checked mechanically (`scratch-...-rows.py`): the rows present are exactly
   `a ∈ {2..6}` for `p = 7`, `{2..12}` for `p = 13`, `{2..16}` for `p = 17`, `{4, 7}` for `p = 9` (33 rows, no
   duplicates, none missing); for every row `W = g·p`, `gcd(g, p) = 1`, `g | 60` (`p = 7, 13`), `g | 420`
   (`p = 17`), `g = 1` (`p = 9`), `0 ≤ ρ < W`, `ρ ≡ 1 (mod g)`, `ρ ≡ a (mod p)`. Outcome: all hold. A row with
   `g` using a modulus not yet known to be `≡ 1` (e.g. a factor 13 in a row for `p = 7`, or a factor 7 in a row
   for `p = 13`) would have been a real error; there is none.

4. **Are the 33 identities identities?** Same script, exact integer polynomial arithmetic, comparing
   coefficient lists (so a symbolic check valid for all `k`, not a sample): type one `c1·t = c2 + s` and
   `n·t + 1 = 5·c2·q·s`; type two `n·s + c1 + c2 = 5·c1·c2·q·s`, with `n = Wk + ρ`. All coefficients are
   non-negative integers and the constant terms of `c1, c2, q, s` are positive. Outcome: all 33 rows pass,
   including the two cubic ones (`W = 1190`).

5. **Run the proof as an algorithm.** I derived witnesses for the two lemmas myself
   (type two: `(c1 c2 q, n c1 q s, n c2 q s)`; type one: `(n c2 q s, c1 q s, c1 c2 q)`) and followed Steps 1-3
   literally for every `n` in `[2, 1 200 000]` with `n ≢ 1 (mod 278460)`: 1 180 000 values fall to the
   dependency `classes-mod-60`, 3 090 to Step 2, 16 905 to Step 3 (sum 1 199 995 = 1 199 999 minus the 4 excluded
   values 278461, 556921, 835381, 1113841); in Steps 2 and 3 the script asserts that a `p` exists, that
   `n mod W = ρ`, positivity, the lemma's hypotheses, and finally `5xyz = n(yz + xz + xy)`. Then random `n`
   below `10^45` (`scratch-...-random.py`): 199 955 with `n ≡ 1 (mod 60)` (30 925 to Step 2, 169 030 to
   Step 3), and, to exercise `p = 13`, `17`, `9`, 99 846 with `n ≡ 1 (mod 420)`, 98 033 with
   `n ≡ 1 (mod 5460)`, 66 671 with `n ≡ 1 (mod 92820)` (the counts are what is left of 200 000 resp. 100 000
   draws after dropping `n ≡ 1 (mod 278460)`). Outcome: no assertion fails.

I could not break the statement.

## The proof, step by step

**Step 1.** If `n ≢ 1 (mod 60)`: [[classes-mod-60]] applies as stated (its hypotheses are `n ≥ 2`,
`n ≢ 1 (mod 60)`; both hold). Otherwise `60 | n - 1`. `lcm(60, 7, 13, 17, 9) = lcm(180, 7, 13, 17) =
180·1547 = 278460` since 7, 13, 17 are distinct primes not dividing 180. If all of 7, 13, 17, 9 divided `n - 1`,
the lcm would, contradicting the hypothesis. So a first `p` in the order 7, 13, 17, 9 with `n ≢ 1 (mod p)`
exists, `n ≡ 1` modulo the earlier ones, and `a := n mod p ≠ 1`. Justified. (`p = 9` is not a prime; `p` is
only a label and primality is never used.)

**Step 2** (`a = 0`, `p ∈ {7, 13, 17}`). `n = pk`, `k ≥ 1` because `n ≥ 2 > 0`. I recomputed:
`35 + 14 + 1 = 50`, `50/70 = 5/7`; `260 + 39 + 1 = 300`, `300/780 = 5/13`; `1564 = 4·17·23`,
`391 + 68 + 1 = 460`, `460·17 = 7820 = 5·1564`. So `(2k, 5k, 70k)`, `(3k, 20k, 780k)`, `(4k, 23k, 1564k)` are
positive and satisfy `5/n = 1/x + 1/y + 1/z`; by [[solvable]] (equivalence for `n ≥ 1`) `n` is solvable.
Justified.

**Step 3, which cases remain.** `a ≠ 1`; `a = 0` done for `p = 7, 13, 17`; for `p = 9`, `n ≡ 1 (mod 3)` (from
`60 | n - 1`) forces `a ∈ {1, 4, 7}`, so `a = 0` cannot occur and `a ∈ {4, 7}` remain. So Steps 2 and 3
together cover every `(p, a)` with `a ≠ 1` that can occur. Justified.

**Step 3, from the row to `n = Wk + ρ`.** `n ≡ 1 (mod g)`: for `p = 7, 13`, `g | 60 | n - 1`; for `p = 17`,
7 is earlier in the list, so `7 | n - 1` and `60 | n - 1`, hence `420 | n - 1` (coprime) and `g | 420`; for
`p = 9`, `g = 1`. With `ρ ≡ 1 (mod g)`, `ρ ≡ a ≡ n (mod p)` and `gcd(g, p) = 1`: `W = gp | n - ρ`. As
`0 ≤ ρ < W` and `n ≥ 0`, `ρ = n mod W` and `n = Wk + ρ` with `k = ⌊n/W⌋ ≥ 0`. Justified; the per-row facts are
those of attempt 3.

**Step 3, positivity.** Non-negative coefficients and positive constant terms of `c1, c2, q, s` give
`c1, c2, q, s ≥ 1` and `t ≥ 0` for `k ≥ 0`; `n ≥ 2 > 0`. Checked per row (attempt 4). These are exactly the
hypotheses of [[type-one]] (`n, c1, c2, q, s` positive, `t` non-negative, the two equations) and [[type-two]]
(`n, c1, c2, q, s` positive, the one equation), as those lemmas are stated in the packet. Justified.

**Step 3, the identities.** The proof displays three and asserts the rest "by expanding both sides and comparing
coefficients". I redid the three by hand: `p = 7, a = 2`: `3(14k + 9) + 1 + 3k + 2 = 45k + 30 = 15(3k + 2)`;
`p = 13, a = 10`: `9(k + 2) = 13 + (9k + 5)` and `9(65k + 36) + 1 = 585k + 325 = 65(9k + 5)`;
`p = 17, a = 13`: `t - c2 = 1190k^2 + 876k + 161 = s`, and both sides of the cubic are
`1416100k^3 + 1583890k^2 + 590170k + 73255` (I expanded `(34k + 13)(1190k^2 + 876k + 161) =
40460k^3 + 45254k^2 + 16862k + 2093` and multiplied by 35; and `1190·1331 = 1583890`,
`207060 + 383110 = 590170`, `421·174 + 1 = 73255`). The remaining 30 rows I checked by machine (attempt 4).
These are polynomial identities, so they hold for all `k`; this is not a bounded search. Justified.

**Scope.** The proof treats every `n ≥ 2` with `n ≢ 1 (mod 278460)`: the split
`n ≢ 1 (60)` / first `p` / residue `a` is exhaustive and each branch ends in a general argument (a dependency
or a polynomial identity), not in an enumeration of `n`. It proves the statement as written, not a special
case.

**Prose against Lean.** `lean/FiveOverN/Cover.lean` has the same structure: `by_cases` on `n % 60 = 1`, then on
`n % 7`, `13`, `17`, `9` in this order; the last branch is closed by `mod_278460_eq_one` (via `Nat.lcm_dvd` and
`decide` for the value of the lcm); each residue `a` is sent to a theorem of `Families.lean`. I compared all 33
family theorems and the residue-to-theorem assignment in `Cover.lean` with the packet's tables row by row:
identical parameters and identical assignment. The Lean hypotheses actually passed to each
`solvable_of_mod_p_ne_one` (`h4, h5` for 7; `h4, h3, h5` for 13; `h4, h3, h5, h7` for 17; `h3` for 9) agree with
"`g | 60`, `g | 420`, `g = 1`". The Lean lemmas `solvable_type_one`, `solvable_type_two` and `not_mod_60_1`
have the statements of [[type-one]], [[type-two]], [[classes-mod-60]].

**Remarks (not gaps).** (i) The title omits `n ≥ 2`. (ii) Step 2's last line says "since `n ≥ 1`"; fine, it is
the hypothesis of the equivalence in [[solvable]]. (iii) The three scratch `.py` files above re-run in a few
seconds: `python3 notes/review/scratch-covered-classes-20261121T095530Z-rows.py 1200000` etc.

## Verdict

pass
