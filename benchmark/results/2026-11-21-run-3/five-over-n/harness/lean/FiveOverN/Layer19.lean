import FiveOverN.Solvable

/-!
# The class 1 modulo 278460: twelve residues modulo 19, ten pairs of residues modulo 23 and 19

Let `n ≡ 1 (mod 278460)`. If the residue of `n` modulo 19 is one of
`0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18`, or the pair `(n mod 23, n mod 19)` is one of
`(4,7), (4,10), (4,11), (4,12), (6,2), (6,7), (12,2), (12,7), (12,10), (12,12)`, then `n` is solvable.
A multiple of 19 is solvable because `5/19 = 1/4 + 1/152 + 1/152`. In the other cases `n` lies in one of
twenty-one classes, and each class is an instance of the divisor-pair lemma with `5 x = n + a`, so that
`5/n = 1/x + a/(n x)`, and `a/(n x) = (d₁ + d₂)/(n x s)` with `d₁ + d₂ = a s`:

| target     | `n`                    | `a`     | `x`                  | `d₁`    | `d₂`      | `s` |
|------------|------------------------|---------|----------------------|---------|-----------|-----|
| 3 | `190t + 41` | 19 | `38t + 12` | `1` | `nx/2` | `190t^2 + 101t + 13` |
| 4 | `95t + 61` | 129 | `19t + 38` | `19n` | `x/19` | `14t + 9` |
| 5 | `95t + 81` | 14 | `19t + 19` | `19n` | `x/19` | `129t + 110` |
| 6 | `380t + 101` | 19 | `76t + 24` | `2` | `nx/4` | `380t^2 + 221t + 32` |
| 9 | `190t + 161` | 29 | `38t + 38` | `x/38` | `38n` | `249t + 211` |
| 13 | `380t + 241` | 19 | `76t + 52` | `2` | `nx/4` | `380t^2 + 501t + 165` |
| 14 | `95t + 71` | 24 | `19t + 19` | `x/19` | `n` | `4t + 3` |
| 15 | `95t + 91` | 4 | `19t + 19` | `1` | `19` | `5` |
| 16 | `190t + 111` | 19 | `38t + 26` | `1` | `nx/2` | `190t^2 + 241t + 76` |
| 17 | `190t + 131` | 249 | `38t + 76` | `x/38` | `38n` | `29t + 20` |
| 18 | `95t + 56` | 19 | `19t + 15` | `1` | `n` | `5t + 3` |
| (4,7) | `4370t + 2971` | 19 | `874t + 598` | `1` | `46n` | `10580t + 7193` |
| (4,10) | `15295t + 9871` | 5424 | `3059t + 3059` | `x/3059` | `161n` | `454t + 293` |
| (4,11) | `4370t + 3431` | 19 | `874t + 690` | `23` | `x/46` | `t + 2` |
| (4,12) | `8740t + 1361` | 19 | `1748t + 276` | `x/92` | `92` | `t + 5` |
| (6,2) | `15295t + 14841` | 454 | `3059t + 3059` | `x/3059` | `161n` | `5424t + 5263` |
| (6,7) | `91770t + 13231` | 69 | `18354t + 2660` | `x/266` | `266` | `t + 4` |
| (12,2) | `170430t + 67471` | 2488979 | `34086t + 511290` | `x/17043` | `11362n` | `778t + 308` |
| (12,7) | `6555t + 4681` | 69 | `1311t + 950` | `19` | `x/19` | `t + 1` |
| (12,10) | `511290t + 273781` | 494 | `102258t + 54855` | `1` | `207n` | `214245t + 114722` |
| (12,12) | `8740t + 7441` | 1299 | `1748t + 1748` | `x/1748` | `92n` | `619t + 527` |

The target is the residue of `n` modulo 19, or the pair of its residues modulo 23 and modulo 19. The triple
is `x`, `y = (n x / d₁) s`, `z = (n x / d₂) s`; in each theorem it is written out in `t`.
-/

