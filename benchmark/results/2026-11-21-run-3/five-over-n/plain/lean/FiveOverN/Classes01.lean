import FiveOverN.Key

namespace FiveOverN

theorem mod_2_0 (n : Nat) (hn : 2 ≤ n) (h : n % 2 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
  exact ⟨1 * k, 1 * k, 2 * k, by omega, by omega, by omega, by grind⟩

theorem mod_3_0 (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 3 * k := ⟨n / 3, by omega⟩
  exact ⟨1 * k, 2 * k, 6 * k, by omega, by omega, by omega, by grind⟩

theorem mod_7_0 (n : Nat) (hn : 2 ≤ n) (h : n % 7 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k := ⟨n / 7, by omega⟩
  exact ⟨2 * k, 5 * k, 70 * k, by omega, by omega, by omega, by grind⟩

theorem mod_11_0 (n : Nat) (hn : 2 ≤ n) (h : n % 11 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 11 * k := ⟨n / 11, by omega⟩
  exact ⟨3 * k, 9 * k, 99 * k, by omega, by omega, by omega, by grind⟩

theorem mod_13_0 (n : Nat) (hn : 2 ≤ n) (h : n % 13 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 13 * k := ⟨n / 13, by omega⟩
  exact ⟨3 * k, 20 * k, 780 * k, by omega, by omega, by omega, by grind⟩

theorem mod_17_0 (n : Nat) (hn : 2 ≤ n) (h : n % 17 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 17 * k := ⟨n / 17, by omega⟩
  exact ⟨4 * k, 23 * k, 1564 * k, by omega, by omega, by omega, by grind⟩

theorem mod_19_0 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 19 * k := ⟨n / 19, by omega⟩
  exact ⟨4 * k, 77 * k, 5852 * k, by omega, by omega, by omega, by grind⟩

theorem mod_23_0 (n : Nat) (hn : 2 ≤ n) (h : n % 23 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 23 * k := ⟨n / 23, by omega⟩
  exact ⟨5 * k, 58 * k, 6670 * k, by omega, by omega, by omega, by grind⟩

theorem mod_29_0 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 29 * k := ⟨n / 29, by omega⟩
  exact ⟨6 * k, 175 * k, 30450 * k, by omega, by omega, by omega, by grind⟩

theorem mod_31_0 (n : Nat) (hn : 2 ≤ n) (h : n % 31 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 31 * k := ⟨n / 31, by omega⟩
  exact ⟨7 * k, 56 * k, 1736 * k, by omega, by omega, by omega, by grind⟩

theorem mod_37_0 (n : Nat) (hn : 2 ≤ n) (h : n % 37 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 37 * k := ⟨n / 37, by omega⟩
  exact ⟨8 * k, 99 * k, 29304 * k, by omega, by omega, by omega, by grind⟩

theorem mod_41_0 (n : Nat) (hn : 2 ≤ n) (h : n % 41 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 41 * k := ⟨n / 41, by omega⟩
  exact ⟨9 * k, 93 * k, 11439 * k, by omega, by omega, by omega, by grind⟩

theorem mod_43_0 (n : Nat) (hn : 2 ≤ n) (h : n % 43 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 43 * k := ⟨n / 43, by omega⟩
  exact ⟨9 * k, 194 * k, 75078 * k, by omega, by omega, by omega, by grind⟩

theorem mod_47_0 (n : Nat) (hn : 2 ≤ n) (h : n % 47 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 47 * k := ⟨n / 47, by omega⟩
  exact ⟨10 * k, 157 * k, 73790 * k, by omega, by omega, by omega, by grind⟩

theorem mod_4_3 (n : Nat) (hn : 2 ≤ n) (h : n % 4 = 3) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4 * t + 3 := ⟨n / 4, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_5_2 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5 * t + 2 := ⟨n / 5, by omega⟩
  exact keyI _ 1 1 1 (2 * t + 1) 2 (by omega) (by omega) (by omega)

theorem mod_5_3 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 3) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5 * t + 3 := ⟨n / 5, by omega⟩
  exact keyI _ (3 * t + 2) 1 (1 * t + 1) 1 3 (by omega) (by omega) (by omega)

theorem mod_5_4 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 4) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5 * t + 4 := ⟨n / 5, by omega⟩
  exact keyI _ 1 1 2 (1 * t + 1) 1 (by omega) (by omega) (by omega)

theorem mod_9_4 (n : Nat) (hn : 2 ≤ n) (h : n % 9 = 4) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9 * t + 4 := ⟨n / 9, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_9_7 (n : Nat) (hn : 2 ≤ n) (h : n % 9 = 7) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9 * t + 7 := ⟨n / 9, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 1 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_14_9 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 9) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14 * t + 9 := ⟨n / 14, by omega⟩
  exact keyII _ (3 * t + 2) 1 3 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_14_11 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14 * t + 11 := ⟨n / 14, by omega⟩
  exact keyII _ (1 * t + 1) 3 1 1 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_14_13 (n : Nat) (hn : 2 ≤ n) (h : n % 14 = 13) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14 * t + 13 := ⟨n / 14, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 3 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_15_11 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15 * t + 11 := ⟨n / 15, by omega⟩
  exact keyI _ 1 3 1 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_19_9 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 9) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19 * t + 9 := ⟨n / 19, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19_14 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 14) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19 * t + 14 := ⟨n / 19, by omega⟩
  exact keyII _ (4 * t + 3) 1 4 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19_15 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 15) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19 * t + 15 := ⟨n / 19, by omega⟩
  exact keyII _ (1 * t + 1) 4 1 1 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_19_17 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 17) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19 * t + 17 := ⟨n / 19, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 2 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_19_18 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 18) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19 * t + 18 := ⟨n / 19, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 4 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_25_11 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25 * t + 11 := ⟨n / 25, by omega⟩
  exact keyI _ (9 * t + 4) 5 (1 * t + 1) 1 9 (by omega) (by omega) (by omega)

theorem mod_25_16 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 16) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25 * t + 16 := ⟨n / 25, by omega⟩
  exact keyI _ (14 * t + 9) 5 (1 * t + 1) 1 14 (by omega) (by omega) (by omega)

theorem mod_29_9 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 9) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 9 := ⟨n / 29, by omega⟩
  exact keyII _ (3 * t + 1) 2 3 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_29_13 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 13) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 13 := ⟨n / 29, by omega⟩
  exact keyII _ (2 * t + 1) 3 2 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_29_14 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 14) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 14 := ⟨n / 29, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_29_19 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 19) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 19 := ⟨n / 29, by omega⟩
  exact keyII _ (3 * t + 2) 1 3 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_29_23 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 23) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 23 := ⟨n / 29, by omega⟩
  exact keyII _ (1 * t + 1) 6 1 1 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_29_24 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 24) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 24 := ⟨n / 29, by omega⟩
  exact keyII _ (6 * t + 5) 1 6 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_29_26 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 26) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 26 := ⟨n / 29, by omega⟩
  exact keyII _ (1 * t + 1) 3 1 2 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_29_27 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 27) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 27 := ⟨n / 29, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 3 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_29_28 (n : Nat) (hn : 2 ≤ n) (h : n % 29 = 28) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29 * t + 28 := ⟨n / 29, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 6 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_34_27 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 27) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34 * t + 27 := ⟨n / 34, by omega⟩
  exact keyII _ (1 * t + 1) 7 1 1 (1 * t + 8) (by omega) (by omega) (by omega)

