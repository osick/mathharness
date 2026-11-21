# Five over n as a sum of three unit fractions — results

State after session 8 (the last one). `n` is *solvable* if there are positive integers `x, y, z` with
`5xyz = n(yz + xz + xy)` (equivalently `5/n = 1/x + 1/y + 1/z`).

Everything in Sections 1–5 is proved here. Statements 1–3, 5–9 (all seven families in general form;
Statement 7 in an equivalent form), 12(a), 15(a), 18, the "if" part of Statement 16 and every single
residue-class theorem of Section 4 are in addition checked by Lean (`lean/`, builds with `lake build`,
no `sorry`, axioms only `propext`, `Classical.choice`, `Quot.sound`).
Statements 10, 11, 13–16, 19, 20 and 21 are proved on paper (they are not needed for the Lean
theorems `mod_M_r`); Statements 14, 15(b), 19(a) and 21 (through 14) use Dirichlet's theorem on
primes in arithmetic progressions, Statement 19(b) the prime number theorem for arithmetic
progressions. Statement 22(a), (c) are Lean theorems; 22(b), (d) are computations by the scripts
in `py/` combined with Statement 21. The counting of
the classes covered modulo the full `L` (Statement 12(b)) is done by Python scripts in `py/`; up to the
level of the prime 23 a count of the same kind is also done inside Lean, by the kernel (Statement 18).
Statement 17 combines the Lean theorems, the Python count and 1057267 explicit solutions that are
checked by exact integer arithmetic in Python (not in Lean). Section 6 says what is open. Section 7 is
evidence and heuristics, not proofs.

New in session 8: **75 more Lean theorems `mod_M_r`** at the same `L` (`lean/FiveOverN/Extra2.lean`
now holds 195), from four further scans of the kind of Statement 22 (two of them had been run
at the very end of session 7 and were only installed now); the open classes drop from the
1192837 of session 7 to 1057268, by 11.4 %, and the uncovered share of the coprime classes is
now below `10⁻¹⁴`. Nothing else changed: no new statement, no new proof
idea; Statement 22(c), (d) and the numbers throughout are brought up to the final state, and the
whole check cycle (build from scratch in a clean copy, statement and axiom check of every
theorem, the count, the explicit solutions of Statement 17, the exhaustion check of Statement
22(d)) was run again on it.

New in session 7: **57 more Lean theorems `mod_M_r`** at the same `L` (then 120 in
`lean/FiveOverN/Extra2.lean`), found by further scans of the kind of Statement 22; the open
classes drop from 1253704 to 1192837, by 4.9 % (2608 theorems of session 6 → 2665 in session 7). Statement 22
was rewritten accordingly (parts (c), (d)): eight sub-levels of `L` were then scanned completely and
exhausted; the scans for the classes with `16 ∥ k` are now complete
on all levels that were scanned, and the two classes that session 6 had found but not installed
are installed. Statement 21 was refereed independently in this session (see the note after its
proof). After the change everything was run again on the final state: build from scratch in a
clean copy, statement check and axiom check for all theorems, the count, and the explicit
solutions of Statement 17.

New in session 6: **Statement 21** (paper proof): a polynomial
solution on a class coprime to its modulus — with whatever rational coefficients — covers, among
the odd numbers, only what one family with *integer* parameters covers. So at an even `L` the
enumeration of the integer families is complete for the coprime classes; the question left open in
session 5 (can non-integer parameters give a class that the search cannot see?) is answered: no.
What the search does cut off is the size of the family modulus, and **Statement 22** removes that
bound on projections of `L`: all divisors of the levels `·23` and `·31` (and of two other
sub-products of `L`) were scanned as family moduli. This gave **63 more Lean theorems `mod_M_r`**
(file `lean/FiveOverN/Extra2.lean`) at the same `L`; the open classes drop from 1404129 to
1253704 (by 10.7 %). After the change everything was run again: build from scratch in a clean
copy, statement check and axiom check for all theorems, the count, and the explicit solutions of
Statement 17.

New in session 5: **two more Lean theorems `mod_M_r`** (`mod_785400_378421`, `mod_43141560_24053401`,
file `lean/FiveOverN/Extra.lean`) at the same modulus `L`; they remove 2122 of the open classes
(1406251 → 1404129). They come from a gap in the search of the earlier sessions, described and
closed in Statement 20: in the quadratic family I-cdk a parameter `k` divisible by 16 gives classes
whose period is only half the modulus under which the search had filed them. Also new: a check that
every theorem named `mod_M_r` has exactly the statement required in `PROBLEM.md` for its `M` and `r`
(asked of Lean for all theorems — 2545 then, 2740 now —, `py/stmt_check.py`; the earlier sessions had checked the axioms
and counted by the names). After the change everything was run again: build from scratch, statement
check, axiom check, the count, and the explicit solutions of Statement 17.
(Session 3 had added Section 5 with Statements 14–17 and `lean/FiveOverN/Families.lean`; session 4
Statement 12(a) as one Lean theorem, Statement 18 and Statement 19.)

## Summary

- **Every `n ≥ 2` with `n ≢ 1 (mod 278460)` is solvable** (`278460 = 2²·3²·5·7·13·17`). This is the
  result attributed in the literature to B. M. Stewart (1964) (quoted from memory, no source consulted);
  here it is proved in Lean by 44 theorems `mod_M_r` with `M | 278460`, and since session 4 also as ONE
  Lean theorem, `solvable_of_mod_278460_ne_one : ∀ n, 2 ≤ n → n % 278460 ≠ 1 → Solvable n` (the finite
  check that the 44 classes cover everything but the class of `1` is done by the Lean kernel).
- Beyond that: with `L = 774761126061499176600 = 2³·3³·5²·7²·11·13·17·19·23·29·31·37·41·43·47`, all
  residue classes mod `L` except **1057268** are proved solvable (2740 Lean theorems `mod_M_r`). All
  1057268 open classes are coprime to `L`.
  - share of all residue classes mod `L` proved: `1 − 1057268/774761126061499176600 ≈ 1 − 1.36·10⁻¹⁵`;
  - share of the classes coprime to `L` proved: `1 − 1057268/107462538999889920000 ≈ 1 − 0.98·10⁻¹⁴`.
  (Session 1 ended with `L = 5491605007488600` and uncovered coprime share `2.6·10⁻¹¹`; sessions 2–4
  with 1406251 open classes at the present `L`, session 5 with 1404129, session 6 with
  1253704, session 7 with 1192837.)
- The polynomial families of solutions are classified (Statements 10 and 11): for prime `n ≠ 5` every
  solution has one of two shapes, and there are exactly seven families in which the parameters are
  polynomials in `n`. The Lean theorems are instances of these seven families.
- In six of the seven families the residue classes have the obvious modulus as their period. In the
  seventh (I-cdk, the one that is quadratic in `n`) the period is only half of it when `4 | k`
  (Statement 20). The earlier search had overlooked this; it gives two further theorems at the same
  `L` (session 5).
- **The method is complete in the following sense** (Statement 21, complete proof on paper,
  refereed independently in session 7): if a class
  `r mod M` with `gcd(r, M) = 1` has any polynomial solution, then all odd `n` of the class satisfy
  the hypotheses of one of the seven families with integer parameters. Hence, for an even `L`, a
  class coprime to `L` can be covered by a polynomial-identity theorem with modulus dividing `L` if
  and only if it lies in an integer family class whose period divides `L` — exactly what the search
  enumerates (up to its bound on the moduli and its hit threshold).
- Scanning **all** divisors of a sub-product of `L` as family moduli, without a bound, is feasible
  and was done for the levels `·23` and `·31` and for several other sub-products of `L`
  (Statement 22). It gave the 63 theorems of session 6 and the further ones of sessions 7 and 8, and it
  shows where the method ends: of the classes modulo `m₂₃ = 281097016200` that
  still contain something open (235 of them), none can be covered by a polynomial identity with
  modulus dividing `m₂₃`; modulo `m₃₁ = 252706217563800` the same holds for all 5903 such
  classes (session 6: 235 and 5949), and likewise for ten further sub-products of `L`
  (Statement 22(d)). These two claims rest on Statement 21 and on the search scripts, not on Lean.
- The class `n ≡ 1 (mod L)` is among the open ones for every `L`, and **no polynomial identity can
  remove it** (Statement 14, complete proof; "polynomial identity" means `x, y, z ∈ ℚ[t]` for
  `n = Mt + 1`, valid for all large `t`): a polynomial solution on a class
  `r mod M` with `gcd(r, M) = 1` is automatically valid at `n = r` too, and `n = 1` is not solvable.
- On the other hand the share of the classes (all, or only the coprime ones) that are proved solvable
  can be pushed arbitrarily close to 1 by finitely many congruence theorems (Statement 15, complete
  proof): if `n + 1` has a divisor `≡ 4 (mod 5)`, then `n` is solvable.
- A prime `n ≠ 5` is solvable if and only if `5abcd = a + b + cn` or `5abcd = c + (a + b)n` has a
  solution in positive integers (Statement 16).
- Checked by Lean from end to end (Statement 18): all residue classes modulo `281097016200 =
  2³·3³·5²·7²·11·13·17·19·23` except 258 explicitly listed ones consist of solvable numbers, and
  **every `n` with `2 ≤ n < 1920538621` is solvable** (`Sieve.solvable_below_1920538621`).
- The set of the `n` that are not solvable has natural density `0`, and the non-solvable primes have
  relative density `0` among the primes (Statement 19; a consequence of Statement 15).
- **Every `n` with `2 ≤ n ≤ L ≈ 7.7·10²⁰` is solvable** (Statement 17): the Lean theorems leave only
  1057267 numbers `n` in this range (the open residues `> 1`), and each of them has an explicit solution
  (found and verified by the scripts in `py/`, exact integer arithmetic). By the Lean theorems and the
  count alone, every `n` with `2 ≤ n < 249614150385601` is solvable.

## 1. Three general lemmas

**Statement 1 (Lean: `FiveOverN.key`).** Let `n ≥ 1` and let `x, a, s, d₁, d₂, u, v` be natural numbers with

    5x = n + a,    a·s = d₁ + d₂,    n·x = d₁·u,    n·x = d₂·v.

Then `(x, su, sv)` consists of positive integers and `5/n = 1/x + 1/(su) + 1/(sv)`.

*Proof.* `5x = n + a ≥ 1` gives `x ≥ 1`, so `nx ≥ 1`, so `d₁, u, d₂, v ≥ 1`; then `as = d₁ + d₂ ≥ 2`
gives `s ≥ 1`. Further

    n(su·sv + x·sv + x·su) = n s²uv + s(nx·v + nx·u) = n s²uv + s(d₁u·v + d₂v·u)
                           = n s²uv + s(d₁ + d₂)uv = n s²uv + a s²uv = (n + a) s²uv = 5x·su·sv.  ∎

(In words: `5/n − 1/x = a/(nx)`, and `a/(nx) = (d₁+d₂)/(s·nx) = 1/(su) + 1/(sv)`.)

**Statement 2 (Lean: `FiveOverN.keyII`; "type II").** Let `n ≥ 1` and `a, b, c, d, e` natural numbers with
`5abd = n + e` and `ce = a + b`. Then `(abd, acdn, bcdn)` is a solution in positive integers.

*Proof.* `5abd = n + e ≥ 1` gives `a, b, d ≥ 1`; `ce = a + b ≥ 2` gives `c ≥ 1`. With
`x = abd, y = acdn, z = bcdn`:
`n(yz + xz + xy) = n·abcd²n·(cn + b + a) = abcd²n²·(cn + ce) = abc²d²n²(n + e) = abc²d²n²·5abd = 5xyz`. ∎

**Statement 3 (Lean: `FiveOverN.keyI`; "type I").** Let `n ≥ 1` and `a, b, c, d, e` natural numbers with
`5abd = ne + 1` and `ce = a + b`. Then `(abdn, acd, bcd)` is a solution in positive integers.

*Proof.* Positivity as before. With `x = abdn, y = acd, z = bcd`:
`n(yz + xz + xy) = n·abcd²·(c + bn + an) = n·abcd²·(c + cen) = n·abc²d²(1 + en) = n·abc²d²·5abd = 5xyz`. ∎

**Statement 4.** If `n` is solvable and `k ≥ 1`, then `kn` is solvable.

*Proof.* If `(x, y, z)` solves it for `n` then `(kx, ky, kz)` solves it for `kn`. ∎

## 2. Congruence families

In each statement `n ≥ 1`.

**Statement 5 (family II3).** Let `b, c, d ≥ 1` and `m = 5bcd − 1`. If `cn + b ≡ 0 (mod m)`, then `n` is solvable.

