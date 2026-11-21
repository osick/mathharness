# Review of `divisor-identity` (The divisor identity, lemma)

Referee report, written blind: I read the packet, the two blueprint files `divisor-identity.md` and
`solvable.md`, the Lean sources `lean/FiveOverN/Solvable.lean` and `lean/FiveOverN/Basic.lean`, and the
machine record `checks/divisor-identity/20261121T093850Z-lean.md`. I did not read `notes/` (other than my own
files), `journal/`, the git history or any earlier review.

One thing I could not do, stated up front: I wanted to compile a scratch Lean file of my own and to rebuild the
project in a copy. The command `lean <file>` was refused by the permission system, and I did not try another
route. So I have **not** run Lean myself. What I know about the Lean side is (a) the source text, which I
read, and (b) the record written by `mh verify`. Everything else below is hand computation and a Python search
that I did run.

## Lean statement, read back

Read before the prose, from the packet's "What Lean checked":

```lean
FiveOverN.solvable_of_divisors : ∀ (n a s d₁ e₁ d₂ e₂ : Nat),
  0 < a → 0 < s → 0 < e₁ → 0 < e₂ →
  d₁ * e₁ = n * a → d₂ * e₂ = n * a → d₁ + d₂ + n * s = 5 * a * s → FiveOverN.Solvable n
```

In plain words: for all natural numbers `n, a, s, d₁, e₁, d₂, e₂` (each may be 0 unless excluded), if
`a, s, e₁, e₂` are positive, `d₁·e₁ = n·a`, `d₂·e₂ = n·a` and `d₁ + d₂ + n·s = (5·a)·s`, then there exist natural
numbers `x, y, z`, all positive, with `((5·x)·y)·z = n·(y·z + x·z + x·y)`.

- **Quantifiers.** Seven universally quantified naturals; one existential block `∃ x y z` in the conclusion,
  through `Solvable`. No hidden implicit arguments, no type classes, no auxiliary types.
- **Definitions used.** Only `FiveOverN.Solvable`, whose unfolding the packet shows (`Solvable.eq_1`) and which
  I compared with `lean/FiveOverN/Solvable.lean`: identical. No other project-defined name occurs in the
  statement. `Nat`, `*`, `+`, `<`, `=`, `∃`, `∧` are core.
- **Edge cases of the types.** There is no subtraction and no division anywhere in the statement or in
  `Solvable`, so truncation and `x / 0 = 0` cannot bite. The author wrote `(5a − n)s = d₁ + d₂` as
  `d₁ + d₂ + n·s = 5·a·s` precisely to avoid truncated subtraction; over the naturals the additive form is the
  honest one (it forces `n·s ≤ 5·a·s`). `d₁, d₂, n` carry no positivity hypothesis: they are allowed to be 0.
- **Vacuity.** Not vacuous: `n = 2, a = 1, s = 1, d₁ = 1, e₁ = 2, d₂ = 2, e₂ = 1` satisfies all seven hypotheses
  (`1·2 = 2·1`, `2·1 = 2·1`, `1 + 2 + 2 = 5`) and gives `x, y, z = 1, 2, 1`, i.e. `5/2 = 1 + 1/2 + 1`. Likewise
  `n = 7, a = 2, s = 1, d₁ = 1, e₁ = 14, d₂ = 2, e₂ = 7` gives `5/7 = 1/2 + 1/14 + 1/7`. The hypotheses are
  unsatisfiable exactly where they must be: for `n = 0` (`e₁, e₂ > 0` force `d₁ = d₂ = 0`, then `0 = 5as > 0`) and
  for `n = 1` (`d₁, d₂ ≤ a` but `d₁ + d₂ = (5a − 1)s ≥ 4a > 2a`). That is correct and necessary, since neither 0
  nor 1 is solvable (`5xyz > 0`; `1/x + 1/y + 1/z ≤ 3 < 5`). A theorem that had instances with `n ∈ {0, 1}` would
  be inconsistent; this one has none.
- **Comparison with the statement in words.** Hypotheses: the prose has `n, d₁, d₂` non-negative integers and
  `a, s, e₁, e₂` positive integers with the same three equations. This is the Lean hypothesis list exactly.
  Conclusion: the prose says "`n` is solvable, **with** `x = a, y = s e₁, z = s e₂`". The Lean statement
  says only `Solvable n`, an existential; it does not name the witnesses. So the Lean *statement* is weaker
  than the prose in that one clause. I can explain the difference and it does no harm:
  1. the Lean proof term (`Basic.lean`, line 26) is `⟨a, s * e₁, s * e₂, ha, Nat.mul_pos hs he₁,
     Nat.mul_pos hs he₂, by grind⟩`, so the witnesses used in Lean are the ones named in the prose;
  2. the witness clause is proved by the prose proof, which I checked by hand below;
  3. the two users of the lemma in `Basic.lean` (`solvable_type_one`, `solvable_type_two`) need only
     `Solvable n`.
  I record this as a remark, not as a gap: the prose statement is fully proved by the prose proof, and the
  Lean theorem certifies everything in it except the name of the witnesses.