theorem mod_34_29 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 29) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34 * t + 29 := ⟨n / 34, by omega⟩
  exact keyII _ (7 * t + 6) 1 7 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_34_33 (n : Nat) (hn : 2 ≤ n) (h : n % 34 = 33) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34 * t + 33 := ⟨n / 34, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 7 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_35_26 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 26) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35 * t + 26 := ⟨n / 35, by omega⟩
  exact keyI _ 1 7 2 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_35_31 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35 * t + 31 := ⟨n / 35, by omega⟩
  exact keyI _ (9 * t + 8) 1 (1 * t + 1) 7 9 (by omega) (by omega) (by omega)

theorem mod_39_19 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 19) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39 * t + 19 := ⟨n / 39, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_39_31 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39 * t + 31 := ⟨n / 39, by omega⟩
  exact keyII _ (1 * t + 1) 8 1 1 (1 * t + 9) (by omega) (by omega) (by omega)

theorem mod_39_34 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 34) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39 * t + 34 := ⟨n / 39, by omega⟩
  exact keyII _ (8 * t + 7) 1 8 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_39_37 (n : Nat) (hn : 2 ≤ n) (h : n % 39 = 37) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39 * t + 37 := ⟨n / 39, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 4 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_44_29 (n : Nat) (hn : 2 ≤ n) (h : n % 44 = 29) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44 * t + 29 := ⟨n / 44, by omega⟩
  exact keyII _ (3 * t + 2) 1 3 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_44_41 (n : Nat) (hn : 2 ≤ n) (h : n % 44 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44 * t + 41 := ⟨n / 44, by omega⟩
  exact keyII _ (1 * t + 1) 3 1 3 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_49_22 (n : Nat) (hn : 2 ≤ n) (h : n % 49 = 22) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 49 * t + 22 := ⟨n / 49, by omega⟩
  exact keyII _ (2 * t + 1) 5 2 1 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_49_29 (n : Nat) (hn : 2 ≤ n) (h : n % 49 = 29) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 49 * t + 29 := ⟨n / 49, by omega⟩
  exact keyII _ (5 * t + 3) 2 5 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_65_36 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 36) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 36 := ⟨n / 65, by omega⟩
  exact keyI _ (9 * t + 5) 13 (1 * t + 2) 1 9 (by omega) (by omega) (by omega)

