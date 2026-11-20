import FiveOverN.Basic

/-!
# Residue classes of solvable numbers

Written by `python3 code/gen_lean.py`; do not edit by hand. One theorem per residue class; each is an
instance of `typeI` or `typeII` with `a`, `b`, `c`, `d` polynomials in `k`, where `n = M k + r`.
Together with `mod_5_0` they cover every residue modulo 278460 except 1.
-/

namespace FiveOverN

/-- Multiples of 2: `5/2 = 1/1 + 1/1 + 1/2`. -/
theorem mod_2_0 (n : Nat) (hn : 2 ≤ n) (h : n % 2 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
  exact ⟨1 * k, 1 * k, 2 * k, by omega, by omega, by omega, by grind⟩

/-- Multiples of 3: `5/3 = 1/1 + 1/2 + 1/6`. -/
theorem mod_3_0 (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 3 * k := ⟨n / 3, by omega⟩
  exact ⟨1 * k, 2 * k, 6 * k, by omega, by omega, by omega, by grind⟩

/-- Multiples of 7: `5/7 = 1/2 + 1/5 + 1/70`. -/
theorem mod_7_0 (n : Nat) (hn : 2 ≤ n) (h : n % 7 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k := ⟨n / 7, by omega⟩
  exact ⟨2 * k, 5 * k, 70 * k, by omega, by omega, by omega, by grind⟩

/-- Multiples of 13: `5/13 = 1/3 + 1/20 + 1/780`. -/
theorem mod_13_0 (n : Nat) (hn : 2 ≤ n) (h : n % 13 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 13 * k := ⟨n / 13, by omega⟩
  exact ⟨3 * k, 20 * k, 780 * k, by omega, by omega, by omega, by grind⟩

/-- Multiples of 17: `5/17 = 1/4 + 1/23 + 1/1564`. -/
theorem mod_17_0 (n : Nat) (hn : 2 ≤ n) (h : n % 17 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 17 * k := ⟨n / 17, by omega⟩
  exact ⟨4 * k, 23 * k, 1564 * k, by omega, by omega, by omega, by grind⟩

/-- Family II.2 with constants (1, 1, 1). -/
theorem mod_4_3 (n : Nat) (hn : 2 ≤ n) (h : n % 4 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 4 * k + 3 := ⟨n / 4, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 1 1 1 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 1, 2). -/
theorem mod_5_2 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 2 := ⟨n / 5, by omega⟩
  clear h hn
  exact typeI _ 1 1 1 (2 * k + 1) (by omega) (by omega) (by grind)

/-- Family I.3 with constants (1, 1, 3). -/
theorem mod_5_3 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 3 := ⟨n / 5, by omega⟩
  clear h hn
  exact typeI _ (3 * k + 2) 1 (1 * k + 1) 1 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 1, 1). -/
theorem mod_5_4 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 4) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 4 := ⟨n / 5, by omega⟩
  clear h hn
  exact typeI _ 1 1 2 (1 * k + 1) (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 2, 1). -/
theorem mod_9_4 (n : Nat) (hn : 2 ≤ n) (h : n % 9 = 4) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 9 * k + 4 := ⟨n / 9, by omega⟩
  clear h hn
  exact typeII _ (2 * k + 1) 1 2 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (2, 1, 1). -/
theorem mod_9_7 (n : Nat) (hn : 2 ≤ n) (h : n % 9 = 7) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 9 * k + 7 := ⟨n / 9, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 2 1 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 3, 1). -/
theorem mod_14_9 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 9) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 14 * k + 9 := ⟨n / 14, by omega⟩
  clear h hn
  exact typeII _ (3 * k + 2) 1 3 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (3, 1, 1). -/
theorem mod_14_11 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 11) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 14 * k + 11 := ⟨n / 14, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 3 1 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 1, 3). -/
theorem mod_14_13 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 13) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 14 * k + 13 := ⟨n / 14, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 1 1 3 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 3, 4). -/
theorem mod_15_11 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 15 * k + 11 := ⟨n / 15, by omega⟩
  clear h hn
  exact typeI _ 1 3 1 (4 * k + 3) (by omega) (by omega) (by grind)

/-- Family II.2 with constants (7, 1, 1). -/
theorem mod_34_27 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 27) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 34 * k + 27 := ⟨n / 34, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 7 1 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 7, 1). -/
theorem mod_34_29 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 29) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 34 * k + 29 := ⟨n / 34, by omega⟩
  clear h hn
  exact typeII _ (7 * k + 6) 1 7 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 1, 7). -/
theorem mod_34_33 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 33) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 34 * k + 33 := ⟨n / 34, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 1 1 7 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 7, 4). -/
theorem mod_35_26 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 26) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 35 * k + 26 := ⟨n / 35, by omega⟩
  clear h hn
  exact typeI _ 1 7 2 (4 * k + 3) (by omega) (by omega) (by grind)

/-- Family I.3 with constants (1, 7, 9). -/
theorem mod_35_31 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 31) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 35 * k + 31 := ⟨n / 35, by omega⟩
  clear h hn
  exact typeI _ (9 * k + 8) 1 (1 * k + 1) 7 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 2, 4). -/
theorem mod_39_19 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 19) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 39 * k + 19 := ⟨n / 39, by omega⟩
  clear h hn
  exact typeII _ (2 * k + 1) 1 2 4 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (8, 1, 1). -/