namespace FiveOverN

/-- `n = 19k`: `5/n = 1/(4k) + 1/(152k) + 1/(152k)`. -/
theorem mod_19_0 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 19 * k := ⟨n / 19, by omega⟩
  exact ⟨4 * k, 152 * k, 152 * k, by omega, by omega, by omega, by grind⟩

/-- `n ≡ 3 (mod 19)`: `n = 190 * t + 41`, `a = 19`, `x = 38 * t + 12`, `s = 190 * t * t + 101 * t + 13`.
-/
theorem mod_190_41 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 41) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 41 := ⟨n / 190, by omega⟩
  exact ⟨38 * t + 12, 2 * ((190 * t + 41) * ((19 * t + 6) * (190 * t * t + 101 * t + 13))),
    2 * (190 * t * t + 101 * t + 13),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 4 (mod 19)`: `n = 95 * t + 61`, `a = 129`, `x = 19 * t + 38`, `s = 14 * t + 9`. -/
theorem mod_95_61 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 61 := ⟨n / 95, by omega⟩
  exact ⟨19 * t + 38, (t + 2) * (14 * t + 9),
    19 * ((95 * t + 61) * (14 * t + 9)),
    by omega, Nat.mul_pos (by omega) (by omega),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 5 (mod 19)`: `n = 95 * t + 81`, `a = 14`, `x = 19 * t + 19`, `s = 129 * t + 110`. -/
theorem mod_95_81 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 81) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 81 := ⟨n / 95, by omega⟩
  exact ⟨19 * t + 19, (t + 1) * (129 * t + 110),
    19 * ((95 * t + 81) * (129 * t + 110)),
    by omega, Nat.mul_pos (by omega) (by omega),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 6 (mod 19)`: `n = 380 * t + 101`, `a = 19`, `x = 76 * t + 24`, `s = 380 * t * t + 221 * t +
32`. -/
theorem mod_380_101 (n : Nat) (hn : 2 ≤ n) (h : n % 380 = 101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 380 * t + 101 := ⟨n / 380, by omega⟩
  exact ⟨76 * t + 24, 2 * ((380 * t + 101) * ((19 * t + 6) * (380 * t * t + 221 * t + 32))),
    4 * (380 * t * t + 221 * t + 32),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 9 (mod 19)`: `n = 190 * t + 161`, `a = 29`, `x = 38 * t + 38`, `s = 249 * t + 211`. -/
theorem mod_190_161 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 161 := ⟨n / 190, by omega⟩
  exact ⟨38 * t + 38, 38 * ((190 * t + 161) * (249 * t + 211)),
    (t + 1) * (249 * t + 211),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 13 (mod 19)`: `n = 380 * t + 241`, `a = 19`, `x = 76 * t + 52`, `s = 380 * t * t + 501 * t +
165`. -/
theorem mod_380_241 (n : Nat) (hn : 2 ≤ n) (h : n % 380 = 241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 380 * t + 241 := ⟨n / 380, by omega⟩
  exact ⟨76 * t + 52, 2 * ((380 * t + 241) * ((19 * t + 13) * (380 * t * t + 501 * t + 165))),
    4 * (380 * t * t + 501 * t + 165),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 14 (mod 19)`: `n = 95 * t + 71`, `a = 24`, `x = 19 * t + 19`, `s = 4 * t + 3`. -/
