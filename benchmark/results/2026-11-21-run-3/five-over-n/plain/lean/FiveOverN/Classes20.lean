import FiveOverN.Key

namespace FiveOverN

theorem mod_14324170_5952381 (n : Nat) (hn : 2 ≤ n) (h : n % 14324170 = 5952381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14324170 * t + 5952381 := ⟨n / 14324170, by omega⟩
  exact key _ (2864834 * t + 1190927) 2254 (14324170 * t * t + 11907016 * t + 2474437) 1 ((2254 * t + 937) * (14324170 * t + 5952381)) ((14324170 * t + 5952381) * (2864834 * t + 1190927)) 1271
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14375010_7640491 (n : Nat) (hn : 2 ≤ n) (h : n % 14375010 = 7640491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14375010 * t + 7640491 := ⟨n / 14375010, by omega⟩
  exact key _ (2875002 * t + 1529177) 5394 (14375010 * t * t + 15286376 * t + 4063880) 41 ((5394 * t + 2869) * (14375010 * t + 7640491)) ((14375010 * t + 7640491) * (70122 * t + 37297)) 533
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14375010_11494081 (n : Nat) (hn : 2 ≤ n) (h : n % 14375010 = 11494081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14375010 * t + 11494081 := ⟨n / 14375010, by omega⟩
  exact key _ (2875002 * t + 2299895) 5394 (2665 * t + 2131) 533 (1 * (14375010 * t + 11494081)) ((14375010 * t + 11494081) * (5394 * t + 4315)) (2875002 * t + 2299895)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14375010_11877841 (n : Nat) (hn : 2 ≤ n) (h : n % 14375010 = 11877841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14375010 * t + 11877841 := ⟨n / 14375010, by omega⟩
  exact key _ (2875002 * t + 2376647) 5394 (1420445 * t + 1173691) 1 (533 * (14375010 * t + 11877841)) ((14375010 * t + 11877841) * (2875002 * t + 2376647)) (5394 * t + 4459)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14383380_13884061 (n : Nat) (hn : 2 ≤ n) (h : n % 14383380 = 13884061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14383380 * t + 13884061 := ⟨n / 14383380, by omega⟩
  exact key _ (2876676 * t + 2778108) 6479 (1 * t + 1) 222 (6479 * t + 6257) ((14383380 * t + 13884061) * (12958 * t + 12514)) (444 * (14383380 * t + 13884061))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14413960_7161081 (n : Nat) (hn : 2 ≤ n) (h : n % 14413960 = 7161081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14413960 * t + 7161081 := ⟨n / 14413960, by omega⟩
  exact key _ (2882792 * t + 1432376) 799 (144320 * t + 71701) 451 (8 * (14413960 * t + 7161081)) ((14413960 * t + 7161081) * (6392 * t + 3176)) (360349 * t + 179047)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14494935_8342881 (n : Nat) (hn : 2 ≤ n) (h : n % 14494935 = 8342881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14494935 * t + 8342881 := ⟨n / 14494935, by omega⟩
  exact keyI _ (96914 * t + 55781) 138047 (1 * t + 2) 21 96914 (by omega) (by omega) (by omega)

theorem mod_14494935_14398021 (n : Nat) (hn : 2 ≤ n) (h : n % 14494935 = 14398021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14494935 * t + 14398021 := ⟨n / 14494935, by omega⟩
  exact keyI _ (20646989 * t + 20508942) 138047 (1 * t + 1) 21 20646989 (by omega) (by omega) (by omega)

theorem mod_14517690_14381401 (n : Nat) (hn : 2 ≤ n) (h : n % 14517690 = 14381401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14517690 * t + 14381401 := ⟨n / 14517690, by omega⟩
  exact key _ (2903538 * t + 2878896) 13079 (1 * t + 1) 111 (13079 * t + 12968) ((14517690 * t + 14381401) * (26158 * t + 25936)) (222 * (14517690 * t + 14381401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14693140_6081041 (n : Nat) (hn : 2 ≤ n) (h : n % 14693140 = 6081041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14693140 * t + 6081041 := ⟨n / 14693140, by omega⟩
  exact keyI _ 188 15631 1 (15819 * t + 6547) 15819 (by omega) (by omega) (by omega)

theorem mod_14699730_14641591 (n : Nat) (hn : 2 ≤ n) (h : n % 14699730 = 14641591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14699730 * t + 14641591 := ⟨n / 14699730, by omega⟩
  exact key _ (2939946 * t + 2929253) 4674 (1 * t + 1) 17 (4674 * t + 4657) ((14699730 * t + 14641591) * (172938 * t + 172309)) (629 * (14699730 * t + 14641591))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14875850_2425901 (n : Nat) (hn : 2 ≤ n) (h : n % 14875850 = 2425901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14875850 * t + 2425901 := ⟨n / 14875850, by omega⟩
  exact key _ (2975170 * t + 485255) 374 (316410125 * t + 51599044) 1 (7955 * (14875850 * t + 2425901)) ((14875850 * t + 2425901) * (2975170 * t + 485255)) (374 * t + 61)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14955400_14939381 (n : Nat) (hn : 2 ≤ n) (h : n % 14955400 = 14939381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14955400 * t + 14939381 := ⟨n / 14955400, by omega⟩
  exact keyI _ (279248379 * t + 278949271) 299108 (1 * t + 1) 10 279248379 (by omega) (by omega) (by omega)

theorem mod_15040850_3231501 (n : Nat) (hn : 2 ≤ n) (h : n % 15040850 = 3231501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15040850 * t + 3231501 := ⟨n / 15040850, by omega⟩
  exact key _ (3008170 * t + 649235) 14674 (42025 * t + 9029) 5 (41 * (15040850 * t + 3231501)) ((15040850 * t + 3231501) * (601634 * t + 129847)) (73370 * t + 15835)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15040850_8889501 (n : Nat) (hn : 2 ≤ n) (h : n % 15040850 = 8889501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15040850 * t + 8889501 := ⟨n / 15040850, by omega⟩
  exact key _ (3008170 * t + 1780835) 14674 (5125 * t + 3029) 41 (5 * (15040850 * t + 8889501)) ((15040850 * t + 8889501) * (73370 * t + 43435)) (601634 * t + 356167)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15185170_15085981 (n : Nat) (hn : 2 ≤ n) (h : n % 15185170 = 15085981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15185170 * t + 15085981 := ⟨n / 15185170, by omega⟩
  exact key _ (3037034 * t + 3018543) 6734 (1 * t + 1) 41 (6734 * t + 6693) ((15185170 * t + 15085981) * (74074 * t + 73623)) (451 * (15185170 * t + 15085981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15209220_10886461 (n : Nat) (hn : 2 ≤ n) (h : n % 15209220 = 10886461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15209220 * t + 10886461 := ⟨n / 15209220, by omega⟩
  exact key _ (3041844 * t + 2181192) 19499 (15209220 * t * t + 21792421 * t + 7806272) 26 ((19499 * t + 13982) * (15209220 * t + 10886461)) ((15209220 * t + 10886461) * (116994 * t + 83892)) 156
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15283775_15183871 (n : Nat) (hn : 2 ≤ n) (h : n % 15283775 = 15183871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15283775 * t + 15183871 := ⟨n / 15283775, by omega⟩
  exact keyI _ (9944 * t + 9879) 65 (1 * t + 1) 47027 9944 (by omega) (by omega) (by omega)

theorem mod_15283775_15273831 (n : Nat) (hn : 2 ≤ n) (h : n % 15283775 = 15273831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15283775 * t + 15273831 := ⟨n / 15283775, by omega⟩
  exact keyI _ (99904 * t + 99839) 65 (1 * t + 1) 47027 99904 (by omega) (by omega) (by omega)

theorem mod_15372900_8946721 (n : Nat) (hn : 2 ≤ n) (h : n % 15372900 = 8946721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15372900 * t + 8946721 := ⟨n / 15372900, by omega⟩
  exact key _ (3074580 * t + 1789785) 2204 (313875 * t + 182669) 31 (45 * (15372900 * t + 8946721)) ((15372900 * t + 8946721) * (99180 * t + 57735)) (68324 * t + 39773)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15564010_10261371 (n : Nat) (hn : 2 ≤ n) (h : n % 15564010 = 10261371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15564010 * t + 10261371 := ⟨n / 15564010, by omega⟩
  exact key _ (3112802 * t + 2052512) 1189 (2015860 * t + 1329059) 17 (154 * (15564010 * t + 10261371)) ((15564010 * t + 10261371) * (183106 * t + 120736)) (20213 * t + 13328)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15633610_654531 (n : Nat) (hn : 2 ≤ n) (h : n % 15633610 = 654531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15633610 * t + 654531 := ⟨n / 15633610, by omega⟩
  exact key _ (3126722 * t + 131254) 1739 (15633610 * t * t + 1310801 * t + 27476) 1 ((1739 * t + 73) * (15633610 * t + 654531)) ((15633610 * t + 654531) * (3126722 * t + 131254)) 1798
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15633610_15074491 (n : Nat) (hn : 2 ≤ n) (h : n % 15633610 = 15074491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15633610 * t + 15074491 := ⟨n / 15633610, by omega⟩
  exact key _ (3126722 * t + 3015246) 1739 (1 * t + 1) 62 (1739 * t + 1677) ((15633610 * t + 15074491) * (50431 * t + 48633)) (1798 * (15633610 * t + 15074491))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15706460_13761021 (n : Nat) (hn : 2 ≤ n) (h : n % 15706460 = 13761021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15706460 * t + 13761021 := ⟨n / 15706460, by omega⟩
  exact key _ (3141292 * t + 2752508) 1519 (1 * t + 1) 188 (1519 * t + 1331) ((15706460 * t + 13761021) * (16709 * t + 14641)) (2068 * (15706460 * t + 13761021))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15769215_6069106 (n : Nat) (hn : 2 ≤ n) (h : n % 15769215 = 6069106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15769215 * t + 6069106 := ⟨n / 15769215, by omega⟩
  exact key _ (3153843 * t + 1216019) 10989 (411845 * t + 158507) 1 (287 * (15769215 * t + 6069106)) ((15769215 * t + 6069106) * (3153843 * t + 1216019)) (10989 * t + 4237)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15769215_12604096 (n : Nat) (hn : 2 ≤ n) (h : n % 15769215 = 12604096) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15769215 * t + 12604096 := ⟨n / 15769215, by omega⟩
  exact key _ (3153843 * t + 2523017) 10989 (1435 * t + 1147) 287 (1 * (15769215 * t + 12604096)) ((15769215 * t + 12604096) * (10989 * t + 8791)) (3153843 * t + 2523017)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_15938340_6244921 (n : Nat) (hn : 2 ≤ n) (h : n % 15938340 = 6244921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15938340 * t + 6244921 := ⟨n / 15938340, by omega⟩
  exact keyI _ (12539 * t + 4913) 7626 (1 * t + 1) 418 12539 (by omega) (by omega) (by omega)

theorem mod_15938340_15925801 (n : Nat) (hn : 2 ≤ n) (h : n % 15938340 = 15925801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15938340 * t + 15925801 := ⟨n / 15938340, by omega⟩
  exact keyI _ (9693419 * t + 9685793) 7626 (1 * t + 1) 418 9693419 (by omega) (by omega) (by omega)

theorem mod_16128990_8527141 (n : Nat) (hn : 2 ≤ n) (h : n % 16128990 = 8527141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16128990 * t + 8527141 := ⟨n / 16128990, by omega⟩
  exact key _ (3225798 * t + 1705682) 1269 (16128990 * t * t + 17055551 * t + 4508837) 2542 ((1269 * t + 671) * (16128990 * t + 8527141)) ((16128990 * t + 8527141) * (1269 * t + 671)) 2542
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16128990_16076881 (n : Nat) (hn : 2 ≤ n) (h : n % 16128990 = 16076881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16128990 * t + 16076881 := ⟨n / 16128990, by omega⟩
  exact key _ (3225798 * t + 3215630) 1269 (1 * t + 3) 2542 (1269 * t + 1265) ((16128990 * t + 16076881) * (1269 * t + 1265)) (2542 * (16128990 * t + 16076881))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16267405_2807491 (n : Nat) (hn : 2 ≤ n) (h : n % 16267405 = 2807491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16267405 * t + 2807491 := ⟨n / 16267405, by omega⟩
  exact keyI _ 217 14993 15 (1014 * t + 175) 1014 (by omega) (by omega) (by omega)

theorem mod_16267405_16266391 (n : Nat) (hn : 2 ≤ n) (h : n % 16267405 = 16266391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16267405 * t + 16266391 := ⟨n / 16267405, by omega⟩
  exact key _ (3253481 * t + 3253481) 1014 (15) 217 14993 ((16267405 * t + 16266391) * (14993 * t + 14993)) ((16267405 * t + 16266391) * (217 * t + 217))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16535220_14400361 (n : Nat) (hn : 2 ≤ n) (h : n % 16535220 = 14400361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16535220 * t + 14400361 := ⟨n / 16535220, by omega⟩
  exact key _ (3307044 * t + 2880657) 2924 (1 * t + 1) 377 (2924 * t + 2547) ((16535220 * t + 14400361) * (8772 * t + 7641)) (1131 * (16535220 * t + 14400361))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16546530_12612601 (n : Nat) (hn : 2 ≤ n) (h : n % 16546530 = 12612601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16546530 * t + 12612601 := ⟨n / 16546530, by omega⟩
  exact key _ (3309306 * t + 2523048) 2639 (1 * t + 1) 627 (2639 * t + 2012) ((16546530 * t + 12612601) * (5278 * t + 4024)) (1254 * (16546530 * t + 12612601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16642230_1385911 (n : Nat) (hn : 2 ≤ n) (h : n % 16642230 = 1385911) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16642230 * t + 1385911 := ⟨n / 16642230, by omega⟩
  exact key _ (3328446 * t + 277530) 1739 (16642230 * t * t + 2773561 * t + 115559) 6 ((1739 * t + 145) * (16642230 * t + 1385911)) ((16642230 * t + 1385911) * (554741 * t + 46255)) 1914
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16642230_6687691 (n : Nat) (hn : 2 ≤ n) (h : n % 16642230 = 6687691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16642230 * t + 6687691 := ⟨n / 16642230, by omega⟩
  exact key _ (3328446 * t + 1337886) 1739 (16642230 * t * t + 13377121 * t + 2688152) 319 ((1739 * t + 699) * (16642230 * t + 6687691)) ((16642230 * t + 6687691) * (10434 * t + 4194)) 1914
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16671645_16626511 (n : Nat) (hn : 2 ≤ n) (h : n % 16671645 = 16626511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16671645 * t + 16626511 := ⟨n / 16671645, by omega⟩
  exact keyI _ (2337074 * t + 2330747) 6327 (1 * t + 1) 527 2337074 (by omega) (by omega) (by omega)

theorem mod_16703565_15070696 (n : Nat) (hn : 2 ≤ n) (h : n % 16703565 = 15070696) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16703565 * t + 15070696 := ⟨n / 16703565, by omega⟩
  exact keyI _ 893 3741 1 (4634 * t + 4181) 4634 (by omega) (by omega) (by omega)

theorem mod_16739380_1266161 (n : Nat) (hn : 2 ≤ n) (h : n % 16739380 = 1266161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16739380 * t + 1266161 := ⟨n / 16739380, by omega⟩
  exact key _ (3347876 * t + 253673) 2204 (11536805 * t + 872640) 1 (1519 * (16739380 * t + 1266161)) ((16739380 * t + 1266161) * (3347876 * t + 253673)) (2204 * t + 167)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16739380_11459281 (n : Nat) (hn : 2 ≤ n) (h : n % 16739380 = 11459281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16739380 * t + 11459281 := ⟨n / 16739380, by omega⟩
  exact key _ (3347876 * t + 2292160) 1519 (319580 * t + 218775) 76 (29 * (16739380 * t + 11459281)) ((16739380 * t + 11459281) * (44051 * t + 30160)) (115444 * t + 79040)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16739380_13387781 (n : Nat) (hn : 2 ≤ n) (h : n % 16739380 = 13387781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16739380 * t + 13387781 := ⟨n / 16739380, by omega⟩
  exact key _ (3347876 * t + 2677997) 2204 (7595 * t + 6075) 1519 (1 * (16739380 * t + 13387781)) ((16739380 * t + 13387781) * (2204 * t + 1763)) (3347876 * t + 2677997)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16739380_14467741 (n : Nat) (hn : 2 ≤ n) (h : n % 16739380 = 14467741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16739380 * t + 14467741 := ⟨n / 16739380, by omega⟩
  exact key _ (3347876 * t + 2893852) 1519 (24288080 * t + 20992035) 1 (2204 * (16739380 * t + 14467741)) ((16739380 * t + 14467741) * (3347876 * t + 2893852)) (1519 * t + 1313)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_16904300_11636101 (n : Nat) (hn : 2 ≤ n) (h : n % 16904300 = 11636101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16904300 * t + 11636101 := ⟨n / 16904300, by omega⟩
  exact keyI _ (37799 * t + 26019) 11780 (1 * t + 1) 287 37799 (by omega) (by omega) (by omega)

theorem mod_16904300_16902201 (n : Nat) (hn : 2 ≤ n) (h : n % 16904300 = 16902201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 16904300 * t + 16902201 := ⟨n / 16904300, by omega⟩
  exact key _ (3380860 * t + 3380860) 2099 (17) 95 35588 ((16904300 * t + 16902201) * (35588 * t + 35588)) ((16904300 * t + 16902201) * (95 * t + 95))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17006715_407746 (n : Nat) (hn : 2 ≤ n) (h : n % 17006715 = 407746) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17006715 * t + 407746 := ⟨n / 17006715, by omega⟩
  exact keyI _ 387 8789 4 (2294 * t + 55) 2294 (by omega) (by omega) (by omega)

theorem mod_17083470_15284191 (n : Nat) (hn : 2 ≤ n) (h : n % 17083470 = 15284191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17083470 * t + 15284191 := ⟨n / 17083470, by omega⟩
  exact key _ (3416694 * t + 3057773) 4674 (2671805 * t + 2390403) 1 (731 * (17083470 * t + 15284191)) ((17083470 * t + 15284191) * (3416694 * t + 3057773)) (4674 * t + 4183)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17348264_16821497 (n : Nat) (hn : 2 ≤ n) (h : n % 17348264 = 16821497) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17348264 * t + 16821497 := ⟨n / 17348264, by omega⟩
  exact keyII _ (33 * t + 32) 35047 33 3 (1 * t + 1063) (by omega) (by omega) (by omega)

theorem mod_17675580_10448881 (n : Nat) (hn : 2 ≤ n) (h : n % 17675580 = 10448881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17675580 * t + 10448881 := ⟨n / 17675580, by omega⟩
  exact key _ (3535116 * t + 2090361) 2924 (17675580 * t * t + 20900686 * t + 6178562) 39 ((2924 * t + 1729) * (17675580 * t + 10448881)) ((17675580 * t + 10448881) * (90644 * t + 53599)) 1209
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17746260_14177941 (n : Nat) (hn : 2 ≤ n) (h : n % 17746260 = 14177941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17746260 * t + 14177941 := ⟨n / 17746260, by omega⟩
  exact key _ (3549252 * t + 2839364) 18879 (940 * t + 751) 188 (1 * (17746260 * t + 14177941)) ((17746260 * t + 14177941) * (18879 * t + 15103)) (3549252 * t + 2839364)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17789970_15885451 (n : Nat) (hn : 2 ≤ n) (h : n % 17789970 = 15885451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17789970 * t + 15885451 := ⟨n / 17789970, by omega⟩
  exact key _ (3557994 * t + 3177438) 1739 (1 * t + 1) 186 (1739 * t + 1553) ((17789970 * t + 15885451) * (19129 * t + 17083)) (2046 * (17789970 * t + 15885451))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17789970_17764411 (n : Nat) (hn : 2 ≤ n) (h : n % 17789970 = 17764411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17789970 * t + 17764411 := ⟨n / 17789970, by omega⟩
  exact key _ (3557994 * t + 3553341) 2294 (1 * t + 1) 3 (2294 * t + 2291) ((17789970 * t + 17764411) * (1185998 * t + 1184447)) (1551 * (17789970 * t + 17764411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17789970_17767771 (n : Nat) (hn : 2 ≤ n) (h : n % 17789970 = 17767771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17789970 * t + 17767771 := ⟨n / 17789970, by omega⟩
  exact key _ (3557994 * t + 3553902) 1739 (1 * t + 1) 2 (1739 * t + 1737) ((17789970 * t + 17767771) * (1778997 * t + 1776951)) (2046 * (17789970 * t + 17767771))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17921100_17754601 (n : Nat) (hn : 2 ≤ n) (h : n % 17921100 = 17754601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17921100 * t + 17754601 := ⟨n / 17921100, by omega⟩
  exact key _ (3584220 * t + 3555545) 23124 (3875 * t + 3839) 31 (5 * (17921100 * t + 17754601)) ((17921100 * t + 17754601) * (115620 * t + 114695)) (716844 * t + 711109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_17921100_17838301 (n : Nat) (hn : 2 ≤ n) (h : n % 17921100 = 17838301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 17921100 * t + 17838301 := ⟨n / 17921100, by omega⟩
  exact key _ (3584220 * t + 3572285) 23124 (24025 * t + 23914) 5 (31 * (17921100 * t + 17838301)) ((17921100 * t + 17838301) * (716844 * t + 714457)) (115620 * t + 115235)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18035490_14423491 (n : Nat) (hn : 2 ≤ n) (h : n % 18035490 = 14423491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18035490 * t + 14423491 := ⟨n / 18035490, by omega⟩
  exact key _ (3607098 * t + 2885498) 3999 (4510 * t + 3607) 902 (1 * (18035490 * t + 14423491)) ((18035490 * t + 14423491) * (3999 * t + 3199)) (3607098 * t + 2885498)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18035490_15005281 (n : Nat) (hn : 2 ≤ n) (h : n % 18035490 = 15005281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18035490 * t + 15005281 := ⟨n / 18035490, by omega⟩
  exact key _ (3607098 * t + 3001856) 3999 (4068020 * t + 3384537) 1 (902 * (18035490 * t + 15005281)) ((18035490 * t + 15005281) * (3607098 * t + 3001856)) (3999 * t + 3328)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18035490_16527721 (n : Nat) (hn : 2 ≤ n) (h : n % 18035490 = 16527721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18035490 * t + 16527721 := ⟨n / 18035490, by omega⟩
  exact keyI _ (350789 * t + 321463) 29326 (1 * t + 1) 123 350789 (by omega) (by omega) (by omega)

theorem mod_18035490_17684701 (n : Nat) (hn : 2 ≤ n) (h : n % 18035490 = 17684701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18035490 * t + 17684701 := ⟨n / 18035490, by omega⟩
  exact keyI _ (1507769 * t + 1478443) 29326 (1 * t + 1) 123 1507769 (by omega) (by omega) (by omega)

theorem mod_18035490_18022471 (n : Nat) (hn : 2 ≤ n) (h : n % 18035490 = 18022471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18035490 * t + 18022471 := ⟨n / 18035490, by omega⟩
  exact key _ (3607098 * t + 3605294) 3999 (1 * t + 1) 2 (3999 * t + 3997) ((18035490 * t + 18022471) * (1803549 * t + 1802647)) (902 * (18035490 * t + 18022471))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18158490_17855461 (n : Nat) (hn : 2 ≤ n) (h : n % 18158490 = 17855461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18158490 * t + 17855461 := ⟨n / 18158490, by omega⟩
  exact key _ (3631698 * t + 3573216) 10619 (1 * t + 1) 171 (10619 * t + 10448) ((18158490 * t + 17855461) * (21238 * t + 20896)) (342 * (18158490 * t + 17855461))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18245205_12204361 (n : Nat) (hn : 2 ≤ n) (h : n % 18245205 = 12204361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18245205 * t + 12204361 := ⟨n / 18245205, by omega⟩
  exact key _ (3649041 * t + 2441684) 4059 (4041005 * t + 2703060) 1 (899 * (18245205 * t + 12204361)) ((18245205 * t + 12204361) * (3649041 * t + 2441684)) (4059 * t + 2716)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18264680_16417241 (n : Nat) (hn : 2 ≤ n) (h : n % 18264680 = 16417241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18264680 * t + 16417241 := ⟨n / 18264680, by omega⟩
  exact keyI _ (139439 * t + 125335) 14104 (1 * t + 1) 259 139439 (by omega) (by omega) (by omega)

theorem mod_18264680_18125241 (n : Nat) (hn : 2 ≤ n) (h : n % 18264680 = 18125241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18264680 * t + 18125241 := ⟨n / 18264680, by omega⟩
  exact keyI _ (1847439 * t + 1833335) 14104 (1 * t + 1) 259 1847439 (by omega) (by omega) (by omega)

theorem mod_18395400_3582481 (n : Nat) (hn : 2 ≤ n) (h : n % 18395400 = 3582481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18395400 * t + 3582481 := ⟨n / 18395400, by omega⟩
  exact key _ (3679080 * t + 716565) 344 (6149625 * t + 1197632) 93 (115 * (18395400 * t + 3582481)) ((18395400 * t + 3582481) * (39560 * t + 7705)) (31992 * t + 6231)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_18643725_18137926 (n : Nat) (hn : 2 ≤ n) (h : n % 18643725 = 18137926) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18643725 * t + 18137926 := ⟨n / 18643725, by omega⟩
  exact keyI _ (71324 * t + 69389) 1935 (1 * t + 1) 1927 71324 (by omega) (by omega) (by omega)

theorem mod_18643725_18572401 (n : Nat) (hn : 2 ≤ n) (h : n % 18643725 = 18572401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18643725 * t + 18572401 := ⟨n / 18643725, by omega⟩
  exact keyI _ (505799 * t + 503864) 1935 (1 * t + 1) 1927 505799 (by omega) (by omega) (by omega)

theorem mod_18908175_12759631 (n : Nat) (hn : 2 ≤ n) (h : n % 18908175 = 12759631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 18908175 * t + 12759631 := ⟨n / 18908175, by omega⟩
  exact key _ (3781635 * t + 2556510) 22919 (9075 * t + 6124) 15 (11 * (18908175 * t + 12759631)) ((18908175 * t + 12759631) * (252109 * t + 170434)) (343785 * t + 232410)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19013850_17508871 (n : Nat) (hn : 2 ≤ n) (h : n % 19013850 = 17508871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19013850 * t + 17508871 := ⟨n / 19013850, by omega⟩
  exact keyI _ (170369 * t + 156884) 13485 (1 * t + 1) 282 170369 (by omega) (by omega) (by omega)

theorem mod_19013850_18843481 (n : Nat) (hn : 2 ≤ n) (h : n % 19013850 = 18843481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19013850 * t + 18843481 := ⟨n / 19013850, by omega⟩
  exact keyI _ (1504979 * t + 1491494) 13485 (1 * t + 1) 282 1504979 (by omega) (by omega) (by omega)

theorem mod_19038760_5889261 (n : Nat) (hn : 2 ≤ n) (h : n % 19038760 = 5889261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19038760 * t + 5889261 := ⟨n / 19038760, by omega⟩
  exact key _ (3807752 * t + 1178008) 779 (195520 * t + 60481) 611 (8 * (19038760 * t + 5889261)) ((19038760 * t + 5889261) * (6232 * t + 1928)) (475969 * t + 147251)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19072130_18108231 (n : Nat) (hn : 2 ≤ n) (h : n % 19072130 = 18108231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19072130 * t + 18108231 := ⟨n / 19072130, by omega⟩
  exact key _ (3814426 * t + 3623686) 10199 (3740 * t + 3551) 187 (2 * (19072130 * t + 18108231)) ((19072130 * t + 18108231) * (20398 * t + 19378)) (1907213 * t + 1811843)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19128550_6244351 (n : Nat) (hn : 2 ≤ n) (h : n % 19128550 = 6244351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19128550 * t + 6244351 := ⟨n / 19128550, by omega⟩
  exact keyI _ 217 17630 3 (5949 * t + 1942) 5949 (by omega) (by omega) (by omega)

theorem mod_19304010_18468631 (n : Nat) (hn : 2 ≤ n) (h : n % 19304010 = 18468631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19304010 * t + 18468631 := ⟨n / 19304010, by omega⟩
  exact key _ (3860802 * t + 3694185) 2294 (1 * t + 1) 99 (2294 * t + 2195) ((19304010 * t + 18468631) * (38998 * t + 37315)) (1683 * (19304010 * t + 18468631))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19458855_13238551 (n : Nat) (hn : 2 ≤ n) (h : n % 19458855 = 13238551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19458855 * t + 13238551 := ⟨n / 19458855, by omega⟩
  exact key _ (3891771 * t + 2650500) 13949 (19458855 * t * t + 26491051 * t + 9016147) 3 ((13949 * t + 9500) * (19458855 * t + 13238551)) ((19458855 * t + 13238551) * (1297257 * t + 883500)) 279
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19559050_17616201 (n : Nat) (hn : 2 ≤ n) (h : n % 19559050 = 17616201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19559050 * t + 17616201 := ⟨n / 19559050, by omega⟩
  exact key _ (3911810 * t + 3523355) 574 (19559050 * t * t + 35232976 * t + 15866857) 1 ((574 * t + 517) * (19559050 * t + 17616201)) ((19559050 * t + 17616201) * (3911810 * t + 3523355)) 6815
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19559050_19524401 (n : Nat) (hn : 2 ≤ n) (h : n % 19559050 = 19524401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19559050 * t + 19524401 := ⟨n / 19559050, by omega⟩
  exact key _ (3911810 * t + 3904995) 574 (1 * t + 1) 1 (574 * t + 573) ((19559050 * t + 19524401) * (3911810 * t + 3904995)) (6815 * (19559050 * t + 19524401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_19607225_19042651 (n : Nat) (hn : 2 ≤ n) (h : n % 19607225 = 19042651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19607225 * t + 19042651 := ⟨n / 19607225, by omega⟩
  exact keyI _ (70674 * t + 68639) 2035 (1 * t + 1) 1927 70674 (by omega) (by omega) (by omega)

theorem mod_19607225_19536551 (n : Nat) (hn : 2 ≤ n) (h : n % 19607225 = 19536551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19607225 * t + 19536551 := ⟨n / 19607225, by omega⟩
  exact keyI _ (564574 * t + 562539) 2035 (1 * t + 1) 1927 564574 (by omega) (by omega) (by omega)

theorem mod_19713210_18727531 (n : Nat) (hn : 2 ≤ n) (h : n % 19713210 = 18727531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19713210 * t + 18727531 := ⟨n / 19713210, by omega⟩
  exact keyI _ 2 1971321 37 (53279 * t + 50615) 53279 (by omega) (by omega) (by omega)

theorem mod_19871775_11977876 (n : Nat) (hn : 2 ≤ n) (h : n % 19871775 = 11977876) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19871775 * t + 11977876 := ⟨n / 19871775, by omega⟩
  exact keyI _ (135449 * t + 81643) 189255 (1 * t + 2) 21 135449 (by omega) (by omega) (by omega)

theorem mod_19871775_19736326 (n : Nat) (hn : 2 ≤ n) (h : n % 19871775 = 19736326) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19871775 * t + 19736326 := ⟨n / 19871775, by omega⟩
  exact keyI _ (27765674 * t + 27576419) 189255 (1 * t + 1) 21 27765674 (by omega) (by omega) (by omega)

theorem mod_19922925_19824781 (n : Nat) (hn : 2 ≤ n) (h : n % 19922925 = 19824781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 19922925 * t + 19824781 := ⟨n / 19922925, by omega⟩
  exact keyI _ (1038329 * t + 1033214) 5115 (1 * t + 1) 779 1038329 (by omega) (by omega) (by omega)

theorem mod_20333610_1237861 (n : Nat) (hn : 2 ≤ n) (h : n % 20333610 = 1237861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20333610 * t + 1237861 := ⟨n / 20333610, by omega⟩
  exact key _ (4066722 * t + 247779) 1034 (77342445 * t + 4708421) 1 (3933 * (20333610 * t + 1237861)) ((20333610 * t + 1237861) * (4066722 * t + 247779)) (1034 * t + 63)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20333610_5170861 (n : Nat) (hn : 2 ≤ n) (h : n % 20333610 = 5170861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20333610 * t + 5170861 := ⟨n / 20333610, by omega⟩
  exact key _ (4066722 * t + 1034379) 1034 (20333610 * t * t + 10342756 * t + 1315219) 3 ((1034 * t + 263) * (20333610 * t + 5170861)) ((20333610 * t + 5170861) * (1355574 * t + 344793)) 3933
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20333610_7255351 (n : Nat) (hn : 2 ≤ n) (h : n % 20333610 = 7255351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20333610 * t + 7255351 := ⟨n / 20333610, by omega⟩
  exact key _ (4066722 * t + 1451277) 1034 (20333610 * t * t + 14511736 * t + 2589192) 9 ((1034 * t + 369) * (20333610 * t + 7255351)) ((20333610 * t + 7255351) * (451858 * t + 161253)) 3933
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20333610_16261921 (n : Nat) (hn : 2 ≤ n) (h : n % 20333610 = 16261921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20333610 * t + 16261921 := ⟨n / 20333610, by omega⟩
  exact key _ (4066722 * t + 3252591) 1034 (19665 * t + 15731) (1 * (20333610 * t + 16261921)) 3933 (4066722 * t + 3252591) ((20333610 * t + 16261921) * (1034 * t + 827))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20730360_12432421 (n : Nat) (hn : 2 ≤ n) (h : n % 20730360 = 12432421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20730360 * t + 12432421 := ⟨n / 20730360, by omega⟩
  exact key _ (4146072 * t + 2487128) 3219 (1 * t + 1) 1288 (3219 * t + 1931) ((20730360 * t + 12432421) * (3219 * t + 1931)) (1288 * (20730360 * t + 12432421))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20754965_2535611 (n : Nat) (hn : 2 ≤ n) (h : n % 20754965 = 2535611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20754965 * t + 2535611 := ⟨n / 20754965, by omega⟩
  exact key _ (4150993 * t + 508728) 8029 (1336445 * t + 163272) 1 (517 * (20754965 * t + 2535611)) ((20754965 * t + 2535611) * (4150993 * t + 508728)) (8029 * t + 984)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20754965_16595426 (n : Nat) (hn : 2 ≤ n) (h : n % 20754965 = 16595426) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20754965 * t + 16595426 := ⟨n / 20754965, by omega⟩
  exact key _ (4150993 * t + 3320691) 8029 (2585 * t + 2067) 517 (1 * (20754965 * t + 16595426)) ((20754965 * t + 16595426) * (8029 * t + 6423)) (4150993 * t + 3320691)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_20773060_20724201 (n : Nat) (hn : 2 ≤ n) (h : n % 20773060 = 20724201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20773060 * t + 20724201 := ⟨n / 20773060, by omega⟩
  exact keyI _ (11470059 * t + 11443081) 26978 (1 * t + 1) 154 11470059 (by omega) (by omega) (by omega)

theorem mod_21057190_7299741 (n : Nat) (hn : 2 ≤ n) (h : n % 21057190 = 7299741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21057190 * t + 7299741 := ⟨n / 21057190, by omega⟩
  exact key _ (4211438 * t + 1460063) 574 (21057190 * t * t + 14600056 * t + 2530747) 319 ((574 * t + 199) * (21057190 * t + 7299741)) ((21057190 * t + 7299741) * (13202 * t + 4577)) 7337
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21057190_9354101 (n : Nat) (hn : 2 ≤ n) (h : n % 21057190 = 9354101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21057190 * t + 9354101 := ⟨n / 21057190, by omega⟩
  exact key _ (4211438 * t + 1870935) 574 (1 * t + 1) 319 (574 * t + 255) ((21057190 * t + 9354101) * (13202 * t + 5865)) (7337 * (21057190 * t + 9354101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21122585_16219531 (n : Nat) (hn : 2 ≤ n) (h : n % 21122585 = 16219531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21122585 * t + 16219531 := ⟨n / 21122585, by omega⟩
  exact keyI _ (957864 * t + 735521) 222343 (1 * t + 1) 19 957864 (by omega) (by omega) (by omega)

theorem mod_21122585_20164721 (n : Nat) (hn : 2 ≤ n) (h : n % 21122585 = 20164721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21122585 * t + 20164721 := ⟨n / 21122585, by omega⟩
  exact keyI _ (4903054 * t + 4680711) 222343 (1 * t + 1) 19 4903054 (by omega) (by omega) (by omega)

theorem mod_21162150_16667281 (n : Nat) (hn : 2 ≤ n) (h : n % 21162150 = 16667281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21162150 * t + 16667281 := ⟨n / 21162150, by omega⟩
  exact key _ (4232430 * t + 3333915) 2294 (21162150 * t * t + 33336856 * t + 13128935) 123 ((2294 * t + 1807) * (21162150 * t + 16667281)) ((21162150 * t + 16667281) * (34410 * t + 27105)) 1845
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21448900_15269401 (n : Nat) (hn : 2 ≤ n) (h : n % 21448900 = 15269401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21448900 * t + 15269401 := ⟨n / 21448900, by omega⟩
  exact key _ (4289780 * t + 3057780) 19499 (242000 * t + 172279) 1 (220 * (21448900 * t + 15269401)) ((21448900 * t + 15269401) * (4289780 * t + 3057780)) (19499 * t + 13899)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21592740_9919261 (n : Nat) (hn : 2 ≤ n) (h : n % 21592740 = 9919261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21592740 * t + 9919261 := ⟨n / 21592740, by omega⟩
  exact key _ (4318548 * t + 1984341) 2444 (15611445 * t + 7171577) 1 (1767 * (21592740 * t + 9919261)) ((21592740 * t + 9919261) * (4318548 * t + 1984341)) (2444 * t + 1123)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21592740_17269981 (n : Nat) (hn : 2 ≤ n) (h : n % 21592740 = 17269981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21592740 * t + 17269981 := ⟨n / 21592740, by omega⟩
  exact key _ (4318548 * t + 3454485) 2444 (8835 * t + 7067) 1767 (1 * (21592740 * t + 17269981)) ((21592740 * t + 17269981) * (2444 * t + 1955)) (4318548 * t + 3454485)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21620950_13250251 (n : Nat) (hn : 2 ≤ n) (h : n % 21620950 = 13250251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21620950 * t + 13250251 := ⟨n / 21620950, by omega⟩
  exact keyI _ (12349 * t + 7568) 66526 (1 * t + 6) 65 12349 (by omega) (by omega) (by omega)

theorem mod_21620950_21608601 (n : Nat) (hn : 2 ≤ n) (h : n % 21620950 = 21608601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21620950 * t + 21608601 := ⟨n / 21620950, by omega⟩
  exact keyI _ (116475449 * t + 116408923) 66526 (1 * t + 1) 65 116475449 (by omega) (by omega) (by omega)

theorem mod_21639800_21184801 (n : Nat) (hn : 2 ≤ n) (h : n % 21639800 = 21184801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21639800 * t + 21184801 := ⟨n / 21639800, by omega⟩
  exact keyI _ (54599 * t + 53451) 1148 (1 * t + 1) 3770 54599 (by omega) (by omega) (by omega)

theorem mod_21639800_21585201 (n : Nat) (hn : 2 ≤ n) (h : n % 21639800 = 21585201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21639800 * t + 21585201 := ⟨n / 21639800, by omega⟩
  exact keyI _ (454999 * t + 453851) 1148 (1 * t + 1) 3770 454999 (by omega) (by omega) (by omega)

theorem mod_21701240_21686281 (n : Nat) (hn : 2 ≤ n) (h : n % 21701240 = 21686281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21701240 * t + 21686281 := ⟨n / 21701240, by omega⟩
  exact key _ (4340248 * t + 4340248) 14959 (1) 296 14663 ((21701240 * t + 21686281) * (14663 * t + 14663)) ((21701240 * t + 21686281) * (296 * t + 296))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21807060_18835081 (n : Nat) (hn : 2 ≤ n) (h : n % 21807060 = 18835081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21807060 * t + 18835081 := ⟨n / 21807060, by omega⟩
  exact key _ (4361412 * t + 3771656) 23199 (21807060 * t * t + 37693361 * t + 16288176) 2 ((23199 * t + 20062) * (21807060 * t + 18835081)) ((21807060 * t + 18835081) * (2180706 * t + 1885828)) 188
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21807060_21781981 (n : Nat) (hn : 2 ≤ n) (h : n % 21807060 = 21781981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21807060 * t + 21781981 := ⟨n / 21807060, by omega⟩
  exact key _ (4361412 * t + 4361036) 23199 (1 * t + 1) 2 (23199 * t + 23197) ((21807060 * t + 21781981) * (2180706 * t + 2180518)) (188 * (21807060 * t + 21781981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_21931105_19602871 (n : Nat) (hn : 2 ≤ n) (h : n % 21931105 = 19602871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21931105 * t + 19602871 := ⟨n / 21931105, by omega⟩
  exact keyI _ (190399 * t + 170186) 20213 (1 * t + 1) 217 190399 (by omega) (by omega) (by omega)

theorem mod_21931105_21740706 (n : Nat) (hn : 2 ≤ n) (h : n % 21931105 = 21740706) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21931105 * t + 21740706 := ⟨n / 21931105, by omega⟩
  exact keyI _ (2328234 * t + 2308021) 20213 (1 * t + 1) 217 2328234 (by omega) (by omega) (by omega)

theorem mod_21998350_21997431 (n : Nat) (hn : 2 ≤ n) (h : n % 21998350 = 21997431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 21998350 * t + 21997431 := ⟨n / 21998350, by omega⟩
  exact keyI _ (6056129 * t + 6055876) 253 (1 * t + 1) 17390 6056129 (by omega) (by omega) (by omega)

theorem mod_22034490_16412761 (n : Nat) (hn : 2 ≤ n) (h : n % 22034490 = 16412761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22034490 * t + 16412761 := ⟨n / 22034490, by omega⟩
  exact keyI _ 1178 3741 1 (4919 * t + 3664) 4919 (by omega) (by omega) (by omega)

theorem mod_22069320_16789501 (n : Nat) (hn : 2 ≤ n) (h : n % 22069320 = 16789501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22069320 * t + 16789501 := ⟨n / 22069320, by omega⟩
  exact keyI _ 987 4472 1 (5459 * t + 4153) 5459 (by omega) (by omega) (by omega)

theorem mod_22102690_15408861 (n : Nat) (hn : 2 ≤ n) (h : n % 22102690 = 15408861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22102690 * t + 15408861 := ⟨n / 22102690, by omega⟩
  exact key _ (4420538 * t + 3096032) 71299 (22102690 * t * t + 30889021 * t + 10791973) 31 ((71299 * t + 49936) * (22102690 * t + 15408861)) ((22102690 * t + 15408861) * (142598 * t + 99872)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_22117260_16638181 (n : Nat) (hn : 2 ≤ n) (h : n % 22117260 = 16638181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22117260 * t + 16638181 := ⟨n / 22117260, by omega⟩
  exact key _ (4423452 * t + 3327788) 759 (1 * t + 1) 188 (759 * t + 571) ((22117260 * t + 16638181) * (23529 * t + 17701)) (5828 * (22117260 * t + 16638181))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_22437800_21943601 (n : Nat) (hn : 2 ≤ n) (h : n % 22437800 = 21943601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22437800 * t + 21943601 := ⟨n / 22437800, by omega⟩
  exact key _ (4487560 * t + 4390760) 10199 (1 * t + 1) 220 (10199 * t + 9979) ((22437800 * t + 21943601) * (20398 * t + 19958)) (440 * (22437800 * t + 21943601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_22459185_20408536 (n : Nat) (hn : 2 ≤ n) (h : n % 22459185 = 20408536) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22459185 * t + 20408536 := ⟨n / 22459185, by omega⟩
  exact keyI _ (443204 * t + 402737) 40467 (1 * t + 1) 111 443204 (by omega) (by omega) (by omega)

theorem mod_22459185_22015981 (n : Nat) (hn : 2 ≤ n) (h : n % 22459185 = 22015981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22459185 * t + 22015981 := ⟨n / 22459185, by omega⟩
  exact keyI _ (2050649 * t + 2010182) 40467 (1 * t + 1) 111 2050649 (by omega) (by omega) (by omega)

theorem mod_22504695_21482461 (n : Nat) (hn : 2 ≤ n) (h : n % 22504695 = 21482461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22504695 * t + 21482461 := ⟨n / 22504695, by omega⟩
  exact key _ (4500939 * t + 4297550) 5289 (22504695 * t * t + 42970211 * t + 20511709) 851 ((5289 * t + 5050) * (22504695 * t + 21482461)) ((22504695 * t + 21482461) * (5289 * t + 5050)) 851
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_22820805_13232836 (n : Nat) (hn : 2 ≤ n) (h : n % 22820805 = 13232836) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22820805 * t + 13232836 := ⟨n / 22820805, by omega⟩
  exact keyI _ (179549 * t + 104113) 4564161 (1 * t + 26) 1 179549 (by omega) (by omega) (by omega)

theorem mod_22820805_22641256 (n : Nat) (hn : 2 ≤ n) (h : n % 22820805 = 22641256) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22820805 * t + 22641256 := ⟨n / 22820805, by omega⟩
  exact keyI _ (580108094 * t + 575543933) 4564161 (1 * t + 1) 1 580108094 (by omega) (by omega) (by omega)

theorem mod_22830850_22447531 (n : Nat) (hn : 2 ≤ n) (h : n % 22830850 = 22447531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22830850 * t + 22447531 := ⟨n / 22830850, by omega⟩
  exact keyI _ (6324779 * t + 6218589) 106190 (1 * t + 1) 43 6324779 (by omega) (by omega) (by omega)

theorem mod_22838805_22833271 (n : Nat) (hn : 2 ≤ n) (h : n % 22838805 = 22833271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22838805 * t + 22833271 := ⟨n / 22838805, by omega⟩
  exact keyI _ (17568629 * t + 17564372) 4257 (1 * t + 1) 1073 17568629 (by omega) (by omega) (by omega)

end FiveOverN