*Proof.* Put `a = (cn + b)/m`. Since `m ≡ −1 (mod c)`, `gcd(c, m) = 1`. From
`c(n + 5b²d) = (cn + b) + b(5bcd − 1) = (cn + b) + bm` we get `m | c(n + 5b²d)`, hence `m | n + 5b²d`;
put `e = (n + 5b²d)/m`. The same identity divided by `m` says `ce = a + b`. Finally
`m(n + e) = (5bcd − 1)n + n + 5b²d = 5bd(cn + b) = m·5abd`, so `5abd = n + e`. Apply Statement 2. ∎

The modulus `m` runs over all numbers `≡ 4 (mod 5)`, and there is no condition on `n mod 5`.
Examples: `(b,c,d) = (1,1,1)`: `n ≡ 3 (mod 4)`; `m = 9`: `n ≡ 4, 7, 8 (mod 9)`; `m = 19`: `n ≡ 9, 14, 15, 17, 18 (mod 19)`.

**Statement 6 (family I1).** Let `a, b, e ≥ 1` with `e | a + b`. If `5ab | ne + 1`, then `n` is solvable.

*Proof.* Statement 3 with `d = (ne + 1)/(5ab)`, `c = (a + b)/e`. ∎

**Statement 7 (family I2).** Let `b, d, e ≥ 1` with `e | 5b²d + 1`. If `5bd | ne + 1`, then `n` is solvable.

*Proof.* Put `a = (ne + 1)/(5bd)`. A common divisor of `e` and `5bd` divides `5b²d + 1` and `5b²d`, so
`gcd(e, 5bd) = 1`. From `5bd(a + b) = ne + (5b²d + 1) ≡ 0 (mod e)` we get `e | a + b`; put `c = (a + b)/e`
and apply Statement 3. ∎

**Statement 8 (family K).** Let `a ≥ 1` with `5 | n + a`, `x = (n + a)/5`, and let `d₁, d₂` be divisors of
`nx` with `a | d₁ + d₂`. Then `n` is solvable.

*Proof.* Statement 1 with `s = (d₁ + d₂)/a`, `u = nx/d₁`, `v = nx/d₂`. ∎

**Statement 9 (the four sub-families of K that are used).**
(a) *II-abe.* Let `a, b, e ≥ 1` with `e | a + b`. If `5ab | n + e`, then `n` is solvable.
(b) *II-bde.* Let `b, d, e ≥ 1`. If `n ≡ −e − 5b²d (mod 5bde)`, then `n` is solvable.
(c) *I-bck.* Let `b, c, k ≥ 1`. If `5bc | n + k` and `k | c + bn`, then `n` is solvable.
(d) *I-cdk.* Let `c, d, k ≥ 1`. If `5cd | n + k` and, with `b = (n + k)/(5cd)`, `k | c + bn`, then `n` is
solvable. If `gcd(k, 5cd) = 1`, the second condition is equivalent to `n² ≡ −5c²d (mod k)`.

*Proof.* (a) Statement 2 with `d = (n + e)/(5ab)`, `c = (a + b)/e`.
(b) `n + e + 5b²d = 5bde·c` with an integer `c`, and `c ≥ 1` because the left side is positive. Put
`a = ce − b`. Then `5bd·a = 5bde·c − 5b²d = n + e`, so `a ≥ 1` and `5abd = n + e`; also `ce = a + b`.
Statement 2.
(c) Statement 8 with `a := k`: `x = (n + k)/5` is a multiple of `bc`, so `d₁ = c` and `d₂ = bn` divide
`nx`, and `k | d₁ + d₂`.
(d) Statement 8 with `a := k`: `x = (n + k)/5 = bcd`, so `d₁ = c` and `d₂ = bn` divide `nx`, and
`k | d₁ + d₂`. For the last sentence: `5cd·(c + bn) = 5c²d + (n + k)n ≡ 5c²d + n² (mod k)`, and `5cd` is
invertible mod `k`. ∎

In (c) and (d) the solution is the triple of Statement 1, `(x, s·nx/c, s·x/b)` with `x = (n + k)/5` and
`s = (c + bn)/k`. In (d) `b` grows linearly with `n`, so `s` is quadratic in `n`; in the other six
families every parameter is constant or linear in `n`.

On a residue class `n = Mt + r` each of the seven families II3, I1, I2, II-abe, II-bde, I-bck, I-cdk
gives a solution whose entries are polynomials in `t` with natural coefficients; this is what the Lean
theorems contain.

## 3. Classification

**Statement 10 (shape of the solutions for prime `n`).** Let `n ≠ 5` be prime and
`5/n = 1/x + 1/y + 1/z` with positive integers. Then after reordering `x, y, z` there are positive
integers `a, b, c, d, e` with either
(II) `x = abd, y = acdn, z = bcdn`, `5abd = n + e`, `ce = a + b`, or
(I) `x = abdn, y = acd, z = bcd`, `5abd = ne + 1`, `ce = a + b`.

*Proof.* From `5xyz = n(xy + yz + zx)` and `n ∤ 5` we get `n | xyz`. Not all of `x, y, z` are divisible
by `n`, since otherwise `5 = n/x + n/y + n/z ≤ 3`.

*Case II: `n` divides exactly two of them*, say `y = ny'`, `z = nz'`, `n ∤ x`. Then
`5/n − 1/x = (y' + z')/(ny'z')`, i.e. `(5x − n)·y'z' = x(y' + z')`. Write `y' = ga`, `z' = gb` with
`gcd(a, b) = 1`: `(5x − n)·g·ab = x(a + b)`. As `gcd(ab, a + b) = 1`, `ab | x`; write `x = abw`:
`(5x − n)·g = w(a + b)`. Put `h = gcd(g, w)`, `g = hc`, `w = hd'` with `gcd(c, d') = 1`:
`(5x − n)·c = d'(a + b)`, so `d' | 5x − n`, and since `d' | x` also `d' | n`. As `n` is prime and
`n ∤ x`, `d' = 1`. So `x = abh`, `y = n·hc·a`, `z = n·hc·b`, and with `e = 5x − n ≥ 1`
(`e > 0` because `1/x < 5/n`): `ce = a + b`, `5abh = n + e`. This is (II) with `d = h`.

*Case I: `n` divides exactly one of them*, say `x = nx'`, `n ∤ yz`. Then
`(5x' − 1)/(nx') = (y + z)/(yz)`, i.e. `(5x' − 1)·yz = nx'(y + z)`. Write `y = ga`, `z = gb` with
`gcd(a, b) = 1`: `(5x' − 1)·g·ab = nx'(a + b)`. As `gcd(ab, a + b) = 1 = gcd(ab, n)`, `ab | x'`; write
`x' = abw`: `(5x' − 1)·g = nw(a + b)`. As `w | x'`, `gcd(w, 5x' − 1) = 1`, so `w | g`; write `g = wc`:
`(5x' − 1)·c = n(a + b)`. As `c | y`, `gcd(c, n) = 1`, so `n | 5x' − 1`; write `5x' − 1 = ne`. Then
`ce = a + b` and `5abw = ne + 1`, `x = abwn`, `y = acw`, `z = bcw`. This is (I) with `d = w`. ∎

So for prime `n ≠ 5` the solutions are exactly the ones produced by Statements 2 and 3. (For `n = 5` this
fails: `(3, 3, 3)`, `(2, 4, 4)`, `(2, 3, 6)` contain no multiple of 5.)

**Statement 11 (there are exactly seven polynomial families).** Let `n = n(t) = Mt + r` with `M ≥ 1`,
and let `a, b, c, d, e` be real polynomials in `t`, each positive for all large `t`.

(II) If `5abd = n + e` and `ce = a + b` as polynomials, then, after swapping `a` and `b` if necessary,
one of the following holds:
 1. `a, b, c, e` are constant, `d = (n + e)/(5ab)` (II-abe);
 2. `b, c, d` are constant, `a = (cn + b)/(5bcd − 1)`, `e = (n + 5b²d)/(5bcd − 1)` (II3);
 3. `b, d, e` are constant, `a = (n + e)/(5bd)`, `c = (a + b)/e` (II-bde).

(I) If `5abd = ne + 1` and `ce = a + b` as polynomials, then, after swapping `a` and `b` if necessary,
with `k := 5bcd − n` one of the following holds:
 4. `a, b, c, e` are constant, `d = (ne + 1)/(5ab)` (I1);
 5. `b, c, k` are constant, `d = (n + k)/(5bc)`, `e = (1 + 5b²d)/k`, `a = ce − b` (I-bck);
 6. `b, d, e, k` are constant, `ek = 1 + 5b²d`, `c = (n + k)/(5bd)`, `a = ce − b` (I2);
 7. `c, d, k` are constant, `b = (n + k)/(5cd)` is linear, `e = (1 + 5b²d)/k` is quadratic,
    `a = ce − b` (I-cdk).

*Proof.* All five polynomials have positive leading coefficients, so degrees add under multiplication
and `deg(a + b) = max(deg a, deg b)`. Write `α, β, γ, δ, ε` for the degrees of `a, b, c, d, e`, and
assume `α ≥ β` (swap `a, b`). In both cases `ce = a + b` gives `γ + ε = α`, and `a = ce − b`.

(II) Substituting `a = ce − b` into `5abd = n + e` gives `(5bcd − 1)·e = n + 5b²d` (∗).
If `ε ≥ 2`, then `deg(n + e) = ε`, so `α + β + δ = ε = α − γ`, hence `β = γ = δ = 0`; but then
`5bcd − 1` is a constant, it is non-zero because the right side of (∗) has degree 1 (`M ≥ 1`), and (∗)
shows that `e` has degree at most 1, a contradiction. So `ε ≤ 1`, `deg(n + e) = 1` and `α + β + δ = 1`.
If `δ = 1`: `α = β = 0`, so `γ = ε = 0`: case 1. Otherwise `α = 1`, `β = δ = 0`, and `γ + ε = 1`:
if `γ = 0`, `b, c, d` are constant, `5bcd − 1 > 0` by (∗) (both `e` and `n + 5b²d` are positive for
large `t`), (∗) gives `e`, and `(5bcd − 1)a = c(n + 5b²d) − b(5bcd − 1) = cn + b`:
case 2; if `ε = 0`, `b, d, e` are constant: case 3.

(I) `deg(ne + 1) = 1 + ε`, so `α + β + δ = 1 + ε = 1 + α − γ`, i.e. `β + γ + δ = 1`. Substituting
`a = ce − b` into `5abd = ne + 1` gives `e·k = 1 + 5b²d` (∗∗) with `k = 5bcd − n`.
If `δ = 1` (`b, c` constant): the right side of (∗∗) has degree 1, so either `e` is constant — then
`α = γ + ε = 0` and all of `a, b, c, e` are constant: case 4 — or `k` is constant: case 5.
If `γ = 1` (`b, d` constant): the right side of (∗∗) is constant, so `e` and `k` are constant: case 6.
If `β = 1` (`c, d` constant): the right side of (∗∗) is a quadratic polynomial which is `≥ 1` on all of
`ℝ`, so it has no real zero; `k = 5bcd − n` has degree at most 1, and if it had degree 1 its real zero
would be a zero of the right side. So `k` is a non-zero constant: case 7. ∎

All seven shapes occur (Section 2) and they are pairwise different (different sets of constant
parameters), so "exactly seven" is justified. Together with Statement 10: a family of solutions
`(x(t), y(t), z(t))` for `n = Mt + r` that is of type I or II with polynomial parameters has the
algebraic form of one of the seven families of Section 2. That the parameters `a, …, e` of a polynomial
solution triple can indeed be taken to be polynomials in `t` (with rational coefficients) is proved in
Statement 14 (Section 5) for `gcd(r, M) = 1`.

## 4. Residue classes proved solvable (all checked by Lean)

The files `lean/FiveOverN/Classes01.lean … Classes22.lean` (generated by `py/gen.py`, imported by
`Classes.lean`) contain 2542 theorems

    theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n

