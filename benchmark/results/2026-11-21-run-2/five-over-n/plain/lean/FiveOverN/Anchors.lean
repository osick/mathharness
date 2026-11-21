import FiveOverN.Families

/-!
# Supplementary identities (not results in the sense of `mod_M_r`)

The lemmas here are not named `mod_M_r`: a name of that form makes the modulus part of the least
common multiple `L` of the moduli of the results. `result.md` (Statements 8, 8b, 12) refers to them.

Session 4: five of them are now results — `Level25.lean` restates `branch_25_11`, `branch_25_16`,
`branch_3450_2881` and `anchored_36225_20476` under the names `mod_25_11`, `mod_25_16`,
`mod_3450_2881`, `mod_36225_20476` (this makes `L = 32022900`). The others stay lemmas: as results
they would multiply `L` by another 5 (the `branch_…` with moduli 250, 375, 1500, 1625) or by 29
(`anchored_420210_164431`).
-/

namespace FiveOverN

/-- The class `n ≡ 1 (mod 1575)`, `n ≡ 6 (mod 23)`, i.e. `n ≡ 20476 (mod 36225)`, `36225 = 3²·5²·7·23`.
`typeI` with `(w, X, Y, h, k) = (1, 1449 q + 877, 36225 q² + 42401 q + 12393, 5, 7245 q² + 8770 q + 2654)`
(family Ic of `result.md` with `w = 1`, `h = 5`, `c = 1449`, `X₀ = 877`). -/
theorem anchored_36225_20476 (n : Nat) (hn : 2 ≤ n) (h : n % 36225 = 20476) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 36225 * q + 20476 := ⟨n / 36225, by omega⟩
  exact typeI _ 1 (1449 * q + 877) (36225 * q * q + 42401 * q + 12393) 5
    (7245 * q * q + 8770 * q + 2654) (by omega) (by grind) (by grind)

/-- Consequence: every `n ≥ 2` with `n ≡ 1 (mod 1575)` and `n ≡ 6 (mod 23)` is solvable. -/
theorem one_mod_1575_six_mod_23 (n : Nat) (hn : 2 ≤ n) (h1 : n % 1575 = 1) (h2 : n % 23 = 6) :
    Solvable n :=
  anchored_36225_20476 n hn (by omega)

/-- The class `n ≡ 1 (mod 18270)`, `n ≡ 4 (mod 23)`, i.e. `n ≡ 164431 (mod 420210)`,
`420210 = 2·3²·5·7·23·29`. `typeI` with
`(w, X, Y, h, k) = (1, 1449 q + 572, 420210 q² + 330311 q + 64910, 58, 7245 q² + 5720 q + 1129)`
(family Ic of `result.md` with `w = 1`, `h = 58`, `c = 1449`, `X₀ = 572`). -/
theorem anchored_420210_164431 (n : Nat) (hn : 2 ≤ n) (h : n % 420210 = 164431) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 420210 * q + 164431 := ⟨n / 420210, by omega⟩
  exact typeI _ 1 (1449 * q + 572) (420210 * q * q + 330311 * q + 64910) 58
    (7245 * q * q + 5720 * q + 1129) (by omega) (by grind) (by grind)

/-- Consequence: every `n ≥ 2` with `n ≡ 1 (mod 18270)` and `n ≡ 4 (mod 23)` is solvable. -/
theorem one_mod_18270_four_mod_23 (n : Nat) (hn : 2 ≤ n) (h1 : n % 18270 = 1) (h2 : n % 23 = 4) :
    Solvable n :=
  anchored_420210_164431 n hn (by omega)

/-! ## Session 3: the 5-adic branches of the open classes (`result.md`, Statement 12)

Lemmas; those with moduli 25 and 3450 are restated as results in `Level25.lean` (session 4), the
others (moduli 250, 375, 1500, 1625) would multiply the least common multiple of the moduli by
another 5. -/

