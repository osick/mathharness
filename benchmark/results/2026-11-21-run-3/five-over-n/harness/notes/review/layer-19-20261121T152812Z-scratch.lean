import FiveOverN

/-!
Referee scratch for `layer-19`. Written by the referee. Run from `lean/`:

    lake env lean ../notes/review/layer-19-20261121T152812Z-scratch.lean
-/

-- (1) `Solvable` is, by definition, the formula of the problem statement.
example (n : Nat) :
    FiveOverN.Solvable n ↔
      ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- (2) The hypothesis on the residues as I read it from the words of the blueprint, typed by me with lists,
-- is the same proposition as the twenty-two-fold disjunction of `layer_19` (typed here by me as well, with
-- every conjunction in brackets): neither is stronger than the other.
theorem referee_hyp_iff (n : Nat) :
    (n % 19 ∈ [0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18] ∨
      (n % 23, n % 19) ∈
        [(4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7), (12, 2), (12, 7), (12, 10), (12, 12)]) ↔
    (n % 19 = 0 ∨ n % 19 = 3 ∨ n % 19 = 4 ∨ n % 19 = 5 ∨ n % 19 = 6 ∨ n % 19 = 9 ∨ n % 19 = 13 ∨
      n % 19 = 14 ∨ n % 19 = 15 ∨ n % 19 = 16 ∨ n % 19 = 17 ∨ n % 19 = 18 ∨ (n % 23 = 4 ∧ n % 19 = 7) ∨
      (n % 23 = 4 ∧ n % 19 = 10) ∨ (n % 23 = 4 ∧ n % 19 = 11) ∨ (n % 23 = 4 ∧ n % 19 = 12) ∨
      (n % 23 = 6 ∧ n % 19 = 2) ∨ (n % 23 = 6 ∧ n % 19 = 7) ∨ (n % 23 = 12 ∧ n % 19 = 2) ∨
      (n % 23 = 12 ∧ n % 19 = 7) ∨ (n % 23 = 12 ∧ n % 19 = 10) ∨ (n % 23 = 12 ∧ n % 19 = 12)) := by
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq, or_assoc]

