# Review of `small-prime-multiples` (Multiples of 2, 3, 7, 13 and 17)

Referee report, blind: I read the packet, the Lean sources under `lean/`, the blueprint file of the
statement and of the definition it uses (`solvable`), and nothing else. Scratch files of mine:
`notes/review/small-prime-multiples-referee-check.py` and
`notes/review/small-prime-multiples-referee-axioms.lean`.

## Lean statement, read back

Read before the proof. The packet lists five declarations; each is, for one literal
$p \in \{2, 3, 7, 13, 17\}$,

    FiveOverN.mod_p_0 : ∀ (n : Nat), 2 ≤ n → n % p = 0 → FiveOverN.Solvable n

and the one definition used is

    FiveOverN.Solvable n  =  ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)

In plain words: for every natural number $n$ (so $n \in \{0, 1, 2, \dots\}$) with $n \ge 2$ whose
remainder on division by $p$ is $0$, there exist natural numbers $x, y, z$, each strictly positive,
such that $((5x)y)z = n\,(yz + xz + xy)$ as natural numbers.

Quantifiers and types. One universal quantifier over `Nat`, two hypotheses, an existential conclusion
over three `Nat`s. All of `x y z` are `Nat` (the binder `∃ x y z : Nat` in the source; the packet's
`eq_1` form drops the annotation but the type is forced by `n : Nat`).

Edge cases of the operations.

- No subtraction and no division occur in the statement or in the definition, so nothing truncates.
  Only `+`, `*`, `%`, `≤`, `<`, `=` on `Nat`.
- `n % p` has a literal non-zero modulus (2, 3, 7, 13, 17), so the convention `n % 0 = n` is not in
  play. `n % p = 0` on `Nat` is exactly "$p$ divides $n$".
- `5 * x * y * z` is `((5 * x) * y) * z`, which is $5xyz$. The right side is
  `n * ((y * z + x * z) + x * y)`, which is $n(yz + xz + xy)$. Natural numbers do not overflow.
- `0 < x ∧ 0 < y ∧ 0 < z` forces genuine denominators: without it $x = y = z = 0$ would solve the
  equation for every $n$. It is there.
- $n = 0$ and $n = 1$: `0 % p = 0`, so $0$ meets the divisibility hypothesis of all five theorems, and
  `Solvable 0` is false (the left side $5xyz$ is positive, the right side is $0$; I proved
  `¬ Solvable 0` and `¬ (∀ n, n % 2 = 0 → Solvable n)` in Lean in my scratch file). So `2 ≤ n` is a
  hypothesis that is needed, and it is exactly what excludes this case. $n = 1$ is not divisible by any
  of the five primes, so it is excluded twice.

Vacuity. Not vacuous: $n = p$ satisfies both hypotheses of `mod_p_0`, and my scratch file applies each
theorem at $n = p$. The conclusion is not trivially true either: `Solvable` is false at 0 (proved) and
at 1 ($5 > 3 \ge 1/x + 1/y + 1/z$; my search confirms no triple).

Names used but not shown. None. `Solvable` is the only non-core name, its definition is shown, and it is
the definition of `lean/FiveOverN/Solvable.lean`, which is word for word the one in `PROBLEM.md`. That
file has no imports, defines no notation or instances; `SmallPrimes.lean` imports only it. A scan of all
of `lean/FiveOverN*.lean` for `notation`, `macro`, `instance`, `axiom`, `set_option`, `sorry`,
`native_decide`, `attribute`, `open` found nothing, so `*`, `+`, `%`, `≤` are the core ones.

Comparison with the words.

- "integer $n \ge 2$" versus `n : Nat` with `2 ≤ n`: the same set.
- "divisible by at least one of the primes 2, 3, 7, 13, 17" versus five theorems, one per prime, each
  with the hypothesis `n % p = 0`: $(A_2 \lor A_3 \lor A_7 \lor A_{13} \lor A_{17}) \Rightarrow S$ is
  equivalent to the conjunction of the five implications $A_p \Rightarrow S$. The same.
- "solvable" (definition `solvable`: positive integers $x, y, z$, not necessarily distinct, with
  $5xyz = n(yz + xz + xy)$) versus `Solvable n`: the same formula, positivity as `0 < _`, no
  distinctness in either.

I find no difference between the Lean statements and the statement in words.

What I checked about the Lean side myself (from `lean/`, without writing into the project):

