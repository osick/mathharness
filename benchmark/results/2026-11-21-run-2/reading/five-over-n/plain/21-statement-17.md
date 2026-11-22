{"id": "Statement 17", "title": "No open class is covered using moduli dividing 5^K·L5", "rests_on_open": null, "verdict": "pass", "reason": "Every step of (a) and (c)–(f) checks by hand, and the computation (b) is reproduced and independently confirmed by a brute-force enumeration from Statement 4 at all admissible levels, with positive controls.", "usd": 3.6928, "seconds": 1126, "error": ""}
---
**Referee report — Statement 17 of `result.md` (line 1126 ff.)**

**The statement in my words.** Fix an integer point u ≡ 1 (mod 5), a cofactor m prime to 5 and a residue ρ prime to m.
- (a) Any class of the seven families of Statement 4 with modulus exactly 5^v·m that contains the integers n ≡ u (mod 5^v), n ≡ ρ (mod m) satisfies explicit necessary conditions. Its level is bounded by B(u,m) ≤ 27u⁴m⁴, except for Ib with 25 | w, which lies in a listed lower-level Ib class with the same m and ρ.
- (b) A finite search over these conditions finds no class for the 13 pairs (g,u) and all 144 divisors m of L5/25 = 1 280 916.
- (c) Hence, for K ≥ 3, the integer n_K ≡ u (5^K), ≡ g (23), ≡ 1 (55692) lies in no Statement-4 class with modulus dividing 5^K·L5/25. So none of the 13 classes mod 25L, and none of the six open classes mod L5, is covered by Statement-4 classes with moduli dividing 5^K·L5.
- (d), (e), (f) are variants with more primes, the prime 29, and one extra prime factor Q ≤ 61.

Nothing here rests on Lean, and the write-up says so. It is a paper proof plus an exact-integer computation.

**Attempts to break it.**
1. I wrote my own membership test straight from Statement 4, using no level bounds and no reduction of Ib. For K = 3 and K = 6 and all 13 pairs I enumerated every class of all seven families with modulus dividing 5^K·1 280 916. Result: 0 classes contain n_K (e.g. n = 184 340 521 for (6,21), K = 3).
2. The same code finds the known classes on six control points: 20476 mod 36225, 2881 mod 3450 and 1156 mod 1725, 7456 mod 12075, 50926 mod 60375, 171 mod 250, 11 mod 25. So it is not blind.
3. All levels: with K = 47 (the bounds allow at most 5^46) and every m | 1 280 916, I tested IIa, Ia and Ib over all factorizations at every level v ≤ 47, including Ib with 25 | w. I tested IIb, Ic, Id for v ≤ 12 (their bound 5^v ≤ m+u gives v ≤ 8) and IIc at v = 0. Result: 0 hits for the 13 pairs; 8 control points all hit.
4. Level bounds of (a), tested empirically: u ∈ {1, 6, 11, 21, 26}, m ≤ 30, all ρ, levels up to 5^12 gave 1121 classes and 0 violations.
5. Re-ran `point_rho.py open25`: 13 lines, 0 hits, identical to the log, 4 s.
6. Re-ran `r29`, `big 6 21`, `g4`, `upto 50000 4 1`, `upto 50000 4 21` and `extra 19`: output identical to the stored logs (for `extra`, the first 40 lines).
7. (e) and (f) with my own code:
   - (e): r = 5 mod 29 gives 0 hits for u = 1 and u = 21; r = 3 gives hits; r = 1 gives the class of Statement 8b.
   - (f): 12 samples (Q = 23, 2, 3, 19, 29, 61) give 0 hits; the lifts 29 and 75 mod 529 of (6,21) give hits, as the write-up says.
   - The rows of the (f) table for Q = 29..61 match the stored log, and no row has zero free residues.

Not re-run: `extra` for Q ≥ 29 in full, `upto 300000 6 21`, and the self-tests.

**The proof, step by step.**
- (a) IIc: its modulus 5wYh−1 is prime to 5 and all other moduli are divisible by 5. Holds.
- (a) Ib: 5wX = 5^v·m gives the shape and e = 2v−1−i. Since dk ≡ 1, d ≡ −c and k ≡ −c⁻¹; since dk = 1+5wX² < (5wX)², one of d, k is below the modulus, so it equals R or R′. The step (w,X) → (w/25, 5X) keeps 5wX², d, k, m and ρ and ends at i ≤ 1 with v₀ ≥ 1. I rederived both bounds: R | 5^{1+i}s² + u²w′X′² and R′ | 5^{1+i}s′² + w′X′², with s ≤ m and s′ ≤ um. Holds.
- (a) IIa and Ia: k ≤ Y+Z ≤ YZ+1 < 5^v·m forces k = R (resp. R′). I rederived the two-case bound for general ρ. Holds.
  - One slip: the Ia step "um+1 ≤ u²m²" is false for u = m = 1, which Statement 17 allows and Statement 16 did not. The conclusion survives, because t(t−1) ≤ 2 has no solution t = 5^{v/2}, and B(1,1) = 27 covers it anyway.
- (a) Id, IIb, Ic: the constant c₀ (resp. k) is prime to 5, so it divides m and 5^v | c₀+u, giving 5^v ≤ m+u. In Ic, gcd(h,c₀) divides c and m, hence ρ and m, so it is 1 and X₀ is determined. Holds.
- (a) Levels with 5^v ≤ u lie below B, since B ≥ m+u. Holds.
- (b) The program implements exactly the conditions of (a), with u mod 5^v at low levels; I read it line by line. The 13 pairs and ρ = crt(g mod 23, 1 mod 55692) are as stated.
- (c) A class c mod 5^v·m containing n_K has v ≤ K and m | 1 280 916, so c ≡ u (5^v) and c ≡ n_K (m) with gcd(n_K, m) = 1. By (a) it is a hit or lies in one; there is none. n_K lies in the class mod 25L because 25L = 125·1 280 916, and the six open classes of Statement 13 correspond to u ∈ {1, 6, 21}. Moduli dividing 5^K·L5 divide 5^{K+2}·L5/25. Holds.
- (d) Statement 7 with S = {5, 23} and the point U is applied correctly. The case b = 1 uses (b) 2–3, including v = 0; the case b = 0 uses Statements 6, 15 and 16 as cited. Holds.
- (e), (f): the split into m | 1 280 916 (covered by (b) 1) and the other cofactors (covered by the survey) is complete. Holds.

Minor remarks, not gaps: the Ia edge case above; "13 classes not proved" is a description resting on Statements 12, 12c and 13; the conclusion concerns only covers by Statement-4 classes, as the write-up states.

REASON: Every step of (a) and (c)–(f) checks by hand, and the computation (b) is reproduced and independently confirmed by a brute-force enumeration from Statement 4 at all admissible levels, with positive controls.
VERDICT: pass
