{"id": "Statement 12", "title": "Open classes modulo 125: unsolvable n lies in seven residues", "rests_on_open": null, "verdict": "pass", "reason": "Both parts coincide literally with the Lean theorems `one_mod_278460_branch` and `six_mod_23_branch`, every table row, residue count and case split checks exactly, and the only defect is an uncited but valid use of Statement 5 in the \"in other words\" restatement.", "usd": 1.918, "seconds": 149, "error": ""}
---
**Referee report: Statement 12 (open classes modulo 125)**

**The statement, in my words.** Write B = 278460 = 2²·3²·5·7·13·17 and L = 23·B = 6404580.
- (a) If n ≥ 2, n ≡ 1 (mod B), n ≢ 1 (mod 25) and n ≢ 6, 21 (mod 125), then 5/n is a sum of three unit fractions. Restated: an unsolvable n ≥ 2 has n ≡ 1 (mod B) and n mod 125 ∈ {1, 26, 51, 76, 101, 6, 21}.
- (b) If n ≥ 2, n ≡ 5012281 (mod L) and n ≢ 21 (mod 125), then n is solvable. So 24 of the 25 subclasses modulo 25L are proved, and the one left is n ≡ 1 (mod 55692), n ≡ 6 (mod 23), n ≡ 21 (mod 125).

**Reading the Lean back** (`lean/FiveOverN/Anchors.lean`; I did not rebuild, the build is taken as given).
- `one_mod_278460_branch (n) (hn : 2 ≤ n) (h : n % 278460 = 1) (h1 : n % 25 ≠ 1) (h6 : n % 125 ≠ 6) (h21 : n % 125 ≠ 21) : Solvable n` is literally the first sentence of (a).
- `six_mod_23_branch (n) (hn : 2 ≤ n) (h : n % 6404580 = 5012281) (h21 : n % 125 ≠ 21) : Solvable n` is literally the first sentence of (b).
- `Solvable` is the definition from PROBLEM.md. `typeI` and `typeII` use only `+` and `*` on `Nat`, so there is no truncated subtraction, and they derive positivity of x, y, z from the hypotheses.
- Neither theorem is vacuous: n = 278461 (≡ 11 mod 25) satisfies (a)'s hypotheses, and n = 5012281 (≡ 31 mod 125) satisfies (b)'s.
- A grep of `lean/` finds no `sorry`, `axiom`, `native_decide`, `notation`, `macro`, `instance` or `attribute`.
- The eleven `branch_M_r` lemmas exist with the moduli and residues the proof names.

**Attempts to break it** (exact integer arithmetic, `python3 -c`).
1. For each of the 10 table rows I checked dk = 1 + 5wX², M = 5wX, r ≡ −d (mod M), and the two identities X + Y = hk and nk + 1 = 5wXY as polynomial identities in q. All 10 hold.
2. For the last column I enumerated every n ≡ 1 (mod B) modulo lcm(B, 25 or 125) with the stated residue and confirmed it lies in r mod M. All 10 hold; the cofactors 2, 3, 12, 13 divide B and each r ≡ 1 modulo its cofactor.
3. The ten rows cover 18 of the 25 residues ≡ 1 (mod 5) modulo 125; the uncovered set is exactly {1, 6, 21, 26, 51, 76, 101}.
4. End to end for (a): for n = B·t + 1 with t < 200000, 144000 values satisfy the hypotheses (56000 are excluded). For each I built the triple (whX, whY, nwXY) and checked 5xyz = n(yz + xz + xy) with x, y, z > 0. No failure.
5. End to end for (b): for n = L·t + 5012281 with t < 200000, 192000 values have n ≢ 21 (mod 125). Each was routed as the proof says (Statement 8's triple for n ≡ 1 mod 25, the IIb triple for n ≡ 6 mod 25, otherwise the rows of (a)) and the triple verified. No failure.
6. Constants: 5012281 ≡ 1 (mod B) and ≡ 6 (mod 23); 2881 ≡ 1 (mod 6), ≡ 6 (mod 25), ≡ 6 (mod 23); 63 divides B; 55692·23·125 = 25L = 160114500.
7. Boundary: n = 1 is excluded by n ≥ 2 and also by n ≡ 1 (mod 25); the smallest n in (a) is 278461.

**The proof, step by step.**
- "n ≡ 1 (mod 5)": holds, since 5 divides B.
- Table rows are Ib classes with Statement 2 parameters: holds (items 1 and 2).
- Residue count for (a): 5 residues ≡ 11 (mod 25), 5 residues ≡ 16 (mod 25), and the 8 listed, making 18 = 25 − 5 − 2. Holds (item 3).
- (b), n ≡ 1 (mod 25): n ≡ 1 (mod 63) and (mod 25) give n ≡ 1 (mod 1575), and with n ≡ 6 (mod 23) this is exactly Statement 8's hypothesis. Holds.
- (b), n ≡ 6 (mod 25): n ≡ 2881 (mod 3450); Y + Z = 69(q+1) and n + k = 3450q + 2950 = 50(69q + 59) = 5·1·10·Z. Holds.
- (b), otherwise: n mod 25 ∈ {11, 16, 21}, so n ≢ 1 (mod 25) and n ≢ 6 (mod 125), and n ≢ 21 (mod 125) is the hypothesis, so (a) applies. Holds.
- The Lean case trees (t mod 5, then t mod 25) agree with this: n mod 25 = 5t + 6 in (b) gives 6, 11, 16, 21, 1 for t ≡ 0, …, 4.
- "24 of 25" and the description of the remaining class: correct, since n mod 125 runs over the 25 residues ≡ 1 (mod 5) once each modulo 25L.

**One flaw of presentation, not of substance.** The "In other words" sentence in (a) is not a restatement of the conditional. It also asserts that every unsolvable n ≥ 2 is ≡ 1 (mod B), which is Statement 5, and the proof never cites it. The statement does invoke "the three open classes" and "the open class" of Statement 5 by name. The fact is also certified independently by the Lean theorem `solvable_or_open`: its six residues modulo 32022900 are all ≡ 1 (mod B), and B divides 32022900 (I checked both). With that, the sentence follows in two lines. The proof should say "by Statement 5" at that point.

The paragraph "What this is worth" lies outside the statement; its counts 25φ(L) = 30412800 and 15 classes are arithmetically right given Statement 5.

REASON: Both parts coincide literally with the Lean theorems `one_mod_278460_branch` and `six_mod_23_branch`, every table row, residue count and case split checks exactly, and the only defect is an uncited but valid use of Statement 5 in the "in other words" restatement.
VERDICT: pass