-- (2') The statement in my reading, with `Solvable` unfolded: it follows from `FiveOverN.layer_19`.
theorem referee_layer_19 (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
    (hc : n % 19 ∈ [0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18] ∨
      (n % 23, n % 19) ∈
        [(4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7), (12, 2), (12, 7), (12, 10), (12, 12)]) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.layer_19 n hn h ((referee_hyp_iff n).mp hc)

-- (3) Each class theorem has exactly the form of a result of the problem.
example : ∀ n : Nat, 2 ≤ n → n % 19 = 0 → FiveOverN.Solvable n := FiveOverN.mod_19_0
example : ∀ n : Nat, 2 ≤ n → n % 190 = 41 → FiveOverN.Solvable n := FiveOverN.mod_190_41
example : ∀ n : Nat, 2 ≤ n → n % 95 = 61 → FiveOverN.Solvable n := FiveOverN.mod_95_61
example : ∀ n : Nat, 2 ≤ n → n % 95 = 81 → FiveOverN.Solvable n := FiveOverN.mod_95_81
example : ∀ n : Nat, 2 ≤ n → n % 380 = 101 → FiveOverN.Solvable n := FiveOverN.mod_380_101
example : ∀ n : Nat, 2 ≤ n → n % 190 = 161 → FiveOverN.Solvable n := FiveOverN.mod_190_161
example : ∀ n : Nat, 2 ≤ n → n % 380 = 241 → FiveOverN.Solvable n := FiveOverN.mod_380_241
example : ∀ n : Nat, 2 ≤ n → n % 95 = 71 → FiveOverN.Solvable n := FiveOverN.mod_95_71
example : ∀ n : Nat, 2 ≤ n → n % 95 = 91 → FiveOverN.Solvable n := FiveOverN.mod_95_91
example : ∀ n : Nat, 2 ≤ n → n % 190 = 111 → FiveOverN.Solvable n := FiveOverN.mod_190_111
example : ∀ n : Nat, 2 ≤ n → n % 190 = 131 → FiveOverN.Solvable n := FiveOverN.mod_190_131
example : ∀ n : Nat, 2 ≤ n → n % 95 = 56 → FiveOverN.Solvable n := FiveOverN.mod_95_56
example : ∀ n : Nat, 2 ≤ n → n % 4370 = 2971 → FiveOverN.Solvable n := FiveOverN.mod_4370_2971
example : ∀ n : Nat, 2 ≤ n → n % 15295 = 9871 → FiveOverN.Solvable n := FiveOverN.mod_15295_9871
example : ∀ n : Nat, 2 ≤ n → n % 4370 = 3431 → FiveOverN.Solvable n := FiveOverN.mod_4370_3431
example : ∀ n : Nat, 2 ≤ n → n % 8740 = 1361 → FiveOverN.Solvable n := FiveOverN.mod_8740_1361
example : ∀ n : Nat, 2 ≤ n → n % 15295 = 14841 → FiveOverN.Solvable n := FiveOverN.mod_15295_14841
example : ∀ n : Nat, 2 ≤ n → n % 91770 = 13231 → FiveOverN.Solvable n := FiveOverN.mod_91770_13231
example : ∀ n : Nat, 2 ≤ n → n % 170430 = 67471 → FiveOverN.Solvable n := FiveOverN.mod_170430_67471
example : ∀ n : Nat, 2 ≤ n → n % 6555 = 4681 → FiveOverN.Solvable n := FiveOverN.mod_6555_4681
example : ∀ n : Nat, 2 ≤ n → n % 511290 = 273781 → FiveOverN.Solvable n := FiveOverN.mod_511290_273781
example : ∀ n : Nat, 2 ≤ n → n % 8740 = 7441 → FiveOverN.Solvable n := FiveOverN.mod_8740_7441

-- (4) Not vacuous: the least n in scope (case (A), residue 16), and one n for a pair of (B),
-- 108042481 = 1 + 278460 * 388.
example : 2 ≤ 278461 ∧ 278461 % 278460 = 1 ∧ 278461 % 19 = 16 ∧ 278461 % 23 = 0 := by decide
example : 2 ≤ 108042481 ∧ 108042481 % 278460 = 1 ∧ 108042481 % 23 = 4 ∧ 108042481 % 19 = 7 := by
  decide
example : FiveOverN.Solvable 278461 :=
  FiveOverN.layer_19 278461 (by decide) (by decide) (by decide)
example : FiveOverN.Solvable 108042481 :=
  FiveOverN.layer_19 108042481 (by decide) (by decide) (by decide)

-- (5) Axioms.
#print axioms FiveOverN.layer_19
#print axioms referee_hyp_iff
#print axioms referee_layer_19
#print axioms FiveOverN.mod_19_0
#print axioms FiveOverN.mod_190_41
#print axioms FiveOverN.mod_95_61
#print axioms FiveOverN.mod_95_81
#print axioms FiveOverN.mod_380_101
#print axioms FiveOverN.mod_190_161
#print axioms FiveOverN.mod_380_241
#print axioms FiveOverN.mod_95_71
#print axioms FiveOverN.mod_95_91
#print axioms FiveOverN.mod_190_111
#print axioms FiveOverN.mod_190_131
#print axioms FiveOverN.mod_95_56
#print axioms FiveOverN.mod_4370_2971
#print axioms FiveOverN.mod_15295_9871
#print axioms FiveOverN.mod_4370_3431
#print axioms FiveOverN.mod_8740_1361
#print axioms FiveOverN.mod_15295_14841
#print axioms FiveOverN.mod_91770_13231
#print axioms FiveOverN.mod_170430_67471
#print axioms FiveOverN.mod_6555_4681
#print axioms FiveOverN.mod_511290_273781
#print axioms FiveOverN.mod_8740_7441