theorem mod_39_31 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 31) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 39 * k + 31 := ⟨n / 39, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 8 1 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 8, 1). -/
theorem mod_39_34 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 34) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 39 * k + 34 := ⟨n / 39, by omega⟩
  clear h hn
  exact typeII _ (8 * k + 7) 1 8 1 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (2, 1, 4). -/
theorem mod_39_37 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 37) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 39 * k + 37 := ⟨n / 39, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 2 1 4 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (13, 1, 9). -/
theorem mod_65_36 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 36) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 65 * k + 36 := ⟨n / 65, by omega⟩
  clear h hn
  exact typeI _ (9 * k + 5) 13 (1 * k + 2) 1 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 13, 14). -/
theorem mod_65_51 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 51) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 65 * k + 51 := ⟨n / 65, by omega⟩
  clear h hn
  exact typeI _ 1 13 1 (14 * k + 11) (by omega) (by omega) (by grind)

/-- Family I.3 with constants (13, 1, 94). -/
theorem mod_65_56 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 56) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 65 * k + 56 := ⟨n / 65, by omega⟩
  clear h hn
  exact typeI _ (94 * k + 81) 13 (1 * k + 1) 1 (by omega) (by omega) (by grind)

/-- Family I.1 with constants (1, 17, 9). -/
theorem mod_85_66 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 66) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 85 * k + 66 := ⟨n / 85, by omega⟩
  clear h hn
  exact typeI _ 1 17 2 (9 * k + 7) (by omega) (by omega) (by grind)

/-- Family II.1 with constants (1, 17, 2). -/
theorem mod_85_76 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 76) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 85 * k + 76 := ⟨n / 85, by omega⟩
  clear h hn
  exact typeII _ 1 17 2 (1 * k + 1) (by omega) (by omega) (by grind)

/-- Family II.2 with constants (1, 6, 4). -/
theorem mod_119_99 (n : Nat) (hn : 2 ≤ n) (h : n % 119 = 99) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 119 * k + 99 := ⟨n / 119, by omega⟩
  clear h hn
  exact typeII _ (6 * k + 5) 1 6 4 (by omega) (by omega) (by grind)

/-- Family II.2 with constants (6, 1, 4). -/
theorem mod_119_113 (n : Nat) (hn : 2 ≤ n) (h : n % 119 = 113) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 119 * k + 113 := ⟨n / 119, by omega⟩
  clear h hn
  exact typeII _ (1 * k + 1) 6 1 4 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (13, 2, 19). -/
theorem mod_130_41 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 41) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 130 * k + 41 := ⟨n / 130, by omega⟩
  clear h hn
  exact typeI _ (19 * k + 6) 13 (1 * k + 1) 2 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (26, 1, 49). -/
theorem mod_130_61 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 61) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 130 * k + 61 := ⟨n / 130, by omega⟩
  clear h hn
  exact typeI _ (49 * k + 23) 26 (1 * k + 1) 1 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (26, 1, 69). -/
theorem mod_130_81 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 81) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 130 * k + 81 := ⟨n / 130, by omega⟩
  clear h hn
  exact typeI _ (69 * k + 43) 26 (1 * k + 1) 1 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (13, 2, 89). -/
theorem mod_130_111 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 111) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 130 * k + 111 := ⟨n / 130, by omega⟩
  clear h hn
  exact typeI _ (89 * k + 76) 13 (1 * k + 1) 2 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (17, 2, 49). -/
theorem mod_170_111 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 111) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 170 * k + 111 := ⟨n / 170, by omega⟩
  clear h hn
  exact typeI _ (49 * k + 32) 17 (1 * k + 1) 2 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (17, 2, 59). -/
theorem mod_170_121 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 121) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 170 * k + 121 := ⟨n / 170, by omega⟩
  clear h hn
  exact typeI _ (59 * k + 42) 17 (1 * k + 1) 2 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (51, 1, 14). -/
theorem mod_255_91 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 91) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 255 * k + 91 := ⟨n / 255, by omega⟩
  clear h hn
  exact typeI _ (14 * k + 5) 51 (1 * k + 4) 1 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (51, 1, 929). -/
theorem mod_255_241 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 241) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 255 * k + 241 := ⟨n / 255, by omega⟩
  clear h hn
  exact typeI _ (929 * k + 878) 51 (1 * k + 1) 1 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (17, 6, 29). -/
theorem mod_510_211 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 211) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 510 * k + 211 := ⟨n / 510, by omega⟩
  clear h hn
  exact typeI _ (29 * k + 12) 17 (1 * k + 1) 6 (by omega) (by omega) (by grind)

/-- Family I.3 with constants (17, 6, 299). -/
theorem mod_510_481 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 481) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 510 * k + 481 := ⟨n / 510, by omega⟩
  clear h hn
  exact typeI _ (299 * k + 282) 17 (1 * k + 1) 6 (by omega) (by omega) (by grind)

/-- Family I.4 with constants (1, 7, 34, 13). -/
theorem mod_1190_421 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 421) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 1190 * k + 421 := ⟨n / 1190, by omega⟩
  clear h hn
  exact typeI _ (1190 * k * k + 876 * k + 161) (34 * k + 13) 1 7 (by omega) (by omega) (by grind)

/-- Family I.4 with constants (1, 7, 34, 21). -/
theorem mod_1190_701 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 701) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 1190 * k + 701 := ⟨n / 1190, by omega⟩
  clear h hn
  exact typeI _ (1190 * k * k + 1436 * k + 433) (34 * k + 21) 1 7 (by omega) (by omega) (by grind)

end FiveOverN
