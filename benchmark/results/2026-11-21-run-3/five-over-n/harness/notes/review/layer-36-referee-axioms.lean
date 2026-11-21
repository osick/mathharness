import FiveOverN

/-! Referee's check for layer-36: the five declarations have exactly the stated types
(each `example` fails to elaborate otherwise), and the axioms each depends on. -/

-- The statement, written out by the referee in the root namespace, with the definition of
-- `Solvable` unfolded by hand and `Nat.gcd` the one of core Lean.
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 1 → _root_.Nat.gcd n 6 = 1 → n % 36 ≠ 1 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.layer_36

example : ∀ (n : Nat), 2 ≤ n → n % 15 = 11 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.mod_15_11

example : ∀ (n : Nat), 2 ≤ n → n % 20 = 11 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.mod_20_11

example : ∀ (n : Nat), 2 ≤ n → n % 45 = 31 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.mod_45_31

example : ∀ (n : Nat), 2 ≤ n → n % 45 = 16 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.mod_45_16

-- The exact form the problem asks for (binder names as in PROBLEM.md).
example (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : FiveOverN.Solvable n := FiveOverN.mod_15_11 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 20 = 11) : FiveOverN.Solvable n := FiveOverN.mod_20_11 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 45 = 31) : FiveOverN.Solvable n := FiveOverN.mod_45_31 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 45 = 16) : FiveOverN.Solvable n := FiveOverN.mod_45_16 n hn h

#eval Lean.versionString
#check @FiveOverN.layer_36
#check @FiveOverN.mod_15_11
#check @FiveOverN.mod_20_11
#check @FiveOverN.mod_45_31
#check @FiveOverN.mod_45_16
#print FiveOverN.Solvable

#print axioms FiveOverN.layer_36
#print axioms FiveOverN.mod_15_11
#print axioms FiveOverN.mod_20_11
#print axioms FiveOverN.mod_45_31
#print axioms FiveOverN.mod_45_16

-- `Nat.gcd` is the usual gcd (sanity), including its edge value gcd(0, 6) = 6.
example : Nat.gcd 12 18 = 6 ∧ Nat.gcd 0 6 = 6 ∧ Nat.gcd 35 6 = 1 := by decide

-- Not vacuous: the hypotheses of `layer_36` hold at n = 11, 31, 61 and at 421
-- (421 = 45 * 9 + 16, prime, 1 mod 4, 1 mod 3: the class 16 mod 45 and no other).
example : (2 ≤ 11 ∧ 11 % 5 = 1 ∧ Nat.gcd 11 6 = 1 ∧ 11 % 36 ≠ 1) := by decide
example : (2 ≤ 31 ∧ 31 % 5 = 1 ∧ Nat.gcd 31 6 = 1 ∧ 31 % 36 ≠ 1) := by decide
example : (2 ≤ 61 ∧ 61 % 5 = 1 ∧ Nat.gcd 61 6 = 1 ∧ 61 % 36 ≠ 1) := by decide
example : (2 ≤ 421 ∧ 421 % 5 = 1 ∧ Nat.gcd 421 6 = 1 ∧ 421 % 36 ≠ 1) := by decide

-- The edge of the definition: 0 is not solvable, so `Solvable` is not trivially true.
example : ¬ FiveOverN.Solvable 0 := by
  intro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega

-- An explicit instance of the conclusion, by kernel computation: 5/11 = 1/3 + 1/33 + 1/11.
example : 5 * 3 * 33 * 11 = 11 * (33 * 11 + 3 * 11 + 3 * 33) := by decide
