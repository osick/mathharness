# 5/n as a sum of three unit fractions — results

Final state, after session 8, the last one (sessions 3, 4, 5, 6 and 7 added Statements 11, 12, 13, 14 and 15 and no new Lean theorem; session 8 added 15b, finished the last open tree search of 15a and re-verified the Lean project; again no new Lean theorem). "Solvable" means: there are positive integers x, y, z with
5/n = 1/x + 1/y + 1/z, i.e. 5xyz = n(yz + xz + xy).

**Headline.** Lean proves 85 theorems `mod_M_r` (83 in `lean/FiveOverN/Results.lean`, 2 in
`lean/FiveOverN/Trees.lean`; no `sorry`, axioms only `propext`, `Classical.choice`, `Quot.sound`). The least common multiple of their moduli is
L = 121 687 020 = 278460·19·23 = 4·9·5·7·13·17·19·23. They cover

- 121 687 012 of the 121 687 020 residue classes mod L (share 0.99999993 of all integers),
- 21 897 208 of the 21 897 216 classes coprime to L (share 0.99999963 of the primes).

In words (Statements 5, 6, 10): **every n ≥ 2 is solvable unless n ≡ 1 (mod 278460) and
(n mod 19, n mod 23) is one of eight pairs.** In particular every n ≥ 2 with n ≢ 1 (mod 278460) is solvable.

The shares are my own re-computation of the scoring (`search/score.py`, and independently
`search/headline7.py` in session 7), not the output of the official script. Last verification
(session 8, at its start and again at its end, 20:28): `python3 search/simscore.py` copies `lean/` without its build cache, restores the
three given files, builds from clean (exit 0, no warnings) and checks all 85 theorems against the exact
statement and for axioms (`propext`, `Classical.choice`, `Quot.sound` only); `search/simscore_cache.py`
does the build on a copy that includes the build cache `.lake` (exit 0).

Everything below marked "proved" has a complete proof here; Statements 5 and 10 are in addition checked by
Lean.
Statements 6a and 8 rest in addition on Python computations (exhaustive search; explicit solutions for all
n ≤ 10¹⁵ in the open classes). What is open is listed in Statements 6 and 9. Statement 10 is a way
to cover more classes without enlarging L; it gave two classes at the very end of session 2. Statement 11 (session 3) turns it
into a covering-system problem and reports the searches made. Statement 12 (session 4) gives an exact
criterion for the existence of such a proof (every profinite point of the class must lie in a family
class) and computational evidence that for five of the seven classes other than 1 it fails; the
evidence is not a proof. Statement 13 (session 5) proves the first step of that evidence for all
letters: for four of the open classes every proof by families must use leaf classes whose modulus is
divisible by 19² (at least 19 of them); whether such a proof exists stays open. Statement 13b gives
the same complete classification for the primes q ≤ 59 (it explains the numbers of classes that stayed
open in the table of Statement 9), and 13a shows what is behind it: a class of this kind is a solution
of 5 = 1/x + 1/y + 1/z in positive rationals whose denominators are powers of q. Statement 14
(session 6) tries to prove that these four classes have no finite cover at all, by showing that one
explicit point (c at 19, 1 at every other prime) lies in no family class: this is proved for the
families A1 and B2 and part of B1, and it is explained why the other families do not yield to the same
argument (they lead to exponential Diophantine conditions); the claim itself stays open. Statement 15
(session 7) proves the symmetry seen in the computations: for one prime q, the residues mod q^k reached
by classes that are ≡ 1 at all other primes are closed under inversion, with an explicit partner family
for each of the seven families; it also records a referee reading of the earlier proofs (no error
found in the proofs), and in 15a a correction: the point P_7 of Statement 14 does lie in a family
class (B4 with a = 107939), and the databases of Statements 11 and 12 had a gap (letter a bounded). The Lean project was re-verified from a clean copy in sessions 6, 7 and 8 (Statements 14, 15). Section 15b
(session 8) looks at the same symmetry for two primes: it is proved for the classes of four of the
seven families, open for the rest; an experiment and a complete list at the modulus 11·19 found no
counterexample.

**What remains open, in one place.** The eight classes of Statement 6 (the conjecture for them); for
the class of 1 no family can work (Statement 7); for the other seven it is not known whether a finite
cover by family classes exists (Statements 11–13: none found, and I believe there is none for at least
five of them, but this is not proved). Session 7 (15a) found that the databases behind the searches of
Statements 11 and 12 omit all classes of A3, B1, B4 with a large letter a, and that one such class
contains the point P_7 which Statement 14 had hoped to show uncovered; so the computational evidence
against covers is weaker than Statements 11–14 say. Measured with the omitted classes added: for the
four classes at 19 the coverage of the 19-core points stays at about a third, the numbers of
uncovered sub-classes in the covering search drop by 0–10 %, and three complete tree searches with
the omitted classes added (two redone in session 7, the third and largest, with the splitting primes
2, 3, 5, 7, 11, 23, 29, 47, completed in session 8) find no tree for any of the seven classes (15a).
The other searches were not redone.

**Why the remaining classes resist, in short.** (1) The class of 1: n = 1 itself is not solvable, and
every family is a polynomial identity valid for all n ≥ 1 of its class, so no family class contains
1 mod anything (Statements 4a, 7); a proof for this class needs a non-parametric idea. (2) The other
seven: no single family contains one of them (6a), so a proof needs a finite covering of the class by
family classes with larger moduli. Such a covering exists exactly if every profinite point of the
class lies in a family class (12a). The points that are 1 at all primes but one or two are the hard
ones (a class through such a point is a solution of 5 = 1/x + 1/y + 1/z in positive rationals with
prescribed denominators, 13a, and there are few of those): for the four classes at 19 no class of
level 1 exists (13, proved), and only about a third of the 19-adic fibre is covered by the classes
found up to level 3; for the three classes at 23 the first points are covered and the same shortage
appears one prime later (12c). I could neither prove that a covering does not exist (14: the
conditions become exponential Diophantine equations) nor find one.

---

## 1. Identity (A) — proved

Let n, e, f, w, t be positive integers with 5efwt = nt + e + f. Then

  5/n = 1/(efw) + 1/(nfwt) + 1/(newt).

*Proof.* With the common denominator nefwt the right side is (nt + e + f)/(nefwt) = 5efwt/(nefwt) = 5/n. ∎

(Lean: `solvable_A` in `lean/FiveOverN/Basic.lean`.)

## 2. Identity (B) — proved

Let n, e, f, w, t be positive integers with 5efwt = n(t + f) + e. Then

  5/n = 1/(efw) + 1/(nfwt) + 1/(ewt).

*Proof.* With the common denominator nefwt the right side is (nt + e + nf)/(nefwt) = 5efwt/(nefwt) = 5/n. ∎

(Lean: `solvable_B`.)

## 3. For primes, (A) and (B) give every solution — proved

Let p ≠ 5 be a prime and 5/p = 1/x + 1/y + 1/z with positive integers x, y, z. Then, after a permutation of
x, y, z, there are positive integers e, f, w, t with either

- (A) 5efwt = pt + e + f and (x, y, z) = (efw, pfwt, pewt), or
- (B) 5efwt = p(t + f) + e and (x, y, z) = (efw, pfwt, ewt).

*Proof.* Not all of x, y, z are divisible by p, since otherwise 5 would be a sum of three unit fractions,
which is at most 3. Let x be prime to p. From 1/x < 5/p we get a := 5x − p > 0, and
1/y + 1/z = a/(px). Put g = gcd(y, z), y = g y', z = g z' with gcd(y', z') = 1. Then

  a g y' z' = p x (y' + z').     (*)

gcd(a, p) = gcd(5x, p) = 1 (as p ≠ 5 and p ∤ x) and gcd(a, x) = gcd(p, x) = 1, so gcd(a, px) = 1 and (*)
gives a | y' + z'; put t = (y' + z')/a ≥ 1. Dividing (*) by a: g y' z' = p x t. Also
gcd(y'z', y' + z') = 1, so (*) gives y'z' | px. As y', z' are coprime, p divides at most one of them.

*Case p ∤ y'z'.* Then y'z' | x. Put f = y', e = z', w = x/(ef). Then g = pxt/(ef) = pwt, so
y = pfwt, z = pewt, x = efw, and 5efwt = (p + a)t = pt + y' + z' = pt + e + f. This is (A).

*Case p | y'* (the case p | z' is the same after exchanging y and z). Write y' = pf, e = z'. Then
pfe | px, so ef | x; put w = x/(ef). Then g = pxt/(pfe) = wt, so y = pfwt, z = ewt, x = efw, and
5efwt = (p + a)t = pt + pf + e. This is (B). ∎

So a prime p ≠ 5 is solvable if and only if one of the two equations has a solution in positive integers
e, f, w, t. All that follows is a search for families of such solutions.

## 4. Seven families of residue classes — proved

In each family some letters are fixed positive integers; n runs through the n ≥ 1 for which the other letters,
given by the formulas, are integers (this set is a union of residue classes); then all letters are positive
integers, the hypothesis of (A) resp. (B) holds, and n is solvable.

| family | identity | fixed | other letters | condition on n |
|---|---|---|---|---|
| A1 | (A) | e, f, t with t ∣ e+f; a := (e+f)/t | w = (n+a)/(5ef) | n ≡ −a (mod 5ef) |
| A2 | (A) | e, w, t; m := 5ewt − 1 | f = (nt+e)/m | nt ≡ −e (mod m) |
| A3 | (A) | a, f, w | e = (n+a)/(5fw), t = (e+f)/a | n ≡ −a − 5f²w (mod 5afw) |
| B1 | (B) | a, e, f | w = (n+a)/(5ef), t = (e+nf)/a | n ≡ −a (mod 5ef), nf ≡ −e (mod a) |
| B2 | (B) | e, f, t | w = (n(t+f)+e)/(5eft) | n(t+f) ≡ −e (mod 5eft) |
| B3 | (B) | a, f, w | e = (n+a)/(5fw), t = (e+nf)/a | n ≡ −a (mod 5fw), a ∣ e·(1+5f²w) |
| B4 | (B) | a, e, w | f = (n+a)/(5ew), t = (e+nf)/a (quadratic in n) | n ≡ −a (mod 5ew), a ∣ e+nf |

*Proof.* Positivity is clear from the formulas (n ≥ 1, fixed letters ≥ 1). The hypotheses:

- A1: 5efwt = (n + a)t = nt + at = nt + e + f.
- A2: f·(5ewt − 1) = nt + e, i.e. 5efwt = nt + e + f.
- A3: n + a ≡ −5f²w (mod 5afw) says that e = (n+a)/(5fw) is an integer with e ≡ −f (mod a), so t is an
  integer; 5efwt = (n + a)t = nt + at = nt + e + f.
- B1, B3, B4: in all three 5efw = n + a and at = e + nf, so 5efwt = (n + a)t = nt + e + nf = n(t+f) + e.
  In B3, n = 5fwe − a gives e + nf = e(1 + 5f²w) − af, so t is an integer iff a ∣ e(1 + 5f²w).
- B2: 5eft·w = n(t+f) + e by the definition of w. ∎

**Important special case of B3:** if a ∣ 1 + 5f²w, there is no second condition: every n ≡ −a (mod 5fw) is
solvable, although a does not divide the modulus. (Example: f = 13, w = 1, 1 + 5·169 = 846 = 9·94: all
n ≡ −94 ≡ 36 (mod 65) are solvable, and all n ≡ −9 ≡ 56 (mod 65).) Generally the modulus of a B3 class
is 5fw·a/gcd(a, 1+5f²w). These classes are what brings the residue down to the single class 1 mod 278460.

(Lean: `solvable_A`, `solvable_B` and the two-hypothesis forms `solvable_A3`, `solvable_B1`.)

## 4a. The seven families are the only polynomial families — proved (new in session 2)

**Statement.** Let C = {n ≥ 1 : n ≡ r (mod m)} with gcd(r, m) = 1, and let e, f, w, t ∈ ℚ[X] be polynomials
such that for all sufficiently large n ∈ C the numbers e(n), f(n), w(n), t(n) are positive integers that
satisfy (A): 5efwt = nt + e + f. Then, after possibly exchanging e and f, the letters are those of family
A1, A2 or A3 of Statement 4 (with positive integer constants). The same holds for (B): 5efwt = n(t+f) + e,
with the families B1, B2, B3, B4, after possibly exchanging f and t.

*Proof.* The identity holds for infinitely many n, so it is an identity of polynomials. Each letter is
positive at arbitrarily large n, so it is not zero and its leading coefficient is positive. Write d_e, d_f,
d_w, d_t ≥ 0 for the degrees. In a sum of polynomials with positive leading coefficients nothing cancels, so
the degree of the sum is the largest of the degrees. A letter of degree 0 is a positive integer.
Put a := 5efw − X. At the n in question a(n) is an integer.

*(A).* Degrees: d_e + d_f + d_w + d_t = max(1 + d_t, d_e, d_f).

- If the maximum is d_e, then d_f = d_w = d_t = 0 and e·(5fwt − 1) = nt + f. This is A2 with e and f
  exchanged ((A) is symmetric in e and f). The same if the maximum is d_f.
- Otherwise d_e + d_f + d_w = 1, and (A) reads a·t = e + f, where deg a ≤ 1.
  - w linear, e and f constant: a·t is a positive constant, so a and t are constants, a = (e+f)/t is a
    positive integer and w = (n + a)/(5ef). This is A1.
  - e linear, f and w constant (f linear is the same after the exchange): a·t = e + f has degree 1. If t is
    constant we are in the first case again (A2). Otherwise a is a constant, a positive integer because
    a·t(n) = e(n) + f > 0, and e = (n + a)/(5fw), t = (e + f)/a. This is A3.

*(B).* The equation is symmetric in f and t; let d_t ≥ d_f. Degrees:
d_e + d_f + d_w + d_t = max(1 + d_t, d_e).

- If the maximum is d_e, then f, w, t are constants and e·c = n(t + f) with c := 5fwt − 1. We have
  c ≥ 5ft − 1 > t + f, because 5ft − 1 − t − f = (f − 1)(t − 1) + 4ft − 2 ≥ 2. By the Chinese remainder
  theorem C contains arbitrarily large n prime to c (n ≡ r mod m, and n ≡ 1 modulo the primes that divide c
  but not m; the primes dividing c and m do not divide n because gcd(r, m) = 1). For such n, c divides
  t + f < c, which is impossible. So this case does not occur.
- Otherwise d_e + d_f + d_w = 1, and (B) reads a·t = nf + e, where deg a ≤ 1.
  - w linear, e and f constant: a·t has degree 1. If t is constant: w = (n(t+f) + e)/(5eft), this is B2.
    If a is constant: w = (n + a)/(5ef), t = (e + nf)/a, this is B1.
  - e linear, f and w constant: a·t has degree 1. If t were constant, the maximum would be d_e, excluded
    above. So a is constant: e = (n + a)/(5fw), t = (e + nf)/a, this is B3.
  - f linear, e and w constant: then d_t ≥ d_f = 1 and a·t = nf + e has degree 2, so (deg a, d_t) is (0, 2)
    or (1, 1). In the first case f = (n + a)/(5ew), t = (e + nf)/a, this is B4. In the second case put
    a' := 5ewt − X, of degree ≤ 1. Then
    a·a' = 25e²w²ft − 5ewX(f + t) + X² = 5ew·(5efwt − X(f+t)) + X² = X² + 5e²w,
    so the polynomial X² + 5e²w, which has no real zero, would have the factor a of degree 1. Impossible.

In every case in which a is a constant it is positive, since a·t(n) > 0. ∎

Scope: the statement classifies the families in which the four letters are polynomials in n on a whole
class. I did not prove that a solution x, y, z that is polynomial in n forces the letters e, f, w, t of
Statement 3 to be polynomials (the splitting into letters could in principle change from prime to prime).

## 4b. Inverse classes — proved (new in session 2)

Three of the families come in pairs whose residue classes are inverse to each other.

1. (A2 ↔ A2) Let e, w, t ≥ 1 and m = 5ewt − 1. The n of family A2 with letters (e, w, t) form one residue
   class r mod m, the n of A2 with letters (t, w, e) form one class r' mod m, and r·r' ≡ 1 (mod m).
2. (A1 ↔ B2) Let e, f, t ≥ 1 with t ∣ e + f, a = (e+f)/t and gcd(a, 5ef) = 1. The n of A1 with letters
   (e, f, t) are the class −a mod 5ef; the n of B2 with letters (e', f', t') = (t, e, f) are the class
   −a⁻¹ mod 5ef.
3. (B3 ↔ B3) Let f, w ≥ 1 and 1 + 5f²w = a·a' with a, a' ≥ 1. Then all n ≡ −a (mod 5fw) and all
   n ≡ −a' (mod 5fw) are solvable (special case of B3), and (−a)(−a') ≡ 1 (mod 5fw).

*Proof.* 1. m ≡ −1 modulo e and modulo t, so e and t are invertible mod m; the conditions nt ≡ −e and
n'e ≡ −t (mod m) say n ≡ −e·t⁻¹ and n' ≡ −t·e⁻¹.
2. The condition of B2 with letters (t, e, f) is n(f + e) ≡ −t (mod 5tef), that is n·a·t ≡ −t (mod 5eft),
that is n·a ≡ −1 (mod 5ef).
3. a·a' = 1 + 5f²w ≡ 1 (mod 5fw). ∎