- `lake build --no-build` answers `All targets up-to-date (8 jobs)`, so the compiled objects are those of
  the present sources; `lake env lean FiveOverN/SmallPrimes.lean` elaborates the source again without
  error or warning.
- In my scratch file the five statements, written out by me, are inhabited by the five theorems by
  plain ascription (`example : ∀ (n : Nat), 2 ≤ n → n % 13 = 0 → Solvable n := mod_13_0`, and so on),
  and `Solvable n ↔ ∃ x y z : Nat, ...` holds by `Iff.rfl`. So each theorem has exactly the form
  `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n` asked for, with
  $(M, r) = (2,0), (3,0), (7,0), (13,0), (17,0)$.
- `#print axioms` for each of the five: `[propext, Classical.choice, Quot.sound]`. No `sorryAx`, no
  `Lean.ofReduceBool`.
- `lean/FiveOverN.lean` imports `FiveOverN.SmallPrimes`.

## Statement in my words

For every integer $n$ with $n \ge 2$: if at least one of $2, 3, 7, 13, 17$ divides $n$, then there exist
positive integers $x, y, z$ (repetitions allowed) with $5xyz = n\,(yz + xz + xy)$; equivalently
$\frac5n = \frac1x + \frac1y + \frac1z$.

Hypotheses: $n$ an integer, $n \ge 2$, divisibility by one of five named primes. Conclusion: existence of
one triple. Nothing is claimed about $n$ coprime to $2 \cdot 3 \cdot 7 \cdot 13 \cdot 17$, about $n \le 1$,
or about distinct denominators.

## Attempts to break it

1. **Smallest and degenerate cases, by hand.** $n = 2$: the only way to write $\frac52$ as three unit
   fractions is $1 + 1 + \frac12$ (if $x \le y \le z$ then $3/x \ge 5/2$ forces $x = 1$, then
   $2/y \ge 3/2$ forces $y = 1$, then $z = 2$). It exists, with a repeated denominator. So the statement
   would be **false at $n = 2$ if distinct denominators were required**; I checked the definition
   `solvable`, the problem text and the Lean definition: all three allow repetition ("not necessarily
   distinct", no distinctness clause). Not a counterexample. $n = 0$ (divisible by all five primes, not
   solvable) and $n = 1$ are excluded by $n \ge 2$; so the bound 2 cannot be lowered to 0, and the
   statement does not claim it. $n = 3$: $1 + \frac12 + \frac16 = \frac{10}{6}$. $n = 4$:
   $\frac12 + \frac12 + \frac14$. Outcome: no counterexample.

2. **A search that does not know the proof's triples.** For every $n \in [2, 1500]$ divisible by one of
   the five primes (1128 values) my script looks exhaustively for $x \le y \le z$ with
   $\frac5n = \frac1x + \frac1y + \frac1z$ in exact rational arithmetic ($x$ from $\lfloor n/5 \rfloor + 1$
   while $3/x \ge 5/n$, $y$ while $2/y \ge 5/n - 1/x$). Outcome: a solution for every one of them; none
   missing. (It also reports none for $n = 0, 1$, as it should.)

3. **The proof's own triples, as numbers.** For every $n \in [2, 200000]$ and every $p$ of the five with
   $p \mid n$ (222385 pairs) the script forms $(kx, ky, kz)$ with $k = n/p$ and tests positivity, the
   cleared equation, and separately $\frac5n = \frac1{kx} + \frac1{ky} + \frac1{kz}$ with `Fraction`.
   Outcome: no failure. This is evidence, not proof; the proof of the general case is Step 2, checked
   below.

4. **The table, entry by entry.** I recomputed every number of the table (all five rows: $xyz$, $5xyz$,
   the three products, their sum, $p$ times the sum) by script and by hand. Outcome: every entry agrees.

5. **The Lean statement against the words** (a weaker hypothesis, a vacuous reading, a changed
   definition). See the section above: no difference found, `2 ≤ n` is needed and present, nothing
   vacuous.

## The proof, step by step

**Set-up.** "$n = pk$ with an integer $k$; since $n > 0$ and $p > 0$, $k \ge 1$." Why: $p \mid n$ gives the
integer $k$; $k = n/p > 0$ and $k$ is an integer, so $k \ge 1$. Uses only $n \ge 2 > 0$. Correct.

**Step 1 (the table).** Claim: for each $p$ the row satisfies $5xyz = p\,(yz + xz + xy)$ with
$x, y, z \ge 1$. Checked by hand:

- $p = 2$, $(1, 1, 2)$: $xyz = 2$, $5 \cdot 2 = 10$; $yz = 2$, $xz = 2$, $xy = 1$, sum $5$,
  $2 \cdot 5 = 10$. Equal.
- $p = 3$, $(1, 2, 6)$: $xyz = 12$, $5 \cdot 12 = 60$; $12 + 6 + 2 = 20$, $3 \cdot 20 = 60$. Equal.
- $p = 7$, $(2, 7, 14)$: $xyz = 196$, $5 \cdot 196 = 980$; $98 + 28 + 14 = 140$, $7 \cdot 140 = 980$.
  Equal.
- $p = 13$, $(3, 39, 39)$: $39^2 = 1521$, $xyz = 3 \cdot 1521 = 4563$, $5 \cdot 4563 = 22815$;
  $1521 + 117 + 117 = 1755$, $13 \cdot 1755 = 17550 + 5265 = 22815$. Equal.
- $p = 17$, $(4, 34, 68)$: $34 \cdot 68 = 2312$, $xyz = 4 \cdot 2312 = 9248$, $5 \cdot 9248 = 46240$;
  $2312 + 272 + 136 = 2720$, $17 \cdot 2720 = 27200 + 19040 = 46240$. Equal.

All entries positive. As fractions: $\frac52 = 1 + 1 + \frac12$, $\frac53 = \frac{6 + 3 + 1}{6}$,
$\frac57 = \frac{7 + 2 + 1}{14}$, $\frac5{13} = \frac{13 + 1 + 1}{39}$, $\frac5{17} = \frac{17 + 2 + 1}{68}$.
Correct. The step uses nothing but arithmetic.

**Step 2 (scaling).** $X = kx$, $Y = ky$, $Z = kz$.

- Positive: products of integers $\ge 1$. Correct.
- $YZ = k^2 yz$, $XZ = k^2 xz$, $XY = k^2 xy$, $XYZ = k^3 xyz$: commutativity and associativity. Correct.
- $5XYZ = k^3 \cdot 5xyz$: from the last identity. Correct.
- $= k^3 \cdot p\,(yz + xz + xy)$: Step 1 for the row of $p$. Correct.
- $= pk \cdot k^2 (yz + xz + xy)$: $k^3 p = (pk)\,k^2$. Correct.
- $= n\,(YZ + XZ + XY)$: $n = pk$ and $k^2(yz + xz + xy) = YZ + XZ + XY$ by distributivity and the first
  bullet. Correct.

So $(X, Y, Z)$ is a triple of positive integers with $5XYZ = n(YZ + XZ + XY)$, and $n \ge 2$ is a positive
integer: this is the definition `solvable` as stated, used within its hypothesis ($n$ positive). Correct.

**The Lean form.** Claim: the five theorems `mod_p_0` together are the statement. Justified above
(disjunction of hypotheses versus conjunction of implications; `n % p = 0` iff $p \mid n$). The Lean
proofs use the same witnesses: `⟨k, k, 2 * k⟩`, `⟨k, 2 * k, 6 * k⟩`, `⟨2 * k, 7 * k, 14 * k⟩`,
`⟨3 * k, 39 * k, 39 * k⟩`, `⟨4 * k, 34 * k, 68 * k⟩` with `n = p * k`, `k = n / p` — the rows of the
table times $k$. Positivity is by `omega` from `2 ≤ p * k`, the equation by `grind`. Lean accepts them
(see above).

**Scope.** The statement quantifies over all $n \ge 2$ divisible by one of the five primes; the proof is
for a general $k \ge 1$, an identity in $k$, not an enumeration. The computations in my attempts are
bounded and I do not rely on them for the verdict. The proof proves the statement as written, not a
special case.

**What it uses.** Only the definition `solvable`, as stated. No other statement.

Remarks that are not gaps.

- The "Notes" of the blueprint file (not in the packet's proof) say the scaling step shows that every
  multiple of a solvable number is solvable. That is true by the same computation with a general
  solvable $m$ in place of $p$, but it is a remark, not part of the statement reviewed here, and no
  Lean theorem for it is among the five declarations.
- Rows $p = 2$ and $p = 13$ use a repeated denominator. For $p = 2$ this is unavoidable (attempt 1).
  Anyone who later wants distinct denominators cannot reuse this lemma at $n = 2$.

## Verdict

pass — every step is justified, the five Lean theorems state exactly the lemma (and have the form the
problem asks for, with only `propext`, `Classical.choice`, `Quot.sound`), and five different attempts to
break it found nothing.