- **Comparison with `solvable` in words.** "There are positive integers `x, y, z` with `5xyz = n(yz + xz + xy)`"
  is `Solvable n` literally, with the same order of the three products.
- **What certifies that Lean accepts the proof.** The record `checks/divisor-identity/20261121T093850Z-lean.md`
  by `mh verify`: toolchain `leanprover/lean4:v4.33.1`, "builds, no `sorry`, only the standard axioms", axioms
  `propext, Classical.choice, Quot.sound`. The only non-trivial step in the Lean proof is the final `by grind`
  for the polynomial identity. I did not reproduce the build (see the top of this report).

## Statement in my words

For all integers `n ≥ 0`, `d₁ ≥ 0`, `d₂ ≥ 0`, `a ≥ 1`, `s ≥ 1`, `e₁ ≥ 1`, `e₂ ≥ 1`: if

- `d₁ e₁ = n a` (so `d₁` divides `n a` with cofactor `e₁`),
- `d₂ e₂ = n a` (so `d₂` divides `n a` with cofactor `e₂`),
- `d₁ + d₂ + n s = 5 a s` (i.e. `(5a − n) s = d₁ + d₂`),

then the triple `x = a`, `y = s e₁`, `z = s e₂` consists of positive integers and satisfies
`5xyz = n(yz + xz + xy)`; in particular `n` is solvable in the sense of the definition `solvable`. For `n ≥ 1`
that is `5/n = 1/a + 1/(s e₁) + 1/(s e₂)`.

All seven variables are universally quantified; there is no bound, no primality or coprimality assumption, and
`d₁, d₂` need not be distinct or ordered. The statement can be said back completely, so there is no gap in the
statement itself.

## Attempts to break it

1. **Exhaustive search in a box, as stated** (`notes/review/divisor-identity-20261121T093857Z-scratch.py`,
   part A). All `n ≤ 60`, `a ≤ 40`, `s ≤ 12`, all divisor pairs `(d₁, e₁)`, `(d₂, e₂)` of `n a`: 10381 tuples satisfy
   the hypotheses; for every one the stated witnesses are positive, satisfy the cleared equation, and (for
   `n ≥ 1`) satisfy `5/n = 1/x + 1/y + 1/z` as an exact equation of rationals. Outcome: no counterexample. The
   values of `n` that occur are 59 values, starting at 2; `n = 0` and `n = 1` never occur.
2. **Degenerate values `n = 0` and `n = 1`** (part C, and by hand above). These are the only places where the
   conclusion is false, so a single instance of the hypotheses there would refute the lemma. `n = 0`: the
   hypotheses force `d₁ = d₂ = 0` and then `0 = 5as`, impossible. `n = 1`: `d₁, d₂` divide `a`, so `d₁ + d₂ ≤ 2a`,
   but `(5a − 1)s ≥ 4a > 2a`. The search (`a, s < 60`) finds none either. Outcome: no counterexample.
3. **Degenerate `d₁ = 0` or `d₂ = 0`** (allowed by the statement). `d₁ = 0` forces `n a = 0`, hence `n = 0`, which
   case 2 excludes. So the allowance is harmless: the non-negativity of `d₁, d₂` adds no instances.
   Outcome: no counterexample.
4. **Is a positivity hypothesis missing, or is one unused?** (part B: every variable in `0..6`, all 7⁷ tuples.)
   With `a, s, e₁, e₂` all positive there is no failure. Allowing any one of `a, s, e₁, e₂` to be 0 produces
   tuples that satisfy the three equations while the witnesses fail, e.g. `e₁ = 0`:
   `(n, a, s, d₁, e₁, d₂, e₂) = (0, 1, 1, 5, 0, 0, 1)`, where `y = 0` and `n = 0` is not solvable at all. So each of
   the four positivity hypotheses is needed and none beyond them is. Outcome: the hypotheses are exactly right.
5. **Equality and repetition.** `d₁ = d₂` (e.g. `n = 2, a = 2, s = 1, d₁ = d₂ = 4, e₁ = e₂ = 1`: `x, y, z = 2, 1, 1`,
   `1/2 + 1 + 1 = 5/2`) and `x = y` cases occur in the search and hold; the definition allows equal `x, y, z`.
   Outcome: no counterexample.
6. **Operator precedence in Lean** (`5 * a * s` is `(5a)s`; `5 * x * y * z` is `((5x)y)z`): both agree with the
   prose by associativity. Outcome: nothing.

