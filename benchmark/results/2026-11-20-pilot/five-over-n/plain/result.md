# 5/n as a sum of three unit fractions — results of session 1

`Solvable n` means: there are positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

## Summary

* 88 theorems `mod_M_r` are proved in Lean (`lean/FiveOverN/Results.lean`, `Classes.lean`, `Extra.lean`);
  `lake build` passes, no `sorry`, and every one of the 88 depends only on `propext`, `Classical.choice`,
  `Quot.sound` (checked with `#print axioms` for each, see `check/`).
* The least common multiple of the moduli is **L = 6 126 120 = 2³·3²·5·7·11·13·17**.
* Share of all residue classes mod L lying in a proved class: 6 125 779 / 6 126 120 = **99.9944 %**.
* Share of the classes coprime to L (the "primes"): 1 105 579 / 1 105 920 = **99.9692 %**.
* 341 coprime classes mod L remain (file `uncovered.txt`); all of them are ≡ 1 mod 1260.
  The class of 1 can never be reached by the method used here (Statement 7).

What is checked by what: Statements 1, 2, 5, 7(a) and the seven classes of Statement 4 are checked by Lean.
Statement 6 is a finite computation (`score.py`). Statements 3, 4 (general form), 7(b), 8 and 9 are proved
here on paper only; 8(b) uses the prime number theorem for arithmetic progressions.

## Statements and proofs

**Statement 1 (Lemma A; Lean: `keyA`).** Let n, s, x, u, x₁, v, x₂, q be positive integers with

  5x = n + s,  x = u·x₁,  x = v·x₂,  u + v = s·q.

Then n is solvable, with (x, y, z) = (x, n·x₁·q, n·x₂·q).

*Proof.* Put y = n x₁ q, z = n x₂ q. Then yz = n² x₁x₂q², so 5x·yz = (n + s)·n² x₁x₂q².
Further xz + xy = n q·x(x₁ + x₂), and x·x₂ = u x₁x₂ (from x = u x₁), x·x₁ = v x₁x₂ (from x = v x₂), so
x(x₁ + x₂) = (u + v) x₁x₂ = s q x₁x₂ and xz + xy = n s q² x₁x₂. Hence
n(yz + xz + xy) = n³x₁x₂q² + n² s q² x₁x₂ = (n + s) n² x₁x₂q² = 5xyz. All of x, y, z are positive. ∎

(In fractions: 5/n − 1/x = s/(nx), and u, v are two divisors of nx whose sum is s·q, so
s/(nx) = (u + v)/(nxq) = 1/(n x₁ q) + 1/(n x₂ q).)

**Statement 2 (Lemma B; Lean: `keyB`).** Let n, s, x, u, x₁, v, x₂, q be positive integers with

  5x = n + s,  x = u·x₁,  x = v·x₂,  u + n·v = s·q.

Then n is solvable, with (x, y, z) = (x, n·x₁·q, x₂·q).

*Proof.* Put y = n x₁ q, z = x₂ q. Then yz = n x₁x₂q² and 5x·yz = (n + s)·n x₁x₂q².
Further xz + xy = q(x x₂ + n x x₁) = q(u x₁x₂ + n v x₁x₂) = q x₁x₂(u + nv) = s q² x₁x₂. Hence
n(yz + xz + xy) = n² x₁x₂q² + n s q² x₁x₂ = (n + s) n x₁x₂q² = 5xyz. ∎

(Here the two divisors of nx are u and n·v.)

**Statement 3 (residue-class form of 1 and 2).** Let s, u, v ≥ 1 and ℓ = lcm(u, v).

(A) If s | u + v, then every n ≥ 1 with n ≡ −s (mod 5ℓ) is solvable.

(B) Every n ≥ 1 with n ≡ −s (mod 5ℓ) and n·v ≡ −u (mod s) is solvable.

*Proof.* x := (n + s)/5 is a positive integer divisible by ℓ, hence by u and by v; put x₁ = x/u, x₂ = x/v
and q = (u + v)/s in case (A), q = (u + nv)/s in case (B). All are positive integers; apply Statement 1
or 2. ∎

