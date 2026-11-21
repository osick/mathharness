import FiveOverN.Key

namespace FiveOverN

theorem mod_5993075_5983671 (n : Nat) (hn : 2 ≤ n) (h : n % 5993075 = 5983671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5993075 * t + 5983671 := ⟨n / 5993075, by omega⟩
  exact keyI _ (1876819 * t + 1873874) 2945 (1 * t + 1) 407 1876819 (by omega) (by omega) (by omega)

theorem mod_6015240_356581 (n : Nat) (hn : 2 ≤ n) (h : n % 6015240 = 356581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6015240 * t + 356581 := ⟨n / 6015240, by omega⟩
  exact key _ (1203048 * t + 71424) 539 (6015240 * t * t + 713701 * t + 21172) 1116 ((539 * t + 32) * (6015240 * t + 356581)) ((6015240 * t + 356581) * (1078 * t + 64)) 2232
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6051720_4497901 (n : Nat) (hn : 2 ≤ n) (h : n % 6051720 = 4497901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6051720 * t + 4497901 := ⟨n / 6051720, by omega⟩
  exact key _ (1210344 * t + 899928) 1739 (807360 * t + 600065) 3 (232 * (6051720 * t + 4497901)) ((6051720 * t + 4497901) * (403448 * t + 299976)) (5217 * t + 3879)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6135240_267121 (n : Nat) (hn : 2 ≤ n) (h : n % 6135240 = 267121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6135240 * t + 267121 := ⟨n / 6135240, by omega⟩
  exact key _ (1227048 * t + 53621) 984 (268105 * t + 11673) 29 (43 * (6135240 * t + 267121)) ((6135240 * t + 267121) * (42312 * t + 1849)) (28536 * t + 1247)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6135240_865681 (n : Nat) (hn : 2 ≤ n) (h : n % 6135240 = 865681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6135240 * t + 865681 := ⟨n / 6135240, by omega⟩
  exact key _ (1227048 * t + 173333) 984 (180815 * t + 25513) 43 (29 * (6135240 * t + 865681)) ((6135240 * t + 865681) * (28536 * t + 4031)) (42312 * t + 5977)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6135240_3334741 (n : Nat) (hn : 2 ≤ n) (h : n % 6135240 = 3334741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6135240 * t + 3334741 := ⟨n / 6135240, by omega⟩
  exact key _ (1227048 * t + 667145) 984 (6135240 * t * t + 6670466 * t + 1813096) 29 ((984 * t + 535) * (6135240 * t + 3334741)) ((6135240 * t + 3334741) * (42312 * t + 23005)) 1247
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6135240_5953441 (n : Nat) (hn : 2 ≤ n) (h : n % 6135240 = 5953441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6135240 * t + 5953441 := ⟨n / 6135240, by omega⟩
  exact key _ (1227048 * t + 1190885) 984 (1 * t + 1) 29 (984 * t + 955) ((6135240 * t + 5953441) * (42312 * t + 41065)) (1247 * (6135240 * t + 5953441))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6196575_4203046 (n : Nat) (hn : 2 ≤ n) (h : n % 6196575 = 4203046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6196575 * t + 4203046 := ⟨n / 6196575, by omega⟩
  exact keyI _ (4619 * t + 3133) 6105 (1 * t + 2) 203 4619 (by omega) (by omega) (by omega)

theorem mod_6196945_6109251 (n : Nat) (hn : 2 ≤ n) (h : n % 6196945 = 6109251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6196945 * t + 6109251 := ⟨n / 6196945, by omega⟩
  exact keyI _ (2136149 * t + 2105920) 30229 (1 * t + 1) 41 2136149 (by omega) (by omega) (by omega)

theorem mod_6291450_3805651 (n : Nat) (hn : 2 ≤ n) (h : n % 6291450 = 3805651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6291450 * t + 3805651 := ⟨n / 6291450, by omega⟩
  exact keyI _ 55 22878 17 (1349 * t + 816) 1349 (by omega) (by omega) (by omega)

theorem mod_6291450_6290101 (n : Nat) (hn : 2 ≤ n) (h : n % 6291450 = 6290101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6291450 * t + 6290101 := ⟨n / 6291450, by omega⟩
  exact key _ (1258290 * t + 1258290) 1349 (17) 55 22878 ((6291450 * t + 6290101) * (22878 * t + 22878)) ((6291450 * t + 6290101) * (55 * t + 55))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6349420_529341 (n : Nat) (hn : 2 ≤ n) (h : n % 6349420 = 529341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6349420 * t + 529341 := ⟨n / 6349420, by omega⟩
  exact key _ (1269884 * t + 106172) 1519 (6349420 * t * t + 1060201 * t + 44257) 76 ((1519 * t + 127) * (6349420 * t + 529341)) ((6349420 * t + 529341) * (16709 * t + 1397)) 836
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6349420_997501 (n : Nat) (hn : 2 ≤ n) (h : n % 6349420 = 997501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6349420 * t + 997501 := ⟨n / 6349420, by omega⟩
  exact key _ (1269884 * t + 199804) 1519 (79420 * t + 12477) 44 (19 * (6349420 * t + 997501)) ((6349420 * t + 997501) * (28861 * t + 4541)) (66836 * t + 10516)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6349420_5035381 (n : Nat) (hn : 2 ≤ n) (h : n % 6349420 = 5035381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6349420 * t + 5035381 := ⟨n / 6349420, by omega⟩
  exact key _ (1269884 * t + 1007380) 1519 (183920 * t + 145857) 19 (44 * (6349420 * t + 5035381)) ((6349420 * t + 5035381) * (66836 * t + 53020)) (28861 * t + 22895)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6407275_6351346 (n : Nat) (hn : 2 ≤ n) (h : n % 6407275 = 6351346) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6407275 * t + 6351346 := ⟨n / 6407275, by omega⟩
  exact keyI _ (1103794 * t + 1094159) 9635 (1 * t + 1) 133 1103794 (by omega) (by omega) (by omega)

theorem mod_6411730_5865081 (n : Nat) (hn : 2 ≤ n) (h : n % 6411730 = 5865081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6411730 * t + 5865081 := ⟨n / 6411730, by omega⟩
  exact keyI _ (406509 * t + 371851) 34658 (1 * t + 1) 37 406509 (by omega) (by omega) (by omega)

theorem mod_6411730_6005221 (n : Nat) (hn : 2 ≤ n) (h : n % 6411730 = 6005221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6411730 * t + 6005221 := ⟨n / 6411730, by omega⟩
  exact keyI _ (546649 * t + 511991) 34658 (1 * t + 1) 37 546649 (by omega) (by omega) (by omega)

theorem mod_6434670_2115481 (n : Nat) (hn : 2 ≤ n) (h : n % 6434670 = 2115481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6434670 * t + 2115481 := ⟨n / 6434670, by omega⟩
  exact key _ (1286934 * t + 423555) 2294 (1573605 * t + 517343) 1 (561 * (6434670 * t + 2115481)) ((6434670 * t + 2115481) * (1286934 * t + 423555)) (2294 * t + 755)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6469080_150781 (n : Nat) (hn : 2 ≤ n) (h : n % 6469080 = 150781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6469080 * t + 150781 := ⟨n / 6469080, by omega⟩
  exact key _ (1293816 * t + 30504) 1739 (6469080 * t * t + 303301 * t + 3555) 124 ((1739 * t + 41) * (6469080 * t + 150781)) ((6469080 * t + 150781) * (10434 * t + 246)) 744
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6469080_2251261 (n : Nat) (hn : 2 ≤ n) (h : n % 6469080 = 2251261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6469080 * t + 2251261 := ⟨n / 6469080, by omega⟩
  exact key _ (1293816 * t + 450401) 744 (15120605 * t + 5262020) 1 (1739 * (6469080 * t + 2251261)) ((6469080 * t + 2251261) * (1293816 * t + 450401)) (744 * t + 259)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6469080_2598541 (n : Nat) (hn : 2 ≤ n) (h : n % 6469080 = 2598541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6469080 * t + 2598541 := ⟨n / 6469080, by omega⟩
  exact key _ (1293816 * t + 520056) 1739 (6469080 * t * t + 5198821 * t + 1044497) 124 ((1739 * t + 699) * (6469080 * t + 2598541)) ((6469080 * t + 2598541) * (10434 * t + 4194)) 744
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6469080_6378061 (n : Nat) (hn : 2 ≤ n) (h : n % 6469080 = 6378061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6469080 * t + 6378061 := ⟨n / 6469080, by omega⟩
  exact key _ (1293816 * t + 1275960) 1739 (1 * t + 1) 24 (1739 * t + 1715) ((6469080 * t + 6378061) * (53909 * t + 53165)) (744 * (6469080 * t + 6378061))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6469080_6452461 (n : Nat) (hn : 2 ≤ n) (h : n % 6469080 = 6452461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6469080 * t + 6452461 := ⟨n / 6469080, by omega⟩
  exact key _ (1293816 * t + 1290840) 1739 (1 * t + 1) 4 (1739 * t + 1735) ((6469080 * t + 6452461) * (323454 * t + 322710)) (744 * (6469080 * t + 6452461))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6488209_4021200 (n : Nat) (hn : 2 ≤ n) (h : n % 6488209 = 4021200) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6488209 * t + 4021200 := ⟨n / 6488209, by omega⟩
  exact keyII _ (263 * t + 163) 2467 263 2 (1 * t + 10) (by omega) (by omega) (by omega)

theorem mod_6488209_5796519 (n : Nat) (hn : 2 ≤ n) (h : n % 6488209 = 5796519) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6488209 * t + 5796519 := ⟨n / 6488209, by omega⟩
  exact keyII _ (2467 * t + 2204) 263 2467 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_6558360_6527641 (n : Nat) (hn : 2 ≤ n) (h : n % 6558360 = 6527641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6558360 * t + 6527641 := ⟨n / 6558360, by omega⟩
  exact key _ (1311672 * t + 1311629) 30504 (1 * t + 1) 1 (30504 * t + 30503) ((6558360 * t + 6527641) * (1311672 * t + 1311629)) (43 * (6558360 * t + 6527641))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6634620_2021221 (n : Nat) (hn : 2 ≤ n) (h : n % 6634620 = 2021221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6634620 * t + 2021221 := ⟨n / 6634620, by omega⟩
  exact key _ (1326924 * t + 404424) 899 (6634620 * t * t + 4043341 * t + 616034) 12 ((899 * t + 274) * (6634620 * t + 2021221)) ((6634620 * t + 2021221) * (110577 * t + 33702)) 1476
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6634620_6368041 (n : Nat) (hn : 2 ≤ n) (h : n % 6634620 = 6368041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6634620 * t + 6368041 := ⟨n / 6634620, by omega⟩
  exact key _ (1326924 * t + 1273788) 899 (1 * t + 1) 36 (899 * t + 863) ((6634620 * t + 6368041) * (36859 * t + 35383)) (1476 * (6634620 * t + 6368041))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6690585_5661316 (n : Nat) (hn : 2 ≤ n) (h : n % 6690585 = 5661316) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6690585 * t + 5661316 := ⟨n / 6690585, by omega⟩
  exact key _ (1338117 * t + 1132461) 989 (6690585 * t * t + 11323621 * t + 4791225) 33 ((989 * t + 837) * (6690585 * t + 5661316)) ((6690585 * t + 5661316) * (40549 * t + 34317)) 1353
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6705960_6612121 (n : Nat) (hn : 2 ≤ n) (h : n % 6705960 = 6612121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6705960 * t + 6612121 := ⟨n / 6705960, by omega⟩
  exact keyI _ (70319 * t + 69335) 984 (1 * t + 1) 1363 70319 (by omega) (by omega) (by omega)

theorem mod_6705960_6635641 (n : Nat) (hn : 2 ≤ n) (h : n % 6705960 = 6635641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6705960 * t + 6635641 := ⟨n / 6705960, by omega⟩
  exact keyI _ (93839 * t + 92855) 984 (1 * t + 1) 1363 93839 (by omega) (by omega) (by omega)

theorem mod_6740035_3057621 (n : Nat) (hn : 2 ≤ n) (h : n % 6740035 = 3057621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6740035 * t + 3057621 := ⟨n / 6740035, by omega⟩
  exact keyI _ 43 31349 3 (10464 * t + 4747) 10464 (by omega) (by omega) (by omega)

theorem mod_6777300_6612121 (n : Nat) (hn : 2 ≤ n) (h : n % 6777300 = 6612121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777300 * t + 6612121 := ⟨n / 6777300, by omega⟩
  exact keyI _ (1853819 * t + 1808637) 45182 (1 * t + 1) 30 1853819 (by omega) (by omega) (by omega)

theorem mod_6777870_543031 (n : Nat) (hn : 2 ≤ n) (h : n % 6777870 = 543031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777870 * t + 543031 := ⟨n / 6777870, by omega⟩
  exact key _ (1355574 * t + 108813) 1034 (373635 * t + 29935) 23 (57 * (6777870 * t + 543031)) ((6777870 * t + 543031) * (58938 * t + 4731)) (23782 * t + 1909)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6777870_1722931 (n : Nat) (hn : 2 ≤ n) (h : n % 6777870 = 1722931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777870 * t + 1722931 := ⟨n / 6777870, by omega⟩
  exact key _ (1355574 * t + 344793) 1034 (6777870 * t * t + 3446896 * t + 438231) 1 ((1034 * t + 263) * (6777870 * t + 1722931)) ((6777870 * t + 1722931) * (1355574 * t + 344793)) 1311
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6777870_3715651 (n : Nat) (hn : 2 ≤ n) (h : n % 6777870 = 3715651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777870 * t + 3715651 := ⟨n / 6777870, by omega⟩
  exact key _ (1355574 * t + 743337) 1034 (8593605 * t + 4711043) 1 (1311 * (6777870 * t + 3715651)) ((6777870 * t + 3715651) * (1355574 * t + 743337)) (1034 * t + 567)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6777870_5419951 (n : Nat) (hn : 2 ≤ n) (h : n % 6777870 = 5419951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777870 * t + 5419951 := ⟨n / 6777870, by omega⟩
  exact key _ (1355574 * t + 1084197) 1034 (6555 * t + 5243) (1 * (6777870 * t + 5419951)) 1311 (1355574 * t + 1084197) ((6777870 * t + 5419951) * (1034 * t + 827))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6777870_6770281 (n : Nat) (hn : 2 ≤ n) (h : n % 6777870 = 6770281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6777870 * t + 6770281 := ⟨n / 6777870, by omega⟩
  exact key _ (1355574 * t + 1354263) 1034 (1 * t + 1) 1 (1034 * t + 1033) ((6777870 * t + 6770281) * (1355574 * t + 1354263)) (1311 * (6777870 * t + 6770281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6782335_6776351 (n : Nat) (hn : 2 ≤ n) (h : n % 6782335 = 6776351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6782335 * t + 6776351 := ⟨n / 6782335, by omega⟩
  exact key _ (1356467 * t + 1355574) 1519 (1 * t + 1) 1 (1519 * t + 1518) ((6782335 * t + 6776351) * (1356467 * t + 1355574)) (893 * (6782335 * t + 6776351))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6958260_6859081 (n : Nat) (hn : 2 ≤ n) (h : n % 6958260 = 6859081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6958260 * t + 6859081 := ⟨n / 6958260, by omega⟩
  exact keyI _ (26099 * t + 25727) 372 (1 * t + 1) 3741 26099 (by omega) (by omega) (by omega)

theorem mod_6981480_493021 (n : Nat) (hn : 2 ≤ n) (h : n % 6981480 = 493021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6981480 * t + 493021 := ⟨n / 6981480, by omega⟩
  exact key _ (1396296 * t + 99416) 4059 (6981480 * t * t + 990101 * t + 35103) 8 ((4059 * t + 289) * (6981480 * t + 493021)) ((6981480 * t + 493021) * (174537 * t + 12427)) 344
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6981480_1684981 (n : Nat) (hn : 2 ≤ n) (h : n % 6981480 = 1684981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6981480 * t + 1684981 := ⟨n / 6981480, by omega⟩
  exact key _ (1396296 * t + 337808) 4059 (6981480 * t * t + 3374021 * t + 407650) 8 ((4059 * t + 982) * (6981480 * t + 1684981)) ((6981480 * t + 1684981) * (174537 * t + 42226)) 344
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6981480_6839821 (n : Nat) (hn : 2 ≤ n) (h : n % 6981480 = 6839821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6981480 * t + 6839821 := ⟨n / 6981480, by omega⟩
  exact key _ (1396296 * t + 1368776) 4059 (6981480 * t * t + 13683701 * t + 6705013) 8 ((4059 * t + 3979) * (6981480 * t + 6839821)) ((6981480 * t + 6839821) * (174537 * t + 171097)) 344
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6985230_1979251 (n : Nat) (hn : 2 ≤ n) (h : n % 6985230 = 1979251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6985230 * t + 1979251 := ⟨n / 6985230, by omega⟩
  exact key _ (1397046 * t + 395937) 434 (6985230 * t * t + 3958936 * t + 560940) 87 ((434 * t + 123) * (6985230 * t + 1979251)) ((6985230 * t + 1979251) * (16058 * t + 4551)) 3219
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6985230_2429911 (n : Nat) (hn : 2 ≤ n) (h : n % 6985230 = 2429911) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6985230 * t + 2429911 := ⟨n / 6985230, by omega⟩
  exact key _ (1397046 * t + 486069) 434 (1786545 * t + 621475) 29 (111 * (6985230 * t + 2429911)) ((6985230 * t + 2429911) * (48174 * t + 16761)) (12586 * t + 4379)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6985230_5584531 (n : Nat) (hn : 2 ≤ n) (h : n % 6985230 = 5584531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6985230 * t + 5584531 := ⟨n / 6985230, by omega⟩
  exact key _ (1397046 * t + 1116993) 434 (16095 * t + 12875) 3219 (1 * (6985230 * t + 5584531)) ((6985230 * t + 5584531) * (434 * t + 347)) (1397046 * t + 1116993)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6985230_5773321 (n : Nat) (hn : 2 ≤ n) (h : n % 6985230 = 5773321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6985230 * t + 5773321 := ⟨n / 6985230, by omega⟩
  exact key _ (1397046 * t + 1155308) 3219 (941780 * t + 778385) 1 (434 * (6985230 * t + 5773321)) ((6985230 * t + 5773321) * (1397046 * t + 1155308)) (3219 * t + 2662)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_6999475_6981976 (n : Nat) (hn : 2 ≤ n) (h : n % 6999475 = 6981976) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 6999475 * t + 6981976 := ⟨n / 6999475, by omega⟩
  exact key _ (1399895 * t + 1399895) 17499 (16) 5 279979 ((6999475 * t + 6981976) * (279979 * t + 279979)) ((6999475 * t + 6981976) * (5 * t + 5))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7003210_1833881 (n : Nat) (hn : 2 ≤ n) (h : n % 7003210 = 1833881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7003210 * t + 1833881 := ⟨n / 7003210, by omega⟩
  exact keyI _ (569 * t + 149) 1558 (1 * t + 3) 899 569 (by omega) (by omega) (by omega)

theorem mod_7003210_7002641 (n : Nat) (hn : 2 ≤ n) (h : n % 7003210 = 7002641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7003210 * t + 7002641 := ⟨n / 7003210, by omega⟩
  exact keyI _ (19175749 * t + 19174191) 1558 (1 * t + 1) 899 19175749 (by omega) (by omega) (by omega)

theorem mod_7054050_1710481 (n : Nat) (hn : 2 ≤ n) (h : n % 7054050 = 1710481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7054050 * t + 1710481 := ⟨n / 7054050, by omega⟩
  exact key _ (1410810 * t + 342555) 2294 (1891125 * t + 458564) 1 (615 * (7054050 * t + 1710481)) ((7054050 * t + 1710481) * (1410810 * t + 342555)) (2294 * t + 557)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7054050_6421381 (n : Nat) (hn : 2 ≤ n) (h : n % 7054050 = 6421381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7054050 * t + 6421381 := ⟨n / 7054050, by omega⟩
  exact key _ (1410810 * t + 1284735) 2294 (1 * t + 1) 205 (2294 * t + 2089) ((7054050 * t + 6421381) * (6882 * t + 6267)) (615 * (7054050 * t + 6421381))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7121675_4216026 (n : Nat) (hn : 2 ≤ n) (h : n % 7121675 = 4216026) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7121675 * t + 4216026 := ⟨n / 7121675, by omega⟩
  exact keyI _ 5 284867 28 (10174 * t + 6023) 10174 (by omega) (by omega) (by omega)

theorem mod_7130310_348331 (n : Nat) (hn : 2 ≤ n) (h : n % 7130310 = 348331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7130310 * t + 348331 := ⟨n / 7130310, by omega⟩
  exact key _ (1426062 * t + 78309) 43214 (5445 * t + 266) 1 (33 * (7130310 * t + 348331)) ((7130310 * t + 348331) * (1426062 * t + 78309)) (43214 * t + 2373)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7139535_1245661 (n : Nat) (hn : 2 ≤ n) (h : n % 7139535 = 1245661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7139535 * t + 1245661 := ⟨n / 7139535, by omega⟩
  exact key _ (1427907 * t + 249288) 779 (7139535 * t * t + 2492101 * t + 217471) 13 ((779 * t + 136) * (7139535 * t + 1245661)) ((7139535 * t + 1245661) * (109839 * t + 19176)) 1833
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7139535_2464606 (n : Nat) (hn : 2 ≤ n) (h : n % 7139535 = 2464606) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7139535 * t + 2464606 := ⟨n / 7139535, by omega⟩
  exact key _ (1427907 * t + 493077) 779 (430755 * t + 148699) 39 (47 * (7139535 * t + 2464606)) ((7139535 * t + 2464606) * (36613 * t + 12643)) (30381 * t + 10491)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7139535_6643846 (n : Nat) (hn : 2 ≤ n) (h : n % 7139535 = 6643846) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7139535 * t + 6643846 := ⟨n / 7139535, by omega⟩
  exact key _ (1427907 * t + 1328925) 779 (7139535 * t * t + 13288471 * t + 6183297) 13 ((779 * t + 725) * (7139535 * t + 6643846)) ((7139535 * t + 6643846) * (109839 * t + 102225)) 1833
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7167825_3776851 (n : Nat) (hn : 2 ≤ n) (h : n % 7167825 = 3776851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7167825 * t + 3776851 := ⟨n / 7167825, by omega⟩
  exact keyI _ (81899 * t + 43154) 38745 (1 * t + 1) 37 81899 (by omega) (by omega) (by omega)

theorem mod_7167825_7066081 (n : Nat) (hn : 2 ≤ n) (h : n % 7167825 = 7066081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7167825 * t + 7066081 := ⟨n / 7167825, by omega⟩
  exact key _ (1433565 * t + 1415340) 10619 (1 * t + 1) 135 (10619 * t + 10484) ((7167825 * t + 7066081) * (10619 * t + 10484)) (135 * (7167825 * t + 7066081))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7167825_7085926 (n : Nat) (hn : 2 ≤ n) (h : n % 7167825 = 7085926) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7167825 * t + 7085926 := ⟨n / 7167825, by omega⟩
  exact keyI _ (3390974 * t + 3352229) 38745 (1 * t + 1) 37 3390974 (by omega) (by omega) (by omega)

theorem mod_7174020_5111401 (n : Nat) (hn : 2 ≤ n) (h : n % 7174020 = 5111401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7174020 * t + 5111401 := ⟨n / 7174020, by omega⟩
  exact key _ (1434804 * t + 1022721) 2204 (706335 * t + 503255) 3 (217 * (7174020 * t + 5111401)) ((7174020 * t + 5111401) * (478268 * t + 340907)) (6612 * t + 4713)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7174020_7012321 (n : Nat) (hn : 2 ≤ n) (h : n % 7174020 = 7012321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7174020 * t + 7012321 := ⟨n / 7174020, by omega⟩
  exact key _ (1434804 * t + 1402905) 2204 (9765 * t + 9545) 217 (3 * (7174020 * t + 7012321)) ((7174020 * t + 7012321) * (6612 * t + 6465)) (478268 * t + 467635)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7264950_3787771 (n : Nat) (hn : 2 ≤ n) (h : n % 7264950 = 3787771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7264950 * t + 3787771 := ⟨n / 7264950, by omega⟩
  exact key _ (1452990 * t + 757680) 629 (4446750 * t + 2318429) 6 (385 * (7264950 * t + 3787771)) ((7264950 * t + 3787771) * (242165 * t + 126280)) (3774 * t + 1968)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7268849_2180599 (n : Nat) (hn : 2 ≤ n) (h : n % 7268849 = 2180599) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7268849 * t + 2180599 := ⟨n / 7268849, by omega⟩
  exact keyII _ (10 * t + 3) 557 10 261 (1 * t + 56) (by omega) (by omega) (by omega)

theorem mod_7278180_7163521 (n : Nat) (hn : 2 ≤ n) (h : n % 7278180 = 7163521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7278180 * t + 7163521 := ⟨n / 7278180, by omega⟩
  exact keyI _ (5459 * t + 5373) 86 (1 * t + 1) 16926 5459 (by omega) (by omega) (by omega)

theorem mod_7318600_3382381 (n : Nat) (hn : 2 ≤ n) (h : n % 7318600 = 3382381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7318600 * t + 3382381 := ⟨n / 7318600, by omega⟩
  exact key _ (1463720 * t + 676545) 344 (1 * t + 1) 185 (344 * t + 159) ((7318600 * t + 3382381) * (7912 * t + 3657)) (4255 * (7318600 * t + 3382381))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7318600_6531081 (n : Nat) (hn : 2 ≤ n) (h : n % 7318600 = 6531081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7318600 * t + 6531081 := ⟨n / 7318600, by omega⟩
  exact key _ (1463720 * t + 1306285) 344 (1 * t + 1) 37 (344 * t + 307) ((7318600 * t + 6531081) * (39560 * t + 35305)) (4255 * (7318600 * t + 6531081))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7386680_7224281 (n : Nat) (hn : 2 ≤ n) (h : n % 7386680 = 7224281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7386680 * t + 7224281 := ⟨n / 7386680, by omega⟩
  exact key _ (1477336 * t + 1445997) 5704 (7386680 * t * t + 14454266 * t + 7071031) 1 ((5704 * t + 5583) * (7386680 * t + 7224281)) ((7386680 * t + 7224281) * (1477336 * t + 1445997)) 259
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7478130_1139341 (n : Nat) (hn : 2 ≤ n) (h : n % 7478130 = 1139341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7478130 * t + 1139341 := ⟨n / 7478130, by omega⟩
  exact key _ (1495626 * t + 227943) 374 (859785 * t + 130994) 93 (43 * (7478130 * t + 1139341)) ((7478130 * t + 1139341) * (16082 * t + 2451)) (34782 * t + 5301)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7509150_7113331 (n : Nat) (hn : 2 ≤ n) (h : n % 7509150 = 7113331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7509150 * t + 7113331 := ⟨n / 7509150, by omega⟩
  exact keyI _ (10529 * t + 9974) 555 (1 * t + 1) 2706 10529 (by omega) (by omega) (by omega)

theorem mod_7564650_5867401 (n : Nat) (hn : 2 ≤ n) (h : n % 7564650 = 5867401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7564650 * t + 5867401 := ⟨n / 7564650, by omega⟩
  exact keyI _ (60749 * t + 47119) 13630 (1 * t + 1) 111 60749 (by omega) (by omega) (by omega)

theorem mod_7564650_7503901 (n : Nat) (hn : 2 ≤ n) (h : n % 7564650 = 7503901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7564650 * t + 7503901 := ⟨n / 7564650, by omega⟩
  exact keyI _ (1697249 * t + 1683619) 13630 (1 * t + 1) 111 1697249 (by omega) (by omega) (by omega)

theorem mod_7605540_7262101 (n : Nat) (hn : 2 ≤ n) (h : n % 7605540 = 7262101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7605540 * t + 7262101 := ⟨n / 7605540, by omega⟩
  exact key _ (1521108 * t + 1452629) 1044 (1 * t + 1) 47 (1044 * t + 997) ((7605540 * t + 7262101) * (32364 * t + 30907)) (1457 * (7605540 * t + 7262101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7650490_7625191 (n : Nat) (hn : 2 ≤ n) (h : n % 7650490 = 7625191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7650490 * t + 7625191 := ⟨n / 7650490, by omega⟩
  exact key _ (1530098 * t + 1529974) 24679 (1 * t + 1) 2 (24679 * t + 24677) ((7650490 * t + 7625191) * (765049 * t + 764987)) (62 * (7650490 * t + 7625191))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7782005_2642991 (n : Nat) (hn : 2 ≤ n) (h : n % 7782005 = 2642991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7782005 * t + 2642991 := ⟨n / 7782005, by omega⟩
  exact key _ (1556401 * t + 528836) 1189 (7782005 * t * t + 5287171 * t + 898039) 7 ((1189 * t + 404) * (7782005 * t + 2642991)) ((7782005 * t + 2642991) * (222343 * t + 75548)) 1309
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7827720_2950321 (n : Nat) (hn : 2 ≤ n) (h : n % 7827720 = 2950321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7827720 * t + 2950321 := ⟨n / 7827720, by omega⟩
  exact key _ (1565544 * t + 590261) 984 (7827720 * t * t + 5901626 * t + 1112367) 37 ((984 * t + 371) * (7827720 * t + 2950321)) ((7827720 * t + 2950321) * (42312 * t + 15953)) 1591
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7827720_6864181 (n : Nat) (hn : 2 ≤ n) (h : n % 7827720 = 6864181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7827720 * t + 6864181 := ⟨n / 7827720, by omega⟩
  exact key _ (1565544 * t + 1373033) 984 (7827720 * t * t + 13729346 * t + 6020110) 37 ((984 * t + 863) * (7827720 * t + 6864181)) ((7827720 * t + 6864181) * (42312 * t + 37109)) 1591
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7853230_1022141 (n : Nat) (hn : 2 ≤ n) (h : n % 7853230 = 1022141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7853230 * t + 1022141 := ⟨n / 7853230, by omega⟩
  exact key _ (1570646 * t + 204732) 1519 (7853230 * t * t + 2045801 * t + 133235) 47 ((1519 * t + 198) * (7853230 * t + 1022141)) ((7853230 * t + 1022141) * (33418 * t + 4356)) 1034
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7994590_4420171 (n : Nat) (hn : 2 ≤ n) (h : n % 7994590 = 4420171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7994590 * t + 4420171 := ⟨n / 7994590, by omega⟩
  exact key _ (1598918 * t + 884493) 2294 (7994590 * t * t + 8842636 * t + 2445160) 41 ((2294 * t + 1269) * (7994590 * t + 4420171)) ((7994590 * t + 4420171) * (38998 * t + 21573)) 697
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_7994590_7849411 (n : Nat) (hn : 2 ≤ n) (h : n % 7994590 = 7849411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 7994590 * t + 7849411 := ⟨n / 7994590, by omega⟩
  exact key _ (1598918 * t + 1570341) 2294 (1 * t + 1) 41 (2294 * t + 2253) ((7994590 * t + 7849411) * (38998 * t + 38301)) (697 * (7994590 * t + 7849411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8054860_7996741 (n : Nat) (hn : 2 ≤ n) (h : n % 8054860 = 7996741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8054860 * t + 7996741 := ⟨n / 8054860, by omega⟩
  exact keyI _ (2375199 * t + 2358061) 17138 (1 * t + 1) 94 2375199 (by omega) (by omega) (by omega)

theorem mod_8086350_1383031 (n : Nat) (hn : 2 ≤ n) (h : n % 8086350 = 1383031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8086350 * t + 1383031 := ⟨n / 8086350, by omega⟩
  exact key _ (1617270 * t + 277065) 2294 (8086350 * t * t + 2768356 * t + 236936) 1 ((2294 * t + 393) * (8086350 * t + 1383031)) ((8086350 * t + 1383031) * (1617270 * t + 277065)) 705
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8086350_7904281 (n : Nat) (hn : 2 ≤ n) (h : n % 8086350 = 7904281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8086350 * t + 7904281 := ⟨n / 8086350, by omega⟩
  exact key _ (1617270 * t + 1581315) 2294 (10575 * t + 10337) 235 (3 * (8086350 * t + 7904281)) ((8086350 * t + 7904281) * (6882 * t + 6729)) (539090 * t + 527105)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8197950_8177551 (n : Nat) (hn : 2 ≤ n) (h : n % 8197950 = 8177551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8197950 * t + 8177551 := ⟨n / 8197950, by omega⟩
  exact key _ (1639590 * t + 1636310) 3999 (20500 * t + 20449) 41 (10 * (8197950 * t + 8177551)) ((8197950 * t + 8177551) * (39990 * t + 39910)) (163959 * t + 163631)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8201050_7563401 (n : Nat) (hn : 2 ≤ n) (h : n % 8201050 = 7563401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8201050 * t + 7563401 := ⟨n / 8201050, by omega⟩
  exact keyI _ 55 29822 23 (1299 * t + 1198) 1299 (by omega) (by omega) (by omega)

theorem mod_8201050_8199751 (n : Nat) (hn : 2 ≤ n) (h : n % 8201050 = 8199751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8201050 * t + 8199751 := ⟨n / 8201050, by omega⟩
  exact key _ (1640210 * t + 1640210) 1299 (23) 55 29822 ((8201050 * t + 8199751) * (29822 * t + 29822)) ((8201050 * t + 8199751) * (55 * t + 55))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8270684_5512785 (n : Nat) (hn : 2 ≤ n) (h : n % 8270684 = 5512785) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8270684 * t + 5512785 := ⟨n / 8270684, by omega⟩
  exact keyII _ (3 * t + 2) 3013 3 183 (1 * t + 1005) (by omega) (by omega) (by omega)

theorem mod_8293275_2619001 (n : Nat) (hn : 2 ≤ n) (h : n % 8293275 = 2619001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8293275 * t + 2619001 := ⟨n / 8293275, by omega⟩
  exact key _ (1658655 * t + 523980) 899 (1 * t + 1) 615 (899 * t + 284) ((8293275 * t + 2619001) * (2697 * t + 852)) (1845 * (8293275 * t + 2619001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8321115_263206 (n : Nat) (hn : 2 ≤ n) (h : n % 8321115 = 263206) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8321115 * t + 263206 := ⟨n / 8321115, by omega⟩
  exact keyI _ 1073 1551 1 (2624 * t + 83) 2624 (by omega) (by omega) (by omega)

theorem mod_8321115_2735281 (n : Nat) (hn : 2 ≤ n) (h : n % 8321115 = 2735281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8321115 * t + 2735281 := ⟨n / 8321115, by omega⟩
  exact key _ (1664223 * t + 547404) 1739 (52635 * t + 17302) 87 (11 * (8321115 * t + 2735281)) ((8321115 * t + 2735281) * (19129 * t + 6292)) (151293 * t + 49764)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8382450_508501 (n : Nat) (hn : 2 ≤ n) (h : n % 8382450 = 508501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8382450 * t + 508501 := ⟨n / 8382450, by omega⟩
  exact key _ (1676490 * t + 135230) 167649 (8382450 * t * t + 1184651 * t + 41017) 10 ((167649 * t + 13523) * (8382450 * t + 508501)) ((8382450 * t + 508501) * (167649 * t + 13523)) 10
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8450600_8446281 (n : Nat) (hn : 2 ≤ n) (h : n % 8450600 = 8446281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8450600 * t + 8446281 := ⟨n / 8450600, by omega⟩
  exact keyI _ (21334879 * t + 21323975) 10904 (1 * t + 1) 155 21334879 (by omega) (by omega) (by omega)

theorem mod_8548295_6177571 (n : Nat) (hn : 2 ≤ n) (h : n % 8548295 = 6177571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8548295 * t + 6177571 := ⟨n / 8548295, by omega⟩
  exact keyI _ (7244 * t + 5235) 2009 (1 * t + 1) 851 7244 (by omega) (by omega) (by omega)

theorem mod_8548295_8541051 (n : Nat) (hn : 2 ≤ n) (h : n % 8548295 = 8541051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8548295 * t + 8541051 := ⟨n / 8548295, by omega⟩
  exact keyI _ (2370724 * t + 2368715) 2009 (1 * t + 1) 851 2370724 (by omega) (by omega) (by omega)

theorem mod_8661865_8055116 (n : Nat) (hn : 2 ≤ n) (h : n % 8661865 = 8055116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8661865 * t + 8055116 := ⟨n / 8661865, by omega⟩
  exact keyI _ (414 * t + 385) 1271 (1 * t + 4) 1363 414 (by omega) (by omega) (by omega)

theorem mod_8661865_8661451 (n : Nat) (hn : 2 ≤ n) (h : n % 8661865 = 8661451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8661865 * t + 8661451 := ⟨n / 8661865, by omega⟩
  exact keyI _ (26592344 * t + 26591073) 1271 (1 * t + 1) 1363 26592344 (by omega) (by omega) (by omega)

theorem mod_8760675_2506351 (n : Nat) (hn : 2 ≤ n) (h : n % 8760675 = 2506351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8760675 * t + 2506351 := ⟨n / 8760675, by omega⟩
  exact key _ (1752135 * t + 501840) 2849 (1891125 * t + 541034) 1 (615 * (8760675 * t + 2506351)) ((8760675 * t + 2506351) * (1752135 * t + 501840)) (2849 * t + 816)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8760675_8748601 (n : Nat) (hn : 2 ≤ n) (h : n % 8760675 = 8748601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8760675 * t + 8748601 := ⟨n / 8760675, by omega⟩
  exact key _ (1752135 * t + 1750290) 2849 (1 * t + 1) 3 (2849 * t + 2846) ((8760675 * t + 8748601) * (584045 * t + 583430)) (615 * (8760675 * t + 8748601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8774550_1194931 (n : Nat) (hn : 2 ≤ n) (h : n % 8774550 = 1194931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8774550 * t + 1194931 := ⟨n / 8774550, by omega⟩
  exact key _ (1754910 * t + 239445) 2294 (325125 * t + 44276) 9 (85 * (8774550 * t + 1194931)) ((8774550 * t + 1194931) * (194990 * t + 26605)) (20646 * t + 2817)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8779330_4488681 (n : Nat) (hn : 2 ≤ n) (h : n % 8779330 = 4488681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8779330 * t + 4488681 := ⟨n / 8779330, by omega⟩
  exact key _ (1755866 * t + 898187) 2254 (8779330 * t * t + 8979616 * t + 2296118) 779 ((2254 * t + 1153) * (8779330 * t + 4488681)) ((8779330 * t + 4488681) * (2254 * t + 1153)) 779
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8794049_509763 (n : Nat) (hn : 2 ≤ n) (h : n % 8794049 = 509763) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8794049 * t + 509763 := ⟨n / 8794049, by omega⟩
  exact keyII _ (69 * t + 4) 2549 69 10 (1 * t + 37) (by omega) (by omega) (by omega)

theorem mod_8894985_3660601 (n : Nat) (hn : 2 ≤ n) (h : n % 8894985 = 3660601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8894985 * t + 3660601 := ⟨n / 8894985, by omega⟩
  exact key _ (1778997 * t + 732468) 1739 (1 * t + 1) 1023 (1739 * t + 716) ((8894985 * t + 3660601) * (1739 * t + 716)) (1023 * (8894985 * t + 3660601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8894985_5097916 (n : Nat) (hn : 2 ≤ n) (h : n % 8894985 = 5097916) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8894985 * t + 5097916 := ⟨n / 8894985, by omega⟩
  exact key _ (1778997 * t + 1019931) 1739 (8894985 * t * t + 10197571 * t + 2922727) 1 ((1739 * t + 997) * (8894985 * t + 5097916)) ((8894985 * t + 5097916) * (1778997 * t + 1019931)) 1023
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8900100_6087601 (n : Nat) (hn : 2 ≤ n) (h : n % 8900100 = 6087601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8900100 * t + 6087601 := ⟨n / 8900100, by omega⟩
  exact key _ (1780020 * t + 1217700) 899 (980100 * t + 670381) 20 (99 * (8900100 * t + 6087601)) ((8900100 * t + 6087601) * (89001 * t + 60885)) (17980 * t + 12300)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8900100_8634781 (n : Nat) (hn : 2 ≤ n) (h : n % 8900100 = 8634781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8900100 * t + 8634781 := ⟨n / 8900100, by omega⟩
  exact key _ (1780020 * t + 1727165) 1044 (1 * t + 1) 31 (1044 * t + 1013) ((8900100 * t + 8634781) * (57420 * t + 55715)) (1705 * (8900100 * t + 8634781))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_8902740_8858221 (n : Nat) (hn : 2 ≤ n) (h : n % 8902740 = 8858221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8902740 * t + 8858221 := ⟨n / 8902740, by omega⟩
  exact keyI _ (8399 * t + 8357) 42 (1 * t + 1) 42394 8399 (by omega) (by omega) (by omega)

theorem mod_8902740_8894341 (n : Nat) (hn : 2 ≤ n) (h : n % 8902740 = 8894341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8902740 * t + 8894341 := ⟨n / 8902740, by omega⟩
  exact keyI _ (44519 * t + 44477) 42 (1 * t + 1) 42394 44519 (by omega) (by omega) (by omega)

theorem mod_8973240_6077461 (n : Nat) (hn : 2 ≤ n) (h : n % 8973240 = 6077461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8973240 * t + 6077461 := ⟨n / 8973240, by omega⟩
  exact key _ (1794648 * t + 1215561) 344 (1 * t + 1) 111 (344 * t + 233) ((8973240 * t + 6077461) * (16168 * t + 10951)) (5217 * (8973240 * t + 6077461))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9079245_4335346 (n : Nat) (hn : 2 ≤ n) (h : n % 9079245 = 4335346) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9079245 * t + 4335346 := ⟨n / 9079245, by omega⟩
  exact key _ (1815849 * t + 869193) 10619 (16245 * t + 7757) 9 (19 * (9079245 * t + 4335346)) ((9079245 * t + 4335346) * (201761 * t + 96577)) (95571 * t + 45747)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9079245_7028596 (n : Nat) (hn : 2 ≤ n) (h : n % 9079245 = 7028596) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9079245 * t + 7028596 := ⟨n / 9079245, by omega⟩
  exact key _ (1815849 * t + 1407843) 10619 (7695 * t + 5957) 19 (9 * (9079245 * t + 7028596)) ((9079245 * t + 7028596) * (95571 * t + 74097)) (201761 * t + 156427)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9135390_1615771 (n : Nat) (hn : 2 ≤ n) (h : n % 9135390 = 1615771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9135390 * t + 1615771 := ⟨n / 9135390, by omega⟩
  exact key _ (1827078 * t + 323361) 1034 (15611445 * t + 2761187) 1 (1767 * (9135390 * t + 1615771)) ((9135390 * t + 1615771) * (1827078 * t + 323361)) (1034 * t + 183)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9135390_3930541 (n : Nat) (hn : 2 ≤ n) (h : n % 9135390 = 3930541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9135390 * t + 3930541 := ⟨n / 9135390, by omega⟩
  exact key _ (1827078 * t + 786315) 1034 (1 * t + 1) 589 (1034 * t + 445) ((9135390 * t + 3930541) * (3102 * t + 1335)) (1767 * (9135390 * t + 3930541))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9135390_4142581 (n : Nat) (hn : 2 ≤ n) (h : n % 9135390 = 4142581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9135390 * t + 4142581 := ⟨n / 9135390, by omega⟩
  exact key _ (1827078 * t + 828723) 1034 (9135390 * t * t + 8286196 * t + 1878985) 1 ((1034 * t + 469) * (9135390 * t + 4142581)) ((9135390 * t + 4142581) * (1827078 * t + 828723)) 1767
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9164530_1176231 (n : Nat) (hn : 2 ≤ n) (h : n % 9164530 = 1176231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9164530 * t + 1176231 := ⟨n / 9164530, by omega⟩
  exact key _ (1832906 * t + 235705) 2294 (9164530 * t * t + 2354756 * t + 151259) 1 ((2294 * t + 295) * (9164530 * t + 1176231)) ((9164530 * t + 1176231) * (1832906 * t + 235705)) 799
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9164530_3685091 (n : Nat) (hn : 2 ≤ n) (h : n % 9164530 = 3685091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9164530 * t + 3685091 := ⟨n / 9164530, by omega⟩
  exact key _ (1832906 * t + 737477) 2294 (187765 * t + 75501) 17 (47 * (9164530 * t + 3685091)) ((9164530 * t + 3685091) * (107818 * t + 43381)) (38998 * t + 15691)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9164530_6497571 (n : Nat) (hn : 2 ≤ n) (h : n % 9164530 = 6497571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9164530 * t + 6497571 := ⟨n / 9164530, by omega⟩
  exact key _ (1832906 * t + 1299973) 2294 (9164530 * t * t + 12997436 * t + 4608347) 1 ((2294 * t + 1627) * (9164530 * t + 6497571)) ((9164530 * t + 6497571) * (1832906 * t + 1299973)) 799
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9238530_7948921 (n : Nat) (hn : 2 ≤ n) (h : n % 9238530 = 7948921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9238530 * t + 7948921 := ⟨n / 9238530, by omega⟩
  exact keyI _ (2099 * t + 1806) 923853 (1 * t + 441) 2 2099 (by omega) (by omega) (by omega)

theorem mod_9296280_7646941 (n : Nat) (hn : 2 ≤ n) (h : n % 9296280 = 7646941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9296280 * t + 7646941 := ⟨n / 9296280, by omega⟩
  exact key _ (1859256 * t + 1529633) 1224 (1 * t + 1) 217 (1224 * t + 1007) ((9296280 * t + 7646941) * (8568 * t + 7049)) (1519 * (9296280 * t + 7646941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9296600_2945381 (n : Nat) (hn : 2 ≤ n) (h : n % 9296600 = 2945381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9296600 * t + 2945381 := ⟨n / 9296600, by omega⟩
  exact key _ (1859320 * t + 589145) 344 (1 * t + 1) 235 (344 * t + 109) ((9296600 * t + 2945381) * (7912 * t + 2507)) (5405 * (9296600 * t + 2945381))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9366819_9184939 (n : Nat) (hn : 2 ≤ n) (h : n % 9366819 = 9184939) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9366819 * t + 9184939 := ⟨n / 9366819, by omega⟩
  exact keyII _ (103 * t + 101) 2 103 9094 (1 * t + 1) (by omega) (by omega) (by omega)

end FiveOverN
