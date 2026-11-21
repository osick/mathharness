import FiveOverN.Key

namespace FiveOverN

theorem mod_21460_17141 (n : Nat) (hn : 2 ≤ n) (h : n % 21460 = 17141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21460 * t + 17141 := ⟨n / 21460, by omega⟩
  exact keyI _ 1 4292 27 (159 * t + 127) 159 (by omega) (by omega) (by omega)

theorem mod_21560_20861 (n : Nat) (hn : 2 ≤ n) (h : n % 21560 = 20861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21560 * t + 20861 := ⟨n / 21560, by omega⟩
  exact key _ (4312 * t + 4280) 539 (1 * t + 1) 4 (539 * t + 535) ((21560 * t + 20861) * (1078 * t + 1070)) (8 * (21560 * t + 20861))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_22099_7792 (n : Nat) (hn : 2 ≤ n) (h : n % 22099 = 7792) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22099 * t + 7792 := ⟨n / 22099, by omega⟩
  exact keyII _ (17 * t + 6) 130 17 2 (1 * t + 8) (by omega) (by omega) (by omega)

theorem mod_22099_16570 (n : Nat) (hn : 2 ≤ n) (h : n % 22099 = 16570) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22099 * t + 16570 := ⟨n / 22099, by omega⟩
  exact keyII _ (4 * t + 3) 17 4 65 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_22099_19209 (n : Nat) (hn : 2 ≤ n) (h : n % 22099 = 19209) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22099 * t + 19209 := ⟨n / 22099, by omega⟩
  exact keyII _ (130 * t + 113) 17 130 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_22165_2731 (n : Nat) (hn : 2 ≤ n) (h : n % 22165 = 2731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22165 * t + 2731 := ⟨n / 22165, by omega⟩
  exact keyI _ (909 * t + 112) 4433 (1 * t + 5) 1 909 (by omega) (by omega) (by omega)

theorem mod_22165_21256 (n : Nat) (hn : 2 ≤ n) (h : n % 22165 = 21256) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22165 * t + 21256 := ⟨n / 22165, by omega⟩
  exact keyI _ (108094 * t + 103661) 4433 (1 * t + 1) 1 108094 (by omega) (by omega) (by omega)

theorem mod_22330_2731 (n : Nat) (hn : 2 ≤ n) (h : n % 22330 = 2731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22330 * t + 2731 := ⟨n / 22330, by omega⟩
  exact keyI _ 11 406 3 (139 * t + 17) 139 (by omega) (by omega) (by omega)

theorem mod_22550_19031 (n : Nat) (hn : 2 ≤ n) (h : n % 22550 = 19031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22550 * t + 19031 := ⟨n / 22550, by omega⟩
  exact keyI _ (1429 * t + 1206) 4510 (1 * t + 4) 1 1429 (by omega) (by omega) (by omega)

theorem mod_22550_21121 (n : Nat) (hn : 2 ≤ n) (h : n % 22550 = 21121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22550 * t + 21121 := ⟨n / 22550, by omega⟩
  exact keyI _ (71169 * t + 66659) 4510 (1 * t + 1) 1 71169 (by omega) (by omega) (by omega)

theorem mod_22755_10381 (n : Nat) (hn : 2 ≤ n) (h : n % 22755 = 10381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22755 * t + 10381 := ⟨n / 22755, by omega⟩
  exact keyI _ (8369 * t + 3818) 4551 (1 * t + 1) 1 8369 (by omega) (by omega) (by omega)

theorem mod_22755_20671 (n : Nat) (hn : 2 ≤ n) (h : n % 22755 = 20671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22755 * t + 20671 := ⟨n / 22755, by omega⟩
  exact keyI _ (404 * t + 367) 37 (1 * t + 1) 123 404 (by omega) (by omega) (by omega)

theorem mod_22755_22351 (n : Nat) (hn : 2 ≤ n) (h : n % 22755 = 22351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22755 * t + 22351 := ⟨n / 22755, by omega⟩
  exact keyI _ (2084 * t + 2047) 37 (1 * t + 1) 123 2084 (by omega) (by omega) (by omega)

theorem mod_22940_4101 (n : Nat) (hn : 2 ≤ n) (h : n % 22940 = 4101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22940 * t + 4101 := ⟨n / 22940, by omega⟩
  exact keyI _ 31 148 1 (179 * t + 32) 179 (by omega) (by omega) (by omega)

theorem mod_22940_22521 (n : Nat) (hn : 2 ≤ n) (h : n % 22940 = 22521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22940 * t + 22521 := ⟨n / 22940, by omega⟩
  exact keyI _ (219 * t + 215) 4 (1 * t + 1) 1147 219 (by omega) (by omega) (by omega)

theorem mod_22940_22721 (n : Nat) (hn : 2 ≤ n) (h : n % 22940 = 22721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22940 * t + 22721 := ⟨n / 22940, by omega⟩
  exact keyI _ (419 * t + 415) 4 (1 * t + 1) 1147 419 (by omega) (by omega) (by omega)

theorem mod_22940_22761 (n : Nat) (hn : 2 ≤ n) (h : n % 22940 = 22761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22940 * t + 22761 := ⟨n / 22940, by omega⟩
  exact key _ (4588 * t + 4588) 179 (1) 31 148 ((22940 * t + 22761) * (148 * t + 148)) ((22940 * t + 22761) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23030_9941 (n : Nat) (hn : 2 ≤ n) (h : n % 23030 = 9941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23030 * t + 9941 := ⟨n / 23030, by omega⟩
  exact keyI _ (139 * t + 60) 2303 (1 * t + 17) 2 139 (by omega) (by omega) (by omega)

theorem mod_23030_22891 (n : Nat) (hn : 2 ≤ n) (h : n % 23030 = 22891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23030 * t + 22891 := ⟨n / 23030, by omega⟩
  exact keyI _ (381569 * t + 379266) 2303 (1 * t + 1) 2 381569 (by omega) (by omega) (by omega)

theorem mod_23199_17392 (n : Nat) (hn : 2 ≤ n) (h : n % 23199 = 17392) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23199 * t + 17392 := ⟨n / 23199, by omega⟩
  exact keyII _ (4 * t + 3) 29 4 40 (1 * t + 8) (by omega) (by omega) (by omega)

theorem mod_23199_19999 (n : Nat) (hn : 2 ≤ n) (h : n % 23199 = 19999) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23199 * t + 19999 := ⟨n / 23199, by omega⟩
  exact keyII _ (29 * t + 25) 4 29 40 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_23345_20476 (n : Nat) (hn : 2 ≤ n) (h : n % 23345 = 20476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23345 * t + 20476 := ⟨n / 23345, by omega⟩
  exact keyI _ (594 * t + 521) 667 (1 * t + 2) 7 594 (by omega) (by omega) (by omega)

theorem mod_23345_22751 (n : Nat) (hn : 2 ≤ n) (h : n % 23345 = 22751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23345 * t + 22751 := ⟨n / 23345, by omega⟩
  exact keyI _ (26214 * t + 25547) 667 (1 * t + 1) 7 26214 (by omega) (by omega) (by omega)

theorem mod_23370_11581 (n : Nat) (hn : 2 ≤ n) (h : n % 23370 = 11581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23370 * t + 11581 := ⟨n / 23370, by omega⟩
  exact key _ (4674 * t + 2472) 779 (23370 * t * t + 23941 * t + 6125) 3 ((779 * t + 412) * (23370 * t + 11581)) ((23370 * t + 11581) * (1558 * t + 824)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23370_20701 (n : Nat) (hn : 2 ≤ n) (h : n % 23370 = 20701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23370 * t + 20701 := ⟨n / 23370, by omega⟩
  exact keyI _ (359 * t + 318) 41 (1 * t + 1) 114 359 (by omega) (by omega) (by omega)

theorem mod_23370_23011 (n : Nat) (hn : 2 ≤ n) (h : n % 23370 = 23011) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23370 * t + 23011 := ⟨n / 23370, by omega⟩
  exact keyI _ (2669 * t + 2628) 41 (1 * t + 1) 114 2669 (by omega) (by omega) (by omega)

theorem mod_23529_23167 (n : Nat) (hn : 2 ≤ n) (h : n % 23529 = 23167) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23529 * t + 23167 := ⟨n / 23529, by omega⟩
  exact keyII _ (1 * t + 1) 362 1 13 (1 * t + 363) (by omega) (by omega) (by omega)

theorem mod_23529_23464 (n : Nat) (hn : 2 ≤ n) (h : n % 23529 = 23464) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23529 * t + 23464 := ⟨n / 23529, by omega⟩
  exact keyII _ (362 * t + 361) 1 362 13 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_23780_23541 (n : Nat) (hn : 2 ≤ n) (h : n % 23780 = 23541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23780 * t + 23541 := ⟨n / 23780, by omega⟩
  exact keyI _ (199 * t + 197) 2 (1 * t + 1) 2378 199 (by omega) (by omega) (by omega)

theorem mod_23870_21981 (n : Nat) (hn : 2 ≤ n) (h : n % 23870 = 21981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23870 * t + 21981 := ⟨n / 23870, by omega⟩
  exact keyI _ (139 * t + 128) 11 (1 * t + 1) 434 139 (by omega) (by omega) (by omega)

theorem mod_23870_23731 (n : Nat) (hn : 2 ≤ n) (h : n % 23870 = 23731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23870 * t + 23731 := ⟨n / 23870, by omega⟩
  exact keyI _ (1889 * t + 1878) 11 (1 * t + 1) 434 1889 (by omega) (by omega) (by omega)

theorem mod_24149_3440 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 3440) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 3440 := ⟨n / 24149, by omega⟩
  exact keyII _ (7 * t + 1) 69 7 10 (1 * t + 10) (by omega) (by omega) (by omega)

theorem mod_24149_8038 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 8038) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 8038 := ⟨n / 24149, by omega⟩
  exact keyII _ (3 * t + 1) 35 3 46 (1 * t + 12) (by omega) (by omega) (by omega)

theorem mod_24149_12057 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 12057) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 12057 := ⟨n / 24149, by omega⟩
  exact keyII _ (2 * t + 1) 35 2 69 (1 * t + 18) (by omega) (by omega) (by omega)

theorem mod_24149_16214 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 16214) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 16214 := ⟨n / 24149, by omega⟩
  exact keyII _ (70 * t + 47) 23 70 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_16902 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 16902) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 16902 := ⟨n / 24149, by omega⟩
  exact keyII _ (10 * t + 7) 23 10 21 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_24149_18399 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 18399) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 18399 := ⟨n / 24149, by omega⟩
  exact keyII _ (21 * t + 16) 5 21 46 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_21699 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 21699) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 21699 := ⟨n / 24149, by omega⟩
  exact keyII _ (69 * t + 62) 7 69 10 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_22079 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 22079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 22079 := ⟨n / 24149, by omega⟩
  exact keyII _ (35 * t + 32) 3 35 46 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_22769 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 22769) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 22769 := ⟨n / 24149, by omega⟩
  exact keyII _ (35 * t + 33) 2 35 69 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_22924 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 22924) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 22924 := ⟨n / 24149, by omega⟩
  exact keyII _ (138 * t + 131) 7 138 5 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_23096 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 23096) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 23096 := ⟨n / 24149, by omega⟩
  exact keyII _ (23 * t + 22) 70 23 3 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_24149_23624 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 23624) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 23624 := ⟨n / 24149, by omega⟩
  exact keyII _ (46 * t + 45) 1 46 105 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_23988 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 23988) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 23988 := ⟨n / 24149, by omega⟩
  exact keyII _ (1 * t + 1) 161 1 30 (1 * t + 162) (by omega) (by omega) (by omega)

theorem mod_24149_23999 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 23999) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 23999 := ⟨n / 24149, by omega⟩
  exact keyII _ (161 * t + 160) 1 161 30 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24149_24103 (n : Nat) (hn : 2 ≤ n) (h : n % 24149 = 24103) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24149 * t + 24103 := ⟨n / 24149, by omega⟩
  exact keyII _ (1 * t + 1) 46 1 105 (1 * t + 47) (by omega) (by omega) (by omega)

theorem mod_24420_19381 (n : Nat) (hn : 2 ≤ n) (h : n % 24420 = 19381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24420 * t + 19381 := ⟨n / 24420, by omega⟩
  exact key _ (4884 * t + 3885) 44 (555 * t + 443) 111 (1 * (24420 * t + 19381)) ((24420 * t + 19381) * (44 * t + 35)) (4884 * t + 3885)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24605_22541 (n : Nat) (hn : 2 ≤ n) (h : n % 24605 = 22541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24605 * t + 22541 := ⟨n / 24605, by omega⟩
  exact key _ (4921 * t + 4560) 259 (1 * t + 1) 19 (259 * t + 240) ((24605 * t + 22541) * (259 * t + 240)) (19 * (24605 * t + 22541))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24605_23171 (n : Nat) (hn : 2 ≤ n) (h : n % 24605 = 23171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24605 * t + 23171 := ⟨n / 24605, by omega⟩
  exact keyI _ (4444 * t + 4185) 259 (1 * t + 1) 19 4444 (by omega) (by omega) (by omega)

theorem mod_24940_11921 (n : Nat) (hn : 2 ≤ n) (h : n % 24940 = 11921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24940 * t + 11921 := ⟨n / 24940, by omega⟩
  exact keyI _ 43 116 1 (159 * t + 76) 159 (by omega) (by omega) (by omega)

theorem mod_24940_24781 (n : Nat) (hn : 2 ≤ n) (h : n % 24940 = 24781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24940 * t + 24781 := ⟨n / 24940, by omega⟩
  exact key _ (4988 * t + 4988) 159 (1) 43 116 ((24940 * t + 24781) * (116 * t + 116)) ((24940 * t + 24781) * (43 * t + 43))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25575_7921 (n : Nat) (hn : 2 ≤ n) (h : n % 25575 = 7921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25575 * t + 7921 := ⟨n / 25575, by omega⟩
  exact keyI _ (494 * t + 153) 341 (1 * t + 1) 15 494 (by omega) (by omega) (by omega)

theorem mod_25575_25081 (n : Nat) (hn : 2 ≤ n) (h : n % 25575 = 25081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25575 * t + 25081 := ⟨n / 25575, by omega⟩
  exact keyI _ (17654 * t + 17313) 341 (1 * t + 1) 15 17654 (by omega) (by omega) (by omega)

theorem mod_25850_8471 (n : Nat) (hn : 2 ≤ n) (h : n % 25850 = 8471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25850 * t + 8471 := ⟨n / 25850, by omega⟩
  exact keyI _ (769 * t + 252) 517 (1 * t + 1) 10 769 (by omega) (by omega) (by omega)

theorem mod_25850_10631 (n : Nat) (hn : 2 ≤ n) (h : n % 25850 = 10631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25850 * t + 10631 := ⟨n / 25850, by omega⟩
  exact key _ (5170 * t + 2145) 94 (1 * t + 1) 55 (94 * t + 39) ((25850 * t + 10631) * (94 * t + 39)) (55 * (25850 * t + 10631))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25850_25081 (n : Nat) (hn : 2 ≤ n) (h : n % 25850 = 25081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25850 * t + 25081 := ⟨n / 25850, by omega⟩
  exact keyI _ (17379 * t + 16862) 517 (1 * t + 1) 10 17379 (by omega) (by omega) (by omega)

theorem mod_25850_25651 (n : Nat) (hn : 2 ≤ n) (h : n % 25850 = 25651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25850 * t + 25651 := ⟨n / 25850, by omega⟩
  exact keyI _ (1299 * t + 1289) 10 (1 * t + 1) 517 1299 (by omega) (by omega) (by omega)

theorem mod_26660_21161 (n : Nat) (hn : 2 ≤ n) (h : n % 26660 = 21161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26660 * t + 21161 := ⟨n / 26660, by omega⟩
  exact key _ (5332 * t + 4257) 124 (215 * t + 171) 43 (1 * (26660 * t + 21161)) ((26660 * t + 21161) * (124 * t + 99)) (5332 * t + 4257)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26660_24601 (n : Nat) (hn : 2 ≤ n) (h : n % 26660 = 24601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26660 * t + 24601 := ⟨n / 26660, by omega⟩
  exact key _ (5332 * t + 4945) 124 (9245 * t + 8531) 1 (43 * (26660 * t + 24601)) ((26660 * t + 24601) * (5332 * t + 4945)) (124 * t + 115)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26660_26321 (n : Nat) (hn : 2 ≤ n) (h : n % 26660 = 26321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26660 * t + 26321 := ⟨n / 26660, by omega⟩
  exact key _ (5332 * t + 5289) 124 (1 * t + 1) 1 (124 * t + 123) ((26660 * t + 26321) * (5332 * t + 5289)) (43 * (26660 * t + 26321))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26970_15781 (n : Nat) (hn : 2 ≤ n) (h : n % 26970 = 15781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26970 * t + 15781 := ⟨n / 26970, by omega⟩
  exact key _ (5394 * t + 3162) 29 (26970 * t * t + 31591 * t + 9252) 31 ((29 * t + 17) * (26970 * t + 15781)) ((26970 * t + 15781) * (174 * t + 102)) 186
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26970_18571 (n : Nat) (hn : 2 ≤ n) (h : n % 26970 = 18571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26970 * t + 18571 := ⟨n / 26970, by omega⟩
  exact key _ (5394 * t + 3720) 29 (26970 * t * t + 37171 * t + 12814) 186 ((29 * t + 20) * (26970 * t + 18571)) ((26970 * t + 18571) * (29 * t + 20)) 186
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26970_23221 (n : Nat) (hn : 2 ≤ n) (h : n % 26970 = 23221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26970 * t + 23221 := ⟨n / 26970, by omega⟩
  exact key _ (5394 * t + 4650) 29 (1 * t + 3) 62 (29 * t + 25) ((26970 * t + 23221) * (87 * t + 75)) (186 * (26970 * t + 23221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26999_13462 (n : Nat) (hn : 2 ≤ n) (h : n % 26999 = 13462) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26999 * t + 13462 := ⟨n / 26999, by omega⟩
  exact keyII _ (2 * t + 1) 75 2 36 (1 * t + 38) (by omega) (by omega) (by omega)

theorem mod_26999_26279 (n : Nat) (hn : 2 ≤ n) (h : n % 26999 = 26279) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26999 * t + 26279 := ⟨n / 26999, by omega⟩
  exact keyII _ (75 * t + 73) 2 75 36 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_27260_21801 (n : Nat) (hn : 2 ≤ n) (h : n % 27260 = 21801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27260 * t + 21801 := ⟨n / 27260, by omega⟩
  exact keyI _ 1 5452 7 (779 * t + 623) 779 (by omega) (by omega) (by omega)

theorem mod_27550_22921 (n : Nat) (hn : 2 ≤ n) (h : n % 27550 = 22921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27550 * t + 22921 := ⟨n / 27550, by omega⟩
  exact keyI _ 5 1102 3 (369 * t + 307) 369 (by omega) (by omega) (by omega)

theorem mod_27675_14356 (n : Nat) (hn : 2 ≤ n) (h : n % 27675 = 14356) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27675 * t + 14356 := ⟨n / 27675, by omega⟩
  exact keyI _ (854 * t + 443) 5535 (1 * t + 7) 1 854 (by omega) (by omega) (by omega)

theorem mod_27930_25831 (n : Nat) (hn : 2 ≤ n) (h : n % 27930 = 25831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27930 * t + 25831 := ⟨n / 27930, by omega⟩
  exact key _ (5586 * t + 5225) 294 (1 * t + 1) 19 (294 * t + 275) ((27930 * t + 25831) * (294 * t + 275)) (19 * (27930 * t + 25831))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28290_1591 (n : Nat) (hn : 2 ≤ n) (h : n % 28290 = 1591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28290 * t + 1591 := ⟨n / 28290, by omega⟩
  exact keyI _ (569 * t + 32) 5658 (1 * t + 10) 1 569 (by omega) (by omega) (by omega)

theorem mod_28290_27811 (n : Nat) (hn : 2 ≤ n) (h : n % 28290 = 27811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28290 * t + 27811 := ⟨n / 28290, by omega⟩
  exact key _ (5658 * t + 5576) 69 (1 * t + 1) 1 (69 * t + 68) ((28290 * t + 27811) * (5658 * t + 5576)) (82 * (28290 * t + 27811))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28380_27241 (n : Nat) (hn : 2 ≤ n) (h : n % 28380 = 27241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28380 * t + 27241 := ⟨n / 28380, by omega⟩
  exact keyI _ (299 * t + 287) 12 (1 * t + 1) 473 299 (by omega) (by omega) (by omega)

theorem mod_28490_18551 (n : Nat) (hn : 2 ≤ n) (h : n % 28490 = 18551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28490 * t + 18551 := ⟨n / 28490, by omega⟩
  exact key _ (5698 * t + 3762) 259 (28490 * t * t + 37361 * t + 12248) 11 ((259 * t + 171) * (28490 * t + 18551)) ((28490 * t + 18551) * (518 * t + 342)) 22
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28490_22751 (n : Nat) (hn : 2 ≤ n) (h : n % 28490 = 22751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28490 * t + 22751 := ⟨n / 28490, by omega⟩
  exact keyI _ 1 5698 41 (139 * t + 111) 139 (by omega) (by omega) (by omega)

theorem mod_28490_27021 (n : Nat) (hn : 2 ≤ n) (h : n % 28490 = 27021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28490 * t + 27021 := ⟨n / 28490, by omega⟩
  exact key _ (5698 * t + 5456) 259 (1 * t + 1) 11 (259 * t + 248) ((28490 * t + 27021) * (518 * t + 496)) (22 * (28490 * t + 27021))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28490_28351 (n : Nat) (hn : 2 ≤ n) (h : n % 28490 = 28351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28490 * t + 28351 := ⟨n / 28490, by omega⟩
  exact key _ (5698 * t + 5698) 139 (41) 1 5698 ((28490 * t + 28351) * (5698 * t + 5698)) ((28490 * t + 28351) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28595_25481 (n : Nat) (hn : 2 ≤ n) (h : n % 28595 = 25481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28595 * t + 25481 := ⟨n / 28595, by omega⟩
  exact keyI _ (2764 * t + 2463) 301 (1 * t + 1) 19 2764 (by omega) (by omega) (by omega)

theorem mod_28595_25831 (n : Nat) (hn : 2 ≤ n) (h : n % 28595 = 25831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28595 * t + 25831 := ⟨n / 28595, by omega⟩
  exact keyI _ (3114 * t + 2813) 301 (1 * t + 1) 19 3114 (by omega) (by omega) (by omega)

theorem mod_29140_23141 (n : Nat) (hn : 2 ≤ n) (h : n % 29140 = 23141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29140 * t + 23141 := ⟨n / 29140, by omega⟩
  exact key _ (5828 * t + 4653) 124 (235 * t + 187) 47 (1 * (29140 * t + 23141)) ((29140 * t + 23141) * (124 * t + 99)) (5828 * t + 4653)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29315_28081 (n : Nat) (hn : 2 ≤ n) (h : n % 29315 = 28081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29315 * t + 28081 := ⟨n / 29315, by omega⟩
  exact keyI _ (974 * t + 933) 41 (1 * t + 1) 143 974 (by omega) (by omega) (by omega)

theorem mod_29315_28341 (n : Nat) (hn : 2 ≤ n) (h : n % 29315 = 28341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29315 * t + 28341 := ⟨n / 29315, by omega⟩
  exact keyI _ (1234 * t + 1193) 41 (1 * t + 1) 143 1234 (by omega) (by omega) (by omega)

theorem mod_29670_8491 (n : Nat) (hn : 2 ≤ n) (h : n % 29670 = 8491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29670 * t + 8491 := ⟨n / 29670, by omega⟩
  exact key _ (5934 * t + 1896) 989 (29670 * t * t + 17971 * t + 2713) 1 ((989 * t + 316) * (29670 * t + 8491)) ((29670 * t + 8491) * (5934 * t + 1896)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30305_17411 (n : Nat) (hn : 2 ≤ n) (h : n % 30305 = 17411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30305 * t + 17411 := ⟨n / 30305, by omega⟩
  exact keyI _ (369 * t + 212) 6061 (1 * t + 17) 1 369 (by omega) (by omega) (by omega)

theorem mod_30305_19116 (n : Nat) (hn : 2 ≤ n) (h : n % 30305 = 19116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30305 * t + 19116 := ⟨n / 30305, by omega⟩
  exact keyI _ (864 * t + 545) 319 (1 * t + 1) 19 864 (by omega) (by omega) (by omega)

theorem mod_30305_29441 (n : Nat) (hn : 2 ≤ n) (h : n % 30305 = 29441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30305 * t + 29441 := ⟨n / 30305, by omega⟩
  exact keyI _ (11189 * t + 10870) 319 (1 * t + 1) 19 11189 (by omega) (by omega) (by omega)

theorem mod_30305_29936 (n : Nat) (hn : 2 ≤ n) (h : n % 30305 = 29936) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30305 * t + 29936 := ⟨n / 30305, by omega⟩
  exact keyI _ (497774 * t + 491713) 6061 (1 * t + 1) 1 497774 (by omega) (by omega) (by omega)

theorem mod_30380_8961 (n : Nat) (hn : 2 ≤ n) (h : n % 30380 = 8961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30380 * t + 8961 := ⟨n / 30380, by omega⟩
  exact keyI _ (139 * t + 41) 98 (1 * t + 1) 62 139 (by omega) (by omega) (by omega)

theorem mod_30380_30241 (n : Nat) (hn : 2 ≤ n) (h : n % 30380 = 30241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30380 * t + 30241 := ⟨n / 30380, by omega⟩
  exact keyI _ (21419 * t + 21321) 98 (1 * t + 1) 62 21419 (by omega) (by omega) (by omega)

theorem mod_30659_27374 (n : Nat) (hn : 2 ≤ n) (h : n % 30659 = 27374) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30659 * t + 27374 := ⟨n / 30659, by omega⟩
  exact keyII _ (28 * t + 25) 3 28 73 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_30690_2071 (n : Nat) (hn : 2 ≤ n) (h : n % 30690 = 2071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30690 * t + 2071 := ⟨n / 30690, by omega⟩
  exact key _ (6138 * t + 434) 99 (19220 * t + 1297) 1 (62 * (30690 * t + 2071)) ((30690 * t + 2071) * (6138 * t + 434)) (99 * t + 7)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30690_24391 (n : Nat) (hn : 2 ≤ n) (h : n % 30690 = 24391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30690 * t + 24391 := ⟨n / 30690, by omega⟩
  exact key _ (6138 * t + 4898) 99 (310 * t + 247) 62 (1 * (30690 * t + 24391)) ((30690 * t + 24391) * (99 * t + 79)) (6138 * t + 4898)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31175_28906 (n : Nat) (hn : 2 ≤ n) (h : n % 31175 = 28906) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31175 * t + 28906 := ⟨n / 31175, by omega⟩
  exact keyI _ (2954 * t + 2739) 215 (1 * t + 1) 29 2954 (by omega) (by omega) (by omega)

theorem mod_31349_9891 (n : Nat) (hn : 2 ≤ n) (h : n % 31349 = 9891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31349 * t + 9891 := ⟨n / 31349, by omega⟩
  exact keyII _ (19 * t + 6) 165 19 2 (1 * t + 9) (by omega) (by omega) (by omega)

theorem mod_31349_27739 (n : Nat) (hn : 2 ≤ n) (h : n % 31349 = 27739) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31349 * t + 27739 := ⟨n / 31349, by omega⟩
  exact keyII _ (165 * t + 146) 19 165 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_31570_22191 (n : Nat) (hn : 2 ≤ n) (h : n % 31570 = 22191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31570 * t + 22191 := ⟨n / 31570, by omega⟩
  exact key _ (6314 * t + 4469) 154 (8405 * t + 5908) 1 (41 * (31570 * t + 22191)) ((31570 * t + 22191) * (6314 * t + 4469)) (154 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31570_25061 (n : Nat) (hn : 2 ≤ n) (h : n % 31570 = 25061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31570 * t + 25061 := ⟨n / 31570, by omega⟩
  exact key _ (6314 * t + 5043) 154 (205 * t + 163) 41 (1 * (31570 * t + 25061)) ((31570 * t + 25061) * (154 * t + 123)) (6314 * t + 5043)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31900_30581 (n : Nat) (hn : 2 ≤ n) (h : n % 31900 = 30581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31900 * t + 30581 := ⟨n / 31900, by omega⟩
  exact key _ (6380 * t + 6180) 319 (1 * t + 1) 10 (319 * t + 309) ((31900 * t + 30581) * (638 * t + 618)) (20 * (31900 * t + 30581))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32190_5521 (n : Nat) (hn : 2 ≤ n) (h : n % 32190 = 5521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32190 * t + 5521 := ⟨n / 32190, by omega⟩
  exact key _ (6438 * t + 1110) 29 (32190 * t * t + 11071 * t + 952) 3 ((29 * t + 5) * (32190 * t + 5521)) ((32190 * t + 5521) * (2146 * t + 370)) 222
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32190_22171 (n : Nat) (hn : 2 ≤ n) (h : n % 32190 = 22171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32190 * t + 22171 := ⟨n / 32190, by omega⟩
  exact key _ (6438 * t + 4440) 29 (32190 * t * t + 44371 * t + 15298) 222 ((29 * t + 20) * (32190 * t + 22171)) ((32190 * t + 22171) * (29 * t + 20)) 222
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32395_31751 (n : Nat) (hn : 2 ≤ n) (h : n % 32395 = 31751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32395 * t + 31751 := ⟨n / 32395, by omega⟩
  exact key _ (6479 * t + 6468) 589 (1 * t + 1) 1 (589 * t + 588) ((32395 * t + 31751) * (6479 * t + 6468)) (11 * (32395 * t + 31751))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32430_30481 (n : Nat) (hn : 2 ≤ n) (h : n % 32430 = 30481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32430 * t + 30481 := ⟨n / 32430, by omega⟩
  exact key _ (6486 * t + 6110) 69 (32430 * t * t + 61031 * t + 28714) 1 ((69 * t + 65) * (32430 * t + 30481)) ((32430 * t + 30481) * (6486 * t + 6110)) 94
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32759_3639 (n : Nat) (hn : 2 ≤ n) (h : n % 32759 = 3639) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32759 * t + 3639 := ⟨n / 32759, by omega⟩
  exact keyII _ (9 * t + 1) 8 9 91 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_32759_22679 (n : Nat) (hn : 2 ≤ n) (h : n % 32759 = 22679) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32759 * t + 22679 := ⟨n / 32759, by omega⟩
  exact keyII _ (13 * t + 9) 4 13 126 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_32759_24566 (n : Nat) (hn : 2 ≤ n) (h : n % 32759 = 24566) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32759 * t + 24566 := ⟨n / 32759, by omega⟩
  exact keyII _ (4 * t + 3) 13 4 126 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_32759_28663 (n : Nat) (hn : 2 ≤ n) (h : n % 32759 = 28663) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32759 * t + 28663 := ⟨n / 32759, by omega⟩
  exact keyII _ (8 * t + 7) 9 8 91 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_32890_30941 (n : Nat) (hn : 2 ≤ n) (h : n % 32890 = 30941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32890 * t + 30941 := ⟨n / 32890, by omega⟩
  exact key _ (6578 * t + 6248) 299 (220 * t + 207) (2 * (32890 * t + 30941)) 11 (3289 * t + 3124) ((32890 * t + 30941) * (598 * t + 568))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33325_28651 (n : Nat) (hn : 2 ≤ n) (h : n % 33325 = 28651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33325 * t + 28651 := ⟨n / 33325, by omega⟩
  exact keyI _ (549 * t + 472) 6665 (1 * t + 13) 1 549 (by omega) (by omega) (by omega)

theorem mod_33325_32776 (n : Nat) (hn : 2 ≤ n) (h : n % 33325 = 32776) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33325 * t + 32776 := ⟨n / 33325, by omega⟩
  exact keyI _ (404574 * t + 397909) 6665 (1 * t + 1) 1 404574 (by omega) (by omega) (by omega)

theorem mod_34075_33951 (n : Nat) (hn : 2 ≤ n) (h : n % 34075 = 33951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34075 * t + 33951 := ⟨n / 34075, by omega⟩
  exact keyI _ (1374 * t + 1369) 5 (1 * t + 1) 1363 1374 (by omega) (by omega) (by omega)

theorem mod_34410_6901 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 6901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 6901 := ⟨n / 34410, by omega⟩
  exact key _ (6882 * t + 1395) 74 (14415 * t + 2891) 3 (31 * (34410 * t + 6901)) ((34410 * t + 6901) * (2294 * t + 465)) (222 * t + 45)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34410_23731 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 23731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 23731 := ⟨n / 34410, by omega⟩
  exact keyI _ (29 * t + 20) 6882 (1 * t + 238) 1 29 (by omega) (by omega) (by omega)

theorem mod_34410_29161 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 29161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 29161 := ⟨n / 34410, by omega⟩
  exact keyI _ (59 * t + 50) 186 (1 * t + 4) 37 59 (by omega) (by omega) (by omega)

theorem mod_34410_30151 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 30151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 30151 := ⟨n / 34410, by omega⟩
  exact key _ (6882 * t + 6045) 74 (34410 * t * t + 60376 * t + 26484) 1 ((74 * t + 65) * (34410 * t + 30151)) ((34410 * t + 30151) * (6882 * t + 6045)) 93
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34410_33871 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 33871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 33871 := ⟨n / 34410, by omega⟩
  exact key _ (6882 * t + 6789) 74 (1 * t + 1) 1 (74 * t + 73) ((34410 * t + 33871) * (6882 * t + 6789)) (93 * (34410 * t + 33871))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34410_34351 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 34351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 34351 := ⟨n / 34410, by omega⟩
  exact keyI _ (108479 * t + 108293) 186 (1 * t + 1) 37 108479 (by omega) (by omega) (by omega)

theorem mod_34410_34381 (n : Nat) (hn : 2 ≤ n) (h : n % 34410 = 34381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34410 * t + 34381 := ⟨n / 34410, by omega⟩
  exact keyI _ (8165849 * t + 8158967) 6882 (1 * t + 1) 1 8165849 (by omega) (by omega) (by omega)

theorem mod_35150_24151 (n : Nat) (hn : 2 ≤ n) (h : n % 35150 = 24151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35150 * t + 24151 := ⟨n / 35150, by omega⟩
  exact key _ (7030 * t + 4845) 74 (9025 * t + 6201) 5 (19 * (35150 * t + 24151)) ((35150 * t + 24151) * (1406 * t + 969)) (370 * t + 255)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_35150_25101 (n : Nat) (hn : 2 ≤ n) (h : n % 35150 = 25101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35150 * t + 25101 := ⟨n / 35150, by omega⟩
  exact key _ (7030 * t + 5035) 74 (35150 * t * t + 50276 * t + 17978) 19 ((74 * t + 53) * (35150 * t + 25101)) ((35150 * t + 25101) * (370 * t + 265)) 95
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_35150_26051 (n : Nat) (hn : 2 ≤ n) (h : n % 35150 = 26051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35150 * t + 26051 := ⟨n / 35150, by omega⟩
  exact key _ (7030 * t + 5225) 74 (1 * t + 1) 19 (74 * t + 55) ((35150 * t + 26051) * (370 * t + 275)) (95 * (35150 * t + 26051))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_35670_9871 (n : Nat) (hn : 2 ≤ n) (h : n % 35670 = 9871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35670 * t + 9871 := ⟨n / 35670, by omega⟩
  exact key _ (7134 * t + 2009) 174 (35670 * t * t + 19916 * t + 2780) 41 ((174 * t + 49) * (35670 * t + 9871)) ((35670 * t + 9871) * (174 * t + 49)) 41
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
