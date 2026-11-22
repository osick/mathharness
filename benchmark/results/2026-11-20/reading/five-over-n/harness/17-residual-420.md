{"id": "residual-420", "title": "Every n congruent to 1 modulo 420 is solvable", "rests_on_open": true, "verdict": "pass", "reason": "The exhaustive split on n mod 278460 ∈ E₁ is valid and the hypotheses of `cover-278460` and `residual-278460` are met exactly, so the statement follows from what it cites, but only conditionally, since `residual-278460` rests on the unproved conjecture `residual-fourteen-608435100`.", "usd": 1.9964, "seconds": 219, "error": ""}
---
**Referee report: `blueprint/residual-420.md`**

**Statement.** Every integer n ≥ 2 with n ≡ 1 (mod 420) has positive integers x, y, z with 5xyz = n(yz + xz + xy). It has no `lean:` field, so it rests on its written proof alone. This class is exactly what `cover-420` leaves over, i.e. the open core of the problem.

**What I tried in order to break it**
- **Boundary.** n = 1 is in the class and is not solvable (1/x + 1/y + 1/z ≤ 3 < 5). The statement excludes it with n ≥ 2, and both cited statements carry the same n ≥ 2. The first member is 421.
- **Exact search.** For all 4761 values n ≡ 1 (mod 420) with 421 ≤ n < 2·10⁶ I found an exact solution, each checked in integers; x is never more than 8 above n/5. Example: 5/421 = 1/86 + 1/4023 + 1/145656738.
- **Members of the classes the project calls open.** Solutions exist for 278461, 556921, 6404581, 32022901, 608435101, 1216870201, 95233321 and 581981401. Example: 5/278461 = 1/55693 + 1/3877085145 + 1/4966309568551155.
- No counterexample. This shows nothing beyond the n enumerated.
- **The set E₁.** It has 39 distinct residues below 278460, all ≡ 1 (mod 420) and coprime to 278460. It equals the set described by congruences in `leftover-278460`, which I recomputed.
- **Lean read-back.** `FiveOverN.cover_278460` literally says: n ≥ 2 and 39 hypotheses `n % 278460 ≠ e` imply `Solvable n`. Its 39 values of e are exactly E₁, so it matches `cover-278460` as cited and is not vacuous.
- **The split is real.** Of the 663 residues ≡ 1 (mod 420) modulo 278460, 624 lie in one of the 24 covering classes and the remaining 39 are exactly E₁.
- **Citation graph.** It is acyclic. The closure of `residual-420` has 20 nodes; neither `residual-278460` nor anything below it cites `residual-420` or `main`.
- **Lean side.** There is no `mod_420_1`, `mod_278460_1` or any "residual" theorem in `lean/`, so the Lean project does not claim this class.

**The proof, step by step**
1. Fix n ≥ 2 with n ≡ 1 (mod 420) and put ρ = n mod 278460. Either ρ ∉ E₁ or ρ ∈ E₁; membership in a finite list is decidable and the split is exhaustive. Holds.
2. If ρ ∉ E₁, `cover-278460` applies: its hypotheses are exactly n ≥ 2 and ρ ∉ E₁. Holds.
3. If ρ ∈ E₁, `residual-278460` applies: its hypotheses are exactly n ≥ 2 and ρ ∈ E₁. Holds.
4. Both cited statements use the same E₁ and conclude "solvable" in the same sense. The hypothesis n ≡ 1 (mod 420) is never used, which is harmless. Holds.

Every step holds. Under the rule that cited project statements are taken as given, the deduction is complete.

**Finding that matters more than the verdict: the statement is conditional, not proved.**
- The second branch rests on a chain of case splits: `residual-278460` → `residual-three-278460` → `residual-one-278460` → `residual-6404580` → `residual-32022900` → `residual-608435100` → `residual-fourteen-608435100`.
- The last link is `kind: conjecture` and has no proof. It asserts solvability for fourteen residue classes modulo 608435100 and contains the class of 1.
- So `residual-420` is as open as that conjecture. Given `cover-278460`, it is also equivalent to the statement it cites: it trivially implies `residual-278460`, since every element of E₁ is ≡ 1 (mod 420).
- The file's own Notes say this ("the open problem itself"), and `main.md` says the route "proves nothing new by itself".
- The pass below certifies the reduction step only. It must not be counted as an unconditional result for the class 1 mod 420. Whether the six intermediate links hold is for their referees; I only read that each is a two-case split.

**Minor, not a gap.** The Notes are stale: they say the chain ends at "the single class 1 mod 278460", but it now continues to fourteen classes modulo 608435100. Labelling this node `theorem` with no "conditional" marker invites misreading; the statement or title should say it is conditional on `residual-fourteen-608435100`.

REASON: The exhaustive split on n mod 278460 ∈ E₁ is valid and the hypotheses of `cover-278460` and `residual-278460` are met exactly, so the statement follows from what it cites, but only conditionally, since `residual-278460` rests on the unproved conjecture `residual-fourteen-608435100`.
VERDICT: pass