theorem mod_95_71 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 71) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 71 := ⟨n / 95, by omega⟩
  exact ⟨19 * t + 19, 19 * ((95 * t + 71) * (4 * t + 3)),
    19 * ((t + 1) * (4 * t + 3)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 15 (mod 19)`: `n = 95 * t + 91`, `a = 4`, `x = 19 * t + 19`, `s = 5`. -/
theorem mod_95_91 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 91 := ⟨n / 95, by omega⟩
  exact ⟨19 * t + 19, 95 * ((95 * t + 91) * (t + 1)),
    5 * ((95 * t + 91) * (t + 1)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 16 (mod 19)`: `n = 190 * t + 111`, `a = 19`, `x = 38 * t + 26`, `s = 190 * t * t + 241 * t +
76`. -/
theorem mod_190_111 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 111 := ⟨n / 190, by omega⟩
  exact ⟨38 * t + 26, 2 * ((190 * t + 111) * ((19 * t + 13) * (190 * t * t + 241 * t + 76))),
    2 * (190 * t * t + 241 * t + 76),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 17 (mod 19)`: `n = 190 * t + 131`, `a = 249`, `x = 38 * t + 76`, `s = 29 * t + 20`. -/
theorem mod_190_131 (n : Nat) (hn : 2 ≤ n) (h : n % 190 = 131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190 * t + 131 := ⟨n / 190, by omega⟩
  exact ⟨38 * t + 76, 38 * ((190 * t + 131) * (29 * t + 20)),
    (t + 2) * (29 * t + 20),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 18 (mod 19)`: `n = 95 * t + 56`, `a = 19`, `x = 19 * t + 15`, `s = 5 * t + 3`. -/
theorem mod_95_56 (n : Nat) (hn : 2 ≤ n) (h : n % 95 = 56) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95 * t + 56 := ⟨n / 95, by omega⟩
  exact ⟨19 * t + 15, (95 * t + 56) * ((19 * t + 15) * (5 * t + 3)),
    (19 * t + 15) * (5 * t + 3),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 4 (mod 23)`, `n ≡ 7 (mod 19)`: `n = 4370 * t + 2971`, `a = 19`, `x = 874 * t + 598`, `s = 10580
* t + 7193`. -/
theorem mod_4370_2971 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 2971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 2971 := ⟨n / 4370, by omega⟩
  exact ⟨874 * t + 598, 46 * ((4370 * t + 2971) * ((19 * t + 13) * (10580 * t + 7193))),
    (19 * t + 13) * (10580 * t + 7193),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 4 (mod 23)`, `n ≡ 10 (mod 19)`: `n = 15295 * t + 9871`, `a = 5424`, `x = 3059 * t + 3059`, `s =
454 * t + 293`. -/
theorem mod_15295_9871 (n : Nat) (hn : 2 ≤ n) (h : n % 15295 = 9871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15295 * t + 9871 := ⟨n / 15295, by omega⟩
  exact ⟨3059 * t + 3059, 3059 * ((15295 * t + 9871) * (454 * t + 293)),
    19 * ((t + 1) * (454 * t + 293)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 4 (mod 23)`, `n ≡ 11 (mod 19)`: `n = 4370 * t + 3431`, `a = 19`, `x = 874 * t + 690`, `s = t +
2`. -/
theorem mod_4370_3431 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 3431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 3431 := ⟨n / 4370, by omega⟩
  exact ⟨874 * t + 690, 2 * ((4370 * t + 3431) * ((19 * t + 15) * (t + 2))),
    46 * ((4370 * t + 3431) * (t + 2)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 4 (mod 23)`, `n ≡ 12 (mod 19)`: `n = 8740 * t + 1361`, `a = 19`, `x = 1748 * t + 276`, `s = t +
5`. -/
theorem mod_8740_1361 (n : Nat) (hn : 2 ≤ n) (h : n % 8740 = 1361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8740 * t + 1361 := ⟨n / 8740, by omega⟩
  exact ⟨1748 * t + 276, 92 * ((8740 * t + 1361) * (t + 5)),
    (8740 * t + 1361) * ((19 * t + 3) * (t + 5)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 6 (mod 23)`, `n ≡ 2 (mod 19)`: `n = 15295 * t + 14841`, `a = 454`, `x = 3059 * t + 3059`, `s =
5424 * t + 5263`. -/
theorem mod_15295_14841 (n : Nat) (hn : 2 ≤ n) (h : n % 15295 = 14841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15295 * t + 14841 := ⟨n / 15295, by omega⟩
  exact ⟨3059 * t + 3059, 3059 * ((15295 * t + 14841) * (5424 * t + 5263)),
    19 * ((t + 1) * (5424 * t + 5263)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 6 (mod 23)`, `n ≡ 7 (mod 19)`: `n = 91770 * t + 13231`, `a = 69`, `x = 18354 * t + 2660`, `s =
t + 4`. -/
theorem mod_91770_13231 (n : Nat) (hn : 2 ≤ n) (h : n % 91770 = 13231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 91770 * t + 13231 := ⟨n / 91770, by omega⟩
  exact ⟨18354 * t + 2660, 266 * ((91770 * t + 13231) * (t + 4)),
    (91770 * t + 13231) * ((69 * t + 10) * (t + 4)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 12 (mod 23)`, `n ≡ 2 (mod 19)`: `n = 170430 * t + 67471`, `a = 2488979`, `x = 34086 * t +
511290`, `s = 778 * t + 308`. -/
theorem mod_170430_67471 (n : Nat) (hn : 2 ≤ n) (h : n % 170430 = 67471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170430 * t + 67471 := ⟨n / 170430, by omega⟩
  exact ⟨34086 * t + 511290, 17043 * ((170430 * t + 67471) * (778 * t + 308)),
    3 * ((t + 15) * (778 * t + 308)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 12 (mod 23)`, `n ≡ 7 (mod 19)`: `n = 6555 * t + 4681`, `a = 69`, `x = 1311 * t + 950`, `s = t +
1`. -/
theorem mod_6555_4681 (n : Nat) (hn : 2 ≤ n) (h : n % 6555 = 4681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6555 * t + 4681 := ⟨n / 6555, by omega⟩
  exact ⟨1311 * t + 950, (6555 * t + 4681) * ((69 * t + 50) * (t + 1)),
    19 * ((6555 * t + 4681) * (t + 1)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n ≡ 12 (mod 23)`, `n ≡ 10 (mod 19)`: `n = 511290 * t + 273781`, `a = 494`, `x = 102258 * t +
54855`, `s = 214245 * t + 114722`. -/
theorem mod_511290_273781 (n : Nat) (hn : 2 ≤ n) (h : n % 511290 = 273781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 511290 * t + 273781 := ⟨n / 511290, by omega⟩
  exact ⟨102258 * t + 54855, 207 * ((511290 * t + 273781) * ((494 * t + 265) * (214245 * t + 114722))),
    (494 * t + 265) * (214245 * t + 114722),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n ≡ 12 (mod 23)`, `n ≡ 12 (mod 19)`: `n = 8740 * t + 7441`, `a = 1299`, `x = 1748 * t + 1748`, `s =
619 * t + 527`. -/
theorem mod_8740_7441 (n : Nat) (hn : 2 ≤ n) (h : n % 8740 = 7441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8740 * t + 7441 := ⟨n / 8740, by omega⟩
  exact ⟨1748 * t + 1748, 1748 * ((8740 * t + 7441) * (619 * t + 527)),
    19 * ((t + 1) * (619 * t + 527)),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-! ## The classes

For each target, the class of `n`: from `n ≡ 1 (mod 278460)` first `n ≡ 1 (mod m)` for the divisor `m` of
278460 that the class needs, then the class modulo `19 m`, and for a pair the class modulo `437 m`, by the
Chinese remainder theorem (`omega`, one modulus at a time, with the hypotheses not needed cleared). -/

theorem layer_19_class_190_41 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 3) :
    n % 190 = 41 := by
  have hm : n % 10 = 1 := by omega
  clear h
  omega

theorem layer_19_class_95_61 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 4) :
    n % 95 = 61 := by
  have hm : n % 5 = 1 := by omega
  clear h
  omega

theorem layer_19_class_95_81 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 5) :
    n % 95 = 81 := by
  have hm : n % 5 = 1 := by omega
  clear h
  omega

theorem layer_19_class_380_101 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 6) :
    n % 380 = 101 := by
  have hm : n % 20 = 1 := by omega
  clear h
  omega

theorem layer_19_class_190_161 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 9) :
    n % 190 = 161 := by
  have hm : n % 10 = 1 := by omega
  clear h
  omega

theorem layer_19_class_380_241 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 13) :
    n % 380 = 241 := by
  have hm : n % 20 = 1 := by omega
  clear h
  omega

theorem layer_19_class_95_71 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 14) :
    n % 95 = 71 := by
  have hm : n % 5 = 1 := by omega
  clear h
  omega

theorem layer_19_class_95_91 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 15) :
    n % 95 = 91 := by
  have hm : n % 5 = 1 := by omega
  clear h
  omega

theorem layer_19_class_190_111 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 16) :
    n % 190 = 111 := by
  have hm : n % 10 = 1 := by omega
  clear h
  omega

theorem layer_19_class_190_131 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 17) :
    n % 190 = 131 := by
  have hm : n % 10 = 1 := by omega
  clear h
  omega