/-- `n ≡ 11 (mod 25)`: family Ib with `(w, X, d, k) = (1, 5, 14, 9)`. -/
theorem branch_25_11 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 11) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 25 * q + 11 := ⟨n / 25, by omega⟩
  exact typeI _ 1 5 (9 * q + 4) (1 * q + 1) 9 (by omega) (by omega) (by omega)

/-- `n ≡ 16 (mod 25)`: family Ib with `(w, X, d, k) = (1, 5, 9, 14)`. -/
theorem branch_25_16 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 16) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 25 * q + 16 := ⟨n / 25, by omega⟩
  exact typeI _ 1 5 (14 * q + 9) (1 * q + 1) 14 (by omega) (by omega) (by omega)

/-- `n ≡ 46 (mod 125)`, `n` odd: family Ib with `(w, X, d, k) = (2, 25, 329, 19)`. -/
theorem branch_250_171 (n : Nat) (hn : 2 ≤ n) (h : n % 250 = 171) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 250 * q + 171 := ⟨n / 250, by omega⟩
  exact typeI _ 2 25 (19 * q + 13) (1 * q + 2) 19 (by omega) (by omega) (by omega)

/-- `n ≡ 106 (mod 125)`, `n` odd: family Ib with `(w, X, d, k) = (2, 25, 19, 329)`. -/
theorem branch_250_231 (n : Nat) (hn : 2 ≤ n) (h : n % 250 = 231) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 250 * q + 231 := ⟨n / 250, by omega⟩
  exact typeI _ 2 25 (329 * q + 304) (1 * q + 1) 329 (by omega) (by omega) (by omega)

/-- `n ≡ 96 (mod 125)`, `n ≡ 1 (mod 3)`: family Ib with `(w, X, d, k) = (5, 15, 29, 194)`. -/
theorem branch_375_346 (n : Nat) (hn : 2 ≤ n) (h : n % 375 = 346) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 375 * q + 346 := ⟨n / 375, by omega⟩
  exact typeI _ 5 15 (194 * q + 179) (1 * q + 1) 194 (by omega) (by omega) (by omega)

/-- `n ≡ 56 (mod 125)`, `n ≡ 1 (mod 3)`: family Ib with `(w, X, d, k) = (5, 15, 194, 29)`. -/
theorem branch_375_181 (n : Nat) (hn : 2 ≤ n) (h : n % 375 = 181) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 375 * q + 181 := ⟨n / 375, by omega⟩
  exact typeI _ 5 15 (29 * q + 14) (1 * q + 1) 29 (by omega) (by omega) (by omega)

/-- `n ≡ 71 (mod 125)`, `n ≡ 1 (mod 12)`: family Ib with `(w, X, d, k) = (6, 50, 179, 419)`. -/
theorem branch_1500_1321 (n : Nat) (hn : 2 ≤ n) (h : n % 1500 = 1321) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 1500 * q + 1321 := ⟨n / 1500, by omega⟩
  exact typeI _ 6 50 (419 * q + 369) (1 * q + 1) 419 (by omega) (by omega) (by omega)

/-- `n ≡ 81 (mod 125)`, `n ≡ 1 (mod 12)`: family Ib with `(w, X, d, k) = (6, 50, 419, 179)`. -/
theorem branch_1500_1081 (n : Nat) (hn : 2 ≤ n) (h : n % 1500 = 1081) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 1500 * q + 1081 := ⟨n / 1500, by omega⟩
  exact typeI _ 6 50 (179 * q + 129) (1 * q + 1) 179 (by omega) (by omega) (by omega)

/-- `n ≡ 121 (mod 125)`, `n ≡ 1 (mod 13)`: family Ib with `(w, X, d, k) = (1, 325, 129, 4094)`. -/
theorem branch_1625_1496 (n : Nat) (hn : 2 ≤ n) (h : n % 1625 = 1496) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 1625 * q + 1496 := ⟨n / 1625, by omega⟩
  exact typeI _ 1 325 (4094 * q + 3769) (1 * q + 1) 4094 (by omega) (by omega) (by omega)

