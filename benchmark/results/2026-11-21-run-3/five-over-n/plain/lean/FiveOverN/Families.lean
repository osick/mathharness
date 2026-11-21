import FiveOverN.Key

/-!
General (parametric) statements, hand-written in session 3. They are not needed for the residue-class
theorems `mod_M_r`; they are the Lean versions of Statements 5, 6, 9(a), 15 and 16 of `result.md`.
-/

namespace FiveOverN

/-- Type II in one equation: if `(5bcd - 1) a = c n + b`, written `5abcd = c n + b + a`, then
`5/n = 1/(abd) + 1/(acdn) + 1/(bcdn)`. -/
theorem typeII (n a b c d : Nat) (hn : 0 < n) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (h : 5 * a * b * c * d = c * n + b + a) : Solvable n := by
  have ha : 0 < a := Nat.pos_of_ne_zero (by rintro rfl; simp at h; omega)
  refine ⟨a * b * d, a * c * d * n, b * c * d * n, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos ha hb) hd
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hc) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hb hc) hd) hn
  · grind

/-- Type I in one equation: if `5abcd = c + (a + b) n`, then
`5/n = 1/(abdn) + 1/(acd) + 1/(bcd)`. -/
theorem typeI (n a b c d : Nat) (hn : 0 < n) (ha : 0 < a) (hb : 0 < b)
    (h : 5 * a * b * c * d = c + (a + b) * n) : Solvable n := by
  have hp : 0 < (a + b) * n := Nat.mul_pos (by omega) hn
  have hc : 0 < c :=
    Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.mul_zero, Nat.zero_mul] at h; omega)
  have hd : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.mul_zero] at h; omega)
  refine ⟨a * b * d * n, a * c * d, b * c * d, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hb) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos ha hc) hd
  · exact Nat.mul_pos (Nat.mul_pos hb hc) hd
  · grind

