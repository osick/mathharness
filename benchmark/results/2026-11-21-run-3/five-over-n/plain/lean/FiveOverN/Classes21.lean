import FiveOverN.Key

namespace FiveOverN

theorem mod_22951470_22727221 (n : Nat) (hn : 2 ≤ n) (h : n % 22951470 = 22727221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 22951470 * t + 22727221 := ⟨n / 22951470, by omega⟩
  exact key _ (4590294 * t + 4546088) 3219 (1 * t + 1) 31 (3219 * t + 3188) ((22951470 * t + 22727221) * (148074 * t + 146648)) (1426 * (22951470 * t + 22727221))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23180870_22835891 (n : Nat) (hn : 2 ≤ n) (h : n % 23180870 = 22835891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23180870 * t + 22835891 := ⟨n / 23180870, by omega⟩
  exact key _ (4636174 * t + 4567761) 2914 (1 * t + 1) 43 (2914 * t + 2871) ((23180870 * t + 22835891) * (107818 * t + 106227)) (1591 * (23180870 * t + 22835891))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23221170_22298221 (n : Nat) (hn : 2 ≤ n) (h : n % 23221170 = 22298221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23221170 * t + 22298221 := ⟨n / 23221170, by omega⟩
  exact keyI _ (16379 * t + 15728) 651 (1 * t + 1) 7134 16379 (by omega) (by omega) (by omega)

theorem mod_23450415_10530046 (n : Nat) (hn : 2 ≤ n) (h : n % 23450415 = 10530046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23450415 * t + 10530046 := ⟨n / 23450415, by omega⟩
  exact key _ (4690083 * t + 2106357) 1739 (1 * t + 2) 2697 (1739 * t + 781) ((23450415 * t + 10530046) * (1739 * t + 781)) (2697 * (23450415 * t + 10530046))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23450415_22275481 (n : Nat) (hn : 2 ≤ n) (h : n % 23450415 = 22275481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23450415 * t + 22275481 := ⟨n / 23450415, by omega⟩
  exact key _ (4690083 * t + 4455444) 1739 (1 * t + 1) 87 (1739 * t + 1652) ((23450415 * t + 22275481) * (53909 * t + 51212)) (2697 * (23450415 * t + 22275481))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23528670_22418191 (n : Nat) (hn : 2 ≤ n) (h : n % 23528670 = 22418191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23528670 * t + 22418191 := ⟨n / 23528670, by omega⟩
  exact keyI _ (40829 * t + 38902) 1927 (1 * t + 1) 2442 40829 (by omega) (by omega) (by omega)

theorem mod_23742900_18348481 (n : Nat) (hn : 2 ≤ n) (h : n % 23742900 = 18348481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23742900 * t + 18348481 := ⟨n / 23742900, by omega⟩
  exact keyI _ 620 7659 1 (8279 * t + 6398) 8279 (by omega) (by omega) (by omega)

theorem mod_23783045_23781616 (n : Nat) (hn : 2 ≤ n) (h : n % 23783045 = 23781616) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23783045 * t + 23781616 := ⟨n / 23783045, by omega⟩
  exact key _ (4756609 * t + 4756609) 1429 (10) 341 13949 ((23783045 * t + 23781616) * (13949 * t + 13949)) ((23783045 * t + 23781616) * (341 * t + 341))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23798450_1129571 (n : Nat) (hn : 2 ≤ n) (h : n % 23798450 = 1129571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23798450 * t + 1129571 := ⟨n / 23798450, by omega⟩
  exact key _ (4759690 * t + 226070) 779 (23798450 * t * t + 2259921 * t + 53651) 2 ((779 * t + 37) * (23798450 * t + 1129571)) ((23798450 * t + 1129571) * (2379845 * t + 113035)) 6110
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23798450_17596021 (n : Nat) (hn : 2 ≤ n) (h : n % 23798450 = 17596021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23798450 * t + 17596021 := ⟨n / 23798450, by omega⟩
  exact key _ (4759690 * t + 3519360) 779 (23798450 * t * t + 35192821 * t + 13010669) 3055 ((779 * t + 576) * (23798450 * t + 17596021)) ((23798450 * t + 17596021) * (1558 * t + 1152)) 6110
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23907510_23447161 (n : Nat) (hn : 2 ≤ n) (h : n % 23907510 = 23447161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23907510 * t + 23447161 := ⟨n / 23907510, by omega⟩
  exact key _ (4781502 * t + 4690728) 6479 (1 * t + 1) 123 (6479 * t + 6356) ((23907510 * t + 23447161) * (38874 * t + 38136)) (738 * (23907510 * t + 23447161))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_5528401 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 5528401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 5528401 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 1106139) 2294 (23983770 * t * t + 11059096 * t + 1274858) 123 ((2294 * t + 529) * (23983770 * t + 5528401)) ((23983770 * t + 5528401) * (38998 * t + 8993)) 2091
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_7870321 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 7870321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 7870321 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 1574523) 2294 (23983770 * t * t + 15742936 * t + 2583414) 3 ((2294 * t + 753) * (23983770 * t + 7870321)) ((23983770 * t + 7870321) * (1598918 * t + 524841)) 2091
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_13239601 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 13239601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 13239601 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 2656563) 43214 (23983770 * t * t + 26522416 * t + 7332424) 3 ((43214 * t + 23933) * (23983770 * t + 13239601)) ((23983770 * t + 13239601) * (1598918 * t + 885521)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_14786941 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 14786941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 14786941 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 2966031) 43214 (23983770 * t * t + 29617096 * t + 9143376) 3 ((43214 * t + 26721) * (23983770 * t + 14786941)) ((23983770 * t + 14786941) * (1598918 * t + 988677)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_16164451 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 16164451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 16164451 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 3241533) 43214 (23983770 * t * t + 32372116 * t + 10923554) 3 ((43214 * t + 29203) * (23983770 * t + 16164451)) ((23983770 * t + 16164451) * (1598918 * t + 1080511)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_23983770_17711791 (n : Nat) (hn : 2 ≤ n) (h : n % 23983770 = 17711791) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 23983770 * t + 17711791 := ⟨n / 23983770, by omega⟩
  exact key _ (4796754 * t + 3551001) 43214 (23983770 * t * t + 35466796 * t + 13111906) 3 ((43214 * t + 31991) * (23983770 * t + 17711791)) ((23983770 * t + 17711791) * (1598918 * t + 1183667)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24196150_728771 (n : Nat) (hn : 2 ≤ n) (h : n % 24196150 = 728771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24196150 * t + 728771 := ⟨n / 24196150, by omega⟩
  exact key _ (4839230 * t + 148370) 13079 (24196150 * t * t + 1470621 * t + 22344) 5 ((13079 * t + 401) * (24196150 * t + 728771)) ((24196150 * t + 728771) * (967846 * t + 29674)) 370
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24196150_1748121 (n : Nat) (hn : 2 ≤ n) (h : n % 24196150 = 1748121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24196150 * t + 1748121 := ⟨n / 24196150, by omega⟩
  exact key _ (4839230 * t + 352240) 13079 (24196150 * t * t + 3509321 * t + 127243) 5 ((13079 * t + 952) * (24196150 * t + 1748121)) ((24196150 * t + 1748121) * (967846 * t + 70448)) 370
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24196150_2928421 (n : Nat) (hn : 2 ≤ n) (h : n % 24196150 = 2928421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24196150 * t + 2928421 := ⟨n / 24196150, by omega⟩
  exact key _ (4839230 * t + 588300) 13079 (24196150 * t * t + 5869921 * t + 356005) 5 ((13079 * t + 1590) * (24196150 * t + 2928421)) ((24196150 * t + 2928421) * (967846 * t + 117660)) 370
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24196150_24162051 (n : Nat) (hn : 2 ≤ n) (h : n % 24196150 = 24162051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24196150 * t + 24162051 := ⟨n / 24196150, by omega⟩
  exact key _ (4839230 * t + 4839085) 33374 (1 * t + 1) 1 (33374 * t + 33373) ((24196150 * t + 24162051) * (4839230 * t + 4839085)) (145 * (24196150 * t + 24162051))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24196150_24173821 (n : Nat) (hn : 2 ≤ n) (h : n % 24196150 = 24173821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24196150 * t + 24173821 := ⟨n / 24196150, by omega⟩
  exact key _ (4839230 * t + 4837380) 13079 (1 * t + 1) 5 (13079 * t + 13074) ((24196150 * t + 24173821) * (967846 * t + 967476)) (370 * (24196150 * t + 24173821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24259050_22765681 (n : Nat) (hn : 2 ≤ n) (h : n % 24259050 = 22765681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24259050 * t + 22765681 := ⟨n / 24259050, by omega⟩
  exact key _ (4851810 * t + 4553595) 2294 (1 * t + 1) 141 (2294 * t + 2153) ((24259050 * t + 22765681) * (34410 * t + 32295)) (2115 * (24259050 * t + 22765681))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24259050_24098131 (n : Nat) (hn : 2 ≤ n) (h : n % 24259050 = 24098131) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24259050 * t + 24098131 := ⟨n / 24259050, by omega⟩
  exact key _ (4851810 * t + 4820085) 2294 (1 * t + 1) 15 (2294 * t + 2279) ((24259050 * t + 24098131) * (323454 * t + 321339)) (2115 * (24259050 * t + 24098131))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_24295475_24292721 (n : Nat) (hn : 2 ≤ n) (h : n % 24295475 = 24292721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24295475 * t + 24292721 := ⟨n / 24295475, by omega⟩
  exact keyI _ (182410144 * t + 182389467) 20677 (1 * t + 1) 235 182410144 (by omega) (by omega) (by omega)

theorem mod_24312959_24306239 (n : Nat) (hn : 2 ≤ n) (h : n % 24312959 = 24306239) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24312959 * t + 24306239 := ⟨n / 24312959, by omega⟩
  exact keyII _ (3618 * t + 3617) 1 3618 1344 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_24312959_24309341 (n : Nat) (hn : 2 ≤ n) (h : n % 24312959 = 24309341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24312959 * t + 24309341 := ⟨n / 24312959, by omega⟩
  exact keyII _ (1 * t + 1) 3618 1 1344 (1 * t + 3619) (by omega) (by omega) (by omega)

theorem mod_24435180_477541 (n : Nat) (hn : 2 ≤ n) (h : n % 24435180 = 477541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 24435180 * t + 477541 := ⟨n / 24435180, by omega⟩
  exact key _ (4887036 * t + 96320) 4059 (24435180 * t * t + 959141 * t + 9412) 28 ((4059 * t + 80) * (24435180 * t + 477541)) ((24435180 * t + 477541) * (174537 * t + 3440)) 1204
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25089540_25074421 (n : Nat) (hn : 2 ≤ n) (h : n % 25089540 = 25074421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25089540 * t + 25074421 := ⟨n / 25089540, by omega⟩
  exact key _ (5017908 * t + 5016924) 10199 (1 * t + 1) 2 (10199 * t + 10197) ((25089540 * t + 25074421) * (2508954 * t + 2508462)) (492 * (25089540 * t + 25074421))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25307865_24721651 (n : Nat) (hn : 2 ≤ n) (h : n % 25307865 = 24721651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25307865 * t + 24721651 := ⟨n / 25307865, by omega⟩
  exact keyI _ (4274 * t + 4175) 99 (1 * t + 1) 51127 4274 (by omega) (by omega) (by omega)

theorem mod_25348700_12353901 (n : Nat) (hn : 2 ≤ n) (h : n % 25348700 = 12353901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25348700 * t + 12353901 := ⟨n / 25348700, by omega⟩
  exact key _ (5069740 * t + 2474680) 19499 (25348700 * t * t + 24727301 * t + 6030280) 2 ((19499 * t + 9518) * (25348700 * t + 12353901)) ((25348700 * t + 12353901) * (2534870 * t + 1237340)) 260
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25413850_4973501 (n : Nat) (hn : 2 ≤ n) (h : n % 25413850 = 4973501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25413850 * t + 4973501 := ⟨n / 25413850, by omega⟩
  exact key _ (5082770 * t + 999120) 22099 (25413850 * t * t + 9969101 * t + 977641) 115 ((22099 * t + 4344) * (25413850 * t + 4973501)) ((25413850 * t + 4973501) * (44198 * t + 8688)) 230
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25413850_22329301 (n : Nat) (hn : 2 ≤ n) (h : n % 25413850 = 22329301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25413850 * t + 22329301 := ⟨n / 25413850, by omega⟩
  exact key _ (5082770 * t + 4470280) 22099 (25413850 * t * t + 44680701 * t + 19638549) 115 ((22099 * t + 19436) * (25413850 * t + 22329301)) ((25413850 * t + 22329301) * (44198 * t + 38872)) 230
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25427325_23419201 (n : Nat) (hn : 2 ≤ n) (h : n % 25427325 = 23419201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25427325 * t + 23419201 := ⟨n / 25427325, by omega⟩
  exact keyI _ (116024 * t + 106861) 9163 (1 * t + 1) 555 116024 (by omega) (by omega) (by omega)

theorem mod_25427325_25311301 (n : Nat) (hn : 2 ≤ n) (h : n % 25427325 = 25311301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25427325 * t + 25311301 := ⟨n / 25427325, by omega⟩
  exact keyI _ (2008124 * t + 1998961) 9163 (1 * t + 1) 555 2008124 (by omega) (by omega) (by omega)

theorem mod_25612510_589121 (n : Nat) (hn : 2 ≤ n) (h : n % 25612510 = 589121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25612510 * t + 589121 := ⟨n / 25612510, by omega⟩
  exact key _ (5122502 * t + 135488) 88319 (25612510 * t * t + 1266561 * t + 15582) 2 ((88319 * t + 2336) * (25612510 * t + 589121)) ((25612510 * t + 589121) * (2561251 * t + 67744)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25792690_264881 (n : Nat) (hn : 2 ≤ n) (h : n % 25792690 = 264881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25792690 * t + 264881 := ⟨n / 25792690, by omega⟩
  exact key _ (5158538 * t + 54120) 5719 (4068020 * t + 41777) 1 (902 * (25792690 * t + 264881)) ((25792690 * t + 264881) * (5158538 * t + 54120)) (5719 * t + 60)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25792690_20627531 (n : Nat) (hn : 2 ≤ n) (h : n % 25792690 = 20627531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25792690 * t + 20627531 := ⟨n / 25792690, by omega⟩
  exact key _ (5158538 * t + 4126650) 5719 (4510 * t + 3607) 902 (1 * (25792690 * t + 20627531)) ((25792690 * t + 20627531) * (5719 * t + 4575)) (5158538 * t + 4126650)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_25893525_25424071 (n : Nat) (hn : 2 ≤ n) (h : n % 25893525 = 25424071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 25893525 * t + 25424071 := ⟨n / 25893525, by omega⟩
  exact keyI _ (11969 * t + 11752) 217 (1 * t + 1) 23865 11969 (by omega) (by omega) (by omega)

theorem mod_26415410_24978731 (n : Nat) (hn : 2 ≤ n) (h : n % 26415410 = 24978731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26415410 * t + 24978731 := ⟨n / 26415410, by omega⟩
  exact keyI _ (27929 * t + 26410) 1519 (1 * t + 1) 3478 27929 (by omega) (by omega) (by omega)

theorem mod_26476275_2532601 (n : Nat) (hn : 2 ≤ n) (h : n % 26476275 = 2532601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26476275 * t + 2532601 := ⟨n / 26476275, by omega⟩
  exact keyI _ 1363 3885 2 (2624 * t + 251) 2624 (by omega) (by omega) (by omega)

theorem mod_26476275_26473651 (n : Nat) (hn : 2 ≤ n) (h : n % 26476275 = 26473651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26476275 * t + 26473651 := ⟨n / 26476275, by omega⟩
  exact key _ (5295255 * t + 5295255) 2624 (2) 1363 3885 ((26476275 * t + 26473651) * (3885 * t + 3885)) ((26476275 * t + 26473651) * (1363 * t + 1363))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26563900_18513221 (n : Nat) (hn : 2 ≤ n) (h : n % 26563900 = 18513221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26563900 * t + 18513221 := ⟨n / 26563900, by omega⟩
  exact key _ (5312780 * t + 3703940) 6479 (840500 * t + 585771) 4 (205 * (26563900 * t + 18513221)) ((26563900 * t + 18513221) * (1328195 * t + 925985)) (25916 * t + 18068)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26678850_18458881 (n : Nat) (hn : 2 ≤ n) (h : n % 26678850 = 18458881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26678850 * t + 18458881 := ⟨n / 26678850, by omega⟩
  exact key _ (5335770 * t + 3695010) 16169 (26678850 * t * t + 36933931 * t + 12782738) 165 ((16169 * t + 11197) * (26678850 * t + 18458881)) ((26678850 * t + 18458881) * (32338 * t + 22394)) 330
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_26678850_26390431 (n : Nat) (hn : 2 ≤ n) (h : n % 26678850 = 26390431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 26678850 * t + 26390431 := ⟨n / 26678850, by omega⟩
  exact key _ (5335770 * t + 5281320) 16169 (1 * t + 1) 165 (16169 * t + 16004) ((26678850 * t + 26390431) * (32338 * t + 32008)) (330 * (26678850 * t + 26390431))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27005634_24535297 (n : Nat) (hn : 2 ≤ n) (h : n % 27005634 = 24535297) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27005634 * t + 24535297 := ⟨n / 27005634, by omega⟩
  exact keyII _ (1607 * t + 1460) 3361 1607 1 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_27464450_27455481 (n : Nat) (hn : 2 ≤ n) (h : n % 27464450 = 27455481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27464450 * t + 27455481 := ⟨n / 27464450, by omega⟩
  exact keyI _ (8347429 * t + 8344703) 2726 (1 * t + 1) 2015 8347429 (by omega) (by omega) (by omega)

theorem mod_27493590_3533281 (n : Nat) (hn : 2 ≤ n) (h : n % 27493590 = 3533281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27493590 * t + 3533281 := ⟨n / 27493590, by omega⟩
  exact key _ (5498718 * t + 707115) 2294 (27493590 * t * t + 7068856 * t + 454367) 3 ((2294 * t + 295) * (27493590 * t + 3533281)) ((27493590 * t + 3533281) * (1832906 * t + 235705)) 2397
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27493590_21079321 (n : Nat) (hn : 2 ≤ n) (h : n % 27493590 = 21079321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27493590 * t + 21079321 := ⟨n / 27493590, by omega⟩
  exact key _ (5498718 * t + 4216323) 2294 (28728045 * t + 22025777) 1 (2397 * (27493590 * t + 21079321)) ((27493590 * t + 21079321) * (5498718 * t + 4216323)) (2294 * t + 1759)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27493590_21990181 (n : Nat) (hn : 2 ≤ n) (h : n % 27493590 = 21990181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27493590 * t + 21990181 := ⟨n / 27493590, by omega⟩
  exact key _ (5498718 * t + 4398495) 2294 (11985 * t + 9587) 2397 (1 * (27493590 * t + 21990181)) ((27493590 * t + 21990181) * (2294 * t + 1835)) (5498718 * t + 4398495)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27493590_27472681 (n : Nat) (hn : 2 ≤ n) (h : n % 27493590 = 27472681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27493590 * t + 27472681 := ⟨n / 27493590, by omega⟩
  exact key _ (5498718 * t + 5498436) 19499 (1 * t + 1) 1 (19499 * t + 19498) ((27493590 * t + 27472681) * (5498718 * t + 5498436)) (282 * (27493590 * t + 27472681))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27500410_24468781 (n : Nat) (hn : 2 ≤ n) (h : n % 27500410 = 24468781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27500410 * t + 24468781 := ⟨n / 27500410, by omega⟩
  exact keyI _ (375129 * t + 333775) 41354 (1 * t + 1) 133 375129 (by omega) (by omega) (by omega)

theorem mod_27500410_27125281 (n : Nat) (hn : 2 ≤ n) (h : n % 27500410 = 27125281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27500410 * t + 27125281 := ⟨n / 27500410, by omega⟩
  exact keyI _ (3031629 * t + 2990275) 41354 (1 * t + 1) 133 3031629 (by omega) (by omega) (by omega)

theorem mod_27635025_26289151 (n : Nat) (hn : 2 ≤ n) (h : n % 27635025 = 26289151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27635025 * t + 26289151 := ⟨n / 27635025, by omega⟩
  exact keyI _ (542999 * t + 516554) 26445 (1 * t + 1) 209 542999 (by omega) (by omega) (by omega)

theorem mod_27723175_27714081 (n : Nat) (hn : 2 ≤ n) (h : n % 27723175 = 27714081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27723175 * t + 27714081 := ⟨n / 27723175, by omega⟩
  exact keyI _ (456834879 * t + 456685024) 149855 (1 * t + 1) 37 456834879 (by omega) (by omega) (by omega)

theorem mod_27889800_891481 (n : Nat) (hn : 2 ≤ n) (h : n % 27889800 = 891481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27889800 * t + 891481 := ⟨n / 27889800, by omega⟩
  exact key _ (5577960 * t + 178365) 344 (405375 * t + 12967) (5 * (27889800 * t + 891481)) 3243 (1115592 * t + 35673) ((27889800 * t + 891481) * (1720 * t + 55))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_27889800_6728881 (n : Nat) (hn : 2 ≤ n) (h : n % 27889800 = 6728881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 27889800 * t + 6728881 := ⟨n / 27889800, by omega⟩
  exact key _ (5577960 * t + 1345845) 344 (262926225 * t + 63435352) 5 (3243 * (27889800 * t + 6728881)) ((27889800 * t + 6728881) * (1115592 * t + 269169)) (1720 * t + 415)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28134060_11437441 (n : Nat) (hn : 2 ≤ n) (h : n % 28134060 = 11437441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28134060 * t + 11437441 := ⟨n / 28134060, by omega⟩
  exact key _ (5626812 * t + 2288132) 3219 (166060 * t + 67509) 92 (19 * (28134060 * t + 11437441)) ((28134060 * t + 11437441) * (61161 * t + 24871)) (296148 * t + 120428)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28183650_28066351 (n : Nat) (hn : 2 ≤ n) (h : n % 28183650 = 28066351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28183650 * t + 28066351 := ⟨n / 28183650, by omega⟩
  exact keyI _ (661949 * t + 659194) 2755 (1 * t + 1) 2046 661949 (by omega) (by omega) (by omega)

theorem mod_28273550_5660151 (n : Nat) (hn : 2 ≤ n) (h : n % 28273550 = 5660151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28273550 * t + 5660151 := ⟨n / 28273550, by omega⟩
  exact key _ (5654710 * t + 1135930) 19499 (28273550 * t * t + 11339801 * t + 1137023) 10 ((19499 * t + 3917) * (28273550 * t + 5660151)) ((28273550 * t + 5660151) * (565471 * t + 113593)) 290
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28367900_23962181 (n : Nat) (hn : 2 ≤ n) (h : n % 28367900 = 23962181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28367900 * t + 23962181 := ⟨n / 28367900, by omega⟩
  exact keyI _ (44879 * t + 37909) 6970 (1 * t + 1) 814 44879 (by omega) (by omega) (by omega)

theorem mod_28381430_23980251 (n : Nat) (hn : 2 ≤ n) (h : n % 28381430 = 23980251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28381430 * t + 23980251 := ⟨n / 28381430, by omega⟩
  exact key _ (5676286 * t + 4796165) 574 (28381430 * t * t + 47961076 * t + 20262076) 9889 ((574 * t + 485) * (28381430 * t + 23980251)) ((28381430 * t + 23980251) * (574 * t + 485)) 9889
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28381430_26542251 (n : Nat) (hn : 2 ≤ n) (h : n % 28381430 = 26542251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28381430 * t + 26542251 := ⟨n / 28381430, by omega⟩
  exact key _ (5676286 * t + 5308688) 1189 (1 * t + 1) 77 (1189 * t + 1112) ((28381430 * t + 26542251) * (73718 * t + 68944)) (4774 * (28381430 * t + 26542251))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28381430_28165411 (n : Nat) (hn : 2 ≤ n) (h : n % 28381430 = 28165411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28381430 * t + 28165411 := ⟨n / 28381430, by omega⟩
  exact key _ (5676286 * t + 5633320) 1189 (1 * t + 3) 2387 (1189 * t + 1180) ((28381430 * t + 28165411) * (2378 * t + 2360)) (4774 * (28381430 * t + 28165411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28534770_18481501 (n : Nat) (hn : 2 ≤ n) (h : n % 28534770 = 18481501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28534770 * t + 18481501 := ⟨n / 28534770, by omega⟩
  exact key _ (5706954 * t + 3696374) 369 (28534770 * t * t + 36963371 * t + 11970445) 15466 ((369 * t + 239) * (28534770 * t + 18481501)) ((28534770 * t + 18481501) * (369 * t + 239)) 15466
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28534770_19873441 (n : Nat) (hn : 2 ≤ n) (h : n % 28534770 = 19873441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28534770 * t + 19873441 := ⟨n / 28534770, by omega⟩
  exact key _ (5706954 * t + 3974762) 369 (28534770 * t * t + 39747251 * t + 13841395) 418 ((369 * t + 257) * (28534770 * t + 19873441)) ((28534770 * t + 19873441) * (13653 * t + 9509)) 15466
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28558140_1978861 (n : Nat) (hn : 2 ≤ n) (h : n % 28558140 = 1978861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28558140 * t + 1978861 := ⟨n / 28558140, by omega⟩
  exact key _ (5711628 * t + 395928) 779 (28558140 * t * t + 3958501 * t + 137174) 52 ((779 * t + 54) * (28558140 * t + 1978861)) ((28558140 * t + 1978861) * (109839 * t + 7614)) 7332
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28592850_26424451 (n : Nat) (hn : 2 ≤ n) (h : n % 28592850 = 26424451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28592850 * t + 26424451 := ⟨n / 28592850, by omega⟩
  exact key _ (5718570 * t + 5286120) 6149 (1 * t + 1) 465 (6149 * t + 5684) ((28592850 * t + 26424451) * (12298 * t + 11368)) (930 * (28592850 * t + 26424451))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28701640_586761 (n : Nat) (hn : 2 ≤ n) (h : n % 28701640 = 586761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28701640 * t + 586761 := ⟨n / 28701640, by omega⟩
  exact keyI _ 43 133496 21 (6359 * t + 130) 6359 (by omega) (by omega) (by omega)

theorem mod_28701640_28695281 (n : Nat) (hn : 2 ≤ n) (h : n % 28701640 = 28695281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28701640 * t + 28695281 := ⟨n / 28701640, by omega⟩
  exact key _ (5740328 * t + 5740328) 6359 (21) 43 133496 ((28701640 * t + 28695281) * (133496 * t + 133496)) ((28701640 * t + 28695281) * (43 * t + 43))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28745670_14445691 (n : Nat) (hn : 2 ≤ n) (h : n % 28745670 = 14445691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28745670 * t + 14445691 := ⟨n / 28745670, by omega⟩
  exact key _ (5749134 * t + 2889560) 2109 (28745670 * t * t + 28893491 * t + 7260518) 2 ((2109 * t + 1060) * (28745670 * t + 14445691)) ((28745670 * t + 14445691) * (2874567 * t + 1444780)) 2726
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28745670_23768611 (n : Nat) (hn : 2 ≤ n) (h : n % 28745670 = 23768611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28745670 * t + 23768611 := ⟨n / 28745670, by omega⟩
  exact key _ (5749134 * t + 4754144) 2109 (790540 * t + 653665) 47 (58 * (28745670 * t + 23768611)) ((28745670 * t + 23768611) * (122322 * t + 101152)) (99123 * t + 81968)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_28839195_22937986 (n : Nat) (hn : 2 ≤ n) (h : n % 28839195 = 22937986) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 28839195 * t + 22937986 := ⟨n / 28839195, by omega⟩
  exact key _ (5767839 * t + 4588409) 4059 (10096205 * t + 8030273) 1 (1421 * (28839195 * t + 22937986)) ((28839195 * t + 22937986) * (5767839 * t + 4588409)) (4059 * t + 3229)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29011455_25164181 (n : Nat) (hn : 2 ≤ n) (h : n % 29011455 = 25164181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29011455 * t + 25164181 := ⟨n / 29011455, by omega⟩
  exact keyI _ 43 134937 20 (6749 * t + 5854) 6749 (by omega) (by omega) (by omega)

theorem mod_29035380_28529461 (n : Nat) (hn : 2 ≤ n) (h : n % 29035380 = 28529461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29035380 * t + 28529461 := ⟨n / 29035380, by omega⟩
  exact key _ (5807076 * t + 5708508) 13079 (1 * t + 1) 222 (13079 * t + 12857) ((29035380 * t + 28529461) * (26158 * t + 25714)) (444 * (29035380 * t + 28529461))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29067570_28769581 (n : Nat) (hn : 2 ≤ n) (h : n % 29067570 = 28769581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29067570 * t + 28769581 := ⟨n / 29067570, by omega⟩
  exact key _ (5813514 * t + 5754647) 3654 (1 * t + 1) 37 (3654 * t + 3617) ((29067570 * t + 28769581) * (157122 * t + 155531)) (1591 * (29067570 * t + 28769581))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29627010_13138651 (n : Nat) (hn : 2 ≤ n) (h : n % 29627010 = 13138651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29627010 * t + 13138651 := ⟨n / 29627010, by omega⟩
  exact key _ (5925402 * t + 2629854) 10619 (50220 * t + 22271) 31 (18 * (29627010 * t + 13138651)) ((29627010 * t + 13138651) * (191142 * t + 84834)) (329189 * t + 146103)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29627010_23567671 (n : Nat) (hn : 2 ≤ n) (h : n % 29627010 = 23567671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29627010 * t + 23567671 := ⟨n / 29627010, by omega⟩
  exact key _ (5925402 * t + 4715658) 10619 (86490 * t + 68801) 18 (31 * (29627010 * t + 23567671)) ((29627010 * t + 23567671) * (329189 * t + 261981)) (191142 * t + 152118)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29671495_29670691 (n : Nat) (hn : 2 ≤ n) (h : n % 29671495 = 29670691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29671495 * t + 29670691 := ⟨n / 29671495, by omega⟩
  exact key _ (5934299 * t + 5934299) 804 (9) 943 6293 ((29671495 * t + 29670691) * (6293 * t + 6293)) ((29671495 * t + 29670691) * (943 * t + 943))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29820120_11900461 (n : Nat) (hn : 2 ≤ n) (h : n % 29820120 = 11900461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29820120 * t + 11900461 := ⟨n / 29820120, by omega⟩
  exact keyI _ (12539 * t + 5004) 145464 (1 * t + 12) 41 12539 (by omega) (by omega) (by omega)

theorem mod_29820120_29807581 (n : Nat) (hn : 2 ≤ n) (h : n % 29820120 = 29807581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29820120 * t + 29807581 := ⟨n / 29820120, by omega⟩
  exact keyI _ (345940979 * t + 345795515) 145464 (1 * t + 1) 41 345940979 (by omega) (by omega) (by omega)

theorem mod_29990350_11071451 (n : Nat) (hn : 2 ≤ n) (h : n % 29990350 = 11071451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29990350 * t + 11071451 := ⟨n / 29990350, by omega⟩
  exact key _ (5998070 * t + 2217080) 13949 (184900 * t + 68259) 5 (86 * (29990350 * t + 11071451)) ((29990350 * t + 11071451) * (1199614 * t + 443416)) (69745 * t + 25780)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_29990350_11742251 (n : Nat) (hn : 2 ≤ n) (h : n % 29990350 = 11742251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 29990350 * t + 11742251 := ⟨n / 29990350, by omega⟩
  exact key _ (5998070 * t + 2351240) 13949 (10750 * t + 4209) 86 (5 * (29990350 * t + 11742251)) ((29990350 * t + 11742251) * (69745 * t + 27340)) (1199614 * t + 470248)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30269330_26529231 (n : Nat) (hn : 2 ≤ n) (h : n % 30269330 = 26529231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30269330 * t + 26529231 := ⟨n / 30269330, by omega⟩
  exact key _ (6053866 * t + 5305898) 259 (1 * t + 46) 11687 (259 * t + 227) ((30269330 * t + 26529231) * (518 * t + 454)) (23374 * (30269330 * t + 26529231))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30352410_9973261 (n : Nat) (hn : 2 ≤ n) (h : n % 30352410 = 9973261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30352410 * t + 9973261 := ⟨n / 30352410, by omega⟩
  exact key _ (6070482 * t + 1994850) 989 (30352410 * t * t + 19947511 * t + 3277367) 6138 ((989 * t + 325) * (30352410 * t + 9973261)) ((30352410 * t + 9973261) * (989 * t + 325)) 6138
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30567550_23936381 (n : Nat) (hn : 2 ≤ n) (h : n % 30567550 = 23936381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30567550 * t + 23936381 := ⟨n / 30567550, by omega⟩
  exact keyI _ (1429 * t + 1119) 310 (1 * t + 1) 19721 1429 (by omega) (by omega) (by omega)

theorem mod_30567550_26297701 (n : Nat) (hn : 2 ≤ n) (h : n % 30567550 = 26297701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30567550 * t + 26297701 := ⟨n / 30567550, by omega⟩
  exact keyI _ (9099 * t + 7828) 1271 (1 * t + 1) 4810 9099 (by omega) (by omega) (by omega)

theorem mod_30728130_11410261 (n : Nat) (hn : 2 ≤ n) (h : n % 30728130 = 11410261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30728130 * t + 11410261 := ⟨n / 30728130, by omega⟩
  exact key _ (6145626 * t + 2298662) 83049 (30728130 * t * t + 22903571 * t + 4267805) 2 ((83049 * t + 31063) * (30728130 * t + 11410261)) ((30728130 * t + 11410261) * (3072813 * t + 1149331)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_30728130_18348871 (n : Nat) (hn : 2 ≤ n) (h : n % 30728130 = 18348871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 30728130 * t + 18348871 := ⟨n / 30728130, by omega⟩
  exact key _ (6145626 * t + 3686384) 83049 (30728130 * t * t + 36780791 * t + 11006362) 2 ((83049 * t + 49816) * (30728130 * t + 18348871)) ((30728130 * t + 18348871) * (3072813 * t + 1843192)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31152210_30860941 (n : Nat) (hn : 2 ≤ n) (h : n % 31152210 = 30860941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31152210 * t + 30860941 := ⟨n / 31152210, by omega⟩
  exact key _ (6230442 * t + 6173123) 4674 (1 * t + 1) 43 (4674 * t + 4631) ((31152210 * t + 30860941) * (144894 * t + 143561)) (1333 * (31152210 * t + 30860941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31538430_11325511 (n : Nat) (hn : 2 ≤ n) (h : n % 31538430 = 11325511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31538430 * t + 11325511 := ⟨n / 31538430, by omega⟩
  exact key _ (6307686 * t + 2267300) 10989 (31538430 * t * t + 22662011 * t + 4070959) 1 ((10989 * t + 3950) * (31538430 * t + 11325511)) ((31538430 * t + 11325511) * (6307686 * t + 2267300)) 574
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31538430_14192641 (n : Nat) (hn : 2 ≤ n) (h : n % 31538430 = 14192641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31538430 * t + 14192641 := ⟨n / 31538430, by omega⟩
  exact key _ (6307686 * t + 2840726) 10989 (31538430 * t * t + 28396271 * t + 6391790) 1 ((10989 * t + 4949) * (31538430 * t + 14192641)) ((31538430 * t + 14192641) * (6307686 * t + 2840726)) 574
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31698740_5879481 (n : Nat) (hn : 2 ≤ n) (h : n % 31698740 = 5879481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31698740 * t + 5879481 := ⟨n / 31698740, by omega⟩
  exact key _ (6339748 * t + 1175921) 124 (10481035 * t + 1944032) 1247 (41 * (31698740 * t + 5879481)) ((31698740 * t + 5879481) * (5084 * t + 943)) (154628 * t + 28681)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_31741380_31539421 (n : Nat) (hn : 2 ≤ n) (h : n % 31741380 = 31539421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 31741380 * t + 31539421 := ⟨n / 31741380, by omega⟩
  exact key _ (6348276 * t + 6308588) 3519 (1 * t + 1) 22 (3519 * t + 3497) ((31741380 * t + 31539421) * (288558 * t + 286754)) (1804 * (31741380 * t + 31539421))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32109525_32097556 (n : Nat) (hn : 2 ≤ n) (h : n % 32109525 = 32097556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32109525 * t + 32097556 := ⟨n / 32109525, by omega⟩
  exact keyI _ (155209004 * t + 155151149) 57855 (1 * t + 1) 111 155209004 (by omega) (by omega) (by omega)

theorem mod_32210010_25762591 (n : Nat) (hn : 2 ≤ n) (h : n % 32210010 = 25762591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32210010 * t + 25762591 := ⟨n / 32210010, by omega⟩
  exact key _ (6442002 * t + 5153249) 3654 (8815 * t + 7051) 1763 (1 * (32210010 * t + 25762591)) ((32210010 * t + 25762591) * (3654 * t + 2923)) (6442002 * t + 5153249)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32210010_29094661 (n : Nat) (hn : 2 ≤ n) (h : n % 32210010 = 29094661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32210010 * t + 29094661 := ⟨n / 32210010, by omega⟩
  exact key _ (6442002 * t + 5819663) 3654 (15540845 * t + 14037736) 1 (1763 * (32210010 * t + 29094661)) ((32210010 * t + 29094661) * (6442002 * t + 5819663)) (3654 * t + 3301)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32305130_32127291 (n : Nat) (hn : 2 ≤ n) (h : n % 32305130 = 32127291) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32305130 * t + 32127291 := ⟨n / 32305130, by omega⟩
  exact key _ (6461026 * t + 6426545) 5434 (1 * t + 1) 29 (5434 * t + 5405) ((32305130 * t + 32127291) * (222794 * t + 221605)) (1189 * (32305130 * t + 32127291))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32334855_12793516 (n : Nat) (hn : 2 ≤ n) (h : n % 32334855 = 12793516) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32334855 * t + 12793516 := ⟨n / 32334855, by omega⟩
  exact key _ (6466971 * t + 2559105) 2009 (466755 * t + 184675) 111 (29 * (32334855 * t + 12793516)) ((32334855 * t + 12793516) * (58261 * t + 23055)) (222999 * t + 88245)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32334855_17412781 (n : Nat) (hn : 2 ≤ n) (h : n % 32334855 = 17412781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32334855 * t + 17412781 := ⟨n / 32334855, by omega⟩
  exact key _ (6466971 * t + 3482958) 2009 (1786545 * t + 962080) 29 (111 * (32334855 * t + 17412781)) ((32334855 * t + 17412781) * (222999 * t + 120102)) (58261 * t + 31378)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32519300_27349601 (n : Nat) (hn : 2 ≤ n) (h : n % 32519300 = 27349601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32519300 * t + 27349601 := ⟨n / 32519300, by omega⟩
  exact key _ (6503860 * t + 5470080) 799 (32519300 * t * t + 54700001 * t + 23002418) 110 ((799 * t + 672) * (32519300 * t + 27349601)) ((32519300 * t + 27349601) * (59126 * t + 49728)) 8140
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_32691555_25598431 (n : Nat) (hn : 2 ≤ n) (h : n % 32691555 = 25598431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32691555 * t + 25598431 := ⟨n / 32691555, by omega⟩
  exact keyI _ (641159 * t + 502046) 139113 (1 * t + 1) 47 641159 (by omega) (by omega) (by omega)

theorem mod_32691555_32050396 (n : Nat) (hn : 2 ≤ n) (h : n % 32691555 = 32050396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32691555 * t + 32050396 := ⟨n / 32691555, by omega⟩
  exact keyI _ (7093124 * t + 6954011) 139113 (1 * t + 1) 47 7093124 (by omega) (by omega) (by omega)

theorem mod_32797540_14640421 (n : Nat) (hn : 2 ≤ n) (h : n % 32797540 = 14640421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 32797540 * t + 14640421 := ⟨n / 32797540, by omega⟩
  exact key _ (6559508 * t + 2942344) 71299 (32797540 * t * t + 29352141 * t + 6567132) 46 ((71299 * t + 31982) * (32797540 * t + 14640421)) ((32797540 * t + 14640421) * (142598 * t + 63964)) 92
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33173100_12249901 (n : Nat) (hn : 2 ≤ n) (h : n % 33173100 = 12249901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33173100 * t + 12249901 := ⟨n / 33173100, by omega⟩
  exact key _ (6634620 * t + 2450160) 899 (7564500 * t + 2793359) 36 (205 * (33173100 * t + 12249901)) ((33173100 * t + 12249901) * (184295 * t + 68060)) (32364 * t + 11952)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33173100_29519101 (n : Nat) (hn : 2 ≤ n) (h : n % 33173100 = 29519101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33173100 * t + 29519101 := ⟨n / 33173100, by omega⟩
  exact key _ (6634620 * t + 5904000) 899 (33173100 * t * t + 59039101 * t + 26268388) 12 ((899 * t + 800) * (33173100 * t + 29519101)) ((33173100 * t + 29519101) * (552885 * t + 492000)) 7380
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33250385_26567346 (n : Nat) (hn : 2 ≤ n) (h : n % 33250385 = 26567346) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33250385 * t + 26567346 := ⟨n / 33250385, by omega⟩
  exact key _ (6650077 * t + 5320021) 32759 (1015 * t + 811) 203 (1 * (33250385 * t + 26567346)) ((33250385 * t + 26567346) * (32759 * t + 26207)) (6650077 * t + 5320021)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33267810_33234151 (n : Nat) (hn : 2 ≤ n) (h : n % 33267810 = 33234151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33267810 * t + 33234151 := ⟨n / 33267810, by omega⟩
  exact keyI _ (1865069 * t + 1863182) 1887 (1 * t + 1) 3526 1865069 (by omega) (by omega) (by omega)

theorem mod_33284460_9472561 (n : Nat) (hn : 2 ≤ n) (h : n % 33284460 = 9472561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33284460 * t + 9472561 := ⟨n / 33284460, by omega⟩
  exact key _ (6656892 * t + 1894860) 1739 (33284460 * t * t + 18946861 * t + 2696331) 1914 ((1739 * t + 495) * (33284460 * t + 9472561)) ((33284460 * t + 9472561) * (3478 * t + 990)) 3828
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33284460_20267521 (n : Nat) (hn : 2 ≤ n) (h : n % 33284460 = 20267521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33284460 * t + 20267521 := ⟨n / 33284460, by omega⟩
  exact key _ (6656892 * t + 4053852) 1739 (33284460 * t * t + 40536781 * t + 12342327) 1914 ((1739 * t + 1059) * (33284460 * t + 20267521)) ((33284460 * t + 20267521) * (3478 * t + 2118)) 3828
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_33743820_23296201 (n : Nat) (hn : 2 ≤ n) (h : n % 33743820 = 23296201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33743820 * t + 23296201 := ⟨n / 33743820, by omega⟩
  exact keyI _ (4919 * t + 3396) 232716 (1 * t + 48) 29 4919 (by omega) (by omega) (by omega)

theorem mod_33743820_33738901 (n : Nat) (hn : 2 ≤ n) (h : n % 33743820 = 33738901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 33743820 * t + 33738901 := ⟨n / 33743820, by omega⟩
  exact keyI _ (1596407159 * t + 1596174443) 232716 (1 * t + 1) 29 1596407159 (by omega) (by omega) (by omega)

theorem mod_34050090_18724621 (n : Nat) (hn : 2 ≤ n) (h : n % 34050090 = 18724621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34050090 * t + 18724621 := ⟨n / 34050090, by omega⟩
  exact key _ (6810018 * t + 3749754) 24149 (34050090 * t * t + 37473391 * t + 10310211) 2 ((24149 * t + 13297) * (34050090 * t + 18724621)) ((34050090 * t + 18724621) * (3405009 * t + 1874877)) 282
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34127170_6361111 (n : Nat) (hn : 2 ≤ n) (h : n % 34127170 = 6361111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34127170 * t + 6361111 := ⟨n / 34127170, by omega⟩
  exact key _ (6825434 * t + 1272337) 574 (64270855 * t + 11979723) 11 (1081 * (34127170 * t + 6361111)) ((34127170 * t + 6361111) * (620494 * t + 115667)) (6314 * t + 1177)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34463165_33563441 (n : Nat) (hn : 2 ≤ n) (h : n % 34463165 = 33563441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34463165 * t + 33563441 := ⟨n / 34463165, by omega⟩
  exact key _ (6892633 * t + 6712926) 1189 (1 * t + 1) 31 (1189 * t + 1158) ((34463165 * t + 33563441) * (222343 * t + 216546)) (5797 * (34463165 * t + 33563441))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_34698300_20982781 (n : Nat) (hn : 2 ≤ n) (h : n % 34698300 = 20982781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 34698300 * t + 20982781 := ⟨n / 34698300, by omega⟩
  exact key _ (6939660 * t + 4197245) 3444 (1561625 * t + 944347) 13 (155 * (34698300 * t + 20982781)) ((34698300 * t + 20982781) * (533820 * t + 322865)) (44772 * t + 27079)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_35232120_32164021 (n : Nat) (hn : 2 ≤ n) (h : n % 35232120 = 32164021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35232120 * t + 32164021 := ⟨n / 35232120, by omega⟩
  exact key _ (7046424 * t + 6433616) 4059 (1883560 * t + 1719535) 8 (217 * (35232120 * t + 32164021)) ((35232120 * t + 32164021) * (880803 * t + 804202)) (32472 * t + 29648)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_35414365_20733581 (n : Nat) (hn : 2 ≤ n) (h : n % 35414365 = 20733581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35414365 * t + 20733581 := ⟨n / 35414365, by omega⟩
  exact keyI _ (1609 * t + 942) 667 (1 * t + 1) 10619 1609 (by omega) (by omega) (by omega)

theorem mod_35414365_35412756 (n : Nat) (hn : 2 ≤ n) (h : n % 35414365 = 35412756) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35414365 * t + 35412756 := ⟨n / 35414365, by omega⟩
  exact keyI _ (14680784 * t + 14680117) 667 (1 * t + 1) 10619 14680784 (by omega) (by omega) (by omega)

theorem mod_35697675_28135771 (n : Nat) (hn : 2 ≤ n) (h : n % 35697675 = 28135771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35697675 * t + 28135771 := ⟨n / 35697675, by omega⟩
  exact key _ (7139535 * t + 5627310) 779 (35697675 * t * t + 56272321 * t + 22176333) 13 ((779 * t + 614) * (35697675 * t + 28135771)) ((35697675 * t + 28135771) * (549195 * t + 432870)) 9165
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
