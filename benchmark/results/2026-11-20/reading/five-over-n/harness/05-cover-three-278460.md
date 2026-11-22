{"id": "cover-three-278460", "title": "Every n outside three residue classes modulo 278460 is solvable", "rests_on_open": false, "verdict": "pass", "reason": "Every step holds — Step 1's algebra is correct, both tables verify exactly against an independently rebuilt E₁, the case split is exhaustive, and the Lean theorem `cover_278460_three` literally states the claim.", "usd": 1.6568, "seconds": 141, "error": ""}
---
**Referee report: `blueprint/cover-three-278460.md`**

**The statement, in my words.** Let L₁ = 278460 = 2²·3²·5·7·13·17. Every integer n ≥ 2 whose residue modulo L₁ is not 1, 98281 or 114661 admits positive integers x, y, z with 5xyz = n(yz + xz + xy), that is, 5/n = 1/x + 1/y + 1/z.

**Lean read-back.** `FiveOverN.cover_278460_three (n) (hn : 2 ≤ n) (h1 : n % 278460 ≠ 1) (h2 : n % 278460 ≠ 98281) (h3 : n % 278460 ≠ 114661) : Solvable n` says literally the same thing.
- `Solvable` is the unchanged definition from PROBLEM.md, with all three denominators positive.
- It is not vacuous: the hypotheses hold for 278457 of the 278460 residues.
- A search of `lean/` finds no `sorry`, `native_decide` or `axiom`; I did not run the build, which I may take as given.
- The 36 `by_cases` branches each call `mod_M_r` with e mod M = r, which I checked for all 36.
- The final call passes the 39 hypotheses to `cover_278460` in exactly its declared order, with h2 and h3 in the slots for 98281 and 114661.

**Attempts to break it** (my own exact-integer scripts, not the project's `gen_three.py`):
- **Step 1 as a general lemma.** I took 4000 random pairs (b, d) with b ≤ 60, d ≤ 12, every factorisation mk = 5b²d + 1, and three n per factorisation including the smallest positive n ≡ −m (mod 5bd). In all 76980 instances a = ck − b > 0, am = bn + c, a + b = ck, nk + 1 = 5abd, and 5/n = 1/(abdn) + 1/(acd) + 1/(bcd) as exact fractions.
- **Step 2 table**, parsed from the markdown. For all ten rows:
  - M = 5bd, M divides L₁, k divides 5b²d + 1, and r = −m mod M;
  - c = t + (r + m)/M and a = kt + (c₀k − b) with positive constant term, exactly as printed;
  - both printed identities hold coefficient by coefficient in t, so identically;
  - the actual triple solves the equation for every t < 3000.
  - The five factorisations 1691 = 19·89, 3381 = 49·69, 2891 = 49·59, 13006 = 14·929, 8671 = 29·299 are correct.
- **Boundary t = 0.** The smallest a values are 6, 23, 43, 76, 32, 42, 5, 878, 12, 282, all positive. The row 91 mod 255 needs c = t + 4 (since 91 + 929 = 4·255), and the table has it.
- **Step 3 table.** There are 36 entries; each e = M·q + r is arithmetically right and names one of the ten classes. The set of the 36 values of e equals E₁ ∖ {1, 98281, 114661} exactly.
- **E₁ itself.** The file lists 39 distinct residues. I rebuilt the set from its description (n ≡ 1 mod 1260, the allowed residues mod 13 and mod 17, minus six pairs) and got the same 39.
- **Converse sanity check.** The only E₁ residues lying in none of the ten classes are 1, 98281 and 114661, so the three exclusions are not an artefact of a table slip.
- **Family-free brute force.** Every n from 2 to 700 has a solution, including the small class members 41, 61, 81, 91, 111, 121, 211, 241, 481; for example 5/41 = 1/9 + 1/93 + 1/11439. No counterexample found.
- **Lean certificates.** The (a, b, c, d, k) passed to `familyC` in the ten `mod_M_r` theorems agree with the blueprint table.

**The proof, step by step.**
- **Step 1.** n + m is a positive multiple of 5bd, so c ≥ 1. Then am = cmk − bm = c(5b²d + 1) − bm = b(5bdc − m) + c = bn + c > 0, and m > 0 gives a > 0. a + b = ck holds by definition. nk + 1 = 5bdck − (mk − 1) = 5bdck − 5b²d = 5bd(ck − b) = 5abd. These are the hypotheses of case (C) of [[four-families]] (n ≥ 1; a, b, c, d positive; k a natural number). Holds.
- **Step 2.** Ten instances of Step 1, verified above. The table can also be read directly against case (C), since both identities hold identically in t ≥ 0. Holds.
- **Step 3.** A finite table, verified entry by entry; it covers all of E₁ minus the three residues. Holds.
- **Step 4.** If e = n mod L₁ is not in E₁, [[cover-278460]] applies within its hypotheses (n ≥ 2, residue not in E₁). Otherwise e is one of the 36, and e ≡ r (mod M) with M dividing L₁ (130, 170, 255 and 510 all do), so n ≡ r (mod M). Since 0 ≤ r < M, n = Mt + r with t = ⌊n/M⌋ ≥ 0, and Step 2 applies. The case split is exhaustive. Holds.

**Scope.** The proof covers every n ≥ 2 the statement quantifies over. The computations are used only for the finite tables, and the general-t claims are polynomial identities, not samples. The cited statements are used within their hypotheses. The "exactly three ways" count in the Notes is labelled a heuristic there and is not used in the proof.

**Minor remarks, not gaps.**
- Step 1 leaves the reader to supply m > 0 when passing from am > 0 to a > 0.
- The Notes' side claims check out: φ(278460) = 55296, and the three classes are n ≡ 1 (mod 16380) with n mod 17 ∈ {1, 4, 13}.

REASON: Every step holds — Step 1's algebra is correct, both tables verify exactly against an independently rebuilt E₁, the case split is exhaustive, and the Lean theorem `cover_278460_three` literally states the claim.
VERDICT: pass
