import FiveOverN.Key

namespace FiveOverN

theorem mod_1704690_1703521 (n : Nat) (hn : 2 ≤ n) (h : n % 1704690 = 1703521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1704690 * t + 1703521 := ⟨n / 1704690, by omega⟩
  exact key _ (340938 * t + 340938) 1169 (1) 558 611 ((1704690 * t + 1703521) * (611 * t + 611)) ((1704690 * t + 1703521) * (558 * t + 558))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1715850_1713151 (n : Nat) (hn : 2 ≤ n) (h : n % 1715850 = 1713151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1715850 * t + 1713151 := ⟨n / 1715850, by omega⟩
  exact key _ (343170 * t + 342965) 1674 (1 * t + 1) 1 (1674 * t + 1673) ((1715850 * t + 1713151) * (343170 * t + 342965)) (205 * (1715850 * t + 1713151))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1721610_1166131 (n : Nat) (hn : 2 ≤ n) (h : n % 1721610 = 1166131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1721610 * t + 1166131 := ⟨n / 1721610, by omega⟩
  exact key _ (344322 * t + 233433) 1034 (1 * t + 1) 333 (1034 * t + 701) ((1721610 * t + 1166131) * (1034 * t + 701)) (333 * (1721610 * t + 1166131))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1724195_187661 (n : Nat) (hn : 2 ≤ n) (h : n % 1724195 = 187661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1724195 * t + 187661 := ⟨n / 1724195, by omega⟩
  exact key _ (344839 * t + 43802) 31349 (1724195 * t * t + 406671 * t + 23837) 11 ((31349 * t + 3982) * (1724195 * t + 187661)) ((1724195 * t + 187661) * (31349 * t + 3982)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1726235_327286 (n : Nat) (hn : 2 ≤ n) (h : n % 1726235 = 327286) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1726235 * t + 327286 := ⟨n / 1726235, by omega⟩
  exact keyI _ (11514 * t + 2183) 9331 (1 * t + 1) 37 11514 (by omega) (by omega) (by omega)

theorem mod_1739565_1739161 (n : Nat) (hn : 2 ≤ n) (h : n % 1739565 = 1739161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1739565 * t + 1739161 := ⟨n / 1739565, by omega⟩
  exact keyI _ (48324599 * t + 48313376) 11223 (1 * t + 1) 31 48324599 (by omega) (by omega) (by omega)

theorem mod_1747830_1176841 (n : Nat) (hn : 2 ≤ n) (h : n % 1747830 = 1176841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1747830 * t + 1176841 := ⟨n / 1747830, by omega⟩
  exact key _ (349566 * t + 235770) 2009 (1747830 * t * t + 2355691 * t + 793738) 87 ((2009 * t + 1355) * (1747830 * t + 1176841)) ((1747830 * t + 1176841) * (4018 * t + 2710)) 174
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1752135_1748671 (n : Nat) (hn : 2 ≤ n) (h : n % 1752135 = 1748671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1752135 * t + 1748671 := ⟨n / 1752135, by omega⟩
  exact key _ (350427 * t + 350304) 2849 (1 * t + 1) 1 (2849 * t + 2848) ((1752135 * t + 1748671) * (350427 * t + 350304)) (123 * (1752135 * t + 1748671))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1754910_968491 (n : Nat) (hn : 2 ≤ n) (h : n % 1754910 = 968491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1754910 * t + 968491 := ⟨n / 1754910, by omega⟩
  exact key _ (350982 * t + 194157) 2294 (1754910 * t * t + 1939276 * t + 535752) 9 ((2294 * t + 1269) * (1754910 * t + 968491)) ((1754910 * t + 968491) * (38998 * t + 21573)) 153
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1754910_1347931 (n : Nat) (hn : 2 ≤ n) (h : n % 1754910 = 1347931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1754910 * t + 1347931 := ⟨n / 1754910, by omega⟩
  exact key _ (350982 * t + 270045) 2294 (1754910 * t * t + 2698156 * t + 1037096) 9 ((2294 * t + 1765) * (1754910 * t + 1347931)) ((1754910 * t + 1347931) * (38998 * t + 30005)) 153
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1762040_481041 (n : Nat) (hn : 2 ≤ n) (h : n % 1762040 = 481041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1762040 * t + 481041 := ⟨n / 1762040, by omega⟩
  exact key _ (352408 * t + 96512) 1519 (1762040 * t * t + 963601 * t + 131740) 4 ((1519 * t + 416) * (1762040 * t + 481041)) ((1762040 * t + 481041) * (88102 * t + 24128)) 232
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1766380_1763721 (n : Nat) (hn : 2 ≤ n) (h : n % 1766380 = 1763721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1766380 * t + 1763721 := ⟨n / 1766380, by omega⟩
  exact key _ (353276 * t + 353017) 1364 (1 * t + 1) 1 (1364 * t + 1363) ((1766380 * t + 1763721) * (353276 * t + 353017)) (259 * (1766380 * t + 1763721))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1780020_882181 (n : Nat) (hn : 2 ≤ n) (h : n % 1780020 = 882181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1780020 * t + 882181 := ⟨n / 1780020, by omega⟩
  exact key _ (356004 * t + 176616) 899 (1780020 * t * t + 1765261 * t + 437656) 18 ((899 * t + 446) * (1780020 * t + 882181)) ((1780020 * t + 882181) * (19778 * t + 9812)) 396
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1780020_1707841 (n : Nat) (hn : 2 ≤ n) (h : n % 1780020 = 1707841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1780020 * t + 1707841 := ⟨n / 1780020, by omega⟩
  exact key _ (356004 * t + 341748) 899 (1 * t + 1) 36 (899 * t + 863) ((1780020 * t + 1707841) * (9889 * t + 9493)) (396 * (1780020 * t + 1707841))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1780020_1743481 (n : Nat) (hn : 2 ≤ n) (h : n % 1780020 = 1743481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1780020 * t + 1743481 := ⟨n / 1780020, by omega⟩
  exact key _ (356004 * t + 348876) 899 (1 * t + 1) 18 (899 * t + 881) ((1780020 * t + 1743481) * (19778 * t + 19382)) (396 * (1780020 * t + 1743481))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1780020_1760221 (n : Nat) (hn : 2 ≤ n) (h : n % 1780020 = 1760221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1780020 * t + 1760221 := ⟨n / 1780020, by omega⟩
  exact key _ (356004 * t + 352253) 1044 (1 * t + 1) 11 (1044 * t + 1033) ((1780020 * t + 1760221) * (32364 * t + 32023)) (341 * (1780020 * t + 1760221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1799490_275311 (n : Nat) (hn : 2 ≤ n) (h : n % 1799490 = 275311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1799490 * t + 275311 := ⟨n / 1799490, by omega⟩
  exact key _ (359898 * t + 55104) 209 (1799490 * t * t + 550831 * t + 42157) 861 ((209 * t + 32) * (1799490 * t + 275311)) ((1799490 * t + 275311) * (418 * t + 64)) 1722
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1799490_1093261 (n : Nat) (hn : 2 ≤ n) (h : n % 1799490 = 1093261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1799490 * t + 1093261 := ⟨n / 1799490, by omega⟩
  exact key _ (359898 * t + 218694) 209 (1 * t + 1) 82 (209 * t + 127) ((1799490 * t + 1093261) * (4389 * t + 2667)) (1722 * (1799490 * t + 1093261))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1799490_1437661 (n : Nat) (hn : 2 ≤ n) (h : n % 1799490 = 1437661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1799490 * t + 1437661 := ⟨n / 1799490, by omega⟩
  exact key _ (359898 * t + 287574) 209 (8610 * t + 6887) 1722 (1 * (1799490 * t + 1437661)) ((1799490 * t + 1437661) * (209 * t + 167)) (359898 * t + 287574)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1830650_1808921 (n : Nat) (hn : 2 ≤ n) (h : n % 1830650 = 1808921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1830650 * t + 1808921 := ⟨n / 1830650, by omega⟩
  exact keyI _ (150469 * t + 148683) 1786 (1 * t + 1) 205 150469 (by omega) (by omega) (by omega)

theorem mod_1844139_1836121 (n : Nat) (hn : 2 ≤ n) (h : n % 1844139 = 1836121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1844139 * t + 1836121 := ⟨n / 1844139, by omega⟩
  exact keyII _ (1 * t + 1) 8018 1 46 (1 * t + 8019) (by omega) (by omega) (by omega)

theorem mod_1844139_1843909 (n : Nat) (hn : 2 ≤ n) (h : n % 1844139 = 1843909) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1844139 * t + 1843909 := ⟨n / 1844139, by omega⟩
  exact keyII _ (8018 * t + 8017) 1 8018 46 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1853774_494339 (n : Nat) (hn : 2 ≤ n) (h : n % 1853774 = 494339) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1853774 * t + 494339 := ⟨n / 1853774, by omega⟩
  exact keyII _ (15 * t + 4) 11 15 2247 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1853774_1179673 (n : Nat) (hn : 2 ≤ n) (h : n % 1853774 = 1179673) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1853774 * t + 1179673 := ⟨n / 1853774, by omega⟩
  exact keyII _ (11 * t + 7) 15 11 2247 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_1904760_1521001 (n : Nat) (hn : 2 ≤ n) (h : n % 1904760 = 1521001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1904760 * t + 1521001 := ⟨n / 1904760, by omega⟩
  exact key _ (380952 * t + 304733) 2664 (715 * t + 571) 143 (1 * (1904760 * t + 1521001)) ((1904760 * t + 1521001) * (2664 * t + 2131)) (380952 * t + 304733)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1914290_296241 (n : Nat) (hn : 2 ≤ n) (h : n % 1914290 = 296241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1914290 * t + 296241 := ⟨n / 1914290, by omega⟩
  exact key _ (382858 * t + 59363) 574 (1914290 * t * t + 593056 * t + 45934) 667 ((574 * t + 89) * (1914290 * t + 296241)) ((1914290 * t + 296241) * (574 * t + 89)) 667
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1914290_1603561 (n : Nat) (hn : 2 ≤ n) (h : n % 1914290 = 1603561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1914290 * t + 1603561 := ⟨n / 1914290, by omega⟩
  exact key _ (382858 * t + 320827) 574 (1 * t + 2) 667 (574 * t + 481) ((1914290 * t + 1603561) * (574 * t + 481)) (667 * (1914290 * t + 1603561))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1914290_1837011 (n : Nat) (hn : 2 ≤ n) (h : n % 1914290 = 1837011) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1914290 * t + 1837011 := ⟨n / 1914290, by omega⟩
  exact key _ (382858 * t + 367517) 574 (1 * t + 1) 23 (574 * t + 551) ((1914290 * t + 1837011) * (16646 * t + 15979)) (667 * (1914290 * t + 1837011))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1921595_1800046 (n : Nat) (hn : 2 ≤ n) (h : n % 1921595 = 1800046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1921595 * t + 1800046 := ⟨n / 1921595, by omega⟩
  exact keyI _ (9944 * t + 9315) 629 (1 * t + 1) 611 9944 (by omega) (by omega) (by omega)

theorem mod_1956930_1499131 (n : Nat) (hn : 2 ≤ n) (h : n % 1956930 = 1499131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1956930 * t + 1499131 := ⟨n / 1956930, by omega⟩
  exact key _ (391386 * t + 300884) 5289 (1956930 * t * t + 3003551 * t + 1152480) 74 ((5289 * t + 4066) * (1956930 * t + 1499131)) ((1956930 * t + 1499131) * (5289 * t + 4066)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1979685_1962721 (n : Nat) (hn : 2 ≤ n) (h : n % 1979685 = 1962721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1979685 * t + 1962721 := ⟨n / 1979685, by omega⟩
  exact keyI _ (14354 * t + 14231) 123 (1 * t + 1) 3219 14354 (by omega) (by omega) (by omega)

theorem mod_1979685_1965331 (n : Nat) (hn : 2 ≤ n) (h : n % 1979685 = 1965331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1979685 * t + 1965331 := ⟨n / 1979685, by omega⟩
  exact keyI _ (16964 * t + 16841) 123 (1 * t + 1) 3219 16964 (by omega) (by omega) (by omega)

theorem mod_2000790_102151 (n : Nat) (hn : 2 ≤ n) (h : n % 2000790 = 102151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2000790 * t + 102151 := ⟨n / 2000790, by omega⟩
  exact key _ (400158 * t + 24068) 18189 (2000790 * t * t + 222491 * t + 6144) 22 ((18189 * t + 1094) * (2000790 * t + 102151)) ((2000790 * t + 102151) * (18189 * t + 1094)) 22
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2001650_1940401 (n : Nat) (hn : 2 ≤ n) (h : n % 2001650 = 1940401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2001650 * t + 1940401 := ⟨n / 2001650, by omega⟩
  exact keyI _ (6541499 * t + 6341334) 200165 (1 * t + 1) 2 6541499 (by omega) (by omega) (by omega)

theorem mod_2018940_1260841 (n : Nat) (hn : 2 ≤ n) (h : n % 2018940 = 1260841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2018940 * t + 1260841 := ⟨n / 2018940, by omega⟩
  exact key _ (403788 * t + 252780) 3059 (87120 * t + 54407) 1 (132 * (2018940 * t + 1260841)) ((2018940 * t + 1260841) * (403788 * t + 252780)) (3059 * t + 1915)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2018940_1611961 (n : Nat) (hn : 2 ≤ n) (h : n % 2018940 = 1611961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2018940 * t + 1611961 := ⟨n / 2018940, by omega⟩
  exact key _ (403788 * t + 323004) 3059 (660 * t + 527) 132 (1 * (2018940 * t + 1611961)) ((2018940 * t + 1611961) * (3059 * t + 2447)) (403788 * t + 323004)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2023350_872971 (n : Nat) (hn : 2 ≤ n) (h : n % 2023350 = 872971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2023350 * t + 872971 := ⟨n / 2023350, by omega⟩
  exact key _ (404670 * t + 174660) 329 (2521500 * t + 1087897) 3 (410 * (2023350 * t + 872971)) ((2023350 * t + 872971) * (134890 * t + 58220)) (987 * t + 426)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2023350_1303471 (n : Nat) (hn : 2 ≤ n) (h : n % 2023350 = 1303471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2023350 * t + 1303471 := ⟨n / 2023350, by omega⟩
  exact key _ (404670 * t + 260760) 329 (18450 * t + 11887) 410 (3 * (2023350 * t + 1303471)) ((2023350 * t + 1303471) * (987 * t + 636)) (134890 * t + 86920)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2025400_524421 (n : Nat) (hn : 2 ≤ n) (h : n % 2025400 = 524421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2025400 * t + 524421 := ⟨n / 2025400, by omega⟩
  exact key _ (405080 * t + 105040) 779 (2025400 * t * t + 1049621 * t + 135986) 52 ((779 * t + 202) * (2025400 * t + 524421)) ((2025400 * t + 524421) * (7790 * t + 2020)) 520
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2025400_1348621 (n : Nat) (hn : 2 ≤ n) (h : n % 2025400 = 1348621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2025400 * t + 1348621 := ⟨n / 2025400, by omega⟩
  exact key _ (405080 * t + 269880) 779 (1 * t + 1) 260 (779 * t + 519) ((2025400 * t + 1348621) * (1558 * t + 1038)) (520 * (2025400 * t + 1348621))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2032030_1111111 (n : Nat) (hn : 2 ≤ n) (h : n % 2032030 = 1111111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2032030 * t + 1111111 := ⟨n / 2032030, by omega⟩
  exact key _ (406406 * t + 223881) 8294 (2032030 * t * t + 2230516 * t + 612089) 7 ((8294 * t + 4569) * (2032030 * t + 1111111)) ((2032030 * t + 1111111) * (58058 * t + 31983)) 49
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2045080_955181 (n : Nat) (hn : 2 ≤ n) (h : n % 2045080 = 955181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2045080 * t + 955181 := ⟨n / 2045080, by omega⟩
  exact keyI _ 29 14104 7 (2019 * t + 943) 2019 (by omega) (by omega) (by omega)

theorem mod_2045080_1443941 (n : Nat) (hn : 2 ≤ n) (h : n % 2045080 = 1443941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2045080 * t + 1443941 := ⟨n / 2045080, by omega⟩
  exact keyI _ (11179 * t + 7893) 204508 (1 * t + 19) 2 11179 (by omega) (by omega) (by omega)

theorem mod_2046310_1935221 (n : Nat) (hn : 2 ≤ n) (h : n % 2046310 = 1935221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2046310 * t + 1935221 := ⟨n / 2046310, by omega⟩
  exact key _ (409262 * t + 387159) 574 (1 * t + 1) 31 (574 * t + 543) ((2046310 * t + 1935221) * (13202 * t + 12489)) (713 * (2046310 * t + 1935221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2047395_2042041 (n : Nat) (hn : 2 ≤ n) (h : n % 2047395 = 2042041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2047395 * t + 2042041 := ⟨n / 2047395, by omega⟩
  exact key _ (409479 * t + 409146) 3689 (1 * t + 1) 3 (3689 * t + 3686) ((2047395 * t + 2042041) * (136493 * t + 136382)) (111 * (2047395 * t + 2042041))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2052820_170521 (n : Nat) (hn : 2 ≤ n) (h : n % 2052820 = 170521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2052820 * t + 170521 := ⟨n / 2052820, by omega⟩
  exact key _ (410564 * t + 41569) 37324 (2052820 * t * t + 378366 * t + 17265) 1 ((37324 * t + 3779) * (2052820 * t + 170521)) ((2052820 * t + 170521) * (410564 * t + 41569)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2052820_501621 (n : Nat) (hn : 2 ≤ n) (h : n % 2052820 = 501621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2052820 * t + 501621 := ⟨n / 2052820, by omega⟩
  exact key _ (410564 * t + 107789) 37324 (2052820 * t * t + 1040566 * t + 131695) 1 ((37324 * t + 9799) * (2052820 * t + 501621)) ((2052820 * t + 501621) * (410564 * t + 107789)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2076225_1268926 (n : Nat) (hn : 2 ≤ n) (h : n % 2076225 = 1268926) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2076225 * t + 1268926 := ⟨n / 2076225, by omega⟩
  exact keyI _ (7574 * t + 4629) 2945 (1 * t + 1) 141 7574 (by omega) (by omega) (by omega)

theorem mod_2076225_2068651 (n : Nat) (hn : 2 ≤ n) (h : n % 2076225 = 2068651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2076225 * t + 2068651 := ⟨n / 2076225, by omega⟩
  exact keyI _ (807299 * t + 804354) 2945 (1 * t + 1) 141 807299 (by omega) (by omega) (by omega)

theorem mod_2082780_2055061 (n : Nat) (hn : 2 ≤ n) (h : n % 2082780 = 2055061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2082780 * t + 2055061 := ⟨n / 2082780, by omega⟩
  exact key _ (416556 * t + 411453) 2204 (1 * t + 1) 27 (2204 * t + 2177) ((2082780 * t + 2055061) * (15428 * t + 15239)) (189 * (2082780 * t + 2055061))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2087540_40041 (n : Nat) (hn : 2 ≤ n) (h : n % 2087540 = 40041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2087540 * t + 40041 := ⟨n / 2087540, by omega⟩
  exact key _ (417508 * t + 8060) 259 (2087540 * t * t + 80341 * t + 773) 2 ((259 * t + 5) * (2087540 * t + 40041)) ((2087540 * t + 40041) * (208754 * t + 4030)) 1612
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2087540_1619801 (n : Nat) (hn : 2 ≤ n) (h : n % 2087540 = 1619801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2087540 * t + 1619801 := ⟨n / 2087540, by omega⟩
  exact key _ (417508 * t + 324012) 259 (1 * t + 7) 1612 (259 * t + 201) ((2087540 * t + 1619801) * (259 * t + 201)) (1612 * (2087540 * t + 1619801))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2090795_1214676 (n : Nat) (hn : 2 ≤ n) (h : n % 2090795 = 1214676) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2090795 * t + 1214676 := ⟨n / 2090795, by omega⟩
  exact key _ (418159 * t + 244975) 10199 (8405 * t + 4883) 1 (41 * (2090795 * t + 1214676)) ((2090795 * t + 1214676) * (418159 * t + 244975)) (10199 * t + 5975)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2090795_1662396 (n : Nat) (hn : 2 ≤ n) (h : n % 2090795 = 1662396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2090795 * t + 1662396 := ⟨n / 2090795, by omega⟩
  exact key _ (418159 * t + 334519) 10199 (205 * t + 163) 41 (1 * (2090795 * t + 1662396)) ((2090795 * t + 1662396) * (10199 * t + 8159)) (418159 * t + 334519)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2116215_779086 (n : Nat) (hn : 2 ≤ n) (h : n % 2116215 = 779086) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2116215 * t + 779086 := ⟨n / 2116215, by omega⟩
  exact keyI _ (584 * t + 215) 369 (1 * t + 1) 1147 584 (by omega) (by omega) (by omega)

theorem mod_2116215_1112221 (n : Nat) (hn : 2 ≤ n) (h : n % 2116215 = 1112221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2116215 * t + 1112221 := ⟨n / 2116215, by omega⟩
  exact key _ (423243 * t + 222518) 369 (2116215 * t * t + 2224811 * t + 584745) 31 ((369 * t + 194) * (2116215 * t + 1112221)) ((2116215 * t + 1112221) * (13653 * t + 7178)) 1147
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2116215_2115631 (n : Nat) (hn : 2 ≤ n) (h : n % 2116215 = 2115631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2116215 * t + 2115631 := ⟨n / 2116215, by omega⟩
  exact keyI _ (1337129 * t + 1336760) 369 (1 * t + 1) 1147 1337129 (by omega) (by omega) (by omega)

theorem mod_2130275_777526 (n : Nat) (hn : 2 ≤ n) (h : n % 2130275 = 777526) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2130275 * t + 777526 := ⟨n / 2130275, by omega⟩
  exact keyI _ (874 * t + 319) 2303 (1 * t + 3) 185 874 (by omega) (by omega) (by omega)

theorem mod_2130275_2129401 (n : Nat) (hn : 2 ≤ n) (h : n % 2130275 = 2129401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2130275 * t + 2129401 := ⟨n / 2130275, by omega⟩
  exact keyI _ (5613299 * t + 5610996) 2303 (1 * t + 1) 185 5613299 (by omega) (by omega) (by omega)

theorem mod_2138970_1700701 (n : Nat) (hn : 2 ≤ n) (h : n % 2138970 = 1700701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2138970 * t + 1700701 := ⟨n / 2138970, by omega⟩
  exact key _ (427794 * t + 342227) 10434 (205 * t + 163) 41 (1 * (2138970 * t + 1700701)) ((2138970 * t + 1700701) * (10434 * t + 8347)) (427794 * t + 342227)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2138970_2120131 (n : Nat) (hn : 2 ≤ n) (h : n % 2138970 = 2120131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2138970 * t + 2120131 := ⟨n / 2138970, by omega⟩
  exact key _ (427794 * t + 426113) 10434 (1 * t + 1) 41 (10434 * t + 10393) ((2138970 * t + 2120131) * (10434 * t + 10393)) (41 * (2138970 * t + 2120131))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2140635_2136751 (n : Nat) (hn : 2 ≤ n) (h : n % 2140635 = 2136751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2140635 * t + 2136751 := ⟨n / 2140635, by omega⟩
  exact key _ (428127 * t + 427994) 3219 (1 * t + 1) 1 (3219 * t + 3218) ((2140635 * t + 2136751) * (428127 * t + 427994)) (133 * (2140635 * t + 2136751))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2144890_956081 (n : Nat) (hn : 2 ≤ n) (h : n % 2144890 = 956081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2144890 * t + 956081 := ⟨n / 2144890, by omega⟩
  exact key _ (428978 * t + 191675) 2294 (2144890 * t * t + 1914456 * t + 427194) 11 ((2294 * t + 1025) * (2144890 * t + 956081)) ((2144890 * t + 956081) * (38998 * t + 17425)) 187
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2144890_1647981 (n : Nat) (hn : 2 ≤ n) (h : n % 2144890 = 1647981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2144890 * t + 1647981 := ⟨n / 2144890, by omega⟩
  exact key _ (428978 * t + 330055) 2294 (2144890 * t * t + 3298256 * t + 1267954) 11 ((2294 * t + 1765) * (2144890 * t + 1647981)) ((2144890 * t + 1647981) * (38998 * t + 30005)) 187
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2144890_2125171 (n : Nat) (hn : 2 ≤ n) (h : n % 2144890 = 2125171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2144890 * t + 2125171 := ⟨n / 2144890, by omega⟩
  exact key _ (428978 * t + 428934) 19499 (1 * t + 1) 2 (19499 * t + 19497) ((2144890 * t + 2125171) * (214489 * t + 214467)) (22 * (2144890 * t + 2125171))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2144890_2132311 (n : Nat) (hn : 2 ≤ n) (h : n % 2144890 = 2132311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2144890 * t + 2132311 := ⟨n / 2144890, by omega⟩
  exact key _ (428978 * t + 426921) 2294 (1 * t + 1) 11 (2294 * t + 2283) ((2144890 * t + 2132311) * (38998 * t + 38811)) (187 * (2144890 * t + 2132311))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2169310_2060761 (n : Nat) (hn : 2 ≤ n) (h : n % 2169310 = 2060761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2169310 * t + 2060761 := ⟨n / 2169310, by omega⟩
  exact keyI _ 2 216931 167 (1299 * t + 1234) 1299 (by omega) (by omega) (by omega)

theorem mod_2169310_2168011 (n : Nat) (hn : 2 ≤ n) (h : n % 2169310 = 2168011) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2169310 * t + 2168011 := ⟨n / 2169310, by omega⟩
  exact key _ (433862 * t + 433862) 1299 (167) 2 216931 ((2169310 * t + 2168011) * (216931 * t + 216931)) ((2169310 * t + 2168011) * (2 * t + 2))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2173410_1154071 (n : Nat) (hn : 2 ≤ n) (h : n % 2173410 = 1154071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2173410 * t + 1154071 := ⟨n / 2173410, by omega⟩
  exact key _ (434682 * t + 230888) 369 (365180 * t + 193909) 19 (62 * (2173410 * t + 1154071)) ((2173410 * t + 1154071) * (22878 * t + 12152)) (7011 * t + 3724)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2173410_1684171 (n : Nat) (hn : 2 ≤ n) (h : n % 2173410 = 1684171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2173410 * t + 1684171 := ⟨n / 2173410, by omega⟩
  exact key _ (434682 * t + 336908) 369 (111910 * t + 86719) 62 (19 * (2173410 * t + 1684171)) ((2173410 * t + 1684171) * (7011 * t + 5434)) (22878 * t + 17732)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2173410_1949221 (n : Nat) (hn : 2 ≤ n) (h : n % 2173410 = 1949221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2173410 * t + 1949221 := ⟨n / 2173410, by omega⟩
  exact key _ (434682 * t + 389918) 369 (1 * t + 1) 38 (369 * t + 331) ((2173410 * t + 1949221) * (11439 * t + 10261)) (1178 * (2173410 * t + 1949221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2177305_1034671 (n : Nat) (hn : 2 ≤ n) (h : n % 2177305 = 1034671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2177305 * t + 1034671 := ⟨n / 2177305, by omega⟩
  exact keyI _ (63829 * t + 30332) 33497 (1 * t + 1) 13 63829 (by omega) (by omega) (by omega)

theorem mod_2196780_605521 (n : Nat) (hn : 2 ≤ n) (h : n % 2196780 = 605521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2196780 * t + 605521 := ⟨n / 2196780, by omega⟩
  exact key _ (439356 * t + 121260) 779 (1 * t + 1) 564 (779 * t + 215) ((2196780 * t + 605521) * (779 * t + 215)) (564 * (2196780 * t + 605521))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2196780_1034161 (n : Nat) (hn : 2 ≤ n) (h : n % 2196780 = 1034161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2196780 * t + 1034161 := ⟨n / 2196780, by omega⟩
  exact key _ (439356 * t + 206988) 779 (2196780 * t * t + 2069101 * t + 487211) 282 ((779 * t + 367) * (2196780 * t + 1034161)) ((2196780 * t + 1034161) * (1558 * t + 734)) 564
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2201245_1211336 (n : Nat) (hn : 2 ≤ n) (h : n % 2201245 = 1211336) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2201245 * t + 1211336 := ⟨n / 2201245, by omega⟩
  exact keyI _ 29 15181 90 (169 * t + 93) 169 (by omega) (by omega) (by omega)

theorem mod_2211540_1807201 (n : Nat) (hn : 2 ≤ n) (h : n % 2211540 = 1807201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2211540 * t + 1807201 := ⟨n / 2211540, by omega⟩
  exact key _ (442308 * t + 361620) 899 (1 * t + 1) 164 (899 * t + 735) ((2211540 * t + 1807201) * (2697 * t + 2205)) (492 * (2211540 * t + 1807201))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2211540_2132581 (n : Nat) (hn : 2 ≤ n) (h : n % 2211540 = 2132581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2211540 * t + 2132581 := ⟨n / 2211540, by omega⟩
  exact keyI _ (151079 * t + 145685) 5394 (1 * t + 1) 82 151079 (by omega) (by omega) (by omega)

theorem mod_2223430_754291 (n : Nat) (hn : 2 ≤ n) (h : n % 2223430 = 754291) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2223430 * t + 754291 := ⟨n / 2223430, by omega⟩
  exact key _ (444686 * t + 151096) 1189 (2223430 * t * t + 1509771 * t + 256294) 2 ((1189 * t + 404) * (2223430 * t + 754291)) ((2223430 * t + 754291) * (222343 * t + 75548)) 374
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2223430_1872551 (n : Nat) (hn : 2 ≤ n) (h : n % 2223430 = 1872551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2223430 * t + 1872551 := ⟨n / 2223430, by omega⟩
  exact key _ (444686 * t + 374748) 1189 (1 * t + 1) 187 (1189 * t + 1002) ((2223430 * t + 1872551) * (2378 * t + 2004)) (374 * (2223430 * t + 1872551))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2229990_1981561 (n : Nat) (hn : 2 ≤ n) (h : n % 2229990 = 1981561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2229990 * t + 1981561 := ⟨n / 2229990, by omega⟩
  exact key _ (445998 * t + 396714) 2009 (1 * t + 1) 222 (2009 * t + 1787) ((2229990 * t + 1981561) * (2009 * t + 1787)) (222 * (2229990 * t + 1981561))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2229990_2144731 (n : Nat) (hn : 2 ≤ n) (h : n % 2229990 = 2144731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2229990 * t + 2144731 := ⟨n / 2229990, by omega⟩
  exact key _ (445998 * t + 429348) 2009 (2229990 * t * t + 4291471 * t + 2064664) 222 ((2009 * t + 1934) * (2229990 * t + 2144731)) ((2229990 * t + 2144731) * (2009 * t + 1934)) 222
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2253300_2240281 (n : Nat) (hn : 2 ≤ n) (h : n % 2253300 = 2240281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2253300 * t + 2240281 := ⟨n / 2253300, by omega⟩
  exact key _ (450660 * t + 448700) 3219 (1 * t + 1) 14 (3219 * t + 3205) ((2253300 * t + 2240281) * (32190 * t + 32050)) (140 * (2253300 * t + 2240281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2253300_2248681 (n : Nat) (hn : 2 ≤ n) (h : n % 2253300 = 2248681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2253300 * t + 2248681 := ⟨n / 2253300, by omega⟩
  exact key _ (450660 * t + 450380) 3219 (1 * t + 1) 2 (3219 * t + 3217) ((2253300 * t + 2248681) * (225330 * t + 225190)) (140 * (2253300 * t + 2248681))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2259290_1862771 (n : Nat) (hn : 2 ≤ n) (h : n % 2259290 = 1862771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2259290 * t + 1862771 := ⟨n / 2259290, by omega⟩
  exact key _ (451858 * t + 372761) 1034 (2259290 * t * t + 3726576 * t + 1536696) 1 ((1034 * t + 853) * (2259290 * t + 1862771)) ((2259290 * t + 1862771) * (451858 * t + 372761)) 437
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2259290_2256071 (n : Nat) (hn : 2 ≤ n) (h : n % 2259290 = 2256071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2259290 * t + 2256071 := ⟨n / 2259290, by omega⟩
  exact key _ (451858 * t + 451421) 1034 (1 * t + 1) 1 (1034 * t + 1033) ((2259290 * t + 2256071) * (451858 * t + 451421)) (437 * (2259290 * t + 2256071))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2265480_186481 (n : Nat) (hn : 2 ≤ n) (h : n % 2265480 = 186481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2265480 * t + 186481 := ⟨n / 2265480, by omega⟩
  exact key _ (453096 * t + 37352) 279 (2265480 * t * t + 373241 * t + 15373) 4 ((279 * t + 23) * (2265480 * t + 186481)) ((2265480 * t + 186481) * (113274 * t + 9338)) 1624
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2265480_1575001 (n : Nat) (hn : 2 ≤ n) (h : n % 2265480 = 1575001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2265480 * t + 1575001 := ⟨n / 2265480, by omega⟩
  exact key _ (453096 * t + 315056) 279 (2265480 * t * t + 3150281 * t + 1095162) 4 ((279 * t + 194) * (2265480 * t + 1575001)) ((2265480 * t + 1575001) * (113274 * t + 78764)) 1624
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2269395_2268991 (n : Nat) (hn : 2 ≤ n) (h : n % 2269395 = 2268991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2269395 * t + 2268991 := ⟨n / 2269395, by omega⟩
  exact keyI _ (29305529 * t + 29300312) 5217 (1 * t + 1) 87 29305529 (by omega) (by omega) (by omega)

theorem mod_2269540_620621 (n : Nat) (hn : 2 ≤ n) (h : n % 2269540 = 620621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2269540 * t + 620621 := ⟨n / 2269540, by omega⟩
  exact key _ (453908 * t + 124236) 559 (1 * t + 1) 406 (559 * t + 153) ((2269540 * t + 620621) * (1118 * t + 306)) (812 * (2269540 * t + 620621))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2279970_401311 (n : Nat) (hn : 2 ≤ n) (h : n % 2279970 = 401311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2279970 * t + 401311 := ⟨n / 2279970, by omega⟩
  exact key _ (455994 * t + 80370) 539 (2279970 * t * t + 803161 * t + 70732) 3 ((539 * t + 95) * (2279970 * t + 401311)) ((2279970 * t + 401311) * (151998 * t + 26790)) 846
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2279970_490141 (n : Nat) (hn : 2 ≤ n) (h : n % 2279970 = 490141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2279970 * t + 490141 := ⟨n / 2279970, by omega⟩
  exact key _ (455994 * t + 98136) 539 (1 * t + 1) 423 (539 * t + 116) ((2279970 * t + 490141) * (1078 * t + 232)) (846 * (2279970 * t + 490141))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2279970_1822591 (n : Nat) (hn : 2 ≤ n) (h : n % 2279970 = 1822591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2279970 * t + 1822591 := ⟨n / 2279970, by omega⟩
  exact key _ (455994 * t + 364626) 539 (4230 * t + 3383) (1 * (2279970 * t + 1822591)) 846 (455994 * t + 364626) ((2279970 * t + 1822591) * (539 * t + 431))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2287800_1262521 (n : Nat) (hn : 2 ≤ n) (h : n % 2287800 = 1262521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2287800 * t + 1262521 := ⟨n / 2287800, by omega⟩
  exact key _ (457560 * t + 252560) 279 (41000 * t + 22627) 328 (5 * (2287800 * t + 1262521)) ((2287800 * t + 1262521) * (1395 * t + 770)) (91512 * t + 50512)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2300715_495451 (n : Nat) (hn : 2 ≤ n) (h : n % 2300715 = 495451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2300715 * t + 495451 := ⟨n / 2300715, by omega⟩
  exact keyI _ 369 1247 4 (404 * t + 87) 404 (by omega) (by omega) (by omega)

theorem mod_2300715_1959391 (n : Nat) (hn : 2 ≤ n) (h : n % 2300715 = 1959391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2300715 * t + 1959391 := ⟨n / 2300715, by omega⟩
  exact keyI _ (5534 * t + 4713) 460143 (1 * t + 84) 1 5534 (by omega) (by omega) (by omega)

theorem mod_2300715_2295181 (n : Nat) (hn : 2 ≤ n) (h : n % 2300715 = 2295181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2300715 * t + 2295181 := ⟨n / 2300715, by omega⟩
  exact keyI _ (191300669 * t + 190840526) 460143 (1 * t + 1) 1 191300669 (by omega) (by omega) (by omega)

theorem mod_2311575_1145971 (n : Nat) (hn : 2 ≤ n) (h : n % 2311575 = 1145971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2311575 * t + 1145971 := ⟨n / 2311575, by omega⟩
  exact key _ (462315 * t + 229320) 629 (2311575 * t * t + 2292571 * t + 568431) 147 ((629 * t + 312) * (2311575 * t + 1145971)) ((2311575 * t + 1145971) * (3145 * t + 1560)) 735
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2311575_1708246 (n : Nat) (hn : 2 ≤ n) (h : n % 2311575 = 1708246) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2311575 * t + 1708246 := ⟨n / 2311575, by omega⟩
  exact key _ (462315 * t + 341775) 629 (2311575 * t * t + 3417121 * t + 1262853) 147 ((629 * t + 465) * (2311575 * t + 1708246)) ((2311575 * t + 1708246) * (3145 * t + 2325)) 735
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2323915_1555856 (n : Nat) (hn : 2 ≤ n) (h : n % 2323915 = 1555856) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2323915 * t + 1555856 := ⟨n / 2323915, by omega⟩
  exact keyI _ (349329 * t + 233875) 464783 (1 * t + 2) 1 349329 (by omega) (by omega) (by omega)

theorem mod_2328410_539141 (n : Nat) (hn : 2 ≤ n) (h : n % 2328410 = 539141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2328410 * t + 539141 := ⟨n / 2328410, by omega⟩
  exact key _ (465682 * t + 107880) 259 (2328410 * t * t + 1078541 * t + 124901) 899 ((259 * t + 60) * (2328410 * t + 539141)) ((2328410 * t + 539141) * (518 * t + 120)) 1798
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2328410_2049461 (n : Nat) (hn : 2 ≤ n) (h : n % 2328410 = 2049461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2328410 * t + 2049461 := ⟨n / 2328410, by omega⟩
  exact key _ (465682 * t + 409944) 259 (1 * t + 1) 31 (259 * t + 228) ((2328410 * t + 2049461) * (15022 * t + 13224)) (1798 * (2328410 * t + 2049461))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2344360_230481 (n : Nat) (hn : 2 ≤ n) (h : n % 2344360 = 230481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2344360 * t + 230481 := ⟨n / 2344360, by omega⟩
  exact keyI _ (1719 * t + 169) 4988 (1 * t + 3) 94 1719 (by omega) (by omega) (by omega)

theorem mod_2344360_2342641 (n : Nat) (hn : 2 ≤ n) (h : n % 2344360 = 2342641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2344360 * t + 2342641 := ⟨n / 2344360, by omega⟩
  exact keyI _ (6802599 * t + 6797611) 4988 (1 * t + 1) 94 6802599 (by omega) (by omega) (by omega)

theorem mod_2351350_2246081 (n : Nat) (hn : 2 ≤ n) (h : n % 2351350 = 2246081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2351350 * t + 2246081 := ⟨n / 2351350, by omega⟩
  exact keyI _ (4579 * t + 4374) 205 (1 * t + 1) 2294 4579 (by omega) (by omega) (by omega)

theorem mod_2351350_2346771 (n : Nat) (hn : 2 ≤ n) (h : n % 2351350 = 2346771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2351350 * t + 2346771 := ⟨n / 2351350, by omega⟩
  exact keyI _ (105269 * t + 105064) 205 (1 * t + 1) 2294 105269 (by omega) (by omega) (by omega)

theorem mod_2356830_1993321 (n : Nat) (hn : 2 ≤ n) (h : n % 2356830 = 1993321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2356830 * t + 1993321 := ⟨n / 2356830, by omega⟩
  exact key _ (471366 * t + 400410) 8729 (2356830 * t * t + 3995371 * t + 1693261) 54 ((8729 * t + 7415) * (2356830 * t + 1993321)) ((2356830 * t + 1993321) * (8729 * t + 7415)) 54
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2374290_1153891 (n : Nat) (hn : 2 ≤ n) (h : n % 2374290 = 1153891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2374290 * t + 1153891 := ⟨n / 2374290, by omega⟩
  exact keyI _ (36449 * t + 17714) 237429 (1 * t + 7) 2 36449 (by omega) (by omega) (by omega)

theorem mod_2374290_2366011 (n : Nat) (hn : 2 ≤ n) (h : n % 2374290 = 2366011) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2374290 * t + 2366011 := ⟨n / 2374290, by omega⟩
  exact key _ (474858 * t + 474734) 7659 (1 * t + 1) 2 (7659 * t + 7657) ((2374290 * t + 2366011) * (237429 * t + 237367)) (62 * (2374290 * t + 2366011))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2397230_2395721 (n : Nat) (hn : 2 ≤ n) (h : n % 2397230 = 2395721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2397230 * t + 2395721 := ⟨n / 2397230, by omega⟩
  exact keyI _ (58779 * t + 58742) 37 (1 * t + 1) 12958 58779 (by omega) (by omega) (by omega)

theorem mod_2404050_2371621 (n : Nat) (hn : 2 ≤ n) (h : n % 2404050 = 2371621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2404050 * t + 2371621 := ⟨n / 2404050, by omega⟩
  exact key _ (480810 * t + 480735) 32054 (1 * t + 1) 5 (32054 * t + 32049) ((2404050 * t + 2371621) * (96162 * t + 96147)) (15 * (2404050 * t + 2371621))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2422805_2218721 (n : Nat) (hn : 2 ≤ n) (h : n % 2422805 = 2218721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2422805 * t + 2218721 := ⟨n / 2422805, by omega⟩
  exact key _ (484561 * t + 444048) 1519 (2422805 * t * t + 4438961 * t + 2033219) 29 ((1519 * t + 1392) * (2422805 * t + 2218721)) ((2422805 * t + 2218721) * (16709 * t + 15312)) 319
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2422805_2375031 (n : Nat) (hn : 2 ≤ n) (h : n % 2422805 = 2375031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2422805 * t + 2375031 := ⟨n / 2422805, by omega⟩
  exact key _ (484561 * t + 475310) 1519 (1 * t + 1) 29 (1519 * t + 1490) ((2422805 * t + 2375031) * (16709 * t + 16390)) (319 * (2422805 * t + 2375031))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2427300_2245501 (n : Nat) (hn : 2 ≤ n) (h : n % 2427300 = 2245501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2427300 * t + 2245501 := ⟨n / 2427300, by omega⟩
  exact key _ (485460 * t + 449280) 899 (2427300 * t * t + 4491901 * t + 2078150) 18 ((899 * t + 832) * (2427300 * t + 2245501)) ((2427300 * t + 2245501) * (26970 * t + 24960)) 540
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2446440_2428201 (n : Nat) (hn : 2 ≤ n) (h : n % 2446440 = 2428201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2446440 * t + 2428201 := ⟨n / 2446440, by omega⟩
  exact key _ (489288 * t + 486765) 5624 (1 * t + 1) 29 (5624 * t + 5595) ((2446440 * t + 2428201) * (16872 * t + 16785)) (87 * (2446440 * t + 2428201))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2466050_2369451 (n : Nat) (hn : 2 ≤ n) (h : n % 2466050 = 2369451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2466050 * t + 2369451 := ⟨n / 2466050, by omega⟩
  exact keyI _ (170149 * t + 163484) 6665 (1 * t + 1) 74 170149 (by omega) (by omega) (by omega)

theorem mod_2468200_622301 (n : Nat) (hn : 2 ≤ n) (h : n % 2468200 = 622301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2468200 * t + 622301 := ⟨n / 2468200, by omega⟩
  exact keyI _ (16099 * t + 4059) 12040 (1 * t + 1) 41 16099 (by omega) (by omega) (by omega)

theorem mod_2468200_2452101 (n : Nat) (hn : 2 ≤ n) (h : n % 2468200 = 2452101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2468200 * t + 2452101 := ⟨n / 2468200, by omega⟩
  exact keyI _ (1845899 * t + 1833859) 12040 (1 * t + 1) 41 1845899 (by omega) (by omega) (by omega)

theorem mod_2471119_2470728 (n : Nat) (hn : 2 ≤ n) (h : n % 2471119 = 2470728) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2471119 * t + 2470728 := ⟨n / 2471119, by omega⟩
  exact keyII _ (1 * t + 1) 391 1 1264 (1 * t + 392) (by omega) (by omega) (by omega)

theorem mod_2474010_1477981 (n : Nat) (hn : 2 ≤ n) (h : n % 2474010 = 1477981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2474010 * t + 1477981 := ⟨n / 2474010, by omega⟩
  exact key _ (494802 * t + 295715) 594 (1 * t + 2) 833 (594 * t + 355) ((2474010 * t + 1477981) * (594 * t + 355)) (833 * (2474010 * t + 1477981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_2478630_2356831 (n : Nat) (hn : 2 ≤ n) (h : n % 2478630 = 2356831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 2478630 * t + 2356831 := ⟨n / 2478630, by omega⟩
  exact key _ (495726 * t + 472010) 3219 (1 * t + 1) 154 (3219 * t + 3065) ((2478630 * t + 2356831) * (3219 * t + 3065)) (154 * (2478630 * t + 2356831))
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