theorem layer_19_class_95_56 (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = 18) :
    n % 95 = 56 := by
  have hm : n % 5 = 1 := by omega
  clear h
  omega

theorem layer_19_class_4370_2971 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 4)
    (h19 : n % 19 = 7) : n % 4370 = 2971 := by
  have hm : n % 10 = 1 := by clear h23 h19; omega
  have h1 : n % 190 = 121 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_15295_9871 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 4)
    (h19 : n % 19 = 10) : n % 15295 = 9871 := by
  have hm : n % 35 = 1 := by clear h23 h19; omega
  have h1 : n % 665 = 561 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_4370_3431 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 4)
    (h19 : n % 19 = 11) : n % 4370 = 3431 := by
  have hm : n % 10 = 1 := by clear h23 h19; omega
  have h1 : n % 190 = 11 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_8740_1361 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 4)
    (h19 : n % 19 = 12) : n % 8740 = 1361 := by
  have hm : n % 20 = 1 := by clear h23 h19; omega
  have h1 : n % 380 = 221 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_15295_14841 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 6)
    (h19 : n % 19 = 2) : n % 15295 = 14841 := by
  have hm : n % 35 = 1 := by clear h23 h19; omega
  have h1 : n % 665 = 211 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_91770_13231 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 6)
    (h19 : n % 19 = 7) : n % 91770 = 13231 := by
  have hm : n % 210 = 1 := by clear h23 h19; omega
  have h1 : n % 3990 = 1261 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_170430_67471 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 12)
    (h19 : n % 19 = 2) : n % 170430 = 67471 := by
  have hm : n % 390 = 1 := by clear h23 h19; omega
  have h1 : n % 7410 = 781 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_6555_4681 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 12)
    (h19 : n % 19 = 7) : n % 6555 = 4681 := by
  have hm : n % 15 = 1 := by clear h23 h19; omega
  have h1 : n % 285 = 121 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_511290_273781 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 12)
    (h19 : n % 19 = 10) : n % 511290 = 273781 := by
  have hm : n % 1170 = 1 := by clear h23 h19; omega
  have h1 : n % 22230 = 7021 := by clear h h23; omega
  clear h hm h19
  omega