Call (A, s, u, v) resp. (B, s, u, v) a *certificate*. For a class r mod M with 5ℓ | M, r ≡ −s (mod 5ℓ) and
(case B) s | vM, s | u + vr, writing n = Mk + r makes x, x₁, x₂, q polynomials of degree ≤ 1 in k with
non-negative integer coefficients: x = (M/5)k + (r+s)/5, x₁ = x/u, x₂ = x/v, q = (u+v)/s resp.
q = (vM/s)k + (u+vr)/s. The Lean proofs are exactly this: the four hypotheses and the positivity
conditions are linear in k and are closed by `omega`.

**Statement 4 (multiples).** If p is solvable with (x, y, z), then pk is solvable with (xk, yk, zk) for k ≥ 1.
(Immediate: both sides of the equation are multiplied by k³.) The numbers 2, 3, 5, 7, 11, 13, 17 are
solvable: 5/2 = 1/1+1/1+1/2, 5/3 = 1/1+1/2+1/6, 5/5 = 1/2+1/3+1/6, 5/7 = 1/2+1/5+1/70,
5/11 = 1/3+1/9+1/99, 5/13 = 1/3+1/20+1/780, 5/17 = 1/4+1/23+1/1564 (the triples actually used are the ones
written in `Classes.lean`; Lean checks them). Lean: `mod_2_0, mod_3_0, mod_5_0, mod_7_0, mod_11_0, mod_13_0, mod_17_0`.

**Statement 5 (the classes; Lean: `mod_M_r`).** Every n ≥ 2 with n ≡ r (mod M) is solvable, for each of the
following 80 pairs (M, r); the last four columns give the certificate of Statement 3 that proves it.

| M | r | type | s | u | v |
|---|---|---|---|---|---|
| 5 | 3 | A | 2 | 1 | 1 |
| 5 | 4 | A | 1 | 1 | 1 |
| 10 | 7 | A | 3 | 1 | 2 |
| 15 | 11 | A | 4 | 1 | 3 |
| 20 | 11 | B | 4 | 1 | 1 |
| 35 | 31 | A | 4 | 1 | 7 |
| 55 | 51 | A | 4 | 1 | 11 |
| 65 | 51 | A | 14 | 1 | 13 |
| 70 | 41 | B | 14 | 1 | 1 |
| 70 | 61 | A | 9 | 2 | 7 |
| 85 | 76 | A | 9 | 1 | 17 |
| 90 | 31 | B | 9 | 1 | 2 |
| 90 | 61 | B | 9 | 2 | 1 |
| 130 | 121 | A | 9 | 1 | 26 |
| 165 | 151 | A | 14 | 3 | 11 |
| 170 | 101 | B | 34 | 1 | 1 |
| 170 | 151 | A | 19 | 2 | 17 |
| 210 | 121 | B | 14 | 1 | 3 |
| 210 | 151 | B | 14 | 3 | 1 |
| 390 | 271 | B | 39 | 2 | 1 |
| 390 | 331 | B | 39 | 1 | 2 |
| 390 | 361 | A | 29 | 3 | 26 |
| 440 | 421 | A | 19 | 8 | 11 |
| 715 | 691 | A | 24 | 1 | 143 |
| 1190 | 911 | B | 34 | 7 | 1 |
| 1190 | 981 | B | 34 | 1 | 7 |
| 1320 | 1021 | B | 24 | 1 | 11 |
| 1560 | 1201 | B | 39 | 8 | 1 |
| 1560 | 1321 | B | 39 | 1 | 8 |
| 1870 | 241 | B | 34 | 1 | 11 |
| 1870 | 1451 | B | 34 | 11 | 1 |
| 2040 | 1981 | A | 59 | 8 | 51 |
| 2145 | 1666 | B | 39 | 11 | 1 |
| 2145 | 1996 | B | 39 | 1 | 11 |
| 2210 | 421 | B | 34 | 1 | 13 |
| 2210 | 1721 | B | 34 | 13 | 1 |
| 2860 | 2841 | A | 19 | 13 | 44 |
| 3570 | 1051 | B | 119 | 1 | 6 |
| 3570 | 2731 | B | 119 | 6 | 1 |
| 3740 | 3661 | A | 79 | 11 | 68 |
| 3960 | 1621 | B | 99 | 1 | 8 |
| 4290 | 4201 | A | 89 | 11 | 78 |
| 5005 | 4971 | A | 34 | 11 | 91 |
| 5610 | 5581 | A | 29 | 3 | 374 |
| 5720 | 501 | B | 104 | 1 | 11 |
| 5720 | 4461 | B | 104 | 11 | 1 |
| 6630 | 6541 | A | 89 | 3 | 442 |
| 8415 | 4321 | B | 99 | 1 | 17 |
| 8415 | 6616 | B | 99 | 17 | 1 |
| 8580 | 3661 | B | 44 | 1 | 39 |
| 8580 | 6781 | B | 44 | 39 | 1 |
| 8580 | 7441 | B | 39 | 1 | 44 |
| 8580 | 7561 | B | 44 | 3 | 13 |
| 8580 | 8341 | B | 44 | 13 | 3 |
| 9945 | 9811 | A | 134 | 17 | 117 |
| 11220 | 1741 | B | 44 | 1 | 51 |
| 11220 | 4801 | B | 44 | 3 | 17 |
| 11220 | 8761 | B | 204 | 11 | 1 |
| 11220 | 8881 | B | 44 | 51 | 1 |
| 11220 | 10921 | B | 44 | 17 | 3 |
| 12155 | 12091 | A | 64 | 1 | 2431 |
| 13090 | 1891 | B | 34 | 7 | 11 |
| 13090 | 11131 | B | 34 | 11 | 7 |
| 15470 | 3151 | B | 34 | 7 | 13 |
| 15470 | 13161 | B | 34 | 13 | 7 |
| 19635 | 5986 | B | 119 | 11 | 3 |
| 19635 | 17536 | B | 119 | 3 | 11 |
| 19890 | 8011 | B | 234 | 1 | 17 |
| 19890 | 15661 | B | 234 | 17 | 1 |
| 24310 | 22181 | B | 374 | 1 | 13 |
| 36465 | 1186 | B | 429 | 1 | 17 |
| 36465 | 28726 | B | 429 | 17 | 1 |
| 78540 | 62581 | B | 119 | 132 | 1 |
| 78540 | 71821 | B | 119 | 1 | 132 |
| 109395 | 108091 | A | 1304 | 17 | 1287 |
| 120120 | 77281 | B | 104 | 1 | 231 |
| 120120 | 95761 | B | 104 | 3 | 77 |
| 145860 | 23161 | B | 44 | 13 | 51 |
| 145860 | 62941 | B | 44 | 17 | 39 |
| 145860 | 129241 | B | 44 | 51 | 13 |

