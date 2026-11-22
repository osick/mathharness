{"id": "Statement 16", "title": "Integer points: bounded levels; (1,6), (1,21) not provable by 5-powers", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the paper proofs (a), (c), (d) checks, the computations (b), (d) reproduce with 0 hits and agree with an independent all-family membership test, and the only defect is a wording imprecision (\"through u\" at the lower level) that touches no conclusion.", "usd": 2.4482, "seconds": 1265, "error": ""}
---
# Referee report: Statement 16 (`result.md`, line 974)

## The statement in my words

Fix an integer u ≥ 2 with u ≡ 1 (mod 5), a cofactor m prime to 5, and a level 5^v > u with v ≥ 2. A "class through u with cofactor m" is a Statement-4 class c mod 5^v·m with c ≡ u (mod 5^v) and c ≡ 1 (mod m).

- **(a)** For families Ib (25 ∤ w), IIa, Ia, Id such a class forces explicit divisibilities and 5^v ≤ 26u⁴m⁴. IIc has none. IIb, Ic and Ib with 25 | w sit inside an Ib class (25 ∤ w) of a level 5^(v0) ≤ 5^v with cofactor dividing m.
- **(b)** For u = 6, 21 there is no such class with m | 46 581 791 256 or with m ≤ 10⁶ (computer-assisted).
- **(c)** Hence the integer n_K ≡ u (mod 5^K), n_K ≡ 1 (mod N') lies in no Statement-4 class of modulus dividing 5^K·N'. So (1,6) and (1,21) cannot be covered using only powers of 5 and the primes of L_5.
- **(d)** The same for u = 26, 51, 76, 101 at levels ≥ 125 (m | 46 581 791 256, or m ≤ 200 000).

Nothing here rests on Lean; (a) and (c) are paper proofs, (b) and (d) are finite computations.

## Attempts to break it

1. **Independent membership test.** I wrote my own test straight from the Statement 4 definitions, covering all seven families with no anchoring or level reduction. For u = 6, 21 and K = 2..7 I ran n_K (e.g. 6404581, 70450381, …, 54829609381) against every modulus dividing 5^K·1280916: 0 classes contain n_K.
2. **Same test over a range.** For every m < 400 prime to 5 and every level 5²..5⁹: 0 classes through 6 or 21. The positive controls fire: 11 gives (d,k) = (14,9), 16 gives d = 9, 176 gives d = 449 at modulus 625, and 1771 gives d = 13854 at modulus 5⁶·163.
3. **Reruns of `work/point_check.py`.** All reproduce the logs with 0 hits:
   - `div 1280916 6 21` (144 cofactors, levels to 5^41 and 5^44);
   - `div 46581791256 6 21 26 51 76 101` (2048 cofactors, levels to 5^67…5^74);
   - `upto 30000 6 21` and `upto 1000000 6 21` (800 000 cofactors, levels to 5^40 and 5^43);
   - `upto 200000 26 51 76 101`.
   `selftest 4` passes with 2, 25, 32 triples; I did not rerun `selftest 5`, whose log shows 58 and PASSED. `div 9 11 396 176` finds the three known classes.
4. **Arithmetic.** 13854·93641869 = 1 + 5¹¹·163² holds. The factorisations of 46 581 791 256 and 1 280 916 are correct, and 1 280 916 = L_5/25.

## The proof, step by step

**(a) Ib.** From 15(e), dk = N = 1 + 5^e·w'X'² with d = R or k = R'. With 5^v·s = R + u, 5s²N ≡ 5s² + u²w'X'² (mod R), and the 25-version for e = 2v−2. The right side is positive and s ≤ m, w'X'² ≤ m², so R ≤ (25+u²)m². With 5^v·s' = uR' + 1 ≡ 1 (mod R') and s' ≤ um, R' ≤ (25u²+1)m². The stated bound follows and is the largest.

**(a) IIa.** k ≡ R (mod 5^v·m) and 1 ≤ k ≤ Y+Z ≤ YZ+1 < 5^v·m give k = R, prime to 5, so R | y + 5^δ·z. Both δ-cases give t² − u ≤ R ≤ m²t + um with t = 5^(v/2), hence t ≤ max(m²+1, u(m+1)).

**(a) Ia.** Same with R', s'. The contradiction step um + 1 ≤ u²m² holds because um ≥ 2.

**(a) Id.** gcd(c0, 5Xh) = 1 gives 5Xh = 5^v·A, so the class is ≡ −c0 (mod 5^v) and 5^v | c0 + u ≤ m + u.

**(a) Remaining families.** These follow from 14(a) and 15(e)(i) as cited. The four bounds are each ≤ 26u⁴m⁴ (uses u ≥ 2). The listed conditions are also sufficient, so "decided by finitely many tests" is right.

**(b).** The program tests exactly the necessary conditions of (a), for every v ≥ 2 with 5^v ≤ 26u⁴m⁴, in exact integer arithmetic. Both sets of m are closed under divisors, so the reduction of the last bullet of (a) stays inside the tested set. For u = 6, 21 every level ≥ 25 exceeds u.

**(c).** A class containing n_K has modulus 5^v·m with v ≤ K and m | N'. If v ≤ 1 it contains 1, against Statement 6. If v ≥ 2 it is excluded by (b). The "every finite cover" clause follows from Statement 7 with S = {5}, N = 25; m0 | m transfers both exclusions to m; v ≥ 10 is from 15(d) as cited.

**(d).** As (c). The text correctly notes that a lower level v0 = 2 would give a class containing 1, so v0 ≥ 3 and 5^(v0) > u.

Every step holds.

## Remarks that do not affect the verdict

- **Imprecise wording in (a), last bullet.** For general u the lower-level Ib class need not be "through u" in the defined sense, because 5^(v0) > u can fail. Example: (w,X,d,k) = (25,1,14,9) is a class through u = 111 at level 125, but its parent at level 25 passes through 11. It should read "through u mod 5^(v0)". The uses in (b), (c), (d) are unaffected, and so is the finiteness claim, since such a parent has 5^(v0) ≤ u.
- **Status of (b) and (d).** They are unformalised computations, as the write-up says. Their truth rests on `point_check.py`, which I read, reran in full and cross-checked with independent code on smaller ranges.
- **Inherited claim.** The "v ≥ 10" clause in (c) depends on the computer-assisted 15(c)/(d), which is outside this referee's remit.

REASON: Every step of the paper proofs (a), (c), (d) checks, the computations (b), (d) reproduce with 0 hits and agree with an independent all-family membership test, and the only defect is a wording imprecision ("through u" at the lower level) that touches no conclusion.
VERDICT: pass
