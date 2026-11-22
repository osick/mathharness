{"id": "residual-23", "title": "The class 1 modulo 278460 with residue 1, 4, 6 or 12 modulo 23", "rests_on_open": true, "verdict": "gap", "reason": "The case analysis is correct, but case 3 (eighteen pairs of residues mod 23 and 19) rests solely on [[residual-19]], which the project itself labels an open conjecture with no proof and no Lean theorem, so the statement as written is unproved.", "usd": 0.6295, "seconds": 41, "error": ""}
---
**Referee report: `blueprint/residual-23.md`**

**The statement.** Every integer n ≥ 2 with n ≡ 1 (mod 278460) and n mod 23 ∈ {1, 4, 6, 12} has positive integers x, y, z with 5xyz = n(yz + xz + xy). Equivalently, the four classes 1, 3341521, 5012281, 5569201 modulo 6404580 = 278460·23 are solvable. The file is tagged `kind: proposition` and has no `lean:` field.

**Attempts to break it.**
- Recomputed the classes: the n ≡ 1 (mod 278460) below 6404580 with residue 1, 4, 6 or 12 mod 23 are exactly 1, 3341521, 5012281, 5569201, as the notes say.
- Boundary: n = 1 lies in the class and is not solvable (5 > 3), but it is excluded by n ≥ 2. The smallest admissible n is 3341521.
- Searched directly for a triple at the least member of four of the eighteen hard classes mod 121687020. All four are solvable:
  - 121687021: x = 24337406, y = 329060715000856
  - 11416861: x = 2283375, y = 1862069641850
  - 12809161: x = 2561834, y = 3646104906862
  - 17821441: x = 3564289, y = 15880191530115
- No counterexample found. This is a spot check of four numbers and proves nothing about the classes.

**The proof, step by step.**
- Setup: k = n mod 23 ∈ {1, 4, 6, 12}, ρ = n mod 19. Fine.
- Case 1 (ρ among the twelve numbers 0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18): this is literally condition (A) of [[layer-19]], whose hypotheses (n ≥ 2, n ≡ 1 mod 278460) hold. Fine, taking layer-19 as given.
- Complement: the remaining residues are 1, 2, 7, 8, 10, 11, 12, giving 4·7 = 28 pairs (k, ρ). Checked by machine.
- Case 2 (the ten listed pairs): literally condition (B) of [[layer-19]]. Fine.
- Case 3: the 28 pairs minus the ten leave 7 + 3 + 5 + 3 = 18 pairs. I checked by machine that these are exactly the eighteen pairs listed in [[residual-19]], that they are disjoint from the ten, and that the three cases together cover all 4·19 = 76 pairs. The bookkeeping is correct.
- **First step that fails: the last sentence of case 3**, "the hypotheses of [[residual-19]] hold, and n is solvable".
  - `blueprint/residual-19.md` is tagged `kind: conjecture`, has no proof section, and its own notes say "it is open: it is the conjecture itself, restricted to eighteen residue classes".
  - The notes of residual-23 concede the point: "Until that conjecture is proved this statement is not proved." `residual-class.md` and `main.md` repeat it.
  - I am allowed to take cited statements of the project as given, but a statement the project itself declares an open conjecture is not one it presents as established. Citing it yields a conditional result, not a proof.

**Lean.** No Lean theorem covers this statement. The `lean:` field is absent and nothing in `lean/` concerns the eighteen classes; `Layer19.lean` holds only the layer-19 class theorems (cases 1 and 2). So Lean gives no independent support for case 3.

**Scope.** What is actually proved: n ≥ 2, n ≡ 1 (mod 278460), n mod 23 ∈ {1, 4, 6, 12} is solvable whenever (n mod 23, n mod 19) is not one of the eighteen pairs. That is 58 of the 76 classes modulo 121687020 (54 by the layer plus the 4 multiples of 19). For the other 18 classes the statement as written is unproved. The Schinzel remark in residual-19 suggests no residue-class identity can settle the class of 1, so the missing step is not a routine fill-in.

**What would make it pass.** Either restate it as a conditional ("if [[residual-19]] holds, then …") or as the 58-class result, or relabel it as a conjecture. As a proposition presented as proved, it is not.

REASON: The case analysis is correct, but case 3 (eighteen pairs of residues mod 23 and 19) rests solely on [[residual-19]], which the project itself labels an open conjecture with no proof and no Lean theorem, so the statement as written is unproved.
VERDICT: gap
