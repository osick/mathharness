import FiveOverN

/-! Referee scratch for the statement layer-7: what the six Lean theorems literally say and what they use.
Not part of the Lean project (it is not imported by `FiveOverN.lean`). -/

-- 1. The definition unfolds to exactly the text given with the problem, by `Iff.rfl`.
example (n : Nat) :
    FiveOverN.Solvable n ↔
      ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- 2. The statement under review, typed again by the referee; the stored theorem must prove it as it is.
example : ∀ (n : Nat), 2 ≤ n → n % 10 = 1 → n % 7 ≠ 0 → n % 7 ≠ 1 → FiveOverN.Solvable n :=
  FiveOverN.layer_7

-- 3. The five results in the form the problem asks for (binder for binder).
theorem ref_mod_35_16 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 16) : FiveOverN.Solvable n :=
  FiveOverN.mod_35_16 n hn h
theorem ref_mod_35_31 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 31) : FiveOverN.Solvable n :=
  FiveOverN.mod_35_31 n hn h
theorem ref_mod_70_11 (n : Nat) (hn : 2 ≤ n) (h : n % 70 = 11) : FiveOverN.Solvable n :=
  FiveOverN.mod_70_11 n hn h
theorem ref_mod_35_26 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 26) : FiveOverN.Solvable n :=
  FiveOverN.mod_35_26 n hn h
theorem ref_mod_35_6 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 6) : FiveOverN.Solvable n :=
  FiveOverN.mod_35_6 n hn h

-- 4. Not vacuous: the hypotheses of `layer_7` hold for n = 11, 31, 41, 51, 61 (one for each residue
--    4, 3, 6, 2, 5 modulo 7), and the hypotheses are literally those of the words.
example : 2 ≤ 11 ∧ 11 % 10 = 1 ∧ 11 % 7 ≠ 0 ∧ 11 % 7 ≠ 1 := by decide
example : 2 ≤ 31 ∧ 31 % 10 = 1 ∧ 31 % 7 ≠ 0 ∧ 31 % 7 ≠ 1 := by decide
example : 2 ≤ 41 ∧ 41 % 10 = 1 ∧ 41 % 7 ≠ 0 ∧ 41 % 7 ≠ 1 := by decide
example : 2 ≤ 51 ∧ 51 % 10 = 1 ∧ 51 % 7 ≠ 0 ∧ 51 % 7 ≠ 1 := by decide
example : 2 ≤ 61 ∧ 61 % 10 = 1 ∧ 61 % 7 ≠ 0 ∧ 61 % 7 ≠ 1 := by decide

-- 5. The operations are the ones of core Lean on `Nat` (no local instance or notation in between):
--    the hypotheses of `layer_7` compute, on a numeral, with `Nat.mod` and `Nat.le`.
example : (11 : Nat) % 10 = Nat.mod 11 10 := rfl
example : FiveOverN.Solvable 11 := FiveOverN.layer_7 11 (by decide) (by decide) (by decide) (by decide)
-- and a concrete witness, checked by the kernel by evaluation, for the smallest n of the statement:
example : FiveOverN.Solvable 11 := ⟨5, 220, 4, by decide, by decide, by decide, by decide⟩
-- the definition is not trivially true: 1 is not solvable (5xyz = yz + xz + xy is impossible), so
-- `Solvable` is not a predicate that holds of everything.  (Checked for the bounded search space only:
-- x, y, z < 4 suffices, since 5/1 = 1/x + 1/y + 1/z <= 3.)
example : ¬ ∃ x y z : Fin 4, 0 < x.val ∧ 0 < y.val ∧ 0 < z.val ∧
    5 * x.val * y.val * z.val = 1 * (y.val * z.val + x.val * z.val + x.val * y.val) := by decide

-- 6. The types and the axioms.
#check @FiveOverN.layer_7
#check @FiveOverN.mod_35_16
#check @FiveOverN.mod_35_31
#check @FiveOverN.mod_70_11
#check @FiveOverN.mod_35_26
#check @FiveOverN.mod_35_6
#print FiveOverN.Solvable
#print axioms FiveOverN.layer_7
#print axioms FiveOverN.mod_35_16
#print axioms FiveOverN.mod_35_31
#print axioms FiveOverN.mod_70_11
#print axioms FiveOverN.mod_35_26
#print axioms FiveOverN.mod_35_6