So with every class of A2, of A1 (prime to 5ef) and of this special case of B3, the inverse class is
covered as well. The class of 1 is its own inverse. For the other families (A3, B1, B4, B3 with
a ∤ 1 + 5f²w) I found no such rule in session 2 (Statement 15 gives one for the classes that are ≡ 1
modulo all primes but one), and the computed sets of uncovered classes are close to symmetric under r ↦ r⁻¹ but not exactly: of the ten classes left by Statement 5, written as (n mod 19, n mod 23), nine are permuted by inversion
((1,1); (7,1)↔(11,1); (10,1)↔(2,1); (1,6)↔(1,4); (10,6)↔(2,4)), while (11,6) is uncovered and its inverse
(7,4) is covered (by a class of family B1 mod 4370).

## 5. The covered classes — proved, and checked by Lean

Every n ≥ 2 with n ≡ r (mod M) is solvable, for each of the following 83 pairs (M, r).

Multiples: (2,0), (3,0), (5,0), (7,0), (13,0), (17,0), (19,0), (23,0). These follow from
5/2 = 1/1+1/1+1/2, 5/3 = 1/1+1/2+1/6, 5/5 = 1/2+1/3+1/6, 5/7 = 1/2+1/5+1/70, 5/13 = 1/3+1/20+1/780,
5/17 = 1/4+1/23+1/1564, 5/19 = 1/4+1/77+1/5852, 5/23 = 1/5+1/58+1/6670, and the fact that a multiple dk of
a solvable d is solvable (multiply x, y, z by k; Lean: `Solvable.mul`).

Classes from the families of Statement 4 (75 classes):

| M | r | family | fixed letters |
|---|---|---|---|
| 4 | 3 | A2 | (e,w,t) = (1, 1, 1) |
| 5 | 2 | B2 | (e,f,t) = (1, 1, 1) |
| 5 | 3 | A1 | (e,f,t) = (1, 1, 1) |
| 5 | 4 | A1 | (e,f,t) = (1, 1, 2) |
| 9 | 4 | A2 | (e,w,t) = (1, 1, 2) |
| 9 | 7 | A2 | (e,w,t) = (2, 1, 1) |
| 14 | 9 | A2 | (e,w,t) = (1, 1, 3) |
| 14 | 11 | A2 | (e,w,t) = (3, 1, 1) |
| 14 | 13 | A2 | (e,w,t) = (1, 3, 1) |
| 15 | 11 | B2 | (e,f,t) = (1, 1, 3) |
| 34 | 27 | A2 | (e,w,t) = (7, 1, 1) |
| 34 | 29 | A2 | (e,w,t) = (1, 1, 7) |
| 34 | 33 | A2 | (e,w,t) = (1, 7, 1) |
| 35 | 26 | B2 | (e,f,t) = (2, 1, 7) |
| 35 | 31 | A1 | (e,f,t) = (1, 7, 2) |
| 39 | 19 | A2 | (e,w,t) = (1, 4, 2) |
| 39 | 31 | A2 | (e,w,t) = (8, 1, 1) |
| 39 | 34 | A2 | (e,w,t) = (1, 1, 8) |
| 39 | 37 | A2 | (e,w,t) = (2, 4, 1) |
| 65 | 36 | B3 | (a,f,w) = (94, 13, 1) |
| 65 | 51 | B2 | (e,f,t) = (1, 1, 13) |
| 65 | 56 | B3 | (a,f,w) = (9, 13, 1) |
| 85 | 66 | B2 | (e,f,t) = (2, 1, 17) |
| 85 | 76 | A1 | (e,f,t) = (1, 17, 2) |
| 119 | 99 | A2 | (e,w,t) = (1, 4, 6) |
| 119 | 113 | A2 | (e,w,t) = (6, 4, 1) |
| 130 | 41 | B3 | (a,f,w) = (89, 13, 2) |
| 130 | 61 | B3 | (a,f,w) = (69, 26, 1) |
| 130 | 81 | B3 | (a,f,w) = (49, 26, 1) |
| 130 | 111 | B3 | (a,f,w) = (19, 13, 2) |
| 170 | 111 | B3 | (a,f,w) = (59, 17, 2) |
| 170 | 121 | B3 | (a,f,w) = (49, 17, 2) |
| 255 | 91 | B3 | (a,f,w) = (929, 51, 1) |
| 255 | 241 | B3 | (a,f,w) = (14, 51, 1) |
| 510 | 211 | B3 | (a,f,w) = (299, 17, 6) |
| 510 | 481 | B3 | (a,f,w) = (29, 17, 6) |
| 1190 | 421 | B4 | (a,e,w) = (34, 1, 7) |
| 1190 | 701 | B4 | (a,e,w) = (34, 1, 7) |
| 19 | 9 | A2 | (e,w,t) = (1, 2, 2) |
| 19 | 14 | A2 | (e,w,t) = (1, 1, 4) |
| 19 | 15 | A2 | (e,w,t) = (4, 1, 1) |
| 19 | 17 | A2 | (e,w,t) = (2, 2, 1) |
| 19 | 18 | A2 | (e,w,t) = (1, 4, 1) |
| 69 | 31 | A2 | (e,w,t) = (7, 1, 2) |
| 69 | 34 | A2 | (e,w,t) = (1, 7, 2) |
| 69 | 49 | A2 | (e,w,t) = (2, 1, 7) |
| 69 | 55 | A2 | (e,w,t) = (14, 1, 1) |
| 69 | 64 | A2 | (e,w,t) = (1, 1, 14) |
| 69 | 67 | A2 | (e,w,t) = (2, 7, 1) |
| 95 | 61 | B3 | (a,f,w) = (129, 19, 1) |
| 95 | 81 | B3 | (a,f,w) = (14, 19, 1) |
| 115 | 51 | B3 | (a,f,w) = (294, 23, 1) |
| 115 | 61 | B3 | (a,f,w) = (54, 23, 1) |
| 115 | 66 | B3 | (a,f,w) = (49, 23, 1) |
| 115 | 86 | B2 | (e,f,t) = (6, 1, 23) |
| 115 | 91 | B2 | (e,f,t) = (1, 1, 23) |
| 115 | 106 | B3 | (a,f,w) = (9, 23, 1) |
| 115 | 111 | A1 | (e,f,t) = (1, 23, 6) |
| 190 | 41 | B4 | (a,e,w) = (19, 1, 2) |
| 190 | 111 | B4 | (a,e,w) = (19, 1, 2) |
| 299 | 196 | A2 | (e,w,t) = (10, 2, 3) |
| 299 | 209 | A2 | (e,w,t) = (3, 2, 10) |
| 380 | 101 | B4 | (a,e,w) = (19, 2, 2) |
| 380 | 241 | B4 | (a,e,w) = (19, 2, 2) |
| 399 | 274 | A2 | (e,w,t) = (5, 1, 16) |
| 399 | 316 | A2 | (e,w,t) = (16, 1, 5) |
| 690 | 361 | B4 | (a,e,w) = (69, 2, 1) |
| 690 | 421 | B4 | (a,e,w) = (69, 2, 1) |
| 690 | 631 | B3 | (a,f,w) = (59, 23, 6) |
| 1449 | 1324 | A2 | (e,w,t) = (5, 1, 58) |
| 4370 | 2971 | B1 | (a,e,f) = (19, 1, 46) |
| 4370 | 3431 | B1 | (a,e,f) = (19, 46, 1) |
| 15295 | 9871 | B3 | (a,f,w) = (5424, 161, 19) |
| 15295 | 14841 | B3 | (a,f,w) = (454, 161, 19) |
| 45885 | 13231 | B4 | (a,e,w) = (69, 133, 1) |

*Proof.* For each row, every n in the class satisfies the condition of the named family with the named fixed
letters (a finite congruence check, done by the search scripts and again, formally, by `omega`/`grind` in
Lean), so Statement 4 applies. The formal proofs are the theorems `FiveOverN.mod_M_r` in
`lean/FiveOverN/Results.lean`; `lake build` succeeds from a clean state, Lean accepts for every theorem the
exact statement `(n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, and `#print axioms` shows only
`propext`, `Classical.choice`, `Quot.sound` for all 83. ∎

*Corollary (computed by `search/score.py`, a sieve over all residues mod L).* With
L = 121 687 020 = 278460·19·23 the union of these classes contains all residues mod L except ten:
1, 12809161, 17821441, 19213741, 37035181, 56248921, 56805841, 83259541, 95233321, 102473281. Hence:

**every n ≥ 2 is solvable, except possibly those with n ≡ 1 (mod 278460) and
(n mod 19, n mod 23) ∈ {(1,1), (1,4), (1,6), (2,1), (2,4), (7,1), (10,1), (10,6), (11,1), (11,6)}.**

Statement 10 proves two more of these classes, (11,6) and (10,6), with two further Lean theorems; eight
remain (Statement 6).

The 44 classes with modulus dividing 278460 alone already leave only the class 1 mod 278460
(`search/cover_278460.json`; this reproduces a result attributed in the literature to B. M. Stewart, 1964).
The 64 classes with modulus dividing 6 404 580 = 278460·23 (state of session 1,
`search/cover_6404580.json`) leave the classes n ≡ 1 (mod 278460), n ≡ 1, 4, 6 (mod 23).

## 6. What remains

Not proved solvable for all their members, after Statements 5 and 10: the eight classes mod
L = 121 687 020 with the residues

1, 12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281,

that is n ≡ 1 (mod 278460) and (n mod 19, n mod 23) ∈ {(1,1), (7,1), (10,1), (1,6), (2,4), (2,1), (1,4), (11,1)}.
They are 8 of the 21 897 216 classes prime to L (share 3.65·10⁻⁷) and 8 of all 121 687 020 classes.

## 6a. No single family contains one of the remaining classes — proved, computer-assisted (new in session 2)

**Statement.** Let L = 121 687 020 and let n₀ be one of the ten residues left by Statement 5. There is no family
of Statement 4 (A1–A3, B1–B4 with positive integers as fixed letters) whose set of n contains the whole
class n₀ mod L. Consequently no class r mod M with M ∣ L that is contained in the set of one family meets
the ten classes: for this L the 83 theorems are the most that can be proved with one family (by 4a: with
one set of polynomial letters) per theorem. This does not exclude a proof that uses several families for
the sub-classes of one class; see Statement 10.

*Proof.* For n₀ = 1 this is Statement 7. Let n₀ ≠ 1; then gcd(n₀, L) = 1. Write M for L, and suppose a
family is valid for all n = n₀ + Mk, k ≥ 0. I show that its fixed letters lie in an explicit finite list.

- A1 (e, f, t; a = (e+f)/t): w = (n+a)/(5ef) is an integer at n₀ and at n₀ + M, so 5ef ∣ M and
  a ≡ −n₀ (mod 5ef). As 1 ≤ a ≤ e + f < 5ef, a is the least positive residue of −n₀, and t = (e+f)/a.
- A2 (e, w, t; m = 5ewt − 1): f = (nt+e)/m at n₀ and n₀ + M gives m ∣ Mt, and gcd(m, t) = 1, so m ∣ M.
- A3 (a, f, w): e = (n+a)/(5fw) gives 5fw ∣ M; t = (e+f)/a at n₀ and n₀ + M gives a ∣ M/(5fw).
- B1 (a, e, f): w = (n+a)/(5ef) gives 5ef ∣ M and a ≡ −n₀ (mod 5ef); t = (e+nf)/a at n₀ and n₀ + M gives
  a ∣ Mf. A prime p dividing a and f divides n₀ (because n₀ ≡ −a mod 5ef) and M: impossible. So
  gcd(a, f) = 1 and a ∣ M.
- B2 (e, f, t): w = (n(t+f)+e)/(5eft) at n₀ and n₀ + M gives 5eft ∣ M(t+f) and 5eft ∣ n₀(t+f) + e. Let
  pʲ be an exact prime power divisor of e. Then pʲ ∣ n₀(t+f) and pʲ ∣ M(t+f); as p does not divide both n₀
  and M, pʲ ∣ t+f. So s := (t+f)/e is an integer, 5ft ∣ n₀s + 1, hence gcd(s, 5ft) = 1, and 5ft ∣ Ms gives
  5ft ∣ M. Finally s ≡ −n₀⁻¹ (mod 5ft) and 1 ≤ s ≤ t+f < 5ft, so s, and with it e, is determined by f, t.
- B3 (a, f, w): e = (n+a)/(5fw) gives 5fw ∣ M and a ≡ −n₀ (mod 5fw). With S = 1 + 5f²w we have
  at = e + nf = eS − af; between n₀ and n₀ + M the letter e changes by c = M/(5fw), so a ∣ cS.
- B4 (a, e, w): f = (n+a)/(5ew) gives 5ew ∣ M and a ≡ −n₀ (mod 5ew); put c = M/(5ew), so f = f₀ + ck.
  A prime dividing a and 5ew divides n₀ and M, so gcd(a, 5ew) = 1. Now at = e + nf = e + 5ewf² − af, so
  a ∣ e + 5ewf² for f = f₀, f₀ + c, f₀ + 2c, and therefore a ∣ c(2f₀ + c) and a ∣ c(2f₀ + 3c); also
  gcd(a, f₀) = 1 (a common prime would divide e). Let pʲ be an exact prime power divisor of a. If p is odd
  and p ∤ c, then p divides 2f₀ + c and 2f₀ + 3c, hence 2c: impossible; so p ∣ c, then p ∤ 2f₀ + c and
  pʲ ∣ c. If p = 2: e, w are odd, n₀ and n₀ + M are odd (M is even), so f₀ and f₀ + c are odd and c = 2c₁.
  If c₁ is even, f₀ + c₁ is odd and 2ʲ ∣ c·2(f₀ + c₁) gives 2ʲ ∣ 2c. If c₁ is odd, the even numbers f₀ + c₁
  and f₀ + 3c₁ differ by 2c₁ ≡ 2 (mod 4), so one of them is not divisible by 4 and 2ʲ ∣ 8c₁ = 4c.
  In all cases a ∣ 4c.

So: the two letters (u, v) other than a (resp. e in B2, t in A1) satisfy 5uv ∣ M, the third letter runs
through the divisors of M (B1, A3), of (M/(5uv))·(1 + 5u²v) (B3), of 4M/(5uv) (B4), or is determined (A1,
B2), and A2 has 5ewt − 1 ∣ M. The program `search/exhaust.py` runs through all these letters (8748 ordered
pairs (u, v), about 1.16 million candidates for eleven classes) and tests each candidate on n₀ + Mk,
k = 0, 1, 2, 3, in exact arithmetic. For each of the nine n₀ no candidate passes. (Controls: for the two
classes 114447061 and 120294721, which are covered, it finds exactly the family of the table, and
`search/exhaust_test.py` checks that for a random class mod L inside each of the 75 classes of the table it
finds the family of the table.) ∎

## 7. The class of 1 can never be reached by these families — proved

Let a residue class r mod m be contained in the set of n described by one family of Statement 4 with fixed
letters (that is how every theorem above arises). Then r ≢ 1 (mod m).

*Proof.* If r ≡ 1 (mod m), then n = 1 is in the class, the formulas give positive integers e, f, w, t, and by
(A) or (B) 5/1 would be a sum of three unit fractions. But such a sum is at most 3. ∎

Consequently, whatever moduli are used, the method of Statements 1–5 leaves the class 1 mod L uncovered, so
the share of uncovered classes prime to L stays at least 1/φ(L). By Statement 4a the same is true for every
family whose letters are polynomials in n. (This is the analogue, for 5/n, of the known fact that polynomial
identities for 4/n never cover a class that contains a square: here the only obstruction of this kind is the
number 1, since 5/1 has no solution while 5/k² has one for every k ≥ 2 for which 5/k has one.)

## 8. Every n with 2 ≤ n ≤ 10¹⁵ is solvable — computation (new in session 2)

*Statement.* Every integer n with 2 ≤ n ≤ 10¹⁵ is solvable.

*Proof (computer-assisted; the part for the ten classes is not formalised in Lean).* If n is not in one of the ten classes left by Statement 5, that statement applies. For every n ≤ 10¹⁵, n ≥ 2, in these classes
(in fact in twelve classes: the ten and the two classes 114447061, 120294721 mod L, which were still open
when the computation was started) the program `search/verify_small.py` found positive integers x, y, z
and checked 5xyz = n(yz + xz + xy) in exact integer arithmetic: 98 613 640 values of n, none without a
solution. It looks for letters with 5efw = n + a and a ∣ e + f (identity (A)) or a ∣ e + nf (identity (B)),
where two of the letters e, f, w are at most 120; the largest a that was needed is 489. ∎

The solutions are not stored; the run (`python3 search/verify_small.py 121687020 N nproc residues`) took
under two minutes on six cores for N = 10¹⁴ (largest a: 229) and about five minutes on twelve cores for
N = 10¹⁵. That such small letters always suffice is the numerical reason to believe the
conjecture; it is not a proof of anything beyond the bound.

## 9. Open / unproved, and why the remaining classes resist

- **The conjecture itself.** The eight classes of Statement 6 are open here.
- **The class 1 mod L** cannot be covered by any polynomial family (Statements 4a and 7), for any L. A proof
  for it would need an idea that is not a parametric identity: for each prime p ≡ 1 one must show that
  one of the numbers 5efw − p = a has a divisor relation a ∣ e + f or a ∣ e + pf, and the families only do
  this by fixing a (or t) in advance.
