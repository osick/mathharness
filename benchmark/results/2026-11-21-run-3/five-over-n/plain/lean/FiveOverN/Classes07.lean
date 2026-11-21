import FiveOverN.Key

namespace FiveOverN

theorem mod_35670_13561 (n : Nat) (hn : 2 ≤ n) (h : n % 35670 = 13561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35670 * t + 13561 := ⟨n / 35670, by omega⟩
  exact key _ (7134 * t + 2747) 174 (35670 * t * t + 27296 * t + 5222) 41 ((174 * t + 67) * (35670 * t + 13561)) ((35670 * t + 13561) * (174 * t + 67)) 41
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_36190_23101 (n : Nat) (hn : 2 ≤ n) (h : n % 36190 = 23101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36190 * t + 23101 := ⟨n / 36190, by omega⟩
  exact key _ (7238 * t + 4686) 329 (36190 * t * t + 46531 * t + 14956) 11 ((329 * t + 213) * (36190 * t + 23101)) ((36190 * t + 23101) * (658 * t + 426)) 22
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_36225_20476 (n : Nat) (hn : 2 ≤ n) (h : n % 36225 = 20476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36225 * t + 20476 := ⟨n / 36225, by omega⟩
  exact key _ (7245 * t + 4385) 1449 (36225 * t * t + 42401 * t + 12393) 5 ((1449 * t + 877) * (36225 * t + 20476)) ((36225 * t + 20476) * (1449 * t + 877)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_36425_28596 (n : Nat) (hn : 2 ≤ n) (h : n % 36425 = 28596) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36425 * t + 28596 := ⟨n / 36425, by omega⟩
  exact keyI _ (33894 * t + 26609) 7285 (1 * t + 1) 1 33894 (by omega) (by omega) (by omega)

theorem mod_36519_8296 (n : Nat) (hn : 2 ≤ n) (h : n % 36519 = 8296) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36519 * t + 8296 := ⟨n / 36519, by omega⟩
  exact keyII _ (22 * t + 5) 83 22 4 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_36859_29639 (n : Nat) (hn : 2 ≤ n) (h : n % 36859 = 29639) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36859 * t + 29639 := ⟨n / 36859, by omega⟩
  exact keyII _ (97 * t + 78) 19 97 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_36859_32974 (n : Nat) (hn : 2 ≤ n) (h : n % 36859 = 32974) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36859 * t + 32974 := ⟨n / 36859, by omega⟩
  exact keyII _ (19 * t + 17) 97 19 4 (1 * t + 6) (by omega) (by omega) (by omega)

theorem mod_37410_2221 (n : Nat) (hn : 2 ≤ n) (h : n % 37410 = 2221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 37410 * t + 2221 := ⟨n / 37410, by omega⟩
  exact keyI _ (539 * t + 32) 3741 (1 * t + 7) 2 539 (by omega) (by omega) (by omega)

theorem mod_37410_36871 (n : Nat) (hn : 2 ≤ n) (h : n % 37410 = 36871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 37410 * t + 36871 := ⟨n / 37410, by omega⟩
  exact keyI _ (259649 * t + 255908) 3741 (1 * t + 1) 2 259649 (by omega) (by omega) (by omega)

theorem mod_37555_21771 (n : Nat) (hn : 2 ≤ n) (h : n % 37555 = 21771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 37555 * t + 21771 := ⟨n / 37555, by omega⟩
  exact keyI _ (69 * t + 40) 29 (1 * t + 1) 259 69 (by omega) (by omega) (by omega)

theorem mod_37555_37486 (n : Nat) (hn : 2 ≤ n) (h : n % 37555 = 37486) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 37555 * t + 37486 := ⟨n / 37555, by omega⟩
  exact keyI _ (15784 * t + 15755) 29 (1 * t + 1) 259 15784 (by omega) (by omega) (by omega)

theorem mod_38130_36331 (n : Nat) (hn : 2 ≤ n) (h : n % 38130 = 36331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38130 * t + 36331 := ⟨n / 38130, by omega⟩
  exact keyI _ (869 * t + 828) 41 (1 * t + 1) 186 869 (by omega) (by omega) (by omega)

theorem mod_38130_37261 (n : Nat) (hn : 2 ≤ n) (h : n % 38130 = 37261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38130 * t + 37261 := ⟨n / 38130, by omega⟩
  exact keyI _ (1799 * t + 1758) 41 (1 * t + 1) 186 1799 (by omega) (by omega) (by omega)

theorem mod_38399_7667 (n : Nat) (hn : 2 ≤ n) (h : n % 38399 = 7667) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38399 * t + 7667 := ⟨n / 38399, by omega⟩
  exact keyII _ (5 * t + 1) 64 5 24 (1 * t + 13) (by omega) (by omega) (by omega)

theorem mod_38399_35399 (n : Nat) (hn : 2 ≤ n) (h : n % 38399 = 35399) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38399 * t + 35399 := ⟨n / 38399, by omega⟩
  exact keyII _ (64 * t + 59) 5 64 24 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_38745_26776 (n : Nat) (hn : 2 ≤ n) (h : n % 38745 = 26776) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38745 * t + 26776 := ⟨n / 38745, by omega⟩
  exact keyI _ 27 287 1 (314 * t + 217) 314 (by omega) (by omega) (by omega)

theorem mod_38745_38431 (n : Nat) (hn : 2 ≤ n) (h : n % 38745 = 38431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38745 * t + 38431 := ⟨n / 38745, by omega⟩
  exact key _ (7749 * t + 7749) 314 (1) 27 287 ((38745 * t + 38431) * (287 * t + 287)) ((38745 * t + 38431) * (27 * t + 27))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_38950_36221 (n : Nat) (hn : 2 ≤ n) (h : n % 38950 = 36221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38950 * t + 36221 := ⟨n / 38950, by omega⟩
  exact key _ (7790 * t + 7400) 779 (100 * t + 93) 5 (2 * (38950 * t + 36221)) ((38950 * t + 36221) * (1558 * t + 1480)) (3895 * t + 3700)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_38950_37231 (n : Nat) (hn : 2 ≤ n) (h : n % 38950 = 37231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38950 * t + 37231 := ⟨n / 38950, by omega⟩
  exact keyI _ (929 * t + 888) 41 (1 * t + 1) 190 929 (by omega) (by omega) (by omega)

theorem mod_38950_38021 (n : Nat) (hn : 2 ≤ n) (h : n % 38950 = 38021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 38950 * t + 38021 := ⟨n / 38950, by omega⟩
  exact keyI _ (1719 * t + 1678) 41 (1 * t + 1) 190 1719 (by omega) (by omega) (by omega)

theorem mod_40205_31111 (n : Nat) (hn : 2 ≤ n) (h : n % 40205 = 31111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40205 * t + 31111 := ⟨n / 40205, by omega⟩
  exact keyI _ (84 * t + 65) 187 (1 * t + 3) 43 84 (by omega) (by omega) (by omega)

theorem mod_40590_37801 (n : Nat) (hn : 2 ≤ n) (h : n % 40590 = 37801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40590 * t + 37801 := ⟨n / 40590, by omega⟩
  exact key _ (8118 * t + 7634) 369 (1 * t + 1) 22 (369 * t + 347) ((40590 * t + 37801) * (369 * t + 347)) (22 * (40590 * t + 37801))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40774_39549 (n : Nat) (hn : 2 ≤ n) (h : n % 40774 = 39549) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40774 * t + 39549 := ⟨n / 40774, by omega⟩
  exact keyII _ (233 * t + 226) 7 233 5 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_40890_11341 (n : Nat) (hn : 2 ≤ n) (h : n % 40890 = 11341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40890 * t + 11341 := ⟨n / 40890, by omega⟩
  exact key _ (8178 * t + 2303) 174 (40890 * t * t + 22856 * t + 3194) 47 ((174 * t + 49) * (40890 * t + 11341)) ((40890 * t + 11341) * (174 * t + 49)) 47
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40890_25441 (n : Nat) (hn : 2 ≤ n) (h : n % 40890 = 25441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40890 * t + 25441 := ⟨n / 40890, by omega⟩
  exact key _ (8178 * t + 5123) 174 (11045 * t + 6872) 1 (47 * (40890 * t + 25441)) ((40890 * t + 25441) * (8178 * t + 5123)) (174 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40890_32491 (n : Nat) (hn : 2 ≤ n) (h : n % 40890 = 32491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40890 * t + 32491 := ⟨n / 40890, by omega⟩
  exact key _ (8178 * t + 6533) 174 (235 * t + 187) (1 * (40890 * t + 32491)) 47 (8178 * t + 6533) ((40890 * t + 32491) * (174 * t + 139))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_41615_15681 (n : Nat) (hn : 2 ≤ n) (h : n % 41615 = 15681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 41615 * t + 15681 := ⟨n / 41615, by omega⟩
  exact keyI _ (69 * t + 26) 8323 (1 * t + 121) 1 69 (by omega) (by omega) (by omega)

theorem mod_41615_41546 (n : Nat) (hn : 2 ≤ n) (h : n % 41615 = 41546) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 41615 * t + 41546 := ⟨n / 41615, by omega⟩
  exact keyI _ (5019734 * t + 5011411) 8323 (1 * t + 1) 1 5019734 (by omega) (by omega) (by omega)

theorem mod_41925_6046 (n : Nat) (hn : 2 ≤ n) (h : n % 41925 = 6046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 41925 * t + 6046 := ⟨n / 41925, by omega⟩
  exact key _ (8385 * t + 1235) 129 (41925 * t * t + 12221 * t + 891) 65 ((129 * t + 19) * (41925 * t + 6046)) ((41925 * t + 6046) * (129 * t + 19)) 65
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_42845_10251 (n : Nat) (hn : 2 ≤ n) (h : n % 42845 = 10251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 42845 * t + 10251 := ⟨n / 42845, by omega⟩
  exact keyI _ (1024 * t + 245) 779 (1 * t + 1) 11 1024 (by omega) (by omega) (by omega)

theorem mod_42845_41821 (n : Nat) (hn : 2 ≤ n) (h : n % 42845 = 41821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 42845 * t + 41821 := ⟨n / 42845, by omega⟩
  exact keyI _ (32594 * t + 31815) 779 (1 * t + 1) 11 32594 (by omega) (by omega) (by omega)

theorem mod_42920_40141 (n : Nat) (hn : 2 ≤ n) (h : n % 42920 = 40141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 42920 * t + 40141 := ⟨n / 42920, by omega⟩
  exact keyI _ (139 * t + 130) 148 (1 * t + 2) 58 139 (by omega) (by omega) (by omega)

theorem mod_43400_42701 (n : Nat) (hn : 2 ≤ n) (h : n % 43400 = 42701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 43400 * t + 42701 := ⟨n / 43400, by omega⟩
  exact keyI _ (7699 * t + 7575) 124 (1 * t + 1) 70 7699 (by omega) (by omega) (by omega)

theorem mod_43475_38931 (n : Nat) (hn : 2 ≤ n) (h : n % 43475 = 38931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 43475 * t + 38931 := ⟨n / 43475, by omega⟩
  exact keyI _ (354 * t + 317) 37 (1 * t + 1) 235 354 (by omega) (by omega) (by omega)

theorem mod_44075_40876 (n : Nat) (hn : 2 ≤ n) (h : n % 44075 = 40876) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44075 * t + 40876 := ⟨n / 44075, by omega⟩
  exact keyI _ 43 205 2 (124 * t + 115) 124 (by omega) (by omega) (by omega)

theorem mod_44075_43951 (n : Nat) (hn : 2 ≤ n) (h : n % 44075 = 43951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44075 * t + 43951 := ⟨n / 44075, by omega⟩
  exact key _ (8815 * t + 8815) 124 (2) 43 205 ((44075 * t + 43951) * (205 * t + 205)) ((44075 * t + 43951) * (43 * t + 43))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_44485_27091 (n : Nat) (hn : 2 ≤ n) (h : n % 44485 = 27091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44485 * t + 27091 := ⟨n / 44485, by omega⟩
  exact keyI _ (734 * t + 447) 287 (1 * t + 1) 31 734 (by omega) (by omega) (by omega)

theorem mod_44485_27476 (n : Nat) (hn : 2 ≤ n) (h : n % 44485 = 27476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44485 * t + 27476 := ⟨n / 44485, by omega⟩
  exact keyI _ (34 * t + 21) 1271 (1 * t + 38) 7 34 (by omega) (by omega) (by omega)

theorem mod_44485_43751 (n : Nat) (hn : 2 ≤ n) (h : n % 44485 = 43751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44485 * t + 43751 := ⟨n / 44485, by omega⟩
  exact keyI _ (17394 * t + 17107) 287 (1 * t + 1) 31 17394 (by omega) (by omega) (by omega)

theorem mod_44485_44451 (n : Nat) (hn : 2 ≤ n) (h : n % 44485 = 44451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44485 * t + 44451 := ⟨n / 44485, by omega⟩
  exact keyI _ (1662954 * t + 1661683) 1271 (1 * t + 1) 7 1662954 (by omega) (by omega) (by omega)

theorem mod_44979_44719 (n : Nat) (hn : 2 ≤ n) (h : n % 44979 = 44719) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44979 * t + 44719 := ⟨n / 44979, by omega⟩
  exact keyII _ (173 * t + 172) 1 173 52 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_44979_44806 (n : Nat) (hn : 2 ≤ n) (h : n % 44979 = 44806) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 44979 * t + 44806 := ⟨n / 44979, by omega⟩
  exact keyII _ (1 * t + 1) 173 1 52 (1 * t + 174) (by omega) (by omega) (by omega)

theorem mod_45510_7921 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 7921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 7921 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 1599) 74 (75645 * t + 13166) 1 (123 * (45510 * t + 7921)) ((45510 * t + 7921) * (9102 * t + 1599)) (74 * t + 13)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_14071 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 14071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 14071 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 2829) 74 (1845 * t + 571) 41 (3 * (45510 * t + 14071)) ((45510 * t + 14071) * (222 * t + 69)) (3034 * t + 943)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_20221 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 20221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 20221 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 4059) 74 (1 * t + 1) 41 (74 * t + 33) ((45510 * t + 20221) * (222 * t + 99)) (123 * (45510 * t + 20221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_26371 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 26371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 26371 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 5289) 74 (25215 * t + 14611) 3 (41 * (45510 * t + 26371)) ((45510 * t + 26371) * (3034 * t + 1763)) (222 * t + 129)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_36211 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 36211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 36211 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 7257) 74 (615 * t + 491) 123 (1 * (45510 * t + 36211)) ((45510 * t + 36211) * (74 * t + 59)) (9102 * t + 7257)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_43591 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 43591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 43591 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 8733) 74 (1 * t + 1) 3 (74 * t + 71) ((45510 * t + 43591) * (3034 * t + 2911)) (123 * (45510 * t + 43591))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45510_44821 (n : Nat) (hn : 2 ≤ n) (h : n % 45510 = 44821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45510 * t + 44821 := ⟨n / 45510, by omega⟩
  exact key _ (9102 * t + 8979) 74 (1 * t + 1) 1 (74 * t + 73) ((45510 * t + 44821) * (9102 * t + 8979)) (123 * (45510 * t + 44821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_45885_13231 (n : Nat) (hn : 2 ≤ n) (h : n % 45885 = 13231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45885 * t + 13231 := ⟨n / 45885, by omega⟩
  exact key _ (9177 * t + 2660) 69 (45885 * t * t + 26531 * t + 3837) 133 ((69 * t + 20) * (45885 * t + 13231)) ((45885 * t + 13231) * (69 * t + 20)) 133
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_46740_11401 (n : Nat) (hn : 2 ≤ n) (h : n % 46740 = 11401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 46740 * t + 11401 := ⟨n / 46740, by omega⟩
  exact key _ (9348 * t + 2436) 779 (46740 * t * t + 23581 * t + 2971) 6 ((779 * t + 203) * (46740 * t + 11401)) ((46740 * t + 11401) * (1558 * t + 406)) 12
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_47705_30381 (n : Nat) (hn : 2 ≤ n) (h : n % 47705 = 30381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 47705 * t + 30381 := ⟨n / 47705, by omega⟩
  exact keyI _ (559 * t + 356) 203 (1 * t + 1) 47 559 (by omega) (by omega) (by omega)

theorem mod_47705_47146 (n : Nat) (hn : 2 ≤ n) (h : n % 47705 = 47146) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 47705 * t + 47146 := ⟨n / 47705, by omega⟩
  exact keyI _ (17324 * t + 17121) 203 (1 * t + 1) 47 17324 (by omega) (by omega) (by omega)

theorem mod_47730_24661 (n : Nat) (hn : 2 ≤ n) (h : n % 47730 = 24661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 47730 * t + 24661 := ⟨n / 47730, by omega⟩
  exact key _ (9546 * t + 4958) 129 (47730 * t * t + 49451 * t + 12809) 74 ((129 * t + 67) * (47730 * t + 24661)) ((47730 * t + 24661) * (129 * t + 67)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_48174_46999 (n : Nat) (hn : 2 ≤ n) (h : n % 48174 = 46999) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 48174 * t + 46999 := ⟨n / 48174, by omega⟩
  exact keyII _ (41 * t + 40) 1 41 235 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_48174_48133 (n : Nat) (hn : 2 ≤ n) (h : n % 48174 = 48133) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 48174 * t + 48133 := ⟨n / 48174, by omega⟩
  exact keyII _ (1 * t + 1) 41 1 235 (1 * t + 42) (by omega) (by omega) (by omega)

theorem mod_49210_30521 (n : Nat) (hn : 2 ≤ n) (h : n % 49210 = 30521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 49210 * t + 30521 := ⟨n / 49210, by omega⟩
  exact key _ (9842 * t + 6156) 259 (3610 * t + 2239) 2 (19 * (49210 * t + 30521)) ((49210 * t + 30521) * (4921 * t + 3078)) (518 * t + 324)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_49210_46481 (n : Nat) (hn : 2 ≤ n) (h : n % 49210 = 46481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 49210 * t + 46481 := ⟨n / 49210, by omega⟩
  exact key _ (9842 * t + 9348) 259 (380 * t + 359) 19 (2 * (49210 * t + 46481)) ((49210 * t + 46481) * (518 * t + 492)) (4921 * t + 4674)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_49350_32971 (n : Nat) (hn : 2 ≤ n) (h : n % 49350 = 32971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 49350 * t + 32971 := ⟨n / 49350, by omega⟩
  exact key _ (9870 * t + 6660) 329 (49350 * t * t + 66271 * t + 22248) 30 ((329 * t + 222) * (49350 * t + 32971)) ((49350 * t + 32971) * (329 * t + 222)) 30
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_50840_43761 (n : Nat) (hn : 2 ≤ n) (h : n % 50840 = 43761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 50840 * t + 43761 := ⟨n / 50840, by omega⟩
  exact keyI _ (79 * t + 68) 248 (1 * t + 4) 41 79 (by omega) (by omega) (by omega)

theorem mod_50840_50161 (n : Nat) (hn : 2 ≤ n) (h : n % 50840 = 50161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 50840 * t + 50161 := ⟨n / 50840, by omega⟩
  exact keyI _ (599 * t + 591) 8 (1 * t + 1) 1271 599 (by omega) (by omega) (by omega)

theorem mod_50840_50241 (n : Nat) (hn : 2 ≤ n) (h : n % 50840 = 50241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 50840 * t + 50241 := ⟨n / 50840, by omega⟩
  exact keyI _ (679 * t + 671) 8 (1 * t + 1) 1271 679 (by omega) (by omega) (by omega)

theorem mod_50840_50761 (n : Nat) (hn : 2 ≤ n) (h : n % 50840 = 50761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 50840 * t + 50761 := ⟨n / 50840, by omega⟩
  exact keyI _ (159599 * t + 159351) 248 (1 * t + 1) 41 159599 (by omega) (by omega) (by omega)

theorem mod_51060_15181 (n : Nat) (hn : 2 ≤ n) (h : n % 51060 = 15181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 51060 * t + 15181 := ⟨n / 51060, by omega⟩
  exact keyI _ (1379 * t + 410) 5106 (1 * t + 4) 2 1379 (by omega) (by omega) (by omega)

theorem mod_51060_49681 (n : Nat) (hn : 2 ≤ n) (h : n % 51060 = 49681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 51060 * t + 49681 := ⟨n / 51060, by omega⟩
  exact keyI _ (189059 * t + 183953) 5106 (1 * t + 1) 2 189059 (by omega) (by omega) (by omega)

theorem mod_51865_40921 (n : Nat) (hn : 2 ≤ n) (h : n % 51865 = 40921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 51865 * t + 40921 := ⟨n / 51865, by omega⟩
  exact keyI _ (109 * t + 86) 23 (1 * t + 1) 451 109 (by omega) (by omega) (by omega)

theorem mod_51865_50121 (n : Nat) (hn : 2 ≤ n) (h : n % 51865 = 50121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 51865 * t + 50121 := ⟨n / 51865, by omega⟩
  exact keyI _ (684 * t + 661) 23 (1 * t + 1) 451 684 (by omega) (by omega) (by omega)

theorem mod_52029_15049 (n : Nat) (hn : 2 ≤ n) (h : n % 52029 = 15049) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52029 * t + 15049 := ⟨n / 52029, by omega⟩
  exact keyII _ (121 * t + 35) 86 121 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_52029_30853 (n : Nat) (hn : 2 ≤ n) (h : n % 52029 = 30853) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52029 * t + 30853 := ⟨n / 52029, by omega⟩
  exact keyII _ (86 * t + 51) 121 86 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_52170_4861 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 4861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 4861 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 987) 74 (1 * t + 2) 141 (74 * t + 7) ((52170 * t + 4861) * (74 * t + 7)) (141 * (52170 * t + 4861))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_16141 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 16141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 16141 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 3243) 74 (2115 * t + 655) 47 (3 * (52170 * t + 16141)) ((52170 * t + 16141) * (222 * t + 69)) (3478 * t + 1081)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_24601 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 24601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 24601 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 4935) 74 (33135 * t + 15625) 3 (47 * (52170 * t + 24601)) ((52170 * t + 24601) * (3478 * t + 1645)) (222 * t + 105)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_31651 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 31651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 31651 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 6345) 74 (99405 * t + 60308) 1 (141 * (52170 * t + 31651)) ((52170 * t + 31651) * (10434 * t + 6345)) (74 * t + 45)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_41521 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 41521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 41521 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 8319) 74 (705 * t + 563) 141 (1 * (52170 * t + 41521)) ((52170 * t + 41521) * (74 * t + 59)) (10434 * t + 8319)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_49981 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 49981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 49981 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 10011) 74 (1 * t + 1) 3 (74 * t + 71) ((52170 * t + 49981) * (3478 * t + 3337)) (141 * (52170 * t + 49981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52170_51661 (n : Nat) (hn : 2 ≤ n) (h : n % 52170 = 51661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52170 * t + 51661 := ⟨n / 52170, by omega⟩
  exact key _ (10434 * t + 10680) 1739 (52170 * t * t + 105061 * t + 52879) 1 ((1739 * t + 1780) * (52170 * t + 51661)) ((52170 * t + 51661) * (10434 * t + 10680)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_52675_48231 (n : Nat) (hn : 2 ≤ n) (h : n % 52675 = 48231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52675 * t + 48231 := ⟨n / 52675, by omega⟩
  exact keyI _ (2904 * t + 2659) 245 (1 * t + 1) 43 2904 (by omega) (by omega) (by omega)

theorem mod_52675_49771 (n : Nat) (hn : 2 ≤ n) (h : n % 52675 = 49771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 52675 * t + 49771 := ⟨n / 52675, by omega⟩
  exact keyI _ (4444 * t + 4199) 245 (1 * t + 1) 43 4444 (by omega) (by omega) (by omega)

theorem mod_53095_20301 (n : Nat) (hn : 2 ≤ n) (h : n % 53095 = 20301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 53095 * t + 20301 := ⟨n / 53095, by omega⟩
  exact keyI _ (34 * t + 13) 1517 (1 * t + 45) 7 34 (by omega) (by omega) (by omega)

theorem mod_53095_53061 (n : Nat) (hn : 2 ≤ n) (h : n % 53095 = 53061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 53095 * t + 53061 := ⟨n / 53095, by omega⟩
  exact keyI _ (2368974 * t + 2367457) 1517 (1 * t + 1) 7 2368974 (by omega) (by omega) (by omega)

theorem mod_53475_46921 (n : Nat) (hn : 2 ≤ n) (h : n % 53475 = 46921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 53475 * t + 46921 := ⟨n / 53475, by omega⟩
  exact keyI _ (3794 * t + 3329) 465 (1 * t + 1) 23 3794 (by omega) (by omega) (by omega)

theorem mod_53475_49681 (n : Nat) (hn : 2 ≤ n) (h : n % 53475 = 49681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 53475 * t + 49681 := ⟨n / 53475, by omega⟩
  exact keyI _ (6554 * t + 6089) 465 (1 * t + 1) 23 6554 (by omega) (by omega) (by omega)

theorem mod_53940_14041 (n : Nat) (hn : 2 ≤ n) (h : n % 53940 = 14041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 53940 * t + 14041 := ⟨n / 53940, by omega⟩
  exact key _ (10788 * t + 2988) 899 (53940 * t * t + 28981 * t + 3889) 2 ((899 * t + 249) * (53940 * t + 14041)) ((53940 * t + 14041) * (5394 * t + 1494)) 12
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_54285_20791 (n : Nat) (hn : 2 ≤ n) (h : n % 54285 = 20791) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 54285 * t + 20791 := ⟨n / 54285, by omega⟩
  exact key _ (10857 * t + 4224) 329 (54285 * t * t + 41911 * t + 8089) 33 ((329 * t + 128) * (54285 * t + 20791)) ((54285 * t + 20791) * (329 * t + 128)) 33
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_54390_31711 (n : Nat) (hn : 2 ≤ n) (h : n % 54390 = 31711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 54390 * t + 31711 := ⟨n / 54390, by omega⟩
  exact key _ (10878 * t + 6401) 294 (54390 * t * t + 63716 * t + 18660) 37 ((294 * t + 173) * (54390 * t + 31711)) ((54390 * t + 31711) * (294 * t + 173)) 37
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_55800_47521 (n : Nat) (hn : 2 ≤ n) (h : n % 55800 = 47521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 55800 * t + 47521 := ⟨n / 55800, by omega⟩
  exact key _ (11160 * t + 9560) 279 (1 * t + 1) 40 (279 * t + 239) ((55800 * t + 47521) * (279 * t + 239)) (40 * (55800 * t + 47521))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_56350_27721 (n : Nat) (hn : 2 ≤ n) (h : n % 56350 = 27721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 56350 * t + 27721 := ⟨n / 56350, by omega⟩
  exact key _ (11270 * t + 5995) 2254 (56350 * t * t + 57696 * t + 14746) 5 ((2254 * t + 1199) * (56350 * t + 27721)) ((56350 * t + 27721) * (2254 * t + 1199)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_56980_23941 (n : Nat) (hn : 2 ≤ n) (h : n % 56980 = 23941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 56980 * t + 23941 := ⟨n / 56980, by omega⟩
  exact key _ (11396 * t + 4840) 259 (56980 * t * t + 48141 * t + 10168) 2 ((259 * t + 110) * (56980 * t + 23941)) ((56980 * t + 23941) * (5698 * t + 2420)) 44
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_57195_32491 (n : Nat) (hn : 2 ≤ n) (h : n % 57195 = 32491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 57195 * t + 32491 := ⟨n / 57195, by omega⟩
  exact key _ (11439 * t + 6572) 369 (57195 * t * t + 65351 * t + 18667) 31 ((369 * t + 212) * (57195 * t + 32491)) ((57195 * t + 32491) * (369 * t + 212)) 31
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_57195_52021 (n : Nat) (hn : 2 ≤ n) (h : n % 57195 = 52021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 57195 * t + 52021 := ⟨n / 57195, by omega⟩
  exact key _ (11439 * t + 10478) 369 (1 * t + 1) 31 (369 * t + 338) ((57195 * t + 52021) * (369 * t + 338)) (31 * (57195 * t + 52021))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_57810_25561 (n : Nat) (hn : 2 ≤ n) (h : n % 57810 = 25561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 57810 * t + 25561 := ⟨n / 57810, by omega⟩
  exact key _ (11562 * t + 5883) 3854 (57810 * t * t + 54976 * t + 13006) 3 ((3854 * t + 1961) * (57810 * t + 25561)) ((57810 * t + 25561) * (3854 * t + 1961)) 3
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_58045_37051 (n : Nat) (hn : 2 ≤ n) (h : n % 58045 = 37051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58045 * t + 37051 := ⟨n / 58045, by omega⟩
  exact keyI _ (2469 * t + 1576) 893 (1 * t + 1) 13 2469 (by omega) (by omega) (by omega)

theorem mod_58045_55576 (n : Nat) (hn : 2 ≤ n) (h : n % 58045 = 55576) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58045 * t + 55576 := ⟨n / 58045, by omega⟩
  exact keyI _ (20994 * t + 20101) 893 (1 * t + 1) 13 20994 (by omega) (by omega) (by omega)

theorem mod_58280_56321 (n : Nat) (hn : 2 ≤ n) (h : n % 58280 = 56321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58280 * t + 56321 := ⟨n / 58280, by omega⟩
  exact keyI _ (119 * t + 115) 4 (1 * t + 1) 2914 119 (by omega) (by omega) (by omega)

theorem mod_58425_5131 (n : Nat) (hn : 2 ≤ n) (h : n % 58425 = 5131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58425 * t + 5131 := ⟨n / 58425, by omega⟩
  exact keyI _ (854 * t + 75) 779 (1 * t + 1) 15 854 (by omega) (by omega) (by omega)

theorem mod_58425_57571 (n : Nat) (hn : 2 ≤ n) (h : n % 58425 = 57571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58425 * t + 57571 := ⟨n / 58425, by omega⟩
  exact keyI _ (53294 * t + 52515) 779 (1 * t + 1) 15 53294 (by omega) (by omega) (by omega)

theorem mod_58590_27091 (n : Nat) (hn : 2 ≤ n) (h : n % 58590 = 27091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58590 * t + 27091 := ⟨n / 58590, by omega⟩
  exact key _ (11718 * t + 5456) 189 (19220 * t + 8887) 1 (62 * (58590 * t + 27091)) ((58590 * t + 27091) * (11718 * t + 5456)) (189 * t + 88)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_58590_46621 (n : Nat) (hn : 2 ≤ n) (h : n % 58590 = 46621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 58590 * t + 46621 := ⟨n / 58590, by omega⟩
  exact key _ (11718 * t + 9362) 189 (310 * t + 247) 62 (1 * (58590 * t + 46621)) ((58590 * t + 46621) * (189 * t + 151)) (11718 * t + 9362)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_59925_43351 (n : Nat) (hn : 2 ≤ n) (h : n % 59925 = 43351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 59925 * t + 43351 := ⟨n / 59925, by omega⟩
  exact keyI _ (2549 * t + 1844) 705 (1 * t + 1) 17 2549 (by omega) (by omega) (by omega)

theorem mod_59925_57376 (n : Nat) (hn : 2 ≤ n) (h : n % 59925 = 57376) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 59925 * t + 57376 := ⟨n / 59925, by omega⟩
  exact keyI _ (16574 * t + 15869) 705 (1 * t + 1) 17 16574 (by omega) (by omega) (by omega)

theorem mod_59985_59491 (n : Nat) (hn : 2 ≤ n) (h : n % 59985 = 59491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 59985 * t + 59491 := ⟨n / 59985, by omega⟩
  exact key _ (11997 * t + 11954) 279 (1 * t + 1) 1 (279 * t + 278) ((59985 * t + 59491) * (11997 * t + 11954)) (43 * (59985 * t + 59491))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_60610_21091 (n : Nat) (hn : 2 ≤ n) (h : n % 60610 = 21091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 60610 * t + 21091 := ⟨n / 60610, by omega⟩
  exact keyI _ (569 * t + 198) 6061 (1 * t + 11) 2 569 (by omega) (by omega) (by omega)

theorem mod_60610_60041 (n : Nat) (hn : 2 ≤ n) (h : n % 60610 = 60041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 60610 * t + 60041 := ⟨n / 60610, by omega⟩
  exact keyI _ (645619 * t + 639558) 6061 (1 * t + 1) 2 645619 (by omega) (by omega) (by omega)

theorem mod_60630_60511 (n : Nat) (hn : 2 ≤ n) (h : n % 60630 = 60511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 60630 * t + 60511 := ⟨n / 60630, by omega⟩
  exact keyI _ (1019 * t + 1017) 2 (1 * t + 1) 6063 1019 (by omega) (by omega) (by omega)

theorem mod_62040_41941 (n : Nat) (hn : 2 ≤ n) (h : n % 62040 = 41941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 62040 * t + 41941 := ⟨n / 62040, by omega⟩
  exact keyI _ 11 1128 1 (1139 * t + 770) 1139 (by omega) (by omega) (by omega)

theorem mod_62930_38501 (n : Nat) (hn : 2 ≤ n) (h : n % 62930 = 38501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 62930 * t + 38501 := ⟨n / 62930, by omega⟩
  exact keyI _ (559 * t + 342) 217 (1 * t + 1) 58 559 (by omega) (by omega) (by omega)

theorem mod_62930_62371 (n : Nat) (hn : 2 ≤ n) (h : n % 62930 = 62371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 62930 * t + 62371 := ⟨n / 62930, by omega⟩
  exact keyI _ (24429 * t + 24212) 217 (1 * t + 1) 58 24429 (by omega) (by omega) (by omega)

theorem mod_63085_62536 (n : Nat) (hn : 2 ≤ n) (h : n % 63085 = 62536) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 63085 * t + 62536 := ⟨n / 63085, by omega⟩
  exact keyI _ (1264 * t + 1253) 11 (1 * t + 1) 1147 1264 (by omega) (by omega) (by omega)

theorem mod_63640_63301 (n : Nat) (hn : 2 ≤ n) (h : n % 63640 = 63301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 63640 * t + 63301 := ⟨n / 63640, by omega⟩
  exact key _ (12728 * t + 12728) 339 (1) 43 296 ((63640 * t + 63301) * (296 * t + 296)) ((63640 * t + 63301) * (43 * t + 43))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_65395_10471 (n : Nat) (hn : 2 ≤ n) (h : n % 65395 = 10471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 65395 * t + 10471 := ⟨n / 65395, by omega⟩
  exact key _ (13079 * t + 2332) 1189 (65395 * t * t + 22131 * t + 1867) 11 ((1189 * t + 212) * (65395 * t + 10471)) ((65395 * t + 10471) * (1189 * t + 212)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_66215_50151 (n : Nat) (hn : 2 ≤ n) (h : n % 66215 = 50151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 66215 * t + 50151 := ⟨n / 66215, by omega⟩
  exact keyI _ (169 * t + 128) 41 (1 * t + 1) 323 169 (by omega) (by omega) (by omega)

theorem mod_66215_66046 (n : Nat) (hn : 2 ≤ n) (h : n % 66215 = 66046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 66215 * t + 66046 := ⟨n / 66215, by omega⟩
  exact keyI _ (16064 * t + 16023) 41 (1 * t + 1) 323 16064 (by omega) (by omega) (by omega)

theorem mod_66650_56421 (n : Nat) (hn : 2 ≤ n) (h : n % 66650 = 56421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 66650 * t + 56421 := ⟨n / 66650, by omega⟩
  exact keyI _ (619 * t + 524) 1333 (1 * t + 3) 10 619 (by omega) (by omega) (by omega)

theorem mod_66650_66031 (n : Nat) (hn : 2 ≤ n) (h : n % 66650 = 66031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 66650 * t + 66031 := ⟨n / 66650, by omega⟩
  exact keyI _ (143529 * t + 142196) 1333 (1 * t + 1) 10 143529 (by omega) (by omega) (by omega)

theorem mod_67425_66106 (n : Nat) (hn : 2 ≤ n) (h : n % 67425 = 66106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 67425 * t + 66106 := ⟨n / 67425, by omega⟩
  exact keyI _ (4754 * t + 4661) 93 (1 * t + 1) 145 4754 (by omega) (by omega) (by omega)

theorem mod_67445_10536 (n : Nat) (hn : 2 ≤ n) (h : n % 67445 = 10536) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 67445 * t + 10536 := ⟨n / 67445, by omega⟩
  exact key _ (13489 * t + 2173) 329 (8405 * t + 1313) 1 (41 * (67445 * t + 10536)) ((67445 * t + 10536) * (13489 * t + 2173)) (329 * t + 53)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_67445_53586 (n : Nat) (hn : 2 ≤ n) (h : n % 67445 = 53586) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 67445 * t + 53586 := ⟨n / 67445, by omega⟩
  exact key _ (13489 * t + 10783) 329 (205 * t + 163) 41 (1 * (67445 * t + 53586)) ((67445 * t + 53586) * (329 * t + 263)) (13489 * t + 10783)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_67445_62406 (n : Nat) (hn : 2 ≤ n) (h : n % 67445 = 62406) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 67445 * t + 62406 := ⟨n / 67445, by omega⟩
  exact keyI _ (174 * t + 161) 1927 (1 * t + 12) 7 174 (by omega) (by omega) (by omega)

theorem mod_67445_67271 (n : Nat) (hn : 2 ≤ n) (h : n % 67445 = 67271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 67445 * t + 67271 := ⟨n / 67445, by omega⟩
  exact keyI _ (746934 * t + 745007) 1927 (1 * t + 1) 7 746934 (by omega) (by omega) (by omega)

theorem mod_68150_31081 (n : Nat) (hn : 2 ≤ n) (h : n % 68150 = 31081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 68150 * t + 31081 := ⟨n / 68150, by omega⟩
  exact key _ (13630 * t + 6235) 94 (1 * t + 2) 145 (94 * t + 43) ((68150 * t + 31081) * (94 * t + 43)) (145 * (68150 * t + 31081))
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
