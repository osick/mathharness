import FiveOverN.Solvable

/-!
# The class 1 modulo 2730, outside 1, 4, 6 and 12 modulo 23

An `n ≡ 1 (mod 2730)` whose residue modulo 23 is none of `1, 4, 6, 12` is a multiple of 23 or lies in
one of eighteen classes, one for each of the residues `2, 3, 5, 7, 8, 9, 10, 11, 13, …, 22` of `n`
modulo 23. A multiple of 23 is solvable because `5/23 = 1/5 + 1/58 + 1/6670`. Each of the eighteen
classes is an instance of the divisor-pair lemma with `5 x = n + a`, so that `5/n = 1/x + a/(n x)`, and
`a/(n x) = (d₁ + d₂)/(n x s)` with `d₁ + d₂ = a s`:

| `n mod 23` | `n`            | `a` | `x`           | `d₁`         | `d₂`     | `s`                    |
|------------|----------------|-----|---------------|--------------|----------|------------------------|
| 2          | `8970t + 8581` | 299 | `1794t + 1776`| `299t + 296` | `3`      | `t + 1`                |
| 3          | `690t + 601`   | 69  | `138t + 134`  | `2`          | `69t+67` | `t + 1`                |
| 5          | `115t + 51`    | 294 | `23(t+3)`     | `t+3`        | `23 n`   | `9t + 4`               |
| 7          | `690t + 421`   | 269 | `138(t+1)`    | `t+1`        | `23 n`   | `59t + 36`             |
| 8          | `345t + 31`    | 69  | `69t + 20`    | `1`          | `n x`    | `345t² + 131t + 9`     |
| 9          | `115t + 101`   | 14  | `23(t+1)`     | `t+1`        | `23 n`   | `189t + 166`           |
| 10         | `690t + 631`   | 59  | `138(t+1)`    | `t+1`        | `23 n`   | `269t + 246`           |
| 11         | `690t + 241`   | 69  | `138t + 62`   | `1`          | `2 n`    | `20t + 7`              |
| 13         | `2415t + 841`  | 69  | `483t + 182`  | `7`          | `n x/7`  | `2415t² + 1751t + 317` |
| 14         | `115t + 106`   | 9   | `23(t+1)`     | `t+1`        | `23 n`   | `294t + 271`           |
| 15         | `115t + 61`    | 54  | `23(t+1)`     | `t+1`        | `23 n`   | `49t + 26`             |
| 16         | `690t + 361`   | 69  | `138t + 86`   | `2`          | `n x/2`  | `690t² + 791t + 225`   |
| 17         | `115t + 86`    | 29  | `23(t+1)`     | `t+1`        | `n`      | `4t + 3`               |
| 18         | `115t + 41`    | 189 | `23(t+2)`     | `t+2`        | `23 n`   | `14t + 5`              |
| 19         | `115t + 111`   | 4   | `23(t+1)`     | `1`          | `23`     | `6`                    |
| 20         | `115t + 66`    | 49  | `23(t+1)`     | `t+1`        | `23 n`   | `54t + 31`             |
| 21         | `690t + 481`   | 69  | `138t + 110`  | `2`          | `n`      | `10t + 7`              |
| 22         | `115t + 91`    | 24  | `23(t+1)`     | `1`          | `23`     | `1`                    |

The triple is `x`, `y = (n x / d₁) s`, `z = (n x / d₂) s`; in each theorem it is written out as
polynomials in `t`.
-/

namespace FiveOverN

/-- `n = 23k`: `5/n = 1/(5k) + 1/(58k) + 1/(6670k)`. -/
theorem mod_23_0 (n : Nat) (hn : 2 ≤ n) (h : n % 23 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 23 * k := ⟨n / 23, by omega⟩
  exact ⟨5 * k, 58 * k, 6670 * k, by omega, by omega, by omega, by grind⟩

/-- `n = 8970t + 8581`, `x = 1794t + 1776 = 6(299t + 296)`, `s = t + 1`:
`5/n = 1/x + 1/(6 n (t+1)) + 1/(2 n (299t+296) (t+1))`. -/
theorem mod_8970_8581 (n : Nat) (hn : 2 ≤ n) (h : n % 8970 = 8581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8970 * t + 8581 := ⟨n / 8970, by omega⟩
  exact ⟨1794 * t + 1776, 6 * ((8970 * t + 8581) * (t + 1)),
    2 * ((8970 * t + 8581) * ((299 * t + 296) * (t + 1))), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))), by grind⟩

