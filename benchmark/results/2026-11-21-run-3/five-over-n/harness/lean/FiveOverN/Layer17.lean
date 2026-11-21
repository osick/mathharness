import FiveOverN.Solvable

/-!
# The class 1 modulo 210, outside 0 and 1 modulo 17

An `n ≡ 1 (mod 210)` that is neither `≡ 0` nor `≡ 1 (mod 17)` lies in one of fifteen classes, one for
each residue `2, …, 16` of `n` modulo 17. Each is an instance of the divisor-pair lemma with
`5 x = n + a`, so that `5/n = 1/x + a/(n x)`, and `a/(n x) = (d₁ + d₂)/(n x s)` with `d₁ + d₂ = a s`:

| `n mod 17` | `n`            | `a` | `x`          | `d₁`        | `d₂`     | `s`                    |
|------------|----------------|-----|--------------|-------------|----------|------------------------|
| 2          | `170t + 121`   | 49  | `34(t+1)`    | `t+1`       | `17 n`   | `59t + 42`             |
| 3          | `255t + 241`   | 14  | `51(t+1)`    | `t+1`       | `51 n`   | `929t + 878`           |
| 4          | `1190t + 701`  | 34  | `238t + 147` | `1`         | `n x/7`  | `1190t² + 1436t + 433` |
| 5          | `510t + 481`   | 29  | `102(t+1)`   | `t+1`       | `17 n`   | `299t + 282`           |
| 6          | `255t + 91`    | 929 | `51(t+4)`    | `t+4`       | `51 n`   | `14t + 5`              |
| 7          | `510t + 211`   | 299 | `102(t+1)`   | `t+1`       | `17 n`   | `29t + 12`             |
| 8          | `85t + 76`     | 9   | `17(t+1)`    | `1`         | `17`     | `2`                    |
| 9          | `170t + 111`   | 59  | `34(t+1)`    | `t+1`       | `17 n`   | `49t + 32`             |
| 10         | `595t + 316`   | 34  | `119t + 70`  | `n x/7`     | `x`      | `(17t+10)(35t+19)/2`   |
| 11         | `3570t + 2731` | 119 | `714t + 570` | `n`         | `6`      | `30t + 23`             |
| 12         | `85t + 46`     | 34  | `17t + 16`   | `n`         | `n x`    | `n(t+1)/2`             |
| 13         | `1190t + 421`  | 34  | `238t + 91`  | `1`         | `n x/7`  | `1190t² + 876t + 161`  |
| 14         | `1190t + 1051` | 119 | `238t + 234` | `119t + 117`| `2`      | `t + 1`                |
| 15         | `170t + 151`   | 19  | `34(t+1)`    | `t+1`       | `n`      | `9t + 8`               |
| 16         | `85t + 16`     | 34  | `17t + 10`   | `x`         | `n x`    | `(17t+10)(5t+1)/2`     |

The triple is `x`, `y = (n x / d₁) s`, `z = (n x / d₂) s`. In the rows 10, 12 and 16 the number `s` is
half of a product, which is even for every `t`; the proofs split by the parity of `t`, so that in each
theorem the triple `x, y, z` is written out as polynomials.
-/

namespace FiveOverN

