import FiveOverN.Key

namespace FiveOverN

theorem mod_111860_109481 (n : Nat) (hn : 2 ≤ n) (h : n % 111860 = 109481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 111860 * t + 109481 := ⟨n / 111860, by omega⟩
  exact keyI _ (30939 * t + 30281) 658 (1 * t + 1) 34 30939 (by omega) (by omega) (by omega)

theorem mod_112665_62791 (n : Nat) (hn : 2 ≤ n) (h : n % 112665 = 62791) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 112665 * t + 62791 := ⟨n / 112665, by omega⟩
  exact keyI _ 111 203 1 (314 * t + 175) 314 (by omega) (by omega) (by omega)

theorem mod_112665_112351 (n : Nat) (hn : 2 ≤ n) (h : n % 112665 = 112351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 112665 * t + 112351 := ⟨n / 112665, by omega⟩
  exact key _ (22533 * t + 22533) 314 (1) 111 203 ((112665 * t + 112351) * (203 * t + 203)) ((112665 * t + 112351) * (111 * t + 111))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_113035_27561 (n : Nat) (hn : 2 ≤ n) (h : n % 113035 = 27561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 113035 * t + 27561 := ⟨n / 113035, by omega⟩
  exact keyI _ 37 611 2 (324 * t + 79) 324 (by omega) (by omega) (by omega)

theorem mod_113035_112711 (n : Nat) (hn : 2 ≤ n) (h : n % 113035 = 112711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 113035 * t + 112711 := ⟨n / 113035, by omega⟩
  exact key _ (22607 * t + 22607) 324 (2) 37 611 ((113035 * t + 112711) * (611 * t + 611)) ((113035 * t + 112711) * (37 * t + 37))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_113305_82281 (n : Nat) (hn : 2 ≤ n) (h : n % 113305 = 82281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 113305 * t + 82281 := ⟨n / 113305, by omega⟩
  exact keyI _ (84 * t + 61) 527 (1 * t + 7) 43 84 (by omega) (by omega) (by omega)

theorem mod_114390_71551 (n : Nat) (hn : 2 ≤ n) (h : n % 114390 = 71551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 114390 * t + 71551 := ⟨n / 114390, by omega⟩
  exact key _ (22878 * t + 14384) 369 (114390 * t * t + 143471 * t + 44986) 2 ((369 * t + 232) * (114390 * t + 71551)) ((114390 * t + 71551) * (11439 * t + 7192)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_114390_113401 (n : Nat) (hn : 2 ≤ n) (h : n % 114390 = 113401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 114390 * t + 113401 := ⟨n / 114390, by omega⟩
  exact key _ (22878 * t + 22754) 369 (1 * t + 1) 2 (369 * t + 367) ((114390 * t + 113401) * (11439 * t + 11377)) (62 * (114390 * t + 113401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_114595_114531 (n : Nat) (hn : 2 ≤ n) (h : n % 114595 = 114531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 114595 * t + 114531 := ⟨n / 114595, by omega⟩
  exact key _ (22919 * t + 22919) 64 (9) 43 533 ((114595 * t + 114531) * (533 * t + 533)) ((114595 * t + 114531) * (43 * t + 43))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_115444_115389 (n : Nat) (hn : 2 ≤ n) (h : n % 115444 = 115389) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 115444 * t + 115389 := ⟨n / 115444, by omega⟩
  exact keyII _ (2099 * t + 2098) 1 2099 11 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_118030_117481 (n : Nat) (hn : 2 ≤ n) (h : n % 118030 = 117481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 118030 * t + 117481 := ⟨n / 118030, by omega⟩
  exact key _ (23606 * t + 23606) 549 (43) 1 23606 ((118030 * t + 117481) * (23606 * t + 23606)) ((118030 * t + 117481) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_118465_69751 (n : Nat) (hn : 2 ≤ n) (h : n % 118465 = 69751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 118465 * t + 69751 := ⟨n / 118465, by omega⟩
  exact keyI _ (1909 * t + 1124) 23693 (1 * t + 13) 1 1909 (by omega) (by omega) (by omega)

theorem mod_118465_94706 (n : Nat) (hn : 2 ≤ n) (h : n % 118465 = 94706) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 118465 * t + 94706 := ⟨n / 118465, by omega⟩
  exact keyI _ 1 23693 66 (359 * t + 287) 359 (by omega) (by omega) (by omega)

theorem mod_118465_116556 (n : Nat) (hn : 2 ≤ n) (h : n % 118465 = 116556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 118465 * t + 116556 := ⟨n / 118465, by omega⟩
  exact keyI _ (1470294 * t + 1446601) 23693 (1 * t + 1) 1 1470294 (by omega) (by omega) (by omega)

theorem mod_119970_9181 (n : Nat) (hn : 2 ≤ n) (h : n % 119970 = 9181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119970 * t + 9181 := ⟨n / 119970, by omega⟩
  exact key _ (23994 * t + 1892) 279 (18490 * t + 1415) 2 (43 * (119970 * t + 9181)) ((119970 * t + 9181) * (11997 * t + 946)) (558 * t + 44)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_119970_36271 (n : Nat) (hn : 2 ≤ n) (h : n % 119970 = 36271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119970 * t + 36271 := ⟨n / 119970, by omega⟩
  exact key _ (23994 * t + 7409) 774 (119970 * t * t + 73316 * t + 11200) 31 ((774 * t + 239) * (119970 * t + 36271)) ((119970 * t + 36271) * (774 * t + 239)) 31
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_119970_82711 (n : Nat) (hn : 2 ≤ n) (h : n % 119970 = 82711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119970 * t + 82711 := ⟨n / 119970, by omega⟩
  exact key _ (23994 * t + 16598) 279 (1 * t + 1) 86 (279 * t + 193) ((119970 * t + 82711) * (279 * t + 193)) (86 * (119970 * t + 82711))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_119970_113671 (n : Nat) (hn : 2 ≤ n) (h : n % 119970 = 113671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 119970 * t + 113671 := ⟨n / 119970, by omega⟩
  exact key _ (23994 * t + 22790) 279 (860 * t + 815) 43 (2 * (119970 * t + 113671)) ((119970 * t + 113671) * (558 * t + 530)) (11997 * t + 11395)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_120435_111931 (n : Nat) (hn : 2 ≤ n) (h : n % 120435 = 111931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 120435 * t + 111931 := ⟨n / 120435, by omega⟩
  exact keyI _ (524 * t + 487) 37 (1 * t + 1) 651 524 (by omega) (by omega) (by omega)

theorem mod_120435_119911 (n : Nat) (hn : 2 ≤ n) (h : n % 120435 = 119911) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 120435 * t + 119911 := ⟨n / 120435, by omega⟩
  exact keyI _ (8504 * t + 8467) 37 (1 * t + 1) 651 8504 (by omega) (by omega) (by omega)

theorem mod_121770_112771 (n : Nat) (hn : 2 ≤ n) (h : n % 121770 = 112771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 121770 * t + 112771 := ⟨n / 121770, by omega⟩
  exact key _ (24354 * t + 22673) 594 (1 * t + 1) 41 (594 * t + 553) ((121770 * t + 112771) * (594 * t + 553)) (41 * (121770 * t + 112771))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_125860_125721 (n : Nat) (hn : 2 ≤ n) (h : n % 125860 = 125721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 125860 * t + 125721 := ⟨n / 125860, by omega⟩
  exact keyI _ (56139 * t + 56077) 62 (1 * t + 1) 406 56139 (by omega) (by omega) (by omega)

theorem mod_126540_38881 (n : Nat) (hn : 2 ≤ n) (h : n % 126540 = 38881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 126540 * t + 38881 := ⟨n / 126540, by omega⟩
  exact keyI _ (179 * t + 55) 12654 (1 * t + 71) 2 179 (by omega) (by omega) (by omega)

theorem mod_126730_120271 (n : Nat) (hn : 2 ≤ n) (h : n % 126730 = 120271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 126730 * t + 120271 := ⟨n / 126730, by omega⟩
  exact keyI _ (569 * t + 540) 29 (1 * t + 1) 874 569 (by omega) (by omega) (by omega)

theorem mod_126730_126161 (n : Nat) (hn : 2 ≤ n) (h : n % 126730 = 126161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 126730 * t + 126161 := ⟨n / 126730, by omega⟩
  exact keyI _ (6459 * t + 6430) 29 (1 * t + 1) 874 6459 (by omega) (by omega) (by omega)

theorem mod_128535_118486 (n : Nat) (hn : 2 ≤ n) (h : n % 128535 = 118486) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 128535 * t + 118486 := ⟨n / 128535, by omega⟩
  exact key _ (25707 * t + 23739) 209 (75645 * t + 69731) 1 (123 * (128535 * t + 118486)) ((128535 * t + 118486) * (25707 * t + 23739)) (209 * t + 193)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_130790_85381 (n : Nat) (hn : 2 ≤ n) (h : n % 130790 = 85381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130790 * t + 85381 := ⟨n / 130790, by omega⟩
  exact keyI _ (1299 * t + 848) 451 (1 * t + 1) 58 1299 (by omega) (by omega) (by omega)

theorem mod_130790_129491 (n : Nat) (hn : 2 ≤ n) (h : n % 130790 = 129491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 130790 * t + 129491 := ⟨n / 130790, by omega⟩
  exact keyI _ (45409 * t + 44958) 451 (1 * t + 1) 58 45409 (by omega) (by omega) (by omega)

theorem mod_133300_11701 (n : Nat) (hn : 2 ≤ n) (h : n % 133300 = 11701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133300 * t + 11701 := ⟨n / 133300, by omega⟩
  exact key _ (26660 * t + 2365) 124 (133300 * t * t + 23526 * t + 1038) 1 ((124 * t + 11) * (133300 * t + 11701)) ((133300 * t + 11701) * (26660 * t + 2365)) 215
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_133300_28901 (n : Nat) (hn : 2 ≤ n) (h : n % 133300 = 28901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133300 * t + 28901 := ⟨n / 133300, by omega⟩
  exact key _ (26660 * t + 5805) 124 (133300 * t * t + 57926 * t + 6293) 5 ((124 * t + 27) * (133300 * t + 28901)) ((133300 * t + 28901) * (5332 * t + 1161)) 215
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_133300_84801 (n : Nat) (hn : 2 ≤ n) (h : n % 133300 = 84801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133300 * t + 84801 := ⟨n / 133300, by omega⟩
  exact key _ (26660 * t + 16985) 124 (231125 * t + 147034) 1 (215 * (133300 * t + 84801)) ((133300 * t + 84801) * (26660 * t + 16985)) (124 * t + 79)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_133300_123501 (n : Nat) (hn : 2 ≤ n) (h : n % 133300 = 123501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133300 * t + 123501 := ⟨n / 133300, by omega⟩
  exact key _ (26660 * t + 24725) 124 (46225 * t + 42827) 5 (43 * (133300 * t + 123501)) ((133300 * t + 123501) * (5332 * t + 4945)) (620 * t + 575)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_133300_132101 (n : Nat) (hn : 2 ≤ n) (h : n % 133300 = 132101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133300 * t + 132101 := ⟨n / 133300, by omega⟩
  exact key _ (26660 * t + 26445) 124 (1 * t + 1) 1 (124 * t + 123) ((133300 * t + 132101) * (26660 * t + 26445)) (215 * (133300 * t + 132101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_133574_132889 (n : Nat) (hn : 2 ≤ n) (h : n % 133574 = 132889) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133574 * t + 132889 := ⟨n / 133574, by omega⟩
  exact keyII _ (195 * t + 194) 1 195 137 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_133574_133379 (n : Nat) (hn : 2 ≤ n) (h : n % 133574 = 133379) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133574 * t + 133379 := ⟨n / 133574, by omega⟩
  exact keyII _ (685 * t + 684) 1 685 39 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_133950_91951 (n : Nat) (hn : 2 ≤ n) (h : n % 133950 = 91951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133950 * t + 91951 := ⟨n / 133950, by omega⟩
  exact keyI _ (1499 * t + 1029) 470 (1 * t + 1) 57 1499 (by omega) (by omega) (by omega)

theorem mod_133950_132451 (n : Nat) (hn : 2 ≤ n) (h : n % 133950 = 132451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 133950 * t + 132451 := ⟨n / 133950, by omega⟩
  exact keyI _ (41999 * t + 41529) 470 (1 * t + 1) 57 41999 (by omega) (by omega) (by omega)

theorem mod_134680_30941 (n : Nat) (hn : 2 ≤ n) (h : n % 134680 = 30941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134680 * t + 30941 := ⟨n / 134680, by omega⟩
  exact key _ (26936 * t + 6240) 259 (134680 * t * t + 62141 * t + 7168) 52 ((259 * t + 60) * (134680 * t + 30941)) ((134680 * t + 30941) * (518 * t + 120)) 104
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134680_100101 (n : Nat) (hn : 2 ≤ n) (h : n % 134680 = 100101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134680 * t + 100101 := ⟨n / 134680, by omega⟩
  exact key _ (26936 * t + 20072) 259 (54080 * t + 40195) 1 (104 * (134680 * t + 100101)) ((134680 * t + 100101) * (26936 * t + 20072)) (259 * t + 193)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134680_107381 (n : Nat) (hn : 2 ≤ n) (h : n % 134680 = 107381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134680 * t + 107381 := ⟨n / 134680, by omega⟩
  exact key _ (26936 * t + 21497) 104 (1295 * t + 1035) 259 (1 * (134680 * t + 107381)) ((134680 * t + 107381) * (104 * t + 83)) (26936 * t + 21497)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134680_125581 (n : Nat) (hn : 2 ≤ n) (h : n % 134680 = 125581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134680 * t + 125581 := ⟨n / 134680, by omega⟩
  exact key _ (26936 * t + 25168) 259 (4160 * t + 3879) 13 (8 * (134680 * t + 125581)) ((134680 * t + 125581) * (2072 * t + 1936)) (3367 * t + 3146)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134850_96601 (n : Nat) (hn : 2 ≤ n) (h : n % 134850 = 96601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134850 * t + 96601 := ⟨n / 134850, by omega⟩
  exact key _ (26970 * t + 19500) 899 (134850 * t * t + 194101 * t + 69845) 5 ((899 * t + 650) * (134850 * t + 96601)) ((134850 * t + 96601) * (5394 * t + 3900)) 30
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134890_43541 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 43541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 43541 := ⟨n / 134890, by omega⟩
  exact key _ (26978 * t + 8774) 329 (134890 * t * t + 87411 * t + 14161) 82 ((329 * t + 107) * (134890 * t + 43541)) ((134890 * t + 43541) * (329 * t + 107)) 82
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134890_100941 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 100941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 100941 := ⟨n / 134890, by omega⟩
  exact key _ (26978 * t + 20254) 329 (1 * t + 1) 82 (329 * t + 247) ((134890 * t + 100941) * (329 * t + 247)) (82 * (134890 * t + 100941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134890_107521 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 107521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 107521 := ⟨n / 134890, by omega⟩
  exact keyI _ 1 26978 391 (69 * t + 55) 69 (by omega) (by omega) (by omega)

theorem mod_134890_113401 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 113401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 113401 := ⟨n / 134890, by omega⟩
  exact key _ (26978 * t + 22795) 574 (134890 * t * t + 227376 * t + 95818) 47 ((574 * t + 485) * (134890 * t + 113401)) ((134890 * t + 113401) * (574 * t + 485)) 47
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134890_116691 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 116691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 116691 := ⟨n / 134890, by omega⟩
  exact key _ (26978 * t + 23453) 574 (134890 * t * t + 233956 * t + 101444) 47 ((574 * t + 499) * (134890 * t + 116691)) ((134890 * t + 116691) * (574 * t + 499)) 47
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_134890_134821 (n : Nat) (hn : 2 ≤ n) (h : n % 134890 = 134821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 134890 * t + 134821 := ⟨n / 134890, by omega⟩
  exact key _ (26978 * t + 26978) 69 (391) 1 26978 ((134890 * t + 134821) * (26978 * t + 26978)) ((134890 * t + 134821) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_135470_102811 (n : Nat) (hn : 2 ≤ n) (h : n % 135470 = 102811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 135470 * t + 102811 := ⟨n / 135470, by omega⟩
  exact keyI _ (1149 * t + 872) 1426 (1 * t + 2) 19 1149 (by omega) (by omega) (by omega)

theorem mod_135470_134321 (n : Nat) (hn : 2 ≤ n) (h : n % 135470 = 134321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 135470 * t + 134321 := ⟨n / 135470, by omega⟩
  exact keyI _ (168129 * t + 166703) 1426 (1 * t + 1) 19 168129 (by omega) (by omega) (by omega)

theorem mod_138415_96606 (n : Nat) (hn : 2 ≤ n) (h : n % 138415 = 96606) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 138415 * t + 96606 := ⟨n / 138415, by omega⟩
  exact keyI _ (1119 * t + 781) 1457 (1 * t + 2) 19 1119 (by omega) (by omega) (by omega)

theorem mod_138415_137296 (n : Nat) (hn : 2 ≤ n) (h : n % 138415 = 137296) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 138415 * t + 137296 := ⟨n / 138415, by omega⟩
  exact keyI _ (180224 * t + 178767) 1457 (1 * t + 1) 19 180224 (by omega) (by omega) (by omega)

theorem mod_139810_129771 (n : Nat) (hn : 2 ≤ n) (h : n % 139810 = 129771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 139810 * t + 129771 := ⟨n / 139810, by omega⟩
  exact keyI _ (4749 * t + 4408) 341 (1 * t + 1) 82 4749 (by omega) (by omega) (by omega)

theorem mod_140530_115441 (n : Nat) (hn : 2 ≤ n) (h : n % 140530 = 115441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 140530 * t + 115441 := ⟨n / 140530, by omega⟩
  exact keyI _ (157429 * t + 129323) 28106 (1 * t + 1) 1 157429 (by omega) (by omega) (by omega)

theorem mod_141450_138121 (n : Nat) (hn : 2 ≤ n) (h : n % 141450 = 138121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 141450 * t + 138121 := ⟨n / 141450, by omega⟩
  exact key _ (28290 * t + 28190) 2829 (1 * t + 1) 10 (2829 * t + 2819) ((141450 * t + 138121) * (2829 * t + 2819)) (10 * (141450 * t + 138121))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_143115_116656 (n : Nat) (hn : 2 ≤ n) (h : n % 143115 = 116656) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 143115 * t + 116656 := ⟨n / 143115, by omega⟩
  exact keyI _ (1574 * t + 1283) 28623 (1 * t + 19) 1 1574 (by omega) (by omega) (by omega)

theorem mod_143115_141541 (n : Nat) (hn : 2 ≤ n) (h : n % 143115 = 141541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 143115 * t + 141541 := ⟨n / 143115, by omega⟩
  exact keyI _ (2602529 * t + 2573906) 28623 (1 * t + 1) 1 2602529 (by omega) (by omega) (by omega)

theorem mod_144115_132516 (n : Nat) (hn : 2 ≤ n) (h : n % 144115 = 132516) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 144115 * t + 132516 := ⟨n / 144115, by omega⟩
  exact keyI _ (1404 * t + 1291) 1517 (1 * t + 2) 19 1404 (by omega) (by omega) (by omega)

theorem mod_144115_142711 (n : Nat) (hn : 2 ≤ n) (h : n % 144115 = 142711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 144115 * t + 142711 := ⟨n / 144115, by omega⟩
  exact keyI _ (155714 * t + 154197) 1517 (1 * t + 1) 19 155714 (by omega) (by omega) (by omega)

theorem mod_144525_48826 (n : Nat) (hn : 2 ≤ n) (h : n % 144525 = 48826) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 144525 * t + 48826 := ⟨n / 144525, by omega⟩
  exact keyI _ (74 * t + 25) 123 (1 * t + 2) 235 74 (by omega) (by omega) (by omega)

theorem mod_144525_144451 (n : Nat) (hn : 2 ≤ n) (h : n % 144525 = 144451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 144525 * t + 144451 := ⟨n / 144525, by omega⟩
  exact keyI _ (240224 * t + 240101) 123 (1 * t + 1) 235 240224 (by omega) (by omega) (by omega)

theorem mod_147815_120701 (n : Nat) (hn : 2 ≤ n) (h : n % 147815 = 120701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 147815 * t + 120701 := ⟨n / 147815, by omega⟩
  exact keyI _ 47 629 4 (169 * t + 138) 169 (by omega) (by omega) (by omega)

theorem mod_147815_147646 (n : Nat) (hn : 2 ≤ n) (h : n % 147815 = 147646) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 147815 * t + 147646 := ⟨n / 147815, by omega⟩
  exact key _ (29563 * t + 29563) 169 (4) 47 629 ((147815 * t + 147646) * (629 * t + 629)) ((147815 * t + 147646) * (47 * t + 47))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_149554_84849 (n : Nat) (hn : 2 ≤ n) (h : n % 149554 = 84849) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 149554 * t + 84849 := ⟨n / 149554, by omega⟩
  exact keyII _ (7 * t + 4) 4273 7 1 (1 * t + 611) (by omega) (by omega) (by omega)

theorem mod_149554_149309 (n : Nat) (hn : 2 ≤ n) (h : n % 149554 = 149309) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 149554 * t + 149309 := ⟨n / 149554, by omega⟩
  exact keyII _ (4273 * t + 4266) 7 4273 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_149930_20641 (n : Nat) (hn : 2 ≤ n) (h : n % 149930 = 20641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 149930 * t + 20641 := ⟨n / 149930, by omega⟩
  exact key _ (29986 * t + 4147) 94 (149930 * t * t + 41376 * t + 2858) 319 ((94 * t + 13) * (149930 * t + 20641)) ((149930 * t + 20641) * (94 * t + 13)) 319
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_149930_47871 (n : Nat) (hn : 2 ≤ n) (h : n % 149930 = 47871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 149930 * t + 47871 := ⟨n / 149930, by omega⟩
  exact keyI _ (1519 * t + 485) 1034 (1 * t + 1) 29 1519 (by omega) (by omega) (by omega)

theorem mod_149930_148411 (n : Nat) (hn : 2 ≤ n) (h : n % 149930 = 148411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 149930 * t + 148411 := ⟨n / 149930, by omega⟩
  exact keyI _ (102059 * t + 101025) 1034 (1 * t + 1) 29 102059 (by omega) (by omega) (by omega)

theorem mod_151575_23101 (n : Nat) (hn : 2 ≤ n) (h : n % 151575 = 23101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 151575 * t + 23101 := ⟨n / 151575, by omega⟩
  exact keyI _ 43 705 2 (374 * t + 57) 374 (by omega) (by omega) (by omega)

theorem mod_151575_97681 (n : Nat) (hn : 2 ≤ n) (h : n % 151575 = 97681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 151575 * t + 97681 := ⟨n / 151575, by omega⟩
  exact keyI _ 3 10105 2 (5054 * t + 3257) 5054 (by omega) (by omega) (by omega)

theorem mod_153140_116481 (n : Nat) (hn : 2 ≤ n) (h : n % 153140 = 116481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153140 * t + 116481 := ⟨n / 153140, by omega⟩
  exact keyI _ (259 * t + 197) 62 (1 * t + 1) 494 259 (by omega) (by omega) (by omega)

theorem mod_153140_152881 (n : Nat) (hn : 2 ≤ n) (h : n % 153140 = 152881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153140 * t + 152881 := ⟨n / 153140, by omega⟩
  exact keyI _ (36659 * t + 36597) 62 (1 * t + 1) 494 36659 (by omega) (by omega) (by omega)

theorem mod_153295_114406 (n : Nat) (hn : 2 ≤ n) (h : n % 153295 = 114406) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153295 * t + 114406 := ⟨n / 153295, by omega⟩
  exact keyI _ 23 1333 4 (339 * t + 253) 339 (by omega) (by omega) (by omega)

theorem mod_153295_145016 (n : Nat) (hn : 2 ≤ n) (h : n % 153295 = 145016) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153295 * t + 145016 := ⟨n / 153295, by omega⟩
  exact keyI _ (574 * t + 543) 31 (1 * t + 1) 989 574 (by omega) (by omega) (by omega)

theorem mod_153450_105301 (n : Nat) (hn : 2 ≤ n) (h : n % 153450 = 105301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153450 * t + 105301 := ⟨n / 153450, by omega⟩
  exact key _ (30690 * t + 21080) 99 (1 * t + 1) 31 (99 * t + 68) ((153450 * t + 105301) * (990 * t + 680)) (310 * (153450 * t + 105301))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_153615_18166 (n : Nat) (hn : 2 ≤ n) (h : n % 153615 = 18166) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 153615 * t + 18166 := ⟨n / 153615, by omega⟩
  exact key _ (30723 * t + 3675) 209 (153615 * t * t + 36541 * t + 2173) 7 ((209 * t + 25) * (153615 * t + 18166)) ((153615 * t + 18166) * (4389 * t + 525)) 147
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_156310_156171 (n : Nat) (hn : 2 ≤ n) (h : n % 156310 = 156171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 156310 * t + 156171 := ⟨n / 156310, by omega⟩
  exact keyI _ (86589 * t + 86512) 77 (1 * t + 1) 406 86589 (by omega) (by omega) (by omega)

theorem mod_158730_70981 (n : Nat) (hn : 2 ≤ n) (h : n % 158730 = 70981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 158730 * t + 70981 := ⟨n / 158730, by omega⟩
  exact key _ (31746 * t + 14282) 429 (740 * t + 331) 37 (2 * (158730 * t + 70981)) ((158730 * t + 70981) * (858 * t + 386)) (15873 * t + 7141)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_158730_99841 (n : Nat) (hn : 2 ≤ n) (h : n % 158730 = 99841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 158730 * t + 99841 := ⟨n / 158730, by omega⟩
  exact key _ (31746 * t + 20054) 429 (13690 * t + 8611) 2 (37 * (158730 * t + 99841)) ((158730 * t + 99841) * (15873 * t + 10027)) (858 * t + 542)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_160270_148921 (n : Nat) (hn : 2 ≤ n) (h : n % 160270 = 148921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 160270 * t + 148921 := ⟨n / 160270, by omega⟩
  exact keyI _ 62 517 1 (579 * t + 538) 579 (by omega) (by omega) (by omega)

theorem mod_160270_159691 (n : Nat) (hn : 2 ≤ n) (h : n % 160270 = 159691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 160270 * t + 159691 := ⟨n / 160270, by omega⟩
  exact key _ (32054 * t + 32054) 579 (1) 62 517 ((160270 * t + 159691) * (517 * t + 517)) ((160270 * t + 159691) * (62 * t + 62))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_160515_13906 (n : Nat) (hn : 2 ≤ n) (h : n % 160515 = 13906) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 160515 * t + 13906 := ⟨n / 160515, by omega⟩
  exact keyI _ (404 * t + 35) 369 (1 * t + 1) 87 404 (by omega) (by omega) (by omega)

theorem mod_160515_160111 (n : Nat) (hn : 2 ≤ n) (h : n % 160515 = 160111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 160515 * t + 160111 := ⟨n / 160515, by omega⟩
  exact keyI _ (146609 * t + 146240) 369 (1 * t + 1) 87 146609 (by omega) (by omega) (by omega)

theorem mod_160950_100651 (n : Nat) (hn : 2 ≤ n) (h : n % 160950 = 100651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 160950 * t + 100651 := ⟨n / 160950, by omega⟩
  exact key _ (32190 * t + 20165) 174 (171125 * t + 107014) 1 (185 * (160950 * t + 100651)) ((160950 * t + 100651) * (32190 * t + 20165)) (174 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_161820_43921 (n : Nat) (hn : 2 ≤ n) (h : n % 161820 = 43921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 161820 * t + 43921 := ⟨n / 161820, by omega⟩
  exact key _ (32364 * t + 8964) 899 (161820 * t * t + 88741 * t + 12165) 6 ((899 * t + 249) * (161820 * t + 43921)) ((161820 * t + 43921) * (5394 * t + 1494)) 36
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_161820_61201 (n : Nat) (hn : 2 ≤ n) (h : n % 161820 = 61201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 161820 * t + 61201 := ⟨n / 161820, by omega⟩
  exact key _ (32364 * t + 12296) 279 (161820 * t * t + 122681 * t + 23252) 2 ((279 * t + 106) * (161820 * t + 61201)) ((161820 * t + 61201) * (16182 * t + 6148)) 116
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_166315_76856 (n : Nat) (hn : 2 ≤ n) (h : n % 166315 = 76856) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166315 * t + 76856 := ⟨n / 166315, by omega⟩
  exact keyI _ (21629 * t + 9995) 33263 (1 * t + 2) 1 21629 (by omega) (by omega) (by omega)

theorem mod_166315_132116 (n : Nat) (hn : 2 ≤ n) (h : n % 166315 = 132116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166315 * t + 132116 := ⟨n / 166315, by omega⟩
  exact key _ (33263 * t + 26603) 899 (185 * t + 147) 37 (1 * (166315 * t + 132116)) ((166315 * t + 132116) * (899 * t + 719)) (33263 * t + 26603)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_166315_133031 (n : Nat) (hn : 2 ≤ n) (h : n % 166315 = 133031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166315 * t + 133031 := ⟨n / 166315, by omega⟩
  exact keyI _ 1 33263 21 (1584 * t + 1267) 1584 (by omega) (by omega) (by omega)

theorem mod_166315_144686 (n : Nat) (hn : 2 ≤ n) (h : n % 166315 = 144686) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166315 * t + 144686 := ⟨n / 166315, by omega⟩
  exact keyI _ (255774 * t + 222511) 33263 (1 * t + 1) 1 255774 (by omega) (by omega) (by omega)

theorem mod_166315_163291 (n : Nat) (hn : 2 ≤ n) (h : n % 166315 = 163291) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166315 * t + 163291 := ⟨n / 166315, by omega⟩
  exact key _ (33263 * t + 33263) 3024 (11) 1 33263 ((166315 * t + 163291) * (33263 * t + 33263)) ((166315 * t + 163291) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_166870_142971 (n : Nat) (hn : 2 ≤ n) (h : n % 166870 = 142971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166870 * t + 142971 := ⟨n / 166870, by omega⟩
  exact keyI _ (789 * t + 676) 902 (1 * t + 2) 37 789 (by omega) (by omega) (by omega)

theorem mod_166870_166081 (n : Nat) (hn : 2 ≤ n) (h : n % 166870 = 166081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 166870 * t + 166081 := ⟨n / 166870, by omega⟩
  exact keyI _ (190769 * t + 189867) 902 (1 * t + 1) 37 190769 (by omega) (by omega) (by omega)

theorem mod_169830_70381 (n : Nat) (hn : 2 ≤ n) (h : n % 169830 = 70381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 169830 * t + 70381 := ⟨n / 169830, by omega⟩
  exact key _ (33966 * t + 14202) 629 (169830 * t * t + 141391 * t + 29428) 9 ((629 * t + 263) * (169830 * t + 70381)) ((169830 * t + 70381) * (3774 * t + 1578)) 54
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_170810_69341 (n : Nat) (hn : 2 ≤ n) (h : n % 170810 = 69341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170810 * t + 69341 := ⟨n / 170810, by omega⟩
  exact keyI _ (739 * t + 300) 1178 (1 * t + 2) 29 739 (by omega) (by omega) (by omega)

theorem mod_170810_108871 (n : Nat) (hn : 2 ≤ n) (h : n % 170810 = 108871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170810 * t + 108871 := ⟨n / 170810, by omega⟩
  exact keyI _ (3039 * t + 1937) 1102 (1 * t + 1) 31 3039 (by omega) (by omega) (by omega)

theorem mod_170810_167771 (n : Nat) (hn : 2 ≤ n) (h : n % 170810 = 167771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170810 * t + 167771 := ⟨n / 170810, by omega⟩
  exact keyI _ (61939 * t + 60837) 1102 (1 * t + 1) 31 61939 (by omega) (by omega) (by omega)

theorem mod_170810_170071 (n : Nat) (hn : 2 ≤ n) (h : n % 170810 = 170071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 170810 * t + 170071 := ⟨n / 170810, by omega⟩
  exact keyI _ (272279 * t + 271101) 1178 (1 * t + 1) 29 272279 (by omega) (by omega) (by omega)

theorem mod_171585_26371 (n : Nat) (hn : 2 ≤ n) (h : n % 171585 = 26371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 171585 * t + 26371 := ⟨n / 171585, by omega⟩
  exact keyI _ (989 * t + 152) 837 (1 * t + 1) 41 989 (by omega) (by omega) (by omega)

theorem mod_171585_30781 (n : Nat) (hn : 2 ≤ n) (h : n % 171585 = 30781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 171585 * t + 30781 := ⟨n / 171585, by omega⟩
  exact keyI _ (1349 * t + 242) 1107 (1 * t + 1) 31 1349 (by omega) (by omega) (by omega)

theorem mod_171585_170236 (n : Nat) (hn : 2 ≤ n) (h : n % 171585 = 170236) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 171585 * t + 170236 := ⟨n / 171585, by omega⟩
  exact keyI _ (140804 * t + 139697) 1107 (1 * t + 1) 31 140804 (by omega) (by omega) (by omega)

theorem mod_172050_38881 (n : Nat) (hn : 2 ≤ n) (h : n % 172050 = 38881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 172050 * t + 38881 := ⟨n / 172050, by omega⟩
  exact key _ (34410 * t + 8235) 2294 (172050 * t * t + 80056 * t + 9305) 1 ((2294 * t + 549) * (172050 * t + 38881)) ((172050 * t + 38881) * (34410 * t + 8235)) 15
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_174840_139081 (n : Nat) (hn : 2 ≤ n) (h : n % 174840 = 139081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 174840 * t + 139081 := ⟨n / 174840, by omega⟩
  exact key _ (34968 * t + 27965) 744 (235 * t + 187) 47 (1 * (174840 * t + 139081)) ((174840 * t + 139081) * (744 * t + 595)) (34968 * t + 27965)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_175780_174761 (n : Nat) (hn : 2 ≤ n) (h : n % 175780 = 174761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 175780 * t + 174761 := ⟨n / 175780, by omega⟩
  exact key _ (35156 * t + 35112) 799 (1 * t + 1) 1 (799 * t + 798) ((175780 * t + 174761) * (35156 * t + 35112)) (44 * (175780 * t + 174761))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_177320_176021 (n : Nat) (hn : 2 ≤ n) (h : n % 177320 = 176021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 177320 * t + 176021 := ⟨n / 177320, by omega⟩
  exact key _ (35464 * t + 35433) 1144 (1 * t + 1) 1 (1144 * t + 1143) ((177320 * t + 176021) * (35464 * t + 35433)) (31 * (177320 * t + 176021))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_177940_24081 (n : Nat) (hn : 2 ≤ n) (h : n % 177940 = 24081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 177940 * t + 24081 := ⟨n / 177940, by omega⟩
  exact keyI _ (20579 * t + 2785) 17794 (1 * t + 1) 2 20579 (by omega) (by omega) (by omega)

theorem mod_177940_157361 (n : Nat) (hn : 2 ≤ n) (h : n % 177940 = 157361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 177940 * t + 157361 := ⟨n / 177940, by omega⟩
  exact keyI _ (153859 * t + 136065) 17794 (1 * t + 1) 2 153859 (by omega) (by omega) (by omega)

theorem mod_179740_71261 (n : Nat) (hn : 2 ≤ n) (h : n % 179740 = 71261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 179740 * t + 71261 := ⟨n / 179740, by omega⟩
  exact keyI _ (1019 * t + 404) 1634 (1 * t + 2) 22 1019 (by omega) (by omega) (by omega)

theorem mod_179740_178721 (n : Nat) (hn : 2 ≤ n) (h : n % 179740 = 178721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 179740 * t + 178721 := ⟨n / 179740, by omega⟩
  exact keyI _ (288219 * t + 286585) 1634 (1 * t + 1) 22 288219 (by omega) (by omega) (by omega)

theorem mod_179800_174901 (n : Nat) (hn : 2 ≤ n) (h : n % 179800 = 174901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 179800 * t + 174901 := ⟨n / 179800, by omega⟩
  exact key _ (35960 * t + 35160) 899 (1 * t + 1) 20 (899 * t + 879) ((179800 * t + 174901) * (1798 * t + 1758)) (40 * (179800 * t + 174901))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_180600_7981 (n : Nat) (hn : 2 ≤ n) (h : n % 180600 = 7981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 180600 * t + 7981 := ⟨n / 180600, by omega⟩
  exact keyI _ (3779 * t + 167) 3612 (1 * t + 1) 10 3779 (by omega) (by omega) (by omega)

theorem mod_180600_176821 (n : Nat) (hn : 2 ≤ n) (h : n % 180600 = 176821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 180600 * t + 176821 := ⟨n / 180600, by omega⟩
  exact keyI _ (172619 * t + 169007) 3612 (1 * t + 1) 10 172619 (by omega) (by omega) (by omega)

theorem mod_180950_58521 (n : Nat) (hn : 2 ≤ n) (h : n % 180950 = 58521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 180950 * t + 58521 := ⟨n / 180950, by omega⟩
  exact key _ (36190 * t + 11770) 329 (180950 * t * t + 117371 * t + 19033) 110 ((329 * t + 107) * (180950 * t + 58521)) ((180950 * t + 58521) * (329 * t + 107)) 110
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_181279_49421 (n : Nat) (hn : 2 ≤ n) (h : n % 181279 = 49421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 181279 * t + 49421 := ⟨n / 181279, by omega⟩
  exact keyII _ (11 * t + 3) 206 11 16 (1 * t + 19) (by omega) (by omega) (by omega)

theorem mod_181279_171599 (n : Nat) (hn : 2 ≤ n) (h : n % 181279 = 171599) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 181279 * t + 171599 := ⟨n / 181279, by omega⟩
  exact keyII _ (206 * t + 195) 11 206 16 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_183309_182512 (n : Nat) (hn : 2 ≤ n) (h : n % 183309 = 182512) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 183309 * t + 182512 := ⟨n / 183309, by omega⟩
  exact keyII _ (1 * t + 1) 797 1 46 (1 * t + 798) (by omega) (by omega) (by omega)

theorem mod_183309_183079 (n : Nat) (hn : 2 ≤ n) (h : n % 183309 = 183079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 183309 * t + 183079 := ⟨n / 183309, by omega⟩
  exact keyII _ (797 * t + 796) 1 797 46 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_185115_16276 (n : Nat) (hn : 2 ≤ n) (h : n % 185115 = 16276) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 185115 * t + 16276 := ⟨n / 185115, by omega⟩
  exact keyI _ 41 903 1 (944 * t + 83) 944 (by omega) (by omega) (by omega)

theorem mod_190650_190051 (n : Nat) (hn : 2 ≤ n) (h : n % 190650 = 190051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190650 * t + 190051 := ⟨n / 190650, by omega⟩
  exact keyI _ (26099 * t + 26017) 82 (1 * t + 1) 465 26099 (by omega) (by omega) (by omega)

theorem mod_190920_32401 (n : Nat) (hn : 2 ≤ n) (h : n % 190920 = 32401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 190920 * t + 32401 := ⟨n / 190920, by omega⟩
  exact key _ (38184 * t + 6549) 344 (20535 * t + 3485) 3 (37 * (190920 * t + 32401)) ((190920 * t + 32401) * (12728 * t + 2183)) (1032 * t + 177)
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