- **The other classes** (nine after Statement 5, seven after Statement 10) are not excluded by Statement 7,
  but by Statement 6a no family contains one of them as a whole. What does happen is that each class splits when a further prime q is put into the
  modulus, and some of the pieces are covered. Experiments (bound 3000 on the letters, so these are upper
  bounds for what is left; "uncovered" = number of classes prime to M inside 1 mod 278460 that stay
  uncovered):

  | M = 278460·Q, Q = | 23 | 7 | 11 | 19 | 29 | 43 | 4·23 | 7·23 | 11·23 | 7·19 | 11·19 | 23² | 19·23 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | uncovered | 3 | 4 | 6 | 5 | 10 | 9 | 10 | 12 | 13 | 17 | 27 | 64 | 12 (10 with bound 300 000) |
  | of | 22 | 7 | 10 | 18 | 28 | 42 | 88 | 154 | 220 | 126 | 180 | 506 | 396 |
  | share of classes prime to M | 2.5e-6 | 1.0e-5 | 1.1e-5 | 5.0e-6 | 6.5e-6 | 3.9e-6 | 2.1e-6 | 1.4e-6 | 1.1e-6 | 2.4e-6 | 2.7e-6 | 2.3e-6 | 5.5e-7 (4.6e-7) |

  (Q = 2·23, 9·23, 13·23, 17·23 give nothing beyond Q = 23.) Each new prime keeps a fraction between about
  0.14 and 0.6 of what was left, so the uncovered share goes down, but the modulus L is multiplied by q, and
  the class of 1 always stays. Only these numbers are computations; turned into Lean theorems is the column
  19·23. Exhaustive counts for the ten classes left by Statement 5 (`search/exhaust_q.py`, the class of 1 included): a
  further factor 2 in the modulus leaves 15 of the 20 sub-classes prime to the modulus uncovered, a factor 7
  leaves 34 of 70, a factor 11 leaves 36 of 100.
- **Choice of L.** I stopped at L = 121 687 020 on purpose. I do not know how the scoring script computes
  the shares modulo L; a plain sieve over all residues (`search/score.py`, pure Python) takes 21 seconds for
  this L, and would become heavy for L ≈ 10⁹ or more. Among the moduli 278460·Q below
  1.5·10⁸ that I tried, Q = 19·23 gives the smallest uncovered share.
- Statement 4a is about letters that are polynomials on a whole residue class. It does not exclude proofs
  that choose the letters in a non-polynomial way (for instance depending on the factorisation of n + a).
- Statement 8 is a computation in Python, not a Lean proof.

## 10. Several families for one class: two more classes, without enlarging L — proved, checked by Lean (new in session 2)

Statement 6a is about one family per class. The following is trivial but changes what is possible.

*Statement.* Let n₀ mod L be a residue class and Q ≥ 1. Suppose each of the Q classes n₀ + Lj mod LQ
(0 ≤ j < Q) either consists of multiples of a solvable number, or is contained in the set of n of one
family of Statement 4. Then every n ≥ 2 with n ≡ n₀ (mod L) is solvable. The same holds if some of the
Q classes are split again in the same way (a finite tree).

*Proof.* Every n ≡ n₀ (mod L) lies in exactly one of the Q classes. ∎

In Lean such a proof is a case distinction on n mod LQ, the leaves being auxiliary lemmas whose names are
not of the form `mod_M_r`. The theorem itself is `mod_L_n₀`, so no new modulus enters the least common
multiple L. A class that contains 1 can never be treated this way (one of its sub-classes contains 1 again,
Statement 7), so the best that can be reached for a given L is: everything except the class 1 mod L, that is an uncovered share of 1/φ(L) among the classes prime to L (4.6·10⁻⁸ for L = 121 687 020, eight
times less than now).

**Carried out for two classes.** Every n ≥ 2 with n ≡ 17821441 (mod L) and every n ≥ 2 with
n ≡ 56248921 (mod L), L = 121 687 020, is solvable. Proof: split by Q = 5; each of the five classes
mod 5L = 608 435 100 is contained in the set of one family (found by `search/tree.py`):

| class mod 5L | family | fixed letters | the family holds on |
|---|---|---|---|
| 17821441 | A3 | (a,f,w) = (9, 5, 1) | n ≡ 91 (mod 225) |
| 139508461 | A3 | (a,f,w) = (14, 5, 1) | n ≡ 211 (mod 350) |
| 261195481 | B4 | (a,e,w) = (19, 1, 10) | n ≡ 581 (mod 950) |
| 382882501 | B4 | (a,e,w) = (1449, 5, 1) | n ≡ 20476 (mod 36225) |
| 504569521 | B2 | (e,f,t) = (2, 133, 5) | (checked by Lean on the class mod 5L) |
| 56248921 | B3 | (a,f,w) = (104, 35, 19) | (checked by Lean on the class mod 5L) |
| 177935941 | A3 | (a,f,w) = (9, 5, 1) | n ≡ 91 (mod 225) |
| 299622961 | A3 | (a,f,w) = (14, 5, 1) | n ≡ 211 (mod 350) |
| 421309981 | B4 | (a,e,w) = (69, 5, 1) | n ≡ 1156 (mod 1725) |
| 542997001 | B4 | (a,e,w) = (1449, 5, 1) | n ≡ 20476 (mod 36225) |

Formal proofs: `FiveOverN.mod_121687020_17821441` and `FiveOverN.mod_121687020_56248921` in
`lean/FiveOverN/Trees.lean` (generated by `search/gen_tree.py`); the leaves are the lemmas `aux_…`. Same
checks as in Statement 5 (exact statement, axioms). ∎

All these families have 25 in their modulus (one of the fixed letters is divisible by 5): the square of 5
was never put into a modulus before, and it is the most effective splitting found so far. This suggests
redoing the whole cover with 25 allowed in the moduli of the leaves; that was not done.

What I know about the other classes (exhaustive searches with `search/exhaust_q.py`, `search/tree.py`;
these are computations about the nine classes other than 1 that Statement 5 leaves):

- Q = 5: all five sub-classes are covered for the two classes above; for 37035181 and 102473281 one
  sub-class stays uncovered, for 12809161, 19213741, 56805841, 83259541, 95233321 two.

- Q = 2: of the 18 sub-classes of the nine classes, 5 are covered by one family; no class has both.
- Q = 7 (modulus 7L, i.e. 49 in the modulus): of the 63 sub-classes, 33 are covered by one family; the
  numbers of uncovered sub-classes for the nine classes (in increasing order of their residues) are
  4, 4, 2, 4, 2, 3, 3, 4, 4. No class has all seven.
- Q = 3 covers 0, 1 or 2 of the three sub-classes, depending on the class (seen for five of the nine).
- Q = 11: between 2 and 5 of the 10 sub-classes prime to 11 stay uncovered, for each of the nine classes.
- Q = 13: all 13 sub-classes stay uncovered for seven of the nine classes, 8 of 13 for the other two.
- Q = 17: all 17 sub-classes stay uncovered; Q = 19: 15 to 19 of 19.
- So no class is done by a single splitting with Q ∈ {2, 7, 11, 13, 17, 19}, and two are done by Q = 5. Deeper trees: for the five classes
  12809161, 17821441, 19213741, 56248921, 102473281 there is no tree with at most three successive
  splittings in which every splitting is by 2 or by 3 (complete search; splitting by 2 and 3 repeatedly
  leaves an uncovered sub-class each time). For each of the seven remaining classes other than 1 there is no tree with at most two
  successive splittings in which every splitting is by 2, 3 or 5 (complete search). Trees that mix in 7, 11
  or larger primes, or are deeper, were not searched to the end.

Whether finite trees exist for the remaining seven classes is open. A heuristic count (each sub-class is covered
with a probability between about 0.25 and 0.5, and at every node one may choose any prime) suggests that
they often exist, but may be large.

## 11. The remaining classes as a covering-system problem — reformulation proved, searches computational (new in session 3)

Session 3 proved no new class. It replaced the slow tree search of Statement 10 by a much faster,
family-first search, and found out more about how the seven classes other than 1 resist.

**11a. Reformulation (proved).** Let n₀ mod L be a class with gcd(n₀, L) = 1 and write n = n₀ + L·j,
j ≥ 0. Let (m, r) be a residue class contained in the set of n of one family of Statement 4, put
g = gcd(m, L) and m′ = m/g. If r ≢ n₀ (mod g), the class r mod m does not meet the class n₀ mod L. If
r ≡ n₀ (mod g), then n₀ + L·j ≡ r (mod m) holds exactly for the j in one residue class j₀ mod m′, namely
j₀ ≡ ((r − n₀)/g)·(L/g)⁻¹ (mod m′). Likewise, for a prime p ∤ L, the n = n₀ + L·j divisible by p are the
j in one class mod p. Hence: *if finitely many such classes j₀ mod m′ cover all integers j (a covering
system), then every n ≥ 2 with n ≡ n₀ (mod L) is solvable* (given that the primes p used are solvable).

*Proof.* n₀ + L·j ≡ r (mod m) ⇔ L·j ≡ r − n₀ (mod m). This is solvable iff g ∣ r − n₀, and then
equivalent to (L/g)·j ≡ (r − n₀)/g (mod m′), where L/g is invertible mod m′. The rest is Statement 10
(a covering system with lcm N of its moduli is a case distinction on j mod N). ∎

So the question "is the class n₀ mod L provable by families" is exactly: do the j-classes coming from
family classes that meet n₀ mod L contain a covering system of ℤ. The class of 1 has none (Statement 7:
the class j ≡ 0 mod N is never covered). For the seven other classes this is open.

**11b. The search (computational, letters bounded, so not exhaustive).** `search/cover.py Q UV A out.pkl`
enumerates the families with the two small letters u, v (5uv ∣ L·Q, uv ≤ UV) and the third letter a ≤ A
(a divisor of 4LQ; for B3 a divisor of 1 + 5u²v times such a divisor), keeps the classes that meet one of
the seven classes and have m′ ∣ Q, and checks every class on three members in exact arithmetic. For
Q = 5 it takes 0.2 s and reproduces the exhaustive result of Statement 10 (uncovered sub-classes
2, 2, 1, 2, 2, 2, 1). Numbers of j mod Q not covered by any class found (greedy sieve over all j mod Q;
UV = A = 3000 for the first row, 10000 for the other two), for the classes in the order
12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281:

| Q | uncovered j of Q |
|---|---|
| 11550 = 2·3·5²·7·11 | 169, 45, 11, 63, 85, 178, 169 |
| 138600 = 2³·3²·5²·7·11 | 1932, 296, 66, 234, 389, 894, 1932 |
| 334950 = 2·3·5²·7·11·29 | 931, 162, 14, 97, 255, 318, 912 |

No class is covered. For 37035181 the uncovered share is 4·10⁻⁵ of the class at Q = 334950.

A database of 841 477 classes (Q = 2³·3²·5²·7·11·13·17·19·23·29·31·37·41·43, UV = A = 10000, 125 s on 14
cores) and a depth-first tree search in it (`search/treesearch.py`; at every node the four primes with the
fewest uncovered sub-classes are tried, up to nine successive splittings) found no tree for any of the
seven classes.

A complete search in the same database with the splitting primes restricted to 2, 3, 5, 7, 11, 29, 43
(every order, every node; the moduli of the nodes divide L·2³·3²·5²·7·11·29·43) also found no tree for any
of the seven classes (17 s; `search/run_ts.py 2,3,5,7,11,29,43 11 11 7 …`). This is complete for the
database, not for the families: the database has the letter bounds UV = A = 10000 and the restrictions on
A2, B2, B4 written in `search/cover.py`.

A further database with higher powers and larger letters (Q = 2⁴·3³·5³·7²·11²·29·43, UV = A = 40000,
397 306 classes, 240 s): the tree search with the four best primes per node found no tree with up to ten
successive splittings for any of the seven classes; the complete search in it was stopped by a time limit
of 200 s without a result. A complete search in the first database with the ten splitting primes
2, 3, 5, 7, 11, 29, 31, 37, 41, 43 was stopped after 240 s without a result.

With one fixed order of splitting at all nodes the number of uncovered sub-classes grows. Order
5, 5, 3, 11, 29, 2, 7, 43, 2, 3, 2 (`search/diag4.py`), numbers of uncovered sub-classes after each step:

| class | after 5, 5, 3, 11, 29, 2, 7, 43, 2, 3, 2 |
|---|---|
| 12809161 | 2, 5, 15, 64, 362, 362, 931, 3104, 6139, 17317, 32420 |
| 19213741 | 2, 4, 8, 26, 165, 162, 162, 579, 1158, 3312, 6291 |
| 37035181 | 1, 1, 1, 1, 2, 4, 14, 35, 55, 165, 330 |
| 56805841 | 2, 4, 7, 14, 42, 84, 97, 263, 408, 1035, 1698 |
| 83259541 | 2, 4, 7, 23, 135, 192, 255, 1102, 1781, 4336, 8024 |
| 95233321 | 2, 6, 16, 31, 92, 148, 318, 1025, 1670, 4691, 6582 |
| 102473281 | 1, 5, 15, 64, 353, 353, 912, 2508, 4345, 12384, 23367 |

(The share of the class that is uncovered falls, for 37035181 to 330 of 172 834 200 sub-classes, but the
number of uncovered sub-classes does not go to zero.)

**11c. What the uncovered set looks like (computational observations, not theorems).**

- For 37035181 the successive splittings by 5, 5, 3, 11 leave exactly one sub-class uncovered at each
  step, a single thread: the uncovered j are exactly those with j ≡ 367 (mod 825), 825 = 3·5²·11, before
  2, 7 and larger primes are used. For the other six classes the same four splittings leave between 14
  and 64 sub-classes (table above).
- For a fixed splitting prime p the number of uncovered sub-classes hardly depends on the node, only on p
  and on the class: for 37035181, p = 13, 17, 19, 23 leave 12–19 of p (useless; these primes are in L
  already and what enters is p²); over all seven classes p = 7 leaves 1–4 of 7, p = 29 leaves 1–10 of 29,
  p = 43 leaves 2–8 of 43, p = 31, 37, 41 leave 3–18. The primes that help most are 5, 3, 11, 7, 29, 43.
- The set of uncovered residues n mod p shrinks slowly when further primes are in the modulus (for
  37035181 and p = 29: {1, 5, 6, 11} at the root, {1, 5} below j ≡ 67 mod 75), and it became empty
  in one case only (last item). So the uncovered set behaves almost like a product set over the primes, and a product
  of non-empty sets is not empty: this is the reason the trees do not close.
- At the nodes examined (`search/diag2.py`, `search/diag3.py`: the root and two or three nodes of the
  thread for each of the seven classes) the sub-class with n ≡ 1 (mod p) is uncovered for every new prime
  p ∈ {11, 31, 37, 41, 43, 59, 79, 89, 109, 139, 149, 179, 199}, and for p = 29 in five of the seven
  classes (not for 56805841 and 95233321). I have no proof that this must be so; it looks like a shadow of
  Statement 7 (a family class cannot contain 1), and it fits the fact that all open classes are
  ≡ 1 mod 278460.
- With a second database (Q = 4·3·5²·7·11·29·43·59·79·89·109·139·149·179·199, UV = A = 12000, 2.1 million
  classes) the primes 59, …, 199 leave between a fifth and four fifths of their sub-classes uncovered:
  with these bounds they do not help. One node was seen where a splitting closes: for 19213741, the node
  j ≡ 1882 (mod 23925), 23925 = 3·5²·11·29, is finished by the split by 2 (both sub-classes are family
  classes). So closed branches exist; a whole tree was not found.

**11d. Not done / open.** A covering system for any of the seven classes; an exhaustive (not bounded)
version of 11b; a proof that none exists. The two complete searches named in 11b that were stopped by
their time limits are unfinished, so for the moduli L·2⁴·3³·5³·7²·11²·29·43 nothing is decided.

## 12. A criterion for covering trees, and core classes — criterion proved, the rest computational (new in session 4)

Session 4 proved no new class. It explains, with one proved criterion and bounded computations, why the
tree searches of Statements 10 and 11 fail.

**Definitions.** A *leaf class* is a residue class r mod m that is contained in the set of n of one family
of Statement 4, or a class 0 mod p for a solvable prime p. A *point* is a sequence x = (x_N)_{N ≥ 1} of
residues x_N mod N with x_N ≡ x_{N′} (mod N) whenever N ∣ N′ (an element of the profinite completion of
ℤ; every integer is a point). The point x *lies in* the class r mod m if x_m ≡ r (mod m).

**12a. Criterion (proved).** Let n₀ mod L be a residue class. The following are equivalent:

1. there are finitely many leaf classes whose union contains every integer n ≡ n₀ (mod L) (this is what a
   covering tree of Statement 10, or a covering system of Statement 11a, is; by periodicity it is the
   same to ask this only for the n ≥ 2);
2. every point x with x_L ≡ n₀ (mod L) lies in some leaf class.

