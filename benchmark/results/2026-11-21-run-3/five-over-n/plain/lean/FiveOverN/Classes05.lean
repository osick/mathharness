import FiveOverN.Key

namespace FiveOverN

theorem mod_11339_8399 (n : Nat) (hn : 2 ≤ n) (h : n % 11339 = 8399) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11339 * t + 8399 := ⟨n / 11339, by omega⟩
  exact keyII _ (27 * t + 20) 7 27 12 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_11385_9091 (n : Nat) (hn : 2 ≤ n) (h : n % 11385 = 9091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11385 * t + 9091 := ⟨n / 11385, by omega⟩
  exact keyI _ 1 2277 17 (134 * t + 107) 134 (by omega) (by omega) (by omega)

theorem mod_11439_3115 (n : Nat) (hn : 2 ≤ n) (h : n % 11439 = 3115) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11439 * t + 3115 := ⟨n / 11439, by omega⟩
  exact keyII _ (11 * t + 3) 52 11 4 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_11439_3574 (n : Nat) (hn : 2 ≤ n) (h : n % 11439 = 3574) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11439 * t + 3574 := ⟨n / 11439, by omega⟩
  exact keyII _ (16 * t + 5) 11 16 13 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_11439_6238 (n : Nat) (hn : 2 ≤ n) (h : n % 11439 = 6238) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11439 * t + 6238 := ⟨n / 11439, by omega⟩
  exact keyII _ (11 * t + 6) 16 11 13 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_11439_9019 (n : Nat) (hn : 2 ≤ n) (h : n % 11439 = 9019) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11439 * t + 9019 := ⟨n / 11439, by omega⟩
  exact keyII _ (52 * t + 41) 11 52 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_11470_2251 (n : Nat) (hn : 2 ≤ n) (h : n % 11470 = 2251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11470 * t + 2251 := ⟨n / 11470, by omega⟩
  exact key _ (2294 * t + 465) 74 (4805 * t + 943) 1 (31 * (11470 * t + 2251)) ((11470 * t + 2251) * (2294 * t + 465)) (74 * t + 15)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11470_9071 (n : Nat) (hn : 2 ≤ n) (h : n % 11470 = 9071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11470 * t + 9071 := ⟨n / 11470, by omega⟩
  exact key _ (2294 * t + 1829) 74 (155 * t + 123) 31 (1 * (11470 * t + 9071)) ((11470 * t + 9071) * (74 * t + 59)) (2294 * t + 1829)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11470_11241 (n : Nat) (hn : 2 ≤ n) (h : n % 11470 = 11241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11470 * t + 11241 := ⟨n / 11470, by omega⟩
  exact key _ (2294 * t + 2263) 74 (1 * t + 1) 1 (74 * t + 73) ((11470 * t + 11241) * (2294 * t + 2263)) (31 * (11470 * t + 11241))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11609_2575 (n : Nat) (hn : 2 ≤ n) (h : n % 11609 = 2575) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11609 * t + 2575 := ⟨n / 11609, by omega⟩
  exact keyII _ (9 * t + 2) 43 9 6 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_11609_9179 (n : Nat) (hn : 2 ≤ n) (h : n % 11609 = 9179) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11609 * t + 9179 := ⟨n / 11609, by omega⟩
  exact keyII _ (43 * t + 34) 9 43 6 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_12075_7456 (n : Nat) (hn : 2 ≤ n) (h : n % 12075 = 7456) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12075 * t + 7456 := ⟨n / 12075, by omega⟩
  exact key _ (2415 * t + 1505) 69 (12075 * t * t + 14981 * t + 4647) 35 ((69 * t + 43) * (12075 * t + 7456)) ((12075 * t + 7456) * (69 * t + 43)) 35
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12255_3811 (n : Nat) (hn : 2 ≤ n) (h : n % 12255 = 3811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12255 * t + 3811 := ⟨n / 12255, by omega⟩
  exact keyI _ 3 817 5 (164 * t + 51) 164 (by omega) (by omega) (by omega)

theorem mod_12255_8446 (n : Nat) (hn : 2 ≤ n) (h : n % 12255 = 8446) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12255 * t + 8446 := ⟨n / 12255, by omega⟩
  exact keyI _ 19 129 2 (74 * t + 51) 74 (by omega) (by omega) (by omega)

theorem mod_12255_12181 (n : Nat) (hn : 2 ≤ n) (h : n % 12255 = 12181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12255 * t + 12181 := ⟨n / 12255, by omega⟩
  exact key _ (2451 * t + 2451) 74 (2) 19 129 ((12255 * t + 12181) * (129 * t + 129)) ((12255 * t + 12181) * (19 * t + 19))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12325_1021 (n : Nat) (hn : 2 ≤ n) (h : n % 12325 = 1021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12325 * t + 1021 := ⟨n / 12325, by omega⟩
  exact keyI _ (169 * t + 14) 493 (1 * t + 3) 5 169 (by omega) (by omega) (by omega)

theorem mod_12325_12156 (n : Nat) (hn : 2 ≤ n) (h : n % 12325 = 12156) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12325 * t + 12156 := ⟨n / 12325, by omega⟩
  exact keyI _ (35954 * t + 35461) 493 (1 * t + 1) 5 35954 (by omega) (by omega) (by omega)

theorem mod_12540_7621 (n : Nat) (hn : 2 ≤ n) (h : n % 12540 = 7621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12540 * t + 7621 := ⟨n / 12540, by omega⟩
  exact key _ (2508 * t + 1577) 264 (6270 * t * t + 7753 * t + 2396) 1 ((132 * t + 83) * (12540 * t + 7621)) ((12540 * t + 7621) * (2508 * t + 1577)) 19
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12765_12631 (n : Nat) (hn : 2 ≤ n) (h : n % 12765 = 12631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12765 * t + 12631 := ⟨n / 12765, by omega⟩
  exact key _ (2553 * t + 2553) 134 (1) 23 111 ((12765 * t + 12631) * (111 * t + 111)) ((12765 * t + 12631) * (23 * t + 23))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12834_12079 (n : Nat) (hn : 2 ≤ n) (h : n % 12834 = 12079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12834 * t + 12079 := ⟨n / 12834, by omega⟩
  exact keyII _ (17 * t + 16) 1 17 151 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_12834_12817 (n : Nat) (hn : 2 ≤ n) (h : n % 12834 = 12817) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12834 * t + 12817 := ⟨n / 12834, by omega⟩
  exact keyII _ (1 * t + 1) 17 1 151 (1 * t + 18) (by omega) (by omega) (by omega)

theorem mod_13299_3316 (n : Nat) (hn : 2 ≤ n) (h : n % 13299 = 3316) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13299 * t + 3316 := ⟨n / 13299, by omega⟩
  exact keyII _ (4 * t + 1) 35 4 19 (1 * t + 9) (by omega) (by omega) (by omega)

theorem mod_13299_11779 (n : Nat) (hn : 2 ≤ n) (h : n % 13299 = 11779) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13299 * t + 11779 := ⟨n / 13299, by omega⟩
  exact keyII _ (35 * t + 31) 4 35 19 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_13485_3076 (n : Nat) (hn : 2 ≤ n) (h : n % 13485 = 3076) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13485 * t + 3076 := ⟨n / 13485, by omega⟩
  exact keyI _ (3494 * t + 797) 2697 (1 * t + 1) 1 3494 (by omega) (by omega) (by omega)

theorem mod_13485_4126 (n : Nat) (hn : 2 ≤ n) (h : n % 13485 = 4126) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13485 * t + 4126 := ⟨n / 13485, by omega⟩
  exact keyI _ (134 * t + 41) 93 (1 * t + 1) 29 134 (by omega) (by omega) (by omega)

theorem mod_13485_9991 (n : Nat) (hn : 2 ≤ n) (h : n % 13485 = 9991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13485 * t + 9991 := ⟨n / 13485, by omega⟩
  exact keyI _ (10409 * t + 7712) 2697 (1 * t + 1) 1 10409 (by omega) (by omega) (by omega)

theorem mod_13485_13351 (n : Nat) (hn : 2 ≤ n) (h : n % 13485 = 13351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13485 * t + 13351 := ⟨n / 13485, by omega⟩
  exact keyI _ (9359 * t + 9266) 93 (1 * t + 1) 29 9359 (by omega) (by omega) (by omega)

theorem mod_13545_10396 (n : Nat) (hn : 2 ≤ n) (h : n % 13545 = 10396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13545 * t + 10396 := ⟨n / 13545, by omega⟩
  exact keyI _ (314 * t + 241) 387 (1 * t + 2) 7 314 (by omega) (by omega) (by omega)

theorem mod_13545_13231 (n : Nat) (hn : 2 ≤ n) (h : n % 13545 = 13231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13545 * t + 13231 := ⟨n / 13545, by omega⟩
  exact keyI _ (16694 * t + 16307) 387 (1 * t + 1) 7 16694 (by omega) (by omega) (by omega)

theorem mod_13630_1791 (n : Nat) (hn : 2 ≤ n) (h : n % 13630 = 1791) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13630 * t + 1791 := ⟨n / 13630, by omega⟩
  exact key _ (2726 * t + 377) 94 (13630 * t * t + 3676 * t + 248) 29 ((94 * t + 13) * (13630 * t + 1791)) ((13630 * t + 1791) * (94 * t + 13)) 29
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13630_5521 (n : Nat) (hn : 2 ≤ n) (h : n % 13630 = 5521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13630 * t + 5521 := ⟨n / 13630, by omega⟩
  exact keyI _ (79 * t + 32) 47 (1 * t + 1) 58 79 (by omega) (by omega) (by omega)

theorem mod_13630_9331 (n : Nat) (hn : 2 ≤ n) (h : n % 13630 = 9331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13630 * t + 9331 := ⟨n / 13630, by omega⟩
  exact key _ (2726 * t + 1885) 94 (1 * t + 1) 29 (94 * t + 65) ((13630 * t + 9331) * (94 * t + 65)) (29 * (13630 * t + 9331))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13630_13551 (n : Nat) (hn : 2 ≤ n) (h : n % 13630 = 13551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13630 * t + 13551 := ⟨n / 13630, by omega⟩
  exact keyI _ (8109 * t + 8062) 47 (1 * t + 1) 58 8109 (by omega) (by omega) (by omega)

theorem mod_13950_12781 (n : Nat) (hn : 2 ≤ n) (h : n % 13950 = 12781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13950 * t + 12781 := ⟨n / 13950, by omega⟩
  exact keyI _ (179 * t + 164) 15 (1 * t + 1) 186 179 (by omega) (by omega) (by omega)

theorem mod_13950_13771 (n : Nat) (hn : 2 ≤ n) (h : n % 13950 = 13771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13950 * t + 13771 := ⟨n / 13950, by omega⟩
  exact keyI _ (1169 * t + 1154) 15 (1 * t + 1) 186 1169 (by omega) (by omega) (by omega)

theorem mod_13965_8191 (n : Nat) (hn : 2 ≤ n) (h : n % 13965 = 8191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13965 * t + 8191 := ⟨n / 13965, by omega⟩
  exact keyI _ (104 * t + 61) 147 (1 * t + 2) 19 104 (by omega) (by omega) (by omega)

theorem mod_13965_13861 (n : Nat) (hn : 2 ≤ n) (h : n % 13965 = 13861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13965 * t + 13861 := ⟨n / 13965, by omega⟩
  exact keyI _ (19739 * t + 19592) 147 (1 * t + 1) 19 19739 (by omega) (by omega) (by omega)

theorem mod_14100_9001 (n : Nat) (hn : 2 ≤ n) (h : n % 14100 = 9001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14100 * t + 9001 := ⟨n / 14100, by omega⟩
  exact keyI _ (3899 * t + 2489) 1410 (1 * t + 1) 2 3899 (by omega) (by omega) (by omega)

theorem mod_14145_8746 (n : Nat) (hn : 2 ≤ n) (h : n % 14145 = 8746) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14145 * t + 8746 := ⟨n / 14145, by omega⟩
  exact key _ (2829 * t + 1763) 69 (14145 * t * t + 17561 * t + 5451) 41 ((69 * t + 43) * (14145 * t + 8746)) ((14145 * t + 8746) * (69 * t + 43)) 41
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14190_6691 (n : Nat) (hn : 2 ≤ n) (h : n % 14190 = 6691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14190 * t + 6691 := ⟨n / 14190, by omega⟩
  exact key _ (2838 * t + 1364) 129 (14190 * t * t + 13511 * t + 3216) 22 ((129 * t + 62) * (14190 * t + 6691)) ((14190 * t + 6691) * (129 * t + 62)) 22
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14245_13931 (n : Nat) (hn : 2 ≤ n) (h : n % 14245 = 13931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14245 * t + 13931 := ⟨n / 14245, by omega⟩
  exact key _ (2849 * t + 2838) 259 (1 * t + 1) 1 (259 * t + 258) ((14245 * t + 13931) * (2849 * t + 2838)) (11 * (14245 * t + 13931))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14570_401 (n : Nat) (hn : 2 ≤ n) (h : n % 14570 = 401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14570 * t + 401 := ⟨n / 14570, by omega⟩
  exact keyI _ 47 62 1 (109 * t + 3) 109 (by omega) (by omega) (by omega)

theorem mod_14570_12461 (n : Nat) (hn : 2 ≤ n) (h : n % 14570 = 12461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14570 * t + 12461 := ⟨n / 14570, by omega⟩
  exact key _ (2914 * t + 2511) 94 (14570 * t * t + 25016 * t + 10738) 31 ((94 * t + 81) * (14570 * t + 12461)) ((14570 * t + 12461) * (94 * t + 81)) 31
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14570_14461 (n : Nat) (hn : 2 ≤ n) (h : n % 14570 = 14461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14570 * t + 14461 := ⟨n / 14570, by omega⟩
  exact key _ (2914 * t + 2914) 109 (1) 47 62 ((14570 * t + 14461) * (62 * t + 62)) ((14570 * t + 14461) * (47 * t + 47))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14630_12181 (n : Nat) (hn : 2 ≤ n) (h : n % 14630 = 12181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14630 * t + 12181 := ⟨n / 14630, by omega⟩
  exact key _ (2926 * t + 2478) 209 (14630 * t * t + 24571 * t + 10316) 7 ((209 * t + 177) * (14630 * t + 12181)) ((14630 * t + 12181) * (418 * t + 354)) 14
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15170_6691 (n : Nat) (hn : 2 ≤ n) (h : n % 15170 = 6691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15170 * t + 6691 := ⟨n / 15170, by omega⟩
  exact key _ (3034 * t + 1353) 74 (1 * t + 1) 41 (74 * t + 33) ((15170 * t + 6691) * (74 * t + 33)) (41 * (15170 * t + 6691))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15170_6811 (n : Nat) (hn : 2 ≤ n) (h : n % 15170 = 6811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15170 * t + 6811 := ⟨n / 15170, by omega⟩
  exact keyI _ 2 1517 31 (49 * t + 22) 49 (by omega) (by omega) (by omega)

theorem mod_15170_8741 (n : Nat) (hn : 2 ≤ n) (h : n % 15170 = 8741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15170 * t + 8741 := ⟨n / 15170, by omega⟩
  exact key _ (3034 * t + 1763) 74 (8405 * t + 4843) 1 (41 * (15170 * t + 8741)) ((15170 * t + 8741) * (3034 * t + 1763)) (74 * t + 43)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15170_15121 (n : Nat) (hn : 2 ≤ n) (h : n % 15170 = 15121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15170 * t + 15121 := ⟨n / 15170, by omega⟩
  exact key _ (3034 * t + 3034) 49 (31) 2 1517 ((15170 * t + 15121) * (1517 * t + 1517)) ((15170 * t + 15121) * (2 * t + 2))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15295_9871 (n : Nat) (hn : 2 ≤ n) (h : n % 15295 = 9871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15295 * t + 9871 := ⟨n / 15295, by omega⟩
  exact keyI _ (454 * t + 293) 161 (1 * t + 1) 19 454 (by omega) (by omega) (by omega)

theorem mod_15295_14841 (n : Nat) (hn : 2 ≤ n) (h : n % 15295 = 14841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15295 * t + 14841 := ⟨n / 15295, by omega⟩
  exact keyI _ (5424 * t + 5263) 161 (1 * t + 1) 19 5424 (by omega) (by omega) (by omega)

theorem mod_15345_11566 (n : Nat) (hn : 2 ≤ n) (h : n % 15345 = 11566) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15345 * t + 11566 := ⟨n / 15345, by omega⟩
  exact keyI _ (134 * t + 101) 33 (1 * t + 1) 93 134 (by omega) (by omega) (by omega)

theorem mod_15345_15211 (n : Nat) (hn : 2 ≤ n) (h : n % 15345 = 15211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15345 * t + 15211 := ⟨n / 15345, by omega⟩
  exact keyI _ (3779 * t + 3746) 33 (1 * t + 1) 93 3779 (by omega) (by omega) (by omega)

theorem mod_15480_7381 (n : Nat) (hn : 2 ≤ n) (h : n % 15480 = 7381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15480 * t + 7381 := ⟨n / 15480, by omega⟩
  exact key _ (3096 * t + 1505) 144 (7740 * t * t + 7453 * t + 1794) 1 ((72 * t + 35) * (15480 * t + 7381)) ((15480 * t + 7381) * (3096 * t + 1505)) 43
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15675_15601 (n : Nat) (hn : 2 ≤ n) (h : n % 15675 = 15601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15675 * t + 15601 := ⟨n / 15675, by omega⟩
  exact keyI _ (12074 * t + 12017) 57 (1 * t + 1) 55 12074 (by omega) (by omega) (by omega)

theorem mod_15785_8821 (n : Nat) (hn : 2 ≤ n) (h : n % 15785 = 8821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15785 * t + 8821 := ⟨n / 15785, by omega⟩
  exact keyI _ (34 * t + 19) 287 (1 * t + 9) 11 34 (by omega) (by omega) (by omega)

theorem mod_15785_15751 (n : Nat) (hn : 2 ≤ n) (h : n % 15785 = 15751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15785 * t + 15751 := ⟨n / 15785, by omega⟩
  exact keyI _ (133244 * t + 132957) 287 (1 * t + 1) 11 133244 (by omega) (by omega) (by omega)

theorem mod_15950_13931 (n : Nat) (hn : 2 ≤ n) (h : n % 15950 = 13931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15950 * t + 13931 := ⟨n / 15950, by omega⟩
  exact keyI _ (79 * t + 69) 10 (1 * t + 1) 319 79 (by omega) (by omega) (by omega)

theorem mod_15950_15581 (n : Nat) (hn : 2 ≤ n) (h : n % 15950 = 15581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15950 * t + 15581 := ⟨n / 15950, by omega⟩
  exact key _ (3190 * t + 3180) 319 (1 * t + 1) 1 (319 * t + 318) ((15950 * t + 15581) * (3190 * t + 3180)) (10 * (15950 * t + 15581))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16095_11071 (n : Nat) (hn : 2 ≤ n) (h : n % 16095 = 11071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16095 * t + 11071 := ⟨n / 16095, by omega⟩
  exact key _ (3219 * t + 2220) 29 (16095 * t * t + 22171 * t + 7639) 111 ((29 * t + 20) * (16095 * t + 11071)) ((16095 * t + 11071) * (29 * t + 20)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16095_15826 (n : Nat) (hn : 2 ≤ n) (h : n % 16095 = 15826) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16095 * t + 15826 := ⟨n / 16095, by omega⟩
  exact key _ (3219 * t + 3219) 269 (4) 3 1073 ((16095 * t + 15826) * (1073 * t + 1073)) ((16095 * t + 15826) * (3 * t + 3))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16120_15861 (n : Nat) (hn : 2 ≤ n) (h : n % 16120 = 15861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16120 * t + 15861 := ⟨n / 16120, by omega⟩
  exact key _ (3224 * t + 3193) 104 (1 * t + 1) 1 (104 * t + 103) ((16120 * t + 15861) * (3224 * t + 3193)) (31 * (16120 * t + 15861))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16450_2171 (n : Nat) (hn : 2 ≤ n) (h : n % 16450 = 2171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16450 * t + 2171 := ⟨n / 16450, by omega⟩
  exact key _ (3290 * t + 500) 329 (250 * t + 33) 2 (5 * (16450 * t + 2171)) ((16450 * t + 2171) * (1645 * t + 250)) (658 * t + 100)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16450_7071 (n : Nat) (hn : 2 ≤ n) (h : n % 16450 = 7071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16450 * t + 7071 := ⟨n / 16450, by omega⟩
  exact key _ (3290 * t + 1480) 329 (100 * t + 43) (2 * (16450 * t + 7071)) 5 (1645 * t + 740) ((16450 * t + 7071) * (658 * t + 296))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16650_2521 (n : Nat) (hn : 2 ≤ n) (h : n % 16650 = 2521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16650 * t + 2521 := ⟨n / 16650, by omega⟩
  exact keyI _ (1169 * t + 177) 3330 (1 * t + 3) 1 1169 (by omega) (by omega) (by omega)

theorem mod_16650_15481 (n : Nat) (hn : 2 ≤ n) (h : n % 16650 = 15481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16650 * t + 15481 := ⟨n / 16650, by omega⟩
  exact keyI _ (47429 * t + 44099) 3330 (1 * t + 1) 1 47429 (by omega) (by omega) (by omega)

theorem mod_16770_1951 (n : Nat) (hn : 2 ≤ n) (h : n % 16770 = 1951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16770 * t + 1951 := ⟨n / 16770, by omega⟩
  exact key _ (3354 * t + 416) 129 (16770 * t * t + 4031 * t + 242) 2 ((129 * t + 16) * (16770 * t + 1951)) ((16770 * t + 1951) * (1677 * t + 208)) 26
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16770_8581 (n : Nat) (hn : 2 ≤ n) (h : n % 16770 = 8581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16770 * t + 8581 := ⟨n / 16770, by omega⟩
  exact key _ (3354 * t + 1742) 129 (16770 * t * t + 17291 * t + 4457) 26 ((129 * t + 67) * (16770 * t + 8581)) ((16770 * t + 8581) * (129 * t + 67)) 26
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17020_12401 (n : Nat) (hn : 2 ≤ n) (h : n % 17020 = 12401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17020 * t + 12401 := ⟨n / 17020, by omega⟩
  exact keyI _ (339 * t + 247) 92 (1 * t + 1) 37 339 (by omega) (by omega) (by omega)

theorem mod_17020_16681 (n : Nat) (hn : 2 ≤ n) (h : n % 17020 = 16681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17020 * t + 16681 := ⟨n / 17020, by omega⟩
  exact keyI _ (4619 * t + 4527) 92 (1 * t + 1) 37 4619 (by omega) (by omega) (by omega)

theorem mod_17205_5521 (n : Nat) (hn : 2 ≤ n) (h : n % 17205 = 5521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17205 * t + 5521 := ⟨n / 17205, by omega⟩
  exact keyI _ (134 * t + 43) 3441 (1 * t + 26) 1 134 (by omega) (by omega) (by omega)

theorem mod_17205_17071 (n : Nat) (hn : 2 ≤ n) (h : n % 17205 = 17071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17205 * t + 17071 := ⟨n / 17205, by omega⟩
  exact keyI _ (441809 * t + 438368) 3441 (1 * t + 1) 1 441809 (by omega) (by omega) (by omega)

theorem mod_17390_8851 (n : Nat) (hn : 2 ≤ n) (h : n % 17390 = 8851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17390 * t + 8851 := ⟨n / 17390, by omega⟩
  exact key _ (3478 * t + 2118) 1739 (17390 * t * t + 19441 * t + 5390) 1 ((1739 * t + 1059) * (17390 * t + 8851)) ((17390 * t + 8851) * (3478 * t + 2118)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17390_10701 (n : Nat) (hn : 2 ≤ n) (h : n % 17390 = 10701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17390 * t + 10701 := ⟨n / 17390, by omega⟩
  exact key _ (3478 * t + 2488) 1739 (17390 * t * t + 23141 * t + 7655) 1 ((1739 * t + 1244) * (17390 * t + 10701)) ((17390 * t + 10701) * (3478 * t + 2488)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17575_11896 (n : Nat) (hn : 2 ≤ n) (h : n % 17575 = 11896) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17575 * t + 11896 := ⟨n / 17575, by omega⟩
  exact keyI _ (294 * t + 199) 95 (1 * t + 1) 37 294 (by omega) (by omega) (by omega)

theorem mod_17575_17221 (n : Nat) (hn : 2 ≤ n) (h : n % 17575 = 17221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17575 * t + 17221 := ⟨n / 17575, by omega⟩
  exact key _ (3515 * t + 3515) 354 (2) 5 703 ((17575 * t + 17221) * (703 * t + 703)) ((17575 * t + 17221) * (5 * t + 5))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17575_17281 (n : Nat) (hn : 2 ≤ n) (h : n % 17575 = 17281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17575 * t + 17281 := ⟨n / 17575, by omega⟩
  exact keyI _ (5679 * t + 5584) 95 (1 * t + 1) 37 5679 (by omega) (by omega) (by omega)

theorem mod_17630_9981 (n : Nat) (hn : 2 ≤ n) (h : n % 17630 = 9981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17630 * t + 9981 := ⟨n / 17630, by omega⟩
  exact keyI _ (189 * t + 107) 82 (1 * t + 1) 43 189 (by omega) (by omega) (by omega)

theorem mod_17630_17441 (n : Nat) (hn : 2 ≤ n) (h : n % 17630 = 17441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17630 * t + 17441 := ⟨n / 17630, by omega⟩
  exact keyI _ (7649 * t + 7567) 82 (1 * t + 1) 43 7649 (by omega) (by omega) (by omega)

theorem mod_17670_12751 (n : Nat) (hn : 2 ≤ n) (h : n % 17670 = 12751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17670 * t + 12751 := ⟨n / 17670, by omega⟩
  exact key _ (3534 * t + 2573) 114 (1 * t + 1) 31 (114 * t + 83) ((17670 * t + 12751) * (114 * t + 83)) (31 * (17670 * t + 12751))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17670_16171 (n : Nat) (hn : 2 ≤ n) (h : n % 17670 = 16171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17670 * t + 16171 := ⟨n / 17670, by omega⟩
  exact keyI _ (389 * t + 356) 3534 (1 * t + 10) 1 389 (by omega) (by omega) (by omega)

theorem mod_17670_17281 (n : Nat) (hn : 2 ≤ n) (h : n % 17670 = 17281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17670 * t + 17281 := ⟨n / 17670, by omega⟩
  exact keyI _ (160529 * t + 156995) 3534 (1 * t + 1) 1 160529 (by omega) (by omega) (by omega)

theorem mod_17825_7226 (n : Nat) (hn : 2 ≤ n) (h : n % 17825 = 7226) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17825 * t + 7226 := ⟨n / 17825, by omega⟩
  exact keyI _ (1374 * t + 557) 3565 (1 * t + 3) 1 1374 (by omega) (by omega) (by omega)

theorem mod_17825_7706 (n : Nat) (hn : 2 ≤ n) (h : n % 17825 = 7706) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17825 * t + 7706 := ⟨n / 17825, by omega⟩
  exact keyI _ (229 * t + 99) 3565 (1 * t + 16) 1 229 (by omega) (by omega) (by omega)

theorem mod_17825_17596 (n : Nat) (hn : 2 ≤ n) (h : n % 17825 = 17596) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17825 * t + 17596 := ⟨n / 17825, by omega⟩
  exact keyI _ (277494 * t + 273929) 3565 (1 * t + 1) 1 277494 (by omega) (by omega) (by omega)

theorem mod_17860_17501 (n : Nat) (hn : 2 ≤ n) (h : n % 17860 = 17501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17860 * t + 17501 := ⟨n / 17860, by omega⟩
  exact keyI _ (199 * t + 195) 4 (1 * t + 1) 893 199 (by omega) (by omega) (by omega)

theorem mod_17860_17661 (n : Nat) (hn : 2 ≤ n) (h : n % 17860 = 17661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17860 * t + 17661 := ⟨n / 17860, by omega⟩
  exact keyI _ (359 * t + 355) 4 (1 * t + 1) 893 359 (by omega) (by omega) (by omega)

theorem mod_17860_17681 (n : Nat) (hn : 2 ≤ n) (h : n % 17860 = 17681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17860 * t + 17681 := ⟨n / 17860, by omega⟩
  exact keyI _ (9379 * t + 9285) 94 (1 * t + 1) 38 9379 (by omega) (by omega) (by omega)

theorem mod_17955_2206 (n : Nat) (hn : 2 ≤ n) (h : n % 17955 = 2206) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17955 * t + 2206 := ⟨n / 17955, by omega⟩
  exact keyI _ (4094 * t + 503) 3591 (1 * t + 1) 1 4094 (by omega) (by omega) (by omega)

theorem mod_17955_13861 (n : Nat) (hn : 2 ≤ n) (h : n % 17955 = 13861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17955 * t + 13861 := ⟨n / 17955, by omega⟩
  exact keyI _ (15749 * t + 12158) 3591 (1 * t + 1) 1 15749 (by omega) (by omega) (by omega)

theorem mod_18060_2521 (n : Nat) (hn : 2 ≤ n) (h : n % 18060 = 2521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18060 * t + 2521 := ⟨n / 18060, by omega⟩
  exact keyI _ (2099 * t + 293) 1806 (1 * t + 1) 2 2099 (by omega) (by omega) (by omega)

theorem mod_18060_15961 (n : Nat) (hn : 2 ≤ n) (h : n % 18060 = 15961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18060 * t + 15961 := ⟨n / 18060, by omega⟩
  exact keyI _ (15539 * t + 13733) 1806 (1 * t + 1) 2 15539 (by omega) (by omega) (by omega)

theorem mod_18095_15436 (n : Nat) (hn : 2 ≤ n) (h : n % 18095 = 15436) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18095 * t + 15436 := ⟨n / 18095, by omega⟩
  exact keyI _ 7 517 1 (524 * t + 447) 524 (by omega) (by omega) (by omega)

theorem mod_18189_17119 (n : Nat) (hn : 2 ≤ n) (h : n % 18189 = 17119) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18189 * t + 17119 := ⟨n / 18189, by omega⟩
  exact keyII _ (17 * t + 16) 1 17 214 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_18189_18082 (n : Nat) (hn : 2 ≤ n) (h : n % 18189 = 18082) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18189 * t + 18082 := ⟨n / 18189, by omega⟩
  exact keyII _ (1 * t + 1) 107 1 34 (1 * t + 108) (by omega) (by omega) (by omega)

theorem mod_18189_18172 (n : Nat) (hn : 2 ≤ n) (h : n % 18189 = 18172) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18189 * t + 18172 := ⟨n / 18189, by omega⟩
  exact keyII _ (1 * t + 1) 17 1 214 (1 * t + 18) (by omega) (by omega) (by omega)

theorem mod_19350_12601 (n : Nat) (hn : 2 ≤ n) (h : n % 19350 = 12601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19350 * t + 12601 := ⟨n / 19350, by omega⟩
  exact key _ (3870 * t + 2675) 774 (19350 * t * t + 25976 * t + 8710) 5 ((774 * t + 535) * (19350 * t + 12601)) ((19350 * t + 12601) * (774 * t + 535)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19499_749 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 749) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 749 := ⟨n / 19499, by omega⟩
  exact keyII _ (26 * t + 1) 25 26 6 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19499_6478 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 6478) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 6478 := ⟨n / 19499, by omega⟩
  exact keyII _ (3 * t + 1) 65 3 20 (1 * t + 22) (by omega) (by omega) (by omega)

theorem mod_19499_11374 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 11374) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 11374 := ⟨n / 19499, by omega⟩
  exact keyII _ (12 * t + 7) 5 12 65 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19499_11697 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 11697) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 11697 := ⟨n / 19499, by omega⟩
  exact keyII _ (5 * t + 3) 12 5 65 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_19499_13499 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 13499) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 13499 := ⟨n / 19499, by omega⟩
  exact keyII _ (13 * t + 9) 4 13 75 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19499_14621 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 14621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 14621 := ⟨n / 19499, by omega⟩
  exact keyII _ (4 * t + 3) 13 4 75 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_19499_18599 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 18599) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 18599 := ⟨n / 19499, by omega⟩
  exact keyII _ (65 * t + 62) 3 65 20 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_19499_18718 (n : Nat) (hn : 2 ≤ n) (h : n % 19499 = 18718) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19499 * t + 18718 := ⟨n / 19499, by omega⟩
  exact keyII _ (25 * t + 24) 26 25 6 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_19800_8101 (n : Nat) (hn : 2 ≤ n) (h : n % 19800 = 8101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19800 * t + 8101 := ⟨n / 19800, by omega⟩
  exact key _ (3960 * t + 1640) 99 (19800 * t * t + 16301 * t + 3355) 4 ((99 * t + 41) * (19800 * t + 8101)) ((19800 * t + 8101) * (990 * t + 410)) 40
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19980_5581 (n : Nat) (hn : 2 ≤ n) (h : n % 19980 = 5581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19980 * t + 5581 := ⟨n / 19980, by omega⟩
  exact keyI _ (179 * t + 50) 666 (1 * t + 4) 6 179 (by omega) (by omega) (by omega)

theorem mod_19980_19801 (n : Nat) (hn : 2 ≤ n) (h : n % 19980 = 19801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19980 * t + 19801 := ⟨n / 19980, by omega⟩
  exact keyI _ (74339 * t + 73673) 666 (1 * t + 1) 6 74339 (by omega) (by omega) (by omega)

theorem mod_20210_19191 (n : Nat) (hn : 2 ≤ n) (h : n % 20210 = 19191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20210 * t + 19191 := ⟨n / 20210, by omega⟩
  exact keyI _ 2 2021 17 (119 * t + 113) 119 (by omega) (by omega) (by omega)

theorem mod_20350_5151 (n : Nat) (hn : 2 ≤ n) (h : n % 20350 = 5151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20350 * t + 5151 := ⟨n / 20350, by omega⟩
  exact key _ (4070 * t + 1045) 74 (1 * t + 1) 55 (74 * t + 19) ((20350 * t + 5151) * (74 * t + 19)) (55 * (20350 * t + 5151))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20350_5701 (n : Nat) (hn : 2 ≤ n) (h : n % 20350 = 5701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20350 * t + 5701 := ⟨n / 20350, by omega⟩
  exact key _ (4070 * t + 1155) 74 (20350 * t * t + 11476 * t + 1618) 11 ((74 * t + 21) * (20350 * t + 5701)) ((20350 * t + 5701) * (370 * t + 105)) 55
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20350_13951 (n : Nat) (hn : 2 ≤ n) (h : n % 20350 = 13951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20350 * t + 13951 := ⟨n / 20350, by omega⟩
  exact key _ (4070 * t + 2805) 74 (15125 * t + 10369) 1 (55 * (20350 * t + 13951)) ((20350 * t + 13951) * (4070 * t + 2805)) (74 * t + 51)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20350_17251 (n : Nat) (hn : 2 ≤ n) (h : n % 20350 = 17251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20350 * t + 17251 := ⟨n / 20350, by omega⟩
  exact key _ (4070 * t + 3465) 74 (1 * t + 1) 11 (74 * t + 63) ((20350 * t + 17251) * (370 * t + 315)) (55 * (20350 * t + 17251))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20539_14195 (n : Nat) (hn : 2 ≤ n) (h : n % 20539 = 14195) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20539 * t + 14195 := ⟨n / 20539, by omega⟩
  exact keyII _ (13 * t + 9) 316 13 1 (1 * t + 25) (by omega) (by omega) (by omega)

theorem mod_20790_11971 (n : Nat) (hn : 2 ≤ n) (h : n % 20790 = 11971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20790 * t + 11971 := ⟨n / 20790, by omega⟩
  exact key _ (4158 * t + 2513) 594 (20790 * t * t + 24536 * t + 7235) 1 ((594 * t + 359) * (20790 * t + 11971)) ((20790 * t + 11971) * (4158 * t + 2513)) 7
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21090_6481 (n : Nat) (hn : 2 ≤ n) (h : n % 21090 = 6481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21090 * t + 6481 := ⟨n / 21090, by omega⟩
  exact key _ (4218 * t + 1311) 74 (855 * t + 263) 19 (3 * (21090 * t + 6481)) ((21090 * t + 6481) * (222 * t + 69)) (1406 * t + 437)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21090_8191 (n : Nat) (hn : 2 ≤ n) (h : n % 21090 = 8191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21090 * t + 8191 := ⟨n / 21090, by omega⟩
  exact key _ (4218 * t + 1653) 74 (21090 * t * t + 16456 * t + 3210) 1 ((74 * t + 29) * (21090 * t + 8191)) ((21090 * t + 8191) * (4218 * t + 1653)) 57
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21090_14461 (n : Nat) (hn : 2 ≤ n) (h : n % 21090 = 14461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21090 * t + 14461 := ⟨n / 21090, by omega⟩
  exact key _ (4218 * t + 2907) 74 (5415 * t + 3713) 3 (19 * (21090 * t + 14461)) ((21090 * t + 14461) * (1406 * t + 969)) (222 * t + 153)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21090_18451 (n : Nat) (hn : 2 ≤ n) (h : n % 21090 = 18451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21090 * t + 18451 := ⟨n / 21090, by omega⟩
  exact key _ (4218 * t + 3705) 74 (21090 * t * t + 36976 * t + 16207) 3 ((74 * t + 65) * (21090 * t + 18451)) ((21090 * t + 18451) * (1406 * t + 1235)) 57
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21090_20731 (n : Nat) (hn : 2 ≤ n) (h : n % 21090 = 20731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21090 * t + 20731 := ⟨n / 21090, by omega⟩
  exact key _ (4218 * t + 4161) 74 (1 * t + 1) 1 (74 * t + 73) ((21090 * t + 20731) * (4218 * t + 4161)) (57 * (21090 * t + 20731))
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
