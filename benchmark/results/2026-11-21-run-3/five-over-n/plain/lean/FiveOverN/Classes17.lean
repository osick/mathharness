import FiveOverN.Key

namespace FiveOverN

theorem mod_3999700_3927481 (n : Nat) (hn : 2 ≤ n) (h : n % 3999700 = 3927481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 3999700 * t + 3927481 := ⟨n / 3999700, by omega⟩
  exact keyI _ (1197379 * t + 1175759) 21620 (1 * t + 1) 37 1197379 (by omega) (by omega) (by omega)

theorem mod_4014035_4010331 (n : Nat) (hn : 2 ≤ n) (h : n % 4014035 = 4010331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4014035 * t + 4010331 := ⟨n / 4014035, by omega⟩
  exact key _ (802807 * t + 802807) 3704 (7) 31 25897 ((4014035 * t + 4010331) * (25897 * t + 25897)) ((4014035 * t + 4010331) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4020009_3364789 (n : Nat) (hn : 2 ≤ n) (h : n % 4020009 = 3364789) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4020009 * t + 3364789 := ⟨n / 4020009, by omega⟩
  exact keyII _ (2221 * t + 1859) 362 2221 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_4020009_3475858 (n : Nat) (hn : 2 ≤ n) (h : n % 4020009 = 3475858) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4020009 * t + 3475858 := ⟨n / 4020009, by omega⟩
  exact keyII _ (362 * t + 313) 2221 362 1 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_4043175_3807301 (n : Nat) (hn : 2 ≤ n) (h : n % 4043175 = 3807301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4043175 * t + 3807301 := ⟨n / 4043175, by omega⟩
  exact keyI _ (124874 * t + 117589) 7285 (1 * t + 1) 111 124874 (by omega) (by omega) (by omega)

theorem mod_4043175_3918301 (n : Nat) (hn : 2 ≤ n) (h : n % 4043175 = 3918301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4043175 * t + 3918301 := ⟨n / 4043175, by omega⟩
  exact keyI _ (235874 * t + 228589) 7285 (1 * t + 1) 111 235874 (by omega) (by omega) (by omega)

theorem mod_4059825_2832901 (n : Nat) (hn : 2 ≤ n) (h : n % 4059825 = 2832901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4059825 * t + 2832901 := ⟨n / 4059825, by omega⟩
  exact key _ (811965 * t + 567150) 2849 (4059825 * t * t + 5668651 * t + 1978755) 5 ((2849 * t + 1990) * (4059825 * t + 2832901)) ((4059825 * t + 2832901) * (162393 * t + 113430)) 285
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4152450_4106281 (n : Nat) (hn : 2 ≤ n) (h : n % 4152450 = 4106281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4152450 * t + 4106281 := ⟨n / 4152450, by omega⟩
  exact keyI _ (1310429 * t + 1295859) 14570 (1 * t + 1) 57 1310429 (by omega) (by omega) (by omega)

theorem mod_4178955_3964816 (n : Nat) (hn : 2 ≤ n) (h : n % 4178955 = 3964816) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4178955 * t + 3964816 := ⟨n / 4178955, by omega⟩
  exact keyI _ 11 75981 118 (644 * t + 611) 644 (by omega) (by omega) (by omega)

theorem mod_4184845_4130981 (n : Nat) (hn : 2 ≤ n) (h : n % 4184845 = 4130981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4184845 * t + 4130981 := ⟨n / 4184845, by omega⟩
  exact key _ (836969 * t + 826500) 1519 (1 * t + 1) 19 (1519 * t + 1500) ((4184845 * t + 4130981) * (44051 * t + 43500)) (551 * (4184845 * t + 4130981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4232430_492841 (n : Nat) (hn : 2 ≤ n) (h : n % 4232430 = 492841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4232430 * t + 492841 := ⟨n / 4232430, by omega⟩
  exact key _ (846486 * t + 98642) 369 (26312180 * t + 3063895) 1 (2294 * (4232430 * t + 492841)) ((4232430 * t + 492841) * (846486 * t + 98642)) (369 * t + 43)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4232430_2247751 (n : Nat) (hn : 2 ≤ n) (h : n % 4232430 = 2247751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4232430 * t + 2247751 := ⟨n / 4232430, by omega⟩
  exact key _ (846486 * t + 449624) 369 (711140 * t + 377671) 37 (62 * (4232430 * t + 2247751)) ((4232430 * t + 2247751) * (22878 * t + 12152)) (13653 * t + 7252)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4232430_3383281 (n : Nat) (hn : 2 ≤ n) (h : n % 4232430 = 3383281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4232430 * t + 3383281 := ⟨n / 4232430, by omega⟩
  exact key _ (846486 * t + 677115) 2294 (1845 * t + 1475) 369 (1 * (4232430 * t + 3383281)) ((4232430 * t + 3383281) * (2294 * t + 1835)) (846486 * t + 677115)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4232430_3792871 (n : Nat) (hn : 2 ≤ n) (h : n % 4232430 = 3792871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4232430 * t + 3792871 := ⟨n / 4232430, by omega⟩
  exact key _ (846486 * t + 759033) 2294 (680805 * t + 610100) 1 (369 * (4232430 * t + 3792871)) ((4232430 * t + 3792871) * (846486 * t + 759033)) (2294 * t + 2057)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4232430_4224601 (n : Nat) (hn : 2 ≤ n) (h : n % 4232430 = 4224601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4232430 * t + 4224601 := ⟨n / 4232430, by omega⟩
  exact key _ (846486 * t + 845379) 2294 (1 * t + 1) 3 (2294 * t + 2291) ((4232430 * t + 4224601) * (282162 * t + 281793)) (369 * (4232430 * t + 4224601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4295330_3705781 (n : Nat) (hn : 2 ≤ n) (h : n % 4295330 = 3705781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4295330 * t + 3705781 := ⟨n / 4295330, by omega⟩
  exact key _ (859066 * t + 743478) 11609 (13690 * t + 11811) 2 (37 * (4295330 * t + 3705781)) ((4295330 * t + 3705781) * (429533 * t + 371739)) (23218 * t + 20094)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4323450_2034151 (n : Nat) (hn : 2 ≤ n) (h : n % 4323450 = 2034151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4323450 * t + 2034151 := ⟨n / 4323450, by omega⟩
  exact keyI _ (37499 * t + 17643) 432345 (1 * t + 12) 2 37499 (by omega) (by omega) (by omega)

theorem mod_4323450_4285951 (n : Nat) (hn : 2 ≤ n) (h : n % 4323450 = 4285951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4323450 * t + 4285951 := ⟨n / 4323450, by omega⟩
  exact keyI _ (49847249 * t + 49414904) 432345 (1 * t + 1) 2 49847249 (by omega) (by omega) (by omega)

theorem mod_4323450_4307101 (n : Nat) (hn : 2 ≤ n) (h : n % 4323450 = 4307101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4323450 * t + 4307101 := ⟨n / 4323450, by omega⟩
  exact keyI _ (10049 * t + 10011) 38 (1 * t + 1) 22755 10049 (by omega) (by omega) (by omega)

theorem mod_4328370_2498491 (n : Nat) (hn : 2 ≤ n) (h : n % 4328370 = 2498491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4328370 * t + 2498491 := ⟨n / 4328370, by omega⟩
  exact key _ (865674 * t + 499790) 459 (4328370 * t * t + 4997441 * t + 1442484) 41 ((459 * t + 265) * (4328370 * t + 2498491)) ((4328370 * t + 2498491) * (21114 * t + 12190)) 1886
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4328370_3941281 (n : Nat) (hn : 2 ≤ n) (h : n % 4328370 = 3941281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4328370 * t + 3941281 := ⟨n / 4328370, by omega⟩
  exact key _ (865674 * t + 788348) 459 (1 * t + 1) 41 (459 * t + 418) ((4328370 * t + 3941281) * (21114 * t + 19228)) (1886 * (4328370 * t + 3941281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4338620_1430001 (n : Nat) (hn : 2 ≤ n) (h : n % 4338620 = 1430001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4338620 * t + 1430001 := ⟨n / 4338620, by omega⟩
  exact key _ (867724 * t + 286385) 1924 (92455 * t + 30473) 11 (41 * (4338620 * t + 1430001)) ((4338620 * t + 1430001) * (78884 * t + 26035)) (21164 * t + 6985)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4338620_3540681 (n : Nat) (hn : 2 ≤ n) (h : n % 4338620 = 3540681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4338620 * t + 3540681 := ⟨n / 4338620, by omega⟩
  exact key _ (867724 * t + 708521) 1924 (24805 * t + 20243) 41 (11 * (4338620 * t + 3540681)) ((4338620 * t + 3540681) * (21164 * t + 17281)) (78884 * t + 64411)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4338620_4244241 (n : Nat) (hn : 2 ≤ n) (h : n % 4338620 = 4244241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4338620 * t + 4244241 := ⟨n / 4338620, by omega⟩
  exact key _ (867724 * t + 849233) 1924 (1 * t + 1) 41 (1924 * t + 1883) ((4338620 * t + 4244241) * (21164 * t + 20713)) (451 * (4338620 * t + 4244241))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4338620_4255681 (n : Nat) (hn : 2 ≤ n) (h : n % 4338620 = 4255681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4338620 * t + 4255681 := ⟨n / 4338620, by omega⟩
  exact keyI _ (8579 * t + 8415) 164 (1 * t + 1) 5291 8579 (by omega) (by omega) (by omega)

theorem mod_4338620_4330041 (n : Nat) (hn : 2 ≤ n) (h : n % 4338620 = 4330041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4338620 * t + 4330041 := ⟨n / 4338620, by omega⟩
  exact keyI _ (82939 * t + 82775) 164 (1 * t + 1) 5291 82939 (by omega) (by omega) (by omega)

theorem mod_4344340_4053141 (n : Nat) (hn : 2 ≤ n) (h : n % 4344340 = 4053141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4344340 * t + 4053141 := ⟨n / 4344340, by omega⟩
  exact key _ (868868 * t + 810901) 1364 (1 * t + 1) 91 (1364 * t + 1273) ((4344340 * t + 4053141) * (9548 * t + 8911)) (637 * (4344340 * t + 4053141))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4358970_3041641 (n : Nat) (hn : 2 ≤ n) (h : n % 4358970 = 3041641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4358970 * t + 3041641 := ⟨n / 4358970, by omega⟩
  exact key _ (871794 * t + 608454) 629 (152460 * t + 106385) 63 (22 * (4358970 * t + 3041641)) ((4358970 * t + 3041641) * (13838 * t + 9658)) (39627 * t + 27657)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4402490_4402321 (n : Nat) (hn : 2 ≤ n) (h : n % 4402490 = 4402321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4402490 * t + 4402321 := ⟨n / 4402490, by omega⟩
  exact keyI _ (989909 * t + 989871) 38 (1 * t + 1) 23171 989909 (by omega) (by omega) (by omega)

theorem mod_4450050_3073051 (n : Nat) (hn : 2 ≤ n) (h : n % 4450050 = 3073051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4450050 * t + 3073051 := ⟨n / 4450050, by omega⟩
  exact key _ (890010 * t + 614790) 899 (4450050 * t * t + 6147001 * t + 2122764) 165 ((899 * t + 621) * (4450050 * t + 3073051)) ((4450050 * t + 3073051) * (5394 * t + 3726)) 990
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4450050_3216601 (n : Nat) (hn : 2 ≤ n) (h : n % 4450050 = 3216601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4450050 * t + 3216601 := ⟨n / 4450050, by omega⟩
  exact key _ (890010 * t + 643500) 899 (4450050 * t * t + 6434101 * t + 2325685) 165 ((899 * t + 650) * (4450050 * t + 3216601)) ((4450050 * t + 3216601) * (5394 * t + 3900)) 990
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4450050_3632401 (n : Nat) (hn : 2 ≤ n) (h : n % 4450050 = 3632401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4450050 * t + 3632401 := ⟨n / 4450050, by omega⟩
  exact key _ (890010 * t + 726660) 899 (272250 * t + 222227) 18 (55 * (4450050 * t + 3632401)) ((4450050 * t + 3632401) * (49445 * t + 40370)) (16182 * t + 13212)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4450050_4097701 (n : Nat) (hn : 2 ≤ n) (h : n % 4450050 = 4097701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4450050 * t + 4097701 := ⟨n / 4450050, by omega⟩
  exact key _ (890010 * t + 819720) 899 (980100 * t + 902497) 5 (198 * (4450050 * t + 4097701)) ((4450050 * t + 4097701) * (178002 * t + 163944)) (4495 * t + 4140)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4451370_663601 (n : Nat) (hn : 2 ≤ n) (h : n % 4451370 = 663601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4451370 * t + 663601 := ⟨n / 4451370, by omega⟩
  exact key _ (890274 * t + 137063) 21714 (8405 * t + 1253) 1 (41 * (4451370 * t + 663601)) ((4451370 * t + 663601) * (890274 * t + 137063)) (21714 * t + 3343)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4451370_2353891 (n : Nat) (hn : 2 ≤ n) (h : n % 4451370 = 2353891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4451370 * t + 2353891 := ⟨n / 4451370, by omega⟩
  exact key _ (890274 * t + 470844) 329 (4451370 * t * t + 4708111 * t + 1244915) 1 ((329 * t + 174) * (4451370 * t + 2353891)) ((4451370 * t + 2353891) * (890274 * t + 470844)) 2706
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4451370_3539341 (n : Nat) (hn : 2 ≤ n) (h : n % 4451370 = 3539341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4451370 * t + 3539341 := ⟨n / 4451370, by omega⟩
  exact key _ (890274 * t + 712211) 21714 (205 * t + 163) 41 (1 * (4451370 * t + 3539341)) ((4451370 * t + 3539341) * (21714 * t + 17371)) (890274 * t + 712211)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4484770_4199001 (n : Nat) (hn : 2 ≤ n) (h : n % 4484770 = 4199001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4484770 * t + 4199001 := ⟨n / 4484770, by omega⟩
  exact key _ (896954 * t + 840259) 2294 (4484770 * t * t + 8400296 * t + 3933589) 17 ((2294 * t + 2149) * (4484770 * t + 4199001)) ((4484770 * t + 4199001) * (52762 * t + 49427)) 391
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4557355_3645476 (n : Nat) (hn : 2 ≤ n) (h : n % 4557355 = 3645476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4557355 * t + 3645476 := ⟨n / 4557355, by omega⟩
  exact keyI _ 1 911471 408 (2234 * t + 1787) 2234 (by omega) (by omega) (by omega)

theorem mod_4559940_4097521 (n : Nat) (hn : 2 ≤ n) (h : n % 4559940 = 4097521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4559940 * t + 4097521 := ⟨n / 4559940, by omega⟩
  exact keyI _ 188 4851 1 (5039 * t + 4528) 5039 (by omega) (by omega) (by omega)

theorem mod_4582265_4489361 (n : Nat) (hn : 2 ≤ n) (h : n % 4582265 = 4489361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4582265 * t + 4489361 := ⟨n / 4582265, by omega⟩
  exact keyI _ (1529 * t + 1498) 31 (1 * t + 1) 29563 1529 (by omega) (by omega) (by omega)

theorem mod_4582265_4580736 (n : Nat) (hn : 2 ≤ n) (h : n % 4582265 = 4580736) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4582265 * t + 4580736 := ⟨n / 4582265, by omega⟩
  exact keyI _ (92904 * t + 92873) 31 (1 * t + 1) 29563 92904 (by omega) (by omega) (by omega)

theorem mod_4623150_2270521 (n : Nat) (hn : 2 ≤ n) (h : n % 4623150 = 2270521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4623150 * t + 2270521 := ⟨n / 4623150, by omega⟩
  exact key _ (924630 * t + 454230) 629 (4623150 * t * t + 4541671 * t + 1115407) 14 ((629 * t + 309) * (4623150 * t + 2270521)) ((4623150 * t + 2270521) * (66045 * t + 32445)) 1470
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4623150_2895271 (n : Nat) (hn : 2 ≤ n) (h : n % 4623150 = 2895271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4623150 * t + 2895271 := ⟨n / 4623150, by omega⟩
  exact key _ (924630 * t + 579180) 629 (4623150 * t * t + 5791171 * t + 1813572) 14 ((629 * t + 394) * (4623150 * t + 2895271)) ((4623150 * t + 2895271) * (66045 * t + 41370)) 1470
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4656820_2301181 (n : Nat) (hn : 2 ≤ n) (h : n % 4656820 = 2301181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4656820 * t + 2301181 := ⟨n / 4656820, by omega⟩
  exact key _ (931364 * t + 460288) 259 (16164020 * t + 7987497) 4 (899 * (4656820 * t + 2301181)) ((4656820 * t + 2301181) * (232841 * t + 115072)) (1036 * t + 512)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4759690_2516541 (n : Nat) (hn : 2 ≤ n) (h : n % 4759690 = 2516541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4759690 * t + 2516541 := ⟨n / 4759690, by omega⟩
  exact key _ (951938 * t + 503464) 779 (4759690 * t * t + 5033861 * t + 1330957) 611 ((779 * t + 412) * (4759690 * t + 2516541)) ((4759690 * t + 2516541) * (1558 * t + 824)) 1222
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4778550_1427581 (n : Nat) (hn : 2 ≤ n) (h : n % 4778550 = 1427581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4778550 * t + 1427581 := ⟨n / 4778550, by omega⟩
  exact key _ (955710 * t + 287640) 10619 (4778550 * t * t + 2865781 * t + 429659) 45 ((10619 * t + 3196) * (4778550 * t + 1427581)) ((4778550 * t + 1427581) * (21238 * t + 6392)) 90
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4778550_4747681 (n : Nat) (hn : 2 ≤ n) (h : n % 4778550 = 4747681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4778550 * t + 4747681 := ⟨n / 4778550, by omega⟩
  exact key _ (955710 * t + 951660) 10619 (1 * t + 1) 45 (10619 * t + 10574) ((4778550 * t + 4747681) * (21238 * t + 21148)) (90 * (4778550 * t + 4747681))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4794460_752581 (n : Nat) (hn : 2 ≤ n) (h : n % 4794460 = 752581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4794460 * t + 752581 := ⟨n / 4794460, by omega⟩
  exact keyI _ 589 1628 3 (739 * t + 116) 739 (by omega) (by omega) (by omega)

theorem mod_4830210_4819501 (n : Nat) (hn : 2 ≤ n) (h : n % 4830210 = 4819501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4830210 * t + 4819501 := ⟨n / 4830210, by omega⟩
  exact keyI _ (31123259 * t + 31054256) 69003 (1 * t + 1) 14 31123259 (by omega) (by omega) (by omega)

theorem mod_4839230_4805711 (n : Nat) (hn : 2 ≤ n) (h : n % 4839230 = 4805711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4839230 * t + 4805711 := ⟨n / 4839230, by omega⟩
  exact key _ (967846 * t + 967817) 33374 (1 * t + 1) 1 (33374 * t + 33373) ((4839230 * t + 4805711) * (967846 * t + 967817)) (29 * (4839230 * t + 4805711))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4851810_4551301 (n : Nat) (hn : 2 ≤ n) (h : n % 4851810 = 4551301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4851810 * t + 4551301 := ⟨n / 4851810, by omega⟩
  exact key _ (970362 * t + 910719) 2294 (1 * t + 1) 141 (2294 * t + 2153) ((4851810 * t + 4551301) * (6882 * t + 6459)) (423 * (4851810 * t + 4551301))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4851810_4843171 (n : Nat) (hn : 2 ≤ n) (h : n % 4851810 = 4843171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4851810 * t + 4843171 := ⟨n / 4851810, by omega⟩
  exact key _ (970362 * t + 969093) 2294 (1 * t + 1) 3 (2294 * t + 2291) ((4851810 * t + 4843171) * (323454 * t + 323031)) (423 * (4851810 * t + 4843171))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4852120_2169441 (n : Nat) (hn : 2 ≤ n) (h : n % 4852120 = 2169441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4852120 * t + 2169441 := ⟨n / 4852120, by omega⟩
  exact key _ (970424 * t + 434000) 559 (1 * t + 2) 868 (559 * t + 250) ((4852120 * t + 2169441) * (1118 * t + 500)) (1736 * (4852120 * t + 2169441))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4899910_4785161 (n : Nat) (hn : 2 ≤ n) (h : n % 4899910 = 4785161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4899910 * t + 4785161 := ⟨n / 4899910, by omega⟩
  exact keyI _ (26859 * t + 26230) 629 (1 * t + 1) 1558 26859 (by omega) (by omega) (by omega)

theorem mod_4918770_4742191 (n : Nat) (hn : 2 ≤ n) (h : n % 4918770 = 4742191) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4918770 * t + 4742191 := ⟨n / 4918770, by omega⟩
  exact key _ (983754 * t + 948494) 279 (4918770 * t * t + 9484661 * t + 4572220) 1 ((279 * t + 269) * (4918770 * t + 4742191)) ((4918770 * t + 4742191) * (983754 * t + 948494)) 3526
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4918770_4900861 (n : Nat) (hn : 2 ≤ n) (h : n % 4918770 = 4900861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4918770 * t + 4900861 := ⟨n / 4918770, by omega⟩
  exact key _ (983754 * t + 980228) 279 (1 * t + 1) 1 (279 * t + 278) ((4918770 * t + 4900861) * (983754 * t + 980228)) (3526 * (4918770 * t + 4900861))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4920630_208261 (n : Nat) (hn : 2 ≤ n) (h : n % 4920630 = 208261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4920630 * t + 208261 := ⟨n / 4920630, by omega⟩
  exact keyI _ (33149 * t + 1403) 31746 (1 * t + 1) 31 33149 (by omega) (by omega) (by omega)

theorem mod_4920630_2944111 (n : Nat) (hn : 2 ≤ n) (h : n % 4920630 = 2944111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4920630 * t + 2944111 := ⟨n / 4920630, by omega⟩
  exact key _ (984126 * t + 591482) 13299 (13690 * t + 8191) 2 (37 * (4920630 * t + 2944111)) ((4920630 * t + 2944111) * (492063 * t + 295741)) (26598 * t + 15986)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4922460_4404961 (n : Nat) (hn : 2 ≤ n) (h : n % 4922460 = 4404961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4922460 * t + 4404961 := ⟨n / 4922460, by omega⟩
  exact keyI _ (53819 * t + 48161) 5658 (1 * t + 1) 174 53819 (by omega) (by omega) (by omega)

theorem mod_4922460_4868641 (n : Nat) (hn : 2 ≤ n) (h : n % 4922460 = 4868641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4922460 * t + 4868641 := ⟨n / 4922460, by omega⟩
  exact keyI _ (517499 * t + 511841) 5658 (1 * t + 1) 174 517499 (by omega) (by omega) (by omega)

theorem mod_4937835_4883971 (n : Nat) (hn : 2 ≤ n) (h : n % 4937835 = 4883971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4937835 * t + 4883971 := ⟨n / 4937835, by omega⟩
  exact key _ (987567 * t + 978918) 10619 (1 * t + 1) 93 (10619 * t + 10526) ((4937835 * t + 4883971) * (10619 * t + 10526)) (93 * (4937835 * t + 4883971))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4961320_2975701 (n : Nat) (hn : 2 ≤ n) (h : n % 4961320 = 2975701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4961320 * t + 2975701 := ⟨n / 4961320, by omega⟩
  exact keyI _ (1819 * t + 1091) 728 (1 * t + 1) 1363 1819 (by omega) (by omega) (by omega)

theorem mod_4982940_2804041 (n : Nat) (hn : 2 ≤ n) (h : n % 4982940 = 2804041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4982940 * t + 2804041 := ⟨n / 4982940, by omega⟩
  exact key _ (996588 * t + 560945) 684 (4982940 * t * t + 5608766 * t + 1578298) 47 ((684 * t + 385) * (4982940 * t + 2804041)) ((4982940 * t + 2804041) * (21204 * t + 11935)) 1457
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4989450_4505731 (n : Nat) (hn : 2 ≤ n) (h : n % 4989450 = 4505731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4989450 * t + 4505731 := ⟨n / 4989450, by omega⟩
  exact key _ (997890 * t + 901790) 3219 (1 * t + 1) 310 (3219 * t + 2909) ((4989450 * t + 4505731) * (3219 * t + 2909)) (310 * (4989450 * t + 4505731))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_4989450_4759021 (n : Nat) (hn : 2 ≤ n) (h : n % 4989450 = 4759021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4989450 * t + 4759021 := ⟨n / 4989450, by omega⟩
  exact keyI _ (9419 * t + 8984) 435 (1 * t + 1) 2294 9419 (by omega) (by omega) (by omega)

theorem mod_4991870_1035321 (n : Nat) (hn : 2 ≤ n) (h : n % 4991870 = 1035321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 4991870 * t + 1035321 := ⟨n / 4991870, by omega⟩
  exact key _ (998374 * t + 207176) 559 (4991870 * t * t + 2071201 * t + 214843) 1 ((559 * t + 116) * (4991870 * t + 1035321)) ((4991870 * t + 1035321) * (998374 * t + 207176)) 1786
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5019175_942656 (n : Nat) (hn : 2 ≤ n) (h : n % 5019175 = 942656) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5019175 * t + 942656 := ⟨n / 5019175, by omega⟩
  exact keyI _ 115 8729 11 (804 * t + 151) 804 (by omega) (by omega) (by omega)

theorem mod_5024550_5014501 (n : Nat) (hn : 2 ≤ n) (h : n % 5024550 = 5014501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5024550 * t + 5014501 := ⟨n / 5024550, by omega⟩
  exact key _ (1004910 * t + 1003835) 4674 (1 * t + 1) 5 (4674 * t + 4669) ((5024550 * t + 5014501) * (200982 * t + 200767)) (215 * (5024550 * t + 5014501))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5049915_1663156 (n : Nat) (hn : 2 ≤ n) (h : n % 5049915 = 1663156) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5049915 * t + 1663156 := ⟨n / 5049915, by omega⟩
  exact keyI _ 87 11609 4 (2924 * t + 963) 2924 (by omega) (by omega) (by omega)

theorem mod_5065865_283361 (n : Nat) (hn : 2 ≤ n) (h : n % 5065865 = 283361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5065865 * t + 283361 := ⟨n / 5065865, by omega⟩
  exact keyI _ (1609 * t + 90) 1519 (1 * t + 1) 667 1609 (by omega) (by omega) (by omega)

theorem mod_5065865_5064256 (n : Nat) (hn : 2 ≤ n) (h : n % 5065865 = 5064256) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5065865 * t + 5064256 := ⟨n / 5065865, by omega⟩
  exact keyI _ (4782504 * t + 4780985) 1519 (1 * t + 1) 667 4782504 (by omega) (by omega) (by omega)

theorem mod_5071290_5025301 (n : Nat) (hn : 2 ≤ n) (h : n % 5071290 = 5025301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5071290 * t + 5025301 := ⟨n / 5071290, by omega⟩
  exact key _ (1014258 * t + 1007534) 12369 (1 * t + 1) 82 (12369 * t + 12287) ((5071290 * t + 5025301) * (12369 * t + 12287)) (82 * (5071290 * t + 5025301))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5075290_3486591 (n : Nat) (hn : 2 ≤ n) (h : n % 5075290 = 3486591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5075290 * t + 3486591 := ⟨n / 5075290, by omega⟩
  exact keyI _ 946 1073 1 (2019 * t + 1387) 2019 (by omega) (by omega) (by omega)

theorem mod_5082770_880881 (n : Nat) (hn : 2 ≤ n) (h : n % 5082770 = 880881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5082770 * t + 880881 := ⟨n / 5082770, by omega⟩
  exact key _ (1016554 * t + 180596) 22099 (5082770 * t * t + 1783861 * t + 156493) 1 ((22099 * t + 3926) * (5082770 * t + 880881)) ((5082770 * t + 880881) * (1016554 * t + 180596)) 46
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5082770_2988371 (n : Nat) (hn : 2 ≤ n) (h : n % 5082770 = 2988371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5082770 * t + 2988371 := ⟨n / 5082770, by omega⟩
  exact key _ (1016554 * t + 602094) 22099 (5082770 * t * t + 5998841 * t + 1769980) 1 ((22099 * t + 13089) * (5082770 * t + 2988371)) ((5082770 * t + 2988371) * (1016554 * t + 602094)) 46
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5144295_1576771 (n : Nat) (hn : 2 ≤ n) (h : n % 5144295 = 1576771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5144295 * t + 1576771 := ⟨n / 5144295, by omega⟩
  exact keyI _ 13 79143 14 (5654 * t + 1733) 5654 (by omega) (by omega) (by omega)

theorem mod_5144295_5138641 (n : Nat) (hn : 2 ≤ n) (h : n % 5144295 = 5138641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5144295 * t + 5138641 := ⟨n / 5144295, by omega⟩
  exact key _ (1028859 * t + 1028859) 5654 (14) 13 79143 ((5144295 * t + 5138641) * (79143 * t + 79143)) ((5144295 * t + 5138641) * (13 * t + 13))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5172585_4602421 (n : Nat) (hn : 2 ≤ n) (h : n % 5172585 = 4602421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5172585 * t + 4602421 := ⟨n / 5172585, by omega⟩
  exact keyI _ (2894 * t + 2575) 319 (1 * t + 1) 3243 2894 (by omega) (by omega) (by omega)

theorem mod_5172585_5169691 (n : Nat) (hn : 2 ≤ n) (h : n % 5172585 = 5169691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5172585 * t + 5169691 := ⟨n / 5172585, by omega⟩
  exact keyI _ (570164 * t + 569845) 319 (1 * t + 1) 3243 570164 (by omega) (by omega) (by omega)

theorem mod_5193265_2496796 (n : Nat) (hn : 2 ≤ n) (h : n % 5193265 = 2496796) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5193265 * t + 2496796 := ⟨n / 5193265, by omega⟩
  exact keyI _ (2939 * t + 1413) 22099 (1 * t + 8) 47 2939 (by omega) (by omega) (by omega)

theorem mod_5256405_3473821 (n : Nat) (hn : 2 ≤ n) (h : n % 5256405 = 3473821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5256405 * t + 3473821 := ⟨n / 5256405, by omega⟩
  exact keyI _ (11969 * t + 7910) 4059 (1 * t + 1) 259 11969 (by omega) (by omega) (by omega)

theorem mod_5256405_5244436 (n : Nat) (hn : 2 ≤ n) (h : n % 5256405 = 5244436) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5256405 * t + 5244436 := ⟨n / 5256405, by omega⟩
  exact keyI _ (1782584 * t + 1778525) 4059 (1 * t + 1) 259 1782584 (by omega) (by omega) (by omega)

theorem mod_5258440_2266441 (n : Nat) (hn : 2 ≤ n) (h : n % 5258440 = 2266441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5258440 * t + 2266441 := ⟨n / 5258440, by omega⟩
  exact key _ (1051688 * t + 453805) 2584 (828245 * t + 356982) 1 (407 * (5258440 * t + 2266441)) ((5258440 * t + 2266441) * (1051688 * t + 453805)) (2584 * t + 1115)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5293715_4234616 (n : Nat) (hn : 2 ≤ n) (h : n % 5293715 = 4234616) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5293715 * t + 4234616 := ⟨n / 5293715, by omega⟩
  exact keyI _ 1 1058743 356 (2974 * t + 2379) 2974 (by omega) (by omega) (by omega)

theorem mod_5299140_4291561 (n : Nat) (hn : 2 ≤ n) (h : n % 5299140 = 4291561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5299140 * t + 4291561 := ⟨n / 5299140, by omega⟩
  exact key _ (1059828 * t + 858585) 1364 (1 * t + 1) 259 (1364 * t + 1105) ((5299140 * t + 4291561) * (4092 * t + 3315)) (777 * (5299140 * t + 4291561))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5299140_4322641 (n : Nat) (hn : 2 ≤ n) (h : n % 5299140 = 4322641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5299140 * t + 4322641 := ⟨n / 5299140, by omega⟩
  exact key _ (1059828 * t + 864801) 1364 (5299140 * t * t + 8646646 * t + 3527199) 3 ((1364 * t + 1113) * (5299140 * t + 4322641)) ((5299140 * t + 4322641) * (353276 * t + 288267)) 777
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5299140_5286121 (n : Nat) (hn : 2 ≤ n) (h : n % 5299140 = 5286121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5299140 * t + 5286121 := ⟨n / 5299140, by omega⟩
  exact key _ (1059828 * t + 1057497) 1364 (1 * t + 1) 3 (1364 * t + 1361) ((5299140 * t + 5286121) * (353276 * t + 352499)) (777 * (5299140 * t + 5286121))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5322660_2362081 (n : Nat) (hn : 2 ≤ n) (h : n % 5322660 = 2362081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5322660 * t + 2362081 := ⟨n / 5322660, by omega⟩
  exact key _ (1064532 * t + 472857) 2204 (166635 * t + 73949) 7 (69 * (5322660 * t + 2362081)) ((5322660 * t + 2362081) * (152076 * t + 67551)) (15428 * t + 6853)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5385965_5385641 (n : Nat) (hn : 2 ≤ n) (h : n % 5385965 = 5385641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5385965 * t + 5385641 := ⟨n / 5385965, by omega⟩
  exact keyI _ (714804 * t + 714761) 43 (1 * t + 1) 25051 714804 (by omega) (by omega) (by omega)

theorem mod_5398470_1856611 (n : Nat) (hn : 2 ≤ n) (h : n % 5398470 = 1856611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5398470 * t + 1856611 := ⟨n / 5398470, by omega⟩
  exact key _ (1079694 * t + 372134) 4059 (176890 * t + 60835) 2 (133 * (5398470 * t + 1856611)) ((5398470 * t + 1856611) * (539847 * t + 186067)) (8118 * t + 2798)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5398470_2287531 (n : Nat) (hn : 2 ≤ n) (h : n % 5398470 = 2287531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5398470 * t + 2287531 := ⟨n / 5398470, by omega⟩
  exact key _ (1079694 * t + 458318) 4059 (9310 * t + 3945) 38 (7 * (5398470 * t + 2287531)) ((5398470 * t + 2287531) * (28413 * t + 12061)) (154242 * t + 65474)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5405235_4291396 (n : Nat) (hn : 2 ≤ n) (h : n % 5405235 = 4291396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5405235 * t + 4291396 := ⟨n / 5405235, by omega⟩
  exact key _ (1081047 * t + 864831) 32759 (165 * t + 131) 33 (1 * (5405235 * t + 4291396)) ((5405235 * t + 4291396) * (32759 * t + 26207)) (1081047 * t + 864831)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5449180_5025541 (n : Nat) (hn : 2 ≤ n) (h : n % 5449180 = 5025541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5449180 * t + 5025541 := ⟨n / 5449180, by omega⟩
  exact key _ (1089836 * t + 1005268) 799 (1 * t + 1) 62 (799 * t + 737) ((5449180 * t + 5025541) * (17578 * t + 16214)) (1364 * (5449180 * t + 5025541))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5474115_2273896 (n : Nat) (hn : 2 ≤ n) (h : n % 5474115 = 2273896) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5474115 * t + 2273896 := ⟨n / 5474115, by omega⟩
  exact key _ (1094823 * t + 454977) 989 (5474115 * t * t + 4548781 * t + 944967) 1107 ((989 * t + 411) * (5474115 * t + 2273896)) ((5474115 * t + 2273896) * (989 * t + 411)) 1107
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5528850_1370551 (n : Nat) (hn : 2 ≤ n) (h : n % 5528850 = 1370551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5528850 * t + 1370551 := ⟨n / 5528850, by omega⟩
  exact key _ (1105770 * t + 274290) 899 (756450 * t + 187517) 10 (123 * (5528850 * t + 1370551)) ((5528850 * t + 1370551) * (110577 * t + 27429)) (8990 * t + 2230)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5528850_3849001 (n : Nat) (hn : 2 ≤ n) (h : n % 5528850 = 3849001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5528850 * t + 3849001 := ⟨n / 5528850, by omega⟩
  exact key _ (1105770 * t + 769980) 899 (5528850 * t * t + 7698901 * t + 2680172) 2 ((899 * t + 626) * (5528850 * t + 3849001)) ((5528850 * t + 3849001) * (552885 * t + 384990)) 1230
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5547410_2167461 (n : Nat) (hn : 2 ≤ n) (h : n % 5547410 = 2167461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5547410 * t + 2167461 := ⟨n / 5547410, by omega⟩
  exact key _ (1109482 * t + 433840) 1739 (5547410 * t * t + 4336661 * t + 847541) 319 ((1739 * t + 680) * (5547410 * t + 2167461)) ((5547410 * t + 2167461) * (3478 * t + 1360)) 638
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5547410_3510451 (n : Nat) (hn : 2 ≤ n) (h : n % 5547410 = 3510451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5547410 * t + 3510451 := ⟨n / 5547410, by omega⟩
  exact key _ (1109482 * t + 702438) 1739 (1 * t + 1) 638 (1739 * t + 1101) ((5547410 * t + 3510451) * (1739 * t + 1101)) (638 * (5547410 * t + 3510451))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5567855_5564351 (n : Nat) (hn : 2 ≤ n) (h : n % 5567855 = 5564351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5567855 * t + 5564351 := ⟨n / 5567855, by omega⟩
  exact keyI _ (1589 * t + 1588) 1 (1 * t + 1) 1113571 1589 (by omega) (by omega) (by omega)

theorem mod_5573025_2755531 (n : Nat) (hn : 2 ≤ n) (h : n % 5573025 = 2755531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5573025 * t + 2755531 := ⟨n / 5573025, by omega⟩
  exact keyI _ 423 2635 2 (1529 * t + 756) 1529 (by omega) (by omega) (by omega)

theorem mod_5573025_5571496 (n : Nat) (hn : 2 ≤ n) (h : n % 5573025 = 5571496) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5573025 * t + 5571496 := ⟨n / 5573025, by omega⟩
  exact key _ (1114605 * t + 1114605) 1529 (2) 423 2635 ((5573025 * t + 5571496) * (2635 * t + 2635)) ((5573025 * t + 5571496) * (423 * t + 423))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5609450_5338551 (n : Nat) (hn : 2 ≤ n) (h : n % 5609450 = 5338551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5609450 * t + 5338551 := ⟨n / 5609450, by omega⟩
  exact keyI _ (150849 * t + 143564) 7285 (1 * t + 1) 154 150849 (by omega) (by omega) (by omega)

theorem mod_5609450_5458601 (n : Nat) (hn : 2 ≤ n) (h : n % 5609450 = 5458601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5609450 * t + 5458601 := ⟨n / 5609450, by omega⟩
  exact keyI _ (270899 * t + 263614) 7285 (1 * t + 1) 154 270899 (by omega) (by omega) (by omega)

theorem mod_5638590_705871 (n : Nat) (hn : 2 ≤ n) (h : n % 5638590 = 705871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5638590 * t + 705871 := ⟨n / 5638590, by omega⟩
  exact key _ (1127718 * t + 141329) 774 (10614245 * t + 1328752) 1 (1457 * (5638590 * t + 705871)) ((5638590 * t + 705871) * (1127718 * t + 141329)) (774 * t + 97)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5638590_3066211 (n : Nat) (hn : 2 ≤ n) (h : n % 5638590 = 3066211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5638590 * t + 3066211 := ⟨n / 5638590, by omega⟩
  exact key _ (1127718 * t + 613397) 774 (5638590 * t * t + 6133196 * t + 1667797) 47 ((774 * t + 421) * (5638590 * t + 3066211)) ((5638590 * t + 3066211) * (23994 * t + 13051)) 1457
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5638590_4508641 (n : Nat) (hn : 2 ≤ n) (h : n % 5638590 = 4508641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5638590 * t + 4508641 := ⟨n / 5638590, by omega⟩
  exact key _ (1127718 * t + 901883) 774 (7285 * t + 5827) 1457 (1 * (5638590 * t + 4508641)) ((5638590 * t + 4508641) * (774 * t + 619)) (1127718 * t + 901883)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5675015_845426 (n : Nat) (hn : 2 ≤ n) (h : n % 5675015 = 845426) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5675015 * t + 845426 := ⟨n / 5675015, by omega⟩
  exact keyI _ (2289 * t + 341) 1135003 (1 * t + 496) 1 2289 (by omega) (by omega) (by omega)

theorem mod_5675015_5672726 (n : Nat) (hn : 2 ≤ n) (h : n % 5675015 = 5672726) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5675015 * t + 5672726 := ⟨n / 5675015, by omega⟩
  exact keyI _ (2813962014 * t + 2812827011) 1135003 (1 * t + 1) 1 2813962014 (by omega) (by omega) (by omega)

theorem mod_5689740_2110921 (n : Nat) (hn : 2 ≤ n) (h : n % 5689740 = 2110921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5689740 * t + 2110921 := ⟨n / 5689740, by omega⟩
  exact key _ (1137948 * t + 422313) 644 (821655 * t + 304838) 19 (93 * (5689740 * t + 2110921)) ((5689740 * t + 2110921) * (59892 * t + 22227)) (12236 * t + 4541)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5698575_3519001 (n : Nat) (hn : 2 ≤ n) (h : n % 5698575 = 3519001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5698575 * t + 3519001 := ⟨n / 5698575, by omega⟩
  exact keyI _ 43 26505 2 (13274 * t + 8197) 13274 (by omega) (by omega) (by omega)

theorem mod_5782175_5770101 (n : Nat) (hn : 2 ≤ n) (h : n % 5782175 = 5770101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5782175 * t + 5770101 := ⟨n / 5782175, by omega⟩
  exact keyI _ (9099 * t + 9080) 19 (1 * t + 1) 60865 9099 (by omega) (by omega) (by omega)

theorem mod_5800270_926801 (n : Nat) (hn : 2 ≤ n) (h : n % 5800270 = 926801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5800270 * t + 926801 := ⟨n / 5800270, by omega⟩
  exact key _ (1160054 * t + 191019) 28294 (8405 * t + 1343) 1 (41 * (5800270 * t + 926801)) ((5800270 * t + 926801) * (1160054 * t + 191019)) (28294 * t + 4659)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5800270_5749801 (n : Nat) (hn : 2 ≤ n) (h : n % 5800270 = 5749801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5800270 * t + 5749801 := ⟨n / 5800270, by omega⟩
  exact key _ (1160054 * t + 1152658) 13489 (1 * t + 1) 86 (13489 * t + 13403) ((5800270 * t + 5749801) * (13489 * t + 13403)) (86 * (5800270 * t + 5749801))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5929990_2396351 (n : Nat) (hn : 2 ≤ n) (h : n % 5929990 = 2396351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5929990 * t + 2396351 := ⟨n / 5929990, by omega⟩
  exact key _ (1185998 * t + 479853) 2914 (5929990 * t * t + 4795616 * t + 969560) 11 ((2914 * t + 1179) * (5929990 * t + 2396351)) ((5929990 * t + 2396351) * (107818 * t + 43623)) 407
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5929990_5506341 (n : Nat) (hn : 2 ≤ n) (h : n % 5929990 = 5506341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5929990 * t + 5506341 := ⟨n / 5929990, by omega⟩
  exact key _ (1185998 * t + 1101727) 2294 (1336445 * t + 1240967) 1 (517 * (5929990 * t + 5506341)) ((5929990 * t + 5506341) * (1185998 * t + 1101727)) (2294 * t + 2131)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5951845_4920546 (n : Nat) (hn : 2 ≤ n) (h : n % 5951845 = 4920546) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5951845 * t + 4920546 := ⟨n / 5951845, by omega⟩
  exact key _ (1190369 * t + 984227) 589 (434515 * t + 359225) 47 (43 * (5951845 * t + 4920546)) ((5951845 * t + 4920546) * (25327 * t + 20941)) (27683 * t + 22889)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5966730_732691 (n : Nat) (hn : 2 ≤ n) (h : n % 5966730 = 732691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5966730 * t + 732691 := ⟨n / 5966730, by omega⟩
  exact key _ (1193346 * t + 146657) 594 (5966730 * t * t + 1465976 * t + 90045) 287 ((594 * t + 73) * (5966730 * t + 732691)) ((5966730 * t + 732691) * (4158 * t + 511)) 2009
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5987340_4787641 (n : Nat) (hn : 2 ≤ n) (h : n % 5987340 = 4787641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5987340 * t + 4787641 := ⟨n / 5987340, by omega⟩
  exact key _ (1197468 * t + 957708) 899 (6660 * t + 5327) 1332 (1 * (5987340 * t + 4787641)) ((5987340 * t + 4787641) * (899 * t + 719)) (1197468 * t + 957708)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5987340_5866561 (n : Nat) (hn : 2 ≤ n) (h : n % 5987340 = 5866561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5987340 * t + 5866561 := ⟨n / 5987340, by omega⟩
  exact key _ (1197468 * t + 1173492) 899 (1 * t + 1) 18 (899 * t + 881) ((5987340 * t + 5866561) * (66526 * t + 65194)) (1332 * (5987340 * t + 5866561))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_5993075_4116256 (n : Nat) (hn : 2 ≤ n) (h : n % 5993075 = 4116256) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 5993075 * t + 4116256 := ⟨n / 5993075, by omega⟩
  exact keyI _ (9404 * t + 6459) 2945 (1 * t + 1) 407 9404 (by omega) (by omega) (by omega)

end FiveOverN