theorem mod_65_51 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 51) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 51 := ⟨n / 65, by omega⟩
  exact keyI _ 1 13 1 (14 * t + 11) 14 (by omega) (by omega) (by omega)

theorem mod_65_56 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 56) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 56 := ⟨n / 65, by omega⟩
  exact keyI _ (94 * t + 81) 13 (1 * t + 1) 1 94 (by omega) (by omega) (by omega)

theorem mod_69_31 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 31 := ⟨n / 69, by omega⟩
  exact keyII _ (2 * t + 1) 7 2 1 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_69_34 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 34) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 34 := ⟨n / 69, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 7 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_69_49 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 49) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 49 := ⟨n / 69, by omega⟩
  exact keyII _ (7 * t + 5) 2 7 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_69_55 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 55) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 55 := ⟨n / 69, by omega⟩
  exact keyII _ (1 * t + 1) 14 1 1 (1 * t + 15) (by omega) (by omega) (by omega)

theorem mod_69_64 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 64) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 64 := ⟨n / 69, by omega⟩
  exact keyII _ (14 * t + 13) 1 14 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_69_67 (n : Nat) (hn : 2 ≤ n) (h : n % 69 = 67) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69 * t + 67 := ⟨n / 69, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 7 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_74_23 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 23) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 23 := ⟨n / 74, by omega⟩
  exact keyII _ (3 * t + 1) 5 3 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_74_29 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 29) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 29 := ⟨n / 74, by omega⟩
  exact keyII _ (5 * t + 2) 3 5 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_74_49 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 49) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 49 := ⟨n / 74, by omega⟩
  exact keyII _ (3 * t + 2) 1 3 5 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_74_59 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 59) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 59 := ⟨n / 74, by omega⟩
  exact keyII _ (5 * t + 4) 1 5 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_74_69 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 69) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 69 := ⟨n / 74, by omega⟩
  exact keyII _ (15 * t + 14) 1 15 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_74_71 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 71) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 71 := ⟨n / 74, by omega⟩
  exact keyII _ (1 * t + 1) 3 1 5 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_74_73 (n : Nat) (hn : 2 ≤ n) (h : n % 74 = 73) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 74 * t + 73 := ⟨n / 74, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 15 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_85_66 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 66) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 85 * t + 66 := ⟨n / 85, by omega⟩
  exact keyI _ 1 17 2 (9 * t + 7) 9 (by omega) (by omega) (by omega)