/-- Family II3 (Statement 5): if `5bcd - 1` divides `c n + b`, then `n` is solvable. -/
theorem famII3 (n b c d : Nat) (hn : 0 < n) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (h : (c * n + b) % (5 * b * c * d - 1) = 0) : Solvable n := by
  obtain ⟨a, ha⟩ := Nat.dvd_of_mod_eq_zero h
  have h5 : 0 < 5 * b * c * d :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by omega) hb) hc) hd
  obtain ⟨m, hm⟩ : ∃ m, 5 * b * c * d = m + 1 := ⟨5 * b * c * d - 1, by omega⟩
  have hm' : 5 * b * c * d - 1 = m := by omega
  rw [hm'] at ha
  exact typeII n a b c d hn hb hc hd (by grind)

/-- Statement 15: if `n + 1` has a divisor `m ≡ 4 (mod 5)`, then `n` is solvable. -/
theorem solvable_of_dvd_succ (n m : Nat) (hn : 0 < n) (hm : m % 5 = 4)
    (h : (n + 1) % m = 0) : Solvable n := by
  obtain ⟨a, ha⟩ := Nat.dvd_of_mod_eq_zero h
  obtain ⟨d, hd⟩ : ∃ d, m + 1 = 5 * d := ⟨(m + 1) / 5, by omega⟩
  have hd0 : 0 < d := by omega
  exact typeII n a 1 1 d hn (by omega) (by omega) hd0 (by grind)

/-- Family I1 (Statement 6): if `e ∣ a + b` and `5ab ∣ n e + 1`, then `n` is solvable. -/
theorem famI1 (n a b e : Nat) (hn : 0 < n) (h1 : (n * e + 1) % (5 * a * b) = 0)
    (h2 : (a + b) % e = 0) : Solvable n := by
  obtain ⟨d, hd⟩ := Nat.dvd_of_mod_eq_zero h1
  obtain ⟨c, hc⟩ := Nat.dvd_of_mod_eq_zero h2
  exact keyI n a b c d e hn (by grind) (by grind)

/-- Family II-abe (Statement 9(a)): if `e ∣ a + b` and `5ab ∣ n + e`, then `n` is solvable. -/
theorem famIIabe (n a b e : Nat) (hn : 0 < n) (h1 : (n + e) % (5 * a * b) = 0)
    (h2 : (a + b) % e = 0) : Solvable n := by
  obtain ⟨d, hd⟩ := Nat.dvd_of_mod_eq_zero h1
  obtain ⟨c, hc⟩ := Nat.dvd_of_mod_eq_zero h2
  exact keyII n a b c d e hn (by grind) (by grind)

/-- Family II-bde (Statement 9(b)): if `n ≡ -e - 5b²d (mod 5bde)`, then `n` is solvable. -/
theorem famIIbde (n b d e : Nat) (hn : 0 < n)
    (h : (n + e + 5 * b * b * d) % (5 * b * d * e) = 0) : Solvable n := by
  obtain ⟨c, hc⟩ := Nat.dvd_of_mod_eq_zero h
  have hlt : b < c * e := by
    apply Nat.lt_of_not_le
    intro hle
    have h2 : 5 * b * d * (c * e) ≤ 5 * b * d * b := Nat.mul_le_mul_left _ hle
    have e1 : 5 * b * d * (c * e) = n + e + 5 * b * b * d := by grind
    have e2 : 5 * b * d * b = 5 * b * b * d := by grind
    omega
  obtain ⟨a, ha⟩ : ∃ a, c * e = a + b := ⟨c * e - b, by omega⟩
  exact keyII n a b c d e hn (by grind) ha

/-- Families I-bck and I-cdk (Statement 9(c), (d)): if `n + k = 5bcd` and `k ∣ c + b n`, then `n` is
solvable (`x = bcd`, divisors `c` and `b n` of `n x`). -/
theorem famIk (n b c d k : Nat) (hn : 0 < n) (h1 : n + k = 5 * b * c * d)
    (h2 : (c + b * n) % k = 0) : Solvable n := by
  obtain ⟨s, hs⟩ := Nat.dvd_of_mod_eq_zero h2
  exact key n (b * c * d) k s c (b * n) (n * b * d) (c * d) hn (by grind) (by grind) (by grind)
    (by grind)

/-- Family I2 (Statement 7, in the form of family 6 of Statement 11): if `e k = 1 + 5b²d` and
`5bd ∣ n + k`, then `n` is solvable. -/
theorem famI2 (n b d e k : Nat) (hn : 0 < n) (hb : 0 < b) (hek : e * k = 1 + 5 * b * b * d)
    (h : (n + k) % (5 * b * d) = 0) : Solvable n := by
  obtain ⟨c, hc⟩ := Nat.dvd_of_mod_eq_zero h
  have hbn : 0 < b * n := Nat.mul_pos hb hn
  have hlt : b < c * e := by
    apply Nat.lt_of_not_le
    intro hle
    have h2 : c * e * k ≤ b * k := Nat.mul_le_mul_right _ hle
    have e1 : c * e * k = c + b * n + b * k := by grind
    omega
  obtain ⟨a, ha⟩ : ∃ a, c * e = a + b := ⟨c * e - b, by omega⟩
  exact keyI n a b c d e hn (by grind) ha

/-- `n = 1` is not solvable (`5 > 3`). -/
theorem not_solvable_one : ¬ Solvable 1 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : y * z ≤ x * (y * z) := Nat.le_mul_of_pos_left _ hx
  have h2 : x * z ≤ y * (x * z) := Nat.le_mul_of_pos_left _ hy
  have h3 : x * y ≤ z * (x * y) := Nat.le_mul_of_pos_left _ hz
  have hp : 0 < x * (y * z) := Nat.mul_pos hx (Nat.mul_pos hy hz)
  have e1 : 5 * x * y * z = 5 * (x * (y * z)) := by grind
  have e2 : y * (x * z) = x * (y * z) := by grind
  have e3 : z * (x * y) = x * (y * z) := by grind
  omega

end FiveOverN
