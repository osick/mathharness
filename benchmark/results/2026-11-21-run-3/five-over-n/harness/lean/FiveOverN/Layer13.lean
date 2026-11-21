import FiveOverN.Solvable

/-!
# The class 1 modulo 210, outside 0 and 1 modulo 13

An `n ≡ 1 (mod 210)` that is neither `≡ 0` nor `≡ 1 (mod 13)` lies in one of eleven classes, one for
each residue `2, …, 12` of `n` modulo 13. Each is an instance of the divisor-pair lemma with
`5 x = n + a`, so that `5/n = 1/x + a/(n x)`, and `a/(n x) = (d₁ + d₂)/(n x s)` with `d₁ + d₂ = a s`:

| `n mod 13` | `n`          | `a` | `x`        | `d₁`  | `d₂`   | `s`          |
|------------|--------------|-----|------------|-------|--------|--------------|
| 2          | `130t + 41`  | 89  | `26(t+1)`  | `t+1` | `13 n` | `19t + 6`    |
| 3          | `130t + 81`  | 49  | `26(t+1)`  | `t+1` | `26 n` | `69t + 43`   |
| 4          | `65t + 56`   | 9   | `13(t+1)`  | `t+1` | `13 n` | `94t + 81`   |
| 5          | `455t + 421` | 34  | `91(t+1)`  | `t+1` | `13 n` | `174t + 161` |
| 6          | `390t + 331` | 39  | `78t + 74` | `1`   | `2 n`  | `20t + 17`   |
| 7          | `130t + 111` | 19  | `26(t+1)`  | `t+1` | `13 n` | `89t + 76`   |
| 8          | `195t + 151` | 39  | `39t + 38` | `1`   | `x`    | `t + 1`      |
| 9          | `130t + 61`  | 69  | `26(t+1)`  | `t+1` | `26 n` | `49t + 23`   |
| 10         | `65t + 36`   | 94  | `13(t+2)`  | `t+2` | `13 n` | `9t + 5`     |
| 11         | `390t + 271` | 39  | `78t + 62` | `n`   | `2`    | `10t + 7`    |
| 12         | `65t + 51`   | 14  | `13(t+1)`  | `1`   | `13`   | `1`          |

The triple is `x`, `y = (n x / d₁) s`, `z = (n x / d₂) s`; in each theorem it is written out as
polynomials in `t`.
-/

namespace FiveOverN

/-- `n = 130t + 41`, `x = 26(t+1)`, `s = 19t + 6`: `5/n = 1/x + 1/(26 n s) + 1/(2(t+1) s)`. -/
theorem mod_130_41 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 41 := ⟨n / 130, by omega⟩
  exact ⟨26 * (t + 1), 26 * ((130 * t + 41) * (19 * t + 6)), 2 * ((t + 1) * (19 * t + 6)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 130t + 81`, `x = 26(t+1)`, `s = 69t + 43`: `5/n = 1/x + 1/(26 n s) + 1/((t+1) s)`. -/
theorem mod_130_81 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 81) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 81 := ⟨n / 130, by omega⟩
  exact ⟨26 * (t + 1), 26 * ((130 * t + 81) * (69 * t + 43)), (t + 1) * (69 * t + 43), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 65t + 56`, `x = 13(t+1)`, `s = 94t + 81`: `5/n = 1/x + 1/(13 n s) + 1/((t+1) s)`. -/
theorem mod_65_56 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 56) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 56 := ⟨n / 65, by omega⟩
  exact ⟨13 * (t + 1), 13 * ((65 * t + 56) * (94 * t + 81)), (t + 1) * (94 * t + 81), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 455t + 421`, `x = 91(t+1)`, `s = 174t + 161`: `5/n = 1/x + 1/(91 n s) + 1/(7(t+1) s)`. -/
theorem mod_455_421 (n : Nat) (hn : 2 ≤ n) (h : n % 455 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 455 * t + 421 := ⟨n / 455, by omega⟩
  exact ⟨91 * (t + 1), 91 * ((455 * t + 421) * (174 * t + 161)), 7 * ((t + 1) * (174 * t + 161)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 390t + 331`, `x = 78t + 74`, `s = 20t + 17`: `5/n = 1/x + 1/(n x s) + 1/((39t+37) s)`. -/