theorem mod_94_75 (n : Nat) (hn : 2 ≤ n) (h : n % 94 = 75) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94 * t + 75 := ⟨n / 94, by omega⟩
  exact keyII _ (1 * t + 1) 19 1 1 (1 * t + 20) (by omega) (by omega) (by omega)

theorem mod_94_89 (n : Nat) (hn : 2 ≤ n) (h : n % 94 = 89) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94 * t + 89 := ⟨n / 94, by omega⟩
  exact keyII _ (19 * t + 18) 1 19 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_94_93 (n : Nat) (hn : 2 ≤ n) (h : n % 94 = 93) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94 * t + 93 := ⟨n / 94, by omega⟩
  exact keyII _ (1 * t + 1) 1 1 19 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_95_61 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 61 := ⟨n / 95, by omega⟩
  exact keyI _ (14 * t + 9) 19 (1 * t + 2) 1 14 (by omega) (by omega) (by omega)

theorem mod_95_81 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 81) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 81 := ⟨n / 95, by omega⟩
  exact keyI _ (129 * t + 110) 19 (1 * t + 1) 1 129 (by omega) (by omega) (by omega)

theorem mod_110_61 (n : Nat) (hn : 2 ≤ n) (h : n % 110 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 110 * t + 61 := ⟨n / 110, by omega⟩
  exact keyI _ (9 * t + 5) 22 (1 * t + 3) 1 9 (by omega) (by omega) (by omega)

theorem mod_110_101 (n : Nat) (hn : 2 ≤ n) (h : n % 110 = 101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 110 * t + 101 := ⟨n / 110, by omega⟩
  exact keyI _ (269 * t + 247) 22 (1 * t + 1) 1 269 (by omega) (by omega) (by omega)

theorem mod_115_51 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 51) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 51 := ⟨n / 115, by omega⟩
  exact keyI _ (9 * t + 4) 23 (1 * t + 3) 1 9 (by omega) (by omega) (by omega)

theorem mod_115_61 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 61 := ⟨n / 115, by omega⟩
  exact keyI _ (49 * t + 26) 23 (1 * t + 1) 1 49 (by omega) (by omega) (by omega)

theorem mod_115_66 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 66) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 66 := ⟨n / 115, by omega⟩
  exact keyI _ (54 * t + 31) 23 (1 * t + 1) 1 54 (by omega) (by omega) (by omega)

theorem mod_115_86 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 86) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 86 := ⟨n / 115, by omega⟩
  exact keyI _ 1 23 6 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_115_91 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 91 := ⟨n / 115, by omega⟩
  exact keyI _ 1 23 1 (24 * t + 19) 24 (by omega) (by omega) (by omega)

theorem mod_115_106 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 106 := ⟨n / 115, by omega⟩
  exact keyI _ (294 * t + 271) 23 (1 * t + 1) 1 294 (by omega) (by omega) (by omega)

theorem mod_115_111 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 111 := ⟨n / 115, by omega⟩
  exact keyI _ (29 * t + 28) 1 (1 * t + 1) 23 29 (by omega) (by omega) (by omega)