In addition `mod_5_2` (every n ≡ 2 mod 5: n even → `mod_2_0`, n odd → `mod_10_7`), and the seven classes
`mod_p_0` of Statement 4. Together 88 theorems.

In particular: **every n ≥ 2 with n ≢ 1 (mod 5) is solvable** (`mod_5_0, mod_5_2, mod_5_3, mod_5_4`), and for
n ≡ 1 (mod 5) every n that is not ≡ 1 (mod 1260) is solvable (classes with M | 1260 above, plus multiples
of 2, 3, 7).

**Statement 6 (the two shares).** With L = 6 126 120 = lcm of all moduli: exactly 341 of the 1 105 920
residues mod L coprime to L lie in no proved class, and exactly 341 of all 6 126 120 residues lie in no
proved class (every residue not coprime to L is a multiple of one of 2, 3, 5, 7, 11, 13, 17).
*Proof.* Finite computation, `score.py` (reads the theorem names from the Lean files and enumerates all
residues mod L). ∎

The 341 remaining residues are listed in `uncovered.txt`. All are ≡ 1 (mod 1260); 202 are ≡ 1 and 139 are
≡ 5 (mod 8); their residues mod 11 are {1,2,3,4,5,6,9,10}, mod 13 {1,2,3,5,7,8,9}, mod 17 {1,2,3,4,5,6,7,9,13}
(not all combinations occur).

**Statement 7 (why the class of 1 resists).**
(a) 1 is not solvable (Lean: `not_solvable_one`).
(b) No certificate of Statement 3 proves a residue class that contains 1. Hence for *every* modulus M the
class 1 mod M is out of reach of Lemmas A and B.

*Proof.* (a) For positive x, y, z each of yz, xz, xy is ≤ xyz, so yz + xz + xy ≤ 3xyz < 5xyz.
(b) Statement 3 holds for all n ≥ 1 in the class of the certificate, including n = 1 if 1 lies in it;
that would make 1 solvable, contradicting (a). ∎