*Proof.* (1 ⇒ 2) Let (m_i, r_i), i ≤ s, be the leaf classes, N a common multiple of L and all m_i, and x a
point with x_L ≡ n₀. The integer n = x_N (taken in [0, N)) is ≡ n₀ mod L, so n ≡ r_i (mod m_i) for some i,
and x_{m_i} ≡ x_N = n ≡ r_i (mod m_i): x lies in the i-th class.

(2 ⇒ 1) Put N_k = L·k! for k ≥ 1. Call a class c mod N_k (with c ≡ n₀ mod L) *bad* if it is not contained in
a union of finitely many leaf classes. Suppose 1 fails; then n₀ mod L = n₀ mod N_1 is bad. A bad class mod
N_k is the union of its k+1 sub-classes mod N_{k+1}, so one of these is bad. This gives bad classes
c_k mod N_k with c_{k+1} ≡ c_k (mod N_k). For every N put x_N := c_k mod N for any k ≥ N (then N ∣ k! ∣ N_k,
and the value does not depend on k). x is a point with x_L ≡ n₀. By 2 it lies in a leaf class r mod m.
For k ≥ m we have m ∣ N_k and c_k ≡ x_m ≡ r (mod m), so the class c_k mod N_k is contained in the single
leaf class r mod m and is not bad. Contradiction. ∎

So a class is provable by families exactly if no point of it is missed by all leaf classes. Statement 7
is the simplest instance: the point x = 1 is missed. A class 0 mod p contains a point x only if
x_p = 0.

**12b. Core points and core classes (proved).** Let T be a finite set of primes. A *T-core point* is a
point x with x_N = 1 for all N prime to T. A family class r mod m is a *T-core class* if r ≡ 1 modulo the
largest divisor m₂ of m that is prime to T. A T-core point x with x_p ≠ 0 for all p ∈ T lies in a leaf
class r mod m if and only if that class is a family class, a T-core class, and x ≡ r modulo the T-part
m/m₂. (Clear from the definitions: x ≡ 1 mod m₂.) By Statement 7 a T-core class has m/m₂ > 1.

For T = {q}, q ≠ 5, and c ∉ {0, 1} mod q, the q-core classes r mod m with r ≡ c (mod q), m = q^k·m₂, are
described as follows.

- A1 (e, f, t), a = (e+f)/t: the class is −a mod 5ef, so q^k ‖ ef and m₂ = 5ef/q^k divides a + 1.
- B2 (e, f, t): necessarily e ∣ f + t, and with s = (f+t)/e the class is −s⁻¹ mod 5ft; it is the inverse
  of the A1 class with letters (f, t, e) (Statement 4b). *Proof.* Let pⁱ ‖ e and n in the class. Then
  pⁱ ∣ n(t+f), since 5eft ∣ n(t+f) + e. If p ∣ m, then p ∤ n (n ≡ 1 mod p, or p = q and n ≡ c), so
  pⁱ ∣ t+f. If p ∤ m: the solution set of n(t+f) ≡ −e (mod 5eft) is a class modulo
  m = 5eft/gcd(t+f, 5eft), so the full power of p in 5eft divides t+f, and again pⁱ ∣ t+f. Then
  n(t+f) + e = e(ns + 1), and the condition is ns ≡ −1 (mod 5ft). ∎
- A2 (e, w, t): the class is −5e²w mod m with m = 5ewt − 1 (because t⁻¹ ≡ 5ew mod m); it is a core class
  iff m₂ ∣ S := 5e²w + 1. Writing S = m₂·d one has m₂ ≡ −q^{−k} and d ≡ −q^k (mod 5ew), and *m₂ or d is
  the least positive residue of its class mod 5ew* (otherwise m₂·d ≥ (5ew)² > S). So for given (e, w, k)
  there are at most two core classes, and they are found without factoring.
- B3 (a, f, w): only the special case a ∣ 1 + 5f²w occurs. *Proof.* With g = gcd(a, 1+5f²w), a₁ = a/g the
  class is −a mod 5fw·a₁, so r ≡ 0 mod a₁; the part of a₁ prime to q divides r and r − 1, hence is 1;
  and q ∣ a₁ would give r ≡ 0 mod q. ∎ The condition is then a ≡ −1 (mod m₂), m₂ = 5fw/q^k.
- A3 (a, f, w), class −a − 5f²w mod 5afw: a ≡ −1 modulo the q-free part of 5fw, and the q-free part of a
  divides 1 + 5f²w.
- B4 (a, e, w): a ≡ −1 modulo the q-free part of 5ew, gcd(a, 5ew) = 1, and the q-free part of a divides
  1 + 5e²w (put n ≡ 1 in a ∣ e + nf, f = (n+a)/(5ew)).
- B1 (a, e, f): a ≡ −1 modulo the q-free part of 5ef, and the q-free part of a divides e + f.

(For A3, B4, B1 these are necessary conditions, used as filters; the classes themselves are then computed
and tested.)

**12c. Computations (bounded searches; `search/core.py`, `search/core2.py`, `search/coregrid.py`,
`search/coresum.py`; every class found is re-checked on three members in exact arithmetic).**
`core.py q B K` enumerates the q-core classes with the product of the two small letters ≤ B: A1, B2, B3
completely for these pairs, A2 completely for these pairs and k ≤ K, and A3, B1 with a ≤ 40B, B4 with
a ≤ 20000.

*q = 19.* For every residue c mod 19 other than 0, 1, 2, 7, 10, 11 there is a 19-core class with
k = 1 and r ≡ c (they are among the classes with 19 in the modulus in the table of Statement 5). For
c ∈ {2, 7, 10, 11} — the residues mod 19 of the four open classes with n ≡ 1 mod 23 — there is **no**
19-core class with k = 1 for B = 300, 4000, 20000, 100000. Classes with k ≥ 2 exist; each contains the points
with x ≡ r mod 19^k. Number of residues mod 361 (of the 19 in the fibre x ≡ c mod 19) hit by a core class
with k = 2, and share of the fibre c + 19ℤ₁₉ covered by all core classes found with k ≤ 4:

| c | B = 300, K = 3 | B = 4000, K = 4 | B = 20000, K = 4 | B = 100000, K = 5 |
|---|---|---|---|---|
| 2 | 3 of 19; 17 % | 3 of 19; 18 % | 5 of 19; 28 % | 6 of 19; 33 % |
| 7 | 0 of 19; 0 % | 2 of 19; 11 % | 4 of 19; 22 % | 5 of 19; 27 % |
| 10 | 3 of 19; 17 % | 3 of 19; 18 % | 5 of 19; 28 % | 6 of 19; 33 % |
| 11 | 1 of 19; 5 % | 2 of 19; 11 % | 4 of 19; 22 % | 5 of 19; 27 % |

(No core class with k = 1 for these four c at B = 100000 either.)

(Examples for c = 7, k = 2: A2 (e,w,t) = (257, 2, 42), class 95083 mod 107939 = 19²·299; B3 (a,f,w) =
(69, 2527, 1), class 12566 mod 12635 = 19²·35.) The covered share grows with the bound, slowly, and is far
from 100 %.

*q = 23.* For c = 4 and c = 6 (the residues of the open classes 95233321 and 37035181) there are 23-core
classes with k = 1: B4 (a,e,w) = (1449, 58, 1), class 164431 mod 420210 = 2·3²·5·7·23·29, and
B4 (1449, 5, 1), class 20476 mod 36225 = 3²·5²·7·23. So the {23}-core points of these two classes are
covered. But the second class needs n ≡ 1 mod 25. For T = {5, 23} (`core2.py 5,23 5000 3 40 "{5:[1],23:[4,6]}"`,
191 core classes) the points with x ≡ 1 mod 5 at 5, x ≡ 6 mod 23 at 23 and 1 elsewhere are covered except
for an exact product set: x ≡ 21 mod 125 at 5 (20 of the 25 residues mod 3125 above it) times 435 of the
529 residues mod 23³ at 23; that is, of the points with x ≡ 21 mod 125 only 34 % are covered. This is the
"thread" j ≡ 367 mod 825 of Statement 11c (there n ≡ 21 mod 125, n ≡ 1 mod 27 and mod 11). For
x ≡ 4 mod 23 all of these points are covered (by the first class above).

*T = {19, 23}, fibre (2, 4)* (class 56805841; `core2.py 19,23 3000 2 40 "{19:[2],23:[4]}"`): all 437
cells mod 19²·23² are covered, already by the single core class A2 (e,w,t) = (316, 1, 13), class
14195 mod 20539 = 19·23·47 (14195 ≡ 2 mod 19, ≡ 4 mod 23, ≡ 1 mod 47). In tree language: the sub-class
n ≡ 1 mod 47 of 56805841 is one family class.

*Further primes for the two classes with covered core points* ("first level" = core classes whose
T-part divides the product of the primes of T).

- 95233321 and the prime 29 (`core2.py 23,29 6000 1 40 …`, `core3sum.py`): among the points that are 4 at
  23, v at 29 and 1 elsewhere, those with v = 1 and with 24 of the 27 other residues v ≢ 0 lie in a
  first-level core class; none was found for v ∈ {5, 6, 8}. With second powers
  (`core2.py 23,29 15000 2 40 "{23:[4],29:[5,6,8]}"`, grid mod 23²·29²) the fibres for v = 5, 6, 8 stay
  uncovered to 71 %, 71 %, 65 % (475, 476, 432 of 667 cells).
- 56805841 (2 at 19, 4 at 23): its points that are 1 at 29 lie in the class 164431 mod 420210 above (which
  has no condition at 19), its points that are 1 at 47 in the class 14195 mod 20539. For the points that
  are u at 29, v at 47 (u, v ∉ {0, 1}) and 1 elsewhere (`core2.py 19,23,29,47 5000 1 40 …`,
  `core4sum.py`, 1268 core classes): 1206 of the 1215 pairs (u, v) lie in a first-level core class; none
  was found for the nine pairs (2,5), (2,19), (2,37), (5,5), (5,19), (5,21), (6,5), (6,21), (6,37).
  With second powers (`core2.py 19,23,29,47 3000 2 40 "{19:[2],23:[4],29:[2,5,6],47:[5,19,21,37]}"`,
  `core4grid.py`, cells mod 19²·23²·29²·47², small letters only: product ≤ 3000) the nine fibres stay
  uncovered to between 60 % and 68 %.

So also for these two classes some core points are not covered by the classes found; they would have to
be reached with higher powers, further primes or larger letters.

*Tree search.* A database with 23² and 5⁴ in the moduli (`cover.py "8*9*125*7*11*23*29" 10000 10000`,
40128 classes) and the complete search in it with the splitting primes 2, 3, 5, 7, 11, 23, 29
(`run_ts.py 2,3,5,7,11,23,29 12 12 7`, 38 s): no tree for any of the seven classes. The same with the
prime 47 added (106822 classes, letters ≤ 12000) was stopped by a time limit of 240 s; only the class
37035181 was finished (no tree), for the other six nothing is decided there.

**12d. What this says, and what is not proved.**

- By 12a and 12b, the class n ≡ 1 (mod 278460·23), n ≡ c (mod 19) has a proof by finitely many families
  only if *every* 19-adic integer ν ≡ c (mod 19) is ≡ r mod 19^k for some 19-core class (19^k·m₂, r).
  For c = 2, 7, 10, 11 the searches find core classes for about a third of these ν or less. I therefore
  believe that the four classes 12809161, 19213741, 83259541, 102473281 (and, by the {5, 23} data,
  37035181) have **no** proof by a finite tree of families of Statement 4, whatever the moduli. This is
  **not proved**: the searches are bounded, and letters beyond the bounds keep adding core classes
  (see the table). A proof would need (i) for each k the complete list of core classes with that k (for
  A2 the lemma in 12b reduces this to pairs (e, w); I expect, but did not prove, that for every family
  and every k the list is finite), and (ii) a bound for the total measure Σ 19^{−k} of the core classes
  with k large, to show that the union of all the sets r + 19^k ℤ₁₉ is not the whole fibre.
- For 95233321 (fibre (1,4)) and 56805841 (fibre (2,4)) the core points for T ⊂ {5, 19, 23} are covered,
  so there is no obstruction at this first stage. They are exactly the two classes for which the
  sub-class n ≡ 1 mod 29 is covered (Statement 11c). But one prime further the same phenomenon appears
  (12c: residues 5, 6, 8 mod 29 for 95233321, with fibres that stay about 70 % uncovered at the second
  level; nine pairs of residues mod 29 and mod 47 for 56805841, with fibres 60–68 % uncovered at the
  second level). Their
  uncovered sets in the database above are large
  (for 56805841, after splitting by 5, 5, 5, 23, 3, 3, 2, 2, 2, 7, 11, 29: 55992 sub-classes, with
  5 residues mod 32, 6 mod 81, 18 mod 625, 3 mod 49, 2 mod 11, 20 mod 529, 5 mod 29). So for these two
  classes a tree is not excluded by what I computed, but I now consider it unlikely too; none was found.
- The general picture behind this (heuristic, not proved): for a prime p, a T-core class that has p in its
  T-part to the first power exists only for part of the residues v mod p (13 of 17 for p = 19; all 21
  for p = 23, but for v = 6 and v = 4 only classes that need n ≡ 1 mod 25 resp. mod 29 were found;
  24 of 27 for p = 29 in the fibre of 95233321); the remaining residues need classes with p² (or with
  further primes, where the question repeats), and those are too sparse to cover a whole fibre v + pℤ_p.
  A residue class is then provable by families only if this already works out at the first level, as
  for the two classes of Statement 10.
- Consequence for the method: if this is right, then with L = 121 687 020 fixed the 85 theorems are all
  (or nearly all) that the families can prove, and the only way to raise the share is the one of
  Statement 9: put further primes into L (each prime p splits a class into sub-classes, of which a part
  becomes provable). The class of 1 always remains.

## 13. The four classes at 19 need 19² in a leaf — proved, computer-assisted (new in session 5)