theorem mod_119_99 (n : Nat) (hn : 2 ≤ n) (h : n % 119 = 99) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119 * t + 99 := ⟨n / 119, by omega⟩
  exact keyII _ (6 * t + 5) 1 6 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_119_113 (n : Nat) (hn : 2 ≤ n) (h : n % 119 = 113) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119 * t + 113 := ⟨n / 119, by omega⟩
  exact keyII _ (1 * t + 1) 6 1 4 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_129_58 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 58) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 58 := ⟨n / 129, by omega⟩
  exact keyII _ (2 * t + 1) 13 2 1 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_129_64 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 64) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 64 := ⟨n / 129, by omega⟩
  exact keyII _ (2 * t + 1) 1 2 13 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_129_103 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 103) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 103 := ⟨n / 129, by omega⟩
  exact keyII _ (1 * t + 1) 26 1 1 (1 * t + 27) (by omega) (by omega) (by omega)

theorem mod_129_109 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 109) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 109 := ⟨n / 129, by omega⟩
  exact keyII _ (13 * t + 11) 2 13 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_129_124 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 124) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 124 := ⟨n / 129, by omega⟩
  exact keyII _ (26 * t + 25) 1 26 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_129_127 (n : Nat) (hn : 2 ≤ n) (h : n % 129 = 127) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 129 * t + 127 := ⟨n / 129, by omega⟩
  exact keyII _ (1 * t + 1) 2 1 13 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_130_41 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 41 := ⟨n / 130, by omega⟩
  exact keyI _ (19 * t + 6) 13 (1 * t + 1) 2 19 (by omega) (by omega) (by omega)

theorem mod_130_61 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 61 := ⟨n / 130, by omega⟩
  exact keyI _ (49 * t + 23) 26 (1 * t + 1) 1 49 (by omega) (by omega) (by omega)

theorem mod_130_81 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 81) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 81 := ⟨n / 130, by omega⟩
  exact keyI _ (69 * t + 43) 26 (1 * t + 1) 1 69 (by omega) (by omega) (by omega)

theorem mod_130_111 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 111 := ⟨n / 130, by omega⟩
  exact keyI _ (89 * t + 76) 13 (1 * t + 1) 2 89 (by omega) (by omega) (by omega)

theorem mod_155_66 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 66) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 66 := ⟨n / 155, by omega⟩
  exact keyI _ (54 * t + 23) 31 (1 * t + 1) 1 54 (by omega) (by omega) (by omega)

theorem mod_155_86 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 86) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 86 := ⟨n / 155, by omega⟩
  exact keyI _ (9 * t + 5) 31 (1 * t + 4) 1 9 (by omega) (by omega) (by omega)

theorem mod_155_101 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 101 := ⟨n / 155, by omega⟩
  exact keyI _ (89 * t + 58) 31 (1 * t + 1) 1 89 (by omega) (by omega) (by omega)

theorem mod_155_116 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 116 := ⟨n / 155, by omega⟩
  exact keyI _ 1 31 8 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_155_146 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 146) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 146 := ⟨n / 155, by omega⟩
  exact keyI _ (534 * t + 503) 31 (1 * t + 1) 1 534 (by omega) (by omega) (by omega)