/-- `n = 690t + 601`, `x = 138t + 134 = 2(69t + 67)`, `s = t + 1`:
`5/n = 1/x + 1/(n (69t+67) (t+1)) + 1/(2 n (t+1))`. -/
theorem mod_690_601 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 601 := ⟨n / 690, by omega⟩
  exact ⟨138 * t + 134, (690 * t + 601) * ((69 * t + 67) * (t + 1)), 2 * ((690 * t + 601) * (t + 1)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 115t + 51`, `x = 23(t+3)`, `s = 9t + 4`: `5/n = 1/x + 1/(23 n s) + 1/((t+3) s)`. -/
theorem mod_115_51 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 51) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 51 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 3), 23 * ((115 * t + 51) * (9 * t + 4)), (t + 3) * (9 * t + 4), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 690t + 421`, `x = 138(t+1)`, `s = 59t + 36`: `5/n = 1/x + 1/(138 n s) + 1/(6(t+1) s)`. -/
theorem mod_690_421 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 421 := ⟨n / 690, by omega⟩
  exact ⟨138 * (t + 1), 138 * ((690 * t + 421) * (59 * t + 36)), 6 * ((t + 1) * (59 * t + 36)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 345t + 31`, `x = 69t + 20`, `s = 345t² + 131t + 9`: `5/n = 1/x + 1/(n x s) + 1/s`. -/
theorem mod_345_31 (n : Nat) (hn : 2 ≤ n) (h : n % 345 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 345 * t + 31 := ⟨n / 345, by omega⟩
  exact ⟨69 * t + 20, (345 * t + 31) * (69 * t + 20) * (345 * t * t + 131 * t + 9),
    345 * t * t + 131 * t + 9, by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 115t + 101`, `x = 23(t+1)`, `s = 189t + 166`: `5/n = 1/x + 1/(23 n s) + 1/((t+1) s)`. -/
theorem mod_115_101 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 101 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 101) * (189 * t + 166)), (t + 1) * (189 * t + 166), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 690t + 631`, `x = 138(t+1)`, `s = 269t + 246`: `5/n = 1/x + 1/(138 n s) + 1/(6(t+1) s)`. -/
theorem mod_690_631 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 631 := ⟨n / 690, by omega⟩
  exact ⟨138 * (t + 1), 138 * ((690 * t + 631) * (269 * t + 246)), 6 * ((t + 1) * (269 * t + 246)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 690t + 241`, `x = 138t + 62 = 2(69t + 31)`, `s = 20t + 7`:
`5/n = 1/x + 1/(n x s) + 1/((69t+31) s)`. -/
theorem mod_690_241 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 241 := ⟨n / 690, by omega⟩
  exact ⟨138 * t + 62, (690 * t + 241) * (138 * t + 62) * (20 * t + 7), (69 * t + 31) * (20 * t + 7),
    by omega, Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 2415t + 841`, `x = 483t + 182 = 7(69t + 26)`, `s = 2415t² + 1751t + 317`:
`5/n = 1/x + 1/(n (69t+26) s) + 1/(7 s)`. -/
theorem mod_2415_841 (n : Nat) (hn : 2 ≤ n) (h : n % 2415 = 841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2415 * t + 841 := ⟨n / 2415, by omega⟩
  exact ⟨483 * t + 182, (2415 * t + 841) * (69 * t + 26) * (2415 * t * t + 1751 * t + 317),
    7 * (2415 * t * t + 1751 * t + 317), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 115t + 106`, `x = 23(t+1)`, `s = 294t + 271`: `5/n = 1/x + 1/(23 n s) + 1/((t+1) s)`. -/
theorem mod_115_106 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 106 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 106) * (294 * t + 271)), (t + 1) * (294 * t + 271), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 115t + 61`, `x = 23(t+1)`, `s = 49t + 26`: `5/n = 1/x + 1/(23 n s) + 1/((t+1) s)`. -/
theorem mod_115_61 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 61 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 61) * (49 * t + 26)), (t + 1) * (49 * t + 26), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 690t + 361`, `x = 138t + 86 = 2(69t + 43)`, `s = 690t² + 791t + 225`:
`5/n = 1/x + 1/(n (69t+43) s) + 1/(2 s)`. -/
theorem mod_690_361 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 361 := ⟨n / 690, by omega⟩
  exact ⟨138 * t + 86, (690 * t + 361) * (69 * t + 43) * (690 * t * t + 791 * t + 225),
    2 * (690 * t * t + 791 * t + 225), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 115t + 86`, `x = 23(t+1)`, `s = 4t + 3`: `5/n = 1/x + 1/(23 n s) + 1/(x s)`. -/
theorem mod_115_86 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 86) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 86 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 86) * (4 * t + 3)), 23 * ((t + 1) * (4 * t + 3)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 115t + 41`, `x = 23(t+2)`, `s = 14t + 5`: `5/n = 1/x + 1/(23 n s) + 1/((t+2) s)`. -/
theorem mod_115_41 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 41 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 2), 23 * ((115 * t + 41) * (14 * t + 5)), (t + 2) * (14 * t + 5), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 115t + 111`, `x = 23(t+1)`, `s = 6`: `5/n = 1/x + 1/(138 n (t+1)) + 1/(6 n (t+1))`. -/
theorem mod_115_111 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 111 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 138 * ((115 * t + 111) * (t + 1)), 6 * ((115 * t + 111) * (t + 1)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 115t + 66`, `x = 23(t+1)`, `s = 54t + 31`: `5/n = 1/x + 1/(23 n s) + 1/((t+1) s)`. -/
theorem mod_115_66 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 66) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 66 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 66) * (54 * t + 31)), (t + 1) * (54 * t + 31), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 690t + 481`, `x = 138t + 110 = 2(69t + 55)`, `s = 10t + 7`:
`5/n = 1/x + 1/(n (69t+55) s) + 1/(x s)`. -/
theorem mod_690_481 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 481 := ⟨n / 690, by omega⟩
  exact ⟨138 * t + 110, (690 * t + 481) * (69 * t + 55) * (10 * t + 7), (138 * t + 110) * (10 * t + 7),
    by omega, Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 115t + 91`, `x = 23(t+1)`, `s = 1`: `5/n = 1/x + 1/(23 n (t+1)) + 1/(n (t+1))`. -/
