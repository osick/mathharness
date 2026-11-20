import FiveOverN
namespace FiveOverN
example (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 3) : Solvable n := mod_5_3 n hn h
#print axioms mod_5_3
example (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 4) : Solvable n := mod_5_4 n hn h
#print axioms mod_5_4
example (n : Nat) (hn : 2 ≤ n) (h : n % 10 = 7) : Solvable n := mod_10_7 n hn h
#print axioms mod_10_7
example (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : Solvable n := mod_15_11 n hn h
#print axioms mod_15_11
example (n : Nat) (hn : 2 ≤ n) (h : n % 20 = 11) : Solvable n := mod_20_11 n hn h
#print axioms mod_20_11
example (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 31) : Solvable n := mod_35_31 n hn h
#print axioms mod_35_31
example (n : Nat) (hn : 2 ≤ n) (h : n % 55 = 51) : Solvable n := mod_55_51 n hn h
#print axioms mod_55_51
example (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 51) : Solvable n := mod_65_51 n hn h
#print axioms mod_65_51
example (n : Nat) (hn : 2 ≤ n) (h : n % 70 = 41) : Solvable n := mod_70_41 n hn h
#print axioms mod_70_41
example (n : Nat) (hn : 2 ≤ n) (h : n % 70 = 61) : Solvable n := mod_70_61 n hn h
#print axioms mod_70_61
example (n : Nat) (hn : 2 ≤ n) (h : n % 85 = 76) : Solvable n := mod_85_76 n hn h
#print axioms mod_85_76
example (n : Nat) (hn : 2 ≤ n) (h : n % 90 = 31) : Solvable n := mod_90_31 n hn h
#print axioms mod_90_31
example (n : Nat) (hn : 2 ≤ n) (h : n % 90 = 61) : Solvable n := mod_90_61 n hn h
#print axioms mod_90_61
example (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 121) : Solvable n := mod_130_121 n hn h
#print axioms mod_130_121
example (n : Nat) (hn : 2 ≤ n) (h : n % 165 = 151) : Solvable n := mod_165_151 n hn h
#print axioms mod_165_151
example (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 101) : Solvable n := mod_170_101 n hn h
#print axioms mod_170_101
example (n : Nat) (hn : 2 ≤ n) (h : n % 170 = 151) : Solvable n := mod_170_151 n hn h
#print axioms mod_170_151
example (n : Nat) (hn : 2 ≤ n) (h : n % 210 = 121) : Solvable n := mod_210_121 n hn h
#print axioms mod_210_121
example (n : Nat) (hn : 2 ≤ n) (h : n % 210 = 151) : Solvable n := mod_210_151 n hn h
#print axioms mod_210_151
example (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 271) : Solvable n := mod_390_271 n hn h
#print axioms mod_390_271
example (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 331) : Solvable n := mod_390_331 n hn h
#print axioms mod_390_331
example (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 361) : Solvable n := mod_390_361 n hn h
#print axioms mod_390_361
example (n : Nat) (hn : 2 ≤ n) (h : n % 440 = 421) : Solvable n := mod_440_421 n hn h
#print axioms mod_440_421
example (n : Nat) (hn : 2 ≤ n) (h : n % 715 = 691) : Solvable n := mod_715_691 n hn h
#print axioms mod_715_691
example (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 911) : Solvable n := mod_1190_911 n hn h
#print axioms mod_1190_911
example (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 981) : Solvable n := mod_1190_981 n hn h
#print axioms mod_1190_981
example (n : Nat) (hn : 2 ≤ n) (h : n % 1320 = 1021) : Solvable n := mod_1320_1021 n hn h
#print axioms mod_1320_1021
example (n : Nat) (hn : 2 ≤ n) (h : n % 1560 = 1201) : Solvable n := mod_1560_1201 n hn h
#print axioms mod_1560_1201
example (n : Nat) (hn : 2 ≤ n) (h : n % 1560 = 1321) : Solvable n := mod_1560_1321 n hn h
#print axioms mod_1560_1321
example (n : Nat) (hn : 2 ≤ n) (h : n % 1870 = 241) : Solvable n := mod_1870_241 n hn h
#print axioms mod_1870_241
example (n : Nat) (hn : 2 ≤ n) (h : n % 1870 = 1451) : Solvable n := mod_1870_1451 n hn h
#print axioms mod_1870_1451
example (n : Nat) (hn : 2 ≤ n) (h : n % 2040 = 1981) : Solvable n := mod_2040_1981 n hn h
#print axioms mod_2040_1981
example (n : Nat) (hn : 2 ≤ n) (h : n % 2145 = 1666) : Solvable n := mod_2145_1666 n hn h
#print axioms mod_2145_1666
example (n : Nat) (hn : 2 ≤ n) (h : n % 2145 = 1996) : Solvable n := mod_2145_1996 n hn h
#print axioms mod_2145_1996
example (n : Nat) (hn : 2 ≤ n) (h : n % 2210 = 421) : Solvable n := mod_2210_421 n hn h
#print axioms mod_2210_421
example (n : Nat) (hn : 2 ≤ n) (h : n % 2210 = 1721) : Solvable n := mod_2210_1721 n hn h
#print axioms mod_2210_1721
example (n : Nat) (hn : 2 ≤ n) (h : n % 2860 = 2841) : Solvable n := mod_2860_2841 n hn h
#print axioms mod_2860_2841
example (n : Nat) (hn : 2 ≤ n) (h : n % 3570 = 1051) : Solvable n := mod_3570_1051 n hn h
#print axioms mod_3570_1051
example (n : Nat) (hn : 2 ≤ n) (h : n % 3570 = 2731) : Solvable n := mod_3570_2731 n hn h
#print axioms mod_3570_2731
example (n : Nat) (hn : 2 ≤ n) (h : n % 3740 = 3661) : Solvable n := mod_3740_3661 n hn h
#print axioms mod_3740_3661
example (n : Nat) (hn : 2 ≤ n) (h : n % 3960 = 1621) : Solvable n := mod_3960_1621 n hn h
#print axioms mod_3960_1621
example (n : Nat) (hn : 2 ≤ n) (h : n % 4290 = 4201) : Solvable n := mod_4290_4201 n hn h
#print axioms mod_4290_4201
example (n : Nat) (hn : 2 ≤ n) (h : n % 5005 = 4971) : Solvable n := mod_5005_4971 n hn h
#print axioms mod_5005_4971
example (n : Nat) (hn : 2 ≤ n) (h : n % 5610 = 5581) : Solvable n := mod_5610_5581 n hn h
#print axioms mod_5610_5581
example (n : Nat) (hn : 2 ≤ n) (h : n % 5720 = 501) : Solvable n := mod_5720_501 n hn h
#print axioms mod_5720_501
example (n : Nat) (hn : 2 ≤ n) (h : n % 5720 = 4461) : Solvable n := mod_5720_4461 n hn h
#print axioms mod_5720_4461
example (n : Nat) (hn : 2 ≤ n) (h : n % 6630 = 6541) : Solvable n := mod_6630_6541 n hn h
#print axioms mod_6630_6541
example (n : Nat) (hn : 2 ≤ n) (h : n % 8415 = 4321) : Solvable n := mod_8415_4321 n hn h
#print axioms mod_8415_4321
example (n : Nat) (hn : 2 ≤ n) (h : n % 8415 = 6616) : Solvable n := mod_8415_6616 n hn h
#print axioms mod_8415_6616
example (n : Nat) (hn : 2 ≤ n) (h : n % 8580 = 3661) : Solvable n := mod_8580_3661 n hn h
#print axioms mod_8580_3661
example (n : Nat) (hn : 2 ≤ n) (h : n % 8580 = 6781) : Solvable n := mod_8580_6781 n hn h
#print axioms mod_8580_6781
example (n : Nat) (hn : 2 ≤ n) (h : n % 8580 = 7441) : Solvable n := mod_8580_7441 n hn h
#print axioms mod_8580_7441
example (n : Nat) (hn : 2 ≤ n) (h : n % 8580 = 7561) : Solvable n := mod_8580_7561 n hn h
#print axioms mod_8580_7561
example (n : Nat) (hn : 2 ≤ n) (h : n % 8580 = 8341) : Solvable n := mod_8580_8341 n hn h
#print axioms mod_8580_8341
example (n : Nat) (hn : 2 ≤ n) (h : n % 9945 = 9811) : Solvable n := mod_9945_9811 n hn h
#print axioms mod_9945_9811
example (n : Nat) (hn : 2 ≤ n) (h : n % 11220 = 1741) : Solvable n := mod_11220_1741 n hn h
#print axioms mod_11220_1741
example (n : Nat) (hn : 2 ≤ n) (h : n % 11220 = 4801) : Solvable n := mod_11220_4801 n hn h
#print axioms mod_11220_4801
example (n : Nat) (hn : 2 ≤ n) (h : n % 11220 = 8761) : Solvable n := mod_11220_8761 n hn h
#print axioms mod_11220_8761
example (n : Nat) (hn : 2 ≤ n) (h : n % 11220 = 8881) : Solvable n := mod_11220_8881 n hn h
#print axioms mod_11220_8881
example (n : Nat) (hn : 2 ≤ n) (h : n % 11220 = 10921) : Solvable n := mod_11220_10921 n hn h
#print axioms mod_11220_10921
example (n : Nat) (hn : 2 ≤ n) (h : n % 12155 = 12091) : Solvable n := mod_12155_12091 n hn h
#print axioms mod_12155_12091
example (n : Nat) (hn : 2 ≤ n) (h : n % 13090 = 1891) : Solvable n := mod_13090_1891 n hn h
#print axioms mod_13090_1891
example (n : Nat) (hn : 2 ≤ n) (h : n % 13090 = 11131) : Solvable n := mod_13090_11131 n hn h
#print axioms mod_13090_11131
example (n : Nat) (hn : 2 ≤ n) (h : n % 15470 = 3151) : Solvable n := mod_15470_3151 n hn h
#print axioms mod_15470_3151
example (n : Nat) (hn : 2 ≤ n) (h : n % 15470 = 13161) : Solvable n := mod_15470_13161 n hn h
#print axioms mod_15470_13161
example (n : Nat) (hn : 2 ≤ n) (h : n % 19635 = 5986) : Solvable n := mod_19635_5986 n hn h
#print axioms mod_19635_5986
example (n : Nat) (hn : 2 ≤ n) (h : n % 19635 = 17536) : Solvable n := mod_19635_17536 n hn h
#print axioms mod_19635_17536
example (n : Nat) (hn : 2 ≤ n) (h : n % 19890 = 8011) : Solvable n := mod_19890_8011 n hn h
#print axioms mod_19890_8011
example (n : Nat) (hn : 2 ≤ n) (h : n % 19890 = 15661) : Solvable n := mod_19890_15661 n hn h
#print axioms mod_19890_15661
example (n : Nat) (hn : 2 ≤ n) (h : n % 24310 = 22181) : Solvable n := mod_24310_22181 n hn h
#print axioms mod_24310_22181
example (n : Nat) (hn : 2 ≤ n) (h : n % 36465 = 1186) : Solvable n := mod_36465_1186 n hn h
#print axioms mod_36465_1186
example (n : Nat) (hn : 2 ≤ n) (h : n % 36465 = 28726) : Solvable n := mod_36465_28726 n hn h
#print axioms mod_36465_28726
example (n : Nat) (hn : 2 ≤ n) (h : n % 78540 = 62581) : Solvable n := mod_78540_62581 n hn h
#print axioms mod_78540_62581
example (n : Nat) (hn : 2 ≤ n) (h : n % 78540 = 71821) : Solvable n := mod_78540_71821 n hn h
#print axioms mod_78540_71821
example (n : Nat) (hn : 2 ≤ n) (h : n % 109395 = 108091) : Solvable n := mod_109395_108091 n hn h
#print axioms mod_109395_108091
example (n : Nat) (hn : 2 ≤ n) (h : n % 120120 = 77281) : Solvable n := mod_120120_77281 n hn h
#print axioms mod_120120_77281
example (n : Nat) (hn : 2 ≤ n) (h : n % 120120 = 95761) : Solvable n := mod_120120_95761 n hn h
#print axioms mod_120120_95761
example (n : Nat) (hn : 2 ≤ n) (h : n % 145860 = 23161) : Solvable n := mod_145860_23161 n hn h
#print axioms mod_145860_23161
example (n : Nat) (hn : 2 ≤ n) (h : n % 145860 = 62941) : Solvable n := mod_145860_62941 n hn h
#print axioms mod_145860_62941
example (n : Nat) (hn : 2 ≤ n) (h : n % 145860 = 129241) : Solvable n := mod_145860_129241 n hn h
#print axioms mod_145860_129241
example (n : Nat) (hn : 2 ≤ n) (h : n % 2 = 0) : Solvable n := mod_2_0 n hn h
#print axioms mod_2_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 0) : Solvable n := mod_3_0 n hn h
#print axioms mod_3_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 7 = 0) : Solvable n := mod_7_0 n hn h
#print axioms mod_7_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 11 = 0) : Solvable n := mod_11_0 n hn h
#print axioms mod_11_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 13 = 0) : Solvable n := mod_13_0 n hn h
#print axioms mod_13_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 17 = 0) : Solvable n := mod_17_0 n hn h
#print axioms mod_17_0
example (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := mod_5_2 n hn h
#print axioms mod_5_2
example (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 0) : Solvable n := mod_5_0 n hn h
#print axioms mod_5_0
end FiveOverN