## The proof, step by step

1. *"The numbers `x = a`, `y = s e₁`, `z = s e₂` are positive, because `a, s, e₁, e₂` are."* Why: `a ≥ 1` by
   hypothesis; a product of two positive integers is positive. Uses only the positivity hypotheses. Correct.
2. *"We have to show `5xyz = n(yz + xz + xy)`, that is `5 a s² e₁ e₂ = n (s² e₁ e₂ + a s e₂ + a s e₁)`."* Why: this
   is the definition `solvable`, used exactly as stated. Substituting: `xyz = a·se₁·se₂ = a s² e₁ e₂`;
   `yz = se₁·se₂ = s² e₁ e₂`; `xz = a·se₂`; `xy = a·se₁`. The three terms appear in the same order as in the
   definition. Correct.
3. *"By the first two hypotheses `n a e₂ = d₁ e₁ e₂` and `n a e₁ = d₂ e₂ e₁`."* Why: multiply `d₁ e₁ = n a` by `e₂`,
   and `d₂ e₂ = n a` by `e₁`. Correct; note it uses each hypothesis once, crosswise (the first for the `e₂`
   term, the second for the `e₁` term), which is what makes `e₁ e₂` a common factor.
4. *"Hence the right-hand side is `s (n s e₁ e₂ + n a e₂ + n a e₁)`"*. Why: distribute `n` and pull out one `s`:
   `n s² e₁ e₂ + n a s e₂ + n a s e₁ = s (n s e₁ e₂ + n a e₂ + n a e₁)`. Each of the three terms contains `s` at
   least once. Correct.
5. *"`= s (n s e₁ e₂ + d₁ e₁ e₂ + d₂ e₁ e₂)`"*. Why: step 3, with `d₂ e₂ e₁ = d₂ e₁ e₂` by commutativity. Correct.
6. *"`= s e₁ e₂ (n s + d₁ + d₂)`"*. Why: `e₁ e₂` is a common factor of the three terms. Correct.
7. *"by the third hypothesis this equals `s e₁ e₂ · 5 a s = 5 a s² e₁ e₂`, the left-hand side."* Why:
   `n s + d₁ + d₂ = d₁ + d₂ + n s = 5 a s`. Correct, and the result is the left-hand side of step 2.

I re-derived the identity independently by expanding both sides into monomials:
RHS `= n s² e₁ e₂ + (n a) s e₂ + (n a) s e₁ = n s² e₁ e₂ + d₁ e₁ s e₂ + d₂ e₂ s e₁ = s e₁ e₂ (n s + d₁ + d₂)
= s e₁ e₂ · 5 a s`, LHS `= 5 a s² e₁ e₂`. They agree.

Every step uses only the three equations, the four positivity hypotheses (step 1 only) and the definition
`solvable`. No step divides, subtracts or cancels, so nothing depends on `n ≥ 1` or on `d₁, d₂ ≥ 1`: the
argument is valid in the naturals for all values the statement allows, including the (empty) cases `n = 0`,
`d₁ = 0`, `d₂ = 0`.

**Scope.** The proof is a polynomial identity under the hypotheses; it covers all seven variables in full
generality. Nothing is enumerated or bounded. It proves the statement as written, including the clause naming
the witnesses.

**The "Notes" paragraph of the blueprint file** (not part of the statement): "`5/n = 1/a + d₁/(sna) + d₂/(sna)`"
is right for `n ≥ 1`, since `1/(s e₁) = d₁/(s d₁ e₁) = d₁/(s n a)`; it needs `d₁ ≥ 1`, which holds when `n ≥ 1`.
"`(5a − n)s = d₁ + d₂`" is the third hypothesis read in the integers. Fine.

**Remarks (not gaps).**

- The Lean statement does not record the witnesses `x = a, y = s e₁, z = s e₂`; only the prose does (see "Lean
  statement, read back"). If a later statement ever needs the shape of the solution from Lean and not just its
  existence, the Lean theorem would have to be restated with the equation in the conclusion.
- I could not run Lean (refused). The scratch file
  `notes/review/divisor-identity-20261121T093857Z-scratch.lean` is therefore uncompiled and is marked so; it is
  not evidence. The claim "Lean accepts `solvable_of_divisors` with the standard axioms" rests on the `mh verify`
  record alone, not on me.

## Verdict

pass - the statement survived every attempt to break it (box search of 10381 instances, the degenerate cases n = 0, n = 1, d = 0, and dropping each positivity hypothesis), every step of the proof is a justified one-line algebraic manipulation, and the Lean statement matches the prose except that it does not name the witnesses, which the prose proof and the Lean proof term both supply.