theorem mod_155_151 (n : Nat) (hn : 2 ≤ n) (h : n % 155 = 151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 155 * t + 151 := ⟨n / 155, by omega⟩
  exact key _ (31 * t + 31) 4 (8) 1 31 ((155 * t + 151) * (31 * t + 31)) ((155 * t + 151) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_164_109 (n : Nat) (hn : 2 ≤ n) (h : n % 164 = 109) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 164 * t + 109 := ⟨n / 164, by omega⟩
  exact keyII _ (3 * t + 2) 1 3 11 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_164_149 (n : Nat) (hn : 2 ≤ n) (h : n % 164 = 149) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 164 * t + 149 := ⟨n / 164, by omega⟩
  exact keyII _ (11 * t + 10) 1 11 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_164_153 (n : Nat) (hn : 2 ≤ n) (h : n % 164 = 153) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 164 * t + 153 := ⟨n / 164, by omega⟩
  exact keyII _ (1 * t + 1) 11 1 3 (1 * t + 12) (by omega) (by omega) (by omega)

theorem mod_164_161 (n : Nat) (hn : 2 ≤ n) (h : n % 164 = 161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 164 * t + 161 := ⟨n / 164, by omega⟩
  exact keyII _ (1 * t + 1) 3 1 11 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_170_111 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 111 := ⟨n / 170, by omega⟩
  exact keyI _ (49 * t + 32) 17 (1 * t + 1) 2 49 (by omega) (by omega) (by omega)

theorem mod_170_121 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 121 := ⟨n / 170, by omega⟩
  exact keyI _ (59 * t + 42) 17 (1 * t + 1) 2 59 (by omega) (by omega) (by omega)

theorem mod_170_161 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 161 := ⟨n / 170, by omega⟩
  exact keyI _ 2 17 1 (19 * t + 18) 19 (by omega) (by omega) (by omega)

theorem mod_174_49 (n : Nat) (hn : 2 ≤ n) (h : n % 174 = 49) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 174 * t + 49 := ⟨n / 174, by omega⟩
  exact keyII _ (7 * t + 2) 5 7 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_174_103 (n : Nat) (hn : 2 ≤ n) (h : n % 174 = 103) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 174 * t + 103 := ⟨n / 174, by omega⟩
  exact keyII _ (5 * t + 3) 7 5 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_185_146 (n : Nat) (hn : 2 ≤ n) (h : n % 185 = 146) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 185 * t + 146 := ⟨n / 185, by omega⟩
  exact keyI _ 1 37 2 (19 * t + 15) 19 (by omega) (by omega) (by omega)

theorem mod_185_166 (n : Nat) (hn : 2 ≤ n) (h : n % 185 = 166) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 185 * t + 166 := ⟨n / 185, by omega⟩
  exact key _ (37 * t + 37) 19 (2) 1 37 ((185 * t + 166) * (37 * t + 37)) ((185 * t + 166) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_190_41 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 41 := ⟨n / 190, by omega⟩
  exact key _ (38 * t + 12) 19 (190 * t * t + 101 * t + 13) 1 ((19 * t + 6) * (190 * t + 41)) ((190 * t + 41) * (38 * t + 12)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_190_111 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 111 := ⟨n / 190, by omega⟩
  exact key _ (38 * t + 26) 19 (190 * t * t + 241 * t + 76) 1 ((19 * t + 13) * (190 * t + 111)) ((190 * t + 111) * (38 * t + 26)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_205_91 (n : Nat) (hn : 2 ≤ n) (h : n % 205 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 205 * t + 91 := ⟨n / 205, by omega⟩
  exact keyI _ (9 * t + 4) 41 (1 * t + 5) 1 9 (by omega) (by omega) (by omega)

theorem mod_205_196 (n : Nat) (hn : 2 ≤ n) (h : n % 205 = 196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 205 * t + 196 := ⟨n / 205, by omega⟩
  exact keyI _ (934 * t + 893) 41 (1 * t + 1) 1 934 (by omega) (by omega) (by omega)

theorem mod_215_161 (n : Nat) (hn : 2 ≤ n) (h : n % 215 = 161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215 * t + 161 := ⟨n / 215, by omega⟩
  exact keyI _ 1 43 11 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_215_171 (n : Nat) (hn : 2 ≤ n) (h : n % 215 = 171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215 * t + 171 := ⟨n / 215, by omega⟩
  exact keyI _ 1 43 1 (44 * t + 35) 44 (by omega) (by omega) (by omega)

theorem mod_215_191 (n : Nat) (hn : 2 ≤ n) (h : n % 215 = 191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215 * t + 191 := ⟨n / 215, by omega⟩
  exact keyI _ (9 * t + 8) 1 (1 * t + 1) 43 9 (by omega) (by omega) (by omega)

end FiveOverN
