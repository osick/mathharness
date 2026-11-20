import FiveOverN.Classes

/-!
# Additions by hand

* `not_solvable_one`: `5/1` is not a sum of three unit fractions. This is why no identity of the
  kind used in `Lemmas.lean` can ever solve a residue class that contains `1`.
* `mod_5_2`: the class `2 mod 5` in one statement (even numbers and `7 mod 10`).
-/

namespace FiveOverN

theorem not_solvable_one : ¬ Solvable 1 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : y * z ≤ x * y * z := by rw [Nat.mul_assoc]; exact Nat.le_mul_of_pos_left _ hx
  have h2 : x * z ≤ x * y * z := by rw [Nat.mul_right_comm]; exact Nat.le_mul_of_pos_right _ hy
  have h3 : x * y ≤ x * y * z := Nat.le_mul_of_pos_right _ hz
  have h4 : 0 < x * y * z := Nat.mul_pos (Nat.mul_pos hx hy) hz
  have h5 : 5 * x * y * z = 5 * (x * y * z) := by simp [Nat.mul_assoc]
  omega

theorem mod_5_2 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · exact mod_2_0 n hn h2
  · exact mod_10_7 n hn (by omega)

end FiveOverN