/-- `n ≡ 31 (mod 125)`, `n ≡ 1 (mod 13)`: family Ib with `(w, X, d, k) = (1, 325, 4094, 129)`. -/
theorem branch_1625_781 (n : Nat) (hn : 2 ≤ n) (h : n % 1625 = 781) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 1625 * q + 781 := ⟨n / 1625, by omega⟩
  exact typeI _ 1 325 (129 * q + 62) (1 * q + 3) 129 (by omega) (by omega) (by omega)

/-- `n ≡ 6 (mod 25)`, `n ≡ 6 (mod 23)`, `n ≡ 1 (mod 6)`: family IIb with `(w, Y, k) = (1, 10, 69)`. -/
theorem branch_3450_2881 (n : Nat) (hn : 2 ≤ n) (h : n % 3450 = 2881) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 3450 * q + 2881 := ⟨n / 3450, by omega⟩
  exact typeII _ 1 10 (69 * q + 59) (1 * q + 1) 69 (by omega) (by omega) (by omega)

/-- Session 4. `n ≡ 51 (mod 125)`, `n ≡ 4 (mod 23)`, `n ≡ 1 (mod 21)`, i.e. `n ≡ 50926 (mod 60375)`,
`60375 = 3·5³·7·23`: family Ib with `(w, X, d, k) = (21, 575, 9449, 3674)`
(`9449 · 3674 = 1 + 5·21·575²`). A lemma: as a result it would multiply the least common multiple of
the moduli by 5. -/
theorem branch_60375_50926 (n : Nat) (hn : 2 ≤ n) (h : n % 60375 = 50926) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 60375 * q + 50926 := ⟨n / 60375, by omega⟩
  exact typeI _ 21 575 (3674 * q + 3099) (1 * q + 1) 3674 (by omega) (by omega) (by omega)