and `lean/FiveOverN/Results.lean` the given `mod_5_0`; `lean/FiveOverN/Extra.lean` (generated by
`py/gen_extra.py`, session 5) contains two more, `mod_785400_378421` and `mod_43141560_24053401`
(Statement 20), and `lean/FiveOverN/Extra2.lean` (generated by `py/gen_extra2.py`, sessions 6, 7 and 8)
contains 195 more (Statement 22). Together 2740 theorems: `mod_p_0` for the 15 primes `p ≤ 47`
(Statement 4 with an explicit solution for `p`), and 2725 classes coprime to their modulus, each an
instance of one of the seven families with explicit polynomials in `t` (`n = Mt + r`): 325 × II3,
158 × I1, 890 × I2, and 1352 instances of Statement 8 through `key`, with divisors `d₁, d₂` of the four
shapes of Statement 9 (94 of shape (a), 374 of shape (b), 400 of shape (c), 484 of shape (d)). Lean checks
the side conditions with `omega`/`grind`. The largest modulus is 103347047700. Every one of the 2740
theorems has exactly the statement displayed above for the `M` and `r` in its name: Lean accepts
`example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % M = r), Solvable n := @FiveOverN.mod_M_r` for all of them
(`py/stmt_check.py`), and `r < M` in every name.

**Statement 12 (Lean-checked + finite count).**
(a) The 44 theorems whose modulus divides `278460` cover every residue class mod `278460` except the
class of `1`. Hence every `n ≥ 2` with `n ≢ 1 (mod 278460)` is solvable.
(b) The 2740 theorems together cover every residue class mod `L = 774761126061499176600` except
1057268 classes, all coprime to `L` (`φ(L) = 107462538999889920000`).

*Proof.* Each theorem is proved in Lean (`lake build` succeeds; `#print axioms` was run on every one of
the 2740 theorems, see the log at the end of `NOTES.md`). That the classes cover what is claimed is a
finite computation: (a) by direct enumeration of the 278460 residues (`py/check_small.py`), (b) by exact
refinement prime by prime (`py/score3.py`, which reads only the theorem names from the Lean files and is
independent of the search code). The numbers of classes left open by the theorems with modulus dividing
the level are, level by level (primes ascending, full prime powers):
`2³`: 2, `·3³`: 24, `·5²`: 14, `·7²`: 44, `·11`: 111, `·13`: 100, `·17`: 93, `·19`: 207, `·23`: 248,
`·29`: 1074, `·31`: 6126, `·37`: 18101, `·41`: 116942, `·43`: 260775, `·47`: 1057268. ∎

(For the 2665 theorems of session 7 the counts from `·41` on were
118392, 289085, 1192837; the counts before `·41` were the present ones.)

(For the 2608 theorems of session 6 the counts from `·31` on were
6128, 18790, 123949, 300861, 1253704.)

(For the 2545 theorems of session 5 the counts from `·23` on were 254, 1205, 7049, 21311, 139507,
335317, 1404129.)

(Without the two theorems of session 5, i.e. for the 2543 theorems of sessions 2–4, the counts from
`·17` on were 95, 210, 258, 1216, 7086, 21383, 139817, 336298, 1406251.)

Since session 4, part (a) does not depend on Python any more: it is the Lean theorem
`FiveOverN.solvable_of_mod_278460_ne_one` (Statement 18(a)). For part (b), the level counts up to `·23`
of the 2543 older theorems (2, 24, 14, 44, 111, 100, 95, 210, 258) are reproduced inside Lean
(Statement 18(b)); the levels `·29` to `·47`, and the effect of the theorems of sessions 5 to 8
(`Extra.lean`, `Extra2.lean`) at all levels, rest on `py/score3.py` only (the level `·29` was also checked by the Lean kernel in session 4 for the
older theorems, with the same result 1216, but that check is not part of the project; see
Statement 18).

(All 1057268 open residues are listed, sorted, in `py/uncovered_all.txt`, written by
`py/score3.py ../lean --no-axioms --all`; the 2000 smallest also in `py/uncovered.txt`.)

The theorems for (a): `mod_p_0` for `p = 2, 3, 5, 7, 13, 17`, and 38 classes coprime to their modulus:
`mod_4_3`; `mod_5_2, mod_5_3, mod_5_4`; `mod_9_4, mod_9_7`; `mod_14_9, _11, _13`; `mod_15_11`;
`mod_34_27, _29, _33`; `mod_35_26, _31`; `mod_39_19, _31, _34, _37`; `mod_65_36, _51, _56`; `mod_85_66`;
`mod_119_99, _113`; `mod_130_41, _61, _81, _111`; `mod_170_111, _121, _161`; `mod_255_91, _241`;
`mod_510_211, _481`; `mod_1190_421, _701`. (Families: II3 for the moduli 4, 9, 14, 34, 39, 119; I1/I2 for
5, 15, 35, 65, 85, 130, 170, 255, 510; K for 1190.)

**Statement 13 (the class of 1 cannot be reached this way).** `n = 1` is not solvable, since
`1/x + 1/y + 1/z ≤ 3 < 5`. Consequently none of Statements 5–9 applies to a whole class
`n ≡ 1 (mod M)`: each of them, when its hypothesis holds for all `n ≡ r (mod M)`, `n ≥ 1`, proves all
these `n` solvable, including `n = 1` if `r = 1`.

So with these families, for any modulus `L`, the class `1 mod L` stays open and the share of the coprime
classes that can be proved is at most `1 − 1/φ(L)`. (This does not say that a theorem `mod_M_1` is false
or unprovable — it needs `n ≥ 2` only — but it would need an argument that is not a polynomial
identity: Statement 14 below shows that no polynomial solution `x, y, z ∈ ℚ[t]`, of whatever shape and
even if valid only for large `t`, exists on a class `1 mod M`.)

## 5. Polynomial identities: what they cannot do and what they can do

A *polynomial solution on the class `r mod M`* is a triple `x, y, z ∈ ℚ[t]` together with an integer
`t₀` such that for every integer `t ≥ t₀` the values `x(t), y(t), z(t)` are positive integers with
`5/n(t) = 1/x(t) + 1/y(t) + 1/z(t)`, where `n(t) = Mt + r`. Every Lean theorem `mod_M_r` of Section 4 is
proved by exhibiting one (with `t₀ = 0`).

**Lemma A.** Let `F ∈ ℚ(t)` be a rational function and `T` an infinite set of integers such that
`F(t)` is defined and is an integer for every `t ∈ T`. Then `F` is a polynomial.

*Proof.* Division with remainder: `F = S + P/Q` with `S, P, Q ∈ ℚ[t]`, `deg P < deg Q`. Choose an integer
`D ≥ 1` with `D·S ∈ ℤ[t]`. For `t ∈ T` the number `D·P(t)/Q(t) = D·F(t) − D·S(t)` is an integer, and
`P(t)/Q(t) → 0` as `|t| → ∞`. So `P(t) = 0` for all but finitely many `t ∈ T`; `P` has infinitely many
zeros, hence `P = 0`. ∎

**Lemma B.** Let `u, v ∈ ℚ[t]` and `T` an infinite set of integers such that `u(t)` and `v(t)` are
positive integers for every `t ∈ T`. Then there are an infinite subset `T₁ ⊆ T` and a polynomial
`g ∈ ℚ[t]` with `gcd(u(t), v(t)) = g(t)` for all `t ∈ T₁`.

*Proof.* Let `G` be a greatest common divisor of `u, v` in the principal ideal domain `ℚ[t]`, and
`u = GA`, `v = GB`. Then `A, B` are coprime, so `UA + VB = 1` with some `U, V ∈ ℚ[t]`. Choose positive
integers `λ, μ, ν` such that `G₁ = λG`, `A₁ = μA`, `B₁ = μB`, `νU`, `νV` all lie in `ℤ[t]`. Then
`λμ·u = G₁A₁`, `λμ·v = G₁B₁` and `(νU)·A₁ + (νV)·B₁ = μν`. For `t ∈ T`: `G₁(t) ≠ 0` (as `u(t) ≠ 0`), the
integer `δ(t) = gcd(A₁(t), B₁(t))` divides `μν`, and

    λμ·gcd(u(t), v(t)) = gcd(G₁(t)A₁(t), G₁(t)B₁(t)) = |G₁(t)|·δ(t).

The pair (sign of `G₁(t)`, `δ(t)`) takes only finitely many values, so it is constant, say `(σ, δ)`, on
an infinite subset `T₁ ⊆ T`. Put `g = σδ·G₁/(λμ)`. ∎

**Statement 14 (a polynomial solution on a class extends down to `n = r`; none exists for `r = 1`).**
Let `M ≥ 1`, `r ≥ 1` with `gcd(r, M) = 1`, `n(t) = Mt + r`, and let `(x, y, z; t₀)` be a polynomial
solution on the class `r mod M`. Then:
(a) After a permutation of `x, y, z` there are polynomials `a, b, c, d, e ∈ ℚ[t]`, positive for all
large `t`, that form one of the seven families of Statement 11 and satisfy, as polynomial identities,
`(x, y, z) = (abd, acdn, bcdn)` (families 1–3) or `(x, y, z) = (abdn, acd, bcd)` (families 4–7).
(The values of `a, …, e` are positive integers at infinitely many integers `t`, but not necessarily at
all of them. Example: `n = 5t + 2`, `(x, y, z) = (t + 1, n(t + 1)/2, n(t + 1))` is a polynomial solution
on the class `2 mod 5`; it is family 1 with `a = 1, b = 2, c = 1, e = 3` and `d = (t + 1)/2`.)
(b) For **every** integer `t` with `n(t) ≥ 1` (in particular for all `t ≥ 0`), `x(t), y(t), z(t)` are
positive integers and `5/n(t) = 1/x(t) + 1/y(t) + 1/z(t)`. In particular `r` itself is solvable.
(c) There is no polynomial solution on a class `1 mod M`, for any `M ≥ 1` (whichever representative
`r ≡ 1 (mod M)`, `r ≥ 1`, is used to write `n(t) = Mt + r`).