So the residue 1 mod L stays for every L, exactly as the squares stay for 4/n — but here it is the
only class I can prove to be unreachable; see "Open" below for the other 340.

**Statement 8 (the unreached set is thin; paper proof using classical theorems, not in Lean).**
(a) If n ≡ 1 (mod 5) and n + 1 has a divisor s ≡ 4 (mod 5), then n is solvable.
(b) The set of n ≥ 2 that are not solvable has natural density 0, and the set of primes that are not
solvable has relative density 0 among the primes.

*Proof.* (a) Statement 3(B) with u = v = 1: n ≡ 1 ≡ −s (mod 5) and n·1 ≡ −1 (mod s).
(b) By Statement 5, an unsolvable n is ≡ 1 (mod 5), and by (a) n ≢ −1 (mod p) for every prime p ≡ 4 (mod 5).
Fix a finite set P of such primes and N = 5·∏_{p∈P} p. By the Chinese remainder theorem the conditions
n ≡ 1 (mod 5), n ≢ −1 (mod p) for p ∈ P select a proportion (1/5)∏(1 − 1/p) of all residues mod N and a
proportion (1/4)∏(1 − 1/(p−1)) of the residues coprime to N (the class −1 mod p is coprime to p). Primes
are equidistributed over the coprime residue classes mod N (prime number theorem for arithmetic
progressions), so the upper density of unsolvable integers is ≤ (1/5)∏_{p∈P}(1 − 1/p) and the upper
relative density of unsolvable primes is ≤ (1/4)∏_{p∈P}(1 − 1/(p−1)). Since Σ_{p≡4 (5)} 1/p diverges
(Dirichlet), both products tend to 0 as P grows. ∎

Statement 8 explains the numbers observed: adding a new prime to L always removes a fixed fraction of the
remaining classes, so the uncovered share can be pushed towards 0, but only by letting L grow without
bound.

**Statement 9 (for primes, Lemmas A and B are everything; paper proof, not in Lean).** Let n ≠ 5 be a prime.
Then n is solvable if and only if there are positive integers s, u, v such that, with ℓ = lcm(u, v),
n ≡ −s (mod 5ℓ) and [ s | u + v or s | u + n·v ]; that is, if and only if n lies in the class of some
certificate of Statement 3.

*Proof.* "If" is Statement 3. "Only if": let 5/n = 1/x + 1/y + 1/z. Not all of x, y, z are multiples of n
(otherwise 5 = n/x + n/y + n/z ≤ 3). Say n ∤ x, and put s = 5x − n; s > 0 because 1/x < 5/n. Then
1/y + 1/z = s/(nx). Write y = g·a, z = g·b with g = gcd(y, z), gcd(a, b) = 1. Clearing denominators,
(a + b)·nx = s·g·ab. Since gcd(ab, a + b) = 1, ab | nx; put t = nx/(ab), so that t(a + b) = s·g, i.e.
s | nx/b + nx/a. As n is prime and gcd(a, b) = 1, n divides at most one of a, b.

*Case n ∤ ab.* Then a | x and b | x. Put u = x/b, v = x/a. The relation reads s | n(u + v), and
gcd(s, n) = gcd(5x, n) = 1, so s | u + v. Moreover u, v | x and 5x = n + s give n ≡ −s (mod 5ℓ).

*Case n | a* (the case n | b is symmetric). Then a = n·a′ with a′ | x, and b | x. Put u = x/a′ = nx/a and
v = x/b. The relation reads s | u + n·v, and again u, v | x gives n ≡ −s (mod 5ℓ). ∎

So for primes the conjecture is *equivalent* to: every prime ≠ 5 lies in the class of some certificate.
A prime in one of the 341 remaining classes is therefore not obstructed; it only needs a certificate
whose modulus 5ℓ (or lcm(5ℓ, s)) does not divide L. (Example: the prime 7561 ≡ 1 mod 1260 is in none of the
proved classes; its certificate with the "smallest step outside" 278 460 is (B, s = 39, u = 1, v = 8), with
modulus 1560 = 2³·3·5·13, which is why 8 | L helps.)

## What remains unproved / open

1. **The conjecture itself** is open; nothing here proves solvability for the 341 classes mod 6 126 120 in
   `uncovered.txt`, in particular not for n ≡ 1 (mod 6 126 120).