Session 5 proved no new class. It turns the first observation of 12c ("no 19-core class with k = 1 for
c = 2, 7, 10, 11", there only up to a bound on the letters) into a theorem, for all letters.

**Definition.** A *level-1 core class* (for the prime 19) is a residue class r mod m that is contained in
the set of n of one family of Statement 4, with 19 ∣ m, 19² ∤ m, and r ≡ 1 (mod m/19). Its *residue* is
c = r mod 19. (By Statement 7, c ≠ 1; I only look at c ≠ 0.)

**Statement.** Level-1 core classes with residue c exist for
c ∈ {3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18} and for no other c ∈ {2, …, 18}:
**there is no level-1 core class with residue 2, 7, 10 or 11**, in any of the seven families, whatever
the fixed letters. In all seven families together the level-1 core classes come from finitely many
letter triples (numbers of pairs (triple, residue): 16 for A1, 16 for B2, 20 for A2, 14 for B3, 32 for
A3, 36 for B1, 24 for B4; `python3 search/level1.py -v`, `python3 search/level1b.py -v` list them).

**Corollary.** Let n₀ ∈ {12809161, 19213741, 83259541, 102473281} (the open classes with n ≡ 1 mod
278460·23 and n ≡ 7, 10, 2, 11 mod 19), and suppose finitely many leaf classes (Statement 12) cover the
class n₀ mod L. Then at least 19 of them are family classes r mod m with 19² ∣ m and r ≡ 1 modulo the
19-free part of m. In particular no covering tree exists whose leaves have moduli not divisible by 361.

*Proof of the corollary.* Let c = n₀ mod 19. For each of the 19 residues ρ mod 361 with ρ ≡ c (mod 19)
take the point x that is ρ at 19 (say x_{19^k} = ρ for all k ≥ 2) and 1 at all other primes; x_L = n₀.
By 12a (1 ⇒ 2) x lies in a leaf class r mod m of the cover; it is not a class 0 mod p. By 12b it is a
19-core class: r ≡ 1 modulo the 19-free part m₂ of m. If 19 ∤ m this contradicts Statement 7; if 19 ‖ m
it is a level-1 core class with residue c, which does not exist. So 19² ∣ m, and r ≡ ρ (mod 361), so the
19 points need 19 different classes. ∎

*Proof of the statement.* Existence: the classes 41, 111 mod 190 (c = 3, 16), 61, 81 mod 95 (c = 4, 5),
101, 241 mod 380 (c = 6, 13), 274, 316 mod 399 (c = 8, 12) and 9, 14, 15, 17, 18 mod 19 of the table in
Statement 5. Non-existence: for each family I derive conditions on the fixed letters that are necessary
for a level-1 core class in the set S of the family, and bounds that leave finitely many letter triples;
the programs `search/level1.py` (A1, B2, A2, B3, A3; 4 s) and `search/level1b.py` (B1, B4; 2 s) run
through all of them and compute the residues c from the definition. Throughout, (m, r) is a level-1
core class in S, m₂ = m/19, and c ∉ {0, 1}. If S is a single residue class mod P, then P ∣ m, so that
class is itself a level-1 core class (19 ∣ P by Statement 7) with the same residue; so for A1, A2, A3,
B2, B3 I may take (m, r) to be the full class S.

- **A1** (e, f, t), a = (e+f)/t, S = −a mod 5ef. Then 19 ‖ ef and 5ef ∣ 19(a+1); put
  i = 19(a+1)/(5ef) ≥ 1. Let e ≤ f (symmetry). 5ef ≤ 19(a+1) ≤ 19(2f+1) gives e ≤ 11. And
  19a = 5efi − 19 divides 19(e+f), hence divides 5ei·19(e+f) − 19(5efi − 19) = 95e²i + 361, so
  f ≤ 19e + 76/(ei) ≤ 285. Enumerated: min(e,f) ≤ 11, max(e,f) ≤ 285, all t ∣ e+f. Residues: 9, 14, 15,
  17, 18.
- **B2**: by 12b the class is the inverse of the A1 class with letters (f, t, e), and inversion maps
  level-1 core classes to level-1 core classes. Residues: the inverses of those of A1, the same set.
- **A2** (e, w, t), m = 5ewt − 1, S = −e/t mod m. Then (m/19) ∣ e + t, so m ∣ 19(e+t). Let e ≤ t
  (the condition is symmetric). 5ewt − 1 ≤ 38t gives ew ≤ 7; m divides 5ew·19(e+t) − 19m = 95e²w + 19, so
  t ≤ 19e + 4 ≤ 137. Enumerated: min(e,t)·w ≤ 7, e, t ≤ 140. Residues: 8, 9, 12, 14, 15, 17, 18.
- **B3** (a, f, w): by 12b a ∣ S₀ := 1 + 5f²w and S = −a mod 5fw. Then 19 ‖ fw; with N = 5fw/19:
  a = jN − 1, and a′ := S₀/a ≡ a⁻¹ ≡ −1 (mod N), a′ = j′N − 1 (j, j′ ≥ 1). From aa′ = 1 + 19fN:
  jj′N − j − j′ = 19f, that is **f·(5wjj′ − 361) = 19(j + j′)**. Let j ≤ j′ and D = 5wjj′ − 361 ≥ 1.
  D ≤ 38j′ gives j′(5wj − 38) ≤ 361. If 5wj ≥ 39: j′ ≤ 361/(5wj − 38) and wj ≤ 79. If 5wj ≤ 38: D divides
  5wj·19(j+j′) − 19D = 19(5wj² + 361) ≤ 11514, so j′ ≤ 2375. Enumerated: all such (w, j, j′), both a and
  a′. Residues: 4, 5, 9, 14, 15, 17, 18.
- **A3** (a, f, w), S = −a − 5f²w mod 5afw. Then 5afw ∣ 19(a + 1 + 5f²w), so with N = 5fw and
  S₀ = 1 + fN: N ∣ 19(a+1) and a ∣ 19S₀. Put i = 19(a+1)/N, b = 19S₀/a. Modulo N: 19ab ≡ 361 and
  19a ≡ −19, so N ∣ 19(b + 19); put i′ = 19(b+19)/N. Multiplying 19a = Ni − 19 and 19b = Ni′ − 361:
  **f·(5wii′ − 6859) = 361i + 19i′**. Let D = 5wii′ − 6859 ≥ 1; D ≤ 361i + 19i′. (I) If wi ≤ 3: D divides
  5wi(361i + 19i′) − 19D = 1805wi² + 130321 ≤ 146566, so i′ ≤ 30685. (II) If wi′ ≤ 72: D divides
  5wi′(361i + 19i′) − 361D = 95wi′² + 2476099 ≤ 2968579, so i ≤ 595087/(wi′). (III) Otherwise both
  factors of (5wi − 19)(5wi′ − 361) = 5w(D − 361i − 19i′) + 6859(5w + 1) ≤ 6859(5w + 1) are positive,
  which bounds i, i′ and gives w ≤ 1447. Enumerated: all (w, i, i′) of (I), (II), (III). Residues:
  4, 5, 8, 9, 12, 14, 15, 17, 18.
- **B1** (a, e, f), S: n ≡ −a (mod 5ef), a ∣ e + nf. From n, n + m ∈ S: 5ef ∣ m and a ∣ mf. So
  19² ∤ 5ef, and the 19-free part M′ of 5ef divides m₂, whence M′ ∣ a + 1 (r ≡ −a and r ≡ 1 mod M′). A
  prime p ≠ 19 dividing a, e and f would divide r (as r ≡ −a mod 5ef) and m₂, impossible as
  r ≡ 1 (mod m₂). Let p ≠ 19, pʲ ‖ a. Then pʲ ∣ m₂f; if p ∣ f then p ∣ e (as a ∣ e + rf), excluded; so
  pʲ ∣ m₂, r ≡ 1 (mod pʲ) and pʲ ∣ e + f. If 19 ∣ a: 19 ∣ f would give 19 ∣ e and 19² ∣ 5ef; so 19 ∤ f and
  19² ∤ a. Hence a = 19ˡa′ with a′ ∣ e + f, 5ef = 19ⁱM′ with M′ ∣ a + 1, i, l ∈ {0, 1}, and
  (i, l) ≠ (0, 0) because 5ef > e + f + 1. With u = (e+f)/a′, s = (a+1)/M′:
  **u·(5efs − 19ⁱ) = 19^{i+l}(e + f)**. Let e ≤ f (the equation is symmetric), P = 19ⁱ, R = 19^{i+l},
  D = 5efs − P. D ≤ 2Rf gives f(5es − 2R) ≤ P, so es ≤ 148; D divides 5es·R(e+f) − RD = R(5e²s + P).
  Enumerated: all (e, s) with es ≤ 148, all divisors D of R(5e²s + P), f = (D + P)/(5es), both orders
  of (e, f) (118 pairs), all a ∣ 19(e+f). Residues: 8, 9, 12, 14, 15, 17, 18.
- **B4** (a, e, w), S: n = 5ewf − a, a ∣ e + nf (equivalently a ∣ e + 5ewf²). 5ew ∣ m; a common prime of
  a and 5ew divides r, so it is not 19 (c ≠ 0) and not another prime (r ≡ 1 mod m₂): gcd(a, 5ew) = 1.
  The argument of 6a (it uses only gcd(a, 5ew) = 1 and that a ∣ e + 5ewf² for f = f₀, f₀ + c₀, f₀ + 2c₀
  with c₀ = m/(5ew); there gcd(a, f₀) = 1 follows, odd prime powers of a divide c₀, and the power of 2
  in a divides 4c₀) gives a ∣ 4m/(5ew). So 19² ∤ a; an odd prime power pʲ ‖ a, p ≠ 19, divides m₂, so
  n ≡ 1 (mod pʲ), 5ewf ≡ 1 and 0 ≡ 5ew(e + nf) ≡ 5e²w + 1 (mod pʲ); for 2ʲ ‖ a the same holds modulo
  2^{j−2}. Hence **a ∣ 76·(1 + 5e²w)**, and as for B1 **5ew ∣ 19(a + 1)**. With N = 5ew,
  i₁ = 19(a+1)/N, b = 76(1 + eN)/a one gets as for A3 N ∣ 19(b + 76), i₂ = 19(b + 76)/N and
  **e·(5wi₁i₂ − 27436) = 1444i₁ + 19i₂**. Let D = 5wi₁i₂ − 27436 ≥ 1. (I) If wi₁ ≤ 3: D divides
  7220wi₁² + 521284 ≤ 586264, so i₂ ≤ 122740/(wi₁). (II) If wi₂ ≤ 288: D divides 95wi₂² + 39617584.
  (III) Otherwise (5wi₁ − 19)(5wi₂ − 1444) ≤ 27436(5w + 1) with positive factors, and w ≤ 5779.
  Enumerated: all (w, i₁, i₂) (271 triples (a, e, w)). Residues: 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18.

For B1 and B4 the set S is periodic with period P = 5ef·a resp. 5ew·a, and S contains a level-1 core
class with residue c if and only if 19 ∣ P and every n with n ≡ 1 modulo the 19-free part of P and
n ≡ c (mod 19) lies in S. (Write P = 19ᵏP₂ with 19 ∤ P₂. If (m, r) is such a class and n is such a
number, the congruences n′ ≡ n (mod P), n′ ≡ 1 (mod m₂), n′ ≡ c (mod 19) are compatible, because
gcd(P, m₂) divides P₂ and n ≡ 1 (mod P₂); then n′ ≡ r (mod m), so n′ ∈ S and n ∈ S. If k were 0, all
n ≡ 1 (mod P) would lie in S, against Statement 7. Conversely, if k ≥ 1 these n form one residue class
modulo 19·P₂, a level-1 core class.) This is the test the program applies to every candidate triple.

The union of the residues over the seven families is {3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18}. ∎

*Checks.* Both programs compare their parametrised lists with a direct search over small letters that
does not use the parametrisations (A1: e, f ≤ 60; A2: e, w, t ≤ 60; B3: f, w ≤ 120; A3: f, w ≤ 40,
a ≤ 3000; B1: e, f ≤ 30, a ≤ 6000; B4: e, w ≤ 40, a ≤ 20000): nothing is missing. A second, wider
direct search (`search/check13.py 19 FAMILY 80 50000`: both small letters ≤ 80, a ≤ 50000, the only
filter being a ≡ −1 modulo the 19-free part of 5uv, every candidate tested from the definition of the
family; for B3 without assuming a ∣ 1 + 5f²w) finds for B4, A3 and B3 exactly the 24, 32 and 12
letter triples of the parametrised lists, and for B1 exactly those of its 36 triples whose letters lie
in the range (all but the four with a letter 95). The result also agrees with the bounded search of
12c. The proof is not formalised in Lean.

*What it does not show.* Classes with 19² in the modulus and r ≡ 1 modulo the rest exist (12c), so the
statement does not exclude a covering tree for the four classes; it shows that such a tree needs at
least 19 leaves of that special kind, and that every search whose leaf moduli contain 19 only to the
first power must fail for these four classes (this explains the failures of Statement 10 and of the
databases of Statement 11 without 19²). The same method (the bold equations with 19 replaced by 19ᵏ in
the appropriate places) gives the complete finite list of core classes of each level k; to prove that
no tree exists one needs, in addition, a bound for their number that is summable against 19⁻ᵏ. That is
open.

**13b. The same for other primes q — proved, computer-assisted.** Nothing in the proof of Statement 13
is special to 19: for an odd prime q ≠ 5 the same necessary conditions hold with 19 replaced by q (the
bold equations become f(5wjj′ − q²) = q(j + j′) for B3, f(5wii′ − q³) = q²i + qi′ for A3,
u(5efs − qⁱ) = q^{i+l}(e + f) for B1, a ∣ 4q(1 + 5e²w), 5ew ∣ q(a + 1) and
e(5wi₁i₂ − 4q³) = 4q²i₁ + qi₂ for B4), and the bounds are derived in the same way: A1: min(e, f) ≤ 3q/5,
max ≤ q·min + (q² + q)/5; A2: min(e, t)·w ≤ (2q + 1)/5, max(e, t) ≤ q·min + (q + 1)/5; B3: wj ≤ (q² + 2q)/5
and j′ ≤ q²/(5wj − 2q) or, if 5wj ≤ 2q, 5wjj′ ≤ q(5wj² + q²) + q²; A3 and B4: the three cases
(I) 5wi ≤ q, (II) 5wi′ ≤ q² resp. 4q², (III) product of the two positive factors ≤ q³(5w + 1) resp.
4q³(5w + 1); B1: es ≤ (2q² + q)/5. `search/level1q.py q` runs through them (for q = 19 it reproduces
Statement 13). Result: the residues c ∈ {2, …, q − 1} for which **no** level-1 q-core class exists
(r mod m in one family, q ‖ m, r ≡ 1 mod m/q, r ≡ c mod q):

| q | residues c without a level-1 q-core class |
|---|---|
| 3, 7, 13, 17, 23 | none |
| 11 | 3, 4, 5, 9, 10 |
| 19 | 2, 7, 10, 11 |
| 29 | 2, 5, 6, 8, 11, 15, 18, 21 |
| 31 | 2, 3, 5, 7, 9, 10, 14, 16, 20, 21, 25, 28, 30 |
| 37 | 2, 3, 5, 8, 9, 14, 15, 19, 25, 33 |
| 41 | 2, 4, 5, 6, 7, 8, 10, 13, 19, 21, 31, 33, 36, 37, 40 |
| 43 | 10, 13 |
| 47 | 5, 19, 25, 32 |
| 53 | 2, 3, 7, 11, 14, 15, 18, 19, 23, 27, 28, 29, 30, 36, 38, 46 |
| 59 | 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 22, 25, 26, 30, 33, 34, 37, 51 |

(Every one of these sets is closed under c ↦ c⁻¹ mod q. This was an observation in session 5; it is
proved for every prime q and every level in Statement 15.)

*Consequence (proved, by the argument of the corollary above).* Let q be a prime not dividing 278460 and
c a residue of the table. Then the class n ≡ 1 (mod 278460), n ≡ c (mod q) is not contained in a finite
union of leaf classes whose moduli are not divisible by q²; in particular it is not contained in the
set of a single family. So if 11 is put into L, at least 6 of the 10 classes prime to 11 above
1 mod 278460 (c = 1, 3, 4, 5, 9, 10) cannot be proved by one family each, nor by any tree without 11² in
a leaf modulus; with 29 at least 9 of 28, with 31 at least 14 of 30, with 37 at least 11 of 36, with 41
at least 16 of 40, with 43 at least 3 of 42. For 11 and 19 these are exactly the numbers found by the
bounded searches of Statement 9 (6 of 10 and 5 of 18); for 29 and 43 the searches found more (10 of 28,
9 of 42), because a level-1 core class may need further primes or prime powers in its modulus that do
not divide 278460·q (as for q = 23, next sentence). For q = 23 every
residue has a level-1 core class, but the complete list (`level1q.py 23 -v`) contains exactly one
letter triple with residue 4, B4 (a,e,w) = (1449, 58, 1), class 164431 mod 420210 = 2·3²·5·7·23·29, and
exactly one with residue 6, B4 (1449, 5, 1), class 20476 mod 36225 = 3²·5²·7·23. They need n ≡ 1 mod 29
resp. mod 25, and neither 29 nor 25 divides 278460·23: this proves that the classes n ≡ 1 (mod 278460),
n ≡ 4 or 6 (mod 23) are not contained in the set of one family, and that every cover of them by leaf
classes uses a leaf whose modulus is divisible by 29 resp. 25 or by 23² (Statement 10 used 25).

*Consistency checks.* For q = 7, 13, 17 the table must be empty, because every n ≢ 1 (mod 278460) lies in
one of the 44 classes with modulus dividing 278460 (Statement 5), and 7², 13², 17² ∤ 278460; it is.
For q = 11 the independent direct search (`search/check13.py 11 FAMILY 60 20000`, families B1, B4, A3,
B3) finds exactly the letter triples of `level1q.py 11 -v` (8, 6, 10 and 6 triples; residues 2, 6, 7, 8
only). The general bounds are the ones listed above; their derivations are those of Statement 13 with
q in place of 19 and are not repeated here.

*Observation (not proved).* In the lists the inversion is visible on the letters: for B4 and q = 19 the
triples come in pairs (a, e, w) ↔ (a, e′, w) with 5wee′ = a + 1 and inverse residues, e.g.
(19, 1, 2) ↔ (19, 2, 2) (c = 3 ↔ 13), (209, 1, 2) ↔ (209, 21, 2), (779, 39, 2) ↔ (779, 2, 2); e′ is the
value of the letter f at n = 1. By 13a the letters at n = 1 satisfy 5efwt = e + f + t, which is symmetric
in e, f, t; I expect that permuting these letters is an involution on core classes that inverts the
residue, as in Statement 4b, but I did not prove it. (Session 7: proved, with the explicit rules for
all families, in Statement 15; the pairs above are its row "B4, q ∣ a".)

**13a. Why core classes are rare: they are solutions of 5 = 1/x + 1/y + 1/z in T-integers — proved.**
Let T be a finite set of primes and ℤ[1/T] the ring of rationals whose denominators have only prime
factors in T.

*Statement.* Let r mod m be a T-core class of a family of Statement 4 (r ≡ 1 modulo the T-free part m₂
of m). Put n = 1 in the formulas of the family. Then the four letters e, f, w, t are positive elements
of ℤ[1/T] (the fixed ones are positive integers), they satisfy 5efwt = e + f + t, and

  5 = 1/(efw) + 1/(fwt) + 1/(ewt)

is a representation of 5 as a sum of three reciprocals of positive elements of ℤ[1/T]. For T = ∅ there is
none (5 > 3): this is Statement 7.

*Proof.* The letters are polynomials g ∈ ℚ[X] in n that take integer values at all n ≥ 1 of the class,
hence (a polynomial that is an integer at infinitely many terms of an arithmetic progression y ↦ r + my
is an integer-valued polynomial in y) h(y) := g(r + my) is integer-valued on ℤ, so it is an integer
combination of binomial coefficients C(y, i). Let p ∉ T. Then y₀ := (1 − r)/m is p-integral, because the
power of p in m divides m₂ and m₂ ∣ r − 1. For a p-integral rational y₀ every C(y₀, i) is p-integral
(y₀ is a p-adic limit of integers and C(·, i) is continuous). So g(1) = h(y₀) is p-integral for every
p ∉ T, i.e. g(1) ∈ ℤ[1/T]. The identities 5efwt = nt + e + f and 5efwt = n(t + f) + e are polynomial
identities in n and both become 5efwt = e + f + t at n = 1; dividing by efwt gives the representation.
Positivity: the formulas of Statement 4 are positive for every real n ≥ 1. ∎

(The step "integer at all n ≥ 1 of the class ⇒ h integer-valued on ℤ" : h is an integer at all integers
y ≥ y₁; the finite differences show that it is an integer combination of the C(y − y₁, i), hence
integer-valued everywhere.)

*Examples (T = {19}, level k, Q = 19ᵏ; computed from the conditions in 12b).*
A1: with i = Q(a+1)/(5ef) one gets 5·e·f·t·i = Q(e + f + t), i.e. 5/Q = 1/(fti) + 1/(eti) + 1/(efi).
A2: with g = (e+t)/m₂ one gets 5ewtg = Q(e + t) + g, i.e. 5/Q = 1/(wtg) + 1/(ewg) + 1/(Qewt).
B3: f(5wjj′ − Q²) = Q(j + j′), i.e. 5/Q = 1/(wjj′) + 1/(Qfwj′) + 1/(Qfwj).
So for these three families every core class of level k yields a representation of 5/19ᵏ as a sum of
three unit fractions (different letter triples give different solutions of the displayed equations),
and the 19-adic residue of the class is read off from it (A1: ν ≡ 1 − 5efi/Q; A2: ν ≡ −e/t;
B3: ν ≡ 1 − 5fwj/Q modulo Q).

*Data (`search/reps.py 19 4`, exact enumeration).* The number of representations
5/19ᵏ = 1/X + 1/Y + 1/Z with X ≤ Y ≤ Z is 13, 58, 367, 852 for k = 1, 2, 3, 4, while the number of
residues mod 19ᵏ prime to 19 is 18, 342, 6498, 123462.

*What this suggests (not proved).* A fibre c + 19ℤ₁₉ is covered only if for every k-digit 19-adic
residue there is such a representation attached to it at some level ≤ k. The number of representations
of 5/N as a sum of three unit fractions is small compared with N (I remember, without having checked
the source, a bound N^{2/3+ε} of Browning and Elsholtz), so at level k far fewer than 19ᵏ residues are
reached by A1, A2, B3; for A3, B1, B4 the analogous equations (Statement 13) are different and I have
no such bound. Making this into a proof that the four classes have no covering tree needs explicit
constants and an exact enumeration of the first levels; it was not done.

## 14. One explicit point per class: what a proof of "no finite cover" would need — partly proved (new in session 6)

Session 6 proved no new class (still 85 theorems; the Lean project was re-built from a clean copy and
re-checked, see the end of this section). It looked for a proof that the four classes at 19 have no
finite cover at all. The measure argument of 13a needs counting bounds I cannot prove. A second
route is to exhibit **one** point that no family class contains; by 12a that is enough. This section
proves the part of it that is elementary and says exactly where it stops.

**Correction (session 7, see 15a).** For c = 7 the hope of this section is false: the point P_7 lies
in the class of B4 (a, e, w) = (107939, 42, 2) (all n ≡ 1 mod 125580, n ≡ 7 mod 361). The proved
statements 14b, 14b′, 14c below are correct; the sentences "no class contains P_2, P_7, P_10, P_11" in
14d and at the end of 14e are statements about a database in which the letter a was bounded, and for
P_7 the general claim is refuted. For P_2, P_10, P_11 it is still open.

**Notation.** q is a prime ≠ 5, x an integer with 2 ≤ x ≤ q − 1, and P_x is the point that is x at q
(its residue modulo q^k is x for all k) and 1 at every other prime. For q = 19, x = c ∈ {2, 7, 10, 11}
and n₀ ∈ {83259541, 12809161, 19213741, 102473281} with n₀ ≡ c (mod 19), P_c is a point of the class
n₀ mod L (n₀ ≡ 1 modulo 278460·23).

**14a (proved; it is 12a for one point).** If P_c lies in no family class, then the class n₀ mod L is
not contained in any finite union of leaf classes. (P_c is not in a class 0 mod p; apply 12a, 1 ⇒ 2.)
So "no covering tree exists for n₀" would follow from: *no family class contains P_c.*

A class r mod m contains P_x iff r ≡ x modulo the q-part Q = q^k of m and r ≡ 1 modulo m₂ = m/Q; by
Statement 7, k ≥ 1 for a family class.

**14b (proved). A1 classes through P_x have bounded level.** Let e, f, t be positive integers with
t ∣ e + f, a = (e+f)/t, and suppose the A1 class −a mod 5ef contains P_x; write 5ef = Q·m₂ with
Q = q^k, q ∤ m₂ (so m₂ ∣ a + 1 and Q ∣ a + x). Then k ≥ 1, and there is j ≥ 0 with q^j ∣ gcd(e, f, t)
such that (e, f, t)/q^j are again A1 letters with the same a whose class contains P_x, of level
k − 2j ≥ 1, and

  q^{k−2j} ≤ 2x² + 3x.

*Proof.* k ≥ 1: otherwise 5ef ∣ a + 1 ≤ e + f + 1 ≤ 2ef + 1 < 5ef. The conditions are symmetric in e, f;
let e ≤ f. Put i = (a+1)/m₂ and g = (a+x)/Q, positive integers; q ∤ i because a + 1 ≡ 1 − x ≢ 0 (mod q),
and q ∤ a because a ≡ −x (mod q). Then 5ief = Q(a+1), and

 (1) ie ≤ 3Q/5, because 5ief = Q(a+1) ≤ Q(e + f + 1) ≤ 3Qf;

 (2) with f = at − e: a·D = 5ie² + Q, where D := 5iet − Q; so D ≥ 1;

 (3) reducing (2) modulo Q (a ≡ −x, D ≡ 5iet): 5ie(e + xt) ≡ 0, so Q ∣ e(e + xt) (q ∤ 5i).

Let q^α ‖ e, q^β ‖ f, α + β = k.

*Case α ≥ 1, β = 0.* Then Q ∣ e, so e ≥ Q, against (1).

*Case α ≥ 1, β ≥ 1.* Then q ∣ e + f = at and q ∤ a, so q ∣ t. The triple (e/q, f/q, t/q) has the same a,
5(e/q)(f/q) = (Q/q²)·m₂, m₂ ∣ a + 1 and Q/q² ∣ a + x: it is an A1 triple whose class contains P_x, of
level k − 2 (hence k − 2 ≥ 1 by the first line). Replace the triple by it and repeat; the level
decreases, so after finitely many steps the remaining case holds.

*Case α = 0.* By (3), Q ∣ e + xt, so xt ≥ Q − e ≥ 2Q/5 by (1). Also a = Qg − x ≥ Q − x > 0.
If 2ie ≤ x: then e ≤ x/2 and 5ie² ≤ 5x²/4. If g = D = 1, (2) reads Q − x = 5ie² + Q, impossible; otherwise
aD ≥ 2Q − 2x, and (2) gives 2Q − 2x ≤ 5x²/4 + Q, so Q ≤ 5x²/4 + 2x.
If 2ie ≥ x + 1: D + Q = 5iet ≥ 5ie·2Q/(5x), so D ≥ Q(2ie − x)/x; and by (2) and (1)
D ≤ (5ie² + Q)/(Q − x) ≤ Q(3e + 1)/(Q − x). Hence (2ie − x)(Q − x) ≤ x(3e + 1) ≤ 4ex. As
2ie − x ≥ 2ie/(x+1), this gives Q − x ≤ 2x(x+1)/i ≤ 2x(x+1), so Q ≤ 2x² + 3x. ∎

**Corollary (proved, with Statement 13).** For q = 19 and 2 ≤ x ≤ 12 (then 2x² + 3x < 361) the reduced
triple has level 1, so its class is a level-1 core class with residue x; by Statement 13 the residues
of A1 are 9, 14, 15, 17, 18. Hence **for x ∈ {2, …, 12}, x ≠ 9, no A1 class contains P_x** — in
particular none contains P_2, P_7, P_10, P_11. (For x = 2 no appeal to Statement 13 is needed: the
bound is 14 < 19.)

**14b′ (proved, computer-assisted). B2 classes through P_x, q = 19.** Let (e, f, t) be B2 letters whose
class contains P_x, 2 ≤ x ≤ 18. Then, after dividing e, f, t by a common power of 19, the class has
level 1; such classes exist exactly for x ∈ {9, 14, 15, 17, 18}. In particular **no B2 class contains
P_2, P_7, P_10 or P_11.**

*Proof.* By 12b, e ∣ f + t and the class is −s⁻¹ mod 5ft with s = (f+t)/e. Write (E, F, T) = (f, t, e),
a = s = (E+F)/T, 5EF = Q·m₂ (Q = 19^k, 19 ∤ m₂). The class contains P_x iff m₂ ∣ a + 1 and Q ∣ xa + 1.
As in 14b: k ≥ 1; let E ≤ F, i = (a+1)/m₂, g = (xa+1)/Q; 19 ∤ i (a + 1 ≡ 1 − 1/x ≢ 0) and 19 ∤ a;

 (1) iE ≤ 3Q/5; (2) a·D = 5iE² + Q with D := 5iET − Q ≥ 1;

 (3) multiplying (2) by x and reducing modulo Q (xa ≡ −1): −5iET ≡ 5ixE², so Q ∣ E(T + xE).

The cases "19 ∣ E, 19 ∤ F" (impossible by (1)) and "19 ∣ E, 19 ∣ F" (then 19 ∣ T; divide the triple by 19,
level k − 2 ≥ 1) are as in 14b. Remaining case 19 ∤ E: T + xE = Qh with h ≥ 1. Then

 (4) g·D = 5iEh + x − 1 exactly, because QgD = x·aD + D = x(5iE² + Q) + 5iET − Q = 5iE(xE + T) + (x−1)Q.

Put Y = 5iEh. From (4), D ≤ Y + x − 1; with D = 5iE(Qh − xE) − Q = Q(Y − 1) − 5ixE² this reads
(Q − 1)(Y − 1) ≤ x(5iE² + 1) ≤ 6xiE², and Y − 1 ≥ 4iEh, so h(Q − 1) ≤ 1.5·xE. With (1):
2h(Q−1)/(3x) ≤ E ≤ 3Q/(5i), hence **ih ≤ 0.9x·Q/(Q−1) ≤ 0.95x** (so i, h ≤ 17). Again from D ≤ Y + x − 1:
5iE(T − h) ≤ Q + x − 1, so T − h ≤ 3x(Q + x − 1)/(10ih(Q − 1)) ≤ 0.6x (as x ≤ Q − 1): **T ≤ h + 0.6x ≤ 27**.
Finally, with E = (Qh − T)/x: xD = QA − B and x(Y + x − 1) = QC − B′, where A = 5iTh − x, B = 5iT²,
C = 5ih², B′ = 5ihT − x² + x; so (4) is g(QA − B) = QC − B′, i.e. Q(gA − C) = gB − B′. If gA = C, then
gB = B′; but gA = C means 5ih(gT − h) = gx > 0 and gB = B′ means 5iT(gT − h) = −x(x − 1) < 0:
contradiction. So gA ≠ C and Q ≤ gB + |B′|. As D ≥ 1 and B > 0, A ≥ 1; if Q ≥ 2B then QA − B ≥ QA/2 and
g ≤ 2C + |B′|. Hence Q ≤ max(2B, (2C + |B′|)·B + |B′|) ≤ (2·1445 + 2295)·61965 + 2295 < 3.3·10⁸ < 19⁷.
So k ≤ 6, i, h ≤ 17, T ≤ 27, E = (Qh − T)/x, D ∣ 5iE² + Q, a = (5iE² + Q)/D, F = aT − E.
`python3 search/check14b.py 19 1500 8 40` runs through all Q = 19^k with k ≤ 8 and all i, h, T ≤ 40 (a
superset), and tests each resulting triple from the definition: the only triples (E, F, T) are
(2, 57, 1) for x = 9; (1, 19, 5), (4, 95, 1) for x = 14; (1, 95, 4), (5, 19, 1) for x = 15; (1, 57, 2) for
x = 17; (1, 38, 1), (2, 76, 2) for x = 18, all with Q = 19. (The program also finds exactly these in a
brute-force search over all E ≤ F ≤ 1500.) ∎

**14c (proved). B1 classes through P_x.** Let (a, e, f) be B1 letters, S their set of n (n ≡ −a mod 5ef,
a ∣ e + nf), and r mod m a class contained in S that contains P_x. If q ∣ ef, then (e, f, (e+f)/a) are A1
letters whose class contains P_x. So for q = 19 and x ∈ {2, …, 12}, x ≠ 9, a B1 class through P_x has
19 ∤ ef (and then 19 ∣ a, since otherwise r ≡ 1 mod 5ef·a would be a class in S containing 1).

*Proof.* From n, n + m ∈ S: 5ef ∣ m and a ∣ mf. Let Q be the q-part of 5ef and M′ its q-free part; then
r ≡ −a (mod 5ef), r ≡ x modulo the q-part of m and r ≡ 1 modulo the q-free part m₂ of m give
Q ∣ a + x and M′ ∣ a + 1. As Q > 1 and q ∤ x: q ∤ a. A prime p ≠ q dividing a, e and f would divide r and
m₂, impossible as r ≡ 1 (mod m₂). Let pʲ ‖ a (then p ≠ q). pʲ ∣ mf; if p ∣ f then p ∣ e (as a ∣ e + rf),
excluded; so pʲ ∣ m₂, r ≡ 1 (mod pʲ), and a ∣ e + rf gives pʲ ∣ e + f. Hence a ∣ e + f, and the A1 class of
(e, f, (e+f)/a) is −a mod 5ef = Q·M′ with Q ∣ a + x, M′ ∣ a + 1: it contains P_x. ∎

*Check (`python3 search/check14.py 19 3000`, also run for q = 7 and 11 with bound 2000).* Among all A1
triples with e ≤ f ≤ 3000 those whose class contains some P_x exist exactly for x = 9, 14, 15, 17, 18
(q = 19), all of level 1, and Q is at most 0.11·(2x² + 3x) in every case (0.26 for q = 7).

**14d (computation, not a proof).** In the database of 12c (`search/tmp/core_19_100000.pkl`: the
19-core classes found with small letters up to 100000 and k ≤ 5) no class of any family contains P_2,
P_7, P_10 or P_11 (`python3 search/intpoint.py search/tmp/core_19_100000.pkl`). More generally, of
the 361 positive integers x < 19³ in each of the four fibres, 241 to 263 are in no class of the
database.

**14e. Where it stops (analysis; nothing here is a proof of non-existence).** For A1 the two
congruences modulo Q — a ≡ −x, which forces a ≥ Q − x, and Q ∣ e + xt — together with a ≤ e + f
overdetermine the sizes. In the other families I found no such squeeze:

- A2 (e, w, t), m = 5ewt − 1: the class contains P_x iff the q-part of m divides e + xt and the rest
  divides e + t; in particular m ∣ (e + t)(e + xt). The equation (e + t)(e + xt) = G·(5ewt − 1) is, for
  fixed (w, G), a conic in (e, t), and it can have infinitely many integer points. Example x = 2,
  w = 2, G = 1: e² − 7et + 2t² + 1 = 0 with the solutions (e, t) = (3, 10), (67, 10), … (e ↦ 7t − e is
  an automorphism). For (3, 10): m = 299 = 13·23 = (e + t)(e + 2t), and the class 10n ≡ −3 (mod 299) is
  n ≡ 1 (mod 13), n ≡ 2 (mod 23): a 23-core class through the point "2 at 23". For (67, 10):
  m = 6699 = 77·87. Whether such a class goes through P_2 for q = 19 is the question whether the factor
  gcd(m, e + 2t) is a power of 19 somewhere along such an orbit: an exponential Diophantine condition,
  for each of infinitely many pairs (w, G). No size argument decides it. Numerically
  (`python3 search/explore_a2.py 140`: all e, w, t ≤ 140, any integer Q > 18 in place of 19^k) the
  largest Q grows with the range for every x (x = 2: Q = 23, then 87; x = 8: 209, then 1011), and the
  only Q that are powers of 19 are Q = 19 for x ∈ {8, 9, 12, 14, 15, 17, 18}, the level-1 residues of
  A2 in Statement 13.
- B1 with q ∤ ef (the case left by 14c): with a = qˡa′, a + 1 = 5efs, e + f = a′u, e + xf = qˡh one gets
  uh·(5efs − 1) = (e + f)(e + xf): the same shape as A2.
- B3 (a, f, w) with Q ∣ f, f = Qy: the condition is that 1 + 5wy²Q² has a divisor a with
  a ≡ −1 (mod 5wy) and a ≡ −x (mod Q). In the notation of Statement 13 (a = jN − 1, a′ = j′N − 1,
  D = 5wjj′ − Q², here N = 5wy, Dy = j + j′) and with z = (j + xj′)/Q this is the conic
  Q²(5wz² + (x−1)²) − 5w(x+1)yz·QD + 5wxy²D² + (x−1)²D = 0 in (Q, D), whose quadratic part has
  discriminant 5wy²(x−1)²(5wz² − 4x): again a Pell-type curve for each (w, y, z). That no bound of
  the kind of 14b can hold here is seen numerically (`python3 search/explore_b3.py 15`, which allows
  any integer Q ≥ 2 in place of 19^k and verifies each solution from the definition): the largest Q
  grows with the range of the small parameters, e.g. for x = 2 from Q = 17 (w, y, z ≤ 8) to Q = 293
  (w, y, z ≤ 15): w = 1, f = 2930 = 293·10, a = 2049 divides 1 + 5f²w = 42924501 = 2049·20949,
  a + 1 = 2050 ≡ 0 (mod 50), a + 2 = 7·293; this B3 class −2049 mod 14650 goes through the point
  "2 at 293, 1 elsewhere". So for B3 the level cannot be bounded in terms of x by inequalities that
  ignore that Q is a power of 19.
- B2 is the inverse of A1 (12b): there a ≡ −1/x (mod Q) only gives a ≥ (Q − 1)/x and the short argument
  of 14b does not close, but the exact identity (4) of 14b′ does the job (with a computation).
- A3, B4: not analysed (for A3 with 19 ∣ fw I expect the same three conditions as for B3:
  Q ∣ a + x, m₂ ∣ a + 1, a ∣ 1 + 5f²w; not checked carefully).

So the statement "no family class contains P_c" (c = 2, 7, 10, 11) is proved for A1, for B2 and for
the B1 classes with 19 ∣ ef; **for c = 7 it is false** (a B4 class with 19² ∣ a contains P_7, see the
correction at the top and 15a); for c = 2, 10, 11 and the families A2, A3, B1 with 19 ∤ ef, B3, B4 it
is **open**; it would need, for each family, a bound on the level as in 14b or the solution of
exponential equations of the kind above. **It therefore remains unproved that the four classes at 19
have no finite cover by family classes** (and equally unproved that they have one).

*Re-check of the Lean project (session 6).* `python3 search/simscore.py` copies `lean/` without the
build directory, puts `Solvable.lean`, `lakefile.toml`, `lean-toolchain` back from the given commit
(all three were unchanged), runs `lake build` from clean (exit 0, 11 s, no warning), and for each of the
85 theorems `mod_M_r` checks with an `example` that it proves exactly
`∀ n, 2 ≤ n → n % M = r → Solvable n` and prints its axioms: all 85 depend exactly on `propext`,
`Classical.choice`, `Quot.sound`.

## 15. Inversion: the residues reached by q-core classes are closed under ρ ↦ ρ⁻¹ — proved (new in session 7)

Session 7 proved no new class (still 85 theorems, L unchanged, `lean/` untouched). It did three things:
(1) it re-read Statements 4a, 12a, 12b, 13 (A1, A2, B3, A3, B4 and the periodicity test) and 14b, 14b′,
14c as a referee, re-deriving every identity and bound by hand: no error found; (2) it re-verified the
Lean project (`search/simscore.py`: clean build, 85 theorems, exact statements, axioms `propext`,
`Classical.choice`, `Quot.sound` only) and recomputed the headline from the theorem names alone with a
new independent script (`search/headline7.py`: 8 uncovered residues mod L, the ones of Statement 6;
shares 121687012/121687020 and 21897208/21897216); (3) it proved the symmetry that Statements 4b and
13b had only observed. This is the present statement.

**Definition.** Let q be a prime (q = 2 and q = 5 are allowed) and k ≥ 1. C_k(q) is the set of residues
ρ mod q^k with q ∤ ρ for which there are a family of Statement 4 (fixed letters positive integers; S its
set of n) and an integer m₂ ≥ 1 prime to q such that every n ≥ 1 with n ≡ ρ (mod q^k) and n ≡ 1 (mod m₂)
lies in S. These are exactly the residues r mod q^k of the q-core classes r mod q^k·m₂ of 12b. The
residues of the level-1 core classes of Statements 13 and 13b are the set C_1(q). By 12b, the point
that is ν at q (ν a q-adic unit) and 1 at every other prime lies in a family class if and only if
ν mod q^k ∈ C_k(q) for some k.

**Statement.** For every prime q and every k ≥ 1 the set C_k(q) is closed under ρ ↦ ρ⁻¹ (mod q^k).
More precisely: if the set S of the family in the left column contains all n ≡ ρ (mod q^k),
n ≡ 1 (mod m₂), then the set S′ of the family in the right column contains all n′ ≡ ρ⁻¹ (mod q^k),
n′ ≡ 1 (mod m₂′), for a suitable m₂′ prime to q.

| family | case (and what it implies) | image |
|---|---|---|
| A1 (e, f, t), a = (e+f)/t | (gcd(a, 5ef) = 1) | B2 (t, e, f) |
| B2 (e, f, t) | (e ∣ f + t) | A1 (f, t, e) |
| A2 (e, w, t) | | A2 (t, w, e) |
| B3 (a, f, w) | (a ∣ 1 + 5f²w) | B3 (a′, f, w), a·a′ = 1 + 5f²w |
| A3 (a, f, w) | q ∤ a (then a ∣ 1 + 5f²w) | B3 (a′, f, w), a·a′ = 1 + 5f²w |
| A3 (a, f, w) | q ∣ a (then q ∤ 5fw, 5fw ∣ a + 1) | A3 (a, f′, w), 5wff′ = a + 1 |
| B4 (a, e, w) | q ∤ a (then a ∣ 1 + 5e²w) | B3 (a′, e, w), a·a′ = 1 + 5e²w |
| B4 (a, e, w) | q ∣ a (then q ∤ 5ew, 5ew ∣ a + 1) | B4 (a, e′, w), 5wee′ = a + 1 |
| B1 (a, e, f) | q ∤ a (then a ∣ e + f) | B2 ((e+f)/a, e, f) |
| B1 (a, e, f) | q ∣ a (then q ∤ 5ef, 5ef ∣ a + 1) | B1 (a, f, e) |

*Proof.* Each set S is periodic: n ∈ S ⇔ n + P ∈ S, with the period P = 5ef (A1), 5ewt − 1 (A2),
5eft (B2), 5afw (A3, B3), 5aef (B1), 5aew (B4). (For B3: n ↦ n + 5afw changes e by a and e + nf by a
multiple of a; for B4: it changes f by a and e + nf by a multiple of a; the others are clear from
Statement 4.) Write P = q^K·P₂ with q ∤ P₂.

*(P0) Normalisation.* Suppose S contains all n ≥ 1 with n ≡ ρ (mod q^k), n ≡ 1 (mod m₂). Put
k₀ = min(k, K). Then S contains every n ≥ 1 with n ≡ ρ (mod q^{k₀}) and n ≡ 1 (mod P₂); I call these
"the n of (∗)". Indeed, for such n the congruences n″ ≡ n (mod P), n″ ≡ ρ (mod q^k), n″ ≡ 1 (mod m₂)
are compatible (at q because n ≡ ρ mod q^{k₀}; away from q because n ≡ 1 mod gcd(P₂, m₂)), n″ ∈ S by
hypothesis, and n ∈ S by periodicity. Moreover K ≥ 1: for K = 0 all n ≡ 1 (mod P) would lie in S,
against Statement 7. *(P1)* Every n of (∗) is prime to P (a unit at q, ≡ 1 mod P₂). Conversely, to
prove ρ⁻¹ ∈ C_k(q) it is enough to show that S′ contains all n′ ≡ ρ⁻¹ (mod q^j), n′ ≡ 1 (mod m₂′) for
some j ≤ k. If all n of (∗) lie in one residue class modulo q^K, then k₀ = K (for k₀ < K the n of (∗)
take several values mod q^K).

*A1.* All n of (∗) are ≡ −a (mod 5ef), 5ef = q^K·M′. So k₀ = K, M′ ∣ a + 1, ρ ≡ −a (mod q^K), and
gcd(a, 5ef) = 1 by (P1). By 4b.2 the set of B2 (t, e, f) is the class −a⁻¹ mod 5ef, which is
≡ 1 (mod M′) and ≡ ρ⁻¹ (mod q^K).

*B2.* Here P = 5eft. Let pⁱ ‖ e and n of (∗). Then pⁱ ∣ n(t+f) + e gives pⁱ ∣ n(t+f), and p ∤ n by (P1),
so pⁱ ∣ t + f. Hence e ∣ f + t; with s = (f+t)/e the condition of B2 is 5ft ∣ ns + 1, so S is the class
−s⁻¹ mod 5ft (and gcd(s, 5ft) = 1). Now use the period 5ft = q^K·M′: k₀ = K, −s⁻¹ ≡ 1 (mod M′) and
≡ ρ (mod q^K). The set of A1 (f, t, e) is the class −s mod 5ft: ≡ 1 (mod M′), ≡ ρ⁻¹ (mod q^K).

*A2.* S is the class r₀ ≡ −e·t⁻¹ mod m, m = 5ewt − 1 = q^K·m′; so k₀ = K, r₀ ≡ 1 (mod m′),
r₀ ≡ ρ (mod q^K). By 4b.1 the set of A2 (t, w, e) is the class r₀⁻¹ mod m.

*B3.* Let g = gcd(a, 1 + 5f²w), a₁ = a/g. By Statement 4, n ∈ S iff n ≡ −a (mod 5fw) and
a ∣ e(1 + 5f²w), e = (n+a)/(5fw), i.e. iff a₁ ∣ e, i.e. iff n ≡ −a (mod 5fw·a₁). For n of (∗) this gives
a₁ ∣ n, and a₁ ∣ P, so a₁ = 1 by (P1): a ∣ 1 + 5f²w and S is the class −a mod 5fw. Now use the period
5fw = q^K·M′ (apply (P0) again with it): k₀ = K, −a ≡ 1 (mod M′), −a ≡ ρ (mod q^K). With a′ = (1 + 5f²w)/a we have a·a′ ≡ 1 (mod 5fw), and the set of
B3 (a′, f, w) is the class −a′ ≡ (−a)⁻¹ mod 5fw.

*A3.* S is the class r₀ = −a − 5f²w mod P = 5afw; so k₀ = K, r₀ ≡ 1 (mod P₂), r₀ ≡ ρ (mod q^K).
(i) q ∤ a. Then a ∣ P₂, so a ∣ r₀ − 1, i.e. a ∣ 1 + 5f²w. Also q^K ‖ 5fw; with 5fw = q^K·M′: M′ ∣ P₂ and
r₀ ≡ −a (mod 5fw), so −a ≡ 1 (mod M′) and −a ≡ ρ (mod q^K). Now the set of B3 (a′, f, w) with
a·a′ = 1 + 5f²w is the class −a′ ≡ (−a)⁻¹ mod 5fw, as above. (So S is the sub-class n ≡ 1 mod a of the
B3 class of the same letters.)
(ii) q ∣ a. Then q ∤ 5fw (otherwise q ∣ r₀, but r₀ ≡ ρ mod q). So a = q^K·a₁ with q ∤ a₁, and
5fw·a₁ = P₂: r₀ ≡ 1 gives 5fw ∣ a + 1 and a₁ ∣ 1 + 5f²w; and ρ ≡ −5f²w (mod q^K). Put
f′ = (a+1)/(5fw), a positive integer. From 5wff′ = a + 1 ≡ 1 (mod a):
(5f²w)(5f′²w) = (5wff′)² ≡ 1 (mod a). The set S′ of A3 (a, f′, w) is the class r₀′ = −a − 5f′²w mod
5af′w = q^K·(5f′w·a₁) (q ∤ 5f′w because 5f′w ∣ a + 1). Modulo 5f′w: r₀′ ≡ −a ≡ 1. Modulo a₁:
r₀′ ≡ −5f′²w ≡ (−5f²w)⁻¹ ≡ 1. Modulo q^K: r₀′ ≡ −5f′²w ≡ (−5f²w)⁻¹ ≡ ρ⁻¹. As 5f′w and a₁ are coprime,
r₀′ ≡ 1 (mod 5f′w·a₁).

*B4.* S: n ≡ −a (mod 5ew), f = (n+a)/(5ew), a ∣ e + nf; P = 5aew. A common prime of a and 5ew would
divide every n of (∗) and P, against (P1): gcd(a, 5ew) = 1. Hence, for n ≡ −a (mod 5ew),
a ∣ e + nf ⇔ a ∣ 5ew(e + nf) = 5e²w + n(n + a) ⇔ n² ≡ −5e²w (mod a):

  S = {n ≡ −a (mod 5ew), n² ≡ −5e²w (mod a)}.  (∗∗)

(i) q ∤ a. Then a ∣ P₂, n ≡ 1 (mod a) for the n of (∗), so a ∣ 1 + 5e²w. With 5ew = q^K·M′: all n of (∗)
are ≡ −a (mod 5ew), so k₀ = K, −a ≡ 1 (mod M′), −a ≡ ρ (mod q^K). The set of B3 (a′, e, w),
a·a′ = 1 + 5e²w, is the class (−a)⁻¹ mod 5ew.
(ii) q ∣ a. Then q ∤ 5ew, a = q^K·a₁, 5ew ∣ P₂, so 5ew ∣ a + 1 and a₁ ∣ 1 + 5e²w; and every integer
x ≡ ρ (mod q^{k₀}) satisfies x² ≡ −5e²w (mod q^K) (x is congruent mod q^K to an n of (∗)). Put
e′ = (a+1)/(5ew). As before (5e²w)(5e′²w) = (5wee′)² ≡ 1 (mod a), and gcd(a, 5e′w) = 1 because
5e′w ∣ a + 1, so (∗∗) holds for S′ = set of B4 (a, e′, w) with e′ in place of e. Let
n′ ≡ 1 (mod 5e′w·a₁), n′ ≡ ρ⁻¹ (mod q^{k₀}). Then n′ ≡ 1 ≡ −a (mod 5e′w); modulo a₁:
−5e′²w ≡ (−5e²w)⁻¹ ≡ 1 ≡ n′²; modulo q^K: if x is an inverse of n′ mod q^K, then x ≡ ρ (mod q^{k₀}), so
x² ≡ −5e²w and n′² ≡ (−5e²w)⁻¹ ≡ −5e′²w. So n′ ∈ S′.

*B1.* S: n ≡ −a (mod 5ef), a ∣ e + nf; P = 5aef. If pʲ ‖ a with p ≠ q, the n of (∗) are ≡ 1 (mod pʲ), so
pʲ ∣ e + f.
(i) q ∤ a. Then a ∣ e + f; put t = (e+f)/a. All n of (∗) are ≡ −a (mod 5ef) = q^K·M′, so k₀ = K,
M′ ∣ a + 1, ρ ≡ −a (mod q^K), gcd(a, 5ef) = 1 by (P1). (So S lies in the A1 class of (e, f, t), as in
14c.) By 4b.2 the set of B2 (t, e, f) is the class −a⁻¹ mod 5ef.
(ii) q ∣ a. Then q ∤ 5ef (otherwise q divides the n of (∗), which are ≡ −a mod 5ef). So a = q^K·a₁,
5ef ∣ P₂, 5ef ∣ a + 1, a₁ ∣ e + f, and e + nf ≡ 0 (mod q^K) for the n of (∗): they are all
≡ −e·f⁻¹ (mod q^K), so k₀ = K and ρ ≡ −e/f. Let n′ ≡ 1 (mod 5ef·a₁), n′ ≡ −f/e ≡ ρ⁻¹ (mod q^K). Then
n′ ≡ −a (mod 5ef), f + n′e ≡ f + e ≡ 0 (mod a₁), f + n′e ≡ 0 (mod q^K): n′ lies in the set of
B1 (a, f, e). ∎

*Numerical test (`python3 search/test15.py q [bounds]`, run for q = 2, 3, 5, 7, 11, 13, 19, 23; under a
minute each).* For all
letter triples in a box the program finds the q-core residues ρ mod q^K of each family from the
definition (membership of n ≡ 1 mod P₂, n ≡ ρ mod q^K), forms the image by the table (asserting the
divisibilities claimed in the middle column), and tests from the definition that the image family
contains every n′ ≡ 1 (mod P₂′), n′ ≡ ρ⁻¹ (mod q^K). All cases pass (levels K up to 3 for q = 7, up to
5 for q = 3 and q = 5, up to 7 for q = 2; every row of the table occurs for q = 3, 7, 19). The line "closed … in this sample" that the program prints is about the bounded box only
(an image may have letters outside the box) and is not a test of the statement. A check on old data
(`python3 search/chk258.py`): in the database of 12c the level-2 residues mod 361 of the fibre 2,
{59, 97, 116, 135, 154, 230}, and of the fibre 10, {67, 124, 143, 238, 257, 333}, are exactly inverse to
each other, and so are those of the fibres 7, {140, 159, 254, 292, 311}, and 11, {49, 68, 277, 296, 334}.

**Corollaries (proved).**

1. *The observation of 13b:* for every prime q the set of residues c mod q that have no level-1 q-core
   class is closed under c ↦ c⁻¹; the same holds at every level k. For q = 19: {2, 10} and {7, 11} are
   the two inverse pairs. This also answers the question left in 4b: for *one* prime q the classes of
   A3, B1, B4 do have inverse partners, given by the table (the partner of a B1 or B4 class can lie in
   another family).
2. *The four classes at 19 come in two pairs.* The point (ν at 19, 1 elsewhere) lies in a family class
   iff the point (ν⁻¹ at 19, 1 elsewhere) does. So the 19-core points of the open class with
   n ≡ 2 (mod 19) are all covered iff those of the class with n ≡ 10 are, and likewise for 7 and 11
   (the covered shares in the table of 12c are indeed equal for 2 and 10, and for 7 and 11 from
   B = 4000 on). It does **not** follow that one class has a finite cover iff the other has: a finite
   cover concerns all points of the class (12a), not only the 19-core points.
3. *Fewer cases for Statement 14.* A q-core class of A3 or B4 with q ∤ a lies in the B3 core class
   with the same three letters, and one of B1 with q ∤ a lies in an A1 core class. So a family class
   through a point P_x of Statement 14 is, up to passing to a larger class, of one of the types
   A1, B2 (both excluded for the four points by 14b, 14b′), A2, B3 (open, 14e), or one of the three
   types "q ∣ a", with a = Q·a₁, Q = q^K:
   A3: 5fw ∣ a + 1, a₁ ∣ 1 + 5f²w, x ≡ −5f²w (mod Q);
   B4: 5ew ∣ a + 1, a₁ ∣ 1 + 5e²w, x² ≡ −5e²w (mod Q);
   B1: 5ef ∣ a + 1, a₁ ∣ e + f, x·f ≡ −e (mod Q).
   These three types were "not analysed" in 14e; they are now reduced to these explicit conditions but
   not excluded. (This confirms the expectation stated in 14e for A3 with 19 ∣ fw.)

**15a. A correction to Statement 14, and a gap in the searches of Statements 11 and 12 (session 7).**

*Fact (proved; checked from the definition by `search/qa_cover.py`).* The set of family B4 with
(a, e, w) = (107939, 42, 2) contains every n ≥ 1 with n ≡ 1 (mod 125580) and n ≡ ±7 (mod 361).
*Proof.* a = 361·299, 5ew = 420, a + 1 = 420·257, gcd(a, 420) = 1, and −5e²w = −17640 is ≡ 1 (mod 299)
(17641 = 299·59) and ≡ 49 (mod 361) (17689 = 361·49). For n ≡ 1 (mod 420·299), n ≡ ±7 (mod 361) we get
n ≡ −a (mod 420) and n² ≡ −5e²w (mod a), which is membership by (∗∗) in the proof above. ∎
(This is row "B4, q ∣ a" of the table with K = 2, a₁ = 299; its partner B4 (107939, 257, 2) contains
all n ≡ 1 (mod 5·257·2·299), n ≡ ±7⁻¹ ≡ ±258 (mod 361).)

*Consequences.*

- 125580 = 2²·3·5·7·13·23 divides 278460·23. So **the point P_7 of Statement 14 lies in a family class**,
  and the sub-class n ≡ 7 (mod 361) of the open class 12809161 mod L (one of its 19 sub-classes mod
  19L) is proved solvable by this single family. The route of Statement 14 ("P_c lies in no family
  class") is therefore **closed for c = 7**: what 14 hoped to prove is false there. The proved parts
  14b, 14b′, 14c are not affected (they concern A1, B2 and B1 with 19 ∣ ef). Sentence 14d is true as a
  statement about that database but misleading: the database has B4 only with a ≤ 20000, and A3, B1
  only with a ≤ 40·B.
- For P_2, P_10, P_11 no class of the three types "19 ∣ a" was found at levels 2 and 3
  (`search/explore_px.py 400 6000 200 30000`: first small letter ≤ 400 resp. 200, second ≤ 6000 resp.
  30000 in its residue class mod 19^K, a unbounded; the same search finds the class above for x = 7), and
  none at level ≥ 1 with both small letters ≤ 100 (`search/explore_qa.py 100`, which reproduces the
  level-1 lists of Statement 13 for these types). For arbitrary integers Q in place of 19^K the
  largest Q found grows with the range in most cases (small letters ≤ 40 → ≤ 100: B4, x = 2:
  173 → 963; B4, x = 11: 75582 → 467727; B1, x = 2: 23 → 87; A3, x = 10: 113 → 757; but A3, x = 2: 121
  both times), so, as for A2 and B3 in 14e, no bound for Q in terms of x is in sight. For c = 2, 10, 11
  the question of 14 is as open as before.
- *The gap.* In the databases of 11b and 12c (`search/cover.py`, `search/core.py`, `search/core2.py`)
  the letter a of A3, B1, B4 is bounded (a ≤ A = 3000 … 40000 in cover.py, for B4 even a ≤ 1500), while
  the classes of the types "q ∣ a" have a = q^K·a₁ with a₁ ∣ 1 + 5u²v (resp. a₁ ∣ e + f), which is large
  already for small letters u, v. The class above (a = 107939) is not in any of these databases. So
  the statements "no tree in the database" of 11b and 12c remain true as stated, but they are weaker
  evidence against trees than they looked. The exhaustive searches of Statements 6a and 10
  (`search/exhaust.py`, all divisors a) are not affected.
- *How much the gap matters for the four classes at 19 (computation, `search/qa_cover.py 260 3`).* With
  all classes of the three types "19 ∣ a" for small letters ≤ 260, a unbounded, levels ≤ 3, added to
  the database of 12c: residues mod 361 reached in the fibres c = 2, 7, 10, 11: 6, 6, 6, 6 of 19 (before:
  6, 5, 6, 5; the new ones are 7 and its inverse 258); share of each fibre covered up to level 3:
  119, 119, 120, 118 of 361 residues mod 19³, i.e. 33 % each (before: 33 %, 27 %, 33 %, 27 %). The
  near-equality of the fibres 2 and 10, and of 7 and 11, is what the Statement predicts. So the
  picture of 12c (about a third of each fibre covered) does not change for these four classes.
- *How much the gap matters for the covering search of 11b (computation, `search/cover7.py`).*
  `cover7.py` is `cover.py` plus all classes of A3, B1, B4 whose letter a is any divisor of 4M larger
  than the bound A (for B4 the roots of u + 5uv·f₀² ≡ 0 mod a are found by the Chinese remainder
  theorem; every class is tested from the definition). Controls: Q = 5 gives the exhaustive counts
  2, 2, 1, 2, 2, 2, 1 of Statement 10 and no new class; Q = 19 gives one new class (the one above,
  for 12809161: 16 instead of 17 sub-classes uncovered). For Q = 334950 = 2·3·5²·7·11·29,
  UV = A = 10000 (third row of the table in 11b; 14 s): 1178 new j-classes, and the numbers of
  uncovered j become 919, 162, 14, 88, 240, 314, 912 (before: 931, 162, 14, 97, 255, 318, 912). So
  the gap was real but its effect is small: no class is covered, and for 37035181 the same 14
  sub-classes stay. With the prime 43 added (Q = 14 402 850, 18 s; 12086 new j-classes): uncovered j
  2951, 539, 35, 242, 990, 1012, 2445 (with cover.py's classes alone: 3104, 579, 35, 263, 1102, 1025,
  2508, the column "43" of the table in 11b).
- *One complete tree search redone with the large letters.* Database
  `cover7.py "8*9*125*7*11*23*29" 10000 10000` (46359 j-classes, 6231 of them new; 19 s), complete
  search with the splitting primes 2, 3, 5, 7, 11, 23, 29 (`run_ts.py 2,3,5,7,11,23,29 12 12 7`, 51 s;
  log `search/tmp/treesearch_s7.log`): **no tree for any of the seven classes**, as in 12c without
  the large letters. The same for the complete search of 11b with the primes 2, 3, 5, 7, 11, 29, 43:
  database `cover7.py "8*9*25*7*11*29*43" 10000 10000` (104430 j-classes, 24167 of them new; 29 s),
  `run_ts.py 2,3,5,7,11,29,43 11 11 7` (17 s; log `search/tmp/treesearch_s7b.log`): **no tree for any
  of the seven classes**. (These searches are complete for their databases: node moduli dividing L·Q,
  the two small letters with product ≤ 10000, the letter a now any divisor of 4LQ for A3, B1, B4 —
  except that B1 or B4 letters with more than 64 resp. 512 classes per letter triple are skipped —
  and the restrictions of `cover.py` on A2 and B2 unchanged.) A third one, with the prime 47 added
  (`cover7.py "8*9*125*7*11*23*29*47" 10000 10000`: 133674 j-classes, 37364 of them new;
  `run_ts.py 2,3,5,7,11,23,29,47 13 13 8`), was stopped by its time limit of 500 s in session 7 with
  only the class 37035181 finished. Session 8 ran it to the end (1154 s on 7 processes; log
  `search/tmp/treesearch_s8.log`): **no tree for any of the seven classes** (node counts 449194 for
  37035181 up to 2544041 for 102473281). This search was never completed before (in 12c it was cut by
  its limit too), so it is the largest complete tree search made: node moduli dividing
  L·8·9·125·7·11·23·29·47, with the same completeness for its database as stated above.
  The other databases and tree searches of 11b and 12c were not redone.

*What is not proved.* The statement is about one prime q (points that are 1 at all other primes). For
core points with two or more primes in T the proof breaks down in the mixed cases (for instance B1 with
one prime of T dividing a and another dividing ef: the image B1 (a, f, e) inverts the residue at the
first prime only), and I do not know whether the set of covered T-core points is closed under
inversion then; 15b says what is proved and what a computation shows. Nothing here decides whether the
open classes have finite covers.

**15b. Two primes: what is proved, and an experiment (session 8).**

Let T be a finite set of primes. A *T-ball* (d, ρ) is given by an integer d > 1 all of whose prime
factors lie in T and a residue ρ mod d prime to d. A family *covers* the ball if for some m₂ prime to
all primes of T its set S contains every n ≥ 1 with n ≡ ρ (mod d), n ≡ 1 (mod m₂). (For T = {q},
d = q^k this is ρ ∈ C_k(q).) The *inverse ball* is (d, ρ⁻¹ mod d).

*Proved (any T).* If the ball (d, ρ) is covered by a family of type A1, A2, B2 or B3, or by a family
A3, B1 or B4 whose letter a is prime to all primes of T, then the inverse ball is covered, by the
family in the right column of the corresponding row of the table of Statement 15.
*Proof.* Let P be the period of the family (proof of Statement 15), P = P_T·P₂ with P_T the part made
of primes of T. As in (P0), S contains every n ≡ ρ (mod gcd(d, P_T)), n ≡ 1 (mod P₂); among these n
there are some prime to every prime of T, hence prime to P; call them the n of (∗). The arguments of
the rows A1, B2, A2, B3 in the proof of Statement 15 use only such n and show: S is one full residue
class r₀ mod m (m = 5ef, 5ft, 5ewt − 1, 5fw; with e ∣ f + t for B2 and a ∣ 1 + 5f²w for B3), r₀ is
prime to m, and by 4b the class r₀⁻¹ mod m is the set of the family in the right column. A full class
r₀ mod m that contains all n ≡ ρ (mod d), n ≡ 1 (mod m₂) has m = m_T·m′ with m_T ∣ d, r₀ ≡ ρ (mod m_T)
and r₀ ≡ 1 (mod m′), where m′ is the part of m prime to T (if n is one of these n, so is n + d·m₂;
hence m ∣ d·m₂, so m_T ∣ d and m′ ∣ m₂). Then r₀⁻¹ ≡ ρ⁻¹ (mod m_T), r₀⁻¹ ≡ 1 (mod m′), so the
class r₀⁻¹ mod m contains every n′ ≡ ρ⁻¹ (mod d), n′ ≡ 1 (mod m′). For A3, B4, B1 with a prime to T:
a divides P₂, so the n of (∗) are ≡ 1 (mod a), which gives a ∣ 1 + 5f²w (A3), a ∣ 1 + 5e²w (B4),
a ∣ e + f (B1), exactly as in the cases (i) of the proof of Statement 15, and S lies in the set of
B3 (a, f, w), B3 (a, e, w), A1 (e, f, (e+f)/a) respectively, which therefore covers the same ball; now
apply the first part. ∎

*Not proved.* The classes of A3, B1, B4 in which a prime of T divides a, when T has at least two
primes. Two things go wrong with the partner of Statement 15: (1) the mixed case (one prime of T
divides a, another divides 5fw, 5ef, 5ew): the partner inverts the residue at the first prime only;
(2) even if no prime of T divides 5fw (5ew), the new letter f′ = (a+1)/(5fw) (resp. e′) of the partner
can be divisible by another prime p of T, and the partner class then demands n ≡ 1 modulo that power
of p, while the given class had no condition at p. So I do not know whether for two primes the set of
covered T-core points is closed under inversion.

*Experiment (computation, no proof in either direction; `python3 search/inv2.py p,q UV AT`).* The
program lists the balls covered by classes of all seven families with small letters u·v ≤ UV, the
letter a = a_T·a₁ with a_T ≤ AT made of primes of T and a₁ any admissible divisor (every class of A3,
B1, B4 is re-tested from the definition), and asks for each ball of A3, B1, B4 whether the inverse
ball lies in a ball of the list. T = {11, 19} (both primes have level-1 residues that are not reached,
13b), UV = 1500, AT = 3000: 2028 core classes of A3, B1, B4; the inverse ball is in the list for all
but 33 of them. Of the 92 whose ball does not lie in a listed ball modulo a power of one prime (the
ones where both primes really matter), 31 have no inverse in the list. The partner, where one is found, can be in
another family with much larger letters and I see no rule: the ball 97 mod 209 is covered by
B4 (264, 1, 19) (all n ≡ 97 mod 209, n ≡ 1 mod 120), its inverse ball 181 mod 209 by
A3 (28699, 133, 10); the ball 135 mod 209 is covered by A3 (19, 1, 11) and by A1 (19, 55, 1), its
inverse 48 mod 209 by B2 (1, 19, 55). The number of missing inverses falls when the list grows (the
inverses of 135 and 97 mod 209 are missing for UV = 200 and present for UV = 3000), so the data are
compatible with closure for two primes, and equally with rare exceptions.
At the modulus 209 = 11·19 itself the list (UV = 1500) left three inverse balls open: 86, 125, 163
mod 209, the inverses of 192, 102, 159, which are covered by B4 (2354, 3, 19), A3 (12419, 57, 18),
B4 (12419, 57, 18). All three are covered, by classes outside the box, which the following complete
list found: B3 (5139, 418, 514) (all n ≡ 86 mod 209, n ≡ 1 mod 5140; checked by hand at n = 1069121:
e = 1, t = 86961), B3 (3219, 77, 874), B3 (108099, 517, 190). So at the modulus 209 every ball of the
experiment has its inverse covered.

*A complete list at the modulus 209 (proved, computer-assisted; `python3 search/pure209.py`, 1 s).*
The residues ρ mod 209 for which the ball (209, ρ) is covered by a class of type A1, B2, A2 or B3
whose modulus has T-part exactly 209 (T = {11, 19}) are exactly 101 of the 180 residues prime to 209;
the script prints them. The set is closed under inversion, as it must be. It contains 86, 125, 163,
192, 102, 159, 135, 48 and not 97, 181 (these two are covered by B4 and A3 classes, see above).
*Proof of completeness.* Write Q = 209 and let m = Q·m′ be the modulus, m′ prime to 11·19.
A1: the class is −a mod 5ef with a = (e+f)/t and m′ ∣ a + 1; with i = (a+1)/m′ this is
5eft·i = Q(e + f + t). If x ≤ y ≤ z are e, f, t in increasing order, then 5xyz·i ≤ 3Qz, so
xyi ≤ 3Q/5, and z = Q(x+y)/(5xyi − Q). B2: by the proved part above its classes are the inverses of
the A1 classes. A2: m = 5ewt − 1 and m′ ∣ e + t; with g = (e+t)/m′: (5ewt − 1)g = Q(e + t). For
x = min(e, t), y = max(e, t): y(5xwg − Q) = Qx + g, and y ≥ x gives g(5xw − 1) ≤ 2Q. B3: a ∣ 1 + 5f²w,
m = 5fw, m′ ∣ a + 1; the cofactor a′ = (1 + 5f²w)/a is ≡ a⁻¹ (mod 5fw), so m′ ∣ a′ + 1 as well. With
a = m′j − 1, a′ = m′j′ − 1 the equation a·a′ = 1 + 5f²w becomes f(5wjj′ − Q²) = Q(j + j′). Let j ≤ j′.
Then 0 < 5wjj′ − Q² ≤ Q(j + j′) ≤ 2Qj′, so j′(5wj − 2Q) ≤ Q². If 5wj > 2Q this bounds j′ (and
j(5wj − 2Q) ≤ Q² bounds j and w). 5wj = 2Q = 418 is impossible. If 5wj < 2Q (here j ≤ j′ is not
used), write the equation as j′·D = Qj + Q²f with D = 5wjf − Q, which is positive because the right
side is; then D divides 5wj(Qj + Q²f) − Q²·D = Q(5wj² + Q²), so D runs through the divisors
of that number and f = (D + Q)/(5wj). The script runs through these finite ranges and tests every
candidate against the conditions of the class (not against the derived equations); as a control, a
plain box search for the same classes (62 residues) finds nothing outside the list. ∎
What this does not give: the classes of A3, B1, B4 with 11 or 19 dividing a at the modulus 209 are
not enumerated completely, so the full set of residues mod 209 reached by all families is not known
here, and the two-prime question stays open in general.
For T = {19, 23} (UV = 200, AT = 100000): 1082 core classes, 6 inverses missing from the list; three
of the six are balls modulo a power of 19 alone, where Statement 15 does give a partner class through
the points that are 1 at 23. Example: 6489 mod 19³ from B4 (6859, 2, 14); its partner is
B4 (6859, 49, 14) (5·14·2·49 = 6860), which has no condition at 23 and covers the inverse ball
2206 mod 19³ (2206² ≡ 3405 ≡ −5·49²·14 mod 6859), but 49·14 > UV. So missing entries are at least
partly an effect of the bounded list.