/-- Statement 12 (a): if `n ≡ 1 (mod 278460)` is not solvable, then `n ≡ 1 (mod 25)` or
`n ≡ 6, 21 (mod 125)`. This concerns all three open classes; it does not look at `n mod 23`. -/
theorem one_mod_278460_branch (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
    (h1 : n % 25 ≠ 1) (h6 : n % 125 ≠ 6) (h21 : n % 125 ≠ 21) : Solvable n := by
  obtain ⟨t, ht⟩ : ∃ t, n = 278460 * t + 1 := ⟨n / 278460, by omega⟩
  have h5 : t % 5 = 0 ∨ t % 5 = 1 ∨ t % 5 = 2 ∨ t % 5 = 3 ∨ t % 5 = 4 := by omega
  rcases h5 with a | a | a | a | a
  · exact absurd (by omega : n % 25 = 1) h1
  · exact branch_25_11 n hn (by omega)
  · have b : t % 25 = 2 ∨ t % 25 = 7 ∨ t % 25 = 12 ∨ t % 25 = 17 ∨ t % 25 = 22 := by omega
    rcases b with b | b | b | b | b
    · exact branch_250_171 n hn (by omega)
    · exact branch_375_346 n hn (by omega)
    · exact absurd (by omega : n % 125 = 21) h21
    · exact branch_1500_1321 n hn (by omega)
    · exact branch_1625_1496 n hn (by omega)
  · have b : t % 25 = 3 ∨ t % 25 = 8 ∨ t % 25 = 13 ∨ t % 25 = 18 ∨ t % 25 = 23 := by omega
    rcases b with b | b | b | b | b
    · exact absurd (by omega : n % 125 = 6) h6
    · exact branch_375_181 n hn (by omega)
    · exact branch_250_231 n hn (by omega)
    · exact branch_1625_781 n hn (by omega)
    · exact branch_1500_1081 n hn (by omega)
  · exact branch_25_16 n hn (by omega)

/-- Statement 12 (b): in the open class `5012281 mod 6404580` (`n ≡ 1 (mod 278460)`, `n ≡ 6 (mod 23)`)
every `n` with `n ≢ 21 (mod 125)` is solvable: 24 of the 25 subclasses modulo `25 · 6404580`. -/
theorem six_mod_23_branch (n : Nat) (hn : 2 ≤ n) (h : n % 6404580 = 5012281)
    (h21 : n % 125 ≠ 21) : Solvable n := by
  obtain ⟨t, ht⟩ : ∃ t, n = 6404580 * t + 5012281 := ⟨n / 6404580, by omega⟩
  have h5 : t % 5 = 0 ∨ t % 5 = 1 ∨ t % 5 = 2 ∨ t % 5 = 3 ∨ t % 5 = 4 := by omega
  have hL : n % 278460 = 1 := by omega
  rcases h5 with a | a | a | a | a
  · exact branch_3450_2881 n hn (by omega)
  · have c : n % 25 = 11 := by omega
    exact one_mod_278460_branch n hn hL (by omega) (by omega) h21
  · have c : n % 25 = 16 := by omega
    exact one_mod_278460_branch n hn hL (by omega) (by omega) h21
  · have c : n % 25 = 21 := by omega
    exact one_mod_278460_branch n hn hL (by omega) (by omega) h21
  · exact anchored_36225_20476 n hn (by omega)

/-! Session 5 (result.md Statement 14 (c)): the classes of family Ib that reach new residues at the levels
`625` and `3125` of the 5-adic tree.  Lemmas, deliberately not named `mod_M_r` (they would need `625 ∣ L`). -/

/-- `n ≡ 176 (mod 625)`: family Ib with `(w, X, d, k) = (1, 125, 449, 174)`. -/
theorem branch_625_176 (n : Nat) (hn : 2 ≤ n) (h : n % 625 = 176) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 625 * q + 176 := ⟨n / 625, by omega⟩
  exact typeI _ 1 125 (174 * q + 49) (1 * q + 1) 174 (by omega) (by omega) (by omega)

/-- `n ≡ 451 (mod 625)`: family Ib with `(w, X, d, k) = (1, 125, 174, 449)`. -/
theorem branch_625_451 (n : Nat) (hn : 2 ≤ n) (h : n % 625 = 451) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 625 * q + 451 := ⟨n / 625, by omega⟩
  exact typeI _ 1 125 (449 * q + 324) (1 * q + 1) 449 (by omega) (by omega) (by omega)

/-- `n ≡ 131 (mod 625)`, `n ≡ 1 (mod 9)`: family Ib with `(w, X, d, k) = (15, 75, 494, 854)`. -/
theorem branch_5625_5131 (n : Nat) (hn : 2 ≤ n) (h : n % 5625 = 5131) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 5625 * q + 5131 := ⟨n / 5625, by omega⟩
  exact typeI _ 15 75 (854 * q + 779) (1 * q + 1) 854 (by omega) (by omega) (by omega)

/-- `n ≡ 396 (mod 625)`, `n ≡ 1 (mod 9)`: family Ib with `(w, X, d, k) = (15, 75, 854, 494)`. -/
theorem branch_5625_4771 (n : Nat) (hn : 2 ≤ n) (h : n % 5625 = 4771) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 5625 * q + 4771 := ⟨n / 5625, by omega⟩
  exact typeI _ 15 75 (494 * q + 419) (1 * q + 1) 494 (by omega) (by omega) (by omega)

/-- `n ≡ 776 (mod 3125)`, `n ≡ 1 (mod 3)`: family Ib with `(w, X, d, k) = (1, 1875, 117974, 149)`. -/
theorem branch_9375_3901 (n : Nat) (hn : 2 ≤ n) (h : n % 9375 = 3901) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 9375 * q + 3901 := ⟨n / 9375, by omega⟩
  exact typeI _ 1 1875 (149 * q + 62) (1 * q + 13) 149 (by omega) (by omega) (by omega)

/-- `n ≡ 2976 (mod 3125)`, `n ≡ 1 (mod 3)`: family Ib with `(w, X, d, k) = (1, 1875, 149, 117974)`. -/
theorem branch_9375_9226 (n : Nat) (hn : 2 ≤ n) (h : n % 9375 = 9226) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 9375 * q + 9226 := ⟨n / 9375, by omega⟩
  exact typeI _ 1 1875 (117974 * q + 116099) (1 * q + 1) 117974 (by omega) (by omega) (by omega)

end FiveOverN