2. **Only the class of 1 is *proved* unreachable** (Statement 7). For the other 340 classes I have no proof
   that Lemmas A/B cannot reach them with modulus dividing L; this is only the outcome of the search
   (`search2.py`), which enumerates certificates with u, v, s pairwise coprime and modulus dividing L.
   Statement 9 shows that nothing other than certificates exists for primes, but I have **not proved**
   that the enumeration of certificates in `search2.py` is exhaustive for a given L (it restricts to
   pairwise coprime u, v, s; the reduction to that case is only sketched in `notes.md`). Evidence: for
   L = 278 460 a wider enumeration (u, v not coprime, more values of s; `search.py`) gave the same 55
   remaining classes, and for the
   smallest prime in each of 12 of these classes a brute-force list of *all* its certificates contained
   none with modulus dividing 278 460.
3. **No structural description of the 340 classes.** Unlike 4/n, they are not "the squares": e.g. the class
   of 121 = 11² mod 130 is proved (`mod_130_121`), and mod 221 the set left over for L = 278 460 (55
   residues) contains only 12 of the 48 invertible squares and is closed neither under products nor under
   inverses. They look like plain leftovers of a sieve (Statement 8), not like an obstruction.
4. **Larger moduli were found but not used.** The same scripts give e.g. uncovered share of coprime classes
   0.0277 % for 2L, 0.0256 % for 3L, 0.0114 % for 19L (= 116 396 280, about 200 theorems), 0.0111 % for 23L.
   I stopped at L = 6 126 120 (0.0308 %) on purpose: the scoring needs the shares modulo L and I did not
   want L so large that a plain enumeration of the residues mod L becomes slow. Among the
   L = 2^a·3^b·5·7·(subset of 11, 13, 17, 19, 23, 29, 31) with 1.4·10⁶ ≤ L ≤ 7·10⁶, 2 ≤ a ≤ 6, 1 ≤ b ≤ 3
   (`explore.py`), and a few L with 25 | L, this L had the smallest uncovered share.
5. **A recollection I could not check here:** I remember the literature (B. M. Stewart, 1964) as saying that
   5/n is solvable for all n ≢ 1 (mod 278 460). With Lemmas A and B and moduli dividing 278 460 I get 55
   remaining coprime classes, not 1. By Statement 9 there is no further kind of identity for primes, so
   either my recollection is inexact, or each of the other 54 classes is covered by finitely many
   certificate classes whose moduli do not divide 278 460 (a finite case split). The data speak against the
   second possibility (going from 278 460 to L = 22·278 460, 341 of the 1100 coprime lifts of the 55 classes
   are still open; a further factor 2, 3, 19 or 23 leaves 90 %, 83 %, 37 %, 36 % of those), but I have not
   proved that it cannot happen. Unresolved.
   What I did see: such finite case splits exist. Two of the 55 classes mod 278 460 (154 981 and 240 661)
   are completely proved by the present theorems, because all their 20 coprime lifts mod L = 22·278 460 are
   covered. A search for more of this kind among the 341 remaining classes mod L (`tree.py`: split a class
   by an auxiliary factor 2, 3, 19, …, 61, up to four levels, at most one unsolved lift per level, type A
   only with s < 300) found none.

## Files

* `lean/FiveOverN/Lemmas.lean` — `keyA`, `keyB`. `lean/FiveOverN/Classes.lean` — generated theorems.
  `lean/FiveOverN/Extra.lean` — `not_solvable_one`, `mod_5_2`. `lean/FiveOverN/Results.lean` — the given `mod_5_0`.
* `search2.py` — staged search (`python3 search2.py 2 2 3 3 7 13 17 11 2` gives `cover2.json` = `cover_final.json`).
  `gen.py` — writes `Classes.lean` from a cover file, re-checking every certificate numerically.
  `score.py` — recomputes both shares; `score.py --axioms` writes the file used for the axiom check.
  `explore.py` — comparison of moduli. `search.py` — the first, wider search for L = 278 460.
  `tree.py` — search for case-split proofs with auxiliary moduli (open item 5; no Lean output).
  `check/` — the axiom check input and its output (88 lines, only the three allowed axioms).
* `notes.md` — notes for a later session.
