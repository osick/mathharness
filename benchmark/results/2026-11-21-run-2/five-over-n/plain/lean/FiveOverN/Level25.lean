import FiveOverN.Anchors

/-!
# Results whose moduli contain 5² (session 4)

With these five results the least common multiple of the moduli of all results `mod_M_r` is
`32022900 = 5 · 6404580 = 2² · 3² · 5² · 7 · 13 · 17 · 23`.

Modulo `6404580` three classes coprime to the modulus are open (`1`, `5012281`, `5569201`), i.e.
15 classes modulo `32022900`. The five results below prove 9 of these 15; the 6 that stay open are
`1`, `5569201`, `6404581`, `24226021`, `25618321`, `31187521` (see `result.md`, Statement 13).

To go back to the modulus `6404580`: delete this file and its import in `FiveOverN.lean`, and
regenerate `Cover.lean` (`python3 work/maintree.py lean/FiveOverN/Cover.lean`) or delete it with
its import — `Cover.lean` uses the results of this file.
-/

namespace FiveOverN

/-- `n ≡ 11 (mod 25)`: family Ib with `(w, X, d, k) = (1, 5, 14, 9)`. -/
theorem mod_25_11 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 11) : Solvable n :=
  branch_25_11 n hn h

/-- `n ≡ 16 (mod 25)`: family Ib with `(w, X, d, k) = (1, 5, 9, 14)`. -/
theorem mod_25_16 (n : Nat) (hn : 2 ≤ n) (h : n % 25 = 16) : Solvable n :=
  branch_25_16 n hn h

/-- `n ≡ 2881 (mod 3450)`, `3450 = 2·3·5²·23`: family IIb with `(w, Y, k) = (1, 10, 69)`.
Contains every `n ≡ 1 (mod 6)`, `n ≡ 6 (mod 25)`, `n ≡ 6 (mod 23)`. -/
theorem mod_3450_2881 (n : Nat) (hn : 2 ≤ n) (h : n % 3450 = 2881) : Solvable n :=
  branch_3450_2881 n hn h

/-- `n ≡ 20476 (mod 36225)`, `36225 = 3²·5²·7·23`: family Ic with `w = 1`, `h = 5`, `c = 1449`.
Contains every `n ≡ 1 (mod 1575)`, `n ≡ 6 (mod 23)`. -/
theorem mod_36225_20476 (n : Nat) (hn : 2 ≤ n) (h : n % 36225 = 20476) : Solvable n :=
  anchored_36225_20476 n hn h

/-- `n ≡ 7456 (mod 12075)`, `12075 = 3·5²·7·23`: family Ic with `w = 1`, `h = 35`, `c = 69`,
`X₀ = 43` (`1 + 5·43² = 69·134`). `typeI` with
`(w, X, Y, h, k) = (1, 69 q + 43, 12075 q² + 14981 q + 4647, 35, 345 q² + 430 q + 134)`.
Contains every `n ≡ 1 (mod 21)`, `n ≡ 6 (mod 25)`, `n ≡ 4 (mod 23)`. -/
theorem mod_12075_7456 (n : Nat) (hn : 2 ≤ n) (h : n % 12075 = 7456) : Solvable n := by
  obtain ⟨q, rfl⟩ : ∃ q, n = 12075 * q + 7456 := ⟨n / 12075, by omega⟩
  exact typeI _ 1 (69 * q + 43) (12075 * q * q + 14981 * q + 4647) 35
    (345 * q * q + 430 * q + 134) (by omega) (by grind) (by grind)

end FiveOverN