/-- `n = 170t + 121`, `x = 34(t+1)`, `s = 59t + 42`: `5/n = 1/x + 1/(34 n s) + 1/(2(t+1) s)`. -/
theorem mod_170_121 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 121 := ⟨n / 170, by omega⟩
  exact ⟨34 * (t + 1), 34 * ((170 * t + 121) * (59 * t + 42)), 2 * ((t + 1) * (59 * t + 42)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 255t + 241`, `x = 51(t+1)`, `s = 929t + 878`: `5/n = 1/x + 1/(51 n s) + 1/((t+1) s)`. -/
theorem mod_255_241 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 255 * t + 241 := ⟨n / 255, by omega⟩
  exact ⟨51 * (t + 1), 51 * ((255 * t + 241) * (929 * t + 878)), (t + 1) * (929 * t + 878), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 1190t + 701`, `x = 238t + 147`, `s = 1190t² + 1436t + 433`:
`5/n = 1/x + 1/(n x s) + 1/(7 s)`. -/
theorem mod_1190_701 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1190 * t + 701 := ⟨n / 1190, by omega⟩
  exact ⟨238 * t + 147, (1190 * t + 701) * (238 * t + 147) * (1190 * t * t + 1436 * t + 433),
    7 * (1190 * t * t + 1436 * t + 433), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 510t + 481`, `x = 102(t+1)`, `s = 299t + 282`: `5/n = 1/x + 1/(102 n s) + 1/(6(t+1) s)`. -/
theorem mod_510_481 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 510 * t + 481 := ⟨n / 510, by omega⟩
  exact ⟨102 * (t + 1), 102 * ((510 * t + 481) * (299 * t + 282)), 6 * ((t + 1) * (299 * t + 282)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 255t + 91`, `x = 51(t+4)`, `s = 14t + 5`: `5/n = 1/x + 1/(51 n s) + 1/((t+4) s)`. -/
theorem mod_255_91 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 255 * t + 91 := ⟨n / 255, by omega⟩
  exact ⟨51 * (t + 4), 51 * ((255 * t + 91) * (14 * t + 5)), (t + 4) * (14 * t + 5), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 510t + 211`, `x = 102(t+1)`, `s = 29t + 12`: `5/n = 1/x + 1/(102 n s) + 1/(6(t+1) s)`. -/
theorem mod_510_211 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 510 * t + 211 := ⟨n / 510, by omega⟩
  exact ⟨102 * (t + 1), 102 * ((510 * t + 211) * (29 * t + 12)), 6 * ((t + 1) * (29 * t + 12)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 85t + 76`, `x = 17(t+1)`: `5/n = 1/x + 1/(34 n (t+1)) + 1/(2 n (t+1))`. -/
theorem mod_85_76 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 76) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 85 * t + 76 := ⟨n / 85, by omega⟩
  exact ⟨17 * (t + 1), 34 * ((85 * t + 76) * (t + 1)), 2 * ((85 * t + 76) * (t + 1)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 170t + 111`, `x = 34(t+1)`, `s = 49t + 32`: `5/n = 1/x + 1/(34 n s) + 1/(2(t+1) s)`. -/
theorem mod_170_111 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 111 := ⟨n / 170, by omega⟩
  exact ⟨34 * (t + 1), 34 * ((170 * t + 111) * (49 * t + 32)), 2 * ((t + 1) * (49 * t + 32)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 595t + 316`, `x = 119t + 70`, `s = (17t+10)(35t+19)/2`: `5/n = 1/x + 1/(7 s) + 1/(n s)`.
For `t = 2u`: `s = (17u + 5)(70u + 19)`; for `t = 2u + 1`: `s = (34u + 27)(35u + 27)`. -/
theorem mod_595_316 (n : Nat) (hn : 2 ≤ n) (h : n % 595 = 316) : Solvable n := by
  have h1190 : n % 1190 = 316 ∨ n % 1190 = 911 := by omega
  rcases h1190 with h1190 | h1190
  · obtain ⟨u, rfl⟩ : ∃ u, n = 1190 * u + 316 := ⟨n / 1190, by omega⟩
    exact ⟨238 * u + 70, 7 * ((17 * u + 5) * (70 * u + 19)),
      (1190 * u + 316) * ((17 * u + 5) * (70 * u + 19)), by omega,
      Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩
  · obtain ⟨u, rfl⟩ : ∃ u, n = 1190 * u + 911 := ⟨n / 1190, by omega⟩
    exact ⟨238 * u + 189, 7 * ((34 * u + 27) * (35 * u + 27)),
      (1190 * u + 911) * ((34 * u + 27) * (35 * u + 27)), by omega,
      Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 3570t + 2731`, `x = 714t + 570`, `s = 30t + 23`:
`5/n = 1/x + 1/(x s) + 1/(n (119t+95) s)`. -/
theorem mod_3570_2731 (n : Nat) (hn : 2 ≤ n) (h : n % 3570 = 2731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3570 * t + 2731 := ⟨n / 3570, by omega⟩
  exact ⟨714 * t + 570, (714 * t + 570) * (30 * t + 23),
    (3570 * t + 2731) * (119 * t + 95) * (30 * t + 23), by omega, Nat.mul_pos (by omega) (by omega),
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by grind⟩

/-- `n = 85t + 46`, `x = 17t + 16`, `s = n(t+1)/2`: `5/n = 1/x + 1/(x s) + 1/s`.
For `t = 2u`: `s = (85u + 23)(2u + 1)`; for `t = 2u + 1`: `s = (170u + 131)(u + 1)`. -/
theorem mod_85_46 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 46) : Solvable n := by
  have h170 : n % 170 = 46 ∨ n % 170 = 131 := by omega
  rcases h170 with h170 | h170
  · obtain ⟨u, rfl⟩ : ∃ u, n = 170 * u + 46 := ⟨n / 170, by omega⟩
    exact ⟨34 * u + 16, (34 * u + 16) * ((85 * u + 23) * (2 * u + 1)), (85 * u + 23) * (2 * u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩
  · obtain ⟨u, rfl⟩ : ∃ u, n = 170 * u + 131 := ⟨n / 170, by omega⟩
    exact ⟨34 * u + 33, (34 * u + 33) * ((170 * u + 131) * (u + 1)), (170 * u + 131) * (u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 1190t + 421`, `x = 238t + 91`, `s = 1190t² + 876t + 161`:
`5/n = 1/x + 1/(n x s) + 1/(7 s)`. -/
theorem mod_1190_421 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1190 * t + 421 := ⟨n / 1190, by omega⟩
  exact ⟨238 * t + 91, (1190 * t + 421) * (238 * t + 91) * (1190 * t * t + 876 * t + 161),
    7 * (1190 * t * t + 876 * t + 161), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 1190t + 1051`, `x = 238t + 234`, `s = t + 1`:
`5/n = 1/x + 1/(2 n (t+1)) + 1/(n (119t+117) (t+1))`. -/
theorem mod_1190_1051 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 1051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1190 * t + 1051 := ⟨n / 1190, by omega⟩
  exact ⟨238 * t + 234, 2 * ((1190 * t + 1051) * (t + 1)),
    (1190 * t + 1051) * (119 * t + 117) * (t + 1), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by grind⟩

/-- `n = 170t + 151`, `x = 34(t+1)`, `s = 9t + 8`: `5/n = 1/x + 1/(34 n s) + 1/(x s)`. -/
theorem mod_170_151 (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170 * t + 151 := ⟨n / 170, by omega⟩
  exact ⟨34 * (t + 1), 34 * ((170 * t + 151) * (9 * t + 8)), 34 * ((t + 1) * (9 * t + 8)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 85t + 16`, `x = 17t + 10`, `s = x(5t+1)/2`: `5/n = 1/x + 1/(n s) + 1/s`.
For `t = 2u`: `s = (17u + 5)(10u + 1)`; for `t = 2u + 1`: `s = (34u + 27)(5u + 3)`. -/
theorem mod_85_16 (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 16) : Solvable n := by
  have h170 : n % 170 = 16 ∨ n % 170 = 101 := by omega
  rcases h170 with h170 | h170
  · obtain ⟨u, rfl⟩ : ∃ u, n = 170 * u + 16 := ⟨n / 170, by omega⟩
    exact ⟨34 * u + 10, (170 * u + 16) * ((17 * u + 5) * (10 * u + 1)), (17 * u + 5) * (10 * u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩
  · obtain ⟨u, rfl⟩ : ∃ u, n = 170 * u + 101 := ⟨n / 170, by omega⟩
    exact ⟨34 * u + 27, (170 * u + 101) * ((34 * u + 27) * (5 * u + 3)), (34 * u + 27) * (5 * u + 3),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩

/-- The layer as one statement: every `n ≥ 2` with `n ≡ 1 (mod 210)` and `n ≢ 0, 1 (mod 17)` is
solvable. Such an `n` has one of the residues `2, …, 16` modulo 17, and so lies in one of the fifteen
classes above. -/
theorem layer_17 (n : Nat) (hn : 2 ≤ n) (h210 : n % 210 = 1) (h0 : n % 17 ≠ 0) (h1 : n % 17 ≠ 1) :
    Solvable n := by
  have h17 : n % 17 = 2 ∨ n % 17 = 3 ∨ n % 17 = 4 ∨ n % 17 = 5 ∨ n % 17 = 6 ∨ n % 17 = 7 ∨
      n % 17 = 8 ∨ n % 17 = 9 ∨ n % 17 = 10 ∨ n % 17 = 11 ∨ n % 17 = 12 ∨ n % 17 = 13 ∨
      n % 17 = 14 ∨ n % 17 = 15 ∨ n % 17 = 16 := by omega
  rcases h17 with h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17 | h17
  · exact mod_170_121 n hn (by omega)
  · exact mod_255_241 n hn (by omega)
  · exact mod_1190_701 n hn (by omega)
  · exact mod_510_481 n hn (by omega)
  · exact mod_255_91 n hn (by omega)
  · exact mod_510_211 n hn (by omega)
  · exact mod_85_76 n hn (by omega)
  · exact mod_170_111 n hn (by omega)
  · exact mod_595_316 n hn (by omega)
  · exact mod_3570_2731 n hn (by omega)
  · exact mod_85_46 n hn (by omega)
  · exact mod_1190_421 n hn (by omega)
  · exact mod_1190_1051 n hn (by omega)
  · exact mod_170_151 n hn (by omega)
  · exact mod_85_16 n hn (by omega)

end FiveOverN