theorem mod_115_91 (n : Nat) (hn : 2 ≤ n) (h : n % 115 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115 * t + 91 := ⟨n / 115, by omega⟩
  exact ⟨23 * (t + 1), 23 * ((115 * t + 91) * (t + 1)), (115 * t + 91) * (t + 1), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- The layer as one statement: every `n ≥ 2` with `n ≡ 1 (mod 2730)` and `n ≢ 1, 4, 6, 12 (mod 23)`
is solvable. Such an `n` is a multiple of 23 or has one of the eighteen other residues modulo 23, and so
lies in one of the nineteen classes above. The first step, `key`, lists the residues modulo 23 other
than `1, 4, 6, 12`; it takes them in three groups, `0, …, 7`, `8, …, 15` and `16, …, 22`. -/
theorem layer_23 (n : Nat) (hn : 2 ≤ n) (h2730 : n % 2730 = 1) (h1 : n % 23 ≠ 1) (h4 : n % 23 ≠ 4)
    (h6 : n % 23 ≠ 6) (h12 : n % 23 ≠ 12) : Solvable n := by
  have key : ∀ k : Nat, k < 23 → k ≠ 1 → k ≠ 4 → k ≠ 6 → k ≠ 12 →
      (k = 0 ∨ k = 2 ∨ k = 3 ∨ k = 5 ∨ k = 7 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 ∨ k = 13 ∨ k = 14 ∨
        k = 15 ∨ k = 16 ∨ k = 17 ∨ k = 18 ∨ k = 19 ∨ k = 20 ∨ k = 21 ∨ k = 22) := by
    clear hn h2730 h1 h4 h6 h12
    intro k hk h1 h4 h6 h12
    have hA : k = 0 ∨ k = 2 ∨ k = 3 ∨ k = 5 ∨ k = 7 ∨ 8 ≤ k := by omega
    have hB : k < 8 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 ∨ k = 13 ∨ k = 14 ∨ k = 15 ∨ 16 ≤ k := by
      omega
    have hC : k < 16 ∨ k = 16 ∨ k = 17 ∨ k = 18 ∨ k = 19 ∨ k = 20 ∨ k = 21 ∨ k = 22 := by omega
    rcases hA with rfl | rfl | rfl | rfl | rfl | hA <;> try decide
    rcases hB with hB | rfl | rfl | rfl | rfl | rfl | rfl | rfl | hB <;> try decide
    · omega
    rcases hC with hC | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> try decide
    omega
  have h23 := key (n % 23) (Nat.mod_lt n (by omega)) h1 h4 h6 h12
  clear key h1 h4 h6 h12
  rcases h23 with h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 | h23 |
    h23 | h23 | h23 | h23 | h23
  · exact mod_23_0 n hn h23
  · exact mod_8970_8581 n hn (by omega)
  · exact mod_690_601 n hn (by omega)
  · exact mod_115_51 n hn (by omega)
  · exact mod_690_421 n hn (by omega)
  · exact mod_345_31 n hn (by omega)
  · exact mod_115_101 n hn (by omega)
  · exact mod_690_631 n hn (by omega)
  · exact mod_690_241 n hn (by omega)
  · exact mod_2415_841 n hn (by omega)
  · exact mod_115_106 n hn (by omega)
  · exact mod_115_61 n hn (by omega)
  · exact mod_690_361 n hn (by omega)
  · exact mod_115_86 n hn (by omega)
  · exact mod_115_41 n hn (by omega)
  · exact mod_115_111 n hn (by omega)
  · exact mod_115_66 n hn (by omega)
  · exact mod_690_481 n hn (by omega)
  · exact mod_115_91 n hn (by omega)

end FiveOverN