theorem mod_390_331 (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 390 * t + 331 := ⟨n / 390, by omega⟩
  exact ⟨78 * t + 74, (390 * t + 331) * (78 * t + 74) * (20 * t + 17), (39 * t + 37) * (20 * t + 17),
    by omega, Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 130t + 111`, `x = 26(t+1)`, `s = 89t + 76`: `5/n = 1/x + 1/(26 n s) + 1/(2(t+1) s)`. -/
theorem mod_130_111 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 111 := ⟨n / 130, by omega⟩
  exact ⟨26 * (t + 1), 26 * ((130 * t + 111) * (89 * t + 76)), 2 * ((t + 1) * (89 * t + 76)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 195t + 151`, `x = 39t + 38`, `s = t + 1`: `5/n = 1/x + 1/(n x (t+1)) + 1/(n (t+1))`. -/
theorem mod_195_151 (n : Nat) (hn : 2 ≤ n) (h : n % 195 = 151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 195 * t + 151 := ⟨n / 195, by omega⟩
  exact ⟨39 * t + 38, (195 * t + 151) * (39 * t + 38) * (t + 1), (195 * t + 151) * (t + 1), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 130t + 61`, `x = 26(t+1)`, `s = 49t + 23`: `5/n = 1/x + 1/(26 n s) + 1/((t+1) s)`. -/
theorem mod_130_61 (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130 * t + 61 := ⟨n / 130, by omega⟩
  exact ⟨26 * (t + 1), 26 * ((130 * t + 61) * (49 * t + 23)), (t + 1) * (49 * t + 23), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 65t + 36`, `x = 13(t+2)`, `s = 9t + 5`: `5/n = 1/x + 1/(13 n s) + 1/((t+2) s)`. -/
theorem mod_65_36 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 36) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 36 := ⟨n / 65, by omega⟩
  exact ⟨13 * (t + 2), 13 * ((65 * t + 36) * (9 * t + 5)), (t + 2) * (9 * t + 5), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 390t + 271`, `x = 78t + 62`, `s = 10t + 7`: `5/n = 1/x + 1/(x s) + 1/(n (39t+31) s)`. -/
theorem mod_390_271 (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 390 * t + 271 := ⟨n / 390, by omega⟩
  exact ⟨78 * t + 62, (78 * t + 62) * (10 * t + 7), (390 * t + 271) * (39 * t + 31) * (10 * t + 7),
    by omega, Nat.mul_pos (by omega) (by omega),
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by grind⟩

/-- `n = 65t + 51`, `x = 13(t+1)`: `5/n = 1/x + 1/(13 n (t+1)) + 1/(n (t+1))`. -/
theorem mod_65_51 (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 51) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65 * t + 51 := ⟨n / 65, by omega⟩
  exact ⟨13 * (t + 1), 13 * ((65 * t + 51) * (t + 1)), (65 * t + 51) * (t + 1), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- The layer as one statement: every `n ≥ 2` with `n ≡ 1 (mod 210)` and `n ≢ 0, 1 (mod 13)` is
solvable. Such an `n` has one of the residues `2, …, 12` modulo 13, and so lies in one of the eleven
classes above. -/
theorem layer_13 (n : Nat) (hn : 2 ≤ n) (h210 : n % 210 = 1) (h0 : n % 13 ≠ 0) (h1 : n % 13 ≠ 1) :
    Solvable n := by
  have h13 : n % 13 = 2 ∨ n % 13 = 3 ∨ n % 13 = 4 ∨ n % 13 = 5 ∨ n % 13 = 6 ∨ n % 13 = 7 ∨
      n % 13 = 8 ∨ n % 13 = 9 ∨ n % 13 = 10 ∨ n % 13 = 11 ∨ n % 13 = 12 := by omega
  rcases h13 with h13 | h13 | h13 | h13 | h13 | h13 | h13 | h13 | h13 | h13 | h13
  · exact mod_130_41 n hn (by omega)
  · exact mod_130_81 n hn (by omega)
  · exact mod_65_56 n hn (by omega)
  · exact mod_455_421 n hn (by omega)
  · exact mod_390_331 n hn (by omega)
  · exact mod_130_111 n hn (by omega)
  · exact mod_195_151 n hn (by omega)
  · exact mod_130_61 n hn (by omega)
  · exact mod_65_36 n hn (by omega)
  · exact mod_390_271 n hn (by omega)
  · exact mod_65_51 n hn (by omega)

end FiveOverN
