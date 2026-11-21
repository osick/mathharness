import FiveOverN.Key

namespace FiveOverN

theorem mod_1449_1324 (n : Nat) (hn : 2 ≤ n) (h : n % 1449 = 1324) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1449 * t + 1324 := ⟨n / 1449, by omega⟩
  exact keyII _ (58 * t + 53) 5 58 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1450_421 (n : Nat) (hn : 2 ≤ n) (h : n % 1450 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1450 * t + 421 := ⟨n / 1450, by omega⟩
  exact key _ (290 * t + 90) 29 (1450 * t * t + 871 * t + 131) 10 ((29 * t + 9) * (1450 * t + 421)) ((1450 * t + 421) * (29 * t + 9)) 10
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1450_1371 (n : Nat) (hn : 2 ≤ n) (h : n % 1450 = 1371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1450 * t + 1371 := ⟨n / 1450, by omega⟩
  exact key _ (290 * t + 280) 29 (1 * t + 1) 1 (29 * t + 28) ((1450 * t + 1371) * (290 * t + 280)) (10 * (1450 * t + 1371))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1550_481 (n : Nat) (hn : 2 ≤ n) (h : n % 1550 = 481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1550 * t + 481 := ⟨n / 1550, by omega⟩
  exact keyI _ (29 * t + 9) 310 (1 * t + 11) 1 29 (by omega) (by omega) (by omega)

theorem mod_1550_1521 (n : Nat) (hn : 2 ≤ n) (h : n % 1550 = 1521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1550 * t + 1521 := ⟨n / 1550, by omega⟩
  exact keyI _ (16569 * t + 16259) 310 (1 * t + 1) 1 16569 (by omega) (by omega) (by omega)

theorem mod_1595_366 (n : Nat) (hn : 2 ≤ n) (h : n % 1595 = 366) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1595 * t + 366 := ⟨n / 1595, by omega⟩
  exact keyI _ (414 * t + 95) 319 (1 * t + 1) 1 414 (by omega) (by omega) (by omega)

theorem mod_1595_466 (n : Nat) (hn : 2 ≤ n) (h : n % 1595 = 466) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1595 * t + 466 := ⟨n / 1595, by omega⟩
  exact key _ (319 * t + 99) 29 (1595 * t * t + 961 * t + 145) 11 ((29 * t + 9) * (1595 * t + 466)) ((1595 * t + 466) * (29 * t + 9)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1595_1181 (n : Nat) (hn : 2 ≤ n) (h : n % 1595 = 1181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1595 * t + 1181 := ⟨n / 1595, by omega⟩
  exact keyI _ (1229 * t + 910) 319 (1 * t + 1) 1 1229 (by omega) (by omega) (by omega)

theorem mod_1645_1016 (n : Nat) (hn : 2 ≤ n) (h : n % 1645 = 1016) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1645 * t + 1016 := ⟨n / 1645, by omega⟩
  exact keyI _ (34 * t + 21) 47 (1 * t + 2) 7 34 (by omega) (by omega) (by omega)

theorem mod_1645_1611 (n : Nat) (hn : 2 ≤ n) (h : n % 1645 = 1611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1645 * t + 1611 := ⟨n / 1645, by omega⟩
  exact keyI _ (2274 * t + 2227) 47 (1 * t + 1) 7 2274 (by omega) (by omega) (by omega)

theorem mod_1674_991 (n : Nat) (hn : 2 ≤ n) (h : n % 1674 = 991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1674 * t + 991 := ⟨n / 1674, by omega⟩
  exact keyII _ (5 * t + 3) 67 5 1 (1 * t + 14) (by omega) (by omega) (by omega)

theorem mod_1674_1549 (n : Nat) (hn : 2 ≤ n) (h : n % 1674 = 1549) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1674 * t + 1549 := ⟨n / 1674, by omega⟩
  exact keyII _ (67 * t + 62) 5 67 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1705_1121 (n : Nat) (hn : 2 ≤ n) (h : n % 1705 = 1121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1705 * t + 1121 := ⟨n / 1705, by omega⟩
  exact keyI _ (254 * t + 167) 341 (1 * t + 2) 1 254 (by omega) (by omega) (by omega)

theorem mod_1705_1451 (n : Nat) (hn : 2 ≤ n) (h : n % 1705 = 1451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1705 * t + 1451 := ⟨n / 1705, by omega⟩
  exact keyI _ (2289 * t + 1948) 341 (1 * t + 1) 1 2289 (by omega) (by omega) (by omega)

theorem mod_1705_1486 (n : Nat) (hn : 2 ≤ n) (h : n % 1705 = 1486) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1705 * t + 1486 := ⟨n / 1705, by omega⟩
  exact keyI _ (109 * t + 95) 341 (1 * t + 4) 1 109 (by omega) (by omega) (by omega)

theorem mod_1705_1596 (n : Nat) (hn : 2 ≤ n) (h : n % 1705 = 1596) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1705 * t + 1596 := ⟨n / 1705, by omega⟩
  exact keyI _ (5334 * t + 4993) 341 (1 * t + 1) 1 5334 (by omega) (by omega) (by omega)

theorem mod_1725_1156 (n : Nat) (hn : 2 ≤ n) (h : n % 1725 = 1156) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1725 * t + 1156 := ⟨n / 1725, by omega⟩
  exact key _ (345 * t + 245) 69 (1725 * t * t + 2381 * t + 821) 5 ((69 * t + 49) * (1725 * t + 1156)) ((1725 * t + 1156) * (69 * t + 49)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1739_413 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 413) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 413 := ⟨n / 1739, by omega⟩
  exact keyII _ (4 * t + 1) 87 4 1 (1 * t + 22) (by omega) (by omega) (by omega)

theorem mod_1739_570 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 570) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 570 := ⟨n / 1739, by omega⟩
  exact keyII _ (3 * t + 1) 29 3 4 (1 * t + 10) (by omega) (by omega) (by omega)

theorem mod_1739_1559 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 1559) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 1559 := ⟨n / 1739, by omega⟩
  exact keyII _ (29 * t + 26) 3 29 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1739_1565 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 1565) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 1565 := ⟨n / 1739, by omega⟩
  exact keyII _ (1 * t + 1) 174 1 2 (1 * t + 175) (by omega) (by omega) (by omega)

theorem mod_1739_1659 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 1659) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 1659 := ⟨n / 1739, by omega⟩
  exact keyII _ (87 * t + 83) 4 87 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1739_1729 (n : Nat) (hn : 2 ≤ n) (h : n % 1739 = 1729) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739 * t + 1729 := ⟨n / 1739, by omega⟩
  exact keyII _ (174 * t + 173) 1 174 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1850_451 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 451 := ⟨n / 1850, by omega⟩
  exact key _ (370 * t + 105) 74 (1850 * t * t + 976 * t + 128) 1 ((74 * t + 21) * (1850 * t + 451)) ((1850 * t + 451) * (370 * t + 105)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1850_951 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 951 := ⟨n / 1850, by omega⟩
  exact keyI _ (249 * t + 128) 370 (1 * t + 2) 1 249 (by omega) (by omega) (by omega)

theorem mod_1850_1251 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 1251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 1251 := ⟨n / 1850, by omega⟩
  exact key _ (370 * t + 265) 74 (1850 * t * t + 2576 * t + 896) 1 ((74 * t + 53) * (1850 * t + 1251)) ((1850 * t + 1251) * (370 * t + 265)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1850_1531 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 1531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 1531 := ⟨n / 1850, by omega⟩
  exact keyI _ (29 * t + 24) 5 (1 * t + 1) 74 29 (by omega) (by omega) (by omega)

theorem mod_1850_1601 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 1601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 1601 := ⟨n / 1850, by omega⟩
  exact keyI _ (2749 * t + 2379) 370 (1 * t + 1) 1 2749 (by omega) (by omega) (by omega)

theorem mod_1850_1821 (n : Nat) (hn : 2 ≤ n) (h : n % 1850 = 1821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1850 * t + 1821 := ⟨n / 1850, by omega⟩
  exact keyI _ (319 * t + 314) 5 (1 * t + 1) 74 319 (by omega) (by omega) (by omega)

theorem mod_1974_379 (n : Nat) (hn : 2 ≤ n) (h : n % 1974 = 379) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1974 * t + 379 := ⟨n / 1974, by omega⟩
  exact keyII _ (5 * t + 1) 79 5 1 (1 * t + 16) (by omega) (by omega) (by omega)

theorem mod_1974_1849 (n : Nat) (hn : 2 ≤ n) (h : n % 1974 = 1849) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1974 * t + 1849 := ⟨n / 1974, by omega⟩
  exact keyII _ (79 * t + 74) 5 79 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2009_1317 (n : Nat) (hn : 2 ≤ n) (h : n % 2009 = 1317) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2009 * t + 1317 := ⟨n / 2009, by omega⟩
  exact keyII _ (3 * t + 2) 67 3 2 (1 * t + 23) (by omega) (by omega) (by omega)

theorem mod_2009_1919 (n : Nat) (hn : 2 ≤ n) (h : n % 2009 = 1919) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2009 * t + 1919 := ⟨n / 2009, by omega⟩
  exact keyII _ (67 * t + 64) 3 67 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2035_1616 (n : Nat) (hn : 2 ≤ n) (h : n % 2035 = 1616) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2035 * t + 1616 := ⟨n / 2035, by omega⟩
  exact keyI _ 1 407 12 (34 * t + 27) 34 (by omega) (by omega) (by omega)

theorem mod_2035_2001 (n : Nat) (hn : 2 ≤ n) (h : n % 2035 = 2001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2035 * t + 2001 := ⟨n / 2035, by omega⟩
  exact key _ (407 * t + 407) 34 (12) 1 407 ((2035 * t + 2001) * (407 * t + 407)) ((2035 * t + 2001) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2050_921 (n : Nat) (hn : 2 ≤ n) (h : n % 2050 = 921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2050 * t + 921 := ⟨n / 2050, by omega⟩
  exact keyI _ 2 205 3 (69 * t + 31) 69 (by omega) (by omega) (by omega)

theorem mod_2050_1981 (n : Nat) (hn : 2 ≤ n) (h : n % 2050 = 1981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2050 * t + 1981 := ⟨n / 2050, by omega⟩
  exact key _ (410 * t + 410) 69 (3) 2 205 ((2050 * t + 1981) * (205 * t + 205)) ((2050 * t + 1981) * (2 * t + 2))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2175_1171 (n : Nat) (hn : 2 ≤ n) (h : n % 2175 = 1171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2175 * t + 1171 := ⟨n / 2175, by omega⟩
  exact key _ (435 * t + 240) 29 (375 * t + 202) 3 (5 * (2175 * t + 1171)) ((2175 * t + 1171) * (145 * t + 80)) (87 * t + 48)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2255_1891 (n : Nat) (hn : 2 ≤ n) (h : n % 2255 = 1891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2255 * t + 1891 := ⟨n / 2255, by omega⟩
  exact keyI _ (254 * t + 213) 41 (1 * t + 1) 11 254 (by omega) (by omega) (by omega)

theorem mod_2255_1941 (n : Nat) (hn : 2 ≤ n) (h : n % 2255 = 1941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2255 * t + 1941 := ⟨n / 2255, by omega⟩
  exact keyI _ (79 * t + 68) 11 (1 * t + 1) 41 79 (by omega) (by omega) (by omega)

theorem mod_2255_2001 (n : Nat) (hn : 2 ≤ n) (h : n % 2255 = 2001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2255 * t + 2001 := ⟨n / 2255, by omega⟩
  exact keyI _ (364 * t + 323) 41 (1 * t + 1) 11 364 (by omega) (by omega) (by omega)

theorem mod_2255_2176 (n : Nat) (hn : 2 ≤ n) (h : n % 2255 = 2176) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2255 * t + 2176 := ⟨n / 2255, by omega⟩
  exact keyI _ (314 * t + 303) 11 (1 * t + 1) 41 314 (by omega) (by omega) (by omega)

theorem mod_2294_253 (n : Nat) (hn : 2 ≤ n) (h : n % 2294 = 253) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2294 * t + 253 := ⟨n / 2294, by omega⟩
  exact keyII _ (9 * t + 1) 17 9 3 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_2294_759 (n : Nat) (hn : 2 ≤ n) (h : n % 2294 = 759) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2294 * t + 759 := ⟨n / 2294, by omega⟩
  exact keyII _ (3 * t + 1) 17 3 9 (1 * t + 6) (by omega) (by omega) (by omega)

theorem mod_2294_1079 (n : Nat) (hn : 2 ≤ n) (h : n % 2294 = 1079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2294 * t + 1079 := ⟨n / 2294, by omega⟩
  exact keyII _ (17 * t + 8) 9 17 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2294_1889 (n : Nat) (hn : 2 ≤ n) (h : n % 2294 = 1889) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2294 * t + 1889 := ⟨n / 2294, by omega⟩
  exact keyII _ (17 * t + 14) 3 17 9 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2325_1351 (n : Nat) (hn : 2 ≤ n) (h : n % 2325 = 1351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2325 * t + 1351 := ⟨n / 2325, by omega⟩
  exact keyI _ (74 * t + 43) 31 (1 * t + 1) 15 74 (by omega) (by omega) (by omega)

theorem mod_2325_2251 (n : Nat) (hn : 2 ≤ n) (h : n % 2325 = 2251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2325 * t + 2251 := ⟨n / 2325, by omega⟩
  exact keyI _ (974 * t + 943) 31 (1 * t + 1) 15 974 (by omega) (by omega) (by omega)

theorem mod_2350_2231 (n : Nat) (hn : 2 ≤ n) (h : n % 2350 = 2231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2350 * t + 2231 := ⟨n / 2350, by omega⟩
  exact keyI _ 2 235 3 (79 * t + 75) 79 (by omega) (by omega) (by omega)

theorem mod_2460_1501 (n : Nat) (hn : 2 ≤ n) (h : n % 2460 = 1501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2460 * t + 1501 := ⟨n / 2460, by omega⟩
  exact keyI _ (59 * t + 36) 82 (1 * t + 2) 6 59 (by omega) (by omega) (by omega)

theorem mod_2460_2401 (n : Nat) (hn : 2 ≤ n) (h : n % 2460 = 2401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2460 * t + 2401 := ⟨n / 2460, by omega⟩
  exact keyI _ (3419 * t + 3337) 82 (1 * t + 1) 6 3419 (by omega) (by omega) (by omega)

theorem mod_2530_2511 (n : Nat) (hn : 2 ≤ n) (h : n % 2530 = 2511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2530 * t + 2511 := ⟨n / 2530, by omega⟩
  exact keyI _ (33689 * t + 33436) 253 (1 * t + 1) 2 33689 (by omega) (by omega) (by omega)

theorem mod_2585_1101 (n : Nat) (hn : 2 ≤ n) (h : n % 2585 = 1101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2585 * t + 1101 := ⟨n / 2585, by omega⟩
  exact keyI _ (54 * t + 23) 517 (1 * t + 10) 1 54 (by omega) (by omega) (by omega)

theorem mod_2585_1961 (n : Nat) (hn : 2 ≤ n) (h : n % 2585 = 1961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2585 * t + 1961 := ⟨n / 2585, by omega⟩
  exact keyI _ 11 47 2 (29 * t + 22) 29 (by omega) (by omega) (by omega)

theorem mod_2585_2061 (n : Nat) (hn : 2 ≤ n) (h : n % 2585 = 2061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2585 * t + 2061 := ⟨n / 2585, by omega⟩
  exact keyI _ 1 517 7 (74 * t + 59) 74 (by omega) (by omega) (by omega)

theorem mod_2585_2531 (n : Nat) (hn : 2 ≤ n) (h : n % 2585 = 2531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2585 * t + 2531 := ⟨n / 2585, by omega⟩
  exact keyI _ (24749 * t + 24232) 517 (1 * t + 1) 1 24749 (by omega) (by omega) (by omega)

theorem mod_2695_1506 (n : Nat) (hn : 2 ≤ n) (h : n % 2695 = 1506) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2695 * t + 1506 := ⟨n / 2695, by omega⟩
  exact keyI _ (34 * t + 19) 49 (1 * t + 2) 11 34 (by omega) (by omega) (by omega)

theorem mod_2755_381 (n : Nat) (hn : 2 ≤ n) (h : n % 2755 = 381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2755 * t + 381 := ⟨n / 2755, by omega⟩
  exact keyI _ (94 * t + 13) 551 (1 * t + 6) 1 94 (by omega) (by omega) (by omega)

theorem mod_2755_1721 (n : Nat) (hn : 2 ≤ n) (h : n % 2755 = 1721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2755 * t + 1721 := ⟨n / 2755, by omega⟩
  exact key _ (551 * t + 348) 19 (2755 * t * t + 3461 * t + 1087) 1 ((19 * t + 12) * (2755 * t + 1721)) ((2755 * t + 1721) * (551 * t + 348)) 29
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2755_2196 (n : Nat) (hn : 2 ≤ n) (h : n % 2755 = 2196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2755 * t + 2196 := ⟨n / 2755, by omega⟩
  exact keyI _ 1 551 8 (69 * t + 55) 69 (by omega) (by omega) (by omega)

theorem mod_2755_2591 (n : Nat) (hn : 2 ≤ n) (h : n % 2755 = 2591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2755 * t + 2591 := ⟨n / 2755, by omega⟩
  exact key _ (551 * t + 522) 19 (1 * t + 1) 1 (19 * t + 18) ((2755 * t + 2591) * (551 * t + 522)) (29 * (2755 * t + 2591))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2755_2661 (n : Nat) (hn : 2 ≤ n) (h : n % 2755 = 2661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2755 * t + 2661 := ⟨n / 2755, by omega⟩
  exact keyI _ (16149 * t + 15598) 551 (1 * t + 1) 1 16149 (by omega) (by omega) (by omega)

theorem mod_2849_918 (n : Nat) (hn : 2 ≤ n) (h : n % 2849 = 918) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2849 * t + 918 := ⟨n / 2849, by omega⟩
  exact keyII _ (3 * t + 1) 95 3 2 (1 * t + 32) (by omega) (by omega) (by omega)

theorem mod_2849_1044 (n : Nat) (hn : 2 ≤ n) (h : n % 2849 = 1044) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2849 * t + 1044 := ⟨n / 2849, by omega⟩
  exact keyII _ (30 * t + 11) 19 30 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2849_1198 (n : Nat) (hn : 2 ≤ n) (h : n % 2849 = 1198) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2849 * t + 1198 := ⟨n / 2849, by omega⟩
  exact keyII _ (19 * t + 8) 30 19 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_2849_2374 (n : Nat) (hn : 2 ≤ n) (h : n % 2849 = 2374) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2849 * t + 2374 := ⟨n / 2849, by omega⟩
  exact keyII _ (6 * t + 5) 1 6 95 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2849_2843 (n : Nat) (hn : 2 ≤ n) (h : n % 2849 = 2843) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2849 * t + 2843 := ⟨n / 2849, by omega⟩
  exact keyII _ (1 * t + 1) 6 1 95 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_2914_525 (n : Nat) (hn : 2 ≤ n) (h : n % 2914 = 525) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2914 * t + 525 := ⟨n / 2914, by omega⟩
  exact keyII _ (11 * t + 2) 53 11 1 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_2914_2309 (n : Nat) (hn : 2 ≤ n) (h : n % 2914 = 2309) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2914 * t + 2309 := ⟨n / 2914, by omega⟩
  exact keyII _ (53 * t + 42) 11 53 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_2924_953 (n : Nat) (hn : 2 ≤ n) (h : n % 2924 = 953) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2924 * t + 953 := ⟨n / 2924, by omega⟩
  exact keyII _ (3 * t + 1) 65 3 3 (1 * t + 22) (by omega) (by omega) (by omega)

theorem mod_2924_2789 (n : Nat) (hn : 2 ≤ n) (h : n % 2924 = 2789) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2924 * t + 2789 := ⟨n / 2924, by omega⟩
  exact keyII _ (65 * t + 62) 3 65 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_3190_1951 (n : Nat) (hn : 2 ≤ n) (h : n % 3190 = 1951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3190 * t + 1951 := ⟨n / 3190, by omega⟩
  exact key _ (638 * t + 396) 29 (3190 * t * t + 3931 * t + 1211) 1 ((29 * t + 18) * (3190 * t + 1951)) ((3190 * t + 1951) * (638 * t + 396)) 22
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_3190_2451 (n : Nat) (hn : 2 ≤ n) (h : n % 3190 = 2451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3190 * t + 2451 := ⟨n / 3190, by omega⟩
  exact keyI _ (259 * t + 199) 319 (1 * t + 2) 2 259 (by omega) (by omega) (by omega)

theorem mod_3190_2931 (n : Nat) (hn : 2 ≤ n) (h : n % 3190 = 2931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3190 * t + 2931 := ⟨n / 3190, by omega⟩
  exact keyI _ (3929 * t + 3610) 319 (1 * t + 1) 2 3929 (by omega) (by omega) (by omega)

theorem mod_3190_3051 (n : Nat) (hn : 2 ≤ n) (h : n % 3190 = 3051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3190 * t + 3051 := ⟨n / 3190, by omega⟩
  exact key _ (638 * t + 616) 29 (1 * t + 1) 1 (29 * t + 28) ((3190 * t + 3051) * (638 * t + 616)) (22 * (3190 * t + 3051))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_3219_1606 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 1606) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 1606 := ⟨n / 3219, by omega⟩
  exact keyII _ (2 * t + 1) 7 2 46 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_3219_2239 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 2239) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 2239 := ⟨n / 3219, by omega⟩
  exact keyII _ (23 * t + 16) 7 23 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_3219_2296 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 2296) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 2296 := ⟨n / 3219, by omega⟩
  exact keyII _ (7 * t + 5) 23 7 4 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_3219_2299 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 2299) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 2299 := ⟨n / 3219, by omega⟩
  exact keyII _ (7 * t + 5) 2 7 46 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_3219_3079 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 3079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 3079 := ⟨n / 3219, by omega⟩
  exact keyII _ (23 * t + 22) 1 23 28 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_3219_3196 (n : Nat) (hn : 2 ≤ n) (h : n % 3219 = 3196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3219 * t + 3196 := ⟨n / 3219, by omega⟩
  exact keyII _ (1 * t + 1) 23 1 28 (1 * t + 24) (by omega) (by omega) (by omega)

theorem mod_3225_346 (n : Nat) (hn : 2 ≤ n) (h : n % 3225 = 346) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3225 * t + 346 := ⟨n / 3225, by omega⟩
  exact key _ (645 * t + 95) 129 (3225 * t * t + 821 * t + 51) 5 ((129 * t + 19) * (3225 * t + 346)) ((3225 * t + 346) * (129 * t + 19)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_3290_1681 (n : Nat) (hn : 2 ≤ n) (h : n % 3290 = 1681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3290 * t + 1681 := ⟨n / 3290, by omega⟩
  exact key _ (658 * t + 402) 329 (3290 * t * t + 3691 * t + 1027) 2 ((329 * t + 201) * (3290 * t + 1681)) ((3290 * t + 1681) * (329 * t + 201)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_3300_2881 (n : Nat) (hn : 2 ≤ n) (h : n % 3300 = 2881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3300 * t + 2881 := ⟨n / 3300, by omega⟩
  exact key _ (660 * t + 585) 44 (1 * t + 1) 5 (44 * t + 39) ((3300 * t + 2881) * (132 * t + 117)) (15 * (3300 * t + 2881))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_3325_2206 (n : Nat) (hn : 2 ≤ n) (h : n % 3325 = 2206) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3325 * t + 2206 := ⟨n / 3325, by omega⟩
  exact keyI _ (104 * t + 69) 35 (1 * t + 1) 19 104 (by omega) (by omega) (by omega)

theorem mod_3325_3221 (n : Nat) (hn : 2 ≤ n) (h : n % 3325 = 3221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3325 * t + 3221 := ⟨n / 3325, by omega⟩
  exact keyI _ (1119 * t + 1084) 35 (1 * t + 1) 19 1119 (by omega) (by omega) (by omega)

theorem mod_3525_1096 (n : Nat) (hn : 2 ≤ n) (h : n % 3525 = 1096) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3525 * t + 1096 := ⟨n / 3525, by omega⟩
  exact keyI _ 3 235 2 (119 * t + 37) 119 (by omega) (by omega) (by omega)

theorem mod_3525_2431 (n : Nat) (hn : 2 ≤ n) (h : n % 3525 = 2431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3525 * t + 2431 := ⟨n / 3525, by omega⟩
  exact keyI _ (29 * t + 20) 705 (1 * t + 25) 1 29 (by omega) (by omega) (by omega)

theorem mod_3525_3496 (n : Nat) (hn : 2 ≤ n) (h : n % 3525 = 3496) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3525 * t + 3496 := ⟨n / 3525, by omega⟩
  exact keyI _ (85694 * t + 84989) 705 (1 * t + 1) 1 85694 (by omega) (by omega) (by omega)

theorem mod_3534_2005 (n : Nat) (hn : 2 ≤ n) (h : n % 3534 = 2005) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3534 * t + 2005 := ⟨n / 3534, by omega⟩
  exact keyII _ (7 * t + 4) 101 7 1 (1 * t + 15) (by omega) (by omega) (by omega)

theorem mod_3534_3289 (n : Nat) (hn : 2 ≤ n) (h : n % 3534 = 3289) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3534 * t + 3289 := ⟨n / 3534, by omega⟩
  exact keyII _ (101 * t + 94) 7 101 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_3565_3431 (n : Nat) (hn : 2 ≤ n) (h : n % 3565 = 3431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3565 * t + 3431 := ⟨n / 3565, by omega⟩
  exact keyI _ (18969 * t + 18256) 713 (1 * t + 1) 1 18969 (by omega) (by omega) (by omega)

theorem mod_3690_3151 (n : Nat) (hn : 2 ≤ n) (h : n % 3690 = 3151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3690 * t + 3151 := ⟨n / 3690, by omega⟩
  exact keyI _ (89 * t + 76) 369 (1 * t + 5) 2 89 (by omega) (by omega) (by omega)

theorem mod_3690_3601 (n : Nat) (hn : 2 ≤ n) (h : n % 3690 = 3601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3690 * t + 3601 := ⟨n / 3690, by omega⟩
  exact keyI _ (15299 * t + 14930) 369 (1 * t + 1) 2 15299 (by omega) (by omega) (by omega)

theorem mod_3854_1199 (n : Nat) (hn : 2 ≤ n) (h : n % 3854 = 1199) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3854 * t + 1199 := ⟨n / 3854, by omega⟩
  exact keyII _ (3 * t + 1) 257 3 1 (1 * t + 86) (by omega) (by omega) (by omega)

theorem mod_3870_1081 (n : Nat) (hn : 2 ≤ n) (h : n % 3870 = 1081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3870 * t + 1081 := ⟨n / 3870, by omega⟩
  exact keyI _ (179 * t + 50) 129 (1 * t + 1) 6 179 (by omega) (by omega) (by omega)

theorem mod_3870_3691 (n : Nat) (hn : 2 ≤ n) (h : n % 3870 = 3691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3870 * t + 3691 := ⟨n / 3870, by omega⟩
  exact keyI _ (2789 * t + 2660) 129 (1 * t + 1) 6 2789 (by omega) (by omega) (by omega)

theorem mod_3895_2766 (n : Nat) (hn : 2 ≤ n) (h : n % 3895 = 2766) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3895 * t + 2766 := ⟨n / 3895, by omega⟩
  exact keyI _ (69 * t + 49) 779 (1 * t + 12) 1 69 (by omega) (by omega) (by omega)

theorem mod_3895_3421 (n : Nat) (hn : 2 ≤ n) (h : n % 3895 = 3421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3895 * t + 3421 := ⟨n / 3895, by omega⟩
  exact keyI _ (189 * t + 166) 779 (1 * t + 5) 1 189 (by omega) (by omega) (by omega)

theorem mod_3895_3706 (n : Nat) (hn : 2 ≤ n) (h : n % 3895 = 3706) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3895 * t + 3706 := ⟨n / 3895, by omega⟩
  exact keyI _ (16054 * t + 15275) 779 (1 * t + 1) 1 16054 (by omega) (by omega) (by omega)

theorem mod_3895_3826 (n : Nat) (hn : 2 ≤ n) (h : n % 3895 = 3826) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3895 * t + 3826 := ⟨n / 3895, by omega⟩
  exact keyI _ (43974 * t + 43195) 779 (1 * t + 1) 1 43974 (by omega) (by omega) (by omega)

theorem mod_4059_3079 (n : Nat) (hn : 2 ≤ n) (h : n % 4059 = 3079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4059 * t + 3079 := ⟨n / 4059, by omega⟩
  exact keyII _ (29 * t + 22) 7 29 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_4059_3475 (n : Nat) (hn : 2 ≤ n) (h : n % 4059 = 3475) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4059 * t + 3475 := ⟨n / 4059, by omega⟩
  exact keyII _ (7 * t + 6) 29 7 4 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_4059_3943 (n : Nat) (hn : 2 ≤ n) (h : n % 4059 = 3943) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4059 * t + 3943 := ⟨n / 4059, by omega⟩
  exact keyII _ (1 * t + 1) 116 1 7 (1 * t + 117) (by omega) (by omega) (by omega)

theorem mod_4059_4024 (n : Nat) (hn : 2 ≤ n) (h : n % 4059 = 4024) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4059 * t + 4024 := ⟨n / 4059, by omega⟩
  exact keyII _ (116 * t + 115) 1 116 7 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_4070_2821 (n : Nat) (hn : 2 ≤ n) (h : n % 4070 = 2821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4070 * t + 2821 := ⟨n / 4070, by omega⟩
  exact keyI _ (189 * t + 131) 814 (1 * t + 5) 1 189 (by omega) (by omega) (by omega)

theorem mod_4070_3881 (n : Nat) (hn : 2 ≤ n) (h : n % 4070 = 3881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4070 * t + 3881 := ⟨n / 4070, by omega⟩
  exact keyI _ (17529 * t + 16715) 814 (1 * t + 1) 1 17529 (by omega) (by omega) (by omega)

theorem mod_4070_3941 (n : Nat) (hn : 2 ≤ n) (h : n % 4070 = 3941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4070 * t + 3941 := ⟨n / 4070, by omega⟩
  exact key _ (814 * t + 803) 74 (1 * t + 1) 1 (74 * t + 73) ((4070 * t + 3941) * (814 * t + 803)) (11 * (4070 * t + 3941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4085_2396 (n : Nat) (hn : 2 ≤ n) (h : n % 4085 = 2396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4085 * t + 2396 := ⟨n / 4085, by omega⟩
  exact keyI _ (104 * t + 61) 43 (1 * t + 1) 19 104 (by omega) (by omega) (by omega)

theorem mod_4085_3161 (n : Nat) (hn : 2 ≤ n) (h : n % 4085 = 3161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4085 * t + 3161 := ⟨n / 4085, by omega⟩
  exact keyI _ (84 * t + 65) 19 (1 * t + 1) 43 84 (by omega) (by omega) (by omega)

theorem mod_4085_3981 (n : Nat) (hn : 2 ≤ n) (h : n % 4085 = 3981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4085 * t + 3981 := ⟨n / 4085, by omega⟩
  exact keyI _ (1689 * t + 1646) 43 (1 * t + 1) 19 1689 (by omega) (by omega) (by omega)

theorem mod_4085_4001 (n : Nat) (hn : 2 ≤ n) (h : n % 4085 = 4001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4085 * t + 4001 := ⟨n / 4085, by omega⟩
  exact keyI _ (924 * t + 905) 19 (1 * t + 1) 43 924 (by omega) (by omega) (by omega)

theorem mod_4100_3581 (n : Nat) (hn : 2 ≤ n) (h : n % 4100 = 3581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4100 * t + 3581 := ⟨n / 4100, by omega⟩
  exact keyI _ (79 * t + 69) 10 (1 * t + 1) 82 79 (by omega) (by omega) (by omega)

theorem mod_4100_4021 (n : Nat) (hn : 2 ≤ n) (h : n % 4100 = 4021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4100 * t + 4021 := ⟨n / 4100, by omega⟩
  exact keyI _ (519 * t + 509) 10 (1 * t + 1) 82 519 (by omega) (by omega) (by omega)

theorem mod_4180_2841 (n : Nat) (hn : 2 ≤ n) (h : n % 4180 = 2841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4180 * t + 2841 := ⟨n / 4180, by omega⟩
  exact key _ (836 * t + 572) 19 (2420 * t + 1645) 4 (11 * (4180 * t + 2841)) ((4180 * t + 2841) * (209 * t + 143)) (76 * t + 52)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4350_1501 (n : Nat) (hn : 2 ≤ n) (h : n % 4350 = 1501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4350 * t + 1501 := ⟨n / 4350, by omega⟩
  exact key _ (870 * t + 335) 174 (4350 * t * t + 3176 * t + 578) 5 ((174 * t + 67) * (4350 * t + 1501)) ((4350 * t + 1501) * (174 * t + 67)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4370_671 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 671 := ⟨n / 4370, by omega⟩
  exact key _ (874 * t + 138) 19 (4370 * t * t + 1361 * t + 106) 1 ((19 * t + 3) * (4370 * t + 671)) ((4370 * t + 671) * (874 * t + 138)) 46
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4370_2971 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 2971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 2971 := ⟨n / 4370, by omega⟩
  exact key _ (874 * t + 598) 19 (10580 * t + 7193) 1 (46 * (4370 * t + 2971)) ((4370 * t + 2971) * (874 * t + 598)) (19 * t + 13)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4370_3431 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 3431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 3431 := ⟨n / 4370, by omega⟩
  exact key _ (874 * t + 690) 19 (230 * t + 183) (1 * (4370 * t + 3431)) 46 (874 * t + 690) ((4370 * t + 3431) * (19 * t + 15))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4370_3661 (n : Nat) (hn : 2 ≤ n) (h : n % 4370 = 3661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4370 * t + 3661 := ⟨n / 4370, by omega⟩
  exact key _ (874 * t + 736) 19 (4370 * t * t + 7341 * t + 3083) 1 ((19 * t + 16) * (4370 * t + 3661)) ((4370 * t + 3661) * (874 * t + 736)) 46
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
