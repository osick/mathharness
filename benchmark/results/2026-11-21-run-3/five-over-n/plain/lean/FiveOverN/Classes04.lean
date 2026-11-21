import FiveOverN.Key

namespace FiveOverN

theorem mod_4785_3601 (n : Nat) (hn : 2 ≤ n) (h : n % 4785 = 3601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4785 * t + 3601 := ⟨n / 4785, by omega⟩
  exact key _ (957 * t + 726) 29 (1815 * t + 1366) 3 (11 * (4785 * t + 3601)) ((4785 * t + 3601) * (319 * t + 242)) (87 * t + 66)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4959_4339 (n : Nat) (hn : 2 ≤ n) (h : n % 4959 = 4339) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4959 * t + 4339 := ⟨n / 4959, by omega⟩
  exact keyII _ (8 * t + 7) 1 8 124 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_5075_1471 (n : Nat) (hn : 2 ≤ n) (h : n % 5075 = 1471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5075 * t + 1471 := ⟨n / 5075, by omega⟩
  exact keyI _ (69 * t + 20) 1015 (1 * t + 15) 1 69 (by omega) (by omega) (by omega)

theorem mod_5075_5006 (n : Nat) (hn : 2 ≤ n) (h : n % 5075 = 5006) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5075 * t + 5006 := ⟨n / 5075, by omega⟩
  exact keyI _ (74654 * t + 73639) 1015 (1 * t + 1) 1 74654 (by omega) (by omega) (by omega)

theorem mod_5170_2931 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 2931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 2931 := ⟨n / 5170, by omega⟩
  exact key _ (1034 * t + 605) 94 (605 * t + 343) 1 (11 * (5170 * t + 2931)) ((5170 * t + 2931) * (1034 * t + 605)) (94 * t + 55)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5170_4361 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 4361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 4361 := ⟨n / 5170, by omega⟩
  exact key _ (1034 * t + 891) 94 (5170 * t * t + 8816 * t + 3758) 11 ((94 * t + 81) * (5170 * t + 4361)) ((5170 * t + 4361) * (94 * t + 81)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5170_4471 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 4471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 4471 := ⟨n / 5170, by omega⟩
  exact key _ (1034 * t + 913) 94 (1 * t + 1) 11 (94 * t + 83) ((5170 * t + 4471) * (94 * t + 83)) (11 * (5170 * t + 4471))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5170_4531 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 4531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 4531 := ⟨n / 5170, by omega⟩
  exact keyI _ (89 * t + 78) 11 (1 * t + 1) 94 89 (by omega) (by omega) (by omega)

theorem mod_5170_5081 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 5081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 5081 := ⟨n / 5170, by omega⟩
  exact keyI _ (639 * t + 628) 11 (1 * t + 1) 94 639 (by omega) (by omega) (by omega)

theorem mod_5170_5141 (n : Nat) (hn : 2 ≤ n) (h : n % 5170 = 5141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5170 * t + 5141 := ⟨n / 5170, by omega⟩
  exact keyI _ (8379 * t + 8332) 47 (1 * t + 1) 22 8379 (by omega) (by omega) (by omega)

theorem mod_5225_3601 (n : Nat) (hn : 2 ≤ n) (h : n % 5225 = 3601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5225 * t + 3601 := ⟨n / 5225, by omega⟩
  exact keyI _ 19 55 1 (74 * t + 51) 74 (by omega) (by omega) (by omega)

theorem mod_5365_4226 (n : Nat) (hn : 2 ≤ n) (h : n % 5365 = 4226) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5365 * t + 4226 := ⟨n / 5365, by omega⟩
  exact key _ (1073 * t + 851) 29 (185 * t + 147) 37 (1 * (5365 * t + 4226)) ((5365 * t + 4226) * (29 * t + 23)) (1073 * t + 851)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5365_5151 (n : Nat) (hn : 2 ≤ n) (h : n % 5365 = 5151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5365 * t + 5151 := ⟨n / 5365, by omega⟩
  exact key _ (1073 * t + 1036) 29 (1 * t + 1) 1 (29 * t + 28) ((5365 * t + 5151) * (1073 * t + 1036)) (37 * (5365 * t + 5151))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5394_5329 (n : Nat) (hn : 2 ≤ n) (h : n % 5394 = 5329) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5394 * t + 5329 := ⟨n / 5394, by omega⟩
  exact keyII _ (83 * t + 82) 1 83 13 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_5439_4075 (n : Nat) (hn : 2 ≤ n) (h : n % 5439 = 4075) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5439 * t + 4075 := ⟨n / 5439, by omega⟩
  exact keyII _ (4 * t + 3) 17 4 16 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_5439_4159 (n : Nat) (hn : 2 ≤ n) (h : n % 5439 = 4159) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5439 * t + 4159 := ⟨n / 5439, by omega⟩
  exact keyII _ (17 * t + 13) 4 17 16 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_5550_1501 (n : Nat) (hn : 2 ≤ n) (h : n % 5550 = 1501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5550 * t + 1501 := ⟨n / 5550, by omega⟩
  exact key _ (1110 * t + 315) 74 (5550 * t * t + 3076 * t + 426) 3 ((74 * t + 21) * (5550 * t + 1501)) ((5550 * t + 1501) * (370 * t + 105)) 15
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5550_2251 (n : Nat) (hn : 2 ≤ n) (h : n % 5550 = 2251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5550 * t + 2251 := ⟨n / 5550, by omega⟩
  exact key _ (1110 * t + 465) 74 (5550 * t * t + 4576 * t + 943) 1 ((74 * t + 31) * (5550 * t + 2251)) ((5550 * t + 2251) * (1110 * t + 465)) 15
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5550_3151 (n : Nat) (hn : 2 ≤ n) (h : n % 5550 = 3151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5550 * t + 3151 := ⟨n / 5550, by omega⟩
  exact key _ (1110 * t + 645) 74 (5550 * t * t + 6376 * t + 1831) 1 ((74 * t + 43) * (5550 * t + 3151)) ((5550 * t + 3151) * (1110 * t + 645)) 15
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5550_3901 (n : Nat) (hn : 2 ≤ n) (h : n % 5550 = 3901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5550 * t + 3901 := ⟨n / 5550, by omega⟩
  exact key _ (1110 * t + 795) 74 (5550 * t * t + 7876 * t + 2794) 3 ((74 * t + 53) * (5550 * t + 3901)) ((5550 * t + 3901) * (370 * t + 265)) 15
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5719_1394 (n : Nat) (hn : 2 ≤ n) (h : n % 5719 = 1394) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5719 * t + 1394 := ⟨n / 5719, by omega⟩
  exact keyII _ (4 * t + 1) 143 4 2 (1 * t + 36) (by omega) (by omega) (by omega)

theorem mod_5719_5559 (n : Nat) (hn : 2 ≤ n) (h : n % 5719 = 5559) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5719 * t + 5559 := ⟨n / 5719, by omega⟩
  exact keyII _ (143 * t + 139) 4 143 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_5735_506 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 506) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 506 := ⟨n / 5735, by omega⟩
  exact keyI _ 31 37 2 (34 * t + 3) 34 (by omega) (by omega) (by omega)

theorem mod_5735_1316 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 1316) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 1316 := ⟨n / 5735, by omega⟩
  exact keyI _ (414 * t + 95) 1147 (1 * t + 3) 1 414 (by omega) (by omega) (by omega)

theorem mod_5735_5021 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 5021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 5021 := ⟨n / 5735, by omega⟩
  exact keyI _ (249 * t + 218) 31 (1 * t + 1) 37 249 (by omega) (by omega) (by omega)

theorem mod_5735_5321 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 5321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 5321 := ⟨n / 5735, by omega⟩
  exact keyI _ (15889 * t + 14742) 1147 (1 * t + 1) 1 15889 (by omega) (by omega) (by omega)

theorem mod_5735_5486 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 5486) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 5486 := ⟨n / 5735, by omega⟩
  exact keyI _ (714 * t + 683) 31 (1 * t + 1) 37 714 (by omega) (by omega) (by omega)

theorem mod_5735_5701 (n : Nat) (hn : 2 ≤ n) (h : n % 5735 = 5701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5735 * t + 5701 := ⟨n / 5735, by omega⟩
  exact key _ (1147 * t + 1147) 34 (2) 31 37 ((5735 * t + 5701) * (37 * t + 37)) ((5735 * t + 5701) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5800_881 (n : Nat) (hn : 2 ≤ n) (h : n % 5800 = 881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5800 * t + 881 := ⟨n / 5800, by omega⟩
  exact keyI _ 5 232 3 (79 * t + 12) 79 (by omega) (by omega) (by omega)

theorem mod_6090_3571 (n : Nat) (hn : 2 ≤ n) (h : n % 6090 = 3571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6090 * t + 3571 := ⟨n / 6090, by omega⟩
  exact key _ (1218 * t + 749) 174 (6090 * t * t + 7316 * t + 2196) 7 ((174 * t + 107) * (6090 * t + 3571)) ((6090 * t + 3571) * (174 * t + 107)) 7
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6355_5636 (n : Nat) (hn : 2 ≤ n) (h : n % 6355 = 5636) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6355 * t + 5636 := ⟨n / 6355, by omega⟩
  exact keyI _ (274 * t + 243) 31 (1 * t + 1) 41 274 (by omega) (by omega) (by omega)

theorem mod_6355_6081 (n : Nat) (hn : 2 ≤ n) (h : n % 6355 = 6081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6355 * t + 6081 := ⟨n / 6355, by omega⟩
  exact keyI _ (719 * t + 688) 31 (1 * t + 1) 41 719 (by omega) (by omega) (by omega)

theorem mod_6380_2661 (n : Nat) (hn : 2 ≤ n) (h : n % 6380 = 2661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6380 * t + 2661 := ⟨n / 6380, by omega⟩
  exact keyI _ (199 * t + 83) 116 (1 * t + 1) 11 199 (by omega) (by omega) (by omega)

theorem mod_6765_3931 (n : Nat) (hn : 2 ≤ n) (h : n % 6765 = 3931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6765 * t + 3931 := ⟨n / 6765, by omega⟩
  exact keyI _ 33 41 1 (74 * t + 43) 74 (by omega) (by omega) (by omega)

theorem mod_6765_6691 (n : Nat) (hn : 2 ≤ n) (h : n % 6765 = 6691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6765 * t + 6691 := ⟨n / 6765, by omega⟩
  exact key _ (1353 * t + 1353) 74 (1) 33 41 ((6765 * t + 6691) * (41 * t + 41)) ((6765 * t + 6691) * (33 * t + 33))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6815_5441 (n : Nat) (hn : 2 ≤ n) (h : n % 6815 = 5441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6815 * t + 5441 := ⟨n / 6815, by omega⟩
  exact keyI _ 1 1363 11 (124 * t + 99) 124 (by omega) (by omega) (by omega)

theorem mod_6820_6621 (n : Nat) (hn : 2 ≤ n) (h : n % 6820 = 6621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6820 * t + 6621 := ⟨n / 6820, by omega⟩
  exact key _ (1364 * t + 1333) 44 (1 * t + 1) 1 (44 * t + 43) ((6820 * t + 6621) * (1364 * t + 1333)) (31 * (6820 * t + 6621))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6840_1261 (n : Nat) (hn : 2 ≤ n) (h : n % 6840 = 1261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6840 * t + 1261 := ⟨n / 6840, by omega⟩
  exact keyI _ 8 171 1 (179 * t + 33) 179 (by omega) (by omega) (by omega)

theorem mod_6975_6571 (n : Nat) (hn : 2 ≤ n) (h : n % 6975 = 6571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6975 * t + 6571 := ⟨n / 6975, by omega⟩
  exact key _ (1395 * t + 1370) 279 (1 * t + 1) 5 (279 * t + 274) ((6975 * t + 6571) * (279 * t + 274)) (5 * (6975 * t + 6571))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7030_4381 (n : Nat) (hn : 2 ≤ n) (h : n % 7030 = 4381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7030 * t + 4381 := ⟨n / 7030, by omega⟩
  exact keyI _ (69 * t + 43) 1406 (1 * t + 21) 1 69 (by omega) (by omega) (by omega)

theorem mod_7030_5151 (n : Nat) (hn : 2 ≤ n) (h : n % 7030 = 5151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7030 * t + 5151 := ⟨n / 7030, by omega⟩
  exact key _ (1406 * t + 1045) 74 (1 * t + 1) 19 (74 * t + 55) ((7030 * t + 5151) * (74 * t + 55)) (19 * (7030 * t + 5151))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7030_6101 (n : Nat) (hn : 2 ≤ n) (h : n % 7030 = 6101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7030 * t + 6101 := ⟨n / 7030, by omega⟩
  exact key _ (1406 * t + 1235) 74 (7030 * t * t + 12276 * t + 5359) 1 ((74 * t + 65) * (7030 * t + 6101)) ((7030 * t + 6101) * (1406 * t + 1235)) 19
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7030_6861 (n : Nat) (hn : 2 ≤ n) (h : n % 7030 = 6861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7030 * t + 6861 := ⟨n / 7030, by omega⟩
  exact key _ (1406 * t + 1387) 74 (1 * t + 1) 1 (74 * t + 73) ((7030 * t + 6861) * (1406 * t + 1387)) (19 * (7030 * t + 6861))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7030_6961 (n : Nat) (hn : 2 ≤ n) (h : n % 7030 = 6961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7030 * t + 6961 := ⟨n / 7030, by omega⟩
  exact keyI _ (143249 * t + 141843) 1406 (1 * t + 1) 1 143249 (by omega) (by omega) (by omega)

theorem mod_7095_916 (n : Nat) (hn : 2 ≤ n) (h : n % 7095 = 916) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7095 * t + 916 := ⟨n / 7095, by omega⟩
  exact key _ (1419 * t + 209) 129 (7095 * t * t + 1961 * t + 135) 11 ((129 * t + 19) * (7095 * t + 916)) ((7095 * t + 916) * (129 * t + 19)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7130_4121 (n : Nat) (hn : 2 ≤ n) (h : n % 7130 = 4121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7130 * t + 4121 := ⟨n / 7130, by omega⟩
  exact keyI _ (109 * t + 63) 46 (1 * t + 1) 31 109 (by omega) (by omega) (by omega)

theorem mod_7285_6726 (n : Nat) (hn : 2 ≤ n) (h : n % 7285 = 6726) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7285 * t + 6726 := ⟨n / 7285, by omega⟩
  exact keyI _ (404 * t + 373) 31 (1 * t + 1) 47 404 (by omega) (by omega) (by omega)

theorem mod_7285_6881 (n : Nat) (hn : 2 ≤ n) (h : n % 7285 = 6881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7285 * t + 6881 := ⟨n / 7285, by omega⟩
  exact keyI _ (559 * t + 528) 31 (1 * t + 1) 47 559 (by omega) (by omega) (by omega)

theorem mod_7310_4931 (n : Nat) (hn : 2 ≤ n) (h : n % 7310 = 4931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7310 * t + 4931 := ⟨n / 7310, by omega⟩
  exact keyI _ (169 * t + 114) 731 (1 * t + 5) 2 169 (by omega) (by omega) (by omega)

theorem mod_7310_7141 (n : Nat) (hn : 2 ≤ n) (h : n % 7310 = 7141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7310 * t + 7141 := ⟨n / 7310, by omega⟩
  exact keyI _ (31619 * t + 30888) 731 (1 * t + 1) 2 31619 (by omega) (by omega) (by omega)

theorem mod_7350_2731 (n : Nat) (hn : 2 ≤ n) (h : n % 7350 = 2731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7350 * t + 2731 := ⟨n / 7350, by omega⟩
  exact key _ (1470 * t + 605) 294 (7350 * t * t + 5756 * t + 1124) 5 ((294 * t + 121) * (7350 * t + 2731)) ((7350 * t + 2731) * (294 * t + 121)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7525_6581 (n : Nat) (hn : 2 ≤ n) (h : n % 7525 = 6581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7525 * t + 6581 := ⟨n / 7525, by omega⟩
  exact keyI _ (279 * t + 244) 35 (1 * t + 1) 43 279 (by omega) (by omega) (by omega)

theorem mod_7525_7246 (n : Nat) (hn : 2 ≤ n) (h : n % 7525 = 7246) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7525 * t + 7246 := ⟨n / 7525, by omega⟩
  exact keyI _ (944 * t + 909) 35 (1 * t + 1) 43 944 (by omega) (by omega) (by omega)

theorem mod_7585_2136 (n : Nat) (hn : 2 ≤ n) (h : n % 7585 = 2136) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7585 * t + 2136 := ⟨n / 7585, by omega⟩
  exact keyI _ (174 * t + 49) 1517 (1 * t + 9) 1 174 (by omega) (by omega) (by omega)

theorem mod_7585_3931 (n : Nat) (hn : 2 ≤ n) (h : n % 7585 = 3931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7585 * t + 3931 := ⟨n / 7585, by omega⟩
  exact keyI _ (3149 * t + 1632) 1517 (1 * t + 1) 1 3149 (by omega) (by omega) (by omega)

theorem mod_7585_4436 (n : Nat) (hn : 2 ≤ n) (h : n % 7585 = 4436) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7585 * t + 4436 := ⟨n / 7585, by omega⟩
  exact keyI _ (3654 * t + 2137) 1517 (1 * t + 1) 1 3654 (by omega) (by omega) (by omega)

theorem mod_7585_6046 (n : Nat) (hn : 2 ≤ n) (h : n % 7585 = 6046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7585 * t + 6046 := ⟨n / 7585, by omega⟩
  exact keyI _ 1 1517 22 (69 * t + 55) 69 (by omega) (by omega) (by omega)

theorem mod_7585_7516 (n : Nat) (hn : 2 ≤ n) (h : n % 7585 = 7516) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7585 * t + 7516 := ⟨n / 7585, by omega⟩
  exact key _ (1517 * t + 1517) 69 (22) 1 1517 ((7585 * t + 7516) * (1517 * t + 1517)) ((7585 * t + 7516) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7595_4691 (n : Nat) (hn : 2 ≤ n) (h : n % 7595 = 4691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7595 * t + 4691 := ⟨n / 7595, by omega⟩
  exact keyI _ (34 * t + 21) 217 (1 * t + 7) 7 34 (by omega) (by omega) (by omega)

theorem mod_7955_4451 (n : Nat) (hn : 2 ≤ n) (h : n % 7955 = 4451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7955 * t + 4451 := ⟨n / 7955, by omega⟩
  exact keyI _ (84 * t + 47) 37 (1 * t + 1) 43 84 (by omega) (by omega) (by omega)

theorem mod_7955_7891 (n : Nat) (hn : 2 ≤ n) (h : n % 7955 = 7891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7955 * t + 7891 := ⟨n / 7955, by omega⟩
  exact keyI _ (4599 * t + 4562) 37 (1 * t + 1) 43 4599 (by omega) (by omega) (by omega)

theorem mod_7975_2806 (n : Nat) (hn : 2 ≤ n) (h : n % 7975 = 2806) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7975 * t + 2806 := ⟨n / 7975, by omega⟩
  exact keyI _ 5 319 6 (54 * t + 19) 54 (by omega) (by omega) (by omega)

theorem mod_7995_2926 (n : Nat) (hn : 2 ≤ n) (h : n % 7995 = 2926) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7995 * t + 2926 := ⟨n / 7995, by omega⟩
  exact keyI _ (194 * t + 71) 123 (1 * t + 1) 13 194 (by omega) (by omega) (by omega)

theorem mod_7995_7801 (n : Nat) (hn : 2 ≤ n) (h : n % 7995 = 7801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7995 * t + 7801 := ⟨n / 7995, by omega⟩
  exact keyI _ (5069 * t + 4946) 123 (1 * t + 1) 13 5069 (by omega) (by omega) (by omega)

theorem mod_8029_7883 (n : Nat) (hn : 2 ≤ n) (h : n % 8029 = 7883) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8029 * t + 7883 := ⟨n / 8029, by omega⟩
  exact keyII _ (1 * t + 1) 146 1 11 (1 * t + 147) (by omega) (by omega) (by omega)

theorem mod_8029_7974 (n : Nat) (hn : 2 ≤ n) (h : n % 8029 = 7974) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8029 * t + 7974 := ⟨n / 8029, by omega⟩
  exact keyII _ (146 * t + 145) 1 146 11 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_8084_2305 (n : Nat) (hn : 2 ≤ n) (h : n % 8084 = 2305) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8084 * t + 2305 := ⟨n / 8084, by omega⟩
  exact keyII _ (7 * t + 2) 33 7 7 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_8084_6369 (n : Nat) (hn : 2 ≤ n) (h : n % 8084 = 6369) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8084 * t + 6369 := ⟨n / 8084, by omega⟩
  exact keyII _ (33 * t + 26) 7 33 7 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_8084_7545 (n : Nat) (hn : 2 ≤ n) (h : n % 8084 = 7545) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8084 * t + 7545 := ⟨n / 8084, by omega⟩
  exact keyII _ (1 * t + 1) 539 1 3 (1 * t + 540) (by omega) (by omega) (by omega)

theorem mod_8084_8069 (n : Nat) (hn : 2 ≤ n) (h : n % 8084 = 8069) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8084 * t + 8069 := ⟨n / 8084, by omega⟩
  exact keyII _ (539 * t + 538) 1 539 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_8170_5141 (n : Nat) (hn : 2 ≤ n) (h : n % 8170 = 5141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8170 * t + 5141 := ⟨n / 8170, by omega⟩
  exact key _ (1634 * t + 1032) 19 (8170 * t * t + 10301 * t + 3247) 1 ((19 * t + 12) * (8170 * t + 5141)) ((8170 * t + 5141) * (1634 * t + 1032)) 86
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8170_7721 (n : Nat) (hn : 2 ≤ n) (h : n % 8170 = 7721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8170 * t + 7721 := ⟨n / 8170, by omega⟩
  exact key _ (1634 * t + 1548) 19 (1 * t + 1) 1 (19 * t + 18) ((8170 * t + 7721) * (1634 * t + 1548)) (86 * (8170 * t + 7721))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8225_4971 (n : Nat) (hn : 2 ≤ n) (h : n % 8225 = 4971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8225 * t + 4971 := ⟨n / 8225, by omega⟩
  exact keyI _ (594 * t + 359) 235 (1 * t + 1) 7 594 (by omega) (by omega) (by omega)

theorem mod_8225_7631 (n : Nat) (hn : 2 ≤ n) (h : n % 8225 = 7631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8225 * t + 7631 := ⟨n / 8225, by omega⟩
  exact keyI _ (3254 * t + 3019) 235 (1 * t + 1) 7 3254 (by omega) (by omega) (by omega)

theorem mod_8265_1351 (n : Nat) (hn : 2 ≤ n) (h : n % 8265 = 1351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8265 * t + 1351 := ⟨n / 8265, by omega⟩
  exact keyI _ (104 * t + 17) 87 (1 * t + 1) 19 104 (by omega) (by omega) (by omega)

theorem mod_8265_8161 (n : Nat) (hn : 2 ≤ n) (h : n % 8265 = 8161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8265 * t + 8161 := ⟨n / 8265, by omega⟩
  exact keyI _ (6914 * t + 6827) 87 (1 * t + 1) 19 6914 (by omega) (by omega) (by omega)

theorem mod_8385_3901 (n : Nat) (hn : 2 ≤ n) (h : n % 8385 = 3901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8385 * t + 3901 := ⟨n / 8385, by omega⟩
  exact key _ (1677 * t + 806) 129 (8385 * t * t + 7931 * t + 1875) 13 ((129 * t + 62) * (8385 * t + 3901)) ((8385 * t + 3901) * (129 * t + 62)) 13
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8385_7021 (n : Nat) (hn : 2 ≤ n) (h : n % 8385 = 7021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8385 * t + 7021 := ⟨n / 8385, by omega⟩
  exact key _ (1677 * t + 1430) 129 (8385 * t * t + 14171 * t + 5987) 13 ((129 * t + 110) * (8385 * t + 7021)) ((8385 * t + 7021) * (129 * t + 110)) 13
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8385_7216 (n : Nat) (hn : 2 ≤ n) (h : n % 8385 = 7216) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8385 * t + 7216 := ⟨n / 8385, by omega⟩
  exact key _ (1677 * t + 1469) 129 (8385 * t * t + 14561 * t + 6321) 1 ((129 * t + 113) * (8385 * t + 7216)) ((8385 * t + 7216) * (1677 * t + 1469)) 13
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8510_4831 (n : Nat) (hn : 2 ≤ n) (h : n % 8510 = 4831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8510 * t + 4831 := ⟨n / 8510, by omega⟩
  exact keyI _ (229 * t + 130) 1702 (1 * t + 8) 1 229 (by omega) (by omega) (by omega)

theorem mod_8510_8281 (n : Nat) (hn : 2 ≤ n) (h : n % 8510 = 8281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8510 * t + 8281 := ⟨n / 8510, by omega⟩
  exact keyI _ (63249 * t + 61547) 1702 (1 * t + 1) 1 63249 (by omega) (by omega) (by omega)

theorem mod_8525_1301 (n : Nat) (hn : 2 ≤ n) (h : n % 8525 = 1301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8525 * t + 1301 := ⟨n / 8525, by omega⟩
  exact keyI _ (249 * t + 38) 1705 (1 * t + 7) 1 249 (by omega) (by omega) (by omega)

theorem mod_8525_8276 (n : Nat) (hn : 2 ≤ n) (h : n % 8525 = 8276) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8525 * t + 8276 := ⟨n / 8525, by omega⟩
  exact keyI _ (58374 * t + 56669) 1705 (1 * t + 1) 1 58374 (by omega) (by omega) (by omega)

theorem mod_8835_5236 (n : Nat) (hn : 2 ≤ n) (h : n % 8835 = 5236) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8835 * t + 5236 := ⟨n / 8835, by omega⟩
  exact keyI _ (734 * t + 435) 1767 (1 * t + 3) 1 734 (by omega) (by omega) (by omega)

theorem mod_8835_7051 (n : Nat) (hn : 2 ≤ n) (h : n % 8835 = 7051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8835 * t + 7051 := ⟨n / 8835, by omega⟩
  exact keyI _ 1 1767 17 (104 * t + 83) 104 (by omega) (by omega) (by omega)

theorem mod_8835_8101 (n : Nat) (hn : 2 ≤ n) (h : n % 8835 = 8101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8835 * t + 8101 := ⟨n / 8835, by omega⟩
  exact keyI _ (21269 * t + 19502) 1767 (1 * t + 1) 1 21269 (by omega) (by omega) (by omega)

theorem mod_8835_8731 (n : Nat) (hn : 2 ≤ n) (h : n % 8835 = 8731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8835 * t + 8731 := ⟨n / 8835, by omega⟩
  exact key _ (1767 * t + 1767) 104 (17) 1 1767 ((8835 * t + 8731) * (1767 * t + 1767)) ((8835 * t + 8731) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8835_8761 (n : Nat) (hn : 2 ≤ n) (h : n % 8835 = 8761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8835 * t + 8761 := ⟨n / 8835, by omega⟩
  exact key _ (1767 * t + 1767) 74 (8) 3 589 ((8835 * t + 8761) * (589 * t + 589)) ((8835 * t + 8761) * (3 * t + 3))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8930_6471 (n : Nat) (hn : 2 ≤ n) (h : n % 8930 = 6471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8930 * t + 6471 := ⟨n / 8930, by omega⟩
  exact keyI _ (69 * t + 50) 19 (1 * t + 1) 94 69 (by omega) (by omega) (by omega)

theorem mod_8930_7401 (n : Nat) (hn : 2 ≤ n) (h : n % 8930 = 7401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8930 * t + 7401 := ⟨n / 8930, by omega⟩
  exact keyI _ (549 * t + 455) 94 (1 * t + 1) 19 549 (by omega) (by omega) (by omega)

theorem mod_8930_8381 (n : Nat) (hn : 2 ≤ n) (h : n % 8930 = 8381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8930 * t + 8381 := ⟨n / 8930, by omega⟩
  exact keyI _ (1529 * t + 1435) 94 (1 * t + 1) 19 1529 (by omega) (by omega) (by omega)

theorem mod_8930_8481 (n : Nat) (hn : 2 ≤ n) (h : n % 8930 = 8481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8930 * t + 8481 := ⟨n / 8930, by omega⟩
  exact keyI _ 2 893 5 (179 * t + 170) 179 (by omega) (by omega) (by omega)

theorem mod_8930_8861 (n : Nat) (hn : 2 ≤ n) (h : n % 8930 = 8861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8930 * t + 8861 := ⟨n / 8930, by omega⟩
  exact keyI _ (2459 * t + 2440) 19 (1 * t + 1) 94 2459 (by omega) (by omega) (by omega)

theorem mod_8990_2761 (n : Nat) (hn : 2 ≤ n) (h : n % 8990 = 2761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8990 * t + 2761 := ⟨n / 8990, by omega⟩
  exact key _ (1798 * t + 558) 29 (8990 * t * t + 5551 * t + 859) 62 ((29 * t + 9) * (8990 * t + 2761)) ((8990 * t + 2761) * (29 * t + 9)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8990_8341 (n : Nat) (hn : 2 ≤ n) (h : n % 8990 = 8341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8990 * t + 8341 := ⟨n / 8990, by omega⟩
  exact key _ (1798 * t + 1674) 29 (1 * t + 2) 31 (29 * t + 27) ((8990 * t + 8341) * (58 * t + 54)) (62 * (8990 * t + 8341))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9065_4761 (n : Nat) (hn : 2 ≤ n) (h : n % 9065 = 4761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9065 * t + 4761 := ⟨n / 9065, by omega⟩
  exact key _ (1813 * t + 962) 49 (9065 * t * t + 9571 * t + 2527) 37 ((49 * t + 26) * (9065 * t + 4761)) ((9065 * t + 4761) * (49 * t + 26)) 37
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9870_3151 (n : Nat) (hn : 2 ≤ n) (h : n % 9870 = 3151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9870 * t + 3151 := ⟨n / 9870, by omega⟩
  exact key _ (1974 * t + 696) 329 (9870 * t * t + 6631 * t + 1111) 3 ((329 * t + 116) * (9870 * t + 3151)) ((9870 * t + 3151) * (658 * t + 232)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9890_1361 (n : Nat) (hn : 2 ≤ n) (h : n % 9890 = 1361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9890 * t + 1361 := ⟨n / 9890, by omega⟩
  exact keyI _ 23 86 1 (109 * t + 15) 109 (by omega) (by omega) (by omega)

theorem mod_9890_9781 (n : Nat) (hn : 2 ≤ n) (h : n % 9890 = 9781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9890 * t + 9781 := ⟨n / 9890, by omega⟩
  exact key _ (1978 * t + 1978) 109 (1) 23 86 ((9890 * t + 9781) * (86 * t + 86)) ((9890 * t + 9781) * (23 * t + 23))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10005_9781 (n : Nat) (hn : 2 ≤ n) (h : n % 10005 = 9781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10005 * t + 9781 := ⟨n / 10005, by omega⟩
  exact keyI _ 3 667 5 (134 * t + 131) 134 (by omega) (by omega) (by omega)

theorem mod_10005_9871 (n : Nat) (hn : 2 ≤ n) (h : n % 10005 = 9871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10005 * t + 9871 := ⟨n / 10005, by omega⟩
  exact keyI _ (224 * t + 221) 3 (1 * t + 1) 667 224 (by omega) (by omega) (by omega)

theorem mod_10045_6511 (n : Nat) (hn : 2 ≤ n) (h : n % 10045 = 6511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10045 * t + 6511 := ⟨n / 10045, by omega⟩
  exact key _ (2009 * t + 1312) 49 (8405 * t + 5448) 1 (41 * (10045 * t + 6511)) ((10045 * t + 6511) * (2009 * t + 1312)) (49 * t + 32)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10105_6116 (n : Nat) (hn : 2 ≤ n) (h : n % 10105 = 6116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10105 * t + 6116 := ⟨n / 10105, by omega⟩
  exact keyI _ (1449 * t + 877) 2021 (1 * t + 2) 1 1449 (by omega) (by omega) (by omega)

theorem mod_10105_8656 (n : Nat) (hn : 2 ≤ n) (h : n % 10105 = 8656) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10105 * t + 8656 := ⟨n / 10105, by omega⟩
  exact keyI _ (14094 * t + 12073) 2021 (1 * t + 1) 1 14094 (by omega) (by omega) (by omega)

theorem mod_10199_2199 (n : Nat) (hn : 2 ≤ n) (h : n % 10199 = 2199) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10199 * t + 2199 := ⟨n / 10199, by omega⟩
  exact keyII _ (51 * t + 11) 40 51 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_10199_7393 (n : Nat) (hn : 2 ≤ n) (h : n % 10199 = 7393) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10199 * t + 7393 := ⟨n / 10199, by omega⟩
  exact keyII _ (40 * t + 29) 51 40 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_10340_4581 (n : Nat) (hn : 2 ≤ n) (h : n % 10340 = 4581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10340 * t + 4581 := ⟨n / 10340, by omega⟩
  exact keyI _ (79 * t + 35) 44 (1 * t + 1) 47 79 (by omega) (by omega) (by omega)

theorem mod_10340_9041 (n : Nat) (hn : 2 ≤ n) (h : n % 10340 = 9041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10340 * t + 9041 := ⟨n / 10340, by omega⟩
  exact keyI _ 11 188 1 (199 * t + 174) 199 (by omega) (by omega) (by omega)

theorem mod_10340_10261 (n : Nat) (hn : 2 ≤ n) (h : n % 10340 = 10261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10340 * t + 10261 := ⟨n / 10340, by omega⟩
  exact keyI _ (5759 * t + 5715) 44 (1 * t + 1) 47 5759 (by omega) (by omega) (by omega)

theorem mod_10360_7701 (n : Nat) (hn : 2 ≤ n) (h : n % 10360 = 7701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10360 * t + 7701 := ⟨n / 10360, by omega⟩
  exact key _ (2072 * t + 1592) 259 (10360 * t * t + 15661 * t + 5917) 4 ((259 * t + 199) * (10360 * t + 7701)) ((10360 * t + 7701) * (518 * t + 398)) 8
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10360_9941 (n : Nat) (hn : 2 ≤ n) (h : n % 10360 = 9941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10360 * t + 9941 := ⟨n / 10360, by omega⟩
  exact key _ (2072 * t + 2040) 259 (1 * t + 1) 4 (259 * t + 255) ((10360 * t + 9941) * (518 * t + 510)) (8 * (10360 * t + 9941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10619_7379 (n : Nat) (hn : 2 ≤ n) (h : n % 10619 = 7379) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10619 * t + 7379 := ⟨n / 10619, by omega⟩
  exact keyII _ (59 * t + 41) 18 59 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_10619_7666 (n : Nat) (hn : 2 ≤ n) (h : n % 10619 = 7666) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10619 * t + 7666 := ⟨n / 10619, by omega⟩
  exact keyII _ (18 * t + 13) 59 18 2 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_10619_8233 (n : Nat) (hn : 2 ≤ n) (h : n % 10619 = 8233) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10619 * t + 8233 := ⟨n / 10619, by omega⟩
  exact keyII _ (9 * t + 7) 236 9 1 (1 * t + 27) (by omega) (by omega) (by omega)

theorem mod_10619_10214 (n : Nat) (hn : 2 ≤ n) (h : n % 10619 = 10214) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10619 * t + 10214 := ⟨n / 10619, by omega⟩
  exact keyII _ (236 * t + 227) 9 236 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_10730_8851 (n : Nat) (hn : 2 ≤ n) (h : n % 10730 = 8851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10730 * t + 8851 := ⟨n / 10730, by omega⟩
  exact key _ (2146 * t + 1776) 29 (10730 * t * t + 17731 * t + 7325) 1 ((29 * t + 24) * (10730 * t + 8851)) ((10730 * t + 8851) * (2146 * t + 1776)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10879_10239 (n : Nat) (hn : 2 ≤ n) (h : n % 10879 = 10239) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10879 * t + 10239 := ⟨n / 10879, by omega⟩
  exact keyII _ (17 * t + 16) 1 17 128 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_10989_8623 (n : Nat) (hn : 2 ≤ n) (h : n % 10989 = 8623) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10989 * t + 8623 := ⟨n / 10989, by omega⟩
  exact keyII _ (14 * t + 11) 157 14 1 (1 * t + 12) (by omega) (by omega) (by omega)

theorem mod_10989_10009 (n : Nat) (hn : 2 ≤ n) (h : n % 10989 = 10009) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10989 * t + 10009 := ⟨n / 10989, by omega⟩
  exact keyII _ (157 * t + 143) 14 157 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_11339_1616 (n : Nat) (hn : 2 ≤ n) (h : n % 11339 = 1616) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11339 * t + 1616 := ⟨n / 11339, by omega⟩
  exact keyII _ (7 * t + 1) 27 7 12 (1 * t + 4) (by omega) (by omega) (by omega)

end FiveOverN