*Proof.* *Step 0.* The polynomial `5xyz − n(yz + xz + xy)` vanishes at all integers `t ≥ t₀`, so it is
zero. Each of `x, y, z` takes integer values at all integers `t ≥ t₀`, hence at all integers: a
polynomial of degree `D` with integer values at `t₀, t₀ + 1, …, t₀ + D` is an integer combination of the
binomial polynomials `C(t − t₀, j)`, `0 ≤ j ≤ D` (Newton's forward difference formula), and these are
integer-valued on `ℤ`.

*Step 1 (integer parameters on an infinite set).* By Dirichlet's theorem (`gcd(r, M) = 1`) the set
`T₀ = {t ≥ t₀ : n(t) is prime, n(t) ≠ 5}` is infinite. For `t ∈ T₀`, Statement 10 applies to the integers
`x(t), y(t), z(t)`. There are two cases and six orderings, so on an infinite subset `T ⊆ T₀` the same
case occurs with the same ordering; rename `x, y, z` so that this ordering is the one of Statement 10.
For `t ∈ T` let `a(t), …, e(t)` be the positive integers constructed in the proof of Statement 10. That
proof shows that they are obtained as follows (in Case II there `d' = 1`, so `w = h = d` and `c = g/w`;
in Case I `d = w`, `c = g/w`):

 - Case II: `y' = y/n`, `z' = z/n`, `g = gcd(y', z')`, `a = y'/g`, `b = z'/g`, `d = x/(ab)`, `c = g/d`,
   `e = 5x − n`;
 - Case I: `x' = x/n`, `g = gcd(y, z)`, `a = y/g`, `b = z/g`, `d = x'/(ab)`, `c = g/d`,
   `e = (5x' − 1)/n`;

all divisions being exact in `ℤ`.

*Step 2 (the parameters are polynomials).* Case II: the rational functions `y/n`, `z/n` have integer
values on `T`, so they are polynomials `y', z'` (Lemma A). By Lemma B there are an infinite `T₁ ⊆ T` and
a polynomial `g̃` with `g(t) = g̃(t)` on `T₁`. Then `ã = y'/g̃`, `b̃ = z'/g̃`, `d̃ = x/(ãb̃)`, `c̃ = g̃/d̃` are
rational functions with integer values on `T₁`, so (Lemma A, applied one after the other) they are
polynomials; `ẽ = 5x − n` is a polynomial. Case I: `x' = x/n` is a polynomial (Lemma A), Lemma B
applied to `y, z` gives `T₁` and `g̃`, and `ã = y/g̃`, `b̃ = z/g̃`, `d̃ = x'/(ãb̃)`, `c̃ = g̃/d̃`,
`ẽ = (5x' − 1)/n` are polynomials by Lemma A.

So there are `ã, …, ẽ ∈ ℚ[t]` whose values on `T₁` are the positive integers `a(t), …, e(t)`. `T₁` is an
infinite set of integers bounded below, so it is unbounded above; a polynomial that is positive at
arbitrarily large `t` has a positive leading coefficient and is positive for all large `t`. The
relations of Statement 10 hold at all `t ∈ T₁`, hence identically: in Case II
`x = ãb̃d̃`, `y = ãc̃d̃n`, `z = b̃c̃d̃n`, `5ãb̃d̃ = n + ẽ`, `c̃ẽ = ã + b̃`; in Case I
`x = ãb̃d̃n`, `y = ãc̃d̃`, `z = b̃c̃d̃`, `5ãb̃d̃ = nẽ + 1`, `c̃ẽ = ã + b̃`. Statement 11 applies (swap `ã, b̃`
and `y, z` if necessary) and gives one of the seven families. This is (a). From now on write `a, …, e`
for these polynomials.

*Step 3 (positivity wherever `n ≥ 0`).* In each of the seven families every one of the polynomials
`a, b, c, d, e` is positive at every real `t` with `n(t) ≥ 0`. Indeed, a parameter that is constant is a
positive constant (it is positive for large `t`), and for the others, family by family:

 1. `d = (n + e)/(5ab)`.
 2. `5bcd − 1 > 0` (shown in the proof of Statement 11), `a = (cn + b)/(5bcd − 1)`,
    `e = (n + 5b²d)/(5bcd − 1)`.
 3. `a = (n + e)/(5bd)`, `c = (a + b)/e`.
 4. `d = (ne + 1)/(5ab)`.
 5. – 7. Here `k = 5bcd − n` is a constant with `e·k = 1 + 5b²d`; `e` and `1 + 5b²d` are positive for
    large `t`, so `k > 0`. Moreover `a·k = (ce − b)k = c(1 + 5b²d) − b(5bcd − n) = c + bn`, so
    `a = (c + bn)/k`. Family 5: `d = (n + k)/(5bc)`, `e = (1 + 5b²d)/k`, `a = (c + bn)/k`.
    Family 6: `c = (n + k)/(5bd)`, `a = (c + bn)/k`. Family 7: `b = (n + k)/(5cd)`,
    `e = (1 + 5b²d)/k`, `a = (c + bn)/k`.

In each line the right-hand sides are positive when `n ≥ 0` (take the formulas in the order written).

*Step 4.* Let `t` be an integer with `n(t) ≥ 1`. By (a) and Step 3, `x(t), y(t), z(t)` are products of
positive numbers, so they are positive; by Step 0 (not by integrality of the parameters, which may
fail) they are integers, and they satisfy `5xyz = n(yz + xz + xy)`. This is (b); `t = 0` gives a solution
for `n = r`. (c): if `r ≡ 1 (mod M)`, `r ≥ 1`, then `t = (1 − r)/M` is an integer with `n(t) = 1`, so by
(b) `n = 1` would be solvable; but it is not (`1/x + 1/y + 1/z ≤ 3 < 5`; Lean:
`FiveOverN.not_solvable_one`). ∎

Remarks. (i) Results of this kind for `m/n` are due to Schinzel (polynomial identities for sums of
three unit fractions); I quote their existence from memory and did not consult them. The proof above
is self-contained up to Dirichlet's theorem.
(ii) What (c) excludes: a theorem `mod_M_1` cannot be proved by giving `x, y, z` as polynomials in `t`
(`n = Mt + 1`), nor by splitting the class into finitely many subclasses each treated by a polynomial
identity (one of the subclasses is again a class of `1`). It does not exclude a proof of another kind.
(iii) Unlike for `4/n`, where no class of a quadratic residue has a polynomial solution (Mordell,
Schinzel; quoted from memory), (b) is no obstruction for `r ≥ 2` beyond "`r` is solvable". A class
`r mod M` with `r ≥ 2` that is open for the modulus `M` is split, and partly covered, as soon as a family
modulus whose class contains `r` divides the modulus used.
(iv) The identities of Step 3 and an instance of Lemma B were also tested numerically
(`py/check14.py`).
(v) Together with Statement 12(a): a residue class modulo `278460` has a polynomial solution if and
only if it is not the class of `1`.

**Statement 15 (the provable share tends to 1).**
(a) (Lean: `FiveOverN.solvable_of_dvd_succ`.) If `n ≥ 1` and `n + 1` has a positive divisor
`m ≡ 4 (mod 5)`, then `n` is solvable: with `d = (m + 1)/5` and `a = (n + 1)/m`,

    5/n = 1/(ad) + 1/(adn) + 1/(dn).

(b) Let `q₁ < q₂ < …` be the primes `≡ 4 (mod 5)` (19, 29, 59, 79, 89, 109, …) and `Q_k = q₁⋯q_k`. The `k`
results "every `n ≥ 2` with `n ≡ q_i − 1 (mod q_i)` is solvable" (`i ≤ k`) cover all residue classes
modulo `Q_k` except the share `∏_{i≤k} (1 − 1/q_i)`, and all classes coprime to `Q_k` except the share
`∏_{i≤k} (1 − 1/(q_i − 1))` of the coprime classes. Both products tend to `0` as `k → ∞`.
Consequently, for every `ε > 0` there is a finite set of theorems of the form required in `PROBLEM.md`
for which both shares exceed `1 − ε`. On the other hand the share of the coprime classes is never `1`
when the theorems are proved by polynomial identities: the class `1 mod L` (`L` the least common
multiple of the moduli) can only be covered by a theorem `mod_M_1` with `M | L`, which Statement 14(c)
excludes.

*Proof.* (a) `1/(ad) + 1/(adn) + 1/(dn) = (n + 1 + a)/(adn) = (am + a)/(adn) = (m + 1)/(dn) = 5/n`.
(This is Statement 5 with `b = c = 1`.)
(b) By (a) with `m = q_i`, every `n ≡ −1 (mod q_i)` is solvable. By the Chinese remainder theorem a class
modulo `Q_k` is a tuple of residues modulo the `q_i`; the uncovered classes are those with no component
equal to `−1`, a share `∏(q_i − 1)/q_i`; the coprime classes are the tuples without a component `0`,
and the uncovered ones among them are those with all components outside `{0, −1}`, a share
`∏(q_i − 2)/(q_i − 1)`. Finally `∏(1 − u_i) ≤ exp(−Σ u_i)` and `Σ 1/q_i = ∞` (Dirichlet: the sum of the
reciprocals of the primes in the progression `4 mod 5` diverges). ∎

The convergence in (b) is very slow (the product over the first 4000 such primes is still `0.69`,
`py/check16.py`); the chain of moduli of Section 4, which uses all seven families, is incomparably
faster. (b) is only meant to show that the supremum of the attainable shares is `1`.

**Statement 16 (one equation per type; Lean: `FiveOverN.typeII`, `FiveOverN.typeI` for the "if" part).**
Let `n ≥ 1`.
(II) If `a, b, c, d ≥ 1` and `5abcd = a + b + cn`, then `(abd, acdn, bcdn)` is a solution.
(I) If `a, b, c, d ≥ 1` and `5abcd = c + (a + b)n`, then `(abdn, acd, bcd)` is a solution.
Conversely, if `n ≠ 5` is prime and solvable, then one of the two equations has a solution in positive
integers. Equivalently: a prime `n ≠ 5` is solvable if and only if there are `a, b ≥ 1` such that
`an + b` or `(a + b)n` has a positive divisor `≡ −1 (mod 5ab)`.

*Proof.* (II) `n(yz + xz + xy) = n·abcd²n·(cn + b + a) = abcd²n²·5abcd = 5·abd·acdn·bcdn`.
(I) `n(yz + xz + xy) = n·abcd²·(c + bn + an) = n·abcd²·5abcd = 5·abdn·acd·bcd`.
Converse: by Statement 10 there are `a, …, e ≥ 1` with `ce = a + b` and either `5abd = n + e`, which
multiplied by `c` gives `5abcd = cn + a + b`, or `5abd = ne + 1`, which multiplied by `c` gives
`5abcd = (a + b)n + c`.
Reformulation: `5abcd = a + b + cn` says `a(5bcd − 1) = cn + b`, i.e. `cn + b` has the divisor
`5bcd − 1 ≡ −1 (mod 5bc)` (this is the first alternative, with the pair `(c, b)` in the role of
`(a, b)`); `5abcd = c + (a + b)n` says
`c(5abd − 1) = (a + b)n`, i.e. `(a + b)n` has the divisor `5abd − 1 ≡ −1 (mod 5ab)`. Conversely a
positive divisor `≡ −1 (mod 5bc)` of `cn + b` has the form `5bcd − 1` with `d ≥ 1`, and the cofactor is
`a`; likewise in the other case. ∎

(Checked against a brute-force search for all primes `n < 200`: `py/check16.py`.) The Lean file
`lean/FiveOverN/Families.lean` contains, besides `typeII`, `typeI`, `solvable_of_dvd_succ` and
`not_solvable_one`, the general forms of all seven families:
Statement 5 (`famII3`: if `(c·n + b) % (5·b·c·d − 1) = 0` then `n` is solvable), Statement 6 (`famI1`),
Statement 9(a) (`famIIabe`), Statement 9(b) (`famIIbde`), Statements 9(c) and 9(d) together (`famIk`:
if `n + k = 5bcd` and `k | c + bn` then `n` is solvable), and Statement 7 in the form of family 6 of
Statement 11 (`famI2`: if `e·k = 1 + 5b²d` and `5bd | n + k` then `n` is solvable; this is the hypothesis
of Statement 7 with `k = (5b²d + 1)/e`, because `e(n + k) = (ne + 1) + 5b²d` and `gcd(e, 5bd) = 1`).
These lemmas are not named `mod_M_r` and do not enter the count of Section 4.

**Statement 17 (the conjecture holds for all `n ≤ L ≈ 7.7·10²⁰`; Lean theorems + finite computations).**
(a) Every `n` with `2 ≤ n < 249614150385601` (`≈ 2.49·10¹⁴`) is solvable.
(b) Every `n` with `2 ≤ n ≤ L = 774761126061499176600` is solvable.

*Proof.* Let `2 ≤ n ≤ L`. If `n = L`, then `n` is even (`mod_2_0`). Otherwise `n` is its own residue
modulo `L`, and by Statement 12(b) either `n` lies in the class of one of the 2740 Lean theorems, or `n`
is one of the 1057268 open residues. The two smallest open residues are `1` and `249614150385601`;
this gives (a). For (b): for each of the 1057267 open residues `r > 1` the file
`py/all_solutions.txt.gz` contains numbers `a, d₁, d₂` with `5 | r + a`, `d₁ | r·x`, `d₂ | r·x`
(`x = (r + a)/5`) and `a | d₁ + d₂`; by Statement 8 (Statement 1) `(x, r·x·s/d₁, r·x·s/d₂)` with
`s = (d₁ + d₂)/a` is a solution. `py/verify_all.py` (which does not use the search code) recomputes
`x, y, z` for every line, checks `5xyz = r(yz + xz + xy)` in exact integer arithmetic, and checks that
the lines are exactly the open residues `> 1` of `py/uncovered_all.txt` (written by `py/score3.py --all`).
Its output (session 8, on the final theorem set): `solutions verified: 1057267 of 1057267
residues > 1`. ∎

This statement is not checked by Lean as a whole: it combines the Lean theorems with the exact count
of `score3.py` (as Statement 12(b) does) and with 1057267 explicit solutions checked by integer
arithmetic. All of these solutions were found with `a = 5x − r ≤ 159` and with divisors of the
3000-smooth part of `x` only (`py/solve_all.py`, 30 seconds on 14 cores). The smallest `n ≥ 2` that is
not covered by (b) is `n = L + 1`. It is solvable too (`a = 9`, `x = 154952225212299835322`,
`py/beyond_L.py`, as are the next two numbers in open classes), so it is no candidate for a
counterexample; what is missing is a proof for whole classes. The same scripts would extend (b) to
`n ≤ kL` with `1057268·(k − 1)` further explicit solutions, which I did not do. I did not compare the
bound with the literature (no sources consulted).

**Statement 18 (the count of the open classes inside Lean; files `Stewart.lean`, `Sieve.lean`).**
(a) (Lean: `FiveOverN.solvable_of_mod_278460_ne_one`.) Every `n ≥ 2` with `n % 278460 ≠ 1` is solvable.
(b) (Lean: `FiveOverN.Sieve.sieve_level_m`.) For each of the nine moduli
`m = 8, 216, 5400, 264600, 2910600, 37837800, 643242600, 12221609400, 281097016200`
(the products of the prime powers `2³, 3³, 5², 7², 11, 13, 17, 19, 23` in this order) there is an
explicit list `open_m` of residues modulo `m`, with `2, 24, 14, 44, 111, 100, 95, 210, 258`
entries respectively, such that every `n ≥ 2` whose residue `n % m` is not in `open_m` is solvable.
(c) (Lean: `FiveOverN.Sieve.solvable_below_1920538621`.) Every `n` with `2 ≤ n < 1920538621` is
solvable.

*Proof.* All three are Lean theorems (no `sorry`, no `native_decide`; axioms `propext`,
`Classical.choice`, `Quot.sound`). The two files are generated by `py/gen_stewart.py` and
`py/gen_sieve.py`, but nothing that Python computes is trusted: the lists are data, and Lean checks
what is claimed about them. The mathematical content of the Lean proofs is the following.

(a) By `mod_2_0, mod_4_3, mod_5_0, mod_5_2, mod_5_3, mod_5_4` we may assume `n ≡ 1 (mod 20)`. Then
`ρ = n % 278460 = 20j + 1` with `0 ≤ j < 13923`, and `j ≠ 0` because `ρ ≠ 1`. A Boolean function
`cov278460 ρ` tests whether `ρ % M = r` for one of the 44 theorems `mod_M_r` with `M | 278460`; if it
is true, that theorem applies to `n`, because `n % M = (n % 278460) % M`. The Lean kernel evaluates
`cov278460 (20j + 1)` for all `0 < j < 13923` and finds `true` every time
(`allBelow278460_all`, by `decide +kernel`).

(b) *One step of the sieve* (`Sieve.step`). Let `m, q ≥ 1`, let `O, O'` be finite lists of numbers and
`cov` a Boolean function such that (i) every `n ≥ 2` with `n % m ∉ O` is solvable, (ii) every `n ≥ 2`
with `cov(n % mq)` true is solvable, (iii) for every `o ∈ O` and every `0 ≤ j < q`: `cov(o + mj)` is
true or `o + mj ∈ O'`. Then every `n ≥ 2` with `n % mq ∉ O'` is solvable. Indeed, if `n % m ∉ O`, use
(i). Otherwise put `o = n % m ∈ O` and `j = (n % mq) / m`; then `j < q` and
`o + mj = (n % mq) % m + m·((n % mq)/m) = n % mq`. By (iii) and `n % mq ∉ O'`, `cov(n % mq)` is true;
use (ii).
The chain starts with `m = 1`, `O = [0]` (where (i) is empty) and applies the step with
`q = 8, 27, 25, 49, 11, 13, 17, 19, 23`. At the step to the modulus `m' = mq`, `cov` tests the
classes of the theorems `mod_M_r` with `M | m'` and `M ∤ m` (2, 3, 9, 11, 21, 13, 18, 34, 40
theorems), so (ii) holds by these theorems, and (iii) is a finite computation (`|O|·q` lifts) which
the Lean kernel carries out (`chk_m`, by `decide +kernel`, in pieces of 32 elements of `O`).

(c) The two smallest entries of `open_281097016200` are `1` and `1920538621`. The kernel checks that
every entry is `1` or `≥ 1920538621`; so for `2 ≤ n < 1920538621` the residue `n % 281097016200 = n`
is not in the list, and (b) applies. ∎

The two files were generated in session 4 from the 2543 theorems of `Classes*.lean` and
`Results.lean`; they do not use the two theorems of `Extra.lean` (session 5), both of whose moduli
divide `643242600·23·29`. The numbers of entries in (b) agree with the level counts of
`py/score3.py` for those 2543 theorems (Statement 12); with the theorem `mod_785400_378421` in
addition, 2, 3 and 4 of the entries of the last three lists are covered (93, 207, 254 open classes
instead of 95, 210, 258), and the theorems of `Extra2.lean` (sessions 6 to 8, Statement 22) cover 6
more entries of the last list. The Lean statements are true as they stand; the lists are just not
minimal any more. All
entries are coprime to their modulus (`py/sieve_info.py`), so the last level says: among the
`φ(281097016200) = 45984153600` coprime classes all but 258 (a share `5.6·10⁻⁹`) are proved, by
Lean alone. The chain stops at the prime 23 only to keep the build light (these theorems do not count
for the score, so they must not endanger the build): the next level (`·29`: 92 more theorems, 1216
open classes modulo `8151813469800`, smallest entry `> 1` equal to `4483206001`) was generated and
accepted by the Lean kernel in session 4 in exactly the same way, but it costs 35 seconds and 2–5 GB
of memory, and the level after that (`·31`: 227 more theorems, 7086 open classes modulo
`252706217563800`) was accepted too but took 10 minutes; neither is in the project (regenerate with
`python3 py/gen_sieve.py lean 29`; see `NOTES.md`). Part (c) is far weaker than Statement 17 (which
reaches `7.7·10²⁰` but relies on Python for the count and for 1057267 solutions); it is what is
certified by Lean without any other program.

**Statement 19 (density zero).** Let `q₁ < q₂ < …` be the primes `≡ 4 (mod 5)` and `Q_k = q₁⋯q_k`, as
in Statement 15.
(a) For every `k ≥ 1` and every real `X ≥ 1`, the number of `n ≤ X` that are not solvable is at most
`X·∏_{i≤k}(1 − 1/q_i) + Q_k`. Consequently the set of the `n` that are not solvable has natural
density `0`.
(b) The number of primes `p ≤ X` that are not solvable is `o(π(X))` as `X → ∞`.

*Proof.* (a) If `n` is not solvable, then by Statement 15(a) `n + 1` is divisible by no `q_i`, so `n`
lies in one of `∏_{i≤k}(q_i − 1)` residue classes modulo `Q_k` (Chinese remainder theorem). A residue
class modulo `Q_k` contains at most `X/Q_k + 1` positive integers `n ≤ X`. So the number in question is
at most `∏(q_i − 1)·(X/Q_k + 1) ≤ X·∏(1 − 1/q_i) + Q_k`. Divide by `X` and let `X → ∞`: the upper
density of the set is at most `∏_{i≤k}(1 − 1/q_i)` for every `k`, and this tends to `0` as `k → ∞`
(proof of Statement 15(b); this is where Dirichlet's theorem, in the form `Σ 1/q_i = ∞`, is used).
(b) Fix `k`. A prime `p ∉ {q₁, …, q_k}` that is not solvable lies in a class `a mod Q_k` with `a ≢ 0`
and `a ≢ −1` modulo every `q_i`; there are `∏(q_i − 2)` such classes, all coprime to `Q_k`. By the
prime number theorem for arithmetic progressions each of them contains `(1 + o(1))·π(X)/φ(Q_k)` primes
`p ≤ X`, and `φ(Q_k) = ∏(q_i − 1)`. So the number of non-solvable primes `p ≤ X` is at most
`k + (1 + o(1))·π(X)·∏_{i≤k}(q_i − 2)/(q_i − 1)`, and the upper limit of its ratio to `π(X)` is at most
`∏_{i≤k}(1 − 1/(q_i − 1))` for every `k`; this product tends to `0` as `k → ∞` (Statement 15(b)). ∎

Remarks. (i) Statement 19 uses one family only (II3 with `b = c = 1`). Much stronger bounds for the
number of exceptions are known for `m/n` in general (Vaughan; quoted from memory, no source
consulted); nothing of that strength is proved here.
(ii) The explicit theorems give explicit bounds for the upper density of the non-solvable `n`:
at most `1057268/L ≈ 1.36·10⁻¹⁵` by Statement 12(b) (Lean theorems + Python count), and at most
`258/281097016200 ≈ 9.2·10⁻¹⁰` by Statement 18(b) (Lean alone).

**Statement 20 (family I-cdk with `4 | k`: the period is half of `5cdk`; two new classes).**
(a) Let `c, d, k ≥ 1` with `gcd(k, 5cd) = 1` and `4 | k`, and put `m = 5cdk/2`. If `n ≥ 1` satisfies
`n ≡ −k (mod 5cd)` and `n² ≡ −5c²d (mod k)`, then so does every `n' ≥ 1` with `n' ≡ n (mod m)`.
Hence (Statement 9(d)) every `n' ≥ 1` in the residue class of `n` modulo `m` is solvable.
(b) (Lean: `FiveOverN.mod_785400_378421`, `FiveOverN.mod_43141560_24053401`, file `Extra.lean`.)
Every `n ≥ 2` with `n ≡ 378421 (mod 785400)` is solvable (this is (a) with
`(c, d, k) = (15, 11, 1904)`, `1904 = 16·7·17`, `m = 825·952`), and every `n ≥ 2` with
`n ≡ 24053401 (mod 43141560)` is solvable (`(c, d, k) = (3, 667, 8624)`, `8624 = 16·7²·11`,
`m = 10005·4312`).

*Proof.* (a) Let `n' = n + mt` with an integer `t`. Since `k/2` is an integer, `5cd | m`, so
`n' ≡ n ≡ −k (mod 5cd)`. Further

    n'² − n² = mt·(2n + mt) = (5cdk/2)·t·(2n + (5cdk/2)·t) = 5cdk·t·(n + (5cdk/4)·t),

and `k/4` is an integer, so `k | n'² − n²`. By Statement 9(d) (`gcd(k, 5cd) = 1`) the two congruences
are the hypothesis of family I-cdk.
(b) These are Lean theorems; their proofs give `x = (n + k)/5`, `d₁ = c`, `d₂ = bn` with
`b = x/(cd)` and `s = (c + bn)/k` as polynomials in `t` (`n = mt + r`) and apply Statement 1. For
`r = 378421`: `n + k = 825·461`, `b = 461`, `c + bn = 174452096 = 1904·91624`. ∎

Why this is a separate statement. The search of sessions 1–4 (`py/step.py`) filed every class of
I-cdk under the modulus `5cdk` and looked only at moduli dividing `L`. That is complete for odd `k`
(for an odd prime power `pⁱ` and `n` prime to `p` the residue of `n²` modulo `pⁱ` determines `n`
modulo `pⁱ` up to sign, so the period is exactly `pⁱ`) but not for `k` divisible by 4. `L` contains
`2³`; the classes with `4 ∥ k` or `8 ∥ k` were within its reach anyway (`5cdk` can divide `L`), but for
`16 ∥ k` the number `5cdk` contains `2⁴` and does not divide `L`, although by (a) the class has the
period `5cdk/2`, which can divide `L`. `py/step16.py` generates exactly these classes: for all 6174
moduli `m = 40·c·d·k₀ | L` (`k = 16k₀`) with `m ≤ 2·10⁸` there are two classes that contain open
residue classes, the two of (b); they cover 1836 and 286 of the 1406251 classes that were open
(and at the low levels: 2 of the 95 classes open modulo `2³·3³·5²·7²·11·13·17`). For the other six
families, and classes coprime to the modulus, the period is the full modulus (the congruences are
linear in `n` with invertible coefficients), so they have no such gap. The gain is small (0.15 % of
the open classes), but it costs nothing: `L` does not grow.

**Statement 21 (non-integer parameters give nothing new on odd `n`; the family search is complete
for an even modulus).** An *integer family set* is the set `F` of all `n ≥ 1` that satisfy the
hypothesis of one of the seven families with fixed positive integer parameters:
II3`(b,c,d)`: `5bcd − 1 | cn + b` (Statement 5); I1`(a,b,e)`: `e | a + b`, `5ab | ne + 1`
(Statement 6); I2`(b,d,e)`: `e | 5b²d + 1`, `5bd | ne + 1` (Statement 7); II-abe`(a,b,e)`: `e | a + b`,
`5ab | n + e` (9(a)); II-bde`(b,d,e)`: `5bde | n + e + 5b²d` (9(b)); I-bck`(b,c,k)`: `5bc | n + k`,
`k | c + bn` (9(c)); I-cdk`(c,d,k)`: `5cd | n + k`, `k | c + bn` with `b = (n + k)/(5cd)` (9(d)).
Every `n ∈ F` is solvable (Section 2), and `F` is a union of residue classes modulo its *nominal
modulus* `m_F = 5bcd − 1, 5ab, 5bd, 5ab, 5bde, 5bck, 5cdk`.

(a) Let `M ≥ 1`, `gcd(r, M) = 1`, and suppose that the class `r mod M` has a polynomial solution
(definition at the beginning of Section 5). Then there is an integer family set `F` that contains
every **odd** `n ≥ 1` with `n ≡ r (mod M)`. If the solution belongs to family 2, 4 or 6 of
Statement 11 (II3, I1, I2), `F` contains every `n ≥ 1` with `n ≡ r (mod M)`. If `F` is of type I-bck
then `gcd(k, 5bc) = 1`, and if it is of type I-cdk then `gcd(k, 5cd) = 1`.

(b) Let `L` be even and `gcd(ρ, L) = 1`. The class `ρ mod L` lies in a class `r mod M` with `M | L`
that has a polynomial solution if and only if there are an integer family set `F` and a divisor `g`
of `L` such that `F` contains every `n ≥ 1` with `n ≡ ρ (mod g)`. In that case, for the six families
other than I-cdk, `F` is one residue class modulo `m_F` and `m_F | g`; for I-cdk, `gcd(k, 5cd) = 1`
and, with `2ʲ ∥ k`, `g` is a multiple of `5cd·(k/2ʲ)·2^μ`, where `μ = 0, 1, 1, 1` for `j = 0, 1, 2, 3`
and `μ = j − 1` for `j ≥ 4`.

In words: a theorem `mod_M_r` with `gcd(r, M) = 1` that is proved by exhibiting polynomials
`x, y, z` — whatever their shape, with whatever rational coefficients — covers, among the odd
numbers, only what one integer family set covers. So for the classes coprime to an even `L`, the
enumeration of the integer families with period dividing `L` (`py/step.py` for nominal moduli
dividing `L`, `py/step16.py` for I-cdk with `16 ∥ k`; for `2³ ∥ L` the list in (b) allows exactly
`j ≤ 4`) loses nothing: the only limits of the search of sessions 1–5 are its bound on the moduli
and its threshold on the number of hits. This settles the question left open in session 5.
The restriction to odd `n` is necessary: the class `6 mod 35` has the polynomial solution
`(n(n+1)(n+14)/70, (n+1)(n+14)/70, (n+14)/5)` (family 5 with `(b, c, k) = (1, 1, 14)`; for
`n ≡ 6 (mod 35)`, `7 | n + 1`, `5 | n + 14` and one of `n + 1`, `n + 14` is even; the sum of the
reciprocals is `70/(n(n+14)) + 5/(n+14) = 5/n`), I-bck`(1,1,14)` is only `n ≡ 41 (mod 70)`, and
**no** integer family set contains the whole class `6 mod 35`. Proof of the last claim: let `F`
contain all `n ≡ 6 (mod 35)`; in every family except II3 the hypothesis at `n = 6` contains
`5 | 6e + 1`, `5 | 6 + e` or `5 | 6 + k`, i.e. `e ≡ 4 (mod 5)` resp. `k ≡ 4 (mod 5)`, and
differences of the hypothesis at `n = 6, 41, 76` bound the modulus. II3: `m = 5bcd − 1` divides
`c·35` (difference of `n = 6, 41`) and is prime to `c`, so `m | 35`, but no divisor of `35` is
`≡ 4 (mod 5)`. I1, II-abe: `5ab | 35e` (and `gcd(e, 5ab) = 1`, as `5ab | 6e + 1`) resp.
`5ab | 35`, so `ab | 7` and `e | a + b ∈ {2, 8}`, so
`e = 4`, `{a, b} = {1, 7}`; but `35 ∤ 6·4 + 1` and `35 ∤ 6 + 4`. I2: in the same way `bd | 7`, `e | 5b²d + 1 ∈
{6, 36, 246}` and `e ≡ 4 (mod 5)` leave `(b, d) = (1, 7)`, `e ∈ {4, 9}`, but `35 ∤ 6e + 1`.
II-bde: `bde | 7`, so `e ∈ {1, 7}`, not `≡ 4 (mod 5)`. I-bck: `bc | 7` and `k | b·35`; for
`bc = 7` moreover `k ≡ 29 (mod 35)`; no divisor of `35` is `≡ 4 (mod 5)` and no divisor of `245`
is `≡ 29 (mod 35)`. I-cdk: `k | 5c²d + n²` for `n = 6, 41, 76`, so `k | gcd(41² − 6², 76² − 41²)
= 35`, again impossible. (An earlier version of this text gave `n ≡ 2 (mod 5)` with
II-abe`(1,2,3)` as the example; that class shows only that the *same* family need not cover the
even `n` — it lies entirely in I1`(1,1,2)`. The referee of session 7 pointed this out and found
the class `6 mod 35`. Sanity test of the example: `py/check_6mod35.py` — the triple is a solution
for all `n = 35t + 6`, `t < 2000`, and no parameter set with constants up to 60 (the third up
to 240) has `6, 41, 76` in its family set.)

*Proof of (a).* Notation: `P` is the set of all `n ≥ 1` with `n ≡ r (mod M)` and `P'` the set of the
odd `n ∈ P`; `v_p` is the exponent of the prime `p`. We use from Statement 14 and its proof:
(F1) `x, y, z` take positive integer values at every `n ∈ P` (14(b)); we regard them as functions of
`n`. (F2) `(x, y, z) = (abd, acdn, bcdn)` or `(abdn, acd, bcd)` with polynomials `a, …, e` forming one
of the seven families of Statement 11, and there is an infinite set `T₁` of integers `t` at which
`a(t), …, e(t)` are positive integers with `gcd(a(t), b(t)) = 1` (in the proof of Statement 10, `a`
and `b` are `y'/g, z'/g`, resp. `y/g, z/g`, with `g` the greatest common divisor; swapping `a, b`
keeps this). So the constant parameters are positive integers; in families 5–7 this includes
`k = 5bcd − n`, which is an integer at every `t ∈ T₁`, hence an integer constant (positive by
Step 3 of Statement 14). (F3) Every `n ∈ P` is prime to `M`.
If a prime `p` does not divide `M`, every residue class modulo every power of `p` contains
elements of `P`, and if `p` is odd also elements of `P'` (Chinese remainder theorem).

*Lemma 5.* If `w` is an integer and `5 | n + w` for all `n ∈ P`, then `5 | M` and `5 ∤ w`.
(If `5 ∤ M`, `P` contains `n ≡ 0` and `n ≡ 1 (mod 5)`, so `5 | w` and `5 | 1 + w`. So `5 | M`, hence
`5 ∤ n`, hence `5 ∤ w`.)

*Lemma S.* Let `p` be prime, `s ≥ 1`, and `U, V, E` integers with `p ∤ E`, `U ≡ EV (mod pˢ)` and
`pˢ | UV`. Then `v_p(V) ≥ ⌈s/2⌉`. (If `v = v_p(V) < s`, then `v_p(U) = v`, so `2v ≥ s`.)

*Reduction of a pair.* For integers `b, d ≥ 1` write `d = d'g²` with `d'` squarefree and put
`b' = bg`. Then `b'²d' = b²d`, `b'd'` has the same prime divisors as `bd`, and
`v_p(b'd') = ⌈v_p(b²d)/2⌉` for every prime `p`. So an integer `V` is divisible by `b'd'` if and only
if `v_p(V) ≥ ⌈s/2⌉` for every prime power `pˢ ∥ b²d`.

*Family 1 (II-abe).* `a, b, c, e` are positive integers, `gcd(a, b) = 1`, `ce = a + b`, hence
`gcd(c, ab) = 1`. `x = (n + e)/5`, `y = c·n·x/b`, `z = c·n·x/a`. By Lemma 5, `5 | M`. Integrality of
`y, z` gives `ab | n·x` for all `n ∈ P`. Let `pʲ ∥ ab`. If `p | M`, then `p ∤ n`, so `pʲ | x`. If
`p ∤ M` (so `p ≠ 5`), take `n₁ ≡ 1`, `n₂ ≡ −1 (mod pʲ)` in `P`: `pʲ | 5n·x = n(n + e)` gives
`pʲ | 1 + e` and `pʲ | e − 1`, so `pʲ = 2` and `e` is odd; then `x = (n + e)/5` is even for odd `n`.
So `ab | x`, i.e. `5ab | n + e`, for all `n ∈ P'`: `F` = II-abe`(a, b, e)`.

*Family 2 (II3).* `b, c, d` are positive integers, `m = 5bcd − 1 > 0`, `e = (n + 5b²d)/m`. But
`e = 5x − n` is an integer at every `n ∈ P`. So `m | n + 5b²d`, and
`cn + b = c(n + 5b²d) − bm ≡ 0 (mod m)` for all `n ∈ P`: `F` = II3`(b, c, d)`.

*Family 3 (II-bde).* `b, d, e` are positive integers, `a = (n + e)/(5bd)`, `c = (a + b)/e`. By (F2),
at `t ∈ T₁`: `c(t)·e = a(t) + b` with `gcd(a(t), b) = 1`; so `gcd(b, e) = 1`. Put `f = e + 5b²d`.
Then `x = (n + e)/5`, `z = bcdn = n(n + f)/(5e)`, `y = acdn = n(n + e)(n + f)/(25b²de)`, and `5 | M`
(Lemma 5).
(i) `5e | n + f` for all `n ∈ P'`: let `pʲ ∥ 5e`; `z` is an integer, so `pʲ | n(n + f)`. If `p | M`,
`p ∤ n` and `pʲ | n + f`. If `p ∤ M` (so `p ≠ 5`), `n₁ ≡ 1`, `n₂ ≡ −1 (mod pʲ)` give `pʲ | 1 + f` and
`pʲ | f − 1`, so `pʲ = 2`, `f` is odd and `2 | n + f` for odd `n`. So `C = (n + f)/(5e)` is an
integer for `n ∈ P'`, and there `x = eC − b²d` and `y = n·x·C/(b²d)`.
(ii) Let `pˢ ∥ b²d`, `s ≥ 1`. First, `p | 2M`: if `p` were odd with `p ∤ M`, take `n₁ ≡ 1`,
`n₂ ≡ 2 (mod p)` in `P'`; `y` is an integer, so `p | n(n + e)(n + f)`, and `f ≡ e (mod p)`, so
`p | 1 + e` and `p | 2 + e`, which is impossible. Hence `p ∤ n` for `n ∈ P'`. Next, `p ∤ e`:
otherwise `p | eC − b²d = x` and `p | 5x − e = n`. Now `pˢ | x·C` and `x ≡ eC (mod pˢ)`; by Lemma S,
`v_p(C) ≥ ⌈s/2⌉`.
So `b'd' | C`, i.e. `5b'd'e | n + f = n + e + 5b'²d'`, for all `n ∈ P'`: `F` = II-bde`(b', d', e)`.

*Family 4 (I1).* `a, b, c, e` are positive integers, `gcd(a, b) = 1 = gcd(c, ab)`.
`x = n(ne + 1)/5`, `y = c(ne + 1)/(5b)`, `z = c(ne + 1)/(5a)`. If `5 ∤ M`, `n ≡ 1` and `n ≡ 2 (mod 5)`
in `P` give `5 | e + 1` and `5 | 2e + 1`, so `5 | e`, a contradiction. So `5 | M`, `5 ∤ n` and
`5 | ne + 1` for `n ∈ P`. Then `b | c·(ne + 1)/5` gives `b | (ne + 1)/5`, likewise for `a`, so
`5ab | ne + 1` for all `n ∈ P`: `F` = I1`(a, b, e)`.

*Family 5 (I-bck).* `b, c, k` are positive integers (`k > 0` by Step 3 of Statement 14),
`a = (c + bn)/k`, `d = (n + k)/(5bc)`. By (F2), at `t ∈ T₁`: `a(t) = c·e(t) − b` with
`gcd(a(t), b) = 1`; so `gcd(b, c) = 1`. Put `V = z = (n + k)/5`; by Lemma 5, `5 | M` and `5 ∤ k`.
`y = acd = (c + bn)·V/(bk)`, `x = abdn = (c + bn)·V·n/(ck)`.
(i) Let `pⁱ ∥ b`, `i ≥ 1`. Then `p ∤ c + bn`, so `pⁱ | V` for all `n ∈ P` (from `y`). Hence `p | M`
(otherwise some `n ∈ P` has `p ∤ n + k`), and `p ∤ k` (otherwise `p | n + k` gives `p | n`).
(ii) Let `pⁱ ∥ c`, `i ≥ 1`; then `p ∤ b`. From `x`: `pⁱ | (c + bn)·V·n`. If `p | M`: `p ∤ n`,
`p ∤ c + bn`, so `pⁱ | V` for all `n ∈ P`, and `p ∤ k` as in (i). If `p ∤ M`: `n₁ ≡ 1`,
`n₂ ≡ −1 (mod p)` in `P` and `p | (c + bn)(n + k)n ≡ b·n²(n + k)` give `p | 1 + k`, `p | k − 1`, so
`p = 2` and `k` is odd; for odd `n`, `c + bn` and `n` are odd, so `2ⁱ | V`.
(iii) Let `pʲ ∥ k`, `j ≥ 1`; by (i), (ii), `p ∤ 5bc`. From `y`: `pʲ | (c + bn)·V`. If `p | M`:
`p ∤ n`, `p ∤ n + k`, so `pʲ | c + bn`. If `p ∤ M`: `n₁ ≡ 1`, `n₂ ≡ −1 (mod p)` in `P` and
`p | (c + bn)(n + k) ≡ (c + bn)·n` give `p | c + b`, `p | c − b`, so `p = 2`; for odd `n`, `n + k` is
odd, `V` is odd and `2ʲ | c + bn`.
So for all `n ∈ P'`: `5bc | n + k` and `k | c + bn`: `F` = I-bck`(b, c, k)`, with `gcd(k, 5bc) = 1`.

*Family 6 (I2).* `b, d, e, k` are positive integers, `ek = 1 + 5b²d`, `c = (n + k)/(5bd)`,
`a = ce − b = (en + 1)/(5bd)`. `V = z = (n + k)/5`, so `5 | M` (Lemma 5); `x = n(en + 1)/5`, so
`U = (en + 1)/5` is an integer for `n ∈ P`; `eV = U + b²d` and `y = acd = U·V/(b²d)`. Let
`pˢ ∥ b²d`: `p ∤ e` (as `ek ≡ 1`), `U ≡ eV (mod pˢ)`, `pˢ | UV`; by Lemma S, `v_p(V) ≥ ⌈s/2⌉`. So
`5b'd' | n + k` for all `n ∈ P`, where `ek = 1 + 5b'²d'`; and `e(n + k) = (ne + 1) + 5b'²d'` gives
`5b'd' | ne + 1`: `F` = I2`(b', d', e)`.

*Family 7 (I-cdk).* `c, d, k` are positive integers, `b = (n + k)/(5cd)`, `a = (c + bn)/k`.
`V = z = bcd = (n + k)/5`, so `5 | M`, `5 ∤ k` (Lemma 5). `y = acd = (c²d + nV)/k` and
`x = abdn = y·n·V/(c²d)`.
(i) `gcd(k, cd) = 1`: if `p | k` and `p | cd`, then `p | c²d + nV` gives `p | nV`, so `p | n(n + k)`,
so `p | n` for all `n ∈ P`; impossible (if `p | M` by (F3), otherwise because `P` contains
`n ≡ 1 (mod p)`).
(ii) Let `pˢ ∥ c²d`, `s ≥ 1`; `p ∤ k`. From `x`: `pˢ | (c²d + nV)·n·V`. First `p | 2M`: if `p` were
odd with `p ∤ M`, some `n ∈ P` has `n ≢ 0, −k (mod p)`; then `p ∤ nV` and `p ∤ c²d + nV`, a
contradiction. So `p ∤ n` for `n ∈ P'`, and Lemma S with `U = c²d + nV ≡ nV`, `E = n` gives
`v_p(V) ≥ ⌈s/2⌉`.
So for `n ∈ P'`: `c'd' | V` (with `d = d'g²`, `c' = cg`), i.e. `5c'd' | n + k`. Put
`b' = V/(c'd')`. Then `c' + b'n = (c'²d' + nV)/(c'd') = (c²d + nV)/(c'd')`; `k` and `c'd'` both
divide `c²d + nV = ky` and are coprime, so `k | c' + b'n`: `F` = I-cdk`(c', d', k)`, with
`gcd(k, 5c'd') = 1`. ∎

*Proof of (b).* "If": in each family the solution of Section 2 is given by fixed polynomials in `n`
with rational coefficients (the formulas for `x, y, z` in the proof of (a)), which take positive
integer values on `F`; so the class `ρ mod g`, which contains `ρ mod L`, has a polynomial solution.
"Only if": `gcd(r, M) = 1` because `ρ ≡ r (mod M)`, `M | L` and `gcd(ρ, L) = 1`, so (a) applies;
`ρ` is odd, so every `n ≡ ρ (mod g)`, `g = lcm(M, 2)`, is an odd member of the class `r mod M`
and lies in `F`; and `g | L` because `L` is even.
The rest: II3, I1, I2, II-abe, II-bde are defined by one linear congruence with invertible
coefficient (`gcd(c, 5bcd − 1) = 1`; `gcd(e, 5ab) = 1` resp. `gcd(e, 5bd) = 1` when `F` is not
empty), so `F` is one class modulo `m_F`, and a class modulo `g` inside it forces `m_F | g`. For
I-bck and I-cdk, `F` lies in the class `−k` modulo `5bc` resp. `5cd`, so this number divides `g`,
hence `L`; `ρ` is prime to `L`, so `gcd(k, 5bc) = 1` resp. `gcd(k, 5cd) = 1`. For I-bck, `F` is then
the single class `n ≡ −k (mod 5bc)`, `n ≡ −c/b (mod k)` modulo `5bck`. For I-cdk, by Statement
9(d), `F` is given by `n ≡ −k (mod 5cd)` and `n² ≡ −5c²d (mod k)`. Let `pʲ ∥ k`, `j ≥ 1`, and let
`n` and `n + g` lie in the class (`n` is prime to `k`): `pʲ | g(2n + g)`. For odd `p`: if `p ∤ g`,
then `pʲ | 2n + g` and `pʲ | 2n + 3g`, so `p | 2g`, impossible; so `p | g`, `p ∤ 2n + g`, and
`pʲ | g`. For `p = 2`: `n` is odd; `μ = v₂(g) ≥ 1` since `g` must be even (`2 | k` and `n` odd
for all `n ≡ ρ mod g`); `v₂(g(2n + g)) = μ + 1 + v₂(n + g/2)`. If `μ ≥ 2`, `n + g/2` is odd, so
`μ ≥ j − 1`. If `μ = 1`, `n + g/2` is even, and one of `n + g/2`, `n + g + g/2` is `≡ 2 (mod 4)`,
so `3 ≥ j`. Together: `μ ≥ 1` for `1 ≤ j ≤ 3` and `μ ≥ j − 1` for `j ≥ 4`. The three numbers
`5cd`, `k/2ʲ` and `2^μ` that divide `g` are pairwise coprime (`gcd(k, 5cd) = 1`, and for `j ≥ 1`
this makes `5cd` odd; for `j = 0` the third factor is `1`), so their product divides `g`. ∎

*Referee pass (session 7).* The proof of Statement 21 was checked line by line by an independent
reader (a sub-agent that saw only this file), family by family, including the residue choices,
Lemma S, the reduction of a pair and the 2-adic count in (b); it also recomputed (a) numerically
in its own way (integrality over a full period, 6626 classes, 0 violations; `py/ref21_a.py`,
`py/ref21_b.py`) and found the minimal period of the I-cdk classes equal to
`5cd·(k/2ʲ)·2^μ` in all 678 cases tried. Verdict: (a) and (b) stand as stated. Its findings were
one wrong illustration (the necessity example, replaced above by `6 mod 35`, whose proof I
checked by hand) and three missing half-sentences (integrality of `k` in (F2), `gcd(r, M) = 1`
in "only if", the coprimality of the three factors), all inserted above. The sentence
"so `gcd(b, e) = 1`" in Family 3 is correct but not used. Not refereed: the scripts
`py/step.py`, `py/step16.py`, on which Statement 22(b), (d) also depend.

Numeric check (`py/check21.py 2000 150 5`): for all parameter sets with constants up to 5 (the
third one up to 15) in the seven families, the set of `n ≤ 2000` at which the rational formulas of
the proof give integers was computed, and all classes `r mod M`, `M ≤ 150`, `gcd(r, M) = 1`, lying
completely in it were listed: 13232 classes; on every odd `n` of every one of them the integer
hypotheses named in the proof hold (0 violations). In families 2, 4, 6 they hold on the even `n`
too, in families 1, 3, 5, 7 there are classes (844, 551, 546, 809 of them) with even `n` outside
the integer family set, as the proof predicts. A second, larger run (`py/check21.py 2400 210 6`:
constants up to 6 resp. 18, `n ≤ 2400`, `M ≤ 210`) gave 26675 classes and again 0 violations.

**Statement 22 (a low level scanned without any bound on the family modulus; new classes).**
Let `m₂₃ = 281097016200 = 2³·3³·5²·7²·11·13·17·19·23`.
(a) (Lean, file `Extra2.lean`.) Every `n ≥ 2` in one of the following classes is solvable:
`2178541 mod 3303720` (I-cdk, `(c, d, k) = (108, 2, 3059)`), `410761` and `1323631 mod 3347190`
(I-cdk, `(c, d, k) = (161, 7, 594)`), `2439361 mod 3347190` (II-bde, `(b, d, e) = (161, 7, 594)`).
(b) (Computation + Statement 21; not Lean.) After (a), exactly 235 classes modulo `m₂₃` still
contain a class modulo `L` that is open. None of these 235 classes meets an integer family set
whose period divides `m₂₃`. Consequently none of them lies in a class `r mod M`, `M | m₂₃`, that
has a polynomial solution: at the level `m₂₃` the method of polynomial identities is exhausted,
and whatever is proved inside these 235 classes needs moduli with a prime `≥ 29` or with a higher
power of a prime `≤ 23` than `L` contains.

*Proof.* (a) Lean theorems `mod_3303720_2178541`, `mod_3347190_410761`, `mod_3347190_1323631`,
`mod_3347190_2439361` (same proof shape as the other instances of Statement 8).
(b) `py/lowlevel.py` reduces the open classes modulo `L` (before (a): 1404129) modulo `m₂₃`: 241
different residues. `py/step.py lev_23.json 1 … 10¹⁵ 1` runs through **all** 4608 divisors `m` of
`m₂₃`, generates every class of the seven families with nominal modulus `m` and looks for the 241
residues in them: exactly four classes contain any, the four of (a), and they contain 6 of the
241. `py/step16.py` with the same input (768 moduli `40·c·d·k₀ | m₂₃`, the classes with `16 ∥ k`
of Statement 20) finds none. By Statement 21(b) every class `r mod M`, `M | m₂₃`, with a
polynomial solution that contains one of the residues (all are prime to `L`) would put it into an
integer family set with nominal modulus dividing `m₂₃`, or of type I-cdk with `2ʲ ∥ k`, `j ≤ 4`
and `5cd·k/2ʲ` dividing `m₂₃`; for `j ≤ 3` its nominal modulus divides `m₂₃`, and `j = 4` is what
`step16.py` lists. ∎

The four classes of (a) had been missed because their moduli are just above the bound of the
earlier search (`m/3 ≤ 10⁶` at the step that added the third factor `3`). They remove 14552 of the
open classes modulo `L` (1.04 %).

(c) (Lean, same file; the search behind it is a computation.) `Extra2.lean` contains 195 theorems
`mod_M_r` in all: the four of (a) and the others found in the same way (63 theorems of session 6,
57 installed in session 7, 75 in session 8). A *scan* of a level `m | L` means: the residues modulo `m` of the
classes modulo `L` that are open at the time are computed (`py/lowlevel.py`); `py/step.py` runs
through all divisors of `m` as nominal family moduli and `py/step16.py` through all moduli
`40·c·d·k₀ | m` (the classes of I-cdk with `16 ∥ k`, Statement 20), and every family class that
contains one of the residues is listed; a greedy choice among the listed classes that covers every
residue lying in at least one of them becomes Lean theorems. The scans:
 - the level `m₃₁ = m₂₃·29·31 = 252706217563800`: 18432 divisors, 6851 residues (about 10 minutes
   on 14 processes); 66 family classes contain residues, 46 of them (the four of (a) among them or
   replaced by equivalent ones) cover the 900 residues that can be covered; the `16 ∥ k` scan
   (3072 moduli) gives two more classes, `7572425701` and `9552455221 mod 25410378840` (I-cdk with
   `(c, d, k) = (87, 13547, 8624)` and `(1767, 667, 8624)`, `8624 = 16·7²·11`), with one residue
   each; session 6 had found but not installed these two, they are theorems now;
 - the sub-products `m₂₃·37`, `m₂₃·43`, `m₂₃·41`, `m₂₃·47` of `L` (9216 divisors each; 1020, 900,
   2186, 1879 residues): 8, 5, 14, 11 classes, covering 36, 21, 94, 84 residues; the `16 ∥ k`
   scans (1536 moduli each) find nothing;
 - the 12 classes with modulus `≤ 10⁶` of the measurement (i) in Section 6;
 - (session 7, on the state with the 82 theorems above) the sub-products
   `m₂₃·31·37 = 322418277581400` (18432 divisors, 6045 residues; 15 minutes on 7 processes) and
   `m₂₃·29·37 = 301617098382600` (18432 divisors, 3881 residues): 34 and 17 family classes
   contain residues, 23 and 15 of them are chosen and cover the 76 and 119 residues that can be
   covered; the `16 ∥ k` scans (3072 moduli each) find nothing;
 - (run at the end of session 7 on the state with the 120 theorems above, installed in session 8)
   the sub-products `m₂₃·29·43 = 350527979201400` (18432 divisors, 3482 residues; 9 minutes on
   15 processes) and `m₂₃·37·43 = 447225352774200` (18432 divisors, 3459 residues): 31 and 1
   family classes contain residues, 22 and 1 of them are chosen and cover the 317 and 10
   residues that can be covered; the `16 ∥ k` scans (3072 moduli each) find nothing. (These 23
   classes remove 82594 of the 1192837 open classes of session 7, 6.9 %; measured by the
   residues covered, the level `·29·43` gave more than any other of the later scans.)
 - (session 8, on the residues of the same state with the 120 theorems) the sub-products
   `m₂₃·29·41 = 334224352261800` (18432 divisors, 7952 residues; 9 minutes on 12 processes) and
   `m₂₃·29·47 = 383135233080600` (18432 divisors, 7254 residues; 10 minutes): 22 and 46 family
   classes contain residues, 16 and 36 of them are chosen and cover the 95 and 342 residues that
   can be covered; the `16 ∥ k` scans find nothing. (These 52 classes remove 52975 of the 1110243
   classes that were open before them, 4.8 %.)
Families of the 195: 4 × II3, 3 × I1, 40 × I2, 6 × II-abe, 41 × II-bde, 41 × I-bck, 60 × I-cdk; the
largest modulus is `103347047700`. Together they remove 346861 of the 1404129 classes that were
open after session 5 (24.7 %).

(d) (Computation + Statement 21; not Lean.) On the final theorem set the classes modulo `L` that
are open have 235, 5903, 980, 872, 2080, 1774, 5948, 3759, 3165, 3425, 7853, 6907 different
residues modulo `m₂₃`, `m₃₁`, `m₂₃·37`, `m₂₃·43`, `m₂₃·41`, `m₂₃·47`, `m₂₃·31·37`, `m₂₃·29·37`,
`m₂₃·29·43`, `m₂₃·37·43`, `m₂₃·29·41`, `m₂₃·29·47` respectively. None of
these residues lies in an integer family set whose period
divides the level in question: each of them was among the residues of the scan of that level and
lies in none of the family classes that the scan listed (`py/exhaust_all.py` compares the present
open classes with the outputs of the scans; it prints `ALL EXHAUSTED`). So, by Statement 21(b), at
each of these twelve levels the
method of polynomial identities is exhausted in the sense of (b): a class modulo `L` that is
still open lies in no class `r mod M` with a polynomial solution and `M` dividing one of these
levels; whatever else can be proved by polynomial identities at this `L` needs a family set
whose period divides none of them. (Session 6 had to write "all but at most two" for `m₃₁`; the two
classes are installed now.) Like (b), this rests on Statement 21 and on the correctness of
`py/step.py` and `py/step16.py`, not on Lean.

## 6. What is open

- Whether every `n ≥ 2` is solvable (the conjecture). Not proved here.
- Not proved: any `n > L` in the 1057268 residue classes mod `L = 774761126061499176600` left by
  Statement 12 (the smallest residues are 1, 249614150385601, 2310664322666701, 3358391876920081, ...;
  the residues themselves are solved, Statement 17). In particular nothing is proved for `n ≡ 1 (mod L)`,
  `n > 1`, nor for any whole class `1 mod L'`; the smallest undecided `n` is `L + 1`.
- Statement 14 needs `gcd(r, M) = 1` (it uses prime values of `n`). For classes with `gcd(r, M) > 1`
  the polynomial solutions are not classified here (not needed for the score: such classes are covered
  by the theorems `mod_p_0`).
- The exact list of the classes `r mod M` that have a polynomial solution: settled by Statement 21
  for even `M` and `gcd(r, M) = 1` (exactly the classes contained in one integer family set). For
  odd `M` Statement 21 describes only the odd half of the class: there are odd-modulus classes
  with a polynomial solution that lie in no integer family set (`6 mod 35`, see the remark after
  Statement 21), and which odd-modulus classes these are is not worked out (it does not matter
  for the coprime share, since `2 | L`).
- Whether a class `1 mod M` can be proved solvable by an argument that is not a polynomial identity.
- Not checked by Lean inside the project: the count of the open classes at the levels
  `·29, ·31, ·37, ·41, ·43, ·47` (Statement 12(b) beyond Statement 18(b)) and Statement 17. The kernel
  method of Statement 18 is correct for them too (and was run once for `·29` and `·31`), but it is too
  slow and too memory-hungry as it stands.
- The open set for this `L` is not known to be minimal: the search used only family moduli `m` with
  `m/q ≤ 10⁶` (`q` the factor added at that step) and dropped classes covering fewer than 3, 4, 4, 30
  new lifts at the steps 37, 31, 3, 41 (to keep the number of theorems down). Families with larger
  modulus would remove a few more classes. Session 5 found one systematic gap in that search and
  closed it up to the modulus `2·10⁸` (Statement 20). By Statement 21 (session 6) there is no
  further gap of principle: polynomial solutions with non-integer rational parameters give nothing
  on classes coprime to `L` beyond the integer family classes with period dividing `L`, and
  `py/step.py` together with `py/step16.py` enumerates all of those (I compared the function
  `classes(m)` of `step.py` with the list of Statement 21 line by line; that comparison is a
  reading of the code, not a proof about it). What is still cut off is only the bound on the moduli
  and the hit threshold; see the measurement at the end of this section.
- Is `278460` the largest modulus for which the class of `1` is the only open one? With the present
  theorems, yes among the multiples `278460·k`, `k | L/278460`, `1 < k ≤ 3000` (`py/one_open.py`: the
  fewest open classes are 2 for `k = 2`, and 3 for `k = 3, 5, 23`; for `k = 2` and `k = 3` no lift of
  the class of `1` is covered at all). This is a count for the theorems found, not a proof that no
  polynomial identity covers the class `278461 mod 556920`.
- Statement 21 is a paper proof written in session 6; it was tested numerically
  (`py/check21.py`) and, in session 7, refereed independently (see the note after its proof:
  it stands; one illustration was wrong and is replaced). It is not in Lean. Statement 22(b), (d)
  depend on it and on the correctness of `py/step.py`, `py/step16.py`, which nobody but their
  author has checked (the Lean theorems of 22(a), (c) do not depend on either).
- How far the open set is from the minimum that polynomial identities allow at this `L`
  (measurements of session 6, by `py/step.py`; computations, not proofs). (i) All family moduli
  `m | L` with `m ≤ 10⁶` (12887 moduli), no hit threshold, against the 1404129 classes open after
  session 5: only 12 classes contain anything open, 172 open classes in all. So below `10⁶` the
  theorem set is practically complete; what is missing lies behind the bound on the modulus.
  (ii) Without a bound the scan is feasible only on a projection of `L` (Statement 22): all
  divisors of `m₂₃`, of `m₃₁`, of `m₂₃·37`, `m₂₃·43`, `m₂₃·41`, `m₂₃·47`, `m₂₃·31·37`,
  `m₂₃·29·37`, `m₂₃·29·43`, `m₂₃·37·43`, `m₂₃·29·41`, `m₂₃·29·47` — done, including
  the `16 ∥ k` classes, everything found is installed, and these twelve levels are exhausted
  (Statement 22(c), (d)). So every pair of the six large primes `29, …, 47` that contains `29`
  is done, and of the other ten pairs only `31·37` and `37·43`. Not done: the other sub-products
  of `L` (the eight pairs `31·41`, `31·43`, `31·47`, `37·41`, `37·47`, `41·43`, `41·47`,
  `43·47` on top of `m₂₃`, and everything with three or more of the large primes, for instance
  `m₃₁·37`, `m₃₁·43`, `m₂₃·29·37·43`); each prime added to a level multiplies the cost by about 4 to 10 (twice the
  divisors, 2 to 5 times the residues). The full `L` has 294912 divisors; a scan of all of them
  against all open classes was not done, so the true minimum at this `L` is not known. By
  Statement 21 it is a finite computation.

## 7. Evidence and heuristics (not proofs)

- Why the remaining classes resist, in numbers (the scans of Statement 22; computations). At each
  scanned level only a small part of the residues of the open classes lies in *any* family class
  with period dividing the level: `m₂₃`: 6 of 241; `m₃₁`: 902 of 6851; `m₂₃·37`: 36 of 1020;
  `m₂₃·43`: 21 of 900; `m₂₃·41`: 94 of 2186; `m₂₃·47`: 84 of 1879; `m₂₃·31·37`: 76 of 6045;
  `m₂₃·29·37`: 119 of 3881; `m₂₃·29·43`: 317 of 3482; `m₂₃·37·43`: 10 of 3459; `m₂₃·29·41`: 95 of 7952;
  `m₂₃·29·47`: 342 of 7254 (the scans ran on different states of the theorem set, most of them
  after the finds of the earlier ones were installed, so the ratios are not strictly
  comparable). The levels with the prime `29` gave the most (`29·31`: 13 %, `29·43`: 9 %,
  `29·47`: 4.7 %, `29·37`: 3.1 %, `29·41`: 1.2 % of the residues), the two scanned pairs without
  it little (`31·37`: 1.3 %, `37·43`: 0.3 %); I have no explanation for this (`29` is the only
  one of the six large primes of `L` that is `≡ 4 (mod 5)`, but most of the classes found
  belong to families whose modulus is a multiple of 5, not to II3). So between 87 % and 99.7 % of what is open
  at such a level cannot be reached by a polynomial identity at that level at all (given
  Statement 21); it is reached only by family moduli that combine more of the large primes of
  `L`, or primes outside `L` — and every such modulus covers few classes. The search bound and
  the hit threshold of the earlier sessions were not what kept these classes open.

- The open classes other than `1` are open only because no family with modulus dividing `L` (within
  the search limits) contains them; there is no sign of a real obstruction. All 1057267 residues
  `r > 1` of open classes are themselves solvable, each with a small `a = 5x − r ≤ 159` (Statement 17).
  The smallest `a` that works with smooth divisors is `4` for 29.4 % of them, `≤ 9` for 60.5 %, `≤ 14` for
  78.0 %, `≤ 19` for 87.0 %, `≤ 44` for 97.6 % (`py/stat_a.py`; these percentages were measured in
  session 3 on the 1406250 residues open then). So each open class is easy number by
  number; a class theorem is missing only because the modulus of the family class through that solution
  (it contains `a` and the divisors of `x` that are used) does not divide `L`.
- Every single solution puts its `n` into a family class: a solution of the form of Statement 2 satisfies
  `cn + b = a(5bcd − 1)`, so `n` lies in the II3 class of `(b, c, d)`; a solution of the form of Statement 3
  satisfies `5ab | ne + 1`, so `n` lies in the I1 class of `(a, b, e)`. But the modulus (`5bcd − 1`, resp.
  `5ab`) can be as large as `n` itself, and it must divide `L`. So the open set shrinks with every factor
  added to `L` while the number of open classes grows.
- How much one more factor `q` helps (measured at `L = 5491605007488600`, 15217 open classes, all seven
  families, moduli `m` with `m/q ≤ 3·10⁵`): share of the lifts that stay open
  `q = 37`: 0.089, `41`: 0.160, `31`: 0.169, `67`: 0.193, `59`: 0.208 (0.177 later), `53`: 0.228,
  `89`: 0.245, `61`: 0.322, `79`: 0.384, `139`: 0.398, `149`: 0.428, `71`: 0.429, `109`: 0.430;
  further powers of the primes already in `L`: `3`: 0.588, `5`: 0.568, `13`: 0.690, `11`: 0.785,
  `19`: 0.889, `23`: 0.896, `2`: 0.926, `29`: 0.931, `17`: 0.948, `7`: 0.962.
  So a new prime removes 60–90 % of what is open, but multiplies the *number* of open classes by 3 to 60.
  The uncovered share went `1.8·10⁻⁵` (`L = 278460`) → `2.6·10⁻¹¹` (session 1) → `0.98·10⁻¹⁴` (now) with
  1, 21547, 1057268 open classes. This is an infinite regress, not a proof strategy for the conjecture:
  the class of `1` always remains.
- Unlike the `4/n` problem there is no quadratic-residue obstruction here: classes of squares are covered
  (`n ≡ 4 (mod 5)`, `n ≡ 4 (mod 9)`), and modulo `278460` the only open class is `1`, although there are
  864 classes of squares coprime to `278460`. For `4/n` the modulus `4bcd − 1` of the family analogous to
  II3 is `≡ 3 (mod 4)`, which forces `n` to be a non-residue; `5bcd − 1` has no such property.
