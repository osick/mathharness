import FiveOverN.Key

namespace FiveOverN

theorem mod_819795_819391 (n : Nat) (hn : 2 ≤ n) (h : n % 819795 = 819391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 819795 * t + 819391 := ⟨n / 819795, by omega⟩
  exact key _ (163959 * t + 163959) 404 (10) 41 3999 ((819795 * t + 819391) * (3999 * t + 3999)) ((819795 * t + 819391) * (41 * t + 41))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_826210_674591 (n : Nat) (hn : 2 ≤ n) (h : n % 826210 = 674591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 826210 * t + 674591 := ⟨n / 826210, by omega⟩
  exact key _ (165242 * t + 135488) 2849 (826210 * t * t + 1352031 * t + 553122) 2 ((2849 * t + 2336) * (826210 * t + 674591)) ((826210 * t + 674591) * (82621 * t + 67744)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_829255_618556 (n : Nat) (hn : 2 ≤ n) (h : n % 829255 = 618556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 829255 * t + 618556 := ⟨n / 829255, by omega⟩
  exact key _ (165851 * t + 125457) 8729 (829255 * t * t + 1245841 * t + 467903) 19 ((8729 * t + 6603) * (829255 * t + 618556)) ((829255 * t + 618556) * (8729 * t + 6603)) 19
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_831575_830581 (n : Nat) (hn : 2 ≤ n) (h : n % 831575 = 830581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 831575 * t + 830581 := ⟨n / 831575, by omega⟩
  exact keyI _ (30954 * t + 30917) 37 (1 * t + 1) 4495 30954 (by omega) (by omega) (by omega)

theorem mod_834350_253751 (n : Nat) (hn : 2 ≤ n) (h : n % 834350 = 253751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 834350 * t + 253751 := ⟨n / 834350, by omega⟩
  exact keyI _ 11 15170 19 (799 * t + 243) 799 (by omega) (by omega) (by omega)

theorem mod_834350_833551 (n : Nat) (hn : 2 ≤ n) (h : n % 834350 = 833551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 834350 * t + 833551 := ⟨n / 834350, by omega⟩
  exact key _ (166870 * t + 166870) 799 (19) 11 15170 ((834350 * t + 833551) * (15170 * t + 15170)) ((834350 * t + 833551) * (11 * t + 11))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_845060_820541 (n : Nat) (hn : 2 ≤ n) (h : n % 845060 = 820541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 845060 * t + 820541 := ⟨n / 845060, by omega⟩
  exact keyI _ (1999 * t + 1941) 58 (1 * t + 1) 2914 1999 (by omega) (by omega) (by omega)

theorem mod_845060_843061 (n : Nat) (hn : 2 ≤ n) (h : n % 845060 = 843061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 845060 * t + 843061 := ⟨n / 845060, by omega⟩
  exact keyI _ (24519 * t + 24461) 58 (1 * t + 1) 2914 24519 (by omega) (by omega) (by omega)

theorem mod_850135_809836 (n : Nat) (hn : 2 ≤ n) (h : n % 850135 = 809836) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 850135 * t + 809836 := ⟨n / 850135, by omega⟩
  exact keyI _ (11244 * t + 10711) 533 (1 * t + 1) 319 11244 (by omega) (by omega) (by omega)

theorem mod_852390_681031 (n : Nat) (hn : 2 ≤ n) (h : n % 852390 = 681031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 852390 * t + 681031 := ⟨n / 852390, by omega⟩
  exact key _ (170478 * t + 136325) 594 (1435 * t + 1147) 287 (1 * (852390 * t + 681031)) ((852390 * t + 681031) * (594 * t + 475)) (170478 * t + 136325)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_852390_775531 (n : Nat) (hn : 2 ≤ n) (h : n % 852390 = 775531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 852390 * t + 775531 := ⟨n / 852390, by omega⟩
  exact key _ (170478 * t + 155144) 189 (184910 * t + 168237) 22 (41 * (852390 * t + 775531)) ((852390 * t + 775531) * (7749 * t + 7052)) (4158 * t + 3784)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_871720_871161 (n : Nat) (hn : 2 ≤ n) (h : n % 871720 = 871161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 871720 * t + 871161 := ⟨n / 871720, by omega⟩
  exact key _ (174344 * t + 174344) 559 (39) 8 21793 ((871720 * t + 871161) * (21793 * t + 21793)) ((871720 * t + 871161) * (8 * t + 8))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_872685_806491 (n : Nat) (hn : 2 ≤ n) (h : n % 872685 = 806491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 872685 * t + 806491 := ⟨n / 872685, by omega⟩
  exact key _ (174537 * t + 162110) 4059 (872685 * t * t + 1617041 * t + 749069) 1 ((4059 * t + 3770) * (872685 * t + 806491)) ((872685 * t + 806491) * (174537 * t + 162110)) 43
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_872685_868411 (n : Nat) (hn : 2 ≤ n) (h : n % 872685 = 868411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 872685 * t + 868411 := ⟨n / 872685, by omega⟩
  exact key _ (174537 * t + 174494) 4059 (1 * t + 1) 1 (4059 * t + 4058) ((872685 * t + 868411) * (174537 * t + 174494)) (43 * (872685 * t + 868411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_874200_872281 (n : Nat) (hn : 2 ≤ n) (h : n % 874200 = 872281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 874200 * t + 872281 := ⟨n / 874200, by omega⟩
  exact key _ (174840 * t + 174605) 744 (1 * t + 1) 1 (744 * t + 743) ((874200 * t + 872281) * (174840 * t + 174605)) (235 * (874200 * t + 872281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_874665_388171 (n : Nat) (hn : 2 ≤ n) (h : n % 874665 = 388171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 874665 * t + 388171 := ⟨n / 874665, by omega⟩
  exact keyI _ 341 513 1 (854 * t + 379) 854 (by omega) (by omega) (by omega)

theorem mod_874665_873811 (n : Nat) (hn : 2 ≤ n) (h : n % 874665 = 873811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 874665 * t + 873811 := ⟨n / 874665, by omega⟩
  exact key _ (174933 * t + 174933) 854 (1) 341 513 ((874665 * t + 873811) * (513 * t + 513)) ((874665 * t + 873811) * (341 * t + 341))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_878900_533801 (n : Nat) (hn : 2 ≤ n) (h : n % 878900 = 533801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 878900 * t + 533801 := ⟨n / 878900, by omega⟩
  exact key _ (175780 * t + 106920) 799 (242000 * t + 146979) 1 (220 * (878900 * t + 533801)) ((878900 * t + 533801) * (175780 * t + 106920)) (799 * t + 486)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_883190_648691 (n : Nat) (hn : 2 ≤ n) (h : n % 883190 = 648691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 883190 * t + 648691 := ⟨n / 883190, by omega⟩
  exact keyI _ (60479 * t + 44421) 16058 (1 * t + 1) 11 60479 (by omega) (by omega) (by omega)

theorem mod_883190_874091 (n : Nat) (hn : 2 ≤ n) (h : n % 883190 = 874091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 883190 * t + 874091 := ⟨n / 883190, by omega⟩
  exact keyI _ (3009 * t + 2978) 31 (1 * t + 1) 5698 3009 (by omega) (by omega) (by omega)

theorem mod_883190_880181 (n : Nat) (hn : 2 ≤ n) (h : n % 883190 = 880181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 883190 * t + 880181 := ⟨n / 883190, by omega⟩
  exact keyI _ (9099 * t + 9068) 31 (1 * t + 1) 5698 9099 (by omega) (by omega) (by omega)

theorem mod_884070_832771 (n : Nat) (hn : 2 ≤ n) (h : n % 884070 = 832771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 884070 * t + 832771 := ⟨n / 884070, by omega⟩
  exact keyI _ (46169 * t + 43490) 2679 (1 * t + 1) 66 46169 (by omega) (by omega) (by omega)

theorem mod_884070_837901 (n : Nat) (hn : 2 ≤ n) (h : n % 884070 = 837901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 884070 * t + 837901 := ⟨n / 884070, by omega⟩
  exact keyI _ (51299 * t + 48620) 2679 (1 * t + 1) 66 51299 (by omega) (by omega) (by omega)

theorem mod_886600_27301 (n : Nat) (hn : 2 ≤ n) (h : n % 886600 = 27301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 886600 * t + 27301 := ⟨n / 886600, by omega⟩
  exact keyI _ 155 1144 1 (1299 * t + 40) 1299 (by omega) (by omega) (by omega)

theorem mod_890010_440641 (n : Nat) (hn : 2 ≤ n) (h : n % 890010 = 440641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 890010 * t + 440641 := ⟨n / 890010, by omega⟩
  exact key _ (178002 * t + 88308) 899 (890010 * t * t + 882181 * t + 218605) 9 ((899 * t + 446) * (890010 * t + 440641)) ((890010 * t + 440641) * (19778 * t + 9812)) 198
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_890010_871291 (n : Nat) (hn : 2 ≤ n) (h : n % 890010 = 871291) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 890010 * t + 871291 := ⟨n / 890010, by omega⟩
  exact key _ (178002 * t + 174438) 899 (1 * t + 1) 18 (899 * t + 881) ((890010 * t + 871291) * (9889 * t + 9691)) (198 * (890010 * t + 871291))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_912975_855751 (n : Nat) (hn : 2 ≤ n) (h : n % 912975 = 855751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 912975 * t + 855751 := ⟨n / 912975, by omega⟩
  exact keyI _ (5249 * t + 4920) 329 (1 * t + 1) 555 5249 (by omega) (by omega) (by omega)

theorem mod_912975_907726 (n : Nat) (hn : 2 ≤ n) (h : n % 912975 = 907726) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 912975 * t + 907726 := ⟨n / 912975, by omega⟩
  exact keyI _ (57224 * t + 56895) 329 (1 * t + 1) 555 57224 (by omega) (by omega) (by omega)

theorem mod_913234_911429 (n : Nat) (hn : 2 ≤ n) (h : n % 913234 = 911429) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 913234 * t + 911429 := ⟨n / 913234, by omega⟩
  exact keyII _ (9613 * t + 9594) 19 9613 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_915325_906796 (n : Nat) (hn : 2 ≤ n) (h : n % 915325 = 906796) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 915325 * t + 906796 := ⟨n / 915325, by omega⟩
  exact keyI _ (5044 * t + 4997) 47 (1 * t + 1) 3895 5044 (by omega) (by omega) (by omega)

theorem mod_915530_489091 (n : Nat) (hn : 2 ≤ n) (h : n % 915530 = 489091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 915530 * t + 489091 := ⟨n / 915530, by omega⟩
  exact key _ (183106 * t + 97933) 574 (915530 * t * t + 978756 * t + 261587) 1 ((574 * t + 307) * (915530 * t + 489091)) ((915530 * t + 489091) * (183106 * t + 97933)) 319
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_915530_572461 (n : Nat) (hn : 2 ≤ n) (h : n % 915530 = 572461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 915530 * t + 572461 := ⟨n / 915530, by omega⟩
  exact key _ (183106 * t + 114730) 1189 (915530 * t * t + 1146111 * t + 358691) 154 ((1189 * t + 745) * (915530 * t + 572461)) ((915530 * t + 572461) * (1189 * t + 745)) 154
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_915530_855051 (n : Nat) (hn : 2 ≤ n) (h : n % 915530 = 855051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 915530 * t + 855051 := ⟨n / 915530, by omega⟩
  exact key _ (183106 * t + 171248) 1189 (1 * t + 1) 77 (1189 * t + 1112) ((915530 * t + 855051) * (2378 * t + 2224)) (154 * (915530 * t + 855051))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_915530_903561 (n : Nat) (hn : 2 ≤ n) (h : n % 915530 = 903561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 915530 * t + 903561 := ⟨n / 915530, by omega⟩
  exact key _ (183106 * t + 180950) 1189 (1 * t + 1) 14 (1189 * t + 1175) ((915530 * t + 903561) * (13079 * t + 12925)) (154 * (915530 * t + 903561))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_920040_916981 (n : Nat) (hn : 2 ≤ n) (h : n % 920040 = 916981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 920040 * t + 916981 := ⟨n / 920040, by omega⟩
  exact keyI _ (27671579 * t + 27579575) 92004 (1 * t + 1) 2 27671579 (by omega) (by omega) (by omega)

theorem mod_951159_407617 (n : Nat) (hn : 2 ≤ n) (h : n % 951159 = 407617) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 951159 * t + 407617 := ⟨n / 951159, by omega⟩
  exact keyII _ (7 * t + 3) 158 7 172 (1 * t + 23) (by omega) (by omega) (by omega)

theorem mod_954600_296581 (n : Nat) (hn : 2 ≤ n) (h : n % 954600 = 296581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 954600 * t + 296581 := ⟨n / 954600, by omega⟩
  exact key _ (190920 * t + 59385) 344 (8325 * t + 2587) 185 (3 * (954600 * t + 296581)) ((954600 * t + 296581) * (1032 * t + 321)) (63640 * t + 19795)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_954600_540781 (n : Nat) (hn : 2 ≤ n) (h : n % 954600 = 540781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 954600 * t + 540781 := ⟨n / 954600, by omega⟩
  exact key _ (190920 * t + 108225) 344 (513375 * t + 290827) 3 (185 * (954600 * t + 540781)) ((954600 * t + 540781) * (63640 * t + 36075)) (1032 * t + 585)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_955890_740611 (n : Nat) (hn : 2 ≤ n) (h : n % 955890 = 740611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 955890 * t + 740611 := ⟨n / 955890, by omega⟩
  exact key _ (191178 * t + 148221) 494 (17415 * t + 13493) (9 * (955890 * t + 740611)) 43 (21242 * t + 16469) ((955890 * t + 740611) * (4446 * t + 3447))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_955890_941851 (n : Nat) (hn : 2 ≤ n) (h : n % 955890 = 941851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 955890 * t + 941851 := ⟨n / 955890, by omega⟩
  exact key _ (191178 * t + 188469) 494 (83205 * t + 81983) 9 (43 * (955890 * t + 941851)) ((955890 * t + 941851) * (21242 * t + 20941)) (4446 * t + 4383)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_976430_86451 (n : Nat) (hn : 2 ≤ n) (h : n % 976430 = 86451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 976430 * t + 86451 := ⟨n / 976430, by omega⟩
  exact key _ (195286 * t + 17342) 259 (1 * t + 3) 754 (259 * t + 23) ((976430 * t + 86451) * (259 * t + 23)) (754 * (976430 * t + 86451))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_977130_553771 (n : Nat) (hn : 2 ≤ n) (h : n % 977130 = 553771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 977130 * t + 553771 := ⟨n / 977130, by omega⟩
  exact key _ (195426 * t + 110873) 594 (11515 * t + 6526) 47 (7 * (977130 * t + 553771)) ((977130 * t + 553771) * (4158 * t + 2359)) (27918 * t + 15839)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_978670_396691 (n : Nat) (hn : 2 ≤ n) (h : n % 978670 = 396691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 978670 * t + 396691 := ⟨n / 978670, by omega⟩
  exact key _ (195734 * t + 79453) 574 (1 * t + 1) 341 (574 * t + 233) ((978670 * t + 396691) * (574 * t + 233)) (341 * (978670 * t + 396691))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_978670_850221 (n : Nat) (hn : 2 ≤ n) (h : n % 978670 = 850221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 978670 * t + 850221 := ⟨n / 978670, by omega⟩
  exact key _ (195734 * t + 170159) 574 (978670 * t * t + 1701016 * t + 739130) 341 ((574 * t + 499) * (978670 * t + 850221)) ((978670 * t + 850221) * (574 * t + 499)) 341
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_979110_665281 (n : Nat) (hn : 2 ≤ n) (h : n % 979110 = 665281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 979110 * t + 665281 := ⟨n / 979110, by omega⟩
  exact key _ (195822 * t + 133254) 989 (979110 * t * t + 1331551 * t + 452714) 33 ((989 * t + 673) * (979110 * t + 665281)) ((979110 * t + 665281) * (5934 * t + 4038)) 198
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_980925_941851 (n : Nat) (hn : 2 ≤ n) (h : n % 980925 = 941851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 980925 * t + 941851 := ⟨n / 980925, by omega⟩
  exact keyI _ (29849 * t + 28660) 1189 (1 * t + 1) 165 29849 (by omega) (by omega) (by omega)

theorem mod_983475_979156 (n : Nat) (hn : 2 ≤ n) (h : n % 983475 = 979156) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 983475 * t + 979156 := ⟨n / 983475, by omega⟩
  exact keyI _ (317654 * t + 316259) 1395 (1 * t + 1) 141 317654 (by omega) (by omega) (by omega)

theorem mod_988900_317101 (n : Nat) (hn : 2 ≤ n) (h : n % 988900 = 317101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 988900 * t + 317101 := ⟨n / 988900, by omega⟩
  exact keyI _ 11 17980 9 (1999 * t + 641) 1999 (by omega) (by omega) (by omega)

theorem mod_988900_508401 (n : Nat) (hn : 2 ≤ n) (h : n % 988900 = 508401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 988900 * t + 508401 := ⟨n / 988900, by omega⟩
  exact key _ (197780 * t + 101860) 899 (988900 * t * t + 1017701 * t + 261835) 2 ((899 * t + 463) * (988900 * t + 508401)) ((988900 * t + 508401) * (98890 * t + 50930)) 220
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_988900_806501 (n : Nat) (hn : 2 ≤ n) (h : n % 988900 = 806501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 988900 * t + 806501 := ⟨n / 988900, by omega⟩
  exact key _ (197780 * t + 161480) 899 (60500 * t + 49341) 4 (55 * (988900 * t + 806501)) ((988900 * t + 806501) * (49445 * t + 40370)) (3596 * t + 2936)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_988900_966001 (n : Nat) (hn : 2 ≤ n) (h : n % 988900 = 966001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 988900 * t + 966001 := ⟨n / 988900, by omega⟩
  exact key _ (197780 * t + 193380) 899 (1 * t + 1) 20 (899 * t + 879) ((988900 * t + 966001) * (9889 * t + 9669)) (220 * (988900 * t + 966001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_990675_369496 (n : Nat) (hn : 2 ≤ n) (h : n % 990675 = 369496) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 990675 * t + 369496 := ⟨n / 990675, by omega⟩
  exact key _ (198135 * t + 74025) 629 (990675 * t * t + 739621 * t + 138047) 3 ((629 * t + 235) * (990675 * t + 369496)) ((990675 * t + 369496) * (66045 * t + 24675)) 315
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_990675_824671 (n : Nat) (hn : 2 ≤ n) (h : n % 990675 = 824671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 990675 * t + 824671 := ⟨n / 990675, by omega⟩
  exact key _ (198135 * t + 165060) 629 (1 * t + 1) 105 (629 * t + 524) ((990675 * t + 824671) * (1887 * t + 1572)) (315 * (990675 * t + 824671))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_991230_220201 (n : Nat) (hn : 2 ≤ n) (h : n % 991230 = 220201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 991230 * t + 220201 := ⟨n / 991230, by omega⟩
  exact key _ (198246 * t + 44462) 2109 (991230 * t * t + 442511 * t + 49386) 1 ((2109 * t + 473) * (991230 * t + 220201)) ((991230 * t + 220201) * (198246 * t + 44462)) 94
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_991230_281221 (n : Nat) (hn : 2 ≤ n) (h : n % 991230 = 281221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 991230 * t + 281221 := ⟨n / 991230, by omega⟩
  exact key _ (198246 * t + 56259) 74 (991230 * t * t + 562516 * t + 79806) 3 ((74 * t + 21) * (991230 * t + 281221)) ((991230 * t + 281221) * (66082 * t + 18753)) 2679
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_991230_943531 (n : Nat) (hn : 2 ≤ n) (h : n % 991230 = 943531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 991230 * t + 943531 := ⟨n / 991230, by omega⟩
  exact keyI _ (14609 * t + 13906) 703 (1 * t + 1) 282 14609 (by omega) (by omega) (by omega)

theorem mod_991230_973771 (n : Nat) (hn : 2 ≤ n) (h : n % 991230 = 973771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 991230 * t + 973771 := ⟨n / 991230, by omega⟩
  exact keyI _ (304199 * t + 298841) 5358 (1 * t + 1) 37 304199 (by omega) (by omega) (by omega)

theorem mod_993300_987001 (n : Nat) (hn : 2 ≤ n) (h : n % 993300 = 987001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 993300 * t + 987001 := ⟨n / 993300, by omega⟩
  exact key _ (198660 * t + 197585) 924 (1 * t + 1) 5 (924 * t + 919) ((993300 * t + 987001) * (39732 * t + 39517)) (215 * (993300 * t + 987001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_995670_994501 (n : Nat) (hn : 2 ≤ n) (h : n % 995670 = 994501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 995670 * t + 994501 := ⟨n / 995670, by omega⟩
  exact key _ (199134 * t + 199134) 1169 (1) 207 962 ((995670 * t + 994501) * (962 * t + 962)) ((995670 * t + 994501) * (207 * t + 207))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1002540_965161 (n : Nat) (hn : 2 ≤ n) (h : n % 1002540 = 965161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1002540 * t + 965161 := ⟨n / 1002540, by omega⟩
  exact key _ (200508 * t + 193305) 1364 (1 * t + 1) 49 (1364 * t + 1315) ((1002540 * t + 965161) * (4092 * t + 3945)) (147 * (1002540 * t + 965161))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1009470_917911 (n : Nat) (hn : 2 ≤ n) (h : n % 1009470 = 917911) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1009470 * t + 917911 := ⟨n / 1009470, by omega⟩
  exact key _ (201894 * t + 183711) 644 (504735 * t * t + 918233 * t + 417621) 1 ((322 * t + 293) * (1009470 * t + 917911)) ((1009470 * t + 917911) * (201894 * t + 183711)) 627
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1011654_527437 (n : Nat) (hn : 2 ≤ n) (h : n % 1011654 = 527437) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1011654 * t + 527437 := ⟨n / 1011654, by omega⟩
  exact keyII _ (23 * t + 12) 8797 23 1 (1 * t + 383) (by omega) (by omega) (by omega)

theorem mod_1011654_1009009 (n : Nat) (hn : 2 ≤ n) (h : n % 1011654 = 1009009) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1011654 * t + 1009009 := ⟨n / 1011654, by omega⟩
  exact keyII _ (8797 * t + 8774) 23 8797 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1011839_205529 (n : Nat) (hn : 2 ≤ n) (h : n % 1011839 = 205529) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1011839 * t + 205529 := ⟨n / 1011839, by omega⟩
  exact keyII _ (64 * t + 13) 51 64 62 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1011839_674548 (n : Nat) (hn : 2 ≤ n) (h : n % 1011839 = 674548) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1011839 * t + 674548 := ⟨n / 1011839, by omega⟩
  exact keyII _ (3 * t + 2) 34 3 1984 (1 * t + 12) (by omega) (by omega) (by omega)

theorem mod_1012700_163021 (n : Nat) (hn : 2 ≤ n) (h : n % 1012700 = 163021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1012700 * t + 163021 := ⟨n / 1012700, by omega⟩
  exact key _ (202540 * t + 32760) 779 (1012700 * t * t + 326821 * t + 26368) 26 ((779 * t + 126) * (1012700 * t + 163021)) ((1012700 * t + 163021) * (7790 * t + 1260)) 260
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1012700_261821 (n : Nat) (hn : 2 ≤ n) (h : n % 1012700 = 261821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1012700 * t + 261821 := ⟨n / 1012700, by omega⟩
  exact key _ (202540 * t + 52520) 779 (1012700 * t * t + 524421 * t + 67892) 26 ((779 * t + 202) * (1012700 * t + 261821)) ((1012700 * t + 261821) * (7790 * t + 2020)) 260
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1012700_558221 (n : Nat) (hn : 2 ≤ n) (h : n % 1012700 = 558221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1012700 * t + 558221 := ⟨n / 1012700, by omega⟩
  exact key _ (202540 * t + 111800) 779 (6500 * t + 3583) 52 (5 * (1012700 * t + 558221)) ((1012700 * t + 558221) * (3895 * t + 2150)) (40508 * t + 22360)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1022540_103941 (n : Nat) (hn : 2 ≤ n) (h : n % 1022540 = 103941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1022540 * t + 103941 := ⟨n / 1022540, by omega⟩
  exact keyI _ 116 1763 1 (1879 * t + 191) 1879 (by omega) (by omega) (by omega)

theorem mod_1043770_463191 (n : Nat) (hn : 2 ≤ n) (h : n % 1043770 = 463191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1043770 * t + 463191 := ⟨n / 1043770, by omega⟩
  exact key _ (208754 * t + 92690) 259 (1 * t + 2) 403 (259 * t + 115) ((1043770 * t + 463191) * (518 * t + 230)) (806 * (1043770 * t + 463191))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1043770_688871 (n : Nat) (hn : 2 ≤ n) (h : n % 1043770 = 688871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1043770 * t + 688871 := ⟨n / 1043770, by omega⟩
  exact key _ (208754 * t + 137826) 259 (1043770 * t * t + 1378001 * t + 454816) 403 ((259 * t + 171) * (1043770 * t + 688871)) ((1043770 * t + 688871) * (518 * t + 342)) 806
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1049510_1029071 (n : Nat) (hn : 2 ≤ n) (h : n % 1049510 = 1029071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1049510 * t + 1029071 := ⟨n / 1049510, by omega⟩
  exact key _ (209902 * t + 206538) 3619 (1 * t + 1) 58 (3619 * t + 3561) ((1049510 * t + 1029071) * (3619 * t + 3561)) (58 * (1049510 * t + 1029071))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1055240_200541 (n : Nat) (hn : 2 ≤ n) (h : n % 1055240 = 200541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1055240 * t + 200541 := ⟨n / 1055240, by omega⟩
  exact key _ (211048 * t + 40145) 184 (177785 * t + 33787) 37 (31 * (1055240 * t + 200541)) ((1055240 * t + 200541) * (5704 * t + 1085)) (6808 * t + 1295)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1057800_521401 (n : Nat) (hn : 2 ≤ n) (h : n % 1057800 = 521401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1057800 * t + 521401 := ⟨n / 1057800, by omega⟩
  exact keyI _ 215 984 1 (1199 * t + 591) 1199 (by omega) (by omega) (by omega)

theorem mod_1059850_476881 (n : Nat) (hn : 2 ≤ n) (h : n % 1059850 = 476881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1059850 * t + 476881 := ⟨n / 1059850, by omega⟩
  exact keyI _ 2 105985 103 (1029 * t + 463) 1029 (by omega) (by omega) (by omega)

theorem mod_1059850_1058821 (n : Nat) (hn : 2 ≤ n) (h : n % 1059850 = 1058821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1059850 * t + 1058821 := ⟨n / 1059850, by omega⟩
  exact key _ (211970 * t + 211970) 1029 (103) 2 105985 ((1059850 * t + 1058821) * (105985 * t + 105985)) ((1059850 * t + 1058821) * (2 * t + 2))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1061900_124881 (n : Nat) (hn : 2 ≤ n) (h : n % 1061900 = 124881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1061900 * t + 124881 := ⟨n / 1061900, by omega⟩
  exact key _ (212380 * t + 27100) 10619 (1061900 * t * t + 260381 * t + 15935) 10 ((10619 * t + 1355) * (1061900 * t + 124881)) ((1061900 * t + 124881) * (21238 * t + 2710)) 20
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1061900_153581 (n : Nat) (hn : 2 ≤ n) (h : n % 1061900 = 153581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1061900 * t + 153581 := ⟨n / 1061900, by omega⟩
  exact key _ (212380 * t + 32840) 10619 (1061900 * t * t + 317781 * t + 23748) 10 ((10619 * t + 1642) * (1061900 * t + 153581)) ((1061900 * t + 153581) * (21238 * t + 3284)) 20
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1061900_280281 (n : Nat) (hn : 2 ≤ n) (h : n % 1061900 = 280281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1061900 * t + 280281 := ⟨n / 1061900, by omega⟩
  exact key _ (212380 * t + 58180) 10619 (1061900 * t * t + 571181 * t + 76781) 10 ((10619 * t + 2909) * (1061900 * t + 280281)) ((1061900 * t + 280281) * (21238 * t + 5818)) 20
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1061900_308981 (n : Nat) (hn : 2 ≤ n) (h : n % 1061900 = 308981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1061900 * t + 308981 := ⟨n / 1061900, by omega⟩
  exact key _ (212380 * t + 63920) 10619 (1061900 * t * t + 628581 * t + 92994) 10 ((10619 * t + 3196) * (1061900 * t + 308981)) ((1061900 * t + 308981) * (21238 * t + 6392)) 20
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1069485_640441 (n : Nat) (hn : 2 ≤ n) (h : n % 1069485 = 640441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1069485 * t + 640441 := ⟨n / 1069485, by omega⟩
  exact keyI _ 37 5781 2 (2909 * t + 1742) 2909 (by omega) (by omega) (by omega)

theorem mod_1069485_1066576 (n : Nat) (hn : 2 ≤ n) (h : n % 1069485 = 1066576) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1069485 * t + 1066576 := ⟨n / 1069485, by omega⟩
  exact key _ (213897 * t + 213897) 2909 (2) 37 5781 ((1069485 * t + 1066576) * (5781 * t + 5781)) ((1069485 * t + 1066576) * (37 * t + 37))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1070100_986221 (n : Nat) (hn : 2 ≤ n) (h : n % 1070100 = 986221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1070100 * t + 986221 := ⟨n / 1070100, by omega⟩
  exact keyI _ (13319 * t + 12275) 1044 (1 * t + 1) 205 13319 (by omega) (by omega) (by omega)

theorem mod_1070100_1056781 (n : Nat) (hn : 2 ≤ n) (h : n % 1070100 = 1056781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1070100 * t + 1056781 := ⟨n / 1070100, by omega⟩
  exact keyI _ (83879 * t + 82835) 1044 (1 * t + 1) 205 83879 (by omega) (by omega) (by omega)

theorem mod_1086705_703486 (n : Nat) (hn : 2 ≤ n) (h : n % 1086705 = 703486) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1086705 * t + 703486 := ⟨n / 1086705, by omega⟩
  exact key _ (217341 * t + 140771) 369 (1086705 * t * t + 1407341 * t + 455647) 589 ((369 * t + 239) * (1086705 * t + 703486)) ((1086705 * t + 703486) * (369 * t + 239)) 589
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1093060_202621 (n : Nat) (hn : 2 ≤ n) (h : n % 1093060 = 202621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1093060 * t + 202621 := ⟨n / 1093060, by omega⟩
  exact key _ (218612 * t + 40549) 124 (361415 * t + 66996) 43 (41 * (1093060 * t + 202621)) ((1093060 * t + 202621) * (5084 * t + 943)) (5332 * t + 989)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1093060_731521 (n : Nat) (hn : 2 ≤ n) (h : n % 1093060 = 731521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1093060 * t + 731521 := ⟨n / 1093060, by omega⟩
  exact key _ (218612 * t + 146329) 124 (1 * t + 1) 41 (124 * t + 83) ((1093060 * t + 731521) * (5332 * t + 3569)) (1763 * (1093060 * t + 731521))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1093060_1013601 (n : Nat) (hn : 2 ≤ n) (h : n % 1093060 = 1013601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1093060 * t + 1013601 := ⟨n / 1093060, by omega⟩
  exact key _ (218612 * t + 202745) 124 (379045 * t + 351491) 41 (43 * (1093060 * t + 1013601)) ((1093060 * t + 1013601) * (5332 * t + 4945)) (5084 * t + 4715)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1093060_1084121 (n : Nat) (hn : 2 ≤ n) (h : n % 1093060 = 1084121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1093060 * t + 1084121 := ⟨n / 1093060, by omega⟩
  exact key _ (218612 * t + 216849) 124 (1 * t + 1) 1 (124 * t + 123) ((1093060 * t + 1084121) * (218612 * t + 216849)) (1763 * (1093060 * t + 1084121))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1098390_75361 (n : Nat) (hn : 2 ≤ n) (h : n % 1098390 = 75361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1098390 * t + 75361 := ⟨n / 1098390, by omega⟩
  exact key _ (219678 * t + 15228) 779 (1098390 * t * t + 151501 * t + 5224) 2 ((779 * t + 54) * (1098390 * t + 75361)) ((1098390 * t + 75361) * (109839 * t + 7614)) 282
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1099825_277531 (n : Nat) (hn : 2 ≤ n) (h : n % 1099825 = 277531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1099825 * t + 277531 := ⟨n / 1099825, by omega⟩
  exact keyI _ (2029 * t + 512) 1517 (1 * t + 1) 145 2029 (by omega) (by omega) (by omega)

theorem mod_1105770_273391 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 273391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 273391 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 54858) 899 (151290 * t + 37405) 2 (123 * (1105770 * t + 273391)) ((1105770 * t + 273391) * (110577 * t + 27429)) (1798 * t + 446)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_305371 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 305371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 305371 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 61254) 899 (1105770 * t * t + 611641 * t + 84580) 41 ((899 * t + 249) * (1105770 * t + 305371)) ((1105770 * t + 305371) * (5394 * t + 1494)) 246
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_339811 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 339811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 339811 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 68142) 899 (100860 * t + 30995) 3 (82 * (1105770 * t + 339811)) ((1105770 * t + 339811) * (73718 * t + 22714)) (2697 * t + 831)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_341041 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 341041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 341041 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 68388) 899 (1105770 * t * t + 682981 * t + 105461) 41 ((899 * t + 278) * (1105770 * t + 341041)) ((1105770 * t + 341041) * (5394 * t + 1668)) 246
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_897001 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 897001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 897001 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 179580) 899 (302580 * t + 245453) 1 (246 * (1105770 * t + 897001)) ((1105770 * t + 897001) * (221154 * t + 179580)) (899 * t + 730)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_1054441 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 1054441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 1054441 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 211068) 899 (1 * t + 1) 41 (899 * t + 858) ((1105770 * t + 1054441) * (5394 * t + 5148)) (246 * (1105770 * t + 1054441))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1105770_1102411 (n : Nat) (hn : 2 ≤ n) (h : n % 1105770 = 1102411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1105770 * t + 1102411 := ⟨n / 1105770, by omega⟩
  exact key _ (221154 * t + 220662) 899 (1 * t + 1) 2 (899 * t + 897) ((1105770 * t + 1102411) * (110577 * t + 110331)) (246 * (1105770 * t + 1102411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1106959_1101479 (n : Nat) (hn : 2 ≤ n) (h : n % 1106959 = 1101479) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1106959 * t + 1101479 := ⟨n / 1106959, by omega⟩
  exact keyII _ (202 * t + 201) 1 202 1096 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1106959_1106757 (n : Nat) (hn : 2 ≤ n) (h : n % 1106959 = 1106757) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1106959 * t + 1106757 := ⟨n / 1106959, by omega⟩
  exact keyII _ (1 * t + 1) 202 1 1096 (1 * t + 203) (by omega) (by omega) (by omega)

theorem mod_1111715_1058421 (n : Nat) (hn : 2 ≤ n) (h : n % 1111715 = 1058421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1111715 * t + 1058421 := ⟨n / 1111715, by omega⟩
  exact keyI _ (10284 * t + 9791) 493 (1 * t + 1) 451 10284 (by omega) (by omega) (by omega)

theorem mod_1111715_1101431 (n : Nat) (hn : 2 ≤ n) (h : n % 1111715 = 1101431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1111715 * t + 1101431 := ⟨n / 1111715, by omega⟩
  exact keyI _ (53294 * t + 52801) 493 (1 * t + 1) 451 53294 (by omega) (by omega) (by omega)

theorem mod_1114995_322666 (n : Nat) (hn : 2 ≤ n) (h : n % 1114995 = 322666) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1114995 * t + 322666 := ⟨n / 1114995, by omega⟩
  exact key _ (222999 * t + 64935) 2009 (1114995 * t * t + 647341 * t + 93957) 3 ((2009 * t + 585) * (1114995 * t + 322666)) ((1114995 * t + 322666) * (74333 * t + 21645)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1114995_412966 (n : Nat) (hn : 2 ≤ n) (h : n % 1114995 = 412966) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1114995 * t + 412966 := ⟨n / 1114995, by omega⟩
  exact key _ (222999 * t + 83681) 5439 (8405 * t + 3113) 1 (41 * (1114995 * t + 412966)) ((1114995 * t + 412966) * (222999 * t + 83681)) (5439 * t + 2041)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1114995_886516 (n : Nat) (hn : 2 ≤ n) (h : n % 1114995 = 886516) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1114995 * t + 886516 := ⟨n / 1114995, by omega⟩
  exact key _ (222999 * t + 178391) 5439 (205 * t + 163) 41 (1 * (1114995 * t + 886516)) ((1114995 * t + 886516) * (5439 * t + 4351)) (222999 * t + 178391)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1114995_1114891 (n : Nat) (hn : 2 ≤ n) (h : n % 1114995 = 1114891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1114995 * t + 1114891 := ⟨n / 1114995, by omega⟩
  exact key _ (222999 * t + 222999) 104 (16) 147 1517 ((1114995 * t + 1114891) * (1517 * t + 1517)) ((1114995 * t + 1114891) * (147 * t + 147))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1117660_890141 (n : Nat) (hn : 2 ≤ n) (h : n % 1117660 = 890141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1117660 * t + 890141 := ⟨n / 1117660, by omega⟩
  exact keyI _ 29 7708 3 (2579 * t + 2054) 2579 (by omega) (by omega) (by omega)

theorem mod_1117660_1115081 (n : Nat) (hn : 2 ≤ n) (h : n % 1117660 = 1115081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1117660 * t + 1115081 := ⟨n / 1117660, by omega⟩
  exact key _ (223532 * t + 223532) 2579 (3) 29 7708 ((1117660 * t + 1115081) * (7708 * t + 7708)) ((1117660 * t + 1115081) * (29 * t + 29))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1121285_1012511 (n : Nat) (hn : 2 ≤ n) (h : n % 1121285 = 1012511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1121285 * t + 1012511 := ⟨n / 1121285, by omega⟩
  exact keyI _ (2311729 * t + 2087472) 224257 (1 * t + 1) 1 2311729 (by omega) (by omega) (by omega)

theorem mod_1121285_1052126 (n : Nat) (hn : 2 ≤ n) (h : n % 1121285 = 1052126) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1121285 * t + 1052126 := ⟨n / 1121285, by omega⟩
  exact keyI _ (108774 * t + 102065) 224257 (1 * t + 3) 1 108774 (by omega) (by omega) (by omega)

theorem mod_1121890_897191 (n : Nat) (hn : 2 ≤ n) (h : n % 1121890 = 897191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1121890 * t + 897191 := ⟨n / 1121890, by omega⟩
  exact keyI _ 1 224378 321 (699 * t + 559) 699 (by omega) (by omega) (by omega)

theorem mod_1129550_1128401 (n : Nat) (hn : 2 ≤ n) (h : n % 1129550 = 1128401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1129550 * t + 1128401 := ⟨n / 1129550, by omega⟩
  exact keyI _ (222085849 * t + 221859939) 225910 (1 * t + 1) 1 222085849 (by omega) (by omega) (by omega)

theorem mod_1131830_275521 (n : Nat) (hn : 2 ≤ n) (h : n % 1131830 = 275521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1131830 * t + 275521 := ⟨n / 1131830, by omega⟩
  exact key _ (226366 * t + 58338) 16169 (1131830 * t * t + 567211 * t + 71006) 7 ((16169 * t + 4167) * (1131830 * t + 275521)) ((1131830 * t + 275521) * (32338 * t + 8334)) 14
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1135530_42751 (n : Nat) (hn : 2 ≤ n) (h : n % 1135530 = 42751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1135530 * t + 42751 := ⟨n / 1135530, by omega⟩
  exact key _ (227106 * t + 9009) 2294 (5445 * t + 205) 9 (11 * (1135530 * t + 42751)) ((1135530 * t + 42751) * (25234 * t + 1001)) (20646 * t + 819)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1135530_373411 (n : Nat) (hn : 2 ≤ n) (h : n % 1135530 = 373411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1135530 * t + 373411 := ⟨n / 1135530, by omega⟩
  exact key _ (227106 * t + 75141) 2294 (4455 * t + 1465) 11 (9 * (1135530 * t + 373411)) ((1135530 * t + 373411) * (20646 * t + 6831)) (25234 * t + 8349)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1145130_1131271 (n : Nat) (hn : 2 ≤ n) (h : n % 1145130 = 1131271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1145130 * t + 1131271 := ⟨n / 1145130, by omega⟩
  exact key _ (229026 * t + 228665) 12054 (1 * t + 1) 19 (12054 * t + 12035) ((1145130 * t + 1131271) * (12054 * t + 12035)) (19 * (1145130 * t + 1131271))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1147740_1116961 (n : Nat) (hn : 2 ≤ n) (h : n % 1147740 = 1116961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1147740 * t + 1116961 := ⟨n / 1147740, by omega⟩
  exact key _ (229548 * t + 223740) 1739 (1 * t + 1) 44 (1739 * t + 1695) ((1147740 * t + 1116961) * (5217 * t + 5085)) (132 * (1147740 * t + 1116961))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1156435_1155876 (n : Nat) (hn : 2 ≤ n) (h : n % 1156435 = 1155876) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1156435 * t + 1155876 := ⟨n / 1156435, by omega⟩
  exact keyI _ (76544 * t + 76507) 37 (1 * t + 1) 6251 76544 (by omega) (by omega) (by omega)

theorem mod_1177110_194221 (n : Nat) (hn : 2 ≤ n) (h : n % 1177110 = 194221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1177110 * t + 194221 := ⟨n / 1177110, by omega⟩
  exact key _ (235422 * t + 38918) 369 (1177110 * t * t + 388811 * t + 32107) 2 ((369 * t + 61) * (1177110 * t + 194221)) ((1177110 * t + 194221) * (117711 * t + 19459)) 638
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1177110_940681 (n : Nat) (hn : 2 ≤ n) (h : n % 1177110 = 940681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1177110 * t + 940681 := ⟨n / 1177110, by omega⟩
  exact key _ (235422 * t + 188210) 369 (3190 * t + 2551) 638 (1 * (1177110 * t + 940681)) ((1177110 * t + 940681) * (369 * t + 295)) (235422 * t + 188210)
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
