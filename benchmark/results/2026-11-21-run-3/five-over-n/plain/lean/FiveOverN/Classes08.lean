import FiveOverN.Key

namespace FiveOverN

theorem mod_68820_68221 (n : Nat) (hn : 2 ≤ n) (h : n % 68820 = 68221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 68820 * t + 68221 := ⟨n / 68820, by omega⟩
  exact key _ (13764 * t + 13733) 444 (1 * t + 1) 1 (444 * t + 443) ((68820 * t + 68221) * (13764 * t + 13733)) (31 * (68820 * t + 68221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_69160_56421 (n : Nat) (hn : 2 ≤ n) (h : n % 69160 = 56421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69160 * t + 56421 := ⟨n / 69160, by omega⟩
  exact key _ (13832 * t + 11305) 104 (1 * t + 1) 19 (104 * t + 85) ((69160 * t + 56421) * (728 * t + 595)) (133 * (69160 * t + 56421))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_69190_68341 (n : Nat) (hn : 2 ≤ n) (h : n % 69190 = 68341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69190 * t + 68341 := ⟨n / 69190, by omega⟩
  exact key _ (13838 * t + 13794) 629 (1 * t + 1) 2 (629 * t + 627) ((69190 * t + 68341) * (6919 * t + 6897)) (22 * (69190 * t + 68341))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_69905_54251 (n : Nat) (hn : 2 ≤ n) (h : n % 69905 = 54251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69905 * t + 54251 := ⟨n / 69905, by omega⟩
  exact keyI _ (2014 * t + 1563) 451 (1 * t + 1) 31 2014 (by omega) (by omega) (by omega)

theorem mod_69905_67891 (n : Nat) (hn : 2 ≤ n) (h : n % 69905 = 67891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 69905 * t + 67891 := ⟨n / 69905, by omega⟩
  exact keyI _ (15654 * t + 15203) 451 (1 * t + 1) 31 15654 (by omega) (by omega) (by omega)

theorem mod_70035_25306 (n : Nat) (hn : 2 ≤ n) (h : n % 70035 = 25306) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 70035 * t + 25306 := ⟨n / 70035, by omega⟩
  exact key _ (14007 * t + 5075) 69 (206045 * t + 74451) 1 (203 * (70035 * t + 25306)) ((70035 * t + 25306) * (14007 * t + 5075)) (69 * t + 25)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_71299_10348 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 10348) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 10348 := ⟨n / 71299, by omega⟩
  exact keyII _ (62 * t + 9) 115 62 2 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_71299_32859 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 32859) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 32859 := ⟨n / 71299, by omega⟩
  exact keyII _ (115 * t + 53) 62 115 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_71299_37186 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 37186) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 37186 := ⟨n / 71299, by omega⟩
  exact keyII _ (23 * t + 12) 310 23 2 (1 * t + 14) (by omega) (by omega) (by omega)

theorem mod_71299_56754 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 56754) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 56754 := ⟨n / 71299, by omega⟩
  exact keyII _ (5 * t + 4) 1426 5 2 (1 * t + 286) (by omega) (by omega) (by omega)

theorem mod_71299_66009 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 66009) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 66009 := ⟨n / 71299, by omega⟩
  exact keyII _ (310 * t + 287) 23 310 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_71299_71049 (n : Nat) (hn : 2 ≤ n) (h : n % 71299 = 71049) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71299 * t + 71049 := ⟨n / 71299, by omega⟩
  exact keyII _ (1426 * t + 1421) 5 1426 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_71595_43966 (n : Nat) (hn : 2 ≤ n) (h : n % 71595 = 43966) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71595 * t + 43966 := ⟨n / 71595, by omega⟩
  exact keyI _ (4229 * t + 2597) 14319 (1 * t + 4) 1 4229 (by omega) (by omega) (by omega)

theorem mod_71610_64261 (n : Nat) (hn : 2 ≤ n) (h : n % 71610 = 64261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71610 * t + 64261 := ⟨n / 71610, by omega⟩
  exact keyI _ (419 * t + 376) 462 (1 * t + 2) 31 419 (by omega) (by omega) (by omega)

theorem mod_71610_71191 (n : Nat) (hn : 2 ≤ n) (h : n % 71610 = 71191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 71610 * t + 71191 := ⟨n / 71610, by omega⟩
  exact keyI _ (78959 * t + 78497) 462 (1 * t + 1) 31 78959 (by omega) (by omega) (by omega)

theorem mod_72850_13081 (n : Nat) (hn : 2 ≤ n) (h : n % 72850 = 13081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 72850 * t + 13081 := ⟨n / 72850, by omega⟩
  exact key _ (14570 * t + 2635) 94 (24025 * t + 4314) 5 (31 * (72850 * t + 13081)) ((72850 * t + 13081) * (2914 * t + 527)) (470 * t + 85)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_72850_66701 (n : Nat) (hn : 2 ≤ n) (h : n % 72850 = 66701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 72850 * t + 66701 := ⟨n / 72850, by omega⟩
  exact keyI _ (699 * t + 640) 1457 (1 * t + 3) 10 699 (by omega) (by omega) (by omega)

theorem mod_72850_72151 (n : Nat) (hn : 2 ≤ n) (h : n % 72850 = 72151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 72850 * t + 72151 := ⟨n / 72850, by omega⟩
  exact keyI _ (151849 * t + 150392) 1457 (1 * t + 1) 10 151849 (by omega) (by omega) (by omega)

theorem mod_73370_54261 (n : Nat) (hn : 2 ≤ n) (h : n % 73370 = 54261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 73370 * t + 54261 := ⟨n / 73370, by omega⟩
  exact keyI _ (1029 * t + 761) 14674 (1 * t + 15) 1 1029 (by omega) (by omega) (by omega)

theorem mod_75110_1191 (n : Nat) (hn : 2 ≤ n) (h : n % 75110 = 1191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 75110 * t + 1191 := ⟨n / 75110, by omega⟩
  exact key _ (15022 * t + 290) 259 (75110 * t * t + 2641 * t + 23) 2 ((259 * t + 5) * (75110 * t + 1191)) ((75110 * t + 1191) * (7511 * t + 145)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_75110_58031 (n : Nat) (hn : 2 ≤ n) (h : n % 75110 = 58031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 75110 * t + 58031 := ⟨n / 75110, by omega⟩
  exact key _ (15022 * t + 11658) 259 (1 * t + 1) 58 (259 * t + 201) ((75110 * t + 58031) * (259 * t + 201)) (58 * (75110 * t + 58031))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_75850_44001 (n : Nat) (hn : 2 ≤ n) (h : n % 75850 = 44001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 75850 * t + 44001 := ⟨n / 75850, by omega⟩
  exact key _ (15170 * t + 8815) 74 (42025 * t + 24379) 5 (41 * (75850 * t + 44001)) ((75850 * t + 44001) * (3034 * t + 1763)) (370 * t + 215)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_76440_49141 (n : Nat) (hn : 2 ≤ n) (h : n % 76440 = 49141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 76440 * t + 49141 := ⟨n / 76440, by omega⟩
  exact key _ (15288 * t + 9849) 104 (36015 * t + 23153) 3 (49 * (76440 * t + 49141)) ((76440 * t + 49141) * (5096 * t + 3283)) (312 * t + 201)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_77900_13701 (n : Nat) (hn : 2 ≤ n) (h : n % 77900 = 13701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 77900 * t + 13701 := ⟨n / 77900, by omega⟩
  exact keyI _ (199 * t + 35) 164 (1 * t + 1) 95 199 (by omega) (by omega) (by omega)

theorem mod_77900_77701 (n : Nat) (hn : 2 ≤ n) (h : n % 77900 = 77701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 77900 * t + 77701 := ⟨n / 77900, by omega⟩
  exact keyI _ (64199 * t + 64035) 164 (1 * t + 1) 95 64199 (by omega) (by omega) (by omega)

theorem mod_80135_11991 (n : Nat) (hn : 2 ≤ n) (h : n % 80135 = 11991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80135 * t + 11991 := ⟨n / 80135, by omega⟩
  exact keyI _ 31 517 2 (274 * t + 41) 274 (by omega) (by omega) (by omega)

theorem mod_80135_79861 (n : Nat) (hn : 2 ≤ n) (h : n % 80135 = 79861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80135 * t + 79861 := ⟨n / 80135, by omega⟩
  exact key _ (16027 * t + 16027) 274 (2) 31 517 ((80135 * t + 79861) * (517 * t + 517)) ((80135 * t + 79861) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_80155_77861 (n : Nat) (hn : 2 ≤ n) (h : n % 80155 = 77861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80155 * t + 77861 := ⟨n / 80155, by omega⟩
  exact keyI _ (594 * t + 577) 17 (1 * t + 1) 943 594 (by omega) (by omega) (by omega)

theorem mod_80155_79561 (n : Nat) (hn : 2 ≤ n) (h : n % 80155 = 79561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80155 * t + 79561 := ⟨n / 80155, by omega⟩
  exact keyI _ (2294 * t + 2277) 17 (1 * t + 1) 943 2294 (by omega) (by omega) (by omega)

theorem mod_80290_18341 (n : Nat) (hn : 2 ≤ n) (h : n % 80290 = 18341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80290 * t + 18341 := ⟨n / 80290, by omega⟩
  exact key _ (16058 * t + 3720) 259 (80290 * t * t + 36941 * t + 4249) 31 ((259 * t + 60) * (80290 * t + 18341)) ((80290 * t + 18341) * (518 * t + 120)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_80290_70421 (n : Nat) (hn : 2 ≤ n) (h : n % 80290 = 70421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80290 * t + 70421 := ⟨n / 80290, by omega⟩
  exact key _ (16058 * t + 14136) 259 (1 * t + 1) 31 (259 * t + 228) ((80290 * t + 70421) * (518 * t + 456)) (62 * (80290 * t + 70421))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_80910_24121 (n : Nat) (hn : 2 ≤ n) (h : n % 80910 = 24121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80910 * t + 24121 := ⟨n / 80910, by omega⟩
  exact key _ (16182 * t + 5004) 899 (80910 * t * t + 49141 * t + 7459) 3 ((899 * t + 278) * (80910 * t + 24121)) ((80910 * t + 24121) * (5394 * t + 1668)) 18
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_80910_76681 (n : Nat) (hn : 2 ≤ n) (h : n % 80910 = 76681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 80910 * t + 76681 := ⟨n / 80910, by omega⟩
  exact keyI _ (3329 * t + 3155) 174 (1 * t + 1) 93 3329 (by omega) (by omega) (by omega)

theorem mod_81075_56101 (n : Nat) (hn : 2 ≤ n) (h : n % 81075 = 56101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 81075 * t + 56101 := ⟨n / 81075, by omega⟩
  exact keyI _ (224 * t + 155) 69 (1 * t + 1) 235 224 (by omega) (by omega) (by omega)

theorem mod_81270_44101 (n : Nat) (hn : 2 ≤ n) (h : n % 81270 = 44101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 81270 * t + 44101 := ⟨n / 81270, by omega⟩
  exact key _ (16254 * t + 8858) 189 (1 * t + 1) 86 (189 * t + 103) ((81270 * t + 44101) * (189 * t + 103)) (86 * (81270 * t + 44101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_81270_71191 (n : Nat) (hn : 2 ≤ n) (h : n % 81270 = 71191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 81270 * t + 71191 := ⟨n / 81270, by omega⟩
  exact key _ (16254 * t + 14276) 189 (81270 * t * t + 142571 * t + 62528) 86 ((189 * t + 166) * (81270 * t + 71191)) ((81270 * t + 71191) * (189 * t + 166)) 86
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_82615_38026 (n : Nat) (hn : 2 ≤ n) (h : n % 82615 = 38026) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 82615 * t + 38026 := ⟨n / 82615, by omega⟩
  exact keyI _ (30614 * t + 14091) 16523 (1 * t + 1) 1 30614 (by omega) (by omega) (by omega)

theorem mod_82615_52001 (n : Nat) (hn : 2 ≤ n) (h : n % 82615 = 52001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 82615 * t + 52001 := ⟨n / 82615, by omega⟩
  exact keyI _ (44589 * t + 28066) 16523 (1 * t + 1) 1 44589 (by omega) (by omega) (by omega)

theorem mod_83230_29891 (n : Nat) (hn : 2 ≤ n) (h : n % 83230 = 29891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 83230 * t + 29891 := ⟨n / 83230, by omega⟩
  exact key _ (16646 * t + 6216) 1189 (83230 * t * t + 60971 * t + 11162) 14 ((1189 * t + 444) * (83230 * t + 29891)) ((83230 * t + 29891) * (1189 * t + 444)) 14
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_83230_67201 (n : Nat) (hn : 2 ≤ n) (h : n % 83230 = 67201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 83230 * t + 67201 := ⟨n / 83230, by omega⟩
  exact key _ (16646 * t + 13678) 1189 (83230 * t * t + 135591 * t + 55219) 14 ((1189 * t + 977) * (83230 * t + 67201)) ((83230 * t + 67201) * (1189 * t + 977)) 14
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_83435_25646 (n : Nat) (hn : 2 ≤ n) (h : n % 83435 = 25646) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 83435 * t + 25646 := ⟨n / 83435, by omega⟩
  exact keyI _ 37 451 2 (244 * t + 75) 244 (by omega) (by omega) (by omega)

theorem mod_83545_81971 (n : Nat) (hn : 2 ≤ n) (h : n % 83545 = 81971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 83545 * t + 81971 := ⟨n / 83545, by omega⟩
  exact key _ (16709 * t + 16698) 1519 (1 * t + 1) 1 (1519 * t + 1518) ((83545 * t + 81971) * (16709 * t + 16698)) (11 * (83545 * t + 81971))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_84870_64981 (n : Nat) (hn : 2 ≤ n) (h : n % 84870 = 64981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 84870 * t + 64981 := ⟨n / 84870, by omega⟩
  exact key _ (16974 * t + 13079) 414 (84870 * t * t + 130376 * t + 50070) 41 ((414 * t + 319) * (84870 * t + 64981)) ((84870 * t + 64981) * (414 * t + 319)) 41
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_85690_73341 (n : Nat) (hn : 2 ≤ n) (h : n % 85690 = 73341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 85690 * t + 73341 := ⟨n / 85690, by omega⟩
  exact keyI _ (569 * t + 487) 82 (1 * t + 1) 209 569 (by omega) (by omega) (by omega)

theorem mod_85690_85121 (n : Nat) (hn : 2 ≤ n) (h : n % 85690 = 85121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 85690 * t + 85121 := ⟨n / 85690, by omega⟩
  exact keyI _ (12349 * t + 12267) 82 (1 * t + 1) 209 12349 (by omega) (by omega) (by omega)

theorem mod_86950_57501 (n : Nat) (hn : 2 ≤ n) (h : n % 86950 = 57501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 86950 * t + 57501 := ⟨n / 86950, by omega⟩
  exact key _ (17390 * t + 11515) 74 (86950 * t * t + 115076 * t + 38075) 1 ((74 * t + 49) * (86950 * t + 57501)) ((86950 * t + 57501) * (17390 * t + 11515)) 235
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_86950_81001 (n : Nat) (hn : 2 ≤ n) (h : n % 86950 = 81001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 86950 * t + 81001 := ⟨n / 86950, by omega⟩
  exact key _ (17390 * t + 16215) 74 (1 * t + 1) 5 (74 * t + 69) ((86950 * t + 81001) * (3478 * t + 3243)) (235 * (86950 * t + 81001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_87420_63001 (n : Nat) (hn : 2 ≤ n) (h : n % 87420 = 63001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 87420 * t + 63001 := ⟨n / 87420, by omega⟩
  exact keyI _ (179 * t + 129) 2914 (1 * t + 17) 6 179 (by omega) (by omega) (by omega)

theorem mod_87420_87241 (n : Nat) (hn : 2 ≤ n) (h : n % 87420 = 87241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 87420 * t + 87241 := ⟨n / 87420, by omega⟩
  exact keyI _ (1423139 * t + 1420225) 2914 (1 * t + 1) 6 1423139 (by omega) (by omega) (by omega)

theorem mod_87420_87301 (n : Nat) (hn : 2 ≤ n) (h : n % 87420 = 87301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 87420 * t + 87301 := ⟨n / 87420, by omega⟩
  exact key _ (17484 * t + 17484) 119 (5) 31 564 ((87420 * t + 87301) * (564 * t + 564)) ((87420 * t + 87301) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_88319_33111 (n : Nat) (hn : 2 ≤ n) (h : n % 88319 = 33111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88319 * t + 33111 := ⟨n / 88319, by omega⟩
  exact keyII _ (8 * t + 3) 69 8 32 (1 * t + 9) (by omega) (by omega) (by omega)

theorem mod_88319_78079 (n : Nat) (hn : 2 ≤ n) (h : n % 88319 = 78079) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88319 * t + 78079 := ⟨n / 88319, by omega⟩
  exact keyII _ (69 * t + 61) 8 69 32 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_88504_87933 (n : Nat) (hn : 2 ≤ n) (h : n % 88504 = 87933) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88504 * t + 87933 := ⟨n / 88504, by omega⟩
  exact keyII _ (1 * t + 1) 571 1 31 (1 * t + 572) (by omega) (by omega) (by omega)

theorem mod_88504_88349 (n : Nat) (hn : 2 ≤ n) (h : n % 88504 = 88349) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88504 * t + 88349 := ⟨n / 88504, by omega⟩
  exact keyII _ (571 * t + 570) 1 571 31 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_88660_68121 (n : Nat) (hn : 2 ≤ n) (h : n % 88660 = 68121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88660 * t + 68121 := ⟨n / 88660, by omega⟩
  exact keyI _ (259 * t + 199) 8866 (1 * t + 35) 2 259 (by omega) (by omega) (by omega)

theorem mod_88660_88401 (n : Nat) (hn : 2 ≤ n) (h : n % 88660 = 88401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 88660 * t + 88401 := ⟨n / 88660, by omega⟩
  exact keyI _ (3034979 * t + 3026113) 8866 (1 * t + 1) 2 3034979 (by omega) (by omega) (by omega)

theorem mod_89010_36001 (n : Nat) (hn : 2 ≤ n) (h : n % 89010 = 36001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89010 * t + 36001 := ⟨n / 89010, by omega⟩
  exact key _ (17802 * t + 7398) 989 (89010 * t * t + 72991 * t + 14961) 18 ((989 * t + 411) * (89010 * t + 36001)) ((89010 * t + 36001) * (989 * t + 411)) 18
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_89175_24826 (n : Nat) (hn : 2 ≤ n) (h : n % 89175 = 24826) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89175 * t + 24826 := ⟨n / 89175, by omega⟩
  exact keyI _ (449 * t + 125) 17835 (1 * t + 40) 1 449 (by omega) (by omega) (by omega)

theorem mod_89175_88726 (n : Nat) (hn : 2 ≤ n) (h : n % 89175 = 88726) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89175 * t + 88726 := ⟨n / 89175, by omega⟩
  exact keyI _ (3542174 * t + 3524339) 17835 (1 * t + 1) 1 3542174 (by omega) (by omega) (by omega)

theorem mod_89355_21946 (n : Nat) (hn : 2 ≤ n) (h : n % 89355 = 21946) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89355 * t + 21946 := ⟨n / 89355, by omega⟩
  exact key _ (17871 * t + 4403) 69 (89355 * t * t + 43961 * t + 5407) 1 ((69 * t + 17) * (89355 * t + 21946)) ((89355 * t + 21946) * (17871 * t + 4403)) 259
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_89870_82831 (n : Nat) (hn : 2 ≤ n) (h : n % 89870 = 82831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89870 * t + 82831 := ⟨n / 89870, by omega⟩
  exact keyI _ (549 * t + 506) 43 (1 * t + 1) 418 549 (by omega) (by omega) (by omega)

theorem mod_89870_89321 (n : Nat) (hn : 2 ≤ n) (h : n % 89870 = 89321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 89870 * t + 89321 := ⟨n / 89870, by omega⟩
  exact keyI _ (7039 * t + 6996) 43 (1 * t + 1) 418 7039 (by omega) (by omega) (by omega)

theorem mod_90475_64681 (n : Nat) (hn : 2 ≤ n) (h : n % 90475 = 64681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 90475 * t + 64681 := ⟨n / 90475, by omega⟩
  exact keyI _ (1154 * t + 825) 329 (1 * t + 1) 55 1154 (by omega) (by omega) (by omega)

theorem mod_90475_89321 (n : Nat) (hn : 2 ≤ n) (h : n % 90475 = 89321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 90475 * t + 89321 := ⟨n / 90475, by omega⟩
  exact keyI _ (25794 * t + 25465) 329 (1 * t + 1) 55 25794 (by omega) (by omega) (by omega)

theorem mod_93480_23581 (n : Nat) (hn : 2 ≤ n) (h : n % 93480 = 23581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 93480 * t + 23581 := ⟨n / 93480, by omega⟩
  exact key _ (18696 * t + 4872) 779 (93480 * t * t + 47941 * t + 6145) 12 ((779 * t + 203) * (93480 * t + 23581)) ((93480 * t + 23581) * (1558 * t + 406)) 24
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_93610_71281 (n : Nat) (hn : 2 ≤ n) (h : n % 93610 = 71281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 93610 * t + 71281 := ⟨n / 93610, by omega⟩
  exact keyI _ 74 253 3 (109 * t + 83) 109 (by omega) (by omega) (by omega)

theorem mod_93610_92921 (n : Nat) (hn : 2 ≤ n) (h : n % 93610 = 92921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 93610 * t + 92921 := ⟨n / 93610, by omega⟩
  exact keyI _ (2989 * t + 2967) 22 (1 * t + 1) 851 2989 (by omega) (by omega) (by omega)

theorem mod_93610_93501 (n : Nat) (hn : 2 ≤ n) (h : n % 93610 = 93501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 93610 * t + 93501 := ⟨n / 93610, by omega⟩
  exact key _ (18722 * t + 18722) 109 (3) 74 253 ((93610 * t + 93501) * (253 * t + 253)) ((93610 * t + 93501) * (74 * t + 74))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_94350_41821 (n : Nat) (hn : 2 ≤ n) (h : n % 94350 = 41821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94350 * t + 41821 := ⟨n / 94350, by omega⟩
  exact key _ (18870 * t + 8490) 629 (300 * t + 133) 15 (2 * (94350 * t + 41821)) ((94350 * t + 41821) * (1258 * t + 566)) (9435 * t + 4245)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_94350_59671 (n : Nat) (hn : 2 ≤ n) (h : n % 94350 = 59671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94350 * t + 59671 := ⟨n / 94350, by omega⟩
  exact key _ (18870 * t + 12060) 629 (2250 * t + 1423) 2 (15 * (94350 * t + 59671)) ((94350 * t + 59671) * (9435 * t + 6030)) (1258 * t + 804)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_94350_92821 (n : Nat) (hn : 2 ≤ n) (h : n % 94350 = 92821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 94350 * t + 92821 := ⟨n / 94350, by omega⟩
  exact key _ (18870 * t + 18690) 629 (1 * t + 1) 6 (629 * t + 623) ((94350 * t + 92821) * (3145 * t + 3115)) (30 * (94350 * t + 92821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_95325_61426 (n : Nat) (hn : 2 ≤ n) (h : n % 95325 = 61426) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95325 * t + 61426 := ⟨n / 95325, by omega⟩
  exact keyI _ 3 6355 17 (374 * t + 241) 374 (by omega) (by omega) (by omega)

theorem mod_95410_5531 (n : Nat) (hn : 2 ≤ n) (h : n % 95410 = 5531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95410 * t + 5531 := ⟨n / 95410, by omega⟩
  exact keyI _ (69 * t + 4) 203 (1 * t + 3) 94 69 (by omega) (by omega) (by omega)

theorem mod_95410_95341 (n : Nat) (hn : 2 ≤ n) (h : n % 95410 = 95341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 95410 * t + 95341 := ⟨n / 95410, by omega⟩
  exact keyI _ (280699 * t + 280496) 203 (1 * t + 1) 94 280699 (by omega) (by omega) (by omega)

theorem mod_96350_92471 (n : Nat) (hn : 2 ≤ n) (h : n % 96350 = 92471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 96350 * t + 92471 := ⟨n / 96350, by omega⟩
  exact key _ (19270 * t + 19265) 3854 (1 * t + 1) 1 (3854 * t + 3853) ((96350 * t + 92471) * (19270 * t + 19265)) (5 * (96350 * t + 92471))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_97495_85596 (n : Nat) (hn : 2 ≤ n) (h : n % 97495 = 85596) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 97495 * t + 85596 := ⟨n / 97495, by omega⟩
  exact keyI _ (254 * t + 223) 31 (1 * t + 1) 629 254 (by omega) (by omega) (by omega)

theorem mod_97495_97241 (n : Nat) (hn : 2 ≤ n) (h : n % 97495 = 97241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 97495 * t + 97241 := ⟨n / 97495, by omega⟩
  exact keyI _ (11899 * t + 11868) 31 (1 * t + 1) 629 11899 (by omega) (by omega) (by omega)

theorem mod_97650_93871 (n : Nat) (hn : 2 ≤ n) (h : n % 97650 = 93871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 97650 * t + 93871 := ⟨n / 97650, by omega⟩
  exact key _ (19530 * t + 18830) 279 (1 * t + 1) 10 (279 * t + 269) ((97650 * t + 93871) * (1953 * t + 1883)) (70 * (97650 * t + 93871))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_98230_13491 (n : Nat) (hn : 2 ≤ n) (h : n % 98230 = 13491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 98230 * t + 13491 := ⟨n / 98230, by omega⟩
  exact key _ (19646 * t + 2717) 94 (98230 * t * t + 27076 * t + 1868) 209 ((94 * t + 13) * (98230 * t + 13491)) ((98230 * t + 13491) * (94 * t + 13)) 209
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_98230_40661 (n : Nat) (hn : 2 ≤ n) (h : n % 98230 = 40661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 98230 * t + 40661 := ⟨n / 98230, by omega⟩
  exact key _ (19646 * t + 8151) 94 (98230 * t * t + 81416 * t + 16870) 1 ((94 * t + 39) * (98230 * t + 40661)) ((98230 * t + 40661) * (19646 * t + 8151)) 209
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_98230_86641 (n : Nat) (hn : 2 ≤ n) (h : n % 98230 = 86641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 98230 * t + 86641 := ⟨n / 98230, by omega⟩
  exact key _ (19646 * t + 17347) 94 (1 * t + 1) 11 (94 * t + 83) ((98230 * t + 86641) * (1786 * t + 1577)) (209 * (98230 * t + 86641))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_98230_97091 (n : Nat) (hn : 2 ≤ n) (h : n % 98230 = 97091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 98230 * t + 97091 := ⟨n / 98230, by omega⟩
  exact key _ (19646 * t + 19437) 94 (1 * t + 1) 1 (94 * t + 93) ((98230 * t + 97091) * (19646 * t + 19437)) (209 * (98230 * t + 97091))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_98890_97881 (n : Nat) (hn : 2 ≤ n) (h : n % 98890 = 97881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 98890 * t + 97881 := ⟨n / 98890, by omega⟩
  exact key _ (19778 * t + 19756) 899 (1 * t + 1) 1 (899 * t + 898) ((98890 * t + 97881) * (19778 * t + 19756)) (22 * (98890 * t + 97881))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_100204_98489 (n : Nat) (hn : 2 ≤ n) (h : n % 100204 = 98489) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 100204 * t + 98489 := ⟨n / 100204, by omega⟩
  exact keyII _ (409 * t + 402) 7 409 7 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_101050_45471 (n : Nat) (hn : 2 ≤ n) (h : n % 101050 = 45471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101050 * t + 45471 := ⟨n / 101050, by omega⟩
  exact keyI _ 2 10105 3 (3369 * t + 1516) 3369 (by omega) (by omega) (by omega)

theorem mod_101065_16831 (n : Nat) (hn : 2 ≤ n) (h : n % 101065 = 16831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101065 * t + 16831 := ⟨n / 101065, by omega⟩
  exact key _ (20213 * t + 3604) 1189 (101065 * t * t + 34851 * t + 3001) 17 ((1189 * t + 212) * (101065 * t + 16831)) ((101065 * t + 16831) * (1189 * t + 212)) 17
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_101065_62136 (n : Nat) (hn : 2 ≤ n) (h : n % 101065 = 62136) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101065 * t + 62136 := ⟨n / 101065, by omega⟩
  exact key _ (20213 * t + 12665) 1189 (101065 * t * t + 125461 * t + 38933) 17 ((1189 * t + 745) * (101065 * t + 62136)) ((101065 * t + 62136) * (1189 * t + 745)) 17
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_101065_75566 (n : Nat) (hn : 2 ≤ n) (h : n % 101065 = 75566) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101065 * t + 75566 := ⟨n / 101065, by omega⟩
  exact keyI _ (1954 * t + 1461) 493 (1 * t + 1) 41 1954 (by omega) (by omega) (by omega)

theorem mod_101065_99111 (n : Nat) (hn : 2 ≤ n) (h : n % 101065 = 99111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101065 * t + 99111 := ⟨n / 101065, by omega⟩
  exact keyI _ (25499 * t + 25006) 493 (1 * t + 1) 41 25499 (by omega) (by omega) (by omega)

theorem mod_101270_74101 (n : Nat) (hn : 2 ≤ n) (h : n % 101270 = 74101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 101270 * t + 74101 := ⟨n / 101270, by omega⟩
  exact key _ (20254 * t + 14976) 779 (101270 * t * t + 148981 * t + 54791) 13 ((779 * t + 576) * (101270 * t + 74101)) ((101270 * t + 74101) * (1558 * t + 1152)) 26
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_102225_80776 (n : Nat) (hn : 2 ≤ n) (h : n % 102225 = 80776) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 102225 * t + 80776 := ⟨n / 102225, by omega⟩
  exact keyI _ (224 * t + 177) 47 (1 * t + 1) 435 224 (by omega) (by omega) (by omega)

theorem mod_102225_94381 (n : Nat) (hn : 2 ≤ n) (h : n % 102225 = 94381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 102225 * t + 94381 := ⟨n / 102225, by omega⟩
  exact keyI _ (404 * t + 373) 435 (1 * t + 2) 47 404 (by omega) (by omega) (by omega)

theorem mod_102225_102001 (n : Nat) (hn : 2 ≤ n) (h : n % 102225 = 102001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 102225 * t + 102001 := ⟨n / 102225, by omega⟩
  exact keyI _ (21449 * t + 21402) 47 (1 * t + 1) 435 21449 (by omega) (by omega) (by omega)

theorem mod_104340_31081 (n : Nat) (hn : 2 ≤ n) (h : n % 104340 = 31081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 104340 * t + 31081 := ⟨n / 104340, by omega⟩
  exact keyI _ (2219 * t + 661) 10434 (1 * t + 5) 2 2219 (by omega) (by omega) (by omega)

theorem mod_104340_102121 (n : Nat) (hn : 2 ≤ n) (h : n % 104340 = 102121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 104340 * t + 102121 := ⟨n / 104340, by omega⟩
  exact keyI _ (490619 * t + 480185) 10434 (1 * t + 1) 2 490619 (by omega) (by omega) (by omega)

theorem mod_105450_78301 (n : Nat) (hn : 2 ≤ n) (h : n % 105450 = 78301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105450 * t + 78301 := ⟨n / 105450, by omega⟩
  exact key _ (21090 * t + 15675) 74 (1 * t + 1) 19 (74 * t + 55) ((105450 * t + 78301) * (1110 * t + 825)) (285 * (105450 * t + 78301))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_105524_45081 (n : Nat) (hn : 2 ≤ n) (h : n % 105524 = 45081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105524 * t + 45081 := ⟨n / 105524, by omega⟩
  exact keyII _ (7 * t + 3) 1005 7 3 (1 * t + 144) (by omega) (by omega) (by omega)

theorem mod_105524_104789 (n : Nat) (hn : 2 ≤ n) (h : n % 105524 = 104789) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105524 * t + 104789 := ⟨n / 105524, by omega⟩
  exact keyII _ (1005 * t + 998) 7 1005 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_105780_58321 (n : Nat) (hn : 2 ≤ n) (h : n % 105780 = 58321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105780 * t + 58321 := ⟨n / 105780, by omega⟩
  exact keyI _ (7859 * t + 4333) 3526 (1 * t + 1) 6 7859 (by omega) (by omega) (by omega)

theorem mod_105780_97921 (n : Nat) (hn : 2 ≤ n) (h : n % 105780 = 97921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105780 * t + 97921 := ⟨n / 105780, by omega⟩
  exact keyI _ (47459 * t + 43933) 3526 (1 * t + 1) 6 47459 (by omega) (by omega) (by omega)

theorem mod_105985_11991 (n : Nat) (hn : 2 ≤ n) (h : n % 105985 = 11991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105985 * t + 11991 := ⟨n / 105985, by omega⟩
  exact keyI _ (274 * t + 31) 517 (1 * t + 2) 41 274 (by omega) (by omega) (by omega)

theorem mod_105985_105711 (n : Nat) (hn : 2 ≤ n) (h : n % 105985 = 105711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 105985 * t + 105711 := ⟨n / 105985, by omega⟩
  exact keyI _ (199979 * t + 199462) 517 (1 * t + 1) 41 199979 (by omega) (by omega) (by omega)

theorem mod_106210_42381 (n : Nat) (hn : 2 ≤ n) (h : n % 106210 = 42381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 106210 * t + 42381 := ⟨n / 106210, by omega⟩
  exact key _ (21242 * t + 8588) 559 (7220 * t + 2881) 1 (38 * (106210 * t + 42381)) ((106210 * t + 42381) * (21242 * t + 8588)) (559 * t + 226)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_106210_84371 (n : Nat) (hn : 2 ≤ n) (h : n % 106210 = 84371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 106210 * t + 84371 := ⟨n / 106210, by omega⟩
  exact key _ (21242 * t + 16986) 559 (190 * t + 151) (1 * (106210 * t + 84371)) 38 (21242 * t + 16986) ((106210 * t + 84371) * (559 * t + 447))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_106425_88471 (n : Nat) (hn : 2 ≤ n) (h : n % 106425 = 88471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 106425 * t + 88471 := ⟨n / 106425, by omega⟩
  exact keyI _ (2294 * t + 1907) 387 (1 * t + 1) 55 2294 (by omega) (by omega) (by omega)

theorem mod_106425_104131 (n : Nat) (hn : 2 ≤ n) (h : n % 106425 = 104131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 106425 * t + 104131 := ⟨n / 106425, by omega⟩
  exact keyI _ (17954 * t + 17567) 387 (1 * t + 1) 55 17954 (by omega) (by omega) (by omega)

theorem mod_107010_61111 (n : Nat) (hn : 2 ≤ n) (h : n % 107010 = 61111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107010 * t + 61111 := ⟨n / 107010, by omega⟩
  exact key _ (21402 * t + 12296) 369 (107010 * t * t + 122591 * t + 35110) 58 ((369 * t + 212) * (107010 * t + 61111)) ((107010 * t + 61111) * (369 * t + 212)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_107010_89821 (n : Nat) (hn : 2 ≤ n) (h : n % 107010 = 89821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107010 * t + 89821 := ⟨n / 107010, by omega⟩
  exact key _ (21402 * t + 18038) 369 (1 * t + 1) 58 (369 * t + 311) ((107010 * t + 89821) * (369 * t + 311)) (58 * (107010 * t + 89821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_107010_97471 (n : Nat) (hn : 2 ≤ n) (h : n % 107010 = 97471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107010 * t + 97471 := ⟨n / 107010, by omega⟩
  exact keyI _ (8279 * t + 7541) 738 (1 * t + 1) 29 8279 (by omega) (by omega) (by omega)

theorem mod_107010_98731 (n : Nat) (hn : 2 ≤ n) (h : n % 107010 = 98731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107010 * t + 98731 := ⟨n / 107010, by omega⟩
  exact keyI _ (9539 * t + 8801) 738 (1 * t + 1) 29 9539 (by omega) (by omega) (by omega)

theorem mod_107865_48196 (n : Nat) (hn : 2 ≤ n) (h : n % 107865 = 48196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107865 * t + 48196 := ⟨n / 107865, by omega⟩
  exact keyI _ (2294 * t + 1025) 1269 (1 * t + 1) 17 2294 (by omega) (by omega) (by omega)

theorem mod_107865_105571 (n : Nat) (hn : 2 ≤ n) (h : n % 107865 = 105571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 107865 * t + 105571 := ⟨n / 107865, by omega⟩
  exact keyI _ (59669 * t + 58400) 1269 (1 * t + 1) 17 59669 (by omega) (by omega) (by omega)

theorem mod_108965_44366 (n : Nat) (hn : 2 ≤ n) (h : n % 108965 = 44366) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 108965 * t + 44366 := ⟨n / 108965, by omega⟩
  exact key _ (21793 * t + 8991) 589 (6845 * t + 2787) 1 (37 * (108965 * t + 44366)) ((108965 * t + 44366) * (21793 * t + 8991)) (589 * t + 243)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_108965_62311 (n : Nat) (hn : 2 ≤ n) (h : n % 108965 = 62311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 108965 * t + 62311 := ⟨n / 108965, by omega⟩
  exact key _ (21793 * t + 12580) 589 (108965 * t * t + 125211 * t + 35969) 1 ((589 * t + 340) * (108965 * t + 62311)) ((108965 * t + 62311) * (21793 * t + 12580)) 37
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_108965_75526 (n : Nat) (hn : 2 ≤ n) (h : n % 108965 = 75526) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 108965 * t + 75526 := ⟨n / 108965, by omega⟩
  exact keyI _ (189 * t + 131) 21793 (1 * t + 116) 1 189 (by omega) (by omega) (by omega)

theorem mod_108965_86546 (n : Nat) (hn : 2 ≤ n) (h : n % 108965 = 86546) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 108965 * t + 86546 := ⟨n / 108965, by omega⟩
  exact key _ (21793 * t + 17427) 589 (185 * t + 147) 37 (1 * (108965 * t + 86546)) ((108965 * t + 86546) * (589 * t + 471)) (21793 * t + 17427)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_108965_108776 (n : Nat) (hn : 2 ≤ n) (h : n % 108965 = 108776) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 108965 * t + 108776 := ⟨n / 108965, by omega⟩
  exact keyI _ (12564414 * t + 12542621) 21793 (1 * t + 1) 1 12564414 (by omega) (by omega) (by omega)

theorem mod_109980_70201 (n : Nat) (hn : 2 ≤ n) (h : n % 109980 = 70201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 109980 * t + 70201 := ⟨n / 109980, by omega⟩
  exact keyI _ (2339 * t + 1493) 846 (1 * t + 1) 26 2339 (by omega) (by omega) (by omega)

theorem mod_109980_107641 (n : Nat) (hn : 2 ≤ n) (h : n % 109980 = 107641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 109980 * t + 107641 := ⟨n / 109980, by omega⟩
  exact keyI _ (39779 * t + 38933) 846 (1 * t + 1) 26 39779 (by omega) (by omega) (by omega)

theorem mod_111860_80921 (n : Nat) (hn : 2 ≤ n) (h : n % 111860 = 80921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 111860 * t + 80921 := ⟨n / 111860, by omega⟩
  exact keyI _ (2379 * t + 1721) 658 (1 * t + 1) 34 2379 (by omega) (by omega) (by omega)

end FiveOverN