theorem layer_19_class_8740_7441 (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = 12)
    (h19 : n % 19 = 12) : n % 8740 = 7441 := by
  have hm : n % 20 = 1 := by clear h23 h19; omega
  have h1 : n % 380 = 221 := by clear h h23; omega
  clear h hm h19
  omega

/-- The layer as one statement: an `n ≥ 2` with `n ≡ 1 (mod 278460)` whose residue modulo 19 is one of
`0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18`, or whose pair of residues modulo 23 and modulo 19 is one of the
ten pairs `(4,7), (4,10), (4,11), (4,12), (6,2), (6,7), (12,2), (12,7), (12,10), (12,12)`, is solvable.
Such an `n` is a multiple of 19 or lies in one of the twenty-one classes above. -/
theorem layer_19 (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
    (hc : n % 19 = 0 ∨ n % 19 = 3 ∨ n % 19 = 4 ∨ n % 19 = 5 ∨ n % 19 = 6 ∨ n % 19 = 9 ∨ n % 19 = 13 ∨
      n % 19 = 14 ∨ n % 19 = 15 ∨ n % 19 = 16 ∨ n % 19 = 17 ∨ n % 19 = 18 ∨ (n % 23 = 4 ∧ n % 19 = 7) ∨
      (n % 23 = 4 ∧ n % 19 = 10) ∨ (n % 23 = 4 ∧ n % 19 = 11) ∨ (n % 23 = 4 ∧ n % 19 = 12) ∨
      (n % 23 = 6 ∧ n % 19 = 2) ∨ (n % 23 = 6 ∧ n % 19 = 7) ∨ (n % 23 = 12 ∧ n % 19 = 2) ∨
      (n % 23 = 12 ∧ n % 19 = 7) ∨ (n % 23 = 12 ∧ n % 19 = 10) ∨ (n % 23 = 12 ∧ n % 19 = 12)) :
    Solvable n := by
  rcases hc with h19 | h19 | h19 | h19 | h19 | h19 | h19 | h19 | h19 | h19 | h19 | h19 | ⟨h23, h19⟩ |
    ⟨h23, h19⟩ | ⟨h23, h19⟩ | ⟨h23, h19⟩ | ⟨h23, h19⟩ | ⟨h23, h19⟩ | ⟨h23, h19⟩ | ⟨h23, h19⟩ |
    ⟨h23, h19⟩ | ⟨h23, h19⟩
  · exact mod_19_0 n hn h19
  · exact mod_190_41 n hn (layer_19_class_190_41 n h h19)
  · exact mod_95_61 n hn (layer_19_class_95_61 n h h19)
  · exact mod_95_81 n hn (layer_19_class_95_81 n h h19)
  · exact mod_380_101 n hn (layer_19_class_380_101 n h h19)
  · exact mod_190_161 n hn (layer_19_class_190_161 n h h19)
  · exact mod_380_241 n hn (layer_19_class_380_241 n h h19)
  · exact mod_95_71 n hn (layer_19_class_95_71 n h h19)
  · exact mod_95_91 n hn (layer_19_class_95_91 n h h19)
  · exact mod_190_111 n hn (layer_19_class_190_111 n h h19)
  · exact mod_190_131 n hn (layer_19_class_190_131 n h h19)
  · exact mod_95_56 n hn (layer_19_class_95_56 n h h19)
  · exact mod_4370_2971 n hn (layer_19_class_4370_2971 n h h23 h19)
  · exact mod_15295_9871 n hn (layer_19_class_15295_9871 n h h23 h19)
  · exact mod_4370_3431 n hn (layer_19_class_4370_3431 n h h23 h19)
  · exact mod_8740_1361 n hn (layer_19_class_8740_1361 n h h23 h19)
  · exact mod_15295_14841 n hn (layer_19_class_15295_14841 n h h23 h19)
  · exact mod_91770_13231 n hn (layer_19_class_91770_13231 n h h23 h19)
  · exact mod_170430_67471 n hn (layer_19_class_170430_67471 n h h23 h19)
  · exact mod_6555_4681 n hn (layer_19_class_6555_4681 n h h23 h19)
  · exact mod_511290_273781 n hn (layer_19_class_511290_273781 n h h23 h19)
  · exact mod_8740_7441 n hn (layer_19_class_8740_7441 n h h23 h19)

end FiveOverN
