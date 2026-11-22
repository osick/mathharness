{"id": "Statement 15", "title": "5-adic tree at levels 5^8, 5^9; sharper search regions", "rests_on_open": null, "verdict": "pass", "reason": "The paper proofs of (a), (b), (e) hold step by step, the search regions used in (c) are proved and correctly coded, and an independent exact-arithmetic re-enumeration reproduces every table entry at levels 5^8 and 5^9, so (d) follows.", "usd": 2.612, "seconds": 617, "error": ""}
---
**Referee report — Statement 15 (5-adic tree at levels 5^8, 5^9; sharper search regions)**

**The statement in my words.** With P = 5^v, T = 5^(2v−3), F = 5^(v−2):
- (a) Every anchored class of family Id (base prime to 5, or {5}-anchored of level 5^v) comes from a triple (m, t, s) with m·t·s ≤ 4P/5.
- (b) For a triple (w, α, β) of 14 (b): E·(Xwα − F) = F(T + wα²), and β(wα − 2F) ≤ T when α ≤ β; this gives a two-region enumeration.
- (c) Computer-assisted complete lists of {5}-anchored classes at levels 5^8 and 5^9, with a table (916 and 1662 Ib classes; 18767 and 93753 open residues; 6 and 21 open). The 5^10 row is explicitly flagged as weaker.
- (d) Hence 14 (d) holds for v ≤ 9: any finite cover of class (1,6) or (1,21) needs a modulus divisible by 5^10.
- (e) Shape of Ib classes, and "u is reached with i ≤ 1 iff R_m(u) or R_m(u⁻¹) divides 1 + 5^e w'X'²".

**Attempts to break it.**
- (a): brute force from the definition of Id over all moduli ≤ 40000, for P = 2, 3, 4, 6, 7, 9, 11, 23, 25, 125. Every anchored class found (2, 2, 7, 11, 8, 16, 50, 54 classes; none for P = 2, 6) satisfies G ≥ 1, G·m₂ = Pm + P₁t, G ≤ 3P and 5mts ≤ 4P. The bound is attained at P = 125, so it is sharp but not violated.
- (b), (e): my own direct enumeration of the 14 (b) triples for v = 2..5 gives 2, 26, 58, 138 classes and 2, 12, 26, 68 residues, as in the table. The divisor identity and the β-inequality hold on every triple. For every class with 25 ∤ w and m ≤ 3000, d = R_m(u) or k = R_m(u⁻¹): no exception.
- (c): the native enumerators are not built in the folder, so I re-implemented the region-A enumeration of (b) in exact Python integers (no 64-bit overflow possible). I combined it with the folder's region-B, IIa/Ia and Id loops, which I read line by line, and ran levels 2 to 9. Every number of the table and of `tree5b_9.log` is reproduced:

| level | Ib classes | Ib residues | all families | newly reached lifts | open |
|---|---|---|---|---|---|
| 5^8 | 916 | 578 | 600 | 38 | 18767 |
| 5^9 | 1662 | 1056 | 1094 | 82 | 93753 |

  Open residues above 1, 6, 21, 26, 51, 76, 101 mod 125 are 3123, 2366, 2366, 2972, 2484, 2484, 2972 at 5^8 and 15613, 11808, 11808, 14848, 12414, 12414, 14848 at 5^9. Residues 6 and 21 are open at both levels, and no newly reached lift is missed by Ib. IIa, Ia, Id each reach 51 and 76 residues, as logged. Levels 2 to 7 also match.

**The proof, step by step.**
- (a), 5 ∤ P: the identity (5mts − P)(Bt − m) = Pm + P₁t is in 9 (d) (cited). The right side is positive and ≤ P(m + t); m₂ ≥ m and m₂ = Bt − m ≥ t − m; the two-case bound (m + t)/max(m, t − m) ≤ 3 is correct. So G ≤ 3P and 5mts ≤ 4P.
- (a), P = 5^v: gcd(c₀, 5X) = 1 gives c₀ | M'; a prime q | c₀ with q | h would make the class ≡ 0 mod q against ≡ 1; so B = c₀, A = 5Xh/P, coprime, both prime to 5. Mod A: c₀ + 1 = As. Mod B: X + h = Bt. Then (5mts − P)·m₂ = P(m + t). All verified. The reconstruction formulas are right, and the code's loop bounds contain the proved region.
- (b): XE·wα = F(wα² + T + E), minus FE, gives the identity; E ≤ F(α + β) ≤ 2Fβ gives the inequality; the congruences mod wα are immediate. Region A's cut wα(5α − 2) ≤ 5T follows from 14 (b) with α ≤ β; region B's bound β ≤ T/(W_c − 2F) follows from the inequality. The 14 (b) conditions are symmetric in α, β, so restricting to α ≤ β loses nothing. The step count "about 5^(1.5v)v²" is an estimate, not used.
- (c): completeness needs a proved region for each family.
  - Ib: 14 (b) and (b) here; `Main.lean`, `Main2.lean` and `regionB_part` implement exactly those bounds (w ≤ 5T/3 is correct since β(5α − 1) − α ≥ 3).
  - Id: (a).
  - IIa/Ia: the region Yha ≤ 4P/5 is asserted only in the computation note C5, not in a numbered statement. I re-derived it for 5 | P (k = aM' − 1 ≥ aM'/2 since aM' ≥ 2, and Z ≥ hk/2); the code searches the larger region Yha ≤ P.
  - IIb, Ic, IIc: 14 (a), cited.
- (d): 14 (d)'s proof (Statement 7 plus the definition of "open") goes through verbatim with the lists of (c). The 5^11 claim is stated conditionally on the 5^10 row, which is correct as worded.
- (e)(i): exponents check; v₀ − 1 − i₀ = e − v₀ ≥ 0; v₀ < v iff i ≥ 2. (e)(ii): N ≡ 1 mod 5^v needs e ≥ v, true for v ≥ 2; dk = N < (5^v m)² since X' ≤ m; the converse constructions give 5wX² = 5^e w'X'² and 5wX = 5^v m. Complete.

**Remarks, none affecting the verdict.**
- The cross-check "moving W_c to W_c/3 at 5^8 and W_c/4 at 5^9 gives identical lists" has no supporting log in the folder: `check_wc_10_1.log` is a level-10 run and `check_wc_10_3.log` is truncated. It is a check, not a proof step, and my own run supersedes it.
- (c) and (d) are not formalised; their truth rests on the enumerations. The statement says so itself, and I reproduced them independently at both levels.
- The 5^10 row was not re-verified here; the statement does not claim it as complete.

REASON: The paper proofs of (a), (b), (e) hold step by step, the search regions used in (c) are proved and correctly coded, and an independent exact-arithmetic re-enumeration reproduces every table entry at levels 5^8 and 5^9, so (d) follows.
VERDICT: pass
